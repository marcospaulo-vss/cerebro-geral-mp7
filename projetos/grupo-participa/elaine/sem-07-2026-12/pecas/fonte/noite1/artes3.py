"""Artes v3 da 1ª noite (07/12, 2ª reprovação do Marcos às 14h40: "artes todas iguais, sempre o quadradinho com ela no meio; use os modelos do Instagram,
os GIFs do aquecimento dos grupos antigos, dá até sem foto da Dra. Elaine").
Base: o CSS aprovado dos grupos antigos (copy/grupo/antigos/regua-modelo.html: foto, aovivo, cartaz, ingresso, conta, amanhã) + os modelos do Instagram
de 01/12 (cartão de texto azul, branco com itálico laranja, laranja chapado, cartão branco sobre foto). Foto da Elaine sempre parada; só texto se mexe.
Grupo: MP4 (gifPlayback) 1080x1350 + JPG do quadro final. API: JPG 1080x1080.
Uso: <python com playwright> noite1/artes3.py <saída> [IDs]  →  sem_07_n1v3_<id>.mp4/.jpg"""
import base64, os, re, subprocess, sys, tempfile
from playwright.sync_api import sync_playwright
H = os.path.dirname(os.path.abspath(__file__)); P = os.path.normpath(H + '/../../..'); MARCA = P + '/painel/marca'; FOT = os.path.normpath(P + '/../referencias/fotos')
O = os.path.abspath(sys.argv[1]) if len(sys.argv) > 1 else '/tmp'; SO = sys.argv[2:]
def b64(p, m): return f'data:{m};base64,' + base64.b64encode(open(p, 'rb').read()).decode()
def cor(svg, c): s = re.sub(r'fill:\s*#[0-9a-fA-F]{6}', 'fill:' + c, open(f'{MARCA}/{svg}').read()); return 'data:image/svg+xml;base64,' + base64.b64encode(s.encode()).decode()
_F = {}
def FO(n):
    if n not in _F:
        t = tempfile.mkdtemp() + '/f.jpg'; subprocess.run(['sips', '-Z', '1600', '-s', 'format', 'jpeg', f'{FOT}/{n}.jpg', '--out', t], capture_output=True); _F[n] = b64(t, 'image/jpeg')
    return _F[n]
