// Artes v8 do dia da live (ter 27/10/2026), copy v2: dor + motivo para entrar (pedido do Marcos Paulo em 27/10).
// Mesmo layout da v7 (foto de perfil branca, 27/10 com brilho). Cada peça traz a dor no topo, a hora e o pedido embaixo.
// Não inscritos: CTA de inscrição. Inscritos: CTA de entrar na sala. Grupo: sem "Ver detalhes", o link está na mensagem.
// Regras da base: sem holding, blindagem, aula, replay, travessão. Primeira pessoa dela.
// Uso: node gera-artes-v8.js <pasta-de-saida> [id]
const fs = require('fs'), path = require('path'), { execFileSync } = require('child_process');
const [saida, filtro] = process.argv.slice(2);
const perfil = path.resolve(__dirname, '../../../referencias/perfil_27-10.png');
const chrome = '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome';

const API = 'Toque em <b>Ver detalhes</b> aqui embaixo ↓', GRUPO = 'O link está na mensagem ↓';
const INSC = 'SE INSCREVA PARA PARTICIPAR', SALA = 'ENTRAR NA SALA';
const pecas = [
  // API · não inscritos
  { id: 'sem_atm_27_h1v2', k: 'É HOJE · 19H30', h1: 'Se você faltasse amanhã,', em: 'seus filhos saberiam o que fazer?', hora: 'HOJE · 19H30 · AO VIVO', cta: INSC, toque: API },
  { id: 'sem_atm_27_h2v2', k: 'HOJE · 19H30', h1: 'De 20% a 40% do patrimônio.', em: 'É o que o inventário pode levar.', hora: 'HOJE · 19H30 · AO VIVO', cta: INSC, toque: API },
  { id: 'sem_atm_27_f1v2', k: 'FALTA 1 HORA', h1: 'O Rafael perdeu quase metade.', em: 'Às 19h30 eu mostro como evitar.', hora: 'COMEÇA ÀS 19H30', cta: INSC, toque: API },
  // API · inscritos
  { id: 'sem_atm_27_h1iv2', k: 'É HOJE · SUA VAGA ESTÁ GARANTIDA', h1: 'Hoje você descobre quanto', em: 'custaria o seu inventário.', hora: 'HOJE · 19H30 · AO VIVO', cta: SALA, toque: API },
  { id: 'sem_atm_27_f1iv2', k: 'FALTA 1 HORA', h1: 'Separe papel e caneta.', em: 'Às 19h30 eu abro a sala.', hora: 'COMEÇA ÀS 19H30', cta: SALA, toque: API },
  { id: 'sem_atm_27_l1v2', k: 'AO VIVO AGORA', h1: 'Testamento não evita inventário.', em: 'Estou mostrando agora.', hora: '🔴 AO VIVO AGORA', cta: 'ENTRAR NA SALA AGORA', toque: API },
  { id: 'sem_atm_27_l2v2', k: 'AINDA DÁ TEMPO', h1: 'Ainda dá tempo de entrar.', em: 'O melhor ainda vem.', hora: '🔴 AO VIVO AGORA', cta: 'ENTRAR NA SALA AGORA', toque: API },
  // Grupo · grupos antigos (não inscritos)
  { id: 'sem_atm_27_ga6v2', k: 'É HOJE · 19H30', h1: 'Seus filhos saberiam', em: 'onde está cada documento?', hora: 'HOJE · 19H30 · PELO ZOOM', cta: INSC, toque: GRUPO },
  { id: 'sem_atm_27_ga7v2', k: 'HOJE · 19H30', h1: 'Testamento, doação, seguro.', em: 'Nenhum evita o inventário.', hora: 'HOJE · 19H30 · PELO ZOOM', cta: INSC, toque: GRUPO },
  { id: 'sem_atm_27_ga8v2', k: 'FALTA 1 HORA', h1: '"Depois eu vejo"', em: 'custou quase metade da herança.', hora: 'COMEÇA ÀS 19H30', cta: INSC, toque: GRUPO },
  { id: 'sem_atm_27_ga9v2', k: 'AO VIVO AGORA', h1: 'Comecei.', em: 'Ainda dá tempo de entrar.', hora: '🔴 AO VIVO AGORA', cta: INSC, toque: GRUPO },
  // Grupo · inscritos
  { id: 'sem_atm_27_gi1v2', k: 'GRUPO DOS INSCRITOS · É HOJE', h1: 'Hoje, 19h30.', em: 'O link da sala chega aqui.', hora: 'HOJE · 19H30 · PELO ZOOM', cta: 'FIQUE DE OLHO NO GRUPO', toque: 'Ative as notificações deste grupo' },
  { id: 'sem_atm_27_gi2v2', k: 'A SALA ESTÁ ABERTA', h1: 'Entre agora e pegue', em: 'o seu lugar na primeira fila.', hora: 'COMEÇA ÀS 19H30', cta: SALA, toque: GRUPO },
  { id: 'sem_atm_27_gi3v2', k: 'AO VIVO AGORA', h1: 'Comecei.', em: 'Estou te esperando na sala.', hora: '🔴 AO VIVO AGORA', cta: 'ENTRAR NA SALA AGORA', toque: GRUPO },
  { id: 'sem_atm_27_gi4v2', k: 'HOJE · 19H30 · O QUE VOCÊ LEVA', h1: 'A conta que quase ninguém faz.', em: 'Hoje eu faço com você.', hora: 'HOJE · 19H30 · PELO ZOOM', cta: 'FIQUE DE OLHO NO GRUPO', toque: 'O link da sala chega aqui às 19h20' },
  { id: 'sem_atm_27_gi5v2', k: 'HOJE · 19H30', h1: '"Isso é coisa de rico."', em: 'É exatamente o contrário.', hora: 'HOJE · 19H30 · PELO ZOOM', cta: 'FIQUE DE OLHO NO GRUPO', toque: 'O link da sala chega aqui às 19h20' },
  { id: 'sem_atm_27_gi6v2', k: 'FALTAM 30 MINUTOS', h1: 'O caso do Rafael,', em: 'do começo ao fim.', hora: 'COMEÇA ÀS 19H30', cta: 'O LINK CHEGA ÀS 19H20', toque: 'Fique por perto' },
  // v3 · ajustes da Ana Vieira (27/10, 12h): a hora aparece uma vez só na arte, sem "grupo dos inscritos",
  // frase sempre completa ("quase metade do patrimônio"), Rafael "do começo ao fim", ao vivo diz que já começou.
  { id: 'sem_atm_27_h2v3', k: 'O CUSTO QUE NINGUÉM CALCULA', h1: 'De 20% a 40% do patrimônio.', em: 'É o que o inventário pode levar.', hora: 'HOJE · 19H30 · AO VIVO', cta: INSC, toque: API },
  { id: 'sem_atm_27_f1v3', k: 'FALTA 1 HORA', h1: 'Quase metade do patrimônio.', em: 'O Rafael perdeu no inventário.', hora: 'ÀS 19H30 EU MOSTRO COMO EVITAR', cta: INSC, toque: API },
  { id: 'sem_atm_27_f1iapiv3', k: 'FALTA 1 HORA', h1: 'Conheça o caso do Rafael', em: 'do começo ao fim.', hora: 'COMEÇA ÀS 19H30', cta: 'O LINK CHEGA NO GRUPO', toque: API },
  { id: 'sem_atm_27_l1iapiv3', k: 'JÁ COMEÇOU', h1: 'Comecei.', em: 'Entre agora, estou te esperando.', hora: '🔴 AO VIVO AGORA', cta: 'PEGAR O LINK NO GRUPO', toque: API },
  { id: 'sem_atm_27_l2iapiv3', k: 'JÁ COMEÇOU · AINDA DÁ TEMPO', h1: 'Ainda dá tempo de entrar.', em: 'Agora vem a parte que muda tudo.', hora: '🔴 AO VIVO AGORA', cta: 'PEGAR O LINK NO GRUPO', toque: API },
  { id: 'sem_atm_27_ga6v3', k: 'É HOJE', h1: 'Seus filhos saberiam', em: 'onde está cada documento?', hora: 'HOJE · 19H30 · PELO ZOOM', cta: INSC, toque: GRUPO },
  { id: 'sem_atm_27_ga7v3', k: 'OS TRÊS ENGANOS MAIS CAROS', h1: 'Testamento, doação, seguro.', em: 'Nenhum evita o inventário.', hora: 'HOJE · 19H30 · PELO ZOOM', cta: INSC, toque: GRUPO },
  { id: 'sem_atm_27_ga9v3', k: 'JÁ COMEÇOU', h1: 'Comecei.', em: 'Ainda dá tempo de entrar.', hora: '🔴 AO VIVO AGORA', cta: INSC, toque: GRUPO },
  { id: 'sem_atm_27_gi1v3', k: 'É HOJE', h1: 'Hoje, 19h30.', em: 'O link da sala chega aqui.', hora: 'PELO ZOOM · AO VIVO', cta: 'FIQUE DE OLHO NO GRUPO', toque: 'Ative as notificações deste grupo' },
  { id: 'sem_atm_27_gi4v3', k: 'O QUE VOCÊ LEVA HOJE', h1: 'A conta que quase ninguém faz.', em: 'Hoje eu faço com você.', hora: 'HOJE · 19H30 · PELO ZOOM', cta: 'FIQUE DE OLHO NO GRUPO', toque: 'O link da sala chega aqui, pouco antes de começar' },
  { id: 'sem_atm_27_gi5v3', k: 'UM MITO QUE CUSTA CARO', h1: '"Isso é coisa de rico."', em: 'É exatamente o contrário.', hora: 'HOJE · 19H30 · PELO ZOOM', cta: 'FIQUE DE OLHO NO GRUPO', toque: 'O link da sala chega aqui, pouco antes de começar' },
  { id: 'sem_atm_27_f1iv3', k: 'FALTA 1 HORA', h1: 'Separe papel e caneta.', em: 'Às 19h30 eu abro a sala.', hora: 'PELO ZOOM · AO VIVO', cta: 'O LINK CHEGA AQUI NO GRUPO', toque: 'Fique por perto' },
  { id: 'sem_atm_27_gi6v3', k: 'FALTAM 30 MINUTOS', h1: 'Conheça o caso do Rafael', em: 'do começo ao fim.', hora: 'COMEÇA ÀS 19H30', cta: 'O LINK CHEGA AQUI NO GRUPO', toque: 'Fique por perto' },
  { id: 'sem_atm_27_gi3v3', k: 'JÁ COMEÇOU', h1: 'Comecei.', em: 'Estou te esperando na sala.', hora: '🔴 AO VIVO AGORA', cta: 'ENTRAR NA SALA AGORA', toque: GRUPO },
  { id: 'sem_atm_27_l2v3', k: 'JÁ COMEÇOU · AINDA DÁ TEMPO', h1: 'Ainda dá tempo de entrar.', em: 'Agora vem a parte que muda tudo.', hora: '🔴 AO VIVO AGORA', cta: 'ENTRAR NA SALA AGORA', toque: GRUPO },

  // Remarcação (27/10, à tarde): a live passa para qua 28/10, 19h30. Data e hora uma vez só.
  // A foto de perfil traz "27/10" gravado: `data` cobre com uma faixa escura e escreve a data nova no mesmo lugar.
  // v2 (pedido do Marcos Paulo, 27/10 16h): só "Nova data" no topo, sem "Mudei a data" nem "Mais um dia…"; o grupo é fechado, então a peça das 17h chama para a enquete.
  { id: 'sem_atm_27_rm1v2', data: '28/10', k: '', titulo: 'NOVA DATA', hora: 'AMANHÃ · QUARTA · 19H30', cta: INSC, toque: API },
  { id: 'sem_atm_27_rm1iv2', data: '28/10', k: '', titulo: 'NOVA DATA', hora: 'AMANHÃ · QUARTA · 19H30', cta: 'O LINK CHEGA NO GRUPO', toque: API },
  { id: 'sem_atm_27_garm1v2', data: '28/10', k: '', titulo: 'NOVA DATA', hora: 'AMANHÃ · QUARTA · 19H30', cta: INSC, toque: GRUPO },
  { id: 'sem_atm_27_girm1v2', data: '28/10', k: '', titulo: 'NOVA DATA', hora: 'AMANHÃ · QUARTA · 19H30', cta: 'O LINK CHEGA AQUI NO GRUPO', toque: 'Ative as notificações deste grupo' },
  { id: 'sem_atm_27_girm2v2', data: '28/10', k: 'ENQUETE', h1: 'Qual é a sua maior dúvida?', em: 'Amanhã eu respondo ao vivo.', hora: 'QUARTA · 19H30 · PELO ZOOM', cta: 'VOTE NA ENQUETE', toque: 'A enquete está logo abaixo ↓' },
  // v3 (Marcos Paulo, 27/10 16h40): volta o modelo da v1; "NOVA DATA" pequeno e em preto no topo, sai só "Mudei a data".
  { id: 'sem_atm_27_rm1v3', data: '28/10', k: 'NOVA DATA', kcor: '#111', h1: '', em: 'Mais um dia para se preparar.', hora: 'AMANHÃ · QUARTA · 19H30', cta: INSC, toque: API },
  { id: 'sem_atm_27_rm1iv3', data: '28/10', k: 'NOVA DATA', kcor: '#111', h1: '', em: 'Sua vaga continua garantida.', hora: 'AMANHÃ · QUARTA · 19H30', cta: 'O LINK CHEGA NO GRUPO', toque: API },
  { id: 'sem_atm_27_garm1v3', data: '28/10', k: 'NOVA DATA', kcor: '#111', h1: '', em: 'Mais um dia para se inscrever.', hora: 'AMANHÃ · QUARTA · 19H30', cta: INSC, toque: GRUPO },
  { id: 'sem_atm_27_girm1v3', data: '28/10', k: 'NOVA DATA', kcor: '#111', h1: '', em: 'Sua vaga continua garantida.', hora: 'AMANHÃ · QUARTA · 19H30', cta: 'O LINK CHEGA AQUI NO GRUPO', toque: 'Ative as notificações deste grupo' },
];

