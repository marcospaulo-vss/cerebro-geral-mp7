"""Liga o HT34 no sistema de mensageria (tela única do Seminário): tabela própria, plano inicial, fluxo de dados próprio e o cartão na tela de projetos.
Uso: python3 -I sobe_ht34.py [--plano]   (--plano regrava as chaves do plano.py; sem ele, só cria o que falta e atualiza o fluxo)
Não mexe em nenhum fluxo do Seminário. Nada aqui envia mensagem. A tela em si sobe pelo sobe_painel.py do Seminário."""
import json, os, secrets, sys, time, urllib.request, urllib.error, urllib.parse
sys.dont_write_bytecode = True
D = os.path.dirname(os.path.abspath(__file__)); H = os.path.expanduser
SEM = os.path.join(D, '../../../elaine/sem-07-2026-12/painel'); sys.path.insert(0, D); import plano
K = open(H('~/.config/n8n/api_key')).read().strip(); N = 'https://n8n.grupoparticipa.app.br/api/v1'
ACESSO, PROJETO, NOME_TAB, FLUXO = 'Jug3CxLxO5WnzYq2', '978PYIAI4Q7wqt9k', 'ht34_painel', '[holding-total-2026-12] PAINEL · dados'
kp = H('~/.config/painel/ht34')
if not os.path.exists(kp): open(os.open(kp, os.O_CREAT | os.O_WRONLY, 0o600), 'w').write(secrets.token_hex(12))
CH = open(kp).read().strip()

def api(m, c, b=None):
    r = urllib.request.Request(N + c, data=json.dumps(b).encode() if b is not None else None, method=m, headers={'X-N8N-API-KEY': K, 'Content-Type': 'application/json'})
    try:
        with urllib.request.urlopen(r, timeout=60) as x:
            t = x.read(); return json.loads(t) if t else {}
    except urllib.error.HTTPError as e: print(m, c, e.code, e.read().decode()[:500]); raise

# 1) tabela do HT34 (chave, valor, quando), igual à do Seminário
tabs = api('GET', '/data-tables?limit=100')['data']; tb = next((t['id'] for t in tabs if t['name'] == NOME_TAB), None)
if not tb:
    tb = api('POST', '/data-tables', {'name': NOME_TAB, 'projectId': PROJETO, 'columns': [{'name': 'chave', 'type': 'string'}, {'name': 'valor', 'type': 'string'}, {'name': 'quando', 'type': 'string'}]})['id']; print('tabela criada', tb)

def grava(tab, chave, valor):
    f = urllib.parse.quote(json.dumps({'type': 'and', 'filters': [{'columnName': 'chave', 'condition': 'eq', 'value': chave}]}))
    api('DELETE', f'/data-tables/{tab}/rows/delete?filter={f}')
    api('POST', f'/data-tables/{tab}/rows', {'data': [{'chave': chave, 'valor': valor, 'quando': str(int(time.time() * 1000))}]})

# 2) plano inicial (só com --plano ou se a tabela está vazia)
vazia = not api('GET', f'/data-tables/{tb}/rows?limit=1')['data']
if '--plano' in sys.argv or vazia:
    for k, v in plano.chaves().items(): grava(tb, k, json.dumps(v, ensure_ascii=False))
    print('plano gravado:', ', '.join(plano.chaves()))

