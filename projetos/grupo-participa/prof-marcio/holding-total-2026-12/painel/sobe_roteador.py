"""Roteador do HT34 no n8n: recebe os eventos da Hotmart (webhook 2.0) e põe cada lead no fluxo certo.
Não envia nada: só grava em que fluxo o lead está (tabela ht34_leads, no n8n) para o painel contar e, depois, para os fluxos de envio lerem.
Regra: cada evento novo tira o lead do fluxo em que estava; quem comprou não volta para recuperação.
Uso: python3 -I sobe_roteador.py   (o hottok da Hotmart, quando houver, fica em ~/.config/hotmart/hottok_ht, nunca no repositório)
Dado de lead fica só na tabela do n8n, nunca aqui."""
import json, os, sys, urllib.request, urllib.error
sys.dont_write_bytecode = True
H = os.path.expanduser
K = open(H('~/.config/n8n/api_key')).read().strip(); N = 'https://n8n.grupoparticipa.app.br/api/v1'
PROJETO, NOME_TAB, FLUXO = '978PYIAI4Q7wqt9k', 'ht34_leads', '[holding-total-2026-12] ROTEADOR · Hotmart'
hp = H('~/.config/hotmart/hottok_ht'); HOTTOK = open(hp).read().strip() if os.path.exists(hp) else ''

def api(m, c, b=None):
    r = urllib.request.Request(N + c, data=json.dumps(b).encode() if b is not None else None, method=m, headers={'X-N8N-API-KEY': K, 'Content-Type': 'application/json'})
    try:
        with urllib.request.urlopen(r, timeout=60) as x:
            t = x.read(); return json.loads(t) if t else {}
    except urllib.error.HTTPError as e: print(m, c, e.code, e.read().decode()[:500]); raise

COLS = ('email', 'nome', 'telefone', 'fluxo', 'passou', 'evento', 'pagamento', 'produto', 'produto_id', 'comprou', 'compra_em', 'quando', 'hottok')
tabs = api('GET', '/data-tables?limit=100')['data']; tb = next((t['id'] for t in tabs if t['name'] == NOME_TAB), None)
if not tb:
    tb = api('POST', '/data-tables', {'name': NOME_TAB, 'projectId': PROJETO, 'columns': [{'name': c, 'type': 'string'} for c in COLS]})['id']; print('tabela criada', tb)

LER = r"""
const HOTTOK = %s;
const it = $input.first().json, h = it.headers || {}, b = it.body || {};
const tok = h['x-hotmart-hottok'] || b.hottok || '';
const conferido = HOTTOK ? (tok === HOTTOK ? 'ok' : 'errado') : 'sem-hottok';
if (conferido === 'errado') return [];
const ev = String(b.event || '').toUpperCase(), d = b.data || {}, buyer = d.buyer || {}, pur = d.purchase || {};
const pag = String((pur.payment || {}).type || '').toUpperCase();
const email = String(buyer.email || '').trim().toLowerCase();
if (!email || !ev) return [];
// evento da Hotmart -> fluxo do HT34
let fluxo = '';
if (ev === 'PURCHASE_OUT_OF_SHOPPING_CART') fluxo = 'abandono';
else if (ev === 'PURCHASE_BILLET_PRINTED' || ev === 'PURCHASE_EXPIRED' || ev === 'PURCHASE_DELAYED') fluxo = pag === 'PIX' ? 'pix' : 'boleto';
else if (ev === 'PURCHASE_CANCELED') fluxo = 'cartao';
else if (ev === 'PURCHASE_APPROVED' || ev === 'PURCHASE_COMPLETE') fluxo = 'compra';
else if (ev === 'PURCHASE_REFUNDED' || ev === 'PURCHASE_CHARGEBACK' || ev === 'PURCHASE_PROTEST') fluxo = 'saiu';
if (!fluxo) return [];
const ms = Number(b.creation_date) || Date.now();
const sp = new Date(ms - 3 * 3600e3).toISOString().replace('T', ' ').slice(0, 16);
return [{ json: { email, nome: String(buyer.name || ''), telefone: String(buyer.checkout_phone || buyer.phone || ''), fluxo, evento: ev, pagamento: pag,
  produto: String((d.product || {}).name || ''), produto_id: String((d.product || {}).id || ''), quando: sp, hottok: conferido } }];
""" % json.dumps(HOTTOK)

