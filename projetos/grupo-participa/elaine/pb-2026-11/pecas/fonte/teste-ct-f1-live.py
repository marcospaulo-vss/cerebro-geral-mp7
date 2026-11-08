"""Espera os 3 templates do Falta 1 (link da live 1) e manda um teste de cada aprovado no 1203. Uso: python3 -I teste-ct-f1-live.py"""
import json, os, time, urllib.request
IB, IK, FROM = os.environ['INFOBIP_BASE_URL'], os.environ['INFOBIP_API_KEY'], '5521977052976'
IB = IB if IB.startswith('http') else 'https://' + IB
H = {'Authorization': 'App ' + IK, 'Accept': 'application/json', 'Content-Type': 'application/json'}
TESTE = open(os.path.expanduser('~/.config/infobip/teste_1203')).read().strip()
G = 'https://gist.githubusercontent.com/marcospaulo-vss/e09793edc0d59dcf45f504d949a8b8b7/raw/'
IMG = {'a': 'pb_falta1_prog_a_v2.jpg', 'b': 'pb_falta1_prog_b_v2.jpg', 'c': 'pb_falta1_prog_c_v2.jpg'}
feitos = set()
for _ in range(120):
    req = urllib.request.Request(f'{IB}/whatsapp/2/senders/{FROM}/templates', headers=H)
    st = {t['name']: (t['status'], t['category']) for t in json.loads(urllib.request.urlopen(req, timeout=60).read())['templates'] if t['name'].startswith('pb_2026_11_ct_f1_live_')}
    print(time.strftime('%H:%M'), st, flush=True)
    for nome, (s, c) in st.items():
        k = nome[-1]
        if k in feitos or s not in ('APPROVED', 'REJECTED'): continue
        feitos.add(k)
        if s == 'APPROVED':
            m = {'from': FROM, 'to': TESTE, 'callbackData': 'teste-' + nome, 'content': {'templateName': nome, 'language': 'pt_BR',
                 'templateData': {'body': {'placeholders': ['Marcos']}, 'header': {'type': 'IMAGE', 'mediaUrl': G + IMG[k]}}}}
            r = urllib.request.urlopen(urllib.request.Request(IB + '/whatsapp/1/message/template', data=json.dumps({'messages': [m]}).encode(), method='POST', headers=H), timeout=60)
            print('TESTE', nome, c, json.loads(r.read())['messages'][0]['status']['groupName'], flush=True)
        else: print('REPROVADO', nome, flush=True)
    if len(feitos) == 3: break
    time.sleep(60)
