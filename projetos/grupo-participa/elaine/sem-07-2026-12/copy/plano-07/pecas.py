"""Peças do plano de mensageria até a 1ª noite (02 a 07/12): grupo antigo, API (MQL antigo) e e-mail (MQL antigo).
Voz da Dra. Elaine em 1ª pessoa no grupo e no e-mail; API em Utilidade, só texto, tom de aviso.
Fontes: roteiros/ (live 1, live 3, vídeos 1 e 3, CPL 1) e a régua aprovada dos grupos antigos. Sem 'aula', sem promessa, sem escassez falsa.
A 1ª noite é estreia gravada: nunca dizer 'ao vivo' para 07/12."""
L = 'o.guardioesdolegado.com.br/sem-ga'      # grupos antigos (Elaine); no Prof. Marcio vira sem-gm e tom de aviso
LA = 'o.guardioesdolegado.com.br/sem-ap'     # API (botão Ver detalhes / fallback)
LE = 'o.guardioesdolegado.com.br/sem-em'     # e-mail
# critérios (hipótese, a partir do GA1 de 01/12: 9 inscritos em 161 grupos)
CRIT = {
 'grupo': 'Bom: 10 ou mais inscritos pelo link da peça em 2 h (o GA1 trouxe 9). Fraco: menos de 5.',
 'api': 'Bom: 2% ou mais dos entregues se inscrevem em 2 h. Fraco: menos de 0,5%.',
 'email': 'Bom: 0,5% ou mais de clique. Fraco: menos de 0,2% (a média da casa em setembro foi 0,3%).',
}
E = {1: 'Reencontro', 2: 'Convite com motivo', 3: 'Confirmação', 4: 'Meteórico'}
P = []
def g(**k): k['canal'] = 'grupo'; P.append(k)
def a(**k): k['canal'] = 'api'; P.append(k)
def e(**k): k['canal'] = 'email'; P.append(k)

# ---------------- QUA 02 ----------------
g(c='G01', d='02/12', s='quarta', h='11h00', et=1, st='enviada', tema='Live 3 hoje (GA2)', fmt='GIF', arte=dict(t='gif-banco'),
  obj='Trazer para a live 3 de hoje quem está no grupo e não se inscreveu.',
  txt=f'*"Sinto muito, senhora. A conta está bloqueada."*\n\nHoje, às 19h30, tem a última live gratuita antes do Seminário. Quem se inscreve recebe o acesso:\n👉 {L}',
  bom='Repetir a cena da conta bloqueada no e-mail de sábado (E07) e no dia 07 às 14h.', ruim='Trocar o ângulo para a pergunta direta na 19h30 (G02).',
  fon='Já enviada às 11h com a legenda longa da régua. Aqui, a versão curta que fica de modelo.')
g(c='G02', d='02/12', s='quarta', h='19h30', et=1, st='agendada', tema='Live 3 começou (GA2B)', fmt='GIF', arte={'t': 'aovivo', 'f': 'elaine_sala_blazer_azul', 'dia': 'Quarta-feira, 2 de dezembro', 'a': 'Já fiz testamento, doação ou seguro de vida:', 'b': 'estou livre do inventário?'},
  obj='Levar para a live 3 quem acha que já resolveu tudo.',
  txt=f'*Começou agora: já fiz testamento, doação ou seguro de vida. Estou livre do inventário?*\n👉 {L}\n\nSe você acha que já resolveu tudo, fique até o fim. Esta live é para você.',
  bom='A objeção "já fiz testamento" vira o centro do sábado (G10 e E06).', ruim='Manter o sábado, mas com a conta do inventário em vez da objeção.',
  fon='Live 3 (02/12): a live é ao vivo de verdade. Legenda agendada a encurtar.')
e(c='E01', d='02/12', s='quarta', h='16h00', et=1, tema='Reengajamento', foto='elaine_estudio_sorriso_1',
  ass='Você já esteve aqui antes', pre='E eu sei o que costuma acontecer depois.', hd='Desta vez você sai com o número no papel.',
  txt='Olá, %FIRSTNAME%,\n\nEu sei que você já participou de um dos encontros da Dra. Elaine. Muita gente sai de lá decidida a organizar tudo, e aí a vida atropela. Se foi assim com você, está tudo bem: o que costuma faltar é o passo a passo, não vontade.\n\nPor isso, no novo Seminário de Estruturação Patrimonial da Família, eu vou fazer diferente. Na primeira noite, segunda, 07/12, às 19h30, você sai com o custo do inventário da sua família anotado no papel. Com esse número na mão, fica claro o que fazer.\n\nSão três noites, 07, 08 e 09 de dezembro, gratuitas, no YouTube.',
  bt='QUERO PARTICIPAR', obj='Reabrir a conversa com quem já veio e sumiu: tirar a culpa e dar um motivo novo.',
  bom='O tom "eu sei que você já veio" segue nos e-mails de quinta.', ruim='Na quinta, abrir com a história (E02) e deixar o reencontro de lado.',
  fon='Érico: e-mail de reengajamento ("eu sei que você já se cadastrou…"). CPL 1: o custo do inventário anotado no papel.')

# ---------------- QUI 03 ----------------
g(c='G03', d='03/12', s='quinta', h='09h00', et=2, tema='Enquete de inscrição', fmt='Enquete', arte=dict(t='enquete', q='Segunda, 07/12, às 19h30, começa o Seminário de Estruturação Patrimonial da Família, gratuito. Quer que eu te mande o acesso?', o=['Sim, quero o acesso', 'Agora não']),
  obj='Fazer o grupo antigo responder (só os administradores escrevem) e inscrever quem vota "Sim".',
  txt='(enquete nativa do WhatsApp, sem legenda)',
  bom='50 votos "Sim" ou mais: a enquete volta no domingo (G13) e os votantes recebem o acesso.', ruim='Menos de 20 votos: no domingo, pergunta direta com link no lugar da enquete.',
  fon='Ladeira: compromisso e coerência (um "sim" pequeno). Quem vota "Sim" é inscrito pelo n8n [a montar]; enquanto isso, recebe o link na mensagem seguinte.')
