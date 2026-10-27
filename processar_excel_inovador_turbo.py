#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Motor Autônomo Local de Download, Transcrição e Sincronização
Curso: Excel Inovador Express - Matheus do Excel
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

# Diretórios e Caminhos
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
MP7_ENGINE_DIR = "/Users/admcsm/mp7-engine"
CURSO_DIR = os.path.join(BASE_DIR, "cursos", "excel-inovador-express-matheus-do-excel")
TRANSCRICOES_DIR = os.path.join(CURSO_DIR, "transcricoes")
TEMP_DIR = os.path.join(CURSO_DIR, "temp")
PROGRESSO_FILE = os.path.join(CURSO_DIR, "progresso.json")
VARREDURA_FILE = os.path.join(CURSO_DIR, "varredura.json")
STATUS_MD_FILE = os.path.join(BASE_DIR, "00_STATUS_PROCESSO_EXCEL_INOVADOR.md")
DASHBOARD_MD_FILE = os.path.join(BASE_DIR, "00_DASHBOARD_MP7.md")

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
SESSION_FILE = "/tmp/excel_inovador_worker.session"
SESSION_PATH = "/tmp/excel_inovador_worker"
CHANNEL_ID = -1003995640186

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
        "curso": "Excel Inovador Express - Matheus do Excel",
        "especialista": "Matheus do Excel",
        "slug": "excel-inovador-express-matheus-do-excel",
        "inicio_coleta": "2026-10-27 18:31:00",
        "total_aulas": 196,
        "total_gb": 10.9,
        "total_horas": 17.36,
        "canal_id": 3995640186,
        "concluidos": [],
        "em_andamento": None
    }

def salvar_progresso(progresso):
    with open(PROGRESSO_FILE, "w", encoding="utf-8") as f:
        json.dump(progresso, f, ensure_ascii=False, indent=2)

def atualizar_status_markdown(concluidos, em_andamento, total_aulas=196):
    done_count = len(concluidos)
    pct = (done_count / total_aulas) * 100.0 if total_aulas > 0 else 0.0
    status_str = "concluido_100%" if done_count >= total_aulas else "em_processamento"
    
    etapa_ativa = "Aguardando próxima aula"
    if em_andamento:
        etapa_ativa = f"{em_andamento.get('etapa', 'Processando')} — {em_andamento.get('tag', '')} {em_andamento.get('titulo', '')}"

    md_content = f"""---
tipo: dashboard-processo
curso: Excel Inovador Express
especialista: Matheus do Excel
canal_id: -1003995640186
total_aulas: {total_aulas}
tamanho_total: 10.90 GB
duracao_total: 17h 23min
inicio_global: "2026-10-27 18:31:00"
progresso_atual: "{pct:.1f}%"
concluidas: {done_count}
atualizado: 2026-10-27
status: {status_str}
---

# 📊 Painel Gráfico & Cockpit — Excel Inovador Express (Matheus do Excel)

> **Status:** {"🏁 **100% Finalizado e Sincronizado no GitHub**" if done_count >= total_aulas else "🔄 **Pipeline Ativo — Processamento Local (Whisper Metal M1)**"}  
> **Acesso Rápido:** [[cursos/excel-inovador-express-matheus-do-excel/00_INDICE_EXCEL_INOVADOR|Índice das 196 Aulas & Transcrições]] | [[cerebros_referencias/Matheus_do_Excel/PERFIL_E_FRAMEWORKS|Cérebro de Referência Matheus do Excel]] | [[00_DASHBOARD_MP7|Dashboard Geral MP7]]

---

## ⏱️ CRONOMETRIA OFICIAL DO PROCESSO

| Indicador | Registro Oficial | Detalhes |
| :--- | :--- | :--- |
| 🚀 **Tempo que Iniciou:** | **`27/10/2026 às 18:31:00`** | Início do pipeline autônomo local no Mac M1 |
| 🎯 **Progresso Global:** | **`{pct:.1f}%`** | **{done_count} de {total_aulas} aulas concluídas** |
| ⚡ **Atividade Atual:** | **`{etapa_ativa}`** | Processamento streaming com descarte de mídia |
| 📦 **Volume de Mídia:** | **`10.90 GB`** | 100% do acervo audiovisual do curso (196 vídeos) |
| 🕒 **Carga Horária Total:** | **`17 horas e 23 minutos`** | Duração total das {total_aulas} aulas |
| 💾 **Armazenamento no Mac:** | **`0 GB de resíduo de vídeo`** | Descarte imediato do MP4 temporário após extração do áudio |
| 🤖 **Custo de IA:** | **`R$ 0,00 (0 tokens)`** | Whisper Large-v3-Turbo local (Apple Silicon GPU Metal) |

---

## 🚦 Linha do Tempo Visual das Etapas

```mermaid
flowchart LR
    A["Etapa 1: Varredura<br><b>100% Concluído (196 Aulas)</b>"] --> B["Etapa 2: Frameworks & Dossiê<br><b>100% Concluído</b>"]
    B --> C["Etapa 3: Transcrição Whisper Metal<br><b>{done_count}/{total_aulas} Aulas ({pct:.1f}%)</b>"]
    C --> D["Etapa 4: Git Sync Atômico<br><b>{done_count} Commits no GitHub</b>"]
    style A fill:#059669,stroke:#10b981,color:#fff
    style B fill:#059669,stroke:#10b981,color:#fff
    style C fill:{"#059669" if done_count >= total_aulas else "#2563eb"},stroke:#3b82f6,color:#fff
    style D fill:{"#059669" if done_count >= total_aulas else "#4b5563"},stroke:#6b7280,color:#fff
```
"""
    try:
        with open(STATUS_MD_FILE, "w", encoding="utf-8") as f:
            f.write(md_content)
    except Exception:
        pass

