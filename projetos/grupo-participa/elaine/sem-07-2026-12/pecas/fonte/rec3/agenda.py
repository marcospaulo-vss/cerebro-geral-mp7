"""Agenda da recuperação por etapa (30/11, ordem do Marcos Paulo):
  api-57 e api-58 assim que aprovarem em Utilidade (até 21h); api-56 às 18h (teste 17h55; aprovação até 17h50).
Cada uma: template APROVADO em Utilidade, teste no 1203, entrega do teste confirmada, envio uma vez (trava). Fora das janelas da live 2 (18h22-18h37, 19h22-19h37).
Marketing, recusa ou teste sem entrega: NÃO envia e registra no log. Rodar da raiz do repo com caffeinate."""
import json, os, subprocess, threading, time, urllib.request
L = os.path.dirname(os.path.abspath(__file__)) + '/rec3.py'
def rd(*a): r = subprocess.run(['python3', '-I', L, *a], capture_output=True, text=True); return r.stdout.strip() + (('\nERRO ' + r.stderr[-400:]) if r.returncode else '')
def log(*a): print(time.strftime('%H:%M:%S'), *a, flush=True)
hm = lambda s: time.mktime(time.strptime(time.strftime('%Y-%m-%d ') + s, '%Y-%m-%d %H:%M'))
def ate(t):
    while time.time() < t: time.sleep(min(30, max(1, t - time.time())))
def aprovado(tpl, limite):
    while time.time() < limite:
        v = [l for l in rd('--ver').splitlines() if tpl in l]
        if v and 'APPROVED UTILITY' in v[0]: log(v[0]); return True
        if v and ('MARKETING' in v[0] or 'REJECTED' in v[0]): log('NÃO ENVIADO:', v[0]); return False
        time.sleep(60)
    log('NÃO ENVIADO: sem aprovação a tempo', tpl); return False
def teste_ok(cod):
    out = rd(cod, '--teste'); log(out)
    if 'ERRO' in out: return False
    mid = out.splitlines()[-1]
    for _ in range(24):
        time.sleep(10)
        try: lg = json.load(urllib.request.urlopen(urllib.request.Request(os.environ['INFOBIP_BASE_URL'] + f'/whatsapp/2/logs?messageId={mid}', headers={'Authorization': 'App ' + os.environ['INFOBIP_API_KEY']}), timeout=60))['results']
        except Exception as e: log('consulta do teste falhou, tento de novo', e); time.sleep(20); continue  # 30/11 16h50: 429 derrubou a thread
        if lg and lg[0]['status']['groupName'] == 'DELIVERED': log(cod, 'teste entregue no 1203'); return True
    log('NÃO ENVIADO:', cod, 'teste no 1203 sem entrega'); return False
def fora_da_live():
    while True:
        h = time.strftime('%H%M')
        if not ('1822' <= h <= '1837' or '1922' <= h <= '1937'): return
        time.sleep(30)
trava = lambda c: os.path.exists(os.path.expanduser(f'~/.local/share/sem-07/sem-07-2026-12-{c}.enviado'))
def ja_aprovada(cod, tpl):
    if trava(cod) or not aprovado(tpl, hm('21:00')): return
    fora_da_live()
    if teste_ok(cod): fora_da_live(); log(rd(cod, '--envio'))
def as_18h():
    if trava('api-56') or not aprovado('rec_familia_u1', hm('17:50')): return
    ate(hm('17:55'))
    if teste_ok('api-56'): ate(hm('18:00')); log(rd('api-56', '--envio'))
import sys
if sys.argv[1:] == ['u2b']: th = [threading.Thread(target=ja_aprovada, args=('api-57', 'rec_carlos_u2')), threading.Thread(target=as_18h)]  # 16h57: reinício após o 429
elif sys.argv[1:] == ['u2']: th = [threading.Thread(target=ja_aprovada, args=('api-58', 'rec_convite_u2')), threading.Thread(target=ja_aprovada, args=('api-57', 'rec_carlos_u2'))]  # 30/11 16h45: u1 viraram Marketing
else: th = [threading.Thread(target=ja_aprovada, args=('api-58', 'rec_convite_u1')), threading.Thread(target=ja_aprovada, args=('api-57', 'rec_carlos_u1')), threading.Thread(target=as_18h)]
for t in th: t.start(); time.sleep(20)
for t in th: t.join()
log('fim da agenda')
