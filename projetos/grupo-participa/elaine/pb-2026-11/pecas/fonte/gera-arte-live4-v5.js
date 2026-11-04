// Live 4 (04/11), v5: cada horário com dinâmica própria (pedido do Marcos Paulo). "Hoje" segue no v4 (branco, com as pessoas). Aqui: 1hora = escura, sem pessoas, relógio;
// aovivo = laranja, pessoas ao centro e AO VIVO grande no meio. Uso: node gera-arte-live4-v5.js <saída> 1hora <live|grupo> | aovivo live
const fs = require('fs'), path = require('path'), { execFileSync } = require('child_process');
const [saida, momento, pub] = process.argv.slice(2);
const chrome = '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome';
const R = path.resolve(__dirname, '../../../referencias');
const id = `pb_aq_live4_${momento}_${pub}_v5`;
fs.mkdirSync(saida, { recursive: true });
fs.copyFileSync(`${R}/marca-pb/criativo-especialistas.png`, path.join(saida, 'base.png'));
fs.copyFileSync(`${R}/marca-pb/thumb-live2-trio.png`, path.join(saida, 'logo.png'));
for (const n of ['bruno_couto', 'bernadete_cardoso', 'anthony_sodre']) fs.copyFileSync(`${R}/fotos/recortes-pb/${n}.png`, path.join(saida, n + '.png'));
const cta = pub === 'grupo' ? 'ENTRE NO GRUPO AGORA ›' : momento === 'aovivo' ? 'ENTRE NA LIVE AGORA ›' : 'ASSISTA AO VIVO ›';
const bot = pub === 'grupo' ? 'Entrar no grupo' : 'Assistir à live';
const sub = pub === 'grupo' ? `O link de cada aula sai no grupo. Toque em <b>${bot}</b>, abaixo da mensagem.` : `Toque em <b>${bot}</b>, abaixo da mensagem.`;
const css = `*{margin:0;padding:0;box-sizing:border-box}html,body{width:1080px;height:1350px;overflow:hidden;font-family:Archivo,sans-serif;position:relative}.txt{position:absolute;left:0;right:0;text-align:center}`;
const umaHora = `<style>${css}
html,body{background:#121214;color:#fff}
.grad{position:absolute;inset:0;background:radial-gradient(circle at 50% 42%,#2b2219 0%,#121214 62%)}
.logo{position:absolute;left:368px;top:48px;width:345px;height:86px;background:url(logo.png) -96px -78px/1920px 1080px no-repeat;mix-blend-mode:lighten}
.selo{top:164px;font-weight:700;font-size:23px;letter-spacing:4px;color:#EF7D00}
.anel{position:absolute;left:230px;top:222px;width:620px;height:620px;border-radius:50%;background:conic-gradient(#EF7D00 0 83%,rgba(255,255,255,.1) 83% 100%);-webkit-mask:radial-gradient(circle,transparent 280px,#000 282px)}
.h1{top:322px;font-weight:700;font-size:58px;letter-spacing:10px}
.h2{top:380px;font-weight:900;font-size:300px;line-height:1;color:#EF7D00;letter-spacing:-8px}
.h3{top:668px;font-weight:900;font-size:76px;letter-spacing:6px}
.tema{top:870px;left:70px;right:70px;font-weight:800;font-size:46px;line-height:1.08;letter-spacing:-1px}.tema b{font-weight:800;color:#EF7D00}
.f{top:1000px}.f span{display:inline-block;background:linear-gradient(90deg,#BC3709,#EF7D00);font-weight:900;font-size:50px;padding:26px 58px;border-radius:999px;box-shadow:0 14px 34px rgba(239,125,0,.3)}
.d{top:1140px;font-weight:600;font-size:23px;color:#d6d6d2}.d b{color:#F5A04C}
.e{top:1200px;font-weight:700;font-size:23px;letter-spacing:2px;color:#fff}.e em{font-style:normal;color:#EF7D00}
.n{top:1244px;font-weight:600;font-size:21px;color:#a9a9a5}
</style><div class="grad"></div><div class="logo"></div>
<div class="txt selo">ÚLTIMA LIVE ANTES DO SEMINÁRIO</div><div class="anel"></div>
<div class="txt h1">FALTA</div><div class="txt h2">1</div><div class="txt h3">HORA</div>
<div class="txt tema">Como a <b>reforma tributária</b> muda o imposto que seus filhos vão pagar?</div>
<div class="txt f"><span>${cta}</span></div><div class="txt d">${sub}</div>
<div class="txt e">19H30 · FALTAM <em>5 DIAS</em> PARA O SEMINÁRIO</div>
<div class="txt n">Bruno Couto · Bernadete Cardoso · Anthony Sodré</div>`;
const aoVivo = `<style>${css}
html,body{background:#BC3709;color:#fff}
.grad{position:absolute;inset:0;background:linear-gradient(170deg,#F58A1F 0%,#EF7D00 34%,#BC3709 72%)}
.arco{position:absolute;border:5px solid rgba(255,255,255,.4);border-radius:50%}
.tag{position:absolute;left:330px;top:34px;width:420px;height:112px;background:#fff;border-radius:22px;overflow:hidden}
.tag i{position:absolute;left:12px;top:8px;width:396px;height:96px;background:url(base.png) -342px -86px/1080px 1350px no-repeat;display:block}
.selo{top:160px;font-weight:800;font-size:24px;letter-spacing:4px}
.p{position:absolute;filter:drop-shadow(0 8px 26px rgba(70,20,0,.4)) contrast(1.03)}
.fade{position:absolute;left:0;right:0;top:500px;bottom:0;background:linear-gradient(rgba(188,55,9,0),#BC3709 205px);z-index:5}
.vivo{top:690px;z-index:7;display:flex;justify-content:center;align-items:center;gap:26px;font-weight:900;font-size:176px;line-height:1;letter-spacing:-5px;text-shadow:0 8px 34px rgba(70,20,0,.45)}
.vivo i{width:82px;height:82px;border-radius:50%;background:#E5281C;border:7px solid #fff;display:inline-block;box-shadow:0 0 0 12px rgba(229,40,28,.35)}
.tema{top:884px;left:70px;right:70px;font-weight:800;font-size:46px;line-height:1.08;letter-spacing:-1px;z-index:7}
.f{top:1004px;z-index:7}.f span{display:inline-block;background:#fff;color:#BC3709;font-weight:900;font-size:50px;padding:26px 58px;border-radius:999px;box-shadow:0 14px 34px rgba(70,20,0,.35)}
.d{top:1142px;font-weight:600;font-size:23px;z-index:7}
.e{top:1196px;font-weight:800;font-size:24px;letter-spacing:2px;z-index:7}
.n{top:1240px;font-weight:600;font-size:22px;z-index:7;opacity:.92}
</style><div class="grad"></div>
<div class="arco" style="left:-300px;top:140px;width:520px;height:520px"></div><div class="arco" style="right:-300px;top:220px;width:520px;height:520px"></div>
<div class="tag"><i></i></div><div class="txt selo">ÚLTIMA LIVE ANTES DO SEMINÁRIO</div>
<img class="p" src="bruno_couto.png" style="left:-4px;top:116px;width:600px;z-index:2">
<img class="p" src="anthony_sodre.png" style="left:561px;top:296px;width:490px;z-index:2">
<img class="p" src="bernadete_cardoso.png" style="left:211px;top:96px;width:640px;z-index:3">
<div class="fade"></div>
<div class="txt vivo"><i></i>AO VIVO</div>
<div class="txt tema">Como a reforma tributária muda o imposto que seus filhos vão pagar?</div>
<div class="txt f"><span>${cta}</span></div><div class="txt d">${sub}</div>
<div class="txt e">FALTAM 5 DIAS PARA O SEMINÁRIO</div>
<div class="txt n">Bruno Couto · Bernadete Cardoso · Anthony Sodré</div>`;
const html = `<!doctype html><html><head><meta charset="utf-8"><link href="https://fonts.googleapis.com/css2?family=Archivo:wght@500;600;700;800;900&display=swap" rel="stylesheet"></head><body>${momento === 'aovivo' ? aoVivo : umaHora}</body></html>`;
const f = path.join(saida, id + '.html'); fs.writeFileSync(f, html);
const out2x = path.join(saida, id + '@2x.png'), out = path.join(saida, id + '.jpg');
execFileSync(chrome, ['--headless=new', '--disable-gpu', '--hide-scrollbars', '--window-size=1080,1350', '--force-device-scale-factor=2', '--virtual-time-budget=12000', '--screenshot=' + out2x, 'file://' + f], { stdio: 'ignore' });
execFileSync('sips', ['-s', 'format', 'jpeg', '-s', 'formatOptions', '88', '-z', '1350', '1080', out2x, '--out', out], { stdio: 'ignore' });
console.log(out);
