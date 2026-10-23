# importa em lotes de 250 a partir de um índice; lote com erro é dividido até isolar o contato ruim
import json,os,sys,time,urllib.request,urllib.error
H=os.path.expanduser
U=open(H("~/.config/activecampaign/base_url")).read().strip(); K=open(H("~/.config/activecampaign/api_key")).read().strip()
d=json.load(open(sys.argv[1])); lista=int(sys.argv[2]); tag=sys.argv[3]; ini=int(sys.argv[4]) if len(sys.argv)>4 else 0
items=list(d.items()); ruins=[]
def manda(lote):
    body={"contacts":[{"email":e,"first_name":n,"tags":[tag],"subscribe":[{"listid":lista}]} for e,n in lote]}
    req=urllib.request.Request(U+"/api/3/import/bulk_import",data=json.dumps(body).encode(),method="POST",headers={"Api-Token":K,"Content-Type":"application/json"})
    for t in range(4):
        try: urllib.request.urlopen(req); return True
        except urllib.error.HTTPError as e:
            if e.code==400: return e.read().decode()[:300]
            time.sleep(5)
    return "falhou"
def envia(lote):
    r=manda(lote)
    if r is True: return
    if len(lote)==1: ruins.append((lote[0][0],r)); return
    m=len(lote)//2; envia(lote[:m]); envia(lote[m:])
for i in range(ini,len(items),250):
    envia(items[i:i+250]); time.sleep(0.6)
    if i%5000==0: print("até",i,flush=True)
print("fim",len(items),"ruins",len(ruins)); print(ruins[:10])
