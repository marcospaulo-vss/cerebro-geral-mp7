---
tipo: transcricao-aula
curso: Formação - Promova Web
especialista: Luiz Eduardo Oliveira Fonseca (Promovaweb)
modulo: "04. Automação WhatsApp"
submodulo: ""
tag: "#F402"
message_id: 404
tamanho_mb: 188.87
atualizado: 2026-10-19
---

# #F402 22. Integração do N8N com Evolution API - Configurando os Eventos da Evolution API

- **Curso:** [[cursos/formacao-promova-web/CURSO|Formação - Promova Web (Luiz Eduardo Fonseca)]]
- **Módulo:** `04. Automação WhatsApp`
- **Tamanho do Arquivo Original:** `188.87 MB`
- **Cérebro de Referência:** [[cerebros_referencias/Luiz_Eduardo_Promovaweb/PERFIL_E_FRAMEWORKS|Dossiê Promovaweb]]
- **Voltar ao Índice:** [[cursos/formacao-promova-web/00_INDICE_FORMACAO_PROMOVA_WEB|Índice de Aulas]]

---

## ⏱️ Transcrição Detalhada com Carimbos de Tempo

[00:00 - 00:14] Pessoal, então nesse módulo aqui, eu vou passar com vocês pelos eventos da Evolution API, que é um ponto importante que tem que considerar aqui, e eu acho que no dia a dia vocês vão acabar utilizando para alguma coisa, né?
[00:16 - 00:24] Até a Evolution 1, pessoal, a Evolution 1, vamos pegar a Evolution 1 até o começo desse ano, que ela foi lançada no meio do ano passado, para o começo desse ano.
[00:26 - 00:31] A gente usava muito essa questão de Webhook e também de fila, para poder montar bot.
[00:32 - 00:48] Não que hoje não dê para fazer isso, mas é que hoje, como a Evolution tem as integrações já aqui dentro, diminuiu muito o uso desse uso dos eventos aqui de Webhook, ou de Rabbit, no caso, para você poder montar os seus bots.
[00:48 - 00:56] Então agora eu tenho aqui já o DeFi, eu já tenho o Chatwoot, eu já tenho o Typebot, então matou a pau aqui essa questão, né?
[00:56 - 01:06] E também tem esse bot Evolution, que a gente vai ver mais para frente, mas ele é melhor ainda para você fazer bot por ele do que através aqui de ou Webhook ou do Rabbit.
[01:06 - 01:27] O primeiro ponto aqui, pessoal, que vocês têm que ficar atentos, é a diferença dos eventos do Rabbit para os eventos do Webhook, que é o seguinte, no Webhook, pessoal, no Webhook normal, eu vou ter um problema ali, que eu só tenho uma chance para receber aquilo ali.
[01:28 - 01:38] Se der algum problema, Luiz, travou, deu pau, o meu sistema estava offline, não sei, acontecia alguma coisa, qualquer coisa que aconteceu, você não vai receber aquela mensagem.
[01:38 - 01:42] A Evolution não vai fazer uma segunda chamada para você poder receber aquilo ali.
[01:43 - 01:50] Então, pessoal, na prática, é um pouco problemático isso daí, por isso que existe a fila, no curso que eu falo para vocês, gente, vamos usar fila, usar fila.
[01:50 - 02:03] A pessoa até brinca, né, que fila é vida, né, porque a fila, ela permite que você tenha uma, que a Evolution tenha uma assertividade muito melhor para poder incluir o item na fila e depois também para eu poder buscar o item na fila.
[02:04 - 02:15] Então, você vir aqui e usar na Evolution a integração com o Rabbit, você está economizando tempo e paciência e o workflow, porque aqui no Webhook, pessoal, o que ia acontecer?
[02:15 - 02:31] Você ia receber no Webhook, ia montar um workflow que ia ter um node Webhook e um node Rabbit para poder jogar isso aqui na fila, né, agora não, agora eu já posso vir direto e jogar direto na fila, o que é muito melhor, muito melhor.
[02:31 - 02:44] Então, no caso, pessoal, a não ser que você realmente queira bater o pé e utilizar isso daqui, a minha nota de 0 a 10 é 5 para o Webhook, tá, justamente por problemas de entrega.
[02:44 - 02:53] Se caiu, pessoal, perdeu, não tem muita chance. Fora isso, ok, sem problema nenhum, mas é um grande risco, é um baita de um problema, tá, gente?
[02:54 - 03:00] Outro ponto importante, pessoal, para vocês usarem aí o Webhook, é caso vocês não estejam usando o NHN.
[03:00 - 03:04] Vamos lembrar que o Zapier, vamos lembrar que o Make não tem suporte para filo, tá, gente?
[03:05 - 03:09] Os caras estão aí, eles estão lá no ano 2000 ainda, nesse sentido.
[03:09 - 03:12] Então, ali você vai ter que enviar o Webhook.
[03:13 - 03:17] Com uma diferença, que ali eu tenho uma altíssima disponibilidade.
[03:18 - 03:23] Não sei se vocês já jogaram o Webhook no Zapier, no Make, você pode tacar o terror ali que ele aceita.
[03:23 - 03:25] Ele aguenta uma carga muito grande.
[03:25 - 03:27] O que já não acontece tanto com as nossas aplicações, né?
[03:27 - 03:30] Eu tenho que gerenciar escalabilidade, eu tenho que criar réplica.
[03:31 - 03:34] Dá um pouquinho mais de trabalho fazer isso aí dessa maneira.
[03:35 - 03:41] Então, pessoal, no geral, no dia a dia, na prática, vamos usar o Webhook só se você não for usar o NHN.
[03:41 - 03:47] Se você for usar o NHN e você quer receber esses eventos, vamos logo de cara para o Habit.
[03:47 - 03:51] Aí você não perde tempo, você não perde dinheiro, tempo é dinheiro, né, pessoal?
[03:51 - 03:57] Você não perde paciência, você corre menos risco, não corre risco aí das coisas darem errado, tá?
[03:58 - 04:05] Só que antes de você vir aqui e habilitar, pessoal, os Webhooks do Habit, vamos dar uma verificadinha no seu stack, tá?
[04:05 - 04:09] Vamos vir aqui no seu stack, você vai achar aqui o seu stack da Evolution.
[04:11 - 04:14] E lá na Evolution vai ter uma conexão com o Habit.
[04:15 - 04:18] Aqui, ó, Habit MQ enable igual a true.
[04:19 - 04:22] Então, eu estou habilitando a integração com o Habit.
[04:23 - 04:26] Aqui você vai colocar a string de conexão para o seu Habit.
[04:27 - 04:31] Então, é a MQP, que é o protocolo do Habit, dois pontos barra barra.
[04:31 - 04:33] O nome do usuário, dois pontos a senha.
[04:34 - 04:36] O meu aqui é assim, pessoal, para fim didático.
[04:36 - 04:39] Pelo amor de Deus, nunca criem um usuário de senha desse aqui, tá?
[04:39 - 04:41] Esse aqui não usa para nada, é só de exemplo mesmo, tá?
[04:42 - 04:46] O endereço do seu Habit, dois pontos a porta, barra default.
[04:46 - 04:50] Default é o virtual host, padrão aqui da Promove Web, a gente usa esse default.
[04:51 - 04:55] Lembrando, pessoal, que é o nome que eu criei, isso daqui, o padrão do Habit é o barra só.
[04:56 - 04:57] Não tem o default ali, tá?
[04:57 - 05:00] Eu coloquei o nome para ficar mais simples para vocês, tá bom?
[05:01 - 05:05] Então, aqui, pessoal, é importante habilitar esses dois.
[05:06 - 05:10] Aqui, ó, eu recomendo que vocês não coloquem essa opção aqui.
[05:10 - 05:12] Habit MQ Global Enable.
[05:13 - 05:19] Porque aqui, pessoal, eu vou estar armazenando, eu vou estar recebendo o Webhook de tudo que aconteceu na minha Evolution,
[05:19 - 05:20] de qualquer coisa da minha Evolution.
[05:21 - 05:22] Aí vira bagunça.
[05:22 - 05:26] Porque o legal da Evolution, pessoal, e o Davidson fez um trabalho maravilhoso com a gente aqui,
[05:26 - 05:30] ele permitiu que eu escolhesse só os eventos que eu quero receber.
[05:31 - 05:34] Então, eu acho que convém, no dia a dia, na prática,
[05:35 - 05:37] você vir aqui e desabilitar o Webhook Global,
[05:38 - 05:40] habilita o Habit, tá?
[05:40 - 05:41] Deixa habilitadinho o Habit.
[05:41 - 05:44] Aí eu posso vir aqui, na interface da Evolution,
[05:45 - 05:49] e eu configuro quais são os eventos que eu quero receber.
[05:49 - 05:51] Isso, pessoal, por instância.
[05:51 - 05:53] Então, ó, essa aqui é uma instância.
[05:54 - 06:01] Nessa instância, eu vou ter aqui, eu vou vir nessa instância no Habit dessa instância e escolher.
[06:01 - 06:05] Essa daqui, ó, eu quero receber um Webhook se alguém me ligar.
[06:05 - 06:07] Pra poder registrar lá isso daí.
[06:08 - 06:11] Ah, eu quero receber um Webhook a hora que a aplicação iniciar.
[06:11 - 06:16] Então, se travou o sistema, se ele reiniciou, o contábil caiu.
[06:16 - 06:17] Sei que vocês vão gostar disso daí.
[06:17 - 06:19] O contábil caiu, voltou.
[06:19 - 06:19] Parece feijonino, né?
[06:19 - 06:20] O contábil caiu!
[06:20 - 06:21] Uh, é mentira!
[06:22 - 06:27] Então, assim, tudo que acontecia ali, pessoal, eu quero vir aqui e eu quero receber esse feedback aqui, tá?
[06:29 - 06:32] Então, é legal, porque eu vou até acelerar pra vocês verem aqui, ó.
[06:32 - 06:37] A gente tem, pessoal, uma série de opções aqui, ó, dessas integrações.
[06:38 - 06:42] E você vai vir aqui, por padrão, eu acho que vem todo desmarcado.
[06:42 - 06:47] Você vai vir aqui e você vai escolher qual que você quer, tá, gente?
[06:47 - 06:48] Então, você vai ter que vir aqui e ticar.
[06:49 - 06:55] Eu, particularmente, acho legal, gosto da ideia de marcar o de ligação.
[06:56 - 06:59] Também gosto de marcar esse daqui de Application Startup.
[07:00 - 07:04] Só pra eu ter registrado ali, caso reinicie, caso trave alguma coisa.
[07:04 - 07:07] Eu gosto de ter essa marcação aqui, tá?
[07:07 - 07:08] Desse webhook.
[07:08 - 07:11] Eu também gosto aqui, ó, do...
[07:11 - 07:11] Cadê?
[07:14 - 07:14] Contacts.
[07:15 - 07:16] Contacts Update.
[07:17 - 07:18] Contacts Up Search.
[07:19 - 07:25] Eu vou deixar pra vocês depois uma colinha com todos os webhooks e a explicação de cada um deles, tá?
[07:26 - 07:31] Também acho legal, pessoal, essa minha Evolution aqui, eu ignorei grupo.
[07:31 - 07:32] Eu não recebo nada de grupo nela.
[07:33 - 07:37] Mas se você recebe dados de grupo, esse webhook aqui, pessoal, esse aqui é legal,
[07:37 - 07:41] porque eu vou receber quando uma pessoa entrar ou sair do meu grupo.
[07:41 - 07:42] Então, é um ponto importante.
[07:43 - 07:45] Esse de Grupo Update aqui já é um pouco diferente.
[07:45 - 07:50] É quando eu for lá e mexer no grupo, atualizar os dados no grupo, tá?
[07:50 - 07:52] Também acho legal, pessoal, receber aqui...
[07:53 - 07:54] Esse daqui, ó, cadê?
[07:56 - 07:58] O QR Code Update.
[07:58 - 08:02] Que aqui você vai poder receber na sua fila os QR Codes.
[08:02 - 08:07] Pro uso da fila, fica um pouco diferente, pessoal, porque o QR Code dura 30 segundos.
[08:07 - 08:10] Então, eu teria que colocar na fila e ler esse QR Code em 30 segundos.
[08:11 - 08:14] Geralmente, a gente não vai funcionar assim, mas você pode...
[08:14 - 08:19] Até mesmo pra fim de histórico, pra algum tipo de informação aí, você poder receber isso aí lá, tá?
[08:20 - 08:22] O Message Up Search, cadê aqui, ó?
[08:22 - 08:24] Message Up Search, eu também acho legal.
[08:25 - 08:26] Message Update.
[08:26 - 08:27] Também é legal.
[08:27 - 08:29] O Presence Update também é legal.
[08:30 - 08:31] Pessoal, Presence Update.
[08:31 - 08:32] A pessoa está online.
[08:32 - 08:34] Ela está com o WhatsApp ligado.
[08:34 - 08:35] Você vai receber um e-book disso daí.
[08:36 - 08:37] Isso aqui é muito bom.
[08:37 - 08:39] Até pra você poder fazer algum tipo de...
[08:39 - 08:41] De callback automático ali, né?
[08:42 - 08:45] O Message Up Search é quando eu enviar ou receber uma mensagem.
[08:46 - 08:47] Então, eu vou receber isso aí na fila.
[08:48 - 08:50] Pra poder fazer algum tipo de processamento também, tá?
[08:51 - 08:52] E o Update, pessoal, quando eu...
[08:52 - 08:55] Por exemplo, quando eu mando a mensagem, ela é pending.
[08:55 - 08:59] Ou seja, essa mensagem saiu do meu WhatsApp, mas ela não chegou no destino ainda.
[09:00 - 09:01] Que é aquela primeira barrinha do WhatsApp.
[09:02 - 09:06] Assim que chegar aquela primeira barrinha, eu recebo um update falando que recebia a mensagem.
[09:07 - 09:07] Quando a pessoa lê.
[09:08 - 09:12] E se no WhatsApp dela está com conformação de leitura, está permitido saber que as pessoas leram.
[09:13 - 09:16] Aí eu vou receber um segundo update falando assim, ó, aquela mensagem que você mandou.
[09:16 - 09:18] Ela não só chegou, mas a pessoa leu.
[09:19 - 09:19] Então, também é interessante.
[09:20 - 09:27] Isso daqui, pessoal, de novo, pro uso, nosso uso atual, eu geralmente não vou usar isso daqui pra montar um bot.
[09:27 - 09:29] Eu vou usar isso daqui, pessoal, pra sincronizar o sistema.
[09:30 - 09:32] Ao longo do curso, a gente vai ver o uso do Maltic.
[09:32 - 09:35] Eu vou usar esses webhooks aqui pra poder alimentar o meu Maltic.
[09:36 - 09:40] Então, assim que a pessoa entrou num grupo, eu vou poder vir aqui no meu...
[09:40 - 09:47] Baseado aqui no meu grupo update, eu vou poder informar pro Maltic que o fulano de tal entrou em tal grupo.
[09:48 - 09:54] Assim que a pessoa me mandou a mensagem, eu vou poder vir aqui, né, através aqui do mensagem Upsert,
[09:54 - 09:59] eu vou poder vir aqui e informar pro Maltic, olha, essa aqui foi a última vez que eu conversei com essa pessoa.
[10:00 - 10:03] Pra depois poder segmentar minha base, fazer tudo isso daí, né.
[10:03 - 10:10] O próprio Presence Update também, você poderia utilizar só pra marcar ali que a pessoa foi vista, né.
[10:10 - 10:15] Eu acredito, depois eu vou confirmar com você, mas eu acredito que quando você é bloqueado pela pessoa,
[10:16 - 10:18] você não recebe mais o Presence Update, tá.
[10:19 - 10:26] Então, esses webhooks, nesse contexto aqui, pessoal, você vai utilizar tanto o webhook normal quanto o do Habit
[10:26 - 10:28] pra você poder alimentar outros sistemas, tá.
[10:28 - 10:33] É muito bom você fixar isso na sua mente, porque nessa versão da Evolution, pessoal,
[10:34 - 10:37] como eu tenho aqui essas integrações muito avançadas,
[10:37 - 10:41] eu realmente não preciso mais isso aqui pra poder montar bot, né.
[10:42 - 10:47] Até pra quem monta bot de NHN, esse bot Evolution aqui, ele é uma opção muito melhor
[10:47 - 10:52] do que eu usar propriamente tanto o webhook quanto aqui o Habit, tá.
[10:52 - 11:01] Então, depois que você veio aqui e preencheu tudo, você veio aqui e escolheu quais são os webhooks que você quer receber,
[11:01 - 11:06] tem que lembrar de vir aqui em cima e marcar, né, marcar que você quer ativar.
[11:06 - 11:10] Então, eu tenho que configurar lá no meu stack, também tem que ativar aqui.
[11:10 - 11:12] É só você vir aqui e apertar o salvar.
[11:13 - 11:19] Assim que você apertou o salvar, pessoal, ele dá uma mensagem pra você ali que o Habit foi configurado com sucesso, né.
[11:20 - 11:26] Você já vai começar a receber no seu Habit essas mensagens, essas mensagens do webhook.
[11:26 - 11:30] É legal porque o que o Davidson fez aqui que eu achei muito interessante.
[11:31 - 11:33] Isso aqui, pessoal, não é um padrão do Habit, tá.
[11:33 - 11:35] É importante entender isso daí, não é o padrão do Habit.
[11:35 - 11:42] Se você for pesquisar uma leitura do Habit, eles não falam pra fazer assim, mas na prática não muda nada.
[11:43 - 11:48] Boa prática, pessoal, a gente tem que seguir ao máximo possível, mas não é uma coisa ferro e fogo.
[11:49 - 11:51] Não é, nossa, só porque não é boa prática eu não vou fazer.
[11:52 - 11:53] Não, você vai avaliar.
[11:53 - 11:55] Qual que não é a boa prática?
[11:55 - 11:59] É a gente separar nome de fila por ponto, né.
[11:59 - 12:03] Geralmente a gente usa o underline pra separar nome de fila, tá.
[12:04 - 12:09] Mas ele escolheu o ponto e tecnicamente, pessoal, não tem problema nenhum, vai funcionar normal.
[12:10 - 12:14] Se você for pegar um cara muito puritano de Habit, talvez ele vai falar, é, tá com ponto ali, né.
[12:15 - 12:20] Mas no geral, pessoal, o underline, o ponto, dá na mesma, vai funcionar igual.
[12:21 - 12:23] Não vai ter nada que vai mudar isso daqui, tá.
[12:24 - 12:28] Só que como eu sei que eu tenho aqui na promo web, tanto o iniciante como os caras mais experientes,
[12:28 - 12:31] os caras mais experientes torcem um pouco o nariz por causa disso daqui, tá.
[12:31 - 12:33] Mas, bobeira, tá, gente.
[12:33 - 12:35] É perder tempo à toa com isso daqui, tá.
[12:36 - 12:40] Conforme for acontecer nos eventos, conforme eu vou recebendo mensagem,
[12:40 - 12:45] pessoas entram e saem de grupo, conforme, de acordo com o que você escolher aqui,
[12:45 - 12:50] ele vai vir aqui, pessoal, e ele vai começar a criar automaticamente pra vocês as filas.
[12:50 - 12:54] Então, você não precisa vir aqui e criar nada, tá, nada.
[12:54 - 13:00] Eu simplesmente preciso colocar uma conexão correta aqui, tá.
[13:00 - 13:06] Coloquei uma conexão correta, assim que eu ativar isso aqui na Evolution, ele já vai começar a criar pra você.
[13:07 - 13:12] Tá, então, economizou um meio dia de trabalho com certeza aí.
[13:12 - 13:14] Pessoal, vamos colocar na ponta do lápis assim, ó.
[13:14 - 13:18] O meio dia de trabalho, com certeza você ganhou aí da Evolution fazer isso daí.
[13:19 - 13:20] Então, vai ficar assim, ó.
[13:21 - 13:23] Pessoal é o nome da minha instância.
[13:23 - 13:25] Então, vai ficar o nome da instância lá.
[13:25 - 13:26] Minha instância se chama Pessoal, pessoal.
[13:27 - 13:28] Pessoal, pessoal, né.
[13:28 - 13:29] Ficou muito pessoal ali.
[13:30 - 13:34] Pessoal.chats.update, que é o evento.
[13:34 - 13:36] Então, vamos ver de novo lá o evento, ó.
[13:38 - 13:40] Pessoal.chats.underline.update.
[13:40 - 13:43] Então, ele colocou dessa maneira aqui, ó.
[13:44 - 13:46] Connection.update.
[13:46 - 13:48] Contacts.update.
[13:48 - 13:50] Messages.update.
[13:50 - 13:52] Messages.upsearch.
[13:52 - 13:53] Tá, então.
[13:53 - 13:54] Ficou dessa maneira, pessoal.
[13:55 - 13:57] Tá em inglês plano pra você ler.
[13:58 - 14:02] O nome da instância.grupodeevento.evento, tá.
[14:03 - 14:04] Então, ficou assim.
[14:04 - 14:06] Não tem, pessoal, não tem segredo aqui.
[14:06 - 14:08] O que você colocar aqui, ó.
[14:08 - 14:11] É só você trocar o underline pelo ponto.
[14:11 - 14:12] Um trabalhinho a mais.
[14:13 - 14:15] Não precisa abrir item no fórum por causa disso.
[14:15 - 14:16] Não precisa comentar no vídeo.
[14:16 - 14:19] Luiz, aqui tá um nome, aqui tá outro.
[14:19 - 14:20] Só mudou o ponto, pessoal.
[14:20 - 14:25] Então, é um trabalhinho mais simples pra vocês aí, tá.
[14:25 - 14:28] E esses eventos, só pra recapitular, pessoal.
[14:28 - 14:30] Antes da gente passar aqui pro próximo vídeo.
[14:31 - 14:33] Esses eventos, eles são extremamente úteis.
[14:34 - 14:35] E isso aqui, pra mim, pessoal.
[14:35 - 14:38] Eu, na minha visão, eu tenho uma visão muito mais de marketing.
[14:39 - 14:44] Isso aqui é maravilhoso pra você poder conhecer melhor o lead, entender melhor o lead.
[14:45 - 14:47] Pra você poder colher informações das pessoas.
[14:48 - 14:52] Eu saber quanto tempo uma pessoa está num grupo é maravilhoso, pessoal.
[14:52 - 14:53] Olha só.
[14:53 - 14:55] Vamos pegar aqui só um exemplo.
[14:55 - 14:55] Só.
[14:56 - 15:00] Aquele weberhook que informa que o fulano de tal entrou tal dia no meu grupo.
[15:00 - 15:01] Só esse weberhook aí.
[15:02 - 15:05] Eu consigo mandar uma mensagem, fazer uma copy pra quem é recente.
[15:06 - 15:08] Quem é recente, pessoal, talvez não saiba da comunidade.
[15:09 - 15:10] Talvez não saiba dos vídeos do YouTube.
[15:11 - 15:14] Talvez não saiba das mensagens que eu uso no Luma.
[15:14 - 15:17] Eu posso até mesmo enviar uma mensagem no privado pra ela.
[15:18 - 15:18] Ou falando de tal.
[15:19 - 15:20] Obrigado por participar e dar pra mover.
[15:21 - 15:21] Eu sou o Luiz.
[15:21 - 15:22] Eu sou o admin do grupo ali.
[15:23 - 15:24] Seja bem-vindo.
[15:24 - 15:24] E, ó.
[15:24 - 15:29] Aqui você vai ter o acesso aos nossos...
[15:29 - 15:30] Às nossas lives.
[15:30 - 15:32] Aqui tem a nossa comunidade.
[15:32 - 15:33] Caso você queira participar da nossa comunidade.
[15:34 - 15:35] Pronto.
[15:35 - 15:37] Assim, eu posso pegar só essa fatia.
[15:38 - 15:38] Só essa galera.
[15:39 - 15:40] E o contrário também, pessoal.
[15:40 - 15:41] Eu posso pegar ali, né?
[15:41 - 15:43] Conforme o tempo for passando.
[15:43 - 15:44] Que eu não tenho como fazer seu retroativo.
[15:45 - 15:48] Eu posso pegar ali quem entrou no meu grupo há muito tempo atrás.
[15:49 - 15:51] Daqui a seis meses que eu colhi informação.
[15:51 - 15:53] Eu vou saber quem entrou no meu grupo seis meses atrás.
[15:54 - 15:56] Então, esse cara que já tá há um bom tempo na minha comunidade.
[15:57 - 16:00] Eu vou poder chegar e fazer uma outra copy pra ele.
[16:00 - 16:01] Fulano.
[16:01 - 16:03] Obrigado por acompanhar nosso projeto há muito tempo.
[16:03 - 16:05] Tá aqui um cupom de desconto pra você.
[16:05 - 16:05] Por exemplo.
[16:06 - 16:06] Tá aqui, ó.
[16:06 - 16:07] Uma live que eu vou fazer.
[16:08 - 16:09] Você quer participar lá.
[16:09 - 16:10] Eu sei que você já tá há um bom tempo.
[16:10 - 16:11] Já conhece bem a sua empresa.
[16:11 - 16:12] Já conhece suas copies.
[16:12 - 16:14] Talvez já participou de um monte de coisa.
[16:14 - 16:15] Isso aqui, pessoal.
[16:15 - 16:16] É informação válida.
[16:17 - 16:18] Pro marketing, isso aqui vale.
[16:18 - 16:20] Então, acho que é interessante até.
[16:21 - 16:22] Vocês tendo uma visão mais dessa.
[16:22 - 16:24] De fazer um banco.
[16:24 - 16:25] Armazenar isso daqui.
[16:26 - 16:27] Num alt que fica muito bom.
[16:27 - 16:29] Porque o item fica acionável.
[16:29 - 16:31] Ou seja, eu posso fazer alguma coisa com isso.
[16:31 - 16:33] Ou mesmo que se você salve num banco de dados.
[16:34 - 16:36] Só pra ir lá e consultar depois.
[16:36 - 16:37] Só pra você poder ir lá bater ou fazer uma estatística.
[16:38 - 16:38] Montar um gráfico ali.
[16:39 - 16:42] O principal, pessoal, é que são informações valiosíssimas.
[16:42 - 16:44] Sobre interação do contato.
[16:45 - 16:46] Dia que ele falou com você.
[16:46 - 16:48] Dia da semana que ele falou com você.
[16:48 - 16:49] A hora do dia que ele falou com você.
[16:50 - 16:51] Foi tarde, manhã ou noite.
[16:52 - 16:54] Você consegue saber qual foi a última vez que ele falou com você.
[16:55 - 16:55] Você consegue saber, pessoal.
[16:55 - 16:58] Se as mensagens que você enviou chegaram.
[16:58 - 17:00] Eu posso enviar uma mensagem pra uma pessoa que me bloqueou.
[17:01 - 17:02] Essa mensagem não vai chegar pra ela.
[17:03 - 17:05] Então, eu não vou receber aqui o mensagem de update.
[17:05 - 17:07] Me avisando que a mensagem foi entregue.
[17:07 - 17:09] Eu posso não receber o de lido.
[17:09 - 17:09] Porque ele pode não ler.
[17:10 - 17:10] Ele pode apagar.
[17:10 - 17:11] Ele pode configurar lá.
[17:12 - 17:14] Pra informar que ele não quer que as pessoas saibam.
[17:14 - 17:15] Que ele lê a mensagem.
[17:16 - 17:17] Tudo isso, pessoal.
[17:17 - 17:17] Ok.
[17:17 - 17:19] Mas eu preciso saber se a mensagem chegou.
[17:20 - 17:20] Se chegou, pessoal.
[17:21 - 17:22] Meio caminho andado.
[17:22 - 17:23] Se ela não chegou.
[17:23 - 17:25] Então, eu vou lá e cancelo esse cara.
[17:25 - 17:25] Eu falo.
[17:25 - 17:26] Não quero.
[17:26 - 17:26] Não quero.
[17:26 - 17:29] Porque eu não tenho garantia nem que está chegando pra ele.
[17:29 - 17:30] Eu estou gastando dinheiro.
[17:30 - 17:31] Estou gastando tempo.
[17:32 - 17:35] Estou gastando o número de pessoas que eu falo por dia.
[17:35 - 17:38] A gente conversou aqui na aula de Chapeuzinho de Ilumínio.
[17:38 - 17:41] De motivo pra poder receber abanimento.
[17:41 - 17:42] Que é você falar com menos pessoas.
[17:43 - 17:45] Então, já que eu tenho que falar com menos pessoas.
[17:45 - 17:46] Eu tenho que escolher muito bem com quem eu falo.
[17:47 - 17:48] Isso aqui é um fator.
[17:49 - 17:50] Então, pessoal.
[17:50 - 17:51] Tudo isso daqui.
[17:51 - 17:51] Nossa.
[17:51 - 17:52] Quando entrou.
[17:52 - 17:52] Quando saiu.
[17:52 - 17:53] Quando falou.
[17:53 - 17:53] Quando não falou.
[17:54 - 17:55] Tudo isso é importante, pessoal.
[17:55 - 17:56] A pessoa mudou a foto dela.
[17:57 - 17:58] Mudou o perfil dela.
[17:58 - 18:00] Você vai receber isso aí aqui.
[18:00 - 18:02] Pra que você possa ter essa noção.
[18:02 - 18:04] Qual foi a primeira vez que ela falou comigo.
[18:04 - 18:05] Qual foi a última vez que ela falou comigo.
[18:06 - 18:07] Dá pra ter uma série.
[18:07 - 18:08] Data é maravilhoso, pessoal.
[18:08 - 18:08] Porque data.
[18:08 - 18:10] Eu consigo extrair informação útil.
[18:11 - 18:12] Então, por exemplo.
[18:12 - 18:15] Quem são as pessoas que falaram comigo no dia que eu fiz uma live tal?
[18:15 - 18:17] Quem são as pessoas que falaram comigo naquele dia?
[18:17 - 18:17] De noite.
[18:18 - 18:19] O cara que falou comigo de manhã.
[18:19 - 18:21] Ele não falou comigo sobre a live.
[18:21 - 18:21] A live foi à noite.
[18:22 - 18:22] Eu quero saber.
[18:23 - 18:24] Daquele dia.
[18:24 - 18:24] Naquele horário.
[18:25 - 18:26] Se eu não salvar isso daí, pessoal.
[18:27 - 18:27] Eu não tenho essa informação.
[18:28 - 18:30] Então, eu acho que é um ponto importante.
[18:30 - 18:31] Dar valor pra isso daqui, pessoal.
[18:31 - 18:33] Isso aqui é um negócio que tem muito, muito, muito valor.
[18:33 - 18:37] E é muito fácil de você conseguir vir aqui e ativar.
[18:38 - 18:39] Então, aqui, pessoal.
[18:40 - 18:40] Rapidinho.
[18:40 - 18:41] Com poucos cliques.
[18:41 - 18:43] Eu já estou com o Revit ativo.
[18:43 - 18:47] Eu já estou enviando mensagens aqui pra minha fila.
[18:47 - 18:49] Tá chegando a mensagem aqui na minha fila.
[18:49 - 18:50] Prontinho.
[18:50 - 18:51] Pra eu poder vir aqui e utilizar.

