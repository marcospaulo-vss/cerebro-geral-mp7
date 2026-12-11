"""tipo: script · atualizado: 2026-12-10
Grava o Dia 4 (nova oportunidade) na planilha sem-07: GRUPO 90-109, API 71-74, E-MAIL 51-53, conforme o que foi enviado/agendado em 10/12 (registro n4-envio.json)."""
import sys, os, json, subprocess
sys.dont_write_bytecode = True; H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H); import pecas as P
R = '/Users/admcsm/orca/cerebro-geral-mp7'; S = '1iUl1EgFvVJnixnumHY-LAuVMpIw14AAPuywtOnFkVYE'
E = json.load(open(os.path.expanduser('~/.local/share/sem-07/n4-envio.json'))); V = json.load(open(os.path.expanduser('~/.local/share/sem-07/n4-videos.json')))
def gravar(rng, v):
    o = subprocess.run(['python3', '-I', R + '/automacao/planilha-local/planilha.py', 'gravar', S, rng, json.dumps(v, ensure_ascii=False)], capture_output=True, text=True, cwd=R)
    if '"ok": true' not in o.stdout: print('ERRO', rng, o.stdout[:200], o.stderr[-200:])
ar = lambda i: f'=HYPERLINK("{V[i]}";"abrir arte")'
PUB = 'Grupos atuais do Seminário (#2 #3 #4 #9) · pelo 0541'; ANT = ' + 47 grupos antigos da Elaine (0541, link nova-oportunidade-ga)'
EST = 'Dia 4 · nova oportunidade (ordem 10/12): quem não assistiu assiste hoje, quem assistiu traz a dúvida; sem link da transmissão ainda (sai no próximo aviso); GIF diferente por horário'
NOME = {'G068': 'É hoje · nova oportunidade', 'G069': 'Enquete · você assistiu ontem?', 'G070': 'Ficou com dúvida? Hoje é o dia', 'G071': 'Enquete · qual é a sua dúvida',
        'G072': 'Alguém da família não assistiu? (encaminhar)', 'G073': 'Daqui a pouco', 'G074': 'A sala está aberta', 'G076': 'Começou', 'G077': 'Ainda dá tempo',
        'G078': '"Meu patrimônio é pequeno. Serve?"', 'G079': 'Depois do encontro · obrigada'}
LIN = {'G068': 91, 'G069': 92, 'G070': 93, 'G071': 94, 'G072': 95, 'G073': 96, 'G074': 98, 'G076': 99, 'G077': 100, 'G078': 101, 'G079': 102}
for i, r in LIN.items():
    h = (P.ENQ.get(i) or P.GRUPO[i])[0]; g = E['grupo'][i]
    txt = P.ENQ[i][1] + '\n\n📊 ' + P.ENQ[i][3] + '\n' + '\n'.join('○ ' + o for o in P.ENQ[i][4]) if i in P.ENQ else P.GRUPO[i][1]()
    st, hr = ('ENVIADO', '10:47') if i == 'G068' else ('AGENDADO', h)
    gravar(f"'GRUPO'!A{r}:H{r}", [['CPL 4', '10/12/2026', hr, NOME[i], 'sem link (sai no próximo aviso)', PUB + (ANT if i in P.ANTIGOS else ''), 'texto na coluna T', st]])
    gravar(f"'GRUPO'!R{r}", [[('GIF + enquete' if i in P.ENQ else 'GIF (MP4) + texto') + ' · 0541 · teste no Contingência 5 min antes · ação ' + g['envio']]])
    gravar(f"'GRUPO'!T{r}:W{r}", [[txt, i.lower() + '-n4', ar(i), EST]])
