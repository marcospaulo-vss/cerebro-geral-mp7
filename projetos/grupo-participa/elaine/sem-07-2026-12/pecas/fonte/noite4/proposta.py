"""tipo: script · atualizado: 2026-12-10
Proposta do artefato "Mensageria do replay · Seminário da Dra. Elaine · 10/12" (ordem do Marcos Paulo 14h35: agendar a proposta).
Só as peças completas: depoimentos (sem vídeo/autorização), e-mails do pré-checkout e do chat (sem lista) e o template novo da API ficam pendentes.
Grupos do Seminário (0541): carrinho 20h57–23h57. Grupos antigos Elaine (47, 0541 por GID) e Prof. Marcio (114, 6247): 15h57–23h57 com GIF do horário.
E-mails (AC): 15h27 e 19h27 MQL 744; 21h03, 22h27, 23h27 listas 732+744. Links: Switchy próprio por peça (-g, -ga, -gm, -e); convite → grupo do Seminário
até sair o link da transmissão (depois PUT para a live); oferta → página /sv. Mantidas do plano (grupos 15h57–20h27, e-mails 18h27/19h27, API 18h27) seguem como estavam.
  --links | --teste | --grupos | --email      Registro ~/.local/share/sem-07/n4-proposta.json"""
import json, os, sys, time, re, html, urllib.request, urllib.error, urllib.parse, datetime as dt
sys.dont_write_bytecode = True; H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H); sys.path.insert(0, H + '/..')
import envio as E
REG = E.LS + 'n4-proposta.json'; R = json.load(open(REG)) if os.path.exists(REG) else {}
def salva(): json.dump(R, open(REG, 'w'), indent=1, ensure_ascii=False)
OF = 'https://guardioesdolegado.com.br/sv/'; GR = 'https://sndflw.com/i/seminario-2026-12'
CK = '[LINK DO CHECKOUT R$ 1.497]'; RP = '[LINK DO REPLAY]'
# (hora, slug-base, gif do horário, texto Elaine antigos, texto Marcio antigos, texto grupos Seminário ou None)
P = [
('16:57', 'quem-decide-com-voce-n4', 'G072',
 "Guardião do legado, *essa decisão não se toma sozinho*. Se tem alguém na sua família que precisa ver o que eu vou mostrar hoje às 19h30, o seu marido, a sua esposa, um filho, encaminhe esta mensagem para essa pessoa agora.\n\n" + RP,
 "Uma decisão sobre o patrimônio da família não se toma sozinho. Se tem alguém em casa que precisa ver o encontro que a Dra. Elaine vai abrir hoje às 19h30, o marido, a esposa, um filho, encaminhe esta mensagem para essa pessoa.\n\n" + RP, None),
('18:27', 'abre-as-19h30-n4', 'G073',
 "Hoje, às 19h30, vou abrir a sala do último encontro do Seminário, aquele em que eu mostro a solução. Separe esse tempo, chame quem decide com você em casa e *deixe o link aberto*.\n\n" + RP,
 "Hoje, às 19h30, a Dra. Elaine vai abrir a sala do último encontro do Seminário, aquele em que ela mostra a solução para a família não passar pelo inventário.\n\n" + RP, None),
('18:57', 'sala-aberta-n4', 'G074',
 "A sala já está aberta, e às 19h30 eu começo. Entre agora para não perder o começo, porque é nele que eu mostro *quanto um inventário pode custar para a sua família*.\n\n" + RP,
 "A sala do encontro da Dra. Elaine já está aberta e começa às 19h30.\n\n" + RP, None),
('19:27', 'comeca-agora-n4', 'G076',
 "Daqui a três minutos vou abrir a sala do último encontro do Seminário, o da solução. Se você quer que a sua família passe longe do inventário, *entre agora*.\n\n" + RP,
 "Começa às 19h30, daqui a três minutos, o último encontro do Seminário da Dra. Elaine Montenegro, sobre como proteger o patrimônio da família do inventário e da reforma tributária.\n\n" + RP, None),
('19:57', 'ainda-da-tempo-entrar-n4', 'G077',
 "Começamos há meia hora, e ainda dá tempo de entrar. A parte em que eu mostro *como saber se a solução cabe na sua família* ainda vai chegar.\n\n" + RP,
 "O encontro da Dra. Elaine começou há meia hora, e ainda dá tempo de entrar.\n\n" + RP, None),
('20:27', 'patrimonio-pequeno-n4', 'G078',
 "Uma pergunta que sempre aparece é se isso serve para quem tem um patrimônio pequeno. A resposta honesta é que quem tem menos costuma ser quem mais sente um inventário, porque a família precisa vender um bem com pressa para pagar o processo, e é para isso que existe a *Sessão de Viabilidade*: saber, com números, se faz sentido para a sua família.\n\n" + RP,
 "Uma pergunta que sempre aparece é se isso serve para quem tem um patrimônio pequeno. Quem tem menos costuma ser quem mais sente um inventário, porque a família precisa vender um bem com pressa para pagar o processo, e é disso que a Dra. Elaine está falando agora.\n\n" + RP, None),
('20:57', 'sessao-ate-23h59-n4', 'O2057',
 "Hoje, no último encontro do Seminário, eu apresentei a *Sessão de Viabilidade*, em que eu e a minha equipe olhamos o patrimônio da sua família e mostramos, com números, se a estrutura faz sentido para vocês e quanto custa cada caminho.\n\n*Até as 23h59 de hoje, a Sessão sai por R$ 1.497.* O link é este: " + CK,
 "*Aviso aos participantes deste grupo*\n\nNo encontro de hoje, a Dra. Elaine apresentou a Sessão de Viabilidade, em que ela e a equipe do escritório olham o patrimônio da família e mostram, com números, se a estrutura faz sentido e quanto custa cada caminho. Até as 23h59 de hoje, a Sessão sai por *R$ 1.497*: " + CK,
 "Quem está assistindo agora já viu o que eu apresentei: a *Sessão de Viabilidade*, em que eu e a minha equipe olhamos o patrimônio da sua família e mostramos, com números, se a estrutura faz sentido para vocês e quanto custa cada caminho.\n\n*Até as 23h59 de hoje, a Sessão sai por R$ 1.497.* O link é este: " + CK),
('21:27', 'obrigada-guardiao-n4', 'O2127',
 "Obrigada a cada guardião do legado que esteve comigo esta noite. Quem já decidiu proteger a família vai receber o contato da minha equipe para marcar a Sessão de Viabilidade.\n\nPara quem ainda está pensando, *o valor de R$ 1.497 vale até as 23h59 de hoje*: " + CK,
 "Para quem perguntou: a Sessão de Viabilidade da Dra. Elaine, apresentada no encontro de hoje, está a *R$ 1.497 até as 23h59 de hoje*. O link é este: " + CK,
 "Obrigada a cada guardião do legado que ficou comigo esta noite. Quem já decidiu proteger a família vai receber o contato da minha equipe para marcar a Sessão de Viabilidade.\n\nPara quem ainda está conversando em casa, *o valor de R$ 1.497 vale até as 23h59 de hoje*, e o link é este: " + CK),
('21:57', 'conversar-em-casa-n4', 'O2157',
 "Se você está esperando conversar com o seu marido, a sua esposa ou os filhos, faça isso hoje, porque *essa decisão não se toma sozinho*. A Sessão de Viabilidade é o lugar certo para essa conversa, com os números do patrimônio de vocês na mesa.\n\nR$ 1.497 até as 23h59 de hoje: " + CK,
 "Uma decisão sobre o patrimônio não se toma sozinho. Se você quer levar essa conversa para casa com os números na mesa, a Sessão de Viabilidade da Dra. Elaine está a R$ 1.497 até as 23h59 de hoje: " + CK,
 "Se você está esperando conversar com o seu marido, a sua esposa ou os filhos, faça isso hoje, porque *essa decisão não se toma sozinho*. A Sessão de Viabilidade é o lugar certo para essa conversa, com os números do patrimônio de vocês na mesa.\n\nR$ 1.497 até as 23h59 de hoje: " + CK),
('22:27', 'numero-do-inventario-n4', 'O2227',
 "Pense no que um inventário levaria da sua família, que pode chegar a 20% a 40% do patrimônio. Perto desse número, a Sessão de Viabilidade é o preço de saber, *antes de gastar mais nada*, se a estrutura cabe na sua família.\n\nR$ 1.497 até as 23h59 de hoje: " + CK,
 "Um inventário pode levar de 20% a 40% do patrimônio de uma família. A Sessão de Viabilidade da Dra. Elaine mostra, antes de gastar mais nada, se a estrutura cabe na sua. R$ 1.497 até as 23h59 de hoje: " + CK,
 "Pense no que um inventário levaria da sua família, que pode chegar a 20% a 40% do patrimônio. Perto desse número, a Sessão de Viabilidade é o preço de saber, *antes de gastar mais nada*, se a estrutura cabe na sua família.\n\nR$ 1.497 até as 23h59 de hoje: " + CK),
('22:57', 'pouco-mais-de-uma-hora-n4', 'O2257',
 "Falta pouco mais de uma hora para o valor de R$ 1.497 deixar de valer. O que mais dói numa família não é o imposto, é ver os filhos deixarem de se falar, e *quem resolve em vida escolhe como*, enquanto quem deixa para depois deixa essa escolha para o inventário.\n\n" + CK,
 "Falta pouco mais de uma hora para o valor de R$ 1.497 da Sessão de Viabilidade da Dra. Elaine deixar de valer: " + CK,
 "Falta pouco mais de uma hora para o valor de R$ 1.497 deixar de valer. O que mais dói numa família não é o imposto, é ver os filhos deixarem de se falar, e *quem resolve em vida escolhe como*, enquanto quem deixa para depois deixa essa escolha para o inventário.\n\n" + CK),
('23:27', 'faltam-30-minutos-n4', 'O2327',
 "Faltam 30 minutos. Lembra da família que contou que o pai \"hoje dorme mais tranquilo\"? Essa tranquilidade começou com uma decisão, e a sua pode ser tomada *até as 23h59 de hoje*, por R$ 1.497.\n\n" + CK + "\n\n_Resultados individuais. Não são promessa de resultado._",
 "Faltam 30 minutos para o valor de R$ 1.497 da Sessão de Viabilidade da Dra. Elaine deixar de valer: " + CK,
 "Faltam 30 minutos. Lembra da família que contou que o pai \"hoje dorme mais tranquilo\"? Essa tranquilidade começou com uma decisão, e a sua pode ser tomada *até as 23h59 de hoje*, por R$ 1.497.\n\n" + CK + "\n\n_Resultados individuais. Não são promessa de resultado._"),
('23:42', 'faltam-17-minutos-n4', 'O2342',
 "Faltam 17 minutos para o valor de *R$ 1.497* deixar de valer. Se você já sabe que precisa resolver isso pela sua família, *não deixe para amanhã*.\n\n" + CK,
 "Faltam 17 minutos para o valor de R$ 1.497 da Sessão de Viabilidade da Dra. Elaine deixar de valer: " + CK,
 "Faltam 17 minutos para o valor de *R$ 1.497* deixar de valer. Se você já sabe que precisa resolver isso pela sua família, *não deixe para amanhã*.\n\n" + CK),
('23:57', 'faltam-dois-minutos-n4', 'O2357',
 "Faltam dois minutos. Obrigada a cada guardião do legado que decidiu cuidar da família hoje. Um beijo no coração de cada um de vocês. Fiquem com Deus.\n\n" + CK,
 "Faltam dois minutos para o valor de R$ 1.497 da Sessão de Viabilidade da Dra. Elaine deixar de valer: " + CK,
 "Faltam dois minutos. Obrigada a cada guardião do legado que decidiu cuidar da família hoje. Um beijo no coração de cada um de vocês. Fiquem com Deus.\n\n" + CK),
]
ENQ = ('15:57', 'G071', 'O que mais te preocupa quando você pensa no patrimônio da sua família?', ['Os filhos brigarem pela herança', 'O custo e a demora de um inventário', 'O imposto subir com a reforma tributária', 'Não saber por onde começar'])
EM = {  # código: (hora, listas, slug, assunto, pré, parágrafos, botão, oferta?)
 'E046': ('15:27', ['744'], 'ainda-no-seu-cpf-n4-e', '%FIRSTNAME%, ainda está tudo no seu CPF?', 'Testamento, doação e seguro de vida não evitam o inventário.',
          ['%FIRSTNAME%, você se inscreveu em um dos meus seminários, e talvez a vida tenha levado essa decisão para depois. Acontece com quase todo mundo, e é justamente por isso que eu estou te escrevendo hoje.',
           'Nesta semana eu fiz um novo Seminário de Estruturação Patrimonial da Família, já com o que muda com a reforma tributária. O imposto sobre herança e doação tende a subir, e quem deixa tudo no próprio nome descobre tarde que testamento, doação e seguro de vida não evitam o inventário.',
           'Hoje, às 19h30, vou abrir uma nova oportunidade para você assistir ao último encontro, aquele em que eu mostro a solução. Se você puder, assista com quem decide isso com você em casa.'], 'QUERO ASSISTIR HOJE ÀS 19H30', False),
 'E047': ('19:27', ['744'], 'a-sala-abriu-n4-e', '%FIRSTNAME%, a sala abriu', 'Assista com quem decide com você em casa.',
          ['%FIRSTNAME%, daqui a três minutos vou abrir a sala do último encontro do Seminário de Estruturação Patrimonial da Família, aquele em que eu mostro como a sua família pode passar longe do inventário.',
           'Chame quem decide isso com você e entre agora.'], 'ENTRAR AGORA', False),
 'E048': ('21:03', ['732', '744'], 'chegou-ao-fim-n4-e', '%FIRSTNAME%, você chegou ao fim do encontro?', 'O que eu apresentei no fim do último encontro.',
          ['%FIRSTNAME%, hoje, no fim do último encontro do Seminário, eu apresentei a Sessão de Viabilidade, em que eu e a minha equipe olhamos o patrimônio da sua família e mostramos, com números, se a estrutura faz sentido para vocês e quanto custa cada caminho.',
           'Eu insisto nela porque o que mais dói numa família não é o imposto, é ver os filhos deixarem de se falar depois de um inventário, e a reforma tributária tirou o "um dia eu resolvo" da mesa.',
           'Até as 23h59 de hoje, a Sessão sai por R$ 1.497.'], 'QUERO A MINHA SESSÃO DE VIABILIDADE', True),
 'E049': ('22:27', ['732', '744'], 'quanto-o-inventario-n4-e', '%FIRSTNAME%, quanto o inventário levaria da sua família?', 'Perto desse número, a Sessão é o preço de saber.',
          ['%FIRSTNAME%, um inventário pode levar de 20% a 40% do patrimônio de uma família, e muitas vezes a família precisa vender um bem com pressa, abaixo do valor, só para pagar o processo.',
           'Perto desse número, a Sessão de Viabilidade é o preço de saber, antes de gastar mais nada, se a estrutura cabe na sua família e quanto custa cada caminho.',
           'O valor de R$ 1.497 vale até as 23h59 de hoje.'], 'QUERO A MINHA SESSÃO DE VIABILIDADE', True),
 'E050': ('23:27', ['732', '744'], 'deixar-para-depois-n4-e', '%FIRSTNAME%, você vai deixar para depois?', 'Quem resolve em vida escolhe como.',
          ['%FIRSTNAME%, faltam 30 minutos para o valor de R$ 1.497 da Sessão de Viabilidade deixar de valer.',
           'Eu sei que a vida empurra essa decisão para depois, mas quem resolve em vida escolhe como a família vai seguir, e quem deixa para depois deixa essa escolha para o inventário.'], 'QUERO A MINHA SESSÃO DE VIABILIDADE', True),
}
def link(slug): return 'https://' + E.DOM + '/' + slug
def destino(slug, oferta):
    med = {'g': 'grupo', 'ga': 'grupo-antigo', 'gm': 'grupo-antigo', 'e': 'email'}[slug.rsplit('-', 1)[1]]; src = 'activecampaign' if med == 'email' else 'sendflow'
    return f"{OF if oferta else GR}?utm_source={src}&utm_medium={med}&utm_campaign=sem-07-2026-12&utm_content={slug}"
