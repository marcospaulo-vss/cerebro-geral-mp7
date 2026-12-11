import json,os,urllib.request,urllib.error
A=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),"url_arte_audio.txt")).read().strip();D=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),"url_arte_det.txt")).read().strip()
AL="Comunicado aos alunos do Prof. Marcio Carvalho de Sá: ";CA="Comunicado a quem tem cadastro com o Prof. Marcio Carvalho de Sá: "
DOM="a transmissão ao vivo será amanhã, segunda-feira, 09/11, às 19h (horário de Brasília), pelo YouTube.\n\nAs orientações de acesso estão nos detalhes. Para receber, toque em Ver detalhes."
SEG="a transmissão ao vivo será hoje, 09/11, às 19h (horário de Brasília), pelo YouTube.\n\nO Prof. Marcio gravou um áudio com um recado sobre a live. Para receber, toque em Receber o áudio."
S18="a transmissão de hoje começa às 19h (horário de Brasília), pelo YouTube.\n\nO Prof. Marcio gravou um áudio com um recado sobre o início. Para receber, toque em Receber o áudio."
S19="a transmissão de hoje, 09/11, está em andamento desde as 19h (horário de Brasília), pelo YouTube.\n\nO Prof. Marcio gravou um áudio sobre o acesso. Para receber, toque em Receber o áudio."
T={"mp_live_0911_dom_ex_u1":(AL+DOM,D,"Ver detalhes"),"mp_live_0911_dom_lead_u1":(CA+DOM,D,"Ver detalhes"),"mp_live_0911_seg_ex_u1":(AL+SEG,A,"Receber o áudio"),"mp_live_0911_seg_lead_u1":(CA+SEG,A,"Receber o áudio"),"mp_live_0911_seg18_u1":(CA+S18,A,"Receber o áudio"),"mp_live_0911_seg19_u1":(CA+S19,A,"Receber o áudio")}
for n,(txt,img,bt) in T.items():
    p={"name":n,"language":"pt_BR","category":"UTILITY","structure":{"header":{"format":"IMAGE","example":img},"body":{"text":txt},"footer":{"text":"Para parar de receber mensagens, aperte Sair."},"buttons":[{"type":"QUICK_REPLY","text":bt},{"type":"QUICK_REPLY","text":"Sair"}],"type":"MEDIA"}}
    r=urllib.request.Request(os.environ["INFOBIP_BASE_URL"]+"/whatsapp/2/senders/5521987717946/templates",data=json.dumps(p).encode(),headers={"Authorization":"App "+os.environ["INFOBIP_API_KEY"],"Content-Type":"application/json","Accept":"application/json"})
    try:
        with urllib.request.urlopen(r) as x: d=json.load(x); print(x.status,n,d.get("status"),d.get("category"))
    except urllib.error.HTTPError as e: print(e.code,n,e.read().decode()[:300])
