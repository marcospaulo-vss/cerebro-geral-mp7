"""tipo: script · atualizado: 2026-12-11
Grava o Dia 5 (encontro no Zoom 17h) na planilha sem-07: GRUPO 308-315, API 105-107, E-MAIL 105-107 (registro n5-envio.json)."""
import sys, os, json, subprocess
sys.dont_write_bytecode = True; H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H); import pecas as P
R = '/Users/admcsm/orca/cerebro-geral-mp7'; S = '1iUl1EgFvVJnixnumHY-LAuVMpIw14AAPuywtOnFkVYE'
E = json.load(open(os.path.expanduser('~/.local/share/sem-07/n5-envio.json'))); V = json.load(open(os.path.expanduser('~/.local/share/sem-07/n5-midia.json')))
def gravar(rng, v):
    o = subprocess.run(['python3', '-I', R + '/automacao/planilha-local/planilha.py', 'gravar', S, rng, json.dumps(v, ensure_ascii=False)], capture_output=True, text=True, cwd=R)
    if '"ok": true' not in o.stdout: print('ERRO', rng, o.stdout[:200], o.stderr[-200:])
arte = lambda i: f'=HYPERLINK("{V["sem_07_n5_" + i.lower() + ("b" if i == "Z01" else "") + ".mp4"]}";"abrir arte")'
PUB = 'Grupos atuais do Seminário (#2 #3 #4 #9) · pelo 0541'; ANT = ' + 47 grupos antigos da Elaine (0541, link -ga para o grupo do Seminário)'
EST = 'Dia 5 · encontro no Zoom 17h para tirar dúvidas com a Dra. Elaine (pedido do Marcos 11/12 10h4x); link do Zoom ainda não chegou: os links do Switchy apontam para o grupo do Seminário e trocam para o Zoom quando ele mandar; GIF por horário; prévia geral no Contingência 11:10'
NOME = {'Z01': 'Hoje 17h · encontro no Zoom (instale o Zoom)', 'Z02': 'Enquete · qual dúvida você vai levar', 'Z03': 'Falta 1 hora · instale o Zoom', 'Z04': 'Daqui a 30 minutos · link',
        'Z05': 'A sala do Zoom está aberta · link', 'Z06': 'Ainda dá tempo · link'}
gravar("'GRUPO'!A308", [['DIA 5 · ENCONTRO NO ZOOM · 11/12 · 17h']])
for n, i in enumerate(['Z01', 'Z02', 'Z03', 'Z04', 'Z05', 'Z06']):
    r = 309 + n; h = (P.ENQ.get(i) or P.GRUPO[i])[0]; g = E['grupo'][i]
    txt = P.ENQ[i][1] + '\n\n📊 ' + P.ENQ[i][2] + '\n' + '\n'.join('○ ' + o for o in P.ENQ[i][3]) if i in P.ENQ else P.texto(i)
    lk = P.L(P.GRUPO[i][2]) if i in P.GRUPO and P.GRUPO[i][2] else 'sem link (sai no grupo)'
    gravar(f"'GRUPO'!A{r}:H{r}", [['DIA 5', '11/12/2026', h, NOME[i], lk, PUB + (ANT if i in P.ANT_SLUG else ''), 'texto na coluna T', 'AGENDADO']])
    gravar(f"'GRUPO'!R{r}", [[('GIF + enquete' if i in P.ENQ else 'GIF (MP4) + texto') + ' · 0541 · teste no Contingência 5 min antes · ação ' + g['envio']]])
    gravar(f"'GRUPO'!T{r}:W{r}", [[txt, i.lower() + '-n5', arte(i), EST + (' · Z01 refeito 11:20 sem o termo vetado' if i == 'Z01' else '')]])
CODA = {'A051': 'api-81', 'A052': 'api-82', 'A053': 'api-83'}; NA = {'A051': 'Hoje 17h · encontro no Zoom', 'A052': 'Daqui a pouco (17h)', 'A053': 'Começou agora'}
for n, (i, (h, tpl, slug, z)) in enumerate(P.API.items()):
    r = 105 + n
    gravar(f"'API'!A{r}:H{r}", [['DIA 5', '11/12/2026', h, NA[i], P.L(slug) + ' → grupo do Seminário (troca para o Zoom quando o link chegar)', 'Inscritos sem quem já recebeu · 2.144 (lista refeita no minuto)', 'template ' + tpl + '_u1i (com imagem) ou _u1t (só texto), o que estiver em Utilidade', 'AGENDADO']])
    gravar(f"'API'!R{r}:S{r}", [[tpl + ' · Utilidade · 1864', 'estimado R$ 171,60 (2.145 × R$ 0,08)']])
    gravar(f"'API'!T{r}:W{r}", [['relógio noite5/roda_api.py: lista, teste 1203 + Arthur 5 min antes, envio; Marketing não sai', f'sem-07-2026-12-{CODA[i]}', '', EST]])
COD = {'E055': 'email-66', 'E056': 'email-67', 'E057': 'email-68'}
for n, (c, (h, ass, pre, ps, slug, bt)) in enumerate(P.EMAIL.items()):
    r = 105 + n; e = E['email'][c]
    gravar(f"'E-MAIL'!A{r}:H{r}", [['DIA 5', '11/12/2026', h, f"{c} · {ass} (camp. {e['camp']})", P.L(slug), 'Inscritos · lista 732 do AC', 'texto no AC (campanha ' + str(e['camp']) + ')', 'AGENDADO']])
    gravar(f"'E-MAIL'!R{r}", [[ass]]); gravar(f"'E-MAIL'!U{r}:Y{r}", [[COD[c], '', EST + f" · campanha AC {e['camp']} status 1 · teste para Marcos e Arthur", '', c]])
print('ok')
