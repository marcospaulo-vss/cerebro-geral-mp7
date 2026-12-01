"""2PB · Janela de 01/12 (MQL da calculadora): 2 templates de Utilidade no 2976, por ordem do Marcos Paulo em 01/12 11h50.
Texto dele, sem alterar. Convite (19h, imagem "E agora, qual é o próximo passo?") e confirmação depois do agendamento.
Só cria e acompanha a aprovação; o envio é só com ordem dele. Uso: python3 -I cria-tpl-2pb-reuniao.py"""
import json, os, time, urllib.request, urllib.error
IB, IK = os.environ['INFOBIP_BASE_URL'], os.environ['INFOBIP_API_KEY']; IB = IB if IB.startswith('http') else 'https://' + IB
FROM = open(os.path.expanduser('~/.config/infobip/remetente_2976')).read().strip()
H = {'Authorization': 'App ' + IK, 'Accept': 'application/json', 'Content-Type': 'application/json'}
IMG = 'https://storage.sendflow.pro/temp/sendapi-uploads/Aio89bRO1kRK04YffONkJaYGWe73/33ddfd44-5942-4f72-9dc4-966157466212/2pb-api-reuniao-proximo-passo.png'
CONVITE = ('Olá, {{1}}! Você viu quanto o inventário pode custar para a sua família. Agora, a pergunta é: a holding familiar é para você?\n\n'
           'Para responder, abrimos a *reunião preliminar*: uma conversa individual, pelo Zoom. Ela não é a Sessão de Viabilidade, vem antes dela.\n\n'
           'Assumimos o custo do tempo da nossa equipe porque nos preocupamos com as famílias que ainda não viram o tamanho do impacto que um inventário pode causar.\n\n'
           'A agenda fica aberta só até hoje, às 23h59. Use o mesmo e-mail e WhatsApp do cálculo.')
CONFIRMA = ('Olá, {{1}}! A sua reunião preliminar está marcada.\n\n'
            'Data: {{2}}\nHorário: {{3}} (Brasília)\nZoom: {{4}}\n\n'
            'Se precisar remarcar, responda aqui.')
TPLS = [
  {'name': 'pb_2pb_2026_12_reuniao_convite_u1', 'language': 'pt_BR', 'category': 'UTILITY', 'structure': {
    'header': {'format': 'IMAGE', 'example': IMG},
    'body': {'text': CONVITE, 'examples': ['Maria']},
    'footer': {'text': 'Para não receber mais, responda SAIR.'},
    'buttons': [{'type': 'URL', 'text': 'Escolher meu horário', 'url': 'https://patrimoniobrasil.com.br/agendar-reuniao'}], 'type': 'MEDIA'}},
  {'name': 'pb_2pb_2026_12_reuniao_confirmada_u1', 'language': 'pt_BR', 'category': 'UTILITY', 'structure': {
    'body': {'text': CONFIRMA, 'examples': ['Maria', '03/12/2026', '15h00', 'https://us06web.zoom.us/j/12345678901']}, 'type': 'TEXT'}},
]
def req(url, b=None):
    r = urllib.request.Request(url, data=json.dumps(b).encode() if b else None, method='POST' if b else 'GET', headers=H)
    return json.loads(urllib.request.urlopen(r, timeout=60).read())
for t in TPLS:
    try: d = req(f'{IB}/whatsapp/2/senders/{FROM}/templates', t); print(t['name'], d.get('status'), d.get('category'), flush=True)
    except urllib.error.HTTPError as e: print(t['name'], e.code, e.read().decode()[:400], flush=True)
nomes = {t['name'] for t in TPLS}
for _ in range(40):
    st = {t['name']: (t['status'], t['category']) for t in req(f'{IB}/whatsapp/2/senders/{FROM}/templates')['templates'] if t['name'] in nomes}
    print(time.strftime('%H:%M:%S'), st, flush=True)
    if len(st) == len(nomes) and all(s in ('APPROVED', 'REJECTED') for s, _ in st.values()): break
    time.sleep(30)
