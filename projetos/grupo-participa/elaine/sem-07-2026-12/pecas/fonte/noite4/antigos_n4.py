"""tipo: script · atualizado: 2026-12-10
Grupos antigos no Dia 4 (nova oportunidade), mesmo modelo dos grupos do Seminário (GIF por horário + texto), ordem do Marcos Paulo 10/12 14h20.
Elaine (47 grupos, 0541 por GID) e Prof. Marcio (114 grupos, campanhas Aza66 e LHJP, pelo 6247). A linha do link (🔗) vira o convite para o grupo do
Seminário com link próprio: -ga (Elaine) e -gm (Marcio); o destino troca para a live quando sair o link da transmissão.
  --links | --teste | --agora | --agendar      Registro ~/.local/share/sem-07/n4-envio.json (chave antigos/antigos_m)."""
import json, os, sys, time, re
sys.dont_write_bytecode = True; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)) + '/..')
import envio as E, pecas as P
ELA = ['G071', 'G073', 'G074', 'G077', 'G078']            # G068 (10h48), G072 e G076 já agendados antes
MAR_AGORA = ['G068']; MAR = ['G071', 'G072', 'G073', 'G074', 'G076', 'G077', 'G078']
C6247 = 'vVoude95IiyDikOvb9fI'; RELS_M = ['Aza66b4GAbVYCmkUn36d', 'LHJPvvC17tbOtjqc7za4']
GM = 'nova-oportunidade-gm'
def m(i, suf):
    u = E.L(E.SLUGS['ga'] if suf == 'ga' else GM)
    if i in P.ENQ: return E.msgs(i)
    t = P.GRUPO[i][1](); t2 = re.sub(r'^🔗 .*$', '🔗 Para receber o link de acesso, entre no grupo do Seminário: ' + u, t, flags=re.M); assert u in t2, i
    return [{'type': 'videoMessage', 'message': {'video': {'url': E.VID[i]}, 'gifPlayback': True, 'caption': t2}}]
a = sys.argv[1]
if a == '--links':
    import urllib.request
    WK = open(os.path.expanduser('~/.config/switchy/api_key')).read().strip()
    b = {'link': {'domain': E.DOM, 'id': GM, 'url': f'{P.GRUPO_LINK}?utm_source=sendflow&utm_medium=grupo-antigo&utm_campaign=sem-07-2026-12&utm_content={GM}', 'title': f'sem-07 · dia 4 · antigos marcio · {GM}', 'tags': ['sem-07-2026-12', 'cpl-4']}}
    try: print(urllib.request.urlopen(urllib.request.Request('https://api.switchy.io/v1/links/create', json.dumps(b).encode(), {'Api-Authorization': WK, 'Content-Type': 'application/json', 'User-Agent': 'mensageria'}), timeout=60).read()[:200])
    except Exception as e: print('links', e)
elif a == '--teste':
    t = [{'type': 'extendedTextMessage', 'message': {'text': '*TESTE · grupos antigos · Dia 4*\nElaine (0541, link -ga): ' + ', '.join(f'{i} {P.HORA(i) if hasattr(P,"HORA") else ""}' for i in ELA) + '\nProf. Marcio (6247, link -gm): G068 agora + ' + ', '.join(MAR)}}]
    for i in sorted(set(ELA + MAR_AGORA + MAR), key=lambda x: (P.ENQ.get(x) or P.GRUPO[x])[0]):
        t += [{'type': 'extendedTextMessage', 'message': {'text': f'— {i} · {(P.ENQ.get(i) or P.GRUPO[i])[0]} · versão -gm (Marcio) —'}}] + m(i, 'gm')
    print('teste', E.envio(E.CONT, E.CONT_G, t, lento=False))
elif a in ('--agora', '--agendar'):
    r = E.R.setdefault('antigos_m', {}); re_ = E.R.setdefault('antigos', {})
    def mar(i, h):
        for rel in RELS_M:
            k = f'{i}-{rel}'
            if k in r: print('já', k); continue
            b = {'releaseId': rel, 'accountsFrom': 'accounts', 'accounts': [C6247], 'to': {'type': 'release', 'ids': [rel]}, 'data': {'messages': m(i, 'gm')},
                 'options': {'shippingSpeed': 'custom', 'customShippingSpeed': {'min': 30, 'max': 50}}, **({'scheduledTo': E.iso(h)} if h else {})}
            r[k] = {'hora': h or 'agora ' + time.strftime('%H:%M'), 'acao': E.sf('actions/send-messages', b).get('id')}; E.salva(); print(k, r[k], flush=True); time.sleep(6)
    if a == '--agora':
        for i in MAR_AGORA: mar(i, None)
    else:
        for i in MAR:
            h = (P.ENQ.get(i) or P.GRUPO[i])[0]
            if E.futuro(h): mar(i, h)
            else: print(i, 'perto demais')
        M = json.load(open(os.path.expanduser('~/.local/share/sem07-mql/grupos_mapa.json'))); adm = {g['gid']: g['admins'] for v in M.values() for g in v}
        plano = {}
        for x in json.load(open(E.LS + 'artes-grupos/plano.json')):
            if x['pub'] == 'elaine':
                for g in x['gids']:
                    if '0541' in adm.get(g, []): plano.setdefault(x['release'], []).append(g)
        for i in ELA:
            h = (P.ENQ.get(i) or P.GRUPO[i])[0]
            if not E.futuro(h): print(i, 'perto demais'); continue
            for rel, gids in plano.items():
                k = f'{i}-{rel}'
                if k in re_: print('já', k); continue
                b = {'releaseId': rel, 'accountsFrom': 'accounts', 'accounts': [E.C0541], 'to': {'type': 'groups', 'ids': gids}, 'data': {'messages': m(i, 'ga')}, 'scheduledTo': E.iso(h),
                     'options': {'shippingSpeed': 'custom', 'customShippingSpeed': {'min': 15, 'max': 30}, 'customChunkSize': 20, 'customChunkIntervalRange': {'min': 1, 'max': 2}}}
                re_[k] = {'hora': h, 'grupos': len(gids), 'acao': E.sf('actions/send-messages', b).get('id')}; E.salva(); print(k, re_[k], flush=True); time.sleep(5)
