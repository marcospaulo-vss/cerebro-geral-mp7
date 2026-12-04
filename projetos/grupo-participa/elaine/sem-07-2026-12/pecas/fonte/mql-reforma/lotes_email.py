"""Lotes do e-mail dos MQLs (lógica do Arthur 04/12): 1 = já clicou em algum e-mail, 2 = só abriu, 3 = demais.
Ids pela v3 (lista 767), last_open_date/last_click_date pela v1 contact_list full=1 (50 por chamada, ~15 s cada).
Saída fora do git: ~/.local/share/sem07-mql/lotes.json; tela só contagens."""
import json, os, time, urllib.request, urllib.parse
W = os.path.expanduser('~/.local/share/sem07-mql'); ids = json.load(open(f'{W}/ac_ids.json'))
B = open(os.path.expanduser('~/.config/activecampaign/base_url')).read().strip().rstrip('/'); K = open(os.path.expanduser('~/.config/activecampaign/api_key')).read().strip()
def j(u, h={}): return json.load(urllib.request.urlopen(urllib.request.Request(B + u, headers=h), timeout=180))
cs, o = [], 0
while True:
    d = j(f'/api/3/contacts?listid={ids["lista"]}&limit=100&offset={o}', {'Api-Token': K})['contacts']
    if not d: break
    cs += [c['id'] for c in d]; o += 100
cs = list(dict.fromkeys(cs)); print('contatos', len(cs), flush=True)
def ok(d): return bool(d) and not str(d).startswith('0000')
L = {'1': [], '2': [], '3': []}
for i in range(0, len(cs), 50):
    q = urllib.parse.urlencode({'api_key': K, 'api_action': 'contact_list', 'api_output': 'json', 'ids': ','.join(cs[i:i+50]), 'full': 1})
    d = j('/admin/api.php?' + q)
    for x in (x for k, x in d.items() if k.isdigit()):
        l = '1' if ok(x.get('last_click_date')) else '2' if ok(x.get('last_open_date')) else '3'
        L[l].append({'id': x['id'], 'email': x['email']})
    print(i + 50, {k: len(v) for k, v in L.items()}, flush=True)
json.dump(L, open(f'{W}/lotes.json', 'w')); print('FIM', {k: len(v) for k, v in L.items()})
