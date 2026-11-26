// SESSAO
// Ações do painel: posição dos cartões, disparo (linha da planilha) e lista. Nunca envia mensagem e nunca marca ENVIADO.
const agora = new Date(Date.now() - 3 * 3600e3).toISOString().slice(0, 16).replace('T', ' '), dmy = agora.slice(8, 10) + '/' + agora.slice(5, 7) + '/' + agora.slice(0, 4) + ' ' + agora.slice(11);
const sai = (o) => [{ json: { tipo: 'erro', resp: o } }];
if (!eu) return sai({ erro: 'sessao' }); if (b.acao === 'reler') return [{ json: { tipo: 'reler', chave: 'forca', valor: '1', quando: String(Date.now()), resp: { ok: true, msg: 'Relendo agora. A planilha leva 1 minuto; os grupos, até 3.' } } }]; if (!['admin', 'editor', 'editor-revisor'].includes(eu.papel)) return sai({ erro: 'Seu acesso é só de leitura.' });
let p; try { p = JSON.parse(b.dados || '{}'); } catch (e) { return sai({ erro: 'dados inválidos' }); }
const tx = (v, n = 120) => String(v ?? '').replace(/[\u0000-\u001f<>]/g, ' ').trim().replace(/^[=+@\-]+/, '').slice(0, n), url = (v) => { v = String(v ?? '').trim(); return !v ? '' : /^https:\/\/[^\s"'<>]+$/.test(v) ? v.slice(0, 400) : null; };
const M = '1iUl1EgFvVJnixnumHY-LAuVMpIw14AAPuywtOnFkVYE', G = (intervalo, valores) => ({ op: 'gravar', id: M, intervalo, valores });
const ler = (n) => ($('Ler ' + n).first().json.r || []), N = ler('NOTAS').filter(l => l.slice(0, 6).some(c => String(c).trim())).map(l => l.slice(0, 6));
const nota = (canal, t) => G(`NOTAS!A5:F${5 + N.length}`, [[dmy, eu.nome, canal, t, 'FEITO', 0], ...N]);
if (b.acao === 'posicao') { const ch = tx(p.fluxo, 60).replace(/[^a-z0-9:_-]/gi, ''); const pos = {}; for (const [k, v] of Object.entries(p.pos || {}).slice(0, 40)) if (/^[a-z0-9_-]{1,40}$/i.test(k) && Array.isArray(v)) pos[k] = [Math.max(0, Math.min(6000, +v[0] || 0)), Math.max(0, Math.min(6000, +v[1] || 0))]; return [{ json: { tipo: 'tabela', chave: 'layout:' + ch, valor: JSON.stringify(pos), quando: agora, resp: { ok: true } } }]; }
if (b.acao === 'disparo') {
  const canal = ['API', 'E-MAIL', 'GRUPO', 'LIGAÇÃO', 'SMS'].includes(p.canal) ? p.canal : 'API', q = `'${canal}'`, txt = !/^(API|E-MAIL)$/.test(canal), L = ler('canal'), base = 5; let i = -1, novo = !p.linha;
  const pasta = /^(RECUPERAÇÃO|AQUECIMENTO(?: \d)?|CAPTAÇÃO|FALTAM [1-5])$/.test(p.pasta) ? p.pasta : 'RECUPERAÇÃO';
  if (novo) i = L.findIndex(l => l[0] === pasta && !l[3]); else { i = p.linha - base; const l = L[i]; if (!l || !/^(RECUPERAÇÃO|AQUECIMENTO(?: \d)?|CAPTAÇÃO|FALTAM \d|CPL \d)$/.test(l[0]) || String(l[3]) !== String(p.antes || '')) return sai({ erro: 'Esta linha mudou na planilha. Atualize e tente de novo.' }); }
  if (i < 0 || !L[i]) return sai({ erro: 'Não há linha livre na pasta ' + pasta + '. Acrescente linhas na planilha.' });
  const l = L[i], n = i + base, peca = tx(p.peca), data = String(p.data || ''), hora = String(p.hora || ''), st = String(p.status || 'PENDENTE'), fech = ['ENVIADO', 'NÃO ENVIADO', 'CANCELADO'].includes(l[7]);
  if (!peca) return sai({ erro: 'Dê um nome ao disparo.' }); if (data && !/^\d\d\/\d\d\/20\d\d$/.test(data)) return sai({ erro: 'Data no formato dd/mm/aaaa.' }); if (hora && !/^\d\d:\d\d$/.test(hora)) return sai({ erro: 'Horário no formato 00:00.' });
  const lk = url(p.link), cp = url(p.copy), ar = url(p.arte); if (lk === null || cp === null || ar === null) return sai({ erro: 'Links precisam começar com https://' });
  const livre = ['PENDENTE', 'REVISÃO', 'AJUSTE', 'PROGRAMADO'], O = [], longo = String(p.texto ?? '').replace(/[\u0000-\u0009\u000b-\u001f<>]/g, ' ').trim().replace(/^[=+@\-]+/, '').slice(0, 1800), stN = ['APROVADO', 'REPROVADO'].includes(l[7]) ? (peca !== l[3] || data !== l[1] || hora !== String(l[2]).slice(0, 5) || (txt && longo !== String(l[19] || '').trim()) ? 'REVISÃO' : l[7]) : livre.includes(st) ? st : (l[7] || 'PENDENTE');
  const g = cp ? `=HYPERLINK("${cp}";"abrir copy")` : /^abrir/.test(l[6] || '') ? '' : (l[6] || '');
  if (!fech) { O.push(G(`${q}!B${n}:H${n}`, [[data, hora, peca, lk, tx(p.publico, 80), g, stN]])); if (tx(p.template, 90) !== (l[17] || '')) O.push(G(`${q}!R${n}`, [[tx(p.template, 90)]])); }
  O.push(G(`${q}!T${n}:X${n}`, [[txt ? longo : tx(p.tipo, 40), canal === 'GRUPO' ? (l[20] || '') : tx(p.lista, 12), ar ? `=HYPERLINK("${ar}";"abrir arte")` : (p.arte === '' ? '' : l[21] || ''), tx(p.estr, 120), tx(p.apr, 300)]]));
  if (canal === 'GRUPO') { const la = url(p.linkAnt); if (la === null) return sai({ erro: 'O link dos antigos precisa começar com https://' }); const sa = ['PENDENTE', 'NÃO VAI', 'CANCELADO'].includes(p.antigos) ? p.antigos : 'PENDENTE', sf = ['ENVIADO', 'AGENDADO', 'NÃO ENVIADO'].includes(l[28]) ? l[28] : sa; if (sf !== l[28] || la !== (l[29] || '')) O.push(G(`${q}!AC${n}:AD${n}`, [[sf, la]])); }
  if (!l[24]) O.push(G(`${q}!Y${n}`, [[canal[0] + 'P' + Date.now().toString(36).slice(-6)]]));
  O.push(nota(canal, `${novo ? 'Criou' : 'Editou'} pelo painel o disparo "${peca}" (${data || 'sem data'} ${hora}), aba ${canal} linha ${n}`));
  return O.map((o, k) => ({ json: { tipo: 'planilha', corpo: JSON.stringify(o), ...(k ? {} : { resp: { ok: true, msg: `Salvo na aba ${canal}, linha ${n}.`, linha: n } }) } }));
}
if (b.acao === 'lista') {
  const L = ler('LISTAS'), u = url(p.link); if (u === null) return sai({ erro: 'O link precisa começar com https://' }); const nome = tx(p.nome, 80); if (!nome) return sai({ erro: 'Dê um nome à lista.' });
  let i = p.codigo ? L.findIndex(l => l[0] === p.codigo) : L.findIndex(l => !l[0]); if (i < 0) return sai({ erro: 'Lista não encontrada.' });
  const cod = p.codigo || 'L' + String(i + 1).padStart(2, '0'), n = 5 + i;
  const O = [G(`LISTAS!A${n}:G${n}`, [[cod, nome, tx(p.onde, 40), u, p.pessoas === '' ? '' : Math.max(0, parseInt(p.pessoas) || 0), L[i][5] || dmy.slice(0, 10), tx(p.como, 160)]]), G(`LISTAS!J${n}`, [[tx(p.obs, 120)]]), nota('LISTA', `${p.codigo ? 'Editou' : 'Cadastrou'} pelo painel a lista ${cod} · ${nome}`)];
  return O.map((o, k) => ({ json: { tipo: 'planilha', corpo: JSON.stringify(o), ...(k ? {} : { resp: { ok: true, msg: 'Lista ' + cod + ' salva.', codigo: cod } }) } }));
}
if (['liga', 'acauto', 'projeto', 'descricao'].includes(b.acao) && eu.papel !== 'admin') return sai({ erro: 'Só o administrador liga e desliga.' });
if (b.acao === 'aviso') { const est = ['resolvido', 'visto', 'aberto'].includes(p.est) ? p.est : 'visto', id = tx(p.id, 20).replace(/[^a-z0-9]/gi, ''); if (!id) return sai({ erro: 'aviso sem identificação' });
  const H = (() => { try { return JSON.parse($('Ler painel').all().map(i => i.json).find(x => x.chave === 'avisos')?.valor || '[]'); } catch (e) { return []; } })();
  const e = { id, t: tx(p.t, 200), o: tx(p.o, 300), est, acao: tx(p.acao, 400), quem: eu.nome, em: agora }; H.push(e);
  const pal = { resolvido: 'RESOLVIDO', visto: 'VISTO', aberto: 'REABERTO' }[est];
  return [{ json: { tipo: 'tabela', chave: 'avisos', valor: JSON.stringify(H.slice(-400)), quando: agora, nota: JSON.stringify(nota('PAINEL', `AVISO ${pal}: ${e.t}${e.acao ? ' · O que foi feito: ' + e.acao : ''}`)), resp: { ok: true, msg: { resolvido: 'Aviso marcado como resolvido.', visto: 'Aviso marcado como visto.', aberto: 'Aviso reaberto.' }[est], e } } }]; }
if (b.acao === 'liga') { const c = p.canal === 'email' ? 'email' : 'api', at = (() => { try { return JSON.parse($('Ler painel').all().map(i => i.json).find(x => x.chave === 'liga')?.valor || '{}'); } catch (e) { return {}; } })(); at[c] = p.on === true; at.quem = eu.nome; at.em = agora;
  return [{ json: { tipo: 'tabela', chave: 'liga', valor: JSON.stringify(at), quando: agora, nota: JSON.stringify(nota(c === 'api' ? 'API' : 'E-MAIL', (p.on ? 'LIGOU' : 'DESLIGOU') + ' pelo painel o onboarding (' + (c === 'api' ? 'confirmação por API' : 'entrada na lista 733') + ')')), resp: { ok: true, liga: at, msg: (c === 'api' ? 'API' : 'E-mail') + (p.on ? ' ligada.' : ' desligada.').replace('ligada', c === 'api' ? 'ligada' : 'ligado') } } }]; }
if (b.acao === 'descricao') { if (eu.papel !== 'admin') return sai({ erro: 'Só o administrador muda a descrição.' }); const tx2 = String(p.texto ?? '').replace(/[\u0000-\u0008\u000b-\u001f]/g, '').trim().slice(0, 2000), gs = (Array.isArray(p.grupos) ? p.grupos : []).map(String).filter(g => /^\d{15,20}$/.test(g)).slice(0, 20), acc = String(p.conta || ''); if (tx2.length < 10 || !gs.length || !/^[A-Za-z0-9]{15,30}$/.test(acc)) return sai({ erro: 'Confira o texto, o grupo e o número.' });
  const R5 = '5cA6PdsKDaji6deogBmc'; return [{ json: { tipo: 'descricao', corpo1: JSON.stringify({ group: { fixedDescription: tx2 } }), corpo2: JSON.stringify({ releaseId: R5, accountsFrom: 'accounts', accounts: [acc], to: { type: 'groups', ids: gs }, data: { description: tx2 } }), nota: JSON.stringify(nota('GRUPO', 'Trocou pelo painel a descrição de ' + gs.length + ' grupo(s)')), resp: { ok: true, msg: 'Pedido enviado ao SendFlow. A troca leva até 3 minutos.' } } }]; }
if (b.acao === 'acauto') { if (!['653', '654'].includes(String(p.id))) return sai({ erro: 'automação desconhecida' });
  return [{ json: { tipo: 'ac', id: String(p.id), corpo: JSON.stringify({ automation: { status: p.on ? '1' : '2' } }), nota: JSON.stringify(nota('E-MAIL', (p.on ? 'LIGOU' : 'DESLIGOU') + ' pelo painel a automação ' + p.id + ' do ActiveCampaign')), resp: { ok: true, msg: 'Automação ' + p.id + (p.on ? ' ligada.' : ' desligada.') } } }]; }
if (b.acao === 'projeto') { const id = tx(p.id || p.nome, 40).toLowerCase().normalize('NFD').replace(/[^a-z0-9]+/g, '-').replace(/^-|-$/g, ''); const lk = url(p.link), lo = url(p.logo); if (!id || lk === null || lo === null) return sai({ erro: 'Confira o nome e os links (https://).' });
  const v = { id, nome: tx(p.nome, 70), sub: tx(p.sub, 60), datas: tx(p.datas, 40), status: p.status === 'antigo' ? 'antigo' : 'ativo', cor: /^#[0-9a-f]{6}$/i.test(p.cor) ? p.cor : '#F2690D', logo: lo, link: lk, marca: tx(p.marca, 20), ordem: Number(p.ordem) || 50 };
  return [{ json: { tipo: 'acesso', chave: 'proj:' + id, valor: JSON.stringify(v), quando: agora, resp: { ok: true, msg: 'Projeto salvo.' } } }]; }
return sai({ erro: 'ação desconhecida' });
