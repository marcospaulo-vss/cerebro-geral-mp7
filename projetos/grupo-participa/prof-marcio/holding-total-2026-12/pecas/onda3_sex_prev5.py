"""tipo: script · atualizado: 2026-12-11
Prévia 5 minutos antes de cada horário de grupo de sexta 11/12 (Meteórico HT34), no grupo Contingência pelo 0541 (ordem do Marcos 11/12 08h4x:
"sempre que for sair uma mensagem, mandar 5 minutos antes no Contingência"). Uma ação agendada por horário, com todas as peças daquele horário,
cada legenda com o rótulo do público. Só peças que seguem agendadas (depoimentos inteiros cancelados ficam fora).
Uso: --plano | --agendar     Registro ~/.local/share/ht34/onda3_sex_prev5.json"""
import json, os, sys, time, datetime as dt
sys.dont_write_bytecode = True; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.argv, _a = sys.argv[:1], sys.argv
import onda3_sex_gifq as Z, onda3_sex_depo as D, onda3_sex_mp as M
sys.argv = _a; S, Q = Z.S, Z.Q
P = {}
def add(h, rot, m):
    if 'caption' in m['message']: m = {**m, 'message': {**m['message'], 'caption': f'[PRÉVIA 5 MIN · {h[:2]}h{h[2:]} · {rot}]\n\n' + m['message']['caption']}}
    elif 'text' in m['message']: m = {**m, 'message': {**m['message'], 'text': f'[PRÉVIA 5 MIN · {h[:2]}h{h[2:]} · {rot}]\n\n' + m['message']['text']}}
    P.setdefault(h, []).append(m)
for h, o, g, t, todos in Z.PECAS:
    add(h, '🟠 GRUPO ATUAL (exclusivo)' if o == 'exc' else '⚪ GRUPOS ANTIGOS', Z.gif(g, t))
    if h == '1703':
        P.setdefault('1706', []).append({'type': 'extendedTextMessage', 'message': {'text': '[PRÉVIA 5 MIN · 17h06 · 🟠 GRUPO ATUAL (exclusivo) · áudio do trio, abaixo]'}}); P['1706'].append(S.EXC['1706'][0])
add('1103', '🟠 GRUPO ATUAL (exclusivo) · depoimento Carolina', D.vid('carolina', D.EXC['1103'][1]))
for h in ('0933', '1206', '1612', '1721', '2109'):
    m, t = M.T[h]; add(h, '🟣 GRUPOS DO MÉTODO PERFEITO', M.msg(m, t))
agora = dt.datetime.now().astimezone()
REG = os.path.expanduser('~/.local/share/ht34/onda3_sex_prev5.json'); R = json.load(open(REG)) if os.path.exists(REG) else {}
a = sys.argv
for h in sorted(P):
    quando = dt.datetime.fromisoformat(S.iso(h)) - dt.timedelta(minutes=5)
    if quando <= agora + dt.timedelta(minutes=1): print(h, 'passou, pulei'); continue
    if '--plano' in a: print(h, quando.strftime('%H:%M'), len(P[h]), 'peças'); continue
    if '--agendar' in a and h not in R:
        r = Q.post({'releaseId': 'JdyS5RoWxQk57twFG9Im', 'accountsFrom': 'accounts', 'accounts': ['KQXPt5wwslHavxEWlJJ7'], 'to': {'type': 'groups', 'ids': ['120363409772085182']},
                    'data': {'messages': P[h]}, 'scheduledTo': quando.isoformat(), 'options': {'shippingSpeed': 'custom', 'customShippingSpeed': {'min': 5, 'max': 10}}})
        R[h] = r.get('id') or str(r); json.dump(R, open(REG, 'w'), indent=1); print(h, quando.strftime('%H:%M'), len(P[h]), R[h], flush=True); time.sleep(4)