DECIDIR = r"""
const n = $('Ler evento').first().json, velho = ($input.all().map(x => x.json).filter(x => x.email)[0]) || {};
const comprou = velho.comprou === '1' || n.fluxo === 'compra';
let fluxo = n.fluxo;
// quem já comprou não volta para recuperação; reembolso tira de tudo
if (velho.comprou === '1' && ['abandono', 'boleto', 'pix', 'cartao'].includes(fluxo)) fluxo = velho.fluxo;
const passou = [...new Set(String(velho.passou || '').split(',').filter(Boolean).concat([fluxo]))].join(',');
return [{ json: { email: n.email, nome: n.nome || velho.nome || '', telefone: n.telefone || velho.telefone || '', fluxo, passou, evento: n.evento,
  pagamento: n.pagamento || velho.pagamento || '', produto: n.produto || velho.produto || '', produto_id: n.produto_id || velho.produto_id || '',
  comprou: fluxo === 'saiu' ? '0' : comprou ? '1' : '0', compra_em: n.fluxo === 'compra' ? n.quando.slice(0, 10) : (velho.compra_em || ''), quando: n.quando, hottok: n.hottok } }];
"""

def no(i, nome, tipo, v, p, y=0, **k): return {'id': f'00000000-0000-4000-9341-{i:012d}', 'name': nome, 'type': 'n8n-nodes-base.' + tipo, 'typeVersion': v, 'position': [240 * i, y], 'parameters': p, **k}
rl = {'__rl': True, 'mode': 'id', 'value': tb}
sch = [{'id': c, 'displayName': c, 'required': False, 'defaultMatch': False, 'display': True, 'type': 'string', 'canBeUsedToMatch': True} for c in COLS]
w = no(0, 'Evento da Hotmart', 'webhook', 2.1, {'httpMethod': 'POST', 'path': 'ht34-hotmart', 'authentication': 'none', 'responseMode': 'onReceived', 'options': {}}, webhookId='9a7e3f10-34d1-4c2b-8e5f-3a4d0a7e0002')
le = no(1, 'Ler evento', 'code', 2, {'mode': 'runOnceForAllItems', 'jsCode': LER})
bu = no(2, 'Lead já existe?', 'dataTable', 1.1, {'resource': 'row', 'operation': 'get', 'dataTableId': rl, 'matchType': 'allConditions',
        'filters': {'conditions': [{'keyName': 'email', 'condition': 'eq', 'keyValue': "={{ $json.email }}"}]}, 'returnAll': True}, alwaysOutputData=True)
de = no(3, 'Decidir o fluxo', 'code', 2, {'mode': 'runOnceForAllItems', 'jsCode': DECIDIR})
gr = no(4, 'Gravar o lead', 'dataTable', 1.1, {'resource': 'row', 'operation': 'upsert', 'dataTableId': rl, 'matchType': 'allConditions',
        'filters': {'conditions': [{'keyName': 'email', 'condition': 'eq', 'keyValue': '={{ $json.email }}'}]},
        'columns': {'mappingMode': 'defineBelow', 'value': {c: '={{ $json.%s }}' % c for c in COLS}, 'matchingColumns': [], 'schema': sch}, 'options': {}})
nos = [w, le, bu, de, gr]
c = {a['name']: {'main': [[{'node': b['name'], 'type': 'main', 'index': 0}]]} for a, b in zip(nos, nos[1:])}
S = {'executionOrder': 'v1', 'timezone': 'America/Sao_Paulo', 'saveDataSuccessExecution': 'all', 'saveExecutionProgress': False}
ja = {x['name']: x['id'] for x in api('GET', '/workflows?limit=250')['data']}
bd = {'name': FLUXO, 'nodes': nos, 'connections': c, 'settings': S}
r = api('PUT', '/workflows/' + ja[FLUXO], bd) if FLUXO in ja else api('POST', '/workflows', bd)
api('POST', f"/workflows/{r['id']}/activate")
print('roteador', r['id'], 'tabela', tb, 'hottok', 'conferido' if HOTTOK else 'ainda sem (aceita e marca sem-hottok)')
print('URL para a Hotmart: https://n8n.grupoparticipa.app.br/webhook/ht34-hotmart')
