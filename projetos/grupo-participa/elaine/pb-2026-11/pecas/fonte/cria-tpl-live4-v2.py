"""Live 4: novas variações para o que voltou como Marketing (no grupo nos 3 horários e VIP às 18h30), no molde de pb_2026_11_live_* (Utilidade na Live 2), com link no corpo e no botão, sem botão de sair, saída no rodapé.
Uso: python3 -I cria-tpl-live4-v2.py [--status]"""
import json, os, sys, time, urllib.request
IB, IK, FROM = os.environ['INFOBIP_BASE_URL'], os.environ['INFOBIP_API_KEY'], '5521977052976'
H = {'Authorization': 'App ' + IK, 'Accept': 'application/json'}
if '--status' in sys.argv:
    d = json.load(urllib.request.urlopen(urllib.request.Request(f'{IB}/whatsapp/2/senders/{FROM}/templates', headers=H), timeout=60))
    for t in sorted(d['templates'], key=lambda t: t['name']):
        if t['name'].startswith('pb_2026_11_l4b_'): print(t['name'], t['status'], t['category'])
    sys.exit()
IMG = 'https://gist.githubusercontent.com/marcospaulo-vss/e09793edc0d59dcf45f504d949a8b8b7/raw/pb_rec_grupo_faltam6.jpg'
N = 'Bruno Couto, Bernadete Cardoso e Anthony Sodré'; TEMA = 'Tema: "Como a reforma tributária muda o imposto que seus filhos vão pagar?".'
D = 'https://o.patrimoniobrasil.com.br/live4-%s-%s'
F5 = 'Faltam 5 dias para o Seminário, dias 09, 10 e 11/11.'
BASE = {'hoje': f'Lembrete da sua inscrição: {{{{1}}}}, hoje, quarta, 04/11, às 19h30 (horário de Brasília), nós estaremos ao vivo no YouTube na live do Seminário Patrimônio Brasil, com {N}.',
        '1hora': f'Lembrete da sua inscrição: {{{{1}}}}, falta 1 hora. Às 19h30 (horário de Brasília), nós estaremos ao vivo no YouTube com {N}, na live do Seminário Patrimônio Brasil.',
        'aovivo': f'Atualização da sua inscrição: {{{{1}}}}, a live do Seminário Patrimônio Brasil com {N} começou agora, ao vivo no YouTube.'}
FIM = {'hoje': 'O acesso à transmissão está no botão abaixo ou no link:', '1hora': 'O acesso à transmissão está no botão abaixo ou no link:', 'aovivo': 'Entre pelo botão abaixo ou pelo link:'}
def env(nome, txt, link, bot):
    body = {'name': nome, 'language': 'pt_BR', 'category': 'UTILITY', 'structure': {'header': {'format': 'IMAGE', 'example': IMG}, 'body': {'text': txt, 'examples': ['Maria']},
        'footer': {'text': 'Para parar mensagens, digite SAIR.'}, 'buttons': [{'type': 'URL', 'text': bot, 'url': link}], 'type': 'MEDIA'}}
    r = urllib.request.Request(f'{IB}/whatsapp/2/senders/{FROM}/templates', data=json.dumps(body).encode(), method='POST', headers={**H, 'Content-Type': 'application/json'})
    try:
        with urllib.request.urlopen(r, timeout=60) as x: d = json.loads(x.read()); print(nome, x.status, d.get('status'), d.get('category'))
    except urllib.error.HTTPError as e: print(nome, e.code, e.read().decode()[:300])
    time.sleep(1)
for m in ('hoje', '1hora', 'aovivo'):
    link = D % (m, 'grupo')
    env(f'pb_2026_11_l4b_{m}_grupo_c', f'{BASE[m]}\n\n{TEMA}\n\n{FIM[m]}\n{link}', link, 'Assistir à live')
    env(f'pb_2026_11_l4b_{m}_grupo_d', f'{BASE[m]}\n\n{TEMA} {F5}\n\n{FIM[m]}\n{link}', link, 'Assistir à live')
    env(f'pb_2026_11_l4b_{m}_grupo_e', f'{BASE[m]}\n\n{F5}\n\n{FIM[m]}\n{link}', link, 'Assistir à live')
link = D % ('1hora', 'vip')
A = f'{{{{1}}}}, falta 1 hora: às 19h30 (horário de Brasília) começa a 4ª e última live da Semana de Aquecimento do Seminário Patrimônio Brasil, com {N}.'
B = 'Sua inscrição está confirmada, mas os avisos e o link das aulas saem pelo grupo oficial, e você ainda não entrou.'
env('pb_2026_11_l4b_1hora_vip_c', f'{A}\n\n{F5} {B}\n\nToque no botão abaixo ou use o link:\n{link}', link, 'Entrar no grupo')
env('pb_2026_11_l4b_1hora_vip_d', f'{BASE["1hora"]}\n\n{F5} {B}\n\nToque no botão abaixo ou use o link:\n{link}', link, 'Entrar no grupo')
