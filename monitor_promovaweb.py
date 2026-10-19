import os
import sys
import json
import time
from datetime import datetime, timedelta

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
PROGRESS_PATH = os.path.join(BASE_DIR, "cursos", "formacao-promova-web", "progresso.json")
SCAN_PATH = os.path.join(BASE_DIR, "varredura_promovaweb.json")
START_TIME_GLOBAL = datetime.strptime("2026-10-19 12:45:05", "%Y-%m-%d %H:%M:%S")

def bar_str(pct, length=24, char="█", empty="░"):
    filled = int(round((pct / 100.0) * length))
    return char * filled + empty * (length - filled)

def render_terminal():
    os.system("clear")
    print("=" * 78)
    print("   📊 DASHBOARD GRÁFICO & CRONOMETRIA — FORMAÇÃO PROMOVA WEB")
    print("=" * 78)
    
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
    total = len(aulas) or 462
    pct = (len(concluidos) / total) * 100 if total > 0 else 0
    
    now = datetime.now()
    decorrido_seg = max(0, int((now - START_TIME_GLOBAL).total_seconds()))
    decorrido_str = f"{decorrido_seg // 3600}h {(decorrido_seg % 3600) // 60}m {decorrido_seg % 60}s" if decorrido_seg >= 3600 else f"{decorrido_seg // 60}m {decorrido_seg % 60}s"

    media_sec = (decorrido_seg / len(concluidos)) if concluidos else 240
    restantes = max(0, total - len(concluidos))
    restante_seg = int(restantes * media_sec)
    previsao_dt = now + timedelta(seconds=restante_seg)
    previsao_str = previsao_dt.strftime("%d/%m %H:%M")
    restante_str = f"{restante_seg // 3600}h {(restante_seg % 3600) // 60}m" if restante_seg >= 3600 else f"{restante_seg // 60}m"

    print(f"\n[CRONOMETRIA OFICIAL DO PROCESSO]")
    print(f"  🚀 Início Geral      : 19/10/2026 às 12:45:05")
    print(f"  ⏳ Tempo Decorrido   : {decorrido_str}")
    print(f"  🎯 Progresso Global  : [{bar_str(pct, 26)}] {pct:5.2f}% ({len(concluidos)}/{total} aulas)")
    print(f"  🏁 Previsão Término  : ~{previsao_str} (Restam ~{restante_str} | Média: {media_sec/60:.1f} min/aula)")
    print(f"  🌐 Painel Web Visual : http://localhost:8879\n")

    em_andamento = prog.get("em_andamento")
    if em_andamento:
        tag = em_andamento.get("tag", "---")
        tit = em_andamento.get("titulo", "---")
        mod = em_andamento.get("modulo", "---")
        sub = em_andamento.get("submodulo", "---")
        etapa = em_andamento.get("etapa", "---")
        mb = em_andamento.get("size_mb", 0)
        print(f"[ATIVIDADE ATUAL EM TEMPO REAL]")
        print(f"  ▶️ Aula Ativa        : {tag} - {tit}")
        print(f"  📁 Módulo / Submódulo: {mod} > {sub}")
        print(f"  📦 Tamanho do Vídeo  : {mb} MB")
        print(f"  ⚙️ Etapa em Execução : 🔄 {etapa}\n")
    else:
        print("[ATIVIDADE]: Pipeline ativo em espera.\n")

    # Módulos
    modules = {}
    for a in aulas:
        m_nome = a.get("modulo", "Geral")
        if m_nome not in modules:
            modules[m_nome] = {"total": 0, "done": 0}
        modules[m_nome]["total"] += 1
        if a.get("msg_id") in concluidos:
            modules[m_nome]["done"] += 1

    print(f"[PROGRESSO GRÁFICO POR MÓDULO]")
    for mod_name, m_info in modules.items():
        m_pct = (m_info["done"] / m_info["total"]) * 100 if m_info["total"] > 0 else 0
        tag_status = "✅" if m_pct == 100 else ("🔄" if m_pct > 0 else "⏳")
        print(f"  {tag_status} {mod_name[:36]:<36} [{bar_str(m_pct, 14)}] {m_pct:3.0f}% ({m_info['done']}/{m_info['total']})")

    print("\n" + "=" * 78)
    print("Atualizando a cada 2s. Pressione Ctrl+C para sair (o processo continua rodando).")

def main():
    try:
        while True:
            render_terminal()
            time.sleep(2)
    except KeyboardInterrupt:
        print("\nMonitor encerrado pelo usuário.")

if __name__ == "__main__":
    main()
