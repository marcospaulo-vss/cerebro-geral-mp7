// Falta 1 dia (08/11) com a programação dos 3 encontros e os 5 especialistas, no escuro do Instagram oficial. Pedido do Arthur e do Marcos Paulo em 08/11.
// Pessoas: recorte (Vision, recorta-pessoa.swift) do criativo oficial, mesmo ensaio: referencias/marca-pb/especialistas-recorte-hq.png. Logo: pb_cont_1_ig.jpg.
// a = agenda em caixas (ig_14); b = contagem grande e 3 colunas; c = linha do tempo com brilho laranja.
// Uso: node gera-arte-falta1-prog.js <pasta-de-saida>
const fs = require('fs'), path = require('path'), { execFileSync } = require('child_process');
const saida = process.argv[2];
const chrome = '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome';
const pess = path.resolve(__dirname, '../../../referencias/marca-pb/especialistas-recorte-hq.png');
const logo = path.resolve(__dirname, '../../copy/api/imagens/pb_cont_1_ig.jpg');
const D = [['09', 'NOV', 'SEGUNDA', 'Será que a sua família precisa de <span class="o">estruturação patrimonial</span>?', 'Sua família precisa de estruturação?'],
           ['10', 'NOV', 'TERÇA', 'Como evitar o <span class="o">inventário</span> e proteger o seu patrimônio', 'Como evitar o inventário'],
           ['11', 'NOV', 'QUARTA', 'A ferramenta que protege o seu patrimônio <span class="o">de vez</span>', 'A ferramenta que protege de vez']];
