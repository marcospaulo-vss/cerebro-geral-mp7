// Artes do CPL 2 (10/11) com as pessoas da noite (pedido do Marcos Paulo às 13h20: "todas as artes estão falando da calculadora, preciso que apareça
// também as pessoas que vão participar"). Padrão v3 (rosto do mesmo tamanho, degradê longo, nome sob cada pessoa) + a calculadora como apoio (visor)
// + os 2 CTAs. Elaine Montenegro, Bruno Couto e Rafael Maione (recorte novo de 10/11, foto do Drive). Uso: node gera-arte-cpl2-gente.js <saida> [peças]
const fs = require('fs'), path = require('path'), { execFileSync } = require('child_process');
const [saida, ...SO] = process.argv.slice(2);
const chrome = '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome';
const RP = path.resolve(__dirname, '../../../referencias/fotos/recortes-pb');
const logo = path.resolve(__dirname, '../../copy/api/imagens/pb_cont_1_ig.jpg');
const FACE = 150, Y0 = 200;
const GENTE = { elaine: { f: 'elaine_estudio_sorriso_1.png', W: 818, H: 1727, fx: 406, ft: 136, fh: 284, nome: 'Elaine Montenegro' },
  bruno: { f: 'bruno_couto.png', W: 1080, H: 1080, fx: 538, ft: 423, fh: 302, nome: 'Bruno Couto' },
  maione: { f: 'rafael_maione.png', W: 1620, H: 1620, fx: 813, ft: 326, fh: 604, nome: 'Rafael Maione' } };
