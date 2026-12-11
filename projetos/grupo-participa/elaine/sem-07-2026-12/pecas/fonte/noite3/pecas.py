"""CPL 3 · 3ª e última noite (09/12): todas as peças de grupo, API e e-mail do dia. Pedido do Marcos Paulo (09/12 08h43): montar a mensageria
da última noite, copies no padrão da Ana Vieira (mensageria/revisao-ana.md), testes de tudo e nada real sem ordem dele.
Fonte: roteiros/cpl-3-09-12.md (a gravação da 3ª noite ainda não estava no Drive às 09h; horários das peças da live estimados pelo roteiro:
19h30 + minuto da fala). Regras do dia: só o link do ao vivo (resumo só uma vez, 08/12); grupo sem "falta 1 hora"; nunca "aula" nem "meu Seminário";
oferta (Sessão de Viabilidade) só com ordem: G064, G065 e E022 ficam separados em OFERTA e não são agendados sem ele mandar.
Link de cada peça: Switchy próprio (o.guardioesdolegado.com.br/<slug>), destino a live da 3ª noite."""
DOM = 'https://o.guardioesdolegado.com.br/'
LIVE3 = 'https://youtube.com/live/DKX6fyDgTdk'
L = lambda s: DOM + s

# Linha do tempo estimada (roteiro, 19h30 + minuto da fala; vídeos de abertura até ~19h32)
LINHA = [
 ('19:32', 'Abertura: "a mais importante das três" · pegue o papel com o seu número'),
 ('19:35', 'Revisão: Rafael perdeu 44%; o cofre com os pais no controle'),
 ('19:38', 'O nome: holding familiar · "é o cofre de ontem, agora com nome e sobrenome"'),
 ('19:41', 'O que a holding não é: não esconde patrimônio, não é modelo pronto, não tira o controle'),
 ('19:44', 'Para quem é e para quem não é'),
 ('19:48', 'Famílias do Rio: a viúva dos apartamentos alugados, o segundo casamento, a clínica que só ele assina'),
 ('19:53', 'Como se monta: diagnóstico, croqui, execução'),
 ('20:00', 'Os grupos de família: acham que resolveram, deixam para depois, resolvedores'),
 ('20:03', 'O custo de não decidir: pegue o papel'),
 ('20:06', 'Por que agora (2027, imposto da herança, regra do dia em que você faltar)'),
 ('20:09', 'EU QUERO no chat · Sessão de Viabilidade · preço · garantias (só com ordem nas peças)'),
 ('20:31', 'Dúvidas do chat'),
]

