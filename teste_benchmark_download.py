import time
import os
import sys
import asyncio
from telethon import TelegramClient
from FastTelethonhelper import fast_download

sys.stdout.reconfigure(encoding='utf-8')

API_ID = 33053712
API_HASH = "08a79218fc18898c86d4da55669db858"
SESSION_PATH = "C:/Users/marco/OneDrive/Desktop/Ia/cerebro-geral-mp7/Maestro/telegram_worker"
TARGET_CHANNEL_ID = -1003844246747

TEST_DIR = "C:/Users/marco/OneDrive/Desktop/Ia/cerebro-geral-mp7/Maestro/Cursos/Venda_Todo_Santo_Dia_2026/temp_test"
os.makedirs(TEST_DIR, exist_ok=True)

async def testar_velocidades():
    async with TelegramClient(SESSION_PATH, API_ID, API_HASH) as client:
        channel = await client.get_entity(TARGET_CHANNEL_ID)
        # Mensagem 5 tem ~10 MB (ideal para benchmark rápido e preciso)
        msg = await client.get_messages(channel, ids=5)
        if not msg or not msg.media:
            print("Mensagem 5 não encontrada.")
            return

        tamanho_mb = round(msg.file.size / (1024 * 1024), 2)
        print(f"Arquivo de teste: {msg.file.name} - Tamanho: {tamanho_mb} MB")

        # TESTE 1: Download Normal Telethon
        file_normal = os.path.join(TEST_DIR, "teste_normal.mp4")
        if os.path.exists(file_normal): os.remove(file_normal)
        print("\n[1/2] Iniciando Download Padrão (Sequencial)...")
        t0 = time.time()
        await client.download_media(msg, file=file_normal)
        t_normal = time.time() - t0
        speed_normal = round(tamanho_mb / t_normal, 2)
        print(f"Padrao concluido em: {round(t_normal, 2)}s (~{speed_normal} MB/s)")
        if os.path.exists(file_normal): os.remove(file_normal)

        # TESTE 2: Download Turbo Paralelo (FastTelethonhelper + cryptg)
        print("\n[2/2] Iniciando Download Turbo Paralelo (FastTelethon + cryptg)...")
        t0 = time.time()
        caminho_turbo = await fast_download(client, msg, download_folder=TEST_DIR)
        t_turbo = time.time() - t0
        speed_turbo = round(tamanho_mb / t_turbo, 2)
        print(f"Turbo concluido em: {round(t_turbo, 2)}s (~{speed_turbo} MB/s)")
        if os.path.exists(caminho_turbo): os.remove(caminho_turbo)

        ganho = round(t_normal / t_turbo, 1) if t_turbo > 0 else 1
        print("\n" + "="*50)
        print(f"RESULTADO COMPARATIVO:")
        print(f"- Metodo Padrao: {round(t_normal, 2)}s ({speed_normal} MB/s)")
        print(f"- Metodo Turbo : {round(t_turbo, 2)}s ({speed_turbo} MB/s)")
        print(f"- ACELERACAO   : {ganho}x MAIS RAPIDO!")
        print("="*50)

if __name__ == "__main__":
    asyncio.run(testar_velocidades())
