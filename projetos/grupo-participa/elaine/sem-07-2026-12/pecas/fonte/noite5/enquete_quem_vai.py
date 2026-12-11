"""tipo: script · atualizado: 2026-12-11
Z07 · enquete "quem vai estar hoje no Zoom" + link do Zoom (pedido do Marcos 11/12 15h4x), grupos atuais (0541) e 47 antigos da Elaine (0541, por GID).
Uso: python3 -I enquete_quem_vai.py links | teste | envio HH:MM"""
import sys, os, json, time, urllib.request
sys.dont_write_bytecode = True; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); sys.argv, a = sys.argv[:1] + ['--nada'], sys.argv[1:]
import envio as E, pecas as P
SW = {'Api-Authorization': open(os.path.expanduser('~/.config/switchy/api_key')).read().strip(), 'Content-Type': 'application/json', 'User-Agent': 'mensageria'}
def j(u, b, m='POST'): return json.loads(urllib.request.urlopen(urllib.request.Request(u, json.dumps(b).encode(), SW, method=m), timeout=60).read())
def ver(ids): return {l['id']: l for l in j('https://graphql.switchy.io/v1/graphql', {'query': 'query($i:[String!]){links(where:{domain:{_eq:"%s"},id:{_in:$i}}){id uniq url clicks}}' % P.DOM, 'variables': {'i': ids}})['data']['links']}
SG, SA = 'zoom-quem-vai-g', 'zoom-quem-vai-ga'
CAP = ("*Hoje, às 17h, eu vou estar ao vivo no Zoom para responder as suas dúvidas.*\n"
       "Pode perguntar sobre tudo: o que eu mostrei no Seminário, o seu caso, a sua família, a holding, o inventário.\n\n"
       "👉 Link do encontro: {L}\n\n"
       "Me conta aqui embaixo: você vai estar comigo hoje? 👇")
POLL = {'name': 'Você vai estar no Zoom hoje às 17h?', 'values': ['Sim, eu vou estar lá!', 'Vou tentar entrar', 'Hoje não consigo'], 'selectableCount': 1}
def msgs(slug):
    v = E.M['sem_07_n5_z01b.mp4']
    return [{'type': 'videoMessage', 'message': {'video': {'url': v}, 'gifPlayback': True, 'caption': CAP.replace('{L}', P.L(slug))}}, {'type': 'pollMessage', 'message': {'poll': POLL}}]
for t in (CAP,): assert ' aula' not in t.lower() and 'frente a frente' not in t.lower() and 'replay' not in t.lower()
if 'links' in a:
    zoom = ver(['zoom-falta-1-hora-g'])['zoom-falta-1-hora-g']['url']; ja = ver([SG, SA])
    for s in (SG, SA):
        if s not in ja: j('https://api.switchy.io/v1/links/create', {'link': {'domain': P.DOM, 'id': s, 'url': zoom, 'title': f'sem-07 · Dia 5 · Z07 enquete quem vai · {s}', 'tags': ['sem-07-2026-12', 'dia-5']}}); time.sleep(.5)
    print({k: v['url'][:40] for k, v in ver([SG, SA]).items()})
if 'teste' in a:
    m = [{'type': 'extendedTextMessage', 'message': {'text': '— TESTE Z07 · enquete quem vai no Zoom · grupos atuais (link -g) —'}}] + msgs(SG) + \
        [{'type': 'extendedTextMessage', 'message': {'text': '— TESTE Z07 · versão dos 47 grupos antigos da Elaine (link -ga) —'}}] + msgs(SA)
    print('teste', E.envio(E.CONT, E.CONT_G, m, lento=True, opt={'shippingSpeed': 'custom', 'customShippingSpeed': {'min': 5, 'max': 8}}))
if 'envio' in a:
    h = a[a.index('envio') + 1]; r = E.R.setdefault('z07', {})
    if 'atuais' not in r: r['atuais'] = E.envio(E.REL, E.GRUPOS, msgs(SG), E.iso(h)); E.salva(); print('atuais', r['atuais'])
    MP = json.load(open(os.path.expanduser('~/.local/share/sem07-mql/grupos_mapa.json'))); adm = {g['gid']: g['admins'] for v in MP.values() for g in v}; plano = {}
    for x in json.load(open(E.LS + 'artes-grupos/plano.json')):
        if x['pub'] == 'elaine':
            for g in x['gids']:
                if '0541' in adm.get(g, []): plano.setdefault(x['release'], []).append(g)
    for rel, gids in plano.items():
        if rel in r: continue
        time.sleep(4); r[rel] = {'grupos': len(gids), 'acao': E.envio(rel, gids, msgs(SA), E.iso(h), opt={'shippingSpeed': 'custom', 'customShippingSpeed': {'min': 15, 'max': 30}, 'customChunkSize': 20, 'customChunkIntervalRange': {'min': 1, 'max': 2}})}
        E.salva(); print(rel, r[rel], flush=True)
