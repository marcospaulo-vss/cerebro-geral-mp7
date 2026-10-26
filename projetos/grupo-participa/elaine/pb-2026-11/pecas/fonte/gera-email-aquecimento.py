"""HTMLs dos e-mails do dia 26/10 (Live 1) do aquecimento do PB, um por público e botão.
E1 agenda: fora do grupo MQL e GERAL (botão = grupo de cada um) e no grupo (botão = live). E2 falta 1 hora e E3 ao vivo: todos (botão = live).
Uso: python3 -I gera-email-aquecimento.py <pasta-de-saida>"""
import os, sys
out = sys.argv[1]; os.makedirs(out, exist_ok=True)
GIST = 'https://gist.githubusercontent.com/marcospaulo-vss/e09793edc0d59dcf45f504d949a8b8b7/raw/'
LIVE = 'https://www.youtube.com/watch?v=ZqeIRZK-GQI'
TEMA = 'Como a reeleição do presidente Lula vai afetar o patrimônio da sua família?'
F = "font-family:Arial,Helvetica,sans-serif;"
P = f'margin:0 0 18px 0;color:#2B2629;font-size:17px;line-height:1.7;{F}'

def botao(url, txt):
    return f'''<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" style="margin:8px 0 26px 0;"><tr>
<td align="center" bgcolor="#EF7D00" style="border-radius:12px;background:#EF7D00;">
<a href="{url}" style="display:block;padding:20px 18px;color:#FFFFFF;font-size:19px;font-weight:700;letter-spacing:1px;text-decoration:none;{F}">{txt} &rarr;</a>
</td></tr></table>'''

def email(titulo, pre, img, rotulo, h1, corpo):
    return f'''<!DOCTYPE html>
<html lang="pt-BR"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{titulo}</title></head>
<body style="margin:0;padding:0;background-color:#EFE8DF;">
<div style="display:none;font-size:1px;color:#EFE8DF;line-height:1px;max-height:0;max-width:0;opacity:0;overflow:hidden;">{pre}</div>
<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" style="background-color:#EFE8DF;"><tr><td align="center" style="padding:24px 12px;">
<table role="presentation" width="600" cellpadding="0" cellspacing="0" border="0" style="width:600px;max-width:600px;background:#FFFDFA;border-radius:16px;overflow:hidden;">
<tr><td style="background:#121110;padding:20px 40px;"><p style="margin:0;color:#FFFFFF;font-size:22px;font-family:Georgia,'Times New Roman',serif;">Patrimônio <i>Brasil</i><span style="color:#EF7D00;">.</span></p>
<p style="margin:4px 0 0 0;color:#EF7D00;font-size:11px;font-weight:700;letter-spacing:3px;{F}">SEMANA DE AQUECIMENTO · LIVES NO YOUTUBE</p></td></tr>
<tr><td style="padding:0;"><img src="{GIST}{img}" width="600" alt="{rotulo}" style="display:block;width:100%;max-width:600px;height:auto;border:0;"></td></tr>
<tr><td style="padding:30px 40px 8px 40px;">
<p style="margin:0 0 6px 0;color:#EF7D00;font-size:13px;font-weight:700;letter-spacing:3px;{F}">{rotulo}</p>
<h1 style="margin:0 0 24px 0;color:#121110;font-size:28px;line-height:1.25;font-weight:700;font-family:Georgia,'Times New Roman',serif;">{h1}</h1>
{corpo}
<p style="margin:0 0 24px 0;color:#121110;font-size:18px;font-weight:700;font-family:Georgia,'Times New Roman',serif;">Elaine Montenegro</p>
</td></tr>
<tr><td align="center" style="padding:18px 40px 28px 40px;border-top:1px solid #EFE8DF;">
<p style="margin:0 0 6px 0;color:#8C8279;font-size:12px;line-height:1.6;{F}">Seminário Patrimônio Brasil · 9, 10 e 11 de novembro, às 19h30</p>
<p style="margin:0 0 6px 0;color:#8C8279;font-size:12px;line-height:1.6;{F}">%SENDER-INFO-SINGLELINE%</p>
<p style="margin:0;color:#8C8279;font-size:12px;line-height:1.6;{F}">Você recebe este e-mail porque se inscreveu no Seminário Patrimônio Brasil. <a href="%UNSUBSCRIBELINK%" style="color:#8C8279;text-decoration:underline;">Não quero mais receber</a>.</p>
</td></tr></table></td></tr></table>
</body></html>'''

