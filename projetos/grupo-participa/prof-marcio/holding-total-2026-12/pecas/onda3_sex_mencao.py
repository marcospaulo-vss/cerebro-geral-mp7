"""tipo: script · atualizado: 2026-12-11
Ordem do Marcos 11/12 09h0x: "todas as mensagens" dos grupos com MENCIONAR TODOS (sem os admins). O SendFlow não edita ação agendada:
para cada peça ainda futura, cria a ação nova com mentionAllParticipants + mentionAllSkipAdmins e cancela a antiga (registro atualizado).
Vale para exclusivo, antigos e grupos do Método Perfeito. Uso: --agendar"""
import json, os, sys, time, datetime as dt
sys.dont_write_bytecode = True; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.argv, _a = sys.argv[:1], sys.argv
import onda3_sex_gifq as Z, onda3_sex_depo as D, onda3_sex_mp as M
sys.argv = _a; S, Q = Z.S, Z.Q
MEN = {'mentionAllParticipants': True, 'mentionAllSkipAdmins': True}
L = os.path.expanduser('~/.local/share/ht34/')
def com(m): return {**m, 'options': {**m.get('options', {}), **MEN}}
EXC_SPEED = {'shippingSpeed': 'custom', 'customShippingSpeed': {'min': 40, 'max': 70}}
I = []  # (hora, arquivo, chave, payload)
for h, o, g, t, todos in Z.PECAS:
    if o == 'exc': I.append((h, 'onda3_sex_gifq.json', 'exc-' + h, {'releaseId': Q.REL_EXC, 'accountsFrom': 'accounts', 'accounts': [Q.C1410], 'to': {'type': 'groups', 'ids': Q.GIDS_EXC}, 'data': {'messages': [com(Z.gif(g, t))]}, 'options': EXC_SPEED}))
    else:
        for c, rid, n, gids, opt in Z.alvos(h, todos): I.append((h, 'onda3_sex_gifq.json', f'ant-{h}-{rid}', {'releaseId': rid, 'accountsFrom': 'accounts', 'accounts': [c], 'to': {'type': 'groups', 'ids': gids}, 'data': {'messages': [com(Z.gif(g, t))]}, 'options': opt}))
I.append(('1706', 'onda3_sex.json', 'exc-1706', {'releaseId': Q.REL_EXC, 'accountsFrom': 'accounts', 'accounts': [Q.C1410], 'to': {'type': 'groups', 'ids': Q.GIDS_EXC}, 'data': {'messages': [com(m) for m in S.EXC['1706']]}, 'options': EXC_SPEED}))
I.append(('1103', 'onda3_sex_depo.json', 'exc-1103', {'releaseId': Q.REL_EXC, 'accountsFrom': 'accounts', 'accounts': [Q.C1410], 'to': {'type': 'groups', 'ids': Q.GIDS_EXC}, 'data': {'messages': [com(D.vid('carolina', D.EXC['1103'][1]))]}, 'options': EXC_SPEED}))
for h in ('0933', '1206', '1612', '1721', '2109'):
    m, t = M.T[h]
    for c, rid, n, gids in M.ALVOS: I.append((h, 'onda3_sex_mp.json', f'mp-{h}-{rid}', {'releaseId': rid, 'accountsFrom': 'accounts', 'accounts': [c], 'to': {'type': 'groups', 'ids': gids}, 'data': {'messages': [com(M.msg(m, t))]}, 'options': Z.OPT_MP}))
agora = dt.datetime.now().astimezone(); REGS = {}; VELHOS = []
for h, f, k, p in sorted(I):
    if dt.datetime.fromisoformat(S.iso(h)) <= agora + dt.timedelta(minutes=2): continue
    R = REGS.setdefault(f, json.load(open(L + f)))
    velho = R.get(k)
    if not velho or k + '#men' in R: continue
    if '--agendar' in sys.argv:
        r = Q.post({**p, 'scheduledTo': S.iso(h)}); novo = r.get('id')
        if not novo: print('FALHOU', k, r, flush=True); continue
        R[k] = novo; R[k + '#men'] = velho; json.dump(R, open(L + f, 'w'), indent=1); VELHOS.append(velho)
        open(L + 'mencao_cancelar.txt', 'a').write(velho + '\n'); print(h, k, velho, '->', novo, flush=True); time.sleep(4)
    else: print(h, k, velho)