# ID: (hora, slug, texto). {L} = link da live
GRUPO = {
'G049': ('11:00', 'hoje-ultima-noite-g',
 "*Hoje é a última noite do Seminário, e a mais importante das três.*\n"
 "Às 19h30, eu te conto o nome da ferramenta que protege o patrimônio da sua família de vez. E te mostro como ela se monta e por onde a sua família começa.\n\n"
 "👉 Ative o lembrete no YouTube: {L}\n\n"
 "Separe o papel em que você anotou o número da sua família. Hoje ele vai fazer sentido.\n\n"
 "💬 À noite, ao entrar, escreva no chat quem está assistindo com você."),
'G051': ('14:30', 'aposentadoria-dela-g',
 "*Ela tem apartamentos pequenos, alugados. É a aposentadoria dela.*\n"
 "Pense numa viúva assim. Se ela faltar sem organizar nada, cada filho herda um pedaço de cada apartamento, e o aluguel fica travado no inventário. "
 "Se ela organizar em vida, o aluguel continua entrando para ela, e cada filho já sabe o que é seu.\n\n"
 "👉 Hoje, às 19h30, eu te mostro como isso se faz: {L}\n\n"
 "É uma das famílias que eu trago hoje à noite. Talvez você se reconheça em uma delas.\n\n"
 "💬 À noite, escreva no chat em qual família você se reconheceu."),
'G052': ('17:00', 'decide-com-voce-n3-g',
 "*Hoje, às 19h30, chame quem decide com você.*\n"
 "Nas duas primeiras noites, eu mostrei o problema e a saída. Hoje eu te conto o nome da ferramenta e como a sua família começa. É uma decisão da família, não de uma pessoa só.\n\n"
 "👉 Ative o lembrete no YouTube: {L}\n\n"
 "Mande este link agora para o seu marido, a sua esposa ou os seus filhos, e combine de assistir junto.\n\n"
 "💬 À noite, se alguém estiver assistindo com você, escreva FAMÍLIA no chat."),
'G053': ('18:30', 'daqui-a-pouco-n3-g',
 "*Daqui a pouco, às 19h30, começa a última noite.*\n"
 "Logo no começo, eu digo o nome da ferramenta. Depois disso, eu te mostro para quem ela serve e como a sua família começa.\n\n"
 "👉 Ative o lembrete no YouTube: {L}\n\n"
 "Assista pela TV ou computador, tenha o papel com o número da sua família por perto e esteja com quem decide com você do lado.\n\n"
 "💬 Quando entrar, escreva VOLTEI (se veio ontem) ou NOVO (se chega hoje) e a sua cidade."),
'G054': ('19:00', 'sala-aberta-n3-g',
 "*A sala está aberta. Às 19h30, começa a última noite.*\n"
 "Hoje eu respondo à pergunta que ficou de ontem: que ferramenta é essa, como ela se monta e por onde a minha família começa?\n\n"
 "👉 Entre e deixe a transmissão aberta: {L}\n\n"
 "Pegue o papel com o número da sua família e deixe ao seu lado. Hoje ele vai fazer sentido.\n\n"
 "💬 Já entrou? Escreva no chat VOLTEI ou NOVO e a sua cidade."),
'G056': ('19:30', 'comecou-n3-g',
 "*Começou. A última noite está no ar.*\n"
 "Logo nos primeiros minutos, eu digo o nome da ferramenta que protege o patrimônio da sua família de vez.\n\n"
 "👉 Entre agora no YouTube: {L}\n\n"
 "Se você chegou hoje, fique tranquilo: eu começo com uma revisão rápida das duas primeiras noites.\n\n"
 "💬 Se tem alguém assistindo com você, escreva FAMÍLIA no chat."),
'G057': ('19:40', 'holding-familiar-g',
 "*O nome da ferramenta: holding familiar.*\n"
 "É o cofre de ontem, agora com nome e sobrenome. Ela não vende nada e não presta serviço. Ela só guarda o patrimônio da família.\n\n"
 "👉 Entre agora no YouTube: {L}\n\n"
 "Ela serve para organizar quem fica com o quê, evitar o inventário e deixar a vida tributária da família em ordem.\n\n"
 "💬 Você já tinha ouvido falar em holding familiar? Responda SIM ou NÃO no chat."),
'G058': ('19:50', 'para-quem-e-g',
 "*Holding familiar não é só para quem tem milhões.*\n"
 "É para quem tem patrimônio e tem família. Agora eu estou mostrando para quem ela serve e para quem ela não serve.\n\n"
 "👉 Entre agora no YouTube: {L}\n\n"
 "Ela não serve para esconder patrimônio nem para fugir de dívida. Tudo fica registrado e declarado, e você continua decidindo tudo.\n\n"
 "💬 Escreva a sua dúvida no chat. Eu respondo ao vivo."),
'G059': ('20:00', 'em-qual-familia-g',
 "*Em qual dessas famílias você se reconhece?*\n"
 "Estou mostrando agora a viúva com apartamentos alugados, que são a aposentadoria dela, o pai do segundo casamento, com filhos das duas uniões, e o médico com a clínica que só ele assina. "
 "Para cada uma, eu mostro o que acontece sem organizar e o que muda quando a família organiza em vida.\n\n"
 "👉 Entre agora no YouTube: {L}\n\n"
 "São situações que eu atendo no escritório o tempo todo.\n\n"
 "💬 Escreva no chat em qual família você se reconheceu."),
'G060': ('20:10', 'depois-eu-vejo-g',
 "*\"Depois eu vejo\" é a frase mais cara que eu escuto no escritório.*\n"
 "Agora eu estou mostrando os grupos de família que assistem a este Seminário. Tem quem acha que já resolveu com um testamento ou uma doação, "
 "tem quem sabe do risco e deixa para depois, e tem quem resolve.\n\n"
 "👉 Entre agora no YouTube: {L}\n\n"
 "Quem resolve não deixa o problema para os filhos. Decide enquanto ainda pode decidir.\n\n"
 "💬 Em qual grupo você quer que os seus filhos lembrem que você estava? Escreva no chat."),
'G061': ('20:15', 'ainda-da-tempo-n3-g',
 "*Ainda dá tempo de entrar.*\n"
 "Pegue agora o papel com o número da sua família: tudo o que está no seu nome, pelo valor de mercado, multiplicado por 15%. "
 "Esse é o custo de não decidir, e ele não vem sozinho. Vem com conta bloqueada, prazo, briga e venda com pressa.\n\n"
 "👉 Entre agora no YouTube: {L}\n\n"
 "Quem deixa para depois não economiza nada. Só passa a conta para os filhos.\n\n"
 "💬 Está com o seu papel? Escreva PAPEL no chat. Não precisa dizer o número."),
'G062': ('20:20', 'por-que-agora-g',
 "*Por que essa conversa precisa acontecer antes da virada do ano?*\n"
 "Porque 2027 começa daqui a poucas semanas, os estados estão mudando o imposto da herança, e a regra que vale é a do dia em que você faltar. "
 "E o imposto é pago sobre o valor de hoje dos seus imóveis.\n\n"
 "👉 Entre agora no YouTube: {L}\n\n"
 "Não é para correr nem para decidir de cabeça quente. É para começar sabendo.\n\n"
 "💬 O que mais pesa para você começar agora? Escreva no chat."),
'G063': ('20:30', 'suas-duvidas-g',
 "*\"Meu patrimônio é pequeno. Serve para mim?\"*\n"
 "Estou ao vivo respondendo às dúvidas do chat, uma por uma. Elas são sobre patrimônio pequeno, imóvel em outro estado, testamento que já foi feito e a família que ainda não sabe de nada.\n\n"
 "👉 Entre agora no YouTube: {L}\n\n"
 "Se você tem uma dúvida, esta é a hora de perguntar. Eu sigo ao vivo respondendo.\n\n"
 "💬 Escreva a sua dúvida no chat."),
'G066': ('21:30', 'obrigada-n3-g',
 "*A última noite terminou. Obrigada por essas três noites.*\n"
 "Você viu o problema, viu a saída e hoje conheceu o nome da ferramenta: holding familiar. Agora você sabe para quem ela serve, como ela se monta e por onde a sua família começa.\n\n"
 "👉 A transmissão de hoje está aqui: {L}\n\n"
 "O patrimônio espera. A vida não espera. Quem resolve pela sua família é você."),
}
# Oferta: só com ordem do Marcos (pitch-so-com-ordem). Sem preço no grupo: o preço e o link oficial estão na tela e na descrição da live.
OFERTA = {
'G064': ('20:15', 'primeira-etapa-g',
 "*A primeira etapa está aberta para a sua família.*\n"
 "Agora, ao vivo, eu abri a Sessão de Viabilidade. É uma conversa com a sua família, pelo Zoom, para olhar o patrimônio, a família e os desejos. "
 "Você sai sabendo se a holding familiar é viável para vocês, qual caminho seguir e quanto custa cada passo.\n\n"
 "👉 Entre agora no YouTube e veja as condições: {L}\n\n"
 "O link oficial está na tela e na descrição da transmissão. As condições valem até domingo, 13/12, às 23h59.\n\n"
 "💬 Se você não quer deixar essa conta para os seus filhos, escreva EU QUERO no chat."),
}
GRUPO_TODOS = {**GRUPO, **OFERTA}
# Enquete (G050, 12h30): texto + enquete, sem arte
ENQ = {'G050': ('12:30', 'quem-assiste-com-voce-g',
 "*Hoje à noite, a decisão é da família.*\nPor isso eu te pergunto: quem vai assistir com você às 19h30? Responda aqui embaixo. 👇\n\n👉 Ative o lembrete no YouTube: {L}",
 'Quem vai assistir com você hoje à noite?', ['Meu marido ou a minha esposa', 'Os meus filhos', 'Outra pessoa da família', 'Vou assistir sozinho(a)'])}
