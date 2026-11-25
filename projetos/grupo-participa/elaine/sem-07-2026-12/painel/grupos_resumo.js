// Convite atual e número de pessoas de cada grupo, para o resumo do painel (sem dado de pessoa).
const o = $('Guardar o necessário').all().map(i => i.json).find(x => /^g:/.test(x.chave || '')); if (!o) return [];
const v = JSON.parse(o.valor); if (!v.g || !v.g.length) return [];
const em = new Date(Date.now() - 3 * 3600e3).toISOString().slice(0, 16).replace('T', ' ');
return [{ json: { chave: 'grupos_sf', valor: JSON.stringify(v.g.map(g => ({ n: (String(g.n).match(/#\d+/) || [g.n])[0], p: g.p, c: g.c, s: g.s, f: g.f, em }))), quando: em } }];
