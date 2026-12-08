"""tipo: script · atualizado: 2026-12-08
Convite do Meteórico da base (Onda 3 HT34) nos grupos antigos mapeados (ordem dele, 08/12: "só os outros mapeados", sem THB,
Alunos Ativos, Encontros, Platina e Diamante). 3994: Segredos 48, HT Antigos 11, ITBI 6. 1410: Leads 15, BF26 Outros 9, Advogados 6, Contadores 3.
Copy do artefato do Arthur (grupos, 18h00, convite), "aula" trocada por "vídeo" (regra dele). Link rastreado: sndflw.com/l/holding-2027-g.
Modo seguro (40–90 s, pacotes de 10, 2–4 min). Trava em ~/.local/share/ht34/grupo_met_convite.jsonl.
Uso: python3 -I grupo_met_convite.py --peca 1800|2115|qua1200 [--n N] --teste <id conta> | --enviar [--quando ISO]
GIF no modelo aprovado (MP4 com gifPlayback), um por horário: pecas/fonte/met/gera-gif.js."""
import json, os, sys, time, urllib.request, urllib.error
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from grupo_video_credor import ALVOS as A3994, ALVOS_1410 as A1410
K = open(os.path.expanduser('~/.config/sendflow/api_key')).read().strip(); LOG = os.path.expanduser('~/.local/share/ht34/grupo_met_convite.jsonl')
GIF = {'1800': 'https://storage.sendflow.pro/temp/sendapi-uploads/Aio89bRO1kRK04YffONkJaYGWe73/cfaaa3be-55cc-4254-bd88-60eaf1a7070d/met_grupo_1800.mp4',
       'qua1200': 'https://storage.sendflow.pro/temp/sendapi-uploads/Aio89bRO1kRK04YffONkJaYGWe73/5baa15c9-8feb-4bd8-87eb-1f8615b5a285/met_grupo_qua_1200.mp4'}
A3994 = dict(A3994, **{'Ug2JIHCOL37YrulCTRbb': ('ITBI', '120363431542718993 120363431544062344 120363432874627014 120363433089582430 120363430746984717 120363413964787443'.split())})
CONTAS = [('x8YpV5WExo5QmCjwsxut', A3994), ('2a8oyMqu4Gd99qnPSEnw', A1410)]
L = 'https://sndflw.com/l/holding-2027-g'
TXT = {'1800': f"""Meus amigos, agora que o ano está acabando, tem um assunto muito importante.

Entre aqui: {L}

Quem passou pelo Time Holding Brasil ou foi meu aluno em algum momento precisa estar por dentro dele para começar o ano do jeito certo: as mudanças que aconteceram no modelo de três células.

Eu falo disso desde agosto, no encontro presencial do Time Holding Brasil, em São Paulo. Reforcei muito nos últimos meses. E não tem como começar 2027 atuando com holding, ou querendo começar, sem entender o que está acontecendo.

Por isso eu abri um grupo fechado só para alunos e ex-alunos. Lá dentro vai ter um vídeo por dia, cortes da palestra que eu dei no encontro de agosto: a nova era da holding familiar, o que mudou no comportamento do fisco e uma pergunta que quase ninguém está fazendo.

Na sexta, 11/12, às 9h, eu explico lá dentro, em detalhe, o que mudou no modelo. A porta do grupo fecha na sexta às 8h30.

Holding Familiar é método, não é improviso.

Forte abraço,
Prof. Marcio""",
 '2115': f"""Meus amigos, {{N}} colegas já entraram no grupo dos alunos.

Quem ainda não entrou: {L}

O primeiro vídeo, "A nova era da holding familiar", já está lá. Amanhã cedo entra o segundo.

Holding Familiar é método, não é improviso.""",
 'qua1200': f"""Meus amigos, o grupo dos alunos está enchendo. Já são {{N}} colegas lá dentro.

Quem ainda não entrou: {L}

Hoje cedo entrou o segundo vídeo da minha palestra de agosto: o fisco mudou de comportamento. Amanhã tem o terceiro. Sexta, às 9h, eu explico o que mudou no modelo.

Holding Familiar é método, não é improviso."""}
def msgs(p, n='0'):
    gif = GIF.get(p) or os.environ.get('GIF')
    return [{'type': 'videoMessage', 'message': {'video': {'url': gif}, 'gifPlayback': True, 'caption': TXT[p].replace('{N}', n)}}]
OPT = {'shippingSpeed': 'custom', 'customShippingSpeed': {'min': 40, 'max': 90}, 'customChunkSize': 10, 'customChunkIntervalRange': {'min': 2, 'max': 4}}
def post(body):
    r = urllib.request.Request('https://sendflow.pro/sendapi/actions/send-messages', json.dumps(body).encode(), {'Authorization': 'Bearer ' + K, 'Content-Type': 'application/json', 'User-Agent': 'curl/8.7.1', 'Accept': '*/*'})
    return json.loads(urllib.request.urlopen(r, timeout=90).read())
if __name__ == '__main__':
    a = sys.argv; p = a[a.index('--peca') + 1] if '--peca' in a else '1800'; n = a[a.index('--n') + 1] if '--n' in a else '0'
    quando = a[a.index('--quando') + 1] if '--quando' in a else None  # ISO com fuso, ex.: 2026-12-08T18:00:00-03:00
    if '--teste' in a:
        print(post({'releaseId': 'JdyS5RoWxQk57twFG9Im', 'accountsFrom': 'accounts', 'accounts': [a[a.index('--teste') + 1]], 'to': {'type': 'groups', 'ids': ['120363409772085182']}, 'data': {'messages': msgs(p, n)}}))
    if '--enviar' in a:
        feitos = {(json.loads(l)['peca'], json.loads(l)['release']) for l in open(LOG)} if os.path.exists(LOG) else set()
        for conta, alvos in CONTAS:
            for rid, (nome, gids) in alvos.items():
                if (p, rid) in feitos: print('já feito:', p, nome); continue
                open(LOG, 'a').write(json.dumps({'peca': p, 'release': rid, 'nome': nome, 'estado': 'iniciado', 'quando': time.strftime('%d/%m %H:%M:%S')}) + '\n')  # trava antes
                body = {'releaseId': rid, 'accountsFrom': 'accounts', 'accounts': [conta], 'to': {'type': 'groups', 'ids': gids}, 'data': {'messages': msgs(p, n)}, 'options': OPT}
                if quando: body['scheduledTo'] = quando
                try: res = post(body)
                except urllib.error.HTTPError as e: print('ERRO', nome, e.code, e.read().decode()[:300]); sys.exit(1)
                reg = {'peca': p, 'release': rid, 'nome': nome, 'grupos': len(gids), 'acao': res.get('id'), 'agendado': quando, 'quando': time.strftime('%d/%m %H:%M:%S')}
                open(LOG, 'a').write(json.dumps(reg) + '\n'); print(json.dumps(reg)); time.sleep(30)
