import sys
import asyncio
from telethon import TelegramClient

# Forçar UTF-8 para evitar erros de emoji no terminal do Windows
sys.stdout.reconfigure(encoding='utf-8')

API_ID = 33053712
API_HASH = "08a79218fc18898c86d4da55669db858"
SESSION_PATH = "C:/Users/marco/OneDrive/Desktop/Ia/cerebro-geral-mp7/Maestro/telegram_session"

async def main():
    async with TelegramClient(SESSION_PATH, API_ID, API_HASH) as client:
        print("--- SEUS GRUPOS E CANAIS NO TELEGRAM ---\n")
        dialogs = await client.get_dialogs()
        for d in dialogs:
            if d.is_group or d.is_channel:
                tipo = "Canal" if d.is_channel else "Grupo"
                print(f"[{tipo}] {d.name}  -->  ID: {d.id}")

if __name__ == "__main__":
    asyncio.run(main())
