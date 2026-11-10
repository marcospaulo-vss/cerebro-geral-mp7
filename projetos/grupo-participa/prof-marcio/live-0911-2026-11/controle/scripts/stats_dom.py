import json,os,urllib.request,urllib.parse,collections,sys
B="https://8k6q23.api-us.infobip.com";H={"Authorization":"App "+open(os.path.expanduser("~/.config/infobip/api_key")).read().strip()}
# all 7946 bulks since 08/11 00h BRT, grouped by bulkId
c=collections.defaultdict(collections.Counter);t=collections.defaultdict(list);cur=None
for i in range(200):
    q={"channel":"WHATSAPP","sender":"5521987717946","sentSince":"2026-11-08T03:00:00.000+0000","limit":1000}
    if cur:q["cursor"]=cur
    d=json.load(urllib.request.urlopen(urllib.request.Request(B+"/messages-api/1/logs?"+urllib.parse.urlencode(q),headers=H),timeout=90))
    for r in d.get("results",[]):
        b=r.get("bulkId") or "(sem bulk)";c[b][r["status"]["groupName"]]+=1;t[b].append(r.get("sentAt",""))
    cur=(d.get("cursor") or {}).get("nextCursor") if isinstance(d.get("cursor"),dict) else d.get("nextCursor")
    if not cur:break
for b in sorted(c):print(b,dict(c[b]),"total",sum(c[b].values()),min(t[b])[:16],max(t[b])[:16])
