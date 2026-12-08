"""Relógio da 2ª noite (08/12): roda em segundo plano e, em cada horário, prepara a lista, manda o teste (5 min antes) e envia API e teste de e-mail.
Grupo fica agendado no SendFlow (grupo.py) e os e-mails reais no AC (email_f21.py --agendar). Para parar tudo: criar ~/.local/share/sem-07/PAUSADO.
Uso (da raiz do repo): nohup python3 -I .../noite1/roda.py >> ~/.local/share/sem-07/noite2-roda.log 2>&1 &"""
import os, subprocess, time, datetime as dt
B = 'projetos/grupo-participa/elaine/sem-07-2026-12/pecas/fonte/'; LS = os.path.expanduser('~/.local/share/sem-07/')
API = lambda i, m: ['python3', '-I', B + 'noite2/api.py', i, m]; EM = lambda c: ['python3', '-I', B + 'faltam3/email_f21.py', c, '--teste']
PASSOS = [('18:18', API('A037', '--preparar')), ('18:25', API('A037', '--teste')), ('18:25', EM('E017')), ('18:30', API('A037', '--envio')),
          ('19:18', API('A038', '--preparar')), ('19:25', API('A038', '--teste')), ('19:25', EM('E018')), ('19:30', API('A038', '--envio')),
          ('19:38', API('A039', '--preparar')), ('19:45', API('A039', '--teste')), ('19:45', EM('E037')), ('19:50', API('A039', '--envio')),
          ('20:03', API('A040', '--preparar')), ('20:10', API('A040', '--teste')), ('20:10', EM('E038')), ('20:15', API('A040', '--envio'))]
for h, cmd in PASSOS:
    alvo = dt.datetime.strptime('2026-12-08 ' + h, '%Y-%m-%d %H:%M')
    while dt.datetime.now() < alvo: time.sleep(10)
    if dt.datetime.now() - alvo > dt.timedelta(minutes=10): print(h, 'atrasado demais, pulei', cmd[3:], flush=True); continue
    if os.path.exists(LS + 'PAUSADO'): print(h, 'PAUSADO, pulei', cmd[3:], flush=True); continue
    r = subprocess.run(cmd, capture_output=True, text=True)
    print(time.strftime('%H:%M:%S'), h, ' '.join(cmd[3:]), '|', (r.stdout.strip() or '')[-400:], '|', '\n'.join(l for l in r.stderr.splitlines() if 'eval' not in l)[-400:], flush=True)
print('fim', time.strftime('%H:%M:%S'), flush=True)
