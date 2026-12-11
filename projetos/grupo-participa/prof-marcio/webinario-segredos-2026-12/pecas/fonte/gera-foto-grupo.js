// tipo: script · atualizado: 2026-12-10
// Foto do grupo do webinário Segredos da Holding Familiar (15/12): modelo da foto de perfil do HT (círculo laranja fino com brilho,
// Marcio no centro, data branca com brilho no meio, fundo escuro). Modelo mandado pelo Marcos Paulo em 08/12 ("25/09").
// Uso: node gera-foto-perfil.js → ../artes/segredos_foto_grupo.jpg
const fs = require('fs'), path = require('path'), { execFileSync } = require('child_process');
const OUT = path.resolve(__dirname, '../artes'), FOTO = path.resolve(__dirname, '../../../holding-total-2026-12/pecas/fonte/met/DSC02022_t.png');
const chrome = '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome';
const html = `<html><head><meta charset="utf-8"><style>
@import url('https://fonts.googleapis.com/css2?family=Montserrat:wght@500;600&display=block');
*{margin:0;padding:0}html,body{width:1080px;height:1080px;overflow:hidden;background:#0d1110}
.fundo{position:absolute;inset:0;background:radial-gradient(circle at 50% 42%,#3a4440 0,#232b28 45%,#121614 80%,#0b0d0c 100%)}
.fundo:after{content:'';position:absolute;inset:0;background:repeating-linear-gradient(90deg,rgba(255,255,255,.025) 0 2px,transparent 2px 120px),linear-gradient(180deg,transparent 0,transparent 38%,rgba(0,0,0,.18) 38.5%,transparent 41%);filter:blur(6px)}
.anel{position:absolute;left:40px;top:20px;width:1000px;height:1000px;border-radius:50%;border:7px solid #ff7a1a;box-shadow:0 0 28px 6px rgba(255,122,26,.75),inset 0 0 28px 6px rgba(255,122,26,.55)}
.marcio{position:absolute;left:50%;top:150px;height:1180px;transform:translateX(-52%);filter:drop-shadow(0 20px 40px rgba(0,0,0,.6))}
.base{position:absolute;left:0;right:0;bottom:0;height:420px;background:linear-gradient(180deg,transparent,rgba(8,10,9,.55) 70%)}
.data{position:absolute;left:0;right:0;top:650px;text-align:center;font-family:Montserrat,sans-serif;font-weight:600;font-size:200px;letter-spacing:4px;color:#fff;
 text-shadow:0 0 18px rgba(255,255,255,.95),0 0 46px rgba(255,255,255,.6),0 0 90px rgba(255,255,255,.35)}
</style></head><body><div class="fundo"></div><img class="marcio" src="file://${FOTO}"><div class="base"></div><div class="anel"></div><div class="data">15/12</div></body></html>`;
const h = path.join(OUT, '.perfil.html'), png = path.join(OUT, '.perfil@2x.png'), jpg = path.join(OUT, 'segredos_foto_grupo.jpg');
fs.writeFileSync(h, html);
execFileSync(chrome, ['--headless=new', '--disable-gpu', '--hide-scrollbars', '--allow-file-access-from-files', '--window-size=1080,1080',
  '--force-device-scale-factor=2', '--virtual-time-budget=15000', '--screenshot=' + png, 'file://' + h], { stdio: 'ignore' });
execFileSync('sips', ['-z', '1080', '1080', '-s', 'format', 'jpeg', '-s', 'formatOptions', '90', png, '--out', jpg], { stdio: 'ignore' });
fs.unlinkSync(png); fs.unlinkSync(h); console.log(jpg);
