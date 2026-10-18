#!/usr/bin/env python3
"""
Processa a playlist completa de 31 vídeos (Prova de Fogo).
Com retry automático contra rate limits (HTTP 429) e suporte a pt e pt-BR.
"""

import os
import sys
import re
import time
import json
import shutil
import subprocess
from pathlib import Path

if sys.platform.startswith('win'):
    try:
        sys.stdout.reconfigure(encoding='utf-8')
    except Exception:
        pass

BASE_DIR = Path(__file__).resolve().parent
TEMP_DIR = BASE_DIR / "temp_youtube"
OUTPUT_DIR = BASE_DIR / "transcricoes_youtube" / "Playlist_Obsidian"
COOKIES_FILE = r"C:\temp\youtube_cookies.txt"
PLAYLIST_URL = "https://www.youtube.com/playlist?list=PL7oLu8NfQd84_gsyqBVSVgUmCCgcvSZMx"

TEMP_DIR.mkdir(parents=True, exist_ok=True)
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

def find_executable(name):
    found = shutil.which(name)
    if found:
        return found
    py_dir = Path(sys.executable).parent
    for candidate in [py_dir / name, py_dir / f"{name}.exe", py_dir / "Scripts" / f"{name}.exe"]:
        if candidate.exists():
            return str(candidate)
    return name

YT_DLP = find_executable("yt-dlp")

def limpar_vtt(vtt_path):
    try:
        raw = vtt_path.read_text(encoding='utf-8')
    except Exception:
        raw = vtt_path.read_text(encoding='latin-1', errors='ignore')

    clean_lines = []
    seen = set()

    for line in raw.splitlines():
        line = line.strip()
        if not line or line.startswith('WEBVTT') or line.startswith('Kind') or line.startswith('Language'):
            continue
        if '-->' in line or 'align:' in line:
            continue
        clean = re.sub(r'<[^>]+>', '', line).strip()
        clean = clean.replace('&nbsp;', ' ').replace('[ __ ]', '[censurado]')
        if not clean:
            continue
        if clean not in seen:
            clean_lines.append(clean)
            seen.add(clean)

    full_text = ' '.join(clean_lines)
    words = full_text.split()
    paragraphs = []
    chunk = []
    for w in words:
        chunk.append(w)
        if len(chunk) >= 80:
            paragraphs.append(' '.join(chunk))
            chunk = []
    if chunk:
        paragraphs.append(' '.join(chunk))

    return '\n\n'.join(paragraphs)

def obter_videos_playlist():
    print("🔍 Obtendo lista de vídeos da playlist...", flush=True)
    cmd = [
        YT_DLP,
        "--flat-playlist",
        "--dump-single-json",
        "--cookies", COOKIES_FILE,
        PLAYLIST_URL
    ]
    proc = subprocess.run(cmd, capture_output=True, text=True, timeout=90)
    if proc.returncode != 0:
        print(f"Erro ao obter playlist: {proc.stderr}", flush=True)
        return []
    data = json.loads(proc.stdout)
    entries = data.get("entries", [])
    print(f"📋 Encontrados {len(entries)} vídeos na playlist: {data.get('title')}", flush=True)
    return entries

def baixar_legenda_pt(video_id, url, retries=3):
    """Baixa legenda em português com retry e backoff em caso de 429."""
    target_pattern = f"{TEMP_DIR}/{video_id}.%(ext)s"
    cmd = [
        YT_DLP,
        "--write-auto-sub",
        "--sub-lang", "pt,pt-BR,pt-orig,pt-BR-orig",
        "--sub-format", "vtt",
        "--skip-download",
        "-o", target_pattern,
        "--cookies", COOKIES_FILE,
        url
    ]
    for attempt in range(1, retries + 1):
        proc = subprocess.run(cmd, capture_output=True, text=True, timeout=45)
        for f in TEMP_DIR.iterdir():
            if f.name.startswith(video_id) and f.suffix == ".vtt":
                return f
        if "429" in proc.stderr or "Too Many Requests" in proc.stderr:
            wait_s = attempt * 5
            print(f"      [429 detectado] Aguardando {wait_s}s antes de retentar...", flush=True)
            time.sleep(wait_s)
        else:
            time.sleep(2)
    return None

