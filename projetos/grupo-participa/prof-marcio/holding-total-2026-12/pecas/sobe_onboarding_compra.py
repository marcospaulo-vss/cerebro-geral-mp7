"""tipo: script · atualizado: 2026-11-30
Onboarding dos compradores do HT34 no n8n (ordem do Marcos Paulo, 30/11: "ativa o fluxo de onboarding").
1) [holding-total-2026-12] ONBOARDING · COMPRADOR → VÍDEO · Infobip 7946
   Gatilhos: a cada 5 min e o webhook da automação de compra do AC (WEBHOOK abaixo).
   Lê a aba Vendas Aprovadas da planilha de vendas do HT34 (Victor, só leitura) e manda o template do vídeo (u2) a quem comprou
   desde 22/11 e ainda não recebeu. Só quem está na planilha recebe: a lista 403 do AC também tem quem não comprou (25 entradas, 2 compradores, 30/11).
   Nada sai antes de LIBERADO nem fora das 7h às 22h. Webhook com ?teste=1203 manda só para o 1203.
2) [holding-total-2026-12] ONBOARDING · BOTÕES · Infobip 7946: botão "Já fiz o meu acesso" (HT34ONB_JA_FIZ) → link do grupo dos compradores.
   O roteador de botões do 7946 (UqwFBJ6egNldPnZy) ganha a rota HT34ONB_.
Remetente e número de teste vêm de ~/.config/infobip; dado de lead fica só no n8n (tabelas ht34_onb_*).
Uso: python3 -I sobe_onboarding_compra.py [--liberado 2026-11-30T11:20]   (sem --liberado, ninguém da base recebe)"""
import json, os, sys, urllib.request, urllib.error
sys.dont_write_bytecode = True; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
os.environ.setdefault('INFOBIP_BASE_URL', 'x'); os.environ.setdefault('INFOBIP_API_KEY', 'x')
import cria_tpl_onboarding as T
K = open(os.path.expanduser('~/.config/n8n/api_key')).read().strip(); N = 'https://n8n.grupoparticipa.app.br/api/v1'
TESTE = open(os.path.expanduser('~/.config/infobip/teste_1203')).read().strip()
VENDAS = '1vjkQGRzd2o4sbI2uvaS973Y6-wc495IrGpBOeQVvjc0'
ENV, CLI, SAIDA = 'pYB3CP5J6osJGZFp', 'C8TQVlPh8tpJI6Zt', 'IsQgSbBH4zHPcRUp'
IB = {'httpHeaderAuth': {'id': 'i5lX6ZNnCHVFmhTb', 'name': 'Infobip'}}; PONTE = {'httpCustomAuth': {'id': 'xvWcVinCLH1kvvKn', 'name': 'Ponte planilhas'}}
GAS = 'https://script.google.com/macros/s/AKfycbzg5h9n3afi772bxo19MNLUJv1dOJOniANFwvuwRegx-5M3sOaCIp1UIrtkxpllP-Qc/exec'
P_COMPRA, P_BOT = 'ht34-onb-compra-4c9e1b7a52', 'ht34-onb-botoes-8d2f6a13c0'
WEBHOOK = 'https://n8n.grupoparticipa.app.br/webhook/' + P_COMPRA
F1, F2 = '[holding-total-2026-12] ONBOARDING · COMPRADOR → VÍDEO · Infobip 7946', '[holding-total-2026-12] ONBOARDING · BOTÕES · Infobip 7946'
LIB = sys.argv[sys.argv.index('--liberado') + 1] if '--liberado' in sys.argv else '2099-01-01T00:00'

def api(m, c, b=None):
    r = urllib.request.Request(N + c, data=json.dumps(b).encode() if b is not None else None, method=m, headers={'X-N8N-API-KEY': K, 'Content-Type': 'application/json'})
    try:
        with urllib.request.urlopen(r, timeout=60) as x:
            t = x.read(); return json.loads(t) if t else {}
    except urllib.error.HTTPError as e: print(m, c, e.code, e.read().decode()[:500]); raise

