"""Teste do pitch da 3ª noite (ordem dele 20h05): G064 (grupo) e E022 (e-mail) com R$ 1.297 em 2x de R$ 672,82 e o checkout oficial (off=7nbe1v96, padrão sck do pré-checkout).
Só TESTE: grupo Contingência pelo 0541 + e-mail de teste no AC. Envio real só com ordem dele. Rodar da raiz do repo."""
import json, os, re, sys, time, urllib.parse, urllib.request, urllib.error
sys.dont_write_bytecode = True; D = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, D); sys.path.insert(0, os.path.join(D, '..')); ARGS = sys.argv[1:]; sys.argv = ['x']
import pecas as P, disparos_email as E
CK = lambda src, med: 'https://pay.hotmart.com/M98731987F?off=7nbe1v96&checkoutMode=10&sck=' + urllib.parse.quote(f'{src}|{med}|seminario-elaine-2026-12|cpl3|carrinho')
CK_G, CK_E = CK('sendflow', 'grupo'), CK('activecampaign', 'email')
G064 = ("*A primeira etapa está aberta para a sua família.*\n"
 "Agora, ao vivo, eu abri a Sessão de Viabilidade. É uma conversa com a sua família, pelo Zoom, para olhar o patrimônio, a família e os desejos. "
 "Você sai sabendo se a holding familiar é viável para vocês, qual caminho seguir e quanto custa cada passo.\n\n"
 "Hoje ela sai por *R$ 1.297, em até 2x de R$ 672,82*. Esse valor vale só até hoje, às 23h59.\n\n"
 "👉 Garanta a Sessão da sua família aqui: " + CK_G + "\n\n"
 "💬 Se você não quer deixar essa conta para os seus filhos, escreva EU QUERO no chat da live.")
h = E.corpo('E022')
h = h.replace('O valor é R$ 997 à vista ou 12x de R$ 97,14 no cartão. Também dá para pagar por Pix ou boleto, na Hotmart.', 'Hoje o valor é <b>R$ 1.297, em até 2x de R$ 672,82</b>, na Hotmart. Esse valor vale só até hoje, 09/12, às 23h59.')
h = h.replace('As condições valem até domingo, 13/12, às 23h59. Veja o link oficial na tela da live: https://o.guardioesdolegado.com.br/sessao-aberta-e', 'Para garantir a Sessão da sua família, use o botão abaixo.')
h = h.replace('https://o.guardioesdolegado.com.br/sessao-aberta-e', CK_E).replace('VER AS CONDIÇÕES AO VIVO', 'QUERO A SESSÃO DA MINHA FAMÍLIA')
assert 'R$ 997' not in h and '97,14' not in h and CK_E in h and 'sessao-aberta-e' not in h, 'troca do E022 incompleta'
open(os.path.expanduser('~/.local/share/sem-07/pitch/E022_teste.html'), 'w').write(h)
txt_email = re.sub(r'\n\s*\n+', '\n\n', re.sub(r'<[^>]+>', '\n', h.split('<body')[-1])).replace('&nbsp;', '').replace('&#10140;', '➜')
txt_email = '\n'.join(l.strip() for l in txt_email.splitlines() if l.strip() and 'SENDER-INFO' not in l and 'font' not in l)
if '--grupo' in ARGS:
    K = open(os.path.expanduser('~/.config/sendflow/api_key')).read().strip()
    m = [{'type': 'extendedTextMessage', 'message': {'text': '*TESTE · PITCH 3ª noite · Seminário Elaine*\nSó teste: nada sai para a base sem ordem do Marcos Paulo.\nPreço R$ 1.297 (2x R$ 672,82, até hoje 23h59) e checkout oficial off=7nbe1v96.'}},
         {'type': 'extendedTextMessage', 'message': {'text': '— GRUPO · G064 · primeira etapa aberta —'}},
         {'type': 'videoMessage', 'message': {'video': {'url': P.video('G064')}, 'gifPlayback': True, 'caption': G064}},
         {'type': 'extendedTextMessage', 'message': {'text': '— GRUPO · G065 · ação: nome do grupo vira "Seminário · Sessão aberta" —'}},
         {'type': 'extendedTextMessage', 'message': {'text': '— E-MAIL · E022 · assunto: Como a sua família começa, {nome} —\n\n' + txt_email}}]
    b = {'releaseId': 'JdyS5RoWxQk57twFG9Im', 'accountsFrom': 'accounts', 'accounts': ['KQXPt5wwslHavxEWlJJ7'], 'to': {'type': 'groups', 'ids': ['120363409772085182']}, 'data': {'messages': m}}
    r = urllib.request.Request('https://sendflow.pro/sendapi/actions/send-messages', json.dumps(b).encode(), {'Authorization': 'Bearer ' + K, 'Content-Type': 'application/json', 'User-Agent': 'curl/8.7.1', 'Accept': '*/*'})
    try: print('grupo teste', json.loads(urllib.request.urlopen(r, timeout=90).read()).get('id'))
    except urllib.error.HTTPError as e: print('ERRO grupo', e.code, e.read().decode()[:200])
