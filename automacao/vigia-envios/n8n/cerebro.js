// tipo: código do n8n · atualizado: 2026-12-07
// VIGIA DE ENVIOS no n8n (porte do vigia.py, pedido do Marcos Paulo em 07/12: "sem depender do PC, a cada 5 minutos").
// Como funciona: este nó é o "cérebro" de um laço. A cada volta ele roda a conferência inteira do começo, usando as
// respostas já recebidas nesta execução (R.cache). Quando precisa de uma resposta nova, devolve UM pedido
// ({svc, method, url, body}); o Switch manda para o nó HTTP com a credencial certa, e a resposta volta para cá.
// Quando tudo foi lido e gravado, devolve {svc:'fim'} e o estado (S.est) fica salvo para a próxima rodada.
// Chaves: só nas credenciais do n8n. Nada de dado de lead.
const CFG = /*CFG*/{};
const SEED = /*SEED*/null;
const K = /*K*/{};   // endereços e números fixos (sem chaves)
const CAP_SF = 6;          // consultas ao SendFlow por rodada (12 rodadas/h = 72/h; o painel do seminário usa ~20/h; limite 120/h)
const CAP_IB = 250;        // janelas do log da Infobip por rodada
const PRECO = { UTILITY: 0.08, MARKETING: 0.47, AUTHENTICATION: 0.08 };

const S = $getWorkflowStaticData('global');
const EXEC = $execution.id;
if (!S.run || S.run.exec !== EXEC) S.run = { exec: EXEC, agora: Date.now(), cache: {}, tries: {}, iter: 0, pend: null };
const R = S.run;
R.iter++;
if (R.iter > 900) { delete S.run; throw new Error('vigia: laço passou de 900 voltas'); }

// ---------- resposta do pedido anterior ----------
if (R.pend) {
  const p = R.pend; R.pend = null;
  const j = $input.first().json || {};
  if (p.svc === 'iblog') {
    R.cache[p.key] = j.erro ? { erro: j.erro } : { n: j.n || 0, st: j.st || {}, preco: j.preco || 0 };
  } else {
    const sc = j.statusCode || 0, b = j.body;
    if (p.svc === 'ponte') {
      if (b && b.ok) R.cache[p.key] = b.r === undefined ? null : b.r;
      else {
        R.tries[p.key] = (R.tries[p.key] || 0) + 1;
        if (R.tries[p.key] >= 3) R.cache[p.key] = { __erro: 'ponte: ' + ((b && b.erro) || ('HTTP ' + sc)) };
      }
    } else if (p.svc === 'sf') {
      R.cache[p.key] = sc >= 200 && sc < 300 ? b : sc === 404 ? 'nao-existe' : (sc === 403 || sc === 429) ? 'sem-cota' : 'erro ' + sc;
    } else {
      R.cache[p.key] = sc >= 200 && sc < 300 ? (b === undefined ? {} : b) : { __erro: 'HTTP ' + sc };
    }
  }
}

// ---------- utilidades ----------
class Need { constructor(spec) { this.spec = spec; } }
function req(key, spec) { if (key in R.cache) return R.cache[key]; throw new Need({ key, ...spec }); }
const AGORA = new Date(R.agora);
const OFS = 3 * 3600e3;  // Brasília, UTC-3 (sem horário de verão)
const pad = n => String(n).padStart(2, '0');
function br(d) { if (!d) return ''; const x = new Date(d.getTime() - OFS); return `${pad(x.getUTCDate())}/${pad(x.getUTCMonth() + 1)} ${pad(x.getUTCHours())}:${pad(x.getUTCMinutes())}`; }
function bsb(y, mo, d, h, mi) { return new Date(Date.UTC(y, mo - 1, d, h, mi) + OFS); }
function iso(s) { if (!s) return null; const d = new Date(s); return isNaN(d) ? null : d; }
function num(s) {
  if (typeof s === 'boolean') return null;
  if (typeof s === 'number') return s;
  s = String(s == null ? '' : s).trim().replace('R$', '').replace('%', '').trim();
  if (!s) return null;
  if (/^-?[\d.]+(,\d+)?$/.test(s)) { const v = parseFloat(s.replace(/\./g, '').replace(',', '.')); return isNaN(v) ? null : v; }
  const v = parseFloat(s); return isNaN(v) || !/^-?\d+(\.\d+)?$/.test(s) ? null : v;
}
function pct(a, b) { return a != null && b ? (a / b * 100).toFixed(1).replace('.', ',') + '%' : ''; }
function col(n) { let s = ''; while (n >= 0) { s = String.fromCharCode(65 + n % 26) + s; n = Math.floor(n / 26) - 1; } return s; }
function cidx(s) { let n = 0; for (const ch of s) n = n * 26 + ch.charCodeAt(0) - 64; return n - 1; }
const minutos = (a, b) => (a.getTime() - b.getTime()) / 60000;
const LOG = [];

