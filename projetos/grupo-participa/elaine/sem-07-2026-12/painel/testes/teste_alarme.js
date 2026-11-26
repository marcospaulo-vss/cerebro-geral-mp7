// Testa o alarme.js com a tabela do painel de agora e com casos forçados (template que vira Marketing, coleta parada). Uso: node teste_alarme.js painel.json
const fs = require('fs'); const base = JSON.parse(fs.readFileSync(process.argv[2], 'utf8')).filter(r => r.chave !== 'alarme');
const src = fs.readFileSync(__dirname + '/../alarme.js', 'utf8');
const roda = (linhas, erro) => new Function('$', src)((n) => ({ all: () => (n === 'Ler painel' ? linhas : []).map(json => ({ json })), first: () => { if (n === 'Erro em fluxo do painel' && erro) return { json: erro }; throw new Error('sem'); } }))[0].json;
let falhas = 0; const ok = (nome, c) => { if (!c) { falhas++; console.log('FALHOU: ' + nome); } };
const r0 = roda(base); ok('roda com os dados de agora', r0 && r0.chave === 'alarme'); console.log('agora encontra:', r0.achados.join(', ') || 'nada');
// template que era Utilidade vira Marketing: avisa na hora (se for de dia)
const st = JSON.parse(r0.valor); const t0 = Object.keys(st.tpl)[0];
if (t0) { st.tpl[t0] = ['APPROVED', 'UTILITY']; const tp = JSON.parse(base.find(x => x.chave === 'templates').valor).map(t => t.nome === t0 ? { ...t, categoria: 'MARKETING' } : t);
  const L = base.map(x => x.chave === 'templates' ? { ...x, valor: JSON.stringify(tp) } : x).concat([{ chave: 'alarme', valor: JSON.stringify(st), quando: '' }]);
  const r1 = roda(L); ok('acha template que virou Marketing', r1.achados.includes('tpl:' + t0)); }
// coleta parada só avisa na 2ª vez
const velho = base.map(x => x.chave === 'ac' ? { ...x, quando: '2026-01-01 00:00' } : x); const r2 = roda(velho); ok('coleta parada é achada', r2.achados.includes('parado:ac'));
ok('1ª vez não avisa coleta parada', !r2.avisos.some(a => /e-mails/.test(a.tit)));
const r3 = roda(velho.concat([{ chave: 'alarme', valor: r2.valor, quando: '' }])); const dia = (new Date(Date.now() - 3 * 3600e3).getUTCHours()); 
ok('2ª vez avisa (de dia) ou guarda (de noite)', dia >= 7 && dia < 23 ? r3.avisos.some(a => /e-mails/.test(a.tit)) : JSON.parse(r3.valor).segura.length > 0);
const r4 = roda(velho.concat([{ chave: 'alarme', valor: r3.valor, quando: '' }])); ok('não repete antes de 6 h', !r4.avisos.some(a => /e-mails/.test(a.tit)));
const r5 = roda(base, { workflow: { name: '[sem-07-2026-12] PAINEL · coleta' } }); ok('erro de fluxo avisa na hora', r5.achados.some(k => k.startsWith('erro:')));
ok('aviso sem telefone', !/\d{8}/.test(JSON.stringify(r3.avisos)));
if (falhas) { console.log(falhas + ' teste(s) do alarme falharam'); process.exit(1); } console.log('alarme: 8 testes ok');
