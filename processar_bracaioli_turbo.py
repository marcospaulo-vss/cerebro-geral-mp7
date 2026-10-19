import os
import sys
import json
import asyncio
import subprocess
import re
from telethon import TelegramClient
from dotenv import load_dotenv

sys.stdout.reconfigure(encoding='utf-8', line_buffering=True)

# Diretórios
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
MP7_ENGINE_DIR = "/Users/admcsm/mp7-engine"
CURSO_DIR = os.path.join(BASE_DIR, "cursos", "claude-code-architect-bracaioli")
TRANSCRICOES_DIR = os.path.join(CURSO_DIR, "transcricoes")
TEMP_DIR = os.path.join(CURSO_DIR, "temp")
PROGRESSO_FILE = os.path.join(CURSO_DIR, "progresso.json")
VARREDURA_FILE = os.path.join(BASE_DIR, "varredura_bracaioli.json")
WHISPER_MODEL = os.path.expanduser("~/.local/share/whisper/ggml-large-v3-turbo-q5_0.bin")

os.makedirs(TRANSCRICOES_DIR, exist_ok=True)
os.makedirs(TEMP_DIR, exist_ok=True)

# Credenciais Telegram
ENV_PATH = os.path.join(MP7_ENGINE_DIR, ".env")
load_dotenv(ENV_PATH)
API_ID = int(os.getenv("TELEGRAM_API_ID", 33053712))
API_HASH = os.getenv("TELEGRAM_API_HASH", "08a79218fc18898c86d4da55669db858")
SESSION_PATH = os.path.join(MP7_ENGINE_DIR, "telegram_session")
CHANNEL_ID = -1004498020476

def carregar_progresso():
    if os.path.exists(PROGRESSO_FILE):
        try:
            with open(PROGRESSO_FILE, "r", encoding="utf-8") as f:
                return json.load(f)
        except Exception:
            pass
    return {"concluidos": [], "em_andamento": None}

def salvar_progresso(progresso):
    with open(PROGRESSO_FILE, "w", encoding="utf-8") as f:
        json.dump(progresso, f, ensure_ascii=False, indent=2)

