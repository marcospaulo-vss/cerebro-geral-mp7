"""E-mails do MQL antigo (lista 744 do AC, tag [sem-07-2026-12] MQL ANTIGO), ordem do Marcos 02/12: 13 do plano até 07/12 + 6 das noites 08 e 09.
Copy: copy/plano-07/pecas.py (E01–E13) e M14–M19 abaixo. Visual: o padrão da casa (pecas/fonte/visual_logo.py). Botão → página de inscrição (link curto por e-mail, utm_term mql-antigo).
Uso (raiz do repo): python3 -I .../email_mql.py --links | --teste <COD> | --agendar [COD...] | --ver"""
import importlib.util, json, os, re, sys, time, unicodedata, urllib.parse, urllib.request
sys.dont_write_bytecode = True
D = os.path.dirname(os.path.abspath(__file__)); P = os.path.normpath(D + '/../../..'); sys.path.insert(0, os.path.join(D, '..'))
import visual_logo as V, html as H
spec = importlib.util.spec_from_file_location('pc', P + '/copy/plano-07/pecas.py'); pc = importlib.util.module_from_spec(spec); spec.loader.exec_module(pc)
C = os.path.expanduser('~/.config/activecampaign/'); U = open(C + 'base_url').read().strip().rstrip('/'); K = open(C + 'api_key').read().strip()
SK = open(os.path.expanduser('~/.config/switchy/api_key')).read().strip(); DOM = 'o.guardioesdolegado.com.br'
LISTA = json.load(open(os.path.expanduser('~/.local/share/sem-07/mql_ac.json')))['lista']
IDS = os.path.expanduser('~/.local/share/sem-07/mql_emails.json'); I = json.load(open(IDS)) if os.path.exists(IDS) else {}
PAG = 'https://guardioesdolegado.com.br/ak1/?utm_source=activecampaign&utm_medium=email&utm_campaign=seminario-elaine-2026-12&utm_term=mql-antigo&utm_content='
E = [dict(c=p['c'], d=p['d'], h=p['h'], ass=p['ass'], pre=p['pre'], txt=p['txt'], bt=p['bt']) for p in pc.P if p['canal'] == 'email']
N = lambda d, h, c, ass, pre, txt, bt='QUERO PARTICIPAR': dict(c=c, d=d, h=h, ass=ass, pre=pre, txt='Olá, %FIRSTNAME%,\n\n' + txt, bt=bt)
E += [N('08/12', '12h00', 'M14', 'Hoje: como evitar o inventário sem perder o controle', 'A segunda noite do Seminário é às 19h30.', 'Hoje, às 19h30, é a segunda noite do Seminário de Estruturação Patrimonial da Família.\n\nMuita gente adia a organização porque tem medo de perder o que é seu. Hoje eu mostro o contrário: você segue no comando de tudo, exatamente como hoje, só que protegido.\n\nSe você não viu a primeira noite, ainda dá tempo de entrar.'),
      N('08/12', '18h30', 'M15', 'Falta 1 hora para a segunda noite', 'Como evitar o inventário sem perder o controle de nada.', 'Às 19h30 começa a segunda noite do Seminário. Separe papel e caneta e chame quem decide com você.\n\nA inscrição fica aberta até começar.'),
      N('08/12', '19h30', 'M16', 'Começou: a segunda noite está no ar', 'Como evitar o inventário sem perder o controle de nada.', 'A segunda noite do Seminário começou agora: como evitar o inventário sem perder o controle de nada.\n\nEntre e fique até o fim.', 'ENTRAR AGORA'),
      N('09/12', '12h00', 'M17', 'Hoje é a noite mais importante das três', 'A ferramenta que protege o patrimônio da sua família de vez.', 'Hoje, às 19h30, é a terceira noite do Seminário, a mais importante das três. Eu mostro a ferramenta que protege o patrimônio da sua família de vez, e como começar.\n\nNo fundo, tudo se resume a uma escolha: ou você resolve isso agora, com calma e no controle, ou a sua família resolve depois, no susto.'),
      N('09/12', '18h30', 'M18', 'Falta 1 hora para a última noite', 'A noite mais importante das três.', 'Às 19h30 começa a última noite do Seminário. É a noite em que tudo se junta: a ferramenta, as etapas e como começar.\n\nAinda dá tempo de garantir o acesso.'),
      N('09/12', '19h30', 'M19', 'Começou: a última noite está no ar', 'A noite mais importante das três.', 'A terceira e última noite do Seminário começou agora.\n\nEntre e fique até o fim.', 'ENTRAR AGORA')]
