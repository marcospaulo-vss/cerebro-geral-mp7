import os
import json
import subprocess
import re
import glob
import time
from datetime import datetime, timedelta
from http.server import HTTPServer, BaseHTTPRequestHandler

PORT = 8877
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
CURSO_DIR = os.path.join(BASE_DIR, "cursos", "claude-code-architect-bracaioli")
TEMP_DIR = os.path.join(CURSO_DIR, "temp")
PROGRESS_PATH = os.path.join(CURSO_DIR, "progresso.json")
SCAN_PATH = os.path.join(BASE_DIR, "varredura_bracaioli.json")
START_TIME_GLOBAL = datetime.strptime("2026-10-19 11:17:31", "%Y-%m-%d %H:%M:%S")

_telemetry_state = {
    "last_check": time.time(),
    "last_bytes": 0,
    "last_file": None,
    "speed_mb_s": 0.0,
    "speed_history": []
}

def get_live_telemetry(em_andamento):
    """Calcula telemetria em tempo real do download/transcrição da aula ativa"""
    global _telemetry_state
    now = time.time()
    dt = max(0.1, now - _telemetry_state["last_check"])
    
    active_mp4 = glob.glob(os.path.join(TEMP_DIR, "temp_*.mp4"))
    active_wav = glob.glob(os.path.join(TEMP_DIR, "temp_*.wav"))

    telemetry = {
        "status": "idle",
        "file_name": None,
        "operacao": "Aguardando próxima etapa",
        "current_mb": 0.0,
        "total_mb": 0.0,
        "progress_pct": 0.0,
        "speed_mb_s": 0.0,
        "eta_aula_str": "--",
        "whisper_active": False,
        "whisper_elapsed_str": "--"
    }

    if not em_andamento:
        return telemetry

    total_mb = float(em_andamento.get("size_mb", 0.0))
    total_bytes = total_mb * 1024 * 1024

    if active_mp4:
        mp4_path = active_mp4[0]
        try:
            current_bytes = os.path.getsize(mp4_path)
            current_mb = current_bytes / (1024 * 1024)
            pct = min(99.9, (current_bytes / total_bytes * 100)) if total_bytes > 0 else 0

            # Velocidade em MB/s
            if _telemetry_state["last_file"] == mp4_path and current_bytes >= _telemetry_state["last_bytes"]:
                delta_bytes = current_bytes - _telemetry_state["last_bytes"]
                instant_speed = (delta_bytes / (1024 * 1024)) / dt
                _telemetry_state["speed_history"].append(instant_speed)
                if len(_telemetry_state["speed_history"]) > 5:
                    _telemetry_state["speed_history"].pop(0)
                speed = sum(_telemetry_state["speed_history"]) / len(_telemetry_state["speed_history"])
            else:
                speed = _telemetry_state["speed_mb_s"] or 4.5
                _telemetry_state["speed_history"] = []

            _telemetry_state["speed_mb_s"] = speed
            _telemetry_state["last_bytes"] = current_bytes
            _telemetry_state["last_file"] = mp4_path
            _telemetry_state["last_check"] = now

            # ETA de download
            restam_bytes = max(0, total_bytes - current_bytes)
            restam_sec = int(restam_bytes / (speed * 1024 * 1024)) if speed > 0.1 else 60
            eta_str = f"{restam_sec // 60}m {restam_sec % 60}s" if restam_sec >= 60 else f"{restam_sec}s"

            telemetry.update({
                "status": "downloading",
                "file_name": os.path.basename(mp4_path),
                "operacao": "⬇️ BAIXANDO VÍDEO DO TELEGRAM",
                "current_mb": round(current_mb, 1),
                "total_mb": round(total_mb, 1),
                "progress_pct": round(pct, 1),
                "speed_mb_s": round(speed, 2),
                "eta_aula_str": eta_str
            })
            return telemetry
        except Exception:
            pass

    elif active_wav:
        wav_path = active_wav[0]
        try:
            wav_bytes = os.path.getsize(wav_path)
            wav_mb = wav_bytes / (1024 * 1024)
            mtime = os.path.getmtime(wav_path)
            elapsed_sec = int(time.time() - mtime)
            elapsed_str = f"{elapsed_sec // 60}m {elapsed_sec % 60}s" if elapsed_sec >= 60 else f"{elapsed_sec}s"
            
            # Estimativa de tempo no Whisper: M1 faz ~2.5x a 3x tempo real
            dur_audio_min = float(em_andamento.get("duration_min", 30))
            est_total_proc_sec = int((dur_audio_min * 60) / 2.6)
            whisper_pct = min(99.0, (elapsed_sec / max(1, est_total_proc_sec)) * 100)
            restam_whisper = max(1, est_total_proc_sec - elapsed_sec)
            eta_whisper_str = f"{restam_whisper // 60}m {restam_whisper % 60}s" if restam_whisper >= 60 else f"{restam_whisper}s"

            telemetry.update({
                "status": "transcribing",
                "file_name": os.path.basename(wav_path),
                "operacao": "🧠 TRANSCREVENDO COM WHISPER METAL (Apple Silicon M1)",
                "current_mb": round(wav_mb, 1),
                "total_mb": round(total_mb, 1),
                "progress_pct": round(whisper_pct, 1),
                "speed_mb_s": 0.0,
                "eta_aula_str": f"~{eta_whisper_str} restantes",
                "whisper_active": True,
                "whisper_elapsed_str": elapsed_str
            })
            return telemetry
        except Exception:
            pass

    return telemetry