# Ações nos grupos atuais (SendFlow, pelo 0541): nome e descrição
ACAO = {
'G048': ('09:30', 'descricao', 'Dia 3 do Seminário de Estruturação Patrimonial da Família. Hoje, às 19h30, é a última noite, ao vivo no YouTube: o nome da ferramenta e como a sua família começa. O link de acesso sai aqui no grupo.'),
'G055': ('19:20', 'nome', 'Seminário · estamos ao vivo'),
'G126': ('23:59', 'nome', 'Seminário · Dia 4'),
}
# Grupos antigos (Elaine pelo 0541, Prof. Marcio pelo 6247/6536): as mesmas 3 da 2ª noite
ANTIGOS = ('G052', 'G056', 'G061')

CENT = '<style>.art.txt .tt{left:8cqw!important;right:8cqw!important;top:50%!important;transform:translateY(-58%);text-align:center}</style>'  # Ana 08/12: centralizado
ARTE_GRUPO = {
'G049': ('amanha', dict(f='elaine_estudio_sorriso_2', am='Hoje', hr='19:30', q='A última noite: <b>o nome da ferramenta.</b>')),
'G051': ('texto', dict(cor='azul', linhas=['Apartamentos alugados.', 'A aposentadoria dela.', '<span class="o">E se ela faltar?</span>'], p='Hoje, <b>às 19h30.</b>', extra=CENT)),
'G052': ('foto', dict(f='elaine_estudio_sorriso_3', fr='Hoje, chame', g='quem decide com você.', cta='Ative o lembrete · <i>link abaixo</i>')),
'G053': ('foto', dict(f='elaine_escritorio_escuro', fr='Daqui a pouco:', g='o nome da ferramenta.', cd=3600, cdr='Começa em')),
'G054': ('cartaz', dict(f='elaine_estudio_sorriso_1', hj='HOJE', nn='3ª NOITE · A SALA ABRIU', cc='Que ferramenta <i>é essa?</i>', cd=1800, cdr='Começa em')),
'G056': ('aovivo', dict(f='elaine_sala_blazer_azul', dia='Quarta-feira, 9 de dezembro', hr='19:30', a='A última noite:', b='o nome da ferramenta.')),
'G057': ('texto', dict(cor='branco', linhas=['O cofre de ontem', 'tem nome:', '<span class="se">holding familiar.</span>'], p='Ela só <b>guarda o patrimônio da família.</b>', extra=CENT)),
'G058': ('texto', dict(cor='azul', linhas=['Não é só', 'para quem', '<span class="o">tem milhões.</span>'], p='É para quem tem <b>patrimônio e família.</b>', extra=CENT)),
'G059': ('texto', dict(cor='branco', linhas=['Em qual dessas', 'famílias você', '<span class="se">se reconhece?</span>'], p='Ao vivo <b>agora.</b>', extra=CENT)),
'G060': ('texto', dict(cor='azul', linhas=['"Depois eu vejo"', 'é a frase', '<span class="o">mais cara.</span>'], p='Quem resolve <b>não deixa para os filhos.</b>', extra=CENT)),
'G061': ('conta', dict(cor='laranja', linhas=['Pegue o papel:', '<b>o custo de não decidir.</b>'], p='Quem deixa para depois <b>passa a conta para os filhos.</b>', ny=46, py=74)),
'G062': ('texto', dict(cor='branco', linhas=['Antes da', '<span class="se">virada do ano.</span>'], p='Para começar <b>sabendo.</b>', extra=CENT)),
'G063': ('foto', dict(f='elaine_estudio_sorriso_3', fr='"Meu patrimônio é pequeno.', g='Serve para mim?"', cta='Respondo agora · <i>link abaixo</i>')),
'G064': ('texto', dict(cor='laranja', linhas=['A primeira etapa', '<b>está aberta</b>', 'para a sua família.'], p='Ao vivo <b>agora.</b>', extra=CENT)),
'G066': ('foto', dict(f='elaine_sala_blazer_azul', fr='Obrigada por', g='essas três noites.', cta='O patrimônio espera. <i>A vida não.</i>')),
}

