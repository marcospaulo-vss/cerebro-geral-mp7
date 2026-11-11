// Artes do CPL 3 (11/11, pedido do Marcos Paulo): fundo de cena gerado no Artlist (kit "Patrimônio Brasil - identidade (Proposta A)", pasta "PB Encontro 3")
// + as pessoas da noite (Bernadete Cardoso, Anthony Sodré, Bruno Couto) com o mesmo tamanho de rosto, texto e botão em HTML. Muda a ordem das pessoas e o fundo em cada arte.
// Uso: node gera-arte-cpl3.js <saida> <pasta dos fundos>
const fs = require('fs'), path = require('path'), { execFileSync } = require('child_process');
const [saida, FUNDOS] = process.argv.slice(2);
const chrome = '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome';
const RP = path.resolve(__dirname, '../../../referencias/fotos/recortes-pb');
const logo = path.resolve(__dirname, '../../copy/api/imagens/pb_cont_1_ig.jpg');
const GENTE = { bernadete: { f: 'bernadete_cardoso.png', W: 1080, H: 1080, fx: 545, ft: 345, fh: 285 },
  anthony: { f: 'anthony_sodre.png', W: 906, H: 779, fx: 408, ft: 127, fh: 283 },
  bruno: { f: 'bruno_couto.png', W: 1080, H: 1080, fx: 538, ft: 423, fh: 302 } };
