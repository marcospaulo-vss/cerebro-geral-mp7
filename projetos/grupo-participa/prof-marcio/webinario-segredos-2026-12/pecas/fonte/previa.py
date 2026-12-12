"""tipo: script · atualizado: 2026-12-12
Prévia do webinário no Contingência (pelo 1223), em ordem: troca de nome/foto/descrição e as 20 mensagens.
  contas    confere se o 1223 está conectado (1 chamada)
  mostrar   sobe a foto e manda a prévia"""
import json, os, sys, subprocess, urllib.request, urllib.error
sys.dont_write_bytecode = True; H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H)
import pecas as P
SK = open(os.path.expanduser('~/.config/sendflow/api_key')).read().strip()
CONTA = 'peZRMKfq0y2dnscMCJ9Q'; CONT, CONT_G = 'JdyS5RoWxQk57twFG9Im', ['120363409772085182']
FOTO = os.path.join(H, '..', 'artes', 'segredos_foto_grupo.jpg')
def sf(path, b=None, m='POST'):
    r = urllib.request.Request('https://sendflow.pro/sendapi/' + path, json.dumps(b).encode() if b is not None else None, {'Authorization': 'Bearer ' + SK, 'Content-Type': 'application/json', 'User-Agent': 'curl/8.7.1', 'Accept': '*/*'}, method=m)
    try: return json.loads(urllib.request.urlopen(r, timeout=120).read())
    except urllib.error.HTTPError as e:
        t = e.read().decode()[:300]; print('ERRO', e.code, t, flush=True); sys.exit(1)
a = sys.argv[1:]
if 'contas' in a:
    x = sf('accounts', m='GET'); x = x if isinstance(x, list) else x.get('items', x.get('data', []))
    for c in x:
        if c.get('id') == CONTA: print({k: c.get(k) for k in ('name', 'status', 'connected', 'banned', 'suspended') if k in c})
if 'mostrar' in a:
    u = sf('media/upload-url', {'fileName': 'segredos_foto_grupo.jpg', 'contentType': 'image/jpeg'})['uploadUrl']
    url = json.loads(subprocess.run(['curl', '-s', '-X', 'PUT', '-H', 'Content-Type: application/octet-stream', '--data-binary', '@' + FOTO, u], capture_output=True, text=True).stdout)['data']['url']
    tx = lambda t: {'type': 'extendedTextMessage', 'message': {'text': t}}
    m = [tx('— PRÉVIA · Webinário Segredos da Holding Familiar · ter 15/12 19h30 · grupo do Meteórico e grupos antigos, em ordem —'),
         {'type': 'imageMessage', 'message': {'image': {'url': url}, 'caption': f'[PRÉVIA · AÇÃO · sáb 12/12 agora (artefato 11h50) · grupos do Meteórico · troca de nome, foto e descrição]\n\nNOME: {P.NOME}\n\nFOTO: esta (a do grupo do webinário, 10/12). A v1 do artefato do Arthur não baixa por aqui.\n\nDESCRIÇÃO:\n{P.DESC}'}}]
    for c, (d, ha, he, pub, tit, t) in P.P.items():
        st = 'AGUARDANDO LINK DO ZOOM' if P.falta(t) else 'AGENDA'
        quem = 'grupos do Meteórico (1410)' if pub == 'Meteórico' else 'grupos antigos (5975)'
        hs = 'agora, logo depois da troca' if he == 'agora' else he.replace(':', 'h')
        m.append(tx(f'[PRÉVIA · {c} · {d} {hs} (artefato {ha.replace(":", "h")}) · {quem} · {tit} · {st}]\n\n{t}'))
    r = sf('actions/send-messages', {'releaseId': CONT, 'accountsFrom': 'accounts', 'accounts': [CONTA], 'to': {'type': 'groups', 'ids': CONT_G}, 'data': {'messages': m},
                                     'options': {'shippingSpeed': 'custom', 'customShippingSpeed': {'min': 5, 'max': 8}}})
    print('previa', r.get('id'), len(m), 'mensagens')
