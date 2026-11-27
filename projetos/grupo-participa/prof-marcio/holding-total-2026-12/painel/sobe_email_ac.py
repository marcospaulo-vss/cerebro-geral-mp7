"""tipo: script · atualizado: 2026-11-27
Automações de e-mail do Holding Total no ActiveCampaign, no painel do HT34 (aba E-mail → Automação). Só leitura, a cada 15 minutos:
nome, ligada/desligada, total de entradas e quantos entraram desde 23/11 (início do HT34). Guarda na tabela do painel (chave acht).
Nada aqui envia e-mail nem mexe nas automações. Uso: python3 -I sobe_email_ac.py"""
import json, os, sys, urllib.request, urllib.error
sys.dont_write_bytecode = True
K = open(os.path.expanduser('~/.config/n8n/api_key')).read().strip(); N = 'https://n8n.grupoparticipa.app.br/api/v1'
AC, ACC, TAB = 'https://drmarciosa79109.api-us1.com', {'id': '6pfcXOegya5abC1i', 'name': 'ActiveCampaign'}, 'B7zmhvoUBbLXlacL'
FLUXO = '[holding-total-2026-12] PAINEL · e-mail (automações do AC)'
# automações do HT que importam para o HT34 (lista conferida em 27/11; as [HT] desligadas antigas ficam fora)
IDS = [303, 305, 306, 304, 566, 567, 446, 652, 650, 651, 655, 505, 383, 361]

def api(m, c, b=None):
    r = urllib.request.Request(N + c, data=json.dumps(b).encode() if b is not None else None, method=m, headers={'X-N8N-API-KEY': K, 'Content-Type': 'application/json'})
    try:
        with urllib.request.urlopen(r, timeout=60) as x:
            t = x.read(); return json.loads(t) if t else {}
    except urllib.error.HTTPError as e: print(m, c, e.code, e.read().decode()[:500]); raise

def no(i, nome, tipo, v, p, **k): return {'id': f'00000000-0000-4000-9343-{i:012d}', 'name': nome, 'type': 'n8n-nodes-base.' + tipo, 'typeVersion': v, 'position': [220 * i, 0], 'parameters': p, **k}
def http(i, nome, url, **k): return no(i, nome, 'httpRequest', 4.2, {'method': 'GET', 'url': url, 'authentication': 'genericCredentialType', 'genericAuthType': 'httpHeaderAuth',
    'options': {'timeout': 30000, 'response': {'response': {'neverError': True}}}}, credentials={'httpHeaderAuth': ACC}, onError='continueRegularOutput', **k)
IDJS = "return %s.map((id) => ({ json: { id } }));" % json.dumps(IDS)
JUNTA = r"""
const DESDE = '2026-11-23';
const ids = $('Automações do HT').all().map((x) => x.json.id), au = $('Uma automação').all(), ca = $('Entradas recentes').all();
const lista = ids.map((id, i) => { const a = (au[i] && au[i].json.automation) || {}, c = (ca[i] && ca[i].json.contactAutomations) || [];
  return { id, nome: a.name || ('automação ' + id), status: String(a.status || ''), ent: Number(a.entered) || 0, desde: c.filter((x) => String(x.adddate || '') >= DESDE).length, ult: String((c[0] || {}).adddate || '').slice(0, 10) }; });
const agora = new Date(Date.now() - 3 * 3600e3).toISOString().replace('T', ' ').slice(5, 16);
return [{ json: { chave: 'acht', valor: JSON.stringify({ lista, agora }), quando: String(Date.now()) } }];
"""
t = no(0, 'A cada 15 minutos', 'scheduleTrigger', 1.2, {'rule': {'interval': [{'field': 'cronExpression', 'expression': '9,24,39,54 * * * *'}]}})
ids = no(1, 'Automações do HT', 'code', 2, {'mode': 'runOnceForAllItems', 'jsCode': IDJS})
a1 = http(2, 'Uma automação', '=' + AC + '/api/3/automations/{{ $json.id }}')
a2 = http(3, 'Entradas recentes', "=" + AC + "/api/3/contactAutomations?filters[seriesid]={{ $('Automações do HT').item.json.id }}&orders[adddate]=DESC&limit=100")
jn = no(4, 'Juntar', 'code', 2, {'mode': 'runOnceForAllItems', 'jsCode': JUNTA})
sch = [{'id': k, 'displayName': k, 'required': False, 'defaultMatch': False, 'display': True, 'type': 'string', 'canBeUsedToMatch': True} for k in ('chave', 'valor', 'quando')]
gd = no(5, 'Guardar no painel', 'dataTable', 1.1, {'resource': 'row', 'operation': 'upsert', 'dataTableId': {'__rl': True, 'mode': 'id', 'value': TAB}, 'matchType': 'allConditions',
        'filters': {'conditions': [{'keyName': 'chave', 'condition': 'eq', 'keyValue': '={{ $json.chave }}'}]}, 'columns': {'mappingMode': 'defineBelow', 'value': {k: '={{ $json.%s }}' % k for k in ('chave', 'valor', 'quando')}, 'matchingColumns': [], 'schema': sch}, 'options': {}})
nos = [t, ids, a1, a2, jn, gd]
c = {a['name']: {'main': [[{'node': b['name'], 'type': 'main', 'index': 0}]]} for a, b in zip(nos, nos[1:])}
S = {'executionOrder': 'v1', 'timezone': 'America/Sao_Paulo', 'saveDataSuccessExecution': 'none', 'saveExecutionProgress': False}
ja = {x['name']: x['id'] for x in api('GET', '/workflows?limit=250')['data']}
bd = {'name': FLUXO, 'nodes': nos, 'connections': c, 'settings': S}
r = api('PUT', '/workflows/' + ja[FLUXO], bd) if FLUXO in ja else api('POST', '/workflows', bd)
api('POST', f"/workflows/{r['id']}/activate"); print('e-mail AC', r['id'], FLUXO)
