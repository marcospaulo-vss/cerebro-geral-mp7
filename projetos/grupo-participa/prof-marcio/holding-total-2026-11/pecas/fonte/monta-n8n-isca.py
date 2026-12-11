"""Monta no n8n os fluxos do Fluxo da Isca (HT33): BOTÕES (resposta na janela), RETENTATIVAS (de hora em hora) e NOVOS DA CM3 (ISCA-01).
Uso: python3 -I monta_n8n.py criar | atualizar <id_botoes> <id_retent> <id_novos>"""
import json, os, sys, urllib.request
N8N = 'https://n8n.grupoparticipa.app.br/api/v1'
NK = open(os.path.expanduser('~/.config/n8n/api_key')).read().strip()
FROM = open(os.path.expanduser('~/.config/infobip/remetente_7946')).read().strip()
ACB = open(os.path.expanduser('~/.config/activecampaign/base_url')).read().strip().rstrip('/')
IB = 'https://8k6q23.api-us.infobip.com'
CRED_IB = {'httpHeaderAuth': {'id': 'i5lX6ZNnCHVFmhTb', 'name': 'Infobip'}}
CRED_AC = {'httpHeaderAuth': {'id': '6pfcXOegya5abC1i', 'name': 'ActiveCampaign'}}
ESTADO = 'OYWbjWpX32WnX3yA'; SAIR_HT = 'IsQgSbBH4zHPcRUp'; SAIR_ATM = 'WBKD4nFRvMeFJ1dC'; COMPRADORES = '6FX6mQGaBBWsSGrc'
PDF = 'https://holdingtotal.com.br/cm3/fluxograma-de-montagem-holding-familiar.pdf'
HOOK = 'ht33-isca-botoes-3b7e91d24c'
HOOK_ENTRADA = 'ht33-isca-entrada-cm3-8f2a61c9d7'
PLAN = '1uj6MWcfT2GiVrHL8o712ObYRVBdjn3FDuW_Ct3m8IKY'
PONTE_URL = 'https://script.google.com/macros/s/AKfycbzg5h9n3afi772bxo19MNLUJv1dOJOniANFwvuwRegx-5M3sOaCIp1UIrtkxpllP-Qc/exec'
CRED_PONTE = {'httpCustomAuth': {'id': 'xvWcVinCLH1kvvKn', 'name': 'Ponte planilhas'}}
COLS = ['telefone', 'nome', 'origem', 'etapa', 'tentativa', 'ultimo_envio', 'dia_mkt', 'aberta', 'fim', 'historico']

def req(method, path, body=None):
    r = urllib.request.Request(N8N + path, data=json.dumps(body).encode() if body is not None else None, method=method,
                               headers={'X-N8N-API-KEY': NK, 'Content-Type': 'application/json', 'Accept': 'application/json'})
    with urllib.request.urlopen(r, timeout=60) as x: return json.loads(x.read() or b'{}')

def schema(cols):
    return [{'id': c, 'displayName': c, 'required': False, 'defaultMatch': False, 'display': True,
             'type': 'number' if c == 'tentativa' else 'string', 'canBeUsedToMatch': True} for c in cols]

def upsert(name, pos, cols, fonte):
    return {'name': name, 'type': 'n8n-nodes-base.dataTable', 'typeVersion': 1.1, 'position': pos,
            'parameters': {'resource': 'row', 'operation': 'upsert', 'dataTableId': {'__rl': True, 'mode': 'id', 'value': ESTADO},
                           'matchType': 'allConditions',
                           'filters': {'conditions': [{'keyName': 'telefone', 'condition': 'eq', 'keyValue': '={{ $("%s").item.json.estado.telefone }}' % fonte}]},
                           'columns': {'mappingMode': 'defineBelow', 'matchingColumns': [],
                                       'value': {c: '={{ $("%s").item.json.estado.%s }}' % (fonte, c) for c in cols}, 'schema': schema(cols)},
                           'options': {}}}

def ler_tabela(name, pos, tid):
    return {'name': name, 'type': 'n8n-nodes-base.dataTable', 'typeVersion': 1.1, 'position': pos, 'alwaysOutputData': True, 'executeOnce': True,
            'parameters': {'resource': 'row', 'operation': 'get', 'dataTableId': {'__rl': True, 'mode': 'id', 'value': tid}, 'returnAll': True}}

def http_ib(name, pos, url_expr, body_expr):
    return {'name': name, 'type': 'n8n-nodes-base.httpRequest', 'typeVersion': 4.4, 'position': pos, 'credentials': CRED_IB, 'onError': 'continueRegularOutput',
            'parameters': {'method': 'POST', 'url': url_expr, 'authentication': 'genericCredentialType', 'genericAuthType': 'httpHeaderAuth',
                           'sendBody': True, 'contentType': 'json', 'specifyBody': 'json', 'jsonBody': body_expr, 'options': {'timeout': 20000}}}

def code(name, pos, js, mode='runOnceForAllItems'):
    return {'name': name, 'type': 'n8n-nodes-base.code', 'typeVersion': 2, 'position': pos, 'parameters': {'mode': mode, 'jsCode': js}}

