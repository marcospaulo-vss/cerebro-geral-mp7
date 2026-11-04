"""E-mails da Live 3 (02/11) no layout dos e-mails do aquecimento (cabeçalho escuro, botão laranja), sem arte
(as artes novas não estão no gist), remetente Patrimônio Brasil. Saída: copy/email/html/l3_e5_hoje.html, l3_e6_1hora.html, l3_e6b_aovivo.html
Uso: python3 -I pecas/fonte/gera-email-live3.py"""
import os
YT = 'https://www.youtube.com/watch?v=TdEQuWMrjvM'
NOMES = 'Anthony Sodré, Willian Loro e Bernardete'
F = "font-family:Arial,Helvetica,sans-serif;"
def p(t): return f'<p style="margin:0 0 18px 0;color:#2B2629;font-size:17px;line-height:1.7;{F}">{t}</p>\n'
def ul(itens): return '<ul style="margin:0 0 18px 0;padding-left:22px;color:#2B2629;font-size:17px;line-height:1.7;' + F + '">' + ''.join(f'<li style="margin:0 0 10px 0;">{i}</li>' for i in itens) + '</ul>\n'
def botao(t): return (f'<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" style="margin:8px 0 26px 0;"><tr>'
    f'<td align="center" bgcolor="#EF7D00" style="border-radius:12px;background:#EF7D00;"><a href="{YT}" style="display:block;padding:20px 18px;color:#FFFFFF;font-size:19px;font-weight:700;letter-spacing:1px;text-decoration:none;{F}">{t} &rarr;</a></td></tr></table>\n')
