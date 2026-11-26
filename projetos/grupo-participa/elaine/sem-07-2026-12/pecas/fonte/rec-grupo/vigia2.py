"""A003 (api-52) com link direto (ordem do Marcos Paulo 26/11 11:20 "pode enviar" + "coloque link no template direto para o grupo"):
espera reforco_u2 em Utilidade, testa no 1203, confere a entrega e envia uma vez. Marketing ou recusa: para sem enviar."""
import json, os, subprocess, sys, time, urllib.request
D = os.path.dirname(os.path.abspath(__file__)); rd = lambda *m: subprocess.run(['python3', '-I', D + '/rec2.py', *m], capture_output=True, text=True)
fim = time.time() + 4 * 3600
while time.time() < fim:
    v = [l for l in rd('--ver').stdout.splitlines() if 'reforco_u2' in l]
    if v and 'APPROVED UTILITY' in v[0]: print(time.strftime('%H:%M:%S'), v[0], flush=True); break
    if v and ('MARKETING' in v[0] or 'REJECTED' in v[0]): print(time.strftime('%H:%M:%S'), 'NÃO ENVIADO:', v[0]); sys.exit(1)
    time.sleep(60)
else: print('NÃO ENVIADO: sem aprovação em 4 h'); sys.exit(1)
r = rd('--teste', 'api-52'); print(r.stdout.strip(), r.stderr[-300:], flush=True); mid = r.stdout.strip().splitlines()[-1]
for _ in range(18):
    time.sleep(10)
    lg = json.load(urllib.request.urlopen(urllib.request.Request(os.environ['INFOBIP_BASE_URL'] + f'/whatsapp/2/logs?messageId={mid}', headers={'Authorization': 'App ' + os.environ['INFOBIP_API_KEY']}), timeout=60))['results']
    if lg and lg[0]['status']['groupName'] == 'DELIVERED': print(time.strftime('%H:%M:%S'), 'teste entregue', flush=True); break
else: print('NÃO ENVIADO: teste no 1203 sem entrega'); sys.exit(1)
r = rd('--envio', 'api-52'); print(r.stdout.strip(), r.stderr[-300:], flush=True)
