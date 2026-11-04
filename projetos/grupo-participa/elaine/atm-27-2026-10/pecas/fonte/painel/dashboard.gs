// Aba DASHBOARD da planilha de mensageria do ATM 2 da Dra. Elaine.
// Uso: Extensões > Apps Script, colar este arquivo, salvar e rodar `instalar` uma vez (autorizar).
// Depois ele se atualiza sozinho a cada 30 min, lendo os CSVs do n8n (API Infobip 2976 e e-mail AC).
// Só mexe na aba DASHBOARD; as outras abas ficam como estão.

const URL_API = 'https://n8n.grupoparticipa.app.br/webhook/sem-atm-27-painel-ac666744d5db';
const URL_EMAIL = 'https://n8n.grupoparticipa.app.br/webhook/sem-atm-27-email-c4f7020f9ffc';
const ABA = 'DASHBOARD';
const CUSTO = 0.05;
const COR = { escuro: '#1F2937', laranja: '#E8730C', cinza: '#6B7280', texto: '#111827', cartao: '#F9FAFB',
              borda: '#E5E7EB', cab: '#F3F4F6', zebra: '#FAFAFA' };
const INT = '#,##0', PCT = '0.0%', BRL = '"R$ "#,##0.00';

function instalar() {
  ScriptApp.getProjectTriggers().filter(t => t.getHandlerFunction() === 'atualizar').forEach(t => ScriptApp.deleteTrigger(t));
  ScriptApp.newTrigger('atualizar').timeBased().everyMinutes(30).create();
  atualizar();
}

function csv(url) {
  const txt = UrlFetchApp.fetch(url, { muteHttpExceptions: true }).getContentText('UTF-8');
  return Utilities.parseCsv(txt);
}
const n = v => Number(String(v || '0').replace(',', '.')) || 0;
const taxa = (a, b) => (b ? a / b : 0);

function lerDados() {
  const api = csv(URL_API), email = csv(URL_EMAIL);
  const disparos = [], auto = { conf: [0, 0, 0, 0], sessao: [0, 0, 0, 0] }, cliques = {};
  let atualizadoApi = '', bloco = 'disparos';
  api.slice(1).forEach(r => {
    if (!r[0]) return;
    if (r[0] === 'cliques no onboarding') { bloco = 'cliques'; return; }
    if (bloco === 'cliques') { cliques[r[0]] = n(r[1]); return; }
    if (r[8] && r[8] > atualizadoApi) atualizadoApi = r[8];
    const nums = [n(r[2]), n(r[3]), n(r[4]), n(r[5])];
    const soma = alvo => alvo.forEach((_, i) => (alvo[i] += nums[i]));
    if (r[0].includes('teste')) return;
    if (r[0].startsWith('sem-atm-27-onboarding')) soma(auto.conf);
    else if (r[0].startsWith('avulso/onboarding')) soma(auto.sessao);
    else if (r[0].startsWith('sem-atm-27-')) disparos.push([r[0].replace('sem-atm-27-', '').toUpperCase(), r[1], ...nums]);
  });
  disparos.sort((a, b) => String(a[1]).localeCompare(String(b[1])));
  const pecas = []; let total = null, inscritos = 0, atualizadoEmail = '';
  email.slice(1).forEach(r => {
    if (!r[0]) return;
    if (r[0] === 'TOTAL') total = r;
    else if (r[0] === 'inscritos (lista 640)') inscritos = n(r[1]);
    else if (r[0] === 'atualizado') atualizadoEmail = r[1];
    else pecas.push([r[0], r[1], n(r[2]), n(r[3]), n(r[4]), n(r[6]), n(r[8]), n(r[9])]);
  });
  return { disparos, auto, cliques, pecas, total, inscritos, atualizadoApi, atualizadoEmail };
}

