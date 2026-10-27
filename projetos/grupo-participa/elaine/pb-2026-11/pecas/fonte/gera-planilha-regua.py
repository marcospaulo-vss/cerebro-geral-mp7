"""Planilha da régua de mensageria do PB (aquecimento + CPLs 1 a 3) para revisão e métricas, com link para o doc de cada copy no Drive.
Abas: LEIA-ME, RÉGUA, API, E-MAIL, GRUPO, MÉTRICAS, CUSTO. Sobe no Drive convertida em Google Sheets.
Uso: <venv>/python gera-planilha-regua.py <manifesto.json> <drive-ids.tsv> <saida.xlsx>"""
import json, sys
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment
from openpyxl.worksheet.datavalidation import DataValidation
man, ids_tsv, saida = sys.argv[1:]
pecas = json.load(open(man))
ids = dict(l.rstrip('\n').split('\t') for l in open(ids_tsv) if l.strip())
DOC = 'https://docs.google.com/document/d/{}/edit'
PASTA = 'https://drive.google.com/drive/folders/1DPebTeX9vv-r41c5QlKu4w4a22axzj7X'

# aquecimento: hora, status e público vêm do controle do projeto (26/10)
AQ = {'AQ-LIVE1-A1': ('12h13', 'enviado', 'fora MQL 998 · fora GERAL 2.400', 'pb_2026_11_aq_agenda', 'grupo de cada público'),
      'AQ-LIVE1-A-LIVE': ('12h13', 'enviado', 'no grupo 6.362', 'pb_2026_11_aq_live', 'Live 1'),
      'AQ-LIVE1-E1': ('12h14', 'enviado', 'listas 667, 668, 669', 'AC 3688, 3689, 3690', 'grupo ou Live 1'),
      'AQ-LIVE1-E2': ('18h30', 'agendado', 'listas 667, 668, 669', 'AC 3693', 'Live 1'),
      'AQ-LIVE1-E3': ('19h30', 'agendado', 'listas 667, 668, 669', 'AC 3694', 'Live 1'),
      'AQ-LIVE2-A2': ('9h30', 'para revisão', 'toda a base', 'pb_2026_11_aq_live', 'Live 2'),
      'AQ-LIVE3-A3': ('9h30', 'para revisão', 'toda a base (opcional)', 'pb_2026_11_aq_live', 'Live 3'),
      'AQ-LIVE4-A4': ('9h30', 'para revisão', 'toda a base', 'pb_2026_11_aq_live', 'Live 4'),
      'AQ-G-SEMANA': ('a definir', 'para revisão', 'todos os grupos', '', ''),
      'AQ-G-DESCRICAO': ('—', 'para revisão', 'todos os grupos', '', '')}
for p in pecas:
    p['status'] = 'para revisão'
    if p['codigo'] in AQ:
        p['hora'], p['status'], p['publico'], p['template'], p['botao'] = AQ[p['codigo']]
    elif p['fase'] == 'Aquecimento':
        p['publico'] = 'listas 667, 668, 669'
    p['dia'] = p['data']
    p['peca'] = p['titulo'].split(' · ', 1)[1].replace('`', '') if p['fase'] == 'Aquecimento' else p['peca']

H = Font(bold=True, color='FFFFFF'); HF = PatternFill('solid', fgColor='1D1D1B'); WR = Alignment(wrap_text=True, vertical='top')
def aba(ws, cab, larg):
    ws.append(cab)
    for i, c in enumerate(ws[1]): c.font, c.fill = H, HF; ws.column_dimensions[c.column_letter].width = larg[i]
    ws.freeze_panes = 'A2'
def link(cod): return f'=HYPERLINK("{DOC.format(ids[cod])}","abrir")' if cod in ids else ''

wb = Workbook()
leia = wb.active; leia.title = 'LEIA-ME'
for l in [['PB 2026-11 · Régua de mensageria · aquecimento e CPLs 1, 2 e 3'], ['Atualizado em 26/10/2026 · Marcos Paulo'], [],
          ['Pasta no Drive', f'=HYPERLINK("{PASTA}","abrir a pasta")'],
          ['Organização', '01 Aquecimento · 02 CPL 1 (09/11) · 03 CPL 2 (10/11) · 04 CPL 3 (11/11, abre o carrinho). Dentro de cada uma: API, E-mail, Grupo. Um documento por copy.'],
          ['Como revisar', 'Abra o documento pelo link da aba RÉGUA, comente no próprio doc e mude a coluna Status: para revisão → ajustar → aprovado. Só sobe para Infobip, AC ou Sendflow o que estiver aprovado.'],
          ['Código', 'CPLn-API-0x (API Infobip 2976) · CPLn-EMAIL-0x (AC, remetente Elaine Montenegro) · CPLn-GRUPO-0x (Sendflow) · AQ-... (aquecimento)'],
          ['Regra de público', 'No grupo recebe o link da aula. Fora do grupo recebe o link do grupo do seu público (MQL ou GERAL) no primeiro toque do dia; a partir das 14h, todos recebem o link da aula.'],
          ['Regras', 'API só Utilidade, com imagem, Sair em todo envio, teste no 1203 de 15 a 10 min antes e ok do Marcos Paulo. Oferta (carrinho) só por e-mail e grupo. Lista refeita a cada envio (tira quem pediu para sair).'],
          ['Métricas', 'Abas API e E-MAIL: preencher enviados, entregues, lidos, cliques e falhas por bulkId ou campanha. A aba MÉTRICAS soma por dia sozinha. Próximo passo: puxar da Infobip pelo n8n (IMPORTDATA).'],
          ['Em aberto', '[LINK_CPL1], [LINK_CPL2], [LINK_CPL3] (transmissão), [LINK_CHECKOUT], valor da Sessão de Viabilidade no dia 11/11, bônus dos 50 primeiros, título exato do CPL 2, artes do dia, vídeo do dia.']]:
    leia.append(l)
