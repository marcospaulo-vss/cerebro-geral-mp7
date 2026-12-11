"""CPL 2 · 2ª noite (08/12): todas as peças de grupo, API e e-mail depois do É hoje. Ordem do Marcos Paulo (08/12 15h40):
ler a transcrição da live (Drive 1KzojsJuaIpdYWZ-P_xN84ew2dKklBSCa, "CPL 2 - 08-12 - Fake Live [COMPLETO].mp4") e montar a régua pelo que é dito em cada minuto;
grupo de 10 em 10 durante o encontro; todo disparo leva DOIS links: a live (ao vivo) e a central (baixar o resumo); copy sempre com motivo, história do que é
contado hoje e uma ação no chat. Fonte de todo número e frase: a transcrição (linha do tempo em LINHA abaixo, estimada pela ordem da fala: o arquivo do Drive
não traz marcação de tempo). Nada aqui envia: envio só com ordem dele.
Link de cada peça: Switchy próprio (o.guardioesdolegado.com.br/<slug>), um para a live e um para a central (prefixo resumo-)."""
DOM = 'https://o.guardioesdolegado.com.br/'
LIVE2 = 'https://youtube.com/live/8Ovc6KrWNfw'
LIVE3 = 'https://youtube.com/live/DKX6fyDgTdk'
CENTRAL = 'https://guardioesdolegado.com.br/central'
L = lambda s: DOM + s

# Linha do tempo da live (estimada: 19h30 + posição da fala na transcrição)
LINHA = [
 ('19:30', 'Depoimento de cliente (doação, testamento, "estudo muito antes de decidir")'),
 ('19:32', 'Boas-vindas · chat: VOLTEI ou NOVO + cidade · quem veio a convite escreve FAMÍLIA · "manda o link no grupo da família"'),
 ('19:35', 'Central guardioesdolegado.com.br: cronograma, links, resumo da 1ª noite · grupo do WhatsApp ("amanhã uma coisa importante só lá") · like · papel e caneta'),
 ('19:38', '"Ninguém tem falta de tempo, tem falta de prioridade" · pauta: institucionalizar, proteger, controle, economia (por último, de propósito) · #gratidão'),
 ('19:41', 'Resumo da 1ª noite: o sócio que você não escolheu (aluguel 36%, dividendos, lucro presumido, herança) · Rafael: filho único, apartamento na Barra, 44% foi embora · imposto de 8% pode ir a 21%'),
 ('19:46', 'O número da sua família: tudo pelo valor de mercado × 15% (R$ 3 milhões → ~R$ 450 mil) · chat: seus filhos teriam esse dinheiro sem vender nada? SIM ou NÃO'),
 ('19:50', 'O problema do Rafael não foi o imposto: foi descobrir o número tarde demais · inventário é obrigatório, só se evita em vida · Marinho, Safra, Klein, Camargo Corrêa não passaram por inventário'),
 ('19:53', 'Chat: quem dura mais, EU ou IMÓVEL? · o CPF tem prazo de validade · virada de chave: institucionalizar o patrimônio'),
 ('19:56', 'O cofre: empresa que não faz nada, só guarda · passo 1 bens para o cofre · passo 2 cotas aos filhos em vida · linha vermelha: as chaves ficam com você · troca de comando na Junta, sem inventário · chat: FAZ SENTIDO?'),
 ('20:02', 'Entrevista: "todo mundo do nosso nível faz planejamento familiar" · "patrimônio forte é o que fica de pé depois da tempestade"'),
 ('20:05', '"Vou perder o controle?" · os 10 elementos + bônus: filhos não vendem; casamento dos filhos; dívidas dos filhos; fora do CPF; genro e nora não mandam nem herdam; pais controlam; gatilho; pedaço da chave; quem fica com o quê (chat: quantos filhos?); quem comanda cada negócio; bônus: dá para voltar atrás'),
 ('20:14', 'Chat: qual elemento pesa mais na sua família? · like'),
 ('20:15', 'Economia: Rafael gastaria mais de R$ 300 mil e perderia mais de R$ 600 mil · organizado em vida: R$ 43 mil, pagos pelos pais · ~R$ 620 mil de diferença, 94% · perda patrimonial zero · chat: quanto você quer que a sua família perca? ZERO'),
 ('20:19', 'Perguntas do chat: um imóvel e um filho só; doação com usufruto; testamento; vender tudo e doar o dinheiro; aplicação e empresa; filhos do 1º casamento, sobrinhos; quanto custa (amanhã); viúvos: PRECISO DE AJUDA'),
 ('20:24', '100% dentro da lei, há 50 anos · amanhã: o nome da ferramenta e como aplicar na sua família · chat: uma palavra do que levou'),
 ('20:27', 'Combinado: amanhã é o dia da decisão, traga quem decide com você · resumo na central mais tarde · chat: AMANHÃ · "não estou falando de morte, estou falando de vida" · depoimento final'),
]

