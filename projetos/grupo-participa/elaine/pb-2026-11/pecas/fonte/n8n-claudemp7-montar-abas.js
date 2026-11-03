// Código do nó "Montar abas" do n8n [pb-2026-11] ATUALIZA PB-CLAUDEMP7. Mesma lógica de cruza-entradas-disparos.py e atualiza-pb-claudemp7.py.
const DEST = '136kMts57PH5TlxhNATTUFOWA0FtY6y-uh_YgC5aOikc';
const J = 48 * 3600e3, H2 = 2 * 3600e3;
const agora = new Date(Date.now() - 3 * 3600e3).toISOString().slice(0, 16).replace('T', ' ');
const norm = (t) => { t = String(t ?? '').replace(/\D/g, '').replace(/^0+/, ''); if (t.length === 10 || t.length === 11) t = '55' + t;
  if (t.length === 12 && t.startsWith('55') && '6789'.includes(t[4])) t = t.slice(0, 4) + '9' + t.slice(4);
  return t.length === 13 && t.startsWith('55') && t[4] === '9' ? t : null; };
const brt = (ms) => new Date(ms - 3 * 3600e3).toISOString();
const dbr = (ms) => { const s = brt(ms); return `${s.slice(8, 10)}/${s.slice(5, 7)}/${s.slice(0, 4)} ${s.slice(11, 16)}`; };
const virg = (n) => String(n).replace('.', ',');
const R = (n) => { const j = $(n).first().json; if (!j.ok) throw new Error(n + ': ' + JSON.stringify(j).slice(0, 200)); return j.r; };
const csv = (n) => { const s = String($(n).first().json.data ?? ''); const out = []; for (const l of s.split('\n')) { if (!l.trim()) continue; const c = []; let a = '', q = false;
    for (let i = 0; i < l.length; i++) { const h = l[i]; if (q) { if (h === '"' && l[i + 1] === '"') { a += '"'; i++; } else if (h === '"') q = false; else a += h; } else if (h === '"') q = true; else if (h === ',') { c.push(a); a = ''; } else a += h; }
    c.push(a); out.push(c); } return out; };
// Leads
const A = R('Leads C a F'), M = R('Leads M'), Z = R('Leads AH a AP');
const pes = {}, cad = {}; const conta = (k, p) => { cad[k + '|' + p] = (cad[k + '|' + p] || 0) + 1; };
for (let i = 0; i < A.length; i++) { const a = A[i], z = Z[i] || []; if (!a.some(Boolean) && !z.some(Boolean)) continue;
  const pub = { MQL: 'VIP', GERAL: 'GERAL' }[z[8]] || 'sem público'; conta('Cadastros', pub); conta({ Sim: 'No grupo', Nao: 'Nunca entrou', Saiu: 'Saíram do grupo' }[z[3]] || 'Sem informação', pub);
  const t = norm(z[2] || a[3]); if (t && !pes[t]) pes[t] = { nome: String(a[1] || '').trim(), email: String(a[2] || '').trim().toLowerCase(), pagina: a[0], mql: (M[i] || [])[0] || '', faixa: z[0] || '', pub, no: z[3] }; }
// Listas
const disp = {}, errados = new Set();
for (const it of $('Listas de envio').all()) { const r = it.json; if (!r.telefone) continue; if (r.publico === 'ERRADO') { errados.add(r.telefone); continue; }
  const d = disp[r.disparo] || (disp[r.disparo] = { nome: r.disparo, t: Date.parse(r.quando.replace(' ', 'T') + ':00-03:00'), obs: r.obs, VIP: new Set(), GERAL: new Set() }); d[r.publico].add(r.telefone); }
