"""Onboarding do PB no Infobip 2976 (04/11): link do grupo já na primeira mensagem, sem a palavra proibida.
u1: botão de URL + Acessar material + Parar mensagens. u2: só os 2 botões de resposta (reserva, se u1 sair Marketing).
Uso: python3 -I cria-tpl-onboarding.py"""
import json, os, urllib.request, urllib.error
IB = 'https://' + os.environ['INFOBIP_BASE_URL'].removeprefix('https://')
H = {'Authorization': 'App ' + os.environ['INFOBIP_API_KEY'], 'Content-Type': 'application/json', 'Accept': 'application/json'}
SW = {'Api-Authorization': open(os.path.expanduser('~/.config/switchy/api_key')).read().strip(), 'Content-Type': 'application/json'}
FROM = '5521977052976'
IMG = 'https://gist.githubusercontent.com/marcospaulo-vss/e09793edc0d59dcf45f504d949a8b8b7/raw/pb_on_inscricao_v2.jpg'
DOM = 'https://o.patrimoniobrasil.com.br/'
PUB = {'mql': ('on-grupo-vip', 'https://sndflw.com/i/ghhxTMHVdshxNiFkDs6r'), 'ak1': ('on-grupo-geral', 'https://sndflw.com/i/leLpKuo5JJnax63biG07')}
def corpo(link):
    return ('Olá, {{1}}! Sua inscrição no Patrimônio Brasil está confirmada.\n\n'
            f'*Para entrar no grupo oficial no WhatsApp, clique em*: {link}\n\n'
            'Os links de acesso às transmissões e os avisos referentes à sua inscrição serão enviados pelo grupo.\n\n'
            'Para receber o material, toque em Acessar material.')
QR = [{'type': 'QUICK_REPLY', 'text': 'Acessar material'}, {'type': 'QUICK_REPLY', 'text': 'Parar mensagens'}]
for pub, (slug, dest) in PUB.items():
    link = DOM + slug
    req = urllib.request.Request('https://api.switchy.io/v1/links/create', data=json.dumps({'link': {'domain': 'o.patrimoniobrasil.com.br', 'id': slug, 'url': dest, 'title': f'[pb-2026-11] onboarding {pub}'}}).encode(), headers=SW, method='POST')
    try: urllib.request.urlopen(req, timeout=60); print('link', slug, 'criado')
    except urllib.error.HTTPError as e: print('link', slug, e.code, e.read().decode()[:160])
    for v, bot in (('u1', QR + [{'type': 'URL', 'text': 'Entrar no grupo', 'url': link}]), ('u2', QR)):
        nome = f'pb_2026_11_on_{pub}_{v}'
        body = {'name': nome, 'language': 'pt_BR', 'category': 'UTILITY', 'structure': {'header': {'format': 'IMAGE', 'example': IMG}, 'body': {'text': corpo(link), 'examples': ['Maria']}, 'buttons': bot, 'type': 'MEDIA'}}
        r = urllib.request.Request(f'{IB}/whatsapp/2/senders/{FROM}/templates', data=json.dumps(body).encode(), method='POST', headers=H)
        try:
            with urllib.request.urlopen(r, timeout=60) as x: d = json.loads(x.read()); print(nome, x.status, d.get('status'), d.get('category'))
        except urllib.error.HTTPError as e: print(nome, e.code, e.read().decode()[:400])
