// E-mails HTML da régua HM21 para colar no ActiveCampaign (editor de código).
// Fundo branco, texto escuro, botão laranja grande para o site. Uso: node gera-emails.js <pasta-de-saida> [url-da-pagina]
// O botão leva direto à página com utm de e-mail e o id do e-mail em utm_campaign.
const fs = require('fs'), path = require('path');
const saida = process.argv[2];
fs.mkdirSync(saida, { recursive: true });

// Links curtos por público, da planilha "Links e UTM's" (aba ATM Marcio). E1R e E2 já saíram com o link direto e utm própria.
const LINK = { ex: 'https://o.holdingtotal.com.br/atm-marcio-4', acelera: 'https://o.holdingtotal.com.br/atm-marcio-5', pre: 'https://o.holdingtotal.com.br/atm-marcio-6' };
const DIRETO = id => 'https://atm.holdingtotal.com.br/?utm_source=activecampaign&utm_medium=email&utm_campaign=' + id.split('_').slice(0, 2).join('_');
const link = e => e.link || DIRETO(e.id);
const JA = 'Se você já se inscreveu, está tudo certo: o link chega para você no grupo.';
const emails = [
  { id: 'hm21_e1r_ter-13h', pre: 'Quarta, 21/10, às 19h30, eu explico ao vivo.', kicker: 'O QUE MUDOU',
    titulo: 'A Holding de 3 células <span>saiu do Sistema.</span>', botao: 'QUERO ENTENDER O QUE MUDOU',
    corpo: [
      '%FIRSTNAME%, olha só.',
      'Você passou pelo Holding Masters. Eu sei que você estruturou holding com método.',
      'Por isso quero que você saiba por mim: a Holding de 3 células passou a ser montada sem conexão do Sistema.',
      'Por quê? Não vou responder por e-mail. Na quarta-feira, 21/10, às 19h30 (horário de Brasília), eu explico ao vivo.',
      'Clique no botão abaixo e veja os detalhes da reunião:',
    ],
    ps: 'E me responda este e-mail com uma linha: quantas holdings você já estruturou no modelo anterior? Eu leio as respostas.' },
  { id: 'hm21_e2_ter-16h', pre: 'Eu respondo na quarta, às 19h30, ao vivo.', kicker: 'A PERGUNTA',
    titulo: 'Segue igual <span>ou muda tudo?</span>', botao: 'VER OS DETALHES DA REUNIÃO',
    corpo: [
      '%FIRSTNAME%, presta atenção nesta pergunta.',
      'Se a Holding de 3 células não se conecta mais ao Sistema, o que acontece com a estrutura que você já entregou ao seu cliente?',
      'Tem quem vá dizer que nada muda. Tem quem vá querer refazer tudo.',
      'Eu não vou responder aqui. Você vai ver na quarta-feira, 21/10, às 19h30 (horário de Brasília).',
      'A base que você construiu continua valendo, por mais que o modelo tenha evoluído. É sobre isso que eu quero conversar com você.',
      'Clique no botão abaixo e veja os detalhes da reunião:',
    ],
    ps: JA },
  { id: 'hm21_e3_ter-20h', link: LINK.ex, pre: 'Quarta, 21/10, às 19h30 (horário de Brasília).', kicker: 'AMANHÃ, 19H30',
    titulo: 'Antes que o seu cliente <span>pergunte.</span>', botao: 'GARANTIR MEU LUGAR AMANHÃ',
    corpo: [
      '%FIRSTNAME%,',
      'O seu cliente vai ouvir falar dessa mudança. É melhor que ouça de você, e que você já saiba responder.',
      'Amanhã, quarta-feira, 21/10, às 19h30 (horário de Brasília), eu mostro o que mudou na Holding de 3 células. Vem comigo.',
    ],
    ps: JA },
  // Bases novas (20/10): mesma notícia, outra forma de falar. Assunto com a notícia: no E1R, 17% de quem abriu clicou.
  { id: 'atm_ace_e1_ter-18h30', link: LINK.acelera, sub: 'AOS PARTICIPANTES DO ACELERA HOLDING', rodape: 'participou do Acelera Holding',
    pre: 'Na quarta, 21/10, às 19h30, eu mostro ao vivo.', kicker: 'O QUE MUDOU',
    titulo: 'A Holding de 3 células <span>mudou.</span>', botao: 'QUERO ENTENDER O QUE MUDOU',
    corpo: [
      '%FIRSTNAME%, olha só.',
      'Você entrou no Acelera para estruturar holding do jeito que a gente faz no escritório. Então quero que você saiba por mim: a Holding de 3 células passou a ser montada sem conexão do Sistema.',
      'Isso muda a forma de estruturar as próximas. Por quê? Não vou responder por e-mail.',
      'Na quarta-feira, 21/10, às 19h30 (horário de Brasília), eu explico ao vivo.',
      'Clique no botão abaixo e veja os detalhes da reunião:',
    ],
    ps: 'E me responda este e-mail com uma linha: quantas holdings você já estruturou até hoje? Eu leio as respostas.' },
  { id: 'atm_pre_e1_ter-18h30', link: LINK.pre, sub: 'PARA QUEM CONHECEU O HOLDING MASTERS', rodape: 'se cadastrou no Holding Masters',
    pre: 'Na quarta, 21/10, às 19h30, eu mostro ao vivo.', kicker: 'O QUE MUDOU',
    titulo: 'A Holding de 3 células <span>mudou.</span>', botao: 'QUERO VER O QUE MUDOU',
    corpo: [
      '%FIRSTNAME%, olha só.',
      'Você chegou a olhar o Holding Masters de perto. Por isso quero que você saiba antes: a Holding de 3 células, o método que eu ensino, passou a ser montada sem conexão do Sistema.',
      'Quem estrutura holding pelo modelo antigo vai precisar entender essa mudança. Por quê? Não vou responder por e-mail.',
      'Na quarta-feira, 21/10, às 19h30 (horário de Brasília), eu mostro ao vivo o que mudou.',
      'Clique no botão abaixo e veja os detalhes da reunião:',
    ],
    ps: 'E me responda com uma linha: você já estruturou alguma holding? Eu leio as respostas.' },
  // 21/10: o dia da live, as 3 bases, cada uma com o seu link. Sem a palavra "lembrete".
  // Desde 13h de 21/10: nada de "Holding Masters" nas peças (pedido do Marcos Paulo).
  ...[['hm21', 'e4', LINK.ex, { sub: 'REUNIÃO AO VIVO · HOLDING DE 3 CÉLULAS', rodape: 'já estudou holding com o Prof. Marcio' }, 'Você já estruturou holding com método.'],
      ['atm_ace', 'e2', LINK.acelera, { sub: 'AOS PARTICIPANTES DO ACELERA HOLDING', rodape: 'participou do Acelera Holding' }, 'Você entrou no Acelera para estruturar holding do jeito que a gente faz no escritório.'],
      ['atm_pre', 'e2', LINK.pre, { sub: 'REUNIÃO AO VIVO · HOLDING DE 3 CÉLULAS', rodape: 'se cadastrou para estudar holding com o Prof. Marcio' }, 'Você chegou a olhar de perto o método da Holding de 3 células.'],
  ].flatMap(([b, n, l, extra, quem]) => {
    const k = +n.slice(1);
    return [
      { id: `${b}_e${k}_qua-10h`, link: l, ...extra, pre: 'Hoje, 21/10, às 19h30 (horário de Brasília).', kicker: 'É HOJE, 19H30',
        titulo: 'É hoje. <span>19h30, ao vivo.</span>', botao: 'GARANTIR MEU LUGAR HOJE',
        corpo: ['%FIRSTNAME%,', quem,
          'Hoje, quarta-feira, 21/10, às 19h30 (horário de Brasília), eu mostro ao vivo o que mudou na Holding de 3 células e o que isso muda na forma de estruturar as próximas.',
          'Clique no botão abaixo e garanta o seu lugar:'], ps: JA },
      { id: `${b}_e${k + 1}_qua-14h`, link: l, ...extra, pre: 'Hoje, às 19h30. O acesso está na página.', kicker: 'HOJE, 19H30',
        titulo: 'Faltam poucas horas <span>para a reunião.</span>', botao: 'VER O ACESSO À REUNIÃO',
        corpo: ['%FIRSTNAME%,',
          'A reunião sobre a Holding de 3 células começa hoje, às 19h30 (horário de Brasília).',
          'Eu vou mostrar o que mudou, por que mudou e como fica o trabalho com os seus clientes daqui para frente.',
          'O acesso está na página do botão abaixo:'], ps: JA },
      { id: `${b}_e${k + 2}_qua-18h30`, link: l, ...extra, pre: 'Às 19h30 eu entro ao vivo.', kicker: 'FALTA 1 HORA',
        titulo: 'Daqui a 1 hora <span>eu entro ao vivo.</span>', botao: 'QUERO PARTICIPAR',
        corpo: ['%FIRSTNAME%,',
          'Às 19h30 (horário de Brasília) começa a reunião sobre a atualização da Holding de 3 células.',
          'Separe esse horário. Clique no botão abaixo para participar:'], ps: JA },
      { id: `${b}_e${k + 3}_qua-19h30`, link: l, ...extra, pre: 'Começou agora. Ainda dá tempo de entrar.', kicker: 'AO VIVO AGORA',
        titulo: 'Começou. <span>Ainda dá tempo.</span>', botao: 'ENTRAR AGORA',
        corpo: ['%FIRSTNAME%,',
          'A reunião sobre a Holding de 3 células começou agora.',
          'Clique no botão abaixo e entre:'], ps: '' },
    ];
  }),
];

