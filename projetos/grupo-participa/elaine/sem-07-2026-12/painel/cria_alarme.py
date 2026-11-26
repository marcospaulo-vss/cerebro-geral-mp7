"""Cria ou atualiza só o fluxo do ALARME (sem mexer no painel). Uso: python3 -I cria_alarme.py"""
import json, os, sys, urllib.request
sys.dont_write_bytecode = True; D = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, D)
import alarme_fluxo
H = os.path.expanduser; K = open(H('~/.config/n8n/api_key')).read().strip(); N = 'https://n8n.grupoparticipa.app.br/api/v1'
def api(m, c, b=None):
    r = urllib.request.Request(N + c, data=json.dumps(b).encode() if b is not None else None, method=m, headers={'X-N8N-API-KEY': K, 'Content-Type': 'application/json'})
    return json.loads(urllib.request.urlopen(r, timeout=60).read() or b'null')
NOME = '[sem-07-2026-12] ALARME'; nos, con = alarme_fluxo.fluxo({'painel': '5pmeWE93C18XDlhE'})
bd = {'name': NOME, 'nodes': nos, 'connections': con, 'settings': {'executionOrder': 'v1', 'timezone': 'America/Sao_Paulo', 'saveDataSuccessExecution': 'none', 'saveExecutionProgress': False}}
ja = {x['name']: x['id'] for x in api('GET', '/workflows?limit=250')['data']}
r = api('PUT', '/workflows/' + ja[NOME], bd) if NOME in ja else api('POST', '/workflows', bd); api('POST', f"/workflows/{r['id']}/activate")
open(D + '/alarme_id.txt', 'w').write(r['id']); print(r['id'], NOME)
