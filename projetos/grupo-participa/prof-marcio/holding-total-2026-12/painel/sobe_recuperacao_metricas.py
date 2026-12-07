"""tipo: script · atualizado: 2026-12-07
Métricas da recuperação e do check-in por API do HT34 no sistema (ordem do Marcos Paulo, 07/12: "coloque esse fluxo no sistema").
Fluxo "[holding-total-2026-12] PAINEL · recuperação (API)", a cada 15 min, só leitura nas ferramentas:
- envios: tabela ht34_rec_enviados (o teste no 1203 fica fora);
- entregues, falhas e custo real: log da Infobip por bulkId (ht34-rec-<evento>-<dia>), guardado por messageId (o log some em 48 h);
- cliques: Switchy, links ht34-*-ap (pecas/links_recuperacao.py);
- compraram depois do aviso: telefone que aparece no onboarding dos compradores (ht34_onb_enviados) depois do envio.
Grava a chave recht na ht34_painel (aba API do painel) e as colunas K a O das abas RECUPERAÇÃO e ONBOARDING.
Lidos: a Infobip não devolve leitura no log; fica vazio. Uso: python3 -I sobe_recuperacao_metricas.py"""
import json, os, sys, urllib.request, urllib.error
sys.dont_write_bytecode = True
D = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(D, '..', 'pecas'))
from links_recuperacao import LINKS
K = open(os.path.expanduser('~/.config/n8n/api_key')).read().strip(); N = 'https://n8n.grupoparticipa.app.br/api/v1'
PONTE = open(os.path.expanduser('~/.config/planilha/ponte')).read().split()[0]
MENS = '1jtElVFHOIDKNQd61W5gfWPo4u71CXdzlLI0F_pJfwho'
FLUXO = '[holding-total-2026-12] PAINEL · recuperação (API)'
T = {'painel': 'B7zmhvoUBbLXlacL', 'env': 'UGU8YOmF2WmMd4gn', 'onb': 'pYB3CP5J6osJGZFp'}
IB = {'httpHeaderAuth': {'id': 'i5lX6ZNnCHVFmhTb', 'name': 'Infobip'}}
SW = {'httpHeaderAuth': {'id': 'bx2CVtR8WT2xeclF', 'name': 'Switchy API (Api-Authorization)'}}
PC = {'httpCustomAuth': {'id': 'xvWcVinCLH1kvvKn', 'name': 'Ponte planilhas'}}
# evento: (nome no painel, aba, linha)
EV = {'carrinho': ('Carrinho abandonado', 'RECUPERAÇÃO', 5), 'aguardando': ('Boleto ou Pix gerado', 'RECUPERAÇÃO', 6),
      'pix': ('Pix vencido', 'RECUPERAÇÃO', 7), 'cartao': ('Cartão recusado', 'RECUPERAÇÃO', 8),
      'cancelada': ('Pedido cancelado', 'RECUPERAÇÃO', 9), 'checkin': ('Check-in pendente', 'ONBOARDING', 8)}
CFG = {e: {'nome': v[0], 'aba': v[1], 'linha': v[2], 'cod': LINKS[e][0], 'slug': LINKS[e][1]} for e, v in EV.items()}

def api(m, c, b=None):
    r = urllib.request.Request(N + c, data=json.dumps(b).encode() if b is not None else None, method=m, headers={'X-N8N-API-KEY': K, 'Content-Type': 'application/json'})
    try:
        with urllib.request.urlopen(r, timeout=60) as x:
            t = x.read(); return json.loads(t) if t else {}
    except urllib.error.HTTPError as e: print(m, c, e.code, e.read().decode()[:500]); raise

def no(i, nome, tipo, v, p, **k): return {'id': f'00000000-0000-4000-9347-{i:012d}', 'name': nome, 'type': 'n8n-nodes-base.' + tipo, 'typeVersion': v, 'position': [220 * i, 0], 'parameters': p, **k}
def tab(i, nome, t): return no(i, nome, 'dataTable', 1.1, {'resource': 'row', 'operation': 'get', 'dataTableId': {'__rl': True, 'mode': 'id', 'value': t}, 'returnAll': True}, alwaysOutputData=True, executeOnce=True)
NEVER = {'timeout': 30000, 'response': {'response': {'neverError': True, 'fullResponse': True}}}

