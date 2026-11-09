// Artes do grupo por dia de CPL (refeitas em 09/11 depois da crítica do Marcos Paulo: blur errado, tamanhos diferentes, poluídas).
// Regras: as pessoas da noite em todas as artes, todas do mesmo tamanho; a base some num degradê longo no fundo, como na linha do tempo do Falta 1
// (pb_falta1_prog_c_v2); pouco texto: logo, pílula, título, no máximo uma linha e o botão. O que muda de arte para arte é a ordem das pessoas
// (quem fica no centro), o espaçamento e o brilho. Uso: node gera-arte-grupo-dia.js <saida> <dia>   (dia = 1, 2 ou 3)
const fs = require('fs'), path = require('path'), { execFileSync } = require('child_process');
const [saida, dia = '1'] = process.argv.slice(2);
const chrome = '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome';
const RP = path.resolve(__dirname, '../../../referencias/fotos/recortes-pb');
const logo = path.resolve(__dirname, '../../copy/api/imagens/pb_cont_1_ig.jpg');
// Medidas do rosto em cada recorte (Vision, 09/11): largura W, altura H, centro do rosto fx, topo ft, altura fh, em pixels do arquivo.
// Cada foto é escalada para o rosto ficar com FACE px e o topo do rosto em Y0: todos do mesmo tamanho, mesmo sendo ensaios diferentes.
const FACE = 165, Y0 = 195;
const GENTE = { deyse: { f: 'deyse_engel.png', W: 799, H: 764, fx: 394, ft: 119, fh: 266 }, anthony: { f: 'anthony_sodre.png', W: 906, H: 779, fx: 408, ft: 127, fh: 283 },
  juliano: { f: 'juliano_santos.png', W: 1628, H: 2160, fx: 918, ft: 402, fh: 710 } };
