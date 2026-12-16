"""tipo: script · atualizado: 2026-12-14
Aba Ativação do HT34 no sistema (pedido do Marcos Paulo, 14/12: "dashboard de quem comprou, fez ou não o check-in, entrou ou não no grupo,
preencheu ou não o link do sócio, com o fluxo ativo e os disparos, atualizando sozinho").
Fluxo "[holding-total-2026-12] PAINEL · ativação", só leitura nas ferramentas. 16/12: planilha da equipe a cada 1 min (mesma regra do DASHBOARD dela), o resto a cada 10 min:
- planilha "Controle de ativação · HT34" (13ZFdEXr…): Compradores HT 34 e Ativação Sócios HT 34 (até 15/12 também somava compras fora do CONFIG; tirado em 16/12);
- planilha de MENSAGERIA, aba API linhas 26 a 60 (16/12: era 26 a 35): as rodadas da ativação recorrente (api-ativ-01 a 10);
- log da Infobip por bulk (ht34-api-ativ-NN), guardado por messageId (o log some em 48 h); cliques do Switchy dos dois botões;
- tabelas do n8n: vídeo de onboarding (ht34_onb_enviados), toques em "Já fiz" (ht34_onb_cliques), lembrete de check-in do AC (ht34_rec_enviados).
Grava a chave ativ34 na ht34_painel (só contagens, nenhum nome ou telefone) e a aba ATIVAÇÃO da planilha de MENSAGERIA.
Uso: python3 -I sobe_ativacao.py"""
import json, os, sys, urllib.request, urllib.error
sys.dont_write_bytecode = True
K = open(os.path.expanduser('~/.config/n8n/api_key')).read().strip(); N = 'https://n8n.grupoparticipa.app.br/api/v1'
PONTE = open(os.path.expanduser('~/.config/planilha/ponte')).read().split()[0]
MENS, ATIV = '1jtElVFHOIDKNQd61W5gfWPo4u71CXdzlLI0F_pJfwho', '13ZFdEXrUpvEUQkHMZUNthyY6ACcj09Q-D9UDA3EYb0g'
FLUXO = '[holding-total-2026-12] PAINEL · ativação'
T = {'painel': 'B7zmhvoUBbLXlacL', 'rec': 'UGU8YOmF2WmMd4gn', 'onb': 'pYB3CP5J6osJGZFp', 'cli': 'C8TQVlPh8tpJI6Zt'}
IB = {'httpHeaderAuth': {'id': 'i5lX6ZNnCHVFmhTb', 'name': 'Infobip'}}
SW = {'httpHeaderAuth': {'id': 'bx2CVtR8WT2xeclF', 'name': 'Switchy API (Api-Authorization)'}}
PC = {'httpCustomAuth': {'id': 'xvWcVinCLH1kvvKn', 'name': 'Ponte planilhas'}}
SLUGS = ['ht34-fazer-check-in-ap', 'ht34-entrar-no-grupo-ap', 'ht34-check-in-agora-g', 'ht34-link-do-grupo-jf']  # 14/12 15h: + GIF do grupo e resposta do Já fiz
SF = {'httpHeaderAuth': {'id': 'loyoIEZbiPm6yu0c', 'name': 'Header Auth account'}}  # SendFlow (Bearer)
REL = '6SO66LlVdd6j00IH2EYT'  # campanha holding-total-2026-12 (grupo dos compradores, sndflw.com/i/ht-34)

def api(m, c, b=None):
    r = urllib.request.Request(N + c, data=json.dumps(b).encode() if b is not None else None, method=m, headers={'X-N8N-API-KEY': K, 'Content-Type': 'application/json'})
    try:
        with urllib.request.urlopen(r, timeout=60) as x:
            t = x.read(); return json.loads(t) if t else {}
    except urllib.error.HTTPError as e: print(m, c, e.code, e.read().decode()[:500]); raise

