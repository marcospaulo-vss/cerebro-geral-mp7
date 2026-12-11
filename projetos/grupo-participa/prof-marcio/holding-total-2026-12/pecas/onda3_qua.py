"""tipo: script · atualizado: 2026-12-09
Peças de quarta, 09/12, do Meteórico da base (Onda 3 HT34), texto do artefato do Arthur "Mensageria Onda 3 HT34" (versão de 09/12),
"aula" trocada por "vídeo" (regra dele). Grupo exclusivo pelo 6247; grupos antigos pelo grupo_met_convite.py (mesmas contas de 08/12).
  --teste            manda AGORA todas as peças de grupo no Contingência (uma ação, pelo 0541) + e-mail de teste (Marcos e Arthur)
  --email-teste      só o e-mail lembrete 1 (Marcos e Arthur)
Envio real só com ordem dele. Teste não se registra na planilha (regra)."""
import json, os, sys, urllib.request, urllib.error
sys.dont_write_bytecode = True; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
K = open(os.path.expanduser('~/.config/sendflow/api_key')).read().strip()
LG = 'https://sndflw.com/l/holding-2027-g'
B1, P1, P2 = ('https://r.timeholdingbrasil.com.br/tres-celulas-2027-' + x for x in ('bv', 'p1', 'p2'))
FIM = '_Holding Familiar é método, não é improviso._'
EXC = {  # grupo exclusivo "Holding em 2027" (#1 e #3), pelo 6247
 'qua0950': ('09h50', 'texto', f"""Meus amigos, bom dia. *Os dois primeiros vídeos já estão liberados.*

*Vídeo 1: A nova era da holding familiar.* As novas demandas de 2026, a mudança no ITCMD e o que o STF decidiu no Tema 796.
Assista aqui: {B1}

*Vídeo 2: O fisco mudou de comportamento.* A mira da fiscalização hoje é a holding feita no improviso.
Assista aqui: {P1}

Amanhã, *às 9h*, entra o *vídeo 3: será que todo bilionário já doou as cotas?*

E na *sexta, às 9h*, eu fecho esse arco aqui no grupo.

{FIM}"""),
 'qua1200': ('12h00', 'enquete', ('Hoje, a maior parte das holdings que você faz ou quer fazer é de:', ['Uma célula', 'Duas células', 'Três células', 'Ainda não fiz nenhuma'])),
 'qua1700': ('17h00', 'audio', """Meus amigos, vi as respostas da enquete. [comentar o resultado real em uma frase]

Deixa eu dizer por que eu marquei sexta para explicar a mudança, e não falei tudo hoje.

Porque eu não quero que vocês ouçam a mudança antes de entender o cenário. O primeiro vídeo foi isso: a nova era da holding. O de hoje foi o fisco, que mudou de comportamento e foi atrás do improviso. Amanhã cedo vem o terceiro, com uma pergunta que quase ninguém está fazendo: será que todo bilionário já doou as cotas?

Na sexta, com esses três na cabeça, a mudança faz sentido. Sexta, nove horas, aqui no grupo.

Holding familiar é método, não é improviso. Forte abraço."""),
}
ANT = {  # grupos antigos (TA, MP), mesmas contas e grupos do convite de 08/12
 'qua1000': ('10h00', f"""Meus amigos, bom dia. *Já são mais de 500 colegas* no grupo dos alunos.

Os dois primeiros vídeos da minha palestra de agosto já estão lá:

1. *A nova era da holding familiar.*
2. *O fisco mudou de comportamento.*

Amanhã, *às 9h*, entra o terceiro. E na *sexta, às 9h*, eu explico o que mudou no modelo de três células.

*A porta do grupo fecha sexta às 8h30.*

Quem ainda não entrou: {LG}

{FIM}"""),
 'qua1200': ('12h00', f"""Meus amigos, o grupo dos alunos está enchendo. *Já são mais de 500 colegas lá dentro.*

*Hoje* entrou o segundo vídeo da minha palestra de agosto: *o fisco mudou de comportamento*. Amanhã tem o terceiro. *Sexta, às 9h*, eu explico o que mudou no modelo.

Quem ainda não entrou: {LG}

{FIM}"""),
}
EMAIL = {'assunto': 'Saiu o segundo vídeo no grupo dos alunos: o fisco mudou de comportamento',
         'pre': 'Cortes da minha palestra de agosto, em São Paulo. A porta fecha sexta 8h30.',
         'p': ['Ontem eu abri <b>um grupo fechado só para alunos e ex-alunos</b> do Time Holding Brasil e do Método Perfeito.',
               'Lá dentro estão os cortes da palestra que eu dei no encontro presencial do Time Holding Brasil, em agosto, em São Paulo. O primeiro vídeo foi sobre a nova era da holding familiar. Hoje entrou o segundo: <b>o fisco mudou de comportamento</b>, e a mira dele hoje é a holding feita no improviso.',
               'Amanhã tem o terceiro. <b>Na sexta, às 9h</b>, eu explico o que mudou no modelo de três células desde agosto.',
               'BOTAO', '<b>A porta fecha sexta às 8h30.</b>'],
         'listas': ['748', '750', '751', '755']}
