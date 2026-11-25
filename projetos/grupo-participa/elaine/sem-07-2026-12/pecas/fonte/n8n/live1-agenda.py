"""Live 1: envio da API pelo n8n (servidor), sem depender do Mac. Lista refeita na hora (Leads, menos quem saiu e quem já recebeu). 18h25/19h25 teste no 1203; 18h30/19h30 inscritos.
Pausar: desativar o fluxo. Uso: python3 -I live1-agenda.py --sobe HH:MM (ensaio no 1203 nesse horário) | --pausa | --estado"""
import json, os, sys, urllib.request
K = open(os.path.expanduser('~/.config/n8n/api_key')).read().strip(); N = 'https://n8n.grupoparticipa.app.br/api/v1'; NOME = '[sem-07-2026-12] LIVE 1 · API agendada (18h30 e 19h30)'
def api(m, c, b=None): return json.loads(urllib.request.urlopen(urllib.request.Request(N + c, data=json.dumps(b).encode() if b is not None else None, method=m, headers={'X-N8N-API-KEY': K, 'Content-Type': 'application/json'}), timeout=90).read() or b'null')
def acha():
    c = ''
    while True:
        d = api('GET', '/workflows?limit=250' + (f'&cursor={c}' if c else ''))
        for w in d['data']:
            if w['name'] == NOME: return w['id']
        c = d.get('nextCursor')
        if not c: return None
if '--pausa' in sys.argv: i = acha(); print(api('POST', f'/workflows/{i}/deactivate')['active']); sys.exit()
if '--estado' in sys.argv:
    i = acha(); print(i, 'ativo' if api('GET', f'/workflows/{i}')['active'] else 'DESLIGADO')
    for e in api('GET', f'/executions?workflowId={i}&limit=6')['data']: print(e['id'], e['status'], e['startedAt'])
    sys.exit()
