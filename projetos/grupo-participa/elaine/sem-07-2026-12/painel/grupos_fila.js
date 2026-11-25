// PAINEL · grupos do Seminário. No máximo uma consulta ao SendFlow a cada 3 minutos, só leitura. Para sozinho se a chave reclamar (403 bloqueio: 24 h; 429: 2 h).
const R = {}; for (const i of $('Ler grupos').all()) if (i.json.chave) R[i.json.chave] = i.json; const J = (k) => { try { return JSON.parse(R[k]?.valor || 'null'); } catch (e) { return null; } };
const H = 3600e3, t = Date.now(), id = (k) => R[k] ? t - (+R[k].quando || 0) : 1e15, B = 'https://sendflow.pro/sendapi', SEM = '5cA6PdsKDaji6deogBmc';
const pausa = J('pausa'); if (pausa && pausa.ate > t) return [];
const forca = +(R.forca?.quando || 0), velho = (k, lim) => id('erro:' + k) > 12 * 60e3 && (id(k) > lim || (forca && (!R[k] || +R[k].quando < forca))); // forca = alguém tocou em Atualizar grupos no painel
const out = (chave, metodo, caminho, corpo) => [{ json: { chave, metodo, url: B + caminho, corpo: corpo ? JSON.stringify(corpo) : '{}' } }];
if (velho('g:' + SEM, 9 * 60e3)) return out('g:' + SEM, 'GET', `/releases/${SEM}/groups`);
if (velho('acoes', 10 * 60e3)) return out('acoes', 'GET', `/actions?releaseId=${SEM}&limit=60`);
const A = (J('acoes') || []).filter(a => a.tipo === 'sendMessages');
// detalhe: uma vez por mensagem; as programadas são relidas a cada 30 min, porque podem mudar
const d = A.find(a => !R['a:' + a.id]) || A.find(a => !a.feito && id('a:' + a.id) > H / 2); if (d) return out('a:' + d.id, 'GET', '/actions/' + d.id);
if (velho('contas', H / 2)) return out('contas', 'GET', '/accounts');
if (velho('releases', 3 * H)) return out('releases', 'GET', '/releases');
const m = A.find(a => a.feito && a.ok && t - Date.parse(a.q) < 72 * H && id('m:' + a.id) > (t - Date.parse(a.q) < 4 * H ? H / 2 : 3 * H)); if (m) return out('m:' + m.id, 'GET', `/actions/${m.id}/message-metrics`);
const rel = (J('releases') || []).find(r => r.id === SEM), ativas = new Set((J('contas') || []).filter(c => c.ok).map(c => c.id));
const g = (rel?.contas || []).filter(a => ativas.has(a)).map(a => 'd:' + SEM + ':' + a).find(k => velho(k, 2 * H) || (velho(k, H / 2) && t - Date.parse(J(k)?.em || 0) > 2 * H)); if (g) return out(g, 'POST', `/releases/${SEM}/check-account-compatibility`, { accountId: g.split(':')[2], timeout: 120000 });
return [];