def texto(t, slug): return t.replace(CK, link(slug)).replace(RP, link(slug))
def slugs():
    s = {}
    for h, b, g, te, tm, ts in P:
        of = CK in te
        s[b + '-ga'] = of; s[b + '-gm'] = of
        if ts: s[b + '-g'] = of
    for c, v in EM.items(): s[v[2]] = v[7]
    return s
def gm(h, b, g, t, suf):
    s = b + '-' + suf; c = texto(t, s); assert '[' not in c, c
    return [{'type': 'videoMessage', 'message': {'video': {'url': E.VID[g]}, 'gifPlayback': True, 'caption': c}}] if g else [{'type': 'extendedTextMessage', 'message': {'text': c}}]
def enq(): return [{'type': 'videoMessage', 'message': {'video': {'url': E.VID[ENQ[1]]}, 'gifPlayback': True, 'caption': '*' + ENQ[2] + '*\nVote aqui embaixo. 👇'}},
                   {'type': 'pollMessage', 'message': {'poll': {'name': ENQ[2], 'values': ENQ[3], 'selectableCount': 1}}}]
def plano_elaine():
    M = json.load(open(os.path.expanduser('~/.local/share/sem07-mql/grupos_mapa.json'))); adm = {g['gid']: g['admins'] for v in M.values() for g in v}; pl = {}
    for x in json.load(open(E.LS + 'artes-grupos/plano.json')):
        if x['pub'] == 'elaine':
            for g in x['gids']:
                if '0541' in adm.get(g, []): pl.setdefault(x['release'], []).append(g)
    return pl
