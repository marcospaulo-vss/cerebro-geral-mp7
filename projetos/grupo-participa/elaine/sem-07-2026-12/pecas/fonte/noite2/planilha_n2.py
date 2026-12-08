"""Grava as linhas da 2ª noite (08/12) na planilha sem-07: GRUPO 50-62, API 55-58, E-MAIL 35-38. Status REVISÃO (nada enviado)."""
import sys, os, json, subprocess, importlib.util as u
sys.dont_write_bytecode = True; H = os.path.dirname(os.path.abspath(__file__))
def mod(n, p): s = u.spec_from_file_location(n, p); m = u.module_from_spec(s); s.loader.exec_module(m); return m
P = mod('p2', H + '/pecas.py'); D = mod('d2', H + '/docs_n2.py'); E = mod('em', H + '/../disparos_email.py')
R = '/Users/admcsm/orca/cerebro-geral-mp7'; S = '1iUl1EgFvVJnixnumHY-LAuVMpIw14AAPuywtOnFkVYE'
def gravar(rng, v):
    o = subprocess.run(['python3', '-I', R + '/automacao/planilha-local/planilha.py', 'gravar', S, rng, json.dumps(v, ensure_ascii=False)], capture_output=True, text=True, cwd=R); print(rng, o.stdout.strip()[:80], o.stderr[-200:])
cp = lambda i: f'=HYPERLINK("https://docs.google.com/document/d/{D.DOC[i]}/edit";"abrir copy")'
L = P.L
NOME = {'G035':'Chame quem decide com você','G036':'Falta 1 hora','G037':'A sala está aberta','G039':'Começou','G040':'10 em 10 · Falta de prioridade (#gratidão)',
 'G041':'10 em 10 · O número da família (SIM/NÃO)','G042':'10 em 10 · O cofre (FAZ SENTIDO)','G043':'10 em 10 · Genro e nora (qual pesa mais)','G044':'Ainda dá tempo · 94% (ZERO)',
 'G045':'10 em 10 · Um imóvel, um filho (dúvidas)','G046':'10 em 10 · Amanhã, a decisão (AMANHÃ)','G047':'Depois do encontro · 3ª noite'}
EST = 'Copy a partir da transcrição da 2ª noite: motivo + história do minuto + ação no chat; link da live e do resumo da 1ª noite (central)'
pub = 'Grupos atuais do Seminário · pelo 1223/0541'
for i, row in zip(['G035','G036','G037'], [50, 51, 52]): pass
lin = {'G035':50,'G036':51,'G037':52,'G039':54,'G040':55,'G041':56,'G042':57,'G043':58,'G044':59,'G045':60,'G046':61,'G047':62}
for i, r in lin.items():
    h, s, _ = P.GRUPO[i]
    gravar(f"'GRUPO'!D{r}:H{r}", [[NOME[i], L(s) + ' · resumo: ' + L(P.central(s)), pub, cp(i), 'REVISÃO']])
    gravar(f"'GRUPO'!R{r}", [['GIF (MP4) + texto · 1223/0541 · teste no Contingência']])
    gravar(f"'GRUPO'!T{r}", [[P.texto_grupo(i)]])
    gravar(f"'GRUPO'!V{r}:W{r}", [[P.video(i), EST]])
ANOME = {'A037':'Falta 1 hora','A038':'Começou','A039':'Ainda dá tempo','A040':'Cadê você'}
for i, r in zip(['A037','A038','A039','A040'], [55, 56, 57, 58]):
    h, cod, t, rv, s, _ = P.API[i]
    gravar(f"'API'!D{r}:H{r}", [[ANOME[i], L(s) + ' · resumo: ' + L(P.central(s)) + ' → live 2 YouTube / central', 'Inscritos (refazer a lista no minuto do envio)', cp(i), 'REVISÃO']])
    gravar(f"'API'!R{r}", [[f'{t} (EM ANÁLISE Utilidade, 08/12 15h50) · reserva aprovada {rv} · 1864']])
    gravar(f"'API'!T{r}:W{r}", [['Imagem + 2 botões (YouTube e Resumo)', f'sem-07-2026-12-{cod}', P.url(i), EST]])
ENOME = {'E017':'Falta 1 hora','E018':'Começou','E037':'Ainda dá tempo','E038':'Cadê você'}
for i, r in zip(['E017','E018','E037','E038'], [35, 36, 37, 38]):
    e = E.P[i]
    gravar(f"'E-MAIL'!A{r}:H{r}", [['CPL 2', '08/12/2026', e[2], ENOME[i], e[7] + ' → live 2 YouTube (+ resumo na central)', 'Inscritos · lista 732 do AC', cp(i), 'REVISÃO']])
    gravar(f"'E-MAIL'!R{r}", [[e[4]]])
    gravar(f"'E-MAIL'!W{r}:Y{r}", [[EST, '', i]])