const css = `*{margin:0;padding:0;box-sizing:border-box}
html,body{width:1080px;height:1350px;overflow:hidden;font-family:Archivo,sans-serif;position:relative;color:#fff;background:#141414}
.abs{position:absolute}.o{color:#EF7D00}
.w{font-stretch:125%;font-weight:900;text-transform:uppercase;letter-spacing:-1px;line-height:1;text-align:center}
.logo{width:420px;height:105px;background:url(logo.jpg) -330px -85px/1080px 1350px;mix-blend-mode:lighten;filter:contrast(1.35) brightness(.92)}
.glow{border-radius:50%;background:radial-gradient(circle,rgba(239,125,0,.45) 0%,rgba(239,125,0,.14) 40%,transparent 70%)}
.pill{display:inline-block;background:#DE4438;color:#fff;font-weight:800;font-size:22px;letter-spacing:3px;padding:11px 24px;border-radius:999px}
.pilo{display:inline-block;border:2px solid #EF7D00;color:#EF7D00;font-weight:800;font-size:22px;letter-spacing:3px;padding:10px 24px;border-radius:999px}
.nome{font-weight:800;font-size:19px;letter-spacing:2px;text-transform:uppercase;color:#fff;text-align:center;width:300px;text-shadow:0 2px 10px #000}
.linha{font-weight:600;font-size:32px;line-height:1.25;text-align:center;color:#e8e8e8;max-width:900px}
.visor{display:inline-flex;align-items:center;gap:18px;background:linear-gradient(180deg,#1d1d1d,#101410);border:3px solid #333;border-radius:18px;padding:14px 26px;box-shadow:0 14px 40px rgba(0,0,0,.5)}
.visor b{font-family:'Share Tech Mono',monospace;font-weight:400;font-size:46px;color:#ff9a2e;text-shadow:0 0 14px rgba(255,140,0,.55);white-space:nowrap}
.visor i{font-style:normal;font-weight:800;font-size:17px;letter-spacing:2px;color:#bbb;text-align:left;line-height:1.3}
.cta{display:inline-flex;align-items:center;gap:10px;font-stretch:120%;font-weight:900;font-size:25px;padding:22px 28px;border-radius:12px;white-space:nowrap}
.c1{background:#EF7D00;color:#141414}.c2{border:3px solid #EF7D00;color:#fff;background:rgba(239,125,0,.08)}
.bloco{left:0;width:1080px;top:600px;height:540px;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:28px;z-index:6}`;
const head = `<!doctype html><html><head><meta charset="utf-8"><link href="https://fonts.googleapis.com/css2?family=Archivo:wdth,wght@62..125,400..900&family=Share+Tech+Mono&display=swap" rel="stylesheet"><style>${css}</style></head><body>`;
const topo = (ordem, passo) => {
  const xs = [540 - passo, 540, 540 + passo];
  const gente = ordem.map((p, i) => { const q = GENTE[p], k = FACE / q.fh;
    return `<img class="abs" src="${q.f}" style="left:${xs[i] - q.fx * k}px;top:${Y0 - q.ft * k}px;width:${q.W * k}px;height:${q.H * k}px;filter:contrast(1.04) saturate(.9);-webkit-mask-image:linear-gradient(to bottom,#000 55%,transparent 96%),linear-gradient(to right,transparent 0,#000 14%,#000 86%,transparent 100%);-webkit-mask-composite:source-in;z-index:${i == 1 ? 3 : 2}">`; }).join('');
  const nomes = ordem.map((p, i) => `<div class="abs nome" style="left:${xs[i] - 150}px;top:548px;z-index:7">${GENTE[p].nome}</div>`).join('');
  return `<div class="abs glow" style="left:120px;top:-60px;width:840px;height:840px"></div><div class="abs" style="left:0;top:0;width:1080px;height:640px;overflow:hidden">${gente}</div>
<div class="abs" style="left:0;top:380px;width:1080px;height:420px;z-index:5;background:linear-gradient(to bottom,rgba(20,20,20,0) 0%,rgba(20,20,20,.6) 30%,rgba(20,20,20,.94) 55%,#141414 70%)"></div>
<div class="abs" style="left:0;top:120px;width:110px;height:540px;z-index:5;background:linear-gradient(to right,#141414,rgba(20,20,20,0))"></div>
<div class="abs" style="right:0;top:120px;width:110px;height:540px;z-index:5;background:linear-gradient(to left,#141414,rgba(20,20,20,0))"></div>
<div class="abs logo" style="left:330px;top:22px;z-index:6"></div>${nomes}`;
};
const visor = (v, t = 'CALCULADORA<br>DO INVENTÁRIO · <span class="o">SÓ AO VIVO</span>') => `<div class="visor"><b>${v}</b><i>${t}</i></div>`;
const ctas = (...c) => `<div class="abs" style="left:0;width:1080px;top:1175px;display:flex;justify-content:center;gap:20px;z-index:6">${c.map((x, i) => `<span class="cta ${i ? 'c2' : 'c1'}">${x}</span>`).join('')}</div>`;
const bloco = (...x) => `<div class="abs bloco">${x.join('')}</div>`;
const E = 'elaine', B = 'bruno', M = 'maione';
const A = {
  hoje: [[B, E, M], 320, bloco('<span class="pill">● HOJE · 19H30 · ENCONTRO 2</span>', '<div class="w" style="font-size:70px">QUANTO A SUA FAMÍLIA<br><span class="o">PERDERIA</span> NO INVENTÁRIO?</div>', visor('R$ ???.???,??')) + ctas('🔔 ATIVE O LEMBRETE', '💬 COMENTE: ESTOU INDO')],
  enquete: [[E, M, B], 300, bloco('<span class="pilo">HOJE · 19H30 · AO VIVO</span>', '<div class="w" style="font-size:84px">QUE NÚMERO<br><span class="o">É ESSE</span>?</div>', '<div class="linha">Imposto + custas + honorários + avaliação = ?</div>') + ctas('🗳️ RESPONDA A ENQUETE', '🔔 ATIVE O LEMBRETE')],
  numero: [[M, B, E], 330, bloco('<span class="pill">● HOJE · 19H30 · AO VIVO</span>', '<div class="w" style="font-size:76px">O NÚMERO QUE<br><span class="o">NINGUÉM TE CONTA</span></div>', visor('R$ ?', 'REVELADO HOJE<br><span class="o">SÓ PARA QUEM ESTIVER AO VIVO</span>')) + ctas('💬 COMENTE: QUE NÚMERO É ESSE?', '🔔 ATIVE O LEMBRETE')],
  familia: [[B, M, E], 310, bloco('<span class="pilo">HOJE · 19H30 · ENCONTRO 2</span>', '<div class="w" style="font-size:56px">ESSE NÚMERO IMPORTA<br><span class="o">PARA QUEM VAI FICAR</span></div>', '<div class="linha">Chame quem decide junto com você. ❤️</div>') + ctas('🔥 REAJA SE VAI ASSISTIR', '📲 MANDE PARA A FAMÍLIA')],
  '1hora': [[M, E, B], 320, bloco('<span class="pill">⏳ HOJE · 19H30</span>', '<div class="w" style="font-size:104px">FALTA <span class="o">1 HORA</span></div>', visor('R$ ???.???,??', 'DAQUI A POUCO VOCÊ DESCOBRE<br><span class="o">QUE NÚMERO É ESSE</span>')) + ctas('🔔 ATIVE O LEMBRETE', '💬 COMENTE: AGUARDANDO')],
  sala: [[E, B, M], 340, bloco('<span class="pilo">🪑 COMEÇA ÀS 19H30</span>', '<div class="w" style="font-size:96px">A SALA ESTÁ<br><span class="o">ABERTA</span></div>', '<div class="linha">Entre agora e garanta a calculadora: <b>só ao vivo</b>.</div>') + ctas('▶ ENTRE AGORA', '💬 ESCREVA: CHEGUEI')],
  aovivo: [[B, E, M], 310, bloco('<span class="pill">● AO VIVO AGORA</span>', '<div class="w" style="font-size:118px">ESTAMOS<br><span class="o">AO VIVO</span></div>', visor('calculando...', 'DESCUBRA<br><span class="o">QUE NÚMERO É ESSE</span>')) + ctas('▶ ENTRE AGORA AO VIVO')],
  tempo: [[E, M, B], 330, bloco('<span class="pill">● AO VIVO AGORA</span>', '<div class="w" style="font-size:96px">AINDA <span class="o">DÁ TEMPO</span></div>', visor('R$ ???.???,??', 'A CALCULADORA<br><span class="o">AINDA VAI SER LIBERADA</span>')) + ctas('▶ ENTRE AGORA')],
  amanha: [[M, B, E], 320, bloco('<span class="pilo">AMANHÃ · QUARTA · 11/11 · 19H30</span>', '<div class="w" style="font-size:80px">OBRIGADO<br><span class="o">POR HOJE</span></div>', '<div class="linha">Agora você sabe que número é esse. Amanhã, <b>a ferramenta que protege o seu patrimônio de vez</b>.</div>') + ctas('🔔 ATIVE O LEMBRETE DE AMANHÃ')],
};
fs.mkdirSync(saida, { recursive: true }); fs.copyFileSync(logo, path.join(saida, 'logo.jpg'));
for (const q of Object.values(GENTE)) fs.copyFileSync(path.join(RP, q.f), path.join(saida, q.f));
for (const [k, [ordem, passo, corpo]] of Object.entries(A)) {
  if (SO.length && !SO.includes(k)) continue;
  const id = `pb_cpl2_${k}_gente`, f = path.join(saida, id + '.html'); fs.writeFileSync(f, `${head}${topo(ordem, passo)}${corpo}</body></html>`);
  const o2 = path.join(saida, id + '@2x.png'), out = path.join(saida, id + '.jpg');
  execFileSync(chrome, ['--headless=new', '--disable-gpu', '--hide-scrollbars', '--window-size=1080,1350', '--force-device-scale-factor=2', '--virtual-time-budget=12000', '--screenshot=' + o2, 'file://' + f], { stdio: 'ignore' });
  execFileSync('sips', ['-s', 'format', 'jpeg', '-s', 'formatOptions', '93', '-z', '1350', '1080', o2, '--out', out], { stdio: 'ignore' });
  console.log(out);
}
