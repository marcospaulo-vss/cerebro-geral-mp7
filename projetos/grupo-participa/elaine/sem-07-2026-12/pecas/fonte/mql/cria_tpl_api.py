"""API do MQL antigo A03–A06 (plano 02/12, copy/plano-07/pecas.py): o template único sem07_convite_u1 nunca foi criado (descoberto 03/12, refeito 04/12 por ordem do Marcos).
Um template por peça, no formato que passou em Utilidade em 04/12 (mql_reforma_u4): imagem no cabeçalho, aviso, datas, botão URL Ver detalhes com {{1}}, sem rodapé/Sair, sem "gratuito".
Uso: python3 -I cria_tpl_api.py tpl | status"""
import json, os, sys, time, urllib.request, urllib.error
FROM = open(os.path.expanduser('~/.config/infobip/remetente_1864')).read().strip()
EX = 'https://gist.githubusercontent.com/marcospaulo-vss/3312c56862fb4a2408f438a48d522eb0/raw/sem_07_mqlcalc_api.jpg'
OI = 'Olá, {{1}}. Aqui é a Dra. Elaine Montenegro.\n\n'
FIM = '\n\nSeminário de Estruturação Patrimonial da Família: 07, 08 e 09/12, às 19h30 (horário de Brasília), no YouTube. Os detalhes estão no botão abaixo.'
T = {'a03': 'Lembrete: o Seminário começa na segunda, 07/12, às 19h30. Na 1ª noite eu explico por que o testamento é cumprido dentro do inventário.',
     'a04': 'Lembrete: o Seminário começa amanhã, segunda, às 19h30. Separe papel e caneta e chame quem decide com você.',
     'a05': 'Aviso: é hoje, às 19h30, a 1ª noite do Seminário. Você sai com o custo do inventário da sua família anotado no papel.',
     'a06': 'Aviso: falta 1 hora para a 1ª noite do Seminário, às 19h30.'}
V = {'a03': 'u2'}  # a03_u1 voltou MARKETING (04/12 17h40): refeita em tom de lembrete, como a a04 que passou
def nome(k): return f'sem_07_2026_12_mqlantigo_{k}_{V.get(k, "u1")}'
def ib(m, path, body=None):
    r = urllib.request.Request(os.environ['INFOBIP_BASE_URL'] + path, data=json.dumps(body).encode() if body else None, method=m,
        headers={'Authorization': 'App ' + os.environ['INFOBIP_API_KEY'], 'Content-Type': 'application/json', 'Accept': 'application/json'})
    try:
        with urllib.request.urlopen(r, timeout=90) as x: return x.status, json.loads(x.read() or b'{}')
    except urllib.error.HTTPError as e: return e.code, e.read().decode()[:400]
a = sys.argv[1:]
if 'tpl' in a:
    for k, t in T.items():
        if len(sys.argv) > 2 and k not in sys.argv[2:]: continue
        tp = {'name': nome(k), 'language': 'pt_BR', 'category': 'UTILITY', 'structure': {'header': {'format': 'IMAGE', 'example': EX}, 'body': {'text': OI + t + FIM, 'examples': ['Maria']}, 'type': 'MEDIA',
              'buttons': [{'type': 'URL', 'text': 'Ver detalhes', 'url': 'https://o.guardioesdolegado.com.br/{{1}}', 'example': f'https://o.guardioesdolegado.com.br/sem-ap{k[-1]}'}]}}
        s, r = ib('POST', f'/whatsapp/2/senders/{FROM}/templates', tp); print(nome(k), s, (r.get('status'), r.get('category')) if isinstance(r, dict) else r); time.sleep(2)
if 'status' in a:
    s, d = ib('GET', f'/whatsapp/2/senders/{FROM}/templates')
    for t in sorted(d['templates'], key=lambda t: t['name']):
        if 'mqlantigo' in t['name']: print(t['name'], t['status'], t['category'])
