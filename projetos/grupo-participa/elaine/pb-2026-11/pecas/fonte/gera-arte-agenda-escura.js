// Arte "Agenda da semana" do aquecimento do Patrimônio Brasil, no modelo escuro que o Marcos Paulo
// aprovou em 26/10 (referência do Método Perfeito): fundo escuro, serifa com destaque em laranja itálico,
// linha do tempo à esquerda, miniatura por live e, ao lado, dia, data, hora e tema.
// Cores e símbolo do Patrimônio Brasil (laranja #EF7D00). Não fala em grupo.
// Vertical 4:5 (1080x1350). Uso: node gera-arte-agenda-escura.js <pasta-de-saida> [hoje: 1 a 4] [proximas]
// proximas: só a live de hoje e as seguintes, maiores (pedido do Marcos Paulo, 02/11: tirar as que já passaram)
const fs = require('fs'), path = require('path'), { execFileSync } = require('child_process');
const [saida, hoje = '1', modo] = process.argv.slice(2);
const prox = modo === 'proximas';
const chrome = '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome';
const foto = path.resolve(__dirname, '../../../referencias/fotos/recortes/elaine_escritorio_escuro.png');
const id = 'pb_aq_agenda_escura_live' + hoje + (prox ? '_proximas' : '');

// [nº, dia da semana, data, chamada da miniatura (destaque em <em>), tema com a palavra-chave em <em>]
const lives = [
  ['1', 'SEGUNDA-FEIRA', '26/10', 'A <em>REELEIÇÃO</em><br>E O PATRIMÔNIO', 'Como a <em>reeleição</em> do presidente Lula vai afetar o patrimônio da sua família?'],
  ['2', 'QUARTA-FEIRA', '28/10', '<em>HERANÇA</em><br>SEM BRIGA', 'Como falar de <em>herança</em> com a família sem virar briga?'],
  ['3', 'SEGUNDA-FEIRA', '02/11', 'O TESTAMENTO<br><em>RESOLVE?</em>', 'Testamento, doação ou seguro de vida evitam o <em>inventário</em>?'],
  ['4', 'QUARTA-FEIRA', '04/11', 'A <em>REFORMA</em><br>E A HERANÇA', 'Como a <em>reforma tributária</em> muda o imposto que seus filhos vão pagar?'],
];

const simbolo = (w, h) => `<svg viewBox="19.5 11.58 81 96.42" width="${w}" height="${h}"><defs><linearGradient id="g${w}" x1="4" y1="60" x2="116" y2="60" gradientUnits="userSpaceOnUse">
<stop offset="0" stop-color="#BC3709"/><stop offset=".29" stop-color="#D65B04"/><stop offset=".75" stop-color="#EC7900"/><stop offset="1" stop-color="#EF7D00"/></linearGradient></defs>
<path d="M26 108 V48 L60 20 L94 48 V74 H46" fill="none" stroke="url(#g${w})" stroke-width="13" stroke-linejoin="miter" stroke-miterlimit="10"/></svg>`;
const relogio = `<svg width="30" height="30" viewBox="0 0 24 24" fill="none" stroke="#EF7D00" stroke-width="2.6" style="width:24px;height:24px"><circle cx="12" cy="12" r="9.5"/><path d="M12 6.5V12l3.5 2.5" stroke-linecap="round"/></svg>`;
const calendario = `<svg width="26" height="26" viewBox="0 0 24 24" fill="none" stroke="#C9B9A6" stroke-width="2"><rect x="3" y="5" width="18" height="16" rx="2"/><path d="M3 10h18M8 3v4M16 3v4"/></svg>`;

const linhas = lives.filter(([n]) => !prox || +n >= +hoje).map(([n, dia, data, chamada, tema]) => `
<div class="linha${n === hoje ? ' hoje' : ''}">
  <span class="ponto"></span>
  <div class="thumb">
    <div class="tt">${simbolo(18, 21)}<span>JORNAL PATRIMÔNIO BRASIL</span></div>
    <div class="td">${data} · 19:30</div>
    <div class="tn">LIVE ${n}</div>
    <div class="tc">${chamada}</div>
    ${n === hoje ? '<div class="tv">HOJE</div>' : ''}
  </div>
  <div class="info">
    <div class="dia">${dia}</div>
    <div class="data">${data}</div>
    <div class="hora">${relogio}<span>19H30</span></div>
    <div class="tema">${tema}</div>
  </div>
</div>`).join('');

