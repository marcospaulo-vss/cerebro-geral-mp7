"""Cria no Switchy os links próprios das peças da 2ª noite (destino em pecas.SLUGS, com UTM do canal). Uso: python3 -I links.py [--ver]"""
import json, os, sys, time, urllib.request
sys.dont_write_bytecode = True; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import pecas as P
K = open(os.path.expanduser('~/.config/switchy/api_key')).read().strip(); H = {'Api-Authorization': K, 'Content-Type': 'application/json', 'User-Agent': 'mensageria'}; DOM = 'o.guardioesdolegado.com.br'
def req(u, b, m='POST'): return json.loads(urllib.request.urlopen(urllib.request.Request(u, data=json.dumps(b).encode(), headers=H, method=m), timeout=60).read() or b'{}')
def ver(): return {l['id']: l for l in req('https://graphql.switchy.io/v1/graphql', {'query': 'query($i:[String!]){links(where:{domain:{_eq:"%s"},id:{_in:$i}}){id uniq url clicks}}' % DOM, 'variables': {'i': list(P.SLUGS)}})['data']['links']}
def utm(s): c = {'g': ('sendflow', 'grupo'), 'ap': ('infobip', 'api'), 'e': ('activecampaign', 'email')}[s.rsplit('-', 1)[1]]; return f'utm_source={c[0]}&utm_medium={c[1]}&utm_campaign=sem-07-2026-12&utm_content={s}'
if '--ver' not in sys.argv:
    ja = ver()
    for s, d in P.SLUGS.items():
        if s in ja: continue
        req('https://api.switchy.io/v1/links/create', {'link': {'domain': DOM, 'id': s, 'url': f'{d}?{utm(s)}', 'title': f'sem-07 · 2ª noite · {s}', 'tags': ['sem-07-2026-12', 'cpl-2']}}); time.sleep(.6)
for s, l in sorted(ver().items()): print(s, l['clicks'], l['url'][:60])
