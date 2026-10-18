#!/usr/bin/env python3
"""
=============================================================================
TRANSCRITOR UNIVERSAL DE YOUTUBE (Windows / macOS / Linux)
=============================================================================
Extrai transcrições completas e limpas de vídeos ou playlists do YouTube:
1. Extração Instantânea (2 a 5 segundos): Baixa legendas oficiais/automáticas
   sem gastar 1 centavo de API e sem consumir GPU/CPU pesada.
2. Limpeza Inteligente: Converte VTT em Markdown limpo, sem timestamps
   duplicados, sem tags <c> e formatado em parágrafos.
3. Fallback Automático via Whisper: Se o vídeo não tiver nenhuma legenda,
   baixa o áudio otimizado e transcreve localmente via Faster-Whisper.
4. Compatibilidade Total: Roda em Windows, Mac (Intel e Apple Silicon M1/M2/M3/M4)
   e Linux sem alterar nenhuma linha de código.
=============================================================================
"""

import os
import sys
import re
import time
import json
import shutil
import random
import argparse
import subprocess
from pathlib import Path

# Ajustar saída do console para UTF-8 (compatível com Windows e Mac)
if sys.platform.startswith('win'):
    try:
        sys.stdout.reconfigure(encoding='utf-8')
    except Exception:
        pass

# Diretórios padrão
BASE_DIR = Path(__file__).resolve().parent
TEMP_DIR = BASE_DIR / "temp_youtube"
OUTPUT_DIR = BASE_DIR / "transcricoes_youtube"

TEMP_DIR.mkdir(parents=True, exist_ok=True)
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

def find_executable(name):
    """Localiza o binário no PATH ou no ambiente Python atual."""
    found = shutil.which(name)
    if found:
        return found
    # Tenta procurar na pasta Scripts/bin do Python atual
    py_dir = Path(sys.executable).parent
    for candidate in [py_dir / name, py_dir / f"{name}.exe", py_dir / "Scripts" / f"{name}.exe", py_dir / "bin" / name]:
        if candidate.exists():
            return str(candidate)
    return name

YT_DLP = find_executable("yt-dlp")

def limpar_vtt_para_texto(vtt_path):
    """Lê um arquivo .vtt do YouTube e retorna o texto limpo, sem poluição."""
    try:
        raw = vtt_path.read_text(encoding='utf-8')
    except Exception:
        raw = vtt_path.read_text(encoding='latin-1', errors='ignore')

    clean_lines = []
    seen = set()

    for line in raw.splitlines():
        line = line.strip()
        if not line:
            continue
        if line.startswith('WEBVTT') or line.startswith('Kind') or line.startswith('Language'):
            continue
        if '-->' in line or 'align:' in line:
            continue
        # Remove tags internas do YouTube ex: <00:00:02.120><c> palavra</c>
        clean = re.sub(r'<[^>]+>', '', line).strip()
        clean = clean.replace('&nbsp;', ' ').replace('[ __ ]', '[censurado]')
        if not clean:
            continue
        if clean not in seen:
            clean_lines.append(clean)
            seen.add(clean)

    full_text = ' '.join(clean_lines)
    # Quebrar em blocos de leitura confortável (~80 palavras)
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

def salvar_markdown(video_id, titulo, texto, url, metodo):
    """Gera o arquivo Markdown final pronto para consumo ou IA."""
    # Sanitiza título para nome de arquivo seguro
    safe_title = "".join(c for c in titulo if c.isalnum() or c in (" ", "_", "-")).strip().replace(" ", "_")
    safe_title = safe_title[:60] if safe_title else video_id
    out_file = OUTPUT_DIR / f"{safe_title}_{video_id}.md"

    md_content = f"""# {titulo}

- **URL:** {url}
- **ID do Vídeo:** `{video_id}`
- **Método de Extração:** {metodo}
- **Data:** {time.strftime('%Y-%m-%d %H:%M:%S')}

---

## 📝 Transcrição Completa

{texto}
"""
    out_file.write_text(md_content, encoding='utf-8')
    return out_file

