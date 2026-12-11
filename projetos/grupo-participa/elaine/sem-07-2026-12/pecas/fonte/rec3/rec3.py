"""Recuperação por etapa (30/11 ~15h45, ordem do Marcos Paulo), pelos públicos do quadro "O que fazer agora" do painel (agrega.js, real.seg):
  api-56 (A063) chegou e não leu   → "o que muda para a sua família", 18h
  api-57 (A064) leu e não tocou    → história da família do seu Carlos (caso do roteiro do CPL 2), assim que aprovar
  api-58 (A065) tocou e não entrou → convite direto do grupo (#3, o de folga), assim que aprovar
  (quem não recebeu nenhuma API fica para depois, ordem dele)
Um botão só (URL), imagem no cabeçalho, Utilidade. Tira equipe, quem apertou Sair, 1203 e quem já recebeu a peça. Lista refeita no minuto do envio.
Uso (raiz do repo): python3 -I rec3.py --links | --submeter | --ver | --contar | <api-NN> --teste|--envio"""
import hashlib, json, os, re, subprocess, sys, time, urllib.request, urllib.error
sys.dont_write_bytecode = True
IB, IK = os.environ['INFOBIP_BASE_URL'], os.environ['INFOBIP_API_KEY']; ler = lambda f: open(os.path.expanduser(f)).read().strip()
FROM, TESTE, NK, SK = ler('~/.config/infobip/remetente_1864'), re.sub(r'\D', '', ler('~/.config/infobip/teste_1203')), ler('~/.config/n8n/api_key'), ler('~/.config/switchy/api_key')
H = {'Authorization': 'App ' + IK, 'Content-Type': 'application/json', 'Accept': 'application/json'}; TAG = 'sem-07-2026-12'
B = 'https://o.guardioesdolegado.com.br/'; DOM = 'o.guardioesdolegado.com.br'
G = 'https://gist.githubusercontent.com/marcospaulo-vss/3312c56862fb4a2408f438a48d522eb0/raw/'
GRUPO = 'https://sndflw.com/i/seminario-2026-12?utm_campaign=sem-07-2026-12&utm_source=infobip&utm_medium=api&utm_content='
CONVITE_3 = 'https://chat.whatsapp.com/BavIAvUCjip9OmithTYzzc'  # grupo #3 (folga, 7 pessoas em 30/11 15h42); o #2 está com 437
ASS = '\n\nDra. Elaine Montenegro'
# código: (id, segmento, template, botão, slug, destino, arte, texto)
INSC = 'Aviso da sua inscrição no meu Seminário de Estruturação Patrimonial da Família: dias 7, 8 e 9 de dezembro, às 19h30 (horário de Brasília), pelo YouTube.\n\n'
PECA = {
 'api-56': ('A063', 'naoLeu', 'sem_07_2026_12_rec_familia_u1', 'Entrar no grupo', 'o-que-muda-ap', GRUPO + 'api-56', 'sem_07_rec_familia.jpg',
   'O que muda para a sua família: eu vou mostrar como o que você construiu chega aos seus filhos sem inventário, sem conta bloqueada e sem venda com pressa.\n\n'
   'Aviso da sua inscrição no meu Seminário de Estruturação Patrimonial da Família: dias 7, 8 e 9 de dezembro, às 19h30 (horário de Brasília). O link de acesso de cada noite é enviado somente no grupo do WhatsApp.' + ASS),
 'api-57': ('A064', 'leuNaoTocou', 'sem_07_2026_12_rec_carlos_u2', 'Entrar no grupo', 'seu-carlos-ap', GRUPO + 'api-57', 'sem_07_rec_carlos.jpg',
   INSC + 'Programação: dia 8, como evitar o inventário e proteger o patrimônio da família.\n\n'
   'Caso ainda não tenha entrado no grupo oficial do WhatsApp, toque em Entrar no grupo: o link de acesso de cada noite é enviado somente lá.' + ASS),  # u1 (história do seu Carlos) virou Marketing 16h08
 'api-58': ('A065', 'tocouNaoEntrou', 'sem_07_2026_12_rec_convite_u2', 'Abrir o convite', 'convite-direto-ap', CONVITE_3, 'sem_07_rec_convite.jpg',
   INSC + 'Caso a sua entrada no grupo oficial do WhatsApp não tenha sido concluída, o botão Abrir o convite abre o grupo direto. O link de acesso de cada noite é enviado somente lá.' + ASS),  # u1 ("vi que você tentou") virou Marketing 16h06
}
def get(u, h): return json.load(urllib.request.urlopen(urllib.request.Request(u, headers=h), timeout=90))
def post(u, b, h, m='POST'): return json.load(urllib.request.urlopen(urllib.request.Request(u, data=json.dumps(b).encode(), method=m, headers=h), timeout=90))
def norm(t):
    t = re.sub(r'\D', '', str(t or '')).lstrip('0')
    if len(t) in (10, 11): t = '55' + t
    if len(t) == 12 and t.startswith('55') and t[4] in '6789': t = t[:4] + '9' + t[4:]
    return t if len(t) == 13 and t.startswith('55') and t[4] == '9' else ''
