# uso: dispara_l2.py <quantos|tudo>. Guarda so hash do que ja saiu, para nunca repetir. Imprime so contagens.
import csv,glob,hashlib,json,os,random,re,sys,time,urllib.request,urllib.error
HERE=os.path.dirname(os.path.abspath(__file__)); ST=os.path.join(HERE,"l2_enviados.txt"); LOG=os.path.join(HERE,"l2_ids.txt")
IB=os.environ["INFOBIP_BASE_URL"];H={"Authorization":"App "+os.environ["INFOBIP_API_KEY"],"Content-Type":"application/json","Accept":"application/json"}
BULK="mp-live-0911-l2-audio-20261107"
IMG="https://gist.githubusercontent.com/marcospaulo-vss/a40ab2e911c81b85947e8f3d81164196/raw/mp_live_0911_ex_audio.jpg"
f=glob.glob(os.path.expanduser('~/Downloads/[[]BF 2026[]] Live de encerramento*2 Compradores*.csv'))[0]
fones=sorted({t for x in csv.DictReader(open(f,encoding='utf-8-sig')) for t in [re.sub(r'\D','',x.get('Telefone','') or '')] if re.fullmatch(r'55\d{10,11}',t)})
def n8n(tid):
    k=open(os.path.expanduser("~/.config/n8n/api_key")).read().strip();s=set();c=None
    while True:
        u=f"https://n8n.grupoparticipa.app.br/api/v1/data-tables/{tid}/rows?limit=250"+(f"&cursor={c}" if c else "")
        r=json.load(urllib.request.urlopen(urllib.request.Request(u,headers={"X-N8N-API-KEY":k}),timeout=60))
        for x in r["data"]:
            n=re.sub(r'\D','',str(x.get("telefone") or ""))
            if n: s.add(n)
        c=r.get("nextCursor")
        if not c: return s
sai=n8n("s5iQzNo8bJifAFe1")|n8n("WBKD4nFRvMeFJ1dC")
h=lambda t:hashlib.sha256(t.encode()).hexdigest()[:16]
ja=set(open(ST).read().split()) if os.path.exists(ST) else set()
resto=[t for t in fones if t not in sai and h(t) not in ja]
random.Random(911).shuffle(resto)
qt=len(resto) if sys.argv[1]=="tudo" else int(sys.argv[1])
alvo=resto[:qt]
print(json.dumps({"base":len(fones),"sairam":len(set(fones)&sai),"ja_enviados":len(ja),"neste_lote":len(alvo)}),flush=True)
ok=0;erro={}
for i in range(0,len(alvo),200):
    lote=alvo[i:i+200]
    b={"bulkId":BULK,"messages":[{"from":"5521987717946","to":t,"content":{"templateName":"mp_live_0911_ex_audio_u1","language":"pt_BR","templateData":{"body":{"placeholders":[]},"header":{"type":"IMAGE","mediaUrl":IMG},"buttons":[{"type":"QUICK_REPLY","parameter":"MP0911_AUDIO"},{"type":"QUICK_REPLY","parameter":"MP0911_SAIR"}]}},"callbackData":"mp-live-0911-l2-audio"} for t in lote]}
    r=urllib.request.Request(IB+"/whatsapp/1/message/template",data=json.dumps(b).encode(),headers=H)
    try:
        with urllib.request.urlopen(r,timeout=120) as x: d=json.load(x)
    except urllib.error.HTTPError as e:
        erro[f"http{e.code}"]=erro.get(f"http{e.code}",0)+len(lote); print("PARADO",e.code,re.sub(r'\d{8,}','#',e.read().decode()[:200]),flush=True); break
    with open(ST,"a") as s, open(LOG,"a") as l:
        for m in d.get("messages",[]):
            g=m["status"]["groupName"]
            if g in ("PENDING","DELIVERED"):
                ok+=1; s.write(h(m["to"])+"\n"); l.write(m["messageId"]+"\n")
            else: erro[m["status"]["name"]]=erro.get(m["status"]["name"],0)+1
    time.sleep(0.5)
print(json.dumps({"aceitos":ok,"erros":erro,"total_enviados":len(ja)+ok}))
