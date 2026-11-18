"""Fechamento oficial 18/11 (cópia do cria-tpl-cpl3.py). Original: CPL 3 (11/11; cópia do cria-tpl-cpl2.py): templates de API do dia pelo 2976, no molde dos que passaram como Utilidade em 09/11 (hoje_e, 1hora_e, aovivo_f2), com "terceiro e último encontro"
e link próprio por peça. O pedido de comentário (ESTOU INDO, AGUARDANDO) fica na arte, para o texto continuar Utilidade. Não envia teste: o teste vai com a arte final.
Uso: python3 -I cria-tpl-cpl3.py"""
import json, os, time, urllib.request, urllib.error
IB, IK, FROM = os.environ['INFOBIP_BASE_URL'], os.environ['INFOBIP_API_KEY'], '5521977052976'
IB = IB if IB.startswith('http') else 'https://' + IB
G = 'https://gist.githubusercontent.com/marcospaulo-vss/e09793edc0d59dcf45f504d949a8b8b7/raw/'
H = {'Authorization': 'App ' + IK, 'Accept': 'application/json', 'Content-Type': 'application/json'}
L = 'https://o.patrimoniobrasil.com.br/'
AV = ('Lembrete da sua inscrição: {{1}}, o encontro de fechamento oficial do Seminário Patrimônio Brasil já começou (19h30, horário de Brasília), ao vivo no YouTube.\n\n'
      'Para acessar, toque no botão abaixo.')
TP = ('Lembrete da sua inscrição: {{1}}, o encontro de fechamento oficial do Seminário Patrimônio Brasil está acontecendo agora, ao vivo no YouTube.\n\n'
      'Ainda dá tempo de assistir. Para acessar, toque no botão abaixo.')
TPL = {
 'pb_2026_11_fd_hoje': ('pb_cpl3_hoje_v2.jpg', L + 'a-noite-que-ficou-ap', 'Ativar o lembrete',
   'Lembrete da sua inscrição: {{1}}, o encontro de fechamento oficial do Seminário Patrimônio Brasil é hoje, quarta, 18/11, às 19h30 (horário de Brasília), ao vivo no YouTube.\n\n'
   'Hoje você vê o que o cenário depois das eleições muda para o patrimônio da sua família. Para ativar o lembrete, toque no botão abaixo.'),
 'pb_2026_11_fd_tarde': ('pb_cpl3_hoje_v2.jpg', L + 'hoje-as-19h30-ap', 'Ativar o lembrete',
   'Lembrete da sua inscrição: {{1}}, o encontro de fechamento oficial do Seminário Patrimônio Brasil começa hoje às 19h30 (horário de Brasília), ao vivo no YouTube.\n\n'
   'O link de acesso já está disponível. Para ativar o lembrete, toque no botão abaixo.'),
 'pb_2026_11_fd_1hora': ('pb_cpl3_1hora_v3.jpg', L + 'falta-uma-hora-ap', 'Ativar o lembrete',
   'Lembrete da sua inscrição: {{1}}, falta 1 hora para o encontro de fechamento oficial do Seminário Patrimônio Brasil, às 19h30 (horário de Brasília), ao vivo no YouTube.\n\n'
   '*Ative agora o lembrete* pelo botão abaixo, para entrar assim que começar.'),
 'pb_2026_11_fd_aovivo': ('pb_cpl3_aovivo_v3.jpg', L + 'comecou-agora-ap', 'Acessar', AV),
 'pb_2026_11_fd_tempo': ('pb_cpl3_tempo_v3.jpg', L + 'ainda-da-para-entrar-ap', 'Acessar', TP),
 'pb_2026_11_fd_tempo2': ('pb_cpl3_tempo_v3.jpg', L + 'ainda-da-para-entrar-2-ap', 'Acessar', TP),
 'pb_2026_11_fd_tempo3': ('pb_cpl3_tempo_v3.jpg', L + 'ainda-da-para-entrar-3-ap', 'Acessar', TP),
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
    except Exception as e: print(nome, 'falha de conexão', e, flush=True)
for _ in range(90):
    try: st = {t['name']: (t['status'], t['category']) for t in req(f'{IB}/whatsapp/2/senders/{FROM}/templates')['templates'] if t['name'] in TPL}
    except Exception as e: print('falha de conexão', e, flush=True); time.sleep(60); continue
    print(time.strftime('%H:%M'), st, flush=True)
    if all(s in ('APPROVED', 'REJECTED') for s, c in st.values()) and len(st) == len(TPL): break
    time.sleep(60)