def no(i, nome, tipo, v, p, y=0, **k): return {'id': f'00000000-0000-4000-9344-{i:012d}' if y == 0 else f'00000000-0000-4000-9345-{i:012d}', 'name': nome, 'type': 'n8n-nodes-base.' + tipo, 'typeVersion': v, 'position': [220 * i, y], 'parameters': p, **k}
def tab(i, nome, tid): return no(i, nome, 'dataTable', 1.1, {'resource': 'row', 'operation': 'get', 'dataTableId': {'__rl': True, 'mode': 'id', 'value': tid}, 'returnAll': True}, alwaysOutputData=True, executeOnce=True)
def sch(cols): return [{'id': k, 'displayName': k, 'required': False, 'defaultMatch': False, 'display': True, 'type': 'string', 'canBeUsedToMatch': True} for k in cols]
def ins(i, nome, tid, val): return no(i, nome, 'dataTable', 1.1, {'resource': 'row', 'operation': 'insert', 'dataTableId': {'__rl': True, 'mode': 'id', 'value': tid},
    'columns': {'mappingMode': 'defineBelow', 'value': val, 'matchingColumns': [], 'schema': sch(val)}, 'options': {}})

QUEM = r"""
// Quem recebe o vídeo agora. Só compradores da planilha de vendas do HT34 (desde 22/11), uma vez por pessoa.
const LIBERADO = Date.parse('%(lib)s:00-03:00'), TESTE = '%(teste)s';
const norm = (t) => { t = String(t ?? '').replace(/\D/g, '').replace(/^0+/, ''); if (t.length === 10 || t.length === 11) t = '55' + t;
  if (t.length === 12 && t.startsWith('55') && '6789'.includes(t[4])) t = t.slice(0, 4) + '9' + t.slice(4);
  return t.length === 13 && t.startsWith('55') && t[4] === '9' ? t : null; };
const nome1 = (s) => { const p = String(s || '').trim().split(/\s+/)[0] || ''; return p ? p[0].toUpperCase() + p.slice(1).toLowerCase() : 'participante'; };
const wh = $('Compra no AC').isExecuted ? $('Compra no AC').first().json : null;
if (wh && String((wh.query || {}).teste || '') === '1203') return [{ json: { telefone: TESTE, nome: 'Marcos Paulo', chave: 'teste-' + Date.now(), origem: 'teste 1203' } }];
const br = new Date(Date.now() - 3 * 3600e3), h = br.getUTCHours();
if (Date.now() < LIBERADO || h < 7 || h >= 22) return [];
const v = $('Vendas do HT34').first().json; if (!v.ok) throw new Error('planilha de vendas: ' + JSON.stringify(v).slice(0, 200));
const ja = new Set(), sai = new Set();
for (const x of $('Já enviados').all()) { if (x.json.chave) ja.add(x.json.chave); if (x.json.telefone) ja.add(x.json.telefone); }
for (const x of $('Pediram para sair').all()) if (x.json.telefone) sai.add(norm(x.json.telefone));
const out = [];
for (const r of v.r || []) {
  const m = String(r[0] || '').match(/^(\d{2})\/(\d{2})\/(\d{4})/); if (!m || (m[3] + m[2] + m[1]) < '20261122') continue;
  if (String(r[17] || '').toUpperCase() !== 'APPROVED') continue;
  const tel = norm(r[5]) || norm(String(r[4] || '') + String(r[5] || '')); if (!tel) continue;
  const chave = String(r[3] || '').trim().toLowerCase() || tel;
  if (ja.has(chave) || ja.has(tel) || sai.has(tel)) continue;
  ja.add(chave); ja.add(tel);
  out.push({ json: { telefone: tel, nome: nome1(r[1]), chave, origem: wh ? 'webhook AC' : 'planilha' } });
}
return out.slice(0, 20);
"""
CORPO = ("={{ JSON.stringify({ bulkId: 'ht34-onb-' + $now.setZone('America/Sao_Paulo').toFormat('yyyyMMdd'), messages: [{ from: '%s', to: $json.telefone, "
         "callbackData: 'holding-total-2026-12|onb_video_u2', content: { templateName: '%s', language: 'pt_BR', templateData: { body: { placeholders: [$json.nome] }, "
         "header: { type: 'VIDEO', mediaUrl: '%s' }, buttons: [{ type: 'QUICK_REPLY', parameter: 'HT34ONB_JA_FIZ' }] } } }] }) }}") % (T.FROM, T.NOME, T.VIDEO)
