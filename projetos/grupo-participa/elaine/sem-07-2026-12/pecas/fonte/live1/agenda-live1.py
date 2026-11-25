"""Agendador da live 1: 1ª mensagem na partida (só com --agora), 18h30 e 19h30; teste no 1203 e no marcospaulo@ 5 min antes. Grava status na planilha.
Trava: com ~/.local/share/sem-07/PAUSADO nada sai. Uso, da raiz do repo: python3 -I agenda-live1.py --simular | --ligar [--agora]"""
import json, os, subprocess, sys, time
D = os.path.dirname(os.path.abspath(__file__)); S = '1iUl1EgFvVJnixnumHY-LAuVMpIw14AAPuywtOnFkVYE'; HOJE = '2026-11-25'
PLANO = [('18:30', 'api-16', 'A016', 'email-18', 'E031'), ('19:30', 'api-17', 'A017', 'email-19', 'E032')]
if '--agora' in sys.argv: PLANO.insert(0, (time.strftime('%H:%M'), 'api-15', 'A015', 'email-17', 'E002'))
t = lambda h: time.mktime(time.strptime(f'{HOJE} {h}', '%Y-%m-%d %H:%M')); log = lambda *a: print(time.strftime('%H:%M:%S'), *a, flush=True)
def roda(script, *a):
    r = subprocess.run(['python3', '-I', f'{D}/{script}', *a], capture_output=True, text=True, timeout=600); o = (r.stdout + r.stderr[-300:]).strip(); log(script, *a, 'rc', r.returncode, '|', o.replace('\n', ' / ')[-600:]); return r.returncode, o
def pl(*a):
    for _ in range(4):
        r = subprocess.run(['python3', '-I', 'automacao/planilha-local/planilha.py', a[0], S, *[x if isinstance(x, str) else json.dumps(x, ensure_ascii=False) for x in a[1:]]], capture_output=True, text=True)
        try:
            j = json.loads(r.stdout)
            if j['ok']: return j['r']
        except (ValueError, KeyError): pass
        time.sleep(4)
    log('PLANILHA FALHOU', a[1]); return []
def status(aba, pid, st, obs):
    L = [i for i, l in enumerate(pl('ler', f'{aba}!Y1:Y140'), 1) if l[0] == pid]
    if len(L) == 1: pl('gravar', f'{aba}!H{L[0]}', [[st]]); pl('gravar', f'{aba}!AA{L[0]}', [[obs]])
    else: log('SEM LINHA', aba, pid)
def avisa(m): subprocess.run(['osascript', '-e', f'display notification "{m}" with title "Live 1"'])
if '--simular' in sys.argv:
    for h, a, ia, e, ie in PLANO: log(h, a, ia, e, ie, 'em', round((t(h) - time.time()) / 60), 'min')
    sys.exit()
assert '--ligar' in sys.argv
for h, a, ia, e, ie in PLANO:
    if h != time.strftime('%H:%M'): status('API', ia, 'AGENDADO', f'Agendado para {h}'); status('E-MAIL', ie, 'AGENDADO', f'Agendado para {h}')
for n, (h, a, ia, e, ie) in enumerate(PLANO):
    espera = t(h) - 300 - time.time()
    if espera > 0:
        time.sleep(espera); roda('envia-live1.py', a, '--teste'); roda('email-live1.py', e, '--teste')
        time.sleep(max(0, t(h) - time.time()))
    if time.time() - t(h) > 900:
        for ab, i in (('API', ia), ('E-MAIL', ie)): status(ab, i, 'NÃO ENVIADO', f'Passou das {h} (Mac parado?)')
        avisa(f'{a} e {e} NÃO saíram: passou do horário'); continue
    for ab, i, sc, c in (('API', ia, 'envia-live1.py', a), ('E-MAIL', ie, 'email-live1.py', e)):
        try: rc, o = roda(sc, c, '--envio')
        except Exception as x: rc, o = 1, repr(x)
        pau = 'PAUSADO' in o
        status(ab, i, 'ENVIADO' if rc == 0 else ('AJUSTE' if pau else 'NÃO ENVIADO'), (f'Saiu {time.strftime("%d/%m %H:%M")}' if rc == 0 else 'Pausado' if pau else 'ERRO: ' + o[-150:]))
        if rc: avisa(f'{c} NÃO saiu')
    time.sleep(240)
    for c in (a, e): subprocess.run(['python3', '-I', f'{D}/../recebidos.py', c, 'Para quem vai o que você construiu? O que a lei decide quando você não decide', '--planilha'])
log('FIM')
