"""Teste das 11 mensagens no grupo Contingência (5975), uma ação, imagem + legenda; não se registra (regra do teste)."""
import json, os, sys, urllib.request
from copies import MSG, texto
ARTE = json.load(open(sys.argv[1]))
K = open(os.path.expanduser('~/.config/sendflow/api_key')).read().strip()
ms = [{'type': 'imageMessage', 'message': {'image': {'url': ARTE[a]}, 'caption': f'*TESTE · {p}* ({n} grupos)\n\n' + texto(p)}} for p, (a, n, _) in MSG.items()]
body = {'releaseId': 'JdyS5RoWxQk57twFG9Im', 'accountsFrom': 'accounts', 'accounts': ['dv3aXpXXjcVZoYyvcRSU'], 'to': {'type': 'groups', 'ids': ['120363409772085182']}, 'data': {'messages': ms},
        'options': {'messageDelay': {'enabled': True, 'min': 4, 'max': 8}}}
r = urllib.request.Request('https://sendflow.pro/sendapi/actions/send-messages', json.dumps(body).encode(), {'Authorization': 'Bearer ' + K, 'Content-Type': 'application/json', 'User-Agent': 'curl/8.7.1', 'Accept': '*/*'})
print(urllib.request.urlopen(r, timeout=90).read().decode()[:300])
