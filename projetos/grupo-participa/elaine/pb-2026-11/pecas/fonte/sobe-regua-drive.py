"""Sobe a régua completa do PB para o Drive: uma pasta por fase, uma subpasta por canal, um Google Doc por peça (ficha + copy),
e o documento 00 · RÉGUA COMPLETA (temas e grade) na raiz da pasta da régua. Grava os ids em cpl/drive-ids.tsv.
As funções inline e corpo são as do gera-doc-html.py.
Uso: python3 -I sobe-regua-drive.py <pasta-do-projeto> <manifesto.json> <pasta-temporária> <previas.json> [códigos...]"""
import html as H, json, os, re, subprocess, sys
raiz, man, tmp, prev_arq = sys.argv[1:5]
GIST = 'https://gist.githubusercontent.com/marcospaulo-vss/e09793edc0d59dcf45f504d949a8b8b7/raw/'
PREV = {x['codigo']: x for x in json.load(open(prev_arq)) if x.get('codigo')}
AQUI = os.path.dirname(os.path.abspath(__file__))
PONTE = os.path.normpath(os.path.join(AQUI, '../../../../../../automacao/planilha-local/planilha.py'))
REGUA = '15LqpXTirD28921vzrYesiUtnC1qa2oLi'  # pasta "Régua de mensageria" do PB, dentro de 01.4 - DISPAROS
PASTAS = {'CONTAGEM': '02 · Contagem · 05 a 08-11', 'CPL 1': '03 · CPL 1 · seg 09-11', 'CPL 2': '04 · CPL 2 · ter 10-11', 'CPL 3': '05 · CPL 3 · qua 11-11 · abertura do carrinho',
          'REPLAY': '06 · Replay · qui 12-11', 'TREPLAY': '07 · Treplay · sex 13-11', 'CARRINHO': '08 · Carrinho · sáb 14-11', 'FECHAMENTO': '09 · Fechamento · dom 15-11'}
os.makedirs(tmp, exist_ok=True)
def inline(s):
    s = H.escape(s, quote=False)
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

def ent(s):  # emoji fora do BMP se perde no Apps Script: vai como entidade HTML
    return ''.join(c if ord(c) < 0x10000 else f'&#{ord(c)};' for c in s)

def ponte(*a):
    for _ in range(3):
        try:
            r = subprocess.run(['python3', '-I', PONTE, *a], capture_output=True, text=True, timeout=120)
            d = json.loads(r.stdout)
            if d.get('ok'): return d['r']
            err = d.get('erro')
        except Exception as e: err = str(e)
    raise SystemExit(f'{a[0]} {a[2:3]}: {err}')

pastas = {}
def pasta(fase, canal):
    k = (fase, canal)
    if k not in pastas:
        mae = ponte('pasta', REGUA, PASTAS[fase])
        pastas[k] = ponte('pasta', mae, canal)
    return pastas[k]

ids = {}
arq = os.path.join(raiz, 'cpl', 'drive-ids.tsv')
if os.path.exists(arq):
    for l in open(arq):
        if '\t' in l: c, i = l.rstrip('\n').split('\t'); ids[c] = i
