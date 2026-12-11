#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Motor Autônomo Local de Download, Transcrição e Sincronização
Curso: A Ordem (2024) – Felipe Alves
Aceleração: Apple Silicon M1 (GPU Metal) + FastTelethonhelper/cryptg | Custo: R$ 0,00 e 0 tokens de IA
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
from FastTelethonhelper import fast_download
from dotenv import load_dotenv

sys.stdout.reconfigure(encoding='utf-8', line_buffering=True)

# Diretórios e Caminhos
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
MP7_ENGINE_DIR = "/Users/admcsm/mp7-engine"
CURSO_SLUG = "a-ordem-felipe-alves"
CURSO_DIR = os.path.join(BASE_DIR, "cursos", CURSO_SLUG)
TRANSCRICOES_DIR = os.path.join(CURSO_DIR, "transcricoes")
TEMP_DIR = os.path.join(CURSO_DIR, "temp")
PROGRESSO_FILE = os.path.join(CURSO_DIR, "progresso.json")
VARREDURA_FILE = os.path.join(CURSO_DIR, "varredura.json")
STATUS_MD_FILE = os.path.join(BASE_DIR, "00_STATUS_PROCESSO_A_ORDEM.md")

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
SESSION_FILE = "/tmp/a_ordem_worker.session"
SESSION_PATH = "/tmp/a_ordem_worker"
CHANNEL_ID = -1002162017633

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
        "curso": "A Ordem (2024)",
        "especialista": "Felipe Alves",
        "slug": CURSO_SLUG,
        "inicio_coleta": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "total_aulas": 49,
        "total_gb": 35.90,
        "total_horas": 24.91,
        "canal_id": 2162017633,
        "concluidos": [],
        "em_andamento": None,
    }


def salvar_progresso(progresso):
    with open(PROGRESSO_FILE, "w", encoding="utf-8") as f:
        json.dump(progresso, f, ensure_ascii=False, indent=2)


def atualizar_status_markdown(concluidos, em_andamento, total_aulas=49, total_gb=35.90, total_horas=24.91, inicio_str=None):
    done_count = len(concluidos)
    pct = (done_count / total_aulas) * 100.0 if total_aulas > 0 else 0.0
    status_str = "concluido_100%" if done_count >= total_aulas else "em_processamento"
    inicio_fmt = inicio_str or datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    etapa_ativa = "Aguardando próxima aula"
    if em_andamento:
        etapa_ativa = f"{em_andamento.get('etapa', 'Processando')} — {em_andamento.get('tag', '')} {em_andamento.get('titulo', '')}"

    md_content = f"""---
tipo: dashboard-processo
curso: A Ordem (2024)
especialista: Felipe Alves
canal_id: -1002162017633
total_aulas: {total_aulas}
tamanho_total: {total_gb:.2f} GB
duracao_total: {total_horas:.2f} h
inicio_global: "{inicio_fmt}"
progresso_atual: "{pct:.1f}%"
concluidas: {done_count}
atualizado: {datetime.now().strftime('%Y-%m-%d')}
status: {status_str}
---

# 📊 Painel Gráfico & Cockpit — A Ordem (Felipe Alves - 2024)

> **Status:** {"🏁 **100% Finalizado e Sincronizado no GitHub**" if done_count >= total_aulas else "🔄 **Pipeline Ativo — Processamento Local (Whisper Metal M1)**"}  
> **Acesso Rápido:** [[cursos/a-ordem-felipe-alves/00_INDICE_A_ORDEM|Índice das {total_aulas} Aulas + 23 PDFs]] | [[cerebros_referencias/Felipe_Alves/PERFIL_E_FRAMEWORKS|Cérebro de Referência Felipe Alves]] | [[00_DASHBOARD_MP7|Dashboard Geral MP7]]

---

## ⏱️ CRONOMETRIA OFICIAL DO PROCESSO

| Indicador | Registro Oficial | Detalhes |
| :--- | :--- | :--- |
| 🚀 **Tempo que Iniciou:** | **`{inicio_fmt}`** | Início do pipeline autônomo local no Mac M1 |
| 🎯 **Progresso Global:** | **`{pct:.1f}%`** | **{done_count} de {total_aulas} vídeos concluídos** |
| ⚡ **Atividade Atual:** | **`{etapa_ativa}`** | Processamento streaming com descarte de mídia |
| 📦 **Volume de Mídia:** | **`{total_gb:.2f} GB`** | 100% do acervo audiovisual do curso |
| 🕒 **Carga Horária Total:** | **`{total_horas:.2f} horas`** | Duração total das {total_aulas} partes em vídeo |
| 💾 **Armazenamento no Mac:** | **`0 GB de resíduo de vídeo`** | Descarte imediato do MP4 temporário após extração do áudio |
| 🤖 **Custo de IA:** | **`R$ 0,00 (0 tokens)`** | Whisper Large-v3-Turbo local (Apple Silicon GPU Metal) |
"""
    try:
        with open(STATUS_MD_FILE, "w", encoding="utf-8") as f:
            f.write(md_content)
    except Exception:
        pass