g(c='G04', d='03/12', s='quinta', h='11h00', et=2, st='agendada', tema='A promessa da casa (GA3)', fmt='Foto', arte=dict(t='foto', f='elaine_sala_blazer_azul', fr='"Essa casa vai ser sua."', g='Os irmãos nunca tinham ouvido falar.'),
  obj='Abrir a oportunidade: quem decide para onde vai o que é seu é a lei.',
  txt=f'*"Essa casa vai ser sua, você é que cuida de mim."*\n\nA dona Neusa prometeu a casa à filha caçula. Os irmãos nunca souberam. Na segunda, 07/12, às 19h30, eu conto o fim dessa história:\n👉 {L}',
  bom='Histórias de família seguem como o ângulo principal: o e-mail E02 conta a versão inteira.', ruim='Trocar história por número: a conta do caso Rafael (G07) sobe para as 11h de sexta.',
  fon='Vídeo 3 (03/12): dona Neusa, nome inventado, história comum. Legenda agendada a encurtar.')
g(c='G05', d='03/12', s='quinta', h='19h00', et=2, tema='Faltam 4', fmt='Foto', arte=dict(t='foto', f='elaine_estudio_sorriso_1', fr='Faltam 4 dias.', g='Segunda, 07/12, às 19h30.'),
  obj='Marcar a data na cabeça de quem viu as mensagens do dia.',
  txt=f'*Faltam 4 dias.*\n\nSegunda, 07/12, às 19h30, começa o Seminário de Estruturação Patrimonial da Família. Três noites, gratuitas, no YouTube:\n👉 {L}\n\nNa primeira noite você sai com o custo do inventário da sua família anotado no papel.',
  bom='Os "faltam N" seguem às 19h com a mesma arte.', ruim='Às 19h de sexta, uma pergunta no lugar da contagem.',
  fon='CPL 1: o número anotado no papel.')
a(c='A01', d='03/12', s='quinta', h='11h00', et=2, tema='Convite · quentes', seg='Quem já assistiu a um seminário da Dra. Elaine',
  txt='Olá, {{1}}.\n\nAviso sobre a sua participação em seminários anteriores da Dra. Elaine Montenegro: o novo Seminário de Estruturação Patrimonial da Família acontece em 07, 08 e 09/12, às 19h30, gratuito, no YouTube.\n\nPara receber o acesso, toque em Quero participar.',
  bts=['Quero participar', 'Ver detalhes'], ses=dict(arte=dict(t='gif-conta'), txt=f'Na primeira noite, segunda, 07/12, às 19h30, você sai com o custo do inventário da sua família anotado no papel.\n\nSão três noites, gratuitas, no YouTube. Para garantir a sua vaga:\n👉 {LA}'),
  obj='Inscrever em 1 toque quem já conhece a Dra. Elaine.',
  bom='O mesmo modelo vai para o segmento seguinte na sexta (A02).', ruim='Na sexta, a 1ª linha passa a ser uma pergunta e o botão "Ver detalhes" vai primeiro.',
  fon='Utilidade: "aviso sobre a sua participação", só texto, sem imagem. "Quero participar" inscreve direto pelo n8n [a montar]; "Ver detalhes" abre a conversa e manda a arte de graça na janela de 24 h.')
e(c='E02', d='03/12', s='quinta', h='08h00', et=2, tema='A casa que foi vendida', foto='elaine_sala_blazer_azul',
  ass='"Essa casa vai ser sua"', pre='A promessa que os irmãos nunca ouviram.', hd='A lei não sabe o que você prometeu.',
  txt='Olá, %FIRSTNAME%,\n\nA dona Neusa dizia para a filha caçula: "Essa casa vai ser sua, você é que cuida de mim."\n\nQuando ela faleceu, a caçula contou da promessa. Os irmãos nunca tinham ouvido falar. "Você está inventando." A casa foi dividida em quatro, porque é isso que a lei manda. A caçula não tinha dinheiro para comprar a parte dos irmãos, e a casa onde a família passava o Natal foi vendida.\n\nO nome é inventado. A história é comum. Na segunda, 07/12, às 19h30, eu mostro como evitar que isso aconteça na sua família.',
  bt='QUERO PARTICIPAR', obj='Abrir a oportunidade pela história, que no grupo não cabe inteira.',
  bom='A história segue como formato do e-mail das 8h.', ruim='O e-mail das 8h de sexta abre com o número (caso Rafael).',
  fon='Vídeo 3 (03/12): dona Neusa. Ladeira: e-mail para a mensagem longa.')
e(c='E03', d='03/12', s='quinta', h='19h00', et=2, tema='Faltam 4 e uma pergunta', foto='elaine_estudio_sorriso_1',
  ass='Faltam 4 dias (e uma pergunta)', pre='Se você faltasse hoje, para quem iria a sua casa?', hd='Para quem iria a sua casa?',
  txt='Olá, %FIRSTNAME%,\n\nNa primeira live desta temporada eu fiz uma pergunta que muita gente não conseguiu responder: se você faltasse hoje à noite, para quem iria a sua casa?\n\nQuase todo mundo responde rápido: "para os meus filhos". Mas quem decide não é você. É a lei. E a lei não sabe que você prometeu a casa da praia para a sua filha, nem que um dos filhos cuida de você todo dia.\n\nFaltam 4 dias para o Seminário. Segunda, 07/12, às 19h30.',
  bt='QUERO PARTICIPAR', obj='Fazer a pessoa responder a pergunta por dentro e querer a resposta certa.',
  bom='A pergunta volta no grupo de sábado às 19h (G11).', ruim='Sábado à noite fica só a contagem.',
  fon='Live 1 (25/11): a pergunta da casa.')

