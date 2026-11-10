"""Boleto gerado (09/11, pedido do Marcos Paulo): conversa aberta com quem gerou boleto e ainda não pagou. Fecha às 23h59.
Utilidade, sem link no corpo, botão de resposta rápida; o link do boleto vai na mensagem livre depois do clique (janela de 24 h aberta).
Cria o template, espera a aprovação e manda um teste no 1203. Não dispara para a base. Uso: python3 -I cria-tpl-boleto.py"""
import json, os, time, urllib.request, urllib.error
IB, IK, FROM = os.environ['INFOBIP_BASE_URL'], os.environ['INFOBIP_API_KEY'], '5521977052976'
IB = IB if IB.startswith('http') else 'https://' + IB
H = {'Authorization': 'App ' + IK, 'Accept': 'application/json', 'Content-Type': 'application/json'}
TESTE = open(os.path.expanduser('~/.config/infobip/teste_1203')).read().strip()
NOME = 'pb_2026_11_boleto_u1'
TXT = ('Olá, {{1}}. Seu pedido no Patrimônio Brasil foi registrado e o boleto já foi gerado.\n\n'
       'O pagamento precisa ser feito até hoje, 09/11, às 23h59 (horário de Brasília). '
       'Para receber o link do seu boleto aqui, toque no botão abaixo.')
def req(url, body=None):
    r = urllib.request.Request(url, data=json.dumps(body).encode() if body else None, method='POST' if body else 'GET', headers=H)
    return json.loads(urllib.request.urlopen(r, timeout=60).read())
body = {'name': NOME, 'language': 'pt_BR', 'category': 'UTILITY', 'structure': {
    'body': {'text': TXT, 'examples': ['Maria']},
    'footer': {'text': 'Para parar mensagens, digite SAIR.'},
    'buttons': [{'type': 'QUICK_REPLY', 'text': 'Receber meu boleto'}], 'type': 'TEXT'}}
try: d = req(f'{IB}/whatsapp/2/senders/{FROM}/templates', body); print(NOME, d.get('status'), d.get('category'), flush=True)
except urllib.error.HTTPError as e: print(NOME, e.code, e.read().decode()[:300], flush=True)
for _ in range(60):
    try: t = [x for x in req(f'{IB}/whatsapp/2/senders/{FROM}/templates')['templates'] if x['name'] == NOME][0]
    except Exception as e: print('falha de conexão', e, flush=True); time.sleep(30); continue
    print(time.strftime('%H:%M'), t['status'], t['category'], flush=True)
    if t['status'] == 'APPROVED':
        if t['category'] != 'UTILITY': print('ATENÇÃO: aprovado como', t['category'], '(Marketing não usar)', flush=True)
        m = {'from': FROM, 'to': TESTE, 'callbackData': 'teste-' + NOME, 'content': {'templateName': NOME, 'language': 'pt_BR',
             'templateData': {'body': {'placeholders': ['Marcos']}}}}
        print('TESTE', req(IB + '/whatsapp/1/message/template', {'messages': [m]})['messages'][0]['status']['groupName'], flush=True)
        break
    if t['status'] == 'REJECTED': print('REPROVADO', t.get('rejectedReason', ''), flush=True); break
    time.sleep(30)