k8 = lambda t: re.sub(r'\D', '', str(t or ''))[-8:]  # o painel cruza pelo fim do número (8 dígitos)
def tabela(i):
    o, c = [], ''
    while True:
        d = get(f'https://n8n.grupoparticipa.app.br/api/v1/data-tables/{i}/rows?limit=250' + (f'&cursor={c}' if c else ''), {'X-N8N-API-KEY': NK}); o += d['data']; c = d.get('nextCursor')
        if not c: return o
SH = {'Api-Authorization': SK, 'Content-Type': 'application/json', 'User-Agent': 'mensageria'}
def links_ver(ids): return {l['id']: l for l in post('https://graphql.switchy.io/v1/graphql', {'query': 'query($i:[String!]){links(where:{domain:{_eq:"%s"},id:{_in:$i}}){id uniq url clicks}}' % DOM, 'variables': {'i': ids}}, SH)['data']['links']}
def tpls(): return {t['name']: t for t in get(f'{IB}/whatsapp/2/senders/{FROM}/templates', H)['templates'] if t['name'].startswith('sem_07_2026_12_rec_')}
def segmentos():
    """Mesma regra do painel (agrega.js): inscrito fora do grupo agora → 1ª etapa que falhou."""
    r = json.loads(subprocess.run(['python3', '-I', 'automacao/planilha-local/planilha.py', 'ler', '1KV_yHcwpNgvRlCgPFVcIy6TDxj0YBCSOX0_Isq-nDAQ', 'Leads!A2:L3000'], capture_output=True, text=True).stdout)['r']
    insc = {}
    for l in r:
        if len(l) > 3 and not str(l[1]).lower().startswith('teste') and norm(l[3]): insc.setdefault(k8(norm(l[3])), norm(l[3]))
    eq = {k8(norm(x)) for x in json.loads([x for x in tabela('5pmeWE93C18XDlhE') if x['chave'] == 'equipe'][0]['valor'])}
    ond = {}
    for x in sorted(tabela('96lANiELSLkkpP7O'), key=lambda x: x['quando']):
        k = k8(x['telefone'])
        if k in insc and k not in eq: ond[k] = 'dentro' if x['evento'] == 'ENTROU' else 'saiu'
    ent = tabela('xjbrpGTAUXlRHHh5'); stp = {}
    for e in ent:
        k = k8(e['telefone'])
        if k in insc:
            z = stp.setdefault(k, {'e': 0, 'l': 0})
            if e['status'] in ('ENTREGUE', 'LIDA'): z['e'] = 1
            if e['status'] == 'LIDA': z['l'] = 1
    toc = {k8(c['telefone']) for c in tabela('AFTWMJ6gH3zqCHt3') if re.match(r'^SEM07_(GRUPO|ENTREI)$', str(c['botao']))}
    sai = {k8(x['telefone']) for x in tabela('932K3I6K72cv8HFO')}
    S = {'semApi': [], 'naoLeu': [], 'leuNaoTocou': [], 'tocouNaoEntrou': []}
    for k, t in insc.items():
        if ond.get(k) == 'dentro': continue
        z = stp.get(k, {}); s = 'semApi' if not z.get('e') else 'naoLeu' if not z.get('l') else 'leuNaoTocou' if k not in toc else 'tocouNaoEntrou'
        S[s].append((t, k in sai or k in eq or t == TESTE))
    return S, ent, len(insc)
def alvo(cod):
    S, ent, n = segmentos(); ja = {k8(x['telefone']) for x in ent if x['codigo'] == f'{TAG}-{cod}'}
    seg = S[PECA[cod][1]]; a = sorted(t for t, fora in seg if not fora and k8(t) not in ja)
    return a, len(seg), len(seg) - len(a)
