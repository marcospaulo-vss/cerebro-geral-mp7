#!/usr/bin/env python3
# tipo: script | atualizado: 2026-11-05
"""Atualiza as métricas da aba GRUPO a partir do SendFlow.
ENTREGUES = delivered + read, limitado aos destinatários, porque o SendFlow conta os dois recibos
em separado: quem leu sem recibo de entrega captado não entra em delivered. Limite: 1 consulta por minuto por ação."""
import json, os, subprocess, time, urllib.request
PL = os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../../../../automacao/planilha-local/planilha.py')
ID = '1lE29JOLNUyfqk8FaZxGtcQYPtm0UeTOoqnUZajB916M'
K = open(os.path.expanduser('~/.config/sendflow/api_key')).read().strip()
LINHAS = {7: ('VSkuiOgXXMXewx4Whmjc', 'ps4svgxbmcXL5Keb4Gs4'), 8: ('tY7IyZPwXg2pnH8VCyHY', '7hYbDRBYIsI0WsqUKaTQ'), 11: ('JPbkU8n19T3N3HLTO9bh', '3icADdPR1Baz0mOy65SB')}
for l, acoes in LINHAS.items():
    e = d = r = 0
    for a in acoes:
        q = urllib.request.Request(f'https://sendflow.pro/sendapi/actions/{a}/message-metrics', headers={'Authorization': 'Bearer ' + K, 'User-Agent': 'pb'})
        m = json.load(urllib.request.urlopen(q, timeout=40))['messages'][-1]
        e += m['recipients']; d += min(m['recipients'], m['delivered'] + m['read']); r += m['read']
    v = [[e, d, f'=IFERROR(L{l}/K{l};"")', r, f'=IFERROR(N{l}/L{l};"")']]
    print(l, e, d, r, subprocess.run(['python3', PL, 'gravar', ID, f'GRUPO!K{l}:O{l}', json.dumps(v)], capture_output=True, text=True).stdout[:30])
