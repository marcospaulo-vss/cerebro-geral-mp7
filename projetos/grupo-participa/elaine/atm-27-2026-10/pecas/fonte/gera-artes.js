// Artes da reativação por API do ATM 2 da Dra. Elaine (Reunião com os Guardiões do Legado, ter 27/10/2026, 19h30).
// v5 (22/10): identidade da capa do grupo (referencias/capa_grupo_27-10.png), refeita com acabamento:
// recorte em alta (macOS Vision sobre as fotos originais), render em 2x, a foto se dissolve no preto (máscara),
// sombra suave, círculo e telhado laranja finos, texto branco com brilho. Pouca informação: a ação e a data pequena.
// 12 peças (manhã e noite, 22 a 27/10) em 4 formatos que se alternam, para medir formato e horário.
// As artes do onboarding (insc, grupo) ficaram na v4 (git log deste arquivo) e não são geradas aqui.
// Regras da base: sem holding, blindagem, aula, replay, travessão. Primeira pessoa dela.
// Uso: node gera-artes.js <pasta-de-saida> [id]   (recortes em ../../../referencias/fotos/recortes)
const fs = require('fs'), path = require('path'), { execFileSync } = require('child_process');
const [saida, filtro] = process.argv.slice(2);
const recortes = path.resolve(__dirname, '../../../referencias/fotos/recortes');
const chrome = '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome';
const DATA = 'TERÇA, 27/10 · 19H30 (BRASÍLIA) · ZOOM';
const QP = 'Toque em "Ver detalhes"'; // o botão dos templates de Utilidade (22/10)

// k: escala da foto (as de estúdio são de corpo inteiro; sala e escritório, meio corpo)
const F = {
  s1: { f: 'elaine_estudio_sorriso_1.png', k: 1 }, s2: { f: 'elaine_estudio_sorriso_2.png', k: 1 },
  s3: { f: 'elaine_estudio_sorriso_3.png', k: 1 }, sala: { f: 'elaine_sala_blazer_azul.png', k: .62, ar: 1283 / 1901 },
  esc: { f: 'elaine_escritorio_escuro.png', k: .62, ar: 1239 / 1842 },
};

const pecas = [
  { id: 'sem_atm_27_m1', formato: 'quadrado', foto: F.s3, h1: 'Lembra', em: 'de mim?' },
  { id: 'sem_atm_27_n1', formato: 'retangular', foto: F.s2, h1: 'Terça, 27/10,', em: 'às 19h30.' },
  { id: 'sem_atm_27_m2', formato: 'vertical_foto', foto: F.esc, k: 'O QUE EU NÃO CONTEI', h1: 'O que eu não contei', em: 'no Seminário.' },
  { id: 'sem_atm_27_btw', formato: 'vertical_foto', foto: F.s2, k: 'UM CASO REAL', h1: 'Ele perdeu quase metade', em: 'do que já era dele.', acao: 'Assista e toque em "Ver detalhes"' },
  { id: 'sem_atm_27_n2', formato: 'vertical_texto', foto: F.s1, h1: 'Quem tem pouco', em: 'não pode perder nada.' },
  { id: 'sem_atm_27_m3', formato: 'quadrado', foto: F.sala, h1: 'O relógio', em: 'começou a correr.' },
  { id: 'sem_atm_27_n3', formato: 'retangular', foto: F.esc, h1: 'A briga desperta.', em: 'O imposto marca a hora.' },
  { id: 'sem_atm_27_m4', formato: 'vertical_texto', foto: F.s3, h1: 'Você vai só saber,', em: 'ou vai fazer?' },
  { id: 'sem_atm_27_n4', formato: 'vertical_foto', foto: F.s1, k: 'EU SEMPRE DIGO', h1: 'O patrimônio não destrói', em: 'as famílias.' },
  { id: 'sem_atm_27_m5', formato: 'quadrado', foto: F.s2, h1: 'Amanhã,', em: '19h30.' },
  { id: 'sem_atm_27_n5', formato: 'retangular', foto: F.sala, h1: 'Falta 1 dia.', em: 'Uma noite só.' },
  { id: 'sem_atm_27_m6', formato: 'vertical_foto', foto: F.s3, k: 'REUNIÃO COM OS GUARDIÕES DO LEGADO', h1: 'É hoje,', em: 'às 19h30.' },
  { id: 'sem_atm_27_n6', formato: 'quadrado', foto: F.s1, h1: 'Hoje à noite,', em: '19h30.' },
];

