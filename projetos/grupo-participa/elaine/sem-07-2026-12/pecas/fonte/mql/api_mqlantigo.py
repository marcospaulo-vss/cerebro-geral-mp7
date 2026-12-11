"""API do MQL antigo A03–A06 (plano 02/12; templates criados 04/12). Base: lista 744 do AC (16.097), telefone do contato.
Tira inscritos (planilha de Leads), quem pediu para sair, equipe, quem recebeu a calculadora hoje (api.json do mql-reforma) e quem já recebeu o código.
Botão → página de inscrição (link curto sem-apN, Switchy). Rodar da raiz do repo. Dado de lead só em ~/.local/share/sem-07 (fora do git).
Uso: --base | --links | <a03|a04|a05|a06> --contar|--teste|--envio"""
import json, os, re, subprocess, sys, time, urllib.request, urllib.parse
sys.dont_write_bytecode = True
IB, IK = os.environ['INFOBIP_BASE_URL'], os.environ['INFOBIP_API_KEY']; ler = lambda f: open(os.path.expanduser(f)).read().strip()
FROM, TESTE, NK, SK = ler('~/.config/infobip/remetente_1864'), re.sub(r'\D', '', ler('~/.config/infobip/teste_1203')), ler('~/.config/n8n/api_key'), ler('~/.config/switchy/api_key')
H = {'Authorization': 'App ' + IK, 'Content-Type': 'application/json', 'Accept': 'application/json'}; TAG = 'sem-07-2026-12'
W = os.path.expanduser('~/.local/share/sem-07'); G = 'https://gist.githubusercontent.com/marcospaulo-vss/3312c56862fb4a2408f438a48d522eb0/raw/'
DOM = 'o.guardioesdolegado.com.br'; PAG = 'https://guardioesdolegado.com.br/ak1/?utm_source=infobip&utm_medium=api&utm_campaign=seminario-elaine-2026-12&utm_term=mql-antigo&utm_content='
# peça: (versões em ordem de preferência, arte, slug)
P = {'a03': (['u2', 'u1'], 'sem_07_f2_api.jpg', 'sem-ap3'), 'a04': (['u1'], 'sem_07_f1_api.jpg', 'sem-ap4'),
     'a05': (['u1'], 'sem_07_mqlantigo_hoje_api.jpg', 'sem-ap5'), 'a06': (['u1'], 'sem_07_mqlantigo_1hora_api.jpg', 'sem-ap6')}
def get(u, h): return json.load(urllib.request.urlopen(urllib.request.Request(u, headers=h), timeout=120))
def post(u, b, h): return json.load(urllib.request.urlopen(urllib.request.Request(u, data=json.dumps(b).encode(), method='POST', headers=h), timeout=180))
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
def tpl(k):
    T = {t['name']: t for t in get(f'{IB}/whatsapp/2/senders/{FROM}/templates', H)['templates']}
    for v in P[k][0]:
        t = T.get(f'sem_07_2026_12_mqlantigo_{k}_{v}')
        if t and t['status'] == 'APPROVED' and t['category'] == 'UTILITY': return t['name']
def nome(n):
    w = (n or '').split()
    return w[0][0].upper() + w[0][1:].lower() if w and len(w[0]) > 1 and not re.search(r'[\d@]', w[0]) else 'tudo bem'
def alvo(k):
    base = json.load(open(f'{W}/mqlantigo_base.json'))
    r = json.loads(subprocess.run(['python3', '-I', 'automacao/planilha-local/planilha.py', 'ler', '1KV_yHcwpNgvRlCgPFVcIy6TDxj0YBCSOX0_Isq-nDAQ', 'Leads!B2:D9000'], capture_output=True, text=True).stdout)['r']
    insc = {norm(l[2]) for l in r if len(l) > 2}; inse = {l[1].strip().lower() for l in r if len(l) > 1}
    sai = {norm(x['telefone']) for x in tabela('932K3I6K72cv8HFO')}; ja = {norm(x['telefone']) for x in tabela('xjbrpGTAUXlRHHh5') if x['codigo'] == f'{TAG}-api-mqlantigo-{k}'}
    eq = {norm(x) for x in json.loads([x for x in tabela('5pmeWE93C18XDlhE') if x['chave'] == 'equipe'][0]['valor'])}
    calc = {norm(d['to']) for d in json.load(open(os.path.expanduser('~/.local/share/sem07-mql/api.json')))}
    o, vis, fora = [], set(), {'inscritos': 0, 'sair': 0, 'calculadora': 0, 'ja': 0, 'sem_tel': 0}
    for d in base:
        t = norm(d['phone'])
        if not t: fora['sem_tel'] += 1; continue
        if t in vis or t in eq or t == TESTE: continue
        vis.add(t)
        if t in insc or d['email'] in inse: fora['inscritos'] += 1; continue
        if t in sai: fora['sair'] += 1; continue
        if t in calc: fora['calculadora'] += 1; continue
        if t in ja: fora['ja'] += 1; continue
        o.append({'to': t, 'n': nome(d['first'])})
    return o, len(base), fora
