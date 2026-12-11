#!/usr/bin/env python3
"""Worker da Bíblia: legenda original do YouTube; Whisper local só no fim, para o que não tem legenda.
Unidade = um livro de uma versão: um Markdown e um commit por livro. Retoma sozinho (cache por vídeo fora do git)."""
import datetime, json, os, re, subprocess, tempfile, time, unicodedata
from pathlib import Path
from livros import INFO

BASE = Path(__file__).resolve().parent
REPO = BASE.parents[1]
VARREDURA, PROGRESSO = BASE / "varredura.json", BASE / "progresso.json"
OUT = BASE / "transcricoes"
CACHE = Path.home() / ".cache/biblia-youtube"
MODELO = Path.home() / ".local/share/whisper/ggml-large-v3-turbo-q5_0.bin"
MIN_PPM = 40          # leitura bíblica passa de 100 palavras/min; abaixo disso a legenda não serve
PAUSA_VIDEO = 3
PAUSA_LIVRO = 8
INDISP = re.compile(r"private video|v[ií]deo privado|video unavailable|v[ií]deo indispon|removed|members|membros|not available|n[aã]o est[aá] dispon|terminated|encerrad|confirm your age|confirme sua idade", re.I)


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


def legenda(v, lingua):
    """Só faixa no idioma falado: original automática ou manual; nunca tradução automática.
    Devolve (cues, origem), (None, 'sem') ou (None, 'indisponivel')."""
    url = f"https://www.youtube.com/watch?v={v['id']}"
    with tempfile.TemporaryDirectory() as tmp:
        for flag, langs, rot in (("--write-auto-subs", f"{lingua}-orig", "automática"),
                                 ("--write-subs", f"{lingua}.*", "manual")):
            r = yt(["--skip-download", flag, "--sub-langs", langs, "--sub-format", "json3", "--sleep-requests", "1",
                    "-o", f"{tmp}/s.%(ext)s", url])
            if INDISP.search(r.stderr):
                return None, "indisponivel"
            arqs = sorted(Path(tmp).glob("*.json3"))
            if arqs:
                cues = cues_json3(arqs[0])
                if palavras(cues) / max(v["dur"] / 60, 1) >= MIN_PPM:
                    return cues, f"Legenda {rot} do YouTube ({arqs[0].suffixes[0].strip('.')})"
                for a in arqs:
                    a.unlink()
    return None, "sem"


def whisper(v, aula, prog):
    url = f"https://www.youtube.com/watch?v={v['id']}"
    with tempfile.TemporaryDirectory() as tmp:
        r = yt(["-f", "bestaudio", "-x", "--audio-format", "wav", "--postprocessor-args", "ffmpeg:-ar 16000 -ac 1",
                "-o", f"{tmp}/a.%(ext)s", url], timeout=7200)
        wav = Path(tmp) / "a.wav"
        if not wav.exists():
            return (None, "indisponivel") if INDISP.search(r.stderr) else (None, "erro")
        prog["bytes_audio"] = prog.get("bytes_audio", 0) + wav.stat().st_size
        ini = time.time()
        subprocess.run(["whisper-cli", "-m", str(MODELO), "-l", aula["lingua"], "-f", str(wav), "-bs", "5", "-osrt", "-of", f"{tmp}/a",
                        "--prompt", f"Bíblia, {aula['versao_nome']}, {aula['livro_nome']}"], capture_output=True, text=True, timeout=21600)
        prog["whisper_audio_s"] = prog.get("whisper_audio_s", 0) + v["dur"]
        prog["whisper_proc_s"] = prog.get("whisper_proc_s", 0) + round(time.time() - ini)
        srt = Path(tmp) / "a.srt"
        if not srt.exists():
            return None, "erro"
        cues = cues_srt(srt)
        pal = " ".join(t for _, t in cues).lower().split()
        if len(set(pal)) < 0.03 * max(len(pal), 1) or palavras(cues) / max(v["dur"] / 60, 1) < MIN_PPM:
            return None, "erro"  # entrou em repetição ou quase não há fala
        return cues, "Whisper local (large-v3-turbo)"


def hms(s):
    s = int(s)
    h, m, ss = s // 3600, s % 3600 // 60, s % 60
    return f"{h}:{m:02d}:{ss:02d}" if h else f"{m:02d}:{ss:02d}"


