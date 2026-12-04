"""Calculadora da reforma nos grupos antigos (ordem do Marcos 04/12 ~17h30). Arte vertical + legenda, link nas 3 primeiras linhas e no fim.
Grupos da Elaine (antigos, ATM, sem-atm, sem-21...) só pelo 1223 e 0541; grupos do Marcio pelos outros (1832, 6536, 2536, 6247, 5975, 1410).
Seminário atual (seminario-2026-12) fica fora: lá todos já são inscritos. Só grupos em que a conta escolhida é admin. Lento (40–70 s), uma ação por conta, em fila.
Log em ~/.local/share/sem07-mql/grupos_envio.jsonl (o que já saiu não repete). Uso: --mapa | --teste | --ver | --enviar"""
import json, os, sys, time, urllib.request, urllib.error, datetime as dt
K = open(os.path.expanduser('~/.config/sendflow/api_key')).read().strip(); W = os.path.expanduser('~/.local/share/sem07-mql')
H = {'Authorization': 'Bearer ' + K, 'Content-Type': 'application/json', 'User-Agent': 'curl/8.7.1', 'Accept': '*/*'}
ACC = {'1832': '1ZrbI7gBkvpUXpcJOGN6', '6536': 'EH5lssFywI1uCDVvS30o', '0541': 'KQXPt5wwslHavxEWlJJ7', '2536': 'Lys05PmXwAZ9nFD5f8v2', '1410': 'QShft6eZs4vm5cec64cx', '5975': 'dv3aXpXXjcVZoYyvcRSU', '1223': 'peZRMKfq0y2dnscMCJ9Q', '6247': 'vVoude95IiyDikOvb9fI'}
ELAINE = {'c4auuItNp1piWhZgZzDz': 'Antigos - Seminário de Estruturação Patrimonial', 'FuNA8RzPpAgx6lKWeNxk': 'sem-atm-27-2026-10', 'dQq8AKicYQPUZHwp6eZp': 'sem-atm-13-2026-10',
  'fRxJlO3mzh1lBIwZoKOZ': 'sem-atm-09-2026-09', 'W1pkjcjQnEms6T3llrU8': 'sem-atm-?? (1)', 'Z3D66D5H8PYmJLbAFbvX': 'sem-atm-?? (2)', 'AB3EZzQh5oJbf5yXtEvI': 'sem-21-2026-09',
  '9NLbrUkpDQ1gTdcne7tX': 'atm-21-2026-10', 'AXbsJk4udDoFiVZ4nlrX': 'atm-20-2026-09', 'CMpExtrw1nHZn3xEuMBa': 'atm-?? (1)', 'bdONTuTbmEjQM9FiY4qP': 'atm-?? (2)',
  'WrkW3mh1s7GfULKaaEVm': 'LEADS ANTIGOS - Seminário Julho', 'lcnmmFjoIIo1ETOkvWkF': '[SEMINÁRIO] INTERESSADOS NO PROXÍMO', 'y1bnXRmVNHQq2UFJ22uo': 'LIVE DIRETO AO PONTO | ELAINE'}
MARCIO = {'Aza66b4GAbVYCmkUn36d': 'Seminario Grupos Antigos - Marcio', 'LHJPvvC17tbOtjqc7za4': 'Marcio - Grupos Antigos Leads'}
CE, CM = ['1223', '0541'], ['1832', '6536', '2536', '6247', '5975', '1410']
ARTE = 'https://gist.githubusercontent.com/marcospaulo-vss/3312c56862fb4a2408f438a48d522eb0/raw/sem_07_mqlcalc_grupo.jpg'
L = 'https://o.guardioesdolegado.com.br/calc-grupo'
TXT = ('*Quanto custa hoje passar o seu patrimônio para a sua família?*\n'
       'Faça a conta em 4 itens, em menos de 1 minuto:\n👉 ' + L + '\n\n'
       'Com a reforma tributária, o imposto sobre a herança mudou: passa a ser progressivo, calculado sobre o valor de mercado dos bens, e pode chegar a 8%. '
       'Quem só descobre esse número no inventário paga sem ter escolha.\n\n'
       'A Calculadora mostra essa conta já com o que muda no seu estado. Ao usar, você fica inscrito no Seminário de Estruturação Patrimonial: 07, 08 e 09/12, às 19h30, ao vivo no YouTube.\n\n👉 ' + L)
