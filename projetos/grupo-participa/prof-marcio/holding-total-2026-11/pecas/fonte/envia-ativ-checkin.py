"""HT33, ATIV-API-05 (17/11): API do check-in no Óbvio para os compradores aprovados (sem cancelamento) que ainda não fizeram o check-in.
Template ht33_ativ_api05b_u (Utilidade), botão Fazer o check-in → o.holdingtotal.com.br/faca-seu-checkin-ap (holdingtotal.obv.io/login).
Público refeito na hora: aba Vendas Aprovadas da [HT 33] VENDAS menos a aba Checkin Obvio (cruza por e-mail e pelos 8 últimos dígitos), menos SAIR.
Marcação dos aceitos em <pasta>/lista.json (fora do git); ninguém recebe duas vezes.
Uso: python3 -I envia-ativ-checkin.py --contar | --teste | --envio <pasta>"""
import json, os, re, subprocess, sys, time, urllib.request, urllib.error
AQUI = os.path.dirname(os.path.abspath(__file__))
args = sys.argv[1:]; sys.argv = [sys.argv[0], 'ht33_ativ_api05b_u', '--nada']
d3 = {'__file__': os.path.join(AQUI, 'envia-d3-video.py')}
exec(compile(open(os.path.join(AQUI, 'envia-d3-video.py')).read().replace('import openpyxl', '').split('def lista():')[0], 'envia-d3-video.py', 'exec'), d3)
TPL, BULK = ('ht33_ativ_api05c_u', 'ht33-ativ-checkin-2') if '--v2' in args else ('ht33_ativ_api05b_u', 'ht33-ativ-checkin')
MP_ON, MP = '--mp' in args, '1bBOU8_aTZkqoAfhDl_soD1z4ysbn2K8ja4rxiENfxzc'
MP2_ON, MP2 = '--mp2' in args, '1hjdlt2g5ZxkBT8kNSD0MuLzMv66IWR2Q-2QDrN-S9Vc'
SOC_ON = '--socios' in args
args = [a for a in args if a not in ('--v2', '--mp', '--mp2', '--socios')]  # 17/11: --v2 = api05c, com o passo a passo (pedido dele)
def ler(aba):
    return json.loads(subprocess.run(['python3', '-I', d3['PONTE'], 'ler', d3['VENDAS'], aba], capture_output=True, text=True).stdout)['r']
def publico():
    ck = ler("'Checkin Obvio'!A1:F2000")
    ck_mail = {str(x[2]).strip().lower() for x in ck[1:] if len(x) > 2 and x[2]}
    ck8 = {re.sub(r'\D', '', str(x[3]))[-8:] for x in ck[1:] if len(x) > 3 and len(re.sub(r'\D', '', str(x[3]))) >= 8}
    cv = ler("'Vendas Aprovadas'!A1:AH1000"); ci = {n: i for i, n in enumerate(cv[0])}
    sair, cur = set(), ''
    while True:
        d = json.load(urllib.request.urlopen(urllib.request.Request('https://n8n.grupoparticipa.app.br/api/v1/data-tables/WBKD4nFRvMeFJ1dC/rows?limit=250' + (f'&cursor={cur}' if cur else ''), headers={'X-N8N-API-KEY': d3['NK']}), timeout=60))
        sair |= {d3['norm'](r.get('telefone')) for r in d['data']}; cur = d.get('nextCursor')
        if not cur: break
    comp, sel, c = 0, {}, {'com_checkin': 0, 'sem_telefone': 0, 'sair': 0}
    vistos = set()
    for x in cv[1:]:
        x = x + [''] * (len(cv[0]) - len(x))
        if not any(x) or str(x[ci['Cancelou?']]).strip().upper() == 'SIM': continue
        mail = str(x[ci['Email']]).strip().lower()
        if mail in vistos: continue
        vistos.add(mail); comp += 1
        t = d3['norm'](str(x[ci['DDD']]) + str(x[ci['Telefone']])) or d3['norm'](x[ci['Telefone']])
        if mail in ck_mail or (t and t[-8:] in ck8): c['com_checkin'] += 1; continue
        if not t: c['sem_telefone'] += 1; continue
        if t in sair: c['sair'] += 1; continue
        sel.setdefault(t, d3['primeiro'](x[ci['Nome']]))
    if MP_ON:  # 17/11: compradores do Método Perfeito com voucher (planilha 01 do Victor Hugo), menos quem fez check-in (nome ou e-mail)
        import unicodedata
        nk = lambda v: re.sub(r'\s+', ' ', unicodedata.normalize('NFKD', str(v)).encode('ascii', 'ignore').decode().lower().replace('mp - ', '')).strip()
        rd = lambda r: json.loads(subprocess.run(['python3', '-I', d3['PONTE'], 'ler', MP, r], capture_output=True, text=True).stdout)['r']
        cn = {nk(x[1]) for x in ck[1:] if len(x) > 1}
        e_by = {nk(x[0]): str(x[1]).strip().lower() for x in rd("'Email válido'!A2:C500") if len(x) > 1 and x[0]}
        c.update({'mp': 0, 'mp_com_checkin': 0, 'mp_sair': 0, 'mp_ja_na_lista': 0})
        for x in rd("'Telefone válido'!A2:B500"):
            if len(x) < 2 or not x[0]: continue
            c['mp'] += 1; n = nk(x[0]); t = d3['norm'](x[1])
            if n in cn or e_by.get(n, '-') in ck_mail or (t and t[-8:] in ck8): c['mp_com_checkin'] += 1; continue
            if not t: continue
            if t in sair: c['mp_sair'] += 1; continue
            if t in sel: c['mp_ja_na_lista'] += 1; continue
            sel[t] = d3['primeiro'](x[0])
    if MP2_ON:  # 17/11: relatório da Hotmart "Compradores Método Perfeito" (aba Report, 121 compras), menos check-in por e-mail ou nome
        import unicodedata
        nk2 = lambda v: re.sub(r'\s+', ' ', unicodedata.normalize('NFKD', str(v)).encode('ascii', 'ignore').decode().lower().replace('mp - ', '')).strip()
        cn2 = {nk2(x[1]) for x in ck[1:] if len(x) > 1}
        rp = json.loads(subprocess.run(['python3', '-I', d3['PONTE'], 'ler', MP2, "'Report'!A1:AZ1000"], capture_output=True, text=True).stdout)['r']
        ri = {n: i for i, n in enumerate(rp[0])}; c.update({'mp2': 0, 'mp2_com_checkin': 0, 'mp2_sem_tel': 0, 'mp2_ja_na_lista': 0})
        for x in rp[1:]:
            x = x + [''] * (len(rp[0]) - len(x))
            if not any(x): continue
            c['mp2'] += 1; m = str(x[ri['Email']]).strip().lower()
            if m in ck_mail or nk2(x[ri['Nome']]) in cn2: c['mp2_com_checkin'] += 1; continue
            t = d3['norm'](str(x[ri['DDD']]) + str(x[ri['Telefone']])) or d3['norm'](x[ri['Telefone']])
            if not t: c['mp2_sem_tel'] += 1; continue
            if t in sair or t in sel: c['mp2_ja_na_lista'] += 1; continue
            sel[t] = d3['primeiro'](x[ri['Nome']])
    if SOC_ON:  # 17/11: sócios indicados pelos titulares (aba Sócios da [HT 33] VENDAS), menos check-in por e-mail
        so = ler("'Sócios'!A1:V1000"); si = {n: i for i, n in enumerate(so[0])}
        kt = [n for n in so[0] if 'telefone do(a) SÓCIO' in n][0]; km = [n for n in so[0] if 'e-mail do(a) SÓCIO' in n][0]; kn = [n for n in so[0] if 'nome completo do(a) SÓCIO' in n][0]
        c.update({'socios': 0, 'socios_com_checkin': 0, 'socios_ja_na_lista': 0})
        for x in so[1:]:
            x = x + [''] * (len(so[0]) - len(x))
            if not any(x): continue
            c['socios'] += 1
            if str(x[si[km]]).strip().lower() in ck_mail: c['socios_com_checkin'] += 1; continue
            t = d3['norm'](x[si[kt]])
            if not t: continue
            if t in sair or t in sel: c['socios_ja_na_lista'] += 1; continue
            sel[t] = d3['primeiro'](x[si[kn]])
    c.update({'compradores': comp, 'checkins_na_aba': len(ck) - 1, 'enviar': len(sel)})
    return sel, c
