"""Cria ou atualiza os fluxos do Seminário 07/12 no n8n pela API REST. Uso: python3 -I sobe.py"""
import json, os, urllib.request
K=open(os.path.expanduser('~/.config/n8n/api_key')).read().strip(); N='https://n8n.grupoparticipa.app.br/api/v1'
D=os.path.dirname(os.path.abspath(__file__)); ID='1KV_yHcwpNgvRlCgPFVcIy6TDxj0YBCSOX0_Isq-nDAQ'
PONTE=open(os.path.expanduser('~/.config/planilha/ponte')).read().split()[0]; AC='https://drmarciosa79109.api-us1.com'
ENTREGA='https://n8n.grupoparticipa.app.br/webhook/sem-07-entregas-7d04e6b9f218'
def api(m,c,b=None):
    r=urllib.request.Request(N+c,data=json.dumps(b).encode() if b is not None else None,method=m,headers={'X-N8N-API-KEY':K,'Content-Type':'application/json'})
    try:
        with urllib.request.urlopen(r,timeout=60) as x: return json.loads(x.read())
    except urllib.error.HTTPError as e: print(m,c,e.code,e.read().decode()[:400]); raise
def no(i,nome,tipo,v,p,**k): return {'id':f'00000000-0000-4000-8000-{i:012d}','name':nome,'type':'n8n-nodes-base.'+tipo,'typeVersion':v,'position':[200*i,0],'parameters':p,**k}
def dt(i,nome,tab): return no(i,nome,'dataTable',1.1,{'resource':'row','operation':'get','dataTableId':{'__rl':True,'mode':'id','value':tab},'returnAll':True},executeOnce=True,alwaysOutputData=True)
def ponte(i,nome,corpo,**k): return no(i,nome,'httpRequest',4.2,{'method':'POST','url':PONTE,'authentication':'genericCredentialType','genericAuthType':'httpCustomAuth','sendBody':True,'specifyBody':'json','jsonBody':corpo,'options':{'timeout':280000}},credentials={'httpCustomAuth':{'id':'xvWcVinCLH1kvvKn','name':'Ponte planilhas'}},retryOnFail=True,**k)
def ler(i,nome,r): return ponte(i,nome,json.dumps({'op':'ler','id':ID,'intervalo':r}),executeOnce=True)
def http(i,nome,url,cred,**k): return no(i,nome,'httpRequest',4.2,{'method':'GET','url':url,'authentication':'genericCredentialType','genericAuthType':'httpHeaderAuth','options':{'timeout':60000,'response':{'response':{'neverError':True}}}},credentials={'httpHeaderAuth':cred},retryOnFail=True,**k)
IB={'id':'i5lX6ZNnCHVFmhTb','name':'Infobip'}; ACC={'id':'6pfcXOegya5abC1i','name':'ActiveCampaign'}
def liga(nos):
    return {a['name']:{'main':[[{'node':b['name'],'type':'main','index':0}]]} for a,b in zip(nos,nos[1:])}
# 1 · consolida
n=[no(0,'A cada 10 minutos','scheduleTrigger',1.2,{'rule':{'interval':[{'field':'cronExpression','expression':'4,14,24,34,44,54 * * * *'}]}}),
 ler(1,'Leads',"'Leads'!A2:L"),ler(2,'Pesquisa',"'Pesquisa'!A2:R"),ler(3,'LEADS 360 atual',"'LEADS 360'!A5:AQ"),ler(4,'MATRIZ atual',"'MATRIZ'!A4:AZ"),ponte(19,'ONBOARDING atual',json.dumps({'op':'ler','id':'1iUl1EgFvVJnixnumHY-LAuVMpIw14AAPuywtOnFkVYE','intervalo':"'ONBOARDING'!A25:R90"}),executeOnce=True),
 dt(5,'Envios','r1mS8Olu7WP5j1T8'),dt(6,'Cliques','AFTWMJ6gH3zqCHt3'),dt(7,'Sairam','932K3I6K72cv8HFO'),dt(8,'Grupo','96lANiELSLkkpP7O'),dt(9,'Entregas','xjbrpGTAUXlRHHh5'),
 http(10,'Log da Infobip','https://8k6q23.api-us.infobip.com/whatsapp/2/logs?limit=1000&bulkId=sem-07-2026-12-api-00',IB,executeOnce=True),
 http(11,'AC campanhas',AC+'/api/3/campaigns?limit=100&orders[id]=DESC',ACC,executeOnce=True),
 no(12,'Campanhas do evento','code',2,{'mode':'runOnceForAllItems','jsCode':"// 3979 = confirmação (automação 653). As demais: nome começa com [sem-07-2026-12] e traz o código email-NN.\nconst c = ($input.first().json.campaigns || []).map(x => ({ id: String(x.id), codigo: (String(x.name).match(/^\\[sem-07-2026-12\\].*?(email-\\d+)/i) || [])[1] })).filter(x => x.codigo && x.id !== '3979').map(x => ({ id: x.id, codigo: 'sem-07-2026-12-' + x.codigo.toLowerCase() }));\nreturn [{ id: '3979', codigo: 'sem-07-2026-12-email-00' }, ...c].map(json => ({ json }));"},executeOnce=True),
 http(13,'AC aberturas','='+AC+"/admin/api.php?api_action=campaign_report_open_list&api_output=json&campaignid={{ $json.id }}",ACC),
 http(14,'AC cliques','='+AC+"/admin/api.php?api_action=campaign_report_link_list&api_output=json&campaignid={{ $('Campanhas do evento').item.json.id }}",ACC),
 no(15,'Montar LEADS 360','code',2,{'mode':'runOnceForAllItems','jsCode':open(D+'/consolida.js').read()},executeOnce=True),
 no(16,'Uma gravação por vez','splitInBatches',3,{'batchSize':1,'options':{}}),
 ponte(17,'Gravar na planilha','={{ JSON.stringify($json) }}'),
 no(18,'Gravou?','code',2,{'mode':'runOnceForAllItems','jsCode':"const j = $input.first().json; if (!j.ok) throw new Error('A planilha recusou: ' + JSON.stringify(j).slice(0, 300));\nreturn [{ json: { ok: true } }];"})]
