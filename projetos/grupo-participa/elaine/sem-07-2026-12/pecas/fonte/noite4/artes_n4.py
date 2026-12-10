"""tipo: script · atualizado: 2026-12-10
Artes do Dia 4 (10/12, nova oportunidade): mesmos modelos aprovados (noite1/artes3.py), escolhas em noite4/pecas.py. Grupo: MP4 (gifPlayback) 1080x1350 + JPG.
Uso: ~/mp7-engine/.venv/bin/python noite4/artes_n4.py <saída> [IDs]  →  sem_07_n4_<id>.mp4/.jpg"""
import os, sys
H = os.path.dirname(os.path.abspath(__file__)); sys.dont_write_bytecode = True; sys.path.insert(0, H)
import pecas as P
CENT = '<style>.art.txt .tt{left:8cqw!important;right:8cqw!important;top:50%!important;transform:translateY(-58%);text-align:center}</style>'
def fix(d): d = dict(d); d['extra'] = CENT if d.get('extra') == 'CENT' else d.get('extra', ''); return d
ARTES = {i: v[2] for i, v in P.GRUPO.items()}; ARTES.update({i: v[2] for i, v in P.ENQ.items()})
src = open(H + '/../noite1/artes3.py').read()
a, b = src.index('L1 = '), src.index('JS = ')
src = src[:a] + "GRUPO = {i: (globals()[f], FIX(d)) for i, (f, d) in ARTES.items()}\nAPI = {}\n" + src[b:]
src = src.replace("def nome_arq(i): return f'sem_07_n1v3_{i.lower()}'", "def nome_arq(i): return f'sem_07_n4_{i.lower()}'")
src = src.replace("H = os.path.dirname(os.path.abspath(__file__))", "H = os.path.normpath(%r + '/../noite1')" % H)
exec(compile(src, 'artes_n4', 'exec'), {'__name__': '__main__', 'ARTES': ARTES, 'FIX': fix, '__file__': H + '/../noite1/artes3.py'})
