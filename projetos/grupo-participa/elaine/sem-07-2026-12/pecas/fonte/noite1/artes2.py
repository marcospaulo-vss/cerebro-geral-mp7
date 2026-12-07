"""Artes v2 da 1ª noite (07/12, pedido do Marcos às 14h: "você usou a mesma imagem para todas; use outros modelos, GIFs, chamar atenção").
Um modelo por horário, na identidade do Instagram do Seminário (laranja #ee7d31, azul-noite #141c26, Neuetra, logo do Seminário).
Grupo: GIF (MP4 com gifPlayback) 1080x1350, foto parada, só texto e elementos se mexem, + JPG do quadro final (Drive e painel).
API: JPG 1080x1080 (cabeçalho do template), modelos diferentes dos do grupo.
Uso: python3 -I noite1/artes2.py <saída> [IDs]  →  sem_07_n1v2_<id>.mp4/.jpg"""
import base64, os, re, subprocess, sys, tempfile
from playwright.sync_api import sync_playwright
H = os.path.dirname(os.path.abspath(__file__)); P = os.path.normpath(H + '/../../..'); MARCA = P + '/painel/marca'; FOT = os.path.normpath(P + '/../referencias/fotos')
O = os.path.abspath(sys.argv[1]); os.makedirs(O, exist_ok=True); SO = sys.argv[2:]
def b64(p, m): return f'data:{m};base64,' + base64.b64encode(open(p, 'rb').read()).decode()
def cor(svg, c): s = re.sub(r'fill:\s*#[0-9a-fA-F]{6}', 'fill:' + c, open(f'{MARCA}/{svg}').read()); return 'data:image/svg+xml;base64,' + base64.b64encode(s.encode()).decode()
_F = {}
def foto(n):
    if n not in _F:
        t = tempfile.mkdtemp() + '/f.jpg'; subprocess.run(['sips', '-Z', '1500', '-s', 'format', 'jpeg', f'{FOT}/{n}', '--out', t], capture_output=True); _F[n] = b64(t, 'image/jpeg')
    return _F[n]
LB, LN, SIMB = cor('sem-horizontal.svg', '#ffffff'), cor('sem-horizontal.svg', '#141c26'), cor('sem-simbolo.svg', '#ee7d31')
N4, N7 = b64(f'{MARCA}/neuetra-400.woff2', 'font/woff2'), b64(f'{MARCA}/neuetra-700.woff2', 'font/woff2')
CSS = f'''@font-face{{font-family:N;src:url({N4}) format("woff2");font-weight:400}}@font-face{{font-family:N;src:url({N7}) format("woff2");font-weight:700 900}}
*{{margin:0;padding:0;box-sizing:border-box}}body{{width:1080px;overflow:hidden;font-family:N,sans-serif;color:#fff;position:relative;background:#141c26}}
.a{{position:absolute}}.c{{left:0;right:0;text-align:center}}.L{{color:#ee7d31}}.Nv{{color:#141c26}}.R{{color:#ff3b3b}}
.t{{font-weight:900;line-height:.92;letter-spacing:-.02em;text-transform:uppercase}}.m{{font-size:44px;line-height:1.25}}
.btn{{display:inline-block;background:#ee7d31;color:#141c26;font-weight:900;font-size:40px;padding:26px 52px 22px;border-radius:14px;text-transform:uppercase;letter-spacing:.01em}}
.pill{{display:inline-block;border:3px solid rgba(255,255,255,.7);border-radius:14px;padding:14px 30px 10px;font-weight:700;font-size:32px;letter-spacing:.06em;text-transform:uppercase}}
.vv{{display:inline-flex;align-items:center;gap:14px;background:#e11d2e;color:#fff;font-weight:700;font-size:34px;letter-spacing:.12em;padding:12px 24px 8px;border-radius:8px}}
.vv i{{width:18px;height:18px;border-radius:50%;background:#fff;display:block;animation:pisca 1s steps(2) infinite}}
.glow{{position:absolute;inset:0;background:radial-gradient(circle at 50% 40%,#22304a 0%,#141c26 65%)}}
.pulsa{{animation:pulsa 1.2s ease-in-out infinite}}
@keyframes pulsa{{0%,100%{{transform:scale(1)}}50%{{transform:scale(1.07)}}}}@keyframes pisca{{0%{{opacity:1}}100%{{opacity:.15}}}}
@keyframes entra{{0%{{opacity:0;transform:translateY(40px)}}100%{{opacity:1;transform:none}}}}@keyframes cresce{{from{{width:0}}}}
@keyframes anel{{from{{stroke-dashoffset:1400}}to{{stroke-dashoffset:0}}}}@keyframes brilho{{0%,100%{{box-shadow:0 0 0 0 rgba(238,125,49,0)}}50%{{box-shadow:0 0 0 14px rgba(238,125,49,.45)}}}}
.e1,.e2,.e3,.e4{{opacity:0;animation:entra .5s ease-out forwards}}.e1{{animation-delay:.2s}}.e2{{animation-delay:.9s}}.e3{{animation-delay:1.6s}}.e4{{animation-delay:2.3s}}'''
def logo(top, cor='b', w=300): return f'<img class="a" style="left:{540 - w // 2}px;top:{top}px;width:{w}px" src="{LB if cor == "b" else LN}">'
def nome(top, cor='#fff'): return f'<div class="a c" style="top:{top}px;font-size:28px;letter-spacing:.18em;font-weight:700;color:{cor}">DRA. ELAINE MONTENEGRO · AO VIVO NO YOUTUBE</div>'