def msgs_exc(i):
    h, tipo, t = EXC[i]
    if tipo == 'enquete': return [{'type': 'pollMessage', 'message': {'poll': {'name': t[0], 'values': t[1], 'selectableCount': 1}}}]
    if tipo == 'audio': return [{'type': 'extendedTextMessage', 'message': {'text': '🎙️ ROTEIRO DO ÁUDIO (o Prof. Marcio grava; não sai como texto):\n\n' + t}}]
    return [{'type': 'extendedTextMessage', 'message': {'text': t}}]
def post(b):
    r = urllib.request.Request('https://sendflow.pro/sendapi/actions/send-messages', json.dumps(b).encode(), {'Authorization': 'Bearer ' + K, 'Content-Type': 'application/json', 'User-Agent': 'curl/8.7.1', 'Accept': '*/*'})
    try: return json.loads(urllib.request.urlopen(r, timeout=90).read())
    except urllib.error.HTTPError as e: return {'erro': e.code, 'msg': e.read().decode()[:300]}
def email_teste():
    import email_met_convite as E
    E.V['L1'] = EMAIL
    m = E.msg('L1'); l = EMAIL['listas'][0]
    if 'teste_L1' not in E.S:
        E.S['teste_L1'] = E.v1('campaign_create', {'type': 'single', 'name': '[holding-total-2026-12] E-MAIL · METEÓRICO DA BASE · LEMBRETE 1 (QUA) · TESTE', 'status': '0', 'public': '0',
                               'tracklinks': 'all', 'trackreads': '1', 'htmlunsub': '1', 'sdate': '2026-12-31 23:59:00', f'p[{l}]': l, f'm[{m}]': '100'})['id']; E.salva()
    for e in E.TESTE_PARA: print('e-mail', e, E.v1('campaign_send', {'email': e, 'campaignid': E.S['teste_L1'], 'messageid': m, 'type': 'mime', 'action': 'test'}).get('result_message'))