def msg(c, t, b):
    p = PECA[c]; return {'from': FROM, 'to': t, 'callbackData': b, 'notifyUrl': 'https://n8n.grupoparticipa.app.br/webhook/sem-07-entregas-7d04e6b9f218', 'notifyContentType': 'application/json',
        'content': {'templateName': p[2], 'language': 'pt_BR', 'templateData': {'body': {'placeholders': []}, 'header': {'type': 'IMAGE', 'mediaUrl': G + p[6]}, 'buttons': [{'type': 'URL', 'parameter': p[4]}]}}}
def enviar(m, b):
    d = post(IB + '/whatsapp/1/message/template', {'bulkId': b, 'messages': m}, H); g = {}
    for x in d['messages']: k = x['status']['groupName']; g[k] = g.get(k, 0) + 1
    print(time.strftime('%H:%M:%S'), b, g); return d['messages'][0]['messageId']
if __name__ == '__main__':
    modo = sys.argv[1]
    if modo == '--links':
        ex = links_ver([p[4] for p in PECA.values()])
        for c, p in PECA.items():
            if p[4] in ex: print('já existe', p[4], ex[p[4]]['url']); continue
            post('https://api.switchy.io/v1/links/create', {'link': {'domain': DOM, 'id': p[4], 'url': p[5], 'title': f'sem-07 · recuperação {p[1]} · {c} · grupo', 'tags': [TAG, 'recuperacao']}}, SH); print('criado', B + p[4], '→', p[5]); time.sleep(.5)
    elif modo == '--submeter':
        ex = tpls()
        for c, p in PECA.items():
            assert len(p[7]) <= 1024 and not any(w in p[7].lower() for w in ('holding', 'blindagem', ' aula', 'replay', 'professor', 'black'))
            if p[2] in ex: print(p[2], 'já existe', ex[p[2]]['status'], ex[p[2]]['category']); continue
            st = {'header': {'format': 'IMAGE', 'example': G + p[6]}, 'body': {'text': p[7]}, 'type': 'MEDIA', 'buttons': [{'type': 'URL', 'text': p[3], 'url': B + '{{1}}', 'example': B + p[4]}]}
            try: d = post(f'{IB}/whatsapp/2/senders/{FROM}/templates', {'name': p[2], 'language': 'pt_BR', 'category': 'UTILITY', 'structure': st}, H); print(p[2], d.get('status'), d.get('category'))
            except urllib.error.HTTPError as e: print(p[2], e.code, e.read().decode()[:400])
    elif modo == '--ver':
        for n, t in sorted(tpls().items()): print(n, t['status'], t['category'])
    elif modo == '--contar':
        S, ent, n = segmentos(); print('inscritos', n, '· fora do grupo por etapa:', {k: len(v) for k, v in S.items()})
        for c in PECA: a, tot, tira = alvo(c); print(f'{c} ({PECA[c][1]}): {tot} na etapa · vão receber {len(a)} (+1203) · fora (Sair, equipe, já recebeu) {tira} · até R$ {(len(a) + 1) * .08:.2f}')
    else:
        cod, modo = sys.argv[1], sys.argv[2]; assert cod in PECA; p = PECA[cod]
        t = tpls().get(p[2]); assert t and t['status'] == 'APPROVED' and t['category'] == 'UTILITY', f'{p[2]} não está aprovado em Utilidade: {t and (t["status"], t["category"])}'
        assert links_ver([p[4]])[p[4]]['url'] == p[5], 'link curto não aponta para o destino certo'
        if modo == '--teste': print(enviar([msg(cod, TESTE, f'teste-{TAG}-{cod}')], f'teste-{TAG}-{cod}-{int(time.time())}'))
        elif modo == '--envio':
            assert not os.path.exists(os.path.expanduser('~/.local/share/sem-07/PAUSADO')), 'PAUSADO'
            a = alvo(cod)[0]; assert 1 <= len(a) <= 150, f'lista fora do esperado: {len(a)}'
            trava = os.path.expanduser(f'~/.local/share/sem-07/{TAG}-{cod}.enviado')
            with open(trava, 'x') as f: f.write(time.strftime('%F %T'))  # já existe = já saiu: não repete
            enviar([msg(cod, x, f'{TAG}-{cod}') for x in a + [TESTE]], f'{TAG}-{cod}')
            os.makedirs(os.path.expanduser('~/Downloads/sem-07-recebidos'), exist_ok=True)
            with open(os.path.expanduser(f'~/Downloads/sem-07-recebidos/{cod}-lista.txt'), 'w') as f: f.write('\n'.join(a))  # fora do git
