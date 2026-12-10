// tipo: script · atualizado: 2026-12-10
// GIFs dos grupos antigos do Meteórico da base (Onda 3 HT34), no padrão aprovado em 08/12 (um modelo por horário, foto parada,
// só texto e elementos se mexem). Identidade do HT sem citar Holding Total: fundo escuro, laranja #ff7a1a, Montserrat.
// Saída: <id>.mp4 (1080x1350, 12 qps, 4 s, para gifPlayback no SendFlow) e <id>.jpg (último quadro).
// Uso: node gera-gif.js <saida> [ids...]   (N do 21h15: variável N=123)
const fs = require('fs'), path = require('path'), { execFileSync } = require('child_process');
const [s0, ...so] = process.argv.slice(2); const saida = path.resolve(s0); const H = __dirname, N = process.env.N || '0';
const chrome = '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome';
const FPS = 12, SEG = 4;
const base = `*{margin:0;padding:0;box-sizing:border-box}html,body{width:1080px;height:1350px;overflow:hidden;font-family:Montserrat,sans-serif;color:#fff;background:#0b0d0c;position:relative}
.o{color:#ff7a1a}.fundo{position:absolute;inset:0;background:radial-gradient(circle at 50% 30%,#2e3633 0,#161b19 50%,#0b0d0c 100%)}
.rod{position:absolute;left:60px;right:60px;bottom:46px;display:flex;justify-content:space-between;font-size:24px;letter-spacing:.12em;color:#9aa39f;font-weight:600}
@keyframes in{from{opacity:0;transform:translateY(40px)}to{opacity:1;transform:none}}@keyframes pop{0%{transform:scale(.3);opacity:0}70%{transform:scale(1.1);opacity:1}100%{transform:scale(1);opacity:1}}
@keyframes pulsa{0%,100%{transform:scale(1)}50%{transform:scale(1.05)}}@keyframes brilho{from{transform:translateX(-150%) skewX(-20deg)}to{transform:translateX(900%) skewX(-20deg)}}
.an{opacity:0;animation:in .6s ease-out forwards}`;
const rod = `<div class="rod"><span>PROF. MARCIO</span><span>SÓ PARA ALUNOS E EX-ALUNOS</span></div>`;
const av = (s, extra = '') => `<div style="width:${s}px;height:${s}px;border-radius:50%;overflow:hidden;background:#2e3633;flex:none;${extra}"><img src="DSC02022_t.png" style="width:${s * 1.5}px;margin-left:${-s * .25}px;margin-top:${s * .02}px"></div>`;
const P = {
// 18h: convite. Cartão de convite do WhatsApp subindo, botão pulsando.
met_grupo_1800: `<style>.h{position:absolute;left:60px;right:60px;top:110px;font-size:88px;font-weight:800;line-height:1.02;letter-spacing:-.02em}
.card{position:absolute;left:90px;right:90px;top:1400px;background:#1f2c34;border-radius:34px;padding:50px 50px 44px;text-align:center;box-shadow:0 30px 80px rgba(0,0,0,.6);animation:sobe .8s .9s cubic-bezier(.2,1.2,.4,1) forwards}
@keyframes sobe{to{top:520px}}.card small{display:block;color:#8696a0;font-size:28px;font-weight:600;margin-bottom:26px}
.card .nm{font-size:46px;font-weight:800;margin-top:26px;line-height:1.1}.card .mt{font-size:28px;color:#8696a0;margin-top:10px}
.bt{margin-top:34px;background:#00a884;color:#0b141a;font-size:40px;font-weight:800;border-radius:60px;padding:24px;animation:pulsa 1s 2.2s infinite}
.pt{position:absolute;left:60px;right:60px;top:1130px;text-align:center;font-size:38px;font-weight:700}</style>
<div class="fundo"></div>
<div class="h an" style="animation-delay:.1s">O modelo de<br>três células <span class="o">mudou.</span></div>
<div class="card"><small>Convite para grupo do WhatsApp</small>${av(190, 'margin:0 auto;border:6px solid #ff7a1a')}<div class="nm">Holding em 2027 | Prof. Marcio</div><div class="mt">Grupo fechado · só alunos e ex-alunos</div><div class="bt">Entrar no grupo</div></div>
<div class="pt an" style="animation-delay:2.6s">Sexta, 11/12, às 9h, eu explico lá dentro. <span class="o">A porta fecha 8h30.</span></div>${rod}`,
// 21h15: prova de entrada. Contador subindo até N.
met_grupo_2115: `<style>.t1{position:absolute;left:60px;right:60px;top:150px;font-size:58px;font-weight:600;line-height:1.15}
.num{position:absolute;left:0;right:0;top:300px;text-align:center;font-size:330px;font-weight:800;letter-spacing:-.04em;color:#ff7a1a;text-shadow:0 0 40px rgba(255,122,26,.45)}
.lb{position:absolute;left:0;right:0;top:680px;text-align:center;font-size:66px;font-weight:800}
.avs{position:absolute;left:0;right:0;top:820px;display:flex;justify-content:center}.avs div{width:110px;height:110px;border-radius:50%;border:6px solid #0b0d0c;margin-left:-26px;background:#3a4440;opacity:0;animation:pop .4s ease-out forwards}
.c{position:absolute;left:60px;right:60px;top:1020px;text-align:center;font-size:44px;font-weight:600;line-height:1.25}</style>
<div class="fundo"></div><div class="t1 an">No grupo dos alunos, agora:</div>
<div class="num" id="num">0</div><div class="lb an" style="animation-delay:1.8s">colegas já entraram</div>
<div class="avs">${[0, 1, 2, 3, 4, 5].map(i => `<div style="animation-delay:${.6 + i * .2}s;background:hsl(${20 + i * 25},12%,${28 + i * 4}%)"></div>`).join('')}<div style="animation-delay:1.8s;background:#ff7a1a;color:#0b0d0c;font-weight:800;font-size:34px;display:flex;align-items:center;justify-content:center">+</div></div>
<div class="c an" style="animation-delay:2.4s">O primeiro vídeo já está lá.<br><span class="o">Amanhã cedo entra o segundo.</span></div>${rod}
<script>window.quadro=t=>{const f=Math.min(Math.max((t-300)/1800,0),1);document.getElementById('num').textContent=Math.round(${N}*(1-Math.pow(1-f,3)))}</script>`,
// Quarta 12h: notificação de vídeo novo caindo, com a fala do fisco.
met_grupo_qua_1200: `<style>.nt{position:absolute;left:60px;right:60px;top:-300px;background:#fff;color:#111;border-radius:34px;padding:34px;display:flex;gap:28px;box-shadow:0 20px 60px rgba(0,0,0,.5);animation:desce .7s .3s cubic-bezier(.2,1.3,.4,1) forwards}
@keyframes desce{to{top:130px}}.l1{display:flex;justify-content:space-between;color:#667;font-size:26px;font-weight:600}.l1 span{color:#00a884;font-weight:800}
.l2{font-size:36px;font-weight:800;margin-top:8px;line-height:1.15}.l3{font-size:30px;margin-top:8px;color:#333}
.big{position:absolute;left:60px;right:60px;top:600px;font-size:120px;font-weight:800;line-height:.98;letter-spacing:-.03em}
.sub{position:absolute;left:60px;right:60px;top:960px;font-size:44px;font-weight:600;line-height:1.25}</style>
<div class="fundo"></div>
<div class="nt">${av(120)}<div style="flex:1"><div class="l1"><span>WhatsApp · Holding em 2027</span>agora</div><div class="l2">Prof. Marcio: vídeo 2 no ar</div><div class="l3">"O fisco mudou de comportamento"</div></div></div>
<div class="big an" style="animation-delay:1.2s">O fisco<br><span class="o">mudou.</span></div>
<div class="sub an" style="animation-delay:2s">A mira dele é a holding feita no improviso.<br><span class="o">Sexta, 9h, eu explico. A porta fecha 8h30.</span></div>${rod}`,
// Quinta 9h (grupo exclusivo): vídeo 3 no ar, a pergunta dos bilionários (sem a palavra "aula").
met_grupo_qui_0900: `<style>.pill{position:absolute;left:60px;top:200px;background:#ff7a1a;color:#111;font-size:40px;font-weight:800;border-radius:60px;padding:16px 36px;animation:pop .6s .2s both}
.big{position:absolute;left:60px;right:60px;top:340px;font-size:112px;font-weight:800;line-height:1.0;letter-spacing:-.03em}
.n3{position:absolute;right:-40px;bottom:120px;font-size:760px;font-weight:800;line-height:1;color:#ff7a1a;opacity:.13}
.sub{position:absolute;left:60px;right:60px;top:930px;font-size:46px;font-weight:600;line-height:1.25}</style>
<div class="fundo"></div><div class="n3">3</div>
<div class="pill">VÍDEO 3 NO AR · 3 MIN</div>
<div class="big an" style="animation-delay:.8s">Será que todo bilionário <span class="o">já doou as cotas?</span></div>
<div class="sub an" style="animation-delay:1.8s">Amanhã, 9h, eu respondo aqui no grupo.</div>${rod}`,
// Quinta 12h (grupos antigos): a porta fecha amanhã. Cadeado e relógio da porta.
met_grupo_qui_1200: `<style>.t1{position:absolute;left:60px;right:60px;top:140px;font-size:54px;font-weight:600;line-height:1.2;color:#c9d0cd}
.big{position:absolute;left:60px;right:60px;top:300px;font-size:150px;font-weight:800;line-height:.95;letter-spacing:-.04em}
.bar{position:absolute;left:60px;right:60px;top:760px;height:34px;border-radius:30px;background:#2e3633;overflow:hidden}.bar i{display:block;height:100%;width:100%;background:#ff7a1a;animation:esv 3s .6s ease-in forwards}
@keyframes esv{to{width:18%}}.bl{position:absolute;left:60px;right:60px;top:820px;display:flex;justify-content:space-between;font-size:30px;color:#9aa39f;font-weight:700}
.sub{position:absolute;left:60px;right:60px;top:930px;font-size:46px;font-weight:600;line-height:1.25}</style>
<div class="fundo"></div>
<div class="t1 an" style="animation-delay:.1s">Grupo dos alunos · Holding em 2027</div>
<div class="big an" style="animation-delay:.4s">A porta<br>fecha<br><span class="o">amanhã.</span></div>
<div class="bar"><i></i></div><div class="bl"><span>HOJE</span><span class="o">SEXTA, 8H30</span></div>
<div class="sub an" style="animation-delay:2.2s">Às 9h eu explico o que mudou no modelo de três células. <span class="o">Só lá dentro.</span></div>${rod}`,
// Quinta 21h (grupos antigos): último dia (ordem dele 10/12 8h06, era "última noite"). Relógio, convite e botão pulsando.
met_grupo_qui_2100: `<style>.lua{position:absolute;right:90px;top:110px;width:170px;height:170px;border-radius:50%;border:12px solid #ff7a1a;animation:pop .7s .2s both}.lua:after{content:"";position:absolute;left:67px;top:22px;width:12px;height:60px;background:#ff7a1a;border-radius:6px;transform-origin:6px 58px;animation:gira 3s linear infinite}@keyframes gira{to{transform:rotate(360deg)}}
.big{position:absolute;left:60px;right:60px;top:300px;font-size:170px;font-weight:800;line-height:.92;letter-spacing:-.04em}
.sub{position:absolute;left:60px;right:60px;top:690px;font-size:48px;font-weight:600;line-height:1.25}
.bt{position:absolute;left:120px;right:120px;top:960px;background:#00a884;color:#0b141a;text-align:center;font-size:46px;font-weight:800;border-radius:70px;padding:30px;opacity:0;animation:pop .6s 2.2s forwards,pulsa 1s 2.9s infinite}</style>
<div class="fundo"></div><div class="lua"></div>
<div class="big an" style="animation-delay:.5s">Último<br><span class="o">dia.</span></div>
<div class="sub an" style="animation-delay:1.3s">A porta do grupo fecha amanhã às 8h30.<br>Às 9h, eu explico o que mudou.</div>
<div class="bt">Entrar no grupo</div>${rod}`,
// Quinta 12h (grupos antigos), ideia do Arthur (10/12) melhorada no padrão de GIF: o bloco do meio do modelo de três células vira de "2025" para "2027 · ATUALIZADO".
met_grupo_qui_1200_v2: `<style>.h{position:absolute;left:60px;right:60px;top:100px;font-size:104px;font-weight:800;line-height:.98;letter-spacing:-.03em}
.cl{position:absolute;top:590px;width:290px;height:330px;border-radius:30px;background:#1f2725;border:5px solid #3a4441;display:flex;flex-direction:column;align-items:center;justify-content:center;opacity:0;animation:in .5s ease-out forwards}
.cl b{font-size:120px;font-weight:800;color:#5d6764;line-height:1}.cl span{font-size:30px;font-weight:700;color:#9aa39f;letter-spacing:.08em;margin-top:10px}
.vira{perspective:1400px}.fr,.vs{position:absolute;inset:-5px;border-radius:30px;display:flex;flex-direction:column;align-items:center;justify-content:center;backface-visibility:hidden}
.fr{background:#1f2725;border:5px solid #3a4441;animation:f1 .7s 1.6s ease-in-out forwards}.vs{background:#ff7a1a;border:5px solid #ff7a1a;transform:rotateY(180deg);animation:f2 .7s 1.6s ease-in-out forwards}
.vs b{color:#0b0d0c}.vs span{color:#0b0d0c}@keyframes f1{to{transform:rotateY(-180deg)}}@keyframes f2{to{transform:rotateY(0)}}
.st{position:absolute;left:330px;top:960px;width:420px;text-align:center;font-size:30px;font-weight:800;letter-spacing:.14em;color:#ff7a1a;opacity:0;animation:pop .4s 2.4s forwards}
.sub{position:absolute;left:60px;right:60px;top:1060px;font-size:44px;font-weight:600;line-height:1.25;text-align:center}</style>
<div class="fundo"></div>
<div class="h an" style="animation-delay:.1s">A holding de <span class="o">2027</span><br>não é a de dois<br>anos atrás.</div>
<div class="cl" style="left:60px;animation-delay:.7s"><b>1</b><span>CÉLULA</span></div>
<div class="cl vira" style="left:395px;animation-delay:.9s;border:0;background:none"><div class="fr"><b>2</b><span>2025</span></div><div class="vs"><b>2</b><span>2027</span></div></div>
<div class="cl" style="left:730px;animation-delay:1.1s"><b>3</b><span>CÉLULA</span></div>
<div class="st">▲ ATUALIZADO</div>
<div class="sub an" style="animation-delay:2.7s">Amanhã, às 9h, eu mostro o que mudou.<br><span class="o">A porta fecha às 8h30.</span></div>${rod}`,
};
fs.mkdirSync(saida, { recursive: true }); fs.copyFileSync(path.join(H, 'DSC02022_t.png'), path.join(saida, 'DSC02022_t.png'));
for (const [id, corpo] of Object.entries(P)) {
  if (so.length && !so.includes(id)) continue;
  const tmp = fs.mkdtempSync(path.join(saida, id + '_')); const n = FPS * SEG;
  for (let k = 0; k < n; k++) {
    const t = Math.round(k * 1000 / FPS);
    const html = `<!doctype html><html><head><meta charset="utf-8"><link href="https://fonts.googleapis.com/css2?family=Montserrat:wght@500;600;700;800&display=block" rel="stylesheet"><style>${base}</style></head><body>${corpo}
<script>document.fonts.ready.then(()=>{document.getAnimations().forEach(a=>{a.pause();a.currentTime=${t}});window.quadro&&window.quadro(${t})})</script></body></html>`;
    const f = path.join(saida, id + '_f.html'); fs.writeFileSync(f, html);
    execFileSync(chrome, ['--headless=new', '--disable-gpu', '--hide-scrollbars', '--allow-file-access-from-files', '--window-size=1080,1350', '--virtual-time-budget=4000', '--screenshot=' + path.join(tmp, String(k).padStart(3, '0') + '.png'), 'file://' + f], { stdio: 'ignore' });
  }
  execFileSync('ffmpeg', ['-y', '-loglevel', 'error', '-framerate', String(FPS), '-i', path.join(tmp, '%03d.png'), '-vf', 'format=yuv420p', '-c:v', 'libx264', '-crf', '21', '-movflags', '+faststart', '-an', path.join(saida, id + '.mp4')]);
  execFileSync('sips', ['-s', 'format', 'jpeg', '-s', 'formatOptions', '88', path.join(tmp, String(n - 1).padStart(3, '0') + '.png'), '--out', path.join(saida, id + '.jpg')], { stdio: 'ignore' });
  fs.rmSync(tmp, { recursive: true }); fs.unlinkSync(path.join(saida, id + '_f.html')); console.log(id);
}
