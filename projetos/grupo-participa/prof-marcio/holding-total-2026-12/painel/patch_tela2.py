"""Segunda leva de ajustes da tela única para o HT34 (depois do patch_tela.py). Cada troca confere a contagem; roda uma vez."""
import os, sys
D = os.path.dirname(os.path.abspath(__file__)); TELA = os.path.join(D, '../../../elaine/sem-07-2026-12/painel/tela.html')
s = open(TELA, encoding='utf8').read()
if "PROJ=='ht34'?'Próximo Meteórico'" in s: sys.exit('já aplicado')
def troca(a, b, n=1):
    global s
    c = s.count(a)
    if c != n: sys.exit(f'esperava {n}x e achei {c}x: {a[:90]!r}')
    s = s.replace(a, b)
# onboarding da API desenhado é o do Seminário (aplicado à mão em 26/11 e registrado aqui)
if "if(PROJ=='ht34')return '<div class=\"vz\">O onboarding por API do HT34" not in s:
    troca("function fluxoApi(d,G){if(!FX)return '<div class=\"vz\">Carregando o desenho do fluxo.</div>';", "function fluxoApi(d,G){if(!FX)return '<div class=\"vz\">Carregando o desenho do fluxo.</div>';if(PROJ=='ht34')return '<div class=\"vz\">O onboarding por API do HT34 (confirmação da compra, grupo e formulário) aparece aqui quando o fluxo for montado. Prazo: 27/11 12h.</div>';")
# Meteóricos no lugar das lives de aquecimento
troca("/AQUEC/.test(l.tipo)?'Live de aquecimento'", "/METE/.test(l.tipo)?'Meteórico':/AQUEC/.test(l.tipo)?'Live de aquecimento'")
troca("aq=P0.filter(function(x){return /AQUEC/.test(x.l.tipo)})[0]", "aq=P0.filter(function(x){return /AQUEC|METE/.test(x.l.tipo)})[0]")
troca("'<small>Próxima live de aquecimento</small><b>'", "'<small>'+(PROJ=='ht34'?'Próximo Meteórico':'Próxima live de aquecimento')+'</small><b>'")
troca("'<small>Live de aquecimento</small><b>Sem data ainda</b>", "'<small>'+(PROJ=='ht34'?'Meteórico':'Live de aquecimento')+'</small><b>Sem data ainda</b>")
# número e automações de cada projeto
troca("L('Número final 1864',", "L('Número final '+(PROJ=='ht34'?'7946':'1864'),")
troca("L('Confirmação (653)',", "L(PROJ=='ht34'?'Matrícula (650)':'Confirmação (653)',")
troca("L('Jornada (654)',", "L(PROJ=='ht34'?'Recuperação da ativação':'Jornada (654)',")
# Saúde do sistema: sem leitura em vez de "lido há NaN min"
troca("pil(x[1]==null?'':r?'bom':'critico',x[1]==null?'aguardando':r?'ok':'parou')", "pil(x[1]==null||x[1]!==x[1]?'':r?'bom':'critico',x[1]==null||x[1]!==x[1]?'aguardando':r?'ok':'parou')")
troca("(x[3]||(x[1]==null?'sem leitura':'lido há '+x[1]+' min'))", "(x[3]||(x[1]==null||x[1]!==x[1]?'sem leitura':'lido há '+x[1]+' min'))")
open(TELA, 'w', encoding='utf8').write(s); print('ok')
