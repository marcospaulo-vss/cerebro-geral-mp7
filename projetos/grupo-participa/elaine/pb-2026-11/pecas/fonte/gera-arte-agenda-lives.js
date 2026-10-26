// Arte da semana de aquecimento do Patrimônio Brasil: agenda das 4 lives + o seminário.
// Mesma identidade de gera-arte-rec-grupo.js (página patrimoniobrasil.com.br): creme, laranja, Archivo.
// Não fala em grupo: serve ao primeiro toque, cujo botão leva ao grupo de cada público.
// Vertical 4:5 (1080x1350). Uso: node gera-arte-agenda-lives.js <pasta-de-saida> [hoje: 1 a 4]
const fs = require('fs'), path = require('path'), { execFileSync } = require('child_process');
const [saida, hoje = '1'] = process.argv.slice(2);
const chrome = '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome';
const id = 'pb_aq_agenda_live' + hoje;

const lives = [
  ['1', 'SEG', '26/10', 'Como a reeleição do presidente Lula vai afetar o patrimônio da sua família?'],
  ['2', 'QUA', '28/10', 'Como falar de herança com a família sem virar briga?'],
  ['3', 'SEG', '02/11', 'Testamento, doação ou seguro de vida evitam o inventário?'],
  ['4', 'QUA', '04/11', 'Como a reforma tributária muda o imposto que seus filhos vão pagar?'],
];

const simbolo = `<svg viewBox="19.5 11.58 81 96.42" width="54" height="64"><defs><linearGradient id="g" x1="4" y1="60" x2="116" y2="60" gradientUnits="userSpaceOnUse">
<stop offset="0" stop-color="#BC3709"/><stop offset=".29" stop-color="#D65B04"/><stop offset=".75" stop-color="#EC7900"/><stop offset="1" stop-color="#EF7D00"/></linearGradient></defs>
<path d="M26 108 V48 L60 20 L94 48 V74 H46" fill="none" stroke="url(#g)" stroke-width="13" stroke-linejoin="miter" stroke-miterlimit="10"/></svg>`;

const cards = lives.map(([n, dia, data, tema]) => `
<div class="card${n === hoje ? ' hoje' : ''}">
  <div class="dt"><b>${data}</b><span>${dia}</span></div>
  <div class="tx"><div class="n">LIVE ${n}${n === hoje ? '<i>HOJE</i>' : ''}</div><div class="tema">${tema}</div></div>
</div>`).join('');

