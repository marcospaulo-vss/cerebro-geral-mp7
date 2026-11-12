"""REPLAY (12/11; cópia do cria-tpl-cpl3.py, pedido do Marcos Paulo: "a mesma coisa dos CPLs"). Antes: CPL 3 (11/11; cópia do cria-tpl-cpl2.py): templates de API do dia pelo 2976, no molde dos que passaram como Utilidade em 09/11 (hoje_e, 1hora_e, aovivo_f2), com "terceiro e último encontro"
e link próprio por peça. O pedido de comentário (ESTOU INDO, AGUARDANDO) fica na arte, para o texto continuar Utilidade. Não envia teste: o teste vai com a arte final.
Uso: python3 -I cria-tpl-cpl3.py"""
import json, os, time, urllib.request, urllib.error
IB, IK, FROM = os.environ['INFOBIP_BASE_URL'], os.environ['INFOBIP_API_KEY'], '5521977052976'
IB = IB if IB.startswith('http') else 'https://' + IB
G = 'https://gist.githubusercontent.com/marcospaulo-vss/e09793edc0d59dcf45f504d949a8b8b7/raw/'
H = {'Authorization': 'App ' + IK, 'Accept': 'application/json', 'Content-Type': 'application/json'}
L = 'https://o.patrimoniobrasil.com.br/'
AV = ('Lembrete da sua inscrição: {{1}}, o encontro de hoje do Seminário Patrimônio Brasil já começou (19h30, horário de Brasília).\n\n'
      'Para acessar, toque no botão abaixo.')
TPL = {
 'pb_2026_11_rep_hoje': ('pb_rep_apihoje.jpg', L + 'de-novo-hoje-ap', 'Ativar o lembrete',
   'Lembrete da sua inscrição: {{1}}, hoje, quinta, 12/11, às 19h30 (horário de Brasília), o Seminário Patrimônio Brasil reapresenta o terceiro encontro, com os especialistas respondendo às dúvidas ao vivo.\n\n'
   'Se você não conseguiu assistir ontem, ou quer assistir com a sua família, toque no botão abaixo para ativar o lembrete.'),
 'pb_2026_11_rep_1hora': ('pb_rep_1hora.jpg', L + 'falta-1h-hoje-ap', 'Ativar o lembrete',
   'Lembrete da sua inscrição: {{1}}, falta 1 hora para o encontro de hoje do Seminário Patrimônio Brasil, às 19h30 (horário de Brasília).\n\n'
   'Os especialistas reapresentam o terceiro encontro e respondem às dúvidas ao vivo.\n\n'
   '*Ative agora o lembrete* pelo botão abaixo, para entrar assim que começar.'),
 'pb_2026_11_rep_aovivo': ('pb_rep_aovivo.jpg', L + 'ao-vivo-hoje-ap', 'Acessar', AV),
 'pb_2026_11_rep_tempo': ('pb_rep_tempo.jpg', L + 'ainda-da-tempo-hoje-ap', 'Acessar', AV),
 'pb_2026_11_rep_tempo2': ('pb_rep_tempo.jpg', L + 'ainda-da-tempo-2-hoje-ap', 'Acessar', AV),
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
