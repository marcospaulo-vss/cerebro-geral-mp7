// Artes animadas do HT33 (GIF + MP4) para grupo e API, no modelo aprovado da foto de grupo:
// Marcio recortado sorrindo, texto grande atravessando o peito, só a logo do evento, sem círculo laranja.
// Uso (da raiz do repo): node projetos/grupo-participa/prof-marcio/holding-total-2026-11/pecas/fonte/gera-gif-ht.js [id ...]
// Saída em pecas/artes/: <id>.mp4 (1080x1350, para WhatsApp: API e grupo), <id>.gif (600x750) e <id>.jpg (quadro final).
// Como grava: Chrome headless pelo DevTools (sem puppeteer), pausa as animações CSS em cada instante e tira print; ffmpeg monta.
const fs = require('fs'), os = require('os'), path = require('path'), { spawn, execFileSync } = require('child_process');
const RAIZ = path.resolve(__dirname, '../../../../../..');
const PROJ = path.resolve(__dirname, '..', '..');
const FOTOS = path.join(RAIZ, 'projetos/grupo-participa/prof-marcio/referencias/fotos');
const LOGO = path.join(RAIZ, 'marca/holding-total/logo-ht-fundo-escuro.png');
const OUT = path.join(PROJ, 'pecas/artes');
const chrome = '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome';
const url = (f) => 'file://' + f;
const W = 1080, H = 1350, DUR = 4.0, FPS = 25;

const CSS = `
@import url('https://fonts.googleapis.com/css2?family=Montserrat:wght@400;600;700;800;900&family=Playfair+Display:ital,wght@1,900&display=block');
*{margin:0;padding:0;box-sizing:border-box}
html,body{width:${W}px;height:${H}px;background:#0B0B0C;overflow:hidden;font-family:Montserrat,sans-serif;color:#fff}
.anim{animation-duration:${DUR}s;animation-fill-mode:both;animation-timing-function:cubic-bezier(.2,.8,.2,1);animation-iteration-count:1}
@keyframes fadeUp{0%{opacity:0;transform:translateY(40px)}100%{opacity:1;transform:none}}
@keyframes slam{0%{opacity:0;transform:scale(1.7)}60%{opacity:1;transform:scale(.96)}100%{opacity:1;transform:scale(1)}}
@keyframes sweep{0%{transform:scaleX(0)}100%{transform:scaleX(1)}}
@keyframes pulse{0%,100%{opacity:.55;transform:scale(1)}50%{opacity:1;transform:scale(1.06)}}
@keyframes blink{0%,100%{opacity:1}50%{opacity:.15}}
@keyframes zoomIn{0%{transform:scale(1.08)}100%{transform:scale(1)}}
@keyframes drain{0%{transform:scaleX(1)}100%{transform:scaleX(.12)}}
.dots{position:absolute;background-image:radial-gradient(rgba(254,116,19,.55) 2.2px,transparent 2.6px);background-size:26px 26px;-webkit-mask-image:linear-gradient(135deg,#000 20%,transparent 85%)}
.glow{position:absolute;left:160px;top:200px;width:760px;height:760px;border-radius:50%;background:radial-gradient(circle,rgba(254,116,19,.42) 0%,rgba(254,116,19,.12) 45%,transparent 70%)}
.marcio{position:absolute;bottom:0;height:1290px;transform-origin:50% 100%;filter:drop-shadow(0 20px 40px rgba(0,0,0,.6));-webkit-mask-image:linear-gradient(90deg,transparent 0,#000 14%,#000 88%,transparent 100%)}
.base{position:absolute;left:0;right:0;bottom:0;height:640px;background:linear-gradient(180deg,transparent,rgba(11,11,12,.85) 45%,#0B0B0C 80%)}
.marca{position:absolute;right:64px;top:64px;text-align:center}
.pill{display:inline-block;border:3px solid #FE7413;color:#fff;font-weight:700;font-size:24px;letter-spacing:8px;padding:6px 22px 6px 30px;border-radius:999px;margin-bottom:12px}
.marca img{display:block;height:92px;margin:0 auto}
.txt{position:absolute;left:0;right:0;text-align:center}
.big{font-weight:900;line-height:.95;letter-spacing:-3px;text-shadow:0 8px 30px rgba(0,0,0,.65)}
.o{color:#FE7413}
.ita{font-family:'Playfair Display',serif;font-style:italic;font-weight:900;color:#FE7413;text-shadow:0 0 34px rgba(254,116,19,.7);letter-spacing:0}
.sub{font-weight:800;font-size:46px;letter-spacing:2px;color:#fff;margin-top:26px}
.luz{position:absolute;left:170px;right:170px;height:8px;border-radius:8px;background:#FE7413;box-shadow:0 0 30px 10px rgba(254,116,19,.75);transform-origin:50% 50%}
.rodape{position:absolute;left:0;right:0;bottom:64px;text-align:center;font-weight:600;font-size:28px;letter-spacing:7px;color:#d9d9d9;text-transform:uppercase}
.tag{position:absolute;left:64px;top:76px;display:flex;align-items:center;gap:14px;font-weight:800;font-size:28px;letter-spacing:6px}
.tag i{width:22px;height:22px;border-radius:50%;background:#FE7413;box-shadow:0 0 18px 4px rgba(254,116,19,.8)}
`;

