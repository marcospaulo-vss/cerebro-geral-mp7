#!/usr/bin/env python3
"""[jrp-07-2026-12] Monta LEADS 360, MATRIZ e RESUMO da Jornada (ALP), no modelo do Seminário 07/12 da Dra. Elaine.
Só lê (planilha de leads, SendFlow, ManyChat, AC) e grava na planilha LEADS 360. Não envia mensagem.
Chaves e o número de teste ficam em ~/.config (nunca no repo). Dados de lead não vão para arquivo: só para a planilha.
uso: consolida.py [--sem-sendflow]   (--sem-sendflow reaproveita a última exportação do grupo, para poupar a cota)
"""
import csv, io, json, os, re, subprocess, sys, time, urllib.parse, urllib.request
from datetime import datetime, timedelta, timezone

LEADS = '1A54PN3_uyKF0oiu7ykxfoJEx04lFH90FeuQZCFvnXXo'   # backup da /ak1/ (do Luis): só leitura
DEST = '1sueGzUVii_-Z_IB6d_eJhqGAjYOUWenXvLP4kyG0nog'    # LEADS 360 da Jornada
RELEASE = 'si6SBdiSe3eveUb72fyi'                         # SendFlow [JRP] Dezembro
TAG = 'jrp-07-2026-12'
CAMPO_PHONE = 14492645
TAGS = {'[jrp-07-2026-12] lead': 'lead', '[jrp-07-2026-12] quer-o-link': 'link', '[jrp-07-2026-12] clicou-grupo': 'grupo',
        '[jrp-07-2026-12] entrar-depois': 'depois', '[jrp-07-2026-12] clicou-formulario': 'ebook', '[jrp-07-2026-12] saiu': 'saiu'}
# código do disparo -> campanha do AC (email-00 é a automação 13 de onboarding, pela lista 6)
EMAILS = {'email-01': 103, 'email-02': 104, 'email-03': 105, 'email-04': 106}
AQUI = os.path.dirname(os.path.abspath(__file__))
PONTE = os.path.normpath(os.path.join(AQUI, '../../../../../../../automacao/planilha-local/planilha.py'))
CACHE = os.environ.get('JRP_CACHE', '/tmp/jrp-07-2026-12'); os.makedirs(CACHE, exist_ok=True)
cfg = lambda f: open(os.path.expanduser('~/.config/' + f)).read().strip()
TESTE = cfg('infobip/teste_1203')


def ponte(*a):
    r = subprocess.run([sys.executable, PONTE, *a], capture_output=True, text=True)
    j = json.loads(r.stdout or '{}')
    if not j.get('ok'): raise SystemExit(f'ponte {a[0]}: {r.stdout[:300]} {r.stderr[:300]}')
    return j.get('r')


def http(url, headers=None, data=None, timeout=60):
    req = urllib.request.Request(url, headers={'User-Agent': 'mp7-cli/1.0', **(headers or {})}, data=data)
    try:
        with urllib.request.urlopen(req, timeout=timeout) as r: return json.loads(r.read() or b'{}')
    except urllib.error.HTTPError as e:
        raise SystemExit(f'HTTP {e.code} {url[:60]}: {e.read()[:300]!r}')


def norm(t):
    t = re.sub(r'\D', '', str(t or '')).lstrip('0')
    if len(t) in (10, 11): t = '55' + t
    if len(t) == 12 and t.startswith('55') and t[4] in '6789': t = t[:4] + '9' + t[4:]
    return t if len(t) == 13 and t.startswith('55') and t[4] == '9' else ''


mail = lambda e: str(e or '').strip().lower()
agora = (datetime.now(timezone.utc) - timedelta(hours=3)).strftime('%Y-%m-%d %H:%M')

# 1. leads (aba Geral: A data, B nome, C e-mail, D telefone, E faixa, F MQL, G utm_source, H campanha, I adset, J ad, K content, L página)
P, porMail, pessoas = {}, {}, []
for v in ponte('ler', LEADS, "'Geral'!A1:N5000"):
    v = (list(v) + [''] * 14)[:14]
    if not any(v): continue
    tel, em = norm(v[3]), mail(v[2])
    p = (tel and P.get(tel)) or (em and porMail.get(em))
    if not p:
        k = tel or em
        if not k: continue
        p = dict(k=k, nome=str(v[1]).strip(), tel=tel, em=em, data=v[0], origem=v[6], mql=str(v[5]).strip().lower(),
                 faixa=v[4], camp=v[7], cont=v[10], pag=v[11], letra={})
        pessoas.append(p)
    if tel: P.setdefault(tel, p)
    if em: porMail.setdefault(em, p)
print(len(pessoas), 'pessoas')

