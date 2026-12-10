"""tipo: script · atualizado: 2026-12-10
Envio real do Dia 4 (nova oportunidade), por ordem do Marcos Paulo em 10/12 10h44 ("mande nos grupos, API e e-mail").
  links            cria no Switchy os links próprios (destino: grupo do Seminário até sair o link da transmissão; depois PUT para a live)
  grupo            agenda nos grupos atuais (#2 #3 #4 #9, pelo 0541) + teste no Contingência 5 min antes; ações G067 (agora) e G075
  antigos          agenda G068, G072, G076 nos grupos antigos da Elaine (pelo 0541, por GID), link -ga
  email            cria e agenda E043–E045 na lista 732 (AC, sdate em Brasília)
Registro ~/.local/share/sem-07/n4-envio.json (fora do git)."""
import json, os, sys, time, html, urllib.request, urllib.error, urllib.parse, datetime as dt
sys.dont_write_bytecode = True; H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H); sys.path.insert(0, H + '/..')
import pecas as P
LS = os.path.expanduser('~/.local/share/sem-07/'); REG = LS + 'n4-envio.json'; R = json.load(open(REG)) if os.path.exists(REG) else {}
def salva(): json.dump(R, open(REG, 'w'), indent=1)
VID = json.load(open(LS + 'n4-videos.json'))
DOM = 'o.guardioesdolegado.com.br'; L = lambda s: f'https://{DOM}/{s}'
SLUGS = {'ga': 'nova-oportunidade-ga', 'A046': 'nova-oportunidade-ap', 'A047': 'daqui-a-pouco-n4-ap', 'A048': 'comecou-n4-ap', 'A049': 'ainda-da-tempo-n4-ap',
         'E043': 'nova-oportunidade-e', 'E044': 'daqui-a-pouco-n4-e', 'E045': 'comecou-n4-e'}
C0541 = 'KQXPt5wwslHavxEWlJJ7'; REL = '5cA6PdsKDaji6deogBmc'; GRUPOS = ['120363413175419598', '120363434308584964', '120363412733832542', '120363431884080864']
CONT, CONT_G = 'JdyS5RoWxQk57twFG9Im', ['120363409772085182']
def iso(h, menos=0): return (dt.datetime.strptime('2026-12-10 ' + h, '%Y-%m-%d %H:%M') - dt.timedelta(minutes=menos)).strftime('%Y-%m-%dT%H:%M:00-03:00')
def futuro(h, folga=6): return dt.datetime.strptime('2026-12-10 ' + h, '%Y-%m-%d %H:%M') - dt.datetime.now() > dt.timedelta(minutes=folga)
SK = open(os.path.expanduser('~/.config/sendflow/api_key')).read().strip()
def sf(path, b):
    r = urllib.request.Request('https://sendflow.pro/sendapi/' + path, json.dumps(b).encode(), {'Authorization': 'Bearer ' + SK, 'Content-Type': 'application/json', 'User-Agent': 'curl/8.7.1', 'Accept': '*/*'})
    try: return json.loads(urllib.request.urlopen(r, timeout=120).read())
    except urllib.error.HTTPError as e: print('ERRO', e.code, e.read().decode()[:300], flush=True); return {}
_E = '👉 Entre agora no YouTube:'; _A = '👉 Ative o lembrete no YouTube:'
LIVE = {'G072': (_A, 'quem-decide-com-voce-n4-g'), 'G073': (_A, 'daqui-a-pouco-n4-g'), 'G074': ('👉 Entre e deixe a transmissão aberta:', 'sala-aberta-n4-g'),
        'G076': (_E, 'comecou-n4-g'), 'G077': (_E, 'ainda-da-tempo-n4-g'), 'G078': (_E, 'patrimonio-pequeno-n4-g')}
def msgs(i, antigo=False):
    if i in P.ENQ:
        h, cap, arte, q, ops = P.ENQ[i]
        return [{'type': 'videoMessage', 'message': {'video': {'url': VID[i]}, 'gifPlayback': True, 'caption': cap}},
                {'type': 'pollMessage', 'message': {'poll': {'name': q, 'values': ops, 'selectableCount': 1}}}]
    t = P.GRUPO[i][1]()
    if antigo:  # antigos não recebem o link no grupo atual: mandam para o grupo do Seminário (link -ga)
        n = 0
        for sem in (P.SEM, 'O link de acesso chega aqui no grupo em instantes.'):
            if sem in t: t = t.replace(sem, 'Para receber o link de acesso, entre no grupo do Seminário: ' + L(SLUGS['ga'])); n += 1
        assert n and SLUGS['ga'] in t, i
    elif i in LIVE:  # 10/12 15h: link da transmissão saiu (youtube KLq6m5bflKA); troca a linha "o link sai no próximo aviso" pelo link rastreado
        n = [x for x in t.split('\n') if x.startswith('🔗 ')]; assert len(n) == 1, i
        t = t.replace(n[0], f'{LIVE[i][0]} {L(LIVE[i][1])}')
    return [{'type': 'videoMessage', 'message': {'video': {'url': VID[i]}, 'gifPlayback': True, 'caption': t}}]
