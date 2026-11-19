"""HT33, 23 compradores do Método Perfeito sem check-in no Óbvio (ordem dele 19/11 19h): ligação às 19h30 e esta API às 20h.
Utilidade no 7946, {{1}} = primeiro nome. Uso: python3 -I cria-tpl-mp-checkin.py --criar | --status"""
import json, os, sys, urllib.request, urllib.error
IB = 'https://' + os.environ['INFOBIP_BASE_URL'].replace('https://', '')
H = {'Authorization': 'App ' + os.environ['INFOBIP_API_KEY'], 'Accept': 'application/json', 'Content-Type': 'application/json'}
FROM = open(os.path.expanduser('~/.config/infobip/remetente_7946')).read().strip()
NOME = 'ht33_mp_checkin_ligacao_u'
TXT = ('Oi, {{1}}! Aqui é da equipe do Prof. Marcio. Acabamos de te ligar sobre o seu acesso ao Holding Total, que começa amanhã, 20/11, às 10h.\n\n'
       'Como você é aluno do Método Perfeito, o seu lugar está garantido, mas falta o check-in no Óbvio. Sem ele, o seu acesso não é liberado.\n\n'
       'Como fazer:\n1. Toque no botão abaixo\n2. Entre com o e-mail que você usou na compra\n3. No primeiro acesso, use a senha 12345678\n4. Depois, crie a sua própria senha\n\n'
       'Se tiver qualquer dificuldade, responda aqui que a gente te ajuda.')
BOT = [{'type': 'URL', 'text': 'Fazer o check-in', 'url': 'https://o.holdingtotal.com.br/faca-seu-checkin-ap'}]
if '--criar' in sys.argv:
    body = {'name': NOME, 'language': 'pt_BR', 'category': 'UTILITY', 'structure': {'body': {'text': TXT, 'examples': ['Ana']}, 'buttons': BOT, 'type': 'TEXT'}}
    try:
        with urllib.request.urlopen(urllib.request.Request(f'{IB}/whatsapp/2/senders/{FROM}/templates', data=json.dumps(body).encode(), method='POST', headers=H), timeout=60) as x:
            d = json.loads(x.read()); print(NOME, x.status, d.get('status'), d.get('category'))
    except urllib.error.HTTPError as e: print(NOME, e.code, e.read().decode()[:400])
if '--status' in sys.argv:
    d = json.load(urllib.request.urlopen(urllib.request.Request(f'{IB}/whatsapp/2/senders/{FROM}/templates', headers=H), timeout=60))
    print(next(((t['status'], t['category']) for t in d['templates'] if t['name'] == NOME), None))
