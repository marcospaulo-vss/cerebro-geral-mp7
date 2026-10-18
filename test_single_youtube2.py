#!/usr/bin/env python3
import subprocess, time, json, sys, argparse, os, random
from pathlib import Path
# Ensure UTF-8 output on Windows consoles
sys.stdout.reconfigure(encoding='utf-8')

# Directories
BASE_DIR = Path(__file__).parent
TEMP_DIR = BASE_DIR / "temp_youtube"
TRANS_DIR = BASE_DIR / "transcricoes_youtube"
TEMP_DIR.mkdir(exist_ok=True)
TRANS_DIR.mkdir(exist_ok=True)

YT_DLP = r"C:\\Users\\marco\\AppData\\Local\\Programs\\Python\\Python312\\Scripts\\yt-dlp.exe"
PYTHON = r"C:\\Users\\marco\\AppData\\Local\\Programs\\Python\\Python312\\python.exe"

# ------------------------------------------------------------
# Helper utilities
# ------------------------------------------------------------

def run_cmd(args, cwd=None, capture_output=True, text=True):
    """Run a command list synchronously and return (proc, elapsed)."""
    start = time.time()
    proc = subprocess.run(args, cwd=cwd, capture_output=capture_output, text=text)
    elapsed = time.time() - start
    return proc, elapsed

def download_with_timeout(args, timeout_sec, cwd=None):
    """Run yt‑dlp with a timeout. On timeout the partial file is deleted."""
    start = time.time()
    try:
        proc = subprocess.run(args, cwd=cwd, capture_output=True, text=True, timeout=timeout_sec)
        elapsed = time.time() - start
        return proc, elapsed, False  # not timed out
    except subprocess.TimeoutExpired as e:
        # Cleanup partial file (yt‑dlp writes to the target path)
        target = args[args.index("-o") + 1]
        # Resolve possible pattern %(id)s etc.
        # yt‑dlp may have created a temporary file; we remove anything matching the pattern prefix.
        try:
            for f in os.listdir(cwd or "."):
                if f.startswith(Path(target).stem):
                    os.remove(Path(cwd or ".") / f)
        except Exception:
            pass
        elapsed = time.time() - start
        return None, elapsed, True

# ------------------------------------------------------------
# Subtitle handling
# ------------------------------------------------------------

def download_subtitles(video_id, url, use_cookies=False, lang="pt"):
    """Tenta baixar legendas em *lang* (padrão pt). Retorna (found, path, elapsed)."""
    args = [YT_DLP, "--write-sub", "--skip-download", "--write-auto-sub", f"--sub-lang={lang}", "-o", f"{TEMP_DIR}/%(id)s.%(ext)s", url]
    if use_cookies:
        args.insert(2, "--cookies-from-browser")
        args.insert(3, BROWSER)
    elif COOKIES_FILE:
        args.insert(2, "--cookies")
        args.insert(3, COOKIES_FILE)
    start = time.time()
    try:
        proc = subprocess.run(args, capture_output=True, text=True, timeout=120)
    except subprocess.TimeoutExpired:
        print("[Subtitle] timeout ao baixar legendas.", flush=True)
        return False, None, 120.0
    elapsed = time.time() - start
    sub_path = TEMP_DIR / f"{video_id}.{lang}.vtt"
    if sub_path.exists():
        return True, sub_path, elapsed
    if "no subtitles" in proc.stderr.lower() or "no sub" in proc.stderr.lower():
        return False, None, elapsed
    return False, None, elapsed

def download_any_subtitle(video_id, url, use_cookies=False):
    """Download the first available subtitle (any language). Returns (found, path, lang, elapsed)."""
    args = [YT_DLP, "--write-sub", "--skip-download", "--write-auto-sub", "-o", f"{TEMP_DIR}/%(id)s.%(ext)s", url]
    if use_cookies:
        args.insert(2, "--cookies-from-browser")
        args.insert(3, BROWSER)
    proc, elapsed = run_cmd(args)
    # Find any .vtt file created
    for f in TEMP_DIR.iterdir():
        if f.name.startswith(video_id) and f.suffix == ".vtt":
            # infer language from filename if present (yt‑dlp may add .en etc.)
            parts = f.stem.split('.')
            lang = parts[1] if len(parts) > 1 else "unknown"
            return True, f, lang, elapsed
    return False, None, None, elapsed

