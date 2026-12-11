"""tipo: script
atualizado: 2026-12-04
Congresso THB · convite "falta uma semana" (doc do Arthur, 03/12): 6 templates, um por lista, em UTILIDADE (ordem do Marcos Paulo, 04/12: "utilidade").
O texto do Arthur pede Marketing; aqui vira aviso no molde da convite_u3/u5, que passaram como Utilidade: "Aviso sobre o seu programa X",
fatos (data, horário, isenção de R$ 997, prazo 10/12) e um botão. Sem "grátis"/"sem custo", sem palestrante, sem emoji.
Link por lista no Switchy (o.timeholdingbrasil.com.br, sufixo -ap) com a UTM exata do doc.
Uso: cria_convite_semana.py links | tpl | status"""
import json, os, sys, time, urllib.request, urllib.error
LISTAS = {  # código (utm_content): (como a pessoa é chamada no aviso, frase da isenção, slug)
    'membro-thb': ('membro do Time Holding Brasil', 'Como membro do Time Holding Brasil', 'falta-uma-semana-membro-ap'),
    'ex-aluno': ('ex-aluno do Time Holding Brasil', 'Como ex-aluno do Time Holding Brasil', 'falta-uma-semana-ex-aluno-ap'),
    'aurum': ('aluno do Aurum', 'Como aluno ou ex-aluno do Aurum', 'falta-uma-semana-aurum-ap'),
    'diamantes': ('{{2}} do Time Holding Brasil', 'Nesse nível', 'falta-uma-semana-diamantes-ap'),
    'acelera-holding': ('aluno do Acelera Holding', 'Como aluno ou ex-aluno do Acelera Holding', 'falta-uma-semana-acelera-ap'),
    'metodo-perfeito': ('aluno do Método Perfeito', 'Como aluno ou ex-aluno do Método Perfeito', 'falta-uma-semana-metodo-ap'),
}
def texto(c):
    quem, isen, _ = LISTAS[c]
    return (f'Olá, {{{{1}}}}. Aviso sobre o seu cadastro como {quem}: falta uma semana para o '
            '1º Congresso Online de Estruturação Patrimonial e de Negócios, nos dias 11, 12 e 13 de dezembro, pelo Zoom.\n\n'
            'Sexta e sábado, a sala abre às 9h e a abertura é às 9h30. No domingo, a sala abre às 9h.\n\n'
            f'{isen}, você tem direito à isenção do valor da inscrição de R$ 997. A sua inscrição ainda não foi feita, '
            'e o prazo é 10/12. Para fazer a inscrição, use o botão abaixo.\n\n'
            'Prof. Marcio Carvalho de Sá')
def nome(c): return 'congresso_thb_2026_12_semana_' + c.replace('-', '_') + '_u1'
DOM = 'o.timeholdingbrasil.com.br'
def destino(c): return ('https://timeholdingbrasil.com.br/congresso/?utm_source=whatsapp_api&utm_medium=whatsapp'
                        f'&utm_campaign=congresso-thb-2026-12&utm_content={c}')
def tpl(c):
    ex = ['Ana', 'Diamante'] if c == 'diamantes' else ['Ana']
    return {'name': nome(c), 'language': 'pt_BR', 'category': 'UTILITY',
            'structure': {'body': {'text': texto(c), 'examples': ex}, 'type': 'TEXT',
                          'buttons': [{'type': 'URL', 'text': 'Fazer minha inscrição', 'url': f'https://{DOM}/{LISTAS[c][2]}'}]}}
SK = open(os.path.expanduser('~/.config/switchy/api_key')).read().strip()
HS = {'Api-Authorization': SK, 'Content-Type': 'application/json', 'User-Agent': 'mensageria'}
def sw(u, b): return json.load(urllib.request.urlopen(urllib.request.Request(u, json.dumps(b).encode(), HS, method='POST'), timeout=60))
def ver(ids): return {l['id']: l for l in sw('https://graphql.switchy.io/v1/graphql', {'query': 'query($i:[String!]){links(where:{domain:{_eq:"%s"},id:{_in:$i}}){id url clicks}}' % DOM, 'variables': {'i': ids}})['data']['links']}
def ib(m, path, body=None):
    IB, IK = os.environ['INFOBIP_BASE_URL'], os.environ['INFOBIP_API_KEY']
    r = urllib.request.Request(IB + path, data=json.dumps(body).encode() if body else None, method=m,
                               headers={'Authorization': 'App ' + IK, 'Content-Type': 'application/json', 'Accept': 'application/json'})
    try:
        with urllib.request.urlopen(r, timeout=90) as x: return x.status, json.loads(x.read() or b'{}')
    except urllib.error.HTTPError as e: return e.code, e.read().decode()[:600]
FROM = open(os.path.expanduser('~/.config/infobip/remetente_7946')).read().strip()
if __name__ == '__main__':
    a = sys.argv[1:]
    if 'texto' in a:
        for c in LISTAS: print('==', nome(c), len(texto(c))); print(texto(c)); print()
    if 'links' in a:
        ids = [v[2] for v in LISTAS.values()]; ex = ver(ids)
        for c, v in LISTAS.items():
            if v[2] not in ex: sw('https://api.switchy.io/v1/links/create', {'link': {'domain': DOM, 'id': v[2], 'url': destino(c), 'title': f'Congresso THB · falta uma semana · API · {c}', 'tags': ['congresso-thb-2026-12', 'api']}})
        for l in ver(ids).values(): print(l['id'], '→', l['url'])
    if 'tpl' in a:
        s, d = ib('GET', f'/whatsapp/2/senders/{FROM}/templates'); ja = {t['name'] for t in d.get('templates', [])}
        for c in LISTAS:
            if nome(c) in ja: print(nome(c), 'já existe'); continue
            s, r = ib('POST', f'/whatsapp/2/senders/{FROM}/templates', tpl(c)); print(nome(c), s, str(r)[:200]); time.sleep(2)
    if 'status' in a:
        s, d = ib('GET', f'/whatsapp/2/senders/{FROM}/templates'); T = {t['name']: t for t in d.get('templates', [])}
        for c in LISTAS: t = T.get(nome(c), {}); print(nome(c), t.get('status'), t.get('category'))
