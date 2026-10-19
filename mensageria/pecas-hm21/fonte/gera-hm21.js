// Artes da régua HM21 (live de 21/10, 19h30, ex-alunos do Holding Masters).
// Identidade: régua THB das 3 células do João (grafite, laranja, IBM Plex) + foto do Marcio (modelo Pedro Sobral).
// Uso: node gera-hm21.js <pasta-de-fotos> <pasta-de-saida>
const fs = require('fs'), path = require('path'), { execFileSync } = require('child_process');
const [fotos, saida, modo] = process.argv.slice(2);
const aviso = modo === 'aviso';
const chrome = '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome';
fs.mkdirSync(saida, { recursive: true });

const pecas = [
  { id: 'hm21_r1_nmql', dia: 'seg 19/10 20h30', foto: 'hoje_a.jpg', pos: '58% 20%', tag: 'O QUE MUDOU',
    h1: 'A Holding de 3 células', em: 'saiu do Sistema.', apoio: 'Na quarta, eu explico ao vivo o que mudou e por quê.' },
  { id: 'hm21_r1_mql', dia: 'seg 19/10 20h30', foto: 'B1.jpg', pos: '55% 20%', tag: 'PARA QUEM JÁ ESTRUTUROU',
    h1: 'Você já montou holding', em: 'no modelo anterior?', apoio: 'Na quarta, eu mostro o que muda para essas estruturas.' },
  { id: 'hm21_r2_nmql', dia: 'ter 20/10 09h', foto: 'pilar3_foto1.jpg', pos: '30% 30%', tag: 'A PERGUNTA',
    h1: 'Segue igual', em: 'ou muda tudo?', apoio: 'Eu não vou responder aqui. Na quarta, ao vivo, você vai ver.' },
  { id: 'hm21_btw_mql', dia: 'ter 20/10 09h', foto: 'A1.jpg', pos: '55% 20%', tag: 'NA MINHA PAUTA',
    h1: 'E as holdings que', em: 'você já entregou?', apoio: 'Está na minha pauta de quarta. Traga o seu caso.' },
  { id: 'hm21_m1', dia: 'ter 20/10 17h', foto: 'C1.jpg', pos: '60% 20%', tag: 'VÉSPERA',
    h1: 'Amanhã,', em: '19h30.', apoio: 'Preparei essa reunião para quem passou pelo Holding Masters.' },
];

