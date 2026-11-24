"""Pesquisa de satisfação do HT33 (24/11): cria ou atualiza os 2 fluxos do n8n (tela + respostas; planilha a cada 5 min). Sem dado de lead aqui."""
import base64, json, os, urllib.request
D = os.path.dirname(os.path.abspath(__file__))
B = 'https://n8n.grupoparticipa.app.br'; K = open(os.path.expanduser('~/.config/n8n/api_key')).read().strip()
TAB, SHEET = 'y9DgaMNMPZYbYPvM', '17rajB5gFgnsnG1prhVPCxIfQy3K1axpG-oG3HbnnkhI'
PONTE = open(os.path.expanduser('~/.config/planilha/ponte')).read().split()[0]
PATH = 'pesquisa-ht33'
html = open(f'{D}/pagina.html').read().replace('__LOGO__', 'data:image/png;base64,' + base64.b64encode(open(f'{D}/logo.png', 'rb').read()).decode()).replace('__POST__', f'{B}/webhook/{PATH}-enviar')
def hdr(ct): return {'responseHeaders': {'entries': [{'name': 'Content-Type', 'value': ct}, {'name': 'Cache-Control', 'value': 'no-store'}]}}
def nd(n, t, v, p, x, y, **k): return {'id': n.lower().replace(' ', '-'), 'name': n, 'type': 'n8n-nodes-base.' + t, 'typeVersion': v, 'parameters': p, 'position': [x, y], **k}
VAL = r"""const b = $input.first().json.body || {};
const t = (k, n) => String(b[k] ?? '').trim().slice(0, n);
const OP = ['Sim, participei dos 3 dias', 'Participei de 2 dias', 'Participei de apenas 1 dia', 'Não consegui participar'];
const ok = /^[a-z0-9]{8,40}$/.test(t('rid', 41)) && /^(10|[0-9])$/.test(t('nota', 3)) && OP.includes(t('participou', 60)) && /^\S+@\S+\.\S+$/.test(t('email', 200));
return [{ json: { ok, rid: t('rid', 40), quando: $now.setZone('America/Sao_Paulo').toFormat('dd/MM/yyyy HH:mm:ss'), nota: Number(t('nota', 2)), faltou: t('faltou', 2000), participou: t('participou', 60), aprendizado: t('aprendizado', 2000), duvida: t('duvida', 2000), email: t('email', 200).toLowerCase(), canal: t('canal', 20) } }];"""
COLS = ['rid', 'quando', 'nota', 'faltou', 'participou', 'aprendizado', 'duvida', 'email', 'canal']
tid = {'__rl': True, 'mode': 'id', 'value': TAB}
jr = lambda b, c: {'respondWith': 'text', 'responseBody': b, 'options': {'responseCode': c, 'responseHeaders': {'entries': [{'name': 'Content-Type', 'value': 'application/json; charset=utf-8'}, {'name': 'Access-Control-Allow-Origin', 'value': '*'}]}}}
tela = {'name': '[HT33] PESQUISA NPS · tela e respostas', 'settings': {'executionOrder': 'v1', 'timezone': 'America/Sao_Paulo', 'saveDataSuccessExecution': 'none'}, 'nodes': [
  nd('Abrir pesquisa', 'webhook', 2.1, {'httpMethod': 'GET', 'path': PATH, 'responseMode': 'responseNode', 'options': {}}, 0, 0, webhookId='ht33-pesq-tela'),
  nd('Tela', 'respondToWebhook', 1.4, {'respondWith': 'text', 'responseBody': html, 'options': hdr('text/html; charset=utf-8')}, 220, 0),
  nd('Receber resposta', 'webhook', 2.1, {'httpMethod': 'POST', 'path': PATH + '-enviar', 'responseMode': 'responseNode', 'options': {}}, 0, 220, webhookId='ht33-pesq-enviar'),
  nd('Conferir', 'code', 2, {'mode': 'runOnceForAllItems', 'jsCode': VAL}, 220, 220),
  nd('Valida', 'if', 2.2, {'conditions': {'options': {'caseSensitive': True, 'leftValue': '', 'typeValidation': 'strict', 'version': 2}, 'combinator': 'and', 'conditions': [{'id': 'a', 'leftValue': '={{ $json.ok }}', 'rightValue': '', 'operator': {'type': 'boolean', 'operation': 'true', 'singleValue': True}}]}, 'options': {}}, 440, 220),
  nd('Guardar', 'dataTable', 1.1, {'resource': 'row', 'operation': 'upsert', 'dataTableId': tid, 'matchType': 'allConditions', 'filters': {'conditions': [{'keyName': 'rid', 'condition': 'eq', 'keyValue': '={{ $json.rid }}'}]}, 'columns': {'mappingMode': 'defineBelow', 'value': {c: '={{ $json.%s }}' % c for c in COLS}, 'matchingColumns': [], 'schema': []}, 'options': {}}, 660, 160),
  nd('Recebida', 'respondToWebhook', 1.4, jr('{"ok":true}', 200), 880, 160),
  nd('Recusada', 'respondToWebhook', 1.4, jr('{"ok":false}', 400), 660, 320)],
 'connections': {'Abrir pesquisa': {'main': [[{'node': 'Tela', 'type': 'main', 'index': 0}]]}, 'Receber resposta': {'main': [[{'node': 'Conferir', 'type': 'main', 'index': 0}]]}, 'Conferir': {'main': [[{'node': 'Valida', 'type': 'main', 'index': 0}]]}, 'Valida': {'main': [[{'node': 'Guardar', 'type': 'main', 'index': 0}], [{'node': 'Recusada', 'type': 'main', 'index': 0}]]}, 'Guardar': {'main': [[{'node': 'Recebida', 'type': 'main', 'index': 0}]]}}}
