"""sem-07 · convite MQLs calculadora da reforma, versão _u4 com arte (04/12, pedido do Marcos: com arte): os _u1, _u2 e o aviso_u1 voltaram MARKETING.
Formato que passa em Utilidade: aviso sobre a inscrição anterior + data da nova edição + botão. Sem argumento de venda no texto
(reforma, "gratuito", "calcule" ficam na página). Um por origem, só muda o link (UTM do Victor). Uso: tpl | status"""
import json, os, sys, time, urllib.request, urllib.error
FROM = open(os.path.expanduser('~/.config/infobip/remetente_1864')).read().strip()
TXT = ('Olá, {{1}}. Aqui é a Dra. Elaine Montenegro.\n\n'
       'Aviso sobre o seu cadastro: {{2}} e informou a faixa do seu patrimônio. Com a reforma tributária, o cálculo do imposto sobre a herança dessa faixa mudou.\n\n'
       'Toque em Ver detalhes para ver o cálculo atualizado.')
ARTE = 'https://gist.githubusercontent.com/marcospaulo-vss/3312c56862fb4a2408f438a48d522eb0/raw/sem_07_mqlcalc_api.jpg'
U = 'https://o.guardioesdolegado.com.br/calc-api-'
EX = {'imposto': 'em abril, você se inscreveu no meu Seminário', 'elaine': 'em abril, você se inscreveu no meu Seminário',
      'marcio': 'em fevereiro, você se inscreveu no Seminário do Prof. Marcio, meu sócio', 'pb': 'você se inscreveu no Patrimônio Brasil'}
def nome(k): return f'sem_07_2026_12_mql_reforma_{k}_u4'
def ib(m, path, body=None):
    r = urllib.request.Request(os.environ['INFOBIP_BASE_URL'] + path, data=json.dumps(body).encode() if body else None, method=m,
        headers={'Authorization': 'App ' + os.environ['INFOBIP_API_KEY'], 'Content-Type': 'application/json', 'Accept': 'application/json'})
    try:
        with urllib.request.urlopen(r, timeout=90) as x: return x.status, json.loads(x.read() or b'{}')
    except urllib.error.HTTPError as e: return e.code, e.read().decode()[:400]
a = sys.argv[1:]
if 'tpl' in a:
    for k, ex in EX.items():
        tp = {'name': nome(k), 'language': 'pt_BR', 'category': 'UTILITY', 'structure': {'body': {'text': TXT, 'examples': ['Maria', ex]}, 'type': 'MEDIA', 'header': {'format': 'IMAGE', 'example': ARTE},
              'buttons': [{'type': 'URL', 'text': 'Ver detalhes', 'url': U + k}]}}
        s, r = ib('POST', f'/whatsapp/2/senders/{FROM}/templates', tp); print(nome(k), s, (r.get('status'), r.get('category')) if isinstance(r, dict) else r); time.sleep(2)
if 'status' in a:
    s, d = ib('GET', f'/whatsapp/2/senders/{FROM}/templates'); TT = {t['name']: t for t in d.get('templates', [])}
    for n in sorted(x for x in TT if 'mql_reforma' in x and x.endswith('_u4')): print(n, TT[n]['status'], TT[n]['category'])
