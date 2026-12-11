"""Quem recebeu cada disparo do Seminário 07/12: CSV por peça (nome, e-mail, número, canal, recebeu, situação, dia, tema) e, com --planilha, os números na linha da peça.
Só lê Infobip, n8n e AC; não envia nada. O CSV tem dado de lead: sai em ~/Downloads/sem-07-recebidos (fora do git). Rodar da raiz do repo.
Uso: python3 -I recebidos.py <api-NN | email-NN> "<tema>" [--planilha] [--campanha <id do AC>]"""
import calendar, csv, datetime, json, os, re, subprocess, sys, time, urllib.request, urllib.parse
TAG, LEADS, MENS = 'sem-07-2026-12', '1KV_yHcwpNgvRlCgPFVcIy6TDxj0YBCSOX0_Isq-nDAQ', '1iUl1EgFvVJnixnumHY-LAuVMpIw14AAPuywtOnFkVYE'
# código do disparo → ID DA PEÇA (coluna Y): cadastrar aqui a cada disparo novo
ID = {'api-50': 'A001', 'api-51': 'A002', 'api-52': 'A003', 'api-15': 'A015', 'api-16': 'A016', 'api-17': 'A017', 'email-17': 'E002', 'email-18': 'E031', 'email-19': 'E032', 'api-53': 'A004', 'api-18': 'A018', 'email-20': 'E003', 'api-54': 'A005', 'api-55': 'A006', 'api-19': 'A019', 'api-20': 'A020', 'api-21': 'A057', 'email-21': 'E004', 'email-22': 'E033', 'email-23': 'E034', 'api-56': 'A063', 'api-57': 'A064', 'api-58': 'A065'}
ID.update({'api-62': 'A031', 'email-49': 'E013'})
ID.update({'api-63': 'A032', 'api-64': 'A033', 'api-65': 'A034', 'api-66': 'A035', 'email-50': 'E014', 'email-51': 'E015'})  # 1ª noite, 07/12
ID.update({'api-67': 'A037', 'api-68': 'A038', 'api-69': 'A039', 'api-70': 'A040', 'email-53': 'E017', 'email-54': 'E018', 'email-55': 'E037', 'email-56': 'E038'})  # 2ª noite, 08/12
ID.update({'api-59': 'F3-API', 'email-46': 'E092', 'api-60': 'F2-API', 'api-61': 'F1-API'})  # faltam 3, 2 e 1 (04/12)
ID.update({'api-71': 'A041', 'api-72': 'A042', 'api-73': 'A043', 'api-74': 'A044', 'api-76': 'A047', 'api-77': 'A048', 'api-78': 'A049', 'api-79': 'A050', 'api-80': 'A050b', 'api-81': 'D5-A1', 'api-82': 'D5-A2', 'api-83': 'D5-A3', 'email-66': 'E055', 'email-67': 'E056', 'email-68': 'E057'})  # 3ª noite, Dia 4 e Dia 5
TESTE = re.sub(r'\D', '', open(os.path.expanduser('~/.config/infobip/teste_1203')).read()); OUT = os.path.expanduser('~/Downloads/sem-07-recebidos'); cod, tema = sys.argv[1:3]
assert re.fullmatch(r'(api|email)-\d\d', cod), 'código: api-NN ou email-NN'
def get(u, h): return json.load(urllib.request.urlopen(urllib.request.Request(u, headers=h), timeout=90))
def pl(op, sid, *a):
    for v in range(3):  # a ponte falha de vez em quando; ler e gravar por cima podem repetir
        r = subprocess.run(['python3', '-I', 'automacao/planilha-local/planilha.py', op, sid, *[x if isinstance(x, str) else json.dumps(x, ensure_ascii=False) for x in a]], capture_output=True, text=True)
        try: j = json.loads(r.stdout)
        except ValueError: j = {}
        if j.get('ok'): return j['r']
        time.sleep(4)
    sys.exit(f'ERRO na ponte: {op} {r.stdout[:200]} {r.stderr[-200:]}')
