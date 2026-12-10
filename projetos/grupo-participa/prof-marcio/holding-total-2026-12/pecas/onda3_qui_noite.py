"""tipo: script · atualizado: 2026-12-10
Peças de quinta à noite (Meteórico HT34), aprovadas pelo Arthur no Slack 10/12 11h32–11h40 (+ correção 16h02), ordem do Marcos 17h56 "pode agendar para enviar tudo".
"aula" trocada por "vídeo" (regra dele). 19h03: enquete 40 de 127 assistiram aos três (31%) → frase alternativa do Arthur; grupo com ~1.050 pessoas (600 + 474, menos admins).
E-mail com teste A/B de assunto meio a meio (campanha split no AC), listas 748, 750, 751, 755.
Uso: --teste | --agendar"""
import json, os, sys, time
sys.dont_write_bytecode = True; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import onda3_qui as Q
FIM, P2, LG = Q.FIM, Q.P2, Q.LG
EXC = {
 'qui1903': ('19:03', f"""Meus amigos, olhei com calma o resultado da enquete de hoje, e *muita gente ainda não viu os três vídeos*, então hoje é o dia.

E a turma está quase formada. Já somos *mais de 1.050 aqui dentro*, todos alunos e ex-alunos meus, e às 8h30 a porta fecha para não entrar mais ninguém.

Quem ainda não viu algum vídeo, ainda dá tempo hoje à noite: {P2}

{FIM}"""),
 'qui2133': ('21:33', f"""Meus amigos, o vídeo de hoje terminou numa pergunta: se tanto bilionário ainda tem participação no próprio nome, o que está passando despercebido? Amanhã eu vou responder, e quem ainda não assistiu ao vídeo 3 consegue ver hoje: {P2}

Amanhã a porta do grupo fecha às *8h30*. Às *9h* eu mando aqui o link da página com o vídeo, de mais ou menos 10 minutos, e vale assistir do começo, porque a primeira parte é a resposta e a segunda é o convite. Logo depois, às *9h07*, eu mando o link do convite, que é só para quem está neste grupo e *vale até as 19h*.

Quem é do Método Perfeito também confirma a sua vaga por aqui amanhã.

{FIM}"""),
 'qui2233': ('22:33', """Meus amigos, boa noite. Faltam pouco mais de dez horas para o vídeo, então deixem o celular por perto amanhã cedo, porque a porta do grupo fecha às *8h30* e às *9h* eu vou estar aqui com vocês.

Forte abraço."""),
}
ANT = {
 'qui1945': ('19:45', f"""Meus amigos, *mais de 1.050 colegas já estão no grupo dos alunos*, e a turma de amanhã está praticamente formada.

Se você é ou já foi meu aluno e ainda não entrou, *a porta fecha amanhã às 8h30*: {LG}

Quem entrou já viu os três vídeos da minha palestra de agosto e, amanhã às 9h, recebe lá dentro a resposta sobre o que mudou no modelo de três células, junto com um convite que é só para quem estiver no grupo.

{FIM}"""),
 'qui2103': ('21:03', f"""Meus amigos, essa é a *última noite para entrar no grupo dos alunos*.

*A porta fecha amanhã às 8h30*, e depois disso não entra mais ninguém: {LG}

*Amanhã, às 9h*, eu vou explicar lá dentro o que mudou no modelo de três células e o que isso muda no trabalho de quem vai atuar com holding em 2027. Logo depois do vídeo, vou abrir um convite que é só para quem estiver no grupo.

{FIM}"""),
}
L = ['748', '750', '751', '755']
EM = {
 'N1': ('18:33', ['%IF !empty($FIRSTNAME)%%FIRSTNAME%, esse%ELSE%Esse%/IF% grupo não é para todo mundo', '%IF !empty($FIRSTNAME)%%FIRSTNAME%, devo%ELSE%Devo%/IF% guardar o seu lugar?'],
        'Amanhã às 8h30 a porta fecha. Só fica quem decidiu.',
        ['Vou ser direto com você. Amanhã às 9h eu vou conversar no grupo dos alunos só com quem está decidido a fazer de 2027 o ano do seu escritório.',
         'Não é para quem está curioso nem para quem vai deixar para depois. É para quem já entendeu que a holding familiar de hoje não é a de dois anos atrás, que o fisco está atrás de quem faz no improviso e que, para quem trabalha com método, a oportunidade nunca foi tão grande.',
         'É por isso que a porta fecha às 8h30, meia hora antes do vídeo. Eu quero falar com uma turma formada, de quem é ou já foi meu aluno, e logo depois do vídeo abrir um convite que é só para quem estiver lá dentro. <b>Depois das 8h30, não entra mais ninguém.</b>',
         'Se 2027 vai ser o seu ano, entre agora:', 'BOTAO', 'Se não for, tudo bem. Mas não deixa para amanhã de manhã.']),
 'N2': ('21:03', ['%IF !empty($FIRSTNAME)%%FIRSTNAME%, você%ELSE%Você%/IF% ainda não entrou', '%IF !empty($FIRSTNAME)%%FIRSTNAME%, amanhã%ELSE%Amanhã%/IF% às 8h30 eu fecho'],
        'Depois disso, não entra mais ninguém.',
        ['Essa é a última noite para entrar no grupo dos alunos.',
         'Amanhã, às 9h, eu vou explicar lá dentro o que mudou no modelo de três células e o que isso muda para quem vai trabalhar com holding em 2027. Logo depois do vídeo, vou abrir um convite que é só para quem estiver no grupo. Esse vídeo não vai para a lista nem para os anúncios, ele fica lá dentro.',
         '<b>A porta fecha amanhã às 8h30.</b> Se você quer fazer de 2027 o ano do seu escritório, entre agora:', 'BOTAO']),
}
REG = os.path.expanduser('~/.local/share/ht34/onda3_qui_noite.json'); R = json.load(open(REG)) if os.path.exists(REG) else {}
def salva(): json.dump(R, open(REG, 'w'), indent=1)
def msgs_email(k):
    import email_met_convite as E
    h, ass, pre, p = EM[k]; ids = []
    for i, a in enumerate(ass):
        kk = f'{k}{"AB"[i]}'; E.V[kk] = {'listas': L, 'assunto': a, 'pre': pre, 'p': p}
        ids.append(E.msg(kk))
    return E, ids
