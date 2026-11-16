// Artes do onboarding da API (ManyChat) da Jornada, uma por mensagem do fluxo.
// v2 (16/11): simples, sem informação, só a foto do Alessandro e o CTA (mesmo estilo da foto do grupo).
// Uso: node gera-artes-api.js <pasta-das-fotos> <pasta-de-saída>
const fs = require('fs'), path = require('path'), { execFileSync } = require('child_process');
const [fotos, saida] = process.argv.slice(2).map(p => path.resolve(p));
const chrome = '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome';
const pecas = [
  { id: 'jrp_api_0_template', foto: 'r12.jpg', pos: '50% -150px', cta: 'QUERO O LINK' },
  { id: 'jrp_api_1_agenda', foto: 'r29.jpg', pos: '58% -170px', cta: 'ENTRE NO GRUPO' },
  { id: 'jrp_api_2_grupo', foto: 'r28.jpg', pos: '50% -150px', cta: 'ENTRE NO GRUPO' },
  { id: 'jrp_api_3_depois', foto: 'r27.jpg', pos: '50% -130px', cta: 'ENTRE AGORA' },
  { id: 'jrp_api_4_ebook', foto: 'r8.jpg', pos: '50% -200px', cta: 'QUERO O E-BOOK' },
  { id: 'jrp_api_5_lembrete', foto: 'r23.jpg', pos: '50% -170px', cta: 'ENTRE NO GRUPO' },
];
const html = p => `<!doctype html><html><head><meta charset="utf-8">
<link href="https://fonts.googleapis.com/css2?family=Montserrat:wght@800;900&display=swap" rel="stylesheet"><style>
*{margin:0;padding:0;box-sizing:border-box}html,body{width:1080px;height:1080px;overflow:hidden;background:#100f15;font-family:Montserrat,sans-serif;position:relative}
.foto{position:absolute;inset:0;background:url('file://${path.join(fotos, p.foto)}') no-repeat;background-size:1160px auto;background-position:${p.pos}}
.escuro{position:absolute;inset:0;background:linear-gradient(180deg,rgba(0,0,0,0) 45%,rgba(8,10,18,.75) 78%,rgba(8,10,18,.92) 100%)}
.cta{position:absolute;left:0;right:0;bottom:120px;text-align:center}
.cta span{display:inline-block;background:linear-gradient(180deg,#F3DC92,#D4AF37 55%,#A8811F);color:#0d1424;font-weight:900;font-size:${p.cta.length > 13 ? 76 : 86}px;letter-spacing:.01em;padding:30px 64px;border-radius:120px;box-shadow:0 14px 40px rgba(0,0,0,.45)}
.seta{position:absolute;left:0;right:0;bottom:30px;text-align:center;font-size:64px}
</style></head><body><div class="foto"></div><div class="escuro"></div>
<div class="cta"><span>${p.cta}</span></div><div class="seta">👇</div></body></html>`;
fs.mkdirSync(saida, { recursive: true });
for (const p of pecas) {
  const f = path.join(saida, p.id + '.html'); fs.writeFileSync(f, html(p));
  const png = path.join(saida, p.id + '.png'), jpg = path.join(saida, p.id + '.jpg');
  execFileSync(chrome, ['--headless=new', '--disable-gpu', '--hide-scrollbars', '--allow-file-access-from-files', '--window-size=1080,1080', '--virtual-time-budget=12000', '--screenshot=' + png, 'file://' + f], { stdio: 'ignore' });
  execFileSync('sips', ['-s', 'format', 'jpeg', '-s', 'formatOptions', '88', png, '--out', jpg], { stdio: 'ignore' });
  fs.unlinkSync(png); fs.unlinkSync(f); console.log(jpg);
}
