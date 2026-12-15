"""tipo: script · atualizado: 2026-12-15
Sobe "[vigia] casar peças com envios" no n8n da casa: a cada 15 min lê as abas GRUPO e E-MAIL de cada projeto de
projetos.json, acha a peça sem ID NA FERRAMENTA e grava o id do envio real (ação do SendFlow ou campanha do AC).
Daí o VIGIA DE ENVIOS confere status, métricas e custo sozinho. Ninguém precisa mais colar id na planilha.
Nada aqui envia mensagem. Chaves: só as credenciais que já estão no n8n.
SendFlow: 1 leitura de contas + 2 contas por rodada (12 consultas/h; vigia 72/h; limite deles 120/h).
Uso: python3 -I sobe_casar.py [--desligado]"""
import json, os, sys, urllib.request, urllib.error
D = os.path.dirname(os.path.abspath(__file__)); H = os.path.expanduser
K = open(H('~/.config/n8n/api_key')).read().strip(); N = 'https://n8n.grupoparticipa.app.br/api/v1'
def api(m, c, b=None):
    r = urllib.request.Request(N + c, data=json.dumps(b).encode() if b is not None else None, method=m,
                               headers={'X-N8N-API-KEY': K, 'Content-Type': 'application/json'})
    try:
        with urllib.request.urlopen(r, timeout=60) as x: return json.loads(x.read() or b'{}')
    except urllib.error.HTTPError as e: print(m, c, e.code, e.read().decode()[:600]); raise

CR = {'sf': {'httpHeaderAuth': {'id': 'loyoIEZbiPm6yu0c', 'name': 'Header Auth account'}},
      'ac': {'httpHeaderAuth': {'id': '6pfcXOegya5abC1i', 'name': 'ActiveCampaign'}},
      'ponte': {'httpCustomAuth': {'id': 'xvWcVinCLH1kvvKn', 'name': 'Ponte planilhas'}}}
PROJ = json.load(open(os.path.join(D, '..', 'projetos.json')))
PONTE = open(H('~/.config/planilha/ponte')).read().split()[0]          # só a URL; a chave fica na credencial
AC = open(H('~/.config/activecampaign/base_url')).read().strip().rstrip('/')
SF = 'https://sendflow.pro/sendapi'

def no(i, nome, tipo, v, p, x, y, **k):
    return {'id': f'00000000-0000-4000-9200-{i:012d}', 'name': nome, 'type': 'n8n-nodes-base.' + tipo,
            'typeVersion': v, 'position': [x, y], 'parameters': p, **k}
RESP = {'response': {'response': {'fullResponse': True, 'neverError': True, 'responseFormat': 'json'}}}
def http(i, nome, metodo, cred, x, corpo=False, ua=False, timeout=60000, **k):
    p = {'method': metodo, 'url': '={{ $json.url }}', 'authentication': 'genericCredentialType',
         'genericAuthType': 'httpCustomAuth' if cred == 'ponte' else 'httpHeaderAuth', 'options': {'timeout': timeout, **RESP}}
    if ua: p.update(sendHeaders=True, headerParameters={'parameters': [{'name': 'User-Agent', 'value': 'Mozilla/5.0'}]})
    if corpo: p.update(sendBody=True, specifyBody='json', jsonBody='={{ JSON.stringify($json.body) }}')
    return no(i, nome, 'httpRequest', 4.2, p, x, 0, credentials=CR[cred], onError='continueRegularOutput',
              retryOnFail=True, maxTries=3, waitBetweenTries=5000, **k)
js = lambda i, nome, c, x, **k: no(i, nome, 'code', 2, {'mode': 'runOnceForAllItems', 'jsCode': c}, x, 0, **k)

CFG = {k: {'tag': v.get('tag', ''), 'ac_tag': v.get('ac_tag', ''), 'planilha': v['planilha'],
           'abas': {a: c for a, c in v['abas'].items() if c in ('grupo', 'email')}} for k, v in PROJ.items() if v.get('casar', True)}
PLANO = f"""const P = {json.dumps(CFG, ensure_ascii=False)};
const out = [];
for (const [k, p] of Object.entries(P)) for (const [aba, canal] of Object.entries(p.abas))
  out.push({{ json: {{ url: {json.dumps(PONTE)}, body: {{ op: 'ler', id: p.planilha, intervalo: `'${{aba}}'!A1:AL420` }}, proj: k, aba, canal }} }});
return out;"""
CONTAS = f"""// 2 contas por rodada, em rodízio; conta banida/suspensa fica fora
const S = $getWorkflowStaticData('global');
const d = $input.first().json.body || {{}}; const it = Array.isArray(d) ? d : (d.items || []);
const ok = it.filter(a => a.type === 'whatsapp' && !((a.whatsappSuspension || {{}}).suspended)).map(a => a.id).sort();
if (!ok.length) return [];
S.rr = ((S.rr || 0) + 2) % ok.length;
return [ok[S.rr], ok[(S.rr + 1) % ok.length]].filter((x, i, l) => l.indexOf(x) === i)
  .map(id => ({{ json: {{ id, url: {json.dumps(SF)} + '/actions?accountId=' + id + '&rootOnly=true&type=sendMessages&includeMessages=true&limit=100' }} }}));"""
