import json,os,urllib.request,urllib.parse,collections
B=os.environ["INFOBIP_BASE_URL"];H={"Authorization":"App "+os.environ["INFOBIP_API_KEY"]}
out={}
for k,b in {"L2":"mp-live-0911-l2-audio-20261107","L4":"mp-live-0911-l4-audio-20261107","L1":"mp-live-0911-l1-20261107","L5":"mp-live-0911-l5-20261107","L6":"mp-live-0911-l6-20261107","L3":"mp-live-0911-l3-20261107"}.items():
    c=collections.Counter();e=collections.Counter();cur=None;t=[]
    for i in range(30):
        q={"channel":"WHATSAPP","bulkId":b,"limit":1000}
        if cur:q["cursor"]=cur
        d=json.load(urllib.request.urlopen(urllib.request.Request(B+"/messages-api/1/logs?"+urllib.parse.urlencode(q),headers=H),timeout=60))
        for r in d.get("results",[]):
            c[r["status"]["groupName"]]+=1;e[(r.get("error") or {}).get("name") or ""]+=1;t.append(r.get("sentAt",""))
        cur=(d.get("cursor") or {}).get("nextCursor") if isinstance(d.get("cursor"),dict) else d.get("nextCursor")
        if not cur:break
    out[k]={"total":sum(c.values()),**c,"blk":e.get("EC_BLACKLISTED_DESTINATIONADDRESS",0),"ini":min(t) if t else "","fim":max(t) if t else ""}
    print(k,out[k])
