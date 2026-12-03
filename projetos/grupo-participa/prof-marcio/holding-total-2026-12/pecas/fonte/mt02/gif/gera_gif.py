"""tipo: script
atualizado: 2026-12-03
GIF do Meteórico HT34 · mensagem 1 (ideia do Marcos Paulo, 02/12 20h21): "seu primeiro cliente está a uma mensagem de distância",
a mensagem vira dinheiro. Renderiza gif.html quadro a quadro no Chrome e junta em MP4 (vai no SendFlow com gifPlayback).
Uso, desta pasta: python3 -I gera_gif.py <saída.mp4> [gif.html]"""
import os, subprocess, sys, tempfile
CH = '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome'; FPS, DUR = 12, 6.5
d = tempfile.mkdtemp(); p = 'file://' + os.path.abspath(sys.argv[2] if len(sys.argv) > 2 else 'gif.html')
for i in range(int(FPS * DUR)):
    subprocess.run([CH, '--headless=new', '--disable-gpu', '--hide-scrollbars', '--virtual-time-budget=3000', '--window-size=1080,1350',
                    f'--screenshot={d}/f{i:03d}.png', f'{p}#{i / FPS:.3f}'], capture_output=True)
subprocess.run(['ffmpeg', '-loglevel', 'error', '-y', '-framerate', str(FPS), '-i', f'{d}/f%03d.png', '-vf', 'scale=1080:1350,format=yuv420p',
                '-c:v', 'libx264', '-profile:v', 'main', '-crf', '24', '-movflags', '+faststart', '-an', sys.argv[1]], check=True)
subprocess.run(['cp', f'{d}/f070.png', sys.argv[1].replace('.mp4', '_quadro.png')])
print(sys.argv[1], os.path.getsize(sys.argv[1]))