gravar("'GRUPO'!A90:H90", [['CPL 4', '10/12/2026', '10:55', 'AÇÃO · Trocar descrição', '', PUB, 'texto na coluna T', 'ENVIADO']])
gravar("'GRUPO'!T90", [['Nova oportunidade do Seminário de Estruturação Patrimonial da Família, com a Dra. Elaine Montenegro. Hoje, às 19h30, no YouTube: quem não assistiu à última noite assiste hoje, e quem assistiu traz as suas dúvidas. O link de acesso sai aqui no grupo.']])
gravar("'GRUPO'!A97:H97", [['CPL 4', '10/12/2026', '10:55', 'AÇÃO · Trocar nome', '', PUB, 'texto na coluna T', 'ENVIADO']])
gravar("'GRUPO'!T97", [['Nova Oportunidade · Seminário de Estruturação Patrimonial - Dra Elaine Montenegro']])
gravar("'GRUPO'!W97", [['Ordem do Marcos 10/12: "Seminário · Dia 4" não ficou bom; nome volta ao padrão com "Nova Oportunidade". Troca das 19h18 ("estamos ao vivo") CANCELADA para não mudar o esquema.']])
for r in (103, 104, 105, 108):
    gravar(f"'GRUPO'!H{r}", [['CANCELADO']]); gravar(f"'GRUPO'!W{r}", [['Substituída pela régua do Dia 4 (nova oportunidade), linhas 90-102']])
# API
API = {'A046': (71, 'É hoje · nova oportunidade', 'nova-oportunidade-ap', 'sem_07_2026_12_noite_hoje_u2 ({{2}} = "nova") · APROVADO Utilidade · 1864', 'AGENDADO'),
       'A047': (72, 'Daqui a pouco (falta 1 hora)', 'daqui-a-pouco-n4-ap', 'sem_07_2026_12_noite_1hora_u2 ({{2}} = "nova") · APROVADO Utilidade · 1864', 'AGENDADO'),
       'A048': (73, 'Começou', 'comecou-n4-ap', 'sem_07_2026_12_nova_comecou_u1 · EM ANÁLISE (Meta já marcou Marketing: se ficar Marketing, não sai)', 'PENDENTE'),
       'A049': (74, 'Ainda dá tempo', 'ainda-da-tempo-n4-ap', 'sem_07_2026_12_nova_ainda_u1 · EM ANÁLISE (Meta já marcou Marketing: se ficar Marketing, não sai)', 'PENDENTE')}
HR = {'A046': '11:57', 'A047': '18:27', 'A048': '19:27', 'A049': '19:57'}; COD = {'A046': 'api-76', 'A047': 'api-77', 'A048': 'api-78', 'A049': 'api-79'}
for i, (r, nome, s, tpl, st) in API.items():
    gravar(f"'API'!A{r}:H{r}", [['CPL 4', '10/12/2026', HR[i], nome, f'https://o.guardioesdolegado.com.br/{s} → grupo do Seminário (troca para a live quando sair)', 'Inscritos sem quem já recebeu · 2.142 às 10h53 (lista refeita no minuto)', P.API[i][2], st]])
    gravar(f"'API'!R{r}:S{r}", [[tpl, 'estimado R$ 171,44 (2.143 × R$ 0,08)' if st == 'AGENDADO' else '']])
    gravar(f"'API'!T{r}:W{r}", [['Imagem + 1 botão (Abrir no YouTube) · relógio noite4/roda.py, teste 1203 + Arthur 5 min antes', f'sem-07-2026-12-{COD[i]}', '', EST]])
# E-mail
EM = {'E043': (51, 'email-63', 'É hoje · nova oportunidade'), 'E044': (52, 'email-64', 'Daqui a pouco'), 'E045': (53, 'email-65', 'Começou')}
for c, (r, cod, nome) in EM.items():
    e = E['email'][c]; h, ass = P.EMAIL[c][:2]
    gravar(f"'E-MAIL'!A{r}:H{r}", [['CPL 4', '10/12/2026', h, nome, 'https://o.guardioesdolegado.com.br/' + {'E043': 'nova-oportunidade-e', 'E044': 'daqui-a-pouco-n4-e', 'E045': 'comecou-n4-e'}[c] + ' → grupo do Seminário', 'Inscritos · lista 732 do AC', 'texto no AC (campanha ' + str(e['camp']) + ')', 'AGENDADO']])
    gravar(f"'E-MAIL'!R{r}", [[ass]]); gravar(f"'E-MAIL'!U{r}:Y{r}", [[cod, '', EST + f" · campanha AC {e['camp']} status 1", '', c]])
print('ok')
