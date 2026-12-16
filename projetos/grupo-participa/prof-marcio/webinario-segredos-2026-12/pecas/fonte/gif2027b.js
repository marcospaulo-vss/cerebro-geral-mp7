// tipo: script · atualizado: 2026-12-15
// gif2027b: GIFs da noite de 15/12 (10 em 10 min, pedido do Marcos 16h3x), mesmos modelos de proposta2027.html com texto novo por peça (G2).
// Renderiza os GIFs da régua "A holding familiar acabou em 2026" (webinário 15/12) a partir da proposta aprovada (proposta2027.html):
// cada modelo .art vira MP4 1080x1080, 12 qps, 4 s (gifPlayback no SendFlow) + JPG do último quadro. Uso: node gif2027.js <saida> [ids...]
const fs = require('fs'), path = require('path'), { execFile } = require('child_process');
const src = fs.readFileSync(path.join(__dirname, 'proposta2027.html'), 'utf8');
const css = src.slice(src.indexOf('<style>') + 7, src.indexOf('</style>'));
const js = src.slice(src.indexOf('const A=('), src.indexOf('// g = GIF'));
const G0 = Function(js + ';return {G,A}')(); const A = G0.A;
const G = require(process.env.MODELOS||'./gif2027b_modelos.js')(A);
const [s0, ...so] = process.argv.slice(2); const out = path.resolve(s0); fs.mkdirSync(out, { recursive: true });
const chrome = '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome', FPS = 12, N = 48, ESC = 1080 / 340;
const run1 = (cmd, args) => new Promise((ok, no) => execFile(cmd, args, { maxBuffer: 1e7 }, e => e ? no(e) : ok()));
const run = async (cmd, args) => { for (let i = 0; ; i++) { try { return await run1(cmd, args); } catch (e) { if (i >= 3) throw e; } } };
async function um(id) {
  const tmp = fs.mkdtempSync(path.join(out, id + '_'));
  for (let k = 0; k < N; k++) {
    const t = Math.round(k * 1000 / FPS);
    const html = `<!doctype html><html data-theme="dark"><head><meta charset="utf-8"><link href="https://fonts.googleapis.com/css2?family=Montserrat:wght@500;700;800;900&display=block" rel="stylesheet"><style>${css}
html,body{margin:0;width:340px;height:340px;overflow:hidden;background:#120d09}.art{max-width:none;width:340px;height:340px;border-radius:0}</style></head><body><div class="art">${G[id].h}</div>
<script>document.fonts.ready.then(()=>{document.getAnimations().forEach(a=>{a.pause();a.currentTime=${t}})})</script></body></html>`;
    const f = path.join(tmp, 'f.html'); fs.writeFileSync(f, html);
    await run(chrome, ['--headless=new', '--disable-gpu', '--hide-scrollbars', '--window-size=340,340', '--force-device-scale-factor=' + ESC, '--virtual-time-budget=3000', '--user-data-dir=' + path.join(tmp, 'ud'), '--screenshot=' + path.join(tmp, String(k).padStart(3, '0') + '.png'), 'file://' + f]);
  }
  await run('ffmpeg', ['-y', '-loglevel', 'error', '-framerate', String(FPS), '-i', path.join(tmp, '%03d.png'), '-vf', 'scale=1080:1080,format=yuv420p', '-c:v', 'libx264', '-crf', '21', '-movflags', '+faststart', '-an', path.join(out, id + '.mp4')]);
  await run('sips', ['-z', '1080', '1080', '-s', 'format', 'jpeg', '-s', 'formatOptions', '88', path.join(tmp, String(N - 1).padStart(3, '0') + '.png'), '--out', path.join(out, id + '.jpg')]);
  fs.rmSync(tmp, { recursive: true, force: true }); console.log(id);
}
(async () => { const ids = so.length ? so : Object.keys(G); for (let i = 0; i < ids.length; i += 4) await Promise.all(ids.slice(i, i + 4).map(um)); })();
