"""Abas próprias do HT34 (venda de ingresso, estrutura aprovada em 27/11): Visão geral de vendas, Fluxos, Meteóricos, Compradores e Evento.
O código fica em ht_tela.js e ht_tela.css e entra na tela única entre marcas; rodar de novo troca o bloco. O Seminário não muda.
Uso: python3 -I patch_tela3.py"""
import os, sys
D = os.path.dirname(os.path.abspath(__file__))
TELA = os.path.join(D, '../../../elaine/sem-07-2026-12/painel/tela.html')
s = open(TELA, encoding='utf8').read()
JA, JB, CA, CB = '/* HT34 abas: início */', '/* HT34 abas: fim */', '/* HT34 abas css: início */', '/* HT34 abas css: fim */'
for a, b in ((JA, JB), (CA, CB)):
    if a in s: s = s[:s.index(a)] + s[s.index(b) + len(b):]

def troca(a, b, n=1):
    global s
    if b in s and a not in s: return  # já trocado
    c = s.count(a)
    if c != n: sys.exit(f'esperava {n}x e achei {c}x: {a[:90]!r}')
    s = s.replace(a, b)

js = open(os.path.join(D, 'ht_tela.js'), encoding='utf8').read().strip()
css = open(os.path.join(D, 'ht_tela.css'), encoding='utf8').read().strip()
i = s.index('function aplicaPJ(){'); j = s.index('\n', i) + 1
s = s[:j] + JA + '\n' + js + '\n' + JB + '\n' + s[j:]
k = s.index('/* HT34 cores: início */') if '/* HT34 cores: início */' in s else s.index('</style>')
s = s[:k] + CA + '\n' + css + '\n' + CB + '\n' + s[k:]
# a barra de abas muda com o projeto
troca("if(t)t.textContent=p.side}", "if(t)t.textContent=p.side;poeNav()}")
# painel do HT nas abas novas
troca("if(aba=='geral')o+=topo(G,d)+", "if(aba=='geral'&&PROJ=='ht34')o+=htGeral(G,d);else if(aba=='geral')o+=topo(G,d)+")
troca("var y=window.scrollY;$('m').innerHTML=o;", "if(PROJ=='ht34'){if(aba=='flux')o+=htFluxos(G);if(aba=='mete')o+=htMete(G);if(aba=='comp')o+=htComp(G);if(aba=='evt')o+=htEvt(G)}var y=window.scrollY;$('m').innerHTML=o;")
troca("G.liga,aba==", "G.liga,G.ht,aba==")
open(TELA, 'w', encoding='utf8').write(s)
print('abas do HT34 na tela')
