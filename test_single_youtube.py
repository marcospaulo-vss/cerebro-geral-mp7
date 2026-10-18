import json, subprocess, time, os, sys
from pathlib import Path

# Paths
BASE_DIR = Path(__file__).parent
TEMP_DIR = BASE_DIR / "temp_youtube"
TRANS_DIR = BASE_DIR / "transcricoes_youtube"
TEMP_DIR.mkdir(exist_ok=True)
TRANS_DIR.mkdir(exist_ok=True)

YT_DLP = r"C:\Users\marco\AppData\Local\Programs\Python\Python312\Scripts\yt-dlp.exe"
PYTHON = r"C:\Users\marco\AppData\Local\Programs\Python\Python312\python.exe"

# Helper to run a shell command and capture output
def run_cmd(cmd, cwd=None):
    start = time.time()
    proc = subprocess.run(cmd, cwd=cwd, shell=True, capture_output=True, text=True)
    elapsed = time.time() - start
    return proc, elapsed

# Download Portuguese subtitles (if any) using cookies from browser (Chrome/Edge)
def download_subtitles(video_id, url, retries=3, delay=5):
    for attempt in range(1, retries + 1):
        cmd = f'"{YT_DLP}" --cookies-from-browser chrome --write-sub --skip-download --sub-lang pt -o "{TEMP_DIR}/%(id)s.%(ext)s" {url}'
        proc, elapsed = run_cmd(cmd)
        sub_path = TEMP_DIR / f"{video_id}.pt.vtt"
        if sub_path.exists():
            size = sub_path.stat().st_size / (1024*1024)
            return True, elapsed, size, sub_path
        # If not found, maybe subtitle simply doesn't exist – break early
        if b'no subtitles' in proc.stderr.lower() or b'no sub' in proc.stderr.lower():
            return False, elapsed, 0, None
        # Otherwise, retry on HTTP errors (429, 503, etc.)
        if attempt < retries:
            print(f"[Subtitle] tentativa {attempt} falhou ({proc.stderr.strip()[:120]}) – aguardando {delay}s")
            time.sleep(delay)
    return False, elapsed, 0, None

# Download audio fallback, also using cookies
def download_audio(video_id, url, retries=3, delay=5):
    for attempt in range(1, retries + 1):
        cmd = f'"{YT_DLP}" --cookies-from-browser chrome -f "bestaudio[ext=m4a]/bestaudio" -o "{TEMP_DIR}/%(id)s.%(ext)s" {url}'
        proc, elapsed = run_cmd(cmd)
        audio_path = TEMP_DIR / f"{video_id}.m4a"
        if audio_path.exists():
            size = audio_path.stat().st_size / (1024*1024)
            return True, elapsed, size, audio_path
        # Retry on transient errors
        if attempt < retries:
            print(f"[Audio] tentativa {attempt} falhou ({proc.stderr.strip()[:120]}) – aguardando {delay}s")
            time.sleep(delay)
    return False, elapsed, 0, None

# Transcribe using Whisper base (int8, 4 threads)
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

def main():
    url = "https://www.youtube.com/watch?v=37IWoKFC6t4&t=305s"
    video_id = url.split("v=")[1].split("&")[0]
    print(f"Processing video ID {video_id} ({url})")

    # 1. Try subtitles first
    has_sub, sub_time, sub_mb, sub_path = download_subtitles(video_id, url)
    if has_sub:
        print(f"Subtitle downloaded in {sub_time:.2f}s ({sub_mb:.2f} MB) -> {sub_path.name}")
        print("Subtitle preview (first 3 lines):")
        with open(sub_path, "r", encoding="utf-8") as f:
            for _ in range(3):
                line = f.readline()
                if not line:
                    break
                print(line.strip())
        return

    # 2. Fallback to audio
    ok, audio_time, audio_mb, audio_path = download_audio(video_id, url)
    if not ok:
        print("Failed to download audio after retries.")
        return
    print(f"Audio downloaded in {audio_time:.2f}s ({audio_mb:.2f} MB) -> {audio_path.name}")
    trans_time, out_path = transcribe_audio(audio_path)
    print(f"Transcribed in {trans_time:.2f}s, saved to {out_path.name}")
    print("Transcript preview (first 3 lines):")
    with open(out_path, "r", encoding="utf-8") as f:
        for _ in range(3):
            line = f.readline()
            if not line:
                break
            print(line.strip())

if __name__ == "__main__":
    main()
