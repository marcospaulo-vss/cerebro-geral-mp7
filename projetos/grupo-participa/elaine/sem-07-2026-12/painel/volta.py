"""Volta os fluxos do painel para uma cópia feita pelo sobe_painel.py.
Uso: python3 -I volta.py            (lista as cópias)
     python3 -I volta.py <pasta>    (regrava os fluxos como estavam naquela cópia)"""
import json, os, sys, urllib.request
H = os.path.expanduser; B = H('~/.local/share/painel/backup'); K = open(H('~/.config/n8n/api_key')).read().strip(); N = 'https://n8n.grupoparticipa.app.br/api/v1'
def api(m, c, b=None):
    r = urllib.request.Request(N + c, data=json.dumps(b).encode() if b is not None else None, method=m, headers={'X-N8N-API-KEY': K, 'Content-Type': 'application/json'})
    return json.loads(urllib.request.urlopen(r, timeout=60).read() or b'null')
if len(sys.argv) < 2:
    for p in sorted(os.listdir(B))[-15:]: print(p, len(os.listdir(B + '/' + p)), 'fluxos')
    sys.exit(0)
P = B + '/' + sys.argv[1]
for f in sorted(os.listdir(P)):
    x = json.load(open(P + '/' + f)); st = {k: v for k, v in (x.get('settings') or {}).items() if k in ('executionOrder', 'timezone', 'saveDataSuccessExecution', 'saveExecutionProgress', 'saveDataErrorExecution', 'saveManualExecutions', 'errorWorkflow')}
    api('PUT', '/workflows/' + x['id'], {'name': x['name'], 'nodes': x['nodes'], 'connections': x['connections'], 'settings': st})
    if x.get('active'): api('POST', f"/workflows/{x['id']}/activate")
    print('voltou:', x['name'])