leia['A1'].font = Font(bold=True, size=14); leia.column_dimensions['A'].width = 18; leia.column_dimensions['B'].width = 120
for r in leia.iter_rows(min_row=4):
    r[0].font = Font(bold=True)
    for c in r: c.alignment = WR

ST = '"para revisão,ajustar,aprovado,agendado,enviado,cancelado"'
rg = wb.create_sheet('RÉGUA')
aba(rg, ['Fase', 'Data', 'Hora', 'Canal', 'Código', 'Peça', 'Público', 'Template / campanha', 'Botão / link', 'Arte', 'Documento', 'Status', 'Revisor', 'Comentário'],
    [12, 8, 9, 9, 17, 38, 34, 26, 30, 24, 10, 13, 14, 40])
ordem = {'API': 0, 'E-mail': 1, 'Grupo': 2}
def minutos(h):
    m = __import__('re').match(r'(\d{1,2})h(\d{2})?', h)
    return int(m.group(1)) * 60 + int(m.group(2) or 0) if m else -1
lin = sorted(pecas, key=lambda p: (p['data'][3:] + p['data'][:2], minutos(p['hora']), ordem[p['canal']]))
for p in lin:
    rg.append([p['fase'], p['data'], p['hora'], p['canal'], p['codigo'], p['peca'], p['publico'], p['template'], p['botao'], p['arte'], link(p['codigo']), p['status'], '', ''])
dv = DataValidation(type='list', formula1=ST, allow_blank=True); rg.add_data_validation(dv); dv.add(f'L2:L{rg.max_row}')

api = wb.create_sheet('API')
aba(api, ['Data', 'Hora', 'Código', 'Template', 'Público', 'bulkId', 'Status', 'Enviados', 'Entregues', 'Lidos', 'Cliques', 'Falhas', 'Custo por envio', 'Custo', '% entrega', '% leitura', '% clique', 'Documento'],
    [8, 8, 17, 26, 34, 32, 12, 10, 10, 10, 10, 10, 10, 11, 10, 10, 10, 10])
reais = {'AQ-LIVE1-A1': (3398,), 'AQ-LIVE1-A-LIVE': (6362,)}
for p in lin:
    if p['canal'] != 'API': continue
    r = api.max_row + 1
    bulk = 'pb-2026-11-' + p['codigo'].lower()
    if p['codigo'] == 'AQ-LIVE1-A1': bulk = 'pb-2026-11-aq-2610-fora-mql · fora-geral'
    if p['codigo'] == 'AQ-LIVE1-A-LIVE': bulk = 'pb-2026-11-aq-2610-no-grupo'
    env = reais.get(p['codigo'], ('',))[0]
    api.append([p['data'], p['hora'], p['codigo'], p['template'], p['publico'], bulk, p['status'], env, '', '', '', '', 0.07,
                f'=IF(H{r}="","",H{r}*M{r})', f'=IF(OR(H{r}="",I{r}=""),"",I{r}/H{r})', f'=IF(OR(I{r}="",J{r}=""),"",J{r}/I{r})',
                f'=IF(OR(I{r}="",K{r}=""),"",K{r}/I{r})', link(p['codigo'])])
    for c in 'OPQ': api[f'{c}{r}'].number_format = '0.0%'
    api[f'M{r}'].number_format = api[f'N{r}'].number_format = '"R$" #,##0.00'
dv2 = DataValidation(type='list', formula1=ST, allow_blank=True); api.add_data_validation(dv2); dv2.add(f'G2:G{api.max_row}')

em = wb.create_sheet('E-MAIL')
aba(em, ['Data', 'Hora', 'Código', 'Campanha AC', 'Listas', 'Status', 'Enviados', 'Aberturas', 'Cliques', 'Descadastros', '% abertura', '% clique', 'Documento'],
    [8, 8, 17, 22, 34, 12, 10, 10, 10, 12, 11, 10, 10])
for p in lin:
    if p['canal'] != 'E-mail': continue
    r = em.max_row + 1
    em.append([p['data'], p['hora'], p['codigo'], p['template'], p['publico'], p['status'], '', '', '', '',
               f'=IF(OR(G{r}="",H{r}=""),"",H{r}/G{r})', f'=IF(OR(G{r}="",I{r}=""),"",I{r}/G{r})', link(p['codigo'])])
    for c in 'KL': em[f'{c}{r}'].number_format = '0.0%'
