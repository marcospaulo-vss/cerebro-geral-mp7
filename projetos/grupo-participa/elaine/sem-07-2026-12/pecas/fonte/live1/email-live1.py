"""E-mails da live 1 no AC: rascunho (lista 732), teste só para marcospaulo@ e envio. Uso: python3 -I email-live1.py <email-NN> --rascunho | --teste | --envio"""
import csv, json, os, sys, time, urllib.parse, urllib.request
sys.dont_write_bytecode = True; cod, modo = sys.argv[1:3]; D = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, D); sys.argv = ['x']; import pecas as P, links as L
if modo == '--envio' and os.path.exists(os.path.expanduser('~/.local/share/sem-07/PAUSADO')): sys.exit('PAUSADO pelo Marcos Paulo: nenhum envio a inscritos (teste pode)')
C = os.path.expanduser('~/.config/activecampaign/'); U = open(C + 'base_url').read().strip().rstrip('/'); K = open(C + 'api_key').read().strip(); IDS = os.path.expanduser('~/.local/share/sem-07/ac-live1.json')
os.makedirs(os.path.dirname(IDS), exist_ok=True); I = json.load(open(IDS)) if os.path.exists(IDS) else {}; q, ass, pre, _, _ = P.EMAIL[cod]
def v3(m, r, b=None): return json.loads(urllib.request.urlopen(urllib.request.Request(U + '/api/3/' + r, method=m, data=json.dumps(b).encode() if b else None, headers={'Api-Token': K, 'Content-Type': 'application/json'}), timeout=90).read())
def v1(a, d): return json.load(urllib.request.urlopen(urllib.request.Request(f'{U}/admin/api.php?api_action={a}&api_output=json', data=urllib.parse.urlencode(d).encode(), headers={'Api-Token': K}), timeout=120))
if cod not in I:
    m = v1('message_add', {'format': 'html', 'subject': ass, 'fromemail': 'apoio@advmais.com', 'fromname': 'Elaine Montenegro', 'reply2': 'apoio@advmais.com', 'priority': '3', 'charset': 'utf-8', 'encoding': 'quoted-printable', 'htmlconstructor': 'editor', 'html': P.corpo(cod), 'textconstructor': 'external', 'preheader_text': pre, 'p[732]': '732'})['id']
    v3('PUT', f'messages/{m}', {'message': {'preheader_text': pre}})
    r = v1('campaign_create', {'type': 'single', 'name': f'[sem-07-2026-12] E-MAIL · {cod} · LIVE 1 · {q}', 'status': '0', 'public': '0', 'tracklinks': 'all', 'trackreads': '1', 'htmlunsub': '1', 'sdate': '2026-11-25 23:59:00', 'p[732]': '732', f'm[{m}]': '100'})
    assert r.get('id'), r; I[cod] = [r['id'], m]; json.dump(I, open(IDS, 'w'))
cid, mid = I[cod]; m = v3('GET', f'messages/{mid}')['message']; c = v3('GET', f'campaigns/{cid}')['campaign']
print(cod, 'campanha', cid, 'status', c['status'], '|', m['subject'], '|', m['preheader_text'], '|', m['fromname'], m['fromemail'], '| link ok' if P.SLUG[cod] in m['html'] else '| SEM LINK', '| 20h!' if '20h' in m['html'] else '')
if modo == '--teste': print(v1('campaign_send', {'email': 'marcospaulo@advmais.com', 'campaignid': cid, 'messageid': mid, 'type': 'mime', 'action': 'test'}).get('result_message'))
if modo == '--envio':
    assert 'watch?v=' in L.ver()[P.SLUG[cod]]['url'], 'o link curto ainda não aponta para a live'; assert c['status'] == '0', 'campanha não está em rascunho'
    O = os.path.expanduser('~/Downloads/sem-07-recebidos'); os.makedirs(O, mode=0o700, exist_ok=True); foto, off = [], 0
    while True:
        d = v3('GET', f'contacts?listid=732&status=1&limit=100&offset={off}')['contacts']; foto += [x['email'].lower() for x in d]; off += 100
        if len(d) < 100: break
    with open(f'{O}/foto-{cod}.csv', 'w', encoding='utf-8-sig', newline='') as f: w = csv.writer(f); w.writerow(['email']); w.writerows([e] for e in foto)
    trava = os.path.expanduser(f'~/.local/share/sem-07/{cod}.enviado')
    with open(trava, 'x') as f: f.write(time.strftime('%F %T'))  # não deixa enviar duas vezes
    NOME = f'[sem-07-2026-12] E-MAIL · {cod} · LIVE 1 · {q}'
    def existe(): return [x for x in v3('GET', 'campaigns?limit=10&orders[id]=DESC')['campaigns'] if x['name'] == NOME]
    assert not existe(), 'já existe campanha com este nome: conferir no AC'
    try:
        r = v1('campaign_create', {'type': 'single', 'name': f'[sem-07-2026-12] E-MAIL · {cod} · LIVE 1 · {q}', 'status': '1', 'public': '0', 'tracklinks': 'all', 'trackreads': '1', 'htmlunsub': '1', 'sdate': time.strftime('%Y-%m-%d %H:%M:%S'), 'p[732]': '732', f'm[{mid}]': '100'})
    except Exception as x:  # o AC às vezes estoura o tempo: confere se criou, nunca repete às cegas
        time.sleep(20); e = existe(); r = {'id': e[0]['id'], 'result_message': f'criada apesar do erro {x!r}'} if e else {'erro': repr(x)}
    assert r.get('id'), r; print('lista congelada', len(foto), '| campanha', r['id'], r.get('result_message'))
    for _ in range(20):
        k = v3('GET', f"campaigns/{r['id']}")['campaign']
        if k['status'] == '5': break
        time.sleep(15)
    print('ENVIADOS', k['send_amt'], 'status', k['status'], 'campanha', r['id'])
