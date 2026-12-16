"""tipo: script · atualizado: 2026-12-15
Pitch do Holding Total até 23h59 (PITCH2 em pecas_noite.py), com GIF (../artes/gif2027b/htNN.mp4), grupos atuais pelo 1410.
Teste no Contingência 5 min antes pelo 1410 + envio no horário. Uso: python3 -I pitch_noite2.py [--agendar] [--so ht01,ht02]."""
import os, sys, time, json, datetime as dt
sys.dont_write_bytecode = True; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import agenda_noite as G, agenda2027 as A, pecas_noite as N
so = sys.argv[sys.argv.index('--so') + 1].split(',') if '--so' in sys.argv else None
def vm(g, cap, men):
    o = {'options': {'mentionAllParticipants': True, 'mentionAllSkipAdmins': True}} if men else {}
    return {'type': 'videoMessage', 'message': {'video': {'url': G.url(g)}, 'gifPlayback': True, 'caption': cap}, **o}
for c, (h, txt) in N.PITCH2.items():
    if (so and c not in so) or c in G.R: continue
    falta = (dt.datetime.strptime('2026-12-15 ' + h, '%Y-%m-%d %H:%M') - dt.datetime.now()).total_seconds() / 60
    if falta < 7: print(c, h, 'perto demais, pulei'); continue
    if not os.path.exists(os.path.join(G.GD, c + '.mp4')): print(c, 'sem GIF, pulei'); continue
    print(c, h, flush=True)
    if '--agendar' not in sys.argv: continue
    r = {'hora': h, 'trilha': 'atual', 'pitch': True}
    t = A.req('POST', 'actions/send-messages', {'releaseId': A.CONT, 'accountsFrom': 'accounts', 'accounts': [G.C1410], 'to': {'type': 'groups', 'ids': A.CONT_G},
          'data': {'messages': [vm(c, f'[TESTE 5 min · 15/12 {h} · {G.NOME["atual"]} · {c}]\n\n' + txt, False)]}, 'options': {'shippingSpeed': 'custom', 'customShippingSpeed': {'min': 3, 'max': 6}}, 'scheduledTo': G.iso(h, 5)})
    r['teste'] = t.get('id') or str(t)[:200]; time.sleep(8)
    r['acoes'] = []
    for rel, gids in G.ALVO['atual']:
        e = A.req('POST', 'actions/send-messages', {'releaseId': rel, 'accountsFrom': 'accounts', 'accounts': [G.C1410], 'to': {'type': 'groups', 'ids': gids},
              'data': {'messages': [vm(c, txt, True)]}, 'options': {'shippingSpeed': 'custom', 'customShippingSpeed': {'min': 15, 'max': 30}, 'customChunkSize': 10, 'customChunkIntervalRange': {'min': 1, 'max': 2}}, 'scheduledTo': G.iso(h)})
        r['acoes'].append({'release': rel, 'grupos': len(gids), 'id': e.get('id') or str(e)[:200]}); time.sleep(8)
    G.R[c] = r; G.salva(); print('  ', json.dumps(r), flush=True)
