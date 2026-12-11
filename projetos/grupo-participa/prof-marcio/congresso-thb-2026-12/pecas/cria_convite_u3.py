"""Congresso THB · convite em Utilidade (regra de 30/11: Marketing aprovado → refazer em Utilidade).
convite_u1 e convite_u2 foram aprovados como MARKETING. Esta versão é só texto, tom de aviso sobre o benefício do programa.
Uso: cria_convite_u3.py tpl | status"""
import json, os, sys, urllib.request, urllib.error
T = ('Olá, {{1}}. Aviso sobre o seu programa {{2}}: a sua isenção da taxa de inscrição no '
     '1º Congresso Online de Estruturação Patrimonial e de Negócios (11, 12 e 13 de dezembro, pelo Zoom) '
     'ainda não foi confirmada.\n\n'
     'O prazo para confirmar a isenção é 10/12. Para confirmar, use o botão abaixo.\n\n'
     'Prof. Marcio Carvalho de Sá')
TPL = {'name': 'congresso_thb_2026_12_convite_u3', 'language': 'pt_BR', 'category': 'UTILITY',
       'structure': {'body': {'text': T, 'examples': ['Marcos', 'Aurum']},
                     'buttons': [{'type': 'URL', 'text': 'Confirmar isenção',
                                  'url': 'https://o.timeholdingbrasil.com.br/confirme-sua-isencao-ap'}], 'type': 'TEXT'}}
IB, IK = os.environ['INFOBIP_BASE_URL'], os.environ['INFOBIP_API_KEY']
FROM = open(os.path.expanduser('~/.config/infobip/remetente_7946')).read().strip()
H = {'Authorization': 'App ' + IK, 'Content-Type': 'application/json', 'Accept': 'application/json'}
def http(m, url, body=None):
    r = urllib.request.Request(url, data=json.dumps(body).encode() if body else None, method=m, headers=H)
    try:
        with urllib.request.urlopen(r, timeout=90) as x: return x.status, json.loads(x.read() or b'{}')
    except urllib.error.HTTPError as e: return e.code, e.read().decode()[:600]
if __name__ == '__main__':
    if sys.argv[1:] == ['tpl']:
        print(http('POST', f'{IB}/whatsapp/2/senders/{FROM}/templates', TPL))
    else:
        s, d = http('GET', f'{IB}/whatsapp/2/senders/{FROM}/templates')
        for t in d.get('templates', []):
            if t['name'] == TPL['name']: print(t['name'], t['status'], t['category'], t['id'])
