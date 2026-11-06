"""Faltam 3 dias do PB (06/11) pelo 2976: toda a base inscrita, menos quem pediu para sair (n8n), em 4 lotes com divisão fixa pelo telefone. VIP = MQL; o resto vai ao GERAL.
Antes de cada lote: refaz a lista, confere se o template segue aprovado como Utilidade e respeita o arquivo PARAR na pasta. Dados dos leads ficam fora do git.
Uso: python3 -I envia-ct-f3.py --contar | --teste | --envio <1|2|3|4> <pasta fora do git>"""
import hashlib, json, os, re, subprocess, sys, time, urllib.request
IB, IK = os.environ['INFOBIP_BASE_URL'], os.environ['INFOBIP_API_KEY']
IB = IB if IB.startswith('http') else 'https://' + IB
NK = open(os.path.expanduser('~/.config/n8n/api_key')).read().strip()
FROM = open(os.path.expanduser('~/.config/infobip/remetente_2976')).read().strip()
TESTE = open(os.path.expanduser('~/.config/infobip/teste_1203')).read().strip()
IMG = 'https://gist.githubusercontent.com/marcospaulo-vss/e09793edc0d59dcf45f504d949a8b8b7/raw/pb_cont_3_pendente_v2.jpg'
LEADS = '1UZQgSd1rd--uaaE_kyqvCoysKi5nAqfJOIpAq2uNRK0'
PONTE = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../../../../automacao/planilha-local/planilha.py'))
H = {'Authorization': 'App ' + IK, 'Accept': 'application/json', 'Content-Type': 'application/json'}
TPL = {'vip': 'pb_2026_11_ct_f3_pendente_vip', 'geral': 'pb_2026_11_ct_f3_pendente_geral'}
def norm(t):
    t = re.sub(r'\D', '', t or '').lstrip('0')
    if len(t) in (10, 11): t = '55' + t
    if len(t) == 12 and t.startswith('55') and t[4] in '6789': t = t[:4] + '9' + t[4:]
    return t if (len(t) == 13 and t.startswith('55') and t[4] == '9') else None
def primeiro(nome):
    p = (nome or '').strip().split(' ')[0].capitalize()
    return p if p.isalpha() and len(p) > 1 else 'Participante'
def lote(t): return hashlib.md5(t.encode()).digest()[0] % 4 + 1
def lista():
    sair, cur = set(), ''
    while True:
        d = json.load(urllib.request.urlopen(urllib.request.Request('https://n8n.grupoparticipa.app.br/api/v1/data-tables/WBKD4nFRvMeFJ1dC/rows?limit=250' + (f'&cursor={cur}' if cur else ''), headers={'X-N8N-API-KEY': NK}), timeout=60))
        sair |= {norm(r.get('telefone')) for r in d['data']}; cur = d.get('nextCursor')
        if not cur: break
    for i in range(5):
        r = subprocess.run(['python3', '-I', PONTE, 'ler', LEADS, "'Leads Gerais'!A1:O20000"], capture_output=True, text=True)
        if r.returncode == 0 and r.stdout.strip(): break
        time.sleep(10)
    v = json.loads(r.stdout)['r']; c = {k: i for i, k in enumerate(v[0])}
    cel = lambda x, k: x[c[k]] if len(x) > c[k] else ''
    mql, nomes, sem = {}, {}, 0
    for x in v[1:]:
        if not any(x): continue
        t = norm(cel(x, 'Telefone'))
        if not t: sem += 1; continue
        nomes.setdefault(t, primeiro(cel(x, 'Nome')))
        mql[t] = mql.get(t, False) or cel(x, 'MQL') == 'MQL' or cel(x, 'MQL pela pesquisa (link)') == 'MQL'
    out = {'vip': {}, 'geral': {}}
    for t, m in mql.items():
        if t not in sair: out['vip' if m else 'geral'][t] = nomes[t]
    return out, {'sem_telefone_valido': sem, 'unicos': len(mql), 'pediram_sair': len(set(mql) & sair), 'vip': len(out['vip']), 'geral': len(out['geral'])}
def conferir():
    d = None
    for i in range(6):
        try: d = json.load(urllib.request.urlopen(urllib.request.Request(f'{IB}/whatsapp/2/senders/{FROM}/templates', headers=H), timeout=120)); break
        except Exception: time.sleep(10)
    st = {t['name']: (t['status'], t['category']) for t in d['templates']} if d else {}
    return all(st.get(n) == ('APPROVED', 'UTILITY') for n in TPL.values()), {n: st.get(n) for n in TPL.values()}
def enviar(pub, tels, bulk):
    msgs = [{'from': FROM, 'to': t, 'callbackData': bulk, 'content': {'templateName': TPL[pub], 'language': 'pt_BR', 'templateData': {'body': {'placeholders': [n]}, 'header': {'type': 'IMAGE', 'mediaUrl': IMG}}}} for t, n in tels.items()]
    ok, rej = 0, {}
    for i in range(0, len(msgs), 500):
        req = urllib.request.Request(IB + '/whatsapp/1/message/template', data=json.dumps({'bulkId': bulk, 'messages': msgs[i:i + 500]}).encode(), method='POST', headers=H)
        try: d = json.load(urllib.request.urlopen(req, timeout=120))
        except Exception as e: print('PAROU no bloco', i // 500 + 1, 'de', len(msgs), 'mensagens:', e, flush=True); break
        for m in d.get('messages', []):
            if m['status']['groupName'] == 'PENDING': ok += 1
            else: rej[m['status']['name']] = rej.get(m['status']['name'], 0) + 1
        time.sleep(1)
    print(time.strftime('%H:%M:%S'), f'{bulk}: {ok} aceitos, rejeitados {rej}', flush=True)
    return ok, rej
modo = sys.argv[1]
if modo == '--contar':
    tels, cont = lista(); print(json.dumps(cont, ensure_ascii=False))
    for pub in tels: print(pub, {n: sum(lote(t) == n for t in tels[pub]) for n in (1, 2, 3, 4)})
    print(conferir())
elif modo == '--teste':
    for pub in TPL: enviar(pub, {TESTE: 'Marcos'}, f'teste-pb-2026-11-ct-f3-{pub}')
elif modo == '--envio':
    n, pasta = int(sys.argv[2]), sys.argv[3]; os.makedirs(pasta, exist_ok=True)
    if os.path.exists(f'{pasta}/PARAR'): print('PARADO pelo arquivo PARAR, lote', n, flush=True); sys.exit()
    ok, st = conferir()
    if not ok: print('NÃO ENVIADO, template fora de Utilidade aprovada:', st, flush=True); sys.exit(1)
    tels, cont = lista(); print(json.dumps(cont, ensure_ascii=False), flush=True)
    for pub in ('vip', 'geral'):
        sel = {t: x for t, x in tels[pub].items() if lote(t) == n}
        if pub == 'vip' and n == 1: sel[TESTE] = 'Marcos'
        json.dump(sel, open(f'{pasta}/lista_{pub}_{n}.json', 'w'), ensure_ascii=False)
        print(pub, 'lote', n, len(sel), flush=True)
        enviar(pub, sel, f'pb-2026-11-ct-f3-{pub}-l{n}')
