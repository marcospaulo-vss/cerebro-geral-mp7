"""tipo: script · atualizado: 2026-12-14
Agenda a régua "A holding familiar acabou em 2026" (webinário 15/12) aprovada pelo Marcos Paulo em 14/12 ~16h35 ("vamos enviar... agendar o restante").
Peças: pecas2027.json (node dump2027.js), GIFs: ../artes/gif2027/<g>.mp4. Teste de cada horário no Contingência pelo 1223, 10 min antes (pedido dele).
  web: grupo do webinário (Segredos #1 e #2) pelo 6247 · ht: grupos do HT que viraram webinário (6 grupos) pelo 1410 · ant: 48 grupos antigos pelo 5975.
Troca de nome e foto vão à parte (update-group-subject/picture). Uso: python3 -I agenda2027.py [--agendar]. Registro: ~/.local/share/segredos/agenda2027.json"""
import json, os, sys, time, subprocess, urllib.request, urllib.error
D = os.path.dirname(os.path.abspath(__file__)); K = open(os.path.expanduser('~/.config/sendflow/api_key')).read().strip()
H = {'Authorization': 'Bearer ' + K, 'Content-Type': 'application/json', 'User-Agent': 'curl/8.7.1', 'Accept': '*/*'}
C1410, C5975, C6247, C1223 = '2a8oyMqu4Gd99qnPSEnw', 'dv3aXpXXjcVZoYyvcRSU', 'vVoude95IiyDikOvb9fI', 'peZRMKfq0y2dnscMCJ9Q'
CONT, CONT_G = 'JdyS5RoWxQk57twFG9Im', ['120363409772085182']
ANT = '1TiErT1XooO9vVkQpq1x'
ANT_G = json.load(open(os.path.join(D, 'antigos48.json')))
ALVO = {'web': ('S5gRfEwZzq16llZtn21E', C6247, ['120363433523170999', '120363432972068040'], 'grupo do webinário (6247)'),
        'ht': ('Ug2JIHCOL37YrulCTRbb', C1410, ['120363413964787443', '120363431544062344', '120363431542718993', '120363430746984717', '120363433512505253', '120363413880533240'], 'grupos do HT (1410)'),
        'ant': (ANT, C5975, ANT_G, 'grupos antigos (5975)')}
REG = os.path.expanduser('~/.local/share/segredos/agenda2027.json'); R = json.load(open(REG)) if os.path.exists(REG) else {}
def salva(): json.dump(R, open(REG, 'w'), indent=1, ensure_ascii=False)
def req(m, u, b=None):
    for _ in range(5):
        q = urllib.request.Request('https://sendflow.pro/sendapi/' + u, data=json.dumps(b).encode() if b is not None else None, headers=H, method=m)
        try: r = json.loads(urllib.request.urlopen(q, timeout=120).read())
        except urllib.error.HTTPError as e:
            t = e.read().decode()
            if 'blocked' in t: sys.exit('CHAVE BLOQUEADA: ' + t[:200])
            try: r = json.loads(t)
            except Exception: return {'erro': e.code, 'msg': t[:300]}
        if r.get('code') != 'rate-limit-exceeded': return r
        time.sleep(min(90, (r.get('retryAfterMs') or 30000) / 1000 + 3))
    return r
def url(g):
    U = R.setdefault('urls', {})
    if g not in U:
        d = req('POST', 'media/upload-url', {'fileName': f'web2027_{g}.mp4', 'contentType': 'video/mp4'}); up = d.get('uploadUrl') or d.get('data', {}).get('uploadUrl')
        U[g] = json.loads(subprocess.run(['curl', '-s', '-X', 'PUT', '-H', 'Content-Type: application/octet-stream', '--data-binary', '@' + os.path.join(D, '..', 'artes', 'gif2027', g + '.mp4'), up], capture_output=True, text=True).stdout)['data']['url']; salva()
    return U[g]
def msg(p, txt=None, men=True):
    o = {'options': {'mentionAllParticipants': True, 'mentionAllSkipAdmins': True}} if men else {}
    if p.get('tipo') == 'poll': return {'type': 'pollMessage', 'message': {'poll': {'name': p['t'], 'values': p['ops'], 'selectableCount': 1}}, **o}
    return {'type': 'videoMessage', 'message': {'video': {'url': url(p['g'])}, 'gifPlayback': True, 'caption': txt or p['t']}, **o}
def menos(d, h, m):
    hh, mm = map(int, h.split(':')); t = hh * 60 + mm - m; return f'{t // 60:02d}:{t % 60:02d}'
def iso(d, h): return f'2026-12-{d[:2]}T{h}:00-03:00'
P = json.load(open(os.path.join(D, 'pecas2027.json')))
if __name__ == '__main__':
    so = sys.argv[sys.argv.index('--so') + 1].split(',') if '--so' in sys.argv else None
    agora = time.strftime('%d/%m %H:%M')
    slots = {}
    for trilha in ('web', 'ht', 'ant'):
        for p in P[trilha]:
            if p.get('tipo') == 'nome': continue
            if so and p['id'] not in so: continue
            slots.setdefault((p['d'], p['h']), []).append((trilha, p))
    for (d, h) in sorted(slots, key=lambda x: (x[0][3:] + x[0][:2], x[1])):
        if f'{d[3:]}{d[:2]} {h}' <= time.strftime('%m%d %H:%M'): print(d, h, 'já passou, pulei'); continue
        itens = slots[(d, h)]; th = menos(d, h, 10)
        print(d, h, [(t, p['id']) for t, p in itens])
        if '--agendar' not in sys.argv: continue
        kt = f'teste {d} {h}'
        if kt not in R and f'{d[3:]}{d[:2]} {th}' > time.strftime('%m%d %H:%M'):
            ms = [msg(p, f'[TESTE 10 min · {d} {h} · {ALVO[t][3]} · {p["id"]}]\n\n{p["t"]}', men=False) if p.get('tipo') != 'poll' else msg(p, men=False) for t, p in itens]
            r = req('POST', 'actions/send-messages', {'releaseId': CONT, 'accountsFrom': 'accounts', 'accounts': [C1223], 'to': {'type': 'groups', 'ids': CONT_G},
                    'data': {'messages': ms}, 'options': {'shippingSpeed': 'custom', 'customShippingSpeed': {'min': 3, 'max': 6}}, 'scheduledTo': iso(d, th)})
            R[kt] = {'id': r.get('id') or str(r), 'quando': iso(d, th)}; salva(); print('  teste', R[kt]['id'], th); time.sleep(3)
        for t, p in itens:
            k = f'{p["id"]}@{t}'
            if k in R: continue
            rel, conta, gids, nome = ALVO[t]
            r = req('POST', 'actions/send-messages', {'releaseId': rel, 'accountsFrom': 'accounts', 'accounts': [conta], 'to': {'type': 'groups', 'ids': gids},
                    'data': {'messages': [msg(p)]}, 'options': {'shippingSpeed': 'custom', 'customShippingSpeed': {'min': 15, 'max': 30}, 'customChunkSize': 10, 'customChunkIntervalRange': {'min': 1, 'max': 2}}, 'scheduledTo': iso(d, h)})
            R[k] = {'id': r.get('id') or str(r), 'quando': iso(d, h), 'grupos': len(gids)}; salva(); print('  ', k, R[k]['id'], flush=True); time.sleep(3)
