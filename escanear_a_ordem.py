#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Scanner do Canal Telegram: A Ordem – Felipe Alves (2024)
Mapeia todas as aulas com metadados (tag, título, módulo, partes split, tamanho, duração).
"""

import os
import sys
import json
import re
import shutil
import asyncio
from collections import defaultdict
from telethon import TelegramClient
from dotenv import load_dotenv

sys.stdout.reconfigure(encoding='utf-8', line_buffering=True)

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
MP7_ENGINE_DIR = "/Users/admcsm/mp7-engine"
ENV_PATH = os.path.join(MP7_ENGINE_DIR, ".env")
load_dotenv(ENV_PATH)

API_ID = int(os.getenv("TELEGRAM_API_ID", 33053712))
API_HASH = os.getenv("TELEGRAM_API_HASH", "08a79218fc18898c86d4da55669db858")
ORIGINAL_SESSION = os.path.join(MP7_ENGINE_DIR, "telegram_session.session")
SESSION_FILE = "/tmp/a_ordem_scanner.session"
SESSION_PATH = "/tmp/a_ordem_scanner"
CHANNEL_ID = -1002162017633

CURSO_SLUG = "a-ordem-felipe-alves"
CURSO_DIR = os.path.join(BASE_DIR, "cursos", CURSO_SLUG)
os.makedirs(CURSO_DIR, exist_ok=True)

OUTPUT_ROOT = os.path.join(BASE_DIR, "varredura_a_ordem.json")
OUTPUT_CURSO = os.path.join(CURSO_DIR, "varredura.json")

if os.path.exists(ORIGINAL_SESSION):
    shutil.copy2(ORIGINAL_SESSION, SESSION_FILE)


def classificar_modulo(caption: str, titulo: str) -> str:
    low_cap = (caption or "").lower()
    low_tit = (titulo or "").lower()

    if "resenha de livros" in low_cap or "resenha" in low_tit or "48 leis" in low_tit or "armas da persuas" in low_tit:
        return "Módulo 5 - Resenha de Livros"
    if "introdut" in low_tit or low_tit.startswith("0-") or low_tit.startswith("0 "):
        return "Módulo 0 - Introdução"
    if any(k in low_tit for k in ["carisma", "presença", "linguagem", "conversa", "ler a mente", "timidez", "comunique"]):
        return "Módulo 2 - Carisma, Comunicação e Presença"
    if any(k in low_tit for k in ["círculo social", "relacionamento", "término", "homem da relação", "liderança"]):
        return "Módulo 3 - Relacionamentos, Liderança e Círculo Social"
    if any(k in low_tit for k in ["shape", "energia masculina", "dinheiro na internet", "atletas"]):
        return "Módulo 4 - Corpo, Energia e Renda Digital"
    return "Módulo 1 - Mentalidade, Estoicismo e Disciplina"


def limpar_titulo_e_tag(caption: str, file_name: str, contador: int):
    tag = f"#F{contador:02d}"
    titulo = ""

    if caption:
        tag_match = re.search(r'(#[A-Za-z]*\d+)', caption)
        if tag_match:
            tag = tag_match.group(1)

        linhas = [l.strip() for l in caption.split('\n') if l.strip()]
        if linhas:
            raw = linhas[0]
            raw = re.sub(r'#[A-Za-z]*\d+\s*', '', raw)
            raw = re.sub(r'\s*[-–]\s*[Bb]y\s*@\S+.*$', '', raw)
            raw = re.sub(r'[⚠️‼️❤️🔥💡🎯📌\u200d]+', '', raw)
            titulo = raw.strip(' -–—:')

    if not titulo and file_name:
        titulo = re.sub(r'\.[^.]+$', '', file_name)
        titulo = re.sub(r'^split_', '', titulo)
        titulo = re.sub(r'[_-]+', ' ', titulo).strip()

    return tag, titulo or f"Aula {contador}"


async def main():
    print("=" * 75)
    print("🔍 SCANNER — A ORDEM (FELIPE ALVES - 2024)")
    print("=" * 75)

    client = TelegramClient(SESSION_PATH, API_ID, API_HASH)
    await client.connect()
    if not await client.is_user_authorized():
        print("❌ Sessão do Telegram não autorizada!")
        return

    canal = await client.get_entity(CHANNEL_ID)
    print(f"✅ Canal conectado: {canal.title} (ID: {canal.id})")

    raw_items = []
    docs = []

    async for msg in client.iter_messages(canal, limit=None, reverse=True):
        if msg.video or (msg.document and ("video" in (msg.document.mime_type or "") or "audio" in (msg.document.mime_type or ""))):
            size_bytes = 0
            duration = 0
            file_name = ""
            if msg.video:
                size_bytes = msg.video.size or 0
                for attr in msg.video.attributes:
                    if hasattr(attr, "duration"):
                        duration = attr.duration
                    if hasattr(attr, "file_name") and attr.file_name:
                        file_name = attr.file_name
            elif msg.document:
                size_bytes = msg.document.size or 0
                for attr in msg.document.attributes:
                    if hasattr(attr, "duration"):
                        duration = attr.duration
                    if hasattr(attr, "file_name") and attr.file_name:
                        file_name = attr.file_name

            if size_bytes > 500000:
                raw_items.append({
                    "msg_id": msg.id,
                    "caption": msg.text or "",
                    "file_name": file_name,
                    "size_bytes": size_bytes,
                    "duration": duration,
                })
        elif msg.document:
            fname = ""
            for attr in msg.document.attributes:
                if hasattr(attr, "file_name") and attr.file_name:
                    fname = attr.file_name
            docs.append({
                "msg_id": msg.id,
                "file_name": fname,
                "size_mb": round((msg.document.size or 0) / (1024 * 1024), 2),
                "caption": msg.text or "",
            })

    await client.disconnect()

    # Contar quantas partes existem para cada título base (split videos)
    titulos_base = []
    contagem_base = defaultdict(int)
    for idx, item in enumerate(raw_items, 1):
        tag, base_tit = limpar_titulo_e_tag(item["caption"], item["file_name"], idx)
        titulos_base.append((tag, base_tit))
        contagem_base[base_tit] += 1

    indice_parte = defaultdict(int)
    aulas = []
    total_bytes = 0
    total_duration = 0
    modulos_vistos = []

    for idx, item in enumerate(raw_items, 1):
        tag, base_tit = titulos_base[idx - 1]
        total_partes = contagem_base[base_tit]
        if total_partes > 1:
            indice_parte[base_tit] += 1
            titulo_final = f"{base_tit} (Parte {indice_parte[base_tit]}/{total_partes})"
        else:
            titulo_final = base_tit

        modulo = classificar_modulo(item["caption"], base_tit)
        if modulo not in modulos_vistos:
            modulos_vistos.append(modulo)

        size_bytes = item["size_bytes"]
        duration = item["duration"]
        size_mb = round(size_bytes / (1024 * 1024), 2)
        dur_min = round(duration / 60, 2) if duration else 0

        aulas.append({
            "msg_id": item["msg_id"],
            "tag": tag,
            "titulo": titulo_final,
            "titulo_base": base_tit,
            "modulo": modulo,
            "caption": item["caption"],
            "file_name": item["file_name"],
            "size_bytes": size_bytes,
            "size_mb": size_mb,
            "duration_seconds": duration,
            "duration_min": dur_min,
            "is_video": True,
        })

        total_bytes += size_bytes
        total_duration += duration
        print(f"   [{idx:2d}] {tag} {titulo_final} | {modulo} | {size_mb} MB | {dur_min} min")

    total_gb = round(total_bytes / (1024 ** 3), 2)
    total_horas = round(total_duration / 3600, 2)

    resultado = {
        "curso": "A Ordem (2024)",
        "especialista": "Felipe Alves",
        "slug": CURSO_SLUG,
        "canal_id": CHANNEL_ID,
        "total_aulas": len(aulas),
        "total_gb": total_gb,
        "total_horas": total_horas,
        "total_modulos": len(modulos_vistos),
        "modulos": sorted(modulos_vistos),
        "documentos": docs,
        "aulas": aulas,
    }

    for out_path in (OUTPUT_ROOT, OUTPUT_CURSO):
        with open(out_path, "w", encoding="utf-8") as f:
            json.dump(resultado, f, ensure_ascii=False, indent=2)

    print(f"\n{'=' * 75}")
    print("📊 RESULTADO DA VARREDURA:")
    print(f"   Curso: A Ordem (2024) – Felipe Alves")
    print(f"   Total de Vídeos: {len(aulas)} | Documentos: {len(docs)}")
    print(f"   Total de Módulos: {len(modulos_vistos)}")
    print(f"   Volume Total: {total_gb} GB | Duração Total: {total_horas} h")
    print(f"   Salvo em: {OUTPUT_ROOT} e {OUTPUT_CURSO}")
    print(f"{'=' * 75}")


if __name__ == "__main__":
    asyncio.run(main())
