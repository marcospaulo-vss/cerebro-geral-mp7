"""Conferência automática do painel. Roda sozinha antes de subir (sobe_painel.py) e para tudo se algo falhar.
1) sintaxe da tela e de todo .js; 2) testes da aprovação; 3) o resumo (agrega.js) rodando com os dados de agora.
Uso: python3 -I confere.py   (só lê; nada muda no n8n)"""
import json, os, re, subprocess, sys, tempfile, urllib.request, urllib.parse
D = os.path.dirname(os.path.abspath(__file__)); H = os.path.expanduser
K = open(H('~/.config/n8n/api_key')).read().strip(); N = 'https://n8n.grupoparticipa.app.br/api/v1'
erros = []
def node(*a):
    r = subprocess.run(['node', *a], capture_output=True, text=True, timeout=120); return r.returncode, (r.stdout + r.stderr).strip()
with tempfile.TemporaryDirectory() as tmp:
    js = re.findall(r'<script[^>]*>(.*?)</script>', open(D + '/tela.html').read(), re.S)
    open(tmp + '/tela.js', 'w').write(max(js, key=len)); c, o = node('--check', tmp + '/tela.js')
    if c: erros.append('tela.html com erro de sintaxe: ' + next((x for x in o.splitlines() if 'Error' in x), o.splitlines()[-1])[:200])
    for f in sorted([x for x in os.listdir(D) if x.endswith('.js')] + ['acesso/' + x for x in os.listdir(D + '/acesso') if x.endswith('.js')]):
        c, o = node('-e', "new Function(require('fs').readFileSync(process.argv[1],'utf8'))", D + '/' + f)
        if c: erros.append(f + ' com erro de sintaxe: ' + next((x for x in o.splitlines() if 'Error' in x), o.splitlines()[-1])[:200])
    c, o = node(D + '/testes/teste_revisao.js'); print(o)
    if c: erros.append('testes da aprovação falharam')
    linhas, cur = [], None
    while True:
        q = '/data-tables/5pmeWE93C18XDlhE/rows?limit=250' + ('&cursor=' + urllib.parse.quote(cur) if cur else '')
        j = json.loads(urllib.request.urlopen(urllib.request.Request(N + q, headers={'X-N8N-API-KEY': K}), timeout=60).read())
        linhas += [{k: r.get(k) for k in ('chave', 'valor', 'quando')} for r in j['data']]; cur = j.get('nextCursor')
        if not cur: break
    p = os.path.join(tmp, 'painel.json'); open(os.open(p, os.O_CREAT | os.O_WRONLY, 0o600), 'w').write(json.dumps(linhas))
    c, o = node(D + '/testes/teste_agrega.js', p); print(o)
    if c: erros.append('o resumo do painel falhou com os dados de agora')
    c, o = node(D + '/testes/teste_alarme.js', p); print(o)
    if c: erros.append('os testes do alarme falharam')
if erros: print('\nNÃO SOBE: ' + '; '.join(erros)); sys.exit(1)
print('conferência ok')
