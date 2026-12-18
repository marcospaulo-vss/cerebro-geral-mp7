"""tipo: script · atualizado: 2026-12-18
Mensagem fiel de cada peça da planilha do HT34 no sistema (pedido do Marcos 18/12 ~11h30: "abrir e ver a mensagem que foi enviada, no padrão do Seminário").
Para cada linha que a coleta leu (chave planilha da tabela ht34_painel) junta o que de fato saiu:
  API   → texto, botões e cabeçalho do template da Infobip (nome achado na linha) ou a peça do evento (evt34: texto + arte);
  GRUPO → GIF/vídeo/imagem e legenda do registro do SendFlow (evt34 e reforços da manhã, grupo_extra_d1.py); senão o texto da planilha.
Grava a chave msg34 (canal|linha → partes) e, com --fluxo, põe a leitura dela no fluxo "[holding-total-2026-12] PAINEL · dados". Sem dado de lead.
Uso: python3 -I sobe_mensagens.py [--fluxo]   (rodar depois de sobe_evento.py, a cada envio)"""
import json, os, re, sys, time, urllib.parse, urllib.request
D = os.path.dirname(os.path.abspath(__file__)); X = os.path.expanduser('~/.local/share/ht34/')
K = open(os.path.expanduser('~/.config/n8n/api_key')).read().strip(); N = 'https://n8n.grupoparticipa.app.br/api/v1'; FLUXO, TAB = '[holding-total-2026-12] PAINEL · dados', 'ht34_painel'
def api(m, c, b=None):
    r = urllib.request.Request(N + c, data=json.dumps(b).encode() if b is not None else None, method=m, headers={'X-N8N-API-KEY': K, 'Content-Type': 'application/json'})
    with urllib.request.urlopen(r, timeout=120) as x: t = x.read(); return json.loads(t) if t else {}
if '--fluxo' in sys.argv:
    wf = next(w for w in api('GET', '/workflows?limit=250')['data'] if w['name'] == FLUXO); x = api('GET', '/workflows/' + wf['id'])
    A = "const __ev = $('Painel guardado').all().find(x => x.json.chave === 'evt34'); __o.evt34 = __ev ? JSON.parse(__ev.json.valor) : null;\n"
    B = "const __ms = $('Painel guardado').all().find(x => x.json.chave === 'msg34'); __o.msg34 = __ms ? JSON.parse(__ms.json.valor) : null;\n"
    mud = 0
    for n in x['nodes']:
        c = n['parameters'].get('jsCode', '')
        if A in c and B not in c: n['parameters']['jsCode'] = c.replace(A, A + B); mud += 1
    if mud: api('PUT', '/workflows/' + wf['id'], {'name': x['name'], 'nodes': x['nodes'], 'connections': x['connections'], 'settings': {k: v for k, v in x['settings'].items() if k in ('executionOrder', 'timezone', 'errorWorkflow', 'saveDataSuccessExecution', 'saveManualExecutions')}})
    print('fluxo de dados: leitura do msg34 em', mud, 'nó(s)')
tb = next(t['id'] for t in api('GET', '/data-tables?limit=100')['data'] if t['name'] == TAB)
R = {r['chave']: r['valor'] for r in api('GET', f'/data-tables/{tb}/rows?limit=100')['data']}
L = json.loads(R['planilha'])['linhas']; EV = json.loads(R.get('evt34') or '{"itens":[]}')['itens']
# templates do 7946 (uma consulta)
IK = open(os.path.expanduser('~/.config/infobip/api_key')).read().strip(); FR = open(os.path.expanduser('~/.config/infobip/remetente_7946')).read().strip()
TP = {t['name']: t for t in json.load(urllib.request.urlopen(urllib.request.Request(f'https://8k6q23.api-us.infobip.com/whatsapp/2/senders/{FR}/templates', headers={'Authorization': 'App ' + IK, 'Accept': 'application/json'}), timeout=90))['templates']}
NOMES = sorted(TP, key=len, reverse=True)
def tpl(l):
    s = ' '.join(str(l.get(k) or '') for k in ('det', 'peca', 'tipo', 'estr'))
    ach = [(s.find(n), n) for n in NOMES if re.search(r'(?<![\w])' + re.escape(n) + r'(?![\w])', s)]
    if not ach:
        for b in re.findall(r'\b((?:ht34|holding_total)_[a-z0-9_]+)', s):
            for suf in ('_u1', '_img1', '_u2'):
                if b + suf in TP: ach = [(0, b + suf)]; break
            if ach: break
    if not ach:
        for tk in re.findall(r'\b([a-z0-9]+(?:_[a-z0-9]+)+)\b', s):
            n2 = [n for n in NOMES if n.endswith('_' + tk)]
            if n2: ach = [(0, n2[0])]; break
    if not ach and str(l.get('linha')).isdigit() and int(l['linha']) in TPL_FIX and TPL_FIX[int(l['linha'])] in TP: ach = [(0, TPL_FIX[int(l['linha'])])]
    if not ach: return None
    t = TP[min(ach)[1]]; st = t.get('structure', {}); b = st.get('body', {}); ex = b.get('examples') or []
    txt = b.get('text', '')
    for i, e in enumerate(ex): txt = txt.replace('{{%d}}' % (i + 1), 'Nome' if i == 0 else str(e))
    if st.get('footer', {}).get('text'): txt += '\n\n' + st['footer']['text']
    h = st.get('header') or {}
    return {'lb': 'Template ' + t['name'] + ' · ' + {'UTILITY': 'Utilidade', 'MARKETING': 'Marketing'}.get(t.get('category'), t.get('category', '')),
            'txt': txt, 'bot': [x.get('text', '') for x in st.get('buttons', [])], 'cab': h.get('format', '') if h.get('format') in ('IMAGE', 'VIDEO') else ''}
