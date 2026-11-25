"""Fluxo ENTREGAS (vkYTf4PrKDdvDQ1Q): guarda cada aviso da Infobip. O aviso de LEITURA vem sem bulkId: o código sai do callbackData,
e a leitura nunca apaga o custo nem volta para ENTREGUE. Uso: python3 -I entregas.py   (aplica) | --resgata (recupera as leituras já recebidas)"""
import json, os, sys, urllib.request
K=open(os.path.expanduser('~/.config/n8n/api_key')).read().strip(); N='https://n8n.grupoparticipa.app.br/api/v1'; W='vkYTf4PrKDdvDQ1Q'; TB='xjbrpGTAUXlRHHh5'
def api(m,c,b=None): return json.loads(urllib.request.urlopen(urllib.request.Request(N+c,data=json.dumps(b).encode() if b is not None else None,method=m,headers={'X-N8N-API-KEY':K,'Content-Type':'application/json'}),timeout=90).read() or b'null')
LER=r"""const st = (n) => ({ DELIVERED: 'ENTREGUE', SEEN: 'LIDA', PENDING: 'PENDENTE' }[n] || 'FALHOU');
const out = [];
for (const i of $input.all()) for (const r of (i.json.body?.results || [])) { const cbd = String(r.callbackData || ''), cb = (cbd.match(/^sem-07-(grupo|pergunta|entrei|ainda|sair)$/) || [])[1]; const cod = cb ? 'sem-07-2026-12-api-00-' + cb : String(r.bulkId || cbd); if (!cod.startsWith('sem-07-2026-12') || !r.messageId) continue; const g = r.seenAt ? 'SEEN' : r.status?.groupName;
  out.push({ json: { message_id: r.messageId, telefone: String(r.to || r.destination || ''), codigo: cod, status: st(g), motivo: st(g) === 'FALHOU' ? String(r.error?.name || r.status?.name || '') : '', quando: new Date(Date.now() - 3 * 3600e3).toISOString().slice(0, 16).replace('T', ' '), custo: Number(r.price?.pricePerMessage || 0) } }); }
return out;"""
def main():
    w=api('GET','/workflows/'+W); nos={n['name']:n for n in w['nodes']}; wh,ler,gua=nos['Relatório da Infobip'],nos['Ler entregas'],nos['Guardar entrega']
    ler['parameters']['jsCode']=LER
    rl={'__rl':True,'mode':'id','value':TB}; sch=gua['parameters']['columns']['schema']; ver=gua['typeVersion']
    cond=lambda *cs:{'conditions':[{'keyName':k,'condition':'eq','keyValue':v} for k,v in cs]}
    MID=('message_id','={{ $json.message_id }}'); LIDA=('status','LIDA')
    def dt(i,nome,op,x,y,filt,cols=None):
        p={'resource':'row','operation':op,'dataTableId':rl,'matchType':'allConditions','filters':cond(*filt)}
        if cols: p['columns']={'mappingMode':'defineBelow','value':{k:'={{ $json.%s }}'%k for k in cols},'matchingColumns':[],'schema':[s for s in sch if s['id'] in cols]}
        p['options']={}
        return {'id':f'00000000-0000-4000-8000-{i:012d}','name':nome,'type':'n8n-nodes-base.dataTable','typeVersion':ver,'position':[x,y],'parameters':p}
    se={'id':'00000000-0000-4000-8000-000000000301','name':'É leitura?','type':'n8n-nodes-base.if','typeVersion':2.2,'position':[400,0],'parameters':{'conditions':{'options':{'caseSensitive':True,'typeValidation':'loose','version':2},'combinator':'and','conditions':[{'id':'1','leftValue':'={{ $json.status }}','rightValue':'LIDA','operator':{'type':'string','operation':'equals'}}]},'options':{}}}
    lid=dt(302,'Guardar leitura','upsert',640,-160,[MID],['message_id','telefone','codigo','status','quando'])
    nao=dt(303,'Ainda não foi lida?','rowNotExists',640,60,[MID,LIDA]); ja=dt(304,'Já foi lida?','rowExists',640,260,[MID,LIDA])
    cus=dt(305,'Só o custo','update',880,260,[MID],['custo']); gua['position']=[880,60]
    con={wh['name']:{'main':[[{'node':ler['name'],'type':'main','index':0}]]},ler['name']:{'main':[[{'node':se['name'],'type':'main','index':0}]]},
         se['name']:{'main':[[{'node':lid['name'],'type':'main','index':0}],[{'node':ja['name'],'type':'main','index':0},{'node':nao['name'],'type':'main','index':0}]]},
         nao['name']:{'main':[[{'node':gua['name'],'type':'main','index':0}]]},ja['name']:{'main':[[{'node':cus['name'],'type':'main','index':0}]]}}
    r=api('PUT','/workflows/'+W,{'name':w['name'],'nodes':[wh,ler,se,lid,nao,ja,cus,gua],'connections':con,'settings':{'executionOrder':'v1','timezone':'America/Sao_Paulo'}}); api('POST',f'/workflows/{W}/activate'); print(r['id'],'aplicado')
def resgata():
    tab={}; c=''
    while True:
        j=api('GET',f'/data-tables/{TB}/rows?limit=100'+(f'&cursor={c}' if c else '')); [tab.update({x['message_id']:x}) for x in j['data']]; c=j.get('nextCursor')
        if not c: break
    v={}; c=''
    while True:
        j=api('GET',f'/executions?workflowId={W}&limit=100&includeData=true'+(f'&cursor={c}' if c else ''))
        for e in j['data']:
            try: b=e['data']['resultData']['runData']['Relatório da Infobip'][0]['data']['main'][0][0]['json']['body']
            except Exception: continue
            for r in b.get('results',[]):
                if r.get('seenAt') and r.get('callbackData')=='sem-07-2026-12-api-00': v[r['messageId']]=r['seenAt'][:16].replace('T',' ')
        c=j.get('nextCursor')
        if not c: break
    n=0
    for mid,q in v.items():
        if mid in tab and tab[mid]['status']!='LIDA': api('PATCH',f'/data-tables/{TB}/rows/update',{'filter':{'type':'and','filters':[{'columnName':'message_id','condition':'eq','value':mid}]},'data':{'status':'LIDA'}}); n+=1
    print('leituras recuperadas',n,'de',len(v))
resgata() if '--resgata' in sys.argv else main()
