"""HT33, convidados (qui 19/11, pedido dele às 17h55): copy dele ("Você é meu convidado...") adaptada para Utilidade no 7946.
Confirmação = check-in no Óbvio (faca-seu-checkin-ap); indicação = o.holdingtotal.com.br/indique (até 23h59). {{1}} = primeiro nome.
Uso: python3 -I cria-tpl-convidado.py [--criar] [--status]"""
import json, os, sys, urllib.request, urllib.error
IB = 'https://' + os.environ['INFOBIP_BASE_URL'].replace('https://', '')
H = {'Authorization': 'App ' + os.environ['INFOBIP_API_KEY'], 'Accept': 'application/json'}
FROM = open(os.path.expanduser('~/.config/infobip/remetente_7946')).read().strip()
NOME = 'ht33_convidado_u'
TXT = ('Olá, {{1}}. Você é meu convidado para o Holding Total, que começa amanhã, às 10h: três dias ao vivo comigo, de sexta a domingo, pelo Zoom.\n\n'
       'Te peço duas coisas.\n\n'
       'Primeiro, confirme a sua presença fazendo o check-in. Sem ele, o seu acesso não é liberado:\n'
       'https://o.holdingtotal.com.br/faca-seu-checkin-ap\n'
       'Entre com o seu e-mail e, no primeiro acesso, use a senha 12345678.\n\n'
       'Depois, se tiver um colega advogado ou contador que já trabalha com holding, ou que quer começar, mande para ele este link. As inscrições ficam abertas até hoje, às 23h59:\n'
       'https://o.holdingtotal.com.br/indique\n\n'
       'Obrigado pela confiança.\nProf. Marcio\n\n'
       'Para não receber mais, responda SAIR')
if __name__ == '__main__':
    if '--criar' in sys.argv:
        body = {'name': NOME, 'language': 'pt_BR', 'category': 'UTILITY', 'structure': {'body': {'text': TXT, 'examples': ['Ana']}, 'type': 'TEXT'}}
        r = urllib.request.Request(f'{IB}/whatsapp/2/senders/{FROM}/templates', data=json.dumps(body).encode(), method='POST', headers={**H, 'Content-Type': 'application/json'})
        try:
            with urllib.request.urlopen(r, timeout=60) as x: d = json.loads(x.read()); print(NOME, x.status, d.get('status'), d.get('category'))
        except urllib.error.HTTPError as e: print(NOME, e.code, e.read().decode()[:400])
    if '--status' in sys.argv:
        d = json.load(urllib.request.urlopen(urllib.request.Request(f'{IB}/whatsapp/2/senders/{FROM}/templates', headers=H), timeout=60))
        for t in d['templates']:
            if t['name'] == NOME: print(t['name'], t['status'], t['category'])
