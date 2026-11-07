"""Faltam 2 GERAL do PB: mesmo texto do pb_2026_11_ct_f2_vip_c (acesso pendente, aprovado como Utilidade em 07/11), com o link do grupo GERAL. Pedido do Marcos Paulo: "seu acesso está pendente" para VIP e GERAL.
Só para quem está fora do grupo. Só cria, não envia. Uso: python3 -I cria-tpl-ct-f2-geral-c.py"""
import json, os, urllib.request, urllib.error
IB, IK, FROM = os.environ['INFOBIP_BASE_URL'], os.environ['INFOBIP_API_KEY'], '5521977052976'
IB = IB if IB.startswith('http') else 'https://' + IB
IMG = 'https://gist.githubusercontent.com/marcospaulo-vss/e09793edc0d59dcf45f504d949a8b8b7/raw/pb_cont_2_ig.jpg'
LINK = 'https://o.patrimoniobrasil.com.br/grupo-geral-0711'
H = {'Authorization': 'App ' + IK, 'Accept': 'application/json', 'Content-Type': 'application/json'}
TXT = ('Aviso aos inscritos: {{1}}, a sua vaga no Seminário Patrimônio Brasil está confirmada e faltam 2 dias: 09, 10 e 11/11, às 19h30 (horário de Brasília).\n\n'
       '⚠️ *SEU ACESSO AO GRUPO ESTÁ PENDENTE.*\n\n'
       'É por esse grupo que enviamos o link de cada transmissão, os materiais e os avisos de horário.\n\n'
       'Para ver, toque no botão abaixo.')
nome = 'pb_2026_11_ct_f2_geral_c'
body = {'name': nome, 'language': 'pt_BR', 'category': 'UTILITY', 'structure': {
    'header': {'format': 'IMAGE', 'example': IMG}, 'body': {'text': TXT, 'examples': ['Maria']},
    'footer': {'text': 'Para parar mensagens, digite SAIR.'},
    'buttons': [{'type': 'URL', 'text': 'Ver', 'url': LINK}], 'type': 'MEDIA'}}
req = urllib.request.Request(f'{IB}/whatsapp/2/senders/{FROM}/templates', data=json.dumps(body).encode(), method='POST', headers=H)
try:
    with urllib.request.urlopen(req, timeout=60) as r: d = json.loads(r.read()); print(nome, r.status, d.get('status'), d.get('category'))
except urllib.error.HTTPError as e: print(nome, e.code, e.read().decode()[:300])
