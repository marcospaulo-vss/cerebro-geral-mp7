"""HT33: leva as copies do Meteórico 2, do Fluxo da Isca e da Ativação (exports do painel em copy/meteorico-m2 e copy/ativacao-ht33)
para o formato do copies-drive.py (copy/<canal>/m2-isca-ativacao.md, um `## COD` por peça com fase, pasta e linha da planilha)
e grava as linhas na planilha de mensageria (abas API, E-MAIL e GRUPO). SMS e ligação ficam fora (pedido de 17/11).
Na API, a copy do doc é a versão que saiu na Infobip (template de aviso em Utilidade), com a do painel registrada na observação.
Status: peça com horário já passado = ENVIADO (ordem do Marcos Paulo, 17/11 11h50: "considere que tudo que estava proposto foi enviado");
horário futuro = PROGRAMADO.
Uso: python3 -I gera-copies-m2.py [--planilha]"""
import json, os, re, subprocess, sys, datetime
AQUI = os.path.dirname(os.path.abspath(__file__)); BASE = os.path.normpath(os.path.join(AQUI, '..', '..'))
PONTE = os.path.normpath(os.path.join(BASE, '..', '..', '..', '..', 'automacao', 'planilha-local', 'planilha.py'))
PLAN = '1z8TQ50Kv2KgT8aH_fbNBwzWPfBSErAclUk2i6l37UZg'
AGORA = datetime.datetime.now()

def tpl(arquivo, var):
    ns = {}; src = open(os.path.join(AQUI, arquivo)).read()
    src = src.split("if '--status' in sys.argv")[0].split('if __name__')[0]
    src = re.sub(r"^(IB|H|FROM)\s*=.*$", r"\1 = ''", src, flags=re.M)
    exec(compile(src, arquivo, 'exec'), ns); return ns[var]
U = tpl('cria-tpl-utilidade-m2.py', 'T'); A1 = tpl('cria-tpl-m2-api1.py', 'TEXTOS'); AT = tpl('cria-tpl-ativacao.py', 'T')
ENVIADA = {'M2-API-1-ALUNO': ('ht33_m2_api1_aluno_u', A1['ht33_m2_api1_aluno_u']), 'M2-API-1-LEAD': ('ht33_m2_api1_lead_u', A1['ht33_m2_api1_lead_u']),
           'M2-API-2-ALUNO': ('ht33_m2_api2_aluno_u', U['ht33_m2_api2_aluno_u'][3]), 'M2-API-2-LEAD': ('ht33_m2_api2_lead_u', U['ht33_m2_api2_lead_u'][3]),
           'M2-API-3': ('ht33_m2_api3_u', U['ht33_m2_api3_u'][3]), 'M2-API-ABAND': ('ht33_m2_aband_u', U['ht33_m2_aband_u'][3]),
           'ISCA-01': ('ht33_isca_v2_01_u', U['ht33_isca_v2_01_u'][3]),
           'ATIV-API-01': ('ht33_on_u2 (fluxo de compra)', AT['api01'][3]), 'ATIV-API-02': ('ht33_ativ_api02_u', AT['api02'][3]),
           'ATIV-API-03': ('ht33_ativ_api03b_u', AT['api03b'][3]), 'ATIV-API-04': ('ht33_ativ_api04b_u', AT['api04b'][3]),
           'ATIV-API-05': ('ht33_ativ_api05c_u', AT['api05c'][3])}
DIAS = {'seg': '16-11', 'ter': '17-11', 'qua': '18-11', 'qui': '19-11', 'sex': '20-11', 'sáb': '21-11', 'segunda': '16-11', 'terça': '17-11', 'quarta': '18-11', 'quinta': '19-11', 'sábado': '21-11'}

def painel(f):
    s = open(os.path.join(BASE, 'copy', f)).read()
    for m in re.finditer(r'^## (\S+) · (.+?)\n(.*?)(?=^## |\Z)', s, re.S | re.M):
        corpo = m.group(3); campos = {k.strip(): v.strip() for k, v in re.findall(r'^- \*\*([^:*]+):\*\* (.+)$', corpo, re.M)}
        b = re.search(r'```\n(.*?)\n```', corpo, re.S)
        obs = re.search(r'^_(Obs\..*?)_$', corpo, re.M)
        yield {'cod': m.group(1), 'titulo': m.group(2).strip(), 'campos': campos, 'texto': b.group(1) if b else '', 'obs': obs.group(1) if obs else ''}