def msg(k, t, n, cb, name):
    return {'from': FROM, 'to': t, 'callbackData': cb, 'notifyUrl': 'https://n8n.grupoparticipa.app.br/webhook/sem-07-entregas-7d04e6b9f218', 'notifyContentType': 'application/json',
            'content': {'templateName': name, 'language': 'pt_BR', 'templateData': {'body': {'placeholders': [n]}, 'header': {'type': 'IMAGE', 'mediaUrl': G + P[k][1]}, 'buttons': [{'type': 'URL', 'parameter': P[k][2]}]}}}
def enviar(m, b):
    g = {}
    for i in range(0, len(m), 500):
        d = post(IB + '/whatsapp/1/message/template', {'bulkId': b, 'messages': m[i:i+500]}, H)
        for x in d['messages']: s = x['status']['groupName']; g[s] = g.get(s, 0) + 1
        time.sleep(1)
    print(time.strftime('%H:%M:%S'), b, g, flush=True)
modo = sys.argv[1]
if modo == '--base':
    C = os.path.expanduser('~/.config/activecampaign/'); U = ler(C + 'base_url').rstrip('/'); K = ler(C + 'api_key'); L = json.load(open(f'{W}/mql_ac.json'))['lista']; o, off = [], 0
    while True:
        cs = get(f'{U}/api/3/contacts?listid={L}&status=1&limit=100&offset={off}', {'Api-Token': K})['contacts']
        if not cs: break
        o += [{'email': c['email'].lower(), 'phone': c.get('phone') or '', 'first': c.get('firstName') or ''} for c in cs]; off += 100
    json.dump(o, open(f'{W}/mqlantigo_base.json', 'w')); print('base', len(o), 'com telefone', sum(1 for x in o if norm(x['phone'])))
elif modo == '--links':
    for k, (v, a, s) in P.items():
        try: post('https://api.switchy.io/v1/links/create', {'link': {'domain': DOM, 'id': s, 'url': PAG + 'api-mqlantigo-' + k, 'title': f'sem-07 · MQL antigo · API {k} · página', 'tags': [TAG, 'mql-antigo']}}, {'Api-Authorization': SK, 'Content-Type': 'application/json', 'User-Agent': 'mensageria'}); print('criado', s)
        except Exception as e: print(s, e)
        time.sleep(.5)
else:
    k, modo = modo, sys.argv[2]; assert k in P; cod = f'{TAG}-api-mqlantigo-{k}'
    if modo == '--contar': a, n, f = alvo(k); print(f'{k}: base {n} · vão receber {len(a)} (+1203) · fora {f} · template {tpl(k) or "nenhum aprovado em Utilidade"} · custo até R$ {(len(a) + 1) * .08:.2f}'); sys.exit()
    name = tpl(k); assert name, f'{k}: sem template aprovado em Utilidade'
    assert urllib.request.urlopen(G + P[k][1], timeout=60).status == 200, 'arte fora do ar'
    if modo == '--teste': enviar([msg(k, TESTE, 'Marcos', 'teste-' + cod, name)], f'teste-{cod}-{int(time.time())}')
    elif modo == '--envio':
        assert not os.path.exists(f'{W}/PAUSADO'), 'PAUSADO'
        a = alvo(k)[0]; assert 1000 <= len(a) <= 16000, f'lista fora do esperado: {len(a)}'
        with open(f'{W}/{cod}.enviado', 'x') as f: f.write(time.strftime('%F %T') + ' ' + name)
        enviar([msg(k, d['to'], d['n'], cod, name) for d in a] + [msg(k, TESTE, 'Marcos', cod, name)], cod)
