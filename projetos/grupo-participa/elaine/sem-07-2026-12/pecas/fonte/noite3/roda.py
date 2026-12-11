"""Relógio da 3ª noite (09/12): roda em segundo plano e, em cada horário, prepara a lista, manda o teste (5 min antes) e envia a API; teste de e-mail 5 min antes
de cada e-mail agendado no AC (email_f21.py --agendar). Grupo fica agendado no SendFlow (grupo.py). Para parar tudo: criar ~/.local/share/sem-07/PAUSADO.
API só A041 (agora) e A043 (19h30): é o que cabe na verba (R$ 409,76 em 09/12). A042, A044 e A045 só com ordem dele (custo antes).
Uso (da raiz do repo): nohup python3 -I .../noite3/roda.py >> ~/.local/share/sem-07/noite3-roda.log 2>&1 &"""
import os, subprocess, time, datetime as dt
B = 'projetos/grupo-participa/elaine/sem-07-2026-12/pecas/fonte/'; LS = os.path.expanduser('~/.local/share/sem-07/')
API = lambda i, m: ['python3', '-I', B + 'noite3/api.py', i, m]; EM = lambda c, m='--teste', *q: ['python3', '-I', B + 'faltam3/email_f21.py', c, m, *q]
PASSOS = [('11:15', API('A041', '--envio')), ('11:15', EM('E019', '--envio')),
          ('18:25', EM('E020')), ('19:18', API('A043', '--preparar')), ('19:25', API('A043', '--teste')), ('19:25', EM('E021')), ('19:30', API('A043', '--envio')),
          ('19:45', EM('E039')), ('20:10', EM('E040'))]
for h, cmd in PASSOS:
    alvo = dt.datetime.strptime('2026-12-09 ' + h, '%Y-%m-%d %H:%M')
    while dt.datetime.now() < alvo: time.sleep(10)
    if dt.datetime.now() - alvo > dt.timedelta(minutes=10): print(h, 'atrasado demais, pulei', cmd[3:], flush=True); continue
    if os.path.exists(LS + 'PAUSADO'): print(h, 'PAUSADO, pulei', cmd[3:], flush=True); continue
    r = subprocess.run(cmd, capture_output=True, text=True)
    print(time.strftime('%H:%M:%S'), h, ' '.join(cmd[3:]), '|', (r.stdout.strip() or '')[-400:], '|', '\n'.join(l for l in r.stderr.splitlines() if 'eval' not in l)[-400:], flush=True)
print('fim', time.strftime('%H:%M:%S'), flush=True)