const html = p => `<!doctype html><html lang="pt-BR"><head><meta charset="utf-8">
<link href="https://fonts.googleapis.com/css2?family=IBM+Plex+Sans:wght@400;500;600;700&family=IBM+Plex+Serif:wght@600;700&display=swap" rel="stylesheet">
<style>
*{box-sizing:border-box;margin:0;padding:0}
html,body{width:1080px;height:1350px;overflow:hidden;background:#1B1E23;font-family:'IBM Plex Sans',sans-serif;color:#F5F3EF}
.foto{position:absolute;right:0;top:0;width:560px;height:1350px;background:url('${p.foto}') ${p.pos}/cover no-repeat}
.fade{position:absolute;right:0;top:0;width:560px;height:1350px;background:linear-gradient(90deg,#1B1E23 0%,rgba(27,30,35,.75) 22%,rgba(27,30,35,0) 55%),linear-gradient(0deg,#1B1E23 0%,rgba(27,30,35,0) 35%)}
.top{position:absolute;left:0;top:0;width:100%;height:12px;background:#E8700A}
.head{position:absolute;left:84px;right:84px;top:58px;display:flex;justify-content:space-between;align-items:flex-start}
.quem{font-weight:700;font-size:28px;line-height:1.2}
.quem span{display:block;font-weight:500;font-size:18px;letter-spacing:3px;color:#a9aeb6;margin-top:6px}
.tag{font-weight:600;font-size:19px;letter-spacing:3px;color:#F08A2C;text-align:right;max-width:280px;line-height:1.45;background:rgba(27,30,35,.7);padding:4px 0 4px 10px}
.bloco{position:absolute;left:84px;top:330px;width:560px}
.label{font-weight:600;font-size:21px;letter-spacing:4px;color:#a9aeb6}
h1{margin-top:22px;font-family:'IBM Plex Serif',serif;font-weight:700;font-size:${p.h1.length < 10 ? 112 : 80}px;line-height:1.05;letter-spacing:-1px;text-shadow:0 2px 18px rgba(0,0,0,.45)}
h1 em{display:block;font-style:normal;color:#F08A2C}
.apoio{margin-top:34px;font-size:34px;line-height:1.38;max-width:540px;text-shadow:0 2px 14px rgba(0,0,0,.5)}
.quando{position:absolute;left:84px;bottom:262px;display:flex;gap:0;border:2px solid #3a3f47;border-radius:14px;overflow:hidden;background:rgba(27,30,35,.85)}
.quando div{padding:18px 26px;border-right:2px solid #3a3f47}
.quando div:last-child{border-right:0}
.quando b{display:block;font-size:17px;letter-spacing:3px;color:#a9aeb6;font-weight:600}
.quando span{display:block;margin-top:4px;font-family:'IBM Plex Serif',serif;font-size:36px;font-weight:700}
.cta{position:absolute;left:84px;right:84px;bottom:80px;display:flex;align-items:center;justify-content:space-between;background:#E8700A;border-radius:16px;padding:30px 36px}
.cta .t{font-weight:700;font-size:36px;color:#fff}
.cta .s{font-size:22px;color:#FFE3C7;margin-top:4px;font-weight:500}
.info{position:absolute;left:84px;right:84px;bottom:80px;border-left:6px solid #E8700A;padding:6px 0 6px 28px;background:rgba(27,30,35,.85)}
.info .a{font-weight:600;font-size:20px;letter-spacing:3px;color:#F08A2C;margin-bottom:8px}
.info .b{font-size:31px;line-height:1.35;font-weight:500}
.cta .seta{font-size:62px;color:#fff;font-weight:700;line-height:1}
</style></head><body>
<div class="foto"></div><div class="fade"></div><div class="top"></div>
<div class="head"><div class="quem">Prof. Marcio Carvalho de Sá<span>${aviso ? 'COMUNICADO DO HOLDING MASTERS' : 'AOS EX-ALUNOS DO HOLDING MASTERS'}</span></div><div class="tag">${p.tag}</div></div>
<div class="bloco"><div class="label">REUNIÃO AO VIVO · QUA 21/10 · 19H30</div>
<h1>${p.h1}<em>${p.em}</em></h1><div class="apoio">${aviso ? 'Reunião sobre a atualização do método da Holding de 3 células.' : p.apoio}</div></div>
<div class="quando"><div><b>DIA</b><span>Quarta, 21/10</span></div><div><b>HORÁRIO</b><span>19h30</span></div><div><b>FUSO</b><span>Brasília</span></div></div>
${aviso ? `<div class="info"><div class="a">COMO PARTICIPAR</div><div class="b">Confira as informações da reunião na mensagem abaixo.</div></div>` : `<div class="cta"><div><div class="t">Toque em "Ver detalhes"</div><div class="s">e confira tudo sobre a reunião</div></div><div class="seta">↓</div></div>`}
</body></html>`;

for (const p of pecas) {
  fs.copyFileSync(path.join(fotos, p.foto), path.join(saida, p.foto));
  const f = path.join(saida, p.id + (aviso ? '_aviso' : '') + '.html');
  fs.writeFileSync(f, html(p));
  const out = path.join(saida, p.id + (aviso ? '_aviso' : '') + '.png');
  execFileSync(chrome, ['--headless=new', '--disable-gpu', '--hide-scrollbars', '--window-size=1080,1350',
    '--virtual-time-budget=10000', '--screenshot=' + out, 'file://' + f], { stdio: 'ignore' });
  console.log(path.basename(out), fs.statSync(out).size);
}
