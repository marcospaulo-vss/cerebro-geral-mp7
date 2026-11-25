"""Capas dos e-mails do Seminário (logo oficial e imagem da Dra. Elaine, nada do Patrimônio Brasil). 6 composições e 4 fotos que se revezam.
Uso: <python com playwright> capas_email.py <saida> [códigos]. Sobe no gist do evento como capa_<código>.jpg; visual.pagina(cod=...) usa."""
import os, sys
D=os.path.dirname(os.path.abspath(__file__)); R=D+'/../../../referencias/fotos/'; M=D+'/../../painel/marca/'
# código: (chamada curta em cima, título com <b>, composição 1 a 6, foto)
E1,E2,E3,ES,SA='elaine_estudio_sorriso_1','elaine_estudio_sorriso_2','elaine_estudio_sorriso_3','elaine_escritorio_escuro','elaine_sala_blazer_azul'
C={
'email-00':('Inscrição confirmada','Que bom ter<br><b>você comigo</b>',5,E3),
'email-01':('Um caso real','A história<br><b>do Rafael</b>',2,ES),
'email-02':('A fila da lei','Para quem iria<br><b>a sua casa?</b>',1,E1),
'email-03':('O dia seguinte','"A conta está<br><b>bloqueada"</b>',3,E2),
'email-04':('Três perguntas','Responda com<br><b>sinceridade</b>',5,E2),
'email-05':('Conta conjunta','Já está resolvido?<br><b>Nem sempre.</b>',4,E1),
'email-06':('Testamento, doação, seguro','"Isso eu<br><b>já resolvi"</b>',1,E3),
'email-07':('Um engano caro','"Isso é coisa<br><b>de rico"</b>',2,ES),
'email-08':('Reforma e herança','A conta chega<br><b>para o seu filho</b>',6,E2),
'email-09':('Três grupos','Em qual deles está<br><b>a sua família?</b>',5,E1),
'email-10':('A promessa','E o Natal<br><b>da família acabou</b>',3,E1),
'email-11':('A regra do dia','Um dia eu resolvo.<br><b>Que dia?</b>',1,E2),
'email-12':('O nosso caminho','Da primeira live<br><b>até o dia 9</b>',6,E3),
'email-13':('A hora certa','A porta<br><b>que fecha</b>',2,ES),
'email-14':('Prazer','Eu sou a Dra.<br><b>Elaine Montenegro</b>',4,E3),
'email-15':('Papel e caneta','O número da<br><b>sua família</b>',5,E2),
'email-16':('7, 8 e 9 de dezembro','Lembra por que<br><b>você se inscreveu?</b>',3,E3),
'email-18':('Hoje, às 19h30','Falta<br><b>1 hora</b>',4,E3),
'email-19':('A live começou','A lei não conversa.<br><b>A lei aplica.</b>',2,ES),
'E003':('Vídeo novo','"A conta está<br><b>bloqueada"</b>',6,E1),
'E004':('Hoje, às 19h30','A conta chega<br><b>para o seu filho</b>',1,E2),
'E033':('Live 2','Falta 1 hora.<br><b>Papel e caneta.</b>',5,E3),
'E034':('A live começou','"Depois eu vejo"<br><b>custa caro</b>',4,E1),
'E005':('Vídeo novo','Nem tempo<br><b>de chorar</b>',2,ES),
'E006':('Hoje, às 19h30','"Isso eu já<br><b>resolvi." Será?</b>',6,E3),
'E035':('Live 3','Falta 1 hora.<br><b>Falta uma peça?</b>',1,E1),
'E036':('A live começou','São peças soltas.<br><b>Falta montar.</b>',5,E2),
'E007':('Vídeo novo','A conversa que<br><b>ninguém puxa</b>',3,E2),
'E008':('Faltam 5 dias','Quantos sinais<br><b>você tem?</b>',4,E2),
'E009':('Faltam 4 dias','Não assista<br><b>sozinho</b>',3,E1),
'E010':('Faltam 3 dias','Quanto tempo<br><b>sem o seu dinheiro?</b>',1,E3),
'E011':('Faltam 2 dias','2027 está<br><b>logo ali</b>',2,ES),
'E012':('É amanhã','Separe<br><b>papel e caneta</b>',5,E1),
'E013':('É hoje, às 19h30','A sua família<br><b>precisa disso?</b>',1,E2),
'E014':('Primeira noite','Falta<br><b>1 hora</b>',6,E1),
'E015':('A primeira noite','Começou.<br><b>Entre agora.</b>',4,E3),
'E016':('É hoje, às 19h30','Eu perco<br><b>o controle?</b>',3,E3),
'E017':('Segunda noite','O mesmo pai,<br><b>dois finais</b>',2,ES),
'E018':('A segunda noite','Começou.<br><b>Entre agora.</b>',5,E3),
'E019':('É hoje, às 19h30','A ferramenta<br><b>ganha nome</b>',6,E2),
'E020':('Terceira noite','Falta 1 hora<br><b>para a mais importante</b>',1,E1),
'E021':('A última noite','Começou.<br><b>Entre agora.</b>',2,ES),
'E022':('Sessão de Viabilidade','Como a sua<br><b>família começa</b>',5,E1),
}
F=''.join(f"@font-face{{font-family:Neu;font-weight:{w};src:url(file://{M}neuetra-{w}.woff2)}}" for w in (400,500,600,700))
CSS=F+"""*{box-sizing:border-box;margin:0}body{width:1200px;height:560px;overflow:hidden;font-family:Neu,Arial;position:relative}.a{position:absolute}.k{font-weight:600;font-size:30px;margin-bottom:20px}.k:before{content:'';display:block;width:64px;height:7px;background:#ff7400;border-radius:9px;margin-bottom:22px}h1{font-weight:700;font-size:82px;line-height:1.02;letter-spacing:-.02em}h1 b{font-weight:700}"""
cut=lambda f: f'file://{R}recortes/{f}.png'
jpg=lambda f: f'file://{R}{f}.jpg'
def html(c):
    k,t,n,f=C[c]; t=t.replace('"','“',1).replace('"','”'); tx=lambda st,cor,dest: f'<div class=a style="{st}"><div class=k style="color:{dest}">{k}</div><h1 style="color:{cor}">{t.replace("<b>",f"<b style=color:{dest}>")}</h1></div>'
    if n==1: b=f'<div class=a style="inset:0;background:radial-gradient(60% 120% at 78% 45%,#6b3413 0,#2a1a10 48%,#141b22 100%)"></div><div class=a style="right:70px;top:34px;width:500px;height:500px;border-radius:50%;border:8px solid #ff7400"></div><img class=a src="{cut(f)}" style="right:20px;top:18px;width:600px">'+tx('left:64px;top:132px;width:640px','#f1f1f0','#ff7400').replace('<h1 style="','<h1 style="font-size:74px;')
    if n==2: b=f'<img class=a src="{jpg(f)}" style="right:-40px;top:-150px;width:860px"><div class=a style="inset:0;background:linear-gradient(90deg,#141b22 34%,rgba(20,27,34,.82) 50%,rgba(20,27,34,0) 74%)"></div>'+tx('left:64px;top:132px;width:660px','#f1f1f0','#ff7400')
    if n==3: b=f'<div class=a style="inset:0;background:#4a464d"></div><img class=a src="{jpg(f)}" style="right:-20px;top:-60px;width:640px"><div class=a style="left:0;top:0;bottom:0;width:660px;background:#ff7400;clip-path:polygon(0 0,100% 0,86% 100%,0 100%)"></div>'+tx('left:64px;top:132px;width:560px','#ffffff','#2a1200').replace('background:#ff7400;border-radius','background:#2a1200;border-radius')
    if n==4: b=f'<div class=a style="inset:0;background:linear-gradient(120deg,#ff9238 0,#ff7400 52%,#d95f00 100%)"></div><div class=a style="left:40px;top:60px;width:560px;height:560px;border-radius:50%;background:rgba(97,44,0,.28)"></div><img class=a src="{cut(f)}" style="left:10px;top:24px;width:600px">'+tx('left:636px;top:132px;width:550px','#ffffff','#2a1200')
    if n==5: b=f'<div class=a style="inset:0;background:#f1f1f0"></div><div class=a style="right:0;top:0;bottom:0;width:470px;background:linear-gradient(180deg,#ff8c2b,#ff7400);border-radius:280px 0 0 0"></div><img class=a src="{cut(f)}" style="right:-50px;top:26px;width:590px">'+tx('left:64px;top:132px;width:640px','#141b22','#e06200')
    if n==6: b=f'<div class=a style="inset:0;background:#141b22"></div><div class=a style="left:0;top:0;bottom:0;width:430px;background:#612c00"></div><div class=a style="left:70px;top:80px;width:400px;height:400px;border-radius:50%;background:#ff7400"></div><div class=a style="left:70px;top:20px;width:400px;height:460px;border-radius:0 0 200px 200px;overflow:hidden"><img class=a src="{cut(f)}" style="left:-60px;top:20px;width:520px"></div>'+tx('left:540px;top:132px;width:630px','#f1f1f0','#ff7400')
    return f'<!doctype html><meta charset=utf-8><style>{CSS}{".k:before{background:#2a1200}" if n in (3,4) else ""}</style>{b}'