a = sys.argv
if '--teste' in a:
    ms = [{'type': 'extendedTextMessage', 'message': {'text': '*TESTE · HT34 Meteórico · quinta à noite*\nTextos do Slack do Arthur (11h32–11h40 e 16h02), "aula" → "vídeo". Ordem de horário.'}}]
    pecas = sorted([(h, 'GRUPO EXCLUSIVO (#1 e #3, pelo 1410)', t) for h, t in EXC.values()] + [(h, 'GRUPOS ANTIGOS (96, pelo 5975 e 1410)', t) for h, t in ANT.values()])
    for h, pub, t in pecas: ms += [{'type': 'extendedTextMessage', 'message': {'text': f'— {h} · {pub} —'}}, {'type': 'extendedTextMessage', 'message': {'text': t}}]
    print('grupo teste', Q.post({'releaseId': 'JdyS5RoWxQk57twFG9Im', 'accountsFrom': 'accounts', 'accounts': ['KQXPt5wwslHavxEWlJJ7'], 'to': {'type': 'groups', 'ids': ['120363409772085182']}, 'data': {'messages': ms}}).get('id'))
    for k in EM:
        E, ids = msgs_email(k)
        for i, mid in enumerate(ids):
            t = f'teste_{k}{"AB"[i]}'
            if t not in E.S:
                E.S[t] = E.v1('campaign_create', {'type': 'single', 'name': f'[holding-total-2026-12] E-MAIL · METEÓRICO · {k}{"AB"[i]} · TESTE', 'status': '0', 'public': '0', 'tracklinks': 'all', 'trackreads': '1', 'htmlunsub': '1', 'sdate': '2026-12-31 23:59:00', f'p[{L[0]}]': L[0], f'm[{mid}]': '100'})['id']; E.salva()
            for e in E.TESTE_PARA: print('teste e-mail', k, "AB"[i], e, E.v1('campaign_send', {'email': e, 'campaignid': E.S[t], 'messageid': mid, 'type': 'mime', 'action': 'test'}).get('result_message'))
if '--agendar' in a:
    for k, (h, t) in sorted(EXC.items(), key=lambda x: x[1][0]):
        p = 'exc-' + k
        if p in R: print('já', p); continue
        r = Q.post({'releaseId': Q.REL_EXC, 'accountsFrom': 'accounts', 'accounts': [Q.C1410], 'to': {'type': 'groups', 'ids': Q.GIDS_EXC}, 'data': {'messages': [{'type': 'extendedTextMessage', 'message': {'text': t}}]}, 'scheduledTo': Q.iso(h),
                    'options': {'shippingSpeed': 'custom', 'customShippingSpeed': {'min': 40, 'max': 70}}})
        R[p] = r.get('id') or str(r); salva(); print(p, h, R[p], flush=True); time.sleep(5)
    for k in EM:
        p = 'email-' + k
        if p in R: print('já', p); continue
        E, ids = msgs_email(k); h = EM[k][0]
        n = {'N1': 'NÃO É PARA TODO MUNDO (QUI 18H33) (email-met-05)', 'N2': 'ÚLTIMA NOITE (QUI 21H03) (email-met-06)'}[k]
        d = {'type': 'split', 'split_type': 'even', 'name': f'[holding-total-2026-12] E-MAIL · METEÓRICO DA BASE · {n} · A/B', 'sdate': f'2026-12-10 {h}:00', 'status': '1', 'public': '0',
             'tracklinks': 'all', 'trackreads': '1', 'htmlunsub': '1'}
        for mid in ids: d[f'm[{mid}]'] = '50'
        for x in L: d[f'p[{x}]'] = x
        r = E.v1('campaign_create', d); R[p] = r.get('id') or str(r); salva(); print(p, h, r.get('id'), r.get('result_message'), flush=True)
    for k, (h, t) in sorted(ANT.items(), key=lambda x: x[1][0]):
        for conta, alvos in ((Q.C5975, Q.A5975), (Q.C1410, Q.A1410)):
            for rid, (nome, gids) in alvos.items():
                p = f'ant-{k}-{rid}'
                if p in R: print('já', p); continue
                r = Q.post({'releaseId': rid, 'accountsFrom': 'accounts', 'accounts': [conta], 'to': {'type': 'groups', 'ids': gids}, 'data': {'messages': [{'type': 'extendedTextMessage', 'message': {'text': t}}]}, 'options': Q.OPT, 'scheduledTo': Q.iso(h)})
                R[p] = r.get('id') or str(r); salva(); print(p, nome, len(gids), h, R[p], flush=True); time.sleep(8)
