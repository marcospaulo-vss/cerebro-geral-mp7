"""Régua da oferta até 23h59 (09/12, ordem do Marcos 21h): só a oferta de hoje, Sessão de Viabilidade R$ 1.297 em 2x de R$ 672,82 até 23h59; à meia-noite R$ 1.497 (msg do Luis Fernando 18h30).
Links encurtados no Switchy (o.guardioesdolegado.com.br/<slug>) → checkout off=7nbe1v96 com sck por canal e peça. Grupos pelo 0541 (atuais #2 #3 #4 #9; antigos da Elaine por GID), e-mail lista 732.
Horários no múltiplo de 3 antes. Uso: --links | --teste | --agendar. Log ~/.local/share/sem-07/pitch/oferta.jsonl"""
import json, os, sys, time, urllib.parse, urllib.request, urllib.error
ARGS = sys.argv[1:]; sys.dont_write_bytecode = True; D = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(D, '..')); sys.argv = ['x']; import disparos_email as E
DOM = 'o.guardioesdolegado.com.br'; CK = 'https://pay.hotmart.com/M98731987F?off=7nbe1v96&checkoutMode=10&sck='
SRC = {'g': ('sendflow', 'grupo'), 'ga': ('sendflow', 'grupo-antigo'), 'e': ('activecampaign', 'email')}
L = lambda s: f'https://{DOM}/{s}'
GR = {  # 21h52, ordem dele: R$ 1.297 = atendimento prioritário com a Dra., limitado, acaba hoje; 22h, 22h30, 23h, 23h50 → 21:57, 22:27, 22:57, 23:48
 'G070': ('21:57', 'atendimento-prioritario-g', 'atuais',
  "*Por R$ 1.297, a sua Sessão de Viabilidade tem atendimento prioritário comigo.*\n\nAs vagas com essa condição são limitadas, e ela acaba hoje, às 23h59.\n\n"
  "Na Sessão, a gente olha o patrimônio, a família e os desejos, e você sai sabendo se a holding familiar é viável para vocês e qual caminho seguir.\n\n👉 Garanta a sua vaga aqui: {L}"),
 'G073': ('22:27', 'e-para-voce-g', 'atuais',
  "*Ficou com dúvida se a Sessão de Viabilidade é para você?*\n\nEla é para quem tem patrimônio e quer saber, antes de gastar com a estrutura, se a holding familiar faz sentido para a família.\n\n"
  "Por *R$ 1.297*, você tem atendimento prioritário comigo. As vagas são limitadas e essa condição acaba hoje, às 23h59.\n\n👉 Garanta a sua vaga aqui: {L}"),
 'G071': ('22:57', 'acaba-hoje-g', 'atuais',
  "*A condição de R$ 1.297 acaba hoje, às 23h59.*\n\nÉ ela que garante o atendimento prioritário comigo na Sessão de Viabilidade, e as vagas são limitadas. À meia-noite, a Sessão passa para R$ 1.497.\n\n👉 Garanta a sua vaga aqui: {L}"),
 'G071A': ('22:57', 'acaba-hoje-ga', 'antigos',
  "*A condição de R$ 1.297 acaba hoje, às 23h59.*\n\nÉ ela que garante o atendimento prioritário comigo na Sessão de Viabilidade, e as vagas são limitadas. À meia-noite, a Sessão passa para R$ 1.497.\n\n👉 Garanta a sua vaga aqui: {L}"),
 'G072': ('23:48', 'ultimos-minutos-g', 'atuais',
  "*Últimos minutos.*\n\nÀs 23h59 acaba a condição de R$ 1.297 com atendimento prioritário comigo. As vagas são limitadas.\n\n👉 {L}"),
}
EM = {  # id: (hora, slug, assunto, frase de abertura)
 'E041': ('21:57', 'por-onde-comecar-e', '%FIRSTNAME%, a Sessão da sua família está aberta até 23h59',
          'Você viu nas três noites: a etapa mais importante é a primeira. Eu abri essa etapa hoje, ao vivo, e ela fica com este valor só até as 23h59.'),
 'E042': ('23:27', 'ultima-noite-e', 'Às 23h59 termina o valor de R$ 1.297',
          'Faltam poucos minutos: às 23h59 de hoje termina o valor de R$ 1.297. À meia-noite, a Sessão de Viabilidade passa para R$ 1.497.'),
}
def slug_dest(s):  # 21h44, ordem dele: o link leva à página da Sessão (/sv), não ao checkout
    suf = s.rsplit('-', 1)[1]; src, med = SRC[suf]; return f'https://guardioesdolegado.com.br/sv/?utm_source={src}&utm_medium={med}&utm_campaign=sem-07-2026-12&utm_content={s}'
