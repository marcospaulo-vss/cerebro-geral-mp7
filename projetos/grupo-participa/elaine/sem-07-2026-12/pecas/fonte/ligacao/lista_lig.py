"""Lista da ligação (LigueLead, sem API: o Marcos sobe o CSV à mão) para os inscritos do Seminário.
Mesmo público da API da noite (f21.alvo: inscritos, sem quem apertou Sair, sem equipe, sem teste). Colunas: nome, telefone.
O CSV tem dado de lead: sai em ~/Downloads/sem-07-ligacao (fora do git). Rodar da raiz do repo: python3 -I .../ligacao/lista_lig.py L001"""
import csv, os, sys
D = os.path.dirname(os.path.abspath(__file__)); sys.dont_write_bytecode = True
cod = sys.argv[1]; F = open(os.path.join(D, '..', 'faltam3', 'f21.py')).read(); sys.argv = ['x', '--nada']; ns = {'__name__': 'f21'}; ns['ns'] = ns; exec(F[:F.index("modo = sys.argv[1]")], ns)
A = open(os.path.join(D, '..', 'noite1', 'api.py')).read(); i = A.index('def nomes'); exec(A[i:A.index('def msg')], ns)
a, n, s = ns['alvo'](f'lig-{cod.lower()}'); N = ns['nomes']()
o = os.path.expanduser('~/Downloads/sem-07-ligacao'); os.makedirs(o, exist_ok=True); f = f'{o}/{cod.lower()}-inscritos-{len(a)}.csv'
with open(f, 'w', newline='') as h:
    w = csv.writer(h); w.writerow(['nome', 'telefone'])
    for t in a: w.writerow([N.get(t, '') or 'Olá', t])
print(cod, 'inscritos', n, '· na lista', len(a), '·', f)
