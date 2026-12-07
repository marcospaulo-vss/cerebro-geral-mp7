#!/usr/bin/env python3
"""tipo: script · atualizado: 2026-12-07
VIGIA DE ENVIOS (pedido do Marcos Paulo, 07/12/2026: "tudo que foi agendado, enviado ou cancelado vai para a planilha,
com as métricas de grupo, API e e-mail, custo estimado e custo real").

A cada rodada (launchd, a cada 15 min), para cada projeto de projetos.json:
1. Lê as abas API, GRUPO e E-MAIL da planilha de mensageria. Toda linha com "ID NA FERRAMENTA" é conferida na ferramenta:
   GRUPO → ação do SendFlow; E-MAIL → campanhas do ActiveCampaign; API → bulkId da Infobip (ou agendamento do launchd).
2. Grava na linha: STATUS (AGENDADO / ENVIADO / NÃO ENVIADO com motivo / CANCELADO), enviados, entregues, lidos ou
   abertos, cliques (Switchy ou AC), falhas, CUSTO ESTIMADO (enviados × preço da categoria do template), CUSTO REAL
   (soma do preço no log da Infobip, lido em até 48 h) e CUSTO (R$) = real se houver, senão estimado (o PAINEL soma).
3. Refaz a aba VIGIA: situação das contas do SendFlow, tudo o que achou nas ferramentas (inclusive o que não está na
   planilha) e o resultado de cada conferência.
4. Avisa no WhatsApp (template de alerta, 2976 → 1203) só o urgente: envio que não saiu, conta banida ou deslogada.
   Mesmo aviso no máximo a cada 6 h; das 23h às 7h guarda.

Regras de carga: SendFlow no máximo 25 consultas (100/h, abaixo do limite de 120/h) por rodada, 2,5 s entre elas; para na primeira recusa (403/429).
Métrica de cada ação do SendFlow é lida só em 4 momentos (+40 min, +3 h, +24 h, +72 h). Nunca em laço.
Credenciais só em ~/.config (sendflow, activecampaign, infobip via ambiente, switchy, planilha). Nada de dado de lead.
Uso: python3 -I vigia.py [--projeto ht34] [--sem-aviso] [--seco]"""
import json, os, re, sys, time, glob, plistlib, datetime as dt, urllib.request, urllib.parse, urllib.error

AQUI = os.path.dirname(os.path.abspath(__file__))
CFG = json.load(open(os.path.join(AQUI, 'projetos.json')))
EST_DIR = os.path.expanduser('~/.local/share/vigia'); os.makedirs(EST_DIR, exist_ok=True)
EST_F = os.path.join(EST_DIR, 'estado.json')
EST = json.load(open(EST_F)) if os.path.exists(EST_F) else {}
ARGS = sys.argv[1:]
SECO = '--seco' in ARGS
TZ = dt.timezone(dt.timedelta(hours=-3))
AGORA = dt.datetime.now(TZ)
LOG = []
def log(*a): LOG.append(' '.join(str(x) for x in a)); print(*a)
def cfg(p): return open(os.path.expanduser(p)).read().strip()
def br(t): return t.astimezone(TZ).strftime('%d/%m %H:%M') if t else ''
def iso(s):
    if not s: return None
    try: return dt.datetime.fromisoformat(s.replace('Z', '+00:00'))
    except Exception: return None
def num(s):
    # número do Python vem com ponto decimal (1323.28) e 0 é falso: tratar antes do texto da planilha ("R$ 1.323,28")
    if isinstance(s, bool): return None
    if isinstance(s, (int, float)): return float(s)
    s = str(s or '').strip().replace('R$', '').replace('%', '').strip()
    if not s: return None
    try: return float(s.replace('.', '').replace(',', '.')) if re.fullmatch(r'-?[\d.]+(,\d+)?', s) else float(s)
    except Exception: return None
def pct(a, b): return f'{a / b * 100:.1f}%'.replace('.', ',') if a is not None and b else ''

def http(url, headers=None, body=None, method=None, timeout=90):
    data = json.dumps(body).encode() if body is not None else None
    h = dict(headers or {});
    if data: h.setdefault('Content-Type', 'application/json')
    r = urllib.request.Request(url, data=data, headers=h, method=method or ('POST' if data else 'GET'))
    return json.loads(urllib.request.urlopen(r, timeout=timeout).read() or b'{}')

