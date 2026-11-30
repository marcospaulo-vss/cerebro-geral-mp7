#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Registra Moises_Leal em todos os roteadores do repositório:
1. cerebros_referencias/CONTEXT.md
2. cerebros_referencias/mapa-por-area.md
3. cerebros_referencias/MAPA_MENTAL_GERAL.md
4. .claude/skills/conselho-de-especialistas/SKILL.md
5. cursos/INDEX.md
"""

import re
from pathlib import Path

BASE = Path(__file__).resolve().parent

# 1. cerebros_referencias/CONTEXT.md
context_file = BASE / "cerebros_referencias" / "CONTEXT.md"
txt = context_file.read_text(encoding="utf-8")
linha_context = "| Moisés Leal (Moises_Leal) | TikTok Shop, social commerce, mineração de produto, vídeo que vende, live shop | [[cerebros_referencias/Moises_Leal/MAPA_MENTAL#Decisões\\|abrir]] | [[cerebros_referencias/Moises_Leal/PERFIL_E_FRAMEWORKS\\|abrir]] | [[cerebros_referencias/Moises_Leal/frameworks/06-politicas-seguranca-e-limites\\|limites]] |\n"
if "Moises_Leal" not in txt:
    txt = txt.replace(
        "| Raian Santos | Só tom provocativo",
        linha_context + "| Raian Santos | Só tom provocativo"
    )
    context_file.write_text(txt, encoding="utf-8")
    print("✅ Registrado em cerebros_referencias/CONTEXT.md")

# 2. .claude/skills/conselho-de-especialistas/SKILL.md
skill_file = BASE / ".claude" / "skills" / "conselho-de-especialistas" / "SKILL.md"
txt_skill = skill_file.read_text(encoding="utf-8")
linha_skill = "| TikTok Shop, social commerce, mineração de produto | `cerebros_referencias/Moises_Leal/MAPA_MENTAL.md` |\n"
if "Moises_Leal" not in txt_skill:
    txt_skill = txt_skill.replace(
        "| Planilha, fórmula, dashboard |",
        linha_skill + "| Planilha, fórmula, dashboard |"
    )
    skill_file.write_text(txt_skill, encoding="utf-8")
    print("✅ Registrado em conselho-de-especialistas/SKILL.md")

# 3. cerebros_referencias/mapa-por-area.md
mapa_area_file = BASE / "cerebros_referencias" / "mapa-por-area.md"
txt_mapa = mapa_area_file.read_text(encoding="utf-8")
if "Moises_Leal" not in txt_mapa:
    bloco_resumo = "- Moisés Leal: [[cerebros_referencias/Moises_Leal/MAPA_MENTAL]]\n"
    txt_mapa = txt_mapa.replace(
        "- Matheus do Excel: [[cerebros_referencias/Matheus_do_Excel/MAPA_MENTAL]]",
        bloco_resumo + "- Matheus do Excel: [[cerebros_referencias/Matheus_do_Excel/MAPA_MENTAL]]"
    )
    tabela_linha = "| Moisés Leal (Moises_Leal) | TikTok Shop, social commerce, mineração de produtos validados, roteiros de alta retenção, vídeos sem aparecer (faceless), live shop e escala de comissões | [P] | 67 aulas (6,1 h), 6 frameworks, 13 módulos | [[cerebros_referencias/Moises_Leal/PERFIL_E_FRAMEWORKS\\|Moisés: perfil]] | Compliance com diretrizes da comunidade do TikTok Shop; biblioteca comercial de músicas |\n"
    txt_mapa = txt_mapa.replace(
        "| Matheus do Excel | Excel e Google Sheets:",
        tabela_linha + "| Matheus do Excel | Excel e Google Sheets:"
    )
    mapa_area_file.write_text(txt_mapa, encoding="utf-8")
    print("✅ Registrado em cerebros_referencias/mapa-por-area.md")

# 4. cerebros_referencias/MAPA_MENTAL_GERAL.md
geral_file = BASE / "cerebros_referencias" / "MAPA_MENTAL_GERAL.md"
txt_geral = geral_file.read_text(encoding="utf-8")
linha_geral = "| TikTok Shop e Social Commerce | Moisés Leal (Moises_Leal) | [[cerebros_referencias/Moises_Leal/MAPA_MENTAL\\|mapa]] | [[cerebros_referencias/Moises_Leal/PERFIL_E_FRAMEWORKS\\|perfil]] | — |\n"
if "Moises_Leal" not in txt_geral:
    txt_geral = txt_geral.replace(
        "| Automação em Excel e Dashboards |",
        linha_geral + "| Automação em Excel e Dashboards |"
    )
    geral_file.write_text(txt_geral, encoding="utf-8")
    print("✅ Registrado em cerebros_referencias/MAPA_MENTAL_GERAL.md")

# 5. cursos/INDEX.md
cursos_index = BASE / "cursos" / "INDEX.md"
txt_cursos = cursos_index.read_text(encoding="utf-8")
linha_curso = "| Ciência do TikTok Shop (Moisés Leal) | concluído (67 aulas transcritas, 6.08 h); cérebro em cerebros_referencias/Moises_Leal | 2026-11-30 | [[cursos/ciencia-tiktok-shop-moises-leal/CURSO]] |\n"
if "ciencia-tiktok-shop-moises-leal" not in txt_cursos:
    txt_cursos = txt_cursos.replace(
        "| Inteligência Emocional, Daniel Goleman",
        linha_curso + "| Inteligência Emocional, Daniel Goleman"
    )
    cursos_index.write_text(txt_cursos, encoding="utf-8")
    print("✅ Registrado em cursos/INDEX.md")
