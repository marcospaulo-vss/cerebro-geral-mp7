// Artes das bases novas do ATM Marcio (Acelera e pré-checkout HM), live de 21/10, 19h30.
// Dois estilos para o teste do pré-checkout: "rosto" (foto do Marcio) e "comunicado" (sem foto, só fatos).
// Os dois sem botão desenhado: no R1 e no R2 a arte com ou sem laranja rendeu o mesmo ritmo de inscrição.
// Desde 21/10 também gera as artes do dia para as 3 bases (h = manhã, t = tarde), sem a palavra "lembrete".
// Uso: node gera-bases.js <pasta-de-fotos> <pasta-de-saida> [prefixo-do-id]
const fs = require('fs'), path = require('path'), { execFileSync } = require('child_process');
const [fotos, saida, filtro] = process.argv.slice(2);
const chrome = '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome';
if (require.main === module) fs.mkdirSync(saida, { recursive: true });

const ACE = 'ACELERA HOLDING', PRE = 'HOLDING MASTERS';
const HOJE = { h1: 'Hoje,', em: '19h30.' };
const pecas = [
  { id: 'atm_ace_c1', estilo: 'rosto', foto: 'A1.jpg', pos: '55% 20%', quem: ACE, tag: 'ATUALIZAÇÃO',
    h1: 'A Holding de 3 células', em: 'mudou.', apoio: 'Na quarta, o Prof. Marcio mostra ao vivo o que muda na prática.' },
  { id: 'atm_ace_c2', estilo: 'rosto', foto: 'hoje_b.jpg', pos: '55% 20%', quem: ACE, tag: 'AMANHÃ',
    h1: 'Amanhã,', em: '19h30.', apoio: 'A reunião sobre a atualização da Holding de 3 células.' },
  { id: 'atm_pre_c1_a', estilo: 'rosto', foto: 'B1.jpg', pos: '55% 20%', quem: PRE, tag: 'ATUALIZAÇÃO',
    h1: 'A Holding de 3 células', em: 'mudou.', apoio: 'Na quarta, o Prof. Marcio mostra ao vivo o que mudou e por quê.' },
  { id: 'atm_pre_c1_b', estilo: 'comunicado', quem: PRE, tag: 'ATUALIZAÇÃO DO MÉTODO',
    h1: 'A Holding de 3 células', em: 'mudou.', apoio: 'A Holding de 3 células passou a ser montada sem conexão do Sistema.' },
  { id: 'atm_pre_c2_a', estilo: 'rosto', foto: 'hoje_a.jpg', pos: '58% 20%', quem: PRE, tag: 'AMANHÃ',
    h1: 'Amanhã,', em: '19h30.', apoio: 'A reunião sobre a atualização da Holding de 3 células.' },
  { id: 'atm_pre_c2_b', estilo: 'comunicado', quem: PRE, tag: 'REUNIÃO AGENDADA',
    h1: 'Amanhã,', em: '19h30.', apoio: 'Reunião sobre a atualização do método da Holding de 3 células.' },
  // 21/10 manhã: é hoje
  { id: 'hm21_h1', estilo: 'rosto', foto: 'hoje_a.jpg', pos: '58% 20%', quem: PRE, tag: 'É HOJE', ...HOJE,
    apoio: 'A reunião sobre a atualização da Holding de 3 células.' },
  { id: 'atm_ace_h1', estilo: 'rosto', foto: 'hoje_b.jpg', pos: '55% 20%', quem: ACE, tag: 'É HOJE', ...HOJE,
    apoio: 'A reunião sobre a atualização da Holding de 3 células.' },
  { id: 'atm_pre_h1_a', estilo: 'rosto', foto: 'B1.jpg', pos: '55% 20%', quem: PRE, tag: 'É HOJE', ...HOJE,
    apoio: 'A apresentação sobre a atualização da Holding de 3 células.' },
  { id: 'atm_pre_h1_b', estilo: 'comunicado', quem: PRE, tag: 'REUNIÃO DE HOJE', ...HOJE,
    apoio: 'Apresentação da atualização do método da Holding de 3 células.' },
  // 21/10 tarde: o acesso está na página
  { id: 'hm21_t1', estilo: 'rosto', foto: 'C1.jpg', pos: '60% 20%', quem: PRE, tag: 'ACESSO À REUNIÃO', ...HOJE,
    apoio: 'Faltam poucas horas. O acesso à reunião está na página abaixo.' },
  { id: 'atm_ace_t1', estilo: 'rosto', foto: 'A1.jpg', pos: '55% 20%', quem: ACE, tag: 'ACESSO À REUNIÃO', ...HOJE,
    apoio: 'Faltam poucas horas. O acesso à reunião está na página abaixo.' },
  { id: 'atm_pre_t1_a', estilo: 'rosto', foto: 'hoje_a.jpg', pos: '58% 20%', quem: PRE, tag: 'ACESSO À REUNIÃO', ...HOJE,
    apoio: 'Faltam poucas horas. O acesso à apresentação está na página abaixo.' },
  { id: 'atm_pre_t1_b', estilo: 'comunicado', quem: PRE, tag: 'ACESSO À APRESENTAÇÃO', ...HOJE,
    apoio: 'Faltam poucas horas. O acesso está na página indicada abaixo.' },
  // 21/10 tarde, v2: sem "Holding Masters", Marcio em todas, nada de fundo branco
  { id: 'hm21_t2', estilo: 'rosto', foto: 'C1.jpg', pos: '60% 20%', sub: 'HOLDING DE 3 CÉLULAS', tag: 'ACESSO À REUNIÃO', ...HOJE,
    apoio: 'Faltam poucas horas. O acesso à reunião está na página abaixo.' },
  { id: 'atm_pre_t2_a', estilo: 'rosto', foto: 'hoje_a.jpg', pos: '58% 20%', sub: 'HOLDING DE 3 CÉLULAS', tag: 'ACESSO À REUNIÃO', ...HOJE,
    apoio: 'Faltam poucas horas. O acesso à reunião está na página abaixo.' },
  { id: 'atm_pre_t2_b', estilo: 'rosto', tema: 'laranja', foto: 'hoje_b.jpg', pos: '55% 20%', sub: 'HOLDING DE 3 CÉLULAS', tag: 'ACESSO À REUNIÃO', ...HOJE,
    apoio: 'Faltam poucas horas. O acesso à reunião está na página abaixo.' },
  // 21/10 inscritos: falta 1 hora (L1) e ao vivo (L2), as 3 bases
  { id: 'atm_l1', estilo: 'rosto', foto: 'pilar3_foto1.jpg', pos: '30% 30%', sub: 'HOLDING DE 3 CÉLULAS', tag: 'FALTA 1 HORA',
    h1: 'Às 19h30,', em: 'ao vivo.', apoio: 'Sua inscrição está confirmada. O link da sala chega às 19h20.' },
  { id: 'atm_l2', estilo: 'rosto', tema: 'laranja', foto: 'A1.jpg', pos: '55% 20%', sub: 'HOLDING DE 3 CÉLULAS', tag: 'AO VIVO AGORA',
    h1: 'Estamos', em: 'ao vivo.', apoio: 'A reunião começou. Entre na sala pelo botão abaixo.' },
  // 21/10 sala (link do Zoom no botão): falta 1 hora para todos, inscritos ou não (o L2 reaproveita atm_l2)
  { id: 'atm_sala_l1', estilo: 'rosto', foto: 'pilar3_foto1.jpg', pos: '30% 30%', sub: 'HOLDING DE 3 CÉLULAS', tag: 'FALTA 1 HORA',
    h1: 'Às 19h30,', em: 'ao vivo.', apoio: 'O link da sala já está no botão abaixo.' },
  // 21/10 18h30, quem NÃO se inscreveu: falta 1 hora com o botão para a página de inscrição
  { id: 'atm_pagina_l1', estilo: 'rosto', tema: 'laranja', foto: 'C1.jpg', pos: '60% 20%', sub: 'HOLDING DE 3 CÉLULAS', tag: 'FALTA 1 HORA',
    h1: 'Falta', em: '1 hora.', apoio: 'Faça sua inscrição na página abaixo e receba o link da sala.' },
  // 21/10 recuperação: inscritos que não entraram no grupo
  { id: 'atm_grupo', estilo: 'rosto', tema: 'laranja', foto: 'A1.jpg', pos: '55% 20%', sub: 'HOLDING DE 3 CÉLULAS', tag: 'IMPORTANTE · HOJE',
    h1: 'Entre no', em: 'grupo.', apoio: 'Sua inscrição está feita, mas o link da sala só chega no grupo, às 19h20.',
    infoA: 'FALTA 1 PASSO', infoB: 'Toque em "Entrar no grupo", na mensagem abaixo.' },
  // 21/10 18h20, correção do link do grupo: o link vai no texto (a Meta não aceita link do WhatsApp em botão)
  { id: 'atm_grupo2g', estilo: 'rosto', foto: 'A1.jpg', pos: '55% 20%', sub: 'HOLDING DE 3 CÉLULAS', tag: 'LINK CORRIGIDO',
    h1: 'Entre no', em: 'grupo.', apoio: 'O link anterior apresentou um problema. O link certo está na mensagem abaixo.',
    infoA: 'FALTA 1 PASSO', infoB: 'Toque no link do grupo, na mensagem abaixo.' },
  // 21/10 pitch: inscritos recebem a Implementação Assistida (link da oferta no botão "Ver detalhes")
  { id: 'atm_impl', estilo: 'rosto', foto: 'A1.jpg', pos: '55% 20%', sub: 'HOLDING DE 3 CÉLULAS', tag: 'PARA INSCRITOS',
    h1: 'O próximo', em: 'passo.', apoio: 'Você se inscreveu na reunião. Agora, a Implementação Assistida com o Prof. Marcio.',
    infoA: 'SÓ PARA INSCRITOS', infoB: 'Toque em "Ver detalhes", na mensagem abaixo.' },
  // 21/10 20h20, pitch mudou: duas opções (Implementação Assistida ou ingresso no Time Holding Brasil com Holding Masters)
  { id: 'atm_impl2', estilo: 'rosto', foto: 'A1.jpg', pos: '55% 20%', sub: 'HOLDING DE 3 CÉLULAS', tag: 'PARA INSCRITOS',
    h1: 'Escolha o seu', em: 'caminho.', apoio: 'Você se inscreveu na reunião. As duas opções que o Prof. Marcio apresentou estão abertas.',
    infoA: 'DUAS OPÇÕES', infoB: 'Toque em "Ver opções", na mensagem abaixo.' },
];

