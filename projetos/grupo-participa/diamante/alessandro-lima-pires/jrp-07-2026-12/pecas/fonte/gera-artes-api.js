// Artes do onboarding da API (ManyChat) da Jornada da Revolução Patrimonial.
// v3 (16/11): pouca foto do Alessandro. 3 artes no modelo do onboarding do ATM Elaine (98% concluída):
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

// 1) Inscrição confirmada (template / mensagem 1): a única com a foto do Alessandro
const inscricao = `${head}
.foto{position:absolute;left:50%;top:60px;transform:translateX(-50%);width:760px;height:760px;background:url('file://${path.join(fotos, 'r12.jpg')}') 50% 8%/cover no-repeat;
-webkit-mask-image:radial-gradient(circle 390px at 50% 50%,#000 92%,transparent 100%)}
.anel{position:absolute;left:146px;top:56px;width:788px;height:788px;border-radius:50%;border:4px solid rgba(212,175,55,.75)}
.txt{position:absolute;left:0;right:0;top:868px}
</style></head><body><div class="top"></div><div class="anel"></div><div class="foto"></div>
<div class="txt"><div class="kick">SUA INSCRIÇÃO ESTÁ 98% CONCLUÍDA</div><div class="barra"><i></i></div>
<h1 style="font-size:76px;margin-top:26px">Falta só 1 passo:<br><em>entre no grupo.</em></h1>
<div style="height:26px"></div><div class="cta">Toque em "Quero o link" ↓</div></div>
<div class="rod">${RODAPE}</div></body></html>`;

// 2) Grupo (mensagens 1, 2, 3 e 5): celular com o convite do grupo, foto do grupo em destaque
const grupo = `${head}
.cel{position:absolute;left:50%;top:300px;transform:translateX(-50%);width:520px;height:760px;border-radius:64px;background:#0b141a;border:14px solid #1f2633;box-shadow:0 30px 80px rgba(0,0,0,.6),0 0 0 2px #3a4560}
.notch{position:absolute;left:50%;top:14px;transform:translateX(-50%);width:150px;height:30px;border-radius:20px;background:#1f2633}
.av{margin:96px auto 0;width:250px;height:250px;border-radius:50%;background:url('file://${fotoGrupo}') center/cover;box-shadow:0 0 0 6px rgba(212,175,55,.8)}
.nome{margin-top:30px;text-align:center;font-weight:800;font-size:31px;color:#e9edef;padding:0 30px;line-height:1.2}
.sub{margin-top:12px;text-align:center;font-size:22px;color:#8696a0;font-weight:600}
.conv{margin:22px 34px 0;text-align:center;font-size:21px;color:#aebac1;line-height:1.4}
.btn{position:absolute;left:40px;right:40px;bottom:46px;height:84px;border-radius:50px;background:#25D366;color:#0b141a;font-weight:900;font-size:32px;display:flex;align-items:center;justify-content:center}
.mao{position:absolute;right:250px;top:1000px;font-size:96px;transform:rotate(-12deg);filter:drop-shadow(0 8px 14px rgba(0,0,0,.5))}
</style></head><body><div class="top"></div>
<div style="position:absolute;left:0;right:0;top:70px"><div class="kick">O LINK DE CADA LIVE SAI SÓ AQUI</div>
<h1 style="font-size:78px;margin-top:22px">Entre no <em>grupo oficial.</em></h1></div>
<div class="cel"><div class="notch"></div><div class="av"></div>
<div class="nome">Jornada da Revolução Patrimonial</div><div class="sub">Grupo · Convite do WhatsApp</div>
<div class="conv">Só eu e a minha equipe enviamos mensagens. Os links das lives chegam aqui primeiro.</div>
<div class="btn">Entrar no grupo</div></div><div class="mao">👆</div>
<div class="rod" style="bottom:80px">${RODAPE}</div>
<div class="rod" style="bottom:36px;color:#E6C565">TOQUE EM "ENTRAR NO GRUPO", NA MENSAGEM ABAIXO</div></body></html>`;

