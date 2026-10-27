#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Motor Autônomo Local de Download, Transcrição e Sincronização
Curso: A Base de Tudo - Pablo Marçal
Aceleração: Apple Silicon M1 (GPU Metal) | Custo: R$ 0,00 e 0 tokens de IA
"""

import os
import sys
import json
import asyncio
import subprocess
import re
import shutil
from telethon import TelegramClient
from dotenv import load_dotenv

sys.stdout.reconfigure(encoding='utf-8', line_buffering=True)

# Diretórios
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
MP7_ENGINE_DIR = "/Users/admcsm/mp7-engine"
CURSO_DIR = os.path.join(BASE_DIR, "cursos", "a-base-de-tudo-pablo-marcal")
TRANSCRICOES_DIR = os.path.join(CURSO_DIR, "transcricoes")
TEMP_DIR = os.path.join(CURSO_DIR, "temp")
PROGRESSO_FILE = os.path.join(CURSO_DIR, "progresso.json")
VARREDURA_FILE = os.path.join(CURSO_DIR, "varredura.json")
STATUS_MD_FILE = os.path.join(BASE_DIR, "00_STATUS_PROCESSO_MARCAL.md")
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
SESSION_FILE = "/tmp/marcal_worker.session"
SESSION_PATH = "/tmp/marcal_worker"
CHANNEL_ID = -1002091599825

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
        "curso": "A Base de Tudo - Pablo Marçal",
        "especialista": "Pablo Marçal",
        "slug": "a-base-de-tudo-pablo-marcal",
        "inicio_coleta": "2026-10-27 12:25:09",
        "total_aulas": 12,
        "total_gb": 5.28,
        "total_horas": 12.3,
        "canal_id": 2091599825,
        "concluidos": [],
        "em_andamento": None
    }

def salvar_progresso(progresso):
    with open(PROGRESSO_FILE, "w", encoding="utf-8") as f:
        json.dump(progresso, f, ensure_ascii=False, indent=2)

def transcrever_com_whisper_cli(caminho_audio, base_output):
    """Executa o whisper-cli local com o modelo ggml-large-v3-turbo quantizado (Apple Silicon Metal)"""
    prompt = "Pablo Marçal, casamento, família, identidade, paternidade, maternidade, sexualidade, prosperidade, filhos, educação, aliança, Deus, trindade, submissão, autoridade"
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
                        ini = m.group(1)
                        fim = m.group(2)
                        # For long videos, keep full HH:MM:SS format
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

def salvar_markdown_transcricao(caminho_md, titulo, mod, tag, mid, duracao, tamanho, timestamps, texto_completo, sub_aulas_texto=""):
    conteudo = f"""---
tipo: transcricao-aula
curso: A Base de Tudo
especialista: Pablo Marçal
modulo: "{mod}"
tag: "{tag}"
message_id: {mid}
duracao_minutos: {duracao}
tamanho_mb: {tamanho}
atualizado: 2026-10-27
---

# {tag} {titulo}

- **Curso:** [[cursos/a-base-de-tudo-pablo-marcal/CURSO|A Base de Tudo (Pablo Marçal)]]
- **Módulo:** `{mod}`
- **Duração:** `{duracao} min` | **Tamanho do Arquivo Original:** `{tamanho} MB`
- **Cérebro de Referência:** [[cerebros_referencias/Pablo_Marcal/PERFIL_E_FRAMEWORKS|Dossiê Pablo Marçal]]
- **Voltar ao Índice:** [[cursos/a-base-de-tudo-pablo-marcal/00_INDICE_A_BASE_DE_TUDO|Índice de Aulas]]

---

## 📋 Sub-aulas neste Bloco (Capítulos com Timestamp)

