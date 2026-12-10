"""tipo: script · atualizado: 2026-12-10
Cortes da live de 09/12 (Arthur, Slack 10/12 15h19–15h21), ordem do Marcos 17h35: "envie esses dando um tempo de 5 minutos".
17h45 corte 10 · 17h51 corte 02 · 17h57 corte 06 · 18h45 corte 08 (≥5 min das peças já agendadas; depoimentos mantidos).
Públicos: grupos do Seminário (0541, link -g), antigos da Elaine (0541, -ga), antigos do Prof. Marcio (1410, release LHJP, -gm).
  --links | --teste | --agendar     Registro ~/.local/share/sem-07/n4-cortes.json"""
import json, os, sys, time, urllib.request
sys.dont_write_bytecode = True; H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H); sys.path.insert(0, H + '/..')
import envio as E
sys.argv = [sys.argv[0], 'x'] + sys.argv[1:]
REGF = E.LS + 'n4-cortes.json'; R = json.load(open(REGF)) if os.path.exists(REGF) else {}
def salva(): json.dump(R, open(REGF, 'w'), indent=1)
U = 'https://storage.sendflow.pro/temp/sendapi-uploads/Aio89bRO1kRK04YffONkJaYGWe73/'
YT = 'https://youtube.com/live/KLq6m5bflKA'; C1410 = '2a8oyMqu4Gd99qnPSEnw'; LHJP = 'LHJPvvC17tbOtjqc7za4'
D = [
 ('17:45', U + '6b896632-4995-4c1e-a40b-45afa462a2b3/sem07-corte-10-reunioes.mp4', 'reunioes-de-escola-n4',
  'Quantas reuniões de escola você perdeu para construir o que tem hoje? Às 19h30, eu te mostro como proteger o que custou tudo isso: {}',
  'Quantas reuniões de escola você perdeu para construir o que tem hoje? Às 19h30, a Dra. Elaine mostra como proteger o que custou tudo isso: {}'),
 ('17:51', U + 'bdae9d32-2b16-4580-bb12-da8bd6dfa553/sem07-corte-02-rafael.mp4', 'caso-rafael-n4',
  'Esse é o caso do Rafael, cliente do meu escritório. Os pais dele compraram um apartamento por 250 mil reais, que valia um milhão e meio quando eles faleceram, e no inventário ele perdeu mais de 600 mil reais. Hoje, às 19h30, eu te mostro como a sua família pode sair desse caminho: {}',
  'Esse é o caso do Rafael, cliente do escritório da Dra. Elaine: os pais compraram um apartamento por 250 mil reais, que valia um milhão e meio quando eles faleceram, e no inventário ele perdeu mais de 600 mil reais. Hoje, às 19h30, a Dra. Elaine mostra como evitar isso: {}'),
 ('17:57', U + '8af291e1-0d6d-4375-8483-b530941adea4/sem07-corte-06-testamento.mp4', 'testamento-nao-resolve-n4',
  'Muita gente acredita que o testamento resolve. Não resolve: o filho vai ter que fazer o inventário do mesmo jeito. Hoje, às 19h30, eu te mostro o que resolve: {}',
  'Muita gente acredita que o testamento resolve, mas o filho vai ter que fazer o inventário do mesmo jeito. Hoje, às 19h30, a Dra. Elaine mostra o que resolve: {}'),
 ('18:45', U + '30fbc8a9-81f2-4602-8ec9-1d1923304214/sem07-corte-08-depois.mp4', 'ano-que-vem-eu-resolvo-n4',
  '"Ano que vem eu resolvo." Quem deixa para depois não economiza nada, só passa a conta para os filhos. Hoje, às 19h30, eu te espero: {}',
  '"Ano que vem eu resolvo." Quem deixa para depois não economiza nada, só passa a conta para os filhos. Hoje, às 19h30, com a Dra. Elaine: {}'),
]
LK = R.setdefault('links', {})
def lk(s): return E.L(s) if LK.get(s) else YT
def m(v, t, s): return [{'type': 'videoMessage', 'message': {'video': {'url': v}, 'caption': t.format(lk(s))}}]
a = sys.argv[2:]
if '--links' in a:
    WH = {'Api-Authorization': open(os.path.expanduser('~/.config/switchy/api_key')).read().strip(), 'Content-Type': 'application/json', 'User-Agent': 'mensageria'}
    for h, v, b, te, tm in D:
        for k in ('g', 'ga', 'gm'):
            s = f'{b}-{k}'; med = 'grupo' if k == 'g' else 'grupo-antigo'
            bd = {'link': {'domain': E.DOM, 'id': s, 'url': f'https://www.youtube.com/watch?v=KLq6m5bflKA&utm_source=sendflow&utm_medium={med}&utm_campaign=sem-07-2026-12&utm_content={s}', 'title': f'sem-07 · dia 4 · corte · {s}', 'tags': ['sem-07-2026-12', 'cpl-4']}}
            try: urllib.request.urlopen(urllib.request.Request('https://api.switchy.io/v1/links/create', json.dumps(bd).encode(), WH), timeout=60).read(); LK[s] = 1; print('ok', s)
            except Exception as e: print(s, e)
            salva(); time.sleep(.4)
