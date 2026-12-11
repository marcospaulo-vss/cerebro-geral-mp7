"""tipo: script · atualizado: 2026-12-10
Dia 4 (10/12): nova oportunidade às 19h30. Pedido do Marcos Paulo (10/12 manhã): "hoje vai ter tipo um replay, mas não vai avisar que é replay.
Hoje vai ter uma nova oportunidade. Você que não assistiu ontem, assista hoje. Quem assistiu e teve dúvida, hoje é o dia de levar as dúvidas."
Todas com GIF, enquetes nos grupos; sem link, a copy diz que o link sai no próximo aviso. Horários no múltiplo de 3 anterior.
Fonte do horário: planilha MENSAGERIA, aba LIVES (TIRA-DÚVIDAS 10/12 19:30, "horário a confirmar"). Link: ainda não existe (LIVE4 = None).
Conteúdo: o da 3ª noite (roteiros/cpl-3-09-12.md: o nome da ferramenta e como a família começa). Sem preço nem pitch (só com ordem).
Nunca "replay", "reprise", "aula", "meu Seminário". Padrão da Ana (mensageria/revisao-ana.md)."""
LIVE4 = None  # link da transmissão de hoje: preencher quando sair (Switchy por peça)
GRUPO_LINK = 'https://sndflw.com/i/seminario-2026-12'
SEM = 'O link de acesso sai aqui no grupo no próximo aviso.'
def lk(chamada='👉 Ative o lembrete no YouTube:', sem=SEM):
    return f'{chamada} {LIVE4}' if LIVE4 else '🔗 ' + sem