a = sys.argv[1]
if a == '--links':
    WK = open(os.path.expanduser('~/.config/switchy/api_key')).read().strip(); WH = {'Api-Authorization': WK, 'Content-Type': 'application/json', 'User-Agent': 'mensageria'}
    for s, of in slugs().items():
        b = {'link': {'domain': E.DOM, 'id': s, 'url': destino(s, of), 'title': f'sem-07 · dia 4 · proposta · {s}', 'tags': ['sem-07-2026-12', 'cpl-4']}}
        try: urllib.request.urlopen(urllib.request.Request('https://api.switchy.io/v1/links/create', json.dumps(b).encode(), WH), timeout=60).read(); print('ok', s)
        except urllib.error.HTTPError as e: print(s, e.code, e.read().decode()[:100])
        time.sleep(.6)
elif a == '--teste':
    m = [{'type': 'extendedTextMessage', 'message': {'text': '*TESTE · proposta do replay · Dia 4*\nVersão grupos antigos Elaine (-ga), Prof. Marcio (-gm) e grupos do Seminário (-g), na ordem do horário.'}}, {'type': 'extendedTextMessage', 'message': {'text': '— 15:57 · enquete · antigos —'}}] + enq()
    for h, b, g, te, tm, ts in P:
        for nome, t, suf in (('antigos Elaine', te, 'ga'), ('antigos Marcio', tm, 'gm'), ('grupos Seminário', ts, 'g')):
            if t: m += [{'type': 'extendedTextMessage', 'message': {'text': f'— {h} · {nome} —'}}] + gm(h, b, g, t, suf)
    print('teste', E.envio(E.CONT, E.CONT_G, m, lento=False))
