// Inscrições por hora e por origem, sem dado de pessoa.
const j = $('Leads').first().json; if (!j.ok) return [];
const v = new Set(); let total = 0, testes = 0; const horas = {}, origens = {}, ult = [];
const lim = new Date(Date.now() - 3 * 3600e3 - 45 * 86400e3).toISOString().slice(0, 10);
for (const l of j.r || []) { if (!l.some(Boolean)) continue; const k = String(l[3] || '').replace(/\D/g, '').slice(-8) || String(l[2] || '').trim().toLowerCase(); if (!k || v.has(k)) continue; v.add(k);
  if (/^teste\b/i.test(String(l[1] || '').trim())) { testes++; continue; } total++;
  const s = String(l[0] || ''), m = s.match(/^(\d{4})-(\d\d)-(\d\d)[T ](\d\d)/), n = s.match(/^(\d\d)\/(\d\d)\/(\d{4})[ ,]+(\d\d?)/); const h = m ? `${m[1]}-${m[2]}-${m[3]} ${m[4]}` : n ? `${n[3]}-${n[2]}-${n[1]} ${n[4].padStart(2, '0')}` : '';
  if (h && h >= lim) horas[h] = (horas[h] || 0) + 1; const mi = s.match(/(\d\d?):(\d\d)/); if (h && mi) ult.push([h + ':' + mi[2], String(l[4] || '')]); const o = String(l[4] || 'sem origem'); origens[o] = (origens[o] || 0) + 1; }
return [{ json: { chave: 'leads', valor: JSON.stringify({ total, testes, horas, origens, ult: ult.sort().slice(-40) }), quando: new Date(Date.now() - 3 * 3600e3).toISOString().slice(0, 16).replace('T', ' ') } }];