# 3) fluxo de dados do HT34: confere a sessão (mesmo login do sistema), junta a tabela do HT34 com o agrega.js e responde
def no(i, nome, tipo, v, p, y=0, **k): return {'id': f'00000000-0000-4000-9340-{i:012d}', 'name': nome, 'type': 'n8n-nodes-base.' + tipo, 'typeVersion': v, 'position': [220 * (i % 100), y], 'parameters': p, **k}
rl = lambda t: {'__rl': True, 'mode': 'id', 'value': t}
dt = lambda i, nome, t, y=0: no(i, nome, 'dataTable', 1.1, {'resource': 'row', 'operation': 'get', 'dataTableId': rl(t), 'returnAll': True}, y, executeOnce=True, alwaysOutputData=True)
js = lambda i, nome, code, y=0: no(i, nome, 'code', 2, {'mode': 'runOnceForAllItems', 'jsCode': code}, y)
sch = [{'id': k, 'displayName': k, 'required': False, 'defaultMatch': False, 'display': True, 'type': 'string', 'canBeUsedToMatch': True} for k in ('chave', 'valor', 'quando')]
guarda = no(12, 'Guardar resumo', 'dataTable', 1.1, {'resource': 'row', 'operation': 'upsert', 'dataTableId': rl(tb), 'matchType': 'allConditions', 'filters': {'conditions': [{'keyName': 'chave', 'condition': 'eq', 'keyValue': '={{ $json.chave }}'}]}, 'columns': {'mappingMode': 'defineBelow', 'value': {k: '={{ $json.%s }}' % k for k in ('chave', 'valor', 'quando')}, 'matchingColumns': [], 'schema': sch}, 'options': {}}, 200)
se = lambda i, nome, expr, y=0: no(i, nome, 'if', 2.2, {'conditions': {'options': {'caseSensitive': True, 'typeValidation': 'loose', 'version': 2}, 'combinator': 'and', 'conditions': [{'id': '1', 'leftValue': expr, 'rightValue': True, 'operator': {'type': 'boolean', 'operation': 'true', 'singleValue': True}}]}, 'options': {}}, y)
hd = {'responseHeaders': {'entries': [{'name': 'Content-Type', 'value': 'application/json; charset=utf-8'}, {'name': 'Access-Control-Allow-Origin', 'value': '*'}, {'name': 'Cache-Control', 'value': 'no-store'}]}}
resp = lambda i, nome, corpo, y=0, cod=None: no(i, nome, 'respondToWebhook', 1.4, {'respondWith': 'text', 'responseBody': corpo, 'options': {**hd, **({'responseCode': cod} if cod else {})}}, y)
SESS = open(SEM + '/acesso/sessao.js').read().replace('CHAVE_ANTIGA', CH).replace('PEDIDO', 'Pedido do painel')
LIB = open(SEM + '/revisao_lib.js').read().replace('const ONB = {}; /*ONB*/', 'const ONB = {};').replace('const VC = {}; /*VC*/', 'const VC = {};')
AGR = open(SEM + '/agrega.js').read().replace('/*LIB*/', LIB)
# números dos fluxos a partir do roteador da Hotmart (tabela ht34_leads): só contagens saem daqui
CONTA = r"""
try {
  const PROD = %s;
  const __L = $('Leads Hotmart').all().map(x => x.json).filter(x => x.email && (!PROD.length || PROD.includes(String(x.produto_id))));
  if (__o.ht && __L.length) {
    const f = __o.ht.funil, por = {}, ent = {}, vd = {};
    __L.forEach(x => { por[x.fluxo] = (por[x.fluxo] || 0) + 1; String(x.passou || '').split(',').filter(Boolean).forEach(p => ent[p] = (ent[p] || 0) + 1);
      if (x.comprou === '1' && x.compra_em) vd[x.compra_em] = (vd[x.compra_em] || 0) + 1; });
    f.checkout = __L.length; f.compras = __L.filter(x => x.comprou === '1').length; __o.ht.vendasDia = vd; __o.ht.leituras.hotmart = true;
    __o.ht.fluxos.forEach(fl => { if (fl.id === 'isca' || fl.id === 'indica') return;
      fl.n = { ent: ent[fl.id] || 0, no: por[fl.id] || 0, conv: ['compra', 'ativa'].includes(fl.id) ? 0 : __L.filter(x => x.comprou === '1' && String(x.passou).split(',').includes(fl.id)).length, sai: 0 };
      fl.n.sai = Math.max(0, fl.n.ent - fl.n.no - fl.n.conv); });
  }
} catch (e) { __o.alertas = (__o.alertas || []).concat([{ n: 'atencao', t: 'Contagem da Hotmart: ' + e.message }]); }
""" % json.dumps(plano.HOTMART_PRODUTOS)
# o HT34 ainda não tem coleta de e-mail nem de templates: esses avisos de "sem leitura" não valem para ele
JUNTAR = ('const __r = (function () {\n' + AGR + '\n})();\nconst __o = JSON.parse(__r[0].json.valor);\n'
          "__o.alertas = (__o.alertas || []).filter(a => !/sem leitura ainda|não foram aprovadas/.test(a.t)); __o.projeto = 'ht34';\n"
          "const __h = $('Painel guardado').all().find(x => x.json.chave === 'ht'); __o.ht = __h ? JSON.parse(__h.json.valor) : null;\n"
          + CONTA +
          "const __i = $('Painel guardado').all().find(x => x.json.chave === 'isca'); __o.isca = __i ? JSON.parse(__i.json.valor) : null;\n"
          "const __l = $('Painel guardado').all().find(x => x.json.chave === 'l360'); __o.l360 = __l ? JSON.parse(__l.json.valor) : null; if (__o.l360 && __o.l360.isca) __o.isca = __o.l360.isca;\n"
          "const __ac = $('Painel guardado').all().find(x => x.json.chave === 'acht'); __o.acht = __ac ? JSON.parse(__ac.json.valor) : null;\n"
          "const __rc = $('Painel guardado').all().find(x => x.json.chave === 'recht'); __o.recht = __rc ? JSON.parse(__rc.json.valor) : null;\n"
          "const __av = $('Painel guardado').all().find(x => x.json.chave === 'ativ34'); __o.ativ34 = __av ? JSON.parse(__av.json.valor) : null;\n"
          "const __ev = $('Painel guardado').all().find(x => x.json.chave === 'evt34'); __o.evt34 = __ev ? JSON.parse(__ev.json.valor) : null;\n"
          "if (__o.ht && __o.l360) { const f = __o.ht.funil, l = __o.l360; for (const k of ['pagina', 'isca01', 'tocou', 'checkout', 'compras', 'grupo', 'checkin', 'ativados', 'pagNao', 'pagSim', 'semPag']) f[k] = l[k] || 0; Object.assign(__o.ht.leituras, { pagina: true, hotmart: true, sendflow: true, obvio: true }); }\n"
          "if (__o.ht && __o.isca) { if (!__o.l360) { __o.ht.funil.pagina = __o.isca.entradas; __o.ht.leituras.pagina = true; } const fi = __o.ht.fluxos.find(f => f.id === 'isca'); if (fi) { const m = __o.isca.msgs || {}, b = __o.isca.botoes || {}; fi.n = { ent: m['ISCA-01'] || 0, no: 0, conv: (b.ISCA_JT_EXPLICA || 0) + (b.ISCA_QC_EXPLICA || 0), sai: (b.ISCA_CU_FIM || 0) + (b.ISCA_FAM_AGORA || 0) }; } }\n"
          '__r[0].json.valor = JSON.stringify(__o);\nreturn __r;')
