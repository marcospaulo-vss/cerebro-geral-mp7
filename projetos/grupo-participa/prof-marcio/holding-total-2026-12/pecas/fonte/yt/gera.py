"""tipo: script · atualizado: 2026-12-08
Imagens do e-mail do vídeo do credor no estilo YouTube: thumb com botão de play e duração (thumb_play.jpg) e avatar redondo do canal (avatar.png).
Uso: python3 -I gera.py (Chrome headless; saída em ../../artes/)"""
import os, subprocess
D = os.path.dirname(os.path.abspath(__file__)); A = os.path.join(D, '..', '..', 'artes'); CH = '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome'
T = """<html><body style="margin:0;width:1280px;height:720px;position:relative;background:url(thumb.jpg) 0 0/1280px 720px">
<div style="position:absolute;left:50%;top:50%;width:204px;height:144px;margin:-72px 0 0 -102px;background:#FF0000;border-radius:40px;box-shadow:0 6px 30px rgba(0,0,0,.45)">
<div style="position:absolute;left:78px;top:40px;width:0;height:0;border-left:64px solid #fff;border-top:32px solid transparent;border-bottom:32px solid transparent"></div></div>
<div style="position:absolute;right:22px;bottom:22px;background:rgba(0,0,0,.85);color:#fff;font:600 34px Roboto,Arial,sans-serif;padding:6px 14px;border-radius:8px">7:22</div></body></html>"""
V = """<html><body style="margin:0;width:160px;height:160px;background:#fff"><div style="width:160px;height:160px;border-radius:50%;background:url(marcio.png) center 12%/cover"></div></body></html>"""
for nome, h, w, hh, ext in [('thumb_play', T, 1280, 720, 'jpg'), ('avatar', V, 160, 160, 'png')]:
    f = os.path.join(D, nome + '.html'); open(f, 'w').write(h); png = os.path.join(D, nome + '.png')
    subprocess.run([CH, '--headless=new', '--disable-gpu', '--hide-scrollbars', f'--window-size={w},{hh}', f'--screenshot={png}', 'file://' + f], capture_output=True)
    out = os.path.join(A, f'ht34_video_credor_{nome}.{ext}')
    subprocess.run(['sips', '-s', 'format', 'jpeg' if ext == 'jpg' else 'png', '-s', 'formatOptions', '85', png, '--out', out], capture_output=True); print(out)