# ---------- planilha (ponte Apps Script) ----------
PURL, PCH = open(os.path.expanduser('~/.config/planilha/ponte')).read().split()[:2]
def ponte(op, sid, **k):
    p = {'chave': PCH, 'op': op, 'id': sid, **k}
    for t in range(3):
        try:
            r = http(PURL, body=p, timeout=300)
            if r.get('ok'): return r.get('r')
            raise RuntimeError(r.get('erro'))
        except Exception as e:
            if t == 2: raise
            time.sleep(5)
def ler(sid, rng): return ponte('ler', sid, intervalo=rng) or []
def grava_lote(sid, dados):
    """Grava célula a célula agrupando, por aba e coluna, as linhas seguidas num só intervalo (a ponte só tem 'gravar')."""
    if SECO: json.dump(dados, open(os.path.join(EST_DIR, 'seco.json'), 'a'), ensure_ascii=False); open(os.path.join(EST_DIR, 'seco.json'), 'a').write('\n')
    if not dados or SECO: return
    cel = {}
    for d in dados:
        m = re.match(r"(.+)!([A-Z]+)(\d+)(?::([A-Z]+)(\d+))?$", d['range'])
        aba, c0, r0 = m[1], m[2], int(m[3])
        for i, linha in enumerate(d['values']):
            for j, v in enumerate(linha): cel[(aba, cidx(c0) + j, r0 + i)] = v
    for (aba, c) in sorted({(a, c) for a, c, _ in cel}):
        rows = sorted(r for a, cc, r in cel if a == aba and cc == c); i = 0
        while i < len(rows):
            j = i
            while j + 1 < len(rows) and rows[j + 1] == rows[j] + 1: j += 1
            ponte('gravar', sid, intervalo=f"{aba}!{col(c)}{rows[i]}:{col(c)}{rows[j]}",
                  valores=[[cel[(aba, c, r)]] for r in rows[i:j + 1]])
            i = j + 1
def cidx(s):
    n = 0
    for ch in s: n = n * 26 + ord(ch) - 64
    return n - 1
def col(n):
    s = ''
    while n >= 0: s = chr(65 + n % 26) + s; n = n // 26 - 1
    return s

# ---------- SendFlow ----------
SF_K = cfg('~/.config/sendflow/api_key'); SF_H = {'Authorization': 'Bearer ' + SF_K, 'User-Agent': 'curl/8.7.1', 'Accept': '*/*'}
SF = {'chamadas': 0, 'parado': False}
def sf(path):
    if SF['parado'] or SF['chamadas'] >= 25: return 'sem-cota'
    if SF['chamadas']: time.sleep(2.5)
    SF['chamadas'] += 1
    try: return http('https://sendflow.pro/sendapi' + path, SF_H)
    except urllib.error.HTTPError as e:
        if e.code == 404: return 'nao-existe'
        if e.code in (403, 429): SF['parado'] = True; log('SendFlow recusou (limite); paro nesta rodada'); return 'sem-cota'
        return 'erro %d' % e.code
    except Exception as e: return 'erro ' + str(e)[:80]

# ---------- ActiveCampaign ----------
AC_U = cfg('~/.config/activecampaign/base_url').rstrip('/'); AC_K = cfg('~/.config/activecampaign/api_key')
def ac_campanhas(tag):
    out = {}
    for off in (0, 100, 200):
        d = http(f'{AC_U}/api/3/campaigns?limit=100&offset={off}&orders[cdate]=DESC', {'Api-Token': AC_K}).get('campaigns', [])
        for c in d:
            if tag in (c.get('name') or ''): out[str(c['id'])] = c
        if len(d) < 100: break
    return out

# ---------- Infobip ----------
IB_B, IB_K = os.environ.get('INFOBIP_BASE_URL'), os.environ.get('INFOBIP_API_KEY')
IB_H = {'Authorization': 'App ' + (IB_K or ''), 'Accept': 'application/json'}
PRECO = {'UTILITY': 0.08, 'MARKETING': 0.47, 'AUTHENTICATION': 0.08}
def ib_templates(rem):
    try: return {t['name']: t.get('category') for t in http(f'{IB_B}/whatsapp/2/senders/{rem}/templates', IB_H).get('templates', [])}
    except Exception as e: log('Infobip templates:', e); return {}
