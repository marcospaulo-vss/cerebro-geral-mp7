"""LEADS 360 do HT34: uma linha por lead, juntando o que já existe, a cada 15 minutos (8h às 23h).
Lê (nunca escreve): FLUXO DA ISCA (entradas da página, cada API enviada, cada toque em botão) e a planilha de vendas do Victor
(Transações, Vendas Aprovadas com "Entrou no grupo?", Checkin Obvio). Escreve só na planilha LEADS 360 (pasta de acesso restrito)
e guarda as contagens do funil na tabela do painel (chave l360). Nada aqui envia mensagem. Dado de lead fica só nas planilhas.
Uso: python3 -I sobe_leads360.py"""
import json, os, sys, urllib.request, urllib.error
sys.dont_write_bytecode = True
D = os.path.dirname(os.path.abspath(__file__)); H = os.path.expanduser; sys.path.insert(0, D); import plano
K = open(H('~/.config/n8n/api_key')).read().strip(); N = 'https://n8n.grupoparticipa.app.br/api/v1'
PONTE = open(H('~/.config/planilha/ponte')).read().split()[0]; PC = {'httpCustomAuth': {'id': 'xvWcVinCLH1kvvKn', 'name': 'Ponte planilhas'}}
L360, VENDAS, ISCA, TAB = plano.PLANILHA_LEADS360, plano.PLANILHA_VENDAS, plano.PLANILHA_ISCA, 'B7zmhvoUBbLXlacL'
PAGS, ATIV = plano.PLANILHA_PAGINAS, plano.PLANILHA_ATIVACAO
FLUXO = '[holding-total-2026-12] LEADS 360 · planilha e funil'

def api(m, c, b=None):
    r = urllib.request.Request(N + c, data=json.dumps(b).encode() if b is not None else None, method=m, headers={'X-N8N-API-KEY': K, 'Content-Type': 'application/json'})
    try:
        with urllib.request.urlopen(r, timeout=60) as x:
            t = x.read(); return json.loads(t) if t else {}
    except urllib.error.HTTPError as e: print(m, c, e.code, e.read().decode()[:500]); raise

def no(i, nome, tipo, v, p, y=0, **k): return {'id': f'00000000-0000-4000-9342-{i:012d}', 'name': nome, 'type': 'n8n-nodes-base.' + tipo, 'typeVersion': v, 'position': [200 * (i % 100), y], 'parameters': p, **k}
def ler(i, nome, sid, faixa): return no(i, nome, 'httpRequest', 4.2, {'method': 'POST', 'url': PONTE, 'authentication': 'genericCredentialType', 'genericAuthType': 'httpCustomAuth', 'sendBody': True, 'specifyBody': 'json',
    'jsonBody': json.dumps({'op': 'ler', 'id': sid, 'intervalo': faixa}), 'options': {'timeout': 120000}}, credentials=PC, executeOnce=True, onError='continueRegularOutput')

MSGS = ['ISCA-01', 'ISCA-01-R24', 'ISCA-01-R48', 'JT-01', 'JT-01-R24', 'JT-01-R48', 'JT-02', 'JT-DUVIDA', 'QC-01', 'QC-01-R24', 'QC-01-R48', 'QC-02', 'QC-DUVIDA',
        'CU-01', 'CU-01-R24', 'CU-01-R48', 'CU-FAM', 'CU-FAM-R24', 'CU-FAM-R48', 'CU-CONTATO', 'CU-FIM']
nos = [no(0, 'A cada 15 minutos', 'scheduleTrigger', 1.2, {'rule': {'interval': [{'field': 'cronExpression', 'expression': '7,22,37,52 8-23 * * *'}]}})]
nos += [ler(1, 'Entradas', ISCA, "'ENTRADAS'!A2:K5000"), ler(2, 'Cliques', ISCA, "'CLIQUES'!A2:F8000")]
nos += [ler(10 + i, 'Msg ' + m, ISCA, f"'{m}'!A2:F5000") for i, m in enumerate(MSGS)]
nos += [ler(43, 'Páginas', PAGS, "'Leads'!A2:N8000"), ler(44, 'Ativação', ATIV, "'Compradores HT 34'!A2:S2000"), ler(45, 'Ativação painel', ATIV, "'DASHBOARD'!A4:K14")]
nos += [ler(40, 'Transações', VENDAS, "'Transações'!A2:Y5000"), ler(41, 'Vendas', VENDAS, "'Vendas Aprovadas'!A2:AH5000"), ler(42, 'Checkin', VENDAS, "'Checkin Obvio'!A2:F5000")]