DES = {'copias': {}, 'vc': {}, 'pendAC': [], 'noAr': {}, 'conteudo': {'rot': [], 'pauta': [], 'oferta': {}, 'pub': {}, 'prazos': []}, 'modelos': {}, 'versoes': {}, 'setembro': [], 'api': {}, 'emails': [], 'docs': {},
       'planilha': 'https://drive.google.com/drive/folders/1VgiadllU4qmr-6LTCFTOs9HRRoHo56p4'}
DES['api'] = plano.desenho()
sys.path.insert(0, os.path.join(D, '../pecas')); import painel_copias  # as 23 copies prontas (docs no Drive): texto, arte e HTML na gaveta de cada peça
DES['copias'] = painel_copias.copias(); DES['docs'] = painel_copias.docs()
w = no(0, 'Pedido do painel', 'webhook', 2.1, {'httpMethod': 'POST', 'path': 'painel-seminario-dados-ht34', 'authentication': 'none', 'responseMode': 'responseNode', 'options': {}}, webhookId='9a7e3f10-34d1-4c2b-8e5f-3a4d0a7e0001')
la = dt(1, 'Ler acesso', ACESSO)
ch = js(2, 'Chave certa?', SESS + "\nreturn [{ json: { ok: !!(eu || chave), fluxo: b.fluxo === '1', grupos: b.grupos === '1', tabelas: b.tabelas === '1' } }];")
i1 = se(3, 'Pode ver?', '={{ $json.ok }}')
i2 = se(4, 'Quer o desenho?', "={{ $('Chave certa?').first().json.fluxo }}", -500)
i3 = se(5, 'Quer os grupos?', "={{ $('Chave certa?').first().json.grupos }}", -700)
i4 = se(6, 'Quer as tabelas?', "={{ $('Chave certa?').first().json.tabelas }}", -900)
pg = dt(7, 'Painel guardado', tb, 200)
LD = next((t['id'] for t in tabs if t['name'] == 'ht34_leads'), None) or tb  # tabela do roteador (sobe_roteador.py)
lh = dt(8, 'Leads Hotmart', LD, 200)
vaz = [js(20 + i, n, 'return [];', 200) for i, n in enumerate(('Envios', 'Cliques', 'Sairam', 'Grupo', 'Entregas', 'Revisao'))]
for v in vaz: v['alwaysOutputData'] = True
ag = js(11, 'Juntar', JUNTAR, 200)
r1 = resp(13, 'Responder', "={{ $('Juntar').first().json.valor }}", 200)
r2 = resp(14, 'Responder desenho', json.dumps(DES, ensure_ascii=False), -500)
r3 = resp(15, 'Responder grupos', '{"grupos":{}}', -700)
r4 = resp(16, 'Responder tabelas', '{"vazio":1}', -900)
r5 = resp(17, 'Sem acesso', '{"erro":"chave"}', -320, 403)
nos = [w, la, ch, i1, i2, i3, i4, pg, lh] + vaz + [ag, guarda, r1, r2, r3, r4, r5]
L = lambda a, b: {'node': b['name'], 'type': 'main', 'index': 0}
c = {w['name']: {'main': [[L(w, la)]]}, la['name']: {'main': [[L(la, ch)]]}, ch['name']: {'main': [[L(ch, i1)]]},
     i1['name']: {'main': [[L(i1, i2)], [L(i1, r5)]]}, i2['name']: {'main': [[L(i2, r2)], [L(i2, i3)]]}, i3['name']: {'main': [[L(i3, r3)], [L(i3, i4)]]},
     i4['name']: {'main': [[L(i4, r4)], [L(i4, pg)]]}, pg['name']: {'main': [[L(pg, lh)]]}, lh['name']: {'main': [[L(lh, vaz[0])]]}, ag['name']: {'main': [[L(ag, guarda), L(ag, r1)]]}}