def main(O,so=()):
    from playwright.sync_api import sync_playwright
    os.makedirs(O,exist_ok=True)
    with sync_playwright() as p:
        b=p.chromium.launch(executable_path='/Users/admcsm/Library/Caches/ms-playwright/chromium_headless_shell-1248/chrome-headless-shell-mac-arm64/chrome-headless-shell'); pg=b.new_page(viewport={'width':1200,'height':560})
        for c in C:
            if so and c not in so: continue
            f=f'{O}/{c}.html'; open(f,'w').write(html(c)); pg.goto('file://'+f); pg.wait_for_load_state('networkidle'); pg.evaluate('document.fonts.ready'); pg.wait_for_timeout(200); pg.screenshot(path=f'{O}/capa_{c}.jpg',type='jpeg',quality=80); os.remove(f)
        s=open(M+'sem-horizontal.svg').read().replace('#f0f0ef','#141b22'); pg.set_viewport_size({'width':560,'height':174}); pg.set_content(f'<body style="margin:0;background:transparent"><div style="width:560px">{s.replace("width=",chr(119)+"idth=",1)}</div><style>svg{{width:560px;height:174px}}</style>'); pg.screenshot(path=f'{O}/sem_07_logo_oficial.png',omit_background=True)
if __name__=='__main__': main(os.path.abspath(sys.argv[1]),sys.argv[2:])
