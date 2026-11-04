"""Live 4 do PB. Uso: envia_l4.py <hoje|1hora|aovivo> --teste | --envio <pasta da lista>"""
import csv,json,os,re,socket,sys,time,urllib.request,urllib.error
B=os.environ['INFOBIP_BASE_URL'];K=os.environ['INFOBIP_API_KEY'];B=B if B.startswith('http') else 'https://'+B
H={'Authorization':'App '+K,'Content-Type':'application/json','Accept':'application/json'}
FROM='5521977052976';T=open(os.path.expanduser('~/.config/infobip/teste_1203')).read().strip()
G='https://gist.githubusercontent.com/marcospaulo-vss/e09793edc0d59dcf45f504d949a8b8b7/raw/'
D=os.environ.get('PB_L4_DIR',os.path.dirname(os.path.abspath(__file__)))
CFG={'hoje':{'no-grupo':('pb_2026_11_l4b_hoje_grupo_d','pb_aq_live4_hoje_live_ig.jpg','pb-2026-11-live4-hoje-grupo'),
             'fora-vip':('pb_2026_11_l4c_hoje_vip','pb_aq_live4_hoje_grupo_ig.jpg','pb-2026-11-live4-hoje-vip'),
             'fora-geral':('pb_2026_11_l4c_hoje_geral','pb_aq_live4_hoje_grupo_ig.jpg','pb-2026-11-live4-hoje-geral')},
     '1hora':{'no-grupo':('pb_2026_11_l4b_1hora_grupo_f','pb_aq_live4_1hora_live_ig.jpg','pb-2026-11-live4-1hora-grupo'),
             'fora-vip':('pb_2026_11_l4c_1hora_vip','pb_aq_live4_1hora_grupo_ig.jpg','pb-2026-11-live4-1hora-vip'),
             'fora-geral':('pb_2026_11_l4c_1hora_geral','pb_aq_live4_1hora_grupo_ig.jpg','pb-2026-11-live4-1hora-geral')},
     'aovivo':{'todos':('pb_2026_11_l4b_aovivo_grupo_c','pb_aq_live4_aovivo_live_ig.jpg','pb-2026-11-live4-aovivo-todos')}}
def get(p):
    for t in range(12):
        try: return json.load(urllib.request.urlopen(urllib.request.Request(B+p,headers=H),timeout=60))
        except urllib.error.URLError as e:
            if t==11 or isinstance(e,urllib.error.HTTPError): raise
            time.sleep(15)
def norm(t):
    t=re.sub(r'\D','',str(t or '')).lstrip('0')
    if len(t) in (10,11): t='55'+t
    if len(t)==12 and t.startswith('55') and t[4] in '6789': t=t[:4]+'9'+t[4:]
    return t
def msg(t,n,tpl,arte,b): return {'from':FROM,'to':t,'callbackData':b,'content':{'templateName':tpl,'language':'pt_BR','templateData':{'body':{'placeholders':[n or 'Olá']},'header':{'type':'IMAGE','mediaUrl':G+arte}}}}
def manda(ms,b):
    ok=0;rej={}
    for i in range(0,len(ms),500):
        req=urllib.request.Request(B+'/whatsapp/1/message/template',data=json.dumps({'bulkId':b,'messages':ms[i:i+500]}).encode(),headers=H,method='POST')
        d=None
        for t in range(12):
            try: d=json.load(urllib.request.urlopen(req,timeout=120)); break
            except urllib.error.HTTPError as e: print(b,'ERRO lote',i//500+1,e.code,e.read()[:300],flush=True); break
            except urllib.error.URLError as e:
                # sem DNS ou sem conexão: o pedido não chegou, é seguro tentar de novo
                if isinstance(e.reason,socket.gaierror) or isinstance(e.reason,ConnectionRefusedError):
                    print(b,'sem conexão, nova tentativa',t+1,flush=True); time.sleep(15); continue
                print(b,'ERRO lote (resultado desconhecido)',i//500+1,str(e.reason)[:80],flush=True); break
            except Exception as e: print(b,'ERRO lote (resultado desconhecido)',i//500+1,type(e).__name__,flush=True); break
        if d is None: break
        for m in d.get('messages',[]):
            if m['status']['groupName']=='PENDING': ok+=1
            else: rej[m['status']['name']]=rej.get(m['status']['name'],0)+1
        time.sleep(1)
    print(time.strftime('%H:%M:%S'),b,'aceitos',ok,'rejeitados',rej,flush=True)
    return ok
mom,modo=sys.argv[1:3]; cfg=CFG[mom]
ap={t['name']:(t['status'],t['category']) for t in get(f'/whatsapp/2/senders/{FROM}/templates')['templates']}
for p,(tpl,arte,_) in cfg.items():
    if ap.get(tpl)!=('APPROVED','UTILITY'): sys.exit(f'PARADO: {tpl} está {ap.get(tpl)}')
    for t in range(12):
        try: urllib.request.urlopen(urllib.request.Request(G+arte,method='HEAD'),timeout=20); break
        except urllib.error.URLError as e:
            if t==11 or isinstance(e,urllib.error.HTTPError): raise
            time.sleep(15)
if modo=='--teste':
    for p,(tpl,arte,b) in cfg.items(): manda([msg(T,'Marcos',tpl,arte,'teste-'+b)],'teste-'+b)
    sys.exit()
trava=f'{D}/l4/enviado_{mom}'
if os.path.exists(trava): sys.exit('PARADO: já enviado '+mom)
pasta=sys.argv[3]
L={s:list(csv.DictReader(open(f'{pasta}/{s}.csv',encoding='utf-8'))) for s in ('no-grupo','fora-vip','fora-geral')}
ex=set(json.load(open(f'{D}/l4/extra_sair.json')))
L={s:[r for r in v if norm(r['telefone']) not in ex] for s,v in L.items()}
tot=sum(map(len,L.values()))
if not 14000<=tot<=17500: sys.exit(f'PARADO: total fora do esperado: {tot}')
sal=get('/account/1/balance')['balance']
if sal<tot*0.08+500: sys.exit(f'PARADO: saldo {sal} para {tot}')
print('saldo',round(sal,2),'listas',{s:len(v) for s,v in L.items()},'total',tot,flush=True)
open(trava,'w').write(time.strftime('%H:%M:%S'))
if mom=='aovivo':
    tpl,arte,b=cfg['todos']; todos=[r for v in L.values() for r in v]
    manda([msg(r['telefone'],r['nome'],tpl,arte,b) for r in todos]+[msg(T,'Marcos',tpl,arte,b)],b)
else:
    for s,(tpl,arte,b) in cfg.items():
        manda([msg(r['telefone'],r['nome'],tpl,arte,b) for r in L[s]]+[msg(T,'Marcos',tpl,arte,b)],b)
print('saldo depois',round(get('/account/1/balance')['balance'],2),flush=True)
