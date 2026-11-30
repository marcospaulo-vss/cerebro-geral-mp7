"""tipo: script · atualizado: 2026-11-30
Peças de 30/11 do Congresso THB: links do Switchy (-ap e -e) e dois templates na Infobip 7946.
  1. congresso_thb_2026_12_grupo_u1 (UTILITY): confirmados recebem o link do grupo.
  2. congresso_thb_2026_12_convite_u2 (MARKETING): lembrete a quem não confirmou.
Só cria e manda para aprovação da Meta; não envia nada. Uso: python3 -I cria_pecas_30_11.py [links|tpl|status]"""
import json, os, sys, urllib.request, urllib.error, urllib.parse
TAG = 'congresso-thb-2026-12'
DOM = 'o.timeholdingbrasil.com.br'
GRUPO = 'https://chat.whatsapp.com/I1vm9PvsiSTFAMFf5hCT1Z'  # SendFlow, campanha congresso-thb-2026-12, grupo #1
PAG = 'https://timeholdingbrasil.com.br/congresso/'
IMG = 'https://drive.usercontent.google.com/download?id=19X42qX7U31oeCX1OcgBQEEg881gzVmka&export=view'  # mesma arte do convite 1

def utm(src, med, cont, term):
    q = {'utm_source': src, 'utm_medium': med, 'utm_campaign': TAG, 'utm_content': cont, 'utm_term': term,
         'sck': '|'.join([src, med, TAG, cont, term])}
    return PAG + '?' + urllib.parse.urlencode(q)

LINKS = [  # slug camuflado + sufixo do canal
    ('confirme-sua-isencao-ap', utm('infobip', 'api', 'convite-2', 'nao-confirmados'), 'api convite 2'),
    ('confirme-sua-isencao-e', utm('activecampaign', 'email', 'convite-2', 'nao-confirmados'), 'email convite 2'),
    ('grupo-do-congresso-ap', GRUPO, 'api grupo confirmados'),
    ('grupo-do-congresso-e', GRUPO, 'email grupo confirmados'),
]
def link(slug): return f'https://{DOM}/{slug}'

T_GRUPO = ('Olá, {{1}}! A sua pré-inscrição no 1º Congresso Online de Estruturação Patrimonial e de Negócios, '
           'nos dias 11, 12 e 13 de dezembro, pelo Zoom, está confirmada.\n\n'
           'O horário de cada dia e o link da sala do Zoom serão enviados no grupo oficial do Congresso. '
           'Entre no grupo pelo botão abaixo para receber o seu acesso.\n\nProf. Marcio Carvalho de Sá')
T_CONV = ('Olá, {{1}}! Aqui é o Prof. Marcio Carvalho de Sá.\n\n'
          'No sábado eu te avisei: por fazer parte do programa {{2}}, você tem isenção da taxa de inscrição no '
          '1º Congresso Online de Estruturação Patrimonial e de Negócios, nos dias 11, 12 e 13 de dezembro, ao vivo pelo Zoom.\n\n'
          'Ainda não recebi a sua confirmação. A sala tem limite de participantes, e a isenção vale para quem confirmar até 10/12.\n\n'
          'Toque no botão abaixo e garanta o seu lugar.')
TPLS = [
    {'name': 'congresso_thb_2026_12_grupo_u1', 'language': 'pt_BR', 'category': 'UTILITY',
     'structure': {'body': {'text': T_GRUPO, 'examples': ['Marcos']},
                   'buttons': [{'type': 'URL', 'text': 'Entrar no grupo', 'url': link('grupo-do-congresso-ap')}], 'type': 'TEXT'}},
    {'name': 'congresso_thb_2026_12_convite_u2', 'language': 'pt_BR', 'category': 'MARKETING',
     'structure': {'header': {'format': 'IMAGE', 'example': IMG}, 'body': {'text': T_CONV, 'examples': ['Marcos', 'Aurum']},
                   'footer': {'text': 'Para parar de receber mensagens, aperte Sair.'},
                   'buttons': [{'type': 'URL', 'text': 'Confirmar presença', 'url': link('confirme-sua-isencao-ap')},
                               {'type': 'QUICK_REPLY', 'text': 'Sair'}], 'type': 'MEDIA'}},
]

def http(m, url, body=None, h=None):
    r = urllib.request.Request(url, data=json.dumps(body).encode() if body else None, method=m, headers=h or {})
    try:
        with urllib.request.urlopen(r, timeout=90) as x: return x.status, json.loads(x.read() or b'{}')
    except urllib.error.HTTPError as e: return e.code, e.read().decode()[:600]

if __name__ == '__main__':
    acao = sys.argv[1] if len(sys.argv) > 1 else 'status'
    if acao == 'links':
        K = open(os.path.expanduser('~/.config/switchy/api_key')).read().strip()
        for slug, dest, tit in LINKS:
            b = {'link': {'domain': DOM, 'id': slug, 'url': dest, 'title': f'Congresso · {tit}', 'tags': [TAG]}}
            print(slug, http('POST', 'https://api.switchy.io/v1/links/create', b,
                             {'Api-Authorization': K, 'Content-Type': 'application/json', 'User-Agent': 'mensageria'})[0])
        sys.exit()
    IB, IK = os.environ['INFOBIP_BASE_URL'], os.environ['INFOBIP_API_KEY']
    FROM = open(os.path.expanduser('~/.config/infobip/remetente_7946')).read().strip()
    H = {'Authorization': 'App ' + IK, 'Content-Type': 'application/json', 'Accept': 'application/json'}
    if acao == 'tpl':
        for t in TPLS:
            assert len(t['structure']['body']['text']) <= 1024
            print(t['name'], http('POST', f'{IB}/whatsapp/2/senders/{FROM}/templates', t, H))
    else:
        s, d = http('GET', f'{IB}/whatsapp/2/senders/{FROM}/templates', None, H)
        for t in d.get('templates', []):
            if t['name'] in [x['name'] for x in TPLS]: print(t['name'], t['status'], t['category'], t['id'])
