"""Relógio da 3ª noite a partir de 19h15 (09/12), substitui o roda.py: horários em múltiplos de 3 (teste de numerologia pedido pelo Marcos Paulo, 09/12).
A043 (inscritos): 19:21 lista, 19:24 teste, 19:27 envio (múltiplo de 3 ANTES do horário, ordem dele 19h17). Testes de e-mail E039 19:45 e E040 20:10 (os e-mails seguem agendados no AC). Parar: criar ~/.local/share/sem-07/PAUSADO."""
import os, subprocess, time, datetime as dt
B = 'projetos/grupo-participa/elaine/sem-07-2026-12/pecas/fonte/'; LS = os.path.expanduser('~/.local/share/sem-07/')
API = lambda i, m: ['python3', '-I', B + 'noite3/api.py', i, m]; EM = lambda c: ['python3', '-I', B + 'faltam3/email_f21.py', c, '--teste']
for h, cmd in [('19:21', API('A043', '--preparar')), ('19:24', API('A043', '--teste')), ('19:27', API('A043', '--envio')), ('19:45', EM('E039')), ('20:10', EM('E040'))]:
    alvo = dt.datetime.strptime('2026-12-09 ' + h, '%Y-%m-%d %H:%M')
    while dt.datetime.now() < alvo: time.sleep(5)
    if dt.datetime.now() - alvo > dt.timedelta(minutes=10) or os.path.exists(LS + 'PAUSADO'): print(h, 'pulei', cmd[3:], flush=True); continue
    r = subprocess.run(cmd, capture_output=True, text=True)
    print(time.strftime('%H:%M:%S'), h, ' '.join(cmd[3:]), '|', r.stdout.strip()[-400:], '|', '\n'.join(l for l in r.stderr.splitlines() if 'eval' not in l)[-400:], flush=True)
