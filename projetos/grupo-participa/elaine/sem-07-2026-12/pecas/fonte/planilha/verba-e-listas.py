#!/usr/bin/env python3
# Abas VERBA e LISTAS, colunas T a V da API e do E-MAIL, preços e verba no CONFIG. Verba e régua: tarefa 17tya50ymxy do ClickUp (Arthur, 24/11).
# Uso, da raiz: python3 -I <este arquivo> [link da pasta LISTAS no Drive]
import json, subprocess, sys
M = '1iUl1EgFvVJnixnumHY-LAuVMpIw14AAPuywtOnFkVYE'; PASTA = sys.argv[1] if len(sys.argv) > 1 else ''
def pl(op, *a):
    r = subprocess.run(['python3', '-I', 'automacao/planilha-local/planilha.py', op, M, *[x if isinstance(x, str) else json.dumps(x, ensure_ascii=False) for x in a]], capture_output=True, text=True)
    j = json.loads(r.stdout or '{"ok":false}'); print(op, a[0], 'ok' if j.get('ok') else r.stdout[:200]); return j.get('r')
pl('gravar', 'CONFIG!B21', [[5440]])
pl('gravar', 'CONFIG!A27:B29', [['PREÇO LIGAÇÃO ATENDIDA (R$)', '0,12'], ['PREÇO SMS (R$)', '0,07'], ['VERBA TOTAL', 6500]])
pl('formatar', 'CONFIG', {'regras': [{'r': 'A27:A29', 'negrito': True}, {'r': 'A27:B29', 'borda': '#D0D0D0'}]})
for n, rows in (('LIGAÇÃO', (7, 11, 15)), ('SMS', (7, 11, 15, 19, 23))):
    for i in rows: pl('gravar', f"'{n}'!S{i}", [[f'=IF({"L" if n == "LIGAÇÃO" else "I"}{i}="";"";{"L" if n == "LIGAÇÃO" else "I"}{i}*CONFIG!$B${27 if n == "LIGAÇÃO" else 28})']])
for n, secs in (('API', (6, 33, 41, 49, 58, 66)), ('E-MAIL', (6, 15, 23, 31, 40, 48))):
    v = pl('ler', f"'{n}'!A1:A75")
    for i, l in enumerate(v, 1):
        if l[0] == 'ETAPA':
            pl('gravar', f"'{n}'!T{i}:V{i}", [['TIPO DE FLUXO', 'CÓDIGO DA LISTA', 'LINK DA ARTE']]); pl('formatar', n, {'regras': [{'r': f'T{i}:V{i}', 'fundo': '#2F2F2F', 'cor': '#FFFFFF', 'negrito': True, 'tam': 9}]})
    pl('formatar', n, {'larguras': [[20, 150], [21, 130], [22, 160]]})
