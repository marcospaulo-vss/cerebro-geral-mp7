"""tipo: script · atualizado: 2026-12-15
Templates de Utilidade (7946, Prof. Marcio) da API do webinário "A holding familiar acabou em 2026" (Zoom, 15/12 19h30).
Pedido do Marcos 15/12 ~11h45: 3 APIs. Convite para quem está no grupo antigo do Meteórico que virou grupo do webinário
(lista exportada do SendFlow, fora do git) e, para a base de inscritos, falta 1 hora e começou agora. Molde: os sem_07_2026_12_zoom_*_u1t
(aprovados como Utilidade). Botão fixo: o.holdingtotal.com.br/a-holding-acabou-ao-vivo-ap (Switchy → Zoom).
Uso: python3 -I tpl_web2027.py [--status]"""
import json, os, sys, urllib.request, urllib.error
D = os.path.expanduser('~/.config/infobip/')
IB, IK = 'https://8k6q23.api-us.infobip.com', open(D + 'api_key').read().strip()
FROM = open(D + 'remetente_7946').read().strip()
H = {'Authorization': 'App ' + IK, 'Accept': 'application/json', 'Content-Type': 'application/json'}
EV = '"A holding familiar acabou em 2026. O que você vai fazer em 2027?"'
TPL = {
 'webinario_2026_12_convite_u1t': ('Ver o acesso', f'Olá, {{{{1}}}}. Aqui é o Prof. Marcio.\n\nAviso sobre o grupo de que você participa: o encontro mudou. Hoje, às 19h30 (horário de Brasília), pelo Zoom, eu apresento {EV}. Você está convidado.\n\nAs informações de acesso estão no botão abaixo.'),
 'webinario_2026_12_convite_u2t': ('Ver o acesso', f'Olá, {{{{1}}}}. Aqui é o Prof. Marcio.\n\nAtualização sobre o grupo de que você participa: o encontro de hoje passou a ser pelo Zoom, às 19h30 (horário de Brasília), com o tema {EV}\n\nAs informações de acesso estão no botão abaixo.'),
 'webinario_2026_12_pouco_u1t': ('Abrir o Zoom', f'Olá, {{{{1}}}}. Aqui é o Prof. Marcio.\n\nAviso da sua inscrição: o encontro {EV} pelo Zoom começa às 19h30 (horário de Brasília).\n\nO link de acesso está no botão abaixo.'),
 'webinario_2026_12_comecou_u1t': ('Abrir o Zoom', f'Olá, {{{{1}}}}. Aqui é o Prof. Marcio.\n\nAviso da sua inscrição: o encontro {EV} pelo Zoom começou agora.\n\nO link de acesso está no botão abaixo.'),
}
def req(url, b=None):
    r = urllib.request.Request(url, data=json.dumps(b).encode() if b else None, method='POST' if b else 'GET', headers=H)
    try: return json.loads(urllib.request.urlopen(r, timeout=60).read() or b'{}')
    except urllib.error.HTTPError as e: return {'erro': e.code, 'msg': e.read().decode()[:400]}
ex = {t['name']: t for t in req(f'{IB}/whatsapp/2/senders/{FROM}/templates')['templates']}
for nome, (bt, txt) in TPL.items():
    if nome in ex: print(nome, ex[nome]['status'], ex[nome]['category']); continue
    if '--status' in sys.argv: print(nome, 'não existe'); continue
    s = {'body': {'text': txt, 'examples': ['Maria']}, 'buttons': [{'type': 'URL', 'text': bt, 'url': 'https://o.holdingtotal.com.br/a-holding-acabou-ao-vivo-ap'}], 'type': 'TEXT'}
    d = req(f'{IB}/whatsapp/2/senders/{FROM}/templates', {'name': nome, 'language': 'pt_BR', 'category': 'UTILITY', 'structure': s}); print(nome, 'enviado', d)
