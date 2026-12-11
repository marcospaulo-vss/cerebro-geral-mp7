"""tipo: script · atualizado: 2026-12-11
Métricas reais da API por código (sem-07-2026-12-api-NN e lotes -1, -2...): junta a tabela de entregas do n8n (webhook) e o log da Infobip (48 h).
Por número, vale o melhor status (LIDA > ENTREGUE > FALHOU > PENDENTE). Custo = soma do preço dos entregues/lidos (log), ou R$ 0,08 por entregue quando o preço não vem.
Só lê; imprime JSON {codigo: {env, ent, lid, fal, pend, custo}}. Uso, da raiz: python3 -I .../metricas_api.py api-71 api-72 ..."""
import json, os, re, sys, urllib.request
TAG = 'sem-07-2026-12'; cods = sys.argv[1:]
IB = 'https://8k6q23.api-us.infobip.com'; IK = open(os.path.expanduser('~/.config/infobip/api_key')).read().strip()
TESTE = re.sub(r'\D', '', open(os.path.expanduser('~/.config/infobip/teste_1203')).read()); ART = re.sub(r'\D', '', open(os.path.expanduser('~/.config/infobip/teste_arthur')).read())
def get(u, h): return json.load(urllib.request.urlopen(urllib.request.Request(u, headers=h), timeout=120))
def norm(t):
    t = re.sub(r'\D', '', str(t or '')).lstrip('0')
    if len(t) in (10, 11): t = '55' + t
    if len(t) == 12 and t[4] in '6789': t = t[:4] + '9' + t[4:]
    return t
rank = {'PENDENTE': 0, 'FALHOU': 1, 'ENTREGUE': 2, 'LIDA': 3}
base = lambda b: re.sub(r'-\d+$', '', b) if re.search(r'api-\w+-\d+$', b) else b
alvos = {f'{TAG}-{c}': c for c in cods}; R = {c: {} for c in cods}
K = open(os.path.expanduser('~/.config/n8n/api_key')).read().strip(); cur = ''
while True:
    d = get('https://n8n.grupoparticipa.app.br/api/v1/data-tables/xjbrpGTAUXlRHHh5/rows?limit=250' + (f'&cursor={cur}' if cur else ''), {'X-N8N-API-KEY': K})
    for x in d['data']:
        c = alvos.get(base(x.get('codigo') or ''))
        t = norm(x.get('telefone'))
        if not c or t in (TESTE, ART): continue
        v = R[c].get(t)
        if not v or rank.get(x['status'], 0) >= rank.get(v['s'], 0): R[c][t] = {'s': x['status'], 'p': float(x.get('custo') or 0)}
    cur = d.get('nextCursor')
    if not cur: break
mapa = {'PENDING': 'PENDENTE', 'DELIVERED': 'ENTREGUE', 'SEEN': 'LIDA'}
for a, c in alvos.items():
    for i in [''] + [f'-{n}' for n in range(1, 12)]:
        res = get(f'{IB}/whatsapp/2/logs?limit=1000&bulkId={a}{i}', {'Authorization': 'App ' + IK}).get('results', [])
        if not res and i not in ('', '-1'): break
        for x in res:
            t = norm(x.get('to') or x.get('destination')); g = mapa.get(x['status']['groupName'], 'FALHOU')
            if t in (TESTE, ART): continue
            v = R[c].get(t); pr = float((x.get('price') or {}).get('pricePerMessage') or 0)
            if not v or rank[g] >= rank.get(v['s'], 0): R[c][t] = {'s': g, 'p': pr or (v or {}).get('p', 0)}
out = {}
for c, m in R.items():
    st = [v['s'] for v in m.values()]; ent = sum(s in ('ENTREGUE', 'LIDA') for s in st)
    custo = sum((v['p'] or 0.08) for v in m.values() if v['s'] in ('ENTREGUE', 'LIDA'))
    out[c] = {'env': len(st), 'ent': ent, 'lid': st.count('LIDA'), 'fal': st.count('FALHOU'), 'pend': st.count('PENDENTE'), 'custo': round(custo, 2)}
print(json.dumps(out))