pecas = json.load(open(man))
so = set(sys.argv[5:]) if len(sys.argv) > 5 else None
for p in pecas:
    if so and p['codigo'] not in so: continue
    md = p.get('corpo') or open(os.path.join(raiz, p['arquivo'])).read().split('---\n', 2)[2]
    aviso = ('<p style="color:#BC3709"><b>Em revisão:</b> os trechos entre colchetes dependem de decisão ou link que ainda não existe.</p>'
             if '[' in open(os.path.join(raiz, p['arquivo'])).read().split('---\n', 2)[2] else '')
    partes = corpo(md)
    v = PREV.get(p['codigo'])
    if v:  # API, grupo e e-mail: prévia e arte logo depois da ficha, copy embaixo
        tit = {'api': 'Prévia no WhatsApp', 'grupo': 'Prévia no grupo do WhatsApp', 'emailhtml': 'Prévia do e-mail aberto'}[v['tipo']]
        larg = 470 if v['tipo'] == 'emailhtml' else 300
        bl = [f'<h2>{tit}</h2>', f'<p><img src="{GIST}{v["id"]}.jpg" width="{larg}"></p>', '<p style="color:#888">Nome de exemplo: Maria. O que está entre colchetes ainda não existe.</p>', '<h2>Arte</h2>']
        if v.get('arte_pub'):
            bl.append(f'<p><img src="{GIST}{v["arte_pub"]}" width="300"></p>')
            bl.append(f'<p>{H.escape(v["arte_rotulo"])}</p>' if v['arte_existe'] else f'<p style="color:#BC3709"><b>Ainda não existe:</b> {H.escape(v["arte_rotulo"])}. O quadro acima só marca o lugar da arte.</p>')
        else: bl.append('<p>Esta peça sai sem arte.</p>')
        if v['tipo'] == 'emailhtml':
            hid = ponte('subir_url', ponte('pasta', pasta(p['fase'], p['canal']), 'HTML'), p['codigo'].lower() + '.html', f'{GIST}email_{p["codigo"].lower()}.html')
            hid = hid['id'] if isinstance(hid, dict) else hid
            bl += ['<h2>HTML do e-mail</h2>', f'<p><a href="https://drive.google.com/file/d/{hid}/view">Abrir o arquivo HTML no Drive</a>, pronto para colar no ActiveCampaign.</p>']
        bl.append('<h2>Copy</h2>')
        k = next((j for j, x in enumerate(partes) if x.startswith('<table border')), 0) + 1
        partes = partes[:k] + bl + partes[k:]
    html = f'<html><head><meta charset="utf-8"></head><body>{aviso}' + ''.join(partes) + '</body></html>'
    f = os.path.join(tmp, p['codigo'] + '.html'); open(f, 'w').write(ent(html))
    r = ponte('doc_html', pasta(p['fase'], p['canal']), p['titulo'].replace('/', '-').replace('`', ''), f)
    ids[p['codigo']] = r['id']; print(p['codigo'], r['id'], flush=True)
    open(arq, 'w').write(''.join(f'{c}\t{i}\n' for c, i in sorted(ids.items())))

if so: sys.exit()  # subida parcial não refaz a régua: o link dela está em outros lugares
# documento-índice: a régua completa (temas + grade), com o link de cada doc
md = open(os.path.join(raiz, 'planos', 'regua-completa.md')).read().split('---\n', 2)[2]
linhas = []
for l in md.split('\n'):
    m = re.match(r'^\| (\S+(?: \d)?) \| (\d\d/\d\d) \|.*?\| ([A-Z0-9-]+) \|', l)
    if m and m.group(3) in ids: l = l.replace(f'| {m.group(3)} |', f'| {m.group(3)} [doc: https://docs.google.com/document/d/{ids[m.group(3)]}/edit] |', 1)
    linhas.append(l)
out, i, L = [], 0, linhas
while i < len(L):
    if L[i].startswith('|'):
        rows = []
        while i < len(L) and L[i].startswith('|'):
            if not re.match(r'^\|[-| ]+\|$', L[i]): rows.append([c.strip() for c in L[i].strip('|').split('|')])
            i += 1
        cel = lambda c: re.sub(r'\[doc: (\S+)\]', r'<a href="\1">abrir</a>', inline(c))
        out.append('<table border="1" cellpadding="4" style="border-collapse:collapse;font-size:9pt">' + ''.join(
            '<tr>' + ''.join((f'<td style="background:#434343;color:#fff"><b>{cel(c)}</b></td>' if k == 0 else f'<td>{cel(c)}</td>') for c in r) + '</tr>'
            for k, r in enumerate(rows)) + '</table>')
        continue
    l = L[i]
    if l.startswith('# '): out.append(f'<h1>{inline(l[2:])}</h1>')
    elif l.startswith('## '): out.append(f'<h2>{inline(l[3:])}</h2>')
    elif l.startswith('- '): out.append(f'<p>• {inline(l[2:])}</p>')
    elif l.strip(): out.append(f'<p>{inline(re.sub(r"\[\[[^|\]]*\|([^\]]*)\]\]", r"\1", l))}</p>')
    i += 1
f = os.path.join(tmp, 'REGUA.html'); open(f, 'w').write(ent('<html><head><meta charset="utf-8"></head><body>' + ''.join(out) + '</body></html>'))
r = ponte('doc_html', ponte('pasta', REGUA, '00 · Régua e planos'), '00 · RÉGUA COMPLETA · Patrimônio Brasil · temas e grade', f, '--substituir')
ids['REGUA-COMPLETA'] = r['id']
open(arq, 'w').write(''.join(f'{c}\t{i}\n' for c, i in sorted(ids.items())))
print('REGUA-COMPLETA', r['id'])