def transcrever_com_whisper_cli(caminho_audio, base_output):
    """Executa o whisper-cli local com o modelo ggml-large-v3-turbo quantizado (Apple Silicon Metal)."""
    prompt = (
        "Felipe Alves, A Ordem, desenvolvimento pessoal, mentalidade, estoicismo, "
        "carisma, linguagem não verbal, presença, autoconfiança, círculo social, "
        "disciplina, autocontrole, propósito, liderança, relacionamento, shape natural, "
        "energia masculina, persuasão, 48 leis do poder, mente milionária."
    )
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
        "-np",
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

    for ext in (".txt", ".srt"):
        path_to_rm = base_output + ext
        if os.path.exists(path_to_rm):
            try:
                os.remove(path_to_rm)
            except Exception:
                pass

    return "\n".join(linhas_timestamp), texto_corrido


def salvar_markdown_transcricao(caminho_md, titulo, mod, tag, mid, duracao, tamanho, timestamps, texto_completo):
    conteudo = f"""---
tipo: transcricao-aula
curso: A Ordem (2024)
especialista: Felipe Alves
modulo: "{mod}"
tag: "{tag}"
message_id: {mid}
duracao_minutos: {duracao}
tamanho_mb: {tamanho}
atualizado: {datetime.now().strftime('%Y-%m-%d')}
---

# {tag} {titulo}

- **Curso:** [[cursos/a-ordem-felipe-alves/CURSO|A Ordem (Felipe Alves - 2024)]]
- **Módulo:** `{mod}`
- **Duração:** `{duracao} min` | **Tamanho do Arquivo Original:** `{tamanho} MB`
- **Cérebro de Referência:** [[cerebros_referencias/Felipe_Alves/PERFIL_E_FRAMEWORKS|Dossiê Felipe Alves]]
- **Voltar ao Índice:** [[cursos/a-ordem-felipe-alves/00_INDICE_A_ORDEM|Índice de Aulas]]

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
        subprocess.run([
            "git", "add",
            f"cursos/{CURSO_SLUG}",
            "cerebros_referencias/Felipe_Alves",
            "cerebros_referencias/CONTEXT.md",
            "cerebros_referencias/mapa-por-area.md",
            "cerebros_referencias/MAPA_MENTAL_GERAL.md",
            "cursos/INDEX.md",
            "00_DASHBOARD_MP7.md",
            "00_STATUS_PROCESSO_A_ORDEM.md",
            "varredura_a_ordem.json",
            "escanear_a_ordem.py",
            "processar_a_ordem_turbo.py",
            "monitor_a_ordem.py",
        ], cwd=BASE_DIR, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        res_c = subprocess.run(["git", "commit", "-m", msg], cwd=BASE_DIR, capture_output=True, text=True)
        if res_c.returncode == 0:
            res_p = subprocess.run(["git", "push"], cwd=BASE_DIR, capture_output=True, text=True)
            if res_p.returncode == 0:
                print(f"   🚀 Git push sincronizado no GitHub: {msg}")
            else:
                print(f"   ⚠️ Aviso git push: {res_p.stderr.strip()}")
        else:
            print(f"   ℹ️ Nada novo para commitar ({res_c.stdout.strip()})")
    except Exception as e:
        print(f"   ⚠️ Aviso ao sincronizar Git: {e}")


async def baixar_video_rapido(client, msg, dl_sub):
    os.makedirs(dl_sub, exist_ok=True)
    try:
        downloaded = await fast_download(client, msg, download_folder=dl_sub + "/")
        if downloaded and os.path.exists(downloaded) and os.path.getsize(downloaded) > 1000:
            return downloaded
    except Exception as e:
        print(f"   ⚠️ fast_download fallback ({e}); usando download_media...")
    fallback_path = os.path.join(dl_sub, f"video_{msg.id}.mp4")
    await client.download_media(msg, file=fallback_path)
    return fallback_path


async def main():
    inicio = time.time()
    print("=" * 75)
    print("🚀 INICIANDO MOTOR DE DOWNLOAD & TRANSCRIÇÃO — A ORDEM (FELIPE ALVES)")
    print(f"   Início: {datetime.now().strftime('%d/%m/%Y às %H:%M:%S')}")
    print("=" * 75)

    if not os.path.exists(VARREDURA_FILE):
        print(f"❌ Arquivo de varredura não encontrado: {VARREDURA_FILE}")
        return

    with open(VARREDURA_FILE, "r", encoding="utf-8") as f:
        varredura = json.load(f)
    aulas = varredura.get("aulas", [])
    total_aulas = len(aulas)
    total_gb = varredura.get("total_gb", 35.90)
    total_horas = varredura.get("total_horas", 24.91)
    print(f"Total de vídeos no acervo: {total_aulas} ({total_gb} GB, {total_horas} h)")

    progresso = carregar_progresso()
    concluidos = progresso.get("concluidos", [])
    inicio_str = progresso.get("inicio_coleta")
    print(f"Vídeos já concluídos: {len(concluidos)} de {total_aulas}")

    client = TelegramClient(SESSION_PATH, API_ID, API_HASH)
    await client.connect()
    if not await client.is_user_authorized():
        print("❌ Sessão do Telegram não autorizada!")
        return

    canal = await client.get_entity(CHANNEL_ID)
    print(f"Canal conectado: {canal.title} (ID: {canal.id})")

    if not concluidos:
        git_commit_push(f"feat(a-ordem): estrutura inicial do curso A Ordem - Felipe Alves ({total_aulas} vídeos, {total_gb} GB + 23 PDFs)")

    tempos_por_aula = []

    for idx, aula in enumerate(aulas, 1):
        mid = aula["msg_id"]
        if mid in concluidos:
            continue

        aula_inicio = time.time()
        tag = aula.get("tag", f"#F{idx:02d}")
        clean_title = aula.get("titulo", f"Aula_{mid}")
        mod = aula.get("modulo", "Geral")
        size_mb = aula.get("size_mb", 0)
        dur_min = aula.get("duration_min", 0)

        slug = f"Aula_{tag.replace('#', '')}_{mid}"
        md_file = os.path.join(TRANSCRICOES_DIR, f"{slug}.md")
        dl_sub = os.path.join(TEMP_DIR, f"dl_{mid}")
        temp_audio = os.path.join(TEMP_DIR, f"temp_{mid}.wav")
        base_out = os.path.join(TEMP_DIR, f"whisper_{mid}")

        done_so_far = len(concluidos)
        print(f"\n▶️ [{done_so_far + 1}/{total_aulas}] Processando: {tag} - {clean_title} ({dur_min} min, {size_mb} MB)")
        print(f"   Módulo: {mod}")

        if tempos_por_aula:
            media_seg = sum(tempos_por_aula) / len(tempos_por_aula)
            restantes = total_aulas - done_so_far
            eta_seg = media_seg * restantes
            eta_h = int(eta_seg // 3600)
            eta_m = int((eta_seg % 3600) // 60)
            print(f"   ⏱️ ETA: ~{eta_h}h {eta_m}min ({restantes} vídeos restantes, média {media_seg:.0f}s/vídeo)")

        progresso["em_andamento"] = {
            "msg_id": mid,
            "tag": tag,
            "titulo": clean_title,
            "modulo": mod,
            "size_mb": size_mb,
            "duration_min": dur_min,
            "etapa": "📥 Baixando Vídeo",
        }
        salvar_progresso(progresso)
        atualizar_status_markdown(concluidos, progresso["em_andamento"], total_aulas, total_gb, total_horas, inicio_str)

        temp_video = None
        try:
            t_dl0 = time.time()
            print(f"   📥 Baixando vídeo do Telegram (ID {mid}, {size_mb} MB)...")
            msg = await client.get_messages(canal, ids=mid)
            if not msg or not msg.media:
                print("   ⚠️ Mensagem sem mídia. Pulando...")
                concluidos.append(mid)
                salvar_progresso(progresso)
                continue

            temp_video = await baixar_video_rapido(client, msg, dl_sub)
            t_dl = time.time() - t_dl0
            if not temp_video or not os.path.exists(temp_video) or os.path.getsize(temp_video) < 1000:
                print("   ❌ Erro no download do vídeo.")
                continue
            print(f"   ✅ Download concluído em {t_dl:.1f}s ({size_mb / max(t_dl, 0.1):.2f} MB/s)")

            progresso["em_andamento"]["etapa"] = "🎵 Extraindo Áudio"
            salvar_progresso(progresso)
            atualizar_status_markdown(concluidos, progresso["em_andamento"], total_aulas, total_gb, total_horas, inicio_str)
            print("   🎵 Extraindo áudio (16kHz WAV mono)...")
            cmd_ffmpeg = [
                FFMPEG_BIN, "-y",
                "-i", temp_video,
                "-vn", "-ar", "16000", "-ac", "1",
                temp_audio,
            ]
            subprocess.run(cmd_ffmpeg, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, check=True)

            shutil.rmtree(dl_sub, ignore_errors=True)
            print("   🧹 Vídeo temporário removido (disco preservado).")

            progresso["em_andamento"]["etapa"] = "✍️ Whisper Metal M1"
            salvar_progresso(progresso)
            atualizar_status_markdown(concluidos, progresso["em_andamento"], total_aulas, total_gb, total_horas, inicio_str)
            t_w0 = time.time()
            print("   ✍️ Transcrevendo com Whisper Large-v3-Turbo quantizado Metal...")
            timestamps, texto_corrido = transcrever_com_whisper_cli(temp_audio, base_out)
            t_w = time.time() - t_w0
            print(f"   ✅ Whisper concluído em {t_w:.1f}s")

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
            )
            print(f"   ✅ Transcrição salva: {os.path.basename(md_file)}")

            if os.path.exists(temp_audio):
                os.remove(temp_audio)

            concluidos.append(mid)
            progresso["concluidos"] = concluidos
            progresso["em_andamento"] = None
            salvar_progresso(progresso)
            atualizar_status_markdown(concluidos, None, total_aulas, total_gb, total_horas, inicio_str)

            aula_tempo = time.time() - aula_inicio
            tempos_por_aula.append(aula_tempo)
            print(f"   ⏱️ Tempo total deste vídeo: {aula_tempo:.0f}s")

            git_commit_push(f"feat(a-ordem): transcreve {tag} - {clean_title} ({len(concluidos)}/{total_aulas})")

        except Exception as e:
            print(f"   ❌ Erro ao processar vídeo {mid}: {e}")
            import traceback
            traceback.print_exc()
            shutil.rmtree(dl_sub, ignore_errors=True)
            if os.path.exists(temp_audio):
                try:
                    os.remove(temp_audio)
                except Exception:
                    pass

    await client.disconnect()
    progresso["em_andamento"] = None
    salvar_progresso(progresso)
    atualizar_status_markdown(concluidos, None, total_aulas, total_gb, total_horas, inicio_str)

    total_tempo = time.time() - inicio
    horas = int(total_tempo // 3600)
    minutos = int((total_tempo % 3600) // 60)

    print(f"\n{'=' * 75}")
    print("🏁 PIPELINE CONCLUÍDO COM SUCESSO!")
    print(f"   {len(concluidos)} de {total_aulas} vídeos processados")
    print(f"   Tempo total: {horas}h {minutos}min")
    print("   Custo: R$ 0,00 (0 tokens de IA)")
    print(f"{'=' * 75}")


if __name__ == "__main__":
    asyncio.run(main())