# ------------------------------------------------------------
# Translation (English → Portuguese) using googletrans
# ------------------------------------------------------------
from googletrans import Translator
translator = Translator()

def translate_vtt_to_md(vtt_path, target_lang="pt"):
    """Read VTT, translate each caption text, and write a simple MD file."""
    md_path = vtt_path.with_suffix('.md')
    with open(vtt_path, 'r', encoding='utf-8') as src, open(md_path, 'w', encoding='utf-8') as dst:
        buffer = []
        for line in src:
            line = line.strip()
            if not line or line.startswith('NOTE') or '-->' in line:
                continue
            buffer.append(line)
        full_text = " ".join(buffer)
        try:
            translated = translator.translate(full_text, dest=target_lang).text
        except Exception as e:
            print(f"[Translation] falhou: {e}", flush=True)
            translated = full_text
        dst.write(translated + "\n")
    return md_path

# ------------------------------------------------------------
# API fallback (youtube‑transcript‑api)
# ------------------------------------------------------------
def fallback_subtitles_api(video_id):
    """Fallback via youtube-transcript-api is unavailable in this environment.
    This stub logs the limitation and returns False.
    """
    print("[API fallback] indisponível no ambiente atual", flush=True)
    return False, None

# ------------------------------------------------------------
# Audio download with timeout
# ------------------------------------------------------------
def download_audio(video_id, url, use_cookies=False):
    """Download best audio (m4a) with optional cookies and timeout handling."""
    # Adiciona um User-Agent para reduzir a chance de bloqueio por detecção de bot
    args = [
        YT_DLP,
        "--user-agent",
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0 Safari/537.36",
        "-f",
        "bestaudio[ext=m4a]/bestaudio",
        "-o",
        f"{TEMP_DIR}/%(id)s.%(ext)s",
        url,
    ]
    if use_cookies:
        args.insert(2, "--cookies-from-browser")
        args.insert(3, BROWSER)
    elif COOKIES_FILE:
        args.insert(2, "--cookies")
        args.insert(3, COOKIES_FILE)
    timeout_sec = 300
    proc, elapsed, timed_out = download_with_timeout(args, timeout_sec, cwd=BASE_DIR)
    if timed_out:
        print(f"[Audio] timeout after {elapsed:.2f}s, abortando download.", flush=True)
        return False, None, elapsed, None
    audio_path = TEMP_DIR / f"{video_id}.m4a"
    if audio_path.exists():
        size_mb = audio_path.stat().st_size / (1024 * 1024)
        return True, audio_path, elapsed, size_mb
    return False, None, elapsed, None

# ------------------------------------------------------------
# Transcription
# ------------------------------------------------------------
def transcribe_audio(audio_path):
    from faster_whisper import WhisperModel
    model = WhisperModel("base", device="cpu", compute_type="int8", cpu_threads=4)
    start = time.time()
    segments, _ = model.transcribe(str(audio_path), language="pt", beam_size=1)
    elapsed = time.time() - start
    out_path = TRANS_DIR / (audio_path.stem + ".md")
    with open(out_path, "w", encoding="utf-8") as f:
        for s in segments:
            f.write(s.text + "\n")
    return elapsed, out_path

