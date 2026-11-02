// Arte clean das lives de aquecimento do PB sem pessoas (Live 3, 02/11: o material oficial do dia, do Guilherme, só traz o tema).
// Mesma identidade das artes conv4 da Live 2 (branco, laranja #EF7D00, Archivo, arcos, logo do criativo oficial), com a imagem
// dos documentos da thumb oficial da Live 3 num quadro arredondado com sombra laranja (modelo do story, referencias/modelo-arte-story).
// Uso: node gera-arte-live-tema.js <pasta-de-saida> <live: 3> <momento: hoje | 1hora | aovivo>
// Renderiza com o Playwright (Chromium do ambiente); no Mac também funciona se o pacote playwright estiver instalado.
const fs = require('fs'), path = require('path');
const { chromium } = require('playwright');
const [saida, live, momento] = process.argv.slice(2);
const ref = path.resolve(__dirname, '../../../referencias/marca-pb');
const id = `pb_aq_live${live}_${momento}_tema`;
const temas = { '3': 'Testamento, doação ou seguro de vida evitam o <em>inventário</em>?' };
const fotos = { '3': 'live3_documentos.jpg' };
const linha = { hoje: 'HOJE · 19H30 · AO VIVO NO YOUTUBE', '1hora': 'FALTA 1 HORA · 19H30 · AO VIVO NO YOUTUBE', aovivo: '● AO VIVO AGORA NO YOUTUBE' }[momento];
const selo = { hoje: 'AO VIVO NO YOUTUBE · GRATUITO', '1hora': 'COMEÇA ÀS 19H30 · GRATUITO', aovivo: '● ESTAMOS AO VIVO' }[momento];
const aovivo = momento === 'aovivo';
fs.mkdirSync(saida, { recursive: true });
fs.copyFileSync(path.join(ref, 'criativo-especialistas.png'), path.join(saida, 'base.png'));
fs.copyFileSync(path.join(ref, fotos[live]), path.join(saida, 'foto.jpg'));
const html = `<!doctype html><html><head><meta charset="utf-8">
<link href="https://fonts.googleapis.com/css2?family=Archivo:wght@500;600;700;800;900&display=swap" rel="stylesheet">
<style>
*{margin:0;padding:0;box-sizing:border-box}
html,body{width:1080px;height:1350px;overflow:hidden;font-family:Archivo,sans-serif;color:#1D1D1B;background:#fff;position:relative}
.bg{position:absolute;left:0;top:0;width:1080px;height:1350px;clip-path:inset(0 0 1150px 0)}
.arco{position:absolute;border:5px solid #EF7D00;border-radius:50%;opacity:.9}
.topo{position:absolute;left:0;width:1080px;top:232px;display:flex;flex-direction:column;align-items:center;text-align:center}
.selo{display:inline-block;border:2px solid #EF7D00;color:#BC3709;font-weight:800;font-size:20px;letter-spacing:4px;padding:9px 22px;border-radius:999px}
.linha{margin-top:22px;font-weight:800;font-size:22px;letter-spacing:4px;color:${aovivo ? '#D3261A' : '#6b6b68'}}
.tema{margin-top:16px;width:880px;font-weight:800;font-size:56px;line-height:1.1;letter-spacing:-1.5px}
.tema em{font-style:normal;color:#EF7D00}
.quadro{position:absolute;left:190px;top:545px;width:700px;height:470px}
.sombra{position:absolute;left:18px;top:18px;width:100%;height:100%;border-radius:28px;background:#EF7D00}
.foto{position:absolute;inset:0;border-radius:28px;overflow:hidden;background:#1D1D1B}
.foto img{width:100%;height:100%;object-fit:cover;object-position:50% 50%}
.pilula{position:absolute;left:50%;bottom:-24px;transform:translateX(-50%);white-space:nowrap;background:${aovivo ? '#D3261A' : '#EF7D00'};color:#fff;font-weight:800;font-size:20px;letter-spacing:3px;padding:14px 28px;border-radius:999px;box-shadow:0 6px 18px rgba(0,0,0,.18)}
.rod{position:absolute;left:0;width:1080px;text-align:center}
.fio{position:absolute;top:1120px;left:465px;width:150px;height:3px;background:#EF7D00;border-radius:2px}
.r1{top:1146px;font-weight:900;font-size:30px;letter-spacing:.5px}
.r1 span{color:#EF7D00}
.r2{top:1192px;font-weight:600;font-size:22px;letter-spacing:2px;color:#6b6b68}
</style></head><body>
<div class="arco" style="left:-330px;top:520px;width:440px;height:440px"></div>
<div class="arco" style="right:-340px;top:430px;width:460px;height:460px"></div>
<div class="arco" style="left:-230px;bottom:-260px;width:420px;height:420px"></div>
<div class="arco" style="right:-200px;bottom:-220px;width:360px;height:360px"></div>
<img class="bg" src="base.png">
<div class="topo"><div class="selo">LIVE DE AQUECIMENTO</div>
<div class="linha">${linha}</div>
<div class="tema">${temas[live]}</div></div>
<div class="quadro"><div class="sombra"></div><div class="foto"><img src="foto.jpg"></div><div class="pilula">${selo}</div></div>
<div class="fio"></div>
<div class="rod r1">SEMINÁRIO <span>PATRIMÔNIO BRASIL</span></div>
<div class="rod r2">9, 10 E 11 DE NOVEMBRO · 19H30 · ONLINE E GRATUITO</div>
</body></html>`;
const f = path.join(saida, id + '.html');
fs.writeFileSync(f, html);
(async () => {
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 1080, height: 1350 }, deviceScaleFactor: 1 });
  await p.goto('file://' + f, { waitUntil: 'networkidle' });
  await p.evaluate(() => document.fonts.ready);
  const out = path.join(saida, id + '.jpg');
  await p.screenshot({ path: out, type: 'jpeg', quality: 90 });
  await b.close();
  console.log(out);
})();
