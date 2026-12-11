"""tipo: script · atualizado: 2026-12-08
Foto do grupo exclusivo do Meteórico da base (Onda 3 HT34), versão 2: sem texto, só o Prof. Marcio recortado sobre fundo azul do Time Holding Brasil.
A v1 (três células + "grupo dos alunos") foi reprovada pelo Marcos Paulo em 08/12: "muito feia".
Recorte: marcio_recorte.png (fundo removido com o Vision do macOS a partir de marcio.png).
Uso: python3 -I gera.py (Chrome headless; saída em ../../artes/ht34_met_foto_grupo_v2.jpg)"""
import os, subprocess
D = os.path.dirname(os.path.abspath(__file__)); A = os.path.join(D, '..', '..', 'artes'); CH = '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome'
H = """<html><body style="margin:0;width:800px;height:800px;overflow:hidden;position:relative;
background:radial-gradient(circle at 50% 38%,#2a4fa8 0,#14307a 38%,#0b1f4b 70%,#06122e 100%)">
<div style="position:absolute;left:50%;top:44%;width:620px;height:620px;margin:-310px 0 0 -310px;border-radius:50%;background:radial-gradient(circle,rgba(120,160,255,.28) 0,rgba(120,160,255,0) 65%)"></div>
<img src="marcio_recorte.png" style="position:absolute;left:50%;bottom:-40px;height:800px;transform:translateX(-48%);-webkit-mask-image:linear-gradient(to right,transparent 0,#000 16%,#000 84%,transparent 100%)">
</body></html>"""
f = os.path.join(D, 'foto.html'); open(f, 'w').write(H); png = os.path.join(D, 'foto.png')
subprocess.run([CH, '--headless=new', '--disable-gpu', '--hide-scrollbars', '--virtual-time-budget=3000', '--window-size=800,800', f'--screenshot={png}', 'file://' + f], capture_output=True)
out = os.path.join(A, 'ht34_met_foto_grupo_v2.jpg')
subprocess.run(['sips', '-s', 'format', 'jpeg', '-s', 'formatOptions', '90', png, '--out', out], capture_output=True); print(out)
