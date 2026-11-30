#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Motor Autônomo Local de Download, Transcrição e Sincronização
Curso: Ciência do TikTok Shop – Moisés Leal
Aceleração: Apple Silicon M1 (GPU Metal) | Custo: R$ 0,00 e 0 tokens de IA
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

# Diretórios e Caminhos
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
WHISPER_MODEL = os.path.expanduser("~/.local/share/whisper/ggml-large-v3-turbo-q5_0.bin")

os.makedirs(TRANSCRICOES_DIR, exist_ok=True)
os.makedirs(TEMP_DIR, exist_ok=True)

# Credenciais Telegram
ENV_PATH = os.path.join(MP7_ENGINE_DIR, ".env")
load_dotenv(ENV_PATH)
API_ID = int(os.getenv("TELEGRAM_API_ID", 33053712))
API_HASH = os.getenv("TELEGRAM_API_HASH", "08a79218fc18898c86d4da55669db858")
ORIGINAL_SESSION = os.path.join(MP7_ENGINE_DIR, "telegram_session.session")
SESSION_FILE = "/tmp/tiktok_shop_worker.session"
SESSION_PATH = "/tmp/tiktok_shop_worker"
CHANNEL_ID = -1004439652749

# Garantir cópia isolada da sessão para evitar SQLite locks
if os.path.exists(ORIGINAL_SESSION):
    shutil.copy2(ORIGINAL_SESSION, SESSION_FILE)

def carregar_progresso():
    if os.path.exists(PROGRESSO_FILE):
        try:
            with open(PROGRESSO_FILE, "r", encoding="utf-8") as f:
                return json.load(f)
        except Exception:
            pass
    return {
        "curso": "Ciência do TikTok Shop",
        "especialista": "Moisés Leal",
        "slug": CURSO_SLUG,
        "inicio_coleta": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "total_aulas": 67,
        "total_gb": 4.75,
        "total_horas": 6.08,
        "canal_id": 4439652749,
        "concluidos": [],
        "em_andamento": None
    }

def salvar_progresso(progresso):
    with open(PROGRESSO_FILE, "w", encoding="utf-8") as f:
        json.dump(progresso, f, ensure_ascii=False, indent=2)

def atualizar_status_markdown(concluidos, em_andamento, total_aulas=67):
    done_count = len(concluidos)
    pct = (done_count / total_aulas) * 100.0 if total_aulas > 0 else 0.0
    status_str = "concluido_100%" if done_count >= total_aulas else "em_processamento"
    
    etapa_ativa = "Aguardando próxima aula"
    if em_andamento:
        etapa_ativa = f"{em_andamento.get('etapa', 'Processando')} — {em_andamento.get('tag', '')} {em_andamento.get('titulo', '')}"

    md_content = f"""---
tipo: dashboard-processo
curso: Ciência do TikTok Shop
especialista: Moisés Leal
canal_id: -1004439652749
total_aulas: {total_aulas}
tamanho_total: 4.75 GB
duracao_total: 6h 05min
inicio_global: "2026-11-30 10:40:00"
progresso_atual: "{pct:.1f}%"
concluidas: {done_count}
atualizado: 2026-11-30
status: {status_str}
---

# 📊 Painel Gráfico & Cockpit — Ciência do TikTok Shop (Moisés Leal)

> **Status:** {"🏁 **100% Finalizado e Sincronizado no GitHub**" if done_count >= total_aulas else "🔄 **Pipeline Ativo — Processamento Local (Whisper Metal M1)**"}  
> **Acesso Rápido:** [[cursos/ciencia-tiktok-shop-moises-leal/00_INDICE_TIKTOK_SHOP|Índice das {total_aulas} Aulas & Transcrições]] | [[cerebros_referencias/Moises_Leal/PERFIL_E_FRAMEWORKS|Cérebro de Referência Moisés Leal]] | [[00_DASHBOARD_MP7|Dashboard Geral MP7]]

---

## ⏱️ CRONOMETRIA OFICIAL DO PROCESSO

| Indicador | Registro Oficial | Detalhes |
| :--- | :--- | :--- |
| 🚀 **Tempo que Iniciou:** | **`30/11/2026 às 10:40:00`** | Início do pipeline autônomo local no Mac M1 |
| 🎯 **Progresso Global:** | **`{pct:.1f}%`** | **{done_count} de {total_aulas} aulas concluídas** |
| ⚡ **Atividade Atual:** | **`{etapa_ativa}`** | Processamento streaming com descarte de mídia |
| 📦 **Volume de Mídia:** | **`4.75 GB`** | 100% do acervo audiovisual do curso |
| 🕒 **Carga Horária Total:** | **`6 horas e 5 minutos`** | Duração total das {total_aulas} aulas |
| 💾 **Armazenamento no Mac:** | **`0 GB de resíduo de vídeo`** | Descarte imediato do MP4 temporário após extração do áudio |
| 🤖 **Custo de IA:** | **`R$ 0,00 (0 tokens)`** | Whisper Large-v3-Turbo local (Apple Silicon GPU Metal) |
"""
    try:
        with open(STATUS_MD_FILE, "w", encoding="utf-8") as f:
            f.write(md_content)
    except Exception:
        pass

