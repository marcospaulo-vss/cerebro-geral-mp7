// tipo: código · atualizado: 2026-12-15
// Casa cada peça da planilha (GRUPO e E-MAIL) com o envio real na ferramenta e devolve o que gravar na coluna
// ID NA FERRAMENTA. Só preenche célula vazia; nunca troca o que alguém escreveu. Nada aqui envia mensagem.
// Entradas: projetos (projetos.json), abas [{proj, aba, canal, sid, r: valores}], acoes do SendFlow, campanhas do AC, agora.
// Usado no Mac (teste.js) e no nó de código do n8n (sobe_casar.py cola este arquivo no fluxo).

const OFS = 3 * 3600e3;                       // Brasília, UTC-3
const JANELA = 15 * 60e3;                     // horário da linha x horário do envio
const CONT = ['JdyS5RoWxQk57twFG9Im'];        // campanha do Contingência (testes): nunca casa
const FORA = /CANCELAD|NÃO ENVIADO|NAO ENVIADO|REVIS|AGUARDANDO|FEITO/i;

function norm(s) {
  return String(s || '').normalize('NFD').replace(/[̀-ͯ]/g, '').toLowerCase()
    .replace(/https?:\/\//g, '').replace(/[^a-z0-9/.\- ]+/g, ' ').replace(/\s+/g, ' ').trim();
}
function quando(d, h) {
  const dm = String(d || '').match(/(\d\d)\/(\d\d)\/(\d{4})/), hm = String(h || '').match(/(\d{1,2}):(\d\d)/);
  if (!dm || !hm) return null;
  return new Date(Date.UTC(+dm[3], +dm[2] - 1, +dm[1], +hm[1], +hm[2]) + OFS);
}
function col(n) { let s = ''; while (n >= 0) { s = String.fromCharCode(65 + n % 26) + s; n = Math.floor(n / 26) - 1; } return s; }
// slugs dos links da linha (ex.: ht34-o1-lead), para achar na mensagem enviada
function slugs(link) {
  const out = [];
  for (const m of String(link || '').matchAll(/(?:[a-z0-9-]+\.)+[a-z]{2,}\/([A-Za-z0-9_\-\/]{4,})/g)) out.push(m[1].toLowerCase().replace(/\/$/, ''));
  return out;
}
function textoAcao(a) {
  return (a.messages || []).map(m => { const x = m.message || {}; return [x.text, x.caption, x.title, x.name].filter(Boolean).join(' '); }).join(' ');
}

function casar(projetos, abas, acoes, campanhas, agora) {
  const T = agora.getTime(), grava = [], log = [];
  const ac = (campanhas || []).map(c => ({ id: String(c.id), nome: c.name || '', n: norm(c.name), t: new Date(c.sdate || c.ldate || 0).getTime(), status: String(c.status) }))
    .filter(c => c.t);
  const sf = (acoes || []).filter(a => a.type === 'sendMessages' && !a.parentId && !CONT.includes(a.releaseId))
    .map(a => ({ id: a.id, rel: a.releaseId, t: new Date(a.scheduledTo || a.startedAt || a.createdAt).getTime(), txt: norm(textoAcao(a)), raw: textoAcao(a) }));
  const usados = new Set();
  for (const ab of abas) {
    const p = projetos[ab.proj] || {};
    // um cabeçalho vale para a aba inteira (o mesmo critério do vigia): os cabeçalhos das outras seções podem vir sem STATUS
    const hi = ab.r.findIndex(l => l && l.includes('STATUS') && l.includes('ENVIADOS'));
    if (hi < 0) continue;
    const h = {}; ab.r[hi].forEach((n, j) => { if (n && !(n in h)) h[n] = j; });
    const tags = [p.tag, (p.ac_tag || '').replace(/[\[\]]/g, '')].filter(Boolean).map(norm);
    ab.r.forEach((r, i) => {
      if (i <= hi || !r || !('ID NA FERRAMENTA' in h)) return;
      const q = quando(r[h['DATA']], r[h['HORÁRIO']]); if (!q) return;
      if (String(r[h['ID NA FERRAMENTA']] || '').trim()) return;           // já tem: não mexe
      const st = String(r[h['STATUS']] || '');
      if (FORA.test(st)) return;
      if (q.getTime() > T + 10 * 86400e3 || q.getTime() < T - 4 * 86400e3) return;   // só a janela viva
      const linha = i + 1, celula = `'${ab.aba}'!${col(h['ID NA FERRAMENTA'])}${linha}`;
      const peca = String(r[h['ID DA PEÇA']] || r[h['CÓDIGO']] || '').trim();
      if (ab.canal === 'grupo') {
        const chaves = slugs(r[h['LINK']]).concat(slugs(r[h['LINK NOS ANTIGOS']]));
        const txt = norm(r[h['TEXTO DA MENSAGEM']]).slice(0, 70);
        if (!chaves.length && txt.length < 25) { log.push(`${ab.proj} ${ab.aba} L${linha}: sem link nem texto para casar`); return; }
        const ids = sf.filter(a => Math.abs(a.t - q.getTime()) <= JANELA && !usados.has(a.id)
          && (chaves.some(k => a.txt.includes(k)) || (txt.length >= 25 && a.txt.includes(txt)))).map(a => a.id);
        if (!ids.length) return;
        ids.forEach(x => usados.add(x));
        grava.push({ sid: ab.sid, intervalo: celula, valor: ids.join(', '), proj: ab.proj, canal: 'grupo', linha, peca });
      } else if (ab.canal === 'email') {
        // com o código da peça no nome da campanha (ex.: "· E057 ·"), o código manda (até 36 h de diferença);
        // sem código, vale o horário (±15 min) + a tag do evento, e só se houver um candidato
        const cod = peca ? new RegExp('(^|[^a-z0-9])' + norm(peca).replace(/[.\-]/g, '\\$&') + '([^a-z0-9]|$)') : null;
        const cand = ac.filter(c => !usados.has('ac' + c.id) && tags.some(t => c.n.includes(t)));
        const porCodigo = cod ? cand.filter(c => cod.test(c.n) && Math.abs(c.t - q.getTime()) <= 36 * 3600e3) : [];
        const porHora = cand.filter(c => Math.abs(c.t - q.getTime()) <= JANELA);
        const escolha = porCodigo.length ? porCodigo : (porHora.length === 1 ? porHora : []);
        if (!escolha.length && porHora.length > 1) { log.push(`${ab.proj} E-MAIL L${linha}: ${porHora.length} campanhas no mesmo horário, não casei`); return; }
        if (!escolha.length) return;
        escolha.forEach(c => usados.add('ac' + c.id));
        grava.push({ sid: ab.sid, intervalo: celula, valor: 'AC ' + escolha.map(c => c.id).join(', '), proj: ab.proj, canal: 'email', linha, peca });
      }
    });
  }
  return { grava, log };
}
if (typeof module !== 'undefined') module.exports = { casar, norm, quando, slugs };