# ---------------- SEX 04 ----------------
g(c='G06', d='04/12', s='sexta', h='11h00', et=2, st='agendada', tema='O imposto do filho (GA4)', fmt='GIF', arte=dict(t='gif-imposto'),
  obj='Ampliar: a conta do inventário não chega para você, chega para o seu filho.',
  txt=f'*Quanto o seu filho vai pagar de imposto para receber o que você deixar?*\n\nQuase ninguém sabe. Faltam 3 dias para o Seminário:\n👉 {L}\n\nEssa conta não chega para você. Chega para ele.',
  bom='O número vira o ângulo do dia 07 às 14h.', ruim='Às 15h, a história (caso Rafael) no lugar do número puro.',
  fon='Live 2 (30/11): o imposto antes da partilha. Legenda agendada a encurtar.')
g(c='G07', d='04/12', s='sexta', h='15h00', et=2, tema='O caso Rafael', fmt='Foto', arte=dict(t='foto', f='elaine_escritorio_escuro', fr='"De onde ele ia tirar R$ 220 mil?"', g='Filho único. Perdeu 44% do que os pais construíram.'),
  obj='Ampliar com conta concreta: até sem briga a família perde.',
  txt=f'*Filho único. Sem briga. E mesmo assim perdeu 44% do que os pais construíram.*\n\nNa segunda, 07/12, às 19h30, eu mostro a conta inteira do caso Rafael:\n👉 {L}\n\nO problema não era o imposto. Era não ter de onde tirar o dinheiro.',
  bom='O caso Rafael volta no e-mail de segunda ao meio-dia (E11).', ruim='Segunda, às 14h, usar a conta bloqueada no lugar.',
  fon='CPL 1 (roteiro em revisão): apartamento de R$ 1,5 milhão, R$ 220 mil de custos, venda às pressas, 44%. [Confirmar com a Elaine antes de usar o número.]')
g(c='G08', d='04/12', s='sexta', h='19h00', et=2, tema='Faltam 3', fmt='Arte laranja', arte=dict(t='laranja', f='elaine_estudio_sorriso_1'),
  obj='Data e hora fixadas. Pedir para salvar.',
  txt=f'*Faltam 3 dias. Já anotou na agenda?*\n\nSegunda, terça e quarta, às 19h30. Gratuito, no YouTube:\n👉 {L}',
  bom='Mesma arte no sábado às 19h.', ruim='No sábado às 19h, a pergunta (G11) no lugar.',
  fon='Datas da aba LIVES.')
a(c='A02', d='04/12', s='sexta', h='11h00', et=2, tema='Convite · não assistiram', seg='Quem se inscreveu num seminário anterior e não assistiu',
  txt='Olá, {{1}}.\n\nVocê se inscreveu num seminário anterior da Dra. Elaine Montenegro e não conseguiu assistir. Aviso que há uma nova edição: 07, 08 e 09/12, às 19h30, gratuita, no YouTube.\n\nPara receber o acesso, toque em Quero participar.',
  bts=['Quero participar', 'Ver detalhes'], ses=dict(arte=dict(t='gif-imposto'), txt=f'Quanto o seu filho vai pagar de imposto para receber o que você deixar? Quase ninguém sabe.\n\nNa segunda, 07/12, às 19h30, eu mostro essa conta e como evitar o inventário:\n👉 {LA}'),
  obj='Dar uma segunda chance a quem quis vir e não conseguiu.',
  bom='O mesmo modelo vai para quem nunca se inscreveu no sábado (A03).', ruim='No sábado, o convite abre com a data e a hora e fica mais curto.',
  fon='Utilidade: aviso de nova edição para quem se inscreveu antes.')
e(c='E04', d='04/12', s='sexta', h='08h00', et=2, tema='O caso Rafael', foto='elaine_escritorio_escuro',
  ass='Filho único, sem briga, e perdeu 44%', pre='A conta que ninguém faz antes.', hd='De onde ele ia tirar R$ 220 mil?',
  txt='Olá, %FIRSTNAME%,\n\nO Rafael era filho único. Não teve briga, não teve irmão discordando. Os pais deixaram um apartamento comprado há 20 anos, que hoje vale R$ 1,5 milhão.\n\nPara receber, ele precisava pagar antes: imposto, honorários, cartório e registro. Cerca de R$ 220 mil. Ele era estudante, sem renda e sem crédito. Vendeu o apartamento com pressa, por menos do que valia. No fim, perdeu 44% do que os pais construíram.\n\nNa segunda, 07/12, às 19h30, eu mostro essa conta com calma, e como fazer a da sua família.',
  bt='QUERO PARTICIPAR', obj='Ampliar o problema com número real: a emoção decide, a conta justifica.',
  bom='O número volta na segunda ao meio-dia (E11).', ruim='Segunda ao meio-dia, a conta bloqueada no lugar.',
  fon='CPL 1 (roteiro em revisão). [Números a confirmar com a Elaine.]')
