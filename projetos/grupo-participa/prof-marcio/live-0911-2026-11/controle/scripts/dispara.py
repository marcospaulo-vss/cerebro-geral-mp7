# uso: dispara.py <L1|L3|L5|L6|teste> <quantos|tudo>. So contagens em saida; hash do que saiu.
import csv,glob,hashlib,json,os,random,re,sys,time,urllib.request,urllib.error
HERE=os.path.dirname(os.path.abspath(__file__)); L=sys.argv[1]
CFG={"L1":("1 Pré-checkout","det"),"L3":("3 Fluxograma dentro","audio"),"L5":("5 Leads novos","det"),"L6":("6 Leads antigos","det"),"teste":(None,"det")}
pad,tp=CFG[L]
TPL={"det":("mp_live_0911_lead_det_u1","url_arte_det.txt","MP0911_DET"),"audio":("mp_live_0911_lead_audio_u1","url_arte_audio.txt","MP0911_AUDIO_FLUX")}[tp]
IB=os.environ["INFOBIP_BASE_URL"];H={"Authorization":"App "+os.environ["INFOBIP_API_KEY"],"Content-Type":"application/json","Accept":"application/json"}
IMG=open(os.path.join(HERE,TPL[1])).read().strip(); ST=os.path.join(HERE,f"{L.lower()}_enviados.txt"); BULK=f"mp-live-0911-{L.lower()}-20261107"
if L=="teste": alvo=["5521967011203"]; sai=set(); ja=set(); fones=alvo
else:
    f=[x for x in glob.glob(os.path.expanduser('~/Downloads/[[]BF 2026[]] Live de encerramento*.csv')) if pad in __import__('unicodedata').normalize('NFC',x)][0]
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
    ja=set(open(ST).read().split()) if os.path.exists(ST) else set()
    h0=lambda t:hashlib.sha256(t.encode()).hexdigest()[:16]
    resto=[t for t in fones if t not in sai and h0(t) not in ja]; random.Random(11).shuffle(resto)
    alvo=resto if sys.argv[2]=="tudo" else resto[:int(sys.argv[2])]
h=lambda t:hashlib.sha256(t.encode()).hexdigest()[:16]
print(L,json.dumps({"base":len(fones),"sairam":len(set(fones)&sai),"ja_enviados":len(ja),"neste_lote":len(alvo)}),flush=True)
ok=0;erro={}
for i in range(0,len(alvo),200):
    lote=alvo[i:i+200]
    b={"bulkId":BULK,"messages":[{"from":"5521987717946","to":t,"content":{"templateName":TPL[0],"language":"pt_BR","templateData":{"body":{"placeholders":[]},"header":{"type":"IMAGE","mediaUrl":IMG},"buttons":[{"type":"QUICK_REPLY","parameter":TPL[2]},{"type":"QUICK_REPLY","parameter":"MP0911_SAIR"}]}},"callbackData":f"mp-live-0911-{L.lower()}"} for t in lote]}
    r=urllib.request.Request(IB+"/whatsapp/1/message/template",data=json.dumps(b).encode(),headers=H)
    try:
        with urllib.request.urlopen(r,timeout=120) as x: d=json.load(x)
    except urllib.error.HTTPError as e:
        print("PARADO",e.code,re.sub(r'\d{8,}','#',e.read().decode()[:200]),flush=True); break
    with open(ST,"a") as s:
        for m in d.get("messages",[]):
            if m["status"]["groupName"] in ("PENDING","DELIVERED"): ok+=1; s.write(h(m["to"])+"\n")
            else: erro[m["status"]["name"]]=erro.get(m["status"]["name"],0)+1
    time.sleep(0.5)
print(L,json.dumps({"aceitos":ok,"erros":erro,"total_enviados":len(ja)+ok}),flush=True)
