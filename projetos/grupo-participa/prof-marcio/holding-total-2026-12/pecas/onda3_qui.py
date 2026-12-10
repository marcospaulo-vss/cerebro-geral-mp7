"""tipo: script · atualizado: 2026-12-10
Peças de quinta, 10/12, do Meteórico da base (Onda 3 HT34), texto do artefato do Arthur "Mensageria Onda 3 HT34", "aula" trocada por "vídeo".
Ordem dele (10/12 ~7h55): montar e agendar tudo; API só uma (a escolher). Horários no múltiplo de 3 anterior.
Grupo exclusivo (#1 e #3) pelo 1410. Grupos antigos: 5975 (Segredos, HT Antigos, ITBI #1, #2, #3 e sem número) e 1410 (Leads, BF26, Advogados, Contadores), modo seguro.
E-mail: listas 748, 750, 751, 755. Áudio das 16h57 depende da gravação do Prof. Marcio (fora daqui).
GIFs: fonte/met/gera-gif.js (met_grupo_qui_0900, _1200, _2100).
Uso: --teste (Contingência pelo 0541 + e-mail de teste) | --agendar"""
import json, os, sys, time, urllib.request, urllib.error
sys.dont_write_bytecode = True; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from grupo_video_credor import ALVOS as A3994, ALVOS_1410 as A1410
K = open(os.path.expanduser('~/.config/sendflow/api_key')).read().strip()
LG = 'https://sndflw.com/l/holding-2027-g'; P2 = 'https://r.timeholdingbrasil.com.br/tres-celulas-2027-p2'; FIM = '_Holding Familiar é método, não é improviso._'
U = 'https://storage.sendflow.pro/temp/sendapi-uploads/Aio89bRO1kRK04YffONkJaYGWe73/'
GIF = {'0900': U + '80952815-0e17-4229-86db-4b8c8a97d6ea/met_grupo_qui_0900.mp4', '1200': U + 'e7985021-f7fe-460e-9164-fb0fc550e556/met_grupo_qui_1200.mp4',
       '2100': 'https://storage.sendflow.pro/temp/sendapi-uploads/Aio89bRO1kRK04YffONkJaYGWe73/7ae542e3-0c50-43f8-8c94-6bd0d63dd132/met_grupo_qui_2100_ultimo_dia.mp4'}
