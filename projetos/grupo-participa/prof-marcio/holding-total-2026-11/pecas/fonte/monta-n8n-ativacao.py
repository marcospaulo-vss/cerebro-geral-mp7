"""HT33, ativação dos compradores: régua de 3h, 24h e 48h no n8n (17/11, ordem do Marcos Paulo: "refaz formato de aviso e ativa").
A cada 30 min, das 8h às 21h (Brasília), até 20/11 22h: lê os compradores (Vendas Aprovadas), quem está no grupo (Ingressos Whatsapp)
e quem fez check-in (aba Checkin Obvio) da [HT 33] VENDAS. Quem já está no grupo e fez check-in sai. Quem só fez um recebe o que falta:
  fora do grupo -> passo 1 ht33_ativ_api02_u (compra + 3h), passo 2 ht33_ativ_api03b_u (compra + 24h), passo 3 ht33_ativ_api04b_u (compra + 48h)
  no grupo sem check-in -> ht33_ativ_api05c_u (passo a passo do check-in) nos mesmos passos.
Entre um passo e outro, no mínimo 20h. Fora: SAIR (HT33 e ATM). Cada envio aceito vira linha na tabela ht33_ativ_regua.
Uso: python3 -I monta-n8n-ativacao.py tabela | criar | atualizar <id> | semear <arquivo lista.json> <quando ISO>"""
import json, os, sys, urllib.request
AQUI = os.path.dirname(os.path.abspath(__file__))
ns = {'__file__': os.path.join(AQUI, 'monta-n8n-isca.py')}
exec(compile(open(ns['__file__']).read().split('COMUM = r"""')[0], 'monta-n8n-isca.py', 'exec'), ns)
req, ler_tabela, http_ib, code, filtro_aceito, liga = ns['req'], ns['ler_tabela'], ns['http_ib'], ns['code'], ns['filtro_aceito'], ns['liga']
FROM, IB, PONTE_URL, CRED_PONTE, SAIR_HT, SAIR_ATM = ns['FROM'], ns['IB'], ns['PONTE_URL'], ns['CRED_PONTE'], ns['SAIR_HT'], ns['SAIR_ATM']
VENDAS = '1nYpo_1PhYRgKQgdE5eAXD02sgixjq8wIt39cSg5TKbM'
TAB_NOME = 'ht33_ativ_regua'
TAB_ID = open(os.path.join(AQUI, '.regua_tabela_id')).read().strip() if os.path.exists(os.path.join(AQUI, '.regua_tabela_id')) else ''
COLS = ['telefone', 'passo', 'quando', 'template']

def ponte(name, pos, intervalo):
    return {'name': name, 'type': 'n8n-nodes-base.httpRequest', 'typeVersion': 4.4, 'position': pos, 'credentials': CRED_PONTE, 'executeOnce': True,
            'parameters': {'method': 'POST', 'url': PONTE_URL, 'authentication': 'genericCredentialType', 'genericAuthType': 'httpCustomAuth',
                           'sendBody': True, 'specifyBody': 'json', 'jsonBody': json.dumps({'op': 'ler', 'id': VENDAS, 'intervalo': intervalo}), 'options': {'timeout': 280000}}}

