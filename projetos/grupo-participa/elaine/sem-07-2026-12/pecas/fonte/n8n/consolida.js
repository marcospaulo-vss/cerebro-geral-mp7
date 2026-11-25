// [sem-07-2026-12] Monta LEADS 360, MATRIZ e RESUMO. Só lê e grava planilha: não envia mensagem.
const ID = '1KV_yHcwpNgvRlCgPFVcIy6TDxj0YBCSOX0_Isq-nDAQ', MENS = '1iUl1EgFvVJnixnumHY-LAuVMpIw14AAPuywtOnFkVYE', TESTE = '5521967011203', TAG = 'sem-07-2026-12';
const R = (n) => { const j = $(n).first().json; if (!j.ok) throw new Error(n + ': ' + JSON.stringify(j).slice(0, 200)); return j.r || []; };
const T = (n) => $(n).all().map(i => i.json).filter(x => x && Object.keys(x).length);
const norm = (t) => { t = String(t ?? '').replace(/\D/g, '').replace(/^0+/, ''); if (t.length === 10 || t.length === 11) t = '55' + t; if (t.length === 12 && t.startsWith('55') && '6789'.includes(t[4])) t = t.slice(0, 4) + '9' + t.slice(4); return t.length === 13 && t.startsWith('55') && t[4] === '9' ? t : ''; };
const brt = (d) => { const m = Date.parse(d); return isNaN(m) ? '' : new Date(m - 3 * 3600e3).toISOString().slice(0, 16).replace('T', ' '); };
const agora = new Date(Date.now() - 3 * 3600e3).toISOString().slice(0, 16).replace('T', ' ');
const col = (n) => { let s = ''; while (n) { const m = (n - 1) % 26; s = String.fromCharCode(65 + m) + s; n = (n - 1 - m) / 26; } return s; };
const mail = (e) => String(e || '').trim().toLowerCase();
// pessoas: uma linha por telefone (ou e-mail); quem se inscreve duas vezes fica com a 1ª inscrição
const P = new Map(), porMail = new Map();
for (const v of R('Leads')) { if (!v.some(Boolean)) continue; const tel = norm(v[3]), em = mail(v[2]);
  let p = (tel && P.get(tel)) || (em && porMail.get(em)); const k = tel || em || String(v[10]); if (!k) continue;
  if (!p) { p = { k, nome: String(v[1] || '').trim(), tel, em, data: v[0], origem: v[4], camp: v[6], cont: v[7], pag: v[9], lead: String(v[10] || ''), letra: {} }; P.set(k, p); }
  if (tel && !P.has(tel)) P.set(tel, p); if (tel && !p.tel) p.tel = tel; if (em && !porMail.has(em)) porMail.set(em, p); p.leads = (p.leads || []).concat(String(v[10] || '')); }
const pessoas = [...new Set(P.values())]; const porLead = new Map(); for (const p of pessoas) for (const l of p.leads || []) if (l) porLead.set(l, p);
// formulário (a linha mais recente vale; a página grava parcial a cada resposta)
for (const v of R('Pesquisa')) { if (!v.some(Boolean)) continue; const p = porLead.get(String(v[2])) || P.get(norm(v[5])) || porMail.get(mail(v[4])); if (!p) continue;
  const f = p.form || (p.form = {}); f.quando = v[0]; if (!/parcial/i.test(v[1] || '')) f.completo = true;
  for (const [c, i] of [['patrimonio', 8], ['intencao', 9], ['profissao', 10], ['qual', 11]]) if (v[i]) f[c] = v[i]; }
