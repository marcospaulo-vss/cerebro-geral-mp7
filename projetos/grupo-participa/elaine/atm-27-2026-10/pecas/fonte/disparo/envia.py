# uso: envia.py <template> <imagem.jpg> <bulkId> <lista.txt|teste> [url_var]
import json,os,sys,time,urllib.request
key=os.environ["INFOBIP_API_KEY"]; base=os.environ["INFOBIP_BASE_URL"]
tpl,img,bulk,lista=sys.argv[1:5]; urlvar=sys.argv[5] if len(sys.argv)>5 else None
G="https://gist.githubusercontent.com/marcospaulo-vss/f22793ba25f3bd9b0c353f39130e44ac/raw/"
# Remetente: número da Dra. Elaine, com a foto dela (ordem do Marcos Paulo, 27/10 17h45). O 2976 é do Holding Brasil.
FROM="5521999871864"; TESTE=os.environ.get("TESTE_1203") or (open(os.path.expanduser("~/.config/infobip/teste_1203")).read().strip() if os.path.exists(os.path.expanduser("~/.config/infobip/teste_1203")) else None)  # número de teste do Marcos Paulo, fora do repo
if lista=="teste" and not TESTE: sys.exit("TESTE_1203 não definido: teste pulado")
nums=[TESTE] if lista=="teste" else [l.strip() for l in open(lista) if l.strip()]
def msg(n):
    btns=[]
    if urlvar: btns.append({"type":"URL","parameter":urlvar})
    btns.append({"type":"QUICK_REPLY","parameter":"SAIR"})
    return {"from":FROM,"to":n,"content":{"templateName":tpl,"language":"pt_BR","templateData":{"body":{"placeholders":[]},"header":{"type":"VIDEO" if img.endswith(".mp4") else "IMAGE","mediaUrl":G+img},"buttons":btns}}}
ok=rej=0
for i in range(0,len(nums),500):
    body=json.dumps({"bulkId":bulk+("-teste" if lista=="teste" else "")+(f"-{i//500}" if False else ""),"messages":[msg(n) for n in nums[i:i+500]]}).encode()
    req=urllib.request.Request(base+"/whatsapp/1/message/template",data=body,method="POST",headers={"Authorization":"App "+key,"Content-Type":"application/json"})
    for t in range(5):
        try: r=json.load(urllib.request.urlopen(req)); break
        except Exception as e: print("erro",e); time.sleep(5)
    else: continue
    for m in r.get("messages",[]):
        if m["status"]["groupName"] in ("PENDING","DELIVERED"): ok+=1
        else: rej+=1
    time.sleep(1)
print(json.dumps({"template":tpl,"bulkId":bulk,"aceitos":ok,"rejeitados":rej,"quando":time.strftime("%d/%m %H:%M:%S")}))
if lista!="teste" and ok:  # todo envio de verdade vai para a planilha na hora (registra.py, pela ponte local)
    try:
        import runpy; reg=runpy.run_path("/Users/admcsm/orca/cerebro-geral-mp7/projetos/grupo-participa/elaine/atm-27-2026-10/pecas/fonte/disparo/registra.py")["registra"]
        print(json.dumps({"planilha":reg(tpl,bulk,ok,rej)},ensure_ascii=False))
    except Exception as e: print(json.dumps({"planilha":"falhou: "+str(e)[:200]}))
