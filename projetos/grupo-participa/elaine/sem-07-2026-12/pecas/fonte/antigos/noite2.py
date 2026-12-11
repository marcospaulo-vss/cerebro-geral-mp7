"""Grupos antigos (Elaine 47 pelo 0541; Prof. Marcio 114 pelo 6247/6536 (o 1410 saiu do SendFlow em 08/12 16h20; os 9 grupos dele vão pelo 6247), mesma divisão do Exercício no papel de 08/12 15h) na 2ª noite, 08/12.
Ordem do Marcos (16h05): nos antigos só 3: a de agora (G035, 17:00), a do ao vivo (G039, 19:30) e a do ainda dá tempo (G044, 20:15). Só mensagem.
Texto e GIF iguais aos grupos atuais (noite2/pecas.py), com links próprios -ga (Elaine) / -gm (Marcio) para a live e para o resumo.
Uso (raiz do repo): python3 -I .../antigos/noite2.py links | teste G035 | agendar G035 | listar.  Log ~/.local/share/sem-07/antigos-n2.jsonl"""
import json, os, sys, time, urllib.request, urllib.error, datetime as dt, importlib.util as u
sys.dont_write_bytecode = True; HERE = os.path.dirname(os.path.abspath(__file__))
s = u.spec_from_file_location('p2', HERE + '/../noite2/pecas.py'); P = u.module_from_spec(s); s.loader.exec_module(P)
K = open(os.path.expanduser('~/.config/sendflow/api_key')).read().strip(); SK = open(os.path.expanduser('~/.config/switchy/api_key')).read().strip()
H = {'Authorization': 'Bearer ' + K, 'Content-Type': 'application/json', 'User-Agent': 'curl/8.7.1', 'Accept': '*/*'}
ACC = {'1832': '1ZrbI7gBkvpUXpcJOGN6', '6536': 'EH5lssFywI1uCDVvS30o', '0541': 'KQXPt5wwslHavxEWlJJ7', '2536': 'Lys05PmXwAZ9nFD5f8v2', '1410': 'QShft6eZs4vm5cec64cx', '5975': 'dv3aXpXXjcVZoYyvcRSU', '6247': 'vVoude95IiyDikOvb9fI'}
PECAS = ('G035', 'G039', 'G044'); SUF = {'elaine': 'a', 'marcio': 'm'}
def slug(i, pub): return P.GRUPO[i][1] + SUF[pub]          # decide-com-voce-g + a = decide-com-voce-ga
def texto(i, pub):
    s0 = P.GRUPO[i][1]; return P.texto_grupo(i).replace(P.L(P.central(s0)), P.L('resumo-' + slug(i, pub))).replace(P.L(s0), P.L(slug(i, pub)))
def rq(path, b):
    try: return json.loads(urllib.request.urlopen(urllib.request.Request('https://sendflow.pro/sendapi/' + path, json.dumps(b).encode(), H), timeout=120).read())
    except urllib.error.HTTPError as e: print('ERRO', e.code, e.read().decode()[:300], flush=True); return {}
def msg(i, pub): return [{'type': 'videoMessage', 'message': {'video': {'url': P.video(i)}, 'gifPlayback': True, 'caption': texto(i, pub)}}]
OPT = {'shippingSpeed': 'custom', 'customShippingSpeed': {'min': 15, 'max': 30}, 'customChunkSize': 20, 'customChunkIntervalRange': {'min': 1, 'max': 2}}
LOG = os.path.expanduser('~/.local/share/sem-07/antigos-n2.jsonl')
a = sys.argv[1:]
if a[0] == 'links':
    for i in PECAS:
        for pub in SUF:
            for sl, dest, ut in ((slug(i, pub), P.LIVE3 if i == 'G047' else P.LIVE2, slug(i, pub)), ('resumo-' + slug(i, pub), P.CENTRAL, 'resumo-' + slug(i, pub))):
                b = {'link': {'domain': 'o.guardioesdolegado.com.br', 'id': sl, 'url': f'{dest}?utm_source=sendflow&utm_medium=grupo-antigo&utm_campaign=sem-07-2026-12&utm_content={ut}', 'title': f'sem-07 · grupos antigos · {sl}', 'tags': ['sem-07-2026-12', 'cpl-2', 'grupo-antigo']}}
                try: print(sl, json.loads(urllib.request.urlopen(urllib.request.Request('https://api.switchy.io/v1/links/create', json.dumps(b).encode(), {'Api-Authorization': SK, 'Content-Type': 'application/json', 'User-Agent': 'mensageria'}), timeout=60).read()).get('link', {}).get('id', 'ok'))
                except Exception as e: print(sl, 'erro', e)
                time.sleep(.6)
elif a[0] == 'teste':
    for pub in SUF: print(pub, rq('actions/send-messages', {'releaseId': 'JdyS5RoWxQk57twFG9Im', 'accountsFrom': 'accounts', 'accounts': [ACC['0541']], 'to': {'type': 'groups', 'ids': ['120363409772085182']}, 'data': {'messages': msg(a[1], pub)}}).get('id')); time.sleep(3)
elif a[0] == 'agendar':
    i = a[1]; assert i in PECAS; BR = dt.timezone(dt.timedelta(hours=-3)); quando = dt.datetime.strptime('2026-12-08 ' + P.GRUPO[i][0], '%Y-%m-%d %H:%M').replace(tzinfo=BR)
    assert quando - dt.datetime.now(BR) > dt.timedelta(minutes=5), 'horário perto demais'
    M = json.load(open(os.path.expanduser('~/.local/share/sem07-mql/grupos_mapa.json'))); adm = {g['gid']: g['admins'] for r in M.values() for g in r}
    plano = {}
    for x in json.load(open(os.path.expanduser('~/.local/share/sem-07/artes-grupos/plano.json'))):
        for g in x['gids']:
            c = ('0541' if '0541' in adm.get(g, []) else None) if x['pub'] == 'elaine' else (x['num'] if x['num'] in ('6247', '6536') and x['num'] in adm.get(g, []) else next((n for n in ('6247', '6536') if n in adm.get(g, [])), None))
            if not c: print('sem admin nosso', x['pub'], g); continue
            plano.setdefault((x['pub'], x['release'], c), []).append(g)
    feitos = {(j.get('peca'), j['rel'], j['conta']) for j in map(json.loads, open(LOG))} if os.path.exists(LOG) else set(); tot = 0
    for (pub, rel, c), gids in plano.items():
        tot += len(gids)
        if (i, rel, c) in feitos: print('já', i, pub, rel, c); continue
        r = rq('actions/send-messages', {'releaseId': rel, 'accountsFrom': 'accounts', 'accounts': [ACC[c]], 'to': {'type': 'groups', 'ids': gids}, 'data': {'messages': msg(i, pub)}, 'options': OPT, 'scheduledTo': quando.isoformat(timespec='seconds')})
        if r.get('id'): open(LOG, 'a').write(json.dumps({'peca': i, 'pub': pub, 'rel': rel, 'conta': c, 'grupos': len(gids), 'acao': r.get('id'), 'agendado': quando.strftime('%F %H:%M'), 'quando': time.strftime('%F %T')}) + '\n'); print(i, pub, c, len(gids), r.get('id'), flush=True); time.sleep(5)
    print('total', tot, 'grupos', quando.strftime('%H:%M'))
elif a[0] == 'listar':
    for l in open(LOG): print(l.strip())
