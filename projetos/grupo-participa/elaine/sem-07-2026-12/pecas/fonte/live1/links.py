"""Links curtos da live 1 no Switchy (domínio da Elaine). Antes do link da live existir, apontam para o canal; --live troca o destino dos 6.
Uso: python3 -I links.py --criar | --live <id do vídeo> | --ver"""
import json, os, re, sys, time, urllib.request
sys.dont_write_bytecode = True; a = sys.argv[1:]; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); sys.argv = ['x']; import pecas as P
K = open(os.path.expanduser('~/.config/switchy/api_key')).read().strip(); H = {'Api-Authorization': K, 'Content-Type': 'application/json', 'User-Agent': 'mensageria'}; DOM = 'o.guardioesdolegado.com.br'
def req(u, b, m='POST'): return json.loads(urllib.request.urlopen(urllib.request.Request(u, data=json.dumps(b).encode(), headers=H, method=m), timeout=60).read() or b'{}')
def ver(): return {l['id']: l for l in req('https://graphql.switchy.io/v1/graphql', {'query': 'query($i:[String!]){links(where:{domain:{_eq:"%s"},id:{_in:$i}}){id uniq url clicks}}' % DOM, 'variables': {'i': list(P.SLUG.values())}})['data']['links']}
def utm(c): k = 'infobip' if c.startswith('api') else 'activecampaign'; return f"utm_source={k}&utm_medium={'api' if k == 'infobip' else 'email'}&utm_campaign=sem-07-2026-12&utm_content={c}"
if __name__ == '__main__':
    if a[0] == '--criar':
        ja = ver()
        for c, s in P.SLUG.items():
            if s in ja: print('já existe', s, ja[s]['url']); continue
            req('https://api.switchy.io/v1/links/create', {'link': {'domain': DOM, 'id': s, 'url': 'https://www.youtube.com/@elainemontenegro?' + utm(c), 'title': f'sem-07 · live 1 · {c}', 'tags': ['sem-07-2026-12', 'live-1']}}); print('criado', s); time.sleep(.5)
    if a[0] == '--live':
        assert re.fullmatch(r'[\w-]{11}', a[1]), 'id do vídeo com 11 caracteres'
        for c, s in P.SLUG.items(): req(f"https://api.switchy.io/v1/links/{ver()[s]['uniq']}", {'link': {'url': f'https://www.youtube.com/watch?v={a[1]}&{utm(c)}'}}, 'PUT'); time.sleep(.5)
    for s, l in ver().items(): print(s, l['uniq'], l['clicks'], l['url'])
