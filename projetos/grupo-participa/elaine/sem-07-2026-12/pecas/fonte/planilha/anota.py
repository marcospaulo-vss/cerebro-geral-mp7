#!/usr/bin/env python3
"""Registra na aba NOTAS da MENSAGERIA, a mais nova em cima (junta com o que já está lá, inclusive o que foi escrito à mão).
Uso, da raiz do repo: python3 -I anota.py '[["24/11/2026 10:50","Claude","PLANILHA","o que foi feito","FEITO",0]]'"""
import json, subprocess, sys
from datetime import datetime
M = '1iUl1EgFvVJnixnumHY-LAuVMpIw14AAPuywtOnFkVYE'
def pl(op, *a):
    r = subprocess.run(['python3', '-I', 'automacao/planilha-local/planilha.py', op, M, *[x if isinstance(x, str) else json.dumps(x, ensure_ascii=False) for x in a]], capture_output=True, text=True)
    j = json.loads(r.stdout or '{"ok":false}')
    if not j.get('ok'): sys.exit(f'ERRO {op} {r.stdout[:200]} {r.stderr[-200:]}')
    return j['r']
def q(l):
    for f in ('%d/%m/%Y %H:%M', '%d/%m/%Y'):
        try: return datetime.strptime(str(l[0]).strip(), f)
        except ValueError: pass
    return datetime.max  # sem data ou data fora do padrão: fica em cima, para ser vista
novas = json.loads(sys.argv[1])
atual = [l[:6] for l in pl('ler', 'NOTAS!A5:F400') if any(str(c).strip() for c in l[:6])]
todas = sorted([list(n) for n in reversed(novas)] + atual, key=q, reverse=True)
pl('gravar', f'NOTAS!A5:F{4+len(todas)}', todas); print(len(novas), 'novas,', len(todas), 'no total')

# 04/12 (Marcos Paulo): o sistema tem que mostrar a planilha na hora. Depois de cada registro, pede ao painel para reler a planilha agora
# (mesmo webhook de quando alguém salva no painel), sem esperar a coleta de 10 em 10 min.
try:
    import os, urllib.request
    k = open(os.path.expanduser('~/.config/painel/sem-07-reler')).read().strip()
    urllib.request.urlopen(urllib.request.Request('https://n8n.grupoparticipa.app.br/webhook/painel-sem07-reler-' + k, data=b'{}', method='POST'), timeout=20); print('painel relendo a planilha')
except Exception as e: print('aviso: painel não releu agora:', e)
