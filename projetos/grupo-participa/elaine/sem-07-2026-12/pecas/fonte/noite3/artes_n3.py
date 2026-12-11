"""Artes da 3ª noite (09/12): mesmos modelos aprovados da 1ª (noite1/artes3.py), textos e escolhas em noite2/pecas.py (ARTE_GRUPO e API).
Grupo: MP4 (gifPlayback) 1080x1350 + JPG; API: JPG 1080x1080. Uso: <python com playwright> noite2/artes_n2.py <saída> [IDs]"""
import os, sys
H = os.path.dirname(os.path.abspath(__file__)); sys.dont_write_bytecode = True; sys.path.insert(0, H)
import pecas as P
src = open(H + '/../noite1/artes3.py').read()
a, b = src.index('L1 = '), src.index('JS = ')
nova = ("GRUPO = {i: (globals()[f], d) for i, (f, d) in PEC.ARTE_GRUPO.items()}\n"
        "API = {i: (globals()[v[4][0]], v[4][1]) for i, v in PEC.API.items()}\n")
src = src[:a] + nova + src[b:]
src = src.replace("def nome_arq(i): return f'sem_07_n1v3_{i.lower()}'", 'def nome_arq(i): return PEC.nome_arq(i)')
src = src.replace("H = os.path.dirname(os.path.abspath(__file__))", "H = os.path.normpath(%r + '/../noite1')" % H)
exec(compile(src, 'artes_n2', 'exec'), {'__name__': '__main__', 'PEC': P, '__file__': H + '/../noite1/artes3.py'})
