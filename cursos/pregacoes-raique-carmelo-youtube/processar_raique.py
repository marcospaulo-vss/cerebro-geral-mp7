#!/usr/bin/env python3
"""Worker: legenda do YouTube (Whisper local só se não houver), Markdown com tempos, um commit por pregação."""
import datetime, json, os, re, subprocess, tempfile, time, unicodedata
from pathlib import Path

BASE = Path(__file__).resolve().parent
REPO = BASE.parents[1]
VARREDURA, PROGRESSO, CANDIDATOS = BASE / "varredura.json", BASE / "progresso.json", BASE / "candidatos.json"
OUT = BASE / "transcricoes"
MODELO = Path.home() / ".local/share/whisper/ggml-large-v3-turbo-q5_0.bin"
PROMPT = "Pr. Raique Carmelo, Get Church, Floripa, pregação, Deus, Jesus, Espírito Santo, Bíblia, Moisés, Tabernáculo"
MIN_PALAVRAS_POR_MIN = 20  # abaixo disso a legenda não é a pregação (ex.: só um aviso legal)
MAX_TENTATIVAS = 3


class LimiteYouTube(Exception):
    pass


def ler(arq, padrao):
    try:
        return json.loads(arq.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return padrao


def gravar(arq, dados):
    tmp = arq.with_suffix(".tmp")
    tmp.write_text(json.dumps(dados, ensure_ascii=False, indent=1), encoding="utf-8")
    os.replace(tmp, arq)


def agora():
    return datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")


def etapa(prog, texto):
    prog["em_andamento"]["etapa"] = texto
    gravar(PROGRESSO, prog)


def yt(args, timeout=240):
    r = subprocess.run(["yt-dlp", "--no-warnings", *args], capture_output=True, text=True, timeout=timeout)
    if re.search(r"429|Too Many Requests|not a bot", r.stderr):
        raise LimiteYouTube(r.stderr.strip()[-200:])
    return r


def faixas(aula):
    """Ordem: legenda manual em português, depois automática original, depois automática."""
    manual, auto = aula["legendas"]["manual"], aula["legendas"]["auto"]
    saida = [("--write-subs", l) for l in ("pt-BR", "pt") if l in manual]
    saida += [("--write-auto-subs", l) for l in auto if l.startswith("pt") and l.endswith("-orig")]
    saida += [("--write-auto-subs", l) for l in ("pt-BR", "pt") if l in auto]
    return saida


def cues_json3(caminho):
    cues = []
    for ev in json.loads(caminho.read_text(encoding="utf-8", errors="ignore")).get("events", []):
        texto = "".join(s.get("utf8", "") for s in ev.get("segs") or [])
        texto = " ".join(texto.split())
        if texto:
            cues.append((ev.get("tStartMs", 0) / 1000, texto))
    return cues


def cues_srt(caminho):
    cues = []
    for bloco in re.split(r"\n\s*\n", caminho.read_text(encoding="utf-8", errors="ignore")):
        m = re.search(r"(\d+):(\d+):(\d+)[,.]\d+\s*-->.*?\n(.*)", bloco, re.S)
        if m:
            h, mi, s, texto = m.groups()
            texto = " ".join(texto.split())
            if texto:
                cues.append((int(h) * 3600 + int(mi) * 60 + int(s), texto))
    return cues


def legivel(cues):
    """Tira marcas de som e palavras repetidas na emenda."""
    saida = []
    for t, texto in cues:
        texto = re.sub(r"\[[^\]]*\]", " ", texto)
        texto = " ".join(texto.split())
        if texto:
            saida.append((t, texto))
    return saida


def contar(cues):
    return sum(len(t.split()) for _, t in cues)


def baixar_legenda(aula, tmp, prog):
    melhor = None
    for flag, lang in faixas(aula):
        for velho in Path(tmp).glob("*.json3"):
            velho.unlink()
        yt(["--skip-download", flag, "--sub-langs", lang, "--sub-format", "json3", "--sleep-requests", "1",
            "-o", f"{tmp}/legenda.%(ext)s", aula["url"]])
        arqs = sorted(Path(tmp).glob("*.json3"))
        if not arqs:
            continue
        cues = legivel(cues_json3(arqs[0]))
        minutos = max(aula["duration_seconds"] / 60, 1)
        if contar(cues) / minutos >= MIN_PALAVRAS_POR_MIN:
            return cues, f"Legenda {'manual' if flag == '--write-subs' else 'automática'} do YouTube ({lang})"
        if melhor is None or contar(cues) > contar(melhor[0]):
            melhor = (cues, f"Legenda automática do YouTube ({lang}), com pouco texto")
    return melhor if melhor else (None, None)


def whisper(aula, tmp, prog):
    etapa(prog, "🎵 Extraindo áudio")
    yt(["-f", "bestaudio", "-x", "--audio-format", "wav", "--postprocessor-args", "ffmpeg:-ar 16000 -ac 1",
        "-o", f"{tmp}/audio.%(ext)s", aula["url"]], timeout=3600)
    wav = Path(tmp) / "audio.wav"
    if not wav.exists():
        return None, None, 0
    tamanho = wav.stat().st_size
    etapa(prog, "✍️ Transcrevendo com Whisper Metal")
    subprocess.run(["whisper-cli", "-m", str(MODELO), "-l", "pt", "-f", str(wav), "-bs", "5", "-osrt",
                    "-of", f"{tmp}/audio", "--prompt", PROMPT], capture_output=True, text=True, timeout=14400)
    srt = Path(tmp) / "audio.srt"
    if not srt.exists():
        return None, None, tamanho
    cues = legivel(cues_srt(srt))
    palavras = " ".join(t for _, t in cues).lower().split()
    if len(set(palavras)) < 0.05 * max(len(palavras), 1):
        return None, None, tamanho  # entrou em repetição: não é transcrição
    return cues, "Whisper local (large-v3-turbo)", tamanho


def hms(seg):
    seg = int(seg)
    h, m, s = seg // 3600, seg % 3600 // 60, seg % 60
    return f"{h}:{m:02d}:{s:02d}" if h else f"{m:02d}:{s:02d}"


def paragrafos(cues, video_id, janela=75):
    blocos, inicio, atual = [], None, []

    def fechar():
        if atual:
            blocos.append(f"**[{hms(inicio)}](https://youtu.be/{video_id}?t={int(inicio)})** {' '.join(atual)}")

    for t, texto in cues:
        if inicio is None:
            inicio = t
        atual.append(texto)
        if t - inicio >= janela:
            fechar()
            inicio, atual = None, []
    fechar()
    return "\n\n".join(blocos)


def slug(titulo):
    base = titulo.split("|")[0]
    base = unicodedata.normalize("NFKD", base).encode("ascii", "ignore").decode().lower()
    base = re.sub(r"[^a-z0-9]+", "-", base).strip("-")
    return base[:60].strip("-") or "pregacao"


def data_iso(d):
    return f"{d[:4]}-{d[4:6]}-{d[6:8]}" if len(d) == 8 else "sem-data"


def caminho(aula):
    return OUT / aula["modulo"] / f"{data_iso(aula['data'])}-{slug(aula['titulo'])}-{aula['video_id'].lower().strip('-_')}.md"


def escrever(aula, cues, origem):
    arq = caminho(aula)
    arq.parent.mkdir(parents=True, exist_ok=True)
    d = aula["duration_seconds"]
    achado = ""
    if aula["achado_por"] == "descricao":
        achado = f"\n> Título sem o nome do pastor; entrou porque a descrição do vídeo cita: \"{aula['trecho_descricao']}\"\n"
    arq.write_text(
        f"---\ntipo: transcricao\natualizado: {datetime.date.today()}\npregador: Pr. Raique Carmelo\n"
        f"titulo: {json.dumps(aula['titulo'], ensure_ascii=False)}\nfonte: {aula['url']}\ncanal: Get Church TV\n"
        f"publicado: {data_iso(aula['data'])}\nduracao: {hms(d)}\nviews: {aula['views']}\n"
        f"palavras: {contar(cues)}\norigem: {json.dumps(origem, ensure_ascii=False)}\n---\n\n"
        f"# {aula['titulo']}\n\n{data_iso(aula['data'])} · {hms(d)} · [ver no YouTube]({aula['url']})\n\n"
        f"> {origem}; pode ter erros de reconhecimento. Cada tempo abre o vídeo naquele ponto.\n{achado}\n"
        f"{paragrafos(cues, aula['video_id'])}\n", encoding="utf-8")
    return arq


SERIE = re.compile(r"\s*[-–|(]?\s*\b(?:pt|prt|parte|part)\b\.?\s*\d+.*$", re.I)


def indice(scan, prog):
    feitos = set(prog["concluidos"])
    aulas = [a for a in scan["aulas"] if a["id"] in feitos]
    horas = sum(a["duration_seconds"] for a in aulas) / 3600
    linhas = [f"---\ntipo: indice\natualizado: {datetime.date.today()}\n---\n", "# Pregações do Pr. Raique Carmelo",
              "", f"{len(aulas)} de {len(scan['aulas'])} transcritas ({horas:.1f} h). Fonte: [Get Church TV]({scan['fonte']}).",
              "Ficha: [[cursos/pregacoes-raique-carmelo-youtube/CURSO]]. 🔎 = título sem o nome; achada pela descrição.", ""]
    fora = scan.get("descartadas", [])
    extra = []
    if fora:
        extra = ["", f"## Fora da coleção ({len(fora)})", "", "Vídeos que citam o nome dele mas não são pregação ou não têm texto aproveitável.", "",
                 "| Data | Vídeo | Motivo |", "|---|---|---|"] + [
            f"| {data_iso(d['data'])} | [{d['titulo'].split('|')[0].strip().replace('[', '(').replace(']', ')')}]({d['url']}) | {d['motivo']} |"
            for d in sorted(fora, key=lambda d: d["data"], reverse=True)]
    series = {}
    for a in aulas:
        cab = a["titulo"].split("|")[0]
        if SERIE.search(cab):
            series.setdefault(SERIE.sub("", cab).strip().lower(), []).append(a)
    series = {k: v for k, v in series.items() if len(v) > 1}
    rel = lambda a: caminho(a).relative_to(OUT).as_posix()
    if series:
        linhas += ["## Séries", ""]
        for nome, itens in sorted(series.items()):
            itens.sort(key=lambda a: a["data"])
            linhas.append(f"- **{SERIE.sub('', itens[0]['titulo'].split('|')[0]).split(' - ')[0].strip()}**: " +
                          " · ".join(f"[{i}]({rel(a)})" for i, a in enumerate(itens, 1)))
        linhas.append("")
    for ano in sorted({a["modulo"] for a in aulas}, reverse=True):
        doano = sorted((a for a in aulas if a["modulo"] == ano), key=lambda a: a["data"], reverse=True)
        linhas += [f"## {ano} ({len(doano)})", "", "| Data | Pregação | Duração | Vídeo |", "|---|---|---|---|"]
        for a in doano:
            marca = "🔎 " if a["achado_por"] == "descricao" else ""
            titulo = a["titulo"].split("|")[0].strip().replace("|", "/").replace("[", "(").replace("]", ")")
            linhas.append(f"| {data_iso(a['data'])} | {marca}[{titulo}]({rel(a)}) | {hms(a['duration_seconds'])} | [abrir]({a['url']}) |")
        linhas.append("")
    (OUT / "INDICE.md").write_text("\n".join(linhas + extra) + "\n", encoding="utf-8")


def git(*args):
    return subprocess.run(["git", *args], cwd=REPO, capture_output=True, text=True)


def sincronizar(arquivos, mensagem):
    for tentativa in range(5):
        git("add", *map(str, arquivos))
        c = git("commit", "-q", "-m", f"{mensagem}\n\nCo-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>")
        if c.returncode == 0 or "nothing to commit" in c.stdout + c.stderr:
            break
        time.sleep(5 * (tentativa + 1))
    r = subprocess.run("git pull -q --rebase --autostash && git push -q", shell=True, cwd=REPO,
                       capture_output=True, text=True)
    if r.returncode:
        print(f"[git] {r.stderr.strip()[-300:]}", flush=True)
        return ""
    return git("rev-parse", "--short", "HEAD").stdout.strip()


def incorporar(scan):
    """Traz o que a varredura de descrições achou. Só este processo grava varredura.json."""
    cand = ler(CANDIDATOS, {})
    conhecidos = {a["video_id"] for a in scan["aulas"]} | {d["video_id"] for d in scan.get("descartadas", [])}
    proximo = scan.get("proximo_id") or max((a["id"] for a in scan["aulas"]), default=0) + 1
    novos = 0
    for a in cand.get("novos", []):
        if a["video_id"] not in conhecidos:
            a["id"], a["tag"] = proximo, f"[RC-{proximo:03d}]"
            scan["aulas"].append(a)
            conhecidos.add(a["video_id"])
            proximo += 1
            scan["proximo_id"] = proximo
            novos += 1
    if novos:
        gravar(VARREDURA, scan)
    return cand


def main():
    OUT.mkdir(exist_ok=True)
    prog = ler(PROGRESSO, None) or {
        "curso": "Pregações do Pr. Raique Carmelo (YouTube)", "especialista": "Pr. Raique Carmelo",
        "canal_id": "", "total_gb": 0, "inicio_coleta": agora(), "concluidos": [], "historico": [],
        "tentativas": {}, "falhas": {}, "revisar": []}
    prog.update(pid=os.getpid(), em_andamento=None, pausa=None, fim=None)
    gravar(PROGRESSO, prog)
    espera = 300
    while True:
        scan = ler(VARREDURA, None)
        cand = incorporar(scan)
        prog["total_aulas"] = len(scan["aulas"])
        prog["total_horas"] = round(sum(a["duration_seconds"] for a in scan["aulas"]) / 3600, 2)
        pendentes = [a for a in scan["aulas"] if a["id"] not in prog["concluidos"]
                     and prog["tentativas"].get(str(a["id"]), 0) < MAX_TENTATIVAS]
        pendentes.sort(key=lambda a: (prog["tentativas"].get(str(a["id"]), 0), -int(a["data"] or 0)))
        if not pendentes:
            if cand.get("terminou") or not cand:
                break
            prog["em_andamento"] = None
            gravar(PROGRESSO, prog)
            time.sleep(30)
            continue
        aula = pendentes[0]
        chave = str(aula["id"])
        comeco = time.time()
        prog["em_andamento"] = {"msg_id": aula["id"], "tag": aula["tag"], "titulo": aula["titulo"], "modulo": aula["modulo"],
                                "submodulo": "Get Church TV", "size_mb": 0, "inicio": agora(), "etapa": "📥 Baixando legenda"}
        gravar(PROGRESSO, prog)
        try:
            with tempfile.TemporaryDirectory() as tmp:
                cues, origem = baixar_legenda(aula, tmp, prog)
                tamanho = 0
                if not cues:
                    cues, origem, tamanho = whisper(aula, tmp, prog)
        except LimiteYouTube as e:
            prog["pausa"] = {"motivo": "O YouTube pediu uma pausa (limite ou checagem de robô); retoma sozinho", "ate": (datetime.datetime.now() + datetime.timedelta(seconds=espera)).strftime("%H:%M:%S")}
            prog["em_andamento"]["etapa"] = "⏸️ Aguardando o limite do YouTube"
            gravar(PROGRESSO, prog)
            print(f"[bloqueio] {aula['tag']}: espera {espera}s", flush=True)
            time.sleep(espera)
            espera = min(espera * 2, 1800)
            prog["pausa"] = None
            continue
        except subprocess.TimeoutExpired:
            cues, origem, tamanho = None, None, 0
        espera = 300
        if not cues:
            prog["tentativas"][chave] = prog["tentativas"].get(chave, 0) + 1
            prog["falhas"][chave] = {"tag": aula["tag"], "titulo": aula["titulo"], "url": aula["url"], "tentativas": prog["tentativas"][chave]}
            gravar(PROGRESSO, prog)
            continue
        if aula["achado_por"] == "descricao" and contar(cues) / max(aula["duration_seconds"] / 60, 1) < 100:
            # achado só pela descrição e com pouca fala: é louvor, não pregação
            scan["aulas"].remove(aula)
            scan.setdefault("descartadas", []).append({"tag": aula["tag"], "video_id": aula["video_id"], "titulo": aula["titulo"],
                                                        "data": aula["data"], "url": aula["url"], "motivo": "pouca fala para a duração; provável louvor"})
            gravar(VARREDURA, scan)
            prog["em_andamento"] = None
            gravar(PROGRESSO, prog)
            time.sleep(10)
            continue
        arq = escrever(aula, cues, origem)
        prog["falhas"].pop(chave, None)
        if contar(cues) / max(aula["duration_seconds"] / 60, 1) < MIN_PALAVRAS_POR_MIN:
            prog["revisar"].append({"tag": aula["tag"], "titulo": aula["titulo"], "url": aula["url"], "motivo": "pouco texto para a duração"})
        prog["concluidos"].append(aula["id"])
        prog["historico"].append({"id": aula["id"], "tag": aula["tag"], "titulo": aula["titulo"], "fim": agora(),
                                  "segundos": round(time.time() - comeco, 1), "palavras": contar(cues), "origem": origem,
                                  "bytes_texto": arq.stat().st_size, "bytes_audio": tamanho,
                                  "arquivo": arq.relative_to(REPO).as_posix(), "commit": ""})
        etapa(prog, "🚀 Sincronizando Git")
        indice(scan, prog)
        hash_ = sincronizar([arq, PROGRESSO, VARREDURA, OUT / "INDICE.md"],
                            f"feat(cursos): transcrição {aula['tag']} {aula['titulo'][:70]} (Raique Carmelo)")
        prog["historico"][-1]["commit"] = hash_
        prog["em_andamento"] = None
        gravar(PROGRESSO, prog)
        time.sleep(10)  # ritmo baixo para não acionar o bloqueio do YouTube
    prog.update(em_andamento=None, fim=agora())
    gravar(PROGRESSO, prog)
    indice(scan, prog)
    sincronizar([PROGRESSO, VARREDURA, OUT / "INDICE.md"], "docs(cursos): fecha a coleta das pregações de Raique Carmelo")
    print(f"Fim: {len(prog['concluidos'])}/{len(scan['aulas'])}; falhas: {list(prog['falhas'].values())}", flush=True)


if __name__ == "__main__":
    main()