elif a == '--grupos':
    r = R.setdefault('grupos', {}); pl = plano_elaine(); print('elaine', sum(map(len, pl.values())))
    C6247 = 'vVoude95IiyDikOvb9fI'; RELS_M = ['Aza66b4GAbVYCmkUn36d', 'LHJPvvC17tbOtjqc7za4']
    itens = [(ENQ[0], 'enquete', None, enq, enq, None)] + [(h, b, g, (lambda h=h, b=b, g=g, te=te: gm(h, b, g, te, 'ga')), (lambda h=h, b=b, g=g, tm=tm: gm(h, b, g, tm, 'gm')), (ts and (lambda h=h, b=b, g=g, ts=ts: gm(h, b, g, ts, 'g')))) for h, b, g, te, tm, ts in P]
    for h, b, g, fe, fm, fs in itens:
        if not E.futuro(h): print(h, b, 'perto demais'); continue
        if fs and f'{b}-sem' not in r:
            t = E.envio(E.CONT, E.CONT_G, [{'type': 'extendedTextMessage', 'message': {'text': f'— TESTE {h} · grupos do Seminário · sai em 5 min —'}}] + fs(), E.iso(h, 5), lento=False); time.sleep(4)
            r[f'{b}-sem'] = {'hora': h, 'teste': t, 'acao': E.envio(E.REL, E.GRUPOS, fs(), E.iso(h))}; salva(); print(b, 'sem', r[f'{b}-sem'], flush=True); time.sleep(4)
        for rel, gids in pl.items():
            k = f'{b}-ela-{rel}'
            if k in r: continue
            bd = {'releaseId': rel, 'accountsFrom': 'accounts', 'accounts': [E.C0541], 'to': {'type': 'groups', 'ids': gids}, 'data': {'messages': fe()}, 'scheduledTo': E.iso(h),
                  'options': {'shippingSpeed': 'custom', 'customShippingSpeed': {'min': 15, 'max': 30}, 'customChunkSize': 20, 'customChunkIntervalRange': {'min': 1, 'max': 2}}}
            r[k] = {'hora': h, 'grupos': len(gids), 'acao': E.sf('actions/send-messages', bd).get('id')}; salva(); print(k, r[k], flush=True); time.sleep(4)
        for rel in RELS_M:
            k = f'{b}-mar-{rel}'
            if k in r: continue
            bd = {'releaseId': rel, 'accountsFrom': 'accounts', 'accounts': [C6247], 'to': {'type': 'release', 'ids': [rel]}, 'data': {'messages': fm()}, 'scheduledTo': E.iso(h),
                  'options': {'shippingSpeed': 'custom', 'customShippingSpeed': {'min': 30, 'max': 50}}}
            r[k] = {'hora': h, 'acao': E.sf('actions/send-messages', bd).get('id')}; salva(); print(k, r[k], flush=True); time.sleep(5)