def email(pre, selo, h1, corpo):
    return f'''<!DOCTYPE html>
<html lang="pt-BR"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{h1}</title></head>
<body style="margin:0;padding:0;background-color:#EFE8DF;">
<div style="display:none;font-size:1px;color:#EFE8DF;line-height:1px;max-height:0;max-width:0;opacity:0;overflow:hidden;">{pre}</div>
<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" style="background-color:#EFE8DF;"><tr><td align="center" style="padding:24px 12px;">
<table role="presentation" width="600" cellpadding="0" cellspacing="0" border="0" style="width:600px;max-width:600px;background:#FFFDFA;border-radius:16px;overflow:hidden;">
<tr><td style="background:#121110;padding:20px 40px;"><p style="margin:0;color:#FFFFFF;font-size:22px;font-family:Georgia,'Times New Roman',serif;">Patrimônio <i>Brasil</i><span style="color:#EF7D00;">.</span></p>
<p style="margin:4px 0 0 0;color:#EF7D00;font-size:11px;font-weight:700;letter-spacing:3px;{F}">SEMANA DE AQUECIMENTO · LIVE 3 NO YOUTUBE</p></td></tr>
<tr><td style="padding:30px 40px 8px 40px;">
<p style="margin:0 0 6px 0;color:#EF7D00;font-size:13px;font-weight:700;letter-spacing:3px;{F}">{selo}</p>
<h1 style="margin:0 0 24px 0;color:#121110;font-size:28px;line-height:1.25;font-weight:700;font-family:Georgia,'Times New Roman',serif;">{h1}</h1>
{corpo}<p style="margin:0 0 24px 0;color:#121110;font-size:18px;font-weight:700;font-family:Georgia,'Times New Roman',serif;">Equipe Patrimônio Brasil</p>
</td></tr>
<tr><td align="center" style="padding:18px 40px 28px 40px;border-top:1px solid #EFE8DF;">
<p style="margin:0 0 6px 0;color:#8C8279;font-size:12px;line-height:1.6;{F}">Seminário Patrimônio Brasil · 9, 10 e 11 de novembro, às 19h30</p>
<p style="margin:0 0 6px 0;color:#8C8279;font-size:12px;line-height:1.6;{F}">%SENDER-INFO-SINGLELINE%</p>
<p style="margin:0;color:#8C8279;font-size:12px;line-height:1.6;{F}">Você recebe este e-mail porque se inscreveu no Seminário Patrimônio Brasil. <a href="%UNSUBSCRIBELINK%" style="color:#8C8279;text-decoration:underline;">Não quero mais receber</a>.</p>
</td></tr></table></td></tr></table>
</body></html>'''
TEMA = 'Testamento, doação ou seguro de vida evitam o inventário?'
E = {
'l3_e5_hoje.html': email('Hoje, 19h30, ao vivo: o que cada caminho resolve e o que ele deixa de fora.', 'HOJE · 19H30 · AO VIVO NO YOUTUBE', TEMA,
  p('Olá, %FIRSTNAME%,') + p('Quase toda família que se preocupa com a herança já disse uma destas frases:')
  + p('"Já fiz testamento."<br>"Já doei os imóveis para os filhos."<br>"Tenho seguro de vida, está tudo resolvido."')
  + p('As três são boas decisões. Mas nenhuma delas, sozinha, garante que a família não vai passar pelo inventário.')
  + ul(['<b>O testamento</b> diz quem fica com o quê, mas não dispensa o inventário: ele é cumprido dentro dele.',
        '<b>A doação em vida</b> adianta a herança, mas tem imposto na hora e, feita sem cuidado, volta para a conta na partilha e pode virar briga entre irmãos.',
        '<b>O seguro de vida</b> não entra no inventário, mas resolve só o valor que ele paga. Imóveis, empresa e investimentos continuam esperando a partilha.'])
  + p('E, enquanto o inventário não termina, os bens ficam travados, o imposto precisa ser pago e a família tem que decidir tudo junta, no pior momento.')
  + p(f'Hoje, às 19h30 (horário de Brasília), nós estaremos ao vivo no YouTube com {NOMES} para olhar cada um desses caminhos de perto: o que ele resolve, o que ele deixa de fora e quando faz sentido combinar mais de um.')
  + p('Se você já fez um desses movimentos, ou está pensando em fazer, esta é a live para assistir antes de assinar qualquer papel. E vale chamar quem decide junto com você.')
  + botao('ASSISTIR À LIVE') + p('P.S.: Faltam 7 dias para o Seminário Patrimônio Brasil: 9, 10 e 11 de novembro, às 19h30.')),
'l3_e6_1hora.html': email(f'Às 19h30, ao vivo, com {NOMES}.', 'FALTA 1 HORA · 19H30 · AO VIVO NO YOUTUBE', 'Em 1 hora: o que o testamento não resolve',
  p(f'%FIRSTNAME%, daqui a 1 hora nós estaremos ao vivo no YouTube com {NOMES}.')
  + p(f'<b>19h30 (horário de Brasília):</b> {TEMA}') + p('Na live de hoje, você vai entender:')
  + ul(['por que o testamento não livra a família do inventário;', 'quando a doação em vida protege e quando ela cria problema entre os herdeiros;',
        'o que o seguro de vida resolve e o que ele deixa de fora;', 'como descobrir qual caminho serve para o caso da sua família.'])
  + p('Se você já tomou uma dessas decisões, vale conferir hoje se ela faz o que você imagina.') + botao('ASSISTIR À LIVE')),
'l3_e6b_aovivo.html': email('Estamos ao vivo agora, no YouTube.', 'AO VIVO AGORA', 'Começou: estamos ao vivo',
  p(f'%FIRSTNAME%, começou. Nós estamos ao vivo agora com {NOMES}.') + p(f'<b>Tema:</b> {TEMA}')
  + p('Ainda dá tempo de pegar desde o começo.') + botao('ENTRAR NA LIVE AGORA') + p(f'Se o botão não abrir, copie este link: {YT}')),
}
# Variantes para quem está fora do grupo (pedido do Marcos Paulo, 02/11): botão leva ao grupo do público
GRUPOS = {'mql': 'https://chat.whatsapp.com/FBJ8poehrKW7IRDsFqSh5y', 'geral': 'https://chat.whatsapp.com/If1YbdNAb0WGggURgKzL6m'}
PEND = p('Antes disso, um ponto da sua inscrição: <b>o seu acesso ao grupo de participantes ainda está pendente.</b> É no grupo que os participantes recebem os avisos e os materiais de cada encontro, até as aulas de 9, 10 e 11 de novembro.')
for pub, url in GRUPOS.items():
    for base, novo in (('l3_e5_hoje.html', f'l3_e5_hoje_fora_{pub}.html'), ('l3_e6_1hora.html', f'l3_e6_1hora_fora_{pub}.html')):
        h = E[base].replace(f'href="{YT}"', f'href="{url}"').replace('ASSISTIR À LIVE &rarr;', 'ENTRAR NO GRUPO DE PARTICIPANTES &rarr;')
        alvo = p('Se você já fez um desses movimentos') if 'e5' in base else p('Se você já tomou uma dessas decisões')
        i = h.index(alvo[:120]) if alvo[:120] in h else None
        k = h.index('<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" style="margin:8px 0 26px 0;">')
        h = h[:k] + PEND + h[k:]
        E[novo] = h
d = os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../copy/email/html')
for n, h in E.items():
    open(os.path.join(d, n), 'w').write(h); print(n, len(h))
