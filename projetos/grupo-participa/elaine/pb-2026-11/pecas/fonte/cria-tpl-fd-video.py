"""Fechamento oficial 18/11: troca da API de falta 1 hora (18h30) pelo vídeo do Prof. Marcio (versão 1 da copy, em Utilidade).
Cabeçalho VIDEO (mp4 no storage do SendFlow), link próprio o-recado-do-marcio-ap. Uso: python3 -I cria-tpl-fd-video.py"""
import json, os, time, urllib.request, urllib.error
IB, IK, FROM = os.environ['INFOBIP_BASE_URL'], os.environ['INFOBIP_API_KEY'], '5521977052976'
IB = IB if IB.startswith('http') else 'https://' + IB
H = {'Authorization': 'App ' + IK, 'Accept': 'application/json', 'Content-Type': 'application/json'}
VID = 'https://storage.sendflow.pro/temp/sendapi-uploads/Aio89bRO1kRK04YffONkJaYGWe73/2cf16bbd-da32-408b-b1db-05f83767a877/pb-fd-video-marcio.mp4'
NOME = 'pb_2026_11_fd_1hora_video'
TXT = ('Lembrete da sua inscrição: {{1}}, falta 1 hora para o encontro de fechamento oficial do Seminário Patrimônio Brasil, hoje às 19h30 (horário de Brasília), ao vivo no YouTube.\n\n'
       'No vídeo acima, o Prof. Marcio explica o que mudou para o patrimônio depois das eleições de 2026 e quem vai pagar essa conta (a partir de 1:14). Para ativar o lembrete, toque no botão abaixo.')
def req(url, body=None):
    r = urllib.request.Request(url, data=json.dumps(body).encode() if body else None, method='POST' if body else 'GET', headers=H)
    return json.loads(urllib.request.urlopen(r, timeout=60).read())
body = {'name': NOME, 'language': 'pt_BR', 'category': 'UTILITY', 'structure': {
    'header': {'format': 'VIDEO', 'example': VID}, 'body': {'text': TXT, 'examples': ['Maria']},
    'footer': {'text': 'Para parar mensagens, digite SAIR.'},
    'buttons': [{'type': 'URL', 'text': 'Ativar o lembrete', 'url': 'https://o.patrimoniobrasil.com.br/o-recado-do-marcio-ap'}], 'type': 'MEDIA'}}
try: d = req(f'{IB}/whatsapp/2/senders/{FROM}/templates', body); print(NOME, d.get('status'), d.get('category'), flush=True)
except urllib.error.HTTPError as e: print(NOME, e.code, e.read().decode()[:400], flush=True)
for _ in range(40):
    time.sleep(45)
    try: st = [(t['status'], t['category']) for t in req(f'{IB}/whatsapp/2/senders/{FROM}/templates')['templates'] if t['name'] == NOME]
    except Exception as e: print('falha de conexão', e, flush=True); continue
    print(time.strftime('%H:%M'), st, flush=True)
    if st and st[0][0] in ('APPROVED', 'REJECTED'): break