MONTAR = r"""
const MSGS = %s, L360 = %s, DESDE = Date.parse('2026-11-23T18:00:00Z');
const R = (n) => { try { const j = $(n).first().json; return j.ok ? (j.r || []) : null; } catch (e) { return null; } };
const f8 = (t) => String(t || '').replace(/\D/g, '').slice(-8);
const em = (e) => String(e || '').trim().toLowerCase();
const dt = (s) => { const m = String(s || '').match(/(\d{2})\/(\d{2})\/(\d{4})[ ,]*(\d{2}):(\d{2})/); return m ? Date.parse(`${m[3]}-${m[2]}-${m[1]}T${m[4]}:${m[5]}:00-03:00`) : NaN; };
const L = new Map(), porEm = new Map();
const lead = (tel, mail) => { const k8 = f8(tel), e = em(mail); let x = (k8 && L.get(k8)) || (e && porEm.get(e)); if (!x) { x = { k: k8 || e, ent: '', ts: 0, nome: '', email: '', tel: '', prof: '', orig: '', perfil: '', apis: [], bots: [], chk: '', comp: '', cdata: '', grupo: '', ci: '', pag: false }; if (!x.k) return null; L.set(x.k, x); } if (k8 && !L.has(k8)) L.set(k8, x); if (e && !porEm.has(e)) porEm.set(e, x); return x; };
const fontes = {};
// 1) quem se inscreveu na página desde 23/11 (FLUXO DA ISCA · ENTRADAS)
const ent = R('Entradas'); fontes.pagina = !!ent;
for (const r of ent || []) { const t = dt(r[0]); if (!(t >= DESDE)) continue; const x = lead(r[3], r[2]); if (!x) continue; if (!x.ts || t < x.ts) { x.ts = t; x.ent = String(r[0]).replace(',', ''); }
  x.pag = true; x.nome = x.nome || r[1]; x.email = x.email || r[2]; x.tel = x.tel || r[3]; x.prof = x.prof || r[4]; x.orig = x.orig || [r[5], r[7]].filter(Boolean).join(' / '); }
// 1b) inscritos de todas as páginas (planilha de leads das páginas, aba Leads), desde 23/11; linha de teste fica fora
const pgs = R('Páginas'); fontes.paginas = !!pgs; const paginas = {};
for (const r of pgs || []) { if (/^(sim|true|x|1)$/i.test(String(r[13] || '').trim())) continue; const t = dt(r[1]); if (!(t >= DESDE)) continue; const x = lead(r[5], r[4]); if (!x) continue; const pn = String(r[2] || '?').toUpperCase(); paginas[pn] = (paginas[pn] || 0) + 1;
  if (!x.ts || t < x.ts) { x.ts = t; x.ent = String(r[1]).replace(',', ''); } x.pag = true; x.nome = x.nome || r[3]; x.email = x.email || r[4]; x.tel = x.tel || r[5]; x.prof = x.prof || r[6]; if (!x.orig) x.orig = [pn, r[7], r[8]].filter(Boolean).join(' / '); }
// 2) vendas (planilha do Victor): checkout, compra, grupo e check-in
const tr = R('Transações'); fontes.checkout = !!tr;
for (const r of tr || []) { const x = lead(String(r[4] || '') + String(r[5] || ''), r[3]); if (!x) continue; x.nome = x.nome || r[1]; x.email = x.email || r[3]; x.tel = x.tel || (String(r[4] || '') + String(r[5] || '')); x.chk = [r[17], r[18]].filter(Boolean).join(' · ') || 'checkout'; }
const ve = R('Vendas'); fontes.vendas = !!ve;
for (const r of ve || []) { if (!r[3] && !r[5]) continue; const x = lead(String(r[4] || '') + String(r[5] || ''), r[3]); if (!x) continue; x.nome = x.nome || r[1]; x.email = x.email || r[3]; x.tel = x.tel || (String(r[4] || '') + String(r[5] || '')); x.comp = 'SIM'; x.cdata = String(r[0] || '').slice(0, 10); x.grupo = String(r[31] || '').trim(); if (!x.chk) x.chk = 'aprovada'; }
const ck = R('Checkin'); fontes.checkin = !!ck;
for (const r of ck || []) { if (!r[2] && !r[3]) continue; const x = lead(r[3], r[2]); if (x) x.ci = 'SIM'; }
// 2b) controle de ativação da equipe (aba Compradores HT 34): responsável e ativação completa de cada comprador
const at = R('Ativação'); fontes.ativacao = !!at;
for (const r of at || []) { if (!r[3] && !r[4]) continue; const x = L.get(f8(r[4])) || porEm.get(em(r[3])); if (!x) continue; x.resp = String(r[10] || ''); x.ativ = String(r[17] || ''); }
const dp = R('Ativação painel') || []; const ativ = { pub: dp.filter((l) => /^(Compradores|Sócios|Geral)$/.test(l[0])).map((l) => l.slice(0, 10)), ativadores: [] };
{ let na = false; for (const l of dp) { if (l[0] === 'Por ativador') { na = true; continue; } if (na && l[0]) ativ.ativadores.push(l.slice(0, 10)); } }
// 3) APIs e botões (FLUXO DA ISCA): só de quem já está na lista
const tem = (tel) => L.get(f8(tel));
for (const m of MSGS) { for (const r of R('Msg ' + m) || []) { if (/espera|nada enviado/i.test(String(r[5] || ''))) continue; const x = tem(r[1]); if (x && !x.apis.includes(m)) x.apis.push(m); } }
for (const r of R('Cliques') || []) { const x = tem(r[1]); if (!x) continue; x.bots.push(r[2]); if (!x.perfil && /^(Já trabalho|Quero começar|Só curiosidade)$/.test(r[2])) x.perfil = r[2]; }
// 3b) números do fluxo da isca só do HT34 (desde 23/11, 15h): a planilha RESUMO soma o HT33 desde 16/11
const isca = { msgs: {}, botoes: {}, entradas: 0, desde: '23/11 15h' };
for (const r of ent || []) if (dt(r[0]) >= DESDE) isca.entradas++;
for (const m of MSGS) isca.msgs[m] = (R('Msg ' + m) || []).filter((r) => dt(r[0]) >= DESDE && !/espera|nada enviado/i.test(String(r[5] || ''))).length;
for (const r of R('Cliques') || []) if (dt(r[0]) >= DESDE && r[3]) isca.botoes[r[3]] = (isca.botoes[r[3]] || 0) + 1;
fontes.isca = !!ent;
// 4) linhas
const vistos = new Set(), ls = [...L.values()].filter((x) => !vistos.has(x) && vistos.add(x));
const sit = (x) => x.ci ? '✅ Ativado (check-in feito)' : x.comp ? (/sim/i.test(x.grupo) ? '🟡 Comprou, falta o check-in' : '🟡 Comprou, falta grupo e check-in') : x.chk ? '🔴 Foi ao checkout e não comprou' : x.apis.length ? '⚪ Recebeu API, não comprou' : '⚪ Inscrito, não comprou';
ls.sort((a, b) => (b.ts || 0) - (a.ts || 0));
const linhas = ls.map((x) => [sit(x), x.ent || '(sem página)', x.nome, x.email, x.tel, x.prof, x.orig, x.perfil, x.apis.join(', '), x.apis.length, x.apis[x.apis.length - 1] || '', [...new Set(x.bots)].join(', '), x.chk, x.comp || 'NÃO', x.cdata, x.comp ? (x.grupo || '?') : '', x.ci || (x.comp ? 'NÃO' : ''), x.resp || '', x.ativ || '']);
// 5) funil
const pg = ls.filter((x) => x.pag), c = (f, a = ls) => a.filter(f).length;
const f = { pagina: pg.length, isca01: c((x) => x.apis.includes('ISCA-01'), pg), tocou: c((x) => x.bots.length > 0, pg), checkout: c((x) => !!x.chk), compras: c((x) => x.comp === 'SIM'),
  grupo: c((x) => x.comp === 'SIM' && /sim/i.test(x.grupo)), checkin: c((x) => !!x.ci && x.comp === 'SIM'), ativados: c((x) => !!x.ci && x.comp === 'SIM' && /sim/i.test(x.grupo)), pagNao: c((x) => x.comp !== 'SIM', pg), pagSim: c((x) => x.comp === 'SIM', pg), semPag: c((x) => x.comp === 'SIM' && !x.pag) };
const apis = {}; for (const m of MSGS) apis[m] = c((x) => x.apis.includes(m)); const perfis = {}; for (const x of pg) if (x.perfil) perfis[x.perfil] = (perfis[x.perfil] || 0) + 1;
const P = (a, b) => b ? Math.round(100 * a / b) + '%%' : '';
const agora = new Date(Date.now() - 3 * 3600e3).toISOString().replace('T', ' ').slice(0, 16);
const res = [['Se inscreveram na página', f.pagina, ''], ['Receberam a 1ª API (fluxograma)', f.isca01, P(f.isca01, f.pagina)], ['Tocaram em algum botão', f.tocou, P(f.tocou, f.isca01)], ['Foram ao checkout', f.checkout, ''], ['Compraram', f.compras, P(f.compras, f.checkout)],
  ['Entraram no grupo', f.grupo, P(f.grupo, f.compras)], ['Fizeram o check-in', f.checkin, P(f.checkin, f.compras)], ['', '', ''], ['Inscritos na página que NÃO compraram', f.pagNao, P(f.pagNao, f.pagina)], ['Inscritos na página que compraram', f.pagSim, P(f.pagSim, f.pagina)],
  ['Compraram sem passar pela página', f.semPag, ''], ['', '', ''], ['INSCRITOS POR PÁGINA (desde 23/11)', '', '']].concat(Object.entries(paginas).sort((a, b) => b[1] - a[1]).map(([k, v]) => [k, v, P(v, f.pagina)])).concat([['', '', ''], ['QUEM RECEBEU CADA API', '', '']]).concat(MSGS.filter((m) => apis[m]).map((m) => [m, apis[m], ''])).concat([['', '', ''], ['PERFIL (1º BOTÃO)', '', '']]).concat(Object.entries(perfis).map(([k, v]) => [k, v, P(v, f.tocou)])).concat([['', '', ''], ['Atualizado em ' + agora, '', '']]);
const reqs = [{ op: 'limpar', id: L360, intervalo: "'LEADS'!A5:S6000" }, { op: 'gravar', id: L360, intervalo: "'LEADS'!A5:S" + (4 + Math.max(1, linhas.length)), valores: linhas.length ? linhas : [Array(19).fill('')] },
  { op: 'limpar', id: L360, intervalo: "'RESUMO'!A5:C200" }, { op: 'gravar', id: L360, intervalo: "'RESUMO'!A5:C" + (4 + res.length), valores: res }];
return reqs.map((q) => ({ json: { req: q, l360: { ...f, apis, perfis, fontes, agora, isca, paginas, ativ, link: 'https://docs.google.com/spreadsheets/d/' + L360 + '/edit' } } }));
""" % (json.dumps(MSGS), json.dumps(L360))
mt = no(50, 'Montar LEADS 360', 'code', 2, {'mode': 'runOnceForAllItems', 'jsCode': MONTAR})
gr = no(51, 'Gravar na LEADS 360', 'httpRequest', 4.2, {'method': 'POST', 'url': PONTE, 'authentication': 'genericCredentialType', 'genericAuthType': 'httpCustomAuth', 'sendBody': True, 'specifyBody': 'json',
        'jsonBody': '={{ JSON.stringify($json.req) }}', 'options': {'timeout': 120000, 'batching': {'batch': {'batchSize': 1, 'batchInterval': 500}}}}, credentials=PC, onError='continueRegularOutput')
