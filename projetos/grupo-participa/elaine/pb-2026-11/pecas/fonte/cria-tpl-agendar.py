"""Compradores da Sessão que ainda não agendaram (13/11, pedido do Marcos Paulo): template de Utilidade no 1864 (foto da Dra. Elaine), arte AGENDE A SUA SESSÃO, botão para a página de agendamento."""
import json, os, time, urllib.request, urllib.error
IB, IK = os.environ['INFOBIP_BASE_URL'], os.environ['INFOBIP_API_KEY']; IB = IB if IB.startswith('http') else 'https://' + IB
FROM = '5521999871864'
H = {'Authorization': 'App ' + IK, 'Accept': 'application/json', 'Content-Type': 'application/json'}
NOME = 'pb_2026_11_sv_agendar_u1'
TXT = ('Olá, {{1}}! Sua Sessão de Viabilidade do Patrimônio Brasil está confirmada, mas ainda não foi agendada.\n\n'
       'Para escolher o dia, o horário e o especialista que vai atender você, toque no botão abaixo.')
body = {'name': NOME, 'language': 'pt_BR', 'category': 'UTILITY', 'structure': {
    'header': {'format': 'IMAGE', 'example': 'https://gist.githubusercontent.com/marcospaulo-vss/e09793edc0d59dcf45f504d949a8b8b7/raw/pb_agende_sessao.jpg'},
    'body': {'text': TXT, 'examples': ['Maria']}, 'footer': {'text': 'Para parar mensagens, digite SAIR.'},
    'buttons': [{'type': 'URL', 'text': 'Agendar minha sessão', 'url': 'https://patrimoniobrasil.com.br/agendar-sessao/'}], 'type': 'MEDIA'}}
def req(url, b=None):
    r = urllib.request.Request(url, data=json.dumps(b).encode() if b else None, method='POST' if b else 'GET', headers=H)
    return json.loads(urllib.request.urlopen(r, timeout=60).read())
try: d = req(f'{IB}/whatsapp/2/senders/{FROM}/templates', body); print(NOME, d.get('status'), d.get('category'), flush=True)
except urllib.error.HTTPError as e: print(NOME, e.code, e.read().decode()[:300], flush=True)
for _ in range(60):
    st = [(t['status'], t['category']) for t in req(f'{IB}/whatsapp/2/senders/{FROM}/templates')['templates'] if t['name'] == NOME]
    print(time.strftime('%H:%M:%S'), st, flush=True)
    if st and st[0][0] in ('APPROVED', 'REJECTED'): break
    time.sleep(30)
