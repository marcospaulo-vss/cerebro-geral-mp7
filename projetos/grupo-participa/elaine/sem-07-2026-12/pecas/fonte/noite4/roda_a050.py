"""A050 cadê você (ordem do Marcos 19h55): usa nova_cade_u1 se a Meta aprovar em UTILITY até 20h03; senão o noite_ainda_u1 (mesmo texto, já Utilidade). Teste 1203 às 20:03, envio 20:06."""
import os, subprocess, time, json, datetime as dt, urllib.request
os.chdir(os.path.expanduser('~/orca/cerebro-geral-mp7'))
A = 'projetos/grupo-participa/elaine/sem-07-2026-12/pecas/fonte/noite4/api.py'
def status():
    b = os.environ['INFOBIP_BASE_URL']; s = open(os.path.expanduser('~/.config/infobip/remetente_1864')).read().strip()
    r = json.load(urllib.request.urlopen(urllib.request.Request(f'{b}/whatsapp/2/senders/{s}/templates', headers={'Authorization': 'App ' + os.environ['INFOBIP_API_KEY']}), timeout=60))
    return {t['name']: (t.get('status'), t.get('category')) for t in r['templates'] if 'nova_cade' in t['name'] or 'nova_ainda_u2' in t['name']}
def ate(h):
    while dt.datetime.now().strftime('%H:%M') < h: time.sleep(5)
tpl = 'sem_07_2026_12_noite_ainda_u1'
while dt.datetime.now().strftime('%H:%M') < '20:03':
    st = status(); print(time.strftime('%T'), st, flush=True)
    if st.get('sem_07_2026_12_nova_cade_u1') == ('APPROVED', 'UTILITY'): tpl = 'sem_07_2026_12_nova_cade_u1'; break
    if st.get('sem_07_2026_12_nova_cade_u1', ('',))[0] in ('REJECTED',) or st.get('sem_07_2026_12_nova_cade_u1') == ('APPROVED', 'MARKETING'): break
    time.sleep(30)
print('template', tpl, flush=True); env = dict(os.environ, TPL_A050=tpl)
run = lambda m: print(time.strftime('%T'), m, subprocess.run(['python3', '-I', A, 'A050', m], capture_output=True, text=True, env=env).stdout[-300:], flush=True)
if os.path.exists(os.path.expanduser('~/.local/share/sem-07/PAUSADO')): raise SystemExit('PAUSADO')
ate('20:03'); run('--preparar'); run('--teste'); ate('20:06'); run('--envio')
print('A050 fim', time.strftime('%T'), status(), flush=True)
