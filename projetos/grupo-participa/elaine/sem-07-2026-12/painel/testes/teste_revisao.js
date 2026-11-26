// Testes da aprovação (revisao_lib.js): regras de 2 aprovações, versão que muda, LIBERADO e CANCELADO. Uso: node teste_revisao.js
const fs = require('fs'); const src = fs.readFileSync(__dirname + '/../revisao_lib.js', 'utf8');
const { estadoRev } = new Function(src + '\nreturn { estadoRev };')();
let falhas = 0; const ok = (nome, cond) => { if (!cond) { falhas++; console.log('FALHOU: ' + nome); } };
const e = (q, uid, acao, versao = 'v1') => ({ quando: '2026-11-26 10:' + q, uid, nome: uid, acao, versao });
ok('sem voto e com copy = PARA REVISAR', estadoRev([], 'v1', true, false).est === 'PARA REVISAR');
ok('sem copy = SEM COPY', estadoRev([], 'v1', false, false).est === 'SEM COPY');
ok('1 aprovação = EM REVISÃO', estadoRev([e('01', 'a', 'APROVADO')], 'v1', true, false).est === 'EM REVISÃO');
ok('2 pessoas = APROVADO', estadoRev([e('01', 'a', 'APROVADO'), e('02', 'b', 'APROVADO')], 'v1', true, false).est === 'APROVADO');
ok('mesma pessoa 2 vezes não aprova', estadoRev([e('01', 'a', 'APROVADO'), e('02', 'a', 'APROVADO')], 'v1', true, false).est === 'EM REVISÃO');
const mud = estadoRev([e('01', 'a', 'APROVADO'), e('02', 'b', 'APROVADO')], 'v2', true, false);
ok('peça mudou: aprovação cai', mud.est !== 'APROVADO' && mud.mudou === 1);
ok('LIBERADO aprova', estadoRev([{ ...e('01', 'a', 'LIBERADO'), versao: '*' }], 'v1', true, false).est === 'APROVADO');
ok('reprovado vence', estadoRev([e('01', 'a', 'APROVADO'), e('02', 'b', 'REPROVADO')], 'v1', true, false).est === 'REPROVADO');
ok('CANCELADO na planilha', estadoRev([], 'v1', true, true).est === 'CANCELADO');
ok('reaberto depois de cancelado', estadoRev([e('01', 'a', 'CANCELADO'), e('02', 'a', 'REABERTO')], 'v1', true, true).est !== 'CANCELADO');
if (falhas) { console.log(falhas + ' teste(s) da aprovação falharam'); process.exit(1); } console.log('aprovação: 10 testes ok');