for a, b in zip(vaz, vaz[1:] + [ag]): c[a['name']] = {'main': [[L(a, b)]]}
S = {'executionOrder': 'v1', 'timezone': 'America/Sao_Paulo', 'saveDataSuccessExecution': 'none', 'saveExecutionProgress': False}
ja = {x['name']: x['id'] for x in api('GET', '/workflows?limit=250')['data']}
bd = {'name': FLUXO, 'nodes': nos, 'connections': c, 'settings': S}
r = api('PUT', '/workflows/' + ja[FLUXO], bd) if FLUXO in ja else api('POST', '/workflows', bd)
api('POST', f"/workflows/{r['id']}/activate"); print('fluxo', r['id'], FLUXO)

# 4) tela de projetos: HT34 ativo, HT33 vai para os antigos
grava(ACESSO, 'proj:ht34', json.dumps({'id': 'ht34', 'nome': 'Holding Total', 'sub': 'Prof. Marcio · HT34', 'datas': '18 a 20/12 · 10h', 'status': 'ativo', 'cor': '#FB7D04', 'link': '', 'logo': '', 'marca': 'ht', 'ordem': 2}, ensure_ascii=False))
grava(ACESSO, 'proj:ht33', json.dumps({'id': 'ht33', 'nome': 'Holding Total 33', 'sub': 'Prof. Marcio · HT33', 'datas': '20 a 22/11', 'status': 'antigo', 'cor': '#C9A227', 'link': 'https://docs.google.com/spreadsheets/d/1z8TQ50Kv2KgT8aH_fbNBwzWPfBSErAclUk2i6l37UZg/edit', 'logo': '', 'marca': 'ht', 'ordem': 11}, ensure_ascii=False))
print('tela de projetos: HT34 ativo, HT33 nos antigos')

