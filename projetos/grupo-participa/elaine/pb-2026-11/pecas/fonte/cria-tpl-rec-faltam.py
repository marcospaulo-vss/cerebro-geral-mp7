"""Templates da recuperação de grupo em contagem regressiva (03/11, pedido do Marcos Paulo: "faltam 6 dias", sem falar de pendência, sem botão de sair), no 2976.
Um por público: link do Switchy no corpo e no botão. {{1}} nome, {{2}} quanto falta ("6 dias").
Uso: python3 -I cria-tpl-rec-faltam.py"""
import json, os, urllib.request
IB, IK, FROM = os.environ['INFOBIP_BASE_URL'], os.environ['INFOBIP_API_KEY'], '5521977052976'
IMG = 'https://gist.githubusercontent.com/marcospaulo-vss/e09793edc0d59dcf45f504d949a8b8b7/raw/pb_rec_grupo_faltam6.jpg'
TXT = ('Aviso aos inscritos: {{1}}, faltam {{2}} para o Seminário Patrimônio Brasil: 09, 10 e 11/11, às 19h30 (horário de Brasília), com os especialistas do Patrimônio Brasil.\n\n'
       'O link de cada aula, os materiais e os avisos de horário são enviados no grupo de participantes.\n\n'
       'Entre agora no grupo pelo botão abaixo ou pelo link:\n%s')
for nome, link in (('pb_2026_11_rec_faltam_vip', 'https://o.patrimoniobrasil.com.br/grupo-vip-0311'), ('pb_2026_11_rec_faltam_geral', 'https://o.patrimoniobrasil.com.br/grupo-geral-0311')):
    body = {'name': nome, 'language': 'pt_BR', 'category': 'UTILITY', 'structure': {
        'header': {'format': 'IMAGE', 'example': IMG}, 'body': {'text': TXT % link, 'examples': ['Maria', '6 dias']},
        'footer': {'text': 'Seminário Patrimônio Brasil'},
        'buttons': [{'type': 'URL', 'text': 'Entrar no grupo', 'url': link}], 'type': 'MEDIA'}}
    req = urllib.request.Request(f'{IB}/whatsapp/2/senders/{FROM}/templates', data=json.dumps(body).encode(), method='POST',
        headers={'Authorization': 'App ' + IK, 'Content-Type': 'application/json', 'Accept': 'application/json'})
    try:
        with urllib.request.urlopen(req, timeout=60) as r: d = json.loads(r.read()); print(nome, r.status, d.get('status'), d.get('category'))
    except urllib.error.HTTPError as e: print(nome, e.code, e.read().decode()[:500])
