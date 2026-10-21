---
tipo: transcricao-aula
curso: Formação - Promova Web
especialista: Luiz Eduardo Oliveira Fonseca (Promovaweb)
modulo: "05. Automação de Marketing"
submodulo: "1.04 - Automação de Campanhas do Mautic"
tag: "#F427"
message_id: 429
tamanho_mb: 155.02
atualizado: 2026-10-19
---

# #F427 18. Campanhas do Mautic (Parte 03)

- **Curso:** [[cursos/formacao-promova-web/CURSO|Formação - Promova Web (Luiz Eduardo Fonseca)]]
- **Módulo:** `05. Automação de Marketing` | **Submódulo:** `1.04 - Automação de Campanhas do Mautic`
- **Tamanho do Arquivo Original:** `155.02 MB`
- **Cérebro de Referência:** [[cerebros_referencias/Luiz_Eduardo_Promovaweb/PERFIL_E_FRAMEWORKS|Dossiê Promovaweb]]
- **Voltar ao Índice:** [[cursos/formacao-promova-web/00_INDICE_FORMACAO_PROMOVA_WEB|Índice de Aulas]]

---

## ⏱️ Transcrição Detalhada com Carimbos de Tempo

[00:00 - 00:17] Então vamos lá, né? Hoje a gente vai falar aqui sobre... Continuar falando sobre campanhas, né? E nessa terceira aula aqui eu vou mostrar alguns truques ali que o Mautic tem na campanha, que eu acho que é o que faz a campanha do Mautic ser cada vez mais poderosa, né?
[00:18 - 00:28] Pessoal, quem tiver dúvida aí pode perguntar, tá? Fica à vontade aí, tá bom? Então eu vou criar uma campanha de teste aqui e vou abrir o construtor.
[00:28 - 00:39] Então a gente já viu, né? A questão aqui da origem do contato, né? A fonte do contato da campanha. Eu posso vir aqui e criar um segmento que vai ser a minha origem.
[00:40 - 00:51] A gente viu que a questão das ações, né? Que essas ações aqui eu posso pegar uma ação, por exemplo, e mandar um e-mail para alguém. Então vou mandar um e-mail para o custódio, por exemplo.
[00:51 - 01:08] Eu vou vir aqui e vou mandar um e-mail especificamente para ele. E aí, pessoal, começa a ficar legal, né? Porque até então eu só mandar e-mail, só mandar notificação, mandar um SMS, é um sistema simples de acontecer, né?
[01:09 - 01:21] Hoje no mundo do no-code, por exemplo, que está muito popular, né? A gente percebe que está bem fácil mesmo de fazer. O MailChimp faz isso daqui. Diversos outros sistemas fazem essas campanhas.
[01:21 - 01:26] A gente considera como campanha simples, né? Ele só executa tarefas, ele não verifica nada, né?
[01:27 - 01:43] O grande lance do Maltic, o que faz o Maltic ser legal nesse sentido, é que no Maltic eu posso verificar as coisas, né? Eu posso vir no Maltic aqui, por exemplo, e verificar se o e-mail que eu mandei foi lido, ou se a pessoa clicou naquele e-mail que eu mandei, né?
[01:43 - 01:49] Que é uma outra questão também aqui de avançado, vamos dizer assim, em termos de sistema.
[01:50 - 02:06] Ah, Luiz, eu tenho aqui, eu vejo muita gente usando planilha, hoje mesmo, ontem, eu fiz uma consultoria ontem, com o rapaz que ele usa o Amazon SES, né? Ele tem a API do SES, ele monta os e-mails dele numa planilha, no Excel mesmo, literalmente assim, o corpo do e-mail é uma coluna do Excel.
[02:07 - 02:15] Então, ele mexe muito com o Excel, então, na cabeça dele, trabalhar com o Excel foi mais fácil que trabalhar com o Maltic.
[02:16 - 02:23] Então, ali ele coloca, ele cria uma nova linha, coloca lá o e-mail da pessoa, tudo, e aquilo ali start a campanha, né?
[02:23 - 02:31] Então, teoricamente, pessoal, só para fazer um disparo de um e-mail, só para fazer um disparo de um SMS, você não precisa de um sistema complexo, né?
[02:32 - 02:36] Você vai precisar de um sistema complexo na hora que você consegue, quer brincar mais ali, né?
[02:36 - 02:44] Você começa a querer montar mais aqui uma brincadeira mais interessante com a campanha, né?
[02:45 - 02:50] E é justamente nisso que eu acho que é o que tem de mais poder no Maltic, né?
[02:50 - 02:58] É o fato de você, depois que você executou uma ação, você poder vir aqui e tomar uma decisão ou verificar uma condição, né?
[02:58 - 03:01] Geralmente, a gente vai fazer condição antes de rodar uma outra ação, né?
[03:02 - 03:05] E a decisão a gente faz, geralmente, depois que executa uma ação.
[03:06 - 03:08] Mas, como eu disse, né, o Maltic tem esses canais aqui, ó.
[03:08 - 03:16] Quando eu mando, por exemplo, olha que legal, quando eu mando um e-mail, aqui nesse e-mail, eu vou ter, né, como é que eu vou dizer assim?
[03:17 - 03:20] Eu vou ter itens, links no corpo desse e-mail.
[03:21 - 03:24] Então, eu mandei um e-mail para o custódio, tinha um link lá, né?
[03:25 - 03:32] E eu quero verificar se o custódio passou por ali, se ele cumpriu aquele meu checkpoint.
[03:32 - 03:39] A gente vai ter depois na aula prática do Maltic, a gente vai mapear isso daí, a gente vai mapear essa jornada, né?
[03:39 - 03:41] Então, eu quero saber se o custódio foi lá e clicou.
[03:41 - 03:52] Eu coloquei um link e falei, olha só, gente, você que não é aluno da Universidade de Maltic, além da Universidade de Maltic, a gente vai ter ainda a Universidade N2N, né?
[03:52 - 03:56] Que são aulas também aí diárias sobre N2N, não sei o que lá.
[03:56 - 03:59] E eu quero saber se o custódio se interessou.
[03:59 - 04:03] Só o fato dele abrir o e-mail, para mim, não interessa muito.
[04:03 - 04:05] Eu quero saber se ele clicou no e-mail.
[04:06 - 04:11] Então, como eu sei que nesse e-mail que eu tenho um link, pode ser um ativo ou pode ser um link normal,
[04:12 - 04:15] eu posso vir aqui na questão de decisão e verificar.
[04:16 - 04:18] O custódio abriu o e-mail, né?
[04:18 - 04:21] A questão de abrir, a gente já conversou que tem robô que abre também, né?
[04:22 - 04:29] Só que a questão aqui é o seguinte, ele clicou em alguma coisa do e-mail ou ele baixou o ativo, né?
[04:29 - 04:31] Então, olha que legal que é isso daqui, né?
[04:31 - 04:35] Eu mandei um e-mail e eu estou vindo aqui na decisão e quero saber.
[04:35 - 04:36] Beleza, se ele abriu para mim, tanto faz.
[04:37 - 04:39] Eu quero saber se ele clicou, né?
[04:39 - 04:44] Ou tem um link lá que encaminha ele para a minha página da Universidade Maltic.
[04:44 - 04:47] Eu quero saber se o custódio foi naquele link ali.
[04:47 - 04:48] Então, eu posso vir aqui, ó.
[04:48 - 04:52] Se eu não preencher nada, o Maltic considera,
[04:52 - 04:54] como qualquer clique.
[04:54 - 04:58] Se eu tiver 10 links nesse e-mail e não preencher, que eu não limitei, né?
[04:58 - 05:00] O Maltic considera como qualquer clique.
[05:01 - 05:03] Mas eu posso vir aqui, por exemplo, e colocar, ó.
[05:03 - 05:19] Eu posso também pôr um asterisco se eu quiser aqui, né?
[05:19 - 05:21] Mas, para mim, compensa esse aqui, ó.
[05:21 - 05:24] Htp, esse ponto, barra, barra, ficou uma barra mais ali, ó.
[05:25 - 05:30] Então, se o custódio clicou nesse link aqui da Universidade Maltic,
[05:31 - 05:33] eu quero executar uma ação para ele.
[05:35 - 05:39] Então, eu mandei o e-mail e eu estou verificando esse link específico.
[05:39 - 05:40] Beleza?
[05:40 - 05:40] Até aqui, pessoal.
[05:40 - 05:42] Então, o Adonis mandou um e-mail para o custódio.
[05:42 - 05:43] O Adonis falou, ó.
[05:43 - 05:44] Eu tenho um e-mail ali.
[05:44 - 05:45] Aquele e-mail é uma armadilha.
[05:46 - 05:48] Eu quero saber se o custódio pisou nela, né?
[05:48 - 05:52] Se o custódio pisou nela, ou seja, ele clicou naquele link,
[05:52 - 05:56] eu posso vir aqui e executar uma outra ação, né?
[05:56 - 05:59] Eu posso chamar um webhook que vai criar um negócio lá,
[06:00 - 06:00] via aí no Twin, né?
[06:00 - 06:02] Criar um negócio no HubSpot.
[06:02 - 06:06] Eu posso mandar uma mensagem para o Passara e Frastin Sara.
[06:07 - 06:09] O custódio clicou naquele link, né?
[06:09 - 06:11] Entre em contato com ele aí, por exemplo, né?
[06:11 - 06:13] Então, depois que eu mando um e-mail,
[06:13 - 06:15] eu poder ter essa questão aqui, ó.
[06:15 - 06:18] De eu verificar se a pessoa clicou no link específico.
[06:18 - 06:20] Só que, pessoal, não tem valor.
[06:20 - 06:24] Não tem como, assim, a gente mensurar o poder que tem isso daqui, né?
[06:24 - 06:26] Ainda mais, né?
[06:26 - 06:28] Quem vai trabalhar a mesma campanha.
[06:28 - 06:30] A gente conversou já sobre estágios, tudo, né?
[06:31 - 06:34] Quem vai trabalhar a campanha em etapas.
[06:34 - 06:35] Então, eu vou andar, Luiz.
[06:35 - 06:37] Eu vou andar etapa por etapa.
[06:38 - 06:42] Isso aqui é uma maneira que você tem de marcar uma tag no contato, né?
[06:42 - 06:44] Dar uma pontuação para ele, né?
[06:45 - 06:47] Mandar algum outro tipo de comunicação para ele.
[06:48 - 06:50] E aqui você vai criando esse monstrinho.
[06:50 - 06:53] Esse monstrinho que a gente chama de monstrinho porque ele vai crescendo, né?
[06:54 - 06:55] E aí você fala assim, ó.
[06:55 - 06:55] Beleza.
[06:55 - 06:57] O custódio clicou, clicou.
[06:57 - 06:58] Então, eu vou vir aqui, ó.
[06:58 - 07:00] E eu vou dar uma pontuação para ele.
[07:00 - 07:05] Eu estou medindo a interação do custódio.
[07:05 - 07:08] Então, ele clicou no meu link.
[07:08 - 07:09] Beleza.
[07:09 - 07:10] Um ponto para o custódio.
[07:11 - 07:13] Além disso, eu quero vir também aqui, ó.
[07:13 - 07:14] Eu quero marcar uma tag nele.
[07:15 - 07:16] Então, eu vou vir aqui.
[07:16 - 07:17] Eu vou pôr etiqueta.
[07:18 - 07:21] E eu vou adicionar uma etiqueta no custódio, né?
[07:21 - 07:22] Por exemplo, só clicou.
[07:25 - 07:29] Universidade Maltic e-mail 1.
[07:29 - 07:32] Então, no meu e-mail 1, né?
[07:32 - 07:35] O custódio, ele interagiu ali com o meu e-mail 1.
[07:35 - 07:37] Isso aqui, pessoal, é um checkpoint, meu.
[07:37 - 07:39] Eu estou dizendo que eu vou ter vários contatos ali.
[07:39 - 07:43] Mas eu sei que tem alguns que clicaram nesse primeiro e-mail que eu mandei.
[07:44 - 07:46] Então, o custódio, ele clicou ali, né?
[07:47 - 07:48] Eu vou dar uma pontuação para ele.
[07:48 - 07:50] E eu vou adicionar uma tag para ele.
[07:52 - 07:52] Ah, não.
[07:52 - 07:53] O custódio não clicou.
[07:53 - 07:56] O custódio, em nenhum momento, ele veio aqui e ele clicou.
[07:59 - 08:00] Nesse link aqui.
[08:00 - 08:02] Então, eu vou criar uma outra ação aqui
[08:02 - 08:05] para mandar um outro e-mail para ele.
[08:06 - 08:09] Às vezes, pessoal, é comum que você venha aqui
[08:09 - 08:10] e até duplique o e-mail, né?
[08:10 - 08:13] Vou esperar um dia e vou mandar o e-mail para ele, né?
[08:13 - 08:15] É comum que você venha aqui e duplique.
[08:16 - 08:17] Isso só muda o assunto, né?
[08:17 - 08:19] Tem gente que não quer mudar a copy inteira.
[08:20 - 08:22] Eu acho legal verificar a copy inteira, né?
[08:22 - 08:25] Porque como eu não estou verificando se ele abriu ou não,
[08:25 - 08:27] eu estou considerando que ele abriu.
[08:27 - 08:29] Mas ele não se interessou, né?
[08:29 - 08:30] Então, eu vou mudar o assunto
[08:30 - 08:32] e também eu vou mudar a copy.
[08:33 - 08:35] Talvez eu vou mudar o lugar do meu call to action.
[08:35 - 08:37] Talvez eu vou mudar mais alguma coisa ali.
[08:38 - 08:40] Mas, no geral, eu quero mandar para ele
[08:40 - 08:43] uma mensagem diferente da primeira que eu mandei.
[08:44 - 08:46] Mas se você quiser mandar a mesma mensagem
[08:46 - 08:48] e só mudar o assunto,
[08:48 - 08:49] está ok também, né?
[08:49 - 08:52] É melhor do que mandar igualzinho ao anterior.
[08:52 - 08:53] Se a primeira não deu efeito,
[08:54 - 08:55] por que a segunda vai dar, né?
[08:55 - 08:58] Então, vai do seu critério aí, né?
[08:58 - 09:00] Vai do seu critério de
[09:00 - 09:01] de como que você quer
[09:01 - 09:04] realizar aí as suas comunicações.
[09:04 - 09:06] Mas, basicamente, é isso.
[09:06 - 09:08] Então, o custódio não clicou.
[09:09 - 09:10] Não, eu vou esperar um dia.
[09:11 - 09:12] E aqui, pessoal, o que acontece?
[09:13 - 09:15] Esse delay que o Maltic dá aqui, ó,
[09:15 - 09:15] de um dia,
[09:16 - 09:19] eu mandei o e-mail, né?
[09:19 - 09:19] Mandei o e-mail.
[09:20 - 09:21] Se ele clicar,
[09:21 - 09:23] não tem delay aqui, ó.
[09:23 - 09:25] Então, assim que acontecer o clique,
[09:26 - 09:28] ele vai executar essa parte verde aqui.
[09:28 - 09:30] Então, assim que a pessoa executar essa ação,
[09:31 - 09:32] ele vai cair para cá.
[09:33 - 09:34] Só que, pensa comigo,
[09:35 - 09:37] por padrão, não tem clique, né?
[09:38 - 09:40] Então, mandei um e-mail para o Adonis.
[09:41 - 09:42] O Adonis não clicou nesse e-mail ainda.
[09:42 - 09:43] Ele acabou de receber o e-mail.
[09:44 - 09:46] Como que ele seja um ninja, né, Adonis?
[09:46 - 09:47] Eu até acho que ele é,
[09:47 - 09:48] porque ele está mexendo com o Facebook,
[09:48 - 09:50] ele está explorando bem o Facebook ali,
[09:50 - 09:52] mas não é tão rápido assim.
[09:53 - 09:55] Aí, o que você faz, pessoal?
[09:56 - 09:58] Geralmente, você vem aqui e dá um tempo.
[09:58 - 09:58] Eu falo assim, olha,
[09:58 - 10:00] eu vou esperar até amanhã.
[10:01 - 10:02] Se até amanhã,
[10:03 - 10:05] nesse mesmo horário que ele recebeu o e-mail,
[10:05 - 10:07] então ele entrou agora 2h16.
[10:08 - 10:10] Mandou o e-mail para ele agora 2h16.
[10:11 - 10:15] O Maltic vai verificar até amanhã as 2h16, né?
[10:15 - 10:17] Até as 2h16,
[10:18 - 10:21] o Maltic dá a chance desse verdinho acontecer.
[10:22 - 10:24] Assim que passou as 2h16,
[10:25 - 10:26] 2h17,
[10:26 - 10:27] rodou campanha,
[10:28 - 10:29] o Maltic vem para cá já.
[10:30 - 10:31] Aí, infelizmente,
[10:31 - 10:33] essa parte aqui não pode acontecer mais.
[10:34 - 10:36] Ele vai rodar agora daqui para frente.
[10:36 - 10:36] Entendeu?
[10:37 - 10:38] Então, é importante, pessoal,
[10:38 - 10:39] ter essa noção.
[10:39 - 10:41] Uma vez que a máquina avançou,
[10:41 - 10:42] ela não volta.
[10:43 - 10:43] Então,
[10:44 - 10:44] ah, Luiz,
[10:44 - 10:45] tem como eu vim aqui
[10:45 - 10:48] e fazer, né?
[10:48 - 10:49] Dando um exemplo, né?
[10:50 - 10:50] O, o,
[10:50 - 10:52] colocar aqui 3 dias.
[10:53 - 10:55] Pode pôr 3 dias.
[10:55 - 10:55] Né?
[10:55 - 10:56] 3 dias.
[10:58 - 10:58] E aí, pessoal,
[10:58 - 10:59] o que que é legal aqui?
[10:59 - 11:00] Opa,
[11:00 - 11:01] dá um bugzinho quando você edita ali.
[11:01 - 11:02] Não,
[11:02 - 11:03] vou deixar aqui para não atrapalhar vocês.
[11:04 - 11:06] Ele vai esperar 3 dias.
[11:06 - 11:07] 3 dias,
[11:07 - 11:08] quarta, quinta e sexta.
[11:08 - 11:09] Então, até sexta-feira,
[11:10 - 11:13] se o Adonis clicar no link,
[11:14 - 11:15] vai acontecer aqui.
[11:15 - 11:17] Passou sexta-feira,
[11:17 - 11:18] Luiz,
[11:18 - 11:19] o Adonis clicou no sábado.
[11:20 - 11:21] Ele não vai vir aqui não.
[11:21 - 11:21] Ele vai continuar para cá.
[11:22 - 11:23] Beleza?
[11:23 - 11:25] Então, ele vai continuar mais a execução aqui,
[11:25 - 11:26] considerando que ele não clicou.
[11:27 - 11:27] E aqui,
[11:27 - 11:29] eu vou fazer a mesma coisa.
[11:29 - 11:30] Eu vou de novo,
[11:30 - 11:31] vim aqui,
[11:31 - 11:32] vou verificar.
[11:32 - 11:33] E agora,
[11:33 - 11:34] será que ele clicou no link?
[11:35 - 11:35] Né?
[11:35 - 11:36] E aí, pessoal,
[11:37 - 11:39] que eu acho que é legal mudar a copy,
[11:39 - 11:39] né?
[11:40 - 11:40] Porque, por exemplo,
[11:40 - 11:42] eu mandei um e-mail para o custódio
[11:42 - 11:43] e eu falei para o custódio assim,
[11:43 - 11:44] custódio, olha,
[11:44 - 11:46] tem aqui a Universidade Maltic.
[11:47 - 11:48] E eu vou explicar para ele,
[11:48 - 11:49] no texto do e-mail,
[11:50 - 11:51] o que é a Universidade Maltic.
[11:51 - 11:53] E eu vou usar esse,
[11:53 - 11:54] essa copy
[11:54 - 11:56] como material de venda,
[11:56 - 11:56] certo?
[11:57 - 11:58] Mandei lá um e-mail para ele,
[11:58 - 11:58] custódio,
[11:58 - 11:59] leu,
[11:59 - 11:59] falei lá,
[12:00 - 12:01] não gostei, não.
[12:02 - 12:03] Não achei,
[12:03 - 12:05] não me comprou.
[12:06 - 12:06] Aí,
[12:06 - 12:07] vou passar um tempinho ali,
[12:08 - 12:08] um dia,
[12:08 - 12:08] dois dias,
[12:08 - 12:09] três dias,
[12:09 - 12:10] eu vou mandar um outro e-mail para ele.
[12:11 - 12:12] Esse outro e-mail aí,
[12:12 - 12:13] eu já,
[12:13 - 12:14] o legal de você mudar a copy
[12:14 - 12:15] é que você pode mudar
[12:15 - 12:17] até o que você está oferecendo
[12:17 - 12:17] para a pessoa.
[12:18 - 12:19] E aqui eu vou falar,
[12:19 - 12:19] olha o custódio,
[12:19 - 12:20] tudo bom?
[12:20 - 12:21] Olha só,
[12:21 - 12:22] a Universidade Maltic
[12:22 - 12:23] está legal.
[12:23 - 12:24] Inclusive,
[12:24 - 12:26] eu liberei algumas aulas gratuitas
[12:26 - 12:27] para você poder ver
[12:27 - 12:27] como é que é.
[12:29 - 12:30] Então,
[12:30 - 12:31] quem sabe isso,
[12:31 - 12:32] quem sabe o custódio
[12:32 - 12:33] é uma pessoa
[12:33 - 12:35] que ele tem que ir lá e ver,
[12:35 - 12:36] ele vai lá,
[12:36 - 12:38] assiste uma parte do curso
[12:38 - 12:39] e fala,
[12:39 - 12:39] não,
[12:39 - 12:40] legal mesmo,
[12:40 - 12:42] gostei desse esquema
[12:42 - 12:43] de fazer aula com a galera ali,
[12:43 - 12:45] de galera poder perguntar,
[12:45 - 12:45] de participar,
[12:46 - 12:46] tudo,
[12:46 - 12:47] legal,
[12:47 - 12:48] legal isso aí.
[12:48 - 12:49] O curso vai guiando
[12:49 - 12:51] conforme a turma ali.
[12:52 - 12:54] Talvez isso faça o custódio comprar,
[12:54 - 12:56] mas vamos dizer que não,
[12:56 - 12:58] ele não interessou.
[12:58 - 12:59] Não foi isso
[12:59 - 13:01] que vai fazer o custódio
[13:01 - 13:02] comprar o curso ainda.
[13:02 - 13:03] Aí eu posso,
[13:03 - 13:04] eu posso de novo,
[13:04 - 13:05] mandar um outro e-mail,
[13:05 - 13:07] esperar ali mais um tempo,
[13:07 - 13:08] mandar um outro e-mail,
[13:08 - 13:09] então eu vou vir aqui,
[13:09 - 13:10] ação,
[13:10 - 13:11] enviar e-mail,
[13:12 - 13:12] então olha só,
[13:12 - 13:13] esse aqui já é a minha,
[13:13 - 13:14] ah,
[13:14 - 13:15] eu mandei e-mail aqui já,
[13:15 - 13:17] aqui já é a minha segunda copy,
[13:17 - 13:17] eu vou fazer,
[13:17 - 13:19] o custódio,
[13:19 - 13:19] dessa vez,
[13:20 - 13:20] deixa eu copiar o link aqui,
[13:21 - 13:21] ó,
[13:22 - 13:26] o custódio,
[13:26 - 13:27] ele agora,
[13:27 - 13:28] dessa vez,
[13:28 - 13:28] ele,
[13:28 - 13:30] ele clicou,
[13:30 - 13:32] vamos supor que nesse segundo e-mail,
[13:32 - 13:33] eu fiz outra copy,
[13:33 - 13:34] eu fiz outra,
[13:35 - 13:35] né,
[13:35 - 13:36] eu fiz outra,
[13:37 - 13:39] outro assunto do e-mail ali,
[13:39 - 13:40] outro e tudo diferente,
[13:41 - 13:41] e mandei para ele,
[13:41 - 13:41] falei,
[13:41 - 13:41] ó,
[13:41 - 13:43] isso aqui é uma outra peça,
[13:43 - 13:44] aqui eu mostrei uma coisa,
[13:45 - 13:46] que eu mostro totalmente diferente,
[13:46 - 13:47] para vender o mesmo produto,
[13:47 - 13:49] para poder conseguir o mesmo objetivo,
[13:49 - 13:50] que é o custódio,
[13:50 - 13:51] acessar a landing page,
[13:51 - 13:52] aqui pessoal,
[13:52 - 13:54] eu estou tentando pegar a intenção dele,
[13:55 - 13:55] né,
[13:55 - 13:56] então eu vou tentar,
[13:56 - 13:57] de diversas maneiras,
[13:58 - 13:59] fazer ele completar,
[13:59 - 14:01] aquele checkpoint meu,
[14:01 - 14:02] fazer ele acessar aquela página,
[14:03 - 14:03] né,
[14:03 - 14:04] então eu vou esperar aqui,
[14:04 - 14:04] ó,
[14:05 - 14:05] eu vou esperar,
[14:06 - 14:06] se ele clicar,
[14:06 - 14:07] né,
[14:07 - 14:08] eu vou dar o ponto para ele,
[14:09 - 14:09] então,
[14:09 - 14:10] beleza,
[14:10 - 14:11] clicou no segundo aqui,
[14:11 - 14:11] ó,
[14:11 - 14:13] eu vou dar um ponto para ele,
[14:13 - 14:15] e vou marcar a tag nele,
[14:15 - 14:17] e ó,
[14:17 - 14:18] então eu vou vir aqui,
[14:18 - 14:19] eu vou marcar a etiqueta nele,
[14:20 - 14:21] clicou,
[14:21 - 14:21] ó,
[14:22 - 14:24] só que eu não coloquei e-mail 1,
[14:25 - 14:26] se você quiser,
[14:26 - 14:26] né,
[14:27 - 14:27] assim,
[14:27 - 14:28] você pode usar como campanha 1,
[14:29 - 14:29] tudo, né,
[14:30 - 14:31] quem é muito detalhista,
[14:32 - 14:33] pode vir aqui e colocar,
[14:33 - 14:33] né,
[14:33 - 14:33] ó,
[14:34 - 14:35] clicou,
[14:37 - 14:39] universidade,
[14:40 - 14:41] malte,
[14:41 - 14:44] e-mail 02,
[14:47 - 14:47] então,
[14:47 - 14:49] eu vou estar marcando no custódio,
[14:51 - 14:53] que ele é uma pessoa do e-mail 2,
[14:54 - 14:55] Luiz,
[14:55 - 14:56] por que que eu vou fazer isso?
[14:56 - 14:57] Pelo seguinte,
[14:57 - 14:57] pessoal,
[14:57 - 14:59] o malte como uma ferramenta,
[14:59 - 15:00] para você poder conhecer as pessoas,
[15:01 - 15:01] né,
[15:01 - 15:01] então,
[15:01 - 15:02] eu quero saber,
[15:03 - 15:03] né,
[15:03 - 15:03] eu posso montar um relatório,
[15:05 - 15:05] depois,
[15:05 - 15:06] quando for um MetaBase,
[15:06 - 15:07] eu posso montar isso,
[15:07 - 15:08] eu posso até montar um segmento,
[15:09 - 15:12] para saber quantas pessoas eu convenci no primeiro e-mail,
[15:12 - 15:14] quantas pessoas eu convenci no segundo,
[15:14 - 15:16] quantas pessoas eu convenci no terceiro,
[15:16 - 15:18] eu posso usar isso para duas coisas,
[15:18 - 15:20] bem simples mesmo,
[15:20 - 15:20] assim,
[15:20 - 15:21] imaginando agora com vocês aqui,
[15:21 - 15:21] ó,
[15:22 - 15:24] eu posso saber se a minha copy está efetiva,
[15:25 - 15:25] né,
[15:25 - 15:25] então,
[15:25 - 15:26] pode ser que não,
[15:27 - 15:29] e se eu colocasse tudo no primeiro e-mail,
[15:29 - 15:29] né,
[15:30 - 15:30] pode ser,
[15:30 - 15:31] né,
[15:31 - 15:34] eu posso montar uma campanha depois e verificar isso daí,
[15:34 - 15:35] eu falo isso,
[15:35 - 15:36] o seu primeiro e-mail,
[15:36 - 15:36] eu li,
[15:36 - 15:37] li,
[15:37 - 15:37] li,
[15:37 - 15:38] não entendi,
[15:38 - 15:39] o segundo e-mail,
[15:39 - 15:40] eu entendi mais ou menos,
[15:40 - 15:41] o terceiro eu entendi,
[15:42 - 15:42] então,
[15:42 - 15:42] pode ser isso,
[15:43 - 15:43] né,
[15:43 - 15:43] então,
[15:43 - 15:44] essa é uma questão,
[15:45 - 15:46] e a segunda questão,
[15:46 - 15:47] que acontece muito,
[15:47 - 15:48] é o tempo da pessoa,
[15:49 - 15:49] né,
[15:49 - 15:50] tem gente,
[15:50 - 15:50] tem gente,
[15:50 - 15:50] pessoal,
[15:50 - 15:55] que você vai ter que ter um tempo maior de convencimento,
[15:56 - 15:56] né,
[15:56 - 15:58] tem gente que eu vou começar o curso,
[15:58 - 15:59] eu vou estar no meio do curso,
[15:59 - 15:59] eu vou falar,
[15:59 - 16:00] olha gente,
[16:00 - 16:01] já tem X horas de aula,
[16:02 - 16:03] aí o cara vai querer fazer,
[16:03 - 16:04] eu não sei,
[16:04 - 16:06] mas eu quero testar,
[16:06 - 16:07] eu quero ter a marcação,
[16:07 - 16:08] eu quero olhar o Pepe,
[16:09 - 16:10] eu olhar o Pepe lá e falar assim,
[16:10 - 16:10] nossa,
[16:10 - 16:10] olha o Pepe,
[16:10 - 16:11] o Pepe,
[16:11 - 16:12] ele comprou o curso,
[16:12 - 16:14] mas eu mandei três e-mails para ele,
[16:14 - 16:15] para ele poder comprar o curso,
[16:15 - 16:15] né,
[16:15 - 16:16] então,
[16:16 - 16:17] aí eu fiz uma outra campanha,
[16:17 - 16:18] de novo,
[16:18 - 16:20] o Pepe esperou o quinto e-mail,
[16:20 - 16:21] para ele poder comprar,
[16:22 - 16:22] então,
[16:22 - 16:24] eu consigo segmentar os meus contatos,
[16:24 - 16:27] contatos que eu consigo fazer uma compra mais impulsiva,
[16:27 - 16:31] e contatos que eu vou ter que ter um trabalho maior de vender para ele,
[16:31 - 16:31] né,
[16:31 - 16:33] que eu vou ter que fazer uma campanha um pouco maior,
[16:34 - 16:35] você conhecendo isso,
[16:35 - 16:36] conhecendo a sua base,
[16:37 - 16:39] você alinha a sua expectativa,
[16:39 - 16:40] né,
[16:40 - 16:43] eu acho que o custódio que trabalha também com campanha,
[16:43 - 16:44] o Adonis,
[16:44 - 16:44] né,
[16:44 - 16:45] que trabalha com marketing,
[16:45 - 16:45] o Pepe também,
[16:45 - 16:47] que faz aí as automações,
[16:47 - 16:48] né,
[16:48 - 16:48] ele sabe,
[16:48 - 16:49] né,
[16:49 - 16:49] assim,
[16:49 - 16:53] a pessoa tem uma expectativa,
[16:53 - 16:55] geralmente a expectativa dela não condiz com a realidade,
[16:56 - 16:57] então,
[16:57 - 16:57] se eu tenho uma base,
[16:58 - 16:59] que eu tenho que mandar cinco e-mails,
[16:59 - 17:00] para poder convencer eles,
[17:01 - 17:02] se eu tenho uma base,
[17:02 - 17:04] que eu tenho que fazer uma semana de live com eles,
[17:05 - 17:06] para o cara poder comprar o meu curso,
[17:07 - 17:07] né,
[17:07 - 17:08] eu tenho que saber disso,
[17:09 - 17:09] então,
[17:09 - 17:10] eu vou vender um novo curso,
[17:11 - 17:12] eu tenho que saber,
[17:12 - 17:12] olha,
[17:12 - 17:13] a minha base,
[17:13 - 17:15] eu tenho que fazer isso aqui,
[17:16 - 17:17] para daí eu esperar a minha,
[17:17 - 17:18] né,
[17:18 - 17:19] conseguir a venda,
[17:20 - 17:21] se eu achar que logo no primeiro e-mail,
[17:22 - 17:24] eu já vou começar a vender meu produto,
[17:24 - 17:25] vender meu curso,
[17:25 - 17:26] vender minha consultoria,
[17:26 - 17:28] e se minha base não for assim,
[17:28 - 17:29] você sabe o que é a culpa,
[17:29 - 17:30] né,
[17:30 - 17:31] a culpa do Maltic,
[17:31 - 17:32] porque ele fala,
[17:32 - 17:32] não,
[17:32 - 17:34] o Maltic não ajuda a vender,
[17:34 - 17:35] o Maltic não vende,
[17:35 - 17:36] eu já ouvi isso aí em reunião,
[17:36 - 17:36] com o Maltic,
[17:36 - 17:38] o Maltic não vende mesmo,
[17:39 - 17:40] o Maltic não é uma loja,
[17:40 - 17:40] assim,
[17:40 - 17:43] o que vai vender é a mensagem sua,
[17:43 - 17:43] né,
[17:44 - 17:44] e aí,
[17:44 - 17:44] pessoal,
[17:45 - 17:45] a gente tem que ser,
[17:46 - 17:46] de novo,
[17:46 - 17:47] o cara chato da reunião,
[17:48 - 17:49] você tem que chegar e falar assim,
[17:49 - 17:49] ó,
[17:49 - 17:50] o Maltic não vende,
[17:50 - 17:51] quem está vendendo,
[17:51 - 17:52] o vendedor ali,
[17:52 - 17:53] é esse e-mail que você mandou,
[17:54 - 17:55] isso aí não tem nada a ver com o Maltic,
[17:56 - 17:56] né,
[17:56 - 17:57] é a cópia,
[17:57 - 17:58] é o cara que escreveu,
[17:58 - 17:59] se você escreveu,
[18:00 - 18:01] se você se deu o trabalho de ler um livro,
[18:01 - 18:02] um livro ali do,
[18:03 - 18:04] do marketing de conteúdo,
[18:04 - 18:06] deu o trabalho de ler um livro do Nathanael,
[18:06 - 18:07] por exemplo,
[18:07 - 18:09] fez lá o curso do Ericko Rocha,
[18:10 - 18:13] você está entendendo como é que o mercado funciona,
[18:13 - 18:14] como que você tem que vender?
[18:15 - 18:16] Se não,
[18:16 - 18:16] não tem,
[18:16 - 18:17] não tem o que fazer,
[18:17 - 18:18] mas aqui,
[18:18 - 18:20] nesse tipo de campanha,
[18:20 - 18:22] eu consigo conhecer a minha base,
[18:23 - 18:24] eu consigo conhecer o meu contato,
[18:25 - 18:25] né,
[18:25 - 18:26] eu ter ali essa,
[18:26 - 18:27] esse feeling de como é que funciona,
[18:28 - 18:28] nossa gente,
[18:28 - 18:28] olha,
[18:29 - 18:30] para mim vender um curso,
[18:30 - 18:30] cara,
[18:30 - 18:31] eu tenho que ficar um mês,
[18:31 - 18:34] eu tenho um cliente que faz consultoria recorrente comigo,
[18:35 - 18:39] ele tem uma equipe lá que trabalha duas vezes por mês com ele,
[18:39 - 18:41] duas vezes por mês eu faço a reunião junto com essa equipe aí,
[18:42 - 18:44] e o dele é assim,
[18:44 - 18:44] né,
[18:44 - 18:46] ele trabalha com material elétrico,
[18:46 - 18:46] né,
[18:47 - 18:47] então,
[18:48 - 18:50] para vender o negócio dele,
[18:50 - 18:51] é demorado,
[18:51 - 18:52] e assim,
[18:52 - 18:53] e ele sabe,
[18:53 - 18:54] ele sabe que é demorado,
[18:55 - 18:55] então,
[18:55 - 18:56] quando ele pensa numa campanha,
[18:56 - 18:58] ele já pensa numa campanha,
[18:58 - 18:59] que vai durar uma semana,
[18:59 - 19:00] quinze dias,
[19:01 - 19:03] porque ele sabe que tem gente que compra no primeiro dia,
[19:03 - 19:04] tem gente que compra no segundo,
[19:04 - 19:06] tem gente que precisa de quinze dias para comprar,
[19:07 - 19:07] né,
[19:07 - 19:07] então,
[19:07 - 19:10] é interessante você conhecer a base,
[19:10 - 19:12] porque você alinha a sua expectativa,
[19:12 - 19:13] o Mautico pessoal,
[19:13 - 19:13] assim,
[19:14 - 19:15] tem hora que a gente tem que falar,
[19:15 - 19:15] né,
[19:16 - 19:18] eu quero que vocês virem consultores,
[19:18 - 19:18] né,
[19:18 - 19:18] mas,
[19:19 - 19:19] a gente tem que falar,
[19:19 - 19:20] o Mautico não faz milagre,
[19:21 - 19:22] não adianta rezar para ele,
[19:23 - 19:24] não faz milagre,
[19:24 - 19:25] né,
[19:25 - 19:25] assim,
[19:25 - 19:25] ele não vai,
[19:25 - 19:26] ele não vai,
[19:26 - 19:28] fazer a venda para você,
[19:28 - 19:30] o que vai fazer a venda para você,
[19:30 - 19:32] você ter uma copy boa,
[19:32 - 19:32] principalmente,
[19:33 - 19:36] e você ter conhecimento da base,
[19:36 - 19:37] e nessa daqui,
[19:37 - 19:37] ó,
[19:37 - 19:38] eu estou,
[19:38 - 19:39] de levinho,
[19:40 - 19:41] conhecendo a minha base,
[19:41 - 19:41] né,
[19:41 - 19:43] eu simplesmente tive o trabalho a mais,
[19:44 - 19:45] de vir aqui e pôr uma tag no cara,
[19:46 - 19:46] ó,
[19:46 - 19:47] eu mandei o e-mail 1 para ele,
[19:48 - 19:50] eu vim aqui e mandei uma outra tag para o cara,
[19:50 - 19:50] eu vi o e-mail 2,
[19:50 - 19:52] o cara que tiver a tag,
[19:53 - 19:54] e-mail 5,
[19:55 - 19:55] eu vou poder,
[19:56 - 19:57] eu estou marcando nesse contato,
[19:57 - 19:58] a Sarah,
[19:58 - 19:58] a Sarah demorou,
[19:59 - 20:00] a Sarah comprou através do e-mail 5,
[20:00 - 20:02] mas a Sarah virou aluno,
[20:02 - 20:03] eu vou lá olhar o perfil,
[20:03 - 20:03] dela,
[20:04 - 20:04] eu vou criar um segmento,
[20:04 - 20:06] todo mundo que é aluno,
[20:06 - 20:06] e que tem a tag,
[20:07 - 20:08] clicou no e-mail 5,
[20:08 - 20:09] né,
[20:09 - 20:11] eu vou considerar o que em relação a Sarah,
[20:11 - 20:14] a Sarah é uma pessoa que esperou 5 e-mails,
[20:14 - 20:15] para poder comprar,
[20:15 - 20:16] eu posso dizer que a Sarah,
[20:17 - 20:18] ela tem um tempo de compra maior,
[20:19 - 20:19] né,
[20:19 - 20:20] então,
[20:20 - 20:21] da Sarah,
[20:21 - 20:23] eu não posso esperar uma compra imediata,
[20:23 - 20:25] eu não posso esperar uma compra no impulso,
[20:26 - 20:26] né,
[20:26 - 20:27] talvez eu não,
[20:27 - 20:29] não possa esperar da Sarah uma venda no Black Friday,
[20:30 - 20:31] mas agora o custódio,
[20:31 - 20:32] vamos supor,
[20:32 - 20:32] o custódio,
[20:32 - 20:33] ele veio aqui logo no princípio,
[20:33 - 20:34] primeiro e-mail e já comprou,
[20:35 - 20:36] ele só tem a tag do primeiro e-mail,
[20:37 - 20:37] então,
[20:37 - 20:40] o custódio já é um cara que eu posso pôr no segmento,
[20:40 - 20:41] para fazer uma venda rápida,
[20:41 - 20:42] uma promoção,
[20:43 - 20:43] um Black Friday,
[20:43 - 20:45] uma promoção de aniversário,
[20:46 - 20:49] porque eu percebi que ele já comprou outros produtos meus,
[20:49 - 20:51] na primeira comunicação que eu fiz com ele,
[20:52 - 20:52] a Sarah não,
[20:52 - 20:53] a Sarah foi na quinta,
[20:54 - 20:54] né,
[20:54 - 20:54] então,
[20:55 - 20:56] como a minha campanha é uma campanha curta,
[20:57 - 20:58] é,
[20:58 - 20:58] eu,
[20:58 - 20:59] claro que eu vou colocar a Sarah ali,
[20:59 - 21:01] eu quero tentar vender,
[21:01 - 21:03] mas eu já tenho um alinhamento de expectativa,
[21:03 - 21:06] que talvez eu não venda para esse público aí,
[21:06 - 21:07] talvez a Sarah não compre,
[21:08 - 21:08] né,
[21:08 - 21:08] eu vou arriscar,
[21:08 - 21:10] mas o não eu já tenho,
[21:10 - 21:12] entendeu pessoal,
[21:12 - 21:12] essa questão aqui,
[21:13 - 21:13] alguma pergunta aqui,
[21:14 - 21:16] de você ir marcando os contatos,
[21:16 - 21:18] ao longo da trilha da campanha,
[21:21 - 21:22] a Donis aí,
[21:22 - 21:23] pegou a Donis,
[21:23 - 21:24] essa parte aqui da,
[21:26 - 21:27] de você ir marcando ele?
[21:28 - 21:29] Sim,
[21:29 - 21:31] é porque eu também estou fazendo outra coisa aqui,
[21:31 - 21:31] por isso que eu não estou,
[21:31 - 21:33] eu estou dividindo a atenção,
[21:34 - 21:34] tranquilo,
[21:35 - 21:36] aí pessoal,
[21:36 - 21:37] essa parte do clique,
[21:37 - 21:38] ela é legal,
[21:38 - 21:39] porque o clique,
[21:39 - 21:41] ele é uma intenção real da pessoa,
[21:42 - 21:42] como eu falei para vocês,
[21:43 - 21:43] abertura de e-mail,
[21:44 - 21:46] eu não vou ter tanta efetividade assim,
[21:46 - 21:46] né,
[21:47 - 21:48] mas além do clique,
[21:48 - 21:48] né,
[21:48 - 21:49] aqui no e-mail,
[21:49 - 21:50] eu tenho algumas,
[21:50 - 21:51] algumas outras,
[21:52 - 21:52] é,
[21:53 - 21:54] decisões aqui,
[21:54 - 21:54] ó,
[21:54 - 21:56] que eu acho que vale a pena também,
[21:56 - 21:58] a gente acabar abordando,
[21:58 - 21:59] deixa eu limpar aqui,
[21:59 - 22:00] para ficar mais fácil para vocês,
[22:00 - 22:00] ó,
[22:00 - 22:01] então eu vou ter aqui,
[22:01 - 22:01] ó,
[22:01 - 22:02] por exemplo,
[22:03 - 22:04] baixou um ativo,
[22:06 - 22:06] então,
[22:06 - 22:06] é,
[22:07 - 22:08] esse ativo aqui,
[22:08 - 22:08] né,
[22:08 - 22:09] eu posso vir aqui,
[22:09 - 22:11] baixou qualquer ativo dentro do e-mail,
[22:11 - 22:13] mas olha só o que ele escreve ali,
[22:13 - 22:13] ó,
[22:13 - 22:16] selecione os ativos referente a esse,
[22:16 - 22:17] esse disparador,
[22:18 - 22:19] se nenhum ativo for selecionado,
[22:20 - 22:22] o evento será disparado por qualquer um dos ativos,
[22:23 - 22:23] então,
[22:23 - 22:26] se eu tiver três links de ativo no meu e-mail,
[22:26 - 22:27] qualquer um dos três,
[22:28 - 22:29] ele considera aqui como verdadeiro,
[22:30 - 22:33] mas eu posso vir aqui e especificar um ativo específico,
[22:33 - 22:34] né,
[22:34 - 22:36] especificar um ativo específico,
[22:36 - 22:36] né,
[22:36 - 22:37] posso vir aqui e falar assim,
[22:37 - 22:37] ó,
[22:37 - 22:41] tem que ser o ativo de acessor a página do curso de N2N,
[22:42 - 22:42] né,
[22:42 - 22:44] se ele baixar esse ativo aqui,
[22:44 - 22:44] né,
[22:44 - 22:45] eu posso vir aqui,
[22:45 - 22:46] por exemplo,
[22:46 - 22:47] e colocar ele numa outra campanha,
[22:48 - 22:49] marcar uma pontuação para ele,
[22:50 - 22:50] então,
[22:50 - 22:51] é uma questão interessante também,
[22:51 - 22:55] você colocar esses ativos no e-mail,
[22:55 - 22:55] né,
[22:56 - 22:57] aqui,
[22:57 - 22:57] ó,
[22:57 - 23:03] o dispositivo por onde a pessoa acessou uma página,
[23:04 - 23:04] por exemplo,
[23:04 - 23:04] né,
[23:05 - 23:10] eu posso verificar se ela preencheu um formulário anteriormente,
[23:10 - 23:10] então,
[23:10 - 23:11] a pessoa entrou aqui,
[23:11 - 23:12] eu mandei o e-mail para ela,
[23:12 - 23:13] eu posso vir aqui e verificar,
[23:13 - 23:13] ó,
[23:13 - 23:16] o Luiz já preencheu um formulário de contato que eu tenho,
[23:16 - 23:19] ou o Luiz já preencheu um formulário lá que eu uso para webinar,
[23:19 - 23:20] sim,
[23:20 - 23:21] então,
[23:21 - 23:22] ele vai dar um positivo ou falso,
[23:22 - 23:23] você pode verificar isso também,
[23:24 - 23:24] né,
[23:25 - 23:26] o Mautico,
[23:26 - 23:26] pessoal,
[23:26 - 23:27] tem um módulo nele,
[23:28 - 23:30] que você pode configurar uma caixa de entrada,
[23:31 - 23:32] para poder ler respostas de e-mail,
[23:33 - 23:35] a ideia é muito boa,
[23:35 - 23:36] mas na prática,
[23:36 - 23:36] não fica legal,
[23:37 - 23:38] não fica legal pelo,
[23:38 - 23:39] não pelo corpo do Mautico,
[23:39 - 23:42] mas pelo modo como os e-mails funcionam hoje,
[23:42 - 23:44] a gente vive a era da privacidade,
[23:44 - 23:45] tem uma série de coisas aí,
[23:45 - 23:45] né,
[23:45 - 23:47] e além do mais,
[23:47 - 23:49] como a maioria das pessoas,
[23:49 - 23:51] usam Gmail e Hotmail,
[23:51 - 23:54] ou usam o Google Workspace,
[23:54 - 23:54] né,
[23:54 - 23:55] no e-mail empresarial,
[23:55 - 23:56] ou o Office 365,
[23:57 - 23:57] no e-mail corporativo,
[23:58 - 23:59] esses dois,
[24:00 - 24:01] eles mudam os cabeçalhos dos e-mails,
[24:02 - 24:02] né,
[24:02 - 24:06] então quando você receber uma resposta que vem de um desses dois,
[24:06 - 24:07] que são os mais populares,
[24:07 - 24:09] o Mautico vai conseguir identificar,
[24:10 - 24:11] então na prática mesmo,
[24:12 - 24:12] funciona muito pouco,
[24:13 - 24:13] né,
[24:13 - 24:15] eu tenho alguns clientes que usam,
[24:15 - 24:17] essa questão aqui da resposta de e-mail,
[24:17 - 24:19] mas não funciona 100%,
[24:19 - 24:19] né,
[24:19 - 24:22] eu prefiro não usar as coisas quando não são 100%,
[24:22 - 24:22] de novo,
[24:23 - 24:23] né,
[24:23 - 24:24] não é a bug do mouse,
[24:24 - 24:24] nada disso,
[24:24 - 24:26] é o modo como o mercado se adaptou,
[24:27 - 24:27] né,
[24:27 - 24:28] a ideia é muito boa,
[24:28 - 24:28] mas,
[24:29 - 24:29] né,
[24:29 - 24:30] infelizmente não,
[24:31 - 24:32] não roda legal,
[24:32 - 24:32] né,
[24:32 - 24:34] ele verifica o cabeçalho,
[24:34 - 24:36] ele verifica o e-mail que ele mandou,
[24:36 - 24:37] e ele verifica o cabeçalho,
[24:37 - 24:39] se tem aquele e-mail ali na resposta,
[24:39 - 24:39] né,
[24:40 - 24:41] mas o pessoal muda os cabeçalhos,
[24:41 - 24:42] né,
[24:42 - 24:42] então,
[24:42 - 24:44] aí quebra,
[24:44 - 24:44] né,
[24:44 - 24:44] vamos supor,
[24:44 - 24:45] quebra a verificação que ele faria,
[24:46 - 24:46] né,
[24:47 - 24:48] e eu tenho também aqui,
[24:48 - 24:48] ó,
[24:48 - 24:50] esse visitou uma página,
[24:51 - 24:51] olha lá,
[24:52 - 24:54] seleciona as páginas na quais esse disparo se aplica,
[24:55 - 24:57] se nenhuma é selecionada,
[24:57 - 24:58] a página é aplicada a qualquer página,
[24:58 - 24:59] então,
[24:59 - 25:00] se ele visitou qualquer página,
[25:01 - 25:01] aqui,
[25:01 - 25:01] né,
[25:01 - 25:02] uma landing page sua,
[25:03 - 25:05] ou uma URL específica,
[25:06 - 25:07] olha que legal que tem aqui,
[25:07 - 25:07] ó,
[25:08 - 25:09] insira o URL da página,
[25:09 - 25:10] em que você,
[25:11 - 25:13] que você colocou o pixel de rastreamento,
[25:13 - 25:13] então,
[25:13 - 25:15] eu tenho que ter o pixel no meu site,
[25:15 - 25:17] é possível usar o coringa,
[25:17 - 25:17] né,
[25:17 - 25:17] então,
[25:18 - 25:18] produto,
[25:18 - 25:18] barra,
[25:19 - 25:19] um,
[25:19 - 25:19] dois,
[25:19 - 25:19] três,
[25:19 - 25:20] coringa,
[25:20 - 25:20] né,
[25:20 - 25:21] esse coringa,
[25:21 - 25:22] esse asterisco,
[25:23 - 25:25] significa qualquer coisa depois que tiver ali,
[25:25 - 25:25] tá valendo,
[25:25 - 25:27] eu só quero verificar se é o produto um,
[25:27 - 25:27] dois,
[25:27 - 25:27] três,
[25:28 - 25:29] às vezes pode ter o tm,
[25:29 - 25:30] pode ter barra,
[25:30 - 25:31] pode ter outras coisas depois ali,
[25:31 - 25:31] né,
[25:32 - 25:33] olha lá,
[25:33 - 25:33] então,
[25:33 - 25:34] eu posso vir aqui,
[25:34 - 25:34] por exemplo,
[25:34 - 25:35] ó,
[25:35 - 25:35] e colocar,
[25:36 - 25:36] é,
[25:37 - 25:38] n8n,
[25:39 - 25:41] o que eu tô pesquisando aqui,
[25:41 - 25:43] qualquer página que o cara visitou,
[25:43 - 25:45] que tem a palavra n8n,
[25:46 - 25:46] né,
[25:46 - 25:46] então,
[25:47 - 25:47] assim,
[25:47 - 25:47] é,
[25:48 - 25:49] também é interessante,
[25:49 - 25:50] você,
[25:50 - 25:51] você verificar isso aqui,
[25:52 - 25:52] a diferença aqui,
[25:53 - 25:53] pessoal,
[25:53 - 25:54] é que esse de cima aqui,
[25:54 - 25:54] ó,
[25:55 - 25:59] eu tô verificando se ele clicou num link do meu e-mail,
[26:00 - 26:00] aqui,
[26:00 - 26:03] eu tô verificando se ele visitou alguma página,
[26:03 - 26:05] não corresponde ao e-mail que eu mandei,
[26:06 - 26:07] então,
[26:07 - 26:07] se,
[26:08 - 26:10] vamos supor que eu tô verificando aqui,
[26:10 - 26:10] ó,
[26:10 - 26:11] eu mandei o e-mail pro custódio,
[26:12 - 26:12] né,
[26:12 - 26:13] e eu vou verificar aqui,
[26:13 - 26:13] ó,
[26:13 - 26:15] o custódio já mandou,
[26:15 - 26:17] já acessou a Universidade Maltic,
[26:17 - 26:19] será que o custódio já abriu essa página?
[26:20 - 26:21] Se o custódio já abriu,
[26:21 - 26:23] eu posso mandar um e-mail pra ele,
[26:23 - 26:25] se o custódio não abriu essa página,
[26:25 - 26:28] eu não tenho um histórico aqui do custódio de acesso naquela página,
[26:28 - 26:30] eu posso mandar um outro e-mail pra ele,
[26:30 - 26:30] né,
[26:30 - 26:32] eu poderia até mesmo colocar isso aqui,
[26:33 - 26:33] né,
[26:33 - 26:33] assim,
[26:33 - 26:33] ó,
[26:33 - 26:34] eu mando o e-mail e verifico,
[26:34 - 26:34] ó,
[26:34 - 26:35] o custódio já visitou?
[26:36 - 26:36] Já.
[26:36 - 26:37] Então,
[26:37 - 26:38] eu já posso dar uma pontuação pra ele,
[26:39 - 26:39] né,
[26:39 - 26:40] no meu caso,
[26:40 - 26:41] pessoal,
[26:42 - 26:43] é legal você pensar,
[26:43 - 26:45] modelar a sua cabeça nesse sentido,
[26:45 - 26:46] às vezes,
[26:46 - 26:49] não importa por onde a pessoa clicou,
[26:50 - 26:50] né,
[26:50 - 26:53] se o custódio já visitou a página Universidade Maltic,
[26:54 - 26:54] né,
[26:54 - 26:57] por qualquer outro meio que ele foi lá e acessou essa página,
[26:58 - 26:59] e pra mim o objetivo é esse,
[26:59 - 27:01] eu quero saber se ele visitou lá.
[27:01 - 27:01] Então,
[27:02 - 27:02] eu mandei o e-mail,
[27:03 - 27:03] mas beleza,
[27:03 - 27:05] o custódio nem clicou nesse e-mail aqui,
[27:05 - 27:05] mas ele já visitou,
[27:06 - 27:07] eu posso usar esse,
[27:07 - 27:07] esse,
[27:07 - 27:08] esse,
[27:08 - 27:10] essa artimanha,
[27:10 - 27:10] né,
[27:11 - 27:11] então,
[27:11 - 27:13] o custódio clicou no link?
[27:13 - 27:14] Clicou,
[27:14 - 27:14] beleza,
[27:15 - 27:16] não clicou no link,
[27:16 - 27:18] mas ele já visitou a página anteriormente,
[27:18 - 27:19] eu posso ir incrementando,
[27:20 - 27:20] né,
[27:20 - 27:21] a minha,
[27:21 - 27:23] as minhas regras ali de negócio,
[27:23 - 27:23] né,
[27:24 - 27:24] então,
[27:24 - 27:25] isso aqui também,
[27:25 - 27:25] isso aqui,
[27:25 - 27:25] pessoal,
[27:26 - 27:27] dá um poder fantástico,
[27:28 - 27:29] eu vou dizer pra você o porquê,
[27:29 - 27:29] né,
[27:29 - 27:31] tem também um autoconsulador que eu faço,
[27:32 - 27:33] uma vez por mês,
[27:34 - 27:34] que ele,
[27:34 - 27:35] eles,
[27:35 - 27:35] eles,
[27:35 - 27:37] é uma empresa de linha de crédito,
[27:38 - 27:38] então ele,
[27:38 - 27:40] a pessoa poder obter empréstimo,
[27:41 - 27:43] então o cara tem que acessar algumas páginas específicas,
[27:43 - 27:45] uma das páginas que ele tem que acessar,
[27:45 - 27:46] é a página de termos,
[27:47 - 27:47] né,
[27:47 - 27:49] porque naquela página de termos,
[27:49 - 27:50] lá no finalzinho,
[27:50 - 27:51] tem um concordo,
[27:51 - 27:52] lá e avança,
[27:52 - 27:55] e geralmente as pessoas já param no termo,
[27:55 - 27:56] ela vê o termo,
[27:56 - 27:57] ela desiste,
[27:57 - 27:57] né,
[27:57 - 27:58] e pra ele é bom isso,
[27:59 - 27:59] ele fala,
[27:59 - 27:59] só Luiz,
[27:59 - 28:01] eu prefiro esse cara que desiste ali,
[28:01 - 28:03] porque o lead pra mim é muito caro,
[28:03 - 28:04] tem uma,
[28:04 - 28:06] depois tem uma pessoa que vai conversar com ele,
[28:07 - 28:09] então se ali o cara já viu que não serve pra ele,
[28:10 - 28:11] ele tá economizando o tempo da galera depois,
[28:12 - 28:12] né,
[28:12 - 28:13] o tempo dos seres humanos,
[28:13 - 28:13] vamos dizer assim,
[28:13 - 28:14] né,
[28:14 - 28:16] e aí ele verifica,
[28:16 - 28:16] né,
[28:16 - 28:17] nas campanhas dele,
[28:17 - 28:18] ele verifica,
[28:18 - 28:18] ó,
[28:18 - 28:20] o Luiz já acessou minha página de termos,
[28:20 - 28:21] ah,
[28:21 - 28:21] o Luiz já acessou,
[28:22 - 28:22] então beleza,
[28:22 - 28:23] então ele,
[28:23 - 28:25] ele não foi por esse e-mail aqui,
[28:25 - 28:27] mas o Luiz já pelo menos já leu esses termos aí,
[28:28 - 28:28] né,
[28:28 - 28:29] então ele continua a campanha ali,
[28:30 - 28:30] né,
[28:30 - 28:33] é claro que quando a pessoa interage com o seu e-mail,
[28:33 - 28:34] é mais rico, né,
[28:34 - 28:36] é uma coisa mais interessante,
[28:37 - 28:40] mas também é bom você vir aqui e olhar no histórico dela,
[28:40 - 28:40] né,
[28:41 - 28:42] eu mandei um e-mail pro custódio,
[28:42 - 28:44] o custódio já acessou essa página,
[28:44 - 28:47] alguma página que tá com esse e-mail anteriormente?
[28:47 - 28:48] Sim,
[28:48 - 28:50] então pra mim tá valendo também,
[28:50 - 28:50] né,
[28:50 - 28:51] lembrando que na jornada,
[28:52 - 28:52] pessoal,
[28:52 - 28:54] uma parte você quer a interação da pessoa,
[28:55 - 28:57] a outra parte você só quer o conhecimento dela,
[28:58 - 28:58] né,
[28:58 - 28:58] então,
[28:59 - 29:01] essas páginas de termos de uso,
[29:01 - 29:03] software, né,
[29:03 - 29:04] que tem que ter licença,
[29:04 - 29:05] tem que ter pré-requisito,
[29:06 - 29:08] então imagina que o Pepe vem de um software,
[29:09 - 29:10] e o Pepe quer saber assim,
[29:10 - 29:10] ó Luiz,
[29:10 - 29:11] antes de eu mandar e-mail pra esse cara aqui,
[29:11 - 29:11] ó,
[29:11 - 29:16] eu quero saber se ele já visitou a minha página que fala sobre os requisitos,
[29:16 - 29:17] é importante isso pra ele,
[29:17 - 29:19] se ele não visitou,
[29:19 - 29:20] eu vou mandar um outro e-mail,
[29:20 - 29:22] que na copy desse e-mail,
[29:23 - 29:25] eu já coloquei ali os pré-requisitos,
[29:25 - 29:25] né,
[29:26 - 29:27] agora se ele já visitou,
[29:27 - 29:29] eu quero encurtar o e-mail pra ele,
[29:29 - 29:31] e eu quero tirar essa parte do texto,
[29:32 - 29:32] então pessoal,
[29:32 - 29:34] é perfeitamente possível fazer isso,
[29:34 - 29:34] né,
[29:34 - 29:34] então,
[29:35 - 29:38] você melhora muito a experiência do seu usuário,
[29:39 - 29:41] a experiência com a sua copy,
[29:41 - 29:42] com as suas campanhas,
[29:42 - 29:45] se você já verificar o passado dele,
[29:45 - 29:45] né,
[29:45 - 29:47] e você pode verificar aqui quais são as páginas,
[29:47 - 29:48] que ele acessou,
[29:49 - 29:49] né,
[29:49 - 29:52] pra você poder eliminar às vezes um e-mail a mais ali que você quer mandar,
[29:53 - 29:54] ou até mesmo no próprio corpo do e-mail,
[29:54 - 29:56] você poder tirar ali alguns parágrafos.
[29:57 - 29:58] Beleza aqui pessoal,
[29:58 - 29:59] essa questão aqui?
[30:00 - 30:02] Algum comentário aqui em relação a,
[30:03 - 30:04] aí se visitou uma página?
[30:06 - 30:07] Tô tranquilo?
[30:08 - 30:09] Aí pessoal,
[30:09 - 30:10] o que acontece?
[30:10 - 30:11] É,
[30:11 - 30:13] a gente viu que então que temos aqui as decisões,
[30:13 - 30:13] né,
[30:14 - 30:16] o que a pessoa fez,
[30:16 - 30:16] né,
[30:16 - 30:17] o que a pessoa,
[30:17 - 30:18] como que ela interagiu
[30:18 - 30:19] com esse meu e-mail,
[30:20 - 30:21] e além das decisões,
[30:21 - 30:22] eu tenho esse vermelhinho aqui,
[30:23 - 30:23] ó,
[30:23 - 30:24] que são as condições.
[30:25 - 30:25] Então,
[30:25 - 30:26] o que é uma condição?
[30:27 - 30:28] Uma condição é baseado num valor
[30:28 - 30:31] de campo do perfil do contato.
[30:33 - 30:33] Então,
[30:33 - 30:34] olha que legal, né,
[30:34 - 30:34] então,
[30:34 - 30:36] vamos supor que eu mandei um e-mail aqui
[30:36 - 30:37] de boas-vindas,
[30:37 - 30:38] a pessoa acabou de entrar,
[30:39 - 30:39] né,
[30:39 - 30:40] na minha campanha,
[30:40 - 30:41] é,
[30:41 - 30:42] vou imaginar o seguinte,
[30:42 - 30:43] eu já tenho uma base,
[30:43 - 30:44] e nessa base,
[30:45 - 30:47] eu já tenho uma série de informações ali,
[30:47 - 30:47] né,
[30:47 - 30:48] eu já tenho,
[30:48 - 30:49] eu já tenho marcado aqui a Rose,
[30:50 - 30:50] aluno,
[30:51 - 30:51] eu já tenho,
[30:51 - 30:53] eu já tenho previamente isso.
[30:54 - 30:54] E,
[30:54 - 30:55] e eu não,
[30:55 - 30:55] assim,
[30:56 - 30:56] eu nunca
[30:56 - 30:59] me preocupei em mandar e-mail.
[31:00 - 31:00] É,
[31:00 - 31:02] essa é o caso mais cenário,
[31:02 - 31:02] eu tenho,
[31:02 - 31:03] eu tenho alguns clientes
[31:03 - 31:05] que são empresas começando mesmo,
[31:06 - 31:06] o cara,
[31:06 - 31:07] nem a base ele não tem ainda,
[31:08 - 31:08] né,
[31:08 - 31:09] os contatos ele não tem,
[31:09 - 31:10] ele vai estar formando ainda,
[31:11 - 31:12] mas a grande maioria,
[31:12 - 31:12] né,
[31:12 - 31:13] a Sara tá aqui,
[31:13 - 31:13] a Sara,
[31:13 - 31:14] a grande maioria
[31:14 - 31:17] são pessoas que já tem uma base de contato,
[31:17 - 31:18] o cara já vai fazer a importação ali,
[31:19 - 31:22] ele já vai subir os contatos.
[31:23 - 31:24] Vamos supor que nessa daí dele subir,
[31:25 - 31:26] ele subir ali os contatos,
[31:27 - 31:27] ele marcou lá,
[31:28 - 31:29] ele criou um campo boleando lá,
[31:29 - 31:30] se o cara é cliente dele ou não,
[31:30 - 31:31] né,
[31:31 - 31:33] e ele vai criar uma campanha de boas-vindas.
[31:34 - 31:35] Nessa campanha de boas-vindas,
[31:35 - 31:36] né,
[31:36 - 31:37] vamos chamar de boas-vindas,
[31:38 - 31:39] é a primeira campanha
[31:39 - 31:40] que uma pessoa entra,
[31:41 - 31:41] e ele fala assim,
[31:41 - 31:42] Luiz,
[31:42 - 31:43] eu quero fazer uma campanha de boas-vindas,
[31:43 - 31:44] mas eu já tenho cliente,
[31:44 - 31:45] já tem pessoa ali
[31:45 - 31:47] que é cliente meu há anos,
[31:47 - 31:49] e eu não queria mandar
[31:49 - 31:51] um e-mail me apresentando pra eles,
[31:52 - 31:53] porque eles já me conhecem,
[31:53 - 31:53] né,
[31:53 - 31:54] mas eu tenho uma galera
[31:54 - 31:55] que não é cliente,
[31:56 - 31:57] que não é cliente meu,
[31:57 - 31:58] mas tá na minha base,
[31:59 - 32:01] e pra essa eu quero reforçar sim,
[32:01 - 32:01] né,
[32:01 - 32:03] eu quero que ele entre na campanha ali,
[32:04 - 32:04] né,
[32:04 - 32:06] e eu quero mandar esse e-mail pra ele.
[32:07 - 32:11] É lógico que se eu for no segmento
[32:11 - 32:14] e só filtrar pessoas que não são clientes,
[32:14 - 32:15] é melhor, tá, gente?
[32:16 - 32:16] Assim,
[32:16 - 32:18] até aconselho você fazer isso.
[32:18 - 32:20] Só tem que entrar aqui na campanha
[32:20 - 32:22] quem merece estar na campanha.
[32:22 - 32:23] E como que ela merece,
[32:23 - 32:25] e aonde você faz isso?
[32:25 - 32:26] No filtro do segmento.
[32:26 - 32:28] Mas vamos supor que ele não fez, né,
[32:28 - 32:30] então tá entrando todo mundo aqui,
[32:30 - 32:31] todo mundo tá entrando aqui.
[32:32 - 32:33] E ele vai mandar esse e-mail aqui, né,
[32:33 - 32:35] ele vai disparar o e-mail aqui pra pessoa.
[32:35 - 32:36] Então ele vem aqui, ó,
[32:36 - 32:37] ele vem aqui,
[32:38 - 32:39] ele pode fazer aqui, ó,
[32:40 - 32:41] condição,
[32:42 - 32:43] condição, ó,
[32:44 - 32:45] ah, cadê aqui, ó,
[32:45 - 32:48] é valor do campo do contato.
[32:48 - 32:50] Então vamos supor que ele tem aqui,
[32:50 - 32:50] ó,
[32:50 - 32:51] ele tem um campo aqui
[32:51 - 32:53] que ele quer falar assim,
[32:53 - 32:54] ó, Luiz,
[32:54 - 32:55] eu tenho um campo boleano,
[32:55 - 32:57] é que eu não tenho campo boleano aqui,
[32:57 - 32:59] mas vamos pegar aqui um campo de pontuação
[32:59 - 33:00] e vamos ficar mais fácil de entender,
[33:00 - 33:01] vai ficar uma coisa melhor.
[33:04 - 33:05] Condição, ponto,
[33:06 - 33:07] valor do campo do contato,
[33:08 - 33:10] ponto,
[33:13 - 33:14] ó lá.
[33:15 - 33:15] Então,
[33:16 - 33:17] a pessoa entrou na campanha,
[33:18 - 33:19] eu vou fazer uma verificação aqui, ó,
[33:19 - 33:21] se a pontuação dela é igual a zero,
[33:23 - 33:24] então a minha verificação é essa, ó,
[33:24 - 33:25] entrou na, beleza,
[33:25 - 33:26] entrou uma pessoa na campanha,
[33:27 - 33:29] ela tem zero pontos,
[33:29 - 33:30] eu usei igual aqui, né,
[33:30 - 33:31] ó,
[33:31 - 33:32] então tem que ter zero pontos.
[33:33 - 33:34] Por padrão no Mount,
[33:34 - 33:35] um novo lead tem zero pontos.
[33:36 - 33:37] Eu vou poder mandar um e-mail aqui.
[33:39 - 33:39] Ah, não, Luiz,
[33:39 - 33:40] essa pessoa,
[33:40 - 33:41] ela tem um ponto,
[33:41 - 33:41] dez pontos,
[33:42 - 33:42] mil pontos,
[33:43 - 33:44] então não é igual a zero,
[33:44 - 33:45] eu posso vir pra cá.
[33:46 - 33:46] Então,
[33:46 - 33:47] na campanha,
[33:47 - 33:48] eu não posso só,
[33:48 - 33:50] não só posso obter informações
[33:50 - 33:51] se clicou,
[33:51 - 33:52] se abriu,
[33:52 - 33:54] mas eu posso olhar pro contato
[33:54 - 33:56] e de acordo com as informações
[33:56 - 33:57] do contato,
[33:57 - 33:59] eu posso continuar a minha campanha
[33:59 - 33:59] pra uma situação
[33:59 - 34:00] ou pra outra situação.
[34:01 - 34:01] Então,
[34:01 - 34:02] entrou a pessoa aqui,
[34:02 - 34:03] eu vou ver aqui, ó,
[34:03 - 34:04] a Rose,
[34:04 - 34:05] acabou de entrar a Rose
[34:05 - 34:05] na campanha aqui, ó,
[34:06 - 34:07] a Rose tem pontuação?
[34:07 - 34:08] Não,
[34:08 - 34:09] nenhuma pontuação.
[34:09 - 34:09] Então,
[34:09 - 34:11] eu vou considerar que a Rose
[34:11 - 34:11] é um novo lead.
[34:12 - 34:12] Então,
[34:12 - 34:14] eu vou mandar essa sequência
[34:14 - 34:15] de e-mails aqui pra Rose,
[34:16 - 34:17] porque ela é um novo lead,
[34:17 - 34:17] por exemplo,
[34:17 - 34:17] ó,
[34:17 - 34:18] então eu vou mandar,
[34:18 - 34:18] ó, tá,
[34:19 - 34:20] meu mouse tá ruim, gente,
[34:20 - 34:20] desculpa aí, tá?
[34:21 - 34:22] Mas eu vou ter que trocar ele aqui,
[34:22 - 34:23] acho que a pilha dele
[34:23 - 34:24] tá falhando.
[34:26 - 34:26] vai lá,
[34:26 - 34:27] então,
[34:27 - 34:28] tem zero ponto?
[34:29 - 34:29] Tem,
[34:29 - 34:30] então vai vir pra cá.
[34:30 - 34:31] Não tem zero ponto?
[34:31 - 34:33] Tem ponto positivo ou negativo,
[34:33 - 34:34] não pode ser zero.
[34:34 - 34:34] Então,
[34:34 - 34:36] eu vou mandar uma outra
[34:36 - 34:37] sequência de e-mails
[34:37 - 34:38] pra Rose.
[34:38 - 34:39] Vou vir aqui
[34:39 - 34:40] e vou mandar uma outra
[34:40 - 34:41] sequência pra ela.
[34:41 - 34:42] Eu escolhi um outro e-mail
[34:42 - 34:45] e vou pegar, pessoal,
[34:45 - 34:46] essa questão aqui
[34:46 - 34:47] de você poder usar
[34:47 - 34:48] essa questão aqui
[34:48 - 34:50] da condição aqui do lead.
[34:52 - 34:53] Ô, Luiz.
[34:53 - 34:53] Oi.
[34:54 - 34:55] Essa condição
[34:55 - 34:57] possui e-mail válido?
[34:58 - 34:58] O Maltic,
[34:58 - 35:00] ele verifica o quê?
[35:00 - 35:01] Se tem um e-mail
[35:01 - 35:02] cadastrado no contato
[35:02 - 35:06] ou se o e-mail
[35:06 - 35:07] que tá cadastrado
[35:07 - 35:08] tá cadastrado
[35:08 - 35:09] errado?
[35:09 - 35:11] O Gmail da vida?
[35:11 - 35:13] O que validação ele faz?
[35:13 - 35:14] Deixa eu avançar
[35:14 - 35:15] pra você ver aqui.
[35:15 - 35:15] Olha lá.
[35:16 - 35:18] Possui e-mail válido, né?
[35:18 - 35:19] Vamos clicar nele aqui.
[35:21 - 35:22] Aqui, ó.
[35:23 - 35:24] Tem dois tipos
[35:24 - 35:25] de validação, custódia.
[35:25 - 35:26] Lá no e-mail first,
[35:27 - 35:27] a gente também tem
[35:27 - 35:28] uma API de validação
[35:28 - 35:30] simples e a completa.
[35:30 - 35:32] A validação completa,
[35:32 - 35:34] que não é essa daqui,
[35:34 - 35:36] ela faz o seguinte,
[35:36 - 35:36] ela verifica
[35:36 - 35:38] se o domínio existe,
[35:38 - 35:39] ela faz um lookup
[35:39 - 35:40] de domínio.
[35:41 - 35:42] Então, você editou lá
[35:42 - 35:45] luisiof.com.br
[35:45 - 35:46] Ele vai verificar
[35:46 - 35:47] se esse domínio
[35:47 - 35:47] é registrado.
[35:48 - 35:48] Entendeu não?
[35:49 - 35:49] O meu caso não,
[35:49 - 35:50] é luisiof.dev,
[35:51 - 35:52] não é .com.br.
[35:52 - 35:53] Então, já vai falhar ali.
[35:54 - 35:55] Às vezes,
[35:55 - 35:56] eu tenho domínio,
[35:56 - 35:58] mas ele também verifica
[35:58 - 35:59] se tem registros
[35:59 - 36:00] do tipo MX,
[36:00 - 36:01] que são os registros
[36:01 - 36:02] que permitem
[36:02 - 36:03] a entrada de e-mails,
[36:03 - 36:03] né?
[36:03 - 36:04] Pra poder mandar um e-mail
[36:04 - 36:05] pra você poder receber esse e-mail.
[36:06 - 36:07] Então, existe domínio?
[36:07 - 36:07] Existe.
[36:08 - 36:09] Existe MX?
[36:09 - 36:11] Se tiver MX,
[36:11 - 36:12] ele considera como ok ainda.
[36:13 - 36:14] Mas se não tiver MX,
[36:15 - 36:15] ele fala,
[36:15 - 36:16] olha, não é válido
[36:16 - 36:17] porque o Luiz não tem,
[36:18 - 36:19] tem o site do Luiz,
[36:19 - 36:19] mas não tem e-mail,
[36:20 - 36:20] né?
[36:20 - 36:21] Que é o meu caso aqui, né?
[36:21 - 36:21] Eu tenho meu domínio,
[36:22 - 36:22] mas não tem e-mail nele.
[36:23 - 36:24] Então, ele faz
[36:24 - 36:25] essas duas verificações
[36:25 - 36:26] praticamente, né?
[36:26 - 36:27] Ele verifica
[36:27 - 36:28] se o domínio existe
[36:28 - 36:29] e se tem um registro MX.
[36:30 - 36:30] Entendeu?
[36:31 - 36:33] O que não quer dizer custódio
[36:33 - 36:34] nessa básica aqui, né?
[36:34 - 36:36] Que ele vai mandar um e-mail
[36:36 - 36:37] e verificar se testou.
[36:37 - 36:38] Lá no e-mail first,
[36:38 - 36:40] pra quem compra crédito lá,
[36:41 - 36:42] eu mando,
[36:42 - 36:43] eu simulo o envio pra você.
[36:44 - 36:45] Então, eu abro uma conexão
[36:45 - 36:46] com o seu servidor aí
[36:46 - 36:47] e pergunto,
[36:47 - 36:48] o custódio existe?
[36:49 - 36:50] Existe custódio aí?
[36:50 - 36:51] Existe.
[36:51 - 36:52] Então, eu falo, beleza.
[36:52 - 36:53] Se o seu servidor responder,
[36:53 - 36:54] não, não conheço nenhum custódio aqui.
[36:55 - 36:57] Aí, eu marco como balancer, né?
[36:57 - 36:58] Mas, nesse caso aqui,
[36:58 - 36:59] ele não chega a disparar nada.
[36:59 - 37:01] Ele só vai verificar se existe.
[37:01 - 37:02] Imagina esse custódio.
[37:02 - 37:03] Uma coisa é eu passar na rua
[37:03 - 37:05] e eu ver que a rua existe,
[37:05 - 37:06] beleza,
[37:06 - 37:07] e eu ver que o número
[37:07 - 37:08] da casa existe.
[37:08 - 37:08] Então, eu falo, ó,
[37:09 - 37:10] pode ser que eu consiga
[37:10 - 37:11] entregar aquela carta ali, né?
[37:11 - 37:12] Porque a rua existe
[37:12 - 37:13] e a casa existe.
[37:13 - 37:15] É diferente eu bater na porta
[37:15 - 37:15] e perguntar,
[37:15 - 37:16] o Luiz mora aí?
[37:17 - 37:17] Entendeu?
[37:18 - 37:19] Que é mais ou menos,
[37:19 - 37:20] é mais ou menos isso daí, né?
[37:20 - 37:21] É o carteiro, né?
[37:21 - 37:22] Ele deixa a carta
[37:22 - 37:23] na caixinha de correio ali.
[37:23 - 37:24] Ele faz isso.
[37:24 - 37:26] Se a pessoa mora ali mesmo,
[37:26 - 37:27] é outra história, né?
[37:28 - 37:28] Entendeu essa questão aqui
[37:28 - 37:30] do e-mail válido?
[37:30 - 37:31] Entendi.
[37:31 - 37:33] Mas já é alguma coisa, custódio.
[37:33 - 37:34] Porque, assim, ó,
[37:34 - 37:36] apesar de você não eliminar
[37:36 - 37:39] alguns tipos de bounce, né?
[37:39 - 37:40] Pelo menos esses bounces
[37:40 - 37:42] da série 5.7 lá,
[37:42 - 37:43] que é você pegar
[37:43 - 37:44] domínio inválido,
[37:45 - 37:48] não tem os registros DNS necessários,
[37:48 - 37:50] pelo menos esse, né?
[37:50 - 37:52] Você consegue eliminar
[37:52 - 37:53] logo de cara aí, né?
[37:53 - 37:54] Então, você poderia vir aqui
[37:54 - 37:54] e falar, ó,
[37:55 - 37:56] possui um e-mail válido?
[37:56 - 37:56] Possui.
[37:57 - 37:58] Então, aí sim.
[37:58 - 38:00] Aí, possui um e-mail válido?
[38:00 - 38:01] Não.
[38:01 - 38:02] Aí, de novo, né?
[38:02 - 38:04] Aí que entra a magia do N2N, né?
[38:04 - 38:06] Lá no curso do N2N tem isso aí.
[38:06 - 38:07] Quem for fazer o curso
[38:07 - 38:08] de N2N com HubSpot.
[38:09 - 38:10] Você poderia vir aqui, custódio,
[38:10 - 38:12] e abrir um ticket no HubSpot
[38:12 - 38:13] para alguém da sua equipe
[38:13 - 38:15] verificar o motivo, né?
[38:16 - 38:18] Verificar se a pessoa digitou errado,
[38:18 - 38:19] bater lá no site,
[38:19 - 38:21] ver se não tem mesmo, né?
[38:22 - 38:22] Enfim, né?
[38:23 - 38:25] Assim, tem uma ação manual,
[38:25 - 38:25] vamos dizer, né?
[38:26 - 38:27] Já é uma maneira de você
[38:27 - 38:28] automatizar até isso, né?
[38:28 - 38:28] Entrou.
[38:29 - 38:31] Tem o mínimo possível
[38:31 - 38:32] para poder receber e-mail?
[38:32 - 38:32] Tem.
[38:32 - 38:33] Não tem?
[38:33 - 38:34] Descarta o cara.
[38:34 - 38:35] Você pode até vir aqui
[38:35 - 38:36] apagar ele, se quiser, né?
[38:37 - 38:40] Ou adicionar ele aqui no...
[38:40 - 38:41] Adiciona para o não
[38:41 - 38:42] entre em contato, né?
[38:42 - 38:43] Então, se o cara...
[38:43 - 38:44] Aqui, vamos pegar o e-mail, né?
[38:44 - 38:46] Se o cara nem tem...
[38:46 - 38:47] Se ele nem tem um MX,
[38:47 - 38:48] ele nem tem esse domínio aqui,
[38:48 - 38:48] nada,
[38:48 - 38:51] ele pôs qualquer coisa lá no meu...
[38:51 - 38:52] Eu já marco direto
[38:52 - 38:53] como eu ia de contato.
[38:55 - 38:55] Pegou aqui?
[38:57 - 38:57] Entendi.
[38:58 - 38:59] Já é uma ajuda.
[38:59 - 39:00] Já, já.
[39:00 - 39:02] É, eu uso muito essa condição aí
[39:02 - 39:04] em algumas campanhas
[39:04 - 39:05] que o contato
[39:05 - 39:07] está cadastrado
[39:07 - 39:09] com o número de WhatsApp,
[39:10 - 39:11] mas não tem e-mail,
[39:11 - 39:12] aí só que eu tenho que mandar
[39:12 - 39:14] uma mensagem para ele
[39:14 - 39:15] de WhatsApp,
[39:15 - 39:15] uma de e-mail,
[39:15 - 39:17] aí eu verifico antes.
[39:17 - 39:18] Se ele não tem cadastrado,
[39:18 - 39:21] vai só a mensagem do WhatsApp.
[39:21 - 39:21] Sim.
[39:23 - 39:24] É bom dar uma...
[39:24 - 39:26] Dar uma verificadinha mesmo.
[39:26 - 39:27] Essa verificação dele
[39:27 - 39:28] que é legal.
[39:29 - 39:30] Aí, pessoal,
[39:30 - 39:32] além de eu vir aqui, né?
[39:32 - 39:32] A gente viu, então,
[39:32 - 39:33] a questão de eu verificar
[39:33 - 39:34] um campo, né?
[39:34 - 39:35] Então, eu posso pegar
[39:35 - 39:36] qualquer campo aqui, ó.
[39:37 - 39:37] Qualquer campo.
[39:38 - 39:39] O campo pessoal,
[39:39 - 39:40] os campos que tem aqui, ó.
[39:41 - 39:42] A data da última atividade, né?
[39:43 - 39:44] Alguns campos, né?
[39:44 - 39:44] Por exemplo,
[39:44 - 39:45] só esse campo aqui
[39:45 - 39:47] de data, né?
[39:47 - 39:48] Eu posso vir aqui
[39:48 - 39:49] e verificar, né?
[39:49 - 39:50] O Luiz,
[39:50 - 39:52] ele interagiu comigo
[39:52 - 39:52] nesse ano.
[39:53 - 39:54] Então, eu vou pegar
[39:54 - 39:55] do dia 1º de janeiro,
[39:55 - 39:55] que está bem oculto
[39:55 - 39:56] aqui no meu.
[39:56 - 39:57] Eita, nós.
[39:58 - 39:59] Do dia...
[39:59 - 40:00] Está no fevereiro.
[40:00 - 40:01] 1º de janeiro.
[40:02 - 40:02] Nossa, começou
[40:02 - 40:03] num sábado esse ano.
[40:04 - 40:05] Beleza, hein?
[40:06 - 40:06] Então,
[40:06 - 40:07] o Luiz,
[40:07 - 40:09] ele teve uma atividade
[40:09 - 40:10] esse ano,
[40:10 - 40:11] esse ano de 2022.
[40:11 - 40:13] O Luiz falou alguma coisa
[40:13 - 40:13] comigo?
[40:13 - 40:14] Sim.
[40:14 - 40:15] Então, eu posso
[40:15 - 40:16] startar aqui.
[40:16 - 40:17] Não, eu posso
[40:17 - 40:18] startar uma outra campanha.
[40:18 - 40:19] Eu posso pôr
[40:19 - 40:20] uma repescagem de novo, né?
[40:20 - 40:21] Eu posso adicionar ele
[40:21 - 40:23] no momento em contato
[40:23 - 40:24] e por aí vai.
[40:25 - 40:26] Alguns campos, né?
[40:26 - 40:27] Vamos pôr esses campos
[40:27 - 40:28] numéricos e campo data.
[40:29 - 40:30] Eu vou ter mais opções aqui, né?
[40:31 - 40:32] Mas campo texto
[40:32 - 40:32] também é legal, né?
[40:33 - 40:34] Do e-mail aqui, né?
[40:34 - 40:34] Quer ver?
[40:35 - 40:36] É um campo do tipo e-mail.
[40:38 - 40:40] O valor contém
[40:40 - 40:42] arroba
[40:42 - 40:44] gmail.com
[40:44 - 40:46] Então, você imagina
[40:46 - 40:48] que você montou
[40:48 - 40:49] um e-mail
[40:49 - 40:50] que para quem tem
[40:50 - 40:51] e-mail
[40:51 - 40:52] vai mandar um e-mail
[40:52 - 40:52] e para quem não tem
[40:52 - 40:53] e-mail
[40:53 - 40:53] vai mandar outro.
[40:54 - 40:55] Por que você pode
[40:55 - 40:55] fazer isso aí?
[40:55 - 40:56] Para baixar um aplicativo,
[40:56 - 40:57] por exemplo.
[40:57 - 40:58] Ah, você tem e-mail?
[40:58 - 40:58] Tem.
[40:58 - 40:59] Então, vou mandar
[40:59 - 40:59] para...
[40:59 - 41:01] Vou sugerir
[41:01 - 41:01] para você baixar
[41:01 - 41:02] para o Android,
[41:02 - 41:03] por exemplo, né?
[41:03 - 41:04] Quem tem e-mail
[41:04 - 41:06] também pode pôr no iOS aí, né?
[41:06 - 41:07] Mas dá para fazer
[41:07 - 41:07] essas verificações
[41:07 - 41:09] com o campo do contato.
[41:10 - 41:10] Beleza?
[41:10 - 41:11] Até aqui, pessoal.
[41:12 - 41:14] A gente já passou aqui, né?
[41:15 - 41:16] O possui e-mail válido.
[41:17 - 41:18] Esse aqui também é legal, ó.
[41:19 - 41:21] E esse aqui ajuda muito vocês
[41:21 - 41:22] a não sobrecarregar
[41:22 - 41:23] o Maltic, né?
[41:23 - 41:24] Principalmente.
[41:24 - 41:25] E também não sobrecarregar
[41:25 - 41:26] o contato.
[41:27 - 41:28] Então, imagina que
[41:28 - 41:29] o custódio tem
[41:29 - 41:30] três campanhas
[41:30 - 41:31] que vendem
[41:31 - 41:32] o mesmo produto.
[41:33 - 41:34] E por qualquer motivo aí,
[41:35 - 41:37] eu entrei em duas campanhas.
[41:37 - 41:38] Então, eu entrei
[41:38 - 41:38] em uma campanha
[41:38 - 41:40] e ele tem uma outra campanha
[41:40 - 41:41] também que vai mandar
[41:41 - 41:42] e-mail falando
[41:42 - 41:42] do mesmo produto.
[41:43 - 41:44] E ele fala assim,
[41:44 - 41:44] ó, Luiz,
[41:44 - 41:46] antes de começar a campanha aqui,
[41:46 - 41:46] ó,
[41:46 - 41:47] eu quero verificar.
[41:47 - 41:47] Então, ele entrou
[41:47 - 41:48] nessa campanha aqui, ó,
[41:48 - 41:49] eu quero verificar
[41:49 - 41:50] se ele já está na outra.
[41:51 - 41:53] Então, se ele já está na outra,
[41:53 - 41:54] qual campanha,
[41:54 - 41:54] custódio?
[41:54 - 41:54] Aqui, ó,
[41:54 - 41:55] campanha do WhatsApp.
[41:56 - 41:58] É, aqui, ó,
[41:58 - 41:59] posso pôr uma
[41:59 - 42:01] a data que a pessoa
[42:01 - 42:03] entrou também em tudo, né?
[42:03 - 42:04] Então, eu posso usar aqui, né?
[42:04 - 42:05] Mas vamos supor
[42:05 - 42:06] que o custódio fala assim,
[42:06 - 42:08] Luiz, se já estiver
[42:08 - 42:09] nessa campanha do WhatsApp,
[42:10 - 42:11] eu não quero fazer nada.
[42:12 - 42:13] Eu vou deixar quieto aqui, ó.
[42:13 - 42:14] Pode morrer aqui a campanha.
[42:15 - 42:16] Agora, se ele não estiver
[42:16 - 42:17] naquela campanha,
[42:17 - 42:18] aí eu vou continuar aqui.
[42:19 - 42:19] Então, é uma maneira
[42:19 - 42:20] que você tem
[42:20 - 42:21] de não sobrecarregar
[42:21 - 42:22] o seu mouse, né?
[42:22 - 42:23] Porque ele vai processar
[42:23 - 42:24] menos campanhas aí.
[42:24 - 42:26] E também não sobrecarregar
[42:26 - 42:27] os contatos, né?
[42:27 - 42:28] Se ele já está
[42:28 - 42:29] numa campanha
[42:29 - 42:30] e por algum motivo
[42:30 - 42:30] ele entrou nessa,
[42:31 - 42:32] eu quero tirar ele.
[42:32 - 42:32] Eu vou falar,
[42:32 - 42:33] ó, não vou continuar, não.
[42:33 - 42:35] Então, se ele já estiver aqui
[42:35 - 42:36] nessa campanha, né?
[42:37 - 42:38] Eu vou, né?
[42:38 - 42:39] Se ele já estiver na campanha,
[42:39 - 42:40] ele vai empotrar aqui, né?
[42:40 - 42:42] Então, eu não vou fazer nada.
[42:42 - 42:43] Se ele não estiver
[42:43 - 42:44] naquela campanha,
[42:44 - 42:45] eu vou continuar aqui.
[42:45 - 42:46] Vou mandar meus e-mails
[42:46 - 42:46] para ele.
[42:47 - 42:48] Pegaram aqui, pessoal?
[42:48 - 42:50] É uma questão legal
[42:50 - 42:51] de vocês pensarem também
[42:51 - 42:53] nesse sentido de vocês
[42:53 - 42:54] terem mais de uma campanha
[42:54 - 42:56] rodando do mesmo assunto.
[42:56 - 42:58] Se for um assunto diferente,
[42:58 - 42:59] beleza, né?
[42:59 - 43:00] A pessoa até entende.
[43:01 - 43:01] Agora, imagina eu montar
[43:01 - 43:02] três campanhas
[43:02 - 43:03] da Universidade de Maltic.
[43:04 - 43:06] E, por exemplo,
[43:06 - 43:07] eu vou montar uma campanha
[43:07 - 43:09] para quem é aluno antigo,
[43:09 - 43:10] o custódio entra.
[43:10 - 43:11] Eu vou montar uma campanha
[43:11 - 43:13] para quem fez curso comigo
[43:13 - 43:13] no ano passado,
[43:14 - 43:15] o custódio também entra.
[43:16 - 43:17] E eu vou montar uma campanha
[43:17 - 43:18] para pessoas que participaram
[43:18 - 43:19] dos meus webinars,
[43:20 - 43:21] o custódio também entra.
[43:21 - 43:23] Já pensou se cada campanha
[43:23 - 43:24] dessa manda cinco e-mails,
[43:24 - 43:25] o custódio vai receber
[43:25 - 43:25] quinze e-mails
[43:25 - 43:28] falando do mesmo curso?
[43:28 - 43:29] De duas ou uma.
[43:30 - 43:30] Ou ele compra
[43:30 - 43:31] para que ele não aguenta mais
[43:31 - 43:32] na custódio.
[43:32 - 43:33] Pelo amor de Deus, Luiz,
[43:33 - 43:34] eu vou comprar isso aqui,
[43:34 - 43:35] mas não fala mais comigo.
[43:35 - 43:35] Entendeu?
[43:37 - 43:38] Brincadeira, né?
[43:38 - 43:39] Que não vai acontecer isso,
[43:39 - 43:40] mas a chance que tem
[43:40 - 43:41] dele apertar um botãozinho
[43:41 - 43:42] spam lá,
[43:42 - 43:44] ou ele até sair da lista,
[43:44 - 43:45] é enorme.
[43:45 - 43:46] Então,
[43:47 - 43:47] pensar bem nisso,
[43:47 - 43:47] gente.
[43:47 - 43:49] Se vocês têm várias campanhas
[43:49 - 43:50] que estão atuando
[43:50 - 43:51] com partes específicas
[43:51 - 43:52] da base,
[43:52 - 43:54] com copies específicas,
[43:54 - 43:55] está tudo muito bonitinho.
[43:56 - 43:57] Você só verifica
[43:57 - 43:58] isso aqui.
[43:58 - 43:59] O Luiz já está
[43:59 - 44:00] numa campanha dessas?
[44:01 - 44:01] Tá.
[44:01 - 44:01] Então,
[44:01 - 44:03] não vou continuar aqui com ele.
[44:04 - 44:05] Deixa ele quietinho lá.
[44:06 - 44:07] Beleza?
[44:07 - 44:07] Aqui, pessoal.
[44:08 - 44:11] E tem também
[44:11 - 44:12] o caso, né?
[44:13 - 44:14] O caso contrário aqui.
[44:15 - 44:16] Vamos supor
[44:16 - 44:20] que eu entrei aqui, né?
[44:20 - 44:21] Entrei aqui nessa
[44:21 - 44:22] campanha.
[44:23 - 44:24] E essa campanha,
[44:24 - 44:25] ela tem um pré-requisito.
[44:26 - 44:27] Então,
[44:27 - 44:28] eu vou verificar aqui, ó.
[44:28 - 44:29] O Luiz,
[44:29 - 44:32] ele já participou
[44:33 - 44:34] dessa campanha aqui?
[44:35 - 44:35] Não.
[44:36 - 44:37] Não participou
[44:37 - 44:38] dessa campanha aqui.
[44:38 - 44:39] Dessa campanha
[44:39 - 44:40] do WhatsApp.
[44:41 - 44:41] Então,
[44:41 - 44:42] eu posso vir aqui, ó.
[44:43 - 44:45] E continuar aqui
[44:45 - 44:46] e colocar o Luiz
[44:46 - 44:47] na campanha.
[44:47 - 44:48] Aqui, no caso,
[44:48 - 44:48] não, né?
[44:48 - 44:49] Luiz não participou
[44:49 - 44:50] da campanha do WhatsApp,
[44:50 - 44:51] eu posso vir aqui e falar,
[44:51 - 44:51] não,
[44:52 - 44:52] então, beleza.
[44:52 - 44:52] Então,
[44:52 - 44:54] eu vou colocar ele
[44:54 - 44:55] na campanha do WhatsApp.
[44:56 - 44:57] E acontece muito isso também.
[44:58 - 44:59] de pessoas que fazem campanhas
[44:59 - 45:01] só de verificação, né?
[45:01 - 45:02] Então,
[45:02 - 45:03] essa campanha do WhatsApp
[45:03 - 45:05] vai mandar mais uma série
[45:05 - 45:06] de e-mails também,
[45:06 - 45:07] mas eu posso ficar fazendo
[45:07 - 45:08] essa jogadinha,
[45:08 - 45:09] verificar, né?
[45:09 - 45:10] Ah, o Luiz acessou aqui?
[45:11 - 45:11] Acessou?
[45:11 - 45:12] O Luiz acessou ali?
[45:12 - 45:12] Não.
[45:12 - 45:13] Ah, então eu vou colocar ele também.
[45:14 - 45:14] E aí eu venho aqui
[45:14 - 45:16] e continuo com a minha campanha, né?
[45:16 - 45:17] Continuo normal a minha campanha.
[45:18 - 45:19] Mas é uma coisa interessante
[45:19 - 45:19] de fazer, tá, gente?
[45:19 - 45:19] Sim,
[45:20 - 45:21] por consistência.
[45:22 - 45:22] Então,
[45:22 - 45:23] imagina que eu entrou
[45:23 - 45:24] um lead aqui,
[45:25 - 45:25] antes de eu falar
[45:25 - 45:26] para ele
[45:26 - 45:27] da Universidade de Maltic,
[45:28 - 45:28] eu vou verificar,
[45:29 - 45:30] ele já participou
[45:30 - 45:30] de algum webinar?
[45:31 - 45:31] Não.
[45:31 - 45:31] Então,
[45:31 - 45:32] eu vou pôr
[45:32 - 45:32] em uma campanha
[45:32 - 45:33] aqui do webinar meu também.
[45:34 - 45:34] Então,
[45:34 - 45:35] eu vou mandar um e-mail
[45:35 - 45:35] para ele do webinar,
[45:35 - 45:36] também vou mandar um e-mail
[45:36 - 45:38] para a Universidade de Maltic
[45:38 - 45:39] para reforçar ali.
[45:40 - 45:41] Beleza, pessoal?
[45:41 - 45:42] Essa parte aqui
[45:42 - 45:43] da campanha?
[45:46 - 45:46] Aqui,
[45:46 - 45:47] eu tenho também
[45:47 - 45:48] o dispositivo.
[45:48 - 45:49] Ô, Luiz,
[45:49 - 45:52] mas se dessas campanhas
[45:52 - 45:53] que ele já passou,
[45:53 - 45:54] se eu for desligando
[45:54 - 45:55] a campanha lá
[45:55 - 46:00] para aliviar o Maltic,
[46:00 - 46:02] ele não vai funcionar
[46:02 - 46:02] isso aí, né?
[46:03 - 46:04] Que ele já passou,
[46:05 - 46:05] ele considera
[46:05 - 46:06] não poder apagar a campanha.
[46:07 - 46:09] Mas se ela estiver desativada,
[46:09 - 46:10] ele considera?
[46:10 - 46:10] Considera.
[46:11 - 46:12] Considera,
[46:12 - 46:13] porque tem um registro
[46:13 - 46:15] da pessoa lá na campanha
[46:15 - 46:15] pelo ID dela.
[46:16 - 46:16] Ah, tá,
[46:16 - 46:17] ele verifica pelo ID,
[46:17 - 46:18] ele não verifica
[46:18 - 46:19] pelo status da campanha,
[46:19 - 46:19] tá?
[46:19 - 46:20] Beleza.
[46:21 - 46:21] Então,
[46:21 - 46:22] mesmo que a campanha
[46:22 - 46:23] já acabou,
[46:23 - 46:24] você já desabilitou ela,
[46:25 - 46:25] dá para você verificar
[46:25 - 46:26] isso aí,
[46:26 - 46:27] se ele passou um dia
[46:27 - 46:27] por lá,
[46:27 - 46:27] entendeu?
[46:30 - 46:30] Beleza?
[46:33 - 46:33] Jóia.
[46:33 - 46:34] Aí, pessoal,
[46:34 - 46:35] eu tenho aqui
[46:35 - 46:36] essa questão do dispositivo,
[46:36 - 46:37] que é legal também,
[46:37 - 46:37] que assim,
[46:38 - 46:40] a gente tem muito cliente
[46:40 - 46:41] que é software, né?
[46:42 - 46:43] E o cara quer saber,
[46:43 - 46:43] vamos supor,
[46:44 - 46:45] o custódio,
[46:45 - 46:46] ele navega num desktop?
[46:47 - 46:48] O que é um desktop, né?
[46:48 - 46:50] Um tipo de dispositivo desktop?
[46:50 - 46:51] É um dispositivo,
[46:52 - 46:54] um Windows, né?
[46:54 - 46:55] Um macOS,
[46:55 - 46:56] eles chamam de desktop, né?
[46:57 - 46:57] Não necessariamente
[46:57 - 46:58] é um notebook, né?
[46:58 - 46:59] Um notebook que acho
[46:59 - 47:00] que ele não vai ter aqui
[47:00 - 47:03] a questão do notebook, né?
[47:03 - 47:03] Ele vai considerar
[47:03 - 47:04] como um desktop mesmo,
[47:04 - 47:05] mas é um computador, né?
[47:06 - 47:06] Ah,
[47:07 - 47:07] o Adonis,
[47:07 - 47:09] ele navega só em smartphone?
[47:10 - 47:11] Ou ele também navega em tablet?
[47:12 - 47:13] Eu uso o tablet mesmo, né?
[47:13 - 47:14] Nem tá aqui o meu tablet,
[47:14 - 47:16] mas eu uso um tablet mesmo,
[47:16 - 47:17] um da Samsung, né?
[47:17 - 47:18] Eu gosto muito
[47:18 - 47:20] de navegar por ele.
[47:20 - 47:21] No celular,
[47:21 - 47:22] é mais e-mail
[47:22 - 47:24] e as conversas, né?
[47:24 - 47:26] Mas eu evito o máximo
[47:26 - 47:27] de ficar sentado aqui na cadeira.
[47:28 - 47:29] Mas assim,
[47:29 - 47:30] eu entraria nesses dois aqui, ó.
[47:30 - 47:31] Então,
[47:31 - 47:32] a Rosa fala assim, ó,
[47:32 - 47:33] Luiz,
[47:34 - 47:35] eu quero saber
[47:35 - 47:36] se o custódio,
[47:36 - 47:37] se o custódio estiver navegando
[47:37 - 47:38] num smartphone
[47:38 - 47:40] ou num tablet.
[47:41 - 47:41] Aqui, né?
[47:42 - 47:43] O que mais que tem aqui?
[47:43 - 47:43] Beleza,
[47:43 - 47:43] só isso aqui mesmo.
[47:44 - 47:45] Eu quero mandar,
[47:45 - 47:47] eu tô considerando, né?
[47:47 - 47:48] Se ele tem,
[47:49 - 47:49] tá navegando aqui,
[47:50 - 47:51] vou dar um exemplo só.
[47:52 - 47:52] Meus pais
[47:52 - 47:54] só navegam na internet
[47:54 - 47:54] num PC.
[47:55 - 47:57] Eles dificilmente usam
[47:57 - 47:58] o Chrome no celular.
[47:58 - 47:59] Eu já tentei
[47:59 - 48:00] uma série de vezes,
[48:00 - 48:01] nunca consegui.
[48:01 - 48:01] Então,
[48:02 - 48:03] eles, por exemplo,
[48:03 - 48:04] eles não,
[48:04 - 48:05] ia cair no falso aqui, ó.
[48:05 - 48:06] Não navega, né?
[48:07 - 48:08] Ele só navega
[48:08 - 48:12] no desktop aqui, né?
[48:12 - 48:12] No meu caso,
[48:12 - 48:14] eu navego no smartphone
[48:14 - 48:15] e no tablet.
[48:15 - 48:16] Cai no true.
[48:16 - 48:17] o custódio
[48:17 - 48:18] ou a Rose
[48:18 - 48:19] podia mandar um link
[48:19 - 48:20] da loja do Kindle.
[48:21 - 48:22] E na cópia do e-mail
[48:22 - 48:22] ela podia falar,
[48:22 - 48:23] olha, você pode adquirir
[48:23 - 48:25] uma versão digital
[48:25 - 48:26] do meu livro
[48:26 - 48:27] que você pode instalar
[48:27 - 48:28] em qualquer smartphone.
[48:29 - 48:30] Só que ela tá mandando
[48:30 - 48:31] isso pra uma pessoa
[48:31 - 48:32] que está navegando
[48:32 - 48:33] no smartphone.
[48:34 - 48:35] É diferente.
[48:35 - 48:36] Uma outra abordagem
[48:36 - 48:37] legal pra caramba
[48:37 - 48:38] que eu vi disso daqui
[48:38 - 48:39] e eu até quero implementar
[48:39 - 48:40] no meu
[48:40 - 48:41] é em relação
[48:41 - 48:41] ao Telegram.
[48:42 - 48:43] Então,
[48:43 - 48:44] se a pessoa já está
[48:44 - 48:45] se eu peguei
[48:45 - 48:46] ali com custódio,
[48:46 - 48:48] tem no histórico
[48:48 - 48:49] do custódio
[48:49 - 48:50] que ele navegou
[48:50 - 48:51] usando o celular,
[48:52 - 48:53] eu já posso montar
[48:53 - 48:54] um e-mailzinho
[48:54 - 48:55] e pôr uma cópia
[48:55 - 48:56] e já pôr até
[48:56 - 48:57] o link da loja
[48:57 - 48:58] pra ele clicar
[48:58 - 48:58] no celular
[48:58 - 48:59] e já abrir
[48:59 - 49:02] na Play Store,
[49:02 - 49:03] na Apple Store dele
[49:03 - 49:05] o aplicativo
[49:05 - 49:05] do Telegram.
[49:06 - 49:06] Então,
[49:06 - 49:07] é legal, pessoal,
[49:07 - 49:08] porque você
[49:08 - 49:09] continua a conversa
[49:09 - 49:09] nele
[49:09 - 49:10] sabendo em qual
[49:10 - 49:11] o dispositivo
[49:11 - 49:11] ele está
[49:11 - 49:13] pra você poder
[49:13 - 49:15] conseguir o seu
[49:15 - 49:15] objetivo ali.
[49:16 - 49:16] Então,
[49:17 - 49:17] a pessoa que usa
[49:17 - 49:18] muito o celular
[49:18 - 49:19] ela vai ter
[49:19 - 49:20] o Hotmart
[49:20 - 49:20] tem, né,
[49:20 - 49:21] aquele Hotmart
[49:21 - 49:22] Sparkle lá
[49:22 - 49:23] que é uma comunidade
[49:23 - 49:23] que ele tem.
[49:24 - 49:24] Poderia pegar
[49:24 - 49:25] as pessoas que estiverem
[49:25 - 49:26] ali e mandar
[49:26 - 49:26] lá pra ele.
[49:27 - 49:27] Ah,
[49:27 - 49:28] o Luiz só navega
[49:28 - 49:29] em desktop
[49:29 - 49:29] e eu vendo
[49:29 - 49:30] um software
[49:30 - 49:31] que é de desktop.
[49:31 - 49:32] eu vou poder
[49:32 - 49:33] mandar esse
[49:33 - 49:34] meu software
[49:34 - 49:35] que é um link
[49:35 - 49:35] pro Luiz
[49:35 - 49:36] porque tá lá
[49:36 - 49:37] no cadastro dele
[49:37 - 49:38] que ele usa desktop, né?
[49:39 - 49:39] Então,
[49:40 - 49:40] fica legal, gente,
[49:40 - 49:41] se vocês pensarem
[49:41 - 49:42] nisso daqui, né?
[49:42 - 49:43] A questão do dispositivo
[49:43 - 49:44] dependendo do cliente
[49:44 - 49:45] que vocês pegarem aí
[49:45 - 49:47] fica legal também
[49:47 - 49:48] de trabalhar
[49:48 - 49:49] com eles aí, tá?
[49:50 - 49:51] Hoje em dia
[49:51 - 49:51] é assim, né?
[49:51 - 49:52] Hoje em dia
[49:52 - 49:53] é um marketing
[49:53 - 49:54] baseado em telas, né?
[49:54 - 49:55] Você tem que saber
[49:55 - 49:56] em que tela
[49:56 - 49:57] o cara tá, né?
[49:59 - 49:59] Beleza?
[49:59 - 50:00] Até aqui, pessoal?
[50:00 - 50:00] essa questão
[50:00 - 50:01] do dispositivo?
[50:02 - 50:03] Pelas informações
[50:03 - 50:04] que a gente olha
[50:04 - 50:06] no Google Analytics
[50:06 - 50:09] é 80%
[50:09 - 50:10] é smartphone.
[50:10 - 50:10] É smartphone.
[50:11 - 50:12] E aí muda.
[50:13 - 50:13] Eu acho que
[50:13 - 50:14] esse é um dos grandes
[50:14 - 50:15] problemas
[50:15 - 50:16] além dos
[50:16 - 50:17] analfabetos
[50:17 - 50:18] funcionais
[50:18 - 50:19] mas eu acredito
[50:19 - 50:19] que seja
[50:19 - 50:21] um grande problema
[50:21 - 50:21] com relação
[50:21 - 50:22] a prestar atenção
[50:22 - 50:23] no e-mail.
[50:23 - 50:24] O e-mail
[50:24 - 50:25] ou mensagem
[50:25 - 50:25] do WhatsApp
[50:25 - 50:26] qualquer uma que seja
[50:26 - 50:26] porque o cara
[50:26 - 50:27] tá sempre correndo
[50:27 - 50:29] com o smartphone
[50:29 - 50:31] na mão pra cima
[50:31 - 50:31] e pra baixo
[50:31 - 50:32] e não presta atenção
[50:32 - 50:32] em nada.
[50:34 - 50:35] Até porque
[50:35 - 50:35] que não
[50:35 - 50:36] o que o Sode falou, né?
[50:36 - 50:37] Quando você vai estudar
[50:37 - 50:38] a parte aqui
[50:38 - 50:39] dos habilidades
[50:39 - 50:40] aqui nesse livro
[50:40 - 50:40] é legal
[50:40 - 50:41] porque ele fala
[50:41 - 50:41] também
[50:41 - 50:43] ele é atualizado, né?
[50:43 - 50:44] Porque ele pega
[50:44 - 50:46] parte dos aplicativos
[50:46 - 50:47] também, né?
[50:48 - 50:48] Isso que o Sode
[50:48 - 50:49] falou é verdade.
[50:49 - 50:49] Então imagina
[50:49 - 50:49] que eu tenho
[50:49 - 50:51] duas copies.
[50:52 - 50:52] Eu quero verificar
[50:52 - 50:53] que o Luiz
[50:53 - 50:54] ele usa desktop
[50:54 - 50:55] usa.
[50:55 - 50:56] Então eu vou mandar
[50:56 - 50:56] pra ele um e-mail
[50:56 - 50:57] desktop.
[50:58 - 50:59] Agora se eu verificar
[50:59 - 51:00] que o Luiz
[51:00 - 51:01] não abriu
[51:01 - 51:02] eu vou verificar
[51:02 - 51:03] o Luiz usa celular?
[51:03 - 51:03] usa.
[51:03 - 51:04] Então eu vou mandar
[51:04 - 51:05] essa copy pra ele
[51:05 - 51:05] aqui
[51:05 - 51:07] que ela é menorzinha, né?
[51:07 - 51:08] Ela é mais efetiva
[51:08 - 51:09] um pouco mais agressiva
[51:09 - 51:10] vamos dizer assim, né?
[51:10 - 51:11] Na parte de venda ali
[51:11 - 51:12] mas ela é menor
[51:12 - 51:12] porque como eu tô vendo
[51:12 - 51:13] que o Luiz
[51:13 - 51:13] é um cara que só usa
[51:13 - 51:14] o celular
[51:14 - 51:15] eu vou evitar
[51:15 - 51:16] mandar textão
[51:16 - 51:16] pra ele, né?
[51:16 - 51:18] Já basta o Facebook
[51:18 - 51:18] com textão.
[51:19 - 51:20] Então assim
[51:20 - 51:21] é legal também, né?
[51:21 - 51:22] Você aprimora
[51:22 - 51:23] cada vez mais
[51:23 - 51:25] as suas ações
[51:25 - 51:25] as suas ações
[51:25 - 51:26] de marketing aí
[51:26 - 51:27] observando
[51:27 - 51:29] o que a pessoa usa
[51:29 - 51:29] pra consumir
[51:29 - 51:30] o seu conteúdo, né?
[51:31 - 51:32] Fica legal também
[51:32 - 51:32] isso aí.
[51:34 - 51:35] Pessoal, aqui também
[51:35 - 51:35] tem a questão
[51:35 - 51:36] das tags.
[51:37 - 51:38] Então a Rose
[51:38 - 51:39] entrou na minha campanha
[51:39 - 51:40] né?
[51:40 - 51:41] A Rose acabou
[51:41 - 51:41] de estar aqui
[51:41 - 51:42] na minha campanha
[51:42 - 51:43] eu quero saber
[51:43 - 51:44] se a Rose
[51:44 - 51:44] tem a tag
[51:44 - 51:45] N8N
[51:45 - 51:47] tem a etiqueta
[51:47 - 51:47] N8N
[51:47 - 51:49] Então a Rose
[51:49 - 51:49] entrou aqui
[51:49 - 51:50] se a Rose
[51:50 - 51:51] tiver a tag
[51:51 - 51:52] N2N
[51:52 - 51:53] eu quero mandar
[51:53 - 51:53] um e-mail
[51:53 - 51:54] A pra ela
[51:54 - 51:55] é um e-mail
[51:55 - 51:57] imagina que eu montei
[51:57 - 51:59] uma mesma campanha
[51:59 - 52:00] eu tenho duas copies
[52:00 - 52:01] pra quem tem
[52:01 - 52:02] a copy
[52:02 - 52:02] N2N
[52:02 - 52:03] eu escrevi
[52:03 - 52:03] um e-mail
[52:03 - 52:04] específico
[52:04 - 52:05] pra quem tem
[52:05 - 52:05] a tag
[52:05 - 52:06] Maltic
[52:06 - 52:07] eu marquei
[52:07 - 52:08] escrevi
[52:08 - 52:08] um outro e-mail
[52:08 - 52:09] específico
[52:09 - 52:10] mas os dois
[52:10 - 52:10] tem o mesmo
[52:10 - 52:11] objetivo
[52:11 - 52:11] de vender
[52:11 - 52:12] o curso
[52:12 - 52:14] mas como a Rose
[52:14 - 52:14] tem a tag
[52:14 - 52:15] N2N
[52:15 - 52:15] eu vou mandar
[52:15 - 52:15] esse e-mail
[52:15 - 52:16] pra ela
[52:16 - 52:17] aí é beleza
[52:17 - 52:18] a Rose
[52:18 - 52:18] tem a tag
[52:18 - 52:19] N2N
[52:19 - 52:19] tem
[52:19 - 52:20] eu vou verificar
[52:20 - 52:20] aqui
[52:20 - 52:21] não tem
[52:21 - 52:22] o N2N
[52:22 - 52:22] beleza
[52:22 - 52:23] eu posso vir aqui
[52:23 - 52:24] eu vou mandar
[52:24 - 52:24] uma copy
[52:24 - 52:24] pra ela
[52:24 - 52:25] apresentando
[52:25 - 52:26] pra ela
[52:26 - 52:27] mandando um link
[52:27 - 52:27] pra ela
[52:27 - 52:27] falando
[52:27 - 52:28] olha a Rose
[52:28 - 52:28] eu fiz uma live
[52:28 - 52:29] ano passado
[52:29 - 52:31] falando sobre
[52:31 - 52:32] o N2N
[52:32 - 52:32] como integrar
[52:32 - 52:33] com o Maltic
[52:33 - 52:33] olha a Rose
[52:33 - 52:34] sabia que eu
[52:34 - 52:35] desenvolvi
[52:35 - 52:35] boa parte
[52:35 - 52:36] do Node
[52:36 - 52:37] eu Luiz
[52:37 - 52:37] né
[52:37 - 52:38] boa parte
[52:38 - 52:38] do Node
[52:38 - 52:39] do Maltic
[52:39 - 52:39] eu que desenvolvi
[52:39 - 52:40] a opção
[52:40 - 52:41] de pôr em campanha
[52:41 - 52:41] tirar em campanha
[52:41 - 52:42] mandar e-mail
[52:42 - 52:44] marcar o bounce
[52:44 - 52:46] então eu sou bem envolvido
[52:46 - 52:47] lá com o projeto
[52:47 - 52:47] não sei o que
[52:47 - 52:49] pra ela que não tem
[52:49 - 52:49] o meu tempo
[52:49 - 52:50] pra tentar fazer ela
[52:50 - 52:51] ganhar essa tag aí
[52:51 - 52:51] de alguma maneira
[52:51 - 52:51] né
[52:51 - 52:53] agora se ela já tiver
[52:53 - 52:55] eu avanço pra cá
[52:55 - 52:55] então
[52:55 - 52:56] isso aqui pessoal
[52:56 - 52:58] também é muito legal
[52:58 - 52:58] né
[52:58 - 52:59] eu falei
[52:59 - 53:00] a gente usa tag
[53:00 - 53:01] pra marcar coisas
[53:01 - 53:03] e você vai usar
[53:03 - 53:03] isso aí pra verificar
[53:03 - 53:05] alguma informação
[53:05 - 53:05] do seu contato
[53:05 - 53:06] então se o Luiz
[53:06 - 53:06] já tem uma tag
[53:06 - 53:07] específica
[53:07 - 53:07] eu posso até
[53:07 - 53:08] pular uma parte
[53:08 - 53:08] da campanha
[53:08 - 53:09] com ele
[53:09 - 53:10] né
[53:10 - 53:10] então
[53:10 - 53:11] fica aí a dica
[53:11 - 53:11] tá
[53:11 - 53:12] de usar essa questão
[53:12 - 53:13] aqui de tag
[53:13 - 53:14] pra você verificar
[53:14 - 53:15] né
[53:15 - 53:15] vamos supor que a Rose
[53:15 - 53:16] vai mandar
[53:16 - 53:17] uma mensagem
[53:17 - 53:19] aqui
[53:19 - 53:20] nas condições
[53:20 - 53:21] aqui né
[53:21 - 53:22] né
[53:22 - 53:22] pro
[53:22 - 53:23] pro
[53:23 - 53:24] custódio
[53:24 - 53:25] e o custódio
[53:25 - 53:26] tem uma tag lá
[53:26 - 53:27] que ele já assistiu
[53:27 - 53:28] o webinar
[53:28 - 53:29] ele já participou
[53:29 - 53:29] já baixou
[53:29 - 53:30] a cópia do ebook
[53:30 - 53:31] a amostra do ebook
[53:31 - 53:33] ela tem todo
[53:33 - 53:34] o histórico
[53:34 - 53:34] do custódio
[53:34 - 53:36] essa cópia
[53:36 - 53:36] desse e-mail
[53:36 - 53:37] pra um cara
[53:37 - 53:37] que é assim
[53:37 - 53:38] ele é diferente
[53:38 - 53:39] né
[53:39 - 53:39] dá pra você fazer
[53:39 - 53:40] uma coisa mais pessoal
[53:40 - 53:41] entendeu
[53:41 - 53:42] agora aquele cara
[53:42 - 53:43] que não tem nada ainda
[53:43 - 53:44] já é uma questão
[53:44 - 53:45] de mandar uma outra
[53:45 - 53:46] cópia pra ele
[53:46 - 53:47] marcando com tag
[53:47 - 53:48] fica legal isso daí
[53:48 - 53:50] beleza pessoal
[53:50 - 53:51] essa questão da tag
[53:51 - 53:52] também aqui
[53:52 - 53:54] aqui ó
[53:54 - 53:55] tem o proprietário
[53:55 - 53:56] do contato
[53:56 - 53:57] então eu consigo ver
[53:57 - 53:59] quem que é o dono
[53:59 - 53:59] do meu lead
[53:59 - 54:01] a Sarah é o dono
[54:01 - 54:01] do lead
[54:01 - 54:02] eu posso seguir
[54:02 - 54:02] minha campanha
[54:02 - 54:03] pra lá
[54:03 - 54:04] ou se não
[54:04 - 54:05] são leads da Sarah
[54:05 - 54:06] eu posso seguir
[54:06 - 54:07] pra um outro caminho
[54:07 - 54:08] por exemplo né
[54:08 - 54:09] eu posso verificar
[54:09 - 54:10] também
[54:10 - 54:11] do mesmo modo
[54:11 - 54:11] que eu faço
[54:11 - 54:12] ali com
[54:12 - 54:13] a campanha
[54:13 - 54:14] e tudo
[54:14 - 54:15] e com a tag
[54:15 - 54:16] se a Rose
[54:16 - 54:17] faz parte
[54:17 - 54:18] do segmento
[54:18 - 54:18] então a Rose
[54:18 - 54:19] faz parte
[54:19 - 54:20] do segmento
[54:20 - 54:20] que eu tenho
[54:20 - 54:21] aqui ó
[54:21 - 54:22] conversões
[54:22 - 54:23] faz
[54:23 - 54:24] então eu posso
[54:24 - 54:24] startar uma campanha
[54:24 - 54:25] pra ela
[54:25 - 54:25] a Rose
[54:25 - 54:26] faz parte do segmento
[54:26 - 54:27] não faz
[54:27 - 54:28] então eu posso
[54:28 - 54:29] startar uma outra
[54:29 - 54:30] coisa de campanha
[54:30 - 54:30] pra ela
[54:30 - 54:32] isso aqui é muito
[54:32 - 54:33] poderoso pessoal
[54:33 - 54:34] de você poder
[54:34 - 54:35] verificar isso daqui
[54:35 - 54:35] na campanha
[54:35 - 54:35] né
[54:35 - 54:36] você ter esse
[54:36 - 54:37] essa
[54:37 - 54:38] essa
[54:38 - 54:38] essa
[54:38 - 54:38] essa
[54:38 - 54:39] essa
[54:39 - 54:39] condição aqui
[54:39 - 54:40] de você verificar
[54:40 - 54:41] se a pessoa
[54:41 - 54:41] faz parte
[54:41 - 54:42] de uma campanha
[54:42 - 54:43] ela tem ou não
[54:43 - 54:44] uma tag
[54:44 - 54:44] ela faz parte
[54:44 - 54:45] do segmento ou não
[54:45 - 54:46] né
[54:46 - 54:46] isso aí muda
[54:46 - 54:47] sua cópia
[54:47 - 54:47] você vai
[54:47 - 54:48] funilando
[54:48 - 54:49] lembrando sempre
[54:49 - 54:49] né gente
[54:49 - 54:51] por mais que seja repetitivo
[54:51 - 54:51] né
[54:51 - 54:52] evitar de mandar
[54:52 - 54:53] a mesma coisa
[54:53 - 54:54] pra todo mundo
[54:54 - 54:55] vamos começar
[54:55 - 54:56] a agrupar um pouquinho
[54:56 - 54:57] mais as pessoas aí né
[54:57 - 55:00] isso aqui a gente viu
[55:00 - 55:00] né
[55:00 - 55:01] aqui pessoal
[55:01 - 55:01] é
[55:01 - 55:03] vamos supor que o custódio
[55:03 - 55:04] participou de vários
[55:04 - 55:05] webinars né
[55:05 - 55:06] e ele
[55:06 - 55:08] e eu usei um formulário
[55:08 - 55:09] aqui na origem
[55:09 - 55:09] dessa
[55:09 - 55:10] dessa campanha
[55:10 - 55:11] ela não é uma campanha
[55:11 - 55:12] de
[55:12 - 55:13] de
[55:13 - 55:14] de
[55:14 - 55:15] de
[55:15 - 55:15] segmento
[55:15 - 55:17] é uma campanha de formulário
[55:17 - 55:18] e aí o custódio
[55:18 - 55:18] falou assim
[55:18 - 55:18] ah Luiz
[55:18 - 55:20] eu coloquei um campo
[55:20 - 55:20] no formulário
[55:20 - 55:21] mas eu não salvei
[55:21 - 55:22] a informação dele
[55:22 - 55:23] mas você pode
[55:23 - 55:24] verificar ainda
[55:24 - 55:25] esse campo
[55:25 - 55:25] dentro da campanha
[55:25 - 55:27] é uma coisa que a gente
[55:27 - 55:27] não faz
[55:27 - 55:28] geralmente eu ponho
[55:28 - 55:29] a gente não usa
[55:29 - 55:30] forma de campanha
[55:30 - 55:31] e a gente salva
[55:31 - 55:32] todos os dados né
[55:32 - 55:33] mas pra quem
[55:33 - 55:34] quer usar um forma
[55:34 - 55:34] de campanha
[55:34 - 55:35] específico
[55:35 - 55:36] e quem quer
[55:36 - 55:37] criar um campo
[55:37 - 55:38] no formulário
[55:38 - 55:39] e não salvar
[55:39 - 55:40] o campo né
[55:40 - 55:41] também não vejo
[55:41 - 55:42] muito motivo
[55:42 - 55:43] pra acontecer isso daí
[55:43 - 55:44] você pode ainda
[55:44 - 55:45] verificar ele
[55:45 - 55:46] dentro de uma campanha
[55:46 - 55:47] ainda tá
[55:47 - 55:49] pessoal
[55:49 - 55:50] alguma questão aqui
[55:50 - 55:51] em relação a esses
[55:51 - 55:53] essas condições
[55:53 - 55:54] ou as
[55:54 - 55:55] as decisões
[55:55 - 55:56] aqui das
[55:56 - 55:57] das campanhas
[55:57 - 56:01] alguém tem algum comentário
[56:01 - 56:01] aqui
[56:01 - 56:01] fazer
[56:01 - 56:04] isso aqui é importante
[56:04 - 56:04] tá
[56:04 - 56:04] porque isso aqui
[56:04 - 56:05] que eu falei pra vocês
[56:05 - 56:05] né
[56:05 - 56:07] esse aqui é o tipo
[56:07 - 56:07] de coisa
[56:07 - 56:09] que as vezes a gente
[56:09 - 56:10] não dá muito valor
[56:10 - 56:10] no dia a dia
[56:10 - 56:11] assim
[56:11 - 56:11] mas faz
[56:11 - 56:12] faz toda a diferença
[56:12 - 56:13] né
[56:13 - 56:15] pro uso
[56:15 - 56:15] da ferramenta
[56:15 - 56:16] e conhecer né
[56:16 - 56:17] conhecer a questão
[56:17 - 56:18] do dispositivo
[56:18 - 56:19] o custodio perguntou
[56:19 - 56:19] ali a questão
[56:19 - 56:20] do e-mail
[56:20 - 56:21] válido
[56:21 - 56:22] verificar se tá
[56:22 - 56:22] no segmento
[56:22 - 56:23] ou não
[56:23 - 56:23] né
[56:23 - 56:24] isso aí muda
[56:24 - 56:25] muito pessoal
[56:25 - 56:25] assim
[56:25 - 56:26] é o que eu falo
[56:26 - 56:26] pra vocês
[56:26 - 56:27] o que que dá
[56:27 - 56:27] resultado
[56:27 - 56:29] é o capricho
[56:29 - 56:30] que você tem
[56:30 - 56:30] em fazer
[56:30 - 56:31] e no marketing
[56:31 - 56:32] capricho
[56:32 - 56:33] não significa
[56:33 - 56:33] montar
[56:33 - 56:34] a landing page
[56:34 - 56:35] mais bonita
[56:35 - 56:36] mas é você
[56:36 - 56:37] dedicar um tempo
[56:37 - 56:37] e montar
[56:37 - 56:38] uma copy
[56:38 - 56:39] adequada
[56:39 - 56:40] pra aquele cara
[56:40 - 56:40] né
[56:40 - 56:41] o Luiz
[56:41 - 56:42] tá no segmento
[56:42 - 56:43] cliente
[56:43 - 56:43] tá
[56:43 - 56:44] então eu vou
[56:44 - 56:45] convidar ele
[56:45 - 56:46] o meu webinar
[56:46 - 56:47] dando um link
[56:47 - 56:48] direto da live
[56:48 - 56:50] já dou o ativo
[56:50 - 56:50] pra ele da live
[56:50 - 56:51] não vou
[56:51 - 56:52] não vou nem falar
[56:52 - 56:52] pra ele acessar
[56:52 - 56:53] a landing page
[56:53 - 56:53] né
[56:53 - 56:54] o Luiz
[56:54 - 56:55] não é meu cliente
[56:55 - 56:57] então eu vou
[56:57 - 56:59] colher informações
[56:59 - 56:59] do Luiz
[56:59 - 57:00] ó Luiz
[57:00 - 57:01] acesse esse
[57:01 - 57:02] meetup
[57:02 - 57:02] aqui por exemplo
[57:02 - 57:04] que ali você vai
[57:04 - 57:05] se cadastrar no meetup
[57:05 - 57:06] lá pra você poder
[57:06 - 57:07] acessar aqui
[57:07 - 57:07] um webinar
[57:07 - 57:09] isso aí faz
[57:09 - 57:09] toda a diferença
[57:09 - 57:10] pessoal
[57:10 - 57:11] você chegar nesse
[57:11 - 57:12] ponto de customização
[57:12 - 57:13] esse que é o capricho
[57:13 - 57:14] que eu acho que a gente
[57:14 - 57:15] tem que ter
[57:15 - 57:16] e cada vez menos
[57:16 - 57:17] a gente tá tendo
[57:17 - 57:17] né
[57:17 - 57:20] são pequenos detalhes
[57:20 - 57:20] mas que faz
[57:20 - 57:21] muita diferença
[57:21 - 57:22] pra quem vai
[57:22 - 57:23] pra quem quer
[57:23 - 57:25] realmente ter efetividade
[57:25 - 57:25] aí no marketing
[57:25 - 57:26] né
[57:26 - 57:28] beleza aqui pessoal
[57:28 - 57:29] essa parte aqui
[57:29 - 57:30] essa aula então
[57:30 - 57:33] na próxima aula
[57:33 - 57:34] a gente vai falar
[57:34 - 57:34] sobre relatório
[57:34 - 57:35] tá bom
[57:35 - 57:36] agora na aula das três
[57:36 - 57:37] beleza
[57:37 - 57:41] então vejo vocês
[57:41 - 57:42] aqui a pouco
[57:42 - 57:44] até mais pessoal