# ---------- modelos (h = altura; cada um devolve o corpo) ----------
def contagem(h, d):  # FALTA / 1 / HORA com anel desenhando
    fundo, tx, dest = ('#ee7d31', '#141c26', '#fff') if d.get('laranja') else ('#141c26', '#fff', '#ee7d31')
    y = 0 if h > 1100 else -165
    return (f'<div class="a" style="inset:0;background:{fundo}"></div>{logo(70 if h > 1100 else 975, "n" if d.get("laranja") else "b", 300 if h > 1100 else 230)}'
        f'<div class="a c t" style="top:{215 if h>1100 else 45}px;font-size:110px;color:{tx}">{d["cima"]}</div>'
        f'<svg class="a" style="left:290px;top:{330 if h>1100 else 155}px" width="500" height="500"><circle cx="250" cy="250" r="220" fill="none" stroke="{tx}" stroke-opacity=".15" stroke-width="22"/>'
        f'<circle cx="250" cy="250" r="220" fill="none" stroke="{dest}" stroke-width="22" stroke-linecap="round" stroke-dasharray="1400" style="animation:anel 2.4s linear forwards;transform:rotate(-90deg);transform-origin:center"/></svg>'
        f'<div class="a c t pulsa" style="top:{372 if h>1100 else 197}px;font-size:430px;color:{dest};line-height:1">{d["num"]}</div>'
        f'<div class="a c t" style="top:{860 if h>1100 else 675}px;font-size:130px;color:{tx}">{d["baixo"]}</div>'
        + (f'<div class="a c m" style="top:1010px;left:90px;right:90px;color:{tx}">{d["frase"]}</div><div class="a c" style="top:1180px"><span class="pill" style="border-color:{tx};color:{tx}">{d["pill"]}</span></div>' if h > 1100 else
           f'<div class="a c" style="top:835px"><span class="pill" style="border-color:{tx};color:{tx}">{d["pill"]}</span></div>'))

def sala(h, d):  # foto cheia escura + relógio regressivo
    return (f'<img class="a" style="inset:0;width:1080px;height:{h}px;object-fit:cover;object-position:50% 20%" src="{foto(d["foto"])}">'
        f'<div class="a" style="inset:0;background:linear-gradient(rgba(20,28,38,.35) 20%,rgba(20,28,38,.92) 58%,#141c26)"></div>{logo(64)}'
        f'<div class="a c" style="top:{h-660}px"><span class="pill">{d["pill"]}</span></div>'
        f'<div class="a c t" style="top:{h-560}px;font-size:120px">{d["cima"]}</div><div class="a c t L" style="top:{h-445}px;font-size:120px">{d["baixo"]}</div>'
        f'<div class="a c" style="top:{h-300}px;font-weight:900;font-size:150px;letter-spacing:.02em;font-variant-numeric:tabular-nums" id="rel">30:00</div>'
        f'<div class="a c" style="top:{h-120}px;font-size:34px;letter-spacing:.14em;font-weight:700;color:#ccc">MINUTOS PARA COMEÇAR · 19H30</div>'
        '<script>window.quadro=t=>{const s=1800-Math.floor(t/1000*4);document.getElementById("rel").textContent=String(Math.floor(s/60)).padStart(2,"0")+":"+String(s%60).padStart(2,"0")}</script>')