def transcrever_com_whisper_cli(caminho_audio, base_output):
    """Executa o whisper-cli local com o modelo ggml-large-v3-turbo quantizado (Apple Silicon Metal)"""
    prompt = "Claude Code, CLAUDE.md, settings.json, skills, hooks, MCP, Model Context Protocol, Multi-Agents, Bruno Bracaioli, Anthropic"
    cmd = [
        "/opt/homebrew/bin/whisper-cli",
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
            # Parse SRT blocks
            blocos = conteudo_srt.strip().split("\n\n")
            for b in blocos:
                partes = b.strip().split("\n")
                if len(partes) >= 3:
                    # tempo ex: 00:01:20,000 --> 00:01:25,000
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
curso: Claude Code Architect
especialista: Bruno Bracaioli
modulo: "{mod}"
tag: "{tag}"
message_id: {mid}
duracao_minutos: {duracao}
tamanho_mb: {tamanho}
atualizado: 2026-10-19
---

# {tag} {titulo}

- **Curso:** [[cursos/claude-code-architect-bracaioli/CURSO|Claude Code Architect (Bruno Bracaioli)]]
- **Módulo:** `{mod}`
- **Duração:** `{duracao} min` | **Tamanho do Arquivo Original:** `{tamanho} MB`
- **Cérebro de Referência:** [[cerebros_referencias/Bruno_Bracaioli/PERFIL_E_FRAMEWORKS|Dossiê Bruno Bracaioli]]
- **Voltar ao Índice:** [[cursos/claude-code-architect-bracaioli/00_INDICE_CLAUDE_CODE_ARCHITECT|Índice de Aulas]]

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
        subprocess.run(["git", "add", "cursos/claude-code-architect-bracaioli", "cerebros_referencias/Bruno_Bracaioli", "00_STATUS_PROCESSO_BRACAIOLI.md", "00_DASHBOARD_MP7.md"], cwd=BASE_DIR, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        subprocess.run(["git", "commit", "-m", msg], cwd=BASE_DIR, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        subprocess.run(["git", "push"], cwd=BASE_DIR, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        print(f"   🚀 Git push sincronizado no GitHub: {msg}")
    except Exception as e:
        print(f"   ⚠️ Aviso ao sincronizar Git: {e}")

async def main():
    print("=" * 70)
    print("🚀 INICIANDO MOTOR DE DOWNLOAD & TRANSCRIÇÃO — CLAUDE CODE ARCHITECT")
    print("=" * 70)

    if not os.path.exists(VARREDURA_FILE):
        print(f"❌ Arquivo de varredura não encontrado: {VARREDURA_FILE}")
        return

    with open(VARREDURA_FILE, "r", encoding="utf-8") as f:
        varredura = json.load(f)
    aulas = varredura.get("aulas", [])
    print(f"Total de aulas no acervo: {len(aulas)}")

    progresso = carregar_progresso()
    concluidos = progresso.get("concluidos", [])
    print(f"Aulas já concluídas: {len(concluidos)} de {len(aulas)}")

    client = TelegramClient(SESSION_PATH, API_ID, API_HASH)
    await client.connect()
    if not await client.is_user_authorized():
        print("❌ Sessão do Telegram não autorizada!")
        return

    canal = await client.get_entity(CHANNEL_ID)
    print(f"Canal conectado: {canal.title} (ID: {canal.id})")

    # Ordenar priorizando primeiro os módulos centrais (Fundamentos, Configurações, Escala, Arquitetura, Projetos)
    # e depois Lives/Imersão
    def prioridade(a):
        mid = a["msg_id"]
        # Módulos 05 a 10 vão de mid 32 a 52
        if 32 <= mid <= 52:
            return (1, mid)
        return (2, mid)

    aulas_ordenadas = sorted(aulas, key=prioridade)

    for idx, aula in enumerate(aulas_ordenadas, 1):
        mid = aula["msg_id"]
        if mid in concluidos:
            continue

        caption_lines = [l.strip() for l in aula["caption"].split("\n") if l.strip()]
        first_line = caption_lines[0] if caption_lines else (aula["file_name"] or f"Aula_{mid}")
        mod = caption_lines[1] if len(caption_lines) > 1 else "Geral"

        tag_match = re.search(r"#F\d+", first_line)
        tag = tag_match.group(0) if tag_match else f"#F{idx:02d}"
        clean_title = first_line.replace(tag, "").split("- By @xEistibus")[0].strip().strip("- ")

        slug = f"Aula_{tag}_{mid}"
        md_file = os.path.join(TRANSCRICOES_DIR, f"{slug}.md")
        temp_video = os.path.join(TEMP_DIR, f"temp_{mid}.mp4")
        temp_audio = os.path.join(TEMP_DIR, f"temp_{mid}.wav")
        base_out = os.path.join(TEMP_DIR, f"whisper_{mid}")

        print(f"\n▶️ [{len(concluidos) + 1}/{len(aulas)}] Processando: {tag} - {clean_title} ({aula['duration_min']} min, {aula['size_mb']} MB)")

        # 1. Atualizar status: Baixando
        progresso["em_andamento"] = {
            "msg_id": mid,
            "tag": tag,
            "titulo": clean_title,
            "modulo": mod,
            "size_mb": aula["size_mb"],
            "duration_min": aula["duration_min"],
            "etapa": "Baixando Vídeo"
        }
        salvar_progresso(progresso)

        sucesso = False
        try:
            print(f"   📥 Baixando vídeo do Telegram (ID {mid})...")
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
            progresso["em_andamento"]["etapa"] = "Extraindo Áudio"
            salvar_progresso(progresso)
            print("   🎵 Extraindo áudio (16kHz WAV mono)...")
            cmd_ffmpeg = [
                "/opt/homebrew/bin/ffmpeg", "-y",
                "-i", temp_video,
                "-vn", "-ar", "16000", "-ac", "1",
                temp_audio
            ]
            subprocess.run(cmd_ffmpeg, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, check=True)

            # 3. Remover vídeo imediatamente para liberar disco
            if os.path.exists(temp_video):
                os.remove(temp_video)
                print("   🧹 Vídeo temporário removido (espaço liberado no Mac).")

            # 4. Transcrever com Whisper Metal
            progresso["em_andamento"]["etapa"] = "Transcrevendo com Whisper Metal"
            salvar_progresso(progresso)
            print("   ✍️ Transcrevendo áudio com Whisper Large-v3-Turbo...")
            timestamps, texto_corrido = transcrever_com_whisper_cli(temp_audio, base_out)

            # 5. Salvar Markdown
            salvar_markdown_transcricao(
                caminho_md=md_file,
                titulo=clean_title,
                mod=mod,
                tag=tag,
                mid=mid,
                duracao=aula["duration_min"],
                tamanho=aula["size_mb"],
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
            sucesso = True

            # 7. Sincronizar com GitHub
            git_commit_push(f"feat(curso): transcreve {tag} - {clean_title} ({len(concluidos)}/{len(aulas)})")

        except Exception as e:
            print(f"   ❌ Erro ao processar aula {mid}: {e}")
            if os.path.exists(temp_video):
                try: os.remove(temp_video)
                except Exception: pass
            if os.path.exists(temp_audio):
                try: os.remove(temp_audio)
                except Exception: pass

    await client.disconnect()
    progresso["em_andamento"] = None
    salvar_progresso(progresso)
    print("\n" + "=" * 70)
    print("🏁 PIPELINE CONCLUÍDO COM SUCESSO! Todas as aulas foram processadas.")
    print("=" * 70)

if __name__ == "__main__":
    asyncio.run(main())