# VERBA
R = [['' for _ in range(10)] for _ in range(32)]
R[0][0] = '💰 VERBA · Seminário de Estruturação Patrimonial · Dra. Elaine Montenegro'
R[1][0] = 'Verba definida na reunião de 24/11 (tarefa do Arthur no ClickUp). Gasto e saldo são contas automáticas das abas de cada canal.'
R[3] = ['CANAL', 'VERBA (R$)', 'PREÇO (R$)', 'DISPAROS PREVISTOS', 'PESSOAS POR DISPARO', 'DISPAROS FEITOS', 'ENVIOS FEITOS', 'GASTO (R$)', 'SALDO (R$)', '% USADO']
pc = lambda i: f'=IF(B{i}=0;"";TEXT(H{i}/B{i};"0.0%"))'
R[4] = ['API', '=CONFIG!B21', '=CONFIG!B7', 40, '=ROUNDDOWN(B5/(C5*D5);0)', '=COUNTIF(API!H7:H71;"ENVIADO")', '=SUM(API!I7:I71)', '=SUM(API!S7:S71)+N(ONBOARDING!K5)', '=B5-H5', pc(5)]
R[5] = ['LIGAÇÃO', 612, '=CONFIG!B27', 3, '=ROUNDDOWN(B6/(C6*D6);0)', "=COUNTIF('LIGAÇÃO'!H7:H15;\"ENVIADO\")", "=SUM('LIGAÇÃO'!I7:I15)", "=SUM('LIGAÇÃO'!S7:S15)", '=B6-H6', pc(6)]
R[6] = ['SMS', 357, '=CONFIG!B28', 3, '=ROUNDDOWN(B7/(C7*D7);0)', '=COUNTIF(SMS!H7:H23;"ENVIADO")', '=SUM(SMS!I7:I23)', '=SUM(SMS!S7:S23)', '=B7-H7', pc(7)]
R[7] = ['RESERVA', '=CONFIG!B29-SUM(B5:B7)', '', '', '', '', '', '', '=B8', '']
R[8] = ['TOTAL', '=CONFIG!B29', '', '', '', '=SUM(F5:F7)', '=SUM(G5:G7)', '=SUM(H5:H7)', '=B9-H9', pc(9)]
R[10][0] = 'SIMULADOR · troque o número de pessoas na base'
R[11] = ['PESSOAS NA BASE', 1700, '', '', '', '', '', '', '', '']
R[12] = ['CANAL', 'CUSTO PREVISTO', 'VERBA', 'SOBRA OU FALTA', '', '', '', '', '', '']
for k, i in enumerate((5, 6, 7)): R[13 + k] = [f'=A{i}', f'=$B$12*C{i}*D{i}', f'=B{i}', f'=C{14+k}-B{14+k}'] + [''] * 6
R[16] = ['TOTAL', '=SUM(B14:B16)', '=SUM(C14:C16)', '=C17-B17'] + [''] * 6
R[18][0] = 'RÉGUA COMBINADA'
rg = [('Captação', 'Só por grupo. Sem API.'), ('Antes do Seminário', '24 APIs de recuperação e contagem regressiva, até 06/12 (seção PRÉ da aba API). Divisão proposta: 40 menos as 16 dos CPLs 1 a 3.'), ('CPL 1 · 07/12', '5 APIs, 1 ligação e 1 SMS'), ('CPL 2 · 08/12', '5 APIs, 1 ligação e 1 SMS'), ('CPL 3 · 09/12', '6 APIs, 1 ligação e 1 SMS'), ('Quinta 10/12', 'Tira-dúvidas no YouTube, no lugar do replay. Comunicação pelos grupos.'), ('Sexta 11/12', 'Tira-dúvidas talvez. Comunicação pelos grupos.')]
for k, (a, b) in enumerate(rg): R[19 + k][0] = a; R[19 + k][1] = b
pl('gravar', 'VERBA!A1:J32', R)
H = {'fundo': '#F07A1A', 'cor': '#FFFFFF', 'negrito': True}
regs = [{'r': 'A1:J1', 'mesclar': True, 'fundo': '#221F22', 'cor': '#FFFFFF', 'negrito': True, 'tam': 16, 'h': 'left'}, {'r': 'A2:J2', 'mesclar': True, 'fundo': '#221F22', 'cor': '#D9D9D9', 'tam': 9, 'h': 'left'}, {'r': 'A4:J4', **H}, {'r': 'A13:D13', **H}, {'r': 'A11:D11', 'mesclar': True, 'negrito': True, 'h': 'left'}, {'r': 'B12:B12', 'fundo': '#FFF2CC', 'negrito': True}, {'r': 'A19:J19', 'mesclar': True, **H, 'h': 'left'}, {'r': 'A5:A9', 'negrito': True, 'h': 'left'}, {'r': 'A14:A17', 'negrito': True, 'h': 'left'}, {'r': 'A9:J9', 'fundo': '#221F22', 'cor': '#FFFFFF', 'negrito': True}, {'r': 'A17:D17', 'fundo': '#221F22', 'cor': '#FFFFFF', 'negrito': True}, {'r': 'A4:J9', 'borda': '#D0D0D0'}, {'r': 'A12:D17', 'borda': '#D0D0D0'}, {'r': 'A20:A26', 'negrito': True, 'h': 'left'}, {'r': 'A20:J26', 'borda': '#D0D0D0'}]
for k in range(7): regs.append({'r': f'B{20+k}:J{20+k}', 'mesclar': True, 'h': 'left'})
print(pl('formatar', 'VERBA', {'regras': regs, 'alturas': [[1, 1, 44], [2, 1, 22], [3, 1, 12], [4, 1, 34], [5, 5, 30], [10, 1, 14], [11, 1, 28], [12, 6, 28], [18, 1, 14], [19, 1, 30], [20, 7, 30]], 'larguras': [[1, 190]] + [[i, 130] for i in range(2, 11)], 'congelar': 2}))
# LISTAS
L = [['' for _ in range(10)] for _ in range(6)]
L[0][0] = '📋 LISTAS · para quem cada disparo foi'; L[1][0] = 'Uma linha por lista. Arquivo de lista fica na pasta LISTAS do Drive. O CÓDIGO vai na coluna CÓDIGO DA LISTA da API e do E-MAIL.'
L[3] = ['CÓDIGO', 'LISTA', 'ONDE ESTÁ', 'LINK', 'PESSOAS', 'CRIADA EM', 'COMO FOI FEITA', 'DISPAROS', 'ENVIOS', 'OBSERVAÇÃO']
LD = 'https://docs.google.com/spreadsheets/d/1KV_yHcwpNgvRlCgPFVcIy6TDxj0YBCSOX0_Isq-nDAQ/edit'
ba = [('L01', 'Todos os inscritos', 'Planilha de leads', LD, '', '23/11/2026', 'Aba Leads, entra sozinho pela página', ''), ('L02', 'Inscritos fora do grupo', 'Planilha de leads', LD, '', '23/11/2026', 'Aba LISTAS PRONTAS, atualiza a cada 10 min', 'Base da recuperação'), ('L03', 'Recebeu API e não entrou', 'Planilha de leads', LD, '', '23/11/2026', 'Aba LISTAS PRONTAS, atualiza a cada 10 min', ''), ('L04', 'Não recebeu nada', 'Planilha de leads', LD, '', '23/11/2026', 'Aba LISTAS PRONTAS, atualiza a cada 10 min', ''), ('L05', 'Lista 733 do ActiveCampaign', 'ActiveCampaign', 'https://drmarciosa79109.activehosted.com/app/contacts/?listid=733', '', '23/11/2026', 'Criada pelo Claude, recebe quem se inscreve', 'E-mail')]
rows = L[:4] + [[c, n, o, l, p, d, f, f'=COUNTIF(API!U$7:U$80;A{5+i})+COUNTIF(\'E-MAIL\'!U$7:U$60;A{5+i})', f'=SUMIF(API!U$7:U$80;A{5+i};API!I$7:I$80)+SUMIF(\'E-MAIL\'!U$7:U$60;A{5+i};\'E-MAIL\'!I$7:I$60)', ob] for i, (c, n, o, l, p, d, f, ob) in enumerate(ba)]
for i in range(10, 65): rows.append([''] * 7 + [f'=IF(A{i}="";"";COUNTIF(API!U$7:U$80;A{i})+COUNTIF(\'E-MAIL\'!U$7:U$60;A{i}))', f'=IF(A{i}="";"";SUMIF(API!U$7:U$80;A{i};API!I$7:I$80)+SUMIF(\'E-MAIL\'!U$7:U$60;A{i};\'E-MAIL\'!I$7:I$60))', ''])
if PASTA: rows[2][0] = f'=HYPERLINK("{PASTA}";"📁 Abrir a pasta LISTAS no Drive")'
pl('gravar', f'LISTAS!A1:J{len(rows)}', rows)
pl('formatar', 'LISTAS', {'regras': [{'r': 'A1:J1', 'mesclar': True, 'fundo': '#221F22', 'cor': '#FFFFFF', 'negrito': True, 'tam': 16, 'h': 'left'}, {'r': 'A2:J2', 'mesclar': True, 'fundo': '#221F22', 'cor': '#D9D9D9', 'tam': 9, 'h': 'left'}, {'r': 'A3:J3', 'mesclar': True, 'h': 'left', 'negrito': True}, {'r': 'A4:J4', **H}, {'r': 'A5:A64', 'negrito': True}, {'r': 'B5:D64', 'h': 'left'}, {'r': 'G5:G64', 'h': 'left'}, {'r': 'A4:J64', 'borda': '#D0D0D0'}], 'alturas': [[1, 1, 44], [2, 2, 24], [4, 1, 32], [5, 60, 28]], 'larguras': [[1, 90], [2, 230], [3, 150], [4, 240], [5, 90], [6, 110], [7, 280], [8, 90], [9, 90], [10, 200]], 'congelar': 4})
