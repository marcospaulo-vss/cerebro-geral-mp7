// Artes da mensageria do ATM 2 da Dra. Elaine (Reunião com os Guardiões do Legado, ter 27/10/2026, 19h30).
// v3 (22/10, pedido do Marcos Paulo): clean. Poucos elementos, muito respiro, uma ideia por arte.
// Sempre na primeira pessoa da Dra. Elaine (pedido de 22/10).
// - insc: "Prazer, eu sou a Dra. Elaine". Foto à direita, biografia à esquerda. A base é antiga e precisa lembrar dela.
// - grupo: Érico ("Sua inscrição está 98% concluída", falta 1 passo) + Ladeira (um pedido só, instrução explícita
//   para um público de 50+ que não infere: "toque no botão Entrar no grupo").
// Bio só com o que está validado (README §3). Sem holding, blindagem, aula, replay, travessão.
// Uso: node gera-artes.js <pasta-de-saida> [id]   (fotos em ../../../referencias/fotos)
const fs = require('fs'), path = require('path'), { execFileSync } = require('child_process');
const [saida, filtro] = process.argv.slice(2);
const fotos = path.resolve(__dirname, '../../../referencias/fotos');
const chrome = '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome';

const pecas = [
  { id: 'sem_atm_27_insc', layout: 'bio', foto: 'elaine_estudio_sorriso_1.jpg' },
  { id: 'sem_atm_27_grupo', layout: 'passo' },
  // Reativação (base L2 e L3 por API): a ação na arte, a data pequena embaixo. Uma foto por momento.
  { id: 'sem_atm_27_r1', layout: 'acao', foto: 'elaine_estudio_sorriso_3.jpg', pos: '50% 6%', h1: 'Lembra', em: 'de mim?', acao: 'Toque em "Quero participar"' },
  { id: 'sem_atm_27_r2', layout: 'acao', foto: 'elaine_escritorio_escuro.jpg', pos: '50% 20%', h1: 'O que eu não contei', em: 'no Seminário.', size: 76, acao: 'Toque em "Quero participar"' },
  { id: 'sem_atm_27_r3', layout: 'acao', foto: 'elaine_sala_blazer_azul.jpg', pos: '50% 22%', h1: 'Amanhã,', em: 'às 19h30.', acao: 'Toque em "Quero participar"' },
  { id: 'sem_atm_27_h1', layout: 'acao', foto: 'elaine_estudio_sorriso_1.jpg', pos: '50% 6%', h1: 'É hoje,', em: 'às 19h30.', acao: 'Toque em "Quero participar"' },
  { id: 'sem_atm_27_f1', layout: 'acao', foto: 'elaine_estudio_sorriso_2.jpg', pos: '50% 6%', h1: 'Falta', em: '1 hora.', acao: 'Toque em "Quero participar"' },
  // Inscritos (lista 640)
  { id: 'sem_atm_27_ia', layout: 'acao', foto: 'elaine_sala_blazer_azul.jpg', pos: '50% 22%', h1: 'Amanhã,', em: 'às 19h30.', acao: 'Toque em "Entrar no grupo"' },
  { id: 'sem_atm_27_ih', layout: 'acao', foto: 'elaine_estudio_sorriso_3.jpg', pos: '50% 6%', h1: 'É hoje,', em: 'às 19h30.', acao: 'Toque em "Entrar no grupo"' },
  { id: 'sem_atm_27_i1', layout: 'acao', foto: 'elaine_estudio_sorriso_2.jpg', pos: '50% 6%', h1: 'Falta', em: '1 hora.', acao: 'Toque em "Entrar no grupo"' },
  { id: 'sem_atm_27_i2', layout: 'acao', foto: 'elaine_escritorio_escuro.jpg', pos: '50% 20%', h1: 'Estou', em: 'ao vivo.', acao: 'Toque em "Entrar na sala"' },
];