V = '👉 Ao vivo no YouTube: {L}\n📄 Resumo da 1ª noite (para baixar): {C}'
# ID: (hora, slug da live, arte, texto). {L} = link da live, {C} = link da central (resumo-<slug>)
GRUPO = {
'G035': ('17:00', 'decide-com-voce-g',
 "*Hoje, às 19h30, chame quem decide com você.*\nOntem eu mostrei o problema. Hoje eu mostro a saída: como a sua família evita o inventário sem você perder o controle de nada.\n\n"
 + V + "\n\n"
 "O patrimônio é da família. A decisão também. Quem não assistiu ontem chega no mesmo ponto que você em poucos minutos com o resumo da 1ª noite: mande agora para o seu marido, a sua esposa, os seus filhos.\n\n"
 "💬 À noite, se alguém estiver assistindo com você, escreva FAMÍLIA no chat."),
'G036': ('18:30', 'falta-1-hora-n2-g',
 "*Falta 1 hora.*\nHoje você descobre o número da sua família: quanto ela precisaria ter em dinheiro, na mão, no dia em que você faltar.\n\n"
 + V + "\n\n"
 "Deixe papel e caneta ao lado. É uma conta simples, e ela muda a forma como você olha para tudo o que está no seu nome.\n\n"
 "💬 Quando entrar, escreva VOLTEI (se veio ontem) ou NOVO (se chega hoje) e a sua cidade."),
'G037': ('19:00', 'sala-aberta-n2-g',
 "*A sala está aberta. Faltam 30 minutos.*\nHoje eu respondo à pergunta que todo pai e toda mãe me fazem: se eu organizar, perco o controle?\n\n"
 + V + "\n\n"
 "Assista pela TV ou computador, tenha papel e caneta por perto e esteja com quem decide com você do lado.\n\n"
 "💬 Já entrou? Escreva no chat VOLTEI ou NOVO e a sua cidade."),
'G039': ('19:30', 'comecou-n2-g',
 "*Começou. A 2ª noite está no ar.*\nOntem, o tamanho do problema. Hoje, o tamanho da solução.\n\n"
 + V + "\n\n"
 "Primeiro, como tirar o patrimônio do seu CPF. Depois, como você continua no comando de tudo. Por último, quanto a sua família economiza.\n\n"
 "💬 Se tem alguém assistindo com você, escreva FAMÍLIA no chat."),
'G040': ('19:40', 'falta-de-prioridade-g',
 "*\"Ninguém tem falta de tempo. Tem falta de prioridade.\"*\nOuvi isso de um cliente hoje de manhã. O patrimônio espera. A vida não espera.\n\n"
 + V + "\n\n"
 "Agora eu relembro o caso do Rafael: filho único, um apartamento só, e 44% do que os pais construíram foi embora no inventário. Daqui a pouco é a sua vez de fazer a conta.\n\n"
 "💬 Escreva #GRATIDÃO no chat para as famílias que tornaram este Seminário gratuito."),
'G041': ('19:50', 'numero-da-familia-n2-g',
 "*Pegue o papel: agora vamos calcular o número da sua família.*\nSome tudo o que está no seu nome pelo valor de mercado e multiplique por 15%. Um patrimônio de R$ 3 milhões dá perto de R$ 450 mil.\n\n"
 + V + "\n\n"
 "É mais ou menos o que os seus filhos precisariam ter em dinheiro, na mão, só para passar para o nome deles o que já é da família.\n\n"
 "💬 Seus filhos teriam esse dinheiro hoje, sem vender nada? Responda SIM ou NÃO no chat. Não precisa dizer o número."),
'G042': ('20:00', 'o-cofre-g',
 "*Uma empresa que não faz nada.*\nNão vende, não tem loja, não tem funcionário. Tem uma missão só: guardar o patrimônio da sua família. Eu chamo de cofre.\n\n"
 + V + "\n\n"
 "O imóvel sai do seu CPF e vai para o cofre. Os seus filhos entram no cofre ainda em vida. E as chaves continuam com você: quem compra, vende, aluga e decide é você.\n\n"
 "💬 Está fazendo sentido? Escreva FAZ SENTIDO no chat ou deixe a sua dúvida."),
'G043': ('20:10', 'genro-e-nora-g',
 "*O genro e a nora não mandam e não herdam.*\nÉ um dos elementos que eu estou mostrando agora, ao vivo. Uma estrutura bem feita tem dez, e mais um bônus.\n\n"
 + V + "\n\n"
 "Os filhos não vendem nada sem você. O patrimônio não entra na separação deles nem nas dívidas deles. E é você quem decide quem fica com o quê.\n\n"
 "💬 Qual desses pesa mais na sua família? Escreva no chat."),
'G044': ('20:15', 'ainda-da-tempo-n2-g',
 "*Ainda dá tempo de entrar.*\nAgora eu refaço a conta do Rafael do outro jeito: em vez de perder mais de R$ 600 mil, a família teria gasto R$ 43 mil, pagos pelos pais, com calma. 94% de economia.\n\n"
 + V + "\n\n"
 "E perda patrimonial zero: ninguém vende o apartamento às pressas, ninguém aceita 20% a menos.\n\n"
 "💬 Quanto você quer que a sua família perca? Escreva ZERO no chat."),
'G045': ('20:20', 'um-imovel-um-filho-g',
 "*\"Tenho um imóvel só e um filho só. Serve para mim?\"*\nEstou respondendo agora as perguntas que mais apareceram no chat: doação com usufruto, testamento, filhos do primeiro casamento, quem não tem filhos.\n\n"
 + V + "\n\n"
 "Lembra do Rafael? Um apartamento, um filho só, e perdeu 44%. Quanto menor o patrimônio, mais dói perder quase metade.\n\n"
 "💬 Escreva a sua dúvida no chat. O que eu não responder hoje, respondo amanhã."),
'G046': ('20:30', 'amanha-decisao-g',
 "*Amanhã é o dia da decisão.*\nHoje eu mostrei a lógica. Amanhã, às 19h30, eu entrego as duas peças que faltam: o nome da ferramenta e como aplicar na sua família.\n\n"
 + V + "\n\n"
 "Decisão sobre o patrimônio da família não se toma sozinho. Traga amanhã quem decide com você.\n\n"
 "💬 Vai estar comigo amanhã? Escreva AMANHÃ no chat."),
'G047': ('21:00', 'terceira-noite-g',
 "*A 2ª noite terminou.*\nA pergunta de hoje era: se eu organizar, perco o controle? A resposta foi não. As chaves do cofre continuam com você.\n\n"
 "👉 Ative o lembrete da 3ª noite, amanhã às 19h30: {L3}\n📄 Resumos na central (o desta noite entra ainda hoje): {C}\n\n"
 "Amanhã é a última noite: o nome da ferramenta e os próximos passos para a sua família. Mande a central agora para quem decide com você.\n\n"
 "💬 Amanhã, ao entrar, escreva no chat quem está assistindo com você."),
}
ARTE_GRUPO = {  # arte (modelos aprovados de noite1/artes3.py)
'G035': ('amanha', dict(f='elaine_estudio_sorriso_2', am='Hoje', hr='19:30', q='Não assista sozinho. <b>Chame quem decide com você.</b>')),
'G036': ('foto', dict(f='elaine_escritorio_escuro', fr='Falta 1 hora.', g='Hoje sai o número da sua família.', cd=3600, cdr='Começa em')),
'G037': ('cartaz', dict(f='elaine_estudio_sorriso_1', hj='HOJE', nn='2ª NOITE · A SALA ABRIU', cc='Se eu organizar, <i>perco o controle?</i>', cd=1800, cdr='Começa em')),
'G039': ('aovivo', dict(f='elaine_sala_blazer_azul', dia='Terça-feira, 8 de dezembro', hr='19:30', a='2ª noite do Seminário:', b='como evitar o inventário.')),
'G040': ('texto', dict(cor='branco', linhas=['"Ninguém tem falta', 'de tempo. Tem falta', '<span class="se">de prioridade."</span>'], p='O patrimônio espera, <b>a vida não.</b>', extra='<style>.art.txt .tt{left:8cqw!important;right:8cqw!important;top:50%!important;transform:translateY(-58%);text-align:center}</style>')),  # Ana 08/12: texto centralizado e 'O patrimônio espera, a vida não.'
'G041': ('conta', dict(cor='laranja', linhas=['O número da sua família:', '<b>tudo o que está no seu nome × 15%</b>'], p='Seus filhos teriam esse dinheiro <b>hoje, sem vender nada?</b>', ny=50, py=78)),
'G042': ('texto', dict(cor='azul', linhas=['Uma empresa', 'que não faz nada.', '<span class="o">O cofre da sua família.</span>'], p='As chaves <b>continuam com você.</b>', extra='<style>.art.txt .tt{left:8cqw!important;right:8cqw!important;top:50%!important;transform:translateY(-58%);text-align:center}</style>')),  # Ana 08/12: texto mais alinhado, centralizado
'G043': ('cartao', dict(f='elaine_escritorio_escuro', a='O que o cofre <span class="o">garante.</span>', p='Alguns dos 10 elementos de hoje:', itens=['Filhos não vendem sem você', 'Fora da separação dos filhos', 'Fora das dívidas dos filhos', 'Genro e nora não herdam'])),
'G044': ('conta', dict(cor='azul', linhas=['A conta do Rafael', '<span class="o">feita do outro jeito:</span>'], ate=94, suf='%', nitido=1, nfs=34, ny=36, ncor='#ee7d31', p='de economia. E <b>perda patrimonial zero.</b>', py=80)),
'G045': ('foto', dict(f='elaine_estudio_sorriso_3', fr='"Um imóvel só, um filho só.', g='Serve para mim?"', cta='Respondo agora · <i>link abaixo</i>')),
'G046': ('foto', dict(f='elaine_sala_blazer_azul', fr='Amanhã é', g='o dia da decisão.', cta='Ainda ao vivo · <i>link abaixo</i>')),
'G047': ('ingresso', dict(f='elaine_estudio_sorriso_2', n='3ª', l1='Amanhã, a última noite:', l2='o nome da ferramenta.', dia='09/12', dw='QUARTA-FEIRA')),
}

