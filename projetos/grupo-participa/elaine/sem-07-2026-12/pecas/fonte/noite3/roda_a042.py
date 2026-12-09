"""A042 (falta 1 hora, 18h30, 09/12): liberada pelo Marcos Paulo às 17h30, só inscritos. 18:20 prepara a lista, 18:25 teste (1203 e Arthur), 18:30 envio.
Parar: criar ~/.local/share/sem-07/PAUSADO. Uso: nohup python3 -I .../noite3/roda_a042.py >> ~/.local/share/sem-07/noite3-roda.log 2>&1 &"""
import os, subprocess, time, datetime as dt
B = 'projetos/grupo-participa/elaine/sem-07-2026-12/pecas/fonte/'; LS = os.path.expanduser('~/.local/share/sem-07/')
for h, m in [('18:20', '--preparar'), ('18:25', '--teste'), ('18:30', '--envio')]:
    alvo = dt.datetime.strptime('2026-12-09 ' + h, '%Y-%m-%d %H:%M')
    while dt.datetime.now() < alvo: time.sleep(10)
    if dt.datetime.now() - alvo > dt.timedelta(minutes=10) or os.path.exists(LS + 'PAUSADO'): print(h, 'pulei A042', m, flush=True); continue
    r = subprocess.run(['python3', '-I', B + 'noite3/api.py', 'A042', m], capture_output=True, text=True)
    print(time.strftime('%H:%M:%S'), h, 'A042', m, '|', r.stdout.strip()[-400:], '|', '\n'.join(l for l in r.stderr.splitlines() if 'eval' not in l)[-400:], flush=True)