e(c='E05', d='04/12', s='sexta', h='19h00', et=2, tema='Faltam 3 · o imposto do filho', foto='elaine_sala_blazer_azul',
  ass='Quem paga essa conta é o seu filho', pre='Faltam 3 dias para o Seminário.', hd='Quanto o seu filho vai pagar?',
  txt='Olá, %FIRSTNAME%,\n\nQuanto o seu filho vai pagar de imposto para receber o que você deixar? Quase ninguém sabe.\n\nEssa conta não chega para você. Chega para ele. O dinheiro fica bloqueado no inventário, o imóvel não pode ser vendido e o imposto tem que ser pago antes. Tem filho que faz empréstimo para conseguir receber a herança do próprio pai.\n\nFaltam 3 dias. Segunda, 07/12, às 19h30.',
  bt='QUERO PARTICIPAR', obj='Fechar o dia com a contagem e o problema do filho.',
  bom='A contagem segue às 19h.', ruim='No sábado às 19h, a cena do banco (E07) no lugar.',
  fon='Live 2 (30/11) e vídeo 2.')

# ---------------- SÁB 05 ----------------
g(c='G09', d='05/12', s='sábado', h='10h00', et=2, st='agendada', tema='O número no papel (GA5)', fmt='GIF', arte=dict(t='gif-conta'),
  obj='Prometer o que a pessoa leva da 1ª noite: o custo do inventário da família.',
  txt=f'*Você sabe quanto vai custar o inventário da sua família?*\n\nNa segunda, 07/12, às 19h30, você sai com esse número anotado no papel. Garanta a sua vaga:\n👉 {L}',
  bom='É a promessa do "é hoje" de segunda (G15).', ruim='Segunda às 8h, abrir com a data e a hora.',
  fon='CPL 1: o número no papel. Legenda agendada a encurtar.')
g(c='G10', d='05/12', s='sábado', h='15h00', et=2, tema='"Eu já fiz testamento"', fmt='Foto', arte=dict(t='foto', f='elaine_sala_blazer_azul', fr='"Eu já fiz testamento."', g='A família passa pelo inventário do mesmo jeito.'),
  obj='Quebrar a objeção de quem acha que já resolveu.',
  txt=f'*"Doutora, eu já fiz testamento."*\n\nÓtimo. Mas o testamento é cumprido dentro do inventário: a família passa por ele do mesmo jeito. Na segunda, 07/12, eu mostro o que fazer:\n👉 {L}',
  bom='A objeção abre o e-mail de domingo à noite (E09).', ruim='Domingo, só a confirmação, sem objeção.',
  fon='Live 3 (02/12) e CPL 1: "O testamento é cumprido dentro do inventário." Ladeira: lógica dedutiva.')
g(c='G11', d='05/12', s='sábado', h='19h00', et=2, tema='Faltam 2 · a pergunta', fmt='Foto', arte=dict(t='foto', f='elaine_estudio_sorriso_1', fr='Faltam 2 dias.', g='Alguém na sua família sabe o que fazer?'),
  obj='Fazer a pessoa pensar na família hoje à noite, com a data fixada.',
  txt=f'*Faltam 2 dias.*\n\nUma pergunta: na sua família, alguém sabe hoje o que fazer se você faltar amanhã?\n👉 {L}\n\nSegunda, 07/12, às 19h30. Gratuito.',
  bom='A pergunta volta no e-mail de domingo de manhã.', ruim='Domingo cedo, o evento do WhatsApp vem antes.',
  fon='Live 1: a pergunta da casa.')
a(c='A03', d='05/12', s='sábado', h='10h00', et=2, tema='Convite · nunca inscritos', seg='MQL que nunca se inscreveu num seminário',
  txt='Olá, {{1}}.\n\nAviso: o Seminário de Estruturação Patrimonial da Família, da Dra. Elaine Montenegro, acontece em 07, 08 e 09/12, às 19h30, gratuito, no YouTube.\n\nPara receber o acesso, toque em Quero participar.',
  bts=['Quero participar', 'Ver detalhes'], ses=dict(arte=dict(t='foto', f='elaine_sala_blazer_azul', fr='"Essa casa vai ser sua."', g='Os irmãos nunca tinham ouvido falar.'), txt=f'A lei decide para onde vai o que é seu. E a lei não sabe o que você prometeu para cada filho.\n\nNa segunda, 07/12, às 19h30, eu mostro como deixar tudo organizado:\n👉 {LA}'),
  obj='Chegar à parte mais fria da base com o aviso mais simples.',
  bom='Domingo, o "amanhã" vai para os três segmentos.', ruim='Domingo, o "amanhã" vai só para os quentes e para quem tocou em algum botão (economia).',
  fon='Utilidade: aviso simples, sem história.')
e(c='E06', d='05/12', s='sábado', h='09h00', et=2, tema='As objeções', foto='elaine_sala_blazer_azul',
  ass='"Doutora, eu já fiz testamento"', pre='E outras 3 frases que eu ouço toda semana.', hd='Já fiz testamento. Resolvi?',
  txt='Olá, %FIRSTNAME%,\n\nToda semana eu ouço as mesmas frases:\n\n"Eu fiz um testamento." O testamento é cumprido dentro do inventário. A família passa por ele do mesmo jeito.\n\n"Já passei o apartamento para os meninos." Depende de como foi feito, e muita gente descobre o problema só depois.\n\n"Meu seguro cobre tudo." O seguro ajuda, mas não tira a família do inventário sozinho.\n\n"Não tenho tanto patrimônio." Um apartamento já basta para a família passar por tudo isso.\n\nNa segunda, 07/12, às 19h30, eu explico cada uma.',
  bt='QUERO PARTICIPAR', obj='Quebrar as objeções reais, uma linha cada.',
  bom='A objeção mais clicada vira o assunto do e-mail de domingo à noite.', ruim='Domingo, só a confirmação.',
  fon='Live 3 (02/12): "Já fiz testamento", "passei o apartamento", "meu seguro", "não tenho tanto". Ladeira: quebra de objeção por lógica.')
