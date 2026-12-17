// tipo: script · atualizado: 2026-12-14
// GIFs do grupo dos compradores do HT34 (Imersão Online Holding Total #1), régua do check-in até 18/12 (pedido do Marcos 14/12:
// "GIF causando essa urgência: você só vai conseguir se fizer o check-in"). Padrão aprovado 08/12: um modelo por horário, pouco texto,
// frase grande, só texto e elementos se mexem, sem foto. 1080x1080, 12 qps, 4 s, MP4 para gifPlayback no SendFlow.
// Modelos: passos (2 minutos, 4 passos com a senha), turma (bolinhas da turma ficando verdes), porta-N (contagem + cadeado).
// Uso: node gera.js <saida> [ids...]
const fs = require('fs'), path = require('path'), { execFileSync } = require('child_process');
const [s0, ...so] = process.argv.slice(2); const saida = path.resolve(s0);
const chrome = '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome'; const FPS = 12, SEG = 4;
const base = `*{margin:0;padding:0;box-sizing:border-box}html,body{width:1080px;height:1080px;overflow:hidden;font-family:Montserrat,sans-serif;color:#fff;background:radial-gradient(circle at 50% 30%,#3a2412 0,#17110c 55%,#0b0907 100%);position:relative}
.o{color:#ff7a1a}.v{color:#3ccf8e}.rod{position:absolute;left:60px;right:60px;bottom:40px;display:flex;justify-content:space-between;font-size:22px;letter-spacing:.14em;color:#a39a90;font-weight:700}
@keyframes in{from{opacity:0;transform:translateY(40px)}to{opacity:1;transform:none}}@keyframes pop{0%{transform:scale(.3);opacity:0}70%{transform:scale(1.1);opacity:1}100%{transform:scale(1);opacity:1}}
@keyframes pulsa{0%,100%{transform:scale(1)}50%{transform:scale(1.05)}}.an{opacity:0;animation:in .6s ease-out forwards}`;
const rod = `<div class="rod"><span>IMERSÃO HOLDING TOTAL</span><span>18 A 20/12 · 10H</span></div>`;
const big = (t, top, fs = 120, d = .1) => `<div class="an" style="position:absolute;left:60px;right:60px;top:${top}px;font-size:${fs}px;font-weight:800;line-height:.98;letter-spacing:-.035em;text-align:center;animation-delay:${d}s">${t}</div>`;
const sub = (t, top, d = 1.4, fs = 40) => `<div class="an" style="position:absolute;left:60px;right:60px;top:${top}px;font-size:${fs}px;font-weight:600;line-height:1.25;text-align:center;color:#e9e1d6;animation-delay:${d}s">${t}</div>`;
const btn = (t, top, d = 2.4) => `<div style="position:absolute;left:150px;right:150px;top:${top}px;background:#ff7a1a;color:#0b0907;text-align:center;font-size:42px;font-weight:800;border-radius:70px;padding:26px;opacity:0;animation:pop .6s ${d}s forwards,pulsa 1s ${d + .7}s infinite">${t}</div>`;
const cad = (top, d = 1.1) => `<div style="position:absolute;left:420px;top:${top}px;width:240px;height:270px"><div style="position:absolute;left:45px;top:0;width:150px;height:180px;border:26px solid #ff7a1a;border-bottom:0;border-radius:80px 80px 0 0;transform:translateY(-60px);animation:fecha .45s ${d}s ease-in forwards"></div><div style="position:absolute;left:0;top:105px;width:240px;height:165px;background:#ff7a1a;border-radius:26px"></div><div style="position:absolute;left:105px;top:150px;width:30px;height:64px;background:#0b0907;border-radius:15px"></div></div><style>@keyframes fecha{to{transform:translateY(0)}}</style>`;
const porta = (cima, n, baixo) => big(cima, 90, 64, .1) + `<div style="position:absolute;left:0;right:0;top:170px;text-align:center;font-size:300px;font-weight:800;line-height:1;color:#ff7a1a;letter-spacing:-.05em;animation:pop .7s .4s both">${n}</div>` + big(baixo, 480, 64, .8)
  + sub('Sem o check-in, <b class="o">você não entra</b>.', 600, 1.4, 48) + cad(700, 1.9).replace('top:700px', 'top:690px;transform:scale(.55);transform-origin:50% 0') + btn('FAZER MEU CHECK-IN', 870, 2.4) + rod;