const base = `<link href="https://fonts.googleapis.com/css2?family=IBM+Plex+Sans:wght@400;500;600;700&family=IBM+Plex+Serif:wght@600;700&display=swap" rel="stylesheet">`;
const quando = `<div class="quando"><div><b>DIA</b><span>Quarta, 21/10</span></div><div><b>HORÁRIO</b><span>19h30</span></div><div><b>FUSO</b><span>Brasília</span></div></div>`;

// Tema laranja: mesmo layout (Marcio à direita, mensagem à esquerda), sem fundo branco.
const laranja = `
html,body{background:#C95F08}
.fade{background:linear-gradient(90deg,#C95F08 0%,rgba(201,95,8,.75) 22%,rgba(201,95,8,0) 55%),linear-gradient(0deg,#C95F08 0%,rgba(201,95,8,0) 35%)}
.top{background:#1B1E23}.quem span,.label,.quando b{color:#FFE2C4}.tag{color:#fff;background:rgba(27,30,35,.55)}
h1 em{color:#1B1E23}.quando{background:rgba(27,30,35,.35);border-color:rgba(255,255,255,.35)}.quando div{border-color:rgba(255,255,255,.35)}
.info{background:rgba(27,30,35,.35);border-left-color:#1B1E23}.info .a{color:#FFE2C4}`;
const rosto = p => `<!doctype html><html lang="pt-BR"><head><meta charset="utf-8">${base}<style>
*{box-sizing:border-box;margin:0;padding:0}
html,body{width:1080px;height:1350px;overflow:hidden;background:#1B1E23;font-family:'IBM Plex Sans',sans-serif;color:#F5F3EF}
.foto{position:absolute;right:0;top:0;width:560px;height:1350px;background:url('${p.foto}') ${p.pos}/cover no-repeat}
.fade{position:absolute;right:0;top:0;width:560px;height:1350px;background:linear-gradient(90deg,#1B1E23 0%,rgba(27,30,35,.75) 22%,rgba(27,30,35,0) 55%),linear-gradient(0deg,#1B1E23 0%,rgba(27,30,35,0) 35%)}
.top{position:absolute;left:0;top:0;width:100%;height:12px;background:#E8700A}
.head{position:absolute;left:84px;right:84px;top:58px;display:flex;justify-content:space-between;align-items:flex-start}
.quem{font-weight:700;font-size:28px;line-height:1.2}
.quem span{display:block;font-weight:500;font-size:18px;letter-spacing:3px;color:#a9aeb6;margin-top:6px}
.tag{font-weight:600;font-size:19px;letter-spacing:3px;color:#F08A2C;text-align:right;max-width:280px;line-height:1.45;background:rgba(27,30,35,.7);padding:4px 0 4px 10px}
.bloco{position:absolute;left:84px;top:330px;width:560px}
.label{font-weight:600;font-size:21px;letter-spacing:4px;color:#a9aeb6}
h1{margin-top:22px;font-family:'IBM Plex Serif',serif;font-weight:700;font-size:${p.size || (p.h1.length < 10 ? 112 : 80)}px;line-height:1.05;letter-spacing:-1px;text-shadow:0 2px 18px rgba(0,0,0,.45)}
h1 em{display:block;font-style:normal;color:#F08A2C}
.apoio{margin-top:34px;font-size:34px;line-height:1.38;max-width:540px;text-shadow:0 2px 14px rgba(0,0,0,.5)}
.quando{position:absolute;left:84px;bottom:262px;display:flex;border:2px solid #3a3f47;border-radius:14px;overflow:hidden;background:rgba(27,30,35,.85)}
.quando div{padding:18px 26px;border-right:2px solid #3a3f47}.quando div:last-child{border-right:0}
.quando b{display:block;font-size:17px;letter-spacing:3px;color:#a9aeb6;font-weight:600}
.quando span{display:block;margin-top:4px;font-family:'IBM Plex Serif',serif;font-size:36px;font-weight:700}
.info{position:absolute;left:84px;right:84px;bottom:80px;border-left:6px solid #E8700A;padding:6px 0 6px 28px;background:rgba(27,30,35,.85)}
.info .a{font-weight:600;font-size:20px;letter-spacing:3px;color:#F08A2C;margin-bottom:8px}
.info .b{font-size:31px;line-height:1.35;font-weight:500}
${p.tema === 'laranja' ? laranja : ''}
</style></head><body>
<div class="foto"></div><div class="fade"></div><div class="top"></div>
<div class="head"><div class="quem">Prof. Marcio Carvalho de Sá<span>${p.sub || 'COMUNICADO DO ' + p.quem}</span></div><div class="tag">${p.tag}</div></div>
<div class="bloco"><div class="label">REUNIÃO AO VIVO · QUA 21/10 · 19H30</div><h1>${p.h1}<em>${p.em}</em></h1><div class="apoio">${p.apoio}</div></div>
${quando}
<div class="info"><div class="a">${p.infoA || 'COMO PARTICIPAR'}</div><div class="b">${p.infoB || 'Confira as informações da reunião na mensagem abaixo.'}</div></div>
</body></html>`;

