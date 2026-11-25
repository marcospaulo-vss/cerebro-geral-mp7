"""Recuperação do grupo #1: API (1864) para quem entrou no #1, com o link do grupo novo e o da live de hoje.
Tira equipe, quem saiu, quem já está no #2/#3, quem já recebeu. Uso (raiz do repo): python3 -I envia.py --contar | --teste | --envio"""
import json, os, re, subprocess, sys, time, urllib.request
sys.dont_write_bytecode = True; modo = sys.argv[1]; D = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, D)
IB, IK = os.environ['INFOBIP_BASE_URL'], os.environ['INFOBIP_API_KEY']; ler = lambda f: open(os.path.expanduser(f)).read().strip(); FROM, TESTE = ler('~/.config/infobip/remetente_1864'), re.sub(r'\D', '', ler('~/.config/infobip/teste_1203'))
H = {'Authorization': 'App ' + IK, 'Content-Type': 'application/json', 'Accept': 'application/json'}; NK = ler('~/.config/n8n/api_key'); BULK = 'sem-07-2026-12-api-50'
IMG = 'https://gist.githubusercontent.com/marcospaulo-vss/3312c56862fb4a2408f438a48d522eb0/raw/sem_07_grupo_novo.jpg'
def get(u, h): return json.load(urllib.request.urlopen(urllib.request.Request(u, headers=h), timeout=90))
def norm(t):
    t = re.sub(r'\D', '', str(t or '')).lstrip('0')
    if len(t) in (10, 11): t = '55' + t
    if len(t) == 12 and t.startswith('55') and t[4] in '6789': t = t[:4] + '9' + t[4:]
    return t if len(t) == 13 and t.startswith('55') and t[4] == '9' else ''
def tabela(i):
    o, c = [], ''
    while True:
        d = get(f'https://n8n.grupoparticipa.app.br/api/v1/data-tables/{i}/rows?limit=250' + (f'&cursor={c}' if c else ''), {'X-N8N-API-KEY': NK}); o += d['data']; c = d.get('nextCursor')
        if not c: return o
tp = [t for t in get(f'{IB}/whatsapp/2/senders/{FROM}/templates', H)['templates'] if t['name'].startswith('sem_07_2026_12_grupo_novo_u')]; print([(t['name'][-2:], t['status'], t['category']) for t in tp])
ok = sorted(t['name'] for t in tp if t['status'] == 'APPROVED' and t['category'] == 'UTILITY'); TPL = ok[0] if ok else ''
def msg(t, b): return {'from': FROM, 'to': t, 'callbackData': b, 'notifyUrl': 'https://n8n.grupoparticipa.app.br/webhook/sem-07-entregas-7d04e6b9f218', 'notifyContentType': 'application/json', 'content': {'templateName': TPL, 'language': 'pt_BR', 'templateData': {'body': {'placeholders': []}, 'header': {'type': 'IMAGE', 'mediaUrl': IMG}, 'buttons': [{'type': 'URL', 'parameter': 'grupo-novo-ap'}, {'type': 'URL', 'parameter': 'live-de-hoje-ap'}, {'type': 'QUICK_REPLY', 'parameter': 'SEM07_SAIR'}]}}}
def enviar(m, b):
    d = json.load(urllib.request.urlopen(urllib.request.Request(IB + '/whatsapp/1/message/template', data=json.dumps({'bulkId': b, 'messages': m}).encode(), method='POST', headers=H), timeout=120)); g = {}
    for x in d['messages']: k = x['status']['groupName'] + ' ' + x['status']['name']; g[k] = g.get(k, 0) + 1
    print(time.strftime('%H:%M:%S'), b, TPL, g); return d['messages'][0]['messageId']
if modo == '--teste': assert TPL, 'sem template aprovado em Utilidade'; print(enviar([msg(TESTE, 'teste-' + BULK)], f'teste-{BULK}-{int(time.time())}')); sys.exit()
eq = {norm(x) for x in json.loads([x for x in tabela('5pmeWE93C18XDlhE') if x['chave'] == 'equipe'][0]['valor'])}; st = {}
for x in sorted(tabela('96lANiELSLkkpP7O'), key=lambda x: x['quando']):
    t = norm(x['telefone']); g = (re.findall(r'#\d+', str(x['grupo'])) or ['?'])[-1]; s = st.setdefault(t, {'e': set(), 's': set()}); (s['e'] if x['evento'] == 'ENTROU' else s['s']).add(g)
sai = {norm(x['telefone']) for x in tabela('932K3I6K72cv8HFO')}; ja = {norm(x['telefone']) for x in tabela('xjbrpGTAUXlRHHh5') if x['codigo'] == BULK}
r = json.loads(subprocess.run(['python3', '-I', 'automacao/planilha-local/planilha.py', 'ler', '1KV_yHcwpNgvRlCgPFVcIy6TDxj0YBCSOX0_Isq-nDAQ', 'Leads!A2:L3000'], capture_output=True, text=True).stdout)['r']; insc = {norm(l[3]) for l in r if len(l) > 3}
e1 = {t for t, s in st.items() if t and '#1' in s['e'] and t not in eq}; alvo = sorted(t for t in e1 if '#1' not in st[t]['s'] and not (st[t]['e'] - st[t]['s']) & {'#2', '#3'} and t not in sai | ja | {TESTE})
print(f'entraram no #1 {len(e1)} · vão receber {len(alvo)} (inscritos {len([t for t in alvo if t in insc])}, sem inscrição com este número {len([t for t in alvo if t not in insc])}) · saíram da lista {len(e1 & sai)} · já receberam {len(ja)} · custo até R$ {(len(alvo)+1)*.08:.2f}')
if modo == '--envio':
    assert TPL; h = time.strftime('%H%M'); assert not ('1822' <= h <= '1837' or '1922' <= h <= '1937'), 'janela da live'; trava = os.path.expanduser(f'~/.local/share/sem-07/{BULK}.enviado')
    with open(trava, 'x') as f: f.write(time.strftime('%F %T'))
    enviar([msg(t, BULK) for t in alvo + [TESTE]], BULK)
