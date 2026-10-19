import os
import json
from http.server import HTTPServer, BaseHTTPRequestHandler

PORT = 8877
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
PROGRESS_PATH = os.path.join(BASE_DIR, "cursos", "claude-code-architect-bracaioli", "progresso.json")
SCAN_PATH = os.path.join(BASE_DIR, "varredura_bracaioli.json")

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
                    
            payload = {
                "progresso": prog,
                "scan": scan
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
  <title>Dashboard Gráfico de Progresso — Claude Code Architect (Bruno Bracaioli)</title>
  <script src="https://cdn.jsdelivr.net/npm/chart.js"></script>
  <style>
    :root {
      --bg: #090d13;
      --card-bg: #121820;
      --card-hover: #17202c;
      --border: #222d3d;
      --text: #c5d1de;
      --text-bright: #ffffff;
      --accent: #38bdf8;
      --accent-glow: rgba(56, 189, 248, 0.25);
      --success: #10b981;
      --success-glow: rgba(16, 185, 129, 0.25);
      --warning: #f59e0b;
      --purple: #a855f7;
      --purple-glow: rgba(168, 85, 247, 0.25);
    }
    * { box-sizing: border-box; margin: 0; padding: 0; font-family: -apple-system, BlinkMacSystemFont, 'SF Pro Display', 'Segoe UI', Roboto, sans-serif; }
    body { background-color: var(--bg); color: var(--text); padding: 28px 20px; line-height: 1.5; }
    .container { max-width: 1280px; margin: 0 auto; }
    
    header { 
      display: flex; 
      justify-content: space-between; 
      align-items: center; 
      border-bottom: 1px solid var(--border); 
      padding-bottom: 24px; 
      margin-bottom: 28px; 
      flex-wrap: wrap;
      gap: 16px;
    }
    .title-group h1 { 
      font-size: 28px; 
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

    .live-pill {
      display: inline-flex;
      align-items: center;
      gap: 8px;
      background: rgba(16, 185, 129, 0.12);
      border: 1px solid rgba(16, 185, 129, 0.3);
      color: #34d399;
      padding: 6px 14px;
      border-radius: 30px;
      font-size: 13px;
      font-weight: 600;
    }
    .pulse-dot { 
      width: 10px; 
      height: 10px; 
      background-color: #10b981; 
      border-radius: 50%; 
      display: inline-block; 
      animation: pulse 1.6s infinite; 
    }
    @keyframes pulse { 
      0% { transform: scale(0.95); box-shadow: 0 0 0 0 rgba(16, 185, 129, 0.7); } 
      70% { transform: scale(1.15); box-shadow: 0 0 0 10px rgba(16, 185, 129, 0); } 
      100% { transform: scale(0.95); box-shadow: 0 0 0 0 rgba(16, 185, 129, 0); } 
    }

    /* Top Graphical Showcase */
    .showcase-grid {
      display: grid;
      grid-template-columns: 320px 1fr 1fr;
      gap: 20px;
      margin-bottom: 28px;
    }
    @media (max-width: 1000px) {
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
      position: relative;
      box-shadow: 0 8px 24px rgba(0, 0, 0, 0.3);
    }
    .gauge-wrapper {
      position: relative;
      width: 200px;
      height: 200px;
    }
    .gauge-svg {
      transform: rotate(-90deg);
      width: 200px;
      height: 200px;
    }
    .gauge-bg {
      fill: none;
      stroke: #1f2a38;
      stroke-width: 16;
    }
    .gauge-fill {
      fill: none;
      stroke: url(#gaugeGradient);
      stroke-width: 16;
      stroke-linecap: round;
      stroke-dasharray: 565.48;
      stroke-dashoffset: 565.48;
      transition: stroke-dashoffset 0.8s cubic-bezier(0.4, 0, 0.2, 1);
    }
    .gauge-center-text {
      position: absolute;
      top: 50%;
      left: 50%;
      transform: translate(-50%, -50%);
      text-align: center;
    }
    .gauge-pct {
      font-size: 42px;
      font-weight: 800;
      color: var(--text-bright);
      line-height: 1;
      letter-spacing: -1px;
    }
    .gauge-sub {
      font-size: 13px;
      color: #8194a8;
      margin-top: 6px;
      font-weight: 500;
    }
    .gauge-footer {
      margin-top: 16px;
      font-size: 13px;
      color: #94a3b8;
      text-align: center;
    }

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
    .panel-header h3 {
      font-size: 15px;
      font-weight: 600;
      color: var(--text-bright);
      display: flex;
      align-items: center;
      gap: 8px;
    }
    .chart-container {
      position: relative;
      flex: 1;
      min-height: 180px;
    }

    /* Metric bars */
    .metric-row {
      margin-bottom: 16px;
    }
    .metric-header {
      display: flex;
      justify-content: space-between;
      font-size: 13px;
      margin-bottom: 6px;
    }
    .metric-bar-outer {
      background: #1e293b;
      height: 12px;
      border-radius: 6px;
      overflow: hidden;
      position: relative;
    }
    .metric-bar-inner {
      height: 100%;
      border-radius: 6px;
      transition: width 0.6s ease;
    }

    /* Active Task Card */
    .active-task-banner {
      background: linear-gradient(135deg, rgba(56, 189, 248, 0.12), rgba(168, 85, 247, 0.12));
      border: 1px solid rgba(56, 189, 248, 0.35);
      border-radius: 16px;
      padding: 20px 24px;
      margin-bottom: 28px;
      display: flex;
      align-items: center;
      justify-content: space-between;
      flex-wrap: wrap;
      gap: 16px;
      box-shadow: 0 4px 20px rgba(56, 189, 248, 0.1);
    }
    .task-title {
      font-size: 18px;
      font-weight: 700;
      color: #ffffff;
      display: flex;
      align-items: center;
      gap: 10px;
    }
    .task-meta {
      font-size: 14px;
      color: #94a3b8;
      margin-top: 4px;
    }
    .status-badge {
      display: inline-flex;
      align-items: center;
      gap: 8px;
      padding: 8px 16px;
      border-radius: 30px;
      font-size: 13px;
      font-weight: 700;
      text-transform: uppercase;
      letter-spacing: 0.5px;
    }
    .badge-running {
      background: rgba(56, 189, 248, 0.2);
      border: 1px solid #38bdf8;
      color: #38bdf8;
    }
    .badge-done {
      background: rgba(16, 185, 129, 0.2);
      border: 1px solid #10b981;
      color: #34d399;
    }

    /* Modules Section with Visual % Bars */
    .modules-section {
      margin-bottom: 28px;
    }
    .section-title {
      font-size: 18px;
      font-weight: 700;
      color: var(--text-bright);
      margin-bottom: 16px;
      display: flex;
      align-items: center;
      gap: 10px;
    }
    .modules-grid {
      display: grid;
      grid-template-columns: repeat(auto-fill, minmax(380px, 1fr));
      gap: 16px;
    }
    .module-card {
      background: var(--card-bg);
      border: 1px solid var(--border);
      border-radius: 12px;
      padding: 18px;
      transition: all 0.2s ease;
    }
    .module-card:hover {
      border-color: #3b82f6;
      background: var(--card-hover);
    }
    .mod-top {
      display: flex;
      justify-content: space-between;
      align-items: center;
      margin-bottom: 10px;
    }
    .mod-name {
      font-size: 14px;
      font-weight: 700;
      color: var(--text-bright);
    }
    .mod-pct {
      font-size: 16px;
      font-weight: 800;
      color: var(--accent);
    }
    .mod-bar-outer {
      background: #1e293b;
      height: 10px;
      border-radius: 5px;
      overflow: hidden;
      margin-bottom: 8px;
    }
    .mod-bar-inner {
      height: 100%;
      border-radius: 5px;
      transition: width 0.6s cubic-bezier(0.4, 0, 0.2, 1);
    }
    .mod-bottom {
      display: flex;
      justify-content: space-between;
      font-size: 12px;
      color: #8194a8;
    }

    /* Table */
    .table-card {
      background: var(--card-bg);
      border: 1px solid var(--border);
      border-radius: 16px;
      overflow: hidden;
      box-shadow: 0 8px 24px rgba(0, 0, 0, 0.3);
    }
    .table-top {
      padding: 18px 24px;
      border-bottom: 1px solid var(--border);
      display: flex;
      justify-content: space-between;
      align-items: center;
    }
    table {
      width: 100%;
      border-collapse: collapse;
      text-align: left;
      font-size: 13px;
    }
    th {
      background: #17212d;
      color: #8194a8;
      padding: 14px 18px;
      font-weight: 600;
      text-transform: uppercase;
      font-size: 11px;
      letter-spacing: 0.5px;
    }
    td {
      padding: 14px 18px;
      border-bottom: 1px solid var(--border);
    }
    tr:last-child td { border-bottom: none; }
    tr:hover { background: rgba(255, 255, 255, 0.02); }

    .chip-done { background: rgba(16, 185, 129, 0.15); color: #34d399; border: 1px solid rgba(16, 185, 129, 0.3); padding: 4px 10px; border-radius: 20px; font-weight: 700; font-size: 11px; display: inline-flex; align-items: center; gap: 4px; }
    .chip-active { background: rgba(56, 189, 248, 0.15); color: #38bdf8; border: 1px solid rgba(56, 189, 248, 0.3); padding: 4px 10px; border-radius: 20px; font-weight: 700; font-size: 11px; display: inline-flex; align-items: center; gap: 4px; }
    .chip-queue { background: rgba(148, 163, 184, 0.1); color: #94a3b8; border: 1px solid rgba(148, 163, 184, 0.2); padding: 4px 10px; border-radius: 20px; font-weight: 600; font-size: 11px; display: inline-flex; align-items: center; gap: 4px; }
  </style>
</head>
<body>
  <div class="container">
    <header>
      <div class="title-group">
        <h1>📊 Dashboard Gráfico do Processo <span class="badge">Tempo Real</span></h1>
        <div class="subtitle">Curso: <strong>Claude Code Architect — Bruno Bracaioli</strong> • Motor Local Whisper Metal • Git Sync Ativo</div>
      </div>
      <div>
        <div class="live-pill">
          <span class="pulse-dot"></span> Transcrição Ativa no Mac
        </div>
      </div>
    </header>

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
        <div class="gauge-footer" id="gaugeFooter">
          Progresso Global do Acervo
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

    <!-- Active Task Banner -->
    <div class="active-task-banner" id="activeTaskBanner">
      <div>
        <div class="task-title" id="activeTitle">
          <span class="pulse-dot"></span> Pipeline Ativo: Processando Transcrição
        </div>
        <div class="task-meta" id="activeMeta">
          Aguardando próximo bloco de execução...
        </div>
      </div>
      <div>
        <span class="status-badge badge-running" id="activeBadge">EM ANDAMENTO</span>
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

    <!-- Detailed Lessons Table -->
    <div class="table-card">
      <div class="table-top">
        <strong style="color:var(--text-bright); font-size:16px;">📑 Grade Geral de Aulas & Transcrições</strong>
        <span style="color:#8194a8; font-size:13px;" id="tableCounterText">Atualizando a cada 3s...</span>
      </div>
      <table>
        <thead>
          <tr>
            <th style="width: 50px;">#</th>
            <th style="width: 80px;">Tag</th>
            <th>Módulo</th>
            <th>Título da Aula</th>
            <th style="width: 90px;">Duração</th>
            <th style="width: 90px;">Tamanho</th>
            <th style="width: 140px;">Status</th>
          </tr>
        </thead>
        <tbody id="tableBody">
          <tr><td colspan="7" style="text-align:center; padding:30px; color:#8194a8;">Carregando status das aulas...</td></tr>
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
        
        // 1. Porcentagem Geral
        const pctGeral = ((concluidos.length / total) * 100).toFixed(1);
        document.getElementById('gaugePct').innerText = `${pctGeral}%`;
        document.getElementById('gaugeFraction').innerText = `${concluidos.length} de ${total} aulas`;

        // SVG Radial Gauge Animation (circunferência = 2 * PI * 90 ≈ 565.48)
        const circumference = 565.48;
        const offset = circumference - (pctGeral / 100) * circumference;
        document.getElementById('radialCircle').style.strokeDashoffset = offset;

        // 2. Horas e Dados %
        let secConcluidos = 0;
        let bytesConcluidos = 0;
        let totalSec = 0;
        let totalBytes = 0;

        // Agrupamento por módulo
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

        // 3. Atualizar Donut Chart
        if (donutChartInstance) {
          const numActive = emAndamento ? 1 : 0;
          const numPending = Math.max(0, total - concluidos.length - numActive);
          donutChartInstance.data.datasets[0].data = [concluidos.length, numActive, numPending];
          donutChartInstance.update();
        }

        // 4. Banner Ativo
        if (emAndamento) {
          document.getElementById('activeTitle').innerHTML = `<span class="pulse-dot"></span> [${emAndamento.tag || 'Aula'}] ${emAndamento.titulo}`;
          document.getElementById('activeMeta').innerText = `Módulo: ${emAndamento.modulo || 'Geral'} • Etapa: ${emAndamento.etapa || 'Processando'} • Tamanho: ${emAndamento.size_mb || 0} MB • Duração: ${emAndamento.duration_min || 0} min`;
          document.getElementById('activeBadge').className = 'status-badge badge-running';
          document.getElementById('activeBadge').innerText = (emAndamento.etapa || 'EM ANDAMENTO').toUpperCase();
        } else if (concluidos.length === total && total > 0) {
          document.getElementById('activeTitle').innerText = '🎉 Acervo Completo! 100% das 50 Aulas Transcritas';
          document.getElementById('activeMeta').innerText = 'Todas as transcrições estão gravadas e sincronizadas no GitHub.';
          document.getElementById('activeBadge').className = 'status-badge badge-done';
          document.getElementById('activeBadge').innerText = 'CONCLUÍDO (100%)';
        }

        // 5. Renderizar Módulos com % Visual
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

        // 6. Tabela Detalhada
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

            let badge = '<span class="chip-queue">⏳ Na Fila</span>';
            if (isDone) {
              badge = '<span class="chip-done">✅ 100% Concluído</span>';
            } else if (isActive) {
              badge = '<span class="chip-active">🔄 Transcrevendo</span>';
            }

            rows += `
              <tr>
                <td>${idx + 1}</td>
                <td><code style="color:#a855f7; font-weight:700;">${tag}</code></td>
                <td><strong>${mod}</strong></td>
                <td>${cleanTitle}</td>
                <td>${a.duration_min} min</td>
                <td>${a.size_mb} MB</td>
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
      setInterval(updateDashboard, 3000);
    });
  </script>
</body>
</html>
"""
        self.wfile.write(html.encode("utf-8"))

def run_server():
    server = HTTPServer(("0.0.0.0", PORT), DashboardHandler)
    print(f"🚀 Painel do Processo ativo em: http://localhost:{PORT}")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nPainel encerrado.")

if __name__ == "__main__":
    run_server()