def extrair_metadados_video(url, cookies_file=None, browser=None):
    """Pega título e ID do vídeo via yt-dlp sem baixar nada."""
    args = [YT_DLP, "--dump-single-json", "--flat-playlist", url]
    if cookies_file:
        args.extend(["--cookies", cookies_file])
    elif browser:
        args.extend(["--cookies-from-browser", browser])

    try:
        proc = subprocess.run(args, capture_output=True, text=True, timeout=30)
        if proc.returncode == 0:
            data = json.loads(proc.stdout)
            return data.get("id"), data.get("title", "Sem Titulo")
    except Exception:
        pass
    
    # Fallback simples pelo URL
    vid = url.split("v=")[-1].split("&")[0] if "v=" in url else url.split("/")[-1]
    return vid, f"Video_{vid}"

def baixar_legendas_instantaneas(video_id, url, cookies_file=None, browser=None, lang="pt"):
    """Tenta baixar legenda em português (manual ou auto-gerada). Retorna caminho ou None."""
    target_pattern = f"{TEMP_DIR}/{video_id}.%(ext)s"
    args = [
        YT_DLP,
        "--write-sub",
        "--write-auto-sub",
        f"--sub-lang={lang},pt-orig,pt-BR,pt-PT",
        "--skip-download",
        "--sub-format=vtt",
        "-o", target_pattern,
        url
    ]
    if cookies_file:
        args.extend(["--cookies", cookies_file])
    elif browser:
        args.extend(["--cookies-from-browser", browser])

    try:
        subprocess.run(args, capture_output=True, text=True, timeout=45)
    except subprocess.TimeoutExpired:
        return None

    # Encontra o arquivo gerado
    for f in TEMP_DIR.iterdir():
        if f.name.startswith(video_id) and f.suffix == ".vtt":
            return f
    return None

def transcrever_audio_whisper(video_id, url, cookies_file=None, browser=None):
    """Fallback: baixa áudio e transcreve localmente via faster-whisper."""
    print(f"   🎙️ [Whisper Fallback] Vídeo sem legenda. Baixando áudio para transcrição local...", flush=True)
    audio_path = TEMP_DIR / f"{video_id}.m4a"
    args = [
        YT_DLP,
        "-f", "bestaudio[ext=m4a]/bestaudio",
        "-o", str(audio_path),
        url
    ]
    if cookies_file:
        args.extend(["--cookies", cookies_file])
    elif browser:
        args.extend(["--cookies-from-browser", browser])

    subprocess.run(args, capture_output=True, text=True, timeout=300)
    if not audio_path.exists():
        print("   ❌ Erro ao baixar áudio.", flush=True)
        return None

    print(f"   🧠 Carregando Faster-Whisper (modelo base)...", flush=True)
    try:
        from faster_whisper import WhisperModel
        # No Mac ou PC com CPU, 'int8' é ultra leve e rápido
        model = WhisperModel("base", device="cpu", compute_type="int8", cpu_threads=4)
        segments, _ = model.transcribe(str(audio_path), language="pt", beam_size=1)
        textos = [s.text.strip() for s in segments]
        texto_final = " ".join(textos)
        
        # Remove arquivo de áudio para economizar espaço
        if audio_path.exists():
            os.remove(audio_path)
            
        return texto_final
    except Exception as e:
        print(f"   ❌ Falha na transcrição Whisper: {e}", flush=True)
        return None

def processar_um_video(url, cookies_file=None, browser=None):
    """Executa a esteira completa para 1 vídeo."""
    print(f"\n▶️ Processando: {url}", flush=True)
    video_id, titulo = extrair_metadados_video(url, cookies_file, browser)
    print(f"   📌 Título: {titulo} (ID: {video_id})", flush=True)

    inicio = time.time()
    
    # 1. Tentativa de Legenda Instantânea
    vtt = baixar_legendas_instantaneas(video_id, url, cookies_file, browser, lang="pt")
    if vtt and vtt.exists():
        texto = limpar_vtt_para_texto(vtt)
        duracao = time.time() - inicio
        md = salvar_markdown(video_id, titulo, texto, url, "Legenda Instantânea YouTube (0 tokens)")
        print(f"   ⚡ SUCESSO INSTANTÂNEO em {duracao:.2f}s! Salvo em:\n      {md.name}", flush=True)
        # Deleta temporário
        try:
            os.remove(vtt)
        except Exception:
            pass
        return True

    # 2. Fallback: Whisper Local
    texto_whisper = transcrever_audio_whisper(video_id, url, cookies_file, browser)
    if texto_whisper:
        duracao = time.time() - inicio
        md = salvar_markdown(video_id, titulo, texto_whisper, url, "Faster-Whisper Local (Fallback)")
        print(f"   🎉 Concluído via Whisper em {duracao:.2f}s! Salvo em:\n      {md.name}", flush=True)
        return True

    print(f"   ⚠️ Não foi possível transcrever o vídeo {video_id}.", flush=True)
    return False

