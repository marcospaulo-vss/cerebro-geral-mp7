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
  <title>Painel do Processo — Claude Code Architect (Bruno Bracaioli)</title>
  <style>
    :root {
      --bg: #0d1117;
      --card-bg: #161b22;
      --border: #30363d;
      --text: #c9d1d9;
      --text-bright: #f0f6fc;
      --accent: #58a6ff;
      --success: #238636;
      --warning: #d29922;
      --purple: #8957e5;
    }
    * { box-sizing: border-box; margin: 0; padding: 0; font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Helvetica, Arial, sans-serif; }
    body { background-color: var(--bg); color: var(--text); padding: 24px; }
    .container { max-width: 1200px; margin: 0 auto; }
    
    header { display: flex; justify-content: space-between; align-items: center; border-bottom: 1px solid var(--border); padding-bottom: 20px; margin-bottom: 24px; }
    .title-group h1 { font-size: 26px; color: var(--text-bright); display: flex; align-items: center; gap: 10px; }
    .badge { background: var(--purple); color: #fff; font-size: 12px; padding: 4px 10px; border-radius: 20px; font-weight: 600; }
    .subtitle { color: #8b949e; font-size: 14px; margin-top: 6px; }

    /* Stepper */
    .stepper { display: grid; grid-template-columns: repeat(4, 1fr); gap: 12px; margin-bottom: 24px; }
    .step-card { background: var(--card-bg); border: 1px solid var(--border); border-radius: 8px; padding: 16px; position: relative; }
    .step-card.done { border-color: var(--success); }
    .step-card.active { border-color: var(--accent); box-shadow: 0 0 12px rgba(88, 166, 255, 0.2); }
    .step-num { font-size: 12px; text-transform: uppercase; font-weight: 700; color: #8b949e; margin-bottom: 6px; }
    .step-card.done .step-num { color: #3fb950; }
    .step-card.active .step-num { color: var(--accent); }
    .step-title { font-size: 14px; font-weight: 600; color: var(--text-bright); }
    .step-desc { font-size: 12px; color: #8b949e; margin-top: 4px; }

    /* Stats Grid */
    .stats-grid { display: grid; grid-template-columns: repeat(4, 1fr); gap: 16px; margin-bottom: 24px; }
    .stat-card { background: var(--card-bg); border: 1px solid var(--border); border-radius: 8px; padding: 18px; }
    .stat-val { font-size: 28px; font-weight: 700; color: var(--text-bright); margin-top: 6px; }
    .stat-label { font-size: 13px; color: #8b949e; text-transform: uppercase; letter-spacing: 0.5px; }

    /* Progress bar */
    .progress-box { background: var(--card-bg); border: 1px solid var(--border); border-radius: 8px; padding: 20px; margin-bottom: 24px; }
    .bar-outer { background: #21262d; border-radius: 10px; height: 18px; overflow: hidden; margin-top: 10px; position: relative; }
    .bar-inner { background: linear-gradient(90deg, #238636, #2ea043); height: 100%; width: 0%; transition: width 0.4s ease; border-radius: 10px; }
    .bar-info { display: flex; justify-content: space-between; font-size: 13px; color: #8b949e; margin-top: 8px; }

    /* Current task */
    .current-task { background: #1f242c; border: 1px solid #388bfd; border-radius: 8px; padding: 18px; margin-bottom: 24px; display: flex; align-items: center; justify-content: space-between; }
    .current-info h3 { font-size: 16px; color: #58a6ff; margin-bottom: 4px; }
    .pulse-dot { width: 10px; height: 10px; background-color: #3fb950; border-radius: 50%; display: inline-block; animation: pulse 1.5s infinite; margin-right: 8px; }
    @keyframes pulse { 0% { transform: scale(0.95); box-shadow: 0 0 0 0 rgba(63, 185, 80, 0.7); } 70% { transform: scale(1); box-shadow: 0 0 0 8px rgba(63, 185, 80, 0); } 100% { transform: scale(0.95); box-shadow: 0 0 0 0 rgba(63, 185, 80, 0); } }

    /* Table */
    .table-card { background: var(--card-bg); border: 1px solid var(--border); border-radius: 8px; overflow: hidden; }
    .table-header { padding: 16px 20px; border-bottom: 1px solid var(--border); display: flex; justify-content: space-between; align-items: center; }
    table { width: 100%; border-collapse: collapse; text-align: left; font-size: 13px; }
    th { background: #21262d; color: #8b949e; padding: 12px 16px; font-weight: 600; text-transform: uppercase; font-size: 11px; }
    td { padding: 12px 16px; border-bottom: 1px solid var(--border); }
    tr:last-child td { border-bottom: none; }
    tr:hover { background: rgba(255, 255, 255, 0.02); }

    .status-chip { display: inline-flex; align-items: center; gap: 6px; padding: 3px 8px; border-radius: 12px; font-size: 11px; font-weight: 600; }
    .chip-done { background: rgba(35, 134, 54, 0.2); color: #3fb950; border: 1px solid rgba(35, 134, 54, 0.4); }
    .chip-active { background: rgba(88, 166, 255, 0.2); color: #58a6ff; border: 1px solid rgba(88, 166, 255, 0.4); }
    .chip-pending { background: rgba(139, 148, 158, 0.1); color: #8b949e; border: 1px solid rgba(139, 148, 158, 0.2); }
  </style>
</head>
<body>
  <div class="container">
    <header>
      <div class="title-group">
        <h1>🏗️ Claude Code Architect <span class="badge">Pipeline Turbo</span></h1>
        <div class="subtitle">Especialista: Bruno Bracaioli • Cérebro Geral MP7 • Transcrição Local Whisper Metal</div>
      </div>
      <div>
        <span id="liveIndicator"><span class="pulse-dot"></span> Monitorando em Tempo Real</span>
      </div>
    </header>

    <!-- Stepper -->
    <div class="stepper">
      <div class="step-card done">
        <div class="step-num">Etapa 1 • Concluído</div>
        <div class="step-title">Varredura & Catálogo</div>
        <div class="step-desc">50 aulas (41.5 GB, 47.7h) mapeadas</div>
      </div>
      <div class="step-card done">
        <div class="step-num">Etapa 2 • Concluído</div>
        <div class="step-title">Cérebro & Frameworks</div>
        <div class="step-desc">Ficha, 7 frameworks e notas criados</div>
      </div>
      <div class="step-card active">
        <div class="step-num">Etapa 3 • Em Execução</div>
        <div class="step-title">Download & Transcrição</div>
        <div class="step-desc">Stream local Whisper Metal</div>
      </div>
      <div class="step-card">
        <div class="step-num">Etapa 4 • Contínuo</div>
        <div class="step-title">Sincronização GitHub</div>
        <div class="step-desc">Auto-push incremental ao repo</div>
      </div>
    </div>

    <!-- Stats -->
    <div class="stats-grid">
      <div class="stat-card">
        <div class="stat-label">Aulas Concluídas</div>
        <div class="stat-val" id="statDone">0 / 50</div>
      </div>
      <div class="stat-card">
        <div class="stat-label">Volume Total</div>
        <div class="stat-val">41.54 GB</div>
      </div>
      <div class="stat-card">
        <div class="stat-label">Carga Horária</div>
        <div class="stat-val">47h 41min</div>
      </div>
      <div class="stat-card">
        <div class="stat-label">Tokens Gastos</div>
        <div class="stat-val" style="color: #3fb950;">0 tokens</div>
      </div>
    </div>

    <!-- Progress Bar -->
    <div class="progress-box">
      <div style="display:flex; justify-content:space-between; align-items:center;">
        <strong style="color:var(--text-bright);">Progresso Geral do Curso</strong>
        <strong id="pctText" style="color:#58a6ff;">0.0%</strong>
      </div>
      <div class="bar-outer">
        <div class="bar-inner" id="progressBar"></div>
      </div>
      <div class="bar-info">
        <span id="summaryText">Carregando informações...</span>
        <span>Destino: <code>cursos/claude-code-architect-bracaioli/transcricoes/</code></span>
      </div>
    </div>

    <!-- Current Task -->
    <div class="current-task" id="currentTaskBox">
      <div class="current-info">
        <h3 id="currentTitle"><span class="pulse-dot"></span> Pipeline Ativo: Aguardando Próxima Aula</h3>
        <p id="currentDesc" style="color:#8b949e; font-size:13px;">O motor de processamento está conectado ao canal Telegram.</p>
      </div>
      <div id="currentBadge" class="status-chip chip-active">PRONTO</div>
    </div>

    <!-- Table -->
    <div class="table-card">
      <div class="table-header">
        <strong style="color:var(--text-bright);">Grade Completa das 50 Aulas</strong>
        <span style="color:#8b949e; font-size:13px;" id="tableCount">50 aulas registradas</span>
      </div>
      <table>
        <thead>
          <tr>
            <th style="width: 50px;">#</th>
            <th style="width: 70px;">Tag</th>
            <th>Módulo</th>
            <th>Aula / Título</th>
            <th style="width: 90px;">Duração</th>
            <th style="width: 90px;">Tamanho</th>
            <th style="width: 140px;">Status</th>
          </tr>
        </thead>
        <tbody id="tableBody">
          <tr><td colspan="7" style="text-align:center; padding:20px; color:#8b949e;">Carregando aulas...</td></tr>
        </tbody>
      </table>
    </div>
  </div>

  <script>
    async function updateDashboard() {
      try {
        const res = await fetch('/api/status');
        const data = await res.json();
        
        const concluidos = (data.progresso && data.progresso.concluidos) || [];
        const emAndamento = data.progresso ? data.progresso.em_andamento : null;
        const aulas = (data.scan && data.scan.aulas) || [];
        const total = aulas.length || 50;
        
        // Stats
        document.getElementById('statDone').innerText = `${concluidos.length} / ${total}`;
        const pct = ((concluidos.length / total) * 100).toFixed(1);
        document.getElementById('pctText').innerText = `${pct}%`;
        document.getElementById('progressBar').style.width = `${pct}%`;
        document.getElementById('summaryText').innerText = `${concluidos.length} de ${total} aulas transcritas com sucesso`;
        
        // Current task
        if (emAndamento) {
          document.getElementById('currentTitle').innerHTML = `<span class="pulse-dot"></span> Processando: ${emAndamento.titulo || 'Aula'}`;
          document.getElementById('currentDesc').innerText = `Etapa: ${emAndamento.etapa || 'Download/Transcrição'} • Tamanho: ${emAndamento.size_mb || 0} MB • Duração: ${emAndamento.duration_min || 0} min`;
          document.getElementById('currentBadge').className = 'status-chip chip-active';
          document.getElementById('currentBadge').innerText = (emAndamento.etapa || 'EM ANDAMENTO').toUpperCase();
        } else if (concluidos.length === total && total > 0) {
          document.getElementById('currentTitle').innerText = '✅ Todas as 50 Aulas Transcritas com Sucesso!';
          document.getElementById('currentDesc').innerText = 'Acervo integral concluído e sincronizado com o cérebro de referência.';
          document.getElementById('currentBadge').className = 'status-chip chip-done';
          document.getElementById('currentBadge').innerText = 'CONCLUÍDO';
        }

        // Table
        if (aulas.length > 0) {
          let htmlRows = '';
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
            
            let statusBadge = '<span class="status-chip chip-pending">⏳ Na Fila</span>';
            if (isDone) {
              statusBadge = '<span class="status-chip chip-done">✅ Concluído</span>';
            } else if (isActive) {
              statusBadge = '<span class="status-chip chip-active">🔄 Em Execução</span>';
            }
            
            htmlRows += `<tr>
              <td>${idx+1}</td>
              <td><code>${tag}</code></td>
              <td><strong>${mod}</strong></td>
              <td>${cleanTitle}</td>
              <td>${a.duration_min} min</td>
              <td>${a.size_mb} MB</td>
              <td>${statusBadge}</td>
            </tr>`;
          });
          document.getElementById('tableBody').innerHTML = htmlRows;
        }
      } catch (err) {
        console.error('Erro ao atualizar status:', err);
      }
    }

    updateDashboard();
    setInterval(updateDashboard, 3000);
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