# reforços da manhã (texto e GIF próprios)
EXT = {}
try:
    src = open(os.path.join(D, '..', 'pecas', 'grupo_extra_d1.py')).read(); ns = {'AC': 'Primeiro acesso: e-mail da sua compra e senha *12345678*.'}
    exec(src[src.index('P = ['):src.index('\n]\n') + 3], ns); MX = json.load(open(X + 'extra_d1_midia.json'))
    for c, h, g, slug, t in ns['P']: EXT[c] = {'lb': 'GIF + legenda (SendFlow, 0541)', 'vid': MX.get(g, ''), 'txt': t.replace('{L}', 'https://o.holdingtotal.com.br/' + slug) + '\n\nProf. Marcio'}
except Exception as e: print('reforços:', e)
# régua da Turma Método Perfeito (mp_checkin.py, 17/12): GIF/vídeo e legenda de cada horário
MP = {}
try:
    src = open(os.path.join(D, '..', 'pecas', 'mp_checkin.py')).read(); ns = {}
    exec(src[:src.index('def regua_msg')], ns); G0 = ns.get('GIFS') or {}
    MP[('17/12', '12:09')] = {'lb': 'Vídeo + legenda (SendFlow, 0541)', 'vid': ns['VIDEO'], 'txt': ns['GRUPO']}
    for c, d, h, v, t in ns['REGUA']: MP[(d[8:10] + '/' + d[5:7], h)] = {'lb': ('Vídeo' if v == 'video' else 'GIF') + ' + legenda (SendFlow, 0541)', 'vid': ns['VIDEO'] if v == 'video' else G0.get(v, ''), 'txt': t}
except Exception as e: print('régua MP:', e)
# peças sem registro em arquivo: texto exato do envio
SUP = 'Pessoal, se você está com *dificuldade para acessar a Imersão* (login, senha, check-in ou a sala da transmissão), a minha equipe de suporte está de plantão agora para te ajudar:\n\n👉 https://hm.nivelouro.com.br/secretaria-g\n\nÉ só chamar nesse número, mandar o seu nome e o e-mail do seu cadastro, e a equipe resolve com você na hora. Não quero ninguém de fora da Imersão.'
FIX = {('GRUPO', '18/12', '10:01'): [{'lb': 'Texto (SendFlow, 0541)', 'txt': SUP}]}
TPL_FIX = {47: 'webinario_2026_12_convite_u2i', 52: 'holding_total_2026_12_onb_video_u2', 54: 'ht34_ativ_grupo_img2', 48: 'webinario_2026_12_pouco_u1i', 50: 'webinario_2026_12_pouco_g1i', 49: 'webinario_2026_12_comecou_u1i', 51: 'webinario_2026_12_comecou_g1i'}
def dm(l): p = str(l.get('data') or '').split('/'); return p[0] + '/' + p[1] if len(p) == 3 else ''
M = {}; n = {'API': 0, 'GRUPO': 0, 'E-MAIL': 0}
for l in L:
    k = l['canal'] + '|' + str(l['linha']); partes = []
    m = re.search(r'\((g-d\d-x\d\d)\)', l.get('peca') or '')
    if m and m.group(1) in EXT: partes = [EXT[m.group(1)]]
    if not partes and (l['canal'], dm(l), l.get('hora')) in FIX: partes = FIX[(l['canal'], dm(l), l.get('hora'))]
    if not partes and l['canal'] == 'GRUPO' and l.get('etapa') == 'VÉSPERA' and (dm(l), l.get('hora')) in MP: partes = [MP[(dm(l), l.get('hora'))]]
    if not partes:
        ev = [e for e in EV if e['canal'] == l['canal'] and e['d'] == dm(l) and e['h'] == l.get('hora') and e.get('partes')]
        if ev: partes = [{k2: v for k2, v in p.items()} for p in ev[0]['partes']]
    if not partes and l['canal'] == 'API':
        t = tpl(l)
        if t: partes = [t]
    if partes: M[k] = partes; n[l['canal']] = n.get(l['canal'], 0) + 1
f = urllib.parse.quote(json.dumps({'type': 'and', 'filters': [{'columnName': 'chave', 'condition': 'eq', 'value': 'msg34'}]}))
api('DELETE', f'/data-tables/{tb}/rows/delete?filter={f}')
v = json.dumps(M, ensure_ascii=False); api('POST', f'/data-tables/{tb}/rows', {'data': [{'chave': 'msg34', 'valor': v, 'quando': str(int(time.time() * 1000))}]})
print('msg34 gravado:', len(M), 'peças com a mensagem fiel', n, len(v) // 1024, 'KB')
