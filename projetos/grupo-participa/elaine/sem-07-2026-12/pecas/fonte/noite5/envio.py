"""tipo: script · atualizado: 2026-12-11
Envio do Dia 5 (encontro no Zoom 17h), pedido do Marcos 11/12. Base: noite4/envio.py.
  subir     sobe os GIFs (MP4 gifPlayback) e JPGs de ~/Downloads/sem-07-n5-gif no SendFlow  → ~/.local/share/sem-07/n5-midia.json
  previa    manda no Contingência (0541) todas as peças em ordem, uma mensagem por peça, com rótulo
  grupo     agenda nos grupos atuais (0541) + teste no Contingência 5 min antes
  antigos   agenda Z01, Z03, Z05 nos 47 grupos antigos da Elaine (0541, por GID) + teste 5 min antes
Registro ~/.local/share/sem-07/n5-envio.json (fora do git)."""
import json, os, sys, time, urllib.request, urllib.error, datetime as dt
sys.dont_write_bytecode = True; H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H)
import pecas as P
LS = os.path.expanduser('~/.local/share/sem-07/'); REG = LS + 'n5-envio.json'; R = json.load(open(REG)) if os.path.exists(REG) else {}
def salva(): json.dump(R, open(REG, 'w'), indent=1)
C0541 = 'KQXPt5wwslHavxEWlJJ7'; REL = '5cA6PdsKDaji6deogBmc'; GRUPOS = ['120363413175419598', '120363434308584964', '120363412733832542', '120363431884080864']
CONT, CONT_G = 'JdyS5RoWxQk57twFG9Im', ['120363409772085182']; GIF = os.path.expanduser('~/Downloads/sem-07-n5-gif/')
SK = open(os.path.expanduser('~/.config/sendflow/api_key')).read().strip()
def iso(h, menos=0): return (dt.datetime.strptime('2026-12-11 ' + h, '%Y-%m-%d %H:%M') - dt.timedelta(minutes=menos)).strftime('%Y-%m-%dT%H:%M:00-03:00')
def futuro(h, folga=6): return dt.datetime.strptime('2026-12-11 ' + h, '%Y-%m-%d %H:%M') - dt.datetime.now() > dt.timedelta(minutes=folga)
def sf(path, b, m='POST'):
    r = urllib.request.Request('https://sendflow.pro/sendapi/' + path, json.dumps(b).encode() if b is not None else None, {'Authorization': 'Bearer ' + SK, 'Content-Type': 'application/json', 'User-Agent': 'curl/8.7.1', 'Accept': '*/*'}, method=m)
    try: return json.loads(urllib.request.urlopen(r, timeout=120).read())
    except urllib.error.HTTPError as e: print('ERRO', e.code, e.read().decode()[:300], flush=True); return {}
MID = LS + 'n5-midia.json'; M = json.load(open(MID)) if os.path.exists(MID) else {}
def msgs(i, antigo=False):
    v = M[f'sem_07_n5_{i.lower()}' + ('b' if i in ('Z01', 'Z02') else '') + '.mp4']  # Z01b: sem o termo vetado (11/12 11h2x)
    if i in P.ENQ:
        h, cap, q, ops = P.ENQ[i]
        return [{'type': 'videoMessage', 'message': {'video': {'url': v}, 'gifPlayback': True, 'caption': cap}}, {'type': 'pollMessage', 'message': {'poll': {'name': q, 'values': ops, 'selectableCount': 1}}}]
    return [{'type': 'videoMessage', 'message': {'video': {'url': v}, 'gifPlayback': True, 'caption': P.texto(i, antigo)}}]
def envio(rel, gids, m, quando=None, lento=True, opt=None):
    b = {'releaseId': rel, 'accountsFrom': 'accounts', 'accounts': [C0541], 'to': {'type': 'groups', 'ids': gids}, 'data': {'messages': m}}
    if lento: b['options'] = opt or {'shippingSpeed': 'custom', 'customShippingSpeed': {'min': 40, 'max': 70}}
    if quando: b['scheduledTo'] = quando
    return sf('actions/send-messages', b).get('id')
