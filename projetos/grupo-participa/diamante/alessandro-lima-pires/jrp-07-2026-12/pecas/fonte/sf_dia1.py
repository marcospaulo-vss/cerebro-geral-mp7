"""tipo: script
atualizado: 2026-12-07
Seminário Dia 01 no SendFlow do ALP: sobe as 2 artes, manda as 4 mensagens de teste no grupo ALP - NOV ([JRP] MAIO/26)
e agenda: mensagens no grupo atual (#1) e nos antigos (#2 e #3), trocas de nome só no atual. Uma conta, velocidade lenta,
25 s entre chamadas (limite da API). Uso: python3 sf_dia1.py [tudo|teste|agenda|extra]"""
import json, os, sys, time, urllib.request
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import dia1 as D
K = open(os.path.expanduser('~/.config/sendflow/api_key_alp')).read().strip()
H = {'Authorization': 'Bearer ' + K, 'Content-Type': 'application/json', 'User-Agent': 'mp7-cli/1.0'}
API = 'https://sendflow.pro/sendapi'; IMG = os.path.join(D.RAIZ, 'copy/grupo/imagens/')
ATUAL, ANTIGA, CONTA, GID = 'si6SBdiSe3eveUb72fyi', '8kFj8iqyPWnxCrznl56O', 'fbnqSY0T1CGeOGEFKTiw', '120363432519155627'
ANTIGOS, TESTE = ['120363406435510968', '120363425846547170'], ['120363429415872728']
def call(m, u, b=None, h=H, raw=None):
    r = urllib.request.Request(u, raw if raw is not None else (json.dumps(b).encode() if b is not None else None), h, method=m)
    try: return json.loads(urllib.request.urlopen(r, timeout=90).read() or b'{}')
    except urllib.error.HTTPError as e: print('ERRO', e.code, u, e.read()[:300], flush=True); sys.exit(1)
pausa = lambda: time.sleep(25)
def sobe(n):
    u = call('POST', API + '/media/upload-url', {'contentType': 'image/jpeg', 'fileName': n})['uploadUrl']
    return call('PUT', u, h={'Content-Type': 'image/jpeg', 'User-Agent': 'mp7-cli/1.0'}, raw=open(IMG + n, 'rb').read())['data']['url']
def msg(rel, gids, quando, url, txt):
    m = {'type': 'imageMessage', 'message': {'image': {'url': url}, 'caption': txt}} if url else {'type': 'extendedTextMessage', 'message': {'text': txt}}
    b = {'releaseId': rel, 'accountsFrom': 'accounts', 'accounts': [CONTA], 'to': {'type': 'groups', 'ids': gids}, 'data': {'messages': [m]}, 'options': {'shippingSpeed': 'slow'}}
    if quando: b['scheduledTo'] = quando
    return call('POST', API + '/actions/send-messages', b)
def nome(quando, s):
    return call('POST', API + '/actions/update-group-subject', {'releaseId': ATUAL, 'accountsFrom': 'accounts', 'accounts': [CONTA], 'to': {'type': 'groups', 'ids': [GID]}, 'data': {'subject': s}, 'scheduledTo': quando})
def utc(d, h):  # '07/12','19h30' (Brasília) -> ISO UTC
    hh, mm = map(int, h.split('h')); dia = int(d[:2]); hh += 3
    if hh >= 24: hh -= 24; dia += 1
    return f'2026-12-{dia:02d}T{hh:02d}:{mm:02d}:00.000Z'
URL = {}
fase = sys.argv[1] if len(sys.argv) > 1 else 'tudo'
LISTA = D.GRUPO
if fase == 'extra':  # 2ª leva (estrutura do seminário, 07/12): só texto, sem o vídeo pendente
    LISTA = [x for x in D.EXTRA_GRUPO if x[0] != 'g-video']; fase = 'tudo'
else:
    for a in ('jrp_grupo_dia1_hoje.jpg', 'jrp_grupo_dia1_aovivo.jpg'):
        URL[a] = sobe(a); print('img', a, URL[a], flush=True); pausa()
if fase in ('tudo', 'teste'):
    for c, d, h, p, pub, arte, t in LISTA:
        if p.startswith('AÇÃO'): continue
        r = msg(ANTIGA, TESTE, None, URL.get(arte), t); print('teste', c, r.get('data', r), flush=True); pausa()
if fase in ('tudo', 'agenda'):
    for c, d, h, p, pub, arte, t in LISTA:
        q = utc(d, h)
        if p.startswith('AÇÃO'):
            r = nome(q, t); print('nome', c, q, r.get('data', r), flush=True); pausa(); continue
        r = msg(ATUAL, [GID], q, URL.get(arte), t); print('atual', c, q, r.get('data', r), flush=True); pausa()
        r = msg(ANTIGA, ANTIGOS, q, URL.get(arte), t); print('antigos', c, q, r.get('data', r), flush=True); pausa()
print('fim', flush=True)