// id, fundo, ordem das pessoas, pílula, título, linha, ação no chat (ou ''), botão
const A = [
  ['hoje', 'hoje', ['anthony', 'bernadete', 'bruno'], 'HOJE · 19H30 · ÚLTIMO ENCONTRO', 'É HOJE: O DIA MAIS <span class="o">IMPORTANTE</span>', 'Vamos mostrar exatamente o que você precisa fazer para proteger o seu patrimônio.', 'No chat, comente <b>EU VOU</b>', 'ATIVE O LEMBRETE'],
  ['enquete', 'enquete', ['bruno', 'anthony', 'bernadete'], 'HOJE · 19H30 · ÚLTIMO ENCONTRO', 'O QUE MAIS IMPORTA PARA <span class="o">VOCÊ PROTEGER?</span>', 'Ontem foram 8 elementos. Hoje, o passo a passo na sua família.', '', 'RESPONDA A ENQUETE'],
  ['30dias', '30dias', ['bernadete', 'bruno', 'anthony'], 'HOJE · 19H30 · ÚLTIMO ENCONTRO', '30 ANOS PARA CONSTRUIR. <span class="o">30 DIAS</span> PARA TRAVAR.', 'Estrutura se faz antes. Hoje a gente mostra como.', 'No chat, comente <b>PROTEGER</b>', 'ATIVE O LEMBRETE'],
  ['familia', 'familia', ['anthony', 'bruno', 'bernadete'], 'HOJE · 19H30 · ÚLTIMO ENCONTRO', 'HOJE NÃO É DIA DE ASSISTIR <span class="o">SOZINHO</span>', 'Chame quem decide com você. É uma decisão de família.', 'Reaja com <b>🔥</b> e responda a enquete', 'CHAME A SUA FAMÍLIA'],
  ['1hora', 'cofre', ['bruno', 'bernadete', 'anthony'], 'HOJE · 19H30 · ÚLTIMO ENCONTRO', 'FALTA <span class="o">1 HORA</span>', 'O passo a passo para proteger o seu patrimônio e continuar no controle.', 'No chat, comente <b>AGUARDANDO</b>', 'ATIVE O LEMBRETE'],
  ['sala', 'cofre', ['bernadete', 'anthony', 'bruno'], 'COMEÇA ÀS 19H30', 'A SALA ESTÁ <span class="o">ABERTA</span>', 'Chame quem decide com você e entre para pegar do começo.', 'No chat, escreva <b>CHEGUEI</b>', 'ENTRE AGORA'],
  ['aovivo', 'chaves', ['anthony', 'bernadete', 'bruno'], '● AO VIVO AGORA · ÚLTIMO ENCONTRO', 'ESTAMOS <span class="o">AO VIVO</span>', 'Começou: o que fazer, na prática, para proteger a sua família.', 'No chat, escreva <b>de onde você assiste</b>', 'ENTRE AGORA AO VIVO'],
  ['tempo', 'chaves', ['bruno', 'anthony', 'bernadete'], '● AO VIVO AGORA · ÚLTIMO ENCONTRO', 'AINDA DÁ <span class="o">TEMPO</span>', 'A parte mais importante ainda vem: o que fazer na sua família.', '', 'ENTRE AGORA AO VIVO'],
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
.topo{left:0;width:1080px;top:150px;display:flex;flex-direction:column;align-items:center;gap:22px}`;
const head = `<!doctype html><html><head><meta charset="utf-8"><link href="https://fonts.googleapis.com/css2?family=Archivo:wdth,wght@62..125,400..900&display=swap" rel="stylesheet"><style>${css}</style></head><body>`;
fs.mkdirSync(saida, { recursive: true }); fs.copyFileSync(logo, path.join(saida, 'logo.jpg'));
for (const q of Object.values(GENTE)) fs.copyFileSync(path.join(RP, q.f), path.join(saida, q.f));
for (const [, f] of A) fs.copyFileSync(path.join(FUNDOS, f + '.png'), path.join(saida, 'fundo_' + f + '.png'));
A.forEach(([id, fundo, ordem, pill, tit, lin, acao, btn]) => {
  const FACE = 150, XS = [250, 540, 830], Y0 = 905;
  const pessoas = ordem.map((p, i) => { const q = GENTE[p], k = FACE / q.fh, x = XS[i];
    return `<div class="abs" style="left:${x - 190}px;top:${Y0 - 60}px;width:380px;height:330px;overflow:hidden;z-index:${i === 1 ? 3 : 2}"><img class="abs" src="${q.f}" style="left:${190 - q.fx * k}px;top:${60 - q.ft * k}px;width:${q.W * k}px;height:${q.H * k}px;filter:contrast(1.04) saturate(.9);-webkit-mask-image:linear-gradient(to bottom,#000 50%,transparent 95%),linear-gradient(to right,transparent 0,#000 18%,#000 82%,transparent 100%);-webkit-mask-composite:source-in"></div>`; }).join('');
  const tam = tit.replace(/<[^>]+>/g, '').length > 30 ? 66 : tit.replace(/<[^>]+>/g, '').length > 12 ? 80 : 104;
  const corPill = pill.startsWith('●') ? '#DE4438' : 'rgba(239,125,0,.95)';
  const html = `${head}<img class="abs" src="fundo_${fundo}.png" style="left:0;top:0;width:1080px;height:1350px;object-fit:cover">
<div class="abs" style="left:0;top:0;width:1080px;height:1350px;background:linear-gradient(to bottom,rgba(14,14,14,.92) 0%,rgba(14,14,14,.75) 30%,rgba(14,14,14,.15) 48%,rgba(14,14,14,.2) 58%,rgba(14,14,14,.85) 70%,#121212 82%)"></div>
<div class="abs logo" style="left:330px;top:30px"></div>
<div class="abs topo"><span class="pill" style="background:${corPill}">${pill}</span><div class="w" style="font-size:${tam}px">${tit}</div><div class="linha">${lin}</div></div>
${pessoas}
<div class="abs" style="left:0;width:1080px;top:1172px;text-align:center;z-index:5">${acao ? `<span class="acao">${acao}</span>` : ''}</div>
<div class="abs" style="left:0;width:1080px;top:${acao ? 1250 : 1215}px;text-align:center;z-index:5"><span class="btn" style="padding:${acao ? '18px 48px' : '24px 54px'}">${btn}</span></div></body></html>`;
  const nome = `pb_cpl3_${id}`, f = path.join(saida, nome + '.html'); fs.writeFileSync(f, html);
  const o2 = path.join(saida, nome + '@2x.png'), out = path.join(saida, nome + '.jpg');
  execFileSync(chrome, ['--headless=new', '--disable-gpu', '--hide-scrollbars', '--window-size=1080,1350', '--force-device-scale-factor=2', '--virtual-time-budget=12000', '--screenshot=' + o2, 'file://' + f], { stdio: 'ignore' });
  execFileSync('sips', ['-s', 'format', 'jpeg', '-s', 'formatOptions', '90', '-z', '1350', '1080', o2, '--out', out], { stdio: 'ignore' });
  console.log(out);
});
