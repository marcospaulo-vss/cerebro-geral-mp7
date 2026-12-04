"""Faltam 3 dias para o Seminário (04/12), pedido do Marcos Paulo em 04/12 ~10h: API, e-mail e grupo para os inscritos, com o que acontece em cada noite;
API e e-mail levam ao GRUPO do Seminário (link curto do Switchy → SendFlow). Arte em artes.js (gist sem-07). Molde: live3/l3.py. Rodar da raiz do repo.
Uso: python3 -I f3.py --links | --submeter | --ver | api-59 --contar|--teste|--envio"""
import json, os, re, subprocess, sys, time, urllib.request, urllib.error
sys.dont_write_bytecode = True
IB, IK = os.environ['INFOBIP_BASE_URL'], os.environ['INFOBIP_API_KEY']; ler = lambda f: open(os.path.expanduser(f)).read().strip()
FROM, TESTE, NK, SK = ler('~/.config/infobip/remetente_1864'), re.sub(r'\D', '', ler('~/.config/infobip/teste_1203')), ler('~/.config/n8n/api_key'), ler('~/.config/switchy/api_key')
H = {'Authorization': 'App ' + IK, 'Content-Type': 'application/json', 'Accept': 'application/json'}; TAG = 'sem-07-2026-12'
B = 'https://o.guardioesdolegado.com.br/'; DOM = 'o.guardioesdolegado.com.br'
G = 'https://gist.githubusercontent.com/marcospaulo-vss/3312c56862fb4a2408f438a48d522eb0/raw/'
GRUPO = 'https://sndflw.com/i/seminario-2026-12?utm_campaign=sem-07-2026-12&'
OI = 'Olá! Aqui é a Dra. Elaine Montenegro.\n\n'; S = 'do Seminário em que você se inscreveu'
RODAPE = 'Para parar de receber mensagens, aperte Sair.'
# código: (id, template, botão, slug, arte, texto)
# Fonte do conteúdo das noites: roteiros/cpl-1-07-12.md, cpl-2-08-12.md, cpl-3-09-12.md (abertura do CPL 1: "hoje, o tamanho do problema; amanhã, como evitar o inventário sem perder o controle; quarta, o caminho completo e como começar") e combinados ("chame quem decide com você").
# v2 (04/12, Marcos Paulo): menos tema de cada noite, mais motivo para ir. Base: reeleição do presidente Lula (tema da live 1 do PB, nome liberado por ele em 26/10,
# "sem torcida política"), live 2 do sem-07 "Reforma tributária e herança: o que muda em 2027" e a base da calculadora da reforma (LC 227/2026: progressivo, valor de mercado, até 8%).
MOTIVO = ('Eleição decidida, presidente Lula reeleito. E 2027 começa com regras novas para a herança: com a reforma tributária, o imposto passa a ser progressivo, '
          'calculado sobre o valor de mercado dos bens, e pode chegar a 8%.')
# 04/12 10h35: a u3 (com o motivo da reeleição) voltou MARKETING. Pela regra, refeita em Utilidade: aviso só com fatos da inscrição. O motivo fica no e-mail e no grupo.
# Duas versões: u4i (imagem) e u4 (só texto); sai a que voltar UTILITY, preferindo a com imagem.
AVISO = (OI + 'Aviso: faltam 3 dias para o Seminário em que você se inscreveu: 07, 08 e 09/12, às 19h30 (horário de Brasília), no YouTube.\n\n'
  'Os links de cada noite são enviados no grupo do Seminário. Para receber, toque em Ver mais informações.')
PECA = {
 'api-59': ('F3-API', 'sem_07_2026_12_faltam3_u4i', 'Ver mais informações', 'faltam-3-dias-ap', 'sem_07_f3v2_api.jpg', AVISO),
 'api-59t': ('F3-API', 'sem_07_2026_12_faltam3_u4', 'Ver mais informações', 'faltam-3-dias-ap', None, AVISO),
}
# v3 (04/12, Marcos Paulo): comunicação geral para todos os inscritos, sem convite/indicação; no grupo, sem link (o link do CPL 1 ainda não existe) e sem "em breve".
GRUPO_TXT = ('*Faltam 3 dias.*\n\n' + MOTIVO + ' Quem deixa para depois deixa essa conta para os filhos.\n\n'
  'Segunda, terça e quarta, às 19h30, no YouTube, eu mostro o que muda para a sua família e o que ainda dá para organizar antes. Sem torcida política: só as regras da herança, do imposto e do inventário.\n\n'
  'Reserve as três noites na sua agenda.')
