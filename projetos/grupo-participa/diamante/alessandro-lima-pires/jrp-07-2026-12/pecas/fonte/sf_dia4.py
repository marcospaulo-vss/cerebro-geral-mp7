"""tipo: script
atualizado: 2026-12-10
Grupo do Dia 04 (10/12, 19h30): nova oportunidade para quem perdeu ou para um parente (ordem do MP). Copy em copy/grupo/dia4.md, GIFs em copy/grupo/imagens/jrp_grupo_dia4_*.mp4.
Uso: python3 sf_dia4.py teste   → tudo numa ação no ALP - NOV (só teste). Agendar só com ordem dele e com o link da live no lugar de [LINK] (peças 18h27 em diante)."""
import json, os, re, sys, urllib.request
RAIZ = os.path.abspath(os.path.join(os.path.dirname(__file__), '../..'))
K = open(os.path.expanduser('~/.config/sendflow/api_key_alp')).read().strip()
H = {'Authorization': 'Bearer ' + K, 'Content-Type': 'application/json', 'User-Agent': 'mp7-cli/1.0'}
API = 'https://sendflow.pro/sendapi'; IMG = os.path.join(RAIZ, 'copy/grupo/imagens/')
ATUAL, ANTIGA, CONTA, GID = 'si6SBdiSe3eveUb72fyi', '8kFj8iqyPWnxCrznl56O', 'fbnqSY0T1CGeOGEFKTiw', '120363432519155627'
ANTIGOS, TESTE = ['120363406435510968', '120363425846547170'], ['120363429415872728']
ORDEM = [('11h57', 'Mais uma chance', 'jrp_grupo_dia4_1157.mp4'), ('12h57', 'ENQUETE', None), ('14h57', 'Quem da sua família precisa ver', 'jrp_grupo_dia4_1457.mp4'),
         ('16h57', 'ENQUETE', None), ('18h27', 'Daqui a pouco', 'jrp_grupo_dia4_1827.mp4'), ('19h27', 'Começou', 'jrp_grupo_dia4_1927.mp4'),
         ('19h42', 'Ainda dá tempo', 'jrp_grupo_dia4_1942.mp4'), ('20h09', 'Cadê você?', 'jrp_grupo_dia4_2009.mp4')]
def call(m, u, b=None, h=H, raw=None):
    r = urllib.request.Request(u, raw if raw is not None else (json.dumps(b).encode() if b is not None else None), h, method=m)
    try: return json.loads(urllib.request.urlopen(r, timeout=120).read() or b'{}')
    except urllib.error.HTTPError as e: print('ERRO', e.code, u, e.read()[:300], flush=True); sys.exit(1)
def sobe(n):
    u = call('POST', API + '/media/upload-url', {'contentType': 'video/mp4', 'fileName': n})['uploadUrl']
    return call('PUT', u, h={'Content-Type': 'application/octet-stream', 'User-Agent': 'mp7-cli/1.0'}, raw=open(IMG + n, 'rb').read())['data']['url']
def bloco(hora):
    md = open(os.path.join(RAIZ, 'copy/grupo/dia4.md')).read()
    return re.search(r'## ' + hora + r' ·.*?```\n(.*?)\n```', md, re.S).group(1)
def msg(hora, gif):
    t = bloco(hora)
    if gif is None:  # enquete: 1ª linha é a pergunta, as outras "( ) opção"
        l = t.splitlines(); return {'type': 'pollMessage', 'message': {'poll': {'name': l[0], 'values': [x[4:] for x in l[1:]], 'selectableCount': 1}}}
    return {'type': 'videoMessage', 'message': {'video': {'url': sobe(gif)}, 'caption': t, 'gifPlayback': True}}
if sys.argv[1:] == ['teste']:
    ms = [{'type': 'extendedTextMessage', 'message': {'text': '*TESTE · ALP · 10/12 · nova oportunidade*\nRégua do Dia 04 (19h30), horários no múltiplo de 3. Sem link da live ainda: [LINK] nas peças de 18h27 em diante.'}}]
    for h, nome, gif in ORDEM:
        ms += [{'type': 'extendedTextMessage', 'message': {'text': f'— {h} · {nome} —'}}, msg(h, gif)]
    r = call('POST', API + '/actions/send-messages', {'releaseId': ANTIGA, 'accountsFrom': 'accounts', 'accounts': [CONTA], 'to': {'type': 'groups', 'ids': TESTE}, 'data': {'messages': ms}})
    print('teste grupo', r)