# API (Infobip 1864, inscritos): templates aprovados em Utilidade, 1 botão (só a live), {{2}} = 3ª. O motivo de cada peça vai na arte.
# ID: (hora, código, template, slug da live, arte)
API = {
'A041': ('12:00', 'api-71', 'sem_07_2026_12_noite_hoje_u2', 'hoje-ultima-noite-ap',
         ('texto', dict(cor='azul', linhas=['Hoje, às 19h30,', 'a última noite.', '<span class="o">O nome da ferramenta.</span>'], extra=CENT))),
'A042': ('18:30', 'api-72', 'sem_07_2026_12_noite_1hora_u2', 'falta-1-hora-n3-ap',
         ('texto', dict(cor='laranja', linhas=['<b>Falta 1 hora.</b>', 'Hoje a ferramenta', 'ganha nome.'], extra='<div style="position:absolute;left:9cqw;bottom:13cqw;font-weight:700;font-size:16cqw;letter-spacing:-.03em;color:#141c26">19:30</div>'))),
'A043': ('19:30', 'api-73', 'sem_07_2026_12_noite_comecou_u2', 'comecou-n3-ap',
         ('aovivo', dict(f='elaine_sala_blazer_azul', dia='3ª noite do Seminário', hr='19:30', a='Começou agora:', b='o nome da ferramenta.', cta='Toque em <i>Abrir no YouTube</i>'))),
'A044': ('19:50', 'api-74', 'sem_07_2026_12_noite_ainda_u2', 'ainda-da-tempo-n3-ap',
         ('texto', dict(cor='azul', linhas=['Ainda dá tempo.', 'O nome da ferramenta:', '<span class="o">holding familiar.</span>'], extra=CENT))),
'A045': ('20:15', 'api-75', 'sem_07_2026_12_noite_ainda_u2', 'cade-voce-n3-ap',
         ('texto', dict(cor='branco', linhas=['Cadê você?', 'Pegue o papel:', '<span class="se">o custo de não decidir.</span>'], extra=CENT))),
}
RESERVA = {'sem_07_2026_12_noite_hoje_u2': 'hoje, às 19h30 (horário de Brasília), é a {n} noite do Seminário de Estruturação Patrimonial da Família, ao vivo no YouTube.\n\nQuando entrar, escreva no chat da transmissão de qual cidade você está assistindo.\n\nO link de acesso está no botão abaixo.',
           'sem_07_2026_12_noite_1hora_u2': 'falta 1 hora para a {n} noite do Seminário de Estruturação Patrimonial da Família, às 19h30 (horário de Brasília), ao vivo no YouTube.\n\nQuando chegar, escreva PRONTO no chat da transmissão.\n\nO link de acesso está no botão abaixo.',
           'sem_07_2026_12_noite_comecou_u2': 'a {n} noite do Seminário de Estruturação Patrimonial da Família começou agora, ao vivo no YouTube.\n\nAo entrar, escreva CHEGUEI no chat da transmissão.\n\nO link de acesso está no botão abaixo.',
           'sem_07_2026_12_noite_ainda_u2': 'a {n} noite do Seminário de Estruturação Patrimonial da Família está ao vivo agora no YouTube, e o acesso continua aberto.\n\nAo entrar, escreva CHEGUEI no chat da transmissão.\n\nO link está no botão abaixo.'}