def no(i, nome, tipo, v, p, **k): return {'id': f'00000000-0000-4000-9348-{i:012d}', 'name': nome, 'type': 'n8n-nodes-base.' + tipo, 'typeVersion': v, 'position': [220 * i, 0], 'parameters': p, **k}
def tab(i, nome, t): return no(i, nome, 'dataTable', 1.1, {'resource': 'row', 'operation': 'get', 'dataTableId': {'__rl': True, 'mode': 'id', 'value': t}, 'returnAll': True}, alwaysOutputData=True, executeOnce=True)
def ler(i, nome, sid, faixa): return no(i, nome, 'httpRequest', 4.2, {'method': 'POST', 'url': PONTE, 'authentication': 'genericCredentialType', 'genericAuthType': 'httpCustomAuth', 'sendBody': True, 'specifyBody': 'json',
    'jsonBody': json.dumps({'op': 'ler', 'id': sid, 'intervalo': faixa}), 'options': {'timeout': 120000}}, credentials=PC, executeOnce=True, onError='continueRegularOutput')
NEVER = {'timeout': 30000, 'response': {'response': {'neverError': True, 'fullResponse': True}}}

BULKS = r"""
const j = $('Disparos').first().json, L = j.ok ? (j.r || []) : [];
const b = L.map((r) => String(r[21] || '')).filter((x) => x.startsWith('ht34-api-ativ-'));
const S = $getWorkflowStaticData('global'); const de = S.jult ? new Date(S.jult + 1000).toISOString() : '2026-12-13T03:00:00Z';
const ate = new Date(Date.now() - 120e3).toISOString();
return (b.length ? b : ['ht34-api-ativ-00']).map((x) => ({ json: { bulk: x, de, ate } }));
"""

CICLO = r"""
// 16/12: a planilha da equipe é lida a cada minuto; Infobip, Switchy, SendFlow e a planilha de mensageria só a cada 10 min.
const S = $getWorkflowStaticData('global'), agora = Date.now();
const pesado = !S.pt || agora - S.pt > 570e3;
const h = Number(new Date(agora - 3 * 3600e3).toISOString().slice(11, 13));
if (!pesado && h < 7) return [];  // madrugada: só a volta de 10 em 10 min
return [{ json: { pesado } }];
"""