def aovivo(h, d):  # ESTOU / AO VIVO ● + card com foto
    q = h < 1100
    return (f'<img class="a" style="inset:-80px;width:1240px;height:{h+160}px;object-fit:cover;filter:blur(40px) brightness(.35)" src="{foto(d["foto"])}">'
        f'<div class="a c t" style="top:{50 if q else 70}px;font-size:{90 if q else 110}px">{d["cima"]}</div>'
        f'<div class="a c t R" style="top:{140 if q else 180}px;font-size:{150 if q else 175}px">{d.get("baixo", "AO VIVO")}<span style="display:inline-block;width:50px;height:50px;border-radius:50%;background:#ff3b3b;margin-left:34px;vertical-align:.3em;animation:pisca 1s steps(2) infinite;box-shadow:0 0 0 16px rgba(255,59,59,.25)"></span></div>'
        f'<div class="a" style="left:{150 if q else 90}px;top:{330 if q else 400}px;width:{780 if q else 900}px;height:{440 if q else 506}px;border-radius:24px;overflow:hidden;border:3px solid rgba(255,255,255,.18);box-shadow:0 26px 70px rgba(0,0,0,.6)">'
        f'<img style="width:100%;height:100%;object-fit:cover;object-position:50% 25%" src="{foto(d["foto"])}"><div class="a vv" style="left:24px;top:24px"><i></i>AO VIVO</div>'
        f'<div class="a" style="left:0;bottom:0;height:10px;width:100%;background:rgba(255,255,255,.25)"><div style="height:100%;width:38%;background:#ff3b3b"></div></div></div>'
        f'<div class="a c m" style="top:{800 if q else 950}px;font-size:{44 if q else 48}px">{d["frase"]}</div>'
        f'<div class="a c" style="top:{900 if q else 1080}px"><span class="btn" style="animation:brilho 1.2s ease-in-out infinite">{d["cta"]}</span></div>'
        + ('' if q else nome(1250, '#bbb')))

def aovivo_foto(h, d):  # foto cheia à esquerda, texto à direita (API)
    return (f'<div class="a" style="inset:0;background:#141c26"></div><img class="a" style="left:0;top:0;width:560px;height:{h}px;object-fit:cover;object-position:45% 20%" src="{foto(d["foto"])}">'
        f'<div class="a" style="left:400px;top:0;width:160px;height:{h}px;background:linear-gradient(90deg,rgba(20,28,38,0),#141c26)"></div>'
        f'<div class="a" style="left:600px;top:110px"><span class="vv"><i></i>AO VIVO</span></div>'
        f'<div class="a t" style="left:600px;top:220px;font-size:118px">{d["cima"]}</div>'
        f'<div class="a m" style="left:600px;right:60px;top:{220 + 118 * d.get("linhas", 2) + 40}px">{d["frase"]}</div>'
        f'<div class="a" style="left:600px;top:{h-260}px"><span class="btn" style="font-size:32px;white-space:nowrap;padding:24px 34px 20px">{d["cta"]}</span></div>'
        f'<img class="a" style="left:600px;top:{h-120}px;width:280px" src="{LB}">')

def encaminhe(h, d):  # NÃO ASSISTA SOZINHO + balão do WhatsApp
    return (f'<div class="glow"></div>{logo(70)}<div class="a c t" style="top:210px;font-size:120px">NÃO ASSISTA</div><div class="a c t L" style="top:330px;font-size:160px">SOZINHO.</div>'
        f'<div class="a e1" style="left:130px;top:560px;width:820px;background:#dcf8c6;color:#111;border-radius:30px 30px 30px 6px;padding:40px 46px 30px;font-size:46px;line-height:1.25;box-shadow:0 20px 50px rgba(0,0,0,.4)">'
        f'{d["balao"]}<div style="text-align:right;font-size:28px;color:#6b8a67;margin-top:10px">19:30 ✓✓</div></div>'
        f'<div class="a e2" style="left:130px;top:860px;display:flex;gap:18px;align-items:center"><span style="display:inline-flex;align-items:center;gap:12px;background:#fff;color:#141c26;border-radius:40px;padding:16px 32px 12px;font-weight:700;font-size:36px">↪ Encaminhar</span>'
        f'<span style="font-size:38px;color:#ddd">para quem decide com você</span></div>'
        f'<div class="a c m" style="top:1020px">{d["frase"]}</div><div class="a c" style="top:1150px"><span class="pill">{d["pill"]}</span></div>')

