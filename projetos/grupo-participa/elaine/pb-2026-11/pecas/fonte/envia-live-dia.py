"""API do dia de live do PB pelo 2976: falta 1 hora e ao vivo, para TODOS os captados (no grupo, fora MQL e fora GERAL), botão = live no YouTube.
Usa o pb_2026_11_aq_live_v2 (mesma copy em parágrafos) se aprovado como Utilidade, senão o pb_2026_11_aq_live; muda só a arte. Na hora do envio tira de novo quem pediu para sair (tabela do n8n).
Uso: python3 -I envia-live-dia.py <pasta> <remetente> <1hora|aovivo> <video> --teste <numero> | --envio"""
import csv, json, os, sys, time, urllib.request
IB, IK = os.environ['INFOBIP_BASE_URL'], os.environ['INFOBIP_API_KEY']
pasta, FROM, peca, video, modo, *resto = sys.argv[1:]
GIST = 'https://gist.githubusercontent.com/marcospaulo-vss/e09793edc0d59dcf45f504d949a8b8b7/raw/'
TEMA = 'Como a reeleição do presidente Lula vai afetar o patrimônio da sua família?'
H = {'Authorization': 'App ' + IK, 'Accept': 'application/json'}
img = GIST + f'pb_aq_live1_{peca}.jpg'
bulk = f'pb-2026-11-live1-{peca}'

def modelo():
    # a mesma copy em parágrafos (_v2) se já estiver aprovada como Utilidade; senão a de um bloco só
    req = urllib.request.Request(f'{IB}/whatsapp/2/senders/{FROM}/templates', headers=H)
    for t in json.load(urllib.request.urlopen(req, timeout=60)).get('templates', []):
        if t['name'] == 'pb_2026_11_aq_live_v2' and t['status'] == 'APPROVED' and t['category'] == 'UTILITY': return t['name']
    return 'pb_2026_11_aq_live'
TPL = modelo()
print(time.strftime('%H:%M:%S'), 'template', TPL, flush=True)

def msg(tel, nome, b):
    return {'from': FROM, 'to': tel, 'callbackData': b, 'content': {'templateName': TPL, 'language': 'pt_BR', 'templateData': {
        'body': {'placeholders': [nome or 'tudo bem', 'hoje, segunda, 26/10', TEMA]}, 'header': {'type': 'IMAGE', 'mediaUrl': img},
        'buttons': [{'type': 'URL', 'parameter': video}, {'type': 'QUICK_REPLY', 'parameter': 'SAIR'}]}}}

def enviar(msgs, b):
    ok, rej = 0, {}
    for i in range(0, len(msgs), 500):
        req = urllib.request.Request(IB + '/whatsapp/1/message/template', data=json.dumps({'bulkId': b, 'messages': msgs[i:i + 500]}).encode(),
                                     method='POST', headers={**H, 'Content-Type': 'application/json'})
        try: d = json.load(urllib.request.urlopen(req, timeout=120))
        except urllib.error.HTTPError as e: print('ERRO lote', i // 500 + 1, e.code, e.read()[:400]); break
        for m in d.get('messages', []):
            if m['status']['groupName'] == 'PENDING': ok += 1
            else: rej[m['status']['name']] = rej.get(m['status']['name'], 0) + 1
        time.sleep(1)
    print(time.strftime('%H:%M:%S'), f'{b}: {ok} aceitos, rejeitados {rej}', flush=True)
    return ok, rej

def sairam():
    nk = open(os.path.expanduser('~/.config/n8n/api_key')).read().strip(); s, cur = set(), None
    while True:
        u = 'https://n8n.grupoparticipa.app.br/api/v1/data-tables/WBKD4nFRvMeFJ1dC/rows?limit=250' + (f'&cursor={cur}' if cur else '')
        d = json.load(urllib.request.urlopen(urllib.request.Request(u, headers={'X-N8N-API-KEY': nk})))
        s |= {''.join(c for c in str(r.get('telefone') or '') if c.isdigit()) for r in d['data']}; cur = d.get('nextCursor')
        if not cur: return s

if modo == '--teste':
    enviar([msg(resto[0], 'Marcos', 'teste-' + bulk)], 'teste-' + bulk)
elif modo == '--envio':
    fora, vistos, msgs = sairam(), set(), []
    for p in ('no-grupo', 'fora-mql', 'fora-geral'):
        for x in csv.DictReader(open(f'{pasta}/infobip_{p}.csv', encoding='utf-8')):
            if x['telefone'] not in fora and x['telefone'] not in vistos:
                vistos.add(x['telefone']); msgs.append(msg(x['telefone'], x['nome'], bulk))
    print(time.strftime('%H:%M:%S'), bulk, len(msgs), 'na lista', f'~R$ {len(msgs) * 0.07:.2f}', flush=True)
    json.dump(enviar(msgs, bulk), open(f'{pasta}/resultado_{bulk}.json', 'w'))
