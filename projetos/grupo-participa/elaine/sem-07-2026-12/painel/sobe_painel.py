"""Sobe os fluxos do painel do Seminário 07/12 no n8n.
Uso: python3 -I sobe_painel.py [--mostrar] [--forcar]   (chave de acesso em ~/.config/painel/sem-07)
Antes de regravar: roda confere.py (para se falhar), recusa subir de 6 min antes a 6 min depois de um disparo (--forcar só com ordem do Marcos)
e guarda cópia dos fluxos atuais em ~/.local/share/painel/backup/<data> (volta.py desfaz). --mostrar só lista o que mudaria."""
import json, os, secrets, sys; sys.dont_write_bytecode=True
import urllib.request, urllib.error
D=os.path.dirname(os.path.abspath(__file__)); H=os.path.expanduser
K=open(H('~/.config/n8n/api_key')).read().strip(); N='https://n8n.grupoparticipa.app.br/api/v1'
PONTE=open(H('~/.config/planilha/ponte')).read().split()[0]; REM=open(H('~/.config/infobip/remetente_1864')).read().strip()
AC='https://drmarciosa79109.api-us1.com'; IBU='https://8k6q23.api-us.infobip.com'; MENS='1iUl1EgFvVJnixnumHY-LAuVMpIw14AAPuywtOnFkVYE'
TAB={'painel':'5pmeWE93C18XDlhE','Envios':'r1mS8Olu7WP5j1T8','Cliques':'AFTWMJ6gH3zqCHt3','Sairam':'932K3I6K72cv8HFO','Grupo':'96lANiELSLkkpP7O','Entregas':'xjbrpGTAUXlRHHh5','acesso':'Jug3CxLxO5WnzYq2','grupos':'wNSJCOy7yWg1JUaV','Revisao':'sQ0vVFrDOqkN21bw','tabelas':'5mqgLtfbaYhZe10l'}
os.makedirs(H('~/.config/painel'),exist_ok=True); kp=H('~/.config/painel/sem-07')
if not os.path.exists(kp): open(os.open(kp,os.O_CREAT|os.O_WRONLY,0o600),'w').write(secrets.token_hex(12))
CH=open(kp).read().strip()
kr=H('~/.config/painel/sem-07-reler')
if not os.path.exists(kr): open(os.open(kr,os.O_CREAT|os.O_WRONLY,0o600),'w').write(secrets.token_hex(12))
RELER=open(kr).read().strip()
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
def guarda(i,nome,y=0,t='painel'): return no(i,nome,'dataTable',1.1,{'resource':'row','operation':'upsert','dataTableId':rl(t),'matchType':'allConditions','filters':{'conditions':[{'keyName':'chave','condition':'eq','keyValue':'={{ $json.chave }}'}]},'columns':{'mappingMode':'defineBelow','value':{k:'={{ $json.%s }}'%k for k in ('chave','valor','quando')},'matchingColumns':[],'schema':sch},'options':{}},y)
IB={'id':'i5lX6ZNnCHVFmhTb','name':'Infobip'}; ACC={'id':'6pfcXOegya5abC1i','name':'ActiveCampaign'}
def http(i,nome,url,cred=None,y=0,opt=None): return no(i,nome,'httpRequest',4.2,{'method':'GET','url':url,**({'authentication':'genericCredentialType','genericAuthType':'httpHeaderAuth'} if cred else {'sendHeaders':True,'headerParameters':{'parameters':[{'name':'User-Agent','value':'Mozilla/5.0 (Windows NT 10.0; Win64; x64) Chrome/130'}]}}),'options':{'timeout':20000,**(opt or {'response':{'response':{'neverError':True}}})}},y,**({'credentials':{'httpHeaderAuth':cred}} if cred else {}),executeOnce=True,onError='continueRegularOutput')
TX={'response':{'response':{'neverError':True,'responseFormat':'text'}}}
def plan(i,aba): return no(i,'Planilha '+aba,'httpRequest',4.2,{'method':'POST','url':PONTE,'authentication':'genericCredentialType','genericAuthType':'httpCustomAuth','sendBody':True,'specifyBody':'json','jsonBody':json.dumps({'op':'ler','id':MENS,'intervalo':f"'{aba}'!"+{'CONFIG':'A20:B30','LISTAS':'A5:J64','VERBA':'A5:J9','LIVES':'A5:H40','MATERIAIS':'A5:F60','NÚMEROS':'A5:H40'}.get(aba,'A5:AD150')}),'options':{'timeout':120000}},credentials={'httpCustomAuth':{'id':'xvWcVinCLH1kvvKn','name':'Ponte planilhas'}},executeOnce=True,onError='continueRegularOutput')
def formulas(i,aba): return no(i,'Links '+aba,'httpRequest',4.2,{'method':'POST','url':PONTE,'authentication':'genericCredentialType','genericAuthType':'httpCustomAuth','sendBody':True,'specifyBody':'json','jsonBody':json.dumps({'op':'formulas','id':MENS,'intervalo':f"'{aba}'!G5:AD150"}),'options':{'timeout':120000}},credentials={'httpCustomAuth':{'id':'xvWcVinCLH1kvvKn','name':'Ponte planilhas'}},executeOnce=True,onError='continueRegularOutput')
def se(i,nome,expr,y=0): return no(i,nome,'if',2.2,{'conditions':{'options':{'caseSensitive':True,'typeValidation':'loose','version':2},'combinator':'and','conditions':[{'id':'1','leftValue':expr,'rightValue':True,'operator':{'type':'boolean','operation':'true','singleValue':True}}]},'options':{}},y)
def liga(*trilhas):
    c={}
    for t in trilhas:
        for a,b in zip(t,t[1:]): c.setdefault(a['name'],{'main':[[]]})['main'][0].append({'node':b['name'],'type':'main','index':0})
    return c
