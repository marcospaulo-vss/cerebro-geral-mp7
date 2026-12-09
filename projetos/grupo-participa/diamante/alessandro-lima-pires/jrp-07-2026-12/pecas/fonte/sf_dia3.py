"""tipo: script
atualizado: 2026-12-09
Grupo do Dia 03 (09/12), uma peça por vez. Uso: python3 sf_dia2.py <codigo> teste|agenda (códigos de PECAS; n1920/n2359 trocam o nome do grupo atual)
teste: só no ALP - NOV. agenda: grupo atual e antigos (#2/#3), no horário da peça, uma conta, lenta.
Copy lida de copy/grupo/dia3.md (bloco depois do título '## HHhMM · ...')."""
import json, os, re, sys, time, urllib.request
RAIZ = os.path.abspath(os.path.join(os.path.dirname(__file__), '../..'))
K = open(os.path.expanduser('~/.config/sendflow/api_key_alp')).read().strip()
H = {'Authorization': 'Bearer ' + K, 'Content-Type': 'application/json', 'User-Agent': 'mp7-cli/1.0'}
API = 'https://sendflow.pro/sendapi'; IMG = os.path.join(RAIZ, 'copy/grupo/imagens/')
ATUAL, ANTIGA, CONTA, GID = 'si6SBdiSe3eveUb72fyi', '8kFj8iqyPWnxCrznl56O', 'fbnqSY0T1CGeOGEFKTiw', '120363432519155627'
ANTIGOS, TESTE = ['120363406435510968', '120363425846547170'], ['120363429415872728']
PECAS = {'hoje': ('13h00', 'jrp_grupo_dia3_hoje.mp4'), '1500': ('15h00', 'jrp_grupo_dia3_1500.mp4'), '1700': ('17h00', 'jrp_grupo_dia3_1700.mp4'),
         '1830': ('18h30', 'jrp_grupo_dia3_1830.mp4'), '1930': ('19h30', 'jrp_grupo_dia3_1930.mp4'), '1945': ('19h45', 'jrp_grupo_dia3_1945.mp4'), '2010': ('20h10', 'jrp_grupo_dia3_2010.mp4')}
NOMES = {'n1920': ('19h20', 'AO VIVO - Seminário Revolução Patrimonial'), 'n2359': ('23h59', 'Dia 4 - Seminário Revolução Patrimonial')}
def call(m, u, b=None, h=H, raw=None):
    r = urllib.request.Request(u, raw if raw is not None else (json.dumps(b).encode() if b is not None else None), h, method=m)
    try: return json.loads(urllib.request.urlopen(r, timeout=90).read() or b'{}')
    except urllib.error.HTTPError as e: print('ERRO', e.code, u, e.read()[:300], flush=True); sys.exit(1)
def sobe(n):
    ct = 'video/mp4' if n.endswith('.mp4') else 'image/jpeg'
    u = call('POST', API + '/media/upload-url', {'contentType': ct, 'fileName': n})['uploadUrl']
    return call('PUT', u, h={'Content-Type': ct, 'User-Agent': 'mp7-cli/1.0'}, raw=open(IMG + n, 'rb').read())['data']['url']
def copy(hora):
    md = open(os.path.join(RAIZ, 'copy/grupo/dia3.md')).read()
    return re.search(r'## ' + hora + r' ·.*?```\n(.*?)\n```', md, re.S).group(1)
def envia(rel, gids, url, txt, quando=None):
    if url and url.split('?')[0].endswith('.mp4'):  # GIF: MP4 com gifPlayback (nunca vídeo com play)
        m = {'type': 'videoMessage', 'message': {'video': {'url': url}, 'caption': txt, 'gifPlayback': True}}
    else:
        m = {'type': 'imageMessage', 'message': {'image': {'url': url}, 'caption': txt}} if url else {'type': 'textMessage', 'message': {'text': txt}}
    b = {'releaseId': rel, 'accountsFrom': 'accounts', 'accounts': [CONTA], 'to': {'type': 'groups', 'ids': gids}, 'data': {'messages': [m]}, 'options': {'shippingSpeed': 'slow'}}
    if quando: b['scheduledTo'] = quando
    return call('POST', API + '/actions/send-messages', b)
def nome(q, sub):
    return call('POST', API + '/actions/update-group-subject', {'releaseId': ATUAL, 'accountsFrom': 'accounts', 'accounts': [CONTA], 'to': {'type': 'groups', 'ids': [GID]}, 'data': {'subject': sub}, 'scheduledTo': q})
def utc(hora):
    h, mi = hora.split('h'); return '2026-12-09T%02d:%s:00.000Z' % (int(h) + 3, mi) if int(h) + 3 < 24 else '2026-12-10T%02d:%s:00.000Z' % (int(h) + 3 - 24, mi)
cod, modo = sys.argv[1], sys.argv[2]
if cod in NOMES:
    print('nome', cod, nome(utc(NOMES[cod][0]), NOMES[cod][1]), flush=True); sys.exit(0)
hora, arte = PECAS[cod]; txt = copy(hora)
url = sobe(arte) if arte else None; print('img', url, flush=True); time.sleep(25)
if modo == 'teste':
    print('teste', envia(ANTIGA, TESTE, url, txt), flush=True)
else:
    q = utc(hora)
    print('atual', q, envia(ATUAL, [GID], url, txt, q), flush=True); time.sleep(25)
    print('antigos', q, envia(ANTIGA, ANTIGOS, url, txt, q), flush=True)
