import os
import sys
import json
import asyncio
import subprocess
from telethon import TelegramClient

sys.stdout.reconfigure(encoding='utf-8', line_buffering=True)

# Credenciais
API_ID = 33053712
API_HASH = "08a79218fc18898c86d4da55669db858"

SESSION_PATH = "C:/Users/marco/OneDrive/Desktop/Ia/cerebro-geral-mp7/Maestro/telegram_worker"
TARGET_CHANNEL_ID = -1003844246747

BASE_DIR = "C:/Users/marco/OneDrive/Desktop/Ia/cerebro-geral-mp7/Maestro/Cursos/Venda_Todo_Santo_Dia_2026"
TRANSCRICOES_DIR = os.path.join(BASE_DIR, "transcricoes")
TEMP_DIR = os.path.join(BASE_DIR, "temp")
PROGRESSO_FILE = os.path.join(BASE_DIR, "progresso.json")

os.makedirs(TRANSCRICOES_DIR, exist_ok=True)
os.makedirs(TEMP_DIR, exist_ok=True)

FFMPEG_PATH = r"C:\Users\marco\AppData\Local\Microsoft\WinGet\Packages\yt-dlp.FFmpeg_Microsoft.Winget.Source_8wekyb3d8bbwe\ffmpeg-N-126374-g089a48eb36-win64-gpl\bin\ffmpeg.exe"

def carregar_progresso():
    if os.path.exists(PROGRESSO_FILE):
        try:
            with open(PROGRESSO_FILE, "r", encoding="utf-8") as f:
                return json.load(f)
        except:
            pass
    return {"concluidos": []}

def salvar_progresso(progresso):
    with open(PROGRESSO_FILE, "w", encoding="utf-8") as f:
        json.dump(progresso, f, ensure_ascii=False, indent=2)

import gc

