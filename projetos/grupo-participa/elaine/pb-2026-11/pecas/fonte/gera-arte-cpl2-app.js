// Fotos horizontais (1600 × 900) dos avisos do app do PB no CPL 2 (pedido do Marcos Paulo, 10/11 15h20: "coloque imagens de calculadora, fale mais sobre o evento").
// Calculadora à esquerda; à direita pílula, título, quem faz o encontro e o botão. Uso: node gera-arte-cpl2-app.js <saida>
const fs = require('fs'), path = require('path'), { execFileSync } = require('child_process');
const saida = process.argv[2];
const chrome = '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome';
const logo = path.resolve(__dirname, '../../copy/api/imagens/pb_cont_1_ig.jpg');
const css = `*{margin:0;padding:0;box-sizing:border-box}
html,body{width:1600px;height:900px;overflow:hidden;font-family:Archivo,sans-serif;position:relative;color:#fff;background:#141414}
.abs{position:absolute}.o{color:#EF7D00}
.logo{width:420px;height:105px;background:url(logo.jpg) -330px -85px/1080px 1350px;mix-blend-mode:lighten;filter:contrast(1.35) brightness(.92)}
.glow{border-radius:50%;background:radial-gradient(circle,rgba(239,125,0,.42) 0%,rgba(239,125,0,.12) 42%,transparent 70%)}
.calc{border-radius:40px;background:linear-gradient(160deg,#3a3a3a,#1d1d1d 60%);box-shadow:0 40px 80px rgba(0,0,0,.6),inset 0 2px 0 rgba(255,255,255,.12);padding:30px}
.visor{border-radius:18px;background:linear-gradient(180deg,#0f1a12,#0a120c);border:3px solid #2b2b2b;height:120px;display:flex;align-items:center;justify-content:flex-end;padding:0 26px;font-family:'Share Tech Mono',monospace;font-size:46px;color:#ff9a2e;text-shadow:0 0 18px rgba(255,140,0,.55);white-space:nowrap;overflow:hidden}
.keys{display:grid;grid-template-columns:repeat(4,1fr);gap:14px;margin-top:22px}
.k{height:62px;border-radius:16px;background:#2c2c2c;box-shadow:inset 0 -4px 0 rgba(0,0,0,.4);display:flex;align-items:center;justify-content:center;font-weight:700;font-size:30px;color:#ddd}
.k.op{background:#4a3520;color:#ffb35c}.k.eq{background:#EF7D00;color:#141414}
.pill{display:inline-block;background:#DE4438;color:#fff;font-weight:800;font-size:24px;letter-spacing:3px;padding:12px 26px;border-radius:999px}
.w{font-stretch:125%;font-weight:900;text-transform:uppercase;letter-spacing:-1px;line-height:1.02}
.linha{font-weight:600;font-size:30px;line-height:1.3;color:#e2e2e2}
.nomes{font-weight:800;font-size:20px;letter-spacing:2px;text-transform:uppercase;color:#bbb}
.cta{display:inline-block;background:#EF7D00;color:#141414;font-stretch:120%;font-weight:900;font-size:28px;padding:22px 36px;border-radius:12px}`;
const head = `<!doctype html><html><head><meta charset="utf-8"><link href="https://fonts.googleapis.com/css2?family=Archivo:wdth,wght@62..125,400..900&family=Share+Tech+Mono&display=swap" rel="stylesheet"><style>${css}</style></head><body>`;
const teclas = ['7','8','9','÷','4','5','6','×','1','2','3','−','0',',','%','='].map(t => `<div class="k${'÷×−%'.includes(t) ? ' op' : ''}${t === '=' ? ' eq' : ''}">${t}</div>`).join('');
const calc = (visor, rot) => `<div class="abs glow" style="left:-60px;top:90px;width:860px;height:860px"></div><div class="abs calc" style="left:150px;top:190px;width:430px;transform:rotate(${rot}deg)"><div class="visor">${visor}</div><div class="keys">${teclas}</div></div>`;
const lado = (pill, titulo, linha, cta) => `<div class="abs logo" style="left:1050px;top:30px"></div><div class="abs" style="left:700px;top:230px;width:840px;display:flex;flex-direction:column;gap:26px">
<div><span class="pill">${pill}</span></div><div class="w" style="font-size:66px">${titulo}</div><div class="linha">${linha}</div>
<div class="nomes">Com Elaine Montenegro · Bruno Couto · Rafael Maione</div><div><span class="cta">${cta}</span></div></div>`;
const A = {
  hoje: calc('R$ ???.???,??', -3) + lado('● HOJE · 19H30 · ENCONTRO 2', 'COMO EVITAR O <span class="o">INVENTÁRIO</span>', 'Ao vivo e gratuito no YouTube. Quem estiver ao vivo recebe a <b>calculadora do inventário</b>.', '🔔 ATIVE O LEMBRETE'),
  '1hora': calc('R$ ???.???,??', 3) + lado('⏳ FALTA 1 HORA · 19H30', 'QUE NÚMERO <span class="o">É ESSE</span>?', 'Daqui a pouco a gente revela, e a calculadora do inventário é liberada <b>só para quem estiver ao vivo</b>.', '🔔 ATIVE O LEMBRETE'),
  aovivo: calc('calculando...', -3) + lado('● AO VIVO AGORA', 'ESTAMOS <span class="o">AO VIVO</span>', 'Encontro 2 do Seminário Patrimônio Brasil. A calculadora do inventário sai <b>durante a live</b>.', '▶ ENTRE AGORA'),
};
fs.mkdirSync(saida, { recursive: true }); fs.copyFileSync(logo, path.join(saida, 'logo.jpg'));
for (const [k, corpo] of Object.entries(A)) {
  const id = `pb_cpl2_app_${k}`, f = path.join(saida, id + '.html'); fs.writeFileSync(f, head + corpo + '</body></html>');
  const o2 = path.join(saida, id + '@2x.png'), out = path.join(saida, id + '.jpg');
  execFileSync(chrome, ['--headless=new', '--disable-gpu', '--hide-scrollbars', '--window-size=1600,900', '--force-device-scale-factor=2', '--virtual-time-budget=12000', '--screenshot=' + o2, 'file://' + f], { stdio: 'ignore' });
  execFileSync('sips', ['-s', 'format', 'jpeg', '-s', 'formatOptions', '92', '-z', '900', '1600', o2, '--out', out], { stdio: 'ignore' });
  console.log(out);
}