const comunicado = p => `<!doctype html><html lang="pt-BR"><head><meta charset="utf-8">${base}<style>
*{box-sizing:border-box;margin:0;padding:0}
html,body{width:1080px;height:1350px;overflow:hidden;background:#F5F3EF;font-family:'IBM Plex Sans',sans-serif;color:#1B1E23}
.top{position:absolute;left:0;top:0;width:100%;height:12px;background:#E8700A}
.folha{position:absolute;left:84px;right:84px;top:84px;bottom:84px;border:2px solid #D9D4CB;border-radius:6px;background:#fff;padding:70px 70px}
.org{font-weight:700;font-size:24px;letter-spacing:4px;color:#E8700A}
.ass{margin-top:10px;font-size:22px;letter-spacing:3px;color:#6B7079;font-weight:600}
.linha{height:2px;background:#E9E5DE;margin:44px 0}
h1{font-family:'IBM Plex Serif',serif;font-weight:700;font-size:${p.h1.length < 10 ? 120 : 84}px;line-height:1.05;letter-spacing:-1px}
h1 em{display:block;font-style:normal;color:#E8700A}
.apoio{margin-top:38px;font-size:36px;line-height:1.4;color:#33373e}
.quando{margin-top:56px;display:flex;border:2px solid #E3DED5;border-radius:14px;overflow:hidden}
.quando div{flex:1;padding:22px 26px;border-right:2px solid #E3DED5}.quando div:last-child{border-right:0}
.quando b{display:block;font-size:17px;letter-spacing:3px;color:#6B7079;font-weight:600}
.quando span{display:block;margin-top:6px;font-family:'IBM Plex Serif',serif;font-size:36px;font-weight:700}
.rod{position:absolute;left:70px;right:70px;bottom:60px;font-size:24px;color:#6B7079;line-height:1.4}
</style></head><body><div class="top"></div>
<div class="folha"><div class="org">COMUNICADO DO ${p.quem}</div><div class="ass">${p.tag}</div><div class="linha"></div>
<h1>${p.h1}<em>${p.em}</em></h1><div class="apoio">${p.apoio}</div>${quando}
<div class="rod">Reunião com o Prof. Marcio Carvalho de Sá. Confira as informações na mensagem abaixo.</div></div>
</body></html>`;

