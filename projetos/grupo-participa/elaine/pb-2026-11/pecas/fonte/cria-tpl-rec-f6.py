"""Recuperação "faltam 6 dias" (03/11): variantes no molde dos aprovados como Utilidade no 2976 (semset_rec15_09, sem_4dias_1709, bf26_cpl_faltam2_v1, pb_2026_11_live_grupo_1hora),
para ver qual a Meta aprova como Utilidade (pedido do Marcos Paulo: "crie todas as possibilidades"). Letras a a d com o link no corpo; e a g só com o botão. Uma versão por público.
Uso: python3 -I cria-tpl-rec-f6.py [--status]"""
import json, os, sys, time, urllib.request
IB, IK, FROM = os.environ['INFOBIP_BASE_URL'], os.environ['INFOBIP_API_KEY'], '5521977052976'
IMG = 'https://gist.githubusercontent.com/marcospaulo-vss/e09793edc0d59dcf45f504d949a8b8b7/raw/pb_rec_grupo_faltam6.jpg'
H = {'Authorization': 'App ' + IK, 'Accept': 'application/json'}
LINK = {'vip': 'https://o.patrimoniobrasil.com.br/grupo-vip-0311', 'geral': 'https://o.patrimoniobrasil.com.br/grupo-geral-0311'}
A = '{{1}}, faltam 6 dias para o Seminário Patrimônio Brasil, dias 09, 10 e 11/11, sempre às 19h30.\n\nSua inscrição está confirmada, mas os avisos e o acesso às aulas saem pelo grupo oficial, e você ainda não entrou.\n\n'
B = 'Olá, {{1}}! Sua inscrição no Seminário Patrimônio Brasil está confirmada.\n\nFaltam 6 dias para começar. O acesso às aulas é enviado pelo grupo oficial dos participantes, e você ainda não entrou.\n\n'
C = '*Lembrete de agenda*\n\n{{1}}, faltam 6 dias para o Seminário Patrimônio Brasil: 09, 10 e 11/11, às 19h30 (horário de Brasília).\n\nO link de cada aula e os avisos de horário são enviados no grupo oficial dos participantes, e você ainda não entrou.\n\n'
D = 'Lembrete da sua inscrição: {{1}}, faltam 6 dias para as aulas do Seminário Patrimônio Brasil, em 09, 10 e 11/11, às 19h30 (horário de Brasília).\n\nÉ pelo grupo de participantes que enviamos o link de cada aula e os materiais, e você ainda não entrou.\n\n'
V = {'a': A + 'Toque no botão abaixo ou use o link:\n%s', 'b': B + 'Toque abaixo para entrar no grupo ou use o link:\n%s', 'c': C + 'Toque no botão abaixo ou use o link:\n%s', 'd': D + 'Toque no botão abaixo ou use o link:\n%s',
     'e': A + 'Toque no botão abaixo, aguarde o WhatsApp abrir e toque em "Entrar no grupo".', 'f': B + 'Toque abaixo para entrar no grupo.', 'g': C + 'Toque no botão abaixo para entrar no grupo.'}
if '--status' in sys.argv:
    d = json.load(urllib.request.urlopen(urllib.request.Request(f'{IB}/whatsapp/2/senders/{FROM}/templates', headers=H), timeout=60))
    for t in sorted(d['templates'], key=lambda t: t['name']):
        if t['name'].startswith('pb_2026_11_rec_f6_'): print(t['name'], t['status'], t['category'])
    sys.exit()
for k, txt in V.items():
    for pub, link in LINK.items():
        nome = f'pb_2026_11_rec_f6_{k}_{pub}'
        body = {'name': nome, 'language': 'pt_BR', 'category': 'UTILITY', 'structure': {
            'header': {'format': 'IMAGE', 'example': IMG}, 'body': {'text': txt % link if '%s' in txt else txt, 'examples': ['Maria']},
            'footer': {'text': 'Para parar mensagens, digite SAIR.'},
            'buttons': [{'type': 'URL', 'text': 'Entrar no grupo', 'url': link}], 'type': 'MEDIA'}}
        req = urllib.request.Request(f'{IB}/whatsapp/2/senders/{FROM}/templates', data=json.dumps(body).encode(), method='POST', headers={**H, 'Content-Type': 'application/json'})
        try:
            with urllib.request.urlopen(req, timeout=60) as r: d = json.loads(r.read()); print(nome, r.status, d.get('status'), d.get('category'))
        except urllib.error.HTTPError as e: print(nome, e.code, e.read().decode()[:300])
        time.sleep(1)
