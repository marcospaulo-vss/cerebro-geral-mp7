// 02/12 (Marcos): quem clicou em link dos e-mails do evento e quando (relatório de cliques do AC). Para a origem das entradas no grupo.
// Do lead só sai o resumo do fim do número (mesma chave do painel) e a hora; nada de e-mail ou telefone.
const C = require('crypto'), hk = (t) => C.createHash('sha256').update('sem07' + t).digest('hex').slice(0, 10);
const camp = $('Campanhas para cliques').all().map(i => i.json), out = {};
const brt = (iso) => { const ms = Date.parse(iso); return isNaN(ms) ? '' : new Date(ms - 3 * 3600e3).toISOString().slice(0, 16).replace('T', ' '); };
$input.all().forEach((it, i) => { const j = it.json || {}, cod = (camp[i] || {}).codigo || '';
  for (const k of Object.keys(j)) { const l = j[k]; if (!l || !Array.isArray(l.info)) continue;
    for (const p of l.info) { const t = String(p.phone || '').replace(/\D/g, '').slice(-8); if (t.length < 8) continue; const q = brt(p.tstamp_iso || ''); if (!q) continue; (out[hk(t)] = out[hk(t)] || []).push([q, cod]); } } });
for (const h in out) out[h] = out[h].sort().slice(-20);
return [{ json: { chave: 'email_cli', valor: JSON.stringify(out), quando: new Date(Date.now() - 3 * 3600e3).toISOString().slice(0, 16).replace('T', ' ') } }];