ens = sys.argv[sys.argv.index('--sobe') + 1]; eh, em = ens.split(':')
G = 'https://gist.githubusercontent.com/marcospaulo-vss/3312c56862fb4a2408f438a48d522eb0/raw/'
PLANO = {ens: ['api-16', 'teste'], '18:25': ['api-16', 'teste'], '18:30': ['api-16', 'envio'], '19:25': ['api-17', 'teste'], '19:30': ['api-17', 'envio']}
PE = {'api-16': ['sem_07_2026_12_live1_1hora_u1', G + 'sem_07_live1_1hora.jpg', 'falta-pouco-ap'], 'api-17': ['sem_07_2026_12_live1_comecou_u1', G + 'sem_07_live1_comecou_v2.jpg', 'ja-comecou-ap']}
C1 = f"""const d = new Date(Date.now() - 3 * 3600e3).toISOString(); if (d.slice(0, 10) !== '2026-11-25') return [];
const m = (h) => Number(h.slice(0, 2)) * 60 + Number(h.slice(3, 5)), agora = m(d.slice(11, 16)); const P = {json.dumps(PLANO)};
const h = Object.keys(P).find(k => agora >= m(k) && agora - m(k) <= 4); if (!h) return [];
return [{{ json: {{ cod: P[h][0], modo: P[h][1], bulk: (P[h][1] === 'envio' ? '' : 'teste-') + 'sem-07-2026-12-' + P[h][0] + (P[h][1] === 'envio' ? '' : '-n8n-' + h.replace(':', '')) }} }}];"""
C2 = f"""const PE = {json.dumps(PE)}, TESTE = '5521967011203', p = $('O que sai agora').first().json; const L = $('Leads').first().json; if (!L.ok) throw new Error('planilha não leu');
const norm = (t) => {{ t = String(t ?? '').replace(/\\D/g, '').replace(/^0+/, ''); if (t.length === 10 || t.length === 11) t = '55' + t; if (t.length === 12 && t.startsWith('55') && '6789'.includes(t[4])) t = t.slice(0, 4) + '9' + t.slice(4); return t.length === 13 && t.startsWith('55') && t[4] === '9' ? t : ''; }};
const log = $('Já saiu algo?').first().json.results; if (!Array.isArray(log)) throw new Error('log da Infobip não leu');
if (p.modo === 'envio' && log.some(r => norm(r.destination || r.to) !== TESTE)) throw new Error('este disparo já saiu: não repete');
const sai = new Set($('Sairam').all().map(i => norm(i.json.telefone)).filter(Boolean)); const alvo = [];
for (const v of L.r) {{ const t = norm(v[3]); if (!t || t === TESTE || sai.has(t) || alvo.includes(t) || /^teste/i.test(String(v[1] || ''))) continue; alvo.push(t); }}
if (p.modo === 'envio' && (alvo.length < 30 || alvo.length > 400)) throw new Error('lista fora do esperado: ' + alvo.length);
const [tpl, img, slug] = PE[p.cod]; const msg = (t) => ({{ from: '5521999871864', to: t, callbackData: p.bulk, notifyUrl: 'https://n8n.grupoparticipa.app.br/webhook/sem-07-entregas-7d04e6b9f218', notifyContentType: 'application/json', content: {{ templateName: tpl, language: 'pt_BR', templateData: {{ body: {{ placeholders: [] }}, header: {{ type: 'IMAGE', mediaUrl: img }}, buttons: [{{ type: 'URL', parameter: slug }}, {{ type: 'QUICK_REPLY', parameter: 'SEM07_SAIR' }}] }} }} }});
return [{{ json: {{ lista: alvo.length, modo: p.modo, corpo: JSON.stringify({{ bulkId: p.bulk, messages: (p.modo === 'envio' ? alvo.concat(TESTE) : [TESTE]).map(msg) }}) }} }}];"""
IB = {'httpHeaderAuth': {'id': 'i5lX6ZNnCHVFmhTb', 'name': 'Infobip'}}; n = []
def no(nome, tipo, v, p, **k): n.append({'id': f'00000000-0000-4000-8000-{len(n)+1:012d}', 'name': nome, 'type': 'n8n-nodes-base.' + tipo, 'typeVersion': v, 'position': [len(n) * 220, 0], 'parameters': p, **k})
no('Horários', 'scheduleTrigger', 1.2, {'rule': {'interval': [{'field': 'cronExpression', 'expression': e} for e in (f'{int(em)} {int(eh)} 25 11 *', '25,30 18 25 11 *', '25,30 19 25 11 *')]}})
no('O que sai agora', 'code', 2, {'mode': 'runOnceForAllItems', 'jsCode': C1})
no('Leads', 'httpRequest', 4.2, {'method': 'POST', 'url': 'https://script.google.com/macros/s/AKfycbzg5h9n3afi772bxo19MNLUJv1dOJOniANFwvuwRegx-5M3sOaCIp1UIrtkxpllP-Qc/exec', 'authentication': 'genericCredentialType', 'genericAuthType': 'httpCustomAuth', 'sendBody': True, 'specifyBody': 'json', 'jsonBody': '{"op": "ler", "id": "1KV_yHcwpNgvRlCgPFVcIy6TDxj0YBCSOX0_Isq-nDAQ", "intervalo": "\'Leads\'!A2:L"}', 'options': {'timeout': 60000}}, credentials={'httpCustomAuth': {'id': 'xvWcVinCLH1kvvKn', 'name': 'Ponte planilhas'}}, retryOnFail=True, maxTries=4, waitBetweenTries=4000, executeOnce=True)
no('Sairam', 'dataTable', 1.1, {'resource': 'row', 'operation': 'get', 'dataTableId': {'__rl': True, 'mode': 'id', 'value': '932K3I6K72cv8HFO'}, 'returnAll': True}, executeOnce=True, alwaysOutputData=True)
no('Já saiu algo?', 'httpRequest', 4.2, {'url': "=https://8k6q23.api-us.infobip.com/whatsapp/2/logs?limit=1000&bulkId={{ $('O que sai agora').first().json.bulk }}", 'authentication': 'genericCredentialType', 'genericAuthType': 'httpHeaderAuth', 'options': {'timeout': 30000}}, credentials=IB, retryOnFail=True, maxTries=3, waitBetweenTries=3000, executeOnce=True)
no('Montar', 'code', 2, {'mode': 'runOnceForAllItems', 'jsCode': C2})
no('Enviar (1864)', 'httpRequest', 4.4, {'method': 'POST', 'url': 'https://8k6q23.api-us.infobip.com/whatsapp/1/message/template', 'authentication': 'genericCredentialType', 'genericAuthType': 'httpHeaderAuth', 'sendBody': True, 'contentType': 'json', 'specifyBody': 'json', 'jsonBody': '={{ $json.corpo }}', 'options': {'timeout': 60000}}, credentials=IB)
con = {a['name']: {'main': [[{'node': b['name'], 'type': 'main', 'index': 0}]]} for a, b in zip(n, n[1:])}
bd = {'name': NOME, 'nodes': n, 'connections': con, 'settings': {'executionOrder': 'v1', 'timezone': 'America/Sao_Paulo'}}
i = acha(); r = api('PUT', f'/workflows/{i}', bd) if i else api('POST', '/workflows', bd); i = r['id']
print(i, 'ativo', api('POST', f'/workflows/{i}/activate')['active'])
