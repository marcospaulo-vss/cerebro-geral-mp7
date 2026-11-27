"""Recuperação de 26/11 (ordem do Marcos Paulo): leva para o grupo quem está fora, com o botão Entrar no grupo, que abre o grupo direto
(link curto do Switchy por peça; sem fluxo, ordem do Marcos Paulo 26/11 11h20). Duas peças, uma lista cada, sem repetir pessoa:
  api-51 (A002) quem entrou no grupo #1, que caiu, e não está em outro grupo
  api-52 (A003) inscrito que nunca entrou em grupo e cuja API de inscrição não falhou
Tira equipe, quem apertou Sair e quem já recebeu a peça. Lista refeita no minuto do envio.
Uso (raiz do repo): python3 -I rec2.py --submeter | --ver | --contar | --teste api-51|api-52 | --envio api-51|api-52"""
import json, os, re, subprocess, sys, time, urllib.request, urllib.error
sys.dont_write_bytecode = True
IB, IK = os.environ['INFOBIP_BASE_URL'], os.environ['INFOBIP_API_KEY']; ler = lambda f: open(os.path.expanduser(f)).read().strip()
FROM, TESTE, NK = ler('~/.config/infobip/remetente_1864'), re.sub(r'\D', '', ler('~/.config/infobip/teste_1203')), ler('~/.config/n8n/api_key')
H = {'Authorization': 'App ' + IK, 'Content-Type': 'application/json', 'Accept': 'application/json'}; TAG = 'sem-07-2026-12'
G = 'https://gist.githubusercontent.com/marcospaulo-vss/3312c56862fb4a2408f438a48d522eb0/raw/'
B = 'https://o.guardioesdolegado.com.br/'
RODAPE = 'Para parar de receber mensagens, aperte Sair.'
PECA = {
 'api-51': {'id': 'A002', 'tpl': 'sem_07_2026_12_grupo_novo_u4', 'slug': 'grupo-novo-2-ap', 'img': G + 'sem_07_grupo_novo_v2.jpg',
   'txt': 'Atualização sobre a sua participação: o grupo do WhatsApp do meu Seminário em que você estava caiu e foi trocado por um novo.\n\nOs avisos e o link de acesso dos dias 7, 8 e 9 de dezembro, às 19h30 (horário de Brasília), são enviados somente no grupo novo. Toque em Entrar no grupo para entrar agora.\n\nDra. Elaine Montenegro'},
 'api-53': None,
 'api-52': {'id': 'A003', 'tpl': 'sem_07_2026_12_reforco_u2', 'slug': 'grupo-oficial-ap', 'img': G + 'sem_07_insc.jpg',
   'txt': 'Olá! Aqui é a Dra. Elaine Montenegro.\n\nAviso: a sua inscrição no meu Seminário de Estruturação Patrimonial da Família está registrada para os dias 7, 8 e 9 de dezembro, às 19h30 (horário de Brasília), pelo YouTube.\n\nCaso ainda não tenha entrado no grupo oficial do WhatsApp, toque em Entrar no grupo: o link de acesso de cada noite é enviado somente lá.'}}
PECA['api-53'] = dict(PECA['api-51'], id='A004')  # 2ª ida da A002 com o link direto (u4) para quem recebeu a versão de fluxo (ordem 26/11 tarde)
# 27/11 (ordem do Marcos Paulo "envie a recuperação novamente"): mesmas peças e templates, códigos novos
PECA['api-54'] = dict(PECA['api-52'], id='A005')  # inscritos que nunca entraram em grupo
PECA['api-55'] = dict(PECA['api-53'], id='A006')  # entraram no #1 (suspenso) e não estão em outro grupo
def get(u, h): return json.load(urllib.request.urlopen(urllib.request.Request(u, headers=h), timeout=90))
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
def tpls(): return {t['name']: t for t in get(f'{IB}/whatsapp/2/senders/{FROM}/templates', H)['templates'] if t['name'] in {p['tpl'] for p in PECA.values()}}
def listas():
    eq = {norm(x) for x in json.loads([x for x in tabela('5pmeWE93C18XDlhE') if x['chave'] == 'equipe'][0]['valor'])}
    sai = {norm(x['telefone']) for x in tabela('932K3I6K72cv8HFO')}; ent = tabela('xjbrpGTAUXlRHHh5'); st = {}
    for x in sorted(tabela('96lANiELSLkkpP7O'), key=lambda x: x['quando']):
        t = norm(x['telefone']); g = (re.findall(r'#\d+', str(x['grupo'])) or ['?'])[-1]; s = st.setdefault(t, {'e': set(), 'agora': set()})
        if x['evento'] == 'ENTROU': s['e'].add(g); s['agora'].add(g)
        else: s['agora'].discard(g)
    rk = {'PENDENTE': 0, 'FALHOU': 1, 'ENTREGUE': 2, 'LIDA': 3}; onb = {}
    for x in ent:
        if x['codigo'].startswith(f'{TAG}-api-00'):
            t = norm(x['telefone']); onb[t] = max(onb.get(t, 'PENDENTE'), x['status'], key=lambda s: rk.get(s, 0))
    r = json.loads(subprocess.run(['python3', '-I', 'automacao/planilha-local/planilha.py', 'ler', '1KV_yHcwpNgvRlCgPFVcIy6TDxj0YBCSOX0_Isq-nDAQ', 'Leads!A2:L3000'], capture_output=True, text=True).stdout)['r']
    insc = {norm(l[3]) for l in r if len(l) > 3 and not str(l[1]).lower().startswith('teste')} - {''}
    fora = eq | sai | {TESTE, ''}; ja = lambda c: {norm(x['telefone']) for x in ent if x['codigo'] == f'{TAG}-{c}'}
    a51 = sorted(t for t, s in st.items() if '#1' in s['e'] and not (s['agora'] - {'#1'}) and t not in fora | ja('api-51'))
    a52 = sorted(t for t in insc if not st.get(t, {}).get('e') and onb.get(t) != 'FALHOU' and t not in fora | ja('api-52') | set(a51))
    falhou = sorted(t for t in insc if not st.get(t, {}).get('e') and onb.get(t) == 'FALHOU' and t not in fora)
    a53 = sorted(t for t, s in st.items() if '#1' in s['e'] and not (s['agora'] - {'#1'}) and t not in fora | ja('api-53'))
    a55 = sorted(t for t, s in st.items() if '#1' in s['e'] and not (s['agora'] - {'#1'}) and t not in fora | ja('api-55'))
    a54 = sorted(t for t in insc if not st.get(t, {}).get('e') and onb.get(t) != 'FALHOU' and t not in fora | ja('api-54') | set(a55))
    return {'api-51': a51, 'api-52': a52, 'api-53': a53, 'api-54': a54, 'api-55': a55}, falhou, len(insc)
