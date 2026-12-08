"""GIF do 'Exercício no papel' (GRUPO linha 48, 2ª noite, 08/12). Pedido do Marcos 14h40: 'uma imagem ou GIF, GIF seria mais interessante'.
Molde v3 da 1ª noite (noite1/artes3.py, cartão azul do Instagram): linhas entrando, as duas contas (× 0,15 e × 0,44) aparecendo uma por vez.
Uso: ~/mp7-engine/.venv/bin/python noite2/papel_gif.py <saída>  →  sem_07_n2_papel.mp4/.jpg"""
import os, sys, subprocess, tempfile
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H + '/../noite1'); sys.dont_write_bytecode = True
O = os.path.abspath(sys.argv[1]); sys.argv = ['x', O]
import artes3 as A
def linha(d, sim, txt, cor):
    return (f'<div class="ln" style="animation-delay:{d}s;display:flex;align-items:baseline;gap:5cqw;margin-top:5cqw;align-items:center">'
            f'<div style="font-weight:700;font-size:12cqw;letter-spacing:-.03em;color:{cor};min-width:38cqw;white-space:nowrap">{sim}</div>'
            f'<div style="font-size:4.8cqw;line-height:1.25;color:#fff">{txt}</div></div>')
def papel(d, q):
    corpo = (A.lns(['Antes das 19h30,', '<span class="o">faça a conta no papel.</span>'], .2, .45)
             + '<div class="ln" style="animation-delay:1.2s;margin-top:6cqw;font-size:5cqw;line-height:1.3;color:#dfe5ea">'
               'Quanto vale hoje <b style="color:#fff">tudo o que está no seu nome?</b></div>'
             + linha(1.9, '× 0,15', 'custa<br><b>um inventário</b>', '#ffffff')
             + linha(2.6, '× 0,44', 'se perde<br><b>vendendo às pressas</b>', '#ee7d31')
)
    return f'<div class="art txt {q} gif"><img class="simb" src="{A.SIMB}"><div class="tt" style="top:24cqw">{corpo}</div>{A.ROD}</div>'
FPS, SEG = 15, 5.0
with A.sync_playwright() as p:
    b = p.chromium.launch(executable_path=A.CH); pg = b.new_page(viewport={'width': 1080, 'height': 1350})
    pg.set_content(A.doc(papel, {}, 'q5')); pg.wait_for_timeout(1500)
    t = tempfile.mkdtemp(); n = int(FPS * SEG)
    for k in range(n):
        pg.evaluate("t=>{document.getAnimations().forEach(a=>{a.pause();a.currentTime=t});window.quadro(t)}", k * 1000 / FPS); pg.screenshot(path=f'{t}/{k:03d}.png')
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-framerate', str(FPS), '-i', f'{t}/%03d.png', '-vf', 'format=yuv420p', '-c:v', 'libx264', '-crf', '21', '-movflags', '+faststart', '-an', f'{O}/sem_07_n2_papel.mp4'], check=True)
    subprocess.run(['sips', '-s', 'format', 'jpeg', '-s', 'formatOptions', '90', f'{t}/{n - 1:03d}.png', '--out', f'{O}/sem_07_n2_papel.jpg'], capture_output=True)
    for k in (8, 30, 45): subprocess.run(['cp', f'{t}/{k:03d}.png', f'{O}/quadro_{k}.png'])
    b.close(); print('ok', O)
