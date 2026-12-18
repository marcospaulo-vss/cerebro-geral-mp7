"""tipo: script · atualizado: 2026-12-17
Régua completa da Imersão HT34 (18 a 20/12) nos grupos (HT34 #2 e Turma Método Perfeito #1, pelo 0541) e na API (todos os compradores,
sócios e compradores do Método Perfeito). Pedido do Marcos 17/12 ~14h30: pré, durante e pós; o que vai ser falado; almoço, volta e
encerramento prontos para ele mandar ("eu vou falar: começamos o almoço"); nome do grupo mudando; NADA de pitch (ele manda).
Versão 2 (17/12 ~17h, pedido dele): começa hoje às 17h30 nos dois grupos, com a isenção no grupo do Método Perfeito; nome do grupo atual
"<momento> · Imersão Online Holding Total" (só no atual); mensagens mais completas; TODA mensagem com GIF, um modelo por peça; fundo novo
(grafite); API com imagem. Horários do cronograma oficial (planilha 1PqAw6t9…, abas DIA 1/2/3), sempre múltiplo de 3.
Campos: arte (GIF de todos) / arte_mp (GIF só do MP), copy / copy_mp. No MP, "e-mail da sua compra" vira "… do Método Perfeito".
Uso: python3 -I evento_regua.py --json | --artes (JSON para fonte/evento-gif/gera.js)"""
import json, sys
RODAPE = '\n\n👉 Entre agora: {LINK}\nPrimeiro acesso: e-mail da sua compra e senha *12345678*.\n\nProf. Marcio'
CK = ('\n\n👉 Faça o check-in: {LINK}\n\nSem o check-in, você não entra na sala ao vivo.\n1. Toque no link acima.\n2. Entre com o e-mail da sua compra.\n'
      '3. No primeiro acesso, a senha é *12345678*.\n4. Crie a sua senha e aceite o acordo de participante.\n\nProf. Marcio')
NOME = lambda m: m + ' · Imersão Online Holding Total'
DIA = {'18/12': 'DIA 1', '19/12': 'DIA 2', '20/12': 'DIA 3'}
def g(cod, dia, hora, peca, arte, copy, modo='AGENDA', arte_mp=None, copy_mp=None):
    return dict(cod=cod, dia=dia, hora=hora, canal='GRUPO', modo=modo, peca=peca, arte=arte, copy=copy, arte_mp=arte_mp, copy_mp=copy_mp)
def acao(cod, dia, hora, nome, modo='AGENDA'):
    return dict(cod=cod, dia=dia, hora=hora, canal='GRUPO', modo=modo, peca='AÇÃO · trocar nome: ' + nome, arte=None, copy=nome, arte_mp=None, copy_mp=None)
def api(cod, dia, hora, tpl, img, modo='AGENDA', obs=''):
    return dict(cod=cod, dia=dia, hora=hora, canal='API', modo=modo, peca='API · ' + tpl + (' · ' + obs if obs else ''), arte=None, img=img, copy=tpl)
def tela(dia, tema, sub, fs=64, prog=46, titulo='Agora, *ao vivo*'):
    return dict(cena='tela', dia=DIA[dia], tema=tema, sub=sub, fs=fs, prog=prog, titulo=titulo)
def notif(titulo, hora, notifs, botao='ENTRE AGORA', cTop=300):
    return dict(cena='notif', titulo=titulo, hora=hora, notifs=notifs, botao=botao, cTop=cTop)
def tema(cod, dia, hora, titulo, arte, copy, conv=False):
    fim = '\n\nDeixe a sua pergunta no chat da transmissão.' if conv else '\n\nDeixe a sua pergunta no chat da transmissão, eu respondo ao vivo.'
    return g(cod, dia, hora, 'Tema · ' + titulo, arte, 'Agora, ao vivo: ' + copy + fim + RODAPE)