def filtro_aceito(name, pos):
    return {'name': name, 'type': 'n8n-nodes-base.filter', 'typeVersion': 2.3, 'position': pos,
            'parameters': {'conditions': {'options': {'caseSensitive': True, 'leftValue': '', 'typeValidation': 'loose'},
                           'conditions': [{'leftValue': '={{ ($json.messages && $json.messages[0] && $json.messages[0].status.groupName) || $json.status?.groupName || "" }}',
                                           'operator': {'type': 'string', 'operation': 'equals'}, 'rightValue': 'PENDING'}], 'combinator': 'and'}}}

def anexar(name, pos):
    return {'name': name, 'type': 'n8n-nodes-base.httpRequest', 'typeVersion': 4.4, 'position': pos, 'credentials': CRED_PONTE, 'onError': 'continueRegularOutput',
            'parameters': {'method': 'POST', 'url': PONTE_URL, 'authentication': 'genericCredentialType', 'genericAuthType': 'httpCustomAuth',
                           'sendBody': True, 'contentType': 'json', 'specifyBody': 'json',
                           'jsonBody': '={{ JSON.stringify({ op: "anexar", id: "%s", aba: $json.aba, valores: $json.valores }) }}' % PLAN, 'options': {'timeout': 60000}}}

def liga(*pares):
    c = {}
    for a, b in pares: c.setdefault(a, {'main': [[]]})['main'][0].append({'node': b, 'type': 'main', 'index': 0})
    return c

COMUM = r"""
const FROM = '%FROM%';
const agoraBR = () => new Date(new Date().toLocaleString('en-US', { timeZone: 'America/Sao_Paulo' }));
const iso = () => new Date().toISOString();
const hojeBR = () => { const d = agoraBR(); return d.getFullYear() + '-' + String(d.getMonth() + 1).padStart(2, '0') + '-' + String(d.getDate()).padStart(2, '0'); };
const quando = () => new Date().toLocaleString('pt-BR', { timeZone: 'America/Sao_Paulo' });
const fim8 = (t) => String(t || '').replace(/\D/g, '').slice(-8);
""".replace('%FROM%', FROM)

