"""Recuperação "faltam 6 dias" do PB (03/11) pelo 2976, versão a (Utilidade): VIP e GERAL, cada um com o seu link do Switchy no corpo e no botão.
Lista lida na hora das abas Recuperação Grupo VIP e Geral da planilha de leads (só leitura): fora do grupo, telefone válido, sem profissionais, sem quem pediu Sair (n8n),
sem os números errados do relatório de 29/10 e sem duplicado (quem está no VIP não recebe pelo GERAL).
Uso: python3 -I envia-rec-f6.py --contar | --teste [vip|geral] | --envio <pasta fora do git>"""
import csv, json, os, re, subprocess, sys, time, urllib.request
IB, IK = os.environ['INFOBIP_BASE_URL'], os.environ['INFOBIP_API_KEY']
NK = open(os.path.expanduser('~/.config/n8n/api_key')).read().strip()
FROM = open(os.path.expanduser('~/.config/infobip/remetente_2976')).read().strip()
TESTE = open(os.path.expanduser('~/.config/infobip/teste_1203')).read().strip()
IMG = 'https://gist.githubusercontent.com/marcospaulo-vss/e09793edc0d59dcf45f504d949a8b8b7/raw/pb_rec_grupo_faltam6.jpg'
LEADS = '1UZQgSd1rd--uaaE_kyqvCoysKi5nAqfJOIpAq2uNRK0'
PONTE = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../../../../automacao/planilha-local/planilha.py'))
ERRADOS = os.path.expanduser('~/Downloads/pb-sair-e-numero-errado-2026-10-29/pb-numero-errado.csv')
H = {'Authorization': 'App ' + IK, 'Accept': 'application/json', 'Content-Type': 'application/json'}

def norm(t):
    t = re.sub(r'\D', '', t or '').lstrip('0')
    if len(t) in (10, 11): t = '55' + t
    if len(t) == 12 and t.startswith('55') and t[4] in '6789': t = t[:4] + '9' + t[4:]
    return t if (len(t) == 13 and t.startswith('55') and t[4] == '9') else None

def aba(nome):
    r = subprocess.run(['python3', '-I', PONTE, 'ler', LEADS, f"'{nome}'!A1:P20000"], capture_output=True, text=True, timeout=300)
    v = json.loads(r.stdout)['r']
    return [dict(zip(v[0], x + [''] * (len(v[0]) - len(x)))) for x in v[1:] if any(x)]

def primeiro(nome):
    p = (nome or '').strip().split(' ')[0].capitalize()
    return p if p.isalpha() and len(p) > 1 else 'Participante'

def lista():
    sair, cur = set(), ''
    while True:
        d = json.load(urllib.request.urlopen(urllib.request.Request('https://n8n.grupoparticipa.app.br/api/v1/data-tables/WBKD4nFRvMeFJ1dC/rows?limit=250' + (f'&cursor={cur}' if cur else ''), headers={'X-N8N-API-KEY': NK}), timeout=60))
        sair |= {norm(r.get('telefone')) for r in d['data']}; cur = d.get('nextCursor')
        if not cur: break
    errado = {r['telefone_normalizado'] for r in csv.DictReader(open(ERRADOS, encoding='utf-8-sig')) if r['telefone_normalizado']}
    out, vistos, cont = {}, set(), {}
    for pub, nome in (('vip', 'Recuperação Grupo VIP'), ('geral', 'Recuperação Grupo Geral')):
        out[pub] = {}; linhas = aba(nome); fora = [x for x in linhas if x['Entrou no grupo?'] in ('Não', 'Saiu') and 'rofission' not in x['Perfil']]
        for x in fora:
            t = norm(x['Telefone'])
            if t and t not in sair and t not in errado and t not in vistos: vistos.add(t); out[pub][t] = primeiro(x['Nome'])
        cont[pub] = {'linhas': len(linhas), 'fora': len(fora), 'envio': len(out[pub])}
    return out, cont

def enviar(pub, tels, bulk):
    tpl = f'pb_2026_11_rec_f6_a_{pub}'
    msgs = [{'from': FROM, 'to': t, 'callbackData': bulk, 'content': {'templateName': tpl, 'language': 'pt_BR', 'templateData': {
        'body': {'placeholders': [n]}, 'header': {'type': 'IMAGE', 'mediaUrl': IMG}}}} for t, n in tels.items()]
    ok, rej = 0, {}
    for i in range(0, len(msgs), 500):
        req = urllib.request.Request(IB + '/whatsapp/1/message/template', data=json.dumps({'bulkId': bulk, 'messages': msgs[i:i + 500]}).encode(), method='POST', headers=H)
        try: d = json.load(urllib.request.urlopen(req, timeout=120))
        except Exception as e: print('PAROU no lote', i // 500 + 1, 'de', len(msgs), 'mensagens:', e, flush=True); break
        for m in d.get('messages', []):
            if m['status']['groupName'] == 'PENDING': ok += 1
            else: rej[m['status']['name']] = rej.get(m['status']['name'], 0) + 1
        time.sleep(1)
    print(time.strftime('%H:%M:%S'), f'{bulk}: {ok} aceitos, rejeitados {rej}', flush=True)
    return ok, rej

modo = sys.argv[1]
if modo == '--contar':
    print(json.dumps(lista()[1], ensure_ascii=False))
elif modo == '--teste':
    for pub in (sys.argv[2:] or ['vip', 'geral']): enviar(pub, {TESTE: 'Marcos'}, f'teste-pb-2026-11-rec-f6-{pub}')
elif modo == '--envio':
    pasta = sys.argv[2]; os.makedirs(pasta, exist_ok=True)
    tels, cont = lista(); print(json.dumps(cont, ensure_ascii=False), flush=True)
    tels['vip'][TESTE] = 'Marcos'
    r = {}
    for pub in ('vip', 'geral'):
        json.dump(tels[pub], open(f'{pasta}/lista_{pub}.json', 'w'), ensure_ascii=False)
        r[pub] = enviar(pub, tels[pub], f'pb-2026-11-rec-f6-{pub}')
    json.dump(r, open(f'{pasta}/resultado.json', 'w'))
