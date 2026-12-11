"""Grupos antigos na 3ª noite (09/12): G056 Começou (19:30) e G061 Ainda dá tempo (20:15), como na 2ª noite (G039/G044). G052 (17h) passou e ficou de fora.
Elaine (5 campanhas) só pelo 0541 (fallback 1223); Prof. Marcio (2 campanhas) pelo 6247, 6536 e 1410, alternando entre os admins. Link da página: -ga (Elaine) e -gm (Marcio).
  --mapa      lê os grupos das 7 campanhas (20 s entre chamadas) e grava ~/.local/share/sem-07/noite3-antigos-mapa.json
  --teste     manda agora no Contingência (0541) as 2 peças, versão Elaine e Marcio
  --agendar   agenda as ações (só com ordem dele). Log ~/.local/share/sem-07/antigos-n3.jsonl"""
import json, os, sys, time, urllib.request, urllib.error
sys.dont_write_bytecode = True; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import pecas as P
K = open(os.path.expanduser('~/.config/sendflow/api_key')).read().strip(); LS = os.path.expanduser('~/.local/share/sem-07/')
H = {'Authorization': 'Bearer ' + K, 'Content-Type': 'application/json', 'User-Agent': 'curl/8.7.1', 'Accept': '*/*'}
ACC = {'0541': 'KQXPt5wwslHavxEWlJJ7', '1223': 'peZRMKfq0y2dnscMCJ9Q', '6247': 'vVoude95IiyDikOvb9fI', '6536': 'EH5lssFywI1uCDVvS30o', '1410': '2a8oyMqu4Gd99qnPSEnw'}
ELAINE = ['c4auuItNp1piWhZgZzDz', 'FuNA8RzPpAgx6lKWeNxk', 'dQq8AKicYQPUZHwp6eZp', 'fRxJlO3mzh1lBIwZoKOZ', 'Z3D66D5H8PYmJLbAFbvX']
MARCIO = ['Aza66b4GAbVYCmkUn36d', 'LHJPvvC17tbOtjqc7za4']
PECAS = {'G056': '19:30', 'G061': '20:15'}; LINK = {'elaine': 'sem-ga', 'marcio': 'sem-gm'}
MAPA, LOG = LS + 'noite3-antigos-mapa.json', LS + 'antigos-n3.jsonl'
def rq(u, b=None):
    try: return json.loads(urllib.request.urlopen(urllib.request.Request('https://sendflow.pro/sendapi/' + u, json.dumps(b).encode() if b else None, H), timeout=120).read())
    except urllib.error.HTTPError as e: print('ERRO', u, e.code, e.read().decode()[:300], flush=True); return {}
def msgs(i, pub):
    t = P.texto_grupo(i).replace(P.L(P.GRUPO_TODOS[i][1]), 'https://o.guardioesdolegado.com.br/' + LINK[pub])
    assert LINK[pub] in t, (i, pub)
    return [{'type': 'videoMessage', 'message': {'video': {'url': P.video(i)}, 'gifPlayback': True, 'caption': t}}]
def corpo(rel, conta, gids, m, quando=None):
    b = {'releaseId': rel, 'accountsFrom': 'accounts', 'accounts': [ACC[conta]], 'to': {'type': 'groups', 'ids': gids}, 'data': {'messages': m},
         'options': {'shippingSpeed': 'custom', 'customShippingSpeed': {'min': 40, 'max': 70}}}
    if quando: b['scheduledTo'] = quando
    return b
def plano():
    M = json.load(open(MAPA)); out = []
    for pub, rels, contas in (('elaine', ELAINE, ['0541', '1223']), ('marcio', MARCIO, ['6247', '6536', '1410'])):
        n = 0
        for rel in rels:
            por = {}
            for x in M.get(rel, []):
                if x['susp']: continue
                ok = [c for c in contas if c in x['admins']]
                if not ok: continue
                c = ok[0] if pub == 'elaine' else ok[n % len(ok)]; n += 1; por.setdefault(c, []).append(x['gid'])
            out += [(pub, rel, c, g) for c, g in por.items()]
    return out
modo = sys.argv[1]
if modo == '--mapa':
    M = json.load(open(MAPA)) if os.path.exists(MAPA) else {}
    for rel in ELAINE + MARCIO:
        if M.get(rel): continue
        for t in range(4):
            d = rq(f'releases/{rel}/groups')
            if d: break
            time.sleep(75)
        g = d if isinstance(d, list) else (d.get('items') or d.get('data') or [])
        M[rel] = [{'gid': x['gid'].split('@')[0], 'susp': x.get('suspended'), 'admins': [a['number'][-4:] for a in x.get('admins') or []]} for x in g]
        print(rel, len(g), flush=True); json.dump(M, open(MAPA, 'w')); time.sleep(65)
    for p in plano(): print(p[0], p[1], p[2], len(p[3]))
elif modo == '--teste':
    m = [{'type': 'extendedTextMessage', 'message': {'text': '*TESTE · grupos antigos · 3ª noite (09/12)*\nG056 19h30 e G061 20h15, versão Elaine (-ga) e Prof. Marcio (-gm).'}}]
    for i in PECAS:
        for pub in LINK: m += [{'type': 'extendedTextMessage', 'message': {'text': f'— {i} · {PECAS[i]} · antigos {pub} —'}}] + msgs(i, pub)
    print('teste', rq('actions/send-messages', corpo('JdyS5RoWxQk57twFG9Im', '0541', ['120363409772085182'], m)).get('id'))
elif modo == '--agendar':
    feitos = {(j['peca'], j['rel'], j['conta']) for j in map(json.loads, open(LOG))} if os.path.exists(LOG) else set()
    for i, h in PECAS.items():
        for pub, rel, c, gids in plano():
            if (i, rel, c) in feitos: print('já', i, rel, c); continue
            r = rq('actions/send-messages', corpo(rel, c, gids, msgs(i, pub), f'2026-12-09T{h}:00-03:00'))
            open(LOG, 'a').write(json.dumps({'peca': i, 'pub': pub, 'rel': rel, 'conta': c, 'grupos': len(gids), 'acao': r.get('id'), 'agendado': '2026-12-09 ' + h, 'quando': time.strftime('%F %T')}) + '\n')
            print(i, h, pub, c, len(gids), r.get('id'), flush=True); time.sleep(6)