def norm(t):
    t = re.sub(r'\D', '', str(t or '')).lstrip('0')
    if len(t) in (10, 11): t = '55' + t
    if len(t) == 12 and t[4] in '6789': t = t[:4] + '9' + t[4:]
    return t
pes, por_tel, por_mail = [], {}, {}
for l in pl('ler', LEADS, 'Leads!A2:L3000'):
    if not any(l): continue
    p = {'nome': str(l[1]).strip(), 'email': str(l[2]).strip().lower(), 'numero': norm(l[3])}
    if p['numero'] == TESTE or p['nome'].lower().startswith('teste') or p['numero'] in por_tel or p['email'] in por_mail: continue
    pes.append(p); por_tel[p['numero']] = p; por_mail[p['email']] = p
linhas, n = [], {'env': 0, 'ent': 0, 'lid': 0, 'cli': 0, 'fal': 0, 'custo': 0.0}; fora = 0
br = lambda s: (s or '')[:16].replace('T', ' ')
if cod.startswith('api'):
    alvo = f'{TAG}-{cod}'; ult = {}; K = open(os.path.expanduser('~/.config/n8n/api_key')).read().strip(); cur = ''
    rank = {'PENDENTE': 0, 'FALHOU': 1, 'ENTREGUE': 2, 'LIDA': 3}
    while True:
        d = get('https://n8n.grupoparticipa.app.br/api/v1/data-tables/xjbrpGTAUXlRHHh5/rows?limit=250' + (f'&cursor={cur}' if cur else ''), {'X-N8N-API-KEY': K})
        for x in d['data']:
            t = norm(x['telefone'])
            if x['codigo'] != alvo or t == TESTE: continue
            if t not in ult or rank.get(x['status'], 0) >= rank.get(ult[t]['status'], 0): ult[t] = x
        cur = d.get('nextCursor')
        if not cur: break
    # quem foi enviado e ainda não teve retorno não está na tabela do n8n: vem do log da Infobip (guarda cerca de 48 h)
    mapa = {'PENDING': 'PENDENTE', 'DELIVERED': 'ENTREGUE', 'SEEN': 'LIDA'}
    for x in get(os.environ['INFOBIP_BASE_URL'] + f'/whatsapp/2/logs?limit=1000&bulkId={alvo}', {'Authorization': 'App ' + os.environ['INFOBIP_API_KEY']}).get('results', []):
        t = norm(x.get('destination') or x.get('to')); g = mapa.get(x['status']['groupName'], 'FALHOU')
        if x.get('bulkId') == alvo and t and t != TESTE and (t not in ult or rank[g] > rank.get(ult[t]['status'], 0)):
            er = (x.get('error') or {}).get('name') or ''; ult[t] = {'status': g, 'motivo': er if g == 'FALHOU' else '', 'quando': time.strftime('%Y-%m-%d %H:%M', time.localtime(calendar.timegm(time.strptime(x['sentAt'][:19], '%Y-%m-%dT%H:%M:%S')))) if x.get('sentAt') else '', 'custo': float((x.get('price') or {}).get('pricePerMessage') or 0)}
    for t, x in ult.items():
        rec = x['status'] in ('ENTREGUE', 'LIDA'); n['env'] += 1; n['ent'] += rec; n['lid'] += x['status'] == 'LIDA'; n['fal'] += x['status'] == 'FALHOU'; n['custo'] += float(x.get('custo') or 0) if rec else 0
        p = por_tel.get(t)
        if not p: fora += 1; p = {'nome': '', 'email': '', 'numero': t}
        linhas.append([p['nome'], p['email'], t, 'API', 'SIM' if rec else 'SEM CONFIRMAÇÃO' if x['status'] == 'PENDENTE' else 'NÃO', x['status'] + (f" ({x['motivo']})" if x.get('motivo') else ''), br(x['quando']), tema])