def get_commit_timings():
    """Lê do git log os horários exatos de conclusão de cada aula"""
    timings = {}
    try:
        cmd = ["git", "log", "--format=%ad | %s", "--date=format:%Y-%m-%d %H:%M:%S"]
        out = subprocess.check_output(cmd, cwd=BASE_DIR, stderr=subprocess.DEVNULL).decode("utf-8")
        commits = []
        for line in out.splitlines():
            if "feat(curso): transcreve" in line:
                parts = line.split(" | ")
                if len(parts) >= 2:
                    dt_str = parts[0]
                    msg = parts[1]
                    m_tag = re.search(r"#F\d+", msg)
                    m_num = re.search(r"\((\d+)/50\)", msg)
                    tag = m_tag.group(0) if m_tag else ""
                    num = int(m_num.group(1)) if m_num else 0
                    commits.append({"dt": dt_str, "tag": tag, "num": num})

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

class DashboardHandler(BaseHTTPRequestHandler):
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
            decorrido_str = f"{decorrido_seg // 3600}h {(decorrido_seg % 3600) // 60}m {decorrido_seg % 60}s" if decorrido_seg >= 3600 else f"{decorrido_seg // 60}m {decorrido_seg % 60}s"

            concluidos = prog.get("concluidos", [])
            num_concluidos = len(concluidos)
            total_aulas = len(scan.get("aulas", [])) or 50
            progresso_pct = round((num_concluidos / total_aulas) * 100, 1) if total_aulas > 0 else 0

            # Cálculo de ETA (Previsão de Término)
            timings = get_commit_timings()
            total_proc_sec = sum(t["duracao_sec"] for t in timings.values())
            media_sec = (total_proc_sec / len(timings)) if timings else 210
            
            restantes = max(0, total_aulas - num_concluidos)
            restante_seg = int(restantes * media_sec)
            previsao_termino_dt = now + timedelta(seconds=restante_seg)
            previsao_termino_str = previsao_termino_dt.strftime("%d/%m/%Y às %H:%M")
            restante_str = f"{restante_seg // 3600}h {(restante_seg % 3600) // 60}m" if restante_seg >= 3600 else f"{restante_seg // 60}m"

            # Início da aula em andamento
            em_andamento = prog.get("em_andamento")
            if em_andamento and timings:
                ultimo_tag = max(timings.values(), key=lambda x: x["num"])["tag"] if timings else None
                if ultimo_tag and ultimo_tag in timings:
                    em_andamento["inicio_aula"] = timings[ultimo_tag]["termino"]
                else:
                    em_andamento["inicio_aula"] = "11:17:31"

            telemetria = get_live_telemetry(em_andamento)

            payload = {
                "progresso": prog,
                "scan": scan,
                "telemetria": telemetria,
                "cronometria": {
                    "inicio_global": START_TIME_GLOBAL.strftime("%d/%m/%Y às %H:%M:%S"),
                    "inicio_hora": START_TIME_GLOBAL.strftime("%H:%M:%S"),
                    "tempo_decorrido_str": decorrido_str,
                    "tempo_decorrido_seg": decorrido_seg,
                    "progresso_pct": progresso_pct,
                    "previsao_termino_str": previsao_termino_str,
                    "tempo_restante_estimado": restante_str,
                    "media_proc_min": round(media_sec / 60, 1),
                    "aulas_timings": timings
                }
            }
            self.wfile.write(json.dumps(payload, ensure_ascii=False).encode("utf-8"))
            return

        # Render HTML
        self.send_response(200)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.end_headers()
        
        html = """<!DOCTYPE html>
<html lang="pt-BR">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>COCKPIT TEMPO REAL — Claude Code Architect (Bruno Bracaioli)</title>
  <script src="https://cdn.jsdelivr.net/npm/chart.js"></script>
  <style>
    :root {
      --bg: #070b11;
      --card-bg: #0f151f;
      --card-hover: #151e2c;
      --border: #1d2737;
      --border-glow: #38bdf8;
      --text: #c0cedf;
      --text-bright: #ffffff;
      --accent: #38bdf8;
      --accent-glow: rgba(56, 189, 248, 0.35);
      --success: #10b981;
      --success-glow: rgba(16, 185, 129, 0.35);
      --warning: #f59e0b;
      --purple: #a855f7;
    }
    * { box-sizing: border-box; margin: 0; padding: 0; font-family: -apple-system, BlinkMacSystemFont, 'SF Pro Display', 'Segoe UI', Roboto, sans-serif; }
    body { background-color: var(--bg); color: var(--text); padding-bottom: 50px; line-height: 1.5; }
    .container { max-width: 1340px; margin: 0 auto; padding: 0 20px; }

    /* =========================================================================
       TOP LIVE COCKPIT (BARRA FIXA EM TEMPO REAL COM DOWNLOAD & WHISPER)
       ========================================================================= */
    .live-cockpit-bar {
      position: sticky;
      top: 0;
      z-index: 9999;
      background: rgba(11, 17, 26, 0.95);
      backdrop-filter: blur(14px);
      -webkit-backdrop-filter: blur(14px);
      border-bottom: 2px solid #29384d;
      box-shadow: 0 10px 30px rgba(0, 0, 0, 0.6);
      padding: 14px 24px;
      margin-bottom: 28px;
    }
    .cockpit-inner {
      max-width: 1340px;
      margin: 0 auto;
      display: flex;
      flex-direction: column;
      gap: 10px;
    }
    .cockpit-top-row {
      display: flex;
      justify-content: space-between;
      align-items: center;
      flex-wrap: wrap;
      gap: 12px;
    }
    .cockpit-left {
      display: flex;
      align-items: center;
      gap: 12px;
    }
    .live-dot-pulse {
      width: 12px;
      height: 12px;
      background-color: #10b981;
      border-radius: 50%;
      box-shadow: 0 0 12px #10b981;
      animation: cockpitPulse 1.2s infinite;
    }
    @keyframes cockpitPulse {
      0% { transform: scale(0.95); box-shadow: 0 0 0 0 rgba(16, 185, 129, 0.8); }
      70% { transform: scale(1.15); box-shadow: 0 0 0 12px rgba(16, 185, 129, 0); }
      100% { transform: scale(0.95); box-shadow: 0 0 0 0 rgba(16, 185, 129, 0); }
    }
    .cockpit-action-badge {
      background: linear-gradient(90deg, #0284c7, #2563eb);
      color: #fff;
      font-size: 11px;
      font-weight: 800;
      letter-spacing: 0.8px;
      text-transform: uppercase;
      padding: 5px 12px;
      border-radius: 6px;
      box-shadow: 0 2px 8px rgba(37, 99, 235, 0.4);
    }
    .cockpit-aula-title {
      font-size: 15px;
      font-weight: 700;
      color: var(--text-bright);
      white-space: nowrap;
      overflow: hidden;
      text-overflow: ellipsis;
      max-width: 550px;
    }
    .cockpit-right {
      display: flex;
      align-items: center;
      gap: 16px;
      font-size: 13px;
    }
    .cockpit-pill {
      background: #17212f;
      border: 1px solid #2a3b50;
      padding: 4px 12px;
      border-radius: 8px;
      color: #cbd5e1;
      display: inline-flex;
      align-items: center;
      gap: 6px;
      font-weight: 600;
    }

    /* Live Progress Bar */
    .cockpit-bar-wrapper {
      position: relative;
      background: #16202c;
      height: 16px;
      border-radius: 8px;
      overflow: hidden;
      border: 1px solid #233246;
    }
    .cockpit-bar-fill {
      height: 100%;
      background: linear-gradient(90deg, #38bdf8, #818cf8, #34d399);
      background-size: 30px 30px;
      background-image: linear-gradient(135deg, rgba(255, 255, 255, 0.15) 25%, transparent 25%, transparent 50%, rgba(255, 255, 255, 0.15) 50%, rgba(255, 255, 255, 0.15) 75%, transparent 75%, transparent);
      animation: barAnimation 1s linear infinite;
      border-radius: 8px;
      transition: width 0.4s ease;
      width: 0%;
    }
    @keyframes barAnimation {
      0% { background-position: 0 0; }
      100% { background-position: 30px 0; }
    }
    .cockpit-bar-info {
      display: flex;
      justify-content: space-between;
      font-size: 12px;
      color: #94a3b8;
      font-weight: 600;
    }

    /* Header */
    header { 
      display: flex; 
      justify-content: space-between; 
      align-items: center; 
      border-bottom: 1px solid var(--border); 
      padding-bottom: 20px; 
      margin-bottom: 24px; 
      flex-wrap: wrap;
      gap: 16px;
    }
    .title-group h1 { 
      font-size: 26px; 
      color: var(--text-bright); 
      display: flex; 
      align-items: center; 
      gap: 12px; 
      letter-spacing: -0.5px;
    }
    .badge { 
      background: linear-gradient(135deg, #8b5cf6, #ec4899); 
      color: #fff; 
      font-size: 11px; 
      padding: 4px 12px; 
      border-radius: 20px; 
      font-weight: 700; 
      letter-spacing: 0.5px;
      text-transform: uppercase;
    }
    .subtitle { color: #8194a8; font-size: 14px; margin-top: 6px; }

    /* Timing Master Banner */
    .timing-banner {
      background: linear-gradient(135deg, #101723 0%, #151d2c 100%);
      border: 1px solid #27364b;
      border-radius: 16px;
      padding: 22px 28px;
      margin-bottom: 24px;
      display: grid;
      grid-template-columns: repeat(4, 1fr);
      gap: 20px;
      box-shadow: 0 8px 30px rgba(0,0,0,0.4);
    }
    @media (max-width: 900px) {
      .timing-banner { grid-template-columns: 1fr 1fr; }
    }
    @media (max-width: 600px) {
      .timing-banner { grid-template-columns: 1fr; }
    }

    .time-item { display: flex; flex-direction: column; }
    .time-label {
      font-size: 12px;
      text-transform: uppercase;
      font-weight: 700;
      color: #8194a8;
      letter-spacing: 0.5px;
      display: flex;
      align-items: center;
      gap: 6px;
      margin-bottom: 6px;
    }
    .time-val { font-size: 24px; font-weight: 800; color: var(--text-bright); letter-spacing: -0.5px; }
    .time-sub { font-size: 12px; color: #94a3b8; margin-top: 4px; }

    /* Showcase */
    .showcase-grid {
      display: grid;
      grid-template-columns: 320px 1fr 1fr;
      gap: 20px;
      margin-bottom: 24px;
    }
    @media (max-width: 1050px) {
      .showcase-grid { grid-template-columns: 1fr; }
    }

    .gauge-card {
      background: var(--card-bg);
      border: 1px solid var(--border);
      border-radius: 16px;
      padding: 24px;
      display: flex;
      flex-direction: column;
      align-items: center;
      justify-content: center;
      box-shadow: 0 8px 24px rgba(0, 0, 0, 0.3);
    }
    .gauge-wrapper { position: relative; width: 200px; height: 200px; }
    .gauge-svg { transform: rotate(-90deg); width: 200px; height: 200px; }
    .gauge-bg { fill: none; stroke: #1f2a38; stroke-width: 16; }
    .gauge-fill {
      fill: none;
      stroke: url(#gaugeGradient);
      stroke-width: 16;
      stroke-linecap: round;
      stroke-dasharray: 565.48;
      stroke-dashoffset: 565.48;
      transition: stroke-dashoffset 0.8s cubic-bezier(0.4, 0, 0.2, 1);
    }
    .gauge-center-text { position: absolute; top: 50%; left: 50%; transform: translate(-50%, -50%); text-align: center; }
    .gauge-pct { font-size: 44px; font-weight: 800; color: var(--text-bright); line-height: 1; letter-spacing: -1px; }
    .gauge-sub { font-size: 13px; color: #8194a8; margin-top: 6px; font-weight: 500; }

    .chart-panel-card {
      background: var(--card-bg);
      border: 1px solid var(--border);
      border-radius: 16px;
      padding: 20px 24px;
      display: flex;
      flex-direction: column;
      box-shadow: 0 8px 24px rgba(0, 0, 0, 0.3);
    }
    .panel-header {
      display: flex;
      justify-content: space-between;
      align-items: center;
      margin-bottom: 16px;
      border-bottom: 1px solid rgba(255, 255, 255, 0.05);
      padding-bottom: 10px;
    }
    .panel-header h3 { font-size: 15px; font-weight: 600; color: var(--text-bright); display: flex; align-items: center; gap: 8px; }
    .chart-container { position: relative; flex: 1; min-height: 180px; }

    .metric-row { margin-bottom: 16px; }
    .metric-header { display: flex; justify-content: space-between; font-size: 13px; margin-bottom: 6px; }
    .metric-bar-outer { background: #1e293b; height: 12px; border-radius: 6px; overflow: hidden; position: relative; }
    .metric-bar-inner { height: 100%; border-radius: 6px; transition: width 0.6s ease; }

    /* Modules Grid */
    .modules-section { margin-bottom: 28px; }
    .section-title { font-size: 18px; font-weight: 700; color: var(--text-bright); margin-bottom: 16px; display: flex; align-items: center; gap: 10px; }
    .modules-grid { display: grid; grid-template-columns: repeat(auto-fill, minmax(380px, 1fr)); gap: 16px; }
    .module-card { background: var(--card-bg); border: 1px solid var(--border); border-radius: 12px; padding: 18px; transition: all 0.2s ease; }
    .module-card:hover { border-color: #3b82f6; background: var(--card-hover); }
    .mod-top { display: flex; justify-content: space-between; align-items: center; margin-bottom: 10px; }
    .mod-name { font-size: 14px; font-weight: 700; color: var(--text-bright); }
    .mod-pct { font-size: 16px; font-weight: 800; color: var(--accent); }
    .mod-bar-outer { background: #1e293b; height: 10px; border-radius: 5px; overflow: hidden; margin-bottom: 8px; }
    .mod-bar-inner { height: 100%; border-radius: 5px; transition: width 0.6s cubic-bezier(0.4, 0, 0.2, 1); }
    .mod-bottom { display: flex; justify-content: space-between; font-size: 12px; color: #8194a8; }

    /* Table */
    .table-card { background: var(--card-bg); border: 1px solid var(--border); border-radius: 16px; overflow: hidden; box-shadow: 0 8px 24px rgba(0, 0, 0, 0.3); }
    .table-top { padding: 18px 24px; border-bottom: 1px solid var(--border); display: flex; justify-content: space-between; align-items: center; }
    table { width: 100%; border-collapse: collapse; text-align: left; font-size: 13px; }
    th { background: #17212d; color: #8194a8; padding: 14px 16px; font-weight: 600; text-transform: uppercase; font-size: 11px; letter-spacing: 0.5px; }
    td { padding: 14px 16px; border-bottom: 1px solid var(--border); }
    tr:last-child td { border-bottom: none; }
    tr:hover { background: rgba(255, 255, 255, 0.02); }

    .chip-done { background: rgba(16, 185, 129, 0.15); color: #34d399; border: 1px solid rgba(16, 185, 129, 0.3); padding: 4px 10px; border-radius: 20px; font-weight: 700; font-size: 11px; display: inline-flex; align-items: center; gap: 4px; }
    .chip-active { background: rgba(56, 189, 248, 0.15); color: #38bdf8; border: 1px solid rgba(56, 189, 248, 0.3); padding: 4px 10px; border-radius: 20px; font-weight: 700; font-size: 11px; display: inline-flex; align-items: center; gap: 4px; }
    .chip-queue { background: rgba(148, 163, 184, 0.1); color: #94a3b8; border: 1px solid rgba(148, 163, 184, 0.2); padding: 4px 10px; border-radius: 20px; font-weight: 600; font-size: 11px; display: inline-flex; align-items: center; gap: 4px; }
  </style>
</head>
<body>

  <!-- =========================================================================
       STICKY TOP COCKPIT (BARRA FIXA EM TEMPO REAL COM DOWNLOAD & TRANSCRIÇÃO)
       ========================================================================= -->
  <div class="live-cockpit-bar">
    <div class="cockpit-inner">
      <div class="cockpit-top-row">
        <div class="cockpit-left">
          <div class="live-dot-pulse"></div>
          <span class="cockpit-action-badge" id="cockpitBadge">⬇️ BAIXANDO DO TELEGRAM</span>
          <span class="cockpit-aula-title" id="cockpitTitle">[Carregando telemetria ao vivo...]</span>
        </div>
        <div class="cockpit-right">
          <div class="cockpit-pill" id="cockpitSpeedPill">
            <span>⚡ Velocidade:</span> <strong id="cockpitSpeed" style="color:#38bdf8;">-- MB/s</strong>
          </div>
          <div class="cockpit-pill" id="cockpitEtaPill">
            <span>⏱️ Término da Aula:</span> <strong id="cockpitEta" style="color:#a855f7;">--</strong>
          </div>
          <div class="cockpit-pill">
            <span>📡 Atualização:</span> <strong style="color:#10b981;">1.2s</strong>
          </div>
        </div>
      </div>

      <div class="cockpit-bar-wrapper">
        <div class="cockpit-bar-fill" id="cockpitProgressFill"></div>
      </div>

      <div class="cockpit-bar-info">
        <span id="cockpitBytesText">0.0 MB / 0.0 MB</span>
        <span id="cockpitPctText" style="color:#38bdf8; font-weight:800;">0.0% da aula concluído</span>
      </div>
    </div>
  </div>

  <div class="container">
    <header>
      <div class="title-group">
        <h1>📊 Dashboard de Controle & Cronometria <span class="badge">Tempo Real</span></h1>
        <div class="subtitle">Curso: <strong>Claude Code Architect — Bruno Bracaioli</strong> • Motor Local Whisper Metal • Git Sync Ativo</div>
      </div>
      <div>
        <div class="cockpit-pill" style="background: rgba(16, 185, 129, 0.12); border-color: rgba(16, 185, 129, 0.3);">
          <span class="live-dot-pulse"></span> <strong style="color:#34d399;">Pipeline Ativo no Mac</strong>
        </div>
      </div>
    </header>

    <!-- Master Timing Banner: INÍCIO, PROGRESSO, TÉRMINO -->
    <div class="timing-banner">
      <div class="time-item">
        <div class="time-label">🚀 Tempo que Iniciou</div>
        <div class="time-val" id="timeStart">11:17:31</div>
        <div class="time-sub" id="timeStartDate">19/10/2026</div>
      </div>
      <div class="time-item">
        <div class="time-label">⏳ Tempo Decorrido</div>
        <div class="time-val" id="timeElapsed" style="color:#38bdf8;">--</div>
        <div class="time-sub">Em processamento contínuo</div>
      </div>
      <div class="time-item">
        <div class="time-label">🎯 Progresso Global</div>
        <div class="time-val" id="timeProgressPct" style="color:#10b981;">--%</div>
        <div class="time-sub" id="timeProgressFraction">-- de 50 aulas concluídas</div>
      </div>
      <div class="time-item">
        <div class="time-label">🏁 Previsão de Término (ETA)</div>
        <div class="time-val" id="timeEta" style="color:#a855f7;">--:--</div>
        <div class="time-sub" id="timeEtaSub">Calculado com base na média</div>
      </div>
    </div>

    <!-- Top Graphical Showcase -->
    <div class="showcase-grid">
      <!-- Radial Gauge -->
      <div class="gauge-card">
        <div class="gauge-wrapper">
          <svg class="gauge-svg" viewBox="0 0 200 200">
            <defs>
              <linearGradient id="gaugeGradient" x1="0%" y1="0%" x2="100%" y2="100%">
                <stop offset="0%" stop-color="#38bdf8" />
                <stop offset="50%" stop-color="#818cf8" />
                <stop offset="100%" stop-color="#10b981" />
              </linearGradient>
            </defs>
            <circle class="gauge-bg" cx="100" cy="100" r="90" />
            <circle class="gauge-fill" id="radialCircle" cx="100" cy="100" r="90" />
          </svg>
          <div class="gauge-center-text">
            <div class="gauge-pct" id="gaugePct">0%</div>
            <div class="gauge-sub" id="gaugeFraction">0 de 50 aulas</div>
          </div>
        </div>
        <div style="margin-top: 16px; font-size: 13px; color: #94a3b8; text-align: center;">
          Velocidade Média: <strong id="avgSpeedText" style="color:#38bdf8;">-- min/aula</strong>
        </div>
      </div>

      <!-- Donut Chart: Distribuição de Aulas -->
      <div class="chart-panel-card">
        <div class="panel-header">
          <h3>🥧 Distribuição do Acervo</h3>
          <span style="font-size:12px; color:#8194a8;" id="totalAulasCount">50 aulas</span>
        </div>
        <div class="chart-container">
          <canvas id="donutChart"></canvas>
        </div>
      </div>

      <!-- Volume & Tempo % Gauges -->
      <div class="chart-panel-card">
        <div class="panel-header">
          <h3>⚡ Métricas de Execução</h3>
          <span style="font-size:12px; color:#10b981;">0 tokens gastos</span>
        </div>
        <div style="display:flex; flex-direction:column; justify-content:center; height:100%; gap:20px;">
          <div class="metric-row">
            <div class="metric-header">
              <span style="font-weight:600;">Carga Horária Concluída</span>
              <span id="hoursPctLabel" style="font-weight:700; color:#38bdf8;">0.0%</span>
            </div>
            <div class="metric-bar-outer">
              <div class="metric-bar-inner" id="hoursBar" style="background: linear-gradient(90deg, #38bdf8, #818cf8); width: 0%;"></div>
            </div>
            <div style="display:flex; justify-content:space-between; font-size:11px; color:#8194a8; margin-top:4px;">
              <span id="hoursTranscribedText">0.0h transcritas</span>
              <span>Total: 47h 41min</span>
            </div>
          </div>

          <div class="metric-row">
            <div class="metric-header">
              <span style="font-weight:600;">Volume de Dados Processado</span>
              <span id="dataPctLabel" style="font-weight:700; color:#10b981;">0.0%</span>
            </div>
            <div class="metric-bar-outer">
              <div class="metric-bar-inner" id="dataBar" style="background: linear-gradient(90deg, #10b981, #34d399); width: 0%;"></div>
            </div>
            <div style="display:flex; justify-content:space-between; font-size:11px; color:#8194a8; margin-top:4px;">
              <span id="dataTranscribedText">0.0 GB processados</span>
              <span>Total: 41.54 GB</span>
            </div>
          </div>
        </div>
      </div>
    </div>

    <!-- Visual % Por Módulo -->
    <div class="modules-section">
      <div class="section-title">
        📁 Progresso Gráfico por Módulo (% Concluído)
      </div>
      <div class="modules-grid" id="modulesGrid">
        <!-- Preenchido dinamicamente via JS -->
      </div>
    </div>

    <!-- Detailed Lessons Table with Início, Término e Duração -->
    <div class="table-card">
      <div class="table-top">
        <strong style="color:var(--text-bright); font-size:16px;">📑 Cronograma Detalhado das 50 Aulas (Início • Término • Duração)</strong>
        <span style="color:#8194a8; font-size:13px;">Atualizado a cada 1.2s</span>
      </div>
      <table>
        <thead>
          <tr>
            <th style="width: 45px;">#</th>
            <th style="width: 75px;">Tag</th>
            <th>Módulo</th>
            <th>Título da Aula</th>
            <th style="width: 85px;">Início</th>
            <th style="width: 85px;">Término</th>
            <th style="width: 95px;">Duração Proc.</th>
            <th style="width: 140px;">Status</th>
          </tr>
        </thead>
        <tbody id="tableBody">
          <tr><td colspan="8" style="text-align:center; padding:30px; color:#8194a8;">Carregando status das aulas...</td></tr>
        </tbody>
      </table>
    </div>
  </div>

  <script>
    let donutChartInstance = null;

    function initDonutChart() {
      const ctx = document.getElementById('donutChart').getContext('2d');
      donutChartInstance = new Chart(ctx, {
        type: 'doughnut',
        data: {
          labels: ['Concluídas', 'Em Andamento', 'Na Fila'],
          datasets: [{
            data: [0, 1, 49],
            backgroundColor: ['#10b981', '#38bdf8', '#1e293b'],
            borderColor: '#121820',
            borderWidth: 2,
            hoverOffset: 6
          }]
        },
        options: {
          responsive: true,
          maintainAspectRatio: false,
          plugins: {
            legend: {
              position: 'right',
              labels: {
                color: '#c5d1de',
                font: { size: 12 },
                boxWidth: 12,
                padding: 14
              }
            }
          },
          cutout: '72%'
        }
      });
    }

    async function updateDashboard() {
      try {
        const res = await fetch('/api/status');
        const data = await res.json();
        
        const concluidos = (data.progresso && data.progresso.concluidos) || [];
        const emAndamento = data.progresso ? data.progresso.em_andamento : null;
        const aulas = (data.scan && data.scan.aulas) || [];
        const total = aulas.length || 50;
        const cron = data.cronometria || {};
        const timings = cron.aulas_timings || {};
        const tele = data.telemetria || {};

        // 1. TOP LIVE COCKPIT EM TEMPO REAL
        if (emAndamento) {
          const aulaTag = emAndamento.tag || '';
          const aulaTit = emAndamento.titulo || 'Processando aula';
          document.getElementById('cockpitTitle').innerText = `[${aulaTag}] ${aulaTit}`;
          document.getElementById('cockpitBadge').innerText = tele.operacao || 'PROCESSANDO';
          
          if (tele.status === 'downloading') {
            document.getElementById('cockpitSpeed').innerText = `${tele.speed_mb_s || 0} MB/s`;
            document.getElementById('cockpitEta').innerText = tele.eta_aula_str || '--';
            document.getElementById('cockpitProgressFill').style.width = `${tele.progress_pct || 0}%`;
            document.getElementById('cockpitBytesText').innerText = `Baixando: ${tele.current_mb || 0} MB de ${tele.total_mb || 0} MB`;
            document.getElementById('cockpitPctText').innerText = `${tele.progress_pct || 0}% do download concluído`;
          } else if (tele.status === 'transcribing') {
            document.getElementById('cockpitSpeed').innerText = 'Metal GPU';
            document.getElementById('cockpitEta').innerText = tele.eta_aula_str || '--';
            document.getElementById('cockpitProgressFill').style.width = `${tele.progress_pct || 0}%`;
            document.getElementById('cockpitBytesText').innerText = `Áudio extraído: ${tele.current_mb || 0} MB • Tempo Whisper: ${tele.whisper_elapsed_str || '--'}`;
            document.getElementById('cockpitPctText').innerText = `~${tele.progress_pct || 0}% da transcrição processada`;
          } else {
            document.getElementById('cockpitBytesText').innerText = `Aula: ${emAndamento.size_mb || 0} MB • ${emAndamento.duration_min || 0} min`;
            document.getElementById('cockpitProgressFill').style.width = '100%';
            document.getElementById('cockpitPctText').innerText = emAndamento.etapa || 'Em andamento';
          }
        } else if (concluidos.length === total && total > 0) {
          document.getElementById('cockpitTitle').innerText = '🎉 100% DO CURSO CONCLUÍDO E SINCRONIZADO NO GITHUB!';
          document.getElementById('cockpitBadge').innerText = 'CONCLUÍDO';
          document.getElementById('cockpitBadge').style.background = '#10b981';
          document.getElementById('cockpitProgressFill').style.width = '100%';
          document.getElementById('cockpitBytesText').innerText = '50 de 50 aulas salvas com sucesso';
          document.getElementById('cockpitPctText').innerText = '100.0% Finalizado';
        }

        // 2. Banner Master de Cronometria
        document.getElementById('timeStart').innerText = cron.inicio_hora || '11:17:31';
        document.getElementById('timeElapsed').innerText = cron.tempo_decorrido_str || '--';
        document.getElementById('timeProgressPct').innerText = `${cron.progresso_pct || 0}%`;
        document.getElementById('timeProgressFraction').innerText = `${concluidos.length} de ${total} aulas concluídas`;
        document.getElementById('timeEta').innerText = cron.previsao_termino_str ? cron.previsao_termino_str.split(' às ')[1] : '--:--';
        document.getElementById('timeEtaSub').innerText = `Restam ~${cron.tempo_restante_estimado || '--'} (${cron.media_proc_min || '--'} min/aula)`;
        document.getElementById('avgSpeedText').innerText = `${cron.media_proc_min || '--'} min/aula`;

        // 3. Porcentagem Geral Radial
        const pctGeral = cron.progresso_pct || ((concluidos.length / total) * 100).toFixed(1);
        document.getElementById('gaugePct').innerText = `${pctGeral}%`;
        document.getElementById('gaugeFraction').innerText = `${concluidos.length} de ${total} aulas`;

        const circumference = 565.48;
        const offset = circumference - (pctGeral / 100) * circumference;
        document.getElementById('radialCircle').style.strokeDashoffset = offset;

        // 4. Horas e Dados %
        let secConcluidos = 0;
        let bytesConcluidos = 0;
        let totalSec = 0;
        let totalBytes = 0;
        const modulesMap = {};

        aulas.forEach(a => {
          const mid = a.msg_id;
          const dur = a.duration_seconds || 0;
          const bytes = a.size_bytes || 0;
          totalSec += dur;
          totalBytes += bytes;

          const lines = (a.caption || '').split('\\n').filter(l => l.trim().length > 0);
          const mod = lines.length > 1 ? lines[1] : 'Outros';

          if (!modulesMap[mod]) {
            modulesMap[mod] = { total: 0, done: 0, durTotal: 0, durDone: 0 };
          }
          modulesMap[mod].total += 1;
          modulesMap[mod].durTotal += dur;

          if (concluidos.includes(mid)) {
            secConcluidos += dur;
            bytesConcluidos += bytes;
            modulesMap[mod].done += 1;
            modulesMap[mod].durDone += dur;
          }
        });

        const pctHoras = totalSec > 0 ? ((secConcluidos / totalSec) * 100).toFixed(1) : 0;
        const pctDados = totalBytes > 0 ? ((bytesConcluidos / totalBytes) * 100).toFixed(1) : 0;

        document.getElementById('hoursPctLabel').innerText = `${pctHoras}%`;
        document.getElementById('hoursBar').style.width = `${pctHoras}%`;
        document.getElementById('hoursTranscribedText').innerText = `${(secConcluidos / 3600).toFixed(1)}h concluídas`;

        document.getElementById('dataPctLabel').innerText = `${pctDados}%`;
        document.getElementById('dataBar').style.width = `${pctDados}%`;
        document.getElementById('dataTranscribedText').innerText = `${(bytesConcluidos / (1024*1024*1024)).toFixed(2)} GB processados`;

        // 5. Donut Chart
        if (donutChartInstance) {
          const numActive = emAndamento ? 1 : 0;
          const numPending = Math.max(0, total - concluidos.length - numActive);
          donutChartInstance.data.datasets[0].data = [concluidos.length, numActive, numPending];
          donutChartInstance.update();
        }

        // 6. Módulos
        let modHtml = '';
        for (const [modName, info] of Object.entries(modulesMap)) {
          const modPct = info.total > 0 ? ((info.done / info.total) * 100).toFixed(0) : 0;
          let barGradient = 'linear-gradient(90deg, #38bdf8, #818cf8)';
          let pctColor = '#38bdf8';
          if (modPct == 100) {
            barGradient = 'linear-gradient(90deg, #10b981, #34d399)';
            pctColor = '#34d399';
          }

          modHtml += `
            <div class="module-card">
              <div class="mod-top">
                <span class="mod-name">${modName}</span>
                <span class="mod-pct" style="color:${pctColor};">${modPct}%</span>
              </div>
              <div class="mod-bar-outer">
                <div class="mod-bar-inner" style="width: ${modPct}%; background: ${barGradient};"></div>
              </div>
              <div class="mod-bottom">
                <span>${info.done} de ${info.total} aulas concluídas</span>
                <span>${(info.durDone / 60).toFixed(0)}m / ${(info.durTotal / 60).toFixed(0)}m</span>
              </div>
            </div>
          `;
        }
        document.getElementById('modulesGrid').innerHTML = modHtml;

        // 7. Tabela Detalhada com Início, Término e Duração
        if (aulas.length > 0) {
          let rows = '';
          aulas.forEach((a, idx) => {
            const mid = a.msg_id;
            const isDone = concluidos.includes(mid);
            const isActive = emAndamento && emAndamento.msg_id === mid;
            
            const lines = (a.caption || '').split('\\n').filter(l => l.trim().length > 0);
            const firstLine = lines.length > 0 ? lines[0] : (a.file_name || `Aula ${mid}`);
            const mod = lines.length > 1 ? lines[1] : 'Geral';
            
            const tagMatch = firstLine.match(/#F\\d+/);
            const tag = tagMatch ? tagMatch[0] : `#F${idx+1}`;
            const cleanTitle = firstLine.replace(tag, '').split('- By @xEistibus')[0].trim().replace(/^[- ]+/, '');

            const timingInfo = timings[tag] || null;
            let iniStr = '--:--:--';
            let fimStr = '--:--:--';
            let durProcStr = '--';
            let badge = '<span class="chip-queue">⏳ Na Fila</span>';

            if (isDone) {
              badge = '<span class="chip-done">✅ 100% Concluído</span>';
              if (timingInfo) {
                iniStr = timingInfo.inicio;
                fimStr = timingInfo.termino;
                durProcStr = `<strong style="color:#10b981;">${timingInfo.duracao_str}</strong>`;
              } else {
                fimStr = 'Concluído';
              }
            } else if (isActive) {
              badge = '<span class="chip-active">🔄 Transcrevendo</span>';
              iniStr = emAndamento.inicio_aula || '--:--:--';
              fimStr = '<span style="color:#38bdf8;">Em execução...</span>';
              durProcStr = '<span style="color:#38bdf8;">Processando</span>';
            }

            rows += `
              <tr>
                <td>${idx + 1}</td>
                <td><code style="color:#a855f7; font-weight:700;">${tag}</code></td>
                <td><strong>${mod}</strong></td>
                <td>${cleanTitle}</td>
                <td><code>${iniStr}</code></td>
                <td><code>${fimStr}</code></td>
                <td>${durProcStr}</td>
                <td>${badge}</td>
              </tr>
            `;
          });
          document.getElementById('tableBody').innerHTML = rows;
        }

      } catch (err) {
        console.error('Erro na atualização:', err);
      }
    }

    window.addEventListener('DOMContentLoaded', () => {
      initDonutChart();
      updateDashboard();
      setInterval(updateDashboard, 1200); // ATUALIZAÇÃO ULTRA RÁPIDA (1.2s)
    });
  </script>
</body>
</html>
"""
        self.wfile.write(html.encode("utf-8"))

def run_server():
    server = HTTPServer(("0.0.0.0", PORT), DashboardHandler)
    print(f"🚀 Cockpit em Tempo Real ativo em: http://localhost:{PORT}")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nPainel encerrado.")

if __name__ == "__main__":
    run_server()