e(c='E07', d='05/12', s='sábado', h='19h00', et=2, tema='Faltam 2 · a conta bloqueada', foto='elaine_escritorio_escuro',
  ass='A conta está bloqueada', pre='O que acontece no banco na segunda-feira.', hd='"Sinto muito, senhora."',
  txt='Olá, %FIRSTNAME%,\n\nO pai faleceu na sexta. Na segunda, a mãe foi ao banco pagar as contas do mês, e a conta onde caía a aposentadoria estava travada. "Como eu pago o condomínio? E o meu remédio?"\n\nIsso acontece porque, quando alguém falta, o dinheiro entra no inventário. E o inventário tem prazo, custo e fila.\n\nFaltam 2 dias para o Seminário. Segunda, 07/12, às 19h30.',
  bt='QUERO PARTICIPAR', obj='Fechar o sábado com a cena mais concreta da semana.',
  bom='A cena do banco volta no grupo de segunda às 14h.', ruim='Segunda às 14h, o ângulo vencedor da semana no lugar.',
  fon='Vídeo 1 (26/11): a mãe no banco.')

# ---------------- DOM 06 ----------------
g(c='G12', d='06/12', s='domingo', h='10h00', et=3, tema='Evento do WhatsApp', fmt='Evento', arte=dict(t='evento-wa', n='Seminário de Estruturação Patrimonial da Família · 1ª noite', q='Segunda, 7 de dezembro · 19:30', ds=f'Gratuito, no YouTube. Inscrição: {L}. Separe papel e caneta e chame quem decide com você.'),
  obj='Pedir o "eu vou": a pessoa marca presença com um toque e o WhatsApp lembra ela.',
  txt='(evento nativo do WhatsApp, com os botões de presença)',
  bom='Muitas presenças marcadas: o "falta 1 hora" de segunda cita o evento.', ruim='Pouca presença: a enquete das 15h vira a confirmação principal.',
  fon='Ladeira: a confirmação é a mensagem mais importante. SendFlow manda o evento nativo (eventMessage).')
g(c='G13', d='06/12', s='domingo', h='15h00', et=3, tema='Enquete de confirmação', fmt='Enquete', arte=dict(t='enquete', q='Amanhã, 19h30, começa o Seminário. Você vai assistir?', o=['Vou assistir', 'Vou chamar alguém da família', 'Ainda não me inscrevi']),
  obj='Compromisso público e uma porta para quem ainda não se inscreveu.',
  txt='(enquete nativa do WhatsApp, sem legenda)',
  bom='Quem votou "Ainda não me inscrevi" recebe o acesso.', ruim='Às 18h, a mensagem do "amanhã" leva o link logo na 1ª linha.',
  fon='Ladeira: confirmar presença e ler o silêncio.')
g(c='G14', d='06/12', s='domingo', h='18h00', et=3, st='agendada', tema='Amanhã: chame quem decide (GA6)', fmt='Foto', arte=dict(t='foto', f='elaine_estudio_sorriso_1', fr='Amanhã, 19h30.', g='Chame quem decide com você.'),
  obj='Fazer a família assistir junto.',
  txt=f'*Amanhã começa. E eu quero que você assista acompanhado.*\n\nChame quem decide com você: marido, esposa, filhos. Segunda, às 19h30, gratuito:\n👉 {L}',
  bom='O "chame quem decide" segue no "falta pouco" de segunda.', ruim='Segunda às 17h, só data, hora e link.',
  fon='Combinados do CPL 1. Legenda agendada a encurtar.')
a(c='A04', d='06/12', s='domingo', h='18h00', et=3, tema='Amanhã · todos', seg='Todos os segmentos que ainda não se inscreveram',
  txt='Olá, {{1}}.\n\nLembrete: amanhã, segunda, 07/12, às 19h30, começa o Seminário de Estruturação Patrimonial da Família, gratuito.\n\nSe quiser receber o acesso, toque em Quero participar.',
  bts=['Quero participar', 'Ver detalhes'], ses=dict(arte=dict(t='gif-amanha', f='elaine_estudio_sorriso_1'), txt=f'Amanhã, às 19h30. Separe papel e caneta e chame quem decide com você.\n👉 {LA}'),
  obj='Último convite antes do dia, para toda a base que ainda não se inscreveu.',
  bom='Segunda, os 2 toques vão para todos.', ruim='Segunda, só o das 9h vai para todos; o das 18h30, só para quem tocou em algum botão.',
  fon='Utilidade: "lembrete". [Conferir a categoria na Meta.]')
e(c='E08', d='06/12', s='domingo', h='09h00', et=3, tema='Amanhã: chame quem decide', foto='elaine_estudio_sorriso_1',
  ass='Amanhã, 19h30: chame quem decide com você', pre='Papel, caneta e a família junto.', hd='Amanhã começa.',
  txt='Olá, %FIRSTNAME%,\n\nAmanhã, às 19h30, começa o Seminário. E eu tenho um pedido: assista acompanhado.\n\nOs pais não tocam no assunto para não preocupar os filhos. Os filhos não tocam para não parecer interesseiros. E cada um imagina uma coisa diferente.\n\nEssas três noites são o jeito mais leve de começar essa conversa em casa. Assista pela TV ou pelo computador, com papel e caneta.',
  bt='QUERO PARTICIPAR', obj='Transformar o assistir em programa de família.',
  bom='O "chame quem decide" vai também no "falta pouco" de segunda.', ruim='Segunda, só data, hora e link.',
  fon='Vídeo 3 e combinados do CPL 1.')
