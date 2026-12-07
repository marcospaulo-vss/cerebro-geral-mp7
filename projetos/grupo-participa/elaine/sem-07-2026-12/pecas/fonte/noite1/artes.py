"""Artes da 1ª noite (07/12), grupo 1080x1350 e API 1080x1080, no molde do live1/arte_hoje.py (padrão do Instagram do Seminário),
variando foto e fundo: laranja (padrão), escuro (azul-noite com destaque laranja) e vivo (escuro com selo vermelho AO VIVO).
Uso: python3 -I noite1/artes.py <saída>  →  sem_07_cpl1_<id>.jpg"""
import base64, os, re, subprocess, sys, tempfile
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H); sys.dont_write_bytecode = True; import pecas as PC
P = os.path.normpath(H + '/../../..'); MARCA = P + '/painel/marca'; FOT = os.path.normpath(P + '/../referencias/fotos')
O = os.path.abspath(sys.argv[1]); os.makedirs(O, exist_ok=True)
def b64(p, m): return f'data:{m};base64,' + base64.b64encode(open(p, 'rb').read()).decode()
def branco(svg): s = re.sub(r'fill:\s*#[0-9a-fA-F]{6}', 'fill:#ffffff', open(f'{MARCA}/{svg}').read()); return 'data:image/svg+xml;base64,' + base64.b64encode(s.encode()).decode()
FOTOS = {}
def foto(n):
    if n not in FOTOS:
        t = tempfile.mkdtemp() + '/f.jpg'; subprocess.run(['sips', '-Z', '1400', '-s', 'format', 'jpeg', f'{FOT}/{n}', '--out', t], capture_output=True); FOTOS[n] = b64(t, 'image/jpeg')
    return FOTOS[n]
LOGO, N4, N7 = branco('sem-horizontal.svg'), b64(f'{MARCA}/neuetra-400.woff2', 'font/woff2'), b64(f'{MARCA}/neuetra-700.woff2', 'font/woff2')
COR = {'laranja': ('#ee7d31', '#141c26', '#141c26'), 'escuro': ('#141c26', '#ee7d31', '#ee7d31'), 'vivo': ('#141c26', '#ee7d31', '#ee7d31')}
def html(h, fundo, fot, T1, T2, noite='1ª'):
    bg, dest, box = COR[fundo]; fh, h1, m, y = (470, 132, 52, (580, 900)) if h > 1100 else (330, 116, 46, (430, 700))
    selo = '<div class="f vv"><i></i>AO VIVO</div>' if fundo == 'vivo' else ''
    css = (f'@font-face{{font-family:N;src:url({N4}) format("woff2");font-weight:400}}@font-face{{font-family:N;src:url({N7}) format("woff2");font-weight:700 900}}'
      f'*{{margin:0;padding:0;box-sizing:border-box}}html,body{{width:1080px;height:{h+200}px;overflow:hidden;background:{bg};font-family:N,sans-serif;color:#fff;position:relative}}'
      f'.f{{position:absolute}}.ft{{left:76px;right:76px;top:66px;height:{fh}px;overflow:hidden;border-radius:6px}}.ft img{{width:100%;height:100%;object-fit:cover;object-position:50% 28%}}'
      f'h1{{font-weight:900;font-size:{h1}px;line-height:.95;letter-spacing:-.02em}}h1 b,.m b{{color:{dest}}}.m{{font-size:{m}px;line-height:1.22;max-width:900px;margin-top:22px}}'
      f'.ds{{display:flex;gap:20px;align-items:center}}.ds div{{background:{"#141c26" if fundo == "laranja" else "#ee7d31"};padding:18px 24px 14px;text-align:center;line-height:1}}'
      f'.ds small{{display:block;color:{"#ee7d31" if fundo == "laranja" else "#141c26"};font-size:26px;letter-spacing:.2em;font-weight:700}}.ds b{{font-size:92px;font-weight:700}}'
      f'.ds .tn{{background:none;text-align:left;padding-left:14px}}.ds .tn small{{color:#fff}}.ds .tn b{{color:{box};font-size:78px}}'
      f'.vv{{left:100px;top:90px;background:#e11d2e;color:#fff;font-weight:700;font-size:34px;letter-spacing:.12em;padding:12px 22px 8px;border-radius:6px;display:flex;align-items:center;gap:14px}}'
      f'.vv i{{width:18px;height:18px;border-radius:50%;background:#fff;display:block}}'
      f'.rod{{left:76px;right:76px;top:{h-126}px;display:flex;justify-content:space-between;font-size:31px;line-height:1.15;text-transform:uppercase}}.rod b{{display:block;font-weight:700}}.rod .r{{text-align:right}}')
    ds = f'<div class=ds><div><small>DEZ</small><b>07</b></div><div><small>DEZ</small><b>08</b></div><div><small>DEZ</small><b>09</b></div><div class=tn><small>{noite} NOITE</small><b>19:30</b></div></div>'
    rod = '<div class="f rod"><div><b>Elaine</b>Montenegro</div><div class="r"><b>Estruturação</b>Patrimonial da família</div></div>'
    curto = len(re.sub('<[^>]+>', '', T1)) <= 13
    if not curto: css = css.replace(f'font-size:{h1}px', f'font-size:{int(h1*.82)}px')
    lg = f'<img style="width:300px;margin-top:34px;display:block" src="{LOGO}">' if h > 1100 and curto else ''
    return (f'<!doctype html><meta charset=utf-8><style>{css}</style><div style="position:absolute;top:100px;left:0;width:1080px;height:{h}px;overflow:hidden"><div class="f ft"><img src="{foto(fot)}"></div>{selo}'
            f'<div class=f style="left:76px;right:76px;top:{y[0]}px"><h1>{T1}</h1><div class=m>{T2}</div><div style="margin-top:44px">{ds}</div>{lg}</div>' + rod + '</div>')
chrome = '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome'
so = sys.argv[2:]
for i, h, a in [(i, 1350, v[2]) for i, v in PC.GRUPO.items()] + [(i, 1080, v[4]) for i, v in PC.API.items()]:
    if so and i not in so: continue
    k = PC.img(i)[:-4]; f, png = f'{O}/{k}.html', f'{O}/{k}.png'; open(f, 'w').write(html(h, *a, noite='2ª' if i == 'G030' else '1ª'))
    subprocess.run([chrome, '--headless=new', '--disable-gpu', '--hide-scrollbars', f'--window-size=1080,{h+200}', '--virtual-time-budget=8000', '--screenshot=' + png, 'file://' + f], capture_output=True)
    subprocess.run(['sips', '--cropOffset', '0', '0', '-c', str(h), '1080', png], capture_output=True); subprocess.run(['sips', '-s', 'format', 'jpeg', '-s', 'formatOptions', '90', png, '--out', f'{O}/{k}.jpg'], capture_output=True); os.remove(f); os.remove(png); print(k)
