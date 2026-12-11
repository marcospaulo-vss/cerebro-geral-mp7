"""Agenda no SendFlow as mensagens de grupo da 2ª noite (08/12, pecas.GRUPO): teste no Contingência 5 min antes e envio nos grupos ativos do Seminário, pelo 0541 (regra: grupos da Elaine só 1223/0541)
(1223 banido; Marcos liberou os números conectados). Guarda os IDs das ações em ~/.local/share/sem-07/noite2-grupo.json (fora do git).
Uso: python3 -I noite1/grupo.py --agendar [G017 ...] | --listar"""
import json, os, sys, time, urllib.request, datetime as dt
sys.dont_write_bytecode = True; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import pecas as P
K = open(os.path.expanduser('~/.config/sendflow/api_key')).read().strip()
H = {'Authorization': 'Bearer ' + K, 'Content-Type': 'application/json', 'User-Agent': 'curl/8.7.1', 'Accept': '*/*'}
ARTE = 'https://gist.githubusercontent.com/marcospaulo-vss/3312c56862fb4a2408f438a48d522eb0/raw/'
REL, CONT, CONT_G, CONTA = '5cA6PdsKDaji6deogBmc', 'JdyS5RoWxQk57twFG9Im', ['120363409772085182'], 'KQXPt5wwslHavxEWlJJ7'
GRUPOS = ['120363413175419598', '120363434308584964', '120363412733832542', '120363431884080864']  # #2 #3 #4 #9 (os mesmos do G033 de hoje, 15h03 pelo 0541)
REG = os.path.expanduser('~/.local/share/sem-07/noite2-grupo.json')
def iso(h, menos=0): return (dt.datetime.strptime('2026-12-08 ' + h, '%Y-%m-%d %H:%M') - dt.timedelta(minutes=menos)).strftime('%Y-%m-%dT%H:%M:00-03:00')
def cria(rel, gids, i, quando):
    b = {'releaseId': rel, 'accountsFrom': 'accounts', 'accounts': [CONTA], 'to': {'type': 'groups', 'ids': gids}, 'scheduledTo': quando,
         'data': {'messages': [{'type': 'videoMessage', 'message': {'video': {'url': P.video(i)}, 'gifPlayback': True, 'caption': P.texto_grupo(i)}} if P.video(i) else {'type': 'imageMessage', 'message': {'image': {'url': P.url(i)}, 'caption': P.texto_grupo(i)}}]},
         'options': {'shippingSpeed': 'custom', 'customShippingSpeed': {'min': 40, 'max': 70}}}
    return json.loads(urllib.request.urlopen(urllib.request.Request('https://sendflow.pro/sendapi/actions/send-messages', json.dumps(b).encode(), H), timeout=120).read())['id']
if __name__ == '__main__':
    r = json.load(open(REG)) if os.path.exists(REG) else {}
    if '--agendar' in sys.argv:
        so = [a for a in sys.argv[2:] if a in P.GRUPO] or list(P.GRUPO)
        for i in so:
            h = P.GRUPO[i][0]
            if i in r: print(i, 'já agendado', r[i]); continue
            if dt.datetime.strptime('2026-12-08 ' + h, '%Y-%m-%d %H:%M') - dt.datetime.now() < dt.timedelta(minutes=7): print(i, 'horário perto demais, pulei'); continue
            t = cria(CONT, CONT_G, i, iso(h, 5)); time.sleep(3); e = cria(REL, GRUPOS, i, iso(h)); time.sleep(3)
            r[i] = {'hora': h, 'teste': t, 'envio': e}; json.dump(r, open(REG, 'w'), indent=1); print(i, h, 'teste', t, 'envio', e)
    for i, v in r.items(): print(i, v)