# API: templates novos em Utilidade com 2 botões (live e central), submetidos às 16h; se não aprovarem a tempo, saem pelos aprovados de ontem
# (noite_1hora_u2, noite_comecou_u2, noite_ainda_u2, 1 botão, {{2}} = 2ª). O motivo de cada peça vai na arte.
# ID: (hora, código, template novo, template reserva, slug da live, arte)
API = {
'A037': ('18:30', 'api-67', 'sem_07_2026_12_n2v_1hora_u1', 'sem_07_2026_12_noite_1hora_u2', 'falta-1-hora-n2-ap',
         ('texto', dict(cor='laranja', linhas=['<b>Falta 1 hora.</b>', 'Hoje sai o número', 'da sua família.'], extra='<div style="position:absolute;left:9cqw;bottom:13cqw;font-weight:700;font-size:16cqw;letter-spacing:-.03em;color:#141c26">19:30</div>'))),
'A038': ('19:30', 'api-68', 'sem_07_2026_12_n2v_comecou_u1', 'sem_07_2026_12_noite_comecou_u2', 'comecou-n2-ap',
         ('aovivo', dict(f='elaine_sala_blazer_azul', dia='2ª noite do Seminário', hr='19:30', a='Começou agora:', b='como evitar o inventário.', cta='Toque em <i>Abrir no YouTube</i>'))),
'A039': ('19:50', 'api-69', 'sem_07_2026_12_n2v_aovivo_u1', 'sem_07_2026_12_noite_ainda_u2', 'ainda-da-tempo-n2-ap',
         ('conta', dict(cor='laranja', linhas=['Ainda dá tempo.', '<b>Agora: o número da sua família.</b>'], p='Tudo no seu nome × 15%. <b>Seus filhos teriam?</b>', ny=46, py=68))),
'A040': ('20:15', 'api-70', 'sem_07_2026_12_n2v_aovivo_u1', 'sem_07_2026_12_noite_ainda_u2', 'cade-voce-n2-ap',
         ('conta', dict(cor='azul', linhas=['Cadê você?', '<span class="o">Ainda estou ao vivo.</span>'], ate=94, suf='%', nitido=1, nfs=30, ny=34, ncor='#ee7d31', p='de economia na conta do Rafael, <b>feita do outro jeito.</b>', py=66))),
}
OI = 'Olá, {{1}}. Aqui é a Dra. Elaine Montenegro.\n\n'
RES = '\n\nO resumo da 1ª noite está disponível na central do Seminário.\n\nOs links estão nos botões abaixo.'
TPL = {'sem_07_2026_12_n2v_1hora_u1': OI + 'Aviso da sua inscrição: falta 1 hora para a 2ª noite do Seminário de Estruturação Patrimonial da Família, às 19h30 (horário de Brasília), ao vivo no YouTube.' + RES,
       'sem_07_2026_12_n2v_comecou_u1': OI + 'Aviso da sua inscrição: a 2ª noite do Seminário de Estruturação Patrimonial da Família começou agora, ao vivo no YouTube.' + RES,
       'sem_07_2026_12_n2v_aovivo_u1': OI + 'Aviso da sua inscrição: a 2ª noite do Seminário de Estruturação Patrimonial da Família está ao vivo agora no YouTube, e o seu acesso continua aberto.' + RES}
