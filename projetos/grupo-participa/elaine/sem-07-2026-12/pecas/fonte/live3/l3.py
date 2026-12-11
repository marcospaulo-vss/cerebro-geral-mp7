"""Live 3 de aquecimento (02/12, 19h30), ordem do Marcos Paulo em 02/12 ~11h50 (como a live 2):, ordem do Marcos Paulo em 30/11 ~10h45: API e e-mail para todos os inscritos.
O botão ("Ativar lembrete" / "Receber o acesso") leva ao GRUPO do Seminário (link curto do Switchy → SendFlow), onde chega o acesso da live.
Copy dos docs A019, A020 e A057 (Drive), com a ação trocada pelo botão do grupo. Rodar da raiz do repo.
Uso: python3 -I l2.py --links | --submeter | --ver | <api-NN> --contar|--teste|--envio"""
import json, os, re, subprocess, sys, time, urllib.request, urllib.error
sys.dont_write_bytecode = True
IB, IK = os.environ['INFOBIP_BASE_URL'], os.environ['INFOBIP_API_KEY']; ler = lambda f: open(os.path.expanduser(f)).read().strip()
FROM, TESTE, NK, SK = ler('~/.config/infobip/remetente_1864'), re.sub(r'\D', '', ler('~/.config/infobip/teste_1203')), ler('~/.config/n8n/api_key'), ler('~/.config/switchy/api_key')
H = {'Authorization': 'App ' + IK, 'Content-Type': 'application/json', 'Accept': 'application/json'}; TAG = 'sem-07-2026-12'
B = 'https://o.guardioesdolegado.com.br/'; DOM = 'o.guardioesdolegado.com.br'
G = 'https://gist.githubusercontent.com/marcospaulo-vss/3312c56862fb4a2408f438a48d522eb0/raw/'
GRUPO = 'https://sndflw.com/i/seminario-2026-12?utm_campaign=sem-07-2026-12&'
OI = 'Olá! Aqui é a Dra. Elaine Montenegro.\n\n'; S = 'do Seminário em que você se inscreveu'
RODAPE = 'Para parar de receber mensagens, aperte Sair.'
# código: (id, template, botão, slug, arte, texto)
PECA = {
 'api-23': ('A059', 'sem_07_2026_12_live3_hoje_u1', 'Ativar lembrete', 'isso-eu-ja-resolvi-ap', 'sem_07_l3_hoje_v2.jpg',
   OI + f'Aviso: a terceira live de aquecimento {S} é hoje, 02/12, às 19h30 (horário de Brasília), no YouTube. Tema: já fiz testamento, doação ou seguro de vida, estou livre do inventário?\n\nPara receber as informações e ser lembrado na hora, toque em Ativar lembrete. No grupo do Seminário eu envio o link para você ativar o lembrete da live.'),
 'api-24': ('A060', 'sem_07_2026_12_live3_1hora_u1', 'Receber o acesso', 'falta-uma-peca-ap', 'sem_07_l3_1hora_v2.jpg',
   OI + f'Lembrete: a live {S} começa em 1 hora, às 19h30 (horário de Brasília), no YouTube.\n\nSe você fez testamento, doação, seguro ou previdência, venha conferir o que cada um deixa para trás. Toque em Receber o acesso: o link da live chega no grupo do Seminário.'),
 'api-25': ('A061', 'sem_07_2026_12_live3_comecou_u1', 'Receber o acesso', 'uma-peca-so-ap', 'sem_07_l3_comecou_v2.jpg',
   OI + f'Aviso: a live {S} começou agora, no YouTube.\n\nA frase mais perigosa é "isso eu já resolvi". Toque em Receber o acesso: o link da live está no grupo do Seminário.'),
}
# 02/12 19h35: reenvio do ao vivo (saiu com o código api-26 no bulkId e na base de entregas) para todos com o botão direto na live do YouTube (ordem do Marcos); mesmo template aprovado, link próprio
PECA['api-25b'] = PECA['api-25'][:3] + ('ao-vivo-agora-ap',) + PECA['api-25'][4:]
EMAIL_SLUG = {'E006': 'isso-eu-ja-resolvi-e', 'E035': 'falta-uma-peca-e', 'E036': 'uma-peca-so-e'}
def get(u, h): return json.load(urllib.request.urlopen(urllib.request.Request(u, headers=h), timeout=90))
def post(u, b, h, m='POST'): return json.load(urllib.request.urlopen(urllib.request.Request(u, data=json.dumps(b).encode(), method=m, headers=h), timeout=90))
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
SH = {'Api-Authorization': SK, 'Content-Type': 'application/json', 'User-Agent': 'mensageria'}
def links_ver(ids): return {l['id']: l for l in post('https://graphql.switchy.io/v1/graphql', {'query': 'query($i:[String!]){links(where:{domain:{_eq:"%s"},id:{_in:$i}}){id uniq url clicks}}' % DOM, 'variables': {'i': ids}}, SH)['data']['links']}
def tpls(): return {t['name']: t for t in get(f'{IB}/whatsapp/2/senders/{FROM}/templates', H)['templates'] if t['name'].startswith('sem_07_2026_12_live3_')}
def msg(c, t, b):
    p = PECA[c]; return {'from': FROM, 'to': t, 'callbackData': b, 'notifyUrl': 'https://n8n.grupoparticipa.app.br/webhook/sem-07-entregas-7d04e6b9f218', 'notifyContentType': 'application/json',
        'content': {'templateName': p[1], 'language': 'pt_BR', 'templateData': {'body': {'placeholders': []}, 'header': {'type': 'IMAGE', 'mediaUrl': G + p[4]}, 'buttons': [{'type': 'URL', 'parameter': p[3]}, {'type': 'QUICK_REPLY', 'parameter': 'SEM07_SAIR'}]}}}
