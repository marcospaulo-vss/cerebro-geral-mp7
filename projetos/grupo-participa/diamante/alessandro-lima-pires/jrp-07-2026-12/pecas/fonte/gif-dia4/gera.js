// GIFs de grupo do Dia 04 do ALP (10/12, 19h30): nova oportunidade de assistir para quem perdeu ou para um parente que não conseguiu (ordem do MP 10/12).
// Nunca dizer replay, reprise ou gravação. Modelo: GIFs do Dia 02/03 aprovados (um modelo por horário, foto parada, só texto e elementos se mexem).
// Saída: <id>.mp4 (1080x1350, 12 qps, 4 s, para gifPlayback) e <id>.jpg (quadro final). Uso: node gera.js <saida> [ids...]
const fs = require('fs'), path = require('path'), { execFileSync } = require('child_process');
const [saida, ...so] = process.argv.slice(2); const H = __dirname;
const chrome = '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome';
const FPS = 12, SEG = 4;
const base = `*{margin:0;padding:0;box-sizing:border-box}html,body{width:1080px;height:1350px;overflow:hidden;font-family:Outfit,sans-serif;color:#fff;background:#0d1426;position:relative;font-variant-numeric:lining-nums}
.g{color:#E9B949}.r{color:#F2423A}.logo{position:absolute;width:450px;height:88px;background:url(logo.png) 0 0/450px 88px}
.rod{position:absolute;bottom:50px;font-size:24px;line-height:1.15}.rod b{font-weight:800}
@keyframes in{from{opacity:0;transform:translateY(40px)}to{opacity:1;transform:none}}@keyframes pop{0%{transform:scale(.3);opacity:0}70%{transform:scale(1.12);opacity:1}100%{transform:scale(1);opacity:1}}
@keyframes pulsa{0%,100%{opacity:1}50%{opacity:.25}}@keyframes brilho{from{transform:translateX(-150%) skewX(-20deg)}to{transform:translateX(1200%) skewX(-20deg)}}
.an{opacity:0;animation:in .6s ease-out forwards}`;
const rod = (c = '#fff') => `<div class="rod" style="left:60px;color:${c}"><b>ALESSANDRO</b><br>LIMA PIRES</div><div class="rod" style="right:60px;text-align:right;color:${c}"><b>JORNADA DA REVOLUÇÃO</b><br>PATRIMONIAL</div>`;
const P = {
// 11h57: nova oportunidade · os 3 dias marcados e o Dia 04 abrindo, "mais uma chance"
jrp_grupo_dia4_1157: `<style>body{background:radial-gradient(circle at 50% 42%,#1d2a4a 0%,#0d1426 60%)}
.t1{position:absolute;left:60px;right:60px;top:160px;font-size:96px;font-weight:900;line-height:.95;letter-spacing:-.03em}
.ls{position:absolute;left:60px;right:60px;top:540px}
.it{display:flex;align-items:center;gap:30px;background:#16213b;border-radius:20px;padding:22px 32px;margin-bottom:18px;font-size:38px;font-weight:600;opacity:0;animation:in .5s ease-out forwards}
.ck{width:58px;height:58px;border-radius:50%;background:#2c3a5c;display:flex;align-items:center;justify-content:center;font-size:34px;font-weight:900;flex:none}
.ok{color:#aab3c8}.ok .ck{background:#2c3a5c;color:#E9B949}
.hj{background:#E9B949;color:#0d1426;font-weight:800;font-size:44px}.hj .ck{background:#0d1426;color:#E9B949}.hj .ck i{width:22px;height:22px;border-radius:50%;background:#F2423A;animation:pulsa 1s infinite}
.band{position:absolute;left:0;right:0;top:1090px;background:#0d1426;border-top:3px solid #E9B949;border-bottom:3px solid #E9B949;padding:28px 60px;font-weight:800;font-size:34px;color:#E9B949;overflow:hidden}
.band i{position:absolute;top:0;bottom:0;width:120px;background:rgba(233,185,73,.35);animation:brilho .9s 3s ease-in-out forwards;transform:translateX(-150%)}</style>
<div class="logo" style="left:60px;top:50px;transform:scale(.7);transform-origin:left top"></div>
<div class="t1 an" style="animation-delay:.1s">Perdeu algum dia?<br><span class="g">Hoje tem mais uma chance.</span></div>
<div class="ls"><div class="it ok" style="animation-delay:.8s"><div class="ck">1</div>O custo de não planejar</div>
<div class="it ok" style="animation-delay:1.1s"><div class="ck">2</div>Proteger sem perder o controle</div>
<div class="it ok" style="animation-delay:1.4s"><div class="ck">3</div>A estratégia definitiva</div>
<div class="it hj" style="animation-delay:2s"><div class="ck"><i></i></div>Hoje · nova oportunidade</div></div>
<div class="band an" style="animation-delay:2.6s"><i></i>HOJE, 19H30 · AO VIVO NO YOUTUBE</div>${rod()}`,
// 14h57: ingresso para alguém da família que não conseguiu assistir
jrp_grupo_dia4_1457: `<style>body{background:#f3eee3;color:#0d1426}
.h{position:absolute;left:60px;right:60px;top:110px;font-size:92px;font-weight:900;line-height:.98;letter-spacing:-.03em}
.tk{position:absolute;left:60px;right:60px;top:440px;height:520px;background:#0d1426;color:#fff;border-radius:26px;overflow:hidden;display:flex}
.st{width:330px;background:url(foto_estudio.jpg) center/150% no-repeat;border-right:6px dashed #E9B949;position:relative}
.bd{flex:1;padding:44px 46px}.bd small{display:block;color:#E9B949;font-weight:800;letter-spacing:.2em;font-size:24px}
.bd .n{font-size:66px;font-weight:900;line-height:1;color:#E9B949;display:inline-block;margin-top:18px;transform:scale(.3);opacity:0;animation:pop .6s 1s ease-out forwards}
.bd .p{font-size:38px;font-weight:800;line-height:1.1;margin-top:14px}.row{display:flex;gap:34px;margin-top:34px}.row b{display:block;font-size:34px}
.sh{position:absolute;top:0;bottom:0;left:0;width:160px;background:linear-gradient(90deg,transparent,rgba(255,255,255,.28),transparent);transform:translateX(-150%) skewX(-20deg);animation:brilho 1.3s 2s ease-in-out forwards}
.c{position:absolute;left:60px;right:60px;top:1020px;font-size:46px;font-weight:500;line-height:1.2}.c b{font-weight:800}</style>
<div class="h an">Alguém da sua<br>família perdeu?</div>
<div class="tk an" style="animation-delay:.4s"><div class="st"></div><div class="bd"><small>CONVITE · NOVA OPORTUNIDADE</small><span class="n">PARA:</span><div class="p">quem você quer<br>que assista hoje</div>
<div class="row"><div><small>DATA</small><b>10/12</b></div><div><small>HORA</small><b>19H30</b></div><div><small>ONDE</small><b>YouTube</b></div></div></div><div class="sh"></div></div>
<div class="c an" style="animation-delay:2.4s">Encaminhe para o seu <b>cônjuge, filho, pai ou mãe.</b></div>${rod('#0d1426')}`,
// 18h27: notificação do YouTube
jrp_grupo_dia4_1827: `<style>.bg{position:absolute;inset:-40px;background:url(live_dia1.jpg) center/cover;filter:blur(14px) brightness(.35)}
.nt{position:absolute;left:60px;right:60px;top:-260px;background:#fff;color:#111;border-radius:34px;padding:34px 36px;display:flex;gap:28px;box-shadow:0 20px 60px rgba(0,0,0,.5);animation:desce .7s .3s cubic-bezier(.2,1.3,.4,1) forwards}
@keyframes desce{to{top:150px}}.av{width:120px;height:120px;border-radius:50%;background:url(foto_estudio.jpg) center/125%;flex:none}
.nb{flex:1}.l1{display:flex;justify-content:space-between;color:#666;font-size:26px;font-weight:600}.l1 span{color:#E0262B;font-weight:800}
.l2{font-size:38px;font-weight:800;margin-top:8px;line-height:1.1}.l3{font-size:30px;margin-top:8px;color:#333;line-height:1.25}
.sino{display:inline-block;animation:sino .5s 1.1s 4 ease-in-out}@keyframes sino{0%,100%{transform:rotate(0)}25%{transform:rotate(-22deg)}75%{transform:rotate(22deg)}}
.big{position:absolute;left:60px;right:60px;top:640px;font-size:140px;font-weight:900;line-height:.92;letter-spacing:-.03em}
.sub{position:absolute;left:60px;right:60px;top:950px;font-size:50px;font-weight:500;line-height:1.2}</style>
<div class="bg"></div>
<div class="nt"><div class="av"></div><div class="nb"><div class="l1"><span><span class="sino">🔔</span> YouTube · lembrete</span>agora</div><div class="l2">Alessandro Lima Pires vai entrar ao vivo</div><div class="l3">Nova oportunidade: Seminário Revolução Patrimonial</div></div></div>
<div class="big an" style="animation-delay:1.3s">Daqui<br><span class="g">a pouco.</span></div>
<div class="sub an" style="animation-delay:2s">Quem perdeu, hoje é a hora. Chame quem decide com você.</div>${rod()}`,
// 19h27: avatar de live
jrp_grupo_dia4_1927: `<style>.bg{position:absolute;inset:-40px;background:url(live_dia1.jpg) center/cover;filter:blur(18px) brightness(.28)}
.av{position:absolute;left:240px;top:150px;width:600px;height:600px;border-radius:50%;background:url(foto_estudio.jpg) center/118%;border:14px solid #0d1426}
.an1,.an2{position:absolute;left:216px;top:126px;width:648px;height:648px;border-radius:50%;border:12px solid #E0262B}
.an2{animation:onda 1.3s infinite ease-out}@keyframes onda{from{transform:scale(1);opacity:.9}to{transform:scale(1.22);opacity:0}}
.tag{position:absolute;left:50%;top:722px;transform:translateX(-50%);background:#E0262B;font-weight:900;font-size:46px;letter-spacing:.1em;padding:10px 34px;border-radius:12px;border:6px solid #0d1426}
.big{position:absolute;left:60px;right:60px;top:860px;text-align:center;font-size:130px;font-weight:900;line-height:.92;letter-spacing:-.03em}
.sub{position:absolute;left:60px;right:60px;top:1140px;text-align:center;font-size:42px;font-weight:600}</style>
<div class="bg"></div><div class="an2"></div><div class="an1"></div><div class="av"></div><div class="tag">AO VIVO</div>
<div class="big an" style="animation-delay:.4s">Começou a sua<br><span class="g">nova chance.</span></div><div class="sub an" style="animation-delay:1.2s">Entre pelo link da mensagem ›</div>`,
// 19h42: ainda dá tempo (barra)
jrp_grupo_dia4_1942: `<style>body{background:#E9B949;color:#0d1426}
.big{position:absolute;left:60px;right:60px;top:130px;font-size:170px;font-weight:900;line-height:.88;letter-spacing:-.04em}
.box{position:absolute;left:60px;right:60px;top:620px;background:#0d1426;color:#fff;border-radius:24px;padding:44px}
.box small{font-weight:800;font-size:28px;letter-spacing:.14em}.box small i{display:inline-block;width:18px;height:18px;border-radius:50%;background:#F2423A;margin-right:12px;animation:pulsa 1s infinite}
.bar{margin-top:30px;height:34px;background:#26304d;border-radius:20px;overflow:hidden}.bar b{display:block;height:100%;width:0;background:#E9B949;border-radius:20px;animation:enche 2.2s .6s ease-out forwards}@keyframes enche{to{width:20%}}
.mk{display:flex;justify-content:space-between;margin-top:16px;font-size:26px;color:#aab}
.tx{margin-top:34px;font-size:46px;font-weight:700;line-height:1.15}
.c{position:absolute;left:60px;right:60px;top:1100px;font-size:50px;font-weight:800}</style>
<div class="big an">Ainda<br>dá tempo.</div>
<div class="box an" style="animation-delay:.4s"><small><i></i>AO VIVO AGORA</small><div class="bar"><b></b></div><div class="mk"><span>começou</span><span>o plano de ação</span></div>
<div class="tx">Quem perdeu, <span class="g">entra agora e assiste do começo do plano.</span></div></div>
<div class="c an" style="animation-delay:2.4s">Entre agora pelo link ›</div>${rod('#0d1426')}`,
// 20h09: conversa "cadê você"
jrp_grupo_dia4_2009: `<style>body{background:#0b141a}
.top{position:absolute;left:0;right:0;top:0;height:170px;background:#1f2c34;display:flex;align-items:center;gap:26px;padding:0 50px}
.av{width:100px;height:100px;border-radius:50%;background:url(foto_estudio.jpg) center/125%}.top b{font-size:38px;display:block}.top span{font-size:28px;color:#8fa}
.b{position:absolute;left:60px;max-width:820px;background:#1f2c34;border-radius:0 30px 30px 30px;padding:26px 34px;font-size:52px;line-height:1.15;opacity:0;animation:in .4s ease-out forwards}
.b small{display:block;text-align:right;font-size:22px;color:#8a9;margin-top:6px}
.dg{position:absolute;left:60px;top:860px;background:#1f2c34;border-radius:30px;padding:24px 34px;font-size:60px;letter-spacing:8px;animation:somedots 1s 2.9s forwards}@keyframes somedots{to{opacity:0}}
.dg i{animation:pulsa .8s infinite}.dg i:nth-child(2){animation-delay:.2s}.dg i:nth-child(3){animation-delay:.4s}</style>
<div class="top"><div class="av"></div><div><b>Alessandro Lima Pires</b><span>● ao vivo agora</span></div></div>
<div class="b" style="top:260px;animation-delay:.3s;font-size:96px;font-weight:900">Cadê você? 👀</div>
<div class="b" style="top:470px;animation-delay:1.2s">Estou <b class="g">ao vivo agora.</b><small>20:09</small></div>
<div class="b" style="top:680px;animation-delay:2.1s">Quem perdeu, <b class="g">essa é a chance.</b><small>20:09</small></div>
<div class="b" style="top:900px;animation-delay:3s;background:#E9B949;color:#0d1426;font-weight:800">Entra pelo link ›<small style="color:#0d1426">20:09</small></div>
<div class="dg"><i>•</i><i>•</i><i>•</i></div>${rod()}`,
};
fs.mkdirSync(saida, { recursive: true });
for (const f of ['logo.png', 'foto_estudio.jpg', 'live_dia1.jpg']) fs.copyFileSync(path.join(H, f), path.join(saida, f));
for (const [id, corpo] of Object.entries(P)) {
  if (so.length && !so.includes(id)) continue;
  const tmp = fs.mkdtempSync(path.join(saida, id + '_'));
  const n = FPS * SEG;
  for (let k = 0; k < n; k++) {
    const t = Math.round(k * 1000 / FPS);
    const html = `<!doctype html><html><head><meta charset="utf-8"><link href="https://fonts.googleapis.com/css2?family=Outfit:wght@400..900&display=swap" rel="stylesheet"><style>${base}</style></head><body>${corpo}
<script>document.fonts.ready.then(()=>{document.getAnimations().forEach(a=>{a.pause();a.currentTime=${t}});window.quadro&&window.quadro(${t})})</script></body></html>`;
    const f = path.join(saida, id + '_f.html'); fs.writeFileSync(f, html);
    execFileSync(chrome, ['--headless=new', '--disable-gpu', '--hide-scrollbars', '--window-size=1080,1350', '--virtual-time-budget=4000', '--screenshot=' + path.join(tmp, String(k).padStart(3, '0') + '.png'), 'file://' + f], { stdio: 'ignore' });
  }
  execFileSync('ffmpeg', ['-y', '-loglevel', 'error', '-framerate', String(FPS), '-i', path.join(tmp, '%03d.png'), '-vf', 'format=yuv420p', '-c:v', 'libx264', '-crf', '21', '-movflags', '+faststart', '-an', path.join(saida, id + '.mp4')]);
  execFileSync('sips', ['-s', 'format', 'jpeg', '-s', 'formatOptions', '88', path.join(tmp, String(n - 1).padStart(3, '0') + '.png'), '--out', path.join(saida, id + '.jpg')], { stdio: 'ignore' });
  fs.rmSync(tmp, { recursive: true }); fs.unlinkSync(path.join(saida, id + '_f.html'));
  console.log(id);
}
