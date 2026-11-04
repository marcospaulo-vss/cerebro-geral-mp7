// Live 4 (04/11), v2: modelo da thumb oficial do time ("Thumb E - Live 2 - 28-10 - trio", Drive): fundo escuro, círculo laranja atrás, trio junto e sobreposto, palavra-chave grande. Formato 4:5 para a API.
// Pedido do Marcos Paulo: a v1 (fundo branco, pessoas separadas) ficou feia. Uso: node gera-arte-live4-v2.js <pasta-de-saida> <hoje|1hora|aovivo>
const fs = require('fs'), path = require('path'), { execFileSync } = require('child_process');
const [saida, momento] = process.argv.slice(2);
const chrome = '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome';
const R = path.resolve(__dirname, '../../../referencias');
const id = `pb_aq_live4_${momento}_thumb`;
const selo = { hoje: 'HOJE · 19H30', '1hora': 'FALTA 1 HORA', aovivo: '<i></i>AO VIVO' }[momento];
fs.mkdirSync(saida, { recursive: true });
fs.copyFileSync(`${R}/marca-pb/thumb-live2-trio.png`, path.join(saida, 'logo.png'));
for (const n of ['bruno_couto', 'bernadete_cardoso', 'anthony_sodre']) fs.copyFileSync(`${R}/fotos/recortes-pb/${n}.png`, path.join(saida, n + '.png'));
const html = `<!doctype html><html><head><meta charset="utf-8">
<link href="https://fonts.googleapis.com/css2?family=Archivo:ital,wght@0,400;0,500;0,700;0,800;0,900;1,400;1,500&display=swap" rel="stylesheet">
<style>
*{margin:0;padding:0;box-sizing:border-box}
html,body{width:1080px;height:1350px;overflow:hidden;font-family:Archivo,sans-serif;color:#fff;background:#121214;position:relative}
.grad{position:absolute;inset:0;background:radial-gradient(ellipse 80% 60% at 50% 62%,#26211d 0%,#121214 72%)}
.logo{position:absolute;left:56px;top:46px;width:345px;height:86px;background:url(logo.png) -96px -78px/1920px 1080px no-repeat;mix-blend-mode:lighten}
.selo{position:absolute;right:56px;top:62px;border:2px solid rgba(255,255,255,.55);border-radius:14px;padding:13px 24px;font-weight:800;font-size:27px;letter-spacing:1px;display:flex;align-items:center;gap:12px}
.selo i{width:20px;height:20px;border-radius:50%;background:#E5281C;display:inline-block}
.rot{position:absolute;left:60px;top:176px;font-weight:700;font-size:23px;letter-spacing:4px;color:#EF7D00;display:flex;align-items:center;gap:18px}
.rot:before{content:'';width:52px;height:3px;background:#EF7D00}
.t1{position:absolute;left:60px;top:220px;font-weight:400;font-size:50px;letter-spacing:-1px}
.t2{position:absolute;left:56px;top:276px;font-weight:900;font-size:112px;line-height:.98;letter-spacing:-3px}
.t3{position:absolute;left:60px;top:506px;font-style:italic;font-weight:400;font-size:46px;line-height:1.1;letter-spacing:-.5px}
.t3 b{font-weight:500;color:#EF7D00}
.sol{position:absolute;left:290px;top:610px;width:520px;height:520px;border-radius:50%;background:radial-gradient(circle,#F58A1F 0%,#EF7D00 40%,rgba(188,55,9,.55) 66%,rgba(18,18,20,0) 74%)}
.p{position:absolute}
.fade{position:absolute;left:0;right:0;top:1000px;height:200px;background:linear-gradient(rgba(18,18,20,0),#121214 92%)}
.base{position:absolute;left:0;right:0;top:1180px;bottom:0;background:#121214}
.fio{position:absolute;left:60px;right:60px;top:1198px;height:1px;background:rgba(255,255,255,.28)}
.com{position:absolute;left:60px;top:1216px;font-size:22px;color:#c9c9c6}
.nm{position:absolute;left:60px;top:1248px;font-weight:700;font-size:27px}
.nm span{color:#EF7D00;margin:0 7px}
.dt{position:absolute;right:60px;top:1212px;text-align:right;font-weight:800;font-size:26px;line-height:1.25;letter-spacing:1px}
.fal{position:absolute;left:60px;top:1296px;font-weight:800;font-size:22px;letter-spacing:2px;color:#fff}
.fal em{font-style:normal;color:#EF7D00}
</style></head><body>
<div class="grad"></div><div class="logo"></div><div class="selo">${selo}</div>
<div class="rot">LIVE 4 · A ÚLTIMA DA SEMANA DE AQUECIMENTO</div>
<div class="t1">Como a</div><div class="t2">REFORMA<br>TRIBUTÁRIA</div>
<div class="t3">muda o imposto que seus filhos vão <b>pagar?</b></div>
<div class="sol"></div>
<img class="p" src="bruno_couto.png" style="left:-34px;top:596px;width:640px;z-index:2">
<img class="p" src="anthony_sodre.png" style="left:572px;top:716px;width:520px;z-index:2">
<img class="p" src="bernadete_cardoso.png" style="left:196px;top:612px;width:700px;z-index:3">
<div class="fade" style="z-index:4"></div><div class="base" style="z-index:4"></div>
<div style="position:relative;z-index:5"><div class="fio"></div>
<div class="com">com</div><div class="nm">Bruno Couto<span>·</span>Bernadete Cardoso<span>·</span>Anthony Sodré</div>
<div class="dt">QUA 04/11<br>19H30</div>
<div class="fal">FALTAM <em>5 DIAS</em> PARA O SEMINÁRIO</div></div>
</body></html>`;
const f = path.join(saida, id + '.html'); fs.writeFileSync(f, html);
const out2x = path.join(saida, id + '@2x.png'), out = path.join(saida, id + '.jpg');
execFileSync(chrome, ['--headless=new', '--disable-gpu', '--hide-scrollbars', '--window-size=1080,1350', '--force-device-scale-factor=2', '--virtual-time-budget=12000', '--screenshot=' + out2x, 'file://' + f], { stdio: 'ignore' });
execFileSync('sips', ['-s', 'format', 'jpeg', '-s', 'formatOptions', '88', '-z', '1350', '1080', out2x, '--out', out], { stdio: 'ignore' });
console.log(out);