def ib_bulk(bulk, ini):
    """Lê o envio inteiro no log (até 48 h), em janelas de tempo, porque cada consulta devolve no máximo 1.000."""
    F = '%Y-%m-%dT%H:%M:%S.000+0000'; t = ini.astimezone(dt.timezone.utc).replace(tzinfo=None); fim = t + dt.timedelta(hours=3)
    w = dt.timedelta(seconds=30); vis = {}
    while t < fim:
        q = urllib.parse.urlencode({'bulkId': bulk, 'sentSince': t.strftime(F), 'sentUntil': (t + w).strftime(F), 'limit': 1000})
        r = http(f'{IB_B}/whatsapp/2/logs?{q}', IB_H).get('results', [])
        if len(r) >= 1000 and w > dt.timedelta(seconds=1): w = w / 2; continue
        for x in r:
            if x.get('bulkId') == bulk: vis[x['messageId']] = x
        t += w
        if len(r) < 300: w = min(w * 2, dt.timedelta(minutes=10))
    if not vis: return None
    st = {}
    for x in vis.values(): g = x['status']['groupName']; st[g] = st.get(g, 0) + 1
    custo = sum(float((x.get('price') or {}).get('pricePerMessage') or 0) for x in vis.values())
    return {'total': len(vis), 'entregues': st.get('DELIVERED', 0), 'pendentes': st.get('PENDING', 0),
            'falhas': st.get('REJECTED', 0) + st.get('UNDELIVERABLE', 0) + st.get('EXPIRED', 0), 'custo': round(custo, 2)}
def alerta(titulo, detalhe):
    if '--sem-aviso' in ARGS or SECO: log('AVISO (não enviado):', titulo); return
    try:
        de, para = cfg('~/.config/infobip/remetente_2976'), cfg('~/.config/infobip/teste_1203')
        http(f'{IB_B}/whatsapp/1/message/template', {**IB_H, 'Content-Type': 'application/json'}, {'bulkId': 'vigia-envios-alerta', 'messages': [
            {'from': de, 'to': para, 'content': {'templateName': 'pb_2026_11_alerta_u1', 'language': 'pt_BR',
             'templateData': {'body': {'placeholders': [titulo[:200], re.sub(r'\s+', ' ', detalhe)[:700]]}}}}]})
        log('AVISO enviado:', titulo)
    except Exception as e: log('AVISO falhou:', e)

# ---------- Switchy ----------
def switchy(dominios):
    k = cfg('~/.config/switchy/api_key'); out = {}
    for d in dominios:
        try:
            r = http('https://graphql.switchy.io/v1/graphql', {'Api-Authorization': k},
                     {'query': '{links(where:{domain:{_eq:"%s"}},limit:10000){id clicks}}' % d})
            out.update({l['id']: l['clicks'] for l in r['data']['links']})
        except Exception as e: log('Switchy:', e)
    return out
def cliques_do_link(link, sw):
    slug = str(link or '').strip().rstrip('/').rsplit('/', 1)[-1]
    if not slug: return None
    if 'NN' in slug or '<' in slug:
        rx = re.compile('^' + re.escape(slug).replace('NN', r'\d\d').replace(re.escape('<assunto>'), '.+') + '$')
        v = [c for s, c in sw.items() if rx.match(s)]
        return sum(v) if v else None
    return sw.get(slug)

# ---------- colunas ----------
SIN = {'status': ['STATUS'], 'env': ['ENVIADOS'], 'ent': ['ENTREGUES'], 'pent': ['% ENTREGA'], 'lid': ['LIDOS', 'ABERTOS'],
       'plid': ['% LIDOS', '% ABERTURA'], 'cli': ['CLIQUES'], 'pcli': ['% CLIQUE'], 'fal': ['FALHAS'], 'pfal': ['% FALHAS'],
       'custo': ['CUSTO (R$)'], 'id': ['ID NA FERRAMENTA'], 'cest': ['CUSTO ESTIMADO (R$)'], 'creal': ['CUSTO REAL (R$)'],
       'vig': ['VIGIA'], 'link': ['LINK'], 'data': ['DATA'], 'hora': ['HORÁRIO'], 'peca': ['PEÇA / CAMPANHA'],
       'pub': ['PÚBLICO / LISTA'], 'fmt': ['FORMATO / CONTA', 'TIPO DE FLUXO'], 'codlista': ['CÓDIGO DA LISTA']}
NOVAS = ['ID NA FERRAMENTA', 'CUSTO ESTIMADO (R$)', 'CUSTO REAL (R$)', 'VIGIA']
def mapa_colunas(sid, aba):
    topo = ler(sid, f"'{aba}'!A1:AZ12")
    hi = next((i for i, l in enumerate(topo) if 'STATUS' in l and 'ENVIADOS' in l), None)
    if hi is None: return None, None
    cab = list(topo[hi]); faltam = [n for n in NOVAS if n not in cab]
    if faltam:
        ult = max(i for i, c in enumerate(cab) if str(c).strip())
        ini = ult + 1
        grava_lote(sid, [{'range': f"'{aba}'!{col(ini)}{hi + 1}:{col(ini + len(faltam) - 1)}{hi + 1}", 'values': [faltam]}])
        cab = cab[:ini] + faltam + cab[ini + len(faltam):]
        log(aba, 'colunas novas:', faltam)
    m = {}
    for k, ns in SIN.items():
        for n in ns:
            if n in cab: m[k] = cab.index(n); break
    return hi + 1, m

