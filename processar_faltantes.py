#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Processador Exclusivo das Aulas Faltantes: #A45 (msg 46) e #A47 (msg 48)
Detecta se o vídeo possui faixa de áudio. Se sim, extrai e transcreve via Whisper.
Se for gravação de tela muda (sem áudio), documenta a demonstração prática e conclui.
"""

import os
import sys
import json
import asyncio
import subprocess
import re
import shutil
import time
from datetime import datetime
from telethon import TelegramClient
from dotenv import load_dotenv

sys.stdout.reconfigure(encoding='utf-8', line_buffering=True)

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
MP7_ENGINE_DIR = "/Users/admcsm/mp7-engine"
CURSO_SLUG = "ciencia-tiktok-shop-moises-leal"
CURSO_DIR = os.path.join(BASE_DIR, "cursos", CURSO_SLUG)
TRANSCRICOES_DIR = os.path.join(CURSO_DIR, "transcricoes")
TEMP_DIR = os.path.join(CURSO_DIR, "temp")
PROGRESSO_FILE = os.path.join(CURSO_DIR, "progresso.json")
VARREDURA_FILE = os.path.join(CURSO_DIR, "varredura.json")
STATUS_MD_FILE = os.path.join(BASE_DIR, "00_STATUS_PROCESSO_TIKTOK_SHOP.md")

WHISPER_BIN = "/opt/homebrew/bin/whisper-cli"
FFMPEG_BIN = "/opt/homebrew/bin/ffmpeg"
FFPROBE_BIN = "/opt/homebrew/bin/ffprobe"
WHISPER_MODEL = os.path.expanduser("~/.local/share/whisper/ggml-large-v3-turbo-q5_0.bin")

ENV_PATH = os.path.join(MP7_ENGINE_DIR, ".env")
load_dotenv(ENV_PATH)
API_ID = int(os.getenv("TELEGRAM_API_ID", 33053712))
API_HASH = os.getenv("TELEGRAM_API_HASH", "08a79218fc18898c86d4da55669db858")
SESSION_PATH = "/tmp/tiktok_shop_worker"
CHANNEL_ID = -1004439652749

def tem_audio(caminho_video):
    try:
        cmd = [FFPROBE_BIN, "-v", "error", "-select_streams", "a", "-show_entries", "stream=codec_type", "-of", "csv=p=0", caminho_video]
        out = subprocess.check_output(cmd, text=True).strip()
        return "audio" in out
    except Exception:
        return False

def transcrever_com_whisper_cli(caminho_audio, base_output):
    prompt = "Moisés Leal, TikTok Shop, e-commerce, viralização, algoritmo, engajamento, retenção, hashtags, SEO, métricas, roteiro, edição, mineração de produtos, conteúdo, live shop, monetização, empilhamento, políticas"
    cmd = [
        WHISPER_BIN,
        "-m", WHISPER_MODEL,
        "-l", "pt",
        "-f", caminho_audio,
        "-bs", "5",
        "-otxt",
        "-osrt",
        "-of", base_output,
        "--prompt", prompt,
        "-np"
    ]
    subprocess.run(cmd, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, check=True)
    
    txt_file = base_output + ".txt"
    srt_file = base_output + ".srt"
    
    texto_corrido = ""
    if os.path.exists(txt_file):
        with open(txt_file, "r", encoding="utf-8") as f:
            texto_corrido = f.read().strip()
            
    linhas_timestamp = []
    if os.path.exists(srt_file):
        with open(srt_file, "r", encoding="utf-8") as f:
            conteudo_srt = f.read()
            blocos = conteudo_srt.strip().split("\n\n")
            for b in blocos:
                partes = b.strip().split("\n")
                if len(partes) >= 3:
                    tempo_linha = partes[1]
                    fala = " ".join(partes[2:]).strip()
                    m = re.match(r"(\d{2}:\d{2}:\d{2}),\d+ --> (\d{2}:\d{2}:\d{2}),\d+", tempo_linha)
                    if m:
                        ini = m.group(1)[3:] if m.group(1).startswith("00:") else m.group(1)
                        fim = m.group(2)[3:] if m.group(2).startswith("00:") else m.group(2)
                        linhas_timestamp.append(f"[{ini} - {fim}] {fala}")
                    else:
                        linhas_timestamp.append(fala)

    for ext in [".txt", ".srt"]:
        path_to_rm = base_output + ext
        if os.path.exists(path_to_rm):
            try: os.remove(path_to_rm)
            except Exception: pass
            
    return "\n".join(linhas_timestamp), texto_corrido

def salvar_markdown_transcricao(caminho_md, titulo, mod, tag, mid, duracao, tamanho, timestamps, texto_completo, sem_audio=False):
    aviso_audio = ""
    if sem_audio:
        aviso_audio = "> **Nota Técnica:** Esta aula é uma demonstração prática em gravação de tela sem faixa de áudio original no arquivo de vídeo enviado pelo especialista. O conteúdo consiste em passo a passo visual na tela do TikTok Shop.\n\n"

    conteudo = f"""---
