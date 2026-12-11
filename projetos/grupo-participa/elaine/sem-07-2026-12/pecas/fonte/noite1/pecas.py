"""CPL 1 · 1ª noite (07/12): todas as peças de grupo e API depois do É hoje. Ordem do Marcos Paulo (07/12 12h): seguir a lógica das peças aprovadas,
grupo e API sempre com imagem (artes novas, variadas), e-mail sem imagem (E014 e E015 de disparos_email.py).
Fonte do conteúdo: gancho do roteiro de cada doc (Drive). Fora do texto o que o roteiro marca "a validar" (pontuação do diagnóstico, regra de 15%/40%).
Link de cada peça: Switchy próprio (o.guardioesdolegado.com.br/<slug>), destino a live da 1ª noite; o G030 aponta para o canal até existir a live da 2ª noite."""
DOM = 'https://o.guardioesdolegado.com.br/'
LIVE = 'https://youtube.com/live/wVPf6s_j1vM'
CANAL = 'https://www.youtube.com/@elainemontenegro'
LIVE2 = 'https://youtube.com/live/8Ovc6KrWNfw'  # 2ª noite (README); G030 aponta para cá desde 07/12 15h30, ordem do Marcos: tudo para o YouTube + pedir comentário no chat
L = lambda s: DOM + s
# ID: (hora, slug, arte: (fundo, foto, T1, T2), texto)
GRUPO = {
'G017': ('14:00', 'tres-familias-g', ('laranja', 'elaine_estudio_sorriso_2.jpg', 'Três famílias.', 'Todas achavam que <b>estava tudo certo.</b>'),
 "*Três famílias. Todas achavam que estava tudo certo.*\nHoje, às 19h30, eu conto o que aconteceu com cada uma delas e o que poderia ter sido diferente.\n\n"
 "👉 Ative o lembrete da 1ª noite: {L}\n\n"
 "O seu Antônio dizia em todo almoço de domingo que a casa de Saquarema era da esposa. Quando ele faltou, a casa era dela só pela metade.\n\n"
 "A dona Regina prometeu o apartamento à sobrinha que cuidou dela por dez anos. A sobrinha não recebeu nada.\n\n"
 "O seu Paulo dizia que os filhos se davam bem. Três anos depois, o inventário segue na Justiça e a loja fechou.\n\n"
 "Os nomes são inventados. As situações, eu vejo o tempo todo."),
'G018': ('17:00', 'chame-quem-decide-g', ('escuro', 'elaine_sala_blazer_azul.jpg', 'Não assista <b>sozinho.</b>', 'Chame quem decide com você.'),
 "*Hoje à noite, não assista sozinho.*\nChame quem decide com você: marido, esposa, filhos. O que eu vou mostrar às 19h30 é uma conversa de família.\n\n"
 "👉 A 1ª noite é ao vivo no YouTube, às 19h30: {L}\n\n"
 "Quatro combinados para a noite render:\n📺 Assista pela TV ou pelo computador.\n📝 Papel e caneta à mão.\n🔕 Celular no silencioso.\n"
 "👨‍👩‍👧 Quem decide com você ao seu lado.\n\n💬 Quando entrar, escreva no chat de qual cidade você assiste e quem está com você."),
'G019': ('18:30', 'falta-1-hora-g', ('laranja', 'elaine_estudio_sorriso_3.jpg', 'Falta <b>1 hora.</b>', 'Papel e caneta: hoje sai <b>o número da sua família.</b>'),
 "*Falta 1 hora.*\nÀs 19h30 você descobre quanto o inventário levaria da sua família. Em reais.\n\n"
 "👉 Ao vivo no YouTube: {L}\n\n"
 "Pegue papel e caneta agora e anote quanto vale hoje tudo o que está no seu nome: imóveis pelo valor de mercado, aplicações, a sua parte na empresa.\n\n"
 "Esse número você vai usar hoje à noite comigo.\n\n💬 Quando chegar, escreva PRONTO no chat: é o sinal de que o papel está na mão."),
'G020': ('19:00', 'sala-aberta-g', ('escuro', 'elaine_estudio_sorriso_1.jpg', 'A sala <b>está aberta.</b>', 'Faltam 30 minutos.'),
 "*A sala já está aberta.*\nFaltam 30 minutos. Entre agora, ative o lembrete e escolha o seu lugar: TV ou computador, papel e caneta ao lado.\n\n"
 "👉 Entre na live no YouTube: {L}\n\nComeçamos pontualmente às 19h30.\n\n💬 Já entrou? Escreva no chat a sua cidade."),
'G022': ('19:30', 'comecou-agora-g', ('vivo', 'elaine_sala_blazer_azul.jpg', 'Começou.', 'A 1ª noite está <b>no ar.</b>'),
 "*Começou. A 1ª noite está no ar.*\n👉 Entre agora no YouTube: {L}\n\n"
 "Se você faltasse hoje, o que aconteceria amanhã de manhã com tudo o que você construiu? É por essa pergunta que eu começo.\n\n"
 "Papel e caneta ao lado. Fique até o fim: o número da sua família sai hoje.\n\n💬 Chegou? Escreva CHEGUEI no chat."),
'G023': ('19:40', 'o-que-construiu-g', ('vivo', 'elaine_estudio_sorriso_2.jpg', 'Ao vivo <b>agora.</b>', 'A casa, o negócio, <b>a segurança de quem você ama.</b>'),
 "*Estamos ao vivo.*\nAgora eu estou falando do que você construiu: a casa onde os filhos cresceram, o negócio de uma vida, a segurança de quem você ama.\n\n"
 "👉 Entre agora no YouTube: {L}\n\n💬 Me conte no chat: o que você mais quer proteger?"),
'G024': ('19:50', 'diagnostico-g', ('laranja', 'elaine_estudio_sorriso_1.jpg', 'O diagnóstico <b>da sua família.</b>', 'Quatro perguntas. <b>Papel e caneta.</b>'),
 "*Agora: o diagnóstico da sua família.*\nVou te fazer quatro perguntas. Pegue papel e caneta. Não é uma prova, é diagnóstico.\n\n👉 Entre no YouTube e responda comigo: {L}\n\n💬 Terminou as quatro perguntas? Escreva FIZ no chat."),
'G025': ('20:00', 'valor-de-hoje-g', ('escuro', 'elaine_estudio_sorriso_3.jpg', 'Quanto vale <b>hoje?</b>', 'É sobre esse valor que <b>o imposto da herança</b> é cobrado.'),
 "*O apartamento que aparece baratinho no seu Imposto de Renda.*\nPara o imposto da herança, o que conta é quanto ele vale hoje. E quem paga é o seu filho, antes de receber.\n\n"
 "👉 Estou explicando agora, no YouTube: {L}\n\n💬 Você sabia disso? Responda SIM ou NÃO no chat."),
'G026': ('20:10', 'conta-do-rafael-g', ('vivo', 'elaine_sala_blazer_azul.jpg', '44%.', 'O que o filho único <b>perdeu no inventário.</b>'),
 "*O filho único que perdeu 44%.*\nAgora eu estou abrindo a conta do Rafael: o que os pais construíram, o que o inventário levou e por que ele precisou vender o apartamento com pressa.\n\n"
 "👉 Entre agora no YouTube: {L}\n\n💬 Escreva no chat: quantos filhos você tem?"),
'G027': ('20:15', 'ainda-da-tempo-g', ('laranja', 'elaine_estudio_sorriso_2.jpg', 'Ainda dá <b>tempo.</b>', 'A 1ª noite <b>continua ao vivo.</b>'),
 "*Ainda dá tempo de entrar.*\nO Rafael era filho único. Sem briga, sem irmão discordando. E mesmo assim perdeu 44%. Agora imagina com três filhos, um segundo casamento ou um neto menor de idade.\n\n"
 "👉 A 1ª noite continua no YouTube: {L}\n\n💬 Entrou agora? Escreva CHEGUEI no chat."),
'G028': ('20:20', 'numero-da-familia-g', ('escuro', 'elaine_estudio_sorriso_1.jpg', 'Pegue <b>o papel.</b>', 'Agora é o número <b>da sua família.</b>'),
 "*Pegue o papel: agora é o número da sua família.*\nQuanto vale hoje tudo o que está no seu nome? Agora eu mostro a conta que o inventário faria.\n\n👉 Faça a conta comigo no YouTube: {L}\n\n💬 Fez a conta? Escreva FIZ no chat. Não precisa dizer o número."),
'G029': ('20:30', 'filhos-se-entendem-g', ('vivo', 'elaine_estudio_sorriso_3.jpg', '"Meus filhos <b>se entendem."</b>', 'Hoje, com você no meio.'),
 "*\"Meus filhos se entendem.\"*\nHoje, com você no meio. Sem você, com luto e dinheiro na mesa, é outra história. Agora eu estou falando das três desculpas que levam tanta família ao inventário.\n\n"
 "👉 Entre agora no YouTube: {L}\n\n💬 Escreva no chat qual dessas desculpas você já ouviu na sua família."),
'G030': ('21:00', 'amanha-19h30-g', ('laranja', 'elaine_sala_blazer_azul.jpg', 'Amanhã, <b>19h30.</b>', 'Se eu organizar, <b>perco o controle?</b>'),
 "*A 1ª noite terminou.*\nHoje você viu o tamanho do problema. Amanhã, terça, às 19h30, eu respondo à pergunta que todo pai e toda mãe me fazem: se eu organizar, perco o controle?\n\n"
 "👉 Ative o lembrete da 2ª noite no YouTube: {L}\n\nTraga quem decide com você.\n\n💬 Deixe no chat da 2ª noite a pergunta que você quer que eu responda amanhã."),
}
# API (templates aprovados em Utilidade, texto fixo): ID: (hora, código, template, slug, arte)
API = {
'A032': ('18:30', 'api-63', 'sem_07_2026_12_noite_1hora_u2', 'falta-1-hora-ap', ('laranja', 'elaine_estudio_sorriso_3.jpg', 'Falta <b>1 hora.</b>', 'Papel e caneta: hoje sai <b>o número da sua família.</b>')),
'A033': ('19:30', 'api-64', 'sem_07_2026_12_noite_comecou_u2', 'comecou-agora-ap', ('vivo', 'elaine_sala_blazer_azul.jpg', 'Começou.', 'A 1ª noite está <b>no ar.</b>')),
'A034': ('19:50', 'api-65', 'sem_07_2026_12_noite_ainda_u2', 'ainda-da-tempo-ap', ('laranja', 'elaine_estudio_sorriso_2.jpg', 'Ainda dá <b>tempo.</b>', 'A 1ª noite <b>continua ao vivo.</b>')),
'A035': ('20:15', 'api-66', 'sem_07_2026_12_noite_ainda_u2', 'entre-agora-ap', ('escuro', 'elaine_estudio_sorriso_1.jpg', 'Entre <b>agora.</b>', 'O número da sua família <b>sai hoje.</b>')),
}
TXT_API = {'sem_07_2026_12_noite_1hora_u1': 'falta 1 hora para a {n} noite do Seminário de Estruturação Patrimonial da Família, às 19h30 (horário de Brasília), ao vivo no YouTube.\n\nO link de acesso está no botão abaixo.',
           'sem_07_2026_12_noite_comecou_u1': 'a {n} noite do Seminário de Estruturação Patrimonial da Família começou agora, ao vivo no YouTube.\n\nO link de acesso está no botão abaixo.',
           'sem_07_2026_12_noite_ainda_u1': 'a {n} noite do Seminário de Estruturação Patrimonial da Família está ao vivo agora no YouTube, e o acesso continua aberto.\n\nO link está no botão abaixo.'}
