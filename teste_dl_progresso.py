import asyncio
import os
import sys
import time
from telethon import TelegramClient

sys.stdout.reconfigure(encoding='utf-8')

API_ID = 33053712
API_HASH = "08a79218fc18898c86d4da55669db858"
SESSION_PATH = "C:/Users/marco/OneDrive/Desktop/Ia/cerebro-geral-mp7/Maestro/telegram_worker"
TARGET_CHANNEL_ID = -1003844246747

TEST_DIR = "C:/Users/marco/OneDrive/Desktop/Ia/cerebro-geral-mp7/Maestro/Cursos/Venda_Todo_Santo_Dia_2026/temp_test"
os.makedirs(TEST_DIR, exist_ok=True)

def callback_progresso(recebido, total):
    pct = round((recebido / total) * 100, 1)
    mb_rec = round(recebido / (1024*1024), 2)
    mb_tot = round(total / (1024*1024), 2)
    print(f"\rProgresso: {pct}% ({mb_rec} MB de {mb_tot} MB)", end="", flush=True)

async def test_dl():
    async with TelegramClient(SESSION_PATH, API_ID, API_HASH) as client:
        print("Obtendo canal...")
        channel = await client.get_entity(TARGET_CHANNEL_ID)
        print("Obtendo mensagem ID 5...")
        msg = await client.get_messages(channel, ids=5)
        print(f"Mensagem encontrada: {msg.file.name} ({round(msg.file.size/(1024*1024), 2)} MB)")
        
        target = os.path.join(TEST_DIR, "teste_5.mp4")
        t0 = time.time()
        print("Iniciando download_media com cryptg acelerado...")
        await client.download_media(msg, file=target, progress_callback=callback_progresso)
        dt = time.time() - t0
        mb = round(os.path.getsize(target) / (1024*1024), 2)
        print(f"\nDownload concluido em {round(dt, 2)}s (~{round(mb/dt, 2)} MB/s)!")
        if os.path.exists(target):
            os.remove(target)

if __name__ == "__main__":
    asyncio.run(test_dl())
