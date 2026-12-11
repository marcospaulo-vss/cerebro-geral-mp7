"""Acesso à API do n8n para o livro de disparos (chave em ~/.config/n8n/api_key). Nada aqui envia mensagem."""
import json, os, urllib.request, urllib.parse, urllib.error
K = open(os.path.expanduser('~/.config/n8n/api_key')).read().strip()
N = 'https://n8n.grupoparticipa.app.br/api/v1'
PROJ = '978PYIAI4Q7wqt9k'

def api(m, c, b=None):
    r = urllib.request.Request(N + c, data=json.dumps(b).encode() if b is not None else None, method=m,
                               headers={'X-N8N-API-KEY': K, 'Content-Type': 'application/json'})
    try:
        with urllib.request.urlopen(r, timeout=120) as x:
            t = x.read(); return json.loads(t) if t else {}
    except urllib.error.HTTPError as e:
        print(m, c[:120], e.code, e.read().decode()[:400]); raise

def linhas(tab, filtros=None, limite=None):
    """Lê todas as linhas de uma tabela (250 por página), com filtro opcional [(coluna, condição, valor)]."""
    q = ''
    if filtros:
        q = '&filter=' + urllib.parse.quote(json.dumps({'type': 'and', 'filters': [{'columnName': a, 'condition': b, 'value': v} for a, b, v in filtros]}))
    out, cur = [], None
    while True:
        j = api('GET', f'/data-tables/{tab}/rows?limit=250{q}' + (f'&cursor={cur}' if cur else ''))
        out += j['data']; cur = j.get('nextCursor')
        if not cur or (limite and len(out) >= limite): return out

def tabela(nome, colunas):
    """Acha ou cria a tabela; colunas = [(nome, 'string'|'number')]."""
    j = api('GET', '/data-tables?limit=100&filter=' + urllib.parse.quote(json.dumps({'name': nome})))
    for t in j.get('data', []):
        if t['name'] == nome: return t['id']
    t = api('POST', '/data-tables', {'name': nome, 'projectId': PROJ, 'columns': [{'name': a, 'type': b} for a, b in colunas]})
    print('tabela criada', nome, t['id']); return t['id']
