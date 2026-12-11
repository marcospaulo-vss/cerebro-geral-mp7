"""tipo: script · atualizado: 2026-12-07
Recuperação e pós-compra do HT34 por API (ordem do Marcos Paulo, 02/12): a automação do ActiveCampaign chama o webhook
(passo "Webhook" no início dela) e o n8n manda o template no 7946. Não consulta planilha: quem entra na automação recebe.
Fluxos:
1) [holding-total-2026-12] RECUPERAÇÃO E PÓS-COMPRA · AC → API · Infobip 7946
   Um webhook por automação (WEBHOOKS abaixo). Espera o tempo do evento, segura fora das 8h às 21h até as 8h,
   manda uma vez por pessoa por evento (tabela ht34_rec_enviados) e pula quem pediu para sair (ht33_saida).
   Nada sai antes de LIBERADO. ?teste=1203 no webhook manda só para o 1203, na hora.
2) [holding-total-2026-12] RECUPERAÇÃO · BOTÃO SAIR · Infobip 7946: HT34REC_SAIR grava em ht33_saida. Rota HT34REC_ no roteador do 7946.
Remetente e número de teste vêm de ~/.config/infobip; dado de lead fica só no n8n.
Uso: python3 -I sobe_recuperacao.py [--liberado 2026-12-02T15:00]   (sem --liberado, ninguém da base recebe)"""
import json, os, sys, urllib.request, urllib.error
sys.dont_write_bytecode = True
K = open(os.path.expanduser('~/.config/n8n/api_key')).read().strip(); N = 'https://n8n.grupoparticipa.app.br/api/v1'
D = os.path.expanduser('~/.config/infobip/'); FROM = open(D + 'remetente_7946').read().strip(); TESTE = open(D + 'teste_1203').read().strip()
IB = {'httpHeaderAuth': {'id': 'i5lX6ZNnCHVFmhTb', 'name': 'Infobip'}}
SAIDA = 'IsQgSbBH4zHPcRUp'
LIB = sys.argv[sys.argv.index('--liberado') + 1] if '--liberado' in sys.argv else '2026-12-07T15:29'  # no ar desde 07/12 15h29 (ordem dele)
BASE = 'https://n8n.grupoparticipa.app.br/webhook/'
# evento: (código, template, minutos de espera, automação do AC, caminho do webhook)
EV = {
    'carrinho':   ('api-rec-01', 'ht34_rec_carrinho_u3',     20,   305, 'ht34-rec-carrinho-7c2e19'),
    'aguardando': ('api-rec-02', 'ht34_rec_aguardando_u1',   10,   306, 'ht34-rec-aguardando-4b8d63'),
    'pix':        ('api-rec-03', 'ht34_rec_pix_expirado_u2', 0,    566, 'ht34-rec-pix-expirado-9a1f05'),
    'cartao':     ('api-rec-04', 'ht34_rec_cartao_u1',       0,    567, 'ht34-rec-cartao-3e6b72'),
    'cancelada':  ('api-rec-05', 'ht34_rec_cancelada_u2',    30,   304, 'ht34-rec-cancelada-5d0c84'),
    'checkin':    ('api-pos-01', 'ht34_pos_checkin_u1',      1440, 655, 'ht34-pos-checkin-2f9a31'),
}
# 07/12: versão com imagem (_img1) entra no lugar só se a Meta aprovou em UTILIDADE; senão segue a de texto. Rodar de novo depois da aprovação.
URLS = dict(l.split() for l in open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'fonte', 'rec', 'urls.txt')) if l.strip())
IMG_DE = {'carrinho': 'carrinho', 'aguardando': 'aguardando', 'pix': 'pix', 'cartao': 'cartao', 'cancelada': 'cancelada', 'checkin': 'checkin'}
_r = urllib.request.Request('https://8k6q23.api-us.infobip.com/whatsapp/2/senders/%s/templates' % FROM, headers={'Authorization': 'App ' + open(D + 'api_key').read().strip(), 'Accept': 'application/json'})
TPLS = {t['name']: t for t in json.loads(urllib.request.urlopen(_r, timeout=60).read())['templates']}
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from links_recuperacao import LINKS   # 07/12: _img2 = imagem + botão pelo Switchy (clique medido); preferida sobre a _img1
IMAGEM, BOTAO = {}, {}
ok = lambda t: t.get('status') == 'APPROVED' and t.get('category') == 'UTILITY'
for e, v in list(EV.items()):
    raiz = v[1].rsplit('_', 1)[0]; t3, t2, t1 = TPLS.get(raiz + '_img3', {}), TPLS.get(raiz + '_img2', {}), TPLS.get(raiz + '_img1', {})
    if ok(t3): EV[e] = (v[0], raiz + '_img3') + v[2:]; IMAGEM[e] = URLS[IMG_DE[e]]; BOTAO[e] = LINKS[e][1]
    elif ok(t2): EV[e] = (v[0], raiz + '_img2') + v[2:]; IMAGEM[e] = URLS[IMG_DE[e]]; BOTAO[e] = LINKS[e][1]
    elif ok(t1): EV[e] = (v[0], raiz + '_img1') + v[2:]; IMAGEM[e] = URLS[IMG_DE[e]]
    print(f'{e:11} {EV[e][1]:30}', 'imagem + clique medido' if e in BOTAO else 'imagem' if e in IMAGEM else 'só texto',
          f'(img2 {t2.get("status", "-")} {t2.get("category", "")}, img1 {t1.get("status", "-")} {t1.get("category", "")})')