MONTA = r"""const CL = n => n >= 9 ? 'Promotor' : n >= 7 ? 'Neutro' : 'Detrator';
const seg = s => /^[=+\-@]/.test(s) ? "'" + s : s;
const r = $input.all().map(i => i.json).filter(j => j.rid).sort((a, b) => a.id - b.id).map(j => [j.quando, j.nota, seg(j.faltou || ''), j.participou, seg(j.aprendizado || ''), seg(j.duvida || ''), j.email, j.canal || '', CL(Number(j.nota))]);
const tot = Math.max(r.length + 20, 60); while (r.length < tot) r.push(['', '', '', '', '', '', '', '', '']);
return [{ json: { op: 'gravar', id: '%s', intervalo: 'Respostas!A2:I' + (tot + 1), valores: r } }];""" % SHEET
plan = {'name': '[HT33] PESQUISA NPS · planilha', 'settings': {'executionOrder': 'v1', 'timezone': 'America/Sao_Paulo', 'saveDataSuccessExecution': 'none'}, 'nodes': [
  nd('A cada 5 minutos', 'scheduleTrigger', 1.2, {'rule': {'interval': [{'field': 'cronExpression', 'expression': '3-59/5 * * * *'}]}}, 0, 0),
  nd('Respostas', 'dataTable', 1.1, {'resource': 'row', 'operation': 'get', 'dataTableId': tid, 'returnAll': True}, 220, 0, alwaysOutputData=True),
  nd('Montar', 'code', 2, {'mode': 'runOnceForAllItems', 'jsCode': MONTA}, 440, 0),
  nd('Gravar', 'httpRequest', 4.2, {'method': 'POST', 'url': PONTE, 'authentication': 'genericCredentialType', 'genericAuthType': 'httpCustomAuth', 'sendBody': True, 'specifyBody': 'json', 'jsonBody': '={{ JSON.stringify($json) }}', 'options': {'timeout': 120000}}, 660, 0, credentials={'httpCustomAuth': {'id': 'xvWcVinCLH1kvvKn', 'name': 'Ponte planilhas'}}, retryOnFail=True, maxTries=2, waitBetweenTries=5000)],
 'connections': {'A cada 5 minutos': {'main': [[{'node': 'Respostas', 'type': 'main', 'index': 0}]]}, 'Respostas': {'main': [[{'node': 'Montar', 'type': 'main', 'index': 0}]]}, 'Montar': {'main': [[{'node': 'Gravar', 'type': 'main', 'index': 0}]]}}}
def api(m, p, b=None):
    r = urllib.request.Request(B + '/api/v1' + p, method=m, data=json.dumps(b).encode() if b is not None else None, headers={'X-N8N-API-KEY': K, 'Content-Type': 'application/json'})
    return json.load(urllib.request.urlopen(r, timeout=90))
todos = {w['name']: w['id'] for w in api('GET', '/workflows?limit=250')['data']}
for w in (tela, plan):
    i = todos.get(w['name'])
    if i: api('PUT', f'/workflows/{i}', w)
    else: i = api('POST', '/workflows', w)['id']
    print(w['name'], i, api('POST', f'/workflows/{i}/activate')['active'])
