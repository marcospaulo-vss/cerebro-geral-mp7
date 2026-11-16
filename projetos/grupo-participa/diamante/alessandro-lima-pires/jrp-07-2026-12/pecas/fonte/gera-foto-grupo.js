// Fotos do grupo da Jornada da Revolução Patrimonial (ALP, dez/2026), no modelo do Marcio (16/11):
// foto cheia, anel de luz em volta do rosto e a data de início (23/11) grande e brilhante sobre o peito.
// Uso: node gera-foto-grupo.js <pasta-das-fotos> <pasta-de-saída>
const fs = require('fs'), path = require('path'), { execFileSync } = require('child_process');
const [fotos, saida] = process.argv.slice(2).map(p => path.resolve(p));
const chrome = '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome';
const base = `*{margin:0;padding:0;box-sizing:border-box}html,body{width:1024px;height:1024px;overflow:hidden;background:#100f15;font-family:Montserrat,sans-serif;position:relative}
.foto{position:absolute;left:0;top:0;width:1024px;height:1024px;background-repeat:no-repeat}
.escuro{position:absolute;inset:0;background:linear-gradient(180deg,rgba(0,0,0,0) 50%,rgba(0,0,0,.45) 100%)}
.anel{position:absolute;left:20px;top:14px;width:984px;height:984px;border-radius:50%}
.data{position:absolute;left:0;right:0;top:600px;text-align:center;font-weight:800;font-size:232px;line-height:1;letter-spacing:-.01em;color:#fff;font-variant-numeric:lining-nums}`;
const anel = cor => `border:7px solid ${cor};box-shadow:0 0 18px ${cor},0 0 46px ${cor},inset 0 0 18px ${cor}`;
const brilho = cor => `text-shadow:0 0 6px rgba(255,255,255,.35),0 0 22px ${cor},0 4px 18px rgba(0,0,0,.45)`; // brilho reduzido (16/11)
const peca = (f, size, pos, corAnel, corBrilho, data = '23/11') => `<style>${base}</style>
  <div class="foto" style="background-image:url(file://${path.join(fotos, f)});background-size:${size};background-position:${pos}"></div>
  <div class="escuro"></div><div class="anel" style="${anel(corAnel)}"></div>
  <div class="data" style="${brilho(corBrilho)}">${data}</div>`;
const pecas = {
  // Escolhida em 16/11: retrato 12, anel laranja. Duas datas para decidir: 1ª live (23/11) ou seminário (07/12)
  jrp_foto_grupo_c_2311: peca('r12.jpg', '1100px auto', '50% -170px', '#FF7A1A', 'rgba(255,140,60,.35)', '23/11'),
  jrp_foto_grupo_c_0712: peca('r12.jpg', '1100px auto', '50% -170px', '#FF7A1A', 'rgba(255,140,60,.35)', '07/12'),
};
fs.mkdirSync(saida, { recursive: true });
for (const [id, corpo] of Object.entries(pecas)) {
  const f = path.join(saida, id + '.html');
  fs.writeFileSync(f, `<!doctype html><html><head><meta charset="utf-8"><link href="https://fonts.googleapis.com/css2?family=Montserrat:wght@800&display=swap" rel="stylesheet"></head><body>${corpo}</body></html>`);
  const png = path.join(saida, id + '.png'), jpg = path.join(saida, id + '.jpg');
  execFileSync(chrome, ['--headless=new', '--disable-gpu', '--hide-scrollbars', '--allow-file-access-from-files', '--window-size=1024,1024', '--virtual-time-budget=12000', '--screenshot=' + png, 'file://' + f], { stdio: 'ignore' });
  execFileSync('sips', ['-s', 'format', 'jpeg', '-s', 'formatOptions', '90', png, '--out', jpg], { stdio: 'ignore' });
  fs.unlinkSync(png); fs.unlinkSync(f);
  console.log(jpg);
}