SOMA = r"""
const R = (n) => { try { const j = $(n).first().json; return j.ok ? (j.r || []) : null; } catch (e) { return null; } };
const agoraMs0 = Date.now(); const S = $getWorkflowStaticData('global'); S.log = S.log || {}; S.hist = (S.hist || []).filter((p) => p.c < 900);
const sim = (v) => /^sim$/i.test(String(v || '').trim());
// 1) compradores (planilha da equipe): só contagens
const tem = (r, ...i) => i.some((k) => String(r[k] || '').trim());
const A = (n) => { try { return $(n).all(); } catch (e) { return []; } };  // nó que não rodou nesta volta (leitura leve)
const pesado = !!$('Ciclo').first().json.pesado; if (pesado) S.pt = agoraMs0;
// 16/12: igual ao DASHBOARD da planilha de ativação (pedido do Marcos Paulo: "colocar os dados igual que está na planilha").
// Base = coluna R (Ativação completa?) SIM ou NÃO; grupo = J, check-in = O (fora REEMBOLSO); ativados = R SIM. Compra fora do CONFIG não entra.
const U = (v) => String(v ?? '').trim().toUpperCase();
const P = (R('Compradores') || []).filter((r) => ['SIM', 'NÃO'].includes(U(r[17])))
  .map((r) => ({ g: U(r[9]) === 'SIM', k: U(r[14]) === 'SIM', a: U(r[17]) === 'SIM', s: !!String(r[16] || '').trim(), d: String(r[0] || '').slice(0, 10) }));
const n = (f) => P.filter(f).length;
const comp = { total: P.length, checkin: n((x) => x.k), grupo: n((x) => x.g), socio: n((x) => x.s), ativados: n((x) => x.a),
  nada: n((x) => !x.k && !x.g), soGrupo: n((x) => x.k && !x.g), soCheckin: n((x) => !x.k && x.g) };
const porDia = {}; for (const x of P) { const k = x.d.split('/').reverse().join('-'); if (!k) continue; porDia[k] = porDia[k] || [0, 0]; porDia[k][0]++; if (x.a) porDia[k][1]++; }
const SO = (R('Socios') || []).filter((r) => ['SIM', 'NÃO'].includes(U(r[13])));  // igual ao DASHBOARD: coluna N; RECUSADA fora
const soc = { total: SO.length, grupo: SO.filter((r) => sim(r[11])).length, checkin: SO.filter((r) => sim(r[12])).length, ativados: SO.filter((r) => U(r[13]) === 'SIM').length };
// 2) disparos da ativação recorrente (aba API, linhas 26 a 35) + log da Infobip guardado por messageId
for (const it of A('Log da Infobip')) for (const x of ((it.json.body || {}).results || [])) {
  if (!x.messageId) continue; S.log[x.messageId] = { b: x.bulkId || '', g: (x.status || {}).groupName || '?', p: parseFloat((x.price || {}).pricePerMessage || 0) || 0 }; }
const porBulk = {}; for (const v of Object.values(S.log)) { if (!v.b) continue; const o = porBulk[v.b] = porBulk[v.b] || { ent: 0, fal: 0, pen: 0, custo: 0 };
  if (['DELIVERED', 'SEEN'].includes(v.g)) o.ent++; else if (v.g === 'PENDING') o.pen++; else o.fal++; o.custo += v.p; }
const cli = {}; for (const l of (((((A('Cliques do Switchy')[0] || {}).json || {}).body || {}).data || {}).links || [])) cli[l.id] = l.clicks;
const disp = (R('Disparos') || []).filter((r) => String(r[20] || '').startsWith('api-ativ')).map((r) => {
  const pb = /segmentada|mensagem nova/i.test(String(r[3] || '')) ? 'SEGMENTADO' : String(r[3] || '').includes('check-in') ? 'CHECK-IN' : 'GRUPO', bl = String(r[21] || ''), lb = porBulk[bl] || {};
  const env = parseInt(String(r[8] || '').replace(/\D/g, '')) || 0;
  return { cod: r[20], data: r[1], hora: r[2], pub: pb, status: r[7] || '', env, ent: bl ? (lb.ent || 0) : null, fal: bl ? (lb.fal || 0) : null,
    custo: bl && lb.custo ? Math.round(lb.custo * 100) / 100 : (env ? Math.round(env * 8) / 100 : 0) };
});
// 3) fluxos automáticos (tabelas do n8n)
const onb = A('Onboarding').map((r) => r.json).filter((r) => r.origem !== 'teste 1203' && r.status === 'aceito').length;
const jaFiz = A('Ja fiz').length;
const lemb = A('Lembrete').map((r) => r.json).filter((r) => r.evento === 'checkin' && !String(r.chave || '').startsWith('teste-')).length;
const env = (p) => disp.filter((d) => d.pub === p).reduce((s, d) => s + d.env, 0);
// 3b) GIFs do grupo dos compradores (aba GRUPO, código ht34-ativ-g-NN)
const gpc = (R('GrupoAtiv') || []).filter((r) => String(r[20] || '').startsWith('ht34-ativ-g')).map((r) => { const st = String(r[7] || ''), [dd, mm, yy] = String(r[1]).split('/'), t = Date.parse(`${yy}-${mm}-${dd}T${r[2]}:00-03:00`);
  // agendado no SendFlow e o horário já passou: conta como enviado (a ação agendada sai sozinha); a planilha confirma depois
  return { cod: r[20], data: r[1], hora: r[2], peca: r[3], status: /^AGENDADO/.test(st) && t && t + 120e3 < Date.now() ? 'ENVIADO (agendado)' : st, gif: String(r[17] || '') }; });
// 6) cliques (Switchy, foto a cada 10 min) × entradas no grupo (SendFlow, eventos de entrada e saída)
const SL = { g: ['__S2__', '__S4__'], k: ['__S1__', '__S3__'] };
S.cs = (S.cs || []).filter((p) => agoraMs0 - p.t < 8 * 864e5); if (pesado) { const f = { t: agoraMs0 }; for (const k in cli) f[k] = cli[k]; S.cs.push(f); }
S.ev = S.ev || {};
for (const it of A('Entradas no grupo')) for (const e of (((it.json.body || {}).items) || [])) {
  if (e.event !== 'join' && e.event !== 'leave') continue; const t = Date.parse(e.eventAt); if (!t) continue;
  S.ev[e.eventAt + '|' + (e.ddd || '') + '|' + e.event] = [t, e.event === 'join' ? 1 : 0]; S.jult = Math.max(S.jult || 0, t); }
const EV = Object.values(S.ev);
const cAt = (slug, t) => { let v = null; for (const p of S.cs) { if (p[slug] == null) continue; if (p.t <= t) v = p[slug]; else { if (v == null) v = p[slug]; break; } } return v; };
const dC = (lista, a, b) => lista.reduce((s, sl) => { const x = cAt(sl, a), y = cAt(sl, b); return s + (x != null && y != null ? Math.max(0, y - x) : 0); }, 0);
const kAt = (t) => { let v = null; for (const p of S.hist) { if (p.t <= t) v = p.k; else { if (v == null) v = p.k; break; } } return v; };
const gAt = (t) => { let v = null; for (const p of S.hist) { if (p.t <= t) v = p.g; else { if (v == null) v = p.g; break; } } return v; };
const ms = (d, h) => { const [dd, mm, yy] = String(d).split('/'); return Date.parse(`${yy}-${mm}-${dd}T${h}:00-03:00`); };
const JAN = 3 * 3600e3, cx0 = Date.parse('2026-12-14T13:36:00-03:00');
const janela = (t0, tn) => { const t1 = Math.min(t0 + JAN, tn || Infinity, agoraMs0); return { ent: EV.filter((e) => e[1] && e[0] >= t0 && e[0] < t1).length, cliG: dC(SL.g, t0, t1), cliK: dC(SL.k, t0, t1),
  ck: (kAt(t1) ?? 0) - (kAt(t0) ?? 0), gr: (gAt(t1) ?? 0) - (gAt(t0) ?? 0), ate: t1 }; };
const porDisp = disp.filter((d) => /^ENVIADO/.test(d.status)).map((d) => ({ cod: d.cod, canal: 'API', pub: d.pub, t: ms(d.data, d.hora), env: d.env }))
  .concat(gpc.filter((g) => /^ENVIADO/.test(g.status)).map((g) => ({ cod: g.cod, canal: 'GRUPO', pub: 'GIF', t: ms(g.data, g.hora), env: null })))
  .filter((x) => x.t).sort((a, b) => a.t - b.t).map((x, i, a) => ({ ...x, ...janela(x.t, a[i + 1] && a[i + 1].t) }));
const serie = []; { const h0 = Math.floor((agoraMs0 - 47 * 3600e3) / 3600e3) * 3600e3;
  for (let t = h0; t <= agoraMs0; t += 3600e3) serie.push([t, EV.filter((e) => e[1] && e[0] >= t && e[0] < t + 3600e3).length, dC(SL.g, t, t + 3600e3), dC(SL.k, t, t + 3600e3)]); }
const cx = { serie, porDisp, desde: cx0, tot: { ent: EV.filter((e) => e[1] && e[0] >= cx0).length, sai: EV.filter((e) => !e[1] && e[0] >= cx0).length, cliG: SL.g.reduce((s, k) => s + (cli[k] || 0), 0), cliK: SL.k.reduce((s, k) => s + (cli[k] || 0), 0),  // links só da ativação: o total é desde 14/12
  hoje: EV.filter((e) => e[1] && e[0] >= Date.parse(new Date(agoraMs0 - 3 * 3600e3).toISOString().slice(0, 10) + 'T00:00:00-03:00')).length },
  cliques: Object.fromEntries(Object.entries(cli)), grupo: gpc };
const fluxo = { onb, jaFiz, lemb, recCheckin: env('CHECK-IN'), recGrupo: env('GRUPO'), recSeg: env('SEGMENTADO'), cliCheckinG: cli['__S3__'] ?? null, cliJf: cli['__S4__'] ?? null, cliCheckin: cli['__S1__'] ?? null, cliGrupo: cli['__S2__'] ?? null,
  rodadas: disp.filter((d) => d.status === 'ENVIADO').length, custo: Math.round(disp.reduce((s, d) => s + (d.status === 'ENVIADO' ? d.custo : 0), 0) * 100) / 100 };
// 4) histórico (um ponto quando muda ou a cada hora)
const agoraMs = agoraMs0, ult = S.hist[S.hist.length - 1];
const ponto = { t: agoraMs, c: comp.total, k: comp.checkin, g: comp.grupo, a: comp.ativados, s: comp.socio };
if (!ult || ['c', 'k', 'g', 'a', 's'].some((x) => ult[x] !== ponto[x]) || agoraMs - ult.t > 3600e3) S.hist.push(ponto);
S.hist = S.hist.slice(-600);
const agora = new Date(agoraMs - 3 * 3600e3).toISOString().replace('T', ' ').slice(0, 16);
if (pesado) S.pz = { disp, fluxo, cx, agora }; const pz = S.pz || {};  // leitura leve: disparos, cliques e grupo da última volta completa
const valor = { agora, comp, soc, disp: pz.disp || [], fluxo: pz.fluxo || {}, porDia, hist: S.hist, cx: pz.cx || {}, pesadoEm: pz.agora || '' };
// 5) aba ATIVAÇÃO da planilha de MENSAGERIA (dashboard em texto)
const pc = (a, b) => b ? Math.round(100 * a / b) + '%' : '—';
const linhas = [
  ['ATIVAÇÃO · HT34 · planilha da equipe a cada 1 min, disparos e cliques a cada 10 min (fluxo PAINEL · ativação; fonte: planilha de ativação da equipe)', '', '', ''],
  ['Atualizado em', agora.split(' ')[0].split('-').reverse().join('/') + ' ' + agora.split(' ')[1], '', ''],
  ['', '', '', ''], ['COMPRADORES', 'Pessoas', '% dos compradores', ''],
  ['Compraram', comp.total, '100%', ''], ['Fizeram o check-in no Óbvio', comp.checkin, pc(comp.checkin, comp.total), ''],
  ['Não fizeram o check-in', comp.total - comp.checkin, pc(comp.total - comp.checkin, comp.total), ''],
  ['Entraram no grupo', comp.grupo, pc(comp.grupo, comp.total), ''], ['Não entraram no grupo', comp.total - comp.grupo, pc(comp.total - comp.grupo, comp.total), ''],
  ['Preencheram o link do sócio', comp.socio, pc(comp.socio, comp.total), ''], ['Não preencheram o link do sócio', comp.total - comp.socio, pc(comp.total - comp.socio, comp.total), ''],
  ['Ativados (grupo + check-in)', comp.ativados, pc(comp.ativados, comp.total), ''],
  ['Falta tudo (sem grupo e sem check-in)', comp.nada, pc(comp.nada, comp.total), ''], ['Falta só o grupo', comp.soGrupo, pc(comp.soGrupo, comp.total), ''],
  ['Falta só o check-in', comp.soCheckin, pc(comp.soCheckin, comp.total), ''],
  ['', '', '', ''], ['SÓCIOS INDICADOS', 'Pessoas', '% dos sócios', ''],
  ['Sócios indicados', soc.total, '100%', ''], ['Entraram no grupo', soc.grupo, pc(soc.grupo, soc.total), ''], ['Fizeram o check-in', soc.checkin, pc(soc.checkin, soc.total), ''],
  ['Ativados', soc.ativados, pc(soc.ativados, soc.total), ''],
  ['', '', '', ''], ['FLUXOS AUTOMÁTICOS', 'Envios', 'Resultado', ''],
  ['Vídeo de onboarding (na compra)', onb, jaFiz + ' tocaram em Já fiz', ''], ['Lembrete do check-in (AC, 24 h depois)', lemb, '', ''],
  ['Ativação recorrente por API (' + fluxo.rodadas + ' rodadas enviadas)', fluxo.recCheckin + fluxo.recGrupo + fluxo.recSeg, (fluxo.cliCheckin ?? '—') + ' cliques check-in · ' + (fluxo.cliGrupo ?? '—') + ' cliques grupo', ''],
  ['', '', '', ''], ['EVOLUÇÃO POR DIA (último retrato do dia)', 'Compradores', 'Check-in · grupo', 'Ativados'],
  ...Object.values(S.hist.reduce((o, p) => { const d = new Date(p.t - 3 * 3600e3).toISOString().slice(0, 10); o[d] = p; return o; }, {})).map((p) => {
    const d = new Date(p.t - 3 * 3600e3).toISOString(); return [d.slice(8, 10) + '/' + d.slice(5, 7) + ' ' + d.slice(11, 16), p.c, p.k + ' (' + pc(p.k, p.c) + ') · ' + p.g + ' (' + pc(p.g, p.c) + ')', p.a + ' (' + pc(p.a, p.c) + ')']; }),
  ['', '', '', ''], ['CLIQUES × ENTRADAS NO GRUPO (desde 14/12 13h36)', 'Total', '', ''],
  ['Entraram no grupo (SendFlow)', cx.tot.ent, 'saíram: ' + cx.tot.sai, ''], ['Cliques nos links do grupo (Switchy)', cx.tot.cliG, '', ''], ['Cliques nos links do check-in (Switchy)', cx.tot.cliK, '', ''],
  ...cx.porDisp.map((d) => ['Depois de ' + d.cod + ' (até o próximo envio, máx. 3 h)', d.ent + ' entraram no grupo', d.cliG + ' cliques grupo · ' + d.cliK + ' cliques check-in', '+' + d.ck + ' check-in']),
  ['', '', '', ''], ['DISPAROS DA ATIVAÇÃO', 'Status', 'Enviados / entregues / falhas', 'Custo (R$)'],
  ...disp.map((d) => [d.cod + ' · ' + d.pub + ' · ' + d.data + ' ' + d.hora, d.status, d.env + ' / ' + (d.ent ?? '—') + ' / ' + (d.fal ?? '—'), String(d.custo).replace('.', ',')]),
];
while (linhas.length < 130) linhas.push(['', '', '', '']);
return [{ json: { chave: 'ativ34', valor: JSON.stringify(valor), quando: String(agoraMs), planilha: !pesado ? null : { op: 'gravar', id: '__MENS__', intervalo: "'ATIVAÇÃO'!A1:D130", valores: linhas.slice(0, 130) } } }];
""".replace('__S1__', SLUGS[0]).replace('__S2__', SLUGS[1]).replace('__S3__', SLUGS[2]).replace('__S4__', SLUGS[3]).replace('__MENS__', MENS)