e(c='E09', d='06/12', s='domingo', h='19h00', et=3, tema='Posso contar com você?', foto='elaine_sala_blazer_azul',
  ass='Posso contar com você amanhã?', pre='Eu preparei esta noite pensando em você.', hd='Posso contar com você?',
  txt='Olá, %FIRSTNAME%,\n\nAmanhã, às 19h30, é a primeira noite do Seminário. Eu preparei cada exemplo pensando em quem tem família e quer deixar tudo resolvido.\n\nSe você vem, garanta o seu acesso agora, para receber o link na hora.\n\nSe não puder, tudo bem. Mas não deixe para depois a conversa com a sua família.',
  bt='SIM, EU VOU', obj='Pedir o compromisso: quem confirma aparece.',
  bom='O "sim, eu vou" vira o botão de segunda às 7h.', ruim='Segunda às 7h, o botão volta a ser "quero participar".',
  fon='Ladeira: mensagem de confirmação ("preparei esta aula para você; se não puder, me avise").')

# ---------------- SEG 07 (meteórico) ----------------
g(c='G15', d='07/12', s='segunda', h='08h00', et=4, tema='É hoje', fmt='GIF', arte=dict(t='cartaz', f='elaine_sala_blazer_azul', n='1ª NOITE', cd='2026-12-07T19:30:00-03:00'),
  obj='Abrir o dia com data, hora e a promessa da noite.',
  txt=f'*É hoje, às 19h30.*\n\nA primeira noite do Seminário: você sai com o custo do inventário da sua família anotado no papel. A inscrição fica aberta até começar:\n👉 {L}',
  bom='Mantém a sequência.', ruim='Às 11h, a pergunta "será que a sua família precisa?" sobe para a 1ª linha.',
  fon='Meteórico da casa (ATM do Prof. Marcio: 439 inscritos). Érico: abrir com data e hora.')
g(c='G16', d='07/12', s='segunda', h='11h00', et=4, st='agendada', tema='Hoje: será que a sua família precisa? (GA7)', fmt='GIF', arte=dict(t='evento', f='elaine_estudio_sorriso_1', cd='2026-12-07T19:30:00-03:00'),
  obj='O tema da 1ª noite como pergunta.',
  txt=f'*Hoje, às 19h30: será que a sua família precisa de estruturação patrimonial?*\n👉 {L}\n\nSepare papel e caneta e chame quem decide com você.',
  bom='Segue a sequência.', ruim='Às 14h, o ângulo vencedor da semana.',
  fon='CPL 1: título da noite. Legenda agendada a encurtar.')
g(c='G17', d='07/12', s='segunda', h='14h00', et=4, tema='O ângulo vencedor', fmt='GIF', arte=dict(t='gif-banco'),
  obj='Repetir o ângulo que mais trouxe inscritos na semana. O padrão é a conta bloqueada.',
  txt=f'*Hoje, às 19h30, eu explico por que a conta do banco trava quando alguém falta.*\n👉 {L}\n\nE o que fazer para a sua família não passar por isso.',
  bom='—', ruim='—',
  fon='Escolhido no domingo à noite pelo placar das peças (links por peça).')
g(c='G18', d='07/12', s='segunda', h='17h00', et=4, tema='Falta pouco', fmt='Foto', arte=dict(t='foto', f='elaine_estudio_sorriso_1', fr='Hoje, 19h30.', g='Papel, caneta e quem decide com você.'),
  obj='Preparar quem vem: quem se prepara aparece.',
  txt=f'*Faltam 2 horas e meia.*\n\nPapel, caneta e a TV ou o computador ligados. Chame quem decide com você:\n👉 {L}',
  bom='—', ruim='—', fon='Combinados do CPL 1.')
g(c='G19', d='07/12', s='segunda', h='18h30', et=4, tema='Falta 1 hora', fmt='Foto', arte=dict(t='foto', f='elaine_escritorio_escuro', fr='Falta 1 hora.', g='Ainda dá tempo de se inscrever.'),
  obj='Última chamada antes de começar, com urgência real.',
  txt=f'*Falta 1 hora.*\n\nAinda dá tempo de se inscrever e receber o acesso:\n👉 {L}',
  bom='—', ruim='—', fon='Meteórico: o toque forte fica perto do início.')
g(c='G20', d='07/12', s='segunda', h='19h30', et=4, st='agendada', tema='Começou (GA7B)', fmt='Foto', arte=dict(t='foto', f='elaine_sala_blazer_azul', fr='Começou.', g='1ª noite do Seminário.'),
  obj='Levar para a noite quem decidiu na última hora.',
  txt=f'*Começou: a 1ª noite do Seminário.*\n\nSerá que a sua família precisa de estruturação patrimonial? Entre agora:\n👉 {L}',
  bom='—', ruim='—', fon='Estreia gravada: nada de "ao vivo". A arte "ao vivo no YouTube" agendada para 07/12 sai daqui e entra esta.')
a(c='A05', d='07/12', s='segunda', h='09h00', et=4, tema='É hoje', seg='Todos que ainda não se inscreveram',
  txt='Olá, {{1}}.\n\nAviso: hoje, às 19h30, é a primeira noite do Seminário de Estruturação Patrimonial da Família, gratuito. A inscrição fica aberta até o início.\n\nPara receber o acesso, toque em Quero participar.',
  bts=['Quero participar', 'Ver detalhes'], ses=dict(arte=dict(t='cartaz', f='elaine_sala_blazer_azul', n='1ª NOITE', cd='2026-12-07T19:30:00-03:00'), txt=f'Hoje, às 19h30. Você sai com o custo do inventário da sua família anotado no papel.\n👉 {LA}'),
  obj='O toque principal do dia na base inteira.', bom='—', ruim='—', fon='Utilidade: "aviso". Meteórico.')
a(c='A06', d='07/12', s='segunda', h='18h30', et=4, tema='Falta 1 hora', seg='Todos que ainda não se inscreveram',
  txt='Olá, {{1}}.\n\nFalta 1 hora para a primeira noite do Seminário de Estruturação Patrimonial da Família (19h30).\n\nPara receber o acesso agora, toque em Quero participar.',
  bts=['Quero participar'], ses=None,
  obj='O último toque antes de começar.', bom='—', ruim='—', fon='Pode virar Marketing: se a Meta reclassificar, refaço em Utilidade antes de enviar.')
