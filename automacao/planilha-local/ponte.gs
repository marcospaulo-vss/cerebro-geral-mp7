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
    // Drive: cria um Google Doc a partir de HTML enviado pelo terminal (documentos de revisão grandes, com imagens por link)
    if (p.op === 'doc_html') {
      var b = 'pontedoc', meta = { name: p.nome, mimeType: 'application/vnd.google-apps.document', parents: [p.pasta] };
      if (p.substituir) { var ex = DriveApp.getFolderById(p.pasta).getFilesByName(p.nome); while (ex.hasNext()) ex.next().setTrashed(true); }
      var corpo = '--' + b + '\r\nContent-Type: application/json; charset=UTF-8\r\n\r\n' + JSON.stringify(meta) + '\r\n--' + b + '\r\nContent-Type: text/html; charset=UTF-8\r\n\r\n' + p.html + '\r\n--' + b + '--';
      var resp = UrlFetchApp.fetch('https://www.googleapis.com/upload/drive/v3/files?uploadType=multipart&fields=id,webViewLink', { method: 'post', contentType: 'multipart/related; boundary=' + b,
        payload: Utilities.newBlob(corpo).getBytes(), headers: { Authorization: 'Bearer ' + ScriptApp.getOAuthToken() }, muteHttpExceptions: true });
      if (resp.getResponseCode() >= 300) return saida({ ok: false, erro: resp.getContentText().slice(0, 500) });
      return saida({ ok: true, r: JSON.parse(resp.getContentText()) });
    }
    if (p.op === 'doc_trocar') { var corpoDoc = DocumentApp.openById(p.id).getBody(), n = corpoDoc.getText().split(p.de).length - 1; if (n) corpoDoc.replaceText(p.de.replace(/[.*+?^${}()|[\]\\]/g, '\\$&'), p.para); return saida({ ok: true, r: n }); }
    var ss = SpreadsheetApp.openById(p.id);
    if (p.op === 'abas') r = ss.getSheets().map(function (s) { return { nome: s.getName(), linhas: s.getLastRow(), colunas: s.getLastColumn() }; });
    else if (p.op === 'ler') r = ss.getRange(p.intervalo).getDisplayValues();
    else if (p.op === 'formulas') r = ss.getRange(p.intervalo).getFormulas();
    else if (p.op === 'gravar') { ss.getRange(p.intervalo).setValues(p.valores); r = p.valores.length; }
    else if (p.op === 'anexar') { var s = ss.getSheetByName(p.aba); p.valores.forEach(function (v) { s.appendRow(v); }); r = s.getLastRow(); }
    else if (p.op === 'limpar') { ss.getRange(p.intervalo).clearContent(); r = true; }
    // Visual: zera o formato da aba e aplica faixas (cor, negrito, mesclar), alturas, larguras e congelar
    else if (p.op === 'formatar') {
      var s = ss.getSheetByName(p.aba);
      if (p.zerar) { s.getRange(p.zerar).clearFormat().clearDataValidations(); s.getRange(p.zerar).breakApart(); }
      (p.regras || []).forEach(function (f) {
        var g = s.getRange(f.r);
        if (f.mesclar) g.merge();
        if (f.fundo) g.setBackground(f.fundo);
        if (f.cor) g.setFontColor(f.cor);
        if (f.negrito != null) g.setFontWeight(f.negrito ? 'bold' : 'normal');
        if (f.tam) g.setFontSize(f.tam);
        if (f.quebra) g.setWrap(true);
        if (f.v) g.setVerticalAlignment(f.v);
        if (f.h) g.setHorizontalAlignment(f.h);
        if (f.borda) g.setBorder(true, true, true, true, true, true, f.borda, SpreadsheetApp.BorderStyle.SOLID);
      });
      (p.alturas || []).forEach(function (a) { s.setRowHeights(a[0], a[1], a[2]); });
      (p.larguras || []).forEach(function (a) { s.setColumnWidth(a[0], a[1]); });
      if (p.congelar != null) s.setFrozenRows(p.congelar);
      r = true;
    }
    // Acesso total pela API REST do Sheets com o token do próprio script (não precisa ligar serviço avançado):
    // qualquer pedido do batchUpdate (formatos, validação, linhas, abas, mesclar, filtros, proteção, gráficos)
    else if (p.op === 'lote') r = api('post', p.id + ':batchUpdate', { requests: p.requests });
    else if (p.op === 'meta') r = api('get', p.id + '?fields=' + encodeURIComponent(p.campos || 'sheets(properties,merges,conditionalFormats,protectedRanges)'));
    else if (p.op === 'valores') r = api('post', p.id + '/values:batchUpdate', { valueInputOption: 'USER_ENTERED', data: p.dados });
    // Copia uma aba inteira (valores, fórmulas e formatação) de outra planilha para esta, com o nome pedido
    else if (p.op === 'copiar_aba') {
      var orig = SpreadsheetApp.openById(p.origem).getSheetByName(p.aba), nova = orig.copyTo(ss);
      if (ss.getSheetByName(p.nome)) ss.deleteSheet(ss.getSheetByName(p.nome));
      nova.setName(p.nome); r = nova.getSheetId();
    }
    else if (p.op === 'renomear_aba') { ss.getSheetByName(p.aba).setName(p.nome); r = true; }
    else return saida({ ok: false, erro: 'op desconhecida: ' + p.op });
    SpreadsheetApp.flush();
    return saida({ ok: true, r: r });
  } catch (err) {
    return saida({ ok: false, erro: String(err) });
  }
}

function api(metodo, caminho, corpo) {
  var o = { method: metodo, headers: { Authorization: 'Bearer ' + ScriptApp.getOAuthToken() }, muteHttpExceptions: true };
  if (corpo) { o.contentType = 'application/json'; o.payload = JSON.stringify(corpo); }
  var resp = UrlFetchApp.fetch('https://sheets.googleapis.com/v4/spreadsheets/' + caminho, o);
  if (resp.getResponseCode() >= 300) throw new Error(resp.getContentText().slice(0, 800));
  return JSON.parse(resp.getContentText());
}

function saida(o) {
  return ContentService.createTextOutput(JSON.stringify(o)).setMimeType(ContentService.MimeType.JSON);
}
