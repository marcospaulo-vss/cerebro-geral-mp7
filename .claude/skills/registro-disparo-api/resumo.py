# Resume um disparo de API da Infobip a partir dos bulk IDs e calcula o custo.
# Uso: python3 -I resumo.py <lotes.jsonl> <remetente> <template> [preco_utility] [preco_marketing]
# lotes.jsonl: uma linha JSON por lote, com "bulkId" e "enviados" (o que o script de disparo grava).
# Lê a chave e a URL das variáveis INFOBIP_API_KEY e INFOBIP_BASE_URL. Nunca imprime telefone.
import collections, json, os, sys, urllib.parse, urllib.request

arq, remetente, template = sys.argv[1], sys.argv[2], sys.argv[3]
P_UTIL = float(sys.argv[4]) if len(sys.argv) > 4 else 0.08
P_MKT = float(sys.argv[5]) if len(sys.argv) > 5 else 0.49
KEY, BASE = os.environ['INFOBIP_API_KEY'], os.environ['INFOBIP_BASE_URL'].rstrip('/')


def get(rota):
    req = urllib.request.Request(BASE + '/' + rota, headers={'Authorization': 'App ' + KEY, 'Accept': 'application/json'})
    with urllib.request.urlopen(req, timeout=60) as r:
        return json.load(r)


categoria = 'n/d'
for t in get(f'whatsapp/2/senders/{remetente}/templates').get('templates', []):
    if t['name'] == template:
        categoria = t['category']

lotes = [json.loads(l) for l in open(arq) if l.strip()]
enviados = sum(l.get('enviados', 0) for l in lotes)
status, erros, logs = collections.Counter(), collections.Counter(), 0
for l in lotes:
    cursor = None
    while True:
        q = {'bulkId': l['bulkId'], 'limit': 1000}
        if cursor:
            q['cursor'] = cursor
        d = get('messages-api/1/logs?' + urllib.parse.urlencode(q))
        for r in d.get('results', []):
            logs += 1
            status[r['status']['groupName']] += 1
            e = (r.get('error') or {}).get('name')
            if e and e != 'NO_ERROR':
                erros[e] += 1
        cursor = (d.get('cursor') or {}).get('nextCursor')
        if not cursor or not d.get('results'):
            break

preco = P_MKT if categoria == 'MARKETING' else P_UTIL
falhas = status['UNDELIVERABLE'] + status['REJECTED'] + status['EXPIRED']
print(json.dumps({
    'template': template, 'categoria': categoria, 'lotes': len(lotes),
    'enviados': enviados, 'logs': logs, 'entregues': status['DELIVERED'],
    'pendentes': status['PENDING'], 'falhas': falhas, 'status': dict(status), 'erros': dict(erros),
    'qtd_marketing': enviados if categoria == 'MARKETING' else 0,
    'qtd_utility': enviados if categoria != 'MARKETING' else 0,
    'custo_estimado_rs': round(enviados * preco, 2),
    'se_100_marketing_rs': round(enviados * P_MKT, 2),
    'se_100_utility_rs': round(enviados * P_UTIL, 2),
}, ensure_ascii=False, indent=1))