if '--teste' in a:
    for h, v, b, te, tm in D:
        k = 'teste-' + b
        if k in R: continue
        cap = f'— TESTE {h} · corte da live · grupos do Seminário e antigos da Elaine (0541) —\nObs.: atuais levam o link {lk(b+"-g")}, antigos da Elaine {lk(b+"-ga")}. Antigos do Prof. Marcio (1410) levam o mesmo vídeo com o texto:\n\n' + tm.format(lk(b + '-gm')) + '\n\n— texto dos grupos do Seminário abaixo —\n\n' + te.format(lk(b + '-g'))
        R[k] = E.envio(E.CONT, E.CONT_G, [{'type': 'videoMessage', 'message': {'video': {'url': v}, 'caption': cap}}], lento=False); salva(); print(k, R[k], flush=True); time.sleep(6)
if '--agendar' in a:
    import proposta as PR
    pl = PR.plano_elaine()
    for h, v, b, te, tm in D:
        if not E.futuro(h, 2): print(h, 'perto demais'); continue
        if f'{b}-sem' not in R: R[f'{b}-sem'] = E.envio(E.REL, E.GRUPOS, m(v, te, b + '-g'), E.iso(h)); salva(); print(b, 'sem', R[f'{b}-sem'], flush=True); time.sleep(4)
        for rel, gids in pl.items():
            k = f'{b}-ela-{rel}'
            if k in R: continue
            bd = {'releaseId': rel, 'accountsFrom': 'accounts', 'accounts': [E.C0541], 'to': {'type': 'groups', 'ids': gids}, 'data': {'messages': m(v, te, b + '-ga')}, 'scheduledTo': E.iso(h),
                  'options': {'shippingSpeed': 'custom', 'customShippingSpeed': {'min': 15, 'max': 30}, 'customChunkSize': 20, 'customChunkIntervalRange': {'min': 1, 'max': 2}}}
            R[k] = E.sf('actions/send-messages', bd).get('id'); salva(); print(k, R[k], flush=True); time.sleep(4)
        k = f'{b}-mar-1410'
        if k not in R:
            bd = {'releaseId': LHJP, 'accountsFrom': 'accounts', 'accounts': [C1410], 'to': {'type': 'release', 'ids': [LHJP]}, 'data': {'messages': m(v, tm, b + '-gm')}, 'scheduledTo': E.iso(h),
                  'options': {'shippingSpeed': 'custom', 'customShippingSpeed': {'min': 30, 'max': 50}}}
            R[k] = E.sf('actions/send-messages', bd).get('id'); salva(); print(k, R[k], flush=True); time.sleep(4)
