"""Prévias das peças (como a pessoa recebe): WhatsApp da API, grupo, SMS, ligação e e-mail aberto. Uso: <python com playwright> previas.py <saida>
Sai <id>.jpg (ou <id>-1, -2... se for mais alta que a página do documento) e previas.json com o tamanho em pontos."""
import os, sys, json, re, html
sys.dont_write_bytecode=True; D=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[D,D+'/../../painel',D+'/live1']
import jornada as J, disparos_email as X, aquecimento as A, monta_fluxo as MF, importlib.util as u
s=u.spec_from_file_location('live1',D+'/live1/pecas.py'); L1=u.module_from_spec(s); s.loader.exec_module(L1)
GI='https://gist.githubusercontent.com/marcospaulo-vss/3312c56862fb4a2408f438a48d522eb0/raw/'
IMG=lambda n: 'file://'+next((p for p in (f'{D}/../../copy/{d}/imagens/{n}.jpg' for d in ('aquecimento','live-1','api','grupo')) if os.path.exists(p)),'') if n else ''
e=lambda t: html.escape(str(t),quote=False)
wpp=lambda t: re.sub(r'(https?://\S+|\[LINK[^\]]*\])',r'<span class=lk>\1</span>',re.sub(r'\*([^*\n]+)\*',r'<b>\1</b>',e(t))).replace('\n','<br>')
CSS="""*{box-sizing:border-box;margin:0;padding:0}body{background:#fff;font-family:-apple-system,'Helvetica Neue',Arial,sans-serif}#t{width:430px;background:#efeae2;overflow:hidden}.ba{display:flex;align-items:center;gap:11px;background:#075e54;color:#fff;padding:13px 14px}.av{width:40px;height:40px;border-radius:50%;background:#EF7D00;display:flex;align-items:center;justify-content:center;font-weight:700;overflow:hidden}.av img{width:100%}.no{font-weight:600;font-size:15.5px;line-height:1.2}.su{font-size:12px;opacity:.85;margin-top:2px}.ch{padding:14px 12px 18px;background:#efeae2 radial-gradient(#e2dccf 1px,transparent 1px) 0 0/18px 18px}.di{margin:0 auto 10px;width:max-content;background:#e1f2fb;color:#54656f;font-size:12px;padding:4px 10px;border-radius:8px}.ms{background:#fff;border-radius:0 10px 10px 10px;max-width:372px;padding:4px;box-shadow:0 1px .5px rgba(0,0,0,.13)}.ms img{width:100%;display:block;border-radius:7px}.tx{padding:7px 8px 2px;font-size:14.5px;line-height:1.4;color:#111b21}.ro{padding:3px 8px;font-size:12.5px;color:#8696a0}.ho{text-align:right;font-size:11px;color:#8696a0;padding:0 8px 3px}.bt{max-width:372px;margin-top:3px;background:#fff;border-radius:8px;text-align:center;color:#027eb5;font-size:14.5px;padding:11px;box-shadow:0 1px .5px rgba(0,0,0,.13)}.qu{font-size:13px;font-weight:600;color:#c2410c;padding:4px 8px 2px}.lk{color:#027eb5}.va{color:#9aa5ab;font-style:italic}.de{background:#fff;padding:16px;border-radius:10px;font-size:14px;line-height:1.45;color:#111b21}.de h4{font-size:12px;color:#008069;margin:0 0 8px;font-weight:600}.sm{background:#fff;padding:16px}.sb{background:#e9e9eb;border-radius:18px;padding:11px 15px;font-size:15px;line-height:1.4;max-width:330px;color:#111}.li{background:linear-gradient(180deg,#1f2c34,#0b141a);color:#fff;text-align:center;padding:34px 20px}.li b{display:block;font-size:21px;margin:14px 0 4px}.li .on{display:flex;gap:4px;justify-content:center;align-items:center;margin:24px 0 8px}.li i{width:4px;border-radius:3px;background:#EF7D00;display:block}"""
FOTO=IMG('sem_07_foto_grupo_b')
def bar(n,s,f=''): return f'<div class=ba><div class=av>{"<img src="+chr(34)+f+chr(34)+">" if f else "E"}</div><div><div class=no>{e(n)}</div><div class=su>{e(s)}</div></div></div>'
def api(p): return bar('Dra. Elaine Montenegro','Conta comercial')+'<div class=ch><div class=di>HOJE</div><div class=ms>'+(f'<img src="{p["img"]}">' if p.get('img') else '')+f'<div class=tx>{p["corpo"]}</div>'+(f'<div class=ro>{e(p["rod"])}</div>' if p.get('rod') else '')+f'<div class=ho>{p.get("hora","")}</div></div>'+''.join(f'<div class=bt>{"↗" if t=="url" else "↩"} {e(b)}</div>' for b,t in p.get('bot',[]))+'</div>'
def grupo(p): return bar('Seminário de Estruturação Patrimonial - Dra Elaine Montenegro #1','Só administradores enviam mensagens',FOTO)+'<div class=ch><div class=di>HOJE</div><div class=ms><div class=qu>~ Dra. Elaine Montenegro</div>'+(f'<img src="{p["img"]}">' if p.get('img') else '')+f'<div class=tx>{p["corpo"]}</div><div class=ho>{p.get("hora","")}</div></div></div>'
def desc(p): return bar('Seminário de Estruturação Patrimonial - Dra Elaine Montenegro #1','Dados do grupo',FOTO)+f'<div class=ch><div class=de><h4>Descrição</h4>{p["corpo"]}</div></div>'
def sms(p): return f'<div class=sm><div class=sb>{p["corpo"]}</div></div>'
def lig(p): return f'<div class=li><div style="font-size:13px;opacity:.7">Ligação recebida</div><b>Dra. Elaine Montenegro</b><div style="font-size:13px;opacity:.8">áudio de 25 a 40 segundos</div><div class=on>'+''.join(f'<i style="height:{h}px"></i>' for h in (10,22,34,18,40,28,46,30,20,38,26,14,32,20,10))+f'</div><div style="font-size:14px;line-height:1.5;margin-top:14px">{p["corpo"]}</div></div>'
def mail(p):
    F="font-family:Arial,Helvetica,sans-serif;"; c=re.search(r'<body[^>]*>(.*)</body>',p['html'],re.S)[1].replace('%FIRSTNAME%','Maria').replace('%SENDER-INFO-SINGLELINE%','Elaine Montenegro · apoio@advmais.com').replace('%UNSUBSCRIBELINK%','#')
    return f'<div style="padding:18px 22px;border-bottom:1px solid #e5e5e5;{F}"><div style="font-size:19px;font-weight:700;color:#202124;margin-bottom:11px">{e(p["ass"].replace("%FIRSTNAME%","Maria"))}</div><div style="display:flex;gap:10px;align-items:center"><div style="width:38px;height:38px;border-radius:50%;background:#EF7D00;color:#fff;display:flex;align-items:center;justify-content:center;font-weight:700">E</div><div><div style="font-size:14px;color:#202124"><b>Elaine Montenegro</b> &lt;apoio@advmais.com&gt;</div><div style="font-size:12px;color:#5f6368">para mim{" · "+p["hora"] if p.get("hora") else ""}</div></div></div><div style="margin-top:10px;font-size:12.5px;color:#5f6368">Prévia na caixa de entrada: {e(p["pre"])}</div></div>{c}'
