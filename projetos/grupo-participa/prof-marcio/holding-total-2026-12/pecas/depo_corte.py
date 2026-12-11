"""tipo: script · atualizado: 2026-12-11
Agenda um corte de depoimento do Matheus Vasconcellos (ClickUp 17tya5175af) nos horários da Onda 3 de sexta, com o texto do onda3_sex_depo.py,
marcação de todos (exclusivo e antigos) e prévia no Contingência 5 min antes. Horário que já passou (folga 4 min) vai para o próximo múltiplo de 3.
Uso: python3 -I depo_corte.py <giorgio|cesar|hazime> <arquivo.mp4>     Registro ~/.local/share/ht34/depo_corte.json"""
import json, os, sys, time, subprocess, datetime as dt
sys.dont_write_bytecode = True; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
nome, arq = sys.argv[1], sys.argv[2]; sys.argv = sys.argv[:1]
import onda3_sex_depo as D, onda3_sex_gifq as Z
Q, S = Z.Q, Z.S
MEN = {'mentionAllParticipants': True, 'mentionAllSkipAdmins': True}
REG = os.path.expanduser('~/.local/share/ht34/depo_corte.json'); R = json.load(open(REG)) if os.path.exists(REG) else {}
def salva(): json.dump(R, open(REG, 'w'), indent=1)
K = open(os.path.expanduser('~/.config/sendflow/api_key')).read().strip()
if nome not in R.get('url', {}):
    import urllib.request
    up = json.loads(urllib.request.urlopen(urllib.request.Request('https://sendflow.pro/sendapi/media/upload-url', json.dumps({'fileName': f'ht34_depo_{nome}_corte.mp4', 'contentType': 'video/mp4'}).encode(),
         {'Authorization': 'Bearer ' + K, 'Content-Type': 'application/json', 'User-Agent': 'curl/8.7.1'}, method='POST'), timeout=60).read())['uploadUrl']
    out = subprocess.run(['curl', '-s', '-X', 'PUT', '-H', 'Content-Type: application/octet-stream', '--data-binary', '@' + arq, up], capture_output=True, text=True).stdout
    R.setdefault('url', {})[nome] = json.loads(out)['data']['url']; salva()
url = R['url'][nome]; print('url', url, flush=True)
def hora(h):
    t = dt.datetime.strptime('2026-12-11 ' + h, '%Y-%m-%d %H%M'); agora = dt.datetime.now()
    if t - agora < dt.timedelta(minutes=4):
        t = agora + dt.timedelta(minutes=4); t = t.replace(second=0, microsecond=0); t += dt.timedelta(minutes=(3 - t.minute % 3) % 3)
    return t
def vid(t): return {'type': 'videoMessage', 'message': {'video': {'url': url}, 'caption': t, 'mimetype': 'video/mp4'}}
iso = lambda t: t.strftime('%Y-%m-%dT%H:%M:00-03:00')
pecas = [(h, 'exc', t) for h, (n, t) in D.EXC.items() if n == nome] + [(h, 'ant', t) for h, (n, t) in D.ANT.items() if n == nome]
for h, o, t in sorted(pecas):
    k = f'{nome}-{o}-{h}'
    if k in R: print(k, 'já'); continue
    q = hora(h); rot = '🟠 GRUPO ATUAL (exclusivo)' if o == 'exc' else '⚪ GRUPOS ANTIGOS'
    prev = q - dt.timedelta(minutes=5)
    r = {'hora': q.strftime('%H:%M')}
    if prev > dt.datetime.now() + dt.timedelta(seconds=30):
        r['previa'] = Q.post({'releaseId': 'JdyS5RoWxQk57twFG9Im', 'accountsFrom': 'accounts', 'accounts': ['KQXPt5wwslHavxEWlJJ7'], 'to': {'type': 'groups', 'ids': ['120363409772085182']},
                              'data': {'messages': [vid(f'[PRÉVIA · {q:%Hh%M} · {rot} · {nome} · corte do Matheus]\n\n{t}')]}, 'scheduledTo': iso(prev)}).get('id')
    else:
        r['previa'] = Q.post({'releaseId': 'JdyS5RoWxQk57twFG9Im', 'accountsFrom': 'accounts', 'accounts': ['KQXPt5wwslHavxEWlJJ7'], 'to': {'type': 'groups', 'ids': ['120363409772085182']},
                              'data': {'messages': [vid(f'[PRÉVIA · {q:%Hh%M} · {rot} · {nome} · corte do Matheus]\n\n{t}')]}}).get('id')
    time.sleep(4)
    if o == 'exc':
        r['acoes'] = [Q.post({'releaseId': Q.REL_EXC, 'accountsFrom': 'accounts', 'accounts': [Q.C1410], 'to': {'type': 'groups', 'ids': Q.GIDS_EXC}, 'data': {'messages': [vid(t)]}, 'scheduledTo': iso(q),
                              'options': {'shippingSpeed': 'custom', 'customShippingSpeed': {'min': 40, 'max': 70}, **MEN}}).get('id')]
    else:
        r['acoes'] = []
        for conta, rid, nm, gids, opt in Z.alvos(h, False):
            r['acoes'].append(Q.post({'releaseId': rid, 'accountsFrom': 'accounts', 'accounts': [conta], 'to': {'type': 'groups', 'ids': gids}, 'data': {'messages': [vid(t)]}, 'options': {**opt, **MEN}, 'scheduledTo': iso(q)}).get('id')); time.sleep(6)
    R[k] = r; salva(); print(k, r, flush=True); time.sleep(4)