ORD = sorted(list(P.GRUPO) + list(P.ENQ), key=lambda x: (P.ENQ.get(x) or P.GRUPO[x])[0])
hora = lambda i: (P.ENQ.get(i) or P.GRUPO[i])[0]
a = sys.argv[1:]
if 'subir' in a:
    for f in sorted(os.listdir(GIF)):
        if not f.startswith('sem_07_n5_') or f in M: continue
        time.sleep(12); x = sf('media/upload-url', {'fileName': f, 'contentType': 'video/mp4' if f.endswith('mp4') else 'image/jpeg'}); print(f, str(x)[:120]) if 'uploadUrl' not in x else None; u = x['uploadUrl']
        import subprocess
        M[f] = json.loads(subprocess.run(['curl', '-s', '-X', 'PUT', '-H', 'Content-Type: application/octet-stream', '--data-binary', '@' + GIF + f, u], capture_output=True, text=True).stdout)['data']['url']; json.dump(M, open(MID, 'w'), indent=1); print(f, M[f])
if 'previa' in a:
    m = [{'type': 'extendedTextMessage', 'message': {'text': '— PRÉVIA · Dia 5 do Seminário · encontro no Zoom 17h · todas as peças em ordem —'}}]
    for i in ORD:
        pub = 'grupo atual' + (' + 47 antigos da Elaine' if i in P.ANT_SLUG else '')
        for x in msgs(i):
            x = json.loads(json.dumps(x))
            if 'caption' in x['message']: x['message']['caption'] = f'[PRÉVIA · {i} · {hora(i)} · {pub}]\n\n' + x['message']['caption']
            m.append(x)
        if i in P.ANT_SLUG:
            x = msgs(i, True)[0]; x['message']['caption'] = f'[PRÉVIA · {i} · {hora(i)} · versão dos 47 grupos antigos]\n\n' + x['message']['caption']; m.append(x)
    print('previa', envio(CONT, CONT_G, m, lento=True, opt={'shippingSpeed': 'custom', 'customShippingSpeed': {'min': 5, 'max': 8}}))
if 'grupo' in a:
    r = R.setdefault('grupo', {})
    for i in ORD:
        h = hora(i)
        if i in r: print(i, 'já'); continue
        if not futuro(h): print(i, h, 'perto demais, pulei'); continue
        t = envio(CONT, CONT_G, [{'type': 'extendedTextMessage', 'message': {'text': f'— TESTE {i} · {h} · sai em 5 min nos grupos do Seminário —'}}] + msgs(i), iso(h, 5), lento=False); time.sleep(3)
        e = envio(REL, GRUPOS, msgs(i), iso(h)); time.sleep(3)
        r[i] = {'hora': h, 'teste': t, 'envio': e}; salva(); print(i, h, r[i], flush=True)
if 'antigos' in a:
    MP = json.load(open(os.path.expanduser('~/.local/share/sem07-mql/grupos_mapa.json'))); adm = {g['gid']: g['admins'] for v in MP.values() for g in v}
    plano = {}
    for x in json.load(open(LS + 'artes-grupos/plano.json')):
        if x['pub'] == 'elaine':
            for g in x['gids']:
                if '0541' in adm.get(g, []): plano.setdefault(x['release'], []).append(g)
    print('antigos', sum(map(len, plano.values())))
    r = R.setdefault('antigos', {})
    for i in P.ANT_SLUG:
        h = hora(i)
        if not futuro(h): print(i, 'perto demais'); continue
        if f'teste-{i}' not in r:
            r[f'teste-{i}'] = envio(CONT, CONT_G, [{'type': 'extendedTextMessage', 'message': {'text': f'— TESTE {i} · {h} · sai em 5 min nos 47 grupos antigos —'}}] + msgs(i, True), iso(h, 5), lento=False)
        for rel, gids in plano.items():
            k = f'{i}-{rel}'
            if k in r: continue
            r[k] = {'hora': h, 'grupos': len(gids), 'acao': envio(rel, gids, msgs(i, True), iso(h), opt={'shippingSpeed': 'custom', 'customShippingSpeed': {'min': 15, 'max': 30}, 'customChunkSize': 20, 'customChunkIntervalRange': {'min': 1, 'max': 2}})}
            salva(); print(k, r[k], flush=True); time.sleep(4)
