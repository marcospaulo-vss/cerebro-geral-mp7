// E-mail: campanhas do evento, automações e lista. Só números.
const c = ($('AC campanhas').first().json.campaigns || []).map(x => ({ id: String(x.id), nome: String(x.name), x })).filter(o => o.id === '3979' || /^\[sem-07-2026-12\]/.test(o.nome)).map(({ id, nome, x }) => ({ id, codigo: id === '3979' ? 'email-00' : ((nome.match(/(email-\d+)/i) || [])[1] || 'id ' + id).toLowerCase(), nome: id === '3979' ? 'Confirmação de inscrição' : nome.split('·').slice(2).map(z => z.trim()).filter(z => z && z !== 'JORNADA').join(' · ') || nome, ult: x.ldate ? new Date(Date.parse(x.ldate) - 3 * 3600e3).toISOString().slice(0, 16).replace('T', ' ') : '', env: +x.send_amt || 0, abr: +x.uniqueopens || 0, cli: +(x.subscriberclicks || x.uniquelinkclicks) || 0, bou: (+x.hardbounces || 0) + (+x.softbounces || 0), des: +x.unsubscribes || 0 })).sort((a, b) => a.codigo < b.codigo ? -1 : 1);
const au = ['653', '654'].map(i => { const a = $('AC ' + i).first().json.automation || {}; return { id: i, nome: i === '653' ? 'Confirmação por e-mail (653)' : 'Jornada de e-mails (654)', status: String(a.status ?? '?'), mexida: String(a.mdate || ''), ent: +a.entered || 0, sai: +a.exited || 0 }; });
const semForm = [['email-04', 'AC email 04'], ['email-08', 'AC email 08']].filter(([, n]) => /\[LINK DO/.test(String($(n).first().json.message?.html || ''))).map(x => x[0]);
if (!c.length) throw new Error('AC sem campanhas do evento');
// envios por dia: guarda o total de cada e-mail na 1ª leitura do dia (Brasília); o do dia = próximo marco (ou o total agora) − marco do dia
const agoraBr = new Date(Date.now() - 3 * 3600e3).toISOString().slice(0, 16).replace('T', ' '), hj = agoraBr.slice(0, 10);
const AB = {}; for (const i of $('AC antes').all()) if (i.json.chave) AB[i.json.chave] = i.json.valor;
let dia = {}; try { dia = JSON.parse(AB.ac_dia || '{}') || {}; } catch (e) { dia = {}; }
const novo = !dia[hj]; if (novo) dia[hj] = {};
for (const x of c) if (!(x.codigo in dia[hj])) dia[hj][x.codigo] = novo ? x.env : 0;
for (const k of Object.keys(dia).sort().slice(0, -40)) delete dia[k];
// confirmação por pessoa (653): só o resumo do fim do número e a hora, para o "Cada lead" do painel
const C8 = require('crypto'), h8 = (t) => C8.createHash('sha256').update('sem07' + t).digest('hex').slice(0, 10), ca = $('AC 653 últimos').first().json || {}, cts = {};
// o AC devolve só as 100 últimas: junta com as que já estavam guardadas, para a lista completa do painel
let em = {}; try { em = (JSON.parse(AB.ac || '{}') || {}).em || {}; } catch (e) { em = {}; }
for (const k of ca.contacts || []) cts[k.id] = k;
for (const x of ca.contactAutomations || []) { const t = String((cts[x.contact] || {}).phone || '').replace(/\D/g, '').slice(-8); if (t && !em[h8(t)]) em[h8(t)] = new Date(Date.parse(x.adddate) - 3 * 3600e3).toISOString().slice(0, 16).replace('T', ' '); }
return [{ json: { chave: 'ac_dia', valor: JSON.stringify(dia), quando: agoraBr } }, { json: { chave: 'ac', valor: JSON.stringify({ em, campanhas: c, automacoes: au, semForm, lista: +($('AC lista').first().json.meta || {}).total || 0 }), quando: new Date(Date.now() - 3 * 3600e3).toISOString().slice(0, 16).replace('T', ' ') } }];