const publico = (q) => !q ? '' : /n[aã]o|false|^0$|desqual/i.test(q) ? 'GERAL' : 'MQL';
// grupo, cliques, saída
const g = {}; for (const x of T('Grupo')) { const t = norm(x.telefone) || x.telefone; (g[t] = g[t] || []).push(x); }
const cl = {}; for (const x of T('Cliques')) { const t = norm(x.telefone); (cl[t] = cl[t] || []).push(x); }
const sai = new Set(T('Sairam').map(x => norm(x.telefone)).filter(Boolean));
// envios e entregas: código do disparo = bulkId
const env = {}; for (const x of T('Envios')) if (x.chave) env[x.chave] = x;
const ent = new Map(); const poe = (o) => { if (!o.message_id) return; const a = ent.get(o.message_id); if (!a || (a.status === 'PENDENTE' && o.status !== 'PENDENTE')) ent.set(o.message_id, o); };
for (const x of T('Entregas')) poe(x);
const st = (n) => ({ DELIVERED: 'ENTREGUE', SEEN: 'LIDA', PENDING: 'PENDENTE' }[n] || 'FALHOU');
for (const r of ($('Log da Infobip').first().json.results || [])) if (String(r.bulkId || '').startsWith(TAG)) poe({ message_id: r.messageId, telefone: String(r.destination || r.to || ''), codigo: String(r.bulkId), status: st(r.status?.groupName), motivo: r.status?.groupName === 'DELIVERED' ? '' : (r.error?.name && r.error.name !== 'NO_ERROR' ? r.error.name : r.status?.name || ''), quando: brt(r.sentAt), custo: Number(r.price?.pricePerMessage || 0) });
const codigos = new Set(); const rank = { E: 1, F: 2, R: 3, L: 4, C: 5 }; const marca = (p, c, l) => { codigos.add(c); if (!p.letra[c] || rank[l] > rank[p.letra[c]]) p.letra[c] = l; };
const motivo = {};
for (const e of ent.values()) { const p = P.get(norm(e.telefone)); if (!p) continue; const c = (String(e.codigo).match(new RegExp('^' + TAG + '-api-\\d+$')) || [''])[0]; if (!c) continue;
  marca(p, c, { ENTREGUE: 'R', LIDA: 'L', PENDENTE: 'E' }[e.status] || 'F'); if (e.status === 'FALHOU' && c.endsWith('-00')) motivo[p.k] = e.motivo; }
for (const [k, x] of Object.entries(env)) { const p = k.startsWith('api|') ? P.get(x.telefone) : porMail.get(x.email); if (p && x.codigo) marca(p, x.codigo, /^(4|5)\d\d|erro|FALHOU/.test(x.status || '') ? 'F' : 'E'); }
for (const p of pessoas) for (const c of cl[p.tel] || []) if (c.botao !== 'SEM07_SAIR') { const n = (String(c.botao).match(/^SEM07_(\d\d)_/) || [])[1]; marca(p, `${TAG}-api-${n || '00'}`, 'C'); }
// e-mail: aberturas e cliques por campanha do AC
const camps = T('Campanhas do evento'), ab = $('AC aberturas').all(), lk = $('AC cliques').all();
camps.forEach((c, i) => { for (const [k, o] of Object.entries(ab[i]?.json || {})) if (/^\d+$/.test(k) && o?.email) { const p = porMail.get(mail(o.email)); if (p) marca(p, c.codigo, 'L'); }
  for (const [k, l] of Object.entries(lk[i]?.json || {})) if (/^\d+$/.test(k)) for (const o of Object.values(l?.info || {})) if (o?.email) { const p = porMail.get(mail(o.email)); if (p) marca(p, c.codigo, 'C'); } });
