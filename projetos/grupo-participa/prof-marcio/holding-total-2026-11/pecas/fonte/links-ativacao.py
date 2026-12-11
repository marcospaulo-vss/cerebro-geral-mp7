"""HT33, Ativação dos compradores e convite aos aptos a renovar o THB (16/11): links rastreados no Switchy (o.holdingtotal.com.br).
Slug com cara de copy + sufixo do canal (-ap API, -e e-mail, -g grupo). UTM e sck por canal.
Uso: python3 -I links-ativacao.py"""
import json, os, time, urllib.request, urllib.error
K = open(os.path.expanduser('~/.config/switchy/api_key')).read().strip()
GRUPO = 'https://sndflw.com/i/KFHgyVwFyMlb8avQxDfj'
OBVIO = 'https://holdingtotal.obv.io/login'
AK1 = 'https://holdingtotal.com.br/imersao/ak1/vsl/'
CAN = {'ap': ('api', 'infobip'), 'e': ('email', 'activecampaign'), 'g': ('grupo', 'sendflow')}
def u(base, slug, c, peca):
    src, fer = CAN[c]
    q = f'utm_source={src}&utm_medium=mensageria&utm_campaign=holding-total-2026-11&utm_content={slug}&sck={fer}|{src}|ht33-{peca}|{slug}|'
    return base + ('&' if '?' in base else '?') + q
L = [('entre-no-grupo-da-imersao-ap', GRUPO, 'ap', 'ativacao', False), ('entre-no-grupo-da-imersao-e', GRUPO, 'e', 'ativacao', False),
     ('faca-seu-checkin-ap', OBVIO, 'ap', 'ativacao', False), ('faca-seu-checkin-e', OBVIO, 'e', 'ativacao', False), ('faca-seu-checkin-g', OBVIO, 'g', 'checkin', False),
     ('volte-para-o-holding-total-ap', AK1, 'ap', 'convite-thb', True), ('volte-para-o-holding-total-e', AK1, 'e', 'convite-thb', True)]
for slug, base, c, peca, utm in L:
    dest = u(base, slug, c, peca) if utm else base  # SendFlow e Óbvio sem query (login e convite não precisam; o clique fica no Switchy)
    b = {'link': {'domain': 'o.holdingtotal.com.br', 'id': slug, 'url': dest, 'title': f'HT33 {peca} · {slug}', 'tags': ['holding-total-2026-11', peca, CAN[c][0]]}}
    q = urllib.request.Request('https://api.switchy.io/v1/links/create', data=json.dumps(b).encode(), headers={'Api-Authorization': K, 'Content-Type': 'application/json', 'User-Agent': 'ht33-mensageria'}, method='POST')
    try: urllib.request.urlopen(q, timeout=60); print('ok', slug, '→', dest, flush=True)
    except urllib.error.HTTPError as e: print('ERRO', slug, e.code, e.read()[:150], flush=True)
    time.sleep(0.4)