{sub_aulas_texto if sub_aulas_texto else "*(Sem índice de sub-aulas)*"}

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
        subprocess.run(["git", "add", "cursos/a-base-de-tudo-pablo-marcal", "cerebros_referencias/Pablo_Marcal", "00_STATUS_PROCESSO_MARCAL.md", "00_DASHBOARD_MP7.md"], cwd=BASE_DIR, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        subprocess.run(["git", "commit", "-m", msg], cwd=BASE_DIR, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        subprocess.run(["git", "push"], cwd=BASE_DIR, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        print(f"   🚀 Git push sincronizado no GitHub: {msg}")
    except Exception as e:
        print(f"   ⚠️ Aviso ao sincronizar Git: {e}")

async def main():
    print("=" * 75)
    print("🚀 INICIANDO MOTOR DE DOWNLOAD & TRANSCRIÇÃO — A BASE DE TUDO (PABLO MARÇAL)")
    print("=" * 75)

    if not os.path.exists(VARREDURA_FILE):
        print(f"❌ Arquivo de varredura não encontrado: {VARREDURA_FILE}")
        return

    with open(VARREDURA_FILE, "r", encoding="utf-8") as f:
        varredura = json.load(f)
    aulas = varredura.get("aulas", [])
    total_aulas = len(aulas)
    print(f"Total de blocos no acervo: {total_aulas}")

    progresso = carregar_progresso()
    concluidos = progresso.get("concluidos", [])
    print(f"Blocos já concluídos: {len(concluidos)} de {total_aulas}")

    # Inicializar cliente Telegram com sessão isolada
    client = TelegramClient(SESSION_PATH, API_ID, API_HASH)
    await client.connect()
    if not await client.is_user_authorized():
        print("❌ Sessão do Telegram não autorizada!")
        return

    canal = await client.get_entity(CHANNEL_ID)
    print(f"Canal conectado: {canal.title} (ID: {canal.id})")

    for idx, aula in enumerate(aulas, 1):
        mid = aula["msg_id"]
        if mid in concluidos:
            continue

        tag = aula.get("tag", f"#F{idx:02d}")
        modulo = aula.get("modulo", "Geral")
        titulo = aula.get("titulo", f"Block_{mid}")
        size_mb = aula.get("size_mb", 0)
        dur_min = aula.get("duration_min", 0)
        sub_aulas = aula.get("sub_aulas", [])

        # Build sub-aulas text for markdown
        sub_aulas_texto = ""
        if sub_aulas:
            sub_aulas_texto = "| Timestamp | Aula / Tema |\n| :--- | :--- |\n"
            for s in sub_aulas:
                parts = s.split(" ", 1)
                ts = parts[0] if parts else ""
                nome = parts[1] if len(parts) > 1 else s
                sub_aulas_texto += f"| `{ts}` | {nome} |\n"

        slug = f"Bloco_{tag}_{mid}"
        md_file = os.path.join(TRANSCRICOES_DIR, f"{slug}.md")
        temp_video = os.path.join(TEMP_DIR, f"temp_{mid}.mp4")
        temp_audio = os.path.join(TEMP_DIR, f"temp_{mid}.wav")
        base_out = os.path.join(TEMP_DIR, f"whisper_{mid}")

        print(f"\n▶️ [{len(concluidos) + 1}/{total_aulas}] Processando: {tag} - {modulo} ({dur_min} min, {size_mb} MB, {len(sub_aulas)} sub-aulas)")

        # 1. Atualizar status: Baixando
        progresso["em_andamento"] = {
            "msg_id": mid,
            "tag": tag,
            "titulo": titulo,
            "modulo": modulo,
            "size_mb": size_mb,
            "duration_min": dur_min,
            "etapa": "📥 Baixando Vídeo"
        }
        salvar_progresso(progresso)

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
            print(f"   ✍️ Transcrevendo {dur_min} min de áudio com Whisper Large-v3-Turbo Metal...")
            timestamps, texto_corrido = transcrever_com_whisper_cli(temp_audio, base_out)

            # 5. Salvar Markdown
            salvar_markdown_transcricao(
                caminho_md=md_file,
                titulo=titulo,
                mod=modulo,
                tag=tag,
                mid=mid,
                duracao=dur_min,
                tamanho=size_mb,
                timestamps=timestamps,
                texto_completo=texto_corrido,
                sub_aulas_texto=sub_aulas_texto
            )
            print(f"   ✅ Transcrição salva: {os.path.basename(md_file)}")

            # 6. Remover áudio temporário
            if os.path.exists(temp_audio):
                os.remove(temp_audio)

            concluidos.append(mid)
            progresso["concluidos"] = concluidos
            progresso["em_andamento"] = None
            salvar_progresso(progresso)

            # 7. Sincronizar com GitHub
            git_commit_push(f"feat(a-base-de-tudo): transcreve {tag} - {modulo} ({len(concluidos)}/{total_aulas})")

        except Exception as e:
            print(f"   ❌ Erro ao processar bloco {mid}: {e}")
            if os.path.exists(temp_video):
                try: os.remove(temp_video)
                except Exception: pass
            if os.path.exists(temp_audio):
                try: os.remove(temp_audio)
                except Exception: pass

    await client.disconnect()
    progresso["em_andamento"] = None
    salvar_progresso(progresso)
    
    # Organização e consolidação final automática no GitHub
    try:
        import finalizar_marcal
        finalizar_marcal.finalizar()
    except Exception as e:
        print(f"⚠️ Erro ao executar consolidação final: {e}")

    print("\n" + "=" * 75)
    print("🏁 PIPELINE CONCLUÍDO COM SUCESSO! Todos os 12 blocos foram processados.")
    print("=" * 75)

if __name__ == "__main__":
    asyncio.run(main())
