"""Sobe os 3 fluxos do painel do Seminário 07/12 no n8n. Uso: python3 -I sobe_painel.py   (chave de acesso em ~/.config/painel/sem-07)"""
import json, os, secrets, sys; sys.dont_write_bytecode=True
import urllib.request, urllib.error
D=os.path.dirname(os.path.abspath(__file__)); H=os.path.expanduser
K=open(H('~/.config/n8n/api_key')).read().strip(); N='https://n8n.grupoparticipa.app.br/api/v1'
PONTE=open(H('~/.config/planilha/ponte')).read().split()[0]; REM=open(H('~/.config/infobip/remetente_1864')).read().strip()
AC='https://drmarciosa79109.api-us1.com'; IBU='https://8k6q23.api-us.infobip.com'; MENS='1iUl1EgFvVJnixnumHY-LAuVMpIw14AAPuywtOnFkVYE'
TAB={'painel':'5pmeWE93C18XDlhE','Envios':'r1mS8Olu7WP5j1T8','Cliques':'AFTWMJ6gH3zqCHt3','Sairam':'932K3I6K72cv8HFO','Grupo':'96lANiELSLkkpP7O','Entregas':'xjbrpGTAUXlRHHh5'}
os.makedirs(H('~/.config/painel'),exist_ok=True); kp=H('~/.config/painel/sem-07')
if not os.path.exists(kp): open(os.open(kp,os.O_CREAT|os.O_WRONLY,0o600),'w').write(secrets.token_hex(12))
CH=open(kp).read().strip()
def api(m,c,b=None):
    r=urllib.request.Request(N+c,data=json.dumps(b).encode() if b is not None else None,method=m,headers={'X-N8N-API-KEY':K,'Content-Type':'application/json'})
    try:
        with urllib.request.urlopen(r,timeout=60) as x: return json.loads(x.read())
    except urllib.error.HTTPError as e: print(m,c,e.code,e.read().decode()[:500]); raise
def no(i,nome,tipo,v,p,y=0,**k): return {'id':f'00000000-0000-4000-9000-{i:012d}','name':nome,'type':'n8n-nodes-base.'+tipo,'typeVersion':v,'position':[200*(i%100),y],'parameters':p,**k}
rl=lambda t:{'__rl':True,'mode':'id','value':TAB[t]}
def dt(i,nome,t,y=0): return no(i,nome,'dataTable',1.1,{'resource':'row','operation':'get','dataTableId':rl(t),'returnAll':True},y,executeOnce=True,alwaysOutputData=True)
def js(i,nome,f,y=0,**k): return no(i,nome,'code',2,{'mode':'runOnceForAllItems','jsCode':open(D+'/'+f).read() if f.endswith('.js') else f},y,**k)
sch=[{'id':k,'displayName':k,'required':False,'defaultMatch':False,'display':True,'type':'string','canBeUsedToMatch':True} for k in ('chave','valor','quando')]
def guarda(i,nome,y=0): return no(i,nome,'dataTable',1.1,{'resource':'row','operation':'upsert','dataTableId':rl('painel'),'matchType':'allConditions','filters':{'conditions':[{'keyName':'chave','condition':'eq','keyValue':'={{ $json.chave }}'}]},'columns':{'mappingMode':'defineBelow','value':{k:'={{ $json.%s }}'%k for k in ('chave','valor','quando')},'matchingColumns':[],'schema':sch},'options':{}},y)
IB={'id':'i5lX6ZNnCHVFmhTb','name':'Infobip'}; ACC={'id':'6pfcXOegya5abC1i','name':'ActiveCampaign'}
def http(i,nome,url,cred=None,y=0,opt=None): return no(i,nome,'httpRequest',4.2,{'method':'GET','url':url,**({'authentication':'genericCredentialType','genericAuthType':'httpHeaderAuth'} if cred else {'sendHeaders':True,'headerParameters':{'parameters':[{'name':'User-Agent','value':'Mozilla/5.0 (Windows NT 10.0; Win64; x64) Chrome/130'}]}}),'options':{'timeout':20000,**(opt or {'response':{'response':{'neverError':True}}})}},y,**({'credentials':{'httpHeaderAuth':cred}} if cred else {}),executeOnce=True,onError='continueRegularOutput')
TX={'response':{'response':{'neverError':True,'responseFormat':'text'}}}
def plan(i,aba): return no(i,'Planilha '+aba,'httpRequest',4.2,{'method':'POST','url':PONTE,'authentication':'genericCredentialType','genericAuthType':'httpCustomAuth','sendBody':True,'specifyBody':'json','jsonBody':json.dumps({'op':'ler','id':MENS,'intervalo':f"'{aba}'!"+('A20:B30' if aba=='CONFIG' else 'A5:S140')}),'options':{'timeout':120000}},credentials={'httpCustomAuth':{'id':'xvWcVinCLH1kvvKn','name':'Ponte planilhas'}},executeOnce=True,onError='continueRegularOutput')
def liga(*trilhas):
    c={}
    for t in trilhas:
        for a,b in zip(t,t[1:]): c.setdefault(a['name'],{'main':[[]]})['main'][0].append({'node':b['name'],'type':'main','index':0})
    return c
