import json,os,urllib.request,urllib.error
IMG="https://gist.githubusercontent.com/marcospaulo-vss/a40ab2e911c81b85947e8f3d81164196/raw/mp_live_0911_on_aviso.jpg"
T={
"mp_live_0911_on_u4":("Olá! Aqui é o Prof. Marcio Carvalho de Sá.\n\nAviso: a sua inscrição na minha live está registrada para segunda-feira, 09/11, às 19h (horário de Brasília), pelo YouTube.\n\nO link de acesso é enviado somente no grupo oficial do WhatsApp. Toque em Entrar no grupo para receber o link.",None),
"mp_live_0911_on_u5":("Inscrição confirmada para {{1}}.\n\nLive ao vivo com o Prof. Marcio Carvalho de Sá: segunda-feira, 09/11, às 19h (horário de Brasília), transmitida pelo YouTube.\n\nPróxima etapa: entrar no grupo da live, por onde serão enviados o link da transmissão e os avisos sobre o horário. Para isso, toque em Entrar no grupo.",["Ana"]),
"mp_live_0911_on_u6":("Lembrete do Método Perfeito: a live com o Prof. Marcio acontece na segunda-feira, 09/11, às 19h (horário de Brasília).\n\nO link de acesso à transmissão será enviado pelo grupo oficial. Toque em Entrar no grupo para receber o link.",None),
}
for n,(txt,ex) in T.items():
    body={"text":txt}
    if ex: body["examples"]=ex
    p={"name":n,"language":"pt_BR","category":"UTILITY","structure":{"header":{"format":"IMAGE","example":IMG},"body":body,"footer":{"text":"Para parar de receber mensagens, aperte Sair."},"buttons":[{"type":"QUICK_REPLY","text":"Entrar no grupo"},{"type":"QUICK_REPLY","text":"Sair"}],"type":"MEDIA"}}
    r=urllib.request.Request(os.environ["INFOBIP_BASE_URL"]+"/whatsapp/2/senders/5521987717946/templates",data=json.dumps(p).encode(),headers={"Authorization":"App "+os.environ["INFOBIP_API_KEY"],"Content-Type":"application/json","Accept":"application/json"})
    try:
        with urllib.request.urlopen(r) as x:
            d=json.load(x); print(x.status,n,d.get("status"),d.get("category"))
    except urllib.error.HTTPError as e: print(e.code,n,e.read().decode()[:400])