S={'executionOrder':'v1','timezone':'America/Sao_Paulo','saveDataSuccessExecution':'none','saveExecutionProgress':False}
cron=lambda i,nome,e,y=0: no(i,nome,'scheduleTrigger',1.2,{'rule':{'interval':[{'field':'cronExpression','expression':e}]}},y)
F={}
sys.path.insert(0,D); import monta_fluxo
DES=monta_fluxo.monta(); LIBR=lambda t:t.replace('/*LIB*/',open(D+'/revisao_lib.js').read().replace('const ONB = {}; /*ONB*/','const ONB = '+json.dumps(DES['versoes'],ensure_ascii=False)+';').replace('const VC = {}; /*VC*/','const VC = '+json.dumps(DES['vc'],ensure_ascii=False)+';'))
# coleta
a=[cron(0,'A cada 2 minutos','*/2 * * * *'),http(1,'AC campanhas',AC+'/api/3/campaigns?limit=100&orders[id]=DESC',ACC),http(2,'AC 653',AC+'/api/3/automations/653',ACC),http(3,'AC 654',AC+'/api/3/automations/654',ACC),http(4,'AC lista',AC+'/api/3/contacts?listid=732&status=1&limit=1',ACC),http(5,'AC email 04',AC+'/api/3/messages/7435',ACC),http(6,'AC email 08',AC+'/api/3/messages/7439',ACC),http(10,'AC 653 últimos',AC+'/api/3/contactAutomations?filters[seriesid]=653&include=contact&limit=100&orders[adddate]=DESC',ACC),no(9,'AC antes','dataTable',1.1,{'resource':'row','operation':'get','dataTableId':rl('painel'),'matchType':'anyCondition','filters':{'conditions':[{'keyName':'chave','condition':'eq','keyValue':'ac_dia'},{'keyName':'chave','condition':'eq','keyValue':'ac'}]},'returnAll':True},0,executeOnce=True,alwaysOutputData=True),js(7,'Resumo do e-mail','coleta_ac.js'),guarda(8,'Guardar e-mail')]
b=[cron(100,'A cada 10 minutos','1,11,21,31,41,51 * * * *',300)]+[plan(101+i,n) for i,n in enumerate(('API','E-MAIL','GRUPO','LIGAÇÃO','SMS','CONFIG','LISTAS','VERBA','LIVES'))]+[plan(119,'MATERIAIS'),plan(120,'NÚMEROS'),no(121,'Cliques Switchy','httpRequest',4.2,{'method':'POST','url':'https://graphql.switchy.io/v1/graphql','authentication':'genericCredentialType','genericAuthType':'httpHeaderAuth','sendBody':True,'specifyBody':'json','jsonBody':json.dumps({'query':'query{links(where:{domain:{_eq:"o.guardioesdolegado.com.br"}},limit:400,order_by:{createdDate:desc}){id clicks}}'}),'options':{'timeout':30000,'response':{'response':{'neverError':True}}}},300,credentials={'httpHeaderAuth':{'id':'bx2CVtR8WT2xeclF','name':'Switchy API (Api-Authorization)'}},executeOnce=True,onError='continueRegularOutput'),formulas(110,'API'),formulas(111,'E-MAIL'),formulas(116,'GRUPO'),formulas(117,'LIGAÇÃO'),formulas(118,'SMS'),http(112,'Qualidade do número',f'{IBU}/whatsapp/1/senders/quality?senders={REM}',IB),http(113,'Saldo',IBU+'/account/1/balance',IB),js(114,'Resumo da planilha e dos links','coleta_lenta.js'),guarda(115,'Guardar planilha e saúde')]
b2=no(99,'Salvaram no painel','webhook',2.1,{'httpMethod':'POST','path':'painel-sem07-reler-'+RELER,'authentication':'none','responseMode':'onReceived','options':{}},420,webhookId='c1f0a2d4-5b6e-4f70-8a91-0b2c3d4e5f62')
for x in b[1:]: x['position'][1]=300
d=[cron(200,'De hora em hora','6 8-23 * * *',600),http(201,'Link de entrada','https://sndflw.com/i/seminario-2026-12',None,600,{'redirect':{'redirect':{'followRedirects':False}},'response':{'response':{'fullResponse':True,'neverError':True,'responseFormat':'text'}}}),js(202,'Resumo do link','coleta_link.js',600),guarda(203,'Guardar link',600)]
tt=[cron(300,'A cada 4 minutos','*/4 * * * *',900),http(301,'Templates',f'{IBU}/whatsapp/2/senders/{REM}/templates?limit=200',IB,900),js(302,'Resumo dos templates','coleta_tpl.js',900),guarda(303,'Guardar templates',900)]
gz=js(122,'Cliques a gravar',"let L = []; try { L = JSON.parse($('Resumo da planilha e dos links').first().json.gz || '[]'); } catch (e) {}\nreturn L.slice(0, 60).map(x => ({ json: { corpo: JSON.stringify(x) } }));",420); gz2=no(123,'Gravar cliques','httpRequest',4.2,{'method':'POST','url':PONTE,'authentication':'genericCredentialType','genericAuthType':'httpCustomAuth','sendBody':True,'specifyBody':'json','jsonBody':'={{ $json.corpo }}','options':{'timeout':120000,'batching':{'batch':{'batchSize':1,'batchInterval':150}}}},420,credentials={'httpCustomAuth':{'id':'xvWcVinCLH1kvvKn','name':'Ponte planilhas'}},onError='continueRegularOutput')
# 02/12: cliques por pessoa nos e-mails do evento (relatório de links do AC), para a origem das entradas no grupo
ec=[cron(400,'A cada 15 minutos (cliques do e-mail)','4,19,34,49 * * * *',1100),http(401,'AC campanhas (cliques)',AC+'/api/3/campaigns?limit=100&orders[id]=DESC',ACC,1100),
    js(402,'Campanhas para cliques',"return (($('AC campanhas (cliques)').first().json.campaigns) || []).filter(x => /^\\[sem-07-2026-12\\] E-MAIL/.test(String(x.name)) && +x.send_amt > 0).slice(0, 40).map(x => ({ json: { id: String(x.id), codigo: ((String(x.name).match(/(email-\\d+)/i) || [])[1] || 'id ' + x.id).toLowerCase() } }));",1100),
    no(403,'AC cliques por link','httpRequest',4.2,{'method':'GET','url':"="+AC+"/admin/api.php?api_action=campaign_report_link_list&api_output=json&campaignid={{ $json.id }}",'authentication':'genericCredentialType','genericAuthType':'httpHeaderAuth','options':{'batching':{'batch':{'batchSize':1,'batchInterval':400}}}},1100,credentials={'httpHeaderAuth':ACC}),
    js(404,'Cliques do e-mail por pessoa','coleta_email_cli.js',1100),guarda(405,'Guardar cliques do e-mail',1100)]