else:
    C = os.path.expanduser('~/.config/activecampaign/'); B = open(C + 'base_url').read().strip().rstrip('/'); H = {'Api-Token': open(C + 'api_key').read().strip()}
    cid = sys.argv[sys.argv.index('--campanha') + 1] if '--campanha' in sys.argv else ''
    if not cid:
        cs = [c for c in get(B + '/api/3/campaigns?limit=100&orders[id]=DESC', H)['campaigns'] if c['name'].startswith(f'[{TAG}]') and re.search(rf'\b{cod}\b', c['name'])]
        assert len(cs) == 1, f'{len(cs)} campanhas com {cod}: passe --campanha'; cid = cs[0]['id']
    c = get(f'{B}/api/3/campaigns/{cid}', H)['campaign']; quando = datetime.datetime.fromisoformat(c['sdate']).astimezone(datetime.timezone(datetime.timedelta(hours=-3))).strftime('%Y-%m-%d %H:%M')  # o AC devolve no fuso dele (-06:00)
    def rel(acao):
        out = {}
        for k, o in get(f'{B}/admin/api.php?' + urllib.parse.urlencode({'api_action': acao, 'api_output': 'json', 'campaignid': cid}), H).items():
            if k.isdigit():
                for e in ([o] if o.get('email') else (list((o.get('info') or {}).values()) if isinstance(o.get('info'), dict) else o.get('info') or [])):
                    if e.get('email'): out[e['email'].lower()] = e
        return out
    abriu, clicou, volta = rel('campaign_report_open_list'), rel('campaign_report_link_list'), rel('campaign_report_bounce_list')
    foto = os.path.join(OUT, f'foto-{cod}.csv')  # lista congelada no minuto do envio (quem estava na lista)
    quem = [r['email'] for r in csv.DictReader(open(foto, encoding='utf-8-sig'))] if os.path.exists(foto) else sorted(set(abriu) | set(clicou) | set(volta))
    if not os.path.exists(foto): print('AVISO: sem a foto da lista no envio; saem só quem abriu, clicou ou teve devolução')
    for e in quem:
        p = por_mail.get(e) or {'nome': '', 'email': e, 'numero': ''}; fora += e not in por_mail
        linhas.append([p['nome'], e, p['numero'], 'E-MAIL', 'NÃO' if e in volta else 'SIM', 'DEVOLVIDO' if e in volta else 'CLICOU' if e in clicou else 'ABRIU' if e in abriu else 'ENVIADO, SEM DEVOLUÇÃO', quando, tema])
    n.update(env=int(c.get('send_amt') or 0), fal=int(c.get('hardbounces') or 0) + int(c.get('softbounces') or 0), lid=int(c.get('uniqueopens') or 0), cli=int(c.get('subscriberclicks') or 0)); n['ent'] = n['env'] - n['fal']
os.makedirs(OUT, mode=0o700, exist_ok=True); f = f'{OUT}/{cod}.csv'; linhas.sort(key=lambda l: (l[4] != 'SIM', l[0]))
with open(f, 'w', encoding='utf-8-sig', newline='') as a:
    w = csv.writer(a, delimiter=';'); w.writerow(['NOME', 'E-MAIL', 'NÚMERO', 'CANAL', 'RECEBEU', 'SITUAÇÃO', 'DIA E HORA', 'TEMA DA LIVE']); w.writerows(linhas)
os.chmod(f, 0o600)
print(f'{cod}: {len(linhas)} linhas, {sum(l[4] == "SIM" for l in linhas)} receberam, {fora} fora da aba Leads, números {n} → {f}')
if '--planilha' in sys.argv:
    aba = 'API' if cod.startswith('api') else 'E-MAIL'; alvo_id = ID.get(cod, '')
    L = [i for i, l in enumerate(pl('ler', MENS, f'{aba}!Y1:Y140'), 1) if alvo_id and str(l[0]) == alvo_id]
    assert len(L) == 1, f'{cod} sem linha única (ID {alvo_id or "não cadastrado"}) na aba {aba}: nada gravado'; i = L[0]
    # S (custo da API) é fórmula: nunca gravar por cima
    for c, v in (('I', n['env']), ('J', n['ent']), ('L', n['lid']), ('P', n['fal']), *(() if cod.startswith('api') else (('N', n['cli']),))):
        pl('gravar', MENS, f'{aba}!{c}{i}', [[v]])
    print(f'planilha: {aba} linha {i} atualizada')