RESERVA = {'sem_07_2026_12_noite_1hora_u2': 'falta 1 hora para a {n} noite do Seminário de Estruturação Patrimonial da Família, às 19h30 (horário de Brasília), ao vivo no YouTube.\n\nQuando chegar, escreva PRONTO no chat da transmissão.\n\nO link de acesso está no botão abaixo.',
           'sem_07_2026_12_noite_comecou_u2': 'a {n} noite do Seminário de Estruturação Patrimonial da Família começou agora, ao vivo no YouTube.\n\nAo entrar, escreva CHEGUEI no chat da transmissão.\n\nO link de acesso está no botão abaixo.',
           'sem_07_2026_12_noite_ainda_u2': 'a {n} noite do Seminário de Estruturação Patrimonial da Família está ao vivo agora no YouTube, e o acesso continua aberto.\n\nAo entrar, escreva CHEGUEI no chat da transmissão.\n\nO link de acesso está no botão abaixo.'}
def texto_api(i, nome='{{1}}', reserva=False):
    t = API[i][3] if reserva else API[i][2]
    return ('Olá, %s. Aqui é a Dra. Elaine Montenegro.\n\nAviso da sua inscrição: ' % nome + RESERVA[t].format(n='2ª')) if reserva else TPL[t].replace('{{1}}', nome)