VZ='<span class=va>A copy entra aqui.</span>'
P={}
for x in J.E: P['email-'+x[0]]=('mail',{'html':J.corpo(x),'ass':x[5],'pre':x[6]})
P['email-00']=('mail',{'html':open(D+'/../../copy/email/html/confirmacao_v3.html').read(),'ass':'Sua vaga está confirmada, %FIRSTNAME% (falta 1 passo)','pre':'Os links do Seminário saem só no grupo oficial. Entre agora para não perder.'})
for k,v in X.P.items(): P[k]=('mail',{'html':X.corpo(k),'ass':v[4],'pre':v[5],'hora':v[2]})
for k,i in (('email-17','E002'),('email-18','E031'),('email-19','E032')): P[i]=('mail',{'html':L1.corpo(k),'ass':L1.EMAIL[k][1],'pre':L1.EMAIL[k][2]})
for k,i,im in (('api-15','A015','hoje'),('api-16','A016','1hora'),('api-17','A017','comecou')): P[i]=('api',{'corpo':wpp(L1.API[k][1]),'img':IMG('sem_07_live1_'+im),'rod':A.ROD,'bot':A.BT})
for k,v in A.API.items(): P['API-'+k]=('api',{'corpo':wpp(v[4]),'img':IMG(v[3]),'rod':A.ROD,'bot':v[5],'hora':v[1]})
for k,v in A.G.items(): P['G-'+k]=('grupo',{'corpo':wpp(v[4]),'img':IMG(v[3]),'hora':v[1]})
for k,v in MF.API.items(): P[k]=('api',{'corpo':wpp(v['txt']),'img':IMG(v['img'].split('/')[-1][:-4]) if v.get('img') else '','rod':v.get('rod'),'bot':[(b[1],'reply') for b in v['bot']]})
t=open(D+'/../../copy/grupo/grupo.md').read().split('## Descrição')[1]; P['grupo-00']=('desc',{'corpo':wpp('\n'.join(l[2:] if l.startswith('> ') else '' for l in t.strip().split('\n') if l.startswith('>')))})
P['vazio-api']=('api',{'corpo':VZ,'rod':A.ROD,'bot':[('Botão','url'),('Sair','reply')]}); P['vazio-grupo']=('grupo',{'corpo':VZ}); P['vazio-sms']=('sms',{'corpo':VZ}); P['vazio-lig']=('lig',{'corpo':'A copy entra aqui.'})
def main(O):
    from playwright.sync_api import sync_playwright
    os.makedirs(O,exist_ok=True); R={}
    with sync_playwright() as p:
        b=p.chromium.launch(executable_path='/Users/admcsm/Library/Caches/ms-playwright/chromium_headless_shell-1248/chrome-headless-shell-mac-arm64/chrome-headless-shell'); pg=b.new_page(viewport={'width':640,'height':900},device_scale_factor=2)
        for k,(t,d) in P.items():
            w=640 if t=='mail' else 430; pt=430 if t=='mail' else 280; lim=int(640*w/pt)
            f=f'{O}/{k}.html'; open(f,'w').write(f'<!doctype html><meta charset=utf-8><style>{CSS}</style><body><div id=t style="width:{w}px{";background:#fff" if t in("mail","sms") else ""}">{globals()[t](d)}</div>'); pg.goto('file://'+f); pg.wait_for_load_state('networkidle'); pg.wait_for_timeout(150)
            h=pg.evaluate("Math.ceil(document.getElementById('t').getBoundingClientRect().height)"); cor=sorted(set(pg.evaluate("(()=>{var B=[...document.querySelectorAll('#t p,#t table,#t .ms,#t .bt')].map(x=>x.getBoundingClientRect()).filter(r=>r.height<420);return B.map(r=>Math.ceil(r.bottom+5)).filter(c=>!B.some(q=>q.top<c-1&&q.bottom>c+1))})()")+[h])); pt=round(pt*lim/h) if lim<h<=1.35*lim else pt; lim=h if lim<h<=1.35*lim else lim; y=0; R[k]=[]; n=0
            while y<h:
                f2=h if h-y<=lim else max([c for c in cor if y+120<c<=y+lim] or [y+lim]); n+=1; nome=k+(f'-{n}' if n>1 or f2<h else '')
                pg.screenshot(path=f'{O}/{nome}.jpg',type='jpeg',quality=84,full_page=True,clip={'x':0,'y':y,'width':w,'height':f2-y}); R[k].append([nome,pt,round((f2-y)*pt/w)]); y=f2
            os.remove(f)
    json.dump(R,open(O+'/previas.json','w'),indent=0); print(len(R),'peças',sum(len(v) for v in R.values()),'imagens')
if __name__=='__main__': main(os.path.abspath(sys.argv[1]))