# ------------------------------------------------------------
# Processing a single video
# ------------------------------------------------------------
def process_video(video_id, url, use_cookies=False):
    print(f"Processing video {video_id} ({url})", flush=True)
    # 1. Try PT subtitles via yt‑dlp
    has_sub, sub_path, sub_time = download_subtitles(video_id, url, use_cookies, lang="pt")
    if has_sub:
        print(f"[Subtitle PT] baixada em {sub_time:.2f}s -> {sub_path.name}", flush=True)
        with open(sub_path, "r", encoding="utf-8") as f:
            for _ in range(3):
                line = f.readline()
                if not line:
                    break
                print(line.strip(), flush=True)
        return
    # 2. Fallback: any subtitle + translate
    any_ok, any_path, any_lang, any_time = download_any_subtitle(video_id, url, use_cookies)
    if any_ok:
        print(f"[Subtitle {any_lang}] baixada em {any_time:.2f}s -> {any_path.name}", flush=True)
        if any_lang != "pt":
            md_path = translate_vtt_to_md(any_path, target_lang="pt")
            print(f"[Translation] salvou tradução em {md_path.name}", flush=True)
            with open(md_path, "r", encoding="utf-8") as f:
                for _ in range(3):
                    line = f.readline()
                    if not line:
                        break
                    print(line.strip(), flush=True)
        else:
            with open(any_path, "r", encoding="utf-8") as f:
                for _ in range(3):
                    line = f.readline()
                    if not line:
                        break
                    print(line.strip(), flush=True)
        return
    # 3. API fallback (PT)
    api_ok, api_path = fallback_subtitles_api(video_id)
    if api_ok:
        print(f"[API] legenda PT obtida -> {api_path.name}", flush=True)
        with open(api_path, "r", encoding="utf-8") as f:
            for _ in range(3):
                line = f.readline()
                if not line:
                    break
                print(line.strip(), flush=True)
        return
    # 4. Download audio & transcribe
    ok, audio_path, audio_time, audio_mb = download_audio(video_id, url, use_cookies)
    if not ok:
        print("[Audio] falha ao baixar áudio.", flush=True)
        return
    print(f"[Audio] baixado em {audio_time:.2f}s ({audio_mb:.2f} MB) -> {audio_path.name}", flush=True)
    trans_time, out_path = transcribe_audio(audio_path)
    print(f"[Transcription] concluída em {trans_time:.2f}s, salva em {out_path.name}", flush=True)
    with open(out_path, "r", encoding="utf-8") as f:
        for _ in range(3):
            line = f.readline()
            if not line:
                break
            print(line.strip(), flush=True)

# ------------------------------------------------------------
# Main entry point
# ------------------------------------------------------------
def main():
    parser = argparse.ArgumentParser(description="Download subtitles/audio from YouTube e transcrever.")
    parser.add_argument("--browser", default="edge", help="Nome do navegador para usar com --cookies-from-browser (ex.: edge ou chrome)")
    parser.add_argument("--batch", action="store_true", help="Processar playlist a partir de youtube_links.json")
    parser.add_argument("--use-cookies", action="store_true", help="Usar cookies do navegador aberto")
    parser.add_argument("--cookies-file", type=str, help="Caminho para arquivo Netscape de cookies (opcional)")
    parser.add_argument("--url", type=str, help="URL de vídeo único (quando --batch não for usado)")
    args = parser.parse_args()
    # Variável global opcional para uso nas funções de download
    global COOKIES_FILE, BROWSER
    COOKIES_FILE = args.cookies_file if args.cookies_file else None
    BROWSER = args.browser.lower() if args.browser else "edge"

    if args.batch:
        links_file = BASE_DIR / "youtube_links.json"
        if not links_file.exists():
            print("[Erro] youtube_links.json não encontrado.", flush=True)
            sys.exit(1)
        with open(links_file, "r", encoding="utf-8") as f:
            data = json.load(f)
        for entry in data.get("videos", []):
            url = entry["url"]
            video_id = url.split("v=")[-1].split("&")[0]
            process_video(video_id, url, use_cookies=args.use_cookies)
            time.sleep(random.uniform(2,5))  # pausa aleatória para evitar bloqueios
    else:
        if not args.url:
            print("[Erro] URL do vídeo é obrigatória quando --batch não é usado.", flush=True)
            sys.exit(1)
        url = args.url
        video_id = url.split("v=")[-1].split("&")[0]
        process_video(video_id, url, use_cookies=args.use_cookies)

if __name__ == "__main__":
    main()
