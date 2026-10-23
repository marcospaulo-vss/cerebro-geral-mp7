# métricas de um bulkId da Infobip: status, saídas no n8n e inscritos na 640
import json,os,sys,collections,urllib.request
H=os.path.expanduser; ib=os.environ["INFOBIP_BASE_URL"]; k=os.environ["INFOBIP_API_KEY"]
bulk=sys.argv[1]; c=collections.Counter(); url=f"{ib}/messages-api/1/logs?bulkId={bulk}&limit=1000"
r=json.load(urllib.request.urlopen(urllib.request.Request(url,headers={"Authorization":"App "+k})))
for m in r.get("results",[]): c[m["status"]["groupName"]]+=1
nk=open(H("~/.config/n8n/api_key")).read().strip(); sai=0; cur=None
while True:
    u="https://n8n.grupoparticipa.app.br/api/v1/data-tables/WBKD4nFRvMeFJ1dC/rows?limit=250"+(f"&cursor={cur}" if cur else "")
    d=json.load(urllib.request.urlopen(urllib.request.Request(u,headers={"X-N8N-API-KEY":nk}))); sai+=len(d["data"]); cur=d.get("nextCursor")
    if not cur: break
U=open(H("~/.config/activecampaign/base_url")).read().strip(); K=open(H("~/.config/activecampaign/api_key")).read().strip()
ins=json.load(urllib.request.urlopen(urllib.request.Request(U+"/api/3/contacts?listid=640&status=1&limit=1",headers={"Api-Token":K})))["meta"]["total"]
print(json.dumps({"bulk":bulk,"log_parcial(<=1000)":dict(c),"sairam_total":sai,"inscritos_640":ins}))
