"""Fechamento oficial 18/11: template de PITCH (R$ 1.997, último dia), por ordem do Marcos Paulo às 16h45. MARKETING (pitch não passa como Utilidade).
Só cria; o envio é só com ordem dele. Uso: python3 -I cria-tpl-fd-pitch.py"""
import json, os, time, urllib.request, urllib.error
IB, IK, FROM = os.environ['INFOBIP_BASE_URL'], os.environ['INFOBIP_API_KEY'], '5521977052976'
IB = IB if IB.startswith('http') else 'https://' + IB
H = {'Authorization': 'App ' + IK, 'Accept': 'application/json', 'Content-Type': 'application/json'}
NOME = 'pb_2026_11_fd_pitch_v3'  # v3: mais emocional e mais sobre a Sessão (pedido 17h)  # v1 tinha 'à vista ou em até 2x' (recusado 16h55)
TXT = ('{{1}}, você passou a vida construindo para que a sua família tivesse segurança. Hoje é o último dia da Sessão de Viabilidade do Patrimônio Brasil: às 23h59 (horário de Brasília), ela fecha de vez.\n\n'
       'Na Sessão, um especialista em holding familiar analisa o patrimônio da sua família com você, com o cônjuge e os filhos se quiser, e diz com clareza se a holding é viável e por onde começar.\n\n'
       '*R$ 1.997*. O valor é abatido nas etapas seguintes, e você tem 7 dias de garantia.\n\n'
       'O caminho é a Sessão de Viabilidade. Para garantir a sua, toque no botão abaixo.')
def req(url, body=None):
    r = urllib.request.Request(url, data=json.dumps(body).encode() if body else None, method='POST' if body else 'GET', headers=H)
    return json.loads(urllib.request.urlopen(r, timeout=60).read())
body = {'name': NOME, 'language': 'pt_BR', 'category': 'MARKETING', 'structure': {
    'body': {'text': TXT, 'examples': ['Maria']}, 'footer': {'text': 'Para parar mensagens, digite SAIR.'},
    'buttons': [{'type': 'URL', 'text': 'Garantir minha Sessão', 'url': 'https://o.patrimoniobrasil.com.br/cap-api-infobip'}], 'type': 'TEXT'}}
try: d = req(f'{IB}/whatsapp/2/senders/{FROM}/templates', body); print(NOME, d.get('status'), d.get('category'), flush=True)
except urllib.error.HTTPError as e: print(NOME, e.code, e.read().decode()[:400], flush=True)
for _ in range(40):
    time.sleep(45)
    try: st = [(t['status'], t['category']) for t in req(f'{IB}/whatsapp/2/senders/{FROM}/templates')['templates'] if t['name'] == NOME]
    except Exception as e: print('falha', e, flush=True); continue
    print(time.strftime('%H:%M'), st, flush=True)
    if st and st[0][0] in ('APPROVED', 'REJECTED'): break