LOGO, LOGON, SIMB, SIMBN = cor('sem-horizontal.svg', '#ffffff'), cor('sem-horizontal.svg', '#141c26'), cor('sem-simbolo.svg', '#ffffff'), cor('sem-simbolo.svg', '#141c26')
N4, N7 = b64(f'{MARCA}/neuetra-400.woff2', 'font/woff2'), b64(f'{MARCA}/neuetra-700.woff2', 'font/woff2')
# CSS aprovado (grupos antigos): só as regras das artes
R = open(os.path.normpath(P + '/copy/grupo/antigos/regua-modelo.html')).read()
BASE = '\n'.join(l for l in R.split('\n') if re.match(r'\s*(\.art|\.cdw|@keyframes|\.gif)', l))
CSS = f'''@font-face{{font-family:"Neuetra";src:url({N4}) format("woff2");font-weight:400}}@font-face{{font-family:"Neuetra";src:url({N7}) format("woff2");font-weight:700 900}}
:root{{--lar:#ee7d31;--navy:#141c26;--creme:#f3efe8;--f:"Neuetra",sans-serif}}*{{margin:0;padding:0;box-sizing:border-box}}body{{margin:0;background:#141c26}}
{BASE}
.art{{width:1080px;border-radius:0;aspect-ratio:auto}}.art.q5{{height:1350px}}.art.q1{{height:1080px}}
.se{{font-family:"Instrument Serif",Georgia,serif;font-style:italic;font-weight:400;color:var(--lar);letter-spacing:0}}
/* cartões só de texto (Instagram 01/12) */
.art.txt .tt{{position:absolute;left:9cqw;right:9cqw;top:24cqw}}
.art.txt .a{{font-size:7.6cqw;line-height:1.1;letter-spacing:-.02em}}.art.txt .a b{{font-weight:700}}
.art.txt .p{{margin-top:5cqw;font-size:4.6cqw;line-height:1.3;color:#dfe5ea}}.art.txt .p b{{color:#fff}}
.art.txt .ln{{opacity:0;animation:ap .5s ease-out forwards}}
.art.br{{background:#f4f2ee;color:#1d232b}}.art.br .p{{color:#3c4550}}.art.br .p b{{color:#1d232b}}.art.br .rod{{color:#1d232b}}
.art.lr{{background:var(--lar)}}.art.lr .a b,.art.lr .o{{color:var(--navy)}}.art.lr .p{{color:#fff}}
.art .o{{color:var(--lar)}}
@keyframes ap{{from{{opacity:0;transform:translateY(3cqw)}}to{{opacity:1;transform:none}}}}
.art .big{{font-weight:700;font-size:30cqw;letter-spacing:-.05em;line-height:.9;font-variant-numeric:tabular-nums}}
.art .cur:after{{content:"";display:inline-block;width:1.2cqw;height:10cqw;background:currentColor;margin-left:1.6cqw;vertical-align:-1cqw;animation:pisca 1s steps(1) infinite}}
/* cartão branco sobre foto (Instagram 01/12, modelo do arquivo) */
.art.cb img.bg{{filter:brightness(.55) blur(.25cqw)}}
.art.cb .card{{position:absolute;left:9cqw;right:9cqw;top:30cqw;background:#f4f2ee;color:#1d232b;padding:6cqw 6cqw 5cqw}}
.art.cb .card .a{{font-size:6.4cqw;line-height:1.1;letter-spacing:-.02em}}.art.cb .card .p{{margin-top:3cqw;font-size:4.2cqw;line-height:1.3}}
.art.cb .li{{display:flex;align-items:center;gap:3cqw;margin-top:2.6cqw;font-size:4.4cqw;font-weight:700;opacity:0;animation:ap .4s ease-out forwards}}
.art.cb .li i{{width:6cqw;height:6cqw;border:.6cqw solid var(--lar);border-radius:1cqw;display:grid;place-items:center;font-style:normal;color:var(--lar);font-size:4cqw}}
.art.cb .cta{{bottom:13cqw}}
/* quadrado (API) */
.art.q1 .tx{{bottom:17cqw}}.art.q1 .cta{{bottom:11cqw}}.art.q1 .rod{{bottom:4cqw}}.art.q1.av .nt{{top:52cqw}}.art.q1.av .hr3{{font-size:18cqw}}.art.q1.txt .tt{{top:16cqw}}
'''
ROD = '<div class="rod"><div><b>Elaine</b>Montenegro</div><div class="r"><b>Estruturação</b>Patrimonial da família</div></div>'
def lns(xs, d0=.3, passo=.55): return ''.join(f'<div class="a ln" style="animation-delay:{d0 + k * passo:.2f}s">{x}</div>' for k, x in enumerate(xs))

# ---------- modelos ----------
def foto(d, q):  # foto em tela cheia, frase + destaque laranja (G05/G07/GA3 aprovados), com relógio opcional
    cd = f'<div style="margin-top:3cqw"><span class="cdw">{d["cdr"]} <b data-cd="{d["cd"]}">00h 00m 00s</b></span></div>' if d.get('cd') else ''
    return (f'<div class="art {q} gif"><img class="bg" src="{FO(d["f"])}" style="object-position:50% {d.get("y", 20)}%"><div class="som"></div><img class="simb" src="{SIMB}">'
            f'<div class="tx"><div class="fr">{d["fr"]}</div><div class="g">{d["g"]}</div>{cd}</div><div class="cta">{d.get("cta", "Link <i>abaixo</i> ›")}</div>{ROD}</div>')
def aovivo(d, q):  # notificação "Elaine Montenegro está ao vivo" (Instagram 30/11, GA2B aprovado)
    return (f'<div class="art av {q} gif"><img class="bg" src="{FO(d["f"])}" style="object-position:50% 20%"><div class="som"></div>'
            f'<div class="tp"><div class="dw">{d["dia"]}</div><div class="hr3">{d["hr"]}</div></div>'
            f'<div class="nt"><div class="ic"><img src="{SIMB}"></div><div class="nb"><div class="l1"><span><i></i>AO VIVO NO YOUTUBE</span><em>agora</em></div>'
            f'<div class="l2">Elaine Montenegro está ao vivo</div><div class="l3">{d["a"]} <b>{d["b"]}</b></div></div></div><div class="cta">{d.get("cta", "Entre agora · <i>link abaixo</i>")}</div>{ROD}</div>')