const D = Object.values(disp).sort((a, b) => a.t - b.t);
// Saídas
const sair = $('Quem pediu para sair').all().map(i => i.json); const tsair = new Set(sair.map(r => norm(r.telefone)).filter(Boolean));
// Ingressos
const ev = {}, sai = {}, dia = {}; let ult = ''; const NOME = { ghhxTMHVdshxNiFkDs6r: 'VIP', leLpKuo5JJnax63biG07: 'GERAL' };
for (const x of R('Ingressos')) { if (!x[0]) continue; const w = Date.parse(x[0]); if (isNaN(w)) continue; const add = String(x[7]).endsWith('added'); const t = norm(x[6]); const p = NOME[x[3]];
  if (p) { const k = brt(w).slice(0, 10); const o = dia[k] || (dia[k] = { VIPa: 0, VIPs: 0, GERALa: 0, GERALs: 0 }); o[p + (add ? 'a' : 's')]++; if (x[0] > ult) ult = x[0]; }
  if (t) (add ? ev : sai)[t] = ((add ? ev : sai)[t] || []).concat([[w, x[4]]]); }
// Cruzamento
const receb = {}; for (const d of D) for (const p of ['VIP', 'GERAL']) for (const t of d[p]) (receb[t] = receb[t] || []).push([d, p]);
const res = {}; for (const d of D) res[d.nome] = { VIP: 0, GERAL: 0, h2: 0 };
const linhas = [];
for (const t of Object.keys(receb)) { const es = (ev[t] || []).slice().sort((a, b) => a[0] - b[0]); const rs = receb[t]; let at = null;
  for (const [w, g] of es) { const ant = rs.filter(([d]) => d.t < w && w <= d.t + J); if (ant.length) { at = [w, g, ant.reduce((m, y) => y[0].t > m[0].t ? y : m)]; break; } }
  if (!at) continue; const [w, g, [d, p]] = at; res[d.nome][p]++; if (w <= d.t + H2) res[d.nome].h2++;
  const i = pes[t] || {}; linhas.push([d.t, w, i.nome || '', t, i.email || '', p, d.nome, dbr(w), virg(Math.round((w - d.t) / 360e3) / 10), g, new Set(rs.filter(([y]) => y.t < w).map(([y]) => y.nome)).size, (sai[t] || []).some(([s]) => s > w) ? 'sim' : '', i.mql || '', i.faixa || '', i.pagina || '']); }
linhas.sort((a, b) => a[0] - b[0] || a[1] - b[1]);
// Abas
const tabs = {};
const nCad = (n, p) => cad[n + '|' + p] || 0; const P3 = ['VIP', 'GERAL', 'sem público']; const uni = Object.keys(pes);
tabs['INSCRITOS'] = [['', 'TOTAL', 'VIP', 'GERAL', 'SEM PÚBLICO']].concat(['Cadastros', 'No grupo', 'Nunca entrou', 'Saíram do grupo', 'Sem informação'].map(n => [n, P3.reduce((s, p) => s + nCad(n, p), 0), ...P3.map(p => nCad(n, p))]),
  [[''], ['Pessoas únicas com telefone válido', uni.length], ['Pediram para sair da API', uni.filter(t => tsair.has(t)).length], ['Número errado (sem WhatsApp, 29/10)', uni.filter(t => errados.has(t)).length], ['Podem receber API', uni.filter(t => !tsair.has(t) && !errados.has(t)).length], [''], ['Atualizado em', agora]]);
tabs['RESUMO RECUPERAÇÃO'] = [['DISPARO', 'LISTA VIP', 'LISTA GERAL', 'ENTROU VIP', 'ENTROU GERAL', 'ENTROU EM 2 H', 'TOTAL', '% DA LISTA', 'CUSTO (R$)', 'CUSTO POR ENTRADA (R$)', 'LISTA USADA']].concat(D.map(d => { const r = res[d.nome], tot = d.VIP.size + d.GERAL.size, e = r.VIP + r.GERAL, c = tot * 0.07;
  return [d.nome, d.VIP.size, d.GERAL.size, r.VIP, r.GERAL, r.h2, e, virg((100 * e / tot).toFixed(1)) + '%', virg(c.toFixed(2)), e ? virg((c / e).toFixed(2)) : '', d.obs]; }),
  [[''], ['Critério: a entrada vai para o último disparo com botão do grupo que a pessoa recebeu, até 48 h depois. Indica que entrou depois da mensagem, não prova a causa.'], ['Sem lista salva: recuperação de 22/10 e vídeo de 30 e 31/10. O custo usa R$ 0,07 por pessoa da lista.'], ['Atualizado em ' + agora]]);
