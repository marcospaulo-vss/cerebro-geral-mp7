"""tipo: script · atualizado: 2026-12-10
Ajustes do Arthur (Slack 10/12) nas peças já agendadas do Dia 4, ordem do Marcos 17h56 ("pode agendar para enviar tudo"):
 19h27 grupos do Seminário: tira "Começou" (às 19h27 ainda não começou), "assista agora" → "entre agora".
 22h27 todos os grupos: "20% a 40%" → "cerca de 40%" (correção das 15h13).
 21h27, 21h57, 22h57 todos os grupos: corte 14, 13 e 12 no lugar do GIF, texto igual (15h21).
Recria cada ação com a mensagem nova (mesma conta, mesmos grupos, mesmo horário) e cancela a antiga. Testes antigos do Contingência cancelados; teste novo agora.
  --plano | --aplicar     Registro ~/.local/share/sem-07/n4-ajustes.json"""
import json, os, sys, time, copy, urllib.request, urllib.parse, datetime as dt
sys.dont_write_bytecode = True; H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H); sys.path.insert(0, H + '/..')
import envio as E
sys.argv = [sys.argv[0], 'x'] + sys.argv[1:]
import proposta as PR
REGF = E.LS + 'n4-ajustes.json'; R = json.load(open(REGF)) if os.path.exists(REGF) else {}
def salva(): json.dump(R, open(REGF, 'w'), indent=1)
U = 'https://storage.sendflow.pro/temp/sendapi-uploads/Aio89bRO1kRK04YffONkJaYGWe73/'
CORTE = {'21:27': U + '0563ea71-655f-41d1-aa08-c6d3eb195e9f/sem07-corte-14-sete-dias.mp4', '21:57': U + 'c97aac57-3e8e-4fa6-8ab9-1dbf5e1f45ad/sem07-corte-13-familia-unida.mp4',
         '22:57': U + '493f5192-b5fc-488c-96e0-bd45acdd465d/sem07-corte-12-agenda-fevereiro.mp4'}
C1410, LHJP = '2a8oyMqu4Gd99qnPSEnw', 'LHJPvvC17tbOtjqc7za4'
PL = PR.plano_elaine()
def g(path, **q):
    r = urllib.request.Request('https://sendflow.pro/sendapi/' + path + '?' + urllib.parse.urlencode(q), headers={'Authorization': 'Bearer ' + E.SK, 'User-Agent': 'curl/8.7.1'})
    return json.load(urllib.request.urlopen(r, timeout=60))
def lista(conta):
    out, cur = [], None
    while True:
        q = dict(accountId=conta, scheduled='true', limit=20, orderBy='scheduledTo', includeMessages='true')
        if cur: q['cursor'] = cur
        d = g('actions', **q); out += d.get('actions') or []; cur = d.get('nextCursor')
        if not cur or not d.get('actions'): return out
        time.sleep(1)
def hora(a): return (dt.datetime.fromisoformat(a['scheduledTo'].replace('Z', '+00:00')) - dt.timedelta(hours=3)).strftime('%H:%M')
def novo(h, rel, ms):
    ms = copy.deepcopy(ms); mud = []
    for m in ms:
        mm = m.get('message') or {}
        if m.get('type') != 'videoMessage': continue
        c = mm.get('caption') or ''
        if h in CORTE: mm['video']['url'] = CORTE[h]; mm.pop('gifPlayback', None); mud.append('corte')
        if h == '19:27' and rel == E.REL:
            n = c.replace('*Começou. A nova oportunidade está no ar.*\n', '').replace('Se você não assistiu ontem, assista agora.', 'Se você não assistiu ontem, entre agora.')
            assert n != c and 'Começou' not in n, c[:120]; mm['caption'] = n; mud.append('texto 19h27')
        if h == '22:27':
            n = c.replace('que pode chegar a 20% a 40% do patrimônio', 'que pode chegar a cerca de 40% do patrimônio').replace('pode levar de 20% a 40% do patrimônio', 'pode levar cerca de 40% do patrimônio')
            assert n != c and '20%' not in n, c[:160]; mm['caption'] = n; mud.append('40%')
    return ms, mud
