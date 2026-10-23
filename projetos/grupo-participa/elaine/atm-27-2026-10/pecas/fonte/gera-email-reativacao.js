// E-mails de 23 a 27/10 do ATM 2 da Dra. Elaine (E1 a E8), no padrão visual do onboarding (gera-email.js).
// Textos: planos/estrategia-23-a-27.md, parte 3. Um botão só, repetido no fim; link curto (UTMs no destino).
// O link da sala (E7-I e E8) entra por argumento quando o Arthur passar: node gera-email-reativacao.js <saida> [link-da-sala]
const fs = require('fs'), path = require('path');
const [saida, SALA] = process.argv.slice(2);
const IMG = 'https://gist.githubusercontent.com/marcospaulo-vss/f22793ba25f3bd9b0c353f39130e44ac/raw/';
const RTV = 'https://o.guardioesdolegado.com.br/atm1-rtv-email';
const M3 = 'https://o.guardioesdolegado.com.br/atm1-3x3-email';
const utm = u => u; // o encurtador já leva as UTMs do ATM 2 (utm_term reativacao / 3-ao-cubo)

const F = "font-family:'DM Sans',Arial,Helvetica,sans-serif;";
const S = "font-family:Georgia,'Times New Roman',serif;";
const p = t => `<p style="margin:0 0 18px 0;color:#2B2629;font-size:17px;line-height:1.7;${F}">${t}</p>`;
const botao = (href, rotulo) => `
<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" style="margin:8px 0 26px 0;"><tr>
<td align="center" bgcolor="#F07A1A" style="border-radius:14px;background:#F07A1A;box-shadow:0 8px 0 #B9560A;">
<a href="${href}" style="display:block;padding:22px 18px;color:#221F22;font-size:20px;font-weight:700;letter-spacing:1px;text-decoration:none;${F}">${rotulo} &rarr;</a>
</td></tr></table>`;
const BEIJO = 'Um beijo no coração de cada um de vocês. Fiquem com Deus.';

const html = ({ pre, selo, titulo, corpo, href, rotulo, fecho, repete }) => `<!DOCTYPE html>
<html lang="pt-BR"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<link href="https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;700&display=swap" rel="stylesheet">
<title>${selo}</title></head>
<body style="margin:0;padding:0;background-color:#EFE8DF;">
<div style="display:none;font-size:1px;color:#EFE8DF;line-height:1px;max-height:0;max-width:0;opacity:0;overflow:hidden;">${pre}</div>
<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" style="background-color:#EFE8DF;"><tr><td align="center" style="padding:24px 12px;">
<table role="presentation" width="600" cellpadding="0" cellspacing="0" border="0" style="width:600px;max-width:600px;background:#FFFDFA;border-radius:16px;overflow:hidden;">
<tr><td style="background:#F07A1A;height:8px;font-size:0;line-height:0;">&nbsp;</td></tr>
<tr><td style="padding:22px 40px 18px 40px;background:#221F22;">
<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0"><tr>
<td valign="middle"><p style="margin:0;color:#FFFFFF;font-size:19px;font-weight:700;${S}">Dra. Elaine Montenegro</p><p style="margin:2px 0 0 0;color:#F07A1A;font-size:11px;font-weight:700;letter-spacing:3px;${F}">GUARDIÕES DO LEGADO</p></td>
<td width="64" align="right" valign="middle"><img src="${IMG}sem_atm_27_email_avatar.jpg" width="56" height="56" alt="Dra. Elaine Montenegro" style="display:block;width:56px;height:56px;border-radius:50%;border:2px solid #F07A1A;"></td>
</tr></table></td></tr>
<tr><td style="padding:30px 40px 8px 40px;">
<p style="margin:0 0 6px 0;color:#F07A1A;font-size:13px;font-weight:700;letter-spacing:3px;${F}">${selo}</p>
<h1 style="margin:0 0 24px 0;color:#221F22;font-size:30px;line-height:1.25;font-weight:700;${S}">${titulo}</h1>
${corpo.map(p).join('\n')}
${botao(href, rotulo)}
${(fecho || []).map(p).join('\n')}
<p style="margin:0 0 4px 0;color:#2B2629;font-size:17px;line-height:1.7;${F}">${BEIJO}</p>
<p style="margin:0 0 24px 0;color:#221F22;font-size:18px;font-weight:700;${S}">Dra. Elaine Montenegro</p>
${repete ? botao(href, rotulo) : ''}
</td></tr>
<tr><td align="center" style="padding:18px 40px 28px 40px;border-top:1px solid #EFE8DF;">
<p style="margin:0 0 6px 0;color:#8C8279;font-size:12px;line-height:1.6;${F}">CSM Estruturação Patrimonial da Família</p>
<p style="margin:0 0 6px 0;color:#8C8279;font-size:12px;line-height:1.6;${F}">%SENDER-INFO-SINGLELINE%</p>
<p style="margin:0;color:#8C8279;font-size:12px;line-height:1.6;${F}">Você recebe este e-mail porque participou do Seminário de Estruturação Patrimonial da Família. <a href="%UNSUBSCRIBELINK%" style="color:#8C8279;text-decoration:underline;">Não quero mais receber</a>.</p>
</td></tr>
</table></td></tr></table>
</body></html>`;