def quando_linha(r, m):
    d, h = str(r[m['data']] if 'data' in m and m['data'] < len(r) else ''), str(r[m['hora']] if 'hora' in m and m['hora'] < len(r) else '')
    dm = re.search(r'(\d\d)/(\d\d)/(\d{4})', d); hm = re.search(r'(\d\d):(\d\d)', h)
    if not dm: return None
    return dt.datetime(int(dm[3]), int(dm[2]), int(dm[1]), int(hm[1]) if hm else 12, int(hm[2]) if hm else 0, tzinfo=TZ)

# ---------- conferência por canal ----------
def momento_devido(chave, base, marcos):
    """True se já passou um marco (minutos depois de base) que ainda não foi lido."""
    if not base: return True
    feitos = EST.setdefault('marcos', {}).setdefault(chave, [])
    passado = (AGORA - base).total_seconds() / 60
    for mk in marcos:
        if passado >= mk and mk not in feitos: return mk
    return None

def marca_feitos(chave, base, marcos):
    passado = (AGORA - base).total_seconds() / 60 if base else 1e9
    f = EST.setdefault('marcos', {}).setdefault(chave, [])
    f += [m for m in marcos if passado >= m and m not in f]

def confere_grupo(ids, p):
    tot = {'env': 0, 'ent': 0, 'lid': 0}; status = set(); erros = []; agendado = None; conta = set()
    for a in ids:
        c = EST.setdefault('sf', {}).setdefault(a, {})
        if c.get('final') == 'erro': status.add('NÃO ENVIADO'); erros.append(c.get('erro', '')); continue
        if c.get('final') == 'cancelado': status.add('CANCELADO'); continue
        sched = iso(c.get('scheduledTo'))
        precisa_status = not c.get('processed') and (not c.get('lido_em') or (sched and AGORA > sched + dt.timedelta(minutes=10)) or
                                                    (AGORA - iso(c['lido_em'])).total_seconds() > 3 * 3600)
        if precisa_status:
            r = sf('/actions/' + a)
            if r == 'nao-existe': c.update(final='cancelado'); status.add('CANCELADO'); continue
            if isinstance(r, dict):
                c.update(scheduledTo=r.get('scheduledTo'), processed=r.get('processed'), success=r.get('success'),
                         erro=((r.get('error') or {}).get('message') or ''), conta=r.get('accountId'), release=r.get('releaseId'),
                         lido_em=AGORA.isoformat())
                if r.get('processed') and r.get('success') is False: c['final'] = 'erro'
        sched = iso(c.get('scheduledTo')); conta.add(c.get('conta'))
        if c.get('final') == 'erro': status.add('NÃO ENVIADO'); erros.append(c.get('erro', '')); continue
        if not c.get('processed'):
            status.add('AGENDADO'); agendado = min(filter(None, [agendado, sched])) if sched else agendado; continue
        mk = momento_devido('sf:' + a, sched, [40, 180, 1440, 4320])
        if mk is not None or 'm' not in c:
            r = sf(f'/actions/{a}/message-metrics')
            if isinstance(r, dict) and 'totals' in r:
                c['m'] = r['totals']; c['m_em'] = AGORA.isoformat()
                marca_feitos('sf:' + a, sched, [40, 180, 1440, 4320])
        m = c.get('m') or {}
        status.add('ENVIADO')
        tot['env'] += m.get('recipients', 0); tot['ent'] += m.get('delivered', 0); tot['lid'] += m.get('read', 0)
    if 'ENVIADO' in status and 'NÃO ENVIADO' in status: st = 'ENVIADO EM PARTE'
    elif 'ENVIADO' in status: st = 'ENVIADO'
    elif 'NÃO ENVIADO' in status: st = 'NÃO ENVIADO'
    elif 'AGENDADO' in status: st = 'AGENDADO'
    elif 'CANCELADO' in status: st = 'CANCELADO'
    else: st = ''
    return {'status': st, 'agendado': agendado, 'erro': '; '.join(sorted(set(e for e in erros if e))), **tot}

