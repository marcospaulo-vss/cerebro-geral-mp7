import json,os,urllib.request,urllib.error
R="https://gist.githubusercontent.com/marcospaulo-vss/a40ab2e911c81b85947e8f3d81164196/raw/"
A="Comunicado a quem tem cadastro com o Prof. Marcio Carvalho de Sá: a transmissão ao vivo será na segunda-feira, 09/11, às 19h (horário de Brasília), pelo YouTube.\n\n"
T={"mp_live_0911_lead_audio_u1":(A+"O Prof. Marcio gravou um áudio com um recado sobre a live. Para receber, toque em Receber o áudio.","mp_live_0911_ex_audio.jpg","Receber o áudio"),
"mp_live_0911_lead_det_u1":(A+"As orientações de acesso estão nos detalhes. Para receber, toque em Ver detalhes.","mp_live_0911_lead_det.jpg","Ver detalhes")}
for n,(txt,img,bt) in T.items():
    p={"name":n,"language":"pt_BR","category":"UTILITY","structure":{"header":{"format":"IMAGE","example":R+img},"body":{"text":txt},"footer":{"text":"Para parar de receber mensagens, aperte Sair."},"buttons":[{"type":"QUICK_REPLY","text":bt},{"type":"QUICK_REPLY","text":"Sair"}],"type":"MEDIA"}}
    r=urllib.request.Request(os.environ["INFOBIP_BASE_URL"]+"/whatsapp/2/senders/5521987717946/templates",data=json.dumps(p).encode(),headers={"Authorization":"App "+os.environ["INFOBIP_API_KEY"],"Content-Type":"application/json","Accept":"application/json"})
    try:
        with urllib.request.urlopen(r) as x: d=json.load(x); print(x.status,n,d.get("status"),d.get("category"))
    except urllib.error.HTTPError as e: print(e.code,n,e.read().decode()[:300])
