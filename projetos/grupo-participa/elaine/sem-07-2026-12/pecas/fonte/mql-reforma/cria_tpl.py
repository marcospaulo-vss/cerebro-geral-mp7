"""sem-07 · convite MQLs calculadora da reforma (lógica do Arthur 04/12): 4 templates, texto exato, UTILITY (regra dele: sempre utilidade). Uso: tpl | status"""
import json, os, sys, time, urllib.request, urllib.error
FROM = open(os.path.expanduser('~/.config/infobip/remetente_1864')).read().strip()
RESTO = ('A reforma tributária mudou as regras do imposto sobre a herança, e esse ponto ficou pendente para você.\n\n'
         'Você consegue saber quanto custa hoje passar o seu patrimônio para {{3}}, em 4 itens na Calculadora. Ela também mostra o que a reforma muda no seu estado.\n\n'
         'Ao usá-la, você já fica inscrito no Seminário de Estruturação Patrimonial: 07, 08 e 09/12, às 19h30, ao vivo no YouTube e gratuito.')
U = 'https://guardioesdolegado.com.br/reforma/?utm_source=api&utm_medium=mensageria&utm_campaign=mql-reforma-2a10&utm_content=api-'
T = {'imposto': ('Olá, {{1}}. Aqui é a Dra. Elaine Montenegro. {{2}} e me falou da preocupação com o aumento de impostos.\n\n' + RESTO, ['Maria', 'Em abril, você se inscreveu no meu Seminário', 'os seus filhos e netos']),
     'elaine': ('Olá, {{1}}. Aqui é a Dra. Elaine Montenegro. {{2}}.\n\n' + RESTO, ['Maria', 'Em abril, você se inscreveu no meu Seminário', 'os seus filhos e netos']),
     'marcio': ('Olá, {{1}}. Aqui é a Dra. Elaine Montenegro, advogada. {{2}}.\n\n' + RESTO, ['Maria', 'Em fevereiro, você se inscreveu no Seminário do Prof. Marcio, meu sócio', 'a sua família']),
     'pb': ('Olá, {{1}}. Aqui é a Dra. Elaine Montenegro, advogada no Rio. {{2}}.\n\n' + RESTO, ['Maria', 'Você se inscreveu no Patrimônio Brasil', 'a sua família'])}
def nome(k, v='u1'): return f'sem_07_2026_12_mql_reforma_{k}_{v}'
def ib(m, path, body=None):
    r = urllib.request.Request(os.environ['INFOBIP_BASE_URL'] + path, data=json.dumps(body).encode() if body else None, method=m,
        headers={'Authorization': 'App ' + os.environ['INFOBIP_API_KEY'], 'Content-Type': 'application/json', 'Accept': 'application/json'})
    try:
        with urllib.request.urlopen(r, timeout=90) as x: return x.status, json.loads(x.read() or b'{}')
    except urllib.error.HTTPError as e: return e.code, e.read().decode()[:400]
a = sys.argv[1:]
if 'tpl' in a:
    for k, (txt, ex) in T.items():
        tp = {'name': nome(k), 'language': 'pt_BR', 'category': 'UTILITY', 'structure': {'body': {'text': txt, 'examples': ex}, 'type': 'TEXT',
              'buttons': [{'type': 'URL', 'text': 'Calcular agora', 'url': U + k}]}}
        s, r = ib('POST', f'/whatsapp/2/senders/{FROM}/templates', tp); print(nome(k), s, (r.get('status'), r.get('category')) if isinstance(r, dict) else r); time.sleep(2)
if 'status' in a:
    s, d = ib('GET', f'/whatsapp/2/senders/{FROM}/templates'); TT = {t['name']: t for t in d.get('templates', [])}
    for n in sorted(x for x in TT if 'mql_reforma' in x): print(n, TT[n]['status'], TT[n]['category'])