def confere_email(ids, acs):
    cs = [acs.get(i) for i in ids]; cs = [c for c in cs if c]
    if not cs: return None
    stt = {str(c.get('status')) for c in cs}
    n = lambda k, l: sum(int(c.get(k) or 0) for c in l)
    env = [c for c in cs if str(c.get('status')) in ('2', '5')]
    if env: st = 'ENVIADO' if stt <= {'5'} else ('ENVIANDO' if '2' in stt else 'ENVIADO EM PARTE')
    elif '1' in stt: st = 'AGENDADO'
    elif stt & {'3', '4'}: st = 'CANCELADO'
    else: st = 'RASCUNHO (não agendado)'
    s = n('send_amt', env); b = n('hardbounces', env) + n('softbounces', env)
    ag = min((iso(c.get('sdate')) for c in cs if str(c.get('status')) == '1' and c.get('sdate')), default=None)
    return {'status': st, 'env': s, 'ent': s - b, 'lid': n('uniqueopens', env), 'cli': n('uniquelinkclicks', env), 'fal': b,
            'agendado': ag, 'descad': n('unsubscribes', env), 'qtd': len(env), 'total': len(cs)}

def agenda_launchd(prefixo, bulk):
    """Procura o agendamento do disparo no launchd (com.mp7.<prefixo>...-enviar) que gera esse bulkId."""
    for f in glob.glob(os.path.expanduser(f'~/Library/LaunchAgents/{prefixo}*enviar*.plist')):
        try: d = plistlib.load(open(f, 'rb'))
        except Exception:
            txt = open(f).read(); d = {'Label': re.search(r'<key>Label</key><string>([^<]+)', txt)[1], '_txt': txt}
        dia = re.search(r'-d(\d)-enviar', d.get('Label', ''))
        if dia and bulk.endswith('-d' + dia[1]):
            txt = d.get('_txt') or open(f).read()
            g = lambda k: int(re.search(rf'<key>{k}</key><integer>(\d+)', txt)[1])
            try: return dt.datetime(AGORA.year, g('Month'), g('Day'), g('Hour'), g('Minute'), tzinfo=TZ)
            except Exception: return None
    return None

def confere_api(bulk, p, linha_quando, tpls, texto_linha):
    c = EST.setdefault('ib', {}).setdefault(bulk, {})
    # aceitos: registro local do script de envio
    for f in glob.glob(os.path.expanduser('~/.local/share/*/*envio*.jsonl')):
        for l in open(f):
            if f'"{bulk}"' in l:
                try: j = json.loads(l); c['aceitos'] = j.get('aceitos'); c['template'] = j.get('template') or c.get('template'); c['quando'] = j.get('quando')
                except Exception: pass
    cat = None
    for nome, ct in tpls.items():
        if nome and (nome == c.get('template') or nome in texto_linha): cat = ct; c['template'] = c.get('template') or nome
    if c.get('template') in tpls: cat = tpls[c['template']]
    c['categoria'] = cat or c.get('categoria')
    ini = None
    if c.get('quando'):
        mq = re.match(r'(\d\d)/(\d\d) (\d\d):(\d\d)', c['quando'])
        if mq: ini = dt.datetime(AGORA.year, int(mq[2]), int(mq[1]), int(mq[3]), int(mq[4]), tzinfo=TZ)
    ag = agenda_launchd(p['launchd_prefixo'], bulk)
    if not c.get('aceitos'):
        if ag and ag > AGORA: return {'status': 'AGENDADO', 'agendado': ag, 'categoria': c['categoria']}
        if ag and AGORA > ag + dt.timedelta(minutes=30):
            return {'status': 'NÃO ENVIADO', 'erro': f'o agendamento de {br(ag)} não registrou envio', 'categoria': c['categoria']}
        return None
    base = (ini or linha_quando or AGORA) - dt.timedelta(minutes=3)
    idade_h = (AGORA - base).total_seconds() / 3600
    mk = momento_devido('ib:' + bulk, base, [60, 1200, 2640])
    if idade_h < 47.5 and (mk is not None or 'log' not in c):
        try:
            r = ib_bulk(bulk, base)
            if r: c['log'] = r; c['log_em'] = AGORA.isoformat()
            marca_feitos('ib:' + bulk, base, [60, 1200, 2640])
        except Exception as e: log('Infobip log', bulk, e)
    lg = c.get('log') or {}
    return {'status': 'ENVIADO', 'env': c['aceitos'], 'ent': lg.get('entregues'), 'fal': lg.get('falhas'),
            'custo_real': lg.get('custo'), 'categoria': c['categoria'], 'log_em': c.get('log_em'), 'log_total': lg.get('total')}

