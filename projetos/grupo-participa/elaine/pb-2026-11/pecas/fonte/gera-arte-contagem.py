import os,subprocess
D=os.path.dirname(os.path.abspath(__file__))
chrome='/Applications/Google Chrome.app/Contents/MacOS/Google Chrome'
for n,cima,baixo in ((4,'FALTAM','DIAS'),(3,'FALTAM','DIAS'),(2,'FALTAM','DIAS'),(1,'FALTA','DIA')):
    h=f'''<!doctype html><html><head><meta charset="utf-8"><link href="https://fonts.googleapis.com/css2?family=Archivo:wdth,wght@100..125,400..900&family=Inter:wght@400;500;600&display=swap" rel="stylesheet"><style>
*{{margin:0;padding:0;box-sizing:border-box}}html,body{{width:1080px;height:1350px;overflow:hidden;background:#171717;color:#fff;font-family:Archivo,sans-serif;position:relative}}
.bg{{position:absolute;inset:0;background:radial-gradient(ellipse 70% 55% at 50% 45%,#1f1f1f,#151515 80%)}}
.logo{{position:absolute;left:50%;margin-left:-215px;top:92px;width:430px;height:95px;background:url(thumb.png) -83px -76px/2048px 1152px no-repeat;mix-blend-mode:lighten;-webkit-mask:linear-gradient(90deg,transparent,#000 5%,#000 95%,transparent)}}
.c{{position:absolute;left:0;right:0;text-align:center}}
.sub{{top:208px;font-size:26px;font-weight:700;letter-spacing:.17em;color:#BDBDBD;font-stretch:100%}}.sub b{{color:#E8832A;font-weight:700}}
.cima{{top:358px;font-size:82px;font-weight:900;font-stretch:125%;letter-spacing:-.045em;line-height:1}}
.n{{top:432px;font-size:372px;font-weight:900;font-stretch:125%;color:#E8832A;line-height:1;letter-spacing:-.04em}}
.baixo{{top:790px;font-size:100px;font-weight:900;font-stretch:125%;letter-spacing:-.045em;line-height:1}}
.fr{{top:990px;font-family:Inter,sans-serif;font-size:36px;line-height:1.28;color:#D8D8D8;letter-spacing:-.02em;font-weight:500}}.fr b{{color:#E8832A;font-weight:600}}
.sem{{top:1120px;font-size:27px;font-weight:700;letter-spacing:.15em;font-stretch:100%}}.dt{{top:1158px;font-size:25px;font-weight:500;letter-spacing:.16em;color:#BDBDBD;font-stretch:100%}}
.pill{{top:1228px}}.pill span{{display:inline-flex;align-items:center;gap:16px;border:2px solid rgba(255,255,255,.62);border-radius:18px;padding:17px 30px;font-size:27px;font-weight:900;font-stretch:125%;letter-spacing:-.04em}}
.yt{{display:inline-block;width:40px;height:28px;background:#E53935;border-radius:7px;position:relative}}.yt:after{{content:"";position:absolute;left:15px;top:7px;border-left:12px solid #fff;border-top:7px solid transparent;border-bottom:7px solid transparent}}
</style></head><body><div class="bg"></div><div class="logo"></div>
<div class="c sub">CONVITE ESPECIAL <b>·</b> SEMINÁRIO GRATUITO</div><div class="c cima">{cima}</div><div class="c n">{n}</div><div class="c baixo">{baixo}</div>
<div class="c fr">Os <b>20 maiores escritórios</b> de planejamento patrimonial<br>do Brasil, ao vivo e de graça.</div>
<div class="c sem">SEMINÁRIO PATRIMÔNIO BRASIL</div><div class="c dt">09, 10 E 11/11 <b style="color:#E8832A">·</b> 19H30</div>
<div class="c pill"><span><i class="yt"></i>AO VIVO NO YOUTUBE</span></div></body></html>'''
    f=f'{D}/pb_cont_{n}_ig.html';open(f,'w').write(h);x=f'{D}/pb_cont_{n}_ig@2x.png'
    subprocess.run([chrome,'--headless=new','--disable-gpu','--hide-scrollbars','--window-size=1080,1350','--force-device-scale-factor=2','--virtual-time-budget=12000','--screenshot='+x,'file://'+f],capture_output=True)
    subprocess.run(['sips','-s','format','jpeg','-s','formatOptions','88','-z','1350','1080',x,'--out',f'{D}/pb_cont_{n}_ig.jpg'],capture_output=True)
    print(n,os.path.getsize(f'{D}/pb_cont_{n}_ig.jpg'))
