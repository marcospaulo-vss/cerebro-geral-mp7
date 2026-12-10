"""tipo: script · atualizado: 2026-12-10
Relógio da API do Dia 4: em cada horário prepara a lista, manda o teste 5 min antes (1203 + Arthur) e envia. A048/A049 só saem se o template estiver aprovado em Utilidade
(a trava do api.py barra Marketing). Para parar: criar ~/.local/share/sem-07/PAUSADO. Uso: nohup python3 -I .../noite4/roda.py >> ~/.local/share/sem-07/noite4-roda.log 2>&1 &"""
import os, subprocess, time, datetime as dt
B = 'projetos/grupo-participa/elaine/sem-07-2026-12/pecas/fonte/'; LS = os.path.expanduser('~/.local/share/sem-07/')
API = lambda i, m: ['python3', '-I', B + 'noite4/api.py', i, m]
PASSOS = [('11:45', API('A046', '--preparar')), ('11:52', API('A046', '--teste')), ('11:57', API('A046', '--envio')),
          ('18:15', API('A047', '--preparar')), ('18:22', API('A047', '--teste')), ('18:27', API('A047', '--envio')),
          ('19:15', API('A048', '--preparar')), ('19:22', API('A048', '--teste')), ('19:27', API('A048', '--envio')),
          ('19:45', API('A049', '--preparar')), ('19:52', API('A049', '--teste')), ('19:57', API('A049', '--envio'))]
for h, cmd in PASSOS:
    alvo = dt.datetime.strptime('2026-12-10 ' + h, '%Y-%m-%d %H:%M')
    while dt.datetime.now() < alvo: time.sleep(10)
    if dt.datetime.now() - alvo > dt.timedelta(minutes=10): print(h, 'atrasado demais, pulei', cmd[3:], flush=True); continue
    if os.path.exists(LS + 'PAUSADO'): print(h, 'PAUSADO, pulei', cmd[3:], flush=True); continue
    r = subprocess.run(cmd, capture_output=True, text=True)
    print(time.strftime('%H:%M:%S'), h, ' '.join(cmd[3:]), '|', (r.stdout.strip() or '')[-400:], '|', '\n'.join(l for l in r.stderr.splitlines() if 'eval' not in l)[-300:], flush=True)
print('fim', time.strftime('%H:%M:%S'), flush=True)
