"""tipo: script · atualizado: 2026-12-15
Templates de Utilidade (1864, Dra. Elaine) da API do último encontro do Seminário (15/12 19h30, YouTube). Pedido do Marcos 15/12 ~12h:
"crie os templates para o seminário também, bem provável que enviemos somente para MQLs inscritos". Molde: sem_07_2026_12_noite_*_u1
(aprovados como Utilidade), só texto, botão fixo o.guardioesdolegado.com.br/ultimo-encontro-ao-vivo-ap (Switchy → YouTube).
Reserva já aprovada: noite_hoje_u1, noite_1hora_u1, noite_comecou_u1 com {{2}} = "última" (pedem imagem no cabeçalho).
Uso: python3 -I tpl_enc.py [--status]"""
import json, os, sys, urllib.request, urllib.error
D = os.path.expanduser('~/.config/infobip/')
IB, IK = 'https://8k6q23.api-us.infobip.com', open(D + 'api_key').read().strip()
FROM = open(D + 'remetente_1864').read().strip()
H = {'Authorization': 'App ' + IK, 'Accept': 'application/json', 'Content-Type': 'application/json'}
URL = 'https://o.guardioesdolegado.com.br/ultimo-encontro-ao-vivo-ap'
S = 'o último encontro do Seminário de Estruturação Patrimonial da Família'
TPL = {
 'sem_07_2026_12_enc_hoje_u1t': ('Abrir no YouTube', f'Olá, {{{{1}}}}. Aqui é a Dra. Elaine Montenegro.\n\nAviso da sua inscrição: hoje, às 19h30 (horário de Brasília), é {S}, ao vivo no YouTube.\n\nO link de acesso está no botão abaixo.'),
 'sem_07_2026_12_enc_1hora_u1t': ('Abrir no YouTube', f'Olá, {{{{1}}}}. Aqui é a Dra. Elaine Montenegro.\n\nAviso da sua inscrição: falta 1 hora para {S}, às 19h30 (horário de Brasília), ao vivo no YouTube.\n\nO link de acesso está no botão abaixo.'),
 'sem_07_2026_12_enc_comecou_u1t': ('Abrir no YouTube', f'Olá, {{{{1}}}}. Aqui é a Dra. Elaine Montenegro.\n\nAviso da sua inscrição: {S} começou agora, ao vivo no YouTube.\n\nO link de acesso está no botão abaixo.'),
 'sem_07_2026_12_enc_comecou_u2t': ('Acessar', f'Olá, {{{{1}}}}. Aqui é a Dra. Elaine Montenegro.\n\nAtualização da sua inscrição: a transmissão do último encontro do Seminário de Estruturação Patrimonial da Família, marcada para 19h30 (horário de Brasília), já está no ar no YouTube.\n\nO link de acesso está no botão abaixo.'),  # comecou_u1t voltou MARKETING na hora (15/12 12h08)
}
def req(url, b=None):
    r = urllib.request.Request(url, data=json.dumps(b).encode() if b else None, method='POST' if b else 'GET', headers=H)
    try: return json.loads(urllib.request.urlopen(r, timeout=60).read() or b'{}')
    except urllib.error.HTTPError as e: return {'erro': e.code, 'msg': e.read().decode()[:400]}
ex = {t['name']: t for t in req(f'{IB}/whatsapp/2/senders/{FROM}/templates')['templates']}
for nome, (bt, txt) in TPL.items():
    if nome in ex: print(nome, ex[nome]['status'], ex[nome]['category']); continue
    if '--status' in sys.argv: print(nome, 'não existe'); continue
    s = {'body': {'text': txt, 'examples': ['Maria']}, 'buttons': [{'type': 'URL', 'text': bt, 'url': URL}], 'type': 'TEXT'}
    d = req(f'{IB}/whatsapp/2/senders/{FROM}/templates', {'name': nome, 'language': 'pt_BR', 'category': 'UTILITY', 'structure': s}); print(nome, d.get('status'), d.get('category'), d.get('erro', ''), d.get('msg', ''))
