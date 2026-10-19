import os
import sys
import json
import time

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
PROGRESS_PATH = os.path.join(BASE_DIR, "cursos", "claude-code-architect-bracaioli", "progresso.json")
SCAN_PATH = os.path.join(BASE_DIR, "varredura_bracaioli.json")

def render_terminal():
    os.system("clear")
    print("=" * 70)
    print("   📺 PAINEL DO PROCESSO — CLAUDE CODE ARCHITECT (BRUNO BRACAIOLI)")
    print("=" * 70)
    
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

    concluidos = prog.get("concluidos", [])
    total = len(scan.get("aulas", [])) or 50
    pct = (len(concluidos) / total) * 100 if total > 0 else 0
    
    bar_len = 35
    filled = int(round((pct / 100.0) * bar_len))
    bar = "█" * filled + "░" * (bar_len - filled)
    
    print(f"\n[PROGRESSO GERAL]")
    print(f"Barra      : [{bar}] {pct:.1f}%")
    print(f"Concluídas : {len(concluidos)} de {total} aulas")
    print(f"Tamanho    : 41.54 GB | Carga Horária: 47h 41min")
    print(f"Tokens IA  : 0 tokens (Whisper Local Apple Silicon)")
    print(f"Painel Web : http://localhost:8877\n")
    
    em_andamento = prog.get("em_andamento")
    if em_andamento:
        print(f"[ATIVIDADE ATUAL EM TEMPO REAL]")
        print(f"  🔹 Aula   : {em_andamento.get('titulo')}")
        print(f"  🔹 Etapa  : {em_andamento.get('etapa')}")
        print(f"  🔹 Info   : {em_andamento.get('size_mb')} MB | {em_andamento.get('duration_min')} min")
    else:
        print("[ATIVIDADE]: Pipeline ativo em espera.")
        
    print("\n" + "=" * 70)
    print("Pressione Ctrl+C para sair deste monitor (o processo continua em background).")

def main():
    try:
        while True:
            render_terminal()
            time.sleep(2)
    except KeyboardInterrupt:
        print("\nMonitor encerrado.")

if __name__ == "__main__":
    main()
