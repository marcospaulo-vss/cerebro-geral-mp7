"""Livro de disparos, versão separada (08/12/2026). Não mexe em nenhum fluxo nem tabela do painel atual: só LÊ a tabela de entregas.
Uso: python3 -I sobe_livro.py [--carga]   (--carga: soma tudo do zero pelo Mac antes de ligar o fluxo)"""
import json, os, sys, datetime
D = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, D)
from n8n import api, linhas, tabela
ENTREGAS = 'xjbrpGTAUXlRHHh5'   # sem_07_entregas (só leitura)
EST = tabela('livro_estado', [('chave', 'string'), ('valor', 'string'), ('quando', 'string')])
COLS = [('codigo', 'string'), ('env', 'number'), ('ent', 'number'), ('lid', 'number'), ('fal', 'number'), ('pen', 'number'), ('custo', 'number'), ('motivos', 'string'), ('primeiro', 'string'), ('ultimo', 'string'), ('atualizado', 'string')]
ENT = tabela('livro_entregas', COLS)
agora = lambda: (datetime.datetime.now(datetime.timezone.utc).replace(tzinfo=None) - datetime.timedelta(hours=3)).strftime('%Y-%m-%d %H:%M')

def soma(rows):
    g = {}
    for r in rows:
        c = r.get('codigo')
        if not c: continue
        o = g.setdefault(c, {'codigo': c, 'env': 0, 'ent': 0, 'lid': 0, 'fal': 0, 'pen': 0, 'custo': 0.0, 'm': {}, 'primeiro': '', 'ultimo': ''})
        o['env'] += 1; o['custo'] += float(r.get('custo') or 0); s = r.get('status')
        if s in ('ENTREGUE', 'LIDA'): o['ent'] += 1
        if s == 'LIDA': o['lid'] += 1
        if s == 'PENDENTE': o['pen'] += 1
        if s == 'FALHOU': o['fal'] += 1; k = r.get('motivo') or 'sem motivo'; o['m'][k] = o['m'].get(k, 0) + 1
        q = str(r.get('quando') or '')
        if q and (not o['primeiro'] or q < o['primeiro']): o['primeiro'] = q
        if q > o['ultimo']: o['ultimo'] = q
    ag = agora()
    return [{**{k: v for k, v in o.items() if k != 'm'}, 'custo': round(o['custo'], 4), 'motivos': json.dumps(o['m'], ensure_ascii=False), 'atualizado': ag} for o in g.values()]

def grava_estado(chave, valor):
    api('POST', f'/data-tables/{EST}/rows/upsert', {'filter': {'type': 'and', 'filters': [{'columnName': 'chave', 'condition': 'eq', 'value': chave}]}, 'data': {'chave': chave, 'valor': valor, 'quando': agora()}})

if '--carga' in sys.argv:
    ini = datetime.datetime.now(datetime.timezone.utc).replace(tzinfo=None).strftime('%Y-%m-%dT%H:%M:%S.000Z')
    rows = linhas(ENTREGAS); print('linhas lidas', len(rows))
    S = soma(rows)
    for x in linhas(ENT): api('DELETE', f"/data-tables/{ENT}/rows/delete?filter=" + __import__('urllib.parse').parse.quote(json.dumps({'type': 'and', 'filters': [{'columnName': 'id', 'condition': 'eq', 'value': x['id']}]})))
    for i in range(0, len(S), 100): api('POST', f'/data-tables/{ENT}/rows', {'data': S[i:i + 100]})
    grava_estado('cursor', ini); print('códigos', len(S), 'cursor', ini)