e(c='E10', d='07/12', s='segunda', h='07h00', et=4, tema='É hoje', foto='elaine_sala_blazer_azul',
  ass='É hoje, às 19h30', pre='Você sai com o número da sua família no papel.', hd='É hoje.',
  txt='Olá, %FIRSTNAME%,\n\nHoje, às 19h30, é a primeira noite do Seminário de Estruturação Patrimonial da Família.\n\nVocê vai sair com o custo do inventário da sua família anotado no papel. Separe papel e caneta e chame quem decide com você.',
  bt='QUERO PARTICIPAR', obj='Abrir o dia na caixa de entrada.', bom='—', ruim='—', fon='Meteórico.')
e(c='E11', d='07/12', s='segunda', h='12h00', et=4, tema='O ângulo vencedor', foto='elaine_escritorio_escuro',
  ass='Hoje à noite: a conta que ninguém faz antes', pre='Filho único, sem briga, e perdeu 44%.', hd='Hoje, 19h30.',
  txt='Olá, %FIRSTNAME%,\n\nLembra do Rafael? Filho único, sem briga, e mesmo assim perdeu 44% do que os pais construíram.\n\nHoje, às 19h30, eu faço essa conta com você, para a sua família. A inscrição fica aberta até começar.',
  bt='QUERO PARTICIPAR', obj='Repetir o ângulo que mais trouxe clique na semana (o padrão é o caso Rafael).', bom='—', ruim='—', fon='Escolhido pelo placar dos e-mails da semana.')
e(c='E12', d='07/12', s='segunda', h='17h00', et=4, tema='Falta pouco', foto='elaine_estudio_sorriso_1',
  ass='Faltam 2 horas e meia: separe papel e caneta', pre='E chame quem decide com você.', hd='Falta pouco.',
  txt='Olá, %FIRSTNAME%,\n\nÀs 19h30 começa a primeira noite. Deixe à mão papel e caneta, ligue a TV ou o computador e chame quem decide com você.\n\nSe ainda não garantiu o seu acesso, é por aqui.',
  bt='QUERO PARTICIPAR', obj='Preparar quem vem e capturar quem decidiu tarde.', bom='—', ruim='—', fon='Combinados do CPL 1.')
e(c='E13', d='07/12', s='segunda', h='19h30', et=4, tema='Começou', foto='elaine_sala_blazer_azul',
  ass='Começou: entre agora', pre='A primeira noite do Seminário já está no ar.', hd='Começou.',
  txt='Olá, %FIRSTNAME%,\n\nA primeira noite do Seminário começou agora.\n\nSerá que a sua família precisa de estruturação patrimonial? Entre e descubra.',
  bt='ENTRAR AGORA', obj='Última chamada.', bom='—', ruim='—', fon='Estreia gravada: "no ar", nunca "ao vivo".')
for p in P: p.setdefault('st', 'nova')
# estratégia de cada dia (cabeçalho do bloco do dia)
DIA = {
 '02/12': 'Reencontro. Voltar a ser lido por quem já veio a um seminário: tirar a culpa de quem não organizou nada e dar um motivo novo (o número da família no papel). O grupo leva para a live 3 de hoje; o e-mail reabre a conversa. A API começa amanhã, quando a base estiver pronta.',
 '03/12': 'Abrir a oportunidade: quem decide para onde vai o que é seu é a lei, não você. De manhã, a enquete faz o grupo responder e já inscreve quem vota "Sim". O e-mail conta a história da casa vendida. A API faz o 1º convite, para os quentes.',
 '04/12': 'Ampliar com números: o imposto do filho e o caso Rafael, que perdeu 44% sem briga nenhuma. O e-mail conta o caso inteiro; o grupo mostra a conta em uma imagem. A API convida quem se inscreveu antes e não veio.',
 '05/12': 'Quebrar a objeção de quem acha que já resolveu ("já fiz testamento", "meu seguro cobre"). O e-mail responde as 4 frases mais ouvidas; o grupo traz a principal e a pergunta da noite. A API convida quem nunca se inscreveu.',
 '06/12': 'Confirmar: a mensagem mais importante, segundo o Ladeira. Pedir o "eu vou" com o evento do WhatsApp e a enquete no grupo, o "amanhã" para toda a base na API e o "posso contar com você?" no e-mail.',
 '07/12': 'Meteórico: o dia mais importante. Os três canais se revezam, do "é hoje" às 7h ao "começou" às 19h30, e o ângulo vencedor da semana volta às 12h–14h.',
}

# 02/12 (Marcos): API começa hoje e é UM template só, com imagem ou GIF no cabeçalho, botão de link e "Não quero participar".
# A cada envio muda só a arte do cabeçalho, a frase {{2}} e o sufixo do link (placar por envio).
TPL = dict(nome='sem07_convite_u1', corpo='Olá, {{1}}.\n\n{{2}}\n\nSeminário de Estruturação Patrimonial da Família · 07, 08 e 09/12, às 19h30 · gratuito, no YouTube.',
           bts=['Quero participar', 'Não quero participar'])
P[:] = [p for p in P if p['canal'] != 'api']
def api(c, d, s, h, et, tema, seg, arte, fmt, v2, link, obj, bom, ruim, fon):
    P.append(dict(canal='api', c=c, d=d, s=s, h=h, et=et, tema=tema, seg=seg, arte=arte, fmt=fmt, v2=v2, link=link,
                  txt=TPL['corpo'].replace('{{2}}', v2), bts=TPL['bts'], obj=obj, bom=bom, ruim=ruim, fon=fon, st='nova'))