def extrair_videos_playlist(playlist_url, cookies_file=None, browser=None):
    """Extrai todas as URLs de uma playlist do YouTube."""
    print(f"🔍 Escaneando playlist: {playlist_url}...", flush=True)
    args = [YT_DLP, "--flat-playlist", "--dump-single-json", playlist_url]
    if cookies_file:
        args.extend(["--cookies", cookies_file])
    elif browser:
        args.extend(["--cookies-from-browser", browser])

    proc = subprocess.run(args, capture_output=True, text=True, timeout=60)
    if proc.returncode != 0:
        print(f"Erro ao obter playlist: {proc.stderr}", flush=True)
        return []

    data = json.loads(proc.stdout)
    entries = data.get("entries", [])
    urls = []
    for entry in entries:
        vid = entry.get("id")
        if vid:
            urls.append(f"https://www.youtube.com/watch?v={vid}")
    print(f"📋 Encontrados {len(urls)} vídeos na playlist.", flush=True)
    return urls

def main():
    parser = argparse.ArgumentParser(description="Transcritor Universal de YouTube (Windows, Mac, Linux)")
    parser.add_argument("--url", type=str, help="URL de um vídeo único ou de uma Playlist")
    parser.add_argument("--playlist", action="store_true", help="Força modo playlist")
    parser.add_argument("--cookies-file", type=str, default=None, help="Caminho do arquivo cookies.txt do navegador")
    parser.add_argument("--browser", type=str, default=None, help="Usar cookies do navegador aberto: chrome, edge, safari, brave, firefox")
    parser.add_argument("--batch-file", type=str, default=None, help="Arquivo com lista de URLs (um por linha ou JSON)")
    args = parser.parse_args()

    if not args.url and not args.batch_file:
        parser.print_help()
        print("\nExemplo de uso:")
        print("  python transcritor_youtube.py --url \"https://www.youtube.com/watch?v=9VEJ_UqOH1Q\"")
        print("  python transcritor_youtube.py --url \"https://www.youtube.com/playlist?list=ID\" --playlist")
        print("  python transcritor_youtube.py --url \"...\" --browser chrome")
        return

    urls = []
    if args.url:
        if "playlist" in args.url or args.playlist:
            urls = extrair_videos_playlist(args.url, args.cookies_file, args.browser)
        else:
            urls = [args.url]
    elif args.batch_file:
        p = Path(args.batch_file)
        if p.suffix == ".json":
            data = json.loads(p.read_text(encoding='utf-8'))
            urls = [v["url"] for v in data.get("videos", [])]
        else:
            urls = [l.strip() for l in p.read_text(encoding='utf-8').splitlines() if l.strip()]

    print(f"\n🚀 Iniciando processamento de {len(urls)} vídeo(s)...")
    sucessos = 0
    for idx, u in enumerate(urls, 1):
        print(f"\n--- [{idx}/{len(urls)}] ---")
        if processar_um_video(u, args.cookies_file, args.browser):
            sucessos += 1
        # Pausa leve se for lote
        if len(urls) > 1:
            time.sleep(random.uniform(1.5, 3.0))

    print(f"\n=======================================================")
    print(f"🏁 Finalizado! {sucessos}/{len(urls)} transcrições concluídas.")
    print(f"📁 Arquivos salvos em: {OUTPUT_DIR}")
    print(f"=======================================================\n")

if __name__ == "__main__":
    main()
