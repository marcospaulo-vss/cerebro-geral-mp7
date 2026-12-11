"""tipo: script · atualizado: 2026-12-08
Templates de Utilidade (7946) da divulgação do vídeo "O que acontece se o credor vier atrás das quotas?" (api-yt-01).
Copy: ../copy/video-credor-quotas.md. Uso: python3 -I cria_tpl_video_credor.py [--status]"""
import json, os, sys, urllib.request, urllib.error
D = os.path.expanduser('~/.config/infobip/')
IB, IK = 'https://8k6q23.api-us.infobip.com', open(D + 'api_key').read().strip()
FROM = open(D + 'remetente_7946').read().strip()
H = {'Authorization': 'App ' + IK, 'Accept': 'application/json', 'Content-Type': 'application/json'}
LINK = 'https://o.holdingtotal.com.br/credor-vier-atras-das-quotas-ap'
THUMB = 'https://i.ytimg.com/vi/X7hRwAwIRls/maxresdefault.jpg'
TXT = ('Olá, {{1}}. Este é um aviso referente ao seu cadastro com o Prof. Marcio: o vídeo "O que acontece se o credor vier atrás das quotas?" está disponível para você no link abaixo.\n\n'
       'Nele, o Prof. Marcio mostra as 4 situações em que a cláusula de impenhorabilidade não protege as quotas doadas.\n\n'
       'Toque em Assistir ao vídeo para acessar.')
TPL = {'holding_total_2026_12_video_credor_u1i': True, 'holding_total_2026_12_video_credor_u1': False}
def req(url, b=None):
    r = urllib.request.Request(url, data=json.dumps(b).encode() if b else None, method='POST' if b else 'GET', headers=H)
    return json.loads(urllib.request.urlopen(r, timeout=60).read())
def existentes(): return {t['name']: t for t in req(f'{IB}/whatsapp/2/senders/{FROM}/templates')['templates']}
if __name__ == '__main__':
    ja = existentes()
    for nome, img in TPL.items():
        if nome in ja or '--status' in sys.argv: continue
        s = {'body': {'text': TXT, 'examples': ['Maria']}, 'type': 'MEDIA' if img else 'TEXT',
             'buttons': [{'type': 'URL', 'text': 'Assistir ao vídeo', 'url': LINK}]}
        if img: s['header'] = {'format': 'IMAGE', 'example': THUMB}
        try: d = req(f'{IB}/whatsapp/2/senders/{FROM}/templates', {'name': nome, 'language': 'pt_BR', 'category': 'UTILITY', 'structure': s}); print(nome, 'enviado', d.get('status'), d.get('category'))
        except urllib.error.HTTPError as e: print(nome, 'ERRO', e.code, e.read().decode()[:300])
    ja = existentes()
    for nome in TPL: t = ja.get(nome, {}); print(nome, t.get('status', '-'), t.get('category', '-'))
