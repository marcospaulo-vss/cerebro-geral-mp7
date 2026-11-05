"""Recuperação "faltam 4 dias" do PB (05/11), no 2976, um template por público, só para quem está inscrito e fora do grupo.
Formato do último aprovado como Utilidade (L4c): imagem, link no corpo e no botão, saída no rodapé, sem botão de sair.
Versão principal: o texto de cpl/contagem/api/ct-f4-*.md. Reserva _b: sem o parágrafo do meio, para o caso de a Meta classificar a principal como Marketing.
Uso: python3 -I cria-tpl-rec-f4.py [--status]"""
import json, os, sys, time, urllib.request, urllib.error
IB, IK, FROM = os.environ['INFOBIP_BASE_URL'], os.environ['INFOBIP_API_KEY'], '5521977052976'
IMG = 'https://gist.githubusercontent.com/marcospaulo-vss/e09793edc0d59dcf45f504d949a8b8b7/raw/pb_cont_4_ig.jpg'
H = {'Authorization': 'App ' + IK, 'Accept': 'application/json'}
if '--status' in sys.argv:
    d = json.load(urllib.request.urlopen(urllib.request.Request(f'{IB}/whatsapp/2/senders/{FROM}/templates', headers=H), timeout=60))
    for t in sorted(d['templates'], key=lambda t: t['name']):
        if t['name'].startswith('pb_2026_11_rec_f4'): print(t['name'], t['status'], t['category'])
    sys.exit()
A = '{{1}}, faltam 4 dias para o Seminário Patrimônio Brasil: 09, 10 e 11/11, sempre às 19h30 (horário de Brasília).\n\nSua inscrição está confirmada, mas os avisos e o link de cada transmissão saem pelo grupo oficial no WhatsApp, e você ainda não entrou.\n\n'
M = 'A gente não quer que você chegue até aqui e fique de fora justamente das noites que falam da sua família.\n\n'
Z = '*Entre agora no grupo* pelo botão abaixo ou pelo link:\n%s'
for pub in ('vip', 'geral'):
    link = f'https://o.patrimoniobrasil.com.br/grupo-{pub}-0511'
    for suf, txt in (('', A + M + Z), ('_b', A + Z)):
        nome = f'pb_2026_11_rec_f4_{pub}{suf}'
        body = {'name': nome, 'language': 'pt_BR', 'category': 'UTILITY', 'structure': {
            'header': {'format': 'IMAGE', 'example': IMG}, 'body': {'text': txt % link, 'examples': ['Maria']},
            'footer': {'text': 'Para parar mensagens, digite SAIR.'},
            'buttons': [{'type': 'URL', 'text': 'Entrar no grupo agora', 'url': link}], 'type': 'MEDIA'}}
        req = urllib.request.Request(f'{IB}/whatsapp/2/senders/{FROM}/templates', data=json.dumps(body).encode(), method='POST', headers={**H, 'Content-Type': 'application/json'})
        try:
            with urllib.request.urlopen(req, timeout=60) as r: d = json.loads(r.read()); print(nome, r.status, d.get('status'), d.get('category'))
        except urllib.error.HTTPError as e: print(nome, e.code, e.read().decode()[:300])
        time.sleep(1)
