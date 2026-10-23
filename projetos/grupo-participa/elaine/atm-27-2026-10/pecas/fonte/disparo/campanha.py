# uso: campanha.py <peca> <html> <sdate em Brasília|rascunho> <listids,> <pre> <assuntoA> <assuntoB> <assuntoC>
import json,os,sys,urllib.parse,urllib.request
H=os.path.expanduser
U=open(H("~/.config/activecampaign/base_url")).read().strip(); K=open(H("~/.config/activecampaign/api_key")).read().strip()
peca,htmlf,sdate,listas,pre,*assuntos=sys.argv[1:]
html=open(htmlf).read()
def v1(action,data):
    q=urllib.parse.urlencode({"api_action":action,"api_key":K,"api_output":"json"})
    r=urllib.request.urlopen(urllib.request.Request(f"{U}/admin/api.php?{q}",data=urllib.parse.urlencode(data).encode(),method="POST"))
    return json.load(r)
mids=[]
for i,a in enumerate(assuntos):
    d={"format":"html","subject":a,"preheader_text":pre,"fromemail":"apoio@advmais.com","fromname":"Elaine Montenegro","reply2":"apoio@advmais.com","priority":"3","charset":"utf-8","encoding":"quoted-printable","htmlconstructor":"editor","html":html,"textconstructor":"external" }
    for l in listas.split(","): d[f"p[{l}]"]=l
    r=v1("message_add",d); 
    if not r.get("id"): sys.exit(json.dumps(r))
    mids.append(r["id"])
    req=urllib.request.Request(f"{U}/api/3/messages/{r['id']}",data=json.dumps({"message":{"preheader_text":pre}}).encode(),method="PUT",headers={"Api-Token":K,"Content-Type":"application/json"})
    urllib.request.urlopen(req)
nome=f"[sem-atm-27-2026-10] E-MAIL · {peca} · v1"
c={"type":"split" if len(mids)>1 else "single","name":nome,"status":"0" if sdate=="rascunho" else "1","public":"1","tracklinks":"all","trackreads":"1","htmlunsub":"1","sdate":"2026-10-23 00:00:00" if sdate=="rascunho" else sdate}
if len(mids)>1: c.update({"split_type":"read","split_content":"0","split_offset":"2","split_offset_type":"hour"})
for l in listas.split(","): c[f"p[{l}]"]=l
pct=[20,20,20]
for m,p in zip(mids,pct): c[f"m[{m}]"]=str(p if len(mids)>1 else 100)
r=v1("campaign_create",c)
print(json.dumps({"peca":peca,"campanha":r.get("id"),"msgs":mids,"r":r.get("result_message")},ensure_ascii=False))
