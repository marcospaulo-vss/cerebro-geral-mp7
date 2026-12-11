"""tipo: script · atualizado: 2026-12-11
Relógio da API de sexta 11/12 (template met_sex0703_u1, Utilidade aprovado; Arthur msg 22): 06h58 teste no 1203 e no Arthur, 07h03 envio
para a lista de 15.353 (api_met.json). Pedido do Marcos 11/12 01h1x ("se tem alguma API... a comunicação precisa dar certo").
Para parar: criar ~/.local/share/ht34/PAUSADO. Uso: nohup python3 -I sex_api_roda.py >> ~/.local/share/ht34/sex_api_roda.log 2>&1 &"""
import os, subprocess, time, datetime as dt
B = os.path.dirname(os.path.abspath(__file__)); LS = os.path.expanduser('~/.local/share/ht34/')
PASSOS = [('06:58', ['--peca', 'sex0703', '--enviar', '--teste']), ('07:03', ['--peca', 'sex0703', '--enviar'])]
for h, a in PASSOS:
    alvo = dt.datetime.strptime('2026-12-11 ' + h, '%Y-%m-%d %H:%M')
    while dt.datetime.now() < alvo: time.sleep(10)
    if dt.datetime.now() - alvo > dt.timedelta(minutes=10): print(h, 'atrasado demais, pulei', a, flush=True); continue
    if os.path.exists(LS + 'PAUSADO'): print(h, 'PAUSADO, pulei', a, flush=True); continue
    r = subprocess.run(['python3', '-I', os.path.join(B, 'api_met.py'), *a], capture_output=True, text=True, cwd=B)
    print(time.strftime('%H:%M:%S'), h, ' '.join(a), '|', r.stdout.strip()[-400:], '|', r.stderr.strip()[-300:], flush=True)
print('fim', time.strftime('%H:%M:%S'), flush=True)