api('A00', '02/12', 'quarta', '18h00', 1, 'Reencontro · quentes', 'Quem já assistiu a um seminário da Dra. Elaine', dict(t='evento', f='elaine_estudio_sorriso_1', cd='2026-12-07T19:30:00-03:00'), 'GIF',
    'Aviso para quem já participou de um evento da Dra. Elaine Montenegro: o novo Seminário começa na segunda, e desta vez você sai com o custo do inventário da sua família anotado no papel.', 'sem-ap0',
    'Reabrir a conversa com quem já conhece a Dra. Elaine, no mesmo dia do grupo e do e-mail.',
    'Amanhã, o mesmo template vai para quem se inscreveu antes e não veio (A01).', 'Amanhã, imagem parada no lugar do GIF e o tema da noite na frase {{2}}.',
    'Template único. Cabeçalho: arte do evento com contagem.')
api('A01', '03/12', 'quinta', '11h00', 2, 'A lei decide · não assistiram', 'Quem se inscreveu num seminário anterior e não assistiu', dict(t='foto', f='elaine_sala_blazer_azul', fr='"Essa casa vai ser sua."', g='Os irmãos nunca tinham ouvido falar.'), 'Imagem',
    'Aviso: a lei decide para onde vai o que é seu, e ela não sabe o que você prometeu para cada filho. É o tema da 1ª noite do Seminário, na segunda, 07/12.', 'sem-ap1',
    'Abrir a oportunidade para quem quis vir antes e não conseguiu.',
    'Sexta, o mesmo formato vai para quem nunca se inscreveu.', 'Sexta, a frase {{2}} passa a abrir com o número (o imposto do filho).',
    'Vídeo 3 (03/12): a dona Neusa.')
api('A02', '04/12', 'sexta', '11h00', 2, 'O imposto do filho · nunca inscritos', 'MQL que nunca se inscreveu num seminário', dict(t='gif-imposto'), 'GIF',
    'Aviso: quanto o seu filho vai pagar de imposto para receber o que você deixar? Essa conta é feita na 1ª noite do Seminário, na segunda, 07/12.', 'sem-ap2',
    'Chegar à parte mais fria da base com uma pergunta que ninguém sabe responder.',
    'Sábado, o template vai para todos que ainda não se inscreveram.', 'Sábado, só para os quentes e para quem clicou (economia).',
    'Live 2 (30/11): o imposto antes da partilha.')
api('A03', '05/12', 'sábado', '10h00', 2, '"Já fiz testamento" · todos', 'Todos que ainda não se inscreveram', dict(t='foto', f='elaine_sala_blazer_azul', fr='"Eu já fiz testamento."', g='A família passa pelo inventário do mesmo jeito.'), 'Imagem',
    'Aviso para quem já fez testamento: ele é cumprido dentro do inventário, e a família passa por ele do mesmo jeito. Isso é explicado no Seminário, a partir de segunda, 07/12.', 'sem-ap3',
    'Quebrar a objeção de quem acha que já resolveu.',
    'Domingo, o "amanhã" vai para todos.', 'Domingo, o "amanhã" vai só para quem clicou em algum envio.',
    'Live 3 e CPL 1: "o testamento é cumprido dentro do inventário".')
api('A04', '06/12', 'domingo', '18h00', 3, 'Amanhã · todos', 'Todos que ainda não se inscreveram', dict(t='gif-amanha', f='elaine_estudio_sorriso_1'), 'GIF',
    'Lembrete: o Seminário começa amanhã, segunda, às 19h30. Separe papel e caneta e chame quem decide com você.', 'sem-ap4',
    'Pedir o compromisso para o dia seguinte.',
    'Segunda, os 2 toques vão para todos.', 'Segunda, o das 18h30 vai só para quem clicou.',
    'Combinados do CPL 1.')
api('A05', '07/12', 'segunda', '09h00', 4, 'É hoje · todos', 'Todos que ainda não se inscreveram', dict(t='cartaz', f='elaine_sala_blazer_azul', n='1ª NOITE', cd='2026-12-07T19:30:00-03:00'), 'GIF',
    'Aviso: é hoje, às 19h30, a 1ª noite do Seminário. Você sai com o custo do inventário da sua família anotado no papel.', 'sem-ap5',
    'O toque principal do dia, na base inteira.', '—', '—', 'Meteórico.')
api('A06', '07/12', 'segunda', '18h30', 4, 'Falta 1 hora · todos', 'Todos que ainda não se inscreveram', dict(t='foto', f='elaine_escritorio_escuro', fr='Falta 1 hora.', g='Ainda dá tempo de se inscrever.'), 'Imagem',
    'Falta 1 hora para a 1ª noite do Seminário. Ainda dá tempo de garantir o acesso.', 'sem-ap6',
    'O último toque antes de começar.', '—', '—', 'Meteórico: o toque forte fica perto do início.')
DIA['02/12'] = 'Reencontro. Voltar a ser lido por quem já veio a um seminário: tirar a culpa de quem não organizou nada e dar um motivo novo (o número da família no papel). O grupo leva para a live 3 de hoje, o e-mail reabre a conversa e a API estreia o template único às 18h, para os quentes.'
DIA['03/12'] = DIA['03/12'].replace('A API faz o 1º convite, para os quentes.', 'A API vai para quem se inscreveu antes e não veio.')
DIA['04/12'] = DIA['04/12'].replace('A API convida quem se inscreveu antes e não veio.', 'A API chega a quem nunca se inscreveu.')
DIA['05/12'] = DIA['05/12'].replace('A API convida quem nunca se inscreveu.', 'A API vai para todos que ainda não se inscreveram.')