---

## 📄 Transcrição Integral Contínua

Então vamos lá, né? Hoje a gente vai falar aqui sobre... Continuar falando sobre campanhas, né? E nessa terceira aula aqui eu vou mostrar alguns truques ali que o Mautic tem na campanha, que eu acho que é o que faz a campanha do Mautic ser cada vez mais poderosa, né?
Pessoal, quem tiver dúvida aí pode perguntar, tá? Fica à vontade aí, tá bom? Então eu vou criar uma campanha de teste aqui e vou abrir o construtor.
Então a gente já viu, né? A questão aqui da origem do contato, né? A fonte do contato da campanha. Eu posso vir aqui e criar um segmento que vai ser a minha origem.
A gente viu que a questão das ações, né? Que essas ações aqui eu posso pegar uma ação, por exemplo, e mandar um e-mail para alguém. Então vou mandar um e-mail para o custódio, por exemplo.
Eu vou vir aqui e vou mandar um e-mail especificamente para ele. E aí, pessoal, começa a ficar legal, né? Porque até então eu só mandar e-mail, só mandar notificação, mandar um SMS, é um sistema simples de acontecer, né?
Hoje no mundo do no-code, por exemplo, que está muito popular, né? A gente percebe que está bem fácil mesmo de fazer. O MailChimp faz isso daqui. Diversos outros sistemas fazem essas campanhas.
A gente considera como campanha simples, né? Ele só executa tarefas, ele não verifica nada, né?
O grande lance do Maltic, o que faz o Maltic ser legal nesse sentido, é que no Maltic eu posso verificar as coisas, né? Eu posso vir no Maltic aqui, por exemplo, e verificar se o e-mail que eu mandei foi lido, ou se a pessoa clicou naquele e-mail que eu mandei, né?
Que é uma outra questão também aqui de avançado, vamos dizer assim, em termos de sistema.
Ah, Luiz, eu tenho aqui, eu vejo muita gente usando planilha, hoje mesmo, ontem, eu fiz uma consultoria ontem, com o rapaz que ele usa o Amazon SES, né? Ele tem a API do SES, ele monta os e-mails dele numa planilha, no Excel mesmo, literalmente assim, o corpo do e-mail é uma coluna do Excel.
Então, ele mexe muito com o Excel, então, na cabeça dele, trabalhar com o Excel foi mais fácil que trabalhar com o Maltic.
Então, ali ele coloca, ele cria uma nova linha, coloca lá o e-mail da pessoa, tudo, e aquilo ali start a campanha, né?
Então, teoricamente, pessoal, só para fazer um disparo de um e-mail, só para fazer um disparo de um SMS, você não precisa de um sistema complexo, né?
Você vai precisar de um sistema complexo na hora que você consegue, quer brincar mais ali, né?
Você começa a querer montar mais aqui uma brincadeira mais interessante com a campanha, né?
E é justamente nisso que eu acho que é o que tem de mais poder no Maltic, né?
É o fato de você, depois que você executou uma ação, você poder vir aqui e tomar uma decisão ou verificar uma condição, né?
Geralmente, a gente vai fazer condição antes de rodar uma outra ação, né?
E a decisão a gente faz, geralmente, depois que executa uma ação.
Mas, como eu disse, né, o Maltic tem esses canais aqui, ó.
Quando eu mando, por exemplo, olha que legal, quando eu mando um e-mail, aqui nesse e-mail, eu vou ter, né, como é que eu vou dizer assim?
Eu vou ter itens, links no corpo desse e-mail.
Então, eu mandei um e-mail para o custódio, tinha um link lá, né?
E eu quero verificar se o custódio passou por ali, se ele cumpriu aquele meu checkpoint.
A gente vai ter depois na aula prática do Maltic, a gente vai mapear isso daí, a gente vai mapear essa jornada, né?
Então, eu quero saber se o custódio foi lá e clicou.
Eu coloquei um link e falei, olha só, gente, você que não é aluno da Universidade de Maltic, além da Universidade de Maltic, a gente vai ter ainda a Universidade N2N, né?
Que são aulas também aí diárias sobre N2N, não sei o que lá.
E eu quero saber se o custódio se interessou.
Só o fato dele abrir o e-mail, para mim, não interessa muito.
Eu quero saber se ele clicou no e-mail.
Então, como eu sei que nesse e-mail que eu tenho um link, pode ser um ativo ou pode ser um link normal,
eu posso vir aqui na questão de decisão e verificar.
O custódio abriu o e-mail, né?
A questão de abrir, a gente já conversou que tem robô que abre também, né?
Só que a questão aqui é o seguinte, ele clicou em alguma coisa do e-mail ou ele baixou o ativo, né?
Então, olha que legal que é isso daqui, né?
Eu mandei um e-mail e eu estou vindo aqui na decisão e quero saber.
Beleza, se ele abriu para mim, tanto faz.
Eu quero saber se ele clicou, né?
Ou tem um link lá que encaminha ele para a minha página da Universidade Maltic.
Eu quero saber se o custódio foi naquele link ali.
Então, eu posso vir aqui, ó.
Se eu não preencher nada, o Maltic considera,
como qualquer clique.
Se eu tiver 10 links nesse e-mail e não preencher, que eu não limitei, né?
O Maltic considera como qualquer clique.
Mas eu posso vir aqui, por exemplo, e colocar, ó.
Eu posso também pôr um asterisco se eu quiser aqui, né?
Mas, para mim, compensa esse aqui, ó.
Htp, esse ponto, barra, barra, ficou uma barra mais ali, ó.
Então, se o custódio clicou nesse link aqui da Universidade Maltic,
eu quero executar uma ação para ele.
Então, eu mandei o e-mail e eu estou verificando esse link específico.
Beleza?
Até aqui, pessoal.
Então, o Adonis mandou um e-mail para o custódio.
O Adonis falou, ó.
Eu tenho um e-mail ali.
Aquele e-mail é uma armadilha.
Eu quero saber se o custódio pisou nela, né?
Se o custódio pisou nela, ou seja, ele clicou naquele link,
eu posso vir aqui e executar uma outra ação, né?
Eu posso chamar um webhook que vai criar um negócio lá,
via aí no Twin, né?
Criar um negócio no HubSpot.
Eu posso mandar uma mensagem para o Passara e Frastin Sara.
O custódio clicou naquele link, né?
Entre em contato com ele aí, por exemplo, né?
Então, depois que eu mando um e-mail,
eu poder ter essa questão aqui, ó.
De eu verificar se a pessoa clicou no link específico.
Só que, pessoal, não tem valor.
Não tem como, assim, a gente mensurar o poder que tem isso daqui, né?
Ainda mais, né?
Quem vai trabalhar a mesma campanha.
A gente conversou já sobre estágios, tudo, né?
Quem vai trabalhar a campanha em etapas.
Então, eu vou andar, Luiz.
Eu vou andar etapa por etapa.
Isso aqui é uma maneira que você tem de marcar uma tag no contato, né?
Dar uma pontuação para ele, né?
Mandar algum outro tipo de comunicação para ele.
E aqui você vai criando esse monstrinho.
Esse monstrinho que a gente chama de monstrinho porque ele vai crescendo, né?
E aí você fala assim, ó.
Beleza.
O custódio clicou, clicou.
Então, eu vou vir aqui, ó.
E eu vou dar uma pontuação para ele.
Eu estou medindo a interação do custódio.
Então, ele clicou no meu link.
Beleza.
Um ponto para o custódio.
Além disso, eu quero vir também aqui, ó.
Eu quero marcar uma tag nele.
Então, eu vou vir aqui.
Eu vou pôr etiqueta.
E eu vou adicionar uma etiqueta no custódio, né?
Por exemplo, só clicou.
Universidade Maltic e-mail 1.
Então, no meu e-mail 1, né?
O custódio, ele interagiu ali com o meu e-mail 1.
Isso aqui, pessoal, é um checkpoint, meu.
Eu estou dizendo que eu vou ter vários contatos ali.
Mas eu sei que tem alguns que clicaram nesse primeiro e-mail que eu mandei.
Então, o custódio, ele clicou ali, né?
Eu vou dar uma pontuação para ele.
E eu vou adicionar uma tag para ele.
Ah, não.
O custódio não clicou.
O custódio, em nenhum momento, ele veio aqui e ele clicou.
Nesse link aqui.
Então, eu vou criar uma outra ação aqui
para mandar um outro e-mail para ele.
Às vezes, pessoal, é comum que você venha aqui
e até duplique o e-mail, né?
Vou esperar um dia e vou mandar o e-mail para ele, né?
É comum que você venha aqui e duplique.
Isso só muda o assunto, né?
Tem gente que não quer mudar a copy inteira.
Eu acho legal verificar a copy inteira, né?
Porque como eu não estou verificando se ele abriu ou não,
eu estou considerando que ele abriu.
Mas ele não se interessou, né?
Então, eu vou mudar o assunto
e também eu vou mudar a copy.
Talvez eu vou mudar o lugar do meu call to action.
Talvez eu vou mudar mais alguma coisa ali.
Mas, no geral, eu quero mandar para ele
uma mensagem diferente da primeira que eu mandei.
Mas se você quiser mandar a mesma mensagem
e só mudar o assunto,
está ok também, né?
É melhor do que mandar igualzinho ao anterior.
Se a primeira não deu efeito,
por que a segunda vai dar, né?
Então, vai do seu critério aí, né?
Vai do seu critério de
de como que você quer
realizar aí as suas comunicações.
Mas, basicamente, é isso.
Então, o custódio não clicou.
Não, eu vou esperar um dia.
E aqui, pessoal, o que acontece?
Esse delay que o Maltic dá aqui, ó,
de um dia,
eu mandei o e-mail, né?
Mandei o e-mail.
Se ele clicar,
não tem delay aqui, ó.
Então, assim que acontecer o clique,
ele vai executar essa parte verde aqui.
Então, assim que a pessoa executar essa ação,
ele vai cair para cá.
Só que, pensa comigo,
por padrão, não tem clique, né?
Então, mandei um e-mail para o Adonis.
O Adonis não clicou nesse e-mail ainda.
Ele acabou de receber o e-mail.
Como que ele seja um ninja, né, Adonis?
Eu até acho que ele é,
porque ele está mexendo com o Facebook,
ele está explorando bem o Facebook ali,
mas não é tão rápido assim.
Aí, o que você faz, pessoal?
Geralmente, você vem aqui e dá um tempo.
Eu falo assim, olha,
eu vou esperar até amanhã.
Se até amanhã,
nesse mesmo horário que ele recebeu o e-mail,
então ele entrou agora 2h16.
Mandou o e-mail para ele agora 2h16.
O Maltic vai verificar até amanhã as 2h16, né?
Até as 2h16,
o Maltic dá a chance desse verdinho acontecer.
Assim que passou as 2h16,
2h17,
rodou campanha,
o Maltic vem para cá já.
Aí, infelizmente,
essa parte aqui não pode acontecer mais.
Ele vai rodar agora daqui para frente.
Entendeu?
Então, é importante, pessoal,
ter essa noção.
Uma vez que a máquina avançou,
ela não volta.
Então,
ah, Luiz,
tem como eu vim aqui
e fazer, né?
Dando um exemplo, né?
O, o,
colocar aqui 3 dias.
Pode pôr 3 dias.
Né?
3 dias.
E aí, pessoal,
o que que é legal aqui?
Opa,
dá um bugzinho quando você edita ali.
Não,
vou deixar aqui para não atrapalhar vocês.
Ele vai esperar 3 dias.
3 dias,
quarta, quinta e sexta.
Então, até sexta-feira,
se o Adonis clicar no link,
vai acontecer aqui.
Passou sexta-feira,
Luiz,
o Adonis clicou no sábado.
Ele não vai vir aqui não.
Ele vai continuar para cá.
Beleza?
Então, ele vai continuar mais a execução aqui,
considerando que ele não clicou.
E aqui,
eu vou fazer a mesma coisa.
Eu vou de novo,
vim aqui,
vou verificar.
E agora,
será que ele clicou no link?
Né?
E aí, pessoal,
que eu acho que é legal mudar a copy,
né?
Porque, por exemplo,
eu mandei um e-mail para o custódio
e eu falei para o custódio assim,
custódio, olha,
tem aqui a Universidade Maltic.
E eu vou explicar para ele,
no texto do e-mail,
o que é a Universidade Maltic.
E eu vou usar esse,
essa copy
como material de venda,
certo?
Mandei lá um e-mail para ele,
custódio,
leu,
falei lá,
não gostei, não.
Não achei,
não me comprou.
Aí,
vou passar um tempinho ali,
um dia,
dois dias,
três dias,
eu vou mandar um outro e-mail para ele.
Esse outro e-mail aí,
eu já,
o legal de você mudar a copy
é que você pode mudar
até o que você está oferecendo
para a pessoa.
E aqui eu vou falar,
olha o custódio,
tudo bom?
Olha só,
a Universidade Maltic
está legal.
Inclusive,
eu liberei algumas aulas gratuitas
para você poder ver
como é que é.
Então,
quem sabe isso,
quem sabe o custódio
é uma pessoa
que ele tem que ir lá e ver,
ele vai lá,
assiste uma parte do curso
e fala,
não,
legal mesmo,
gostei desse esquema
de fazer aula com a galera ali,
de galera poder perguntar,
de participar,
tudo,
legal,
legal isso aí.
O curso vai guiando
conforme a turma ali.
Talvez isso faça o custódio comprar,
mas vamos dizer que não,
ele não interessou.
Não foi isso
que vai fazer o custódio
comprar o curso ainda.
Aí eu posso,
eu posso de novo,
mandar um outro e-mail,
esperar ali mais um tempo,
mandar um outro e-mail,
então eu vou vir aqui,
ação,
enviar e-mail,
então olha só,
esse aqui já é a minha,
ah,
eu mandei e-mail aqui já,
aqui já é a minha segunda copy,
eu vou fazer,
o custódio,
dessa vez,
deixa eu copiar o link aqui,
ó,
o custódio,
ele agora,
dessa vez,
ele,
ele clicou,
vamos supor que nesse segundo e-mail,
eu fiz outra copy,
eu fiz outra,
né,
eu fiz outra,
outro assunto do e-mail ali,
outro e tudo diferente,
e mandei para ele,
falei,
ó,
isso aqui é uma outra peça,
aqui eu mostrei uma coisa,
que eu mostro totalmente diferente,
para vender o mesmo produto,
para poder conseguir o mesmo objetivo,
que é o custódio,
acessar a landing page,
aqui pessoal,
eu estou tentando pegar a intenção dele,
né,
então eu vou tentar,
de diversas maneiras,
fazer ele completar,
aquele checkpoint meu,
fazer ele acessar aquela página,
né,
então eu vou esperar aqui,
ó,
eu vou esperar,
se ele clicar,
né,
eu vou dar o ponto para ele,
então,
beleza,
clicou no segundo aqui,
ó,
eu vou dar um ponto para ele,
e vou marcar a tag nele,
e ó,
então eu vou vir aqui,
eu vou marcar a etiqueta nele,
clicou,
ó,
só que eu não coloquei e-mail 1,
se você quiser,
né,
assim,
você pode usar como campanha 1,
tudo, né,
quem é muito detalhista,
pode vir aqui e colocar,
né,
ó,
clicou,
universidade,
malte,
e-mail 02,
então,
eu vou estar marcando no custódio,
que ele é uma pessoa do e-mail 2,
Luiz,
por que que eu vou fazer isso?
Pelo seguinte,
pessoal,
o malte como uma ferramenta,
para você poder conhecer as pessoas,
né,
então,
eu quero saber,
né,
eu posso montar um relatório,
depois,
quando for um MetaBase,
eu posso montar isso,
eu posso até montar um segmento,
para saber quantas pessoas eu convenci no primeiro e-mail,
quantas pessoas eu convenci no segundo,
quantas pessoas eu convenci no terceiro,
eu posso usar isso para duas coisas,
bem simples mesmo,
assim,
imaginando agora com vocês aqui,
ó,
eu posso saber se a minha copy está efetiva,
né,
então,
pode ser que não,
e se eu colocasse tudo no primeiro e-mail,
né,
pode ser,
né,
eu posso montar uma campanha depois e verificar isso daí,
eu falo isso,
o seu primeiro e-mail,
eu li,
li,
li,
não entendi,
o segundo e-mail,
eu entendi mais ou menos,
o terceiro eu entendi,
então,
pode ser isso,
né,
então,
essa é uma questão,
e a segunda questão,
que acontece muito,
é o tempo da pessoa,
né,
tem gente,
tem gente,
pessoal,
que você vai ter que ter um tempo maior de convencimento,
né,
tem gente que eu vou começar o curso,
eu vou estar no meio do curso,
eu vou falar,
olha gente,
já tem X horas de aula,
aí o cara vai querer fazer,
eu não sei,
mas eu quero testar,
eu quero ter a marcação,
eu quero olhar o Pepe,
eu olhar o Pepe lá e falar assim,
nossa,
olha o Pepe,
o Pepe,
ele comprou o curso,
mas eu mandei três e-mails para ele,
para ele poder comprar o curso,
né,
então,
aí eu fiz uma outra campanha,
de novo,
o Pepe esperou o quinto e-mail,
para ele poder comprar,
então,
eu consigo segmentar os meus contatos,
contatos que eu consigo fazer uma compra mais impulsiva,
e contatos que eu vou ter que ter um trabalho maior de vender para ele,
né,
que eu vou ter que fazer uma campanha um pouco maior,
você conhecendo isso,
conhecendo a sua base,
você alinha a sua expectativa,
né,
eu acho que o custódio que trabalha também com campanha,
o Adonis,
né,
que trabalha com marketing,
o Pepe também,
que faz aí as automações,
né,
ele sabe,
né,
assim,
a pessoa tem uma expectativa,
geralmente a expectativa dela não condiz com a realidade,
então,
se eu tenho uma base,
que eu tenho que mandar cinco e-mails,
para poder convencer eles,
se eu tenho uma base,
que eu tenho que fazer uma semana de live com eles,
para o cara poder comprar o meu curso,
né,
eu tenho que saber disso,
então,
eu vou vender um novo curso,
eu tenho que saber,
olha,
a minha base,
eu tenho que fazer isso aqui,
para daí eu esperar a minha,
né,
conseguir a venda,
se eu achar que logo no primeiro e-mail,
eu já vou começar a vender meu produto,
vender meu curso,
vender minha consultoria,
e se minha base não for assim,
você sabe o que é a culpa,
né,
a culpa do Maltic,
porque ele fala,
não,
o Maltic não ajuda a vender,
o Maltic não vende,
eu já ouvi isso aí em reunião,
com o Maltic,
o Maltic não vende mesmo,
o Maltic não é uma loja,
assim,
o que vai vender é a mensagem sua,
né,
e aí,
pessoal,
a gente tem que ser,
de novo,
o cara chato da reunião,
você tem que chegar e falar assim,
ó,
o Maltic não vende,
quem está vendendo,
o vendedor ali,
é esse e-mail que você mandou,
isso aí não tem nada a ver com o Maltic,
né,
é a cópia,
é o cara que escreveu,
se você escreveu,
se você se deu o trabalho de ler um livro,
um livro ali do,
do marketing de conteúdo,
deu o trabalho de ler um livro do Nathanael,
por exemplo,
fez lá o curso do Ericko Rocha,
você está entendendo como é que o mercado funciona,
como que você tem que vender?
Se não,
não tem,
não tem o que fazer,
mas aqui,
nesse tipo de campanha,
eu consigo conhecer a minha base,
eu consigo conhecer o meu contato,
né,
eu ter ali essa,
esse feeling de como é que funciona,
nossa gente,
olha,
para mim vender um curso,
cara,
eu tenho que ficar um mês,
eu tenho um cliente que faz consultoria recorrente comigo,
ele tem uma equipe lá que trabalha duas vezes por mês com ele,
duas vezes por mês eu faço a reunião junto com essa equipe aí,
e o dele é assim,
né,
ele trabalha com material elétrico,
né,
então,
para vender o negócio dele,
é demorado,
e assim,
e ele sabe,
ele sabe que é demorado,
então,
quando ele pensa numa campanha,
ele já pensa numa campanha,
que vai durar uma semana,
quinze dias,
porque ele sabe que tem gente que compra no primeiro dia,
tem gente que compra no segundo,
tem gente que precisa de quinze dias para comprar,
né,
então,
é interessante você conhecer a base,
porque você alinha a sua expectativa,
o Mautico pessoal,
assim,
tem hora que a gente tem que falar,
né,
eu quero que vocês virem consultores,
né,
mas,
a gente tem que falar,
o Mautico não faz milagre,
não adianta rezar para ele,
não faz milagre,
né,
assim,
ele não vai,
ele não vai,
fazer a venda para você,
o que vai fazer a venda para você,
você ter uma copy boa,
principalmente,
e você ter conhecimento da base,
e nessa daqui,
ó,
eu estou,
de levinho,
conhecendo a minha base,
né,
eu simplesmente tive o trabalho a mais,
de vir aqui e pôr uma tag no cara,
ó,
eu mandei o e-mail 1 para ele,
eu vim aqui e mandei uma outra tag para o cara,
eu vi o e-mail 2,
o cara que tiver a tag,
e-mail 5,
eu vou poder,
eu estou marcando nesse contato,
a Sarah,
a Sarah demorou,
a Sarah comprou através do e-mail 5,
mas a Sarah virou aluno,
eu vou lá olhar o perfil,
dela,
eu vou criar um segmento,
todo mundo que é aluno,
e que tem a tag,
clicou no e-mail 5,
né,
eu vou considerar o que em relação a Sarah,
a Sarah é uma pessoa que esperou 5 e-mails,
para poder comprar,
eu posso dizer que a Sarah,
ela tem um tempo de compra maior,
né,
então,
da Sarah,
eu não posso esperar uma compra imediata,
eu não posso esperar uma compra no impulso,
né,
talvez eu não,
não possa esperar da Sarah uma venda no Black Friday,
mas agora o custódio,
vamos supor,
o custódio,
ele veio aqui logo no princípio,
primeiro e-mail e já comprou,
ele só tem a tag do primeiro e-mail,
então,
o custódio já é um cara que eu posso pôr no segmento,
para fazer uma venda rápida,
uma promoção,
um Black Friday,
uma promoção de aniversário,
porque eu percebi que ele já comprou outros produtos meus,
na primeira comunicação que eu fiz com ele,
a Sarah não,
a Sarah foi na quinta,
né,
então,
como a minha campanha é uma campanha curta,
é,
eu,
claro que eu vou colocar a Sarah ali,
eu quero tentar vender,
mas eu já tenho um alinhamento de expectativa,
que talvez eu não venda para esse público aí,
talvez a Sarah não compre,
né,
eu vou arriscar,
mas o não eu já tenho,
entendeu pessoal,
essa questão aqui,
alguma pergunta aqui,
de você ir marcando os contatos,
ao longo da trilha da campanha,
a Donis aí,
pegou a Donis,
essa parte aqui da,
de você ir marcando ele?
Sim,
é porque eu também estou fazendo outra coisa aqui,
por isso que eu não estou,
eu estou dividindo a atenção,
tranquilo,
aí pessoal,
essa parte do clique,
ela é legal,
porque o clique,
ele é uma intenção real da pessoa,
como eu falei para vocês,
abertura de e-mail,
eu não vou ter tanta efetividade assim,
né,
mas além do clique,
né,
aqui no e-mail,
eu tenho algumas,
algumas outras,
é,
decisões aqui,
ó,
que eu acho que vale a pena também,
a gente acabar abordando,
deixa eu limpar aqui,
para ficar mais fácil para vocês,
ó,
então eu vou ter aqui,
ó,
por exemplo,
baixou um ativo,
então,
é,
esse ativo aqui,
né,
eu posso vir aqui,
baixou qualquer ativo dentro do e-mail,
mas olha só o que ele escreve ali,
ó,
selecione os ativos referente a esse,
esse disparador,
se nenhum ativo for selecionado,
o evento será disparado por qualquer um dos ativos,
então,
se eu tiver três links de ativo no meu e-mail,
qualquer um dos três,
ele considera aqui como verdadeiro,
mas eu posso vir aqui e especificar um ativo específico,
né,
especificar um ativo específico,
né,
posso vir aqui e falar assim,
ó,
tem que ser o ativo de acessor a página do curso de N2N,
né,
se ele baixar esse ativo aqui,
né,
eu posso vir aqui,
por exemplo,
e colocar ele numa outra campanha,
marcar uma pontuação para ele,
então,
é uma questão interessante também,
você colocar esses ativos no e-mail,
né,
aqui,
ó,
o dispositivo por onde a pessoa acessou uma página,
por exemplo,
né,
eu posso verificar se ela preencheu um formulário anteriormente,
então,
a pessoa entrou aqui,
eu mandei o e-mail para ela,
eu posso vir aqui e verificar,
ó,
o Luiz já preencheu um formulário de contato que eu tenho,
ou o Luiz já preencheu um formulário lá que eu uso para webinar,
sim,
então,
ele vai dar um positivo ou falso,
você pode verificar isso também,
né,
o Mautico,
pessoal,
tem um módulo nele,
que você pode configurar uma caixa de entrada,
para poder ler respostas de e-mail,
a ideia é muito boa,
mas na prática,
não fica legal,
não fica legal pelo,
não pelo corpo do Mautico,
mas pelo modo como os e-mails funcionam hoje,
a gente vive a era da privacidade,
tem uma série de coisas aí,
né,
e além do mais,
como a maioria das pessoas,
usam Gmail e Hotmail,
ou usam o Google Workspace,
né,
no e-mail empresarial,
ou o Office 365,
no e-mail corporativo,
esses dois,
eles mudam os cabeçalhos dos e-mails,
né,
então quando você receber uma resposta que vem de um desses dois,
que são os mais populares,
o Mautico vai conseguir identificar,
então na prática mesmo,
funciona muito pouco,
né,
eu tenho alguns clientes que usam,
essa questão aqui da resposta de e-mail,
mas não funciona 100%,
né,
eu prefiro não usar as coisas quando não são 100%,
de novo,
né,
não é a bug do mouse,
nada disso,
é o modo como o mercado se adaptou,
né,
a ideia é muito boa,
mas,
né,
infelizmente não,
não roda legal,
né,
ele verifica o cabeçalho,
ele verifica o e-mail que ele mandou,
e ele verifica o cabeçalho,
se tem aquele e-mail ali na resposta,
né,
mas o pessoal muda os cabeçalhos,
né,
então,
aí quebra,
né,
vamos supor,
quebra a verificação que ele faria,
né,
e eu tenho também aqui,
ó,
esse visitou uma página,
olha lá,
seleciona as páginas na quais esse disparo se aplica,
se nenhuma é selecionada,
a página é aplicada a qualquer página,
então,
se ele visitou qualquer página,
aqui,
né,
uma landing page sua,
ou uma URL específica,
olha que legal que tem aqui,
ó,
insira o URL da página,
em que você,
que você colocou o pixel de rastreamento,
então,
eu tenho que ter o pixel no meu site,
é possível usar o coringa,
né,
então,
produto,
barra,
um,
dois,
três,
coringa,
né,
esse coringa,
esse asterisco,
significa qualquer coisa depois que tiver ali,
tá valendo,
eu só quero verificar se é o produto um,
dois,
três,
às vezes pode ter o tm,
pode ter barra,
pode ter outras coisas depois ali,
né,
olha lá,
então,
eu posso vir aqui,
por exemplo,
ó,
e colocar,
é,
n8n,
o que eu tô pesquisando aqui,
qualquer página que o cara visitou,
que tem a palavra n8n,
né,
então,
assim,
é,
também é interessante,
você,
você verificar isso aqui,
a diferença aqui,
pessoal,
é que esse de cima aqui,
ó,
eu tô verificando se ele clicou num link do meu e-mail,
aqui,
eu tô verificando se ele visitou alguma página,
não corresponde ao e-mail que eu mandei,
então,
se,
vamos supor que eu tô verificando aqui,
ó,
eu mandei o e-mail pro custódio,
né,
e eu vou verificar aqui,
ó,
o custódio já mandou,
já acessou a Universidade Maltic,
será que o custódio já abriu essa página?
Se o custódio já abriu,
eu posso mandar um e-mail pra ele,
se o custódio não abriu essa página,
eu não tenho um histórico aqui do custódio de acesso naquela página,
eu posso mandar um outro e-mail pra ele,
né,
eu poderia até mesmo colocar isso aqui,
né,
assim,
ó,
eu mando o e-mail e verifico,
ó,
o custódio já visitou?
Já.
Então,
eu já posso dar uma pontuação pra ele,
né,
no meu caso,
pessoal,
é legal você pensar,
modelar a sua cabeça nesse sentido,
às vezes,
não importa por onde a pessoa clicou,
né,
se o custódio já visitou a página Universidade Maltic,
né,
por qualquer outro meio que ele foi lá e acessou essa página,
e pra mim o objetivo é esse,
eu quero saber se ele visitou lá.
Então,
eu mandei o e-mail,
mas beleza,
o custódio nem clicou nesse e-mail aqui,
mas ele já visitou,
eu posso usar esse,
esse,
esse,
essa artimanha,
né,
então,
o custódio clicou no link?
Clicou,
beleza,
não clicou no link,
mas ele já visitou a página anteriormente,
eu posso ir incrementando,
né,
a minha,
as minhas regras ali de negócio,
né,
então,
isso aqui também,
isso aqui,
pessoal,
dá um poder fantástico,
eu vou dizer pra você o porquê,
né,
tem também um autoconsulador que eu faço,
uma vez por mês,
que ele,
eles,
eles,
é uma empresa de linha de crédito,
então ele,
a pessoa poder obter empréstimo,
então o cara tem que acessar algumas páginas específicas,
uma das páginas que ele tem que acessar,
é a página de termos,
né,
porque naquela página de termos,
lá no finalzinho,
tem um concordo,
lá e avança,
e geralmente as pessoas já param no termo,
ela vê o termo,
ela desiste,
né,
e pra ele é bom isso,
ele fala,
só Luiz,
eu prefiro esse cara que desiste ali,
porque o lead pra mim é muito caro,
tem uma,
depois tem uma pessoa que vai conversar com ele,
então se ali o cara já viu que não serve pra ele,
ele tá economizando o tempo da galera depois,
né,
o tempo dos seres humanos,
vamos dizer assim,
né,
e aí ele verifica,
né,
nas campanhas dele,
ele verifica,
ó,
o Luiz já acessou minha página de termos,
ah,
o Luiz já acessou,
então beleza,
então ele,
ele não foi por esse e-mail aqui,
mas o Luiz já pelo menos já leu esses termos aí,
né,
então ele continua a campanha ali,
né,
é claro que quando a pessoa interage com o seu e-mail,
é mais rico, né,
é uma coisa mais interessante,
mas também é bom você vir aqui e olhar no histórico dela,
né,
eu mandei um e-mail pro custódio,
o custódio já acessou essa página,
alguma página que tá com esse e-mail anteriormente?
Sim,
então pra mim tá valendo também,
né,
lembrando que na jornada,
pessoal,
uma parte você quer a interação da pessoa,
a outra parte você só quer o conhecimento dela,
né,
então,
essas páginas de termos de uso,
software, né,
que tem que ter licença,
tem que ter pré-requisito,
então imagina que o Pepe vem de um software,
e o Pepe quer saber assim,
ó Luiz,
antes de eu mandar e-mail pra esse cara aqui,
ó,
eu quero saber se ele já visitou a minha página que fala sobre os requisitos,
é importante isso pra ele,
se ele não visitou,
eu vou mandar um outro e-mail,
que na copy desse e-mail,
eu já coloquei ali os pré-requisitos,
né,
agora se ele já visitou,
eu quero encurtar o e-mail pra ele,
e eu quero tirar essa parte do texto,
então pessoal,
é perfeitamente possível fazer isso,
né,
então,
você melhora muito a experiência do seu usuário,
a experiência com a sua copy,
com as suas campanhas,
se você já verificar o passado dele,
né,
e você pode verificar aqui quais são as páginas,
que ele acessou,
né,
pra você poder eliminar às vezes um e-mail a mais ali que você quer mandar,
ou até mesmo no próprio corpo do e-mail,
você poder tirar ali alguns parágrafos.
Beleza aqui pessoal,
essa questão aqui?
Algum comentário aqui em relação a,
aí se visitou uma página?
Tô tranquilo?
Aí pessoal,
o que acontece?
É,
a gente viu que então que temos aqui as decisões,
né,
o que a pessoa fez,
né,
o que a pessoa,
como que ela interagiu
com esse meu e-mail,
e além das decisões,
eu tenho esse vermelhinho aqui,
ó,
que são as condições.
Então,
o que é uma condição?
Uma condição é baseado num valor
de campo do perfil do contato.
Então,
olha que legal, né,
então,
vamos supor que eu mandei um e-mail aqui
de boas-vindas,
a pessoa acabou de entrar,
né,
na minha campanha,
é,
vou imaginar o seguinte,
eu já tenho uma base,
e nessa base,
eu já tenho uma série de informações ali,
né,
eu já tenho,
eu já tenho marcado aqui a Rose,
aluno,
eu já tenho,
eu já tenho previamente isso.
E,
e eu não,
assim,
eu nunca
me preocupei em mandar e-mail.
É,
essa é o caso mais cenário,
eu tenho,
eu tenho alguns clientes
que são empresas começando mesmo,
o cara,
nem a base ele não tem ainda,
né,
os contatos ele não tem,
ele vai estar formando ainda,
mas a grande maioria,
né,
a Sara tá aqui,
a Sara,
a grande maioria
são pessoas que já tem uma base de contato,
o cara já vai fazer a importação ali,
ele já vai subir os contatos.
Vamos supor que nessa daí dele subir,
ele subir ali os contatos,
ele marcou lá,
ele criou um campo boleando lá,
se o cara é cliente dele ou não,
né,
e ele vai criar uma campanha de boas-vindas.
Nessa campanha de boas-vindas,
né,
vamos chamar de boas-vindas,
é a primeira campanha
que uma pessoa entra,
e ele fala assim,
Luiz,
eu quero fazer uma campanha de boas-vindas,
mas eu já tenho cliente,
já tem pessoa ali
que é cliente meu há anos,
e eu não queria mandar
um e-mail me apresentando pra eles,
porque eles já me conhecem,
né,
mas eu tenho uma galera
que não é cliente,
que não é cliente meu,
mas tá na minha base,
e pra essa eu quero reforçar sim,
né,
eu quero que ele entre na campanha ali,
né,
e eu quero mandar esse e-mail pra ele.
É lógico que se eu for no segmento
e só filtrar pessoas que não são clientes,
é melhor, tá, gente?
Assim,
até aconselho você fazer isso.
Só tem que entrar aqui na campanha
quem merece estar na campanha.
E como que ela merece,
e aonde você faz isso?
No filtro do segmento.
Mas vamos supor que ele não fez, né,
então tá entrando todo mundo aqui,
todo mundo tá entrando aqui.
E ele vai mandar esse e-mail aqui, né,
ele vai disparar o e-mail aqui pra pessoa.
Então ele vem aqui, ó,
ele vem aqui,
ele pode fazer aqui, ó,
condição,
condição, ó,
ah, cadê aqui, ó,
é valor do campo do contato.
Então vamos supor que ele tem aqui,
ó,
ele tem um campo aqui
que ele quer falar assim,
ó, Luiz,
eu tenho um campo boleano,
é que eu não tenho campo boleano aqui,
mas vamos pegar aqui um campo de pontuação
e vamos ficar mais fácil de entender,
vai ficar uma coisa melhor.
Condição, ponto,
valor do campo do contato,
ponto,
ó lá.
Então,
a pessoa entrou na campanha,
eu vou fazer uma verificação aqui, ó,
se a pontuação dela é igual a zero,
então a minha verificação é essa, ó,
entrou na, beleza,
entrou uma pessoa na campanha,
ela tem zero pontos,
eu usei igual aqui, né,
ó,
então tem que ter zero pontos.
Por padrão no Mount,
um novo lead tem zero pontos.
Eu vou poder mandar um e-mail aqui.
Ah, não, Luiz,
essa pessoa,
ela tem um ponto,
dez pontos,
mil pontos,
então não é igual a zero,
eu posso vir pra cá.
Então,
na campanha,
eu não posso só,
não só posso obter informações
se clicou,
se abriu,
mas eu posso olhar pro contato
e de acordo com as informações
do contato,
eu posso continuar a minha campanha
pra uma situação
ou pra outra situação.
Então,
entrou a pessoa aqui,
eu vou ver aqui, ó,
a Rose,
acabou de entrar a Rose
na campanha aqui, ó,
a Rose tem pontuação?
Não,
nenhuma pontuação.
Então,
eu vou considerar que a Rose
é um novo lead.
Então,
eu vou mandar essa sequência
de e-mails aqui pra Rose,
porque ela é um novo lead,
por exemplo,
ó,
então eu vou mandar,
ó, tá,
meu mouse tá ruim, gente,
desculpa aí, tá?
Mas eu vou ter que trocar ele aqui,
acho que a pilha dele
tá falhando.
vai lá,
então,
tem zero ponto?
Tem,
então vai vir pra cá.
Não tem zero ponto?
Tem ponto positivo ou negativo,
não pode ser zero.
Então,
eu vou mandar uma outra
sequência de e-mails
pra Rose.
Vou vir aqui
e vou mandar uma outra
sequência pra ela.
Eu escolhi um outro e-mail
e vou pegar, pessoal,
essa questão aqui
de você poder usar
essa questão aqui
da condição aqui do lead.
Ô, Luiz.
Oi.
Essa condição
possui e-mail válido?
O Maltic,
ele verifica o quê?
Se tem um e-mail
cadastrado no contato
ou se o e-mail
que tá cadastrado
tá cadastrado
errado?
O Gmail da vida?
O que validação ele faz?
Deixa eu avançar
pra você ver aqui.
Olha lá.
Possui e-mail válido, né?
Vamos clicar nele aqui.
Aqui, ó.
Tem dois tipos
de validação, custódia.
Lá no e-mail first,
a gente também tem
uma API de validação
simples e a completa.
A validação completa,
que não é essa daqui,
ela faz o seguinte,
ela verifica
se o domínio existe,
ela faz um lookup
de domínio.
Então, você editou lá
luisiof.com.br
Ele vai verificar
se esse domínio
é registrado.
Entendeu não?
O meu caso não,
é luisiof.dev,
não é .com.br.
Então, já vai falhar ali.
Às vezes,
eu tenho domínio,
mas ele também verifica
se tem registros
do tipo MX,
que são os registros
que permitem
a entrada de e-mails,
né?
Pra poder mandar um e-mail
pra você poder receber esse e-mail.
Então, existe domínio?
Existe.
Existe MX?
Se tiver MX,
ele considera como ok ainda.
Mas se não tiver MX,
ele fala,
olha, não é válido
porque o Luiz não tem,
tem o site do Luiz,
mas não tem e-mail,
né?
Que é o meu caso aqui, né?
Eu tenho meu domínio,
mas não tem e-mail nele.
Então, ele faz
essas duas verificações
praticamente, né?
Ele verifica
se o domínio existe
e se tem um registro MX.
Entendeu?
O que não quer dizer custódio
nessa básica aqui, né?
Que ele vai mandar um e-mail
e verificar se testou.
Lá no e-mail first,
pra quem compra crédito lá,
eu mando,
eu simulo o envio pra você.
Então, eu abro uma conexão
com o seu servidor aí
e pergunto,
o custódio existe?
Existe custódio aí?
Existe.
Então, eu falo, beleza.
Se o seu servidor responder,
não, não conheço nenhum custódio aqui.
Aí, eu marco como balancer, né?
Mas, nesse caso aqui,
ele não chega a disparar nada.
Ele só vai verificar se existe.
Imagina esse custódio.
Uma coisa é eu passar na rua
e eu ver que a rua existe,
beleza,
e eu ver que o número
da casa existe.
Então, eu falo, ó,
pode ser que eu consiga
entregar aquela carta ali, né?
Porque a rua existe
e a casa existe.
É diferente eu bater na porta
e perguntar,
o Luiz mora aí?
Entendeu?
Que é mais ou menos,
é mais ou menos isso daí, né?
É o carteiro, né?
Ele deixa a carta
na caixinha de correio ali.
Ele faz isso.
Se a pessoa mora ali mesmo,
é outra história, né?
Entendeu essa questão aqui
do e-mail válido?
Entendi.
Mas já é alguma coisa, custódio.
Porque, assim, ó,
apesar de você não eliminar
alguns tipos de bounce, né?
Pelo menos esses bounces
da série 5.7 lá,
que é você pegar
domínio inválido,
não tem os registros DNS necessários,
pelo menos esse, né?
Você consegue eliminar
logo de cara aí, né?
Então, você poderia vir aqui
e falar, ó,
possui um e-mail válido?
Possui.
Então, aí sim.
Aí, possui um e-mail válido?
Não.
Aí, de novo, né?
Aí que entra a magia do N2N, né?
Lá no curso do N2N tem isso aí.
Quem for fazer o curso
de N2N com HubSpot.
Você poderia vir aqui, custódio,
e abrir um ticket no HubSpot
para alguém da sua equipe
verificar o motivo, né?
Verificar se a pessoa digitou errado,
bater lá no site,
ver se não tem mesmo, né?
Enfim, né?
Assim, tem uma ação manual,
vamos dizer, né?
Já é uma maneira de você
automatizar até isso, né?
Entrou.
Tem o mínimo possível
para poder receber e-mail?
Tem.
Não tem?
Descarta o cara.
Você pode até vir aqui
apagar ele, se quiser, né?
Ou adicionar ele aqui no...
Adiciona para o não
entre em contato, né?
Então, se o cara...
Aqui, vamos pegar o e-mail, né?
Se o cara nem tem...
Se ele nem tem um MX,
ele nem tem esse domínio aqui,
nada,
ele pôs qualquer coisa lá no meu...
Eu já marco direto
como eu ia de contato.
Pegou aqui?
Entendi.
Já é uma ajuda.
Já, já.
É, eu uso muito essa condição aí
em algumas campanhas
que o contato
está cadastrado
com o número de WhatsApp,
mas não tem e-mail,
aí só que eu tenho que mandar
uma mensagem para ele
de WhatsApp,
uma de e-mail,
aí eu verifico antes.
Se ele não tem cadastrado,
vai só a mensagem do WhatsApp.
Sim.
É bom dar uma...
Dar uma verificadinha mesmo.
Essa verificação dele
que é legal.
Aí, pessoal,
além de eu vir aqui, né?
A gente viu, então,
a questão de eu verificar
um campo, né?
Então, eu posso pegar
qualquer campo aqui, ó.
Qualquer campo.
O campo pessoal,
os campos que tem aqui, ó.
A data da última atividade, né?
Alguns campos, né?
Por exemplo,
só esse campo aqui
de data, né?
Eu posso vir aqui
e verificar, né?
O Luiz,
ele interagiu comigo
nesse ano.
Então, eu vou pegar
do dia 1º de janeiro,
que está bem oculto
aqui no meu.
Eita, nós.
Do dia...
Está no fevereiro.
1º de janeiro.
Nossa, começou
num sábado esse ano.
Beleza, hein?
Então,
o Luiz,
ele teve uma atividade
esse ano,
esse ano de 2022.
O Luiz falou alguma coisa
comigo?
Sim.
Então, eu posso
startar aqui.
Não, eu posso
startar uma outra campanha.
Eu posso pôr
uma repescagem de novo, né?
Eu posso adicionar ele
no momento em contato
e por aí vai.
Alguns campos, né?
Vamos pôr esses campos
numéricos e campo data.
Eu vou ter mais opções aqui, né?
Mas campo texto
também é legal, né?
Do e-mail aqui, né?
Quer ver?
É um campo do tipo e-mail.
O valor contém
arroba
gmail.com
Então, você imagina
que você montou
um e-mail
que para quem tem
e-mail
vai mandar um e-mail
e para quem não tem
e-mail
vai mandar outro.
Por que você pode
fazer isso aí?
Para baixar um aplicativo,
por exemplo.
Ah, você tem e-mail?
Tem.
Então, vou mandar
para...
Vou sugerir
para você baixar
para o Android,
por exemplo, né?
Quem tem e-mail
também pode pôr no iOS aí, né?
Mas dá para fazer
essas verificações
com o campo do contato.
Beleza?
Até aqui, pessoal.
A gente já passou aqui, né?
O possui e-mail válido.
Esse aqui também é legal, ó.
E esse aqui ajuda muito vocês
a não sobrecarregar
o Maltic, né?
Principalmente.
E também não sobrecarregar
o contato.
Então, imagina que
o custódio tem
três campanhas
que vendem
o mesmo produto.
E por qualquer motivo aí,
eu entrei em duas campanhas.
Então, eu entrei
em uma campanha
e ele tem uma outra campanha
também que vai mandar
e-mail falando
do mesmo produto.
E ele fala assim,
ó, Luiz,
antes de começar a campanha aqui,
ó,
eu quero verificar.
Então, ele entrou
nessa campanha aqui, ó,
eu quero verificar
se ele já está na outra.
Então, se ele já está na outra,
qual campanha,
custódio?
Aqui, ó,
campanha do WhatsApp.
É, aqui, ó,
posso pôr uma
a data que a pessoa
entrou também em tudo, né?
Então, eu posso usar aqui, né?
Mas vamos supor
que o custódio fala assim,
Luiz, se já estiver
nessa campanha do WhatsApp,
eu não quero fazer nada.
Eu vou deixar quieto aqui, ó.
Pode morrer aqui a campanha.
Agora, se ele não estiver
naquela campanha,
aí eu vou continuar aqui.
Então, é uma maneira
que você tem
de não sobrecarregar
o seu mouse, né?
Porque ele vai processar
menos campanhas aí.
E também não sobrecarregar
os contatos, né?
Se ele já está
numa campanha
e por algum motivo
ele entrou nessa,
eu quero tirar ele.
Eu vou falar,
ó, não vou continuar, não.
Então, se ele já estiver aqui
nessa campanha, né?
Eu vou, né?
Se ele já estiver na campanha,
ele vai empotrar aqui, né?
Então, eu não vou fazer nada.
Se ele não estiver
naquela campanha,
eu vou continuar aqui.
Vou mandar meus e-mails
para ele.
Pegaram aqui, pessoal?
É uma questão legal
de vocês pensarem também
nesse sentido de vocês
terem mais de uma campanha
rodando do mesmo assunto.
Se for um assunto diferente,
beleza, né?
A pessoa até entende.
Agora, imagina eu montar
três campanhas
da Universidade de Maltic.
E, por exemplo,
eu vou montar uma campanha
para quem é aluno antigo,
o custódio entra.
Eu vou montar uma campanha
para quem fez curso comigo
no ano passado,
o custódio também entra.
E eu vou montar uma campanha
para pessoas que participaram
dos meus webinars,
o custódio também entra.
Já pensou se cada campanha
dessa manda cinco e-mails,
o custódio vai receber
quinze e-mails
falando do mesmo curso?
De duas ou uma.
Ou ele compra
para que ele não aguenta mais
na custódio.
Pelo amor de Deus, Luiz,
eu vou comprar isso aqui,
mas não fala mais comigo.
Entendeu?
Brincadeira, né?
Que não vai acontecer isso,
mas a chance que tem
dele apertar um botãozinho
spam lá,
ou ele até sair da lista,
é enorme.
Então,
pensar bem nisso,
gente.
Se vocês têm várias campanhas
que estão atuando
com partes específicas
da base,
com copies específicas,
está tudo muito bonitinho.
Você só verifica
isso aqui.
O Luiz já está
numa campanha dessas?
Tá.
Então,
não vou continuar aqui com ele.
Deixa ele quietinho lá.
Beleza?
Aqui, pessoal.
E tem também
o caso, né?
O caso contrário aqui.
Vamos supor
que eu entrei aqui, né?
Entrei aqui nessa
campanha.
E essa campanha,
ela tem um pré-requisito.
Então,
eu vou verificar aqui, ó.
O Luiz,
ele já participou
dessa campanha aqui?
Não.
Não participou
dessa campanha aqui.
Dessa campanha
do WhatsApp.
Então,
eu posso vir aqui, ó.
E continuar aqui
e colocar o Luiz
na campanha.
Aqui, no caso,
não, né?
Luiz não participou
da campanha do WhatsApp,
eu posso vir aqui e falar,
não,
então, beleza.
Então,
eu vou colocar ele
na campanha do WhatsApp.
E acontece muito isso também.
de pessoas que fazem campanhas
só de verificação, né?
Então,
essa campanha do WhatsApp
vai mandar mais uma série
de e-mails também,
mas eu posso ficar fazendo
essa jogadinha,
verificar, né?
Ah, o Luiz acessou aqui?
Acessou?
O Luiz acessou ali?
Não.
Ah, então eu vou colocar ele também.
E aí eu venho aqui
e continuo com a minha campanha, né?
Continuo normal a minha campanha.
Mas é uma coisa interessante
de fazer, tá, gente?
Sim,
por consistência.
Então,
imagina que eu entrou
um lead aqui,
antes de eu falar
para ele
da Universidade de Maltic,
eu vou verificar,
ele já participou
de algum webinar?
Não.
Então,
eu vou pôr
em uma campanha
aqui do webinar meu também.
Então,
eu vou mandar um e-mail
para ele do webinar,
também vou mandar um e-mail
para a Universidade de Maltic
para reforçar ali.
Beleza, pessoal?
Essa parte aqui
da campanha?
Aqui,
eu tenho também
o dispositivo.
Ô, Luiz,
mas se dessas campanhas
que ele já passou,
se eu for desligando
a campanha lá
para aliviar o Maltic,
ele não vai funcionar
isso aí, né?
Que ele já passou,
ele considera
não poder apagar a campanha.
Mas se ela estiver desativada,
ele considera?
Considera.
Considera,
porque tem um registro
da pessoa lá na campanha
pelo ID dela.
Ah, tá,
ele verifica pelo ID,
ele não verifica
pelo status da campanha,
tá?
Beleza.
Então,
mesmo que a campanha
já acabou,
você já desabilitou ela,
dá para você verificar
isso aí,
se ele passou um dia
por lá,
entendeu?
Beleza?
Jóia.
Aí, pessoal,
eu tenho aqui
essa questão do dispositivo,
que é legal também,
que assim,
a gente tem muito cliente
que é software, né?
E o cara quer saber,
vamos supor,
o custódio,
ele navega num desktop?
O que é um desktop, né?
Um tipo de dispositivo desktop?
É um dispositivo,
um Windows, né?
Um macOS,
eles chamam de desktop, né?
Não necessariamente
é um notebook, né?
Um notebook que acho
que ele não vai ter aqui
a questão do notebook, né?
Ele vai considerar
como um desktop mesmo,
mas é um computador, né?
Ah,
o Adonis,
ele navega só em smartphone?
Ou ele também navega em tablet?
Eu uso o tablet mesmo, né?
Nem tá aqui o meu tablet,
mas eu uso um tablet mesmo,
um da Samsung, né?
Eu gosto muito
de navegar por ele.
No celular,
é mais e-mail
e as conversas, né?
Mas eu evito o máximo
de ficar sentado aqui na cadeira.
Mas assim,
eu entraria nesses dois aqui, ó.
Então,
a Rosa fala assim, ó,
Luiz,
eu quero saber
se o custódio,
se o custódio estiver navegando
num smartphone
ou num tablet.
Aqui, né?
O que mais que tem aqui?
Beleza,
só isso aqui mesmo.
Eu quero mandar,
eu tô considerando, né?
Se ele tem,
tá navegando aqui,
vou dar um exemplo só.
Meus pais
só navegam na internet
num PC.
Eles dificilmente usam
o Chrome no celular.
Eu já tentei
uma série de vezes,
nunca consegui.
Então,
eles, por exemplo,
eles não,
ia cair no falso aqui, ó.
Não navega, né?
Ele só navega
no desktop aqui, né?
No meu caso,
eu navego no smartphone
e no tablet.
Cai no true.
o custódio
ou a Rose
podia mandar um link
da loja do Kindle.
E na cópia do e-mail
ela podia falar,
olha, você pode adquirir
uma versão digital
do meu livro
que você pode instalar
em qualquer smartphone.
Só que ela tá mandando
isso pra uma pessoa
que está navegando
no smartphone.
É diferente.
Uma outra abordagem
legal pra caramba
que eu vi disso daqui
e eu até quero implementar
no meu
é em relação
ao Telegram.
Então,
se a pessoa já está
se eu peguei
ali com custódio,
tem no histórico
do custódio
que ele navegou
usando o celular,
eu já posso montar
um e-mailzinho
e pôr uma cópia
e já pôr até
o link da loja
pra ele clicar
no celular
e já abrir
na Play Store,
na Apple Store dele
o aplicativo
do Telegram.
Então,
é legal, pessoal,
porque você
continua a conversa
nele
sabendo em qual
o dispositivo
ele está
pra você poder
conseguir o seu
objetivo ali.
Então,
a pessoa que usa
muito o celular
ela vai ter
o Hotmart
tem, né,
aquele Hotmart
Sparkle lá
que é uma comunidade
que ele tem.
Poderia pegar
as pessoas que estiverem
ali e mandar
lá pra ele.
Ah,
o Luiz só navega
em desktop
e eu vendo
um software
que é de desktop.
eu vou poder
mandar esse
meu software
que é um link
pro Luiz
porque tá lá
no cadastro dele
que ele usa desktop, né?
Então,
fica legal, gente,
se vocês pensarem
nisso daqui, né?
A questão do dispositivo
dependendo do cliente
que vocês pegarem aí
fica legal também
de trabalhar
com eles aí, tá?
Hoje em dia
é assim, né?
Hoje em dia
é um marketing
baseado em telas, né?
Você tem que saber
em que tela
o cara tá, né?
Beleza?
Até aqui, pessoal?
essa questão
do dispositivo?
Pelas informações
que a gente olha
no Google Analytics
é 80%
é smartphone.
É smartphone.
E aí muda.
Eu acho que
esse é um dos grandes
problemas
além dos
analfabetos
funcionais
mas eu acredito
que seja
um grande problema
com relação
a prestar atenção
no e-mail.
O e-mail
ou mensagem
do WhatsApp
qualquer uma que seja
porque o cara
tá sempre correndo
com o smartphone
na mão pra cima
e pra baixo
e não presta atenção
em nada.
Até porque
que não
o que o Sode falou, né?
Quando você vai estudar
a parte aqui
dos habilidades
aqui nesse livro
é legal
porque ele fala
também
ele é atualizado, né?
Porque ele pega
parte dos aplicativos
também, né?
Isso que o Sode
falou é verdade.
Então imagina
que eu tenho
duas copies.
Eu quero verificar
que o Luiz
ele usa desktop
usa.
Então eu vou mandar
pra ele um e-mail
desktop.
Agora se eu verificar
que o Luiz
não abriu
eu vou verificar
o Luiz usa celular?
usa.
Então eu vou mandar
essa copy pra ele
aqui
que ela é menorzinha, né?
Ela é mais efetiva
um pouco mais agressiva
vamos dizer assim, né?
Na parte de venda ali
mas ela é menor
porque como eu tô vendo
que o Luiz
é um cara que só usa
o celular
eu vou evitar
mandar textão
pra ele, né?
Já basta o Facebook
com textão.
Então assim
é legal também, né?
Você aprimora
cada vez mais
as suas ações
as suas ações
de marketing aí
observando
o que a pessoa usa
pra consumir
o seu conteúdo, né?
Fica legal também
isso aí.
Pessoal, aqui também
tem a questão
das tags.
Então a Rose
entrou na minha campanha
né?
A Rose acabou
de estar aqui
na minha campanha
eu quero saber
se a Rose
tem a tag
N8N
tem a etiqueta
N8N
Então a Rose
entrou aqui
se a Rose
tiver a tag
N2N
eu quero mandar
um e-mail
A pra ela
é um e-mail
imagina que eu montei
uma mesma campanha
eu tenho duas copies
pra quem tem
a copy
N2N
eu escrevi
um e-mail
específico
pra quem tem
a tag
Maltic
eu marquei
escrevi
um outro e-mail
específico
mas os dois
tem o mesmo
objetivo
de vender
o curso
mas como a Rose
tem a tag
N2N
eu vou mandar
esse e-mail
pra ela
aí é beleza
a Rose
tem a tag
N2N
tem
eu vou verificar
aqui
não tem
o N2N
beleza
eu posso vir aqui
eu vou mandar
uma copy
pra ela
apresentando
pra ela
mandando um link
pra ela
falando
olha a Rose
eu fiz uma live
ano passado
falando sobre
o N2N
como integrar
com o Maltic
olha a Rose
sabia que eu
desenvolvi
boa parte
do Node
eu Luiz
né
boa parte
do Node
do Maltic
eu que desenvolvi
a opção
de pôr em campanha
tirar em campanha
mandar e-mail
marcar o bounce
então eu sou bem envolvido
lá com o projeto
não sei o que
pra ela que não tem
o meu tempo
pra tentar fazer ela
ganhar essa tag aí
de alguma maneira
né
agora se ela já tiver
eu avanço pra cá
então
isso aqui pessoal
também é muito legal
né
eu falei
a gente usa tag
pra marcar coisas
e você vai usar
isso aí pra verificar
alguma informação
do seu contato
então se o Luiz
já tem uma tag
específica
eu posso até
pular uma parte
da campanha
com ele
né
então
fica aí a dica
tá
de usar essa questão
aqui de tag
pra você verificar
né
vamos supor que a Rose
vai mandar
uma mensagem
aqui
nas condições
aqui né
né
pro
pro
custódio
e o custódio
tem uma tag lá
que ele já assistiu
o webinar
ele já participou
já baixou
a cópia do ebook
a amostra do ebook
ela tem todo
o histórico
do custódio
essa cópia
desse e-mail
pra um cara
que é assim
ele é diferente
né
dá pra você fazer
uma coisa mais pessoal
entendeu
agora aquele cara
que não tem nada ainda
já é uma questão
de mandar uma outra
cópia pra ele
marcando com tag
fica legal isso daí
beleza pessoal
essa questão da tag
também aqui
aqui ó
tem o proprietário
do contato
então eu consigo ver
quem que é o dono
do meu lead
a Sarah é o dono
do lead
eu posso seguir
minha campanha
pra lá
ou se não
são leads da Sarah
eu posso seguir
pra um outro caminho
por exemplo né
eu posso verificar
também
do mesmo modo
que eu faço
ali com
a campanha
e tudo
e com a tag
se a Rose
faz parte
do segmento
então a Rose
faz parte
do segmento
que eu tenho
aqui ó
conversões
faz
então eu posso
startar uma campanha
pra ela
a Rose
faz parte do segmento
não faz
então eu posso
startar uma outra
coisa de campanha
pra ela
isso aqui é muito
poderoso pessoal
de você poder
verificar isso daqui
na campanha
né
você ter esse
essa
essa
essa
essa
essa
condição aqui
de você verificar
se a pessoa
faz parte
de uma campanha
ela tem ou não
uma tag
ela faz parte
do segmento ou não
né
isso aí muda
sua cópia
você vai
funilando
lembrando sempre
né gente
por mais que seja repetitivo
né
evitar de mandar
a mesma coisa
pra todo mundo
vamos começar
a agrupar um pouquinho
mais as pessoas aí né
isso aqui a gente viu
né
aqui pessoal
é
vamos supor que o custódio
participou de vários
webinars né
e ele
e eu usei um formulário
aqui na origem
dessa
dessa campanha
ela não é uma campanha
de
de
de
de
segmento
é uma campanha de formulário
e aí o custódio
falou assim
ah Luiz
eu coloquei um campo
no formulário
mas eu não salvei
a informação dele
mas você pode
verificar ainda
esse campo
dentro da campanha
é uma coisa que a gente
não faz
geralmente eu ponho
a gente não usa
forma de campanha
e a gente salva
todos os dados né
mas pra quem
quer usar um forma
de campanha
específico
e quem quer
criar um campo
no formulário
e não salvar
o campo né
também não vejo
muito motivo
pra acontecer isso daí
você pode ainda
verificar ele
dentro de uma campanha
ainda tá
pessoal
alguma questão aqui
em relação a esses
essas condições
ou as
as decisões
aqui das
das campanhas
alguém tem algum comentário
aqui
fazer
isso aqui é importante
tá
porque isso aqui
que eu falei pra vocês
né
esse aqui é o tipo
de coisa
que as vezes a gente
não dá muito valor
no dia a dia
assim
mas faz
faz toda a diferença
né
pro uso
da ferramenta
e conhecer né
conhecer a questão
do dispositivo
o custodio perguntou
ali a questão
do e-mail
válido
verificar se tá
no segmento
ou não
né
isso aí muda
muito pessoal
assim
é o que eu falo
pra vocês
o que que dá
resultado
é o capricho
que você tem
em fazer
e no marketing
capricho
não significa
montar
a landing page
mais bonita
mas é você
dedicar um tempo
e montar
uma copy
adequada
pra aquele cara
né
o Luiz
tá no segmento
cliente
tá
então eu vou
convidar ele
o meu webinar
dando um link
direto da live
já dou o ativo
pra ele da live
não vou
não vou nem falar
pra ele acessar
a landing page
né
o Luiz
não é meu cliente
então eu vou
colher informações
do Luiz
ó Luiz
acesse esse
meetup
aqui por exemplo
que ali você vai
se cadastrar no meetup
lá pra você poder
acessar aqui
um webinar
isso aí faz
toda a diferença
pessoal
você chegar nesse
ponto de customização
esse que é o capricho
que eu acho que a gente
tem que ter
e cada vez menos
a gente tá tendo
né
são pequenos detalhes
mas que faz
muita diferença
pra quem vai
pra quem quer
realmente ter efetividade
aí no marketing
né
beleza aqui pessoal
essa parte aqui
essa aula então
na próxima aula
a gente vai falar
sobre relatório
tá bom
agora na aula das três
beleza
então vejo vocês
aqui a pouco
até mais pessoal