def html(i):
    h, s, ass, abre = EM[i]; b = E.corpo('E022')
    b = b.replace('Você viu nas três noites: a etapa mais importante é a primeira. É ela que eu abri agora, ao vivo.', abre)
    b = b.replace('O valor é R$ 997 à vista ou 12x de R$ 97,14 no cartão. Também dá para pagar por Pix ou boleto, na Hotmart.', 'Hoje o valor é <b>R$ 1.297, em até 2x de R$ 672,82</b>, na Hotmart. Esse valor vale só até hoje, 09/12, às 23h59.')
    b = b.replace('As condições valem até domingo, 13/12, às 23h59. Veja o link oficial na tela da live: https://o.guardioesdolegado.com.br/sessao-aberta-e', 'Para garantir a Sessão da sua família, use o botão abaixo.')
    b = b.replace('https://o.guardioesdolegado.com.br/sessao-aberta-e', L(s)).replace('VER AS CONDIÇÕES AO VIVO', 'QUERO A SESSÃO DA MINHA FAMÍLIA')
    assert abre in b and 'R$ 997' not in b and L(s) in b and 'sessao-aberta-e' not in b, i
    return b
K = open(os.path.expanduser('~/.config/sendflow/api_key')).read().strip(); HS = {'Authorization': 'Bearer ' + K, 'Content-Type': 'application/json', 'User-Agent': 'curl/8.7.1', 'Accept': '*/*'}
def sf(rel, gids, msgs, q=None, opt=None):
    b = {'releaseId': rel, 'accountsFrom': 'accounts', 'accounts': ['KQXPt5wwslHavxEWlJJ7'], 'to': {'type': 'groups', 'ids': gids}, 'data': {'messages': msgs}}
    if q: b['scheduledTo'] = q
    if opt: b['options'] = opt
    try: return json.loads(urllib.request.urlopen(urllib.request.Request('https://sendflow.pro/sendapi/actions/send-messages', json.dumps(b).encode(), HS), timeout=90).read()).get('id')
    except urllib.error.HTTPError as e: return 'ERRO %s %s' % (e.code, e.read().decode()[:200])
txt = lambda i: GR[i][3].replace('{L}', L(GR[i][1]))
C = os.path.expanduser('~/.config/activecampaign/'); U = open(C + 'base_url').read().strip().rstrip('/'); Kac = open(C + 'api_key').read().strip()
v1 = lambda a, d: json.load(urllib.request.urlopen(urllib.request.Request(f'{U}/admin/api.php?api_action={a}&api_output=json', data=urllib.parse.urlencode(d).encode(), headers={'Api-Token': Kac}), timeout=150))
ST = os.path.expanduser('~/.local/share/sem-07/pitch/oferta_ac.json'); S = json.load(open(ST)) if os.path.exists(ST) else {}
def msg_ac(i):
    if i not in S:
        S[i] = v1('message_add', {'format': 'html', 'subject': EM[i][2], 'fromemail': 'apoio@advmais.com', 'fromname': 'Elaine Montenegro', 'reply2': 'apoio@advmais.com', 'priority': '3', 'charset': 'utf-8', 'encoding': 'quoted-printable', 'html': html(i), 'p[732]': '732'})['id']; json.dump(S, open(ST, 'w'))
    return S[i]
LOG = os.path.expanduser('~/.local/share/sem-07/pitch/oferta.jsonl')
if '--links' in ARGS:
    SK = open(os.path.expanduser('~/.config/switchy/api_key')).read().strip()
    for s in [v[1] for v in GR.values()] + [v[1] for v in EM.values()]:
        try: r = json.loads(urllib.request.urlopen(urllib.request.Request('https://api.switchy.io/v1/links/create', json.dumps({'link': {'domain': DOM, 'id': s, 'url': slug_dest(s), 'title': f'sem-07 · oferta 09/12 · {s}', 'tags': ['sem-07-2026-12', 'oferta', 'cpl-3']}}).encode(), {'Api-Authorization': SK, 'Content-Type': 'application/json', 'User-Agent': 'mensageria'}, method='POST'), timeout=60).read()); print(s, 'ok')
        except urllib.error.HTTPError as e: print(s, e.code, e.read().decode()[:100])
        time.sleep(.6)