if 'email' in a:  # E055–E057 na lista 732 (AC, sdate em Brasília), base noite4/envio.py
    import html, urllib.parse; sys.path.insert(0, H + '/..'); import visual_logo as V
    C = os.path.expanduser('~/.config/activecampaign/'); U = open(C + 'base_url').read().strip().rstrip('/'); K2 = open(C + 'api_key').read().strip()
    def v1(ac, d): return json.load(urllib.request.urlopen(urllib.request.Request(f'{U}/admin/api.php?api_action={ac}&api_output=json', data=urllib.parse.urlencode(d).encode(), headers={'Api-Token': K2}), timeout=150))
    def v3(m, rr, b=None): return json.loads(urllib.request.urlopen(urllib.request.Request(U + '/api/3/' + rr, method=m, data=json.dumps(b).encode() if b else None, headers={'Api-Token': K2, 'Content-Type': 'application/json'}), timeout=60).read())
    q = lambda s: html.escape(s, quote=False).replace('&lt;b&gt;', '<b>').replace('&lt;/b&gt;', '</b>')
    r = R.setdefault('email', {}); dest = [x.strip() for x in open(os.path.expanduser('~/.config/teste_emails')) if x.strip()]
    for c, (h, ass, pre, ps, slug, bt) in P.EMAIL.items():
        if c in r: print(c, 'já', r[c]); continue
        if not futuro(h, 8): print(c, 'perto demais'); continue
        miolo = V.p('Olá, %FIRSTNAME%,') + ''.join(V.p(q(x)) for x in ps) + V.botao(P.L(slug), bt, int(c[1:])) + V.p('Um beijo no coração. Fique com Deus.<br><b>Dra. Elaine Montenegro</b>')
        corpo = V.pagina(q(ass), q(pre), miolo, True, c); assert 'replay' not in corpo.lower() and ' aula' not in corpo.lower()
        m = v1('message_add', {'format': 'html', 'subject': ass, 'fromemail': 'apoio@advmais.com', 'fromname': 'Elaine Montenegro', 'reply2': 'apoio@advmais.com', 'priority': '3', 'charset': 'utf-8',
                               'encoding': 'quoted-printable', 'html': corpo, 'p[732]': '732'})['id']
        v3('PUT', f'messages/{m}', {'message': {'preheader_text': pre}})
        sd = f'2026-12-11 {h}:00'
        cp = v1('campaign_create', {'type': 'single', 'name': f'[sem-07-2026-12] E-MAIL · {c} · DIA 5 · ENCONTRO NO ZOOM', 'status': '1', 'public': '0', 'tracklinks': 'all', 'trackreads': '1',
                                    'htmlunsub': '1', 'sdate': sd, 'p[732]': '732', f'm[{m}]': '100'})
        r[c] = {'hora': h, 'camp': cp.get('id'), 'msg': m, 'sdate': sd, 'r': cp.get('result_message')}; salva()
        st = v3('GET', f"campaigns/{cp.get('id')}")['campaign']; print(c, r[c], 'status', st['status'], st['sdate'], flush=True)
        for em in dest: v1('campaign_send', {'email': em, 'campaignid': cp.get('id'), 'messageid': m, 'type': 'mime', 'action': 'test'})
