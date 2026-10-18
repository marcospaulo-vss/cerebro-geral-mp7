import sys
import json
import asyncio
from telethon import TelegramClient
from telethon.errors import SessionPasswordNeededError

API_ID = 33053712
API_HASH = "08a79218fc18898c86d4da55669db858"
SESSION_PATH = r"C:\Users\marco\OneDrive\Desktop\Ia\cerebro-geral-mp7\Maestro\telegram_worker"
TEMP_AUTH = r"C:\Users\marco\OneDrive\Desktop\Ia\cerebro-geral-mp7\Maestro\auth_temp.json"

async def solicitar_codigo(phone):
    client = TelegramClient(SESSION_PATH, API_ID, API_HASH)
    await client.connect()
    
    if await client.is_user_authorized():
        me = await client.get_me()
        print(f"JA_AUTORIZADO: {me.first_name} (@{me.username})")
        await client.disconnect()
        return

    result = await client.send_code_request(phone)
    with open(TEMP_AUTH, "w", encoding="utf-8") as f:
        json.dump({"phone": phone, "phone_code_hash": result.phone_code_hash}, f)
    tipo = type(result.type).__name__
    print(f"CODIGO_ENVIADO: Destino={tipo} ({result.type}) para {phone}")
    await client.disconnect()

async def confirmar_codigo(code, password=None):
    with open(TEMP_AUTH, "r", encoding="utf-8") as f:
        data = json.load(f)
    phone = data["phone"]
    phone_code_hash = data["phone_code_hash"]

    client = TelegramClient(SESSION_PATH, API_ID, API_HASH)
    await client.connect()
    try:
        await client.sign_in(phone=phone, code=code, phone_code_hash=phone_code_hash)
    except SessionPasswordNeededError:
        if password:
            await client.sign_in(password=password)
        else:
            print("PRECISA_2FA: Sua conta possui senha de duas etapas (2FA).")
            await client.disconnect()
            return
    except Exception as e:
        print(f"ERRO: {e}")
        await client.disconnect()
        return

    me = await client.get_me()
    print(f"SUCESSO: Conectado com sucesso como {me.first_name} (@{me.username}) - ID: {me.id}!")
    await client.disconnect()

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Uso: python auth_telegram.py enviar <telefone> OU python auth_telegram.py confirmar <codigo> [senha_2fa]")
        sys.exit(1)
        
    acao = sys.argv[1].lower()
    if acao == "enviar":
        phone = sys.argv[2]
        asyncio.run(solicitar_codigo(phone))
    elif acao == "confirmar":
        code = sys.argv[2]
        pwd = sys.argv[3] if len(sys.argv) > 3 else None
        asyncio.run(confirmar_codigo(code, pwd))
    else:
        print(f"Acao desconhecida: {acao}")
