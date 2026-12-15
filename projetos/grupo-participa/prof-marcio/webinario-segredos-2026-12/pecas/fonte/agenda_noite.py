"""tipo: script · atualizado: 2026-12-15
Agenda a noite do webinário (pecas_noite.py): grupos atuais (web #1/#2 + 6 do HT) pelo 1410 numa ação por horário, 48 antigos pelo 5975 por GID.
Teste de cada peça no Contingência 5 min antes PELO MESMO NÚMERO do envio. GIFs em ../artes/gif2027b (node gif2027b.js).
Uso: python3 -I agenda_noite.py [--agendar] [--so wn01,wa01]. Registro ~/.local/share/segredos/agenda_noite.json. POST 1 a cada 8 s, para no 1º 'blocked'."""
import json, os, sys, time, subprocess, datetime as dt
sys.dont_write_bytecode = True; D = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, D)
import agenda2027 as A, pecas_noite as N
C1410, C5975 = A.C1410, A.C5975
ALVO = {'atual': [(A.ALVO['web'][0], A.ALVO['web'][2]), (A.ALVO['ht'][0], A.ALVO['ht'][2])], 'ant': [(A.ANT, A.ANT_G)]}
CONTA = {'atual': C1410, 'ant': C5975}; NOME = {'atual': 'grupos atuais do webinário e do HT (1410)', 'ant': '48 grupos antigos do Marcio (5975)'}
REG = os.path.expanduser('~/.local/share/segredos/agenda_noite.json'); R = json.load(open(REG)) if os.path.exists(REG) else {}
def salva(): json.dump(R, open(REG, 'w'), indent=1, ensure_ascii=False)
GD = os.path.join(D, '..', 'artes', 'gif2027b')
def url(g):
    U = R.setdefault('urls', {})
    if g not in U:
        d = A.req('POST', 'media/upload-url', {'fileName': f'web2027b_{g}.mp4', 'contentType': 'video/mp4'}); up = d.get('uploadUrl') or d.get('data', {}).get('uploadUrl')
        U[g] = json.loads(subprocess.run(['curl', '-s', '-X', 'PUT', '-H', 'Content-Type: application/octet-stream', '--data-binary', '@' + os.path.join(GD, g + '.mp4'), up], capture_output=True, text=True).stdout)['data']['url']; salva(); time.sleep(8)
    return U[g]
def msg(c, cap=None, men=True):
    o = {'options': {'mentionAllParticipants': True, 'mentionAllSkipAdmins': True}} if men else {}
    return {'type': 'videoMessage', 'message': {'video': {'url': url(N.P[c][2])}, 'gifPlayback': True, 'caption': cap or N.texto(c)}, **o}
def iso(h, menos=0):
    t = dt.datetime.strptime('2026-12-15 ' + h, '%Y-%m-%d %H:%M') - dt.timedelta(minutes=menos); return t.strftime('%Y-%m-%dT%H:%M:00-03:00')
if __name__ == '__main__':
    so = sys.argv[sys.argv.index('--so') + 1].split(',') if '--so' in sys.argv else None
    for c in sorted(N.P, key=lambda c: N.P[c][1]):
        tr, h = N.P[c][0], N.P[c][1]
        if so and c not in so: continue
        if c in R: continue
        falta = (dt.datetime.strptime('2026-12-15 ' + h, '%Y-%m-%d %H:%M') - dt.datetime.now()).total_seconds() / 60
        if falta < 8: print(c, h, 'perto demais, pulei', flush=True); continue
        if not os.path.exists(os.path.join(GD, N.P[c][2] + '.mp4')): print(c, 'sem GIF, pulei', flush=True); continue
        print(c, h, tr, flush=True)
        if '--agendar' not in sys.argv: continue
        r = {'hora': h, 'trilha': tr}
        if falta > 6:
            t = A.req('POST', 'actions/send-messages', {'releaseId': A.CONT, 'accountsFrom': 'accounts', 'accounts': [CONTA[tr]], 'to': {'type': 'groups', 'ids': A.CONT_G},
                      'data': {'messages': [msg(c, f'[TESTE 5 min · 15/12 {h} · {NOME[tr]} · {c}]\n\n' + N.texto(c), men=False)]},
                      'options': {'shippingSpeed': 'custom', 'customShippingSpeed': {'min': 3, 'max': 6}}, 'scheduledTo': iso(h, 5)})
            r['teste'] = t.get('id') or str(t)[:200]; time.sleep(8)
        r['acoes'] = []
        for rel, gids in ALVO[tr]:
            e = A.req('POST', 'actions/send-messages', {'releaseId': rel, 'accountsFrom': 'accounts', 'accounts': [CONTA[tr]], 'to': {'type': 'groups', 'ids': gids},
                      'data': {'messages': [msg(c)]}, 'options': {'shippingSpeed': 'custom', 'customShippingSpeed': {'min': 15, 'max': 30}, 'customChunkSize': 10, 'customChunkIntervalRange': {'min': 1, 'max': 2}}, 'scheduledTo': iso(h)})
            r['acoes'].append({'release': rel, 'grupos': len(gids), 'id': e.get('id') or str(e)[:200]}); time.sleep(8)
        R[c] = r; salva(); print('  ', c, r, flush=True)