# 2. grupo (SendFlow: exportação dos participantes, sem admins, com quem saiu)
arq = os.path.join(CACHE, 'grupo.csv')
if '--sem-sendflow' not in sys.argv or not os.path.exists(arq):
    j = http('https://sendflow.pro/sendapi/actions/export-leads', {'Authorization': 'Bearer ' + cfg('sendflow/api_key_alp'), 'Content-Type': 'application/json'},
             json.dumps({'releaseId': RELEASE, 'excludeAdmins': True, 'includeLeft': True, 'timeout': 180000}).encode(), timeout=200)
    if not j.get('success'): raise SystemExit('SendFlow: ' + json.dumps(j)[:300])
    open(arq, 'wb').write(urllib.request.urlopen(j['url'], timeout=60).read())
G = {}
for x in csv.DictReader(io.StringIO(open(arq, encoding='utf-8-sig').read()), delimiter=';'):
    t = norm(x.get('Número'))
    if not t: continue
    s = str(x.get('Saiu') or '').strip().lower()
    saiu = bool(s) and s not in ('não', 'nao', 'false', '0')
    if t not in G or G[t]['ev'] == 'SAIU': G[t] = {'ev': 'SAIU' if saiu else 'DENTRO', 'grupo': x.get('Grupo', '')}

# 3. ManyChat: tags de cada lead, pelo campo phone que o Make grava
MC = {'Authorization': 'Bearer ' + cfg('manychat/api_key_alp')}
def mc(t):
    try: d = http(f'https://api.manychat.com/fb/subscriber/findByCustomField?field_id={CAMPO_PHONE}&field_value={t}', MC).get('data') or []
    except Exception: return None
    return d[0] if d else None
for p in pessoas:
    s = mc(p['tel']) if p['tel'] else None
    p['mc'] = {TAGS[t['name']] for t in s.get('tags', []) if t.get('name') in TAGS} if s else None
    time.sleep(0.12)

# 4. ActiveCampaign: lista 6 (onboarding) e aberturas/cliques das campanhas
ACU, ACK = cfg('activecampaign/api_url_alp'), cfg('activecampaign/api_key_alp'); AH = {'Api-Token': ACK}
lista = {}
for st in (1, 2):
    off = 0
    while True:
        j = http(f'{ACU}/api/3/contacts?listid=6&status={st}&limit=100&offset={off}', AH)
        for c in j.get('contacts', []): lista[mail(c['email'])] = 'ENVIADO' if st == 1 else 'DESCADASTROU'
        off += 100
        if off >= int(j['meta']['total']): break
def v1(acao, **q):
    q.update(api_action=acao, api_output='json')
    try: return http(f'{ACU}/admin/api.php?' + urllib.parse.urlencode(q), AH)
    except Exception: return {}
for cod, cid in EMAILS.items():
    c = http(f'{ACU}/api/3/campaigns/{cid}', AH)['campaign']
    if int(c.get('send_amt') or 0) == 0: continue
    for p in pessoas:
        if lista.get(p['em']) == 'ENVIADO': p['letra'][f'{TAG}-{cod}'] = 'E'
    for o in (v1('campaign_report_open_list', campaignid=cid) or {}).values():
        if isinstance(o, dict) and porMail.get(mail(o.get('email'))): porMail[mail(o['email'])]['letra'][f'{TAG}-{cod}'] = 'L'
    for o in (v1('campaign_report_link_list', campaignid=cid) or {}).values():
        inf = o.get('info') if isinstance(o, dict) else None
        for i in (inf.values() if isinstance(inf, dict) else inf if isinstance(inf, list) else []):
            if isinstance(i, dict) and porMail.get(mail(i.get('email'))): porMail[mail(i['email'])]['letra'][f'{TAG}-{cod}'] = 'C'

