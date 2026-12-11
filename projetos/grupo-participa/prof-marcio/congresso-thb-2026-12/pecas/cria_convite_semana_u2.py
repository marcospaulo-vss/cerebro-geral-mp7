"""tipo: script
atualizado: 2026-12-04
Congresso THB · "falta uma semana" em UTILIDADE, versão 2. Os 6 templates _u1 (um por lista, cria_convite_semana.py) voltaram MARKETING em 04/12:
pela regra, refeito na hora no molde da convite_u5 (passou em Utilidade, 89% entregue): "Aviso sobre o seu programa {{2}}: a sua isenção ... ainda não foi confirmada".
Um template só: {{1}} nome, {{2}} programa/nível (Diamantes recebem o nível); botão com o sufixo do link de cada lista (falta-uma-semana-*-ap, já criados).
Uso: cria_convite_semana_u2.py tpl | status"""
import json, os, sys, urllib.request, urllib.error
T = ('Olá, {{1}}. Aviso sobre o seu programa {{2}}: a sua isenção do valor da inscrição de R$ 997 no '
     '1º Congresso Online de Estruturação Patrimonial e de Negócios ainda não foi confirmada, e falta uma semana para o Congresso.\n\n'
     'O Congresso é do Time Holding Brasil, ao vivo pelo Zoom, na sexta 11, sábado 12 e domingo 13 de dezembro. '
     'Sexta e sábado, a sala abre às 9h e a abertura é às 9h30. No domingo, a sala abre às 9h.\n\n'
     'A isenção vale para quem confirmar até 10/12. Quem confirma entra no grupo do Congresso, '
     'onde chegam os horários e o link da sala. Para confirmar, use o botão abaixo.\n\n'
     'Prof. Marcio Carvalho de Sá')
DOM = 'https://o.timeholdingbrasil.com.br/'
TPL = {'name': 'congresso_thb_2026_12_semana_u2', 'language': 'pt_BR', 'category': 'UTILITY',
       'structure': {'body': {'text': T, 'examples': ['Marcos', 'Aurum']}, 'type': 'TEXT',
                     'buttons': [{'type': 'URL', 'text': 'Confirmar isenção', 'url': DOM + '{{1}}', 'example': DOM + 'falta-uma-semana-aurum-ap'}]}}
IB, IK = os.environ['INFOBIP_BASE_URL'], os.environ['INFOBIP_API_KEY']
FROM = open(os.path.expanduser('~/.config/infobip/remetente_7946')).read().strip()
H = {'Authorization': 'App ' + IK, 'Content-Type': 'application/json', 'Accept': 'application/json'}
def http(m, url, body=None):
    r = urllib.request.Request(url, data=json.dumps(body).encode() if body else None, method=m, headers=H)
    try:
        with urllib.request.urlopen(r, timeout=90) as x: return x.status, json.loads(x.read() or b'{}')
    except urllib.error.HTTPError as e: return e.code, e.read().decode()[:600]
if __name__ == '__main__':
    assert len(T) <= 1024 and 'grátis' not in T and 'sem custo' not in T
    if sys.argv[1:] == ['tpl']:
        s, d = http('POST', f'{IB}/whatsapp/2/senders/{FROM}/templates', TPL); print(s, d.get('status') if isinstance(d, dict) else d, d.get('category') if isinstance(d, dict) else '')
    else:
        s, d = http('GET', f'{IB}/whatsapp/2/senders/{FROM}/templates')
        for t in d.get('templates', []):
            if t['name'] in (TPL['name'], 'congresso_thb_2026_12_semana_ex_aluno_u2', 'congresso_thb_2026_12_convite_u5'): print(t['name'], t['status'], t['category'])