BULKS = r"""
// bulkIds dos últimos 2 dias (o log da Infobip guarda 48 h)
const CFG = %s, out = [];
for (const d of [0, 1, 2]) { const t = new Date(Date.now() - 3 * 3600e3 - d * 864e5).toISOString().slice(0, 10).replace(/-/g, '');
  for (const e of Object.keys(CFG)) out.push({ json: { bulk: 'ht34-rec-' + e + '-' + t } }); }
return out;
""" % json.dumps(CFG, ensure_ascii=False)

SOMA = r"""
const CFG = %s, S = $getWorkflowStaticData('global'); S.log = S.log || {};
// 1) guarda o status de cada mensagem (entregue, falha, preço) antes que o log suma
for (const it of $('Log da Infobip').all()) for (const x of ((it.json.body || {}).results || [])) {
  if (!x.messageId) continue; S.log[x.messageId] = { g: (x.status || {}).groupName || '?', p: parseFloat((x.price || {}).pricePerMessage || 0) || 0 }; }
// 2) cliques do Switchy
const cli = {}; for (const l of ((($('Cliques do Switchy').first().json.body || {}).data || {}).links || [])) cli[l.id] = l.clicks;
// 3) compradores (onboarding): telefone -> primeira compra
const comp = {}; for (const r of $('Compradores').all()) { const t = String(r.json.telefone || ''), q = String(r.json.quando || ''); if (t && (!comp[t] || q < comp[t])) comp[t] = q; }
// 4) por evento
const lista = [], tot = { env: 0, ent: 0, fal: 0, pen: 0, cli: 0, comp: 0, custo: 0 };
for (const [e, c] of Object.entries(CFG)) {
  const rows = $('Enviados').all().map((r) => r.json).filter((r) => r.evento === e && !String(r.chave || '').startsWith('teste-'));
  const ok = rows.filter((r) => r.status === 'aceito'); let ent = 0, fal = 0, pen = 0, custo = 0, cp = 0, ult = '';
  for (const r of ok) { const L = S.log[r.messageId]; if (!L) pen++; else if (['DELIVERED', 'SEEN'].includes(L.g)) ent++; else if (['PENDING'].includes(L.g)) pen++; else fal++;
    custo += L ? L.p : 0.08; if (comp[r.telefone] && comp[r.telefone] >= r.quando) cp++; if (r.quando > ult) ult = r.quando; }
  const o = { ev: e, nome: c.nome, cod: c.cod, aba: c.aba, linha: c.linha, slug: c.slug, env: ok.length, err: rows.length - ok.length, ent, fal, pen,
    cli: cli[c.slug] == null ? null : cli[c.slug], comp: e === 'checkin' ? null : cp, custo: Math.round(custo * 100) / 100, ult };
  lista.push(o); for (const k of ['env', 'ent', 'fal', 'pen', 'comp', 'custo']) tot[k] += o[k] || 0; tot.cli += o.cli || 0;
}
tot.custo = Math.round(tot.custo * 100) / 100;
const agora = new Date(Date.now() - 3 * 3600e3).toISOString().replace('T', ' ').slice(5, 16);
// 5) planilha: K enviados, L entregues, M lidos (vazio), N cliques, O custo
const dados = lista.map((o) => ({ range: `'${o.aba}'!K${o.linha}:O${o.linha}`, values: [[o.env, o.ent, '', o.cli == null ? '' : o.cli, o.custo]] }));
return [{ json: { chave: 'recht', valor: JSON.stringify({ lista, tot, agora }), quando: String(Date.now()), linhas: dados.map((x) => ({ op: 'gravar', id: '%s', intervalo: x.range, valores: x.values })) } }];
""" % (json.dumps(CFG, ensure_ascii=False), MENS)