def cartaz(d, q):  # HOJE / 1ª NOITE / 19:30H + relógio (G15 aprovado)
    return (f'<div class="art car {q} gif"><img class="bg" src="{FO(d["f"])}"><div class="som"></div><div class="tt"><img src="{LOGO}"><div class="hj">{d["hj"]}</div>'
            f'<div class="nn">{d["nn"]}</div><div class="hh">19:30H</div><div class="cc">{d["cc"]}</div><div class="cdw">{d["cdr"]} <b data-cd="{d["cd"]}">00h 00m 00s</b></div></div>{ROD}</div>')
def amanha(d, q):  # AMANHÃ batendo + ● 19:30 (GA6 aprovado)
    return (f'<div class="art am {q} gif"><img class="bg" src="{FO(d["f"])}"><div class="som"></div><img class="simb" src="{SIMB}">'
            f'<div class="tt"><div class="am">{d["am"]}</div><div class="hr2"><i></i>{d["hr"]}</div><div class="q">{d["q"]}</div></div>{ROD}</div>')
def ingresso(d, q):  # ingresso da live (Instagram 30/11)
    return (f'<div class="art ing {q}"><div class="ft"><img src="{FO(d["f"])}"></div><div class="tk"><div class="hd"><img src="{LOGON}"><div class="nl"><small>NOITE</small><b>{d["n"]}</b></div></div>'
            f'<div class="l1">{d["l1"]}</div><div class="l2">{d["l2"]}</div><div class="row"><div><small>DATA</small><b class="o">{d["dia"]}</b></div><div><small>HORA</small><b>19H30</b></div><div><small>ONDE</small><b>YouTube</b></div></div>'
            f'<div class="pe"><span>{d["dw"]} · AO VIVO</span><b class="pls" style="animation:brilho 1.6s ease-in-out infinite">Ative o lembrete</b></div></div>{ROD}</div>')
def texto(d, q):  # cartão só de texto: azul, branco (itálico laranja) ou laranja; linhas entrando
    cls = {'azul': '', 'branco': 'br', 'laranja': 'lr'}[d['cor']]; s = SIMBN if d['cor'] == 'branco' else SIMB
    extra = d.get('extra', '')
    return (f'<div class="art txt {cls} {q} gif"><img class="simb" src="{s}"><div class="tt">{lns(d["linhas"])}'
            + (f'<div class="p ln" style="animation-delay:{.3 + .55 * len(d["linhas"]):.2f}s">{d["p"]}</div>' if d.get('p') else '') + f'</div>{extra}{ROD}</div>')
def conta(d, q):  # número contando (GA4/GA5 aprovados): pergunta + número + frase
    cls = {'azul': '', 'laranja': 'lr'}[d['cor']]
    num = (f'<div class="big {"" if d.get("nitido") else "cur"}" style="position:absolute;left:9cqw;right:9cqw;top:{d.get("ny", 46)}cqw;{"" if d.get("nitido") else "filter:blur(1.1cqw);"}color:{d.get("ncor", "#fff")};font-size:{d.get("nfs", 14)}cqw" '
           + (f'data-ate="{d["ate"]}" data-suf="{d.get("suf", "")}">0{d.get("suf", "")}' if d.get('ate') else 'data-conta="1">R$ 000.000') + '</div>')
    return (f'<div class="art txt {cls} {q} gif"><img class="simb" src="{SIMB}"><div class="tt" style="top:16cqw">{lns(d["linhas"], .2, .4)}</div>{num}'
            f'<div class="p" style="position:absolute;left:9cqw;right:9cqw;top:{d.get("py", 76)}cqw;font-size:4.6cqw;line-height:1.3">{d["p"]}</div>{ROD}</div>')
