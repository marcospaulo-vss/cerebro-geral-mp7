// E-mails HTML da régua HM21 para colar no ActiveCampaign (editor de código).
// Fundo branco, texto escuro, botão laranja grande para o site. Uso: node gera-emails.js <pasta-de-saida>
const fs = require('fs'), path = require('path');
const saida = process.argv[2];
fs.mkdirSync(saida, { recursive: true });

const SITE = 'https://o.holdingtotal.com.br/infobip21';
const emails = [
  { id: 'hm21_e1_seg-20h30', pre: 'Eu explico ao vivo, só para quem passou pelo Holding Masters', kicker: 'O QUE MUDOU',
    titulo: 'A Holding de 3 células <span>saiu do Sistema.</span>', botao: 'QUERO ENTENDER O QUE MUDOU',
    corpo: [
      '%FIRSTNAME%, olha só.',
      'Você passou pelo Holding Masters. Eu sei que você estruturou holding com método.',
      'Por isso quero que você saiba por mim: a Holding de 3 células passou a ser montada sem conexão do Sistema.',
      'Por quê? Não vou responder por e-mail. Na quarta-feira, 21/10, às 19h30 (horário de Brasília), eu explico ao vivo.',
      'Clique no botão abaixo e veja os detalhes da reunião:',
    ],
    ps: 'E me responda este e-mail com uma linha: quantas holdings você já estruturou no modelo anterior? Eu leio as respostas.' },
  { id: 'hm21_e2_ter-09h', pre: 'Eu não vou responder aqui', kicker: 'A PERGUNTA',
    titulo: 'Segue igual <span>ou muda tudo?</span>', botao: 'VER OS DETALHES DA REUNIÃO',
    corpo: [
      '%FIRSTNAME%, presta atenção nesta pergunta.',
      'Se a Holding de 3 células não se conecta mais ao Sistema, o que acontece com a estrutura que você já entregou ao seu cliente?',
      'Tem quem vá dizer que nada muda. Tem quem vá querer refazer tudo.',
      'Eu não vou responder aqui. Você vai ver na quarta-feira, 21/10, às 19h30 (horário de Brasília).',
      'A base que você construiu continua valendo, por mais que o modelo tenha evoluído. É sobre isso que eu quero conversar com você.',
    ] },
  { id: 'hm21_e3_ter-17h', pre: 'Uma história curta, e o meu convite de amanhã', kicker: 'AMANHÃ, 19H30',
    titulo: 'Antes que o seu cliente <span>pergunte.</span>', botao: 'GARANTIR MEU LUGAR AMANHÃ',
    corpo: [
      '%FIRSTNAME%,',
      '[CASO REAL: 3 a 4 linhas contadas pelo Marcio. Se não vier, apagar esta linha e manter a de baixo.]',
      'O seu cliente vai ouvir falar dessa mudança. É melhor que ouça de você, e que você já saiba responder.',
      'Amanhã, quarta-feira, 21/10, às 19h30 (horário de Brasília), eu mostro o que mudou na Holding de 3 células. Vem comigo.',
    ] },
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
  <div style="font-size:12px;letter-spacing:2px;color:#6B7079;margin-top:4px">AOS EX-ALUNOS DO HOLDING MASTERS</div>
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
    <a href="${SITE}" target="_blank" style="display:block;padding:22px 20px;font-family:Arial,Helvetica,sans-serif;font-size:20px;font-weight:bold;letter-spacing:1px;color:#FFFFFF;text-decoration:none">${e.botao} &rarr;</a>
  </td></tr></table>
</td></tr>
${e.ps ? `<tr><td style="padding:22px 32px 0 32px"><table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0">${p(e.ps)}</table></td></tr>` : ''}
<tr><td style="padding:14px 32px 0 32px;font-family:Arial,Helvetica,sans-serif;font-size:17px;line-height:1.6;color:#1B1E23">Forte abraço,<br><b>Prof. Marcio</b></td></tr>
<tr><td style="padding:36px 32px 32px 32px;font-family:Arial,Helvetica,sans-serif;font-size:12px;line-height:1.6;color:#9A9EA6;border-top:1px solid #EEEBE6">
  Você recebe este e-mail porque passou pelo Holding Masters. <a href="%UNSUBSCRIBELINK%" style="color:#9A9EA6">Não quero mais receber</a>.
</td></tr>
</table></td></tr></table>
</body></html>
`;

for (const e of emails) {
  fs.writeFileSync(path.join(saida, e.id + '.html'), html(e));
  console.log(e.id + '.html');
}
