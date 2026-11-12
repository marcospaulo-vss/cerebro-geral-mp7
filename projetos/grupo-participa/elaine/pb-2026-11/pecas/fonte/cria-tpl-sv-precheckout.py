"""Template de recuperação do pré-checkout da Sessão de Viabilidade (11/11, pedido do Marcos Paulo): mensagem dele, Marketing, botões Sim/Não.
Os botões caem no fluxo do n8n "[pb-2026-11] ONBOARDING · BOTÕES · Infobip 2976" (payloads PB_SV_*).
Uso: python3 -I cria-tpl-sv-precheckout.py [status]"""
import json, os, sys, urllib.request, urllib.error
IB, IK = os.environ['INFOBIP_BASE_URL'], os.environ['INFOBIP_API_KEY']; IB = IB if IB.startswith('http') else 'https://' + IB
FROM = open(os.path.expanduser('~/.config/infobip/remetente_2976')).read().strip()
H = {'Authorization': 'App ' + IK, 'Accept': 'application/json', 'Content-Type': 'application/json'}
NOME = 'pb_2026_11_sv_precheckout_v1'
TXT = ('Olá, {{1}}! Aqui é o Marcos Paulo, da equipe do Patrimônio Brasil. 👋\n\n'
       'Estou aqui para te ajudar com a sua Sessão de Viabilidade. Vi que você chegou a entrar na página de pagamento, mas a compra não foi concluída.\n\n'
       'Aconteceu algum problema? Posso te ajudar a finalizar?')
if 'status' not in sys.argv:
    body = {'name': NOME, 'language': 'pt_BR', 'category': 'MARKETING', 'structure': {
        'body': {'text': TXT, 'examples': ['Maria']}, 'footer': {'text': 'Para parar mensagens, digite SAIR.'},
        'buttons': [{'type': 'QUICK_REPLY', 'text': 'Sim, quero ajuda'}, {'type': 'QUICK_REPLY', 'text': 'Não, obrigado'}], 'type': 'TEXT'}}
    r = urllib.request.Request(f'{IB}/whatsapp/2/senders/{FROM}/templates', data=json.dumps(body).encode(), method='POST', headers=H)
    try: d = json.loads(urllib.request.urlopen(r, timeout=60).read()); print('criado', d.get('status'), d.get('category'))
    except urllib.error.HTTPError as e: print(e.code, e.read().decode()[:400])
d = json.loads(urllib.request.urlopen(urllib.request.Request(f'{IB}/whatsapp/2/senders/{FROM}/templates', headers=H), timeout=60).read())
for t in d['templates']:
    if t['name'] == NOME: print(t['status'], t['category'])