const html = `<!doctype html><html><head><meta charset="utf-8">
<link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,500;0,600;1,700&family=Montserrat:wght@600;700;800;900&family=Courier+Prime:wght@700&display=swap" rel="stylesheet">
<style>
*{box-sizing:border-box;margin:0;padding:0}
:root{--l:#EF7D00;--creme:#F1E9DD;--bege:#C9B9A6;--fundo:#121110}
html,body{width:1080px;height:1350px;overflow:hidden;background:var(--fundo);color:var(--creme);font-family:'Montserrat',sans-serif;position:relative}
.foto{position:absolute;right:-120px;top:120px;height:1250px;opacity:.13;filter:grayscale(1)}
.vinheta{position:absolute;inset:0;background:radial-gradient(ellipse at 70% 40%,rgba(18,17,16,0) 0,rgba(18,17,16,.75) 60%,#121110 85%)}
.topo{position:absolute;left:50px;right:50px;top:44px;display:flex;justify-content:space-between;font-family:'Courier Prime',monospace;font-size:17px;letter-spacing:6px}
.topo .d{color:var(--bege)}
.fio{position:absolute;left:50px;right:50px;height:1px;background:rgba(241,233,221,.18)}
.h1{position:absolute;left:50px;top:104px;font-family:'Cormorant Garamond',serif;font-weight:500;font-size:112px;line-height:1;letter-spacing:-1px}
.h1 em{font-weight:700;font-style:italic;color:var(--l)}
.sub{position:absolute;left:52px;top:234px;display:flex;align-items:center;gap:16px;font-weight:800;font-size:21px;letter-spacing:2px;color:var(--bege)}
.trilho{position:absolute;left:38px;top:300px;width:4px;height:830px;background:var(--l);border-radius:2px}
.linhas{position:absolute;left:0;right:50px;top:296px;display:flex;flex-direction:column;gap:22px}
.linha{position:relative;display:flex;align-items:center;gap:34px;padding-left:62px;height:190px}
.ponto{position:absolute;left:27px;top:50%;margin-top:-13px;width:26px;height:26px;border-radius:50%;background:var(--fundo);border:4px solid var(--l)}
.linha.hoje .ponto{background:var(--l)}
.thumb{position:relative;flex:none;width:440px;height:190px;border:7px solid #EFE6D8;border-radius:4px;overflow:hidden;
  background:radial-gradient(circle at 78% 30%,rgba(239,125,0,.5) 0,rgba(239,125,0,.12) 38%,rgba(0,0,0,0) 62%),linear-gradient(160deg,#2A2420,#0E0D0C);
  box-shadow:0 18px 40px rgba(0,0,0,.6);transform:rotate(-1deg)}
.linha:nth-child(even) .thumb{transform:rotate(.8deg)}
.tt{position:absolute;left:16px;top:12px;display:flex;align-items:center;gap:8px;font-weight:800;font-size:12px;letter-spacing:1.5px;color:#fff}
.td{position:absolute;right:14px;top:13px;font-weight:700;font-size:12px;color:#fff}
.tn{position:absolute;left:16px;top:48px;font-weight:900;font-size:15px;letter-spacing:4px;color:var(--l)}
.tc{position:absolute;left:16px;top:74px;right:16px;font-weight:900;font-size:31px;line-height:1.02;color:#fff;text-transform:uppercase}
.tc em{font-style:normal;color:var(--l)}
.tv{position:absolute;right:14px;bottom:12px;background:var(--l);color:#fff;font-weight:900;font-size:16px;letter-spacing:2px;padding:5px 12px;border-radius:3px}
.info{flex:1}
.dia{font-weight:800;font-size:19px;letter-spacing:1.5px;color:#D9A77A}
.data{font-weight:900;font-size:58px;line-height:1;letter-spacing:-2px;color:var(--creme)}
.hora{display:flex;align-items:center;gap:12px;margin-top:2px;font-weight:900;font-size:26px;letter-spacing:3px;color:var(--l)}
.tema{margin-top:6px;font-family:"Cormorant Garamond",serif;font-weight:600;font-size:23px;line-height:1.12;color:var(--creme)}
.tema em{font-weight:700;font-style:italic;color:var(--l)}
.rodape{position:absolute;left:50px;right:50px;top:1180px;text-align:center}
.sem{font-weight:900;font-size:30px;letter-spacing:1px}
.sem span{color:var(--l)}
.sem2{margin-top:8px;font-family:'Courier Prime',monospace;font-size:16px;letter-spacing:6px;color:var(--bege)}
.marca{position:absolute;left:0;right:0;top:1270px;display:flex;justify-content:center;align-items:center;gap:12px;font-family:'Cormorant Garamond',serif;font-size:38px}
.marca em{font-weight:700;font-style:italic}
.marca i{font-style:normal;color:var(--l)}
${prox ? `.trilho{top:340px;height:760px}
.linhas{top:330px;gap:60px}
.linha{height:350px;gap:40px}
.thumb{width:500px;height:300px}
.tt{font-size:15px;left:22px;top:18px}.td{font-size:15px;top:19px;right:20px}
.tn{left:22px;top:78px;font-size:20px}
.tc{left:22px;top:116px;font-size:46px}
.tv{font-size:22px;padding:8px 16px;right:20px;bottom:18px}
.dia{font-size:23px}.data{font-size:86px}.hora{font-size:32px}
.tema{font-size:30px;margin-top:10px}` : ''}
</style></head><body>
<img class="foto" src="elaine.png">
<div class="vinheta"></div>
<div class="topo"><span>AGENDA · AQUECIMENTO</span><span class="d">PATRIMÔNIO BRASIL</span></div>
<div class="fio" style="top:84px"></div>
<div class="h1">Agenda das <em>lives</em></div>
<div class="sub">${calendario}<span>${prox ? 'PRÓXIMAS LIVES' : '26/10 A 04/11'} · AO VIVO NO YOUTUBE · HORÁRIO DE BRASÍLIA</span></div>
<div class="trilho"></div>
<div class="linhas">${linhas}</div>
<div class="fio" style="top:1158px"></div>
<div class="rodape"><div class="sem">SEMINÁRIO <span>·</span> 9, 10 E 11 DE NOVEMBRO <span>·</span> 19H30</div></div>
<div class="marca">${simbolo(30, 36)}<span>Patrimônio <em>Brasil</em><i>.</i></span></div>
</body></html>`;

