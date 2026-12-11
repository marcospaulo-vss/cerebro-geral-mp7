import json,os,urllib.request,urllib.error
IMG="https://gist.githubusercontent.com/marcospaulo-vss/a40ab2e911c81b85947e8f3d81164196/raw/mp_live_0911_ex_audio.jpg"
T={"mp_live_0911_ex_audio_u1":"Comunicado aos alunos do Prof. Marcio Carvalho de Sá: a live ao vivo do Método Perfeito acontece na segunda-feira, 09/11, às 19h (horário de Brasília), pelo YouTube.\n\nO Prof. Marcio gravou um áudio com um recado sobre a live. Para receber, toque em Receber o áudio.",
"mp_live_0911_ex_audio_u2":"Olá! Aqui é o Prof. Marcio Carvalho de Sá.\n\nAviso aos meus alunos: a minha live será na segunda-feira, 09/11, às 19h (horário de Brasília), pelo YouTube.\n\nGravei um áudio com um recado sobre a live. Para receber, toque em Receber o áudio."}
for n,txt in T.items():
    p={"name":n,"language":"pt_BR","category":"UTILITY","structure":{"header":{"format":"IMAGE","example":IMG},"body":{"text":txt},"footer":{"text":"Para parar de receber mensagens, aperte Sair."},"buttons":[{"type":"QUICK_REPLY","text":"Receber o áudio"},{"type":"QUICK_REPLY","text":"Sair"}],"type":"MEDIA"}}
    r=urllib.request.Request(os.environ["INFOBIP_BASE_URL"]+"/whatsapp/2/senders/5521987717946/templates",data=json.dumps(p).encode(),headers={"Authorization":"App "+os.environ["INFOBIP_API_KEY"],"Content-Type":"application/json","Accept":"application/json"})
    try:
        with urllib.request.urlopen(r) as x: d=json.load(x); print(x.status,n,d.get("status"),d.get("category"))
    except urllib.error.HTTPError as e: print(e.code,n,e.read().decode()[:300])
