import asyncio
import os
import sys
from telethon import TelegramClient

sys.stdout.reconfigure(encoding='utf-8')

API_ID = 33053712
API_HASH = "08a79218fc18898c86d4da55669db858"
SESSION_PATH = "C:/Users/marco/OneDrive/Desktop/Ia/cerebro-geral-mp7/Maestro/telegram_worker"

async def test_conn():
    print("Conectando ao Telegram...")
    client = TelegramClient(SESSION_PATH, API_ID, API_HASH)
    await client.connect()
    if not await client.is_user_authorized():
        print("Sessão não autorizada!")
    else:
        me = await client.get_me()
        print(f"Autorizado com sucesso como: {me.first_name} ({me.phone})")
    await client.disconnect()

if __name__ == "__main__":
    asyncio.run(test_conn())
