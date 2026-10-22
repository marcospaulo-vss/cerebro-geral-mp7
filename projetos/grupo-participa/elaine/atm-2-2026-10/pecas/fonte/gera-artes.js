// Artes do ATM 2 da Dra. Elaine (Reunião com os Guardiões do Legado, ter 27/10/2026, 19h30).
// v4 (22/10): identidade da capa do grupo (referencias/capa_grupo_27-10.png): fundo claro que vira preto embaixo,
// círculo laranja, telhado laranja atrás dela, texto branco com brilho, a Dra. Elaine recortada.
// Pouca informação: a ação na arte e a data pequena embaixo. Na primeira pessoa dela.
// Formatos em teste (um por dia, para ver qual converte mais): quadrado 1:1, retangular 1,91:1,
// vertical com foto grande e vertical com texto grande (4:5).
// Regras da base: sem holding, blindagem, aula, replay, travessão.
// Uso: node gera-artes.js <pasta-de-saida> [id]   (recortes em ../../../referencias/fotos/recortes)
const fs = require('fs'), path = require('path'), { execFileSync } = require('child_process');
const [saida, filtro] = process.argv.slice(2);
const recortes = path.resolve(__dirname, '../../../referencias/fotos/recortes');
const chrome = '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome';
const DATA = 'TERÇA, 27/10 · 19H30 (BRASÍLIA) · ZOOM';

const pecas = [
  // Onboarding (Unnichat)
  { id: 'sem_atm_27_insc', formato: 'bio', foto: 'elaine_estudio_sorriso_1.png' },
  { id: 'sem_atm_27_grupo', formato: 'vertical_foto', foto: 'elaine_estudio_sorriso_3.png', k: 'SUA INSCRIÇÃO ESTÁ 98% CONCLUÍDA',
    h1: 'Falta só 1 passo:', em: 'entre no grupo.', acao: 'Toque em "Entrar no grupo"', barra: true },
  // Reativação por API (Infobip). Um formato por dia.
  { id: 'sem_atm_27_c1', formato: 'quadrado', foto: 'elaine_estudio_sorriso_3.png', h1: 'Lembra de mim?', acao: 'Toque em "Quero participar"' },
  { id: 'sem_atm_27_c2', formato: 'retangular', foto: 'elaine_escritorio_escuro.png', h1: 'O que eu não contei', em: 'no Seminário.', acao: 'Toque em "Quero participar"' },
  { id: 'sem_atm_27_btw', formato: 'retangular', foto: 'elaine_estudio_sorriso_2.png', h1: 'Um caso real', em: 'que você precisa ver.', acao: 'Assista e toque em "Quero participar"' },
  { id: 'sem_atm_27_c3', formato: 'vertical_foto', foto: 'elaine_sala_blazer_azul.png', k: 'A REFORMA JÁ COMEÇOU',
    h1: 'O relógio', em: 'começou a correr.', acao: 'Toque em "Quero participar"' },
  { id: 'sem_atm_27_c4', formato: 'vertical_texto', foto: 'elaine_estudio_sorriso_1.png',
    h1: 'Você vai só saber,', em: 'ou vai fazer?', acao: 'Toque em "Quero participar"' },
  { id: 'sem_atm_27_c5', formato: 'quadrado', foto: 'elaine_estudio_sorriso_2.png', h1: 'Amanhã, 19h30.', acao: 'Toque em "Quero participar"' },
  { id: 'sem_atm_27_c6', formato: 'quadrado', foto: 'elaine_estudio_sorriso_1.png', h1: 'É hoje, 19h30.', acao: 'Toque em "Quero participar"' },
];