# ID: (hora, texto, arte). Grupos atuais (seminario-2026-12, pelo 0541)
GRUPO = {
'G068': ('11:57', lambda: "*Hoje, às 19h30, tem uma nova oportunidade para você.*\n"
 "Se você não conseguiu assistir à última noite do Seminário, assista hoje. Eu te mostro o nome da ferramenta que protege o patrimônio da sua família de vez e por onde a sua família começa.\n\n"
 + lk() + "\n\n"
 "E se você assistiu ontem e ficou com alguma dúvida, hoje é o dia de trazer essa dúvida. Anote e leve para o chat.\n\n"
 "💬 À noite, ao entrar, escreva no chat VOLTEI (se assistiu ontem) ou NOVO (se chega hoje).",
 ('amanha', dict(f='elaine_estudio_sorriso_2', am='Hoje', hr='19:30', q='Uma nova oportunidade: <b>assista e traga a sua dúvida.</b>'))),
'G070': ('14:27', lambda: "*Ficou com alguma dúvida depois da noite de ontem? Hoje é o dia de perguntar.*\n"
 "Hoje, às 19h30, tem uma nova oportunidade no YouTube, e as suas dúvidas serão respondidas. Pode ser sobre patrimônio pequeno, imóvel em outro estado, testamento que já foi feito ou a família que ainda não sabe de nada.\n\n"
 + lk() + "\n\n"
 "Anote a sua dúvida agora, para não esquecer, e leve para o chat hoje à noite.\n\n"
 "💬 No chat, comece a sua pergunta com a palavra DÚVIDA.",
 ('texto', dict(cor='azul', linhas=['Ficou com dúvida?', 'Hoje é o dia', '<span class="o">de perguntar.</span>'], p='Hoje, <b>às 19h30.</b>', extra='CENT'))),
'G072': ('16:57', lambda: "*Alguém da sua família não conseguiu assistir à noite de ontem?*\n"
 "Hoje, às 19h30, tem uma nova oportunidade. Organizar o patrimônio é uma decisão da família, não de uma pessoa só, e quem decide com você precisa ver o que eu mostrei.\n\n"
 + lk() + "\n\n"
 "Encaminhe esta mensagem agora para o seu marido, a sua esposa ou os seus filhos, e combine de assistir junto.\n\n"
 "💬 À noite, se alguém estiver assistindo com você, escreva FAMÍLIA no chat.",
 ('foto', dict(f='elaine_estudio_sorriso_3', fr='Alguém da sua família', g='não conseguiu assistir?', cta='Encaminhe · <i>hoje, 19h30</i>'))),
'G073': ('18:27', lambda: "*Daqui a pouco, às 19h30, começa a nova oportunidade.*\n"
 "Se você não assistiu ontem, é hoje que você conhece o nome da ferramenta que protege o patrimônio da sua família de vez. Se você assistiu, traga a sua dúvida.\n\n"
 + lk() + "\n\n"
 "Assista pela TV ou computador, tenha papel e caneta por perto e esteja com quem decide com você do lado.\n\n"
 "💬 Quando entrar, escreva VOLTEI ou NOVO e a sua cidade.",
 ('foto', dict(f='elaine_escritorio_escuro', fr='Daqui a pouco:', g='a nova oportunidade.', cd=3780, cdr='Começa em', cta='Hoje, <i>19h30</i>'))),
'G074': ('18:57', lambda: "*A sala está aberta. Às 19h30, começa.*\n"
 "Hoje é a nova oportunidade para quem não assistiu à última noite e para quem quer trazer a sua dúvida.\n\n"
 + lk('👉 Entre e deixe a transmissão aberta:', 'O link de acesso sai aqui no grupo às 19h27, no próximo aviso.') + "\n\n"
 "Pegue papel e caneta e deixe ao seu lado. Se você tem uma dúvida, deixe ela anotada.\n\n"
 "💬 Já entrou? Escreva no chat VOLTEI ou NOVO e a sua cidade.",
 ('cartaz', dict(f='elaine_estudio_sorriso_1', hj='HOJE', nn='NOVA OPORTUNIDADE · A SALA ABRIU', cc='Traga a sua <i>dúvida.</i>', cd=1980, cdr='Começa em'))),
'G076': ('19:27', lambda: "*Começou. A nova oportunidade está no ar.*\n"
 "Se você não assistiu ontem, assista agora. Se você assistiu e ficou com alguma dúvida, escreva no chat.\n\n"
 + lk('👉 Entre agora no YouTube:', 'O link de acesso chega aqui no grupo em instantes.') + "\n\n"
 "Se você chegou hoje, fique tranquilo: eu começo pelo começo.\n\n"
 "💬 Ao entrar, escreva CHEGUEI no chat.",
 ('aovivo', dict(f='elaine_sala_blazer_azul', dia='Quinta-feira, 10 de dezembro', hr='19:30', a='Nova oportunidade:', b='assista e traga a sua dúvida.', cta='Entre agora · <i>no YouTube</i>'))),
'G077': ('19:57', lambda: "*Ainda dá tempo de entrar.*\n"
 "A transmissão de hoje continua no ar. É a sua chance de conhecer o nome da ferramenta que protege o patrimônio da sua família e de perguntar o que ficou de ontem.\n\n"
 + lk('👉 Entre agora no YouTube:', 'O link de acesso está na mensagem anterior, aqui no grupo.') + "\n\n"
 "Quem deixa para depois não economiza nada. Só passa a conta para os filhos.\n\n"
 "💬 Ao entrar, escreva CHEGUEI no chat.",
 ('texto', dict(cor='branco', linhas=['Ainda dá tempo.', 'Entre agora e', '<span class="se">traga a sua dúvida.</span>'], extra='CENT'))),
'G078': ('20:27', lambda: "*\"Meu patrimônio é pequeno. Serve para mim?\"*\n"
 "Essa é uma das dúvidas que mais chegam. Se você tem uma dúvida, esta é a hora de perguntar.\n\n"
 + lk('👉 Entre agora no YouTube:', 'O link de acesso está nas mensagens anteriores, aqui no grupo.') + "\n\n"
 "Escreva a sua pergunta no chat da transmissão, do jeito que ela vier.\n\n"
 "💬 Escreva a sua dúvida no chat.",
 ('foto', dict(f='elaine_estudio_sorriso_3', fr='"Meu patrimônio é pequeno.', g='Serve para mim?"', cta='Pergunte agora · <i>no chat</i>'))),
'G079': ('21:27', lambda: "*Obrigada por estar aqui hoje.*\n"
 "Quem não tinha assistido agora conhece o nome da ferramenta e sabe por onde a sua família começa. Quem trouxe a sua dúvida, eu espero que tenha saído com a resposta.\n\n"
 "O patrimônio espera. A vida não espera. Quem resolve pela sua família é você.",
 ('foto', dict(f='elaine_sala_blazer_azul', fr='Obrigada por', g='estar aqui hoje.', cta='O patrimônio espera. <i>A vida não.</i>'))),
}
# Enquetes: (hora, texto do GIF, arte, pergunta, opções)
ENQ = {
'G069': ('12:27', "*Você conseguiu assistir à última noite do Seminário, ontem?*\nMe conte aqui embaixo. Hoje, às 19h30, tem uma nova oportunidade para quem não conseguiu. 👇",
 ('texto', dict(cor='laranja', linhas=['Você assistiu', '<b>ontem?</b>'], p='Responda <b>aqui embaixo.</b>', extra='CENT')),
 'Você assistiu à noite de ontem?', ['Assisti inteira', 'Assisti uma parte', 'Não consegui assistir', 'Vou assistir hoje, às 19h30']),
'G071': ('15:57', "*Qual dúvida você quer trazer hoje à noite?*\nVote aqui embaixo. Às 19h30, na nova oportunidade, é a hora de perguntar. 👇",
 ('texto', dict(cor='azul', linhas=['Qual é a', '<span class="o">sua dúvida?</span>'], p='Vote <b>aqui embaixo.</b>', extra='CENT')),
 'Qual destas dúvidas é a sua?', ['Meu patrimônio é pequeno. Serve para mim?', 'Tenho imóvel em outro estado', 'Já fiz testamento ou doação', 'A minha família ainda não sabe de nada', 'Outra dúvida: vou levar ao chat']),
}
# Ações (SendFlow, grupos atuais, pelo 0541): não vão no teste
ACAO = {'G067': ('09:27', 'descricao', 'Dia 4 do Seminário de Estruturação Patrimonial da Família. Hoje, às 19h30, tem uma nova oportunidade no YouTube: quem não assistiu à última noite assiste hoje, e quem assistiu traz as suas dúvidas. O link de acesso sai aqui no grupo.'),
        'G075': ('19:18', 'nome', 'Seminário · estamos ao vivo')}