function peca(o) {
  // Só style (o elemento já tem class própria; um segundo class seria ignorado pelo navegador).
  const a = (nome, ini, dur) => `style="animation:${nome} ${dur}s cubic-bezier(.2,.8,.2,1) ${ini}s 1 both"`;
  return `<html><head><meta charset="utf-8"><style>${CSS}
  .marcio{left:${o.x}px}
  .txt{top:${o.txtT}px}.big{font-size:${o.tam}px}.luz{top:${o.luzT}px}
  </style></head><body>
  <div class="dots" style="left:50px;top:50px;width:330px;height:300px"></div><div class="dots" style="left:760px;top:520px;width:300px;height:360px"></div>
  <div class="glow anim" style="animation-name:pulse;animation-duration:2s;animation-iteration-count:2;animation-timing-function:ease-in-out"></div>
  <img class="marcio anim" style="animation-name:zoomIn;animation-duration:${DUR}s;animation-timing-function:ease-out" src="${url(o.foto)}">
  <div class="base"></div>
  ${o.tag ? `<div class="tag" ${a('fadeUp', 0.1, 0.6)}><i class="anim" style="animation-name:blink;animation-duration:1s;animation-iteration-count:4;animation-timing-function:steps(2)"></i>${o.tag}</div>` : ''}
  <div class="marca" ${a('fadeUp', 0.0, 0.7)}><div class="pill">${o.pill}</div><img src="${url(LOGO)}"></div>
  <div class="luz" ${a('sweep', 0.75, 0.7)}></div>
  <div class="txt"><div class="big" ${a('slam', 0.25, 0.75)}>${o.big}</div>
  <div class="sub" ${a('fadeUp', 1.15, 0.7)}>${o.sub}</div></div>
  <div class="rodape" ${a('fadeUp', 1.6, 0.7)}>${o.rodape}</div>
  </body></html>`;
}

const PECAS = {
  // Antes do dia (11 e 12/11): marca a data.
  ht33_gif_sexta: () => peca({ foto: path.join(FOTOS, 'DSC02053_t.png'), x: 91, pill: 'OPORTUNIDADE 2027',
    big: '13<span class="ita">/</span>11', tam: 300, txtT: 720, luzT: 1015,
    sub: 'SEXTA · DAS <span class="o">9H ÀS 19H</span>', rodape: 'Um dia só · no grupo do WhatsApp' }),
  // Sexta 9h: abriu.
  ht33_gif_aberta: () => peca({ foto: path.join(FOTOS, 'DSC02022_t.png'), x: 165, pill: 'OPORTUNIDADE 2027', tag: 'AGORA',
    big: 'ESTÁ<br><span class="ita">aberta</span>', tam: 190, txtT: 700, luzT: 1062,
    sub: 'SÓ HOJE · ATÉ AS <span class="o">19H</span>', rodape: 'Um dia só · no grupo do WhatsApp' }),
  // Sexta à tarde: últimas horas.
  ht33_gif_ultimas: () => peca({ foto: path.join(FOTOS, 'DSC02053_t.png'), x: 91, pill: 'OPORTUNIDADE 2027', tag: 'HOJE',
    big: 'ÚLTIMAS<br><span class="ita">horas</span>', tam: 178, txtT: 700, luzT: 1052,
    sub: 'ENCERRA HOJE ÀS <span class="o">19H</span>', rodape: 'Depois disso, não volta' }),
};