// Régua de grupo de qua 28/10 (live remarcada): as mesmas artes aprovadas pela Ana em 27/10, só com a data trocada para 28/10 (pedido do Marcos Paulo, 28/10).
for (const b of ['ga6v3', 'gi1v3', 'gi4v3', 'ga7v3', 'gi5v3', 'ga8v2', 'f1iv3', 'gi6v3', 'gi2v2', 'ga9v3', 'gi3v3', 'l2v3']) {
  const base = pecas.find(p => p.id === 'sem_atm_27_' + b);
  pecas.push({ ...base, id: base.id + '_28', data: '28/10' });
}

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
<img class="foto" src="perfil_27-10.png">
${p.data ? `<div class="tapa"></div><div class="data">${p.data}</div>` : ''}
<div class="k"${p.kcor ? ` style="color:${p.kcor}"` : ''}>${p.k}</div>
${p.titulo ? `<div class="titulo">${p.titulo}</div>` : `<div class="h1">${p.h1 ? p.h1 + '<br>' : ''}<em>${p.em}</em></div>`}
<div class="hora">${p.hora}</div>
<div class="cta">${p.cta}</div>
<div class="toque">${p.toque}</div>
</body></html>`;

fs.mkdirSync(saida, { recursive: true });
fs.copyFileSync(perfil, path.join(saida, 'perfil_27-10.png'));
for (const p of pecas.filter(p => !filtro || p.id === filtro)) {
  const f = path.join(saida, p.id + '.html');
  fs.writeFileSync(f, html(p));
  const out2x = path.join(saida, p.id + '@2x.png'), out = path.join(saida, p.id + '.jpg');
  execFileSync(chrome, ['--headless=new', '--disable-gpu', '--hide-scrollbars', '--window-size=1080,1350',
    '--force-device-scale-factor=2', '--virtual-time-budget=12000', '--screenshot=' + out2x, 'file://' + f], { stdio: 'ignore' });
  execFileSync('sips', ['-s', 'format', 'jpeg', '-s', 'formatOptions', '88', '-z', '1350', '1080', out2x, '--out', out], { stdio: 'ignore' });
  console.log(path.basename(out));
}