# ---------- BOTÕES ----------
JS_BOTOES = COMUM + r"""
// Toque num botão do Fluxo da Isca (código ISCA_...). Responde dentro da janela de 24h e devolve o novo estado do lead.
// CONVITE_LIGADO = false até ter data, preço, página e encerramento do HT34: a JT-02 e a QC-02 saem sem o convite e só com "Tenho uma dúvida".
const CONVITE_LIGADO = false;
const r = ($input.first().json.body || {}).results?.[0] || {};
const tel = String(r.from || ''); const p = String(r.message?.payload || r.message?.id || '');
if (r.to !== FROM || !p.startsWith('ISCA_') || !tel) return [];
const bot = (id, title) => ({ type: 'REPLY', id, title });
const botoes = (texto, bs) => ({ url: '%IB%/whatsapp/1/message/interactive/buttons', body: { from: FROM, to: tel, callbackData: 'ht33-isca', content: { body: { text: texto }, action: { buttons: bs } } } });
const grupo = (t, slug) => ({ url: '%IB%/whatsapp/1/message/interactive/url-button', body: { from: FROM, to: tel, callbackData: 'ht33-isca', content: { body: { text: t }, action: { displayText: 'Garantir meu acesso', url: 'https://o.holdingtotal.com.br/' + slug } } } });
const texto = (t) => ({ url: '%IB%/whatsapp/1/message/text', body: { from: FROM, to: tel, callbackData: 'ht33-isca', content: { text: t } } });
const T = {
 JT01: "Que bom, então essa conversa é para você.\n\nEm outubro o STF decidiu uma coisa que quase ninguém entendeu. No Tema 1.348, ele confirmou que a imunidade do ITBI na integralização vale para a holding qualquer que seja a atividade da empresa, inclusive a que aluga ou vende imóvel.\n\nAo mesmo tempo, o governo que começa em 2027 propõe taxar grandes fortunas e dividendos. Quem tem patrimônio vai procurar uma saída legal, e o seu cliente vai ligar perguntando. Inclusive aquele com imóvel alugado, a quem alguém disse que era arriscado.\n\nQuer que eu te mostre onde a imunidade ainda cai?",
 JT02: "A porta que o STF abriu é igual para todo mundo. O que separa um advogado do outro é passar por ela sem bater nos limites: simulação, fraude e o valor do imóvel acima do capital integralizado ainda derrubam a imunidade.\n\nAbre o fluxograma nos passos 4 a 14. É ali que o imóvel entra. A imunidade não é a holding. É a ordem certa das células.\n\nQuarta, às 9h, eu explico isso no meu grupo de WhatsApp. Quem estiver lá assiste primeiro.",
 QC01: "Boa hora para começar. E eu te explico por quê.\n\nEm outubro o STF decidiu uma coisa que quase ninguém entendeu: no Tema 1.348, ele confirmou que a imunidade do ITBI na integralização vale para a holding qualquer que seja a atividade da empresa. A partir disso, trabalhar com holding familiar em 2027 vai ser uma das profissões mais lucrativas do direito.\n\nE o governo que começa em 2027 propõe taxar grandes fortunas e dividendos. As famílias vão procurar quem sabe montar uma holding. Numa decisão de outubro, ninguém tem dez anos de experiência. Quem começa agora começa junto.\n\nQuer que eu te mostre o caminho até a primeira holding entregue?",
 QC02: "Abre o fluxograma. Os passos 1 a 3 são comerciais: a Sessão de Viabilidade, o croqui e as minutas. É ali que o primeiro cliente fecha. Os passos 4 a 14 são onde o imóvel entra na holding.\n\nA porta que o STF abriu é igual para todo mundo. O que separa quem entrega de quem improvisa é a ordem certa das células e saber os limites que ainda derrubam a imunidade.\n\nQuarta, às 9h, eu explico isso no meu grupo de WhatsApp. Quem estiver lá assiste primeiro.",
 CU01: "Curiosidade é um bom começo.\n\nHolding familiar é uma empresa que organiza o patrimônio da família: imóveis, participações e a sucessão, tudo numa ordem só.\n\nEm outubro o STF decidiu uma coisa importante sobre o ITBI na hora de levar imóvel para a holding. E o governo que começa em 2027 propõe taxar grandes fortunas e dividendos. Por isso muita família vai procurar esse assunto no ano que vem.\n\nMe diz uma coisa: você está olhando isso como profissional ou para o patrimônio da sua família?",
 FAM: "Entendi. Então o caminho é outro: o Holding Total é uma formação para advogados e contadores.\n\nPara a sua família, o primeiro passo é um diagnóstico do patrimônio, que diz se a holding faz sentido e qual caminho seguir. Quer que alguém da equipe converse com você?",
 DUVIDA: "Pode mandar a sua dúvida aqui mesmo. A minha equipe te responde por aqui.",
 CONTATO: "Combinado. Alguém da equipe vai te chamar aqui mesmo. Se quiser, já me conta em poucas palavras o que a sua família tem hoje.",
 FIM: "Obrigado pela sinceridade. O fluxograma é seu. Se um dia quiser entender mais, é só me escrever aqui.",
};
const RAMO = (pre) => [bot('ISCA_' + pre + '_EXPLICA', 'Me explica'), bot('ISCA_' + pre + '_DUVIDA', 'Tenho uma dúvida')];
let envio = null, etapa = '', aberta = 'nao', fim = 'nao';
switch (p) {
  case 'ISCA_JT': envio = botoes(T.JT01, RAMO('JT')); etapa = 'jt01'; break;
  case 'ISCA_QC': case 'ISCA_CU_PROF': envio = botoes(T.QC01, RAMO('QC')); etapa = 'qc01'; break;
  case 'ISCA_CU': envio = botoes(T.CU01, [bot('ISCA_CU_PROF', 'Como profissional'), bot('ISCA_CU_FAM', 'Para minha família'), bot('ISCA_CU_FIM', 'Só curiosidade mesmo')]); etapa = 'cu01'; break;
  case 'ISCA_JT_EXPLICA': envio = grupo(T.JT02, 'api-i'); etapa = 'jt02'; break; // versão até o HT34: botão Garantir meu acesso → o.holdingtotal.com.br/api-i (página ak1; 16/11, ordem dele)
  case 'ISCA_QC_EXPLICA': envio = grupo(T.QC02, 'api-i'); etapa = 'qc02'; break; // versão até o HT34: botão Garantir meu acesso → o.holdingtotal.com.br/api-i (página ak1; 16/11, ordem dele)
  case 'ISCA_JT_DUVIDA': case 'ISCA_QC_DUVIDA': envio = texto(T.DUVIDA); etapa = p === 'ISCA_JT_DUVIDA' ? 'jt_duvida' : 'qc_duvida'; aberta = 'sim'; break;
  case 'ISCA_CU_FAM': envio = botoes(T.FAM, [bot('ISCA_FAM_CONVERSAR', 'Quero conversar'), bot('ISCA_FAM_AGORA', 'Agora não')]); etapa = 'cufam'; break;
  case 'ISCA_FAM_CONVERSAR': envio = texto(T.CONTATO); etapa = 'cu_contato'; aberta = 'sim'; fim = 'sim'; break;
  case 'ISCA_FAM_AGORA': etapa = 'cu_agora_nao'; fim = 'sim'; break;
  case 'ISCA_CU_FIM': envio = texto(T.FIM); etapa = 'cu_fim'; fim = 'sim'; break;
  default: return [];
}
const estado = { telefone: tel, etapa, tentativa: 0, ultimo_envio: iso(), aberta, fim, historico: p };
// Planilha FLUXO DA ISCA: todo toque vai para CLIQUES; a mensagem que sai (ou a espera) vai para a aba dela.
const ROT = { ISCA_JT: 'Já trabalho', ISCA_QC: 'Quero começar', ISCA_CU: 'Só curiosidade', ISCA_JT_EXPLICA: 'Me explica', ISCA_QC_EXPLICA: 'Me explica', ISCA_JT_DUVIDA: 'Tenho uma dúvida', ISCA_QC_DUVIDA: 'Tenho uma dúvida',
  ISCA_CU_PROF: 'Como profissional', ISCA_CU_FAM: 'Para minha família', ISCA_CU_FIM: 'Só curiosidade mesmo', ISCA_FAM_CONVERSAR: 'Quero conversar', ISCA_FAM_AGORA: 'Agora não' };
const ABA = { jt01: 'JT-01', qc01: 'QC-01', cu01: 'CU-01', jt02: 'JT-02', qc02: 'QC-02', jt02_espera: 'JT-02', qc02_espera: 'QC-02', jt_duvida: 'JT-DUVIDA', qc_duvida: 'QC-DUVIDA', cufam: 'CU-FAM', cu_contato: 'CU-CONTATO', cu_fim: 'CU-FIM' };
const q = quando(), aba = ABA[etapa] || '';
const planilha = [{ aba: 'CLIQUES', valores: [[q, tel, ROT[p] || p, p, aba || 'nenhuma (fim)', etapa]] }];
if (aba) planilha.push({ aba, valores: [[q, tel, '', '', 'toque em ' + (ROT[p] || p), envio ? 'enviada' : 'em espera, nada enviado (até o HT34)']] });
return [{ json: { envio, estado, tem_envio: !!envio, planilha } }];
""".replace('%IB%', IB)

