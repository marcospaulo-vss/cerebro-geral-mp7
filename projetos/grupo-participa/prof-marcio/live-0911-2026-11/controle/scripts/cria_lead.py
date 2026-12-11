import json,os,urllib.request,urllib.error
IMG="https://gist.githubusercontent.com/marcospaulo-vss/a40ab2e911c81b85947e8f3d81164196/raw/mp_live_0911_on_aviso.jpg"
T={"mp_live_0911_lead_u1":"Comunicado aos cadastrados do Prof. Marcio Carvalho de Sá: a live ao vivo do Método Perfeito acontece na segunda-feira, 09/11, às 19h (horário de Brasília), pelo YouTube.\n\nO link de acesso à transmissão será enviado pelo grupo oficial. Toque em Entrar no grupo para receber o link.",
"mp_live_0911_lead_u2":"Comunicado a quem tem cadastro com o Prof. Marcio Carvalho de Sá: a transmissão ao vivo será na segunda-feira, 09/11, às 19h (horário de Brasília), pelo YouTube.\n\nO link de acesso será enviado pelo grupo oficial. Toque em Entrar no grupo para receber o link."}
for n,txt in T.items():
    p={"name":n,"language":"pt_BR","category":"UTILITY","structure":{"header":{"format":"IMAGE","example":IMG},"body":{"text":txt},"footer":{"text":"Para parar de receber mensagens, aperte Sair."},"buttons":[{"type":"URL","text":"Entrar no grupo","url":"https://o.dominiodometodo.com.br/on-0911-grupo"},{"type":"QUICK_REPLY","text":"Sair"}],"type":"MEDIA"}}
    r=urllib.request.Request(os.environ["INFOBIP_BASE_URL"]+"/whatsapp/2/senders/5521987717946/templates",data=json.dumps(p).encode(),headers={"Authorization":"App "+os.environ["INFOBIP_API_KEY"],"Content-Type":"application/json","Accept":"application/json"})
    try:
        with urllib.request.urlopen(r) as x: d=json.load(x); print(x.status,n,d.get("status"),d.get("category"))
    except urllib.error.HTTPError as e: print(e.code,n,e.read().decode()[:300])
