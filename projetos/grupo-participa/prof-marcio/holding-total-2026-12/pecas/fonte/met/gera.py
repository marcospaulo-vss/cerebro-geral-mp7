"""tipo: script · atualizado: 2026-12-08
Foto do grupo exclusivo do Meteórico da base (Onda 3 HT34): identidade Time Holding Brasil, tema três células, Marcio à direita. Sem marca do Holding Total.
Uso: python3 -I gera.py (Chrome headless; saída em ../../artes/ht34_met_foto_grupo.jpg)"""
import os, subprocess
D = os.path.dirname(os.path.abspath(__file__)); A = os.path.join(D, '..', '..', 'artes'); CH = '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome'
CEL = lambda t, on: f'<div style="width:150px;height:96px;border-radius:18px;border:5px solid {"#f5a524" if on else "#ffffff"};background:{"#f5a524" if on else "rgba(255,255,255,.08)"};color:{"#0b1f4b" if on else "#fff"};font:800 54px/86px \'Red Hat Display\',Arial;text-align:center">{t}</div>'
H = f"""<html><head><link href="https://fonts.googleapis.com/css2?family=Red+Hat+Display:wght@700;800;900&display=swap" rel="stylesheet"></head>
<body style="margin:0;width:800px;height:800px;overflow:hidden;background:radial-gradient(circle at 70% 40%,#1c3a86 0,#0b1f4b 55%,#06122e 100%);position:relative;font-family:'Red Hat Display',Arial">
<div style="position:absolute;right:-70px;bottom:0;width:568px;height:800px;background:url(marcio.png) center top/cover;-webkit-mask-image:linear-gradient(to right,transparent 0,#000 30%)"></div>
<div style="position:absolute;left:56px;top:150px;display:flex;flex-direction:column;align-items:flex-start;gap:0">
{CEL('1',False)}<div style="width:5px;height:34px;background:#fff;margin-left:72px"></div>
{CEL('2',False)}<div style="width:5px;height:34px;background:#fff;margin-left:72px"></div>
{CEL('3',True)}</div>
<div style="position:absolute;left:0;right:0;top:40px;text-align:left;padding-left:56px;color:#fff;font:900 64px/1 'Red Hat Display'">3 CÉLULAS <span style="color:#f5a524">2027</span></div>
<div style="position:absolute;left:0;bottom:0;width:800px;height:120px;background:#f5a524;color:#0b1f4b;font:900 60px/120px 'Red Hat Display';text-align:center;letter-spacing:2px">GRUPO DOS ALUNOS</div>
</body></html>"""
f = os.path.join(D, 'foto.html'); open(f, 'w').write(H); png = os.path.join(D, 'foto.png')
subprocess.run([CH, '--headless=new', '--disable-gpu', '--hide-scrollbars', '--virtual-time-budget=4000', '--window-size=800,800', f'--screenshot={png}', 'file://' + f], capture_output=True)
out = os.path.join(A, 'ht34_met_foto_grupo.jpg')
subprocess.run(['sips', '-s', 'format', 'jpeg', '-s', 'formatOptions', '90', png, '--out', out], capture_output=True); print(out)
