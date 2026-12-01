#!/usr/bin/env python3
"""tipo: script
atualizado: 2026-12-01

Copia as memórias do Claude do Mac (pasta do perfil, fora do git) para automacao/nuvem/memoria/,
para as sessões na nuvem terem as mesmas regras. Telefones viram só o final (…1203) e e-mails saem.
Rode no Mac, da raiz do repo, e faça o commit:  python3 -I automacao/nuvem/sincronizar-memoria.py
"""
import glob, os, re

ORIG = os.path.join(os.environ.get('CLAUDE_CONFIG_DIR', os.path.expanduser('~/.claude')),
                    'projects', '-Users-admcsm-orca-cerebro-geral-mp7', 'memory')
DEST = os.path.join('automacao', 'nuvem', 'memoria')
os.makedirs(DEST, exist_ok=True)
fone = re.compile(r'(?<![\w/.-])\+?\d[\d ()-]{8,16}\d(?![\w/])')
mail = re.compile(r'[\w.+-]+@[\w-]+\.[\w.]+')

def limpa(t):
    t = fone.sub(lambda m: '…' + re.sub(r'\D', '', m.group())[-4:] if len(re.sub(r'\D', '', m.group())) >= 10 else m.group(), t)
    return mail.sub('(e-mail)', t)

atuais = set()
for p in sorted(glob.glob(os.path.join(ORIG, '*.md'))):
    n = os.path.basename(p); atuais.add(n)
    open(os.path.join(DEST, n), 'w').write(limpa(open(p).read()))
for p in glob.glob(os.path.join(DEST, '*.md')):
    if os.path.basename(p) not in atuais: os.remove(p)  # memória apagada no Mac sai daqui também
print(f'{len(atuais)} memórias em {DEST}')
