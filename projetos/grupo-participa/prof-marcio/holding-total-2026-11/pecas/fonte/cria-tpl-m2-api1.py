"""HT33, Meteórico 2 ("A porta do ITBI"): M2-API-1-ALUNO (seg 16/11), bases 03 e 04, pelo 7946.
Cria os links rastreados (Switchy, um por base, direto para o grupo do meteórico no SendFlow) e o template.
O botão é de URL dinâmica (o.holdingtotal.com.br/{{1}}): o mesmo template serve às duas bases, e o slug vai no envio.
Uso: python3 -I cria-tpl-m2-api1.py [--links] [--tpl NOME CATEGORIA] [--status]"""
import json, os, sys, urllib.request, urllib.error
IB, IK = os.environ['INFOBIP_BASE_URL'], os.environ['INFOBIP_API_KEY']
IB = 'https://' + IB.replace('https://', '')
FROM = open(os.path.expanduser('~/.config/infobip/remetente_7946')).read().strip()
H = {'Authorization': 'App ' + IK, 'Accept': 'application/json'}
IMG = 'https://gist.githubusercontent.com/marcospaulo-vss/aa50813bc4a2fa1e52bae49a6da26a44/raw/ht33_m2_api1_migalhas.jpg'
GRUPO = 'https://sndflw.com/i/Ug2JIHCOL37YrulCTRbb'
LINKS = {'o-que-o-stf-decidiu-ap': 'm2-api-b03-ga1', 'o-que-o-stf-decidiu-2-ap': 'm2-api-b04-ga1'}
RODAPE = 'Para não receber mais, responda SAIR'
# Texto do painel (M2-API-1-ALUNO), exato.
ORIGINAL = ('Olá, {{1}}. Você faz ou fez parte do Time Holding Brasil, então vou direto ao ponto.\n\n'
 'Na sexta, o SBT News mostrou que a bancada do PT na Câmara propõe, para 2027, imposto sobre grandes fortunas e sobre dividendos. Quem tem patrimônio vai procurar um caminho legal para se organizar.\n\n'
 'Só que, em outubro, o STF decidiu uma coisa que quase ninguém entendeu. E, a partir disso, holding familiar vai ser uma das áreas mais promissoras do direito em 2027.\n\n'
 'Seu cliente vai ligar perguntando o que o STF decidiu. Quarta-feira, às 9h, eu explico essa decisão no meu grupo de WhatsApp e mostro onde ela entra no método que você já conhece. Quem estiver lá assiste primeiro.')
# Versão de aviso, no padrão que passou como Utilidade no M1 (ht33_m1_d3_video_v3): motivo do contato, data, hora e o acesso.
UTIL = ('Aviso: encontro no grupo do Prof. Marcio Carvalho de Sá na quarta-feira, 18/11, às 9h (horário de Brasília).\n\n'
 '{{1}}, você está recebendo este aviso porque faz ou fez parte do Time Holding Brasil.\n\n'
 'No encontro, o Prof. Marcio explica a decisão do STF de outubro sobre o ITBI na holding familiar e onde ela entra no método que você já conhece. A explicação acontece no grupo de WhatsApp.\n\n'
 'Para participar, entre no grupo pelo botão abaixo.')
LEAD = ('Olá, {{1}}. Aqui é o Prof. Marcio.\n\n'
 'Na sexta, o SBT News mostrou que a bancada do PT na Câmara propõe, para 2027, imposto sobre grandes fortunas e sobre dividendos. Quem tem patrimônio vai procurar um caminho legal para se organizar.\n\n'
 'Só que, em outubro, o STF decidiu uma coisa que quase ninguém entendeu. E, a partir disso, holding familiar vai ser uma das áreas mais promissoras do direito em 2027.\n\n'
 'E numa decisão de outubro ninguém tem dez anos de experiência: quem começa agora começa junto. Quarta-feira, às 9h, eu explico essa decisão no meu grupo de WhatsApp. Quem estiver lá assiste primeiro.')
LEAD_U = ('Aviso: encontro no grupo do Prof. Marcio Carvalho de Sá na quarta-feira, 18/11, às 9h (horário de Brasília).\n\n'
 '{{1}}, você está recebendo este aviso porque se cadastrou em um conteúdo sobre holding familiar com o Prof. Marcio Carvalho de Sá.\n\n'
 'No encontro, o Prof. Marcio explica a decisão do STF de outubro sobre o ITBI na holding familiar. A explicação acontece no grupo de WhatsApp.\n\n'
 'Para participar, entre no grupo pelo botão abaixo.')
TEXTOS = {'ht33_m2_api1_aluno': ORIGINAL, 'ht33_m2_api1_aluno_u': UTIL, 'ht33_m2_api1_lead': LEAD, 'ht33_m2_api1_lead_u': LEAD_U}
# 16/11 12h25: os links de envio são os da planilha de links trackeados (aba Meteórico HT33, D7:D17): o.holdingtotal.com.br/api-02 a api-12,
# já apontando para o grupo do meteórico. O sufixo do botão ({{1}}) vai no envio: api-03, api-04, api-02, api-06, api-08, api-10.

if '--links' in sys.argv:
    KS = open(os.path.expanduser('~/.config/switchy/api_key')).read().strip()
    for slug, cod in LINKS.items():
        url = f'{GRUPO}?utm_source=infobip&utm_medium=api&utm_campaign=ht33-m2&utm_content={cod}'
        req = urllib.request.Request('https://api.switchy.io/v1/links/create', method='POST', headers={'Api-Authorization': KS, 'Content-Type': 'application/json'},
            data=json.dumps({'link': {'domain': 'o.holdingtotal.com.br', 'id': slug, 'url': url, 'title': f'HT33 M2 API-1 aluno {cod} (16/11)', 'tags': ['ht33', 'holding-total-2026-11', 'meteorico-2', 'api']}}).encode())
        try: urllib.request.urlopen(req, timeout=60); print('link', slug, '->', cod)
        except urllib.error.HTTPError as e: print('link', slug, e.code, e.read().decode()[:150])
if '--tpl' in sys.argv:
    i = sys.argv.index('--tpl'); nome, cat = sys.argv[i + 1], sys.argv[i + 2]
    body = {'name': nome, 'language': 'pt_BR', 'category': cat, 'structure': {
        'header': {'format': 'IMAGE', 'example': IMG}, 'body': {'text': TEXTOS[nome], 'examples': ['Maria']}, 'footer': {'text': RODAPE},
        'buttons': [{'type': 'URL', 'text': 'Quero entrar no grupo', 'url': 'https://o.holdingtotal.com.br/{{1}}', 'example': 'https://o.holdingtotal.com.br/o-que-o-stf-decidiu-ap'}], 'type': 'MEDIA'}}
    r = urllib.request.Request(f'{IB}/whatsapp/2/senders/{FROM}/templates', data=json.dumps(body).encode(), method='POST', headers={**H, 'Content-Type': 'application/json'})
    try:
        with urllib.request.urlopen(r, timeout=60) as x: d = json.loads(x.read()); print(nome, x.status, d.get('status'), d.get('category'))
    except urllib.error.HTTPError as e: print(nome, e.code, e.read().decode()[:400])
if '--status' in sys.argv:
    d = json.load(urllib.request.urlopen(urllib.request.Request(f'{IB}/whatsapp/2/senders/{FROM}/templates', headers=H), timeout=60))
    for t in sorted(d['templates'], key=lambda t: t['name']):
        if t['name'].startswith('ht33_m2_api1'): print(t['name'], t['status'], t['category'])
