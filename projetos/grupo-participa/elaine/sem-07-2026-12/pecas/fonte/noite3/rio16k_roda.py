"""Relógio da lista Rio 16k (09/12): AOVIVO teste 19:24 e envio 19:27; SEGUE teste 19:54 e envio 19:57 (múltiplos de 3). Só sai se o template estiver APPROVED/UTILITY;
se não aprovar até 10 min depois do horário, pula (não envia texto atrasado). Parar: criar ~/.local/share/sem-07/PAUSADO."""
import os, subprocess, time, datetime as dt
S = 'projetos/grupo-participa/elaine/sem-07-2026-12/pecas/fonte/noite3/rio16k.py'; LS = os.path.expanduser('~/.local/share/sem-07/')
def run(p, m): r = subprocess.run(['python3', '-I', S, p, m], capture_output=True, text=True); return r.returncode, (r.stdout.strip()[-500:] + ' | ' + '\n'.join(l for l in r.stderr.splitlines() if 'eval' not in l)[-300:])
for p, ht, he in [('AOVIVO', '19:24', '19:27'), ('SEGUE', '19:54', '19:57')]:
    T, E = (dt.datetime.strptime('2026-12-09 ' + h, '%Y-%m-%d %H:%M') for h in (ht, he)); testado = False
    while True:
        now = dt.datetime.now()
        if os.path.exists(LS + 'PAUSADO'): print(p, 'PAUSADO'); break
        if now - E > dt.timedelta(minutes=10): print(time.strftime('%H:%M:%S'), p, 'não aprovou a tempo, pulei', flush=True); break
        if now >= T:
            c, o = run(p, '--status'); ok = "('APPROVED', 'UTILITY')" in o
            if ok and not testado: print(time.strftime('%H:%M:%S'), p, 'teste', run(p, '--teste')[1], flush=True); testado = True
            if ok and testado and now >= E: print(time.strftime('%H:%M:%S'), p, 'ENVIO', run(p, '--envio')[1], flush=True); break
            if not ok: print(time.strftime('%H:%M:%S'), p, 'ainda', o[:80], flush=True)
        time.sleep(60 if now >= T else 10)
