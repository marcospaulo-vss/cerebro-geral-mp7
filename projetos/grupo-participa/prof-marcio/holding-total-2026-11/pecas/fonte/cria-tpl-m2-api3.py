"""HT33, Meteórico 2: M2-API-3 (qua 18/11 7h) "Começa às 9h", pelo 7946, em Utilidade (ordem dele, 17/11 ~17h15).
Texto do painel M2-API-3 palavra por palavra, arte do plano de 7 dias (ht33_m2_ga5_plano7dias.jpg), botão de URL dinâmica
para o grupo do meteórico (o.holdingtotal.com.br/{{1}} com os api-NN da planilha de links trackeados).
Uso: python3 -I cria-tpl-m2-api2-base.py [--tpl NOME CATEGORIA] [--status]"""
import json, os, sys, urllib.request, urllib.error
IB, IK = os.environ['INFOBIP_BASE_URL'], os.environ['INFOBIP_API_KEY']
IB = 'https://' + IB.replace('https://', '')
FROM = open(os.path.expanduser('~/.config/infobip/remetente_7946')).read().strip()
H = {'Authorization': 'App ' + IK, 'Accept': 'application/json'}
IMG = 'https://gist.githubusercontent.com/marcospaulo-vss/aa50813bc4a2fa1e52bae49a6da26a44/raw/22ba43fc91510f77f79a9c23aee662cda1e78121/ht33_m2_ga5_plano7dias.jpg'
RODAPE = 'Para não receber mais, responda SAIR'
TEXTO = ('Olá, {{1}}. Aqui é o Prof. Marcio.\n\n'
 'Começa às 9h. Hoje eu explico no grupo a decisão do STF sobre o ITBI na holding: o que mudou, onde estão os limites e qual célula usar.\n\n'
 'Se você ainda não entrou, a entrada fecha às 8h30.\n\n'
 'Quem estiver no grupo às 9h assiste primeiro e recebe o plano de 7 dias para o primeiro cliente de holding.')
if '--tpl' in sys.argv:
    i = sys.argv.index('--tpl'); nome, cat = sys.argv[i + 1], sys.argv[i + 2]
    body = {'name': nome, 'language': 'pt_BR', 'category': cat, 'structure': {
        'header': {'format': 'IMAGE', 'example': IMG}, 'body': {'text': TEXTO, 'examples': ['Maria']}, 'footer': {'text': RODAPE},
        'buttons': [{'type': 'URL', 'text': 'Quero entrar no grupo', 'url': 'https://o.holdingtotal.com.br/{{1}}', 'example': 'https://o.holdingtotal.com.br/comeca-as-9h-ap'}], 'type': 'MEDIA'}}
    r = urllib.request.Request(f'{IB}/whatsapp/2/senders/{FROM}/templates', data=json.dumps(body).encode(), method='POST', headers={**H, 'Content-Type': 'application/json'})
    try:
        with urllib.request.urlopen(r, timeout=60) as x: d = json.loads(x.read()); print(nome, x.status, d.get('status'), d.get('category'))
    except urllib.error.HTTPError as e: print(nome, e.code, e.read().decode()[:400])
if '--status' in sys.argv:
    d = json.load(urllib.request.urlopen(urllib.request.Request(f'{IB}/whatsapp/2/senders/{FROM}/templates', headers=H), timeout=60))
    for t in sorted(d['templates'], key=lambda t: t['name']):
        if t['name'].startswith('ht33_m2_api3'): print(t['name'], t['status'], t['category'])