agenda = f'''<p style="{P}">Olá, %FIRSTNAME%,</p>
<p style="{P}">Aqui é a Elaine Montenegro.</p>
<p style="{P}">Antes das três noites do Seminário Patrimônio Brasil, em 9, 10 e 11 de novembro, vão acontecer 4 lives no YouTube, em formato de jornal, sempre às 19h30 (horário de Brasília):</p>
<p style="{P}"><b>Segunda, 26/10 (hoje):</b> {TEMA}<br><b>Quarta, 28/10:</b> Como falar de herança com a família sem virar briga?<br><b>Segunda, 02/11:</b> Testamento, doação ou seguro de vida evitam o inventário?<br><b>Quarta, 04/11:</b> Como a reforma tributária muda o imposto que seus filhos vão pagar?</p>
<p style="{P}">Hoje, eu e outros especialistas dos Diamantes Vermelhos vamos mostrar o que a reeleição do presidente Lula muda, e o que não muda, no patrimônio da sua família. Sem torcida política: só as regras de herança, impostos e inventário.</p>
{{botao}}
<p style="{P}">Até as 19h30.</p>'''

umahora = f'''<p style="{P}">%FIRSTNAME%, daqui a 1 hora começa a primeira live da semana do Patrimônio Brasil.</p>
<p style="{P}"><b>Hoje, às 19h30 (horário de Brasília):</b> {TEMA}</p>
<p style="{P}">Você vai entender o que muda e o que não muda com a reeleição do presidente Lula, e as três contas que o inventário cobra de uma família: dinheiro, tempo e briga.</p>
{botao(LIVE, 'ASSISTIR À LIVE')}
<p style="{P}">Te vejo lá.</p>'''

aovivo = f'''<p style="{P}">%FIRSTNAME%, começou. Estou ao vivo agora no YouTube.</p>
<p style="{P}"><b>Tema de hoje:</b> {TEMA}</p>
<p style="{P}">Entre agora para acompanhar desde o início o que muda, e o que não muda, no patrimônio da sua família.</p>
{botao(LIVE, 'ENTRAR NA LIVE AGORA')}
<p style="{P}">Se o botão não abrir, copie este link: {LIVE}</p>'''

pre1 = '4 lives no YouTube antes do seminário. A primeira é hoje, às 19h30.'
pecas = {
 'e1_grupo_mql': email('Agenda das lives', pre1, 'pb_aq_agenda_escura_live1.jpg', 'AGENDA DAS LIVES', 'A primeira live é hoje, às 19h30', agenda.replace('{botao}', botao('https://sndflw.com/i/patrimonio-brasil', 'QUERO ASSISTIR'))),
 'e1_grupo_geral': email('Agenda das lives', pre1, 'pb_aq_agenda_escura_live1.jpg', 'AGENDA DAS LIVES', 'A primeira live é hoje, às 19h30', agenda.replace('{botao}', botao('https://sndflw.com/i/leLpKuo5JJnax63biG07', 'QUERO ASSISTIR'))),
 'e1_live': email('Agenda das lives', pre1, 'pb_aq_agenda_escura_live1.jpg', 'AGENDA DAS LIVES', 'A primeira live é hoje, às 19h30', agenda.replace('{botao}', botao(LIVE, 'ASSISTIR À LIVE DE HOJE'))),
 'e3_aovivo': email('Ao vivo agora', 'Começou: a live de hoje já está no ar.', 'pb_aq_live1_aovivo.jpg', 'AO VIVO AGORA', 'Começou: estamos ao vivo', aovivo),
 'e2_1hora': email('Falta 1 hora', 'Às 19h30, ao vivo no YouTube.', 'pb_aq_live1_1hora.jpg', 'FALTA 1 HORA', 'Às 19h30, ao vivo no YouTube', umahora),
}
for nome, html in pecas.items():
    open(os.path.join(out, nome + '.html'), 'w').write(html); print(nome)