TXT_API.update({k.replace('_u1', '_u2'): v.replace('\n\nO link', '\n\n' + {'1hora': 'Quando chegar, escreva PRONTO no chat da transmissão.', 'comecou': 'Ao entrar, escreva CHEGUEI no chat da transmissão.', 'ainda': 'Ao entrar, escreva CHEGUEI no chat da transmissão.'}[k.split('_')[-2]] + '\n\nO link') for k, v in list(TXT_API.items())})  # u2 aprovados em Utilidade 07/12 15h57
def texto_api(i, nome='{{1}}'): return f'Olá, {nome}. Aqui é a Dra. Elaine Montenegro.\n\nAviso da sua inscrição: ' + TXT_API[API[i][2]].format(n='1ª')
def texto_grupo(i): return GRUPO[i][3].replace('{L}', L(GRUPO[i][1]))
EMAIL = {'E014': ('18:30', 'email-50', 'falta-1-hora-e'), 'E015': ('19:30', 'email-51', 'comecou-agora-e')}
SLUGS = {**{v[1]: LIVE if k != 'G030' else LIVE2 for k, v in GRUPO.items()}, **{v[3]: LIVE for v in API.values()}, 'comecou-agora-e': LIVE, 'falta-1-hora-e': LIVE}
def img(i): return f'sem_07_cpl1_{i.lower()}.jpg'  # v1 (14h, G017 saiu com ela)
# v2 (14h10, pedido do Marcos: modelos diferentes e GIF no grupo), artes2.py, gist próprio porque o antigo está no limite
V2 = 'https://gist.githubusercontent.com/marcospaulo-vss/1c89371002c9c25152b83e65431d2ef5/raw/'
def url(i): return (V2 + f'sem_07_n1v3_{i.lower()}.jpg') 
def video(i): return V2 + f'sem_07_n1v3_{i.lower()}.mp4' if i in GRUPO else None