def envio(rel, gids, m, quando=None, lento=True, conta=C0541):
    b = {'releaseId': rel, 'accountsFrom': 'accounts', 'accounts': [conta], 'to': {'type': 'groups', 'ids': gids}, 'data': {'messages': m}}
    if lento: b['options'] = {'shippingSpeed': 'custom', 'customShippingSpeed': {'min': 40, 'max': 70}}
    if quando: b['scheduledTo'] = quando
    return sf('actions/send-messages', b).get('id')
a = sys.argv[1:]
if 'links' in a:
    WK = open(os.path.expanduser('~/.config/switchy/api_key')).read().strip(); WH = {'Api-Authorization': WK, 'Content-Type': 'application/json', 'User-Agent': 'mensageria'}
    def wq(u, b): return json.loads(urllib.request.urlopen(urllib.request.Request(u, json.dumps(b).encode(), WH), timeout=60).read() or b'{}')
    ja = {l['id'] for l in wq('https://graphql.switchy.io/v1/graphql', {'query': 'query($i:[String!]){links(where:{domain:{_eq:"%s"},id:{_in:$i}}){id}}' % DOM, 'variables': {'i': list(SLUGS.values())}})['data']['links']}
    for k, s in SLUGS.items():
        if s in ja: print('já', s); continue
        c = {'g': ('sendflow', 'grupo'), 'ga': ('sendflow', 'grupo-antigo'), 'ap': ('infobip', 'api'), 'e': ('activecampaign', 'email')}[s.rsplit('-', 1)[1]]
        wq('https://api.switchy.io/v1/links/create', {'link': {'domain': DOM, 'id': s, 'url': f'{P.GRUPO_LINK}?utm_source={c[0]}&utm_medium={c[1]}&utm_campaign=sem-07-2026-12&utm_content={s}',
            'title': f'sem-07 · dia 4 · {k} · {s}', 'tags': ['sem-07-2026-12', 'cpl-4']}}); print('criado', L(s)); time.sleep(.6)
if 'grupo' in a:
    r = R.setdefault('grupo', {})
    AGORA = [x for x in a if x.startswith('G0') and 'agora' in a]  # ordem 10h47 "mande grupo agora"
    for i in AGORA:
        if i in r: print(i, 'já', r[i]); continue
        r[i] = {'hora': 'agora ' + time.strftime('%H:%M'), 'envio': envio(REL, GRUPOS, msgs(i))}; salva(); print(i, r[i], flush=True); time.sleep(3)
    for i in sorted(list(P.GRUPO) + list(P.ENQ), key=lambda x: (P.ENQ.get(x) or P.GRUPO[x])[0]):
        h = (P.ENQ.get(i) or P.GRUPO[i])[0]
        if i in r: print(i, 'já', r[i]); continue
        if not futuro(h): print(i, h, 'perto demais, pulei'); continue
        t = envio(CONT, CONT_G, [{'type': 'extendedTextMessage', 'message': {'text': f'— TESTE {i} · {h} · sai em 5 min nos grupos —'}}] + msgs(i), iso(h, 5), lento=False); time.sleep(3)
        e = envio(REL, GRUPOS, msgs(i), iso(h)); time.sleep(3)
        r[i] = {'hora': h, 'teste': t, 'envio': e}; salva(); print(i, h, r[i], flush=True)
