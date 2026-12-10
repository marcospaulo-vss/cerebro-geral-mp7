"""tipo: script · atualizado: 2026-12-10
E-mails do pré-checkout sem compra (artefato do replay, aprovado pelo Arthur): 17h03, 20h57, 23h33.
Lista: aba "pre checkout nao compraram" da planilha do Matheus, menos quem está em "vendas aprovadas" (cruzado no minuto). Dado de lead só no AC, nada no repo.
Ajustes: sem "em até 2x" (parcelamento sem fonte), sem depoimento (autorização não conferida), sem "responda este e-mail".
  --lista | --email      Registro ~/.local/share/sem-07/n4-precheckout.json (só IDs)"""
import json, os, sys, html, subprocess, urllib.request, urllib.parse, time
sys.dont_write_bytecode = True; H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H); sys.path.insert(0, H + '/..')
import envio as E, visual_logo as V
REGF = E.LS + 'n4-precheckout.json'; R = json.load(open(REGF)) if os.path.exists(REGF) else {}
def salva(): json.dump(R, open(REGF, 'w'), indent=1)
RAIZ = '/Users/admcsm/orca/cerebro-geral-mp7'; PL = '1DhCDXMHg2dT7AL5KAO7yXD2VbrmaS_qtvvUT8ecKsaw'
C = os.path.expanduser('~/.config/activecampaign/'); U = open(C + 'base_url').read().strip().rstrip('/'); K = open(C + 'api_key').read().strip()
def v1(ac, d): return json.load(urllib.request.urlopen(urllib.request.Request(f'{U}/admin/api.php?api_action={ac}&api_output=json', data=urllib.parse.urlencode(d).encode(), headers={'Api-Token': K}), timeout=150))
def v3(m, rr, b=None): return json.loads(urllib.request.urlopen(urllib.request.Request(U + '/api/3/' + rr, method=m, data=json.dumps(b).encode() if b else None, headers={'Api-Token': K, 'Content-Type': 'application/json'}), timeout=60).read())
def ler(rng): return json.loads(subprocess.run(['python3', '-I', RAIZ + '/automacao/planilha-local/planilha.py', 'ler', PL, rng], capture_output=True, text=True, cwd=RAIZ).stdout)['r']
LIVE = 'https://www.youtube.com/watch?v=KLq6m5bflKA&utm_source=activecampaign&utm_medium=email&utm_campaign=sem-07-2026-12&utm_content=precheckout-n4-e'
def sv(s): return f'https://guardioesdolegado.com.br/sv/?utm_source=activecampaign&utm_medium=email&utm_campaign=sem-07-2026-12&utm_content={s}'
q = lambda s: html.escape(s, quote=False)
EM = {  # código: (hora, slug, assunto, pré, parágrafos (html), botão, estilo)
 'E051': ('17:03', 'ficou-alguma-pergunta-n4-e', '%FIRSTNAME%, ficou alguma pergunta?', 'Uma decisão da família não se toma no impulso.',
          [q('%FIRSTNAME%, uma decisão sobre o patrimônio da família não se toma no impulso, e eu respeito muito quem para, pensa e conversa em casa antes de decidir.'),
           q('A Sessão de Viabilidade existe justamente para você não decidir no escuro: nela eu e a minha equipe olhamos o patrimônio da sua família e mostramos, com números, se a estrutura faz sentido para vocês e quanto custa cada caminho. E você contrata pela Hotmart, com sete dias para cancelar.'),
           q('Se alguém da sua família ainda não viu o que eu mostrei, hoje às 19h30 vou abrir uma nova oportunidade para ') + f'<a href="{LIVE}" style="color:#0b5d3b;font-weight:700;">vocês assistirem juntos</a>.',
           q('Hoje, até as 23h59, a Sessão de Viabilidade sai por R$ 1.497.')], 'QUERO A MINHA SESSÃO DE VIABILIDADE', 51),
 'E052': ('20:57', 'conversou-com-a-familia-n4-e', '%FIRSTNAME%, conversou com a sua família?', 'Uma decisão de família às vezes leva mais de uma noite.',
          [q('%FIRSTNAME%, eu sei que essa conversa em casa às vezes leva mais de uma noite, e está tudo bem.'),
           q('Quando vocês decidirem, a Sessão de Viabilidade é o primeiro passo: é nela que eu mostro, com os números do patrimônio de vocês, se a estrutura cabe na sua família e quanto custa cada caminho, antes de gastar mais nada.'),
           q('Até as 23h59 de hoje, a Sessão sai por R$ 1.497.')], 'QUERO A MINHA SESSÃO DE VIABILIDADE', 50),
 'E053': ('23:33', 'ainda-da-tempo-sessao-n4-e', '%FIRSTNAME%, ainda dá tempo', 'Faltam 26 minutos.',
          [q('%FIRSTNAME%, você chegou muito perto de dar esse passo pela sua família, e eu quis te escrever uma última vez hoje.'),
           q('Faltam 26 minutos para o valor de R$ 1.497 da Sessão de Viabilidade deixar de valer. Se a conversa em casa já aconteceu, o link é o mesmo de antes.')], 'QUERO A MINHA SESSÃO DE VIABILIDADE', 53),
}
a = sys.argv[1:]
if '--lista' in a:
    nc = ler("'pre checkout nao compraram'!A2:D200"); va = ler("'vendas aprovadas'!D2:D2000")
    comp = {r[0].strip().lower() for r in va if r and r[0]}
    alvo = {}
    for r in nc:
        if len(r) > 2 and '@' in str(r[2]) and r[2].strip().lower() not in comp: alvo[r[2].strip().lower()] = (r[1] or '').split()[0].title() if r[1] else ''
    print('pré-checkout', len(nc), 'compradores na lista de vendas', len(comp), 'alvo', len(alvo))
    if 'lista' not in R:
        l = v3('POST', 'lists', {'list': {'name': '[sem-07-2026-12] PRÉ-CHECKOUT SEM COMPRA · 10/12', 'stringid': 'sem-07-precheckout-sem-compra-1012', 'sender_url': 'https://guardioesdolegado.com.br', 'sender_reminder': 'Você passou pela página da Sessão de Viabilidade.'}})
        R['lista'] = l['list']['id']; salva()
    ok = 0
    for em, nome in alvo.items():
        c = v3('POST', 'contact/sync', {'contact': {'email': em, 'firstName': nome}})['contact']['id']
        v3('POST', 'contactLists', {'contactList': {'list': R['lista'], 'contact': c, 'status': 1}}); ok += 1
    R['contatos'] = ok; salva(); print('lista', R['lista'], 'contatos', ok)
