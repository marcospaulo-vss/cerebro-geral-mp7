import json, subprocess, time, os, sys
from pathlib import Path

# Paths
BASE_DIR = Path(__file__).parent
LINKS_FILE = BASE_DIR / "youtube_links.json"
TEMP_DIR = BASE_DIR / "temp_youtube"
TRANS_DIR = BASE_DIR / "transcricoes_youtube"
TEMP_DIR.mkdir(exist_ok=True)
TRANS_DIR.mkdir(exist_ok=True)

# Whisper model (base int8, 4 threads)
PYTHON = r"C:\\Users\\marco\\AppData\\Local\\Programs\\Python\\Python312\\python.exe"
WHISPER_SCRIPT = r"C:\\Users\\marco\\OneDrive\\Desktop\\Ia\\cerebro-geral-mp7\\Maestro\\teste_whisper_benchmark.py"

def run_cmd(cmd, cwd=None):
    start = time.time()
    proc = subprocess.run(cmd, cwd=cwd, shell=True, capture_output=True, text=True)
    elapsed = time.time() - start
    return proc, elapsed

def download_subtitles(video_id, url):
    # Try to fetch Portuguese subtitles
    cmd = [
        "yt-dlp",
        "--write-sub",
        "--skip-download",
        "--sub-lang", "pt",
        "-o", str(TEMP_DIR / "%(id)s.%(ext)s"),
        url,
    ]
    proc, elapsed = run_cmd(" ".join(map(str, cmd)))
    sub_path = TEMP_DIR / f"{video_id}.pt.vtt"
    if sub_path.exists():
        size = sub_path.stat().st_size / (1024*1024)
        return True, elapsed, size, sub_path
    return False, elapsed, 0, None

def download_audio(video_id, url):
    cmd = [
        "yt-dlp",
        "-f", "bestaudio[ext=m4a]/bestaudio",
        "-o", str(TEMP_DIR / "%(id)s.%(ext)s"),
        url,
    ]
    proc, elapsed = run_cmd(" ".join(map(str, cmd)))
    audio_path = TEMP_DIR / f"{video_id}.m4a"
    if audio_path.exists():
        size = audio_path.stat().st_size / (1024*1024)
        return elapsed, size, audio_path
    return elapsed, 0, None

def transcribe(audio_path):
    # Use faster-whisper base model directly (avoid extra script)
    from faster_whisper import WhisperModel
    model = WhisperModel("base", device="cpu", compute_type="int8", cpu_threads=4)
    start = time.time()
    segments, _ = model.transcribe(str(audio_path), language="pt", beam_size=1)
    elapsed = time.time() - start
    # Save transcript (first 200 chars)
    txt_path = TRANS_DIR / (audio_path.stem + ".md")
    with open(txt_path, "w", encoding="utf-8") as f:
        for s in segments:
            f.write(s.text + "\n")
    return elapsed, txt_path

def main():
    with open(LINKS_FILE, "r", encoding="utf-8") as f:
        data = json.load(f)
    summary = []
    for entry in data.get("videos", []):
        url = entry["url"]
        video_id = url.split("v=")[-1]
        print(f"\nProcessing {video_id}: {entry.get('title','')}")
        # 1. Try subtitles
        got_sub, sub_time, sub_mb, sub_path = download_subtitles(video_id, url)
        if got_sub:
            print(f"Subtitle downloaded in {sub_time:.2f}s ({sub_mb:.2f} MB)")
            summary.append({"id": video_id, "method": "subtitle", "download_s": sub_time, "size_mb": sub_mb})
            # No transcription needed for subtitles (already text)
            continue
        # 2. Download audio fallback
        audio_time, audio_mb, audio_path = download_audio(video_id, url)
        print(f"Audio downloaded in {audio_time:.2f}s ({audio_mb:.2f} MB)")
        # 3. Transcribe
        trans_time, txt_path = transcribe(audio_path)
        print(f"Transcribed in {trans_time:.2f}s, saved to {txt_path.name}")
        summary.append({"id": video_id, "method": "audio", "download_s": audio_time, "size_mb": audio_mb, "transcribe_s": trans_time})
    # Final report
    print("\n=== FINAL SUMMARY ===")
    for s in summary:
        print(s)

if __name__ == "__main__":
    main()
