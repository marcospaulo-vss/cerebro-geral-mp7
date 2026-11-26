"""Vídeo 1 do aquecimento (26/11, 19h05, ordem do Marcos Paulo): API A018 (api-18) e e-mail E003 (email-20), só inscritos. Vídeo youtu.be/pAbo2fBvgV0.
Copy: docs A018 e E003 no Drive (iguais a aquecimento.py e disparos_email.py). Quem envia: n8n (API, v1-agenda.py) e o próprio AC (e-mail agendado).
Uso (raiz do repo): python3 -I v1.py --links | --tpl | --ver | --teste-api | --email-rascunho | --email-teste | --email-agenda"""
import json, os, re, sys, time, urllib.parse, urllib.request, urllib.error
sys.dont_write_bytecode = True; D = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, D + '/..'); modo = sys.argv[1]; sys.argv = ['x']
import aquecimento as AQ, disparos_email as DE
VID, DOM = 'pAbo2fBvgV0', 'o.guardioesdolegado.com.br'; B = f'https://{DOM}/'
SLUG = {'api-18': 'conta-bloqueada-ap', 'email-20': 'conta-bloqueada-e'}; TPL = 'sem_07_2026_12_v1_u1'
IMG = 'https://gist.githubusercontent.com/marcospaulo-vss/3312c56862fb4a2408f438a48d522eb0/raw/sem_07_v1.jpg'
TXT = AQ.API['V1'][4]; QUANDO = '2026-11-26 19:05'; ST = os.path.expanduser('~/.local/share/sem-07/')
ler = lambda f: open(os.path.expanduser(f)).read().strip()
def j(u, b=None, h=None, m=None): return json.loads(urllib.request.urlopen(urllib.request.Request(u, data=json.dumps(b).encode() if b is not None else None, headers=h or {}, method=m), timeout=90).read() or b'{}')
SW = {'Api-Authorization': ler('~/.config/switchy/api_key'), 'Content-Type': 'application/json', 'User-Agent': 'mensageria'}
def sw_ver(): return {l['id']: l for l in j('https://graphql.switchy.io/v1/graphql', {'query': 'query($i:[String!]){links(where:{domain:{_eq:"%s"},id:{_in:$i}}){id uniq url clicks}}' % DOM, 'variables': {'i': list(SLUG.values())}}, SW)['data']['links']}
def utm(c): k = 'infobip' if c.startswith('api') else 'activecampaign'; return f"utm_source={k}&utm_medium={'api' if k == 'infobip' else 'email'}&utm_campaign=sem-07-2026-12&utm_content={c}"
IB, IK = os.environ.get('INFOBIP_BASE_URL', ''), os.environ.get('INFOBIP_API_KEY', ''); IH = {'Authorization': 'App ' + IK, 'Content-Type': 'application/json', 'Accept': 'application/json'}
FROM = ler('~/.config/infobip/remetente_1864'); TESTE = re.sub(r'\D', '', ler('~/.config/infobip/teste_1203'))
C = os.path.expanduser('~/.config/activecampaign/'); U = ler(C + 'base_url').rstrip('/'); AK = ler(C + 'api_key'); IDS = ST + 'ac-v1.json'
def v3(r, b=None, m=None): return j(U + '/api/3/' + r, b, {'Api-Token': AK, 'Content-Type': 'application/json'}, m)
def v1(a, d): return json.load(urllib.request.urlopen(urllib.request.Request(f'{U}/admin/api.php?api_action={a}&api_output=json', data=urllib.parse.urlencode(d).encode(), headers={'Api-Token': AK}), timeout=150))
E = DE.P['E003']; NOME = '[sem-07-2026-12] E-MAIL · email-20 · VÍDEO 1 · A conta bloqueada'
if modo == '--links':
    ja = sw_ver()
    for c, s in SLUG.items():
        url = f'https://www.youtube.com/watch?v={VID}&{utm(c)}'
        if s in ja: j(f"https://api.switchy.io/v1/links/{ja[s]['uniq']}", {'link': {'url': url}}, SW, 'PUT')
        else: j('https://api.switchy.io/v1/links/create', {'link': {'domain': DOM, 'id': s, 'url': url, 'title': f'sem-07 · vídeo 1 · {c}', 'tags': ['sem-07-2026-12', 'video-1']}}, SW)
        time.sleep(.5)
    for s, l in sw_ver().items(): print(s, l['url'])