const cods = [...codigos].sort();
// linhas
const atual = R('LEADS 360 atual'); const pos = new Map(); let ultima = 0; atual.forEach((l, i) => { if (l[0]) { pos.set(l[0], i); ultima = i + 1; } });
const q = (v) => v === '' || v === null || v === undefined ? '' : "'" + String(v); // apóstrofo = texto, não vira data nem número
const W = 43, linhas = []; const cont = [0, 0, 0, 0];
for (const p of pessoas) { const i = pos.get(p.k) ?? pos.get(p.em); const ligacao = i !== undefined ? (atual[i][20] || '') : '';
  const ev = (g[p.tel] || []).slice().sort((a, b) => a.quando < b.quando ? -1 : 1); const ult = ev[ev.length - 1]; const en = ev.filter(x => x.evento === 'ENTROU').pop(), sa = ev.filter(x => x.evento === 'SAIU').pop();
  const grupo = !ult ? 'FORA' : ult.evento === 'ENTROU' ? 'DENTRO' : 'SAIU';
  const api = cods.filter(c => c.includes('-api-')).map(c => p.letra[c]).filter(Boolean), em = cods.filter(c => c.includes('-email-')).map(c => p.letra[c]).filter(Boolean);
  const n = (a, s) => a.filter(x => s.includes(x)).length; const A = [n(api, 'RLC'), n(api, 'LC'), n(api, 'C'), n(api, 'F')], E = [n(em, 'ERLC'), n(em, 'LC'), n(em, 'C')];
  const saiu = sai.has(p.tel), teste = /^teste\b/i.test(p.nome) || p.tel === TESTE;
  const podeApi = !p.tel || saiu || A[3] >= 2 || teste ? 'NÃO' : 'SIM', podeMail = !p.em || teste ? 'NÃO' : 'SIM';
  const prox = teste ? 'Teste: não contar' : grupo === 'DENTRO' ? 'Seguir pelo grupo' : podeApi === 'SIM' ? 'Convite do grupo por API' : podeMail === 'SIM' ? 'Convite do grupo por e-mail' : 'Ligação ou SMS';
  const x = env['api|' + p.tel], m = env['email|' + p.em], o = p.letra[TAG + '-api-00'];
  const stApi = !p.tel ? 'SEM CELULAR VÁLIDO' : o ? { E: 'ENVIADA', R: 'RECEBEU', L: 'LEU', C: 'CLICOU', F: 'FALHOU' }[o] : saiu ? 'PEDIU PARA SAIR' : 'NÃO ENVIADA';
  const ck = (b) => ((cl[p.tel] || []).find(c => c.botao === b) || {}).quando || '';
  const f = p.form || {}; const F = ['FORA' === grupo || 'SAIU' === grupo, grupo === 'FORA' && A[0] > 0, A[0] + E[0] === 0, !p.tel || A[3] >= 2].map((v, j) => v && !teste ? ++cont[j] : '');
  const l = [q(p.k), p.nome, q(p.tel), p.em, q(p.data), p.origem || '', publico(f.qual), grupo, (grupo === 'DENTRO' ? en?.grupo : '') || '', q(en?.quando), q(grupo === 'SAIU' ? sa?.quando : ''), ...A, saiu ? 'SIM' : '', ...E, '', ligacao, podeApi, podeMail, prox, teste ? 'TESTE' : !p.tel ? 'SEM TELEFONE' : '', ...F,
    stApi, q(x?.quando), motivo[p.k] || (x && /^(4|5)\d\d|erro/.test(x.status) ? x.status : ''), q(ck('SEM07_GRUPO')), q(ck('SEM07_ENTREI')), f.quando ? q((f.completo ? '' : 'PARCIAL ') + f.quando) : '', f.patrimonio || '', f.intencao || '', f.profissao || '', m ? (p.letra[TAG + '-email-00'] === 'C' ? 'CLICOU' : p.letra[TAG + '-email-00'] === 'L' ? 'ABRIU' : m.status === 'NA LISTA 733' ? 'ENVIADO' : m.status) : 'NÃO ENVIADO', p.camp || '', p.cont || '', p.pag || '', q(p.lead)];
  linhas.push({ p, i, l }); }