# 5) coleta da planilha de MENSAGERIA do HT34 (criada em 27/11), igual à do Seminário, a cada 10 minutos.
#    Grava as chaves planilha, metas, saúde e cliques na tabela do HT34; listas, lives, materiais, verba e números só se a aba tiver algo
#    (senão fica o que veio do plano.py). Etapas da planilha do HT34: OFERTA, VALOR, METEÓRICO e COMPRADORES.
MENS = plano.PLANILHA
PONTE = open(H('~/.config/planilha/ponte')).read().split()[0]; REM = open(H('~/.config/infobip/remetente_7946')).read().strip()
IBU = 'https://8k6q23.api-us.infobip.com'; IB = {'id': 'i5lX6ZNnCHVFmhTb', 'name': 'Infobip'}; PC = {'httpCustomAuth': {'id': 'xvWcVinCLH1kvvKn', 'name': 'Ponte planilhas'}}
FAIXA = {'CONFIG': 'A20:B30', 'LISTAS': 'A5:J64', 'VERBA': 'A5:J9', 'LIVES': 'A5:H40', 'MATERIAIS': 'A5:F60', 'NÚMEROS': 'A5:H40'}
def ponte(i, nome, op, faixa): return no(i, nome, 'httpRequest', 4.2, {'method': 'POST', 'url': PONTE, 'authentication': 'genericCredentialType', 'genericAuthType': 'httpCustomAuth', 'sendBody': True, 'specifyBody': 'json',
    'jsonBody': json.dumps({'op': op, 'id': MENS, 'intervalo': faixa}), 'options': {'timeout': 120000}}, 400, credentials=PC, executeOnce=True, onError='continueRegularOutput')
def ib(i, nome, url): return no(i, nome, 'httpRequest', 4.2, {'method': 'GET', 'url': url, 'authentication': 'genericCredentialType', 'genericAuthType': 'httpHeaderAuth', 'options': {'timeout': 20000, 'response': {'response': {'neverError': True}}}}, 400,
    credentials={'httpHeaderAuth': IB}, executeOnce=True, onError='continueRegularOutput')
CAN = ('API', 'E-MAIL', 'GRUPO')  # LIGAÇÃO e SMS saíram do HT34 em 15/12 (abas apagadas)
cn = [no(100, 'A cada 10 minutos', 'scheduleTrigger', 1.2, {'rule': {'interval': [{'field': 'cronExpression', 'expression': '3,13,23,33,43,53 * * * *'}]}}, 400)]
cn += [ponte(101 + i, 'Planilha ' + a, 'ler', f"'{a}'!" + FAIXA.get(a, 'A5:AH420')) for i, a in enumerate(CAN + tuple(FAIXA))]
cn += [ponte(120 + i, 'Links ' + a, 'formulas', f"'{a}'!G5:AH420") for i, a in enumerate(CAN)]
cn += [no(126, 'Cliques Switchy', 'httpRequest', 4.2, {'method': 'POST', 'url': 'https://graphql.switchy.io/v1/graphql', 'authentication': 'genericCredentialType', 'genericAuthType': 'httpHeaderAuth', 'sendBody': True, 'specifyBody': 'json',
        'jsonBody': json.dumps({'query': 'query{links(where:{domain:{_eq:"o.holdingtotal.com.br"}},limit:400,order_by:{createdDate:desc}){id clicks}}'}), 'options': {'timeout': 30000, 'response': {'response': {'neverError': True}}}}, 400,
        credentials={'httpHeaderAuth': {'id': 'bx2CVtR8WT2xeclF', 'name': 'Switchy API (Api-Authorization)'}}, executeOnce=True, onError='continueRegularOutput'),
       ib(127, 'Qualidade do número', f'{IBU}/whatsapp/1/senders/quality?senders={REM}'), ib(128, 'Saldo', IBU + '/account/1/balance')]
