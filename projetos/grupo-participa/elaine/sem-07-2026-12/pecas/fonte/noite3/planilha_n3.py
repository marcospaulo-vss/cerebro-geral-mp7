"""Grava as linhas da 3ª noite (09/12) na planilha sem-07: GRUPO 67-86, API 62-67, E-MAIL 42-47 (E039/E040 inseridas em 45-46). Status REVISÃO (nada enviado);
oferta (G064, G065, E022) = SÓ COM ORDEM; A046 = NÃO PREPARADO."""
import sys, os, json, subprocess, importlib.util as u
sys.dont_write_bytecode = True; H = os.path.dirname(os.path.abspath(__file__))
def mod(n, p): s = u.spec_from_file_location(n, p); m = u.module_from_spec(s); s.loader.exec_module(m); return m
P = mod('p3', H + '/pecas.py'); D = mod('d3', H + '/docs_n3.py'); E = mod('em', H + '/../disparos_email.py')
R = '/Users/admcsm/orca/cerebro-geral-mp7'; S = '1iUl1EgFvVJnixnumHY-LAuVMpIw14AAPuywtOnFkVYE'
def gravar(rng, v):
    o = subprocess.run(['python3', '-I', R + '/automacao/planilha-local/planilha.py', 'gravar', S, rng, json.dumps(v, ensure_ascii=False)], capture_output=True, text=True, cwd=R)
    if '"ok": true' not in o.stdout: print('ERRO', rng, o.stdout[:200], o.stderr[-200:])
cp = lambda i: f'=HYPERLINK("https://docs.google.com/document/d/{D.DOC[i]}/edit";"abrir copy")'
ar = lambda i: f'=HYPERLINK("{P.url(i)}";"abrir arte")'
L = P.L; EST = 'Roteiro do CPL 3 (gravação ainda não disponível às 9h): motivo + o que é dito no minuto + ação no chat; só o link do ao vivo; padrão da Ana'
PUB = 'Grupos atuais do Seminário (#2 #3 #4 #9) · pelo 0541'
NOME = {'G049': 'É hoje · a última noite', 'G050': 'Enquete · quem assiste com você', 'G051': 'História do dia · a aposentadoria dela', 'G052': 'Chame quem decide com você',
 'G053': 'Daqui a pouco', 'G054': 'A sala está aberta', 'G056': 'Começou', 'G057': '10 em 10 · Holding familiar (SIM/NÃO)', 'G058': '10 em 10 · Para quem é (dúvida)',
 'G059': '10 em 10 · Em qual família você se reconhece', 'G060': '10 em 10 · "Depois eu vejo" (qual grupo)', 'G061': 'Ainda dá tempo · o custo de não decidir (PAPEL)',
 'G064': 'Abertura da Sessão · só com ordem', 'G062': '10 em 10 · Por que agora', 'G063': '10 em 10 · Dúvidas do chat', 'G066': 'Depois do encontro · obrigada'}
LIN = {'G049': 68, 'G050': 69, 'G051': 70, 'G052': 71, 'G053': 72, 'G054': 73, 'G056': 75, 'G057': 76, 'G058': 77, 'G059': 78, 'G060': 79, 'G061': 80, 'G064': 81, 'G062': 82, 'G063': 84, 'G066': 85}
for i, r in LIN.items():
    h, s = (P.ENQ.get(i) or P.GRUPO_TODOS[i])[:2]
    st = 'PENDENTE' if i in P.OFERTA else 'REVISÃO'
    ant = ' + grupos antigos (Elaine 0541, Marcio 6247/6536)' if i in P.ANTIGOS else ''
    gravar(f"'GRUPO'!C{r}:H{r}", [[h, NOME[i], L(s), PUB + ant, cp(i), st]])
    gravar(f"'GRUPO'!R{r}", [['Texto + enquete · 0541' if i in P.ENQ else 'GIF (MP4) + texto · 0541 · teste no Contingência']])
    gravar(f"'GRUPO'!T{r}:W{r}", [[P.texto_grupo(i), i.lower() + '-n3', '' if i in P.ENQ else ar(i), EST]])
for i, r in (('G048', 67), ('G055', 74), ('G126', 86)):
    h, tipo, t = P.ACAO[i]; gravar(f"'GRUPO'!G{r}:H{r}", [[cp(i) if i in D.DOC else 'texto na coluna T', 'REVISÃO']]); gravar(f"'GRUPO'!T{r}", [[t]])
gravar("'GRUPO'!G83:H83", [[cp('G065'), 'SÓ COM ORDEM']]); gravar("'GRUPO'!T83", [[D.G065_NOME]])
for i, r in zip(P.API, range(62, 67)):
    h, cod, t, s, _ = P.API[i]
    gravar(f"'API'!D{r}:H{r}", [[{'A041':'É hoje','A042':'Falta 1 hora','A043':'Começou','A044':'Ainda dá tempo','A045':'Ainda dá tempo · 2ª vez (Cadê você)'}[i], L(s) + ' → live da 3ª noite (YouTube)', 'Inscritos (refazer a lista no minuto do envio) · 2.134 às 9h', cp(i), 'REVISÃO']])
    gravar(f"'API'!R{r}", [[f'{t} (APROVADO Utilidade, {{{{2}}}} = 3ª) · 1864']])
    gravar(f"'API'!T{r}:W{r}", [['Imagem + 1 botão (Abrir no YouTube)', f'sem-07-2026-12-{cod}', ar(i), EST]])
gravar("'API'!G67:H67", [[cp('A046'), 'NÃO PREPARADO (oferta por API vira Marketing, R$ 0,47; fica o A045 das 20h15)']])
for i, r in zip(['E019', 'E020', 'E021', 'E039', 'E040', 'E022'], range(42, 48)):
    e = E.P[i]; st = 'PENDENTE' if i == 'E022' else 'REVISÃO'
    gravar(f"'E-MAIL'!A{r}:H{r}", [['CPL 3', '09/12/2026', e[2], e[3], e[7] + ' → live da 3ª noite (YouTube)', 'Inscritos · lista 732 do AC', cp(i) if i in D.DOC else 'ver doc no notas.md', st]])
    gravar(f"'E-MAIL'!R{r}", [[e[4]]])
    gravar(f"'E-MAIL'!U{r}:Y{r}", [[{'E019': 'email-57', 'E020': 'email-58', 'E021': 'email-59', 'E039': 'email-60', 'E040': 'email-61', 'E022': 'email-62'}[i], '', EST, '', i]])
print('ok')