---

## 📄 Transcrição Integral Contínua

Pessoal, então nesse módulo aqui, eu vou passar com vocês pelos eventos da Evolution API, que é um ponto importante que tem que considerar aqui, e eu acho que no dia a dia vocês vão acabar utilizando para alguma coisa, né?
Até a Evolution 1, pessoal, a Evolution 1, vamos pegar a Evolution 1 até o começo desse ano, que ela foi lançada no meio do ano passado, para o começo desse ano.
A gente usava muito essa questão de Webhook e também de fila, para poder montar bot.
Não que hoje não dê para fazer isso, mas é que hoje, como a Evolution tem as integrações já aqui dentro, diminuiu muito o uso desse uso dos eventos aqui de Webhook, ou de Rabbit, no caso, para você poder montar os seus bots.
Então agora eu tenho aqui já o DeFi, eu já tenho o Chatwoot, eu já tenho o Typebot, então matou a pau aqui essa questão, né?
E também tem esse bot Evolution, que a gente vai ver mais para frente, mas ele é melhor ainda para você fazer bot por ele do que através aqui de ou Webhook ou do Rabbit.
O primeiro ponto aqui, pessoal, que vocês têm que ficar atentos, é a diferença dos eventos do Rabbit para os eventos do Webhook, que é o seguinte, no Webhook, pessoal, no Webhook normal, eu vou ter um problema ali, que eu só tenho uma chance para receber aquilo ali.
Se der algum problema, Luiz, travou, deu pau, o meu sistema estava offline, não sei, acontecia alguma coisa, qualquer coisa que aconteceu, você não vai receber aquela mensagem.
A Evolution não vai fazer uma segunda chamada para você poder receber aquilo ali.
Então, pessoal, na prática, é um pouco problemático isso daí, por isso que existe a fila, no curso que eu falo para vocês, gente, vamos usar fila, usar fila.
A pessoa até brinca, né, que fila é vida, né, porque a fila, ela permite que você tenha uma, que a Evolution tenha uma assertividade muito melhor para poder incluir o item na fila e depois também para eu poder buscar o item na fila.
Então, você vir aqui e usar na Evolution a integração com o Rabbit, você está economizando tempo e paciência e o workflow, porque aqui no Webhook, pessoal, o que ia acontecer?
Você ia receber no Webhook, ia montar um workflow que ia ter um node Webhook e um node Rabbit para poder jogar isso aqui na fila, né, agora não, agora eu já posso vir direto e jogar direto na fila, o que é muito melhor, muito melhor.
Então, no caso, pessoal, a não ser que você realmente queira bater o pé e utilizar isso daqui, a minha nota de 0 a 10 é 5 para o Webhook, tá, justamente por problemas de entrega.
Se caiu, pessoal, perdeu, não tem muita chance. Fora isso, ok, sem problema nenhum, mas é um grande risco, é um baita de um problema, tá, gente?
Outro ponto importante, pessoal, para vocês usarem aí o Webhook, é caso vocês não estejam usando o NHN.
Vamos lembrar que o Zapier, vamos lembrar que o Make não tem suporte para filo, tá, gente?
Os caras estão aí, eles estão lá no ano 2000 ainda, nesse sentido.
Então, ali você vai ter que enviar o Webhook.
Com uma diferença, que ali eu tenho uma altíssima disponibilidade.
Não sei se vocês já jogaram o Webhook no Zapier, no Make, você pode tacar o terror ali que ele aceita.
Ele aguenta uma carga muito grande.
O que já não acontece tanto com as nossas aplicações, né?
Eu tenho que gerenciar escalabilidade, eu tenho que criar réplica.
Dá um pouquinho mais de trabalho fazer isso aí dessa maneira.
Então, pessoal, no geral, no dia a dia, na prática, vamos usar o Webhook só se você não for usar o NHN.
Se você for usar o NHN e você quer receber esses eventos, vamos logo de cara para o Habit.
Aí você não perde tempo, você não perde dinheiro, tempo é dinheiro, né, pessoal?
Você não perde paciência, você corre menos risco, não corre risco aí das coisas darem errado, tá?
Só que antes de você vir aqui e habilitar, pessoal, os Webhooks do Habit, vamos dar uma verificadinha no seu stack, tá?
Vamos vir aqui no seu stack, você vai achar aqui o seu stack da Evolution.
E lá na Evolution vai ter uma conexão com o Habit.
Aqui, ó, Habit MQ enable igual a true.
Então, eu estou habilitando a integração com o Habit.
Aqui você vai colocar a string de conexão para o seu Habit.
Então, é a MQP, que é o protocolo do Habit, dois pontos barra barra.
O nome do usuário, dois pontos a senha.
O meu aqui é assim, pessoal, para fim didático.
Pelo amor de Deus, nunca criem um usuário de senha desse aqui, tá?
Esse aqui não usa para nada, é só de exemplo mesmo, tá?
O endereço do seu Habit, dois pontos a porta, barra default.
Default é o virtual host, padrão aqui da Promove Web, a gente usa esse default.
Lembrando, pessoal, que é o nome que eu criei, isso daqui, o padrão do Habit é o barra só.
Não tem o default ali, tá?
Eu coloquei o nome para ficar mais simples para vocês, tá bom?
Então, aqui, pessoal, é importante habilitar esses dois.
Aqui, ó, eu recomendo que vocês não coloquem essa opção aqui.
Habit MQ Global Enable.
Porque aqui, pessoal, eu vou estar armazenando, eu vou estar recebendo o Webhook de tudo que aconteceu na minha Evolution,
de qualquer coisa da minha Evolution.
Aí vira bagunça.
Porque o legal da Evolution, pessoal, e o Davidson fez um trabalho maravilhoso com a gente aqui,
ele permitiu que eu escolhesse só os eventos que eu quero receber.
Então, eu acho que convém, no dia a dia, na prática,
você vir aqui e desabilitar o Webhook Global,
habilita o Habit, tá?
Deixa habilitadinho o Habit.
Aí eu posso vir aqui, na interface da Evolution,
e eu configuro quais são os eventos que eu quero receber.
Isso, pessoal, por instância.
Então, ó, essa aqui é uma instância.
Nessa instância, eu vou ter aqui, eu vou vir nessa instância no Habit dessa instância e escolher.
Essa daqui, ó, eu quero receber um Webhook se alguém me ligar.
Pra poder registrar lá isso daí.
Ah, eu quero receber um Webhook a hora que a aplicação iniciar.
Então, se travou o sistema, se ele reiniciou, o contábil caiu.
Sei que vocês vão gostar disso daí.
O contábil caiu, voltou.
Parece feijonino, né?
O contábil caiu!
Uh, é mentira!
Então, assim, tudo que acontecia ali, pessoal, eu quero vir aqui e eu quero receber esse feedback aqui, tá?
Então, é legal, porque eu vou até acelerar pra vocês verem aqui, ó.
A gente tem, pessoal, uma série de opções aqui, ó, dessas integrações.
E você vai vir aqui, por padrão, eu acho que vem todo desmarcado.
Você vai vir aqui e você vai escolher qual que você quer, tá, gente?
Então, você vai ter que vir aqui e ticar.
Eu, particularmente, acho legal, gosto da ideia de marcar o de ligação.
Também gosto de marcar esse daqui de Application Startup.
Só pra eu ter registrado ali, caso reinicie, caso trave alguma coisa.
Eu gosto de ter essa marcação aqui, tá?
Desse webhook.
Eu também gosto aqui, ó, do...
Cadê?
Contacts.
Contacts Update.
Contacts Up Search.
Eu vou deixar pra vocês depois uma colinha com todos os webhooks e a explicação de cada um deles, tá?
Também acho legal, pessoal, essa minha Evolution aqui, eu ignorei grupo.
Eu não recebo nada de grupo nela.
Mas se você recebe dados de grupo, esse webhook aqui, pessoal, esse aqui é legal,
porque eu vou receber quando uma pessoa entrar ou sair do meu grupo.
Então, é um ponto importante.
Esse de Grupo Update aqui já é um pouco diferente.
É quando eu for lá e mexer no grupo, atualizar os dados no grupo, tá?
Também acho legal, pessoal, receber aqui...
Esse daqui, ó, cadê?
O QR Code Update.
Que aqui você vai poder receber na sua fila os QR Codes.
Pro uso da fila, fica um pouco diferente, pessoal, porque o QR Code dura 30 segundos.
Então, eu teria que colocar na fila e ler esse QR Code em 30 segundos.
Geralmente, a gente não vai funcionar assim, mas você pode...
Até mesmo pra fim de histórico, pra algum tipo de informação aí, você poder receber isso aí lá, tá?
O Message Up Search, cadê aqui, ó?
Message Up Search, eu também acho legal.
Message Update.
Também é legal.
O Presence Update também é legal.
Pessoal, Presence Update.
A pessoa está online.
Ela está com o WhatsApp ligado.
Você vai receber um e-book disso daí.
Isso aqui é muito bom.
Até pra você poder fazer algum tipo de...
De callback automático ali, né?
O Message Up Search é quando eu enviar ou receber uma mensagem.
Então, eu vou receber isso aí na fila.
Pra poder fazer algum tipo de processamento também, tá?
E o Update, pessoal, quando eu...
Por exemplo, quando eu mando a mensagem, ela é pending.
Ou seja, essa mensagem saiu do meu WhatsApp, mas ela não chegou no destino ainda.
Que é aquela primeira barrinha do WhatsApp.
Assim que chegar aquela primeira barrinha, eu recebo um update falando que recebia a mensagem.
Quando a pessoa lê.
E se no WhatsApp dela está com conformação de leitura, está permitido saber que as pessoas leram.
Aí eu vou receber um segundo update falando assim, ó, aquela mensagem que você mandou.
Ela não só chegou, mas a pessoa leu.
Então, também é interessante.
Isso daqui, pessoal, de novo, pro uso, nosso uso atual, eu geralmente não vou usar isso daqui pra montar um bot.
Eu vou usar isso daqui, pessoal, pra sincronizar o sistema.
Ao longo do curso, a gente vai ver o uso do Maltic.
Eu vou usar esses webhooks aqui pra poder alimentar o meu Maltic.
Então, assim que a pessoa entrou num grupo, eu vou poder vir aqui no meu...
Baseado aqui no meu grupo update, eu vou poder informar pro Maltic que o fulano de tal entrou em tal grupo.
Assim que a pessoa me mandou a mensagem, eu vou poder vir aqui, né, através aqui do mensagem Upsert,
eu vou poder vir aqui e informar pro Maltic, olha, essa aqui foi a última vez que eu conversei com essa pessoa.
Pra depois poder segmentar minha base, fazer tudo isso daí, né.
O próprio Presence Update também, você poderia utilizar só pra marcar ali que a pessoa foi vista, né.
Eu acredito, depois eu vou confirmar com você, mas eu acredito que quando você é bloqueado pela pessoa,
você não recebe mais o Presence Update, tá.
Então, esses webhooks, nesse contexto aqui, pessoal, você vai utilizar tanto o webhook normal quanto o do Habit
pra você poder alimentar outros sistemas, tá.
É muito bom você fixar isso na sua mente, porque nessa versão da Evolution, pessoal,
como eu tenho aqui essas integrações muito avançadas,
eu realmente não preciso mais isso aqui pra poder montar bot, né.
Até pra quem monta bot de NHN, esse bot Evolution aqui, ele é uma opção muito melhor
do que eu usar propriamente tanto o webhook quanto aqui o Habit, tá.
Então, depois que você veio aqui e preencheu tudo, você veio aqui e escolheu quais são os webhooks que você quer receber,
tem que lembrar de vir aqui em cima e marcar, né, marcar que você quer ativar.
Então, eu tenho que configurar lá no meu stack, também tem que ativar aqui.
É só você vir aqui e apertar o salvar.
Assim que você apertou o salvar, pessoal, ele dá uma mensagem pra você ali que o Habit foi configurado com sucesso, né.
Você já vai começar a receber no seu Habit essas mensagens, essas mensagens do webhook.
É legal porque o que o Davidson fez aqui que eu achei muito interessante.
Isso aqui, pessoal, não é um padrão do Habit, tá.
É importante entender isso daí, não é o padrão do Habit.
Se você for pesquisar uma leitura do Habit, eles não falam pra fazer assim, mas na prática não muda nada.
Boa prática, pessoal, a gente tem que seguir ao máximo possível, mas não é uma coisa ferro e fogo.
Não é, nossa, só porque não é boa prática eu não vou fazer.
Não, você vai avaliar.
Qual que não é a boa prática?
É a gente separar nome de fila por ponto, né.
Geralmente a gente usa o underline pra separar nome de fila, tá.
Mas ele escolheu o ponto e tecnicamente, pessoal, não tem problema nenhum, vai funcionar normal.
Se você for pegar um cara muito puritano de Habit, talvez ele vai falar, é, tá com ponto ali, né.
Mas no geral, pessoal, o underline, o ponto, dá na mesma, vai funcionar igual.
Não vai ter nada que vai mudar isso daqui, tá.
Só que como eu sei que eu tenho aqui na promo web, tanto o iniciante como os caras mais experientes,
os caras mais experientes torcem um pouco o nariz por causa disso daqui, tá.
Mas, bobeira, tá, gente.
É perder tempo à toa com isso daqui, tá.
Conforme for acontecer nos eventos, conforme eu vou recebendo mensagem,
pessoas entram e saem de grupo, conforme, de acordo com o que você escolher aqui,
ele vai vir aqui, pessoal, e ele vai começar a criar automaticamente pra vocês as filas.
Então, você não precisa vir aqui e criar nada, tá, nada.
Eu simplesmente preciso colocar uma conexão correta aqui, tá.
Coloquei uma conexão correta, assim que eu ativar isso aqui na Evolution, ele já vai começar a criar pra você.
Tá, então, economizou um meio dia de trabalho com certeza aí.
Pessoal, vamos colocar na ponta do lápis assim, ó.
O meio dia de trabalho, com certeza você ganhou aí da Evolution fazer isso daí.
Então, vai ficar assim, ó.
Pessoal é o nome da minha instância.
Então, vai ficar o nome da instância lá.
Minha instância se chama Pessoal, pessoal.
Pessoal, pessoal, né.
Ficou muito pessoal ali.
Pessoal.chats.update, que é o evento.
Então, vamos ver de novo lá o evento, ó.
Pessoal.chats.underline.update.
Então, ele colocou dessa maneira aqui, ó.
Connection.update.
Contacts.update.
Messages.update.
Messages.upsearch.
Tá, então.
Ficou dessa maneira, pessoal.
Tá em inglês plano pra você ler.
O nome da instância.grupodeevento.evento, tá.
Então, ficou assim.
Não tem, pessoal, não tem segredo aqui.
O que você colocar aqui, ó.
É só você trocar o underline pelo ponto.
Um trabalhinho a mais.
Não precisa abrir item no fórum por causa disso.
Não precisa comentar no vídeo.
Luiz, aqui tá um nome, aqui tá outro.
Só mudou o ponto, pessoal.
Então, é um trabalhinho mais simples pra vocês aí, tá.
E esses eventos, só pra recapitular, pessoal.
Antes da gente passar aqui pro próximo vídeo.
Esses eventos, eles são extremamente úteis.
E isso aqui, pra mim, pessoal.
Eu, na minha visão, eu tenho uma visão muito mais de marketing.
Isso aqui é maravilhoso pra você poder conhecer melhor o lead, entender melhor o lead.
Pra você poder colher informações das pessoas.
Eu saber quanto tempo uma pessoa está num grupo é maravilhoso, pessoal.
Olha só.
Vamos pegar aqui só um exemplo.
Só.
Aquele weberhook que informa que o fulano de tal entrou tal dia no meu grupo.
Só esse weberhook aí.
Eu consigo mandar uma mensagem, fazer uma copy pra quem é recente.
Quem é recente, pessoal, talvez não saiba da comunidade.
Talvez não saiba dos vídeos do YouTube.
Talvez não saiba das mensagens que eu uso no Luma.
Eu posso até mesmo enviar uma mensagem no privado pra ela.
Ou falando de tal.
Obrigado por participar e dar pra mover.
Eu sou o Luiz.
Eu sou o admin do grupo ali.
Seja bem-vindo.
E, ó.
Aqui você vai ter o acesso aos nossos...
Às nossas lives.
Aqui tem a nossa comunidade.
Caso você queira participar da nossa comunidade.
Pronto.
Assim, eu posso pegar só essa fatia.
Só essa galera.
E o contrário também, pessoal.
Eu posso pegar ali, né?
Conforme o tempo for passando.
Que eu não tenho como fazer seu retroativo.
Eu posso pegar ali quem entrou no meu grupo há muito tempo atrás.
Daqui a seis meses que eu colhi informação.
Eu vou saber quem entrou no meu grupo seis meses atrás.
Então, esse cara que já tá há um bom tempo na minha comunidade.
Eu vou poder chegar e fazer uma outra copy pra ele.
Fulano.
Obrigado por acompanhar nosso projeto há muito tempo.
Tá aqui um cupom de desconto pra você.
Por exemplo.
Tá aqui, ó.
Uma live que eu vou fazer.
Você quer participar lá.
Eu sei que você já tá há um bom tempo.
Já conhece bem a sua empresa.
Já conhece suas copies.
Talvez já participou de um monte de coisa.
Isso aqui, pessoal.
É informação válida.
Pro marketing, isso aqui vale.
Então, acho que é interessante até.
Vocês tendo uma visão mais dessa.
De fazer um banco.
Armazenar isso daqui.
Num alt que fica muito bom.
Porque o item fica acionável.
Ou seja, eu posso fazer alguma coisa com isso.
Ou mesmo que se você salve num banco de dados.
Só pra ir lá e consultar depois.
Só pra você poder ir lá bater ou fazer uma estatística.
Montar um gráfico ali.
O principal, pessoal, é que são informações valiosíssimas.
Sobre interação do contato.
Dia que ele falou com você.
Dia da semana que ele falou com você.
A hora do dia que ele falou com você.
Foi tarde, manhã ou noite.
Você consegue saber qual foi a última vez que ele falou com você.
Você consegue saber, pessoal.
Se as mensagens que você enviou chegaram.
Eu posso enviar uma mensagem pra uma pessoa que me bloqueou.
Essa mensagem não vai chegar pra ela.
Então, eu não vou receber aqui o mensagem de update.
Me avisando que a mensagem foi entregue.
Eu posso não receber o de lido.
Porque ele pode não ler.
Ele pode apagar.
Ele pode configurar lá.
Pra informar que ele não quer que as pessoas saibam.
Que ele lê a mensagem.
Tudo isso, pessoal.
Ok.
Mas eu preciso saber se a mensagem chegou.
Se chegou, pessoal.
Meio caminho andado.
Se ela não chegou.
Então, eu vou lá e cancelo esse cara.
Eu falo.
Não quero.
Não quero.
Porque eu não tenho garantia nem que está chegando pra ele.
Eu estou gastando dinheiro.
Estou gastando tempo.
Estou gastando o número de pessoas que eu falo por dia.
A gente conversou aqui na aula de Chapeuzinho de Ilumínio.
De motivo pra poder receber abanimento.
Que é você falar com menos pessoas.
Então, já que eu tenho que falar com menos pessoas.
Eu tenho que escolher muito bem com quem eu falo.
Isso aqui é um fator.
Então, pessoal.
Tudo isso daqui.
Nossa.
Quando entrou.
Quando saiu.
Quando falou.
Quando não falou.
Tudo isso é importante, pessoal.
A pessoa mudou a foto dela.
Mudou o perfil dela.
Você vai receber isso aí aqui.
Pra que você possa ter essa noção.
Qual foi a primeira vez que ela falou comigo.
Qual foi a última vez que ela falou comigo.
Dá pra ter uma série.
Data é maravilhoso, pessoal.
Porque data.
Eu consigo extrair informação útil.
Então, por exemplo.
Quem são as pessoas que falaram comigo no dia que eu fiz uma live tal?
Quem são as pessoas que falaram comigo naquele dia?
De noite.
O cara que falou comigo de manhã.
Ele não falou comigo sobre a live.
A live foi à noite.
Eu quero saber.
Daquele dia.
Naquele horário.
Se eu não salvar isso daí, pessoal.
Eu não tenho essa informação.
Então, eu acho que é um ponto importante.
Dar valor pra isso daqui, pessoal.
Isso aqui é um negócio que tem muito, muito, muito valor.
E é muito fácil de você conseguir vir aqui e ativar.
Então, aqui, pessoal.
Rapidinho.
Com poucos cliques.
Eu já estou com o Revit ativo.
Eu já estou enviando mensagens aqui pra minha fila.
Tá chegando a mensagem aqui na minha fila.
Prontinho.
Pra eu poder vir aqui e utilizar.
