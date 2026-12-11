# uso: dispara_seg1819.py <L1..L6> <quantos|tudo> <18|19>. Só contagens na saída; hash do que saiu.
import csv,glob,hashlib,json,os,random,re,sys,time,urllib.request,urllib.error,unicodedata
HERE=os.path.dirname(os.path.abspath(__file__)); L=sys.argv[1]; MO=sys.argv[3]; TPLN=f"mp_live_0911_seg{MO}_u1"
PAD={"L1":"1 Pré-checkout","L2":"2 Compradores","L3":"3 Fluxograma dentro","L4":"4 Fluxograma fora","L5":"5 Leads novos","L6":"6 Leads antigos"}[L]
IB=os.environ["INFOBIP_BASE_URL"];H={"Authorization":"App "+os.environ["INFOBIP_API_KEY"],"Content-Type":"application/json","Accept":"application/json"}
IMG=f"https://gist.githubusercontent.com/marcospaulo-vss/a40ab2e911c81b85947e8f3d81164196/raw/93970794fac07cc49815e1f7fc9d2feffb88086e/mp_live_0911_seg_{MO}h.jpg"
CODE={"L1":"pc","L2":"comp","L3":"fdg","L4":"ffg","L5":"ln","L6":"la"}[L]
ST=os.path.join(HERE,f"seg{MO}_{L.lower()}_enviados.txt"); BULK=f"mp-live-0911-{L.lower()}-seg{MO}-20261109"
h=lambda t:hashlib.sha256(t.encode()).hexdigest()[:16]
f=[x for x in glob.glob(os.path.expanduser('~/Downloads/[[]BF 2026[]] Live de encerramento*.csv')) if PAD in unicodedata.normalize('NFC',x)][0]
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
blk=set(open(os.path.join(HERE,"bloqueados_h.txt")).read().split())
ja=set(open(ST).read().split()) if os.path.exists(ST) else set()
resto=[t for t in fones if t not in sai and h(t) not in blk and h(t) not in ja]; random.Random(8).shuffle(resto)
alvo=resto if sys.argv[2]=="tudo" else resto[:int(sys.argv[2])]
print(L,TPLN,json.dumps({"base":len(fones),"sairam":len(set(fones)&sai),"bloqueados":sum(1 for t in fones if h(t) in blk),"ja_enviados":len(ja),"neste_lote":len(alvo)}),flush=True)
ok=0;erro={}
for i in range(0,len(alvo),200):
    lote=alvo[i:i+200]
    b={"bulkId":BULK,"messages":[{"from":"5521987717946","to":t,"content":{"templateName":TPLN,"language":"pt_BR","templateData":{"body":{"placeholders":[]},"header":{"type":"IMAGE","mediaUrl":IMG},"buttons":[{"type":"QUICK_REPLY","parameter":f"MP0911_SEG{MO}_{CODE}"},{"type":"QUICK_REPLY","parameter":"MP0911_SAIR"}]}},"callbackData":f"mp-live-0911-{L.lower()}-seg{MO}"} for t in lote]}
    d=None
    for tent in range(3):
        try:
            with urllib.request.urlopen(urllib.request.Request(IB+"/whatsapp/1/message/template",data=json.dumps(b).encode(),headers=H),timeout=120) as x: d=json.load(x); break
        except urllib.error.HTTPError as e:
            print("ERRO",e.code,"lote",i,"tentativa",tent+1,re.sub(r'\d{8,}','#',e.read().decode()[:150]),flush=True); time.sleep(5)
    if d is None:
        with open(ST,"a") as s:
            for t0 in lote: s.write(h(t0)+"\n")
        erro["LOTE_PERDIDO_500"]=erro.get("LOTE_PERDIDO_500",0)+len(lote); continue
    with open(ST,"a") as s:
        for t0,m in zip(lote,d.get("messages",[])):
            if m["status"]["groupName"] in ("PENDING","DELIVERED"): ok+=1; s.write(h(t0)+"\n")
            else: erro[m["status"]["name"]]=erro.get(m["status"]["name"],0)+1; s.write(h(t0)+"\n")
    time.sleep(0.5)
print(L,json.dumps({"aceitos":ok,"erros":erro,"total_enviados":len(ja)+ok}),flush=True)