WEBHOOKS = {e: BASE + v[4] for e, v in EV.items()}
P_BOT = 'ht34-rec-botoes-6e3a90'
F1, F2 = '[holding-total-2026-12] RECUPERAÇÃO E PÓS-COMPRA · AC → API · Infobip 7946', '[holding-total-2026-12] RECUPERAÇÃO · BOTÃO SAIR · Infobip 7946'
T_ENV = 'ht34_rec_enviados'

def api(m, c, b=None):
    r = urllib.request.Request(N + c, data=json.dumps(b).encode() if b is not None else None, method=m, headers={'X-N8N-API-KEY': K, 'Content-Type': 'application/json'})
    try:
        with urllib.request.urlopen(r, timeout=60) as x:
            t = x.read(); return json.loads(t) if t else {}
    except urllib.error.HTTPError as e: print(m, c, e.code, e.read().decode()[:500]); raise

def tabela(nome, cols):
    for t in api('GET', '/data-tables?limit=250')['data']:
        if t['name'] == nome: return t['id']
    return api('POST', '/data-tables', {'name': nome, 'columns': [{'name': c, 'type': 'string'} for c in cols]})['id']

ENV = tabela(T_ENV, ['chave', 'evento', 'codigo', 'telefone', 'quando', 'messageId', 'status'])

def no(i, nome, tipo, v, p, y=0, **k): return {'id': f'00000000-0000-4000-9346-{i:06d}{y:06d}', 'name': nome, 'type': 'n8n-nodes-base.' + tipo, 'typeVersion': v, 'position': [240 * i, y], 'parameters': p, **k}
def tab(i, nome, tid): return no(i, nome, 'dataTable', 1.1, {'resource': 'row', 'operation': 'get', 'dataTableId': {'__rl': True, 'mode': 'id', 'value': tid}, 'returnAll': True}, alwaysOutputData=True, executeOnce=True)
def sch(cols): return [{'id': k, 'displayName': k, 'required': False, 'defaultMatch': False, 'display': True, 'type': 'string', 'canBeUsedToMatch': True} for k in cols]
def ins(i, nome, tid, val, y=0): return no(i, nome, 'dataTable', 1.1, {'resource': 'row', 'operation': 'insert', 'dataTableId': {'__rl': True, 'mode': 'id', 'value': tid},
    'columns': {'mappingMode': 'defineBelow', 'value': val, 'matchingColumns': [], 'schema': sch(val)}, 'options': {}}, y=y)
lig = lambda b: {'node': b, 'type': 'main', 'index': 0}