const fontes = `<link href="https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;700&family=IBM+Plex+Serif:ital,wght@0,600;0,700;1,600&display=swap" rel="stylesheet">`;
const base = `*{box-sizing:border-box;margin:0;padding:0}
:root{--fundo:#262326;--laranja:#F07A1A;--creme:#F6EFE6;--cinza:#ADA59D;--linha:#3D383B}
html,body{width:1080px;height:1350px;overflow:hidden;background:var(--fundo);font-family:'DM Sans',sans-serif;color:var(--creme)}
.top{position:absolute;left:0;top:0;width:100%;height:10px;background:var(--laranja)}`;

// Quem é a Dra. Elaine: foto à direita sobre o cinza do estúdio, biografia à esquerda
const bio = p => `<!doctype html><html lang="pt-BR"><head><meta charset="utf-8">${fontes}<style>${base}
body{background:linear-gradient(90deg,#262326 0%,#262326 42%,#2E2B2E 100%)}
.foto{position:absolute;right:-120px;top:60px;width:760px;height:1290px;background:url('${p.foto}') 50% 0/cover no-repeat}
.fade{position:absolute;right:-120px;top:60px;width:760px;height:1290px;background:linear-gradient(90deg,#262326 0%,rgba(38,35,38,0) 38%),linear-gradient(0deg,#262326 0%,rgba(38,35,38,0) 22%),linear-gradient(180deg,#2E2B2E 0%,rgba(46,43,46,0) 18%)}
.bloco{position:absolute;left:80px;top:150px;width:470px}
.k{font-weight:700;font-size:20px;letter-spacing:4px;color:var(--laranja)}
h1{margin-top:22px;font-family:'IBM Plex Serif',serif;font-weight:700;font-size:74px;line-height:1.02;letter-spacing:-1px}
h1 em{display:block;font-style:italic;color:var(--laranja)}
.fio{width:64px;height:4px;background:var(--laranja);margin:40px 0 36px}
ul{list-style:none}li{font-size:27px;line-height:1.38;color:#E6DED4;padding:0 0 22px 28px;position:relative}
li:before{content:'';position:absolute;left:0;top:14px;width:10px;height:10px;border-radius:50%;background:var(--laranja)}
li b{color:#fff}
.rod{position:absolute;left:80px;bottom:80px;width:470px;padding-top:26px;border-top:2px solid var(--linha);font-size:23px;line-height:1.5;color:var(--cinza)}
.rod b{display:block;color:var(--creme);font-size:25px}
</style></head><body><div class="foto"></div><div class="fade"></div><div class="top"></div>
<div class="bloco"><div class="k">PRAZER, EU SOU A</div><h1>Dra. Elaine<em>Montenegro</em></h1><div class="fio"></div>
<ul><li>Sou advogada há <b>quase 20 anos</b>, especialista em estruturação patrimonial da família</li>
<li>Sou <b>vice-presidente</b> da Comissão de Estruturação de Ativos e Negócios da <b>OAB Barra</b></li>
<li>Apresento o <b>Seminário de Estruturação Patrimonial da Família</b></li></ul></div>
<div class="rod"><b>Reunião com os Guardiões do Legado</b>Terça, 27/10 · 19h30 (Brasília) · Zoom</div>
</body></html>`;

