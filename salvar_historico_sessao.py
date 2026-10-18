#!/usr/bin/env python3
"""
Extrai e formata todo o histórico da conversa da sessão atual para Markdown e preserva o raw JSONL.
"""

import json
import sys
import io
from pathlib import Path

if sys.platform.startswith('win'):
    try:
        sys.stdout.reconfigure(encoding='utf-8')
    except Exception:
        pass

TRANSCRIPT_PATH = Path(r"C:\Users\marco\.gemini\antigravity-cli\brain\0531bc27-2c19-4300-b36f-1b4a82f27c94\.system_generated\logs\transcript_full.jsonl")
OUT_DIR = Path(r"C:\Users\marco\OneDrive\Desktop\Ia\cerebro-geral-mp7\Maestro\historico_sessoes")
OUT_DIR.mkdir(parents=True, exist_ok=True)

md_lines = [
    "# 📜 Registro Histórico Completo da Sessão — Validação Ouro MP7",
    "",
    "- **Data da Sessão:** 18 de Outubro de 2026",
    "- **ID da Conversa:** `0531bc27-2c19-4300-b36f-1b4a82f27c94`",
    "- **Marco Histórico:** Validação do Motor Universal de Transcrição YouTube/Telegram em velocidade instantânea (0 tokens de IA), resolução de rate limits e pipeline autônomo.",
    "",
    "---",
    ""
]

if not TRANSCRIPT_PATH.exists():
    print(f"Erro: {TRANSCRIPT_PATH} não encontrado.")
    sys.exit(1)

total_msgs = 0
with open(TRANSCRIPT_PATH, 'r', encoding='utf-8') as f:
    for line in f:
        line = line.strip()
        if not line:
            continue
        try:
            entry = json.loads(line)
        except Exception:
            continue

        step_type = entry.get("type")
        source = entry.get("source")
        content = entry.get("content", "")
        created_at = entry.get("created_at", "")

        # Pula mensagens de cron repetitivas para não poluir o histórico legível
        if "Verificar o progresso do pipeline de transcrições do Telegram" in str(content):
            continue

        if step_type == "USER_INPUT" or source == "USER_EXPLICIT":
            if not content:
                continue
            total_msgs += 1
            md_lines.append(f"### 👤 Marcos Paulo ({created_at})")
            md_lines.append("")
            md_lines.append(content.strip())
            md_lines.append("")
            md_lines.append("---")
            md_lines.append("")
        elif step_type == "PLANNER_RESPONSE" or source == "MODEL":
            if not content:
                continue
            total_msgs += 1
            md_lines.append(f"### 🤖 Claude / Antigravity ({created_at})")
            md_lines.append("")
            md_lines.append(content.strip())
            md_lines.append("")
            md_lines.append("---")
            md_lines.append("")

out_md = OUT_DIR / "HISTORICO_CONVERSA_OURO_MP7.md"
out_md.write_text("\n".join(md_lines), encoding='utf-8')
print(f"✅ Histórico em Markdown formatado gerado com {total_msgs} mensagens em:\n   {out_md}")

# Também copia o JSONL bruto completo
raw_out = OUT_DIR / "transcript_sessao_mp7_raw.jsonl"
import shutil
shutil.copy2(TRANSCRIPT_PATH, raw_out)
print(f"✅ Cópia fiel completa do log bruto JSONL salva em:\n   {raw_out} ({raw_out.stat().st_size} bytes)")
