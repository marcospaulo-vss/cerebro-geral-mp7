"""tipo: script · atualizado: 2026-12-10
Templates do Dia 4 em Utilidade. comecou_u2 e ainda_u2 foram reclassificados como MARKETING pela Meta: refeitos aqui (regra Marketing → Utilidade).
Formato aprovado das noites (cria_tpl_noites.py tpl2): aviso da inscrição, imagem no cabeçalho, 1 botão URL {{1}}, sem rodapé. Uso: python3 -I .../noite4/tpl.py criar | status"""
import json, os, sys, time, urllib.request, urllib.error
sys.dont_write_bytecode = True; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import pecas as P
FROM = open(os.path.expanduser('~/.config/infobip/remetente_1864')).read().strip()
EX = 'https://gist.githubusercontent.com/marcospaulo-vss/1c89371002c9c25152b83e65431d2ef5/raw/665c1528b8791b2f73bd273547318d4cd5adaf5d/sem_07_n4v2_api_g076.jpg'
def ib(m, path, body=None):
    r = urllib.request.Request(os.environ['INFOBIP_BASE_URL'] + path, data=json.dumps(body).encode() if body else None, method=m,
        headers={'Authorization': 'App ' + os.environ['INFOBIP_API_KEY'], 'Content-Type': 'application/json', 'Accept': 'application/json'})
    try:
        with urllib.request.urlopen(r, timeout=90) as x: return x.status, json.loads(x.read() or b'{}')
    except urllib.error.HTTPError as e: return e.code, e.read().decode()[:400]
if 'criar' in sys.argv:
    for i in ('A048', 'A049'):
        h, nome, t = P.API[i]
        tp = {'name': nome, 'language': 'pt_BR', 'category': 'UTILITY', 'structure': {'header': {'format': 'IMAGE', 'example': EX}, 'body': {'text': t, 'examples': ['Maria']}, 'type': 'MEDIA',
              'buttons': [{'type': 'URL', 'text': 'Abrir no YouTube', 'url': 'https://o.guardioesdolegado.com.br/{{1}}', 'example': 'https://o.guardioesdolegado.com.br/comecou-n4-ap'}]}}
        s, r = ib('POST', f'/whatsapp/2/senders/{FROM}/templates', tp); print(nome, s, (r.get('status'), r.get('category')) if isinstance(r, dict) else r); time.sleep(2)
s, d = ib('GET', f'/whatsapp/2/senders/{FROM}/templates')
for t in sorted(d['templates'], key=lambda t: t['name']):
    if '_nova_' in t['name'] or t['name'] in ('sem_07_2026_12_noite_hoje_u2', 'sem_07_2026_12_noite_1hora_u2'): print(t['name'], t['status'], t['category'])
