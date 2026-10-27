"""Padroniza o visual da planilha de mensageria do PB (seminario-conjunto-2026-11 - MENSAGERIA) pela ponte local (op lote).
Toda aba: Arial 10, texto grafite, meio vertical, sem quebra (linhas de 21 px, todas iguais), fundo branco; cabeçalho grafite com letra branca;
coluna A colorida pela etapa; status colorido; congela o cabeçalho. Na API, apaga as linhas vazias e os títulos sem envio
do bloco de automações; na GRUPO, tira a validação da coluna G e completa as células que ela barrou.
Uso: python3 -I formata-planilha-mensageria.py"""
import json, os, subprocess
PB = '1lE29JOLNUyfqk8FaZxGtcQYPtm0UeTOoqnUZajB916M'
PONTE = os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../../../../automacao/planilha-local/planilha.py')
ABAS = ['API', 'EMAIL', 'GRUPO', 'LIGAÇÃO', 'SMS', 'CAMPANHAS_CONFIG', 'LINK']
STATUS_COL = {'API': 7, 'EMAIL': 6, 'GRUPO': 7, 'LIGAÇÃO': 7, 'SMS': 6}  # índice da coluna STATUS (0 = A)
ETAPA = {'AUTOMAÇÃO': '#D9D2E9', 'DISPARO': '#D9D2E9', 'ONBOARDING': '#D9D2E9', 'RECUPERAÇÃO': '#F4CCCC', 'AQUECIMENTO': '#FCE5CD',
         'FALTA': '#FFF2CC', 'CPL1': '#CFE2F3', 'CPL2': '#C9DAF8', 'CPL3': '#D0E0E3', 'REPLAY': '#D9EAD3', 'TREPLAY': '#B6D7A8',
         'CARRINHO': '#EAD1DC', 'FECHAMENTO': '#EAD1DC', 'TOTAL': '#EFEFEF', 'CUSTO': '#EFEFEF'}
STATUS = {'ENVIAD': '#D9EAD3', 'PENDENTE': '#FFF2CC', 'AGENDAD': '#CFE2F3', 'APROVAD': '#CFE2F3', 'REVISÃO': '#FCE5CD',
          'DESATIVADA': '#EFEFEF', 'CANCELADA': '#EFEFEF'}

def ponte(*a):
    r = subprocess.run(['python3', '-I', os.path.normpath(PONTE), *a], capture_output=True, text=True, timeout=300)
    d = json.loads(r.stdout or '{"ok": false, "erro": "%s"}' % r.stderr.strip()[-200:].replace('"', "'"))
    if not d.get('ok'): raise SystemExit(f'{a[0]}: {d.get("erro")}')
    return d['r']

def rgb(h): return {'red': int(h[1:3], 16) / 255, 'green': int(h[3:5], 16) / 255, 'blue': int(h[5:7], 16) / 255}
def faixa(sid, r0, r1, c0, c1): return {'sheetId': sid, 'startRowIndex': r0, 'endRowIndex': r1, 'startColumnIndex': c0, 'endColumnIndex': c1}
def pinta(sid, r, c, cor, negrito=False):
    return {'repeatCell': {'range': faixa(sid, r, r + 1, c, c + 1), 'cell': {'userEnteredFormat': {'backgroundColor': rgb(cor), 'textFormat': {'bold': negrito}}},
            'fields': 'userEnteredFormat(backgroundColor,textFormat.bold)'}}

ids = {s['properties']['title']: s['properties'] for s in ponte('meta', PB, 'sheets(properties(sheetId,title,gridProperties))')['sheets']}

# API: apaga as linhas vazias e os títulos sem envio do bloco de automações (de baixo para cima)
api = ponte('ler', PB, 'API!A1:H30')
apagar = [i for i, r in enumerate(api[:22]) if i > 0 and (not any(r) or (r[0] == 'AUTOMAÇÃO' and not r[7]))]
if apagar:
    ponte('lote', PB, json.dumps([{'deleteDimension': {'range': {'sheetId': ids['API']['sheetId'], 'dimension': 'ROWS', 'startIndex': i, 'endIndex': i + 1}}}
                                   for i in sorted(apagar, reverse=True)]))
# GRUPO: a coluna G aceita qualquer texto (os públicos dos grupos do PB não estão na lista antiga)
g = ids['GRUPO']
ponte('lote', PB, json.dumps([{'setDataValidation': {'range': faixa(g['sheetId'], 1, g['gridProperties']['rowCount'], 6, 7)}}]))
gr = ponte('ler', PB, 'GRUPO!A1:G80')
for i, r in enumerate(gr):
    if i and r[0] and not r[6]: ponte('gravar', PB, f'GRUPO!G{i + 1}', json.dumps([['AK1, BL2 MQL, BL2 não-MQL, BL2 profissional']]))

for aba in ABAS:
    p = ids[aba]; sid, nl, nc = p['sheetId'], p['gridProperties']['rowCount'], p['gridProperties']['columnCount']
    reqs = [{'repeatCell': {'range': faixa(sid, 0, nl, 0, nc), 'cell': {'userEnteredFormat': {
                'backgroundColor': rgb('#FFFFFF'), 'textFormat': {'fontFamily': 'Arial', 'fontSize': 10, 'bold': False, 'italic': False,
                'foregroundColor': rgb('#1D1D1B')}, 'verticalAlignment': 'MIDDLE', 'horizontalAlignment': 'LEFT', 'wrapStrategy': 'CLIP'}},
                'fields': 'userEnteredFormat(backgroundColor,textFormat,verticalAlignment,horizontalAlignment,wrapStrategy)'}},
            {'repeatCell': {'range': faixa(sid, 0, 1, 0, nc), 'cell': {'userEnteredFormat': {'backgroundColor': rgb('#1D1D1B'),
                'textFormat': {'fontFamily': 'Arial', 'fontSize': 10, 'bold': True, 'foregroundColor': rgb('#FFFFFF')}, 'horizontalAlignment': 'CENTER', 'wrapStrategy': 'WRAP'}},
                'fields': 'userEnteredFormat(backgroundColor,textFormat,horizontalAlignment,wrapStrategy)'}},
            {'updateSheetProperties': {'properties': {'sheetId': sid, 'gridProperties': {'frozenRowCount': 1}}, 'fields': 'gridProperties.frozenRowCount'}},
            {'updateDimensionProperties': {'range': {'sheetId': sid, 'dimension': 'ROWS', 'startIndex': 1, 'endIndex': nl}, 'properties': {'pixelSize': 21}, 'fields': 'pixelSize'}}]
    vals = ponte('ler', PB, f'{aba}!A1:R{min(nl, 120)}')
    for i, r in enumerate(vals[1:], 1):
        if not any(r): continue
        cor = next((c for k, c in ETAPA.items() if r[0].upper().startswith(k)), '#EFEFEF' if r[0] else None)
        if cor: reqs.append(pinta(sid, i, 0, cor, True))
        sc = STATUS_COL.get(aba)
        if sc is not None and len(r) > sc and r[sc]:
            cs = next((c for k, c in STATUS.items() if r[sc].upper().startswith(k)), None)
            if cs: reqs.append(pinta(sid, i, sc, cs, True))
    ponte('lote', PB, json.dumps(reqs))
    print(aba, 'formatada:', len(reqs), 'pedidos')
if apagar: print('API: apagadas as linhas', [i + 1 for i in apagar])