F['[sem-07-2026-12] PAINEL · coleta']=(a+b+d+[b2]+tt+[gz,gz2]+ec,liga(a,b,d,[b2,b[1]],tt,[b[-1],gz,gz2],ec))
# dados
w=no(0,'Pedido do painel','webhook',2.1,{'httpMethod':'POST','path':'painel-seminario-dados','authentication':'none','responseMode':'responseNode','options':{}},webhookId='c1f0a2d4-5b6e-4f70-8a91-0b2c3d4e5f61')
SESS=open(D+'/acesso/sessao.js').read().replace('CHAVE_ANTIGA',CH)
la=lambda i,y=0: dt(i,'Ler acesso','acesso',y)
ch=js(1,'Chave certa?',SESS.replace('PEDIDO','Pedido do painel')+"\nreturn [{ json: { ok: !!(eu || chave), fluxo: b.fluxo === '1', grupos: b.grupos === '1', tabelas: b.tabelas === '1', papel: eu ? eu.papel : 'leitura' } }];")
i1=no(2,'Pode ver?','if',2.2,{'conditions':{'options':{'caseSensitive':True,'typeValidation':'loose','version':2},'combinator':'and','conditions':[{'id':'1','leftValue':'={{ $json.ok }}','rightValue':True,'operator':{'type':'boolean','operation':'true','singleValue':True}}]},'options':{}})
pg=dt(3,'Painel guardado','painel'); vl=js(4,'Está fresco?',"const a = $('Painel guardado').all().map(i => i.json).find(x => x.chave === 'agg');\nreturn [{ json: { fresco: !!a && Date.now() - Number(a.quando) < 8000, valor: a?.valor || '' } }];")
i2=se(5,'Tem guardado?',"={{ !!$('Está fresco?').first().json.valor }}")
i4=se(27,'Precisa recalcular?',"={{ !$('Está fresco?').first().json.fresco }}",-150)
i5=se(28,'Já respondeu?',"={{ !!$('Está fresco?').first().json.valor }}",200)
tb=[dt(6+i,n,n,200) for i,n in enumerate(('Envios','Cliques','Sairam','Grupo','Entregas'))]+[dt(30,'Revisao','Revisao',200)]
ag=js(11,'Juntar',LIBR(open(D+'/agrega.js').read()),200); gg=guarda(12,'Guardar resumo',200)
hd={'responseHeaders':{'entries':[{'name':'Content-Type','value':'application/json; charset=utf-8'},{'name':'Access-Control-Allow-Origin','value':'*'},{'name':'Cache-Control','value':'no-store'}]}}
r1=no(13,'Responder novo','respondToWebhook',1.4,{'respondWith':'text','responseBody':"={{ $('Juntar').first().json.valor }}",'options':hd},200)
r2=no(7,'Responder guardado','respondToWebhook',1.4,{'respondWith':'text','responseBody':'={{ $json.valor }}','options':hd},-150)
i3=no(20,'Quer o desenho?','if',2.2,{'conditions':{'options':{'caseSensitive':True,'typeValidation':'loose','version':2},'combinator':'and','conditions':[{'id':'1','leftValue':"={{ $('Chave certa?').first().json.fluxo }}",'rightValue':True,'operator':{'type':'boolean','operation':'true','singleValue':True}}]},'options':{}},-500)
gg0=se(22,'Quer os grupos?',"={{ $('Chave certa?').first().json.grupos }}",-700); gt=dt(23,'Ler grupos','grupos',-700)
gj=js(24,'Juntar grupos',"const o = {}; for (const i of $('Ler grupos').all()) if (i.json.chave) { try { o[i.json.chave] = { v: JSON.parse(i.json.valor), q: +i.json.quando }; } catch (e) {} }\nreturn [{ json: { txt: JSON.stringify({ grupos: o }) } }];",-700)
r5=no(25,'Responder grupos','respondToWebhook',1.4,{'respondWith':'text','responseBody':'={{ $json.txt }}','options':hd},-700)
r4=no(21,'Responder desenho','respondToWebhook',1.4,{'respondWith':'text','responseBody':json.dumps(DES,ensure_ascii=False),'options':hd},-500)
r3=no(8,'Sem acesso','respondToWebhook',1.4,{'respondWith':'text','responseBody':'{"erro":"chave"}','options':{**hd,'responseCode':403}},-320)
# tabelas completas (inscritos, API, e-mail, grupo): só quando alguém abre a janela na Saúde do sistema
gt0=se(40,'Quer as tabelas?',"={{ $('Chave certa?').first().json.tabelas }}",-900); tl=no(41,'Ler tabelas','dataTable',1.1,{'resource':'row','operation':'get','dataTableId':rl('tabelas'),'matchType':'allConditions','filters':{'conditions':[{'keyName':'chave','condition':'eq','keyValue':'tabelas'}]},'returnAll':True},-900,executeOnce=True,alwaysOutputData=True)
tj=js(42,'Juntar tabelas',"const v = $('Ler tabelas').first().json.valor;\nreturn [{ json: { txt: v || '{\"vazio\":1}' } }];",-900); r6=no(43,'Responder tabelas','respondToWebhook',1.4,{'respondWith':'text','responseBody':'={{ $json.txt }}','options':hd},-900)
tq=js(44,'Tabelas a guardar',"const j = $('Juntar').first().json;\nreturn j.tab ? [{ json: { chave: 'tabelas', valor: j.tab, quando: j.quando } }] : [];",400); tg=guarda(45,'Guardar tabelas',400,'tabelas')
lac=la(26); c=liga([w,lac,ch,i1],[gt,gj,r5],[pg,vl,i2],tb+[ag,gg]); c['Quer o desenho?']={'main':[[{'node':r4['name'],'type':'main','index':0}],[{'node':gg0['name'],'type':'main','index':0}]]}; c['Quer os grupos?']={'main':[[{'node':gt['name'],'type':'main','index':0}],[{'node':gt0['name'],'type':'main','index':0}]]}; c[ag['name']]['main'][0].append({'node':tq['name'],'type':'main','index':0}); c[tq['name']]={'main':[[{'node':tg['name'],'type':'main','index':0}]]}; c['Quer as tabelas?']={'main':[[{'node':tl['name'],'type':'main','index':0}],[{'node':pg['name'],'type':'main','index':0}]]}; c[tl['name']]={'main':[[{'node':tj['name'],'type':'main','index':0}]]}; c[tj['name']]={'main':[[{'node':r6['name'],'type':'main','index':0}]]}; c['Pode ver?']={'main':[[{'node':i3['name'],'type':'main','index':0}],[{'node':r3['name'],'type':'main','index':0}]]}; c['Tem guardado?']={'main':[[{'node':r2['name'],'type':'main','index':0}],[{'node':tb[0]['name'],'type':'main','index':0}]]}; c[r2['name']]={'main':[[{'node':i4['name'],'type':'main','index':0}]]}; c['Precisa recalcular?']={'main':[[{'node':tb[0]['name'],'type':'main','index':0}],[]]}; c[gg['name']]={'main':[[{'node':i5['name'],'type':'main','index':0}]]}; c['Já respondeu?']={'main':[[],[{'node':r1['name'],'type':'main','index':0}]]}
F['[sem-07-2026-12] PAINEL · dados']=([w,ch,i1,pg,vl,i2]+tb+[ag,gg,r1,r2,r3,r4,i3,gg0,gt,gj,r5,lac,i4,i5,gt0,tl,tj,r6,tq,tg],c)
# acesso (login)
ids=json.load(open(D+'/acesso/ids.json'))
pa=no(0,'Pedido de acesso','webhook',2.1,{'httpMethod':'POST','path':'painel-seminario-acesso','authentication':'none','responseMode':'responseNode','options':{}},webhookId='c1f0a2d4-5b6e-4f70-8a91-0b2c3d4e5f63')
de=js(2,'Decidir','acesso/decidir.js'); ga=guarda(3,'Guardar acesso',0,'acesso')
ra=no(4,'Responder acesso','respondToWebhook',1.4,{'respondWith':'text','responseBody':"={{ JSON.stringify($('Decidir').first().json.resp) }}",'options':hd},executeOnce=True)
em=se(5,'Tem e-mail?',"={{ !!$('Decidir').first().json.env }}"); em['executeOnce']=True
ac=lambda i,nome,url,corpo: no(i,nome,'httpRequest',4.2,{'method':'POST','url':url,'authentication':'genericCredentialType','genericAuthType':'httpHeaderAuth','sendBody':True,'specifyBody':'json','jsonBody':corpo,'options':{'timeout':30000}},credentials={'httpHeaderAuth':ACC},executeOnce=True)
e1=ac(6,'AC · contato e link',AC+'/api/3/contact/sync',"={{ JSON.stringify({ contact: { email: $('Decidir').first().json.env.email, firstName: $('Decidir').first().json.env.nome.split(' ')[0], fieldValues: [{ field: '%s', value: $('Decidir').first().json.env.link }] } }) }}"%ids['campo'])
e2=ac(7,'AC · lista do painel',AC+'/api/3/contactLists',"={{ JSON.stringify({ contactList: { list: %s, contact: $('AC · contato e link').first().json.contact.id, status: 1 } }) }}"%ids['lista'])
e3=no(8,'AC · mandar o e-mail','httpRequest',4.2,{'method':'GET','url':AC+'/admin/api.php','authentication':'genericCredentialType','genericAuthType':'httpHeaderAuth','sendQuery':True,'queryParameters':{'parameters':[{'name':n,'value':v} for n,v in (('api_action','campaign_send'),('api_output','json'),('email',"={{ $('Decidir').first().json.env.email }}"),('campaignid',str(ids['camp'])),('messageid',str(ids['msg'])),('type','mime'),('action','send'))]},'options':{'timeout':30000}},credentials={'httpHeaderAuth':ACC},executeOnce=True)
F['[sem-07-2026-12] PAINEL · acesso']=([pa,la(1),de,ga,ra,em,e1,e2,e3],liga([pa,la(1),de,ga,ra,em,e1,e2,e3]))
# ações
pb=no(0,'Pedido de ação','webhook',2.1,{'httpMethod':'POST','path':'painel-seminario-acoes','authentication':'none','responseMode':'responseNode','options':{}},webhookId='c1f0a2d4-5b6e-4f70-8a91-0b2c3d4e5f64')
def lerp(i,aba,faixa): x=plan(i,aba); x['name']='Ler '+aba; x['parameters']['jsonBody']=json.dumps({'op':'ler','id':MENS,'intervalo':f"'{aba}'!{faixa}"}); return x
jd=js(6,'Decidir ação',SESS.replace('PEDIDO','Pedido de ação')+open(D+'/acoes.js').read().replace('// SESSAO',''))
tp=no(7,'Para onde vai','switch',3.2,{'rules':{'values':[{'conditions':{'options':{'caseSensitive':True,'typeValidation':'loose','version':2},'combinator':'and','conditions':[{'id':str(n),'leftValue':'={{ $json.tipo }}','rightValue':v,'operator':{'type':'string','operation':'equals'}}]},'renameOutput':True,'outputKey':v} for n,v in enumerate(('planilha','tabela','erro','ac','acesso','reler','descricao'))]},'options':{}})
gp=no(8,'Gravar na planilha','httpRequest',4.2,{'method':'POST','url':PONTE,'authentication':'genericCredentialType','genericAuthType':'httpCustomAuth','sendBody':True,'specifyBody':'json','jsonBody':'={{ $json.corpo }}','options':{'timeout':120000,'batching':{'batch':{'batchSize':1,'batchInterval':100}}}},-120,credentials={'httpCustomAuth':{'id':'xvWcVinCLH1kvvKn','name':'Ponte planilhas'}},executeOnce=True)
gp2=json.loads(json.dumps(gp)); gp2.update({'id':'00000000-0000-4000-9000-000000000051','name':'Gravar o resto','position':[2800,-120]}); gp2.pop('executeOnce')
rs=js(50,'Resto',"return $('Decidir ação').all().slice(1).filter(i => i.json.tipo === 'planilha');",-120)
rr=no(9,'Pedir releitura','httpRequest',4.2,{'method':'POST','url':'https://n8n.grupoparticipa.app.br/webhook/painel-sem07-reler-'+RELER,'options':{'timeout':10000}},-120,executeOnce=True,onError='continueRegularOutput')
rr2=json.loads(json.dumps(rr)); rr2.update({'id':'00000000-0000-4000-9000-000000000052','name':'Pedir releitura depois','position':[3000,-120]})
gl=guarda(10,'Guardar posição',80)
rz=no(11,'Responder ação','respondToWebhook',1.4,{'respondWith':'text','responseBody':"={{ JSON.stringify($('Decidir ação').first().json.resp) }}",'options':hd},executeOnce=True)
sp=se(5,'É posição?',"={{ ['posicao','reler'].includes($('Pedido de ação').first().json.body.acao) }}")
pv=js(12,'Sem planilha',"return [{ json: { r: [] } }];")
trilha=[dt(17,'Ler painel','painel'),lerp(13,'canal',''),lerp(15,'LISTAS','A5:J64'),lerp(16,'NOTAS','A5:F400')]
trilha[1]['parameters']['jsonBody']="={{ JSON.stringify({ op: 'ler', id: '"+MENS+"', intervalo: \"'\" + ((x => ['API','E-MAIL','GRUPO','LIGAÇÃO','SMS'].includes(x) ? x : 'API')((() => { try { return JSON.parse($('Pedido de ação').first().json.body.dados).canal } catch (e) { return '' } })())) + \"'!A5:AD150\" }) }}"
JDT=jd['parameters']['jsCode']
jd['parameters']['jsCode']=JDT.replace("const ler = (n) => ($('Ler ' + n).first().json.r || [])","const ler = (n) => { try { return $('Ler ' + n).first().json.r || []; } catch (e) { return []; } }")
acl=no(18,'AC · ligar ou desligar','httpRequest',4.2,{'method':'PUT','url':"="+AC+"/api/3/automations/{{ $json.id }}",'authentication':'genericCredentialType','genericAuthType':'httpHeaderAuth','sendBody':True,'specifyBody':'json','jsonBody':'={{ $json.corpo }}','options':{'timeout':30000}},300,credentials={'httpHeaderAuth':ACC})
gac=guarda(19,'Guardar projeto',460,'acesso'); gfo=guarda(53,'Pedir grupos',620,'grupos')
tn=se(20,'Tem nota?',"={{ !!$('Decidir ação').first().json.nota }}",180)
gn=no(21,'Gravar nota','httpRequest',4.2,{'method':'POST','url':PONTE,'authentication':'genericCredentialType','genericAuthType':'httpCustomAuth','sendBody':True,'specifyBody':'json','jsonBody':"={{ $('Decidir ação').first().json.nota }}",'options':{'timeout':120000}},180,credentials={'httpCustomAuth':{'id':'xvWcVinCLH1kvvKn','name':'Ponte planilhas'}},executeOnce=True,onError='continueRegularOutput')
c2=liga([pb,la(1),sp],trilha+[jd,tp],[gp,rz,rs,gp2,rr2],[rr,rz],[gl,tn],[acl,tn],[gac,rz],[gn,rz])
c2[tn['name']]={'main':[[{'node':gn['name'],'type':'main','index':0}],[{'node':rz['name'],'type':'main','index':0}]]}; c2['É posição?']={'main':[[{'node':jd['name'],'type':'main','index':0}],[{'node':trilha[0]['name'],'type':'main','index':0}]]}; ds1=no(60,'SendFlow · descrição da campanha','httpRequest',4.2,{'method':'PUT','url':'https://sendflow.pro/sendapi/releases/5cA6PdsKDaji6deogBmc','authentication':'genericCredentialType','genericAuthType':'httpHeaderAuth','sendHeaders':True,'headerParameters':{'parameters':[{'name':'User-Agent','value':'Mozilla/5.0'}]},'sendBody':True,'specifyBody':'json','jsonBody':'={{ $json.corpo1 }}','options':{'timeout':60000}},780,credentials={'httpHeaderAuth':{'id':'loyoIEZbiPm6yu0c','name':'Header Auth account'}},executeOnce=True)
ds2=no(61,'SendFlow · descrição dos grupos','httpRequest',4.2,{'method':'POST','url':'https://sendflow.pro/sendapi/actions/update-group-description','authentication':'genericCredentialType','genericAuthType':'httpHeaderAuth','sendHeaders':True,'headerParameters':{'parameters':[{'name':'User-Agent','value':'Mozilla/5.0'}]},'sendBody':True,'specifyBody':'json','jsonBody':"={{ $('Decidir ação').first().json.corpo2 }}",'options':{'timeout':60000}},780,credentials={'httpHeaderAuth':{'id':'loyoIEZbiPm6yu0c','name':'Header Auth account'}},executeOnce=True)
c2.update(liga([ds1,ds2,tn]))
c2[tp['name']]={'main':[[{'node':gp['name'],'type':'main','index':0}],[{'node':gl['name'],'type':'main','index':0}],[{'node':rz['name'],'type':'main','index':0}],[{'node':acl['name'],'type':'main','index':0}],[{'node':gac['name'],'type':'main','index':0}],[{'node':rr['name'],'type':'main','index':0},{'node':'Pedir grupos','type':'main','index':0}],[{'node':ds1['name'],'type':'main','index':0}]]}
# revisão
sr=se(30,'É revisão?',"={{ $('Pedido de ação').first().json.body.acao === 'revisar' }}",700)
R0=dt(31,'Ler painel rev','painel',700); R1=dt(32,'Ler revisão','Revisao',700)
R2=js(33,'Qual linha',SESS.replace('PEDIDO','Pedido de ação')+open(D+'/revisar_linha.js').read().replace('// SESSAO',''),700)
pt=lambda i,nome,corpo,y,**k: no(i,nome,'httpRequest',4.2,{'method':'POST','url':PONTE,'authentication':'genericCredentialType','genericAuthType':'httpCustomAuth','sendBody':True,'specifyBody':'json','jsonBody':corpo,'options':{'timeout':120000,'batching':{'batch':{'batchSize':1,'batchInterval':100}}}},y,credentials={'httpCustomAuth':{'id':'xvWcVinCLH1kvvKn','name':'Ponte planilhas'}},**k)
R3=pt(34,'Ler linha','={{ $json.corpo }}',700,executeOnce=True,onError='continueRegularOutput')
R4=js(35,'Decidir revisão',SESS.replace('PEDIDO','Pedido de ação')+LIBR(open(D+'/revisar.js').read()).replace('// SESSAO',''),700)
R5=se(36,'Valeu?','={{ !!$json.ok }}',700)
CR=('chave','peca','versao','acao','obs','uid','nome','papel','quando')
R6=no(37,'Guardar revisão','dataTable',1.1,{'resource':'row','operation':'insert','dataTableId':rl('Revisao'),'columns':{'mappingMode':'defineBelow','value':{k:'={{ $json.%s }}'%k for k in CR},'matchingColumns':[],'schema':[{'id':k,'displayName':k,'required':False,'defaultMatch':False,'display':True,'type':'string','canBeUsedToMatch':True} for k in CR]},'options':{}},650)
R7=no(38,'Responder revisão','respondToWebhook',1.4,{'respondWith':'text','responseBody':"={{ JSON.stringify($('Decidir revisão').first().json.resp) }}",'options':hd},700,executeOnce=True)
R8=js(39,'Montar gravação',"return ($('Decidir revisão').first().json.G || []).map(g => ({ json: { corpo: JSON.stringify(g) } }));",700); R9=pt(40,'Gravar revisão','={{ $json.corpo }}',700,onError='continueRegularOutput')
RV=liga([sr,R0,R1,R2,R3,R4,R5,R6,R7,R8,R9]); RV[sr['name']]['main'].append([{'node':sp['name'],'type':'main','index':0}]); RV[R5['name']]['main'].append([{'node':R7['name'],'type':'main','index':0}])
c2['Ler acesso']={'main':[[{'node':sr['name'],'type':'main','index':0}]]}; c2.update(RV)
F['[sem-07-2026-12] PAINEL · ações']=([pb,la(1),sp]+trilha+[gfo,ds1,ds2,jd,tp,gp,gp2,rs,rr,rr2,gl,rz,acl,gac,tn,gn,sr,R0,R1,R2,R3,R4,R5,R6,R7,R8,R9],c2)
# grupos
SF={'id':'loyoIEZbiPm6yu0c','name':'Header Auth account'}
lg=dt(1,'Ler grupos','grupos'); fq=js(2,'Próxima consulta','grupos_fila.js')
SFO={'timeout':150000,'response':{'response':{'fullResponse':True,'neverError':True,'responseFormat':'json'}}}
hs={'authentication':'genericCredentialType','genericAuthType':'httpHeaderAuth','sendHeaders':True,'headerParameters':{'parameters':[{'name':'User-Agent','value':'Mozilla/5.0'}]},'options':SFO}
sf=no(3,'SendFlow · ler','httpRequest',4.2,{'method':'GET','url':'={{ $json.url }}',**hs},-100,credentials={'httpHeaderAuth':SF},onError='continueRegularOutput')
sd=no(6,'SendFlow · diagnóstico','httpRequest',4.2,{'method':'POST','url':'={{ $json.url }}','sendBody':True,'specifyBody':'json','jsonBody':'={{ $json.corpo }}',**hs},100,credentials={'httpHeaderAuth':SF},onError='continueRegularOutput')
qp=se(7,'É diagnóstico?',"={{ $json.metodo === 'POST' }}")
gq=js(4,'Guardar o necessário','grupos_guarda.js'); gw=guarda(5,'Guardar grupos',0,'grupos')
t0=cron(0,'A cada 3 minutos','*/3 * * * *')
gr1=js(8,'Resumo dos grupos','grupos_resumo.js',200); gr2=guarda(9,'Guardar no painel',200)
F['[sem-07-2026-12] PAINEL · grupos']=([t0,lg,fq,qp,sf,sd,gq,gw,gr1,gr2],{**liga([t0,lg,fq,qp],[sf,gq,gw],[sd,gq],[gq,gr1,gr2]),qp['name']:{'main':[[{'node':sd['name'],'type':'main','index':0}],[{'node':sf['name'],'type':'main','index':0}]]}})
# tela
import base64
b64=lambda f,m: 'data:'+m+';base64,'+base64.b64encode(open(D+'/marca/'+f,'rb').read()).decode()
TELA=open(D+'/tela.html').read()
for k,v in (('%%SEMV%%',b64('sem-vertical.svg','image/svg+xml')),('%%SEMH%%',b64('sem-horizontal.svg','image/svg+xml')),('%%SIMB%%',b64('sem-simbolo.svg','image/svg+xml')),('%%HT%%',b64('ht.png','image/png')),('%%PB%%',b64('patrimonio-brasil.jpg','image/jpeg')),('%%ABERTO%%',open(H('~/.config/painel/aberto')).read().strip() if os.path.exists(H('~/.config/painel/aberto')) else ''),*[('%%F'+w+'%%',b64('neuetra-'+w+'.woff2','font/woff2')) for w in ('400','500','600','700')]): TELA=TELA.replace(k,v)
t=[no(0,'Abrir painel','webhook',2.1,{'httpMethod':'GET','path':'painel-seminario','authentication':'none','responseMode':'responseNode','options':{}},webhookId='c1f0a2d4-5b6e-4f70-8a91-0b2c3d4e5f60'),no(1,'Tela','respondToWebhook',1.4,{'respondWith':'text','responseBody':TELA,'options':{'responseHeaders':{'entries':[{'name':'Content-Type','value':'text/html; charset=utf-8'},{'name':'Cache-Control','value':'no-store'}]}}})]
F['[sem-07-2026-12] PAINEL · tela']=(t,liga(t))
import alarme_fluxo
F['[sem-07-2026-12] ALARME']=alarme_fluxo.fluxo(TAB)
ALID=open(D+'/alarme_id.txt').read().strip() if os.path.exists(D+'/alarme_id.txt') else ''
ja={x['name']:x['id'] for x in api('GET','/workflows?limit=250')['data']}
# --- proteções antes de regravar (26/11, plano-melhorias itens 2 a 4) ---
import subprocess, time, hashlib
MOSTRAR='--mostrar' in sys.argv; FORCAR='--forcar' in sys.argv
# 1) conferência automática: se falhar, não sobe nada
if subprocess.run(['python3','-I',D+'/confere.py']).returncode: sys.exit('Parei: a conferência falhou. Nada foi alterado no n8n.')
# 2) trava de horário: nada sobe de 6 min antes a 6 min depois de um disparo do dia (planilha lida pelo painel)
def trava():
    q=urllib.parse.quote(json.dumps({'type':'and','filters':[{'columnName':'chave','condition':'eq','value':'planilha'}]}))
    r=api('GET',f"/data-tables/{TAB['painel']}/rows?filter={q}")['data']
    L=json.loads(r[0]['valor']).get('linhas',[]) if r else []
    agora=time.time(); perto=[]
    for l in L:
        d,h=str(l.get('data','')),str(l.get('hora',''))[:5]
        if l.get('status') in ('CANCELADO','NÃO ENVIADO') or not re.match(r'\d\d/\d\d/\d{4}$',d) or not re.match(r'\d\d:\d\d$',h): continue
        t=time.mktime(time.strptime(d+' '+h,'%d/%m/%Y %H:%M'))
        if abs(t-agora)<=6*60: perto.append(f"{h} {l.get('canal','')} {l.get('peca','')}")
    return perto
