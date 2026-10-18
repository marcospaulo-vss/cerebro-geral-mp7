import os
from telethon.sync import TelegramClient

API_ID = 33053712
API_HASH = "08a79218fc18898c86d4da55669db858"
SESSION_NAME = "telegram_session"

print("="*50)
print("INICIANDO AUTENTICAÇÃO DO TELEGRAM")
print("="*50)
print("Digite seu número com +55 (ex: +5511999998888)")

client = TelegramClient(SESSION_NAME, API_ID, API_HASH)
client.start()

print("\n" + "="*50)
print("LOGIN REALIZADO COM SUCESSO!")
me = client.get_me()
print(f"Logado como: {me.first_name} (@{me.username}) - ID: {me.id}")
print("="*50)
client.disconnect()
