"""tipo: script · atualizado: 2026-11-27
Template de Utilidade do vídeo "Holding familiar não é empresa: entenda as 3 fases" (YouTube 9ffeO4jrr6g), remetente 7946.
Cabeçalho: thumb "Só abrir a empresa x 3 fases" (escolhida por ele). Botão URL para o link medido ht34-3fases-ap.
Só cria e manda para aprovação da Meta; não envia nada. Uso: python3 -I cria_tpl_video3fases.py [--status]"""
import json, os, sys, urllib.request, urllib.error
IB, IK = os.environ['INFOBIP_BASE_URL'], os.environ['INFOBIP_API_KEY']
FROM = open(os.path.expanduser('~/.config/infobip/remetente_7946')).read().strip()
NOME = 'holding_total_2026_12_video_3fases_u1'
THUMB = 'https://storage.sendflow.pro/temp/sendapi-uploads/Aio89bRO1kRK04YffONkJaYGWe73/d3cd6450-510c-46eb-a490-1dcddfc33a55/ht34_yt_3fases_thumb.jpg'
LINK = 'https://o.holdingtotal.com.br/ht34-3fases-ap'
TEXTO = ('Olá, {{1}}! Gravei um vídeo novo no YouTube: holding familiar não é empresa, e eu explico por quê.\n\n'
         'Em 7 minutos eu mostro as três fases de uma holding familiar (constituição, institucionalização e preservação) '
         'e os pontos sensíveis de cada uma.\n\n'
         'Toque no botão abaixo para assistir.\n\n'
         'Prof. Marcio')
BOTOES = [{'type': 'URL', 'text': 'Assistir ao vídeo', 'url': LINK}]
H = {'Authorization': 'App ' + IK, 'Content-Type': 'application/json', 'Accept': 'application/json'}
def req(m, u, b=None):
    r = urllib.request.Request(IB + u, data=json.dumps(b).encode() if b else None, method=m, headers=H)
    try:
        with urllib.request.urlopen(r, timeout=90) as x: return x.status, json.loads(x.read() or b'{}')
    except urllib.error.HTTPError as e: return e.code, e.read().decode()[:800]
if __name__ == '__main__':
    if '--status' in sys.argv:
        s, d = req('GET', f'/whatsapp/2/senders/{FROM}/templates')
        for t in (d.get('templates', []) if isinstance(d, dict) else []):
            if t['name'] == NOME: print(t['name'], t.get('status'), t.get('category'), t.get('id'))
        sys.exit()
    assert len(TEXTO) <= 1024 and all(len(b['text']) <= 25 for b in BOTOES)
    st = {'header': {'format': 'IMAGE', 'example': THUMB}, 'body': {'text': TEXTO, 'examples': ['Maria']}, 'buttons': BOTOES, 'type': 'MEDIA'}
    print(req('POST', f'/whatsapp/2/senders/{FROM}/templates', {'name': NOME, 'language': 'pt_BR', 'category': 'UTILITY', 'structure': st}))