import re, urllib.parse
pt=trava()
if pt and not FORCAR and not MOSTRAR: sys.exit('Parei: disparo perto do horário ('+'; '.join(pt)+'). Tente depois de 6 min do disparo, ou use --forcar se o Marcos mandar.')
# 3) cópia antes de regravar (fora do git) e modo só mostrar
alvo=[ja[n] for n in F if n in ja]+['GJrngcnDNPAi10GO']
pasta=H('~/.local/share/painel/backup/'+time.strftime('%Y%m%d-%H%M%S')); atuais={}
for i in alvo: atuais[i]=api('GET','/workflows/'+i)
if MOSTRAR:
    h=lambda n: hashlib.sha1(json.dumps(n.get('parameters',{}),sort_keys=True,ensure_ascii=False).encode()).hexdigest()
    for nome,(nos,con) in F.items():
        if nome not in ja: print('NOVO:',nome); continue
        velho={n['name']:h(n) for n in atuais[ja[nome]]['nodes']}; novo={n['name']:h(n) for n in nos}
        mud=[k for k in novo if velho.get(k)!=novo[k]]+[k+' (sai)' for k in velho if k not in novo]
        print(nome+':',', '.join(mud) if mud else 'sem mudança')
    sys.exit(0)
os.makedirs(pasta,exist_ok=True)
for i,x in atuais.items(): open(os.open(f'{pasta}/{i}.json',os.O_CREAT|os.O_WRONLY,0o600),'w').write(json.dumps(x,ensure_ascii=False))
bk=sorted(os.listdir(H('~/.local/share/painel/backup')))
for velho in bk[:-30]:
    import shutil; shutil.rmtree(H('~/.local/share/painel/backup/'+velho),ignore_errors=True)