ANTIGOS = ('G068', 'G072', 'G076')  # espelho nos grupos antigos (0541/1223), só mensagem

# API (Infobip 1864, inscritos): PROPOSTA de templates novos em Utilidade (não submetidos). Botão: só a transmissão.
OI = 'Olá, {{1}}. Aqui é a Dra. Elaine Montenegro.\n\nAviso da sua inscrição: '
API = {
'A046': ('11:57', 'sem_07_2026_12_nova_hoje_u1', OI + 'hoje, às 19h30 (horário de Brasília), tem uma nova transmissão do Seminário de Estruturação Patrimonial da Família no YouTube, para quem não conseguiu assistir à noite de ontem e para quem quer trazer as suas dúvidas.\n\nO link de acesso está no botão abaixo.'),
'A047': ('18:27', 'sem_07_2026_12_nova_pouco_u1', OI + 'a transmissão de hoje do Seminário de Estruturação Patrimonial da Família começa às 19h30 (horário de Brasília), no YouTube.\n\nQuando chegar, escreva PRONTO no chat da transmissão.\n\nO link de acesso está no botão abaixo.'),
'A048': ('19:27', 'sem_07_2026_12_nova_comecou_u1', OI + 'a transmissão de hoje do Seminário de Estruturação Patrimonial da Família começou agora, no YouTube.\n\nAo entrar, escreva CHEGUEI no chat da transmissão.\n\nO link de acesso está no botão abaixo.'),
'A049': ('19:57', 'sem_07_2026_12_nova_ainda_u1', OI + 'a transmissão de hoje do Seminário de Estruturação Patrimonial da Família está no ar, e o acesso continua aberto.\n\nAo entrar, escreva a sua dúvida no chat da transmissão.\n\nO link está no botão abaixo.'),
}
# E-mail (lista 732, inscritos). ID: (hora, assunto, pré-cabeçalho, botão, parágrafos)
def _lk_email():
    if LIVE4: return f'Assista pelo link: {LIVE4}', LIVE4, 'ASSISTIR AGORA'
    return f'O link de acesso sai no grupo do Seminário no próximo aviso. Para não perder, entre no grupo: {GRUPO_LINK}', GRUPO_LINK, 'ENTRAR NO GRUPO'
EMAIL = {
'E043': ('11:57', 'Hoje tem uma nova oportunidade', 'Para quem não assistiu ontem e para quem ficou com dúvida.', [
  'Se você não conseguiu assistir à última noite do Seminário, eu tenho uma boa notícia: <b>hoje, às 19h30, tem uma nova oportunidade</b> no YouTube.',
  'É nela que eu te mostro o nome da ferramenta que protege o patrimônio da sua família de vez e por onde a sua família começa.',
  'E se você assistiu ontem e ficou com alguma dúvida, <b>hoje é o dia de trazer essa dúvida.</b> Anote agora e leve para o chat da transmissão.']),
'E044': ('18:27', 'Daqui a pouco, às 19h30', 'Assista hoje e traga a sua dúvida.', [
  '<b>Daqui a pouco, às 19h30, começa a nova oportunidade.</b>',
  'Se você não assistiu ontem, é hoje que você conhece o nome da ferramenta que protege o patrimônio da sua família de vez. Se você assistiu, traga a sua dúvida para o chat.',
  'Assista pela TV ou computador, tenha papel e caneta por perto e esteja com quem decide com você do lado.']),
'E045': ('19:27', 'Começou: a nova oportunidade está no ar', 'Entre agora e traga a sua dúvida.', [
  '<b>Começou.</b> Se você não assistiu ontem, assista agora. Se você assistiu e ficou com alguma dúvida, escreva no chat da transmissão.',
  'Se você chegou hoje, fique tranquilo: eu começo pelo começo.']),
}
