"""HT33, Meteórico 2: M2-API-2 (ter 17/11 19h30) para a base toda, pelo 7946 (ordem dele, 17/11 15h50).
Texto do painel M2-API-2-ALUNO palavra por palavra, arte da escritura (ht33_m2_ga4_escritura.jpg), botão de URL dinâmica
para o grupo do meteórico (o.holdingtotal.com.br/{{1}} com os api-NN da planilha de links trackeados).
Uso: python3 -I cria-tpl-m2-api2-base.py [--tpl NOME CATEGORIA] [--status]"""
import json, os, sys, urllib.request, urllib.error
IB, IK = os.environ['INFOBIP_BASE_URL'], os.environ['INFOBIP_API_KEY']
IB = 'https://' + IB.replace('https://', '')
FROM = open(os.path.expanduser('~/.config/infobip/remetente_7946')).read().strip()
H = {'Authorization': 'App ' + IK, 'Accept': 'application/json'}
IMG = 'https://gist.githubusercontent.com/marcospaulo-vss/aa50813bc4a2fa1e52bae49a6da26a44/raw/6090e704e79430e5e30eb16ca8dc70d90115f505/ht33_m2_ga4_escritura.jpg'
RODAPE = 'Para não receber mais, responda SAIR'
TEXTO = ('Olá, {{1}}. Você faz ou fez parte do Time Holding Brasil, então vou direto ao ponto.\n\n'
 'Em outubro, o STF confirmou que a imunidade do ITBI, na hora de levar o imóvel para a holding, vale qualquer que seja a atividade da empresa. Inclusive para a holding que aluga imóvel.\n\n'
 'Se você já atua com holding, seu cliente vai ligar perguntando. Se quer começar, numa decisão de outubro ninguém tem dez anos de experiência.\n\n'
 'Você já conhece as três células. Amanhã, às 9h, eu mostro no grupo os limites e em qual delas o imóvel entra. Quem estiver lá assiste primeiro e recebe o plano de 7 dias para o primeiro cliente de holding. A entrada fecha às 8h30.')
if '--tpl' in sys.argv:
    i = sys.argv.index('--tpl'); nome, cat = sys.argv[i + 1], sys.argv[i + 2]
    body = {'name': nome, 'language': 'pt_BR', 'category': cat, 'structure': {
        'header': {'format': 'IMAGE', 'example': IMG}, 'body': {'text': TEXTO, 'examples': ['Maria']}, 'footer': {'text': RODAPE},
        'buttons': [{'type': 'URL', 'text': 'Quero entrar no grupo', 'url': 'https://o.holdingtotal.com.br/{{1}}', 'example': 'https://o.holdingtotal.com.br/api-02'}], 'type': 'MEDIA'}}
    r = urllib.request.Request(f'{IB}/whatsapp/2/senders/{FROM}/templates', data=json.dumps(body).encode(), method='POST', headers={**H, 'Content-Type': 'application/json'})
    try:
        with urllib.request.urlopen(r, timeout=60) as x: d = json.loads(x.read()); print(nome, x.status, d.get('status'), d.get('category'))
    except urllib.error.HTTPError as e: print(nome, e.code, e.read().decode()[:400])
if '--status' in sys.argv:
    d = json.load(urllib.request.urlopen(urllib.request.Request(f'{IB}/whatsapp/2/senders/{FROM}/templates', headers=H), timeout=60))
    for t in sorted(d['templates'], key=lambda t: t['name']):
        if t['name'].startswith('ht33_m2_api2'): print(t['name'], t['status'], t['category'])
