// Artes do onboarding da API (ManyChat) da Jornada da Revolução Patrimonial, uma por mensagem do fluxo.
// Layout das artes de API do ATM Marcio (foto à direita, mensagem à esquerda, faixa de ação embaixo),
// nas cores do ALP (azul-marinho e dourado), fotos do ensaio do Alessandro (uma foto por arte).
// Uso: node gera-artes-api.js <pasta-das-fotos> <pasta-de-saída>
const fs = require('fs'), path = require('path'), { execFileSync } = require('child_process');
const [fotos, saida] = process.argv.slice(2).map(p => path.resolve(p));
const chrome = '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome';
const L1 = [['LIVE 1', '23/11'], ['HORÁRIO', '19h30'], ['FUSO', 'Brasília']];
const pecas = [
  { id: 'jrp_api_0_template', foto: 'r12.jpg', pos: '50% 12%', tag: 'INSCRIÇÃO CONFIRMADA', h1: 'Você está', em: 'inscrito.', 
    apoio: 'Os links de cada live saem somente no grupo oficial do WhatsApp.', quando: L1, infoA: 'FALTA 1 PASSO', infoB: 'Toque em <b>QUERO O LINK</b>, na mensagem abaixo.' },
  { id: 'jrp_api_1_agenda', foto: 'r29.jpg', pos: '62% 12%', tag: 'ANOTE NA AGENDA', h1: 'Sempre às', em: '19h30.', agenda: true,
    infoA: 'O PASSO MAIS IMPORTANTE', infoB: 'Entre no grupo: é lá que eu envio o link de cada live.' },
  { id: 'jrp_api_2_grupo', foto: 'r28.jpg', pos: '50% 12%', tag: 'FALTA 1 PASSO', h1: 'Entre no', em: 'grupo.',
    apoio: 'Para não ficar sem o link da primeira live, no dia 23/11.', quando: L1, infoA: 'LEVA 5 SEGUNDOS', infoB: 'Toque em <b>ENTRAR NO GRUPO</b>, na mensagem abaixo.' },
  { id: 'jrp_api_3_depois', foto: 'r27.jpg', pos: '50% 12%', tag: 'UM ALERTA', h1: 'Não deixe para', em: 'depois.', size: 84,
    apoio: 'O link de cada live chega primeiro no grupo. Quem deixa para a última hora perde o começo.', quando: L1, infoA: 'LEVA 5 SEGUNDOS', infoB: 'Toque em <b>ENTRAR NO GRUPO</b>, na mensagem abaixo.' },
  { id: 'jrp_api_4_ebook', foto: 'r8.jpg', pos: '50% 12%', tag: 'UM PRESENTE PARA VOCÊ', h1: 'Ganhe o', em: 'e-book.',
    apoio: '“5 problemas que você evita ao fazer uma estrutura patrimonial”', ebook: true,
    infoA: 'RESPONDA EM 2 MINUTOS', infoB: 'Com as suas respostas, eu preparo a Jornada para a sua realidade. Toque em <b>QUERO O E-BOOK</b>.' },
  { id: 'jrp_api_5_lembrete', foto: 'r23.jpg', pos: '50% 14%', tag: 'LEMBRETE', h1: '23/11,', em: '19h30.',
    apoio: 'A primeira live da Jornada. O link sai somente no grupo.', quando: [['LIVE 1', 'Testamento, doação ou seguro?']], infoA: 'GARANTA O SEU LUGAR', infoB: 'Toque em <b>ENTRAR NO GRUPO</b>, na mensagem abaixo.' },
];
const AG = [['23/11', 'Testamento, doação ou seguro de vida?'], ['26/11', 'Lula reeleito: o que muda na herança?'], ['30/11', 'Reforma tributária e o futuro dos filhos'], ['03/12', 'Pré-seminário'], ['07 a 09/12', 'Seminário da Jornada']];
const html = p => `<!doctype html><html lang="pt-BR"><head><meta charset="utf-8">
<link href="https://fonts.googleapis.com/css2?family=Montserrat:wght@500;600;700;800&family=Playfair+Display:wght@800;900&display=swap" rel="stylesheet"><style>
*{box-sizing:border-box;margin:0;padding:0}
html,body{width:1080px;height:1350px;overflow:hidden;background:#0d1424;font-family:Montserrat,sans-serif;color:#F5F3EF;font-variant-numeric:lining-nums}
.foto{position:absolute;right:0;top:0;width:620px;height:1350px;background:url('file://${path.join(fotos, p.foto)}') ${p.pos}/cover no-repeat}
.fade{position:absolute;right:0;top:0;width:620px;height:1350px;background:linear-gradient(90deg,#0d1424 0%,rgba(13,20,36,.8) 22%,rgba(13,20,36,0) 55%),linear-gradient(0deg,#0d1424 0%,rgba(13,20,36,0) 38%)}
.top{position:absolute;left:0;top:0;width:100%;height:12px;background:linear-gradient(90deg,#A8811F,#E6C565,#A8811F)}
.head{position:absolute;left:84px;right:84px;top:58px;display:flex;justify-content:space-between;align-items:flex-start}
.quem{font-weight:800;font-size:28px;line-height:1.2}
.quem span{display:block;font-weight:600;font-size:17px;letter-spacing:3px;color:#b8bfcc;margin-top:6px}
.tag{font-weight:700;font-size:18px;letter-spacing:3px;color:#E6C565;text-align:right;max-width:300px;line-height:1.45;background:rgba(13,20,36,.7);padding:4px 0 4px 10px}
.bloco{position:absolute;left:84px;top:${p.agenda ? 250 : 320}px;width:560px}
.label{font-weight:700;font-size:20px;letter-spacing:4px;color:#b8bfcc}
h1{margin-top:20px;font-family:'Playfair Display',serif;font-weight:900;font-size:${p.size || 112}px;line-height:1.02;text-shadow:0 2px 18px rgba(0,0,0,.45)}
h1 em{display:block;font-style:normal;color:#E6C565}
.apoio{margin-top:32px;font-size:33px;line-height:1.38;max-width:540px;font-weight:500;text-shadow:0 2px 14px rgba(0,0,0,.5)}
.quando{position:absolute;left:84px;bottom:270px;display:flex;border:2px solid #2c3650;border-radius:14px;overflow:hidden;background:rgba(13,20,36,.88)}
.quando div{padding:18px 26px;border-right:2px solid #2c3650}.quando div:last-child{border-right:0}
.quando b{display:block;font-size:16px;letter-spacing:3px;color:#b8bfcc;font-weight:700}
.quando span{display:block;margin-top:4px;font-family:'Playfair Display',serif;font-size:36px;font-weight:800}
.ag{margin-top:34px;width:600px;background:rgba(13,20,36,.85);border:2px solid #2c3650;border-radius:14px;overflow:hidden}
.ag div{display:flex;align-items:center;gap:22px;padding:16px 24px;border-bottom:2px solid #2c3650}.ag div:last-child{border-bottom:0}
.ag b{font-family:'Playfair Display',serif;font-size:32px;color:#E6C565;min-width:120px}.ag span{font-size:24px;font-weight:600;line-height:1.25}
.livro{margin-top:30px;display:inline-block;background:linear-gradient(180deg,#F3DC92,#D4AF37 55%,#A8811F);color:#0d1424;font-weight:800;font-size:24px;letter-spacing:2px;padding:14px 26px;border-radius:10px}
.info{position:absolute;left:84px;right:84px;bottom:80px;border-left:6px solid #D4AF37;padding:8px 0 8px 28px;background:rgba(13,20,36,.88)}
.info .a{font-weight:700;font-size:19px;letter-spacing:3px;color:#E6C565;margin-bottom:8px}
.info .b{font-size:30px;line-height:1.35;font-weight:500}.info .b b{color:#E6C565;font-weight:800}
</style></head><body>
<div class="foto"></div><div class="fade"></div><div class="top"></div>
<div class="head"><div class="quem">Alessandro Lima Pires<span>JORNADA DA REVOLUÇÃO PATRIMONIAL</span></div><div class="tag">${p.tag}</div></div>
<div class="bloco"><div class="label">LIVES AO VIVO · ÀS 19H30 (BRASÍLIA)</div><h1>${p.h1}<em>${p.em}</em></h1>
${p.apoio ? `<div class="apoio">${p.apoio}</div>` : ''}
${p.ebook ? '<div class="livro">📘 E-BOOK GRATUITO</div>' : ''}
${p.agenda ? `<div class="ag">${AG.map(([d, t]) => `<div><b>${d}</b><span>${t}</span></div>`).join('')}</div>` : ''}</div>
${p.quando ? `<div class="quando">${p.quando.map(([a, b]) => `<div><b>${a}</b><span>${b}</span></div>`).join('')}</div>` : ''}
<div class="info"><div class="a">${p.infoA}</div><div class="b">${p.infoB}</div></div>
</body></html>`;
fs.mkdirSync(saida, { recursive: true });
for (const p of pecas) {
  const f = path.join(saida, p.id + '.html'); fs.writeFileSync(f, html(p));
  const png = path.join(saida, p.id + '.png'), jpg = path.join(saida, p.id + '.jpg');
  execFileSync(chrome, ['--headless=new', '--disable-gpu', '--hide-scrollbars', '--allow-file-access-from-files', '--window-size=1080,1350', '--virtual-time-budget=12000', '--screenshot=' + png, 'file://' + f], { stdio: 'ignore' });
  execFileSync('sips', ['-s', 'format', 'jpeg', '-s', 'formatOptions', '88', png, '--out', jpg], { stdio: 'ignore' });
  fs.unlinkSync(png); fs.unlinkSync(f); console.log(jpg);
}