def wf_botoes():
    nodes = [
        {'name': 'Toque no botão (Infobip)', 'type': 'n8n-nodes-base.webhook', 'typeVersion': 2.1, 'position': [0, 0], 'webhookId': '7c1e4a9b-2f6d-4e8a-9b1c-3d5e7f9a1b2c',
         'parameters': {'httpMethod': 'POST', 'path': HOOK, 'authentication': 'none', 'responseMode': 'onReceived', 'options': {'noResponseBody': True}}},
        code('Decidir a resposta', [220, 0], JS_BOTOES),
        {'name': 'Tem mensagem?', 'type': 'n8n-nodes-base.if', 'typeVersion': 2.2, 'position': [440, 0],
         'parameters': {'conditions': {'options': {'caseSensitive': True, 'leftValue': '', 'typeValidation': 'loose'},
                        'conditions': [{'leftValue': '={{ $json.tem_envio }}', 'operator': {'type': 'boolean', 'operation': 'true', 'singleValue': True}}], 'combinator': 'and'}}},
        http_ib('Responder (Infobip 7946)', [660, -100], '={{ $json.envio.url }}', '={{ JSON.stringify($json.envio.body) }}'),
        upsert('Gravar etapa', [880, 0], ['telefone', 'etapa', 'tentativa', 'ultimo_envio', 'aberta', 'fim', 'historico'], 'Decidir a resposta'),
    ]
    nodes += [code('Linhas da planilha', [1100, 0], "return $('Decidir a resposta').first().json.planilha.map((x) => ({ json: x }));"), anexar('Planilha FLUXO DA ISCA', [1320, 0])]
    con = liga(('Toque no botão (Infobip)', 'Decidir a resposta'), ('Decidir a resposta', 'Tem mensagem?'), ('Responder (Infobip 7946)', 'Gravar etapa'),
               ('Gravar etapa', 'Linhas da planilha'), ('Linhas da planilha', 'Planilha FLUXO DA ISCA'))
    con['Tem mensagem?'] = {'main': [[{'node': 'Responder (Infobip 7946)', 'type': 'main', 'index': 0}], [{'node': 'Gravar etapa', 'type': 'main', 'index': 0}]]}
    return {'name': '[holding-total-2026-11] FLUXO DA ISCA · BOTÕES · Infobip 7946', 'nodes': nodes, 'connections': con, 'settings': {'executionOrder': 'v1'}}