# fluxo: a cada minuto, só os códigos que mudaram desde o cursor
def no(i, nome, tipo, v, p, **k): return {'id': f'00000000-0000-4000-9100-{i:012d}', 'name': nome, 'type': 'n8n-nodes-base.' + tipo, 'typeVersion': v, 'position': [220 * i, 0], 'parameters': p, **k}
rl = lambda t: {'__rl': True, 'mode': 'id', 'value': t}
get = lambda i, nome, t, conds, **k: no(i, nome, 'dataTable', 1.1, {'resource': 'row', 'operation': 'get', 'dataTableId': rl(t), 'matchType': 'allConditions', 'filters': {'conditions': conds}, 'returnAll': True}, retryOnFail=True, maxTries=3, waitBetweenTries=2000, **k)
js = lambda i, nome, c, **k: no(i, nome, 'code', 2, {'mode': 'runOnceForAllItems', 'jsCode': c}, **k)
def ups(i, nome, t, chave, cols):
    sch = [{'id': a, 'displayName': a, 'required': False, 'defaultMatch': False, 'display': True, 'type': b, 'canBeUsedToMatch': True} for a, b in cols]
    return no(i, nome, 'dataTable', 1.1, {'resource': 'row', 'operation': 'upsert', 'dataTableId': rl(t), 'matchType': 'allConditions', 'filters': {'conditions': [{'keyName': chave, 'condition': 'eq', 'keyValue': '={{ $json.%s }}' % chave}]}, 'columns': {'mappingMode': 'defineBelow', 'value': {a: '={{ $json.%s }}' % a for a, _ in cols}, 'matchingColumns': [], 'schema': sch}, 'options': {}})
N = [
    no(0, 'A cada minuto', 'scheduleTrigger', 1.2, {'rule': {'interval': [{'field': 'cronExpression', 'expression': '* * * * *'}]}}),
    get(1, 'Ler estado', EST, [], executeOnce=True, alwaysOutputData=True),
    js(2, 'Cursor', "const r = $('Ler estado').all().map(i => i.json).find(x => x.chave === 'cursor');\nreturn [{ json: { cursor: r && r.valor ? r.valor : new Date(Date.now() - 10 * 60e3).toISOString() } }];"),
    get(3, 'Entregas novas', ENTREGAS, [{'keyName': 'updatedAt', 'condition': 'gt', 'keyValue': "={{ $('Cursor').first().json.cursor }}"}], executeOnce=True, alwaysOutputData=True),
    js(4, 'Códigos tocados', "const rows = $('Entregas novas').all().map(i => i.json).filter(x => x && x.codigo);\nif (!rows.length) return [];\nlet mx = $('Cursor').first().json.cursor;\nfor (const r of rows) { const u = new Date(r.updatedAt).toISOString(); if (u > mx) mx = u; }\nreturn [...new Set(rows.map(r => r.codigo))].map(c => ({ json: { codigo: c, novo: mx } }));"),
    get(5, 'Ler código', ENTREGAS, [{'keyName': 'codigo', 'condition': 'eq', 'keyValue': '={{ $json.codigo }}'}]),
    js(6, 'Somar', open(D + '/somar.js').read()),
    ups(7, 'Gravar entregas', ENT, 'codigo', COLS),
    js(8, 'Novo cursor', "return [{ json: { chave: 'cursor', valor: $('Códigos tocados').first().json.novo, quando: new Date(Date.now() - 3 * 3600e3).toISOString().slice(0, 16).replace('T', ' ') } }];", executeOnce=True),
    ups(9, 'Gravar cursor', EST, 'chave', [('chave', 'string'), ('valor', 'string'), ('quando', 'string')]),
]
con = {a['name']: {'main': [[{'node': b['name'], 'type': 'main', 'index': 0}]]} for a, b in zip(N, N[1:])}
nome = '[LIVRO] entregas por disparo'
bd = {'name': nome, 'nodes': N, 'connections': con, 'settings': {'executionOrder': 'v1', 'timezone': 'America/Sao_Paulo', 'saveDataSuccessExecution': 'none', 'saveExecutionProgress': False}}
ja = {w['name']: w['id'] for w in api('GET', '/workflows?limit=250')['data']}
r = api('PUT', '/workflows/' + ja[nome], bd) if nome in ja else api('POST', '/workflows', bd)
if r.get('id') and nome not in ja:
    try: api('PUT', f"/workflows/{r['id']}/transfer", {'destinationProjectId': '978PYIAI4Q7wqt9k'})
    except Exception: pass
api('POST', f"/workflows/{r['id']}/activate"); print(r['id'], nome, 'ligado')
