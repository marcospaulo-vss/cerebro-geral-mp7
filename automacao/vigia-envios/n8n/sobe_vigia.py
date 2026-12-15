"""tipo: script · atualizado: 2026-12-07
Sobe o VIGIA DE ENVIOS no n8n da casa (n8n.grupoparticipa.app.br): roda a cada 5 min, sem depender do Mac.
Dois fluxos: "[vigia] VIGIA DE ENVIOS" (cérebro em laço, cerebro.js) e "[vigia] log da Infobip" (lê uma janela do log
e devolve só a contagem, para a execução principal não carregar milhares de mensagens na memória).
Chaves: só as credenciais que já estão no n8n (SendFlow, ActiveCampaign, Infobip, Switchy, Ponte planilhas).
Uso: python3 -I sobe_vigia.py [--desligado]   (--desligado sobe sem ativar, para testar)"""
import json, os, sys, urllib.request, urllib.error
sys.dont_write_bytecode = True
D = os.path.dirname(os.path.abspath(__file__)); H = os.path.expanduser
K = open(H('~/.config/n8n/api_key')).read().strip(); N = 'https://n8n.grupoparticipa.app.br/api/v1'
def cfg(p): return open(H(p)).read().strip()
def api(m, c, b=None):
    r = urllib.request.Request(N + c, data=json.dumps(b).encode() if b is not None else None, method=m,
                               headers={'X-N8N-API-KEY': K, 'Content-Type': 'application/json'})
    try:
        with urllib.request.urlopen(r, timeout=60) as x: return json.loads(x.read() or b'{}')
    except urllib.error.HTTPError as e: print(m, c, e.code, e.read().decode()[:600]); raise

CR = {'sf': {'httpHeaderAuth': {'id': 'loyoIEZbiPm6yu0c', 'name': 'Header Auth account'}},
      'ac': {'httpHeaderAuth': {'id': '6pfcXOegya5abC1i', 'name': 'ActiveCampaign'}},
      'ib': {'httpHeaderAuth': {'id': 'i5lX6ZNnCHVFmhTb', 'name': 'Infobip'}},
      'sw': {'httpHeaderAuth': {'id': 'bx2CVtR8WT2xeclF', 'name': 'Switchy API (Api-Authorization)'}},
      'ponte': {'httpCustomAuth': {'id': 'xvWcVinCLH1kvvKn', 'name': 'Ponte planilhas'}}}
PROJ = json.load(open(os.path.join(D, '..', 'projetos.json')))
KF = {'ponte': open(H('~/.config/planilha/ponte')).read().split()[0], 'ac': cfg('~/.config/activecampaign/base_url').rstrip('/'),
      'ib': 'https://8k6q23.api-us.infobip.com',
      'ponte_drive': open(H('~/.config/planilha/ponte.bak')).read().split()[0],   # Apps Script com Drive (doc_html, pasta); mesma chave da ponte
      'remetentes': {p['infobip_remetente']: cfg('~/.config/infobip/' + p['infobip_remetente']) for p in PROJ.values() if p.get('infobip_remetente')},
      'alerta_de': cfg('~/.config/infobip/remetente_2976'), 'alerta_para': cfg('~/.config/infobip/teste_1203')}
EST = H('~/.local/share/vigia/estado.json')
SEED = json.load(open(EST)) if os.path.exists(EST) else None
if SEED: SEED.pop('fila_avisos', None)

def no(i, nome, tipo, v, p, x, y, **k):
    return {'id': f'00000000-0000-4000-9100-{i:012d}', 'name': nome, 'type': tipo if '.' in tipo else 'n8n-nodes-base.' + tipo,
            'typeVersion': v, 'position': [x, y], 'parameters': p, **k}
RESP = {'response': {'response': {'fullResponse': True, 'neverError': True, 'responseFormat': 'json'}}}
def http(i, nome, metodo, cred, x, y, corpo=False, ua=False, timeout=60000):
    tipo = 'httpCustomAuth' if cred == 'ponte' else 'httpHeaderAuth'
    p = {'method': metodo, 'url': '={{ $json.url }}', 'authentication': 'genericCredentialType', 'genericAuthType': tipo,
         'options': {'timeout': timeout, **RESP}}
    if ua: p.update(sendHeaders=True, headerParameters={'parameters': [{'name': 'User-Agent', 'value': 'Mozilla/5.0'}]})
    if corpo: p.update(sendBody=True, specifyBody='json', jsonBody='={{ JSON.stringify($json.body) }}')
    return no(i, nome, 'httpRequest', 4.2, p, x, y, credentials=CR[cred], onError='continueRegularOutput')
S = {'executionOrder': 'v1', 'timezone': 'America/Sao_Paulo', 'saveDataSuccessExecution': 'none', 'saveExecutionProgress': False,
     'saveManualExecutions': True}