MAPA = {v[4]: {'evento': e, 'codigo': v[0], 'template': v[1], 'espera': v[2], 'checkout': e != 'checkin', 'imagem': IMAGEM.get(e, ''), 'botao': BOTAO.get(e, '')} for e, v in EV.items()}
QUEM = r"""
// Quem recebe e quando. A pessoa veio do passo Webhook da automação do AC (formulário com contact[...]).
const LIBERADO = Date.parse('%(lib)s:00-03:00'), TESTE = '%(teste)s', MAPA = %(mapa)s;
const w = $('Pedido do AC').first().json, b = w.body || {}, q = w.query || {};
const caminho = String(w.webhookUrl || '').split('/webhook/').pop().split('?')[0];
const ev = MAPA[caminho]; if (!ev) throw new Error('webhook sem evento: ' + caminho);
const norm = (t) => { t = String(t ?? '').replace(/\D/g, '').replace(/^0+/, ''); if (t.length === 10 || t.length === 11) t = '55' + t;
  if (t.length === 12 && t.startsWith('55') && '6789'.includes(t[4])) t = t.slice(0, 4) + '9' + t.slice(4);
  return t.length === 13 && t.startsWith('55') && t[4] === '9' ? t : null; };
const nome1 = (s) => { const p = String(s || '').trim().split(/\s+/)[0] || ''; return p ? p[0].toUpperCase() + p.slice(1).toLowerCase() : 'participante'; };
const agoraBR = () => new Date(Date.now() - 3 * 3600e3);
const quando = (min) => { // ISO da hora de envio: espera do evento e janela 8h–21h (Brasília)
  let t = Date.now() + min * 60e3; const d = new Date(t - 3 * 3600e3), h = d.getUTCHours();
  if (h < 8 || h >= 21) { const n = new Date(Date.UTC(d.getUTCFullYear(), d.getUTCMonth(), d.getUTCDate() + (h >= 21 ? 1 : 0), 11, 0)); t = n.getTime(); }
  return new Date(t).toISOString(); };
if (String(q.teste || '') === '1203') return [{ json: { ...ev, telefone: TESTE, nome: 'Marcos Paulo', chave: 'teste-' + ev.evento + '-' + Date.now(), enviarEm: new Date().toISOString(), esperar: false, origem: 'teste 1203' } }];
if (Date.now() < LIBERADO) return [];
const tel = norm(b['contact[phone]']); if (!tel) return [];
const email = String(b['contact[email]'] || '').trim().toLowerCase();
const chave = ev.evento + '|' + (email || tel);
for (const x of $('Já enviados').all()) if (x.json.chave === chave || (x.json.telefone === tel && x.json.evento === ev.evento)) return [];
for (const x of $('Pediram para sair').all()) if (norm(x.json.telefone) === tel) return [];
const em = quando(ev.espera);
return [{ json: { ...ev, telefone: tel, nome: nome1(b['contact[first_name]']), chave, enviarEm: em, esperar: Date.parse(em) > Date.now() + 30e3, origem: 'automação ' + ev.codigo } }];
"""
CORPO = ("={{ JSON.stringify({ bulkId: 'ht34-rec-' + $('Quem recebe e quando').item.json.evento + '-' + $now.setZone('America/Sao_Paulo').toFormat('yyyyMMdd'), messages: [{ from: '%s', "
         "to: $('Quem recebe e quando').item.json.telefone, callbackData: 'holding-total-2026-12|' + $('Quem recebe e quando').item.json.codigo, "
         "content: { templateName: $('Quem recebe e quando').item.json.template, language: 'pt_BR', templateData: { ...($('Quem recebe e quando').item.json.imagem ? { header: { type: 'IMAGE', mediaUrl: $('Quem recebe e quando').item.json.imagem } } : {}), body: { placeholders: [$('Quem recebe e quando').item.json.nome] }, "
         "buttons: ($('Quem recebe e quando').item.json.botao ? [{ type: 'URL', parameter: $('Quem recebe e quando').item.json.botao }] : $('Quem recebe e quando').item.json.checkout ? [{ type: 'URL', parameter: $('Quem recebe e quando').item.json.codigo }] : []).concat([{ type: 'QUICK_REPLY', parameter: 'HT34REC_SAIR' }]) } } }] }) }}") % FROM

ws = []
for k, (e, v) in enumerate(EV.items()):
    ws.append(no(0, f'AC · {v[0]} · {e}', 'webhook', 2, {'httpMethod': 'POST', 'path': v[4], 'responseMode': 'onReceived', 'options': {}}, y=160 * k,
                 webhookId=f'7b1e4c20-{k:04d}-4a6f-9d31-2c8e5f0a{k:04d}'))
p1 = no(1, 'Pedido do AC', 'noOp', 1, {}, y=400)
e2, s3 = tab(2, 'Já enviados', ENV), tab(3, 'Pediram para sair', SAIDA)
for n in (e2, s3): n['position'][1] = 400
q4 = no(4, 'Quem recebe e quando', 'code', 2, {'mode': 'runOnceForAllItems', 'jsCode': QUEM % {'lib': LIB, 'teste': TESTE, 'mapa': json.dumps(MAPA, ensure_ascii=False)}}, y=400)
f5 = no(5, 'Precisa esperar?', 'if', 2.2, {'conditions': {'options': {'caseSensitive': True, 'typeValidation': 'loose', 'version': 2}, 'combinator': 'and',
        'conditions': [{'id': 'esp', 'leftValue': '={{ $json.esperar }}', 'rightValue': True, 'operator': {'type': 'boolean', 'operation': 'true', 'singleValue': True}}]}, 'options': {}}, y=400)
w6 = no(6, 'Espera a hora de enviar', 'wait', 1.1, {'resume': 'specificTime', 'dateTime': "={{ $json.enviarEm }}"}, y=300, webhookId='3c9d2a17-5e4b-4f80-a6c1-8b7e0d2f9a55')
m7 = no(7, 'Template no WhatsApp (7946)', 'httpRequest', 4.2, {'method': 'POST', 'url': 'https://8k6q23.api-us.infobip.com/whatsapp/1/message/template', 'authentication': 'genericCredentialType',
        'genericAuthType': 'httpHeaderAuth', 'sendBody': True, 'contentType': 'json', 'specifyBody': 'json', 'jsonBody': CORPO,
        'options': {'timeout': 15000, 'response': {'response': {'neverError': True, 'fullResponse': True}}}}, credentials=IB, y=400)
