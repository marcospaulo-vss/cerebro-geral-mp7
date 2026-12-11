// Artes do onboarding da API (ManyChat) da Jornada da Revolução Patrimonial.
// v4 (16/11): despoluídas, só título, a peça principal e o botão. v3: pouca foto do Alessandro. 3 artes no modelo do onboarding do ATM Elaine (98% concluída):
//   inscricao (única com a foto dele), grupo (celular com o convite do grupo e a foto do grupo), ebook (capa + o que recebe + 3 passos).
// Uso: node gera-artes-api.js <pasta-das-fotos> <foto-do-grupo.jpg> <pasta-de-saída>
const fs = require('fs'), path = require('path'), { execFileSync } = require('child_process');
const [fotos, fotoGrupo, saida] = process.argv.slice(2).map(p => path.resolve(p));
const chrome = '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome';
const ouro = 'linear-gradient(180deg,#F3DC92,#D4AF37 55%,#A8811F)';
const css = `*{margin:0;padding:0;box-sizing:border-box}html,body{width:1080px;height:1350px;overflow:hidden;font-family:Montserrat,sans-serif;color:#F5F3EF;font-variant-numeric:lining-nums;position:relative;
background:radial-gradient(ellipse at 50% 30%,#1c2a48 0%,#0d1424 60%,#080c16 100%)}
.top{position:absolute;left:0;top:0;width:100%;height:12px;background:linear-gradient(90deg,#A8811F,#E6C565,#A8811F)}
.kick{font-weight:800;font-size:24px;letter-spacing:5px;color:#E6C565;text-align:center}
.barra{margin:20px auto 0;width:640px;height:18px;border-radius:20px;background:#26314a;overflow:hidden}.barra i{display:block;width:98%;height:100%;background:${ouro}}
h1{font-family:'Playfair Display',serif;font-weight:900;text-align:center;line-height:1.05;text-shadow:0 0 18px rgba(255,255,255,.12)}
h1 em{font-style:normal;color:#E6C565}
.cta{display:table;margin:0 auto;background:${ouro};color:#0d1424;font-weight:900;font-size:36px;padding:22px 46px;border-radius:80px;box-shadow:0 10px 34px rgba(212,175,55,.3)}
.rod{position:absolute;left:0;right:0;bottom:46px;text-align:center;font-weight:700;font-size:20px;letter-spacing:4px;color:#9aa3b5}`;
const head = `<!doctype html><html><head><meta charset="utf-8"><link href="https://fonts.googleapis.com/css2?family=Montserrat:wght@500;600;700;800;900&family=Playfair+Display:wght@800;900&display=swap" rel="stylesheet"><style>${css}`;
const RODAPE = 'LIVES AO VIVO · 19H30 (BRASÍLIA) · A PARTIR DE 23/11';

// v4: cada arte tem só um título, a peça principal e um botão. Sem barra, sem listas, sem rodapé.
const fim = `</body></html>`;
const titulo = (t, top) => `<h1 style="position:absolute;left:0;right:0;top:${top}px;font-size:92px">${t}</h1>`;
const botao = (t, bottom) => `<div class="cta" style="position:absolute;left:50%;transform:translateX(-50%);bottom:${bottom}px;font-size:40px;padding:26px 60px;white-space:nowrap">${t}</div>`;

const inscricao = `${head}
.foto{position:absolute;left:50%;top:150px;transform:translateX(-50%);width:700px;height:700px;border-radius:50%;background:url('file://${path.join(fotos, 'r12.jpg')}') 50% 14%/cover no-repeat;box-shadow:0 0 0 5px rgba(212,175,55,.85),0 30px 80px rgba(0,0,0,.55)}
</style></head><body><div class="foto"></div>
${titulo('Falta só <em>1 passo.</em>', 920)}${botao('QUERO O LINK ↓', 130)}${fim}`;

const grupo = `${head}
.cel{position:absolute;left:50%;top:330px;transform:translateX(-50%);width:500px;height:600px;border-radius:60px;background:#0b141a;border:12px solid #1f2633;box-shadow:0 30px 80px rgba(0,0,0,.6)}
.av{margin:90px auto 0;width:260px;height:260px;border-radius:50%;background:url('file://${fotoGrupo}') center/cover}
.nome{margin-top:34px;text-align:center;font-weight:800;font-size:32px;color:#e9edef;padding:0 34px;line-height:1.2}
.btn{position:absolute;left:40px;right:40px;bottom:46px;height:86px;border-radius:50px;background:#25D366;color:#0b141a;font-weight:900;font-size:34px;display:flex;align-items:center;justify-content:center}
</style></head><body>${titulo('Entre no <em>grupo.</em>', 110)}
<div class="cel"><div class="av"></div><div class="nome">Jornada da Revolução Patrimonial</div><div class="sub" style="text-align:center;margin-top:12px;font-size:23px;color:#8696a0;font-weight:600">Grupo oficial · WhatsApp</div></div>
${botao('ENTRAR NO GRUPO ↓', 110)}${fim}`;

const ebook = `${head}
.capa{position:absolute;left:50%;top:300px;width:480px;height:660px;margin-left:-240px;border-radius:8px 20px 20px 8px;background:linear-gradient(160deg,#16274a,#0b1529);border:2px solid #3a4a6e;
box-shadow:-18px 0 0 #0a1222,30px 34px 70px rgba(0,0,0,.6);transform:perspective(1600px) rotateY(-12deg);padding:54px 46px;display:flex;flex-direction:column}
.capa .n{font-family:'Playfair Display',serif;font-weight:900;font-size:230px;line-height:.85;background:${ouro};-webkit-background-clip:text;color:transparent}
.capa .t2{font-family:'Playfair Display',serif;font-weight:900;font-size:50px;line-height:1.08;margin-top:14px}
.capa .t3{font-size:27px;line-height:1.3;color:#c9d0dd;margin-top:16px;font-weight:600}
.capa .a{margin-top:auto;font-weight:700;font-size:19px;letter-spacing:3px;color:#9aa3b5}
.selo{position:absolute;left:720px;top:270px;width:150px;height:150px;border-radius:50%;background:${ouro};color:#0d1424;display:flex;align-items:center;justify-content:center;font-weight:900;font-size:30px;transform:rotate(12deg);box-shadow:0 10px 30px rgba(0,0,0,.5)}
</style></head><body>${titulo('Seu <em>e-book.</em>', 110)}
<div class="capa"><div class="n">5</div><div class="t2">problemas que você evita</div><div class="t3">ao fazer uma estrutura patrimonial</div><div class="a">ALESSANDRO LIMA PIRES</div></div>
<div class="selo">GRÁTIS</div>${botao('QUERO O E-BOOK ↓', 110)}${fim}`;

fs.mkdirSync(saida, { recursive: true });
for (const [id, doc] of Object.entries({ jrp_api_inscricao: inscricao, jrp_api_grupo: grupo, jrp_api_ebook: ebook })) {
  const f = path.join(saida, id + '.html'); fs.writeFileSync(f, doc);
  const png = path.join(saida, id + '.png'), jpg = path.join(saida, id + '.jpg');
  execFileSync(chrome, ['--headless=new', '--disable-gpu', '--hide-scrollbars', '--allow-file-access-from-files', '--window-size=1080,1350', '--virtual-time-budget=12000', '--screenshot=' + png, 'file://' + f], { stdio: 'ignore' });
  execFileSync('sips', ['-s', 'format', 'jpeg', '-s', 'formatOptions', '88', png, '--out', jpg], { stdio: 'ignore' });
  fs.unlinkSync(png); fs.unlinkSync(f); console.log(jpg);
}