# v4 (04/12, Marcos Paulo): no grupo vai o convite para o "sócio" da decisão (quem decide o patrimônio junto), pedido do Arthur em 03/12 18h22
# (#seminário-abril-2026: convidar cônjuge, filhos, irmãos, com texto pronto para encaminhar e link de inscrição; datas completas, sem replay, sem promessa).
# Duas mensagens: 1) arte + motivo + pedido; 2) o texto para encaminhar, sozinho, para a pessoa só tocar em Encaminhar.
GRUPO_TXT = ('*Faltam 3 dias.*\n\n' + MOTIVO + ' Quem deixa para depois deixa essa conta para os filhos.\n\n'
  'Segunda, terça e quarta, às 19h30, ao vivo no YouTube, eu mostro o que muda para a sua família e o que ainda dá para organizar antes. Sem torcida política: só as regras da herança, do imposto e do inventário.\n\n'
  '*Essa decisão não se toma sozinho.* Quem decide o patrimônio com você (marido, esposa, filhos, irmãos, sócio) precisa estar lá. Encaminhe para essa pessoa a mensagem logo abaixo 👇')
GRUPO_ENCAMINHAR = ('Me inscrevi no Seminário de Estruturação Patrimonial da Família, com a Dra. Elaine Montenegro: 07, 08 e 09/12, às 19h30, ao vivo no YouTube.\n\n'
  'Ela vai mostrar o que muda na herança com as regras novas de 2027. Quero que você assista comigo, porque essa decisão é nossa.\n\n'
  'A inscrição é por aqui:\n👉 https://o.guardioesdolegado.com.br/assista-comigo-g')
# v5 (04/12, Marcos Paulo): UMA mensagem só, com o link já na primeira: "se você ama alguém, quer que veja com você, mande este link para se inscrever".
# Sai a mensagem pronta para encaminhar (não fazia sentido).
GRUPO_TXT = ('*Faltam 3 dias.*\n\n'
  'Se tem alguém que você ama e que decide o patrimônio com você (marido, esposa, filhos, irmãos, sócio), não assista sozinho. Mande este link para essa pessoa se inscrever também:\n'
  '👉 https://o.guardioesdolegado.com.br/assista-comigo-g\n\n'
  'Por que agora: ' + MOTIVO[0].lower() + MOTIVO[1:] + ' Quem deixa para depois deixa essa conta para os filhos.\n\n'
  'Segunda, terça e quarta (07, 08 e 09/12), às 19h30, ao vivo no YouTube, eu mostro o que muda para a sua família e o que ainda dá para organizar antes. Sem torcida política: só as regras da herança, do imposto e do inventário.')
GRUPO_ENCAMINHAR = None
EMAIL_SLUG = {'F3-EMAIL': 'faltam-3-dias-e'}
def get(u, h): return json.load(urllib.request.urlopen(urllib.request.Request(u, headers=h), timeout=90))
def post(u, b, h, m='POST'): return json.load(urllib.request.urlopen(urllib.request.Request(u, data=json.dumps(b).encode(), method=m, headers=h), timeout=90))
def norm(t):
    t = re.sub(r'\D', '', str(t or '')).lstrip('0')
    if len(t) in (10, 11): t = '55' + t
    if len(t) == 12 and t.startswith('55') and t[4] in '6789': t = t[:4] + '9' + t[4:]
    return t if len(t) == 13 and t.startswith('55') and t[4] == '9' else ''
def tabela(i):
    o, c = [], ''
    while True:
        d = get(f'https://n8n.grupoparticipa.app.br/api/v1/data-tables/{i}/rows?limit=250' + (f'&cursor={c}' if c else ''), {'X-N8N-API-KEY': NK}); o += d['data']; c = d.get('nextCursor')
        if not c: return o
SH = {'Api-Authorization': SK, 'Content-Type': 'application/json', 'User-Agent': 'mensageria'}
def links_ver(ids): return {l['id']: l for l in post('https://graphql.switchy.io/v1/graphql', {'query': 'query($i:[String!]){links(where:{domain:{_eq:"%s"},id:{_in:$i}}){id uniq url clicks}}' % DOM, 'variables': {'i': ids}}, SH)['data']['links']}
def tpls(): return {t['name']: t for t in get(f'{IB}/whatsapp/2/senders/{FROM}/templates', H)['templates'] if t['name'].startswith('sem_07_2026_12_faltam3_')}
def msg(c, t, b):
    p = PECA[c]; return {'from': FROM, 'to': t, 'callbackData': b, 'notifyUrl': 'https://n8n.grupoparticipa.app.br/webhook/sem-07-entregas-7d04e6b9f218', 'notifyContentType': 'application/json',
        'content': {'templateName': p[1], 'language': 'pt_BR', 'templateData': {'body': {'placeholders': []}, **({'header': {'type': 'IMAGE', 'mediaUrl': G + p[4]}} if p[4] else {}), 'buttons': [{'type': 'URL', 'parameter': p[3]}, {'type': 'QUICK_REPLY', 'parameter': 'SEM07_SAIR'}]}}}