// 3) E-book (mensagem 4): capa do e-book + o que recebe + como receber
const ebook = `${head}
.capa{position:absolute;left:96px;top:330px;width:400px;height:560px;border-radius:8px 18px 18px 8px;background:linear-gradient(160deg,#16274a,#0b1529);border:2px solid #3a4a6e;
box-shadow:-16px 0 0 #0a1222,26px 30px 60px rgba(0,0,0,.6);transform:perspective(1400px) rotateY(14deg);padding:44px 38px;display:flex;flex-direction:column}
.capa .t1{font-weight:800;font-size:19px;letter-spacing:4px;color:#E6C565}
.capa .n{font-family:'Playfair Display',serif;font-weight:900;font-size:170px;line-height:.9;background:${ouro};-webkit-background-clip:text;color:transparent;margin-top:26px}
.capa .t2{font-family:'Playfair Display',serif;font-weight:900;font-size:40px;line-height:1.1;margin-top:8px}
.capa .t3{font-size:21px;line-height:1.35;color:#c9d0dd;margin-top:16px;font-weight:600}
.capa .a{margin-top:auto;font-weight:700;font-size:18px;letter-spacing:2px;color:#9aa3b5;border-top:2px solid #2c3a5a;padding-top:16px}
.selo{position:absolute;left:400px;top:300px;width:150px;height:150px;border-radius:50%;background:${ouro};color:#0d1424;display:flex;align-items:center;justify-content:center;text-align:center;font-weight:900;font-size:24px;line-height:1.1;transform:rotate(12deg);box-shadow:0 10px 30px rgba(0,0,0,.5)}
.lado{position:absolute;left:580px;right:70px;top:340px}
.lado h3{font-weight:800;font-size:22px;letter-spacing:4px;color:#E6C565;margin-bottom:22px}
.it{display:flex;gap:14px;font-size:26px;line-height:1.3;font-weight:600;margin-bottom:22px}.it b{color:#E6C565;font-size:28px}
.passos{position:absolute;left:96px;right:96px;top:960px;display:flex;gap:16px}
.ps{flex:1;background:rgba(255,255,255,.04);border:2px solid #2c3650;border-radius:16px;padding:18px 18px}
.ps b{display:block;font-family:'Playfair Display',serif;font-size:40px;color:#E6C565;line-height:1}
.ps span{display:block;margin-top:8px;font-size:21px;line-height:1.3;font-weight:600}
</style></head><body><div class="top"></div>
<div style="position:absolute;left:0;right:0;top:64px"><div class="kick">UM PRESENTE PARA VOCÊ</div>
<h1 style="font-size:72px;margin-top:20px">Responda em 2 minutos<br>e <em>ganhe o e-book.</em></h1></div>
<div class="capa"><div class="t1">E-BOOK GRATUITO</div><div class="n">5</div><div class="t2">problemas que você evita</div>
<div class="t3">ao fazer uma estrutura patrimonial</div><div class="a">ALESSANDRO LIMA PIRES</div></div>
<div class="selo">GRÁTIS<br>NA HORA</div>
<div class="lado"><h3>O QUE VOCÊ RECEBE</h3>
<div class="it"><b>✓</b>Os 5 problemas que uma estrutura patrimonial evita para a sua família</div>
<div class="it"><b>✓</b>Leitura rápida, em PDF, para ler antes das lives</div>
<div class="it"><b>✓</b>Uma Jornada preparada para a sua realidade</div></div>
<div class="passos"><div class="ps"><b>1</b><span>Responda à pesquisa (sem nome, telefone ou e-mail)</span></div>
<div class="ps"><b>2</b><span>Toque em Enviar, no final</span></div>
<div class="ps"><b>3</b><span>O link do e-book aparece na hora</span></div></div>
<div class="rod" style="color:#E6C565">TOQUE EM "QUERO O E-BOOK", NA MENSAGEM ABAIXO</div></body></html>`;

fs.mkdirSync(saida, { recursive: true });
for (const [id, doc] of Object.entries({ jrp_api_inscricao: inscricao, jrp_api_grupo: grupo, jrp_api_ebook: ebook })) {
  const f = path.join(saida, id + '.html'); fs.writeFileSync(f, doc);
  const png = path.join(saida, id + '.png'), jpg = path.join(saida, id + '.jpg');
  execFileSync(chrome, ['--headless=new', '--disable-gpu', '--hide-scrollbars', '--allow-file-access-from-files', '--window-size=1080,1350', '--virtual-time-budget=12000', '--screenshot=' + png, 'file://' + f], { stdio: 'ignore' });
  execFileSync('sips', ['-s', 'format', 'jpeg', '-s', 'formatOptions', '88', png, '--out', jpg], { stdio: 'ignore' });
  fs.unlinkSync(png); fs.unlinkSync(f); console.log(jpg);
}