QQ = "$('Quem recebe e quando').item.json"
g8 = ins(8, 'Marcar como enviado', ENV, {'chave': '={{ %s.chave }}' % QQ, 'evento': '={{ %s.evento }}' % QQ, 'codigo': '={{ %s.codigo }}' % QQ, 'telefone': '={{ %s.telefone }}' % QQ,
        'quando': "={{ $now.setZone('America/Sao_Paulo').toFormat('yyyy-MM-dd HH:mm') }}",
        'messageId': "={{ (($json.body || {}).messages || [{}])[0].messageId || '' }}", 'status': "={{ $json.statusCode == 200 ? 'aceito' : 'erro ' + $json.statusCode }}"}, y=400)
n1 = ws + [p1, e2, s3, q4, f5, w6, m7, g8]
c1 = {w['name']: {'main': [[lig('Pedido do AC')]]} for w in ws}
c1.update({'Pedido do AC': {'main': [[lig('Já enviados')]]}, 'Já enviados': {'main': [[lig('Pediram para sair')]]}, 'Pediram para sair': {'main': [[lig('Quem recebe e quando')]]},
           'Quem recebe e quando': {'main': [[lig('Precisa esperar?')]]}, 'Precisa esperar?': {'main': [[lig('Espera a hora de enviar')], [lig('Template no WhatsApp (7946)')]]},
           'Espera a hora de enviar': {'main': [[lig('Template no WhatsApp (7946)')]]}, 'Template no WhatsApp (7946)': {'main': [[lig('Marcar como enviado')]]}})

BOT = r"""
// Botão Sair da recuperação do HT34 (HT34REC_SAIR). O roteador do 7946 já filtra o prefixo.
const r = ((($input.first().json.body || {}).results) || [])[0] || {};
const p = String((r.message || {}).payload || '');
return p.startsWith('HT34REC_SAIR') && r.from ? [{ json: { telefone: String(r.from) } }] : [];
"""
b0 = no(0, 'Clique no WhatsApp (Infobip)', 'webhook', 2, {'httpMethod': 'POST', 'path': P_BOT, 'responseMode': 'onReceived', 'options': {}}, webhookId='8f4a6b21-9c3d-4e17-b5a0-1d2c7e9f3b64')
b1 = no(1, 'Tocou em Sair?', 'code', 2, {'mode': 'runOnceForAllItems', 'jsCode': BOT})
b2 = ins(2, 'Gravar em quem pediu para sair', SAIDA, {'telefone': '={{ $json.telefone }}', 'quando': "={{ $now.setZone('America/Sao_Paulo').toFormat('yyyy-MM-dd HH:mm') }}"})
n2 = [b0, b1, b2]; c2 = {a['name']: {'main': [[lig(b['name'])]]} for a, b in zip(n2, n2[1:])}

S = {'executionOrder': 'v1', 'timezone': 'America/Sao_Paulo'}
ja = {x['name']: x['id'] for x in api('GET', '/workflows?limit=250')['data']}
for nome, nos, con in [(F1, n1, c1), (F2, n2, c2)]:
    bd = {'name': nome, 'nodes': nos, 'connections': con, 'settings': S}
    r = api('PUT', '/workflows/' + ja[nome], bd) if nome in ja else api('POST', '/workflows', bd)
    api('POST', f"/workflows/{r['id']}/activate"); print('ativo', r['id'], nome)

R = api('GET', '/workflows/UqwFBJ6egNldPnZy'); mud = False
for n in R['nodes']:
    if n['type'].endswith('.code') and 'HT34REC_' not in n['parameters']['jsCode']:
        n['parameters']['jsCode'] = n['parameters']['jsCode'].replace("  { prefixo: 'ISCA_'", "  { prefixo: 'HT34REC_', url: '%s%s' }, // 02/12: botão Sair da recuperação do HT34\n  { prefixo: 'ISCA_'" % (BASE, P_BOT)); mud = True
if mud:
    api('PUT', '/workflows/UqwFBJ6egNldPnZy', {'name': R['name'], 'nodes': R['nodes'], 'connections': R['connections'], 'settings': {k: v for k, v in R['settings'].items() if k in ('executionOrder', 'timezone', 'saveDataSuccessExecution', 'saveExecutionProgress', 'callerPolicy', 'errorWorkflow')}})
    api('POST', '/workflows/UqwFBJ6egNldPnZy/activate'); print('roteador com a rota HT34REC_')
print('liberado a partir de', LIB)
for e, u in WEBHOOKS.items(): print(f'  {EV[e][0]}  {e:11} AC {EV[e][3]}  {u}')
