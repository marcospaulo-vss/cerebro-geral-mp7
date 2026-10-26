// Ponte local para o Google Sheets: recebe pedidos do terminal (planilha.py) e lê ou grava
// em qualquer planilha que a conta dona do script pode editar. A chave fica só nesta cópia
// colada no Apps Script e em ~/.config/planilha/ponte no Mac, nunca no repositório.
var CHAVE = '__CHAVE__';

function doPost(e) {
  var p = JSON.parse(e.postData.contents);
  if (p.chave !== CHAVE) return saida({ ok: false, erro: 'chave' });
  try {
    var r;
    // Drive: criar pasta e subir arquivo a partir de um link (artes, PDFs), sem passar pelo chat
    if (p.op === 'pasta') { var pai = DriveApp.getFolderById(p.pai), it = pai.getFoldersByName(p.nome); r = (it.hasNext() ? it.next() : pai.createFolder(p.nome)).getId(); return saida({ ok: true, r: r }); }
    if (p.op === 'subir_url') { var dest = DriveApp.getFolderById(p.pasta), ex = dest.getFilesByName(p.nome); if (ex.hasNext()) return saida({ ok: true, r: ex.next().getId(), ja: true }); var b = UrlFetchApp.fetch(p.url).getBlob().setName(p.nome); return saida({ ok: true, r: dest.createFile(b).getId() }); }
    var ss = SpreadsheetApp.openById(p.id);
    if (p.op === 'abas') r = ss.getSheets().map(function (s) { return { nome: s.getName(), linhas: s.getLastRow(), colunas: s.getLastColumn() }; });
    else if (p.op === 'ler') r = ss.getRange(p.intervalo).getDisplayValues();
    else if (p.op === 'formulas') r = ss.getRange(p.intervalo).getFormulas();
    else if (p.op === 'gravar') { ss.getRange(p.intervalo).setValues(p.valores); r = p.valores.length; }
    else if (p.op === 'anexar') { var s = ss.getSheetByName(p.aba); p.valores.forEach(function (v) { s.appendRow(v); }); r = s.getLastRow(); }
    else if (p.op === 'limpar') { ss.getRange(p.intervalo).clearContent(); r = true; }
    else return saida({ ok: false, erro: 'op desconhecida: ' + p.op });
    SpreadsheetApp.flush();
    return saida({ ok: true, r: r });
  } catch (err) {
    return saida({ ok: false, erro: String(err) });
  }
}

function saida(o) {
  return ContentService.createTextOutput(JSON.stringify(o)).setMimeType(ContentService.MimeType.JSON);
}
