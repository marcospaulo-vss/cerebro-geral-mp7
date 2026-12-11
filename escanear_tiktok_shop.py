#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Scanner do Canal Telegram: Ciência do TikTok Shop – Moisés Leal
Mapeia todas as aulas com metadados (tag, título, módulo, tamanho, duração).
"""

import os
import sys
import json
import re
import shutil
import asyncio
from telethon import TelegramClient
from dotenv import load_dotenv

sys.stdout.reconfigure(encoding='utf-8', line_buffering=True)

# Caminhos
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
MP7_ENGINE_DIR = "/Users/admcsm/mp7-engine"
ENV_PATH = os.path.join(MP7_ENGINE_DIR, ".env")
load_dotenv(ENV_PATH)

API_ID = int(os.getenv("TELEGRAM_API_ID", 33053712))
API_HASH = os.getenv("TELEGRAM_API_HASH", "08a79218fc18898c86d4da55669db858")
ORIGINAL_SESSION = os.path.join(MP7_ENGINE_DIR, "telegram_session.session")
SESSION_FILE = "/tmp/tiktok_shop_scanner.session"
SESSION_PATH = "/tmp/tiktok_shop_scanner"
CHANNEL_ID = -1004439652749

OUTPUT_FILE = os.path.join(BASE_DIR, "varredura_tiktok_shop.json")

# Copiar sessão isolada
if os.path.exists(ORIGINAL_SESSION):
    shutil.copy2(ORIGINAL_SESSION, SESSION_FILE)

def extrair_modulo_e_titulo(caption, file_name):
    """Extrai tag, título e módulo do caption ou nome do arquivo."""
    tag = ""
    titulo = ""
    modulo = "Geral"

    if caption:
        # Tentar extrair tag tipo #A01, #01, #AULA01, etc.
        tag_match = re.search(r'(#[A-Za-z]*\d+)', caption)
        if tag_match:
            tag = tag_match.group(1)
        
        # Tentar extrair módulo
        mod_match = re.search(r'[Mm][óo]dulo\s*(\d+)\s*[-–:]\s*(.+?)(?:\n|$)', caption)
        if mod_match:
            modulo = f"Módulo {mod_match.group(1)} - {mod_match.group(2).strip()}"
        else:
            mod_match2 = re.search(r'[Mm][óo]dulo\s*(\d+)', caption)
            if mod_match2:
                modulo = f"Módulo {mod_match2.group(1)}"
        
        # Extrair título: primeira linha limpa
        linhas = [l.strip() for l in caption.split('\n') if l.strip()]
        if linhas:
            titulo_raw = linhas[0]
            # Remover tags, emojis de decoração, e "By @..."
            titulo_raw = re.sub(r'#[A-Za-z]*\d+\s*', '', titulo_raw)
            titulo_raw = re.sub(r'\s*[-–]\s*[Bb]y\s*@\S+.*$', '', titulo_raw)
            titulo_raw = re.sub(r'[⚠️‼️❤️🔥💡🎯📌]+', '', titulo_raw)
            titulo = titulo_raw.strip(' -–—:')
    
    if not titulo and file_name:
        titulo = re.sub(r'\.[^.]+$', '', file_name)
        titulo = re.sub(r'[-_]', ' ', titulo).strip()
    
    if not tag:
        tag = "#NOTAG"
    
    return tag, titulo, modulo


async def main():
    print("=" * 75)
    print("🔍 SCANNER — CIÊNCIA DO TIKTOK SHOP (MOISÉS LEAL)")
    print("=" * 75)

    client = TelegramClient(SESSION_PATH, API_ID, API_HASH)
    await client.connect()
    if not await client.is_user_authorized():
        print("❌ Sessão do Telegram não autorizada!")
        return

    try:
        canal = await client.get_entity(CHANNEL_ID)
        print(f"✅ Canal conectado: {canal.title} (ID: {canal.id})")
    except Exception as e:
        print(f"❌ Erro ao acessar o canal: {e}")
        print("   Tentando buscar nos diálogos...")
        dialogs = await client.get_dialogs()
        encontrado = None
        for d in dialogs:
            nome = d.name.lower()
            if "tiktok" in nome or "moisés" in nome or "moises" in nome or "4439652749" in str(abs(d.id)):
                encontrado = d
                print(f"   ENCONTRADO: {d.name} | ID: {d.id}")
                break
        if not encontrado:
            print("❌ Canal não encontrado. Certifique-se de que você é membro.")
            await client.disconnect()
            return
        canal = await client.get_entity(encontrado.id)

    print("📡 Coletando todas as mensagens do canal...")
    aulas = []
    total_bytes = 0
    total_duration = 0
    contador = 0
    modulos_vistos = set()

    async for msg in client.iter_messages(canal, limit=None, reverse=True):
        if msg.video or msg.document:
            has_video = False
            size_bytes = 0
            duration = 0
            file_name = ""

            if msg.video:
                has_video = True
                size_bytes = msg.video.size or 0
                duration = msg.video.attributes[0].duration if msg.video.attributes else 0
                for attr in msg.video.attributes:
                    if hasattr(attr, 'file_name') and attr.file_name:
                        file_name = attr.file_name
                        break
            elif msg.document:
                mime = msg.document.mime_type or ""
                if "video" in mime or "audio" in mime:
                    has_video = True
                    size_bytes = msg.document.size or 0
                    for attr in msg.document.attributes:
                        if hasattr(attr, 'duration'):
                            duration = attr.duration
                        if hasattr(attr, 'file_name') and attr.file_name:
                            file_name = attr.file_name

            if has_video and size_bytes > 500000:  # > 500KB
                contador += 1
                caption = msg.text or ""
                tag, titulo, modulo = extrair_modulo_e_titulo(caption, file_name)

                if tag == "#NOTAG":
                    tag = f"#A{contador:02d}"

                size_mb = round(size_bytes / (1024 * 1024), 2)
                dur_min = round(duration / 60, 2) if duration else 0

                aulas.append({
                    "msg_id": msg.id,
                    "tag": tag,
                    "titulo": titulo if titulo else f"Aula {contador}",
                    "modulo": modulo,
                    "caption": caption,
                    "file_name": file_name,
                    "size_bytes": size_bytes,
                    "size_mb": size_mb,
                    "duration_seconds": duration,
                    "duration_min": dur_min,
                    "is_video": True
                })

                total_bytes += size_bytes
                total_duration += duration
                modulos_vistos.add(modulo)

                print(f"   [{contador}] {tag} {titulo} | {modulo} | {size_mb} MB | {dur_min} min")

    await client.disconnect()

    total_gb = round(total_bytes / (1024**3), 2)
    total_horas = round(total_duration / 3600, 2)

    resultado = {
        "curso": "Ciência do TikTok Shop",
        "especialista": "Moisés Leal",
        "slug": "ciencia-tiktok-shop-moises-leal",
        "canal_id": CHANNEL_ID,
        "total_aulas": len(aulas),
        "total_gb": total_gb,
        "total_horas": total_horas,
        "total_modulos": len(modulos_vistos),
        "modulos": sorted(list(modulos_vistos)),
        "aulas": aulas
    }

    with open(OUTPUT_FILE, "w", encoding="utf-8") as f:
        json.dump(resultado, f, ensure_ascii=False, indent=2)

    print(f"\n{'=' * 75}")
    print(f"📊 RESULTADO DA VARREDURA:")
    print(f"   Curso: Ciência do TikTok Shop – Moisés Leal")
    print(f"   Total de Aulas: {len(aulas)}")
    print(f"   Total de Módulos: {len(modulos_vistos)}")
    print(f"   Volume Total: {total_gb} GB")
    print(f"   Duração Total: {total_horas} h")
    print(f"   Arquivo salvo: {OUTPUT_FILE}")
    print(f"{'=' * 75}")


if __name__ == "__main__":
    asyncio.run(main())
