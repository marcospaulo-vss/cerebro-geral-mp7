"""tipo: script · atualizado: 2026-12-10
Dia 04 do ALP, peças com link (link da live do Alessandro enviado pelo MP 15h20: youtube zeXFvt-JsGM). 18h27, 19h27, 19h42, 20h09 no atual e nos antigos,
GIF de cada horário, [LINK] trocado pelo link. Teste no ALP - NOV antes. Registro ~/.local/share/alp/dia4-agora.json"""
import json, os, sys, time
sys.dont_write_bytecode = True; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); sys.argv = ['x']
import sf_dia4 as D
LIVE = 'https://www.youtube.com/watch?v=zeXFvt-JsGM'
REG = os.path.expanduser('~/.local/share/alp/dia4-agora.json'); R = json.load(open(REG))
def salva(): json.dump(R, open(REG, 'w'), indent=1, ensure_ascii=False)
P = [('18h27', '18:27', 'jrp_grupo_dia4_1827.mp4'), ('19h27', '19:27', 'jrp_grupo_dia4_1927.mp4'), ('19h42', '19:42', 'jrp_grupo_dia4_1942.mp4'), ('20h09', '20:09', 'jrp_grupo_dia4_2009.mp4')]
U = {g: D.sobe(g) for _, _, g in P}
def m(h, g):
    t = D.bloco(h).replace('[LINK]', LIVE); assert '[' not in t and LIVE in t, h
    return {'type': 'videoMessage', 'message': {'video': {'url': U[g]}, 'caption': t, 'gifPlayback': True}}
if 'teste_live' not in R:
    ms = [{'type': 'extendedTextMessage', 'message': {'text': '*TESTE · ALP · Dia 04 com o link da live* (18h27, 19h27, 19h42, 20h09)'}}] + [m(h, g) for h, _, g in P]
    R['teste_live'] = D.call('POST', D.API + '/actions/send-messages', {'releaseId': D.ANTIGA, 'accountsFrom': 'accounts', 'accounts': [D.CONTA], 'to': {'type': 'groups', 'ids': D.TESTE}, 'data': {'messages': ms}}).get('id'); salva(); print('teste', R['teste_live'], flush=True); time.sleep(20)
for h, q, g in P:
    for nome, rel, gids in (('atual', D.ATUAL, [D.GID]), ('antigos', D.ANTIGA, D.ANTIGOS)):
        k = f'{h}-{nome}'
        if k in R: print(k, 'já'); continue
        b = {'releaseId': rel, 'accountsFrom': 'accounts', 'accounts': [D.CONTA], 'to': {'type': 'groups', 'ids': gids}, 'data': {'messages': [m(h, g)]}, 'options': {'shippingSpeed': 'slow'}, 'scheduledTo': f'2026-12-10T{q}:00-03:00'}
        R[k] = {'quando': q, 'acao': D.call('POST', D.API + '/actions/send-messages', b).get('id')}; salva(); print(k, R[k], flush=True); time.sleep(20)