// ---------- ferramentas ----------
let wN = 0;
function ponte(op, sid, extra) {
  const r = req(`p:${op}:${sid}:${extra && extra.intervalo || ''}:${op === 'gravar' || op === 'limpar' ? wN++ : ''}`,
    { svc: 'ponte', method: 'POST', url: K.ponte, body: { op, id: sid, ...(extra || {}) } });
  if (r && r.__erro) throw new Error(r.__erro);
  return r;
}
function sf(path) {
  const key = 'sf:' + path;
  if (key in R.cache) return R.cache[key];
  const feitos = Object.keys(R.cache).filter(k => k.startsWith('sf:') && k !== 'sf:/accounts');
  if (feitos.some(k => R.cache[k] === 'sem-cota') || feitos.length >= CAP_SF) return 'sem-cota';
  return req(key, { svc: 'sf', method: 'GET', url: 'https://sendflow.pro/sendapi' + path });
}
function acCampanhas(tag) {
  const out = {};
  for (const off of [0, 100, 200]) {
    const d = req('ac:' + off, { svc: 'ac', method: 'GET', url: `${K.ac}/api/3/campaigns?limit=100&offset=${off}&orders%5Bcdate%5D=DESC` });
    const L = (d && d.campaigns) || [];
    for (const c of L) if ((c.name || '').includes(tag)) out[String(c.id)] = c;
    if (L.length < 100) break;
  }
  return out;
}
function ibTemplates(rem) {
  const d = req('ibt:' + rem, { svc: 'ib_get', method: 'GET', url: `${K.ib}/whatsapp/2/senders/${rem}/templates` });
  const o = {}; for (const t of (d && d.templates) || []) o[t.name] = t.category; return o;
}
function fmtIB(d) { return d.toISOString().replace(/Z$/, '+0000'); }   // 15/12: com milissegundos; envio de 1.103 saiu em 0,3 s e a janela mínima de 1 s devolvia só 999
function ibBulk(bulk, ini) {
  // envio inteiro no log (até 48 h), em janelas de tempo: cada consulta devolve no máximo 1.000
  let t = ini.getTime(); const fim = t + 3 * 3600e3; let w = 30e3; const st = {}; let tot = 0, preco = 0, n = 0;
  while (t < fim) {
    if (++n > CAP_IB) throw new Error('log da Infobip grande demais para uma rodada');
    const a = new Date(t), b = new Date(t + w);
    const url = `${K.ib}/whatsapp/2/logs?bulkId=${encodeURIComponent(bulk)}&sentSince=${encodeURIComponent(fmtIB(a))}&sentUntil=${encodeURIComponent(fmtIB(b))}&limit=1000`;
    const r = req(`ibl:${bulk}:${t}:${w}`, { svc: 'iblog', method: 'GET', url, bulk });
    if (r.erro) throw new Error('log da Infobip: ' + r.erro);
    if (r.n >= 900 && w > 20) { w = Math.max(20, Math.floor(w / 2)); continue; }  // 09/12: a Infobip corta antes de 1.000 (voltou 998 e 997); com >= 1000 o vigia contava só a 1ª página
    for (const [g, c] of Object.entries(r.st)) { st[g] = (st[g] || 0) + c; tot += c; }
    preco += r.preco; t += w;
    if (r.n < 300) w = Math.min(w * 2, 600e3);
  }
  if (!tot) return null;
  return { total: tot, entregues: st.DELIVERED || 0, pendentes: st.PENDING || 0,
           falhas: (st.REJECTED || 0) + (st.UNDELIVERABLE || 0) + (st.EXPIRED || 0), custo: Math.round(preco * 100) / 100 };
}
function switchy(doms) {
  const out = {};
  for (const d of doms) {
    const r = req('sw:' + d, { svc: 'sw', method: 'POST', url: 'https://graphql.switchy.io/v1/graphql',
      body: { query: `{links(where:{domain:{_eq:"${d}"}},limit:10000){id clicks}}` } });
    for (const l of (r && r.data && r.data.links) || []) out[l.id] = l.clicks;
  }
  return out;
}
function cliquesDoLink(link, sw) {
  const slug = String(link || '').trim().replace(/\/+$/, '').split('/').pop();
  if (!slug) return null;
  if (slug.includes('NN') || slug.includes('<')) {
    const esc = slug.replace(/[.*+?^${}()|[\]\\]/g, '\\$&').replace('NN', '\\d\\d').replace('<assunto>', '.+');
    const rx = new RegExp('^' + esc + '$'); const v = Object.entries(sw).filter(([s]) => rx.test(s)).map(([, c]) => c);
    return v.length ? v.reduce((a, b) => a + b, 0) : null;
  }
  return slug in sw ? sw[slug] : null;
}

// ---------- colunas ----------
const SIN = { status: ['STATUS'], env: ['ENVIADOS'], ent: ['ENTREGUES'], pent: ['% ENTREGA'], lid: ['LIDOS', 'ABERTOS'],
  plid: ['% LIDOS', '% ABERTURA'], cli: ['CLIQUES'], pcli: ['% CLIQUE'], fal: ['FALHAS'], pfal: ['% FALHAS'],
  custo: ['CUSTO (R$)'], id: ['ID NA FERRAMENTA'], cest: ['CUSTO ESTIMADO (R$)'], creal: ['CUSTO REAL (R$)'],
  vig: ['VIGIA'], link: ['LINK'], data: ['DATA'], hora: ['HORÁRIO'], peca: ['PEÇA / CAMPANHA'],
  pub: ['PÚBLICO / LISTA'], fmt: ['FORMATO / CONTA', 'TIPO DE FLUXO'], codlista: ['CÓDIGO DA LISTA'] };
const NOVAS = ['ID NA FERRAMENTA', 'CUSTO ESTIMADO (R$)', 'CUSTO REAL (R$)', 'VIGIA'];
function quandoLinha(r, m) {
  const d = String('data' in m ? r[m.data] || '' : ''), h = String('hora' in m ? r[m.hora] || '' : '');
  const dm = d.match(/(\d\d)\/(\d\d)\/(\d{4})/), hm = h.match(/(\d\d):(\d\d)/);
  if (!dm) return null;
  return bsb(+dm[3], +dm[2], +dm[1], hm ? +hm[1] : 12, hm ? +hm[2] : 0);
}

// ---------- marcos (quando ler de novo) ----------
function momentoDevido(est, chave, base, marcos) {
  if (!base) return true;
  const feitos = ((est.marcos = est.marcos || {})[chave] = est.marcos[chave] || []);
  const passado = minutos(AGORA, base);
  for (const mk of marcos) if (passado >= mk && !feitos.includes(mk)) return mk;
  return null;
}
function marcaFeitos(est, chave, base, marcos) {
  const passado = base ? minutos(AGORA, base) : 1e9;
  const f = ((est.marcos = est.marcos || {})[chave] = est.marcos[chave] || []);
  for (const mk of marcos) if (passado >= mk && !f.includes(mk)) f.push(mk);
}