# ---------- RETENTATIVAS ----------
JS_RETENT = COMUM + r"""
// De hora em hora, das 9h às 20h: quem parou recebe a R24 (24h depois) e a R48 (48h depois da R24). A RETRO tem datas fixas: R24 em 19/11 10h e R48 em 21/11 10h.
// Pula: fim, conversa aberta com a equipe, quem pediu SAIR, quem comprou e quem já recebeu marketing pago hoje. Os convites (jt02, qc02) só entram quando existirem os templates.
const h = agoraBR().getHours(); if (h < 9 || h >= 20) return [];
const sair = new Set([...$('Saídas HT33').all(), ...$('Saídas ATM').all()].map((i) => fim8(i.json.telefone)).filter(Boolean));
const comp = new Set($('Compradores HT33').all().map((i) => fim8(i.json.telefone)).filter(Boolean));
const PDF = '%PDF%';
const PERFIL = ['ISCA_JT', 'ISCA_QC', 'ISCA_CU'];
const M = {
  isca01: [['ht33_isca_v2_01_r24', 'U', PERFIL, true], ['ht33_isca_v2_01_r48', 'M', PERFIL, false]],
  retro: [['ht33_isca_v2_01_r24', 'U', PERFIL, true, '2026-11-19T13:00:00Z'], ['ht33_isca_v2_01_r48', 'M', PERFIL, false, '2026-11-21T13:00:00Z']],
  jt01: [['ht33_isca_v2_jt01_r24', 'M', ['ISCA_JT_EXPLICA', 'ISCA_JT_DUVIDA']], ['ht33_isca_v2_jt01_r48', 'M', ['ISCA_JT_EXPLICA', 'ISCA_JT_DUVIDA']]],
  qc01: [['ht33_isca_v2_qc01_r24', 'M', ['ISCA_QC_EXPLICA', 'ISCA_QC_DUVIDA']], ['ht33_isca_v2_qc01_r48', 'M', ['ISCA_QC_EXPLICA', 'ISCA_QC_DUVIDA']]],
  cu01: [['ht33_isca_v2_cu01_r24', 'M', ['ISCA_CU_PROF', 'ISCA_CU_FAM', 'ISCA_CU_FIM']], ['ht33_isca_v2_cu01_r48', 'M', ['ISCA_CU_PROF', 'ISCA_CU_FAM', 'ISCA_CU_FIM']]],
  cufam: [['ht33_isca_v2_cufam_r24', 'M', ['ISCA_FAM_CONVERSAR', 'ISCA_FAM_AGORA']], ['ht33_isca_v2_cufam_r48', 'M', ['ISCA_FAM_CONVERSAR', 'ISCA_FAM_AGORA']]],
};
const hoje = hojeBR(), agora = Date.now(), out = [];
for (const i of $('Estado dos leads').all()) {
  const e = i.json; if (!e.telefone || e.fim === 'sim' || e.aberta === 'sim') continue;
  const t8 = fim8(e.telefone);
  if (sair.has(t8) || comp.has(t8)) { out.push({ json: { envio: null, estado: { ...e, fim: 'sim', historico: sair.has(t8) ? 'saiu' : 'comprou' } } }); continue; }
  const passos = M[e.etapa]; if (!passos) continue;
  const n = Number(e.tentativa || 0);
  if (n >= 2) { if (agora - Date.parse(e.ultimo_envio) >= 48 * 3600e3) out.push({ json: { envio: null, estado: { ...e, fim: 'sim', historico: 'sem toque' } } }); continue; }
  const [tpl, cat, payloads, pdf, data] = passos[n];
  const pronto = data ? agora >= Date.parse(data) : agora - Date.parse(e.ultimo_envio) >= (n === 0 ? 24 : 48) * 3600e3;
  if (!pronto) continue;
  if (cat === 'M' && e.dia_mkt === hoje) continue;
  const td = { body: { placeholders: [e.nome || 'tudo bem'] }, buttons: payloads.map((x) => ({ type: 'QUICK_REPLY', parameter: x })) };
  if (pdf) td.header = { type: 'DOCUMENT', mediaUrl: PDF, filename: 'Fluxograma da Holding Familiar.pdf' };
  out.push({ json: { envio: { messages: [{ from: FROM, to: e.telefone, callbackData: 'ht33-isca-' + tpl.replace('ht33_isca_', ''), content: { templateName: tpl, templateData: td, language: 'pt_BR' } }], bulkId: 'ht33-isca-retentativas' },
    estado: { ...e, tentativa: n + 1, ultimo_envio: iso(), dia_mkt: cat === 'M' ? hoje : (e.dia_mkt || ''), historico: tpl } } });
  if (out.length >= 300) break;
}
return out;
""".replace('%PDF%', PDF)

JS_LINHAS_RET = r"""
// Cada retentativa aceita pela Infobip vira uma linha na aba da mensagem (ISCA-01-R24, JT-01-R48...).
const q = new Date().toLocaleString('pt-BR', { timeZone: 'America/Sao_Paulo' });
const ABA = (t) => { const k = String(t).replace(/^ht33_isca_(v2_)?/, ''); const m = { '01_r24': 'ISCA-01-R24', '01_r48': 'ISCA-01-R48' }; if (m[k]) return m[k];
  const r = k.match(/^(jt01|qc01|cu01|cufam)_(r24|r48)$/); if (!r) return '';
  return ({ jt01: 'JT-01', qc01: 'QC-01', cu01: 'CU-01', cufam: 'CU-FAM' })[r[1]] + '-' + r[2].toUpperCase(); };
const porAba = {};
for (let k = 0; k < $input.all().length; k++) { const i = $('Quem recebe agora').itemMatching(k); const e = i.json.estado || {}; const aba = ABA(e.historico); if (!aba || !i.json.envio) continue;
  (porAba[aba] = porAba[aba] || []).push([q, e.telefone, e.nome || '', e.origem || '', e.tentativa === 1 ? '24h sem toque' : '48h sem toque', 'enviada']); }
return Object.entries(porAba).map(([aba, valores]) => ({ json: { aba, valores } }));
"""

