"""API da 2ª noite (08/12) por base: B1 assistiu ontem (presentes_u1), B2 inscrito ausente (ausentes_u2), B3 MQL Rio não inscrito (convite_u3).
Uso: python3 -I noite2/api_n2.py links | teste [B1 B2 B3]. Teste vai para o 1203 (Marcos) e ~/.config/infobip/teste_extra (Arthur)."""
import os, sys, json, time, urllib.request, urllib.error
ler = lambda f: open(os.path.expanduser(f)).read().strip()
IB, IK = os.environ['INFOBIP_BASE_URL'], os.environ['INFOBIP_API_KEY']; FROM = ler('~/.config/infobip/remetente_1864'); SK = ler('~/.config/switchy/api_key')
H = {'Authorization': 'App ' + IK, 'Content-Type': 'application/json', 'Accept': 'application/json'}; TAG = 'sem-07-2026-12'
LIVE2 = 'https://youtube.com/live/8Ovc6KrWNfw'; CENTRAL = 'https://guardioesdolegado.com.br/central'
G = 'https://gist.githubusercontent.com/marcospaulo-vss/1c89371002c9c25152b83e65431d2ef5/raw/sem_07_n2_{}_api.jpg'
B = {'B1': ('sem_07_2026_12_n2_presentes_u1', 'a-continuacao-de-ontem-ap', LIVE2, 'presentes'),
     'B2': ('sem_07_2026_12_n2_ausentes_u2', 'ainda-da-tempo-hoje-ap', LIVE2, 'ausentes'),
     'B3': ('sem_07_2026_12_n2_convite_u3', 'como-evitar-o-inventario-ap', CENTRAL, 'convite')}
def post(u, b, h): return json.load(urllib.request.urlopen(urllib.request.Request(u, json.dumps(b).encode(), h), timeout=90))
def msg(k, to, nome, cb):
    tpl, slug, _, img = B[k]
    return {'from': FROM, 'to': to, 'callbackData': cb, 'content': {'templateName': tpl, 'language': 'pt_BR', 'templateData': {
        'body': {'placeholders': [nome]}, 'header': {'type': 'IMAGE', 'mediaUrl': G.format(img)}, 'buttons': [{'type': 'URL', 'parameter': slug}]}}}
modo = sys.argv[1]; ks = sys.argv[2:] or list(B)
if modo == 'links':
    for k in ks:
        tpl, s, dest, img = B[k]
        b = {'link': {'domain': 'o.guardioesdolegado.com.br', 'id': s, 'url': f'{dest}?utm_source=infobip&utm_medium=api&utm_campaign={TAG}&utm_content=n2-{img}', 'title': f'sem-07 · noite 2 · api · {k} {img}', 'tags': [TAG, 'cpl-2', 'api']}}
        try: print(k, s, post('https://api.switchy.io/v1/links/create', b, {'Api-Authorization': SK, 'Content-Type': 'application/json', 'User-Agent': 'mensageria'}).get('url', 'ok'))
        except urllib.error.HTTPError as e: print(k, s, e.code, e.read()[:200])
elif modo == 'teste':
    ex = [x.strip() for x in open(os.path.expanduser('~/.config/infobip/teste_extra')) if x.strip()]
    for k in ks:
        m = [msg(k, ''.join(c for c in ler('~/.config/infobip/teste_1203') if c.isdigit()), 'Marcos', f'teste-{TAG}-n2-{k}')] + [msg(k, x, 'Arthur', f'teste-{TAG}-n2-{k}') for x in ex]
        r = post(f'{IB}/whatsapp/1/message/template', {'messages': m, 'bulkId': f'teste-{TAG}-n2-{k}-{int(time.time())}'}, H)
        print(k, [x['status']['groupName'] + '/' + x['status']['name'] for x in r['messages']])