dv3 = DataValidation(type='list', formula1=ST, allow_blank=True); em.add_data_validation(dv3); dv3.add(f'F2:F{em.max_row}')

gr = wb.create_sheet('GRUPO')
aba(gr, ['Data', 'Hora', 'Código', 'Peça', 'Grupos', 'Status', 'Postado às', 'Cliques no link', 'Observação', 'Documento'],
    [8, 9, 17, 38, 34, 12, 11, 13, 40, 10])
for p in lin:
    if p['canal'] != 'Grupo': continue
    gr.append([p['data'], p['hora'], p['codigo'], p['peca'], p['publico'], p['status'], '', '', '', link(p['codigo'])])
dv4 = DataValidation(type='list', formula1=ST, allow_blank=True); gr.add_data_validation(dv4); dv4.add(f'F2:F{gr.max_row}')

me = wb.create_sheet('MÉTRICAS')
aba(me, ['Data', 'Dia', 'Envios API', 'Lidos API', '% leitura API', 'Cliques API', 'Custo API', 'E-mails enviados', 'Aberturas', '% abertura', 'Cliques e-mail', 'Pico ao vivo (YouTube)', 'Observação'],
    [8, 26, 11, 10, 12, 11, 12, 15, 10, 11, 13, 20, 40])
DIAS = [('26/10', 'Live 1'), ('28/10', 'Live 2'), ('02/11', 'Live 3'), ('04/11', 'Live 4'), ('09/11', 'CPL 1'), ('10/11', 'CPL 2'), ('11/11', 'CPL 3 · carrinho')]
for d, nome in DIAS:
    r = me.max_row + 1
    me.append([d, nome, f"=SUMIF(API!A:A,A{r},API!H:H)", f"=SUMIF(API!A:A,A{r},API!J:J)", f'=IF(C{r}=0,"",D{r}/C{r})',
               f"=SUMIF(API!A:A,A{r},API!K:K)", f"=SUMIF(API!A:A,A{r},API!N:N)", f"=SUMIF('E-MAIL'!A:A,A{r},'E-MAIL'!G:G)",
               f"=SUMIF('E-MAIL'!A:A,A{r},'E-MAIL'!H:H)", f'=IF(H{r}=0,"",I{r}/H{r})', f"=SUMIF('E-MAIL'!A:A,A{r},'E-MAIL'!I:I)", '', ''])
    me[f'E{r}'].number_format = me[f'J{r}'].number_format = '0.0%'; me[f'G{r}'].number_format = '"R$" #,##0.00'
r = me.max_row + 1
me.append(['Total', ''] + [f'=SUM({c}2:{c}{r - 1})' if c in 'CDFGHIK' else '' for c in 'CDEFGHIJKLM'])
me[f'G{r}'].number_format = '"R$" #,##0.00'
for c in me[r]: c.font = Font(bold=True)

cu = wb.create_sheet('CUSTO')
cu.append(['Parâmetro', 'Valor']); cu.append(['Base de leads (média de captação)', 15000]); cu.append(['Telefones válidos para API', 0.9])
cu.append(['Custo Utilidade por envio', 0.07]); cu.append(['Custo Marketing por envio', 0.35]); cu.append([])
for c in cu[1]: c.font, c.fill = H, HF
cu['B3'].number_format = '0%'; cu['B4'].number_format = cu['B5'].number_format = '"R$" #,##0.00'
cu.append(['Dia', 'Toques de API por pessoa', 'Envios previstos', 'Custo previsto (Utilidade)'])
for c in cu[7]: c.font, c.fill = H, HF
for d, nome, t in [('26/10 · Live 1', '', 1), ('28/10 · Live 2', '', 1), ('02/11 · Live 3 (opcional)', '', 1), ('04/11 · Live 4', '', 1),
                   ('09/11 · CPL 1', '', 5), ('10/11 · CPL 2', '', 5), ('11/11 · CPL 3', '', 5)]:
    r = cu.max_row + 1
    cu.append([d, t, f'=B{r}*$B$2*$B$3', f'=C{r}*$B$4']); cu[f'D{r}'].number_format = '"R$" #,##0.00'; cu[f'C{r}'].number_format = '#,##0'
r = cu.max_row + 1
cu.append(['Total', f'=SUM(B8:B{r - 1})', f'=SUM(C8:C{r - 1})', f'=SUM(D8:D{r - 1})'])
cu[f'D{r}'].number_format = '"R$" #,##0.00'; cu[f'C{r}'].number_format = '#,##0'
for c in cu[r]: c.font = Font(bold=True)
cu.append([]); cu.append(['Orçamento: o que o Arthur aprovar (o teto de R$ 2.500 a R$ 3.000 é só dos ATMs). Mude os toques por dia na coluna B para ver as versões (máxima: 5 por CPL; econômica: 2 por CPL, falta 1 hora e ao vivo só por grupo e e-mail).'])
for col, w in zip('ABCD', [36, 24, 18, 26]): cu.column_dimensions[col].width = w

wb.save(saida)
print('ok', {ws.title: ws.max_row - 1 for ws in wb})