# ---------- rodada por projeto ----------
def projeto(chave, p):
    sid = p['planilha']; log(f'== {chave} · {p["nome"]}')
    sw = switchy(p.get('dominios_links', []))
    acs = ac_campanhas(p['ac_tag']) if p.get('ac_tag') else {}
    tpls = ib_templates(cfg('~/.config/infobip/' + p['infobip_remetente'])) if p.get('infobip_remetente') and IB_B else {}
    vistos = []; dados = []; alertas = []; links_vistos = set()
    for aba, canal in p['abas'].items():
        hi, m = mapa_colunas(sid, aba)
        if not m or 'id' not in m: log(aba, 'sem cabeçalho'); continue
        linhas = ler(sid, f"'{aba}'!A{hi + 1}:{col(max(m.values()))}{hi + 400}")
        for i, r in enumerate(linhas):
            r = list(r) + [''] * (max(m.values()) + 1 - len(r)); n = hi + 1 + i
            idt = str(r[m['id']]).strip()
            if canal == 'email' and not idt and 'codlista' in m:
                mm = re.search(r'AC (\d+)[–-](\d+)', str(r[m['codlista']]))
                if mm: idt = f'AC {mm[1]}-{mm[2]}'
            if not idt: continue
            q = quando_linha(r, m); out = {}; info = None
            if canal == 'grupo':
                info = confere_grupo([x.strip() for x in re.split(r'[,; ]+', idt) if x.strip()], p)
                if info['status'] in ('ENVIADO', 'ENVIADO EM PARTE'):
                    out.update(env=info['env'], ent=info['ent'], pent=pct(info['ent'], info['env']), lid=info['lid'], plid=pct(info['lid'], info['ent']))
                out.update(cest=0, custo=0)
            elif canal == 'email':
                mm = re.findall(r'(\d+)\s*[-–]\s*(\d+)|(\d+)', idt.replace('AC', ''))
                ids = []
                for a, b, c1 in mm: ids += [str(x) for x in range(int(a), int(b) + 1)] if a else [c1]
                info = confere_email(ids, acs)
                if info and info['status'].startswith('RASCUNHO') and q and AGORA > q + dt.timedelta(minutes=30):
                    info.update(status='NÃO ENVIADO', erro='a campanha ficou em rascunho no ActiveCampaign e não foi agendada')
                if info and info['env']:
                    out.update(env=info['env'], ent=info['ent'], pent=pct(info['ent'], info['env']), lid=info['lid'], plid=pct(info['lid'], info['ent']),
                               cli=info['cli'], pcli=pct(info['cli'], info['ent']), fal=info['fal'], pfal=pct(info['fal'], info['env']))
                out.update(cest=0, custo=0)
            elif canal == 'api':
                info = confere_api(idt, p, q, tpls, ' '.join(map(str, r)))
                if info:
                    preco = PRECO.get(info.get('categoria') or '', None)
                    pub = num(re.findall(r'[\d.]{4,}', str(r[m['pub']]))[-1]) if 'pub' in m and re.findall(r'[\d.]{4,}', str(r[m['pub']])) else None
                    base_est = info.get('env') or pub
                    if preco is not None and base_est: out['cest'] = round(base_est * preco, 2)
                    if info.get('env'): out.update(env=info['env'])
                    if info.get('ent') is not None:
                        out.update(ent=info['ent'], pent=pct(info['ent'], info['env']), fal=info['fal'], pfal=pct(info['fal'], info.get('log_total') or info['env']))
                    if info.get('custo_real') is not None: out['creal'] = info['custo_real']
                    out['custo'] = out.get('creal', out.get('cest', ''))
                    # log expirado sem custo real: mantém o custo que já estava (estimativa melhor, feita à mão com a taxa real)
                    if 'creal' not in out and info.get('env') and num(r[m['custo']]) and not info.get('log_em') and q and (AGORA - q).total_seconds() > 47 * 3600:
                        out['custo'] = num(r[m['custo']])
            if not info or not info.get('status'): continue
            # cliques pelo link (grupo e API: Switchy)
            lk = str(r[m['link']]).strip().rstrip('/') if 'link' in m else ''
            if canal in ('grupo', 'api') and lk and (aba, lk) not in links_vistos:
                links_vistos.add((aba, lk))   # link repetido: cliques só na primeira linha, para o PAINEL não somar duas vezes
                ck = cliques_do_link(r[m['link']], sw)
                if ck is not None:
                    out['cli'] = ck; base_ck = out.get('ent') or num(r[m['ent']]) if 'ent' in m else None
                    out['pcli'] = pct(ck, base_ck) if base_ck else ''
            st = info['status']
            if st == 'AGENDADO' and info.get('agendado'): st = f'AGENDADO'
            out['status'] = st
            nota = [f'conferido {br(AGORA)}']
            if info.get('agendado') and st == 'AGENDADO': nota.append(f'agendado para {br(info["agendado"])}')
            if info.get('erro'): nota.append('motivo: ' + info['erro'])
            if canal == 'api':
                if info.get('categoria'): nota.append(f"template {info['categoria']} (R$ {PRECO.get(info['categoria'], 0):.2f})".replace('.', ','))
                if info.get('log_em'): nota.append(f"custo real do log da Infobip lido {br(iso(info['log_em']))}")
                elif info.get('env'): nota.append('custo real ainda não lido')
            if canal == 'email' and info.get('qtd') is not None: nota.append(f"{info['qtd']} de {info['total']} campanhas enviadas, {info.get('descad', 0)} descadastros")
            out['vig'] = ' · '.join(nota)
            # grava só o que mudou
            for k, v in out.items():
                if k not in m: continue
                atual = str(r[m[k]]).strip(); novo = v if v is not None else ''
                na, nn = num(atual), num(novo)
                igual = atual == str(novo) or (na is not None and nn is not None and abs(na - nn) < (0.15 if k.startswith('p') else 0.005))
                if k == 'vig': igual = False
                if not igual: dados.append({'range': f"'{aba}'!{col(m[k])}{n}", 'values': [[novo]]})
            pub = str(r[m['pub']])[:60] if 'pub' in m else ''
            vistos.append([canal.upper(), aba, n, str(r[m['peca']])[:80] if 'peca' in m else '', pub, br(q) if q else '', out['status'],
                           out.get('env', ''), out.get('ent', ''), out.get('lid', ''), out.get('cli', ''), out.get('fal', ''),
                           out.get('cest', ''), out.get('creal', ''), info.get('erro', ''), idt[:60]])
            # alerta: envio que não saiu (uma vez por linha)
            if out['status'] in ('NÃO ENVIADO', 'ENVIADO EM PARTE'):
                alertas.append((f'nao:{aba}:{n}:{idt[:40]}', f'Um envio do {p["curto"]} não saiu: {aba} linha {n}',
                                f'{str(r[m["peca"]])[:90] if "peca" in m else ""} para {pub}. Motivo: {info.get("erro") or "sem confirmação de envio"}. '
                                'Efeito: esse público ficou sem a mensagem. O que fazer: me chame aqui no Claude para reenviar ou trocar o número.'))
    grava_lote(sid, dados); log(f'{len(dados)} células atualizadas')
    return vistos, alertas