const html = `<!doctype html><html><head><meta charset="utf-8">
<link href="https://fonts.googleapis.com/css2?family=Archivo:wght@400;500;600;700;800;900&display=swap" rel="stylesheet">
<style>
*{box-sizing:border-box;margin:0;padding:0}
:root{--l:#EF7D00;--le:#BC3709;--g:#1D1D1B;--creme:#FBF8F3}
html,body{width:1080px;height:1350px;overflow:hidden;font-family:'Archivo',sans-serif;background:var(--creme);color:var(--g);position:relative}
.linhas{position:absolute;inset:0}
.brilho{position:absolute;left:560px;top:-160px;width:700px;height:700px;border-radius:50%;
  background:radial-gradient(circle,rgba(239,125,0,.45) 0%,rgba(249,180,117,.28) 38%,rgba(251,248,243,0) 70%)}
.marca{position:absolute;left:64px;top:56px;display:flex;align-items:center;gap:16px}
.marca .t1{font-weight:800;font-size:44px;letter-spacing:.5px;line-height:1}
.marca .t2{font-weight:600;font-size:22px;letter-spacing:21px;color:var(--l);margin-top:6px}
.k{position:absolute;left:64px;top:186px;font-weight:800;font-size:25px;letter-spacing:3px;color:var(--le)}
.h1{position:absolute;left:64px;top:226px;width:960px;font-weight:900;font-size:70px;line-height:1.02;letter-spacing:-2px}
.h1 em{font-style:normal;color:var(--l)}
.sub{position:absolute;left:64px;top:318px;font-size:29px;font-weight:500}
.sub b{font-weight:800}
.cards{position:absolute;left:64px;right:64px;top:392px;display:flex;flex-direction:column;gap:22px}
.card{display:flex;align-items:stretch;border-radius:22px;background:#fff;border:2px solid #EADFCF;overflow:hidden;min-height:150px}
.card .dt{flex:none;width:150px;background:#F3EADC;display:flex;flex-direction:column;align-items:center;justify-content:center}
.card .dt b{font-weight:900;font-size:40px;letter-spacing:-1px}
.card .dt span{font-weight:800;font-size:22px;letter-spacing:3px;color:var(--le)}
.card .tx{padding:18px 26px;display:flex;flex-direction:column;justify-content:center;gap:6px}
.card .n{font-weight:800;font-size:22px;letter-spacing:3px;color:var(--l);display:flex;align-items:center;gap:12px}
.card .n i{font-style:normal;background:var(--l);color:#fff;border-radius:999px;padding:3px 12px;font-size:18px;letter-spacing:2px}
.card .tema{font-weight:700;font-size:29px;line-height:1.15}
.card.hoje{border-color:var(--l);box-shadow:0 10px 30px rgba(239,125,0,.25)}
.card.hoje .dt{background:linear-gradient(180deg,#FF8E1F,#E86F00);color:#fff}
.card.hoje .dt span{color:#fff}
.rodape{position:absolute;left:0;right:0;bottom:0;height:250px;background:#1D1D1B}
.sem{position:absolute;left:0;right:0;top:1118px;text-align:center;color:#fff;font-weight:800;font-size:30px;letter-spacing:1px}
.sem span{color:var(--l)}
.cta{position:absolute;left:120px;right:120px;top:1176px;text-align:center;border-radius:999px;padding:22px 20px;
  background:linear-gradient(180deg,#FF8E1F,#E86F00);color:#fff;font-weight:900;font-size:42px;letter-spacing:1px;
  box-shadow:0 12px 36px rgba(239,125,0,.5),inset 0 1px 0 rgba(255,255,255,.4)}
.toque{position:absolute;left:0;right:0;top:1296px;text-align:center;font-size:22px;color:rgba(255,255,255,.8)}
</style></head><body>
<svg class="linhas" width="1080" height="1350"><g fill="none" stroke="#EF7D00" stroke-width="4">
  <path d="M1080 150 H930 Q870 150 870 90 V0"/></g></svg>
<div class="brilho"></div>
<div class="marca">${simbolo}<div><div class="t1">PATRIMÔNIO</div><div class="t2">BRASIL</div></div></div>
<div class="k">SEMANA DE AQUECIMENTO · AO VIVO NO YOUTUBE</div>
<div class="h1">4 lives antes do <em>seminário</em></div>
<div class="sub">Sempre às <b>19h30</b> (horário de Brasília), em formato de jornal</div>
<div class="cards">${cards}</div>
<div class="rodape"></div>
<div class="sem">SEMINÁRIO <span>·</span> 9, 10 E 11 DE NOVEMBRO <span>·</span> 19H30</div>
<div class="cta">QUERO ASSISTIR</div>
<div class="toque">Toque em <b>Quero assistir</b> aqui embaixo ↓</div>
</body></html>`;

fs.mkdirSync(saida, { recursive: true });
const f = path.join(saida, id + '.html');
fs.writeFileSync(f, html);
const out2x = path.join(saida, id + '@2x.png'), out = path.join(saida, id + '.jpg');
execFileSync(chrome, ['--headless=new', '--disable-gpu', '--hide-scrollbars', '--window-size=1080,1350',
  '--force-device-scale-factor=2', '--virtual-time-budget=12000', '--screenshot=' + out2x, 'file://' + f], { stdio: 'ignore' });
execFileSync('sips', ['-s', 'format', 'jpeg', '-s', 'formatOptions', '88', '-z', '1350', '1080', out2x, '--out', out], { stdio: 'ignore' });
console.log(out);
