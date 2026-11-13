// Artes do REPLAY (12/11), cópia do gerador do CPL 3 com os fundos da família (já pagos no Artlist), frases do dia. Antes: artes do CPL 3 (11/11, pedido do Marcos Paulo): fundo de cena gerado no Artlist (kit "Patrimônio Brasil - identidade (Proposta A)", pasta "PB Encontro 3")
// + as pessoas da noite (Bernadete Cardoso, Anthony Sodré, Bruno Couto) com o mesmo tamanho de rosto, texto e botão em HTML. Muda a ordem das pessoas e o fundo em cada arte.
// 11/11 10h30 (Marcos Paulo): sem logo e sem a pílula (repetiam a informação); quando há ação no chat, o único CTA da arte é ela (sem "ative o lembrete").
// Uso: node gera-arte-cpl3.js <saida> <pasta dos fundos> [ids...]
const fs = require('fs'), path = require('path'), { execFileSync } = require('child_process');
const [saida, FUNDOS] = process.argv.slice(2);
const chrome = '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome';
const RP = path.resolve(__dirname, '../../../referencias/fotos/recortes-pb');
const logo = path.resolve(__dirname, '../../copy/api/imagens/pb_cont_1_ig.jpg');
const GENTE = { bernadete: { f: 'bernadete_cardoso.png', W: 1080, H: 1080, fx: 545, ft: 345, fh: 285 },
  anthony: { f: 'anthony_sodre.png', W: 906, H: 779, fx: 408, ft: 127, fh: 283 },
  bruno: { f: 'bruno_couto.png', W: 1080, H: 1080, fx: 538, ft: 423, fh: 302 } };
