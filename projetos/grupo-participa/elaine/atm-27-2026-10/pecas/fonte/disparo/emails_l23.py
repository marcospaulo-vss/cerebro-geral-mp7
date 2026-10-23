import json,os,re,time,urllib.parse,urllib.request
H=os.path.expanduser
ib_key=os.environ["INFOBIP_API_KEY"]; ib=os.environ["INFOBIP_BASE_URL"]
def get(url,hdr):
    for i in range(8):
        r=json.load(urllib.request.urlopen(urllib.request.Request(url,headers=hdr)))
        if r.get("errorCode")==42902: time.sleep(6); continue
        return r
out={}
for tag in ["[sem-atm-27-2026-10] L2 BASE QUENTE","[sem-atm-27-2026-10] L3 MQL"]:
    page=1
    while True:
        q=urllib.parse.quote(json.dumps({"#contains":{"tags":tag}}))
        ps=get(f"{ib}/people/2/persons?limit=1000&page={page}&filter={q}",{"Authorization":"App "+ib_key}).get("persons",[])
        for p in ps:
            for e in (p.get("contactInformation",{}).get("email") or []):
                a=(e.get("address") or "").strip().lower()
                if re.match(r"^[^@\s]+@[^@\s]+\.[a-z]{2,}$",a): out[a]=(p.get("firstName") or "").split(" ")[0]
        if len(ps)<1000: break
        page+=1
ac_url=open(H("~/.config/activecampaign/base_url")).read().strip(); ac_key=open(H("~/.config/activecampaign/api_key")).read().strip()
insc=set(); off=0
while True:
    r=get(f"{ac_url}/api/3/contacts?listid=640&status=1&limit=100&offset={off}",{"Api-Token":ac_key})
    insc|={c["email"].lower() for c in r["contacts"]}
    if len(r["contacts"])<100: break
    off+=100
final={k:v for k,v in out.items() if k not in insc}
json.dump(final,open("emails_l23.json","w"))
print(len(out),len(final))