def palavras(h, d):  # linhas entrando uma a uma + foto redonda
    ls = ''.join(f'<div class="t e{i+1} {"L" if i == len(d["linhas"]) - 1 else ""}" style="font-size:{d.get("fs", 112)}px;margin-bottom:26px">{l}</div>' for i, l in enumerate(d['linhas']))
    return (f'<div class="glow"></div><div class="a" style="left:90px;top:90px"><span class="vv"><i></i>AO VIVO AGORA</span></div>'
        f'<div class="a" style="left:90px;right:90px;top:260px">{ls}</div>'
        f'<div class="a" style="left:90px;top:{h-330}px;display:flex;align-items:center;gap:30px"><img style="width:170px;height:170px;border-radius:50%;object-fit:cover;object-position:50% 20%;border:6px solid #ee7d31" src="{foto(d["foto"])}">'
        f'<div class="m" style="font-size:40px">{d["frase"]}</div></div><img class="a" style="left:90px;top:{h-110}px;width:260px" src="{LB}">')

def perguntas(h, d):  # diagnóstico: 4 linhas com ? (modelo carrossel do Instagram)
    rows = ''.join(f'<div class="e{i+1}" style="display:flex;justify-content:space-between;align-items:center;background:#fff;color:#141c26;border-radius:18px;padding:30px 36px 26px;margin-bottom:24px;font-weight:700;font-size:44px">'
                   f'<span>Pergunta {i+1}</span><span style="width:62px;height:62px;border-radius:50%;border:5px solid #ee7d31;color:#ee7d31;display:flex;align-items:center;justify-content:center;font-weight:900">?</span></div>' for i in range(4))
    return (f'<div class="glow"></div><div class="a" style="left:90px;top:90px"><span class="vv"><i></i>AO VIVO</span></div>'
        f'<div class="a t" style="left:90px;right:90px;top:210px;font-size:104px">{d["cima"]}<br><span class="L">{d["baixo"]}</span></div>'
        f'<div class="a" style="left:90px;right:90px;top:520px">{rows}</div>'
        f'<div class="a c m" style="top:1130px">{d["frase"]}</div><img class="a" style="left:390px;top:1250px;width:300px" src="{LB}">')

def valor(h, d):  # etiqueta de preço com números rodando
    return (f'<div class="a" style="inset:0;background:#ee7d31"></div>{logo(70, "n")}'
        f'<div class="a c t Nv" style="top:220px;font-size:120px">QUANTO VALE</div><div class="a c t" style="top:340px;font-size:200px">HOJE?</div>'
        f'<div class="a" style="left:150px;top:610px;width:780px;height:250px;background:#141c26;border-radius:26px;display:flex;align-items:center;justify-content:center;transform:rotate(-3deg);box-shadow:0 24px 60px rgba(0,0,0,.3)">'
        f'<span style="font-weight:900;font-size:120px;color:#ee7d31;font-variant-numeric:tabular-nums" id="v">R$ 0</span></div>'
        f'<div class="a c m Nv" style="top:930px;left:90px;right:90px;font-weight:700">{d["frase"]}</div>'
        f'<div class="a c" style="top:1160px"><span class="pill" style="border-color:#141c26;color:#141c26">{d["pill"]}</span></div>'
        '<script>window.quadro=t=>{const f=Math.min(t/2000,1);const n=Math.round(1850000*(1-Math.pow(1-f,3))/1000)*1000;document.getElementById("v").textContent=f>=1?"R$ ?.???.???":"R$ "+n.toLocaleString("pt-BR")}</script>')