def wf_retentativas():
    nodes = [
        {'name': 'De hora em hora', 'type': 'n8n-nodes-base.scheduleTrigger', 'typeVersion': 1.2, 'position': [0, 0],
         'parameters': {'rule': {'interval': [{'field': 'hours', 'hoursInterval': 1, 'triggerAtMinute': 5}]}}},
        ler_tabela('Estado dos leads', [220, 0], ESTADO),
        ler_tabela('Saídas HT33', [440, 0], SAIR_HT),
        ler_tabela('Saídas ATM', [660, 0], SAIR_ATM),
        ler_tabela('Compradores HT33', [880, 0], COMPRADORES),
        code('Quem recebe agora', [1100, 0], JS_RETENT),
        {'name': 'Tem template?', 'type': 'n8n-nodes-base.if', 'typeVersion': 2.2, 'position': [1320, 0],
         'parameters': {'conditions': {'options': {'caseSensitive': True, 'leftValue': '', 'typeValidation': 'loose'},
                        'conditions': [{'leftValue': '={{ !!$json.envio }}', 'operator': {'type': 'boolean', 'operation': 'true', 'singleValue': True}}], 'combinator': 'and'}}},
        http_ib('Enviar template (Infobip 7946)', [1540, -100], IB + '/whatsapp/1/message/template', '={{ JSON.stringify($json.envio) }}'),
        filtro_aceito('Infobip aceitou', [1760, -100]),
        upsert('Gravar tentativa', [1980, -100], COLS, 'Quem recebe agora'),
        upsert('Encerrar', [1540, 120], COLS, 'Quem recebe agora'),
    ]
    con = liga(('De hora em hora', 'Estado dos leads'), ('Estado dos leads', 'Saídas HT33'), ('Saídas HT33', 'Saídas ATM'), ('Saídas ATM', 'Compradores HT33'),
               ('Compradores HT33', 'Quem recebe agora'), ('Quem recebe agora', 'Tem template?'), ('Enviar template (Infobip 7946)', 'Infobip aceitou'), ('Infobip aceitou', 'Gravar tentativa'),
               ('Gravar tentativa', 'Linhas da planilha'), ('Linhas da planilha', 'Planilha FLUXO DA ISCA'))
    nodes += [code('Linhas da planilha', [2200, -100], JS_LINHAS_RET), anexar('Planilha FLUXO DA ISCA', [2420, -100])]
    con['Tem template?'] = {'main': [[{'node': 'Enviar template (Infobip 7946)', 'type': 'main', 'index': 0}], [{'node': 'Encerrar', 'type': 'main', 'index': 0}]]}
    return {'name': '[holding-total-2026-11] FLUXO DA ISCA · RETENTATIVAS · Infobip 7946', 'nodes': nodes, 'connections': con, 'settings': {'executionOrder': 'v1'}}

# ---------- NOVOS DA CM3 ----------
JS_NOVOS = COMUM + r"""
// A cada 5 min: contatos com a tag 965 (ht-dez26-fluxograma) que ainda não estão no fluxo recebem a ISCA-01. Os 281 antigos já entram na tabela pela RETRO.
const PDF = '%PDF%';
const ja = new Set($('Estado dos leads').all().map((i) => fim8(i.json.telefone)).filter(Boolean));
const sair = new Set([...$('Saídas HT33').all(), ...$('Saídas ATM').all()].map((i) => fim8(i.json.telefone)).filter(Boolean));
const comp = new Set($('Compradores HT33').all().map((i) => fim8(i.json.telefone)).filter(Boolean));
const norm = (t) => { t = String(t || '').replace(/\D/g, '').replace(/^0+/, ''); if (t.length === 10 || t.length === 11) t = '55' + t; if (t.length === 12 && t.startsWith('55') && '6789'.includes(t[4])) t = t.slice(0, 4) + '9' + t.slice(4); return (t.length === 13 && t.startsWith('55') && t[4] === '9') ? t : null; };
const primeiro = (n) => { const p = String(n || '').trim().split(' ')[0]; const c = p.charAt(0).toUpperCase() + p.slice(1).toLowerCase(); return /^[A-Za-zÀ-ÿ]{2,}$/.test(c) ? c : 'tudo bem'; };
const out = [], vistos = new Set();
for (const c of ($('Contatos da tag 965').first().json.contacts || [])) {
  const tel = norm(c.phone); if (!tel) continue; const t8 = fim8(tel);
  if (ja.has(t8) || vistos.has(t8)) continue; vistos.add(t8);
  if (sair.has(t8) || comp.has(t8)) { out.push({ json: { envio: null, estado: { telefone: tel, nome: primeiro(c.firstName), origem: 'cm3', etapa: 'isca01', tentativa: 0, ultimo_envio: iso(), dia_mkt: '', aberta: 'nao', fim: 'sim', historico: sair.has(t8) ? 'saiu' : 'comprou' } } }); continue; }
  const nome = primeiro(c.firstName);
  out.push({ json: { envio: { messages: [{ from: FROM, to: tel, callbackData: 'ht33-isca-01', content: { templateName: 'ht33_isca_v2_01_u', language: 'pt_BR', templateData: { body: { placeholders: [nome] }, header: { type: 'DOCUMENT', mediaUrl: PDF, filename: 'Fluxograma da Holding Familiar.pdf' }, buttons: ['ISCA_JT', 'ISCA_QC', 'ISCA_CU'].map((x) => ({ type: 'QUICK_REPLY', parameter: x })) } } }], bulkId: 'ht33-isca-01' },
    estado: { telefone: tel, nome, origem: 'cm3', etapa: 'isca01', tentativa: 0, ultimo_envio: iso(), dia_mkt: '', aberta: 'nao', fim: 'nao', historico: 'ht33_isca_v2_01_u' } } });
}
return out;
""".replace('%PDF%', PDF)

