"""tipo: script · atualizado: 2026-12-11
Versão do GRUPO DO MÉTODO PERFEITO das peças de sexta 11/12 (Meteórico HT34), pela nota "Grupo do MP" de cada peça no artefato do Arthur
e no Slack (10/12 17h32). Grupos: CNHF AGO26 Advogados/Contadores/Outros (Método Perfeito 03/11, 69) + Última Live MP (2), pelo 1410
(ordem do Marcos 11/12 08h: "o que tem muitos grupos do método perfeito"). 14h21 não sai no MP (artefato). BF26 fora.
Uso: --teste | --agendar     Registro ~/.local/share/ht34/onda3_sex_mp.json"""
import json, os, sys, time
sys.dont_write_bytecode = True; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.argv, _a = sys.argv[:1], sys.argv
import onda3_sex_gifq as Z, onda3_sex_depo as D
sys.argv = _a; S, Q = Z.S, Z.Q
MPL = 'https://r.timeholdingbrasil.com.br/mp-grupo'
A = {h: t for h, (_, t) in Z.A.items()}
def troca(t, a, b):
    assert t.count(a) == 1, a; return t.replace(a, b)
T = {}
T['0933'] = (None, f'Meus amigos do Método Perfeito, como eu prometi, *vocês têm a isenção no Holding Total*, a imersão ao vivo pelo Zoom *de 18 a 20 de dezembro*, das 10h às 18h. Para garantir o seu lugar, *falta só confirmar a vaga* por aqui: {MPL}\n\nÉ ao vivo e *não fica gravado*, então já bloqueie esses três dias na agenda.')
t = A['1206']; i = t.index('O investimento é de'); j = t.index('\n\n_Holding Familiar')
T['1206'] = ('gif:a1206', t[:i] + f'Quem é do Método Perfeito já tem a isenção, como eu prometi, e só precisa confirmar a vaga por aqui: {MPL}' + t[j:])
T['1342'] = ('vid:giorgio', troca(D.ANT['1342'][1], 'https://r.holdingtotal.com.br/ga-1342', MPL))
T['1612'] = ('gif:a1612', troca(A['1612'], 'https://r.holdingtotal.com.br/ga-1612', MPL))
T['1721'] = ('gif:a1721', troca(A['1721'], 'https://r.holdingtotal.com.br/ga-1721', MPL))
t = D.ANT['1936'][1]; i = t.index('O Holding Total é')
T['1936'] = ('vid:cesar', t[:i] + f'Quem é do Método Perfeito já tem a isenção e só precisa confirmar a vaga por aqui: {MPL}')
t = troca(A['2109'], ', e o investimento é de *R$ 297 à vista ou 12x de R$ 32*.', '. Quem é do Método Perfeito já tem a isenção, como eu prometi.')
T['2109'] = ('gif:a2109', troca(t, 'a inscrição é por aqui: https://r.holdingtotal.com.br/ga-2109', f'é só confirmar a vaga por aqui: {MPL}'))
T['2236'] = ('vid:hazime', troca(D.ANT['2236'][1], 'https://r.holdingtotal.com.br/ga-2236', MPL))
assert all('297' not in t and 'ga-' not in t and 'aula' not in t.lower() for _, t in T.values())
def msg(m, t):
    if m is None: return {'type': 'extendedTextMessage', 'message': {'text': t}}
    k, n = m.split(':'); return Z.gif(n, t) if k == 'gif' else D.vid(n, t)
ALVOS = [(c, rid, n, g) for c, rid, n, g, o in Z.alvos('0703', True) if rid in Z.MP]
REG = os.path.expanduser('~/.local/share/ht34/onda3_sex_mp.json'); R = json.load(open(REG)) if os.path.exists(REG) else {}
a = sys.argv
if '--teste' in a:
    ms = [{'type': 'extendedTextMessage', 'message': {'text': '*PRÉVIA 4 · HT34 · SEXTA 11/12 · GRUPOS DO MÉTODO PERFEITO (71 grupos)*\nOrdem de horário. A 1ª linha de cada mensagem é só desta prévia.'}}]
    for h in sorted(T):
        m, t = T[h]; ms.append(msg(m, f'[PRÉVIA · {h[:2]}h{h[2:]} · 🟣 GRUPOS DO MÉTODO PERFEITO]\n\n{t}'))
    print('teste', Q.post({'releaseId': 'JdyS5RoWxQk57twFG9Im', 'accountsFrom': 'accounts', 'accounts': ['KQXPt5wwslHavxEWlJJ7'], 'to': {'type': 'groups', 'ids': ['120363409772085182']}, 'data': {'messages': ms},
                           'options': {'shippingSpeed': 'custom', 'customShippingSpeed': {'min': 8, 'max': 15}}}))
if '--agendar' in a:
    for h in sorted(T):
        m, t = T[h]
        for c, rid, n, g in ALVOS:
            p = f'mp-{h}-{rid}'
            if p in R: continue
            r = Q.post({'releaseId': rid, 'accountsFrom': 'accounts', 'accounts': [c], 'to': {'type': 'groups', 'ids': g}, 'data': {'messages': [msg(m, t)]}, 'options': Z.OPT_MP, 'scheduledTo': S.iso(h)})
            R[p] = r.get('id') or str(r); json.dump(R, open(REG, 'w'), indent=1); print(p, n, len(g), R[p], flush=True); time.sleep(8)
if '--ver' in a:
    for h in sorted(T): print('=====', h, T[h][0]); print(T[h][1])