const fontes = `<link href="https://fonts.googleapis.com/css2?family=DM+Sans:wght@500;700&family=Space+Grotesk:wght@600;700&display=swap" rel="stylesheet">`;
const css = (w, h, fundo) => `*{box-sizing:border-box;margin:0;padding:0}
:root{--l:#F57C00}
html,body{width:${w}px;height:${h}px;overflow:hidden;font-family:'DM Sans',sans-serif;color:#fff;background:${fundo}}
.luz{position:absolute;border-radius:50%;background:radial-gradient(circle,rgba(255,255,255,.95) 0%,rgba(255,255,255,0) 68%)}
.anel{position:absolute;border:4px solid var(--l);border-radius:50%;box-shadow:0 0 22px rgba(245,124,0,.28),inset 0 0 22px rgba(245,124,0,.12)}
.apaga{-webkit-mask-image:linear-gradient(180deg,#000 0%,#000 72%,transparent 86%);mask-image:linear-gradient(180deg,#000 0%,#000 72%,transparent 86%)}
.teto{position:absolute;overflow:visible;filter:drop-shadow(0 6px 14px rgba(0,0,0,.18))}
.foto{position:absolute;filter:drop-shadow(0 22px 36px rgba(0,0,0,.38))}
.g{font-family:'Space Grotesk',sans-serif;font-weight:700;letter-spacing:-1.5px;color:#fff;
  text-shadow:0 0 18px rgba(255,255,255,.45),0 2px 4px rgba(0,0,0,.4)}
.g em{font-style:normal;display:block;color:#fff}
.k{font-weight:700;letter-spacing:5px;color:var(--l)}
.acao{display:inline-flex;align-items:center;gap:12px;padding:16px 30px;border-radius:999px;
  background:linear-gradient(180deg,#FF8E1F,#E86F00);color:#fff;font-weight:700;letter-spacing:.2px;
  box-shadow:0 10px 30px rgba(245,124,0,.45),inset 0 1px 0 rgba(255,255,255,.35)}
.data{position:absolute;font-weight:500;letter-spacing:3px;color:rgba(255,255,255,.62)}`;
const teto = (cx, y, t) => { const e = Math.round(t * .21), h = Math.round(t * .78);
  return `<svg class="teto" style="left:${cx - t}px;top:${y}px" width="${2 * t}" height="${h + e}" viewBox="0 0 ${2 * t} ${h + e}">
<defs><linearGradient id="lg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#FF8E1F"/><stop offset="1" stop-color="#D96200"/></linearGradient></defs>
<polyline points="${e * .7},${h + e / 2} ${t},${e / 2} ${2 * t - e * .7},${h + e / 2}" fill="none" stroke="url(#lg)" stroke-width="${e}" stroke-linejoin="miter" stroke-miterlimit="10"/></svg>`; };
// a foto: centrada em cx, com largura w (vezes k), dissolvendo no preto a partir de "corte" (% da altura visível)
// foto de meio corpo (tem "ar"): cresce até passar da borda de baixo (alturaTela), para o corte da cintura não aparecer
const foto = (p, cx, top, w, ate, corte = .58, alturaTela = 0) => { let W = Math.round(w * p.foto.k);
  if (p.foto.ar && alturaTela) W = Math.max(W, Math.round((alturaTela - top + 20) * p.foto.ar)); const fim = Math.round(ate - top);
  return `<img class="foto" src="${p.foto.f}" style="left:${cx - W / 2}px;top:${top}px;width:${W}px;
-webkit-mask-image:linear-gradient(180deg,#000 0,#000 ${Math.round(fim * corte)}px,transparent ${fim}px);mask-image:linear-gradient(180deg,#000 0,#000 ${Math.round(fim * corte)}px,transparent ${fim}px)">`; };
const pill = p => `<span class="acao">${p.acao || QP} <b>↓</b></span>`;

const quadrado = p => `<!doctype html><html><head><meta charset="utf-8">${fontes}<style>${css(1080, 1080,
  'linear-gradient(180deg,#F4F4F4 0%,#E7E7E7 38%,#7A7A7A 55%,#141414 70%,#000 82%)')}
.g{position:absolute;left:50px;right:50px;top:735px;text-align:center;font-size:86px;line-height:.98}
.a{position:absolute;left:0;right:0;top:${p.em ? 935 : 870}px;text-align:center}.acao{font-size:27px}
.data{left:0;right:0;bottom:30px;text-align:center;font-size:16px}</style></head><body>
<div class="luz" style="left:140px;top:60px;width:800px;height:800px"></div>
<div class="anel apaga" style="left:75px;top:40px;width:930px;height:930px"></div>${teto(540, 250, 400)}
${foto(p, 540, 85, 760, 900)}
<div class="g">${p.h1}${p.em ? `<em>${p.em}</em>` : ''}</div><div class="a">${pill(p)}</div><div class="data">${DATA}</div>
</body></html>`;