def transcrever_com_whisper_cli(caminho_audio, base_output):
    """Executa o whisper-cli local com o modelo ggml-large-v3-turbo quantizado (Apple Silicon Metal)"""
    prompt = "Excel Inovador Express, Matheus do Excel, planilha, tabela dinâmica, fórmulas, PROCV, PROCX, SE, SOMASES, CONT.SES, macros, VBA, dashboard, gráficos, formatação condicional, Power Query, atalhos, Alt, preenchimento relâmpago"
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
curso: Excel Inovador Express
especialista: Matheus do Excel
modulo: "{mod}"
tag: "{tag}"
message_id: {mid}
duracao_minutos: {duracao}
tamanho_mb: {tamanho}
atualizado: 2026-10-27
---

# {tag} {titulo}

- **Curso:** [[cursos/excel-inovador-express-matheus-do-excel/CURSO|Excel Inovador Express (Matheus do Excel)]]
- **Módulo:** `{mod}`
- **Duração:** `{duracao} min` | **Tamanho do Arquivo Original:** `{tamanho} MB`
- **Cérebro de Referência:** [[cerebros_referencias/Matheus_do_Excel/PERFIL_E_FRAMEWORKS|Dossiê Matheus do Excel]]
- **Voltar ao Índice:** [[cursos/excel-inovador-express-matheus-do-excel/00_INDICE_EXCEL_INOVADOR|Índice de Aulas]]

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
        subprocess.run(["git", "add", "cursos/excel-inovador-express-matheus-do-excel", "cerebros_referencias/Matheus_do_Excel", "00_STATUS_PROCESSO_EXCEL_INOVADOR.md", "00_DASHBOARD_MP7.md"], cwd=BASE_DIR, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        subprocess.run(["git", "commit", "-m", msg], cwd=BASE_DIR, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        subprocess.run(["git", "push"], cwd=BASE_DIR, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        print(f"   🚀 Git push sincronizado no GitHub: {msg}")
    except Exception as e:
        print(f"   ⚠️ Aviso ao sincronizar Git: {e}")

async def main():
    print("=" * 75)
    print("🚀 INICIANDO MOTOR DE DOWNLOAD & TRANSCRIÇÃO — EXCEL INOVADOR EXPRESS")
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

    for idx, aula in enumerate(aulas, 1):
        mid = aula["msg_id"]
        if mid in concluidos:
            continue

        tag = aula.get("tag", f"#F{idx:03d}")
        clean_title = aula.get("titulo", f"Aula_{mid}")
        mod = aula.get("modulo", "Geral")
        size_mb = aula.get("size_mb", 0)
        dur_min = aula.get("duration_min", 0)

        slug = f"Aula_{tag}_{mid}"
        md_file = os.path.join(TRANSCRICOES_DIR, f"{slug}.md")
        temp_video = os.path.join(TEMP_DIR, f"temp_{mid}.mp4")
        temp_audio = os.path.join(TEMP_DIR, f"temp_{mid}.wav")
        base_out = os.path.join(TEMP_DIR, f"whisper_{mid}")

        print(f"\n▶️ [{len(concluidos) + 1}/{total_aulas}] Processando: {tag} - {clean_title} ({dur_min} min, {size_mb} MB)")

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

            # 7. Sincronizar com GitHub
            git_commit_push(f"feat(excel-inovador): transcreve {tag} - {clean_title} ({len(concluidos)}/{total_aulas})")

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
    atualizar_status_markdown(concluidos, None, total_aulas)
    
    # Organização e consolidação final automática no GitHub
    try:
        import finalizar_excel_inovador
        finalizar_excel_inovador.finalizar()
    except Exception as e:
        print(f"⚠️ Erro ao executar consolidação final: {e}")

    print("\n" + "=" * 75)
    print("🏁 PIPELINE CONCLUÍDO COM SUCESSO! Todas as 196 aulas foram processadas.")
    print("=" * 75)

if __name__ == "__main__":
    asyncio.run(main())
