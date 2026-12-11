"""2PB · Janela de 01/12: reserva em Utilidade do convite (ordem do Marcos Paulo, 01/12 12h10).
Aviso curto, só texto, botão de resposta rápida. No clique, o n8n manda o convite aprovado (mesmo texto, arte e botão) como mensagem de sessão.
Uso: python3 -I cria-tpl-2pb-aviso.py"""
import json, os, time, urllib.request, urllib.error
IB, IK = os.environ['INFOBIP_BASE_URL'], os.environ['INFOBIP_API_KEY']; IB = IB if IB.startswith('http') else 'https://' + IB
FROM = open(os.path.expanduser('~/.config/infobip/remetente_2976')).read().strip()
H = {'Authorization': 'App ' + IK, 'Accept': 'application/json', 'Content-Type': 'application/json'}
NOME = 'pb_2pb_2026_12_reuniao_aviso_u1'
TXT = ('Olá, {{1}}! Aviso sobre o cálculo do inventário que você fez no Patrimônio Brasil.\n\n'
       'O resultado da sua família tem um próximo passo, e o prazo para ver esse passo termina hoje, às 23h59.\n\n'
       'Toque no botão abaixo para receber os detalhes aqui.')
body = {'name': NOME, 'language': 'pt_BR', 'category': 'UTILITY', 'structure': {
    'body': {'text': TXT, 'examples': ['Maria']},
    'buttons': [{'type': 'QUICK_REPLY', 'text': 'Receber os detalhes'}], 'type': 'TEXT'}}
def req(url, b=None):
    r = urllib.request.Request(url, data=json.dumps(b).encode() if b else None, method='POST' if b else 'GET', headers=H)
    return json.loads(urllib.request.urlopen(r, timeout=60).read())
try: d = req(f'{IB}/whatsapp/2/senders/{FROM}/templates', body); print(NOME, d.get('status'), d.get('category'), flush=True)
except urllib.error.HTTPError as e: print(NOME, e.code, e.read().decode()[:400], flush=True)
for _ in range(40):
    st = [(t['status'], t['category']) for t in req(f'{IB}/whatsapp/2/senders/{FROM}/templates')['templates'] if t['name'] == NOME]
    print(time.strftime('%H:%M:%S'), st, flush=True)
    if st and st[0][0] != 'PENDING': break
    time.sleep(60)