tabs['ENTRADAS POR DISPARO'] = [['NOME', 'TELEFONE', 'E-MAIL', 'PÚBLICO', 'DISPARO', 'ENTROU EM', 'HORAS DEPOIS', 'GRUPO', 'DISPAROS RECEBIDOS', 'SAIU DEPOIS', 'MQL', 'FAIXA', 'PÁGINA']].concat(linhas.map(l => l.slice(2)));
const ud = D[D.length - 1], ent = new Set(linhas.filter(l => l[6] === ud.nome).map(l => l[3]));
const ne = [['NOME', 'TELEFONE', 'E-MAIL', 'PÚBLICO', 'MQL', 'FAIXA', 'PEDIU PARA SAIR', 'DISPARO']];
for (const p of ['VIP', 'GERAL']) for (const t of ud[p]) { const i = pes[t] || {}; if (ent.has(t) || i.no === 'Sim') continue; ne.push([i.nome || '', t, i.email || '', p, i.mql || '', i.faixa || '', tsair.has(t) ? 'sim' : '', ud.nome]); }
tabs['RECEBEU E NÃO ENTROU'] = ne;
tabs['GRUPO POR DIA'] = [['DIA', 'VIP ENTROU', 'VIP SAIU', 'GERAL ENTROU', 'GERAL SAIU', 'SALDO DO DIA']].concat(Object.keys(dia).sort().reverse().map(k => { const o = dia[k]; return [`${k.slice(8)}/${k.slice(5, 7)}/${k.slice(0, 4)}`, o.VIPa, o.VIPs, o.GERALa, o.GERALs, o.VIPa - o.VIPs + o.GERALa - o.GERALs]; }), [[''], ['Fonte: aba Ingressos Whatsapp da planilha de leads. Último evento: ' + dbr(Date.parse(ult)) + '. Atualizado em ' + agora]]);
const vistos = new Set(); const sa = [['NOME', 'TELEFONE', 'E-MAIL', 'PÚBLICO', 'QUANDO', 'É LEAD DO PB']];
for (const r of sair.slice().sort((a, b) => String(b.quando).localeCompare(String(a.quando)))) { const t = norm(r.telefone); if (t && vistos.has(t)) continue; vistos.add(t); const i = pes[t] || {}; sa.push([i.nome || '', t || r.telefone, i.email || '', i.pub || '', r.quando, pes[t] ? 'sim' : 'não']); }
tabs['SAÍRAM DA API'] = sa;
const api = csv('Painel API'); tabs['API DISPAROS'] = [api[0]].concat(api.slice(1).filter(l => /^(pb-|pb_)/.test(l[0]) && l.length > 3));
tabs['E-MAIL AC'] = csv('Painel e-mail');
tabs['INGRESSO ETC'] = csv('Eventos do SendFlow');
const cl = csv('Cliques do Switchy'); if (cl.length > 1) tabs['CLIQUES SWITCHY'] = cl;
// Gravação
const col = (n) => { let s = ''; while (n) { const m = (n - 1) % 26; s = String.fromCharCode(65 + m) + s; n = (n - 1 - m) / 26; } return s; };
const out = [];
for (const [aba, ls] of Object.entries(tabs)) { const w = Math.max(...ls.map(l => l.length)); const g = ls.map(l => l.concat(Array(w - l.length).fill('')).map(c => c ?? ''));
  out.push({ json: { op: 'limpar', id: DEST, intervalo: `'${aba}'!A:${col(w)}` } });
  for (let i = 0; i < g.length; i += 1500) { const b = g.slice(i, i + 1500); out.push({ json: { op: 'gravar', id: DEST, intervalo: `'${aba}'!A${i + 1}:${col(w)}${i + b.length}`, valores: b } }); } }
out.push({ json: { op: 'gravar', id: DEST, intervalo: "'LEIA-ME'!A2", valores: [['Atualizado sozinho pelo n8n de hora em hora. Última atualização: ' + agora]] } });
return out;
