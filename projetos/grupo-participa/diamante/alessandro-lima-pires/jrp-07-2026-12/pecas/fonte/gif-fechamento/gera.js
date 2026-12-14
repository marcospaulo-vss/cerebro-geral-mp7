// GIFs de grupo do fechamento do carrinho do ALP (14/12, fecha 23h59), para os grupos antigos. Ordem do MP 14/12: urgência, sem valores, sempre o link, mais GIF que foto.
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
// 11h54 · último dia: relógio girando até 23h59
alp_fech_1154: `<style>body{background:radial-gradient(circle at 50% 40%,#1d2a4a 0%,#0d1426 62%)}
.t1{position:absolute;left:60px;right:60px;top:170px;font-size:110px;font-weight:900;line-height:.95;letter-spacing:-.03em}
.rl{position:absolute;left:340px;top:470px;width:400px;height:400px;border-radius:50%;border:14px solid #E9B949;animation:pop .6s .5s both}
.rl i{position:absolute;left:50%;bottom:50%;width:12px;margin-left:-6px;border-radius:6px;background:#fff;transform-origin:50% 100%}
.rl .h{height:120px;animation:gira 3.4s .6s ease-in-out forwards;transform:rotate(0deg)}@keyframes gira{to{transform:rotate(-2deg)}}
.rl .m{height:165px;background:#E9B949;transform:rotate(0deg);animation:giram 3.4s .6s ease-in forwards}@keyframes giram{to{transform:rotate(-6deg) rotate(-1080deg)}}
.rl b{position:absolute;left:50%;top:50%;width:34px;height:34px;margin:-17px;border-radius:50%;background:#F2423A}
.band{position:absolute;left:0;right:0;top:960px;background:#F2423A;padding:26px 60px;font-weight:900;font-size:52px;letter-spacing:.06em;text-align:center}</style>
<div class="logo" style="left:60px;top:50px;transform:scale(.7);transform-origin:left top"></div>
<div class="t1 an" style="animation-delay:.1s">Hoje é o<br><span class="g">último dia.</span></div>
<div class="rl"><i class="h"></i><i class="m"></i><b></b></div>
<div class="band an" style="animation-delay:2.4s">FECHA HOJE · 23H59</div>${rod()}`,
// 14h54 · o maior inimigo: barra do patrimônio sendo comida pelo inventário
alp_fech_1454: `<style>body{background:#f3eee3;color:#0d1426}
.q{position:absolute;left:60px;right:60px;top:130px;font-size:80px;font-weight:900;line-height:1.02;letter-spacing:-.02em}
.lb{position:absolute;left:60px;font-size:34px;font-weight:800;letter-spacing:.14em}
.br{position:absolute;left:60px;right:60px;height:110px;border-radius:22px;background:#d8d0bf;overflow:hidden}
.br i{position:absolute;left:0;top:0;bottom:0;width:100%;background:#0d1426;animation:come 2.6s 1s ease-in forwards}@keyframes come{to{width:38%}}
.br em{position:absolute;right:0;top:0;bottom:0;width:0;background:#F2423A;animation:cresce 2.6s 1s ease-in forwards}@keyframes cresce{to{width:62%}}
.s{position:absolute;left:60px;right:60px;top:1010px;font-size:46px;font-weight:700;line-height:1.15}</style>
<div class="q an" style="animation-delay:.1s">"O inventário é hoje o <span class="r">maior inimigo</span> da família brasileira."</div>
<div class="lb" style="top:640px">O PATRIMÔNIO DA SUA FAMÍLIA</div><div class="br" style="top:700px"><i></i><em></em></div>
<div class="lb r an" style="top:840px;animation-delay:2.2s">O QUE O INVENTÁRIO LEVA</div>
<div class="s an" style="animation-delay:3s">Não precisa ser assim. <b>Fecha hoje, 23h59.</b></div>${rod('#0d1426')}`,
// 17h54 · decidir junto: você + quem decide com você se ligam
alp_fech_1754: `<style>body{background:#E9B949;color:#0d1426}
.h{position:absolute;left:60px;right:60px;top:130px;font-size:100px;font-weight:900;line-height:.95;letter-spacing:-.03em}
.c{position:absolute;top:560px;width:330px;height:330px;border-radius:50%;background:#0d1426;color:#E9B949;display:flex;align-items:center;justify-content:center;text-align:center;font-size:44px;font-weight:800;line-height:1.05;padding:30px;animation:pop .6s both}
.ln{position:absolute;left:420px;top:715px;height:20px;width:0;background:#0d1426;border-radius:10px;animation:liga 1s 1.6s ease-out forwards}@keyframes liga{to{width:240px}}
.cr{position:absolute;left:490px;top:665px;font-size:110px;opacity:0;animation:pop .6s 2.6s forwards}
.s{position:absolute;left:60px;right:60px;top:1000px;font-size:50px;font-weight:800;line-height:1.1;text-align:center}</style>
<div class="h an" style="animation-delay:.1s">Essa decisão não<br>se toma sozinho.</div>
<div class="c" style="left:90px;animation-delay:.6s">VOCÊ</div><div class="c" style="left:660px;animation-delay:1s">QUEM DECIDE COM VOCÊ</div>
<div class="ln"></div><div class="cr">❤️</div>
<div class="s an" style="animation-delay:3s">Olhem juntos hoje. Fecha às 23h59.</div>${rod('#0d1426')}`,
// 19h54 · faltam 4 horas: contagem regressiva
alp_fech_1954: `<style>body{background:#0d1426}
.tg{position:absolute;left:0;right:0;top:220px;text-align:center}.tg span{display:inline-block;background:#F2423A;font-weight:900;font-size:40px;letter-spacing:.12em;padding:14px 30px;border-radius:12px;animation:pulsa 1s infinite}
.n{position:absolute;left:0;right:0;top:400px;text-align:center;font-size:190px;font-weight:900;letter-spacing:-.02em;color:#E9B949;font-variant-numeric:tabular-nums}
.h{position:absolute;left:60px;right:60px;top:760px;text-align:center;font-size:66px;font-weight:900;line-height:1.05}
.s{position:absolute;left:60px;right:60px;top:1000px;text-align:center;font-size:40px;font-weight:600;color:#aab3c8}</style>
<div class="logo" style="left:60px;top:50px;transform:scale(.7);transform-origin:left top"></div>
<div class="tg"><span>FALTAM 4 HORAS</span></div><div class="n" id="n">04:05:00</div>
<div class="h an" style="animation-delay:.5s">Quem não se planeja é <span class="g">engolido pelo sistema.</span></div>
<div class="s an" style="animation-delay:1.2s">Sessão de Viabilidade · fecha hoje, 23h59</div>${rod()}
<script>window.quadro=t=>{const s=14700-Math.floor(t/1000);const h=Math.floor(s/3600),m=Math.floor(s%3600/60),x=s%60;document.getElementById('n').textContent=[h,m,x].map(v=>String(v).padStart(2,'0')).join(':')}</script>`,
// 21h54 · a água subindo
alp_fech_2154: `<style>body{background:#0d1426}
.ag{position:absolute;left:0;right:0;bottom:0;height:300px;background:linear-gradient(180deg,#2f7fd1,#164a86);animation:sobe 3.2s .4s ease-in forwards}@keyframes sobe{to{height:900px}}
.ag:before{content:"";position:absolute;left:0;right:0;top:-24px;height:48px;background:radial-gradient(ellipse at 50% 100%,#2f7fd1 60%,transparent 62%) 0 0/120px 48px repeat-x}
.h1{position:absolute;left:60px;right:60px;top:170px;font-size:92px;font-weight:900;line-height:1}
.h2{position:absolute;left:60px;right:60px;top:420px;font-size:92px;font-weight:900;line-height:1;color:#E9B949}
.tg{position:absolute;left:60px;top:1000px;background:#F2423A;font-weight:900;font-size:46px;letter-spacing:.1em;padding:14px 30px;border-radius:12px;z-index:2}</style>
<div class="ag"></div>
<div class="h1 an" style="animation-delay:.1s">A água tá<br>no joelho.</div>
<div class="h2 an" style="animation-delay:1.6s">Daqui a pouco,<br>no seu pescoço.</div>
<div class="tg an" style="animation-delay:2.6s">FALTAM 2 HORAS · 23H59</div>${rod()}`,
// 22h54 · última hora: foto + 60:00
alp_fech_2254: `<style>.ft{position:absolute;inset:0;background:url(foto_estudio.jpg) center 18%/cover}.sh{position:absolute;inset:0;background:linear-gradient(180deg,rgba(13,20,38,.05) 25%,rgba(13,20,38,.97) 62%)}
.tg{position:absolute;left:60px;top:660px;background:#F2423A;font-weight:900;font-size:38px;letter-spacing:.1em;padding:12px 24px;border-radius:12px;animation:pulsa 1s infinite}
.n{position:absolute;left:60px;top:730px;font-size:220px;font-weight:900;font-variant-numeric:tabular-nums;color:#E9B949}
.h{position:absolute;left:60px;right:60px;top:1010px;font-size:60px;font-weight:900;line-height:1.05}</style>
<div class="ft"></div><div class="sh"></div><div class="tg">ÚLTIMA HORA</div><div class="n" id="n">60:00</div>
<div class="h an" style="animation-delay:.6s">À meia-noite, <span class="g">sai do ar.</span></div>${rod()}
<script>window.quadro=t=>{const s=3600-Math.floor(t/1000);document.getElementById('n').textContent=String(Math.floor(s/60)).padStart(2,'0')+':'+String(s%60).padStart(2,'0')}</script>`,
// 23h24 · 30 minutos: anel se esvaziando
alp_fech_2324: `<style>body{background:radial-gradient(circle at 50% 40%,#1d2a4a 0%,#0d1426 62%)}
.an2{position:absolute;left:290px;top:230px;width:500px;height:500px;border-radius:50%;background:conic-gradient(#E9B949 var(--p),#24314f 0);display:flex;align-items:center;justify-content:center}
.an2:after{content:"";position:absolute;inset:40px;border-radius:50%;background:#0d1426}
.an2 b{position:relative;z-index:2;font-size:150px;font-weight:900;color:#fff;line-height:.9;text-align:center}.an2 small{display:block;font-size:40px;letter-spacing:.14em;color:#E9B949}
.h{position:absolute;left:60px;right:60px;top:830px;text-align:center;font-size:62px;font-weight:900;line-height:1.05}</style>
<div class="an2" id="a" style="--p:50%"><b>30<small>MINUTOS</small></b></div>
<div class="h an" style="animation-delay:.6s">Ou você olha a festa acontecer,<br><span class="g">ou defende o seu patrimônio.</span></div>${rod()}
<script>window.quadro=t=>{document.getElementById('a').style.setProperty('--p',(50-t/4000*12)+'%')}</script>`,
// 23h45 · últimos minutos: cadeado fechando
alp_fech_2345: `<style>body{background:#0d1426}
.cd{position:absolute;left:390px;top:260px;width:300px;height:400px}
.ar{position:absolute;left:55px;top:0;width:190px;height:200px;border:34px solid #E9B949;border-bottom:none;border-radius:95px 95px 0 0;animation:fecha .5s 2.2s ease-in forwards;transform:translateY(-60px)}@keyframes fecha{to{transform:translateY(0)}}
.cp{position:absolute;left:0;top:170px;width:300px;height:230px;border-radius:30px;background:#E9B949}.cp:after{content:"";position:absolute;left:125px;top:70px;width:50px;height:90px;border-radius:25px;background:#0d1426}
.n{position:absolute;left:0;right:0;top:720px;text-align:center;font-size:120px;font-weight:900;color:#F2423A;font-variant-numeric:tabular-nums}
.h{position:absolute;left:60px;right:60px;top:900px;text-align:center;font-size:58px;font-weight:800;line-height:1.1}</style>
<div class="cd"><div class="ar"></div><div class="cp"></div></div><div class="n" id="n">14:00</div>
<div class="h an" style="animation-delay:.6s">Você pode ir embora,<br><span class="g">mas o seu legado fica.</span></div>${rod()}
<script>window.quadro=t=>{const s=840-Math.floor(t/1000);document.getElementById('n').textContent=String(Math.floor(s/60)).padStart(2,'0')+':'+String(s%60).padStart(2,'0')}</script>`,
};
fs.mkdirSync(saida, { recursive: true });
for (const f of ['logo.png', 'foto_estudio.jpg']) fs.copyFileSync(path.join(H, f), path.join(saida, f));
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
