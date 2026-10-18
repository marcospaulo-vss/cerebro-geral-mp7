#!/usr/bin/env python3
"""Gera um arquivo youtube_links.json a partir de uma URL de playlist.

Uso:
    python generate_playlist_json.py --playlist <URL da playlist>

O script usa yt-dlp para obter a lista de vídeos da playlist e cria um
arquivo JSON no formato esperado por `test_single_youtube2.py`:

```json
{
    "videos": [
        {"url": "https://www.youtube.com/watch?v=ID1"},
        {"url": "https://www.youtube.com/watch?v=ID2"}
    ]
}
```
"""
import json, subprocess, argparse, sys, os
from pathlib import Path

BASE_DIR = Path(__file__).parent
YT_DLP = r"C:\\Users\\marco\\AppData\\Local\\Programs\\Python\\Python312\\Scripts\\yt-dlp.exe"

def fetch_playlist_videos(playlist_url: str):
    """Retorna lista de URLs de vídeos da playlist usando yt-dlp.
    Utiliza a opção `-J` (JSON) e `--flat-playlist` para obter apenas os IDs.
    """
    cmd = [YT_DLP, "--flat-playlist", "-J", playlist_url]
    result = subprocess.run(cmd, capture_output=True, text=True)
    if result.returncode != 0:
        print(f"[Erro] yt-dlp falhou: {result.stderr}", flush=True)
        sys.exit(1)
    data = json.loads(result.stdout)
    entries = data.get("entries", [])
    video_urls = []
    for entry in entries:
        vid = entry.get("id")
        if vid:
            video_urls.append(f"https://www.youtube.com/watch?v={vid}")
    return video_urls

def main():
    parser = argparse.ArgumentParser(description="Gera youtube_links.json a partir de uma playlist")
    parser.add_argument("--playlist", required=True, help="URL da playlist do YouTube")
    parser.add_argument("--output", default="youtube_links.json", help="Nome do arquivo de saída (default: youtube_links.json)")
    args = parser.parse_args()

    urls = fetch_playlist_videos(args.playlist)
    out_path = BASE_DIR / args.output
    with open(out_path, "w", encoding="utf-8") as f:
        json.dump({"videos": [{"url": u} for u in urls]}, f, ensure_ascii=False, indent=2)
    print(f"[Sucesso] {len(urls)} vídeos escritos em {out_path}")

if __name__ == "__main__":
    main()
