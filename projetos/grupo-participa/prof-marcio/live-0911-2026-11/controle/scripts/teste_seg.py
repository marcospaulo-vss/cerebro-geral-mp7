import json,os,sys,urllib.request,urllib.error,uuid,time
B="https://8k6q23.api-us.infobip.com";K=open(os.path.expanduser("~/.config/infobip/api_key")).read().strip()
TO="5521967011203";G="https://gist.githubusercontent.com/marcospaulo-vss/a40ab2e911c81b85947e8f3d81164196/raw/93970794fac07cc49815e1f7fc9d2feffb88086e/"
TPL={"SEGM_EX":("mp_live_0911_seg_ex_u1","manha","MP0911_SEGM_comp"),"SEGM":("mp_live_0911_seg_lead_u1","manha","MP0911_SEGM_ln"),"SEG18":("mp_live_0911_seg18_u1","18h","MP0911_SEG18_comp"),"SEG19":("mp_live_0911_seg19_u1","19h","MP0911_SEG19_comp")}
for k in sys.argv[1:]:
    t,a,p=TPL[k];mid="mp0911-teste-seg-"+uuid.uuid4().hex[:8]
    body={"messages":[{"from":"5521987717946","to":TO,"messageId":mid,"content":{"templateName":t,"language":"pt_BR","templateData":{"body":{"placeholders":[]},"header":{"type":"IMAGE","mediaUrl":(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),"url_arte_manha_v2.txt")).read().strip() if a=="manha" else G+"mp_live_0911_seg_"+a+".jpg")},"buttons":[{"type":"QUICK_REPLY","parameter":p},{"type":"QUICK_REPLY","parameter":"MP0911_SAIR"}]}},"callbackData":"mp-live-0911-teste"}]}
    r=urllib.request.Request(B+"/whatsapp/1/message/template",data=json.dumps(body).encode(),headers={"Authorization":"App "+K,"Content-Type":"application/json","Accept":"application/json"})
    try:
        with urllib.request.urlopen(r) as x: d=json.load(x); print(k,t,x.status,d["messages"][0]["status"]["name"],flush=True)
    except urllib.error.HTTPError as e: print(k,e.code,e.read().decode()[:300],flush=True)