if '--email' in a:
    dest = [x.strip() for x in open(os.path.expanduser('~/.config/teste_emails')) if x.strip()]; l = R['lista']; r = R.setdefault('email', {})
    for c, (h, s, ass, pre, ps, bt, k) in EM.items():
        if c in r: print(c, 'já'); continue
        if not E.futuro(h, 8): print(c, 'perto demais'); continue
        miolo = ''.join(V.p(x) for x in ps) + V.botao(sv(s), bt, k) + V.p('Um beijo no coração. Fique com Deus.<br><b>Dra. Elaine Montenegro</b>')
        corpo = V.pagina(q(ass.replace('%FIRSTNAME%, ', '')), q(pre), miolo, True, c); assert 'replay' not in corpo.lower() and ' aula' not in corpo.lower() and '2x' not in corpo
        d = {'format': 'html', 'subject': ass, 'fromemail': 'apoio@advmais.com', 'fromname': 'Elaine Montenegro', 'reply2': 'apoio@advmais.com', 'priority': '3', 'charset': 'utf-8', 'encoding': 'quoted-printable', 'html': corpo, f'p[{l}]': l}
        m = v1('message_add', d)['id']; v3('PUT', f'messages/{m}', {'message': {'preheader_text': pre}})
        cd = {'type': 'single', 'name': f'[sem-07-2026-12] E-MAIL · {c} · DIA 4 · PRÉ-CHECKOUT SEM COMPRA', 'status': '1', 'public': '0', 'tracklinks': 'all', 'trackreads': '1', 'htmlunsub': '1',
              'sdate': f'2026-12-10 {h}:00', f'm[{m}]': '100', f'p[{l}]': l}
        cp = v1('campaign_create', cd); r[c] = {'hora': h, 'camp': cp.get('id'), 'msg': m}; salva()
        st = v3('GET', f"campaigns/{cp.get('id')}")['campaign']; print(c, r[c], 'status', st['status'], st['sdate'], flush=True)
        for em in dest: v1('campaign_send', {'email': em, 'campaignid': cp.get('id'), 'messageid': m, 'type': 'mime', 'action': 'test'})
