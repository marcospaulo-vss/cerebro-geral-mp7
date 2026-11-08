// Falta 1 dia (08/11) para as mensagens nos grupos do PB: os 5 especialistas do criativo oficial (mesmo ensaio) + contagem. Pedido do Marcos Paulo em 08/11: 3 modelos.
// a = branco do criativo, contagem embaixo; b = fundo escuro, especialistas num card; c = especialistas no alto e faixa escura com a contagem.
// Uso: node gera-arte-falta1-esp.js <pasta-de-saida>
const fs = require('fs'), path = require('path'), { execFileSync } = require('child_process');
const saida = process.argv[2];
const chrome = '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome';
const base = path.resolve(__dirname, '../../../referencias/marca-pb/criativo-especialistas.png');
const css = `*{margin:0;padding:0;box-sizing:border-box}
html,body{width:1080px;height:1350px;overflow:hidden;font-family:Archivo,sans-serif;position:relative}
.abs{position:absolute}.c{left:0;width:1080px;text-align:center}
.w{font-stretch:125%;font-weight:900;text-transform:uppercase;letter-spacing:-2px;line-height:.9}
.o{color:#EF7D00}.btn{display:inline-block;background:linear-gradient(90deg,#BC3709,#EF7D00);color:#fff;font-weight:800;font-size:30px;letter-spacing:2px;padding:24px 54px;border-radius:14px}`;
const head = `<!doctype html><html><head><meta charset="utf-8"><link href="https://fonts.googleapis.com/css2?family=Archivo:wdth,wght@62..125,500..900&display=swap" rel="stylesheet"><style>${css}`;
const M = {
a: `${head}
body{background:#fff;color:#1D1D1B}.bg{left:0;top:0;width:1080px;height:1350px}
.tapa{left:120px;top:790px;width:840px;height:560px;background:#fff;box-shadow:0 0 20px 16px #fff}
</style></head><body><img class="abs bg" src="base.png"><div class="abs tapa"></div>
<div class="abs c" style="top:800px;font-weight:800;font-size:24px;letter-spacing:6px;color:#BC3709">ELES ESTARÃO COM VOCÊ AMANHÃ</div>
<div class="abs c w" style="top:850px;font-size:118px;white-space:nowrap">FALTA <span class="o">1</span> DIA</div>
<div class="abs c" style="top:985px;font-weight:800;font-size:40px;letter-spacing:1px">AMANHÃ, 09/11 <span class="o">·</span> 19H30</div>
<div class="abs c" style="top:1080px"><span class="btn">▶ ATIVE O LEMBRETE NO YOUTUBE</span></div>
<div class="abs c" style="top:1232px;font-weight:700;font-size:21px;letter-spacing:3px;color:#6b6b68">SEMINÁRIO PATRIMÔNIO BRASIL · 9, 10 E 11/11 · AO VIVO E GRATUITO</div>
</body></html>`,
b: `${head}
body{background:radial-gradient(ellipse at 50% 40%,#232323 0%,#121212 70%);color:#fff}
.logo{left:330px;top:60px;width:420px;height:110px;background:url(base.png) -330px -80px/1080px 1350px;filter:invert(1) hue-rotate(180deg) brightness(1.15);mix-blend-mode:lighten}
.card{left:60px;top:205px;width:960px;height:520px;border-radius:26px;overflow:hidden;background:url(base.png) 0 -205px/960px 1200px;box-shadow:0 20px 60px rgba(0,0,0,.6);border:3px solid #EF7D00}
</style></head><body><div class="abs logo"></div><div class="abs card"></div>
<div class="abs c w" style="top:770px;font-size:64px">FALTA</div>
<div class="abs c w o" style="top:820px;font-size:300px;letter-spacing:-8px">1</div>
<div class="abs c w" style="top:1080px;font-size:64px">DIA</div>
<div class="abs c" style="top:1168px;font-weight:600;font-size:30px;color:#ddd">Amanhã, <span class="o" style="font-weight:800">09/11 às 19h30</span>, eles estarão ao vivo com você.</div>
<div class="abs c" style="top:1236px"><span class="btn" style="font-size:26px;padding:20px 46px">ATIVE O LEMBRETE</span></div>
</body></html>`,
c: `${head}
body{background:#fff;color:#fff}.top{left:0;top:0;width:1080px;height:800px;background:url(base.png) 0 0/1080px 1350px}
.faixa{left:0;top:740px;width:1080px;height:610px;background:#141414;clip-path:polygon(0 70px,1080px 0,1080px 610px,0 610px)}
.pill{display:inline-block;border:2px solid #fff;border-radius:999px;padding:12px 30px;font-weight:800;font-size:24px;letter-spacing:4px}
</style></head><body><div class="abs top"></div><div class="abs faixa"></div>
<div class="abs c w" style="top:855px;font-size:84px">FALTA</div>
<div class="abs c w" style="top:935px;font-size:200px;white-space:nowrap;letter-spacing:-6px"><span class="o">1</span> DIA</div>
<div class="abs c" style="top:1100px;font-weight:700;font-size:28px;color:#ddd">para o Seminário Patrimônio Brasil</div>
<div class="abs c" style="top:1150px"><span class="pill">AMANHÃ · 09/11 · 19H30 · AO VIVO</span></div>
<div class="abs c" style="top:1232px"><span class="btn" style="font-size:26px;padding:20px 46px">ATIVE O LEMBRETE</span></div>
</body></html>`};
fs.mkdirSync(saida, { recursive: true }); fs.copyFileSync(base, path.join(saida, 'base.png'));
for (const [k, html] of Object.entries(M)) {
  const id = `pb_falta1_grupo_esp_${k}`, f = path.join(saida, id + '.html'); fs.writeFileSync(f, html);
  const o2 = path.join(saida, id + '@2x.png'), out = path.join(saida, id + '.jpg');
  execFileSync(chrome, ['--headless=new', '--disable-gpu', '--hide-scrollbars', '--window-size=1080,1350', '--force-device-scale-factor=2', '--virtual-time-budget=12000', '--screenshot=' + o2, 'file://' + f], { stdio: 'ignore' });
  execFileSync('sips', ['-s', 'format', 'jpeg', '-s', 'formatOptions', '88', '-z', '1350', '1080', o2, '--out', out], { stdio: 'ignore' });
  console.log(out);
}