alvo = []
NOVOS = {v['novo'] for v in R.values()}
for conta in (E.C0541, C1410):
    for a in lista(conta):
        h, rel = hora(a), a['releaseId']
        if a['id'] in NOVOS: continue
        if a['scheduledTo'][:10] not in ('2026-12-10', '2026-12-11') or h not in ('19:27', '21:27', '21:57', '22:27', '22:57', '19:22', '21:22', '21:52', '22:22', '22:52'): continue
        if rel == E.CONT and a['scheduledTo'] > '2026-12-10T21:00': alvo.append(('teste', h, a)); continue
        if h == '19:27' and rel != E.REL: continue
        if conta == E.C0541 and (rel == E.REL or rel in PL): alvo.append(('troca', h, a))
        elif conta == C1410 and rel == LHJP: alvo.append(('troca', h, a))
    time.sleep(1)
for tipo, h, a in sorted(alvo, key=lambda x: x[1]): print(tipo, h, a['releaseId'][:4], a['id'], novo(h, a['releaseId'], a['messages'])[1] if tipo == 'troca' else '')
if '--aplicar' in sys.argv[2:]:
    TESTE = [{'type': 'extendedTextMessage', 'message': {'text': '*TESTE · ajustes do Arthur · Seminário Dia 4*\nPrévia de cada peça nova (grupos do Seminário). Antigos da Elaine e do Prof. Marcio recebem o mesmo vídeo com o próprio texto.'}}]
    vistos = set()
    for tipo, h, a in sorted(alvo, key=lambda x: x[1]):
        if tipo != 'troca': continue
        k = a['id']
        if k in R: print('já', k); continue
        ms, mud = novo(h, a['releaseId'], a['messages'])
        if a['releaseId'] == E.REL:
            b = {'releaseId': E.REL, 'accountsFrom': 'accounts', 'accounts': [E.C0541], 'to': {'type': 'groups', 'ids': E.GRUPOS}, 'data': {'messages': ms}, 'scheduledTo': E.iso(h),
                 'options': {'shippingSpeed': 'custom', 'customShippingSpeed': {'min': 40, 'max': 70}}}
            if h not in vistos: vistos.add(h); TESTE += [{'type': 'extendedTextMessage', 'message': {'text': f'— {h} · {" + ".join(mud)} —'}}] + ms
        elif a['releaseId'] in PL:
            b = {'releaseId': a['releaseId'], 'accountsFrom': 'accounts', 'accounts': [E.C0541], 'to': {'type': 'groups', 'ids': PL[a['releaseId']]}, 'data': {'messages': ms}, 'scheduledTo': E.iso(h),
                 'options': {'shippingSpeed': 'custom', 'customShippingSpeed': {'min': 15, 'max': 30}, 'customChunkSize': 20, 'customChunkIntervalRange': {'min': 1, 'max': 2}}}
        else:
            b = {'releaseId': LHJP, 'accountsFrom': 'accounts', 'accounts': [C1410], 'to': {'type': 'release', 'ids': [LHJP]}, 'data': {'messages': ms}, 'scheduledTo': E.iso(h),
                 'options': {'shippingSpeed': 'custom', 'customShippingSpeed': {'min': 30, 'max': 50}}}
        nid = E.sf('actions/send-messages', b).get('id')
        if not nid: print('FALHOU', h, k); continue
        c = E.sf('actions/cancel', {'actions': [k]}); R[k] = {'novo': nid, 'hora': h, 'mud': mud, 'cancel': str(c)[:120]}; salva(); print(h, k, '→', nid, mud, str(c)[:80], flush=True); time.sleep(4)
    tst = [a['id'] for t, h, a in alvo if t == 'teste']
    if tst: print('testes antigos cancelados', E.sf('actions/cancel', {'actions': tst}))
    print('teste novo', E.envio(E.CONT, E.CONT_G, TESTE, lento=False))