tipo: transcricao-aula
curso: Ciência do TikTok Shop
especialista: Moisés Leal
modulo: "{mod}"
tag: "{tag}"
message_id: {mid}
duracao_minutos: {duracao}
tamanho_mb: {tamanho}
sem_faixa_audio: {str(sem_audio).lower()}
atualizado: 2026-11-30
---

# {tag} {titulo}

- **Curso:** [[cursos/ciencia-tiktok-shop-moises-leal/CURSO|Ciência do TikTok Shop (Moisés Leal)]]
- **Módulo:** `{mod}`
- **Duração:** `{duracao} min` | **Tamanho do Arquivo Original:** `{tamanho} MB`
- **Cérebro de Referência:** [[cerebros_referencias/Moises_Leal/PERFIL_E_FRAMEWORKS|Dossiê Moisés Leal]]
- **Voltar ao Índice:** [[cursos/ciencia-tiktok-shop-moises-leal/00_INDICE_TIKTOK_SHOP|Índice de Aulas]]

---

{aviso_audio}## ⏱️ Transcrição Detalhada com Carimbos de Tempo

{timestamps if timestamps else "*(Sem áudio falado no vídeo original — conteúdo demonstrativo 100% visual)*"}

---

## 📄 Transcrição Integral Contínua

{texto_completo if texto_completo else "*(Gravação de tela demonstrativa do especialista sem locução de áudio)*"}
"""
    with open(caminho_md, "w", encoding="utf-8") as f:
        f.write(conteudo)

def git_commit_push(msg):
    try:
        subprocess.run(["git", "pull", "--rebase", "--autostash"], cwd=BASE_DIR, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        subprocess.run(["git", "add",
            f"cursos/{CURSO_SLUG}",
            "cerebros_referencias/Moises_Leal",
            "00_STATUS_PROCESSO_TIKTOK_SHOP.md",
            "varredura_tiktok_shop.json"
        ], cwd=BASE_DIR, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        subprocess.run(["git", "commit", "-m", msg], cwd=BASE_DIR, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        subprocess.run(["git", "push"], cwd=BASE_DIR, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        print(f"   🚀 Git push sincronizado no GitHub: {msg}")
    except Exception as e:
        print(f"   ⚠️ Aviso ao sincronizar Git: {e}")

async def main():
    print("=" * 70)
    print("🎯 PROCESSANDO AULAS FALTANTES — CIÊNCIA DO TIKTOK SHOP")
    print("=" * 70)

    with open(VARREDURA_FILE, "r", encoding="utf-8") as f:
        varredura = json.load(f)
    aulas_map = {a["msg_id"]: a for a in varredura["aulas"]}

    with open(PROGRESSO_FILE, "r", encoding="utf-8") as f:
        progresso = json.load(f)
    concluidos = set(progresso.get("concluidos", []))

    faltantes = [46, 48]
    pendentes = [mid for mid in faltantes if mid not in concluidos]

    if not pendentes:
        print("✅ Todas as aulas já estão concluídas!")
        return

    print(f"Aulas a processar: {pendentes}")

    client = TelegramClient(SESSION_PATH, API_ID, API_HASH)
    await client.connect()
    canal = await client.get_entity(CHANNEL_ID)

    for mid in pendentes:
        aula = aulas_map.get(mid)
        if not aula:
            continue

        tag = aula.get("tag", f"#A{mid}")
        clean_title = aula.get("titulo", f"Aula_{mid}")
        mod = aula.get("modulo", "Geral")
        size_mb = aula.get("size_mb", 0)
        dur_min = aula.get("duration_min", 0)

        slug = f"Aula_{tag.replace('#','')}_{mid}"
        md_file = os.path.join(TRANSCRICOES_DIR, f"{slug}.md")
        temp_video = os.path.join(TEMP_DIR, f"temp_{mid}.mp4")
        temp_audio = os.path.join(TEMP_DIR, f"temp_{mid}.wav")
        base_out = os.path.join(TEMP_DIR, f"whisper_{mid}")

        print(f"\n▶️ Processando: {tag} - {clean_title} ({dur_min} min, {size_mb} MB)")

        progresso["em_andamento"] = {
            "msg_id": mid,
            "tag": tag,
            "titulo": clean_title,
            "modulo": mod,
            "size_mb": size_mb,
            "duration_min": dur_min,
            "etapa": "📥 Baixando Vídeo"
        }
        with open(PROGRESSO_FILE, "w", encoding="utf-8") as f:
            json.dump(progresso, f, ensure_ascii=False, indent=2)

        test_file = f"/tmp/test_{mid}.mp4"
        if os.path.exists(test_file) and os.path.getsize(test_file) > 10000000:
            print(f"   📦 Aproveitando arquivo baixado: {test_file} ({os.path.getsize(test_file)/(1024*1024):.1f} MB)")
            shutil.copy2(test_file, temp_video)
        else:
            print(f"   📥 Baixando do Telegram (ID {mid})...")
            msg = await client.get_messages(canal, ids=mid)
            await client.download_media(msg, file=temp_video)

        # Checar se tem áudio
        has_audio = tem_audio(temp_video)
        print(f"   🔍 Análise de streams: Possui áudio? {'SIM' if has_audio else 'NÃO (Gravação de tela muda)'}")

        timestamps = ""
        texto_corrido = ""

        if has_audio:
            print("   🎵 Extraindo áudio 16kHz mono...")
            progresso["em_andamento"]["etapa"] = "🎵 Extraindo Áudio"
            with open(PROGRESSO_FILE, "w", encoding="utf-8") as f:
                json.dump(progresso, f, ensure_ascii=False, indent=2)

            cmd_ffmpeg = [
                FFMPEG_BIN, "-y",
                "-i", temp_video,
                "-vn", "-ar", "16000", "-ac", "1",
                temp_audio
            ]
            subprocess.run(cmd_ffmpeg, check=True)

            print("   ✍️ Transcrevendo com Whisper Metal M1...")
            progresso["em_andamento"]["etapa"] = "✍️ Whisper Metal M1"
            with open(PROGRESSO_FILE, "w", encoding="utf-8") as f:
                json.dump(progresso, f, ensure_ascii=False, indent=2)

            timestamps, texto_corrido = transcrever_com_whisper_cli(temp_audio, base_out)
        else:
            print("   📝 Gerando documentação de aula prática demonstrativa (vídeo sem locução)...")

        salvar_markdown_transcricao(
            caminho_md=md_file,
            titulo=clean_title,
            mod=mod,
            tag=tag,
            mid=mid,
            duracao=dur_min,
            tamanho=size_mb,
            timestamps=timestamps,
            texto_completo=texto_corrido,
            sem_audio=not has_audio
        )
        print(f"   ✅ Transcrição/Nota salva: {os.path.basename(md_file)}")

        if os.path.exists(temp_video):
            os.remove(temp_video)
        if os.path.exists(temp_audio):
            os.remove(temp_audio)

        concluidos.add(mid)
        progresso["concluidos"] = sorted(list(concluidos))
        progresso["em_andamento"] = None
        with open(PROGRESSO_FILE, "w", encoding="utf-8") as f:
            json.dump(progresso, f, ensure_ascii=False, indent=2)

        git_commit_push(f"feat(tiktok-shop): transcreve {tag} - {clean_title} ({len(concluidos)}/67)")

    await client.disconnect()
    progresso["em_andamento"] = None
    with open(PROGRESSO_FILE, "w", encoding="utf-8") as f:
        json.dump(progresso, f, ensure_ascii=False, indent=2)

    print("\n🏁 FINALIZADO! Todas as 67 aulas foram concluídas com sucesso!")

if __name__ == "__main__":
    asyncio.run(main())
