import os
import sys
import json
import time
from datetime import datetime, timedelta

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
PROGRESS_PATH = os.path.join(BASE_DIR, "cursos", "claude-code-architect-bracaioli", "progresso.json")
SCAN_PATH = os.path.join(BASE_DIR, "varredura_bracaioli.json")
START_TIME_GLOBAL = datetime.strptime("2026-10-19 11:17:31", "%Y-%m-%d %H:%M:%S")

def bar_str(pct, length=24, char="█", empty="░"):
    filled = int(round((pct / 100.0) * length))
    return char * filled + empty * (length - filled)

def render_terminal():
    os.system("clear")
    print("=" * 76)
    print("   📊 DASHBOARD GRÁFICO & CRONOMETRIA — CLAUDE CODE ARCHITECT")
    print("=" * 76)
    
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
    
    now = datetime.now()
    decorrido_seg = max(0, int((now - START_TIME_GLOBAL).total_seconds()))
    decorrido_str = f"{decorrido_seg // 3600}h {(decorrido_seg % 3600) // 60}m {decorrido_seg % 60}s" if decorrido_seg >= 3600 else f"{decorrido_seg // 60}m {decorrido_seg % 60}s"

    media_sec = (decorrido_seg / len(concluidos)) if concluidos else 210
    restantes = max(0, total - len(concluidos))
    restante_seg = int(restantes * media_sec)
    previsao_dt = now + timedelta(seconds=restante_seg)
    previsao_str = previsao_dt.strftime("%H:%M")
    restante_str = f"{restante_seg // 3600}h {(restante_seg % 3600) // 60}m" if restante_seg >= 3600 else f"{restante_seg // 60}m"

    print(f"\n[CRONOMETRIA OFICIAL DO PROCESSO]")
    print(f"  🚀 Início Geral      : 19/10/2026 às 11:17:31")
    print(f"  ⏳ Tempo Decorrido   : {decorrido_str}")
    print(f"  🎯 Progresso Global  : [{bar_str(pct, 26)}] {pct:5.1f}% ({len(concluidos)}/{total} aulas)")
    print(f"  🏁 Previsão Término  : ~{previsao_str} (Restam ~{restante_str} | Média: {media_sec/60:.1f} min/aula)")
    print(f"  🌐 Painel Web Visual : http://localhost:8877\n")

    em_andamento = prog.get("em_andamento")
    if em_andamento:
        print(f"[ATIVIDADE ATUAL EM TEMPO REAL]")
        print(f"  ▶️ [{em_andamento.get('tag')}] {em_andamento.get('titulo')}")
        print(f"  🔹 Módulo: {em_andamento.get('modulo')}")
        print(f"  🔹 Etapa : {em_andamento.get('etapa')} ({em_andamento.get('size_mb')} MB | {em_andamento.get('duration_min')} min)")
    else:
        print("[ATIVIDADE]: Pipeline ativo em espera.")

    # Módulos
    modules = {}
    for a in aulas:
        mid = a.get("msg_id")
        lines = (a.get("caption") or "").split("\n")
        mod = lines[1].strip() if len(lines) > 1 and lines[1].strip() else "Outros"
        if mod not in modules:
            modules[mod] = {"total": 0, "done": 0}
        modules[mod]["total"] += 1
        if mid in concluidos:
            modules[mod]["done"] += 1

    print(f"\n[PROGRESSO GRÁFICO POR MÓDULO]")
    for mod_name, m_info in modules.items():
        m_pct = (m_info["done"] / m_info["total"]) * 100 if m_info["total"] > 0 else 0
        tag_status = "✅" if m_pct == 100 else ("🔄" if m_pct > 0 else "⏳")
        print(f"  {tag_status} {mod_name[:38]:<38} [{bar_str(m_pct, 14)}] {m_pct:3.0f}% ({m_info['done']}/{m_info['total']})")

    print("\n" + "=" * 76)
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
