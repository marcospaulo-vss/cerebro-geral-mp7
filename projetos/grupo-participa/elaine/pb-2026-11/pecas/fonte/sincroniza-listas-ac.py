"""Sincroniza as listas do AC do PB com a base do dia (ac_<publico>.json do segmenta-aquecimento.py): cada contato entra na lista
do seu público e sai das outras duas (667 NO GRUPO, 668 FORA MQL/VIP, 669 FORA GERAL). Bulk import em lotes de 250; lote com erro é dividido.
Uso: python3 -I sincroniza-listas-ac.py <pasta>"""
import json, os, sys, time, urllib.request, urllib.error
H = os.path.expanduser
U = open(H('~/.config/activecampaign/base_url')).read().strip(); K = open(H('~/.config/activecampaign/api_key')).read().strip()
pasta = sys.argv[1]
LISTAS = {'no-grupo': 667, 'fora-mql': 668, 'fora-geral': 669}
ruins = []

def manda(lote):
    body = {'contacts': [{'email': e, 'first_name': n, 'subscribe': [{'listid': LISTAS[s]}],
                          'unsubscribe': [{'listid': l} for p, l in LISTAS.items() if p != s]} for e, n, s in lote]}
    req = urllib.request.Request(U + '/api/3/import/bulk_import', data=json.dumps(body).encode(), method='POST', headers={'Api-Token': K, 'Content-Type': 'application/json'})
    for _ in range(4):
        try: urllib.request.urlopen(req, timeout=120); return True
        except urllib.error.HTTPError as e:
            if e.code == 400: return e.read().decode()[:300]
            time.sleep(5)
    return 'falhou'

def envia(lote):
    r = manda(lote)
    if r is True: return
    if len(lote) == 1: ruins.append((lote[0][0], r)); return
    m = len(lote) // 2; envia(lote[:m]); envia(lote[m:])

itens = [(e, n or '', s) for s in LISTAS for e, n in json.load(open(f'{pasta}/ac_{s}.json')).items()]
for i in range(0, len(itens), 250):
    envia(itens[i:i + 250]); time.sleep(0.6)
print(time.strftime('%H:%M'), 'fim', len(itens), {s: sum(1 for x in itens if x[2] == s) for s in LISTAS}, 'ruins', len(ruins), ruins[:5], flush=True)
