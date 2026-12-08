"""2ª noite (08/12), tarefa do Arthur 17tya51530g: templates de API por base, aprovados na copy pelo Marcos às 10h55.
B1 = quem assistiu ontem (presentes), B2 = quem não assistiu (ausentes). Aviso da inscrição, imagem no cabeçalho (arte diferente por base no envio), botão Abrir no YouTube com {{1}}.
Uso: python3 -I noite2/tpl_n2.py submeter | status"""
import json, os, sys, time, urllib.request, urllib.error
FROM = open(os.path.expanduser('~/.config/infobip/remetente_1864')).read().strip()
EX = 'https://gist.githubusercontent.com/marcospaulo-vss/3312c56862fb4a2408f438a48d522eb0/raw/sem_07_f1_api.jpg'
OI = 'Olá, {{1}}. Aqui é a Dra. Elaine Montenegro.\n\n'
T = {'presentes': OI + 'Aviso da sua inscrição: hoje, às 19h30 (horário de Brasília), é a 2ª noite do Seminário, a continuação de ontem, ao vivo no YouTube.\n\n'
        'Ontem você viu quanto o inventário pode levar de um patrimônio. Hoje é a parte que responde o como: como evitar o inventário. Se puder, assista com a sua família.\n\n'
        'O link de acesso está no botão abaixo.',
     'ausentes': OI + 'Aviso da sua inscrição: hoje, às 19h30 (horário de Brasília), é a 2ª noite do Seminário, ao vivo no YouTube. Se você não conseguiu assistir ontem, ainda dá para acompanhar hoje.\n\n'
        'Ontem eu mostrei um caso real em que o inventário levou 42% de um patrimônio. Hoje eu mostro como evitar isso. Se puder, assista com a sua família.\n\n'
        'O link de acesso está no botão abaixo.',
     # ausentes_u1 voltou MARKETING (11h20): u2 só aviso, sem caso nem "se não conseguiu" no tom de venda
     'ausentes2': OI + 'Aviso da sua inscrição: hoje, às 19h30 (horário de Brasília), é a 2ª noite do Seminário, ao vivo no YouTube. O seu acesso continua ativo, mesmo que você não tenha assistido à 1ª noite.\n\n'
        'O tema de hoje é como evitar o inventário.\n\n'
        'O link de acesso está no botão abaixo.',
     # convite_u1 voltou MARKETING (11h40): u2 só aviso de data e horário, sem tema nem caso
     'convite2': OI + 'Aviso do Seminário de Estruturação Patrimonial da Família: a 2ª noite é hoje, 08/12, às 19h30 (horário de Brasília), no YouTube.\n\n'
        'O acesso está no botão abaixo.',
     # B3 (MQL Rio não inscrito), ordem do Marcos 11h15: "faz uma terceira mensagem para essa base, o importante é encher a live". Botão → central.
     'convite': OI + 'Aviso: hoje, às 19h30 (horário de Brasília), acontece a 2ª noite do Seminário de Estruturação Patrimonial da Família, ao vivo no YouTube, com acesso gratuito.\n\n'
        'O tema de hoje é como evitar o inventário, que em um caso real levou 42% de um patrimônio. Se puder, assista com a sua família.\n\n'
        'O acesso está no botão abaixo.'}
nome = lambda k: {'ausentes2': 'sem_07_2026_12_n2_ausentes_u2', 'convite2': 'sem_07_2026_12_n2_convite_u2'}.get(k, f'sem_07_2026_12_n2_{k}_u1')
def ib(m, path, body=None):
    r = urllib.request.Request(os.environ['INFOBIP_BASE_URL'] + path, data=json.dumps(body).encode() if body else None, method=m,
        headers={'Authorization': 'App ' + os.environ['INFOBIP_API_KEY'], 'Content-Type': 'application/json', 'Accept': 'application/json'})
    try:
        with urllib.request.urlopen(r, timeout=90) as x: return x.status, json.loads(x.read() or b'{}')
    except urllib.error.HTTPError as e: return e.code, e.read().decode()[:400]
if sys.argv[1] == 'submeter':
    for k, t in T.items():
        if len(sys.argv) > 2 and k not in sys.argv[2:]: continue
        tp = {'name': nome(k), 'language': 'pt_BR', 'category': 'UTILITY', 'structure': {'header': {'format': 'IMAGE', 'example': EX}, 'body': {'text': t, 'examples': ['Maria']}, 'type': 'MEDIA',
              'buttons': [{'type': 'URL', 'text': 'Acessar' if k.startswith('convite') else 'Abrir no YouTube', 'url': 'https://o.guardioesdolegado.com.br/{{1}}', 'example': 'https://o.guardioesdolegado.com.br/noite-2-ap'}]}}
        s, r = ib('POST', f'/whatsapp/2/senders/{FROM}/templates', tp); print(nome(k), s, (r.get('status'), r.get('category')) if isinstance(r, dict) else r); time.sleep(2)
else:
    s, d = ib('GET', f'/whatsapp/2/senders/{FROM}/templates')
    for t in d['templates']:
        if '_n2_' in t['name'] or '_noite_' in t['name'] and '_u2' in t['name']: print(t['name'], t['status'], t['category'])