def numero(h, d):  # 44% contando
    return (f'<div class="glow"></div>{logo(70)}<div class="a" style="left:0;right:0;top:190px;text-align:center"><span class="vv"><i></i>AO VIVO · {d["tag"]}</span></div>'
        f'<div class="a c t L" style="top:330px;font-size:400px;font-variant-numeric:tabular-nums" id="n">0%</div>'
        f'<div class="a c t" style="top:760px;font-size:76px;left:80px;right:80px;line-height:1.05">{d["cima"]}</div>'
        f'<div class="a c m" style="top:1010px;left:90px;right:90px;color:#ddd">{d["frase"]}</div>{nome(1250, "#999")}'
        '<script>window.quadro=t=>{const f=Math.min(t/1800,1);document.getElementById("n").textContent=Math.round(44*(1-Math.pow(1-f,3)))+"%"}</script>')

def progresso(h, d):  # AINDA DÁ TEMPO + barra da live andando
    q = h < 1100; fundo, tx = ('#ee7d31', '#141c26') if d.get('laranja') else ('#141c26', '#fff')
    return (f'<div class="a" style="inset:0;background:{fundo}"></div>{logo(60 if q else 70, "n" if d.get("laranja") else "b")}'
        f'<div class="a" style="left:0;right:0;top:{170 if q else 210}px;text-align:center"><span class="vv"><i></i>AO VIVO AGORA</span></div>'
        f'<div class="a c t" style="top:{270 if q else 330}px;font-size:{150 if q else 170}px;color:{tx}">{d["cima"]}</div>'
        f'<div class="a c t" style="top:{420 if q else 500}px;font-size:{180 if q else 210}px;color:{"#fff" if d.get("laranja") else "#ee7d31"}">{d["baixo"]}</div>'
        f'<div class="a" style="left:110px;right:110px;top:{660 if q else 780}px;height:22px;border-radius:11px;background:rgba(127,127,127,.35)"><div style="height:100%;border-radius:11px;background:#ff3b3b;width:{d["pct"]}%;animation:cresce 2.4s ease-out both;position:relative">'
        f'<span style="position:absolute;right:-20px;top:-9px;width:40px;height:40px;border-radius:50%;background:#ff3b3b;box-shadow:0 0 0 8px rgba(255,59,59,.3)"></span></div></div>'
        f'<div class="a" style="left:110px;right:110px;top:{700 if q else 820}px;display:flex;justify-content:space-between;font-size:30px;font-weight:700;color:{tx};opacity:.8"><span>19:30</span><span>{d["rot"]}</span></div>'
        f'<div class="a c m" style="top:{790 if q else 930}px;color:{tx}">{d["frase"]}</div>'
        f'<div class="a c" style="top:{880 if q else 1080}px"><span class="btn" style="{"background:#141c26;color:#fff" if d.get("laranja") else ""};animation:brilho 1.2s ease-in-out infinite">{d["cta"]}</span></div>')

def papel(h, d):  # folha de papel com a conta sendo escrita
    return (f'<div class="glow"></div>{logo(70)}<div class="a c t" style="top:200px;font-size:130px">PEGUE</div><div class="a c t L" style="top:320px;font-size:130px">O PAPEL.</div>'
        f'<div class="a" style="left:150px;top:520px;width:780px;height:560px;background:#fbf7ee;border-radius:10px;transform:rotate(-2deg);box-shadow:0 30px 70px rgba(0,0,0,.5);color:#1d2b44;padding:60px 60px;'
        f'background-image:repeating-linear-gradient(transparent 0 78px,#c9d6ea 78px 80px)">'
        f'<div style="font-weight:700;font-size:40px;letter-spacing:.04em">O NÚMERO DA MINHA FAMÍLIA</div>'
        f'<div style="font-size:42px;margin-top:56px">Tudo no meu nome vale hoje:</div><div style="margin-top:34px;font-weight:900;font-size:64px;display:flex;align-items:flex-end;gap:16px">R$<span style="display:block;height:6px;background:#ee7d31;animation:cresce 1.8s ease-out both;width:520px"></span></div>'
        f'<div style="font-size:42px;margin-top:56px">O inventário levaria: <b style="color:#e11d2e">?</b></div></div>'
        f'<div class="a c m" style="top:1150px">{d["frase"]}</div>')

