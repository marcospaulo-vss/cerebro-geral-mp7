"""tipo: script · atualizado: 2026-12-10
Sexta 11/12 do Meteórico HT34: peças de texto e o áudio do trio, do artefato "Mensageria Onda 3 HT34" do Arthur (versão de 10/12 17h3x) e do Slack (msgs 22–30, 17h11, 17h32).
Ordem do Marcos 17h56 ("pode agendar para enviar tudo") e 18h25 ("revise tudo, até as mensagens de amanhã"). "aula" vira "vídeo".
Fora daqui (faltam insumos): imagens (exc 07h33, 12h03, 15h33, 23h03; antigos 12h06, 16h12), GIF 18h57, vídeos de depoimento (cortes do Matheus),
[N] da Hotmart (12h03, 15h33), grupo do Método Perfeito (09h33 e variantes), e-mails só para membros do grupo (lista do Victor).
Antigos: 07h03, 08h03 e 08h33 vão aos 96 grupos; 14h21, 17h21 e 21h09 vão sem os BF26 até ele dizer se BF26 é o grupo do Método Perfeito.
Uso: --teste | --agendar      Registro ~/.local/share/ht34/onda3_sex.json"""
import json, os, sys, time
sys.dont_write_bytecode = True; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import onda3_qui as Q
FIM, LG = Q.FIM, Q.LG
T = lambda h: f'https://r.timeholdingbrasil.com.br/tc-{h.replace(":", "")}'
GA = lambda h: f'https://r.holdingtotal.com.br/ga-{h.replace(":", "")}'
MP = 'https://r.timeholdingbrasil.com.br/mp-grupo'
AUDIO = 'https://storage.sendflow.pro/temp/sendapi-uploads/Aio89bRO1kRK04YffONkJaYGWe73/fcf6ca9a-5f61-47e2-a7f4-d1abb3612b22/ht34-audio-trio-1706-v1.mp3'
txt = lambda t: {'type': 'extendedTextMessage', 'message': {'text': t}}
EXC = {
 '0833': [txt("Meus amigos, *a porta do grupo fechou*, e daqui para frente não entra mais ninguém. Daqui a pouco, *às 9h*, eu mando aqui o link do vídeo, então *deixem o celular por perto e assistam do começo*.")],
 '0900': [txt(f"Meus amigos, como eu prometi, aqui está a resposta à pergunta em que a gente parou ontem: *se tanto bilionário ainda tem participação no próprio nome, o que está passando despercebido?*\n\nO vídeo está nesta página, e vale *assistir do começo*, porque primeiro eu explico *o que mudou no modelo de três células desde agosto*, incluindo *a variante sem doação de quotas*, e depois apresento *o convite que eu preparei só para vocês*: {T('09:00')}")],
 '0907': [txt(f"Meus amigos, para quem já assistiu ao vídeo, aqui está *o convite que eu apresentei*, com todos os detalhes: {T('09:07')}\n\nÉ o *Holding Total*, a imersão no método de holding familiar, *ao vivo pelo Zoom e de câmera aberta*, *de 18 a 20 de dezembro*, de sexta a domingo, das 10h às 18h. Lá dentro eu dou *a resposta inteira à pergunta dos bilionários*, com o modelo de três células refinado e a variante sem doação de quotas, que são as duas alterações que saíram do encontro de agosto, e passo *o método inteiro, da captação do cliente até a holding finalizada e entregue*.\n\nO investimento é de *R$ 297 à vista ou 12x de R$ 32*.\n\nE para quem está neste grupo eu preparei *uma condição que não está em nenhum outro lugar*: quem se inscrever *até hoje às 19h* ganha lugar no *Grupo de Orientação 2027*, um grupo fechado em que, a cada duas semanas, eu mando um conteúdo com um exercício prático para você aplicar no escritório, para que 2027 seja de fato o ano do seu escritório e você trabalhe com holding familiar do jeito certo, com método.\n\nVocê assiste aos três dias inteiros e, *se achar que não valeu, pede o reembolso* em até 2 dias úteis depois do fim do evento, além do seu direito de arrependimento pelo art. 49 do CDC, *sem pergunta e sem burocracia*.\n\n*A inscrição é por aqui:* {T('09:07')}\n\nE quem é do Método Perfeito já tem a isenção, então é só confirmar a vaga aqui: {MP}\n\nForte abraço,\nProf. Marcio")],
 '1033': [txt(f"Meus amigos, sei que às 9h muita gente estava em audiência, em reunião ou atendendo cliente, então *deixo de novo o link da página com o vídeo*. Vale *assistir do começo*, porque primeiro eu explico o que mudou no modelo de três células e depois apresento o convite.\n\nE quem já viu e quer garantir o lugar no *Grupo de Orientação 2027*, a inscrição é por aqui, *até as 19h*: {T('10:33')}")],
 '1407': [txt(f"Meus amigos, chegaram três perguntas que muita gente aqui deve estar se fazendo, então vou responder por aqui mesmo.\n\n*\"Sou do Time Holding Brasil ativo, serve para mim?\"* *Serve*, porque a imersão ensina *o método inteiro desde o começo, já com as duas alterações de agosto*, e é o lugar para você rever o desenho com calma, em três dias, tirando as dúvidas ao vivo.\n\n*\"Ainda não atuo com holding, consigo acompanhar?\"* *Consegue.* O Holding Total começa na captação do cliente e vai até a holding entregue, e *foi pensado justamente para quem vai começar*.\n\n*\"E se eu não gostar?\"* Você assiste aos três dias e, se achar que não valeu, *pede o reembolso* em até 2 dias úteis depois do evento, além do direito de arrependimento do art. 49 do CDC.\n\nSó um aviso: *é ao vivo, pelo Zoom, e não fica gravado*, então já bloqueie sexta, sábado e domingo, de 18 a 20/12, das 10h às 18h.\n\nO lugar no *Grupo de Orientação 2027* vale para quem se inscrever *até as 19h*: {T('14:07')}")],
 '1703': [txt("Meus amigos, *tem uma coisa que eu não falei no vídeo de manhã*, e ela importa para quem ainda está decidindo, então *ouçam o áudio aqui embaixo*.")],
 '1706': [{'type': 'audioMessage', 'message': {'audio': {'url': AUDIO}, 'ptt': True, 'mimetype': 'audio/mpeg'}}],
 '1707': [txt(f"O lugar no *Grupo de Orientação 2027* fica disponível só *até hoje às 19h*, e depois disso *sai da página e não volta*, nem no webinário de terça. O *Holding Total* é *de 18 a 20 de dezembro*, ao vivo pelo Zoom, por *R$ 297 à vista ou 12x de R$ 32*: {T('17:07')}")],
 '2103': [txt(f"Meus amigos, *faltam menos de três horas*. *Às 23h59*, o lugar no *Grupo de Orientação 2027* sai da página, então quem é deste grupo e quer estar comigo *de 18 a 20 de dezembro*, ao vivo, com o modelo de três células atualizado, *garante agora*: {T('21:03')}\n\nE quem é do Método Perfeito e ainda não confirmou a vaga, o link é este: {MP}")],
 '2359': [txt(f"Meus amigos, *encerrado*. O lugar no *Grupo de Orientação 2027* acabou de sair da página.\n\nObrigado a cada um que esteve aqui esta semana. Para quem garantiu a vaga, *a gente se vê no dia 18, às 10h, no Zoom*, e as instruções de acesso chegam no seu e-mail. E para quem não garantiu, os vídeos da semana continuam com vocês, e *o método continua sendo o mesmo caminho*.\n\n{FIM}\n\nForte abraço,\nProf. Marcio")],
}
ANT = {
 '0703': (True, f"Meus amigos, bom dia. Daqui a duas horas, às *9h*, eu vou explicar no grupo dos alunos *o que mudou no modelo de três células* e, logo depois do vídeo, vou abrir *um convite que é só para quem estiver lá dentro*.\n\n*A porta fecha às 8h30*, então falta uma hora e meia para entrar: {LG}\n\n{FIM}"),
 '0803': (True, f"Meus amigos, *faltam 27 minutos*. Às *8h30* a porta do grupo dos alunos fecha e, às *9h*, eu explico lá dentro o que mudou no modelo de três células, com *um convite que é só para quem estiver no grupo*. Quem ainda não entrou, dá tempo agora: {LG}"),
 '0833': (True, "Meus amigos, *a porta do grupo dos alunos fechou*, e eu agradeço a cada um que entrou. *Às 9h* eu estou lá com vocês, então deixem o celular por perto."),
 '1421': (False, f"Meus amigos, três perguntas aparecem toda vez que eu abro uma turma do Holding Total, e imagino que muita gente daqui esteja com elas agora, então vou responder por aqui mesmo.\n\n*\"Sou do Time Holding Brasil ativo, serve para mim?\"* Serve, porque a imersão ensina o método inteiro desde o começo, já com as duas alterações de agosto, e é o lugar para você rever o desenho com calma, em três dias, tirando as dúvidas ao vivo.\n\n*\"Já fiz o Holding Total, vale fazer de novo?\"* Vale, se você quer trabalhar com o desenho atual. O modelo de três células que você aprendeu foi refinado em agosto, e a variante sem doação de quotas nem existia quando você fez.\n\n*\"E se eu não gostar?\"* Você assiste aos três dias e, se achar que não valeu, pede o reembolso em até 2 dias úteis depois do evento, além do direito de arrependimento do art. 49 do CDC.\n\nSó um aviso: *é ao vivo, pelo Zoom, e não fica gravado*, então já bloqueie sexta, sábado e domingo, de 18 a 20/12, das 10h às 18h.\n\nA inscrição é por aqui: {GA('14:21')}"),
 '1721': (False, f"Meus amigos, hoje de manhã, no vídeo do grupo dos alunos, eu falei do preferido e do preterido, e quero trazer isso para cá, porque vale para todo mundo que foi meu aluno.\n\nTodo cliente que tem patrimônio já tem um advogado ou um contador de confiança. Durante muito tempo, quando esse cliente queria fazer uma holding, ele procurava outra pessoa, alguém que sabia o método, e o profissional de confiança ficava de fora.\n\nIsso mudou. Hoje o cliente chega no profissional de confiança e diz que quer fazer uma holding, e muita gente, sem saber como começar e como terminar, levanta a mão e diz *\"deixa comigo\"*.\n\nVocê que foi meu aluno não precisa ser essa pessoa. Mas *o desenho que você aprendeu mudou em agosto*, e em janeiro, quando esse cliente bater na sua porta, *ele vai precisar do desenho de agora*.\n\nÉ esse desenho que eu ensino no Holding Total, *de 18 a 20 de dezembro*, ao vivo pelo Zoom: {GA('17:21')}"),
 '2109': (False, f"Meus amigos, boa noite. Muita gente só consegue pensar nisso agora, depois do escritório ou da conversa em casa, então eu deixo aqui o resumo.\n\nO *Holding Total* é *de 18 a 20 de dezembro*, de sexta a domingo, das 10h às 18h, ao vivo pelo Zoom e sem gravação. É a última imersão de 2026, com o modelo de três células refinado em agosto e a variante sem doação de quotas, e o investimento é de *R$ 297 à vista ou 12x de R$ 32*.\n\nSe você quer *começar 2027 com o desenho atual*, a inscrição é por aqui: {GA('21:09')}"),
}
BF26 = {'CiHdZJsQn06SYzGPMhMH', 'D94OTzpfoK13WeiM3IcM', 'ZHCd0RrBGYkUBXAi53FN'}
iso = lambda hm: f'2026-12-11T{hm[:2]}:{hm[2:]}:00-03:00'
REG = os.path.expanduser('~/.local/share/ht34/onda3_sex.json'); R = json.load(open(REG)) if os.path.exists(REG) else {}
def salva(): json.dump(R, open(REG, 'w'), indent=1)
a = sys.argv
if '--teste' in a:
    ms = [txt('*TESTE · HT34 Meteórico · SEXTA 11/12* (texto e áudio; imagens, vídeos e [N] ainda não)\nOrdem de horário. Exclusivo pelo 1410; antigos pelo 5975 e 1410.')]
    pecas = sorted([(h, 'GRUPO EXCLUSIVO', m) for h, m in EXC.items()] + [(h, 'GRUPOS ANTIGOS' + ('' if todos else ' (sem BF26)'), [txt(t)]) for h, (todos, t) in ANT.items()], key=lambda x: x[0])
    for h, pub, m in pecas: ms += [txt(f'— {h[:2]}h{h[2:]} · {pub} —')] + m
    print('teste', Q.post({'releaseId': 'JdyS5RoWxQk57twFG9Im', 'accountsFrom': 'accounts', 'accounts': ['KQXPt5wwslHavxEWlJJ7'], 'to': {'type': 'groups', 'ids': ['120363409772085182']}, 'data': {'messages': ms}}))
