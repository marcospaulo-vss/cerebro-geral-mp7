"""Monta regua-antigos.html: régua dos grupos antigos da Dra. Elaine (01 a 09/12), arte no padrão do Instagram do Seminário + legenda.
Sem vídeo e sem áudio: foto ou GIF como peça principal. Link único dos grupos antigos: o.guardioesdolegado.com.br/sem-ga.
Fotos de referencias/fotos (reduzidas na hora), logo e fonte do painel/marca. Rodar da raiz do repo: python3 -I .../monta_regua.py"""
import base64, json, os, re, subprocess, tempfile
R = os.path.dirname(os.path.abspath(__file__)); P = os.path.normpath(R + '/../../../')  # sem-07-2026-12
FOT = os.path.normpath(P + '/../referencias/fotos'); MARCA = P + '/painel/marca'
def b64(path, mime): return 'data:' + mime + ';base64,' + base64.b64encode(open(path, 'rb').read()).decode()
def foto(nome):
    out = tempfile.mkdtemp() + '/f.jpg'
    subprocess.run(['sips', '-Z', '760', '-s', 'format', 'jpeg', '-s', 'formatOptions', '68', f'{FOT}/{nome}.jpg', '--out', out], capture_output=True)
    return b64(out, 'image/jpeg')
def branco(svg):
    s = open(f'{MARCA}/{svg}').read(); s = re.sub(r'fill:\s*#[0-9a-fA-F]{6}', 'fill:#ffffff', s)
    return 'data:image/svg+xml;base64,' + base64.b64encode(s.encode()).decode()