def wf_novos():
    nodes = [
        {'name': 'A cada 5 min', 'type': 'n8n-nodes-base.scheduleTrigger', 'typeVersion': 1.2, 'position': [0, 0],
         'parameters': {'rule': {'interval': [{'field': 'minutes', 'minutesInterval': 5}]}}},
        {'name': 'Contatos da tag 965', 'type': 'n8n-nodes-base.httpRequest', 'typeVersion': 4.4, 'position': [220, 0], 'credentials': CRED_AC, 'executeOnce': True,
         'parameters': {'method': 'GET', 'url': ACB + '/api/3/contacts', 'authentication': 'genericCredentialType', 'genericAuthType': 'httpHeaderAuth',
                        'sendQuery': True, 'queryParameters': {'parameters': [{'name': 'tagid', 'value': '965'}, {'name': 'limit', 'value': '100'}, {'name': 'orders[cdate]', 'value': 'DESC'}]},
                        'options': {'timeout': 20000}}},
        ler_tabela('Estado dos leads', [440, 0], ESTADO),
        ler_tabela('Saídas HT33', [660, 0], SAIR_HT),
        ler_tabela('Saídas ATM', [880, 0], SAIR_ATM),
        ler_tabela('Compradores HT33', [1100, 0], COMPRADORES),
        code('Quem é novo', [1320, 0], JS_NOVOS),
        {'name': 'Tem template?', 'type': 'n8n-nodes-base.if', 'typeVersion': 2.2, 'position': [1540, 0],
         'parameters': {'conditions': {'options': {'caseSensitive': True, 'leftValue': '', 'typeValidation': 'loose'},
                        'conditions': [{'leftValue': '={{ !!$json.envio }}', 'operator': {'type': 'boolean', 'operation': 'true', 'singleValue': True}}], 'combinator': 'and'}}},
        http_ib('ISCA-01 (Infobip 7946)', [1760, -100], IB + '/whatsapp/1/message/template', '={{ JSON.stringify($json.envio) }}'),
        filtro_aceito('Infobip aceitou', [1980, -100]),
        upsert('Entrar no fluxo', [2200, -100], COLS, 'Quem é novo'),
        upsert('Fora do fluxo', [1760, 120], COLS, 'Quem é novo'),
    ]
    con = liga(('A cada 5 min', 'Contatos da tag 965'), ('Contatos da tag 965', 'Estado dos leads'), ('Estado dos leads', 'Saídas HT33'), ('Saídas HT33', 'Saídas ATM'),
               ('Saídas ATM', 'Compradores HT33'), ('Compradores HT33', 'Quem é novo'), ('Quem é novo', 'Tem template?'), ('ISCA-01 (Infobip 7946)', 'Infobip aceitou'), ('Infobip aceitou', 'Entrar no fluxo'))
    con['Tem template?'] = {'main': [[{'node': 'ISCA-01 (Infobip 7946)', 'type': 'main', 'index': 0}], [{'node': 'Fora do fluxo', 'type': 'main', 'index': 0}]]}
    return {'name': '[holding-total-2026-11] FLUXO DA ISCA · NOVOS DA CM3 → ISCA-01 · Infobip 7946', 'nodes': nodes, 'connections': con, 'settings': {'executionOrder': 'v1'}}

# ---------- ENTRADA DA PÁGINA (webhook) ----------
JS_ENTRADA = COMUM + r"""
// Cadastro na página cm3 (webhook): grava em ENTRADAS e manda a ISCA-01 na hora para quem ainda não está no fluxo.
const PDF = '%PDF%';
const TESTE = '%TESTE%'; // número de teste: passa pelas travas de comprador e SAIR
const b0 = $('Cadastro na página').first().json; const b = (b0.body && typeof b0.body === 'object') ? b0.body : b0;
const norm = (t) => { t = String(t || '').replace(/\D/g, '').replace(/^0+/, ''); if (t.length === 10 || t.length === 11) t = '55' + t; if (t.length === 12 && t.startsWith('55') && '6789'.includes(t[4])) t = t.slice(0, 4) + '9' + t.slice(4); return (t.length === 13 && t.startsWith('55') && t[4] === '9') ? t : null; };
const primeiro = (n) => { const p = String(n || '').trim().split(' ')[0]; const c = p.charAt(0).toUpperCase() + p.slice(1).toLowerCase(); return /^[A-Za-zÀ-ÿ]{2,}$/.test(c) ? c : 'tudo bem'; };
const tel = norm(b.telefone || b.phone || b.whatsapp), nome = primeiro(b.nome || b.name), q = quando();
const t8 = fim8(tel);
const ja = new Set($('Estado dos leads').all().map((i) => fim8(i.json.telefone)).filter(Boolean));
const sair = new Set([...$('Saídas HT33').all(), ...$('Saídas ATM').all()].map((i) => fim8(i.json.telefone)).filter(Boolean));
const comp = new Set($('Compradores HT33').all().map((i) => fim8(i.json.telefone)).filter(Boolean));
let resultado = 'ISCA-01 enviada';
if (!tel) resultado = 'telefone inválido, sem envio';
else if (ja.has(t8)) resultado = 'já estava no fluxo, sem envio';
else if (tel !== TESTE && sair.has(t8)) resultado = 'pediu SAIR, sem envio';
else if (tel !== TESTE && comp.has(t8)) resultado = 'já comprou o HT33, sem envio';
const linhaEnt = [q, String(b.nome || ''), String(b.email || ''), tel || String(b.telefone || ''), String(b.profissao || ''), String(b.utm_source || ''), String(b.utm_medium || ''), String(b.utm_campaign || ''), String(b.utm_content || ''), String(b.sck || ''), resultado];
const planilha = [{ aba: 'ENTRADAS', valores: [linhaEnt] }];
if (resultado !== 'ISCA-01 enviada') return [{ json: { envio: null, planilha } }];
planilha.push({ aba: 'ISCA-01', valores: [[q, tel, nome, 'cm3', 'cadastro na página', 'enviada']] });
return [{ json: { planilha,
  envio: { messages: [{ from: FROM, to: tel, callbackData: 'ht33-isca-01', content: { templateName: 'ht33_isca_v2_01_u', language: 'pt_BR', templateData: { body: { placeholders: [nome] }, header: { type: 'DOCUMENT', mediaUrl: PDF, filename: 'Fluxograma da Holding Familiar.pdf' }, buttons: ['ISCA_JT', 'ISCA_QC', 'ISCA_CU'].map((x) => ({ type: 'QUICK_REPLY', parameter: x })) } } }], bulkId: 'ht33-isca-01' },
  estado: { telefone: tel, nome, origem: 'cm3', etapa: 'isca01', tentativa: 0, ultimo_envio: iso(), dia_mkt: '', aberta: 'nao', fim: 'nao', historico: 'ht33_isca_v2_01_u' } } }];
""".replace('%PDF%', PDF).replace('%TESTE%', open(os.path.expanduser('~/.config/infobip/teste_1203')).read().strip())

