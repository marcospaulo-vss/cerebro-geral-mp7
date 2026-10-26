"""Documento de revisão de cada peça em HTML (o Drive converte em Google Doc e embute as imagens):
título, ficha, prévia de como o lead recebe, arte e copy. Fonte: o .md da copy e as imagens no gist.
Uso: python3 -I gera-doc-html.py <pasta-do-projeto> <manifesto.json> <previas.json> <pasta-de-saida>"""
import html, json, os, re, sys
raiz, man, prev, saida = sys.argv[1:]
GIST = 'https://gist.githubusercontent.com/marcospaulo-vss/e09793edc0d59dcf45f504d949a8b8b7/raw/'
os.makedirs(saida, exist_ok=True)
previas = {p['id']: p for p in json.load(open(prev))}

def inline(s):
    s = html.escape(s, quote=False)
    s = re.sub(r'\*\*(.+?)\*\*', r'<b>\1</b>', s)
    s = re.sub(r'`([^`]+)`', r'\1', s)
    return s

def corpo(md):  # markdown simples das copies -> html (tabela, citação, parágrafos)
    out, linhas, i = [], md.split('\n'), 0
    while i < len(linhas):
        l = linhas[i]
        if l.startswith('|'):
            rows = []
            while i < len(linhas) and linhas[i].startswith('|'):
                if not re.match(r'^\|[-| ]+\|$', linhas[i]): rows.append([c.strip() for c in linhas[i].strip('|').split('|')])
                i += 1
            rows = [r for r in rows if any(r)]
            out.append('<table border="1" cellpadding="5">' + ''.join(
                f'<tr><td><b>{inline(r[0])}</b></td><td>{inline(r[1] if len(r) > 1 else "")}</td></tr>' for r in rows) + '</table>')
            continue
        if l.startswith('>'):
            bloco = []
            while i < len(linhas) and linhas[i].startswith('>'):
                bloco.append(linhas[i][1:].lstrip()); i += 1
            paras = '\n'.join(bloco).split('\n\n')
            out.append('<table cellpadding="14" style="border-collapse:collapse;width:100%"><tr><td style="background:#f6f6f6;border-left:4px solid #EF7D00">'
                       + ''.join(f'<p>{inline(p).replace(chr(10), "<br>")}</p>' for p in paras) + '</td></tr></table>')
            continue
        if l.startswith('# '): out.append(f'<h1>{inline(l[2:])}</h1>')
        elif l.strip(): out.append(f'<p>{inline(l)}</p>')
        i += 1
    return out

docs = []
for p in json.load(open(man)):
    cod = p['codigo']; pv = previas[cod.lower()]
    md = p['corpo'] if p['fase'] == 'Aquecimento' else open(os.path.join(raiz, p['arquivo'])).read().split('---\n', 2)[2]
    partes = corpo(md)
    largura = 470 if pv['tipo'] == 'email' else 300
    titulo_prev = {'api': 'Prévia no WhatsApp (API, número da Dra. Elaine)', 'grupo': 'Prévia no grupo do WhatsApp',
                   'descricao': 'Prévia do nome e da descrição do grupo', 'email': 'Prévia do e-mail aberto'}[pv['tipo']]
    bloco = [f'<h2>{titulo_prev}</h2>', f'<p><img src="{GIST}previa_{cod.lower()}.jpg" width="{largura}"></p>',
             '<p style="color:#888">Nome de exemplo: Maria. Links entre colchetes ainda não existem.</p>']
    if pv.get('img'):
        arte = os.path.basename(pv['img'])
        bloco += ['<h2>Arte do envio</h2>', f'<p><a href="{GIST}{arte}">{arte}</a> (1080 × 1350, abrir para baixar)</p>']
    bloco.append('<h2>Copy</h2>')
    # prévia logo depois da ficha (h1 + tabela)
    k = next((j for j, x in enumerate(partes) if x.startswith('<table border')), 0) + 1
    doc = '<html><body>' + ''.join(partes[:k] + bloco + partes[k:]) + '</body></html>'
    nome = os.path.join(saida, cod + '.html'); open(nome, 'w').write(doc)
    docs.append(dict(codigo=cod, fase=p['fase'], canal=p['canal'], titulo=p['titulo'].replace('/', '-'), arquivo=nome))
json.dump(docs, open(os.path.join(saida, 'docs.json'), 'w'), ensure_ascii=False, indent=1)
print(len(docs), 'documentos')
