// Planilha, templates, número, saldo e links. A cada 10 minutos.
const q = new Date(Date.now() - 3 * 3600e3).toISOString().slice(0, 16).replace('T', ' '), out = [], linhas = []; let ok = true;
for (const n of ['API', 'E-MAIL', 'GRUPO', 'LIGAÇÃO', 'SMS']) { const j = $('Planilha ' + n).first().json; if (!j.ok) { ok = false; continue; } for (const l of j.r || []) if (/^CPL \d$/.test(l[0]) && l[1]) linhas.push({ canal: n, etapa: l[0], data: l[1], hora: l[2], peca: l[3], status: l[7] || 'PENDENTE', env: l[8] || '', ent: l[9] || '' }); }
if (ok) out.push({ json: { chave: 'planilha', valor: JSON.stringify({ linhas }), quando: q } });
const t = ($('Templates').first().json.templates || []).filter(x => /^sem_07_2026_12/.test(x.name)).map(x => ({ nome: x.name.replace('sem_07_2026_12_', ''), status: x.status, categoria: x.category, qualidade: x.quality }));
const s = ($('Qualidade do número').first().json.results || [])[0] || {}, b = $('Saldo').first().json;
out.push({ json: { chave: 'saude', valor: JSON.stringify({ templates: t, numero: { qualidade: s.qualityRating, status: s.status, limite: s.currentLimit, desde: s.lastUpdated }, saldo: b.balance ?? null }), quando: q } });
return out;
