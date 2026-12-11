import html, os
W = os.path.expanduser('~/.local/share/sem07-mql')
P = 'margin:0 0 18px;color:#222222;font-size:17px;line-height:1.65;font-family:Poppins,Arial,Helvetica,sans-serif;'
def e(t): return html.escape(t).encode('ascii', 'xmlcharrefreplace').decode()
REF = 'A reforma tributária mudou as regras do imposto sobre a herança, e esse ponto ficou pendente para você. Muita família só descobre quanto custa passar o patrimônio adiante quando já precisa pagar. A conta junta o imposto sobre a herança, os honorários e as custas do inventário, e o total costuma surpreender. Quem conhece esse número com tempo decide com calma.'
CTA1 = 'Você consegue saber quanto custa hoje passar o seu patrimônio para a sua família em 4 itens na Calculadora: estado, patrimônio, imóveis e herdeiros. Leva menos de 1 minuto, o resultado sai na hora, e ela também mostra o que a reforma muda no seu estado.'
CTA2 = 'Ao usá-la, você já fica inscrito no Seminário de Estruturação Patrimonial: 07, 08 e 09/12, sempre às 19h30, ao vivo no YouTube e gratuito. Os encontros acontecem só ao vivo. Se puder, assista com quem você ama.'
def p(t): return f'<p style="{P}">{t}</p>'
btn = ('<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" style="margin:12px 0 28px;border-collapse:separate;"><tr>'
 '<td align="center" bgcolor="#F2690D" style="background-color:#F2690D;background-image:linear-gradient(180deg,#FE8A2E 0%,#F2690D 100%);border-radius:60px 0 0 60px;"><a href="%MQL_LINK%" style="display:block;text-decoration:none;font-family:Poppins,Arial,Helvetica,sans-serif;padding:26px 10px 26px 26px;color:#ffffff;font-size:19px;line-height:1.25;font-weight:800;">CALCULAR AGORA</a></td>'
 '<td width="78" align="center" bgcolor="#221F22" style="background:#221F22;border-radius:0 60px 60px 0;"><a href="%MQL_LINK%" style="display:block;text-decoration:none;font-family:Poppins,Arial,Helvetica,sans-serif;padding:24px 6px;color:#FE8A2E;font-size:26px;line-height:1.2;font-weight:800;">&#10140;</a></td></tr></table>')
corpo = (p('%MQL_SAUDACAO%') + p('%MQL_ABERTURA%') + p(e(REF)) + p('%MQL_IMOVEIS%') + p('%MQL_HERDEIROS%') + p('%MQL_OBJETIVO%') + p(e(CTA1)) + btn + p(e(CTA2)))
fecho = ('<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" style="margin:6px 0 0;"><tr><td style="border-left:4px solid #F2690D;padding:2px 0 2px 16px;">'
 f'<p style="margin:0;color:#222222;font-size:17px;line-height:1.65;font-family:Poppins,Arial,Helvetica,sans-serif;">{e("Um beijo no coração,")}<br><strong>Dra. Elaine Montenegro</strong></p></td></tr></table>')
H = ('<!DOCTYPE html><html lang="pt-BR"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Calculadora</title>'
 "<style>@import url('https://fonts.googleapis.com/css2?family=Poppins:wght@400;700;800&display=swap');</style></head>"
 '<body style="margin:0;padding:0;background:#ffffff;"><div style="display:none;max-height:0;overflow:hidden;opacity:0;">4 itens na Calculadora, menos de 1 minuto. O resultado sai na hora.</div>'
 '<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" style="background:#ffffff;"><tr><td align="center" style="padding:0 18px 28px;">'
 '<table role="presentation" width="560" cellpadding="0" cellspacing="0" border="0" style="max-width:560px;width:100%;">'
 '<tr><td style="height:6px;line-height:6px;font-size:1px;background:#F2690D;border-radius:0 0 6px 6px;" bgcolor="#F2690D">&nbsp;</td></tr>'
 '<tr><td align="left" style="padding:26px 0 24px;"><img src="https://gist.githubusercontent.com/marcospaulo-vss/3312c56862fb4a2408f438a48d522eb0/raw/sem_07_logo_oficial.png" width="210" alt="Seminário de Estruturação Patrimonial" style="display:block;width:210px;height:auto;border:0;"></td></tr>'
 f'<tr><td>{corpo}{fecho}</td></tr>'
 '<tr><td style="padding-top:28px;"><p style="margin:0;color:#888888;font-size:12px;line-height:1.6;font-family:Arial,Helvetica,sans-serif;">Voc&ecirc; recebe este e-mail porque se inscreveu em um Semin&aacute;rio ou live da Dra. Elaine Montenegro. <a href="%UNSUBSCRIBELINK%" style="color:#888888;">Descadastrar</a><br>%SENDER-INFO-SINGLELINE%</p></td></tr>'
 '</table></td></tr></table></body></html>')
open(f'{W}/email_mql.html', 'w').write(H); print(len(H))
