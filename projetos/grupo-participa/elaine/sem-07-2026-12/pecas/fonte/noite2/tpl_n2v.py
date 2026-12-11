"""2ª noite (08/12 16h): templates de API em Utilidade com 2 botões (live e central do resumo), pedido do Marcos Paulo. Textos em noite2/pecas.py (TPL).
Uso: python3 -I noite2/tpl_n2v.py submeter | status"""
import json, os, sys, time
sys.dont_write_bytecode = True; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import pecas as P
import urllib.request, urllib.error
FROM = open(os.path.expanduser('~/.config/infobip/remetente_1864')).read().strip()
EX = 'https://gist.githubusercontent.com/marcospaulo-vss/3312c56862fb4a2408f438a48d522eb0/raw/sem_07_f1_api.jpg'
def ib(m, path, body=None):  # igual ao de tpl_n2.py (que não pode ser importado: ele executa ao carregar)
    r = urllib.request.Request(os.environ['INFOBIP_BASE_URL'] + path, data=json.dumps(body).encode() if body else None, method=m,
        headers={'Authorization': 'App ' + os.environ['INFOBIP_API_KEY'], 'Content-Type': 'application/json', 'Accept': 'application/json'})
    try:
        with urllib.request.urlopen(r, timeout=90) as x: return x.status, json.loads(x.read() or b'{}')
    except urllib.error.HTTPError as e: return e.code, e.read().decode()[:400]
if sys.argv[1] == 'submeter':
    for nome, t in P.TPL.items():
        tp = {'name': nome, 'language': 'pt_BR', 'category': 'UTILITY', 'structure': {'header': {'format': 'IMAGE', 'example': EX}, 'body': {'text': t, 'examples': ['Maria']}, 'type': 'MEDIA',
              'buttons': [{'type': 'URL', 'text': 'Abrir no YouTube', 'url': 'https://o.guardioesdolegado.com.br/{{1}}', 'example': 'https://o.guardioesdolegado.com.br/comecou-n2-ap'},
                          {'type': 'URL', 'text': 'Resumo da 1ª noite', 'url': 'https://o.guardioesdolegado.com.br/{{1}}', 'example': 'https://o.guardioesdolegado.com.br/resumo-comecou-n2-ap'}]}}
        s, r = ib('POST', f'/whatsapp/2/senders/{FROM}/templates', tp); print(nome, s, (r.get('status'), r.get('category')) if isinstance(r, dict) else r); time.sleep(2)
else:
    s, d = ib('GET', f'/whatsapp/2/senders/{FROM}/templates')
    for t in d['templates']:
        if '_n2v_' in t['name'] or '_noite_' in t['name'] and '_u2' in t['name']: print(t['name'], t['status'], t['category'])
