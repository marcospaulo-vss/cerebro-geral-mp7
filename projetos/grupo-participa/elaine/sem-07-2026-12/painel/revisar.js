// SESSAO
/*LIB*/
// Revisão, passo 2: valida e decide. Nunca envia mensagem, nunca agenda e nunca cancela nada nas ferramentas.
const agora = new Date(Date.now() - 3 * 3600e3).toISOString().slice(0, 19).replace('T', ' '), sai = (o) => [{ json: { ok: false, resp: o } }];
if (!eu) return sai({ erro: 'sessao' });
let p; try { p = JSON.parse(b.dados || '{}'); } catch (e) { return sai({ erro: 'dados inválidos' }); }
const acao = String(p.decisao || ''), obs = String(p.obs ?? '').replace(/[\u0000-\u0009\u000b-\u001f<>]/g, ' ').trim().replace(/^[=+@\-]+/, '').slice(0, 600), cod = String(p.cod || '').slice(0, 40);
const pode = { APROVADO: ['admin', 'revisor'], AJUSTE: ['admin', 'revisor'], REPROVADO: ['admin', 'revisor'], CANCELADO: ['admin', 'revisor'], REABERTO: ['admin', 'revisor'], ENVIADA: ['admin', 'editor'], AJUSTADO: ['admin', 'editor'], 'COMENTÁRIO': ['admin', 'editor', 'revisor'] }[acao];
if (!pode) return sai({ erro: 'decisão desconhecida' });
if (!pode.some(x => String(eu.papel).split('-').includes(x))) return sai({ erro: 'Seu acesso não permite esta decisão. Peça ao administrador.' });
if (['AJUSTE', 'REPROVADO', 'CANCELADO', 'COMENTÁRIO'].includes(acao) && obs.length < 3) return sai({ erro: 'Escreva a observação: o que precisa mudar ou por quê.' });
const l = $('Qual linha').first().json.l, onb = ONB[cod]; if (!l && !onb) return sai({ erro: 'Não achei esta peça. Atualize a página.' });
let st = '', versao, mat = true, canal = 'ONBOARDING', fase = 'ONBOARDING', quando = '', peca;
if (l) {
  const r = ($('Ler linha').first().json.r || [])[0]; if (!r) return sai({ erro: 'A planilha não respondeu. Tente de novo.' });
  if (String(r[3]) !== l.peca || r[0] !== l.etapa || (l.cod && r[24] !== l.cod) || String(r[1]) !== l.data || String(r[2]).slice(0, 5) !== l.hora) return sai({ erro: 'Esta peça mudou na planilha há pouco. Toque em Atualizar agora e tente de novo em 1 minuto.' });
  st = r[7] || 'PENDENTE'; versao = versaoDe(l); mat = temMaterial(l); canal = l.canal; fase = l.etapa; quando = (l.data + ' ' + l.hora).trim(); peca = l.peca;
} else { versao = onb.v; peca = onb.n; }
if (acao === 'APROVADO' && !mat) return sai({ erro: 'Não dá para aprovar sem copy. Escreva no documento e toque em Mandar para revisão.' });
if (['ENVIADO', 'NÃO ENVIADO'].includes(st) && acao !== 'COMENTÁRIO') return sai({ erro: 'Esta peça já saiu. Só dá para comentar.' });
if (acao === 'CANCELADO' && (!l || ['AGENDADO', 'PROGRAMADO', 'TESTE OK'].includes(st))) return sai({ erro: l ? 'Esta peça já está agendada na ferramenta. Cancelar aqui não impede o envio: peça o cancelamento na ferramenta primeiro.' : 'O onboarding está no ar. Desligue pela chave na aba API ou E-mail.' });
const uid = C.createHash('sha256').update(eu.email).digest('hex').slice(0, 10), novo = { chave: cod, peca, versao, acao, obs, uid, nome: eu.nome, papel: eu.papel, quando: agora };
const ev = $('Ler revisão').all().map(i => i.json).filter(e => e.chave === cod && e.acao), rev = estadoRev([...ev, novo], versao, mat, st === 'CANCELADO');
const livre = ['PENDENTE', 'REVISÃO', 'AJUSTE', 'APROVADO', 'REPROVADO', 'CANCELADO'], H = { 'PARA REVISAR': 'REVISÃO', 'EM REVISÃO': 'REVISÃO', AJUSTE: 'AJUSTE', REPROVADO: 'REPROVADO', APROVADO: 'APROVADO', CANCELADO: 'CANCELADO', 'SEM COPY': 'PENDENTE' }[rev.est];
const M = '1iUl1EgFvVJnixnumHY-LAuVMpIw14AAPuywtOnFkVYE', G = [], br = agora.slice(8, 10) + '/' + agora.slice(5, 7) + '/' + agora.slice(0, 4) + ' ' + agora.slice(11, 16), q = l ? `'${canal}'!` : '';
if (l && l.vazio && acao === 'ENVIADA') G.push({ op: 'gravar', id: M, intervalo: `${q}G${l.linha}`, valores: [[`=HYPERLINK("${l.copy}";"abrir copy")`]] }); // a copy foi escrita no documento
if (l) { if (livre.includes(st) && acao !== 'COMENTÁRIO' && H !== st) G.push({ op: 'gravar', id: M, intervalo: `${q}H${l.linha}`, valores: [[H]] });
  G.push({ op: 'gravar', id: M, intervalo: `${q}Z${l.linha}:AA${l.linha}`, valores: [[rev.est + (rev.v.length ? ' · ' + rev.v.map(x => x[0].split(' ')[0] + ': ' + x[2].toLowerCase()).join(', ') : ''), rev.h.filter(h => h[3]).slice(-4).map(h => `${h[0].slice(8, 10)}/${h[0].slice(5, 7)} ${h[1].split(' ')[0]}: ${h[3]}`).join('\n')]] }); }
G.push({ op: 'anexar', id: M, aba: 'REVISÃO', valores: [[br, eu.nome, acao, canal, fase, quando, peca, obs, rev.est, cod]] });
const msg = { APROVADO: rev.est === 'APROVADO' ? 'Aprovada pelos dois. Liberada.' : 'Aprovada por você. Falta 1 aprovação.', AJUSTE: 'Ajuste pedido.', REPROVADO: 'Reprovada.', CANCELADO: 'Cancelada.', REABERTO: 'Reaberta para revisão.', ENVIADA: 'Enviada para revisão.', AJUSTADO: 'Ajuste feito. Voltou para revisão.', 'COMENTÁRIO': 'Comentário salvo.' }[acao];
return [{ json: { ok: true, ...novo, G, resp: { ok: true, msg, cod, rev, status: l && livre.includes(st) && acao !== 'COMENTÁRIO' ? H : undefined } } }];
