"""Template Utilidade do pré-checkout (11/11, pedido do Marcos Paulo): aviso de pagamento pendente com o código do pedido, botão "Ver detalhes" (payload PB_SV_SIM, cai no fluxo do n8n que manda o link sv-07).
Uso: python3 -I cria-tpl-sv-pendente-u.py [status]"""
import json, os, sys, urllib.request, urllib.error
IB, IK = os.environ['INFOBIP_BASE_URL'], os.environ['INFOBIP_API_KEY']; IB = IB if IB.startswith('http') else 'https://' + IB
FROM = open(os.path.expanduser('~/.config/infobip/remetente_2976')).read().strip()
H = {'Authorization': 'App ' + IK, 'Accept': 'application/json', 'Content-Type': 'application/json'}
NOME = 'pb_2026_11_sv_pendente_u1'
TXT = ('Aviso: o pagamento do seu pedido da Sessão de Viabilidade do Patrimônio Brasil não foi concluído.\n\n'
       'Pedido: {{1}}\n\n'
       'Caso tenha tido algum problema no pagamento ou ainda queira concluir, toque em Ver detalhes abaixo.')
if 'status' not in sys.argv:
    body = {'name': NOME, 'language': 'pt_BR', 'category': 'UTILITY', 'structure': {
        'body': {'text': TXT, 'examples': ['9d5b00bd6906073dc4875588']}, 'footer': {'text': 'Para parar de receber mensagens, digite SAIR.'},
        'buttons': [{'type': 'QUICK_REPLY', 'text': 'Ver detalhes'}], 'type': 'TEXT'}}
    r = urllib.request.Request(f'{IB}/whatsapp/2/senders/{FROM}/templates', data=json.dumps(body).encode(), method='POST', headers=H)
    try: d = json.loads(urllib.request.urlopen(r, timeout=60).read()); print('criado', d.get('status'), d.get('category'))
    except urllib.error.HTTPError as e: print(e.code, e.read().decode()[:400])
d = json.loads(urllib.request.urlopen(urllib.request.Request(f'{IB}/whatsapp/2/senders/{FROM}/templates', headers=H), timeout=60).read())
for t in d['templates']:
    if t['name'] == NOME: print(t['status'], t['category'])
