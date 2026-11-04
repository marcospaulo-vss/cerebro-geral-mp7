#!/usr/bin/env python3
"""Worker: baixa legendas do YouTube (pt ou en), limpa o VTT e salva em Markdown, um commit por vídeo."""
import json, re, subprocess, tempfile, datetime, time
from pathlib import Path

BASE = Path(__file__).resolve().parent
REPO = BASE.parents[1]
SCAN = json.loads((BASE / "varredura.json").read_text(encoding="utf-8"))
PROG_FILE = BASE / "progresso.json"
OUT = BASE / "transcricoes"


def salvar(prog):
    PROG_FILE.write_text(json.dumps(prog, ensure_ascii=False, indent=2), encoding="utf-8")


def vtt_para_texto(vtt):
    linhas, ultima = [], None
    for l in vtt.splitlines():
        l = l.strip()
        if not l or "-->" in l or l.startswith(("WEBVTT", "Kind:", "Language:", "NOTE")):
            continue
        l = re.sub(r"<[^>]+>", "", l).strip()
        if l and l != ultima:
            linhas.append(l)
            ultima = l
    # legendas automáticas repetem a linha anterior; remove sobreposição
    limpo = []
    for l in linhas:
        if limpo and l.startswith(limpo[-1]):
            limpo[-1] = l
        elif not limpo or l not in limpo[-1]:
            limpo.append(l)
    texto = " ".join(limpo)
    frases = re.split(r"(?<=[.!?])\s+", texto)
    paragrafos, atual = [], []
    for f in frases:
        atual.append(f)
        if len(" ".join(atual)) > 600:
            paragrafos.append(" ".join(atual)); atual = []
    if atual:
        paragrafos.append(" ".join(atual))
    return "\n\n".join(paragrafos)


def baixar_legenda(url, tmp, idioma):
    # uma língua por pedido: pedir várias de uma vez gera 429 no YouTube
    if idioma == "en":
        tentativas = [("--write-subs", "en"), ("--write-subs", "en-US"),
                      ("--write-auto-subs", "en-orig"), ("--write-auto-subs", "en")]
    else:
        tentativas = [("--write-subs", "pt-BR"), ("--write-subs", "pt"),
                      ("--write-auto-subs", "pt-orig"), ("--write-auto-subs", "pt")]
    for rodada in range(3):
        for flag, lang in tentativas:
            subprocess.run(["yt-dlp", "--skip-download", flag, "--sub-langs", lang, "--sleep-requests", "1",
                            "--sub-format", "vtt", "-o", f"{tmp}/%(id)s.%(ext)s", url],
                           capture_output=True, text=True, timeout=180)
            vtts = sorted(Path(tmp).glob("*.vtt"))
            if vtts:
                return vtts[0].read_text(encoding="utf-8", errors="ignore")
        time.sleep(15 * (rodada + 1))
    return None


def whisper_local(url, tmp, prog, idioma):
    """Sem legenda: baixa só o áudio e transcreve no Mac (custo zero)."""
    prog["em_andamento"]["etapa"] = "🎵 Extraindo Áudio"
    salvar(prog)
    subprocess.run(["yt-dlp", "-f", "bestaudio", "-x", "--audio-format", "wav",
                    "--postprocessor-args", "ffmpeg:-ar 16000 -ac 1",
                    "-o", f"{tmp}/audio.%(ext)s", url], capture_output=True, text=True, timeout=1800)
    wav = Path(tmp) / "audio.wav"
    if not wav.exists():
        return None
    prog["em_andamento"]["etapa"] = "✍️ Transcrevendo com Whisper Metal"
    salvar(prog)
    modelo = Path.home() / ".local/share/whisper/ggml-large-v3-turbo-q5_0.bin"
    subprocess.run(["whisper-cli", "-m", str(modelo), "-l", idioma, "-f", str(wav), "-bs", "5", "-otxt",
                    "-of", f"{tmp}/audio", "--prompt", "término, ex, reconquista, manipulação" if idioma == "pt" else "breakup, ex, no contact, manipulation"],
                   capture_output=True, text=True, timeout=7200)
    txt = Path(tmp) / "audio.txt"
    return txt.read_text(encoding="utf-8", errors="ignore") if txt.exists() else None


