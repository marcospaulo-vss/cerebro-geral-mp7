"""Faltam 3 dias do PB (06/11), no 2976, modelo do melhor disparo (5 especialistas, 27/10): vaga confirmada e acesso ao grupo, sem link no corpo, botão de link "Ver detalhes".
_pend_: texto pedido pelo Marcos Paulo, "acesso pendente" para toda a base. _conf_: mesma estrutura, pedindo para conferir o acesso, verdadeiro também para quem já está no grupo.
Uso: python3 -I cria-tpl-ct-f3-pend.py"""
import json, os, time, urllib.request, urllib.error
IB, IK, FROM = os.environ['INFOBIP_BASE_URL'], os.environ['INFOBIP_API_KEY'], '5521977052976'
IB = IB if IB.startswith('http') else 'https://' + IB
IMG = 'https://gist.githubusercontent.com/marcospaulo-vss/e09793edc0d59dcf45f504d949a8b8b7/raw/pb_cont_3_ig.jpg'
H = {'Authorization': 'App ' + IK, 'Accept': 'application/json', 'Content-Type': 'application/json'}
A = 'Aviso aos inscritos: {{1}}, a sua vaga no Seminário Patrimônio Brasil está confirmada e faltam 3 dias: 09, 10 e 11/11, às 19h30 (horário de Brasília).\n\n'
Z = ' É por esse grupo que enviamos o link de cada transmissão, os materiais e os avisos de horário.\n\nPara ver os detalhes, toque no botão abaixo.'
TXT = {'pend': 'O seu acesso ao grupo de participantes está pendente.', 'conf': 'Confira se o seu acesso ao grupo de participantes está concluído.'}
for tipo, frase in TXT.items():
    for pub in ('vip', 'geral'):
        nome = f'pb_2026_11_ct_f3_{tipo}_{pub}'; link = f'https://o.patrimoniobrasil.com.br/grupo-{pub}-0611'
        body = {'name': nome, 'language': 'pt_BR', 'category': 'UTILITY', 'structure': {
            'header': {'format': 'IMAGE', 'example': IMG}, 'body': {'text': A + frase + Z, 'examples': ['Maria']},
            'footer': {'text': 'Para parar mensagens, digite SAIR.'},
            'buttons': [{'type': 'URL', 'text': 'Ver detalhes', 'url': link}], 'type': 'MEDIA'}}
        req = urllib.request.Request(f'{IB}/whatsapp/2/senders/{FROM}/templates', data=json.dumps(body).encode(), method='POST', headers=H)
        try:
            with urllib.request.urlopen(req, timeout=60) as r: d = json.loads(r.read()); print(nome, r.status, d.get('status'), d.get('category'))
        except urllib.error.HTTPError as e: print(nome, e.code, e.read().decode()[:300])
        time.sleep(1)
