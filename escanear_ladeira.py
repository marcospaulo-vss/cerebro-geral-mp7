import sys
import asyncio
import json
from telethon import TelegramClient
from telethon.tl.types import MessageMediaDocument, DocumentAttributeVideo, DocumentAttributeAudio

sys.stdout.reconfigure(encoding='utf-8')

API_ID = 33053712
API_HASH = "08a79218fc18898c86d4da55669db858"
SESSION_PATH = "C:/Users/marco/OneDrive/Desktop/Ia/cerebro-geral-mp7/Maestro/telegram_session"
TARGET_CHANNEL_ID = -1003844246747

async def main():
    async with TelegramClient(SESSION_PATH, API_ID, API_HASH) as client:
        channel = await client.get_entity(TARGET_CHANNEL_ID)
        print(f"Iniciando varredura em: {channel.title} (ID: {TARGET_CHANNEL_ID})")
        
        aulas = []
        total_size_bytes = 0
        total_duration_sec = 0
        
        async for msg in client.iter_messages(channel, reverse=True):
            if msg.media and hasattr(msg, 'document') and msg.document:
                doc = msg.document
                is_video = False
                is_audio = False
                duration = 0
                file_name = "sem_nome"
                
                for attr in doc.attributes:
                    if isinstance(attr, DocumentAttributeVideo):
                        is_video = True
                        duration = attr.duration
                    elif isinstance(attr, DocumentAttributeAudio):
                        is_audio = True
                        duration = attr.duration
                    elif hasattr(attr, 'file_name') and attr.file_name:
                        file_name = attr.file_name

                if is_video or is_audio or doc.mime_type.startswith(('video/', 'audio/')):
                    size_mb = round(doc.size / (1024 * 1024), 2)
                    total_size_bytes += doc.size
                    total_duration_sec += duration
                    
                    titulo = msg.text or file_name or f"Aula_{msg.id}"
                    primeira_linha = titulo.strip().split('\n')[0][:80]
                    
                    aulas.append({
                        "msg_id": msg.id,
                        "file_name": file_name,
                        "titulo": primeira_linha,
                        "duration_sec": duration,
                        "size_mb": size_mb,
                        "mime": doc.mime_type
                    })

        total_size_gb = round(total_size_bytes / (1024 * 1024 * 1024), 2)
        total_horas = round(total_duration_sec / 3600, 2)
        
        relatorio = {
            "canal": channel.title,
            "total_aulas": len(aulas),
            "tamanho_total_gb": total_size_gb,
            "duracao_total_horas": total_horas,
            "aulas": aulas
        }
        
        with open("C:/Users/marco/OneDrive/Desktop/Ia/cerebro-geral-mp7/Maestro/varredura_ladeira.json", "w", encoding="utf-8") as f:
            json.dump(relatorio, f, ensure_ascii=False, indent=2)
            
        print("\n" + "="*50)
        print("VARREDURA CONCLUÍDA COM SUCESSO!")
        print(f"Total de Aulas/Vídeos Encontrados: {len(aulas)}")
        print(f"Tamanho total dos Vídeos: {total_size_gb} GB")
        print(f"Duração total do curso: {total_horas} horas")
        print("="*50)

if __name__ == "__main__":
    asyncio.run(main())
