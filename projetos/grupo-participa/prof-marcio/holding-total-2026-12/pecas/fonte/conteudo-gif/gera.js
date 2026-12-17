// tipo: script · atualizado: 2026-12-17
// GIFs de conteúdo do HT34 (pedido do Marcos 17/12: régua de hoje até 18/12 10h apresentando o que a pessoa aprende nos 3 dias,
// fonte = transcrição do HT33; sem foto do Marcio; GIF de qualidade com transição e efeito). 1080x1080, 15 qps, MP4 para gifPlayback.
// Efeitos: zoom-through com desfoque, letras subindo do desfoque, wipe por máscara, brilho varrendo o texto, cartões virando em 3D,
// traço SVG se desenhando, contador rolando, feixes de luz no fundo. Textos em pecas.json. Uso: node gera.js <saida> [ids...]
const fs = require('fs'), path = require('path'), { execFileSync } = require('child_process');
const [s0, ...so] = process.argv.slice(2); const saida = path.resolve(s0);
const chrome = '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome'; const FPS = 15;
const P = JSON.parse(fs.readFileSync(path.join(__dirname, 'pecas.json'), 'utf8'));
const logo = 'file://' + path.join(__dirname, '..', 'ativ-gif', 'logo-ht.png');
const base = `*{margin:0;padding:0;box-sizing:border-box}html,body{width:1080px;height:1080px;overflow:hidden;font-family:Montserrat,sans-serif;color:#fff;background:#0d0a08;position:relative}
.bg{position:absolute;inset:0;background:radial-gradient(circle at 50% 28%,#3d2613 0,#1a120c 52%,#0b0806 100%)}
.feixe{position:absolute;width:1600px;height:160px;left:-260px;background:linear-gradient(90deg,transparent,rgba(255,122,26,.16),transparent);filter:blur(30px);transform:rotate(-24deg)}
.ruido{position:absolute;inset:0;opacity:.06;background-image:radial-gradient(#fff 1px,transparent 1px);background-size:5px 5px}
.vin{position:absolute;inset:0;box-shadow:inset 0 0 260px 80px #000}
.o{color:#ff7a1a}.v{color:#3ccf8e}
.rod{position:absolute;left:60px;right:60px;bottom:40px;display:flex;justify-content:space-between;font-size:22px;letter-spacing:.14em;color:#a39a90;font-weight:700}
.l{display:inline-block;opacity:0;transform:translateY(70px) scale(.9);filter:blur(14px);animation:sobe .7s cubic-bezier(.2,.9,.25,1) forwards}
@keyframes sobe{to{opacity:1;transform:none;filter:blur(0)}}
@keyframes wipe{from{clip-path:inset(0 100% 0 0)}to{clip-path:inset(0 0 0 0)}}
@keyframes zoomt{0%{opacity:0;transform:scale(3.2);filter:blur(26px)}60%{opacity:1;filter:blur(0)}100%{opacity:1;transform:scale(1)}}
@keyframes some{to{opacity:0;transform:scale(.85);filter:blur(10px)}}
@keyframes vira{0%{opacity:0;transform:perspective(1200px) rotateX(-92deg)}70%{opacity:1;transform:perspective(1200px) rotateX(8deg)}100%{opacity:1;transform:perspective(1200px) rotateX(0)}}
@keyframes brilho{from{background-position:-500px 0}to{background-position:900px 0}}
@keyframes traco{to{stroke-dashoffset:0}}
@keyframes pop{0%{transform:scale(.3);opacity:0}70%{transform:scale(1.08);opacity:1}100%{transform:scale(1);opacity:1}}
@keyframes pulsa{0%,100%{transform:scale(1)}50%{transform:scale(1.05)}}
@keyframes anda{from{transform:translateX(-400px) rotate(-24deg)}to{transform:translateX(900px) rotate(-24deg)}}
@keyframes fade{from{opacity:0}to{opacity:1}}
@keyframes cresce{from{transform:scaleY(0)}to{transform:scaleY(1)}}
@keyframes ping{0%{box-shadow:0 0 0 0 rgba(255,59,48,.75)}100%{box-shadow:0 0 0 26px rgba(255,59,48,0)}}
@keyframes rola{from{transform:translateY(0)}to{transform:translateY(var(--y))}}`;
const fundo = `<div class="bg"></div><div class="feixe" style="top:220px;animation:anda 5s linear both"></div><div class="feixe" style="top:700px;animation:anda 6s 1s linear both"></div><div class="ruido"></div><div class="vin"></div>`;
const rod = (d = .2) => `<div class="rod" style="opacity:0;animation:fade .6s ${d}s forwards"><span>IMERSÃO HOLDING TOTAL</span><span>18 A 20/12 · 10H</span></div>`;
// letras subindo do desfoque, palavra a palavra; <o> marca laranja
const letras = (t, d = .1, passo = .035) => { let k = 0; return t.split(' ').map(w => { const cor = w.startsWith('*'); w = w.replace(/\*/g, '');
  return `<span style="display:inline-block;white-space:nowrap${cor ? ';color:#ff7a1a' : ''}">` + [...w].map(c => `<span class="l" style="animation-delay:${(d + (k++) * passo).toFixed(3)}s">${c}</span>`).join('') + '</span>'; }).join(' '); };
