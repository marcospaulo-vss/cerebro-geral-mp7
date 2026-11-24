// Guarda só o necessário: nome do grupo, link direto, quantas pessoas e o papel dos nossos números.
const r = $input.first().json, q = $('Próxima consulta').first().json, t = String(Date.now()), s = r.statusCode, b = r.body, k = q.chave;
if (s === 403 || s === 429) { const at = Date.now() + (s === 429 ? 2 : 24) * 3600e3; return [{ json: { chave: s === 429 || /block/i.test(JSON.stringify(b || '')) ? 'pausa' : 'erro:' + k, valor: JSON.stringify({ ate: at, por: s + ' ' + k.slice(0, 40) }), quando: t } }, ...(s === 403 && !/block/i.test(JSON.stringify(b || '')) ? [{ json: { chave: k, valor: JSON.stringify({ erro: 403, g: [] }), quando: t } }] : [])]; }
const A = Array.isArray(b) ? b : b?.items || b?.releases || b?.groups || [];
let v;
if (s < 200 || s > 299) v = { erro: s, g: [], m: {} };
else if (k === 'contas') v = A.filter(c => c.type === 'whatsapp').map(c => ({ id: c.id, nome: String(c.name).slice(0, 24), fim: String(c.jidPrefix || '').slice(-4), st: c.whatsappSuspension?.suspended ? 'banido' : c.status === 'connected' ? 'conectado' : 'caiu', ok: c.status === 'connected' && !c.whatsappSuspension?.suspended, desde: c.lastDisconnectTime || 0 }));
else if (k === 'releases') v = A.filter(x => !x.archived).map(x => ({ id: x.id, nome: x.name, slug: x.slug || '', contas: x.accountIds || [], eq: (x.group?.admins || []).length }));
else if (k[0] === 'g') v = { g: A.map(x => ({ n: x.name, gid: x.gid, c: x.inviteCode || '', p: x.participantsAmount ?? null, s: !!x.suspended, f: !!x.full })) };
else v = { em: b.updatedAt || '', st: b.state || '', m: Object.fromEntries((b.groups || []).map(x => [x.jid, x.status === 'admin' ? 'a' : x.status === 'participant' ? 'p' : 'f'])) };
return [{ json: { chave: k, valor: JSON.stringify(v), quando: t } }];