EXC = {  # grupo exclusivo "Holding em 2027", pelo 1410
 'qui0900': ('08:57', '0900', f"""Meus amigos, bom dia. *Terceiro vídeo, o último antes de sexta.*

Ontem a gente viu o fisco indo atrás da holding feita no improviso. Hoje a pergunta é outra: será que todo bilionário já doou as cotas?

Olhe as declarações públicas das grandes fortunas do país. Muita participação continua no próprio nome. Gente com acesso aos melhores escritórios, e que mesmo assim não fez o que muito profissional faz em toda holding, no automático.

Por quê? Eu termino o vídeo numa pergunta: *o que está passando despercebido?*

Assista ao *vídeo 3* aqui: {P2}

Amanhã, sexta, *às 9h*, eu respondo aqui no grupo.

{FIM}"""),
 'qui1300': ('12:57', None, f"""Meus amigos, uma história antes de amanhã.

Em agosto, em São Paulo, no encontro presencial do Time Holding Brasil, a gente sentou com membros dos maiores escritórios de holding familiar do país.

E o que a gente levou para aquela mesa não foi teoria. Foi o que a gente viu acontecer este ano com holdings feitas na base do improviso, principalmente nas operações de fiscalização dos estados.

Dali saíram *duas alterações no método*. *Amanhã, às 9h*, eu conto quais são e o que elas mudam no trabalho de quem faz holding.

{FIM}"""),
 'qui2130': ('21:27', None, f"""Meus amigos, o vídeo de hoje terminou numa pergunta: se tanto bilionário ainda tem participação no próprio nome, o que está passando despercebido?

Amanhã eu respondo. Quem ainda não assistiu ao vídeo 3, assista hoje: {P2}

Amanhã:

*8h30:* a porta do grupo fecha.
*9h:* o vídeo, aqui no grupo. Cerca de 10 minutos. *Assista do começo*, porque a primeira parte é a resposta e a segunda é o convite.
*9h05:* o link do convite, que vale só até amanhã às 23h59.

Quem é do Método Perfeito: amanhã você também confirma a sua vaga por aqui.

{FIM}"""),
}
ANT = {  # grupos antigos (TA, MP), GIF + legenda, link antes do "ver mais"
 'qui1200': ('09:27', '1200',  # adiantado de 11h57 (ordem dele 10/12 9h10: massificar de manhã nos antigos)
                  f"""Meus amigos, *amanhã às 9h* eu explico no grupo dos alunos *o que mudou no modelo de três células*.

Entre aqui: {LG}

Quem entrar hoje ainda pega *os três vídeos* da minha palestra de agosto. O de hoje termina numa pergunta que eu respondo amanhã.

*A porta fecha amanhã às 8h30.*

{FIM}"""),
 'qui2100': ('20:57', '2100', f"""Meus amigos, *último dia para entrar no grupo dos alunos*.

Entre aqui: {LG}

*Amanhã, às 9h*, eu explico lá dentro o que mudou no modelo de três células, e o que isso muda no trabalho de quem vai atuar com holding em 2027.

*A porta do grupo fecha sexta às 8h30.* Depois, não entra mais ninguém.

{FIM}"""),
}
EMAIL = {
 'L2': ('09:09', {'listas': ['748', '750', '751', '755'], 'assunto': 'Amanhã às 9h eu explico o que mudou nas três células', 'pre': 'A porta do grupo fecha amanhã às 8h30.',
        'p': ['<b>Amanhã, sexta, às 9h</b>, eu explico no grupo dos alunos <b>o que mudou no modelo de três células</b>.',
              'Até lá, o grupo já recebeu os três vídeos da minha palestra de agosto. O de hoje termina numa pergunta: <b>será que todo bilionário já doou as cotas?</b> Os três estão no grupo.',
              'Se você atua com holding, ou quer atuar em 2027, você precisa ouvir isso antes de virar o ano.',
              '<b>A porta do grupo fecha amanhã às 8h30.</b>', 'BOTAO']}),
 'L3': ('20:57', {'listas': ['748', '750', '751', '755'], 'assunto': 'A porta do grupo dos alunos fecha amanhã às 8h30', 'pre': 'Às 9h eu explico o que mudou nas três células. Só lá dentro.',
        'p': ['<b>Amanhã, às 9h</b>, eu explico no grupo dos alunos o que mudou no modelo de três células.',
              '<b>A porta fecha amanhã às 8h30.</b> Se você quer entrar, é agora:', 'BOTAO']}),
}
REL_EXC, GIDS_EXC, C1410, C5975 = 'm6HQ3OAKjLpb76KUYgwV', ['120363433512505253', '120363413880533240'], '2a8oyMqu4Gd99qnPSEnw', 'dv3aXpXXjcVZoYyvcRSU'
A5975 = dict(A3994, **{'Ug2JIHCOL37YrulCTRbb': ('ITBI', ['120363431542718993', '120363431544062344', '120363430746984717', '120363413964787443'])})  # ITBI #4 e #5 sem o 5975
OPT = {'shippingSpeed': 'custom', 'customShippingSpeed': {'min': 40, 'max': 90}, 'customChunkSize': 10, 'customChunkIntervalRange': {'min': 2, 'max': 4}}
REG = os.path.expanduser('~/.local/share/ht34/onda3_qui.jsonl')
def ja(p): return os.path.exists(REG) and any(json.loads(l).get('peca') == p and json.loads(l).get('acao') for l in open(REG))
def anota(d): open(REG, 'a').write(json.dumps(d) + '\n')
def post(b):
    r = urllib.request.Request('https://sendflow.pro/sendapi/actions/send-messages', json.dumps(b).encode(), {'Authorization': 'Bearer ' + K, 'Content-Type': 'application/json', 'User-Agent': 'curl/8.7.1', 'Accept': '*/*'})
    try: return json.loads(urllib.request.urlopen(r, timeout=90).read())
    except urllib.error.HTTPError as e: return {'erro': e.code, 'msg': e.read().decode()[:300]}
