"""Onboarding do PB no Infobip 2976: 1ª mensagem avisa que falta entrar no grupo. Dois botões: Entrar no grupo (link) e Acessar material (abre a janela de 24 h).
u3 e u4 só mudam a frase do meio; fica a que voltar Utilidade. Uso: python3 -I cria-tpl-onboarding.py"""
import json, os, urllib.request, urllib.error
IB = 'https://' + os.environ['INFOBIP_BASE_URL'].removeprefix('https://')
H = {'Authorization': 'App ' + os.environ['INFOBIP_API_KEY'], 'Content-Type': 'application/json', 'Accept': 'application/json'}
FROM = '5521977052976'
IMG = 'https://gist.githubusercontent.com/marcospaulo-vss/e09793edc0d59dcf45f504d949a8b8b7/raw/pb_on_inscricao_v3.jpg'
DOM = 'https://o.patrimoniobrasil.com.br/'
PUB = {'mql': 'on-grupo-vip', 'ak1': 'on-grupo-geral'}
MEIO = {'u3': 'Falta só um passo: entrar no grupo oficial no WhatsApp. Os links de acesso às transmissões e os avisos referentes à sua inscrição serão enviados pelo grupo.',
        'u4': 'Os links de acesso às transmissões e os avisos referentes à sua inscrição serão enviados pelo grupo oficial no WhatsApp.'}
for pub, slug in PUB.items():
    link = DOM + slug
    for v, meio in MEIO.items():
        nome = f'pb_2026_11_on_{pub}_{v}'
        corpo = f'Olá, {{{{1}}}}! Sua inscrição no Patrimônio Brasil está confirmada.\n\n{meio}\n\n*Para entrar no grupo clique em*: {link}'
        body = {'name': nome, 'language': 'pt_BR', 'category': 'UTILITY', 'structure': {'header': {'format': 'IMAGE', 'example': IMG}, 'body': {'text': corpo, 'examples': ['Maria']}, 'footer': {'text': 'Para parar mensagens, digite SAIR.'}, 'buttons': [{'type': 'URL', 'text': 'Entrar no grupo', 'url': link}, {'type': 'QUICK_REPLY', 'text': 'Acessar material'}], 'type': 'MEDIA'}}
        r = urllib.request.Request(f'{IB}/whatsapp/2/senders/{FROM}/templates', data=json.dumps(body).encode(), method='POST', headers=H)
        try:
            with urllib.request.urlopen(r, timeout=60) as x: d = json.loads(x.read()); print(nome, x.status, d.get('status'), d.get('category'))
        except urllib.error.HTTPError as e: print(nome, e.code, e.read().decode()[:400])