F = {k: foto(k) for k in ('elaine_escritorio_escuro', 'elaine_sala_blazer_azul', 'elaine_estudio_sorriso_1')}
SIMB, LOGO = branco('sem-simbolo.svg'), branco('sem-horizontal.svg')
N4, N7 = b64(f'{MARCA}/neuetra-400.woff2', 'font/woff2'), b64(f'{MARCA}/neuetra-700.woff2', 'font/woff2')
LINK = 'o.guardioesdolegado.com.br/sem-ga'
# arte: tipo foto | ingresso | laranja | gif-conta | gif-amanha | cartaz
M = [
 dict(d='01/12', s='terça', h='17h00', c='GA1', fmt='Foto (cartaz do evento)', tema='Reencontro e semana de aquecimento', arte=dict(t='evento', f='elaine_estudio_sorriso_1'),
  fon="Reabertura do grupo + semana de aquecimento. Live 1 (25/11): \"Se você faltasse hoje à noite, para quem iria a sua casa?\", \"Quem decide isso não é você. É a lei\", a casa da praia prometida à filha.",
  txt="*Faz um tempo que eu não passo por aqui. E eu voltei porque esta semana é diferente.*\n\nAqui é a Dra. Elaine Montenegro. Na segunda, 07/12, às 19h30, começa o meu Seminário de Estruturação Patrimonial da Família. Garanta a sua vaga:\n👉 {L}\n\nDesde o dia 25 eu estou fazendo lives e vídeos de aquecimento. Na primeira live eu fiz uma pergunta que muita gente não conseguiu responder: se você faltasse hoje à noite, para quem iria a sua casa?\n\nQuase todo mundo responde rápido: \"para os meus filhos\". Mas quem decide não é você. É a lei. E a lei não sabe que você prometeu a casa da praia para a sua filha, nem que um dos filhos cuida de você todo dia.\n\nSe você ainda não organizou isso, não está sozinho. É o que eu mais vejo no escritório. E foi para isso que eu preparei essas três noites."),
 dict(d='02/12', s='quarta', h='11h00', c='GA2', fmt='Foto (ingresso)', tema='Live 3 · hoje 19h30', arte=dict(t='ingresso', f='elaine_sala_blazer_azul', n='03', l1='Já fiz testamento, doação ou seguro de vida:', l2='estou livre do inventário?', dia='02/12', dw='QUARTA-FEIRA'),
  fon="Vídeo 1 (26/11): a mãe no banco na segunda, \"A conta está bloqueada\", \"Como eu pago o condomínio? E o meu remédio?\". Live 3 (02/12): \"isso eu já resolvi\". \"Live gratuita\" do Instagram. Data da live 3: a confirmar.",
  txt="*\"Sinto muito, senhora. A conta está bloqueada.\"*\n\nHoje, às 19h30, tem a última live gratuita antes do meu Seminário. Quem se inscreve recebe o acesso:\n👉 {L}\n\nEu contei essa cena num vídeo desta semana. O pai faleceu na sexta. Na segunda, a mãe foi ao banco pagar as contas do mês, e a conta onde caía a aposentadoria estava travada. \"Como eu pago o condomínio? E o meu remédio?\"\n\nMuita gente acha que já protegeu a família com testamento, imóvel no nome dos filhos, seguro de vida ou conta conjunta. Hoje eu mostro, ferramenta por ferramenta, o que cada uma resolve e o que não resolve. Porque a frase mais perigosa que eu escuto no escritório é: \"isso eu já resolvi\"."),
 dict(d='03/12', s='quinta', h='11h00', c='GA3', fmt='Foto', tema='A conversa antes da virada', arte=dict(t='foto', f='elaine_sala_blazer_azul', fr='"Essa casa vai ser sua."', g='Os irmãos nunca tinham ouvido falar.'),
  fon="Vídeo 3 (03/12): a família da dona Neusa (nome inventado, história comum), a promessa da casa à caçula, a casa vendida; \"quem paga não é quem ficou calado\".",
  txt="*\"Essa casa vai ser sua, você é que cuida de mim.\"*\n\nA dona Neusa dizia isso para a filha caçula. Na segunda, 07/12, às 19h30, começa o meu Seminário. Garanta a sua vaga:\n👉 {L}\n\nQuando ela faleceu, a caçula contou da promessa. Os irmãos nunca tinham ouvido falar. \"Você está inventando.\" A casa foi dividida em quatro, porque é isso que a lei manda. A caçula não tinha dinheiro para comprar a parte dos irmãos, e a casa onde a família passava o Natal foi vendida.\n\nNome inventado, história comum. Daqui a poucas semanas a sua família vai estar reunida na mesma mesa, e quase ninguém fala desse assunto. Quem paga pelo silêncio não é quem ficou calado."),
 dict(d='04/12', s='sexta', h='11h00', c='GA4', fmt='Foto (cartaz laranja)', tema='Faltam 3 · as três noites', arte=dict(t='laranja', f='elaine_escritorio_escuro'),
  fon="Live 2 (30/11): \"Quanto o seu filho vai pagar de imposto para receber o que você deixar?\", o apartamento na Tijuca, imposto antes da partilha; vídeo 2: \"Tem filho que faz empréstimo para conseguir receber a herança do próprio pai\". Temas das noites: aba LIVES.",
  txt="*Quanto o seu filho vai pagar de imposto para receber o que você deixar?*\n\nQuase ninguém sabe. Foi o tema da live de segunda. Faltam 3 dias para o meu Seminário. Garanta a sua vaga:\n👉 {L}\n\nEssa conta não chega para você. Chega para ele. O pai deixa um apartamento na Tijuca, o dinheiro fica bloqueado no inventário, o imóvel não pode ser vendido e o imposto tem que ser pago antes. Tem filho que faz empréstimo para conseguir receber a herança do próprio pai.\n\nNas três noites eu mostro:\n1. se a sua família precisa de estruturação patrimonial;\n2. como evitar o inventário e proteger o que você construiu;\n3. a ferramenta que protege o seu patrimônio de vez."),
 dict(d='05/12', s='sábado', h='10h00', c='GA5', fmt='GIF', tema='Faltam 2 · o número no papel', arte=dict(t='gif-conta'),
  fon="1º encontro: a pessoa sai com o custo do inventário da família anotado no papel. Vídeo 2: dois meses para abrir o inventário, no meio do luto, com o dinheiro bloqueado.",
  txt="*Você sabe quanto vai custar o inventário da sua família?*\n\nNa primeira noite do Seminário, segunda, 07/12, às 19h30, você sai com esse número anotado no papel. Garanta a sua vaga:\n👉 {L}\n\nA maioria das famílias nunca fez essa conta. Não por descuido: ninguém gosta de pensar nisso. Mas o inventário tem dois meses para começar, no meio do luto, e custa caro. Imposto, cartório, advogado, certidões, escrituras que ninguém sabe onde estão. Tudo com o dinheiro da família bloqueado.\n\nSepare papel e caneta e chame quem decide com você. A gente faz essa conta junto."),
 dict(d='06/12', s='domingo', h='18h00', c='GA6', fmt='GIF', tema='Faltam 1 · chame quem decide', arte=dict(t='gif-amanha', f='elaine_estudio_sorriso_1'),
  fon="Combinados dos encontros: \"Chame quem decide com você para assistir junto\" e \"tem tela, exemplo e número\". Vídeo 3: \"Os pais não tocam no assunto para não preocupar os filhos. Os filhos não tocam no assunto para não parecer interesseiros\".",
  txt="*Amanhã começa. E eu quero que você assista acompanhado.*\n\nSegunda, terça e quarta, às 19h30, no YouTube. Ainda dá tempo de garantir a sua vaga:\n👉 {L}\n\nChame quem decide com você: marido, esposa, filhos. Os pais não tocam no assunto para não preocupar os filhos. Os filhos não tocam para não parecer interesseiros. E cada um imagina uma coisa diferente.\n\nEssas três noites são o jeito mais leve que eu conheço de começar essa conversa em casa. Assista pela TV ou pelo computador: tem tela, exemplo e número."),
 dict(d='07/12', s='segunda', h='11h00', c='GA7', fmt='Foto (cartaz)', tema='1ª noite · hoje', arte=dict(t='cartaz', f='elaine_sala_blazer_azul', n='1ª NOITE'),
  fon="1º encontro (aba LIVES e roteiro): o tamanho do problema e o custo do inventário anotado; combinados (papel e caneta, quem decide junto).",
  txt="*Hoje, às 19h30: será que a sua família precisa de estruturação patrimonial?*\n\nÉ a primeira noite do meu Seminário. A inscrição ainda está aberta:\n👉 {L}\n\nHoje eu mostro o tamanho do problema, com exemplo e número, e você sai com o custo do inventário da sua família anotado. Separe papel e caneta e chame quem decide com você."),
 dict(d='08/12', s='terça', h='11h00', c='GA8', fmt='Foto', tema='2ª noite · hoje', arte=dict(t='foto', f='elaine_escritorio_escuro', fr='Hoje, 19h30, 2ª noite:', g='evitar o inventário sem perder o controle de nada.'),
  fon="2º encontro: \"dá para evitar o inventário sem perder o controle de nada\". Instagram (carrossel): \"Segue no comando de tudo, exatamente como hoje, só que agora protegido\".",
  txt="*Hoje eu mostro como evitar o inventário sem perder o controle de nada.*\n\nSegunda noite do meu Seminário, às 19h30. Se você não estava ontem, ainda dá tempo de entrar:\n👉 {L}\n\nMuita gente adia porque tem medo de perder o que é seu. É o contrário: você segue no comando de tudo, exatamente como hoje, só que protegido."),
 dict(d='09/12', s='quarta', h='11h00', c='GA9', fmt='Foto (cartaz laranja)', tema='3ª noite · hoje', arte=dict(t='laranja-final', f='elaine_sala_blazer_azul'),
  fon="3º encontro: \"a terceira noite. A mais importante das três\". Instagram (carrossel): \"Ou você resolve isso agora, com calma e no controle, ou a sua família resolve depois, no susto e no meio de um inventário\". Sem oferta e sem preço.",
  txt="*Hoje é a noite mais importante das três.*\n\nÀs 19h30 eu mostro a ferramenta que protege o patrimônio da sua família de vez, e como começar. Garanta a sua vaga:\n👉 {L}\n\nNo fundo, tudo se resume a uma escolha: ou você resolve isso agora, com calma e no controle, ou a sua família resolve depois, no susto e no meio de um inventário."),
]
for m in M: m['txt'] = m['txt'].replace('{L}', LINK)
html = open(R + '/regua-modelo.html').read()
for k, v in (('%%N4%%', N4), ('%%N7%%', N7), ('%%SIMB%%', SIMB), ('%%LOGO%%', LOGO), ('%%FOTOS%%', json.dumps(F)), ('%%MSGS%%', json.dumps(M, ensure_ascii=False)), ('%%LINK%%', LINK)):
    html = html.replace(k, v)
assert '%%' not in html
open(R + '/regua-antigos.html', 'w').write(html); print('ok', len(html) // 1024, 'KB')
