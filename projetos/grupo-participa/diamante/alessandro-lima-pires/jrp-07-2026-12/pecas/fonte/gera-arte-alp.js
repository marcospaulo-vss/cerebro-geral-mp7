// Artes de grupo do ALP no molde das artes do Seminário da Dra. Elaine (07/12, Drive 01.4.2 MENSAGERIA):
// 1080x1080, foto grande do Alessandro, uma frase forte, um botão, logo embaixo. Pouco texto.
// Foto e logo saem da thumb da live (1280x720). Cores do ALP: azul-marinho e dourado.
// Uso: node gera-arte-alp.js <saida> <id> <aovivo|hoje> <thumb.jpg> '<json>'
//   aovivo: selo, l1, l2[], sub, cta  ·  hoje: h1, h2, sub, rodape, card (fundo do card, outra thumb), logo (posição do logo)
const fs = require('fs'), path = require('path'), { execFileSync } = require('child_process');
const [saida, id, tipo, thumb, cfg] = process.argv.slice(2);
const c = JSON.parse(cfg || '{}');
const chrome = '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome';
fs.mkdirSync(saida, { recursive: true });
fs.copyFileSync(thumb, path.join(saida, 'thumb.jpg'));
const css = `*{margin:0;padding:0;box-sizing:border-box}
html,body{width:1080px;height:1080px;overflow:hidden;font-family:Outfit,sans-serif;color:#fff;background:#0d1426;position:relative;font-variant-numeric:lining-nums}
.logo{position:absolute;width:450px;height:88px;background:url(thumb.jpg) -66px -60px/1280px 720px no-repeat}
.selo{display:inline-block;background:#E0262B;color:#fff;font-weight:800;font-size:36px;letter-spacing:.06em;padding:12px 26px;border-radius:8px}
.btn{display:inline-block;background:linear-gradient(#F3CF6A,#DDA93B);color:#121826;font-weight:800;font-size:38px;padding:26px 44px;border-radius:14px;white-space:nowrap}
.g{color:#E9B949}.r{color:#F2423A}`;
const aovivo = `<style>${css}
.foto{position:absolute;left:0;top:0;width:560px;height:1080px;background:url(thumb.jpg) -1250px 0/2133px 1200px no-repeat}
.fade{position:absolute;left:400px;top:0;width:170px;height:1080px;background:linear-gradient(90deg,rgba(13,20,38,0),#0d1426)}
.dir{position:absolute;left:590px;right:50px;top:110px}
.big{font-weight:800;font-size:128px;line-height:.95;letter-spacing:-.02em;margin-top:34px}
.sub{font-size:44px;line-height:1.2;margin-top:52px;font-weight:500}
</style><div class="foto"></div><div class="fade"></div><div style="position:absolute;left:0;top:0;width:160px;height:1080px;background:linear-gradient(90deg,#0d1426,rgba(13,20,38,0))"></div>
<div class="dir"><span class="selo">● ${c.selo}</span>
<div class="big">${c.l1}<br>${(c.l2 || []).map(x => `<span class="r">${x}</span>`).join('<br>')}</div>
<div class="sub">${c.sub}</div>
<div style="margin-top:56px"><span class="btn">${c.cta}</span></div></div>
<div class="logo" style="left:596px;top:972px;transform:scale(.8);transform-origin:left top"></div>`;
const hoje = `<style>${css}
.card{position:absolute;left:70px;top:60px;width:940px;height:520px;border-radius:14px;background:url(thumb.jpg) -1330px -10px/2316px 1303px no-repeat;border:2px solid rgba(233,185,73,.45)}
.h{position:absolute;left:70px;right:60px;top:618px;font-weight:800;font-size:118px;letter-spacing:-.025em;line-height:1}
.s{position:absolute;left:70px;right:60px;top:760px;font-size:50px;line-height:1.18;font-weight:500}
</style><div class="card"${c.card ? ` style="background:url(thumb.jpg) ${c.card}"` : ''}><div style="position:absolute;inset:0;border-radius:14px;background:linear-gradient(90deg,#0d1426 0%,#0d1426 ${c.card ? 22 : 0}%,rgba(13,20,38,.6) ${c.card ? 38 : 25}%,rgba(13,20,38,0) ${c.card ? 55 : 50}%)"></div></div>
<div class="h">${c.h1} <span class="g">${c.h2}</span></div>
<div class="s">${c.sub}</div>
<div class="logo" style="left:58px;top:960px;width:470px;border-radius:10px${c.logo ? ';background-position:' + c.logo : ''}"></div>
<div style="position:absolute;right:70px;top:968px;text-align:right;font-weight:800;font-size:32px;line-height:1.1">${c.rodape || ''}</div>`;
const html = `<!doctype html><html><head><meta charset="utf-8"><link href="https://fonts.googleapis.com/css2?family=Outfit:wght@400..800&display=swap" rel="stylesheet"></head><body>${{ aovivo, hoje }[tipo]}</body></html>`;
const f = path.join(saida, id + '.html'); fs.writeFileSync(f, html);
const x2 = path.join(saida, id + '@2x.png'), out = path.join(saida, id + '.jpg');
execFileSync(chrome, ['--headless=new', '--disable-gpu', '--hide-scrollbars', '--window-size=1080,1080', '--force-device-scale-factor=2', '--virtual-time-budget=12000', '--screenshot=' + x2, 'file://' + f], { stdio: 'ignore' });
execFileSync('sips', ['-s', 'format', 'jpeg', '-s', 'formatOptions', '88', '-z', '1080', '1080', x2, '--out', out], { stdio: 'ignore' });
console.log(out);
