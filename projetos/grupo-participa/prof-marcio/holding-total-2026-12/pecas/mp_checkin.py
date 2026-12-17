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
if '--grupo' in a:   # 17/12 12h, ordem dele: "pode enviar as mensagens nos grupos por ele [0541], mande de forma segura": uma conta, menção sem admins, agendado
    MP_REL, MP_GID = 'qPm2UwYZiGE75hU5iN48', '120363436862173118'
    b = {'releaseId': MP_REL, 'accountsFrom': 'accounts', 'accounts': [C0541], 'to': {'type': 'groups', 'ids': [MP_GID]},
         'data': {'messages': [{'type': 'videoMessage', 'message': {'video': {'url': VIDEO}, 'caption': GRUPO}}]},
         'options': {'mentionAllParticipants': True, 'mentionAllSkipAdmins': True}, 'scheduledTo': '2026-12-17T12:09:00-03:00'}
    r = req('POST', 'actions/send-messages', b); print(r)
    json.dump(r, open(X + 'mp_checkin_grupo.json', 'w'))

# 17/12 12h05, ordem dele: a mensagem estava "muito crua"; a turma nunca foi avisada do evento. Régua contando a história,
# isenção primeiro, vídeo do check-in mais para frente, CTA só o link do Óbvio (via o.holdingtotal.com.br/ht34-mp-check-in-g).
PASSO = 'Entre com o e-mail da sua compra do Método Perfeito. No primeiro acesso, a senha é *12345678*.'
REGUA = [
 ('ht34-mp-g-01', '2026-12-17', '13:03', 'mp-isencao',
  'Turma do Método Perfeito, preciso contar uma coisa para vocês, e é uma notícia boa.\n\n'
  'Neste fim de semana, de 18 a 20/12, eu faço a *Imersão Holding Total*: três dias inteiros comigo, ao vivo e online, das 10h às 18h. '
  'É onde eu abro tudo o que sei sobre holding, do começo ao fim.\n\n'
  'Quem vem de fora paga para estar lá. Vocês, não. *Por serem alunos do Método Perfeito, vocês receberam isenção*: '
  'o lugar de cada um já está garantido, sem pagar nada.\n\nDaqui a pouco eu conto o único passo que falta para você entrar.\n\nProf. Marcio'),
 ('ht34-mp-g-02', '2026-12-17', '15:03', 'mp-passo',
  f'Meus amigos, agora o passo que falta.\n\nA Imersão acontece dentro da nossa área de membros. Para a sua entrada ser liberada no dia 18, '
  f'você precisa fazer o check-in lá antes. *Sem o check-in, a porta não abre*, mesmo com a isenção.\n\nFaça agora, leva 2 minutos: {LG}\n\n{PASSO}\n\nProf. Marcio'),
 ('ht34-mp-g-03', '2026-12-17', '18:03', 'video',
  f'Para quem ainda não fez o check-in, gravei o passo a passo neste vídeo, tela por tela.\n\nO link é este: {LG}\n\n'
  '1. Toque no link acima.\n2. Entre com o e-mail da sua compra do Método Perfeito.\n3. No primeiro acesso, a senha é *12345678*.\n'
  '4. Crie a sua senha e aceite o acordo de participante.\n\nProf. Marcio'),
 ('ht34-mp-g-04', '2026-12-17', '21:03', 'mp-amanha',
  f'Meus amigos, *amanhã, às 10h*, começa a Imersão Holding Total, e o seu lugar está garantido pela isenção do Método Perfeito.\n\n'
  f'Se você ainda não fez o check-in, faça agora para não ficar de fora amanhã: {LG}\n\n{PASSO}\n\nProf. Marcio'),
 ('ht34-mp-g-05', '2026-12-18', '08:03', 'mp-hoje',
  f'Turma, *é hoje, às 10h*. Daqui a pouco começa a Imersão Holding Total.\n\nA entrada é pela área de membros. Se você ainda não fez o check-in, '
  f'faça agora: {LG}\n\n{PASSO}\n\nProf. Marcio'),
]
GIFS = json.load(open(X + 'mp_gifs.json')) if os.path.exists(X + 'mp_gifs.json') else {}   # 17/12: um GIF por mensagem (pedido dele), fonte/ativ-gif/gera.js mp-*
def regua_msg(v, t):
    if v == 'video': return {'type': 'videoMessage', 'message': {'video': {'url': VIDEO}, 'caption': t}}
    if v: return {'type': 'videoMessage', 'message': {'video': {'url': GIFS[v]}, 'gifPlayback': True, 'caption': t}}
    return {'type': 'extendedTextMessage', 'message': {'text': t}}
if '--previa-regua' in a:
    ms = [{'type': 'extendedTextMessage', 'message': {'text': '*PRÉVIA · RÉGUA DO GRUPO "Turma Método Perfeito #1"* (nova, contando a história)\nPelo 0541, menção a todos sem admins. 5 mensagens com GIF (18:03 = vídeo do check-in): 17/12 13:03, 15:03, 18:03, 21:03 e 18/12 08:03. CTA só o link do Óbvio. Versão final com GIFs.'}}]
    for c, d, h, v, t in REGUA: ms += [{'type': 'extendedTextMessage', 'message': {'text': f'— {c} · {d[8:10]}/12 {h} —'}}, regua_msg(v, t)]
    print(req('POST', 'actions/send-messages', {'releaseId': CONT_REL, 'accountsFrom': 'accounts', 'accounts': [C0541], 'to': {'type': 'groups', 'ids': [CONT_GID]}, 'data': {'messages': ms}}))
if '--agendar-regua' in a:
    MP_REL, MP_GID = 'qPm2UwYZiGE75hU5iN48', '120363436862173118'; f = X + 'mp_regua.json'; R = json.load(open(f)) if os.path.exists(f) else {}
    for c, d, h, v, t in REGUA:
        if c in R: continue
        r = req('POST', 'actions/send-messages', {'releaseId': MP_REL, 'accountsFrom': 'accounts', 'accounts': [C0541], 'to': {'type': 'groups', 'ids': [MP_GID]},
                'data': {'messages': [regua_msg(v, t)]}, 'options': {'mentionAllParticipants': True, 'mentionAllSkipAdmins': True}, 'scheduledTo': f'{d}T{h}:00-03:00'})
        R[c] = r.get('id') or r; json.dump(R, open(f, 'w'), indent=1); print(c, d, h, r); __import__('time').sleep(8)
