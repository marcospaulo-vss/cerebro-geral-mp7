"""GIF do 'Exercício no papel' (GRUPO linha 48, 2ª noite, 08/12).
v1 (cartão azul só de texto) reprovada pelo Marcos 14h45 ('não gostei muito'); escolheu 'papel de verdade':
folha clara pautada, a conta escrita à mão linha por linha, com os resultados em R$ contando. Valor de EXEMPLO (R$ 1.000.000), marcado como exemplo.
Uso: ~/mp7-engine/.venv/bin/python noite2/papel_gif.py <saída>  →  sem_07_n2_papel.mp4/.jpg"""
import os, sys, subprocess, tempfile
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H + '/../noite1'); sys.dont_write_bytecode = True
O = os.path.abspath(sys.argv[1]); sys.argv = ['x', O]
import artes3 as A
CSS = A.CSS + '''
.pp{position:absolute;inset:0;background:#141c26}
.folha{position:absolute;left:7cqw;right:7cqw;top:21cqw;bottom:16cqw;background:#fbf7ee;border-radius:1.2cqw;transform:rotate(-1.2deg);
 box-shadow:0 2cqw 5cqw rgba(0,0,0,.45);background-image:repeating-linear-gradient(#fbf7ee 0 8.2cqw,#c9d7e6 8.2cqw 8.4cqw);background-position:0 5cqw}
.folha:before{content:"";position:absolute;left:10cqw;top:0;bottom:0;width:.3cqw;background:#e8a7a0}
.mao{font-family:"Caveat",cursive;color:#1f3a63;font-size:7.2cqw;line-height:8.4cqw;position:absolute;left:13cqw;right:4cqw;white-space:nowrap}
.mao.l{clip-path:inset(0 100% 0 0);animation:esc 1.4s linear forwards}
.mao .r{color:#c4511a}.mao .ex{font-size:4.6cqw;color:#7a8794}
.risco{position:absolute;left:13cqw;height:.5cqw;background:#1f3a63;width:0;animation:ris .4s ease-out forwards}
.circ{position:absolute;border:.6cqw solid #ee7d31;border-radius:50%;opacity:0;animation:ap .6s ease-out forwards}
@keyframes esc{to{clip-path:inset(0 0 0 0)}}@keyframes ris{to{width:58cqw}}
.topo{position:absolute;left:9cqw;right:20cqw;top:7cqw;color:#fff;font-size:6.6cqw;line-height:1.1;letter-spacing:-.02em}
'''
def L(d, y, h): return f'<div class="mao l" style="top:{y}cqw;animation-delay:{d}s">{h}</div>'
def papel():
    return ('<div class="art q5 gif" style="background:#141c26"><div class="pp"></div><img class="simb" src="' + A.SIMB + '">'
            '<div class="topo ln" style="animation-delay:.1s">Antes das 19h30, <span class="o">faça a conta no papel.</span></div>'
            '<div class="folha">'
            + L(.8, 4.6, 'Tudo no meu nome:')
            + L(2.4, 13, '<b>R$ 1.000.000</b> <span class="ex">(exemplo)</span>')
            + L(4.4, 29.8, '× 0,15 = <b><span data-ate="150000" data-t0="5600">R$ 0</span></b>')
            + L(7.2, 38.2, '<span class="ex">↳ custo do inventário</span>')
            + L(9.0, 55, '× 0,44 = <b class="r"><span data-ate="440000" data-t0="10200">R$ 0</span></b>')
            + L(12.6, 63.4, '<span class="ex">↳ vendendo às pressas</span>')
            + '<div class="circ" style="left:34cqw;top:52.5cqw;width:38cqw;height:13cqw;animation-delay:14.4s"></div>'
            + L(15.4, 76.6, 'Guarde para as <b class="r">19h30!</b>')
            + '</div>' + A.ROD + '</div>')
JS = '''window.quadro=t=>{document.querySelectorAll("[data-ate]").forEach(n=>{let f=Math.max(0,Math.min((t-+n.dataset.t0)/1800,1));
n.textContent="R$ "+Math.round(+n.dataset.ate*(1-Math.pow(1-f,3))).toLocaleString("pt-BR")})}'''
DOC = ('<!doctype html><html><head><meta charset=utf-8><link href="https://fonts.googleapis.com/css2?family=Caveat:wght@500;700&family=Instrument+Serif:ital@1&display=swap" rel="stylesheet">'
       f'<style>{CSS}</style></head><body>{papel()}<script>{JS}</script></body></html>')
FPS, SEG = 12, 21.0
with A.sync_playwright() as p:
    b = p.chromium.launch(executable_path=A.CH); pg = b.new_page(viewport={'width': 1080, 'height': 1350})
    pg.set_content(DOC); pg.wait_for_timeout(2500)
    t = tempfile.mkdtemp(); n = int(FPS * SEG)
    for k in range(n):
        pg.evaluate("t=>{document.getAnimations().forEach(a=>{a.pause();a.currentTime=t});window.quadro(t)}", k * 1000 / FPS); pg.screenshot(path=f'{t}/{k:03d}.png')
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-framerate', str(FPS), '-i', f'{t}/%03d.png', '-vf', 'format=yuv420p', '-c:v', 'libx264', '-crf', '21', '-movflags', '+faststart', '-an', f'{O}/sem_07_n2_papel.mp4'], check=True)
    subprocess.run(['sips', '-s', 'format', 'jpeg', '-s', 'formatOptions', '90', f'{t}/{n - 1:03d}.png', '--out', f'{O}/sem_07_n2_papel.jpg'], capture_output=True)
    subprocess.run(['cp', f'{t}/040.png', f'{O}/quadro_40.png']); b.close(); print('ok')
