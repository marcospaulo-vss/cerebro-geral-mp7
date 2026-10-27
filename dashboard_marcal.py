#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Painel Web em Tempo Real — A Base de Tudo (Pablo Marçal)
Servidor HTTP leve (porta 8880) com atualização a cada 2s via polling JSON.
"""

import os
import sys
import json
import subprocess
import re
from datetime import datetime, timedelta
from http.server import HTTPServer, BaseHTTPRequestHandler
from socketserver import ThreadingMixIn

PORT = 8880
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
CURSO_DIR = os.path.join(BASE_DIR, "cursos", "a-base-de-tudo-pablo-marcal")
PROGRESS_PATH = os.path.join(CURSO_DIR, "progresso.json")
SCAN_PATH = os.path.join(CURSO_DIR, "varredura.json")
START_TIME_GLOBAL = datetime.strptime("2026-10-27 12:25:09", "%Y-%m-%d %H:%M:%S")

def get_commit_timings():
    """Lê do git log os horários exatos de conclusão de cada bloco"""
    timings = {}
    try:
        cmd = ["git", "log", "--format=%ad | %s", "--date=format:%Y-%m-%d %H:%M:%S"]
        out = subprocess.check_output(cmd, cwd=BASE_DIR, stderr=subprocess.DEVNULL).decode("utf-8")
        commits = []
        for line in out.splitlines():
            if "feat(a-base-de-tudo): transcreve" in line:
                parts = line.split(" | ")
                if len(parts) >= 2:
                    dt_str = parts[0]
                    msg = parts[1]
                    m_tag = re.search(r"#F\d+", msg)
                    m_num = re.search(r"\((\d+)/12\)", msg)
                    tag = m_tag.group(0) if m_tag else ""
                    num = int(m_num.group(1)) if m_num else 0
                    commits.append({"dt": dt_str, "tag": tag, "num": num, "msg": msg})

        commits.sort(key=lambda x: x["num"])
        prev_time = START_TIME_GLOBAL
        for c in commits:
            end_time = datetime.strptime(c["dt"], "%Y-%m-%d %H:%M:%S")
            start_time = prev_time
            dur_sec = max(1, int((end_time - start_time).total_seconds()))
            dur_str = f"{dur_sec // 60}m {dur_sec % 60}s"
            timings[c["tag"]] = {
                "num": c["num"],
                "tag": c["tag"],
                "inicio": start_time.strftime("%H:%M:%S"),
                "termino": end_time.strftime("%H:%M:%S"),
                "duracao_str": dur_str,
                "duracao_sec": dur_sec
            }
            prev_time = end_time
    except Exception:
        pass
    return timings

class ThreadingHTTPServer(ThreadingMixIn, HTTPServer):
    daemon_threads = True

class DashboardHandler(BaseHTTPRequestHandler):
    def log_message(self, format, *args):
        pass  # Silencia logs de requisição para manter o terminal limpo

    def do_GET(self):
        if self.path == "/api/status":
            self.send_response(200)
            self.send_header("Content-Type", "application/json; charset=utf-8")
            self.send_header("Access-Control-Allow-Origin", "*")
            self.end_headers()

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

            now = datetime.now()
            decorrido_seg = max(0, int((now - START_TIME_GLOBAL).total_seconds()))
            h = decorrido_seg // 3600
            m = (decorrido_seg % 3600) // 60
            s = decorrido_seg % 60
            decorrido_str = f"{h}h {m:02d}m {s:02d}s" if h > 0 else f"{m}m {s:02d}s"

            concluidos = prog.get("concluidos", [])
            num_concluidos = len(concluidos)
            aulas = scan.get("aulas", [])
            total_aulas = len(aulas) or 12
            progresso_pct = round((num_concluidos / total_aulas) * 100, 1) if total_aulas > 0 else 0

            # Cálculo de ETA
            timings = get_commit_timings()
            total_proc_sec = sum(t["duracao_sec"] for t in timings.values())
            media_sec = (total_proc_sec / len(timings)) if timings else (decorrido_seg / num_concluidos if num_concluidos > 0 else 1800)
            if media_sec > 7200:
                media_sec = 2400

            restantes = max(0, total_aulas - num_concluidos)
            restante_seg = int(restantes * media_sec)
            previsao_termino_dt = now + timedelta(seconds=restante_seg)
            previsao_termino_str = previsao_termino_dt.strftime("%d/%m/%Y às %H:%M")
            rh = restante_seg // 3600
            rm = (restante_seg % 3600) // 60
            restante_str = f"{rh}h {rm:02d}m" if rh > 0 else f"{rm}m"

            # Volumetria e Carga Horária
            gb_concluido = 0
            segundos_concluidos = 0
            for a in aulas:
                if a["msg_id"] in concluidos:
                    gb_concluido += a.get("size_bytes", 0) / (1024**3)
                    segundos_concluidos += a.get("duration_seconds", 0)

            total_gb = scan.get("total_tamanho_gb", 5.28)
            total_horas = scan.get("duracao_total_horas", 12.3)

            # Módulos
            modulos_dict = {}
            for a in aulas:
                mod = a.get("modulo", "Geral")
                if mod not in modulos_dict:
                    modulos_dict[mod] = {"total": 0, "concluidos": 0, "size_mb": 0, "dur_min": 0, "sub_aulas": 0}
                modulos_dict[mod]["total"] += 1
                modulos_dict[mod]["size_mb"] += a.get("size_mb", 0)
                modulos_dict[mod]["dur_min"] += a.get("duration_min", 0)
                modulos_dict[mod]["sub_aulas"] += a.get("num_sub_aulas", 0)
                if a["msg_id"] in concluidos:
                    modulos_dict[mod]["concluidos"] += 1

            modulos_list = []
            for k, v in modulos_dict.items():
                pct = round((v["concluidos"] / v["total"]) * 100, 1) if v["total"] > 0 else 0
                modulos_list.append({
                    "nome": k,
                    "total": v["total"],
                    "concluidos": v["concluidos"],
                    "pct": pct,
                    "size_mb": round(v["size_mb"], 1),
                    "dur_min": round(v["dur_min"], 1),
                    "sub_aulas": v["sub_aulas"]
                })

            # Lista de Aulas / Blocos com Status
            em_andamento = prog.get("em_andamento")
            aulas_status = []
            for a in aulas:
                mid = a["msg_id"]
                tag = a.get("tag", "")
                is_done = mid in concluidos
                is_curr = em_andamento and em_andamento.get("msg_id") == mid

                timing_info = timings.get(tag, {})
                status_str = "concluido" if is_done else ("em_andamento" if is_curr else "fila")

                aulas_status.append({
                    "msg_id": mid,
                    "tag": tag,
                    "titulo": a.get("titulo", ""),
                    "modulo": a.get("modulo", ""),
                    "size_mb": a.get("size_mb", 0),
                    "dur_min": a.get("duration_min", 0),
                    "num_sub_aulas": a.get("num_sub_aulas", 0),
                    "sub_aulas": a.get("sub_aulas", []),
                    "status": status_str,
                    "timing": timing_info
                })

            data = {
                "curso": "A Base de Tudo — Pablo Marçal",
                "especialista": "Pablo Marçal",
                "canal_id": 2091599825,
                "inicio_data": START_TIME_GLOBAL.strftime("%d/%m/%Y"),
                "inicio_hora": START_TIME_GLOBAL.strftime("%H:%M:%S"),
                "decorrido_str": decorrido_str,
                "previsao_termino": previsao_termino_str,
                "restante_str": restante_str,
                "ritmo_medio_min": round(media_sec / 60, 1),
                "num_concluidos": num_concluidos,
                "total_aulas": total_aulas,
                "progresso_pct": progresso_pct,
                "gb_concluido": round(gb_concluido, 2),
                "total_gb": total_gb,
                "horas_concluidas": round(segundos_concluidos / 3600, 2),
                "total_horas": total_horas,
                "em_andamento": em_andamento,
                "modulos": modulos_list,
                "aulas": aulas_status
            }
            self.wfile.write(json.dumps(data, ensure_ascii=False).encode("utf-8"))

        elif self.path == "/" or self.path == "/index.html":
            self.send_response(200)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.end_headers()
            self.wfile.write(HTML_PAGE.encode("utf-8"))
        else:
            self.send_response(404)
            self.end_headers()

HTML_PAGE = """<!DOCTYPE html>
<html lang="pt-BR">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>A Base de Tudo — Pablo Marçal | Dashboard em Tempo Real</title>
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link href="https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700;800&family=JetBrains+Mono:wght@500;700&display=swap" rel="stylesheet">
  <style>
    :root {
      --bg: #090d16;
      --card-bg: #111726;
      --card-hover: #172136;
      --border: #1e293b;
      --border-glow: rgba(56, 189, 248, 0.25);
      --text: #cbd5e1;
      --text-bright: #f8fafc;
      --text-muted: #64748b;
      --accent: #38bdf8;
      --accent-glow: rgba(56, 189, 248, 0.4);
      --success: #10b981;
      --warning: #f59e0b;
      --purple: #a855f7;
    }
    * { box-sizing: border-box; margin: 0; padding: 0; }
    body {
      background: var(--bg);
      color: var(--text);
      font-family: 'Plus Jakarta Sans', -apple-system, sans-serif;
      padding: 24px;
      min-height: 100vh;
      line-height: 1.5;
    }
    .container { max-width: 1400px; margin: 0 auto; }

    /* Header */
    header {
      display: flex;
      justify-content: space-between;
      align-items: center;
      margin-bottom: 24px;
      padding-bottom: 20px;
      border-bottom: 1px solid var(--border);
    }
    .title-group h1 {
      font-size: 26px;
      font-weight: 800;
      color: var(--text-bright);
      display: flex;
      align-items: center;
      gap: 12px;
      letter-spacing: -0.5px;
    }
    .subtitle {
      font-size: 14px;
      color: var(--text-muted);
      margin-top: 6px;
    }
    .subtitle strong { color: var(--accent); }
    .live-pill {
      background: rgba(16, 185, 129, 0.12);
      border: 1px solid rgba(16, 185, 129, 0.35);
      color: #34d399;
      padding: 8px 16px;
      border-radius: 999px;
      font-size: 13px;
      font-weight: 700;
      display: inline-flex;
      align-items: center;
      gap: 8px;
    }
    .pulse-dot {
      width: 10px;
      height: 10px;
      background: #10b981;
      border-radius: 50%;
      box-shadow: 0 0 0 0 rgba(16, 185, 129, 0.7);
      animation: pulse 1.6s infinite;
    }
    @keyframes pulse {
      0% { transform: scale(0.95); box-shadow: 0 0 0 0 rgba(16, 185, 129, 0.7); }
      70% { transform: scale(1.15); box-shadow: 0 0 0 10px rgba(16, 185, 129, 0); }
      100% { transform: scale(0.95); box-shadow: 0 0 0 0 rgba(16, 185, 129, 0); }
    }

    /* Timing Master Banner */
    .timing-banner {
      background: linear-gradient(135deg, #111a2e 0%, #172138 100%);
      border: 1px solid #233554;
      border-radius: 16px;
      padding: 22px 28px;
      margin-bottom: 24px;
      display: grid;
      grid-template-columns: repeat(4, 1fr);
      gap: 20px;
      box-shadow: 0 10px 30px rgba(0,0,0,0.4);
    }
    @media (max-width: 900px) { .timing-banner { grid-template-columns: 1fr 1fr; } }
    @media (max-width: 600px) { .timing-banner { grid-template-columns: 1fr; } }
    .time-item { display: flex; flex-direction: column; }
    .time-label {
      font-size: 12px;
      text-transform: uppercase;
      font-weight: 700;
      color: var(--text-muted);
      letter-spacing: 0.5px;
      display: flex;
      align-items: center;
      gap: 6px;
      margin-bottom: 6px;
    }
    .time-val {
      font-size: 26px;
      font-weight: 800;
      color: var(--text-bright);
      letter-spacing: -0.5px;
    }
    .time-sub { font-size: 12px; color: var(--text-muted); margin-top: 4px; }

    /* Showcase Grid */
    .showcase-grid {
      display: grid;
      grid-template-columns: 300px 1fr 1fr;
      gap: 20px;
      margin-bottom: 24px;
    }
    @media (max-width: 1050px) { .showcase-grid { grid-template-columns: 1fr; } }

    .gauge-card {
      background: var(--card-bg);
      border: 1px solid var(--border);
      border-radius: 16px;
      padding: 24px;
      display: flex;
      flex-direction: column;
      align-items: center;
      justify-content: center;
      box-shadow: 0 8px 24px rgba(0,0,0,0.3);
    }
    .gauge-wrapper { position: relative; width: 190px; height: 190px; }
    .gauge-svg { transform: rotate(-90deg); width: 190px; height: 190px; }
    .gauge-bg { fill: none; stroke: #1e293b; stroke-width: 16; }
    .gauge-fill {
      fill: none;
      stroke: url(#gaugeGradient);
      stroke-width: 16;
      stroke-linecap: round;
      stroke-dasharray: 534;
      stroke-dashoffset: 534;
      transition: stroke-dashoffset 0.8s ease;
    }
    .gauge-center {
      position: absolute;
      top: 50%;
      left: 50%;
      transform: translate(-50%, -50%);
      text-align: center;
    }
    .gauge-pct { font-size: 38px; font-weight: 800; color: var(--text-bright); line-height: 1; letter-spacing: -1px; }
    .gauge-sub { font-size: 12px; color: var(--text-muted); margin-top: 4px; text-transform: uppercase; font-weight: 700; }

    .stat-card {
      background: var(--card-bg);
      border: 1px solid var(--border);
      border-radius: 16px;
      padding: 24px;
      display: flex;
      flex-direction: column;
      justify-content: space-between;
      box-shadow: 0 8px 24px rgba(0,0,0,0.3);
    }
    .stat-head { display: flex; justify-content: space-between; align-items: center; margin-bottom: 12px; }
    .stat-title { font-size: 13px; font-weight: 700; text-transform: uppercase; color: var(--text-muted); letter-spacing: 0.5px; }
    .stat-val { font-size: 32px; font-weight: 800; color: var(--text-bright); margin-bottom: 14px; }
    .progress-bar-wrap { background: #1e293b; height: 10px; border-radius: 5px; overflow: hidden; margin-bottom: 10px; }
    .progress-bar-inner { height: 100%; border-radius: 5px; background: linear-gradient(90deg, #38bdf8, #10b981); transition: width 0.6s ease; }
    .stat-foot { font-size: 13px; color: var(--text-muted); display: flex; justify-content: space-between; }

    /* Active Task */
    .active-task-banner {
      background: linear-gradient(135deg, rgba(56, 189, 248, 0.08) 0%, rgba(16, 185, 129, 0.08) 100%);
      border: 1px solid var(--border-glow);
      border-radius: 16px;
      padding: 20px 24px;
      margin-bottom: 24px;
      display: flex;
      align-items: center;
      justify-content: space-between;
      gap: 20px;
    }
    .task-info { display: flex; flex-direction: column; gap: 4px; }
    .task-tag { font-size: 12px; font-weight: 700; text-transform: uppercase; color: var(--accent); letter-spacing: 1px; }
    .task-title { font-size: 18px; font-weight: 800; color: var(--text-bright); }
    .task-meta { font-size: 13px; color: var(--text-muted); }
    .task-badge {
      background: rgba(56, 189, 248, 0.15);
      border: 1px solid var(--accent);
      color: var(--accent);
      padding: 10px 20px;
      border-radius: 999px;
      font-size: 13px;
      font-weight: 700;
      text-transform: uppercase;
      letter-spacing: 0.5px;
      white-space: nowrap;
    }

    /* Modules Grid */
    .section-title {
      font-size: 18px;
      font-weight: 800;
      color: var(--text-bright);
      margin-bottom: 16px;
      display: flex;
      align-items: center;
      gap: 10px;
    }
    .modules-grid {
      display: grid;
      grid-template-columns: repeat(auto-fill, minmax(320px, 1fr));
      gap: 16px;
      margin-bottom: 28px;
    }
    .module-card {
      background: var(--card-bg);
      border: 1px solid var(--border);
      border-radius: 12px;
      padding: 18px;
      transition: all 0.2s ease;
    }
    .module-card:hover { border-color: #3b82f6; background: var(--card-hover); }
    .mod-top { display: flex; justify-content: space-between; align-items: center; margin-bottom: 10px; }
    .mod-name { font-size: 14px; font-weight: 700; color: var(--text-bright); }
    .mod-pct { font-size: 15px; font-weight: 800; color: var(--accent); }
    .mod-bar-outer { background: #1e293b; height: 8px; border-radius: 4px; overflow: hidden; margin-bottom: 8px; }
    .mod-bar-inner { height: 100%; border-radius: 4px; background: linear-gradient(90deg, #38bdf8, #10b981); transition: width 0.6s ease; }
    .mod-bottom { display: flex; justify-content: space-between; font-size: 12px; color: var(--text-muted); }

    /* Table */
    .table-card {
      background: var(--card-bg);
      border: 1px solid var(--border);
      border-radius: 16px;
      overflow: hidden;
      box-shadow: 0 8px 24px rgba(0,0,0,0.3);
    }
    .table-top {
      padding: 18px 24px;
      border-bottom: 1px solid var(--border);
      display: flex;
      justify-content: space-between;
      align-items: center;
    }
    table { width: 100%; border-collapse: collapse; text-align: left; font-size: 13px; }
    th {
      background: #0f1624;
      color: var(--text-muted);
      padding: 14px 16px;
      font-weight: 700;
      text-transform: uppercase;
      font-size: 11px;
      letter-spacing: 0.5px;
    }
    td { padding: 14px 16px; border-bottom: 1px solid var(--border); }
    tr:last-child td { border-bottom: none; }
    tr:hover { background: rgba(255, 255, 255, 0.02); }
    .tag-badge {
      font-family: 'JetBrains Mono', monospace;
      font-weight: 700;
      color: var(--accent);
      background: rgba(56, 189, 248, 0.1);
      padding: 3px 8px;
      border-radius: 6px;
    }
    .chip-done { background: rgba(16, 185, 129, 0.15); color: #34d399; border: 1px solid rgba(16, 185, 129, 0.3); padding: 4px 10px; border-radius: 20px; font-weight: 700; font-size: 11px; display: inline-flex; align-items: center; gap: 4px; }
    .chip-active { background: rgba(56, 189, 248, 0.15); color: #38bdf8; border: 1px solid rgba(56, 189, 248, 0.3); padding: 4px 10px; border-radius: 20px; font-weight: 700; font-size: 11px; display: inline-flex; align-items: center; gap: 4px; }
    .chip-queue { background: rgba(148, 163, 184, 0.1); color: #94a3b8; border: 1px solid rgba(148, 163, 184, 0.2); padding: 4px 10px; border-radius: 20px; font-weight: 600; font-size: 11px; display: inline-flex; align-items: center; gap: 4px; }
  </style>
</head>
<body>
  <div class="container">
    <header>
      <div class="title-group">
        <h1>🎙️ A Base de Tudo — Pablo Marçal <span class="live-pill"><span class="pulse-dot"></span> Ao Vivo</span></h1>
        <div class="subtitle">Motor Local: <strong>Whisper Large-v3-Turbo Metal M1</strong> • Custo: <strong>R$ 0,00 (0 tokens)</strong> • Git Sync: <strong>Ativo</strong></div>
      </div>
      <div>
        <div class="live-pill" style="background:rgba(56,189,248,0.12); border-color:rgba(56,189,248,0.3); color:#38bdf8;">
          📱 Telegram ID: 2091599825
        </div>
      </div>
    </header>

    <!-- Master Timing Banner -->
    <div class="timing-banner">
      <div class="time-item">
        <div class="time-label">🚀 Tempo que Iniciou</div>
        <div class="time-val" id="timeStart">12:25:09</div>
        <div class="time-sub" id="timeStartDate">27/10/2026</div>
      </div>
      <div class="time-item">
        <div class="time-label">⏳ Tempo Decorrido</div>
        <div class="time-val" id="timeElapsed" style="color:#38bdf8;">--</div>
        <div class="time-sub">Em processamento contínuo</div>
      </div>
      <div class="time-item">
        <div class="time-label">🏁 Previsão de Término (ETA)</div>
        <div class="time-val" id="timeETA" style="color:#34d399;">--</div>
        <div class="time-sub" id="timeRemaining">Calculando ritmo médio...</div>
      </div>
      <div class="time-item">
        <div class="time-label">⚡ Ritmo Médio</div>
        <div class="time-val" id="paceVal">--</div>
        <div class="time-sub">Velocidade real por bloco</div>
      </div>
    </div>

    <!-- Active Task Banner -->
    <div class="active-task-banner" id="activeTaskBanner">
      <div class="task-info">
        <div class="task-tag" id="activeTaskTag">Carregando...</div>
        <div class="task-title" id="activeTaskTitle">Inicializando status do worker...</div>
        <div class="task-meta" id="activeTaskMeta">--</div>
      </div>
      <div class="task-badge" id="activeTaskBadge">--</div>
    </div>

    <!-- Showcase Grid -->
    <div class="showcase-grid">
      <!-- Gauge -->
      <div class="gauge-card">
        <div class="gauge-wrapper">
          <svg class="gauge-svg" viewBox="0 0 190 190">
            <defs>
              <linearGradient id="gaugeGradient" x1="0%" y1="0%" x2="100%" y2="100%">
                <stop offset="0%" stop-color="#38bdf8" />
                <stop offset="100%" stop-color="#10b981" />
              </linearGradient>
            </defs>
            <circle class="gauge-bg" cx="95" cy="95" r="85" />
            <circle class="gauge-fill" id="gaugeCircle" cx="95" cy="95" r="85" />
          </svg>
          <div class="gauge-center">
            <div class="gauge-pct" id="gaugePct">0%</div>
            <div class="gauge-sub">Concluído</div>
          </div>
        </div>
      </div>

      <!-- Stat: Blocos -->
      <div class="stat-card">
        <div class="stat-head">
          <div class="stat-title">📚 Blocos Mestres & Aulas</div>
          <span style="font-size:20px;">📦</span>
        </div>
        <div class="stat-val" id="statBlocos">0 / 12</div>
        <div class="progress-bar-wrap">
          <div class="progress-bar-inner" id="barBlocos" style="width: 0%;"></div>
        </div>
        <div class="stat-foot">
          <span id="statSubAulas">66 sub-aulas catalogadas</span>
          <span id="statFila">12 na fila</span>
        </div>
      </div>

      <!-- Stat: Volumetria & Horas -->
      <div class="stat-card">
        <div class="stat-head">
          <div class="stat-title">⏱️ Horas & Volumetria</div>
          <span style="font-size:20px;">💾</span>
        </div>
        <div class="stat-val" id="statHoras">0.0h / 12.3h</div>
        <div class="progress-bar-wrap">
          <div class="progress-bar-inner" id="barDados" style="width: 0%;"></div>
        </div>
        <div class="stat-foot">
          <span id="statGb">0.0 GB / 5.28 GB</span>
          <span>Custo: R$ 0,00</span>
        </div>
      </div>
    </div>

    <!-- Modules Grid -->
    <div class="section-title">📁 Progresso por Módulo</div>
    <div class="modules-grid" id="modulesGrid"></div>

    <!-- Table -->
    <div class="section-title">📋 Grade dos 12 Blocos Mestres (66 Sub-aulas)</div>
    <div class="table-card">
      <table>
        <thead>
          <tr>
            <th>Tag</th>
            <th>Módulo / Bloco</th>
            <th>Sub-Aulas</th>
            <th>Duração</th>
            <th>Tamanho</th>
            <th>Status</th>
            <th>Tempo Execução</th>
          </tr>
        </thead>
        <tbody id="tableBody"></tbody>
      </table>
    </div>
  </div>

  <script>
    async function updateDashboard() {
      try {
        const res = await fetch('/api/status');
        const data = await res.json();

        // Timing
        document.getElementById('timeStart').innerText = data.inicio_hora;
        document.getElementById('timeStartDate').innerText = data.inicio_data;
        document.getElementById('timeElapsed').innerText = data.decorrido_str;
        document.getElementById('timeETA').innerText = data.previsao_termino;
        document.getElementById('timeRemaining').innerText = `Restam ~${data.restante_str}`;
        document.getElementById('paceVal').innerText = `${data.ritmo_medio_min} min/bloco`;

        // Gauge
        const pct = data.progresso_pct;
        document.getElementById('gaugePct').innerText = `${pct}%`;
        const offset = 534 - (534 * (pct / 100));
        document.getElementById('gaugeCircle').style.strokeDashoffset = offset;

        // Stats
        document.getElementById('statBlocos').innerText = `${data.num_concluidos} / ${data.total_aulas}`;
        document.getElementById('barBlocos').style.width = `${pct}%`;
        document.getElementById('statFila').innerText = `${data.total_aulas - data.num_concluidos} na fila`;

        const pctGb = (data.gb_concluido / data.total_gb) * 100;
        document.getElementById('statHoras').innerText = `${data.horas_concluidas}h / ${data.total_horas}h`;
        document.getElementById('statGb').innerText = `${data.gb_concluido} GB / ${data.total_gb} GB`;
        document.getElementById('barDados').style.width = `${pctGb}%`;

        // Active Task
        const em = data.em_andamento;
        if (em) {
          document.getElementById('activeTaskTag').innerText = `▶️ Bloco Ativo: ${em.tag || ''}`;
          document.getElementById('activeTaskTitle').innerText = em.titulo || em.modulo || 'Processando...';
          document.getElementById('activeTaskMeta').innerText = `Módulo: ${em.modulo || 'Geral'} • Duração: ${em.duration_min || 0} min • Tamanho: ${em.size_mb || 0} MB`;
          document.getElementById('activeTaskBadge').innerText = em.etapa || 'Em Execução';
        } else {
          document.getElementById('activeTaskTag').innerText = '✅ Status do Worker';
          document.getElementById('activeTaskTitle').innerText = data.num_concluidos >= data.total_aulas ? '🏁 Processamento 100% Concluído!' : 'Aguardando próxima tarefa...';
          document.getElementById('activeTaskMeta').innerText = 'Sincronização contínua com GitHub ativa';
          document.getElementById('activeTaskBadge').innerText = data.num_concluidos >= data.total_aulas ? '🏁 Finalizado' : '⏸️ Aguardando';
        }

        // Modules Grid
        const modGrid = document.getElementById('modulesGrid');
        modGrid.innerHTML = '';
        data.modulos.forEach(m => {
          const card = document.createElement('div');
          card.className = 'module-card';
          card.innerHTML = `
            <div class="mod-top">
              <span class="mod-name">${m.nome}</span>
              <span class="mod-pct">${m.pct}%</span>
            </div>
            <div class="mod-bar-outer">
              <div class="mod-bar-inner" style="width: ${m.pct}%;"></div>
            </div>
            <div class="mod-bottom">
              <span>${m.concluidos}/${m.total} blocos (${m.sub_aulas} aulas)</span>
              <span>${m.dur_min} min</span>
            </div>
          `;
          modGrid.appendChild(card);
        });

        // Table
        const tb = document.getElementById('tableBody');
        tb.innerHTML = '';
        data.aulas.forEach(a => {
          const tr = document.createElement('tr');
          let chip = '<span class="chip-queue">⏳ Na Fila</span>';
          if (a.status === 'concluido') chip = '<span class="chip-done">✅ Concluído</span>';
          else if (a.status === 'em_andamento') chip = '<span class="chip-active">🔄 Processando</span>';

          const timingStr = a.timing && a.timing.duracao_str ? `${a.timing.duracao_str} (às ${a.timing.termino})` : (a.status === 'em_andamento' ? 'Em execução...' : '--');

          tr.innerHTML = `
            <td><span class="tag-badge">${a.tag}</span></td>
            <td><strong>${a.titulo}</strong></td>
            <td><span style="color:#94a3b8; font-weight:600;">${a.num_sub_aulas} sub-aulas</span></td>
            <td>${a.dur_min} min</td>
            <td>${a.size_mb} MB</td>
            <td>${chip}</td>
            <td style="color:#94a3b8; font-family:'JetBrains Mono',monospace; font-size:12px;">${timingStr}</td>
          `;
          tb.appendChild(tr);
        });

      } catch (e) {
        console.error("Erro ao atualizar status:", e);
      }
    }

    setInterval(updateDashboard, 2000);
    updateDashboard();
  </script>
</body>
</html>
"""

def main():
    server = ThreadingHTTPServer(("0.0.0.0", PORT), DashboardHandler)
    print(f"========================================================================")
    print(f"🚀 PAINEL WEB EM TEMPO REAL — PABLO MARÇAL (A BASE DE TUDO)")
    print(f"🌐 Acesse no seu navegador: http://localhost:{PORT}")
    print(f"========================================================================")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nServidor encerrado.")
        server.server_close()

if __name__ == "__main__":
    main()
