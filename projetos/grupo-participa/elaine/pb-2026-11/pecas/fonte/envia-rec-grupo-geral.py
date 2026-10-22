"""Recuperação de grupo do PB, base geral (não entrou no grupo geral ou saiu) pelo 2976 da Dra. Elaine.
Uso: python3 -I envia.py <csv> --status | --teste <numero> | --seco | --envio"""
import csv, json, os, re, sys, time, urllib.request
IB, IK = os.environ['INFOBIP_BASE_URL'], os.environ['INFOBIP_API_KEY']
NU, NK = os.environ['N8N_API_URL'] + '/api/v1', os.environ['N8N_API_KEY']
FROM, BULK = '5521977052976', 'pb-2026-11-rec-grupo-geral'
IMG = 'https://gist.githubusercontent.com/marcospaulo-vss/e09793edc0d59dcf45f504d949a8b8b7/raw/pb_rec_grupo_geral.jpg'
VIP = '/Users/admcsm/Downloads/[PATRIMÔNIO BRASIL] LEADS - Recuperação Grupo VIP.csv'
H = {'Authorization': 'App ' + IK, 'Accept': 'application/json'}

def norm(t):
    t = re.sub(r'\D', '', t or '').lstrip('0')
    if len(t) in (10, 11): t = '55' + t
    if len(t) == 12 and t.startswith('55') and t[4] in '6789': t = t[:4] + '9' + t[4:]
    return t if (len(t) == 13 and t.startswith('55') and t[4] == '9') else None

def template():
    ts = json.load(urllib.request.urlopen(urllib.request.Request(f'{IB}/whatsapp/2/senders/{FROM}/templates', headers=H)))['templates']
    st = {t['name']: (t['status'], t['category']) for t in ts if t['name'].startswith('pb_2026_11_rec_grupo_geral')}
    print('templates', st)
    for v in ('u1', 'u2'):
        if st.get(f'pb_2026_11_rec_grupo_geral_{v}') == ('APPROVED', 'UTILITY'): return f'pb_2026_11_rec_grupo_geral_{v}'
    return None

def lista(f):
    tels = {norm(x['Telefone']) for x in csv.DictReader(open(f, encoding='utf-8-sig'))
            if x['Entrou no grupo?'] in ('Não', 'Saiu')} - {None}
    vip = {norm(x['Telefone']) for x in csv.DictReader(open(VIP, encoding='utf-8-sig'))
           if x['Entrou no grupo?'] in ('Não', 'Saiu') and x['Qualificação'] == 'MQL'} - {None}
    print(f'já receberam a recuperação do VIP: {len(tels & vip)}')
    tels -= vip
    sair, cur = set(), ''
    while True:
        d = json.load(urllib.request.urlopen(urllib.request.Request(f'{NU}/data-tables/WBKD4nFRvMeFJ1dC/rows?limit=250' + (f'&cursor={cur}' if cur else ''), headers={'X-N8N-API-KEY': NK})))
        sair |= {r['telefone'] for r in d['data'] if r.get('telefone')}
        cur = d.get('nextCursor')
        if not cur: break
    envio = sorted(tels - sair)
    print(f'lista: {len(tels)} únicos | pediram para sair do 2976 {len(tels & sair)} | a enviar {len(envio)} | custo ~R$ {len(envio)*0.05:.2f} (R$ 0,05) a R$ {len(envio)*0.08:.2f} (R$ 0,08)')
    return envio

def enviar(tpl, tels, bulk):
    ok, rej = 0, {}
    for i in range(0, len(tels), 500):
        body = {'bulkId': bulk, 'messages': [{'from': FROM, 'to': t, 'content': {'templateName': tpl, 'language': 'pt_BR',
                'templateData': {'body': {'placeholders': []}, 'header': {'type': 'IMAGE', 'mediaUrl': IMG},
                                 'buttons': [{'type': 'QUICK_REPLY', 'parameter': 'SAIR'}]}}, 'callbackData': bulk} for t in tels[i:i + 500]]}
        req = urllib.request.Request(IB + '/whatsapp/1/message/template', data=json.dumps(body).encode(), method='POST', headers={**H, 'Content-Type': 'application/json'})
        try: d = json.load(urllib.request.urlopen(req, timeout=120))
        except urllib.error.HTTPError as e: print('ERRO lote', i // 500 + 1, e.code, e.read()[:400]); break
        for m in d.get('messages', []):
            if m['status']['groupName'] == 'PENDING': ok += 1
            else: rej[m['status']['name']] = rej.get(m['status']['name'], 0) + 1
        time.sleep(1)
    print(f'{bulk}: {ok} aceitos, rejeitados {rej}')
    return ok, rej

if __name__ == '__main__':
    f, modo = sys.argv[1], sys.argv[2]
    if modo == '--status': template(); sys.exit()
    if modo == '--seco': lista(f); sys.exit()
    tpl = template()
    if not tpl: sys.exit('nenhum template APPROVED/UTILITY ainda')
    if modo == '--teste': enviar(tpl, [sys.argv[3]], 'teste-' + BULK)
    elif modo == '--envio':
        ok, rej = enviar(tpl, lista(f), BULK)
        json.dump({'template': tpl, 'aceitos': ok, 'rejeitados': rej}, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'resultado.json'), 'w'))