// id, fundo, ordem das pessoas, pílula, título, linha, ação no chat (ou ''), botão
// 12/11 11h10 (Marcos Paulo): cenas NOVAS da mesma família (Artlist, image-to-image da referência de ontem), uma por envio, sem repetir.
// Nas peças com especialistas (17h, 18h30, 19h30 da API/e-mail), o fundo é sem pessoas (a família sai). 19h30 do grupo vai como GIF neon (gera-gif-replay).
const A = [
  ['hoje', 'n_hoje', [], '', 'ONTEM, ELE FICOU <span class="o">DE FORA</span>', 'Hoje cedo, a mensagem que ele esperava: às 19h30, o encontro de ontem de novo.', 'No chat, comente <b>EU VOU</b>', 'ATIVE O LEMBRETE'],
  ['apihoje', 'n_apihoje', [], '', 'HOJE TEM <span class="o">DE NOVO</span>', 'Às 19h30, o encontro de ontem, com as dúvidas respondidas ao vivo.', 'No chat, comente <b>EU VOU</b>', 'ATIVE O LEMBRETE'],
  ['enquete', 'n_enquete', [], '', 'QUAL É A <span class="o">SUA DÚVIDA?</span>', 'Eles já estão anotando as deles. Hoje, às 19h30, os especialistas respondem ao vivo.', '', 'RESPONDA A ENQUETE'],
  ['familia', 'n_familia', [], '', 'HOJE É PARA ASSISTIR <span class="o">JUNTO</span>', 'Ela já chamou a família. Hoje, às 19h30, todo mundo vê junto, na TV.', 'Reaja com <b>❤️</b> e mande para a família', 'CHAME A SUA FAMÍLIA'],
  ['duvidas', 'b_duvidas', ['anthony', 'bruno', 'bernadete'], '', 'A SUA PERGUNTA, <span class="o">AO VIVO</span>', 'Ontem foram centenas de perguntas no chat. Hoje, às 19h30, tem resposta.', 'No chat, escreva a sua <b>PERGUNTA</b>', 'ATIVE O LEMBRETE'],
  ['1hora', 'b_1hora', ['bruno', 'bernadete', 'anthony'], '', 'FALTA <span class="o">1 HORA</span>', 'O encontro de ontem de novo, com as dúvidas respondidas ao vivo.', 'No chat, comente <b>AGUARDANDO</b>', 'ATIVE O LEMBRETE'],
  ['sala', 'n_sala', [], '', 'A SALA ESTÁ <span class="o">ABERTA</span>', 'TV ligada, pipoca na mesa, as crianças no sofá. Entre para pegar do começo.', 'No chat, escreva <b>CHEGUEI</b>', 'ENTRE AGORA'],
  ['aovivo', 'b_aovivo', ['anthony', 'bernadete', 'bruno'], '', 'ESTAMOS <span class="o">AO VIVO</span>', 'A estrutura que protege o patrimônio da família, peça por peça.', 'No chat, escreva a sua <b>PERGUNTA</b>', 'ENTRE AGORA AO VIVO'],
  ['tempo', 'n_tempo', [], '', 'AINDA DÁ <span class="o">TEMPO</span>', 'As crianças dormiram. Eles continuam ali, de mãos dadas: é por elas.', '', 'ENTRE AGORA AO VIVO'],
  ['sessao', 'n_sessao', [], '', 'O PRÓXIMO PASSO É <span class="o">SER OUVIDO</span>', 'Eles decidiram: a Sessão de Viabilidade com um especialista. Condição de hoje até 23h59.', '', 'GARANTA A SUA SESSÃO'],
  // 13/11 (Marcos Paulo): tira-dúvidas 17h, 1ª mensagem no modelo da família com letra grande; cena do casal com o especialista por vídeo
  ['td1', 'n_td1', [], '', 'HOJE, 17H: <span class="o">SUAS DÚVIDAS</span>', 'Ontem eles assistiram juntos. Hoje, às 17h, levam as perguntas direto aos especialistas, ao vivo.', '', 'TRAGA A SUA PERGUNTA'],
];
const css = `*{margin:0;padding:0;box-sizing:border-box}
html,body{width:1080px;height:1350px;overflow:hidden;font-family:Archivo,sans-serif;position:relative;color:#fff;background:#141414}
.abs{position:absolute}.o{color:#EF7D00}
.w{font-stretch:125%;font-weight:900;text-transform:uppercase;letter-spacing:-1px;line-height:1.02;text-align:center;max-width:980px}
.logo{width:420px;height:105px;background:url(logo.jpg) -330px -85px/1080px 1350px;mix-blend-mode:lighten;filter:contrast(1.35) brightness(.92)}
.btn{display:inline-block;background:#EF7D00;color:#141414;font-stretch:125%;font-weight:900;font-size:32px;padding:24px 54px;border-radius:10px;white-space:nowrap}
.pill{display:inline-block;color:#fff;font-weight:800;font-size:22px;letter-spacing:3px;padding:11px 24px;border-radius:999px}
.linha{font-weight:600;font-size:32px;line-height:1.25;text-align:center;color:#ececec;max-width:900px;text-shadow:0 2px 12px #000}
.acao{display:inline-block;border:2px solid #EF7D00;background:rgba(20,20,20,.85);padding:12px 26px;border-radius:10px;font-weight:600;font-size:28px}
.acao b{color:#EF7D00;font-weight:900}
.topo{left:0;width:1080px;top:80px;display:flex;flex-direction:column;align-items:center;gap:22px}`;
const head = `<!doctype html><html><head><meta charset="utf-8"><link href="https://fonts.googleapis.com/css2?family=Archivo:wdth,wght@62..125,400..900&display=swap" rel="stylesheet"><style>${css}</style></head><body>`;
fs.mkdirSync(saida, { recursive: true }); fs.copyFileSync(logo, path.join(saida, 'logo.jpg'));
for (const q of Object.values(GENTE)) fs.copyFileSync(path.join(RP, q.f), path.join(saida, q.f));
for (const f of new Set(A.map(a => a[1]))) fs.copyFileSync(path.join(FUNDOS, f + '.png'), path.join(saida, 'fundo_' + f + '.png'));
// 11/11 11h50 (Marcos Paulo): em falta 1 hora, ao vivo e ainda dá tempo, pessoas bem maiores no meio da tela, mais fundo à vista, frase no topo e o CTA logo embaixo da frase (v3).
const GRANDE = new Set([]); // replay: layout menor em todas (o grande ficou transparente sobre o fundo da família)
const SO = process.argv.slice(4);
A.forEach(([id, fundo, ordem, pill, tit, lin, acao, btn]) => {
  if (SO.length && !SO.includes(id)) return;
  const G = GRANDE.has(id);
  const FACE = G ? 270 : 150, XS = G ? [205, 540, 875] : [250, 540, 830], Y0 = G ? 720 : 905, BW = G ? 620 : 380, BH = G ? 700 : 330, BT = G ? 110 : 60;
  const pessoas = ordem.map((p, i) => { const q = GENTE[p], k = FACE / q.fh, x = XS[i];
    return `<div class="abs" style="left:${x - BW / 2}px;top:${Y0 - BT}px;width:${BW}px;height:${BH}px;overflow:hidden;z-index:${i === 1 ? 3 : 2}"><img class="abs" src="${q.f}" style="left:${BW / 2 - q.fx * k}px;top:${BT - q.ft * k}px;width:${q.W * k}px;height:${q.H * k}px;filter:contrast(1.04) saturate(.9);-webkit-mask-image:linear-gradient(to bottom,#000 50%,transparent 95%),linear-gradient(to right,transparent 0,#000 ${G ? 26 : 18}%,#000 ${G ? 74 : 82}%,transparent 100%);-webkit-mask-composite:source-in"></div>`; }).join('');
  // 12/11 11h50 (Marcos Paulo): letras maiores na 1ª mensagem do dia (hoje)
  const BIG = id === 'hoje' || id === 'td1';
  const tam = BIG ? 124 : tit.replace(/<[^>]+>/g, '').length > 30 ? 66 : tit.replace(/<[^>]+>/g, '').length > 12 ? 80 : 104;
  const cta = acao ? acao.toUpperCase().replace(/<B>/g, '<b style="color:#fff">').replace(/<\/B>/g, '</b>') : btn;
  const corPill = pill.startsWith('●') ? '#DE4438' : 'rgba(239,125,0,.95)';
  const html = `${head}<img class="abs" src="fundo_${fundo}.png" style="left:0;top:0;width:1080px;height:1350px;object-fit:cover">
<div class="abs" style="left:0;top:0;width:1080px;height:1350px;background:${!ordem.length ? 'linear-gradient(to bottom,rgba(14,14,14,.95) 0%,rgba(14,14,14,.8) 24%,rgba(14,14,14,0) 42%,rgba(14,14,14,0) 78%,rgba(14,14,14,.92) 92%,#121212 100%)' : G ? 'linear-gradient(to bottom,rgba(14,14,14,.92) 0%,rgba(14,14,14,.7) 32%,rgba(14,14,14,.1) 50%,rgba(14,14,14,.1) 85%,rgba(14,14,14,.6) 100%)' : 'linear-gradient(to bottom,rgba(14,14,14,.92) 0%,rgba(14,14,14,.75) 30%,rgba(14,14,14,.15) 48%,rgba(14,14,14,.2) 58%,rgba(14,14,14,.85) 70%,#121212 82%)'}"></div>
<div class="abs topo" style="z-index:6${G ? ';top:60px;gap:20px' : ''}"><div class="w" style="font-size:${tam}px">${tit}</div><div class="linha" style="${BIG ? 'font-size:44px;max-width:980px;font-weight:700' : ''}">${lin}</div>${G ? `<span class="btn" style="margin-top:6px">${cta}</span>` : ''}</div>
${pessoas}
${G ? '' : `<div class="abs" style="left:0;width:1080px;top:1215px;text-align:center;z-index:5"><span class="btn" style="${BIG ? 'font-size:44px;padding:28px 60px' : ''}">${cta}</span></div>`}</body></html>`;
  const nome = `pb_rep_${id}`, f = path.join(saida, nome + '.html'); fs.writeFileSync(f, html);
  const o2 = path.join(saida, nome + '@2x.png'), out = path.join(saida, nome + '.jpg');
  execFileSync(chrome, ['--headless=new', '--disable-gpu', '--hide-scrollbars', '--window-size=1080,1350', '--force-device-scale-factor=2', '--virtual-time-budget=12000', '--screenshot=' + o2, 'file://' + f], { stdio: 'ignore' });
  execFileSync('sips', ['-s', 'format', 'jpeg', '-s', 'formatOptions', '90', '-z', '1350', '1080', o2, '--out', out], { stdio: 'ignore' });
  console.log(out);
});
