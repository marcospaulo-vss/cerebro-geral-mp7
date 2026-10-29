// Artes v9 da live de qui 29/10/2026, 19h30 (pedido do Marcos Paulo, 29/10 11h50). Mesmo layout da v8.
// Base: as artes aprovadas pela Ana em 27/10, com a data 29/10 por cima da data gravada na foto de perfil.
// Novas: as peças do número que saiu ontem (11,3% contra 9,21%), com recortes de outras fotos da Dra. Elaine (`foto`).
// Regras da base: sem holding, blindagem, aula, replay, travessão. Primeira pessoa dela.
// Uso: node gera-artes-v9.js <pasta-de-saida> [id]
const fs = require('fs'), path = require('path'), { execFileSync } = require('child_process');
const [saida, filtro] = process.argv.slice(2);
const perfil = path.resolve(__dirname, '../../../referencias/perfil_27-10.png');
const chrome = '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome';

const API = 'Toque em <b>Ver detalhes</b> aqui embaixo ↓', GRUPO = 'O link está na mensagem ↓';
const INSC = 'SE INSCREVA PARA PARTICIPAR';
const FOTOS = path.resolve(__dirname, '../../../referencias/fotos/recortes');
const pecas = [
  // API · falta 1 hora e ao vivo (o primeiro envio do dia é o vídeo, sem arte)
  { id: 'sem_atm_27_f1_29', data: '29/10', k: 'FALTA 1 HORA', h1: '11,3%, e não 9,21%.', em: 'Às 19h30 eu mostro o que muda.', hora: 'PELO ZOOM · AO VIVO', cta: INSC, toque: API },
  { id: 'sem_atm_27_f1i_29', data: '29/10', k: 'FALTA 1 HORA', h1: 'Separe papel e caneta.', em: 'Às 19h30 eu abro a sala.', hora: 'PELO ZOOM · AO VIVO', cta: 'O LINK CHEGA NO GRUPO', toque: API },
  { id: 'sem_atm_27_l1_29', data: '29/10', k: 'JÁ COMEÇOU', h1: 'Comecei.', em: 'Ainda dá tempo de entrar.', hora: '🔴 AO VIVO AGORA', cta: INSC, toque: API },
  { id: 'sem_atm_27_l1i_29', data: '29/10', k: 'JÁ COMEÇOU', h1: 'Comecei.', em: 'Entre agora, estou te esperando.', hora: '🔴 AO VIVO AGORA', cta: 'PEGAR O LINK NO GRUPO', toque: API },
  // Grupo · peças novas do número de ontem, com outras fotos
  { id: 'sem_atm_27_gi20_29', foto: 'elaine_estudio_sorriso_2.png', k: 'O NÚMERO QUE SAIU ONTEM', h1: '11,3%, e não 9,21%.', em: 'Hoje eu mostro o que muda.', hora: 'HOJE · 19H30 · PELO ZOOM', cta: 'FIQUE DE OLHO NO GRUPO', toque: 'O link da sala chega aqui, pouco antes de começar' },
  { id: 'sem_atm_27_ga15_29', foto: 'elaine_sala_blazer_azul.png', k: 'O QUE MUDA EM JANEIRO', h1: 'O imposto novo veio maior.', em: 'E pesa no seu patrimônio.', hora: 'HOJE · 19H30 · PELO ZOOM', cta: INSC, toque: GRUPO },
  // GA16 v2 (29/10 17h20): falta 1 hora dos grupos antigos sem o Rafael, com o tema do vídeo (pedido do Marcos Paulo)
  { id: 'sem_atm_27_ga16v2_29', data: '29/10', k: 'FALTA 1 HORA', h1: '11,3%, e não 9,21%.', em: 'Às 19h30 eu mostro o que muda.', hora: 'PELO ZOOM · AO VIVO', cta: INSC, toque: GRUPO },
  // Foto do grupo dos inscritos
  { id: 'sem_atm_27_capa_hoje_29', data: '29/10', k: '', titulo: 'É HOJE', hora: '19H30 · PELO ZOOM', cta: 'GUARDIÕES DO LEGADO', toque: '' },
];
// Grupo · artes aprovadas em 27/10, só com a data trocada para 29/10 (falta 1 hora, 30 minutos, sala aberta, ao vivo).
const v8 = {
  ga8v2: { k: 'FALTA 1 HORA', h1: '"Depois eu vejo"', em: 'custou quase metade da herança.', hora: 'COMEÇA ÀS 19H30', cta: INSC, toque: GRUPO },
  f1iv3: { k: 'FALTA 1 HORA', h1: 'Separe papel e caneta.', em: 'Às 19h30 eu abro a sala.', hora: 'PELO ZOOM · AO VIVO', cta: 'O LINK CHEGA AQUI NO GRUPO', toque: 'Fique por perto' },
  gi6v3: { k: 'FALTAM 30 MINUTOS', h1: 'Faltam 30 minutos.', em: 'O link chega aqui às 19h20.', hora: 'COMEÇA ÀS 19H30', cta: 'O LINK CHEGA AQUI NO GRUPO', toque: 'Fique por perto' },
  gi2v2: { k: 'A SALA ESTÁ ABERTA', h1: 'Entre agora e pegue', em: 'o seu lugar na primeira fila.', hora: 'COMEÇA ÀS 19H30', cta: 'ENTRAR NA SALA', toque: GRUPO },
  ga9v3: { k: 'JÁ COMEÇOU', h1: 'Comecei.', em: 'Ainda dá tempo de entrar.', hora: '🔴 AO VIVO AGORA', cta: INSC, toque: GRUPO },
  gi3v3: { k: 'JÁ COMEÇOU', h1: 'Comecei.', em: 'Estou te esperando na sala.', hora: '🔴 AO VIVO AGORA', cta: 'ENTRAR NA SALA AGORA', toque: GRUPO },
  l2v3: { k: 'JÁ COMEÇOU · AINDA DÁ TEMPO', h1: 'Ainda dá tempo de entrar.', em: 'Agora vem a parte que muda tudo.', hora: '🔴 AO VIVO AGORA', cta: 'ENTRAR NA SALA AGORA', toque: GRUPO },
};
for (const [b, p] of Object.entries(v8)) pecas.push({ ...p, id: 'sem_atm_27_' + b + '_29', data: '29/10' });

