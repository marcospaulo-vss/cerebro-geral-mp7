import json,os,sys,time,urllib.request
H=os.path.expanduser
U=open(H("~/.config/activecampaign/base_url")).read().strip(); K=open(H("~/.config/activecampaign/api_key")).read().strip()
d=json.load(open(sys.argv[1])); lista=int(sys.argv[2]); tag=sys.argv[3]
items=list(d.items()); ids=[]
for i in range(0,len(items),250):
    body={"contacts":[{"email":e,"first_name":n,"tags":[tag],"subscribe":[{"listid":lista}]} for e,n in items[i:i+250]],"callback":None}
    body.pop("callback")
    req=urllib.request.Request(U+"/api/3/import/bulk_import",data=json.dumps(body).encode(),method="POST",headers={"Api-Token":K,"Content-Type":"application/json"})
    r=json.load(urllib.request.urlopen(req)); ids.append(r.get("batchId")); time.sleep(1)
print(len(items),"enviados em",len(ids),"lotes",ids[:2])
