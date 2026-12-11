// Artes de grupo "Faltam N dias" do Seminário da Jornada da Revolução Patrimonial (ALP, 07 a 09/12/2026).
// Mesma identidade das artes da API: fundo azul-marinho, foto do Alessandro no círculo dourado, Playfair + Montserrat.
// Uso: node gera-faltam.js <foto.jpg> <pasta-de-saída>
const fs = require('fs'), path = require('path'), { execFileSync } = require('child_process');
const [foto, saida] = process.argv.slice(2).map(p => path.resolve(p));
const chrome = '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome';
const css = `*{margin:0;padding:0;box-sizing:border-box}html,body{width:1080px;height:1350px;overflow:hidden}
body{background:radial-gradient(ellipse at 50% 30%,#18284a 0%,#0c1630 55%,#070d1e 100%);font-family:Montserrat,sans-serif;color:#fff;text-align:center;position:relative}
.selo{position:absolute;top:70px;left:0;right:0;font-weight:700;font-size:26px;letter-spacing:7px;color:#d9b75a;text-transform:uppercase}
.foto{position:absolute;top:140px;left:290px;width:500px;height:500px;border-radius:50%;border:4px solid #c9a227;background:url(file://${foto}) center/cover;box-shadow:0 0 60px rgba(201,162,39,.25)}
.falta{position:absolute;top:690px;left:0;right:0;font-family:'Playfair Display',serif;font-weight:900;font-size:120px;line-height:1}
.falta b{color:#e3c35f;font-variant-numeric:lining-nums}
.ev{position:absolute;top:850px;left:80px;right:80px;font-family:'Playfair Display',serif;font-weight:700;font-size:46px;line-height:1.2}
.motivo{position:absolute;top:1000px;left:150px;right:150px;font-weight:500;font-size:32px;line-height:1.4;color:#d6dbe6}
.data{position:absolute;bottom:80px;left:250px;right:250px;padding:22px 0;border-radius:999px;background:linear-gradient(180deg,#f0d47a,#c9a227);color:#0c1630;font-weight:800;font-size:30px;letter-spacing:1px}`;
const peca = (n, txt, motivo) => `<style>${css}</style><div class="selo">Dr. Alessandro Lima Pires</div><div class="foto"></div>
<div class="falta">${txt}</div><div class="ev">Seminário da Jornada da<br>Revolução Patrimonial</div><div class="motivo">${motivo}</div><div class="data">07, 08 E 09/12 · 19H30</div>`;
const pecas = {
  jrp_grupo_faltam3: peca(3, 'Faltam <b>3</b> dias', 'O inventário pode levar de 20% a 40% do que você construiu.'),
  jrp_grupo_faltam2: peca(2, 'Faltam <b>2</b> dias', 'Pai rico, filho nobre, neto pobre. Não precisa ser assim.'),
  jrp_grupo_falta1: peca(1, 'Falta <b>1</b> dia', 'Você pode ir embora, mas o seu legado fica.'),
};
fs.mkdirSync(saida, { recursive: true });
for (const [id, corpo] of Object.entries(pecas)) {
  const f = path.join(saida, id + '.html'), png = path.join(saida, id + '.png'), jpg = path.join(saida, id + '.jpg');
  fs.writeFileSync(f, `<!doctype html><html><head><meta charset="utf-8"><link href="https://fonts.googleapis.com/css2?family=Montserrat:wght@500;700;800&family=Playfair+Display:wght@700;900&display=swap" rel="stylesheet"></head><body>${corpo}</body></html>`);
  execFileSync(chrome, ['--headless=new', '--disable-gpu', '--hide-scrollbars', '--allow-file-access-from-files', '--window-size=1080,1350', '--virtual-time-budget=12000', '--screenshot=' + png, 'file://' + f], { stdio: 'ignore' });
  execFileSync('sips', ['-s', 'format', 'jpeg', '-s', 'formatOptions', '90', png, '--out', jpg], { stdio: 'ignore' });
  fs.unlinkSync(png); fs.unlinkSync(f); console.log(jpg);
}
