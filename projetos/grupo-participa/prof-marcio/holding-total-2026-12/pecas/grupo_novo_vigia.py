"""tipo: script · atualizado: 2026-12-17
Espera a Meta aprovar ht34_grupo_novo_img1; aprovado em Utilidade: teste (1203 e Arthur), 5 min, envio aos 97, status na API linha 56 e NOTAS.
Marketing ou recusado: não envia, anota. Uso: nohup caffeinate -i python3 -I grupo_novo_vigia.py >> ~/.local/share/ht34/grupo_novo.log 2>&1 &"""
import os, sys, json, time, subprocess, re
B = os.path.dirname(os.path.abspath(__file__)); R = os.path.abspath(os.path.join(B, '..', '..', '..', '..', '..'))
P = os.path.join(R, 'automacao/planilha-local/planilha.py'); M = '1jtElVFHOIDKNQd61W5gfWPo4u71CXdzlLI0F_pJfwho'
def run(*a): o = subprocess.run(['python3', '-I', os.path.join(B, 'grupo_novo_api.py'), *a], capture_output=True, text=True); return o.stdout + o.stderr
def grava(rng, v):
    try: subprocess.run(['python3', '-I', P, 'gravar', M, rng, json.dumps(v)], capture_output=True, timeout=120)
    except Exception as e: print('planilha falhou', e, flush=True)
def nota(t):
    try:
        col = json.loads(subprocess.run(['python3', '-I', P, 'ler', M, 'NOTAS!A1:A1000'], capture_output=True, text=True).stdout)['r']
        n = max([i for i, x in enumerate(col, 1) if any(x)] or [0]) + 1; grava(f'NOTAS!A{n}:B{n}', [[time.strftime('%d/%m/%Y %H:%M'), t]])
    except Exception as e: print('nota falhou', e, flush=True)
if os.path.exists(os.path.expanduser('~/.local/share/ht34/grupo_novo_enviado')): sys.exit('já enviado')
while True:
    s = run('--status'); print(time.strftime('%H:%M:%S'), s.strip().replace('\n', ' | '), flush=True)
    if 'APPROVED UTILITY' in s: break
    if 'REJECTED' in s or 'MARKETING' in s or 'DISABLED' in s:
        grava('API!H56', [['NÃO ENVIADO']]); grava('API!R56', [[f'Template ht34_grupo_novo_img1: {s.splitlines()[0]} (não sai; refazer)']]); nota('HT34 · API grupo novo NÃO saiu: ' + s.splitlines()[0]); sys.exit(1)
    time.sleep(60)
t = run('--teste'); print('teste', t, flush=True); grava('API!R56', [['Template ht34_grupo_novo_img1 APROVADO (Utilidade); teste ' + time.strftime('%H:%M') + ' no 1203 e Arthur']])
time.sleep(300)
e = run('--envio'); print('envio', e, flush=True)
m = re.search(r'aceitos (\d+) rejeitados (\d+)', e)
if m:
    open(os.path.expanduser('~/.local/share/ht34/grupo_novo_enviado'), 'w').write(e)
    grava('API!C56', [[time.strftime('%H:%M')]]); grava('API!H56', [['ENVIADO']]); grava('API!I56', [[m.group(1)]])
    grava('API!S56', [[f'R$ {int(m.group(1)) * 0.08:.2f}'.replace('.', ',') + ' (estimado)']])
    nota(f'HT34 · API grupo novo ENVIADA {time.strftime("%H:%M")}: {m.group(1)} aceitos, {m.group(2)} rejeitados (bulk ht34-grupo-novo). API linha 56.')
else:
    grava('API!H56', [['NÃO ENVIADO']]); nota('HT34 · API grupo novo: envio falhou: ' + e[:300])
