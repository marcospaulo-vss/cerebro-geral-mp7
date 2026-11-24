"""Troca a trava fixa (LIGADO = false) do onboarding por chaves na tabela do painel (chave 'liga': {api, email}). Uso: python3 -I chave-liga.py
Sem a linha 'liga', ou com erro de leitura, tudo fica DESLIGADO. Quem liga e desliga é o painel (aba API e E-mail), só administrador."""
import json, os, urllib.request
K=open(os.path.expanduser('~/.config/n8n/api_key')).read().strip(); N='https://n8n.grupoparticipa.app.br/api/v1'; W='GJrngcnDNPAi10GO'
def api(m,c,b=None):
    r=urllib.request.Request(N+c,data=json.dumps(b).encode() if b is not None else None,method=m,headers={'X-N8N-API-KEY':K,'Content-Type':'application/json'})
    with urllib.request.urlopen(r,timeout=60) as x: return json.loads(x.read())
w=api('GET','/workflows/'+W); nos=[n for n in w['nodes'] if n['name']!='Chaves do painel']; con=w['connections']
q=next(n for n in nos if n['name']=='Quem é novo'); j=q['parameters']['jsCode']
if 'const LIGADO' in j:
    j=j.replace("// TRAVA: com LIGADO = false só o número de teste (1203) é processado. Trocar para true só com a ordem do Marcos Paulo.\nconst LIGADO = false;","// CHAVES: ligadas e desligadas pelo painel (só administrador). Sem a chave, só o número de teste (1203) é processado.\nconst LIGA = (() => { try { const l = $('Chaves do painel').all().map(i => i.json).find(x => x.chave === 'liga'); return JSON.parse(l?.valor || '{}'); } catch (e) { return {}; } })();\nconst API_ON = LIGA.api === true, EMAIL_ON = LIGA.email === true;")
    j=j.replace("  if (!LIGADO && !teste) continue;\n","")
    j=j.replace("if (telefone && !sai.has(telefone)","if ((API_ON || teste) && telefone && !sai.has(telefone)").replace("  if (/^[^@","  if ((EMAIL_ON || teste) && /^[^@")
    assert 'LIGADO' not in j and 'API_ON || teste' in j and 'EMAIL_ON || teste' in j, j
    q['parameters']['jsCode']=j
no={'id':'00000000-0000-4000-9000-000000000092','name':'Chaves do painel','type':'n8n-nodes-base.dataTable','typeVersion':1.1,'position':[784,260],'executeOnce':True,'alwaysOutputData':True,'onError':'continueRegularOutput','parameters':{'resource':'row','operation':'get','dataTableId':{'__rl':True,'mode':'id','value':'5pmeWE93C18XDlhE'},'returnAll':True}}
nos.append(no); con['Sairam']={'main':[[{'node':'Chaves do painel','type':'main','index':0}]]}; con['Chaves do painel']={'main':[[{'node':'Quem é novo','type':'main','index':0}]]}
api('PUT','/workflows/'+W,{'name':w['name'],'nodes':nos,'connections':con,'settings':{'executionOrder':'v1','timezone':'America/Sao_Paulo'}}); print('ok'); print(j)
