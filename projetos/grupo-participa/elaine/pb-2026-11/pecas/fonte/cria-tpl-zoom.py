"""CPL 5 (13/11): aviso de que o tira-dúvidas das 17h é no Zoom; baixar o Zoom; o link sai no grupo. Utilidade no 2976, botão para o grupo (VIP e GERAL)."""
import json, os, time, urllib.request, urllib.error
IB, IK = os.environ['INFOBIP_BASE_URL'], os.environ['INFOBIP_API_KEY']; IB = IB if IB.startswith('http') else 'https://' + IB
FROM = '5521977052976'; H = {'Authorization': 'App ' + IK, 'Accept': 'application/json', 'Content-Type': 'application/json'}
IMG = 'https://gist.githubusercontent.com/marcospaulo-vss/e09793edc0d59dcf45f504d949a8b8b7/raw/pb_cpl5_aviso_api.jpg'
TXT = ('Aviso sobre a sua inscrição: {{1}}, o tira-dúvidas de hoje do Seminário Patrimônio Brasil, às 17h (horário de Brasília), será pelo Zoom.\n\n'
       'Baixe o aplicativo Zoom no seu celular ou computador. O link da sala será enviado no grupo do seminário: toque no botão abaixo para entrar no grupo.')
TPL = {'pb_2026_11_zoom_vip_u1': 'https://o.patrimoniobrasil.com.br/zoom-grupo-vip-ap', 'pb_2026_11_zoom_geral_u1': 'https://o.patrimoniobrasil.com.br/zoom-grupo-geral-ap'}
def req(url, b=None):
    r = urllib.request.Request(url, data=json.dumps(b).encode() if b else None, method='POST' if b else 'GET', headers=H)
    return json.loads(urllib.request.urlopen(r, timeout=60).read())
for n, link in TPL.items():
    body = {'name': n, 'language': 'pt_BR', 'category': 'UTILITY', 'structure': {'header': {'format': 'IMAGE', 'example': IMG}, 'body': {'text': TXT, 'examples': ['Maria']},
            'footer': {'text': 'Para parar mensagens, digite SAIR.'}, 'buttons': [{'type': 'URL', 'text': 'Entrar no grupo', 'url': link}], 'type': 'MEDIA'}}
    try: d = req(f'{IB}/whatsapp/2/senders/{FROM}/templates', body); print(n, d.get('status'), d.get('category'), flush=True)
    except urllib.error.HTTPError as e: print(n, e.code, e.read().decode()[:300], flush=True)
for _ in range(60):
    st = {t['name']: (t['status'], t['category']) for t in req(f'{IB}/whatsapp/2/senders/{FROM}/templates')['templates'] if t['name'] in TPL}
    print(time.strftime('%H:%M:%S'), st, flush=True)
    if len(st) == 2 and all(s in ('APPROVED', 'REJECTED') for s, c in st.values()): break
    time.sleep(30)
