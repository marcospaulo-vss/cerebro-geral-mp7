"""tipo: script · atualizado: 2026-12-12
Envio do encerramento do carrinho (12 a 15/12). Base: noite5/envio.py. Grupos pelo 1223 (0541 desconectado desde 11/12 16:57).
  subir         sobe os GIFs de ~/Downloads/sem-07-enc-gif no SendFlow → ~/.local/share/sem-07/enc-midia.json
  mostrar       prévia no Contingência: todas as peças em ordem, uma mensagem por peça, com rótulo
  agendar       grupos atuais: teste no Contingência 5 min antes + envio (só peças sem [LINK ...] e com GIF)
  emails        AC lista 'inscritos sem compra' (lista.py): campanha agendada (sdate Brasília) + teste para os e-mails de teste (só peças sem [LINK ...])
  EG04 ...      limita aos códigos dados
Registro ~/.local/share/sem-07/enc-envio.json (fora do git)."""
import json, os, sys, time, urllib.request, urllib.error, urllib.parse, datetime as dt, subprocess, html
sys.dont_write_bytecode = True; H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H); sys.path.insert(0, H + '/..')
import pecas as P
LS = os.path.expanduser('~/.local/share/sem-07/'); REG = LS + 'enc-envio.json'; R = json.load(open(REG)) if os.path.exists(REG) else {}
def salva(): json.dump(R, open(REG, 'w'), indent=1, ensure_ascii=False)
CONTA = 'peZRMKfq0y2dnscMCJ9Q'  # 1223
REL = '5cA6PdsKDaji6deogBmc'; GRUPOS = ['120363413175419598', '120363434308584964', '120363412733832542', '120363431884080864']
CONT, CONT_G = 'JdyS5RoWxQk57twFG9Im', ['120363409772085182']; GIF = os.path.expanduser('~/Downloads/sem-07-enc-gif/')
SK = open(os.path.expanduser('~/.config/sendflow/api_key')).read().strip()
def quando(d, h): return dt.datetime.strptime(f'2026-{d[3:]}-{d[:2]} {h}', '%Y-%m-%d %H:%M')
def iso(d, h, menos=0): return (quando(d, h) - dt.timedelta(minutes=menos)).strftime('%Y-%m-%dT%H:%M:00-03:00')
def futuro(d, h, folga=6): return quando(d, h) - dt.datetime.now() > dt.timedelta(minutes=folga)
def sf(path, b, m='POST'):
    r = urllib.request.Request('https://sendflow.pro/sendapi/' + path, json.dumps(b).encode() if b is not None else None, {'Authorization': 'Bearer ' + SK, 'Content-Type': 'application/json', 'User-Agent': 'curl/8.7.1', 'Accept': '*/*'}, method=m)
    try: return json.loads(urllib.request.urlopen(r, timeout=120).read())
    except urllib.error.HTTPError as e:
        t = e.read().decode()[:300]; print('ERRO', e.code, t, flush=True)
        if 'blocked' in t: sys.exit('chave bloqueada: parar')
        return {}
MID = LS + 'enc-midia.json'; M = json.load(open(MID)) if os.path.exists(MID) else {}
gif = lambda c: M.get(f'sem_07_enc_{c.lower()}.mp4')
def msgs(c, rot=None):
    t = P.GRUPO[c][4] if not rot else rot + '\n\n' + P.GRUPO[c][4]
    return [{'type': 'videoMessage', 'message': {'video': {'url': gif(c)}, 'gifPlayback': True, 'caption': t}}] if gif(c) else [{'type': 'extendedTextMessage', 'message': {'text': t}}]
def envio(rel, gids, m, q=None, opt=None):
    b = {'releaseId': rel, 'accountsFrom': 'accounts', 'accounts': [CONTA], 'to': {'type': 'groups', 'ids': gids}, 'data': {'messages': m},
         'options': opt or {'shippingSpeed': 'custom', 'customShippingSpeed': {'min': 40, 'max': 70}}}
    if q: b['scheduledTo'] = q
    return sf('actions/send-messages', b).get('id')
a = sys.argv[1:]; SO = [x for x in a if x[:2] in ('EG', 'EE')]
ok = lambda c: not SO or c in SO
if 'subir' in a:
    for f in sorted(os.listdir(GIF)):
        if not (f.startswith('sem_07_enc_') and f.endswith('.mp4')) or f in M: continue
        time.sleep(10); x = sf('media/upload-url', {'fileName': f, 'contentType': 'video/mp4'}); u = x['uploadUrl']
        M[f] = json.loads(subprocess.run(['curl', '-s', '-X', 'PUT', '-H', 'Content-Type: application/octet-stream', '--data-binary', '@' + GIF + f, u], capture_output=True, text=True).stdout)['data']['url']
        json.dump(M, open(MID, 'w'), indent=1); print(f, M[f], flush=True)
