"""Faltam 3 dias do PB (06/11), no 2976, versão final pedida pelo Marcos Paulo: toda a base, "acesso pendente" destacado no texto e na arte, botão de link "Ver".
Uso: python3 -I cria-tpl-ct-f3-pendente.py"""
import json, os, time, urllib.request, urllib.error
IB, IK, FROM = os.environ['INFOBIP_BASE_URL'], os.environ['INFOBIP_API_KEY'], '5521977052976'
IB = IB if IB.startswith('http') else 'https://' + IB
IMG = 'https://gist.githubusercontent.com/marcospaulo-vss/e09793edc0d59dcf45f504d949a8b8b7/raw/pb_cont_3_pendente.jpg'
H = {'Authorization': 'App ' + IK, 'Accept': 'application/json', 'Content-Type': 'application/json'}
TXT = 'Aviso aos inscritos: {{1}}, a sua vaga no Seminário Patrimônio Brasil está confirmada e faltam 3 dias: 09, 10 e 11/11, às 19h30 (horário de Brasília).\n\n⚠️ *SEU ACESSO AO GRUPO ESTÁ PENDENTE.*\n\nÉ por esse grupo que enviamos o link de cada transmissão, os materiais e os avisos de horário.\n\nPara ver, toque no botão abaixo.'
for pub in ('vip', 'geral'):
    nome = f'pb_2026_11_ct_f3_pendente_{pub}'; link = f'https://o.patrimoniobrasil.com.br/grupo-{pub}-0611'
    body = {'name': nome, 'language': 'pt_BR', 'category': 'UTILITY', 'structure': {
        'header': {'format': 'IMAGE', 'example': IMG}, 'body': {'text': TXT, 'examples': ['Maria']},
        'footer': {'text': 'Para parar mensagens, digite SAIR.'},
        'buttons': [{'type': 'URL', 'text': 'Ver', 'url': link}], 'type': 'MEDIA'}}
    req = urllib.request.Request(f'{IB}/whatsapp/2/senders/{FROM}/templates', data=json.dumps(body).encode(), method='POST', headers=H)
    try:
        with urllib.request.urlopen(req, timeout=60) as r: d = json.loads(r.read()); print(nome, r.status, d.get('status'), d.get('category'))
    except urllib.error.HTTPError as e: print(nome, e.code, e.read().decode()[:300])
    time.sleep(1)
