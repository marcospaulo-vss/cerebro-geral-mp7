"""HT33, Fluxo da Isca: ISCA-00-RETRO (disparo único) para quem já baixou o fluxograma na cm3 (tag 965 do AC, ht-dez26-fluxograma), pelo 7946.
Fora: quem pediu SAIR (tabelas n8n do HT33 e do ATM) e quem comprou o HT33 (Vendas Aprovadas, sem cancelados; telefone e e-mail).
Todo número entra na tabela ht33_isca_estado do n8n (enviado: etapa retro; fora: fim), para a ISCA-01 automática não pegar de novo
e as retentativas saírem nas datas fixas (19/11 e 21/11). Nada de lead fica no repositório: a marcação de enviados vai para a pasta de envio.
Uso: python3 -I envia-isca-retro.py --contar | --teste | --envio <pasta>"""
import glob, json, os, re, subprocess, sys, time, urllib.request, urllib.error
IB, IK = os.environ['INFOBIP_BASE_URL'], os.environ['INFOBIP_API_KEY']
IB = 'https://' + IB.replace('https://', '')
NK = open(os.path.expanduser('~/.config/n8n/api_key')).read().strip()
AK = open(os.path.expanduser('~/.config/activecampaign/api_key')).read().strip()
AB = open(os.path.expanduser('~/.config/activecampaign/base_url')).read().strip().rstrip('/')
FROM = open(os.path.expanduser('~/.config/infobip/remetente_7946')).read().strip()
TESTE = open(os.path.expanduser('~/.config/infobip/teste_1203')).read().strip()
N8N = 'https://n8n.grupoparticipa.app.br/api/v1'
ESTADO, SAIRS = 'OYWbjWpX32WnX3yA', ['IsQgSbBH4zHPcRUp', 'WBKD4nFRvMeFJ1dC']
VENDAS = '1nYpo_1PhYRgKQgdE5eAXD02sgixjq8wIt39cSg5TKbM'
PONTE = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../../../../automacao/planilha-local/planilha.py'))
TPL, BULK = 'ht33_isca_v2_00_retro', 'ht33-isca-00-retro'
PLAN = '1uj6MWcfT2GiVrHL8o712ObYRVBdjn3FDuW_Ct3m8IKY'  # [holding-total-2026-11] FLUXO DA ISCA · envios e cliques
PDF = 'https://holdingtotal.com.br/cm3/fluxograma-de-montagem-holding-familiar.pdf'
H = {'Authorization': 'App ' + IK, 'Accept': 'application/json', 'Content-Type': 'application/json'}

def get(url, headers): return json.load(urllib.request.urlopen(urllib.request.Request(url, headers=headers), timeout=60))
def norm(t):
    t = re.sub(r'\D', '', str(t or '')).lstrip('0')
    if len(t) in (10, 11): t = '55' + t
    if len(t) == 12 and t.startswith('55') and t[4] in '6789': t = t[:4] + '9' + t[4:]
    return t if (len(t) == 13 and t.startswith('55') and t[4] == '9') else None
def primeiro(nome):
    p = (nome or '').strip().split(' ')[0].capitalize()
    return p if p.isalpha() and len(p) > 1 else 'tudo bem'
def hoje(): return time.strftime('%Y-%m-%d')
def agora(): return time.strftime('%Y-%m-%dT%H:%M:%S', time.gmtime()) + '.000Z'

def tabela(tid):
    rows, cur = [], ''
    while True:
        d = get(f'{N8N}/data-tables/{tid}/rows?limit=250' + (f'&cursor={cur}' if cur else ''), {'X-N8N-API-KEY': NK})
        rows += d['data']; cur = d.get('nextCursor')
        if not cur: return rows

def gravar_estado(linhas):
    for i in range(0, len(linhas), 100):
        r = urllib.request.Request(f'{N8N}/data-tables/{ESTADO}/rows', data=json.dumps({'data': linhas[i:i + 100], 'returnType': 'count'}).encode(), method='POST',
                                   headers={'X-N8N-API-KEY': NK, 'Content-Type': 'application/json'})
        urllib.request.urlopen(r, timeout=60)

def lista():
    base, off = {}, 0
    while True:
        d = get(f'{AB}/api/3/contacts?tagid=965&limit=100&offset={off}', {'Api-Token': AK})
        for c in d['contacts']:
            t = norm(c.get('phone'))
            if t: base.setdefault(t, (primeiro(c.get('firstName')), (c.get('email') or '').strip().lower()))
        off += 100
        if off >= int(d['meta']['total']): break
    sair = {norm(r.get('telefone')) for tid in SAIRS for r in tabela(tid)}
    cv = json.loads(subprocess.run(['python3', '-I', PONTE, 'ler', VENDAS, "'Vendas Aprovadas'!A1:AE2000"], capture_output=True, text=True).stdout)['r']
    ci = {n: i for i, n in enumerate(cv[0])}; ce = next((ci[k] for k in ci if k.strip().lower() in ('email', 'e-mail')), None)
    comp, comp8, compe = set(), set(), set()
    for x in cv[1:]:
        x = x + [''] * (len(cv[0]) - len(x))
        if not any(x) or str(x[ci['Cancelou?']]).strip().upper() == 'SIM': continue
        tt = norm(str(x[ci['DDD']]) + str(x[ci['Telefone']])) or norm(x[ci['Telefone']])
        if tt: comp.add(tt)
        d8 = re.sub(r'\D', '', str(x[ci['Telefone']]))[-8:]
        if len(d8) == 8: comp8.add(d8)
        if ce is not None and x[ce]: compe.add(str(x[ce]).strip().lower())
    ja = {r.get('telefone') for r in tabela(ESTADO)}
    fora = {t: ('saiu' if t in sair else 'comprou') for t, (n, e) in base.items() if t in sair or t in comp or t[-8:] in comp8 or (e and e in compe)}
    enviar = {t: n for t, (n, e) in base.items() if t not in fora and t not in ja}
    return enviar, fora, {'tag_965_com_celular': len(base), 'pediram_sair': sum(1 for v in fora.values() if v == 'saiu'),
                          'compradores': sum(1 for v in fora.values() if v == 'comprou'), 'ja_no_fluxo': sum(1 for t in base if t in ja), 'enviar': len(enviar)}

