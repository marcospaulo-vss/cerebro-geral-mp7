"""HT33, Meteórico 2: API do vídeo (qua 18/11, ordem dele ~10h20: "mandar uma api agora pedindo para o pessoal assistir o vídeo").
Duas versões em Utilidade: _u com o texto dele do grupo das 9h (adaptado para API) e _aviso_u curta, de aviso. Arte ht33_m2_api_video.jpg.
Botão de URL dinâmica o.holdingtotal.com.br/{{1}} com os m2-api-NN (página do vídeo fp6).
Uso: python3 -I cria-tpl-m2-api-video.py [--tpl NOME CATEGORIA A|B] [--status]"""
import json, os, sys, urllib.request, urllib.error
IB, IK = os.environ['INFOBIP_BASE_URL'], os.environ['INFOBIP_API_KEY']
IB = 'https://' + IB.replace('https://', '')
FROM = open(os.path.expanduser('~/.config/infobip/remetente_7946')).read().strip()
H = {'Authorization': 'App ' + IK, 'Accept': 'application/json'}
IMG = 'https://gist.githubusercontent.com/marcospaulo-vss/aa50813bc4a2fa1e52bae49a6da26a44/raw/750aa2c31d616dee7af5a96d462f6c645dd31016/ht33_m2_api_video.jpg'
RODAPE = 'Para não receber mais, responda SAIR'
TEXTOS = {
 'A': ('Olá, {{1}}. Aqui é o Prof. Marcio.\n\n'
  'Está no ar o vídeo que eu prometi para hoje às 9h: o que o STF decidiu em outubro sobre o ITBI na holding familiar, quem agora pode passar por essa porta, os limites que ainda derrubam a imunidade e em qual célula o imóvel entra para não bater neles.\n\n'
  'Leva menos de 10 minutos. Assista agora, com calma, do começo ao fim.'),
 'B': ('Olá, {{1}}. O vídeo de hoje, 18/11, do Prof. Marcio sobre a decisão do STF a respeito do ITBI na holding familiar já está disponível.\n\n'
  'Duração: menos de 10 minutos. Para assistir, toque no botão abaixo.'),
 'C': ('Aviso: o vídeo do encontro de hoje, 18/11, com o Prof. Marcio Carvalho de Sá já está disponível.\n\n'
  '{{1}}, você está recebendo este aviso porque recebeu o convite para este encontro.\n\n'
  'O vídeo explica a decisão do STF de outubro sobre a imunidade do ITBI na integralização de imóveis em holding, os limites da decisão e qual célula usar. Duração: menos de 10 minutos.\n\n'
  'Acesse pelo botão abaixo.'),
}
if '--tpl' in sys.argv:
    i = sys.argv.index('--tpl'); nome, cat, v = sys.argv[i + 1], sys.argv[i + 2], sys.argv[i + 3]
    body = {'name': nome, 'language': 'pt_BR', 'category': cat, 'structure': {
        'header': {'format': 'IMAGE', 'example': IMG}, 'body': {'text': TEXTOS[v], 'examples': ['Maria']}, 'footer': {'text': RODAPE},
        'buttons': [{'type': 'URL', 'text': 'Assistir ao vídeo', 'url': 'https://o.holdingtotal.com.br/{{1}}', 'example': 'https://o.holdingtotal.com.br/m2-api-09'}], 'type': 'MEDIA'}}
    r = urllib.request.Request(f'{IB}/whatsapp/2/senders/{FROM}/templates', data=json.dumps(body).encode(), method='POST', headers={**H, 'Content-Type': 'application/json'})
    try:
        with urllib.request.urlopen(r, timeout=60) as x: d = json.loads(x.read()); print(nome, x.status, d.get('status'), d.get('category'))
    except urllib.error.HTTPError as e: print(nome, e.code, e.read().decode()[:400])
if '--status' in sys.argv:
    d = json.load(urllib.request.urlopen(urllib.request.Request(f'{IB}/whatsapp/2/senders/{FROM}/templates', headers=H), timeout=60))
    for t in sorted(d['templates'], key=lambda t: t['name']):
        if t['name'].startswith('ht33_m2_video'): print(t['name'], t['status'], t['category'])
