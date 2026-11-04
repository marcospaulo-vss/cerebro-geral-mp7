// Artes de mensageria do Patrimônio Brasil, no padrão do Instagram oficial (@timeholdingbrasil): fundo escuro, Archivo larga, laranja e vermelho, thumb do tema.
// Uso: node gera-arte-pb.js <saida> <id> <tema|contagem|aovivo> <thumb.png> '<json>'
// json: { l1, big[], l3, l4, data, hora, pill, cta, sobre, numero, cima, baixo, frase }: ver SKILL.md
const fs = require('fs'), path = require('path'), { execFileSync } = require('child_process');
const [saida, id, tipo, thumb, cfg] = process.argv.slice(2);
const c = JSON.parse(cfg || '{}');
const chrome = '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome';
fs.mkdirSync(saida, { recursive: true });
fs.copyFileSync(thumb, path.join(saida, 'thumb.png'));
const css = `*{margin:0;padding:0;box-sizing:border-box}
html,body{width:1080px;height:1350px;overflow:hidden;font-family:Archivo,sans-serif;font-stretch:125%;color:#fff;background:#111;position:relative}
.logo{position:absolute;left:50%;margin-left:-215px;width:430px;height:95px;background:url(thumb.png) -83px -76px/2048px 1152px no-repeat;mix-blend-mode:lighten;z-index:4;-webkit-mask:linear-gradient(90deg,transparent,#000 5%,#000 95%,transparent)}
.t{position:absolute;left:40px;right:40px;text-align:center;z-index:4;font-weight:900;letter-spacing:-.035em;line-height:1}
.o{color:#E8832A}.r{color:#DE4438}
.cta{position:absolute;left:0;right:0;text-align:center;z-index:4}
.cta span{display:inline-block;background:#E8832A;color:#1a1a1a;font-weight:900;font-size:42px;letter-spacing:-.035em;padding:27px 54px;border-radius:16px;box-shadow:0 12px 34px rgba(232,131,42,.28)}
.pill{position:absolute;left:0;right:0;text-align:center;z-index:4}
.pill span{display:inline-block;border:2px solid rgba(255,255,255,.65);border-radius:16px;padding:16px 34px;font-weight:900;font-size:30px;letter-spacing:-.03em}
.tr{position:absolute;left:40px;right:40px;text-align:center;z-index:4;font-stretch:100%}`;
const tema = `<style>${css}
.bg{position:absolute;inset:0;background:url(thumb.png) -1800px -290px/3200px 1800px no-repeat;filter:brightness(.42) saturate(1.05) blur(2px)}
.sh{position:absolute;inset:0;background:radial-gradient(ellipse 85% 42% at 50% 44%,rgba(10,10,10,.82),rgba(10,10,10,.35) 72%),linear-gradient(#141313 14%,rgba(10,10,10,.1) 30%,rgba(10,10,10,.1) 66%,rgba(10,10,10,.82))}
</style><div class="bg"></div><div class="sh"></div><div class="logo" style="top:92px"></div>
<div class="t" style="top:300px;font-size:52px">${c.l1}</div>
${(c.big || []).map((b, i) => `<div class="t" style="top:${368 + i * 130}px;font-size:128px">${b}</div>`).join('')}
<div class="t" style="top:636px;font-size:66px">${c.l3}</div>
<div class="t" style="top:716px;font-size:45px;white-space:nowrap">${c.l4}</div>
<div class="t" style="top:868px;font-size:108px"><span class="o">${c.data}</span> <span style="color:#8d8d8d;font-weight:500">|</span> ${c.hora}</div>
<div class="pill" style="top:1006px"><span>${c.pill}</span></div>
<div class="cta" style="top:1116px"><span>${c.cta}</span></div>`;
const cont = `<style>${css}body{background:#161616}
.g{position:absolute;inset:0;background:radial-gradient(circle at 50% 42%,#222 0%,#141414 68%)}
.l{position:absolute;left:0;right:0;text-align:center;font-weight:700;font-size:29px;letter-spacing:.14em;color:#d8d8d6;z-index:4}
</style><div class="g"></div><div class="logo" style="top:62px"></div>
<div class="l" style="top:176px">${c.sobre}</div>
<div class="t" style="top:236px;font-size:88px">${c.cima}</div>
<div class="t o" style="top:310px;font-size:430px;letter-spacing:-.04em">${c.numero}</div>
<div class="t" style="top:726px;font-size:108px">${c.baixo}</div>
<div class="tr" style="top:886px;font-weight:500;font-size:38px;line-height:1.24;letter-spacing:-.01em;color:#ddd">${c.frase}</div>
<div class="pill" style="top:1012px"><span>${c.pill}</span></div>
<div class="cta" style="top:1124px"><span>${c.cta}</span></div>`;
const vivo = `<style>${css}
.bg{position:absolute;inset:-60px;background:url(thumb.png) center/cover;filter:blur(46px) brightness(.26) saturate(1.2)}
.card{position:absolute;left:62px;top:372px;width:956px;height:538px;border-radius:26px;overflow:hidden;border:2px solid rgba(255,255,255,.14);box-shadow:0 26px 70px rgba(0,0,0,.65);z-index:3}
.card img{width:100%;height:100%;display:block}.card i{position:absolute;left:0;right:0;bottom:0;height:9px;background:#DE4438}
.dot{display:inline-block;width:46px;height:46px;border-radius:50%;background:#DE4438;box-shadow:0 0 0 18px rgba(222,68,56,.25);margin-left:40px;vertical-align:.42em}
</style><div class="bg"></div>
<div class="t" style="top:70px;font-size:104px">${c.cima}</div>
<div class="t r" style="top:176px;font-size:162px">${c.baixo}<span class="dot"></span></div>
<div class="card"><img src="thumb.png"><i></i></div>
<div class="tr" style="top:964px;font-weight:500;font-size:44px;letter-spacing:-.015em">${c.frase}</div>
<div class="cta" style="top:1076px"><span>${c.cta}</span></div>`;
const html = `<!doctype html><html><head><meta charset="utf-8"><link href="https://fonts.googleapis.com/css2?family=Archivo:wdth,wght@100..125,400..900&display=swap" rel="stylesheet"></head><body>${{ tema, contagem: cont, aovivo: vivo }[tipo]}</body></html>`;
const f = path.join(saida, id + '.html'); fs.writeFileSync(f, html);
const x2 = path.join(saida, id + '@2x.png'), out = path.join(saida, id + '.jpg');
execFileSync(chrome, ['--headless=new', '--disable-gpu', '--hide-scrollbars', '--window-size=1080,1350', '--force-device-scale-factor=2', '--virtual-time-budget=12000', '--screenshot=' + x2, 'file://' + f], { stdio: 'ignore' });
execFileSync('sips', ['-s', 'format', 'jpeg', '-s', 'formatOptions', '88', '-z', '1350', '1080', x2, '--out', out], { stdio: 'ignore' });
console.log(out);
