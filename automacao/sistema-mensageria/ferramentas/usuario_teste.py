"""Cria ou apaga um usuário de teste (admin) no painel, para conferir a tela sem usar a conta de ninguém.
Uso: python3 -I usuario_teste.py cria|apaga [nome]. A sessão fica em ~/.local/share/painel/sess (ou sess-<nome>), fora do git. Sempre apagar no fim.
Com [nome], o usuário é claude-teste-<nome>@example.com: duas sessões testando ao mesmo tempo não apagam o teste uma da outra."""
import json,os,urllib.request,urllib.parse,hashlib,secrets,time,sys
K=open(os.path.expanduser('~/.config/n8n/api_key')).read().strip(); N='https://n8n.grupoparticipa.app.br/api/v1'; TB='Jug3CxLxO5WnzYq2'; E='claude-teste'+('-'+sys.argv[2] if len(sys.argv)>2 else '')+'@example.com'; SP=os.path.expanduser('~/.local/share/painel/sess'+('-'+sys.argv[2] if len(sys.argv)>2 else ''))
def api(m,c,b=None):
    r=urllib.request.Request(N+c,data=json.dumps(b).encode() if b is not None else None,method=m,headers={'X-N8N-API-KEY':K,'Content-Type':'application/json'}); return json.loads(urllib.request.urlopen(r,timeout=60).read() or b'null')
def apaga(ch):
    f=urllib.parse.quote(json.dumps({'type':'and','filters':[{'columnName':'chave','condition':'eq','value':ch}]})); return api('DELETE',f'/data-tables/{TB}/rows/delete?filter={f}')
os.makedirs(os.path.expanduser('~/.local/share/painel'),exist_ok=True)
if sys.argv[1]=='cria':
    t=secrets.token_hex(32); u={'email':E,'nome':'Claude teste','papel':'admin','status':'ativo','hash':'','criado':0}
    api('POST',f'/data-tables/{TB}/rows',{'data':[{'chave':'user:'+E,'valor':json.dumps(u),'quando':''},{'chave':'sess:'+hashlib.sha256(t.encode()).hexdigest(),'valor':json.dumps({'email':E,'exp':int(time.time()*1000)+5400000}),'quando':''}]})
    open(os.open(SP,os.O_CREAT|os.O_WRONLY|os.O_TRUNC,0o600),'w').write(t)
else:
    for r in api('GET',f'/data-tables/{TB}/rows?limit=200')['data']:
        if r['chave']=='user:'+E or (r['chave'].startswith(('sess:','falha:')) and E in r['valor']): apaga(r['chave'])
    if os.path.exists(SP): os.remove(SP)
print('ok')
