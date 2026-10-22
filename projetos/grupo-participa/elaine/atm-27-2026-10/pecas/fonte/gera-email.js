// E-mail de onboarding do ATM 2 da Dra. Elaine, em três versões que só mudam o texto do botão (teste A, B e C).
// Identidade: grafite quente + laranja da página Guardiões do Legado. v3 (22/10): sem foto grande, só a Dra. Elaine num canto do cabeçalho.
// Érico: barra "98% concluída" e "falta só 1 passo"; Ladeira: um pedido só, repetido no botão.
// A base é antiga: o e-mail lembra quem ela é (Seminário, OAB Barra, ~20 anos) antes de pedir a entrada no grupo.
// O clique de cada versão é medido pelo utm_content (botao_a, botao_b, botao_c).
// Uso: node gera-email.js <pasta-de-saida>
const fs = require('fs'), path = require('path');
const [saida] = process.argv.slice(2);
const IMG = 'https://gist.githubusercontent.com/marcospaulo-vss/f22793ba25f3bd9b0c353f39130e44ac/raw/';
const GRUPO = v => `https://sndflw.com/i/sematmout2?utm_source=activecampaign&amp;utm_medium=email&amp;utm_campaign=sem-atm-27-2026-10_onboarding&amp;utm_content=botao_${v}`;

const versoes = {
  a: 'QUERO ENTRAR NO GRUPO AGORA &rarr;',
  b: 'RECEBER O LINK DA REUNI&Atilde;O &rarr;',
  c: 'SIM, QUERO PROTEGER MEU LEGADO &rarr;',
};

const F = "font-family:'DM Sans',Arial,Helvetica,sans-serif;";
const S = "font-family:Georgia,'Times New Roman',serif;";
const p = t => `<p style="margin:0 0 18px 0;color:#2B2629;font-size:17px;line-height:1.7;${F}">${t}</p>`;
const botao = (v, rotulo) => `
<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" style="margin:8px 0 26px 0;"><tr>
<td align="center" bgcolor="#F07A1A" style="border-radius:14px;background:#F07A1A;box-shadow:0 8px 0 #B9560A;">
<a href="${GRUPO(v)}" style="display:block;padding:24px 18px;color:#221F22;font-size:21px;font-weight:700;letter-spacing:1px;text-decoration:none;${F}">${rotulo}</a>
</td></tr></table>`;

