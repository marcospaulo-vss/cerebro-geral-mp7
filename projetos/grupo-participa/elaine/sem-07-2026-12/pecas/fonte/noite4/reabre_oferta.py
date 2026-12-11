"""tipo: script · atualizado: 2026-12-10
Recria a oferta da noite segurada às 20h29 (ordem do Marcos 21h00: "pode mandar o carrinho aberto e agendar o resto"). Lê ~/.local/share/sem-07/oferta-segurada-1010.json
(ações canceladas): a das 20h57 sai agora; as outras voltam no horário original. Mesmo público e conta de antes. Registro ~/.local/share/sem-07/oferta-reaberta-1010.json"""
import json, os, sys, time, urllib.request, urllib.error, datetime as dt
sys.dont_write_bytecode = True; H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H); sys.path.insert(0, H + '/..'); sys.argv = ['x']
import envio as E
LS = os.path.expanduser('~/.local/share/sem-07/'); O = json.load(open(LS + 'oferta-segurada-1010.json'))
REG = LS + 'oferta-reaberta-1010.json'; R = json.load(open(REG)) if os.path.exists(REG) else {}
K = open(os.path.expanduser('~/.config/sendflow/api_key')).read().strip()
def get(i): return json.loads(urllib.request.urlopen(urllib.request.Request('https://sendflow.pro/sendapi/actions/' + i, headers={'Authorization': 'Bearer ' + K, 'User-Agent': 'curl/8.7.1'}), timeout=60).read())
M = json.load(open(os.path.expanduser('~/.local/share/sem07-mql/grupos_mapa.json'))); adm = {g['gid']: g['admins'] for v in M.values() for g in v}; PL = {}
for x in json.load(open(LS + 'artes-grupos/plano.json')):
    if x['pub'] == 'elaine':
        for g in x['gids']:
            if '0541' in adm.get(g, []): PL.setdefault(x['release'], []).append(g)
CONTA = {'0541': E.C0541, '1410': '2a8oyMqu4Gd99qnPSEnw', '6247': 'vVoude95IiyDikOvb9fI'}
agora = dt.datetime.now(dt.timezone.utc)
for a in sorted(O, key=lambda a: a.get('scheduledTo') or '2026-12-11T00:00:00Z'):
    i = a['id']
    if i in R: continue
    if 'messages' not in a: a = dict(get(i), acc=a['acc']); time.sleep(3)
    q = dt.datetime.fromisoformat(a['scheduledTo'].replace('Z', '+00:00')); h = (q - dt.timedelta(hours=3)).strftime('%H:%M')
    rel = a['releaseId']; conta = CONTA[a['acc']]
    if rel == E.REL: to = {'type': 'groups', 'ids': E.GRUPOS}
    elif rel in PL and a['acc'] == '0541': to = {'type': 'groups', 'ids': PL[rel]}
    else: to = {'type': 'release', 'ids': [rel]}
    b = {'releaseId': rel, 'accountsFrom': 'accounts', 'accounts': [conta], 'to': to, 'data': {'messages': [{'type': m['type'], 'message': m['message']} for m in a['messages']]},
         'options': {'shippingSpeed': 'custom', 'customShippingSpeed': {'min': 15, 'max': 30}}}
    if q - agora > dt.timedelta(minutes=3): b['scheduledTo'] = a['scheduledTo']; quando = h
    else: quando = 'agora (era ' + h + ')'
    R[i] = {'hora': quando, 'rel': rel, 'conta': a['acc'], 'alvo': to['type'], 'n': len(to['ids']), 'nova': E.sf('actions/send-messages', b).get('id')}
    json.dump(R, open(REG, 'w'), indent=1); print(R[i], flush=True); time.sleep(4)