const fontes = `<link href="https://fonts.googleapis.com/css2?family=DM+Sans:wght@500;700;800&family=Space+Grotesk:wght@600;700&display=swap" rel="stylesheet">`;
const html = p => `<!doctype html><html><head><meta charset="utf-8">${fontes}<style>
*{box-sizing:border-box;margin:0;padding:0}:root{--l:#F57C00}
html,body{width:1080px;height:1350px;overflow:hidden;font-family:'DM Sans',sans-serif;
  background:linear-gradient(180deg,#F4F4F4 0%,#EDEDED 20%,#E6E6E6 30%,#000 82%,#000 100%)}
.foto{position:absolute;left:0;top:215px;width:1080px;height:1080px;
  -webkit-mask-image:linear-gradient(180deg,transparent 0,#000 90px);mask-image:linear-gradient(180deg,transparent 0,#000 90px)}
.k{position:absolute;left:0;right:0;top:46px;text-align:center;font-weight:800;letter-spacing:5px;font-size:24px;color:var(--l)}
.h1{position:absolute;left:40px;right:40px;top:88px;text-align:center;font-family:'Space Grotesk',sans-serif;font-weight:700;
  font-size:62px;line-height:1.05;letter-spacing:-1.5px;color:#111}
.h1 em{font-style:normal;color:var(--l)}
.hora{position:absolute;left:0;right:0;top:1138px;text-align:center;font-family:'Space Grotesk',sans-serif;font-weight:700;
  font-size:44px;letter-spacing:1px;color:#fff;text-shadow:0 0 18px rgba(255,255,255,.55),0 2px 4px rgba(0,0,0,.5)}
.cta{position:absolute;left:60px;right:60px;top:1203px;text-align:center;border-radius:999px;padding:24px 20px;
  background:linear-gradient(180deg,#FF8E1F,#E86F00);color:#fff;font-weight:800;font-size:44px;letter-spacing:.5px;
  box-shadow:0 12px 36px rgba(245,124,0,.55),inset 0 1px 0 rgba(255,255,255,.4)}
.titulo{position:absolute;left:0;right:0;top:62px;text-align:center;font-family:'Space Grotesk',sans-serif;font-weight:700;font-size:120px;letter-spacing:4px;line-height:1;color:var(--l)}
.tapa{position:absolute;left:110px;top:900px;width:860px;height:300px;border-radius:150px;background:#030303;filter:blur(18px)}
.data{position:absolute;left:0;right:0;top:925px;text-align:center;font-family:'Space Grotesk',sans-serif;font-weight:500;font-size:200px;line-height:1;letter-spacing:2px;color:#fff;text-shadow:0 0 28px rgba(255,255,255,.75),0 0 8px rgba(255,255,255,.6)}
.toque{position:absolute;left:0;right:0;top:1312px;text-align:center;font-size:22px;color:rgba(255,255,255,.75)}
</style></head><body>
${p.foto ? `<img class="foto" style="object-fit:contain;object-position:center bottom" src="${p.foto}">` : '<img class="foto" src="perfil_27-10.png">'}
${p.data && !p.foto ? `<div class="tapa"></div><div class="data">${p.data}</div>` : ''}
<div class="k"${p.kcor ? ` style="color:${p.kcor}"` : ''}>${p.k}</div>
${p.titulo ? `<div class="titulo">${p.titulo}</div>` : `<div class="h1">${p.h1 ? p.h1 + '<br>' : ''}<em>${p.em}</em></div>`}
<div class="hora">${p.hora}</div>
<div class="cta">${p.cta}</div>
<div class="toque">${p.toque}</div>
</body></html>`;

fs.mkdirSync(saida, { recursive: true });
fs.copyFileSync(perfil, path.join(saida, 'perfil_27-10.png'));
for (const p of pecas) if (p.foto) fs.copyFileSync(path.join(FOTOS, p.foto), path.join(saida, p.foto));
for (const p of pecas.filter(p => !filtro || p.id === filtro)) {
  const f = path.join(saida, p.id + '.html');
  fs.writeFileSync(f, html(p));
  const out2x = path.join(saida, p.id + '@2x.png'), out = path.join(saida, p.id + '.jpg');
  execFileSync(chrome, ['--headless=new', '--disable-gpu', '--hide-scrollbars', '--window-size=1080,1350',
    '--force-device-scale-factor=2', '--virtual-time-budget=12000', '--screenshot=' + out2x, 'file://' + f], { stdio: 'ignore' });
  execFileSync('sips', ['-s', 'format', 'jpeg', '-s', 'formatOptions', '88', '-z', '1350', '1080', out2x, '--out', out], { stdio: 'ignore' });
  console.log(path.basename(out));
}
