// Live 4 (04/11), v6: sempre branco, identidade do criativo oficial do PB; muda a posição e a dinâmica por horário, sem poluição (pedido do Marcos Paulo).
// hoje: pessoas no alto, Bernadete no meio · 1hora: sem pessoas, relógio · aovivo: AO VIVO no alto, Anthony no meio. Uso: node gera-arte-live4-v6.js <saída> <hoje|1hora|aovivo> <live|grupo>
const fs = require('fs'), path = require('path'), { execFileSync } = require('child_process');
const [saida, momento, pub] = process.argv.slice(2);
const chrome = '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome';
const R = path.resolve(__dirname, '../../../referencias');
const id = `pb_aq_live4_${momento}_${pub}_v6`;
fs.mkdirSync(saida, { recursive: true });
fs.copyFileSync(`${R}/marca-pb/criativo-especialistas.png`, path.join(saida, 'base.png'));
for (const n of ['bruno_couto', 'bernadete_cardoso', 'anthony_sodre']) fs.copyFileSync(`${R}/fotos/recortes-pb/${n}.png`, path.join(saida, n + '.png'));
const cta = pub === 'grupo' ? 'ENTRE NO GRUPO AGORA ›' : momento === 'aovivo' ? 'ENTRE NA LIVE AGORA ›' : 'ASSISTA AO VIVO ›';
const TEMA = 'Como a <b>reforma tributária</b> muda o imposto que seus filhos vão pagar?';
const NOMES = 'Bruno Couto<span>·</span>Bernadete Cardoso<span>·</span>Anthony Sodré';
const css = `*{margin:0;padding:0;box-sizing:border-box}
html,body{width:1080px;height:1350px;overflow:hidden;font-family:Archivo,sans-serif;color:#1D1D1B;background:#fff;position:relative}
.bg{position:absolute;left:0;top:0;width:1080px;height:1350px;clip-path:inset(0 0 1150px 0)}
.arco{position:absolute;border:5px solid #EF7D00;border-radius:50%}
.selo{position:absolute;top:206px;width:100%;text-align:center;z-index:6}
.selo span{display:inline-block;border:2px solid #EF7D00;color:#BC3709;font-weight:800;font-size:21px;letter-spacing:3px;padding:9px 24px;border-radius:999px;background:#fff}
.glow{position:absolute;border-radius:50%;background:radial-gradient(ellipse at center,#F7B676 0%,#FBD3A8 38%,rgba(255,255,255,0) 72%);filter:blur(26px)}
.p{position:absolute;filter:drop-shadow(0 6px 22px rgba(188,55,9,.22)) contrast(1.03) saturate(1.02)}
.fade{position:absolute;left:0;right:0;bottom:0;z-index:5}
.txt{position:absolute;left:0;right:0;text-align:center;z-index:6}
.tema{left:70px;right:70px;font-weight:800;font-size:46px;line-height:1.08;letter-spacing:-1.2px}.tema b{font-weight:800;color:#EF7D00}
.f span{display:inline-block;background:linear-gradient(90deg,#BC3709,#EF7D00);color:#fff;font-weight:900;font-size:50px;padding:26px 58px;border-radius:999px;box-shadow:0 14px 30px rgba(188,55,9,.32)}
.nm{font-weight:700;font-size:25px;color:#4a4a46}.nm span{color:#EF7D00;margin:0 8px}
.arc2{z-index:6}`;
const arcos = `<div class="arco arc2" style="left:-330px;top:1080px;width:420px;height:420px"></div><div class="arco arc2" style="right:-320px;top:1090px;width:400px;height:400px"></div>`;
const SELO = '<div class="selo"><span>LIVE DE AQUECIMENTO · FALTAM 5 DIAS</span></div>';
const hoje = `<style>${css}
.g{top:944px;font-weight:900;font-size:92px;line-height:1;letter-spacing:-2.5px}.g em{font-style:normal;color:#EF7D00}
</style>${arcos}<img class="bg" src="base.png">${SELO}
<div class="glow" style="left:90px;top:360px;width:900px;height:460px"></div>
<img class="p" src="bruno_couto.png" style="left:-24px;top:206px;width:620px;z-index:2">
<img class="p" src="anthony_sodre.png" style="left:561px;top:386px;width:500px;z-index:2">
<img class="p" src="bernadete_cardoso.png" style="left:201px;top:180px;width:660px;z-index:3">
<div class="fade" style="top:630px;background:linear-gradient(rgba(255,255,255,0),#fff 190px)"></div>
<div class="txt tema" style="top:826px">${TEMA}</div>
<div class="txt g">HOJE <em>·</em> 19H30</div>
<div class="txt f" style="top:1056px"><span>${cta}</span></div>
<div class="txt nm" style="top:1196px">${NOMES}</div>`;
const umaHora = `<style>${css}
.anel{position:absolute;left:250px;top:268px;width:580px;height:580px;border-radius:50%;background:conic-gradient(#EF7D00 0 83%,#F3E7DA 83% 100%);-webkit-mask:radial-gradient(circle,transparent 262px,#000 264px)}
.h1{top:360px;font-weight:800;font-size:52px;letter-spacing:9px}
.h2{top:404px;font-weight:900;font-size:270px;line-height:1;color:#EF7D00;letter-spacing:-8px}
.h3{top:664px;font-weight:900;font-size:70px;letter-spacing:5px}
</style>${arcos}<img class="bg" src="base.png">${SELO}
<div class="glow" style="left:190px;top:300px;width:700px;height:520px;opacity:.55"></div>
<div class="anel"></div><div class="txt h1">FALTA</div><div class="txt h2">1</div><div class="txt h3">HORA</div>
<div class="txt tema" style="top:884px">${TEMA}</div>
<div class="txt f" style="top:1040px"><span>${cta}</span></div>`;
const aoVivo = `<style>${css}
.vivo{top:204px;display:flex;justify-content:center;align-items:center;gap:24px;font-weight:900;font-size:128px;line-height:1;letter-spacing:-4px}
.vivo i{width:60px;height:60px;border-radius:50%;background:#D3261A;display:inline-block;box-shadow:0 0 0 10px rgba(211,38,26,.22)}
</style>${arcos}<img class="bg" src="base.png">
<div class="txt vivo"><i></i>AO VIVO</div>
<div class="txt tema" style="top:350px;font-size:42px">${TEMA}</div>
<div class="glow" style="left:90px;top:560px;width:900px;height:440px"></div>
<img class="p" src="bernadete_cardoso.png" style="left:-72px;top:408px;width:580px;z-index:2">
<img class="p" src="bruno_couto.png" style="left:572px;top:402px;width:580px;z-index:2">
<img class="p" src="anthony_sodre.png" style="left:252px;top:496px;width:600px;z-index:3">
<div class="fade" style="top:800px;background:linear-gradient(rgba(255,255,255,0),#fff 175px)"></div>
<div class="txt f" style="top:1024px"><span>${cta}</span></div>
<div class="txt nm" style="top:1164px">Bernadete Cardoso<span>·</span>Anthony Sodré<span>·</span>Bruno Couto</div>`;
const html = `<!doctype html><html><head><meta charset="utf-8"><link href="https://fonts.googleapis.com/css2?family=Archivo:wght@500;600;700;800;900&display=swap" rel="stylesheet"></head><body>${{ hoje, '1hora': umaHora, aovivo: aoVivo }[momento]}</body></html>`;
const f = path.join(saida, id + '.html'); fs.writeFileSync(f, html);
const out2x = path.join(saida, id + '@2x.png'), out = path.join(saida, id + '.jpg');
execFileSync(chrome, ['--headless=new', '--disable-gpu', '--hide-scrollbars', '--window-size=1080,1350', '--force-device-scale-factor=2', '--virtual-time-budget=12000', '--screenshot=' + out2x, 'file://' + f], { stdio: 'ignore' });
execFileSync('sips', ['-s', 'format', 'jpeg', '-s', 'formatOptions', '88', '-z', '1350', '1080', out2x, '--out', out], { stdio: 'ignore' });
console.log(out);