pi = no(52, 'Funil para o painel', 'code', 2, {'mode': 'runOnceForAllItems', 'jsCode': "return [{ json: { chave: 'l360', valor: JSON.stringify($('Montar LEADS 360').first().json.l360), quando: String(Date.now()) } }];"}, 200)
sch = [{'id': k, 'displayName': k, 'required': False, 'defaultMatch': False, 'display': True, 'type': 'string', 'canBeUsedToMatch': True} for k in ('chave', 'valor', 'quando')]
gd = no(53, 'Guardar no painel', 'dataTable', 1.1, {'resource': 'row', 'operation': 'upsert', 'dataTableId': {'__rl': True, 'mode': 'id', 'value': TAB}, 'matchType': 'allConditions',
        'filters': {'conditions': [{'keyName': 'chave', 'condition': 'eq', 'keyValue': '={{ $json.chave }}'}]}, 'columns': {'mappingMode': 'defineBelow', 'value': {k: '={{ $json.%s }}' % k for k in ('chave', 'valor', 'quando')}, 'matchingColumns': [], 'schema': sch}, 'options': {}}, 200)
todos = nos + [mt, gr, pi, gd]
c = {}
for a, b in zip(nos, nos[1:] + [mt]): c[a['name']] = {'main': [[{'node': b['name'], 'type': 'main', 'index': 0}]]}
c[mt['name']] = {'main': [[{'node': gr['name'], 'type': 'main', 'index': 0}, {'node': pi['name'], 'type': 'main', 'index': 0}]]}
c[pi['name']] = {'main': [[{'node': gd['name'], 'type': 'main', 'index': 0}]]}
S = {'executionOrder': 'v1', 'timezone': 'America/Sao_Paulo', 'saveDataSuccessExecution': 'none', 'saveExecutionProgress': False}
ja = {x['name']: x['id'] for x in api('GET', '/workflows?limit=250')['data']}
bd = {'name': FLUXO, 'nodes': todos, 'connections': c, 'settings': S}
r = api('PUT', '/workflows/' + ja[FLUXO], bd) if FLUXO in ja else api('POST', '/workflows', bd)
api('POST', f"/workflows/{r['id']}/activate"); print('leads 360', r['id'], FLUXO)