def cartao(d, q):  # cartão branco sobre foto com 4 itens marcando
    its = ''.join(f'<div class="li" style="animation-delay:{.6 + k * .5:.1f}s"><i>{k + 1}</i>{t}</div>' for k, t in enumerate(d['itens']))
    return (f'<div class="art cb {q} gif"><img class="bg" src="{FO(d["f"])}"><img class="simb" src="{SIMB}"><div class="card"><div class="a">{d["a"]}</div><div class="p">{d["p"]}</div>{its}</div>'
            f'<div class="cta">Responda comigo · <i>link abaixo</i></div>{ROD}</div>')

L1 = 'Será que a sua família precisa de estruturação patrimonial?'
GRUPO = {
 'G017': (texto, dict(cor='azul', linhas=['Três famílias.', '<span class="o">Todas achavam que estava tudo certo.</span>', '<span style="font-size:5cqw;line-height:1.5;display:block;margin-top:3cqw">— O seu Antônio.<br>— A dona Regina.<br>— O seu Paulo.</span>'], p='Hoje, às <b>19h30</b>, eu conto o que aconteceu com cada uma e o que poderia ter sido diferente. Link abaixo.')),
 'G018': (amanha, dict(f='elaine_estudio_sorriso_2', am='Hoje', hr='19:30', q='Não assista sozinho. <b>Chame quem decide com você</b> para assistir junto.')),
 'G019': (foto, dict(f='elaine_escritorio_escuro', fr='Falta 1 hora.', g='Papel, caneta e quem decide com você.', cd=3600, cdr='Começa em')),
 'G020': (cartaz, dict(f='elaine_estudio_sorriso_1', hj='HOJE', nn='1ª NOITE · A SALA ABRIU', cc='Entre e pegue o seu lugar. <i>Link abaixo.</i>', cd=1800, cdr='Começa em')),
 'G022': (aovivo, dict(f='elaine_sala_blazer_azul', dia='Segunda-feira, 7 de dezembro', hr='19:30', a='1ª noite do Seminário:', b=L1.lower().capitalize())),
 'G023': (texto, dict(cor='branco', linhas=['Você levou a vida inteira para construir <b>a casa, o negócio</b> e', '<span class="se">a segurança de quem você ama.</span>'], p='É sobre isso que eu estou falando <b>agora, ao vivo.</b> Link abaixo.')),
 'G024': (cartao, dict(f='elaine_escritorio_escuro', a='O diagnóstico <span class="o">da sua família.</span>', p='Não é prova. É diagnóstico. Papel e caneta.', itens=['Pergunta um', 'Pergunta dois', 'Pergunta três', 'Pergunta quatro'])),
 'G025': (conta, dict(cor='laranja', linhas=['O apartamento que aparece', '<b>baratinho no Imposto de Renda.</b>'], p='Para o imposto da herança, conta <b>quanto ele vale hoje.</b> E quem paga é o seu filho.', ny=58, py=80)),
 'G026': (conta, dict(cor='azul', linhas=['O filho único', '<span class="o">que perdeu</span>'], ate=44, suf='%', nitido=1, nfs=34, ny=36, ncor='#ee7d31', p='Agora eu abro a conta do Rafael: o que os pais construíram e <b>o que o inventário levou.</b>', py=80)),
 'G027': (aovivo, dict(f='elaine_estudio_sorriso_3', dia='Ainda dá tempo · 1ª noite', hr='19:30', a='Ainda dá tempo:', b='a 1ª noite continua ao vivo no YouTube.')),
 'G028': (conta, dict(cor='azul', linhas=['Pegue o papel.', '<span class="o">Quanto vale hoje tudo</span>', '<span class="o">o que está no seu nome?</span>'], p='Agora eu mostro <b>a conta que o inventário faria</b> com o número da sua família.', ny=62, py=82)),
 'G029': (foto, dict(f='elaine_sala_blazer_azul', fr='"Meus filhos se entendem."', g='Hoje, com você no meio.', cta='Entre agora · <i>link abaixo</i>')),
 'G030': (ingresso, dict(f='elaine_estudio_sorriso_2', n='2ª', l1='Amanhã, a pergunta que todo pai e mãe me fazem:', l2='Se eu organizar, perco o controle?', dia='08/12', dw='TERÇA-FEIRA')),
}
API = {
 'A032': (texto, dict(cor='laranja', linhas=['<b>Falta 1 hora.</b>', 'Papel, caneta e', 'quem decide com você.'], extra='<div style="position:absolute;left:9cqw;bottom:13cqw;font-weight:700;font-size:16cqw;letter-spacing:-.03em;color:#141c26">19:30</div>')),
 'A033': (aovivo, dict(f='elaine_sala_blazer_azul', dia='1ª noite do Seminário', hr='19:30', a='Começou agora, ao vivo no YouTube:', b='toque em Acessar e entre.', cta='Toque em <i>Acessar</i>')),
 'A034': (texto, dict(cor='branco', linhas=['Ainda dá tempo.', 'A 1ª noite continua', '<span class="se">ao vivo, agora.</span>'], p='Toque em <b>Acessar</b> e entre.')),
 'A035': (foto, dict(f='elaine_escritorio_escuro', fr='Entre agora.', g='O número da sua família sai hoje.', cta='Toque em <i>Acessar</i>')),
}
JS = '''window.quadro=t=>{document.querySelectorAll("[data-cd]").forEach(n=>{let s=Math.max(0,+n.dataset.cd-Math.floor(t/1000)),p=v=>String(v).padStart(2,"0");n.textContent=p(Math.floor(s/3600))+"h "+p(Math.floor(s/60)%60)+"m "+p(s%60)+"s"});
document.querySelectorAll("[data-ate]").forEach(n=>{let f=Math.min(t/2000,1);n.textContent=Math.round(+n.dataset.ate*(1-Math.pow(1-f,3)))+n.dataset.suf});
document.querySelectorAll("[data-conta]").forEach(n=>{let v=String(100000+Math.floor((Math.sin(Math.floor(t/140)*12.9898)*43758.5453%1+1)%1*899999));n.textContent="R$ "+v.slice(0,3)+"."+v.slice(3)})}'''
def doc(fn, d, q): return f'<!doctype html><html><head><meta charset=utf-8><link href="https://fonts.googleapis.com/css2?family=Instrument+Serif:ital@1&display=swap" rel="stylesheet"><style>{CSS}</style></head><body>{fn(d, q)}<script>{JS}</script></body></html>'
def nome_arq(i): return f'sem_07_n1v3_{i.lower()}'
CH = '/Users/admcsm/Library/Caches/ms-playwright/chromium_headless_shell-1248/chrome-headless-shell-mac-arm64/chrome-headless-shell'
FPS, SEG = 15, 4.0
if __name__ == '__main__':
    os.makedirs(O, exist_ok=True)
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path=CH)
        for i, (fn, d) in API.items():
            if SO and i not in SO: continue
            pg = b.new_page(viewport={'width': 1080, 'height': 1080}); pg.set_content(doc(fn, d, 'q1')); pg.wait_for_timeout(1200)
            pg.evaluate("()=>{document.getAnimations().forEach(a=>{a.pause();a.currentTime=3500});window.quadro(9e9)}")
            pg.screenshot(path=f'{O}/{nome_arq(i)}.jpg', type='jpeg', quality=90); pg.close(); print(i, 'jpg')
        for i, (fn, d) in GRUPO.items():
            if SO and i not in SO: continue
            pg = b.new_page(viewport={'width': 1080, 'height': 1350}); pg.set_content(doc(fn, d, 'q5')); pg.wait_for_timeout(1200)
            t = tempfile.mkdtemp(); n = int(FPS * SEG)
            for k in range(n):
                ms = k * 1000 / FPS
                pg.evaluate("t=>{document.getAnimations().forEach(a=>{a.pause();a.currentTime=t});window.quadro(t)}", ms)
                pg.screenshot(path=f'{t}/{k:03d}.png')
            subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-framerate', str(FPS), '-i', f'{t}/%03d.png', '-vf', 'format=yuv420p', '-c:v', 'libx264', '-crf', '21', '-movflags', '+faststart', '-an', f'{O}/{nome_arq(i)}.mp4'], check=True)
            subprocess.run(['sips', '-s', 'format', 'jpeg', '-s', 'formatOptions', '90', f'{t}/{int(n * .8):03d}.png', '--out', f'{O}/{nome_arq(i)}.jpg'], capture_output=True)
            pg.close(); print(i, 'mp4')
        b.close()
