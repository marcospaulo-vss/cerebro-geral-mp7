"""Lista da Live 4: aba Leads (só leitura), tira quem pediu para sair. Uso: python3 lista_l4.py <pasta>"""
import csv,json,os,re,subprocess,sys,time,urllib.request,collections
out=sys.argv[1]; os.makedirs(out,exist_ok=True)
ID='1UZQgSd1rd--uaaE_kyqvCoysKi5nAqfJOIpAq2uNRK0'; PL='/Users/admcsm/orca/cerebro-geral-mp7/automacao/planilha-local/planilha.py'
env=dict(os.environ,PLANILHA_PONTE=os.path.expanduser('~/.config/planilha/ponte.bak'))
def ler(r):
    for t in range(10):
        try:
            o=subprocess.run(['python3',PL,'ler',ID,r],capture_output=True,text=True,env=env,timeout=120)
            if o.returncode==0: return json.loads(o.stdout)['r']
        except Exception: pass
        time.sleep(10)
    raise SystemExit('falha ao ler '+r)
hdr=ler('Leads!A1:AT1')[0]
ix={h:hdr.index(h) for h in ('Nome','Telefone','Telefone normalizado','No grupo','Campanha esperada')}
linhas=[];i=2
while True:
    b=ler(f'Leads!A{i}:AT{i+3999}')
    b=[r for r in b if any(str(c).strip() for c in r)]
    if not b: break
    linhas+=b; i+=4000
    if len(b)<3000: break
def norm(t):
    t=re.sub(r'\D','',str(t or '')).lstrip('0')
    if len(t) in (10,11): t='55'+t
    if len(t)==12 and t.startswith('55') and t[4] in '6789': t=t[:4]+'9'+t[4:]
    return t if (len(t)==13 and t.startswith('55') and t[4]=='9') else None
ORD={'no-grupo':0,'fora-vip':1,'fora-geral':2}
f={};inval=0;camp=collections.Counter();ng=collections.Counter()
for r in linhas:
    g=lambda k:(r[ix[k]] if ix[k]<len(r) else '')
    camp[g('Campanha esperada')]+=1; ng[g('No grupo')]+=1
    s='no-grupo' if g('No grupo')=='Sim' else ('fora-vip' if g('Campanha esperada')=='MQL' else 'fora-geral')
    t=norm(g('Telefone normalizado') or g('Telefone'))
    if not t: inval+=1; continue
    n=(str(g('Nome')).strip().split(' ')[0] or '').title()
    n=re.sub(r'[^\wÀ-ÿ\'-]','',n)[:30]
    if t not in f or ORD[s]<ORD[f[t][0]]: f[t]=(s,n)
nk=open(os.path.expanduser('~/.config/n8n/api_key')).read().strip()
sair,cur=set(),None
while True:
    u='https://n8n.grupoparticipa.app.br/api/v1/data-tables/WBKD4nFRvMeFJ1dC/rows?limit=250'+(f'&cursor={cur}' if cur else '')
    for t in range(10):
        try: d=json.load(urllib.request.urlopen(urllib.request.Request(u,headers={'X-N8N-API-KEY':nk}),timeout=60));break
        except Exception:
            if t==9: raise
            time.sleep(10)
    sair|={norm(x.get('telefone')) for x in d['data']}-{None}
    cur=d.get('nextCursor')
    if not cur: break
res={'linhas':len(linhas),'invalidos':inval,'unicos':len(f),'sairam_tabela':len(sair),'campanha':dict(camp),'no_grupo_col':dict(ng)}
sem=0
for s in ORD:
    a=sorted((t,n) for t,(ss,n) in f.items() if ss==s and t not in sair)
    sem+=sum(1 for _,n in a if not n)
    with open(f'{out}/{s}.csv','w',newline='',encoding='utf-8') as fh:
        w=csv.writer(fh);w.writerow(['telefone','nome']);w.writerows(a)
    res[s]=len(a); res[s+'_tirados_sair']=sum(1 for t,(ss,_) in f.items() if ss==s and t in sair)
res['sem_nome']=sem; res['total_envio']=sum(res[s] for s in ORD)
json.dump(res,open(f'{out}/resumo.json','w'))
print(json.dumps(res,ensure_ascii=False))
