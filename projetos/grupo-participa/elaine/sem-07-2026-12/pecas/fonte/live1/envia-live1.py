"""API da live 1 pelo 1864, só inscritos. Confere antes: template APROVADO em Utilidade, botão na live de verdade, quem saiu, repetidos e quem já recebeu.
Uso (da raiz do repo): python3 -I envia-live1.py <api-NN> --contar | --teste | --envio"""
import json, os, re, subprocess, sys, time, urllib.request
sys.dont_write_bytecode = True; cod, modo = sys.argv[1:3]; D = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, D); sys.argv = ['x']; import pecas as P, links as L
if modo == '--envio' and os.path.exists(os.path.expanduser('~/.local/share/sem-07/PAUSADO')): sys.exit('PAUSADO pelo Marcos Paulo: nenhum envio a inscritos (teste pode)')
IB, IK = os.environ['INFOBIP_BASE_URL'], os.environ['INFOBIP_API_KEY']; ler = lambda f: open(os.path.expanduser(f)).read().strip(); FROM, TESTE = ler('~/.config/infobip/remetente_1864'), re.sub(r'\D', '', ler('~/.config/infobip/teste_1203'))
H = {'Authorization': 'App ' + IK, 'Content-Type': 'application/json', 'Accept': 'application/json'}; NK = ler('~/.config/n8n/api_key')
ART = {'api-15': 'hoje', 'api-16': '1hora', 'api-17': 'comecou'}[cod]; V2 = '_v2' if cod == 'api-17' else ''; BULK = f'sem-07-2026-12-{cod}'; IMG = f'https://gist.githubusercontent.com/marcospaulo-vss/3312c56862fb4a2408f438a48d522eb0/raw/sem_07_live1_{ART}{V2}.jpg'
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
tp = [t for t in get(f'{IB}/whatsapp/2/senders/{FROM}/templates', H)['templates'] if t['name'].startswith(f'sem_07_2026_12_live1_{ART}_u')]
ok = sorted(t['name'] for t in tp if t['status'] == 'APPROVED' and t['category'] == 'UTILITY'); print('templates', [(t['name'], t['status'], t['category']) for t in tp]); TPL = ok[0] if ok else ''
dest = L.ver()[P.SLUG[cod]]['url']; live = 'watch?v=' in dest; print('link', P.BASE_URL + P.SLUG[cod], '→', dest)
def msg(t, b): return {'from': FROM, 'to': t, 'callbackData': b, 'notifyUrl': 'https://n8n.grupoparticipa.app.br/webhook/sem-07-entregas-7d04e6b9f218', 'notifyContentType': 'application/json', 'content': {'templateName': TPL, 'language': 'pt_BR', 'templateData': {'body': {'placeholders': []}, 'header': {'type': 'IMAGE', 'mediaUrl': IMG}, 'buttons': [{'type': 'URL', 'parameter': P.SLUG[cod]}, {'type': 'QUICK_REPLY', 'parameter': 'SEM07_SAIR'}]}}}
def enviar(m, b):
    d = json.load(urllib.request.urlopen(urllib.request.Request(IB + '/whatsapp/1/message/template', data=json.dumps({'bulkId': b, 'messages': m}).encode(), method='POST', headers=H), timeout=120)); g = {}
    for x in d['messages']: k = x['status']['groupName'] + ' ' + x['status']['name']; g[k] = g.get(k, 0) + 1
    print(time.strftime('%H:%M:%S'), b, g)
if modo == '--teste': assert TPL, 'sem template aprovado em Utilidade'; enviar([msg(TESTE, 'teste-' + BULK)], f'teste-{BULK}-{int(time.time())}'); sys.exit()
r = json.loads(subprocess.run(['python3', '-I', 'automacao/planilha-local/planilha.py', 'ler', '1KV_yHcwpNgvRlCgPFVcIy6TDxj0YBCSOX0_Isq-nDAQ', 'Leads!A2:L3000'], capture_output=True, text=True).stdout)['r']
sai = {norm(x['telefone']) for x in tabela('932K3I6K72cv8HFO')}; ja = {norm(x['telefone']) for x in tabela('xjbrpGTAUXlRHHh5') if x['codigo'] == BULK}; alvo, inval = [], 0
for l in r:
    if not any(l): continue
    t = norm(l[3]); inval += not t
    if t and t not in sai | ja and t not in alvo and t != TESTE and not str(l[1]).lower().startswith('teste'): alvo.append(t)
print(f'inscritos {sum(any(l) for l in r)} · vão receber {len(alvo)} (+1203) · saíram {len(sai)} · já receberam {len(ja)} · sem celular {inval} · custo até R$ {len(alvo)*.08:.2f}')
if modo == '--envio':
    assert TPL and live, 'falta template aprovado ou o link da live'; trava = os.path.expanduser(f'~/.local/share/sem-07/{BULK}.enviado'); os.makedirs(os.path.dirname(trava), exist_ok=True)
    with open(trava, 'x') as f: f.write(time.strftime('%F %T'))  # não deixa enviar duas vezes
    enviar([msg(t, BULK) for t in alvo + [TESTE]], BULK)
