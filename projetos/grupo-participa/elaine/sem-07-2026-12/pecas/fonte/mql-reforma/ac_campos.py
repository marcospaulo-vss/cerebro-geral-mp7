import json, os, time, urllib.request, urllib.error
W = os.path.expanduser('~/.local/share/sem07-mql')
B = open(os.path.expanduser('~/.config/activecampaign/base_url')).read().strip().rstrip('/'); K = open(os.path.expanduser('~/.config/activecampaign/api_key')).read().strip()
H = {'Api-Token': K, 'Content-Type': 'application/json'}
def rq(m, u, b=None):
    for t in range(6):
        try:
            with urllib.request.urlopen(urllib.request.Request(B + u, data=json.dumps(b).encode() if b else None, method=m, headers=H), timeout=120) as x: return json.loads(x.read() or b'{}')
        except urllib.error.HTTPError as e:
            if e.code == 429: time.sleep(3); continue
            raise RuntimeError(f'{e.code} {e.read()[:400]}')
F = {'MQL_ASSUNTO': 'assunto', 'MQL_SAUDACAO': 'saudacao', 'MQL_ABERTURA': 'abertura', 'MQL_IMOVEIS': 'imoveis', 'MQL_HERDEIROS': 'herdeiros', 'MQL_OBJETIVO': 'objetivo', 'MQL_LINK': 'link'}
S = f'{W}/ac_ids.json'; ids = json.load(open(S)) if os.path.exists(S) else {}
for tag in F:
    if tag in ids: continue
    f = rq('POST', '/api/3/fields', {'field': {'type': 'textarea' if tag != 'MQL_LINK' else 'text', 'title': f'[sem-07] {tag}', 'perstag': tag, 'visible': 1}})['field']
    rq('POST', '/api/3/fieldRels', {'fieldRel': {'field': f['id'], 'relid': 0}}); ids[tag] = int(f['id']); json.dump(ids, open(S, 'w'))
if 'lista' not in ids:
    ids['lista'] = int(rq('POST', '/api/3/lists', {'list': {'name': '[sem-07-2026-12] MQL reforma · convite calculadora (04/12)', 'stringid': 'sem-07-2026-12-mql-reforma',
        'sender_url': 'https://guardioesdolegado.com.br/reforma/', 'sender_reminder': 'Você recebe este e-mail porque se inscreveu em um Seminário ou live da Dra. Elaine Montenegro.'}})['list']['id']); json.dump(ids, open(S, 'w'))
print('ids', ids)
E = json.load(open(f'{W}/email.json'))
for d in E:
    if d['netos']: d['herdeiros'] = d['herdeiros'] + ' ' + d['netos']
n = 0
for i in range(0, len(E), 250):
    cs = [{'email': d['email'], **({'first_name': d['first']} if d['first'] else {}), 'subscribe': [{'listid': ids['lista']}],
           'fields': [{'id': ids[t], 'value': d[k]} for t, k in F.items()]} for d in E[i:i+250]]
    while True:
        try: rq('POST', '/api/3/import/bulk_import', {'contacts': cs, 'callback': None, 'exclude_automations': True}); n += len(cs); break
        except RuntimeError as e:
            t = str(e); j = json.loads(t[t.index("b'") + 2:-1].replace("\\'", "'")); bad = {f['contact'] for f in j['failureReasons']}
            print('pulados', len(bad)); cs = [c for k, c in enumerate(cs) if k + 1 not in bad]
    time.sleep(0.5)
print('importados', n)
