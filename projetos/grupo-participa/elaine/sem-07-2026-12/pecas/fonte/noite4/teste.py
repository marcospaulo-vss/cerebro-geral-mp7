"""tipo: script · atualizado: 2026-12-10
TESTE do Dia 4 (nova oportunidade): todas as peças de grupo (GIF + texto, enquetes) numa ação só no Contingência pelo 0541,
e os e-mails E043–E045 em teste para ~/.config/teste_emails (Marcos e Arthur). Nada real; teste não vai para a planilha.
Vídeos: ~/.local/share/sem-07/n4-videos.json (URL do SendFlow por ID). Uso (da raiz do repo): python3 -I .../noite4/teste.py [--grupo] [--email]"""
import html, json, os, sys, urllib.parse, urllib.request, urllib.error
H = os.path.dirname(os.path.abspath(__file__)); sys.dont_write_bytecode = True; sys.path.insert(0, H); sys.path.insert(0, H + '/..')
import pecas as P
A = sys.argv[1:]; sys.argv = ['x']
VID = json.load(open(os.path.expanduser('~/.local/share/sem-07/n4-videos.json')))
def gif(i, cap): return {'type': 'videoMessage', 'message': {'video': {'url': VID[i]}, 'gifPlayback': True, 'caption': cap}}
def t(x): return {'type': 'extendedTextMessage', 'message': {'text': x}}
if '--grupo' in A or not A:
    K = open(os.path.expanduser('~/.config/sendflow/api_key')).read().strip()
    todos = sorted([(v[0], i, 'g') for i, v in P.GRUPO.items()] + [(v[0], i, 'e') for i, v in P.ENQ.items()])
    ms = [t('*TESTE · sem-07 · 10/12 · nova oportunidade*\nTodas as peças de grupo do dia, em ordem de horário (múltiplo de 3). Link da transmissão ainda não saiu: as peças dizem que ele sai no próximo aviso.\n'
            'Ações (não vão no teste): 09h27 descrição do grupo · 19h18 nome "Seminário · estamos ao vivo". Antigos espelham G068, G072 e G076.')]
    for h, i, k in todos:
        if k == 'g': ms += [t(f'— {i} · {h} —'), gif(i, P.GRUPO[i][1]())]
        else:
            hh, cap, arte, q, ops = P.ENQ[i]
            ms += [t(f'— {i} · {h} · enquete —'), gif(i, cap), {'type': 'pollMessage', 'message': {'poll': {'name': q, 'values': ops, 'selectableCount': 1}}}]
    b = {'releaseId': 'JdyS5RoWxQk57twFG9Im', 'accountsFrom': 'accounts', 'accounts': ['KQXPt5wwslHavxEWlJJ7'], 'to': {'type': 'groups', 'ids': ['120363409772085182']}, 'data': {'messages': ms}}
    r = urllib.request.Request('https://sendflow.pro/sendapi/actions/send-messages', json.dumps(b).encode(), {'Authorization': 'Bearer ' + K, 'Content-Type': 'application/json', 'User-Agent': 'curl/8.7.1', 'Accept': '*/*'})
    try: print('grupo teste', json.loads(urllib.request.urlopen(r, timeout=90).read()), len(ms), 'mensagens')
    except urllib.error.HTTPError as e: print('ERRO', e.code, e.read().decode()[:300])
if '--email' in A or not A:
    import visual_logo as V
    C = os.path.expanduser('~/.config/activecampaign/'); U = open(C + 'base_url').read().strip().rstrip('/'); K2 = open(C + 'api_key').read().strip()
    def v1(a, d): return json.load(urllib.request.urlopen(urllib.request.Request(f'{U}/admin/api.php?api_action={a}&api_output=json', data=urllib.parse.urlencode(d).encode(), headers={'Api-Token': K2}), timeout=150))
    def v3(m, r, b=None): return json.loads(urllib.request.urlopen(urllib.request.Request(U + '/api/3/' + r, method=m, data=json.dumps(b).encode() if b else None, headers={'Api-Token': K2, 'Content-Type': 'application/json'}), timeout=60).read())
    q = lambda s: html.escape(s, quote=False).replace('&lt;b&gt;', '<b>').replace('&lt;/b&gt;', '</b>')
    ST = os.path.expanduser('~/.local/share/sem-07/ac-n4.json'); S = json.load(open(ST)) if os.path.exists(ST) else {}
    dest = [x.strip() for x in open(os.path.expanduser('~/.config/teste_emails')) if x.strip()]
    for c, (h, ass, pre, ps) in P.EMAIL.items():
        frase, u, bt = P._lk_email()
        miolo = V.p('Olá, %FIRSTNAME%,') + ''.join(V.p(q(x)) for x in ps) + V.p(q(frase)) + V.botao(u, bt, int(c[1:])) + V.p('Um beijo no coração. Fique com Deus.<br><b>Dra. Elaine Montenegro</b>')
        corpo = V.pagina(q(ass), q(pre), miolo, True, c)
        open(f'/private/tmp/claude-501/s/017228888524/scratchpad/{c}.html', 'w').write(corpo)
        if c not in S:
            m = v1('message_add', {'format': 'html', 'subject': ass, 'fromemail': 'apoio@advmais.com', 'fromname': 'Elaine Montenegro', 'reply2': 'apoio@advmais.com', 'priority': '3', 'charset': 'utf-8',
                                   'encoding': 'quoted-printable', 'html': corpo, 'p[732]': '732'})['id']
            v3('PUT', f'messages/{m}', {'message': {'preheader_text': pre}})
            cp = v1('campaign_create', {'type': 'single', 'name': f'[sem-07-2026-12] E-MAIL · {c} · DIA 4 · TESTE (rascunho)', 'status': '0', 'public': '0', 'tracklinks': 'all', 'trackreads': '1', 'htmlunsub': '1',
                                        'sdate': '2026-12-31 23:59:00', 'p[732]': '732', f'm[{m}]': '100'})['id']
            S[c] = [cp, m]; json.dump(S, open(ST, 'w'))
        for em in dest: print('e-mail', c, em, v1('campaign_send', {'email': em, 'campaignid': S[c][0], 'messageid': S[c][1], 'type': 'mime', 'action': 'test'}).get('result_message'))
