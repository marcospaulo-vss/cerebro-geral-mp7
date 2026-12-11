import json,os,urllib.request
B=os.environ["INFOBIP_BASE_URL"];H={"Authorization":"App "+os.environ["INFOBIP_API_KEY"],"Accept":"application/json"}
d=json.load(urllib.request.urlopen(urllib.request.Request(B+"/whatsapp/2/senders/5521987717946/templates",headers=H)))
r=[(t["name"],t["status"],t["category"]) for t in d["templates"] if t["name"].startswith("mp_live_0911_dom_l") or t["name"] in("mp_live_0911_dom_url_t7","mp_live_0911_dom_url_t8")]
for x in sorted(r): print(*x)
print("PEND",sum(1 for x in r if x[1] in("PENDING","IN_APPEAL")))