elif a == '--email':
    import visual_logo as V
    C = os.path.expanduser('~/.config/activecampaign/'); U = open(C + 'base_url').read().strip().rstrip('/'); K2 = open(C + 'api_key').read().strip()
    def v1(ac, d): return json.load(urllib.request.urlopen(urllib.request.Request(f'{U}/admin/api.php?api_action={ac}&api_output=json', data=urllib.parse.urlencode(d).encode(), headers={'Api-Token': K2}), timeout=150))
    def v3(m, rr, b=None): return json.loads(urllib.request.urlopen(urllib.request.Request(U + '/api/3/' + rr, method=m, data=json.dumps(b).encode() if b else None, headers={'Api-Token': K2, 'Content-Type': 'application/json'}), timeout=60).read())
    q = lambda s: html.escape(s, quote=False)
    r = R.setdefault('email', {}); dest = [x.strip() for x in open(os.path.expanduser('~/.config/teste_emails')) if x.strip()]
    for c, (h, listas, s, ass, pre, ps, bt, of) in EM.items():
        if c in r: print(c, 'já'); continue
        if not E.futuro(h, 8): print(c, 'perto demais'); continue
        extra = [] if of else ['O link de acesso sai no grupo do Seminário. Para receber o link, entre pelo botão abaixo.']
        miolo = ''.join(V.p(q(x)) for x in ps + extra) + V.botao(link(s), bt, int(c[1:])) + V.p('Um beijo no coração. Fique com Deus.<br><b>Dra. Elaine Montenegro</b>')
        corpo = V.pagina(q(ass.replace('%FIRSTNAME%, ', '')), q(pre), miolo, True, c); assert 'replay' not in corpo.lower() and ' aula' not in corpo.lower()
        d = {'format': 'html', 'subject': ass, 'fromemail': 'apoio@advmais.com', 'fromname': 'Elaine Montenegro', 'reply2': 'apoio@advmais.com', 'priority': '3', 'charset': 'utf-8', 'encoding': 'quoted-printable', 'html': corpo}
        for l in listas: d[f'p[{l}]'] = l
        m = v1('message_add', d)['id']; v3('PUT', f'messages/{m}', {'message': {'preheader_text': pre}})
        cd = {'type': 'single', 'name': f'[sem-07-2026-12] E-MAIL · {c} · DIA 4 · PROPOSTA REPLAY', 'status': '1', 'public': '0', 'tracklinks': 'all', 'trackreads': '1', 'htmlunsub': '1',
              'sdate': f'2026-12-10 {h}:00', f'm[{m}]': '100'}
        for l in listas: cd[f'p[{l}]'] = l
        cp = v1('campaign_create', cd); r[c] = {'hora': h, 'listas': listas, 'camp': cp.get('id'), 'msg': m, 'r': cp.get('result_message')}; salva()
        st = v3('GET', f"campaigns/{cp.get('id')}")['campaign']; print(c, r[c], 'status', st['status'], st['sdate'], flush=True)
        for em in dest: v1('campaign_send', {'email': em, 'campaignid': cp.get('id'), 'messageid': m, 'type': 'mime', 'action': 'test'})