isc = ponte(129, 'Isca RESUMO', 'ler', "'RESUMO'!A4:C42"); isc['parameters']['jsonBody'] = json.dumps({'op': 'ler', 'id': plano.PLANILHA_ISCA, 'intervalo': "'RESUMO'!A4:C42"}); cn.append(isc)
ETAPAS = 'OFERTA|VALOR|ONDA \\d|METEÓRICO|SEGREDOS|VÍDEO|AÇÃO|WEBINÁRIO 2027|ATIVAÇÃO|COMPRADORES|ISCA|RECUP CHECKOUT|INDICAÇÃO|CONFIRMAÇÃO|RECUP ATIVAÇÃO|VÉSPERA|DIA \\d'
LENTA = open(SEM + '/coleta_lenta.js').read()
assert LENTA.count('CPL \\d|RECUPERAÇÃO|AQUECIMENTO(?: \\d)?|CAPTAÇÃO|FALTAM \\d') == 1 and LENTA.count('(RECUPERAÇÃO|AQUECIMENTO(?: \\d)?|CAPTAÇÃO|FALTAM \\d)') == 1, 'coleta_lenta.js mudou: rever as etapas'
LENTA = LENTA.replace('CPL \\d|RECUPERAÇÃO|AQUECIMENTO(?: \\d)?|CAPTAÇÃO|FALTAM \\d', ETAPAS).replace('(RECUPERAÇÃO|AQUECIMENTO(?: \\d)?|CAPTAÇÃO|FALTAM \\d)', '(' + ETAPAS + ')')
LENTA = LENTA.replace("['API', 'E-MAIL', 'GRUPO', 'LIGAÇÃO', 'SMS']", "['API', 'E-MAIL', 'GRUPO']")
import patch_coleta_dias; LENTA = LENTA.replace(patch_coleta_dias.A, patch_coleta_dias.A + patch_coleta_dias.NORM, 1)  # seções DIA n · AO VIVO, PRÉ-EVENTO etc. (18/12)
ENR = r'''// HT34 (15/12): campos do vigia e do casamento em cada peça: motivo de NÃO ENVIADO, ID na ferramenta, custo estimado e real, sinal do vigia
try { const P = __r.find(x => x.json.chave === 'planilha'); if (P) { const v = JSON.parse(P.json.valor), C = { GRUPO: [30, 31, 32, 33], API: [21, 22, 23, 24], 'E-MAIL': [28, 29, 30, 31] }, R = {};
  const nm = (x) => { let t = String(x ?? '').replace(/[^\d,.-]/g, ''); if (!t) return ''; t = /,\d{1,2}$/.test(t) ? t.replace(/\./g, '').replace(',', '.') : t.replace(/[.,](?=\d{3}(\D|$))/g, '').replace(',', '.'); return Number(t) || 0; };
  for (const n of Object.keys(C)) { const j = $('Planilha ' + n).first().json; R[n] = j.ok ? j.r || [] : []; }
  for (const l of v.linhas) { const row = (R[l.canal] || [])[l.linha - 5], c = C[l.canal]; if (!row || !c) continue; const s = (k) => String(row[k] ?? '').trim();
    if (/^motivo:/i.test(s(8))) { l.motivo = s(8).replace(/^motivo:\s*/i, '').slice(0, 200); delete l.env; }
    if (s(c[0])) l.idf = s(c[0]).slice(0, 200); const ce = nm(row[c[1]]), cr = nm(row[c[2]]); if (ce !== '') l.cest = ce; if (cr !== '') l.creal = cr; if (s(c[3])) l.vigia = s(c[3]).slice(0, 160); }
  P.json.valor = JSON.stringify(v); } } catch (e) {}
'''
LENTA = ('const __r = (function () {\n' + LENTA + '\n})();\n'
         "const __q = String(Date.now()); try { const rr = $('Isca RESUMO').first().json; if (rr.ok) { const msgs = {}, botoes = {}; let ent = 0, bt = false;\n"
         "  for (const l of rr.r || []) { if (l[0] === 'BOTÃO') { bt = true; continue; } if (l[0] === 'ENTRADAS DA PÁGINA') { ent = Number(l[1]) || Number(l[2]) || 0; continue; } if (!l[0] || l[0] === 'MENSAGEM') continue; if (bt) botoes[l[1]] = Number(l[2]) || 0; else msgs[l[0]] = Number(l[2]) || 0; }\n"
         "  __r.push({ json: { chave: 'isca', valor: JSON.stringify({ msgs, botoes, entradas: ent }), quando: __q } }); } } catch (e) {}\n"
         + ENR + "return __r.filter(x => { if (!['listas', 'lives', 'materiais', 'verba', 'numeros'].includes(x.json.chave)) return true; try { const v = JSON.parse(x.json.valor); return Array.isArray(v) ? v.length > 0 : v && Object.keys(v).length > 0; } catch (e) { return false; } });")
cn += [js(130, 'Resumo da planilha e dos links', LENTA, 400), dict(guarda, id='00000000-0000-4000-9340-000000000131', name='Guardar planilha e saúde', position=[220 * 31, 400])]
cc = {}
for a, b in zip(cn, cn[1:]): cc[a['name']] = {'main': [[{'node': b['name'], 'type': 'main', 'index': 0}]]}
FC = '[holding-total-2026-12] PAINEL · coleta'
bc = {'name': FC, 'nodes': cn, 'connections': cc, 'settings': S}
rc = api('PUT', '/workflows/' + ja[FC], bc) if FC in ja else api('POST', '/workflows', bc)
api('POST', f"/workflows/{rc['id']}/activate"); print('coleta', rc['id'], FC, 'planilha', MENS)