const retangular = p => `<!doctype html><html><head><meta charset="utf-8">${fontes}<style>${css(1200, 628,
  'linear-gradient(90deg,#000 0%,#070707 40%,#3C3C3C 56%,#D9D9D9 74%,#F4F4F4 100%)')}
.g{position:absolute;left:60px;top:150px;width:620px;font-size:58px;line-height:1.02}
.a{position:absolute;left:60px;top:${p.em ? 345 : 290}px}.acao{font-size:22px;padding:14px 24px}
.data{left:60px;bottom:28px;font-size:14px}</style></head><body>
<div class="luz" style="left:700px;top:20px;width:560px;height:560px"></div>
<div class="anel" style="left:665px;top:28px;width:570px;height:570px"></div>${teto(950, 150, 250)}
${foto(p, 950, 50, 470, 700, .7, 628)}
<div class="g">${p.h1}${p.em ? `<em>${p.em}</em>` : ''}</div><div class="a">${pill(p)}</div><div class="data">${DATA}</div>
</body></html>`;

const verticalFoto = p => `<!doctype html><html><head><meta charset="utf-8">${fontes}<style>${css(1080, 1350,
  'linear-gradient(180deg,#F4F4F4 0%,#E7E7E7 40%,#7A7A7A 56%,#141414 70%,#000 80%)')}
.k{position:absolute;left:0;right:0;top:895px;text-align:center;font-size:20px}
.g{position:absolute;left:50px;right:50px;top:940px;text-align:center;font-size:80px;line-height:1}
.a{position:absolute;left:0;right:0;top:1150px;text-align:center}.acao{font-size:27px}
.data{left:0;right:0;bottom:34px;text-align:center;font-size:16px}</style></head><body>
<div class="luz" style="left:110px;top:70px;width:860px;height:860px"></div>
<div class="anel apaga" style="left:40px;top:50px;width:1000px;height:1000px"></div>${teto(540, 270, 430)}
${foto(p, 540, 95, 860, 1060)}
${p.k ? `<div class="k">${p.k}</div>` : ''}
<div class="g">${p.h1}${p.em ? `<em>${p.em}</em>` : ''}</div><div class="a">${pill(p)}</div><div class="data">${DATA}</div>
</body></html>`;

const verticalTexto = p => `<!doctype html><html><head><meta charset="utf-8">${fontes}<style>${css(1080, 1350,
  'linear-gradient(180deg,#000 0%,#050505 44%,#3C3C3C 60%,#D9D9D9 80%,#F4F4F4 100%)')}
.k{position:absolute;left:70px;top:88px;font-size:20px}
.g{position:absolute;left:70px;right:60px;top:140px;font-size:98px;line-height:1}
.a{position:absolute;left:70px;top:470px}.acao{font-size:27px}
.data{left:70px;top:560px;font-size:16px}</style></head><body>
<div class="luz" style="left:440px;top:700px;width:640px;height:640px"></div>
<div class="anel" style="left:420px;top:660px;width:720px;height:720px"></div>${teto(780, 830, 290)}
${foto(p, 780, 700, 560, 1600, .9, 1350)}
<div class="k">DRA. ELAINE MONTENEGRO</div><div class="g">${p.h1}${p.em ? `<em>${p.em}</em>` : ''}</div>
<div class="a">${pill(p)}</div><div class="data">${DATA}</div>
</body></html>`;

const layouts = { quadrado, retangular, vertical_foto: verticalFoto, vertical_texto: verticalTexto };
const tamanhos = { quadrado: [1080, 1080], retangular: [1200, 628], vertical_foto: [1080, 1350], vertical_texto: [1080, 1350] };

fs.mkdirSync(saida, { recursive: true });
for (const f of fs.readdirSync(recortes)) fs.copyFileSync(path.join(recortes, f), path.join(saida, f));
for (const p of pecas.filter(p => !filtro || p.id === filtro)) {
  const [w, h] = tamanhos[p.formato];
  const f = path.join(saida, p.id + '.html');
  fs.writeFileSync(f, layouts[p.formato](p));
  const out2x = path.join(saida, p.id + '@2x.png'), out = path.join(saida, p.id + '.png');
  execFileSync(chrome, ['--headless=new', '--disable-gpu', '--hide-scrollbars', `--window-size=${w},${h}`,
    '--force-device-scale-factor=2', '--virtual-time-budget=12000', '--screenshot=' + out2x, 'file://' + f], { stdio: 'ignore' });
  execFileSync('sips', ['-z', String(h), String(w), out2x, '--out', out], { stdio: 'ignore' });
  console.log(path.basename(out), p.formato);
}
