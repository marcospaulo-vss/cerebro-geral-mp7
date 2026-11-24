// PAINEL · grupos. Uma consulta ao SendFlow a cada 3 minutos, no máximo. Só leitura: não entra, não sai e não promove ninguém. Para sozinho por 24 h se a chave reclamar.
const R = {}; for (const i of $('Ler grupos').all()) if (i.json.chave) R[i.json.chave] = i.json; const J = (k) => { try { return JSON.parse(R[k]?.valor || 'null'); } catch (e) { return null; } };
const H = 3600e3, t = Date.now(), id = (k) => R[k] ? t - (+R[k].quando || 0) : 1e15, B = 'https://sendflow.pro/sendapi';
const pausa = J('pausa'); if (pausa && pausa.ate > t) return [];
const out = (chave, metodo, caminho, corpo) => [{ json: { chave, metodo, url: B + caminho, corpo: corpo ? JSON.stringify(corpo) : '{}' } }];
const SEM = '5cA6PdsKDaji6deogBmc';
if (id('contas') > H) return out('contas', 'GET', '/accounts');
if (id('releases') > 20 * H) return out('releases', 'GET', '/releases');
if (id('g:' + SEM) > H) return out('g:' + SEM, 'GET', `/releases/${SEM}/groups`);
const rel = (J('releases') || []), ativas = new Set((J('contas') || []).filter(c => c.ok).map(c => c.id));
const par = []; for (const r of rel) for (const a of r.contas) if (ativas.has(a)) par.push([r.id, a, J('g:' + r.id)?.g?.length ?? -1]);
const dsem = par.filter(p => p[0] === SEM).map(p => ['d:' + p[0] + ':' + p[1], p]).filter(([k]) => id(k) > 20 * H)[0]; if (dsem) return out(dsem[0], 'POST', `/releases/${dsem[1][0]}/check-account-compatibility`, { accountId: dsem[1][1], timeout: 120000 });
const g = rel.map(r => 'g:' + r.id).filter(k => id(k) > 20 * H).sort((a, b) => id(b) - id(a))[0]; if (g) return out(g, 'GET', `/releases/${g.slice(2)}/groups`);
const d = par.filter(p => p[2] > 0).map(p => ['d:' + p[0] + ':' + p[1], p]).filter(([k]) => id(k) > 20 * H).sort((a, b) => id(b[0]) - id(a[0]))[0]; if (d) return out(d[0], 'POST', `/releases/${d[1][0]}/check-account-compatibility`, { accountId: d[1][1], timeout: 120000 });
return [];
