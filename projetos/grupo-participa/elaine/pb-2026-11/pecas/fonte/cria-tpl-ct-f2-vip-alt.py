"""Faltam 2 VIP do PB: principal e _b viraram Marketing em 07/11. Variantes no molde do pendente_vip do Faltam 3, aprovado como Utilidade: _c com o aviso de acesso pendente e botão Ver; _d com o aviso da inscrição, sem o destaque.
Só para quem está fora do grupo. Só cria, não envia. Uso: python3 -I cria-tpl-ct-f2-vip-alt.py"""
import json, os, time, urllib.request, urllib.error
IB, IK, FROM = os.environ['INFOBIP_BASE_URL'], os.environ['INFOBIP_API_KEY'], '5521977052976'
IB = IB if IB.startswith('http') else 'https://' + IB
IMG = 'https://gist.githubusercontent.com/marcospaulo-vss/e09793edc0d59dcf45f504d949a8b8b7/raw/pb_cont_2_ig.jpg'
LINK = 'https://o.patrimoniobrasil.com.br/grupo-vip-0711'
H = {'Authorization': 'App ' + IK, 'Accept': 'application/json', 'Content-Type': 'application/json'}
ABRE = 'Aviso aos inscritos: {{1}}, a sua vaga no Seminário Patrimônio Brasil está confirmada e faltam 2 dias: 09, 10 e 11/11, às 19h30 (horário de Brasília).\n\n'
GRUPO = 'É por esse grupo que enviamos o link de cada transmissão, os materiais e os avisos de horário.\n\n'
V = {'_c': ABRE + '⚠️ *SEU ACESSO AO GRUPO ESTÁ PENDENTE.*\n\n' + GRUPO + 'Para ver, toque no botão abaixo.',
     '_d': ABRE + 'Seu acesso ao grupo oficial no WhatsApp ainda não foi concluído.\n\n' + GRUPO + 'Para concluir, toque no botão abaixo.'}
for suf, txt in V.items():
    nome = 'pb_2026_11_ct_f2_vip' + suf
    body = {'name': nome, 'language': 'pt_BR', 'category': 'UTILITY', 'structure': {
        'header': {'format': 'IMAGE', 'example': IMG}, 'body': {'text': txt, 'examples': ['Maria']},
        'footer': {'text': 'Para parar mensagens, digite SAIR.'},
        'buttons': [{'type': 'URL', 'text': 'Ver', 'url': LINK}], 'type': 'MEDIA'}}
    req = urllib.request.Request(f'{IB}/whatsapp/2/senders/{FROM}/templates', data=json.dumps(body).encode(), method='POST', headers=H)
    try:
        with urllib.request.urlopen(req, timeout=60) as r: d = json.loads(r.read()); print(nome, r.status, d.get('status'), d.get('category'), flush=True)
    except urllib.error.HTTPError as e: print(nome, e.code, e.read().decode()[:300], flush=True)
    time.sleep(1)