if '--teste' in ARGS:
    m = [{'type': 'extendedTextMessage', 'message': {'text': '*TESTE · régua da oferta até 23h59 · Seminário Elaine*\nGrupo: 21h57, 22h27, 22h57 (atuais e antigos), 23h48. Atendimento prioritário com a Dra. E-mail: 21h57 e 23h27. Links encurtados no Switchy.'}}]
    for i in GR: m += [{'type': 'extendedTextMessage', 'message': {'text': f'— {i} · {GR[i][0]} · {GR[i][2]} —'}}, {'type': 'extendedTextMessage', 'message': {'text': txt(i)}}]
    print('grupo teste', sf('JdyS5RoWxQk57twFG9Im', ['120363409772085182'], m))
    TE = os.path.expanduser('~/.config/teste_emails'); dest = [x.strip() for x in open(TE) if x.strip()] if os.path.exists(TE) else ['marcospaulo@advmais.com']
    for i in EM:
        mid = msg_ac(i); c = v1('campaign_create', {'type': 'single', 'name': f'[sem-07-2026-12] E-MAIL · {i} · OFERTA · TESTE', 'status': '0', 'public': '0', 'tracklinks': 'all', 'trackreads': '1', 'htmlunsub': '1', 'sdate': '2026-12-31 23:59:00', 'p[732]': '732', f'm[{mid}]': '100'})['id']
        for em in dest: print('e-mail teste', i, em.split('@')[0], v1('campaign_send', {'email': em, 'campaignid': c, 'messageid': mid, 'type': 'mime', 'action': 'test'}).get('result_message'))
if '--agendar' in ARGS:
    feito = open(LOG).read() if os.path.exists(LOG) else ''; ARGS2 = [x for x in ARGS if x.startswith('G')]
    Mp = json.load(open(os.path.expanduser('~/.local/share/sem07-mql/grupos_mapa.json'))); adm = {g['gid']: g['admins'] for r in Mp.values() for g in r}; pl = {}
    for x in json.load(open(os.path.expanduser('~/.local/share/sem-07/artes-grupos/plano.json'))):
        if x['pub'] == 'elaine': [pl.setdefault(x['release'], []).append(g) for g in x['gids'] if '0541' in adm.get(g, [])]
    OPT = {'shippingSpeed': 'custom', 'customShippingSpeed': {'min': 15, 'max': 30}, 'customChunkSize': 20, 'customChunkIntervalRange': {'min': 1, 'max': 2}}
    for i, (h, s, pub, _) in GR.items():
        if ARGS2 and i not in ARGS2: continue
        q = f'2026-12-09T{h}:00-03:00'; m = [{'type': 'extendedTextMessage', 'message': {'text': txt(i)}}]
        alvos = [('5cA6PdsKDaji6deogBmc', ['120363413175419598', '120363434308584964', '120363412733832542', '120363431884080864'], None)] if pub == 'atuais' else [(r, g, OPT) for r, g in pl.items()]
        for rel, g, opt in alvos:
            if f'"{i}|{rel}"' in feito: print('já', i, rel); continue
            r = sf(rel, g, m, q, opt); open(LOG, 'a').write(json.dumps({'k': f'{i}|{rel}', 'peca': i, 'hora': h, 'grupos': len(g), 'acao': r}) + '\n'); print(i, h, rel[:4], len(g), r, flush=True); time.sleep(4)
    for i, (h, s, ass, _) in EM.items():
        if f'"{i}|ac"' in feito: print('já', i); continue
        mid = msg_ac(i); r = v1('campaign_create', {'type': 'single', 'name': f'[sem-07-2026-12] E-MAIL · {i} · OFERTA {h}', 'status': '1', 'public': '0', 'tracklinks': 'all', 'trackreads': '1', 'htmlunsub': '1', 'sdate': f'2026-12-09 {h}:00', 'p[732]': '732', f'm[{mid}]': '100'})
        open(LOG, 'a').write(json.dumps({'k': f'{i}|ac', 'peca': i, 'hora': h, 'campanha': r.get('id')}) + '\n'); print(i, h, r.get('result_message'), r.get('id'))