const html = (v, rotulo) => `<!DOCTYPE html>
<html lang="pt-BR"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<link href="https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;700&display=swap" rel="stylesheet">
<title>Inscrição confirmada</title></head>
<body style="margin:0;padding:0;background-color:#EFE8DF;">
<div style="display:none;font-size:1px;color:#EFE8DF;line-height:1px;max-height:0;max-width:0;opacity:0;overflow:hidden;">Sou eu, a Dra. Elaine, do Seminário de Estruturação Patrimonial da Família. Falta um passo para terça, 27/10.</div>
<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" style="background-color:#EFE8DF;"><tr><td align="center" style="padding:24px 12px;">
<table role="presentation" width="600" cellpadding="0" cellspacing="0" border="0" style="width:600px;max-width:600px;background:#FFFDFA;border-radius:16px;overflow:hidden;">

<tr><td style="background:#F07A1A;height:8px;font-size:0;line-height:0;">&nbsp;</td></tr>
<tr><td style="padding:22px 40px 18px 40px;background:#221F22;">
<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0"><tr>
<td valign="middle"><p style="margin:0;color:#FFFFFF;font-size:19px;font-weight:700;${S}">Dra. Elaine Montenegro</p><p style="margin:2px 0 0 0;color:#F07A1A;font-size:11px;font-weight:700;letter-spacing:3px;${F}">GUARDIÕES DO LEGADO</p></td>
<td width="64" align="right" valign="middle"><img src="${IMG}sem_atm_27_email_avatar.jpg" width="56" height="56" alt="Dra. Elaine Montenegro" style="display:block;width:56px;height:56px;border-radius:50%;border:2px solid #F07A1A;"></td>
</tr></table></td></tr>
<tr><td style="padding:26px 40px 0 40px;">
<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" style="background:#EFE8DF;border-radius:10px;"><tr><td width="98%" style="background:#F07A1A;border-radius:10px;height:14px;font-size:0;line-height:0;">&nbsp;</td><td width="2%" style="font-size:0;line-height:0;">&nbsp;</td></tr></table>
<p style="margin:10px 0 0 0;color:#8C8279;font-size:14px;${F}">Sua inscrição está <strong style="color:#F07A1A;">98% concluída</strong></p>
</td></tr>

<tr><td style="padding:28px 40px 8px 40px;">
<p style="margin:0 0 6px 0;color:#F07A1A;font-size:13px;font-weight:700;letter-spacing:3px;${F}">REUNIÃO COM OS GUARDIÕES DO LEGADO</p>
<h1 style="margin:0 0 24px 0;color:#221F22;font-size:34px;line-height:1.2;font-weight:700;${S}">Falta só 1 passo:<br><span style="color:#F07A1A;font-style:italic;">entre no grupo.</span></h1>
${p('Olá, %FIRSTNAME%,')}
${p('Aqui é a Dra. Elaine Montenegro. Talvez você se lembre de mim do <strong>Seminário de Estruturação Patrimonial da Família</strong>, quando eu abri a caixa preta do inventário e mostrei por que tantas famílias perdem parte do que construíram a vida inteira.')}
${p('A sua inscrição na minha Reunião com os Guardiões do Legado está registrada. Nessa reunião fechada, eu vou mostrar uma nova oportunidade para proteger o patrimônio da sua família.')}

<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" style="margin:6px 0 24px 0;border:2px solid #E7DDD1;border-radius:12px;"><tr>
<td width="40%" style="padding:14px 16px;border-right:2px solid #E7DDD1;"><span style="display:block;color:#8C8279;font-size:11px;font-weight:700;letter-spacing:2px;${F}">DIA</span><span style="display:block;color:#221F22;font-size:19px;font-weight:700;${S}">Terça, 27/10</span></td>
<td width="30%" style="padding:14px 16px;border-right:2px solid #E7DDD1;"><span style="display:block;color:#8C8279;font-size:11px;font-weight:700;letter-spacing:2px;${F}">HORÁRIO</span><span style="display:block;color:#221F22;font-size:19px;font-weight:700;${S}">19h30</span><span style="display:block;color:#8C8279;font-size:11px;${F}">de Brasília</span></td>
<td width="30%" style="padding:14px 16px;"><span style="display:block;color:#8C8279;font-size:11px;font-weight:700;letter-spacing:2px;${F}">ONDE</span><span style="display:block;color:#221F22;font-size:19px;font-weight:700;${S}">Zoom</span></td>
</tr></table>

${p('<strong>O link de acesso sai pelo grupo oficial no WhatsApp</strong>, um pouco antes de começarmos. É lá, e só lá, que eu libero a entrada. Quem não está no grupo não recebe o link e acaba perdendo.')}
${botao(v, rotulo)}
${p('Só eu e a minha equipe falamos por lá. Não é grupo de conversa, é o seu canal de acesso ao encontro.')}
</td></tr>

<tr><td style="padding:8px 40px 10px 40px;">
<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" style="background:#221F22;border-radius:14px;"><tr>

<td valign="top" style="padding:22px 26px;">
<p style="margin:0 0 6px 0;color:#F07A1A;font-size:12px;font-weight:700;letter-spacing:3px;${F}">PRAZER, EU SOU A</p>
<p style="margin:0 0 8px 0;color:#FFFFFF;font-size:20px;font-weight:700;${S}">Dra. Elaine Montenegro</p>
<p style="margin:0 0 12px 0;color:#E2DAD0;font-size:15px;line-height:1.6;${F}">Sou advogada há quase 20 anos, especialista em estruturação patrimonial da família. Sou vice-presidente da Comissão de Estruturação de Ativos e Negócios da OAB Barra, sócia do escritório Carvalho de Sá &amp; Montenegro e apresento o Seminário de Estruturação Patrimonial da Família.</p>
<p style="margin:0;color:#F6EFE6;font-size:15px;line-height:1.55;font-style:italic;${S}">E eu sempre digo: "o patrimônio não destrói as famílias. O que destrói é a falta de organização."</p>
</td></tr></table>
</td></tr>

<tr><td style="padding:24px 40px 6px 40px;">
${p('Lembra do que eu sempre digo? Amar não é só sentir, é agir. É uma noite só, e vale muito você estar comigo ao vivo.')}
${botao(v, rotulo)}
<p style="margin:0 0 4px 0;color:#2B2629;font-size:17px;line-height:1.7;${F}">Um beijo no coração de cada um de vocês. Fiquem com Deus.</p>
<p style="margin:0 0 30px 0;color:#221F22;font-size:18px;font-weight:700;${S}">Dra. Elaine Montenegro</p>
</td></tr>

<tr><td align="center" style="padding:18px 40px 28px 40px;border-top:1px solid #EFE8DF;">
<p style="margin:0 0 6px 0;color:#8C8279;font-size:12px;line-height:1.6;${F}">CSM Estruturação Patrimonial da Família</p>
<p style="margin:0 0 6px 0;color:#8C8279;font-size:12px;line-height:1.6;${F}">%SENDER-INFO-SINGLELINE%</p>
<p style="margin:0;color:#8C8279;font-size:12px;line-height:1.6;${F}">Você recebe este e-mail porque se inscreveu na minha Reunião com os Guardiões do Legado. <a href="%UNSUBSCRIBELINK%" style="color:#8C8279;text-decoration:underline;">Não quero mais receber</a>.</p>
</td></tr>

</table></td></tr></table>
</body></html>`;

fs.mkdirSync(saida, { recursive: true });
for (const [v, rotulo] of Object.entries(versoes)) {
  const out = path.join(saida, `onboarding_${v}.html`);
  fs.writeFileSync(out, html(v, rotulo));
  console.log(path.basename(out));
}
