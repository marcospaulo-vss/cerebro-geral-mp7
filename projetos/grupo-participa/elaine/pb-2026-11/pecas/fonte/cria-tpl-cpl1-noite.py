"""CPL 1 (09/11): falta 1 hora, ao vivo e ainda dá tempo. Texto dos docs da coluna COPY (aba API linhas 78 a 80), arte do grupo com o trio da noite.
Cria os templates, espera a aprovação e manda um teste de cada no 1203. Não dispara para a base. Uso: python3 -I cria-tpl-cpl1-noite.py
1ª rodada (12h34): cpl1_1hora Utilidade; cpl1_aovivo e cpl1_andamento Marketing (não usar).
2ª rodada (13h04): cpl1_aovivo_b Utilidade; cpl1_andamento_b Marketing (não usar).
3ª rodada (13h30): cpl1_andamento_c Marketing (não usar)."""
import json, os, time, urllib.request, urllib.error
IB, IK, FROM = os.environ['INFOBIP_BASE_URL'], os.environ['INFOBIP_API_KEY'], '5521977052976'
IB = IB if IB.startswith('http') else 'https://' + IB
G = 'https://gist.githubusercontent.com/marcospaulo-vss/e09793edc0d59dcf45f504d949a8b8b7/raw/'
H = {'Authorization': 'App ' + IK, 'Accept': 'application/json', 'Content-Type': 'application/json'}
TESTE = open(os.path.expanduser('~/.config/infobip/teste_1203')).read().strip()
L = 'https://o.patrimoniobrasil.com.br/'
TPL = {
 # _c: andamento_b virou Marketing ("ainda dá tempo"); molde do aovivo_b, que passou como Utilidade.
 'pb_2026_11_cpl1_andamento_c': ('pb_cpl1_grupo_tempo_d1b.jpg', L + 'cpl1-api-05', 'Entrar ao vivo agora',
   'Atualização da sua inscrição: {{1}}, a primeira transmissão do Seminário Patrimônio Brasil está acontecendo agora.\n\n'
   '*Entre ao vivo* pelo botão abaixo.'),
}
def req(url, body=None):
    r = urllib.request.Request(url, data=json.dumps(body).encode() if body else None, method='POST' if body else 'GET', headers=H)
    return json.loads(urllib.request.urlopen(r, timeout=60).read())
for nome, (img, link, bt, txt) in TPL.items():
    body = {'name': nome, 'language': 'pt_BR', 'category': 'UTILITY', 'structure': {
        'header': {'format': 'IMAGE', 'example': G + img}, 'body': {'text': txt, 'examples': ['Maria']},
        'footer': {'text': 'Para parar mensagens, digite SAIR.'},
        'buttons': [{'type': 'URL', 'text': bt, 'url': link}], 'type': 'MEDIA'}}
    try: d = req(f'{IB}/whatsapp/2/senders/{FROM}/templates', body); print(nome, d.get('status'), d.get('category'), flush=True)
    except urllib.error.HTTPError as e: print(nome, e.code, e.read().decode()[:300], flush=True)
feitos = set()
for _ in range(90):
    st = {t['name']: (t['status'], t['category']) for t in req(f'{IB}/whatsapp/2/senders/{FROM}/templates')['templates'] if t['name'] in TPL}
    print(time.strftime('%H:%M'), st, flush=True)
    for nome, (s, c) in st.items():
        if nome in feitos or s not in ('APPROVED', 'REJECTED'): continue
        feitos.add(nome)
        if s == 'APPROVED':
            m = {'from': FROM, 'to': TESTE, 'callbackData': 'teste-' + nome, 'content': {'templateName': nome, 'language': 'pt_BR',
                 'templateData': {'body': {'placeholders': ['Marcos']}, 'header': {'type': 'IMAGE', 'mediaUrl': G + TPL[nome][0]}}}}
            print('TESTE', nome, c, req(IB + '/whatsapp/1/message/template', {'messages': [m]})['messages'][0]['status']['groupName'], flush=True)
        else: print('REPROVADO', nome, flush=True)
    if len(feitos) == len(TPL): break
    time.sleep(60)
