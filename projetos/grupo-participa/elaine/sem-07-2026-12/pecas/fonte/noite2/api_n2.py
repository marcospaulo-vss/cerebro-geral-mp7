"""API da 2ª noite (08/12) por base: B1 assistiu ontem (presentes_u1), B2 inscrito ausente (ausentes_u2), B3 MQL Rio não inscrito (convite_u3); B3AV o mesmo B3 de novo durante a live, botão → live.
Uso: python3 -I noite2/api_n2.py links | teste [B1 B2 B3]. Teste vai para o 1203 (Marcos) e ~/.config/infobip/teste_extra (Arthur)."""
import os, sys, json, time, urllib.request, urllib.error
ler = lambda f: open(os.path.expanduser(f)).read().strip()
IB, IK = os.environ['INFOBIP_BASE_URL'], os.environ['INFOBIP_API_KEY']; FROM = ler('~/.config/infobip/remetente_1864'); SK = ler('~/.config/switchy/api_key')
H = {'Authorization': 'App ' + IK, 'Content-Type': 'application/json', 'Accept': 'application/json'}; TAG = 'sem-07-2026-12'
LIVE2 = 'https://youtube.com/live/8Ovc6KrWNfw'; CENTRAL = 'https://guardioesdolegado.com.br/central'
G = 'https://gist.githubusercontent.com/marcospaulo-vss/1c89371002c9c25152b83e65431d2ef5/raw/sem_07_n2_{}_api.jpg'
B = {'B1': ('sem_07_2026_12_n2_presentes_u1', 'a-continuacao-de-ontem-ap', LIVE2, 'presentes'),
     'B2': ('sem_07_2026_12_n2_ausentes_u2', 'ainda-da-tempo-hoje-ap', LIVE2, 'ausentes'),
     'B3': ('sem_07_2026_12_n2_convite_u3', 'como-evitar-o-inventario-ap', CENTRAL, 'convite'),
     # ordem do Marcos 19h58: MQL Rio de novo durante a live, botão direto para a live
     'B3AV': ('sem_07_2026_12_n2_convite_u3', 'esta-no-ar-agora-ap', LIVE2, 'convite')}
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
elif modo == 'enviar':
    # listas de ~/.local/share/sem-07/noite2/bases_victor.json (fora do git); B2 ganha quem se inscreveu depois da lista, B3 perde quem se inscreveu
    W = os.path.expanduser('~/.local/share/sem-07/'); assert not os.path.exists(W + 'PAUSADO'), 'PAUSADO'
    D = os.path.dirname(os.path.abspath(__file__)); F = open(os.path.join(D, '..', 'faltam3', 'f21.py')).read(); a0 = sys.argv; sys.argv = ['x', '--nada']; ns = {'__name__': 'f21'}; ns['ns'] = ns
    exec(F[:F.index("modo = sys.argv[1]")], ns); sys.argv = a0; ins = set(ns['alvo']('noite2-envio')[0])
    V = json.load(open(W + 'noite2/bases_victor.json')); v12 = {x['to'] for x in V['b1'] + V['b2']}
    L = {'B1': V['b1'], 'B2': V['b2'] + [{'to': t, 'n': ''} for t in sorted(ins - v12)], 'B3': [x for x in V['b3'] if x['to'] not in ins and x['to'] not in v12]}; L['B3AV'] = L['B3']
    vistos = set()
    for k in ks:
        cb = f'{TAG}-n2-{k}'
        with open(f'{W}{cb}.enviado', 'x') as f: f.write(time.strftime('%F %T'))
        alvo = [x for x in L[k] if x['to'] not in vistos and not vistos.add(x['to'])]
        m = [dict(msg(k, x['to'], (x.get('n') or '').split(' ')[0].title() or 'tudo bem', cb), notifyUrl='https://n8n.grupoparticipa.app.br/webhook/sem-07-entregas-7d04e6b9f218', notifyContentType='application/json') for x in alvo]
        ac = 0
        for i in range(0, len(m), 500):
            r = post(f'{IB}/whatsapp/1/message/template', {'messages': m[i:i+500], 'bulkId': cb + (f'-{i//500}' if i else '')}, H)
            ac += sum(1 for x in r['messages'] if x['status']['groupName'] == 'PENDING'); time.sleep(1)
        print(k, 'alvo', len(alvo), 'aceitos', ac, time.strftime('%H:%M:%S'))