if __name__ == '__main__':
    a = sys.argv
    if '--teste' in a:
        cab = ('*TESTE · HT34 Onda 3 · quarta 09/12*\nTexto do artefato do Arthur, "aula" trocada por "vídeo".\n'
               'API 12h: template aprovado met_video2_u1 (teste no 1203 e no Arthur). E-mail lembrete 1: teste no e-mail.')
        m = [{'type': 'extendedTextMessage', 'message': {'text': cab}}]
        for i in sorted(EXC, key=lambda x: EXC[x][0]):
            m += [{'type': 'extendedTextMessage', 'message': {'text': f'— GRUPO EXCLUSIVO · {EXC[i][0]} —'}}] + msgs_exc(i)
        for i in sorted(ANT, key=lambda x: ANT[x][0]):
            m += [{'type': 'extendedTextMessage', 'message': {'text': f'— GRUPOS ANTIGOS · {ANT[i][0]} —'}}, {'type': 'extendedTextMessage', 'message': {'text': ANT[i][1]}}]
        print('grupo', post({'releaseId': 'JdyS5RoWxQk57twFG9Im', 'accountsFrom': 'accounts', 'accounts': ['KQXPt5wwslHavxEWlJJ7'], 'to': {'type': 'groups', 'ids': ['120363409772085182']}, 'data': {'messages': m}}))
    if '--teste' in a or '--email-teste' in a: email_teste()

# ---- envio real (só com ordem dele) ----
REL_EXC, GIDS_EXC, C1410 = 'm6HQ3OAKjLpb76KUYgwV', ['120363433512505253', '120363413880533240'], '2a8oyMqu4Gd99qnPSEnw'  # grupos atuais pelo 1410 (ordem dele, 09/12)
GIF_QUA = 'https://storage.sendflow.pro/temp/sendapi-uploads/Aio89bRO1kRK04YffONkJaYGWe73/5baa15c9-8feb-4bd8-87eb-1f8615b5a285/met_grupo_qua_1200.mp4'
REG = os.path.expanduser('~/.local/share/ht34/onda3_qua.jsonl')
def ja(p): return os.path.exists(REG) and any(json.loads(l).get('peca') == p for l in open(REG))
def anota(d): open(REG, 'a').write(json.dumps(d) + '\n')
def enviar_exc(p, quando=None):
    if ja('exc-' + p): sys.exit('já enviado: exc-' + p)
    h, tipo, t = EXC[p]
    m = [{'type': 'videoMessage', 'message': {'video': {'url': GIF_QUA}, 'gifPlayback': True, 'caption': t}}] if tipo == 'texto' else msgs_exc(p)
    b = {'releaseId': REL_EXC, 'accountsFrom': 'accounts', 'accounts': [C1410], 'to': {'type': 'groups', 'ids': GIDS_EXC}, 'data': {'messages': m},
         'options': {'shippingSpeed': 'custom', 'customShippingSpeed': {'min': 40, 'max': 70}}}
    if quando: b['scheduledTo'] = quando
    anota({'peca': 'exc-' + p, 'estado': 'iniciado'}); r = post(b); anota({'peca': 'exc-' + p, 'acao': r.get('id'), 'agendado': quando, 'r': str(r)[:200]}); print(r)
def enviar_email():
    if ja('email-l1'): sys.exit('já enviado: email-l1')
    import email_met_convite as E, time
    E.V['L1'] = EMAIL; m = E.msg('L1')
    d = {'type': 'single', 'name': '[holding-total-2026-12] E-MAIL · METEÓRICO DA BASE · LEMBRETE 1 (QUA) (email-met-02)', 'sdate': time.strftime('%Y-%m-%d %H:%M:%S', time.localtime(time.time() + 120)),
         'status': '1', 'public': '0', 'tracklinks': 'all', 'trackreads': '1', 'htmlunsub': '1', f'm[{m}]': '100'}
    for l in EMAIL['listas']: d[f'p[{l}]'] = l
    anota({'peca': 'email-l1', 'estado': 'iniciado'}); r = E.v1('campaign_create', d); anota({'peca': 'email-l1', 'camp': r.get('id'), 'sdate': d['sdate']}); print(r.get('id'), r.get('result_message'), d['sdate'])
if __name__ == '__main__':
    if '--enviar-exc' in sys.argv: enviar_exc(sys.argv[sys.argv.index('--enviar-exc') + 1], sys.argv[sys.argv.index('--quando') + 1] if '--quando' in sys.argv else None)
    if '--enviar-email' in sys.argv: enviar_email()