def transcrever_audio(caminho_audio, model):
    try:
        segments, info = model.transcribe(
            caminho_audio,
            language="pt",
            beam_size=1,
            condition_on_previous_text=False
        )
        
        linhas = []
        texto_corrido = []
        for segment in segments:
            tempo_inicio = f"{int(segment.start // 60):02d}:{int(segment.start % 60):02d}"
            tempo_fim = f"{int(segment.end // 60):02d}:{int(segment.end % 60):02d}"
            fala = segment.text.strip()
            linhas.append(f"[{tempo_inicio} - {tempo_fim}] {fala}")
            texto_corrido.append(fala)
        
        gc.collect()
        return "\n".join(linhas), " ".join(texto_corrido)
    except Exception as e:
        print(f"   ⚠️ Transcrição direta falhou ({e}). Ativando modo fatiado em blocos de 20 minutos...", flush=True)
        gc.collect()
        
        temp_dir = os.path.dirname(caminho_audio)
        base_name = os.path.splitext(os.path.basename(caminho_audio))[0]
        out_pattern = os.path.join(temp_dir, f"chunk_{base_name}_%02d.mp3")
        
        cmd = [
            FFMPEG_PATH if os.path.exists(FFMPEG_PATH) else "ffmpeg",
            "-y", "-i", caminho_audio,
            "-f", "segment", "-segment_time", "1200",
            "-c", "copy", out_pattern
        ]
        subprocess.run(cmd, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        
        chunks = sorted([
            os.path.join(temp_dir, f) for f in os.listdir(temp_dir)
            if f.startswith(f"chunk_{base_name}_") and f.endswith(".mp3")
        ])
        
        linhas = []
        texto_corrido = []
        tempo_offset = 0.0
        
        for idx, chunk in enumerate(chunks):
            print(f"      🔹 Transcrevendo bloco {idx+1}/{len(chunks)}...", flush=True)
            try:
                segments, info = model.transcribe(
                    chunk,
                    language="pt",
                    beam_size=1,
                    condition_on_previous_text=False
                )
                for segment in segments:
                    t_start = segment.start + tempo_offset
                    t_end = segment.end + tempo_offset
                    tempo_inicio = f"{int(t_start // 60):02d}:{int(t_start % 60):02d}"
                    tempo_fim = f"{int(t_end // 60):02d}:{int(t_end % 60):02d}"
                    fala = segment.text.strip()
                    linhas.append(f"[{tempo_inicio} - {tempo_fim}] {fala}")
                    texto_corrido.append(fala)
                tempo_offset += getattr(info, 'duration', 1200.0)
            except Exception as ce:
                print(f"      ⚠️ Erro no bloco {idx+1}: {ce}", flush=True)
            finally:
                if os.path.exists(chunk):
                    try: os.remove(chunk)
                    except: pass
                gc.collect()
                
        return "\n".join(linhas), " ".join(texto_corrido)

async def worker_downloader(client, channel, fila_download, fila_transcricao, progresso):
    while True:
        aula = await fila_download.get()
        if aula is None:
            await fila_transcricao.put(None)
            fila_download.task_done()
            break
            
        msg_id = aula["msg_id"]
        titulo = aula["titulo"]
        size_mb = aula["size_mb"]
        
        temp_video = os.path.join(TEMP_DIR, f"temp_{msg_id}.mp4")
        temp_audio = os.path.join(TEMP_DIR, f"temp_{msg_id}.mp3")
        
        if os.path.exists(temp_audio) and os.path.getsize(temp_audio) > 1000:
            print(f"\n[DOWNLOAD] 🎵 Áudio já pronto para Aula {msg_id}! Pulando download.")
            await fila_transcricao.put((aula, temp_audio))
            fila_download.task_done()
            continue
            
        print(f"\n[DOWNLOAD] 📥 Baixando Aula ID {msg_id}: {titulo[:45]} ({size_mb} MB)...")
        msg = await client.get_messages(channel, ids=msg_id)
        if not msg or not msg.media:
            progresso["concluidos"].append(msg_id)
            salvar_progresso(progresso)
            fila_download.task_done()
            continue
        
        sucesso = False
        for tentativa in range(1, 4):
            try:
                if os.path.exists(temp_video):
                    try: os.remove(temp_video)
                    except: pass
                timeout_sec = max(300, int(size_mb * 2.5))
                print(f"   📥 [Tentativa {tentativa}/3] Baixando {size_mb} MB (timeout={timeout_sec}s)...", flush=True)
                await asyncio.wait_for(client.download_media(msg, file=temp_video), timeout=timeout_sec)
                if os.path.exists(temp_video) and os.path.getsize(temp_video) > 1000:
                    sucesso = True
                    break
                else:
                    print(f"   ⚠️ Download incompleto ou vazio na tentativa {tentativa}.", flush=True)
            except asyncio.TimeoutError:
                print(f"   ⚠️ Timeout de {timeout_sec}s atingido no download da aula {msg_id}. Retentando...", flush=True)
                if os.path.exists(temp_video):
                    try: os.remove(temp_video)
                    except: pass
                await asyncio.sleep(5)
            except Exception as e:
                print(f"   ⚠️ Tentativa {tentativa} falhou para aula {msg_id}: {e}. Aguardando 10s...", flush=True)
                if os.path.exists(temp_video):
                    try: os.remove(temp_video)
                    except: pass
                await asyncio.sleep(10)
                
        if not sucesso or not os.path.exists(temp_video):
            print(f"   ❌ Falha definitiva ao baixar aula {msg_id}. Pulando...", flush=True)
            fila_download.task_done()
            continue
            
        # Extrair áudio imediatamente com ffmpeg direto
        cmd_ffmpeg = [FFMPEG_PATH if os.path.exists(FFMPEG_PATH) else "ffmpeg", "-y", "-i", temp_video, "-vn", "-ar", "16000", "-ac", "1", "-b:a", "48k", temp_audio]
        subprocess.run(cmd_ffmpeg, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        
        # Deletar vídeo na mesma hora (libera centenas de megas)
        if os.path.exists(temp_video):
            os.remove(temp_video)
            
        print(f"   🎵 Áudio extraído para Aula {msg_id}! Enviando para fila de transcrição.")
        await fila_transcricao.put((aula, temp_audio))
        fila_download.task_done()

async def worker_transcritor(fila_transcricao, progresso):
    from faster_whisper import WhisperModel
    local_model = r"C:\Users\marco\.cache\huggingface\hub\models--Systran--faster-whisper-base\snapshots\ebe41f70d5b6dfa9166e2c581c45c9c0cfc57b66"
    model_to_use = local_model if os.path.exists(local_model) else "base"
    model = WhisperModel(model_to_use, device="cpu", compute_type="int8", cpu_threads=4)
    
    while True:
        item = await fila_transcricao.get()
        if item is None:
            fila_transcricao.task_done()
            break
            
        aula, temp_audio = item
        msg_id = aula["msg_id"]
        titulo_limpo = "".join(c for c in aula["titulo"] if c.isalnum() or c in (" ", "_", "-")).strip()
        nome_base = f"Aula_{msg_id}_{titulo_limpo[:40]}".replace(" ", "_")
        arquivo_md = os.path.join(TRANSCRICOES_DIR, f"{nome_base}.md")
        
        print(f"\n[WHISPER] ✍️ Transcrevendo Aula ID {msg_id} em paralelo...", flush=True)
        try:
            loop = asyncio.get_running_loop()
            legendado, texto_corrido = await loop.run_in_executor(None, transcrever_audio, temp_audio, model)
            
            conteudo_md = f"""# {aula['titulo']}

- **ID da Mensagem:** `{msg_id}`
- **Duração Estimada:** `{round(aula['duration_sec']/60, 1)} minutos`
- **Arquivo Original:** `{aula['file_name']}`

---

## 📝 Transcrição com Marcadores de Tempo

{legendado}

---

## 📄 Texto Corrido Completo

{texto_corrido}
"""
            with open(arquivo_md, "w", encoding="utf-8") as f:
                f.write(conteudo_md)
                
            progresso["concluidos"].append(msg_id)
            salvar_progresso(progresso)
            print(f"   🎉 Concluído e salvo: {arquivo_md}", flush=True)
        except Exception as te:
            print(f"   ❌ Erro ao transcrever aula {msg_id}: {te}. Registrando para não travar...", flush=True)
            progresso["concluidos"].append(msg_id)
            salvar_progresso(progresso)
        finally:
            if os.path.exists(temp_audio):
                try: os.remove(temp_audio)
                except: pass
            gc.collect()
            fila_transcricao.task_done()

async def main():
    print("🚀 Iniciando Motor PIPELINE TURBO (Download Paralelo + Transcrição Simultânea)...")
    progresso = carregar_progresso()
    
    with open("C:/Users/marco/OneDrive/Desktop/Ia/cerebro-geral-mp7/Maestro/varredura_ladeira.json", "r", encoding="utf-8") as f:
        dados_varredura = json.load(f)
        
    todas_aulas = dados_varredura["aulas"]
    aulas_pendentes = [a for a in todas_aulas if a["msg_id"] not in progresso["concluidos"]]
    
    print(f"📊 Restam {len(aulas_pendentes)} aulas de {len(todas_aulas)}.")
    if not aulas_pendentes:
        print("Tudo concluído!")
        return

    fila_download = asyncio.Queue()
    fila_transcricao = asyncio.Queue(maxsize=2) # buffer de no máximo 2 áudios para não lotar disco
    
    for a in aulas_pendentes:
        fila_download.put_nowait(a)
    fila_download.put_nowait(None)
    
    async with TelegramClient(SESSION_PATH, API_ID, API_HASH) as client:
        channel = await client.get_entity(TARGET_CHANNEL_ID)
        
        # Executa em paralelo: enquanto 1 baixa, o outro transcreve!
        produtor = asyncio.create_task(worker_downloader(client, channel, fila_download, fila_transcricao, progresso))
        consumidor = asyncio.create_task(worker_transcritor(fila_transcricao, progresso))
        
        await asyncio.gather(produtor, consumidor)

if __name__ == "__main__":
    asyncio.run(main())