def transcrever_com_whisper_cli(caminho_audio, base_output):
    """Executa o whisper-cli local com o modelo ggml-large-v3-turbo quantizado (Apple Silicon Metal)"""
    prompt = "Moisés Leal, TikTok Shop, e-commerce, viralização, algoritmo, engajamento, retenção, hashtags, SEO, métricas, roteiro, edição, mineração de produtos, conteúdo, live shop, monetização, empilhamento"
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

    # Limpar arquivos intermediários do Whisper
    for ext in [".txt", ".srt"]:
        path_to_rm = base_output + ext
        if os.path.exists(path_to_rm):
            try: os.remove(path_to_rm)
            except Exception: pass
            
    return "\n".join(linhas_timestamp), texto_corrido

def salvar_markdown_transcricao(caminho_md, titulo, mod, tag, mid, duracao, tamanho, timestamps, texto_completo):
    conteudo = f"""---
tipo: transcricao-aula
curso: Ciência do TikTok Shop
especialista: Moisés Leal
modulo: "{mod}"
tag: "{tag}"
message_id: {mid}
duracao_minutos: {duracao}
tamanho_mb: {tamanho}
atualizado: 2026-11-30
---

# {tag} {titulo}

- **Curso:** [[cursos/ciencia-tiktok-shop-moises-leal/CURSO|Ciência do TikTok Shop (Moisés Leal)]]
- **Módulo:** `{mod}`
- **Duração:** `{duracao} min` | **Tamanho do Arquivo Original:** `{tamanho} MB`
- **Cérebro de Referência:** [[cerebros_referencias/Moises_Leal/PERFIL_E_FRAMEWORKS|Dossiê Moisés Leal]]
- **Voltar ao Índice:** [[cursos/ciencia-tiktok-shop-moises-leal/00_INDICE_TIKTOK_SHOP|Índice de Aulas]]

---

## ⏱️ Transcrição Detalhada com Carimbos de Tempo

{timestamps if timestamps else "*(Transcrição direta em texto corrido abaixo)*"}

---

## 📄 Transcrição Integral Contínua

{texto_completo}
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
    inicio = time.time()
    print("=" * 75)
    print("🚀 INICIANDO MOTOR DE DOWNLOAD & TRANSCRIÇÃO — CIÊNCIA DO TIKTOK SHOP (MOISÉS LEAL)")
    print(f"   Início: {datetime.now().strftime('%d/%m/%Y às %H:%M:%S')}")
    print("=" * 75)

    if not os.path.exists(VARREDURA_FILE):
        print(f"❌ Arquivo de varredura não encontrado: {VARREDURA_FILE}")
        return

    with open(VARREDURA_FILE, "r", encoding="utf-8") as f:
        varredura = json.load(f)
    aulas = varredura.get("aulas", [])
    total_aulas = len(aulas)
    print(f"Total de aulas no acervo: {total_aulas}")

    progresso = carregar_progresso()
    concluidos = progresso.get("concluidos", [])
    print(f"Aulas já concluídas: {len(concluidos)} de {total_aulas}")

    # Inicializar cliente Telegram com sessão isolada
    client = TelegramClient(SESSION_PATH, API_ID, API_HASH)
    await client.connect()
    if not await client.is_user_authorized():
        print("❌ Sessão do Telegram não autorizada!")
        return

    canal = await client.get_entity(CHANNEL_ID)
    print(f"Canal conectado: {canal.title} (ID: {canal.id})")

    # Commit inicial da estrutura
    git_commit_push(f"feat(tiktok-shop): estrutura inicial do curso Ciência do TikTok Shop (67 aulas, 4.75 GB)")

    tempos_por_aula = []

    for idx, aula in enumerate(aulas, 1):
        mid = aula["msg_id"]
        if mid in concluidos:
            continue

        aula_inicio = time.time()
        tag = aula.get("tag", f"#A{idx:02d}")
        clean_title = aula.get("titulo", f"Aula_{mid}")
        mod = aula.get("modulo", "Geral")
        size_mb = aula.get("size_mb", 0)
        dur_min = aula.get("duration_min", 0)

        slug = f"Aula_{tag.replace('#','')}_{mid}"
        md_file = os.path.join(TRANSCRICOES_DIR, f"{slug}.md")
        temp_video = os.path.join(TEMP_DIR, f"temp_{mid}.mp4")
        temp_audio = os.path.join(TEMP_DIR, f"temp_{mid}.wav")
        base_out = os.path.join(TEMP_DIR, f"whisper_{mid}")

        done_so_far = len(concluidos)
        print(f"\n▶️ [{done_so_far + 1}/{total_aulas}] Processando: {tag} - {clean_title} ({dur_min} min, {size_mb} MB)")
        print(f"   Módulo: {mod}")

        # Calcular ETA
        if tempos_por_aula:
            media_seg = sum(tempos_por_aula) / len(tempos_por_aula)
            restantes = total_aulas - done_so_far
            eta_seg = media_seg * restantes
            eta_h = int(eta_seg // 3600)
            eta_m = int((eta_seg % 3600) // 60)
            print(f"   ⏱️ ETA: ~{eta_h}h {eta_m}min ({restantes} aulas restantes, média {media_seg:.0f}s/aula)")

        # 1. Atualizar status: Baixando
        progresso["em_andamento"] = {
            "msg_id": mid,
            "tag": tag,
            "titulo": clean_title,
            "modulo": mod,
            "size_mb": size_mb,
            "duration_min": dur_min,
            "etapa": "📥 Baixando Vídeo"
        }
        salvar_progresso(progresso)
        atualizar_status_markdown(concluidos, progresso["em_andamento"], total_aulas)

        try:
            print(f"   📥 Baixando vídeo do Telegram (ID {mid}, {size_mb} MB)...")
            msg = await client.get_messages(canal, ids=mid)
            if not msg or not msg.media:
                print("   ⚠️ Mensagem sem mídia. Pulando...")
                concluidos.append(mid)
                salvar_progresso(progresso)
                continue

            await client.download_media(msg, file=temp_video)
            
            if not os.path.exists(temp_video) or os.path.getsize(temp_video) < 1000:
                print("   ❌ Erro no download do vídeo.")
                continue

            # 2. Extrair áudio 16kHz WAV mono
            progresso["em_andamento"]["etapa"] = "🎵 Extraindo Áudio"
            salvar_progresso(progresso)
            atualizar_status_markdown(concluidos, progresso["em_andamento"], total_aulas)
            print("   🎵 Extraindo áudio (16kHz WAV mono)...")
            cmd_ffmpeg = [
                FFMPEG_BIN, "-y",
                "-i", temp_video,
                "-vn", "-ar", "16000", "-ac", "1",
                temp_audio
            ]
            subprocess.run(cmd_ffmpeg, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, check=True)

            # 3. Remover vídeo imediatamente para liberar disco
            if os.path.exists(temp_video):
                os.remove(temp_video)
                print("   🧹 Vídeo temporário removido (disco preservado).")

            # 4. Transcrever com Whisper Metal
            progresso["em_andamento"]["etapa"] = "✍️ Whisper Metal M1"
            salvar_progresso(progresso)
            atualizar_status_markdown(concluidos, progresso["em_andamento"], total_aulas)
            print("   ✍️ Transcrevendo com Whisper Large-v3-Turbo quantizado Metal...")
            timestamps, texto_corrido = transcrever_com_whisper_cli(temp_audio, base_out)

            # 5. Salvar Markdown
            salvar_markdown_transcricao(
                caminho_md=md_file,
                titulo=clean_title,
                mod=mod,
                tag=tag,
                mid=mid,
                duracao=dur_min,
                tamanho=size_mb,
                timestamps=timestamps,
                texto_completo=texto_corrido
            )
            print(f"   ✅ Transcrição salva: {os.path.basename(md_file)}")

            # 6. Remover áudio temporário
            if os.path.exists(temp_audio):
                os.remove(temp_audio)

            concluidos.append(mid)
            progresso["concluidos"] = concluidos
            progresso["em_andamento"] = None
            salvar_progresso(progresso)
            atualizar_status_markdown(concluidos, None, total_aulas)

            aula_tempo = time.time() - aula_inicio
            tempos_por_aula.append(aula_tempo)
            print(f"   ⏱️ Tempo desta aula: {aula_tempo:.0f}s")

            # 7. Sincronizar com GitHub
            git_commit_push(f"feat(tiktok-shop): transcreve {tag} - {clean_title} ({len(concluidos)}/{total_aulas})")

        except Exception as e:
            print(f"   ❌ Erro ao processar aula {mid}: {e}")
            import traceback
            traceback.print_exc()
            if os.path.exists(temp_video):
                try: os.remove(temp_video)
                except Exception: pass
            if os.path.exists(temp_audio):
                try: os.remove(temp_audio)
                except Exception: pass

    await client.disconnect()
    progresso["em_andamento"] = None
    salvar_progresso(progresso)
    atualizar_status_markdown(concluidos, None, total_aulas)

    total_tempo = time.time() - inicio
    horas = int(total_tempo // 3600)
    minutos = int((total_tempo % 3600) // 60)

    print(f"\n{'=' * 75}")
    print(f"🏁 PIPELINE CONCLUÍDO COM SUCESSO!")
    print(f"   {len(concluidos)} de {total_aulas} aulas processadas")
    print(f"   Tempo total: {horas}h {minutos}min")
    print(f"   Custo: R$ 0,00 (0 tokens de IA)")
    print(f"{'=' * 75}")

if __name__ == "__main__":
    asyncio.run(main())
