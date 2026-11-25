// PAINEL · acesso. Login, primeiro acesso, trocar senha e pessoas. Senha só como scrypt; sessão e link só como hash. Nenhuma execução é gravada.
const C = require('crypto'), b = $('Pedido de acesso').first().json.body || {}, agora = Date.now(), SEIS = 6 * 3600e3;
const R = {}; for (const i of $('Ler acesso').all()) if (i.json.chave) R[i.json.chave] = i.json.valor;
const J = (k) => { try { return JSON.parse(R[k] || 'null'); } catch (e) { return null; } }, sha = (s) => C.createHash('sha256').update(String(s)).digest('hex');
const ops = {}, poe = (k, v) => { ops[k] = v === null ? '' : JSON.stringify(v); R[k] = ops[k]; };
const mail = (e) => String(e || '').trim().toLowerCase().slice(0, 120), okMail = (e) => /^[^@\s"'<>\\]+@[^@\s"'<>\\]+\.[^@\s"'<>\\]{2,}$/.test(e);
const cifra = (s) => { const sal = C.randomBytes(16); return sal.toString('hex') + ':' + C.scryptSync(s, sal, 64, { N: 16384, r: 8, p: 1 }).toString('hex'); };
const FALSO = '00'.repeat(16) + ':' + '00'.repeat(64);
const confere = (s, h) => { const [sal, v] = String(h || FALSO).split(':'); const a = C.scryptSync(String(s), Buffer.from(sal, 'hex'), 64, { N: 16384, r: 8, p: 1 }), w = Buffer.from(v, 'hex'); return a.length === w.length && C.timingSafeEqual(a, w) && !!h; };
const fora = () => { for (const k of Object.keys(R)) if (k.startsWith('sess:')) { const s = J(k); if (s && s.exp < agora) poe(k, null); } };
const entra = (u, longo) => { const t = C.randomBytes(32).toString('hex'); poe('sess:' + sha(t), { email: u.email, exp: agora + (longo ? 30 * 864e5 : 12 * 3600e3), em: agora }); u.ult = agora; poe('user:' + u.email, u); return { ok: true, t, email: u.email, uid: sha(u.email).slice(0, 10), nome: u.nome, papel: u.papel }; };
const link = (email) => { const t = C.randomBytes(32).toString('hex'); for (const k of Object.keys(R)) if (k.startsWith('tok:') && J(k)?.email === email) poe(k, null); poe('tok:' + sha(t), { email, exp: agora + 3600e3 }); return 'https://n8n.grupoparticipa.app.br/webhook/painel-seminario#senha=' + t; };
let resp = { erro: 'pedido inválido' }, env = null;
const sess = (() => { const s = b.t ? J('sess:' + sha(b.t)) : null; if (!s || s.exp < agora) return null; const u = J('user:' + s.email); return u && u.status === 'ativo' ? u : null; })();
const a = String(b.acao || '');
if (a === 'entrar') {
  const e = mail(b.email), u = okMail(e) ? J('user:' + e) : null, f = J('falha:' + e) || { n: 0, d: 0 }, pr = agora - f.d < 15 * 60e3;
  if (pr && f.n >= 5) resp = { erro: 'Muitas tentativas. Espere 15 minutos ou troque a senha.' };
  else if (confere(String(b.senha || '').slice(0, 200), u && u.status === 'ativo' ? u.hash : '')) { fora(); poe('falha:' + e, null); resp = entra(u, b.longo === '1'); }
  else { if (okMail(e) && u) poe('falha:' + e, { n: pr ? f.n + 1 : 1, d: agora }); resp = { erro: 'E-mail ou senha não conferem.' }; }
} else if (a === 'pedir') {
  const e = mail(b.email), u = okMail(e) ? J('user:' + e) : null; resp = { ok: true, msg: 'Se este e-mail tem acesso, o link chega em até 2 minutos. Confira também o spam.' };
  if (u && u.status !== 'bloqueado') { const p = (J('ped:' + e) || []).filter(x => agora - x < 3600e3); if (p.length < 3) { poe('ped:' + e, [...p, agora]); env = { email: e, nome: u.nome, link: link(e) }; } }
} else if (a === 'senha') {
  const k = 'tok:' + sha(b.token || ''), t = J(k), s = String(b.senha || '');
  if (!t || t.exp < agora) resp = { erro: 'Este link já foi usado ou venceu. Peça outro.' };
  else if (s.length < 8 || s.length > 200 || !/[A-Za-z]/.test(s) || !/\d/.test(s)) resp = { erro: 'Use pelo menos 8 caracteres, com letra e número.' };
  else { const u = J('user:' + t.email); if (!u || u.status === 'bloqueado') resp = { erro: 'Acesso bloqueado.' }; else { poe(k, null); poe('falha:' + t.email, null); for (const q of Object.keys(R)) if (q.startsWith('sess:') && J(q)?.email === t.email) poe(q, null); u.hash = cifra(s); u.status = 'ativo'; u.trocou = agora; resp = entra(u, false); } }
} else if (a === 'sair') { if (b.t) poe('sess:' + sha(b.t), null); resp = { ok: true }; }
else if (a === 'eu') resp = sess ? { ok: true, projetos: Object.keys(R).filter(k => k.startsWith('proj:') && R[k]).map(k => J(k)), email: sess.email, uid: sha(sess.email).slice(0, 10), nome: sess.nome, papel: sess.papel } : { erro: 'sessao' };
else if (['pessoas', 'convidar', 'situacao'].includes(a)) {
  if (!sess) resp = { erro: 'sessao' }; else if (sess.papel !== 'admin') resp = { erro: 'Só o administrador mexe nas pessoas.' };
  else {
    resp = { ok: true };
    if (a === 'convidar') { const e = mail(b.email), n = String(b.nome || '').replace(/[<>"]/g, '').trim().slice(0, 60), p = ['admin', 'editor', 'revisor', 'editor-revisor', 'leitura'].includes(b.papel) ? b.papel : 'leitura'; if (!okMail(e) || !n) resp = { erro: 'Preencha nome e e-mail.' }; else { const u = J('user:' + e) || { email: e, status: 'pendente', criado: agora }; u.nome = n; u.papel = e === sess.email ? 'admin' : p; poe('user:' + e, u); if (u.status === 'pendente') env = { email: e, nome: n, link: link(e) }; resp = { ok: true, msg: u.status === 'pendente' ? 'Convite enviado por e-mail.' : 'Pessoa atualizada.' }; } }
    if (a === 'situacao') { const e = mail(b.email), u = J('user:' + e); if (!u || e === sess.email) resp = { erro: 'Não dá para mudar esta pessoa.' }; else { u.status = b.valor === 'bloqueado' ? 'bloqueado' : u.hash ? 'ativo' : 'pendente'; poe('user:' + e, u); if (u.status === 'bloqueado') for (const q of Object.keys(R)) if (q.startsWith('sess:') && J(q)?.email === e) poe(q, null); resp = { ok: true, msg: 'Feito.' }; } }
    if (!resp.erro) resp = { ...(resp.ok ? resp : { ok: true }), pessoas: Object.keys(R).filter(k => k.startsWith('user:')).map(k => J(k)).filter(Boolean).map(u => ({ email: u.email, nome: u.nome, papel: u.papel, status: u.status, ult: u.ult || 0 })) };
  }
}
const q = new Date(agora).toISOString(), L = Object.entries(ops); if (!L.length) L.push(['nada', '']);
return L.map(([chave, valor], i) => ({ json: { chave, valor, quando: q, ...(i ? {} : { resp, env }) } }));
