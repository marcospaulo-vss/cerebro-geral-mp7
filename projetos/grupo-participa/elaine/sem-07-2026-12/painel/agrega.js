// [sem-07-2026-12] PAINEL · junta as tabelas do n8n num resumo de contagens. Do lead só o NOME, no Acontecendo agora (ordem do Marcos Paulo, 25/11). Não envia nada.
const TAG = 'sem-07-2026-12', TESTE = '5521967011203';
const T = (n) => { try { return $(n).all().map(i => i.json).filter(x => x && Object.keys(x).length); } catch (e) { return []; } };
const norm = (t) => { t = String(t ?? '').replace(/\D/g, '').replace(/^0+/, ''); if (t.length === 10 || t.length === 11) t = '55' + t; if (t.length === 12 && t.startsWith('55') && '6789'.includes(t[4])) t = t.slice(0, 4) + '9' + t.slice(4); return t; };
/*LIB*/
const agoraMs = Date.now(), brt = (ms) => new Date(ms - 3 * 3600e3).toISOString().slice(0, 16).replace('T', ' '), agora = brt(agoraMs), hoje = agora.slice(0, 10);
const J = (v, d) => { try { return JSON.parse(v); } catch (e) { return d; } };
const P = {}; for (const x of T('Painel guardado')) P[x.chave] = x;
const val = (k, d) => P[k] ? J(P[k].valor, d) : d, qd = (k) => P[k]?.quando || '';
const equipe = new Set(val('equipe', [])), base = val('grupo_base', {}), leads = val('leads', { total: 0, testes: 0, horas: {}, origens: {}, vistos: 0 }), ac = val('ac', { campanhas: [], automacoes: [], lista: 0 }), plan = val('planilha', { canais: {}, linhas: [], vagas: {} }), saude = val('saude', { templates: [], numero: {}, saldo: null }), convites = val('convites', []), liga = val('liga', {}), tpls = val('templates', []), link = val('link', null), metas = val('metas', {}), listas = val('listas', []), verba = val('verba', []), cliques = val('cliques', {}), numeros = val('numeros', []), lives = val('lives', []), materiais = val('materiais', []); const layout = {}; for (const k of Object.keys(P)) if (k.startsWith('layout:')) layout[k.slice(7)] = val(k, {});
const gsf = val('grupos_sf', []), nGru = {}; if (gsf.length) for (const n of Object.keys(base)) if (!gsf.some(g => g.n === n)) delete base[n]; for (const g of gsf) { base[g.n] = { n: g.p, em: g.em }; nGru[g.c] = g.n; } if (link && link.c) link.para = nGru[link.c] || 'outro convite';
const idade = (q) => q ? Math.round((Date.parse(agora.replace(' ', 'T') + 'Z') - Date.parse(q.replace(' ', 'T') + 'Z')) / 60000) : null;
const NOMES = { 'api-00': ['Confirmação de inscrição', 'insc_u4'], 'api-00-grupo': ['Link do grupo', 'resposta ao botão'], 'api-00-pergunta': ['Você já entrou?', 'resposta ao botão'], 'api-00-entrei': ['Boas-vindas', 'resposta ao botão'], 'api-00-ainda': ['Link de novo', 'resposta ao botão'], 'api-00-sair': ['Saída confirmada', 'resposta ao botão'] };
const NM = val('nomes', {}), HK = require('crypto'), quem8 = (t) => NM[HK.createHash('sha256').update('sem07' + String(t || '').replace(/\D/g, '').slice(-8)).digest('hex').slice(0, 10)] || '';
const envTab = T('Envios'), cliTab = T('Cliques'), saiTab = T('Sairam'), gruTab = T('Grupo').filter(x => !(x.quando < '2026-11-25 14:30' && /#[23]\b/.test(x.grupo))).map(x => x.quando < '2026-11-25 15:30' ? { ...x, grupo: String(x.grupo).replace(/#4\b/, '#2') } : x), /* 25/11: #2 e #3 suspensos saíram, #4 virou #2 */  entTab = T('Entregas');
const hora = (q) => String(q || '').slice(0, 13);
function calc(comTeste) {
  const ok = (t) => comTeste || norm(t) !== TESTE;
  const pecas = {}, pe = (c) => pecas[c] = pecas[c] || { codigo: c, env: 0, ent: 0, lid: 0, cli: 0, fal: 0, pen: 0, custo: 0, ult: '' };
  const motivos = {}, hEnt = {}, motP = {};
  for (const e of entTab) { if (!ok(e.telefone)) continue; const c = String(e.codigo).replace(TAG + '-', ''), o = pe(c); o.env++; o.custo += Number(e.custo || 0); if (e.quando > o.ult) o.ult = e.quando;
    if (e.status === 'ENTREGUE' || e.status === 'LIDA') { o.ent++; hEnt[hora(e.quando)] = (hEnt[hora(e.quando)] || 0) + 1; } if (e.status === 'LIDA') o.lid++; if (e.status === 'PENDENTE') o.pen++; if (e.status === 'FALHOU') { o.fal++; const m = e.motivo || 'sem motivo'; motivos[m] = (motivos[m] || 0) + 1; const z = motP[c] = motP[c] || {}; z[m] = (z[m] || 0) + 1; } }
  const onde = { SEM07_GRUPO: 'api-00', SEM07_SAIR: 'api-00', SEM07_ENTREI: 'api-00-pergunta', SEM07_AINDA: 'api-00-pergunta' }, quem = {}, bot = {};
  for (const c of cliTab) { if (!ok(c.telefone)) continue; const k = onde[c.botao] || ('api-' + ((String(c.botao).match(/^SEM07_(\d\d[a-z]?)_/i) || [])[1] || '')); (quem[k] = quem[k] || new Set()).add(c.telefone); (bot[c.botao] = bot[c.botao] || new Set()).add(c.telefone); }
  for (const [k, s] of Object.entries(quem)) if (k !== 'api-') pe(k).cli = s.size;
  for (const [b, s] of Object.entries(bot)) { const m = b.match(/^SEM07_(\d\d[a-z]?)_(.+)$/i), k = m ? 'api-' + m[1].toLowerCase() : onde[b]; if (k) { const o = pe(k); (o.bot = o.bot || {})[m ? m[2] : b.replace('SEM07_', '')] = s.size; } }
  // tempos (mediana em minutos), sem guardar pessoa
  const ms = (q) => Date.parse(String(q).replace(' ', 'T') + ':00Z'), med = (a) => { a = a.filter(x => x >= 0).sort((x, y) => x - y); return a.length ? a[Math.floor((a.length - 1) / 2)] : null; };
  const tEnv = {}, tCli = {}, dC = [], dG = []; for (const e of envTab) if (ok(e.telefone) && String(e.codigo).endsWith('api-00')) tEnv[norm(e.telefone)] = ms(e.quando);
  for (const c of cliTab) if (c.botao === 'SEM07_GRUPO' && ok(c.telefone)) { const t = norm(c.telefone), q = ms(c.quando); if (!tCli[t] || q < tCli[t]) tCli[t] = q; }
  for (const t in tCli) if (tEnv[t]) dC.push((tCli[t] - tEnv[t]) / 6e4);
  const vistoG = new Set(); for (const x of [...gruTab].sort((a, b) => a.quando < b.quando ? -1 : 1)) { const t = norm(x.telefone); if (x.evento === 'ENTROU' && tCli[t] && !vistoG.has(t) && ms(x.quando) >= tCli[t]) { vistoG.add(t); dG.push((ms(x.quando) - tCli[t]) / 6e4); } }
  // 30/11: resultado de cada envio de API pelo último toque: quem entrou num grupo ou apertou Sair conta para a última peça entregue a ele antes (até 24 h)
  let ultApi = () => null, recApi = {};
  { const rec = {}; for (const e of entTab) { if (!ok(e.telefone) || !(e.status === 'ENTREGUE' || e.status === 'LIDA') || /api-00-sair$/.test(e.codigo)) continue; const t = norm(e.telefone); (rec[t] = rec[t] || []).push([ms(e.quando), String(e.codigo).replace(TAG + '-', '')]); }
    for (const t in rec) rec[t].sort((x, y) => x[0] - y[0]); recApi = rec;
    const ult = (t, q) => { let r = null; for (const x of rec[t] || []) { if (x[0] <= q) r = x; else break; } return r && q - r[0] <= 864e5 ? r[1] : null; }; ultApi = ult;
    const ja = new Set(); for (const x of [...gruTab].sort((a, b) => a.quando < b.quando ? -1 : 1)) { if (x.evento !== 'ENTROU' || !ok(x.telefone)) continue; const t = norm(x.telefone), k = t + '|' + x.grupo; if (ja.has(k)) continue; ja.add(k); const c = ult(t, ms(x.quando)); if (c) pe(c).gru = (pecas[c].gru || 0) + 1; }
    for (const x of saiTab) { if (!ok(x.telefone)) continue; const c = ult(norm(x.telefone), ms(x.quando)); if (c) pe(c).sai = (pecas[c].sai || 0) + 1; } }
  // grupo
  const gr = {}, hE = {}, hS = {}; let ent = 0, sai = 0;
  const g = (n) => gr[n] = gr[n] || { nome: n, ent: 0, sai: 0, delta: 0, ult: '' };
  for (const n of Object.keys(base)) g(n);
  for (const x of gruTab) { if (!comTeste && (x.grupo === 'TESTE' || norm(x.telefone) === TESTE)) continue; const n = (String(x.grupo).match(/#\d+/) || [x.grupo])[0], o = g(n), e = x.evento === 'ENTROU', time = equipe.has(norm(x.telefone));
    if (x.quando > (base[n]?.em || '')) o.delta += e ? 1 : -1;
    if (time && !comTeste) continue; if (e) { o.ent++; ent++; hE[hora(x.quando)] = (hE[hora(x.quando)] || 0) + 1; } else { o.sai++; sai++; hS[hora(x.quando)] = (hS[hora(x.quando)] || 0) + 1; } if (x.quando > o.ult) o.ult = x.quando; }
  const conv = {}; for (const c of convites) conv[c.nome] = c; for (const z of gsf) if (conv[z.n] && conv[z.n].c !== z.c) conv[z.n] = { ...conv[z.n], ok: null, novo: true };
  const grupos = Object.values(gr).filter(o => /#\d/.test(o.nome) || comTeste).map(o => ({ ...o, pessoas: base[o.nome] ? base[o.nome].n + o.delta : null, convite: conv[o.nome]?.ok ?? null, cnovo: !!conv[o.nome]?.novo, c: (gsf.find(z => z.n === o.nome) || {}).c || '', lido: (gsf.find(z => z.n === o.nome) || {}).em || '', abertoPara: conv[o.nome]?.titulo || '' })).sort((a, b) => a.nome < b.nome ? -1 : 1);
  const nEnv = envTab.filter(e => ok(e.telefone) && /^api\|/.test(e.chave || '') && String(e.codigo).endsWith('api-00')).length; if (nEnv) { const o = pe('api-00'); o.env = Math.max(o.env, nEnv); o.pen = Math.max(0, o.env - o.ent - o.fal); }
  const tot = Object.values(pecas).reduce((a, o) => { for (const k of ['env', 'ent', 'lid', 'cli', 'fal', 'pen', 'custo']) a[k] += o[k]; return a; }, { env: 0, ent: 0, lid: 0, cli: 0, fal: 0, pen: 0, custo: 0 });
  const insc = leads.total + (comTeste ? leads.testes : 0), conf = pecas['api-00'] || { env: 0, ent: 0, lid: 0 };
  const clG = (bot.SEM07_GRUPO || new Set()).size, entrei = (bot.SEM07_ENTREI || new Set()).size, ainda = (bot.SEM07_AINDA || new Set()).size;
  // inscritos que entraram ou não no grupo (cruza pelo fim do número; quem entra com outro telefone não cruza)
  const HX = (t) => HK.createHash('sha256').update('sem07' + String(t || '').replace(/\D/g, '').slice(-8)).digest('hex').slice(0, 10), ond = {};
  for (const x of [...gruTab].sort((a, b) => a.quando < b.quando ? -1 : 1)) { const h = HX(x.telefone); if (!(h in NM) || equipe.has(norm(x.telefone))) continue; ond[h] = x.evento === 'ENTROU' ? (String(x.grupo).match(/#\d+/) || ['?'])[0] : 'saiu'; }
  const gp = { insc: Object.keys(NM).length, dentro: 0, saiu: 0, por: {}, sem: 0, fora: 0 }; for (const h in ond) { if (ond[h] === 'saiu') gp.saiu++; else { gp.dentro++; gp.por[ond[h]] = (gp.por[ond[h]] || 0) + 1; } } gp.fora = Math.max(0, gp.insc - gp.dentro); gp.sem = Math.max(0, ent - gp.dentro - gp.saiu);
  // 02/12 (Marcos): de onde vem quem entra no grupo. Pela primeira entrada de cada telefone, o último toque antes dela: botão da API de confirmação, página de inscrição (até 30 min), disparo de API (até 24 h). E-mail e SMS não têm clique por pessoa: entram em "sem toque" e aparecem nos cliques por canal.
  const insQ = {}; for (const u of leads.ult || []) if (u[3] && !insQ[u[3]]) insQ[u[3]] = ms(u[0]);
  const eCli = val('email_cli', {}), origem = { botao: 0, pagina: 0, api: 0, email: 0, sem: 0, naoInsc: 0 }, origemApi = {}, origemEmail = {}, vistoO = new Set();
  const ultT = (L, q) => { let r = null; for (const x of L || []) { if (x[0] <= q) r = x; else break; } return r && q - r[0] <= 864e5 ? r : null; };
  for (const x of [...gruTab].sort((a, b) => a.quando < b.quando ? -1 : 1)) { if (x.evento !== 'ENTROU' || !ok(x.telefone) || x.grupo === 'TESTE' || equipe.has(norm(x.telefone))) continue; const t = norm(x.telefone); if (vistoO.has(t)) continue; vistoO.add(t);
    const q = ms(x.quando), h = HX(x.telefone);
    if (!(h in NM)) { origem.naoInsc++; continue; }
    if (tCli[t] && tCli[t] <= q) { origem.botao++; continue; }
    if (insQ[h] && q >= insQ[h] && q - insQ[h] <= 30 * 6e4) { origem.pagina++; continue; }
    const ra = ultT((recApi[t] || []).filter(x => !/^api-00/.test(x[1])), q), re = ultT((eCli[h] || []).map(x => [ms(x[0]), x[1]]).sort((x, y) => x[0] - y[0]), q);
    if (re && (!ra || re[0] >= ra[0])) { origem.email++; origemEmail[re[1]] = (origemEmail[re[1]] || 0) + 1; continue; }
    if (ra) { origem.api++; origemApi[ra[1]] = (origemApi[ra[1]] || 0) + 1; continue; }
    origem.sem++; }
  const cliCanal = { api: 0, email: 0, sms: 0, grupo: 0 }; for (const [k, v] of Object.entries(cliques || {})) { const n = Number(v) || 0, m = String(k).match(/-(ap|e|s|g)$/); if (!m) continue; cliCanal[{ ap: 'api', e: 'email', s: 'sms', g: 'grupo' }[m[1]]] += n; }
  // 30/11 inteligência: onde parou cada inscrito fora do grupo (pelo resumo do número; nada de telefone sai daqui) e leitura por hora do envio
  const seg = { fora: 0, semApi: 0, naoLeu: 0, leuNaoTocou: 0, tocouNaoEntrou: 0, saiu: gp.saiu }, stp = {}, toc = new Set(), porHora = {};
  for (const e of entTab) { if (!ok(e.telefone)) continue; const h = HX(e.telefone), c = String(e.codigo).replace(TAG + '-', ''), lido = e.status === 'LIDA', chegou = lido || e.status === 'ENTREGUE';
    if (h in NM) { const z = stp[h] = stp[h] || { e: 0, l: 0 }; if (chegou) z.e = 1; if (lido) z.l = 1; }
    if (!/^api-00/.test(c) && /^\d\d\d\d-\d\d-\d\d \d\d/.test(String(e.quando))) { const o = porHora[String(e.quando).slice(11, 13)] = porHora[String(e.quando).slice(11, 13)] || [0, 0]; if (chegou) o[0]++; if (lido) o[1]++; } }
  for (const c of cliTab) if (ok(c.telefone) && /^SEM07_(GRUPO|ENTREI)$/.test(c.botao)) toc.add(HX(c.telefone));
  for (const h in NM) { if (ond[h] && ond[h] !== 'saiu') continue; seg.fora++; const z = stp[h] || {}; if (!z.e) seg.semApi++; else if (!z.l) seg.naoLeu++; else if (!toc.has(h)) seg.leuNaoTocou++; else seg.tocouNaoEntrou++; }
  // horas: últimas 24
  const hs = []; for (let i = 23; i >= 0; i--) { const h = brt(agoraMs - i * 3600e3).slice(0, 13); hs.push([h, (leads.horas || {})[h] || 0, hE[h] || 0, hS[h] || 0, hEnt[h] || 0]); }
  // por hora, para o filtro de data: inscritos, enviadas, entregues, lidas, toques, entraram, saíram, falhas, custo
  const bh = {}, B = (q, i, n = 1) => { const h = hora(q); if (h.length < 13) return; (bh[h] = bh[h] || [0, 0, 0, 0, 0, 0, 0, 0, 0])[i] += n; };
  for (const [h, n] of Object.entries(leads.horas || {})) B(h, 0, n);
  for (const e of entTab) if (ok(e.telefone)) { if (e.codigo === TAG + '-api-00') { B(e.quando, 1); if (e.status === 'ENTREGUE' || e.status === 'LIDA') B(e.quando, 2); if (e.status === 'LIDA') B(e.quando, 3); if (e.status === 'FALHOU') B(e.quando, 7); } B(e.quando, 8, Number(e.custo || 0)); }
  for (const t in tCli) B(new Date(tCli[t]).toISOString().slice(0, 16).replace('T', ' '), 4);
  for (const [h, n] of Object.entries(hE)) B(h, 5, n); for (const [h, n] of Object.entries(hS)) B(h, 6, n);
  // acontecimentos (5º campo: nome da pessoa, menos nos botões)
  const fd = [];
  for (const e of entTab) if (ok(e.telefone)) { const c = String(e.codigo).replace(TAG + '-', ''); fd.push([e.quando, 'api', (NOMES[c]?.[0] || c) + ': ' + { ENTREGUE: 'entregue', LIDA: 'lida', PENDENTE: 'enviada', FALHOU: 'falhou' }[e.status], e.status === 'FALHOU', quem8(e.telefone)]); }
  for (const c of cliTab) if (ok(c.telefone)) fd.push([c.quando, 'clique', { SEM07_GRUPO: 'Tocou em Entrar no grupo', SEM07_ENTREI: 'Tocou em Já entrei', SEM07_AINDA: 'Tocou em Ainda não', SEM07_SAIR: 'Tocou em Sair' }[c.botao] || 'Tocou num botão', c.botao === 'SEM07_SAIR']);
  for (const x of gruTab) if (comTeste || (x.grupo !== 'TESTE' && norm(x.telefone) !== TESTE)) { const eq = equipe.has(norm(x.telefone)), nm = eq ? '' : quem8(x.telefone); fd.push([x.quando, 'grupo', (eq ? 'Número da equipe ' : nm ? '' : 'Número sem inscrição ') + (x.evento === 'ENTROU' ? 'entrou no ' : 'saiu do ') + ((String(x.grupo).match(/#\d+/) || ['grupo'])[0]), x.evento !== 'ENTROU', nm]); }
  for (const [q, o, nm] of leads.ult || []) fd.push([q, 'insc', 'Nova inscrição' + (o ? ' · ' + o : ''), false, nm || '']);
  fd.sort((a, b) => a[0] < b[0] ? 1 : -1);
  return { insc, testes: leads.testes || 0, inscHoje: Object.entries(leads.horas || {}).reduce((a, [h, n]) => a + (h.startsWith(hoje) ? n : 0), 0), origens: Object.entries(leads.origens || {}).sort((a, b) => b[1] - a[1]).slice(0, 8),
    pecas: Object.values(pecas).map(o => ({ ...o, nome: NOMES[o.codigo]?.[0] || o.codigo, template: NOMES[o.codigo]?.[1] || '', custo: Math.round(o.custo * 100) / 100, mot: Object.entries(motP[o.codigo] || {}).sort((a, b) => b[1] - a[1]).slice(0, 4) })).sort((a, b) => a.codigo < b.codigo ? -1 : 1), tot: { ...tot, custo: Math.round(tot.custo * 100) / 100 }, tempo: { clique: med(dC), grupo: med(dG) }, porDia: Object.entries(Object.entries(leads.horas || {}).reduce((a, [h, n]) => { const d = h.slice(0, 10); a[d] = (a[d] || 0) + n; return a; }, {})).sort().slice(-15), envReal: envTab.filter(e => norm(e.telefone) !== TESTE).length, motivos: Object.entries(motivos).sort((a, b) => b[1] - a[1]).slice(0, 6),
    botoes: { grupo: clG, entrei, ainda, sair: (bot.SEM07_SAIR || new Set()).size }, gp, saiuApi: saiTab.filter(x => ok(x.telefone)).length, grupos, ent, sai, horas: hs, conf: { env: conf.env, ent: conf.ent, lid: conf.lid }, feed: (() => { const n = {}; return fd.filter(f => (n[f[1]] = (n[f[1]] || 0) + 1) <= 40); })(), bh, seg, porHora, origem, origemApi, origemEmail, cliCanal };
}
// cada lead (últimos inscritos): inscrição, API de confirmação entregue, e-mail de confirmação, entrada no grupo. Só nome e horas.
function cadaLead() { const H8 = (t) => HK.createHash('sha256').update('sem07' + String(t || '').replace(/\D/g, '').slice(-8)).digest('hex').slice(0, 10), A = {}, Gp = {}, em = ac.em || {};
  for (const e of entTab) { if (!String(e.codigo).endsWith('api-00') || norm(e.telefone) === TESTE) continue; const h = H8(e.telefone), ok = e.status === 'ENTREGUE' || e.status === 'LIDA'; const o = A[h] = A[h] || { q: '', st: '' }; if (ok && (!o.q || e.quando < o.q)) { o.q = e.quando; o.st = e.status; } else if (!o.st) o.st = e.status; if (e.status === 'LIDA') o.st = 'LIDA'; }
  for (const x of [...gruTab].sort((a, b) => a.quando < b.quando ? -1 : 1)) if (x.evento === 'ENTROU') { const h = H8(x.telefone); if (!Gp[h]) Gp[h] = x.quando; }
  return (leads.ult || []).slice(-14).reverse().map(u => { const h = u[3] || '', a = A[h] || {}; return { n: u[2] || 'Sem nome', o: u[1] || '', i: u[0], a: a.q || '', as: a.st || '', e: em[h] || '', g: Gp[h] || '' }; }); }
// tabelas completas para as janelas da Saúde do sistema (26/11): só nome, horas e situação. Vão numa chave à parte ("tabelas"), lida só quando alguém abre a janela.
function tabelas() { const H8 = (t) => HK.createHash('sha256').update('sem07' + String(t || '').replace(/\D/g, '').slice(-8)).digest('hex').slice(0, 10), em = ac.em || {}, A = {}, Gp = {}, ST = { ENTREGUE: 'entregue', LIDA: 'lida', PENDENTE: 'enviada', FALHOU: 'falhou' };
  for (const e of entTab) { if (!String(e.codigo).endsWith('api-00') || norm(e.telefone) === TESTE) continue; const h = H8(e.telefone), o = A[h] = A[h] || { q: '', st: '' }, r = { LIDA: 3, ENTREGUE: 2, PENDENTE: 1, FALHOU: 0 }; if (!o.st || r[e.status] > r[o.st]) { o.st = e.status; o.q = e.quando; } }
  for (const x of [...gruTab].sort((a, b) => a.quando < b.quando ? -1 : 1)) { if (x.grupo === 'TESTE' || equipe.has(norm(x.telefone))) continue; Gp[H8(x.telefone)] = [x.quando, x.evento === 'ENTROU' ? (String(x.grupo).match(/#\d+/) || ['grupo'])[0] : 'saiu']; }
  const insc = (leads.ult || []).slice().reverse().map(u => { const h = u[3] || '', a = A[h] || {}, g = Gp[h] || []; return [u[2] || 'Sem nome', u[0], u[1] || '', ST[a.st] || '', a.q || '', em[h] || '', g[1] || '', g[0] || '']; });
  const api = entTab.filter(e => norm(e.telefone) !== TESTE).map(e => { const c = String(e.codigo).replace(TAG + '-', ''); return [e.quando, quem8(e.telefone) || 'Sem inscrição', NOMES[c]?.[0] || c, ST[e.status] || String(e.status || '').toLowerCase(), e.status === 'FALHOU' ? String(e.motivo || '') : '']; }).sort((a, b) => a[0] < b[0] ? 1 : -1).slice(0, 6000);
  const email = Object.entries(em).map(([h, q]) => [NM[h] || 'Sem nome', q]).sort((a, b) => a[1] < b[1] ? 1 : -1);
  const grupo = gruTab.filter(x => x.grupo !== 'TESTE' && norm(x.telefone) !== TESTE).map(x => { const eq = equipe.has(norm(x.telefone)); return [x.quando, eq ? 'Número da equipe' : quem8(x.telefone) || 'Número sem inscrição', x.evento === 'ENTROU' ? 'entrou' : 'saiu', (String(x.grupo).match(/#\d+/) || ['grupo'])[0]]; }).sort((a, b) => a[0] < b[0] ? 1 : -1).slice(0, 6000);
  return { agora, insc, api, email, grupo, camp: ac.campanhas || [] }; }
// agenda da planilha
const L = plan.linhas || [], dt = (l) => { const [d, m, a] = String(l.data).split('/'); return a ? `${a}-${m}-${d} ${String(l.hora).slice(0, 5) || '23:59'}` : ''; };
const fim = new Set(['ENVIADO', 'CANCELADO', 'NÃO ENVIADO']), ab = L.filter(l => !fim.has(l.status)).map(l => ({ ...l, q: dt(l) })).filter(l => l.q).sort((a, b) => a.q < b.q ? -1 : 1);
const real = calc(false), teste = calc(true), usados = new Set();
// números do disparo: os da linha; se a coluna TEMPLATE / NÚMERO tiver o código (api-xx), os da Infobip na hora
const linhas = L.map(l => { const cod = (String(l.det || '').match(/api-[a-z0-9-]+/i) || [])[0]?.toLowerCase(), p = cod && l.canal === 'API' ? real.pecas.find(x => x.codigo === cod) : null; if (cod) usados.add(cod); const o = { ...l, q: dt(l) }; if (p) o.bot = p.bot || null; if (p && p.env) { for (const k of ['env', 'ent', 'lid', 'cli', 'fal', 'custo', 'pen']) o[k] = p[k]; o.vivo = true; } const sl = (String(l.link || '').match(/^https:\/\/o\.guardioesdolegado\.com\.br\/([\w-]+)/) || [])[1]; if (sl && sl in cliques) { o.cli = cliques[sl]; o.cliq = 1; } return o; });
// tabela "API por template": nome, fase, data e cliques do Switchy vêm da linha da planilha que tem o código (26/11)
for (const R of [real, teste]) for (const p of R.pecas) { const l = linhas.find(x => x.canal === 'API' && (String(x.det || '').match(/api-[a-z0-9-]+/i) || [])[0]?.toLowerCase() === p.codigo); if (!l) continue; if (l.peca) p.nome = l.peca; p.etapa = l.etapa || ''; p.q = l.q || ''; p.linha = l.linha; if (l.cliq) { p.cli = l.cli; p.cliq = 1; } else if (l.link) p.semRastreio = 1; }
// revisão: duas pessoas diferentes; se a peça muda, a aprovação cai
const evR = {}; for (const e of T('Revisao')) if (e.acao) (evR[e.chave] = evR[e.chave] || []).push(e);
for (const l of linhas) { l.cod = l.cod || l.canal + '#' + l.linha; l.rev = estadoRev(evR[l.cod] || [], versaoDe(l), temMaterial(l), l.status === 'CANCELADO'); if (l.status === 'ENVIADO') { l.rev.est = 'APROVADO'; l.rev.env = 1; l.rev.mudou = 0; } }
const onb = {}; for (const c in ONB) onb[c] = estadoRev(evR[c] || [], ONB[c].v, true, false);
const soltos = real.pecas.filter(p => !/^api-00/.test(p.codigo) && p.env && !usados.has(p.codigo)), semNum = linhas.filter(l => l.status === 'ENVIADO' && !l.env);
const agenda = { proximos: ab.filter(l => l.q >= agora).slice(0, 14), atrasados: ab.filter(l => l.q < agora).slice(0, 20), cpl: {}, linhas, total: L.length, enviados: L.filter(l => l.status === 'ENVIADO').length };
for (const l of L) { const c = agenda.cpl[l.etapa] = agenda.cpl[l.etapa] || { data: l.data, total: 0, env: 0, canais: {} }; c.total++; if (l.status === 'ENVIADO') c.env++; const k = c.canais[l.canal] = c.canais[l.canal] || [0, 0]; k[1]++; if (l.status === 'ENVIADO') k[0]++; }
// alertas
const al = [], A = (n, t, o) => al.push({ n, t, o });
for (const c of convites) if (c.ok === false && (!gsf.length || gsf.some(z => z.n === c.nome && z.c === c.c))) A('critico', `Convite do grupo ${c.nome} não funciona`, 'Quem cair nele não entra. Gere um convite novo no SendFlow.');
for (const z of gsf) if (z.s) A('critico', `Grupo ${z.n} suspenso (${z.p} pessoas)`, 'O SendFlow marca como suspenso. Confira no WhatsApp e mande o link do grupo novo a quem estava nele.');
if (link && link.ok === false) A('critico', 'Link de entrada (sndflw) não abre o convite', link.msg || '');
saude.templates = tpls;
/* 08/12: avisos de template (Marketing, pausado, qualidade) saíram dos avisos, a pedido do Marcos. A situação segue na aba API › Templates e o alarme urgente no WhatsApp continua. */
if (saude.numero?.qualidade && saude.numero.qualidade !== 'HIGH') A('serio', `Qualidade do 1864: ${saude.numero.qualidade}`, '');
if (saude.numero?.status === 'FLAGGED') A('atencao', 'O 1864 está sinalizado pela Meta (FLAGGED)', `Qualidade ${{ HIGH: 'alta', MEDIUM: 'média', LOW: 'baixa' }[saude.numero.qualidade] || '?'}, última mudança em ${String(saude.numero.desde || '').slice(8, 10)}/${String(saude.numero.desde || '').slice(5, 7)}.`);
/* 30/11: aviso de % de falha por peça saiu, a pedido do Marcos (a falha segue no número de cada envio) */ for (const a of ac.automacoes || []) if (String(a.status) !== '1') A('atencao', `${a.nome} está desligada`, 'Ligue na aba E-mail.');
if ((ac.semForm || []).length && (ac.automacoes || []).some(a => a.id === '654' && String(a.status) === '1')) if (0) A('critico', `E-mails ${ac.semForm.map(x => x.slice(-2)).join(' e ')} ainda citam o formulário no ActiveCampaign`, 'A versão nova, sem formulário, está em Aprovação. Saem a partir de 28/11.');
{ const a3 = (ac.automacoes || []).find(a => a.id === '653'), fl = a3 ? real.insc - a3.ent : 0; if (a3 && fl > 3) A('critico', `${fl} inscritos não entraram no e-mail de confirmação`, 'Eles se inscreveram antes da troca do gatilho para a lista da página (25/11, 10h16).'); }
if (soltos.length) A('serio', `${soltos.length} disparo(s) de API sem linha na planilha: ${soltos.map(p => p.codigo).join(', ')}`, 'Ponha o código na coluna TEMPLATE / NÚMERO da linha do disparo.');
const vivas = linhas.filter(l => !fim.has(l.status) && l.q && l.q >= agora), lim48 = brt(agoraMs + 48 * 3600e3), semAp = vivas.filter(l => l.q <= lim48 && l.rev.est !== 'APROVADO' && l.rev.est !== 'CANCELADO'), agNao = vivas.filter(l => /AGEND|PROGR/.test(l.status) && ['REPROVADO', 'AJUSTE', 'CANCELADO'].includes(l.rev.est));
if (agNao.length) A('critico', `${agNao.length} peça(s) agendadas sem estar aprovadas`, agNao.slice(0, 3).map(l => l.peca + ' (' + l.canal + ', ' + l.rev.est.toLowerCase() + ')').join('; ') + '. Cancele na ferramenta.');
if (semAp.length) A('serio', `${semAp.length} peça(s) saem em até 48 horas e ainda não foram aprovadas`, 'Veja em Aprovação.');
if (semNum.length) A('atencao', `${semNum.length} disparo(s) enviados sem métrica na planilha`, 'Veja em Agenda, Diário de disparos.');
if (real.insc > 0 && real.conf.env === 0) A('atencao', `${real.insc} inscrito(s) e nenhuma API enviada`, liga.api ? 'O onboarding está ligado: confira o fluxo.' : 'O onboarding da API está desligado.');
if (agenda.atrasados.length) A('serio', `${agenda.atrasados.length} disparo(s) com a hora passada e sem status final`, 'Veja em Agenda.');
for (const [k, n, lim] of [['leads', 'Inscrições', 15], ['ac', 'E-mail', 15], ['planilha', 'Planilha', 40], ['saude', 'Links e templates', 45]]) { const i = idade(qd(k)); if (i === null || i > lim) A('serio', `${n}: sem leitura ${i === null ? 'ainda' : 'há ' + i + ' min'}`, 'O número pode estar velho.'); }
for (const l of listas) { if (l.cod === 'L01') l.pes = real.insc; if (l.cod === 'L05') l.pes = ac.lista; }
const ordem = { critico: 0, serio: 1, atencao: 2 }; al.sort((a, b) => ordem[a.n] - ordem[b.n]);
/* 08/12: cada aviso guarda quando apareceu pela 1ª vez (vem do resumo anterior; some e volta = data nova) */ { const ant = {}; for (const x of (val('agg', {}).alertas || [])) if (x && x.t && x.desde) ant[x.t] = x.desde; for (const x of al) x.desde = ant[x.t] || agora; }
const r = { agora, ms: agoraMs, lidos: { leads: qd('leads'), ac: qd('ac'), planilha: qd('planilha'), saude: qd('saude'), templates: qd('templates'), link: qd('link'), listas: qd('listas') }, real, teste, metas, listas, verba, lives, materiais, onb, numeros, layout, liga, vagas: plan.vagas || {}, email: { ...ac, em: undefined, dia: val('ac_dia', {}) }, cada: cadaLead(), avisos: val('avisos', []).slice(-200), saude: { ...saude, link, convites, convitesEm: qd('convites') }, agenda, alertas: al };
return [{ json: { chave: 'agg', valor: JSON.stringify(r), quando: String(agoraMs), tab: JSON.stringify(tabelas()) } }];
