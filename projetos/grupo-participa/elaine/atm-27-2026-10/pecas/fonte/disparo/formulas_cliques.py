# Grava as fórmulas de cliques (n8n CLIQUES · Switchy) nas abas API e GRUPO da planilha do ATM 2 Elaine.
import json, subprocess, sys
PL, S = sys.argv[1], '1-Hiw6t2EFk1b8lU8_dtQGztFcTlTTgse3VWAqYtda9U'
W = 'https://n8n.grupoparticipa.app.br/webhook/switchy-cliques-1e2ad2e9633a'
def g(rng, val): print(rng, subprocess.run(['python3', '-I', PL, 'gravar', S, rng, json.dumps(val)], capture_output=True, text=True).stdout.strip())
dt = lambda b, h: f'TEXT({b};"dd/mm/yyyy")&" "&IF(ISNUMBER({h});TEXT({h};"hh:mm");{h})'
slug = lambda e: f'REGEXEXTRACT(FORMULATEXT({e});"br/([^""]+)")'
def cliques(r, extra=''):
    return f'=IF(OR(H{r}="";H{r}="—");"";IFERROR(VALUE(IMPORTDATA("{W}?l="&{slug("E"+str(r))}&"&de="&ENCODEURL({dt("B"+str(r), "H"+str(r))}){extra}));""))'
# API, não inscritos: o link é o mesmo nos três envios; cada um conta até o próximo envio.
prox = {49: 51, 51: 53}
for r in (49, 51, 53):
    ex = f'&"&ate="&ENCODEURL({dt("B"+str(prox[r]), "IF(H"+str(prox[r])+"=\"\";C"+str(prox[r])+";H"+str(prox[r])+")")})' if r in prox else ''
    g(f'API!P{r}:Q{r}', [[cliques(r, ex), f'=IFERROR(P{r}/L{r};"")']])
# GRUPO: link próprio por peça; CLIQUES desde o envio e na 1ª hora.
g('GRUPO!Q69:R69', [['CLIQUES', 'CLIQUES 1ª HORA']])
for r in (72, 74, 75, 78, 79, 80, 81):
    g(f'GRUPO!Q{r}:R{r}', [[cliques(r), cliques(r, '&"&h=1"')]])