const DIAS = {
  '1': { gente: ['deyse', 'anthony', 'juliano'], data: 'SEGUNDA · 09/11', tema: 'Será que a sua família precisa de <span class="o">estruturação patrimonial</span>?',
         amanha: { data: 'TERÇA · 10/11 · 19H30', tema: 'Como evitar o <span class="o">inventário</span> e proteger o seu patrimônio' } },
};
const D = DIAS[dia];
const css = `*{margin:0;padding:0;box-sizing:border-box}
html,body{width:1080px;height:1350px;overflow:hidden;font-family:Archivo,sans-serif;position:relative;color:#fff;background:#141414}
.abs{position:absolute}.o{color:#EF7D00}
.w{font-stretch:125%;font-weight:900;text-transform:uppercase;letter-spacing:-2px;line-height:.95;text-align:center;white-space:nowrap}
.logo{width:420px;height:105px;background:url(logo.jpg) -330px -85px/1080px 1350px;mix-blend-mode:lighten;filter:contrast(1.35) brightness(.92)}
.glow{border-radius:50%;background:radial-gradient(circle,rgba(239,125,0,.5) 0%,rgba(239,125,0,.16) 40%,transparent 70%)}
.btn{display:inline-block;background:#EF7D00;color:#141414;font-stretch:125%;font-weight:900;font-size:28px;padding:22px 46px;border-radius:10px;white-space:nowrap}
.pill{display:inline-block;background:#DE4438;color:#fff;font-weight:800;font-size:22px;letter-spacing:3px;padding:11px 24px;border-radius:999px}
.pilo{display:inline-block;border:2px solid #EF7D00;color:#EF7D00;font-weight:800;font-size:22px;letter-spacing:3px;padding:10px 24px;border-radius:999px}
.linha{font-weight:600;font-size:36px;line-height:1.25;text-align:center;color:#e8e8e8;max-width:860px}
.bloco{left:0;width:1080px;top:600px;height:540px;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:34px}`;
const head = `<!doctype html><html><head><meta charset="utf-8"><link href="https://fonts.googleapis.com/css2?family=Archivo:wdth,wght@62..125,400..900&display=swap" rel="stylesheet"><style>${css}</style></head><body>`;
// Pessoas: mesmo tamanho; ordem e espaçamento variam. A pessoa do centro fica à frente. Degradê único e longo na base, e nas laterais.
const topo = (ordem, passo, gx) => {
  const xs = [540 - passo, 540, 540 + passo];
  const gente = ordem.map((p, i) => { const q = GENTE[p], k = FACE / q.fh;
    return `<img class="abs" src="${q.f}" style="left:${xs[i] - q.fx * k}px;top:${Y0 - q.ft * k}px;width:${q.W * k}px;height:${q.H * k}px;filter:contrast(1.04) saturate(.9);-webkit-mask-image:linear-gradient(to bottom,#000 58%,transparent 97%),linear-gradient(to right,transparent 0,#000 14%,#000 86%,transparent 100%);-webkit-mask-composite:source-in;z-index:${i == 1 ? 3 : 2}">`; }).join('');
  return `<div class="abs glow" style="left:${gx - 420}px;top:-60px;width:840px;height:840px"></div><div class="abs" style="left:0;top:0;width:1080px;height:650px;overflow:hidden">${gente}</div>
<div class="abs" style="left:0;top:400px;width:1080px;height:420px;z-index:5;background:linear-gradient(to bottom,rgba(20,20,20,0) 0%,rgba(20,20,20,.6) 30%,rgba(20,20,20,.94) 55%,#141414 70%)"></div>
<div class="abs" style="left:0;top:120px;width:120px;height:560px;z-index:5;background:linear-gradient(to right,#141414,rgba(20,20,20,0))"></div>
<div class="abs" style="right:0;top:120px;width:120px;height:560px;z-index:5;background:linear-gradient(to left,#141414,rgba(20,20,20,0))"></div>
<div class="abs logo" style="left:330px;top:24px;z-index:6"></div>`;
};
const btn = t => `<div class="abs" style="left:0;width:1080px;top:1180px;text-align:center;z-index:6"><span class="btn">${t}</span></div>`;
const bloco = (...x) => `<div class="abs bloco" style="z-index:6">${x.join('')}</div>`;
const [a, b, c] = D.gente;
// Cada arte: ordem das pessoas (o do meio fica em destaque), espaçamento (300 = próximos, 340 = abertos) e centro do brilho.
const A = {
  hoje:   { o: [b, a, c], p: 320, g: 540, h: () => bloco(`<span class="pill">${D.data} · 19H30</span>`, `<div class="w" style="font-size:170px">É <span class="o">HOJE</span></div>`, `<div class="linha">${D.tema}</div>`) + btn('ATIVE O LEMBRETE') },
  video:  { o: [a, c, b], p: 300, g: 540, h: () => bloco(`<span class="pilo">HOJE · 19H30</span>`, `<div class="w" style="font-size:72px">O QUE UMA VIDA<br>INTEIRA <span class="o">CONSTRUIU</span></div>`, `<div class="linha">pode ir se perdendo em silêncio.</div>`) + btn('ASSISTA E ATIVE O LEMBRETE') },
  '1hora':{ o: [c, b, a], p: 340, g: 540, h: () => bloco(`<span class="pill">HOJE · 19H30</span>`, `<div class="w" style="font-size:104px">FALTA <span class="o">1 HORA</span></div>`, `<div class="linha">Se algo acontecesse amanhã, a sua família <span class="o">saberia o que fazer</span>?</div>`) + btn('ATIVE O LEMBRETE') },
  aovivo: { o: [b, c, a], p: 310, g: 540, h: () => bloco(`<span class="pill">● AO VIVO AGORA</span>`, `<div class="w" style="font-size:130px">ESTAMOS<br><span class="o">AO VIVO</span></div>`) + btn('ENTRE AGORA') },
  tempo:  { o: [a, b, c], p: 330, g: 540, h: () => bloco(`<span class="pill">● AO VIVO AGORA</span>`, `<div class="w" style="font-size:94px">AINDA <span class="o">DÁ TEMPO</span></div>`, `<div class="linha">Ainda vem o caso de uma família, do começo ao fim.</div>`) + btn('ENTRE AGORA AO VIVO') },
  amanha: { o: [c, a, b], p: 320, g: 540, h: () => bloco(`<span class="pilo">AMANHÃ · ${D.amanha.data}</span>`, `<div class="w" style="font-size:72px">OBRIGADO <span class="o">POR HOJE</span></div>`, `<div class="linha">${D.amanha.tema}</div>`) + btn('ATIVE O LEMBRETE DE AMANHÃ') },
};
fs.mkdirSync(saida, { recursive: true }); fs.copyFileSync(logo, path.join(saida, 'logo.jpg'));
for (const p of D.gente) fs.copyFileSync(path.join(RP, GENTE[p].f), path.join(saida, GENTE[p].f));
for (const [k, v] of Object.entries(A)) {
  const id = `pb_cpl${dia}_grupo_${k}_v3`, f = path.join(saida, id + '.html');
  fs.writeFileSync(f, `${head}${topo(v.o, v.p, v.g)}${v.h()}</body></html>`);
  const o2 = path.join(saida, id + '@2x.png'), out = path.join(saida, id + '.jpg');
  execFileSync(chrome, ['--headless=new', '--disable-gpu', '--hide-scrollbars', '--window-size=1080,1350', '--force-device-scale-factor=2', '--virtual-time-budget=12000', '--screenshot=' + o2, 'file://' + f], { stdio: 'ignore' });
  execFileSync('sips', ['-s', 'format', 'jpeg', '-s', 'formatOptions', '93', '-z', '1350', '1080', o2, '--out', out], { stdio: 'ignore' });
  console.log(out);
}
