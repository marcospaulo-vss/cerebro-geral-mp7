"""Espera a Meta aprovar em Utilidade, testa no 1203, confere a entrega e envia (ordem do Marcos Paulo, 25/11 17h46). Uma vez só."""
import json, os, subprocess, sys, time, urllib.request
D = os.path.dirname(os.path.abspath(__file__)); NK = open(os.path.expanduser('~/.config/n8n/api_key')).read().strip()
def rd(m): r = subprocess.run(['python3', '-I', D + '/envia.py', m], capture_output=True, text=True); print(time.strftime('%H:%M:%S'), r.stdout.strip(), r.stderr[-300:], flush=True); return r
fim = time.time() + 3 * 3600
while time.time() < fim:
    v = subprocess.run(['python3', '-I', D + '/cria-tpl.py', '--ver'], capture_output=True, text=True).stdout
    if 'APPROVED UTILITY' in v: print(time.strftime('%H:%M:%S'), v.replace('\n', ' · '), flush=True); break
    if v.count('REJECTED') + v.count('MARKETING') >= 2: print('NÃO ENVIADO', v); sys.exit(1)
    time.sleep(45)
else: print('NÃO ENVIADO: sem aprovação em 3 h'); sys.exit(1)
r = rd('--teste'); mid = r.stdout.strip().split('\n')[-1]
for _ in range(20):
    time.sleep(10); e = []; c = ''
    while True:
        d = json.load(urllib.request.urlopen(urllib.request.Request('https://n8n.grupoparticipa.app.br/api/v1/data-tables/xjbrpGTAUXlRHHh5/rows?limit=250' + (f'&cursor={c}' if c else ''), headers={'X-N8N-API-KEY': NK}), timeout=60)); e += d['data']; c = d.get('nextCursor')
        if not c: break
    s = [x['status'] for x in e if x['message_id'] == mid]
    if s and s[-1] in ('ENTREGUE', 'LIDA'): print('teste', s, flush=True); break
else: print('NÃO ENVIADO: teste no 1203 sem entrega confirmada', s); sys.exit(1)
while True:
    h = time.strftime('%H%M')
    if not ('1822' <= h <= '1837' or '1922' <= h <= '1937'): break
    time.sleep(30)
rd('--envio')