def rq(u, b=None): return json.loads(urllib.request.urlopen(urllib.request.Request('https://sendflow.pro/sendapi/' + u, json.dumps(b).encode() if b else None, H), timeout=120).read())
def corpo(rel, conta, gids, quando=None):
    b = {'releaseId': rel, 'accountsFrom': 'accounts', 'accounts': [ACC[conta]], 'to': {'type': 'groups', 'ids': gids},
         'data': {'messages': [{'type': 'imageMessage', 'message': {'image': {'url': ARTE}, 'caption': TXT}}]}, 'options': {'shippingSpeed': 'custom', 'customShippingSpeed': {'min': 40, 'max': 70}}}
    if quando: b['scheduledTo'] = quando
    return b
modo = sys.argv[1]
if modo == '--mapa':
    S = f'{W}/grupos_mapa.json'; M = json.load(open(S)) if os.path.exists(S) else {}
    for i, (rel, nome) in enumerate({**ELAINE, **MARCIO}.items()):
        if rel in M: continue
        time.sleep(20)
        for t in range(3):
            try: d = rq(f'releases/{rel}/groups'); break
            except urllib.error.HTTPError as e: print(nome, e.code, 'espera 90 s', flush=True); time.sleep(90)
        else: print(nome, 'falhou'); continue
        g = d if isinstance(d, list) else (d.get('items') or d.get('data') or [])
        M[rel] = [{'gid': x['gid'].split('@')[0], 'susp': x.get('suspended'), 'admins': [a['number'][-4:] for a in x.get('admins') or []]} for x in g]
        print(nome, len(g), flush=True); json.dump(M, open(S, 'w'))
elif modo == '--teste':
    print(rq('actions/send-messages', corpo('JdyS5RoWxQk57twFG9Im', '1223', ['120363409772085182'])).get('id'))
else:
    M = json.load(open(f'{W}/grupos_mapa.json')); LOG = f'{W}/grupos_envio.jsonl'
    feitos = {(j['rel'], j['conta']) for j in map(json.loads, open(LOG))} if os.path.exists(LOG) else set()
    plano = {}  # (rel, conta) -> gids; reparte os grupos entre as contas do dono, alternando
    for grp, contas in ((ELAINE, CE), (MARCIO, CM)):
        n = 0
        for rel in grp:
            for x in M[rel]:
                if x['susp']: continue
                ok = [c for c in contas if c in x['admins']]
                if not ok: continue
                c = ok[n % len(ok)]; n += 1; plano.setdefault((rel, c), []).append(x['gid'])
    BR = dt.timezone(dt.timedelta(hours=-3)); ini = (dt.datetime.now(BR) + dt.timedelta(minutes=2)).replace(microsecond=0); fila = {}; tot = 0
    for (rel, c), gids in plano.items():
        q = fila.get(c, ini); fila[c] = q + dt.timedelta(seconds=60 * len(gids) + 120); tot += len(gids)
        nome = {**ELAINE, **MARCIO}[rel]; print(f'{q:%H:%M} {c} {nome}: {len(gids)} grupos' + ('  (já saiu)' if (rel, c) in feitos else ''), flush=True)
        if modo != '--enviar' or (rel, c) in feitos: continue
        r = rq('actions/send-messages', corpo(rel, c, gids, q.isoformat(timespec='seconds')))
        open(LOG, 'a').write(json.dumps({'rel': rel, 'conta': c, 'grupos': len(gids), 'quando': q.isoformat(), 'acao': r.get('id')}) + '\n'); print('   ação', r.get('id'), flush=True); time.sleep(6)
    print('total', tot, 'grupos; termina por volta de', max(fila.values()).strftime('%H:%M'))
