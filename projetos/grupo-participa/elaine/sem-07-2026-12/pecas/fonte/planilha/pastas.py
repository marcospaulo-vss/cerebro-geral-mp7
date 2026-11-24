#!/usr/bin/env python3
# Pastas da régua: RECUPERAÇÃO, FALTAM 5 a 1 e CAPTAÇÃO nas abas API, E-MAIL e GRUPO (antes: etapa PRÉ), e colunas ESTRATÉGIA e APRENDIZADO.
# As linhas do GRUPO (5 a 21) já foram inseridas em 24/11. Uso, da raiz: python3 -I <este arquivo>
import json, subprocess
M = '1iUl1EgFvVJnixnumHY-LAuVMpIw14AAPuywtOnFkVYE'; E = "'E-MAIL'"
def pl(op, *a):
    r = subprocess.run(['python3', '-I', 'automacao/planilha-local/planilha.py', op, M, *[x if isinstance(x, str) else json.dumps(x, ensure_ascii=False) for x in a]], capture_output=True, text=True)
    j = json.loads(r.stdout or '{"ok":false}')
    if not j.get('ok'): print('ERRO', op, a[0], r.stdout[:200])
    return j.get('r')
DT = {5: '02/12/2026', 4: '03/12/2026', 3: '04/12/2026', 2: '05/12/2026', 1: '06/12/2026'}
F = lambda n: [[f'FALTAM {k}', DT[k]] for k in (5, 4, 3, 2, 1) for _ in range(n)]
for aba, a, linhas in (('API', 7, [['RECUPERAÇÃO', '']] * 14 + F(2)), (E, 7, [['RECUPERAÇÃO', '']] + F(1)), ('GRUPO', 7, [['CAPTAÇÃO', '']] * 4 + F(2))):
    b = a + len(linhas) - 1
    pl('gravar', f'{aba}!A{a}:B{b}', linhas)
    if aba == 'GRUPO': pl('gravar', f'GRUPO!C{a}:J{b}', [[''] * 8 for _ in linhas]); pl('gravar', f'GRUPO!A5', [[f'="ANTES DO SEMINÁRIO  ·  captação e contagem          "&COUNTIF(H{a}:H{b};"ENVIADO")&" de "&COUNTIF(D{a}:D{b};"?*")&" enviadas"']])
    else: pl('gravar', f'{aba}!A5', [[f'="ANTES DO SEMINÁRIO  ·  recuperação e faltam 5 a 1          "&COUNTIF(H{a}:H{b};"ENVIADO")&" de "&COUNTIF(D{a}:D{b};"?*")&" enviadas"']])
# fórmulas
for aba, u, t, tot, pre in (('API', 71, 73, 26, 30), (E, 45, 47, 18, 12), ('GRUPO', 125, 127, 90, 20)):
    q = f'COUNTIF(D7:D{pre};"?*")'; c = lambda s: f'COUNTIF(H7:H{u};"{s}")'
    pl('gravar', f'{aba}!A3', [[f'="PEÇAS: "&{tot}+{q}&"     ·     ENVIADAS: "&{c("ENVIADO")}&"     ·     AGENDADAS: "&{c("AGENDADO")}&"     ·     PENDENTES: "&{c("PENDENTE")}&"     ·     ENVIOS: "&TEXT(SUM(I7:I{u});"#,##0")&"     ·     CUSTO: R$ "&TEXT(SUM(S7:S{u});"#,##0.00")']])
    pl('gravar', f'{aba}!D{t}', [[f'={tot}+{q}&" peças"']])
    S = lambda x: f'=SUM({x}7:{x}{u})'; p = lambda x, y: f'=IF({y}{t}=0;"";TEXT({x}{t}/{y}{t};"0.0%"))'
    pl('gravar', f'{aba}!H{t}:S{t}', [[f'={c("ENVIADO")}&" enviadas"', S('I'), S('J'), p('J', 'I'), S('L'), p('L', 'J'), S('N'), p('N', 'J'), S('P'), p('P', 'I'), '', S('S')]])
P = []
for i, (n, u, pre) in ((5, ('API', 71, 30)), (6, (E, 45, 12)), (7, ('GRUPO', 125, 20))):
    h = f'{n}!H7:H{u}'; c = lambda s: f'=COUNTIF({h};"{s}")'; s = lambda x: f'=SUM({n}!{x}7:{x}{u})'
    P.append([f'=COUNTIF({n}!A7:A{u};"CPL ?")+COUNTIF({n}!D7:D{pre};"?*")', c('ENVIADO'), c('AGENDADO'), c('APROVADO'), c('REVISÃO'), c('PENDENTE'), s('I'), s('J'), f'=IF(H{i}=0;"";TEXT(I{i}/H{i};"0.0%"))', s('N'), s('S')])
pl('gravar', 'PAINEL!B5:L7', P)
A3 = (('API', 30), (E, 12), ('GRUPO', 20)); x = lambda n, b: f'COUNTIF({n}!H7:H{b};"ENVIADO")'; y = lambda n, b: f'COUNTIF({n}!D7:D{b};"?*")'
sm = lambda c: '=' + '+'.join(f'SUM({n}!{c}7:{c}{b})' for n, b in A3)
pl('gravar', 'PAINEL!A14:L14', [['ANTES', 'até 06/12'] + [f'={x(n,b)}&" de "&{y(n,b)}' for n, b in A3] + ['·', '·', '=' + '+'.join(y(n, b) for n, b in A3), '=' + '+'.join(x(n, b) for n, b in A3), sm('I'), sm('N'), sm('S')]])
f = pl('formulas', 'PAINEL!G23')[0][0]
for v in 'BAH': f = f.replace(f'GRUPO!{v}24', f'GRUPO!{v}7')
pl('gravar', 'PAINEL!G23', [[f]])
# colunas novas
for n, cols in (('API', (('W', 'X'), ['ESTRATÉGIA', 'APRENDIZADO'])), ('E-MAIL', (('W', 'X'), ['ESTRATÉGIA', 'APRENDIZADO'])), ('GRUPO', (('T', 'X'), ['TEXTO DA MENSAGEM', 'CÓDIGO', 'LINK DA ARTE', 'ESTRATÉGIA', 'APRENDIZADO']))):
    v = pl('ler', f"'{n}'!A1:A130")
    for i, l in enumerate(v, 1):
        if l[0] == 'ETAPA': pl('gravar', f"'{n}'!{cols[0][0]}{i}:{cols[0][1]}{i}", [cols[1]]); pl('formatar', n, {'regras': [{'r': f'{cols[0][0]}{i}:{cols[0][1]}{i}', 'fundo': '#2F2F2F', 'cor': '#FFFFFF', 'negrito': True, 'tam': 9}]})
    pl('formatar', n, {'larguras': [[23, 200], [24, 260]] + ([[20, 320], [21, 110], [22, 160]] if n == 'GRUPO' else [])})
    b = {'API': 30, 'E-MAIL': 12, 'GRUPO': 20}[n]
    pl('formatar', n, {'regras': [{'r': 'A5:S5', 'fundo': '#E4DFEC', 'cor': '#221F22', 'negrito': True, 'tam': 12, 'h': 'left'}, {'r': f'A7:A{b}', 'fundo': '#E4DFEC', 'negrito': True}]})
    pl('formatar', n, {'larguras': [[1, 110]]})
print('ok')
