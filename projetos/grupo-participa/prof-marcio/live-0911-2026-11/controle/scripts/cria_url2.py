import json,os,urllib.request,urllib.error
T={"mp_live_0911_dom_url_u3":"Comunicado do Prof. Marcio Carvalho de Sá: a transmissão ao vivo do Método Perfeito será amanhã, segunda-feira, 09/11, às 19h (horário de Brasília), pelo YouTube. É a última transmissão da série e não terá replay.\n\nNela, o Prof. Marcio monta ao vivo a Holding da família Silva, do começo ao fim. O convite vale também para o seu sócio: vocês dois assistindo, vocês dois decidindo.\n\nA inscrição é feita pelo botão abaixo.",
"mp_live_0911_dom_url_u4":"Bom dia! Aqui é o Prof. Marcio Carvalho de Sá.\n\nAmanhã, segunda-feira, 09/11, às 19h (horário de Brasília), é a última live da série do Método Perfeito, e eu te peço uma coisa: traga o seu sócio. Vocês dois assistindo, vocês dois decidindo.\n\nVou montar ao vivo a Holding da família Silva, do começo ao fim. Não vai ter replay.\n\nFaça a sua inscrição pelo botão abaixo e mande para o seu sócio."}
for n,txt in T.items():
    p={"name":n,"language":"pt_BR","category":"UTILITY","structure":{"body":{"text":txt},"footer":{"text":"Para parar de receber mensagens, aperte Sair."},"buttons":[{"type":"URL","text":"Fazer a inscrição","url":"https://o.dominiodometodo.com.br/{{1}}","urlExample":"https://o.dominiodometodo.com.br/ind-comp-api"},{"type":"QUICK_REPLY","text":"Sair"}],"type":"MEDIA"}}
    r=urllib.request.Request(os.environ["INFOBIP_BASE_URL"]+"/whatsapp/2/senders/5521987717946/templates",data=json.dumps(p).encode(),headers={"Authorization":"App "+os.environ["INFOBIP_API_KEY"],"Content-Type":"application/json","Accept":"application/json"})
    try:
        with urllib.request.urlopen(r) as x: d=json.load(x); print(x.status,n,d.get("status"),d.get("category"))
    except urllib.error.HTTPError as e: print(e.code,n,e.read().decode()[:400])