// Falta 1 passo: barra de progresso em 98% e um pedido só
const passo = () => `<!doctype html><html lang="pt-BR"><head><meta charset="utf-8">${fontes}<style>${base}
.c{position:absolute;left:90px;right:90px;top:150px;text-align:center}
.k{font-weight:700;font-size:21px;letter-spacing:4px;color:var(--cinza)}
.barra{margin:34px auto 0;height:30px;border-radius:15px;background:#3A3538;overflow:hidden}
.barra div{width:98%;height:100%;background:var(--laranja);border-radius:15px}
.pct{margin-top:16px;font-size:26px;color:var(--cinza)}.pct b{color:var(--laranja)}
h1{margin-top:90px;font-family:'IBM Plex Serif',serif;font-weight:700;font-size:96px;line-height:1.05;letter-spacing:-1px}
h1 em{display:block;font-style:italic;color:var(--laranja)}
.apoio{margin:40px auto 0;max-width:820px;font-size:33px;line-height:1.45;color:#E6DED4}.apoio b{color:#fff}
.seta{position:absolute;left:0;right:0;bottom:120px;text-align:center}
.seta .t{display:inline-block;padding:26px 54px;border:3px solid var(--laranja);border-radius:60px;font-weight:700;font-size:34px;letter-spacing:1px;color:var(--creme)}
.seta .t b{color:var(--laranja)}
.seta .s{margin-top:22px;font-size:64px;line-height:1;color:var(--laranja)}
.ass{position:absolute;left:0;right:0;bottom:56px;text-align:center;font-size:20px;letter-spacing:3px;color:var(--cinza);font-weight:700}
</style></head><body><div class="top"></div>
<div class="c"><div class="k">REUNIÃO COM OS GUARDIÕES DO LEGADO</div>
<div class="barra"><div></div></div><div class="pct">Sua inscrição está <b>98% concluída</b></div>
<h1>Falta só 1 passo:<em>entre no grupo.</em></h1>
<div class="apoio">O link da reunião de terça, 27/10, às 19h30, é enviado <b>somente no grupo</b>. Quem não entra, não recebe.</div></div>
<div class="seta"><div class="t">Toque no botão <b>"Entrar no grupo"</b></div><div class="s">↓</div></div>
<div class="ass">DRA. ELAINE MONTENEGRO</div>
</body></html>`;

// Ação: foto à direita, frase grande e a ação à esquerda, data pequena embaixo (pedido de 22/10)
const acao = p => `<!doctype html><html lang="pt-BR"><head><meta charset="utf-8">${fontes}<style>${base}
.foto{position:absolute;right:-140px;top:0;width:820px;height:1350px;background:url('${p.foto}') ${p.pos}/cover no-repeat}
.fade{position:absolute;right:-140px;top:0;width:820px;height:1350px;background:linear-gradient(90deg,#262326 0%,rgba(38,35,38,.75) 22%,rgba(38,35,38,0) 55%),linear-gradient(0deg,#262326 0%,rgba(38,35,38,0) 26%)}
.quem{position:absolute;left:80px;top:70px;font-weight:700;font-size:20px;letter-spacing:4px;color:var(--cinza)}
.bloco{position:absolute;left:80px;top:430px;width:600px}
h1{font-family:'IBM Plex Serif',serif;font-weight:700;font-size:${p.size || 112}px;line-height:1.02;letter-spacing:-1px;text-shadow:0 2px 18px rgba(0,0,0,.5)}
h1 em{display:block;font-style:italic;color:var(--laranja)}
.acao{display:inline-block;margin-top:56px;padding:24px 34px;border-radius:16px;background:var(--laranja);color:#221F22;font-weight:700;font-size:${p.acaoSize || 34}px;max-width:620px;line-height:1.3;box-shadow:0 14px 40px rgba(240,122,26,.35)}
.seta{margin:14px 0 0 40px;font-size:56px;line-height:1;color:var(--laranja)}
.data{position:absolute;left:80px;bottom:56px;font-size:21px;letter-spacing:2px;color:var(--cinza)}
</style></head><body><div class="foto"></div><div class="fade"></div><div class="top"></div>
<div class="quem">DRA. ELAINE MONTENEGRO</div>
<div class="bloco"><h1>${p.h1}<em>${p.em}</em></h1><div class="acao">${p.acao}</div><div class="seta">↓</div></div>
<div class="data">TERÇA, 27/10 · 19H30 (BRASÍLIA) · ZOOM</div>
</body></html>`;

fs.mkdirSync(saida, { recursive: true });
for (const f of fs.readdirSync(fotos)) fs.copyFileSync(path.join(fotos, f), path.join(saida, f));
for (const p of pecas.filter(p => !filtro || p.id === filtro)) {
  const f = path.join(saida, p.id + '.html');
  fs.writeFileSync(f, p.layout === 'bio' ? bio(p) : p.layout === 'acao' ? acao(p) : passo(p));
  const out = path.join(saida, p.id + '.png');
  execFileSync(chrome, ['--headless=new', '--disable-gpu', '--hide-scrollbars', '--window-size=1080,1350',
    '--virtual-time-budget=10000', '--screenshot=' + out, 'file://' + f], { stdio: 'ignore' });
  console.log(path.basename(out), fs.statSync(out).size);
}
