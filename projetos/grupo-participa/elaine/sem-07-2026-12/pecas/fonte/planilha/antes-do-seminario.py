#!/usr/bin/env python3
# Seção ANTES DO SEMINÁRIO (etapa PRÉ) das abas API e E-MAIL e linha ANTES do PAINEL. As linhas já foram inseridas em 24/11; aqui só textos e somas.
# Uso, da raiz: python3 -I <este arquivo>
import json, subprocess
M = '1iUl1EgFvVJnixnumHY-LAuVMpIw14AAPuywtOnFkVYE'
def pl(op, *a):
    r = subprocess.run(['python3', '-I', 'automacao/planilha-local/planilha.py', op, M, *[x if isinstance(x, str) else json.dumps(x, ensure_ascii=False) for x in a]], capture_output=True, text=True)
    j = json.loads(r.stdout or '{"ok":false}'); print(op, a[0], 'ok' if j.get('ok') else r.stdout[:200]); return j.get('r')
for aba, n, a, b, t, tot in (('API', 'API', 7, 16, 59, 26), ('E-MAIL', "'E-MAIL'", 7, 12, 47, 18)):
    u = t - 2; q = f'COUNTIFS(A{a}:A{b};"PRÉ";D{a}:D{b};"<>")'
    pl('gravar', f'{n}!A5', [[f'="ANTES DO SEMINÁRIO  ·  ATÉ 06/12  ·  recuperação e avisos          "&COUNTIF(H{a}:H{b};"ENVIADO")&" de "&{q}&" enviadas"']])
    pl('gravar', f'{n}!A{a}:J{b}', [['PRÉ'] + [''] * 9 for _ in range(a, b + 1)])
    pl('gravar', f'{n}!H{a}:H{b}', [[''] for _ in range(a, b + 1)])
    c = lambda s: f'COUNTIF(H{a}:H{u};"{s}")'
    pl('gravar', f'{n}!A3', [[f'="PEÇAS: "&{tot}+{q}&"     ·     ENVIADAS: "&{c("ENVIADO")}&"     ·     AGENDADAS: "&{c("AGENDADO")}&"     ·     PENDENTES: "&{c("PENDENTE")}&"     ·     ENVIOS: "&TEXT(SUM(I{a}:I{u});"#,##0")&"     ·     CUSTO: R$ "&TEXT(SUM(S{a}:S{u});"#,##0.00")']])
    S = lambda x: f'=SUM({x}{a}:{x}{u})'; p = lambda x, y: f'=IF({y}{t}=0;"";TEXT({x}{t}/{y}{t};"0.0%"))'
    pl('gravar', f'{n}!D{t}', [[f'={tot}+{q}&" peças"']])
    pl('gravar', f'{n}!H{t}:S{t}', [[f'=COUNTIF(H{a}:H{u};"ENVIADO")&" enviadas"', S('I'), S('J'), p('J', 'I'), S('L'), p('L', 'J'), S('N'), p('N', 'J'), S('P'), p('P', 'I'), '', S('S')]])
P = []
for i, (n, u) in ((5, ('API', 57)), (6, ("'E-MAIL'", 45))):
    h = f'{n}!H7:H{u}'; c = lambda s: f'=COUNTIF({h};"{s}")'; s = lambda x: f'=SUM({n}!{x}7:{x}{u})'
    P.append([f'=COUNTIF({n}!A7:A{u};"CPL ?")+COUNTIFS({n}!A7:A{u};"PRÉ";{n}!D7:D{u};"<>")', c('ENVIADO'), c('AGENDADO'), c('APROVADO'), c('REVISÃO'), c('PENDENTE'), s('I'), s('J'), f'=IF(H{i}=0;"";TEXT(I{i}/H{i};"0.0%"))', s('N'), s('S')])
pl('gravar', 'PAINEL!B5:L6', P)
x = lambda n, b: f'COUNTIF({n}!H7:H{b};"ENVIADO")'; y = lambda n, b: f'COUNTIFS({n}!A7:A{b};"PRÉ";{n}!D7:D{b};"<>")'; E = "'E-MAIL'"
sm = lambda c: f'=SUM(API!{c}7:{c}16)+SUM({E}!{c}7:{c}12)'
pl('gravar', 'PAINEL!A14:L14', [['ANTES', 'até 06/12', f'={x("API",16)}&" de "&{y("API",16)}', f'={x(E,12)}&" de "&{y(E,12)}', '·', '·', '·', f'={y("API",16)}+{y(E,12)}', f'={x("API",16)}+{x(E,12)}', sm('I'), sm('N'), sm('S')]])
f = pl('formulas', 'PAINEL!G23')[0][0]
pl('gravar', 'PAINEL!G23', [[f.replace('API!B20', 'API!B7').replace('API!A20', 'API!A7').replace('API!H20', 'API!H7').replace("'E-MAIL'!B16", "'E-MAIL'!B7").replace("'E-MAIL'!A16", "'E-MAIL'!A7").replace("'E-MAIL'!H16", "'E-MAIL'!H7")]])
for n in ('API', 'E-MAIL'): pl('formatar', n, {'regras': [{'r': 'A5:S5', 'fundo': '#E4DFEC', 'cor': '#221F22', 'negrito': True, 'tam': 12, 'h': 'left'}, {'r': 'A7:A16' if n == 'API' else 'A7:A12', 'fundo': '#E4DFEC', 'negrito': True}]})
pl('formatar', 'PAINEL', {'regras': [{'r': 'A14:A14', 'fundo': '#E4DFEC', 'negrito': True}]})
