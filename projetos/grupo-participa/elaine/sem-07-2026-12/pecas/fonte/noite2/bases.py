"""2ª noite (08/12), tarefa do Arthur no ClickUp 17tya51530g: três bases com mensagem diferente.
B1 presentes de ontem (lista do Victor, ~/.local/share/sem-07/noite2/presentes.csv, fora do git), B2 inscritos menos B1, B3 MQL antigo (lista 744) sem inscritos.
Só conta e salva as listas em ~/.local/share/sem-07/noite2/ (dado de lead fora do git). Rodar da raiz do repo: python3 -I .../noite2/bases.py"""
import csv, json, os, re, sys
sys.dont_write_bytecode = True; D = os.path.dirname(os.path.abspath(__file__)); W = os.path.expanduser('~/.local/share/sem-07/noite2'); os.makedirs(W, exist_ok=True)
F = open(os.path.join(D, '..', 'faltam3', 'f21.py')).read(); sys.argv = ['x', '--nada']; ns = {'__name__': 'f21'}; ns['ns'] = ns; exec(F[:F.index("modo = sys.argv[1]")], ns)
ins, n_ins, _ = ns['alvo']('noite2-contagem')
M = open(os.path.join(D, '..', 'mql', 'api_mqlantigo.py')).read(); mq = {'__name__': 'mq'}; sys.argv = ['x', 'nada']; exec(M[:M.index("modo = sys.argv[1]")], mq)
b3, n3, f3 = mq['alvo']('noite2')
pres = set()
P = os.path.join(W, 'presentes.csv')
if os.path.exists(P):
    for l in csv.reader(open(P)):
        for c in l:
            t = mq['norm'](c)
            if t: pres.add(t)
b1 = [t for t in ins if t in pres]; b2 = [t for t in ins if t not in pres]; ins_s = set(ins); b3 = [x for x in b3 if x['to'] not in ins_s and x['to'] not in pres]
json.dump({'b1': b1, 'b2': b2, 'b3': b3}, open(os.path.join(W, 'bases.json'), 'w'))
print(f'inscritos (sem Sair/equipe/teste): {len(ins)} de {n_ins} · lista do Victor: {len(pres)} números ({"recebida" if pres else "ainda não chegou"})')
print(f'B1 presentes: {len(b1)} · B2 ausentes: {len(b2)} · B3 base não inscrita (MQL antigo, com telefone): {len(b3)} de {n3} · fora da B3: {f3}')
