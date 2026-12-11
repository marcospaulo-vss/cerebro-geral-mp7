"""A045 (último ainda dá tempo, inscritos), ordem dele 19h53: lista 20:21, teste 20:24, envio 20:27 (múltiplo de 3). Pausa: ~/.local/share/sem-07/PAUSADO"""
import os, subprocess, time, datetime as dt
B = 'projetos/grupo-participa/elaine/sem-07-2026-12/pecas/fonte/'; LS = os.path.expanduser('~/.local/share/sem-07/')
for h, m in [('20:21', '--preparar'), ('20:24', '--teste'), ('20:27', '--envio')]:
    alvo = dt.datetime.strptime('2026-12-09 ' + h, '%Y-%m-%d %H:%M')
    while dt.datetime.now() < alvo: time.sleep(5)
    if dt.datetime.now() - alvo > dt.timedelta(minutes=8) or os.path.exists(LS + 'PAUSADO'): print(h, 'pulei', m, flush=True); continue
    r = subprocess.run(['python3', '-I', B + 'noite3/api.py', 'A045', m], capture_output=True, text=True)
    print(time.strftime('%H:%M:%S'), h, m, '|', r.stdout.strip()[-300:], '|', '\n'.join(l for l in r.stderr.splitlines() if 'eval' not in l)[-300:], flush=True)
