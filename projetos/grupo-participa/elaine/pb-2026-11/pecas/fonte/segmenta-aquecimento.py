"""Segmenta o CSV da planilha [PATRIMÔNIO BRASIL] LEADS para o envio do aquecimento (API e e-mail).
Públicos: no grupo (botão = live do dia) · fora do grupo MQL (grupo MQL) · fora do grupo GERAL (grupo GERAL).
Fora do grupo = coluna "No grupo" Nao ou Saiu; MQL x GERAL pela "Campanha esperada". Quem está no grupo em qualquer linha conta como no grupo.
API sem quem pediu para sair do 2976 (tabela do n8n). Saída fora do git.
Uso: python3 -I segmenta-aquecimento.py <csv> <pasta-de-saida> <id do vídeo da live>"""
import csv, json, os, re, sys, urllib.request
src, out, video = sys.argv[1:]
os.makedirs(out, exist_ok=True)
GRUPO = {'MQL': 'patrimonio-brasil', 'GERAL': 'leLpKuo5JJnax63biG07'}

def norm(t):
    t = re.sub(r'\D', '', t or '').lstrip('0')
    if len(t) in (10, 11): t = '55' + t
    if len(t) == 12 and t.startswith('55') and t[4] in '6789': t = t[:4] + '9' + t[4:]
    return t if (len(t) == 13 and t.startswith('55') and t[4] == '9') else None

def seg(x):
    if x['No grupo'] == 'Sim': return 'no-grupo'
    return 'fora-mql' if x['Campanha esperada'] == 'MQL' else 'fora-geral'

ORDEM = {'no-grupo': 0, 'fora-mql': 1, 'fora-geral': 2}  # em conflito, vale o primeiro
fones, emails = {}, {}
for x in csv.DictReader(open(src, encoding='utf-8-sig')):
    s, nome = seg(x), (x['Nome'] or '').strip().split(' ')[0].title()
    t = norm(x['Telefone normalizado'] or x['Telefone'])
    if t and (t not in fones or ORDEM[s] < ORDEM[fones[t][0]]): fones[t] = (s, nome)
    e = (x['Email'] or '').strip().lower()
    if re.match(r'^[^@\s]+@[^@\s]+\.[a-z]{2,}$', e) and (e not in emails or ORDEM[s] < ORDEM[emails[e][0]]): emails[e] = (s, nome)

nk = open(os.path.expanduser('~/.config/n8n/api_key')).read().strip()
sair, cur = set(), None
while True:
    u = 'https://n8n.grupoparticipa.app.br/api/v1/data-tables/WBKD4nFRvMeFJ1dC/rows?limit=250' + (f'&cursor={cur}' if cur else '')
    d = json.load(urllib.request.urlopen(urllib.request.Request(u, headers={'X-N8N-API-KEY': nk})))
    sair |= {norm(r.get('telefone')) for r in d['data']} - {None}
    cur = d.get('nextCursor')
    if not cur: break

resumo = {}
for s in ORDEM:
    botao = video if s == 'no-grupo' else GRUPO['MQL' if s == 'fora-mql' else 'GERAL']
    api = sorted((t, n) for t, (ss, n) in fones.items() if ss == s and t not in sair)
    with open(f'{out}/infobip_{s}.csv', 'w', newline='', encoding='utf-8') as fh:
        w = csv.writer(fh); w.writerow(['telefone', 'nome', 'botao']); [w.writerow([t, n or 'tudo bem', botao]) for t, n in api]
    em = {e: n for e, (ss, n) in emails.items() if ss == s}
    json.dump(em, open(f'{out}/ac_{s}.json', 'w'), ensure_ascii=False)
    resumo[s] = {'api': len(api), 'saiu_do_2976': sum(1 for t, (ss, _) in fones.items() if ss == s and t in sair), 'email': len(em), 'botao': botao}
json.dump(resumo, open(f'{out}/resumo.json', 'w'), indent=1)
print(json.dumps(resumo, indent=1))
