"""HT33, Fluxo da Isca: retentativas em Utilidade (formato Aviso), ht33_isca_v3_*_u. Pedido dele em 17/11: tudo em Utilidade e data certa (evento sexta, 20/11).
Os v2 das retentativas a Meta aprovou como Marketing. Botões e códigos iguais aos v2.
Uso: python3 -I cria-tpl-isca-u.py [--status]"""
import json, os, sys, time, urllib.request, urllib.error
IB = 'https://' + os.environ['INFOBIP_BASE_URL'].replace('https://', ''); H = {'Authorization': 'App ' + os.environ['INFOBIP_API_KEY'], 'Accept': 'application/json'}
FROM = open(os.path.expanduser('~/.config/infobip/remetente_7946')).read().strip()
PRE = 'ht33_isca_v3_'; PDF = 'https://holdingtotal.com.br/cm3/fluxograma-de-montagem-holding-familiar.pdf'
PERFIL = ['Já trabalho', 'Quero começar', 'Só curiosidade']; RAMO = ['Me explica', 'Tenho uma dúvida']
CURIO = ['Como profissional', 'Para minha família', 'Só curiosidade mesmo']; FAMILIA = ['Quero conversar', 'Agora não']
EV = 'na sexta, 20/11, às 10h (horário de Brasília)'
T = {
 '01_r24_u': (True, PERFIL, 'Aviso: o fluxograma de montagem da holding familiar que você solicitou está no arquivo acima, com os 18 passos.\n\n{{1}}, para o envio dos próximos materiais, informe o seu perfil: você já trabalha com holding familiar, pretende começar ou só tem curiosidade?'),
 '01_r48_u': (False, PERFIL, f'Aviso: {EV}, começa a Imersão Holding Total, com o Prof. Marcio Carvalho de Sá, ao vivo pelo Zoom. Ela trata da decisão do STF de 19/10 (Tema 1.348) sobre o ITBI na holding.\n\n{{{{1}}}}, esta é a última mensagem sobre o fluxograma que você solicitou. Para receber o material certo, toque na opção que combina com você.'),
 'jt01_r24_u': (False, RAMO, 'Aviso: a continuação sobre a decisão do STF (Tema 1.348) e os pontos em que a imunidade do ITBI na holding ainda cai está disponível.\n\n{{1}}, para receber, toque em Me explica. Se tiver uma dúvida, toque em Tenho uma dúvida.'),
 'jt01_r48_u': (False, RAMO, f'Aviso: esta é a última mensagem sobre a decisão do STF de 19/10 (Tema 1.348). O tema será tratado na Imersão Holding Total, {EV}.\n\n{{{{1}}}}, para receber a explicação por aqui, toque em Me explica.'),
 'qc01_r24_u': (False, RAMO, 'Aviso: a continuação sobre o caminho até a primeira holding familiar entregue está disponível.\n\n{{1}}, para receber, toque em Me explica. Se tiver uma dúvida, toque em Tenho uma dúvida.'),
 'qc01_r48_u': (False, RAMO, f'Aviso: esta é a última mensagem sobre o caminho até a primeira holding familiar. O tema será tratado na Imersão Holding Total, {EV}.\n\n{{{{1}}}}, para receber a explicação por aqui, toque em Me explica.'),
 'qc01_r24b_u': (False, RAMO, 'Aviso: o material sobre o caminho até a primeira holding familiar, que você pediu ao tocar em Quero começar, ainda não foi enviado.\n\n{{1}}, para receber, toque em Me explica. Se tiver uma dúvida, toque em Tenho uma dúvida.'),  # 17/11: a qc01_r24_u a Meta passou para Marketing
 'cufam_r24b_u': (False, FAMILIA, 'Aviso: a sua resposta sobre o diagnóstico do patrimônio da família ficou pendente.\n\n{{1}}, para registrar, toque em Quero conversar ou em Agora não.'),  # 17/11: a cufam_r24_u a Meta passou para Marketing
 # 17/11 15h40: 3ª leva (c), formato pendência; a Meta aprovou os 8 anteriores como Marketing
 '01_r24c_u': (True, PERFIL, 'Aviso: o fluxograma de montagem da holding familiar que você solicitou está no arquivo acima. A sua resposta sobre o perfil ficou pendente.\n\n{{1}}, para registrar, toque em Já trabalho, Quero começar ou Só curiosidade.'),
 '01_r48c_u': (False, PERFIL, 'Aviso: a sua resposta sobre o perfil, referente ao fluxograma de montagem da holding familiar que você solicitou, segue pendente. Esta é a última mensagem sobre o assunto.\n\n{{1}}, para registrar, toque em uma das opções abaixo.'),
 'jt01_r24c_u': (False, RAMO, 'Aviso: o material sobre os pontos em que a imunidade do ITBI na holding ainda cai, que você pediu ao tocar em Já trabalho, ainda não foi enviado.\n\n{{1}}, para receber, toque em Me explica. Se tiver uma dúvida, toque em Tenho uma dúvida.'),
 'jt01_r48c_u': (False, RAMO, 'Aviso: o material que você pediu ao tocar em Já trabalho segue pendente. Esta é a última mensagem sobre o assunto.\n\n{{1}}, para receber, toque em Me explica.'),
 'qc01_r48c_u': (False, RAMO, 'Aviso: o material que você pediu ao tocar em Quero começar segue pendente. Esta é a última mensagem sobre o assunto.\n\n{{1}}, para receber, toque em Me explica.'),
 'cu01_r24c_u': (False, CURIO, 'Aviso: a sua resposta sobre o material de holding familiar que você solicitou ficou pendente.\n\n{{1}}, para registrar, toque em Como profissional, Para minha família ou Só curiosidade mesmo.'),
 'cu01_r48c_u': (False, CURIO, 'Aviso: a sua resposta sobre o material de holding familiar segue pendente. Esta é a última mensagem sobre o assunto.\n\n{{1}}, para registrar, toque em uma das opções abaixo.'),
 'cufam_r48c_u': (False, FAMILIA, 'Aviso: a sua resposta sobre o diagnóstico do patrimônio da família segue pendente. Esta é a última mensagem sobre o assunto.\n\n{{1}}, para registrar, toque em Quero conversar ou em Agora não.'),
 # 17/11 15h55: 4ª leva (d); jt01_r48c, qc01_r48c, cu01_r24c e cu01_r48c a Meta aprovou como Marketing
 'jt01_r48d_u': (False, RAMO, 'Aviso: o envio do material que você pediu ao tocar em Já trabalho segue pendente.\n\n{{1}}, para confirmar, toque em Me explica. Se tiver uma dúvida, toque em Tenho uma dúvida.'),
 'qc01_r48d_u': (False, RAMO, 'Aviso: o envio do material que você pediu ao tocar em Quero começar segue pendente.\n\n{{1}}, para confirmar, toque em Me explica. Se tiver uma dúvida, toque em Tenho uma dúvida.'),
 'cu01_r24d_u': (False, CURIO, 'Aviso: a sua resposta sobre o uso do fluxograma de holding familiar ficou pendente.\n\n{{1}}, para registrar, toque em Como profissional, Para minha família ou Só curiosidade mesmo.'),
 'cu01_r48d_u': (False, CURIO, 'Aviso: a sua resposta sobre o uso, referente ao fluxograma de montagem da holding familiar que você solicitou, segue pendente. Esta é a última mensagem sobre o assunto.\n\n{{1}}, para registrar, toque em uma das opções abaixo.'),
 'cu01_r24_u': (False, CURIO, 'Aviso: para o envio do próximo material sobre holding familiar, falta a sua resposta.\n\n{{1}}, você olha o tema como profissional ou para o patrimônio da sua família? Toque abaixo.'),
 'cu01_r48_u': (False, CURIO, 'Aviso: esta é a última mensagem sobre o material de holding familiar que você solicitou.\n\n{{1}}, se o tema ainda te interessa, como profissional ou para a sua família, toque abaixo.'),
 'cufam_r24_u': (False, FAMILIA, 'Aviso: o diagnóstico do patrimônio da família que mencionamos ontem segue disponível.\n\n{{1}}, se quiser que alguém da equipe converse com você, toque em Quero conversar.'),
 'cufam_r48_u': (False, FAMILIA, 'Aviso: esta é a última mensagem sobre o diagnóstico do patrimônio da sua família.\n\n{{1}}, se quiser conversar com a equipe, toque abaixo.'),
}
if '--status' in sys.argv:
    d = json.load(urllib.request.urlopen(urllib.request.Request(f'{IB}/whatsapp/2/senders/{FROM}/templates', headers=H), timeout=60))
    for t in sorted(d['templates'], key=lambda t: t['name']):
        if t['name'].startswith(PRE): print(t['name'], t['status'], t['category'])
    sys.exit()
so = [a for a in sys.argv[1:] if not a.startswith('--')]
for k, (pdf, bots, corpo) in T.items():
    if so and k not in so: continue
    est = {'body': {'text': corpo, 'examples': ['Maria']}, 'footer': {'text': 'Para não receber mais, responda SAIR'},
           'buttons': [{'type': 'QUICK_REPLY', 'text': b} for b in bots], 'type': 'MEDIA' if pdf else 'TEXT'}
    if pdf: est['header'] = {'format': 'DOCUMENT', 'example': PDF}
    r = urllib.request.Request(f'{IB}/whatsapp/2/senders/{FROM}/templates', data=json.dumps({'name': PRE + k, 'language': 'pt_BR', 'category': 'UTILITY', 'structure': est}).encode(), method='POST', headers={**H, 'Content-Type': 'application/json'})
    try:
        with urllib.request.urlopen(r, timeout=60) as x: d = json.loads(x.read()); print(PRE + k, x.status, d.get('status'), d.get('category'), flush=True)
    except urllib.error.HTTPError as e: print(PRE + k, e.code, e.read().decode()[:300], flush=True)
    time.sleep(1)
