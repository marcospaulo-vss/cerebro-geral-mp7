// Roda o agrega.js de verdade, fora do n8n, com a tabela do painel lida agora (arquivo passado como argumento) e confere o resumo. Uso: node teste_agrega.js painel.json
const fs = require('fs'); const linhas = JSON.parse(fs.readFileSync(process.argv[2], 'utf8'));
const lib = fs.readFileSync(__dirname + '/../revisao_lib.js', 'utf8'), src = fs.readFileSync(__dirname + '/../agrega.js', 'utf8').replace('/*LIB*/', lib);
const $ = (n) => ({ all: () => (n === 'Painel guardado' ? linhas : []).map(json => ({ json })), first: () => ({ json: {} }) });
let saida; try { saida = new Function('$', 'require', src)($, require); } catch (e) { console.log('FALHOU: o agrega quebrou com os dados de agora: ' + e.message); process.exit(1); }
const r = JSON.parse(saida[0].json.valor); let falhas = 0; const ok = (nome, c) => { if (!c) { falhas++; console.log('FALHOU: ' + nome); } };
ok('tem agora', /^\d{4}-\d\d-\d\d \d\d:\d\d$/.test(r.agora));
ok('tem linhas da planilha', Array.isArray(r.agenda && r.agenda.linhas) && r.agenda.linhas.length > 0);
ok('tem e-mails', Array.isArray(r.email && r.email.campanhas));
ok('não manda o mapa de e-mail por pessoa à tela', !r.email || r.email.em === undefined);
ok('cada lead sem telefone', Array.isArray(r.cada) && r.cada.every(c => !/\d{8}/.test(JSON.stringify(c).replace(/\d{4}-\d\d-\d\d \d\d:\d\d/g, ''))));
ok('alertas é lista', Array.isArray(r.alertas));
ok('resumo real existe', r.real && typeof r.real.insc === 'number');
ok('inteligência: grupos de quem parou, sem telefone', r.real && r.real.seg && typeof r.real.seg.fora === 'number' && !/\d{8}/.test(JSON.stringify(r.real.seg)));
if (falhas) { console.log(falhas + ' teste(s) do resumo falharam'); process.exit(1); } console.log('resumo: 8 testes ok (' + r.agenda.linhas.length + ' linhas, ' + r.real.insc + ' inscritos)');
