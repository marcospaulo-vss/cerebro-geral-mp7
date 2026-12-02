"""tipo: script
atualizado: 2026-12-02
Artes do Meteórico HT34 · onda 1 · mensagem 1 (grupos). Gera um HTML por público e renderiza no Chrome (1080x1350).
Uso, desta pasta: python3 -I gera.py <pasta-de-saída>"""
import os, subprocess, sys
OUT = sys.argv[1]; os.makedirs(OUT, exist_ok=True)
CHROME = '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome'
V = {  # id: (etiqueta, título, contatos)
 'contadores': ('PARA CONTADORES', 'Quantos clientes da sua carteira têm <b>imóvel no CPF</b>?', [('Ricardo','cliente da contabilidade','3 imóveis'),('Fernanda','empresa + apartamento','2 imóveis'),('Seu Antônio','aposentado','4 imóveis')]),
 'advogados':  ('PARA ADVOGADOS', 'Quantas pessoas da sua lista têm <b>imóvel no CPF</b>?', [('Dr. Paulo','colega de faculdade','2 imóveis'),('Cláudia','ex-cliente do inventário','3 imóveis'),('Tio Jorge','família','5 imóveis')]),
 'alunos':     ('PARA QUEM JÁ ESTEVE COMIGO', 'Quantos contatos seus têm <b>imóvel no CPF</b>?', [('Marcos','cliente antigo','2 imóveis'),('Dona Célia','vizinha','3 imóveis'),('Rafael','empresário','4 imóveis')]),
 'geral':      ('VÍDEO NOVO DO PROF. MARCIO', 'Você conhece alguém com <b>imóvel no CPF</b>?', [('Carlos','cliente','2 imóveis'),('Tia Lúcia','família','3 imóveis'),('Roberto','amigo','4 imóveis')]),
}
CSS = """*{margin:0;padding:0;box-sizing:border-box}
body{width:1080px;height:1350px;font-family:Montserrat,sans-serif;color:#f4efe6;overflow:hidden;position:relative;
background:radial-gradient(circle at 85% 8%,#8a4a14 0%,#3a2212 28%,#141210 60%,#0d0c0b 100%)}
.tag{position:absolute;left:72px;top:64px;font-weight:800;font-size:26px;letter-spacing:6px;color:#f2840c}
.t{position:absolute;left:72px;top:106px;width:950px;font-weight:900;font-size:68px;line-height:1.05;letter-spacing:-1px}
.t b{color:#f2840c}
.ph{position:absolute;right:-40px;top:340px;width:660px;height:860px;background:url(marcio.png) center top/cover;
 -webkit-mask-image:linear-gradient(180deg,transparent 0,#000 22%,#000 82%,transparent 100%),linear-gradient(90deg,transparent 0,#000 30%);-webkit-mask-composite:source-in;mask-composite:intersect}
.cel{position:absolute;left:72px;top:380px;width:470px;height:610px;border-radius:46px;background:#1c1a18;border:10px solid #2c2925;box-shadow:0 30px 60px rgba(0,0,0,.6);padding:34px 26px;z-index:2}
.cel .hd{font-weight:800;font-size:24px;color:#bdb4a7;letter-spacing:2px;margin-bottom:22px}
.ct{display:flex;align-items:center;gap:16px;background:#252220;border-radius:18px;padding:16px;margin-bottom:16px}
.av{width:62px;height:62px;border-radius:50%;background:#3a3530;display:flex;align-items:center;justify-content:center;font-weight:900;font-size:28px;color:#f4efe6;flex:none}
.nm{font-weight:800;font-size:26px}.sb{font-weight:500;font-size:19px;color:#a89f92;margin-top:2px}
.im{margin-left:auto;background:#f2840c;color:#141210;font-weight:900;font-size:17px;padding:7px 10px;border-radius:8px;white-space:nowrap}
.hold{margin-top:22px;border-top:2px dashed #3a3530;padding-top:20px;font-weight:700;font-size:23px;line-height:1.3;color:#e8e1d5}.hold b{color:#f2840c}
.sub{position:absolute;left:72px;top:1030px;width:940px;font-weight:700;font-size:34px;line-height:1.25;z-index:3}.sub b{color:#f2840c}
.bt{position:absolute;left:72px;bottom:52px;display:flex;align-items:center;gap:20px;background:#f2840c;color:#141210;font-weight:900;font-size:40px;padding:22px 40px 22px 26px;border-radius:999px;z-index:3;box-shadow:0 16px 40px rgba(242,132,12,.35)}
.play{width:62px;height:62px;border-radius:50%;background:#141210;display:flex;align-items:center;justify-content:center}
.play:after{content:"";border-left:24px solid #f2840c;border-top:15px solid transparent;border-bottom:15px solid transparent;margin-left:6px}
.by{position:absolute;right:60px;bottom:78px;font-weight:600;font-size:26px;color:#d9d2c6;z-index:3}.by b{color:#fff;font-weight:800}"""
for k, (tag, tit, cts) in V.items():
    li = ''.join(f'<div class="ct"><div class="av">{n[0] if not n.startswith(("Dr.","Seu","Dona","Tia","Tio")) else n.split()[1][0]}</div><div><div class="nm">{n}</div><div class="sb">{s}</div></div><div class="im">{i}</div></div>' for n, s, i in cts)
    h = f'''<!doctype html><html><head><meta charset="utf-8"><link href="https://fonts.googleapis.com/css2?family=Montserrat:wght@500;600;700;800;900&display=swap" rel="stylesheet"><style>{CSS}</style></head><body>
<div class="tag">{tag}</div><div class="t">{tit}</div><div class="ph"></div>
<div class="cel"><div class="hd">CONTATOS</div>{li}<div class="hold">Cada um deles é uma <b>holding que ainda não foi feita.</b></div></div>
<div class="sub">Como captar o <b>primeiro cliente de holding</b> com a lista que você já tem no celular</div>
<div class="bt"><div class="play"></div>ASSISTA AO VÍDEO</div><div class="by">com o <b>Prof. Marcio</b></div></body></html>'''
    p = os.path.abspath(f'mt01_{k}.html'); open(p, 'w').write(h)
    subprocess.run([CHROME, '--headless=new', '--disable-gpu', '--hide-scrollbars', '--virtual-time-budget=6000', '--window-size=1080,1350', f'--screenshot={OUT}/ht34_mt01_{k}.png', 'file://' + p], capture_output=True)
    print(k, os.path.exists(f'{OUT}/ht34_mt01_{k}.png'))