def main():
    entries = obter_videos_playlist()
    if not entries:
        print("❌ Nenhum vídeo encontrado.")
        return

    total = len(entries)
    sucessos = 0

    print(f"\n🚀 Verificando e completando 31 vídeos (com pausa inteligente anti-429)...\n")

    for idx, item in enumerate(entries, 1):
        vid = item.get("id")
        titulo_original = item.get("title", f"Video_{vid}").strip()
        url = f"https://www.youtube.com/watch?v={vid}"

        safe_title = "".join(c for c in titulo_original if c.isalnum() or c in (" ", "_", "-")).strip().replace(" ", "_")
        safe_title = safe_title[:55]
        nome_arquivo = f"Video_{idx:02d}_{safe_title}.md"
        caminho_final = OUTPUT_DIR / nome_arquivo

        # Verifica se já está concluído com conteúdo válido
        if caminho_final.exists():
            conteudo_existente = caminho_final.read_text(encoding='utf-8')
            if "## 📝 Transcrição Completa em Português" in conteudo_existente and len(conteudo_existente) > 500:
                print(f"[{idx:02d}/{total:02d}] ⏩ Já transcrito com sucesso: {titulo_original[:40]}...", flush=True)
                sucessos += 1
                continue

        print(f"[{idx:02d}/{total:02d}] ⚡ Puxando Vídeo {idx}: {titulo_original} ({vid})...", flush=True)

        inicio = time.time()
        vtt = baixar_legenda_pt(vid, url)
        
        if vtt and vtt.exists():
            texto = limpar_vtt(vtt)
            duracao = time.time() - inicio

            conteudo = f"""# [Vídeo {idx} de {total}] {titulo_original}

- **Posição na Playlist:** Vídeo {idx} de {total}
- **Título Original:** {titulo_original}
- **URL do Vídeo:** {url}
- **ID do YouTube:** `{vid}`
- **Idioma da Legenda:** Português (pt / pt-BR)
- **Tempo de Extração:** {duracao:.2f}s

---

## 📝 Transcrição Completa em Português

{texto}
"""
            caminho_final.write_text(conteudo, encoding='utf-8')
            print(f"   ✅ Sucesso em {duracao:.2f}s! Salvo: {nome_arquivo}", flush=True)
            sucessos += 1
            try:
                os.remove(vtt)
            except Exception:
                pass
        else:
            print(f"   ⚠️ Legenda PT não obtida para {vid}.", flush=True)

        # Pausa preventiva de 3.5s entre vídeos para não estourar limite do YouTube
        time.sleep(3.5)

    # Regerar índice da playlist
    indice_linhas = [
        "# 📚 Índice da Playlist: Mastering Obsidian (31 Vídeos)\n",
        f"- **Total de Vídeos:** {total}",
        f"- **Playlist URL:** {PLAYLIST_URL}\n",
        "| # | Vídeo | Título | Arquivo Markdown | Status |",
        "|---|-------|--------|------------------|--------|"
    ]
    for idx, item in enumerate(entries, 1):
        vid = item.get("id")
        titulo_original = item.get("title", f"Video_{vid}").strip()
        safe_title = "".join(c for c in titulo_original if c.isalnum() or c in (" ", "_", "-")).strip().replace(" ", "_")[:55]
        nome_arquivo = f"Video_{idx:02d}_{safe_title}.md"
        caminho_final = OUTPUT_DIR / nome_arquivo
        status = "✅ Completo" if (caminho_final.exists() and len(caminho_final.read_text(encoding='utf-8')) > 500) else "⏳ Pendente"
        indice_linhas.append(f"| {idx:02d} | Vídeo {idx} de {total} | {titulo_original} | [{nome_arquivo}]({nome_arquivo}) | {status} |")

    indice_file = OUTPUT_DIR / "00_INDICE_DA_PLAYLIST.md"
    indice_file.write_text("\n".join(indice_linhas), encoding='utf-8')

    print("\n" + "="*60)
    print(f"🏁 PROVA DE FOGO CONCLUÍDA! {sucessos}/{total} vídeos transcritos com sucesso.")
    print(f"📁 Pasta de destino: {OUTPUT_DIR}")
    print(f"📄 Índice mestre: {indice_file.name}")
    print("="*60 + "\n")

if __name__ == "__main__":
    main()
