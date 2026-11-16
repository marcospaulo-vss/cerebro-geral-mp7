# Mapa visual do fluxo [jrp-07-2026-12] ONBOARDING API, no formato do ManyChat, para a equipe montar no painel.
# Uso: python3 gera-mapa-fluxo-api.py <saida.png>
import sys, subprocess, os, html
out = os.path.abspath(sys.argv[1]); tmp = out.replace('.png', '.html')
W, H = 2900, 1000
nodes = [  # id, x, y, tipo, título, linhas, botões
 ('t', 40, 300, 'trig', 'Início', ['Disparado pelo Make (sendFlow)', 'tag [jrp-07-2026-12] lead já aplicada'], []),
 ('n0', 330, 260, 'msg', 'Template jrp_07_2026_12_insc_u1', ['Aviso: a sua inscrição na Jornada…', 'Os links saem só no grupo oficial.', 'Toque em Quero o link.'], ['QUERO O LINK', 'Sair']),
 ('sair', 330, 620, 'act', 'Ações · Sair', ['+ tag [jrp-07-2026-12] saiu', '+ tag BLOQUEAR CONTATO', '− tag [jrp-07-2026-12] lead', 'Msg: "Pronto. Você não vai mais receber…"'], []),
 ('a1', 700, 120, 'act', 'Ações #1', ['+ tag [jrp-07-2026-12] quer-o-link'], []),
 ('m1', 990, 220, 'msg', 'Mensagem 1 · agenda + grupo', ['Que bom ter você comigo, {first_name}! 🙏', 'Agenda: 23/11, 26/11, 30/11, 03/12, 07–09/12', 'MOTIVO: o link de cada live só sai no grupo;', 'quem não está, não recebe. E tem um presente lá.'], ['ENTRAR NO GRUPO', 'VOU ENTRAR DEPOIS']),
 ('m2', 1420, 90, 'msg', 'Mensagem 2', ['MOTIVO: não ficar sem o link', 'da primeira live (23/11).'], ['🔗 ENTRAR NO GRUPO']),
 ('m3', 1420, 520, 'msg', 'Mensagem 3 · vou depois', ['+ tag entrar-depois · grupo = depois', 'MOTIVO: o link chega primeiro no grupo;', 'quem deixa para depois perde o começo.'], ['🔗 ENTRAR NO GRUPO']),
 ('a2', 1830, 250, 'act', 'Ações #2 · clique no grupo', ['+ tag [jrp-07-2026-12] clicou-grupo', 'jrp_07_2026_12_grupo = sim'], []),
 ('d1', 2130, 270, 'delay', 'Atraso inteligente', ['Esperar 1 minuto'], []),
 ('m4', 2380, 200, 'msg', 'Mensagem 4 · formulário', ['MOTIVO: preparo a Jornada pela sua realidade', '+ e-book "5 problemas…" na hora', '(2 min, não pede nome/telefone/e-mail)'], ['🔗 QUERO O E-BOOK']),
 ('a3', 2420, 520, 'act', 'Ações #3 · clique no formulário', ['+ tag [jrp-07-2026-12] clicou-formulario', 'jrp_07_2026_12_formulario = sim'], []),
 ('d2', 1830, 700, 'delay', 'Atraso inteligente', ['Esperar 3 horas'], []),
 ('c1', 2100, 700, 'cond', 'Condição', ['NÃO tem a tag', '[jrp-07-2026-12] clicou-grupo'], []),
 ('m5', 2380, 760, 'msg', 'Mensagem 5 · lembrete', ['MOTIVO: 1ª live 23/11, 19h30,', 'link só no grupo.'], ['🔗 ENTRAR NO GRUPO']),
]
edges = [('t','n0',None),('n0','a1',0),('n0','sair',1),('a1','m1',None),('m1','m2',0),('m1','m3',1),('m2','a2',0),('m3','a2',0),('a2','d1',None),('d1','m4',None),('m4','a3',0),('m3','d2',None),('d2','c1',None),('c1','m5',None),('m5','a2',0)]
cores = {'msg':('#ffffff','#25D366','WhatsApp'),'act':('#fff8e1','#f2c94c','⚡'),'delay':('#ffecec','#f28b82','⏱'),'trig':('#ffffff','#999','⚡'),'cond':('#eef3ff','#7aa2f7','◆')}
NW = {'msg':360,'act':290,'delay':220,'trig':250,'cond':240}
box = {}; parts = []
for nid,x,y,t,tit,linhas,bts in nodes:
    w = NW[t]; h = 58 + 22*len(linhas) + 40*len(bts) + 10; box[nid]=(x,y,w,h,len(linhas))
    bg,bd,ic = cores[t]
    bh = ''.join(f'<div class="bt">{html.escape(b)}<span class="dot"></span></div>' for b in bts)
    li = ''.join(f'<div class="l">{html.escape(l)}</div>' for l in linhas)
    parts.append(f'<div class="n" style="left:{x}px;top:{y}px;width:{w}px;background:{bg};border-top:6px solid {bd}"><div class="ti"><span style="color:{bd}">{ic}</span> {html.escape(tit)}</div>{li}{bh}</div>')
def port_out(nid, k):
    x,y,w,h,nl = box[nid]
    if k is None: return x+w, y+h/2
    return x+w-8, y+58+22*nl+40*k+18
def port_in(nid):
    x,y,w,h,nl = box[nid]; return x, y+30
paths=[]
for a,b,k in edges:
    x1,y1 = port_out(a,k); x2,y2 = port_in(b); dx=max(60,(x2-x1)/2)
    if x2 < x1: dx = 160
    paths.append(f'<path d="M{x1},{y1} C{x1+dx},{y1} {x2-dx},{y2} {x2},{y2}" />')
doc = f'''<!doctype html><html><head><meta charset="utf-8"><style>
*{{box-sizing:border-box;margin:0}}body{{width:{W}px;height:{H}px;background:#f5f6f8;font-family:-apple-system,Helvetica,Arial,sans-serif;position:relative;
background-image:radial-gradient(#d9dce1 1px,transparent 1px);background-size:22px 22px}}
svg{{position:absolute;inset:0}} path{{fill:none;stroke:#8a93a6;stroke-width:3}}
.n{{position:absolute;border-radius:12px;box-shadow:0 2px 8px rgba(0,0,0,.12);padding:12px 14px;font-size:15px;color:#222}}
.ti{{font-weight:700;font-size:16px;margin-bottom:8px}} .l{{line-height:22px}}
.bt{{margin-top:8px;border:1px solid #e1e4ea;border-radius:8px;padding:8px;text-align:center;font-weight:600;position:relative;background:#fafbfc}}
.dot{{position:absolute;right:-14px;top:12px;width:12px;height:12px;border-radius:50%;background:#8a93a6}}
h1{{position:absolute;left:40px;top:24px;font-size:26px}} .sub{{position:absolute;left:40px;top:62px;font-size:16px;color:#555}}
</style></head><body><h1>[jrp-07-2026-12] ONBOARDING API · ManyChat (v2, 16/11)</h1>
<div class="sub">Primeiro o grupo, depois o formulário. Toda mensagem traz um motivo para a ação. Copy completa em copy/api/onboarding.md</div>
<svg width="{W}" height="{H}">{"".join(paths)}</svg>{"".join(parts)}</body></html>'''
open(tmp,'w').write(doc)
subprocess.run(['/Applications/Google Chrome.app/Contents/MacOS/Google Chrome','--headless=new','--disable-gpu','--hide-scrollbars',f'--window-size={W},{H}',f'--screenshot={out}','file://'+tmp],capture_output=True)
os.remove(tmp); print(out)
