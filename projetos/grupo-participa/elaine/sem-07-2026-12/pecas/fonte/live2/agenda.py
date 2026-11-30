"""Agenda da API da Live 2 (30/11), ordem do Marcos Paulo: api-19 assim que aprovar em Utilidade; api-20 às 18h30; api-21 às 19h30.
Em cada uma: confere template APROVADO em Utilidade, teste no 1203 (5 min antes nas agendadas), espera a entrega do teste e envia uma vez.
Marketing, recusa ou teste sem entrega: NÃO envia e registra. Rodar da raiz do repo com caffeinate."""
import json, os, subprocess, sys, time, urllib.request
D = os.path.dirname(os.path.abspath(__file__)); L = D + '/l2.py'
def rd(*a): r = subprocess.run(['python3', '-I', L, *a], capture_output=True, text=True); return r.stdout.strip() + (('\nERRO ' + r.stderr[-400:]) if r.returncode else '')
def log(*a): print(time.strftime('%H:%M:%S'), *a, flush=True)
def ate(hm):
    alvo = time.mktime(time.strptime(time.strftime('%Y-%m-%d ') + hm, '%Y-%m-%d %H:%M'))
    while time.time() < alvo: time.sleep(min(30, max(1, alvo - time.time())))
def aprovado(tpl, limite):
    while time.time() < limite:
        v = [l for l in rd('--ver').splitlines() if tpl in l]
        if v and 'APPROVED UTILITY' in v[0]: return True
        if v and ('MARKETING' in v[0] or 'REJECTED' in v[0]): log('NÃO ENVIADO:', v[0]); return False
        time.sleep(60)
    log('NÃO ENVIADO: sem aprovação a tempo', tpl); return False
def teste_ok(cod):
    out = rd(cod, '--teste'); log(out)
    if 'ERRO' in out: return False
    mid = out.splitlines()[-1]
    for _ in range(24):
        time.sleep(10)
        lg = json.load(urllib.request.urlopen(urllib.request.Request(os.environ['INFOBIP_BASE_URL'] + f'/whatsapp/2/logs?messageId={mid}', headers={'Authorization': 'App ' + os.environ['INFOBIP_API_KEY']}), timeout=60))['results']
        if lg and lg[0]['status']['groupName'] == 'DELIVERED': log(cod, 'teste entregue no 1203'); return True
    log('NÃO ENVIADO:', cod, 'teste no 1203 sem entrega'); return False
fim = lambda hm: time.mktime(time.strptime(time.strftime('%Y-%m-%d ') + hm, '%Y-%m-%d %H:%M'))
# api-19 (Hoje): assim que aprovar, até 17h30 (saiu às 11h05; a trava impede repetir)
if not os.path.exists(os.path.expanduser('~/.local/share/sem-07/sem-07-2026-12-api-19.enviado')) and aprovado('live2_hoje_u1', fim('17:30')) and teste_ok('api-19'): log(rd('api-19', '--envio'))
for cod, tpl, t, h in (('api-20', 'live2_1hora_u1', '18:25', '18:30'), ('api-21', 'live2_comecou_u1', '19:25', '19:30')):
    if not aprovado(tpl, fim(t)): continue
    ate(t)
    if teste_ok(cod): ate(h); log(rd(cod, '--envio'))
log('fim da agenda')