const titulo = (t, top, fs, d, extra = '') => `<div style="position:absolute;left:60px;right:60px;top:${top}px;font-size:${fs}px;font-weight:800;line-height:1.02;letter-spacing:-.035em;text-align:center;${extra}">${letras(t, d)}</div>`;
const brilho = (t, top, fs, d) => `<div style="position:absolute;left:0;right:0;top:${top}px;text-align:center;font-size:${fs}px;font-weight:800;letter-spacing:-.04em;line-height:1;animation:zoomt .9s ${d}s cubic-bezier(.2,.8,.2,1) both"><span style="background:linear-gradient(100deg,#ff7a1a 40%,#ffe2c4 50%,#ff7a1a 60%) 0 0/600px 100%;-webkit-background-clip:text;color:transparent;animation:brilho 1.6s ${d + .9}s linear both">${t}</span></div>`;
const btn = (t, top, d) => `<div style="position:absolute;left:150px;right:150px;top:${top}px;background:#ff7a1a;color:#0b0907;text-align:center;font-size:42px;font-weight:800;border-radius:70px;padding:26px;opacity:0;box-shadow:0 0 60px rgba(255,122,26,.45);animation:pop .6s ${d}s forwards,pulsa 1s ${d + .7}s infinite">${t}</div>`;
const chip = (t, top, d) => `<div style="position:absolute;left:0;right:0;top:${top}px;text-align:center;opacity:0;animation:pop .5s ${d}s forwards"><span style="display:inline-block;padding:14px 30px;border:3px solid #ff7a1a;border-radius:60px;font-size:32px;font-weight:700;letter-spacing:.04em">${t}</span></div>`;
const check = (d) => `<svg width="56" height="56" viewBox="0 0 56 56" style="flex:none"><circle cx="28" cy="28" r="25" fill="none" stroke="#3ccf8e" stroke-width="5" stroke-dasharray="158" stroke-dashoffset="158" style="animation:traco .45s ${d}s forwards"/><path d="M16 29 l8 8 l16 -18" fill="none" stroke="#3ccf8e" stroke-width="6" stroke-linecap="round" stroke-linejoin="round" stroke-dasharray="40" stroke-dashoffset="40" style="animation:traco .3s ${d + .35}s forwards"/></svg>`;
// linhas que entram por máscara, com check se desenhando
const linhas = (ls, top, d, passo = .45, fs = 40) => ls.map((t, k) => `<div style="position:absolute;left:110px;right:80px;top:${top + k * 112}px;display:flex;align-items:center;gap:26px">${check(d + k * passo)}<div style="font-size:${fs}px;font-weight:700;line-height:1.15;clip-path:inset(0 100% 0 0);animation:wipe .6s ${d + k * passo + .1}s cubic-bezier(.6,0,.2,1) forwards">${t}</div></div>`).join('');
// cartões virando em 3D (um por dia)
const cartoes = (cs, top, d) => cs.map(([dia, t], k) => `<div style="position:absolute;left:90px;right:90px;top:${top + k * 150}px;height:128px;border-radius:24px;background:linear-gradient(120deg,#2a1a0e,#3a2412);border:2px solid rgba(255,122,26,.5);display:flex;align-items:center;gap:30px;padding:0 36px;transform-origin:50% 0;opacity:0;animation:vira .8s ${d + k * .35}s cubic-bezier(.2,.9,.3,1) forwards"><b style="font-size:30px;color:#ff7a1a;letter-spacing:.06em;width:200px;flex:none">${dia}</b><span style="font-size:36px;font-weight:700;line-height:1.15">${t}</span></div>`).join('');
const cena = {
  // ao vivo / pausa / volta / encerramento / sala aberta: chip com ponto pulsando, palavra grande com zoom e brilho, frase em letras
  aovivo: p => { const d = p.botao ? 0 : 90; return fundo + `<div style="position:absolute;left:0;right:0;top:${(p.chipTop || 150) + d}px;text-align:center;opacity:0;animation:pop .5s .1s forwards"><span style="display:inline-flex;align-items:center;gap:16px;padding:14px 30px;border:3px solid ${p.cor || '#ff3b30'};border-radius:60px;font-size:34px;font-weight:800;letter-spacing:.06em"><span style="width:24px;height:24px;border-radius:50%;background:${p.cor || '#ff3b30'};animation:ping 1s infinite"></span>${p.chip}</span></div>`
    + brilho(p.grande, (p.gTop || 300) + d, p.fs || 150, .4) + titulo(p.sub, (p.sTop || 520) + d, p.sfs || 54, 1.4) + (p.botao ? btn(p.botao, 880, 3.0) : '') + rod(1); },
  // tema do momento: chip AO VIVO, título grande em letras, traço, contexto por máscara, botão
  tema: p => fundo + `<div style="position:absolute;left:0;right:0;top:90px;text-align:center;opacity:0;animation:pop .5s .1s forwards"><span style="display:inline-flex;align-items:center;gap:16px;padding:12px 28px;border:3px solid #ff3b30;border-radius:60px;font-size:30px;font-weight:800;letter-spacing:.06em"><span style="width:22px;height:22px;border-radius:50%;background:#ff3b30;animation:ping 1s infinite"></span>AO VIVO AGORA · ${p.dia}</span></div>`
    + titulo(p.titulo, p.tTop || 280, p.fs || 92, .4)
    + `<svg style="position:absolute;left:290px;top:${p.linha || 560}px" width="500" height="8"><line x1="0" y1="4" x2="500" y2="4" stroke="#ff7a1a" stroke-width="6" stroke-dasharray="500" stroke-dashoffset="500" style="animation:traco .7s 2.2s forwards"/></svg>`
    + `<div style="position:absolute;left:90px;right:90px;top:${(p.linha || 560) + 40}px;text-align:center;font-size:40px;font-weight:600;color:#e9e1d6;line-height:1.25;clip-path:inset(0 100% 0 0);animation:wipe .8s 2.6s forwards">${p.sub}</div>`
    + btn(p.botao || 'ENTRE AGORA', 880, 3.4) + rod(1),
  // abertura: "3 dias" atravessa a tela (zoom-through), some, entram os 3 cartões
  trailer: p => fundo + `<img src="${logo}" style="position:absolute;left:340px;top:70px;width:400px;opacity:0;animation:fade .8s .2s forwards">`
    + `<div style="position:absolute;left:0;right:0;top:330px;text-align:center;font-size:300px;font-weight:800;letter-spacing:-.06em;line-height:1;animation:zoomt 1s .3s cubic-bezier(.2,.8,.2,1) both,some .5s 1.9s forwards"><span class="o">3</span> dias</div>`
    + titulo(p.titulo, 230, 64, 2.2) + cartoes(p.cartoes, 400, 2.9) + btn(p.botao, 880, 4.6) + rod(2.2),
  // dia: rótulo com brilho, data, 3 linhas por máscara com check
  dia: p => fundo + chip(p.data, 70, .1) + brilho(p.dia, 150, 170, .3) + titulo(p.titulo, 345, 50, 1.3)
    + linhas(p.itens, 500, 2.2) + btn(p.botao, 880, 4.0) + rod(1),
  // frase: frase do Marcio em letras subindo + linha que se desenha + contexto
  frase: p => fundo + chip(p.data, 80, .1) + `<div style="position:absolute;left:90px;top:200px;font-size:220px;font-weight:800;color:#ff7a1a;opacity:0;animation:pop .5s .2s forwards;line-height:1">“</div>`
    + titulo(p.frase, 330, 76, .5, 'text-align:left;left:110px;right:110px')
    + `<svg style="position:absolute;left:110px;top:${p.linha || 640}px" width="860" height="8"><line x1="0" y1="4" x2="860" y2="4" stroke="#ff7a1a" stroke-width="6" stroke-dasharray="860" stroke-dashoffset="860" style="animation:traco .8s 2.6s forwards"/></svg>`
    + `<div style="position:absolute;left:110px;right:110px;top:${(p.linha || 640) + 40}px;font-size:38px;font-weight:600;color:#e9e1d6;clip-path:inset(0 100% 0 0);animation:wipe .7s 3.1s forwards">${p.contexto}</div>`
    + btn(p.botao, 880, 3.9) + rod(1),
  // hoje: relógio rolando até 10:00 com anel se fechando
  hoje: p => fundo + titulo(p.titulo, 80, 70, .1)
    + `<svg style="position:absolute;left:290px;top:230px" width="500" height="500" viewBox="0 0 500 500"><circle cx="250" cy="250" r="225" fill="none" stroke="#3a2a1e" stroke-width="18"/><circle cx="250" cy="250" r="225" fill="none" stroke="#ff7a1a" stroke-width="18" stroke-linecap="round" stroke-dasharray="1414" stroke-dashoffset="1414" transform="rotate(-90 250 250)" style="animation:traco 2.6s .4s cubic-bezier(.4,0,.2,1) forwards"/></svg>`
    + `<div style="position:absolute;left:290px;top:400px;width:500px;height:170px;overflow:hidden;text-align:center;font-size:150px;font-weight:800;letter-spacing:-.04em;line-height:170px"><div style="--y:-${170 * (p.relogio.length - 1)}px;animation:rola 2.6s .4s cubic-bezier(.6,0,.2,1) forwards">${p.relogio.map(h => `<div>${h}</div>`).join('')}</div></div>`
    + titulo(p.sub, 770, 44, 2.9) + btn(p.botao, 880, 3.6) + rod(1),
};
fs.mkdirSync(saida, { recursive: true });
for (const [id, p] of Object.entries(P)) {
  if (so.length && !so.includes(id)) continue;
  const tmp = fs.mkdtempSync(path.join(saida, id + '_')); const n = Math.round(FPS * (p.seg || 6));
  const corpo = cena[p.cena](p);
  for (let k = 0; k < n; k++) {
    const t = Math.round(k * 1000 / FPS);
    const html = `<!doctype html><html><head><meta charset="utf-8"><link href="https://fonts.googleapis.com/css2?family=Montserrat:wght@500;600;700;800&display=block" rel="stylesheet"><style>${base}</style></head><body>${corpo}
<script>document.fonts.ready.then(()=>{document.getAnimations().forEach(a=>{a.pause();a.currentTime=${t}})})</script></body></html>`;
    const f = path.join(saida, id + '_f.html'); fs.writeFileSync(f, html);
    for (let tent = 0; tent < 4; tent++) { try { execFileSync(chrome, ['--headless=new', '--disable-gpu', '--hide-scrollbars', '--window-size=1080,1080', '--virtual-time-budget=4000', '--screenshot=' + path.join(tmp, String(k).padStart(3, '0') + '.png'), 'file://' + f], { stdio: 'ignore', timeout: 25000, killSignal: 'SIGKILL' }); break; } catch (e) { if (tent === 3) throw e; } }
  }
  execFileSync('ffmpeg', ['-y', '-loglevel', 'error', '-framerate', String(FPS), '-i', path.join(tmp, '%03d.png'), '-vf', 'format=yuv420p', '-c:v', 'libx264', '-crf', '20', '-movflags', '+faststart', '-an', path.join(saida, id + '.mp4')]);
  execFileSync('sips', ['-s', 'format', 'jpeg', '-s', 'formatOptions', '88', path.join(tmp, String(n - 1).padStart(3, '0') + '.png'), '--out', path.join(saida, id + '.jpg')], { stdio: 'ignore' });
  fs.rmSync(tmp, { recursive: true }); fs.unlinkSync(path.join(saida, id + '_f.html')); console.log(id);
}
