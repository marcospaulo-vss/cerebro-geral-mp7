"""Recuperação "faltam 4 dias" do PB (05/11) pelo 2976: só inscritos fora do grupo, VIP e GERAL, cada um com o seu link do Switchy no corpo e no botão.
Lista lida na hora das abas Recuperação Grupo VIP e Geral da planilha de leads (só leitura): fora do grupo, telefone válido, sem profissionais, sem quem pediu Sair (n8n),
sem os números errados do relatório de 29/10 e sem duplicado (quem está no VIP não recebe pelo GERAL).
Uso: python3 -I envia-rec-f4.py [--reserva] --contar | --teste [vip|geral] | --envio <A|B> <pasta fora do git>  (teste A/B: A às 18h15, B às 20h30, divisão fixa pelo telefone; --reserva usa os templates _b, sem o parágrafo do meio)"""
import csv, hashlib, json, os, re, subprocess, sys, time, urllib.request
IB, IK = os.environ['INFOBIP_BASE_URL'], os.environ['INFOBIP_API_KEY']
NK = open(os.path.expanduser('~/.config/n8n/api_key')).read().strip()
FROM = open(os.path.expanduser('~/.config/infobip/remetente_2976')).read().strip()
TESTE = open(os.path.expanduser('~/.config/infobip/teste_1203')).read().strip()
IMG = 'https://gist.githubusercontent.com/marcospaulo-vss/e09793edc0d59dcf45f504d949a8b8b7/raw/pb_cont_4_ig.jpg'
LEADS = '1UZQgSd1rd--uaaE_kyqvCoysKi5nAqfJOIpAq2uNRK0'
PONTE = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../../../../automacao/planilha-local/planilha.py'))
ERRADOS = os.path.expanduser('~/Downloads/pb-sair-e-numero-errado-2026-10-29/pb-numero-errado.csv')
SUF = '_b' if '--reserva' in sys.argv else ''
if SUF: sys.argv.remove('--reserva')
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
        cont[pub] = {'linhas': len(linhas), 'nao_entrou': sum(x['Entrou no grupo?'] == 'Não' for x in fora), 'saiu': sum(x['Entrou no grupo?'] == 'Saiu' for x in fora), 'fora': len(fora), 'envio': len(out[pub])}
    return out, cont

def enviar(pub, tels, bulk):
    tpl = f'pb_2026_11_rec_f4_{pub}' + ('_b' if pub == 'vip' else SUF)  # principal do VIP virou Marketing: VIP só pela reserva _b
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
    tels, cont = lista(); print(json.dumps(cont, ensure_ascii=False))
    for pub in tels: print(pub, 'A', sum(hashlib.md5(t.encode()).digest()[0] % 2 == 0 for t in tels[pub]), 'B', sum(hashlib.md5(t.encode()).digest()[0] % 2 == 1 for t in tels[pub]))
elif modo == '--teste':
    for pub in (sys.argv[2:] or ['vip', 'geral']): enviar(pub, {TESTE: 'Marcos'}, f'teste-pb-2026-11-rec-f4-{pub}')
elif modo == '--envio':
    braco, pasta = sys.argv[2].upper(), sys.argv[3]; os.makedirs(pasta, exist_ok=True)
    tels, cont = lista(); print(json.dumps(cont, ensure_ascii=False), flush=True)
    r = {}
    for pub in ('vip', 'geral'):
        sel = {t: n for t, n in tels[pub].items() if (hashlib.md5(t.encode()).digest()[0] % 2 == 0) == (braco == 'A')}
        if pub == 'vip': sel[TESTE] = 'Marcos'
        json.dump(sel, open(f'{pasta}/lista_{pub}_{braco}.json', 'w'), ensure_ascii=False)
        print(pub, braco, len(sel), flush=True)
        r[pub] = enviar(pub, sel, f'pb-2026-11-rec-f4-{pub}-{braco.lower()}')
    json.dump(r, open(f'{pasta}/resultado_{braco}.json', 'w'))
