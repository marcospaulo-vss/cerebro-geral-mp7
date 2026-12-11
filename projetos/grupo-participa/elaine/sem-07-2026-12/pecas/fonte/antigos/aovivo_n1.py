"""Grupos antigos dos seminários (Elaine e Prof. Marcio, 161 grupos do plano.json) na 1ª noite, 07/12 (ordem do Marcos 16h50: "não precisa colocar no sistema";
uma agora e uma às 19h20, com o link do YouTube). Só mensagem (nada de nome/descrição). Mesma divisão de contas do plano; os grupos do 1223 (banido em 07/12)
e do 1410 (conta removida) vão pelo primeiro admin nosso: 6247, 6536, 2536, 1832, 5975, 0541. Arte: GIFs v3 aprovados da noite (G018 HOJE 19:30; G022 "está ao vivo"). Teste no Contingência antes.
Uso (raiz do repo): python3 -I .../antigos/aovivo_n1.py links | teste A|B | enviar A|B [HH:MM]   (A = agora, B = 19h20). Log ~/.local/share/sem-07/antigos-n1.jsonl"""
import json, os, sys, time, urllib.request, urllib.error, datetime as dt
K = open(os.path.expanduser('~/.config/sendflow/api_key')).read().strip(); SK = open(os.path.expanduser('~/.config/switchy/api_key')).read().strip()
H = {'Authorization': 'Bearer ' + K, 'Content-Type': 'application/json', 'User-Agent': 'curl/8.7.1', 'Accept': '*/*'}
ACC = {'1832': '1ZrbI7gBkvpUXpcJOGN6', '6536': 'EH5lssFywI1uCDVvS30o', '0541': 'KQXPt5wwslHavxEWlJJ7', '2536': 'Lys05PmXwAZ9nFD5f8v2', '1410': 'QShft6eZs4vm5cec64cx', '5975': 'dv3aXpXXjcVZoYyvcRSU', '6247': 'vVoude95IiyDikOvb9fI'}
LIVE = 'https://youtube.com/live/wVPf6s_j1vM'; V = 'https://gist.githubusercontent.com/marcospaulo-vss/1c89371002c9c25152b83e65431d2ef5/raw/'
SL = {('A', 'elaine'): 'hoje-no-youtube-ga', ('A', 'marcio'): 'hoje-no-youtube-gm', ('B', 'elaine'): 'ja-estamos-ao-vivo-ga', ('B', 'marcio'): 'ja-estamos-ao-vivo-gm'}
GIF = {'A': V + 'sem_07_n1v3_g018.mp4', 'B': V + 'sem_07_n1v3_g022.mp4'}
TXT = {'A': '*Hoje, às 19h30, ao vivo no YouTube.*\nA 1ª noite do Seminário de Estruturação Patrimonial da Família: será que a sua família precisa de estruturação patrimonial?\n\n'
            '👉 Ative o lembrete e assista: {L}\n\nPapel, caneta e quem decide com você ao lado.\n\n💬 Na hora, escreva no chat de qual cidade você está assistindo.',
       'B': '*Estamos entrando ao vivo no YouTube.*\nA 1ª noite do Seminário de Estruturação Patrimonial da Família começa às 19h30. Entre agora:\n\n👉 {L}\n\n💬 Ao entrar, escreva CHEGUEI no chat.'}
def rq(u, b):
    try: return json.loads(urllib.request.urlopen(urllib.request.Request('https://sendflow.pro/sendapi/' + u, json.dumps(b).encode(), H), timeout=120).read())
    except urllib.error.HTTPError as e: print('ERRO', e.code, e.read().decode()[:300], flush=True); return {}
def msg(q, pub): return [{'type': 'videoMessage', 'message': {'video': {'url': GIF[q]}, 'gifPlayback': True, 'caption': TXT[q].replace('{L}', 'https://o.guardioesdolegado.com.br/' + SL[(q, pub)])}}]
OPT = {'shippingSpeed': 'custom', 'customShippingSpeed': {'min': 15, 'max': 30}, 'customChunkSize': 20, 'customChunkIntervalRange': {'min': 1, 'max': 2}}
a = sys.argv[1:]
if a[0] == 'links':
    for (q, pub), s in SL.items():
        b = {'link': {'domain': 'o.guardioesdolegado.com.br', 'id': s, 'url': f'{LIVE}?utm_source=sendflow&utm_medium=grupo-antigo&utm_campaign=sem-07-2026-12&utm_content={s}', 'title': f'sem-07 · grupos antigos · {s}', 'tags': ['sem-07-2026-12', 'cpl-1', 'grupo-antigo']}}
        try: print(s, json.loads(urllib.request.urlopen(urllib.request.Request('https://api.switchy.io/v1/links/create', json.dumps(b).encode(), {'Api-Authorization': SK, 'Content-Type': 'application/json', 'User-Agent': 'mensageria'}), timeout=60).read()).get('link', {}).get('id', 'ok'))
        except Exception as e: print(s, 'erro', e)
        time.sleep(.6)
elif a[0] == 'teste':
    for pub in ('elaine', 'marcio'): print(pub, rq('actions/send-messages', {'releaseId': 'JdyS5RoWxQk57twFG9Im', 'accountsFrom': 'accounts', 'accounts': [ACC['6247']], 'to': {'type': 'groups', 'ids': ['120363409772085182']}, 'data': {'messages': msg(a[1], pub)}}).get('id')); time.sleep(3)
elif a[0] == 'enviar':
    q = a[1]; BR = dt.timezone(dt.timedelta(hours=-3)); M = json.load(open(os.path.expanduser('~/.local/share/sem07-mql/grupos_mapa.json'))); adm = {g['gid']: g['admins'] for r in M.values() for g in r}
    quando = dt.datetime.strptime('2026-12-07 ' + a[2], '%Y-%m-%d %H:%M').replace(tzinfo=BR) if len(a) > 2 else (dt.datetime.now(BR) + dt.timedelta(minutes=1)).replace(microsecond=0)
    plano = {}
    for x in json.load(open(os.path.expanduser('~/.local/share/sem-07/artes-grupos/plano.json'))):
        for g in x['gids']:
            c = x['num'] if x['num'] not in ('1223', '1410') else next((n for n in ('6247', '6536', '2536', '1832', '5975', '0541') if n in adm.get(g, [])), None)
            if not c: print('sem admin nosso', g); continue
            plano.setdefault((x['pub'], x['release'], c), []).append(g)
    LOG = os.path.expanduser('~/.local/share/sem-07/antigos-n1.jsonl'); feitos = {(j['q'], j['rel'], j['conta']) for j in map(json.loads, open(LOG))} if os.path.exists(LOG) else set(); tot = 0
    for (pub, rel, c), gids in plano.items():
        tot += len(gids)
        if (q, rel, c) in feitos: print('já', pub, rel, c); continue
        r = rq('actions/send-messages', {'releaseId': rel, 'accountsFrom': 'accounts', 'accounts': [ACC[c]], 'to': {'type': 'groups', 'ids': gids}, 'data': {'messages': msg(q, pub)}, 'options': OPT, 'scheduledTo': quando.isoformat(timespec='seconds')})
        if r.get('id'): open(LOG, 'a').write(json.dumps({'q': q, 'pub': pub, 'rel': rel, 'conta': c, 'grupos': len(gids), 'quando': quando.isoformat(), 'acao': r.get('id')}) + '\n'); print(q, pub, c, len(gids), r.get('id'), flush=True); time.sleep(5)
    print('total', tot, 'grupos', quando.strftime('%H:%M'))