def conferir():
    d = get(f'{IB}/whatsapp/2/senders/{FROM}/templates', H)
    return {t['name']: (t['status'], t['category']) for t in d['templates']}.get(TPL)

def enviar(tels, bulk):
    msgs = [{'from': FROM, 'to': t, 'callbackData': bulk, 'content': {'templateName': TPL, 'language': 'pt_BR', 'templateData': {
        'body': {'placeholders': [n]}, 'header': {'type': 'DOCUMENT', 'mediaUrl': PDF, 'filename': 'Fluxograma da Holding Familiar.pdf'},
        'buttons': [{'type': 'QUICK_REPLY', 'parameter': p} for p in ('ISCA_JT', 'ISCA_QC', 'ISCA_CU')]}}} for t, n in tels.items()]
    aceitos, rej = [], {}
    for i in range(0, len(msgs), 100):
        req = urllib.request.Request(IB + '/whatsapp/1/message/template', data=json.dumps({'bulkId': bulk, 'messages': msgs[i:i + 100]}).encode(), method='POST', headers=H)
        try: resp = json.loads(urllib.request.urlopen(req, timeout=120).read())
        except urllib.error.HTTPError as e: print('bloco', i // 100 + 1, 'recusado:', e.code, e.read()[:200], flush=True); continue
        except Exception as e: print('bloco', i // 100 + 1, 'sem resposta (conta como enviado):', e, flush=True); aceitos += [m['to'] for m in msgs[i:i + 100]]; continue
        for m in resp.get('messages', []):
            if m['status']['groupName'] == 'PENDING': aceitos.append(m['to'])
            else: rej[m['status']['name']] = rej.get(m['status']['name'], 0) + 1
        time.sleep(1)
    print(time.strftime('%H:%M:%S'), f'{bulk}: {len(aceitos)} aceitos, rejeitados {rej}', flush=True)
    return aceitos

def estado(t, n, fim, hist):
    return {'telefone': t, 'nome': n, 'origem': 'retro', 'etapa': 'retro', 'tentativa': 0, 'ultimo_envio': agora(), 'dia_mkt': hoje() if fim == 'nao' else '',
            'aberta': 'nao', 'fim': fim, 'historico': hist}

modo = sys.argv[1]
if modo == '--contar':
    e, f, c = lista(); print(json.dumps(c, ensure_ascii=False)); print(TPL, conferir())
elif modo == '--teste':
    st = conferir(); print(TPL, st)
    if st and st[0] == 'APPROVED':
        a = enviar({TESTE: 'Marcos'}, 'teste-' + BULK)
        if a: gravar_estado([estado(TESTE, 'Marcos', 'nao', 'teste')])
elif modo == '--envio':
    pasta = sys.argv[2]; os.makedirs(pasta, exist_ok=True)
    if os.path.exists(f'{pasta}/PARAR'): print('PARADO pelo arquivo PARAR'); sys.exit()
    st = conferir()
    if not st or st[0] != 'APPROVED': print('NÃO ENVIADO: template não aprovado:', st); sys.exit(1)
    if glob.glob(f'{pasta}/lista*.json'): print('JÁ ENVIADO nesta pasta: disparo único, não reenvia'); sys.exit(1)
    e, f, c = lista(); print(json.dumps(c, ensure_ascii=False), flush=True)
    a = set(enviar(e, BULK))
    json.dump(sorted(a), open(f'{pasta}/lista_1.json', 'w'))
    gravar_estado([estado(t, n, 'nao', TPL) for t, n in e.items() if t in a] + [estado(t, '', 'sim', v) for t, v in f.items()])
    q = time.strftime('%d/%m/%Y, %H:%M:%S')  # planilha FLUXO DA ISCA, aba ISCA-00-RETRO: quem recebeu e quem ficou fora
    linhas = [[q, t, n, 'retro', 'disparo único', 'enviada'] for t, n in e.items() if t in a] + [[q, t, '', 'retro', 'disparo único', 'fora: ' + v] for t, v in f.items()]
    r = subprocess.run(['python3', '-I', PONTE, 'anexar', PLAN, 'ISCA-00-RETRO', json.dumps(linhas)], capture_output=True, text=True)
    print('planilha:', r.stdout.strip()[:80], flush=True)
    print('estado gravado:', len(a), 'no fluxo,', len(f), 'fora', flush=True)