const p = t => `<tr><td style="padding:0 0 18px 0;font-family:Arial,Helvetica,sans-serif;font-size:17px;line-height:1.6;color:#1B1E23">${t}</td></tr>`;

const html = e => `<!doctype html>
<html lang="pt-BR"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>${e.kicker}</title></head>
<body style="margin:0;padding:0;background:#FFFFFF">
<div style="display:none;max-height:0;overflow:hidden;opacity:0">${e.pre}</div>
<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" style="background:#FFFFFF">
<tr><td align="center" style="padding:0">
<table role="presentation" width="600" cellpadding="0" cellspacing="0" border="0" style="width:100%;max-width:600px;background:#FFFFFF">
<tr><td style="height:6px;background:#E8700A;font-size:0;line-height:0">&nbsp;</td></tr>
<tr><td style="padding:32px 32px 8px 32px;font-family:Arial,Helvetica,sans-serif">
  <div style="font-size:15px;font-weight:bold;color:#1B1E23">Prof. Marcio Carvalho de Sá</div>
  <div style="font-size:12px;letter-spacing:2px;color:#6B7079;margin-top:4px">${e.sub || 'AOS EX-ALUNOS DO HOLDING MASTERS'}</div>
</td></tr>
<tr><td style="padding:24px 32px 0 32px;font-family:Arial,Helvetica,sans-serif">
  <div style="font-size:13px;font-weight:bold;letter-spacing:3px;color:#E8700A">${e.kicker}</div>
  <div style="font-family:Georgia,'Times New Roman',serif;font-size:34px;line-height:1.15;font-weight:bold;color:#1B1E23;margin-top:10px">${e.titulo.replace('<span>', '<span style="color:#E8700A;display:block">')}</div>
</td></tr>
<tr><td style="padding:28px 32px 0 32px">
<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0">
${e.corpo.map(p).join('\n')}
</table></td></tr>
<tr><td style="padding:6px 32px 8px 32px;font-family:Arial,Helvetica,sans-serif">
  <table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" style="border:1px solid #E3E0DA;border-radius:10px">
  <tr><td style="padding:14px 18px;font-size:14px;color:#6B7079;letter-spacing:1px">QUANDO</td>
      <td style="padding:14px 18px;font-size:16px;font-weight:bold;color:#1B1E23" align="right">Quarta, 21/10 · 19h30 · horário de Brasília</td></tr>
  </table>
</td></tr>
<tr><td align="center" style="padding:26px 32px 10px 32px">
  <table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0">
  <tr><td align="center" bgcolor="#E8700A" style="border-radius:12px;background:#E8700A;box-shadow:0 6px 0 #B5560A">
    <a href="${link(e)}" target="_blank" style="display:block;padding:22px 20px;font-family:Arial,Helvetica,sans-serif;font-size:20px;font-weight:bold;letter-spacing:1px;color:#FFFFFF;text-decoration:none">${e.botao} &rarr;</a>
  </td></tr></table>
</td></tr>
${e.ps ? `<tr><td style="padding:22px 32px 0 32px"><table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0">${p(e.ps)}</table></td></tr>` : ''}
<tr><td style="padding:14px 32px 0 32px;font-family:Arial,Helvetica,sans-serif;font-size:17px;line-height:1.6;color:#1B1E23">Forte abraço,<br><b>Prof. Marcio</b></td></tr>
<tr><td style="padding:36px 32px 32px 32px;font-family:Arial,Helvetica,sans-serif;font-size:12px;line-height:1.6;color:#9A9EA6;border-top:1px solid #EEEBE6">
  Você recebe este e-mail porque ${e.rodape || 'passou pelo Holding Masters'}. <a href="%UNSUBSCRIBELINK%" style="color:#9A9EA6">Não quero mais receber</a>.
</td></tr>
</table></td></tr></table>
</body></html>
`;

for (const e of emails) {
  fs.writeFileSync(path.join(saida, e.id + '.html'), html(e));
  console.log(e.id + '.html');
}