// ---------- conferência por canal ----------
function confereGrupo(est, ids, q) {
  const tot = { env: 0, ent: 0, lid: 0 }; const status = new Set(); const erros = []; let agendado = null;
  est.sf = est.sf || {};
  for (const a of ids) {
    const c = (est.sf[a] = est.sf[a] || {});
    if (c.final === 'erro') { status.add('NÃO ENVIADO'); erros.push(c.erro || ''); continue; }
    if (c.final === 'cancelado') { status.add('CANCELADO'); continue; }
    let sched = iso(c.scheduledTo);
    const precisa = !c.processed && (!c.lido_em || (sched && AGORA > new Date(sched.getTime() + 10 * 60e3)) || minutos(AGORA, iso(c.lido_em)) > 180);
    if (precisa) {
      const r = sf('/actions/' + a);
      if (r === 'nao-existe') { c.final = 'cancelado'; status.add('CANCELADO'); continue; }
      if (r && typeof r === 'object') {
        Object.assign(c, { scheduledTo: r.scheduledTo, processed: r.processed, success: r.success,
          erro: ((r.error || {}).message) || '', conta: r.accountId, release: r.releaseId, lido_em: AGORA.toISOString() });
        if (r.processed && r.success === false) c.final = 'erro';
      }
    }
    sched = iso(c.scheduledTo);
    if (c.final === 'erro') { status.add('NÃO ENVIADO'); erros.push(c.erro || ''); continue; }
    { const qq = sched || q; if (!c.processed && qq && AGORA > new Date(qq.getTime() + 10 * 60e3)) { status.add('SEM LEITURA'); continue; } }   // passou do horário e não deu para ler (limite do SendFlow): não rebaixa a linha para AGENDADO
    if (!c.processed) { status.add('AGENDADO'); if (sched && (!agendado || sched < agendado)) agendado = sched; continue; }
    const MK = [40, 180, 1440, 4320];
    if (momentoDevido(est, 'sf:' + a, sched, MK) != null || !('m' in c)) {
      const r = sf(`/actions/${a}/message-metrics`);
      if (r && typeof r === 'object' && r.totals) { c.m = r.totals; c.m_em = AGORA.toISOString(); marcaFeitos(est, 'sf:' + a, sched, MK); }
    }
    const m = c.m || {}; status.add('ENVIADO');
    tot.env += m.recipients || 0; tot.ent += Math.min(m.recipients || 0, (m.delivered || 0) + (m.read || 0)); tot.lid += m.read || 0;   // delivered e read são contadores separados (quem leu sai do delivered): entregues = soma, limitada aos destinatários
  }
  let st = '';
  if (status.has('ENVIADO') && status.has('NÃO ENVIADO')) st = 'ENVIADO EM PARTE';
  else if (status.has('ENVIADO')) st = 'ENVIADO';
  else if (status.has('NÃO ENVIADO')) st = 'NÃO ENVIADO';
  else if (status.has('AGENDADO')) st = 'AGENDADO';
  else if (status.has('CANCELADO')) st = 'CANCELADO';
  if (status.has('SEM LEITURA')) st = '';   // sem leitura completa: não mexe no status nem nos números da linha
  return { status: st, agendado, erro: [...new Set(erros.filter(Boolean))].sort().join('; '), ...tot };
}
function confereEmail(ids, acs) {
  const cs = ids.map(i => acs[i]).filter(Boolean);
  if (!cs.length) return null;
  const stt = new Set(cs.map(c => String(c.status)));
  const n = (k, l) => l.reduce((a, c) => a + (parseInt(c[k]) || 0), 0);
  const env = cs.filter(c => ['2', '5'].includes(String(c.status)));
  let st;
  if (env.length) st = [...stt].every(x => x === '5') ? 'ENVIADO' : (stt.has('2') ? 'ENVIANDO' : 'ENVIADO EM PARTE');
  else if (stt.has('1')) st = 'AGENDADO';
  else if (stt.has('3') || stt.has('4')) st = 'CANCELADO';
  else st = 'RASCUNHO (não agendado)';
  const s = n('send_amt', env), b = n('hardbounces', env) + n('softbounces', env);
  const ags = cs.filter(c => String(c.status) === '1' && c.sdate).map(c => iso(c.sdate)).filter(Boolean).sort((a, b) => a - b);
  return { status: st, env: s, ent: s - b, lid: n('uniqueopens', env), cli: n('uniquelinkclicks', env), fal: b,
    agendado: ags[0] || null, descad: n('unsubscribes', env), qtd: env.length, total: cs.length };
}
function confereApi(est, bulk, q, tpls, texto) {
  const c = ((est.ib = est.ib || {})[bulk] = est.ib[bulk] || {});
  let cat = null;
  for (const [nome, ct] of Object.entries(tpls)) if (nome && (nome === c.template || texto.includes(nome))) { cat = ct; c.template = c.template || nome; }
  if (c.template && c.template in tpls) cat = tpls[c.template];
  c.categoria = cat || c.categoria;
  let ini = null;
  const mq = String(c.quando || '').match(/(\d\d)\/(\d\d) (\d\d):(\d\d)/);
  if (mq) ini = bsb(new Date(AGORA.getTime() - OFS).getUTCFullYear(), +mq[2], +mq[1], +mq[3], +mq[4]);
  const base = new Date((ini || q || AGORA).getTime() - 3 * 60e3);
  const idadeH = minutos(AGORA, base) / 60;
  const MK = [60, 1200, 2640];
  if (idadeH > 0 && idadeH < 47.5 && (momentoDevido(est, 'ib:' + bulk, base, MK) != null || !c.log)) {
    const r = ibBulk(bulk, base);
    if (r) { c.log = r; c.log_em = AGORA.toISOString(); }
    c.log_tentado = AGORA.toISOString();
    marcaFeitos(est, 'ib:' + bulk, base, MK);
  }
  if (!c.aceitos && c.log) c.aceitos = c.log.total;   // sem o registro do Mac: aceitos = mensagens do envio no log
  if (!c.aceitos) {
    if (q && q > AGORA) return { status: 'AGENDADO', agendado: q, categoria: c.categoria };
    if (q && minutos(AGORA, q) > 90 && c.log_tentado && idadeH < 47.5)
      return { status: 'NÃO ENVIADO', erro: 'nenhuma mensagem com esse código no log da Infobip', categoria: c.categoria };
    return null;
  }
  const lg = c.log || {};
  return { status: 'ENVIADO', env: c.aceitos, ent: lg.entregues, fal: lg.falhas, custo_real: lg.custo,
    categoria: c.categoria, log_em: c.log_em, log_total: lg.total };
}

