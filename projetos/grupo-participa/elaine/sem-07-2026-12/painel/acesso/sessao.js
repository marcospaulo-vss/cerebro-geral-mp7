// confere a sessão (ou a chave antiga, só até o administrador criar a senha). Devolve quem é.
const C = require('crypto'), b = $('PEDIDO').first().json.body || {}, R = {}; for (const i of $('Ler acesso').all()) if (i.json.chave) R[i.json.chave] = i.json.valor;
const J = (k) => { try { return JSON.parse(R[k] || 'null'); } catch (e) { return null; } };
const s = b.t ? J('sess:' + C.createHash('sha256').update(String(b.t)).digest('hex')) : null, u = s && s.exp > Date.now() ? J('user:' + s.email) : null, eu = u && u.status === 'ativo' ? u : null;
const adm = Object.keys(R).some(k => k.startsWith('user:') && J(k)?.papel === 'admin' && J(k)?.status === 'ativo');
const chave = !adm && String(b.k || '') === 'CHAVE_ANTIGA';