function atualizar() {
  const d = lerDados();
  const ss = SpreadsheetApp.getActiveSpreadsheet();
  let sh = ss.getSheetByName(ABA);
  if (!sh) sh = ss.insertSheet(ABA, 0);
  sh.getCharts().forEach(c => sh.removeChart(c));
  sh.clear(); sh.clearConditionalFormatRules();
  sh.getRange('A:Z').breakApart();
  sh.setHiddenGridlines(true);
  sh.setColumnWidth(1, 16);
  sh.setColumnWidths(2, 11, 118);
  sh.setColumnWidth(2, 210);

  // cabeçalho
  sh.getRange('B2:L2').merge().setValue('ATM 2 · Dra. Elaine · live 27/10 às 19h30')
    .setBackground(COR.escuro).setFontColor('#FFFFFF').setFontSize(18).setFontWeight('bold')
    .setVerticalAlignment('middle').setHorizontalAlignment('left');
  sh.setRowHeight(2, 44);
  sh.getRange('B3:L3').merge()
    .setValue(`Atualizado em · API ${d.atualizadoApi || '—'} · E-mail ${d.atualizadoEmail || '—'} · atualiza sozinho a cada 30 min`)
    .setFontColor(COR.cinza).setFontSize(10);

  // totais
  const api = d.disparos.reduce((s, r) => [s[0] + r[2], s[1] + r[3], s[2] + r[4], s[3] + r[5]], [0, 0, 0, 0]);
  const a = d.auto.conf, ses = d.auto.sessao;
  const emEnv = d.total ? n(d.total[3]) : 0, emAb = d.total ? n(d.total[4]) : 0, emCl = d.total ? n(d.total[6]) : 0;
  const cartoes = [
    ['API enviados', api[0], INT, 'disparos em massa'],
    ['API entregues', api[1], INT, ''],
    ['Taxa de entrega', taxa(api[1], api[0]), PCT, 'entregues ÷ enviados'],
    ['Falhas', api[3], INT, `${(taxa(api[3], api[0]) * 100).toFixed(1).replace('.', ',')}% dos envios`],
    ['Custo API', (api[0] + a[0] + ses[0]) * CUSTO, BRL, 'R$ 0,05 por envio'],
    ['Automação enviadas', a[0], INT, 'confirmação de inscrição'],
    ['Automação entrega', taxa(a[1], a[0]), PCT, 'n8n · insc_u1'],
    ['Entrar no grupo', d.cliques['QUERO_GRUPO'] || 0, INT, 'cliques no botão'],
    ['E-mails enviados', emEnv, INT, `${d.pecas.length} peças`],
    ['Abertura e-mail', taxa(emAb, emEnv), PCT, `clique ${(taxa(emCl, emEnv) * 100).toFixed(2).replace('.', ',')}%`],
    ['Inscritos', d.inscritos, INT, 'lista 640 do AC'],
  ];
  cartoes.forEach((c, i) => {
    const col = 2 + i;
    sh.getRange(5, col, 3, 1).setBackground(COR.cartao).setBorder(true, true, true, true, false, false, COR.borda, null);
    sh.getRange(5, col).setValue(c[0]).setFontColor(COR.cinza).setFontSize(9).setFontWeight('bold');
    sh.getRange(6, col).setValue(c[1]).setNumberFormat(c[2]).setFontSize(20).setFontWeight('bold')
      .setFontColor(c[2] === PCT ? COR.laranja : COR.texto);
    sh.getRange(7, col).setValue(c[3]).setFontColor(COR.cinza).setFontSize(9);
  });
  sh.setRowHeight(6, 38);

  // tabela de API
  let lin = 10;
  const titulo = (l, t) => sh.getRange(l, 2).setValue(t).setFontSize(13).setFontWeight('bold').setFontColor(COR.texto);
  const cabecalho = (l, cols) => sh.getRange(l, 2, 1, cols.length).setValues([cols])
    .setBackground(COR.cab).setFontWeight('bold').setFontColor(COR.texto);
  const barra = (l, col, max) => sh.getRange(l, col)
    .setFormula(`=SPARKLINE(${sh.getRange(l, col - 1).getA1Notation()},{"charttype","bar";"max",${max};"color1","${COR.laranja}"})`);
  titulo(lin, 'API · disparos em massa (Infobip 2976)');
  cabecalho(lin + 1, ['Disparo', 'Primeiro envio', 'Enviados', 'Entregues', 'Pendentes', 'Falhas', 'Taxa de entrega', 'Barra', 'Custo (R$)']);
  const apiIni = lin + 2;
  const linhaApi = (l, r) => {
    sh.getRange(l, 2, 1, 6).setValues([r.slice(0, 6)]);
    sh.getRange(l, 8).setValue(taxa(r[3], r[2]));
    barra(l, 9, 1);
    sh.getRange(l, 10).setValue(r[2] * CUSTO);
  };
  d.disparos.forEach((r, i) => linhaApi(apiIni + i, r));
  const apiFim = apiIni + Math.max(d.disparos.length, 1) - 1;
  if (!d.disparos.length) sh.getRange(apiIni, 2).setValue('aguardando dados');
  const totApi = apiFim + 1;
  sh.getRange(totApi, 2, 1, 6).setValues([['Total', '', ...api]]);
  sh.getRange(totApi, 8).setValue(taxa(api[1], api[0])); barra(totApi, 9, 1);
  sh.getRange(totApi, 10).setValue(api[0] * CUSTO);
  sh.getRange(totApi, 2, 1, 9).setFontWeight('bold').setBorder(true, null, null, null, null, null, COR.borda, null);
  formatar(sh, apiIni, totApi, { 4: INT, 5: INT, 6: INT, 7: INT, 8: PCT, 10: BRL });

  // automação n8n
  lin = totApi + 3;
  titulo(lin, 'Automação do n8n (mesmo número 2976)');
  cabecalho(lin + 1, ['Fluxo', '', 'Enviadas', 'Entregues', 'Pendentes', 'Falhas', 'Taxa de entrega', 'Barra', 'Custo (R$)']);
  linhaApi(lin + 2, ['Confirmação de inscrição (insc_u1)', '', ...a]);
  linhaApi(lin + 3, ['Respostas do onboarding (sessão)', '', ...ses]);
  sh.getRange(lin + 4, 2).setValue('As respostas de sessão podem incluir mensagens do PB, que usa o mesmo número. Cliques: '
    + Object.entries(d.cliques).map(([k, v]) => `${k === 'QUERO_GRUPO' ? 'Entrar no grupo' : k} ${v}`).join(' · '))
    .setFontColor(COR.cinza).setFontSize(9);
  formatar(sh, lin + 2, lin + 3, { 4: INT, 5: INT, 6: INT, 7: INT, 8: PCT, 10: BRL });

  // e-mail por peça
  lin = lin + 7;
  titulo(lin, 'E-mail por peça (ActiveCampaign)');
  cabecalho(lin + 1, ['Peça', 'Primeiro envio', 'Lotes', 'Enviados', 'Aberturas únicas', 'Taxa de abertura', 'Barra', 'Cliques únicos', 'Taxa de clique', 'Descadastros', 'Bounces']);
  const emIni = lin + 2;
  d.pecas.forEach((r, i) => {
    const l = emIni + i;
    sh.getRange(l, 2, 1, 5).setValues([r.slice(0, 5)]);
    sh.getRange(l, 7).setValue(taxa(r[4], r[3])); barra(l, 8, 0.1);
    sh.getRange(l, 9, 1, 4).setValues([[r[5], taxa(r[5], r[3]), r[6], r[7]]]);
  });
  const emFim = emIni + Math.max(d.pecas.length, 1) - 1;
  if (!d.pecas.length) sh.getRange(emIni, 2).setValue('aguardando dados');
  if (d.total) {
    const t = emFim + 1;
    sh.getRange(t, 2, 1, 5).setValues([['Total', '', n(d.total[2]), emEnv, emAb]]);
    sh.getRange(t, 7).setValue(taxa(emAb, emEnv)); barra(t, 8, 0.1);
    sh.getRange(t, 9, 1, 4).setValues([[emCl, taxa(emCl, emEnv), n(d.total[8]), n(d.total[9])]]);
    sh.getRange(t, 2, 1, 11).setFontWeight('bold').setBorder(true, null, null, null, null, null, COR.borda, null);
    formatar(sh, emIni, t, { 4: INT, 5: INT, 6: INT, 7: PCT, 9: INT, 10: '0.00%', 11: INT, 12: INT });
  }

  // gráficos
  if (d.disparos.length) sh.insertChart(sh.newChart().asColumnChart()
    .addRange(sh.getRange(apiIni, 2, d.disparos.length, 1)).addRange(sh.getRange(apiIni, 5, d.disparos.length, 1))
    .setOption('title', 'Entregues por disparo').setOption('colors', [COR.laranja]).setOption('legend', { position: 'none' })
    .setOption('width', 520).setOption('height', 280).setPosition(5, 14, 0, 0).build());
  if (d.pecas.length) sh.insertChart(sh.newChart().asBarChart()
    .addRange(sh.getRange(emIni, 2, d.pecas.length, 1)).addRange(sh.getRange(emIni, 7, d.pecas.length, 1))
    .setOption('title', 'Abertura por peça').setOption('colors', [COR.laranja]).setOption('legend', { position: 'none' })
    .setOption('hAxis', { format: '0.0%' }).setOption('width', 520).setOption('height', 280).setPosition(21, 14, 0, 0).build());

  sh.setFrozenRows(3);
  sh.getRange('B:L').setFontFamily('Arial');
}

function formatar(sh, ini, fim, formatos) {
  Object.entries(formatos).forEach(([col, f]) => sh.getRange(ini, Number(col), fim - ini + 1, 1).setNumberFormat(f));
  for (let l = ini; l <= fim; l++) if ((l - ini) % 2) sh.getRange(l, 2, 1, 11).setBackground(COR.zebra);
}