// ---------- rodada por projeto ----------
function lerAba(sid, aba) {
  const tudo = ponte('ler', sid, { intervalo: `'${aba}'!A1:AZ420` }) || [];
  const hi = tudo.slice(0, 12).findIndex(l => l.includes('STATUS') && l.includes('ENVIADOS'));
  if (hi < 0) return {};
  let cab = tudo[hi].map(String);
  const faltam = NOVAS.filter(n => !cab.includes(n));
  if (faltam.length) {
    let ult = 0; cab.forEach((c, i) => { if (c.trim()) ult = i; });
    const ini = ult + 1;
    ponte('gravar', sid, { intervalo: `'${aba}'!${col(ini)}${hi + 1}:${col(ini + faltam.length - 1)}${hi + 1}`, valores: [faltam] });
    cab = cab.slice(0, ini).concat(faltam, cab.slice(ini + faltam.length));
    LOG.push(aba + ' colunas novas: ' + faltam.join(', '));
  }
  const m = {};
  for (const [k, ns] of Object.entries(SIN)) for (const n of ns) if (cab.includes(n)) { m[k] = cab.indexOf(n); break; }
  return { hi: hi + 1, m, linhas: tudo.slice(hi + 1) };
}
function gravaLote(sid, dados) {
  const cel = new Map();
  for (const d of dados) {
    const mm = d.range.match(/^(.+)!([A-Z]+)(\d+)$/);
    cel.set(`${mm[1]}|${cidx(mm[2])}|${mm[3]}`, d.values[0][0]);
  }
  const grupos = {};
  for (const [k, v] of cel) { const [aba, c, r] = k.split('|'); (grupos[aba + '|' + c] = grupos[aba + '|' + c] || []).push([+r, v]); }
  for (const g of Object.keys(grupos).sort()) {
    const [aba, c] = g.split('|'); const rows = grupos[g].sort((a, b) => a[0] - b[0]); let i = 0;
    while (i < rows.length) {
      let j = i; while (j + 1 < rows.length && rows[j + 1][0] === rows[j][0] + 1) j++;
      ponte('gravar', sid, { intervalo: `${aba}!${col(+c)}${rows[i][0]}:${col(+c)}${rows[j][0]}`, valores: rows.slice(i, j + 1).map(x => [x[1]]) });
      i = j + 1;
    }
  }
}
function projeto(est, chave, p) {
  const sid = p.planilha;
  const sw = switchy(p.dominios_links || []);
  const acs = p.ac_tag ? acCampanhas(p.ac_tag) : {};
  const tpls = p.infobip_remetente && K.remetentes[p.infobip_remetente] ? ibTemplates(K.remetentes[p.infobip_remetente]) : {};
  const vistos = [], dados = [], alertas = [], linksVistos = new Set();
  for (const [aba, canal] of Object.entries(p.abas)) {
    const { hi, m, linhas } = lerAba(sid, aba);
    if (!m || !('id' in m)) { LOG.push(aba + ' sem cabeçalho'); continue; }
    const larg = Math.max(...Object.values(m)) + 1;
    linhas.forEach((r0, i) => {
      const r = r0.concat(Array(Math.max(0, larg - r0.length)).fill('')); const n = hi + 1 + i;
      let idt = String(r[m.id]).trim();
      if (canal === 'email' && !idt && 'codlista' in m) { const mm = String(r[m.codlista]).match(/AC (\d+)[–-](\d+)/); if (mm) idt = `AC ${mm[1]}-${mm[2]}`; }
      if (!idt) {   // alarme de atraso (15/12, pedido do Marcos): AGENDADO/PROGRAMADO que passou 30 min da hora sem ID na ferramenta
        const st0 = 'status' in m ? String(r[m.status]).trim().toUpperCase() : '';
        const q0 = quandoLinha(r, m);
        if (/^(AGENDADO|PROGRAMADO)/.test(st0) && q0 && minutos(AGORA, q0) > 30 && minutos(AGORA, q0) < 6 * 60) {
          const pc = 'peca' in m ? String(r[m.peca]).slice(0, 90) : '';
          vistos.push([canal.toUpperCase(), aba, n, pc.slice(0, 80), 'pub' in m ? String(r[m.pub]).slice(0, 60) : '', br(q0), 'ATRASADO',
            '', '', '', '', '', '', '', 'passou da hora e não há envio na ferramenta', '']);
          alertas.push([`atr:${aba}:${n}:${q0.toISOString()}`, `Peça do ${p.curto} passou da hora e não saiu: ${aba} linha ${n}`,
            `${pc} (${br(q0)}). A planilha diz ${st0.split(' ')[0]}, mas não achei o envio na ferramenta. Efeito: o público pode estar sem essa mensagem. ` +
            'O que fazer: confira se foi agendada ou me chame aqui no Claude.']);
        }
        return;
      }
      const q = quandoLinha(r, m); const out = {}; let info = null;
      if (canal === 'grupo') {
        info = confereGrupo(est, idt.split(/[,; ]+/).map(x => x.trim()).filter(Boolean), q);
        if (['ENVIADO', 'ENVIADO EM PARTE'].includes(info.status))
          Object.assign(out, { env: info.env, ent: info.ent, pent: pct(info.ent, info.env), lid: info.lid, plid: pct(info.lid, info.ent) });
        Object.assign(out, { cest: 0, custo: 0 });
      } else if (canal === 'email') {
        const ids = [];
        for (const mm of idt.replace('AC', '').matchAll(/(\d+)\s*[-–]\s*(\d+)|(\d+)/g)) {
          if (mm[1]) for (let x = +mm[1]; x <= +mm[2]; x++) ids.push(String(x)); else ids.push(mm[3]);
        }
        info = confereEmail(ids, acs);
        if (info && info.status.startsWith('RASCUNHO') && q && minutos(AGORA, q) > 30)
          Object.assign(info, { status: 'NÃO ENVIADO', erro: 'a campanha ficou em rascunho no ActiveCampaign e não foi agendada' });
        if (info && info.env)
          Object.assign(out, { env: info.env, ent: info.ent, pent: pct(info.ent, info.env), lid: info.lid, plid: pct(info.lid, info.ent),
            cli: info.cli, pcli: pct(info.cli, info.ent), fal: info.fal, pfal: pct(info.fal, info.env) });
        Object.assign(out, { cest: 0, custo: 0 });
      } else if (canal === 'api') {
        info = confereApi(est, idt, q, tpls, r.join(' '));
        if (info) {
          const preco = PRECO[info.categoria || ''];
          const nums = 'pub' in m ? String(r[m.pub]).match(/[\d.]{4,}/g) : null;
          const pub = nums ? num(nums[nums.length - 1]) : null;
          const baseEst = info.env || pub;
          if (preco != null && baseEst) out.cest = Math.round(baseEst * preco * 100) / 100;
          if (info.env) out.env = info.env;
          if (info.ent != null) Object.assign(out, { ent: info.ent, pent: pct(info.ent, info.env), fal: info.fal, pfal: pct(info.fal, info.log_total || info.env) });
          if (info.custo_real != null) out.creal = info.custo_real;
          out.custo = 'creal' in out ? out.creal : ('cest' in out ? out.cest : '');
          // log expirado sem custo real: mantém o custo que já estava (estimativa feita à mão com a taxa real)
          if (!('creal' in out) && info.env && num(r[m.custo]) && !info.log_em && q && minutos(AGORA, q) > 47 * 60) out.custo = num(r[m.custo]);
        }
      }
      if (!info || !info.status) return;
      const lk = 'link' in m ? String(r[m.link]).trim().replace(/\/+$/, '') : '';
      if ((canal === 'grupo' || canal === 'api') && lk && !linksVistos.has(aba + '|' + lk)) {
        linksVistos.add(aba + '|' + lk);   // link repetido: cliques só na primeira linha
        const ck = cliquesDoLink(r[m.link], sw);
        if (ck != null) { out.cli = ck; const bc = out.ent != null ? out.ent : ('ent' in m ? num(r[m.ent]) : null); out.pcli = bc ? pct(ck, bc) : ''; }
      }
      out.status = info.status;
      const nota = [`conferido ${br(AGORA)}`];
      if (info.agendado && info.status === 'AGENDADO') nota.push(`agendado para ${br(info.agendado)}`);
      if (info.erro) nota.push('motivo: ' + info.erro);
      if (canal === 'api') {
        if (info.categoria) nota.push(`template ${info.categoria} (R$ ${(PRECO[info.categoria] || 0).toFixed(2).replace('.', ',')})`);
        if (info.log_em) nota.push(`custo real do log da Infobip lido ${br(iso(info.log_em))}`); else if (info.env) nota.push('custo real ainda não lido');
      }
      if (canal === 'email' && info.qtd != null) nota.push(`${info.qtd} de ${info.total} campanhas enviadas, ${info.descad || 0} descadastros`);
      out.vig = nota.join(' · ');
      for (const [k, v] of Object.entries(out)) {
        if (!(k in m)) continue;
        const atual = String(r[m[k]]).trim(), novo = v == null ? '' : v;
        const na = num(atual), nn = num(novo);
        let igual = atual === String(novo) || (na != null && nn != null && Math.abs(na - nn) < (k.startsWith('p') ? 0.15 : 0.005));
        if (k === 'vig') igual = false;
        if (!igual) dados.push({ range: `'${aba}'!${col(m[k])}${n}`, values: [[novo]] });
      }
      const pubTxt = 'pub' in m ? String(r[m.pub]).slice(0, 60) : '';
      vistos.push([canal.toUpperCase(), aba, n, 'peca' in m ? String(r[m.peca]).slice(0, 80) : '', pubTxt, q ? br(q) : '', out.status,
        out.env ?? '', out.ent ?? '', out.lid ?? '', out.cli ?? '', out.fal ?? '', out.cest ?? '', out.creal ?? '', info.erro || '', idt.slice(0, 60)]);
      if (out.status === 'SEM LEITURA' && q && minutos(AGORA, q) > 30 && minutos(AGORA, q) < 6 * 60)   // alarme de atraso com ID: a ação não rodou
        alertas.push([`atr:${aba}:${n}:${idt.slice(0, 40)}`, `Peça do ${p.curto} passou da hora e não confirmou envio: ${aba} linha ${n}`,
          `${'peca' in m ? String(r[m.peca]).slice(0, 90) : ''} (${br(q)}). A ação existe na ferramenta mas não rodou. Efeito: o público pode estar sem essa mensagem. ` +
          'O que fazer: me chame aqui no Claude para conferir.']);
      if (['NÃO ENVIADO', 'ENVIADO EM PARTE'].includes(out.status))
        alertas.push([`nao:${aba}:${n}:${idt.slice(0, 40)}`, `Um envio do ${p.curto} não saiu: ${aba} linha ${n}`,
          `${'peca' in m ? String(r[m.peca]).slice(0, 90) : ''} para ${pubTxt}. Motivo: ${info.erro || 'sem confirmação de envio'}. ` +
          'Efeito: esse público ficou sem a mensagem. O que fazer: me chame aqui no Claude para reenviar ou trocar o número.']);
    });
  }
  gravaLote(sid, dados); LOG.push(`${chave}: ${dados.length} células`);
  return { vistos, alertas };
}
function contasSendflow(est) {
  // a cada 15 min (o resto das rodadas usa a última leitura)
  if (est.contas_lista && est.contas_em && minutos(AGORA, iso(est.contas_em)) < 14) return { lista: est.contas_lista, nova: false };
  const d = req('sf:/accounts', { svc: 'sf', method: 'GET', url: 'https://sendflow.pro/sendapi/accounts' });
  if (!d || typeof d !== 'object') return { lista: est.contas_lista || [], nova: false };
  const it = Array.isArray(d) ? d : (d.items || d.accounts || []);
  const out = [];
  for (const a of it) {
    if (a.type !== 'whatsapp') continue;
    const sus = (a.whatsappSuspension || {}).suspended;
    const st = sus ? 'BANIDO' : (a.status === 'connected' && a.isAuthenticated ? 'CONECTADO' : 'DESCONECTADO');
    out.push({ nome: a.name, id: a.id, st, motivo: a.lastDisconnectReason || '', quando: a.lastDisconnectTime ? br(new Date(a.lastDisconnectTime)) : '' });
  }
  est.contas_lista = out; est.contas_em = AGORA.toISOString();
  return { lista: out, nova: true };
}
function abaVigia(est, sid, p, vistos, contas, usadas) {
  if (!(est.vigia_ok || {})[sid]) {
    const abas = ponte('abas', sid) || [];
    if (!abas.some(a => a.nome === 'VIGIA')) { ponte('copiar_aba', sid, { origem: sid, aba: 'LEIA-ME', nome: 'VIGIA' }); ponte('limpar', sid, { intervalo: 'VIGIA!A1:Z500' }); }
    (est.vigia_ok = est.vigia_ok || {})[sid] = true;
  }
  const x = new Date(AGORA.getTime() - OFS), V = Array(15).fill('');
  const linhas = [[`👁 VIGIA DE ENVIOS · ${p.nome}`, ...V],
    [`Atualizado sozinho a cada 5 min pelo n8n (não depende do Mac). Última conferência: ${br(AGORA)}. Grupo: SendFlow · E-mail: ActiveCampaign · API: Infobip (custo real do log, lido em até 48 h) · Cliques: Switchy.`, ...V],
    // sinal de vida: a planilha recalcula NOW() a cada minuto; se o vigia parar, vira vermelho sozinho (nomes em inglês e ponto e vírgula pela ponte)
    [`=IF(NOW()-DATE(${x.getUTCFullYear()};${x.getUTCMonth() + 1};${x.getUTCDate()})-TIME(${x.getUTCHours()};${x.getUTCMinutes()};0)>20/1440;` +
     `"🔴 VIGIA PARADO desde ${br(AGORA)}: a planilha não está sendo conferida. Me chame no Claude.";"🟢 VIGIA NO AR · última conferência ${br(AGORA)}")`, ...V],
    ['CONTAS DO SENDFLOW', 'SITUAÇÃO', 'DESDE', 'MOTIVO', 'USADA NESTE PROJETO', ...Array(11).fill('')]];
  for (const c of [...contas].sort((a, b) => (a.st === 'CONECTADO') - (b.st === 'CONECTADO') || String(a.nome).localeCompare(String(b.nome))))
    linhas.push([c.nome, c.st, c.st !== 'CONECTADO' ? c.quando : '', c.st !== 'CONECTADO' ? c.motivo : '', usadas.has(c.id) ? 'SIM' : '', ...Array(11).fill('')]);
  linhas.push(Array(16).fill(''), ['CANAL', 'ABA', 'LINHA', 'PEÇA', 'PÚBLICO', 'DATA', 'STATUS', 'ENVIADOS', 'ENTREGUES', 'LIDOS / ABERTOS',
    'CLIQUES', 'FALHAS', 'CUSTO ESTIMADO (R$)', 'CUSTO REAL (R$)', 'MOTIVO', 'ID NA FERRAMENTA']);
  const ordem = { 'NÃO ENVIADO': 0, 'ENVIADO EM PARTE': 1, 'AGENDADO': 2 };
  linhas.push(...[...vistos].sort((a, b) => ((ordem[a[6]] ?? 3) - (ordem[b[6]] ?? 3)) || String(a[1]).localeCompare(String(b[1])) || a[2] - b[2]));
  ponte('limpar', sid, { intervalo: 'VIGIA!A1:P2000' });
  ponte('gravar', sid, { intervalo: `VIGIA!A1:P${linhas.length}`, valores: linhas.map(l => l.map(v => v == null ? '' : v)) });
}
let aN = 0;
function alerta(titulo, detalhe) {
  const r = req('al:' + (aN++), { svc: 'ib_post', method: 'POST', url: `${K.ib}/whatsapp/1/message/template`, body: { bulkId: 'vigia-envios-alerta', messages: [
    { from: K.alerta_de, to: K.alerta_para, content: { templateName: 'pb_2026_11_alerta_u1', language: 'pt_BR',
      templateData: { body: { placeholders: [titulo.slice(0, 200), detalhe.replace(/\s+/g, ' ').slice(0, 700)] } } } }] } });
  LOG.push((r && r.__erro ? 'AVISO falhou: ' : 'AVISO enviado: ') + titulo);
}
function avisos(est, alertas) {
  const vis = (est.avisos = est.avisos || {}); const fila = (est.fila_avisos = est.fila_avisos || []);
  const hora = new Date(AGORA.getTime() - OFS).getUTCHours();
  for (const [k, t, d] of alertas) { if (k in vis) continue; vis[k] = AGORA.toISOString(); if (est.primeira_rodada_feita) fila.push([t, d]); }
  if (fila.length && hora >= 7 && hora < 23) {
    if (fila.length > 3) alerta(`${fila.length} problemas de envio para ver`, fila.map(f => f[0]).join(' | ').slice(0, 650) + '. O que fazer: abra a aba VIGIA da planilha ou me chame aqui no Claude.');
    else for (const [t, d] of fila) alerta(t, d);
    est.fila_avisos = [];
  }
}

