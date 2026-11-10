// Artes do "10 em 10" da CPL 2 (10/11, pedido do Marcos Paulo): durante a live, de 10 em 10 minutos nos grupos atuais (25 em 25 nos antigos),
// uma arte com quem está falando e o assunto do trecho (slides: Âncora Elaine Montenegro, Parte 1 Bruno Couto, Parte 2 Rafael Maione; horários do roteiro). Uma pessoa grande, pílula AO VIVO, título curto, botão.
// Mesmo padrão das artes v3 (rosto medido, degradê longo, fundo escuro). Uso: node gera-arte-10em10.js <saida>
const fs = require('fs'), path = require('path'), { execFileSync } = require('child_process');
const saida = process.argv[2];
const chrome = '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome';
const RP = path.resolve(__dirname, '../../../referencias/fotos/recortes-pb');
const logo = path.resolve(__dirname, '../../copy/api/imagens/pb_cont_1_ig.jpg');
const GENTE = { elaine: { f: 'elaine_estudio_sorriso_1.png', W: 818, H: 1727, fx: 406, ft: 136, fh: 284, nome: 'Elaine Montenegro' },
  bruno: { f: 'bruno_couto.png', W: 1080, H: 1080, fx: 538, ft: 423, fh: 302, nome: 'Bruno Couto' },
  maione: { f: 'rafael_maione.png', W: 1620, H: 1620, fx: 813, ft: 326, fh: 604, nome: 'Rafael Maione' } };
// hora, pessoa, título (html), linha de apoio
const A = [
  ['1940', 'elaine', 'HOJE, O TAMANHO DA <span class="o">SOLUÇÃO</span>', 'Como evitar o inventário e continuar no controle. Fique até o fim: tem um presente.'],
  ['1950', 'bruno', 'UM IMÓVEL. <span class="o">R$ 220 MIL</span> DE INVENTÁRIO', 'O caso real de uma família, número por número.'],
  ['2000', 'bruno', '<span class="o">44%</span> DO PATRIMÔNIO PERDIDO', 'Que número é esse? Está sendo revelado agora.'],
  ['2010', 'maione', 'O <span class="o">COFRE</span> DA FAMÍLIA', 'Os filhos entram, mas não decidem nada.'],
  ['2020', 'maione', 'E EU PERCO O CONTROLE? <span class="o">NÃO.</span>', 'Você compra, vende, administra e aluga. A palavra final é sua.'],
  ['2030', 'elaine', 'SUAS <span class="o">DÚVIDAS</span>, AO VIVO', 'Escreva no chat: as perguntas estão sendo respondidas agora.'],
  ['2040', 'elaine', 'O PRESENTE: A <span class="o">CALCULADORA</span>', 'A calculadora do inventário, só para quem está ao vivo.'],
  ['2050', 'elaine', 'PERDEU ALGO? <span class="o">VOLTE AO INÍCIO</span>', 'A calculadora está no link da live. Amanhã, 19h30, a noite 3.'],
];
const css = `*{margin:0;padding:0;box-sizing:border-box}
html,body{width:1080px;height:1350px;overflow:hidden;font-family:Archivo,sans-serif;position:relative;color:#fff;background:#141414}
.abs{position:absolute}.o{color:#EF7D00}
.w{font-stretch:125%;font-weight:900;text-transform:uppercase;letter-spacing:-1px;line-height:1;text-align:center;max-width:960px}
.logo{width:420px;height:105px;background:url(logo.jpg) -330px -85px/1080px 1350px;mix-blend-mode:lighten;filter:contrast(1.35) brightness(.92)}
.glow{border-radius:50%;background:radial-gradient(circle,rgba(239,125,0,.5) 0%,rgba(239,125,0,.16) 40%,transparent 70%)}
.btn{display:inline-block;background:#EF7D00;color:#141414;font-stretch:125%;font-weight:900;font-size:30px;padding:24px 50px;border-radius:10px;white-space:nowrap}
.pill{display:inline-block;background:#DE4438;color:#fff;font-weight:800;font-size:22px;letter-spacing:3px;padding:11px 24px;border-radius:999px}
.tag{display:inline-block;border-left:5px solid #EF7D00;background:rgba(30,30,30,.92);padding:12px 22px;font-weight:700;font-size:26px}
.linha{font-weight:600;font-size:34px;line-height:1.25;text-align:center;color:#e8e8e8;max-width:880px}
.bloco{left:0;width:1080px;top:690px;height:470px;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:30px}`;
const head = `<!doctype html><html><head><meta charset="utf-8"><link href="https://fonts.googleapis.com/css2?family=Archivo:wdth,wght@62..125,400..900&display=swap" rel="stylesheet"><style>${css}</style></head><body>`;
fs.mkdirSync(saida, { recursive: true }); fs.copyFileSync(logo, path.join(saida, 'logo.jpg'));
for (const q of Object.values(GENTE)) fs.copyFileSync(path.join(RP, q.f), path.join(saida, q.f));
A.forEach(([h, p, tit, lin], i) => {
  const q = GENTE[p], FACE = 250, k = FACE / q.fh, x = i % 2 ? 640 : 440, Y0 = p === 'elaine' ? 170 : 225;
  const tam = tit.replace(/<[^>]+>/g, '').length > 26 ? 72 : 88;
  const html = `${head}<div class="abs glow" style="left:${x - 450}px;top:-40px;width:900px;height:900px"></div>
<div class="abs" style="left:0;top:0;width:1080px;height:720px;overflow:hidden"><img class="abs" src="${q.f}" style="left:${x - q.fx * k}px;top:${Y0 - q.ft * k}px;width:${q.W * k}px;height:${q.H * k}px;filter:contrast(1.04) saturate(.9);-webkit-mask-image:linear-gradient(to bottom,#000 55%,transparent 96%),linear-gradient(to right,transparent 0,#000 12%,#000 88%,transparent 100%);-webkit-mask-composite:source-in"></div>
<div class="abs" style="left:0;top:420px;width:1080px;height:420px;background:linear-gradient(to bottom,rgba(20,20,20,0) 0%,rgba(20,20,20,.6) 30%,rgba(20,20,20,.94) 55%,#141414 70%)"></div>
<div class="abs logo" style="left:330px;top:24px"></div>
<div class="abs tag" style="${i % 2 ? 'left:60px' : 'right:60px'};top:560px">FALANDO AGORA · <span class="o">${q.nome}</span></div>
<div class="abs bloco"><span class="pill">● AO VIVO AGORA · NOITE 2</span><div class="w" style="font-size:${tam}px">${tit}</div><div class="linha">${lin}</div></div>
<div class="abs" style="left:0;width:1080px;top:1190px;text-align:center"><span class="btn">ENTRE AGORA AO VIVO</span></div></body></html>`;
  const id = `pb_cpl2_10m_${h}`, f = path.join(saida, id + '.html'); fs.writeFileSync(f, html);
  const o2 = path.join(saida, id + '@2x.png'), out = path.join(saida, id + '.jpg');
  execFileSync(chrome, ['--headless=new', '--disable-gpu', '--hide-scrollbars', '--window-size=1080,1350', '--force-device-scale-factor=2', '--virtual-time-budget=12000', '--screenshot=' + o2, 'file://' + f], { stdio: 'ignore' });
  execFileSync('sips', ['-s', 'format', 'jpeg', '-s', 'formatOptions', '93', '-z', '1350', '1080', o2, '--out', out], { stdio: 'ignore' });
  console.log(out);
});
