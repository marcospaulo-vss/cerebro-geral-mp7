// Live 4 (04/11), v4 com chamada forte na arte, uma por público (pedido do Marcos Paulo). Uso: node gera-arte-live4-v4.js <saída> <hoje|1hora|aovivo> <live|grupo>. Base v3: identidade do criativo oficial do PB (referencias/marca-pb/criativo-especialistas.png): branco, arcos laranja, logo no topo, pessoas ao centro e sobrepostas,
// brilho quente atrás, base dissolvendo no branco e texto embaixo (pedido do Marcos Paulo). Uso: node gera-arte-live4-v3.js <pasta-de-saida> <hoje|1hora|aovivo>
const fs = require('fs'), path = require('path'), { execFileSync } = require('child_process');
const [saida, momento, pub] = process.argv.slice(2);
const chrome = '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome';
const R = path.resolve(__dirname, '../../../referencias');
const id = `pb_aq_live4_${momento}_${pub}_cta`;
const cta = pub === 'grupo' ? 'ENTRE NO GRUPO AGORA ›' : momento === 'aovivo' ? 'ENTRE NA LIVE AGORA ›' : 'ASSISTA AO VIVO ›';
const sub = pub === 'grupo' ? 'O link de cada aula sai no grupo. Toque em <b>Entrar no grupo</b>, abaixo da mensagem.' : 'Toque em <b>Assistir à live</b>, abaixo da mensagem.';
const grande = { hoje: 'HOJE <em>·</em> 19H30', '1hora': 'FALTA <em>1 HORA</em>', aovivo: '<i></i>AO VIVO <em>AGORA</em>' }[momento];
fs.mkdirSync(saida, { recursive: true });
fs.copyFileSync(`${R}/marca-pb/criativo-especialistas.png`, path.join(saida, 'base.png'));
for (const n of ['bruno_couto', 'bernadete_cardoso', 'anthony_sodre']) fs.copyFileSync(`${R}/fotos/recortes-pb/${n}.png`, path.join(saida, n + '.png'));
const html = `<!doctype html><html><head><meta charset="utf-8">
<link href="https://fonts.googleapis.com/css2?family=Archivo:wght@500;600;700;800;900&display=swap" rel="stylesheet">
<style>
*{margin:0;padding:0;box-sizing:border-box}
html,body{width:1080px;height:1350px;overflow:hidden;font-family:Archivo,sans-serif;color:#1D1D1B;background:#fff;position:relative}
.bg{position:absolute;left:0;top:0;width:1080px;height:1350px;clip-path:inset(0 0 1150px 0)}
.arco{position:absolute;border:5px solid #EF7D00;border-radius:50%}
.selo{position:absolute;top:208px;width:100%;text-align:center}
.selo span{display:inline-block;background:linear-gradient(90deg,#BC3709,#EF7D00);color:#fff;font-weight:800;font-size:22px;letter-spacing:2px;padding:12px 28px;border-radius:999px}
.glow{position:absolute;left:90px;top:320px;width:900px;height:460px;border-radius:50%;background:radial-gradient(ellipse at center,#F7B676 0%,#FBD3A8 38%,rgba(255,255,255,0) 72%);filter:blur(26px)}
.p{position:absolute;filter:drop-shadow(0 6px 22px rgba(188,55,9,.22)) contrast(1.03) saturate(1.02)}
.fade{position:absolute;left:0;right:0;top:590px;bottom:0;background:linear-gradient(rgba(255,255,255,0),#fff 190px);z-index:5}
.txt{position:absolute;left:0;right:0;text-align:center;z-index:6}
.tema{top:782px;left:70px;right:70px;font-weight:800;font-size:44px;line-height:1.08;letter-spacing:-1.3px}
.tema b{font-weight:800;color:#EF7D00}
.g{top:892px;font-weight:900;font-size:88px;line-height:1;letter-spacing:-2.5px;display:flex;justify-content:center;align-items:center;gap:20px}
.g em{font-style:normal;color:#EF7D00}
.g i{width:40px;height:40px;border-radius:50%;background:#D3261A;display:inline-block}
.nm{top:1188px;font-weight:700;font-size:24px;color:#4a4a46}
.nm span{color:#EF7D00;margin:0 8px}
.f{top:990px}
.f span{display:inline-block;background:linear-gradient(90deg,#BC3709,#EF7D00);color:#fff;font-weight:900;font-size:50px;letter-spacing:.5px;padding:26px 58px;border-radius:999px;box-shadow:0 14px 30px rgba(188,55,9,.35)}
.d{top:1132px;font-weight:600;font-size:23px;color:#4a4a46}
.d b{color:#BC3709}
.e{top:1232px;font-weight:600;font-size:21px;letter-spacing:2px;color:#6b6b68}
</style></head><body>
<div class="arco" style="right:-360px;top:560px;width:430px;height:430px"></div>
<div class="arco" style="left:-330px;top:1080px;width:420px;height:420px;z-index:6"></div>
<div class="arco" style="right:-320px;top:1090px;width:400px;height:400px;z-index:6"></div>
<img class="bg" src="base.png">
<div class="selo"><span>ÚLTIMA LIVE ANTES DO SEMINÁRIO · FALTAM 5 DIAS</span></div>
<div class="glow"></div>
<img class="p" src="bruno_couto.png" style="left:-24px;top:166px;width:620px;z-index:2">
<img class="p" src="anthony_sodre.png" style="left:561px;top:346px;width:500px;z-index:2">
<img class="p" src="bernadete_cardoso.png" style="left:201px;top:140px;width:660px;z-index:3">
<div class="fade"></div>
<div class="txt tema">Como a <b>reforma tributária</b> muda o imposto que seus filhos vão pagar?</div>
<div class="txt g">${grande}</div>
<div class="txt nm">Bruno Couto<span>·</span>Bernadete Cardoso<span>·</span>Anthony Sodré</div>
<div class="txt f"><span>${cta}</span></div>
<div class="txt d">${sub}</div>
<div class="txt e">SEMINÁRIO · 9, 10 E 11 DE NOVEMBRO · 19H30</div>
</body></html>`;
const f = path.join(saida, id + '.html'); fs.writeFileSync(f, html);
const out2x = path.join(saida, id + '@2x.png'), out = path.join(saida, id + '.jpg');
execFileSync(chrome, ['--headless=new', '--disable-gpu', '--hide-scrollbars', '--window-size=1080,1350', '--force-device-scale-factor=2', '--virtual-time-budget=12000', '--screenshot=' + out2x, 'file://' + f], { stdio: 'ignore' });
execFileSync('sips', ['-s', 'format', 'jpeg', '-s', 'formatOptions', '88', '-z', '1350', '1080', out2x, '--out', out], { stdio: 'ignore' });
console.log(out);