if 'mostrar' in a:
    m = [{'type': 'extendedTextMessage', 'message': {'text': '— PRÉVIA · Encerramento do carrinho · 12 a 15/12 · grupos (1223) e e-mail, em ordem —'}}]
    tudo = sorted([(P.quando if False else quando(v[0], v[2]), c) for c, v in list(P.GRUPO.items()) + list(P.EMAIL.items()) if ok(c)])
    for _, c in tudo:
        if c in P.GRUPO:
            d, ha, he, tit, t = P.GRUPO[c]; st = 'AGUARDANDO LINK' if P.falta(t) else 'AGENDA'
            m += msgs(c, f'[PRÉVIA · {c} · {d} {he} (artefato {ha}) · grupos do Seminário · {st}]')
        else:
            d, ha, he, tit, aa, ab, pre, ps = P.EMAIL[c]; st = 'AGUARDANDO LINK' if P.falta(' '.join(ps)) else 'AGENDA'
            m.append({'type': 'extendedTextMessage', 'message': {'text': f'[PRÉVIA · {c} · {d} {he} (artefato {ha}) · E-MAIL lista 732 · {st}]\n\nAssunto: {aa}\nPré-cabeçalho: {pre}\n\n' + '\n\n'.join(ps + P.FIM) + f'\n\n[botão: {P.BT} → {P.SVE}]'}})
    print('previa', envio(CONT, CONT_G, m, opt={'shippingSpeed': 'custom', 'customShippingSpeed': {'min': 5, 'max': 8}}))
if 'agendar' in a:
    r = R.setdefault('grupo', {})
    for c, (d, ha, he, tit, t) in P.GRUPO.items():
        if not ok(c) or c in r: continue
        if P.falta(t): print(c, 'aguardando link'); continue
        if not gif(c): print(c, 'sem GIF, pulei'); continue
        if not futuro(d, he): print(c, d, he, 'perto demais, pulei'); continue
        tt = envio(CONT, CONT_G, [{'type': 'extendedTextMessage', 'message': {'text': f'— TESTE {c} · {d} {he} · sai em 5 min nos grupos do Seminário —'}}] + msgs(c), iso(d, he, 5), {'shippingSpeed': 'custom', 'customShippingSpeed': {'min': 3, 'max': 5}}); time.sleep(4)
        e = envio(REL, GRUPOS, msgs(c), iso(d, he)); time.sleep(4)
        r[c] = {'dia': d, 'hora': he, 'teste': tt, 'envio': e}; salva(); print(c, r[c], flush=True)
if 'emails' in a:
    import visual_logo as V
    C = os.path.expanduser('~/.config/activecampaign/'); U = open(C + 'base_url').read().strip().rstrip('/'); K2 = open(C + 'api_key').read().strip()
    def v1(ac, dd): return json.load(urllib.request.urlopen(urllib.request.Request(f'{U}/admin/api.php?api_action={ac}&api_output=json', data=urllib.parse.urlencode(dd).encode(), headers={'Api-Token': K2}), timeout=150))
    def v3(m, rr, b=None): return json.loads(urllib.request.urlopen(urllib.request.Request(U + '/api/3/' + rr, method=m, data=json.dumps(b).encode() if b else None, headers={'Api-Token': K2, 'Content-Type': 'application/json'}), timeout=60).read())
    q = lambda s: html.escape(s, quote=False).replace('[PRIMEIRO NOME]', '%FIRSTNAME%')
    lid = str(json.load(open(LS + 'enc-lista.json'))['lista_enc']['id'])  # 732 menos compradores (lista.py, rodar antes)
    r = R.setdefault('email', {}); dest = [x.strip() for x in open(os.path.expanduser('~/.config/teste_emails')) if x.strip()]
    for k, (c, (d, ha, he, tit, aa, ab, pre, ps)) in enumerate(P.EMAIL.items()):
        if not ok(c) or c in r: continue
        if P.falta(' '.join(ps)): print(c, 'aguardando link'); continue
        if not futuro(d, he, 8): print(c, 'perto demais'); continue
        ass = aa.replace('[PRIMEIRO NOME]', '%FIRSTNAME%')
        miolo = ''.join(V.p(q(x)) for x in ps) + V.botao(P.SVE, P.BT, k) + V.p(q(P.FIM[0]) + '<br><b>' + P.FIM[1] + '</b>')
        corpo = V.pagina(html.escape(aa.replace(', [PRIMEIRO NOME]', '')), html.escape(pre), miolo, True, c)
        assert not [w for w in P.VETADAS if w in corpo.lower()]
        m = v1('message_add', {'format': 'html', 'subject': ass, 'fromemail': 'apoio@advmais.com', 'fromname': 'Elaine Montenegro', 'reply2': 'apoio@advmais.com', 'priority': '3', 'charset': 'utf-8',
                               'encoding': 'quoted-printable', 'html': corpo, f'p[{lid}]': lid})['id']
        v3('PUT', f'messages/{m}', {'message': {'preheader_text': pre}})
        sd = quando(d, he).strftime('%Y-%m-%d %H:%M:00')
        cp = v1('campaign_create', {'type': 'single', 'name': f'[sem-07-2026-12] E-MAIL · {c} · ENCERRAMENTO · {tit}', 'status': '1', 'public': '0', 'tracklinks': 'all', 'trackreads': '1',
                                    'htmlunsub': '1', 'sdate': sd, f'p[{lid}]': lid, f'm[{m}]': '100'})
        r[c] = {'dia': d, 'hora': he, 'camp': cp.get('id'), 'msg': m, 'sdate': sd, 'r': cp.get('result_message')}; salva()
        st = v3('GET', f"campaigns/{cp.get('id')}")['campaign']; print(c, r[c], 'status', st['status'], st['sdate'], flush=True)
        for em in dest: v1('campaign_send', {'email': em, 'campaignid': cp.get('id'), 'messageid': m, 'type': 'mime', 'action': 'test'})