const Q = 'QUERO PARTICIPAR DA REUNIÃO';
const quando = 'Na terça-feira, 27/10, às 19h30 (horário de Brasília)';
const emails = {
  e1: { pre: 'Terça, 27/10, às 19h30, eu faço uma reunião fechada. Antes, quero te lembrar de uma história.', selo: 'CAPÍTULO 1', titulo: 'Lembra do Rafael?', href: utm(RTV, 'e1'), rotulo: Q, repete: true,
    corpo: ['%FIRSTNAME%, aqui é a Dra. Elaine Montenegro.', 'Talvez você se lembre de mim do Seminário de Estruturação Patrimonial da Família. Talvez não lembre de tudo. Mas eu aposto que você lembra do Rafael.', 'O Rafael herdou dos pais um apartamento na Barra da Tijuca. Um imóvel quitado, construído com uma vida inteira de trabalho. Quando os pais faleceram, começou o inventário: imposto, cartório, advogado, certidões, demora. E uma conta que ninguém tinha feito: para pagar tudo isso, a família precisou de um dinheiro que não tinha.', 'No fim, o Rafael perdeu <strong>quase metade</strong> do que os pais construíram. Não por briga, não por erro dele. Por falta de organização.', 'Eu sempre digo: <em>o patrimônio não destrói as famílias. O que destrói é a falta de organização.</em>', `${quando}, eu faço uma reunião fechada pelo Zoom com os Guardiões do Legado, para mostrar uma nova oportunidade de proteger o patrimônio da sua família.`],
    fecho: ['É gratuita e é uma noite só. Amanhã eu te conto uma coisa que eu não contei no Seminário.'] },
  e2: { pre: 'E não é privilégio de quem tem muito.', selo: 'CAPÍTULO 2', titulo: 'O que eu não contei no Seminário', href: utm(RTV, 'e2'), rotulo: Q, repete: true,
    corpo: ['%FIRSTNAME%, ontem eu te lembrei do Rafael. Hoje eu quero te contar o que eu não contei no Seminário.', 'Odebrecht. Antônio Ermírio de Moraes. Roberto Marinho. Samuel Klein. Essas famílias têm uma coisa em comum: os herdeiros não passaram por inventário.', 'Não foi sorte. As grandes famílias não transferem o patrimônio. Elas transferem <strong>o acesso ao patrimônio</strong>, e organizam isso em vida, com a chave na mão de quem construiu.', 'E aqui está o ponto: isso não é privilégio de quem tem muito. Quem tem pouco é justamente quem não pode perder nada.', `${quando}, na minha reunião fechada pelo Zoom, eu mostro, sem juridiquês, uma nova oportunidade para fazer isso pela sua família.`],
    fecho: ['Amanhã eu te conto por que isso ficou urgente agora.'] },
  e3: { pre: 'Terça, às 19h30, eu mostro o que dá para fazer agora.', selo: 'CAPÍTULO 3', titulo: 'O relógio que começou a correr', href: utm(RTV, 'e3'), rotulo: Q, repete: true,
    corpo: ['%FIRSTNAME%, eu prometi te contar por que isso ficou urgente.', 'A reforma tributária mudou a regra do imposto sobre a herança. O ITCMD vai deixar de ser fixo e passar a ser progressivo, e a alíquota máxima pode sair de 8% para <strong>até 21%</strong>.', 'Política muda, governo muda, mas existe uma coisa que não muda: a necessidade de arrecadação. E a herança virou o lugar onde essa conta vai ser cobrada.', '<em>A briga da família desperta. O imposto marca a hora.</em>', `${quando}, pelo Zoom, eu mostro o que dá para fazer agora, enquanto a regra antiga ainda vale.`] },
  e4: { pre: 'A minha reunião fechada com os Guardiões do Legado é amanhã, pelo Zoom.', selo: 'É AMANHÃ', titulo: 'Amanhã, às 19h30', href: utm(M3, 'e4'), rotulo: Q, repete: true,
    corpo: ['%FIRSTNAME%, é amanhã. Terça-feira, 27/10, às 19h30 (horário de Brasília), pelo Zoom, eu abro a minha reunião fechada com os Guardiões do Legado.', 'Nesses últimos dias eu te contei a história do Rafael, o que as grandes famílias fazem e por que a reforma mudou a hora de agir. Amanhã eu junto tudo e te mostro, sem juridiquês, uma nova oportunidade para proteger o patrimônio da sua família.'],
    fecho: ['O link chega só para quem se inscreve.'] },
  e5: { pre: 'A reunião fechada com os Guardiões do Legado é hoje, pelo Zoom.', selo: 'É HOJE', titulo: 'É hoje, às 19h30', href: utm(M3, 'e5'), rotulo: Q,
    corpo: ['%FIRSTNAME%, é hoje. Às 19h30 (horário de Brasília), pelo Zoom.', 'Você faria uma cirurgia sem diagnóstico? Então não organize o patrimônio da sua família sem antes entender o que está em jogo. É isso que eu vou te mostrar hoje.'] },
  e6: { pre: 'Uma hora hoje à noite, das 19h30 às 20h30.', selo: 'HOJE, 19H30', titulo: 'O que eu faria no seu lugar', href: utm(M3, 'e6'), rotulo: Q,
    corpo: ['%FIRSTNAME%, se eu estivesse no seu lugar, separaria uma hora hoje, das 19h30 às 20h30 (horário de Brasília).', '"Depois eu vejo" foi o que a família do Rafael disse durante anos. A conta chegou antes do depois.'] },
  e7n: { pre: 'Às 19h30 eu abro a sala.', selo: 'FALTA 1 HORA', titulo: 'Falta 1 hora', href: utm(M3, 'e7n'), rotulo: Q,
    corpo: ['%FIRSTNAME%, daqui a uma hora eu começo a Reunião com os Guardiões do Legado. Ainda dá tempo de se inscrever e receber o acesso.'] },
};
if (SALA) {
  emails.e7i = { pre: 'Às 19h30 eu abro a sala.', selo: 'FALTA 1 HORA', titulo: 'Falta 1 hora', href: SALA, rotulo: 'ENTRAR NA SALA',
    corpo: ['%FIRSTNAME%, daqui a uma hora eu começo a Reunião com os Guardiões do Legado. O seu acesso está aqui embaixo. Chegue uns minutinhos antes.'] };
  emails.e8 = { pre: 'Entre agora, a sala está aberta.', selo: 'AO VIVO', titulo: 'Comecei', href: SALA, rotulo: 'ENTRAR AGORA',
    corpo: ['%FIRSTNAME%, já comecei. Entre agora.'] };
}

fs.mkdirSync(saida, { recursive: true });
for (const [k, e] of Object.entries(emails)) {
  fs.writeFileSync(path.join(saida, `${k}.html`), html(e));
  console.log(`${k}.html`);
}