const fontes = `<link href="https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;700&family=Space+Grotesk:wght@500;600;700&display=swap" rel="stylesheet">`;
const base = (w, h, fundo) => `*{box-sizing:border-box;margin:0;padding:0}
:root{--laranja:#F57C00}
html,body{width:${w}px;height:${h}px;overflow:hidden;font-family:'DM Sans',sans-serif;color:#fff;background:${fundo}}
.anel{position:absolute;border:5px solid var(--laranja);border-radius:50%}
.teto{position:absolute;overflow:visible}
.foto{position:absolute;background-repeat:no-repeat;background-position:center top}
.sombra{position:absolute;left:0;right:0;bottom:0;background:linear-gradient(180deg,rgba(0,0,0,0) 0%,rgba(0,0,0,.82) 45%,#000 100%)}
.glow{font-family:'Space Grotesk',sans-serif;font-weight:600;letter-spacing:-1px;color:#fff;text-shadow:0 0 14px rgba(255,255,255,.75),0 0 34px rgba(255,255,255,.35)}
.glow em{font-style:normal;color:#fff}
.acao{display:inline-block;padding:18px 30px;border-radius:999px;background:var(--laranja);color:#fff;font-weight:700;box-shadow:0 10px 34px rgba(245,124,0,.45)}
.data{position:absolute;left:0;right:0;text-align:center;font-weight:500;letter-spacing:3px;color:rgba(255,255,255,.7)}`;
const fundoV = 'linear-gradient(180deg,#F1F1F1 0%,#E2E2E2 42%,#5A5A5A 62%,#0B0B0B 76%,#000 100%)';
const fundoQ = 'linear-gradient(180deg,#F1F1F1 0%,#E2E2E2 45%,#5A5A5A 66%,#0B0B0B 80%,#000 100%)';
const teto = (x, y, t) => { const w = t, h = t * .78, e = t * .2;
  return `<svg class="teto" style="left:${x - w}px;top:${y}px" width="${2 * w}" height="${h + e}" viewBox="0 0 ${2 * w} ${h + e}">
<defs><linearGradient id="lg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#FF8A1A"/><stop offset="1" stop-color="#D96500"/></linearGradient></defs>
<polyline points="${e},${h + e / 2} ${w},${e / 2} ${2 * w - e},${h + e / 2}" fill="none" stroke="url(#lg)" stroke-width="${e}" stroke-linejoin="miter"/></svg>`; };
const foto = (p, x, y, w, h, tam) => `<div class="foto" style="left:${x}px;top:${y}px;width:${w}px;height:${h}px;background-image:url('${p.foto}');background-size:${tam}px auto"></div>`;
const titulo = p => p.em ? `${p.h1}<br><em>${p.em}</em>` : p.h1;

// Quadrado 1:1 (o formato da capa do grupo)
const quadrado = p => `<!doctype html><html lang="pt-BR"><head><meta charset="utf-8">${fontes}<style>${base(1080, 1080, fundoQ)}
.g{position:absolute;left:40px;right:40px;top:745px;text-align:center;font-size:92px;line-height:1}
.a{position:absolute;left:0;right:0;top:880px;text-align:center}.acao{font-size:30px}
.data{bottom:34px;font-size:18px}</style></head><body>
<div class="anel" style="left:60px;top:40px;width:960px;height:960px"></div>${teto(540, 300, 410)}
${foto(p, 0, 90, 1080, 990, 760)}<div class="sombra" style="top:600px"></div>
<div class="g glow">${titulo(p)}</div><div class="a"><span class="acao">${p.acao} ↓</span></div><div class="data">${DATA}</div>
</body></html>`;

// Retangular 1,91:1 (texto à esquerda no escuro, ela à direita no anel)
const retangular = p => `<!doctype html><html lang="pt-BR"><head><meta charset="utf-8">${fontes}<style>${base(1200, 628, 'linear-gradient(90deg,#000 0%,#0B0B0B 38%,#5A5A5A 58%,#E2E2E2 78%,#F1F1F1 100%)')}
.g{position:absolute;left:56px;top:150px;width:600px;font-size:62px;line-height:1.05}
.a{position:absolute;left:56px;top:${p.em ? 360 : 300}px}.acao{font-size:24px;padding:16px 26px}
.data{left:56px;right:auto;bottom:30px;font-size:15px;text-align:left}</style></head><body>
<div class="anel" style="left:690px;top:24px;width:580px;height:580px"></div>${teto(960, 170, 270)}
${foto(p, 660, 50, 600, 578, 430)}
<div class="g glow">${titulo(p)}</div><div class="a"><span class="acao">${p.acao} ↓</span></div><div class="data">${DATA}</div>
</body></html>`;

// Vertical 4:5 com foto grande (ela ocupa o quadro; texto no preto de baixo)
const verticalFoto = p => `<!doctype html><html lang="pt-BR"><head><meta charset="utf-8">${fontes}<style>${base(1080, 1350, fundoV)}
.k{position:absolute;left:0;right:0;top:${p.barra ? 905 : 920}px;text-align:center;font-weight:700;font-size:22px;letter-spacing:4px;color:var(--laranja)}
.barra{position:absolute;left:220px;right:220px;top:950px;height:16px;border-radius:8px;background:#333}.barra i{display:block;width:98%;height:100%;border-radius:8px;background:var(--laranja)}
.g{position:absolute;left:40px;right:40px;top:${p.barra ? 995 : 965}px;text-align:center;font-size:76px;line-height:1.04}
.a{position:absolute;left:0;right:0;top:${p.barra ? 1185 : 1165}px;text-align:center}.acao{font-size:30px}
.data{bottom:34px;font-size:18px}</style></head><body>
<div class="anel" style="left:40px;top:60px;width:1000px;height:1000px"></div>${teto(540, 320, 440)}
${foto(p, 0, 90, 1080, 1260, 820)}<div class="sombra" style="top:760px"></div>
${p.k ? `<div class="k">${p.k}</div>` : ''}${p.barra ? '<div class="barra"><i></i></div>' : ''}
<div class="g glow">${titulo(p)}</div><div class="a"><span class="acao">${p.acao} ↓</span></div><div class="data">${DATA}</div>
</body></html>`;

