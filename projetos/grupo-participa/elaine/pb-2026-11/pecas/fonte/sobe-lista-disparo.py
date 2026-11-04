"""Sobe a lista de um disparo para a tabela do n8n pb_2026_11_lista, base do cruzamento automático de entradas por disparo.
Uso: python3 -I sobe-lista-disparo.py <tabela> "<disparo>" "<aaaa-mm-dd hh:mm>" <VIP|GERAL|ERRADO> <observação> <arquivo .csv ou .json>"""
import csv, json, os, re, sys, urllib.request
tab, disparo, quando, pub, obs, arq = sys.argv[1:]
nk = open(os.path.expanduser('~/.config/n8n/api_key')).read().strip()
H = {'X-N8N-API-KEY': nk, 'Content-Type': 'application/json'}
def norm(t):
    t = re.sub(r'\D', '', str(t or '')).lstrip('0')
    if len(t) in (10, 11): t = '55' + t
    if len(t) == 12 and t.startswith('55') and t[4] in '6789': t = t[:4] + '9' + t[4:]
    return t if len(t) == 13 and t.startswith('55') and t[4] == '9' else None
if arq.endswith('.json'): nums = list(json.load(open(arq)))
else:
    linhas = list(csv.DictReader(open(arq, encoding='utf-8-sig')))
    nums = [x.get('telefone') or x.get('telefone_normalizado') for x in linhas]
nums = sorted({norm(n) for n in nums} - {None})
for i in range(0, len(nums), 500):
    b = {'data': [{'disparo': disparo, 'quando': quando, 'publico': pub, 'obs': obs, 'telefone': n} for n in nums[i:i + 500]], 'returnType': 'count'}
    urllib.request.urlopen(urllib.request.Request(f'https://n8n.grupoparticipa.app.br/api/v1/data-tables/{tab}/rows', data=json.dumps(b).encode(), headers=H, method='POST'), timeout=120)
print(disparo, pub, len(nums), flush=True)
