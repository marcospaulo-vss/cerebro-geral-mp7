"""tipo: script · atualizado: 2026-12-11
Sexta 11/12 do Meteórico HT34, versão QUADRADA (pedido do Marcos 11/12 01h1x: o GIF 4:5 aparecia cortado no WhatsApp).
Mesmos textos do onda3_sex_gif.py; GIF 1080x1080 (fonte/met/gif-sex.js, artes/gif-sex-q/); URLs em ~/.local/share/ht34/gif_sex_q_urls.tsv.
09h07 (exclusivo): texto exato do artefato, link tc-0907 só no fim (o ?revelar=1#oferta das 02h foi desfeito às 02h3x por ordem dele).
Grupos novos (auditoria 11/12 01h40, 1410 confirmado admin): Reunião Direto ao Ponto 16/10 (3), Reunião Exclusiva 19/10 (5), ATM 21/10 (7) recebem
os 8 antigos; CNHF AGO26 Adv/Cont/Outros = grupos "Método Perfeito - 03/11" (69) e Última Live MP (2) recebem só 07h03 (MP fica como o BF26:
peças de oferta só com ordem dele; 08h03/08h33 não chegariam antes das 8h30). Pelo 5975: Imersão Online Holding Total (HT33, 2) e ATM Aula 1 (1).
Uso: --teste | --agendar     Registro ~/.local/share/ht34/onda3_sex_gifq.json"""
import json, os, sys, time
sys.dont_write_bytecode = True; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.argv, _a = sys.argv[:1], sys.argv
import onda3_sex_gif as G
sys.argv = _a; S, Q = G.S, G.Q
U = dict(l.rstrip('\n').split('\t') for l in open(os.path.expanduser('~/.local/share/ht34/gif_sex_q_urls.tsv')))
X = dict(G.X); assert X['0907'].count('/tc-0907') == 2
# 11/12 02h3x, ordem dele ("não invente nada, é o que está no artefato"): 09h07 volta ao texto exato do artefato (link só em "A inscrição é por aqui", tc-0907 sem ?revelar)
X['0907'] = X['0907'].replace('com todos os detalhes: https://r.timeholdingbrasil.com.br/tc-0907\n', 'com todos os detalhes.\n', 1); assert X['0907'].count('/tc-0907') == 1 and 'revelar' not in X['0907']
A = G.A
N = json.load(open(os.path.expanduser('~/.local/share/ht34/novos_1410.json')))
MP = {'izSQAE8NGzHHMEO1MLUD', 'ABZK6WEEczgaCy8gXnsJ', 'oXbYuz4D6XmhRpor0f6Q', 'KAN2mZ8LhdfZaChbh31j'}
N5975 = {'KFHgyVwFyMlb8avQxDfj': ('Imersão Online Holding Total (HT33)', ['120363431965445408', '120363412931977364']),
         'bdONTuTbmEjQM9FiY4qP': ('ATM Aula 1', ['120363429621720212'])}
N1410 = {r: tuple(v) for r, v in N.items()}
OPT_MP = {'shippingSpeed': 'custom', 'customShippingSpeed': {'min': 15, 'max': 30}, 'customChunkSize': 10, 'customChunkIntervalRange': {'min': 1, 'max': 2}}
gif = lambda g, t: {'type': 'videoMessage', 'message': {'video': {'url': U[g]}, 'gifPlayback': True, 'caption': t}}
PECAS = sorted([(h, 'exc', 'e' + h, X[h], True) for h in X] + [(h, 'ant', 'a' + h, t, todos) for h, (todos, t) in A.items()])
assert all(('e' if o == 'exc' else 'a') + h in U for h, o, *_ in PECAS)
REG = os.path.expanduser('~/.local/share/ht34/onda3_sex_gifq.json'); R = json.load(open(REG)) if os.path.exists(REG) else {}
def salva(): json.dump(R, open(REG, 'w'), indent=1)
def alvos(h, todos):
    for conta, grupo in ((Q.C5975, Q.A5975), (Q.C1410, Q.A1410), (Q.C5975, N5975), (Q.C1410, N1410)):
        for rid, (nome, gids) in grupo.items():
            if rid in MP: 
                if h == '0703': yield conta, rid, nome, gids, OPT_MP
                continue
            if not todos and rid in S.BF26: continue
            yield conta, rid, nome, gids, Q.OPT
a = sys.argv
if '--plano' in a:
    for h, o, g, t, todos in PECAS:
        if o == 'exc': print(h, 'exc', len(Q.GIDS_EXC)); continue
        L = list(alvos(h, todos)); print(h, 'ant', len(L), 'campanhas', sum(len(x[3]) for x in L), 'grupos')
if '--teste' in a:
    ms = [{'type': 'extendedTextMessage', 'message': {'text': '*PRÉVIA 2 · HT34 · SEXTA 11/12 · GIF QUADRADO*\nOrdem de horário. 🟠 GRUPO ATUAL = exclusivo (pelo 1410). ⚪ GRUPO ANTIGO = grupos antigos do Marcio (5975 e 1410). A 1ª linha de cada legenda é só desta prévia.'}}]
    for h, o, g, t, todos in PECAS:
        rot = '🟠 GRUPO ATUAL (exclusivo)' if o == 'exc' else '⚪ GRUPO ANTIGO' + ('' if todos else ' (sem os grupos do Método Perfeito)')
        if h == '0907': rot += ' · link abre direto na oferta'
        ms.append(gif(g, f'[PRÉVIA · {h[:2]}h{h[2:]} · {rot}]\n\n{t}'))
        if h == '1703': ms += [{'type': 'extendedTextMessage', 'message': {'text': '[PRÉVIA · 17h06 · 🟠 GRUPO ATUAL (exclusivo) · áudio do trio, abaixo]'}}, S.EXC['1706'][0]]
    print('teste', Q.post({'releaseId': 'JdyS5RoWxQk57twFG9Im', 'accountsFrom': 'accounts', 'accounts': ['KQXPt5wwslHavxEWlJJ7'], 'to': {'type': 'groups', 'ids': ['120363409772085182']}, 'data': {'messages': ms},
                           'options': {'shippingSpeed': 'custom', 'customShippingSpeed': {'min': 8, 'max': 15}}}))
if '--agendar' in a:
    for h, o, g, t, todos in PECAS:
        if o == 'exc':
            p = 'exc-' + h
            if p in R: continue
            r = Q.post({'releaseId': Q.REL_EXC, 'accountsFrom': 'accounts', 'accounts': [Q.C1410], 'to': {'type': 'groups', 'ids': Q.GIDS_EXC}, 'data': {'messages': [gif(g, t)]}, 'scheduledTo': S.iso(h),
                        'options': {'shippingSpeed': 'custom', 'customShippingSpeed': {'min': 40, 'max': 70}}})
            R[p] = r.get('id') or str(r); salva(); print(p, R[p], flush=True); time.sleep(5); continue
        for conta, rid, nome, gids, opt in alvos(h, todos):
            p = f'ant-{h}-{rid}'
            if p in R: continue
            r = Q.post({'releaseId': rid, 'accountsFrom': 'accounts', 'accounts': [conta], 'to': {'type': 'groups', 'ids': gids}, 'data': {'messages': [gif(g, t)]}, 'options': opt, 'scheduledTo': S.iso(h)})
            R[p] = r.get('id') or str(r); salva(); print(p, nome, len(gids), R[p], flush=True); time.sleep(8)
