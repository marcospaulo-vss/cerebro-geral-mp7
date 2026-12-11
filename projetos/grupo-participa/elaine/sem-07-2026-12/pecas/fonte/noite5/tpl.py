"""tipo: script · atualizado: 2026-12-11
Templates do Dia 5 (11/12, encontro no Zoom às 17h para tirar dúvidas com a Dra. Elaine), pedido do Marcos 11/12 10h4x. Formato aprovado das noites
(aviso da sua inscrição, 1 botão URL {{1}} no Switchy) em duas versões: com imagem (_u1i) e só texto (_u1t, reserva se a imagem puxar Marketing).
Uso: python3 -I .../noite5/tpl.py criar | status"""
import json, os, sys, time, urllib.request, urllib.error
FROM = open(os.path.expanduser('~/.config/infobip/remetente_1864')).read().strip()
IB = 'https://8k6q23.api-us.infobip.com'; K = open(os.path.expanduser('~/.config/infobip/api_key')).read().strip()
EX = 'https://gist.githubusercontent.com/marcospaulo-vss/1c89371002c9c25152b83e65431d2ef5/raw/665c1528b8791b2f73bd273547318d4cd5adaf5d/sem_07_n4v2_api_g076.jpg'
OI = 'Olá, {{1}}. Aqui é a Dra. Elaine Montenegro.\n\nAviso da sua inscrição: '
T = {
 'sem_07_2026_12_zoom_hoje': (OI + 'hoje, às 17h (horário de Brasília), tem um encontro do Seminário de Estruturação Patrimonial da Família pelo Zoom, para tirar dúvidas.\n\nPara participar, instale o Zoom no celular ou no computador. As informações de acesso estão no botão abaixo.', 'Ver o acesso', 'zoom-hoje-ap'),
 'sem_07_2026_12_zoom_pouco': (OI + 'o encontro do Seminário de Estruturação Patrimonial da Família pelo Zoom começa às 17h (horário de Brasília).\n\nO link de acesso está no botão abaixo.', 'Abrir o Zoom', 'zoom-daqui-a-pouco-ap'),
 'sem_07_2026_12_zoom_comecou': (OI + 'o encontro do Seminário de Estruturação Patrimonial da Família pelo Zoom começou agora.\n\nO link de acesso está no botão abaixo.', 'Abrir o Zoom', 'zoom-sala-aberta-ap'),
}
def ib(m, p, b=None):
    r = urllib.request.Request(IB + p, data=json.dumps(b).encode() if b else None, method=m, headers={'Authorization': 'App ' + K, 'Content-Type': 'application/json', 'Accept': 'application/json'})
    try: return json.loads(urllib.request.urlopen(r, timeout=90).read() or b'{}')
    except urllib.error.HTTPError as e: return e.read().decode()[:300]
if 'criar' in sys.argv:
    for n, (txt, bt, slug) in T.items():
        for suf, img in (('_u1i', True), ('_u1t', False)):
            s = {'body': {'text': txt, 'examples': ['Maria']}, 'type': 'MEDIA' if img else 'TEXT',
                 'buttons': [{'type': 'URL', 'text': bt, 'url': 'https://o.guardioesdolegado.com.br/{{1}}', 'example': 'https://o.guardioesdolegado.com.br/' + slug}]}
            if img: s['header'] = {'format': 'IMAGE', 'example': EX}
            r = ib('POST', f'/whatsapp/2/senders/{FROM}/templates', {'name': n + suf, 'language': 'pt_BR', 'category': 'UTILITY', 'structure': s})
            print(n + suf, r.get('status') if isinstance(r, dict) else r); time.sleep(2)
d = ib('GET', f'/whatsapp/2/senders/{FROM}/templates')
for t in d['templates']:
    if '_zoom_' in t['name']: print(t['name'], t['status'], t['category'])
