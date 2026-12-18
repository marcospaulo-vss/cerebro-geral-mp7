"""tipo: script · atualizado: 2026-12-18
Coleta do HT34: as seções da planilha "DIA 1 · AO VIVO", "PRÉ-EVENTO (17/12)", "MÉTODO PERFEITO", "CONTEÚDO (PRÉ)" e "WEBINÁRIO 2027 · PITCH"
não casavam com as etapas (regex exata) e as peças do evento não chegavam ao sistema. Normaliza para DIA n, VÉSPERA e WEBINÁRIO 2027.
Mexe só no nó "Resumo da planilha e dos links" do fluxo "[holding-total-2026-12] PAINEL · coleta" (sobe_ht34.py faz o mesmo ao recriar)."""
import json, os, urllib.request
K = open(os.path.expanduser('~/.config/n8n/api_key')).read().strip(); N = 'https://n8n.grupoparticipa.app.br/api/v1'
NORM = "l = l.slice(); l[0] = String(l[0] ?? '').trim().replace(/^(DIA \\d)\\b.*$/, '$1').replace(/^(PRÉ-EVENTO.*|CONTEÚDO \\(PRÉ\\)|MÉTODO PERFEITO)$/, 'VÉSPERA').replace(/^WEBINÁRIO( 2027 · .*)?$/, 'WEBINÁRIO 2027'); "
A = "(j.r || []).forEach((l, i) => { "
def api(m, c, b=None):
    r = urllib.request.Request(N + c, data=json.dumps(b).encode() if b is not None else None, method=m, headers={'X-N8N-API-KEY': K, 'Content-Type': 'application/json'})
    with urllib.request.urlopen(r, timeout=120) as x: t = x.read(); return json.loads(t) if t else {}
if __name__ == '__main__':
    w = [x for x in api('GET', '/workflows?limit=200')['data'] if x['name'] == '[holding-total-2026-12] PAINEL · coleta'][0]; w = api('GET', '/workflows/' + w['id'])
    n = [x for x in w['nodes'] if x['name'] == 'Resumo da planilha e dos links'][0]; c = n['parameters']['jsCode']
    if NORM in c: print('já estava'); raise SystemExit
    assert c.count(A) == 1, c.count(A); n['parameters']['jsCode'] = c.replace(A, A + NORM)
    api('PUT', '/workflows/' + w['id'], {'name': w['name'], 'nodes': w['nodes'], 'connections': w['connections'], 'settings': {k: v for k, v in w['settings'].items() if k in ('executionOrder', 'timezone', 'errorWorkflow')}})
    print('coleta corrigida', w['id'])