CASAR = open(os.path.join(D, 'casar.js')).read() + f"""
// ---------- n8n ----------
const S = $getWorkflowStaticData('global'); const agora = new Date();
S.acoes = S.acoes || {{}};
for (const i of $('Ações do SendFlow').all()) {{
  const b = i.json.body; if (!b || !Array.isArray(b.actions)) continue;
  const conta = (b.actions[0] || {{}}).accountId; if (!conta) continue;
  S.acoes[conta] = b.actions.filter(a => a.type === 'sendMessages' && Date.now() - new Date(a.createdAt).getTime() < 6 * 86400e3)
    .map(a => ({{ id: a.id, type: a.type, parentId: a.parentId, releaseId: a.releaseId, scheduledTo: a.scheduledTo, startedAt: a.startedAt,
      createdAt: a.createdAt, messages: (a.messages || []).map(m => ({{ message: {{ text: (m.message || {{}}).text || '', caption: (m.message || {{}}).caption || '' }} }})) }}));
}}
const acoes = [].concat(...Object.values(S.acoes));
const ac = ($('Campanhas do AC').first().json.body || {{}}).campaigns || [];
const abas = $('Planilhas').all().map((i, n) => {{ const m = $('Plano').all()[n].json;
  return {{ proj: m.proj, aba: m.aba, canal: m.canal, sid: m.body.id, r: ((i.json.body || {{}}).r) || [] }}; }}).filter(a => a.r.length);
const P = {json.dumps({k: {'tag': v['tag'], 'ac_tag': v['ac_tag']} for k, v in CFG.items()}, ensure_ascii=False)};
const {{ grava, log }} = casar(P, abas, acoes, ac, agora);
S.ultima = {{ quando: agora.toISOString(), abas: abas.length, acoes: acoes.length, campanhas: ac.length, gravou: grava.length, log: log.slice(0, 20) }};
S.historico = (S.historico || []).concat(grava.map(g => ({{ q: agora.toISOString(), p: g.proj, c: g.canal, l: g.linha, peca: g.peca, v: g.valor }}))).slice(-300);
return grava.map(g => ({{ json: {{ url: {json.dumps(PONTE)}, body: {{ op: 'gravar', id: g.sid, intervalo: g.intervalo, valores: [[g.valor]] }} }} }}));"""

n = [no(0, 'A cada 15 minutos', 'scheduleTrigger', 1.2, {'rule': {'interval': [{'field': 'cronExpression', 'expression': '4,19,34,49 * * * *'}]}}, 0, 0),
     js(1, 'Plano', PLANO, 220),
     http(2, 'Planilhas', 'POST', 'ponte', 440, corpo=True, timeout=300000),
     no(3, 'URL das contas', 'set', 3.4, {'mode': 'raw', 'jsonOutput': json.dumps({'url': SF + '/accounts'}), 'options': {}}, 660, 0, executeOnce=True),
     http(4, 'Contas do SendFlow', 'GET', 'sf', 880, ua=True),
     js(5, 'Escolher contas', CONTAS, 1100, alwaysOutputData=True),
     http(6, 'Ações do SendFlow', 'GET', 'sf', 1320, ua=True, alwaysOutputData=True),
     no(7, 'URL do AC', 'set', 3.4, {'mode': 'raw', 'jsonOutput': json.dumps({'url': AC + '/api/3/campaigns?limit=100&orders%5Bsdate%5D=DESC'}), 'options': {}}, 1540, 0, executeOnce=True),
     http(8, 'Campanhas do AC', 'GET', 'ac', 1760),
     js(9, 'Casar', CASAR, 1980),
     http(10, 'Gravar ID NA FERRAMENTA', 'POST', 'ponte', 2200, corpo=True, timeout=120000)]
con = {a['name']: {'main': [[{'node': b['name'], 'type': 'main', 'index': 0}]]} for a, b in zip(n, n[1:])}
S = {'executionOrder': 'v1', 'timezone': 'America/Sao_Paulo', 'saveDataSuccessExecution': 'none', 'saveExecutionProgress': False,
     'saveManualExecutions': True, 'availableInMCP': True}
nome = '[vigia] casar peças com envios'
ja = {x['name']: x for x in api('GET', '/workflows?limit=250')['data']}
corpo = {'name': nome, 'nodes': n, 'connections': con, 'settings': S}
if nome in ja:
    wid = ja[nome]['id']; atual = api('GET', '/workflows/' + wid)
    if atual.get('staticData'): corpo['staticData'] = atual['staticData']
    r = api('PUT', '/workflows/' + wid, corpo)
else: r = api('POST', '/workflows', corpo)
if '--desligado' not in sys.argv: api('POST', f"/workflows/{r['id']}/activate")
print(r['id'], nome, 'desligado' if '--desligado' in sys.argv else 'ativo')