const css = `*{margin:0;padding:0;box-sizing:border-box}
html,body{width:1080px;height:1350px;overflow:hidden;font-family:Archivo,sans-serif;position:relative;color:#fff;background:#141414}
.abs{position:absolute}.c{left:0;width:1080px;text-align:center}.o{color:#EF7D00}
.w{font-stretch:125%;font-weight:900;text-transform:uppercase;letter-spacing:-2px;line-height:.92}
.logo{width:420px;height:105px;background:url(logo.jpg) -330px -85px/1080px 1350px;mix-blend-mode:lighten;filter:contrast(1.35) brightness(.92)}
.pess{background:url(pess.png) center top/100% auto no-repeat;-webkit-mask-image:linear-gradient(to bottom,#000 52%,transparent 82%),linear-gradient(to right,#000 86%,transparent 93%);-webkit-mask-composite:source-in}
.glow{border-radius:50%;background:radial-gradient(circle,rgba(239,125,0,.55) 0%,rgba(239,125,0,.18) 40%,transparent 70%)}
.btn{display:inline-block;background:#EF7D00;color:#141414;font-stretch:125%;font-weight:900;font-size:26px;letter-spacing:0;padding:20px 40px;border-radius:10px}
.lab{font-weight:800;font-size:19px;letter-spacing:3px;color:#9a9a9a}`;
const head = `<!doctype html><html><head><meta charset="utf-8"><link href="https://fonts.googleapis.com/css2?family=Archivo:wdth,wght@62..125,400..900&display=swap" rel="stylesheet"><style>${css}`;
const M = {
a: `${head}
.box{left:80px;width:120px;height:120px;border:3px solid #EF7D00;border-radius:12px;text-align:center}
.box b{display:block;margin-top:14px;font-stretch:125%;font-weight:900;font-size:52px;color:#EF7D00;line-height:1}
.box i{font-style:normal;font-weight:800;font-size:20px;letter-spacing:4px}
.t{left:232px;width:780px}.t p{margin-top:8px;font-weight:500;font-size:31px;line-height:1.18}
.fio{left:139px;width:3px;background:#EF7D00;opacity:.6}
</style></head><body>
<div class="abs glow" style="left:240px;top:60px;width:600px;height:600px"></div>
<div class="abs logo" style="left:330px;top:40px"></div>
<div class="abs pess" style="left:0;top:150px;width:1080px;height:600px"></div>
<div class="abs w" style="left:80px;top:610px;font-size:92px">FALTA <span class="o">1 DIA</span></div>
<div class="abs lab" style="left:82px;top:708px;color:#ddd">O QUE VAMOS VER EM CADA ENCONTRO</div>
${D.map((d, k) => `<div class="abs box" style="top:${760 + k * 150}px"><b>${d[0]}</b><i>${d[1]}</i></div>
<div class="abs t" style="top:${766 + k * 150}px"><div class="lab">ENCONTRO ${k + 1} <span class="o">|</span> ${d[2]}-FEIRA</div><p>${d[3]}</p></div>`).join('')}
<div class="abs fio" style="top:880px;height:30px"></div><div class="abs fio" style="top:1030px;height:30px"></div>
<div class="abs" style="left:80px;top:1256px;font-weight:800;font-size:18px;letter-spacing:2px">SEMPRE ÀS 19H30 <span class="o">·</span> AO VIVO NO YOUTUBE</div>
<div class="abs" style="left:690px;top:1236px"><span class="btn" style="white-space:nowrap;font-size:22px;padding:18px 30px">ATIVE O LEMBRETE</span></div>
</body></html>`,
b: `${head}
.col{top:1010px;width:300px;height:250px;border-top:4px solid #EF7D00;background:#1e1e1e;border-radius:0 0 12px 12px;padding:22px 22px}
.col .d{font-stretch:125%;font-weight:900;font-size:46px;color:#EF7D00;line-height:1}
.col .s{margin-top:6px;font-weight:800;font-size:18px;letter-spacing:3px;color:#9a9a9a}
.col p{margin-top:14px;font-weight:600;font-size:25px;line-height:1.2}
</style></head><body>
<div class="abs logo" style="left:330px;top:40px"></div>
<div class="abs c w" style="top:170px;font-size:60px">FALTA</div>
<div class="abs glow" style="left:240px;top:190px;width:600px;height:600px"></div>
<div class="abs pess" style="left:0;top:330px;width:1080px;height:600px"></div>
<div class="abs c w o" style="top:205px;font-size:150px;letter-spacing:-4px;text-shadow:0 6px 30px rgba(0,0,0,.6)">1 DIA</div>
<div class="abs c" style="top:900px;font-weight:600;font-size:32px;color:#eee">Amanhã começa o <b>Seminário Patrimônio Brasil</b></div>
<div class="abs c lab" style="top:955px;color:#bbb">TRÊS ENCONTROS · SEMPRE ÀS 19H30 · AO VIVO</div>
${D.map((d, k) => `<div class="abs col" style="left:${60 + k * 330}px"><div class="d">${d[0]}/11</div><div class="s">${d[2]}</div><p>${d[4]}</p></div>`).join('')}
<div class="abs c" style="top:1278px;font-weight:800;font-size:22px;letter-spacing:3px">👉 ATIVE O LEMBRETE NO YOUTUBE</div>
</body></html>`,
c: `${head}
.dot{left:93px;width:22px;height:22px;border-radius:50%;background:#EF7D00;box-shadow:0 0 0 6px rgba(239,125,0,.25)}
.lin{left:103px;top:870px;width:2px;height:300px;background:linear-gradient(#EF7D00,rgba(239,125,0,.2))}
.t{left:150px;width:860px}.t p{margin-top:6px;font-weight:600;font-size:30px;line-height:1.2}
.pill{display:inline-block;background:#DE4438;color:#fff;font-weight:800;font-size:20px;letter-spacing:3px;padding:10px 22px;border-radius:999px}
</style></head><body>
<div class="abs glow" style="left:140px;top:-40px;width:800px;height:800px"></div>
<div class="abs pess" style="left:0;top:140px;width:1080px;height:520px;background-size:100% auto"></div>
<div class="abs logo" style="left:330px;top:24px"></div>
<div class="abs c" style="top:620px"><span class="pill">AMANHÃ · 19H30</span></div>
<div class="abs c w" style="top:680px;font-size:104px">FALTA <span class="o">1 DIA</span></div>
<div class="abs c" style="top:790px;font-weight:600;font-size:30px;color:#ddd">Veja o que vamos abordar em cada encontro</div>
<div class="abs lin"></div>
${D.map((d, k) => `<div class="abs dot" style="top:${872 + k * 128}px"></div><div class="abs t" style="top:${862 + k * 128}px"><div class="lab"><span class="o">${d[0]}/11</span> · ${d[2]}-FEIRA</div><p>${d[3]}</p></div>`).join('')}
<div class="abs c" style="top:1250px"><span class="btn">ATIVE O LEMBRETE</span></div>
</body></html>`};
fs.mkdirSync(saida, { recursive: true }); fs.copyFileSync(pess, path.join(saida, 'pess.png')); fs.copyFileSync(logo, path.join(saida, 'logo.jpg'));
for (const [k, html] of Object.entries(M)) {
  const id = `pb_falta1_prog_${k}_v2`, f = path.join(saida, id + '.html'); fs.writeFileSync(f, html);
  const o2 = path.join(saida, id + '@2x.png'), out = path.join(saida, id + '.jpg');
  execFileSync(chrome, ['--headless=new', '--disable-gpu', '--hide-scrollbars', '--window-size=1080,1350', '--force-device-scale-factor=2', '--virtual-time-budget=12000', '--screenshot=' + o2, 'file://' + f], { stdio: 'ignore' });
  execFileSync('sips', ['-s', 'format', 'jpeg', '-s', 'formatOptions', '93', '-z', '1350', '1080', o2, '--out', out], { stdio: 'ignore' });
  console.log(out);
}
