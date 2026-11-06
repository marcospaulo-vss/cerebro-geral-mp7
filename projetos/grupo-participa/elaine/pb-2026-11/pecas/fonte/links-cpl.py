"""Links rastreados dos CPLs 1, 2 e 3 do PB: um link do Switchy por peça, trocado nos arquivos da régua (md e html) e na coluna LINK da planilha, com a fórmula de cliques.
Docs do Drive: --drive troca o texto nos próprios Docs (mantém id, comentários e ajustes da equipe) e exige a operação doc_trocar na ponte.
Uso: python3 -I links-cpl.py [--links] [--arquivos] [--planilha] [--drive] [--listar]"""
import csv, glob, json, os, re, subprocess, sys, time, urllib.error, urllib.request
BASE = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '../..'))
PONTE = os.path.normpath(os.path.join(BASE, '../../../../automacao/planilha-local/planilha.py'))
PLAN = '1lE29JOLNUyfqk8FaZxGtcQYPtm0UeTOoqnUZajB916M'; DOM = 'o.patrimoniobrasil.com.br'
YT = {'1': 'XpetEf8XO6k', '2': 'M0UcF-x3Oy4', '3': 'qGWg8Djk2w4'}
CANCELADAS = {'CT-F3-G'}
ids = {r[0]: r[1] for r in csv.reader(open(f'{BASE}/cpl/drive-ids.tsv'), delimiter='\t') if len(r) > 1}
def ponte(*a):
    for i in range(4):
        r = subprocess.run(['python3', '-I', PONTE, *a], capture_output=True, text=True, timeout=300)
        try:
            d = json.loads(r.stdout)
            if d.get('ok'): return d['r']
            raise RuntimeError(d)
        except Exception as e:
            err = e; time.sleep(8)
    raise RuntimeError(err)
pecas = {}
for f in sorted(glob.glob(f'{BASE}/cpl/**/*.md', recursive=True)):
    s = open(f).read(); m = re.search(r'^codigo:\s*(\S+)', s, re.M); k = set(re.findall(r'\[LINK_CPL([123])\]', s))
    if not m or m.group(1) in CANCELADAS: continue
    canal = os.path.relpath(f, BASE).split('/')[2]
    if len(k) > 1: sys.exit(f'{f} tem mais de um CPL')
    h = os.path.join(os.path.dirname(f), 'html', os.path.basename(f)[:-3] + '.html')
    cod = m.group(1); slug = cod.lower()
    prev = pecas.get(cod)
    pecas[cod] = dict(cod=cod, md=f, html=h, canal=canal, slug=slug, n=(k.pop() if k else None))
reg = f'{BASE}/cpl/links-cpl.tsv'
if os.path.exists(reg):
    for r in csv.reader(open(reg), delimiter='\t'):
        if r[0] in pecas and not pecas[r[0]]['n']: pecas[r[0]]['n'] = r[1]
lista = [p for p in pecas.values() if p['n']]
url = lambda p: f"https://{DOM}/{p['slug']}"
if '--listar' in sys.argv:
    for p in lista: print(p['cod'], p['n'], p['canal'], url(p))
    print(len(lista))
if '--links' in sys.argv:
    K = open(os.path.expanduser('~/.config/switchy/api_key')).read().strip()
    for p in lista:
        dest = f"https://www.youtube.com/watch?v={YT[p['n']]}&utm_source={p['canal']}&utm_medium=mensageria&utm_campaign=seminario-conjunto-2026-11&utm_content={p['slug']}"
        b = {'link': {'domain': DOM, 'id': p['slug'], 'url': dest, 'title': f"CPL {p['n']} · {p['cod']}", 'tags': ['pb-2026-11', 'cpl', f"cpl{p['n']}", p['canal']]}}
        q = urllib.request.Request('https://api.switchy.io/v1/links/create', data=json.dumps(b).encode(), headers={'Api-Authorization': K, 'Content-Type': 'application/json', 'User-Agent': 'pb-mensageria'}, method='POST')
        try: urllib.request.urlopen(q, timeout=60); print('ok', p['slug'], flush=True)
        except urllib.error.HTTPError as e: print('ERRO', p['slug'], e.code, e.read()[:150], flush=True)
        time.sleep(0.4)
    with open(reg, 'w') as o:
        for p in lista: o.write(f"{p['cod']}\t{p['n']}\t{p['canal']}\t{url(p)}\n")
if '--arquivos' in sys.argv:
    n = 0
    for p in lista:
        for f in (p['md'], p['html']):
            if not os.path.exists(f): continue
            s = open(f).read(); t = s.replace(f"[LINK_CPL{p['n']}]", url(p))
            if t != s: open(f, 'w').write(t); n += 1
    print('arquivos alterados', n)
if '--planilha' in sys.argv:
    por_doc = {ids[p['cod']]: p for p in lista if p['cod'] in ids}
    dados = []; vistos = {}; faltou = []
    for aba, cli in (('API', True), ('GRUPO', True), ('E-MAIL', False), ('LIGAÇÃO', True)):
        v = ponte('ler', PLAN, f'{aba}!A1:J130'); fo = ponte('formulas', PLAN, f'{aba}!A1:J130')
        for i, (x, y) in enumerate(zip(v, fo), 1):
            m = re.fullmatch(r'\[LINK_CPL([123])\]', x[4].strip())
            if not m: continue
            d = re.search(r'/document/d/([\w-]+)', y[6]); p = por_doc.get(d.group(1)) if d else None
            if x[9] == 'CANCELADO': print('cancelada, sem link:', aba, i); continue
            if not p or p['n'] != m.group(1): faltou.append((aba, i, x[3], m.group(0), p and p['cod'])); continue
            dados.append({'range': f'{aba}!E{i}', 'values': [[f'=HYPERLINK("{url(p)}";"🔗 CPL {p["n"]}")']]})
            vistos.setdefault(p['slug'], []).append(f'{aba}!{i}')
            if cli:
                dados.append({'range': f'{aba}!P{i}', 'values': [[f'=IFERROR(VALUE(VLOOKUP("{p["slug"]}";PAINEL!$Y:$Z;2;0));"")']]})
                if aba == 'API': dados.append({'range': f'{aba}!Q{i}', 'values': [[f'=IFERROR(TEXT(P{i}/L{i};"0.0%");"")']]})
    print('células', len(dados), 'peças', len(vistos)); print('não casou:', faltou); print('link em mais de uma linha:', {k: w for k, w in vistos.items() if len(w) > 1}); print('peça sem linha:', [p['cod'] for p in lista if p['slug'] not in vistos])
    grupos = {}
    for d in dados:
        aba, c = d['range'].split('!'); grupos.setdefault((aba, c[0]), []).append((int(c[1:]), d['values'][0][0]))
    for (aba, col), cel in grupos.items():
        cel.sort(); i = 0
        while i < len(cel):
            j = i
            while j + 1 < len(cel) and cel[j + 1][0] == cel[j][0] + 1: j += 1
            ponte('gravar', PLAN, f'{aba}!{col}{cel[i][0]}:{col}{cel[j][0]}', json.dumps([[x[1]] for x in cel[i:j + 1]])); i = j + 1
if '--drive' in sys.argv:
    for p in lista:
        if p['cod'] not in ids: print('sem doc', p['cod']); continue
        print(p['cod'], ponte('doc_trocar', ids[p['cod']], f"[LINK_CPL{p['n']}]", url(p)), flush=True)
