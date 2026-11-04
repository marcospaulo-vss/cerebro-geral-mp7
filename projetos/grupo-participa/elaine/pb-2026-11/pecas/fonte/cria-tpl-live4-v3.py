"""Live 4, sem a palavra proibida (pedido do Marcos Paulo, 04/11): recria os 4 templates de quem está fora do grupo, com o texto igual ao aprovado e "o link das transmissões".
Lê o corpo aprovado na Infobip e troca só o trecho. Uso: python3 -I cria-tpl-live4-v3.py [--status]"""
import json, os, sys, time, urllib.request
IB, IK = os.environ['INFOBIP_BASE_URL'], os.environ['INFOBIP_API_KEY']
FROM = open(os.path.expanduser('~/.config/infobip/remetente_2976')).read().strip()
H = {'Authorization': 'App ' + IK, 'Accept': 'application/json'}
d = json.load(urllib.request.urlopen(urllib.request.Request(f'{IB}/whatsapp/2/senders/{FROM}/templates', headers=H), timeout=60))
T = {t['name']: t for t in d['templates']}
if '--status' in sys.argv:
    for n, t in sorted(T.items()):
        if n.startswith('pb_2026_11_l4c_'): print(n, t['status'], t['category'])
    sys.exit()
PARES = {'pb_2026_11_l4c_hoje_vip': 'pb_2026_11_l4_hoje_vip_a', 'pb_2026_11_l4c_hoje_geral': 'pb_2026_11_l4_hoje_geral_a',
         'pb_2026_11_l4c_1hora_vip': 'pb_2026_11_l4b_1hora_vip_c', 'pb_2026_11_l4c_1hora_geral': 'pb_2026_11_l4_1hora_geral_a'}
IMG = 'https://gist.githubusercontent.com/marcospaulo-vss/e09793edc0d59dcf45f504d949a8b8b7/raw/pb_rec_grupo_faltam6.jpg'
for novo, velho in PARES.items():
    s = T[velho]['structure']; b = s['body']; txt = b['text'] if isinstance(b, dict) else b
    assert 'o link das aulas' in txt
    txt = txt.replace('o link das aulas', 'o link das transmissões')
    body = {'name': novo, 'language': 'pt_BR', 'category': 'UTILITY', 'structure': {'header': {'format': 'IMAGE', 'example': IMG}, 'body': {'text': txt, 'examples': ['Maria']},
        'footer': {'text': 'Para parar mensagens, digite SAIR.'}, 'buttons': [{'type': 'URL', 'text': s['buttons'][0]['text'], 'url': s['buttons'][0]['url']}], 'type': 'MEDIA'}}
    r = urllib.request.Request(f'{IB}/whatsapp/2/senders/{FROM}/templates', data=json.dumps(body).encode(), method='POST', headers={**H, 'Content-Type': 'application/json'})
    try:
        with urllib.request.urlopen(r, timeout=60) as x: e = json.loads(x.read()); print(novo, x.status, e.get('status'), e.get('category'))
    except urllib.error.HTTPError as e: print(novo, e.code, e.read().decode()[:300])
    time.sleep(1)