t0 = no(0, 'A cada 5 minutos', 'scheduleTrigger', 1.2, {'rule': {'interval': [{'field': 'cronExpression', 'expression': '*/5 * * * *'}]}})
w0 = no(0, 'Compra no AC', 'webhook', 2, {'httpMethod': 'POST', 'path': P_COMPRA, 'responseMode': 'onReceived', 'options': {}}, y=200, webhookId='9a4c3e61-0b7d-4f2a-8c11-5d2e7f1a9b34')
v1 = no(1, 'Vendas do HT34', 'httpRequest', 4.2, {'method': 'POST', 'url': GAS, 'authentication': 'genericCredentialType', 'genericAuthType': 'httpCustomAuth', 'sendBody': True, 'specifyBody': 'json',
        'jsonBody': json.dumps({'op': 'ler', 'id': VENDAS, 'intervalo': "'Vendas Aprovadas'!A2:AH2000"}), 'options': {'timeout': 280000}}, credentials=PONTE, executeOnce=True, retryOnFail=True)
e2, s3 = tab(2, 'Já enviados', ENV), tab(3, 'Pediram para sair', SAIDA)
q4 = no(4, 'Quem recebe agora', 'code', 2, {'mode': 'runOnceForAllItems', 'jsCode': QUEM % {'lib': LIB, 'teste': TESTE}})
m5 = no(5, 'Vídeo do onboarding (u2)', 'httpRequest', 4.2, {'method': 'POST', 'url': 'https://8k6q23.api-us.infobip.com/whatsapp/1/message/template', 'authentication': 'genericCredentialType',
        'genericAuthType': 'httpHeaderAuth', 'sendBody': True, 'contentType': 'json', 'specifyBody': 'json', 'jsonBody': CORPO,
        'options': {'timeout': 15000, 'batching': {'batch': {'batchSize': 1, 'batchInterval': 1500}}, 'response': {'response': {'neverError': True, 'fullResponse': True}}}}, credentials=IB)
g6 = ins(6, 'Marcar como enviado', ENV, {'chave': "={{ $('Quem recebe agora').item.json.chave }}", 'telefone': "={{ $('Quem recebe agora').item.json.telefone }}",
        'quando': "={{ $now.setZone('America/Sao_Paulo').toFormat('yyyy-MM-dd HH:mm') }}", 'origem': "={{ $('Quem recebe agora').item.json.origem }}",
        'messageId': "={{ (($json.body || {}).messages || [{}])[0].messageId || '' }}", 'status': "={{ $json.statusCode == 200 ? 'aceito' : 'erro ' + $json.statusCode }}"})
n1 = [t0, w0, v1, e2, s3, q4, m5, g6]
lig = lambda b: {'node': b, 'type': 'main', 'index': 0}
c1 = {'A cada 5 minutos': {'main': [[lig('Vendas do HT34')]]}, 'Compra no AC': {'main': [[lig('Vendas do HT34')]]}}
for a, b in zip(n1[2:], n1[3:]): c1[a['name']] = {'main': [[lig(b['name'])]]}

