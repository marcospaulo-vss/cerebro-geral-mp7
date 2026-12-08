"""tipo: script
atualizado: 2026-12-08
Grupo do Dia 02, uma peça por vez. Uso: python3 sf_dia2.py <codigo> teste|agenda
teste: só no ALP - NOV. agenda: grupo atual e antigos (#2/#3), no horário da peça, uma conta, lenta.
Copy lida de copy/grupo/dia2.md (bloco depois do título '## HHhMM · ...')."""
import json, os, re, sys, time, urllib.request
RAIZ = os.path.abspath(os.path.join(os.path.dirname(__file__), '../..'))
K = open(os.path.expanduser('~/.config/sendflow/api_key_alp')).read().strip()
H = {'Authorization': 'Bearer ' + K, 'Content-Type': 'application/json', 'User-Agent': 'mp7-cli/1.0'}
API = 'https://sendflow.pro/sendapi'; IMG = os.path.join(RAIZ, 'copy/grupo/imagens/')
ATUAL, ANTIGA, CONTA, GID = 'si6SBdiSe3eveUb72fyi', '8kFj8iqyPWnxCrznl56O', 'fbnqSY0T1CGeOGEFKTiw', '120363432519155627'
ANTIGOS, TESTE = ['120363406435510968', '120363425846547170'], ['120363429415872728']
PECAS = {'hoje': ('12h00', 'jrp_grupo_dia2_hoje.jpg')}
def call(m, u, b=None, h=H, raw=None):
    r = urllib.request.Request(u, raw if raw is not None else (json.dumps(b).encode() if b is not None else None), h, method=m)
    try: return json.loads(urllib.request.urlopen(r, timeout=90).read() or b'{}')
    except urllib.error.HTTPError as e: print('ERRO', e.code, u, e.read()[:300], flush=True); sys.exit(1)
def sobe(n):
    u = call('POST', API + '/media/upload-url', {'contentType': 'image/jpeg', 'fileName': n})['uploadUrl']
    return call('PUT', u, h={'Content-Type': 'image/jpeg', 'User-Agent': 'mp7-cli/1.0'}, raw=open(IMG + n, 'rb').read())['data']['url']
def copy(hora):
    md = open(os.path.join(RAIZ, 'copy/grupo/dia2.md')).read()
    return re.search(r'## ' + hora + r' ·.*?```\n(.*?)\n```', md, re.S).group(1)
def envia(rel, gids, url, txt, quando=None):
    m = {'type': 'imageMessage', 'message': {'image': {'url': url}, 'caption': txt}} if url else {'type': 'textMessage', 'message': {'text': txt}}
    b = {'releaseId': rel, 'accountsFrom': 'accounts', 'accounts': [CONTA], 'to': {'type': 'groups', 'ids': gids}, 'data': {'messages': [m]}, 'options': {'shippingSpeed': 'slow'}}
    if quando: b['scheduledTo'] = quando
    return call('POST', API + '/actions/send-messages', b)
cod, modo = sys.argv[1], sys.argv[2]
hora, arte = PECAS[cod]; txt = copy(hora)
url = sobe(arte) if arte else None; print('img', url, flush=True); time.sleep(25)
if modo == 'teste':
    print('teste', envia(ANTIGA, TESTE, url, txt), flush=True)
else:
    h, mi = hora.split('h'); q = '2026-12-08T%02d:%s:00.000Z' % (int(h) + 3, mi)
    print('atual', q, envia(ATUAL, [GID], url, txt, q), flush=True); time.sleep(25)
    print('antigos', q, envia(ANTIGA, ANTIGOS, url, txt, q), flush=True)
