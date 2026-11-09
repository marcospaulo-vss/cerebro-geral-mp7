#!/usr/bin/env python3
"""Worker dos comentários bíblicos em áudio: legenda original do YouTube primeiro; Whisper local só no fim,
para o que não tem legenda. Um Markdown e um commit por vídeo. Retoma sozinho (cache por vídeo fora do git)."""
import datetime, json, os, re, subprocess, tempfile, time, unicodedata
from pathlib import Path

BASE = Path(__file__).resolve().parent
REPO = BASE.parents[1]
VARREDURA, PROGRESSO = BASE / "varredura.json", BASE / "progresso.json"
OUT = BASE / "transcricoes"
CACHE = Path.home() / ".cache/comentarios-biblicos-audio"
MODELO = Path.home() / ".local/share/whisper/ggml-large-v3-turbo-q5_0.bin"
MIN_PPM = 40          # leitura passa de 100 palavras/min; abaixo disso a legenda não é a leitura
PAUSA = 8
INDISP = re.compile(r"private video|v[ií]deo privado|video unavailable|v[ií]deo indispon|removed|members|membros|not available|"
                    r"n[aã]o est[aá] dispon|terminated|encerrad|confirm your age|confirme sua idade", re.I)


class Limite(Exception):
    pass


def ler(a, p):
    try:
        return json.loads(a.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return p


def gravar(a, d):
    t = a.with_suffix(".tmp")
    t.write_text(json.dumps(d, ensure_ascii=False, indent=1), encoding="utf-8")
    os.replace(t, a)


def agora():
    return datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")


def yt(args, timeout=240):
    r = subprocess.run(["yt-dlp", "--no-warnings", *args], capture_output=True, text=True, timeout=timeout)
    if re.search(r"429|Too Many Requests|not a bot", r.stderr):
        raise Limite(r.stderr.strip()[-200:])
    return r


def cues_json3(c):
    saida = []
    for ev in json.loads(c.read_text(encoding="utf-8", errors="ignore")).get("events", []):
        t = re.sub(r"\[[^\]]*\]", " ", "".join(s.get("utf8", "") for s in ev.get("segs") or []))
        t = " ".join(t.split())
        if t:
            saida.append([round(ev.get("tStartMs", 0) / 1000, 1), t])
    return saida


def cues_srt(c):
    saida = []
    for bloco in re.split(r"\n\s*\n", c.read_text(encoding="utf-8", errors="ignore")):
        m = re.search(r"(\d+):(\d+):(\d+)[,.]\d+\s*-->.*?\n(.*)", bloco, re.S)
        if m:
            h, mi, s, t = m.groups()
            t = " ".join(re.sub(r"\[[^\]]*\]", " ", t).split())
            if t:
                saida.append([int(h) * 3600 + int(mi) * 60 + int(s), t])
    return saida


def palavras(cues):
    return sum(len(t.split()) for _, t in cues)


def cache_de(vid):
    return CACHE / f"{vid}.json"


def legenda(a):
    """Só faixa no idioma falado: manual ou automática original; nunca tradução automática."""
    with tempfile.TemporaryDirectory() as tmp:
        for flag, langs, rot in (("--write-subs", f"{a['lingua']}.*", "manual"),
                                 ("--write-auto-subs", f"{a['lingua']}-orig", "automática")):
            r = yt(["--skip-download", flag, "--sub-langs", langs, "--sub-format", "json3", "--sleep-requests", "1",
                    "-o", f"{tmp}/s.%(ext)s", a["url"]])
            if INDISP.search(r.stderr):
                return None, "indisponivel"
            arqs = sorted(Path(tmp).glob("*.json3"))
            if arqs:
                cues = cues_json3(arqs[0])
                if palavras(cues) / max(a["duration_seconds"] / 60, 1) >= MIN_PPM:
                    return cues, f"Legenda {rot} do YouTube ({arqs[0].suffixes[0].strip('.')})"
                for x in arqs:
                    x.unlink()
    return None, "sem"


def whisper(a, prog):
    with tempfile.TemporaryDirectory() as tmp:
        r = yt(["-f", "bestaudio", "-x", "--audio-format", "wav", "--postprocessor-args", "ffmpeg:-ar 16000 -ac 1",
                "-o", f"{tmp}/a.%(ext)s", a["url"]], timeout=14400)
        wav = Path(tmp) / "a.wav"
        if not wav.exists():
            return (None, "indisponivel") if INDISP.search(r.stderr) else (None, "erro")
        prog["em_andamento"]["size_mb"] = round(wav.stat().st_size / 1024 ** 2, 1)
        prog["em_andamento"]["etapa"] = "✍️ Transcrevendo com Whisper Metal"
        gravar(PROGRESSO, prog)
        ini = time.time()
        subprocess.run(["whisper-cli", "-m", str(MODELO), "-l", a["lingua"], "-f", str(wav), "-bs", "5", "-osrt", "-of", f"{tmp}/a",
                        "--prompt", f"{a['autor']}, comentário bíblico, {a['modulo']}"], capture_output=True, text=True, timeout=43200)
        prog["whisper_audio_s"] = prog.get("whisper_audio_s", 0) + a["duration_seconds"]
        prog["whisper_proc_s"] = prog.get("whisper_proc_s", 0) + round(time.time() - ini)
        srt = Path(tmp) / "a.srt"
        if not srt.exists():
            return None, "erro"
        cues = cues_srt(srt)
        pal = " ".join(t for _, t in cues).lower().split()
        if len(set(pal)) < 0.03 * max(len(pal), 1) or palavras(cues) / max(a["duration_seconds"] / 60, 1) < MIN_PPM:
            return None, "erro"   # entrou em repetição ou quase não há fala
        return cues, "Whisper local (large-v3-turbo)"


def hms(s):
    s = int(s)
    h, m, ss = s // 3600, s % 3600 // 60, s % 60
    return f"{h}:{m:02d}:{ss:02d}" if h else f"{m:02d}:{ss:02d}"


def slug(t):
    t = unicodedata.normalize("NFKD", t).encode("ascii", "ignore").decode().lower()
    return re.sub(r"[^a-z0-9]+", "-", t).strip("-")[:70] or "video"


def corpo(cues, vid, janela=75):
    saida, atual, inicio = [], [], None
    for t, txt in cues:
        if inicio is None:
            inicio = t
        atual.append(txt)
        if t - inicio >= janela:
            saida.append(f"**[{hms(inicio)}](https://youtu.be/{vid}?t={int(inicio)})** {' '.join(atual)}")
            atual, inicio = [], None
    if atual:
        saida.append(f"**[{hms(inicio)}](https://youtu.be/{vid}?t={int(inicio)})** {' '.join(atual)}")
    return "\n\n".join(saida)


def arquivo(a):
    return OUT / a["lingua"] / a["obra"] / f"{a['ordem']:03d}-{slug(a['titulo'])}.md"


def escrever(a, d):
    arq = arquivo(a)
    arq.parent.mkdir(parents=True, exist_ok=True)
    pal = palavras(d["cues"])
    arq.write_text(
        f"---\ntipo: transcricao\natualizado: {datetime.date.today()}\nobra: {json.dumps(a['modulo'], ensure_ascii=False)}\n"
        f"autor: {json.dumps(a['autor'], ensure_ascii=False)}\nlingua: {a['lingua']}\nordem: {a['ordem']}\n"
        f"canal: {json.dumps(a['canal'], ensure_ascii=False)}\nvideo: {a['url']}\nduracao: {hms(a['duration_seconds'])}\n"
        f"palavras: {pal}\norigem: {json.dumps(d['origem'], ensure_ascii=False)}\n---\n\n# {a['titulo']}\n\n"
        f"> {a['modulo']}, leitura do canal {a['canal']}. Transcrição da fala ({d['origem']}): tem erros de reconhecimento "
        f"e não substitui o livro publicado. Uso privado; não publicar nem redistribuir.\n\n[ver vídeo]({a['url']})\n\n"
        f"{corpo(d['cues'], a['id'])}\n", encoding="utf-8")
    return arq, pal


def indices(scan, prog):
    feitos, hist, hoje = set(prog["concluidos"]), {h["id"]: h for h in prog["historico"]}, datetime.date.today()
    linhas = [f"---\ntipo: indice\natualizado: {hoje}\n---\n", "# Comentários bíblicos em áudio: índice", "",
              "Ficha, método e limites: [[cursos/comentarios-biblicos-audio/CURSO]].", "",
              "| Obra | Idioma | Canal | Prontos | Horas | Palavras |", "|---|---|---|---|---|---|"]
    for r in scan["resumo"]:
        al = [a for a in scan["aulas"] if a["obra"] == r["obra"]]
        pr = [a for a in al if a["id"] in feitos]
        pasta = f"{r['lingua']}/{r['obra']}/INDICE.md"
        nome = f"[{r['nome']}]({pasta})" if pr else r["nome"]
        linhas.append(f"| {nome} | {r['lingua']} | {r['canal']} | {len(pr)} / {len(al)} | {r['horas']:.1f} | "
                      f"{sum(hist[a['id']]['palavras'] for a in pr):,} |".replace(",", "."))
        if pr:
            v = [f"---\ntipo: indice\natualizado: {hoje}\n---\n", f"# {r['nome']}", "", "[Voltar ao índice geral](../../INDICE.md)", "",
                 "| # | Vídeo | Duração | Palavras | Origem |", "|---|---|---|---|---|"]
            for a in al:
                if a["id"] in feitos:
                    h = hist[a["id"]]
                    v.append(f"| {a['ordem']} | [{a['titulo'].replace('|', '·')}]({arquivo(a).name}) | {hms(a['duration_seconds'])} | "
                             f"{h['palavras']:,} | {h['origem']} |".replace(",", "."))
                elif a["id"] in prog["indisponiveis"]:
                    v.append(f"| {a['ordem']} | {a['titulo'].replace('|', '·')} | {hms(a['duration_seconds'])} | | {prog['indisponiveis'][a['id']]} |")
                else:
                    v.append(f"| {a['ordem']} | {a['titulo'].replace('|', '·')} | {hms(a['duration_seconds'])} | na fila | |")
            p = OUT / pasta
            p.parent.mkdir(parents=True, exist_ok=True)
            p.write_text("\n".join(v) + "\n", encoding="utf-8")
    OUT.mkdir(exist_ok=True)
    (OUT / "INDICE.md").write_text("\n".join(linhas) + "\n", encoding="utf-8")


def git(*a):
    return subprocess.run(["git", *a], cwd=REPO, capture_output=True, text=True)


def sincronizar(arqs, msg):
    for t in range(5):
        git("add", *map(str, arqs))
        c = git("commit", "-q", "-m", f"{msg}\n\nCo-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>")
        if c.returncode == 0 or "nothing to commit" in c.stdout + c.stderr:
            break
        time.sleep(5 * (t + 1))
    r = subprocess.run("git pull -q --rebase --autostash && git push -q", shell=True, cwd=REPO, capture_output=True, text=True)
    if r.returncode:
        print(f"[git] {r.stderr.strip()[-300:]}", flush=True)
        return ""
    return git("rev-parse", "--short", "HEAD").stdout.strip()


def main():
    CACHE.mkdir(parents=True, exist_ok=True)
    scan = ler(VARREDURA, None)
    aulas = scan["aulas"]
    prog = ler(PROGRESSO, None) or {"curso": "Comentários bíblicos em áudio", "especialista": "Henry, Wiersbe, Spurgeon, Lloyd-Jones, Calvino e outros",
                                     "inicio_coleta": agora(), "concluidos": [], "historico": [], "sem_legenda": {}, "indisponiveis": {}, "erros_whisper": {}}
    prog.update(pid=os.getpid(), em_andamento=None, pausa=None, fim=None, total_aulas=len(aulas),
                total_horas=scan["duracao_total_horas"], total_gb=scan["total_tamanho_gb"])
    gravar(PROGRESSO, prog)
    espera, total = 300, len(aulas)
    pos = {a["id"]: i for i, a in enumerate(aulas, 1)}

    while True:
        feitos = set(prog["concluidos"]) | set(prog["indisponiveis"])
        pend = [a for a in aulas if a["id"] not in feitos]
        # Português antes do inglês; tudo que tem legenda antes do Whisper
        pend.sort(key=lambda a: (a["id"] in prog["sem_legenda"] and not cache_de(a["id"]).exists(), a["lingua"] != "pt", pos[a["id"]]))
        if not pend:
            break
        a = pend[0]
        comeco = time.time()
        prog["em_andamento"] = {"msg_id": a["id"], "tag": a["tag"], "titulo": a["titulo"], "modulo": a["modulo"], "submodulo": a["canal"],
                                "size_mb": round(a["size_bytes"] / 1024 ** 2, 1), "inicio": agora(), "etapa": "📥 Baixando legenda"}
        gravar(PROGRESSO, prog)
        try:
            d = ler(cache_de(a["id"]), None)
            if not d and a["id"] not in prog["sem_legenda"]:
                cues, origem = legenda(a)
                espera = 300   # o YouTube respondeu: a próxima pausa volta ao mínimo
                if cues:
                    d = {"cues": cues, "origem": origem}
                    gravar(cache_de(a["id"]), d)
                elif origem == "indisponivel":
                    prog["indisponiveis"][a["id"]] = "indisponível no YouTube"
                    gravar(PROGRESSO, prog)
                    continue
                else:
                    prog["sem_legenda"][a["id"]] = True
                    gravar(PROGRESSO, prog)
                    time.sleep(PAUSA)
                    continue   # volta para a fila; o Whisper vem depois de todas as legendas
            if not d:
                prog["em_andamento"]["etapa"] = "🎵 Extraindo áudio"
                gravar(PROGRESSO, prog)
                cues, origem = whisper(a, prog)
                if cues:
                    d = {"cues": cues, "origem": origem}
                    gravar(cache_de(a["id"]), d)
                    prog["sem_legenda"].pop(a["id"], None)
                elif origem == "indisponivel":
                    prog["indisponiveis"][a["id"]] = "indisponível no YouTube"
                    continue
                else:
                    n = prog["erros_whisper"].get(a["id"], 0) + 1
                    prog["erros_whisper"][a["id"]] = n
                    if n >= 2:
                        prog["indisponiveis"][a["id"]] = "o Whisper falhou"
                    gravar(PROGRESSO, prog)
                    continue
        except Limite:
            prog["pausa"] = {"motivo": "O YouTube pediu uma pausa; retoma sozinho",
                             "ate": (datetime.datetime.now() + datetime.timedelta(seconds=espera)).strftime("%H:%M:%S")}
            prog["em_andamento"]["etapa"] = "⏸️ Aguardando o limite do YouTube"
            gravar(PROGRESSO, prog)
            print(f"[bloqueio] {a['tag']}: espera {espera}s", flush=True)
            time.sleep(espera)
            espera = min(espera * 2, 3600)
            prog["pausa"] = None
            continue
        except subprocess.TimeoutExpired:
            gravar(PROGRESSO, prog)
            time.sleep(30)
            continue
        espera = 300
        arq, pal = escrever(a, d)
        prog["concluidos"].append(a["id"])
        prog["historico"].append({"id": a["id"], "tag": a["tag"], "titulo": a["titulo"], "fim": agora(), "segundos": round(time.time() - comeco, 1),
                                  "palavras": pal, "origem": d["origem"], "arquivo": arq.relative_to(REPO).as_posix(), "commit": ""})
        prog["em_andamento"]["etapa"] = "🚀 Sincronizando Git"
        gravar(PROGRESSO, prog)
        indices(scan, prog)
        n = len(prog["concluidos"])
        h = sincronizar([arq, PROGRESSO, OUT], f"feat(cursos): transcreve {a['tag']} ({n}/{total}) - {a['modulo']}: {a['titulo'][:80]}")
        prog["historico"][-1]["commit"] = h
        prog["em_andamento"] = None
        gravar(PROGRESSO, prog)
        print(f"[ok] {a['tag']} ({n}/{total}) {pal} palavras · {d['origem']} · {h}", flush=True)
        time.sleep(PAUSA)
    prog.update(em_andamento=None, fim=agora())
    gravar(PROGRESSO, prog)
    indices(scan, prog)
    sincronizar([PROGRESSO, OUT], "docs(cursos): fecha a transcrição dos comentários bíblicos em áudio")
    print(f"Fim: {len(prog['concluidos'])}/{total}", flush=True)


if __name__ == "__main__":
    main()
