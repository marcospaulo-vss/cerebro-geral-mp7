// [sem-07-2026-12] ALARME · decide o que é urgente e merece aviso no WhatsApp do Marcos Paulo (1203). Só lê; nunca envia a lead.
// Regras (avisos-whatsapp-so-urgente): linguagem simples (o que houve, o efeito, o que fazer); problema precisa aparecer 2 vezes seguidas;
// o mesmo aviso só se repete depois de 6 h; das 23h às 7h segura e avisa às 7h.
const J = (v, d) => { try { return JSON.parse(v); } catch (e) { return d; } };
const P = {}; for (const i of $('Ler painel').all()) if (i.json && i.json.chave) P[i.json.chave] = i.json;
const val = (k, d) => P[k] ? J(P[k].valor, d) : d, qd = (k) => P[k] ? String(P[k].quando || '') : '';
const agoraMs = Date.now(), brt = new Date(agoraMs - 3 * 3600e3), hora = brt.getUTCHours(), agoraTx = brt.toISOString().slice(0, 16).replace('T', ' ');
const idade = (q) => { if (!q) return null; const t = Date.parse(q.replace(' ', 'T') + ':00-03:00'); return isNaN(t) ? null : Math.round((agoraMs - t) / 6e4); };
const st = val('alarme', { conta: {}, ultimo: {}, tpl: {}, num: {}, segura: [] });
st.conta = st.conta || {}; st.ultimo = st.ultimo || {}; st.tpl = st.tpl || {}; st.num = st.num || {}; st.segura = st.segura || [];
const achados = {}; // chave -> {tit, det, imediato}
// 0) erro num fluxo do painel (vem do Error Trigger)
let erro = null; try { erro = $('Erro em fluxo do painel').first().json; } catch (e) { erro = null; }
if (erro && erro.workflow) { const n = String(erro.workflow.name || 'um fluxo do painel'); achados['erro:' + n] = { tit: 'Um fluxo do painel parou com erro: ' + n.replace('[sem-07-2026-12] ', ''), det: 'Enquanto isso, parte dos números do painel pode ficar desatualizada. Os disparos não dependem do painel. O que fazer: me chame aqui no Claude para eu olhar o erro.', imediato: true }; }
// 1) coletas paradas
for (const [k, lim, nome, efeito] of [['ac', 20, 'os e-mails (ActiveCampaign)', 'os números de e-mail do painel pararam'], ['leads', 20, 'as inscrições', 'o painel parou de mostrar inscrições novas'], ['planilha', 45, 'a planilha de mensageria', 'o painel parou de ler a planilha (status e horários)'], ['templates', 20, 'os templates da Infobip', 'mudança de categoria de template não aparece no painel']]) {
  const m = idade(qd(k)); if (m != null && m > lim) achados['parado:' + k] = { tit: 'O painel parou de ler ' + nome + ' há ' + m + ' minutos', det: 'Efeito: ' + efeito + '. Os envios em si não param. O que fazer: me chame aqui no Claude para eu reiniciar a leitura.' };
}
// 2) template mudou de categoria ou saiu de aprovado (compara com a última leitura)
const novos = {}; for (const t of val('templates', [])) { if (!t || !t.nome) continue; novos[t.nome] = [t.status, t.categoria];
  const v = st.tpl[t.nome]; if (!v) continue;
  if (v[1] === 'UTILITY' && t.categoria === 'MARKETING') achados['tpl:' + t.nome] = { tit: 'O template ' + t.nome + ' passou de Utilidade para Marketing', det: 'Cada mensagem com ele passa a custar cerca de 6 vezes mais (R$ 0,47 em vez de R$ 0,08). O que fazer: não use esse template nos próximos envios; me peça uma versão nova em Utilidade.', imediato: true };
  if (v[0] === 'APPROVED' && t.status !== 'APPROVED') achados['tplst:' + t.nome] = { tit: 'O template ' + t.nome + ' deixou de estar aprovado (' + t.status + ')', det: 'Envio com ele não sai. O que fazer: me chame aqui no Claude para trocar o template antes do próximo disparo.', imediato: true }; }
if (Object.keys(novos).length) st.tpl = novos;
// 3) número 1864 e saldo
const sa = val('saude', {}), nu = sa.numero || {};
if (st.num.qualidade && nu.qualidade && nu.qualidade !== st.num.qualidade && /MEDIUM|LOW/.test(nu.qualidade)) achados['num:q'] = { tit: 'A qualidade do número 1864 caiu para ' + (nu.qualidade === 'LOW' ? 'baixa' : 'média'), det: 'Se continuar caindo, a Meta limita ou bloqueia os envios desse número. O que fazer: segure disparos extras hoje e me chame para revermos o texto e o público.', imediato: true };
if (st.num.status && nu.status && nu.status !== st.num.status && !/CONNECTED|FLAGGED/.test(nu.status)) achados['num:s'] = { tit: 'O número 1864 mudou de situação: ' + nu.status, det: 'Os envios de API podem não sair. O que fazer: me chame aqui no Claude agora.', imediato: true };
if (nu.qualidade) st.num = { qualidade: nu.qualidade, status: nu.status };
if (typeof sa.saldo === 'number' && sa.saldo < 500) achados['saldo'] = { tit: 'O saldo da Infobip está em R$ ' + Math.round(sa.saldo), det: 'Abaixo de R$ 500, um disparo grande pode parar no meio. O que fazer: peça a recarga da Infobip hoje.' };
// 4) link do grupo
const lk = val('link', null); if (lk && lk.ok === false) achados['link'] = { tit: 'O link de entrada do grupo não está abrindo o grupo', det: 'Quem tocar em Entrar no grupo não consegue entrar. O que fazer: me chame aqui no Claude para eu conferir o SendFlow.' };
// contagem (2 vezes seguidas), repetição só depois de 6 h, noite segura
const conta = {}; for (const k of Object.keys(achados)) conta[k] = (st.conta[k] || 0) + 1; st.conta = conta;
const podeAvisar = hora >= 7 && hora < 23, avisos = [];
for (const [k, a] of Object.entries(achados)) { if (!(a.imediato || conta[k] >= 2)) continue; if (st.ultimo[k] && agoraMs - st.ultimo[k] < 6 * 3600e3) continue;
  if (podeAvisar) { avisos.push({ tit: a.tit, det: a.det }); st.ultimo[k] = agoraMs; } else if (!st.segura.some(s => s.k === k)) st.segura.push({ k, tit: a.tit, det: a.det }); }
if (podeAvisar && st.segura.length) { for (const s of st.segura) { avisos.push({ tit: s.tit, det: '(ficou guardado da madrugada) ' + s.det }); st.ultimo[s.k] = agoraMs; } st.segura = []; }
for (const k of Object.keys(st.ultimo)) if (agoraMs - st.ultimo[k] > 2 * 86400e3) delete st.ultimo[k];
return [{ json: { chave: 'alarme', valor: JSON.stringify(st), quando: agoraTx, avisos: avisos.slice(0, 3), achados: Object.keys(achados) } }];
