#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Script de Retomada Automática Programada para as 19:00
Executa o worker processar_promovaweb_turbo.py exatamente às 19:00:00.
"""

import time
import os
import subprocess
from datetime import datetime

TARGET_HOUR = 19
TARGET_MINUTE = 0
BASE_DIR = "/Users/admcsm/orca/cerebro-geral-mp7"
PYTHON_BIN = "/Users/admcsm/mp7-engine/.venv/bin/python"
WORKER_SCRIPT = os.path.join(BASE_DIR, "processar_promovaweb_turbo.py")
LOG_FILE = os.path.join(BASE_DIR, "promovaweb.log")

def main():
    now = datetime.now()
    target = now.replace(hour=TARGET_HOUR, minute=TARGET_MINUTE, second=0, microsecond=0)
    
    diff_sec = (target - now).total_seconds()
    if diff_sec > 0:
        print(f"[{datetime.now().strftime('%H:%M:%S')}] Aguardando {int(diff_sec)}s até 19:00:00 para retomar...", flush=True)
        time.sleep(diff_sec)
    
    print(f"[{datetime.now().strftime('%H:%M:%S')}] Chegou 19:00! Retomando motor de transcrição...", flush=True)
    
    # Executa o worker em background
    with open(LOG_FILE, "a", encoding="utf-8") as f_log:
        f_log.write(f"\n[{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}] ⏰ RETOMADA AUTOMÁTICA DAS 19:00 ATIVADA\n")
    
    cmd = f"nohup {PYTHON_BIN} {WORKER_SCRIPT} >> {LOG_FILE} 2>&1 &"
    subprocess.Popen(cmd, shell=True, cwd=BASE_DIR)
    print(f"[{datetime.now().strftime('%H:%M:%S')}] Worker iniciado com sucesso via nohup!")

if __name__ == "__main__":
    main()