def enviar(m, b):
    d = post(IB + '/whatsapp/1/message/template', {'bulkId': b, 'messages': m}, H); g = {}
    for x in d['messages']: k = x['status']['groupName']; g[k] = g.get(k, 0) + 1
    print(time.strftime('%H:%M:%S'), b, g); return d['messages'][0]['messageId']
def alvo(c):
    r = json.loads(subprocess.run(['python3', '-I', 'automacao/planilha-local/planilha.py', 'ler', '1KV_yHcwpNgvRlCgPFVcIy6TDxj0YBCSOX0_Isq-nDAQ', 'Leads!A2:L3000'], capture_output=True, text=True).stdout)['r']
    sai = {norm(x['telefone']) for x in tabela('932K3I6K72cv8HFO')}; ja = {norm(x['telefone']) for x in tabela('xjbrpGTAUXlRHHh5') if x['codigo'] == f'{TAG}-{c}'}
    eq = {norm(x) for x in json.loads([x for x in tabela('5pmeWE93C18XDlhE') if x['chave'] == 'equipe'][0]['valor'])}; o = []
    for l in r:
        if not any(l): continue
        t = norm(l[3])
        if t and t not in sai | ja | eq | {TESTE} and t not in o and not str(l[1]).lower().startswith('teste'): o.append(t)
    return o, sum(any(l) for l in r), len(sai)
modo = sys.argv[1]
if modo == '--links':
    todos = {**{p[3]: ('api', c) for c, p in PECA.items()}, **{s: ('email', c.lower()) for c, s in EMAIL_SLUG.items()}}; ex = links_ver(list(todos))
    for s, (canal, c) in todos.items():
        url = GRUPO + (f'utm_source=infobip&utm_medium=api&utm_content={c}' if canal == 'api' else f'utm_source=activecampaign&utm_medium=email&utm_content={c}')
        if s in ex: print('já existe', s, ex[s]['url']); continue
        post('https://api.switchy.io/v1/links/create', {'link': {'domain': DOM, 'id': s, 'url': url, 'title': f'sem-07 · faltam 3 dias · {c} · grupo', 'tags': [TAG, 'faltam-3']}}, SH); print('criado', B + s, '→', url); time.sleep(.5)
elif modo == '--submeter':
    ex = tpls()
    for c, p in PECA.items():
        assert len(p[5]) <= 1024 and not any(w in p[5].lower() for w in ('holding', 'blindagem', ' aula', 'replay', 'professor'))
        if p[1] in ex: print(p[1], 'já existe', ex[p[1]]['status'], ex[p[1]]['category']); continue
        st = {**({'header': {'format': 'IMAGE', 'example': G + p[4]}} if p[4] else {}), 'body': {'text': p[5]}, 'footer': {'text': RODAPE}, 'type': 'MEDIA' if p[4] else 'TEXT', 'buttons': [{'type': 'URL', 'text': p[2], 'url': B + '{{1}}', 'example': B + p[3]}, {'type': 'QUICK_REPLY', 'text': 'Sair'}]}
        try: d = post(f'{IB}/whatsapp/2/senders/{FROM}/templates', {'name': p[1], 'language': 'pt_BR', 'category': 'UTILITY', 'structure': st}, H); print(p[1], d.get('status'), d.get('category'))
        except urllib.error.HTTPError as e: print(p[1], e.code, e.read().decode()[:400])
elif modo == '--ver':
    for n, t in sorted(tpls().items()): print(n, t['status'], t['category'])
else:
    cod, modo = sys.argv[1], sys.argv[2]; assert cod in PECA; p = PECA[cod]
    if modo == '--contar': a, n, s = alvo(cod); print(f'{cod}: inscritos {n} · vão receber {len(a)} (+1203) · saíram {s} · custo até R$ {(len(a) + 1) * .08:.2f}'); sys.exit()
    t = tpls().get(p[1]); assert t and t['status'] == 'APPROVED' and t['category'] == 'UTILITY', f'{p[1]} não está aprovado em Utilidade: {t and (t["status"], t["category"])}'
    u = links_ver([p[3]])[p[3]]['url']; assert 'sndflw.com/i/seminario-2026-12' in u, 'link curto não aponta para o grupo'
    if modo == '--teste': print(enviar([msg(cod, TESTE, f'teste-{TAG}-{cod}')], f'teste-{TAG}-{cod}-{int(time.time())}'))
    elif modo == '--envio':
        assert not os.path.exists(os.path.expanduser('~/.local/share/sem-07/PAUSADO')), 'PAUSADO'
        a = alvo(cod)[0]; assert 1 <= len(a) <= 1600, f'lista fora do esperado: {len(a)}'
        trava = os.path.expanduser(f'~/.local/share/sem-07/{TAG}-api-59.enviado')
        with open(trava, 'x') as f: f.write(time.strftime('%F %T'))  # já existe = já saiu: não repete
        enviar([msg(cod, x, f'{TAG}-{cod}') for x in a + [TESTE]], f'{TAG}-{cod}')