def enviar(tels):
    msgs = [{'from': d3['FROM'], 'to': t, 'callbackData': BULK, 'content': {'templateName': TPL, 'language': 'pt_BR', 'templateData': {'body': {'placeholders': [n]}}}} for t, n in tels.items()]
    aceitos = []
    for i in range(0, len(msgs), 100):
        req = urllib.request.Request(d3['IB'] + '/whatsapp/1/message/template', data=json.dumps({'bulkId': BULK, 'messages': msgs[i:i + 100]}).encode(), method='POST', headers=d3['H'])
        try: urllib.request.urlopen(req, timeout=120); aceitos += [m['to'] for m in msgs[i:i + 100]]
        except urllib.error.HTTPError as e: print('PAROU no bloco', i // 100 + 1, e.code, e.read()[:200], flush=True); break
        except Exception as e: print('bloco', i // 100 + 1, 'sem resposta (conta como enviado):', e, flush=True); aceitos += [m['to'] for m in msgs[i:i + 100]]
        time.sleep(1)
    print(time.strftime('%H:%M:%S'), BULK, len(aceitos), 'aceitos', flush=True); return aceitos
st = {t['name']: (t['status'], t['category']) for t in json.load(urllib.request.urlopen(urllib.request.Request(f"{d3['IB']}/whatsapp/2/senders/{d3['FROM']}/templates", headers=d3['H']), timeout=120))['templates']}.get(TPL)
print(TPL, st, flush=True)
if args[0] == '--contar': print(json.dumps(publico()[1], ensure_ascii=False))
elif args[0] == '--teste':
    if st and st[0] == 'APPROVED': enviar({d3['TESTE']: 'Marcos'})
elif args[0] == '--envio':
    if st != ('APPROVED', 'UTILITY'): print('NÃO ENVIADO: template fora de Utilidade aprovada'); sys.exit(1)
    pasta = args[1]; os.makedirs(pasta, exist_ok=True); f = f'{pasta}/lista.json'
    ja = set(json.load(open(f))) if os.path.exists(f) else set()
    sel, c = publico(); print(json.dumps(c, ensure_ascii=False), flush=True)
    sel = {t: n for t, n in sel.items() if t not in ja}
    if d3['TESTE'] not in ja: sel[d3['TESTE']] = 'Marcos'
    a = enviar(sel); json.dump(sorted(ja | set(a)), open(f, 'w'))
