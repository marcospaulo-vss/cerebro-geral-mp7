"""Templates das 3 noites do Seminário (07–09/12) para os inscritos, API linhas 46–66 (PENDENTE sem template até 04/12; criados por ordem do Marcos em 04/12).
Formato que passa em Utilidade: aviso da inscrição, sem venda, imagem no cabeçalho (arte da noite no envio), botão URL com {{1}} (link da noite no envio), sem rodapé.
{{1}} nome, {{2}} a noite ("1ª", "2ª", "3ª"). "Ainda dá tempo · 2ª vez" usa o mesmo do ainda. Uso: python3 -I cria_tpl_noites.py tpl | status"""
import json, os, sys, time, urllib.request, urllib.error
FROM = open(os.path.expanduser('~/.config/infobip/remetente_1864')).read().strip()
EX = 'https://gist.githubusercontent.com/marcospaulo-vss/3312c56862fb4a2408f438a48d522eb0/raw/sem_07_f1_api.jpg'
OI = 'Olá, {{1}}. Aqui é a Dra. Elaine Montenegro.\n\n'; S = 'noite do Seminário de Estruturação Patrimonial da Família'
T = {'hoje': f'Aviso da sua inscrição: hoje, às 19h30 (horário de Brasília), é a {{{{2}}}} {S}, ao vivo no YouTube.\n\nO link de acesso está no botão abaixo.',
     '1hora': f'Aviso da sua inscrição: falta 1 hora para a {{{{2}}}} {S}, às 19h30 (horário de Brasília), ao vivo no YouTube.\n\nO link de acesso está no botão abaixo.',
     'comecou': f'Aviso da sua inscrição: a {{{{2}}}} {S} começou agora, ao vivo no YouTube.\n\nO link de acesso está no botão abaixo.',
     'ainda': f'Aviso da sua inscrição: a {{{{2}}}} {S} está ao vivo agora no YouTube, e o acesso continua aberto.\n\nO link está no botão abaixo.'}
def nome(k): return f'sem_07_2026_12_noite_{k}_u1'
# u2 (07/12 15h40, ordem do Marcos: 'coloque todas as APIs para aprovar' com a copy nova: tudo para o YouTube e pedir comentário no chat)
CH = {'hoje': 'Quando entrar, escreva no chat da transmissão de qual cidade você está assistindo.', '1hora': 'Quando chegar, escreva PRONTO no chat da transmissão.',
      'comecou': 'Ao entrar, escreva CHEGUEI no chat da transmissão.', 'ainda': 'Ao entrar, escreva CHEGUEI no chat da transmissão.'}
T2 = {k: t.replace('\n\nO link', '\n\n' + CH[k] + '\n\nO link') for k, t in T.items()}
def ib(m, path, body=None):
    r = urllib.request.Request(os.environ['INFOBIP_BASE_URL'] + path, data=json.dumps(body).encode() if body else None, method=m,
        headers={'Authorization': 'App ' + os.environ['INFOBIP_API_KEY'], 'Content-Type': 'application/json', 'Accept': 'application/json'})
    try:
        with urllib.request.urlopen(r, timeout=90) as x: return x.status, json.loads(x.read() or b'{}')
    except urllib.error.HTTPError as e: return e.code, e.read().decode()[:400]
a = sys.argv[1:]
if 'tpl' in a:
    for k, t in T.items():
        tp = {'name': nome(k), 'language': 'pt_BR', 'category': 'UTILITY', 'structure': {'header': {'format': 'IMAGE', 'example': EX}, 'body': {'text': OI + t, 'examples': ['Maria', '1ª']}, 'type': 'MEDIA',
              'buttons': [{'type': 'URL', 'text': 'Acessar', 'url': 'https://o.guardioesdolegado.com.br/{{1}}', 'example': 'https://o.guardioesdolegado.com.br/noite-1-ap'}]}}
        s, r = ib('POST', f'/whatsapp/2/senders/{FROM}/templates', tp); print(nome(k), s, (r.get('status'), r.get('category')) if isinstance(r, dict) else r); time.sleep(2)
if 'tpl2' in a:
    for k, t in T2.items():
        tp = {'name': nome(k).replace('_u1', '_u2'), 'language': 'pt_BR', 'category': 'UTILITY', 'structure': {'header': {'format': 'IMAGE', 'example': EX}, 'body': {'text': OI + t, 'examples': ['Maria', '1ª']}, 'type': 'MEDIA',
              'buttons': [{'type': 'URL', 'text': 'Abrir no YouTube', 'url': 'https://o.guardioesdolegado.com.br/{{1}}', 'example': 'https://o.guardioesdolegado.com.br/noite-1-ap'}]}}
        s, r = ib('POST', f'/whatsapp/2/senders/{FROM}/templates', tp); print(tp['name'], s, (r.get('status'), r.get('category')) if isinstance(r, dict) else r); time.sleep(2)
if 'status' in a:
    s, d = ib('GET', f'/whatsapp/2/senders/{FROM}/templates')
    for t in sorted(d['templates'], key=lambda t: t['name']):
        if '_noite_' in t['name'] or 'mqlantigo' in t['name']: print(t['name'], t['status'], t['category'])
# 10/12 19h58, ordem do Marcos ("aprove duas: ainda dá tempo e cadê você"): clones EXATOS do noite_ainda_u1 (Utilidade), só muda o nome; o "cadê você" vem na arte
if 'tpl_n4' in a:
    for n in ('sem_07_2026_12_nova_cade_u1', 'sem_07_2026_12_nova_ainda_u2'):
        tp = {'name': n, 'language': 'pt_BR', 'category': 'UTILITY', 'structure': {'header': {'format': 'IMAGE', 'example': EX}, 'body': {'text': OI + T['ainda'], 'examples': ['Maria', 'nova']}, 'type': 'MEDIA',
              'buttons': [{'type': 'URL', 'text': 'Acessar', 'url': 'https://o.guardioesdolegado.com.br/{{1}}', 'example': 'https://o.guardioesdolegado.com.br/noite-1-ap'}]}}
        s, r = ib('POST', f'/whatsapp/2/senders/{FROM}/templates', tp); print(n, s, (r.get('status'), r.get('category')) if isinstance(r, dict) else r); time.sleep(2)
