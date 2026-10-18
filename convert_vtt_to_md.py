#!/usr/bin/env python3
"""Converte VTT para texto limpo em MD, removendo duplicatas e tags HTML."""
import re, sys, io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
from pathlib import Path

TEMP = Path(r"C:\Users\marco\OneDrive\Desktop\Ia\cerebro-geral-mp7\Maestro\temp_youtube")
OUT  = Path(r"C:\Users\marco\OneDrive\Desktop\Ia\cerebro-geral-mp7\Maestro\transcricoes_youtube")
OUT.mkdir(exist_ok=True)

for vid in ['9VEJ_UqOH1Q', 'r6X301OYHUo']:
    vtt = TEMP / f"{vid}.pt.vtt"
    if not vtt.exists():
        print(f"[ERRO] Não encontrei {vtt}")
        continue

    raw = vtt.read_text(encoding='utf-8')
    # Pega só as linhas de texto (ignora cabeçalho, timestamps, linhas vazias)
    clean_lines = []
    seen = set()
    for line in raw.splitlines():
        line = line.strip()
        if not line:
            continue
        if line.startswith('WEBVTT') or line.startswith('Kind') or line.startswith('Language'):
            continue
        if '-->' in line:
            continue
        if 'align:' in line:
            continue
        # Remove tags VTT como <c>, </c>, <00:00:02.320>
        clean = re.sub(r'<[^>]+>', '', line).strip()
        if not clean:
            continue
        # Remove &nbsp; entities
        clean = clean.replace('&nbsp;', ' ').replace('[ __ ]', '[__]')
        # Evita linhas duplicadas consecutivas
        if clean not in seen:
            clean_lines.append(clean)
            seen.add(clean)

    # Junta tudo num texto corrido por parágrafos
    full_text = ' '.join(clean_lines)
    # Quebra em frases razoáveis (a cada ~150 palavras)
    words = full_text.split()
    paragraphs = []
    chunk = []
    for w in words:
        chunk.append(w)
        if len(chunk) >= 80:
            paragraphs.append(' '.join(chunk))
            chunk = []
    if chunk:
        paragraphs.append(' '.join(chunk))

    md_content = f"# Transcrição – {vid}\n\n"
    md_content += '\n\n'.join(paragraphs) + '\n'

    md_path = OUT / f"{vid}.pt.md"
    md_path.write_text(md_content, encoding='utf-8')
    print(f"✅ Criado: {md_path} ({len(words)} palavras)")
