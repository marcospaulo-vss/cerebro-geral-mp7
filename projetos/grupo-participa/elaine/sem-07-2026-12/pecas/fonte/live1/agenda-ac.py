"""Agenda no próprio ActiveCampaign (lista 732, horário de Brasília) um e-mail da live 1 já testado. Uso: python3 -I agenda-ac.py <email-NN> "AAAA-MM-DD HH:MM" """
import json, os, sys, time, urllib.parse, urllib.request
sys.dont_write_bytecode = True; cod, quando = sys.argv[1:3]; D = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, D); sys.argv = ['x']; import pecas as P, links as L
C = os.path.expanduser('~/.config/activecampaign/'); U = open(C + 'base_url').read().strip().rstrip('/'); K = open(C + 'api_key').read().strip(); I = json.load(open(os.path.expanduser('~/.local/share/sem-07/ac-live1.json')))
def v3(r): return json.loads(urllib.request.urlopen(urllib.request.Request(U + '/api/3/' + r, headers={'Api-Token': K}), timeout=90).read())
def v1(a, d): return json.load(urllib.request.urlopen(urllib.request.Request(f'{U}/admin/api.php?api_action={a}&api_output=json', data=urllib.parse.urlencode(d).encode(), headers={'Api-Token': K}), timeout=150))
assert not os.path.exists(os.path.expanduser('~/.local/share/sem-07/PAUSADO')), 'PAUSADO'
assert time.mktime(time.strptime(quando, '%Y-%m-%d %H:%M')) - time.time() > 600, 'menos de 10 min'
assert 'watch?v=' in L.ver()[P.SLUG[cod]]['url']; mid = I[cod][1]; m = v3(f'messages/{mid}')['message']; assert P.SLUG[cod] in m['html'] and m['subject'] == P.EMAIL[cod][1]
NOME = f'[sem-07-2026-12] E-MAIL · {cod} · LIVE 1 · {P.EMAIL[cod][0]}'
def existe(): return [x for x in v3('campaigns?limit=15&orders[id]=DESC')['campaigns'] if x['name'] == NOME]
assert not existe(), 'já existe'
open(os.path.expanduser(f'~/.local/share/sem-07/{cod}.enviado'), 'x').write('agendado no AC ' + quando)  # o Mac não manda mais
try: r = v1('campaign_create', {'type': 'single', 'name': NOME, 'status': '1', 'public': '0', 'tracklinks': 'all', 'trackreads': '1', 'htmlunsub': '1', 'sdate': quando + ':00', 'p[732]': '732', f'm[{mid}]': '100'}); print(r.get('result_message'))
except Exception as x: print('erro', repr(x)); time.sleep(20)
for c in existe(): print(c['id'], 'status', c['status'], c['name'], 'sdate', c['sdate'], 'enviados', c['send_amt'])
