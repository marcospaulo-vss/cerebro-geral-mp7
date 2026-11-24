// [sem-07-2026-12] PAINEL · junta as tabelas do n8n num resumo SEM dado de pessoa (só contagens). Não envia nada.
const TAG = 'sem-07-2026-12', TESTE = '5521967011203';
const T = (n) => { try { return $(n).all().map(i => i.json).filter(x => x && Object.keys(x).length); } catch (e) { return []; } };
const norm = (t) => { t = String(t ?? '').replace(/\D/g, '').replace(/^0+/, ''); if (t.length === 10 || t.length === 11) t = '55' + t; if (t.length === 12 && t.startsWith('55') && '6789'.includes(t[4])) t = t.slice(0, 4) + '9' + t.slice(4); return t; };
const agoraMs = Date.now(), brt = (ms) => new Date(ms - 3 * 3600e3).toISOString().slice(0, 16).replace('T', ' '), agora = brt(agoraMs), hoje = agora.slice(0, 10);
const J = (v, d) => { try { return JSON.parse(v); } catch (e) { return d; } };
const P = {}; for (const x of T('Painel guardado')) P[x.chave] = x;
const val = (k, d) => P[k] ? J(P[k].valor, d) : d, qd = (k) => P[k]?.quando || '';
const equipe = new Set(val('equipe', [])), base = val('grupo_base', {}), leads = val('leads', { total: 0, testes: 0, horas: {}, origens: {}, vistos: 0 }), ac = val('ac', { campanhas: [], automacoes: [], lista: 0 }), plan = val('planilha', { canais: {}, linhas: [] }), saude = val('saude', { templates: [], numero: {}, saldo: null }), convites = val('convites', []), link = val('link', null);
const idade = (q) => q ? Math.round((Date.parse(agora.replace(' ', 'T') + 'Z') - Date.parse(q.replace(' ', 'T') + 'Z')) / 60000) : null;
const NOMES = { 'api-00': ['Confirmação de inscrição', 'insc_u1'], 'api-00-grupo': ['Link do grupo', 'resposta ao botão'], 'api-00-pergunta': ['Você já entrou?', 'resposta ao botão'], 'api-00-entrei': ['Boas-vindas', 'resposta ao botão'], 'api-00-ainda': ['Link de novo', 'resposta ao botão'], 'api-00-sair': ['Saída confirmada', 'resposta ao botão'] };
const envTab = T('Envios'), cliTab = T('Cliques'), saiTab = T('Sairam'), gruTab = T('Grupo'), entTab = T('Entregas');
const hora = (q) => String(q || '').slice(0, 13);
function calc(comTeste) {
  const ok = (t) => comTeste || norm(t) !== TESTE;
  const pecas = {}, pe = (c) => pecas[c] = pecas[c] || { codigo: c, env: 0, ent: 0, lid: 0, cli: 0, fal: 0, pen: 0, custo: 0, ult: '' };
  const motivos = {}, hEnt = {};
  for (const e of entTab) { if (!ok(e.telefone)) continue; const c = String(e.codigo).replace(TAG + '-', ''), o = pe(c); o.env++; o.custo += Number(e.custo || 0); if (e.quando > o.ult) o.ult = e.quando;
    if (e.status === 'ENTREGUE' || e.status === 'LIDA') { o.ent++; hEnt[hora(e.quando)] = (hEnt[hora(e.quando)] || 0) + 1; } if (e.status === 'LIDA') o.lid++; if (e.status === 'PENDENTE') o.pen++; if (e.status === 'FALHOU') { o.fal++; const m = e.motivo || 'sem motivo'; motivos[m] = (motivos[m] || 0) + 1; } }
  const onde = { SEM07_GRUPO: 'api-00', SEM07_SAIR: 'api-00', SEM07_ENTREI: 'api-00-pergunta', SEM07_AINDA: 'api-00-pergunta' }, quem = {}, bot = {};
  for (const c of cliTab) { if (!ok(c.telefone)) continue; const k = onde[c.botao] || ('api-' + ((String(c.botao).match(/^SEM07_(\d\d[a-z]?)_/i) || [])[1] || '')); (quem[k] = quem[k] || new Set()).add(c.telefone); (bot[c.botao] = bot[c.botao] || new Set()).add(c.telefone); }
  for (const [k, s] of Object.entries(quem)) if (k !== 'api-') pe(k).cli = s.size;
  // grupo
  const gr = {}, hE = {}, hS = {}; let ent = 0, sai = 0;
  const g = (n) => gr[n] = gr[n] || { nome: n, ent: 0, sai: 0, delta: 0, ult: '' };
  for (const n of Object.keys(base)) g(n);
  for (const x of gruTab) { if (!comTeste && (x.grupo === 'TESTE' || norm(x.telefone) === TESTE)) continue; const n = (String(x.grupo).match(/#\d+/) || [x.grupo])[0], o = g(n), e = x.evento === 'ENTROU', time = equipe.has(norm(x.telefone));
    if (x.quando > (base[n]?.em || '')) o.delta += e ? 1 : -1;
    if (time && !comTeste) continue; if (e) { o.ent++; ent++; hE[hora(x.quando)] = (hE[hora(x.quando)] || 0) + 1; } else { o.sai++; sai++; hS[hora(x.quando)] = (hS[hora(x.quando)] || 0) + 1; } if (x.quando > o.ult) o.ult = x.quando; }
  const conv = {}; for (const c of convites) conv[c.nome] = c;
  const grupos = Object.values(gr).filter(o => /#\d/.test(o.nome) || comTeste).map(o => ({ ...o, pessoas: base[o.nome] ? base[o.nome].n + o.delta : null, convite: conv[o.nome]?.ok ?? null, abertoPara: conv[o.nome]?.titulo || '' })).sort((a, b) => a.nome < b.nome ? -1 : 1);
  const tot = Object.values(pecas).reduce((a, o) => { for (const k of ['env', 'ent', 'lid', 'cli', 'fal', 'pen', 'custo']) a[k] += o[k]; return a; }, { env: 0, ent: 0, lid: 0, cli: 0, fal: 0, pen: 0, custo: 0 });
  const insc = leads.total + (comTeste ? leads.testes : 0), conf = pecas['api-00'] || { env: 0, ent: 0, lid: 0 };
  const clG = (bot.SEM07_GRUPO || new Set()).size, entrei = (bot.SEM07_ENTREI || new Set()).size, ainda = (bot.SEM07_AINDA || new Set()).size;
  // horas: últimas 24
  const hs = []; for (let i = 23; i >= 0; i--) { const h = brt(agoraMs - i * 3600e3).slice(0, 13); hs.push([h, (leads.horas || {})[h] || 0, hE[h] || 0, hS[h] || 0, hEnt[h] || 0]); }
  // acontecimentos (sem dado de pessoa)
  const fd = [];
  for (const e of entTab) if (ok(e.telefone)) { const c = String(e.codigo).replace(TAG + '-', ''); fd.push([e.quando, 'api', (NOMES[c]?.[0] || c) + ': ' + { ENTREGUE: 'entregue', LIDA: 'lida', PENDENTE: 'enviada', FALHOU: 'falhou' }[e.status], e.status === 'FALHOU']); }
  for (const c of cliTab) if (ok(c.telefone)) fd.push([c.quando, 'clique', { SEM07_GRUPO: 'Tocou em Entrar no grupo', SEM07_ENTREI: 'Tocou em Já entrei', SEM07_AINDA: 'Tocou em Ainda não', SEM07_SAIR: 'Tocou em Sair' }[c.botao] || 'Tocou num botão', c.botao === 'SEM07_SAIR']);
  for (const x of gruTab) if (comTeste || (x.grupo !== 'TESTE' && norm(x.telefone) !== TESTE)) fd.push([x.quando, 'grupo', (equipe.has(norm(x.telefone)) ? 'Número da equipe ' : 'Pessoa ') + (x.evento === 'ENTROU' ? 'entrou no ' : 'saiu do ') + ((String(x.grupo).match(/#\d+/) || ['grupo'])[0]), x.evento !== 'ENTROU']);
  fd.sort((a, b) => a[0] < b[0] ? 1 : -1);
  return { insc, testes: leads.testes || 0, inscHoje: Object.entries(leads.horas || {}).reduce((a, [h, n]) => a + (h.startsWith(hoje) ? n : 0), 0), origens: Object.entries(leads.origens || {}).sort((a, b) => b[1] - a[1]).slice(0, 8),
    pecas: Object.values(pecas).map(o => ({ ...o, nome: NOMES[o.codigo]?.[0] || o.codigo, template: NOMES[o.codigo]?.[1] || '', custo: Math.round(o.custo * 100) / 100 })).sort((a, b) => a.codigo < b.codigo ? -1 : 1), tot: { ...tot, custo: Math.round(tot.custo * 100) / 100 }, motivos: Object.entries(motivos).sort((a, b) => b[1] - a[1]).slice(0, 6),
    botoes: { grupo: clG, entrei, ainda, sair: (bot.SEM07_SAIR || new Set()).size }, saiuApi: saiTab.filter(x => ok(x.telefone)).length, grupos, ent, sai, horas: hs, conf: { env: conf.env, ent: conf.ent, lid: conf.lid }, feed: fd.slice(0, 40) };
}
// agenda da planilha
const L = plan.linhas || [], dt = (l) => { const [d, m, a] = String(l.data).split('/'); return a ? `${a}-${m}-${d} ${String(l.hora).slice(0, 5)}` : ''; };
const fim = new Set(['ENVIADO', 'CANCELADO', 'NÃO ENVIADO']), ab = L.filter(l => !fim.has(l.status)).map(l => ({ ...l, q: dt(l) })).filter(l => l.q).sort((a, b) => a.q < b.q ? -1 : 1);
const agenda = { proximos: ab.filter(l => l.q >= agora).slice(0, 14), atrasados: ab.filter(l => l.q < agora).slice(0, 20), cpl: {}, total: L.length, enviados: L.filter(l => l.status === 'ENVIADO').length };
for (const l of L) { const c = agenda.cpl[l.etapa] = agenda.cpl[l.etapa] || { data: l.data, total: 0, env: 0, canais: {} }; c.total++; if (l.status === 'ENVIADO') c.env++; const k = c.canais[l.canal] = c.canais[l.canal] || [0, 0]; k[1]++; if (l.status === 'ENVIADO') k[0]++; }
const real = calc(false), teste = calc(true);
// alertas
const al = [], A = (n, t, o) => al.push({ n, t, o });
for (const c of convites) if (c.ok === false) A('critico', `Convite do grupo ${c.nome} não funciona`, 'Quem cair nele não entra. Gere um convite novo no SendFlow.');
if (link && link.ok === false) A('critico', 'Link de entrada (sndflw) não abre o convite', link.msg || '');
for (const t of saude.templates || []) { if (t.status !== 'APPROVED') A('serio', `Template ${t.nome} está ${t.status}`, ''); if (t.categoria && t.categoria !== 'UTILITY') A('critico', `Template ${t.nome} virou ${t.categoria}`, 'Custa cerca de 6 vezes mais.'); if (t.qualidade === 'LOW') A('serio', `Template ${t.nome} com qualidade baixa`, ''); }
if (saude.numero?.qualidade && saude.numero.qualidade !== 'HIGH') A('serio', `Qualidade do 1864: ${saude.numero.qualidade}`, '');
if (saude.numero?.status === 'FLAGGED') A('atencao', 'O 1864 está sinalizado pela Meta (FLAGGED)', `Qualidade ${{ HIGH: 'alta', MEDIUM: 'média', LOW: 'baixa' }[saude.numero.qualidade] || '?'}, última mudança em ${String(saude.numero.desde || '').slice(8, 10)}/${String(saude.numero.desde || '').slice(5, 7)}.`);
for (const p of real.pecas) if (p.env >= 20 && p.fal / p.env > 0.1) A('serio', `${p.nome}: ${Math.round(100 * p.fal / p.env)}% de falha`, `${p.fal} de ${p.env} mensagens`);
for (const a of ac.automacoes || []) if (String(a.status) !== '1') A('atencao', `${a.nome} está desligada`, 'Liga só com a ordem do Marcos Paulo.');
if (real.insc > 0 && real.conf.env === 0) A('atencao', `${real.insc} inscrito(s) e nenhuma API enviada`, 'O envio automático está desligado (trava).');
if (agenda.atrasados.length) A('serio', `${agenda.atrasados.length} disparo(s) com a hora passada e sem status final`, 'Veja em Agenda.');
for (const [k, n, lim] of [['leads', 'Inscrições', 15], ['ac', 'E-mail', 15], ['planilha', 'Planilha', 40], ['saude', 'Links e templates', 45]]) { const i = idade(qd(k)); if (i === null || i > lim) A('serio', `${n}: sem leitura ${i === null ? 'ainda' : 'há ' + i + ' min'}`, 'O número pode estar velho.'); }
const ordem = { critico: 0, serio: 1, atencao: 2 }; al.sort((a, b) => ordem[a.n] - ordem[b.n]);
const r = { agora, ms: agoraMs, lidos: { leads: qd('leads'), ac: qd('ac'), planilha: qd('planilha'), saude: qd('saude') }, real, teste, email: ac, saude: { ...saude, link, convites, convitesEm: qd('convites') }, agenda, alertas: al };
return [{ json: { chave: 'agg', valor: JSON.stringify(r), quando: String(agoraMs) } }];