def m(gif, t): return [{'type': 'videoMessage', 'message': {'video': {'url': GIF[gif]}, 'gifPlayback': True, 'caption': t}}] if gif else [{'type': 'extendedTextMessage', 'message': {'text': t}}]
def iso(h): return f'2026-12-10T{h}:00-03:00'
def emails(teste):
    import email_met_convite as E
    for k, (h, v) in EMAIL.items():
        E.V[k] = v; mid = E.msg(k); l = v['listas'][0]
        if teste:
            if 'teste_' + k not in E.S:
                E.S['teste_' + k] = E.v1('campaign_create', {'type': 'single', 'name': f'[holding-total-2026-12] E-MAIL · METEÓRICO · {k} (QUI) · TESTE', 'status': '0', 'public': '0',
                                         'tracklinks': 'all', 'trackreads': '1', 'htmlunsub': '1', 'sdate': '2026-12-31 23:59:00', f'p[{l}]': l, f'm[{mid}]': '100'})['id']; E.salva()
            for e in E.TESTE_PARA: print('teste e-mail', k, e, E.v1('campaign_send', {'email': e, 'campaignid': E.S['teste_' + k], 'messageid': mid, 'type': 'mime', 'action': 'test'}).get('result_message'))
        else:
            if ja('email-' + k): print('já', k); continue
            n = {'L2': 'LEMBRETE 2 (QUI 9H) (email-met-03)', 'L3': 'ÚLTIMA CHAMADA (QUI NOITE) (email-met-04)'}[k]
            d = {'type': 'single', 'name': f'[holding-total-2026-12] E-MAIL · METEÓRICO DA BASE · {n}', 'sdate': f'2026-12-10 {h}:00', 'status': '1', 'public': '0',
                 'tracklinks': 'all', 'trackreads': '1', 'htmlunsub': '1', f'm[{mid}]': '100'}
            for x in v['listas']: d[f'p[{x}]'] = x
            r = E.v1('campaign_create', d); anota({'peca': 'email-' + k, 'acao': r.get('id'), 'sdate': d['sdate']}); print('e-mail', k, r.get('id'), r.get('result_message'), d['sdate'])
if __name__ == '__main__':
    a = sys.argv
    if '--teste' in a:
        ms = [{'type': 'extendedTextMessage', 'message': {'text': '*TESTE · HT34 Meteórico · quinta 10/12*\nTexto do artefato do Arthur, "aula" trocada por "vídeo". Horários no múltiplo de 3.'}}]
        for k, (h, g, t) in sorted(EXC.items(), key=lambda x: x[1][0]): ms += [{'type': 'extendedTextMessage', 'message': {'text': f'— GRUPO EXCLUSIVO · {h} —'}}] + m(g, t)
        for k, (h, g, t) in sorted(ANT.items(), key=lambda x: x[1][0]): ms += [{'type': 'extendedTextMessage', 'message': {'text': f'— GRUPOS ANTIGOS · {h} —'}}] + m(g, t)
        print('grupo teste', post({'releaseId': 'JdyS5RoWxQk57twFG9Im', 'accountsFrom': 'accounts', 'accounts': ['KQXPt5wwslHavxEWlJJ7'], 'to': {'type': 'groups', 'ids': ['120363409772085182']}, 'data': {'messages': ms}}))
        emails(True)
    if '--agendar' in a:
        for k, (h, g, t) in sorted(EXC.items(), key=lambda x: x[1][0]):
            p = 'exc-' + k
            if ja(p): print('já', p); continue
            r = post({'releaseId': REL_EXC, 'accountsFrom': 'accounts', 'accounts': [C1410], 'to': {'type': 'groups', 'ids': GIDS_EXC}, 'data': {'messages': m(g, t)}, 'scheduledTo': iso(h),
                      'options': {'shippingSpeed': 'custom', 'customShippingSpeed': {'min': 40, 'max': 70}}})
            anota({'peca': p, 'acao': r.get('id'), 'agendado': iso(h), 'r': str(r)[:200]}); print(p, h, r.get('id') or r, flush=True); time.sleep(20)
        emails(False)
        for k, (h, g, t) in sorted(ANT.items(), key=lambda x: x[1][0]):
            for conta, alvos in ((C5975, A5975), (C1410, A1410)):
                for rid, (nome, gids) in alvos.items():
                    p = f'ant-{k}-{rid}'
                    if ja(p): print('já', p); continue
                    r = post({'releaseId': rid, 'accountsFrom': 'accounts', 'accounts': [conta], 'to': {'type': 'groups', 'ids': gids}, 'data': {'messages': m(g, t)}, 'options': OPT, 'scheduledTo': iso(h)})
                    anota({'peca': p, 'nome': nome, 'grupos': len(gids), 'acao': r.get('id'), 'agendado': iso(h), 'r': str(r)[:200]}); print(p, nome, len(gids), h, r.get('id') or r, flush=True); time.sleep(20)
