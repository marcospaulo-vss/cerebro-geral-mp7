"""Falta 1 do PB (08/11): os 3 modelos de copy de API, todos com o link da primeira noite (live 1, YouTube) no botão.
Pedido do Marcos Paulo: enviar para todos os inscritos com o link da live 1. Só cria, não envia. Uso: python3 -I cria-tpl-ct-f1-live.py"""
import json, os, urllib.request, urllib.error
IB, IK, FROM = os.environ['INFOBIP_BASE_URL'], os.environ['INFOBIP_API_KEY'], '5521977052976'
IB = IB if IB.startswith('http') else 'https://' + IB
G = 'https://gist.githubusercontent.com/marcospaulo-vss/e09793edc0d59dcf45f504d949a8b8b7/raw/'
LINK = 'https://o.patrimoniobrasil.com.br/ct-f1-g'
H = {'Authorization': 'App ' + IK, 'Accept': 'application/json', 'Content-Type': 'application/json'}
P = ('*09/11* · Será que a sua família precisa de estruturação patrimonial?\n'
     '*10/11* · Como evitar o inventário e proteger o seu patrimônio\n'
     '*11/11* · A ferramenta que protege o seu patrimônio de vez')
TPL = {
 'pb_2026_11_ct_f1_live_a': ('pb_falta1_prog_a_v2.jpg',
   'Lembrete da sua inscrição: {{1}}, o Seminário Patrimônio Brasil começa amanhã, segunda, 09/11, às 19h30 (horário de Brasília).\n\n'
   'Programação:\n' + P + '\n\n'
   'O link da primeira transmissão já está disponível. Para acessar, toque no botão abaixo.'),
 'pb_2026_11_ct_f1_live_b': ('pb_falta1_prog_b_v2.jpg',
   'Lembrete da sua inscrição: {{1}}, falta 1 dia para o Seminário Patrimônio Brasil. São três encontros, sempre às 19h30 (horário de Brasília):\n\n'
   '1. Segunda, 09/11: Será que a sua família precisa de estruturação patrimonial?\n'
   '2. Terça, 10/11: Como evitar o inventário e proteger o seu patrimônio\n'
   '3. Quarta, 11/11: A ferramenta que protege o seu patrimônio de vez\n\n'
   'O link do primeiro encontro já está disponível. Para acessar, toque no botão abaixo.'),
 'pb_2026_11_ct_f1_live_c': ('pb_falta1_prog_c_v2.jpg',
   'Aviso aos inscritos: {{1}}, falta 1 dia para o Seminário Patrimônio Brasil: 09, 10 e 11/11, às 19h30 (horário de Brasília).\n\n'
   '⚠️ *O LINK DA PRIMEIRA TRANSMISSÃO JÁ ESTÁ DISPONÍVEL.*\n\n'
   '09/11 · Sua família precisa de estruturação patrimonial?\n'
   '10/11 · Como evitar o inventário e proteger o seu patrimônio\n'
   '11/11 · A ferramenta que protege o seu patrimônio de vez\n\n'
   'Para ver, toque no botão abaixo.'),
}
for nome, (img, txt) in TPL.items():
    body = {'name': nome, 'language': 'pt_BR', 'category': 'UTILITY', 'structure': {
        'header': {'format': 'IMAGE', 'example': G + img}, 'body': {'text': txt, 'examples': ['Maria']},
        'footer': {'text': 'Para parar mensagens, digite SAIR.'},
        'buttons': [{'type': 'URL', 'text': 'Ver', 'url': LINK}], 'type': 'MEDIA'}}
    req = urllib.request.Request(f'{IB}/whatsapp/2/senders/{FROM}/templates', data=json.dumps(body).encode(), method='POST', headers=H)
    try:
        with urllib.request.urlopen(req, timeout=60) as r: d = json.loads(r.read()); print(nome, r.status, d.get('status'), d.get('category'))
    except urllib.error.HTTPError as e: print(nome, e.code, e.read().decode()[:300])
