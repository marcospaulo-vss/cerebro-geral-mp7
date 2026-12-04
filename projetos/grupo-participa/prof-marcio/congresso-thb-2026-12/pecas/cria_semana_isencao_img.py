import json, os, urllib.request, urllib.error
T = ('Olá, {{1}}. Aviso sobre o seu programa {{2}}: a sua isenção da taxa de inscrição no '
     '1º Congresso Online de Estruturação Patrimonial e de Negócios (11, 12 e 13 de dezembro, pelo Zoom) '
     'ainda não foi confirmada.\n\n'
     'O prazo para confirmar a isenção é 10/12. Para confirmar, use o botão abaixo.\n\n'
     'Prof. Marcio Carvalho de Sá')
TPL = {'name': 'congresso_thb_2026_12_semana_isencao_img_u2', 'language': 'pt_BR', 'category': 'UTILITY',
       'structure': {'header': {'format': 'IMAGE', 'example': 'https://storage.sendflow.pro/temp/sendapi-uploads/Aio89bRO1kRK04YffONkJaYGWe73/ab849ae9-b236-4a17-b6dc-e34f37d2affe/congresso-aviso-isencao.jpg'}, 'body': {'text': T, 'examples': ['Marcos', 'Time Holding Brasil']},
                     'buttons': [{'type': 'URL', 'text': 'Confirmar isenção',
                                  'url': 'https://o.timeholdingbrasil.com.br/{{1}}',
                                  'example': 'https://o.timeholdingbrasil.com.br/falta-uma-semana-membro-ap'}], 'type': 'MEDIA'}}
IB, IK = os.environ['INFOBIP_BASE_URL'], os.environ['INFOBIP_API_KEY']
r = urllib.request.Request(f'{IB}/whatsapp/2/senders/5521987717946/templates', data=json.dumps(TPL).encode(), method='POST',
    headers={'Authorization': 'App ' + IK, 'Content-Type': 'application/json', 'Accept': 'application/json'})
try:
    with urllib.request.urlopen(r, timeout=90) as x: print(x.status, x.read()[:400])
except urllib.error.HTTPError as e: print(e.code, e.read()[:600])