QL = '{links(where:{id:{_in:%s}}){id clicks}}' % json.dumps(SLUGS)
sch = [{'id': k, 'displayName': k, 'required': False, 'defaultMatch': False, 'display': True, 'type': 'string', 'canBeUsedToMatch': True} for k in ('chave', 'valor', 'quando')]
nos = [
    no(0, 'A cada minuto', 'scheduleTrigger', 1.2, {'rule': {'interval': [{'field': 'cronExpression', 'expression': '* * * * *'}]}}),
    no(3, 'Ciclo', 'code', 2, {'mode': 'runOnceForAllItems', 'jsCode': CICLO}),
    ler(1, 'Compradores', ATIV, "'Compradores HT 34'!A2:S2000"), ler(2, 'Socios', ATIV, "'Ativação Sócios HT 34'!A2:S500"),
    no(4, 'Volta completa?', 'if', 1, {'conditions': {'boolean': [{'value1': "={{ $('Ciclo').first().json.pesado }}", 'value2': True}]}}),
    ler(5, 'Disparos', MENS, "'API'!A26:X60"), ler(15, 'GrupoAtiv', MENS, "'GRUPO'!A239:Y270"),
    tab(6, 'Onboarding', T['onb']), tab(7, 'Ja fiz', T['cli']), tab(8, 'Lembrete', T['rec']),
    no(9, 'Bulks', 'code', 2, {'mode': 'runOnceForAllItems', 'jsCode': BULKS}),
    no(10, 'Log da Infobip', 'httpRequest', 4.2, {'method': 'GET', 'url': "=https://8k6q23.api-us.infobip.com/whatsapp/2/logs?bulkId={{ $json.bulk }}&limit=1000",
        'authentication': 'genericCredentialType', 'genericAuthType': 'httpHeaderAuth', 'options': NEVER}, credentials=IB, onError='continueRegularOutput'),
    no(11, 'Cliques do Switchy', 'httpRequest', 4.2, {'method': 'POST', 'url': 'https://graphql.switchy.io/v1/graphql', 'authentication': 'genericCredentialType',
        'genericAuthType': 'httpHeaderAuth', 'sendBody': True, 'specifyBody': 'json', 'jsonBody': json.dumps({'query': QL}), 'options': NEVER},
        credentials=SW, executeOnce=True, onError='continueRegularOutput'),
    no(16, 'Entradas no grupo', 'httpRequest', 4.2, {'method': 'GET', 'url': 'https://sendflow.pro/sendapi/analytics/group-members/events', 'authentication': 'genericCredentialType',
        'genericAuthType': 'httpHeaderAuth', 'sendQuery': True, 'queryParameters': {'parameters': [{'name': 'from', 'value': "={{ $('Bulks').first().json.de }}"},
        {'name': 'to', 'value': "={{ $('Bulks').first().json.ate }}"}, {'name': 'releaseId', 'value': REL}, {'name': 'limit', 'value': '100'}]},
        'sendHeaders': True, 'headerParameters': {'parameters': [{'name': 'User-Agent', 'value': 'curl/8.7.1'}]}, 'options': NEVER}, credentials=SF, executeOnce=True, onError='continueRegularOutput'),
    no(12, 'Somar', 'code', 2, {'mode': 'runOnceForAllItems', 'jsCode': SOMA}),
    no(13, 'Guardar no painel', 'dataTable', 1.1, {'resource': 'row', 'operation': 'upsert', 'dataTableId': {'__rl': True, 'mode': 'id', 'value': T['painel']}, 'matchType': 'allConditions',
        'filters': {'conditions': [{'keyName': 'chave', 'condition': 'eq', 'keyValue': '={{ $json.chave }}'}]},
        'columns': {'mappingMode': 'defineBelow', 'value': {k: '={{ $json.%s }}' % k for k in ('chave', 'valor', 'quando')}, 'matchingColumns': [], 'schema': sch}, 'options': {}}),
    no(17, 'Tem planilha?', 'if', 1, {'conditions': {'boolean': [{'value1': "={{ !!$('Somar').first().json.planilha }}", 'value2': True}]}}),
    no(14, 'Gravar na planilha', 'httpRequest', 4.2, {'method': 'POST', 'url': PONTE, 'authentication': 'genericCredentialType', 'genericAuthType': 'httpCustomAuth', 'sendBody': True,
        'specifyBody': 'json', 'jsonBody': "={{ JSON.stringify($('Somar').first().json.planilha) }}", 'options': {'timeout': 120000}}, credentials=PC, executeOnce=True, onError='continueRegularOutput'),
]
L = lambda b: [[{'node': b, 'type': 'main', 'index': 0}]]
ordem = [x['name'] for x in nos]
con = {a: {'main': L(b)} for a, b in zip(ordem, ordem[1:])}
con['Volta completa?'] = {'main': [L('Disparos')[0], L('Somar')[0]]}  # sim: volta completa (10 min); não: só a planilha da equipe
con['Tem planilha?'] = {'main': [L('Gravar na planilha')[0], []]}
S = {'executionOrder': 'v1', 'timezone': 'America/Sao_Paulo', 'saveDataSuccessExecution': 'none', 'saveExecutionProgress': False}
if __name__ == '__main__':
    ja = {x['name']: x['id'] for x in api('GET', '/workflows?limit=250')['data']}
    bd = {'name': FLUXO, 'nodes': nos, 'connections': con, 'settings': S}
    if FLUXO in ja:
        at = api('GET', '/workflows/' + ja[FLUXO])
        if at.get('staticData'): bd['staticData'] = at['staticData']
        r = api('PUT', '/workflows/' + ja[FLUXO], bd)
    else: r = api('POST', '/workflows', bd)
    api('POST', f"/workflows/{r['id']}/activate"); print('ativo', r['id'], FLUXO)
