"""Cria o fluxo [pb-2026-11] MONITOR DE GRUPO no n8n: de hora em hora confere links, grupos e entradas, grava a aba Monitor Grupo da PB-CLAUDEMP7 e avisa no WhatsApp só quando há problema.
Só leitura no SendFlow: nenhum grupo é alterado e nada é enviado a lead. Nenhum telefone vai para a aba.
Uso: python3 -I cria-monitor-grupo.py          (cria)   |   python3 -I cria-monitor-grupo.py <id do fluxo>   (atualiza)"""
import json, os, sys, urllib.request
K = open(os.path.expanduser('~/.config/n8n/api_key')).read().strip(); B = 'https://n8n.grupoparticipa.app.br/api/v1'
def api(m, p, d=None):
    r = urllib.request.Request(B + p, method=m, data=json.dumps(d).encode() if d is not None else None, headers={'X-N8N-API-KEY': K, 'Content-Type': 'application/json'})
    return json.load(urllib.request.urlopen(r, timeout=90))
g = api('GET', '/workflows/H4ij4VxCSvGXkYZo')
PONTE = next(n['parameters']['url'] for n in g['nodes'] if n['name'] == 'Marcar ENVIADO na planilha')
IB = 'https://8k6q23.api-us.infobip.com'
DE = open(os.path.expanduser('~/.config/infobip/remetente_2976')).read().strip(); PARA = open(os.path.expanduser('~/.config/infobip/teste_1203')).read().strip()
C_PONTE = {'httpCustomAuth': {'id': 'xvWcVinCLH1kvvKn', 'name': 'Ponte planilhas'}}
C_IB = {'httpHeaderAuth': {'id': 'i5lX6ZNnCHVFmhTb', 'name': 'Infobip'}}
C_SF = {'httpHeaderAuth': {'id': 'loyoIEZbiPm6yu0c', 'name': 'Header Auth account'}}
MENS, CLAUDE = '1lE29JOLNUyfqk8FaZxGtcQYPtm0UeTOoqnUZajB916M', '136kMts57PH5TlxhNATTUFOWA0FtY6y-uh_YgC5aOikc'
VIP, GERAL = 'ghhxTMHVdshxNiFkDs6r', 'leLpKuo5JJnax63biG07'
UA = 'Mozilla/5.0 (iPhone; CPU iPhone OS 17_0 like Mac OS X) AppleWebKit/605.1.15 Mobile/15E148'
TXT = {'response': {'response': {'fullResponse': True, 'neverError': True, 'responseFormat': 'text'}}, 'timeout': 30000}
JSN = {'response': {'response': {'fullResponse': True, 'neverError': True, 'responseFormat': 'json'}}, 'timeout': 60000}
nodes, x = [], 0
def no(nome, tipo, ver, params, cred=None, erro=False):
    global x
    n = {'id': f'm{len(nodes)}', 'name': nome, 'type': tipo, 'typeVersion': ver, 'position': [x, 300], 'parameters': params}; x += 240
    if cred: n['credentials'] = cred
    if erro: n['onError'] = 'continueRegularOutput'
    nodes.append(n)
def code(nome, js): no(nome, 'n8n-nodes-base.code', 2, {'mode': 'runOnceForAllItems', 'jsCode': js})
def web(nome, url, opts=TXT, ua=True, cred=None):
    p = {'method': 'GET', 'url': url, 'options': opts}
    if ua: p |= {'sendHeaders': True, 'headerParameters': {'parameters': [{'name': 'User-Agent', 'value': UA}]}}
    if cred: p |= {'authentication': 'genericCredentialType', 'genericAuthType': 'httpHeaderAuth'}
    no(nome, 'n8n-nodes-base.httpRequest', 4.2, p, cred, True)
def ponte(nome, corpo):
    no(nome, 'n8n-nodes-base.httpRequest', 4.2, {'method': 'POST', 'url': PONTE, 'authentication': 'genericCredentialType', 'genericAuthType': 'httpCustomAuth', 'sendBody': True, 'specifyBody': 'json', 'jsonBody': corpo, 'options': {'timeout': 120000}}, C_PONTE, True)
def se(nome, expr):
    no(nome, 'n8n-nodes-base.if', 2.2, {'conditions': {'options': {'version': 2, 'leftValue': '', 'caseSensitive': True, 'typeValidation': 'loose'}, 'combinator': 'and', 'conditions': [{'id': 'c1', 'leftValue': expr, 'rightValue': '', 'operator': {'type': 'boolean', 'operation': 'true', 'singleValue': True}}]}, 'options': {}})

