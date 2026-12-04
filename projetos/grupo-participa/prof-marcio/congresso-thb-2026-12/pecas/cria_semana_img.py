"""Congresso THB · falta uma semana COM IMAGEM, texto exato do doc do Arthur (03/12), MARKETING (ordem do Marcos Paulo 04/12: 'manda com a foto, marketing mesmo').
Uso: cria_semana_img.py texto | tpl | status"""
import json, os, sys, time, urllib.request, urllib.error
IMG = 'https://storage.sendflow.pro/temp/sendapi-uploads/Aio89bRO1kRK04YffONkJaYGWe73/4795391a-1637-4843-9227-fa8731a83d46/congresso-falta-uma-semana.jpg'
CORPO = ('Falta uma semana. Nos dias 11, 12 e 13 de dezembro, o Time Holding Brasil realiza o 1º Congresso Online de '
         'Estruturação Patrimonial e de Negócios, pelo Zoom.\n\n'
         'Sexta e sábado, a sala abre às 9h e a abertura é às 9h30. No domingo, a sala abre às 9h.\n\n')
FIM = '\n\nPosso contar com você?\n\nForte abraço,\nProf. Marcio'
L = {
 'membro-thb': ('O nosso Congresso vem aí. Pela primeira vez, o Time vai se reunir por três dias para fechar 2026 junto e começar 2027 diferente. E eu quero você na sala.',
   'Como membro do Time Holding Brasil, você tem direito à isenção do valor da inscrição de R$ 997. Basta se inscrever até 10/12.', 'falta-uma-semana-membro-ap'),
 'ex-aluno': ('Você já fez parte do Time, e o Time vai se reunir para fechar o ano. Quero você de volta na sala para começar 2027 com a gente.',
   'Como ex-aluno do Time Holding Brasil, você tem direito à isenção do valor da inscrição de R$ 997, assim como os membros do Time Holding Brasil. Basta se inscrever até 10/12.', 'falta-uma-semana-ex-aluno-ap'),
 'aurum': ('Você, que passou pelo Aurum, já caminha perto do Time. Agora o Time vai se reunir para fechar 2026 e começar 2027 diferente, e eu quero você junto.',
   'Como aluno ou ex-aluno do Aurum, você tem direito à isenção do valor da inscrição de R$ 997, assim como os membros do Time Holding Brasil. Basta se inscrever até 10/12.', 'falta-uma-semana-aurum-ap'),
 'diamantes': ('Muito do que o Time construiu em 2026 passou pelas suas mãos. Agora o Time vai se reunir para fechar o ano, e quem chegou a {{2}} precisa estar na sala para abrir 2027 com a gente.',
   'Como {{3}} do Time Holding Brasil, você tem direito à isenção do valor da inscrição de R$ 997. Basta se inscrever até 10/12.', 'falta-uma-semana-diamantes-ap'),
 'acelera-holding': ('Você começou a caminhar com o Time no Acelera Holding. Agora o Time vai se reunir para fechar 2026, e é um bom lugar para você começar 2027 diferente.',
   'Como aluno ou ex-aluno do Acelera Holding, você tem direito à isenção do valor da inscrição de R$ 997, assim como os membros do Time Holding Brasil. Basta se inscrever até 10/12.', 'falta-uma-semana-acelera-ap'),
 'metodo-perfeito': ('Como você já se relaciona com os membros do Time, eu quero você com a gente quando o Time se reunir para fechar 2026 e começar 2027 diferente.',
   'Como aluno ou ex-aluno do Método Perfeito, você tem direito à isenção do valor da inscrição de R$ 997, assim como os membros do Time Holding Brasil. Basta se inscrever até 10/12.', 'falta-uma-semana-metodo-ap'),
}
def texto(c): ab, isen, _ = L[c]; return 'Oi, {{1}}, tudo bem?\n\n' + ab + '\n\n' + CORPO + isen + FIM
def nome(c): return 'congresso_thb_2026_12_semana_' + c.replace('-', '_') + '_img1'
def tpl(c):
    ex = ['Ana', 'Diamante', 'Diamante'] if c == 'diamantes' else ['Ana']
    return {'name': nome(c), 'language': 'pt_BR', 'category': 'MARKETING',
            'structure': {'header': {'format': 'IMAGE', 'example': IMG}, 'body': {'text': texto(c), 'examples': ex},
                          'footer': {'text': 'Para não receber mais, responda SAIR.'}, 'type': 'MEDIA',
                          'buttons': [{'type': 'URL', 'text': 'Fazer minha inscrição', 'url': 'https://o.timeholdingbrasil.com.br/' + L[c][2]}]}}
def ib(m, path, body=None):
    r = urllib.request.Request(os.environ['INFOBIP_BASE_URL'] + path, data=json.dumps(body).encode() if body else None, method=m,
        headers={'Authorization': 'App ' + os.environ['INFOBIP_API_KEY'], 'Content-Type': 'application/json', 'Accept': 'application/json'})
    try:
        with urllib.request.urlopen(r, timeout=90) as x: return x.status, json.loads(x.read() or b'{}')
    except urllib.error.HTTPError as e: return e.code, e.read().decode()[:400]
FROM = '5521987717946'
a = sys.argv[1:]
if 'texto' in a:
    for c in L: print(nome(c), len(texto(c)))
if 'tpl' in a:
    for c in L:
        s, r = ib('POST', f'/whatsapp/2/senders/{FROM}/templates', tpl(c)); print(nome(c), s, (r.get('status'), r.get('category')) if isinstance(r, dict) else r); time.sleep(2)
if 'status' in a:
    s, d = ib('GET', f'/whatsapp/2/senders/{FROM}/templates'); T = {t['name']: t for t in d.get('templates', [])}
    for c in L: t = T.get(nome(c), {}); print(nome(c), t.get('status'), t.get('category'))