BOT = r"""
// Botão do onboarding do HT34. Só HT34ONB_ (o roteador do 7946 já filtra).
const r = ((($input.first().json.body || {}).results) || [])[0] || {};
const p = String((r.message || {}).payload || (r.message || {}).id || '');
return [{ json: { telefone: String(r.from || ''), botao: p, jaFiz: p.startsWith('HT34ONB_JA_FIZ') } }];
"""
b0 = no(0, 'Clique no WhatsApp (Infobip)', 'webhook', 2, {'httpMethod': 'POST', 'path': P_BOT, 'responseMode': 'onReceived', 'options': {}}, webhookId='5e2b7d90-3c1a-4e8b-9f20-6a1d3c8e2f47')
b1 = no(1, 'Ler clique', 'code', 2, {'mode': 'runOnceForAllItems', 'jsCode': BOT})
b2 = ins(2, 'Registrar clique', CLI, {'telefone': "={{ $json.telefone }}", 'botao': "={{ $json.botao }}", 'quando': "={{ $now.setZone('America/Sao_Paulo').toFormat('yyyy-MM-dd HH:mm') }}"})
b3 = no(3, 'Tocou em Já fiz?', 'filter', 2, {'conditions': {'options': {'caseSensitive': True, 'typeValidation': 'loose', 'version': 2}, 'combinator': 'and',
        'conditions': [{'id': 'jafiz', 'leftValue': "={{ $('Ler clique').item.json.jaFiz }}", 'rightValue': True, 'operator': {'type': 'boolean', 'operation': 'true', 'singleValue': True}}]}, 'options': {}})
b4 = no(4, 'Link do grupo dos compradores', 'httpRequest', 4.2, {'method': 'POST', 'url': 'https://8k6q23.api-us.infobip.com/whatsapp/1/message/text', 'authentication': 'genericCredentialType',
        'genericAuthType': 'httpHeaderAuth', 'sendBody': True, 'contentType': 'json', 'specifyBody': 'json',
        'jsonBody': "={{ JSON.stringify({ from: '%s', to: $('Ler clique').item.json.telefone, callbackData: 'holding-total-2026-12|onb_ja_fiz', content: { text: %s } }) }}" % (T.FROM, json.dumps(T.RESPOSTA_JA_FIZ)),
        'options': {'timeout': 15000}}, credentials=IB)
n2 = [b0, b1, b2, b3, b4]
c2 = {a['name']: {'main': [[lig(b['name'])]]} for a, b in zip(n2, n2[1:])}

S = {'executionOrder': 'v1', 'timezone': 'America/Sao_Paulo'}
ja = {x['name']: x['id'] for x in api('GET', '/workflows?limit=250')['data']}
for nome, nos, con in [(F1, n1, c1), (F2, n2, c2)]:
    bd = {'name': nome, 'nodes': nos, 'connections': con, 'settings': S}
    r = api('PUT', '/workflows/' + ja[nome], bd) if nome in ja else api('POST', '/workflows', bd)
    api('POST', f"/workflows/{r['id']}/activate"); print('ativo', r['id'], nome)

# rota HT34ONB_ no roteador de botões do 7946
R = api('GET', '/workflows/UqwFBJ6egNldPnZy'); mud = False
for n in R['nodes']:
    if n['type'].endswith('.code') and 'HT34ONB_' not in n['parameters']['jsCode']:
        n['parameters']['jsCode'] = n['parameters']['jsCode'].replace("  { prefixo: 'ISCA_'", "  { prefixo: 'HT34ONB_', url: 'https://n8n.grupoparticipa.app.br/webhook/%s' }, // 30/11: onboarding dos compradores do HT34\n  { prefixo: 'ISCA_'" % P_BOT); mud = True
if mud:
    api('PUT', '/workflows/UqwFBJ6egNldPnZy', {'name': R['name'], 'nodes': R['nodes'], 'connections': R['connections'], 'settings': {k: v for k, v in R['settings'].items() if k in ('executionOrder', 'timezone', 'saveDataSuccessExecution', 'saveExecutionProgress', 'callerPolicy', 'errorWorkflow')}})
    api('POST', '/workflows/UqwFBJ6egNldPnZy/activate'); print('roteador com a rota HT34ONB_')
print('liberado a partir de', LIB, '| webhook do AC:', WEBHOOK)
