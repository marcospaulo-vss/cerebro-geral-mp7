"""tipo: script · atualizado: 2026-12-08
Teste da mensagem de grupos antigos do vídeo credor e quotas (grupo-yt-01) no grupo Contingência, uma ação, imagem + legenda.
Teste não se registra na planilha (regra). Uso: python3 -I teste_grupo_video_credor.py <id da conta no SendFlow>"""
import json, os, sys, urllib.request
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from docs_video_credor import GRUPO
K = open(os.path.expanduser('~/.config/sendflow/api_key')).read().strip()
IMG = 'https://i.ytimg.com/vi/X7hRwAwIRls/maxresdefault.jpg'
ms = [{'type': 'imageMessage', 'message': {'image': {'url': IMG}, 'caption': GRUPO.replace('o.holdingtotal.com.br/', 'https://o.holdingtotal.com.br/')}}]
body = {'releaseId': 'JdyS5RoWxQk57twFG9Im', 'accountsFrom': 'accounts', 'accounts': [sys.argv[1]], 'to': {'type': 'groups', 'ids': ['120363409772085182']}, 'data': {'messages': ms}}
r = urllib.request.Request('https://sendflow.pro/sendapi/actions/send-messages', json.dumps(body).encode(), {'Authorization': 'Bearer ' + K, 'Content-Type': 'application/json', 'User-Agent': 'curl/8.7.1', 'Accept': '*/*'})
try: print(urllib.request.urlopen(r, timeout=90).read().decode()[:400])
except urllib.error.HTTPError as e: print('ERRO', e.code, e.read().decode()[:400])