def citacao(h, d):  # “Meus filhos se entendem.”
    return (f'<div class="glow"></div><div class="a" style="left:90px;top:90px"><span class="vv"><i></i>AO VIVO</span></div>'
        f'<div class="a pulsa L" style="left:70px;top:150px;font-weight:900;font-size:420px;line-height:1">“</div>'
        f'<div class="a t" style="left:90px;right:90px;top:470px;font-size:124px;text-transform:none;line-height:1">{d["cima"]}</div>'
        f'<div class="a" style="left:90px;top:{770}px;height:10px;background:#ee7d31;width:520px;animation:cresce 1.6s ease-out both"></div>'
        f'<div class="a m L" style="left:90px;right:90px;top:820px;font-size:56px;font-weight:700">{d["baixo"]}</div>'
        f'<div class="a" style="left:90px;top:1040px;display:flex;align-items:center;gap:28px"><img style="width:150px;height:150px;border-radius:50%;object-fit:cover;object-position:50% 20%;border:5px solid #ee7d31" src="{foto(d["foto"])}">'
        f'<div style="font-size:34px;line-height:1.3"><b>Dra. Elaine Montenegro</b><br><span style="color:#bbb">a frase que eu mais escuto</span></div></div>')

def agenda(h, d):  # modelo agenda do Instagram: 3 noites em caixas
    def linha(dia, rot, tema, est, cls=''):
        bg, cor_ = {'feito': ('rgba(255,255,255,.08)', '#8a93a3'), 'prox': ('#ee7d31', '#141c26'), 'depois': ('rgba(255,255,255,.08)', '#fff')}[est]
        return (f'<div class="{cls}" style="display:flex;gap:28px;align-items:center;background:{bg};color:{cor_};border-radius:20px;padding:30px 34px;margin-bottom:26px">'
                f'<div style="text-align:center;line-height:1;min-width:130px"><div style="font-weight:900;font-size:86px">{dia}</div><div style="font-weight:700;font-size:28px;letter-spacing:.2em">DEZ</div></div>'
                f'<div><div style="font-weight:700;font-size:30px;letter-spacing:.12em">{rot}</div><div style="font-size:40px;line-height:1.2;margin-top:8px;font-weight:{700 if est == "prox" else 400}">{tema}</div></div></div>')
    return (f'<div class="glow"></div>{logo(70)}<div class="a c t" style="top:200px;font-size:120px">AMANHÃ,</div><div class="a c t L" style="top:315px;font-size:150px">19H30</div>'
        f'<div class="a" style="left:90px;right:90px;top:530px">' + linha('07', '1ª NOITE · ✓ HOJE', 'O tamanho do problema', 'feito')
        + linha('08', '2ª NOITE · TERÇA', d['tema2'], 'prox', 'pulsa') + linha('09', '3ª NOITE · QUARTA', 'Ao vivo no YouTube', 'depois') + '</div>'
        f'<div class="a c m" style="top:1200px;font-size:40px">{d["frase"]}</div>')

