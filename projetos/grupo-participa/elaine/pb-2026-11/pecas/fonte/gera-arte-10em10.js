// Artes do "10 em 10" da CPL 1 (09/11, pedido do Marcos Paulo): durante a live, de 10 em 10 minutos, uma arte com quem está falando e o assunto
// daquele trecho (slides do Arthur: Âncora Deyse, Parte 1 Anthony, Parte 2 Juliano). Uma pessoa grande, pílula AO VIVO, título curto, botão.
// Mesmo padrão das artes v3 (rosto medido, degradê longo, fundo escuro). Uso: node gera-arte-10em10.js <saida>
const fs = require('fs'), path = require('path'), { execFileSync } = require('child_process');
const saida = process.argv[2];
const chrome = '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome';
const RP = path.resolve(__dirname, '../../../referencias/fotos/recortes-pb');
const logo = path.resolve(__dirname, '../../copy/api/imagens/pb_cont_1_ig.jpg');
const GENTE = { deyse: { f: 'deyse_engel.png', W: 799, H: 764, fx: 394, ft: 119, fh: 266, nome: 'Deyse Engel' },
  anthony: { f: 'anthony_sodre.png', W: 906, H: 779, fx: 408, ft: 127, fh: 283, nome: 'Anthony Sodré' },
  juliano: { f: 'juliano_santos.png', W: 1628, H: 2160, fx: 918, ft: 402, fh: 710, nome: 'Juliano Santos' } };
