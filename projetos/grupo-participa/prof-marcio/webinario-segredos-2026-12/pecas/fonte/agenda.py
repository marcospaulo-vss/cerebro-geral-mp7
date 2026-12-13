"""tipo: script · atualizado: 2026-12-12
Agenda as peças do webinário (pecas.py) nos grupos de verdade, cada uma com teste no Contingência 5 min antes (pelo 1223).
Ordem do Marcos Paulo 12/12 ~21h25 ("Pode sim"), depois da prévia. Mencionar todos (sem admins), como no HT34.
  Meteórico (1410): campanhas "meteorico 1" (A PORTA DO ITBI, 4 grupos) e "meteorico 2" (Holding em 2027 #1 e #3).
  Antigos (5975): campanha "[holding-total-2026-11] Segredos da Holding Familiar · antigos", 48 grupos, por GID.
Fora: SM11, SM12, SM13 (sem o link da sala) e SA06 (opcional, decisão do Arthur).
Uso: --agendar   (registro em ~/.local/share/segredos/agenda.json, não repete o que já foi agendado)"""
import json, os, sys, time, urllib.request, urllib.error
sys.dont_write_bytecode = True; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import pecas as P
K = open(os.path.expanduser('~/.config/sendflow/api_key')).read().strip()
C1410, C5975, C1223 = '2a8oyMqu4Gd99qnPSEnw', 'dv3aXpXXjcVZoYyvcRSU', 'peZRMKfq0y2dnscMCJ9Q'
CONT, CONT_G = 'JdyS5RoWxQk57twFG9Im', ['120363409772085182']
MET = [('Ug2JIHCOL37YrulCTRbb', ['120363413964787443', '120363431544062344', '120363431542718993', '120363430746984717']),
       ('m6HQ3OAKjLpb76KUYgwV', ['120363433512505253', '120363413880533240'])]
ANT = ('1TiErT1XooO9vVkQpq1x', ['120363171297214267', '120363150166020114', '120363167585104663', '120363146757277803', '120363162295030459', '120363147101757155',
       '120363179776743743', '120363162659051842', '120363165272139314', '120363151841325082', '120363180930341571', '120363151106922328', '120363146555209591',
       '120363165075846343', '120363166059721552', '120363164890809457', '120363163217042875', '120363146121606983', '120363148672178539', '120363151482428607',
       '120363180856138806', '120363164799527462', '120363162645695110', '120363165516639181', '120363149249975036', '120363160971815750', '120363145561903464',
       '120363164491470978', '120363144647149951', '120363183335739365', '120363165151677611', '120363163411218638', '120363401045858384', '120363144681197744',
       '120363165216956308', '120363162764702808', '120363169153952175', '120363164941912212', '120363163987869316', '120363149056497564', '120363146381337484',
       '120363146878104500', '120363151153787812', '120363149119565839', '120363162888856102', '120363149281457060', '120363148437946158', '120363162884695132'])
FORA = {'SM11', 'SM12', 'SM13', 'SA06'}
HORA = {'SM01': '21:39', 'SM02': '21:54'}  # sábado à noite, depois da troca de nome/foto/descrição (21h29)
MEN = {'mentionAllParticipants': True, 'mentionAllSkipAdmins': True}
OPT = {'shippingSpeed': 'custom', 'customShippingSpeed': {'min': 15, 'max': 30}, 'customChunkSize': 10, 'customChunkIntervalRange': {'min': 1, 'max': 2}}
REG = os.path.expanduser('~/.local/share/segredos/agenda.json')

def post(b):
    for _ in range(4):
        r = urllib.request.Request('https://sendflow.pro/sendapi/actions/send-messages', json.dumps(b).encode(),
                                   {'Authorization': 'Bearer ' + K, 'Content-Type': 'application/json', 'User-Agent': 'curl/8.7.1', 'Accept': '*/*'}, method='POST')
        try: return json.loads(urllib.request.urlopen(r, timeout=120).read())
        except urllib.error.HTTPError as e:
            t = e.read().decode()[:300]
            if e.code in (403, 429) and 'rate' in t: print('limite, espero 65 s', flush=True); time.sleep(65); continue
            if 'blocked' in t: print('CHAVE BLOQUEADA, parei:', t); sys.exit(1)
            print('ERRO', e.code, t); sys.exit(1)
    sys.exit('limite repetido, parei')

def iso(d, h):
    hh, mm = map(int, h.split(':')); dd = int(d[:2])
    return f'2026-12-{dd:02d}T{hh:02d}:{mm:02d}:00-03:00'
def menos5(d, h):
    hh, mm = map(int, h.split(':')); t = hh * 60 + mm - 5
    return d, f'{t // 60:02d}:{t % 60:02d}'

def plano():
    for c, (d, ha, he, pub, tit, t) in P.P.items():
        if c in FORA or P.falta(t): continue
        he = HORA.get(c, he)
        alvos = [(C1410, rid, g) for rid, g in MET] if pub == P.M else [(C5975, ANT[0], ANT[1])]
        yield c, d, he, pub, tit, t, alvos

if __name__ == '__main__':
    os.makedirs(os.path.dirname(REG), exist_ok=True)
    R = json.load(open(REG)) if os.path.exists(REG) else {}
    for c, d, he, pub, tit, t, alvos in plano():
        quem = 'grupos do Meteórico (1410)' if pub == P.M else 'grupos antigos (5975)'
        print(c, d, he, quem, len(alvos), 'ação(ões)')
        if '--agendar' not in sys.argv: continue
        if 'teste-' + c not in R:
            dt, ht = menos5(d, he)
            m = {'type': 'extendedTextMessage', 'message': {'text': f'[TESTE 5 min · {c} · {d} {he.replace(":", "h")} · {quem} · {tit}]\n\n{t}'}}
            r = post({'releaseId': CONT, 'accountsFrom': 'accounts', 'accounts': [C1223], 'to': {'type': 'groups', 'ids': CONT_G},
                      'data': {'messages': [m]}, 'scheduledTo': iso(dt, ht)})
            R['teste-' + c] = {'id': r.get('id'), 'quando': iso(dt, ht)}; json.dump(R, open(REG, 'w'), indent=1); time.sleep(4)
        for conta, rid, gids in alvos:
            k = f'{c}-{rid}'
            if k in R: continue
            m = {'type': 'extendedTextMessage', 'message': {'text': t}, 'options': MEN}
            r = post({'releaseId': rid, 'accountsFrom': 'accounts', 'accounts': [conta], 'to': {'type': 'groups', 'ids': gids},
                      'data': {'messages': [m]}, 'options': OPT, 'scheduledTo': iso(d, he)})
            R[k] = {'id': r.get('id'), 'quando': iso(d, he), 'grupos': len(gids)}; json.dump(R, open(REG, 'w'), indent=1)
            print('  ', k, r.get('id'), flush=True); time.sleep(4)