# E-mail (disparos_email.py): E017 e E018 reescritos, E037 e E038 novos. ID: (hora, slug da live)
EMAIL = {'E017': ('18:30', 'falta-1-hora-n2-e'), 'E018': ('19:30', 'comecou-n2-e'), 'E037': ('19:50', 'ainda-da-tempo-n2-e'), 'E038': ('20:15', 'cade-voce-n2-e')}

def central(slug): return 'resumo-' + slug
def texto_grupo(i):
    # ordem do Marcos 08/12 20h: resumo só uma vez; daqui em diante só o link do ao vivo (sem linha {C})
    s = GRUPO[i][1]; t = '\n'.join(l for l in GRUPO[i][2].split('\n') if '{C}' not in l).replace(' Mande a central agora para quem decide com você.', '')
    return t.replace('{L3}', L(s)).replace('{L}', L(s))
SLUGS = {}
for k, v in GRUPO.items(): SLUGS[v[1]] = LIVE3 if k == 'G047' else LIVE2; SLUGS[central(v[1])] = CENTRAL
for v in API.values(): SLUGS[v[4]] = LIVE2; SLUGS[central(v[4])] = CENTRAL
for v in EMAIL.values(): SLUGS[v[1]] = LIVE2; SLUGS[central(v[1])] = CENTRAL
GIST = 'https://gist.githubusercontent.com/marcospaulo-vss/1c89371002c9c25152b83e65431d2ef5/raw/'
V2 = {'G040', 'G042'}  # artes refeitas com o ajuste da Ana (08/12 17h20)
def nome_arq(i): return f'sem_07_n2_{i.lower()}' + ('_v2' if i in V2 else '')
def url(i): return GIST + nome_arq(i) + '.jpg'
def video(i): return GIST + nome_arq(i) + '.mp4' if i in GRUPO else None
