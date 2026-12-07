"""CPL 1 · É hoje (07/12) para inscritos: API 1080 e grupo 1350. Molde: mql/arte_noite1.py: mesmo padrão do Faltam 3 v2 (04/12).
Base: Faltam 3 dias · v2 (04/12, Marcos Paulo reprovou a v1 escura): padrão do Instagram do Seminário (fundo laranja, logo branca,
datas 07/08/09 em caixas, rodapé com os dois nomes), foto clara de estúdio, motivo: 2027 e as regras novas da herança.
Uso: python3 -I artes2.py <saida>  →  sem_07_f3v2_grupo.jpg (1080x1350) e sem_07_f3v2_api.jpg (1080x1080)"""
import base64, os, re, subprocess, sys, tempfile
H = os.path.dirname(os.path.abspath(__file__)); P = os.path.normpath(H + '/../../..'); MARCA = P + '/painel/marca'; FOT = os.path.normpath(P + '/../referencias/fotos')
O = os.path.abspath(sys.argv[1]); os.makedirs(O, exist_ok=True)
def b64(p, m): return f'data:{m};base64,' + base64.b64encode(open(p, 'rb').read()).decode()
def branco(svg): s = re.sub(r'fill:\s*#[0-9a-fA-F]{6}', 'fill:#ffffff', open(f'{MARCA}/{svg}').read()); return 'data:image/svg+xml;base64,' + base64.b64encode(s.encode()).decode()
t = tempfile.mkdtemp() + '/f.jpg'; subprocess.run(['sips', '-Z', '1400', '-s', 'format', 'jpeg', f'{FOT}/elaine_estudio_sorriso_1.jpg', '--out', t], capture_output=True)
FOTO, LOGO, N4, N7 = b64(t, 'image/jpeg'), branco('sem-horizontal.svg'), b64(f'{MARCA}/neuetra-400.woff2', 'font/woff2'), b64(f'{MARCA}/neuetra-700.woff2', 'font/woff2')
CSS = '''@font-face{font-family:N;src:url(%s) format("woff2");font-weight:400}@font-face{font-family:N;src:url(%s) format("woff2");font-weight:700 900}
*{margin:0;padding:0;box-sizing:border-box}html,body{width:1080px;height:%dpx;overflow:hidden;background:#ee7d31;font-family:N,sans-serif;color:#fff;position:relative}
.f{position:absolute}.ft{left:76px;right:76px;top:66px;height:%dpx;overflow:hidden;border-radius:6px}.ft img{width:100%%;height:100%%;object-fit:cover;object-position:50%% 22%%}
.lg{left:76px;width:470px}.k{font-size:30px;letter-spacing:.22em;font-weight:700;color:#141c26}
h1{font-weight:900;font-size:%dpx;line-height:.95;letter-spacing:-.02em}h1 b{color:#141c26}
.m{font-size:%dpx;line-height:1.22;max-width:900px}.m b{color:#141c26}
.ds{display:flex;gap:20px;align-items:center}.ds div{background:#141c26;padding:18px 24px 14px;text-align:center;line-height:1}.ds small{display:block;color:#ee7d31;font-size:26px;letter-spacing:.2em;font-weight:700}.ds b{font-size:92px;font-weight:700}
.ds .tn{background:none;text-align:left;padding-left:14px}.ds .tn small{color:#fff}.ds .tn b{color:#141c26;font-size:78px}
.rod{left:76px;right:76px;bottom:52px;display:flex;justify-content:space-between;font-size:31px;line-height:1.15;text-transform:uppercase}.rod b{display:block;font-weight:700}.rod .r{text-align:right}'''
ROD = '<div class="f rod"><div><b>Elaine</b>Montenegro</div><div class="r"><b>Estruturação</b>Patrimonial da família</div></div>'
DS = '<div class=ds><div><small>DEZ</small><b>07</b></div><div><small>DEZ</small><b>08</b></div><div><small>DEZ</small><b>09</b></div><div class=tn><small>TRÊS NOITES</small><b>19:30</b></div></div>'
def peca(h, foto_h, h1, m, y, T1, T2):
    return (f'<div class="f ft" style="height:{foto_h}px"><img src="{FOTO}"></div>'
            f'<div class=f style="left:76px;right:76px;top:{y[0]}px"><h1>{T1}</h1><div class=m style="margin-top:22px">{T2}</div></div>'
            f'<div class=f style="left:76px;right:76px;top:{y[1]}px">{DS}</div>' + (f'<img class="f lg" style="top:{y[1]+178}px;width:320px" src="{LOGO}">' if h > 1100 else '') + ROD)
P2 = {'sem_07_cpl1_hoje_api': (1080, 330, 112, 44, (430, 700), 'É hoje, <b>19h30.</b>', 'Será que a sua família precisa de <b>estruturação patrimonial?</b>'),
      'sem_07_cpl1_hoje_grupo': (1350, 470, 128, 50, (580, 900), 'É hoje, <b>19h30.</b>', 'Será que a sua família precisa de <b>estruturação patrimonial?</b>')}
chrome = '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome'
for k, (h, fh, h1, m, y, T1, T2) in P2.items():
    f, png = f'{O}/{k}.html', f'{O}/{k}.png'
    open(f, 'w').write(f'<!doctype html><meta charset=utf-8><style>{CSS % (N4, N7, h, fh, h1, m)}</style>' + peca(h, fh, h1, m, y, T1, T2))
    subprocess.run([chrome, '--headless=new', '--disable-gpu', '--hide-scrollbars', f'--window-size=1080,{h}', '--virtual-time-budget=8000', '--screenshot=' + png, 'file://' + f], capture_output=True)
    subprocess.run(['sips', '-s', 'format', 'jpeg', '-s', 'formatOptions', '90', png, '--out', f'{O}/{k}.jpg'], capture_output=True); os.remove(f); os.remove(png)
print('ok')