def aov(grande, sub, botao='ENTRE AGORA', tag='AO VIVO', cor='#ff3b30', fs=120):
    return dict(cena='aovivo', grande=grande, sub=sub, botao=botao, tag=tag, cor=cor, fs=fs, seg=5)
def pausa(titulo, sub):
    return dict(cena='relogio', titulo=titulo, sub=sub, botao=None, seg=5)
def fim(titulo, itens, sub):
    return dict(cena='fim', titulo=titulo, itens=itens, sub=sub, seg=5.5)
R = [
 # ---------- HOJE · 17/12 (a partir das 17h30): pré-evento, isenção no grupo do MP ----------
 acao('g-pre-n0', '17/12', '17:27', NOME('Amanhã')),
 g('g-pre-1', '17/12', '17:27', 'Amanhã começa (ingresso)',
   dict(cena='ingresso', titulo='Amanhã, às 10h, a Imersão *começa.*', sub='Três dias comigo, ao vivo e online.', cTop=470, dias='18', linha='18, 19 e 20/12 · ao vivo', carimbo='LUGAR CONFIRMADO', carCor='#2fd07f', carFs=32, botao='FAZER O CHECK-IN'),
   'Meus amigos, amanhã, às 10h, começa a *Imersão Online Holding Total*.\n\nSão três dias comigo, ao vivo, de 18 a 20/12. Eu vou abrir o método completo da holding familiar: quem é o cliente, como montar do jeito certo, como cobrar e como transformar isso em um negócio em 2027.\n\nO seu lugar está confirmado. A entrada é pela área de membros, e ela só abre para quem fez o check-in. Leva 2 minutos.' + CK,
   arte_mp=dict(cena='ingresso', titulo='Amanhã, às 10h, a Imersão *começa.*', sub='E o seu lugar já está garantido.', cTop=470, dias='18', linha='18, 19 e 20/12 · ao vivo', nome='aluno do Método Perfeito', carimbo='ISENTO · MÉTODO PERFEITO', carCor='#ff7a1a', carFs=30, botao='FAZER O CHECK-IN'),
   copy_mp='Turma do Método Perfeito, amanhã, às 10h, começa a *Imersão Online Holding Total*.\n\nSão três dias comigo, ao vivo, de 18 a 20/12, com o método completo da holding familiar: quem é o cliente, como montar do jeito certo, como cobrar e como transformar isso em um negócio em 2027.\n\nQuem vem de fora pagou para estar lá. Vocês têm *isenção* por serem alunos do Método Perfeito: o lugar já está garantido, sem pagar nada. Só falta o check-in, que é o que abre a porta amanhã.' + CK),
 g('g-pre-2', '17/12', '18:33', 'O que você vê no Dia 1 (agenda)',
   dict(cena='agenda', titulo='O que você vê *amanhã*', rotulo='DIA 1 · SEXTA', data='18/12', cTop=290, botao='FAZER O CHECK-IN',
        itens=[['10h', 'Os 7 clientes da holding'], ['13h30', 'As 3 fases da holding'], ['14h45', 'Os bens sem ITBI'], ['16h15', 'As cláusulas que protegem'], ['18h40', '2% de imposto, não 8%']]),
   'No primeiro dia eu vou te mostrar por que holding familiar é um sistema, e não uma empresa.\n\nVocê vai conhecer os 7 tipos de cliente que pagam por uma holding, as 3 fases de uma holding, como passar os bens para a empresa sem ITBI e pelo valor da declaração de IR, as cláusulas que protegem a família e por que a mesma família pode pagar 2% de imposto em vez de 8%.\n\nTodo mundo que tem pelo menos um imóvel no Brasil é um possível cliente seu. Amanhã você entende por quê.' + CK),
 g('g-pre-3', '17/12', '19:33', 'Dia 2: do contato ao contrato (conversa)',
   dict(cena='conversa', titulo='Do contato ao *contrato*', contato='Cliente · dono de imóvel', ini='C', status='online', cTop=270, cH=540, botao='FAZER O CHECK-IN', seg=6.5,
        msgs=[['e', 'Doutor, quanto custa fazer uma holding?'], ['d', 'Antes do preço, deixa eu te mostrar quanto o inventário vai custar para a sua família.'], ['e', 'Nossa. Eu não fazia ideia.'], ['e', 'Eu quero fazer.']]),
   'Captar cliente é a coisa mais fácil do mundo. O difícil é fazer esse cliente te pagar.\n\nNo sábado, de manhã, os pulos do gato com a Dra. Elaine: comunhão universal, filhos fora do casamento, filhos menores e divórcio. Depois, holding para quem tem investimentos, com o Pedro Nery, e holding rural, com a Priscila Ziliani.\n\nÀ tarde, a contabilidade da holding com o Vitor Negrão. Em seguida eu mostro como ter clientes, do primeiro contato à contratação, e como entregar a holding com processo e IA: a calculadora do inventário, o precificador e o gerador de minutas. No fim do dia, patrimônio fora do país com o Luis Rocha.' + CK),
 g('g-pre-4', '17/12', '20:33', 'Dia 3: a holding como negócio (agenda)',
   dict(cena='agenda', titulo='E no domingo, o *negócio*', rotulo='DIA 3 · DOMINGO', data='20/12', cTop=290, botao='FAZER O CHECK-IN',
        itens=[['9h', 'A sala abre'], ['9h30', 'Sessão extra de dúvidas'], ['10h', 'Começamos'], ['10h55', 'A holding como negócio']]),
   'O domingo é o dia do quarto pilar: a holding como negócio.\n\nEu vou mostrar como montar o seu negócio de holding familiar com mentalidade de empresário, juntando advocacia, contabilidade e gestão, e o modelo em que o cliente paga todo mês para ter a família protegida.\n\nA sala abre às 9h, às 9h30 tem sessão extra de dúvidas e às 10h começamos.' + CK),
 g('g-pre-5', '17/12', '21:33', 'Check-in fácil: tela por tela no Óbvio (GIF longo, 44 s)',
   dict(cena='checkin', fonte='fonte/checkin-gif/checkin.js', titulo='Check-in no *Óbvio*'),
   'Meus amigos, fazer o check-in é mais fácil do que parece. Gravei aqui, tela por tela, exatamente o que você vai ver no Óbvio: entra com o e-mail, cria a senha, aceita o acordo, assina com o dedo e pronto.\n\nSão 2 minutos, e quem faz hoje entra direto amanhã às 10h, sem fila e sem susto. Se você já fez, confira entrando no link: se aparecer a sua área, está tudo certo.' + CK,
   copy_mp='Turma do Método Perfeito, a isenção garante o seu lugar, mas quem abre a porta amanhã é o check-in. E é mais fácil do que parece.\n\nGravei aqui, tela por tela, exatamente o que você vai ver no Óbvio: entra com o e-mail, cria a senha, aceita o acordo, assina com o dedo e pronto. São 2 minutos. Se você já fez, confira entrando no link.' + CK),
 acao('g-d1-n1', '18/12', '07:03', NOME('Dia 1')),
 g('g-pre-6', '18/12', '07:03', 'É hoje (ingresso)',
   dict(cena='ingresso', titulo='É hoje. Às 10h, *ao vivo.*', sub='A sala abre às 9h.', cTop=470, dias='18', linha='Dia 1 de 3 · ao vivo', carimbo='É HOJE', carCor='#ff3b30', carFs=44, botao='ENTRAR NA ÁREA'),
   'Bom dia! Hoje é o primeiro dia da *Imersão Online Holding Total*.\n\nA sala abre às 9h e começamos às 10h. Separe uma folha com dois lados, "Dúvidas" e "Insights": você vai usar nos três dias.\n\nAinda não fez o check-in? Faça agora, para a porta abrir às 10h.' + CK,
   arte_mp=dict(cena='ingresso', titulo='É hoje. Às 10h, *ao vivo.*', sub='A sala abre às 9h.', cTop=470, dias='18', linha='Dia 1 de 3 · ao vivo', nome='aluno do Método Perfeito', carimbo='ISENTO · É HOJE', carCor='#ff7a1a', carFs=34, botao='ENTRAR NA ÁREA'),
   copy_mp='Bom dia, turma! Hoje é o primeiro dia da *Imersão Online Holding Total*, e vocês entram com a isenção do Método Perfeito.\n\nA sala abre às 9h e começamos às 10h. Separe uma folha com dois lados, "Dúvidas" e "Insights": você vai usar nos três dias.\n\nAinda não fez o check-in? Faça agora, para a porta abrir às 10h.' + CK),
 # ---------- DIA 1 · 18/12 (cronômetro 9h, começa 10h, almoço 12h08, encerramento 19h58) ----------
 api('api-d1-01', '18/12', '08:03', 'ht34_live_hoje', 'g-pre-6'),
 g('g-d1-sala', '18/12', '09:03', 'A sala está aberta (notificação)',
   notif('A sala está *aberta*', '9:00', [['IMERSÃO HOLDING TOTAL', 'A sala está aberta', 'Começamos às 10h'], ['DIA 1', 'Separe a sua folha', 'Dúvidas de um lado, insights do outro']], 'ENTRAR NA SALA'),
   'A sala da Imersão Online Holding Total já está aberta. Começamos às 10h.\n\nEntre agora e chegue com calma: teste o som, separe uma folha com dois lados, "Dúvidas" e "Insights", e deixe o celular por perto. Hoje é o dia da base: quem é o cliente e como montar a holding do jeito certo.' + RODAPE),
 acao('g-d1-n2', '18/12', '09:51', NOME('Dia 1 · Ao vivo')),
 g('g-d1-on', '18/12', '09:57', 'Começou · Dia 1 (ao vivo)', aov('Começou', 'O primeiro dia está no ar'),
   'Começou! O primeiro dia da Imersão Online Holding Total está no ar.\n\nHoje é a base de tudo: o que é uma holding de verdade, quem paga por ela e como montar do jeito certo, do primeiro documento à proteção da família.\n\nEntre agora e escreva no chat de onde você está assistindo.' + RODAPE),
 api('api-d1-02', '18/12', '09:57', 'ht34_live_comecou', 'g-d1-on'),
 tema('g-d1-t1', '18/12', '10:57', 'Os 7 clientes que pagam por holding', tela('18/12', 'Os 7 clientes que pagam por holding', 'Quem tem um imóvel é cliente', 62),
      'os 7 tipos de cliente que pagam por uma holding familiar.\n\nTodo mundo que tem pelo menos um imóvel no Brasil é um possível cliente seu. Agora você vai ver quem são esses 7 e o que cada um precisa ouvir de você.'),
 api('api-d1-03', '18/12', '11:03', 'ht34_live_andamento', 'g-d1-t1'),
 g('g-d1-almoco', '18/12', '12:08', 'Pausa para o almoço (ele avisa)', pausa('Pausa para o *almoço*', 'Voltamos com a sessão extra de dúvidas'),
   'Pausa de 1 hora para o almoço.\n\nNa volta, são 30 minutos de sessão extra de dúvidas ao vivo, e depois eu entro nas 3 fases de uma holding. Aproveite para revisar as suas anotações e separar a pergunta que você quer fazer.\n\nProf. Marcio', 'COMANDO'),
 api('api-d1-alm', '18/12', '12:15', 'ht34_live_pausa', 'g-d1-almoco', 'COMANDO', 'pausa do almoço, pedido dele 12h12'),
 acao('g-d1-n3', '18/12', '12:08', NOME('Dia 1 · Almoço'), 'COMANDO'),
 g('g-d1-volta', '18/12', '13:08', 'Voltamos (ele avisa)', aov('Voltamos', 'Sessão extra de dúvidas no ar'),
   'Voltamos! A sessão extra de dúvidas, com a Dra. Elaine e o Bruno Couto, está no ar.\n\nDepois dela, a tarde é das 3 fases da holding, dos bens sem ITBI e das cláusulas que protegem a família. Entre agora para não perder.' + RODAPE, 'COMANDO'),
 acao('g-d1-n4', '18/12', '13:08', NOME('Dia 1 · Ao vivo'), 'COMANDO'),
 api('api-d1-04', '18/12', '13:09', 'ht34_live_retorno', 'g-d1-volta', 'COMANDO', 'junto da volta do almoço'),
 tema('g-d1-t2', '18/12', '13:27', 'As 3 fases de uma holding',
      dict(cena='agenda', titulo='Agora: as *3 fases*', rotulo='AO VIVO · DIA 1', data='HOLDING FAMILIAR', cTop=290, botao='ENTRE AGORA', itens=[['1', 'Criar a holding'], ['2', 'Passar os bens'], ['3', 'Proteger a família']]),
      'as 3 fases de uma holding, da criação da empresa à proteção da família.\n\nHolding familiar é um sistema, e não uma empresa. Quem entende as 3 fases sabe exatamente o que entregar ao cliente e em que ordem.'),
 tema('g-d1-t3', '18/12', '14:42', 'Os bens na holding sem ITBI',
      notif('Os bens, *sem ITBI*', '14:45', [['AO VIVO · DIA 1', 'Os bens na holding sem ITBI', 'E pelo valor da declaração de IR'], ['IMERSÃO HOLDING TOTAL', 'Entre na sala para acompanhar', '']]),
      'como passar os bens para a holding sem ITBI e pelo valor da declaração de imposto de renda.\n\nÉ aqui que o cliente vê, em número, quanto deixa de pagar.'),
 api('api-d1-05', '18/12', '15:27', 'ht34_live_andamento', 'g-d1-t3'),
 tema('g-d1-t4', '18/12', '16:42', 'As cláusulas que protegem a família', tela('18/12', 'As cláusulas que protegem a família', 'Quem manda, quem fica com o quê', 58, 62),
      'as cláusulas que protegem o patrimônio da família e o acordo entre os sócios: quem manda, quem fica com o quê e como alguém sai.\n\nÉ o que separa uma holding que protege de uma holding que só existe no papel.'),
 tema('g-d1-t5', '18/12', '17:42', 'Por que a holding sai mais barata',
      dict(cena='conversa', titulo='Mais *barata* que o inventário', contato='Cliente · dono de imóvel', ini='C', status='online', cTop=270, cH=520, botao='ENTRE AGORA',
           msgs=[['e', 'Holding não sai caro?'], ['d', 'Caro é o inventário. Deixa eu te mostrar a conta.'], ['e', 'Faz sentido.']]),
      'por que a holding sai muito mais barata para o cliente do que deixar tudo para o inventário.\n\nÉ a conversa que faz o cliente parar de achar caro e começar a perguntar quando começa.'),
 tema('g-d1-t6', '18/12', '18:36', '2% de imposto, e não 8%',
      dict(cena='contador', titulo='*2%* de imposto, e não 8%', sub='O estado certo para a holding', botao='ENTRE AGORA', barras=[['Estado comum', ['0%', '4%', '8%'], .9, '#5b6461'], ['Estado certo', ['0%', '1%', '2%'], .25, '#ff7a1a']]),
      'como escolher o estado certo e pagar 2% de imposto em vez de 8%.\n\nÉ a parte das técnicas avançadas, a que faz o cliente dizer "eu quero".'),
 g('g-d1-fim', '18/12', '19:58', 'Encerramento do Dia 1 (ele avisa)',
   fim('Dia 1 *concluído*', ['Os 7 clientes', 'As 3 fases', 'Os bens sem ITBI', 'As cláusulas', '2% e não 8%'], 'Amanhã: sala às 8h30, começamos às 10h'),
   'Encerramos o primeiro dia. Obrigado por cada pergunta e cada insight no chat.\n\nAmanhã, a sala abre às 8h30, às 9h30 tem sessão extra de dúvidas e às 10h começamos: os pulos do gato com a Dra. Elaine, holding rural e de investimentos, e como ter clientes.\n\nRevise a sua folha hoje à noite e traga as dúvidas.\n\nProf. Marcio', 'COMANDO'),
 api('api-d1-06', '18/12', '20:57', 'ht34_live_amanha', 'g-d1-fim'),
 acao('g-d1-n5', '18/12', '21:03', NOME('Dia 2')),
 # ---------- DIA 2 · 19/12 (cronômetro 8h30, dúvidas 9h31, conteúdo 10h, almoço 12h52, PITCH 17h04 a 18h34: nada) ----------
 g('g-d2-hoje', '19/12', '08:03', 'É hoje · Dia 2 (agenda)',
   dict(cena='agenda', titulo='Dia 2: do contato ao *contrato*', rotulo='DIA 2 · SÁBADO', data='19/12', cTop=290, botao='ENTRAR NA SALA',
        itens=[['9h30', 'Sessão extra de dúvidas'], ['10h22', 'Os pulos do gato'], ['11h22', 'Holding de investimentos'], ['12h12', 'Holding rural'], ['15h14', 'Como ter clientes']]),
   'Bom dia! Hoje é o segundo dia da Imersão Online Holding Total.\n\nDe manhã, os pulos do gato com a Dra. Elaine, holding para quem tem investimentos com o Pedro Nery e holding rural com a Priscila Ziliani. À tarde, a contabilidade da holding com o Vitor Negrão, como ter clientes e como entregar a holding com processo e IA.\n\nA sala abre às 8h30 e às 9h30 tem sessão extra de dúvidas.' + RODAPE),
 api('api-d2-01', '19/12', '08:03', 'ht34_live_hoje', 'g-d2-hoje'),
 acao('g-d2-n1', '19/12', '09:27', NOME('Dia 2 · Ao vivo')),
 g('g-d2-on', '19/12', '09:27', 'Começou · Dia 2 (ao vivo)', aov('Dia 2', 'Começamos com a sessão extra de dúvidas'),
   'Começou o segundo dia! Abrimos com a sessão extra de dúvidas, ao vivo, com a Dra. Elaine e o Osvaldo Catena.\n\nTraga a pergunta que ficou de ontem. Às 10h começamos, e logo depois vêm os pulos do gato.' + RODAPE),
 api('api-d2-02', '19/12', '09:27', 'ht34_live_comecou', 'g-d2-on'),
 tema('g-d2-t1', '19/12', '10:21', 'Os pulos do gato', tela('19/12', 'Os pulos do gato', 'Com a Dra. Elaine Montenegro', 70),
      'os pulos do gato, com a Dra. Elaine Montenegro: comunhão universal, filhos fora do casamento, filhos menores, divórcio e interditados.\n\nSão os casos que mais aparecem e os que mais assustam quem está começando.', True),
 tema('g-d2-t2', '19/12', '11:21', 'Holding para quem tem investimentos',
      notif('Holding sem *imóvel*', '11:21', [['AO VIVO · DIA 2', 'Holding para quem tem investimentos', 'Com Pedro Nery'], ['IMERSÃO HOLDING TOTAL', 'Um cliente que muita gente deixa passar', '']]),
      'holding para quem tem investimentos, com o Pedro Nery.\n\nÉ um cliente que muita gente deixa passar, e que tem cada vez mais patrimônio em aplicação.', True),
 api('api-d2-03', '19/12', '11:21', 'ht34_live_andamento', 'g-d2-t2'),
 tema('g-d2-t3', '19/12', '12:09', 'Holding rural', tela('19/12', 'Holding rural', 'Com Priscila Ziliani', 84, 55),
      'holding rural, com a Priscila Ziliani, para proteger a terra e a família do produtor.\n\nNo campo, a sucessão mal feita divide a terra e a família ao mesmo tempo.', True),
 g('g-d2-almoco', '19/12', '12:52', 'Pausa para o almoço (ele avisa)', pausa('Pausa para o *almoço*', 'Voltamos com a sessão extra de dúvidas'),
   'Pausa para o almoço.\n\nNa volta tem sessão extra de dúvidas e, à tarde, a contabilidade da holding e como ter clientes. Separe a sua pergunta.\n\nProf. Marcio', 'COMANDO'),
 acao('g-d2-n2', '19/12', '12:52', NOME('Dia 2 · Almoço'), 'COMANDO'),
 g('g-d2-volta', '19/12', '13:52', 'Voltamos (ele avisa)', aov('Voltamos', 'Sessão extra de dúvidas no ar'),
   'Voltamos! A sessão extra de dúvidas, com a Dra. Elaine e a Kadia, está no ar.\n\nA tarde de hoje é a que mais muda o seu ano: contabilidade da holding, como ter clientes e como entregar com processo e IA.' + RODAPE, 'COMANDO'),
 acao('g-d2-n3', '19/12', '13:52', NOME('Dia 2 · Ao vivo'), 'COMANDO'),
 api('api-d2-04', '19/12', '13:53', 'ht34_live_retorno', 'g-d2-volta', 'COMANDO', 'junto da volta do almoço'),
 tema('g-d2-t4', '19/12', '14:21', 'A contabilidade da holding', tela('19/12', 'A contabilidade da holding', 'Com Vitor Negrão', 62, 60),
      'a contabilidade da holding, com o Vitor Negrão.\n\nSe você é contador, esta parte é sua. Se é advogado, é o que vai te fazer trabalhar junto com o contador do cliente.', True),
 tema('g-d2-t5', '19/12', '15:12', 'Como ter clientes',
      dict(cena='conversa', titulo='Como ter *clientes*', contato='Novo contato', ini='N', status='digitando...', cTop=270, cH=520, botao='ENTRE AGORA',
           msgs=[['e', 'Vi o seu conteúdo sobre holding.'], ['e', 'Pode me explicar como funciona?'], ['d', 'Claro. Qual é o patrimônio da sua família hoje?']]),
      'como ter clientes.\n\nCaptar cliente é a coisa mais fácil do mundo. O difícil é fazer esse cliente te pagar. Agora eu mostro o caminho do primeiro contato ao contrato.'),
 api('api-d2-05', '19/12', '15:12', 'ht34_live_andamento', 'g-d2-t5'),
 tema('g-d2-t6', '19/12', '15:57', 'A holding entregue com IA', tela('19/12', 'A holding entregue com IA', 'Da primeira reunião à minuta', 62, 70),
      'como entregar a holding com processo e IA, da primeira reunião à minuta.\n\nÉ assim que o cliente sabe exatamente quando tudo termina, e que você entrega mais holdings no mesmo tempo.'),
 tema('g-d2-t7', '19/12', '16:51', 'Finalmente do lado certo',
      notif('Do *lado certo*', '16:51', [['AO VIVO · DIA 2', 'Finalmente do lado certo', 'Você advoga para quem tem a caneta'], ['IMERSÃO HOLDING TOTAL', 'Entre na sala para acompanhar', '']]),
      'por que, na holding, você finalmente está do lado certo: trabalhando para quem constrói e protege patrimônio.'),
 tema('g-d2-t8', '19/12', '18:48', 'Patrimônio fora do país', tela('19/12', 'Patrimônio fora do país', 'Com Luis Rocha', 66, 80),
      'patrimônio fora do país (offshore), com o Luis Rocha.\n\nÉ o tema que os clientes de maior patrimônio mais perguntam.', True),
 g('g-d2-fim', '19/12', '19:39', 'Encerramento do Dia 2 (ele avisa)',
   fim('Dia 2 *concluído*', ['Os pulos do gato', 'Investimentos e rural', 'A contabilidade', 'Como ter clientes', 'Processo e IA'], 'Amanhã: sala às 9h, começamos às 10h'),
   'Encerramos o segundo dia.\n\nAmanhã é o último: a sala abre às 9h, às 9h30 tem sessão extra de dúvidas e às 10h começamos. É o dia do quarto pilar: transformar a holding em negócio, com mentalidade de empresário.\n\nProf. Marcio', 'COMANDO'),
 api('api-d2-06', '19/12', '19:57', 'ht34_live_amanha', 'g-d2-fim'),
 acao('g-d2-n4', '19/12', '21:03', NOME('Dia 3')),
 # ---------- DIA 3 · 20/12 (cronômetro 9h, dúvidas 9h30, conteúdo 10h, consultoria e repitch 10h25 a 12h30: nada; encerramento 13h30) ----------
 g('g-d3-hoje', '20/12', '08:03', 'É hoje · Dia 3 (agenda)',
   dict(cena='agenda', titulo='Último dia: o *negócio*', rotulo='DIA 3 · DOMINGO', data='20/12', cTop=290, botao='ENTRAR NA SALA',
        itens=[['9h', 'A sala abre'], ['9h30', 'Sessão extra de dúvidas'], ['10h', 'Começamos'], ['10h55', 'A holding como negócio']]),
   'Bom dia! Hoje é o último dia da Imersão Online Holding Total.\n\nA sala abre às 9h, às 9h30 tem sessão extra de dúvidas e às 10h começamos. Hoje é o dia de transformar a holding em negócio, com mentalidade de empresário.' + RODAPE),
 api('api-d3-01', '20/12', '08:03', 'ht34_live_hoje', 'g-d3-hoje'),
 acao('g-d3-n1', '20/12', '09:27', NOME('Dia 3 · Ao vivo')),
 g('g-d3-on', '20/12', '09:27', 'Começou · Dia 3 (ao vivo)', aov('Dia 3', 'O último dia começou'),
   'Começou o último dia! Abrimos com a sessão extra de dúvidas, ao vivo, com a Dra. Elaine e o Marcio Schio.\n\nÉ a última sessão de dúvidas desta Imersão. Às 10h começamos.' + RODAPE),
 api('api-d3-02', '20/12', '09:27', 'ht34_live_comecou', 'g-d3-on'),
 api('api-d3-03', '20/12', '10:03', 'ht34_live_andamento', 'g-d3-on'),
 tema('g-d3-t1', '20/12', '10:54', 'Holding como negócio', tela('20/12', 'Holding como negócio', 'Com mentalidade de empresário', 70, 50),
      'como transformar a holding em um negócio, com mentalidade de empresário.\n\nEmpresário pobre, empresa rica.'),
 g('g-d3-fim', '20/12', '13:00', 'Encerramento da Imersão (ele avisa)',
   fim('Foram *3 dias* de método', ['A holding do jeito certo', 'Do contato ao contrato', 'A holding como negócio'], 'Holding é método, não improviso.'),
   'Encerramos a Imersão Online Holding Total. Obrigado por esses três dias.\n\nHolding familiar é método, não é improviso. Agora é com você.\n\nProf. Marcio', 'COMANDO'),
]
def artes():
    out = {}
    for r in R:
        if r.get('arte'): out[r['cod']] = r['arte']
        if r.get('arte_mp'): out[r['cod'] + '-mp'] = r['arte_mp']
    return out
if __name__ == '__main__' and '--json' in sys.argv: print(json.dumps(R, ensure_ascii=False, indent=1))
if __name__ == '__main__' and '--artes' in sys.argv: print(json.dumps(artes(), ensure_ascii=False, indent=1))
