// Fotos do grupo Antecipação do PB (1024x1024, área útil dentro do círculo do WhatsApp).
// Uso: node gera-foto-grupo-antecipacao.js <pasta-de-saída> <logo-vip-512.jpg> <thumb-live4.png>
const fs = require('fs'), path = require('path'), { execFileSync } = require('child_process');
const [saida, logo, thumb] = process.argv.slice(2).map(p => path.resolve(p));
const chrome = '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome';
const ouro = 'linear-gradient(180deg,#F6DE97 0%,#D9A944 45%,#A9782A 75%,#E2BC62 100%)';
const base = `*{margin:0;padding:0;box-sizing:border-box}html,body{width:1024px;height:1024px;overflow:hidden;background:#0b0b0b;font-family:Archivo,sans-serif;font-stretch:125%;position:relative}
.ouro{background:${ouro};-webkit-background-clip:text;background-clip:text;color:transparent}
.c{position:absolute;left:0;right:0;text-align:center}`;
const pecas = {
  antecipacao_a_selo_ouro: `<style>${base}
  .bg{position:absolute;inset:0;background:url(file://${logo}) center/1024px 1024px}
  .tapa{position:absolute;left:320px;top:750px;width:384px;height:122px;background:#0a0a0a;filter:blur(5px)}
  .pill{position:absolute;left:197px;width:630px;top:742px;height:100px;border:4px solid #D9A944;border-radius:70px;background:#0a0a0a;display:flex;align-items:center;justify-content:center}
  .pill b{font-weight:800;font-size:54px;letter-spacing:.03em}</style>
  <div class="bg"></div><div class="tapa"></div><div class="pill"><b class="ouro">ANTECIPAÇÃO</b></div>`,
  antecipacao_b_prioritario: `<style>${base}
  .anel{position:absolute;inset:30px;border-radius:50%;border:9px solid #D9A944}
  .bg{position:absolute;inset:0;background:radial-gradient(circle at 50% 42%,#222,#0b0b0b 70%)}
  .p{position:absolute;left:406px;top:172px;width:212px;height:301px;background:url(file://${logo}) -487px -292px/1229px 1229px;filter:contrast(1.5) brightness(.92);mix-blend-mode:lighten}
  </style><div class="bg"></div><div class="anel"></div><div class="p"></div>
  <div class="c ouro" style="top:498px;font-weight:900;font-size:54px;letter-spacing:.02em">ATENDIMENTO</div>
  <div class="c ouro" style="top:562px;font-weight:900;font-size:98px;letter-spacing:-.03em">PRIORITÁRIO</div>
  <div class="c" style="top:700px;color:#eee;font-weight:700;font-size:36px;letter-spacing:.24em;font-stretch:100%">PATRIMÔNIO BRASIL</div>`,
  antecipacao_c_instagram: `<style>${base}body{background:#141414}
  .bg{position:absolute;inset:0;background:radial-gradient(circle at 50% 45%,#262626,#111 72%)}
  .logo{position:absolute;left:197px;top:188px;width:630px;height:170px;background:url(file://${thumb}) -135px -100px/2560px 1440px no-repeat;mix-blend-mode:lighten}
  .pill{position:absolute;left:0;right:0;top:646px;text-align:center}.pill span{display:inline-block;background:#E8832A;color:#161616;font-weight:900;font-size:44px;letter-spacing:-.025em;padding:20px 38px;border-radius:14px}
  </style><div class="bg"></div><div class="logo"></div>
  <div class="c" style="top:414px;color:#fff;font-weight:800;font-size:58px;letter-spacing:-.02em">GRUPO DE</div>
  <div class="c" style="top:486px;color:#E8832A;font-weight:900;font-size:94px;letter-spacing:-.045em">ANTECIPAÇÃO</div>
  <div class="pill"><span>ATENDIMENTO PRIORITÁRIO</span></div>`,
};
fs.mkdirSync(saida, { recursive: true });
for (const [id, corpo] of Object.entries(pecas)) {
  const f = path.join(saida, id + '.html');
  fs.writeFileSync(f, `<!doctype html><html><head><meta charset="utf-8"><link href="https://fonts.googleapis.com/css2?family=Archivo:wdth,wght@100..125,400..900&display=swap" rel="stylesheet"></head><body>${corpo}</body></html>`);
  const png = path.join(saida, id + '.png'), jpg = path.join(saida, id + '.jpg');
  execFileSync(chrome, ['--headless=new', '--disable-gpu', '--hide-scrollbars', '--allow-file-access-from-files', '--window-size=1024,1024', '--virtual-time-budget=12000', '--screenshot=' + png, 'file://' + f], { stdio: 'ignore' });
  execFileSync('sips', ['-s', 'format', 'jpeg', '-s', 'formatOptions', '92', png, '--out', jpg], { stdio: 'ignore' });
  fs.unlinkSync(png); fs.unlinkSync(f);
  console.log(jpg);
}
