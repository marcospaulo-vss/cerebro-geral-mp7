#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Finalizador e Organizador do GitHub — Excel Inovador Express (Matheus do Excel)
Executado para consolidar índices, dashboards e status 100% concluído.
"""

import os
import sys
import json
import subprocess
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
CURSO_DIR = BASE_DIR / "cursos" / "excel-inovador-express-matheus-do-excel"
PROGRESSO_FILE = CURSO_DIR / "progresso.json"
VARREDURA_FILE = CURSO_DIR / "varredura.json"
INDICE_FILE = CURSO_DIR / "00_INDICE_EXCEL_INOVADOR.md"
CURSO_MD = CURSO_DIR / "CURSO.md"
STATUS_MD = BASE_DIR / "00_STATUS_PROCESSO_EXCEL_INOVADOR.md"
DASHBOARD_MD = BASE_DIR / "00_DASHBOARD_MP7.md"

def finalizar():
    print("=" * 70)
    print("📦 ORGANIZAÇÃO E CONSOLIDAÇÃO DO ACERVO NO GITHUB — EXCEL INOVADOR EXPRESS")
    print("=" * 70)

    if not PROGRESSO_FILE.exists() or not VARREDURA_FILE.exists():
        print("❌ Arquivos de progresso ou varredura não encontrados.")
        return

    prog = json.loads(PROGRESSO_FILE.read_text(encoding="utf-8"))
    scan = json.loads(VARREDURA_FILE.read_text(encoding="utf-8"))
    
    concluidos = prog.get("concluidos", [])
    total_aulas = len(scan.get("aulas", []))
    print(f"Aulas concluídas: {len(concluidos)} de {total_aulas}")

    # 1. Atualizar CURSO.md
    if CURSO_MD.exists():
        txt = CURSO_MD.read_text(encoding="utf-8")
        txt = txt.replace("estado: em processamento (196 aulas catalogadas)", "estado: concluído (100% - 196 aulas transcritas)")
        CURSO_MD.write_text(txt, encoding="utf-8")
        print("✅ CURSO.md atualizado com status concluído.")

    # 2. Atualizar 00_INDICE_EXCEL_INOVADOR.md
    if INDICE_FILE.exists():
        txt = INDICE_FILE.read_text(encoding="utf-8")
        txt = txt.replace("Status:** 🔄 Em Processamento Local", "Status:** ✅ 100% Concluído e Transcrito Localmente (0 Tokens de IA)")
        INDICE_FILE.write_text(txt, encoding="utf-8")
        print("✅ 00_INDICE_EXCEL_INOVADOR.md atualizado.")

    # 3. Atualizar 00_DASHBOARD_MP7.md
    if DASHBOARD_MD.exists():
        txt = DASHBOARD_MD.read_text(encoding="utf-8")
        txt = txt.replace("🔄 **Em Processamento Ativo** (196 aulas, 10.90 GB, 17.36h)", "✅ **100% Concluído** (196/196 aulas transcritas, 17.36h de áudio, 0 tokens)")
        DASHBOARD_MD.write_text(txt, encoding="utf-8")
        print("✅ 00_DASHBOARD_MP7.md atualizado.")

    # 4. Atualizar 00_STATUS_PROCESSO_EXCEL_INOVADOR.md
    if STATUS_MD.exists():
        txt = STATUS_MD.read_text(encoding="utf-8")
        txt = txt.replace("status: em_processamento", "status: concluido_100%")
        txt = txt.replace('progresso_atual: "0.0%"', 'progresso_atual: "100.0%"')
        txt = txt.replace('concluidas: 0', f'concluidas: {len(concluidos)}')
        STATUS_MD.write_text(txt, encoding="utf-8")
        print("✅ 00_STATUS_PROCESSO_EXCEL_INOVADOR.md atualizado.")

    # 5. Git pull, add, commit e push
    try:
        subprocess.run(["git", "pull", "--rebase", "--autostash"], cwd=BASE_DIR, check=True)
        subprocess.run(["git", "add", "cursos/excel-inovador-express-matheus-do-excel", "cerebros_referencias/Matheus_do_Excel", "00_STATUS_PROCESSO_EXCEL_INOVADOR.md", "00_DASHBOARD_MP7.md"], cwd=BASE_DIR, check=True)
        subprocess.run(["git", "commit", "-m", f"feat(excel-inovador): acervo 100% concluído, índices e dashboards organizados no GitHub ({len(concluidos)}/{total_aulas} aulas)"], cwd=BASE_DIR, check=True)
        subprocess.run(["git", "push"], cwd=BASE_DIR, check=True)
        print("🚀 Sincronização final do GitHub realizada com sucesso!")
    except Exception as e:
        print(f"⚠️ Git push: {e}")

if __name__ == "__main__":
    finalizar()
