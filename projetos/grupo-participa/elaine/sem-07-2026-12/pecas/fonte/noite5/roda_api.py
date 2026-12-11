"""tipo: script · atualizado: 2026-12-10
Relógio da API do Dia 5 (encontro no Zoom 17h, 11/12). Base: noite4/roda_api.py (Dia 4) (ordem do Marcos 18h05: "as mensagens de ao vivo API da doutora Elaine, falta uma hora e ao vivo").
A047 falta 1 hora (noite_1hora_u2, Utilidade aprovada): prepara 18:18, teste no 1203 18:22, envio 18:27. Para parar: criar ~/.local/share/sem-07/PAUSADO.
Uso (da raiz do repo): nohup python3 -I .../noite4/roda_api.py A047 >> ~/.local/share/sem-07/noite4-roda-api.log 2>&1 &"""
import os, sys, subprocess, time, datetime as dt
B = 'projetos/grupo-participa/elaine/sem-07-2026-12/pecas/fonte/noite5/api.py'; LS = os.path.expanduser('~/.local/share/sem-07/')
PL = {'A051': [('11:48', '--preparar'), ('11:52', '--teste'), ('11:57', '--envio')], 'A052': [('16:18', '--preparar'), ('16:22', '--teste'), ('16:27', '--envio')], 'A053': [('16:48', '--preparar'), ('16:52', '--teste'), ('16:57', '--envio')]}
i = sys.argv[1]
for h, m in PL[i]:
    alvo = dt.datetime.strptime('2026-12-11 ' + h, '%Y-%m-%d %H:%M')
    while dt.datetime.now() < alvo: time.sleep(5)
    if dt.datetime.now() - alvo > dt.timedelta(minutes=8): print(h, 'atrasado, pulei', m, flush=True); continue
    if os.path.exists(LS + 'PAUSADO'): print(h, 'PAUSADO', m, flush=True); continue
    r = subprocess.run(['python3', '-I', B, i, m], capture_output=True, text=True)
    print(time.strftime('%H:%M:%S'), i, m, '|', r.stdout.strip()[-500:], '|', '\n'.join(l for l in r.stderr.splitlines() if 'eval' not in l)[-400:], flush=True)