const ops = []; const lim = (v) => String(v ?? '').replace(/^'/, '');
const blocos = (aba, l0, mud) => { mud.sort((a, b) => a[0] - b[0]); let b = []; const solta = () => { if (b.length) { const w = b[0][1].length; ops.push({ op: 'gravar', id: ID, intervalo: `'${aba}'!A${l0 + b[0][0]}:${col(w)}${l0 + b[b.length - 1][0]}`, valores: b.map(x => x[1]) }); } b = []; };
  for (const m of mud) { if (b.length && (m[0] !== b[b.length - 1][0] + 1 || b.length >= 400)) solta(); b.push(m); } solta(); };
let prox = ultima; const mud = []; const ordem = [];
for (const x of linhas) { const at = x.i !== undefined ? atual[x.i] : null; const k = x.i !== undefined ? x.i : prox++; ordem.push([k, x]); if (!at || x.l.some((v, j) => lim(v) !== lim(at[j]))) mud.push([k, x.l]); }
blocos('LEADS 360', 5, mud);
// MATRIZ: mesma ordem de linhas da LEADS 360; colunas de disparo a partir da J
const mz = R('MATRIZ atual'); const cab = (mz[1] || []).slice(9).filter(Boolean); const todos = cab.concat(cods.filter(c => !cab.includes(c.replace(TAG + '-', ''))).map(c => c.replace(TAG + '-', '')));
if (todos.length !== cab.length) ops.push({ op: 'gravar', id: ID, intervalo: `'MATRIZ'!J4:${col(9 + todos.length)}5`, valores: [todos.map(c => c.startsWith('api') ? 'API' : 'E-MAIL'), todos] });
const mm = []; for (const [k, x] of ordem) { const l = [x.l[0], x.l[1], x.l[11], x.l[12], x.l[13], x.l[14], x.l[16], x.l[17], x.l[18], ...todos.map(c => x.p.letra[TAG + '-' + c] || '')]; const at = mz[k + 2]; if (!at || l.some((v, j) => lim(v) !== lim(at[j]))) mm.push([k, l]); }
blocos('MATRIZ', 6, mm);
// RESUMO por disparo
const res = cods.map(c => { const L = pessoas.map(p => p.letra[c]).filter(Boolean); const n = (s) => L.filter(x => s.includes(x)).length; return [c, c.includes('-api-') ? 'API' : 'E-MAIL', L.length, n('RLC'), n('LC'), n('C'), n('F')]; });
if (res.length) ops.push({ op: 'gravar', id: ID, intervalo: `'RESUMO'!A26:G${25 + res.length}`, valores: res });
ops.push({ op: 'gravar', id: ID, intervalo: "'RESUMO'!A3:A3", valores: [["'Atualizado em " + agora]] });
// ONBOARDING (planilha de mensageria): métricas e custo por peça, sem os testes do 1203
const ob = R('ONBOARDING atual'); const M = {}; const z = () => ({ p: '', e: 0, n: 0, a: 0, c: 0, f: 0, r: 0 });
for (const e of ent.values()) { if (norm(e.telefone) === TESTE || !String(e.codigo).startsWith(TAG + '-api-00')) continue; const o = M[e.codigo] = M[e.codigo] || z(); o.e++; if (e.status === 'ENTREGUE' || e.status === 'LIDA') o.n++; if (e.status === 'LIDA') o.a++; if (e.status === 'FALHOU') o.f++; if (e.status === 'ENTREGUE' || e.status === 'LIDA') o.r += Number(e.custo || 0); /* só o entregue é cobrado */ if (!o.p || (e.quando && e.quando < o.p)) o.p = e.quando || ''; }
const bot = { SEM07_GRUPO: '', SEM07_SAIR: '', SEM07_ENTREI: '-pergunta', SEM07_AINDA: '-pergunta' }; const quem = {};
for (const [t, l] of Object.entries(cl)) if (t !== TESTE) for (const b of new Set(l.map(x => x.botao))) if (b in bot) { const k = TAG + '-api-00' + bot[b]; (quem[k] = quem[k] || new Set()).add(t); }
for (const [k, s] of Object.entries(quem)) { M[k] = M[k] || z(); M[k].c = s.size; }
for (const c of ($('AC campanhas').first().json.campaigns || [])) { const k = String(c.id) === '3979' ? 'email-00' : ((String(c.name).match(/^\[sem-07-2026-12\].*?(email-\d+)/i) || [])[1] || '').toLowerCase(); if (!k) continue; const e = Number(c.send_amt || 0); if (!e) continue;
  const f = Number(c.hardbounces || 0) + Number(c.softbounces || 0); M[TAG + '-' + k] = { p: brt(c.sdate), e, n: e - f, a: Number(c.uniqueopens || 0), c: Number(c.subscriberclicks || c.uniquelinkclicks || 0), f, r: 0 }; }
const num = (v) => String(v ?? '').replace(/\./g, '').replace(',', '.');
ob.forEach((l, i) => { const o = M[l[0]]; if (!o) return; const p0 = lim(l[11]); if (p0 && (!o.p || p0 < o.p)) o.p = p0; /* a leitura muda a hora na tabela: o 1º envio nunca anda para a frente */ const v = [o.p, o.e, o.n, o.a, o.c, o.f, Math.round(o.r * 100) / 100]; const at = l.slice(11, 18);
  if (v.some((x, j) => j === 0 ? lim(x) !== lim(at[0]) : Number(x) !== Number(num(at[j]) || 0))) ops.push({ op: 'gravar', id: MENS, intervalo: `'ONBOARDING'!L${25 + i}:R${25 + i}`, valores: [[q(v[0]), ...v.slice(1)]] });
  if (o.e > 0 && l[10] !== 'ENVIADO') ops.push({ op: 'gravar', id: MENS, intervalo: `'ONBOARDING'!K${25 + i}:K${25 + i}`, valores: [['ENVIADO']] }); });
const real = linhas.filter(x => x.l[24] !== 'TESTE'); const ct = (f) => real.filter(f).length;
ops.push({ op: 'gravar', id: MENS, intervalo: "'ONBOARDING'!B13:B19", valores: [[real.length], [ct(x => x.l[11] > 0)], [ct(x => x.l[32])], [ct(x => x.l[7] === 'DENTRO')], [ct(x => x.l[34])], [ct(x => x.l[17] > 0)], [ct(x => x.l[15] === 'SIM')]] });
ops.push({ op: 'gravar', id: MENS, intervalo: "'ONBOARDING'!A3:A3", valores: [["'Atualizado em " + agora]] });
return ops.map(json => ({ json }));
