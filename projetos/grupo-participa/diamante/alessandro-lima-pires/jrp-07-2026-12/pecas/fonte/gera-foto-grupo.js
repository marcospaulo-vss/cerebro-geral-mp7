// Fotos do grupo da Jornada da Revolução Patrimonial (ALP, dez/2026): 1024x1024, foto do ensaio do Alessandro
// e só a data de início (23/11) destacada embaixo, dentro do círculo do WhatsApp. Azul-marinho e dourado do e-mail.
// Uso: node gera-foto-grupo.js <pasta-das-fotos> <pasta-de-saída>
const fs = require('fs'), path = require('path'), { execFileSync } = require('child_process');
const [fotos, saida] = process.argv.slice(2).map(p => path.resolve(p));
const chrome = '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome';
const ouro = 'linear-gradient(180deg,#F3DC92 0%,#D4AF37 45%,#A8811F 80%,#E6C565 100%)';
const base = `*{margin:0;padding:0;box-sizing:border-box}html,body{width:1024px;height:1024px;overflow:hidden;background:#100f15;font-family:Montserrat,sans-serif;position:relative;font-variant-numeric:lining-nums}
.foto{position:absolute;background-repeat:no-repeat;background-size:100% auto;-webkit-mask-image:radial-gradient(ellipse 50% 60% at 50% 40%,#000 62%,transparent 100%)}
.sombra{position:absolute;inset:0;background:linear-gradient(180deg,rgba(8,12,24,0) 58%,rgba(8,12,24,.7) 76%,#080c18 92%)}
.ouro{background:${ouro};-webkit-background-clip:text;background-clip:text;color:transparent}
.c{position:absolute;left:0;right:0;text-align:center}`;
const foto = (f, w, x, y) => `<div class="foto" style="background-image:url(file://${path.join(fotos, f)});width:${w}px;height:${Math.round(w*1.78)}px;left:${x}px;top:${y}px"></div><div class="sombra"></div>`;
const pecas = {
  // A: sorrindo, mãos juntas (terno azul); data num selo dourado
  jrp_foto_grupo_a: `<style>${base}
  .pill{position:absolute;left:50%;transform:translateX(-50%);top:744px;background:${ouro};border-radius:90px;padding:18px 70px;box-shadow:0 10px 40px rgba(212,175,55,.35)}
  .pill b{font-family:'Playfair Display',serif;font-weight:900;font-size:118px;line-height:1;color:#0f2a4a;letter-spacing:-.01em}</style>
  ${foto('r8.jpg', 820, 102, -60)}<div class="pill"><b>23/11</b></div>`,
  // B: braços cruzados, sorrindo (terno cinza); INÍCIO + data grande em dourado
  jrp_foto_grupo_b: `<style>${base}
  .rot{top:704px;font-weight:800;font-size:40px;letter-spacing:.32em;color:#fff;padding-left:.32em}
  .data{top:752px;font-family:'Playfair Display',serif;font-weight:900;font-size:168px;line-height:1}
  .fio{position:absolute;top:722px;height:3px;width:120px;background:#D4AF37}</style>
  ${foto('r29.jpg', 820, 130, -50)}
  <div class="fio" style="left:212px"></div><div class="fio" style="right:212px"></div>
  <div class="c rot">INÍCIO</div><div class="c data ouro">23/11</div>`,
  // C: em pé, mão no punho (terno cinza); faixa azul com borda dourada
  jrp_foto_grupo_c: `<style>${base}
  .faixa{position:absolute;left:162px;right:162px;top:738px;height:150px;border:5px solid #D4AF37;border-radius:24px;background:rgba(15,42,74,.92);display:flex;align-items:center;justify-content:center;gap:30px}
  .faixa span{font-weight:800;font-size:34px;letter-spacing:.2em;color:#E6C565;line-height:1.1;text-align:right}
  .faixa b{font-family:'Playfair Display',serif;font-weight:900;font-size:112px;color:#fff;line-height:1}</style>
  ${foto('r16.jpg', 840, 82, -50)}
  <div class="faixa"><span>A PARTIR<br>DE</span><b>23/11</b></div>`,
};
fs.mkdirSync(saida, { recursive: true });
for (const [id, corpo] of Object.entries(pecas)) {
  const f = path.join(saida, id + '.html');
  fs.writeFileSync(f, `<!doctype html><html><head><meta charset="utf-8"><link href="https://fonts.googleapis.com/css2?family=Montserrat:wght@600;800&family=Playfair+Display:wght@900&display=swap" rel="stylesheet"></head><body>${corpo}</body></html>`);
  const png = path.join(saida, id + '.png'), jpg = path.join(saida, id + '.jpg');
  execFileSync(chrome, ['--headless=new', '--disable-gpu', '--hide-scrollbars', '--allow-file-access-from-files', '--window-size=1024,1024', '--virtual-time-budget=12000', '--screenshot=' + png, 'file://' + f], { stdio: 'ignore' });
  execFileSync('sips', ['-s', 'format', 'jpeg', '-s', 'formatOptions', '90', png, '--out', jpg], { stdio: 'ignore' });
  fs.unlinkSync(png); fs.unlinkSync(f);
  console.log(jpg);
}