JS = r"""
// Régua da ativação HT33: quem recebe agora (ver o cabeçalho de monta-n8n-ativacao.py).
const FROM = '%FROM%';
const br = new Date(new Date().toLocaleString('en-US', { timeZone: 'America/Sao_Paulo' }));
const h = br.getHours();
if (h < 8 || h >= 21) return [];
if (Date.now() > Date.parse('2026-11-21T01:00:00Z')) return [];
const norm = (t) => { t = String(t ?? '').replace(/\D/g, '').replace(/^0+/, ''); if (t.length === 10 || t.length === 11) t = '55' + t;
  if (t.length === 12 && t.startsWith('55') && '6789'.includes(t[4])) t = t.slice(0, 4) + '9' + t.slice(4);
  return t.length === 13 && t.startsWith('55') && t[4] === '9' ? t : null; };
const k8 = (t) => String(t || '').replace(/\D/g, '').slice(-8);
const R = (n) => { const j = $(n).first().json; if (!j.ok) throw new Error(n + ': ' + JSON.stringify(j).slice(0, 200)); return j.r || []; };
const primeiro = (n) => { const p = String(n || '').trim().split(' ')[0]; const c = p.charAt(0).toUpperCase() + p.slice(1).toLowerCase(); return /^[A-Za-zÀ-ÿ]{2,}$/.test(c) ? c : 'tudo bem'; };
// "12/11/2026 06:27:52" (Brasília) -> ms
const quando = (s) => { const m = String(s || '').match(/(\d{2})\/(\d{2})\/(\d{4})\s+(\d{2}):(\d{2})/); if (!m) return NaN;
  return Date.parse(`${m[3]}-${m[2]}-${m[1]}T${m[4]}:${m[5]}:00-03:00`); };
// grupo: última entrada depois da última saída
const ent = {}, sai = {};
for (const x of R('Ingressos')) { if (!x[0] || String(x[2]) !== 'holding-total-2026-11') continue; const w = Date.parse(x[0]); if (isNaN(w)) continue;
  const k = k8(x[4]); if (String(x[5]).endsWith('added')) ent[k] = Math.max(ent[k] || 0, w); else sai[k] = Math.max(sai[k] || 0, w); }
const noGrupo = (t) => (ent[k8(t)] || 0) > (sai[k8(t)] || 0);
// check-in
const ckMail = new Set(), ck8 = new Set();
for (const x of R('Checkin')) { if (x[2]) ckMail.add(String(x[2]).trim().toLowerCase()); if (String(x[3] || '').replace(/\D/g, '').length >= 8) ck8.add(k8(x[3])); }
const sair = new Set([...$('Saídas HT33').all(), ...$('Saídas ATM').all()].map((i) => norm(i.json.telefone)).filter(Boolean));
const feitos = {};
for (const i of $('Régua enviada').all()) { const r = i.json; const t = norm(r.telefone); if (!t) continue; (feitos[t] = feitos[t] || []).push(r); }
const TPL_GRUPO = ['ht33_ativ_api02_u', 'ht33_ativ_api03b_u', 'ht33_ativ_api04b_u'];
const MIN_H = [3, 24, 48];
const out = []; const vistos = new Set();
for (const v of R('Compradores')) {
  if (!v.some(Boolean)) continue;
  if (/sim|cancel/i.test(String(v[27] || ''))) continue;
  const tel = String(v[5] || ''); const t = norm(tel.replace(/\D/g, '').length >= 10 ? tel : String(v[4] || '') + tel);
  if (!t || vistos.has(t)) continue; vistos.add(t);
  if (sair.has(t)) continue;
  const g = noGrupo(t); const c = ckMail.has(String(v[3] || '').trim().toLowerCase()) || ck8.has(k8(t));
  if (g && c) continue;
  const comp = quando(v[0]); if (isNaN(comp)) continue;
  const f = feitos[t] || []; const passo = f.length + 1; if (passo > 3) continue;
  const ult = Math.max(0, ...f.map((r) => Date.parse(r.quando) || 0));
  const horas = (Date.now() - comp) / 36e5;
  if (horas < MIN_H[passo - 1]) continue;
  if (ult && (Date.now() - ult) / 36e5 < 20) continue;
  const tpl = g ? 'ht33_ativ_api05c_u' : TPL_GRUPO[passo - 1];
  out.push({ json: { envio: { bulkId: 'ht33-ativ-regua', messages: [{ from: FROM, to: t, callbackData: 'ht33-ativ-regua-' + passo,
    content: { templateName: tpl, language: 'pt_BR', templateData: { body: { placeholders: [primeiro(v[1])] } } } }] },
    row: { telefone: t, passo, quando: new Date().toISOString(), template: tpl } } });
  if (out.length >= 60) break;
}
return out;
""".replace('%FROM%', FROM)