# 5. linhas da LEADS 360 (43 colunas, mesma ordem do modelo do Seminário)
atual = ponte('ler', DEST, "'LEADS 360'!A5:AQ5000") or []
lig = {l[0]: l[20] for l in atual if l and l[0] and len(l) > 20 and l[20]}
q = lambda v: '' if v in ('', None) else "'" + str(v)
linhas, cont = [], [0, 0, 0, 0]
for p in pessoas:
    teste = p['tel'] == TESTE or bool(re.match(r'teste\b', p['nome'], re.I))
    g = G.get(p['tel']); grupo = g['ev'] if g else 'FORA'
    t = p['mc']
    if t and 'lead' in t: p['letra'][f'{TAG}-api-00'] = 'C' if t & {'link', 'grupo', 'ebook', 'depois'} else 'E'
    if p['em'] in lista: p['letra'].setdefault(f'{TAG}-email-00', 'E')
    saiu = bool(t and 'saiu' in t)
    api = [v for c, v in p['letra'].items() if '-api-' in c]; em = [v for c, v in p['letra'].items() if '-email-' in c]
    A = [len(api), sum(v == 'C' for v in api), len(t & {'link', 'grupo', 'ebook'}) if t else 0, 0]
    E = [len(em), sum(v in 'LC' for v in em), sum(v == 'C' for v in em)]
    desc = lista.get(p['em']) == 'DESCADASTROU'
    podeApi = 'NÃO' if not p['tel'] or saiu or teste else 'SIM'
    podeMail = 'NÃO' if not p['em'] or desc or teste else 'SIM'
    prox = 'Teste: não contar' if teste else 'Seguir pelo grupo' if grupo == 'DENTRO' else 'Convite do grupo por API' if podeApi == 'SIM' else 'Convite do grupo por e-mail' if podeMail == 'SIM' else 'Ligação ou SMS'
    F = []
    for j, f in enumerate([grupo != 'DENTRO', grupo == 'FORA' and A[0] > 0, A[0] + E[0] == 0, not p['tel']]):
        if f and not teste: cont[j] += 1; F.append(cont[j])
        else: F.append('')
    stApi = 'SEM CELULAR VÁLIDO' if not p['tel'] else 'PEDIU PARA SAIR' if saiu else 'NÃO ACHADO NO MANYCHAT' if t is None else \
        'CLICOU' if p['letra'].get(f'{TAG}-api-00') == 'C' else 'TAG POSTA (ENVIO NÃO CONFIRMADO)' if 'lead' in t else 'NÃO ENVIADA'
    publico = 'MQL' if p['mql'] == 'sim' else 'GERAL' if p['mql'] else ''
    l = [q(p['k']), p['nome'], q(p['tel']), p['em'], q(p['data']), p['origem'] or '', publico, grupo, g['grupo'] if g and grupo == 'DENTRO' else '', '', '',
         *A, 'SIM' if saiu else '', *E, 'SIM' if desc else '', lig.get(p['k'], ''), podeApi, podeMail, prox, 'TESTE' if teste else ('' if p['tel'] else 'SEM TELEFONE'), *F,
         stApi, '', '', 'SIM' if t and 'grupo' in t else '', 'SIM' if t and 'ebook' in t else '', '', p['faixa'] or '', '', '',
         lista.get(p['em'], 'NÃO ESTÁ NA LISTA 6'), q(p['camp']), q(p['cont']), p['pag'] or '', '']
    linhas.append((p, l))


def colname(n):
    s = ''
    while n: n, r = divmod(n - 1, 26); s = chr(65 + r) + s
    return s


def grava(aba, l0, rows, w):
    for i in range(0, len(rows), 300):
        b = rows[i:i + 300]
        ponte('gravar', DEST, f"'{aba}'!A{l0 + i}:{colname(w)}{l0 + i + len(b) - 1}", json.dumps(b, ensure_ascii=False))


ponte('limpar', DEST, "'LEADS 360'!A5:AQ5000"); grava('LEADS 360', 5, [l for _, l in linhas], 43)

# 6. MATRIZ e RESUMO por disparo
cods = sorted({c for p in pessoas for c in p['letra']})
curto = [c.replace(TAG + '-', '') for c in cods]
ponte('limpar', DEST, "'MATRIZ'!A6:AZ5000"); ponte('limpar', DEST, "'MATRIZ'!J4:AZ5")
if cods: ponte('gravar', DEST, f"'MATRIZ'!J4:{colname(9 + len(cods))}5", json.dumps([['API' if '-api-' in c else 'E-MAIL' for c in cods], curto], ensure_ascii=False))
grava('MATRIZ', 6, [[l[0], l[1], l[11], l[12], l[13], l[14], l[16], l[17], l[18], *[p['letra'].get(c, '') for c in cods]] for p, l in linhas], 9 + len(cods))
res = []
for c in cods:
    L = [p['letra'][c] for p, l in linhas if c in p['letra'] and l[24] != 'TESTE']
    n = lambda s: sum(x in s for x in L)
    res.append([c, 'API' if '-api-' in c else 'E-MAIL', len(L), n('RLC'), n('LC'), n('C'), n('F')])
ponte('limpar', DEST, "'RESUMO'!A26:G60")
if res: ponte('gravar', DEST, f"'RESUMO'!A26:G{25 + len(res)}", json.dumps(res, ensure_ascii=False))
ponte('gravar', DEST, "'RESUMO'!A3:A3", json.dumps([["'Atualizado em " + agora]]))
dentro = sum(1 for p, l in linhas if l[7] == 'DENTRO' and l[24] != 'TESTE')
print(f'{len(linhas)} linhas · no grupo {dentro} · ManyChat não achou {sum(1 for p in pessoas if p["tel"] and p["mc"] is None)} · disparos {curto}')
