import json,os,urllib.request,urllib.error
n="mp_live_0911_boleto_m2"
txt=("{{1}}, aqui é o Prof. Marcio Carvalho de Sá.\n\n"
"Vi que você gerou o boleto da sua inscrição no Método Perfeito, mas o pagamento ainda não foi confirmado.\n\n"
"As inscrições encerram hoje, às 23h59. Pague o boleto até esse horário para garantir a sua vaga.\n\n"
"O boleto foi enviado para o seu e-mail de cadastro. Se preferir pagar agora no Pix ou no cartão, a inscrição está aqui: {{2}}")
p={"name":n,"language":"pt_BR","category":"MARKETING","structure":{
 "body":{"text":txt,"examples":["Maria","https://o.nivelouro.com.br/api-i"]},
 "footer":{"text":"Para parar de receber mensagens, aperte Sair."},
 "buttons":[{"type":"QUICK_REPLY","text":"Sair"}],"type":"TEXT"}}
r=urllib.request.Request(os.environ["INFOBIP_BASE_URL"]+"/whatsapp/2/senders/5521987717946/templates",data=json.dumps(p).encode(),headers={"Authorization":"App "+os.environ["INFOBIP_API_KEY"],"Content-Type":"application/json","Accept":"application/json"})
try:
    with urllib.request.urlopen(r) as x: d=json.load(x); print(x.status,n,d.get("status"),d.get("category"))
except urllib.error.HTTPError as e: print(e.code,n,e.read().decode()[:500])