if '--agendar' in a:
    for h, m in EXC.items():
        p = 'exc-' + h
        if p in R: continue
        r = Q.post({'releaseId': Q.REL_EXC, 'accountsFrom': 'accounts', 'accounts': [Q.C1410], 'to': {'type': 'groups', 'ids': Q.GIDS_EXC}, 'data': {'messages': m}, 'scheduledTo': iso(h),
                    'options': {'shippingSpeed': 'custom', 'customShippingSpeed': {'min': 40, 'max': 70}}})
        R[p] = r.get('id') or str(r); salva(); print(p, R[p], flush=True); time.sleep(5)
    for h, (todos, t) in ANT.items():
        for conta, alvos in ((Q.C5975, Q.A5975), (Q.C1410, Q.A1410)):
            for rid, (nome, gids) in alvos.items():
                p = f'ant-{h}-{rid}'
                if p in R or (not todos and rid in BF26): continue
                r = Q.post({'releaseId': rid, 'accountsFrom': 'accounts', 'accounts': [conta], 'to': {'type': 'groups', 'ids': gids}, 'data': {'messages': [txt(t)]}, 'options': Q.OPT, 'scheduledTo': iso(h)})
                R[p] = r.get('id') or str(r); salva(); print(p, nome, len(gids), R[p], flush=True); time.sleep(8)