if 'antigos' in a:
    M = json.load(open(os.path.expanduser('~/.local/share/sem07-mql/grupos_mapa.json'))); adm = {g['gid']: g['admins'] for v in M.values() for g in v}
    plano = {}
    for x in json.load(open(LS + 'artes-grupos/plano.json')):
        if x['pub'] == 'elaine':
            for g in x['gids']:
                if '0541' in adm.get(g, []): plano.setdefault(x['release'], []).append(g)
    print('antigos', {k[:4]: len(v) for k, v in plano.items()}, sum(map(len, plano.values())))
    r = R.setdefault('antigos', {}); AGORA_ANT = [x for x in a if x.startswith('G0') and 'agora' in a]
    for i in P.ANTIGOS:
        h = P.GRUPO[i][0]
        for rel, gids in plano.items():
            k = f'{i}-{rel}'
            if k in r: print('já', k); continue
            if i in AGORA_ANT: h = None
            elif not futuro(h): print(i, 'perto demais'); break
            b = {'releaseId': rel, 'accountsFrom': 'accounts', 'accounts': [C0541], 'to': {'type': 'groups', 'ids': gids}, 'data': {'messages': msgs(i, True)}, **({'scheduledTo': iso(h)} if h else {}),
                 'options': {'shippingSpeed': 'custom', 'customShippingSpeed': {'min': 15, 'max': 30}, 'customChunkSize': 20, 'customChunkIntervalRange': {'min': 1, 'max': 2}}}
            r[k] = {'hora': h or 'agora ' + time.strftime('%H:%M'), 'grupos': len(gids), 'acao': sf('actions/send-messages', b).get('id')}; salva(); print(k, r[k], flush=True); time.sleep(5)
if 'email' in a:
    import visual_logo as V
    C = os.path.expanduser('~/.config/activecampaign/'); U = open(C + 'base_url').read().strip().rstrip('/'); K2 = open(C + 'api_key').read().strip()
    def v1(ac, d): return json.load(urllib.request.urlopen(urllib.request.Request(f'{U}/admin/api.php?api_action={ac}&api_output=json', data=urllib.parse.urlencode(d).encode(), headers={'Api-Token': K2}), timeout=150))
    def v3(m, rr, b=None): return json.loads(urllib.request.urlopen(urllib.request.Request(U + '/api/3/' + rr, method=m, data=json.dumps(b).encode() if b else None, headers={'Api-Token': K2, 'Content-Type': 'application/json'}), timeout=60).read())
    q = lambda s: html.escape(s, quote=False).replace('&lt;b&gt;', '<b>').replace('&lt;/b&gt;', '</b>')
    r = R.setdefault('email', {}); dest = [x.strip() for x in open(os.path.expanduser('~/.config/teste_emails')) if x.strip()]
    for c, (h, ass, pre, ps) in P.EMAIL.items():
        if c in r: print(c, 'já', r[c]); continue
        if not futuro(h, 8): print(c, 'perto demais'); continue
        u = L(SLUGS[c]); frase = 'O link de acesso sai no grupo do Seminário. Para receber o link, entre no grupo pelo botão abaixo.'
        miolo = V.p('Olá, %FIRSTNAME%,') + ''.join(V.p(q(x)) for x in ps) + V.p(q(frase)) + V.botao(u, 'ENTRAR NO GRUPO', int(c[1:])) + V.p('Um beijo no coração. Fique com Deus.<br><b>Dra. Elaine Montenegro</b>')
        corpo = V.pagina(q(ass), q(pre), miolo, True, c); assert 'replay' not in corpo.lower() and ' aula' not in corpo.lower()
        m = v1('message_add', {'format': 'html', 'subject': ass, 'fromemail': 'apoio@advmais.com', 'fromname': 'Elaine Montenegro', 'reply2': 'apoio@advmais.com', 'priority': '3', 'charset': 'utf-8',
                               'encoding': 'quoted-printable', 'html': corpo, 'p[732]': '732'})['id']
        v3('PUT', f'messages/{m}', {'message': {'preheader_text': pre}})
        sd = (dt.datetime.strptime('2026-12-10 ' + h, '%Y-%m-%d %H:%M')).strftime('%Y-%m-%d %H:%M:00')
        cp = v1('campaign_create', {'type': 'single', 'name': f'[sem-07-2026-12] E-MAIL · {c} · DIA 4 · NOVA OPORTUNIDADE', 'status': '1', 'public': '0', 'tracklinks': 'all', 'trackreads': '1',
                                    'htmlunsub': '1', 'sdate': sd, 'p[732]': '732', f'm[{m}]': '100'})
        r[c] = {'hora': h, 'camp': cp.get('id'), 'msg': m, 'sdate': sd, 'r': cp.get('result_message')}; salva()
        st = v3('GET', f"campaigns/{cp.get('id')}")['campaign']; print(c, r[c], 'status', st['status'], st['sdate'], flush=True)
        for em in dest: v1('campaign_send', {'email': em, 'campaignid': cp.get('id'), 'messageid': m, 'type': 'mime', 'action': 'test'})