def contas_sendflow():
    try: d = http('https://sendflow.pro/sendapi/accounts', SF_H); SF['chamadas'] += 1
    except Exception as e: log('contas SendFlow:', e); return []
    it = d if isinstance(d, list) else d.get('items') or d.get('accounts') or []
    out = []
    for a in it:
        if a.get('type') != 'whatsapp': continue
        sus = (a.get('whatsappSuspension') or {}).get('suspended')
        st = 'BANIDO' if sus else ('CONECTADO' if a.get('status') == 'connected' and a.get('isAuthenticated') else 'DESCONECTADO')
        out.append({'nome': a.get('name'), 'id': a.get('id'), 'st': st, 'motivo': a.get('lastDisconnectReason') or '',
                    'quando': br(dt.datetime.fromtimestamp(a['lastDisconnectTime'] / 1000, TZ)) if a.get('lastDisconnectTime') else ''})
    return out

def aba_vigia(sid, p, vistos, contas, usadas):
    if not any(a['nome'] == 'VIGIA' for a in ponte('abas', sid)) and not SECO:
        ponte('copiar_aba', sid, origem=sid, aba='LEIA-ME', nome='VIGIA'); ponte('limpar', sid, intervalo='VIGIA!A1:Z500')
    linhas = [[f'👁 VIGIA DE ENVIOS · {p["nome"]}'] + [''] * 15,
              [f'Atualizado sozinho a cada 15 min. Última conferência: {br(AGORA)}. Grupo: SendFlow · E-mail: ActiveCampaign · API: Infobip (custo real do log, lido em até 48 h) · Cliques: Switchy.'] + [''] * 15,
              # sinal de vida (fórmula: nomes em inglês e ponto e vírgula, testado pela ponte): a planilha recalcula AGORA() a cada minuto; se o vigia parar (Mac desligado, erro), vira vermelho sozinho
              [f'=IF(NOW()-DATE({AGORA:%Y};{AGORA.month};{AGORA.day})-TIME({AGORA.hour};{AGORA.minute};0)>40/1440;'
               f'"🔴 VIGIA PARADO desde {br(AGORA)}: a planilha não está sendo conferida. Ligue o Mac ou me chame no Claude.";'
               f'"🟢 VIGIA NO AR · última conferência {br(AGORA)}")'] + [''] * 15,
              ['CONTAS DO SENDFLOW', 'SITUAÇÃO', 'DESDE', 'MOTIVO', 'USADA NESTE PROJETO'] + [''] * 11]
    for c in sorted(contas, key=lambda x: (x['st'] == 'CONECTADO', x['nome'])):
        linhas.append([c['nome'], c['st'], c['quando'] if c['st'] != 'CONECTADO' else '', c['motivo'] if c['st'] != 'CONECTADO' else '',
                       'SIM' if c['id'] in usadas else ''] + [''] * 11)
    linhas += [[''] * 16, ['CANAL', 'ABA', 'LINHA', 'PEÇA', 'PÚBLICO', 'DATA', 'STATUS', 'ENVIADOS', 'ENTREGUES', 'LIDOS / ABERTOS',
                           'CLIQUES', 'FALHAS', 'CUSTO ESTIMADO (R$)', 'CUSTO REAL (R$)', 'MOTIVO', 'ID NA FERRAMENTA']]
    ordem = {'NÃO ENVIADO': 0, 'ENVIADO EM PARTE': 1, 'AGENDADO': 2}
    linhas += sorted(vistos, key=lambda v: (ordem.get(v[6], 3), v[1], v[2]))
    if SECO: return
    ponte('limpar', sid, intervalo='VIGIA!A1:P2000')
    ponte('gravar', sid, intervalo=f'VIGIA!A1:P{len(linhas)}', valores=[[('' if v is None else v) for v in l] for l in linhas])

