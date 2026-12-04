"""API dos MQLs da calculadora (lógica do Arthur 04/12), um envio por segmento, pelo 1864. Rodar da raiz do repo.
Escolhe a versão aprovada em UTILIDADE: _u4 (com arte) antes da _u3 (só texto). Marketing nunca sai.
Tira: inscritos do Seminário (planilha de Leads), quem pediu para sair, equipe, quem já recebeu este código e o 1203 (que recebe junto, no fim).
Uso: python3 -I .../envia_api.py <imposto|elaine|marcio|pb> --contar | --teste | --envio"""
import json, os, re, subprocess, sys, time, urllib.request
sys.dont_write_bytecode = True
IB, IK = os.environ['INFOBIP_BASE_URL'], os.environ['INFOBIP_API_KEY']; ler = lambda f: open(os.path.expanduser(f)).read().strip()
FROM, TESTE, NK = ler('~/.config/infobip/remetente_1864'), re.sub(r'\D', '', ler('~/.config/infobip/teste_1203')), ler('~/.config/n8n/api_key')
H = {'Authorization': 'App ' + IK, 'Content-Type': 'application/json', 'Accept': 'application/json'}; TAG = 'sem-07-2026-12'
ARTE = 'https://gist.githubusercontent.com/marcospaulo-vss/3312c56862fb4a2408f438a48d522eb0/raw/sem_07_mqlcalc_api.jpg'
W = os.path.expanduser('~/.local/share/sem07-mql')
def get(u, h): return json.load(urllib.request.urlopen(urllib.request.Request(u, headers=h), timeout=90))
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
def versao(k):
    T = {t['name']: t for t in get(f'{IB}/whatsapp/2/senders/{FROM}/templates', H)['templates']}
    for v in ('u4', 'u3'):
        t = T.get(f'sem_07_2026_12_mql_reforma_{k}_{v}')
        if t and t['status'] == 'APPROVED' and t['category'] == 'UTILITY': return t['name'], v == 'u4'
    return None, None
def alvo(k, cod):
    r = json.loads(subprocess.run(['python3', '-I', 'automacao/planilha-local/planilha.py', 'ler', '1KV_yHcwpNgvRlCgPFVcIy6TDxj0YBCSOX0_Isq-nDAQ', 'Leads!A2:L5000'], capture_output=True, text=True).stdout)['r']
    insc = {norm(l[3]) for l in r if len(l) > 3}; sai = {norm(x['telefone']) for x in tabela('932K3I6K72cv8HFO')}
    ja = {norm(x['telefone']) for x in tabela('xjbrpGTAUXlRHHh5') if x['codigo'] == f'{TAG}-{cod}'}
    eq = {norm(x) for x in json.loads([x for x in tabela('5pmeWE93C18XDlhE') if x['chave'] == 'equipe'][0]['valor'])}
    seg = [d for d in json.load(open(f'{W}/api.json')) if d['tpl'] == k]; o, vis = [], set(); fora = {'inscritos': 0, 'sair': 0, 'ja': 0}
    for d in seg:
        t = norm(d['to'])
        if not t or t in vis or t in eq or t == TESTE: continue
        vis.add(t)
        if t in insc: fora['inscritos'] += 1; continue
        if t in sai: fora['sair'] += 1; continue
        if t in ja: fora['ja'] += 1; continue
        o.append({**d, 'to': t})
    return o, len(seg), fora
def msg(d, tpl, img, cb):
    v2 = d['v2'][0].lower() + d['v2'][1:]
    return {'from': FROM, 'to': d['to'], 'callbackData': cb, 'notifyUrl': 'https://n8n.grupoparticipa.app.br/webhook/sem-07-entregas-7d04e6b9f218', 'notifyContentType': 'application/json',
            'content': {'templateName': tpl, 'language': 'pt_BR', 'templateData': {'body': {'placeholders': [d['v1'], v2]}, **({'header': {'type': 'IMAGE', 'mediaUrl': ARTE}} if img else {})}}}
def enviar(m, b):
    g = {}
    for i in range(0, len(m), 500):
        d = post(IB + '/whatsapp/1/message/template', {'bulkId': b, 'messages': m[i:i+500]}, H)
        for x in d['messages']: s = x['status']['groupName']; g[s] = g.get(s, 0) + 1
    print(time.strftime('%H:%M:%S'), b, g); return g
k, modo = sys.argv[1], sys.argv[2]; assert k in ('imposto', 'elaine', 'marcio', 'pb'); cod = f'api-mql-{k}'
if modo == '--contar':
    a, n, f = alvo(k, cod); tpl, img = versao(k)
    print(f'{cod}: segmento {n} · vão receber {len(a)} (+1203) · fora {f} · versão {tpl or "nenhuma aprovada em Utilidade"} · custo até R$ {(len(a) + 1) * .08:.2f}'); sys.exit()
tpl, img = versao(k); assert tpl, f'{k}: nenhuma versão aprovada em Utilidade'
if modo == '--teste':
    ex = {'to': TESTE, 'v1': 'Marcos', 'v2': json.load(open(f'{W}/api.json'))[0]['v2'] if False else [d for d in json.load(open(f'{W}/api.json')) if d['tpl'] == k][0]['v2']}
    enviar([msg(ex, tpl, img, f'teste-{TAG}-{cod}')], f'teste-{TAG}-{cod}-{int(time.time())}')
elif modo == '--envio':
    assert k != 'pb' or os.path.exists(f'{W}/PB_LIBERADO'), 'PB segurado: falta o consentimento (checklist do Arthur)'
    assert not os.path.exists(os.path.expanduser('~/.local/share/sem-07/PAUSADO')), 'PAUSADO'
    a = alvo(k, cod)[0]; assert 1 <= len(a) <= 1300, f'lista fora do esperado: {len(a)}'
    trava = os.path.expanduser(f'~/.local/share/sem-07/{TAG}-{cod}.enviado')
    with open(trava, 'x') as f: f.write(time.strftime('%F %T') + ' ' + tpl)  # já existe = já saiu: não repete
    ex = dict(a[0]); ex['to'] = TESTE
    enviar([msg(d, tpl, img, f'{TAG}-{cod}') for d in a] + [msg(ex, tpl, img, f'{TAG}-{cod}')], f'{TAG}-{cod}')
