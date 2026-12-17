"""tipo: script · atualizado: 2026-12-17
Compradores do Método Perfeito têm isenção na Imersão Holding Total (18 a 20/12) e precisam do check-in no Óbvio
(pedido do Marcos Paulo, 17/12 ~11h30). Grupo "Turma Método Perfeito #1" (campanha metodo-perfeito) + API para a lista do Victor
([MP] Compradores do Método Perfeito · 17/12, Sheets 1bx_EuDy…). Vídeo do check-in (o mesmo do grupo dos compradores do HT34).
Uso: --links | --previa (Contingência pelo 6536)"""
import json, os, sys, urllib.request
X = os.path.expanduser('~/.local/share/ht34/')
K = open(os.path.expanduser('~/.config/sendflow/api_key')).read().strip(); H = {'Authorization': 'Bearer ' + K, 'Content-Type': 'application/json', 'User-Agent': 'curl/8.7.1', 'Accept': '*/*'}
CONT_REL, CONT_GID, C6536, C0541 = 'JdyS5RoWxQk57twFG9Im', '120363409772085182', 'EH5lssFywI1uCDVvS30o', 'KQXPt5wwslHavxEWlJJ7'  # 17/12: 6536 desconectado desde 16/12 ~12h; prévia pelo 0541
VIDEO = json.load(open(X + 'grupo_video_checkin.json'))['video']
OBVIO = 'https://holdingtotal.obv.io/login'
LG, LA = 'https://o.holdingtotal.com.br/ht34-mp-check-in-g', 'ht34-mp-check-in-ap'
GRUPO = (f'Turma do Método Perfeito, um aviso importante: *a compra de vocês inclui a Imersão Holding Total*, de 18 a 20/12, '
         f'a partir das 10h, sem custo a mais. Para assistir, falta fazer o check-in na área de membros: {LG}\n\n'
         '1. Toque no link acima.\n2. Entre com o e-mail da compra do Método Perfeito.\n3. No primeiro acesso, a senha é *12345678*.\n'
         '4. Crie a sua senha e aceite o acordo de participante.\n\nO passo a passo está no vídeo.\n\nProf. Marcio')
API = ('Olá, {{1}}.\n\nAviso da sua compra do Método Perfeito: ela inclui o acesso à Imersão Holding Total, de 18 a 20/12, a partir das 10h, '
       'sem nenhum custo a mais. Para assistir, falta o seu check-in na área de membros. O acesso só é liberado depois dele.\n\n'
       '1. Toque em *Fazer check-in*.\n2. Entre com o e-mail usado na compra do Método Perfeito.\n'
       '3. No primeiro acesso, a senha é *12345678*. Depois, crie a sua.\n4. Aceite o acordo de participante.')
def req(m, u, b=None):
    q = urllib.request.Request('https://sendflow.pro/sendapi/' + u, data=json.dumps(b).encode() if b is not None else None, headers=H, method=m)
    try: return json.loads(urllib.request.urlopen(q, timeout=60).read())
    except urllib.error.HTTPError as e: return {'erro': e.code, 'txt': e.read().decode()[:300]}
a = sys.argv[1:]
if '--links' in a:
    SK = open(os.path.expanduser('~/.config/switchy/api_key')).read().strip()
    for slug, canal in (('ht34-mp-check-in-g', 'g'), (LA, 'ap')):
        b = {'link': {'domain': 'o.holdingtotal.com.br', 'id': slug, 'url': OBVIO, 'title': f'HT34 · check-in compradores Método Perfeito ({canal})', 'tags': ['holding-total-2026-12', 'metodo-perfeito', 'check-in', canal]}}
        q = urllib.request.Request('https://api.switchy.io/v1/links/create', data=json.dumps(b).encode(), headers={'Api-Authorization': SK, 'Content-Type': 'application/json', 'User-Agent': 'ht34-mensageria'}, method='POST')
        try: urllib.request.urlopen(q, timeout=60); print('link ok', slug)
        except urllib.error.HTTPError as e: print('link ERRO', slug, e.code, e.read()[:200])
if '--previa' in a:
    ms = [{'type': 'extendedTextMessage', 'message': {'text': '*PRÉVIA 1/2 · GRUPO "Turma Método Perfeito #1"*\nNúmero de envio a definir (6536 desconectado; admins conectados no grupo: 0541 e 6247), mencionando todos (sem os admins). Vídeo do check-in + legenda abaixo.'}},
          {'type': 'videoMessage', 'message': {'video': {'url': VIDEO}, 'caption': GRUPO}},
          {'type': 'extendedTextMessage', 'message': {'text': '*PRÉVIA 2/2 · API (Infobip 7946, Utilidade)* para os compradores do Método Perfeito da lista do Victor sem check-in (95 com telefone). Vídeo no cabeçalho, botão *Fazer check-in* (o.holdingtotal.com.br/ht34-mp-check-in-ap). {{1}} = primeiro nome.'}},
          {'type': 'videoMessage', 'message': {'video': {'url': VIDEO}, 'caption': API + '\n\n[ botão: Fazer check-in ]'}}]
    r = req('POST', 'actions/send-messages', {'releaseId': CONT_REL, 'accountsFrom': 'accounts', 'accounts': [C0541], 'to': {'type': 'groups', 'ids': [CONT_GID]}, 'data': {'messages': ms}})
    print(r)
