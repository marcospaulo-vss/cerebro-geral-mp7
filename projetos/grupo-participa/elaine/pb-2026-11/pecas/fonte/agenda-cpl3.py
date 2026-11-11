"""Agendador das APIs do CPL 3 (11/11; cópia do agenda-cpl2-noite.py). Peças passadas na linha de comando (peça:HH:MM:linha), só as que o Marcos Paulo autorizar.
12h autorizado às 11h ("agende o disparo de 12h"). 1203 junto com a base.
Para cada peça: teste no 1203 5 min antes (pedido do Marcos Paulo), confere o saldo da Infobip, dispara no horário e grava na aba API (horário real, teste, status, aceitos).
Arquivo PARAR na pasta da peça cancela. O Mac precisa ficar ligado. Uso: python3 -I agenda-cpl3.py hoje:12:00:98 [1hora:18:30:99 ...]"""
import json, os, re, subprocess, time, datetime, urllib.request
AQUI = os.path.dirname(os.path.abspath(__file__))
PONTE = os.path.normpath(os.path.join(AQUI, '../../../../../../automacao/planilha-local/planilha.py')); PLAN = '1lE29JOLNUyfqk8FaZxGtcQYPtm0UeTOoqnUZajB916M'
IB = os.environ['INFOBIP_BASE_URL']; IB = IB if IB.startswith('http') else 'https://' + IB
H = {'Authorization': 'App ' + os.environ['INFOBIP_API_KEY'], 'Accept': 'application/json'}
import sys
FILA = [(p, f'{h}:{m}', int(l)) for p, h, m, l in (a.split(':') for a in sys.argv[1:])]
CUSTO = 18400 * 0.0816
def ate(hm):
    alvo = datetime.datetime.combine(datetime.date.today(), datetime.time(*map(int, hm.split(':'))))
    while (s := (alvo - datetime.datetime.now()).total_seconds()) > 0: time.sleep(min(s, 30))
def menos15(hm):
    h, m = map(int, hm.split(':')); t = h * 60 + m - 5; return f'{t // 60:02d}:{t % 60:02d}'
def ponte(*a):
    for _ in range(4):
        try:
            d = json.loads(subprocess.run(['python3', '-I', PONTE, *a], capture_output=True, text=True, timeout=240).stdout)
            if d.get('ok'): return d['r']
        except Exception: pass
        time.sleep(10)
def saldo():
    try: return json.loads(urllib.request.urlopen(urllib.request.Request(IB + '/account/1/total-balance', headers=H), timeout=60).read())['balance']
    except Exception: return None
for peca, hm, lin in FILA:
    pasta = os.path.expanduser(f'~/Documents/pb-envios/cpl3-{peca}'); os.makedirs(pasta, exist_ok=True)
    ate(menos15(hm))
    if os.path.exists(f'{pasta}/PARAR'): print(peca, 'PARADO pelo arquivo PARAR', flush=True); continue
    t = subprocess.run(['python3', '-I', os.path.join(AQUI, 'envia-cpl3.py'), peca, '--teste'], capture_output=True, text=True); print(time.strftime('%H:%M'), peca, 'teste', t.stdout.strip()[-200:], flush=True)
    ponte('gravar', PLAN, f'API!I{lin}', json.dumps([[f'1203 · {time.strftime("%H:%M")}']]))
    ate(hm)
    if os.path.exists(f'{pasta}/PARAR'): print(peca, 'PARADO pelo arquivo PARAR', flush=True); continue
    s = saldo(); print(time.strftime('%H:%M'), peca, 'saldo', s, flush=True)
    if s is not None and s < CUSTO:
        print(peca, f'NÃO ENVIADO: saldo R$ {s:.2f} menor que o custo estimado R$ {CUSTO:.0f}', flush=True)
        ponte('gravar', PLAN, f'API!J{lin}', '[["PENDENTE"]]'); ponte('gravar', PLAN, f'API!Y{lin}', json.dumps([[f'Não saiu às {hm}: saldo da Infobip R$ {s:.2f}, abaixo do custo (~R$ {CUSTO:.0f}). Aguarda recarga.']]))
        continue
    ini = time.strftime('%H:%M')
    out = ''
    for tent in range(3):  # se a Infobip cair no meio, roda de novo só para quem não foi aceito
        r = subprocess.run(['python3', '-I', os.path.join(AQUI, 'envia-cpl3.py'), peca, '--envio', pasta], capture_output=True, text=True); o = r.stdout + r.stderr; out += o; print(o[-1500:], flush=True)
        if 'PAROU' not in o: break
        time.sleep(30)
    acc = sum(int(x) for x in re.findall(r': (\d+) aceitos', out)); parou = 'PAROU' in o
    ponte('gravar', PLAN, f'API!H{lin}', json.dumps([[f'{ini} a {time.strftime("%H:%M")}']]))
    ponte('gravar', PLAN, f'API!J{lin}', json.dumps([['ENVIADO' if acc and not parou else ('PARCIAL' if acc else 'PENDENTE')]]))
    ponte('gravar', PLAN, f'API!Y{lin}', json.dumps([[f'{acc} aceitos às {ini}' + (' · envio parou no meio, conferir nos logs e completar' if parou else '')]]))