def git_sync(arquivo, aula):
    subprocess.run(["git", "add", str(arquivo), str(PROG_FILE)], cwd=REPO)
    msg = f"feat(cursos): transcrição {aula['tag']} {aula['titulo']} ({SCAN['rotulo']})\n\nCo-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>"
    subprocess.run(["git", "commit", "-q", "-m", msg], cwd=REPO)
    r = subprocess.run("git pull -q --rebase --autostash && git push -q", shell=True, cwd=REPO,
                       capture_output=True, text=True)
    if r.returncode:
        print(f"[git] falhou em {aula['tag']}: {r.stderr.strip()}", flush=True)


def main():
    OUT.mkdir(exist_ok=True)
    prog = json.loads(PROG_FILE.read_text(encoding="utf-8"))
    falhas = prog["falhas"] = []
    for aula in SCAN["aulas"]:
        if aula["id"] in prog["concluidos"]:
            continue
        prog["em_andamento"] = {"msg_id": aula["id"], "tag": aula["tag"], "titulo": aula["titulo"],
                                "modulo": aula["modulo"], "submodulo": aula["canal"], "size_mb": 0,
                                "etapa": "📥 Baixando legenda"}
        salvar(prog)
        with tempfile.TemporaryDirectory() as tmp:
            if not aula.get("data"):
                r = subprocess.run(["yt-dlp", "--skip-download", "--print", "upload_date", aula["url"]], capture_output=True, text=True, timeout=120)
                aula["data"] = r.stdout.strip().splitlines()[-1] if r.stdout.strip() else ""
            vtt = baixar_legenda(aula["url"], tmp, aula["idioma"])
            bruto = None if vtt else whisper_local(aula["url"], tmp, prog, aula["idioma"])
        if not vtt and not bruto:
            falhas.append(aula["id"])
            salvar(prog)
            continue
        origem = "Legenda do YouTube limpa automaticamente" if vtt else "Transcrito com Whisper local"
        prog["em_andamento"]["etapa"] = "✍️ Limpando a legenda"
        salvar(prog)
        texto = vtt_para_texto(vtt) if vtt else " ".join(bruto.split())
        dur = aula["duration_seconds"]
        canal_yaml = json.dumps(aula["canal"], ensure_ascii=False)
        arq = OUT / f"{aula['id']:03d}-{aula['video_id']}.md"
        arq.write_text(
            f"---\ntipo: transcricao\natualizado: {datetime.date.today()}\nfonte: {aula['url']}\n"
            f"canal: {canal_yaml}\nviews: {aula['views']}\npublicado: {aula['data']}\nduracao: {dur // 60}min{dur % 60:02d}s\nmodulo: {aula['modulo']}\nidioma: {aula['idioma']}\n---\n\n"
            f"# {aula['tag']} {aula['titulo']}\n\nCanal: {aula['canal']} · [vídeo]({aula['url']})\n\n"
            f"> {origem}; pode ter erros de reconhecimento.\n\n{texto}\n",
            encoding="utf-8")
        prog["em_andamento"]["etapa"] = "🚀 Sincronizando Git"
        prog["concluidos"].append(aula["id"])
        salvar(prog)
        git_sync(arq, aula)
        time.sleep(3)  # evita 429 do YouTube
    prog["em_andamento"] = None
    salvar(prog)
    subprocess.run(["git", "add", str(PROG_FILE)], cwd=REPO)
    print(f"Fim: {len(prog['concluidos'])} concluídos, falhas: {falhas}", flush=True)


if __name__ == "__main__":
    main()
