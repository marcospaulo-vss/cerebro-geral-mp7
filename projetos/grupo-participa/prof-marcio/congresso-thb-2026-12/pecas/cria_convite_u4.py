"""Congresso THB · convite com a arte do Congresso e mais conteúdo (pedido dele, 01/12).
Pede UTILITY. Se a Meta reclassificar como MARKETING, fica a convite_u3 (Utilidade, só texto) como alternativa.
Conteúdo dos painéis: o mesmo do e-mail E1 (já aprovado e enviado em 28/11).
Uso: cria_convite_u4.py tpl | status"""
import json, os, sys, urllib.request, urllib.error
IMG = 'https://drive.usercontent.google.com/download?id=19X42qX7U31oeCX1OcgBQEEg881gzVmka&export=view'
T = ('Olá, {{1}}. Aviso sobre o seu programa {{2}}: a sua isenção da taxa de inscrição no '
     '1º Congresso Online de Estruturação Patrimonial e de Negócios ainda não foi confirmada.\n\n'
     'O Congresso é do Time Holding Brasil, ao vivo pelo Zoom, na sexta 11, sábado 12 e domingo 13 de dezembro. '
     'São painéis com Diamantes convidados sobre quatro temas do dia a dia do escritório:\n\n'
     '• Sessão de Viabilidade: o diagnóstico, onde o contrato nasce\n'
     '• IA no trabalho do escritório de Holding Familiar\n'
     '• Fiscalização: o que muda quando o Fisco olha para a holding do seu cliente\n'
     '• Imunidade do ITBI na integralização de bens\n\n'
     'A isenção vale para quem confirmar até 10/12. Quem confirma entra no grupo do Congresso, '
     'onde chegam os horários, a grade dos painéis e o link da sala. Para confirmar, use o botão abaixo.\n\n'
     'Prof. Marcio Carvalho de Sá')
TPL = {'name': 'congresso_thb_2026_12_convite_u4', 'language': 'pt_BR', 'category': 'UTILITY',
       'structure': {'header': {'format': 'IMAGE', 'example': IMG}, 'body': {'text': T, 'examples': ['Marcos', 'Aurum']},
                     'buttons': [{'type': 'URL', 'text': 'Confirmar isenção',
                                  'url': 'https://o.timeholdingbrasil.com.br/confirme-sua-isencao-ap'}], 'type': 'MEDIA'}}
IB, IK = os.environ['INFOBIP_BASE_URL'], os.environ['INFOBIP_API_KEY']
FROM = open(os.path.expanduser('~/.config/infobip/remetente_7946')).read().strip()
H = {'Authorization': 'App ' + IK, 'Content-Type': 'application/json', 'Accept': 'application/json'}
def http(m, url, body=None):
    r = urllib.request.Request(url, data=json.dumps(body).encode() if body else None, method=m, headers=H)
    try:
        with urllib.request.urlopen(r, timeout=90) as x: return x.status, json.loads(x.read() or b'{}')
    except urllib.error.HTTPError as e: return e.code, e.read().decode()[:600]
if __name__ == '__main__':
    assert len(T) <= 1024, len(T)
    if sys.argv[1:] == ['tpl']:
        s, d = http('POST', f'{IB}/whatsapp/2/senders/{FROM}/templates', TPL); print(s, d.get('status') if isinstance(d, dict) else d, d.get('category') if isinstance(d, dict) else '')
    else:
        s, d = http('GET', f'{IB}/whatsapp/2/senders/{FROM}/templates')
        for t in d.get('templates', []):
            if t['name'] == TPL['name']: print(t['name'], t['status'], t['category'], t['id'])