no('De hora em hora, aos 7 min', 'n8n-nodes-base.scheduleTrigger', 1.2, {'rule': {'interval': [{'field': 'cronExpression', 'expression': '7 * * * *'}]}})
no('Eventos do SendFlow', 'n8n-nodes-base.dataTable', 1.1, {'resource': 'row', 'operation': 'get', 'dataTableId': {'__rl': True, 'mode': 'id', 'value': 'iJov5FOHh2CvG7pg'}, 'returnAll': False, 'limit': 1000, 'orderBy': True, 'orderByColumn': 'createdAt', 'orderByDirection': 'DESC'}, erro=True)
code('Um item só', "return [{json:{n:$input.all().length}}];")
ponte('Aba API, valores', '={{ JSON.stringify({ op: "ler", id: "%s", intervalo: "API!A1:E400" }) }}' % MENS)
ponte('Aba API, fórmulas', '={{ JSON.stringify({ op: "formulas", id: "%s", intervalo: "API!A1:E400" }) }}' % MENS)
code('Links a conferir', r"""
const seguro = n => { try { return $(n).first().json } catch (e) { return {} } };
const links = { 'VIP direto': 'https://sndflw.com/i/patrimonio-brasil', 'GERAL direto': 'https://sndflw.com/i/leLpKuo5JJnax63biG07', 'on-grupo-vip': 'https://o.patrimoniobrasil.com.br/on-grupo-vip', 'on-grupo-geral': 'https://o.patrimoniobrasil.com.br/on-grupo-geral' };
const val = seguro('Aba API, valores').r || [], form = seguro('Aba API, fórmulas').r || [];
const dia = d => new Date(Date.now() - 3 * 3600e3 - d * 864e5).toISOString().slice(0, 10).split('-').reverse().join('/');
const dias = [dia(1), dia(0), dia(-1)];
form.forEach((l, i) => { if (!dias.includes(String((val[i] || [])[1] || ''))) return; const m = String(l[4] || '').match(/https:\/\/o\.patrimoniobrasil\.com\.br\/([\w-]*grupo[\w-]*)/); if (m) links[m[1]] = m[0]; });
return Object.entries(links).slice(0, 14).map(([nome, url]) => ({ json: { nome, url } }));
""")
web('Abrir o link', '={{ $json.url }}')
code('Achar o convite', r"""
const base = $('Links a conferir').all();
return $input.all().map((it, i) => { const b = String(it.json.data || it.json.body || ''); const direto = /chat\.whatsapp\.com\/[A-Za-z0-9]{15,}/.test(b); const s = b.match(/https:\/\/sndflw\.com\/i\/[\w-]+/); return { json: { nome: base[i].json.nome, url: direto ? base[i].json.url : (s ? s[0] : base[i].json.url), st1: it.json.statusCode || 0 } }; });
""")
web('Abrir o SendFlow', '={{ $json.url }}')
code('Ler o convite', r"""
const base = $('Achar o convite').all();
const des = s => String(s).replace(/&#x([0-9a-f]+);/gi, (_, h) => String.fromCodePoint(parseInt(h, 16))).replace(/&amp;/g, '&');
const links = $input.all().map((it, i) => { const b = String(it.json.data || it.json.body || ''); const cod = (b.match(/chat\.whatsapp\.com\/([A-Za-z0-9]{15,})/) || [])[1] || ''; const t = des((b.match(/og:title" content="([^"]*)/) || [])[1] || ''); const ok = it.json.statusCode === 200 && !!cod && /Patrim|Semin/i.test(t); return { nome: base[i].json.nome, st1: base[i].json.st1, st2: it.json.statusCode || 0, cod, grupo: t, ok }; });
const hora = new Date(Date.now() - 3 * 3600e3).getUTCHours();
const st = $getWorkflowStaticData('global');
return [{ json: { links, ler: hora >= 7 && hora <= 23 && !(st.pausa && Date.now() < st.pausa) } }];
""")
se('Hora de ler os grupos?', '={{ $json.ler }}')
web('Chave do SendFlow', 'https://sendflow.pro/sendapi/rate-limit/status', JSN, False, C_SF)
se('Chave livre?', '={{ $json.statusCode === 200 && $json.body.data?.isBlocked !== true && $json.body.isBlocked !== true }}')
web('Grupos VIP', f'https://sendflow.pro/sendapi/releases/{VIP}/groups', JSN, False, C_SF)
se('VIP respondeu?', '={{ $json.statusCode === 200 }}')
no('Esperar 70 s', 'n8n-nodes-base.wait', 1.1, {'amount': 70})
web('Grupos GERAL', f'https://sendflow.pro/sendapi/releases/{GERAL}/groups', JSN, False, C_SF)
code('Consolidar', r"""
const CAP = 230, MIN_VAGAS = 200, FRIO = 2, SILENCIO = 90;
const VIP = '%s', GERAL = '%s';
const st = $getWorkflowStaticData('global');
const seguro = n => { try { return $(n).first().json } catch (e) { return null } };
const agora = Date.now(), hBR = new Date(agora - 3 * 3600e3), hora = hBR.getUTCHours();
const quando = hBR.toISOString().slice(0, 16).replace('T', ' ');
let ev = []; try { ev = $('Eventos do SendFlow').all().map(i => i.json) } catch (e) {}
const t = r => Date.parse(r.createdAt);
const desde = st.ate || agora - 3600e3;
const janela = ms => ev.filter(r => t(r) > agora - ms);
const conta = (lista, e, c) => lista.filter(r => r.evento === e && r.campanha === c).length;
const h1 = janela(3600e3), h24 = janela(864e5);
const E = 'group.updated.members.added', S = 'group.updated.members.removed';
const m = { vipE: conta(h1, E, VIP), vipS: conta(h1, S, VIP), gerE: conta(h1, E, GERAL), gerS: conta(h1, S, GERAL), vip24: conta(h24, E, VIP), ger24: conta(h24, E, GERAL) };
const probs = {}, unicos = [];
// 1. Sendhook parado: o SendFlow manda eventos o tempo todo
const ult = ev.length ? Math.max(...ev.map(t)) : 0, semEv = ult ? Math.round((agora - ult) / 6e4) : 9999;
if (semEv > SILENCIO) probs.silencio = `SendFlow sem mandar eventos há ${semEv} min`;
// 2. Conta caiu, banida, campanha sem conta, ação agendada falhou
const graves = { 'account.banned': 'conta banida', 'account.logged-out': 'conta desconectada', 'release.without-associated-accounts': 'campanha sem conta', 'scheduled-action.failed': 'ação agendada falhou' };
for (const r of ev) if (t(r) > desde && graves[r.evento]) { let nome = ''; try { const d = JSON.parse(r.bruto).data || {}; nome = d.name || d.campaignName || '' } catch (e) {} const x = `${graves[r.evento]}${nome ? ': ' + nome : ''}`; if (!unicos.includes(x)) unicos.push(x); }
// 3. Grupos
const lerG = n => { const j = seguro(n); return j && j.statusCode === 200 ? (j.body.items || j.body || []) : null };
const gv = lerG('Grupos VIP'), gg = lerG('Grupos GERAL');
const res = l => { const ab = l.filter(g => !g.full && !g.suspended); return { abertos: ab.length, vagas: ab.reduce((s, g) => s + Math.max(0, CAP - (g.participantsAmount || 0)), 0), total: l.reduce((s, g) => s + (g.participantsAmount || 0), 0), susp: l.filter(g => g.suspended || g.growthLocked).map(g => g.name) } };
const rv = gv ? res(gv) : null, rg = gg ? res(gg) : null;
const ped = seguro('Chave do SendFlow'), lido = seguro('Hora de ler os grupos?');
const tentou = ped !== null;
if (tentou && (!gv || !gg)) { const v = seguro('Grupos VIP'); const cod = (v && v.statusCode) || (ped && ped.statusCode) || 'sem resposta'; probs.chave = `não consegui ler os grupos no SendFlow (${cod}); sem nova leitura por 3 h`; st.pausa = agora + 3 * 3600e3; }
for (const [nome, r] of [['VIP', rv], ['GERAL', rg]]) if (r) {
  if (r.abertos === 0) probs['sem' + nome] = `${nome} sem nenhum grupo aberto`;
  else if (r.vagas < MIN_VAGAS) probs['vaga' + nome] = `${nome} com ~${r.vagas} vagas em ${r.abertos} grupo(s)`;
  if (r.susp.length) probs['susp' + nome] = `${nome}: grupo suspenso ou travado: ${r.susp.join(', ').slice(0, 120)}`;
}
// 4. Links
const L = seguro('Ler o convite').links || [];
const conv = {}; for (const g of [...(gv || []), ...(gg || [])]) conv[g.inviteCode] = g;
const ruins = [];
for (const l of L) { if (!l.ok) ruins.push(`${l.nome} sem convite válido (${l.st1}/${l.st2})`); else if (conv[l.cod] && (conv[l.cod].full || conv[l.cod].suspended)) ruins.push(`${l.nome} leva a grupo cheio: ${l.grupo}`); else if ((gv || gg) && gv && gg && !conv[l.cod]) ruins.push(`${l.nome} leva a grupo fora das campanhas: ${l.grupo}`); }
if (ruins.length) probs.link = ruins.join('; ');
// 5. Ninguém entrando, de 8h às 22h, 2 horas seguidas
st.frio = st.frio || { VIP: 0, GERAL: 0 };
for (const [nome, n] of [['VIP', m.vipE], ['GERAL', m.gerE]]) { st.frio[nome] = hora >= 8 && hora <= 22 && n === 0 ? st.frio[nome] + 1 : 0; if (st.frio[nome] >= FRIO) probs['frio' + nome] = `${nome} sem nenhuma entrada há ${st.frio[nome]} horas`; }
// Aviso: problema novo ou repetido depois de 2 h; normalizou avisa uma vez
st.av = st.av || {};
const novos = [...unicos]; for (const [k, v] of Object.entries(probs)) if (!st.av[k] || agora - st.av[k].em > 2 * 3600e3) { novos.push(v); st.av[k] = { em: agora, txt: v }; }
const norm = []; for (const k of Object.keys(st.av)) if (!probs[k]) { norm.push(st.av[k].txt); delete st.av[k]; }
st.ate = agora;
const achar = re => (L.find(l => re.test(l.nome)) || {}).grupo || '';
const todos = [...unicos, ...Object.values(probs)];
const linha = ["'" + quando, todos.length ? 'ATENÇÃO' : 'OK', `${L.filter(l => l.ok).length}/${L.length}`, achar(/VIP direto/), achar(/GERAL direto/), m.vipE, m.vipS, m.gerE, m.gerS, m.vip24, m.ger24, rv ? rv.abertos : '', rv ? rv.vagas : '', rv ? rv.total : '', rg ? rg.abertos : '', rg ? rg.vagas : '', rg ? rg.total : '', semEv, todos.join(' · ')];
return [{ json: { linha, novos, norm, quando } }];
""" % (VIP, GERAL))
ponte('Gravar na aba Monitor Grupo', '={{ JSON.stringify({ op: "anexar", id: "%s", aba: "Monitor Grupo", valores: [$json.linha] }) }}' % CLAUDE)
code('Só se houver aviso', r"""
const c = $('Consolidar').first().json;
if (!c.novos.length && !c.norm.length) return [];
const tit = c.novos.length ? `Grupo PB, ${c.novos.length} ${c.novos.length > 1 ? 'problemas' : 'problema'} às ${c.quando.slice(11)}` : `Grupo PB normalizado às ${c.quando.slice(11)}`;
const det = [c.novos.join(' · '), c.norm.length ? 'Normalizou: ' + c.norm.join(' · ') : ''].filter(Boolean).join(' | ');
return [{ json: { tit, det } }];
""")
no('Avisar no WhatsApp 1203', 'n8n-nodes-base.httpRequest', 4.2, {'method': 'POST', 'url': IB + '/whatsapp/1/message/template', 'authentication': 'genericCredentialType', 'genericAuthType': 'httpHeaderAuth', 'sendBody': True, 'specifyBody': 'json',
   'jsonBody': '={{ JSON.stringify({ bulkId: "pb-2026-11-alerta", messages: [{ from: "%s", to: "%s", content: { templateName: "pb_2026_11_alerta_u1", language: "pt_BR", templateData: { body: { placeholders: [String($json.tit).slice(0, 200), String($json.det).replace(/\\s+/g, " ").slice(0, 900)] } } } }] }) }}' % (DE, PARA), 'options': {'timeout': 30000}}, C_IB)
seq = [n['name'] for n in nodes]
con = {}
def liga(a, b, saida=0):
    s = con.setdefault(a, {'main': []})['main']
    while len(s) <= saida: s.append([])
    s[saida].append({'node': b, 'type': 'main', 'index': 0})
for a, b in zip(seq, seq[1:]): liga(a, b)
liga('Hora de ler os grupos?', 'Consolidar', 1); liga('Chave livre?', 'Consolidar', 1); liga('VIP respondeu?', 'Consolidar', 1)
corpo = {'name': '[pb-2026-11] MONITOR DE GRUPO · links, grupos e entradas', 'nodes': nodes, 'connections': con, 'settings': {'executionOrder': 'v1', 'availableInMCP': True}}
if len(sys.argv) > 1: print(api('PUT', '/workflows/' + sys.argv[1], corpo)['id'])
else: print(api('POST', '/workflows', corpo)['id'])
