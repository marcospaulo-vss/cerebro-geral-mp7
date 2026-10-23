# monta a lista de não inscritos do ATM 2 (L2+L3 da Infobip − lista 640 do AC − sairam no n8n)
import json,os,re,sys,time,urllib.parse,urllib.request
H=os.path.expanduser
ib_key=os.environ["INFOBIP_API_KEY"]; ib=os.environ["INFOBIP_BASE_URL"]
def get(url,hdr):
    for i in range(6):
        r=json.load(urllib.request.urlopen(urllib.request.Request(url,headers=hdr)))
        if r.get("errorCode")==42902: time.sleep(5); continue
        return r
    raise SystemExit("infobip ocupada")
def norm(p):
    d=re.sub(r"\D","",p or "")
    if d.startswith("55") and len(d) in (12,13): d=d[2:]
    if len(d)==10 and d[2] in "6789": d=d[:2]+"9"+d[2:]
    return "55"+d if len(d)==11 and d[2]=="9" else None
fones=set()
for tag in ["[sem-atm-27-2026-10] L2 BASE QUENTE","[sem-atm-27-2026-10] L3 MQL"]:
    page=1
    while True:
        q=urllib.parse.quote(json.dumps({"#contains":{"tags":tag}}))
        r=get(f"{ib}/people/2/persons?limit=1000&page={page}&filter={q}",{"Authorization":"App "+ib_key})
        ps=r.get("persons",[])
        for p in ps:
            ci=p.get("contactInformation",{})
            for k in ("phone","whatsApp"):
                for x in ci.get(k,[]) or []:
                    n=norm(x.get("number"))
                    if n: fones.add(n)
        if len(ps)<1000: break
        page+=1
base=len(fones)
# inscritos
ac_url=open(H("~/.config/activecampaign/base_url")).read().strip(); ac_key=open(H("~/.config/activecampaign/api_key")).read().strip()
insc=set(); off=0
while True:
    r=get(f"{ac_url}/api/3/contacts?listid=640&status=1&limit=100&offset={off}",{"Api-Token":ac_key})
    for c in r["contacts"]:
        n=norm(c.get("phone"))
        if n: insc.add(n)
    if len(r["contacts"])<100: break
    off+=100
# sairam
nk=open(H("~/.config/n8n/api_key")).read().strip(); sai=set(); cur=None
while True:
    u="https://n8n.grupoparticipa.app.br/api/v1/data-tables/WBKD4nFRvMeFJ1dC/rows?limit=250"+(f"&cursor={cur}" if cur else "")
    r=get(u,{"X-N8N-API-KEY":nk})
    for x in r["data"]:
        n=norm(x.get("telefone"))
        if n: sai.add(n)
    cur=r.get("nextCursor")
    if not cur: break
final=sorted(fones-insc-sai)
open(sys.argv[1],"w").write("\n".join(final))
print(json.dumps({"base":base,"inscritos_ac":len(insc),"sairam":len(sai),"final":len(final)}))