elif modo == '--tpl':
    st = {'header': {'format': 'IMAGE', 'example': IMG}, 'body': {'text': TXT}, 'footer': {'text': AQ.ROD}, 'type': 'MEDIA',
          'buttons': [{'type': 'URL', 'text': 'Assistir', 'url': B + '{{1}}', 'example': B + SLUG['api-18']}, {'type': 'QUICK_REPLY', 'text': 'Sair'}]}
    try: d = j(f'{IB}/whatsapp/2/senders/{FROM}/templates', {'name': TPL, 'language': 'pt_BR', 'category': 'UTILITY', 'structure': st}, IH, 'POST'); print(TPL, d.get('status'), d.get('category'))
    except urllib.error.HTTPError as e: print(TPL, e.code, e.read().decode()[:400])
elif modo == '--ver':
    print([(t['name'], t['status'], t['category']) for t in j(f'{IB}/whatsapp/2/senders/{FROM}/templates', h=IH)['templates'] if t['name'] == TPL])
elif modo == '--teste-api':
    m = {'from': FROM, 'to': TESTE, 'callbackData': 'teste-sem-07-2026-12-api-18', 'notifyUrl': 'https://n8n.grupoparticipa.app.br/webhook/sem-07-entregas-7d04e6b9f218', 'notifyContentType': 'application/json',
         'content': {'templateName': TPL, 'language': 'pt_BR', 'templateData': {'body': {'placeholders': []}, 'header': {'type': 'IMAGE', 'mediaUrl': IMG}, 'buttons': [{'type': 'URL', 'parameter': SLUG['api-18']}, {'type': 'QUICK_REPLY', 'parameter': 'SEM07_SAIR'}]}}}
    d = j(IB + '/whatsapp/1/message/template', {'bulkId': f'teste-sem-07-2026-12-api-18-{int(time.time())}', 'messages': [m]}, IH, 'POST'); print(d['messages'][0]['status']['groupName'], d['messages'][0]['messageId'])
elif modo == '--email-rascunho':
    I = json.load(open(IDS)) if os.path.exists(IDS) else {}
    if 'email-20' not in I:
        m = v1('message_add', {'format': 'html', 'subject': E[4], 'fromemail': 'apoio@advmais.com', 'fromname': 'Elaine Montenegro', 'reply2': 'apoio@advmais.com', 'priority': '3', 'charset': 'utf-8', 'encoding': 'quoted-printable', 'htmlconstructor': 'editor', 'html': DE.corpo('E003'), 'textconstructor': 'external', 'preheader_text': E[5], 'p[732]': '732'})['id']
        v3(f'messages/{m}', {'message': {'preheader_text': E[5]}}, 'PUT')
        r = v1('campaign_create', {'type': 'single', 'name': NOME + ' (rascunho)', 'status': '0', 'public': '0', 'tracklinks': 'all', 'trackreads': '1', 'htmlunsub': '1', 'sdate': '2026-11-26 23:59:00', 'p[732]': '732', f'm[{m}]': '100'})
        assert r.get('id'), r; I['email-20'] = [r['id'], m]; json.dump(I, open(IDS, 'w'))
    cid, mid = I['email-20']; m = v3(f'messages/{mid}')['message']; print('rascunho', cid, 'msg', mid, '|', m['subject'], '|', m['preheader_text'], '| link ok' if SLUG['email-20'] in m['html'] else '| SEM LINK')
elif modo == '--email-teste':
    cid, mid = json.load(open(IDS))['email-20']; print(v1('campaign_send', {'email': 'marcospaulo@advmais.com', 'campaignid': cid, 'messageid': mid, 'type': 'mime', 'action': 'test'}).get('result_message'))
elif modo == '--email-agenda':
    assert not os.path.exists(ST + 'PAUSADO'), 'PAUSADO'; assert time.mktime(time.strptime(QUANDO, '%Y-%m-%d %H:%M')) - time.time() > 600, 'menos de 10 min'
    assert VID in sw_ver()[SLUG['email-20']]['url']; cid, mid = json.load(open(IDS))['email-20']; m = v3(f'messages/{mid}')['message']; assert SLUG['email-20'] in m['html'] and m['subject'] == E[4]
    def existe(): return [x for x in v3('campaigns?limit=15&orders[id]=DESC')['campaigns'] if x['name'] == NOME]
    assert not existe(), 'já existe'
    open(ST + 'email-20.enviado', 'x').write('agendado no AC ' + QUANDO)
    try: r = v1('campaign_create', {'type': 'single', 'name': NOME, 'status': '1', 'public': '0', 'tracklinks': 'all', 'trackreads': '1', 'htmlunsub': '1', 'sdate': QUANDO + ':00', 'p[732]': '732', f'm[{mid}]': '100'}); print(r.get('result_message'))
    except Exception as x: print('erro', repr(x)); time.sleep(20)
    for c in existe(): print(c['id'], 'status', c['status'], c['name'], 'sdate', c['sdate'], 'enviados', c['send_amt'])
