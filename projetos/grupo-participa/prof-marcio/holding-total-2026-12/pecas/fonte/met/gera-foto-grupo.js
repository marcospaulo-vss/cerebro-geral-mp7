// tipo: script · atualizado: 2026-12-08
// Foto do grupo exclusivo do Meteórico da base (Onda 3 HT34), no modelo aprovado do HT33 (fotoGrupoModelo de
// holding-total-2026-11/pecas/fonte/gera-arte-ht.js): Marcio recortado, data grande branca no meio, preto e laranja.
// Sem a logo do Holding Total (a tarefa proíbe citar o Holding Total antes de sexta 9h): no lugar, o título do grupo.
// Uso: node gera-foto-grupo.js → ../../artes/ht34_met_foto_grupo_v3.jpg
const fs = require('fs'), path = require('path'), { execFileSync } = require('child_process');
const FOTOS = __dirname, LOGO = '', OUT = path.resolve(__dirname, '../../artes');
const chrome = '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome';
const url = (f) => 'file://' + f;
const CSS = `
@import url('https://fonts.googleapis.com/css2?family=Montserrat:wght@400;500;600;700;800;900&family=Playfair+Display:ital,wght@1,800;1,900&display=block');
*{margin:0;padding:0;box-sizing:border-box}
html,body{width:1080px;height:1350px;background:#0A0A0B;overflow:hidden;font-family:Montserrat,sans-serif;color:#fff}
.o{color:#FE7413}
.ita{font-family:'Playfair Display',serif;font-style:italic;font-weight:900;color:#FE7413}
.btn{display:inline-block;background:#FE7413;color:#111;font-weight:800;font-size:38px;letter-spacing:.5px;padding:30px 64px;border-radius:999px;box-shadow:0 10px 40px rgba(254,116,19,.35)}
.kick{font-weight:600;font-size:30px;letter-spacing:9px;text-transform:uppercase;color:#e9e9e9}
.logo{height:72px}
`;
function fotoGrupoModelo(o) {
  const dots = (x, y, w, h) => `<div style="position:absolute;left:${x}px;top:${y}px;width:${w}px;height:${h}px;background-image:radial-gradient(rgba(254,116,19,.55) 2.2px,transparent 2.6px);background-size:26px 26px;-webkit-mask-image:linear-gradient(135deg,#000 20%,transparent 85%)"></div>`;
  return `<html><head><meta charset="utf-8"><style>${CSS}
  html,body{width:1080px;height:1080px;background:#0B0B0C}
  .glow{position:absolute;left:${o.glowX || 200}px;top:180px;width:760px;height:760px;border-radius:50%;background:radial-gradient(circle,rgba(254,116,19,.42) 0%,rgba(254,116,19,.12) 45%,transparent 70%)}
  .marcio{position:absolute;left:${o.x}px;top:${o.y}px;height:${o.h}px;filter:drop-shadow(0 20px 40px rgba(0,0,0,.6));-webkit-mask-image:linear-gradient(90deg,transparent 0,#000 16%,#000 88%,transparent 100%)}
  .base{position:absolute;left:0;right:0;bottom:0;height:260px;background:linear-gradient(180deg,transparent,#0B0B0C 80%)}
  .marca{position:absolute;right:${o.marcaR || 70}px;top:${o.marcaT || 200}px;text-align:center}
  .pill{display:inline-block;border:3px solid #FE7413;color:#fff;font-weight:700;font-size:24px;letter-spacing:8px;padding:6px 22px 6px 30px;border-radius:999px;margin-bottom:12px}
  .marca img{display:block;height:${o.logoH || 96}px;margin:0 auto}
  .data{position:absolute;left:0;right:0;top:${o.dataT}px;text-align:center;font-weight:900;font-size:${o.dataTam}px;line-height:1;letter-spacing:${o.ls ?? -6}px;color:#fff;text-shadow:0 8px 30px rgba(0,0,0,.65)}
  .data .bar{color:#FE7413;font-style:italic;text-shadow:0 0 30px rgba(254,116,19,.8)}
  .data small{display:block;font-size:${o.subTam || 54}px;letter-spacing:2px;font-weight:800;color:#FE7413;margin-top:${o.subMt || 6}px;text-shadow:none}
  .luz{position:absolute;left:180px;right:180px;top:${o.dataT + o.luzT}px;height:8px;border-radius:8px;background:#FE7413;box-shadow:0 0 30px 10px rgba(254,116,19,.75)}
  </style></head><body>
  ${dots(60, 60, 330, 300)}${dots(760, 520, 300, 360)}
  <div class="glow"></div><img class="marcio" src="${url(o.foto)}"><div class="base"></div>
  <div class="marca">${o.pill ? `<div class="pill">${o.pill}</div>` : ''}${o.titulo ? `<div style="font-weight:900;font-size:${o.tituloTam || 76}px;line-height:.95;letter-spacing:-1px;margin-top:6px">${o.titulo}</div>` : `<img src="${url(LOGO)}">`}</div>
  <div class="luz"></div>
  <div class="data">${o.data}${o.sub ? `<small>${o.sub}</small>` : ''}</div>${o.extra || ''}
  </body></html>`;
}
const html = fotoGrupoModelo({ foto: path.join(FOTOS, 'DSC02022_t.png'), x: 40, y: 70, h: 1180, glowX: 80,
  pill: 'PROF. MARCIO', titulo: 'HOLDING<br><span class="ita" style="font-size:92px">em 2027</span>', tituloTam: 84, marcaR: 70, marcaT: 170,
  data: '11<span class="bar">/</span>12', sub: 'SEXTA · 9H', dataTam: 250, subTam: 48, dataT: 600, luzT: 230, subMt: 40 });
const h = path.join(OUT, '.met.html'), png = path.join(OUT, '.met@2x.png'), jpg = path.join(OUT, 'ht34_met_foto_grupo_v3.jpg');
fs.writeFileSync(h, html);
execFileSync(chrome, ['--headless=new', '--disable-gpu', '--hide-scrollbars', '--allow-file-access-from-files', '--window-size=1080,1080',
  '--force-device-scale-factor=2', '--virtual-time-budget=15000', '--screenshot=' + png, 'file://' + h], { stdio: 'ignore' });
execFileSync('sips', ['-z', '1080', '1080', '-s', 'format', 'jpeg', '-s', 'formatOptions', '90', png, '--out', jpg], { stdio: 'ignore' });
fs.unlinkSync(png); fs.unlinkSync(h); console.log(jpg);
