// Recuperação de grupo (VIP e GERAL), contagem regressiva: arte dos 5 especialistas (pb_rec_grupo_esp, a de melhor resultado em 27/10) com "Faltam N dias · entre agora" (pedido do Marcos Paulo em 03/11).
// Uso: node gera-arte-rec-0311.js <pasta-de-saida> [dias que faltam, padrão 6]
const fs = require('fs'), path = require('path'), { execFileSync } = require('child_process');
const [saida, dias = '6'] = process.argv.slice(2);
const chrome = '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome';
const base = path.resolve(__dirname, '../../../referencias/marca-pb/criativo-especialistas.png');
const id = `pb_rec_grupo_faltam${dias}`;
const html = `<!doctype html><html><head><meta charset="utf-8">
<link href="https://fonts.googleapis.com/css2?family=Archivo:wght@500;600;700;800;900&display=swap" rel="stylesheet">
<style>
*{margin:0;padding:0;box-sizing:border-box}
html,body{width:1080px;height:1350px;overflow:hidden;font-family:Archivo,sans-serif;color:#1D1D1B;background:#fff;position:relative}
.bg{position:absolute;inset:0;width:1080px;height:1350px}
.tapa{position:absolute;left:150px;top:800px;width:780px;height:550px;background:#fff;box-shadow:0 0 22px 18px #fff}
.c{position:absolute;width:100%;text-align:center}
.rot{top:806px;font-weight:800;font-size:23px;letter-spacing:5px;color:#BC3709}
.h{top:850px;font-weight:900;font-size:128px;line-height:1;letter-spacing:-4px}
.h em{font-style:normal;color:#EF7D00}
.sub{top:1010px;font-weight:700;font-size:36px;letter-spacing:-.5px}
.bt{top:1100px}
.bt span{display:inline-block;background:linear-gradient(90deg,#BC3709,#EF7D00);color:#fff;font-weight:900;font-size:34px;letter-spacing:2px;padding:24px 56px;border-radius:999px;box-shadow:0 12px 28px rgba(188,55,9,.28)}
.rod{top:1240px;font-weight:700;font-size:21px;letter-spacing:4px;color:#7a7a74}
.rod b{color:#EF7D00}
</style></head><body>
<img class="bg" src="base.png"><div class="tapa"></div>
<div class="c rot">SEMINÁRIO PATRIMÔNIO BRASIL</div>
<div class="c h">Faltam <em>${dias} dias</em></div>
<div class="c sub">O link das aulas sai no grupo. Entre agora.</div>
<div class="c bt"><span>ENTRAR NO GRUPO ›</span></div>
<div class="c rod">AULAS 09, 10 E 11/11 <b>·</b> 19H30 <b>·</b> AO VIVO</div>
</body></html>`;
fs.mkdirSync(saida, { recursive: true });
fs.copyFileSync(base, path.join(saida, 'base.png'));
const f = path.join(saida, id + '.html');
fs.writeFileSync(f, html);
const out2x = path.join(saida, id + '@2x.png'), out = path.join(saida, id + '.jpg');
execFileSync(chrome, ['--headless=new', '--disable-gpu', '--hide-scrollbars', '--window-size=1080,1350',
  '--force-device-scale-factor=2', '--virtual-time-budget=12000', '--screenshot=' + out2x, 'file://' + f], { stdio: 'ignore' });
execFileSync('sips', ['-s', 'format', 'jpeg', '-s', 'formatOptions', '88', '-z', '1350', '1080', out2x, '--out', out], { stdio: 'ignore' });
console.log(out);
