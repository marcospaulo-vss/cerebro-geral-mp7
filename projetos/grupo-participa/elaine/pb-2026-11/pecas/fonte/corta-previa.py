"""Corta o fundo de corte (#010203) das prévias do gera-previa.js e salva em JPG, pronto para o documento.
Uso: <venv>/python -I corta-previa.py <pasta>"""
import glob, os, sys
from PIL import Image
for f in sorted(glob.glob(os.path.join(sys.argv[1], '*@2x.png'))):
    im = Image.open(f).convert('RGB'); w, h = im.size; px = im.load()
    fundo = lambda x, y: all(abs(a - b) < 6 for a, b in zip(px[x, y], (1, 2, 3)))
    y = h - 1
    while y > 0 and all(fundo(x, y) for x in range(0, w, 7)): y -= 1
    x = w - 1
    while x > 0 and all(fundo(x, yy) for yy in range(0, y, 7)): x -= 1
    im.crop((0, 0, x + 1, y + 1)).save(f.replace('@2x.png', '.jpg'), quality=85)
    os.remove(f)
print('ok')
