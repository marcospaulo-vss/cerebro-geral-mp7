#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Monitor em Tempo Real — Formação Promova Web
Executa o motor de dashboard universal com atualização de 2s e checkpoints de 12s.
"""

import sys
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
SKILL_DIR = BASE_DIR / ".claude" / "skills" / "transcritor-e-monitor-de-cursos"

if str(SKILL_DIR) not in sys.path:
    sys.path.insert(0, str(SKILL_DIR))

try:
    from terminal_dashboard import main
    if __name__ == "__main__":
        # Passa argumentos do curso Promova Web
        sys.argv = [sys.argv[0], "--curso", "formacao-promova-web", "--base-dir", str(BASE_DIR), "--interval", "2.0", "--log-interval", "12.0"]
        main()
except ImportError:
    # Fallback se import falhar
    import terminal_dashboard
    terminal_dashboard.main()