S={'executionOrder':'v1','timezone':'America/Sao_Paulo','saveDataSuccessExecution':'none','saveExecutionProgress':False}
cron=lambda i,nome,e,y=0: no(i,nome,'scheduleTrigger',1.2,{'rule':{'interval':[{'field':'cronExpression','expression':e}]}},y)
F={}
# coleta
a=[cron(0,'A cada 2 minutos','*/2 * * * *'),http(1,'AC campanhas',AC+'/api/3/campaigns?limit=100&orders[id]=DESC',ACC),http(2,'AC 653',AC+'/api/3/automations/653',ACC),http(3,'AC 654',AC+'/api/3/automations/654',ACC),http(4,'AC lista',AC+'/api/3/contacts?listid=733&status=1&limit=1',ACC),http(5,'AC email 04',AC+'/api/3/messages/7435',ACC),http(6,'AC email 08',AC+'/api/3/messages/7439',ACC),js(7,'Resumo do e-mail','coleta_ac.js'),guarda(8,'Guardar e-mail')]
b=[cron(100,'A cada 10 minutos','1,11,21,31,41,51 * * * *',300)]+[plan(101+i,n) for i,n in enumerate(('API','E-MAIL','GRUPO','LIGAÇÃO','SMS','CONFIG'))]+[http(107,'Templates',f'{IBU}/whatsapp/2/senders/{REM}/templates?limit=200',IB),http(108,'Qualidade do número',f'{IBU}/whatsapp/1/senders/quality?senders={REM}',IB),http(109,'Saldo',IBU+'/account/1/balance',IB),js(110,'Resumo da planilha e dos links','coleta_lenta.js'),guarda(111,'Guardar planilha e saúde')]
for x in b[1:]: x['position'][1]=300
d=[cron(200,'De hora em hora','6 8-23 * * *',600),http(201,'Link de entrada','https://sndflw.com/i/seminario-2026-12',None,600,{'redirect':{'redirect':{'followRedirects':False}},'response':{'response':{'fullResponse':True,'neverError':True,'responseFormat':'text'}}}),js(202,'Resumo do link','coleta_link.js',600),guarda(203,'Guardar link',600)]
F['[sem-07-2026-12] PAINEL · coleta']=(a+b+d,liga(a,b,d))
# dados
w=no(0,'Pedido do painel','webhook',2.1,{'httpMethod':'POST','path':'painel-seminario-dados','authentication':'none','responseMode':'responseNode','options':{}},webhookId='c1f0a2d4-5b6e-4f70-8a91-0b2c3d4e5f61')
ch=js(1,'Chave certa?',"const k = String($input.first().json.body?.k || '');\nreturn [{ json: { ok: k === '%s', fluxo: $input.first().json.body?.fluxo === '1' } }];"%CH)
i1=no(2,'Pode ver?','if',2.2,{'conditions':{'options':{'caseSensitive':True,'typeValidation':'loose','version':2},'combinator':'and','conditions':[{'id':'1','leftValue':'={{ $json.ok }}','rightValue':True,'operator':{'type':'boolean','operation':'true','singleValue':True}}]},'options':{}})
pg=dt(3,'Painel guardado','painel'); vl=js(4,'Está fresco?',"const a = $('Painel guardado').all().map(i => i.json).find(x => x.chave === 'agg');\nreturn [{ json: { fresco: !!a && Date.now() - Number(a.quando) < 12000, valor: a?.valor || '' } }];")
i2=no(5,'Usa o guardado?','if',2.2,{'conditions':{'options':{'caseSensitive':True,'typeValidation':'loose','version':2},'combinator':'and','conditions':[{'id':'1','leftValue':'={{ $json.fresco }}','rightValue':True,'operator':{'type':'boolean','operation':'true','singleValue':True}}]},'options':{}})
tb=[dt(6+i,n,n,200) for i,n in enumerate(('Envios','Cliques','Sairam','Grupo','Entregas'))]
ag=js(11,'Juntar','agrega.js',200); gg=guarda(12,'Guardar resumo',200)
hd={'responseHeaders':{'entries':[{'name':'Content-Type','value':'application/json; charset=utf-8'},{'name':'Access-Control-Allow-Origin','value':'*'},{'name':'Cache-Control','value':'no-store'}]}}
r1=no(13,'Responder novo','respondToWebhook',1.4,{'respondWith':'text','responseBody':"={{ $('Juntar').first().json.valor }}",'options':hd},200)
r2=no(7,'Responder guardado','respondToWebhook',1.4,{'respondWith':'text','responseBody':'={{ $json.valor }}','options':hd},-150)
i3=no(20,'Quer o desenho?','if',2.2,{'conditions':{'options':{'caseSensitive':True,'typeValidation':'loose','version':2},'combinator':'and','conditions':[{'id':'1','leftValue':"={{ $('Chave certa?').first().json.fluxo }}",'rightValue':True,'operator':{'type':'boolean','operation':'true','singleValue':True}}]},'options':{}},-500)
sys.path.insert(0,D); import monta_fluxo
r4=no(21,'Responder desenho','respondToWebhook',1.4,{'respondWith':'text','responseBody':json.dumps(monta_fluxo.monta(),ensure_ascii=False),'options':hd},-500)
r3=no(8,'Sem acesso','respondToWebhook',1.4,{'respondWith':'text','responseBody':'{"erro":"chave"}','options':{**hd,'responseCode':403}},-320)
c=liga([w,ch,i1],[pg,vl,i2],tb+[ag,gg,r1]); c['Quer o desenho?']={'main':[[{'node':r4['name'],'type':'main','index':0}],[{'node':pg['name'],'type':'main','index':0}]]}; c['Pode ver?']={'main':[[{'node':i3['name'],'type':'main','index':0}],[{'node':r3['name'],'type':'main','index':0}]]}; c['Usa o guardado?']={'main':[[{'node':r2['name'],'type':'main','index':0}],[{'node':tb[0]['name'],'type':'main','index':0}]]}
F['[sem-07-2026-12] PAINEL · dados']=([w,ch,i1,pg,vl,i2]+tb+[ag,gg,r1,r2,r3,r4,i3],c)
# tela
t=[no(0,'Abrir painel','webhook',2.1,{'httpMethod':'GET','path':'painel-seminario','authentication':'none','responseMode':'responseNode','options':{}},webhookId='c1f0a2d4-5b6e-4f70-8a91-0b2c3d4e5f60'),no(1,'Tela','respondToWebhook',1.4,{'respondWith':'text','responseBody':open(D+'/tela.html').read() if os.path.exists(D+'/tela.html') else 'em obras','options':{'responseHeaders':{'entries':[{'name':'Content-Type','value':'text/html; charset=utf-8'},{'name':'Cache-Control','value':'no-store'}]}}})]
F['[sem-07-2026-12] PAINEL · tela']=(t,liga(t))
ja={x['name']:x['id'] for x in api('GET','/workflows?limit=250')['data']}
for nome,(nos,con) in F.items():
    bd={'name':nome,'nodes':nos,'connections':con,'settings':S}
    r=api('PUT','/workflows/'+ja[nome],bd) if nome in ja else api('POST','/workflows',bd); api('POST',f"/workflows/{r['id']}/activate"); print(r['id'],nome)
# inscrições: ramo lateral no fluxo que já lê a planilha a cada 2 minutos (não muda o envio)
W='GJrngcnDNPAi10GO'; x=api('GET','/workflows/'+W); nos=[n for n in x['nodes'] if n['name'] not in ('Painel: inscrições','Painel: guardar inscrições')]
p1=js(90,'Painel: inscrições','coleta_leads.js',onError='continueRegularOutput'); p2=guarda(91,'Painel: guardar inscrições'); p2['onError']='continueRegularOutput'
p1['position']=[448,620]; p2['position']=[672,620]; nos+=[p1,p2]; con=x['connections']; g=con['Leads']['main'][0]
if not any(q['node']==p1['name'] for q in g): g.append({'node':p1['name'],'type':'main','index':0})
con[p1['name']]={'main':[[{'node':p2['name'],'type':'main','index':0}]]}
api('PUT','/workflows/'+W,{'name':x['name'],'nodes':nos,'connections':con,'settings':{k:v for k,v in x['settings'].items() if k in ('executionOrder','timezone')}}); print(W,'inscrições no painel')
print('link: https://n8n.grupoparticipa.app.br/webhook/painel-seminario#<chave em ~/.config/painel/sem-07>')
