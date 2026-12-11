// tipo: script · atualizado: 2026-12-11
// GIFs do Dia 5 (encontro no Zoom 17h, 11/12). Base: noite4/gif/gera.js
// GIFs do Dia 4 do sem-07 (nova oportunidade). Pedido do MP (10/12): "o GIF está tudo a mesma coisa, bora diferenciar".
// Um modelo por horário (padrão aprovado em 08/12, gerador do ALP gif-dia2): calendário, enquete, dúvidas chegando, cartas, encaminhar,
// notificação do YouTube, contagem, avatar ao vivo, barra, chat da live, agradecimento. Foto parada, só texto e elementos se mexem.
// Uso: node gera.js <saida> [ids...]  →  sem_07_n4_<id>.mp4 (1080x1350, 12 qps, 4 s) e .jpg
const fs = require('fs'), path = require('path'), { execFileSync } = require('child_process');
const [saida, ...so] = process.argv.slice(2); const H = __dirname;
const R = path.resolve(H, '../../../../');  // sem-07-2026-12
const FOT = path.resolve(R, '../referencias/fotos'), MAR = path.join(R, 'painel/marca');
const chrome = '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome';
const FPS = 12, SEG = 4;
const base = `@font-face{font-family:N;src:url(neuetra-400.woff2);font-weight:400}@font-face{font-family:N;src:url(neuetra-500.woff2);font-weight:500}
@font-face{font-family:N;src:url(neuetra-700.woff2);font-weight:700 900}
*{margin:0;padding:0;box-sizing:border-box}html,body{width:1080px;height:1350px;overflow:hidden;font-family:N,sans-serif;color:#fff;background:#141c26;position:relative}
.o{color:#ee7d31}.se{font-family:"Instrument Serif",serif;font-style:italic;font-weight:400}
.logo{position:absolute;width:86px;height:86px;background:url(sem-simbolo.svg) center/contain no-repeat;filter:brightness(0) invert(1)}
.rod{position:absolute;bottom:46px;font-size:24px;line-height:1.15;letter-spacing:.04em}.rod b{font-weight:700}
@keyframes in{from{opacity:0;transform:translateY(40px)}to{opacity:1;transform:none}}@keyframes pop{0%{transform:scale(.3);opacity:0}70%{transform:scale(1.1);opacity:1}100%{transform:scale(1);opacity:1}}
@keyframes pulsa{0%,100%{opacity:1}50%{opacity:.25}}@keyframes brilho{from{transform:translateX(-150%) skewX(-20deg)}to{transform:translateX(1200%) skewX(-20deg)}}
.an{opacity:0;animation:in .6s ease-out forwards}`;
const rod = (c = '#fff') => `<div class="rod" style="left:60px;color:${c}"><b>ELAINE</b><br>MONTENEGRO</div><div class="rod" style="right:60px;text-align:right;color:${c}"><b>ESTRUTURAÇÃO</b><br>PATRIMONIAL DA FAMÍLIA</div>`;
const av = (s, f = 'f2.jpg', x = '') => `<div style="width:${s}px;height:${s}px;border-radius:50%;background:url(${f}) center 18%/140%;flex:none;${x}"></div>`;
const P = {
// 11h57 · calendário: página vira para HOJE 17H, carimbo ZOOM
sem_07_n5_z01b: `<style>body{background:#f3efe8;color:#141c26}.cal{position:absolute;left:170px;top:150px;width:740px;height:700px;background:#fff;border-radius:34px;box-shadow:0 30px 70px rgba(20,28,38,.25);overflow:hidden;text-align:center}
.cal .top{background:#2d8cff;color:#fff;font-weight:700;font-size:44px;letter-spacing:.18em;padding:34px}.cal .d{font-size:300px;font-weight:900;line-height:1;margin-top:30px}.cal .w{font-size:46px;font-weight:700;letter-spacing:.14em;color:#3c4550}
.fl{position:absolute;left:170px;top:150px;width:740px;height:700px;background:#fff;border-radius:34px;text-align:center;transform-origin:top;animation:vira .8s .5s ease-in forwards;box-shadow:0 10px 30px rgba(0,0,0,.15)}
.fl .top{background:#3c4550;color:#fff;font-weight:700;font-size:44px;letter-spacing:.18em;padding:34px;border-radius:34px 34px 0 0}.fl .d{font-size:300px;font-weight:900;line-height:1;margin-top:30px;color:#9aa}
@keyframes vira{to{transform:perspective(1400px) rotateX(-100deg);opacity:0}}
.st{position:absolute;left:430px;top:690px;transform:rotate(-10deg) scale(3);opacity:0;border:8px solid #ee7d31;color:#ee7d31;font-weight:900;font-size:44px;letter-spacing:.08em;padding:14px 26px;border-radius:14px;background:#fff;white-space:nowrap;animation:carimbo .35s 1.6s ease-in forwards}
@keyframes carimbo{to{transform:rotate(-10deg) scale(1);opacity:1}}
.t{position:absolute;left:60px;right:60px;top:940px;text-align:center;font-size:64px;font-weight:700;line-height:1.1}</style>
<div class="cal"><div class="top">ENCONTRO NO ZOOM</div><div class="d">17h</div><div class="w">SEXTA · HOJE</div></div>
<div class="fl"><div class="top">DEZEMBRO</div><div class="d">11</div></div>
<div class="st">TIRE SUAS DÚVIDAS</div>
<div class="t an" style="animation-delay:2.2s">Leve a sua dúvida <span class="se o">para a Dra. Elaine.</span></div>${rod('#141c26')}`,
// 14h27 · enquete
sem_07_n5_z02: `<style>body{background:#2d8cff}.h{position:absolute;left:60px;right:60px;top:110px;font-size:104px;font-weight:900;line-height:.95;letter-spacing:-.02em}
.pl{position:absolute;left:60px;right:60px;top:440px;background:#fff;color:#111b21;border-radius:30px;padding:40px 44px;box-shadow:0 30px 70px rgba(0,0,0,.25)}
.pl small{display:block;color:#667781;font-size:26px;font-weight:700;letter-spacing:.06em}.pl .q{font-size:44px;font-weight:700;margin:10px 0 24px}
.op{margin:18px 0}.op span{font-size:32px}.op .b{height:18px;border-radius:9px;background:#e9edef;margin-top:10px;overflow:hidden}.op .b i{display:block;height:100%;width:0;background:#25d366;animation:enche 2.4s ease-out forwards}
@keyframes enche{to{width:var(--w)}}</style>
<div class="h an">Qual é a <span class="se">sua dúvida?</span></div>
<div class="pl an" style="animation-delay:.4s"><small>ENQUETE · ENCONTRO NO ZOOM, 17H</small><div class="q">Qual destas dúvidas é a sua?</div>
<div class="op"><span>Meu patrimônio é pequeno. Serve?</span><div class="b"><i style="--w:72%;animation-delay:.9s"></i></div></div>
<div class="op"><span>Imóvel em outro estado</span><div class="b"><i style="--w:44%;animation-delay:1.1s"></i></div></div>
<div class="op"><span>Já fiz testamento ou doação</span><div class="b"><i style="--w:35%;animation-delay:1.3s"></i></div></div>
<div class="op"><span>A família ainda não sabe</span><div class="b"><i style="--w:58%;animation-delay:1.5s"></i></div></div></div>
<div class="rod" style="left:60px"><b>VOTE</b><br>AQUI EMBAIXO</div>`,
// 15h57 · celular instalando o Zoom (barra de download)
sem_07_n5_z03: `<style>.ph{position:absolute;left:300px;top:120px;width:480px;height:880px;border-radius:60px;background:#0e141b;border:14px solid #2a3542;box-shadow:0 40px 80px rgba(0,0,0,.4)}
.ic{position:absolute;left:150px;top:200px;width:180px;height:180px;border-radius:44px;background:#2d8cff;display:flex;align-items:center;justify-content:center;animation:pop .6s .2s both}
.ic i{width:96px;height:64px;background:#fff;border-radius:16px;position:relative}.ic i:after{content:"";position:absolute;right:-34px;top:12px;border:20px solid transparent;border-left:30px solid #fff;border-right:0}
.nm{position:absolute;left:0;right:0;top:420px;text-align:center;font-size:44px;font-weight:700}.br{position:absolute;left:70px;right:70px;top:520px;height:22px;border-radius:11px;background:#2a3542;overflow:hidden}
.br i{display:block;height:100%;width:0;background:#2d8cff;animation:dl 2.2s .5s ease-in-out forwards}@keyframes dl{to{width:100%}}
.ok{position:absolute;left:0;right:0;top:580px;text-align:center;font-size:40px;font-weight:700;color:#25d366;opacity:0;animation:in .4s 2.8s forwards}
.h{position:absolute;left:60px;right:60px;top:1050px;text-align:center;font-size:66px;font-weight:900;line-height:1.05}</style>
<div class="ph"><div class="ic"><i></i></div><div class="nm">Zoom</div><div class="br"><i></i></div><div class="ok">✓ PRONTO</div></div>
<div class="h an" style="animation-delay:.3s">Falta 1 hora.<br><span class="se o">Instale o Zoom agora.</span></div>${rod()}`,
// 16h27 · contagem 30:00
sem_07_n5_z04: `<style>.ft{position:absolute;inset:0;background:url(f2.jpg) center 15%/cover}.sh{position:absolute;inset:0;background:linear-gradient(180deg,rgba(20,28,38,.05) 25%,rgba(20,28,38,.97) 66%)}
.n{position:absolute;left:0;right:0;top:770px;text-align:center;font-size:220px;font-weight:900;letter-spacing:-.02em;font-variant-numeric:tabular-nums}
.h{position:absolute;left:60px;right:60px;top:1030px;text-align:center;font-size:58px;font-weight:700;line-height:1.1}</style>
<div class="ft"></div><div class="sh"></div><div class="n" id="n">30:00</div>
<div class="h an" style="animation-delay:.6s">e eu te espero <span class="se o">no Zoom.</span></div>${rod()}
<script>window.quadro=t=>{const s=1800-Math.floor(t/1000);document.getElementById('n').textContent=String(Math.floor(s/60)).padStart(2,'0')+':'+String(s%60).padStart(2,'0')}</script>`,
// 16h57 · tela do Zoom: grade de participantes entrando, Elaine em destaque, AO VIVO
sem_07_n5_z05: `<style>body{background:#1a1a1a}.top{position:absolute;left:0;right:0;top:0;height:90px;background:#242424;display:flex;align-items:center;padding:0 40px;font-size:30px;font-weight:700;color:#ccc}
.lv{margin-left:auto;background:#e02424;color:#fff;padding:8px 20px;border-radius:10px;animation:pulsa 1s infinite}
.big{position:absolute;left:40px;right:40px;top:120px;height:600px;border-radius:20px;background:url(f1.jpg) center 20%/cover;border:6px solid #2d8cff}
.big b{position:absolute;left:20px;bottom:20px;background:rgba(0,0,0,.6);padding:8px 18px;border-radius:8px;font-size:30px}
.g{position:absolute;left:40px;right:40px;top:750px;display:grid;grid-template-columns:repeat(4,1fr);gap:16px}
.g div{height:150px;border-radius:14px;background:#2f2f2f;display:flex;align-items:center;justify-content:center;font-size:54px;font-weight:700;color:#fff;opacity:0;animation:pop .4s forwards}
.h{position:absolute;left:60px;right:60px;top:1110px;text-align:center;font-size:62px;font-weight:900;line-height:1.05}</style>
<div class="top">Encontro · Seminário de Estruturação Patrimonial<span class="lv">● AO VIVO</span></div>
<div class="big"><b>Dra. Elaine Montenegro</b></div>
<div class="g"><div style="background:#7b5cd6;animation-delay:.4s">MA</div><div style="background:#d6795c;animation-delay:.8s">JS</div><div style="background:#3fa37a;animation-delay:1.2s">AR</div><div style="background:#c9a227;animation-delay:1.6s">+ você</div></div>
<div class="h an" style="animation-delay:2s">A sala está aberta. <span class="se o">Entre agora.</span></div>`,
// 17h09 · ainda dá tempo: foto e porta entreaberta
sem_07_n5_z06: `<style>.ft{position:absolute;inset:0;background:url(f3.jpg) center 15%/cover}.sh{position:absolute;inset:0;background:linear-gradient(180deg,rgba(20,28,38,.1) 30%,rgba(20,28,38,.96) 70%)}
.pl{position:absolute;left:60px;top:70px;background:#e02424;color:#fff;font-weight:900;font-size:40px;letter-spacing:.06em;padding:16px 30px;border-radius:40px;animation:pulsa 1s infinite}
.big{position:absolute;left:60px;right:60px;top:820px;font-size:118px;font-weight:900;line-height:.95;letter-spacing:-.02em}
.sub{position:absolute;left:60px;right:60px;top:1080px;font-size:44px;font-weight:700}</style>
<div class="ft"></div><div class="sh"></div><div class="pl">● AO VIVO NO ZOOM</div>
<div class="big an" style="animation-delay:.4s">Ainda dá<br><span class="se o">tempo.</span></div>
<div class="sub an" style="animation-delay:1.4s">Entre agora e traga a sua dúvida.</div>${rod()}`,
};
fs.mkdirSync(saida, { recursive: true });
const cp = (a, b) => fs.copyFileSync(a, path.join(saida, b));
cp(path.join(FOT, 'elaine_estudio_sorriso_1.jpg'), 'f1.jpg'); cp(path.join(FOT, 'elaine_estudio_sorriso_2.jpg'), 'f2.jpg'); cp(path.join(FOT, 'elaine_estudio_sorriso_3.jpg'), 'f3.jpg');
for (const w of ['400', '500', '700']) cp(path.join(MAR, `neuetra-${w}.woff2`), `neuetra-${w}.woff2`); cp(path.join(MAR, 'sem-simbolo.svg'), 'sem-simbolo.svg');
for (const [id, corpo] of Object.entries(P)) {
  if (so.length && !so.includes(id)) continue;
  const tmp = fs.mkdtempSync(path.join(saida, id + '_')); const n = FPS * SEG;
  for (let k = 0; k < n; k++) {
    const t = Math.round(k * 1000 / FPS);
    const html = `<!doctype html><html><head><meta charset="utf-8"><link href="https://fonts.googleapis.com/css2?family=Instrument+Serif:ital@0;1&display=block" rel="stylesheet"><style>${base}</style></head><body>${corpo}
<script>document.fonts.ready.then(()=>{document.getAnimations().forEach(a=>{a.pause();a.currentTime=${t}});window.quadro&&window.quadro(${t})})</script></body></html>`;
    const f = path.join(saida, id + '_f.html'); fs.writeFileSync(f, html);
    execFileSync(chrome, ['--headless=new', '--disable-gpu', '--hide-scrollbars', '--allow-file-access-from-files', '--window-size=1080,1350', '--virtual-time-budget=4000', '--screenshot=' + path.join(tmp, String(k).padStart(3, '0') + '.png'), 'file://' + f], { stdio: 'ignore' });
  }
  execFileSync('ffmpeg', ['-y', '-loglevel', 'error', '-framerate', String(FPS), '-i', path.join(tmp, '%03d.png'), '-vf', 'format=yuv420p', '-c:v', 'libx264', '-crf', '21', '-movflags', '+faststart', '-an', path.join(saida, id + '.mp4')]);
  execFileSync('sips', ['-s', 'format', 'jpeg', '-s', 'formatOptions', '88', path.join(tmp, String(n - 1).padStart(3, '0') + '.png'), '--out', path.join(saida, id + '.jpg')], { stdio: 'ignore' });
  fs.rmSync(tmp, { recursive: true }); fs.unlinkSync(path.join(saida, id + '_f.html')); console.log(id);
}
