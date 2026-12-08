"""2ª noite (08/12), ideia do Marcos/Arthur para os grupos: manhã = aviso das ligações + enquete "Quer receber a ligação?"; 14h = exercício no papel (×0,15 e ×0,44, escrever "anotei" no chat da live, nunca o valor).
Grupos atuais do Seminário pelo 6247; à tarde também os grupos antigos da Dra. Elaine. Teste no Contingência para aprovação.
Uso: python3 -I noite2/grupo_n2.py links | teste <MANHA|EXERCICIO>"""
import json, os, sys, time, urllib.request, urllib.error
K = open(os.path.expanduser('~/.config/sendflow/api_key')).read().strip(); SK = open(os.path.expanduser('~/.config/switchy/api_key')).read().strip()
H = {'Authorization': 'Bearer ' + K, 'Content-Type': 'application/json', 'User-Agent': 'curl/8.7.1', 'Accept': '*/*'}
LIVE2 = 'https://youtube.com/live/8Ovc6KrWNfw'; D = 'https://o.guardioesdolegado.com.br/'
SL = {'MANHA': 'a-noite-das-suas-duvidas-g', 'EXERCICIO': 'faca-a-conta-no-papel-g'}
P = {'MANHA': [
  {'type': 'extendedTextMessage', 'message': {'text': '*Hoje, a 2ª noite do Seminário vai partir da realidade de vocês.*\n\n'
     'Antes das 19h30, a nossa equipe vai ligar para algumas pessoas daqui do grupo para entender as dúvidas de vocês sobre inventário e patrimônio. '
     'O conteúdo de hoje vai ser baseado nessas dúvidas, para eu responder ao vivo.\n\n'
     'Se você quer receber a ligação, responda a enquete aqui embaixo. 👇\n\n'
     '📺 Hoje, 19h30, ao vivo no YouTube: como evitar o inventário.\n👉 ' + D + SL['MANHA']}},
  {'type': 'pollMessage', 'message': {'poll': {'name': 'Quer receber a ligação da nossa equipe hoje?', 'values': ['Sim, quero receber', 'Não, obrigado(a)'], 'selectableCount': 1}}}],
 'EXERCICIO': [
  {'type': 'extendedTextMessage', 'message': {'text': '*Antes da noite de hoje, faça uma conta no papel.* Leva 2 minutos.\n\n'
     '1️⃣ Quanto vale hoje o que está no seu nome?\n'
     '2️⃣ Esse valor × 0,15: é quanto custa um inventário simples.\n'
     '3️⃣ O mesmo valor × 0,44: é quanto se perde se a família precisar vender às pressas.\n\n'
     'Guarde esse papel. Hoje, às 19h30, eu mostro como evitar esses dois números.\n\n'
     '💬 Quando a live começar, escreva só *anotei* no chat. Nunca escreva o valor.\n\n'
     '👉 ' + D + SL['EXERCICIO']}}]}
def rq(u, b):
    try: return json.loads(urllib.request.urlopen(urllib.request.Request('https://sendflow.pro/sendapi/' + u, json.dumps(b).encode(), H), timeout=120).read())
    except urllib.error.HTTPError as e: print('ERRO', e.code, e.read().decode()[:300]); return {}
a = sys.argv[1:]
if a[0] == 'links':
    for k, s in SL.items():
        b = {'link': {'domain': 'o.guardioesdolegado.com.br', 'id': s, 'url': f'{LIVE2}?utm_source=sendflow&utm_medium=grupo&utm_campaign=sem-07-2026-12&utm_content={s}', 'title': f'sem-07 · noite 2 · grupo · {s}', 'tags': ['sem-07-2026-12', 'cpl-2', 'grupo']}}
        try: print(s, json.loads(urllib.request.urlopen(urllib.request.Request('https://api.switchy.io/v1/links/create', json.dumps(b).encode(), {'Api-Authorization': SK, 'Content-Type': 'application/json', 'User-Agent': 'mensageria'}), timeout=60).read()).get('link', {}).get('id', 'ok'))
        except Exception as e: print(s, 'erro', e)
elif a[0] == 'teste':
    print(a[1], rq('actions/send-messages', {'releaseId': 'JdyS5RoWxQk57twFG9Im', 'accountsFrom': 'accounts', 'accounts': ['vVoude95IiyDikOvb9fI'], 'to': {'type': 'groups', 'ids': ['120363409772085182']}, 'data': {'messages': P[a[1]]}}).get('id'))
elif a[0] == 'enviar':  # grupos atuais do Seminário pelo 6247 (o mesmo do teste, com a foto da Dra. Elaine); log em ~/.local/share/sem-07/noite2/grupo.json
    G = ['120363413175419598', '120363434308584964', '120363412733832542', '120363431884080864', '120363434218607234']
    LOG = os.path.expanduser('~/.local/share/sem-07/noite2/grupo.json'); R = json.load(open(LOG)) if os.path.exists(LOG) else {}
    if a[1] in R: print('já saiu', R[a[1]]); sys.exit()
    b = {'releaseId': '5cA6PdsKDaji6deogBmc', 'accountsFrom': 'accounts', 'accounts': ['vVoude95IiyDikOvb9fI'], 'to': {'type': 'groups', 'ids': G}, 'data': {'messages': P[a[1]]},
         'options': {'shippingSpeed': 'custom', 'customShippingSpeed': {'min': 15, 'max': 30}}}
    if len(a) > 2: b['scheduledTo'] = a[2]
    i = rq('actions/send-messages', b).get('id'); R[a[1]] = {'acao': i, 'quando': a[2] if len(a) > 2 else time.strftime('%H:%M')}; json.dump(R, open(LOG, 'w')); print(a[1], i)