# ---------- peças ----------
GRUPO = {
 'G018': (encaminhe, dict(balao='Hoje, 19h30, a Dra. Elaine fala sobre o futuro da nossa família. <b>Assiste comigo?</b>', frase='Chame quem decide com você.', pill='Hoje · 19h30 · YouTube')),
 'G019': (contagem, dict(laranja=1, cima='FALTA', num='1', baixo='HORA', frase='Papel e caneta: hoje sai <b>o número da sua família.</b>', pill='Hoje · 19h30 · ao vivo')),
 'G020': (sala, dict(foto='elaine_escritorio_escuro.jpg', pill='19h00 · a sala abriu', cima='A SALA', baixo='ESTÁ ABERTA.')),
 'G022': (aovivo, dict(foto='elaine_sala_blazer_azul.jpg', cima='ESTOU', frase='A 1ª noite começou. Entre agora.', cta='Entrar na live')),
 'G023': (palavras, dict(foto='elaine_estudio_sorriso_2.jpg', linhas=['A CASA.', 'O NEGÓCIO.', 'A SEGURANÇA', 'DE QUEM VOCÊ AMA.'], fs=96, frase='O que você construiu.<br><b>Estou falando disso agora.</b>')),
 'G024': (perguntas, dict(cima='O DIAGNÓSTICO', baixo='DA SUA FAMÍLIA', frase='Papel e caneta. <b>Responda comigo.</b>')),
 'G025': (valor, dict(frase='Para o imposto da herança, conta quanto o seu patrimônio vale hoje.', pill='Ao vivo agora')),
 'G026': (numero, dict(tag='A CONTA DO RAFAEL', cima='FOI O QUE O FILHO<br>ÚNICO PERDEU', frase='O que os pais construíram e o que o inventário levou.')),
 'G027': (progresso, dict(laranja=1, cima='AINDA DÁ', baixo='TEMPO.', pct=42, rot='AGORA', frase='A 1ª noite continua ao vivo.', cta='Entrar agora')),
 'G028': (papel, dict(frase='Agora é o número da <b>sua</b> família.')),
 'G029': (citacao, dict(foto='elaine_estudio_sorriso_3.jpg', cima='Meus filhos<br>se entendem.', baixo='Hoje, com você no meio.')),
 'G030': (agenda, dict(tema2='Se eu organizar,<br>perco o controle?', frase='Ative o lembrete. <b>Traga quem decide com você.</b>')),
}
API = {
 'A032': (contagem, dict(cima='FALTA', num='1', baixo='HORA', pill='Hoje · 19h30 · YouTube')),
 'A033': (aovivo_foto, dict(foto='elaine_sala_blazer_azul.jpg', cima='ESTOU<br><span class="R">AO<br>VIVO</span>', linhas=3, frase='A 1ª noite do Seminário começou agora.', cta='Toque em Acessar')),
 'A034': (progresso, dict(cima='AINDA DÁ', baixo='TEMPO.', pct=25, rot='AO VIVO', frase='A 1ª noite continua no ar.', cta='Toque em Acessar')),
 'A035': (aovivo, dict(foto='elaine_estudio_sorriso_1.jpg', cima='ENTRE', baixo='AGORA', frase='O número da sua família sai hoje.', cta='Toque em Acessar')),
}
def doc(fn, h, d): return f'<!doctype html><html><head><meta charset=utf-8><style>{CSS}body{{height:{h}px}}</style></head><body>{fn(h, d)}</body></html>'
def nome_arq(i): return f'sem_07_n1v2_{i.lower()}'
CH = '/Users/admcsm/Library/Caches/ms-playwright/chromium_headless_shell-1248/chrome-headless-shell-mac-arm64/chrome-headless-shell'
FPS, SEG = 15, 3.0
if __name__ == '__main__':
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path=CH)
        for i, (fn, d) in API.items():
            if SO and i not in SO: continue
            pg = b.new_page(viewport={'width': 1080, 'height': 1080}); pg.set_content(doc(fn, 1080, d)); pg.wait_for_timeout(500)
            pg.evaluate("()=>{document.getAnimations().forEach(a=>{a.pause();a.currentTime=4000});window.quadro&&window.quadro(9e9)}")
            pg.screenshot(path=f'{O}/{nome_arq(i)}.jpg', type='jpeg', quality=90); pg.close(); print(i, 'jpg')
        for i, (fn, d) in GRUPO.items():
            if SO and i not in SO: continue
            pg = b.new_page(viewport={'width': 1080, 'height': 1350}); pg.set_content(doc(fn, 1350, d)); pg.wait_for_timeout(500)
            t = tempfile.mkdtemp(); n = int(FPS * SEG)
            for k in range(n):
                ms = k * 1000 / FPS
                pg.evaluate("t=>{document.getAnimations().forEach(a=>{a.pause();a.currentTime=t});window.quadro&&window.quadro(t)}", ms)
                pg.screenshot(path=f'{t}/{k:03d}.png')
            for k in range(n, n + 15): subprocess.run(['cp', f'{t}/{n-1:03d}.png', f'{t}/{k:03d}.png'])  # segura 1 s no quadro final
            subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-framerate', str(FPS), '-i', f'{t}/%03d.png', '-vf', 'format=yuv420p', '-c:v', 'libx264', '-crf', '22', '-movflags', '+faststart', '-an', f'{O}/{nome_arq(i)}.mp4'], check=True)
            subprocess.run(['sips', '-s', 'format', 'jpeg', '-s', 'formatOptions', '90', f'{t}/{n-1:03d}.png', '--out', f'{O}/{nome_arq(i)}.jpg'], capture_output=True)
            pg.close(); print(i, 'mp4')
        b.close()