def enviar(m, b):
    d = post(IB + '/whatsapp/1/message/template', {'bulkId': b, 'messages': m}, H); g = {}
    for x in d['messages']: k = x['status']['groupName']; g[k] = g.get(k, 0) + 1
    print(time.strftime('%H:%M:%S'), b, g); return d['messages'][0]['messageId']
def alvo(c):
    r = json.loads(subprocess.run(['python3', '-I', 'automacao/planilha-local/planilha.py', 'ler', '1KV_yHcwpNgvRlCgPFVcIy6TDxj0YBCSOX0_Isq-nDAQ', 'Leads!A2:L3000'], capture_output=True, text=True).stdout)['r']
    sai = {norm(x['telefone']) for x in tabela('932K3I6K72cv8HFO')}; ja = {norm(x['telefone']) for x in tabela('xjbrpGTAUXlRHHh5') if x['codigo'] == f'{TAG}-{c}'}
    eq = {norm(x) for x in json.loads([x for x in tabela('5pmeWE93C18XDlhE') if x['chave'] == 'equipe'][0]['valor'])}; o = []
    for l in r:
        if not any(l): continue
        t = norm(l[3])
        if t and t not in sai | ja | eq | {TESTE} and t not in o and not str(l[1]).lower().startswith('teste'): o.append(t)
    return o, sum(any(l) for l in r), len(sai)
modo = sys.argv[1]
if modo == '--links':
    todos = {**{p[3]: ('api', c) for c, p in PECA.items()}, **{s: ('email', c.lower()) for c, s in EMAIL_SLUG.items()}}; ex = links_ver(list(todos))
    for s, (canal, c) in todos.items():
        url = GRUPO + (f'utm_source=infobip&utm_medium=api&utm_content={c}' if canal == 'api' else f'utm_source=activecampaign&utm_medium=email&utm_content={c}')
        if s in ex: print('já existe', s, ex[s]['url']); continue
        post('https://api.switchy.io/v1/links/create', {'link': {'domain': DOM, 'id': s, 'url': url, 'title': f'sem-07 · live 3 · {c} · grupo', 'tags': [TAG, 'live-3']}}, SH); print('criado', B + s, '→', url); time.sleep(.5)
elif modo == '--submeter':
    ex = tpls()
    for c, p in PECA.items():
        assert len(p[5]) <= 1024 and not any(w in p[5].lower() for w in ('holding', 'blindagem', ' aula', 'replay', 'professor'))
        if p[1] in ex: print(p[1], 'já existe', ex[p[1]]['status'], ex[p[1]]['category']); continue
        st = {'header': {'format': 'IMAGE', 'example': G + p[4]}, 'body': {'text': p[5]}, 'footer': {'text': RODAPE}, 'type': 'MEDIA', 'buttons': [{'type': 'URL', 'text': p[2], 'url': B + '{{1}}', 'example': B + p[3]}, {'type': 'QUICK_REPLY', 'text': 'Sair'}]}
        try: d = post(f'{IB}/whatsapp/2/senders/{FROM}/templates', {'name': p[1], 'language': 'pt_BR', 'category': 'UTILITY', 'structure': st}, H); print(p[1], d.get('status'), d.get('category'))
        except urllib.error.HTTPError as e: print(p[1], e.code, e.read().decode()[:400])
elif modo == '--ver':
    for n, t in sorted(tpls().items()): print(n, t['status'], t['category'])
else:
    cod, modo = sys.argv[1], sys.argv[2]; assert cod in PECA; p = PECA[cod]
    if modo == '--contar': a, n, s = alvo(cod); print(f'{cod}: inscritos {n} · vão receber {len(a)} (+1203) · saíram {s} · custo até R$ {(len(a) + 1) * .08:.2f}'); sys.exit()
    t = tpls().get(p[1]); assert t and t['status'] == 'APPROVED' and t['category'] == 'UTILITY', f'{p[1]} não está aprovado em Utilidade: {t and (t["status"], t["category"])}'
    u = links_ver([p[3]])[p[3]]['url']; assert 'sndflw.com/i/seminario-2026-12' in u or (cod in ('api-24', 'api-25', 'api-25b') and 'youtube.com/live/jpQFEqwTc-8' in u), 'link curto não aponta para o grupo nem para a live'  # 02/12 17h50: 1 hora vai direto para a live no YouTube (ordem do Marcos)
    if modo == '--teste': print(enviar([msg(cod, TESTE, f'teste-{TAG}-{cod}')], f'teste-{TAG}-{cod}-{int(time.time())}'))
    elif modo == '--envio':
        assert not os.path.exists(os.path.expanduser('~/.local/share/sem-07/PAUSADO')), 'PAUSADO'
        a = alvo(cod)[0]; assert 1 <= len(a) <= 1100, f'lista fora do esperado: {len(a)}'
        trava = os.path.expanduser(f'~/.local/share/sem-07/{TAG}-{cod}.enviado')
        with open(trava, 'x') as f: f.write(time.strftime('%F %T'))  # já existe = já saiu: não repete
        enviar([msg(cod, x, f'{TAG}-{cod}') for x in a + [TESTE]], f'{TAG}-{cod}')