def msg(c, t, b):
    p = PECA[c]; return {'from': FROM, 'to': t, 'callbackData': b, 'notifyUrl': 'https://n8n.grupoparticipa.app.br/webhook/sem-07-entregas-7d04e6b9f218', 'notifyContentType': 'application/json',
        'content': {'templateName': p['tpl'], 'language': 'pt_BR', 'templateData': {'body': {'placeholders': []}, 'header': {'type': 'IMAGE', 'mediaUrl': p['img']}, 'buttons': [{'type': 'URL', 'parameter': p['slug']}, {'type': 'QUICK_REPLY', 'parameter': 'SEM07_SAIR'}]}}}
def enviar(m, b):
    d = json.load(urllib.request.urlopen(urllib.request.Request(IB + '/whatsapp/1/message/template', data=json.dumps({'bulkId': b, 'messages': m}).encode(), method='POST', headers=H), timeout=120)); g = {}
    for x in d['messages']: k = x['status']['groupName']; g[k] = g.get(k, 0) + 1
    print(time.strftime('%H:%M:%S'), b, g); return d['messages'][0]['messageId']
modo = sys.argv[1]; cod = sys.argv[2] if len(sys.argv) > 2 else ''
if modo == '--submeter':
    ex = tpls()
    for c, p in PECA.items():
        if p['tpl'] in ex: print(p['tpl'], 'já existe', ex[p['tpl']]['status'], ex[p['tpl']]['category']); continue
        st = {'header': {'format': 'IMAGE', 'example': p['img']}, 'body': {'text': p['txt']}, 'footer': {'text': RODAPE}, 'type': 'MEDIA', 'buttons': [{'type': 'URL', 'text': 'Entrar no grupo', 'url': B + '{{1}}', 'example': B + p['slug']}, {'type': 'QUICK_REPLY', 'text': 'Sair'}]}
        try: d = json.load(urllib.request.urlopen(urllib.request.Request(f'{IB}/whatsapp/2/senders/{FROM}/templates', data=json.dumps({'name': p['tpl'], 'language': 'pt_BR', 'category': 'UTILITY', 'structure': st}).encode(), method='POST', headers=H), timeout=60)); print(p['tpl'], d.get('status'), d.get('category'))
        except urllib.error.HTTPError as e: print(p['tpl'], e.code, e.read().decode()[:400])
elif modo == '--ver':
    for n, t in tpls().items(): print(n, t['status'], t['category'])
elif modo == '--contar':
    L, falhou, n = listas(); print(f'inscritos {n} · api-51 (grupo caiu) {len(L["api-51"])} · api-52 (inscrito fora do grupo) {len(L["api-52"])} · api-53 (grupo caiu, link direto) {len(L["api-53"])} · API de inscrição falhou, fora da lista {len(falhou)} · api-54 {len(L["api-54"])} · api-55 {len(L["api-55"])} · custo 54+55 até R$ {(len(L["api-54"]) + len(L["api-55"]) + 2) * .08:.2f}')
else:
    assert cod in PECA; t = tpls().get(PECA[cod]['tpl']); assert t and t['status'] == 'APPROVED' and t['category'] == 'UTILITY', f'template {PECA[cod]["tpl"]} não está aprovado em Utilidade: {t and (t["status"], t["category"])}'
    if modo == '--teste': print(enviar([msg(cod, TESTE, f'teste-{TAG}-{cod}')], f'teste-{TAG}-{cod}-{int(time.time())}'))
    elif modo == '--envio':
        alvo = listas()[0][cod]; assert 1 <= len(alvo) <= 200, f'lista fora do esperado: {len(alvo)}'
        trava = os.path.expanduser(f'~/.local/share/sem-07/{TAG}-{cod}.enviado')
        with open(trava, 'x') as f: f.write(time.strftime('%F %T'))  # já existe = já saiu: não repete
        enviar([msg(cod, x, f'{TAG}-{cod}') for x in alvo + [TESTE]], f'{TAG}-{cod}')
