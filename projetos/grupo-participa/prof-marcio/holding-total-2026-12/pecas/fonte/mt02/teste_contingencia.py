"""tipo: script
atualizado: 2026-12-03
Teste das mensagens 2 e 3 (11 públicos cada) no grupo Contingência (5975), uma ação: GIF (MP4 com gifPlayback) + copy do arquivo,
palavra por palavra, com o link do público (links.py) no lugar do r.holdingtotal. Não se registra (regra do teste).
Uso: python3 teste_contingencia.py <url-gif-mt02> <url-gif-mt03>"""
import json, os, sys, urllib.request
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from links23 import link
D = os.path.dirname(os.path.abspath(__file__)) + '/..'
VELHO = 'https://r.holdingtotal.com.br/chat-grupo-mt01'
def texto(m, pub, txt): assert txt.count(VELHO) == 1; return txt.replace(VELHO, link(m, pub))
ms = []
for m, gif in (('mt02', sys.argv[1]), ('mt03', sys.argv[2])):
    for pub, v in json.load(open(f'{D}/{m}/copies.json')).items():
        ms.append({'type': 'videoMessage', 'message': {'video': {'url': gif}, 'gifPlayback': True, 'caption': f'*TESTE · mensagem {m[-1]} · {pub}* ({v["grupos"]} grupos)\n\n' + texto(m, pub, v['texto'])}})
K = open(os.path.expanduser('~/.config/sendflow/api_key')).read().strip()
body = {'releaseId': 'JdyS5RoWxQk57twFG9Im', 'accountsFrom': 'accounts', 'accounts': ['dv3aXpXXjcVZoYyvcRSU'], 'to': {'type': 'groups', 'ids': ['120363409772085182']},
        'data': {'messages': ms}, 'options': {'messageDelay': {'enabled': True, 'min': 4, 'max': 8}}}
r = urllib.request.Request('https://sendflow.pro/sendapi/actions/send-messages', json.dumps(body).encode(), {'Authorization': 'Bearer ' + K, 'Content-Type': 'application/json', 'User-Agent': 'curl/8.7.1', 'Accept': '*/*'})
print(len(ms), urllib.request.urlopen(r, timeout=90).read().decode()[:300])