def sobe(nome, nos, con, ativo=True):
    ja = {x['name']: x for x in api('GET', '/workflows?limit=250')['data']}
    corpo = {'name': nome, 'nodes': nos, 'connections': con, 'settings': S}
    if nome in ja:
        wid = ja[nome]['id']; atual = api('GET', '/workflows/' + wid)
        if atual.get('staticData'): corpo['staticData'] = atual['staticData']   # não perder o estado do vigia
        r = api('PUT', '/workflows/' + wid, corpo)
    else: r = api('POST', '/workflows', corpo)
    if ativo: api('POST', f"/workflows/{r['id']}/activate")
    print(r['id'], nome, 'ativo' if ativo else 'desligado'); return r['id']

# 1) sub-fluxo: uma janela do log da Infobip -> só a contagem
RED = """const j = $input.first().json; const bulk = $('Entrada').first().json.bulk;
if (!(j.statusCode >= 200 && j.statusCode < 300)) return [{ json: { erro: 'HTTP ' + (j.statusCode || (j.error && j.error.message) || '?') } }];
const res = (j.body && j.body.results) || []; const st = {}; let preco = 0;
for (const x of res) { if (x.bulkId !== bulk) continue; const g = (x.status || {}).groupName || '?'; st[g] = (st[g] || 0) + 1;
  preco += parseFloat((x.price || {}).pricePerMessage || 0) || 0; }
return [{ json: { n: res.length, st, preco } }];"""
s0 = no(0, 'Entrada', 'executeWorkflowTrigger', 1.1, {'inputSource': 'passthrough'}, 0, 0)
s1 = http(1, 'Log da Infobip', 'GET', 'ib', 220, 0)
s2 = no(2, 'Contagem', 'code', 2, {'mode': 'runOnceForAllItems', 'jsCode': RED}, 440, 0)
SUB = sobe('[vigia] log da Infobip', [s0, s1, s2], {'Entrada': {'main': [[{'node': s1['name'], 'type': 'main', 'index': 0}]]},
                                                     s1['name']: {'main': [[{'node': s2['name'], 'type': 'main', 'index': 0}]]}})   # o n8n só publica o principal com o sub-fluxo publicado

# 2) fluxo principal
js = open(os.path.join(D, 'cerebro.js')).read()
js = js.replace('/*CFG*/{}', json.dumps(PROJ, ensure_ascii=False)).replace('/*SEED*/null', json.dumps(SEED, ensure_ascii=False)).replace('/*K*/{}', json.dumps(KF))
ROT = ['sf', 'ac', 'ib_get', 'ib_post', 'sw', 'ponte', 'iblog', 'fim']
t = no(0, 'A cada 5 minutos', 'scheduleTrigger', 1.2, {'rule': {'interval': [{'field': 'cronExpression', 'expression': '*/5 * * * *'}]}}, 0, 300)
c = no(1, 'Cérebro do vigia', 'code', 2, {'mode': 'runOnceForAllItems', 'jsCode': js}, 240, 300)
sw = no(2, 'Para onde vai', 'switch', 3.2, {'mode': 'expression', 'numberOutputs': len(ROT),
        'output': '={{ ' + json.dumps(ROT) + '.indexOf($json.svc) < 0 ? 7 : ' + json.dumps(ROT) + '.indexOf($json.svc) }}', 'options': {}}, 480, 300)
w = no(3, 'Pausa do SendFlow', 'wait', 1.1, {'resume': 'timeInterval', 'amount': 3, 'unit': 'seconds'}, 720, 0, webhookId='a7d1c3e5-0b2f-4c6d-8e9f-1a2b3c4d5e6f')
h = [http(4, 'SendFlow', 'GET', 'sf', 960, 0, ua=True), http(5, 'ActiveCampaign', 'GET', 'ac', 720, 150),
     http(6, 'Infobip ler', 'GET', 'ib', 720, 300), http(7, 'Infobip aviso', 'POST', 'ib', 720, 450, corpo=True),
     http(8, 'Switchy', 'POST', 'sw', 720, 600, corpo=True), http(9, 'Planilha', 'POST', 'ponte', 720, 750, corpo=True, timeout=300000),
     no(10, 'Log da Infobip (sub-fluxo)', 'executeWorkflow', 1.2, {'source': 'database', 'workflowId': {'__rl': True, 'mode': 'id', 'value': SUB},
        'mode': 'once', 'options': {'waitForSubWorkflow': True}}, 720, 900, onError='continueRegularOutput')]
L = lambda n: [{'node': n, 'type': 'main', 'index': 0}]
con = {t['name']: {'main': [L(c['name'])]}, c['name']: {'main': [L(sw['name'])]},
       sw['name']: {'main': [L(w['name']), L(h[1]['name']), L(h[2]['name']), L(h[3]['name']), L(h[4]['name']), L(h[5]['name']), L(h[6]['name']), []]},
       w['name']: {'main': [L(h[0]['name'])]}}
for x in h: con[x['name']] = {'main': [L(c['name'])]}
sobe('[vigia] VIGIA DE ENVIOS', [t, c, sw, w] + h, con, ativo='--desligado' not in sys.argv)
