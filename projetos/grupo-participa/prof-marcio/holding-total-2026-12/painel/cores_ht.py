"""Gera as cores do HT34 na tela única: copia cada regra de CSS que usa uma cor fixa do Seminário (azul-noite, laranja) para
`body.pj-ht ...` com a cor do Holding Total. O Seminário não muda. Roda de novo sem duplicar (troca o bloco entre as marcas).
O verde e o cinza do "Ver o grupo" (visual do WhatsApp) ficam como estão. Uso: python3 -I cores_ht.py"""
import os, re
D = os.path.dirname(os.path.abspath(__file__))
TELA = os.path.join(D, '../../../elaine/sem-07-2026-12/painel/tela.html')
A, B = '/* HT34 cores: início */', '/* HT34 cores: fim */'
MAPA = {  # Seminário -> Holding Total (concepção do HT34, seção 1: noite, grafite, papel, kraft, laranja, brasa)
    '#0b1117': '#0c0b0a', '#0e151c': '#0f0d0c', '#0f161d': '#100e0c', '#10181f': '#12100e', '#141b22': '#1b1917', '#141d26': '#1d1a18',
    '#1a242e': '#221f1c', '#1a232c': '#221f1c', '#22303c': '#2a2622', '#233140': '#2c2824', '#24323f': '#2d2925', '#253040': '#332e29',
    '#2a3744': '#36302a', '#2b3947': '#38322b', '#3a4a5c': '#4a423a', '#8b98a5': '#9a8f7f', '#b9c3cd': '#cfc6b6', '#c5ccd3': '#cfc6b6',
    '#f1f1f0': '#ede6d8', '#ff7400': '#fb7d04', '#ffa04d': '#f4a24c', '#ff8a26': '#fc8f2a', '#ffd3ad': '#f3d9bf', '#612c00': '#6b2f06', '#6b3a1a': '#6e3a12',
}
WA = {'#0b141a', '#111b21', '#182229', '#202c33', '#2a3942', '#8696a0', '#e9edef', '#d1d7db', '#005c4b', '#00a884', '#25d366'}  # visual do WhatsApp
HEX = re.compile(r'#(?:[0-9a-fA-F]{6}|[0-9a-fA-F]{3})\b'); RGB = re.compile(r'rgba?\(\s*(\d+)\s*,\s*(\d+)\s*,\s*(\d+)\s*(,\s*[\d.]+\s*)?\)')

def quente(r, g, b):
    """Cinza-azulado do Seminário -> cinza quente do HT, com a mesma luz. Cor viva (azul do canal, verde, vermelho) fica."""
    if (r, g, b) == (255, 116, 0): return (251, 125, 4)
    if not (b >= r and max(r, g, b) - min(r, g, b) <= 48): return None
    l = 0.299 * r + 0.587 * g + 0.114 * b
    return tuple(max(0, min(255, round(l * k))) for k in (1.07, 1.0, 0.9))

def hx(m):
    h = m.group(0).lower()
    if h in MAPA: return MAPA[h]
    if h in WA: return h
    x = h[1:]; x = ''.join(c * 2 for c in x) if len(x) == 3 else x
    q = quente(int(x[0:2], 16), int(x[2:4], 16), int(x[4:6], 16))
    return '#%02x%02x%02x' % q if q else h

def rg(m):
    q = quente(int(m.group(1)), int(m.group(2)), int(m.group(3)))
    if not q: return m.group(0)
    return ('rgba(%d,%d,%d%s)' % (*q, m.group(4)) if m.group(4) else 'rgb(%d,%d,%d)' % q)

def troca(t): return RGB.sub(rg, HEX.sub(hx, t))
def tem(t): return troca(t) != t

def pref(sel):
    out = []
    for x in sel.split(','):
        x = x.strip()
        if not x: continue
        if x in ('html', 'body', ':root'): out.append('body.pj-ht')
        elif x.startswith('body'): out.append('body.pj-ht' + x[4:])
        else: out.append('body.pj-ht ' + x)
    return ','.join(dict.fromkeys(out))

def regras(css):
    """Devolve (seletor, corpo, media) das regras simples, entrando um nível em @media."""
    i, n, R = 0, len(css), []
    while i < n:
        a = css.find('{', i)
        if a < 0: break
        sel = css[i:a].strip()
        if sel.startswith('@media') or sel.startswith('@supports'):
            dep, j = 1, a + 1
            while dep and j < n:
                dep += {'{': 1, '}': -1}.get(css[j], 0); j += 1
            R += [(s, c, sel) for s, c, _ in regras(css[a + 1:j - 1])]; i = j; continue
        if sel.startswith('@'):  # keyframes, font-face: fica como está
            dep, j = 1, a + 1
            while dep and j < n:
                dep += {'{': 1, '}': -1}.get(css[j], 0); j += 1
            i = j; continue
        b = css.find('}', a); R.append((sel, css[a + 1:b], None)); i = b + 1
    return R

s = open(TELA, encoding='utf8').read()
if A in s: s = s[:s.index(A)] + s[s.index(B) + len(B):]
i, j = s.index('<style>') + 7, s.index('</style>')
css = re.sub(r'/\*.*?\*/', '', s[i:j], flags=re.S)
out = []
for sel, corpo, media in regras(css):
    if 'pj-ht' in sel or not tem(corpo): continue
    decl = ';'.join(d for d in corpo.split(';') if tem(d))
    r = pref(sel) + '{' + troca(decl) + '}'
    out.append(media + '{' + r + '}' if media else r)
bloco = A + '\n' + '\n'.join(out) + '\n' + B
s = s[:j] + bloco + '\n' + s[j:]
open(TELA, 'w', encoding='utf8').write(s)
print(len(out), 'regras com a cor do HT')