// grupos banidos (pedido dele em 08/12: "se mais um grupo for banido, preciso receber a notificação")
function gruposBanidos(est, k, p) {
  const al = []; const ant = (est.grupos = est.grupos || {});
  for (const rid of (p.grupos_vigiar || [])) {
    const d = sf(`/releases/${rid}/groups`);
    if (d === 'sem-cota' || !d || d.__erro) continue;
    for (const g of (Array.isArray(d) ? d : (d.items || []))) {
      const gid = String(g.gid || g.jid || g.id).replace('@g.us', ''); const sus = !!g.suspended;
      if (sus && ant[gid] === false)
        al.push([`grupo:${gid}`, `Um grupo do ${p.curto} foi banido: ${g.name}`,
          `O WhatsApp suspendeu esse grupo (tinha ${g.participantsAmount || 0} pessoas). Efeito: as mensagens não chegam mais nele e quem entrou por ele ficou sem o conteúdo. ` +
          'O que fazer: conferir se o link do grupo leva para outro grupo ativo e me chamar aqui no Claude para acertar nome, foto e descrição.']);
      ant[gid] = sus;
    }
  }
  return al;
}

// ---------- documento de cada peça (15/12, pedido do Marcos: "faça em back-end"; antes era o docs_das_pecas.py no Mac) ----------
// Linha ENVIADO ou AGENDADO sem Google Doc na COPY vira doc (título, ficha, prévia, copy) na pasta do evento e a COPY passa a "abrir copy".
const DOC_CANAL = { GRUPO: 'Grupo · SendFlow', API: 'API · WhatsApp (Infobip)', 'E-MAIL': 'E-mail · ActiveCampaign' };
const DOC_MAX = 4;   // por rodada de 5 min, para a rodada não ficar lenta
function ponteDrive(op, extra, chave) {
  const r = req('pd:' + chave, { svc: 'ponte', method: 'POST', url: K.ponte_drive, body: { op, ...extra } });
  if (r && r.__erro) throw new Error(r.__erro);
  return r;
}
const esc = s => String(s == null ? '' : s).replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;').replace(/"/g, '&quot;');
function corpoEmail(idt) {
  const mm = String(idt || '').match(/(\d{3,})/); if (!mm) return [null, null];
  const cm = req('acm:' + mm[1], { svc: 'ac', method: 'GET', url: `${K.ac}/api/3/campaigns/${mm[1]}/campaignMessages` });
  const lista = (cm && cm.campaignMessages) || []; if (!lista.length) return [null, null];
  const ms = req('acmsg:' + lista[0].message, { svc: 'ac', method: 'GET', url: `${K.ac}/api/3/messages/${lista[0].message}` });
  const x = (ms && ms.message) || {}; let t = String(x.html || '');
  t = t.replace(/<(script|style)[^>]*>[\s\S]*?<\/\1>/gi, '').replace(/<br\s*\/?>|<\/p>|<\/div>|<\/h\d>|<\/li>/gi, '\n').replace(/<[^>]+>/g, '');
  t = t.replace(/&nbsp;/g, ' ').replace(/&amp;/g, '&').replace(/&lt;/g, '<').replace(/&gt;/g, '>').replace(/&quot;/g, '"').replace(/&#39;/g, "'");
  t = t.replace(/[ \t]+/g, ' ').replace(/\n\s*\n+/g, '\n\n').trim();
  return [x.subject || null, t || null];
}
function docsDoProjeto(est, chave, p) {
  if (!p.docs_pasta || !K.ponte_drive) return;
  const reg = (est.docs = est.docs || {}); let feitos = 0;
  for (const aba of Object.keys(p.abas)) {
    if (!DOC_CANAL[aba]) continue;
    const tudo = ponte('ler', p.planilha, { intervalo: `'${aba}'!A1:AZ420` }) || [];
    const hi = tudo.slice(0, 12).findIndex(l => l.includes('STATUS') && l.includes('ENVIADOS')); if (hi < 0) continue;
    const h = {}; tudo[hi].forEach((n, j) => { if (n && !(n in h)) h[n] = j; });
    if (!('COPY' in h) || !('DATA' in h)) continue;
    for (let i = hi + 1; i < tudo.length; i++) {
      const r = tudo[i], n = i + 1, g = k => (k in h && h[k] < r.length ? String(r[h[k]] == null ? '' : r[h[k]]) : '');
      const st = g('STATUS'), cp = g('COPY').trim();
      if (!/^(ENVIADO|AGENDADO)/.test(st) || !/^\d\d\/\d\d\/\d{4}/.test(g('DATA'))) continue;
      if (/^abrir copy$/i.test(cp) || cp.includes('docs.google.com/document')) continue;
      const rk = `${p.planilha}|${aba}|${n}`; if (reg[rk]) continue;
      if (feitos >= DOC_MAX) { LOG.push(`docs ${chave}: faltam mais, segue na próxima rodada`); return; }
      const titulo = `${p.docs_rotulo || p.curto} · ${aba} · ${g('DATA').slice(0, 5)} ${g('HORÁRIO')} · ${g('PEÇA / CAMPANHA')}`.slice(0, 180);
      let texto = g('TEXTO DA MENSAGEM'), assunto = g('ASSUNTO');
      if (aba === 'E-MAIL') { const [sj, tx] = corpoEmail(g('ID NA FERRAMENTA')); assunto = sj || assunto; texto = tx || texto; }
      const ficha = [['Quando', `${g('DATA')} às ${g('HORÁRIO')}`], ['Canal', DOC_CANAL[aba]], ['Conta / formato', g('FORMATO / CONTA') || g('TEMPLATE / NÚMERO')],
        ['Para quem', g('PÚBLICO / LISTA')], ['Link', g('LINK')], ['Status', st], ['Enviados', g('ENVIADOS')], ['Entregues', g('ENTREGUES')],
        ['Código da peça', g('ID DA PEÇA') || g('CÓDIGO')], ['ID na ferramenta', g('ID NA FERRAMENTA')],
        ['Origem da copy (o que estava na planilha)', cp], ['Planilha', `aba ${aba}, linha ${n}`]];
      const tab = ficha.filter(([, v]) => String(v).trim()).map(([k, v]) => `<tr><td style="padding:3px 10px;color:#555"><b>${esc(k)}</b></td><td style="padding:3px 10px">${esc(v)}</td></tr>`).join('');
      const arte = g('LINK DA ARTE');
      const previa = /\.(jpe?g|png|gif|webp)(\?|$)/i.test(arte) ? `<p><img src="${esc(arte)}" width="420"></p>`
        : arte.startsWith('http') ? `<p>Arte (vídeo/GIF): <a href="${esc(arte)}">${esc(arte.slice(0, 90))}</a></p>`
        : '<p style="color:#888">Sem arte registrada na planilha (mensagem só de texto).</p>';
      let copia = texto.trim() ? texto.split('\n').map(esc).join('<br>') : '<i>O texto não ficou registrado na planilha. Ver a origem acima.</i>';
      if (assunto) copia = `<p><b>Assunto:</b> ${esc(assunto)}</p>` + copia;
      const html = `<html><body style="font-family:Arial"><h1 style="font-size:18px">${esc(titulo)}</h1>` +
        `<p style="color:#666">Situação: ${esc(st)}. Tudo o que saiu ou está agendado foi aprovado; este documento guarda a versão final.</p>` +
        `<h2 style="font-size:14px">Ficha</h2><table style="border-collapse:collapse;font-size:10pt">${tab}</table>` +
        `<h2 style="font-size:14px">Prévia</h2>${previa}` +
        `<h2 style="font-size:14px">Copy</h2><div style="border:1px solid #ccc;padding:12px;font-size:11pt;line-height:1.5">${copia}</div></body></html>`;
      const pastas = (est.docs_pastas = est.docs_pastas || {}); let pai = p.docs_pasta;
      for (const [j, nome] of ['ENVIADOS E AGENDADOS', aba, g('DATA').slice(0, 5).replace('/', '-')].entries()) {
        const pk = `${p.docs_pasta}/` + ['ENVIADOS E AGENDADOS', aba, g('DATA').slice(0, 5).replace('/', '-')].slice(0, j + 1).join('/');
        if (!pastas[pk]) pastas[pk] = ponteDrive('pasta', { id: pai, pai, nome }, 'pasta:' + pk);
        pai = pastas[pk];
      }
      const d = ponteDrive('doc_html', { id: pai, pasta: pai, nome: titulo, html, substituir: false }, 'doc:' + rk);
      const url = d && d.webViewLink; if (!url) throw new Error('doc sem link: ' + rk);
      ponte('gravar', p.planilha, { intervalo: `'${aba}'!${col(h['COPY'])}${n}`, valores: [[`=HYPERLINK("${url}";"abrir copy")`]] });
      reg[rk] = url; feitos++; LOG.push(`doc criado: ${aba} ${n}`);
    }
  }
}

// ---------- rodada ----------
function rodada() {
  const est = JSON.parse(JSON.stringify(S.est || SEED || {}));
  const alertas = [];
  let contas = [];
  try {
    const cs = contasSendflow(est); contas = cs.lista;
    if (cs.nova) {
      const ant = (est.contas = est.contas || {});
      for (const c of contas) {
        if (c.st !== 'CONECTADO' && ant[c.id] === 'CONECTADO')
          alertas.push([`conta:${c.id}:${c.st}:${c.quando}`, `O número ${c.nome} do SendFlow está ${c.st.toLowerCase()}`,
            `Desde ${c.quando} (${c.motivo || 'sem motivo informado'}). Efeito: os envios de grupo agendados nesse número não saem. ` +
            'O que fazer: reconectar o número no SendFlow (ou trocar o número das próximas ações) e me chamar aqui no Claude.']);
        ant[c.id] = c.st;
      }
    }
  } catch (e) { if (e instanceof Need) throw e; LOG.push('contas SendFlow: ' + e.message); }
  for (const [k, p] of Object.entries(CFG)) {
    try { alertas.push(...gruposBanidos(est, k, p)); } catch (e) { if (e instanceof Need) throw e; LOG.push(`grupos ${k}: ${e.message}`); }
    try {
      const { vistos, alertas: al } = projeto(est, k, p); alertas.push(...al);
      const usadas = new Set(Object.values(est.sf || {}).map(c => c.conta).filter(Boolean));
      abaVigia(est, p.planilha, p, vistos, contas, usadas);
      try { docsDoProjeto(est, k, p); } catch (e) { if (e instanceof Need) throw e; LOG.push(`docs ${k}: ${e.message}`); }
    } catch (e) {
      if (e instanceof Need) throw e;
      LOG.push(`ERRO no projeto ${k}: ${e.message}`);
      const hx = new Date(AGORA.getTime() - OFS).toISOString().slice(0, 13).replace(/\D/g, '');
      alertas.push([`erro:${k}:${hx}`, `O vigia de envios parou no ${p.curto}`, `Erro: ${String(e.message).slice(0, 200)}. Efeito: a planilha desse projeto não foi atualizada nesta rodada. O que fazer: me chame aqui no Claude.`]);
    }
  }
  avisos(est, alertas);
  est.primeira_rodada_feita = true; est.ultima = AGORA.toISOString();
  est.sf_chamadas_ultima = Object.keys(R.cache).filter(k => k.startsWith('sf:')).length;
  est.log_ultima = LOG.slice(0, 40);
  return est;
}

try {
  const est = rodada();
  S.est = est; const voltas = R.iter; delete S.run;
  return [{ json: { svc: 'fim', voltas, log: LOG } }];
} catch (e) {
  if (e instanceof Need) { R.pend = { key: e.spec.key, svc: e.spec.svc }; return [{ json: e.spec }]; }
  delete S.run; throw e;
}