def wf():
    insert = {'name': 'Gravar passo', 'type': 'n8n-nodes-base.dataTable', 'typeVersion': 1.1, 'position': [2200, -100],
              'parameters': {'resource': 'row', 'operation': 'insert', 'dataTableId': {'__rl': True, 'mode': 'id', 'value': TAB_ID},
                             'columns': {'mappingMode': 'defineBelow', 'matchingColumns': [],
                                         'value': {c: '={{ $("Quem recebe agora").item.json.row.%s }}' % c for c in COLS},
                                         'schema': [{'id': c, 'displayName': c, 'required': False, 'defaultMatch': False, 'display': True,
                                                     'type': 'number' if c == 'passo' else 'string', 'canBeUsedToMatch': True} for c in COLS]},
                             'options': {}}}
    nodes = [
        {'name': 'A cada 30 minutos', 'type': 'n8n-nodes-base.scheduleTrigger', 'typeVersion': 1.2, 'position': [0, 0],
         'parameters': {'rule': {'interval': [{'field': 'cronExpression', 'expression': '12,42 * * * *'}]}}},
        ponte('Compradores', [220, 0], "'Vendas Aprovadas'!A2:AG"),
        ponte('Ingressos', [440, 0], "'Ingressos Whatsapp'!A2:I"),
        ponte('Checkin', [660, 0], "'Checkin Obvio'!A2:F"),
        ler_tabela('Saídas HT33', [880, 0], SAIR_HT),
        ler_tabela('Saídas ATM', [1100, 0], SAIR_ATM),
        ler_tabela('Régua enviada', [1320, 0], TAB_ID),
        code('Quem recebe agora', [1540, 0], JS),
        http_ib('Enviar template (Infobip 7946)', [1760, -100], IB + '/whatsapp/1/message/template', '={{ JSON.stringify($json.envio) }}'),
        filtro_aceito('Infobip aceitou', [1980, -100]),
        insert,
    ]
    con = liga(('A cada 30 minutos', 'Compradores'), ('Compradores', 'Ingressos'), ('Ingressos', 'Checkin'), ('Checkin', 'Saídas HT33'),
               ('Saídas HT33', 'Saídas ATM'), ('Saídas ATM', 'Régua enviada'), ('Régua enviada', 'Quem recebe agora'),
               ('Quem recebe agora', 'Enviar template (Infobip 7946)'), ('Enviar template (Infobip 7946)', 'Infobip aceitou'), ('Infobip aceitou', 'Gravar passo'))
    return {'name': '[holding-total-2026-11] ATIVAÇÃO · RÉGUA 3h/24h/48h · Infobip 7946', 'nodes': nodes, 'connections': con,
            'settings': {'executionOrder': 'v1', 'timezone': 'America/Sao_Paulo'}}

if __name__ == '__main__':
    a = sys.argv[1]
    if a == 'tabela':
        r = req('POST', '/data-tables', {'name': TAB_NOME, 'columns': [{'name': c, 'type': 'number' if c == 'passo' else 'string'} for c in COLS]})
        open(os.path.join(AQUI, '.regua_tabela_id'), 'w').write(r['id']); print(r['id'])
    elif a == 'semear':  # quem recebeu o check-in com passo a passo conta como passo 1
        tels = json.load(open(os.path.expanduser(sys.argv[2])))
        rows = [{'telefone': t, 'passo': 1, 'quando': sys.argv[3], 'template': 'ht33_ativ_api05c_u'} for t in tels]
        for i in range(0, len(rows), 100): req('POST', f'/data-tables/{TAB_ID}/rows', {'data': rows[i:i + 100]})
        print(len(rows), 'linhas')
    elif a == 'criar': print(req('POST', '/workflows', wf())['id'])
    elif a == 'atualizar': print(req('PUT', f'/workflows/{sys.argv[2]}', wf())['id'])
