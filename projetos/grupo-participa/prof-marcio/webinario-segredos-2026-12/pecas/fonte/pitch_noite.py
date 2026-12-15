"""tipo: script · atualizado: 2026-12-15
Envia o pitch do Holding Total (pecas_noite.PITCH) com ordem do Marcos. Texto puro, marcando todos.
Uso: python3 -I pitch_noite.py pn01 HH:MM  → teste no Contingência agora (mesmo número) + envio real no horário.
Registro em ~/.local/share/segredos/agenda_noite.json."""
import sys, time, json
import os; sys.dont_write_bytecode = True; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import agenda_noite as G, agenda2027 as A, pecas_noite as N
c, h = sys.argv[1], sys.argv[2]
if c in G.R: sys.exit(c + ' já registrado, não reenvio')
tr, quando, txt = N.PITCH[c]
def m(t, men=True):
    o = {'options': {'mentionAllParticipants': True, 'mentionAllSkipAdmins': True}} if men else {}
    return {'type': 'extendedTextMessage', 'message': {'text': t}, **o}
r = {'hora': h, 'trilha': tr, 'pitch': True}
t = A.req('POST', 'actions/send-messages', {'releaseId': A.CONT, 'accountsFrom': 'accounts', 'accounts': [G.CONTA[tr]], 'to': {'type': 'groups', 'ids': A.CONT_G},
          'data': {'messages': [m(f'[TESTE · 15/12 {h} · {G.NOME[tr]} · {c}]\n\n' + txt, False)]}, 'options': {'shippingSpeed': 'custom', 'customShippingSpeed': {'min': 3, 'max': 6}}})
r['teste'] = t.get('id') or str(t)[:200]; print('teste', r['teste'], flush=True); time.sleep(8)
r['acoes'] = []
for rel, gids in G.ALVO[tr]:
    e = A.req('POST', 'actions/send-messages', {'releaseId': rel, 'accountsFrom': 'accounts', 'accounts': [G.CONTA[tr]], 'to': {'type': 'groups', 'ids': gids},
              'data': {'messages': [m(txt)]}, 'options': {'shippingSpeed': 'custom', 'customShippingSpeed': {'min': 15, 'max': 30}, 'customChunkSize': 10, 'customChunkIntervalRange': {'min': 1, 'max': 2}}, 'scheduledTo': G.iso(h)})
    r['acoes'].append({'release': rel, 'grupos': len(gids), 'id': e.get('id') or str(e)[:200]}); time.sleep(8)
G.R[c] = r; G.salva(); print(json.dumps(r, ensure_ascii=False))
