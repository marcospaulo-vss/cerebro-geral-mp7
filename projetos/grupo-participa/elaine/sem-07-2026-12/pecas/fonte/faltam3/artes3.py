"""Faltam 2 e Falta 1 (04/12, pedido do Marcos Paulo): mesmo padrão laranja do Instagram da arte do Faltam 3 (artes2.py).
API: imagem fixa 1080x1080. Grupo: GIF (MP4 com gifPlayback) 1080x1350, foto parada, só o texto se mexe (número pulsando e a caixa do 07 acendendo).
Uso: python3 -I artes3.py <saida>  →  sem_07_f2_api.jpg, sem_07_f1_api.jpg, sem_07_f2_grupo.mp4, sem_07_f1_grupo.mp4 (+ .jpg do 1º quadro)"""
import base64, os, re, subprocess, sys, tempfile
from playwright.sync_api import sync_playwright
H = os.path.dirname(os.path.abspath(__file__)); P = os.path.normpath(H + '/../../..'); MARCA = P + '/painel/marca'; FOT = os.path.normpath(P + '/../referencias/fotos')
O = os.path.abspath(sys.argv[1]); os.makedirs(O, exist_ok=True)
def b64(p, m): return f'data:{m};base64,' + base64.b64encode(open(p, 'rb').read()).decode()
def branco(svg): s = re.sub(r'fill:\s*#[0-9a-fA-F]{6}', 'fill:#ffffff', open(f'{MARCA}/{svg}').read()); return 'data:image/svg+xml;base64,' + base64.b64encode(s.encode()).decode()
t = tempfile.mkdtemp() + '/f.jpg'; subprocess.run(['sips', '-Z', '1400', '-s', 'format', 'jpeg', f'{FOT}/elaine_estudio_sorriso_1.jpg', '--out', t], capture_output=True)
FOTO, LOGO, N4, N7 = b64(t, 'image/jpeg'), branco('sem-horizontal.svg'), b64(f'{MARCA}/neuetra-400.woff2', 'font/woff2'), b64(f'{MARCA}/neuetra-700.woff2', 'font/woff2')
CSS = '''@font-face{font-family:N;src:url(%s) format("woff2");font-weight:400}@font-face{font-family:N;src:url(%s) format("woff2");font-weight:700 900}
*{margin:0;padding:0;box-sizing:border-box}html,body{width:1080px;height:%dpx;overflow:hidden;background:#ee7d31;font-family:N,sans-serif;color:#fff;position:relative}
.f{position:absolute}.ft{left:76px;right:76px;top:66px;overflow:hidden;border-radius:6px}.ft img{width:100%%;height:100%%;object-fit:cover;object-position:50%% 22%%}
h1{font-weight:900;font-size:%dpx;line-height:.95;letter-spacing:-.02em}h1 b{color:#141c26;display:inline-block;transform-origin:20%% 60%%}
.m{font-size:%dpx;line-height:1.22;max-width:900px}.m b{color:#141c26}
.ds{display:flex;gap:20px;align-items:center}.ds div{background:#141c26;padding:18px 24px 14px;text-align:center;line-height:1}.ds small{display:block;color:#ee7d31;font-size:26px;letter-spacing:.2em;font-weight:700}.ds b{font-size:92px;font-weight:700}
.ds .tn{background:none;text-align:left;padding-left:14px}.ds .tn small{color:#fff}.ds .tn b{color:#141c26;font-size:78px}
.rod{left:76px;right:76px;bottom:52px;display:flex;justify-content:space-between;font-size:31px;line-height:1.15;text-transform:uppercase}.rod b{display:block;font-weight:700}.rod .r{text-align:right}
.anim h1 b{animation:pulsa 1.2s ease-in-out infinite}.anim .d7{animation:acende 1.2s ease-in-out infinite}
@keyframes pulsa{0%%,100%%{transform:scale(1)}50%%{transform:scale(1.08)}}
@keyframes acende{0%%,100%%{box-shadow:0 0 0 0 rgba(255,255,255,0)}50%%{box-shadow:0 0 0 10px rgba(255,255,255,.85)}}'''
ROD = '<div class="f rod"><div><b>Elaine</b>Montenegro</div><div class="r"><b>Estruturação</b>Patrimonial da família</div></div>'
DS = '<div class=ds><div class=d7><small>DEZ</small><b>07</b></div><div><small>DEZ</small><b>08</b></div><div><small>DEZ</small><b>09</b></div><div class=tn><small>TRÊS NOITES</small><b>19:30</b></div></div>'
PECAS = {'f2': ('Faltam <b>2 dias.</b>', 'Na segunda, anote no papel <b>quanto custa o inventário</b>.'),
         'f1': ('Falta <b>1 dia.</b>', '<b>Amanhã, 19h30,</b> ao vivo no YouTube. Chame quem decide com você.')}
def html(k, h, fh, h1, m, y, anim):
    a, s = PECAS[k]
    corpo = (f'<div class="f ft" style="height:{fh}px"><img src="{FOTO}"></div>'
             f'<div class=f style="left:76px;right:76px;top:{y[0]}px"><h1>{a}</h1><div class=m style="margin-top:22px">{s}</div></div>'
             f'<div class=f style="left:76px;right:76px;top:{y[1]}px">{DS}</div>'
             + (f'<img class=f style="left:76px;top:{y[1]+178}px;width:320px" src="{LOGO}">' if h > 1100 else '') + ROD)
    return f'<!doctype html><meta charset=utf-8><style>{CSS % (N4, N7, h, h1, m)}</style><body class="{"anim" if anim else ""}">{corpo}</body>'
CH = '/Users/admcsm/Library/Caches/ms-playwright/chromium_headless_shell-1248/chrome-headless-shell-mac-arm64/chrome-headless-shell'
FPS, SEG = 15, 2.4
with sync_playwright() as p:
    b = p.chromium.launch(executable_path=CH)
    for k in PECAS:
        pg = b.new_page(viewport={'width': 1080, 'height': 1080}); pg.set_content(html(k, 1080, 330, 112, 44, (430, 700), False)); pg.wait_for_timeout(600)
        pg.screenshot(path=f'{O}/sem_07_{k}_api.jpg', type='jpeg', quality=90); pg.close()
        pg = b.new_page(viewport={'width': 1080, 'height': 1350}); pg.set_content(html(k, 1350, 470, 128, 50, (580, 900), True)); pg.wait_for_timeout(600)
        d = tempfile.mkdtemp()
        for i in range(int(FPS * SEG)):
            pg.evaluate("t=>document.getAnimations().forEach(a=>{a.pause();a.currentTime=t})", i * 1000 / FPS)
            pg.screenshot(path=f'{d}/{i:03d}.png')
        subprocess.run(['cp', f'{d}/000.png', f'{O}/sem_07_{k}_grupo_quadro.png'])
        subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-framerate', str(FPS), '-i', f'{d}/%03d.png', '-vf', 'format=yuv420p', '-c:v', 'libx264', '-crf', '20', '-movflags', '+faststart', '-an', f'{O}/sem_07_{k}_grupo.mp4'], check=True)
        subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', f'{d}/018.png', f'{O}/sem_07_{k}_grupo_pico.jpg'], check=True)
        pg.close(); print(k, 'ok')
    b.close()