c=liga(n[:18]); c['Uma gravação por vez']={'main':[[],[{'node':'Gravar na planilha','type':'main','index':0}]]}; c['Gravar na planilha']={'main':[[{'node':'Gravou?','type':'main','index':0}]]}; c['Gravou?']={'main':[[{'node':'Uma gravação por vez','type':'main','index':0}]]}
F={'[sem-07-2026-12] LEADS 360 · consolida (10 min)':(n,c)}
# 2 · entregas
sch=[{'id':k,'displayName':k,'required':False,'defaultMatch':False,'display':True,'type':t,'canBeUsedToMatch':True} for k,t in (('message_id','string'),('telefone','string'),('codigo','string'),('status','string'),('motivo','string'),('quando','string'),('custo','number'))]
e=[no(0,'Relatório da Infobip','webhook',2.1,{'httpMethod':'POST','path':ENTREGA.rsplit('/',1)[1],'authentication':'none','responseMode':'onReceived','options':{}},webhookId='7d04e6b9-f218-4c11-9a52-07aa12d4c9e1'),
 no(1,'Ler entregas','code',2,{'mode':'runOnceForAllItems','jsCode':"const st = (n) => ({ DELIVERED: 'ENTREGUE', SEEN: 'LIDA', PENDING: 'PENDENTE' }[n] || 'FALHOU');\nconst out = [];\nfor (const i of $input.all()) for (const r of (i.json.body?.results || [])) { const cb = (String(r.callbackData || '').match(/^sem-07-(grupo|pergunta|entrei|ainda|sair)$/) || [])[1]; const cod = cb ? 'sem-07-2026-12-api-00-' + cb : String(r.bulkId || ''); if (!cod.startsWith('sem-07-2026-12') || !r.messageId) continue; const g = r.seenAt ? 'SEEN' : r.status?.groupName;\n  out.push({ json: { message_id: r.messageId, telefone: String(r.to || r.destination || ''), codigo: cod, status: st(g), motivo: st(g) === 'FALHOU' ? String(r.error?.name || r.status?.name || '') : '', quando: new Date(Date.now() - 3 * 3600e3).toISOString().slice(0, 16).replace('T', ' '), custo: Number(r.price?.pricePerMessage || 0) } }); }\nreturn out;"}),
 no(2,'Guardar entrega','dataTable',1.1,{'resource':'row','operation':'upsert','dataTableId':{'__rl':True,'mode':'id','value':'xjbrpGTAUXlRHHh5'},'matchType':'allConditions','filters':{'conditions':[{'keyName':'message_id','condition':'eq','keyValue':'={{ $json.message_id }}'}]},'columns':{'mappingMode':'defineBelow','value':{k:'={{ $json.%s }}'%k for k in ('message_id','telefone','codigo','status','motivo','quando','custo')},'matchingColumns':[],'schema':sch},'options':{}})]
F['[sem-07-2026-12] ENTREGAS · relatório da Infobip']=(e,liga(e))
ja={w['name']:w['id'] for w in api('GET','/workflows?limit=200')['data']}
for nome,(nos,con) in F.items():
    b={'name':nome,'nodes':nos,'connections':con,'settings':{'executionOrder':'v1','timezone':'America/Sao_Paulo'}}
    r=api('PUT','/workflows/'+ja[nome],b) if nome in ja else api('POST','/workflows',b); print(r['id'],nome)
# 3 · entrada: template u1, relatório de entrega
W='GJrngcnDNPAi10GO'; w=api('GET','/workflows/'+W)
for x in w['nodes']:
    if x['name'].startswith('Template'):
        j=x['parameters']['jsonBody'].replace('sem_07_2026_12_insc_u2','sem_07_2026_12_insc_u1')
        if 'notifyUrl' not in j: j=j.replace('callbackData: "sem-07-2026-12-api-00"','callbackData: "sem-07-2026-12-api-00", notifyUrl: "%s", notifyContentType: "application/json"'%ENTREGA)
        x['parameters']['jsonBody']=j
        for q in ('u1','notifyUrl'): assert q in j
