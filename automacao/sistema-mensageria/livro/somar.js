// [LIVRO] soma as entregas da Infobip por código de disparo (uma linha por código). Só contagens, nada de pessoa.
const g = {};
for (const i of $('Ler código').all()) {
  const r = i.json; if (!r.codigo) continue;
  const o = g[r.codigo] = g[r.codigo] || { codigo: r.codigo, env: 0, ent: 0, lid: 0, fal: 0, pen: 0, custo: 0, m: {}, primeiro: '', ultimo: '' };
  o.env++; o.custo += Number(r.custo || 0);
  if (r.status === 'ENTREGUE' || r.status === 'LIDA') o.ent++;
  if (r.status === 'LIDA') o.lid++;
  if (r.status === 'PENDENTE') o.pen++;
  if (r.status === 'FALHOU') { o.fal++; const k = r.motivo || 'sem motivo'; o.m[k] = (o.m[k] || 0) + 1; }
  const q = String(r.quando || ''); if (q && (!o.primeiro || q < o.primeiro)) o.primeiro = q; if (q > o.ultimo) o.ultimo = q;
}
const ag = new Date(Date.now() - 3 * 3600e3).toISOString().slice(0, 16).replace('T', ' ');
return Object.values(g).map(o => ({ json: { codigo: o.codigo, env: o.env, ent: o.ent, lid: o.lid, fal: o.fal, pen: o.pen, custo: Math.round(o.custo * 10000) / 10000, motivos: JSON.stringify(o.m), primeiro: o.primeiro, ultimo: o.ultimo, atualizado: ag } }));