def ativacao():
    s = open(os.path.join(BASE, 'copy', 'ativacao-ht33', 'painel-ativacao-ht33.md')).read()
    for m in re.finditer(r'^### #\d+ · (\S+) · (.+?) · (.+?)\n(.*?)(?=^### |^## |\Z)', s, re.S | re.M):
        linhas = [l for l in m.group(4).strip().split('\n') if not l.startswith('>')]
        yield {'cod': m.group(1), 'quando': m.group(2).strip(), 'titulo': m.group(3).strip(), 'texto': '\n'.join(linhas).strip()}

def dia(data):
    d = (data or '').split()
    return DIAS.get(d[0].lower(), '') if d else ''

def status(data, hora):
    m = re.search(r'(\d{2})/(\d{2})', data or ''); h = re.search(r'(\d{1,2})h(\d{2})?', hora or '')
    if not m: return 'NO AR (automático)'
    t = datetime.datetime(2026, int(m.group(2)), int(m.group(1)), int(h.group(1)) if h else 0, int(h.group(2) or 0) if h else 0)
    return 'ENVIADO' if t <= AGORA else 'PROGRAMADO'

def bloco(cod, titulo, campos, texto):
    out = [f'## {cod} · {titulo}', '']
    for k, v in campos.items():
        if v: out.append(f'- {k}: {v}')
    return '\n'.join(out) + '\n\n```copy\n' + texto.strip() + '\n```\n'

docs = {'api': [], 'email': [], 'grupo': []}; linhas = {'API': {}, 'E-MAIL': {}, 'GRUPO': {}}
ROW_API = {'M2-API-2-ALUNO': 47, 'M2-API-2-LEAD': 48, 'M2-API-3': 49, 'M2-API-ABAND': 50, 'ISCA-01': 51}
ROW_EMAIL = {c: 20 + i for i, c in enumerate(['M2-EMAIL-2-ALUNO', 'M2-EMAIL-2-LEAD', 'M2-EMAIL-QUA10-ALUNO', 'M2-EMAIL-QUA10-LEAD',
                                              'M2-EMAIL-QUA18-ALUNO', 'M2-EMAIL-QUA18-LEAD', 'M2-EMAIL-QUA21-ALUNO', 'M2-EMAIL-QUA21-LEAD'])}
ROW_GRUPO = {'M2-GA-QUA-10H': 45, 'M2-GA-QUA-20H': 46, **{f'M2-SALA-{i:02d}': 47 + i for i in range(1, 22)}}
EXIST = {'M2-API-1-ALUNO': 'API!41', 'M2-API-1-LEAD': 'API!42', 'ISCA-00-RETRO': 'API!44', 'M2-EMAIL-1-ALUNO': 'E-MAIL!16', 'M2-EMAIL-1-LEAD': 'E-MAIL!17',
         'M2-GA-3': 'GRUPO!42', 'M2-GA-4': 'GRUPO!43', 'M2-GA-5': 'GRUPO!44', 'ATIV-EMAIL-01': 'E-MAIL!18', 'CONVITE-EMAIL-01': 'E-MAIL!19',
         'CONVITE-API-01': 'API!43', 'ATIV-API-05': 'API!46', 'CHECKIN-GRUPO-01': 'GRUPO!70', 'CHECKIN-GRUPO-02': 'GRUPO!71', 'CHECKIN-GRUPO-03': 'GRUPO!72',
         'CHECKIN-GRUPO-04': 'GRUPO!73', 'CHECKIN-GRUPO-05': 'GRUPO!74', 'CHECKIN-GRUPO-06': 'GRUPO!75'}