E.sort(key=lambda e: (e['d'][3:5] + e['d'][:2], e['h']))
for n, e in enumerate(E): e['cod'] = f'email-{27 + n}'
def slug(e): s = unicodedata.normalize('NFKD', e['ass'].lower()).encode('ascii', 'ignore').decode(); s = re.sub(r'[^a-z0-9]+', '-', s).strip('-'); return '-'.join(s.split('-')[:6]) + '-em'
def v3(m, r, b=None): return json.loads(urllib.request.urlopen(urllib.request.Request(U + '/api/3/' + r, method=m, data=json.dumps(b).encode() if b else None, headers={'Api-Token': K, 'Content-Type': 'application/json'}), timeout=90).read())
def v1(a, d): return json.load(urllib.request.urlopen(urllib.request.Request(f'{U}/admin/api.php?api_action={a}&api_output=json', data=urllib.parse.urlencode(d).encode(), headers={'Api-Token': K}), timeout=150))
SH = {'Api-Authorization': SK, 'Content-Type': 'application/json', 'User-Agent': 'mensageria'}
def sw(q, v): return json.load(urllib.request.urlopen(urllib.request.Request('https://graphql.switchy.io/v1/graphql', data=json.dumps({'query': q, 'variables': v}).encode(), headers=SH), timeout=60))['data']['links']
q = lambda t: H.escape(t, quote=False)
def html(e):
    ps = e['txt'].split('\n\n'); assert ps[0].startswith('Olá')
    return V.pagina(q(e['ass']), q(e['pre']), V.p('Olá, %FIRSTNAME%,') + ''.join(V.p(q(t).replace('\n', '<br>')) for t in ps[1:]) + V.botao('https://' + DOM + '/' + slug(e), e['bt'], int(e['cod'][-2:])), True, None)
def texto(e): return e['txt'] + f'\n\n{e["bt"]}: https://{DOM}/{slug(e)}\n\nUm beijo no coração. Fique com Deus.\nDra. Elaine Montenegro'
def nome(e): return f'[sem-07-2026-12] E-MAIL · {e["cod"]} · {e["c"]} · MQL ANTIGO · {e["ass"][:40]}'
def msg(e):
    if e['c'] in I: return I[e['c']]
    h = html(e); assert 'meu Seminário' not in h and ' aula' not in h.lower()
    m = v1('message_add', {'format': 'html', 'subject': e['ass'], 'fromemail': 'apoio@advmais.com', 'fromname': 'Elaine Montenegro', 'reply2': 'apoio@advmais.com', 'priority': '3', 'charset': 'utf-8', 'encoding': 'quoted-printable', 'htmlconstructor': 'editor', 'html': h, 'textconstructor': 'editor', 'text': texto(e), f'p[{LISTA}]': LISTA})['id']
    v3('PUT', f'messages/{m}', {'message': {'preheader_text': e['pre']}}); I[e['c']] = m; json.dump(I, open(IDS, 'w')); return m
modo = sys.argv[1]
if modo == '--ver':
    for e in E: print(e['cod'], e['c'], e['d'], e['h'], e['ass'], '|', slug(e))
elif modo == '--links':
    ex = {l['id'] for l in sw('query($i:[String!]){links(where:{domain:{_eq:"%s"},id:{_in:$i}}){id}}' % DOM, {'i': [slug(e) for e in E]})}
    for e in E:
        s = slug(e)
        if s in ex: print('já existe', s); continue
        urllib.request.urlopen(urllib.request.Request('https://api.switchy.io/v1/links/create', data=json.dumps({'link': {'domain': DOM, 'id': s, 'url': PAG + e['cod'], 'title': f'sem-07 · MQL antigo · {e["cod"]} · página', 'tags': ['sem-07-2026-12', 'mql-antigo']}}).encode(), headers=SH), timeout=60); print('criado', s); time.sleep(.5)
elif modo == '--teste':
    e = [x for x in E if x['c'] == sys.argv[2]][0]; m = msg(e)
    r = v1('campaign_create', {'type': 'single', 'name': nome(e) + ' (rascunho)', 'status': '0', 'public': '0', 'tracklinks': 'all', 'trackreads': '1', 'htmlunsub': '1', 'sdate': '2026-12-31 23:59:00', f'p[{LISTA}]': LISTA, f'm[{m}]': '100'})
    print(e['cod'], v1('campaign_send', {'email': 'marcospaulo@advmais.com', 'campaignid': r['id'], 'messageid': m, 'type': 'mime', 'action': 'test'}).get('result_message'))
elif modo == '--agendar':
    alvo = sys.argv[2:] or [e['c'] for e in E]; nomes = {c['name'] for c in v3('GET', 'campaigns?limit=100&orders[id]=DESC')['campaigns']}
    for e in E:
        if e['c'] not in alvo: continue
        if nome(e) in nomes: print('já agendado', e['cod']); continue
        hh, mm = e['h'].split('h'); quando = f"2026-12-{e['d'][:2]} {int(hh):02d}:{int(mm or 0):02d}:00"
        if time.mktime(time.strptime(quando, '%Y-%m-%d %H:%M:%S')) - time.time() < 600: print('menos de 10 min, pulei', e['cod']); continue
        m = msg(e); r = v1('campaign_create', {'type': 'single', 'name': nome(e), 'status': '1', 'public': '0', 'tracklinks': 'all', 'trackreads': '1', 'htmlunsub': '1', 'sdate': quando, f'p[{LISTA}]': LISTA, f'm[{m}]': '100'})
        print(e['cod'], e['c'], quando, r.get('result_message'), r.get('id'), flush=True); time.sleep(2)
