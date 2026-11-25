"""Vigia da live 1: quem envia é o n8n (API) e o AC (e-mail). Aqui: foto da lista 1 min antes, status na planilha, números e CSV; reserva da API só se, 7 min depois, a Infobip não tiver NADA do disparo e não houver PAUSADO.
Uso, da raiz do repo: python3 -I vigia-live1.py"""
import csv, json, os, subprocess, sys, time, urllib.request
sys.dont_write_bytecode = True; D = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, D); import importlib.util
s = importlib.util.spec_from_file_location('ag', D + '/agenda-live1.py'); src = open(D + '/agenda-live1.py').read().split("if '--simular'")[0]; ns = {'__file__': D + '/agenda-live1.py'}; exec(src, ns); t, log, roda, status, avisa = (ns[k] for k in ('t', 'log', 'roda', 'status', 'avisa'))
C = os.path.expanduser('~/.config/activecampaign/'); U = open(C + 'base_url').read().strip().rstrip('/'); AK = open(C + 'api_key').read().strip(); IB, IK = os.environ['INFOBIP_BASE_URL'], os.environ['INFOBIP_API_KEY']
def get(u, h): return json.load(urllib.request.urlopen(urllib.request.Request(u, headers=h), timeout=90))
def ac(r): return get(U + '/api/3/' + r, {'Api-Token': AK})
def saiu(c): return len(get(f'{IB}/whatsapp/2/logs?limit=1000&bulkId=sem-07-2026-12-{c}', {'Authorization': 'App ' + IK})['results'])
def tenta(f, *a):
    for _ in range(3):
        try: return f(*a)
        except Exception as x: log(f.__name__, a, repr(x)); time.sleep(10)
O = os.path.expanduser('~/Downloads/sem-07-recebidos'); TEMA = 'Para quem vai o que você construiu? O que a lei decide quando você não decide'
def foto(e):
    f, off = [], 0
    while True:
        d = ac(f'contacts?listid=732&status=1&limit=100&offset={off}')['contacts']; f += [x['email'].lower() for x in d]; off += 100
        if len(d) < 100: break
    with open(f'{O}/foto-{e}.csv', 'w', encoding='utf-8-sig', newline='') as a: w = csv.writer(a); w.writerow(['email']); w.writerows([x] for x in f)
    return len(f)
for h, a, ia, e, ie, cid in (('18:30', 'api-16', 'A016', 'email-18', 'E031', '4006'), ('19:30', 'api-17', 'A017', 'email-19', 'E032', '4007')):
    if time.time() > t(h) + 1200: continue
    time.sleep(max(0, t(h) - 60 - time.time())); log('foto', e, tenta(foto, e))
    time.sleep(max(0, t(h) + 420 - time.time())); n = tenta(saiu, a); log(a, 'na Infobip', n)
    if n == 0 and not os.path.exists(os.path.expanduser('~/.local/share/sem-07/PAUSADO')): avisa(f'{a}: n8n não enviou, o Mac está enviando'); roda('envia-live1.py', a, '--envio'); n = tenta(saiu, a)
    status('API', ia, 'ENVIADO' if n else 'NÃO ENVIADO', f'Saiu às {h} pelo n8n' if n else 'n8n e reserva não enviaram: conferir')
    c = tenta(ac, f'campaigns/{cid}') or {}; c = c.get('campaign', {}); log('AC', cid, c.get('status'), c.get('send_amt')); ok = c.get('status') == '5'
    status('E-MAIL', ie, 'ENVIADO' if ok else 'AGENDADO', f'Saiu às {h} pelo AC (campanha {cid})' if ok else f'AC status {c.get("status")} às {time.strftime("%H:%M")}: conferir')
    if not n or not ok: avisa(f'Conferir {a} / {e}')
    for x, extra in ((a, []), (e, ['--campanha', cid])): r = subprocess.run(['python3', '-I', D + '/../recebidos.py', x, TEMA, '--planilha', *extra], capture_output=True, text=True); log((r.stdout + r.stderr[-200:]).strip().replace('\n', ' / '))
log('FIM')
