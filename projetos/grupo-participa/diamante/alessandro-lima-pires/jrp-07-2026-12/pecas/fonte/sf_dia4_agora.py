"""tipo: script · atualizado: 2026-12-10
Dia 04 do ALP (ordem do MP 15h15: "mande o que precisa mandar e agende o resto"). Sem link da live do Alessandro ainda:
agora "Mais uma chance" (11h57, com "o link sai às 18h27"), 15h57 "Quem da sua família" (era 14h57), 16h57 enquete. 12h57 (enquete) ficou de fora.
18h27 em diante só com o link do YouTube dele. Teste no ALP - NOV antes. Registro ~/.local/share/alp/dia4-agora.json"""
import json, os, sys, time, urllib.request, urllib.error
sys.dont_write_bytecode = True; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); sys.argv = ['x']
import sf_dia4 as D
REG = os.path.expanduser('~/.local/share/alp/dia4-agora.json'); os.makedirs(os.path.dirname(REG), exist_ok=True)
R = json.load(open(REG)) if os.path.exists(REG) else {}
def salva(): json.dump(R, open(REG, 'w'), indent=1, ensure_ascii=False)
time.sleep(65)
ac = [a for a in D.call('GET', D.API + '/accounts') if a['id'] == D.CONTA][0]
print('conta', ac['name'], ac['status'], ac['whatsappSuspension']['suspended'], flush=True)
if ac['status'] != 'connected' or ac['whatsappSuspension']['suspended']: sys.exit('conta fora: não envia')
def m(h, gif, url=None):
    t = D.bloco(h)
    if h == '11h57': t = t.replace('O link sai aqui no grupo no próximo aviso.', 'O link sai aqui no grupo às 18h27.'); assert '18h27' in t
    if gif is None:
        l = t.splitlines(); return {'type': 'pollMessage', 'message': {'poll': {'name': l[0], 'values': [x[4:] for x in l[1:]], 'selectableCount': 1}}}
    return {'type': 'videoMessage', 'message': {'video': {'url': url}, 'caption': t, 'gifPlayback': True}}
U = {g: D.sobe(g) for g in ('jrp_grupo_dia4_1157.mp4', 'jrp_grupo_dia4_1457.mp4')}
P = [('11h57', None, 'jrp_grupo_dia4_1157.mp4'), ('14h57', '2026-12-10T15:57:00-03:00', 'jrp_grupo_dia4_1457.mp4'), ('16h57', '2026-12-10T16:57:00-03:00', None)]
if 'teste' not in R:
    ms = [{'type': 'extendedTextMessage', 'message': {'text': '*TESTE · ALP · Dia 04* agora, 15h57 e 16h57 (sem link da live ainda)'}}] + [m(h, g, U.get(g)) for h, q, g in P]
    R['teste'] = D.call('POST', D.API + '/actions/send-messages', {'releaseId': D.ANTIGA, 'accountsFrom': 'accounts', 'accounts': [D.CONTA], 'to': {'type': 'groups', 'ids': D.TESTE}, 'data': {'messages': ms}}).get('id'); salva(); print('teste', R['teste'], flush=True); time.sleep(20)
for h, q, g in P:
    for nome, rel, gids in (('atual', D.ATUAL, [D.GID]), ('antigos', D.ANTIGA, D.ANTIGOS)):
        k = f'{h}-{nome}'
        if k in R: print(k, 'já'); continue
        b = {'releaseId': rel, 'accountsFrom': 'accounts', 'accounts': [D.CONTA], 'to': {'type': 'groups', 'ids': gids}, 'data': {'messages': [m(h, g, U.get(g))]}, 'options': {'shippingSpeed': 'slow'}}
        if q: b['scheduledTo'] = q
        R[k] = {'quando': q or 'agora ' + time.strftime('%H:%M'), 'acao': D.call('POST', D.API + '/actions/send-messages', b).get('id')}; salva(); print(k, R[k], flush=True); time.sleep(20)
