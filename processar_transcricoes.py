import os
import sys
import json
import asyncio
import subprocess
from telethon import TelegramClient
from faster_whisper import WhisperModel

sys.stdout.reconfigure(encoding='utf-8')

# Configurações do Telegram
API_ID = 33053712
API_HASH = "08a79218fc18898c86d4da55669db858"
SESSION_PATH = "C:/Users/marco/OneDrive/Desktop/Ia/cerebro-geral-mp7/Maestro/telegram_session"
TARGET_CHANNEL_ID = -1003844246747

# Pastas de Destino
BASE_DIR = "C:/Users/marco/OneDrive/Desktop/Ia/cerebro-geral-mp7/Maestro/Cursos/Venda_Todo_Santo_Dia_2026"
TRANSCRICOES_DIR = os.path.join(BASE_DIR, "transcricoes")
TEMP_DIR = os.path.join(BASE_DIR, "temp")
PROGRESSO_FILE = os.path.join(BASE_DIR, "progresso.json")

os.makedirs(TRANSCRICOES_DIR, exist_ok=True)
os.makedirs(TEMP_DIR, exist_ok=True)

def carregar_progresso():
    if os.path.exists(PROGRESSO_FILE):
        with open(PROGRESSO_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    return {"concluidos": []}

def salvar_progresso(progresso):
    with open(PROGRESSO_FILE, "w", encoding="utf-8") as f:
        json.dump(progresso, f, ensure_ascii=False, indent=2)

def transcrever_audio(caminho_audio, model):
    print("      Iniciando transcrição com Faster-Whisper...")
    segments, info = model.transcribe(caminho_audio, language="pt", beam_size=5)
    
    linhas = []
    texto_completo = []
    for segment in segments:
        tempo_inicio = f"{int(segment.start // 60):02d}:{int(segment.start % 60):02d}"
        tempo_fim = f"{int(segment.end // 60):02d}:{int(segment.end % 60):02d}"
        fala = segment.text.strip()
        linhas.append(f"[{tempo_inicio} - {tempo_fim}] {fala}")
        texto_completo.append(fala)
    
    return "\n".join(linhas), " ".join(texto_completo)

async def processar_lote(limite_aulas=3):
    progresso = carregar_progresso()
    
    with open("C:/Users/marco/OneDrive/Desktop/Ia/cerebro-geral-mp7/Maestro/varredura_ladeira.json", "r", encoding="utf-8") as f:
        dados_varredura = json.load(f)
    
    todas_aulas = dados_varredura["aulas"]
    aulas_pendentes = [a for a in todas_aulas if a["msg_id"] not in progresso["concluidos"]]
    
    if not aulas_pendentes:
        print("Todas as aulas do canal já foram transcritas!")
        return

    print(f"\nCarregando modelo Whisper otimizado...")
    model = WhisperModel("base", device="cpu", compute_type="int8")
    print("Modelo carregado com sucesso!\n")
    
    async with TelegramClient(SESSION_PATH, API_ID, API_HASH) as client:
        channel = await client.get_entity(TARGET_CHANNEL_ID)
        
        processadas = 0
        for aula in aulas_pendentes:
            if processadas >= limite_aulas:
                print(f"\nLote de {limite_aulas} aulas finalizado com sucesso!")
                break
                
            msg_id = aula["msg_id"]
            titulo_limpo = "".join(c for c in aula["titulo"] if c.isalnum() or c in (" ", "_", "-")).strip()
            nome_base = f"Aula_{msg_id}_{titulo_limpo[:40]}".replace(" ", "_")
            arquivo_md = os.path.join(TRANSCRICOES_DIR, f"{nome_base}.md")
            
            print(f"[{processadas + 1}/{limite_aulas}] Processando Aula ID {msg_id}: {aula['titulo']}")
            print(f"      Tamanho do vídeo original: {aula['size_mb']} MB | Duração: {round(aula['duration_sec']/60, 1)} min")
            
            msg = await client.get_messages(channel, ids=msg_id)
            if not msg or not msg.media:
                print("      Nenhuma mídia encontrada na mensagem.")
                continue
                
            temp_video = os.path.join(TEMP_DIR, f"temp_{msg_id}.mp4")
            temp_audio = os.path.join(TEMP_DIR, f"temp_{msg_id}.mp3")
            
            print("      Baixando vídeo do Telegram...")
            try:
                await client.download_media(msg, file=temp_video)
            except Exception as e:
                print(f"      Erro no download: {e}. Aguardando 15s...")
                await asyncio.sleep(15)
                continue
            
            print("      Extraindo áudio leve (.mp3) via FFmpeg...")
            subprocess.run(
                ["ffmpeg", "-y", "-i", temp_video, "-vn", "-ar", "16000", "-ac", "1", "-b:a", "48k", temp_audio],
                stdout=subprocess.DEVNULL,
                stderr=subprocess.DEVNULL
            )
            
            # Remove o vídeo pesado imediatamente
            if os.path.exists(temp_video):
                os.remove(temp_video)
                
            # Transcreve o áudio
            legendado, texto_corrido = transcrever_audio(temp_audio, model)
            
            # Remove o áudio temporário imediatamente
            if os.path.exists(temp_audio):
                os.remove(temp_audio)
                
            # Grava a transcrição formatada em Markdown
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
                
            print(f"      Transcrição salva com sucesso em: {arquivo_md}")
            
            progresso["concluidos"].append(msg_id)
            salvar_progresso(progresso)
            processadas += 1

if __name__ == "__main__":
    limite = int(sys.argv[1]) if len(sys.argv) > 1 else 3
    asyncio.run(processar_lote(limite))