# E-mail sex 07h03 (Arthur 11h46, msg do artefato "última chamada (manhã)"), A/B meio a meio, listas 748/750/751/755 (sem filtro de quem já entrou: o AC não sabe quem está no grupo)
L = ['748', '750', '751', '755']
S1 = ('07:03', ['%IF !empty($FIRSTNAME)%%FIRSTNAME%, você%ELSE%Você%/IF% vem?', '%IF !empty($FIRSTNAME)%%FIRSTNAME%, 1h30%ELSE%1h30%/IF% para fechar'],
      'Às 8h30 a porta fecha. Às 9h eu começo.',
      ['Às 9h de hoje eu vou explicar no grupo dos alunos o que mudou no modelo de três células e, logo depois do vídeo, vou abrir um convite que é só para quem estiver lá dentro.',
       '<b>A porta fecha às 8h30</b>, e depois disso não entra mais ninguém. Se você quer fazer de 2027 o ano do seu escritório, ainda dá tempo:', 'BOTAO'])
if '--email' in a or '--email-teste' in a:
    import email_met_convite as E
    h, ass, pre, p = S1; ids = []
    for i, x in enumerate(ass):
        k = f'S1{"AB"[i]}'; E.V[k] = {'listas': L, 'assunto': x, 'pre': pre, 'p': p}; ids.append(E.msg(k))
    if '--email-teste' in a:
        for i, mid in enumerate(ids):
            t = f'teste_S1{"AB"[i]}'
            if t not in E.S:
                E.S[t] = E.v1('campaign_create', {'type': 'single', 'name': f'[holding-total-2026-12] E-MAIL · METEÓRICO · S1{"AB"[i]} · TESTE', 'status': '0', 'public': '0', 'tracklinks': 'all', 'trackreads': '1', 'htmlunsub': '1', 'sdate': '2026-12-31 23:59:00', f'p[{L[0]}]': L[0], f'm[{mid}]': '100'})['id']; E.salva()
            for e in E.TESTE_PARA: print('teste', "AB"[i], e, E.v1('campaign_send', {'email': e, 'campaignid': E.S[t], 'messageid': mid, 'type': 'mime', 'action': 'test'}).get('result_message'))
    elif 'email-S1' not in R:
        d = {'type': 'split', 'split_type': 'even', 'name': '[holding-total-2026-12] E-MAIL · METEÓRICO DA BASE · VOCÊ VEM? (SEX 07H03) (email-met-07) · A/B', 'sdate': '2026-12-11 07:03:00', 'status': '1', 'public': '0', 'tracklinks': 'all', 'trackreads': '1', 'htmlunsub': '1'}
        for mid in ids: d[f'm[{mid}]'] = '50'
        for x in L: d[f'p[{x}]'] = x
        r = E.v1('campaign_create', d); R['email-S1'] = r.get('id') or str(r); salva(); print('email-S1', r.get('id'), r.get('result_message'))