QL = '{links(where:{id:{_in:%s}}){id clicks}}' % json.dumps([c['slug'] for c in CFG.values()])
nos = [
    no(0, 'A cada 15 minutos', 'scheduleTrigger', 1.2, {'rule': {'interval': [{'field': 'cronExpression', 'expression': '4,19,34,49 * * * *'}]}}),
    tab(1, 'Enviados', T['env']), tab(2, 'Compradores', T['onb']),
    no(3, 'Dias e eventos', 'code', 2, {'mode': 'runOnceForAllItems', 'jsCode': BULKS}),
    no(4, 'Log da Infobip', 'httpRequest', 4.2, {'method': 'GET', 'url': "=https://8k6q23.api-us.infobip.com/whatsapp/2/logs?bulkId={{ $json.bulk }}&limit=1000",
        'authentication': 'genericCredentialType', 'genericAuthType': 'httpHeaderAuth', 'options': NEVER}, credentials=IB, onError='continueRegularOutput'),
    no(5, 'Cliques do Switchy', 'httpRequest', 4.2, {'method': 'POST', 'url': 'https://graphql.switchy.io/v1/graphql', 'authentication': 'genericCredentialType',
        'genericAuthType': 'httpHeaderAuth', 'sendBody': True, 'specifyBody': 'json', 'jsonBody': json.dumps({'query': QL}), 'options': NEVER},
        credentials=SW, executeOnce=True, onError='continueRegularOutput'),
    no(6, 'Somar', 'code', 2, {'mode': 'runOnceForAllItems', 'jsCode': SOMA}),
    no(7, 'Guardar no painel', 'dataTable', 1.1, {'resource': 'row', 'operation': 'upsert', 'dataTableId': {'__rl': True, 'mode': 'id', 'value': T['painel']}, 'matchType': 'allConditions',
        'filters': {'conditions': [{'keyName': 'chave', 'condition': 'eq', 'keyValue': '={{ $json.chave }}'}]},
        'columns': {'mappingMode': 'defineBelow', 'value': {k: '={{ $json.%s }}' % k for k in ('chave', 'valor', 'quando')}, 'matchingColumns': [],
                    'schema': [{'id': k, 'displayName': k, 'required': False, 'defaultMatch': False, 'display': True, 'type': 'string', 'canBeUsedToMatch': True} for k in ('chave', 'valor', 'quando')]}, 'options': {}}),
    no(8, 'Gravar na planilha', 'httpRequest', 4.2, {'method': 'POST', 'url': PONTE, 'authentication': 'genericCredentialType', 'genericAuthType': 'httpCustomAuth', 'sendBody': True,
        'specifyBody': 'json', 'jsonBody': "={{ JSON.stringify($json) }}", 'options': {'timeout': 120000}}, credentials=PC, onError='continueRegularOutput'),
    no(9, 'Linhas da planilha', 'code', 2, {'mode': 'runOnceForAllItems', 'jsCode': "return $('Somar').first().json.linhas.map((x) => ({ json: x }));"}),
]
L = lambda b: [[{'node': b, 'type': 'main', 'index': 0}]]
con = {'A cada 15 minutos': {'main': L('Enviados')}, 'Enviados': {'main': L('Compradores')}, 'Compradores': {'main': L('Dias e eventos')},
       'Dias e eventos': {'main': L('Log da Infobip')}, 'Log da Infobip': {'main': L('Cliques do Switchy')}, 'Cliques do Switchy': {'main': L('Somar')},
       'Somar': {'main': L('Guardar no painel')}, 'Guardar no painel': {'main': L('Linhas da planilha')}, 'Linhas da planilha': {'main': L('Gravar na planilha')}}
S = {'executionOrder': 'v1', 'timezone': 'America/Sao_Paulo'}
ja = {x['name']: x['id'] for x in api('GET', '/workflows?limit=250')['data']}
bd = {'name': FLUXO, 'nodes': nos, 'connections': con, 'settings': S}
if FLUXO in ja:
    at = api('GET', '/workflows/' + ja[FLUXO]);
    if at.get('staticData'): bd['staticData'] = at['staticData']
    r = api('PUT', '/workflows/' + ja[FLUXO], bd)
else: r = api('POST', '/workflows', bd)
api('POST', f"/workflows/{r['id']}/activate"); print('ativo', r['id'], FLUXO)