// ---- DevTools mínimo ----
async function cdp(wsUrl) {
  const ws = new WebSocket(wsUrl); let id = 0; const pend = new Map(), ev = [];
  await new Promise((r, j) => { ws.onopen = r; ws.onerror = j; });
  ws.onmessage = (m) => { const d = JSON.parse(m.data); if (d.id && pend.has(d.id)) { pend.get(d.id)(d); pend.delete(d.id); } else ev.push(d); };
  const send = (method, params = {}) => new Promise((r, j) => { const i = ++id; pend.set(i, (d) => d.error ? j(new Error(method + ': ' + d.error.message)) : r(d.result)); ws.send(JSON.stringify({ id: i, method, params })); });
  return { send, close: () => ws.close() };
}
const espera = (ms) => new Promise((r) => setTimeout(r, ms));

(async () => {
  fs.mkdirSync(OUT, { recursive: true });
  const ids = process.argv.slice(2).length ? process.argv.slice(2) : Object.keys(PECAS);
  const perfil = fs.mkdtempSync(path.join(os.tmpdir(), 'gifht-'));
  const porta = 9300 + Math.floor(Math.random() * 500);
  const cr = spawn(chrome, ['--headless=new', '--disable-gpu', '--hide-scrollbars', '--allow-file-access-from-files', `--remote-debugging-port=${porta}`, `--user-data-dir=${perfil}`, 'about:blank'], { stdio: 'ignore' });
  try {
    let alvo;
    for (let t = 0; t < 50 && !alvo; t++) { await espera(200); try { alvo = (await (await fetch(`http://127.0.0.1:${porta}/json/list`)).json()).find((x) => x.type === 'page'); } catch {} }
    if (!alvo) throw new Error('Chrome não abriu o DevTools');
    const c = await cdp(alvo.webSocketDebuggerUrl);
    await c.send('Emulation.setDeviceMetricsOverride', { width: W, height: H, deviceScaleFactor: 1, mobile: false });
    for (const id of ids) {
      const dir = fs.mkdtempSync(path.join(os.tmpdir(), id + '-'));
      const html = path.join(dir, 'p.html'); fs.writeFileSync(html, PECAS[id]());
      await c.send('Page.navigate', { url: url(html) }); await espera(1500);
      await c.send('Runtime.evaluate', { expression: 'document.fonts.ready.then(()=>Promise.all([...document.images].map(i=>i.decode())))', awaitPromise: true });
      const n = Math.round(DUR * FPS);
      for (let f = 0; f < n; f++) {
        const ms = (f / FPS) * 1000;
        await c.send('Runtime.evaluate', { expression: `document.getAnimations().forEach(a=>{a.pause();a.currentTime=${ms}})` });
        const { data } = await c.send('Page.captureScreenshot', { format: 'png' });
        fs.writeFileSync(path.join(dir, `f${String(f).padStart(4, '0')}.png`), Buffer.from(data, 'base64'));
      }
      const ent = ['-y', '-loglevel', 'error', '-framerate', String(FPS), '-i', path.join(dir, 'f%04d.png')];
      execFileSync('ffmpeg', [...ent, '-c:v', 'libx264', '-pix_fmt', 'yuv420p', '-profile:v', 'main', '-crf', '20', '-movflags', '+faststart', path.join(OUT, id + '.mp4')]);
      execFileSync('ffmpeg', [...ent, '-vf', 'fps=12,scale=600:-1:flags=lanczos,split[a][b];[a]palettegen=max_colors=128:stats_mode=diff[p];[b][p]paletteuse=dither=bayer:bayer_scale=5:diff_mode=rectangle', '-loop', '0', path.join(OUT, id + '.gif')]);
      execFileSync('sips', ['-s', 'format', 'jpeg', '-s', 'formatOptions', '90', path.join(dir, `f${String(n - 1).padStart(4, '0')}.png`), '--out', path.join(OUT, id + '.jpg')], { stdio: 'ignore' });
      fs.rmSync(dir, { recursive: true, force: true });
      console.log('peça', id, '→ mp4, gif, jpg');
    }
    c.close();
  } finally { cr.kill(); await espera(500); try { fs.rmSync(perfil, { recursive: true, force: true }); } catch {} }
})().catch((e) => { console.error(e); process.exit(1); });