const P = {
  passos: `<style>.p{position:absolute;left:150px;right:120px;height:96px;display:flex;align-items:center;gap:28px;font-size:40px;font-weight:600;opacity:0;animation:in .45s forwards}.p i{width:64px;height:64px;border-radius:50%;border:5px solid #5d5248;flex:none;position:relative;animation:ok .3s forwards}
.p i:after{content:"";position:absolute;left:17px;top:6px;width:16px;height:32px;border:solid #0b0907;border-width:0 7px 7px 0;transform:rotate(45deg);opacity:0;animation:ok2 .2s forwards;animation-delay:inherit}@keyframes ok{to{background:#3ccf8e;border-color:#3ccf8e}}@keyframes ok2{to{opacity:1}}</style>`
    + big('Check-in em<br><span class="o">2 minutos</span>', 70, 104)
    + [['Toque no link', 0], ['Entre com o e-mail da compra', 1], ['Senha: <b class="o">12345678</b>', 2], ['Crie a sua senha e aceite', 3]].map(([t, k]) => `<div class="p" style="top:${340 + k * 112}px;animation-delay:${.6 + k * .4}s"><i style="animation-delay:${1 + k * .4}s"></i><span>${t}</span></div>`).join('')
    + btn('FAZER MEU CHECK-IN', 830, 2.6) + rod,
  turma: `<style>.t{position:absolute;left:150px;top:330px;width:780px;display:grid;grid-template-columns:repeat(10,1fr);gap:16px}.t i{width:62px;height:62px;border-radius:50%;background:#4a3f36;animation:vd .25s forwards}@keyframes vd{to{background:#3ccf8e}}.t i.f{animation:none;border:4px dashed #ff7a1a;background:none}</style>`
    + big('A turma já está<br><span class="v">fazendo o check-in</span>', 70, 84)
    + `<div class="t">${Array.from({ length: 30 }, (_, k) => k < 21 ? `<i style="animation-delay:${.5 + k * .07}s"></i>` : `<i class="f"></i>`).join('')}</div>`
    + sub('Falta você?', 640, 2.2, 72).replace('color:#e9e1d6', 'color:#ff7a1a;font-weight:800') + btn('FAZER MEU CHECK-IN', 800, 2.7) + rod,
  'porta-4': porta('Faltam', '4', 'dias'), 'porta-3': porta('Faltam', '3', 'dias'), 'porta-2': porta('Faltam', '2', 'dias'),
  'porta-1': porta('A Imersão', 'amanhã', 'às 10h').replace('font-size:300px', 'font-size:210px;top:200px'),
  'porta-0': porta('A Imersão', 'hoje', 'às 10h'),
  // 16/12, pedido do Marcos: sócio sem foto do Marcio; logo do HT surge (fade in), sai rápido (fade out) e entra "convide o seu sócio"
  socio: `<style>@keyframes lg{0%{opacity:0;transform:scale(.92)}22%{opacity:1;transform:scale(1)}78%{opacity:1}100%{opacity:0;transform:scale(1.04)}}</style>`
    + `<img src="file://${path.join(__dirname, 'logo-ht.png')}" style="position:absolute;left:190px;top:410px;width:700px;opacity:0;animation:lg 1.5s .1s both">`
    + big('Convide o<br><span class="o">seu sócio</span>', 150, 130, 1.7)
    + sub('para a Imersão Holding Total', 440, 2.1, 52)
    + `<div style="position:absolute;left:0;right:0;top:560px;text-align:center;opacity:0;animation:pop .5s 2.5s forwards"><span style="display:inline-flex;align-items:center;gap:18px;padding:18px 34px;border-radius:16px;border:4px solid #3ccf8e;font-size:38px;font-weight:800;letter-spacing:.06em"><i style="width:24px;height:24px;border-radius:50%;background:#3ccf8e;box-shadow:0 0 18px #3ccf8e"></i>SEM PAGAR NADA A MAIS</span></div>`
    + btn('MATRÍCULA DO SÓCIO', 760, 3.0) + rod.replace('<div class="rod">', '<div class="rod an" style="animation-delay:1.7s">'),
  // 17/12, Método Perfeito (isenção): régua contando a história; sem foto, CTA só o check-in no Óbvio
  'mp-isencao': `<style>@keyframes lg{0%{opacity:0;transform:scale(.92)}22%{opacity:1;transform:scale(1)}78%{opacity:1}100%{opacity:0;transform:scale(1.04)}}
.tk{position:absolute;left:170px;right:170px;top:520px;height:230px;border:5px dashed #ff7a1a;border-radius:28px;display:flex;align-items:center;justify-content:center;flex-direction:column;opacity:0;animation:pop .6s 2.2s forwards}
.tk b{font-size:44px;letter-spacing:.08em}.tk s{font-size:40px;color:#a39a90;margin-top:10px}.tk em{font-style:normal;font-size:76px;font-weight:800;color:#3ccf8e;margin-top:4px}</style>`
    + `<img src="file://${path.join(__dirname, 'logo-ht.png')}" style="position:absolute;left:190px;top:410px;width:700px;opacity:0;animation:lg 1.4s .1s both">`
    + big('Vocês estão<br><span class="o">dentro</span>', 130, 140, 1.5)
    + `<div class="tk"><b>ALUNO MÉTODO PERFEITO</b><em>ISENÇÃO</em></div>`
    + sub('Lugar garantido, <b class="v">sem pagar nada</b>', 800, 2.9, 46) + rod.replace('<div class="rod">', '<div class="rod an" style="animation-delay:1.5s">'),
  'mp-passo': big('Falta<br><span class="o">1 passo</span>', 70, 140, .1)
    + sub('O seu lugar está garantido.<br>A porta só abre com o <b class="o">check-in</b>.', 400, .9, 46)
    + cad(560, 1.6).replace('top:560px', 'top:540px;transform:scale(.7);transform-origin:50% 0') + btn('FAZER MEU CHECK-IN', 830, 2.4) + rod,
  'mp-amanha': big('A Imersão é', 90, 64, .1) + `<div style="position:absolute;left:0;right:0;top:190px;text-align:center;font-size:210px;font-weight:800;line-height:1;color:#ff7a1a;letter-spacing:-.05em;animation:pop .7s .4s both">amanhã</div>`
    + big('às 10h', 430, 64, .8) + sub('Isenção garantida.<br>Falta só o <b class="o">check-in</b>.', 560, 1.4, 50) + btn('FAZER MEU CHECK-IN', 800, 2.2) + rod,
  'mp-hoje': big('A Imersão é', 90, 64, .1) + `<div style="position:absolute;left:0;right:0;top:170px;text-align:center;font-size:300px;font-weight:800;line-height:1;color:#ff7a1a;letter-spacing:-.05em;animation:pop .7s .4s both">hoje</div>`
    + big('às 10h', 480, 64, .8) + sub('Entre pela área de membros.<br>Sem o check-in, <b class="o">você não entra</b>.', 600, 1.4, 46) + btn('FAZER MEU CHECK-IN', 800, 2.2) + rod,
};
const SEGS = { socio: 5, 'mp-isencao': 5 };
fs.mkdirSync(saida, { recursive: true });
for (const [id, corpo] of Object.entries(P)) {
  if (so.length && !so.includes(id)) continue;
  const tmp = fs.mkdtempSync(path.join(saida, id + '_')); const n = FPS * (SEGS[id] || SEG);
  for (let k = 0; k < n; k++) {
    const t = Math.round(k * 1000 / FPS);
    const html = `<!doctype html><html><head><meta charset="utf-8"><link href="https://fonts.googleapis.com/css2?family=Montserrat:wght@500;600;700;800&display=block" rel="stylesheet"><style>${base}</style></head><body>${corpo}
<script>document.fonts.ready.then(()=>{document.getAnimations().forEach(a=>{a.pause();a.currentTime=${t}})})</script></body></html>`;
    const f = path.join(saida, id + '_f.html'); fs.writeFileSync(f, html);
    execFileSync(chrome, ['--headless=new', '--disable-gpu', '--hide-scrollbars', '--window-size=1080,1080', '--virtual-time-budget=4000', '--screenshot=' + path.join(tmp, String(k).padStart(3, '0') + '.png'), 'file://' + f], { stdio: 'ignore' });
  }
  execFileSync('ffmpeg', ['-y', '-loglevel', 'error', '-framerate', String(FPS), '-i', path.join(tmp, '%03d.png'), '-vf', 'format=yuv420p', '-c:v', 'libx264', '-crf', '21', '-movflags', '+faststart', '-an', path.join(saida, id + '.mp4')]);
  execFileSync('sips', ['-s', 'format', 'jpeg', '-s', 'formatOptions', '88', path.join(tmp, String(n - 1).padStart(3, '0') + '.png'), '--out', path.join(saida, id + '.jpg')], { stdio: 'ignore' });
  fs.rmSync(tmp, { recursive: true }); fs.unlinkSync(path.join(saida, id + '_f.html')); console.log(id);
}