if '--email' in ARGS:
    C = os.path.expanduser('~/.config/activecampaign/'); U = open(C + 'base_url').read().strip().rstrip('/'); Kac = open(C + 'api_key').read().strip()
    v1 = lambda a, d: json.load(urllib.request.urlopen(urllib.request.Request(f'{U}/admin/api.php?api_action={a}&api_output=json', data=urllib.parse.urlencode(d).encode(), headers={'Api-Token': Kac}), timeout=150))
    m = v1('message_add', {'format': 'html', 'subject': 'Como a sua família começa, %FIRSTNAME%', 'fromemail': 'apoio@advmais.com', 'fromname': 'Elaine Montenegro', 'reply2': 'apoio@advmais.com', 'priority': '3', 'charset': 'utf-8', 'encoding': 'quoted-printable', 'html': h, 'p[732]': '732'})['id']
    c = v1('campaign_create', {'type': 'single', 'name': '[sem-07-2026-12] E-MAIL · E022 · PITCH R$ 1.297 · TESTE', 'status': '0', 'public': '0', 'tracklinks': 'all', 'trackreads': '1', 'htmlunsub': '1', 'sdate': '2026-12-31 23:59:00', 'p[732]': '732', f'm[{m}]': '100'})['id']
    json.dump({'msg': m, 'camp': c}, open(os.path.expanduser('~/.local/share/sem-07/pitch/E022_ac.json'), 'w'))
    TE = os.path.expanduser('~/.config/teste_emails'); dest = [x.strip() for x in open(TE)] if os.path.exists(TE) else ['marcospaulo@advmais.com']
    for em in [x for x in dest if x]: print('e-mail teste', em.split('@')[0], v1('campaign_send', {'email': em, 'campaignid': c, 'messageid': m, 'type': 'mime', 'action': 'test'}).get('result_message'))
print(CK_G); print(CK_E)
# ---- envio real (ordem do Marcos 20h55: "mande o da Elaine também nos grupos e nos e-mails") ----
if '--enviar' in ARGS:
    LOGP = os.path.expanduser('~/.local/share/sem-07/pitch/envio.jsonl'); feito = open(LOGP).read() if os.path.exists(LOGP) else ''
    K = open(os.path.expanduser('~/.config/sendflow/api_key')).read().strip(); HS = {'Authorization': 'Bearer ' + K, 'Content-Type': 'application/json', 'User-Agent': 'curl/8.7.1', 'Accept': '*/*'}
    def sf(rel, gids, opt=None):
        b = {'releaseId': rel, 'accountsFrom': 'accounts', 'accounts': ['KQXPt5wwslHavxEWlJJ7'], 'to': {'type': 'groups', 'ids': gids}, 'data': {'messages': [{'type': 'videoMessage', 'message': {'video': {'url': P.video('G064')}, 'gifPlayback': True, 'caption': G064}}]}}
        if opt: b['options'] = opt
        try: return json.loads(urllib.request.urlopen(urllib.request.Request('https://sendflow.pro/sendapi/actions/send-messages', json.dumps(b).encode(), HS), timeout=90).read()).get('id')
        except urllib.error.HTTPError as e: return 'ERRO %s %s' % (e.code, e.read().decode()[:200])
    alvos = [('atuais', '5cA6PdsKDaji6deogBmc', ['120363413175419598', '120363434308584964', '120363412733832542', '120363431884080864'], None)]
    Mp = json.load(open(os.path.expanduser('~/.local/share/sem07-mql/grupos_mapa.json'))); adm = {g['gid']: g['admins'] for r in Mp.values() for g in r}; pl = {}
    for x in json.load(open(os.path.expanduser('~/.local/share/sem-07/artes-grupos/plano.json'))):
        if x['pub'] == 'elaine': [pl.setdefault(x['release'], []).append(g) for g in x['gids'] if '0541' in adm.get(g, [])]
    OPT = {'shippingSpeed': 'custom', 'customShippingSpeed': {'min': 15, 'max': 30}, 'customChunkSize': 20, 'customChunkIntervalRange': {'min': 1, 'max': 2}}
    alvos += [('antigos', r, g, OPT) for r, g in pl.items()]
    for nome, rel, g, opt in alvos:
        if f'"{rel}"' in feito: print('já', nome, rel); continue
        r = sf(rel, g, opt); open(LOGP, 'a').write(json.dumps({'peca': 'G064', 'grupo': nome, 'rel': rel, 'grupos': len(g), 'acao': r, 'quando': time.strftime('%F %T')}) + '\n'); print('G064', nome, rel[:4], len(g), r, flush=True); time.sleep(4)
    if '"E022"' not in feito:
        C = os.path.expanduser('~/.config/activecampaign/'); U = open(C + 'base_url').read().strip().rstrip('/'); Kac = open(C + 'api_key').read().strip()
        v1 = lambda a, d: json.load(urllib.request.urlopen(urllib.request.Request(f'{U}/admin/api.php?api_action={a}&api_output=json', data=urllib.parse.urlencode(d).encode(), headers={'Api-Token': Kac}), timeout=150))
        m = json.load(open(os.path.expanduser('~/.local/share/sem-07/pitch/E022_ac.json')))['msg']
        r = v1('campaign_create', {'type': 'single', 'name': '[sem-07-2026-12] E-MAIL · email-? · E022 · PITCH SESSÃO R$ 1.297', 'status': '1', 'public': '0', 'tracklinks': 'all', 'trackreads': '1', 'htmlunsub': '1', 'sdate': time.strftime('%Y-%m-%d %H:%M:%S'), 'p[732]': '732', f'm[{m}]': '100'})
        open(LOGP, 'a').write(json.dumps({'peca': 'E022', 'campanha': r.get('id'), 'msg': m, 'quando': time.strftime('%F %T')}) + '\n'); print('E022', r.get('result_message'), r.get('id'))