print('cópia dos fluxos atuais em',pasta,'(para voltar: python3 -I volta.py',os.path.basename(pasta)+')')
for nome,(nos,con) in F.items():
    bd={'name':nome,'nodes':nos,'connections':con,'settings':{**S,**({'errorWorkflow':ALID} if ALID and 'ALARME' not in nome else {}),**({'saveDataErrorExecution':'none','saveManualExecutions':False} if 'acesso' in nome or 'ações' in nome else {})}}
    r=api('PUT','/workflows/'+ja[nome],bd) if nome in ja else api('POST','/workflows',bd); api('POST',f"/workflows/{r['id']}/"+('deactivate' if nome.endswith('PAINEL · tela') else 'activate')); print(r['id'],nome)  # tela pública do n8n desligada em 15/12: o sistema é só o da Hostinger (site/publicar.py lê a tela pela API)
# inscrições: ramo lateral no fluxo que já lê a planilha a cada 2 minutos (não muda o envio)
W='GJrngcnDNPAi10GO'; x=api('GET','/workflows/'+W); nos=[n for n in x['nodes'] if n['name'] not in ('Painel: inscrições','Painel: guardar inscrições')]
p1=js(90,'Painel: inscrições','coleta_leads.js',onError='continueRegularOutput'); p2=guarda(91,'Painel: guardar inscrições'); p2['onError']='continueRegularOutput'
p1['position']=[448,620]; p2['position']=[672,620]; nos+=[p1,p2]; con=x['connections']; g=con['Leads']['main'][0]
if not any(q['node']==p1['name'] for q in g): g.append({'node':p1['name'],'type':'main','index':0})
con[p1['name']]={'main':[[{'node':p2['name'],'type':'main','index':0}]]}
api('PUT','/workflows/'+W,{'name':x['name'],'nodes':nos,'connections':con,'settings':{k:v for k,v in x['settings'].items() if k in ('executionOrder','timezone')}}); print(W,'inscrições no painel')
print('agora publique: python3 -I automacao/sistema-mensageria/site/publicar.py --enviar (o sistema só existe na Hostinger)')
