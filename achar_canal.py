import sys
import asyncio
from telethon import TelegramClient

sys.stdout.reconfigure(encoding='utf-8')

API_ID = 33053712
API_HASH = "08a79218fc18898c86d4da55669db858"
SESSION_PATH = "C:/Users/marco/OneDrive/Desktop/Ia/cerebro-geral-mp7/Maestro/telegram_session"

async def main():
    async with TelegramClient(SESSION_PATH, API_ID, API_HASH) as client:
        print("Procurando o canal do Leandro Ladeira / Venda Todo Santo Dia...\n")
        dialogs = await client.get_dialogs()
        encontrados = []
        for d in dialogs:
            nome = d.name.lower()
            if "venda todo" in nome or "ladeira" in nome or "3844246747" in str(d.id):
                encontrados.append(d)
                print(f"ENCONTRADO: {d.name} | ID: {d.id} | Tipo: {'Canal' if d.is_channel else 'Grupo'}")
        
        if not encontrados:
            print("Tentando buscar pelo ID -1003844246747 diretamente...")
            try:
                entity = await client.get_entity(-1003844246747)
                print(f"ENCONTRADO POR ID: {entity.title} | ID: {entity.id}")
            except Exception as e:
                print(f"Erro ao buscar por ID: {e}")

if __name__ == "__main__":
    asyncio.run(main())