// hora, pessoa, título (html), linha de apoio
const A = [
  ['1940', 'anthony', 'SEU PATRIMÔNIO ESTÁ <span class="o">EXPOSTO</span>?', 'Faça agora o teste de 4 perguntas, ao vivo.'],
  ['1950', 'anthony', 'O QUE <span class="o">MUDOU</span> EM 2026', 'Aluguel, dividendos, lucro presumido e herança.'],
  ['2000', 'anthony', 'SEUS FILHOS RECEBEM <span class="o">TUDO</span>?', 'Ou uma parte fica com o governo?'],
  ['2010', 'juliano', 'QUEM TEM MAIS A PERDER, <span class="o">JAMAIS PERDEU</span>', 'O que as grandes famílias do Brasil fizeram.'],
  ['2020', 'juliano', '<span class="o">R$ 2,4 BILHÕES</span> EM IMPOSTO', 'O que o inventário custaria a uma das maiores famílias do país.'],
  ['2030', 'juliano', 'UM IMÓVEL. <span class="o">R$ 220 MIL</span> DE INVENTÁRIO', 'O caso real do Rafael, contado do começo ao fim.'],
  ['2040', 'juliano', '<span class="o">44%</span> DO PATRIMÔNIO PERDIDO', 'Veja como a conta do Rafael chegou a isso.'],
  ['2050', 'juliano', 'COM A REFORMA, <span class="o">57%</span> DE PERDA', 'O imposto sobre herança pode chegar a 21%.'],
  ['2100', 'juliano', 'TEM COMO <span class="o">EVITAR</span> O INVENTÁRIO', 'E é isso que estamos mostrando agora.'],
  ['2110', 'juliano', 'SEUS FILHOS SEGUEM DE ONDE <span class="o">VOCÊ PAROU</span>', 'Sem vender nada. Sem perder patrimônio.'],
  ['2120', 'deyse', 'ESTÁ ACABANDO: <span class="o">ÚLTIMOS MINUTOS</span>', 'E o que vem amanhã, na noite 2.'],
];
const css = `*{margin:0;padding:0;box-sizing:border-box}
html,body{width:1080px;height:1350px;overflow:hidden;font-family:Archivo,sans-serif;position:relative;color:#fff;background:#141414}
.abs{position:absolute}.o{color:#EF7D00}
.w{font-stretch:125%;font-weight:900;text-transform:uppercase;letter-spacing:-1px;line-height:1;text-align:center;max-width:960px}
.logo{width:420px;height:105px;background:url(logo.jpg) -330px -85px/1080px 1350px;mix-blend-mode:lighten;filter:contrast(1.35) brightness(.92)}
.glow{border-radius:50%;background:radial-gradient(circle,rgba(239,125,0,.5) 0%,rgba(239,125,0,.16) 40%,transparent 70%)}
.btn{display:inline-block;background:#EF7D00;color:#141414;font-stretch:125%;font-weight:900;font-size:30px;padding:24px 50px;border-radius:10px;white-space:nowrap}
.pill{display:inline-block;background:#DE4438;color:#fff;font-weight:800;font-size:22px;letter-spacing:3px;padding:11px 24px;border-radius:999px}
.tag{display:inline-block;border-left:5px solid #EF7D00;background:rgba(30,30,30,.92);padding:12px 22px;font-weight:700;font-size:26px}
.linha{font-weight:600;font-size:34px;line-height:1.25;text-align:center;color:#e8e8e8;max-width:880px}
.bloco{left:0;width:1080px;top:690px;height:470px;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:30px}`;
const head = `<!doctype html><html><head><meta charset="utf-8"><link href="https://fonts.googleapis.com/css2?family=Archivo:wdth,wght@62..125,400..900&display=swap" rel="stylesheet"><style>${css}</style></head><body>`;
fs.mkdirSync(saida, { recursive: true }); fs.copyFileSync(logo, path.join(saida, 'logo.jpg'));
for (const q of Object.values(GENTE)) fs.copyFileSync(path.join(RP, q.f), path.join(saida, q.f));
A.forEach(([h, p, tit, lin], i) => {
  const q = GENTE[p], FACE = 250, k = FACE / q.fh, x = i % 2 ? 640 : 440, Y0 = 170;
  const tam = tit.replace(/<[^>]+>/g, '').length > 26 ? 72 : 88;
  const html = `${head}<div class="abs glow" style="left:${x - 450}px;top:-40px;width:900px;height:900px"></div>
<div class="abs" style="left:0;top:0;width:1080px;height:720px;overflow:hidden"><img class="abs" src="${q.f}" style="left:${x - q.fx * k}px;top:${Y0 - q.ft * k}px;width:${q.W * k}px;height:${q.H * k}px;filter:contrast(1.04) saturate(.9);-webkit-mask-image:linear-gradient(to bottom,#000 55%,transparent 96%),linear-gradient(to right,transparent 0,#000 12%,#000 88%,transparent 100%);-webkit-mask-composite:source-in"></div>
<div class="abs" style="left:0;top:420px;width:1080px;height:420px;background:linear-gradient(to bottom,rgba(20,20,20,0) 0%,rgba(20,20,20,.6) 30%,rgba(20,20,20,.94) 55%,#141414 70%)"></div>
<div class="abs logo" style="left:330px;top:24px"></div>
<div class="abs tag" style="${i % 2 ? 'left:60px' : 'right:60px'};top:560px">FALANDO AGORA · <span class="o">${q.nome}</span></div>
<div class="abs bloco"><span class="pill">● AO VIVO AGORA · NOITE 1</span><div class="w" style="font-size:${tam}px">${tit}</div><div class="linha">${lin}</div></div>
<div class="abs" style="left:0;width:1080px;top:1190px;text-align:center"><span class="btn">ENTRE AGORA AO VIVO</span></div></body></html>`;
  const id = `pb_cpl1_10m_${h}`, f = path.join(saida, id + '.html'); fs.writeFileSync(f, html);
  const o2 = path.join(saida, id + '@2x.png'), out = path.join(saida, id + '.jpg');
  execFileSync(chrome, ['--headless=new', '--disable-gpu', '--hide-scrollbars', '--window-size=1080,1350', '--force-device-scale-factor=2', '--virtual-time-budget=12000', '--screenshot=' + o2, 'file://' + f], { stdio: 'ignore' });
  execFileSync('sips', ['-s', 'format', 'jpeg', '-s', 'formatOptions', '93', '-z', '1350', '1080', o2, '--out', out], { stdio: 'ignore' });
  console.log(out);
});