def texto_api(i, nome='{{1}}'):
    return 'Olá, %s. Aqui é a Dra. Elaine Montenegro.\n\nAviso da sua inscrição: ' % nome + RESERVA[API[i][2]].format(n='3ª')

# E-mail (disparos_email.py): E019–E021 reescritos, E039 e E040 novos; E022 é oferta (só com ordem). ID: (hora, slug)
EMAIL = {'E019': ('12:00', 'hoje-ultima-noite-e'), 'E020': ('18:30', 'falta-1-hora-n3-e'), 'E021': ('19:30', 'comecou-n3-e'),
         'E039': ('19:50', 'ainda-da-tempo-n3-e'), 'E040': ('20:15', 'cade-voce-n3-e'), 'E022': ('20:30', 'sessao-aberta-e')}

def texto_grupo(i):
    if i in ENQ: h, s, t, q, ops = ENQ[i]; return t.replace('{L}', L(s)) + '\n\n📊 Enquete: ' + q + '\n' + '\n'.join('○ ' + o for o in ops)
    return GRUPO_TODOS[i][2].replace('{L}', L(GRUPO_TODOS[i][1]))
SLUGS = {}
for v in list(GRUPO_TODOS.values()) + list(ENQ.values()): SLUGS[v[1]] = LIVE3
for v in API.values(): SLUGS[v[3]] = LIVE3
for v in EMAIL.values(): SLUGS[v[1]] = LIVE3
GIST = 'https://gist.githubusercontent.com/marcospaulo-vss/1c89371002c9c25152b83e65431d2ef5/raw/'
V2 = set()
def nome_arq(i): return f'sem_07_n3_{i.lower()}' + ('_v2' if i in V2 else '')
def url(i): return GIST + nome_arq(i) + '.jpg'
def video(i): return GIST + nome_arq(i) + '.mp4' if i in ARTE_GRUPO else None
