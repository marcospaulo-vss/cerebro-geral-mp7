import json,os,urllib.request,urllib.parse,collections,re
B="https://8k6q23.api-us.infobip.com";H={"Authorization":"App "+open(os.path.expanduser("~/.config/infobip/api_key")).read().strip()}
c=collections.defaultdict(collections.Counter);pr=collections.Counter();t=collections.defaultdict(list);cur=None;ex=None
for i in range(400):
    q={"channel":"WHATSAPP","sender":"5521987717946","sentSince":"2026-11-09T03:00:00.000+0000","limit":1000}
    if cur:q["cursor"]=cur
    d=json.load(urllib.request.urlopen(urllib.request.Request(B+"/messages-api/1/logs?"+urllib.parse.urlencode(q),headers=H),timeout=120))
    for r in d.get("results",[]):
        if ex is None: ex=r
        b=r.get("bulkId") or "(sem bulk)"; m=re.sub(r"-l[1-6]-","-Lx-",b)
        k=m; lst=re.search(r"-(l[1-6])-",b)
        c[k][r["status"]["groupName"]]+=1; t[k].append(r.get("sentAt",""))
        p=(r.get("price") or {}).get("pricePerMessage") or 0; pr[k]+=p
        if lst: c[k+"|"+lst.group(1)][r["status"]["groupName"]]+=1
    cur=(d.get("cursor") or {}).get("nextCursor") if isinstance(d.get("cursor"),dict) else d.get("nextCursor")
    if not cur:break
json.dump({"c":{k:dict(v) for k,v in c.items()},"pr":pr,"t":{k:[min(v),max(v)] for k,v in t.items()}},open("stats_seg.json","w"))
print("ex keys",list(ex.keys()), ex.get("price"))
for k in sorted(c):
    if "|" in k: continue
    print(k,dict(c[k]),"tot",sum(c[k].values()),"R$",round(pr[k],2),t[k] and (min(t[k])[11:16],max(t[k])[11:16]))
