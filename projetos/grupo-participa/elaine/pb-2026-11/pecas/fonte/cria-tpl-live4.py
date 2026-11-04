"""Live 4 (04/11): links no Switchy e templates de API, no 2976, para os 3 momentos (hoje, 1 hora, ao vivo) e 3 públicos (no grupo → live, fora VIP e fora GERAL → grupo).
Versão a: link no corpo e no botão; versão b: só no botão. Sem botão de sair; a saída fica no rodapé. Uso: python3 -I cria-tpl-live4.py [--status]"""
import json, os, sys, time, urllib.request
IB, IK, FROM = os.environ['INFOBIP_BASE_URL'], os.environ['INFOBIP_API_KEY'], '5521977052976'
H = {'Authorization': 'App ' + IK, 'Accept': 'application/json'}
if '--status' in sys.argv:
    d = json.load(urllib.request.urlopen(urllib.request.Request(f'{IB}/whatsapp/2/senders/{FROM}/templates', headers=H), timeout=60))
    for t in sorted(d['templates'], key=lambda t: t['name']):
        if t['name'].startswith('pb_2026_11_l4_'): print(t['name'], t['status'], t['category'])
    sys.exit()
KS = open(os.path.expanduser('~/.config/switchy/api_key')).read().strip()
YT, VIP, GERAL = 'https://www.youtube.com/watch?v=hp8sm-HKxLs', 'https://sndflw.com/i/patrimonio-brasil', 'https://sndflw.com/i/leLpKuo5JJnax63biG07'
GIST = 'https://gist.githubusercontent.com/marcospaulo-vss/e09793edc0d59dcf45f504d949a8b8b7/raw/pb_aq_live4_%s_f5.jpg'
DOM = 'https://o.patrimoniobrasil.com.br/'
LIVE = 'a 4ª e última live da Semana de Aquecimento do Seminário Patrimônio Brasil'
NOMES = 'Bruno Couto, Bernadete Cardoso e Anthony Sodré'
TEMA = 'Tema: "Como a reforma tributária muda o imposto que seus filhos vão pagar?"'
ABRE = {'hoje': f'{{{{1}}}}, hoje, às 19h30 (horário de Brasília), acontece {LIVE}, com {NOMES}.',
        '1hora': f'{{{{1}}}}, falta 1 hora: às 19h30 (horário de Brasília) começa {LIVE}, com {NOMES}.',
        'aovivo': f'{{{{1}}}}, começou agora, ao vivo no YouTube, {LIVE}, com {NOMES}.'}
F5 = 'Faltam 5 dias para o Seminário, dias 09, 10 e 11/11, às 19h30.'
def texto(m, pub, link):
    if pub == 'grupo': meio, fim = f'{TEMA}\n\n{F5}', 'O acesso à transmissão está no botão abaixo'
    else: meio, fim = f'{F5} Sua inscrição está confirmada, mas os avisos e o link das aulas saem pelo grupo oficial, e você ainda não entrou.', 'Toque no botão abaixo'
    return f'{ABRE[m]}\n\n{meio}\n\n{fim}' + (f' ou use o link:\n{link}' if link else '.')
for m in ('hoje', '1hora', 'aovivo'):
    for pub, dest, bot in (('grupo', YT, 'Assistir à live'), ('vip', VIP, 'Entrar no grupo'), ('geral', GERAL, 'Entrar no grupo')):
        slug = f'live4-{m}-{pub}'; link = DOM + slug
        req = urllib.request.Request('https://api.switchy.io/v1/links/create', data=json.dumps({'link': {'domain': 'o.patrimoniobrasil.com.br', 'id': slug, 'url': dest, 'title': f'Live 4 · {m} · {pub}', 'tags': ['pb-2026-11', 'live4']}}).encode(), headers={'Api-Authorization': KS, 'Content-Type': 'application/json'}, method='POST')
        try: urllib.request.urlopen(req, timeout=60); print('link', slug)
        except urllib.error.HTTPError as e: print('link', slug, e.code, e.read().decode()[:120])
        for v, corpo in (('a', texto(m, pub, link)), ('b', texto(m, pub, None))):
            nome = f'pb_2026_11_l4_{m}_{pub}_{v}'
            body = {'name': nome, 'language': 'pt_BR', 'category': 'UTILITY', 'structure': {'header': {'format': 'IMAGE', 'example': GIST % m}, 'body': {'text': corpo, 'examples': ['Maria']},
                'footer': {'text': 'Para parar mensagens, digite SAIR.'}, 'buttons': [{'type': 'URL', 'text': bot, 'url': link}], 'type': 'MEDIA'}}
            r = urllib.request.Request(f'{IB}/whatsapp/2/senders/{FROM}/templates', data=json.dumps(body).encode(), method='POST', headers={**H, 'Content-Type': 'application/json'})
            try:
                with urllib.request.urlopen(r, timeout=60) as x: d = json.loads(x.read()); print(nome, x.status, d.get('status'), d.get('category'))
            except urllib.error.HTTPError as e: print(nome, e.code, e.read().decode()[:300])
            time.sleep(1)