fs.mkdirSync(saida, { recursive: true });
fs.copyFileSync(foto, path.join(saida, 'elaine.png'));
const f = path.resolve(saida, id + '.html');
fs.writeFileSync(f, html);
const out2x = path.join(saida, id + '@2x.png'), out = path.join(saida, id + '.jpg');
if (fs.existsSync(chrome)) {
  execFileSync(chrome, ['--headless=new', '--disable-gpu', '--hide-scrollbars', '--window-size=1080,1350',
    '--force-device-scale-factor=2', '--virtual-time-budget=12000', '--screenshot=' + out2x, 'file://' + f], { stdio: 'ignore' });
  execFileSync('sips', ['-s', 'format', 'jpeg', '-s', 'formatOptions', '88', '-z', '1350', '1080', out2x, '--out', out], { stdio: 'ignore' });
  console.log(out);
} else {  // fora do Mac (sessão na nuvem): Playwright
  (async () => {
    const b = await require('playwright').chromium.launch();
    const p = await b.newPage({ viewport: { width: 1080, height: 1350 } });
    await p.goto('file://' + f, { waitUntil: 'networkidle' }); await p.evaluate(() => document.fonts.ready);
    await p.screenshot({ path: out, type: 'jpeg', quality: 90 }); await b.close(); console.log(out);
  })();
}
