"""tipo: script · atualizado: 2026-11-30
Gera os HTMLs do E2 (convite 2, quem não confirmou) e do E3 (confirmados → grupo) a partir do E1 (campanha 4014 do AC).
Uso: python3 -I gera_emails_30_11.py  → grava email_e2.html e email_e3.html nesta pasta. Não envia nada."""
import re, os
D = os.path.dirname(os.path.abspath(__file__))
base = open(os.path.join(D, 'email_e1_base.html')).read()
E1_LINK_RE = r'https://timeholdingbrasil\.com\.br/congresso/\?utm_source=ActiveCampaign[^"]*'
P = lambda s: s  # parágrafos já em HTML-entities simples

def troca(html, velho, novo):
    assert velho in html, velho[:60]
    return html.replace(velho, novo, 1)

P1 = 'Em dezembro, o Time Holding Brasil realiza o 1&ordm; Congresso Online de Estrutura&ccedil;&atilde;o Patrimonial e de Neg&oacute;cios. S&atilde;o tr&ecirc;s dias ao vivo, pelo Zoom: sexta 11, s&aacute;bado 12 e domingo 13 de dezembro.'
P2 = 'Voc&ecirc; recebe este convite porque faz parte do Aurum, da Platina ou da Implementa&ccedil;&atilde;o Assistida. Para quem j&aacute; est&aacute; nesse n&iacute;vel, a taxa de inscri&ccedil;&atilde;o tem isen&ccedil;&atilde;o. O ingresso para o p&uacute;blico tem R$ 997 como valor de refer&ecirc;ncia.'
P4 = 'Ao confirmar, voc&ecirc; entra no grupo do Congresso. &Eacute; l&aacute; que eu aviso os hor&aacute;rios, a grade dos pain&eacute;is e o link da sala.'
P5 = 'Um pedido: a sala do Zoom tem limite de participantes. Confirme se voc&ecirc; vai estar presente. Quem confirma e n&atilde;o aparece ocupa o lugar de um colega.'
TIT = '<title>Seu convite para o 1&ordm; Congresso Online</title>'

# E2 · convite 2
e2 = base
e2 = troca(e2, TIT, '<title>A sua isen&ccedil;&atilde;o no Congresso vale at&eacute; 10/12</title>')
e2 = troca(e2, P1, 'No s&aacute;bado eu te convidei para o 1&ordm; Congresso Online de Estrutura&ccedil;&atilde;o Patrimonial e de Neg&oacute;cios: tr&ecirc;s dias ao vivo, pelo Zoom, na sexta 11, no s&aacute;bado 12 e no domingo 13 de dezembro. At&eacute; agora, n&atilde;o recebi a sua confirma&ccedil;&atilde;o.')
e2 = troca(e2, P2, 'Como voc&ecirc; faz parte do Aurum, da Platina ou da Implementa&ccedil;&atilde;o Assistida, a taxa de inscri&ccedil;&atilde;o tem isen&ccedil;&atilde;o. A isen&ccedil;&atilde;o vale para quem confirmar at&eacute; 10/12. O ingresso para o p&uacute;blico tem R$ 997 como valor de refer&ecirc;ncia.')
e2 = re.sub(E1_LINK_RE, 'https://o.timeholdingbrasil.com.br/confirme-sua-isencao-e', e2)
open(os.path.join(D, 'email_e2.html'), 'w').write(e2)

# E3 · confirmados → grupo (sem os quatro temas)
e3 = base
e3 = troca(e3, TIT, '<title>A sua pr&eacute;-inscri&ccedil;&atilde;o no Congresso est&aacute; confirmada</title>')
e3 = troca(e3, P1, 'A sua pr&eacute;-inscri&ccedil;&atilde;o no 1&ordm; Congresso Online de Estrutura&ccedil;&atilde;o Patrimonial e de Neg&oacute;cios est&aacute; confirmada. Nos vemos na sexta 11, no s&aacute;bado 12 e no domingo 13 de dezembro, ao vivo pelo Zoom.')
e3 = troca(e3, P2, 'Falta um passo: entrar no grupo oficial do Congresso no WhatsApp. &Eacute; l&aacute; que eu envio o hor&aacute;rio de cada dia, a grade dos pain&eacute;is e o link da sala do Zoom.')
e3 = troca(e3, 'Teremos pain&eacute;is com Diamantes convidados, alunos que operam junto com a casa, sobre quatro temas que pesam no dia a dia do escrit&oacute;rio:',
           'O grupo &eacute; s&oacute; de avisos da organiza&ccedil;&atilde;o. Pode silenciar, mas n&atilde;o saia dele.')
# tira os 4 blocos de tema (tabelas s3 a s9)
ini = e3.index('data-el="s3r0c0b0"'); ini = e3.rfind('<table role="presentation" cellpadding="0" cellspacing="0" align="center" class="es-content"', 0, ini)
fim = e3.index('data-el="s10r0c0b0"'); fim = e3.rfind('<table role="presentation" cellpadding="0" cellspacing="0" align="center" class="es-content"', 0, fim)
e3 = e3[:ini] + e3[fim:]
e3 = re.sub(E1_LINK_RE, 'https://o.timeholdingbrasil.com.br/grupo-do-congresso-e', e3)
e3 = e3.replace('Confirmar minha presen&#231;a', 'Entrar no grupo do Congresso').replace('Confirmar minha presen&ccedil;a', 'Entrar no grupo do Congresso')
e3 = troca(e3, P4, 'Se voc&ecirc; j&aacute; entrou no grupo, est&aacute; tudo certo: n&atilde;o precisa fazer mais nada.')
e3 = troca(e3, P5, 'Um pedido: a sala do Zoom tem limite de participantes. Se voc&ecirc; confirmou e n&atilde;o vai conseguir participar, me avise respondendo este e-mail, para o seu lugar ir para um colega.')
e3 = troca(e3, 'Voc&ecirc; recebe este e-mail porque &eacute; aluno do Aurum, da Platina ou da Implementa&ccedil;&atilde;o Assistida do Time Holding Brasil.',
           'Voc&ecirc; recebe este e-mail porque fez a pr&eacute;-inscri&ccedil;&atilde;o no Congresso Online do Time Holding Brasil.')
open(os.path.join(D, 'email_e3.html'), 'w').write(e3)
for n, h in (('e2', e2), ('e3', e3)):
    print(n, len(h), 'links:', sorted(set(re.findall(r'https://o\.timeholdingbrasil\.com\.br/[a-z0-9-]+', h))), 'resto E1:', len(re.findall(E1_LINK_RE, h)))
