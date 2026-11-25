// Revisão: compartilhado pelo resumo (agrega) e pela decisão (revisar). Estado sempre recalculado do histórico; nada é apagado.
const versaoDe = (l) => { const t = [l.peca, l.data, l.hora, l.copy, l.arte, l.texto, l.link, /^(API|E-MAIL)$/.test(l.canal) ? l.det : ''].map(x => String(x || '').trim()).join('|') + (VC[l.cod] ? '|' + VC[l.cod] : ''); let h = 5381; for (const c of t) h = ((h * 33) ^ c.codePointAt(0)) >>> 0; return h.toString(36); };
const temMaterial = (l) => !!((l.copy && !l.vazio) || l.texto || (l.canal === 'API' && l.det));
function estadoRev(ev, versao, material, canceladoNaPlanilha) {
  ev = [...ev].sort((a, b) => a.quando < b.quando ? -1 : 1); let v = {}, cancel = false, reaberto = false, aberto = false;
  for (const e of ev) { if (['APROVADO', 'AJUSTE', 'REPROVADO'].includes(e.acao)) v[e.uid] = e; else if (['ENVIADA', 'AJUSTADO'].includes(e.acao)) { v = {}; aberto = true; } else if (e.acao === 'CANCELADO') { cancel = true; reaberto = false; } else if (e.acao === 'REABERTO') { cancel = false; reaberto = true; v = {}; aberto = true; } }
  const L = Object.values(v), val = L.filter(e => e.versao === versao), mudou = L.some(e => e.versao !== versao), n = val.filter(e => e.acao === 'APROVADO').length;
  const lib = ev.some(e => e.acao === 'LIBERADO' && (e.versao === '*' || e.versao === versao));
  const est = lib && !cancel ? 'APROVADO' : cancel || (canceladoNaPlanilha && !reaberto) ? 'CANCELADO' : val.some(e => e.acao === 'REPROVADO') ? 'REPROVADO' : val.some(e => e.acao === 'AJUSTE') ? 'AJUSTE' : n >= 2 ? 'APROVADO' : n === 1 ? 'EM REVISÃO' : material || aberto ? 'PARA REVISAR' : 'SEM COPY';
  return { est, n, mudou: !lib && mudou && est !== 'CANCELADO' ? 1 : 0, v: val.map(e => [e.nome, e.uid, e.acao]), h: ev.slice(-14).map(e => [e.quando.slice(0, 16), e.nome, e.acao, e.obs || '']) };
}
const VC = {}; /*VC*/
const ONB = {}; /*ONB*/
