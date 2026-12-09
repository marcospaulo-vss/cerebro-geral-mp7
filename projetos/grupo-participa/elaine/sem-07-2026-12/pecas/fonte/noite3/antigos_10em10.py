"""Grupos antigos do Prof. Marcio (Aza66 e LHJP) na 3ª noite, 10 em 10 (ordem do Marcos Paulo 19h40): G059, G060, G061, G062, G063 no múltiplo de 3 antes
(19:57, 20:09, 20:12, 20:18, 20:27), link -gm próprio de cada peça (Switchy → live). Pela 6247, para todos os grupos da campanha (to.type release).
Grupos antigos da Elaine ficaram de fora: as campanhas deles estão sem número ligado. Uso: --links | --teste | --agendar. Log ~/.local/share/sem-07/antigos-n3.jsonl"""
import json, os, sys, time, urllib.request, urllib.error
sys.dont_write_bytecode = True; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import pecas as P
K = open(os.path.expanduser('~/.config/sendflow/api_key')).read().strip(); H = {'Authorization': 'Bearer ' + K, 'Content-Type': 'application/json', 'User-Agent': 'curl/8.7.1', 'Accept': '*/*'}
C6247 = 'vVoude95IiyDikOvb9fI'; RELS = ['Aza66b4GAbVYCmkUn36d', 'LHJPvvC17tbOtjqc7za4']
HOR = {'G059': '19:57', 'G060': '20:09', 'G061': '20:12', 'G062': '20:18', 'G063': '20:27'}
gm = lambda i: P.GRUPO_TODOS[i][1][:-2] + '-gm'
def msgs(i):
    t = P.texto_grupo(i).replace(P.L(P.GRUPO_TODOS[i][1]), 'https://o.guardioesdolegado.com.br/' + gm(i)); assert gm(i) in t, i
    return [{'type': 'videoMessage', 'message': {'video': {'url': P.video(i)}, 'gifPlayback': True, 'caption': t}}]
def rq(b):
    try: return json.loads(urllib.request.urlopen(urllib.request.Request('https://sendflow.pro/sendapi/actions/send-messages', json.dumps(b).encode(), H), timeout=90).read()).get('id')
    except urllib.error.HTTPError as e: return 'ERRO %s %s' % (e.code, e.read().decode()[:200])
a = sys.argv[1]
if a == '--links':
    SK = open(os.path.expanduser('~/.config/switchy/api_key')).read().strip(); SH = {'Api-Authorization': SK, 'Content-Type': 'application/json', 'User-Agent': 'mensageria'}
    for i in HOR:
        s = gm(i); u = f'https://youtube.com/live/DKX6fyDgTdk?utm_source=sendflow&utm_medium=grupo-antigo&utm_campaign=sem-07-2026-12&utm_content={s}'
        try: r = json.loads(urllib.request.urlopen(urllib.request.Request('https://api.switchy.io/v1/links/create', json.dumps({'link': {'domain': 'o.guardioesdolegado.com.br', 'id': s, 'url': u, 'title': f'sem-07 · 3ª noite · {s}', 'tags': ['sem-07-2026-12', 'cpl-3', 'grupo-antigo']}}).encode(), SH, method='POST'), timeout=60).read()); print(s, 'ok')
        except urllib.error.HTTPError as e: print(s, e.code, e.read().decode()[:120])
        time.sleep(.6)
elif a == '--teste':
    m = [{'type': 'extendedTextMessage', 'message': {'text': '*TESTE · grupos antigos Prof. Marcio · 10 em 10 da 3ª noite* (19:57, 20:09, 20:12, 20:18, 20:27)'}}]
    for i in HOR: m += msgs(i)
    print('teste', rq({'releaseId': 'JdyS5RoWxQk57twFG9Im', 'accountsFrom': 'accounts', 'accounts': ['KQXPt5wwslHavxEWlJJ7'], 'to': {'type': 'groups', 'ids': ['120363409772085182']}, 'data': {'messages': m}}))
elif a == '--agendar':
    LOG = os.path.expanduser('~/.local/share/sem-07/antigos-n3.jsonl')
    for i, h in HOR.items():
        for rel in RELS:
            r = rq({'releaseId': rel, 'accountsFrom': 'accounts', 'accounts': [C6247], 'to': {'type': 'release', 'ids': [rel]}, 'data': {'messages': msgs(i)},
                    'options': {'shippingSpeed': 'custom', 'customShippingSpeed': {'min': 30, 'max': 50}}, 'scheduledTo': f'2026-12-09T{h}:00-03:00'})
            open(LOG, 'a').write(json.dumps({'peca': i, 'pub': 'marcio', 'rel': rel, 'conta': '6247', 'acao': r, 'agendado': h, 'quando': time.strftime('%F %T')}) + '\n'); print(i, h, rel[:4], r, flush=True); time.sleep(6)