// Renderiza uma peça (HTML → PNG) na pasta de saída; usado também por gera-grupo.js.
function render(p, fotos, saida) {
  if (p.foto) fs.copyFileSync(path.join(fotos, p.foto), path.join(saida, p.foto));
  const f = path.join(saida, p.id + '.html');
  fs.writeFileSync(f, p.estilo === 'rosto' ? rosto(p) : comunicado(p));
  const out = path.join(saida, p.id + '.png');
  execFileSync(chrome, ['--headless=new', '--disable-gpu', '--hide-scrollbars', '--window-size=1080,1350',
    '--virtual-time-budget=10000', '--screenshot=' + out, 'file://' + f], { stdio: 'ignore' });
  console.log(path.basename(out), fs.statSync(out).size);
}
module.exports = { render };

if (require.main === module)
  for (const p of pecas.filter(p => !filtro || p.id.startsWith(filtro) || /_[ht]1/.test(p.id) && filtro === 'hoje' || /_t2/.test(p.id) && filtro === 't2' || /^atm_l[12]$/.test(p.id) && filtro === 'live' || p.id === 'atm_grupo' && filtro === 'grupo' || p.id.startsWith('atm_sala_l1') && filtro === 'sala' || p.id === 'atm_pagina_l1' && filtro === 'pagina' || p.id === 'atm_grupo2g' && filtro === 'grupo2' || p.id === filtro))
    render(p, fotos, saida);
