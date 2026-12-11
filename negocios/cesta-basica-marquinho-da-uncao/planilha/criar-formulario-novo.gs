// Cria o formulário novo de pedidos (cópia do antigo, com as mesmas perguntas),
// liga na planilha Marquinho_Uncao_V10, abre para respostas e desliga o antigo.
// Como usar: na planilha, Extensões → Apps Script → + (novo arquivo) → cole tudo
// → Salvar → escolha criarFormularioNovo no menu de cima → Executar → autorize.
// O resultado (link novo) aparece em "Registro de execução", embaixo.

var FORM_ANTIGO = '1fipFV6464hyfY11Q6EQkw711rBBfti5O79VqudjdLXA';
var PLANILHA = '12NQOEy2a_pPgUN26CvGMzP8Fo2tt6FLIC1DPaQ3Ibuw';

function criarFormularioNovo() {
  // 1) Espaço da conta: se o Drive estiver cheio, o Google não deixa abrir formulário
  var usado = DriveApp.getStorageUsed(), limite = DriveApp.getStorageLimit();
  Logger.log('Armazenamento: ' + (usado / 1e9).toFixed(2) + ' GB de ' + (limite / 1e9).toFixed(2) + ' GB');
  if (limite > 0 && usado >= limite) {
    Logger.log('PAROU: o armazenamento da conta está cheio. É isso que trava o formulário. Libere espaço no Drive/Gmail e rode de novo.');
    return;
  }

  // 2) Copia o formulário antigo (mesmas perguntas e opções, sem as respostas)
  var antigo = FormApp.openById(FORM_ANTIGO);
  var copia = DriveApp.getFileById(FORM_ANTIGO).makeCopy('🧺 Pedidos Marquinho (novo)');
  var novo = FormApp.openById(copia.getId());

  // 3) Liga na planilha de sempre e abre para respostas, sem limite
  novo.setDestination(FormApp.DestinationType.SPREADSHEET, PLANILHA);
  try { novo.setPublished(true); } catch (e) { Logger.log('Aviso ao publicar: ' + e); }
  novo.setAcceptingResponses(true);
  novo.setLimitOneResponsePerUser(false);
  novo.setRequireLogin(false);

  // 4) Desliga o antigo da planilha para não confundir
  try { antigo.removeDestination(); } catch (e) { Logger.log('Aviso ao desligar o antigo: ' + e); }

  // 5) Mostra o resultado
  var aba = SpreadsheetApp.openById(PLANILHA).getSheets().filter(function (s) {
    var u = s.getFormUrl(); return u && u.indexOf(copia.getId()) > -1;
  }).map(function (s) { return s.getName(); });
  Logger.log('PRONTO. Link para os clientes: ' + novo.getPublishedUrl());
  Logger.log('Link para editar: ' + novo.getEditUrl());
  Logger.log('Aba da planilha que recebe as respostas: ' + aba.join(', '));
}