// Vertical 4:5 com texto grande (a frase manda; ela menor, embaixo à direita)
const verticalTexto = p => `<!doctype html><html lang="pt-BR"><head><meta charset="utf-8">${fontes}<style>${base(1080, 1350, 'linear-gradient(180deg,#000 0%,#0B0B0B 48%,#5A5A5A 70%,#E2E2E2 90%,#F1F1F1 100%)')}
.q{position:absolute;left:70px;top:90px;font-weight:700;font-size:22px;letter-spacing:4px;color:var(--laranja)}
.g{position:absolute;left:70px;right:70px;top:150px;font-size:104px;line-height:1.02}
.a{position:absolute;left:70px;top:560px}.acao{font-size:30px}
.data{left:70px;right:auto;text-align:left;top:660px;font-size:18px}</style></head><body>
<div class="anel" style="left:380px;top:640px;width:760px;height:760px"></div>${teto(760, 840, 300)}
${foto(p, 400, 700, 720, 650, 520)}
<div class="q">DRA. ELAINE MONTENEGRO</div><div class="g glow">${titulo(p)}</div>
<div class="a"><span class="acao">${p.acao} ↓</span></div><div class="data">${DATA}</div>
</body></html>`;

// "Prazer, eu sou a Dra. Elaine" (cabeçalho do template de inscrição)
const bio = p => `<!doctype html><html lang="pt-BR"><head><meta charset="utf-8">${fontes}<style>${base(1080, 1350, fundoV)}
.k{position:absolute;left:0;right:0;top:880px;text-align:center;font-weight:700;font-size:22px;letter-spacing:4px;color:var(--laranja)}
.g{position:absolute;left:40px;right:40px;top:925px;text-align:center;font-size:74px;line-height:1.04}
ul{position:absolute;left:110px;right:110px;top:1035px;list-style:none;text-align:center}
li{font-size:25px;line-height:1.4;color:rgba(255,255,255,.88);margin-bottom:10px}li b{color:#fff}
.data{bottom:34px;font-size:18px}</style></head><body>
<div class="anel" style="left:90px;top:50px;width:900px;height:900px"></div>${teto(540, 280, 400)}
${foto(p, 0, 80, 1080, 870, 700)}<div class="sombra" style="top:700px"></div>
<div class="k">PRAZER, EU SOU A</div><div class="g glow">Dra. Elaine Montenegro</div>
<ul><li>Sou advogada há <b>quase 20 anos</b>, especialista em estruturação patrimonial da família</li>
<li>Sou <b>vice-presidente</b> da Comissão de Estruturação de Ativos e Negócios da <b>OAB Barra</b></li>
<li>Apresento o <b>Seminário de Estruturação Patrimonial da Família</b></li></ul>
<div class="data">${DATA}</div></body></html>`;

const layouts = { quadrado, retangular, vertical_foto: verticalFoto, vertical_texto: verticalTexto, bio };
const tamanhos = { quadrado: [1080, 1080], retangular: [1200, 628], vertical_foto: [1080, 1350], vertical_texto: [1080, 1350], bio: [1080, 1350] };

fs.mkdirSync(saida, { recursive: true });
for (const f of fs.readdirSync(recortes)) fs.copyFileSync(path.join(recortes, f), path.join(saida, f));
for (const p of pecas.filter(p => !filtro || p.id === filtro)) {
  const [w, h] = tamanhos[p.formato];
  const f = path.join(saida, p.id + '.html');
  fs.writeFileSync(f, layouts[p.formato](p));
  const out = path.join(saida, p.id + '.png');
  execFileSync(chrome, ['--headless=new', '--disable-gpu', '--hide-scrollbars', `--window-size=${w},${h}`,
    '--virtual-time-budget=10000', '--screenshot=' + out, 'file://' + f], { stdio: 'ignore' });
  console.log(path.basename(out), p.formato, fs.statSync(out).size);
}
