"""Grupos antigos da Elaine na 3ª noite (09/12), pelo 0541, mesmo método da 2ª noite (antigos/noite2.py): GIDs onde o 0541 é admin (grupos_mapa + plano), por campanha.
Ordem do Marcos 20h12 ("envie de forma segura"): G061 ainda dá tempo agora e G063 às 20:27. Link -ga próprio. Uso: teste | agora G061 | agendar G063 20:27. Log antigos-n3.jsonl"""
import json, os, sys, time, urllib.request, urllib.error, datetime as dt
sys.dont_write_bytecode = True; HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE + '/../noite3'); import pecas as P
K = open(os.path.expanduser('~/.config/sendflow/api_key')).read().strip(); H = {'Authorization': 'Bearer ' + K, 'Content-Type': 'application/json', 'User-Agent': 'curl/8.7.1', 'Accept': '*/*'}
C0541 = 'KQXPt5wwslHavxEWlJJ7'; LOG = os.path.expanduser('~/.local/share/sem-07/antigos-n3.jsonl')
OPT = {'shippingSpeed': 'custom', 'customShippingSpeed': {'min': 15, 'max': 30}, 'customChunkSize': 20, 'customChunkIntervalRange': {'min': 1, 'max': 2}}
ga = lambda i: P.GRUPO_TODOS[i][1][:-2] + '-ga'
def msg(i):
    t = P.texto_grupo(i).replace(P.L(P.GRUPO_TODOS[i][1]), 'https://o.guardioesdolegado.com.br/' + ga(i)); assert ga(i) in t
    return [{'type': 'videoMessage', 'message': {'video': {'url': P.video(i)}, 'gifPlayback': True, 'caption': t}}]
def rq(b):
    try: return json.loads(urllib.request.urlopen(urllib.request.Request('https://sendflow.pro/sendapi/actions/send-messages', json.dumps(b).encode(), H), timeout=120).read())
    except urllib.error.HTTPError as e: print('ERRO', e.code, e.read().decode()[:300], flush=True); return {}
M = json.load(open(os.path.expanduser('~/.local/share/sem07-mql/grupos_mapa.json'))); adm = {g['gid']: g['admins'] for r in M.values() for g in r}
plano = {}
for x in json.load(open(os.path.expanduser('~/.local/share/sem-07/artes-grupos/plano.json'))):
    if x['pub'] != 'elaine': continue
    for g in x['gids']:
        if '0541' in adm.get(g, []): plano.setdefault(x['release'], []).append(g)
a = sys.argv[1:]
print('plano', {r[:4]: len(g) for r, g in plano.items()}, 'total', sum(map(len, plano.values())))
if a[0] == 'teste': print('teste', rq({'releaseId': 'JdyS5RoWxQk57twFG9Im', 'accountsFrom': 'accounts', 'accounts': [C0541], 'to': {'type': 'groups', 'ids': ['120363409772085182']}, 'data': {'messages': msg(a[1])}}).get('id'))
elif a[0] in ('agora', 'agendar'):
    i = a[1]; feitos = {(j.get('peca'), j['rel']) for j in map(json.loads, open(LOG))} if os.path.exists(LOG) else set()
    for rel, gids in plano.items():
        if (i + '-elaine', rel) in feitos: print('já', i, rel); continue
        b = {'releaseId': rel, 'accountsFrom': 'accounts', 'accounts': [C0541], 'to': {'type': 'groups', 'ids': gids}, 'data': {'messages': msg(i)}, 'options': OPT}
        if a[0] == 'agendar': b['scheduledTo'] = f'2026-12-09T{a[2]}:00-03:00'
        r = rq(b); open(LOG, 'a').write(json.dumps({'peca': i + '-elaine', 'pub': 'elaine', 'rel': rel, 'conta': '0541', 'grupos': len(gids), 'acao': r.get('id'), 'agendado': a[2] if len(a) > 2 else 'agora', 'quando': time.strftime('%F %T')}) + '\n')
        print(i, rel[:4], len(gids), r.get('id'), flush=True); time.sleep(5)
