# Gatilho da live 0911: a cada 2 min grava na planilha o que já saiu (API 18h/19h, e-mail 19h, toques no botão, cliques no link da live).
# Só contagens. Para sozinho às 21h. Uso: python3 -I atualiza_planilha.py [uma]
import json,os,subprocess,sys,time,datetime,collections,urllib.request
HERE=os.path.dirname(os.path.abspath(__file__))
SID="1-CbvF1jza0_9Gm6WEijX0PCvL_FhDMSnXrKqSh2N-T8"
PONTE=os.path.expanduser("~/orca/workspaces/cerebro-geral-mp7/ondine/automacao/planilha-local/planilha.py")
PRECO=0.0754
AC_K=open(os.path.expanduser('~/.config/activecampaign/api_key')).read().strip()
AC_U=open(os.path.expanduser('~/.config/activecampaign/base_url')).read().strip().rstrip('/')
N8N_K=open(os.path.expanduser("~/.config/n8n/api_key")).read().strip()
SW_K=open(os.path.expanduser("~/.config/switchy/api_key")).read().strip()
fmt=lambda n:f"{n:,}".replace(",",".")
def br(x): return f"{x:,.2f}".replace(",","X").replace(".",",").replace("X",".")
def grava(rng,vals):
    r=subprocess.run([sys.executable,PONTE,"gravar",SID,rng,json.dumps(vals,ensure_ascii=False)],capture_output=True,text=True)
    if r.returncode: print("ERRO planilha",rng,r.stdout[:200],r.stderr[:200],flush=True)
def linhas(p): return len(open(p).read().split()) if os.path.exists(p) else 0
def toques():
    c=None;cnt=collections.defaultdict(set)
    while True:
        u="https://n8n.grupoparticipa.app.br/api/v1/data-tables/GS90UEYDZDvwCbki/rows?limit=250"+(f"&cursor={c}" if c else "")
        r=json.load(urllib.request.urlopen(urllib.request.Request(u,headers={"X-N8N-API-KEY":N8N_K}),timeout=60))
        for x in r["data"]:
            b=(x.get("botao") or "").split("_")
            if len(b)>1 and b[1] in ("SEGM","SEG18","SEG19"): cnt[b[1]].add(x.get("telefone"))
        c=r.get("nextCursor")
        if not c: return {k:len(v) for k,v in cnt.items()}
def cliques_live(canal):
    q={"query":'{ links(where:{id:{_like:"live-0911-%%-%s"}}){ clicks } }'%canal}
    r=json.load(urllib.request.urlopen(urllib.request.Request("https://graphql.switchy.io/v1/graphql",data=json.dumps(q).encode(),headers={"Api-Authorization":SW_K,"Content-Type":"application/json"}),timeout=60))
    return sum(x["clicks"] or 0 for x in r["data"]["links"])
def ciclo():
    agora=datetime.datetime.now().strftime("%H:%M")
    t=toques(); ca=cliques_live("api")
    # API: linha 26 manhã, 28 = 18h, 29 = 19h
    grava("API!P26",[[f"{fmt(t.get('SEGM',0))} no botão ({agora})"]])
    for mo,row in (("18",28),("19",29)):
        env=sum(linhas(os.path.join(HERE,f"seg{mo}_l{i}_enviados.txt")) for i in range(1,7))
        if not env: continue
        fim=os.path.exists(os.path.join(HERE,f"SEG{mo}.FIM"))
        grava(f"API!J{row}:K{row}",[["ENVIADO" if fim else "ENVIANDO",fmt(env)]])
        grava(f"API!P{row}",[[f"{fmt(t.get('SEG'+mo,0))} no botão · {fmt(ca)} cliques no link da live, 18h+19h ({agora})"]])
        grava(f"API!V{row}",[[f"≈ {br(env*PRECO)}"]])
    # E-mail 19h: campanhas 3827 a 3832, linha 23
    s=dict(send=0,op=0,cl=0,bo=0);st=set()
    for c in range(3827,3833):
        d=json.load(urllib.request.urlopen(urllib.request.Request(f"{AC_U}/api/3/campaigns/{c}",headers={"Api-Token":AC_K}),timeout=60))["campaign"]
        st.add(d["status"]); s["send"]+=int(d["send_amt"]); s["op"]+=int(d["uniqueopens"]); s["cl"]+=int(d["uniquelinkclicks"]); s["bo"]+=int(d["hardbounces"])+int(d["softbounces"])
    if s["send"]:
        ent=s["send"]-s["bo"]
        grava("E-MAIL!J23:P23",[["ENVIADO" if st=={"5"} else "ENVIANDO",str(s["send"]),str(ent),f"{ent/s['send']*100:.1f}%".replace(".",","),str(s["op"]),f"{s['op']/max(ent,1)*100:.1f}%".replace(".",","),str(s["cl"])]])
    print(agora,"ok",{k:v for k,v in t.items()},"email",s,flush=True)
while True:
    try: ciclo()
    except Exception as e: print("erro",type(e).__name__,str(e)[:150],flush=True)
    if len(sys.argv)>1 or datetime.datetime.now().hour>=21: break
    time.sleep(120)
