import os
import sys
import json
import time

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
PROGRESS_PATH = os.path.join(BASE_DIR, "cursos", "claude-code-architect-bracaioli", "progresso.json")
SCAN_PATH = os.path.join(BASE_DIR, "varredura_bracaioli.json")

def bar_str(pct, length=24, char="█", empty="░"):
    filled = int(round((pct / 100.0) * length))
    return char * filled + empty * (length - filled)

def render_terminal():
    os.system("clear")
    print("=" * 74)
    print("   📊 DASHBOARD GRÁFICO — CLAUDE CODE ARCHITECT (BRUNO BRACAIOLI)")
    print("=" * 74)
    
    prog = {"concluidos": [], "em_andamento": None}
    if os.path.exists(PROGRESS_PATH):
        try:
            with open(PROGRESS_PATH, "r", encoding="utf-8") as f:
                prog = json.load(f)
        except Exception:
            pass

    scan = {"aulas": []}
    if os.path.exists(SCAN_PATH):
        try:
            with open(SCAN_PATH, "r", encoding="utf-8") as f:
                scan = json.load(f)
        except Exception:
            pass

    aulas = scan.get("aulas", [])
    concluidos = prog.get("concluidos", [])
    total = len(aulas) or 50
    pct = (len(concluidos) / total) * 100 if total > 0 else 0
    
    # Calcular horas e dados
    sec_done = 0
    total_sec = 0
    bytes_done = 0
    total_bytes = 0
    modules = {}

    for a in aulas:
        mid = a.get("msg_id")
        dur = a.get("duration_seconds", 0)
        size = a.get("size_bytes", 0)
        total_sec += dur
        total_bytes += size

        lines = (a.get("caption") or "").split("\n")
        mod = lines[1].strip() if len(lines) > 1 and lines[1].strip() else "Outros"
        if mod not in modules:
            modules[mod] = {"total": 0, "done": 0}
        modules[mod]["total"] += 1

        if mid in concluidos:
            sec_done += dur
            bytes_done += size
            modules[mod]["done"] += 1

    pct_horas = (sec_done / total_sec) * 100 if total_sec > 0 else 0
    pct_dados = (bytes_done / total_bytes) * 100 if total_bytes > 0 else 0

    print(f"\n[INDICADORES GERAIS EM PORCENTAGEM]")
    print(f"  🎯 Progresso Global  : [{bar_str(pct, 30)}] {pct:5.1f}% ({len(concluidos)}/{total} aulas)")
    print(f"  ⏱️ Carga Horária     : [{bar_str(pct_horas, 30)}] {pct_horas:5.1f}% ({(sec_done/3600):.1f}h de 47.7h)")
    print(f"  📦 Volume Processado : [{bar_str(pct_dados, 30)}] {pct_dados:5.1f}% ({(bytes_done/(1024**3)):.2f} GB de 41.5 GB)")
    print(f"  🤖 Tokens Gastos     : 0 tokens (Whisper Local Apple Silicon Metal)")
    print(f"  🌐 Dashboard Web     : http://localhost:8877\n")

    em_andamento = prog.get("em_andamento")
    if em_andamento:
        print(f"[ATIVIDADE ATUAL EM TEMPO REAL]")
        print(f"  ▶️ [{em_andamento.get('tag')}] {em_andamento.get('titulo')}")
        print(f"  🔹 Módulo: {em_andamento.get('modulo')}")
        print(f"  🔹 Etapa : {em_andamento.get('etapa')} ({em_andamento.get('size_mb')} MB | {em_andamento.get('duration_min')} min)")
    else:
        print("[ATIVIDADE]: Pipeline ativo em espera.")

    print(f"\n[PROGRESSO GRÁFICO POR MÓDULO]")
    for mod_name, m_info in modules.items():
        m_pct = (m_info["done"] / m_info["total"]) * 100 if m_info["total"] > 0 else 0
        tag_status = "✅" if m_pct == 100 else ("🔄" if m_pct > 0 else "⏳")
        print(f"  {tag_status} {mod_name[:38]:<38} [{bar_str(m_pct, 14)}] {m_pct:3.0f}% ({m_info['done']}/{m_info['total']})")

    print("\n" + "=" * 74)
    print("Atualizando a cada 2s. Pressione Ctrl+C para sair (o processo continua rodando).")

def main():
    try:
        while True:
            render_terminal()
            time.sleep(2)
    except KeyboardInterrupt:
        print("\nMonitor encerrado.")

if __name__ == "__main__":
    main()
