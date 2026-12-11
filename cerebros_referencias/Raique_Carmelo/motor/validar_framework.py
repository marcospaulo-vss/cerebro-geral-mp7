#!/usr/bin/env python3
"""Confere um framework: códigos de citação, frases entre aspas, seções e tamanho.

Uso: validar_framework.py <arquivo.md> [...]
"""
import pathlib
import re
import sys

import construir

SECOES = [
    "A ideia central", "Como ele constrói o raciocínio", "Os textos em que ele se apoia",
    "Detalhes que ele tira da Bíblia", "Como isso muda de 2024 a 2026", "Tensões",
    "Frases para guardar", "Histórias e comparações", "Para quem está passando por",
    "Por onde ouvir", "Antes de citar",
]
pregs = construir.carregar()
total_erros = 0
for nome in sys.argv[1:]:
    arq = pathlib.Path(nome)
    erros = []
    texto = construir.render_framework(arq, pregs, "2000-01-01", erros)
    bruto = arq.read_text(encoding="utf-8")
    faltam = [s for s in SECOES if f"## {s}" not in bruto]
    if faltam:
        erros.append(f"{arq.name}: faltam seções: {faltam}")
    if "**Em uma frase:**" not in bruto:
        erros.append(f"{arq.name}: falta 'Em uma frase'")
    palavras = len(re.sub(r"\{\{[^}]*\}\}", "", bruto).split())
    n = len(construir.CITA.findall(bruto))
    if not 800 <= palavras <= 2300:
        erros.append(f"{arq.name}: {palavras} palavras")
    if n < 25:
        erros.append(f"{arq.name}: só {n} citações")
    for e in erros:
        print("ERRO", e)
    print(f"{arq.name}: {palavras} palavras, {n} citações, {len(erros)} erros")
    total_erros += len(erros)
sys.exit(1 if total_erros else 0)
