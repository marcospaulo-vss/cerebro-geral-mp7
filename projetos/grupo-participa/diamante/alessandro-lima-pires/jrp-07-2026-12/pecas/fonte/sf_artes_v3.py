"""tipo: script
atualizado: 2026-12-07
Artes v3 do Dia 01 (molde do Seminário da Elaine, gera-arte-alp.js): sobe as artes e manda teste só no ALP - NOV, com a copy da peça.
Não mexe no que está agendado. Uso: python3 sf_artes_v3.py"""
import json, os, sys, time, urllib.request
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import dia1 as D
K = open(os.path.expanduser('~/.config/sendflow/api_key_alp')).read().strip()
H = {'Authorization': 'Bearer ' + K, 'Content-Type': 'application/json', 'User-Agent': 'mp7-cli/1.0'}
API = 'https://sendflow.pro/sendapi'; IMG = os.path.join(D.RAIZ, 'copy/grupo/imagens/')
ANTIGA, CONTA, TESTE = '8kFj8iqyPWnxCrznl56O', 'fbnqSY0T1CGeOGEFKTiw', ['120363429415872728']
def call(m, u, b=None, h=H, raw=None):
    r = urllib.request.Request(u, raw if raw is not None else (json.dumps(b).encode() if b is not None else None), h, method=m)
    try: return json.loads(urllib.request.urlopen(r, timeout=90).read() or b'{}')
    except urllib.error.HTTPError as e: print('ERRO', e.code, u, e.read()[:300], flush=True); sys.exit(1)
def sobe(n):
    u = call('POST', API + '/media/upload-url', {'contentType': 'image/jpeg', 'fileName': n})['uploadUrl']
    return call('PUT', u, h={'Content-Type': 'image/jpeg', 'User-Agent': 'mp7-cli/1.0'}, raw=open(IMG + n, 'rb').read())['data']['url']
TXT = {x[0]: x[6] for x in D.GRUPO}
PECAS = [('jrp_grupo_dia1_daqui_v3.jpg', TXT['g2-daqui']), ('jrp_grupo_dia1_aovivo_v3.jpg', TXT['g3-aovivo'])]
for arq, txt in PECAS:
    url = sobe(arq); print('img', arq, url, flush=True); time.sleep(25)
    b = {'releaseId': ANTIGA, 'accountsFrom': 'accounts', 'accounts': [CONTA], 'to': {'type': 'groups', 'ids': TESTE},
         'data': {'messages': [{'type': 'imageMessage', 'message': {'image': {'url': url}, 'caption': txt}}]}, 'options': {'shippingSpeed': 'slow'}}
    r = call('POST', API + '/actions/send-messages', b); print('teste', arq, r.get('data', r), flush=True); time.sleep(25)
print('fim', flush=True)
