"""Grupos da 3ª noite (09/12, pecas.GRUPO / ENQ / OFERTA) no SendFlow, pelo 0541 (grupos da Elaine só 0541/1223), nos grupos ativos do Seminário (#2 #3 #4 #9).
  --teste [IDs]    manda AGORA no Contingência, em blocos (revisão; teste não vai para a planilha)
  --agendar [IDs]  agenda teste no Contingência 5 min antes + envio nos grupos (SÓ COM ORDEM DO MARCOS; oferta só se o ID vier escrito)
  --listar
Registro ~/.local/share/sem-07/noite3-grupo.json (fora do git)."""
import json, os, sys, time, urllib.request, urllib.error, datetime as dt
sys.dont_write_bytecode = True; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import pecas as P
K = open(os.path.expanduser('~/.config/sendflow/api_key')).read().strip()
H = {'Authorization': 'Bearer ' + K, 'Content-Type': 'application/json', 'User-Agent': 'curl/8.7.1', 'Accept': '*/*'}
REL, CONT, CONT_G, CONTA = '5cA6PdsKDaji6deogBmc', 'JdyS5RoWxQk57twFG9Im', ['120363409772085182'], 'KQXPt5wwslHavxEWlJJ7'
GRUPOS = ['120363413175419598', '120363434308584964', '120363412733832542', '120363431884080864']
REG = os.path.expanduser('~/.local/share/sem-07/noite3-grupo.json')
def hora(i): return (P.ENQ.get(i) or P.GRUPO_TODOS[i])[0]
def iso(h, menos=0): return (dt.datetime.strptime('2026-12-09 ' + h, '%Y-%m-%d %H:%M') - dt.timedelta(minutes=menos)).strftime('%Y-%m-%dT%H:%M:00-03:00')
def msgs(i):
    if i in P.ENQ:
        h, s, t, q, ops = P.ENQ[i]
        return [{'type': 'extendedTextMessage', 'message': {'text': t.replace('{L}', P.L(s))}},
                {'type': 'pollMessage', 'message': {'poll': {'name': q, 'values': ops, 'selectableCount': 1}}}]
    return [{'type': 'videoMessage', 'message': {'video': {'url': P.video(i)}, 'gifPlayback': True, 'caption': P.texto_grupo(i)}}]
def rq(b):
    try: return json.loads(urllib.request.urlopen(urllib.request.Request('https://sendflow.pro/sendapi/actions/send-messages', json.dumps(b).encode(), H), timeout=120).read())
    except urllib.error.HTTPError as e: print('ERRO', e.code, e.read().decode()[:300], flush=True); return {}
def acao(rel, gids, m, quando=None, lento=True):
    b = {'releaseId': rel, 'accountsFrom': 'accounts', 'accounts': [CONTA], 'to': {'type': 'groups', 'ids': gids}, 'data': {'messages': m}}
    if lento: b['options'] = {'shippingSpeed': 'custom', 'customShippingSpeed': {'min': 40, 'max': 70}}
    if quando: b['scheduledTo'] = quando
    return rq(b).get('id')
if __name__ == '__main__':
    a = sys.argv[1:]; ids = [x for x in a[1:] if x in P.GRUPO_TODOS or x in P.ENQ]
    todos = sorted(list(P.GRUPO) + list(P.ENQ), key=hora)
    if a[0] == '--teste':
        so = ids or sorted(list(P.GRUPO_TODOS) + list(P.ENQ), key=hora)
        cab = ('*TESTE · 3ª noite (09/12) · grupos do Seminário*\nAções do dia (SendFlow, pelo 0541):\n'
               + '\n'.join(f'• {k} {v[0]} · {v[1]}: {v[2]}' for k, v in P.ACAO.items()) + '\n\nAs peças vêm a seguir, na ordem do horário. G064 é oferta: só sai com ordem.')
        blocos = [so[k:k + 6] for k in range(0, len(so), 6)]
        for n, bl in enumerate(blocos):
            m = ([{'type': 'extendedTextMessage', 'message': {'text': cab}}] if n == 0 and not ids else [])
            for i in bl: m += [{'type': 'extendedTextMessage', 'message': {'text': f'— {i} · {hora(i)} —'}}] + msgs(i)
            print('bloco', n + 1, bl, acao(CONT, CONT_G, m, lento=False), flush=True); time.sleep(8)
    elif a[0] == '--agendar':
        r = json.load(open(REG)) if os.path.exists(REG) else {}
        so = ids or todos  # oferta (G064) só entra se o ID for passado
        for i in so:
            h = hora(i)
            if i in r: print(i, 'já agendado', r[i]); continue
            if dt.datetime.strptime('2026-12-09 ' + h, '%Y-%m-%d %H:%M') - dt.datetime.now() < dt.timedelta(minutes=7): print(i, 'horário perto demais, pulei'); continue
            t = acao(CONT, CONT_G, msgs(i), iso(h, 5)); time.sleep(3); e = acao(REL, GRUPOS, msgs(i), iso(h)); time.sleep(3)
            r[i] = {'hora': h, 'teste': t, 'envio': e}; json.dump(r, open(REG, 'w'), indent=1); print(i, h, 'teste', t, 'envio', e, flush=True)
    if a[0] in ('--listar', '--agendar') and os.path.exists(REG):
        for i, v in json.load(open(REG)).items(): print(i, v)