def wf_entrada():
    nodes = [
        {'name': 'Cadastro na página', 'type': 'n8n-nodes-base.webhook', 'typeVersion': 2.1, 'position': [0, 0], 'webhookId': '3e8b5c71-9a2d-4f6e-8c1b-5d7a9e2f4b60',
         'parameters': {'httpMethod': 'POST', 'path': HOOK_ENTRADA, 'authentication': 'none', 'responseMode': 'onReceived',
                        'options': {'allowedOrigins': '*'}}},
        ler_tabela('Estado dos leads', [220, 0], ESTADO),
        ler_tabela('Saídas HT33', [440, 0], SAIR_HT),
        ler_tabela('Saídas ATM', [660, 0], SAIR_ATM),
        ler_tabela('Compradores HT33', [880, 0], COMPRADORES),
        code('Decidir', [1100, 0], JS_ENTRADA),
        {'name': 'Manda a ISCA-01?', 'type': 'n8n-nodes-base.if', 'typeVersion': 2.2, 'position': [1320, 0],
         'parameters': {'conditions': {'options': {'caseSensitive': True, 'leftValue': '', 'typeValidation': 'loose'},
                        'conditions': [{'leftValue': '={{ !!$json.envio }}', 'operator': {'type': 'boolean', 'operation': 'true', 'singleValue': True}}], 'combinator': 'and'}}},
        http_ib('ISCA-01 (Infobip 7946)', [1540, -100], IB + '/whatsapp/1/message/template', '={{ JSON.stringify($json.envio) }}'),
        upsert('Entrar no fluxo', [1760, -100], COLS, 'Decidir'),
        code('Linhas da planilha', [1980, 0], "return $('Decidir').first().json.planilha.map((x) => ({ json: x }));"),
        anexar('Planilha FLUXO DA ISCA', [2200, 0]),
    ]
    con = liga(('Cadastro na página', 'Estado dos leads'), ('Estado dos leads', 'Saídas HT33'), ('Saídas HT33', 'Saídas ATM'), ('Saídas ATM', 'Compradores HT33'),
               ('Compradores HT33', 'Decidir'), ('Decidir', 'Manda a ISCA-01?'), ('ISCA-01 (Infobip 7946)', 'Entrar no fluxo'), ('Entrar no fluxo', 'Linhas da planilha'),
               ('Linhas da planilha', 'Planilha FLUXO DA ISCA'))
    con['Manda a ISCA-01?'] = {'main': [[{'node': 'ISCA-01 (Infobip 7946)', 'type': 'main', 'index': 0}], [{'node': 'Linhas da planilha', 'type': 'main', 'index': 0}]]}
    return {'name': '[holding-total-2026-11] FLUXO DA ISCA · ENTRADA DA PÁGINA cm3 (webhook) · Infobip 7946', 'nodes': nodes, 'connections': con, 'settings': {'executionOrder': 'v1'}}

if __name__ == '__main__':
    fs = [wf_botoes(), wf_retentativas(), wf_novos()]
    if sys.argv[1] == 'criar_entrada':
        print(req('POST', '/workflows', wf_entrada())['id']); sys.exit()
    if sys.argv[1] == 'atualizar_entrada':
        print(req('PUT', f'/workflows/{sys.argv[2]}', wf_entrada())['id']); sys.exit()
    if sys.argv[1] == 'atualizar_botoes':
        print(req('PUT', f'/workflows/{sys.argv[2]}', fs[0])['id']); sys.exit()
    if sys.argv[1] == 'criar':
        for w in fs: print(req('POST', '/workflows', w)['id'], w['name'])
    else:
        for wid, w in zip(sys.argv[2:5], fs): print(req('PUT', f'/workflows/{wid}', w)['id'], w['name'])