NUM = {}
for i, ws in enumerate(["um uma one uno una primeiro primero first", "dois duas two dos segundo second", "tres three", "quatro four cuatro", "cinco five",
                        "seis six", "sete seven siete", "oito eight ocho", "nove nine nueve", "dez ten diez", "onze eleven once", "doze twelve doce",
                        "treze thirteen trece", "quatorze catorze fourteen", "quinze fifteen quince", "dezesseis sixteen dieciseis", "dezessete seventeen diecisiete",
                        "dezoito eighteen dieciocho", "dezenove nineteen diecinueve", "vinte twenty veinte"], 1):
    for w in ws.split():
        NUM[w] = i
RX_CAP = re.compile(r"\b(?:capitulo|chapter|salmo|psalm)\s+(\d{1,3}|[a-z]+)\b")


def marcas(cues, total):
    """Acha 'capítulo N' em vídeo de livro inteiro; só aceita a sequência esperada, para não pegar citação."""
    achados, esperado = {}, 1
    for i, (t, txt) in enumerate(cues):
        junto = unicodedata.normalize("NFKD", txt + " " + (cues[i + 1][1] if i + 1 < len(cues) else "")).encode("ascii", "ignore").decode().lower()
        for m in RX_CAP.finditer(junto):
            g = m.group(1)
            n = int(g) if g.isdigit() else NUM.get(g)
            if n in (esperado, esperado + 1) and n <= total:
                achados[i] = n
                esperado = n + 1
                break
    return achados


def corpo(cues, vid, janela=75, cortes=None):
    """Parágrafos com tempo clicável; 'cortes' abre um título de capítulo no índice da fala."""
    saida, atual, inicio = [], [], None

    def fechar():
        nonlocal atual, inicio
        if atual:
            saida.append(f"**[{hms(inicio)}](https://youtu.be/{vid}?t={int(inicio)})** {' '.join(atual)}")
        atual, inicio = [], None

    for i, (t, txt) in enumerate(cues):
        if cortes and i in cortes:
            fechar()
            saida.append(f"## Capítulo {cortes[i]}")
        if inicio is None:
            inicio = t
        atual.append(txt)
        if t - inicio >= janela:
            fechar()
    fechar()
    return "\n\n".join(saida)


def arquivo(a):
    return OUT / a["lingua"] / a["versao"] / f"{a['ordem']:02d}-{a['livro']}.md"


def escrever(a, prog):
    total = INFO[a["livro"]][2]
    partes, pal, origens, ausentes, marcados = [], 0, set(), [], 0
    for v in a["videos"]:
        d = ler(cache_de(v["id"]), None)
        rot = f"Capítulo {v['cap']}" if v.get("cap") else a["livro_nome"]
        link = f"https://www.youtube.com/watch?v={v['id']}"
        if not d:
            ausentes.append(rot)
            if v.get("cap"):
                partes.append(f"## {rot}\n\n> Sem texto: [vídeo]({link}) {prog['indisponiveis'].get(v['id'], 'não transcrito')}.")
            continue
        pal += palavras(d["cues"])
        origens.add(d["origem"])
        if v.get("cap"):
            partes.append(f"## {rot}\n\n[ver vídeo]({link})\n\n{corpo(d['cues'], v['id'], 75)}")
            marcados += 1
        else:
            cortes = marcas(d["cues"], total) if total > 1 else {}
            marcados += len(cortes)
            partes.append(f"[ver vídeo]({link})\n\n{corpo(d['cues'], v['id'], 75, cortes)}")
    caps = {v["cap"] for v in a["videos"] if v.get("cap")}
    if caps:
        fora = [c for c in range(1, total + 1) if c not in caps]
        if fora:
            ausentes.append("capítulos sem vídeo na fonte: " + ", ".join(map(str, fora)))
    origem = " + ".join(sorted(origens)) or "nenhuma"
    arq = arquivo(a)
    arq.parent.mkdir(parents=True, exist_ok=True)
    aviso = f"\n> Faltando: {'; '.join(ausentes)}.\n" if ausentes else ""
    arq.write_text(
        f"---\ntipo: transcricao\natualizado: {datetime.date.today()}\nversao: {json.dumps(a['versao_nome'], ensure_ascii=False)}\n"
        f"lingua: {a['lingua']}\nlivro: {json.dumps(a['livro_nome'], ensure_ascii=False)}\nordem: {a['ordem']}\ncanal: {json.dumps(a['canal'], ensure_ascii=False)}\n"
        f"videos: {len(a['videos'])}\nduracao: {hms(a['duration_seconds'])}\npalavras: {pal}\ncapitulos_marcados: {marcados} de {total}\n"
        f"origem: {json.dumps(origem, ensure_ascii=False)}\n---\n\n# {a['livro_nome']} · {a['versao_nome']}\n\n"
        f"> Transcrição da fala do vídeo ({origem}), canal {a['canal']}. Tem erros de reconhecimento e não tem numeração de versículos: não use como texto de referência.\n{aviso}\n"
        + "\n\n".join(partes) + "\n", encoding="utf-8")
    return arq, pal, origem, bool(ausentes)