def avisos(alertas):
    vis = EST.setdefault('avisos', {}); hora = AGORA.hour; fila = EST.setdefault('fila_avisos', [])
    for k, t, d in alertas:
        if k in vis: continue
        vis[k] = AGORA.isoformat()
        if EST.get('primeira_rodada_feita'): fila.append([t, d])
    if fila and 7 <= hora < 23:
        if len(fila) > 3:
            alerta(f'{len(fila)} problemas de envio para ver', ' | '.join(t for t, _ in fila)[:650] + '. O que fazer: abra a aba VIGIA da planilha ou me chame aqui no Claude.')
        else:
            for t, d in fila: alerta(t, d)
        EST['fila_avisos'] = []

def main():
    trava = os.path.join(EST_DIR, 'rodando')
    if os.path.exists(trava) and time.time() - os.path.getmtime(trava) < 1800: print('já rodando'); return
    open(trava, 'w').write(str(os.getpid()))
    try:
        so = ARGS[ARGS.index('--projeto') + 1] if '--projeto' in ARGS else None
        contas = contas_sendflow(); alertas = []
        ant = EST.setdefault('contas', {})
        for c in contas:
            if c['st'] != 'CONECTADO' and ant.get(c['id']) == 'CONECTADO':
                alertas.append((f"conta:{c['id']}:{c['st']}:{c['quando']}", f"O número {c['nome']} do SendFlow está {c['st'].lower()}",
                                f"Desde {c['quando']} ({c['motivo'] or 'sem motivo informado'}). Efeito: os envios de grupo agendados nesse número não saem. "
                                'O que fazer: reconectar o número no SendFlow (ou trocar o número das próximas ações) e me chamar aqui no Claude.'))
            ant[c['id']] = c['st']
        for k, p in CFG.items():
            if so and k != so: continue
            try:
                vistos, al = projeto(k, p); alertas += al
                usadas = {EST['sf'][a].get('conta') for a in EST.get('sf', {}) if EST['sf'][a].get('conta')}
                aba_vigia(p['planilha'], p, vistos, contas, usadas)
            except Exception as e:
                log('ERRO no projeto', k, repr(e))
                alertas.append((f'erro:{k}:{AGORA:%Y%m%d%H}', f'O vigia de envios parou no {p["curto"]}', f'Erro: {str(e)[:200]}. Efeito: a planilha desse projeto não foi atualizada nesta rodada. O que fazer: me chame aqui no Claude.'))
        avisos(alertas)
        EST['primeira_rodada_feita'] = True; EST['ultima'] = AGORA.isoformat(); EST['sf_chamadas_ultima'] = SF['chamadas']
        if not SECO: json.dump(EST, open(EST_F, 'w'), ensure_ascii=False, indent=1)
        open(os.path.join(EST_DIR, 'ultima_rodada.log'), 'w').write('\n'.join(LOG))
    finally:
        os.remove(trava)

if __name__ == '__main__':
    main()
