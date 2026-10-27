#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Painel Web em Tempo Real — Excel Inovador Express (Matheus do Excel)
Servidor HTTP leve (porta 8882) com atualização a cada 2s via polling JSON.
"""

import os
import sys
import json
import subprocess
import re
from datetime import datetime, timedelta
from http.server import HTTPServer, BaseHTTPRequestHandler
from socketserver import ThreadingMixIn

PORT = 8882
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
CURSO_DIR = os.path.join(BASE_DIR, "cursos", "excel-inovador-express-matheus-do-excel")
PROGRESS_PATH = os.path.join(CURSO_DIR, "progresso.json")
SCAN_PATH = os.path.join(CURSO_DIR, "varredura.json")
START_TIME_GLOBAL = datetime.strptime("2026-10-27 18:31:00", "%Y-%m-%d %H:%M:%S")

def get_commit_timings():
    """Lê do git log os horários exatos de conclusão de cada aula"""
    timings = {}
    try:
        cmd = ["git", "log", "--format=%ad | %s", "--date=format:%Y-%m-%d %H:%M:%S"]
        out = subprocess.check_output(cmd, cwd=BASE_DIR, stderr=subprocess.DEVNULL).decode("utf-8")
        commits = []
        for line in out.splitlines():
            if "feat(excel-inovador): transcreve" in line:
                parts = line.split(" | ")
                if len(parts) >= 2:
                    dt_str = parts[0]
                    msg = parts[1]
                    m_tag = re.search(r"#F\d+", msg)
                    m_num = re.search(r"\((\d+)/196\)", msg)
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

def get_status_data():
    timings = get_commit_timings()
    progresso = {}
    varredura = {}

    if os.path.exists(PROGRESS_PATH):
        try:
            with open(PROGRESS_PATH, "r", encoding="utf-8") as f:
                progresso = json.load(f)
        except Exception:
            pass

    if os.path.exists(SCAN_PATH):
        try:
            with open(SCAN_PATH, "r", encoding="utf-8") as f:
                varredura = json.load(f)
        except Exception:
            pass

    concluidos = set(progresso.get("concluidos", []))
    em_andamento = progresso.get("em_andamento")
    total_aulas = varredura.get("total_aulas", 196)
    total_gb = varredura.get("total_tamanho_gb", 10.9)
    total_horas = varredura.get("duracao_total_horas", 17.36)

    # Calcular tempos
    now = datetime.now()
    inicio_str = progresso.get("inicio_coleta", "2026-10-27 18:31:00")
    try:
        inicio_dt = datetime.strptime(inicio_str, "%Y-%m-%d %H:%M:%S")
    except Exception:
        inicio_dt = START_TIME_GLOBAL

    decorrido = now - inicio_dt
    decorrido_sec = max(1, int(decorrido.total_seconds()))
    decorrido_str = f"{decorrido_sec // 3600}h {(decorrido_sec % 3600) // 60:02d}m {decorrido_sec % 60:02d}s" if decorrido_sec >= 3600 else f"{decorrido_sec // 60}m {decorrido_sec % 60:02d}s"

    num_concluidos = len(concluidos)
    progresso_pct = round((num_concluidos / total_aulas) * 100, 1) if total_aulas else 0.0

    # Ritmo e ETA
    if num_concluidos > 0:
        sec_per_lesson = decorrido_sec / num_concluidos
        remaining_lessons = total_aulas - num_concluidos
        eta_sec = int(remaining_lessons * sec_per_lesson)
        eta_dt = now + timedelta(seconds=eta_sec)
        previsao_str = eta_dt.strftime("%d/%m/%Y às %H:%M")
        restante_str = f"{eta_sec // 3600}h {(eta_sec % 3600) // 60:02d}m" if eta_sec >= 3600 else f"{eta_sec // 60}m"
        ritmo_medio_min = round(sec_per_lesson / 60, 1)
    else:
        previsao_str = (now + timedelta(hours=3)).strftime("%d/%m/%Y às %H:%M")
        restante_str = "~2h 45m (estimado)"
        ritmo_medio_min = 1.0

    # Dados por módulo
    aulas_raw = varredura.get("aulas", [])
    modulos_map = {}
    for a in aulas_raw:
        m = a.get("modulo", "Geral")
        if m not in modulos_map:
            modulos_map[m] = {"nome": m, "total": 0, "concluidos": 0, "size_mb": 0.0, "dur_min": 0.0}
        modulos_map[m]["total"] += 1
        modulos_map[m]["size_mb"] += a.get("size_mb", 0)
        modulos_map[m]["dur_min"] += a.get("duration_min", 0)
        if a["msg_id"] in concluidos:
            modulos_map[m]["concluidos"] += 1

    modulos_list = []
    for m_nome, m_data in modulos_map.items():
        pct = round((m_data["concluidos"] / m_data["total"]) * 100, 1) if m_data["total"] else 0.0
        modulos_list.append({
            "nome": m_nome,
            "total": m_data["total"],
            "concluidos": m_data["concluidos"],
            "pct": pct,
            "size_mb": round(m_data["size_mb"], 1),
            "dur_min": round(m_data["dur_min"], 1)
        })

    # Aulas com timing e status
    aulas_view = []
    gb_concluido = 0.0
    horas_concluidas = 0.0
    for a in aulas_raw:
        mid = a["msg_id"]
        tag = a.get("tag", "")
        status = "concluido" if mid in concluidos else ("ativo" if em_andamento and em_andamento.get("msg_id") == mid else "fila")
        t_info = timings.get(tag, {})
        if status == "concluido":
            gb_concluido += a.get("size_mb", 0) / 1024.0
            horas_concluidas += a.get("duration_min", 0) / 60.0

        aulas_view.append({
            "msg_id": mid,
            "tag": tag,
            "titulo": a.get("titulo", ""),
            "modulo": a.get("modulo", ""),
            "size_mb": a.get("size_mb", 0),
            "dur_min": a.get("duration_min", 0),
            "status": status,
            "timing": t_info
        })

    return {
        "curso": "Excel Inovador Express — Matheus do Excel",
        "especialista": "Matheus do Excel",
        "canal_id": varredura.get("canal_id", 3995640186),
        "inicio_data": inicio_dt.strftime("%d/%m/%Y"),
        "inicio_hora": inicio_dt.strftime("%H:%M:%S"),
        "decorrido_str": decorrido_str,
        "previsao_termino": previsao_str,
        "restante_str": restante_str,
        "ritmo_medio_min": ritmo_medio_min,
        "num_concluidos": num_concluidos,
        "total_aulas": total_aulas,
        "progresso_pct": progresso_pct,
        "gb_concluido": round(gb_concluido, 2),
        "total_gb": total_gb,
        "horas_concluidas": round(horas_concluidas, 2),
        "total_horas": total_horas,
        "em_andamento": em_andamento,
        "modulos": modulos_list,
        "aulas": aulas_view
    }

HTML_TEMPLATE = """<!DOCTYPE html>
<html lang="pt-BR">
<head>
  <meta charset="UTF-8">
  <title>Dashboard em Tempo Real — Excel Inovador Express (Matheus do Excel)</title>
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <style>
    :root {
      --bg: #090d16;
      --card-bg: #111827;
      --border: #1f2937;
      --text: #f3f4f6;
      --text-muted: #9ca3af;
      --primary: #10b981;
      --primary-glow: rgba(16, 185, 129, 0.2);
      --accent: #059669;
      --active-pulse: #3b82f6;
    }
    * { box-sizing: border-box; margin: 0; padding: 0; font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, Helvetica, Arial, sans-serif; }
    body { background-color: var(--bg); color: var(--text); padding: 24px; font-size: 14px; }
    .header { display: flex; justify-content: space-between; align-items: center; border-bottom: 1px solid var(--border); padding-bottom: 16px; margin-bottom: 24px; }
    .title-area h1 { font-size: 24px; font-weight: 700; color: #fff; display: flex; align-items: center; gap: 10px; }
    .title-area p { color: var(--text-muted); margin-top: 4px; font-size: 13px; }
    .badge-live { background: #064e3b; color: #34d399; border: 1px solid #059669; padding: 4px 10px; border-radius: 999px; font-weight: 600; font-size: 12px; display: inline-flex; align-items: center; gap: 6px; }
    .badge-live::before { content: ""; width: 8px; height: 8px; background: #34d399; border-radius: 50%; display: inline-block; animation: pulse 1.5s infinite; }
    @keyframes pulse { 0% { opacity: 1; transform: scale(1); } 50% { opacity: 0.3; transform: scale(1.3); } 100% { opacity: 1; transform: scale(1); } }
    
    .grid-kpis { display: grid; grid-template-columns: repeat(auto-fit, minmax(220px, 1fr)); gap: 16px; margin-bottom: 24px; }
    .card-kpi { background: var(--card-bg); border: 1px solid var(--border); border-radius: 12px; padding: 18px; }
    .card-kpi .label { font-size: 12px; color: var(--text-muted); text-transform: uppercase; font-weight: 600; letter-spacing: 0.5px; }
    .card-kpi .value { font-size: 26px; font-weight: 700; color: #fff; margin-top: 8px; }
    .card-kpi .sub { font-size: 12px; color: var(--text-muted); margin-top: 4px; }

    .card-main { background: var(--card-bg); border: 1px solid var(--border); border-radius: 12px; padding: 20px; margin-bottom: 24px; }
    .card-header { display: flex; justify-content: space-between; align-items: center; margin-bottom: 16px; }
    .card-title { font-size: 16px; font-weight: 600; color: #fff; }

    .progress-bar-container { width: 100%; height: 16px; background: #1f2937; border-radius: 8px; overflow: hidden; margin: 12px 0 8px; }
    .progress-bar { height: 100%; background: linear-gradient(90deg, #10b981, #34d399); transition: width 0.4s ease; }

    .active-banner { background: #1e1b4b; border: 1px solid #4338ca; border-radius: 10px; padding: 16px; margin-bottom: 24px; display: flex; justify-content: space-between; align-items: center; }
    .active-banner.inactive { background: #18181b; border-color: #27272a; }
    .active-info h3 { font-size: 15px; font-weight: 600; color: #a5b4fc; }
    .active-info p { font-size: 13px; color: var(--text-muted); margin-top: 4px; }
    .active-stage { font-size: 13px; font-weight: 700; color: #6ee7b7; background: #064e3b; padding: 6px 12px; border-radius: 6px; }

    .modules-grid { display: grid; grid-template-columns: repeat(auto-fill, minmax(320px, 1fr)); gap: 12px; }
    .module-item { background: #0d131f; border: 1px solid #1f2937; border-radius: 8px; padding: 12px; }
    .module-item .m-title { font-size: 13px; font-weight: 600; color: #e5e7eb; white-space: nowrap; overflow: hidden; text-overflow: ellipsis; }
    .module-item .m-meta { font-size: 12px; color: var(--text-muted); display: flex; justify-content: space-between; margin-top: 6px; }
    .module-bar { width: 100%; height: 6px; background: #1f2937; border-radius: 3px; overflow: hidden; margin-top: 8px; }
    .module-bar-fill { height: 100%; background: #10b981; }

    table { width: 100%; border-collapse: collapse; margin-top: 12px; font-size: 13px; }
    th { text-align: left; padding: 10px; color: var(--text-muted); border-bottom: 1px solid var(--border); font-size: 11px; text-transform: uppercase; }
    td { padding: 10px; border-bottom: 1px solid #172033; color: #d1d5db; }
    tr.concluido td { color: #9ca3af; }
    tr.ativo { background: rgba(59, 130, 246, 0.1); }
    tr.ativo td { color: #93c5fd; font-weight: 600; }
    .status-pill { display: inline-block; padding: 2px 8px; border-radius: 999px; font-size: 11px; font-weight: 600; }
    .pill-concluido { background: #064e3b; color: #34d399; }
    .pill-ativo { background: #1e3a8a; color: #93c5fd; animation: pulse 1.5s infinite; }
    .pill-fila { background: #27272a; color: #a1a1aa; }

    .footer { text-align: center; margin-top: 32px; color: var(--text-muted); font-size: 12px; }
  </style>
</head>
<body>
  <div class="header">
    <div class="title-area">
      <h1>📊 Excel Inovador Express — Painel em Tempo Real</h1>
      <p>Especialista: <strong>Matheus do Excel</strong> | Aceleração: <strong>Apple Silicon Metal M1</strong> | Custo: <strong>R$ 0,00 e 0 tokens de IA</strong></p>
    </div>
    <div>
      <span class="badge-live">Ao Vivo (2s)</span>
    </div>
  </div>

  <div class="active-banner" id="activeBanner">
    <div class="active-info">
      <h3 id="activeTitle">Carregando status do pipeline...</h3>
      <p id="activeSub">Aguardando dados de processamento...</p>
    </div>
    <div class="active-stage" id="activeStage">Iniciando</div>
  </div>

  <div class="grid-kpis">
    <div class="card-kpi">
      <div class="label">Progresso Geral</div>
      <div class="value" id="kpiProgresso">0.0%</div>
      <div class="sub" id="kpiAulas">0 de 196 aulas</div>
    </div>
    <div class="card-kpi">
      <div class="label">Tempo Decorrido</div>
      <div class="value" id="kpiDecorrido">00m 00s</div>
      <div class="sub" id="kpiInicio">Início: --:--:--</div>
    </div>
    <div class="card-kpi">
      <div class="label">Previsão Término (ETA)</div>
      <div class="value" id="kpiPrevisao">--:--</div>
      <div class="sub" id="kpiRestante">Tempo restante: --</div>
    </div>
    <div class="card-kpi">
      <div class="label">Carga Horária</div>
      <div class="value" id="kpiHoras">0.0h / 17.4h</div>
      <div class="sub" id="kpiGb">0.0 GB de 10.9 GB</div>
    </div>
  </div>

  <div class="card-main">
    <div class="card-header">
      <span class="card-title">Barra Global de Conclusão</span>
      <span style="font-weight:700; color:#10b981;" id="barPct">0.0%</span>
    </div>
    <div class="progress-bar-container">
      <div class="progress-bar" id="progressBar" style="width: 0%;"></div>
    </div>
    <div style="display:flex; justify-content:space-between; font-size:12px; color:var(--text-muted); margin-top:4px;">
      <span>0 aulas</span>
      <span id="barText">0 de 196 aulas</span>
      <span>196 aulas</span>
    </div>
  </div>

  <div class="card-main">
    <div class="card-header">
      <span class="card-title">Progresso Individual dos 24 Módulos</span>
      <span style="font-size:12px; color:var(--text-muted);">Atualização dinâmica a cada 2s</span>
    </div>
    <div class="modules-grid" id="modulesGrid"></div>
  </div>

  <div class="card-main">
    <div class="card-header">
      <span class="card-title">Grade Curricular e Histórico de Conclusão</span>
      <span style="font-size:12px; color:var(--text-muted);">Sincronização atômica contínua no GitHub</span>
    </div>
    <div style="max-height: 480px; overflow-y: auto;">
      <table>
        <thead>
          <tr>
            <th>Tag</th>
            <th>Aula / Título</th>
            <th>Módulo</th>
            <th>Duração</th>
            <th>Tamanho</th>
            <th>Início</th>
            <th>Término</th>
            <th>Duração</th>
            <th>Status</th>
          </tr>
        </thead>
        <tbody id="aulasTable"></tbody>
      </table>
    </div>
  </div>

  <div class="footer">
    Segundo Cérebro MP7 &copy; 2026 — Transcrição Universal Whisper Metal M1 (Apple Silicon) — Zero Tokens de IA
  </div>

  <script>
    async function updateDashboard() {
      try {
        const res = await fetch('/api/status');
        if (!res.ok) return;
        const data = await res.json();

        // KPIs
        document.getElementById('kpiProgresso').textContent = data.progresso_pct + '%';
        document.getElementById('kpiAulas').textContent = `${data.num_concluidos} de ${data.total_aulas} aulas concluídas`;
        document.getElementById('kpiDecorrido').textContent = data.decorrido_str;
        document.getElementById('kpiInicio').textContent = `Início: ${data.inicio_data} às ${data.inicio_hora}`;
        document.getElementById('kpiPrevisao').textContent = data.previsao_termino;
        document.getElementById('kpiRestante').textContent = `Restante: ${data.restante_str} (ritmo ~${data.ritmo_medio_min}m/aula)`;
        document.getElementById('kpiHoras').textContent = `${data.horas_concluidas}h / ${data.total_horas}h`;
        document.getElementById('kpiGb').textContent = `${data.gb_concluido} GB de ${data.total_gb} GB`;

        // Barra de progresso
        document.getElementById('progressBar').style.width = data.progresso_pct + '%';
        document.getElementById('barPct').textContent = data.progresso_pct + '%';
        document.getElementById('barText').textContent = `${data.num_concluidos} de ${data.total_aulas} aulas`;

        // Banner ativo
        const banner = document.getElementById('activeBanner');
        if (data.em_andamento) {
          banner.className = 'active-banner';
          document.getElementById('activeTitle').textContent = `⚡ Processando Agora: ${data.em_andamento.tag} — ${data.em_andamento.titulo}`;
          document.getElementById('activeSub').textContent = `Módulo: ${data.em_andamento.modulo} | Tamanho: ${data.em_andamento.size_mb} MB | Duração: ${data.em_andamento.duration_min} min`;
          document.getElementById('activeStage').textContent = data.em_andamento.etapa || 'Processando';
        } else if (data.num_concluidos >= data.total_aulas) {
          banner.className = 'active-banner';
          document.getElementById('activeTitle').textContent = '🏁 Acervo 100% Concluído e Sincronizado no GitHub!';
          document.getElementById('activeSub').textContent = `Todas as ${data.total_aulas} aulas transcritas localmente com Whisper Metal Apple Silicon M1 (0 tokens de IA).`;
          document.getElementById('activeStage').textContent = '✅ Finalizado';
        } else {
          banner.className = 'active-banner inactive';
          document.getElementById('activeTitle').textContent = '⏳ Fila de Espera — Aguardando Próxima Aula';
          document.getElementById('activeSub').textContent = 'Motor aguardando download e extração...';
          document.getElementById('activeStage').textContent = 'Aguardando';
        }

        // Módulos
        const modGrid = document.getElementById('modulesGrid');
        modGrid.innerHTML = '';
        data.modulos.forEach(m => {
          const item = document.createElement('div');
          item.className = 'module-item';
          item.innerHTML = `
            <div class="m-title" title="${m.nome}">${m.nome}</div>
            <div class="m-meta">
              <span>${m.concluidos}/${m.total} aulas (${m.pct}%)</span>
              <span>${m.dur_min} min</span>
            </div>
            <div class="module-bar">
              <div class="module-bar-fill" style="width: ${m.pct}%;"></div>
            </div>
          `;
          modGrid.appendChild(item);
        });

        // Tabela de Aulas
        const tb = document.getElementById('aulasTable');
        tb.innerHTML = '';
        data.aulas.forEach(a => {
          const tr = document.createElement('tr');
          tr.className = a.status;
          const t = a.timing || {};
          const ini = t.inicio || '--';
          const fim = t.termino || '--';
          const dur_exec = t.duracao_str || '--';

          let pillClass = 'pill-fila';
          let statusText = 'Na Fila';
          if (a.status === 'concluido') {
            pillClass = 'pill-concluido';
            statusText = 'Concluído';
          } else if (a.status === 'ativo') {
            pillClass = 'pill-ativo';
            statusText = 'Ativo Agora';
          }

          tr.innerHTML = `
            <td><code>${a.tag}</code></td>
            <td><strong>${a.titulo}</strong></td>
            <td><small>${a.modulo}</small></td>
            <td>${a.dur_min} min</td>
            <td>${a.size_mb} MB</td>
            <td><code>${ini}</code></td>
            <td><code>${fim}</code></td>
            <td><code>${dur_exec}</code></td>
            <td><span class="status-pill ${pillClass}">${statusText}</span></td>
          `;
          tb.appendChild(tr);
        });

      } catch (e) {
        console.error('Erro ao atualizar dashboard:', e);
      }
    }

    updateDashboard();
    setInterval(updateDashboard, 2000);
  </script>
</body>
</html>
"""

class ThreadedHTTPServer(ThreadingMixIn, HTTPServer):
    daemon_threads = True

class DashboardHandler(BaseHTTPRequestHandler):
    def log_message(self, format, *args):
        return  # Silenciar logs http padrão

    def do_GET(self):
        if self.path == "/api/status":
            data = get_status_data()
            payload = json.dumps(data, ensure_ascii=False).encode("utf-8")
            self.send_response(200)
            self.send_header("Content-Type", "application/json; charset=utf-8")
            self.send_header("Access-Control-Allow-Origin", "*")
            self.send_header("Content-Length", str(len(payload)))
            self.end_headers()
            self.wfile.write(payload)
        else:
            payload = HTML_TEMPLATE.encode("utf-8")
            self.send_response(200)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.send_header("Content-Length", str(len(payload)))
            self.end_headers()
            self.wfile.write(payload)

def main():
    server = ThreadedHTTPServer(("0.0.0.0", PORT), DashboardHandler)
    print(f"🚀 Painel Web Excel Inovador Express ativo em http://localhost:{PORT}")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nServidor encerrado.")
        server.server_close()

if __name__ == "__main__":
    main()