def indices(scan, prog):
    feitos = set(prog["concluidos"])
    hoje = datetime.date.today()
    hist = {h["id"]: h for h in prog["historico"]}
    linhas = [f"---\ntipo: indice\natualizado: {hoje}\n---\n", "# Bíblia em transcrição: índice", "",
              "Por idioma e versão. Ficha, método e limites: [[cursos/biblia-youtube/CURSO]].", "",
              "| Versão | Idioma | Livros prontos | Horas | Palavras | Faltando na fonte |", "|---|---|---|---|---|---|"]
    for r in scan["resumo"]:
        al = [a for a in scan["aulas"] if a["versao"] == r["versao"]]
        pr = [a for a in al if a["id"] in feitos]
        pasta = f"{r['lingua']}/{r['versao']}/INDICE.md"
        falta = ", ".join(INFO[s][1] for s in r["faltam"]) or "nada"
        linhas.append(f"| [{r['nome']}]({pasta}) | {r['lingua']} | {len(pr)} / {r['canon']} | {sum(a['duration_seconds'] for a in al) / 3600:.1f} | "
                      f"{sum(hist[a['id']]['palavras'] for a in pr):,} | {falta} |".replace(",", "."))
        if pr:
            v = [f"---\ntipo: indice\natualizado: {hoje}\n---\n", f"# {r['nome']}", "", f"[Voltar ao índice geral](../../INDICE.md)", "",
                 "| Livro | Canal | Duração | Palavras | Origem |", "|---|---|---|---|---|"]
            for a in al:
                if a["id"] in feitos:
                    h = hist[a["id"]]
                    v.append(f"| [{a['livro_nome']}]({arquivo(a).name}) | {a['canal']} | {hms(a['duration_seconds'])} | {h['palavras']:,} | {h['origem']} |".replace(",", "."))
                else:
                    v.append(f"| {a['livro_nome']} | {a['canal']} | {hms(a['duration_seconds'])} | na fila | |")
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
    prog = ler(PROGRESSO, None) or {"curso": "Bíblia em transcrição (YouTube)", "especialista": "15+ versões", "canal_id": "", "total_gb": 0,
                                     "inicio_coleta": agora(), "concluidos": [], "historico": [], "sem_legenda": {}, "indisponiveis": {},
                                     "erros_whisper": {}, "tentativas": {}, "falhas": {}, "revisar": []}
    prog.update(pid=os.getpid(), em_andamento=None, pausa=None, fim=None, total_aulas=len(scan["aulas"]),
                total_horas=round(sum(a["duration_seconds"] for a in scan["aulas"]) / 3600, 2))
    gravar(PROGRESSO, prog)
    espera = 300

    def fila():
        """Primeiro o que anda rápido: livros sem pendência de Whisper, versões com menos vídeos a baixar."""
        pend = [a for a in scan["aulas"] if a["id"] not in prog["concluidos"]]
        resto = {}
        for a in pend:
            resto[a["versao"]] = resto.get(a["versao"], 0) + sum(1 for v in a["videos"] if not cache_de(v["id"]).exists())
        def chave(a):
            w = any(v["id"] in prog["sem_legenda"] and not cache_de(v["id"]).exists() for v in a["videos"])
            return (w, resto[a["versao"]], a["versao"], a["ordem"])
        return sorted(pend, key=chave)

    while True:
        pend = fila()
        if not pend:
            break
        a = pend[0]
        comeco = time.time()
        prog["em_andamento"] = {"msg_id": a["id"], "tag": a["tag"], "titulo": a["titulo"], "modulo": a["modulo"], "submodulo": a["canal"],
                                "size_mb": 0, "inicio": agora(), "etapa": "📥 Baixando legenda"}
        gravar(PROGRESSO, prog)
        try:
            for i, v in enumerate(a["videos"], 1):
                if cache_de(v["id"]).exists() or v["id"] in prog["indisponiveis"] or v["id"] in prog["sem_legenda"]:
                    continue
                prog["em_andamento"]["etapa"] = f"📥 Legenda {i}/{len(a['videos'])}"
                gravar(PROGRESSO, prog)
                cues, origem = legenda(v, a["lingua"])
                if cues:
                    gravar(cache_de(v["id"]), {"cues": cues, "origem": origem})
                elif origem == "indisponivel":
                    prog["indisponiveis"][v["id"]] = "indisponível no YouTube"
                else:
                    prog["sem_legenda"][v["id"]] = True
                if len(a["videos"]) > 1:
                    time.sleep(PAUSA_VIDEO)
            falta_w = [v for v in a["videos"] if v["id"] in prog["sem_legenda"] and not cache_de(v["id"]).exists() and v["id"] not in prog["indisponiveis"]]
            outros = any(not any(x["id"] in prog["sem_legenda"] and not cache_de(x["id"]).exists() for x in b["videos"]) for b in pend[1:])
            if falta_w and outros:
                gravar(PROGRESSO, prog)   # Whisper fica para depois de todas as legendas
                continue
            for i, v in enumerate(falta_w, 1):
                prog["em_andamento"]["etapa"] = f"✍️ Transcrevendo com Whisper Metal {i}/{len(falta_w)}"
                gravar(PROGRESSO, prog)
                cues, origem = whisper(v, a, prog)
                if cues:
                    gravar(cache_de(v["id"]), {"cues": cues, "origem": origem})
                    prog["sem_legenda"].pop(v["id"], None)
                elif origem == "indisponivel":
                    prog["indisponiveis"][v["id"]] = "indisponível no YouTube"
                else:
                    n = prog["erros_whisper"].get(v["id"], 0) + 1
                    prog["erros_whisper"][v["id"]] = n
                    if n >= 2:
                        prog["indisponiveis"][v["id"]] = "o Whisper falhou"
                    else:
                        raise TimeoutError
        except Limite:
            prog["pausa"] = {"motivo": "O YouTube pediu uma pausa; retoma sozinho", "ate": (datetime.datetime.now() + datetime.timedelta(seconds=espera)).strftime("%H:%M:%S")}
            prog["em_andamento"]["etapa"] = "⏸️ Aguardando o limite do YouTube"
            gravar(PROGRESSO, prog)
            print(f"[bloqueio] {a['tag']}: espera {espera}s", flush=True)
            time.sleep(espera)
            espera = min(espera * 2, 3600)
            prog["pausa"] = None
            continue
        except (subprocess.TimeoutExpired, TimeoutError):
            gravar(PROGRESSO, prog)
            time.sleep(30)
            continue
        espera = 300
        arq, pal, origem, parcial = escrever(a, prog)
        if parcial:
            prog["revisar"].append({"tag": a["tag"], "titulo": a["titulo"], "motivo": "livro com capítulo faltando"})
        prog["concluidos"].append(a["id"])
        prog["historico"].append({"id": a["id"], "tag": a["tag"], "titulo": a["titulo"], "fim": agora(), "segundos": round(time.time() - comeco, 1),
                                  "videos": len(a["videos"]), "palavras": pal, "origem": origem, "bytes_texto": arq.stat().st_size, "bytes_audio": 0,
                                  "arquivo": arq.relative_to(REPO).as_posix(), "commit": ""})
        prog["em_andamento"]["etapa"] = "🚀 Sincronizando Git"
        gravar(PROGRESSO, prog)
        indices(scan, prog)
        h = sincronizar([arq, PROGRESSO, OUT], f"feat(cursos): Bíblia {a['versao']} {a['livro_nome']} transcrito")
        prog["historico"][-1]["commit"] = h
        prog["em_andamento"] = None
        gravar(PROGRESSO, prog)
        time.sleep(PAUSA_LIVRO)
    prog.update(em_andamento=None, fim=agora())
    gravar(PROGRESSO, prog)
    indices(scan, prog)
    sincronizar([PROGRESSO, OUT], "docs(cursos): fecha a transcrição da Bíblia")
    print(f"Fim: {len(prog['concluidos'])}/{len(scan['aulas'])}", flush=True)


if __name__ == "__main__":
    main()
