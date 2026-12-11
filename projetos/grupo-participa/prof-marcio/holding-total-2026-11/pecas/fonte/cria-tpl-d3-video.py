"""HT33 meteórico M1, sexta 13/11: API para a base toda (listas 02 a 12) com o link direto para o vídeo (/eo5/).
Três versões para ver qual a Meta aprova como Utilidade: v1 texto original do MD, v2 texto do e-mail, v3 utilidade.
Remetente: final 7946 (Holding Total), lido de ~/.config/infobip/remetente_7946.
Uso: python3 -I cria-tpl-d3-video.py [--status]"""
import json, os, sys, time, urllib.request, urllib.error
IB, IK = os.environ['INFOBIP_BASE_URL'], os.environ['INFOBIP_API_KEY']
FROM = open(os.path.expanduser('~/.config/infobip/remetente_7946')).read().strip()
IB = 'https://' + IB.replace('https://', '')
H = {'Authorization': 'App ' + IK, 'Accept': 'application/json'}
PRE = 'ht33_m1_d3_video_'
if '--status' in sys.argv:
    d = json.load(urllib.request.urlopen(urllib.request.Request(f'{IB}/whatsapp/2/senders/{FROM}/templates', headers=H), timeout=60))
    for t in sorted(d['templates'], key=lambda t: t['name']):
        if t['name'].startswith(PRE): print(t['name'], t['status'], t['category'])
    sys.exit()
KS = open(os.path.expanduser('~/.config/switchy/api_key')).read().strip()
IMG = 'https://gist.githubusercontent.com/marcospaulo-vss/aa50813bc4a2fa1e52bae49a6da26a44/raw/ht33_gif_aberta_v1.jpg'
VID = 'https://holdingtotal.com.br/eo5/?utm_source=infobip&utm_medium=api&utm_campaign=ht33-m1&utm_content=api-d3-video-'
LENCO = '2027 pode ser o melhor ano do seu escritório, e hoje é o dia de decidir de que lado você vai estar: de quem chora ou de quem vende o lenço.'
V = {
 'v1': ('o-video-de-hoje-ap', 'Assistir ao vídeo',
  'Olá, {{1}}. Abriu agora a oportunidade única que eu preparei para você.\n\n' + LENCO +
  '\n\nEla vale só hoje, sexta-feira, 13/11, até as 19h (horário de Brasília). Eu gravei um vídeo explicando tudo: assista no botão abaixo, com calma e até o final.\n\nProf. Marcio Carvalho de Sá'),
 'v2': ('abriu-so-hoje-ap', 'Assistir ao vídeo',
  'Abriu. Só hoje, até as 19h.\n\n{{1}}, a oportunidade única que eu preparei para você está aberta agora.\n\n' + LENCO +
  '\n\nNo vídeo, eu explico o que preparei e por que ela fica aberta só até as 19h de hoje, sexta-feira, 13/11 (horário de Brasília). Assista no botão abaixo.\n\nHolding familiar é método, não é improviso.\nForte abraço,\nProf. Marcio'),
 'v3': ('video-disponivel-ap', 'Acessar o vídeo',
  'Aviso: o vídeo de hoje já está disponível.\n\n{{1}}, você está recebendo este aviso porque se cadastrou em um evento sobre holding familiar com o Prof. Marcio Carvalho de Sá.\n\n'
  'O vídeo explica o que muda em 2027 para quem trabalha com holding familiar e fica disponível hoje, sexta-feira, 13/11, até as 19h (horário de Brasília).\n\nAcesse pelo botão abaixo.'),
}
for v, (slug, bot, corpo) in V.items():
    req = urllib.request.Request('https://api.switchy.io/v1/links/create', data=json.dumps({'link': {'domain': 'o.holdingtotal.com.br', 'id': slug, 'url': VID + v, 'title': f'HT33 M1 API d3 vídeo {v} (13/11)', 'tags': ['ht33', 'holding-total-2026-11', 'meteorico', 'api']}}).encode(), headers={'Api-Authorization': KS, 'Content-Type': 'application/json'}, method='POST')
    try: urllib.request.urlopen(req, timeout=60); print('link', slug)
    except urllib.error.HTTPError as e: print('link', slug, e.code, e.read().decode()[:120])
    nome = PRE + v
    body = {'name': nome, 'language': 'pt_BR', 'category': 'UTILITY', 'structure': {'header': {'format': 'IMAGE', 'example': IMG}, 'body': {'text': corpo, 'examples': ['Maria']},
        'footer': {'text': 'Para parar de receber mensagens, digite SAIR.'}, 'buttons': [{'type': 'URL', 'text': bot, 'url': 'https://o.holdingtotal.com.br/' + slug}], 'type': 'MEDIA'}}
    r = urllib.request.Request(f'{IB}/whatsapp/2/senders/{FROM}/templates', data=json.dumps(body).encode(), method='POST', headers={**H, 'Content-Type': 'application/json'})
    try:
        with urllib.request.urlopen(r, timeout=60) as x: d = json.loads(x.read()); print(nome, x.status, d.get('status'), d.get('category'))
    except urllib.error.HTTPError as e: print(nome, e.code, e.read().decode()[:300])
    time.sleep(1)