api('PUT','/workflows/'+W,{'name':w['name'],'nodes':w['nodes'],'connections':w['connections'],'settings':{'executionOrder':'v1','timezone':'America/Sao_Paulo'}}); print(W,'entrada atualizada')
# 4 · botões: o que não é SEM07_ no 1864 segue para o roteador antigo (a assinatura específica da Infobip vence a geral)
W='JEEj861yRUM8JfKu'; w=api('GET','/workflows/'+W); nos=[x for x in w['nodes'] if x['name'] not in ('Resto do 1864','Encaminhar ao roteador antigo')]; con=w['connections']
nos+=[no(90,'Resto do 1864','code',2,{'mode':'runOnceForAllItems','jsCode':"const out = [];\nfor (const i of $input.all()) { const b = i.json.body || {}; const l = (b.results || []).filter(r => !String(r?.message?.payload || r?.message?.id || '').startsWith('SEM07_')); if (l.length) out.push({ json: { corpo: JSON.stringify({ ...b, results: l, messageCount: l.length }) } }); }\nreturn out;"}),
 no(91,'Encaminhar ao roteador antigo','httpRequest',4.2,{'method':'POST','url':'https://n8n.grupoparticipa.app.br/webhook/mp-live-0911-roteador-7f3a91c2d4','sendBody':True,'specifyBody':'json','jsonBody':'={{ $json.corpo }}','options':{'timeout':15000}},retryOnFail=True)]
g=con['Clique no WhatsApp (Infobip)']['main'][0]
if not any(x['node']=='Resto do 1864' for x in g): g.append({'node':'Resto do 1864','type':'main','index':0})
con['Resto do 1864']={'main':[[{'node':'Encaminhar ao roteador antigo','type':'main','index':0}]]}
api('PUT','/workflows/'+W,{'name':w['name'],'nodes':nos,'connections':con,'settings':{'executionOrder':'v1','timezone':'America/Sao_Paulo'}}); print(W,'botões atualizados')
# 5 · botões: relatório de entrega (custo real) também nas respostas
w=api('GET','/workflows/'+W)
for x in w['nodes']:
    if x['name']=='Só botões SEM07 no 1864' and 'notifyUrl' not in x['parameters']['jsCode']: x['parameters']['jsCode']=x['parameters']['jsCode'].replace("callbackData: 'sem-07-' + botao.slice(6).toLowerCase()","callbackData: 'sem-07-' + botao.slice(6).toLowerCase(), notifyUrl: '%s', notifyContentType: 'application/json'"%ENTREGA); assert 'notifyUrl' in x['parameters']['jsCode']
    if x['name']=='Pergunta: já entrou?' and 'notifyUrl' not in x['parameters']['jsonBody']: x['parameters']['jsonBody']=x['parameters']['jsonBody'].replace('callbackData: "sem-07-pergunta"','callbackData: "sem-07-pergunta", notifyUrl: "%s", notifyContentType: "application/json"'%ENTREGA); assert 'notifyUrl' in x['parameters']['jsonBody']
api('PUT','/workflows/'+W,{'name':w['name'],'nodes':w['nodes'],'connections':w['connections'],'settings':{'executionOrder':'v1','timezone':'America/Sao_Paulo'}}); print(W,'respostas com custo')
# 6 · encerra a jornada de e-mails: de 07/12 a 12/12, de hora em hora, tira da automação 654 quem ainda estiver nela
f=[no(0,'De hora em hora, 07 a 12/12','scheduleTrigger',1.2,{'rule':{'interval':[{'field':'cronExpression','expression':'5 * 7-12 12 *'}]}}),
 http(1,'Quem está na jornada',AC+'/api/3/contactAutomations?filters[seriesid]=654&filters[status]=1&limit=100',ACC,executeOnce=True),
 no(2,'Só em dezembro de 2026, só a 654','code',2,{'mode':'runOnceForAllItems','jsCode':"if (new Date().getFullYear() !== 2026) return [];\nreturn ($input.first().json.contactAutomations || []).filter(x => String(x.seriesid || x.automation) === '654' && String(x.status) === '1').map(x => ({ json: { id: x.id } }));"}),
 no(3,'Tirar da jornada','httpRequest',4.2,{'method':'DELETE','url':'='+AC+'/api/3/contactAutomations/{{ $json.id }}','authentication':'genericCredentialType','genericAuthType':'httpHeaderAuth','options':{'timeout':20000,'batching':{'batch':{'batchSize':5,'batchInterval':1100}}}},credentials={'httpHeaderAuth':ACC},onError='continueRegularOutput')]
nome='[sem-07-2026-12] JORNADA DE E-MAILS · encerra em 07/12'; bd={'name':nome,'nodes':f,'connections':liga(f),'settings':{'executionOrder':'v1','timezone':'America/Sao_Paulo'}}
r=api('PUT','/workflows/'+ja[nome],bd) if nome in ja else api('POST','/workflows',bd); print(r['id'],nome)
for i in (r['id'],'MdaWaf83kPgDOzut','vkYTf4PrKDdvDQ1Q','JEEj861yRUM8JfKu'): api('POST',f'/workflows/{i}/activate')