CANAL = {'API': 'api', 'E-mail': 'email', 'Grupo': 'grupo'}
for f, fase in (('meteorico-m2/m2-api.md', '02 · METEÓRICO M2'), ('meteorico-m2/m2-email.md', '02 · METEÓRICO M2'),
                ('meteorico-m2/m2-grupos-antigos.md', '02 · METEÓRICO M2'), ('meteorico-m2/m2-grupos-sala.md', '02 · METEÓRICO M2'),
                ('meteorico-m2/fluxo-isca-api.md', '03 · FLUXO DA ISCA')):
    for p in painel(f):
        c = p['campos']; canal = CANAL.get(c.get('Canal', 'API'), 'api')
        sub = {'api': 'API', 'email': 'E-mail', 'grupo': 'Grupo'}[canal]
        if 'grupos-antigos' in f: sub = 'Grupo/Grupos antigos'
        if 'grupos-sala' in f: sub = 'Grupo/Sala A PORTA DO ITBI'
        d = dia(c.get('Data')); pasta = sub + (f'/{c.get("Data").split()[0]} {d}' if d and fase.startswith('02') else '')
        texto, obs = p['texto'], p['obs']
        campos = {'fase': fase, 'pasta': pasta, 'data': c.get('Data', ''), 'horário': c.get('Horário', ''), 'público': c.get('Público') or c.get('Grupos', ''),
                  'objetivo': c.get('Objetivo', ''), 'assunto': c.get('Assunto', ''), 'pré-cabeçalho': c.get('Pré-cabeçalho', ''), 'botão': c.get('Botão', ''),
                  'link': c.get('Link', ''), 'arte': c.get('Arte', '')}
        if p['cod'] in ENVIADA:
            campos['template'] = ENVIADA[p['cod']][0] + ' (Utilidade, versão de aviso)'
            obs = ('Copy do painel (virou Marketing na Meta, saiu a versão de aviso acima): ' + texto.replace('\n', ' ')[:900] + ' ' + obs).strip()
            texto = ENVIADA[p['cod']][1]
        if obs: campos['observação'] = obs
        row = {'API': ROW_API, 'E-MAIL': ROW_EMAIL, 'GRUPO': ROW_GRUPO}[{'api': 'API', 'email': 'E-MAIL', 'grupo': 'GRUPO'}[canal]].get(p['cod'])
        if row: campos['linha'] = f"{ {'api': 'API', 'email': 'E-MAIL', 'grupo': 'GRUPO'}[canal]}!{row}"
        elif p['cod'] in EXIST: campos['linha'] = EXIST[p['cod']]
        docs[canal].append(bloco(p['cod'], p['titulo'], campos, texto))
        if row:
            dd = re.search(r'(\d{2})/(\d{2})', c.get('Data', ''))
            linhas[campos['linha'].split('!')[0]][row] = [p['cod'], f'{dd.group(1)}/{dd.group(2)}/2026' if dd else c.get('Data', ''), c.get('Horário', ''),
                p['titulo'], c.get('Link', ''), c.get('Público') or c.get('Grupos', ''), '', '', '', status(c.get('Data'), c.get('Horário'))]
for p in ativacao():
    canal = 'api' if '-API-' in p['cod'] else 'email' if '-EMAIL-' in p['cod'] else 'grupo'
    texto = ENVIADA[p['cod']][1] if p['cod'] in ENVIADA else p['texto']
    campos = {'fase': '04 · ATIVAÇÃO DOS COMPRADORES', 'pasta': {'api': 'API', 'email': 'E-mail', 'grupo': 'Grupo'}[canal], 'quando': p['quando']}
    if p['cod'] in ENVIADA: campos['template'] = ENVIADA[p['cod']][0]
    if p['cod'] in EXIST: campos['linha'] = EXIST[p['cod']]
    docs[canal].append(bloco(p['cod'], p['titulo'], campos, texto))
for canal, bl in docs.items():
    open(os.path.join(BASE, 'copy', canal, 'm2-isca-ativacao.md') if os.path.isdir(os.path.join(BASE, 'copy', canal)) else
         (os.makedirs(os.path.join(BASE, 'copy', canal)) or os.path.join(BASE, 'copy', canal, 'm2-isca-ativacao.md')), 'w').write(
        f'---\ntipo: copy\natualizado: {AGORA:%Y-%m-%d}\n---\n\n# HT33 · Meteórico 2, Fluxo da Isca e Ativação · {canal}\n\n'
        'Gerado por pecas/fonte/gera-copies-m2.py a partir dos exports do painel (copy/meteorico-m2, copy/ativacao-ht33). Não editar à mão.\n\n' + '\n'.join(bl))
    print(canal, len(bl), 'peças')
if '--planilha' in sys.argv:
    for aba, rows in linhas.items():
        for r, v in sorted(rows.items()):
            o = subprocess.run(['python3', '-I', PONTE, 'gravar', PLAN, f"'{aba}'!A{r}:J{r}", json.dumps([v], ensure_ascii=False)], capture_output=True, text=True)
            print(aba, r, v[0], v[9], o.stdout.strip()[:40])
