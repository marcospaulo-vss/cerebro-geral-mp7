---
tipo: transcricao-aula
curso: Formação - Promova Web
especialista: Luiz Eduardo Oliveira Fonseca (Promovaweb)
modulo: "05. Automação de Marketing"
submodulo: "1.01 - Configurações do Mautic"
tag: "#F407"
message_id: 409
tamanho_mb: 558.87
atualizado: 2026-10-19
---

# #F407 03. Conhecendo as Crons do Mautic

- **Curso:** [[cursos/formacao-promova-web/CURSO|Formação - Promova Web (Luiz Eduardo Fonseca)]]
- **Módulo:** `05. Automação de Marketing` | **Submódulo:** `1.01 - Configurações do Mautic`
- **Tamanho do Arquivo Original:** `558.87 MB`
- **Cérebro de Referência:** [[cerebros_referencias/Luiz_Eduardo_Promovaweb/PERFIL_E_FRAMEWORKS|Dossiê Promovaweb]]
- **Voltar ao Índice:** [[cursos/formacao-promova-web/00_INDICE_FORMACAO_PROMOVA_WEB|Índice de Aulas]]

---

## ⏱️ Transcrição Detalhada com Carimbos de Tempo

[00:00 - 00:29] Então pessoal, o conteúdo dessa aula aqui agora vai ser sobre as crons do Malt, que a gente viu na aula passada, que eu tenho dois ambientes ali, né, eu tenho o ambiente do front-end, ali não tem muito o que fazer, mas na cron tem, né, eu acho que todo mundo que utilizou o Malt um dia pensou, né, nossa gente, demora meia hora pra poder rodar meu segmento, não aguento mais ficar esperando pra poder mandar o e-mail, né, acaba que assim, a gente vive num cenário, aqui da PowerTik, por exemplo,
[00:29 - 00:59] eu vivo num, num, numa situação que eu tenho muito cliente que é sensível a tempo, então eu tenho que ajustar a cron pra que funcione no intervalo que não sobrecarrega o Malt e que seja suficientemente rápido pra ele não achar que não tá funcionando, né, então assim, às vezes acontece assim, dele disparar um e-mail, abrir o chat e nesse tempo de abrir o chat o e-mail chegou, por causa da cron, né, então assim, é importante a gente entender, tanto quem trabalha com o Malt próprio
[00:59 - 01:25] quanto quem for trabalhar com consultoria também, eu faço muita consultoria de cron, né, porque vocês vão ver aqui que o Malt tem umas opções de cron, que a maioria das pessoas não conhecem, né, mas não é difícil de mexer, deixa eu só pôr a Sara como co-host, pra Sara poder resolver meus probleminhos aqui, a Sara é a, é o meu backup, gente, se eu tenho um clone, eu tenho um clone, é a Sara, tô formando a Sara o meu clone, né, Sara?
[01:26 - 01:30] a Sara vai ficar com o cabelo branco também, espera a sua vez, Sara, espera.
[01:31 - 01:32] Então, assim, a
[01:32 - 01:36] a questão aqui da cron é essa, né, a gente
[01:36 - 01:40] poder ajustar o Malt para que ele funcione
[01:40 - 01:42] num tempo que seja suficientemente bom
[01:42 - 01:44] para o seu lead poder receber
[01:44 - 01:46] um e-mail, para que você possa processar
[01:46 - 01:48] a informação e que também
[01:48 - 01:50] não pese muito na máquina, né.
[01:51 - 01:53] Eu tenho um artigo no meu blog, pessoal.
[01:53 - 01:56] A cron, Rose, boa pergunta, Rose.
[01:57 - 01:58] A cron é assim,
[01:58 - 02:00] é como se fosse um despertador.
[02:01 - 02:02] Então, você fala assim, olha, cron,
[02:02 - 02:04] de 10 em 10 minutos,
[02:04 - 02:06] execute uma ação pra mim.
[02:06 - 02:07] Então, por exemplo,
[02:07 - 02:08] de 10 em 10 minutos,
[02:08 - 02:10] ela vai pegar todos os segmentos
[02:10 - 02:13] e processar todos os seus segmentos do Maltic.
[02:14 - 02:15] De 5 em 5 minutos,
[02:16 - 02:17] ela vai verificar se tem um e-mail
[02:17 - 02:19] pra disparar e vai disparar esse e-mail
[02:19 - 02:20] que tem que disparar.
[02:20 - 02:22] De 10 em 10 minutos,
[02:22 - 02:23] ela vai ver que tem gente nova
[02:23 - 02:24] com uma campanha,
[02:24 - 02:25] vai colocar na campanha
[02:25 - 02:27] e vai rodar a campanha pra aquele cara.
[02:28 - 02:29] O Maltic faz isso o dia todo,
[02:29 - 02:30] 24 horas por dia.
[02:31 - 02:33] Só que você define o intervalo
[02:33 - 02:34] que você quer de uma coisa pra outra.
[02:35 - 02:35] Entendeu?
[02:36 - 02:37] Por padrão, né,
[02:37 - 02:38] uma instalação do Maltic,
[02:38 - 02:40] seja quem for que instalou pra vocês,
[02:40 - 02:42] com certeza vem com a cron configurada.
[02:43 - 02:44] O maior problema ali, Rose,
[02:44 - 02:45] é o intervalo.
[02:46 - 02:46] Entendeu?
[02:46 - 02:47] Aqui na PowerTica,
[02:47 - 02:49] a gente calcula o intervalo.
[02:50 - 02:50] E o nosso,
[02:50 - 02:52] eu tenho um robozinho aqui
[02:52 - 02:54] que ele ajusta o tempo.
[02:54 - 02:56] Então, o meu sistema mede
[02:56 - 02:58] quanto tempo demora pra rodar a cron
[02:58 - 03:00] e ele já ajusta a cron do cara
[03:00 - 03:00] pra aquele tempo.
[03:01 - 03:02] Só que, de novo,
[03:02 - 03:02] o que eu falei pra vocês,
[03:02 - 03:04] às vezes o pessoal reclama,
[03:04 - 03:04] fala,
[03:04 - 03:06] Luiz, não dá pra diminuir?
[03:06 - 03:07] Pessoal, dá pra diminuir.
[03:08 - 03:09] Mas, talvez, não faça efeito,
[03:09 - 03:11] porque já é otimizado, né?
[03:11 - 03:12] Cada Maltic meu
[03:12 - 03:14] tem o seu próprio intervalo
[03:14 - 03:15] de acordo com o tempo
[03:15 - 03:16] que demora pra rodar.
[03:17 - 03:18] Então, imagina assim,
[03:18 - 03:18] imagina que uma cron
[03:18 - 03:20] demore 10 minutos pra rodar.
[03:21 - 03:22] Se eu colocar pra rodar
[03:22 - 03:23] de 5 em 5,
[03:23 - 03:24] não vai rodar de 5 em 5,
[03:24 - 03:25] vai rodar de 10 em 10,
[03:25 - 03:26] porque o Maltic
[03:26 - 03:27] não roda duas crons
[03:27 - 03:28] ao mesmo tempo,
[03:28 - 03:29] a mesma cron.
[03:29 - 03:30] Entende isso?
[03:30 - 03:30] Não.
[03:30 - 03:31] Então, imagina assim,
[03:31 - 03:32] ó, eu vou rodar meu segmento.
[03:32 - 03:33] Agora,
[03:33 - 03:34] 3 e 30.
[03:35 - 03:37] 3 e 30 começou a rodar.
[03:37 - 03:39] Ela vai rodar até 3 e 40.
[03:40 - 03:42] Se 3 e 35 eu tentar rodar
[03:42 - 03:43] a mesma cron de novo,
[03:43 - 03:44] o Maltic não roda.
[03:44 - 03:46] Ele fala, opa, já tá rodando,
[03:47 - 03:48] deixa acabar se tá rodando então.
[03:48 - 03:50] Até 3 e 40.
[03:50 - 03:53] Se 3 e 41 ele for rodar de novo a cron,
[03:53 - 03:54] aí sim ele roda de novo.
[03:55 - 03:56] Então, enquanto estiver rodando uma cron,
[03:56 - 03:58] ele não roda de novo a mesma cron.
[03:59 - 04:00] Ele tem um bloqueio interno
[04:00 - 04:01] pra poder fazer isso daí, né?
[04:03 - 04:04] Isso aí, vocês pegaram, pessoal?
[04:04 - 04:05] A questão de o Maltic
[04:05 - 04:07] não vai rodar duas vezes a mesma cron?
[04:08 - 04:10] Seja segmento, campanha,
[04:10 - 04:11] disparo de e-mail.
[04:12 - 04:13] Se estiver rodando o comando,
[04:13 - 04:15] ele vai esperar aquele comando
[04:15 - 04:16] pra começar de novo
[04:16 - 04:17] aquele mesmo comando.
[04:17 - 04:19] Outro comando, ele roda.
[04:19 - 04:20] Então, enquanto roda o segmento,
[04:20 - 04:21] por exemplo,
[04:21 - 04:22] ao mesmo tempo,
[04:22 - 04:24] eu posso rodar uma campanha.
[04:24 - 04:25] eu posso disparar um e-mail.
[04:25 - 04:26] Ele faz isso, tá bom?
[04:27 - 04:28] Ele não vai rodar junto
[04:28 - 04:29] o mesmo comando.
[04:30 - 04:31] E aí que tá o problema.
[04:31 - 04:32] Lembra que eu falei pra vocês
[04:32 - 04:33] que chega uma hora
[04:33 - 04:34] que sobrecarrega a máquina?
[04:34 - 04:35] Às vezes, pessoal,
[04:36 - 04:37] começa a rodar segmento.
[04:38 - 04:39] Enquanto tá rodando o segmento,
[04:39 - 04:41] começou a rodar a campanha.
[04:41 - 04:42] Enquanto roda a campanha,
[04:43 - 04:44] começa a disparar e-mail.
[04:44 - 04:45] Quando você vai ver, assim,
[04:45 - 04:46] ó, tem 3, 4 comandos
[04:46 - 04:47] rodando ao mesmo tempo
[04:47 - 04:49] numa máquina com pouco recurso.
[04:50 - 04:51] Então, assim,
[04:51 - 04:53] a ideia de você calcular ali
[04:53 - 04:54] o tempo da cron,
[04:54 - 04:55] o que que eu faço, né?
[04:55 - 04:56] Eu pego o meu celular aqui,
[04:57 - 04:59] eu abro aqui o meu reloginho
[04:59 - 05:00] e rodo o comandinho.
[05:00 - 05:01] A gente vai ver
[05:01 - 05:01] como é que eu rodo o comandinho
[05:01 - 05:02] depois.
[05:02 - 05:04] E eu aperto o play do cronômetro
[05:04 - 05:05] e rodo o comando.
[05:06 - 05:06] E fico esperando.
[05:07 - 05:07] A hora que ele acaba,
[05:07 - 05:08] eu aperto o stop e vê,
[05:08 - 05:10] ah, o segmento demorou
[05:10 - 05:10] 8 minutos.
[05:11 - 05:12] Então, eu vou configurar ele
[05:12 - 05:14] pra rodar de 8 em 8 minutos.
[05:15 - 05:16] Eu vou lá e rodo a campanha.
[05:16 - 05:17] Aperto o meu play
[05:17 - 05:18] no meu cronômetro aqui
[05:18 - 05:19] e rodo a campanha.
[05:20 - 05:22] Ah, demorou 12 minutos.
[05:22 - 05:23] Então, configura a campanha
[05:23 - 05:24] pra rodar de 12 em 12 minutos.
[05:25 - 05:26] Por que que eu faço isso?
[05:26 - 05:27] Se eu rodar menos,
[05:27 - 05:27] não vai adiantar.
[05:28 - 05:29] Ele não vai começar a rodar de novo
[05:29 - 05:30] aquela campanha.
[05:30 - 05:31] Então, ele vai rodar no mínimo
[05:31 - 05:32] de 12 em 12 minutos.
[05:34 - 05:35] Luiz, a primeira dica.
[05:35 - 05:36] Luiz, o que que eu faço
[05:36 - 05:37] pra reduzir esse tempo?
[05:38 - 05:40] tranquilita o que você não usa mais.
[05:41 - 05:43] Eu canso de ver a Sarah tá aqui.
[05:43 - 05:44] A gente sempre fala, né?
[05:44 - 05:46] Gente, aquela campanha da Páscoa
[05:46 - 05:48] que não dispara mais nenhum e-mail,
[05:49 - 05:50] ela tá consumindo recursos
[05:50 - 05:51] do seu Maltic.
[05:51 - 05:53] Consumindo memória, CPU e tempo.
[05:54 - 05:54] Por quê?
[05:54 - 05:55] Porque chega uma hora
[05:55 - 05:57] que você tem lá 50 campanhas.
[05:58 - 05:59] Como que o Maltic funciona
[05:59 - 06:00] pra rodar as cronômetros dele?
[06:00 - 06:01] Qualquer uma que seja.
[06:01 - 06:02] Ele pega da primeira
[06:02 - 06:03] e vai até a última.
[06:05 - 06:06] Isso é importante entender, pessoal.
[06:06 - 06:10] Porque se o segmento, por exemplo,
[06:10 - 06:11] tá desabilitado,
[06:11 - 06:12] ele não entra na Chrome.
[06:13 - 06:14] O Maltic não vai rodar ele.
[06:15 - 06:17] Então, se você tiver 50 segmentos
[06:17 - 06:18] e só dois ligados,
[06:19 - 06:20] o Maltic só vai rodar os dois.
[06:20 - 06:21] Não tem problema.
[06:22 - 06:23] Ah, Luiz, eu tenho aqui
[06:23 - 06:24] uma série de e-mails
[06:24 - 06:25] que eu dispararei ao longo dos anos.
[06:26 - 06:28] É só ir lá e desabilitar ele.
[06:28 - 06:30] Pessoal, desabilitar mesmo,
[06:30 - 06:32] deixar ele vermelhinho
[06:32 - 06:33] com aquele tugolzinho vermelhinho.
[06:33 - 06:35] Se ele expirou,
[06:35 - 06:36] ele ainda entra na campanha.
[06:36 - 06:37] O Maltic consome
[06:37 - 06:38] e perde tempo com ele.
[06:39 - 06:40] Sabe quando você agenda
[06:40 - 06:42] e já ultrapassou o tempo
[06:42 - 06:43] que você pediu pra agendar?
[06:43 - 06:44] Esse cara,
[06:44 - 06:46] ele ainda entra no processamento.
[06:46 - 06:46] Então, assim,
[06:46 - 06:48] a primeira coisa que vocês fazem
[06:48 - 06:50] pra diminuir tempo de campanha,
[06:50 - 06:51] de rodar cron,
[06:52 - 06:54] não precisa pagar.
[06:55 - 06:55] É só desabilitar.
[06:56 - 06:56] Deixa vermelhinho lá.
[06:57 - 06:58] Coisas que vocês não usam.
[06:58 - 06:58] Ah, Luiz,
[06:58 - 06:59] a campanha de Natal.
[07:00 - 07:01] Eu vejo muito Maltic
[07:01 - 07:02] rodando campanha de Natal.
[07:02 - 07:03] Assim,
[07:03 - 07:04] não vai disparar e-mail pra ninguém,
[07:04 - 07:06] mas você tá perdendo tempo ali.
[07:07 - 07:08] Aí, pessoal,
[07:08 - 07:09] a continha é bem simples.
[07:10 - 07:11] Se eu tenho
[07:11 - 07:13] seis segmentos,
[07:14 - 07:15] cada um demora
[07:15 - 07:16] dez segundos,
[07:17 - 07:17] vai demorar
[07:17 - 07:18] cinquenta segundos
[07:18 - 07:19] pra rodar o último.
[07:21 - 07:21] A hora que eu tenho
[07:21 - 07:23] seis segmentos
[07:23 - 07:25] e cada um demora
[07:25 - 07:25] dez segundos,
[07:26 - 07:26] eu nem sei quanto
[07:26 - 07:27] alguém calcula pra mim aí.
[07:28 - 07:28] Mas vai demorar
[07:28 - 07:29] muito mais pra rodar.
[07:30 - 07:31] Então,
[07:31 - 07:32] o que eu vejo muito,
[07:32 - 07:32] pessoal,
[07:32 - 07:33] vocês que vão trabalhar
[07:33 - 07:34] com consultoria,
[07:34 - 07:34] vão trabalhar
[07:34 - 07:35] ajudando as pessoas.
[07:36 - 07:37] Quando a pessoa
[07:37 - 07:38] reclama pra você,
[07:38 - 07:38] assim,
[07:38 - 07:38] Luiz,
[07:38 - 07:39] tá lento.
[07:39 - 07:40] Eu agendei o e-mail
[07:40 - 07:41] pra sair
[07:41 - 07:42] cinco e meia.
[07:42 - 07:43] Ele foi sair
[07:43 - 07:45] cinco e cinquenta.
[07:45 - 07:45] Ou seja,
[07:45 - 07:46] demorou vinte minutos
[07:46 - 07:47] pra rodar esse e-mail.
[07:48 - 07:49] Geralmente,
[07:49 - 07:49] pessoal,
[07:49 - 07:50] a primeira coisa
[07:50 - 07:51] que eu olho,
[07:52 - 07:53] vamos desabilitar
[07:53 - 07:54] a coisa antiga.
[07:54 - 07:56] Porque se chegou
[07:56 - 07:57] a disparar o e-mail,
[07:57 - 07:58] é porque não tem erro.
[07:58 - 07:59] Se tivesse erro,
[07:59 - 08:00] não disparava o e-mail.
[08:01 - 08:02] Esse é um pensamento
[08:02 - 08:02] que você tem que ter.
[08:03 - 08:04] Se funcionou,
[08:04 - 08:04] não tem erro.
[08:05 - 08:06] Se demorou
[08:06 - 08:07] pra funcionar,
[08:07 - 08:08] significa que tem
[08:08 - 08:09] coisa lá
[08:09 - 08:10] que tá rodando
[08:10 - 08:11] e não precisava mais rodar.
[08:11 - 08:12] Você tá perdendo
[08:12 - 08:13] tempo com ele.
[08:13 - 08:14] Às vezes,
[08:14 - 08:15] nem vai consumir
[08:15 - 08:15] muita CPU,
[08:16 - 08:16] nem vai consumir
[08:16 - 08:17] muita memória,
[08:18 - 08:18] mas vai consumir
[08:18 - 08:19] a paciência de vocês.
[08:20 - 08:21] E como a gente vive
[08:21 - 08:22] hoje, pessoal,
[08:22 - 08:23] o Maltic,
[08:23 - 08:23] que eu falo pra vocês,
[08:23 - 08:24] eu não sei se é
[08:24 - 08:25] da minha bolha aqui,
[08:26 - 08:27] mas as pessoas
[08:27 - 08:28] estão cada vez
[08:28 - 08:28] mais sensíveis
[08:28 - 08:29] ao tempo.
[08:30 - 08:31] Então,
[08:31 - 08:31] ele não quer
[08:31 - 08:32] esperar cinco minutos.
[08:32 - 08:33] Ele quer que o negócio
[08:33 - 08:34] rode logo.
[08:34 - 08:34] Então,
[08:34 - 08:35] a gente fala assim,
[08:35 - 08:36] rodou a campanha hoje,
[08:36 - 08:37] a campanha acabou hoje,
[08:38 - 08:39] vai lá no final do dia
[08:39 - 08:40] e desabilita.
[08:41 - 08:42] Você tá ganhando tempo
[08:42 - 08:42] com o seu Maltic.
[08:42 - 08:42] tá?
[08:43 - 08:43] Então,
[08:43 - 08:43] assim,
[08:44 - 08:45] é uma boa prática,
[08:45 - 08:45] né,
[08:45 - 08:46] que vocês,
[08:46 - 08:47] eu tenho certeza
[08:47 - 08:48] que vocês vão começar
[08:48 - 08:48] a ter agora,
[08:49 - 08:49] de, ó,
[08:49 - 08:51] a campanha não precisa
[08:51 - 08:51] mais da campanha,
[08:52 - 08:53] desmarca ela.
[08:54 - 08:54] Ah, não,
[08:54 - 08:55] Luiz,
[08:55 - 08:56] eu preciso ter
[08:56 - 08:57] campanhas rodando,
[08:57 - 08:57] não tem problema.
[08:58 - 08:59] O problema maior
[08:59 - 09:00] é tá rodando junto
[09:00 - 09:01] coisas que não precisa
[09:01 - 09:01] rodar.
[09:03 - 09:03] Luiz,
[09:03 - 09:03] eu,
[09:03 - 09:05] eu desabilitei
[09:05 - 09:06] as minhas campanhas,
[09:06 - 09:06] eu tenho aqui
[09:06 - 09:07] cem campanhas
[09:07 - 09:09] e eu preciso
[09:09 - 09:10] que as cem campanhas
[09:10 - 09:11] rodem.
[09:11 - 09:12] O Maltic também
[09:12 - 09:13] tem maneiras
[09:13 - 09:13] de fazer isso aí,
[09:13 - 09:14] a gente vai ver também
[09:14 - 09:14] daqui a pouco
[09:14 - 09:15] que os parâmetros
[09:15 - 09:15] pra isso daí.
[09:16 - 09:17] Então, pessoal,
[09:17 - 09:19] o Maltic,
[09:20 - 09:20] ele,
[09:20 - 09:21] ele ajuda a gente
[09:21 - 09:21] nesse sentido,
[09:22 - 09:23] como falei pra vocês,
[09:23 - 09:23] né,
[09:23 - 09:24] eu acho que quando eles
[09:24 - 09:24] criaram lá,
[09:24 - 09:25] eles não pensaram
[09:25 - 09:25] nessa questão
[09:25 - 09:26] de escalar,
[09:27 - 09:28] mas ele é totalmente
[09:28 - 09:29] escalável, né,
[09:29 - 09:30] inclusive na questão
[09:30 - 09:32] de você pegar um comando
[09:32 - 09:33] e subdividir ele,
[09:34 - 09:34] né,
[09:34 - 09:35] então a melhor maneira
[09:35 - 09:36] de você escalar o Maltic
[09:36 - 09:38] é você usar aquela
[09:38 - 09:39] famosa frase
[09:39 - 09:41] dividir para conquistar,
[09:41 - 09:41] né,
[09:41 - 09:42] ia fazer a piada,
[09:42 - 09:43] não vou fazer a piada não.
[09:45 - 09:46] Então, assim,
[09:46 - 09:48] essa questão,
[09:48 - 09:48] lá, Luiz,
[09:48 - 09:49] eu vou mandar e-mail
[09:49 - 09:50] para 100 mil pessoas.
[09:51 - 09:52] Como que o Maltic funciona?
[09:53 - 09:54] Ele pega do primeiro
[09:54 - 09:55] até o 100 mil.
[09:56 - 09:58] Quanto tempo vai demorar
[09:58 - 09:59] pro cara que é o 100 mil
[09:59 - 10:00] receber esse e-mail?
[10:00 - 10:01] Sendo que o Maltic
[10:01 - 10:02] manda um por um
[10:02 - 10:03] até chegar nele.
[10:04 - 10:04] Né,
[10:04 - 10:05] agora,
[10:05 - 10:06] o que que eu posso fazer?
[10:06 - 10:07] Eu posso criar
[10:07 - 10:08] três comandos
[10:08 - 10:09] e falar assim,
[10:09 - 10:09] ó,
[10:09 - 10:10] esse cara aqui roda
[10:10 - 10:11] do 1 até o 30 mil,
[10:11 - 10:12] esse do 30 mil e 1
[10:12 - 10:13] até o 60 mil,
[10:14 - 10:15] esse do 60 mil e 1
[10:15 - 10:16] pra frente.
[10:16 - 10:18] E ao mesmo tempo,
[10:18 - 10:19] eu vou estar mandando e-mail
[10:19 - 10:21] pra partes diferentes
[10:21 - 10:22] da minha base de contatos.
[10:23 - 10:23] Né,
[10:23 - 10:24] isso aí que eu escalo.
[10:24 - 10:26] Isso que a gente chama de escalar.
[10:26 - 10:26] Então,
[10:26 - 10:27] ao invés de eu estar
[10:27 - 10:28] mandando um por um,
[10:29 - 10:29] agora eu estou,
[10:29 - 10:30] teoricamente,
[10:30 - 10:31] mandando três ao mesmo tempo.
[10:31 - 10:32] Eu vou dividir em três
[10:32 - 10:34] o tempo que ia demorar
[10:34 - 10:35] pro último cara
[10:35 - 10:36] poder receber.
[10:36 - 10:37] Então, pessoal,
[10:37 - 10:38] entenda o seguinte,
[10:38 - 10:39] no Maltic,
[10:39 - 10:39] o último,
[10:40 - 10:41] ele vai demorar,
[10:42 - 10:43] porque o Maltic
[10:43 - 10:44] vai percorrer todos.
[10:45 - 10:46] Se você desligar,
[10:47 - 10:48] você reduz esse caminho.
[10:49 - 10:49] Ah, Luiz,
[10:49 - 10:50] eu tenho 30 e-mails,
[10:50 - 10:51] eu desabilitei 20,
[10:51 - 10:52] então o Maltic vai,
[10:52 - 10:53] esses 10,
[10:53 - 10:54] mas entenda,
[10:54 - 10:54] ele vai mandar o e-mail
[10:54 - 10:55] que você criou agora,
[10:56 - 10:57] é o último e-mail
[10:57 - 10:57] que ele vai mandar,
[10:58 - 10:59] ele vai passar por todos
[10:59 - 11:00] os outros
[11:00 - 11:01] até chegar nesse e-mail
[11:01 - 11:02] que você criou agora, né?
[11:03 - 11:04] Então, assim,
[11:04 - 11:05] é importante ter essa noção,
[11:05 - 11:05] tá, gente?
[11:06 - 11:07] Que tudo que for recente
[11:07 - 11:08] no Maltic,
[11:08 - 11:09] ele processa por último.
[11:10 - 11:11] É um comportamento
[11:11 - 11:11] padrão dele.
[11:12 - 11:12] Então, é bom a gente
[11:12 - 11:13] sempre ficar atento
[11:13 - 11:14] a isso daí.
[11:14 - 11:15] Alguém tem alguma pergunta?
[11:16 - 11:16] O custódio falou
[11:16 - 11:17] que ia fazer a mesma piada
[11:17 - 11:17] que eu.
[11:19 - 11:20] O custódio,
[11:20 - 11:20] eu sou vizinho
[11:20 - 11:21] de Tremembé
[11:21 - 11:22] aqui onde tem aquele
[11:22 - 11:23] presídio que o pessoal
[11:23 - 11:24] que corta o marido
[11:24 - 11:24] fica, sabe?
[11:25 - 11:26] Aí, por isso que eu falei
[11:26 - 11:26] que ia fazer a piada
[11:26 - 11:27] é melhor eu fazer,
[11:27 - 11:28] porque...
[11:28 - 11:31] Pessoal...
[11:31 - 11:32] Ô, Luiz,
[11:32 - 11:34] não faria mais sentido
[11:34 - 11:35] o Maltic
[11:35 - 11:36] processar primeiro
[11:36 - 11:37] o que é mais recente
[11:37 - 11:38] do que o que é mais antigo?
[11:39 - 11:40] Olha, custódio,
[11:40 - 11:41] a palavra sentido
[11:41 - 11:42] é muito pesada.
[11:46 - 11:47] É que assim,
[11:47 - 11:49] pela ideia dele,
[11:49 - 11:50] até é interessante
[11:50 - 11:51] a ideia dos caras.
[11:52 - 11:52] Eles falam assim,
[11:52 - 11:53] eu vou rodar
[11:53 - 11:54] de trás pra frente
[11:54 - 11:55] porque, às vezes,
[11:56 - 11:57] você configurou lá
[11:57 - 11:58] um e-mail
[11:58 - 11:59] de boas-vindas,
[12:00 - 12:00] entendeu?
[12:00 - 12:01] E, teoricamente,
[12:01 - 12:02] esse e-mail de boas-vindas
[12:02 - 12:03] tem que sair antes
[12:03 - 12:03] da sua newsletter
[12:03 - 12:04] que você acabou
[12:04 - 12:05] de criar agora.
[12:06 - 12:07] Então, eles consideram
[12:07 - 12:07] que você criou
[12:07 - 12:08] boas-vindas antes,
[12:08 - 12:09] entendeu?
[12:10 - 12:10] Então, assim,
[12:10 - 12:11] faz um pouco
[12:11 - 12:12] de sentido, né?
[12:13 - 12:14] Mas eu queria
[12:14 - 12:15] ter uma opção
[12:15 - 12:15] no Maltic.
[12:15 - 12:16] Como que você quer rodar?
[12:16 - 12:17] Ah, eu quero rodar
[12:17 - 12:18] em decrescente,
[12:18 - 12:19] entendeu?
[12:19 - 12:20] Então, eu quero que
[12:20 - 12:21] primeiras coisas novas
[12:21 - 12:22] rodem, né?
[12:22 - 12:23] O ideal seria
[12:23 - 12:24] ter essa opção, né?
[12:26 - 12:27] Então, assim...
[12:27 - 12:28] E outra, né?
[12:28 - 12:29] Assim, outra coisa
[12:29 - 12:30] importantíssima aqui,
[12:30 - 12:30] pessoal,
[12:30 - 12:31] o que o Sode falou, né?
[12:33 - 12:34] Nessa sequência,
[12:34 - 12:35] então, imagina que eu tenho
[12:35 - 12:36] dez campanhas.
[12:36 - 12:38] Então, o Maltic vai rodar
[12:38 - 12:38] da primeira,
[12:38 - 12:39] segunda,
[12:39 - 12:39] terceira,
[12:39 - 12:40] até chegar na décima.
[12:40 - 12:41] Só que tem um problema aí.
[12:42 - 12:42] Um problemão.
[12:43 - 12:45] Se na quinta campanha
[12:45 - 12:46] dá um erro,
[12:46 - 12:47] ele para ali.
[12:47 - 12:48] Ele não vai executar
[12:48 - 12:48] a sexta,
[12:48 - 12:49] nem a sétima,
[12:49 - 12:49] nem a oitava.
[12:50 - 12:50] Ele vai rodar
[12:50 - 12:51] até a hora que dá um erro.
[12:51 - 12:52] dá um erro,
[12:52 - 12:52] ele para.
[12:53 - 12:54] Então, se você tem
[12:54 - 12:55] cem campanhas,
[12:55 - 12:56] deu erro na primeira,
[12:57 - 12:57] não roda nenhuma.
[12:59 - 13:00] Então, assim,
[13:00 - 13:01] por isso que é importante, né?
[13:01 - 13:02] A gente entender
[13:02 - 13:02] esse funcionamento,
[13:03 - 13:03] porque quando você vai
[13:03 - 13:04] pegar um Maltic
[13:04 - 13:05] com problema,
[13:05 - 13:06] a gente tem que ter
[13:06 - 13:07] na cabeça, assim,
[13:07 - 13:08] esse checklist,
[13:08 - 13:09] vamos dizer assim, sabe?
[13:10 - 13:10] Eu falei pra vocês,
[13:10 - 13:12] não tá mandando e-mail,
[13:13 - 13:14] vamos olhar a Chrome,
[13:15 - 13:15] né?
[13:16 - 13:17] O cara fala assim,
[13:17 - 13:17] ó,
[13:17 - 13:18] ô Luiz,
[13:19 - 13:20] os meus segmentos aqui,
[13:20 - 13:20] ó,
[13:20 - 13:21] eu criei um segmento,
[13:21 - 13:22] hoje,
[13:22 - 13:23] e esse segmento
[13:23 - 13:24] até agora não encheu.
[13:25 - 13:26] Mas o de ontem encheu.
[13:26 - 13:27] Então, você fala assim,
[13:27 - 13:27] opa,
[13:27 - 13:28] tá funcionando.
[13:29 - 13:30] Ele parou no meio do caminho.
[13:31 - 13:32] Então, assim,
[13:32 - 13:32] você já começa a ter
[13:32 - 13:34] uma ideia
[13:34 - 13:35] de onde procurar.
[13:36 - 13:37] Lembrando que, assim,
[13:37 - 13:38] no Maltic,
[13:38 - 13:39] no mundo do Maltic,
[13:39 - 13:40] se der um erro
[13:40 - 13:41] no meio do caminho,
[13:41 - 13:42] ele vai optar
[13:42 - 13:43] por parar o processamento.
[13:43 - 13:45] Faz todo sentido, né?
[13:45 - 13:46] Na programação,
[13:46 - 13:46] a gente tem a questão
[13:46 - 13:47] da atomicidade,
[13:48 - 13:49] que diz o seguinte, né?
[13:49 - 13:49] Assim,
[13:49 - 13:49] é igual transação
[13:49 - 13:50] de banco de dados, né?
[13:51 - 13:52] Se ela não tiver 100% certa,
[13:53 - 13:54] eu não vou rodar ela.
[13:54 - 13:54] Entendeu?
[13:54 - 13:55] Então,
[13:55 - 13:56] o que o Maltic pensa?
[13:57 - 13:57] Vai que
[13:57 - 13:59] a campanha 5,
[13:59 - 14:00] a campanha 5,
[14:00 - 14:00] coloca o cara
[14:00 - 14:01] na campanha 7.
[14:02 - 14:03] Se a campanha 5
[14:03 - 14:03] não rodou
[14:03 - 14:04] e eu continuei,
[14:04 - 14:05] vai dar pau
[14:05 - 14:05] na campanha 7.
[14:06 - 14:06] Entendeu?
[14:07 - 14:08] Então, ele entende
[14:08 - 14:09] que ele tem que rodar
[14:09 - 14:11] em uma linha
[14:11 - 14:12] e se alguma coisa
[14:12 - 14:13] der errado,
[14:13 - 14:13] ele para tudo.
[14:14 - 14:14] Ele fala assim,
[14:14 - 14:14] opa,
[14:14 - 14:15] deu erro aqui,
[14:15 - 14:16] eu não vou continuar
[14:16 - 14:18] para que não dê
[14:18 - 14:19] mais coisas erradas.
[14:20 - 14:21] Faz todo sentido, né?
[14:21 - 14:21] Então, assim,
[14:22 - 14:22] é uma maneira
[14:22 - 14:24] que ele foi bem polêmica, né?
[14:24 - 14:25] Eu também acho
[14:25 - 14:26] que deveria ter uma opção
[14:26 - 14:26] lá do
[14:26 - 14:27] o que você quer fazer.
[14:28 - 14:29] Ah, eu quero que continue.
[14:29 - 14:30] Deixa rodar.
[14:30 - 14:31] Põe na mão de Deus.
[14:31 - 14:32] Tinha que ter um botãozinho
[14:32 - 14:32] assim, ó.
[14:32 - 14:33] Põe na mão de Deus.
[14:34 - 14:34] Então, assim,
[14:34 - 14:35] travou?
[14:35 - 14:35] Continua.
[14:35 - 14:36] Vamos ver aqui,
[14:36 - 14:38] vamos deixar quieto, né?
[14:38 - 14:39] Mas o padrão dele é assim.
[14:40 - 14:40] Então, pessoal,
[14:40 - 14:42] é importante ter isso em mente.
[14:42 - 14:42] Isso aqui é uma coisa
[14:42 - 14:43] que, assim,
[14:43 - 14:44] eu faço muito consultoria
[14:44 - 14:45] para explicar sempre
[14:45 - 14:46] as mesmas coisas, né?
[14:46 - 14:47] As campanhas
[14:47 - 14:48] são em ordem crescente.
[14:49 - 14:50] Se der um problema em uma,
[14:50 - 14:51] ele para.
[14:52 - 14:53] E aí, pessoal,
[14:53 - 14:54] existe uma
[14:54 - 14:58] sequência não oficial
[14:58 - 15:00] de em que ordem
[15:00 - 15:01] eu devo rodar as coisas.
[15:03 - 15:05] Não é regra, tá?
[15:05 - 15:05] Gente, assim,
[15:05 - 15:06] é um padrão
[15:06 - 15:07] que ao longo do tempo
[15:07 - 15:08] a gente encontrou
[15:08 - 15:09] e a gente acaba
[15:09 - 15:10] seguindo aqui na Power T,
[15:10 - 15:11] que é a própria
[15:11 - 15:12] como eu faço lá
[15:12 - 15:13] o Docker oficial
[15:13 - 15:14] que eu coloquei lá também,
[15:14 - 15:15] porque daí, né?
[15:16 - 15:16] Mas, assim,
[15:16 - 15:19] eu primeiro rodo o segmento,
[15:19 - 15:20] então, assim,
[15:20 - 15:21] a primeira coisa que roda,
[15:21 - 15:21] imagina assim,
[15:22 - 15:23] virou a hora.
[15:24 - 15:24] Primeira coisa
[15:24 - 15:25] que a gente tem que rodar
[15:25 - 15:25] é o segmento.
[15:26 - 15:27] Por quê?
[15:27 - 15:28] Porque como o segmento
[15:28 - 15:29] é a base da campanha,
[15:29 - 15:31] antes de rodar a campanha,
[15:31 - 15:31] eu tenho que estar
[15:31 - 15:32] com o meu segmento em dia.
[15:33 - 15:34] Você concorda com isso daí?
[15:34 - 15:37] Como é que eu vou rodar a campanha
[15:37 - 15:37] se eu não terminei
[15:37 - 15:39] de preencher o segmento?
[15:39 - 15:40] Porque o segmento
[15:40 - 15:41] é a base da campanha.
[15:41 - 15:42] Então, eu primeiro
[15:42 - 15:43] mexo em todos os meus segmentos.
[15:43 - 15:44] A primeira cron
[15:44 - 15:45] que eu vou rodar aqui
[15:45 - 15:46] é o segmento.
[15:48 - 15:48] Depois,
[15:49 - 15:50] eu vou e rodo
[15:50 - 15:51] o campanha Rebuild.
[15:51 - 15:52] A gente vai ver
[15:52 - 15:52] esses comandos
[15:52 - 15:53] daqui a pouco aqui.
[15:54 - 15:55] O campanha Rebuild
[15:55 - 15:56] é uma cron do Malt
[15:56 - 15:57] que tira e coloca
[15:57 - 15:58] as pessoas das campanhas.
[15:59 - 16:00] Então, em algum momento
[16:00 - 16:01] a pessoa vai entrar
[16:01 - 16:02] numa campanha,
[16:03 - 16:04] é o Rebuild
[16:04 - 16:05] que vai fazer isso,
[16:05 - 16:06] e em algum momento
[16:06 - 16:06] ela pode sair
[16:06 - 16:07] de uma campanha.
[16:07 - 16:08] É o Rebuild
[16:08 - 16:09] que vai fazer isso.
[16:09 - 16:10] Então,
[16:10 - 16:11] quando você for calcular
[16:11 - 16:12] o tempo de uma campanha,
[16:12 - 16:12] entenda o seguinte,
[16:13 - 16:14] eu vou ter que somar
[16:14 - 16:15] o tempo do segmento,
[16:15 - 16:17] mais o tempo do Rebuild,
[16:17 - 16:18] mais o tempo
[16:18 - 16:19] do Campanha Trigger,
[16:20 - 16:20] que é o cara
[16:20 - 16:21] que vai realmente
[16:21 - 16:22] rodar a campanha.
[16:23 - 16:24] Então,
[16:24 - 16:24] eu tenho que esperar
[16:24 - 16:25] três comandos
[16:25 - 16:26] rodarem
[16:26 - 16:28] para que aquela campanha
[16:28 - 16:28] funcione.
[16:30 - 16:30] Então,
[16:30 - 16:30] assim,
[16:31 - 16:31] ele é feito
[16:31 - 16:32] dessa maneira
[16:32 - 16:33] para que possa escalar,
[16:34 - 16:35] mas se você colocar
[16:35 - 16:36] dez minutos em casa,
[16:36 - 16:37] vai demorar meia hora
[16:37 - 16:37] para rodar a campanha
[16:37 - 16:38] para o cara,
[16:38 - 16:39] porque ele vai esperar
[16:39 - 16:39] dez minutos
[16:39 - 16:40] para rodar o segmento,
[16:40 - 16:40] dez minutos
[16:40 - 16:42] para poder rodar o Rebuild,
[16:42 - 16:43] mais dez minutos
[16:43 - 16:44] para poder rodar
[16:44 - 16:45] o Trigger.
[16:46 - 16:46] Então,
[16:46 - 16:47] é importante também
[16:47 - 16:48] ter essa noção
[16:48 - 16:50] de como que o Malt
[16:50 - 16:50] que lida
[16:50 - 16:52] com esses comandos aí.
[16:52 - 16:53] Nessa ordem,
[16:53 - 16:54] é o ideal.
[16:54 - 16:54] Então,
[16:54 - 16:55] eu atualizo o segmento,
[16:56 - 16:56] eu vejo quem entrou
[16:56 - 16:57] e quem saiu do segmento,
[16:58 - 16:59] eu atualizo a campanha
[16:59 - 17:00] com o Rebuild,
[17:00 - 17:01] vejo quem entrou
[17:01 - 17:02] e quem saiu da campanha,
[17:02 - 17:03] e aí sim,
[17:03 - 17:04] eu vou lá
[17:04 - 17:05] e executo a campanha,
[17:06 - 17:07] rodo os comandos dela.
[17:08 - 17:09] Depois disso aí,
[17:10 - 17:10] eu vou rodar
[17:10 - 17:11] a fila de e-mail,
[17:12 - 17:12] que a gente chama
[17:12 - 17:13] de Broadcast.
[17:14 - 17:14] Então,
[17:15 - 17:15] o Malt,
[17:15 - 17:16] quando você agenda
[17:16 - 17:17] um e-mail de Broadcast
[17:17 - 17:17] no Malt,
[17:17 - 17:20] o Chrome vai começar
[17:20 - 17:21] a executar aquele e-mail
[17:21 - 17:23] assim que chegar na hora
[17:23 - 17:23] que você marcou
[17:23 - 17:25] para que aquele e-mail
[17:25 - 17:26] seja enviado.
[17:27 - 17:29] Eu também faço isso
[17:29 - 17:30] depois do segmento.
[17:30 - 17:30] Por quê?
[17:30 - 17:31] Porque o Broadcast
[17:31 - 17:32] depende do segmento.
[17:32 - 17:33] Então,
[17:33 - 17:35] campanha e Broadcast
[17:35 - 17:36] dependem do segmento.
[17:36 - 17:36] Então,
[17:36 - 17:36] a gente roda
[17:36 - 17:37] primeiro o segmento.
[17:39 - 17:40] Aqui também
[17:40 - 17:41] tem um caso
[17:41 - 17:42] que antigamente
[17:42 - 17:43] a gente usava,
[17:43 - 17:43] eu coloquei aqui
[17:43 - 17:44] a fim de documentação,
[17:45 - 17:46] que é o Caixa Monitorada.
[17:47 - 17:48] é um recurso
[17:48 - 17:49] que a ideia é muito boa,
[17:50 - 17:51] mas dá muito problema.
[17:51 - 17:52] Porque quando a pessoa
[17:52 - 17:53] responder um e-mail
[17:53 - 17:54] para você,
[17:54 - 17:55] o Malt
[17:55 - 17:56] pode executar
[17:56 - 17:56] alguma coisa.
[17:58 - 17:58] Você já viu, né,
[17:58 - 17:59] essa questão
[17:59 - 18:00] de ter lá a opção
[18:00 - 18:00] de caso
[18:00 - 18:01] a pessoa responda.
[18:02 - 18:02] O problema,
[18:03 - 18:03] pessoal,
[18:03 - 18:03] é que assim,
[18:04 - 18:05] não existe
[18:05 - 18:06] um padrão
[18:06 - 18:07] universal
[18:07 - 18:08] para registrar
[18:08 - 18:09] esse tipo de resposta.
[18:10 - 18:10] Existe padrão
[18:10 - 18:12] para formato de e-mail,
[18:12 - 18:12] mas não tem padrão
[18:12 - 18:13] para resposta.
[18:14 - 18:14] Então,
[18:14 - 18:15] nem toda resposta
[18:15 - 18:16] o Malt
[18:16 - 18:17] é capaz de saber
[18:17 - 18:18] que aquela resposta,
[18:19 - 18:19] aquele e-mail
[18:19 - 18:20] é uma resposta
[18:20 - 18:20] àquele e-mail.
[18:21 - 18:21] O Gmail,
[18:21 - 18:22] por exemplo,
[18:22 - 18:23] que é o provedor
[18:23 - 18:23] mais popular,
[18:24 - 18:25] ele modifica
[18:25 - 18:25] os cabeçalhos
[18:25 - 18:26] do e-mail.
[18:26 - 18:27] Então,
[18:27 - 18:27] quando você manda
[18:27 - 18:27] o e-mail
[18:27 - 18:29] e a pessoa responde,
[18:29 - 18:29] ele vem diferente,
[18:30 - 18:30] o Malt
[18:30 - 18:30] não consegue
[18:30 - 18:31] de lá identificar.
[18:32 - 18:33] Então,
[18:33 - 18:33] assim,
[18:33 - 18:34] funciona?
[18:34 - 18:35] Funciona,
[18:35 - 18:37] mas vai ter vários casos
[18:37 - 18:37] que não vai funcionar.
[18:38 - 18:38] Então,
[18:38 - 18:39] eu prefiro,
[18:39 - 18:40] invento um negócio
[18:40 - 18:40] com a penha,
[18:40 - 18:41] eu prefiro não usar.
[18:41 - 18:42] Entendeu?
[18:42 - 18:42] Essa questão
[18:42 - 18:43] de Caixa Monitorada.
[18:43 - 18:44] Mas tem um comando
[18:44 - 18:46] que fica processando
[18:46 - 18:46] isso daí.
[18:47 - 18:47] Isso daí,
[18:47 - 18:48] desculpa.
[18:49 - 18:50] Um outro comando
[18:50 - 18:52] também que é importante
[18:52 - 18:53] e também acabou
[18:53 - 18:54] ficando em desuso
[18:54 - 18:56] é o que baixa
[18:56 - 18:58] lá o banquinho
[18:58 - 18:58] do MaxMind
[18:58 - 19:00] e processa
[19:00 - 19:00] a geolocalização.
[19:01 - 19:01] Então,
[19:01 - 19:02] quando a Rose
[19:02 - 19:02] abre o e-mail,
[19:03 - 19:04] o Malt
[19:04 - 19:04] pega o IP
[19:04 - 19:05] da Rose,
[19:05 - 19:06] vai nesse banco
[19:06 - 19:06] de dados
[19:06 - 19:06] e fala assim,
[19:06 - 19:07] esse IP
[19:07 - 19:07] aqui é de onde?
[19:07 - 19:08] Esse IP
[19:08 - 19:09] aqui é de São Paulo.
[19:09 - 19:10] Ele vai lá na Rose
[19:10 - 19:10] e atualiza
[19:10 - 19:11] o contato da Rose
[19:11 - 19:12] e fala assim,
[19:12 - 19:12] olha,
[19:12 - 19:13] a Rose está em São Paulo.
[19:13 - 19:15] nem sei se São Paulo
[19:15 - 19:15] que a Rose está,
[19:16 - 19:17] mas dando só um exemplo
[19:17 - 19:17] da gente.
[19:18 - 19:18] Então,
[19:18 - 19:18] assim,
[19:18 - 19:19] essa que é a ideia
[19:19 - 19:22] desse comando
[19:22 - 19:24] de alocalização.
[19:24 - 19:25] O problema
[19:25 - 19:26] desse comando aí,
[19:26 - 19:27] ele ficou defasado
[19:27 - 19:29] porque demora
[19:29 - 19:29] muito
[19:29 - 19:30] para o MaxMind
[19:30 - 19:30] atualizar o banco
[19:30 - 19:31] de dados dele.
[19:31 - 19:32] Eu acho que são
[19:32 - 19:33] sete dias.
[19:34 - 19:34] Então,
[19:34 - 19:35] quem mora em São Paulo,
[19:35 - 19:35] por exemplo,
[19:35 - 19:36] você entrou no viaduto,
[19:36 - 19:37] você está num túnel.
[19:37 - 19:38] Você entrou no túnel,
[19:38 - 19:38] está com o IP.
[19:39 - 19:39] Você saiu do túnel,
[19:39 - 19:40] você está com outro IP.
[19:40 - 19:41] já é outra torre
[19:41 - 19:42] que está te dando
[19:42 - 19:43] o IP.
[19:44 - 19:44] Então,
[19:44 - 19:44] assim,
[19:44 - 19:46] num país como o nosso
[19:46 - 19:46] que toda hora
[19:46 - 19:47] fica mudando de IP,
[19:48 - 19:48] eu moro no interior
[19:48 - 19:49] de São Paulo.
[19:49 - 19:50] Aqui onde eu moro,
[19:50 - 19:53] o IP é praticamente fixo.
[19:53 - 19:54] Onde eu estou agora
[19:54 - 19:54] aqui,
[19:55 - 19:55] eu estou com o IP fixo.
[19:56 - 19:56] Mas assim,
[19:56 - 19:57] na minha cidade,
[19:57 - 19:58] não tem tanta pessoa
[19:58 - 19:59] para ficar roteando
[19:59 - 20:00] IP para elas.
[20:01 - 20:01] Então,
[20:01 - 20:01] acaba que aqui
[20:01 - 20:02] o IP não muda muito.
[20:02 - 20:03] Mas quem mora
[20:03 - 20:04] em cidade grande,
[20:04 - 20:05] o IP muda muito.
[20:05 - 20:07] preferir você usar,
[20:07 - 20:07] por exemplo,
[20:08 - 20:08] um IP stack,
[20:09 - 20:09] algum outro serviço,
[20:09 - 20:11] o mouse tem opção
[20:11 - 20:11] para usar ele,
[20:12 - 20:13] que pega em tempo real
[20:13 - 20:14] a geolocalização.
[20:15 - 20:15] Então,
[20:15 - 20:15] quem precisa
[20:15 - 20:16] de geolocalização,
[20:17 - 20:18] o mouse que hoje
[20:18 - 20:19] tem soluções melhores.
[20:19 - 20:20] Essa daqui acabou
[20:20 - 20:21] que ficou mais defasada.
[20:23 - 20:23] E o mouse também
[20:23 - 20:24] tem um comando
[20:24 - 20:26] que vai dar uma faxina
[20:26 - 20:26] no seu banco.
[20:27 - 20:28] Ele vai dar um grau
[20:28 - 20:29] ali no banco de análise.
[20:29 - 20:30] Também vai ver
[20:30 - 20:30] esse comando aqui.
[20:31 - 20:32] É bom até,
[20:32 - 20:32] às vezes,
[20:32 - 20:33] nem colocar ele na Chrome.
[20:33 - 20:34] Eu coloco,
[20:34 - 20:35] mas é bom não pôr na Chrome
[20:35 - 20:36] dependendo do tamanho
[20:36 - 20:37] do seu Maltic,
[20:37 - 20:37] porque ele pode
[20:37 - 20:38] ficar pisando
[20:38 - 20:39] no seu banco ali.
[20:39 - 20:40] Mas ele vai apagar
[20:40 - 20:41] tudo o que ele considerar
[20:41 - 20:42] que é lixo.
[20:43 - 20:43] Então,
[20:43 - 20:44] ajuda bastante
[20:44 - 20:45] no desempenho do Maltic
[20:45 - 20:46] você rodar aí
[20:46 - 20:47] de tempos em tempos
[20:47 - 20:48] esses comandos aí.
[20:48 - 20:48] Tá bom?
[20:49 - 20:50] Pessoal,
[20:50 - 20:51] alguém tem algum comentário
[20:51 - 20:52] aqui em relação
[20:52 - 20:53] aos comandos?
[20:53 - 20:54] Alguma dúvida aqui
[20:54 - 20:54] em relação
[20:54 - 20:56] à ordem dos comandos?
[20:56 - 20:57] Ao modo como
[20:57 - 20:58] os comandos funcionam?
[20:59 - 21:00] Antes de a gente
[21:00 - 21:00] entrar aqui mesmo
[21:00 - 21:01] nos comandos?
[21:02 - 21:03] Ô, Luiz.
[21:03 - 21:04] Oi.
[21:04 - 21:08] Olhando para essa sequência
[21:08 - 21:08] eu me lembrei
[21:08 - 21:09] de um caso
[21:09 - 21:10] de uma lista
[21:10 - 21:11] que eu me escrevi
[21:11 - 21:11] uma vez
[21:11 - 21:12] numa landing page
[21:12 - 21:14] de um cidadão.
[21:14 - 21:14] Eu nem lembro
[21:14 - 21:15] quem era,
[21:15 - 21:15] mas eu lembro
[21:15 - 21:16] que eu vi
[21:16 - 21:17] que era Maltic
[21:17 - 21:18] que ele usava
[21:18 - 21:21] como ferramenta
[21:21 - 21:21] de automação.
[21:22 - 21:23] E quando eu entrei
[21:23 - 21:24] na lista dele
[21:24 - 21:25] eu recebi
[21:25 - 21:26] o e-mail
[21:26 - 21:27] quase que instantâneo
[21:27 - 21:29] a primeira vez
[21:29 - 21:30] eu acho que eu devo
[21:30 - 21:31] ter pegado
[21:31 - 21:32] naquele momento
[21:32 - 21:33] que estava processando
[21:33 - 21:34] aí eu peguei
[21:34 - 21:34] e me escrevi
[21:34 - 21:35] com outro e-mail
[21:35 - 21:36] para ver
[21:36 - 21:37] se era verdade
[21:37 - 21:38] o meu pensamento
[21:38 - 21:39] e não
[21:39 - 21:39] o e-mail chegou
[21:39 - 21:40] instantâneo
[21:40 - 21:41] de novo.
[21:41 - 21:42] Esse cara
[21:42 - 21:43] pelo jeito
[21:43 - 21:44] ele não seguia
[21:44 - 21:46] essa ordem
[21:46 - 21:47] é que assim
[21:47 - 21:49] se ele usava
[21:49 - 21:49] o formulário
[21:49 - 21:50] do Maltic
[21:50 - 21:52] se você for
[21:52 - 21:53] usar um formulário
[21:53 - 21:54] autônomo
[21:54 - 21:54] a gente vai ter
[21:54 - 21:55] aula de formulário
[21:55 - 21:56] se eu mandar
[21:56 - 21:57] o e-mail
[21:57 - 21:58] pelo formulário
[21:58 - 21:58] autônomo
[21:58 - 21:59] tem uma ação
[21:59 - 22:00] lá no formulário
[22:00 - 22:01] que é enviar e-mail
[22:01 - 22:02] aquele ali
[22:02 - 22:02] sai na hora
[22:02 - 22:02] ele não passa
[22:02 - 22:04] por fila
[22:04 - 22:05] é o próprio
[22:05 - 22:06] formulário
[22:06 - 22:06] que o Roque
[22:06 - 22:07] manda o e-mail
[22:07 - 22:08] ele não
[22:08 - 22:08] ele não
[22:08 - 22:10] ele não
[22:10 - 22:11] precisa da Chrome
[22:11 - 22:12] agora se for
[22:12 - 22:13] um formulário
[22:13 - 22:14] de campanha
[22:14 - 22:15] ou eu ter que
[22:15 - 22:17] esperar um segmento
[22:17 - 22:18] aí vai demorar mesmo
[22:18 - 22:21] eu uso mais
[22:21 - 22:22] formulário de campanha
[22:22 - 22:23] é porque daí
[22:23 - 22:24] ele passa
[22:24 - 22:25] ele vai pular
[22:25 - 22:26] o rebuild
[22:26 - 22:26] então a pessoa
[22:26 - 22:27] preencher o formulário
[22:27 - 22:28] ela cai na campanha
[22:28 - 22:29] mas vai ter que esperar
[22:29 - 22:30] rodar a campanha
[22:30 - 22:30] entendeu
[22:30 - 22:32] se você usa o autônomo
[22:32 - 22:32] o que a gente faz
[22:32 - 22:33] ele fala assim
[22:33 - 22:34] o autônomo é o seguinte
[22:34 - 22:34] aquele obrigado
[22:34 - 22:35] primeiro obrigado
[22:35 - 22:36] lá você manda
[22:36 - 22:37] pelo formulário mesmo
[22:37 - 22:38] entendeu
[22:38 - 22:39] o form já processa
[22:39 - 22:39] na hora
[22:39 - 22:40] aquele e-mail
[22:40 - 22:40] ali pra você
[22:40 - 22:42] e aí você marca
[22:42 - 22:43] uma tag no cara
[22:43 - 22:43] e aí o cara
[22:43 - 22:44] entra no segmento
[22:44 - 22:44] entra na campanha
[22:44 - 22:45] mas ali
[22:45 - 22:46] pode demorar
[22:46 - 22:47] o que não pode demorar
[22:47 - 22:48] é o obrigado
[22:48 - 22:48] vamos dizer assim
[22:48 - 22:49] ou então ali
[22:49 - 22:50] o e-book dele
[22:50 - 22:50] não faz o time
[22:50 - 22:52] então assim
[22:52 - 22:52] essa que é
[22:52 - 22:54] essa que é a questão
[22:54 - 22:54] o Maltic
[22:54 - 22:56] ele tem esses dois formatos
[22:56 - 22:57] pra ajudar mesmo nisso
[22:57 - 22:58] mas tem um outro comando
[22:58 - 22:59] que eu vou te mostrar
[22:59 - 23:00] depois aqui também
[23:00 - 23:00] que é o kickoff
[23:00 - 23:03] é um comando
[23:03 - 23:03] é um truquezinho
[23:03 - 23:04] que o Maltic
[23:04 - 23:05] criou no Maltic 3
[23:05 - 23:07] que ele deixa você rodar
[23:07 - 23:08] o primeiro evento
[23:08 - 23:08] de uma campanha
[23:08 - 23:10] e aí a gente põe
[23:10 - 23:11] pra rodar de um em um minuto
[23:11 - 23:13] da Power Tick
[23:13 - 23:13] que a gente roda ele
[23:13 - 23:14] de um em um minuto
[23:14 - 23:15] então ele não é pesado
[23:15 - 23:16] então dá pra rodar ele
[23:16 - 23:17] loucamente ali
[23:17 - 23:18] pra poder rodar
[23:18 - 23:19] ainda ajudaria
[23:19 - 23:19] no seu caso também
[23:19 - 23:20] do seu e-mail
[23:20 - 23:21] de formulário
[23:21 - 23:21] do seu formulário
[23:21 - 23:22] aí também
[23:22 - 23:22] entendeu?
[23:22 - 23:30] aqui ó
[23:30 - 23:32] o Gerson comentou que
[23:32 - 23:33] em alguns casos
[23:33 - 23:34] moveu os leads
[23:34 - 23:35] de um segmento
[23:35 - 23:36] com um filtro
[23:36 - 23:36] pra um segmento
[23:36 - 23:37] sem filtro
[23:37 - 23:39] compradores de um evento
[23:39 - 23:40] exatamente
[23:40 - 23:40] viu
[23:40 - 23:41] Gerson
[23:41 - 23:42] isso aqui é fantástico
[23:42 - 23:43] Gerson
[23:43 - 23:43] é o seguinte
[23:43 - 23:46] tem segmento
[23:46 - 23:47] que ele é
[23:47 - 23:49] praticamente estático
[23:49 - 23:50] assim
[23:50 - 23:51] não que ele não
[23:51 - 23:52] vai ser modificado
[23:52 - 23:53] mas só vai entrar
[23:53 - 23:53] a pessoa nele
[23:53 - 23:55] nesse caso
[23:55 - 23:56] se você usar filtro
[23:56 - 24:00] ele vai processar
[24:00 - 24:00] o segmento
[24:00 - 24:01] não tem ninguém
[24:01 - 24:02] processa
[24:02 - 24:02] não tem ninguém
[24:02 - 24:03] ele processa
[24:03 - 24:04] não tem ninguém
[24:04 - 24:05] se você não põe
[24:05 - 24:05] filtro
[24:05 - 24:06] o Maltic
[24:06 - 24:07] não processa ele
[24:07 - 24:09] e o que o pessoal faz
[24:09 - 24:09] o pessoal
[24:09 - 24:10] é justamente
[24:10 - 24:10] o que você falou
[24:10 - 24:10] o pessoal
[24:10 - 24:12] pega uma campanha
[24:12 - 24:13] roda uma campanha
[24:13 - 24:14] que só vai pôr o cara
[24:14 - 24:14] no segmento
[24:14 - 24:15] ou um formulário mesmo
[24:15 - 24:16] um formulário
[24:16 - 24:17] assim que a pessoa
[24:17 - 24:18] preenche o formulário
[24:18 - 24:19] na própria ação
[24:19 - 24:19] do formulário
[24:19 - 24:20] é pôr o cara
[24:20 - 24:21] no segmento
[24:21 - 24:22] ou então
[24:22 - 24:22] por API
[24:22 - 24:24] então é isso
[24:24 - 24:24] mesmo que você falou
[24:24 - 24:24] você consegue
[24:24 - 24:26] olhar o seu segmento
[24:26 - 24:26] e você fala
[24:26 - 24:26] putz
[24:26 - 24:27] esse segmento aqui
[24:27 - 24:28] ele é praticamente estável
[24:28 - 24:29] de vez em quando
[24:29 - 24:30] que eu vou inserir
[24:30 - 24:31] um contato nele
[24:31 - 24:32] se você conseguir
[24:32 - 24:33] adicionar diretamente
[24:33 - 24:34] o contato nele
[24:34 - 24:35] ele não usar um filtro
[24:35 - 24:37] você também ganha um bom tempo
[24:37 - 24:38] aí na hora de executar
[24:38 - 24:39] seus comandos do Maltic
[24:39 - 24:40] é uma ideia
[24:40 - 24:41] é uma ideia
[24:41 - 24:42] um pouco mais avançada
[24:42 - 24:42] o Gersh
[24:42 - 24:44] mas está no caminho certo
[24:44 - 24:45] isso aí assim
[24:45 - 24:46] isso aí é um
[24:46 - 24:47] que tem Maltic grande
[24:47 - 24:48] é praticamente
[24:48 - 24:49] obrigatório
[24:49 - 24:50] usar esse conceito
[24:50 - 24:51] a gente só usa
[24:51 - 24:52] segmento dinâmico
[24:52 - 24:53] assim mesmo
[24:53 - 24:54] em alguns casos
[24:54 - 24:54] entendeu
[24:54 - 24:55] Maltic grande
[24:55 - 24:56] é nesse mesmo modo
[24:56 - 24:57] que você falou aí
[24:57 - 24:58] certinho a sua ideia
[24:58 - 25:01] então pessoal
[25:01 - 25:02] a primeira cron
[25:02 - 25:03] que a gente roda
[25:03 - 25:04] é essa daqui
[25:04 - 25:05] esse comandinho aqui
[25:05 - 25:06] PHP
[25:06 - 25:07] BIM
[25:07 - 25:07] Console
[25:07 - 25:08] Maltic
[25:08 - 25:08] segmentos
[25:08 - 25:09] update
[25:09 - 25:11] eu tenho um Maltic
[25:11 - 25:11] aberto aqui
[25:11 - 25:12] deixa eu rodar
[25:12 - 25:13] para vocês verem aqui
[25:13 - 25:15] PHP
[25:15 - 25:17] BIM
[25:17 - 25:18] Console
[25:18 - 25:19] Maltic
[25:19 - 25:20] segmentos
[25:20 - 25:20] update
[25:20 - 25:21] o Maltic
[25:21 - 25:22] tem um truque
[25:22 - 25:24] que alguns comandos
[25:24 - 25:24] você pode usar
[25:24 - 25:26] só a primeira letra dele
[25:26 - 25:27] e ele vai entender
[25:27 - 25:28] então eu não preciso
[25:28 - 25:28] escrever
[25:28 - 25:29] Maltic
[25:29 - 25:30] segmentos
[25:30 - 25:30] update
[25:30 - 25:31] se eu pôr
[25:31 - 25:32] M de Maltic
[25:32 - 25:33] S de segmento
[25:33 - 25:34] U de update
[25:34 - 25:34] ele entende também
[25:34 - 25:36] então ele está espertinho
[25:36 - 25:36] agora
[25:36 - 25:37] ele consegue entender
[25:37 - 25:38] isso aí para a gente
[25:38 - 25:40] esse comandinho aqui
[25:40 - 25:42] assim que eu apertar
[25:42 - 25:42] enter aqui
[25:42 - 25:42] por exemplo
[25:42 - 25:43] eu tenho
[25:43 - 25:44] esse Maltic
[25:44 - 25:44] pouco segmento
[25:44 - 25:45] ele vai rodar
[25:45 - 25:46] pode ver
[25:46 - 25:48] ele não tinha
[25:48 - 25:48] nenhuma mudança
[25:48 - 25:49] em nenhum segmento
[25:49 - 25:50] que eu tenho aqui
[25:50 - 25:51] então eu tenho aqui
[25:51 - 25:51] alguns segmentos
[25:51 - 25:52] ele mostra
[25:52 - 25:53] nenhum contato
[25:53 - 25:54] foi adicionado
[25:54 - 25:55] nenhum contato
[25:55 - 25:55] foi removido
[25:55 - 25:56] e vocês viram
[25:56 - 25:57] que ele rodou rapidinho
[25:57 - 25:59] porque é uma base
[25:59 - 25:59] pequena
[25:59 - 26:00] porque não tinha
[26:00 - 26:01] modificação
[26:01 - 26:01] no contato
[26:01 - 26:03] agora o problema
[26:03 - 26:03] é que assim
[26:03 - 26:03] quando eu ponho
[26:03 - 26:04] um montão
[26:04 - 26:05] de segmento
[26:05 - 26:05] um montão
[26:05 - 26:06] de filtro
[26:06 - 26:07] e está toda hora
[26:07 - 26:08] entrando gente
[26:08 - 26:09] saindo gente
[26:09 - 26:10] aí começa a ficar
[26:10 - 26:11] complicada a coisa
[26:11 - 26:12] você vai ver
[26:12 - 26:13] que o seu Maltic
[26:13 - 26:13] provavelmente
[26:13 - 26:14] vai demorar muito
[26:14 - 26:15] para rodar esse comando
[26:15 - 26:15] aqui
[26:15 - 26:17] então o que eu faço
[26:17 - 26:17] gente
[26:17 - 26:17] assim
[26:17 - 26:19] eu gosto muito
[26:19 - 26:19] de usar listinha
[26:19 - 26:20] de tarefa
[26:20 - 26:21] eu crio
[26:21 - 26:22] uma tarefinha
[26:22 - 26:22] para mim
[26:22 - 26:24] porque uma vez
[26:24 - 26:24] por mês
[26:24 - 26:25] eu abro aqui
[26:25 - 26:26] o Maltic
[26:26 - 26:27] e eu sempre aconselho
[26:27 - 26:27] isso com a consultoria
[26:27 - 26:28] também
[26:28 - 26:29] eu falo assim
[26:29 - 26:30] custódio
[26:30 - 26:30] vai lá
[26:30 - 26:31] e roda esse comando
[26:31 - 26:31] na mão
[26:31 - 26:32] uma vez por mês
[26:32 - 26:34] e vê aí
[26:34 - 26:34] o quanto tempo
[26:34 - 26:35] que demora
[26:35 - 26:35] para rodar
[26:35 - 26:38] ali você identifica
[26:38 - 26:38] que o segmento
[26:38 - 26:39] 2
[26:39 - 26:40] por exemplo
[26:40 - 26:42] demorou 10 minutos
[26:42 - 26:43] e todos os outros
[26:43 - 26:44] demorou 5 segundos
[26:44 - 26:44] para rodar
[26:44 - 26:45] você fala assim
[26:45 - 26:45] nossa
[26:45 - 26:46] o que eu faço
[26:46 - 26:47] desabilito
[26:47 - 26:48] crio o outro
[26:48 - 26:49] será que esse segmento
[26:49 - 26:50] é importante mesmo
[26:50 - 26:50] para mim
[26:50 - 26:52] é só ter uma tarefinha
[26:52 - 26:52] gente
[26:52 - 26:53] um cuidado
[26:53 - 26:54] com o Maltic
[26:54 - 26:54] o Maltic
[26:54 - 26:55] ele precisa
[26:55 - 26:55] assim
[26:55 - 26:56] de um
[26:56 - 26:59] um cuidado
[26:59 - 27:00] a mais
[27:00 - 27:01] essa vistoria
[27:01 - 27:02] vamos chamar assim
[27:02 - 27:02] essa auditoria
[27:02 - 27:03] que você faz
[27:03 - 27:04] no seu Maltic
[27:04 - 27:04] de vir aqui na mão
[27:04 - 27:06] e rodar os comandos
[27:06 - 27:08] ajuda a resolver
[27:08 - 27:09] boa parte do problema
[27:09 - 27:10] e o melhor
[27:10 - 27:11] ajuda até
[27:11 - 27:12] a você não ter problema
[27:12 - 27:13] então se você
[27:13 - 27:14] viu aqui
[27:14 - 27:15] que ele começou
[27:15 - 27:15] a rodar
[27:15 - 27:16] e parou
[27:16 - 27:16] no segmento
[27:16 - 27:17] específico
[27:17 - 27:18] ele vai mostrar ali
[27:18 - 27:19] construindo
[27:19 - 27:20] o segmento 6
[27:20 - 27:20] ele pode ficar ali
[27:20 - 27:22] você fala
[27:22 - 27:22] eita
[27:22 - 27:23] com problema
[27:23 - 27:23] no 6
[27:23 - 27:24] porque era
[27:24 - 27:24] para ser rápido
[27:24 - 27:26] e ele mostra
[27:26 - 27:27] um progresso
[27:27 - 27:27] para vocês
[27:27 - 27:27] na tela
[27:27 - 27:28] olha
[27:28 - 27:29] estou pôr no 10
[27:29 - 27:29] estou pôr no 100
[27:29 - 27:30] estou pôr no 200
[27:30 - 27:31] estou pôr no 300
[27:31 - 27:32] se ficar parado
[27:32 - 27:32] esse número
[27:32 - 27:35] alguma coisa está errada
[27:35 - 27:36] então esse segmento aí
[27:36 - 27:37] você tem que anotar
[27:37 - 27:38] no caderninho seu
[27:38 - 27:38] e eu olho
[27:38 - 27:39] com o meu bloquinho
[27:39 - 27:39] de nota
[27:39 - 27:39] aqui
[27:39 - 27:41] eu vou lá
[27:41 - 27:41] e anoto
[27:41 - 27:42] olha
[27:42 - 27:43] o segmento 50
[27:43 - 27:43] aqui do Maltic
[27:43 - 27:44] do custódio
[27:44 - 27:46] ele está com problema
[27:46 - 27:46] já manda lá
[27:46 - 27:47] e-mail para o custódio
[27:47 - 27:48] dá uma olhadinha
[27:48 - 27:49] no seu segmento 50
[27:49 - 27:49] porque
[27:49 - 27:51] ele está demorando muito
[27:51 - 27:52] está atrasando
[27:52 - 27:53] todos os outros
[27:53 - 27:54] e pode gerar um problema
[27:54 - 27:54] para você
[27:54 - 27:56] recomendo que você
[27:56 - 27:57] refaça ele
[27:57 - 27:58] ou crie outro
[27:58 - 27:58] não sei
[27:58 - 27:59] então assim
[27:59 - 28:01] é um pequeno detalhe
[28:01 - 28:02] pessoal
[28:02 - 28:03] de você abrir o Maltic
[28:03 - 28:04] e rodar esses comandos
[28:04 - 28:06] que ajuda você
[28:06 - 28:07] a ter um diagnóstico
[28:07 - 28:08] o Tiago
[28:08 - 28:09] perguntou
[28:09 - 28:09] o Tiago Lourenço
[28:09 - 28:10] perguntou
[28:10 - 28:11] como que a gente
[28:11 - 28:11] identifica
[28:11 - 28:13] esses problemas aí
[28:13 - 28:13] esse aqui
[28:13 - 28:14] é uma maneira
[28:14 - 28:14] Tiago
[28:14 - 28:15] é você vir aqui
[28:15 - 28:15] e rodar na mão
[28:15 - 28:17] se o Maltic
[28:17 - 28:17] está com erro
[28:17 - 28:18] vai ficar vermelhão
[28:18 - 28:19] gritando na tela
[28:19 - 28:20] o erro
[28:20 - 28:21] se tiver algum erro
[28:21 - 28:22] de data
[28:22 - 28:23] se quebrou alguma coisa
[28:23 - 28:24] no seu Maltic
[28:24 - 28:25] na hora que você
[28:25 - 28:26] for rodar o comando
[28:26 - 28:26] aqui
[28:26 - 28:28] ele vai pegar
[28:28 - 28:28] deixa eu rodar
[28:28 - 28:29] um comando errado
[28:29 - 28:29] para vocês
[28:29 - 28:30] ver como é que fica
[28:30 - 28:30] o erro ali
[28:30 - 28:31] olha lá
[28:31 - 28:32] ele dá
[28:32 - 28:33] se aparecer
[28:33 - 28:36] uma telinha vermelha
[28:36 - 28:37] significa que
[28:37 - 28:38] alguma coisa
[28:38 - 28:38] deu erro
[28:38 - 28:40] é só você ver
[28:40 - 28:41] em qual segmento
[28:41 - 28:41] que foi
[28:41 - 28:41] então ele vai colocar
[28:41 - 28:42] aqui ó
[28:42 - 28:43] segmento 3
[28:43 - 28:44] na hora que ele for rodar
[28:44 - 28:45] se ele rodou
[28:45 - 28:46] e deu certo
[28:46 - 28:47] ele põe essas linhas
[28:47 - 28:47] aqui embaixo
[28:47 - 28:49] adicionei X
[28:49 - 28:50] removi X
[28:50 - 28:51] se na hora de rodar
[28:51 - 28:52] o 3
[28:52 - 28:52] der um erro
[28:52 - 28:54] ele vai pôr o erro
[28:54 - 28:55] que é tudo em vermelho
[28:55 - 28:56] para vocês
[28:56 - 28:57] então sim
[28:57 - 28:58] esse aqui Tiago
[28:58 - 28:59] é o melhor diagnóstico
[28:59 - 29:02] é a melhor maneira
[29:02 - 29:03] que tem de você ver
[29:03 - 29:03] isso daí
[29:03 - 29:05] o Carlos perguntou
[29:05 - 29:06] como que eu chego
[29:06 - 29:06] nessa tela
[29:06 - 29:08] aí cara
[29:08 - 29:08] é o seguinte
[29:08 - 29:09] cada provedor
[29:09 - 29:10] que você usa
[29:10 - 29:10] cara
[29:10 - 29:11] vai ter um jeito
[29:12 - 29:15] se você usa
[29:15 - 29:15] Docker
[29:15 - 29:16] tem uma maneira
[29:16 - 29:16] de rodar isso daqui
[29:16 - 29:17] se você está
[29:17 - 29:17] na Marroche
[29:17 - 29:18] tem uma maneira
[29:18 - 29:19] se você fez
[29:19 - 29:20] no DigitalOcean
[29:20 - 29:21] sem Docker
[29:21 - 29:22] é de uma maneira
[29:22 - 29:23] se você usa
[29:23 - 29:24] o Agius Cloud
[29:24 - 29:24] é uma outra maneira
[29:24 - 29:26] então assim
[29:26 - 29:27] cada provedor
[29:27 - 29:29] vai ter a sua documentação
[29:29 - 29:29] de como é que funciona
[29:29 - 29:31] aqui na PowerTik
[29:31 - 29:32] o Carlos
[29:32 - 29:34] a gente tem um movimento
[29:34 - 29:35] até um dos motivos
[29:35 - 29:36] de eu assumir lá
[29:36 - 29:36] faz 4 anos
[29:36 - 29:37] que eu gerencio
[29:37 - 29:38] o Docker oficial
[29:38 - 29:38] do Maltic
[29:38 - 29:40] é justamente
[29:40 - 29:41] a gente padronizar
[29:41 - 29:41] o ambiente
[29:41 - 29:42] porque hoje
[29:42 - 29:42] cada um
[29:42 - 29:43] meio que puxa
[29:43 - 29:43] o sardinho
[29:43 - 29:44] para um lado
[29:44 - 29:45] então eu pensei assim
[29:45 - 29:46] ao invés de eu montar
[29:46 - 29:47] um da PowerTik
[29:47 - 29:48] eu vou
[29:48 - 29:49] pedir permissão
[29:49 - 29:50] para eles
[29:50 - 29:50] para eu poder
[29:50 - 29:51] gerenciar lá
[29:51 - 29:52] o oficial deles
[29:52 - 29:53] que pelo menos
[29:53 - 29:54] eu consigo
[29:54 - 29:54] ter uma
[29:54 - 29:57] ajudar na padronização
[29:57 - 29:58] porque como eu faço
[29:58 - 29:58] manutenção
[29:58 - 29:59] e eu acabo trabalhando
[29:59 - 30:00] com o Maltic
[30:00 - 30:00] dos outros
[30:00 - 30:01] às vezes
[30:01 - 30:03] estando nesse ambiente
[30:03 - 30:03] aqui
[30:03 - 30:04] ele está totalmente
[30:04 - 30:04] padronizado
[30:04 - 30:05] então
[30:05 - 30:06] qualquer consultor
[30:06 - 30:06] vai saber
[30:06 - 30:07] como é que funciona
[30:07 - 30:07] o MalticDocker
[30:07 - 30:08] que ele é um padrão
[30:08 - 30:08] hoje
[30:08 - 30:09] o problema
[30:09 - 30:10] é quando você
[30:10 - 30:11] não usa o MalticDocker
[30:11 - 30:13] aí meu amigo
[30:13 - 30:13] tem que ver
[30:13 - 30:14] qual o usuário
[30:14 - 30:14] que é
[30:14 - 30:15] aqui por exemplo
[30:15 - 30:16] eu coloquei aqui
[30:16 - 30:18] www.data
[30:18 - 30:20] no MalticDocker
[30:20 - 30:22] eu sempre tenho
[30:22 - 30:22] que escrever
[30:22 - 30:22] isso daqui
[30:22 - 30:24] sudo-u
[30:24 - 30:25] eu estou rodando
[30:25 - 30:26] esse comando aqui
[30:26 - 30:28] usando esse usuário
[30:28 - 30:28] aqui
[30:28 - 30:30] se eu não
[30:30 - 30:31] colocar esse comandinho
[30:31 - 30:32] aqui na frente
[30:32 - 30:32] ou rodar
[30:32 - 30:33] só o comandão direto
[30:33 - 30:34] eu estou como root
[30:34 - 30:35] eu vou mudar
[30:35 - 30:36] a permissão
[30:36 - 30:37] dos arquivos
[30:37 - 30:38] mudando a permissão
[30:38 - 30:38] dos arquivos
[30:38 - 30:39] eu quebro
[30:39 - 30:40] meu cache
[30:40 - 30:41] todo mundo
[30:41 - 30:41] que já viu
[30:41 - 30:42] alguém falar
[30:42 - 30:43] ah problema
[30:43 - 30:43] no cache
[30:43 - 30:45] uma das coisas
[30:45 - 30:45] que causa problema
[30:45 - 30:46] no cache
[30:46 - 30:46] é você rodar
[30:46 - 30:47] comando
[30:47 - 30:48] com um usuário
[30:48 - 30:49] diferente
[30:49 - 30:50] daquele que o
[30:50 - 30:50] servidor web
[30:50 - 30:51] precisa
[30:51 - 30:52] então o meu
[30:52 - 30:53] servidor web
[30:53 - 30:53] ele precisa
[30:53 - 30:54] que seja
[30:54 - 30:55] todos os arquivos
[30:55 - 30:56] sejam
[30:56 - 30:57] do dono
[30:57 - 30:58] www.data
[30:58 - 30:59] então toda vez
[30:59 - 30:59] que eu rodo
[30:59 - 31:00] um comando
[31:00 - 31:00] eu rodo
[31:00 - 31:01] o comando
[31:01 - 31:02] dizendo que eu quero
[31:02 - 31:03] que rode esse comando
[31:03 - 31:04] com o dono
[31:04 - 31:04] da da da
[31:04 - 31:05] então eu não mudo
[31:05 - 31:06] o dono do arquivo
[31:06 - 31:08] isso aí pessoal
[31:08 - 31:09] são detalhes
[31:09 - 31:10] mas que
[31:10 - 31:10] assim
[31:10 - 31:11] nossa
[31:11 - 31:12] mas quebra muito
[31:12 - 31:13] mal de por aí
[31:13 - 31:14] muito mal de por aí
[31:14 - 31:15] quem instala
[31:15 - 31:15] por exemplo
[31:15 - 31:16] Bitnami
[31:16 - 31:18] o Bitnami
[31:18 - 31:19] teve uma época
[31:19 - 31:20] que os arquivos
[31:20 - 31:21] eram de um usuário
[31:21 - 31:22] Ancno
[31:22 - 31:24] então não tinha dono
[31:24 - 31:24] você tinha que
[31:24 - 31:25] fazer uma gambiarra
[31:25 - 31:26] para poder rodar
[31:26 - 31:28] no Agile Cloud
[31:28 - 31:29] é um outro padrão
[31:29 - 31:30] quem instala
[31:30 - 31:31] pelo Amazon
[31:31 - 31:32] pelo Amazon
[31:32 - 31:33] Marketplace
[31:33 - 31:34] é outro padrão
[31:34 - 31:35] no Docker
[31:35 - 31:36] vai ser sempre o mesmo
[31:36 - 31:36] no Docker
[31:36 - 31:36] a maioria
[31:36 - 31:37] vai usar
[31:37 - 31:37] o dono
[31:37 - 31:38] da data
[31:38 - 31:38] eu uso o arquivo
[31:38 - 31:39] nessa pasta aqui
[31:39 - 31:40] mas assim
[31:40 - 31:41] aí o Carlos
[31:41 - 31:43] vê quem instalou
[31:43 - 31:43] para você
[31:43 - 31:44] e aqui pessoal
[31:44 - 31:45] é uma outra dica
[31:45 - 31:46] que eu dou para vocês também
[31:46 - 31:48] aqui na PowerTik
[31:48 - 31:49] por exemplo
[31:49 - 31:49] nosso Maltic
[31:49 - 31:50] é gerenciado
[31:50 - 31:51] então assim
[31:51 - 31:53] os nossos robozinhos
[31:53 - 31:53] gerenciam isso daqui
[31:53 - 31:55] quem quiser mudar
[31:55 - 31:56] alguma coisa aqui
[31:56 - 31:57] fala com a Sara
[31:57 - 31:58] e a Sara vai lá
[31:58 - 31:58] muda
[31:58 - 31:58] ou então eu vou lá
[31:58 - 31:59] e mudo
[31:59 - 31:59] ó gente
[31:59 - 32:00] eu vou mudar aqui
[32:00 - 32:00] para vocês
[32:00 - 32:01] justamente porque
[32:01 - 32:02] vocês não tem
[32:02 - 32:03] esse trabalho aqui
[32:03 - 32:04] mas caso alguém
[32:04 - 32:05] instale o Maltic
[32:05 - 32:06] para vocês
[32:06 - 32:06] vocês tem que pedir
[32:06 - 32:07] duas coisas para esse cara
[32:07 - 32:09] quem que é o usuário
[32:09 - 32:10] o nome do usuário
[32:10 - 32:11] dono dos arquivos
[32:11 - 32:13] e aonde que ele instalou
[32:13 - 32:13] o Maltic
[32:13 - 32:14] o caminho
[32:14 - 32:15] no meu caso aqui
[32:15 - 32:16] ó o caminho é
[32:16 - 32:17] barra var
[32:17 - 32:18] www
[32:18 - 32:19] html
[32:19 - 32:20] essa pastinha aqui
[32:20 - 32:20] ó
[32:20 - 32:21] essa pastinha
[32:21 - 32:23] é onde estão
[32:23 - 32:24] os arquivos do meu Maltic
[32:24 - 32:25] então eu tenho que rodar
[32:25 - 32:25] esse comando
[32:25 - 32:26] nessa pastinha aqui
[32:26 - 32:27] então assim
[32:27 - 32:28] sempre que você pedir
[32:28 - 32:29] para instalar isso daí
[32:29 - 32:31] é
[32:31 - 32:32] ó
[32:32 - 32:32] ah Luiz
[32:32 - 32:33] eu peguei um consultor
[32:33 - 32:33] aqui
[32:33 - 32:34] ele configurou o Maltic
[32:34 - 32:35] para mim
[32:35 - 32:36] manda um e-mail
[32:36 - 32:36] para ele
[32:36 - 32:37] um e-mail
[32:37 - 32:37] e falar
[32:37 - 32:37] migão
[32:37 - 32:38] é
[32:38 - 32:40] duas informações aqui
[32:40 - 32:40] ó
[32:40 - 32:41] o usuário
[32:41 - 32:42] e a pasta
[32:42 - 32:43] sem isso pessoal
[32:43 - 32:43] vai ser difícil
[32:43 - 32:45] até você chegar aqui
[32:45 - 32:45] entendeu
[32:45 - 32:46] então assim
[32:46 - 32:48] são pequenos detalhes
[32:48 - 32:48] que a gente
[32:48 - 32:49] trabalha com consultoria
[32:49 - 32:50] às vezes assim
[32:50 - 32:51] no meu caso aqui
[32:51 - 32:51] né
[32:51 - 32:53] quando a pessoa pede
[32:53 - 32:54] uma consultoria
[32:54 - 32:54] no ambiente
[32:54 - 32:55] que não é docker
[32:55 - 32:56] hoje em dia
[32:56 - 32:57] a gente praticamente
[32:57 - 32:57] não faz
[32:57 - 32:58] né
[32:58 - 33:00] mas quando a gente faz
[33:00 - 33:00] eu
[33:00 - 33:02] retorno no relatório
[33:02 - 33:02] isso daí
[33:02 - 33:03] eu monto um Google Docs
[33:03 - 33:04] lá e retorno
[33:04 - 33:04] olha
[33:04 - 33:06] seu Maltic é esse
[33:06 - 33:07] está nessa versão
[33:07 - 33:08] usuário é esse daqui
[33:08 - 33:10] eu até ponho lá
[33:10 - 33:11] uns exemplos de comandinho
[33:11 - 33:12] para o cara poder rodar
[33:12 - 33:13] então assim
[33:13 - 33:13] quem for trabalhar
[33:13 - 33:14] com consultoria
[33:14 - 33:16] a gente sempre
[33:16 - 33:17] acaba indo
[33:17 - 33:18] para o caminho
[33:18 - 33:18] de falar assim
[33:18 - 33:19] ó
[33:19 - 33:19] eu uso o docker
[33:19 - 33:20] entendeu
[33:20 - 33:21] pelo docker
[33:21 - 33:22] você tem diversos
[33:22 - 33:23] instaladores por aí
[33:23 - 33:24] né
[33:24 - 33:24] mas assim
[33:24 - 33:26] pelo docker
[33:26 - 33:27] você vai ter um problema
[33:27 - 33:28] que é saber
[33:28 - 33:29] gerenciar o docker
[33:29 - 33:30] né
[33:30 - 33:31] o problema do Maltic
[33:31 - 33:31] é que assim
[33:31 - 33:33] apesar de existir
[33:33 - 33:34] o Maltic docker
[33:34 - 33:35] o Maltic
[33:35 - 33:36] acaba tendo
[33:36 - 33:37] que ter uma manutenção
[33:37 - 33:37] então se a pessoa
[33:37 - 33:38] não entende
[33:38 - 33:39] de manutenção
[33:39 - 33:39] não adianta
[33:39 - 33:40] ela nem usar o docker
[33:40 - 33:42] ela vai ter que fazer
[33:42 - 33:42] manutenção do mesmo jeito
[33:42 - 33:43] então assim
[33:43 - 33:43] com o docker
[33:43 - 33:44] sem docker
[33:44 - 33:45] o problema continua
[33:45 - 33:46] o N2N
[33:46 - 33:47] Metabase
[33:47 - 33:48] e outros sistemas
[33:48 - 33:48] eles já se
[33:48 - 33:51] se viram sozinhos
[33:51 - 33:51] né
[33:51 - 33:52] tem um outro tipo
[33:52 - 33:53] de setup
[33:53 - 33:54] então acaba
[33:54 - 33:55] que o fato
[33:55 - 33:55] de usar o docker
[33:55 - 33:56] resolve 100%
[33:56 - 33:57] do problema
[33:57 - 33:57] no Maltic
[33:57 - 33:58] infelizmente não
[33:58 - 33:59] Maltic
[33:59 - 34:00] Wordpress
[34:00 - 34:01] também não é assim
[34:01 - 34:02] diversos sistemas
[34:02 - 34:02] não são assim
[34:02 - 34:02] tá gente
[34:02 - 34:04] eles precisam mesmo
[34:04 - 34:05] de um técnico
[34:05 - 34:05] né
[34:05 - 34:06] o Maltic
[34:06 - 34:06] é um
[34:06 - 34:07] que precisa de um técnico
[34:07 - 34:09] o Carlos perguntou
[34:09 - 34:09] se eu vou ensinar
[34:09 - 34:10] a instalar
[34:10 - 34:10] no
[34:10 - 34:12] então
[34:12 - 34:12] Carlos
[34:12 - 34:14] esse instalador
[34:14 - 34:15] que você usa
[34:15 - 34:15] do N2N
[34:15 - 34:17] a gente está desenvolvendo
[34:17 - 34:18] aqui um upgrade
[34:18 - 34:19] para que você possa
[34:19 - 34:19] instalar também
[34:19 - 34:20] um Maltic
[34:20 - 34:22] o N2N
[34:22 - 34:23] o MongoDB
[34:23 - 34:24] que vai ser material
[34:24 - 34:24] do curso
[34:24 - 34:25] e um Metabase
[34:25 - 34:27] então até o final
[34:27 - 34:27] do curso
[34:27 - 34:28] a gente vai estar
[34:28 - 34:28] disponibilizado
[34:28 - 34:29] para todo mundo
[34:29 - 34:30] que é aluno
[34:30 - 34:31] esses instaladores
[34:31 - 34:31] entendeu
[34:31 - 34:32] todos usando
[34:32 - 34:33] docker
[34:33 - 34:33] tudo né
[34:33 - 34:35] mas eu foquei
[34:35 - 34:35] primeiro no curso
[34:35 - 34:37] e não no instalador
[34:37 - 34:38] porque
[34:38 - 34:39] é que eu falei
[34:39 - 34:39] pra você
[34:39 - 34:39] assim ó
[34:39 - 34:40] usar o Maltic
[34:40 - 34:41] todo mundo vai usar
[34:41 - 34:43] fazer a manutenção
[34:43 - 34:43] do Maltic
[34:43 - 34:44] cara
[34:44 - 34:45] 10% vai fazer
[34:45 - 34:46] então eu falei
[34:46 - 34:46] então eu vou
[34:46 - 34:47] na ONG
[34:47 - 34:48] todo mundo interessa
[34:48 - 34:48] que é usar
[34:48 - 34:49] conhecer as ferramentas
[34:49 - 34:50] depois a gente faz
[34:50 - 34:51] uma aula extra
[34:51 - 34:52] eu faço
[34:52 - 34:53] que nem eu fiz
[34:53 - 34:53] o N2N
[34:53 - 34:54] eu fiz o instalador
[34:54 - 34:55] gravei um cursinho
[34:55 - 34:56] ensinando ele
[34:56 - 34:57] poder usar
[34:57 - 34:58] mas o foco maior
[34:58 - 34:58] aqui é a gente
[34:58 - 34:59] usar ele
[34:59 - 35:00] mas vai ter
[35:00 - 35:01] o instalador
[35:01 - 35:03] e vai ter a aula extra
[35:03 - 35:04] de como que instala
[35:04 - 35:06] como que instala
[35:06 - 35:07] e como que faz
[35:07 - 35:07] a manutenção
[35:07 - 35:08] do N2N
[35:08 - 35:08] eu mostrei
[35:08 - 35:09] como atualiza
[35:09 - 35:10] tudo né
[35:10 - 35:11] mas assim
[35:11 - 35:12] o foco principal
[35:12 - 35:12] agora é a gente
[35:12 - 35:13] usar a ferramenta
[35:13 - 35:14] porque instalar
[35:14 - 35:14] cara
[35:14 - 35:15] ou você já tem
[35:15 - 35:16] instalado
[35:16 - 35:18] ou é muito fácil
[35:18 - 35:19] conseguir o Maltic
[35:19 - 35:19] hoje instalado
[35:19 - 35:20] também
[35:20 - 35:21] mas assim
[35:21 - 35:22] tem alguns detalhes
[35:22 - 35:22] que a gente tem
[35:22 - 35:23] que ficar atento
[35:23 - 35:24] quando você for pedir
[35:24 - 35:25] para alguém
[35:25 - 35:25] vir instalar
[35:25 - 35:26] para você
[35:26 - 35:28] aonde está o Maltic
[35:28 - 35:29] em que pasta
[35:29 - 35:29] está o Maltic
[35:29 - 35:30] e qual é o usuário
[35:30 - 35:31] que é dono
[35:31 - 35:32] dos arquivos
[35:32 - 35:34] aí pessoal
[35:34 - 35:35] então aqui
[35:35 - 35:35] o Luiz
[35:35 - 35:36] Oi
[35:36 - 35:36] pode falar
[35:36 - 35:37] aí
[35:37 - 35:39] por exemplo
[35:39 - 35:40] eu instalei o meu
[35:40 - 35:41] né
[35:41 - 35:42] aí
[35:42 - 35:43] como que eu sei
[35:43 - 35:44] que ele vai estar certo
[35:44 - 35:47] então
[35:47 - 35:48] é assim
[35:48 - 35:48] Rosé
[35:48 - 35:51] por isso que eu falo
[35:51 - 35:51] que é bom
[35:51 - 35:52] de usar o Docker
[35:52 - 35:53] porque assim
[35:53 - 35:55] a gente tem que ver
[35:55 - 35:56] os parâmetros
[35:56 - 35:57] que usou
[35:57 - 35:58] para configurar
[35:58 - 35:59] o server web
[35:59 - 36:00] os parâmetros
[36:00 - 36:00] que usaram
[36:00 - 36:01] para configurar o PHP
[36:01 - 36:03] como que instalou a Chrome
[36:03 - 36:05] qual que é o usuário
[36:05 - 36:06] que roda o Maltic
[36:06 - 36:08] quando você usa o Docker
[36:08 - 36:09] todo mundo
[36:09 - 36:10] usa a mesma coisa
[36:10 - 36:11] então o meu é igual ao seu
[36:11 - 36:12] o Docker
[36:12 - 36:13] ele é um padrão mesmo
[36:13 - 36:15] como se fosse um CD
[36:15 - 36:16] todo mundo roda
[36:16 - 36:17] a mesma música
[36:17 - 36:18] agora
[36:18 - 36:19] quando a gente
[36:19 - 36:20] quando a gente
[36:20 - 36:22] faz fora desse mundo
[36:22 - 36:23] é como se fosse um cover
[36:23 - 36:24] então o refrão aqui
[36:24 - 36:25] é diferente
[36:25 - 36:26] a abertura ali
[36:26 - 36:26] é outra
[36:26 - 36:27] entendeu
[36:27 - 36:28] então assim
[36:28 - 36:29] até para a gente
[36:29 - 36:31] diagnosticar um problema
[36:31 - 36:31] é mais complicado
[36:31 - 36:33] porque
[36:33 - 36:33] por exemplo
[36:33 - 36:34] aqui no Docker
[36:34 - 36:36] o padrão do Docker
[36:36 - 36:37] para quando roda no console
[36:37 - 36:39] é qualquer erro do PHP
[36:39 - 36:41] ser escrito no log
[36:41 - 36:42] qualquer erro
[36:42 - 36:43] então assim
[36:43 - 36:45] o log de quem usa Docker
[36:45 - 36:46] tem muito mais informação
[36:46 - 36:47] do que o log
[36:47 - 36:48] de quem não usa Docker
[36:48 - 36:50] então assim
[36:50 - 36:50] às vezes
[36:50 - 36:53] no Maltic
[36:53 - 36:54] não está com Docker
[36:54 - 36:54] e não está configurado
[36:54 - 36:56] por PHP
[36:56 - 36:57] exibir todo tipo de erro
[36:57 - 36:59] um errinho de cálculo
[36:59 - 37:00] um errinho de data
[37:00 - 37:01] não aparece no log
[37:01 - 37:02] porque configuraram
[37:02 - 37:03] para não mostrar aquilo
[37:03 - 37:04] então assim
[37:04 - 37:06] até para eu identificar
[37:06 - 37:07] que tem uma data errada
[37:07 - 37:08] nesse cenário
[37:08 - 37:09] é mais difícil
[37:09 - 37:10] para você ver como é
[37:10 - 37:10] então assim
[37:10 - 37:11] porque a gente fala assim
[37:11 - 37:12] vamos usar o padrão
[37:12 - 37:14] porque assim
[37:14 - 37:15] a gente consegue
[37:15 - 37:16] como é que eu vou dizer
[37:16 - 37:17] para você assim
[37:17 - 37:18] todo mundo que for trabalhar
[37:18 - 37:20] eu consigo gravar um curso
[37:20 - 37:21] eu posso montar um manual
[37:21 - 37:23] hoje não tem como ter um manual
[37:23 - 37:23] você já percebeu
[37:23 - 37:25] que não tem livro de Maltic
[37:25 - 37:26] o Rodrigo está escrevendo
[37:26 - 37:26] um livro de Maltic
[37:26 - 37:27] mas não tem livro de Maltic
[37:27 - 37:28] por que que não tem
[37:28 - 37:29] porque cada um
[37:29 - 37:30] é um lugar diferente
[37:30 - 37:30] assim
[37:30 - 37:31] não tem um padrão
[37:31 - 37:33] existe o Docker
[37:33 - 37:35] nem quase vídeo
[37:35 - 37:36] assim
[37:36 - 37:36] não tem
[37:36 - 37:37] tem pouco
[37:37 - 37:38] assim
[37:38 - 37:40] é assim
[37:40 - 37:42] cada um faz de um jeito
[37:42 - 37:43] entendeu
[37:43 - 37:44] é o mesmo
[37:44 - 37:44] que eu falei
[37:44 - 37:46] são vícios
[37:46 - 37:47] que vieram do WordPress
[37:47 - 37:48] cada provedor
[37:48 - 37:49] que você for rodar
[37:49 - 37:49] o WordPress
[37:49 - 37:51] também tem uma configuração
[37:51 - 37:52] a vantagem do WordPress
[37:52 - 37:54] é que ele é independente disso
[37:54 - 37:55] o Maltic não
[37:55 - 37:56] o Maltic é dependente disso
[37:56 - 37:57] então para o Maltic
[37:57 - 37:58] é uma desvantagem
[37:58 - 37:59] eu tenho que ir lá
[37:59 - 38:00] e rodar um comandinho
[38:00 - 38:00] no WordPress
[38:00 - 38:02] eu não rodo o comandinho nele
[38:02 - 38:03] mas no Maltic
[38:03 - 38:03] eu tenho que vir aqui
[38:03 - 38:04] e rodar
[38:04 - 38:04] no Maltic
[38:04 - 38:04] eu tenho que ver
[38:04 - 38:06] a permissão do arquivo
[38:06 - 38:07] então nossa
[38:07 - 38:10] a gente acaba usando
[38:10 - 38:10] eu acho que o meu
[38:10 - 38:11] está em Docker
[38:11 - 38:12] não tem
[38:12 - 38:12] mas
[38:12 - 38:13] aí
[38:13 - 38:14] bom
[38:14 - 38:15] eu acho que durante o curso
[38:15 - 38:15] a gente vai vendo
[38:15 - 38:17] o que
[38:17 - 38:18] porque eu não lembro
[38:18 - 38:19] de ter feito essas configurações
[38:19 - 38:19] de Chrome
[38:19 - 38:20] nem nada
[38:20 - 38:20] sim
[38:20 - 38:21] e assim
[38:21 - 38:23] cada um
[38:23 - 38:24] faz um jeito
[38:24 - 38:24] o bom do Docker
[38:24 - 38:25] que assim
[38:25 - 38:28] até o cara
[38:28 - 38:29] perguntou o que é o Docker
[38:29 - 38:30] o Docker
[38:30 - 38:31] o cara diz assim
[38:31 - 38:34] existem diversas maneiras
[38:34 - 38:35] de eu poder
[38:35 - 38:36] configurar um servidor
[38:36 - 38:37] então assim
[38:37 - 38:39] e esse é o problema
[38:39 - 38:40] eu tenho uma visão
[38:40 - 38:41] de como configurar
[38:41 - 38:42] a Rose
[38:42 - 38:43] pode ter outra
[38:43 - 38:44] o custódio
[38:44 - 38:45] pode ter outra
[38:45 - 38:47] quando você usa o Docker
[38:47 - 38:48] a gente usa
[38:48 - 38:50] a visão oficial
[38:50 - 38:50] da empresa
[38:50 - 38:51] então a visão
[38:51 - 38:52] oficial do mount
[38:52 - 38:53] que o servidor
[38:53 - 38:54] tem que ser dessa maneira
[38:54 - 38:55] então sim
[38:55 - 38:56] eu não estou
[38:56 - 38:57] aí eu vou lá
[38:57 - 38:58] e vejo manual
[38:58 - 38:59] a Rose
[38:59 - 39:00] vê o mesmo manual
[39:00 - 39:00] que eu
[39:00 - 39:01] custódio
[39:01 - 39:01] vê o mesmo manual
[39:01 - 39:01] que eu
[39:01 - 39:02] todo mundo sabe
[39:02 - 39:03] onde está
[39:03 - 39:04] configurado
[39:04 - 39:06] quando eu faço
[39:06 - 39:06] do meu jeito
[39:06 - 39:07] e eu não faço
[39:07 - 39:08] o meu manual
[39:08 - 39:09] quando a Rose
[39:09 - 39:10] pega esse mount
[39:10 - 39:11] para poder mexer
[39:11 - 39:11] ela fala assim
[39:11 - 39:11] nossa
[39:11 - 39:12] o que o Luiz fez aqui
[39:12 - 39:14] o Luiz está rodando
[39:14 - 39:15] no usuário Luiz
[39:15 - 39:18] a Chrome
[39:18 - 39:19] ele pôs aonde
[39:19 - 39:19] a Chrome
[39:19 - 39:20] ele pôs a Chrome
[39:20 - 39:20] no arquivo
[39:20 - 39:21] ele pôs a Chrome
[39:21 - 39:22] no usuário
[39:22 - 39:23] a Chrome está salvo
[39:23 - 39:24] no usuário
[39:24 - 39:26] como que eu edito ela
[39:26 - 39:27] então assim
[39:27 - 39:27] o Docker
[39:27 - 39:28] o que ele faz
[39:28 - 39:29] ele padroniza
[39:29 - 39:30] toda essa bagunça
[39:30 - 39:31] é uma bagunça mesmo
[39:31 - 39:32] o termo que eles usam
[39:32 - 39:32] é bagunça
[39:32 - 39:33] é o mess
[39:33 - 39:35] ele pega toda aquela bagunça
[39:35 - 39:36] que cada um faz
[39:36 - 39:36] do seu jeito
[39:36 - 39:37] e fala assim
[39:37 - 39:37] a gente
[39:37 - 39:38] a partir de agora
[39:38 - 39:40] é essa receitinha aqui
[39:40 - 39:41] então vai todo mundo
[39:41 - 39:43] seguir a mesma receita
[39:43 - 39:44] em todos os mautics
[39:44 - 39:46] o Docker mautics
[39:46 - 39:47] ele tem milhões de downloads
[39:47 - 39:47] então assim
[39:47 - 39:48] todos esses milhões
[39:48 - 39:49] de mautics
[39:49 - 39:50] todos estão iguais
[39:50 - 39:51] literalmente iguais
[39:51 - 39:52] com a mesma configuração
[39:52 - 39:53] com os mesmos usuários
[39:53 - 39:55] as mesmas pastas
[39:55 - 39:56] tudo igualzinho
[39:56 - 39:57] então assim
[39:57 - 39:58] aí facilita a vida
[39:58 - 39:59] de quem vai fazer a manutenção
[39:59 - 40:01] e até mesmo
[40:01 - 40:02] quem não é técnico
[40:02 - 40:03] e quer dar uma fuçada
[40:03 - 40:05] é mais fácil
[40:05 - 40:06] para poder aprender também
[40:06 - 40:07] porque você fala assim
[40:07 - 40:07] nossa cara
[40:07 - 40:08] eu vi um vídeo
[40:08 - 40:08] do cara no YouTube
[40:08 - 40:09] mexendo no Docker
[40:09 - 40:10] e o meu é igual ao dele
[40:10 - 40:11] o problema é que se você
[40:11 - 40:12] for no YouTube
[40:12 - 40:14] e achar um vídeo
[40:14 - 40:15] com certeza
[40:15 - 40:15] não é igual ao seu
[40:15 - 40:18] aí bagunça tudo
[40:18 - 40:19] porque aqui
[40:19 - 40:21] eu estou usando o Portainer
[40:21 - 40:23] e acessando o SSH
[40:23 - 40:23] por aqui
[40:23 - 40:25] na maioria das vezes
[40:25 - 40:26] você tem que acessar o SSH
[40:26 - 40:27] pelo PUT
[40:27 - 40:28] então assim
[40:28 - 40:28] eu não estou usando
[40:28 - 40:29] nem o mesmo sistema
[40:29 - 40:32] para poder acessar o SSH
[40:32 - 40:32] entendeu
[40:32 - 40:33] então assim
[40:33 - 40:34] a ideia do Docker
[40:34 - 40:35] é criar um padrão
[40:35 - 40:36] para tudo
[40:36 - 40:37] aqui na PowerTica
[40:37 - 40:37] a gente tem essa missão
[40:37 - 40:38] os nossos todos
[40:38 - 40:39] rodam em Docker
[40:39 - 40:41] e a gente sempre
[40:41 - 40:42] instala em Docker também
[40:42 - 40:43] a ideia de ter um instalador
[40:43 - 40:44] futuramente
[40:44 - 40:45] é a gente padronizar
[40:45 - 40:46] ter uma
[40:46 - 40:51] maneira mais simples
[40:51 - 40:53] de você poder instalar
[40:53 - 40:53] o Maltic
[40:53 - 40:54] mas também ter uma maneira
[40:54 - 40:56] de fazer a manutenção
[40:56 - 40:57] a gente ter um instalador
[40:57 - 40:59] antes da pandemia
[40:59 - 40:59] na pandemia
[40:59 - 41:00] a gente tirou ele
[41:00 - 41:02] porque a pandemia
[41:02 - 41:03] mudou muito o mercado
[41:03 - 41:04] e acabou que não
[41:04 - 41:05] não deu certo mais
[41:05 - 41:06] mas assim
[41:06 - 41:08] ajuda muito
[41:08 - 41:09] esse meu instalador
[41:09 - 41:09] teve mais de mil
[41:09 - 41:10] instalações
[41:10 - 41:11] então assim
[41:11 - 41:12] acabou que foi um
[41:12 - 41:13] foi um sucesso
[41:13 - 41:13] para a gente
[41:13 - 41:14] mas
[41:14 - 41:15] eu não tinha curso
[41:15 - 41:16] na época
[41:16 - 41:16] eu não tinha uma
[41:16 - 41:17] plataforma
[41:17 - 41:19] era tudo muito
[41:19 - 41:20] remendado
[41:20 - 41:21] hoje que a gente
[41:21 - 41:22] montou a plataforma
[41:22 - 41:24] eu consigo ter mais controle
[41:24 - 41:25] quem instalou o N2N
[41:25 - 41:25] viu que
[41:25 - 41:27] ele mostra as etapas
[41:27 - 41:28] que você está instalando
[41:28 - 41:29] se der algum erro ali
[41:29 - 41:29] eu consigo saber
[41:29 - 41:30] em qual etapa
[41:30 - 41:31] que deu erro
[41:31 - 41:32] então gente
[41:32 - 41:33] está montando
[41:33 - 41:34] essa maneira
[41:34 - 41:35] de fazer
[41:35 - 41:36] uma maneira
[41:36 - 41:37] simples
[41:37 - 41:38] para vocês
[41:38 - 41:38] poderem fazer
[41:38 - 41:40] e que vai instalar
[41:40 - 41:40] um Maltic
[41:40 - 41:42] padronizado
[41:42 - 41:43] sem invenção
[41:43 - 41:43] nenhuma
[41:43 - 41:44] nossa
[41:44 - 41:45] e que assim
[41:45 - 41:45] ah Luiz
[41:45 - 41:46] eu não quero que você mexa
[41:46 - 41:46] eu quero que o outro
[41:46 - 41:47] fulano mexa
[41:47 - 41:47] beleza
[41:47 - 41:49] eu tenho a consciência
[41:49 - 41:50] que assim
[41:50 - 41:51] está seguindo um padrão
[41:51 - 41:51] ali
[41:51 - 41:52] aquele cara com certeza
[41:52 - 41:53] sabe o padrão que é
[41:53 - 41:54] então assim
[41:54 - 41:55] a gente tem que lidar
[41:55 - 41:56] com muita coisa
[41:56 - 41:56] sabe o Rosa
[41:56 - 41:57] para poder
[41:57 - 41:58] lançar um sistema
[41:58 - 41:59] o Maltic
[41:59 - 42:00] é um pouquinho
[42:00 - 42:00] mais complicado
[42:00 - 42:02] mas a gente vai conseguir
[42:02 - 42:03] vencer essa batalha
[42:03 - 42:04] que nem a gente conseguiu
[42:04 - 42:05] vencer com o N2N
[42:05 - 42:06] o meu instalador
[42:06 - 42:07] do N2N
[42:07 - 42:09] o primeiro cara
[42:09 - 42:09] que instalou
[42:09 - 42:11] o meu N2N
[42:11 - 42:11] lá pelo meu instalador
[42:11 - 42:12] foi o Jan Ober
[42:12 - 42:13] que é o fundador
[42:13 - 42:14] do N2N
[42:14 - 42:15] porque não pode
[42:15 - 42:16] ter instalador
[42:16 - 42:16] do N2N
[42:16 - 42:18] eu brigamos muito
[42:18 - 42:18] lá com ele
[42:18 - 42:19] e ele falou assim
[42:19 - 42:19] beleza
[42:19 - 42:20] deixa eu ver
[42:20 - 42:20] como é que é
[42:20 - 42:21] então assim
[42:21 - 42:22] o primeiro teste real
[42:22 - 42:23] que eu tive
[42:23 - 42:24] foi do inventor
[42:24 - 42:24] do negócio
[42:24 - 42:25] você imagina
[42:25 - 42:25] com o Fiqueiro
[42:25 - 42:26] não dormi
[42:26 - 42:27] nossa
[42:27 - 42:28] eu fiquei desesperado
[42:28 - 42:28] aqui assim
[42:28 - 42:29] deu soa dor
[42:29 - 42:30] em mim
[42:30 - 42:31] mas ele instalou
[42:31 - 42:31] gostou
[42:31 - 42:32] ele permitiu
[42:32 - 42:33] que a gente fizesse
[42:33 - 42:35] porque ele é fechado
[42:35 - 42:36] só para quem é aluno
[42:36 - 42:36] ele não é aberto
[42:36 - 42:38] mas assim
[42:38 - 42:40] eu quero ter o mesmo esquema
[42:40 - 42:40] com o Maltic
[42:40 - 42:41] eu quero pegar o Maltic
[42:41 - 42:42] e qualquer pessoa
[42:42 - 42:43] consiga instalar
[42:43 - 42:44] e na hora que for rodar
[42:44 - 42:45] um comando
[42:45 - 42:45] na hora que for fazer
[42:45 - 42:46] uma atualização
[42:46 - 42:47] eu não tenho nada
[42:47 - 42:48] inventado ali
[42:48 - 42:48] a ideia é usar
[42:48 - 42:50] o máximo possível
[42:50 - 42:50] de padrão
[42:50 - 42:52] para poder fazer isso
[42:52 - 42:53] para sair um pouco
[42:53 - 42:55] desse problema
[42:55 - 42:55] de cada um
[42:55 - 42:56] ser de um jeito
[42:56 - 42:59] aqui pessoal
[42:59 - 42:59] deixa eu só mostrar
[42:59 - 43:00] mais umas coisas
[43:00 - 43:00] para vocês
[43:00 - 43:02] em relação aos comandos
[43:02 - 43:03] deixa eu limpar
[43:03 - 43:04] aqui a minha tela
[43:04 - 43:07] aqui ó
[43:07 - 43:08] se eu rodar esse comando
[43:08 - 43:09] ele vai rodar o comando
[43:09 - 43:09] para mim
[43:09 - 43:10] se eu apertar aqui
[43:10 - 43:11] um traço H
[43:11 - 43:12] para quem gosta
[43:12 - 43:13] de fuçar
[43:13 - 43:14] lembra que eu falei
[43:14 - 43:14] para vocês
[43:14 - 43:15] sempre tem o manualzinho
[43:15 - 43:16] para a gente poder ver
[43:16 - 43:18] esse traço H
[43:18 - 43:19] no comando
[43:19 - 43:19] é o manual dele
[43:19 - 43:21] e aqui que está
[43:21 - 43:22] a maior parte
[43:22 - 43:23] do segredo do Maltic
[43:23 - 43:25] boa parte
[43:25 - 43:25] do segredo do Maltic
[43:25 - 43:26] está aqui ó
[43:26 - 43:26] isso aqui
[43:26 - 43:27] não está documentado
[43:27 - 43:28] no Maltic
[43:28 - 43:29] não tem isso aqui
[43:29 - 43:30] lá na documentação
[43:30 - 43:30] no Maltic
[43:30 - 43:32] mas tem aqui
[43:32 - 43:33] no traço H
[43:33 - 43:33] do comando
[43:33 - 43:35] então uma dica
[43:35 - 43:35] de ouro
[43:35 - 43:36] para vocês aí
[43:36 - 43:37] aqui ele fala
[43:37 - 43:39] eu tenho diversos
[43:39 - 43:39] parâmetros aqui
[43:39 - 43:41] que permitem
[43:41 - 43:42] que eu customize
[43:42 - 43:43] o modo como a Chrome
[43:43 - 43:44] funciona
[43:44 - 43:45] isso aqui
[43:45 - 43:46] é a base
[43:46 - 43:47] para eu poder
[43:47 - 43:48] escalar o Maltic
[43:48 - 43:49] então quando eu
[43:49 - 43:49] venho aqui
[43:49 - 43:50] por exemplo
[43:50 - 43:51] por padrão
[43:51 - 43:52] aqui ele fala
[43:52 - 43:54] padrão 300
[43:54 - 43:56] ele vai pegar
[43:56 - 43:57] imagina que eu tenho
[43:57 - 43:57] uma base
[43:57 - 43:58] de 100 mil contatos
[43:58 - 44:00] ele vai pegar
[44:00 - 44:01] 300 contatos
[44:01 - 44:02] na minha base
[44:02 - 44:03] processa
[44:03 - 44:04] pega 300
[44:04 - 44:05] processa
[44:05 - 44:05] pega 300
[44:05 - 44:06] processa
[44:06 - 44:07] às vezes
[44:07 - 44:08] você tem uma máquina
[44:08 - 44:09] boa
[44:09 - 44:10] você tem várias CPUs
[44:10 - 44:11] você vai ter
[44:11 - 44:11] várias
[44:11 - 44:13] bastante memória
[44:13 - 44:14] você fala
[44:14 - 44:15] Luiz
[44:15 - 44:16] de 300 em 300
[44:16 - 44:17] até rodar 100 mil
[44:17 - 44:18] vai ficar uma hora
[44:18 - 44:19] rodando isso daqui
[44:19 - 44:20] e às vezes fica
[44:20 - 44:22] você pode vir aqui
[44:22 - 44:22] e mudar
[44:22 - 44:23] traço B
[44:23 - 44:24] 1000
[44:24 - 44:26] então ele vai pegar
[44:26 - 44:26] de 1000 em 1000
[44:26 - 44:27] ao invés de pegar
[44:27 - 44:28] de 300 em 300
[44:28 - 44:29] demorar uma vida
[44:29 - 44:29] para poder rodar isso daí
[44:29 - 44:31] ele vai pegar de 1000 em 1000
[44:31 - 44:32] só de passar
[44:32 - 44:33] um parâmetro
[44:33 - 44:33] para o comando
[44:33 - 44:35] então é muito bom
[44:35 - 44:36] conhecer isso aqui
[44:36 - 44:36] pessoal
[44:36 - 44:37] essa
[44:37 - 44:40] inclusive eu estou
[44:40 - 44:40] montando um manual
[44:40 - 44:41] da Chrome
[44:41 - 44:42] onde eu vou
[44:42 - 44:42] debulhar
[44:42 - 44:44] vai fazer parte
[44:44 - 44:45] da Universidade de Maltic
[44:45 - 44:45] também
[44:45 - 44:46] onde eu vou pegar
[44:46 - 44:47] Chrome
[44:47 - 44:47] assim
[44:47 - 44:48] eu tenho esse artigo
[44:48 - 44:49] aqui do nosso site
[44:49 - 44:50] que é o artigo
[44:50 - 44:51] nosso mais acessado
[44:51 - 44:52] mas aqui
[44:52 - 44:53] tem bastante coisa
[44:53 - 44:54] mas não tem tudo
[44:54 - 44:55] a ideia é
[44:55 - 44:56] eu ter esse material
[44:56 - 44:57] até para poder usar
[44:57 - 44:57] como
[44:57 - 44:59] eu tenho que fazer
[44:59 - 44:59] o meu também
[44:59 - 45:00] tem que pagar
[45:00 - 45:01] o leito das crianças
[45:01 - 45:01] tem dois fios
[45:01 - 45:02] agora para cuidar
[45:02 - 45:04] vou fazer um esqueminha
[45:04 - 45:04] para a pessoa
[45:04 - 45:05] poder vir aqui
[45:05 - 45:05] e baixar
[45:05 - 45:06] esse ebook
[45:06 - 45:06] sabe
[45:06 - 45:07] das Chrome
[45:07 - 45:08] onde a gente vai
[45:08 - 45:09] mostrar
[45:09 - 45:11] todos os parâmetros
[45:11 - 45:12] então aqui por exemplo
[45:12 - 45:13] no Maltic
[45:13 - 45:14] muito grande
[45:14 - 45:16] e o Maltic
[45:16 - 45:16] que tem a máquina
[45:16 - 45:17] para rodar
[45:17 - 45:18] eu posso vir aqui
[45:18 - 45:18] e falar assim
[45:18 - 45:18] olha
[45:18 - 45:19] roda 3
[45:19 - 45:20] em vez de pegar
[45:20 - 45:21] 300 contatos por vez
[45:21 - 45:22] pega mil
[45:22 - 45:23] pega 5 mil
[45:23 - 45:24] 5 mil é muito
[45:24 - 45:24] mas
[45:24 - 45:25] 2 mil
[45:25 - 45:26] já fiz com 2 mil
[45:26 - 45:28] rodar com 2 em 2 mil
[45:28 - 45:29] a CPU
[45:29 - 45:30] fica lá no 100%
[45:30 - 45:31] mas roda
[45:31 - 45:31] entendeu
[45:31 - 45:32] você consegue
[45:32 - 45:33] ganhar tempo
[45:33 - 45:34] de processamento ali
[45:34 - 45:36] aqui pessoal
[45:36 - 45:38] esse também é legal
[45:38 - 45:40] porque aqui
[45:40 - 45:40] você fala
[45:40 - 45:41] aqui ó
[45:41 - 45:43] esse traço M
[45:43 - 45:44] eu não vou mostrar todos
[45:44 - 45:45] mas eu vou mostrar
[45:45 - 45:46] só os principais aqui
[45:46 - 45:47] o traço M
[45:47 - 45:48] o que ele faz
[45:48 - 45:50] é quantos contatos
[45:50 - 45:52] você quer processar
[45:52 - 45:53] na execução
[45:53 - 45:55] então olha só
[45:55 - 45:56] por padrão
[45:56 - 45:57] ele pega todos
[45:57 - 45:58] então eu tenho
[45:58 - 45:59] 100 mil contatos
[45:59 - 45:59] na minha base
[45:59 - 45:59] ele vai precisar
[45:59 - 46:00] 100 mil contatos
[46:00 - 46:00] na minha base
[46:00 - 46:02] eu posso vir aqui
[46:02 - 46:02] e falar
[46:02 - 46:03] eu quero que essa lista
[46:03 - 46:04] aqui ó
[46:04 - 46:05] só tenha ali
[46:05 - 46:06] os top 50
[46:06 - 46:08] então eu posso
[46:08 - 46:09] rodar com
[46:09 - 46:10] traço M50
[46:10 - 46:12] os meus segmentos
[46:12 - 46:12] vão ter no máximo
[46:12 - 46:13] 50 contatos
[46:13 - 46:15] então eu consigo limitar
[46:15 - 46:16] o número de pessoas
[46:16 - 46:17] que vão entrar ali
[46:17 - 46:18] então sim
[46:18 - 46:19] são maneiras
[46:19 - 46:20] que a gente tem
[46:20 - 46:21] de trabalhar
[46:21 - 46:22] com o Maltic
[46:22 - 46:24] vai ter algum caso
[46:24 - 46:24] que isso aí
[46:24 - 46:26] precisa ser desse jeito
[46:26 - 46:27] então sim
[46:27 - 46:28] é uma maneira interessante
[46:28 - 46:30] da gente
[46:30 - 46:32] como eu digo assim
[46:32 - 46:33] manipular o padrão
[46:33 - 46:34] do Maltic
[46:34 - 46:36] aqui pela Chrome
[46:36 - 46:37] nesses parâmetros
[46:37 - 46:37] da Chrome
[46:37 - 46:39] você tem uma infinidade
[46:39 - 46:40] de opções
[46:40 - 46:40] o Maltic
[46:40 - 46:41] por si só já tem
[46:41 - 46:43] aqui eu tenho mais ainda
[46:43 - 46:44] mais opções ainda
[46:44 - 46:46] e aí pessoal
[46:46 - 46:47] aqui tem mais uma opção
[46:47 - 46:49] que eu posso especificar
[46:49 - 46:50] no traço I
[46:50 - 46:51] então ficaria assim
[46:51 - 46:52] por exemplo
[46:52 - 46:53] segmento PD
[46:53 - 46:54] traço I
[46:54 - 46:55] então eu ponho lá
[46:55 - 46:56] acho que 5
[46:56 - 46:57] aqui tem segmento 5
[46:57 - 46:57] olha lá
[46:57 - 46:58] se eu pôr
[46:58 - 46:59] traço I
[46:59 - 47:00] espaço 5
[47:00 - 47:02] eu só vou rodar
[47:02 - 47:03] um segmento 5
[47:03 - 47:03] não vou rodar
[47:03 - 47:04] todos os outros
[47:04 - 47:06] então sim
[47:06 - 47:07] é mais uma maneira
[47:07 - 47:08] que você tem
[47:08 - 47:10] de você poder pegar
[47:10 - 47:11] um segmento específico
[47:11 - 47:12] e rodar ele
[47:12 - 47:14] ali ao longo do dia
[47:14 - 47:15] um segmento
[47:15 - 47:16] que você quer rodar
[47:16 - 47:16] ah Luiz
[47:16 - 47:17] eu vou rodar
[47:17 - 47:17] os meus segmentos
[47:17 - 47:18] 10, 10 minutos
[47:18 - 47:20] mas esse segmento
[47:20 - 47:20] número 5
[47:20 - 47:21] eu quero rodar ele
[47:21 - 47:22] de 1 em 1 minuto
[47:22 - 47:23] então é perfeitamente
[47:23 - 47:24] possível que aconteça isso
[47:24 - 47:26] então pessoal
[47:26 - 47:27] nas crons
[47:27 - 47:29] todas as crons
[47:29 - 47:30] elas tem
[47:30 - 47:31] esse manualzinho aqui
[47:31 - 47:32] e aqui ó
[47:32 - 47:33] tem uma cron
[47:33 - 47:33] que compensa
[47:33 - 47:34] que eu vou mostrar
[47:34 - 47:34] pra vocês
[47:34 - 47:34] que é o
[47:34 - 47:35] campaign trigger
[47:35 - 47:36] deixa eu rodar
[47:36 - 47:36] pra vocês verem
[47:36 - 47:39] esse MCT
[47:39 - 47:39] aqui né
[47:39 - 47:40] o Maltic
[47:40 - 47:42] campaign trigger
[47:42 - 47:43] essa cron
[47:43 - 47:43] aqui
[47:43 - 47:45] ela é responsável
[47:45 - 47:46] por executar
[47:46 - 47:47] a campanha
[47:47 - 47:49] só que ela também
[47:49 - 47:50] tem truquezinhos
[47:50 - 47:50] aqui ó
[47:50 - 47:51] se eu apertar
[47:51 - 47:52] o traço H
[47:52 - 47:53] eu vou ver
[47:53 - 47:54] o que o Maltic
[47:54 - 47:55] permite que eu faça
[47:55 - 47:57] com essa campanha
[47:57 - 47:57] e aqui também
[47:57 - 47:58] tá a outra
[47:58 - 47:59] a outra parte
[47:59 - 48:00] a outra magia
[48:00 - 48:01] do Maltic
[48:01 - 48:01] né
[48:01 - 48:03] eu posso por exemplo
[48:03 - 48:04] passar uma ID
[48:04 - 48:05] um ID de uma campanha
[48:05 - 48:06] então eu posso vir aqui
[48:06 - 48:07] deixa eu ver
[48:07 - 48:08] ele rodou umas campanhas
[48:08 - 48:09] aqui ó
[48:09 - 48:10] campanha 4
[48:10 - 48:11] traço
[48:11 - 48:12] e
[48:12 - 48:13] 4
[48:13 - 48:15] só rodei a campanha 4
[48:15 - 48:17] aí pessoal
[48:17 - 48:18] lembra que eu falei
[48:18 - 48:18] pra vocês
[48:18 - 48:19] que o Maltic
[48:19 - 48:20] ele permite
[48:20 - 48:21] que você escale
[48:21 - 48:22] imagina
[48:22 - 48:23] que essa campanha
[48:23 - 48:23] 4 aqui
[48:23 - 48:24] seja uma campanha
[48:24 - 48:25] gigante
[48:25 - 48:25] um Maltic
[48:25 - 48:26] com um milhão
[48:26 - 48:26] de contatos
[48:26 - 48:28] e ela vai rodar
[48:28 - 48:29] muita coisa
[48:29 - 48:30] eu posso configurar
[48:30 - 48:30] uma máquina
[48:30 - 48:31] só pra rodar ela
[48:31 - 48:32] só pra rodar
[48:32 - 48:33] a campanha 4
[48:33 - 48:34] então assim
[48:34 - 48:35] ela não atrapalharia
[48:35 - 48:36] as outras
[48:36 - 48:36] né
[48:36 - 48:37] essa campanha 4
[48:37 - 48:38] vai rodar de hora
[48:38 - 48:38] em hora
[48:38 - 48:39] nesse Maltic
[48:39 - 48:40] vai sobrecarregar
[48:40 - 48:41] esse Maltic
[48:41 - 48:42] mas o restante inteiro
[48:42 - 48:44] outras crons
[48:44 - 48:45] o segmento
[48:45 - 48:47] tá numa máquina
[48:47 - 48:47] de boinha
[48:47 - 48:48] então eu jogo
[48:48 - 48:49] o problema
[48:49 - 48:50] terceiriza o problema
[48:50 - 48:51] joga o problema
[48:51 - 48:52] pra outra máquina
[48:52 - 48:53] então o Maltic
[48:53 - 48:54] permite que você
[48:54 - 48:54] customize até mesmo
[48:54 - 48:55] desse modo
[48:55 - 48:57] aqui as campanhas
[48:57 - 48:58] e aqui ó
[48:58 - 48:59] ele tem algumas
[48:59 - 49:00] outras opções
[49:00 - 49:00] interessantes
[49:00 - 49:01] não
[49:01 - 49:02] é
[49:02 - 49:03] contact ID
[49:03 - 49:03] aqui por exemplo
[49:03 - 49:05] aqui ó
[49:05 - 49:06] min contact ID
[49:06 - 49:09] e o max contact ID
[49:09 - 49:11] isso aqui serve
[49:11 - 49:12] pra eu poder
[49:12 - 49:12] processar
[49:12 - 49:14] só uma faixa
[49:14 - 49:15] do meu Maltic
[49:15 - 49:16] só uma
[49:16 - 49:17] uma área
[49:17 - 49:19] dos meus contatos
[49:19 - 49:20] geralmente
[49:20 - 49:21] a gente configura
[49:21 - 49:22] um ajuste mais fino
[49:22 - 49:22] assim
[49:22 - 49:23] em Maltic
[49:23 - 49:24] que quer fazer
[49:24 - 49:24] um aquecimento
[49:24 - 49:24] de IP
[49:24 - 49:25] por exemplo
[49:25 - 49:26] então ó
[49:26 - 49:27] vamos trabalhar
[49:27 - 49:28] com uma parte
[49:28 - 49:28] da base
[49:28 - 49:29] então se você tem lá
[49:29 - 49:30] 100 mil contatos
[49:30 - 49:31] vamos configurar
[49:31 - 49:32] as suas crons
[49:32 - 49:33] pra que só trabalhe
[49:33 - 49:34] com 30 mil contatos
[49:34 - 49:35] então
[49:35 - 49:36] por mais que ele tenha
[49:36 - 49:36] 100 mil
[49:36 - 49:37] a cron
[49:37 - 49:37] só processa
[49:37 - 49:38] uma parte
[49:38 - 49:38] da base dele
[49:38 - 49:39] pra poder fazer
[49:39 - 49:39] um aquecimento
[49:39 - 49:39] de IP
[49:39 - 49:40] ou então
[49:40 - 49:41] como falei pra vocês
[49:41 - 49:42] lá no Fargate
[49:42 - 49:43] que eu vou criando
[49:43 - 49:43] máquinas
[49:43 - 49:44] pra rodar as coisas
[49:44 - 49:46] eu posso vir aqui ó
[49:46 - 49:48] usando o max threads
[49:48 - 49:50] e o thread ID
[49:50 - 49:51] e falar assim ó
[49:51 - 49:52] Maltic
[49:52 - 49:54] lembra que eu falei pra vocês
[49:54 - 49:55] que o Maltic
[49:55 - 49:55] não deixa rodar
[49:55 - 49:56] o mesmo comando
[49:56 - 49:57] mais de uma vez
[49:57 - 49:59] então se eu tô rodando
[49:59 - 50:00] esse comando aqui ó
[50:00 - 50:01] Maltic campaign trigger
[50:01 - 50:03] e ele demorar meia hora
[50:03 - 50:04] nessa meia hora
[50:04 - 50:05] eu não consigo rodar
[50:05 - 50:06] rodar outro
[50:06 - 50:06] campaign trigger
[50:06 - 50:07] o Maltic
[50:07 - 50:08] não tá rodando já
[50:08 - 50:10] não vai rodar agora não
[50:10 - 50:11] só que
[50:11 - 50:12] ele tem
[50:12 - 50:13] esse comando
[50:13 - 50:14] especificamente aqui ó
[50:14 - 50:15] ele tem esse cara aqui ó
[50:15 - 50:16] max threads
[50:16 - 50:18] e o thread ID
[50:18 - 50:20] então eu posso pegar
[50:20 - 50:21] esse comando aí
[50:21 - 50:22] e falar assim
[50:22 - 50:22] Maltic
[50:22 - 50:23] eu vou rodar as campanhas
[50:23 - 50:25] em 10 threads
[50:25 - 50:25] ou seja
[50:25 - 50:26] 10 comandos
[50:26 - 50:28] paralelos rodando
[50:28 - 50:29] e aí a hora que eu for
[50:29 - 50:30] configurar cada um deles
[50:30 - 50:31] eu falo ó
[50:31 - 50:31] esse aqui é o comando
[50:31 - 50:33] 1, 2, 3, 4, 5
[50:33 - 50:34] até o décimo
[50:34 - 50:35] então eu ponho o total
[50:35 - 50:36] e eu especifico depois
[50:36 - 50:37] cada um deles
[50:37 - 50:39] isso aqui eu posso
[50:39 - 50:39] pôr em cada um
[50:39 - 50:40] numa máquina
[50:40 - 50:41] então quando você
[50:41 - 50:42] pensar assim
[50:42 - 50:42] nossa Luiz
[50:42 - 50:42] como é que funciona
[50:42 - 50:43] o Maltic
[50:43 - 50:44] com 5 milhões
[50:44 - 50:44] de contatos
[50:44 - 50:45] cara
[50:45 - 50:46] é um 5 milhões
[50:46 - 50:47] 5 máquinas
[50:47 - 50:48] cada máquina
[50:48 - 50:49] rodando 1 milhão
[50:49 - 50:50] pode ser certeza
[50:50 - 50:51] e aí eu falo
[50:51 - 50:52] eu configuro o Maltic
[50:52 - 50:52] olha o Maltic
[50:52 - 50:53] essa máquina aqui ó
[50:53 - 50:54] ele é a thread
[50:54 - 50:54] número 5
[50:54 - 50:55] ou seja
[50:55 - 50:55] ele vai pegar
[50:55 - 50:58] a quinta parte
[50:58 - 50:59] da execução
[50:59 - 51:00] dessa campanha aí
[51:00 - 51:02] isso aqui pessoal
[51:02 - 51:02] é o que faz
[51:02 - 51:03] com que a gente
[51:03 - 51:04] possa escalar o Maltic
[51:04 - 51:05] né
[51:05 - 51:05] de uma maneira
[51:05 - 51:06] que eu consiga
[51:06 - 51:08] dividir ele em máquinas
[51:08 - 51:08] né
[51:08 - 51:09] e conseguir
[51:09 - 51:10] quem tem um Maltic
[51:10 - 51:10] grande
[51:10 - 51:11] quem for trabalhar
[51:11 - 51:11] com um cliente
[51:11 - 51:12] com um Maltic
[51:12 - 51:12] muito grande
[51:12 - 51:13] consiga trabalhar
[51:13 - 51:14] com volumes enormes
[51:14 - 51:14] né
[51:14 - 51:15] de novo né
[51:15 - 51:16] dividindo pra conquistar
[51:16 - 51:17] sem a piadinha
[51:17 - 51:18] do custódio lá
[51:18 - 51:20] ô Luiz
[51:20 - 51:21] oi
[51:21 - 51:22] essa thread
[51:22 - 51:23] tem a ver
[51:23 - 51:23] com a thread
[51:23 - 51:24] da CPU
[51:24 - 51:27] em teoria
[51:27 - 51:28] seria bom
[51:28 - 51:29] ter cada um
[51:29 - 51:30] numa CPU
[51:30 - 51:32] o problema
[51:32 - 51:32] para o custódio
[51:32 - 51:33] é que o Maltic
[51:33 - 51:34] o PHP
[51:34 - 51:35] não é multi-thread
[51:35 - 51:37] entendeu não
[51:37 - 51:38] então assim ó
[51:38 - 51:40] o PHP
[51:40 - 51:41] não vai conseguir
[51:41 - 51:42] colocar cada thread
[51:42 - 51:42] numa CPU
[51:42 - 51:43] entendeu
[51:43 - 51:44] só que daí
[51:44 - 51:45] eu consigo pegar
[51:45 - 51:46] o Docker
[51:46 - 51:47] o Docker
[51:47 - 51:47] eu consigo rodar
[51:47 - 51:48] um container
[51:48 - 51:49] cada CPU
[51:49 - 51:51] então assim
[51:51 - 51:52] tem maneira
[51:52 - 51:53] de rodar isso
[51:53 - 51:53] entendeu
[51:53 - 51:55] mas assim
[51:55 - 51:56] a ideia da thread
[51:56 - 51:56] é só
[51:56 - 51:58] ele permitir
[51:58 - 51:58] que eu rode
[51:58 - 51:59] o mesmo comando
[51:59 - 52:00] em paralelo
[52:00 - 52:02] só que cada comando
[52:02 - 52:02] está pegando
[52:02 - 52:03] uma parte
[52:03 - 52:04] diferente da base
[52:04 - 52:05] se o mesmo comando
[52:05 - 52:06] pega a parte igual
[52:06 - 52:07] ele duplica tudo
[52:07 - 52:08] então
[52:08 - 52:09] imagina que uma campanha
[52:09 - 52:10] que dispara um e-mail
[52:10 - 52:11] eu tenho ali
[52:11 - 52:12] a mesma
[52:12 - 52:12] eu tenho
[52:12 - 52:13] rodando duas vezes
[52:13 - 52:14] o mesmo comando
[52:14 - 52:15] vai mandar dois e-mail
[52:15 - 52:16] para o cara
[52:16 - 52:17] dois e-mail igual
[52:17 - 52:18] então
[52:18 - 52:19] o que essa thread faz
[52:19 - 52:21] é dividir a sua base
[52:21 - 52:21] entendeu
[52:21 - 52:22] então vai dividir
[52:22 - 52:24] vamos supor
[52:24 - 52:24] cem mil contatos
[52:24 - 52:26] você põe dez threads
[52:26 - 52:27] cada thread
[52:27 - 52:28] trabalha com dez mil contatos
[52:28 - 52:29] entendeu
[52:29 - 52:30] agora pode rodar
[52:30 - 52:31] na mesma máquina
[52:31 - 52:32] pode rodar em máquina
[52:32 - 52:33] separada
[52:33 - 52:35] a grande vantagem
[52:35 - 52:35] aqui
[52:35 - 52:36] é que eu estou
[52:36 - 52:37] dividindo a minha máquina
[52:37 - 52:38] e estou rodando as coisas
[52:38 - 52:38] ao mesmo tempo
[52:38 - 52:38] daí
[52:38 - 52:40] então imagina assim
[52:40 - 52:40] imagina que demora
[52:40 - 52:41] quinze
[52:41 - 52:42] vinte minutos
[52:42 - 52:43] para poder rodar
[52:43 - 52:45] uma thread só
[52:45 - 52:46] se eu ponho
[52:46 - 52:47] quatro threads
[52:47 - 52:48] vai demorar cinco minutos
[52:48 - 52:48] eu vou estar mandando
[52:48 - 52:49] quatro
[52:49 - 52:51] quatro coisas ao mesmo tempo
[52:51 - 52:51] ali
[52:51 - 52:52] então se uma
[52:52 - 52:53] demorar vinte
[52:53 - 52:54] vinte por quatro
[52:54 - 52:55] vai dar cinco
[52:55 - 52:55] entendeu
[52:55 - 52:56] então assim
[52:56 - 52:57] a ideia da thread
[52:57 - 52:59] é você usar mais a máquina
[52:59 - 53:00] você usa mais CPU
[53:00 - 53:01] usa mais memória
[53:01 - 53:03] para ganhar tempo
[53:03 - 53:04] para rodar as coisas
[53:04 - 53:04] entendeu
[53:04 - 53:06] isso aí cara
[53:06 - 53:07] é um recurso
[53:07 - 53:08] totalmente oculto
[53:08 - 53:09] no Malte
[53:09 - 53:11] não tem uma documentação
[53:11 - 53:12] disso daí
[53:12 - 53:13] e está ali
[53:13 - 53:14] a gente usa isso aí
[53:14 - 53:14] faz tempo já
[53:14 - 53:15] para poder escalar a Malte
[53:15 - 53:18] e você poder
[53:18 - 53:18] falar assim
[53:18 - 53:19] Luiz
[53:19 - 53:19] eu quero usar mais
[53:19 - 53:20] a minha máquina
[53:20 - 53:21] como eu disse
[53:21 - 53:22] às vezes você tem uma máquina
[53:22 - 53:22] por exemplo
[53:22 - 53:23] uma máquina com oito gigas
[53:23 - 53:24] de memória
[53:24 - 53:25] quatro CPU
[53:25 - 53:26] você olha lá
[53:26 - 53:27] o Htop
[53:27 - 53:28] esse comandinho
[53:28 - 53:28] é que essa máquina
[53:28 - 53:29] tem muita coisa rodando
[53:29 - 53:31] mas você vai ver
[53:31 - 53:32] essa máquina minha
[53:32 - 53:33] a máquina que eu uso
[53:33 - 53:33] para fazer teste
[53:33 - 53:34] ela tem quatro CPUs
[53:34 - 53:36] não estou usando nada
[53:36 - 53:38] está certo
[53:38 - 53:38] esse mouse
[53:38 - 53:39] também não tem nada
[53:39 - 53:40] dele rodando
[53:40 - 53:40] mas você vai ver
[53:40 - 53:41] e falar assim
[53:41 - 53:41] nossa cara
[53:41 - 53:43] eu tenho quatro CPUs
[53:43 - 53:43] e está usando
[53:43 - 53:45] dois por cento
[53:45 - 53:47] é hora de você
[53:47 - 53:47] vir aqui
[53:47 - 53:48] e começar a testar
[53:48 - 53:49] as threads
[53:49 - 53:50] configurar as crons
[53:50 - 53:51] lá para rodar
[53:51 - 53:51] nossa eu vou rodar
[53:51 - 53:52] minha campanha
[53:52 - 53:53] três threads
[53:53 - 53:53] para poder ver
[53:53 - 53:54] o que vai dar
[53:54 - 53:55] você vai ver
[53:55 - 53:56] que vai usar mais
[53:56 - 53:56] a máquina
[53:56 - 53:57] mas vai rodar
[53:57 - 53:58] muito mais rápido
[53:58 - 53:59] as suas campanhas
[53:59 - 54:00] ele vai processar
[54:00 - 54:01] muito mais coisas
[54:01 - 54:02] ao mesmo tempo
[54:02 - 54:03] essa que é a ideia
[54:03 - 54:04] desses parâmetros aqui
[54:04 - 54:05] é um módulo
[54:05 - 54:06] mais avançado
[54:06 - 54:07] tem que ter um conhecimento
[54:07 - 54:08] de Linux
[54:08 - 54:09] para poder acessar
[54:09 - 54:10] aqui e mexer
[54:10 - 54:11] mas é importante
[54:11 - 54:12] que vocês tenham em mente
[54:12 - 54:13] que o Maltic
[54:13 - 54:13] faz isso
[54:13 - 54:15] às vezes pessoal
[54:15 - 54:16] isso aqui
[54:16 - 54:16] é o que vai fazer
[54:16 - 54:17] você fechar
[54:17 - 54:18] ou não o contrato
[54:18 - 54:19] a gente tem aqui
[54:19 - 54:20] alguns clientes
[54:20 - 54:20] gigantes
[54:20 - 54:21] que a gente gerencia
[54:21 - 54:22] e que
[54:22 - 54:23] assim
[54:23 - 54:24] se não fosse
[54:24 - 54:25] essa opção
[54:25 - 54:26] de thread
[54:26 - 54:26] eu não conseguia
[54:26 - 54:27] fazer o cara
[54:27 - 54:27] o cara precisava
[54:27 - 54:28] que fosse assim
[54:28 - 54:29] ele tem que mandar
[54:29 - 54:30] as coisas
[54:30 - 54:30] em um intervalo
[54:30 - 54:30] de tempo
[54:30 - 54:31] muito pequeno
[54:31 - 54:33] e eu sabendo
[54:33 - 54:34] que o Maltic
[54:34 - 54:34] tem essa divisão
[54:34 - 54:35] eu consigo
[54:35 - 54:35] falar para ele
[54:35 - 54:35] beleza
[54:35 - 54:36] olha eu consigo
[54:36 - 54:37] fazer processamento
[54:37 - 54:37] paralelo
[54:37 - 54:38] com o Maltic
[54:38 - 54:39] como ele vai ser
[54:39 - 54:40] paralelo
[54:40 - 54:40] ele vai reduzir
[54:40 - 54:41] o tempo
[54:41 - 54:42] de execução
[54:42 - 54:42] então assim
[54:42 - 54:44] sabendo que existe
[54:44 - 54:44] mesmo que você
[54:44 - 54:45] não saiba fazer
[54:45 - 54:46] mas sabendo que existe
[54:46 - 54:47] já é um caminho
[54:47 - 54:48] tem consultoria gente
[54:48 - 54:49] que a gente não faz
[54:49 - 54:50] nada
[54:50 - 54:50] eu falei para vocês
[54:50 - 54:52] eu tenho cliente
[54:52 - 54:52] aqui que eu nunca
[54:52 - 54:53] vi o Maltic
[54:53 - 54:54] o cara só vem
[54:54 - 54:55] fala comigo
[54:55 - 54:56] eu venho
[54:56 - 54:56] mostro para ele
[54:56 - 54:57] ele vai lá e faz
[54:57 - 54:58] mas assim
[54:58 - 54:59] é uma maneira
[54:59 - 54:59] que eu tenho
[54:59 - 55:00] de conseguir
[55:00 - 55:01] essa consultoria
[55:01 - 55:02] ele vem e conversa
[55:02 - 55:02] comigo
[55:02 - 55:03] porque ele sabe
[55:03 - 55:03] que eu conheço
[55:03 - 55:04] esses atalhos
[55:04 - 55:05] aqui e agora
[55:05 - 55:06] vocês conhecem
[55:06 - 55:06] também
[55:06 - 55:08] é só rodar o comandinho
[55:08 - 55:09] põe um traço H
[55:09 - 55:09] na frente dele
[55:09 - 55:10] que ele vai te mostrar
[55:10 - 55:10] aqui
[55:10 - 55:12] aqui
[55:12 - 55:12] custódia
[55:12 - 55:15] então esse parâmetro
[55:15 - 55:15] aqui
[55:15 - 55:16] kickoff
[55:16 - 55:16] only
[55:16 - 55:19] esse kickoff
[55:19 - 55:20] only
[55:20 - 55:20] o que ele vai fazer
[55:20 - 55:21] ele vai rodar a campanha
[55:21 - 55:23] só o primeiro evento
[55:23 - 55:23] que ele chama
[55:23 - 55:24] de pontapé
[55:24 - 55:25] então ele vai pegar
[55:25 - 55:27] a primeira caixinha
[55:27 - 55:27] da campanha
[55:27 - 55:28] e vai rodar só ela
[55:28 - 55:29] então sim
[55:29 - 55:31] ele usa muito menos
[55:31 - 55:31] memória
[55:31 - 55:32] muito menos CPU
[55:32 - 55:35] mas ele vai rodar
[55:35 - 55:35] isso aí mais rápido
[55:35 - 55:36] do que você
[55:36 - 55:37] então se o seu primeiro evento
[55:37 - 55:38] é disparar um e-mail
[55:38 - 55:39] ele dispara o seu e-mail
[55:39 - 55:40] rapidinho
[55:40 - 55:41] depois
[55:41 - 55:42] no outro processamento
[55:42 - 55:42] de Chrome
[55:42 - 55:44] que não tem esse parâmetro
[55:44 - 55:44] kickoff
[55:44 - 55:46] ele vai rodar a campanha inteira
[55:46 - 55:47] entendeu não
[55:47 - 55:48] então
[55:48 - 55:49] às vezes pessoal
[55:49 - 55:50] é aquele esquema
[55:50 - 55:51] do dividir
[55:51 - 55:52] para conquistar né
[55:52 - 55:53] eu usando
[55:53 - 55:54] esses parâmetros aqui
[55:54 - 55:56] eu consigo melhorar
[55:56 - 55:57] o Maltic
[55:57 - 55:58] seja ele pessoal
[55:58 - 55:59] numa instalação normal
[55:59 - 56:00] numa VPS
[56:00 - 56:01] lá de 10 dólares
[56:01 - 56:02] até lá
[56:02 - 56:03] dá para usar
[56:03 - 56:03] desse jeito aqui
[56:03 - 56:04] né
[56:04 - 56:05] mas assim
[56:05 - 56:06] geralmente eu vou usar
[56:06 - 56:07] isso daqui
[56:07 - 56:07] no Maltic
[56:07 - 56:08] muito grande
[56:08 - 56:09] então quem for
[56:09 - 56:10] prospectar
[56:10 - 56:10] em um cliente
[56:10 - 56:11] que tem um Maltic
[56:11 - 56:11] grande
[56:11 - 56:12] que vai ter um Maltic
[56:12 - 56:12] grande
[56:12 - 56:14] tenha em mente
[56:14 - 56:15] que dá para vir aqui
[56:15 - 56:15] e fuçar aqui
[56:15 - 56:16] nessas opções
[56:16 - 56:18] das crons aqui
[56:18 - 56:19] e ver que cada
[56:19 - 56:20] cada cron
[56:20 - 56:21] oferece uma coisa
[56:21 - 56:21] diferente
[56:21 - 56:22] se eu vier aqui
[56:22 - 56:22] no Broadcast
[56:22 - 56:23] por exemplo
[56:23 - 56:24] Maltic
[56:24 - 56:25] Broadcast
[56:25 - 56:25] Send
[56:25 - 56:28] o Broadcast
[56:28 - 56:28] é o que manda
[56:28 - 56:29] as newsletters
[56:29 - 56:29] né
[56:29 - 56:30] manda lá os e-mails
[56:30 - 56:30] do segmento
[56:30 - 56:32] eu posso vir aqui
[56:32 - 56:34] eu posso colocar
[56:34 - 56:35] aqui eu não tenho
[56:35 - 56:36] a opção de thread
[56:36 - 56:37] mas eu tenho a opção
[56:37 - 56:39] da faixa de contato
[56:39 - 56:41] Min Contact ID
[56:41 - 56:42] Max Contact ID
[56:42 - 56:43] então de novo
[56:43 - 56:44] geralmente
[56:44 - 56:45] quando ele está
[56:45 - 56:45] numa fase
[56:45 - 56:46] de aquecimento
[56:46 - 56:46] de IP
[56:46 - 56:48] o cara comprou
[56:48 - 56:50] um IP dedicado
[56:50 - 56:50] para ele
[56:50 - 56:52] ou ele quer mesmo
[56:52 - 56:53] fazer um aquecimento
[56:53 - 56:53] da base dele
[56:53 - 56:54] por aqui
[56:54 - 56:55] você consegue falar
[56:55 - 56:56] ele vai criar
[56:56 - 56:57] um Broadcast
[56:57 - 56:58] para uma campanha
[56:58 - 56:59] vai pôr todo mundo
[56:59 - 56:59] na campanha
[56:59 - 57:01] eu estou forçando
[57:01 - 57:01] o Maltic
[57:01 - 57:03] mesmo tendo
[57:03 - 57:04] 100 mil contatos
[57:04 - 57:05] naquele Broadcast
[57:05 - 57:06] para mandar
[57:06 - 57:07] eu posso vir aqui
[57:07 - 57:08] e forçar o Maltic
[57:08 - 57:08] a só mandar
[57:08 - 57:09] para um grupo
[57:09 - 57:10] específico
[57:10 - 57:11] então assim
[57:11 - 57:11] isso que a gente faz
[57:11 - 57:12] aquecimento
[57:12 - 57:13] a gente vai aos poucos
[57:13 - 57:13] mandando para grupos
[57:13 - 57:14] diferentes
[57:14 - 57:15] então numa semana
[57:15 - 57:16] eu vou mandar
[57:16 - 57:17] para o grupo A
[57:17 - 57:19] que é do 1
[57:19 - 57:20] até o 10 mil
[57:20 - 57:22] aí passou uma semana
[57:22 - 57:23] eu pego do 10 mil e 1
[57:23 - 57:25] até o 20 mil
[57:25 - 57:25] então por mais
[57:25 - 57:26] que ele enche
[57:26 - 57:27] os segmentos
[57:27 - 57:27] e a ideia
[57:27 - 57:28] é ele não filtrar
[57:28 - 57:28] mesmo
[57:28 - 57:29] vai pôr todo mundo
[57:29 - 57:30] na campanha lá
[57:30 - 57:31] mas eu estou forçando
[57:31 - 57:31] o meu Maltic
[57:31 - 57:32] a trabalhar
[57:32 - 57:33] com partes específicas
[57:33 - 57:35] essa consultoria
[57:35 - 57:36] sai muito também
[57:36 - 57:37] porque quando você pega
[57:37 - 57:37] um Maltic
[57:37 - 57:38] com 100 mil contatos
[57:38 - 57:39] a primeira coisa
[57:39 - 57:39] que o cara quer fazer
[57:39 - 57:40] é saber
[57:40 - 57:40] quem está abrindo
[57:40 - 57:41] quem não está abrindo
[57:41 - 57:42] porque de novo
[57:42 - 57:43] tem que alinhar
[57:43 - 57:44] a expectativa dele
[57:44 - 57:44] fala assim
[57:44 - 57:44] amigo
[57:44 - 57:45] vamos fazer o seguinte
[57:45 - 57:46] esse primeiro mês aqui
[57:46 - 57:48] é só fatiando
[57:48 - 57:48] sua base
[57:48 - 57:49] eu vou fatiar
[57:49 - 57:50] sua base
[57:50 - 57:50] para a gente poder
[57:50 - 57:51] conhecer a base
[57:51 - 57:53] a partir desse mês aqui
[57:53 - 57:55] a gente vai
[57:55 - 57:56] começar a mandar
[57:56 - 57:57] para a base toda
[57:57 - 57:58] mas assim
[57:58 - 57:59] por aqui
[57:59 - 58:00] você força
[58:00 - 58:01] a pessoa
[58:01 - 58:02] a trabalhar
[58:02 - 58:03] com uma fatia
[58:03 - 58:03] específica
[58:03 - 58:04] da base dela
[58:04 - 58:06] então cada comando
[58:06 - 58:06] pessoal
[58:06 - 58:07] tem os seus próprios parâmetros
[58:07 - 58:08] cada comando
[58:08 - 58:09] tem uma maneira
[58:09 - 58:09] de trabalhar
[58:09 - 58:10] eu posso vir aqui
[58:10 - 58:11] e pôr o limite
[58:11 - 58:13] quantos contatos
[58:13 - 58:14] que eu vou
[58:14 - 58:15] carregar da base
[58:15 - 58:16] por vez
[58:16 - 58:17] quantos que eu vou
[58:17 - 58:18] mandar por vez
[58:18 - 58:19] olha só
[58:19 - 58:22] não sei se alguém
[58:22 - 58:23] aqui usa o e-mail
[58:23 - 58:23] em fila
[58:23 - 58:24] no Maltic
[58:24 - 58:25] todo mundo usa o e-mail
[58:25 - 58:25] em fila
[58:25 - 58:27] não tem lá a opção
[58:27 - 58:28] de enviar e-mail
[58:28 - 58:29] de imediato
[58:29 - 58:30] que o e-mail
[58:30 - 58:31] não cai na fila
[58:31 - 58:32] ele já dispara direto
[58:32 - 58:35] geralmente trava
[58:35 - 58:36] trava por quê?
[58:37 - 58:38] porque o padrão
[58:38 - 58:39] aqui é 30
[58:39 - 58:40] então o Maltic
[58:40 - 58:41] sempre manda
[58:41 - 58:42] 30 e-mails
[58:42 - 58:42] por vez
[58:42 - 58:43] quando você está
[58:43 - 58:44] no imediato
[58:44 - 58:45] ou o batch
[58:45 - 58:45] aqui por exemplo
[58:45 - 58:46] desculpa
[58:46 - 58:47] o padrão
[58:47 - 58:47] que é 30
[58:47 - 58:49] então assim
[58:49 - 58:50] imagina que você vai
[58:50 - 58:50] mandar 30 e-mails
[58:50 - 58:51] por segundo
[58:51 - 58:51] praticamente
[58:51 - 58:52] 30 e-mails
[58:52 - 58:53] numa requisição
[58:53 - 58:53] só
[58:53 - 58:55] então às vezes
[58:55 - 58:56] configurando lá
[58:56 - 58:57] para o envio imediato
[58:57 - 58:57] vindo aqui
[58:57 - 58:58] colocando 1
[58:58 - 58:59] ele vai mandar
[58:59 - 59:00] um e-mail por vez
[59:00 - 59:01] então assim
[59:01 - 59:02] tudo aqui pessoal
[59:02 - 59:03] é parametrizável
[59:03 - 59:04] é importante vocês saberem
[59:04 - 59:05] que existem as opções
[59:05 - 59:06] mas aqui como eu disse
[59:06 - 59:07] é uma coisa mais avançada
[59:07 - 59:08] a gente ficaria
[59:08 - 59:10] meses explicando
[59:10 - 59:10] isso daqui
[59:10 - 59:12] mas o importante
[59:12 - 59:13] é saber que tem
[59:13 - 59:14] tem muita gente
[59:14 - 59:15] que usa o Maltic
[59:15 - 59:16] há muitos anos
[59:16 - 59:16] e nem imagina
[59:16 - 59:17] que tem essa opção aqui
[59:17 - 59:18] que tem todas
[59:18 - 59:19] as opções aqui
[59:19 - 59:21] então assim
[59:21 - 59:21] como eu disse
[59:21 - 59:22] é uma ferramenta
[59:22 - 59:23] fantástica
[59:23 - 59:23] é uma ferramenta
[59:23 - 59:25] totalmente escalável
[59:25 - 59:26] é uma ferramenta
[59:26 - 59:26] que dá para atender
[59:26 - 59:27] todos os pulos
[59:27 - 59:28] do pequeno
[59:28 - 59:29] até o grande
[59:29 - 59:31] que tem muita coisa
[59:31 - 59:31] no Maltic
[59:31 - 59:32] que é escondido
[59:32 - 59:32] isso aqui
[59:32 - 59:33] é escondido
[59:33 - 59:34] é uma coisa que assim
[59:34 - 59:35] eu tenho que ir lá
[59:35 - 59:35] no servidor
[59:35 - 59:36] rodar o comando
[59:36 - 59:37] para um traço H
[59:37 - 59:38] para saber
[59:38 - 59:39] que eu posso
[59:39 - 59:40] trabalhar com uma fatia
[59:40 - 59:42] da minha base
[59:42 - 59:43] então assim
[59:43 - 59:43] de novo
[59:43 - 59:45] a ideia de montar
[59:45 - 59:46] a Universidade de Maltic
[59:46 - 59:47] é a gente
[59:47 - 59:49] mostrar esses truques
[59:49 - 59:51] mostrar esses segredos
[59:51 - 59:52] eu quero que vocês
[59:52 - 59:53] quando alguém
[59:53 - 59:54] pedir uma informação
[59:54 - 59:54] para vocês
[59:54 - 59:55] vocês
[59:55 - 59:56] Luiz eu não sei fazer
[59:56 - 59:57] não tem problema
[59:57 - 59:58] mas você sabe
[59:58 - 59:58] que existe
[59:58 - 59:59] você sabe
[59:59 - 59:59] que dá para fazer
[59:59 - 01:00:01] esse já é assim
[01:00:01 - 01:00:02] meio caminho andado
[01:00:02 - 01:00:04] saber fazer pessoal
[01:00:04 - 01:00:04] tem gente
[01:00:04 - 01:00:04] que não trabalha
[01:00:04 - 01:00:05] com a parte técnica
[01:00:05 - 01:00:06] mas assim
[01:00:06 - 01:00:07] tem gente
[01:00:07 - 01:00:07] que vocês vão
[01:00:07 - 01:00:08] trabalhar com a cabeça
[01:00:08 - 01:00:09] vocês vão saber
[01:00:09 - 01:00:10] o limite da ferramenta
[01:00:10 - 01:00:11] na hora de colocar
[01:00:11 - 01:00:12] lá num contrato
[01:00:12 - 01:00:13] vocês vão saber
[01:00:13 - 01:00:14] o que vocês estão vendendo
[01:00:14 - 01:00:15] vocês estão prometendo
[01:00:15 - 01:00:16] uma coisa
[01:00:16 - 01:00:16] que você sabe
[01:00:16 - 01:00:17] que tem como fazer
[01:00:17 - 01:00:19] ou alguma coisa
[01:00:19 - 01:00:20] que você sabe
[01:00:20 - 01:00:20] que o Maltic
[01:00:20 - 01:00:21] não faz
[01:00:21 - 01:00:22] então assim
[01:00:22 - 01:00:22] aqui
[01:00:22 - 01:00:24] aqui dá para você ver
[01:00:24 - 01:00:25] por exemplo
[01:00:25 - 01:00:26] que não tem como
[01:00:26 - 01:00:27] só consigo mandar
[01:00:27 - 01:00:28] para Hotmail
[01:00:28 - 01:00:29] a não ser que você
[01:00:29 - 01:00:30] crie um segmento
[01:00:30 - 01:00:31] que só filtra
[01:00:31 - 01:00:31] Hotmail
[01:00:31 - 01:00:31] dá
[01:00:31 - 01:00:32] mas por aqui
[01:00:32 - 01:00:33] não dá
[01:00:33 - 01:00:34] então vocês sabem
[01:00:34 - 01:00:36] que até onde
[01:00:36 - 01:00:36] o Maltic vai
[01:00:36 - 01:00:37] e até onde
[01:00:37 - 01:00:37] o Maltic não vai
[01:00:37 - 01:00:39] esse que é o principal
[01:00:39 - 01:00:39] objetivo nosso
[01:00:39 - 01:00:41] essa aula aqui
[01:00:41 - 01:00:41] que é uma aula de Chrome
[01:00:41 - 01:00:43] é para mostrar para vocês
[01:00:43 - 01:00:44] que tem muito mais
[01:00:44 - 01:00:45] coisa para explorar
[01:00:45 - 01:00:47] ele é totalmente
[01:00:47 - 01:00:48] escalável
[01:00:48 - 01:00:50] a maneira que vocês
[01:00:50 - 01:00:50] usam hoje
[01:00:50 - 01:00:51] não é errada
[01:00:51 - 01:00:52] mas era padrão
[01:00:52 - 01:00:53] então ela foi pensada
[01:00:53 - 01:00:54] para todo mundo
[01:00:54 - 01:00:55] genérico
[01:00:55 - 01:00:56] mas quando você
[01:00:56 - 01:00:57] começa a sair
[01:00:57 - 01:00:57] fora da caixinha
[01:00:57 - 01:00:58] nossa Luiz
[01:00:58 - 01:00:58] o meu Maltic
[01:00:58 - 01:00:59] aqui eu estou
[01:00:59 - 01:01:00] com 80 mil contatos
[01:01:00 - 01:01:02] numa máquina boa
[01:01:02 - 01:01:03] e mesmo assim
[01:01:03 - 01:01:04] está lento
[01:01:04 - 01:01:05] é hora de vir
[01:01:05 - 01:01:06] explorar
[01:01:06 - 01:01:06] essas opções aqui
[01:01:06 - 01:01:07] ah vamos colocar
[01:01:07 - 01:01:08] o banco
[01:01:08 - 01:01:09] no lugar gerenciado
[01:01:09 - 01:01:10] vai no digital
[01:01:10 - 01:01:10] hoje
[01:01:10 - 01:01:12] dá uma máquina
[01:01:12 - 01:01:12] aí de banco
[01:01:12 - 01:01:13] gerenciado
[01:01:13 - 01:01:14] eles mesmos
[01:01:14 - 01:01:14] fazem a migração
[01:01:14 - 01:01:15] para vocês
[01:01:15 - 01:01:15] eu acho
[01:01:15 - 01:01:17] então você desafoga
[01:01:17 - 01:01:17] a máquina
[01:01:17 - 01:01:19] o banco de dados
[01:01:19 - 01:01:19] está num lugar
[01:01:19 - 01:01:21] que tem apoio técnico
[01:01:21 - 01:01:21] deles lá
[01:01:21 - 01:01:22] que está pagando
[01:01:22 - 01:01:22] para eles
[01:01:22 - 01:01:23] para ter isso daí
[01:01:23 - 01:01:24] já melhora
[01:01:24 - 01:01:25] entendeu
[01:01:25 - 01:01:26] ah Luiz
[01:01:26 - 01:01:26] eu tenho um contato
[01:01:26 - 01:01:27] aqui com 500 mil contatos
[01:01:27 - 01:01:29] uma newsletter grande
[01:01:29 - 01:01:30] isso aqui
[01:01:30 - 01:01:31] ajuda 100%
[01:01:31 - 01:01:32] a quantidade de clientes
[01:01:32 - 01:01:33] que eu tenho
[01:01:33 - 01:01:33] que só manda
[01:01:33 - 01:01:33] newsletter
[01:01:33 - 01:01:35] não tem nenhuma campanha
[01:01:35 - 01:01:35] só manda newsletter
[01:01:35 - 01:01:37] mas ele quer fazer
[01:01:37 - 01:01:37] isso daqui
[01:01:37 - 01:01:38] ele quer mandar
[01:01:38 - 01:01:39] para partes específicas
[01:01:39 - 01:01:40] uma newsletter dele
[01:01:40 - 01:01:41] roda a semana inteira
[01:01:41 - 01:01:43] mas só partes específicas
[01:01:43 - 01:01:43] da base dele
[01:01:43 - 01:01:44] não manda para todo mundo
[01:01:44 - 01:01:45] num dia só
[01:01:45 - 01:01:46] por questões de entregabilidade
[01:01:46 - 01:01:47] entrega muito melhor
[01:01:47 - 01:01:48] tudo né
[01:01:48 - 01:01:48] assim
[01:01:48 - 01:01:49] você mandar aos pouquinhos
[01:01:49 - 01:01:50] não mandar de uma vez
[01:01:50 - 01:01:52] é por aqui que eu configuro
[01:01:52 - 01:01:53] para mandar aos pouquinhos
[01:01:53 - 01:01:53] né
[01:01:53 - 01:01:54] então é sempre bom
[01:01:54 - 01:01:54] gente
[01:01:54 - 01:01:55] a gente tem essa noção
[01:01:55 - 01:01:57] né
[01:01:57 - 01:01:58] de poder configurar
[01:01:58 - 01:01:59] o Maltic
[01:01:59 - 01:01:59] poder
[01:01:59 - 01:02:02] entender
[01:02:02 - 01:02:03] as possibilidades
[01:02:03 - 01:02:04] que o Maltic
[01:02:04 - 01:02:05] dá para a gente
[01:02:05 - 01:02:05] né
[01:02:05 - 01:02:06] para que vocês
[01:02:06 - 01:02:07] possam na hora
[01:02:07 - 01:02:08] de montar um contrato
[01:02:08 - 01:02:09] na hora de uma consultoria
[01:02:09 - 01:02:10] saber
[01:02:10 - 01:02:10] vir aqui
[01:02:10 - 01:02:11] e responder
[01:02:11 - 01:02:13] pessoal
[01:02:13 - 01:02:14] alguém tem alguma dúvida
[01:02:14 - 01:02:14] em relação
[01:02:14 - 01:02:15] aqui às crons
[01:02:15 - 01:02:16] aqui nesse artigo
[01:02:16 - 01:02:16] eu tenho
[01:02:16 - 01:02:17] todos as crons
[01:02:17 - 01:02:17] tá
[01:02:17 - 01:02:18] todos os comandos
[01:02:18 - 01:02:20] eu coloquei aqui
[01:02:20 - 01:02:20] várias opções
[01:02:20 - 01:02:21] né
[01:02:21 - 01:02:21] que as opções
[01:02:21 - 01:02:22] mais comuns
[01:02:22 - 01:02:23] mas aqui no vídeo
[01:02:23 - 01:02:24] eu mostrei muito mais
[01:02:24 - 01:02:24] para vocês né
[01:02:24 - 01:02:25] a parte de
[01:02:25 - 01:02:26] escalar
[01:02:26 - 01:02:27] a parte de thread
[01:02:27 - 01:02:27] né
[01:02:27 - 01:02:28] mas aqui nesse artigo
[01:02:28 - 01:02:30] tem tudo documentadinho
[01:02:30 - 01:02:31] então o que fica
[01:02:31 - 01:02:31] para vocês
[01:02:31 - 01:02:32] anotarem aí
[01:02:32 - 01:02:33] depois eu também
[01:02:33 - 01:02:33] põe na aula
[01:02:33 - 01:02:34] lá na descrição
[01:02:34 - 01:02:37] alguém instalou o Maltic
[01:02:37 - 01:02:37] para você
[01:02:37 - 01:02:38] pergunta
[01:02:38 - 01:02:39] aonde está o Maltic
[01:02:39 - 01:02:40] e
[01:02:40 - 01:02:41] qual que é o usuário
[01:02:41 - 01:02:43] dono dos arquivos
[01:02:43 - 01:02:44] porque senão
[01:02:44 - 01:02:45] você não vai conseguir
[01:02:45 - 01:02:45] rodar isso daqui
[01:02:45 - 01:02:47] sem quebrar o seu Maltic
[01:02:47 - 01:02:47] né
[01:02:47 - 01:02:49] o Tiago perguntou
[01:02:49 - 01:02:51] se tem que ter o SSH
[01:02:51 - 01:02:52] tem que ter o SSH
[01:02:52 - 01:02:52] Tiago
[01:02:52 - 01:02:52] pelo menos para poder
[01:02:52 - 01:02:54] conectar aqui né
[01:02:54 - 01:02:55] tem provedor que oferece
[01:02:55 - 01:02:56] tem provedor que não oferece
[01:02:56 - 01:02:57] tem que ver isso também
[01:02:57 - 01:02:57] né
[01:02:57 - 01:02:59] quem roda em VPS
[01:02:59 - 01:03:00] a maioria oferece
[01:03:00 - 01:03:01] acesso ao SSH
[01:03:01 - 01:03:02] então todos
[01:03:02 - 01:03:03] todos vai ter
[01:03:03 - 01:03:04] o DigitalOcean
[01:03:04 - 01:03:05] por exemplo
[01:03:05 - 01:03:06] o Linode
[01:03:06 - 01:03:07] eles tem lá
[01:03:07 - 01:03:08] no próprio painel
[01:03:08 - 01:03:09] deles um botãozinho
[01:03:09 - 01:03:09] que você aperta
[01:03:09 - 01:03:10] que você já entra
[01:03:10 - 01:03:10] no SSH
[01:03:10 - 01:03:12] então ajuda bastante
[01:03:12 - 01:03:13] quase igual ao meu aqui né
[01:03:13 - 01:03:15] é mais fácil
[01:03:15 - 01:03:15] para poder acessar
[01:03:15 - 01:03:16] pelo navegador aqui
[01:03:16 - 01:03:18] então assim
[01:03:18 - 01:03:18] é
[01:03:18 - 01:03:20] é importante tá gente
[01:03:20 - 01:03:21] saber que o Maltic
[01:03:21 - 01:03:22] tem essa opção aqui
[01:03:22 - 01:03:23] né
[01:03:23 - 01:03:24] é muito importante
[01:03:24 - 01:03:24] saber disso
[01:03:24 - 01:03:26] como eu disse para vocês
[01:03:26 - 01:03:27] eu fechei
[01:03:27 - 01:03:28] muito contrato
[01:03:28 - 01:03:28] porque eu
[01:03:28 - 01:03:30] eu fucei isso daqui
[01:03:30 - 01:03:30] né
[01:03:30 - 01:03:32] eu estudei isso daqui
[01:03:32 - 01:03:34] então é um item
[01:03:34 - 01:03:36] importante
[01:03:36 - 01:03:36] para que vocês
[01:03:36 - 01:03:37] tenham em mente
[01:03:37 - 01:03:38] não precisa saber fazer
[01:03:38 - 01:03:40] mas é muito importante
[01:03:40 - 01:03:41] que vocês conheçam
[01:03:41 - 01:03:42] bem a ferramenta
[01:03:42 - 01:03:43] nesse ponto
[01:03:43 - 01:03:44] de conhecer
[01:03:44 - 01:03:44] e descobrir
[01:03:44 - 01:03:45] que existem
[01:03:45 - 01:03:46] essas opções aqui
[01:03:46 - 01:03:47] para poder aplicar
[01:03:47 - 01:03:49] aí em projetos futuros
[01:03:49 - 01:03:50] ou no que você já tem
[01:03:50 - 01:03:50] né
[01:03:50 - 01:03:53] o Thiago perguntou
[01:03:53 - 01:03:54] sobre esse modelo
[01:03:54 - 01:03:54] de contrato
[01:03:54 - 01:03:55] de processos e serviços
[01:03:55 - 01:03:56] consultoria Maltic
[01:03:56 - 01:03:57] que você vai abordar
[01:03:57 - 01:03:57] o seu longo treinamento
[01:03:57 - 01:03:59] então Thiago
[01:03:59 - 01:03:59] eu quero ver para vocês
[01:03:59 - 01:04:01] depois me chama aqui
[01:04:01 - 01:04:02] no Telegram aqui
[01:04:02 - 01:04:03] porque a gente tem um
[01:04:03 - 01:04:06] o Rodrigo tem um ebookzinho
[01:04:06 - 01:04:06] que ele montou
[01:04:06 - 01:04:08] justamente de contrato
[01:04:08 - 01:04:09] me lembra aqui
[01:04:09 - 01:04:10] que eu sou muito esquecido
[01:04:10 - 01:04:10] me lembra aqui
[01:04:10 - 01:04:12] que eu vejo para você
[01:04:12 - 01:04:12] depois isso daí
[01:04:12 - 01:04:13] tá bom
[01:04:13 - 01:04:14] mas é legal
[01:04:14 - 01:04:14] tem isso daí também
[01:04:14 - 01:04:16] a gente pode abordar
[01:04:16 - 01:04:16] isso aí
[01:04:16 - 01:04:17] num conteúdo extra
[01:04:17 - 01:04:18] porque aqui no curso
[01:04:18 - 01:04:19] a gente vai ter
[01:04:19 - 01:04:19] bastante conteúdo extra
[01:04:19 - 01:04:21] que são horários
[01:04:21 - 01:04:22] fora desse de aula
[01:04:22 - 01:04:23] que a gente vai
[01:04:23 - 01:04:24] bater papo ali
[01:04:24 - 01:04:25] então a gente pode
[01:04:25 - 01:04:26] pegar um dia
[01:04:26 - 01:04:27] e falar disso daí
[01:04:27 - 01:04:28] pessoal
[01:04:28 - 01:04:29] alguma dúvida aqui
[01:04:29 - 01:04:29] dessa aula?
[01:04:30 - 01:04:30] desse conteúdo?
[01:04:33 - 01:04:34] todas as dúvidas?
[01:04:36 - 01:04:36] como eu disse
[01:04:36 - 01:04:38] não precisa saber fazer
[01:04:38 - 01:04:38] tá gente
[01:04:38 - 01:04:39] não é uma obrigação
[01:04:39 - 01:04:40] saber fazer
[01:04:40 - 01:04:41] mas é bom saber
[01:04:41 - 01:04:42] que o Maltic tem isso
[01:04:42 - 01:04:43] algum dia
[01:04:43 - 01:04:44] você vai precisar
[01:04:44 - 01:04:45] então é bom
[01:04:45 - 01:04:46] gravar isso daqui
[01:04:46 - 01:04:47] eu vou subir a aula
[01:04:47 - 01:04:47] hoje
[01:04:47 - 01:04:48] vocês
[01:04:48 - 01:04:49] arrumei lá
[01:04:49 - 01:04:49] o meu sistema
[01:04:49 - 01:04:50] para subir as aulas
[01:04:50 - 01:04:52] assiste de novo
[01:04:52 - 01:04:52] anota
[01:04:52 - 01:04:53] o que vocês tiverem
[01:04:53 - 01:04:54] de dúvida
[01:04:54 - 01:04:55] comenta lá também
[01:04:55 - 01:04:55] a gente tem um grupo
[01:04:55 - 01:04:56] no Telegram
[01:04:56 - 01:04:57] que é para comentar
[01:04:57 - 01:04:59] eu respondo por áudio
[01:04:59 - 01:05:00] eu respondo por texto
[01:05:00 - 01:05:00] a ideia é a gente
[01:05:00 - 01:05:01] usar bastante o canal
[01:05:01 - 01:05:02] ali para tirar
[01:05:02 - 01:05:03] as dúvidas mesmo
[01:05:03 - 01:05:05] reassiste a aula lá
[01:05:05 - 01:05:06] pausando
[01:05:06 - 01:05:07] avançando
[01:05:07 - 01:05:08] no vezes dois
[01:05:08 - 01:05:09] e aí a gente vai
[01:05:09 - 01:05:11] ajudando aí
[01:05:11 - 01:05:12] vocês a
[01:05:12 - 01:05:14] a despertar
[01:05:14 - 01:05:14] esse Maltic
[01:05:14 - 01:05:15] tá bom?
[01:05:17 - 01:05:23] o Thiago perguntou
[01:05:23 - 01:05:24] como que eu vou
[01:05:24 - 01:05:24] não saber
[01:05:24 - 01:05:25] é que assim
[01:05:25 - 01:05:26] essa parte
[01:05:26 - 01:05:27] que é uma parte técnica
[01:05:27 - 01:05:28] ela não tem a ver
[01:05:28 - 01:05:29] com o Maltic
[01:05:29 - 01:05:30] você tem que imaginar
[01:05:30 - 01:05:30] do servidor
[01:05:30 - 01:05:31] tem que fazer um curso
[01:05:31 - 01:05:32] de Linux
[01:05:32 - 01:05:33] um curso de manutenção
[01:05:33 - 01:05:34] é outro tipo
[01:05:34 - 01:05:35] de curso
[01:05:35 - 01:05:37] geralmente
[01:05:37 - 01:05:37] a gente
[01:05:37 - 01:05:39] tem custoria
[01:05:39 - 01:05:40] que eu não rodo nada
[01:05:40 - 01:05:40] para ninguém
[01:05:40 - 01:05:41] eu não faço nada
[01:05:41 - 01:05:42] eu só esclareço mesmo
[01:05:42 - 01:05:44] eu só dou o caminho
[01:05:44 - 01:05:44] entendeu?
[01:05:44 - 01:05:45] eu falo assim
[01:05:45 - 01:05:45] ó cara
[01:05:45 - 01:05:46] você tem que fazer isso daqui
[01:05:46 - 01:05:47] muita gente
[01:05:47 - 01:05:47] Thiago
[01:05:47 - 01:05:48] o Maltic é uma ferramenta
[01:05:48 - 01:05:49] que muita gente
[01:05:49 - 01:05:50] já tem uma pessoa
[01:05:50 - 01:05:51] que presta serviço
[01:05:51 - 01:05:52] para ele
[01:05:52 - 01:05:53] só que de novo
[01:05:53 - 01:05:54] o cara não foi curioso
[01:05:54 - 01:05:55] de saber isso daqui
[01:05:55 - 01:05:56] então ele fala com você
[01:05:56 - 01:05:57] você mostra para ele
[01:05:57 - 01:05:58] que tem isso daqui
[01:05:58 - 01:05:58] que é o que eu faço
[01:05:58 - 01:05:59] todo dia praticamente
[01:05:59 - 01:06:00] ó gente
[01:06:00 - 01:06:01] tem essa opção aqui
[01:06:01 - 01:06:02] passa na pessoa
[01:06:02 - 01:06:03] pra ele poder fazer
[01:06:03 - 01:06:04] isso, isso, isso
[01:06:04 - 01:06:05] e o cara vai lá
[01:06:05 - 01:06:06] e executa
[01:06:06 - 01:06:06] então por isso que eu falo
[01:06:06 - 01:06:07] não necessariamente
[01:06:07 - 01:06:08] precisa saber fazer
[01:06:08 - 01:06:08] né
[01:06:08 - 01:06:10] mas o consultor
[01:06:10 - 01:06:11] ele é um cara
[01:06:11 - 01:06:13] que ele abre as portas
[01:06:13 - 01:06:14] ele não necessariamente
[01:06:14 - 01:06:15] atravessa elas
[01:06:15 - 01:06:15] né
[01:06:15 - 01:06:17] mas ele mostra as opções
[01:06:17 - 01:06:17] que tem
[01:06:17 - 01:06:18] que é justamente
[01:06:18 - 01:06:19] o que o Maltic
[01:06:19 - 01:06:19] falta hoje
[01:06:19 - 01:06:21] mão de obra técnica
[01:06:21 - 01:06:21] Thiago
[01:06:21 - 01:06:22] você vai achar um monte
[01:06:22 - 01:06:22] para poder fazer
[01:06:22 - 01:06:23] para você isso daqui
[01:06:23 - 01:06:24] assim, desde freelancer
[01:06:24 - 01:06:25] até gente que já
[01:06:25 - 01:06:26] mexe com o Maltic
[01:06:26 - 01:06:28] o que está faltando
[01:06:28 - 01:06:28] hoje é o cara
[01:06:28 - 01:06:30] que é o arquiteto
[01:06:30 - 01:06:31] é o cara que pensa
[01:06:31 - 01:06:31] fala assim
[01:06:31 - 01:06:32] olha, para resolver
[01:06:32 - 01:06:33] o seu problema
[01:06:33 - 01:06:34] eu preciso fazer isso
[01:06:34 - 01:06:34] e isso, isso
[01:06:34 - 01:06:35] essa é a ideia do curso
[01:06:35 - 01:06:36] né
[01:06:36 - 01:06:37] a gente ter esse pensamento
[01:06:37 - 01:06:38] então hoje vocês sabem
[01:06:38 - 01:06:39] por exemplo
[01:06:39 - 01:06:39] que do Maltic grande
[01:06:39 - 01:06:41] eu tenho que dividir ele
[01:06:41 - 01:06:42] e eu tenho que não só
[01:06:42 - 01:06:43] dividir as máquinas
[01:06:43 - 01:06:44] mas eu também
[01:06:44 - 01:06:45] tenho que dividir as crons
[01:06:45 - 01:06:46] eu posso dividir a base
[01:06:46 - 01:06:47] no mesmo Maltic
[01:06:47 - 01:06:48] eu posso trabalhar
[01:06:48 - 01:06:48] com fatias
[01:06:48 - 01:06:50] diferentes dela né
[01:06:50 - 01:06:52] agora como desenvolver
[01:06:52 - 01:06:52] isso aí
[01:06:52 - 01:06:52] cara
[01:06:52 - 01:06:53] tem que ser um cara
[01:06:53 - 01:06:54] que mexe com TI
[01:06:54 - 01:06:56] não é o foco do curso
[01:06:56 - 01:06:57] mexer com TI
[01:06:57 - 01:06:58] mas assim
[01:06:58 - 01:06:59] é importante saber
[01:06:59 - 01:07:01] que vai ser possível
[01:07:01 - 01:07:01] fazer isso daí
[01:07:01 - 01:07:02] às vezes no seu contrato
[01:07:02 - 01:07:04] você põe no seu cliente
[01:07:04 - 01:07:04] lá
[01:07:04 - 01:07:04] fala ao cliente
[01:07:04 - 01:07:06] o meu preço é X
[01:07:06 - 01:07:07] e o rapaz aqui
[01:07:07 - 01:07:07] que vai executar
[01:07:07 - 01:07:08] o serviço é Y
[01:07:08 - 01:07:10] geralmente você monta
[01:07:10 - 01:07:10] esse tipo de contrato
[01:07:10 - 01:07:11] é difícil uma pessoa
[01:07:11 - 01:07:12] que saiba fazer tudo
[01:07:12 - 01:07:14] que mexe com tudo
[01:07:14 - 01:07:15] a não ser que você
[01:07:15 - 01:07:16] realmente
[01:07:16 - 01:07:17] assim
[01:07:17 - 01:07:18] se aprofunde mesmo
[01:07:18 - 01:07:19] na área
[01:07:19 - 01:07:20] mas são áreas diferentes
[01:07:20 - 01:07:21] hoje em dia
[01:07:21 - 01:07:22] a gente é muito focado
[01:07:22 - 01:07:24] em áreas específicas
[01:07:24 - 01:07:26] vai no dentista
[01:07:26 - 01:07:26] por exemplo
[01:07:26 - 01:07:26] tem um dentista
[01:07:26 - 01:07:27] que mexe com uma parte
[01:07:27 - 01:07:28] tem um que põe o aparelho
[01:07:28 - 01:07:29] tem um que faz a outra coisa
[01:07:29 - 01:07:30] é difícil
[01:07:30 - 01:07:30] tem um dentista
[01:07:30 - 01:07:31] que faz tudo
[01:07:31 - 01:07:32] então assim
[01:07:32 - 01:07:33] é muito comum
[01:07:33 - 01:07:34] nessa área
[01:07:34 - 01:07:34] você fazer isso daí
[01:07:34 - 01:07:35] você vai ter que ter
[01:07:35 - 01:07:36] o pessoal aí
[01:07:36 - 01:07:37] que ajuda você
[01:07:37 - 01:07:38] eu por exemplo
[01:07:38 - 01:07:38] Tiago
[01:07:38 - 01:07:39] eu não executo
[01:07:39 - 01:07:40] campanha pra ninguém
[01:07:40 - 01:07:42] eu treino a pessoa
[01:07:42 - 01:07:42] eu arrumo
[01:07:42 - 01:07:43] o malte do cara
[01:07:43 - 01:07:44] eu faço consultoria
[01:07:44 - 01:07:45] com o cara
[01:07:45 - 01:07:46] mas na hora de ir lá
[01:07:46 - 01:07:47] e montar a campanha
[01:07:47 - 01:07:48] eu não faço
[01:07:48 - 01:07:49] a gente sempre tem um parceiro
[01:07:49 - 01:07:50] aqui que faz pra gente
[01:07:50 - 01:07:51] tem a Débora
[01:07:51 - 01:07:52] eu acho que ela não está mais aqui
[01:07:52 - 01:07:53] a Débora é jornalista
[01:07:53 - 01:07:55] é a Débora que monta a COP
[01:07:55 - 01:07:57] eu não vou montar a COP
[01:07:57 - 01:07:58] eu monto as minhas
[01:07:58 - 01:08:00] mas eu não vendo esse serviço
[01:08:00 - 01:08:01] então no orçamento
[01:08:01 - 01:08:02] eu vou lá e falo assim
[01:08:02 - 01:08:02] pessoal
[01:08:02 - 01:08:04] o valor é isso aqui
[01:08:04 - 01:08:05] isso aqui em instalação
[01:08:05 - 01:08:06] é a PowerChic
[01:08:06 - 01:08:08] isso aqui é a montagem
[01:08:08 - 01:08:08] de campanha
[01:08:08 - 01:08:09] é a Rose
[01:08:09 - 01:08:10] a Rose é especialista
[01:08:10 - 01:08:11] em montar a campanha
[01:08:11 - 01:08:12] mas a COP
[01:08:12 - 01:08:13] é a Débora que faz
[01:08:13 - 01:08:14] então assim
[01:08:14 - 01:08:15] é um trabalho de
[01:08:15 - 01:08:16] é difícil ter uma pessoa
[01:08:16 - 01:08:17] que vai fazer tudo
[01:08:17 - 01:08:18] é muito difícil
[01:08:18 - 01:08:19] acontecer isso daí
[01:08:19 - 01:08:20] mas é
[01:08:20 - 01:08:23] é interessante
[01:08:23 - 01:08:24] ter essa noção
[01:08:24 - 01:08:25] essa que é a ideia
[01:08:25 - 01:08:26] do consultor
[01:08:26 - 01:08:27] é você ser o cara
[01:08:27 - 01:08:28] que liga os pontos
[01:08:28 - 01:08:29] você saber que existem
[01:08:29 - 01:08:30] os pontos
[01:08:30 - 01:08:31] que é o que eu estou mostrando aqui
[01:08:31 - 01:08:33] e entender que
[01:08:33 - 01:08:34] eu preciso de um cara técnico
[01:08:34 - 01:08:35] para fazer esse trabalho aqui
[01:08:35 - 01:08:35] isso aqui
[01:08:35 - 01:08:36] o cara faz de uma hora
[01:08:36 - 01:08:37] para você
[01:08:37 - 01:08:38] agora a COP
[01:08:38 - 01:08:39] já é mais demorada
[01:08:39 - 01:08:40] a campanha lá
[01:08:40 - 01:08:40] que a Rose
[01:08:40 - 01:08:42] vai pensar em toda a campanha
[01:08:42 - 01:08:43] já é um outro cara
[01:08:43 - 01:08:44] com uma outra expertise
[01:08:44 - 01:08:46] então assim
[01:08:46 - 01:08:46] o Mautic
[01:08:46 - 01:08:47] ele é um sistema
[01:08:47 - 01:08:48] que vai trazer
[01:08:48 - 01:08:49] muita gente
[01:08:49 - 01:08:50] de áreas diferentes
[01:08:50 - 01:08:51] de conhecimentos
[01:08:51 - 01:08:52] diferentes
[01:08:52 - 01:08:53] e trabalhar junto
[01:08:53 - 01:08:54] você vai fazer parte
[01:08:54 - 01:08:56] ali do trabalho
[01:08:56 - 01:08:56] no meu caso
[01:08:56 - 01:08:57] chega assim
[01:08:57 - 01:08:58] eu tenho Mautic
[01:08:58 - 01:08:58] que eu não falo
[01:08:58 - 01:08:59] nunca vi
[01:08:59 - 01:09:00] eu tenho que falar
[01:09:00 - 01:09:01] eu mando e-mail
[01:09:01 - 01:09:01] para o cara
[01:09:01 - 01:09:01] e falo assim
[01:09:01 - 01:09:02] você tem que rodar
[01:09:02 - 01:09:02] esse comando aqui
[01:09:02 - 01:09:03] mas eu não sei
[01:09:03 - 01:09:04] nem que passo
[01:09:04 - 01:09:04] que está
[01:09:04 - 01:09:06] porque eu falei
[01:09:06 - 01:09:07] são camadas
[01:09:07 - 01:09:07] de trabalho
[01:09:07 - 01:09:10] camadas de serviço
[01:09:10 - 01:09:10] entendeu
[01:09:10 - 01:09:12] e você percebe
[01:09:12 - 01:09:12] que as empresas
[01:09:12 - 01:09:13] são cada vez mais assim
[01:09:13 - 01:09:14] você tem a menina lá
[01:09:14 - 01:09:15] que faz a COP
[01:09:15 - 01:09:16] a menina que aprova a COP
[01:09:16 - 01:09:17] tem um cara
[01:09:17 - 01:09:18] que pega as imagens
[01:09:18 - 01:09:19] do banco de imagem
[01:09:19 - 01:09:20] tem uma outra
[01:09:20 - 01:09:22] que é a que montou
[01:09:22 - 01:09:22] a campanha
[01:09:22 - 01:09:23] abriu o Mautic
[01:09:23 - 01:09:24] e montou a campanha
[01:09:24 - 01:09:25] tem eu
[01:09:25 - 01:09:26] que vou saber
[01:09:26 - 01:09:27] resolver um problema
[01:09:27 - 01:09:28] lá quando der um problema
[01:09:28 - 01:09:29] é uma galera
[01:09:29 - 01:09:29] que mexe
[01:09:29 - 01:09:31] hoje em dia
[01:09:31 - 01:09:33] olha lá
[01:09:33 - 01:09:34] o custódio
[01:09:34 - 01:09:34] falou que o meu montador
[01:09:34 - 01:09:35] de campanha
[01:09:35 - 01:09:36] me chama
[01:09:36 - 01:09:36] é esse mesmo
[01:09:36 - 01:09:37] a ideia do curso
[01:09:37 - 01:09:38] que eu falei para vocês
[01:09:38 - 01:09:39] aqui na PowerT
[01:09:39 - 01:09:40] que o Tiago
[01:09:40 - 01:09:40] a gente tem uma
[01:09:40 - 01:09:43] uma carência
[01:09:43 - 01:09:43] muito grande
[01:09:43 - 01:09:45] de saber quem indicar
[01:09:45 - 01:09:46] vira e mexe
[01:09:46 - 01:09:48] eu não faço trabalho
[01:09:48 - 01:09:48] Tiago
[01:09:48 - 01:09:49] porque eu quero
[01:09:49 - 01:09:50] estar livre disso
[01:09:50 - 01:09:51] eu não quero
[01:09:51 - 01:09:53] eu não faço
[01:09:53 - 01:09:54] anúncio
[01:09:54 - 01:09:55] eu não dou link
[01:09:55 - 01:09:56] de cupom
[01:09:56 - 01:09:56] de nada
[01:09:56 - 01:09:57] assim de
[01:09:57 - 01:09:58] ah eu vou indicar
[01:09:58 - 01:09:59] o Digital Ocean
[01:09:59 - 01:10:00] para a Rose
[01:10:00 - 01:10:01] mas Rose
[01:10:01 - 01:10:02] usa meu cupom aqui
[01:10:02 - 01:10:03] para você poder
[01:10:03 - 01:10:04] eu não faço isso também
[01:10:04 - 01:10:04] entendeu
[01:10:04 - 01:10:06] a gente evita várias coisas
[01:10:06 - 01:10:07] porque eu não quero
[01:10:07 - 01:10:08] que a pessoa ache
[01:10:08 - 01:10:08] que eu estou querendo
[01:10:08 - 01:10:09] convencer ela
[01:10:09 - 01:10:09] e eu estou ganhando
[01:10:09 - 01:10:10] alguma coisa com isso
[01:10:10 - 01:10:11] entendeu
[01:10:11 - 01:10:12] então assim
[01:10:12 - 01:10:13] a gente não faz
[01:10:13 - 01:10:13] campanha
[01:10:13 - 01:10:14] por isso
[01:10:14 - 01:10:14] porque eu tenho
[01:10:14 - 01:10:15] um montão
[01:10:15 - 01:10:16] de agência
[01:10:16 - 01:10:16] que trabalha comigo
[01:10:16 - 01:10:17] eu não quero
[01:10:17 - 01:10:17] fazer o trabalho
[01:10:17 - 01:10:18] de agência
[01:10:18 - 01:10:19] senão eu vira
[01:10:19 - 01:10:19] um concorrente
[01:10:19 - 01:10:20] para eles
[01:10:20 - 01:10:22] eu não faço
[01:10:22 - 01:10:23] copy de e-mail
[01:10:23 - 01:10:23] primeiro que eu não
[01:10:23 - 01:10:24] tenho treinamento
[01:10:24 - 01:10:24] para isso
[01:10:24 - 01:10:25] segundo
[01:10:25 - 01:10:26] porque eu tenho
[01:10:26 - 01:10:26] um montão
[01:10:26 - 01:10:26] de gente
[01:10:26 - 01:10:27] que trabalha
[01:10:27 - 01:10:27] comigo
[01:10:27 - 01:10:28] que faz copy
[01:10:28 - 01:10:28] também
[01:10:28 - 01:10:29] e eu não quero
[01:10:29 - 01:10:30] que eles enxerguem
[01:10:30 - 01:10:31] eu como uma ameaça
[01:10:31 - 01:10:31] entendeu
[01:10:31 - 01:10:33] então acaba
[01:10:33 - 01:10:33] que hoje
[01:10:33 - 01:10:33] Tiago
[01:10:33 - 01:10:34] hoje em dia
[01:10:34 - 01:10:35] quando você pensa
[01:10:35 - 01:10:35] no marketing
[01:10:35 - 01:10:37] são várias pessoas
[01:10:37 - 01:10:38] trabalhando
[01:10:38 - 01:10:39] acabou aquela história
[01:10:39 - 01:10:41] de ter o Highlander
[01:10:41 - 01:10:42] o cara que vai
[01:10:42 - 01:10:42] como é que chama
[01:10:42 - 01:10:43] o
[01:10:43 - 01:10:47] aquele cara
[01:10:47 - 01:10:47] que mexe com tudo
[01:10:47 - 01:10:48] acabou
[01:10:48 - 01:10:49] de ter isso
[01:10:49 - 01:10:50] o MacGyver
[01:10:50 - 01:10:50] da campanha
[01:10:50 - 01:10:51] que é o cara
[01:10:51 - 01:10:52] que vai configurar
[01:10:52 - 01:10:52] o servidor
[01:10:52 - 01:10:53] vai montar a campanha
[01:10:53 - 01:10:53] escrever a copy
[01:10:53 - 01:10:54] mandar o e-mail
[01:10:54 - 01:10:55] agendar o e-mail
[01:10:55 - 01:10:56] fazer a landing page
[01:10:56 - 01:10:57] assim
[01:10:57 - 01:10:58] você tem que ter
[01:10:58 - 01:10:59] uma noção
[01:10:59 - 01:10:59] de como faz
[01:10:59 - 01:11:00] isso daí
[01:11:00 - 01:11:01] você pode até fazer
[01:11:01 - 01:11:02] você vai poder fazer
[01:11:02 - 01:11:03] mas geralmente
[01:11:03 - 01:11:04] você vai ter
[01:11:04 - 01:11:05] terceirizar isso daí
[01:11:05 - 01:11:06] você tem que ter
[01:11:06 - 01:11:07] um senso crítico
[01:11:07 - 01:11:08] de saber se o serviço
[01:11:08 - 01:11:08] foi bem feito
[01:11:08 - 01:11:09] pelo outro
[01:11:09 - 01:11:11] e você ir lá
[01:11:11 - 01:11:11] e também
[01:11:11 - 01:11:12] mexer um pouquinho
[01:11:12 - 01:11:13] essa cadeia do curso
[01:11:13 - 01:11:14] é vocês entenderem
[01:11:14 - 01:11:15] essas ferramentas
[01:11:15 - 01:11:17] você saber
[01:11:17 - 01:11:17] disso daí
[01:11:17 - 01:11:17] entendeu
[01:11:17 - 01:11:19] então assim
[01:11:19 - 01:11:19] é muito comum
[01:11:19 - 01:11:21] acontecer esse cenário
[01:11:21 - 01:11:22] hoje em dia
[01:11:22 - 01:11:22] é muito comum
[01:11:22 - 01:11:24] campanha que dá certo
[01:11:24 - 01:11:25] eu tenho que
[01:11:25 - 01:11:26] a gente tem o Vinicius
[01:11:26 - 01:11:27] Vinicius não tá aqui hoje
[01:11:27 - 01:11:28] o Vinicius por exemplo
[01:11:28 - 01:11:30] ele é um caso
[01:11:30 - 01:11:31] é um caso
[01:11:31 - 01:11:31] de um cara
[01:11:31 - 01:11:32] que ele vai estudando
[01:11:32 - 01:11:34] ele mexe com campanha
[01:11:34 - 01:11:35] ele mexe com copy
[01:11:35 - 01:11:37] ele também mostrou
[01:11:37 - 01:11:38] um cara que trabalha
[01:11:38 - 01:11:39] com copy pra ele
[01:11:39 - 01:11:40] um cara que só escreve
[01:11:40 - 01:11:41] os textos pra ele
[01:11:41 - 01:11:42] e ele também mexe
[01:11:42 - 01:11:43] com instalação
[01:11:43 - 01:11:43] então assim
[01:11:43 - 01:11:44] ele já avançou
[01:11:44 - 01:11:45] tem
[01:11:45 - 01:11:46] mas assim
[01:11:46 - 01:11:47] você vai ter que aprender
[01:11:47 - 01:11:47] diversas áreas
[01:11:47 - 01:11:48] entendeu
[01:11:48 - 01:11:54] seria possível criar
[01:11:54 - 01:11:55] um painel
[01:11:55 - 01:11:56] uma função
[01:11:56 - 01:11:57] dessa distância
[01:11:57 - 01:11:59] dá sim
[01:11:59 - 01:12:01] o Roger
[01:12:01 - 01:12:02] né
[01:12:02 - 01:12:03] Roger
[01:12:03 - 01:12:03] o Roger
[01:12:03 - 01:12:04] dá sim
[01:12:04 - 01:12:04] por exemplo
[01:12:04 - 01:12:05] no N20
[01:12:05 - 01:12:06] ele tem a opção
[01:12:06 - 01:12:07] de SSH
[01:12:07 - 01:12:08] então pelo N20
[01:12:08 - 01:12:09] você consegue
[01:12:09 - 01:12:10] startar uma cron
[01:12:10 - 01:12:11] do Maltic
[01:12:11 - 01:12:11] e você
[01:12:11 - 01:12:12] ao invés de usar
[01:12:12 - 01:12:13] uma cron
[01:12:13 - 01:12:14] do servidor do Maltic
[01:12:14 - 01:12:15] você usa cron
[01:12:15 - 01:12:16] do N20
[01:12:16 - 01:12:16] pra poder rodar
[01:12:16 - 01:12:17] isso daí
[01:12:17 - 01:12:18] é perfeitamente possível
[01:12:18 - 01:12:18] rodar assim
[01:12:18 - 01:12:20] inclusive tem instalações
[01:12:20 - 01:12:21] aqui de clientes
[01:12:21 - 01:12:21] que rodam assim
[01:12:21 - 01:12:23] ele prefere rodar lá
[01:12:23 - 01:12:25] então assim
[01:12:25 - 01:12:27] tem bastante coisa
[01:12:27 - 01:12:27] gente
[01:12:27 - 01:12:28] bastante área
[01:12:28 - 01:12:28] pra gente poder
[01:12:28 - 01:12:31] trabalhar ali
[01:12:31 - 01:12:31] né
[01:12:31 - 01:12:36] então Tiago
[01:12:36 - 01:12:37] o modelo do Eugência
[01:12:37 - 01:12:38] esse funciona
[01:12:38 - 01:12:39] só que assim
[01:12:39 - 01:12:41] parte de TI
[01:12:41 - 01:12:41] cara
[01:12:41 - 01:12:42] não tem como
[01:12:42 - 01:12:42] o cara
[01:12:42 - 01:12:43] assim
[01:12:43 - 01:12:44] parte de TI
[01:12:44 - 01:12:45] geralmente terceiriza
[01:12:45 - 01:12:46] você consegue trabalhar
[01:12:46 - 01:12:47] no Eugência
[01:12:47 - 01:12:48] quando você monta a campanha
[01:12:48 - 01:12:49] faz a copy
[01:12:49 - 01:12:50] faz a landing page
[01:12:50 - 01:12:50] nessa parte
[01:12:50 - 01:12:52] mais do marketing mesmo
[01:12:52 - 01:12:52] né
[01:12:52 - 01:12:53] agora assim
[01:12:53 - 01:12:55] o cara aderir
[01:12:55 - 01:12:55] a parte técnica
[01:12:55 - 01:12:56] de TI
[01:12:56 - 01:12:58] é muita coisa
[01:12:58 - 01:12:58] pra ele poder mexer
[01:12:58 - 01:12:59] entendeu não
[01:12:59 - 01:12:59] porque daí sim
[01:12:59 - 01:13:00] são duas áreas
[01:13:00 - 01:13:01] totalmente diferentes
[01:13:01 - 01:13:02] elas tem
[01:13:02 - 01:13:03] uma união
[01:13:03 - 01:13:04] mas são áreas
[01:13:04 - 01:13:04] diferentes
[01:13:04 - 01:13:05] então assim
[01:13:05 - 01:13:05] cara
[01:13:05 - 01:13:06] é difícil
[01:13:06 - 01:13:06] você falar
[01:13:06 - 01:13:07] cara
[01:13:07 - 01:13:07] você manja de Docker
[01:13:07 - 01:13:08] manja de Linux
[01:13:08 - 01:13:09] manja de copy
[01:13:09 - 01:13:11] e manja de marketing
[01:13:11 - 01:13:12] é muita coisa
[01:13:12 - 01:13:12] pra manjar
[01:13:12 - 01:13:13] entendeu não
[01:13:13 - 01:13:15] ele conhece
[01:13:15 - 01:13:16] mas assim
[01:13:16 - 01:13:17] tem hora
[01:13:17 - 01:13:18] que você tem que saber
[01:13:18 - 01:13:18] mesmo fazer
[01:13:18 - 01:13:19] né
[01:13:19 - 01:13:19] assim
[01:13:19 - 01:13:20] você tem que ir a fundo
[01:13:20 - 01:13:21] mesmo na
[01:13:21 - 01:13:22] na na
[01:13:22 - 01:13:23] ali na
[01:13:23 - 01:13:24] na sua expertise
[01:13:24 - 01:13:24] né
[01:13:24 - 01:13:25] e geralmente
[01:13:25 - 01:13:25] e hoje
[01:13:25 - 01:13:27] como tem muita mão de obra
[01:13:27 - 01:13:27] cara
[01:13:27 - 01:13:28] você terceiriza
[01:13:28 - 01:13:29] você arruma um parceiro
[01:13:29 - 01:13:29] esse cara aqui
[01:13:29 - 01:13:30] é o cara que mexe pra mim
[01:13:30 - 01:13:32] com a parte de TI
[01:13:32 - 01:13:33] e cara
[01:13:33 - 01:13:34] você se preocupa
[01:13:34 - 01:13:34] com uma coisa só
[01:13:34 - 01:13:35] porque senão
[01:13:35 - 01:13:36] quem faz tudo
[01:13:36 - 01:13:37] não faz nada
[01:13:37 - 01:13:38] né
[01:13:38 - 01:13:39] então assim
[01:13:39 - 01:13:40] como são áreas
[01:13:40 - 01:13:41] áreas que são
[01:13:41 - 01:13:42] totalmente ligadas
[01:13:42 - 01:13:43] você consegue gerenciar
[01:13:43 - 01:13:44] mas elas
[01:13:44 - 01:13:45] vamos pôr a minha parte
[01:13:45 - 01:13:46] a minha parte de TI
[01:13:46 - 01:13:47] e eu cara
[01:13:47 - 01:13:48] eu não
[01:13:48 - 01:13:48] eu me atrapalho
[01:13:48 - 01:13:50] todo pra fazer marketing
[01:13:50 - 01:13:50] todo
[01:13:50 - 01:13:50] todo
[01:13:50 - 01:13:50] todo
[01:13:50 - 01:13:52] porque o meu foco
[01:13:52 - 01:13:53] é outro
[01:13:53 - 01:13:53] entendeu não
[01:13:53 - 01:13:54] eu sei fazer
[01:13:54 - 01:13:55] eu sei fazer
[01:13:55 - 01:13:56] mas eu não me atrevo
[01:13:56 - 01:13:56] entendeu
[01:13:56 - 01:13:57] assim
[01:13:57 - 01:13:57] não
[01:13:57 - 01:13:58] não pego
[01:13:58 - 01:13:59] porque a chance
[01:13:59 - 01:13:59] de eu me enroscar
[01:13:59 - 01:14:00] ali é enorme
[01:14:00 - 01:14:02] eu sou de outra área
[01:14:02 - 01:14:02] entendeu
[01:14:02 - 01:14:03] então eu tento
[01:14:03 - 01:14:04] não
[01:14:04 - 01:14:06] não misturar muito
[01:14:06 - 01:14:06] né
[01:14:06 - 01:14:12] é
[01:14:12 - 01:14:13] não dá tempo
[01:14:13 - 01:14:14] de ter tudo
[01:14:14 - 01:14:14] numa pessoa só
[01:14:14 - 01:14:15] é muita
[01:14:15 - 01:14:16] porque imagina
[01:14:16 - 01:14:16] um cenário
[01:14:16 - 01:14:16] Thiago
[01:14:16 - 01:14:17] você tá com o Maltic
[01:14:17 - 01:14:18] parado
[01:14:18 - 01:14:18] e tem que lançar
[01:14:18 - 01:14:19] uma campanha
[01:14:19 - 01:14:20] o que você faz
[01:14:20 - 01:14:21] você faz a campanha
[01:14:21 - 01:14:22] ou você mexe com o Maltic
[01:14:22 - 01:14:23] entendeu
[01:14:23 - 01:14:23] então assim
[01:14:23 - 01:14:25] às vezes
[01:14:25 - 01:14:26] você tem que
[01:14:26 - 01:14:26] assim
[01:14:26 - 01:14:27] uma checklist
[01:14:27 - 01:14:28] uma campanha
[01:14:28 - 01:14:29] ah eu vou
[01:14:29 - 01:14:30] mandar um broadcast
[01:14:30 - 01:14:31] eu tenho
[01:14:31 - 01:14:32] tem gente aqui
[01:14:32 - 01:14:33] que fala pra você
[01:14:33 - 01:14:34] tudo é questão de contrato
[01:14:34 - 01:14:34] né
[01:14:34 - 01:14:36] é o seu público
[01:14:36 - 01:14:37] você tem que pegar
[01:14:37 - 01:14:37] um público
[01:14:37 - 01:14:38] que vai te pagar
[01:14:38 - 01:14:39] né
[01:14:39 - 01:14:40] e também a questão
[01:14:40 - 01:14:41] do que você oferece
[01:14:41 - 01:14:41] pra ele
[01:14:41 - 01:14:43] antes de mandar um e-mail
[01:14:43 - 01:14:45] passa no meio tester
[01:14:45 - 01:14:46] verifica o DNS
[01:14:46 - 01:14:47] verifica o servidor
[01:14:47 - 01:14:49] eu tenho agências aqui
[01:14:49 - 01:14:49] e urgência
[01:14:49 - 01:14:50] como você diz
[01:14:50 - 01:14:50] eu sou um cara
[01:14:50 - 01:14:51] que trabalha sozinho
[01:14:51 - 01:14:53] que ele monta
[01:14:53 - 01:14:54] uma checklist enorme
[01:14:54 - 01:14:54] do cara
[01:14:54 - 01:14:55] mas a parte técnica
[01:14:55 - 01:14:56] ele não mexe
[01:14:56 - 01:14:57] se der um problema
[01:14:57 - 01:14:57] ele é o cara
[01:14:57 - 01:14:58] que vai achar alguém
[01:14:58 - 01:14:59] que vai arrumar
[01:14:59 - 01:14:59] pra ele
[01:14:59 - 01:14:59] mas assim
[01:14:59 - 01:15:01] o foco do cara
[01:15:01 - 01:15:01] é outro
[01:15:01 - 01:15:02] o foco do cara
[01:15:02 - 01:15:03] é o marketing
[01:15:03 - 01:15:04] a parte operacional
[01:15:04 - 01:15:05] mesmo
[01:15:05 - 01:15:06] ele terceiriza
[01:15:06 - 01:15:07] porque senão
[01:15:07 - 01:15:07] ele não escala
[01:15:07 - 01:15:08] né
[01:15:08 - 01:15:09] você consegue
[01:15:09 - 01:15:10] atender
[01:15:10 - 01:15:11] três pessoas por dia
[01:15:11 - 01:15:11] você não escala
[01:15:11 - 01:15:12] como é que vai ter
[01:15:12 - 01:15:13] trinta clientes
[01:15:13 - 01:15:13] entendeu
[01:15:13 - 01:15:14] vai ter trinta clientes
[01:15:14 - 01:15:16] você começar a delegar
[01:15:16 - 01:15:16] né
[01:15:16 - 01:15:17] e delegando
[01:15:17 - 01:15:17] você consegue
[01:15:17 - 01:15:19] ganhar
[01:15:19 - 01:15:19] ganhar atração
[01:15:19 - 01:15:21] escalar né
[01:15:23 - 01:15:26] é aí sim
[01:15:26 - 01:15:27] aí já é uma coisa
[01:15:27 - 01:15:28] de mercado
[01:15:28 - 01:15:28] né
[01:15:28 - 01:15:28] Tiago
[01:15:28 - 01:15:30] por exemplo
[01:15:30 - 01:15:32] como é que eu vou
[01:15:32 - 01:15:33] te explicar
[01:15:33 - 01:15:33] assim
[01:15:33 - 01:15:35] tem gente
[01:15:35 - 01:15:36] que enxerga valor
[01:15:36 - 01:15:36] vamos supor
[01:15:36 - 01:15:37] o cara que está
[01:15:37 - 01:15:38] ganhando dinheiro
[01:15:38 - 01:15:41] com o Maltzki
[01:15:41 - 01:15:42] ou seja assim
[01:15:42 - 01:15:43] as campanhas dele
[01:15:43 - 01:15:44] já vendem
[01:15:44 - 01:15:45] os produtos dele
[01:15:45 - 01:15:46] ele já está
[01:15:46 - 01:15:48] com os e-mails
[01:15:48 - 01:15:48] montados
[01:15:48 - 01:15:49] por exemplo
[01:15:49 - 01:15:50] esse cara
[01:15:50 - 01:15:50] tem uma visão
[01:15:50 - 01:15:51] quando você chega
[01:15:51 - 01:15:52] nesse cara
[01:15:52 - 01:15:52] e fala assim
[01:15:52 - 01:15:52] amigo
[01:15:52 - 01:15:54] vamos melhorar
[01:15:54 - 01:15:55] ele entende
[01:15:55 - 01:15:56] que melhorar
[01:15:56 - 01:15:56] é mais vendas
[01:15:56 - 01:15:57] ele já vende
[01:15:57 - 01:15:59] a cabeça do cara
[01:15:59 - 01:15:59] entende
[01:15:59 - 01:16:00] que aquilo ali
[01:16:00 - 01:16:01] é um negócio
[01:16:01 - 01:16:03] não é um gasto
[01:16:03 - 01:16:05] é um investimento
[01:16:05 - 01:16:06] agora eu vou dizer
[01:16:06 - 01:16:07] isso pra você
[01:16:07 - 01:16:08] o cara está começando
[01:16:08 - 01:16:09] está lá no comecinho mesmo
[01:16:09 - 01:16:10] qualquer coisa
[01:16:10 - 01:16:11] que você põe na frente dele
[01:16:11 - 01:16:12] ele enxerga
[01:16:12 - 01:16:12] nossa cara
[01:16:12 - 01:16:12] vou ter que pagar
[01:16:12 - 01:16:13] 10 dólares
[01:16:13 - 01:16:14] que eu falei
[01:16:14 - 01:16:15] na aula de ontem
[01:16:15 - 01:16:16] como que eu vou
[01:16:16 - 01:16:16] como assim cara
[01:16:16 - 01:16:18] vou rodar 50 dólares
[01:16:18 - 01:16:18] você fala assim
[01:16:18 - 01:16:19] não cara
[01:16:19 - 01:16:19] mas você está
[01:16:19 - 01:16:20] economizando pra caramba
[01:16:20 - 01:16:21] então assim
[01:16:21 - 01:16:22] depende muito
[01:16:22 - 01:16:24] do público
[01:16:24 - 01:16:25] quando você pega
[01:16:25 - 01:16:26] um cara
[01:16:26 - 01:16:27] que ele realmente
[01:16:27 - 01:16:28] precisa daquilo
[01:16:28 - 01:16:29] ele enxerga o custo
[01:16:29 - 01:16:29] vamos supor
[01:16:29 - 01:16:30] pagar você
[01:16:30 - 01:16:31] se ele vê
[01:16:31 - 01:16:32] que você consegue
[01:16:32 - 01:16:33] resolver os problemas dele
[01:16:33 - 01:16:35] ele enxerga
[01:16:35 - 01:16:35] o preço
[01:16:35 - 01:16:36] que você cobrou
[01:16:36 - 01:16:37] diferente
[01:16:37 - 01:16:38] então assim
[01:16:38 - 01:16:39] é tudo questão
[01:16:39 - 01:16:39] de saber
[01:16:39 - 01:16:41] de sentir
[01:16:41 - 01:16:41] o cliente ali
[01:16:41 - 01:16:42] não tem fórmula
[01:16:42 - 01:16:43] não tem livro
[01:16:43 - 01:16:44] que você vai ler
[01:16:44 - 01:16:45] é uma questão sua
[01:16:45 - 01:16:45] pessoal
[01:16:45 - 01:16:45] entendeu
[01:16:45 - 01:16:47] mas assim
[01:16:47 - 01:16:47] você vai ver
[01:16:47 - 01:16:48] que tem gente
[01:16:48 - 01:16:49] que você vai fazer
[01:16:49 - 01:16:49] muito
[01:16:49 - 01:16:50] e não dá valor
[01:16:50 - 01:16:52] e tem gente
[01:16:52 - 01:16:52] que você vai resolver
[01:16:52 - 01:16:53] o problema do cara
[01:16:53 - 01:16:54] o cara vira seu fã
[01:16:54 - 01:16:54] entendeu
[01:16:54 - 01:16:55] então assim
[01:16:55 - 01:16:56] ali é a hora
[01:16:56 - 01:16:56] de você
[01:16:56 - 01:16:58] começar a perceber
[01:16:58 - 01:16:59] o tipo
[01:16:59 - 01:16:59] da pessoa
[01:16:59 - 01:17:00] vamos supor
[01:17:00 - 01:17:00] nossa
[01:17:00 - 01:17:01] o Luiz aqui
[01:17:01 - 01:17:02] eu vou
[01:17:02 - 01:17:04] fazer a campanha dele
[01:17:04 - 01:17:05] eu vou terceirizar
[01:17:05 - 01:17:06] toda a parte de infra
[01:17:06 - 01:17:08] e o Luiz está satisfeito
[01:17:08 - 01:17:09] esse é o cara
[01:17:09 - 01:17:10] ideal para você
[01:17:10 - 01:17:11] agora aquele cara
[01:17:11 - 01:17:11] que quer que você
[01:17:11 - 01:17:12] resolva
[01:17:12 - 01:17:13] domingo à noite
[01:17:13 - 01:17:13] uma questão
[01:17:13 - 01:17:14] de SSH
[01:17:14 - 01:17:16] esse cara
[01:17:16 - 01:17:16] é problema
[01:17:16 - 01:17:17] porque assim
[01:17:17 - 01:17:18] às vezes você não tem gente
[01:17:18 - 01:17:19] para poder fazer aquilo ali
[01:17:19 - 01:17:20] ou você não está
[01:17:20 - 01:17:21] na hora do trabalho
[01:17:21 - 01:17:22] para poder fazer aquilo ali
[01:17:22 - 01:17:23] então assim
[01:17:23 - 01:17:24] é tudo questão
[01:17:24 - 01:17:25] de você pensar
[01:17:25 - 01:17:25] assim
[01:17:25 - 01:17:26] qual é o público
[01:17:26 - 01:17:27] que você quer atingir
[01:17:27 - 01:17:28] para quem você
[01:17:28 - 01:17:29] quer trabalhar
[01:17:29 - 01:17:30] para quem você
[01:17:30 - 01:17:30] quer prestar
[01:17:30 - 01:17:31] uma consultoria
[01:17:31 - 01:17:32] entendeu
[01:17:32 - 01:17:34] o que você vai oferecer
[01:17:34 - 01:17:34] o valor
[01:17:34 - 01:17:35] que você acredita
[01:17:35 - 01:17:37] que seja o valor justo
[01:17:37 - 01:17:38] para aquele trabalho
[01:17:38 - 01:17:39] um valor
[01:17:39 - 01:17:40] que você entende
[01:17:40 - 01:17:41] que você vale
[01:17:41 - 01:17:42] e um valor
[01:17:42 - 01:17:43] que a pessoa
[01:17:43 - 01:17:43] também entende
[01:17:43 - 01:17:44] que vale
[01:17:44 - 01:17:45] esse é o
[01:17:45 - 01:17:46] que a gente procura
[01:17:46 - 01:17:47] isso aí
[01:17:47 - 01:17:48] é uma busca diária
[01:17:48 - 01:17:49] eterna
[01:17:49 - 01:17:50] assim
[01:17:50 - 01:17:51] a pandemia
[01:17:51 - 01:17:52] veio e mudou o parâmetro
[01:17:52 - 01:17:54] agora que passou
[01:17:54 - 01:17:55] um pouco a pandemia
[01:17:55 - 01:17:56] voltou o parâmetro
[01:17:56 - 01:17:57] pré-pandemia
[01:17:57 - 01:17:58] isso aí cara
[01:17:58 - 01:17:59] muda toda semana
[01:17:59 - 01:18:00] você está sempre
[01:18:00 - 01:18:00] tentando que
[01:18:00 - 01:18:02] o dólar sobe
[01:18:02 - 01:18:02] eu tenho que subir
[01:18:02 - 01:18:03] o meu preço
[01:18:03 - 01:18:04] aí o cara já reclama
[01:18:04 - 01:18:05] fala
[01:18:05 - 01:18:05] mas amiga
[01:18:05 - 01:18:06] eu estou pagando também
[01:18:06 - 01:18:07] eu também tenho custo
[01:18:07 - 01:18:08] tem cara que entende
[01:18:08 - 01:18:09] cara que não entende
[01:18:09 - 01:18:10] então assim
[01:18:10 - 01:18:10] é uma questão
[01:18:10 - 01:18:13] de você sentir
[01:18:13 - 01:18:14] para quem você
[01:18:14 - 01:18:15] quer trabalhar
[01:18:15 - 01:18:16] se ver qualquer pessoa
[01:18:16 - 01:18:17] você está lascado
[01:18:17 - 01:18:18] não dá
[01:18:18 - 01:18:19] uma padaria
[01:18:19 - 01:18:20] de alto padrão
[01:18:20 - 01:18:21] ela espera um tipo
[01:18:21 - 01:18:21] de cliente
[01:18:21 - 01:18:22] a padaria
[01:18:22 - 01:18:22] do meu bairro
[01:18:22 - 01:18:23] que eu morava
[01:18:23 - 01:18:23] por exemplo
[01:18:23 - 01:18:25] lá já é diferente
[01:18:25 - 01:18:27] as duas fazem pão
[01:18:27 - 01:18:29] mas elas esperam
[01:18:29 - 01:18:30] público de diferença
[01:18:30 - 01:18:31] elas oferecem
[01:18:31 - 01:18:32] coisas diferentes
[01:18:32 - 01:18:32] para esses públicos
[01:18:32 - 01:18:33] também
[01:18:33 - 01:18:34] e só vai lá
[01:18:34 - 01:18:36] quem topa pagar
[01:18:36 - 01:18:36] entendeu
[01:18:36 - 01:18:37] então assim
[01:18:37 - 01:18:38] essa que é a questão
[01:18:38 - 01:18:40] de você
[01:18:40 - 01:18:41] o maldico
[01:18:41 - 01:18:42] você consegue atender
[01:18:42 - 01:18:43] qualquer tipo de cliente
[01:18:43 - 01:18:44] o cliente começando
[01:18:44 - 01:18:45] pegando na mão
[01:18:45 - 01:18:47] você vai ter que do zero
[01:18:47 - 01:18:48] o cara não tem nem site
[01:18:48 - 01:18:49] o maldico funciona bem
[01:18:49 - 01:18:50] para esse cara
[01:18:50 - 01:18:51] desde que ele entenda
[01:18:51 - 01:18:52] que existe um custo
[01:18:52 - 01:18:53] aquele cara
[01:18:53 - 01:18:54] que é gigantão
[01:18:54 - 01:18:54] também
[01:18:54 - 01:18:56] e está sobrecarregado
[01:18:56 - 01:18:56] de pagar
[01:18:56 - 01:18:57] eu tive campanha
[01:18:57 - 01:18:57] e você fala
[01:18:57 - 01:18:58] nossa cara
[01:18:58 - 01:18:58] olha eu tenho uma solução
[01:18:58 - 01:18:59] aqui ó
[01:18:59 - 01:19:00] que faz exatamente
[01:19:00 - 01:19:00] o que você precisa
[01:19:00 - 01:19:01] por um terço do preço
[01:19:01 - 01:19:02] praticamente
[01:19:02 - 01:19:03] também você consegue atender
[01:19:03 - 01:19:04] a questão de você
[01:19:04 - 01:19:06] enxergar as oportunidades
[01:19:06 - 01:19:07] aí né
[01:19:07 - 01:19:12] a precificação
[01:19:12 - 01:19:12] cara
[01:19:12 - 01:19:14] ela é ruim né cara
[01:19:14 - 01:19:15] porque ela varia
[01:19:15 - 01:19:15] de região
[01:19:15 - 01:19:16] e eu moro
[01:19:16 - 01:19:17] no interior de São Paulo
[01:19:17 - 01:19:18] na minha cidade
[01:19:18 - 01:19:18] cara
[01:19:18 - 01:19:20] zero automação
[01:19:20 - 01:19:21] para ter uma ideia
[01:19:21 - 01:19:21] cara
[01:19:21 - 01:19:22] onde eu moro aqui
[01:19:22 - 01:19:23] a empresa mais moderna
[01:19:23 - 01:19:25] é onde a gente pede pizza
[01:19:25 - 01:19:26] e eu faço por aplicativo
[01:19:26 - 01:19:27] então assim
[01:19:27 - 01:19:29] aqui o preço é um
[01:19:29 - 01:19:30] não adianta
[01:19:30 - 01:19:30] entendeu
[01:19:30 - 01:19:31] o Rodrigo Moçócio
[01:19:31 - 01:19:32] que mora em São Paulo
[01:19:32 - 01:19:33] já é outro preço
[01:19:33 - 01:19:33] outra praça
[01:19:33 - 01:19:35] quem mora no norte
[01:19:35 - 01:19:35] quem mora no sul
[01:19:35 - 01:19:37] a precificação é muito assim
[01:19:37 - 01:19:38] quem está no lugar ali
[01:19:38 - 01:19:40] você vai entender a região
[01:19:40 - 01:19:41] e você tem que ir lá
[01:19:41 - 01:19:42] e sentir a região
[01:19:42 - 01:19:44] e ver o que acontece ali
[01:19:44 - 01:19:45] qual que é o público
[01:19:45 - 01:19:46] qual que é o PIB da cidade
[01:19:46 - 01:19:48] como que o comerciante
[01:19:48 - 01:19:48] entende
[01:19:48 - 01:19:50] preçador de serviço
[01:19:50 - 01:19:51] aqui por exemplo
[01:19:51 - 01:19:52] dificilmente cara
[01:19:52 - 01:19:52] você peça um serviço
[01:19:52 - 01:19:53] pra um comerciante
[01:19:53 - 01:19:54] é muito difícil
[01:19:54 - 01:19:55] é uma região muito difícil
[01:19:55 - 01:19:57] eu não tenho nenhuma região
[01:19:57 - 01:19:58] eu moro no Vale Paraíba
[01:19:58 - 01:19:59] eu não tenho nenhum cliente aqui
[01:19:59 - 01:20:00] nenhum
[01:20:00 - 01:20:00] assim
[01:20:00 - 01:20:01] então assim
[01:20:01 - 01:20:02] é
[01:20:02 - 01:20:02] é
[01:20:02 - 01:20:04] é difícil né
[01:20:04 - 01:20:06] a gente falar de precificação né
[01:20:06 - 01:20:07] mas assim
[01:20:07 - 01:20:08] é questão de você entender né
[01:20:08 - 01:20:10] você conhecer a ferramenta
[01:20:10 - 01:20:11] a ideia
[01:20:11 - 01:20:12] é você conhecer a ferramenta
[01:20:12 - 01:20:14] pra você poder buscar
[01:20:14 - 01:20:14] às vezes
[01:20:14 - 01:20:16] sair um pouco da bolha
[01:20:16 - 01:20:16] ah Luiz
[01:20:16 - 01:20:17] eu trabalho com público aqui
[01:20:17 - 01:20:17] que
[01:20:17 - 01:20:18] o ticket médio
[01:20:18 - 01:20:19] desses caras aqui
[01:20:19 - 01:20:20] não me ajuda
[01:20:20 - 01:20:22] eu tenho que vender muito
[01:20:22 - 01:20:23] pra poder ganhar um dinheiro
[01:20:23 - 01:20:24] é questão de você talvez mudar
[01:20:24 - 01:20:26] ou vá atrás de outras empresas
[01:20:26 - 01:20:26] então
[01:20:26 - 01:20:28] conhecendo a ferramenta
[01:20:28 - 01:20:29] e fazendo uma boa proposta
[01:20:29 - 01:20:30] pra elas né
[01:20:30 - 01:20:30] pessoal
[01:20:30 - 01:20:32] deu a minha hora aqui
[01:20:32 - 01:20:33] mas a gente
[01:20:33 - 01:20:34] continua o papo amanhã
[01:20:34 - 01:20:36] amanhã eu entro um pouquinho
[01:20:36 - 01:20:36] mais cedo tá
[01:20:36 - 01:20:37] pra gente poder conversar
[01:20:37 - 01:20:38] mais um pouquinho antes
[01:20:38 - 01:20:39] mas é legal isso aí cara
[01:20:39 - 01:20:41] essa conversa
[01:20:41 - 01:20:41] que é interessante
[01:20:41 - 01:20:42] a gente ter né
[01:20:42 - 01:20:43] na aula né
[01:20:43 - 01:20:44] a gente tá falando de cron
[01:20:44 - 01:20:44] agora tá falando de preço
[01:20:44 - 01:20:46] mas assim
[01:20:46 - 01:20:48] o Maltic
[01:20:48 - 01:20:49] ele abre muita oportunidade
[01:20:49 - 01:20:51] eu tenho Maltic
[01:20:51 - 01:20:52] de 3 mil contatos
[01:20:52 - 01:20:52] tenho Maltic
[01:20:52 - 01:20:53] de milhão de contatos
[01:20:53 - 01:20:54] 5 milhão
[01:20:54 - 01:20:55] 8 milhão de contatos
[01:20:55 - 01:20:57] em todos eles
[01:20:57 - 01:20:58] você consegue usar
[01:20:58 - 01:20:59] a mesma ferramenta
[01:20:59 - 01:21:00] pra poder
[01:21:00 - 01:21:01] executar uma ação
[01:21:01 - 01:21:02] mas cada uma
[01:21:02 - 01:21:03] operando
[01:21:03 - 01:21:04] esses Maltic
[01:21:04 - 01:21:05] operando de forma
[01:21:05 - 01:21:05] diferente
[01:21:05 - 01:21:06] né
[01:21:06 - 01:21:07] então assim
[01:21:07 - 01:21:08] mas é
[01:21:08 - 01:21:09] é interessante né
[01:21:09 - 01:21:09] assim
[01:21:09 - 01:21:10] é uma ferramenta
[01:21:10 - 01:21:12] aberta pra todo mundo
[01:21:12 - 01:21:12] aí né
[01:21:14 - 01:21:20] é difícil
[01:21:20 - 01:21:21] é que assim
[01:21:21 - 01:21:22] geralmente
[01:21:22 - 01:21:23] você vai resolver
[01:21:23 - 01:21:24] o problema dos outros
[01:21:24 - 01:21:25] a gente não cria
[01:21:25 - 01:21:26] a solução né
[01:21:26 - 01:21:27] de um problema
[01:21:27 - 01:21:27] que não tem
[01:21:27 - 01:21:28] então assim
[01:21:28 - 01:21:29] você vai
[01:21:29 - 01:21:29] por exemplo
[01:21:29 - 01:21:30] você vai buscar
[01:21:30 - 01:21:31] uma época
[01:21:31 - 01:21:32] por exemplo
[01:21:32 - 01:21:33] eu montei um artigo
[01:21:33 - 01:21:33] sobre podcast
[01:21:33 - 01:21:34] bem no começo
[01:21:34 - 01:21:35] da pandemia
[01:21:35 - 01:21:36] Maltic
[01:21:36 - 01:21:38] pra quem faz podcast
[01:21:38 - 01:21:39] e eu ganhei
[01:21:39 - 01:21:40] muito cliente ali
[01:21:40 - 01:21:41] gente que tinha podcast
[01:21:41 - 01:21:42] montando podcast
[01:21:42 - 01:21:43] e queria mandar
[01:21:43 - 01:21:44] os
[01:21:44 - 01:21:44] os links
[01:21:44 - 01:21:45] do podcast
[01:21:45 - 01:21:46] por e-mail
[01:21:46 - 01:21:46] então se eu identifiquei
[01:21:46 - 01:21:48] já que vai ter muito podcast
[01:21:48 - 01:21:48] por aí
[01:21:48 - 01:21:49] tava na
[01:21:49 - 01:21:49] começou a pegar
[01:21:49 - 01:21:51] a onda do podcast
[01:21:51 - 01:21:52] eu vou fazer um artigo
[01:21:52 - 01:21:53] pra indexar a palavra-chave
[01:21:53 - 01:21:54] disso daí
[01:21:54 - 01:21:55] mas assim
[01:21:55 - 01:21:55] é um problema
[01:21:55 - 01:21:56] que eles tinham
[01:21:56 - 01:21:57] e eu dei a solução
[01:21:57 - 01:21:58] eu não criei
[01:21:58 - 01:21:58] nenhum problema
[01:21:58 - 01:21:59] nem a solução
[01:21:59 - 01:22:00] eu peguei um problema
[01:22:00 - 01:22:00] que já tinha
[01:22:00 - 01:22:01] e falei assim
[01:22:01 - 01:22:02] eu vou
[01:22:02 - 01:22:04] pôr a palavrinha Maltic
[01:22:04 - 01:22:05] junto do podcast
[01:22:05 - 01:22:05] ali
[01:22:05 - 01:22:06] pra galera
[01:22:06 - 01:22:08] que quer distribuir
[01:22:08 - 01:22:09] os seus áudios
[01:22:09 - 01:22:09] aí
[01:22:09 - 01:22:10] o link do áudio
[01:22:10 - 01:22:11] por e-mail
[01:22:11 - 01:22:12] então geralmente
[01:22:12 - 01:22:13] é assim que a gente faz
[01:22:13 - 01:22:13] a gente vê
[01:22:13 - 01:22:14] o que o cara tá precisando
[01:22:14 - 01:22:16] você vê se tem uma demanda
[01:22:16 - 01:22:16] pra aquilo
[01:22:16 - 01:22:18] e aí você vai lá
[01:22:18 - 01:22:19] e cria
[01:22:19 - 01:22:20] algum tipo de solução
[01:22:20 - 01:22:20] tudo assim
[01:22:20 - 01:22:23] soluções customizadas
[01:22:23 - 01:22:24] você consegue vender
[01:22:24 - 01:22:25] por um preço mais alto
[01:22:25 - 01:22:27] soluções em caixinha
[01:22:27 - 01:22:28] você consegue escalar mais
[01:22:28 - 01:22:29] mas o preço geralmente
[01:22:29 - 01:22:30] não é tão mais alto
[01:22:30 - 01:22:31] mas assim
[01:22:31 - 01:22:32] geralmente cara
[01:22:32 - 01:22:33] se você conseguir inovar
[01:22:33 - 01:22:33] beleza
[01:22:33 - 01:22:34] mas se você não conseguir inovar
[01:22:34 - 01:22:35] se você conseguir montar
[01:22:35 - 01:22:36] um bom produto
[01:22:36 - 01:22:36] tá ótimo
[01:22:36 - 01:22:38] pegar um nicho ali
[01:22:38 - 01:22:40] eu tenho muito Maltic
[01:22:40 - 01:22:42] que trabalha no setor de educação
[01:22:42 - 01:22:43] muito Maltic
[01:22:43 - 01:22:43] de educação
[01:22:43 - 01:22:44] advogado
[01:22:44 - 01:22:45] que usa Maltic
[01:22:45 - 01:22:47] então você vai
[01:22:47 - 01:22:47] você vê que tem
[01:22:47 - 01:22:48] diversos
[01:22:48 - 01:22:50] diversos nichos
[01:22:50 - 01:22:51] que precisa se comunicar
[01:22:51 - 01:22:52] não só marketing
[01:22:52 - 01:22:52] né gente
[01:22:52 - 01:22:53] o Maltic
[01:22:53 - 01:22:54] é um fenômeno de comunicação
[01:22:54 - 01:22:55] primariamente
[01:22:55 - 01:22:57] então o cara não tá vendendo nada
[01:22:57 - 01:22:58] ele tá fazendo um pós-venda
[01:22:58 - 01:22:59] ele tá só educando
[01:22:59 - 01:23:00] um cliente dele
[01:23:00 - 01:23:01] mandando o material
[01:23:01 - 01:23:02] que ele tem que mandar
[01:23:02 - 01:23:03] com uma certa frequência
[01:23:03 - 01:23:03] ou Maltic
[01:23:03 - 01:23:04] que ele consegue atender
[01:23:04 - 01:23:06] toda essa galera aí
[01:23:06 - 01:23:07] questão da gente enxergar
[01:23:07 - 01:23:08] aí a oportunidade
[01:23:08 - 01:23:09] pessoal
[01:23:09 - 01:23:10] obrigado viu
[01:23:10 - 01:23:11] quem tiver alguma dúvida
[01:23:11 - 01:23:13] manda no Telegram ali
[01:23:13 - 01:23:15] a gente continua conversando
[01:23:15 - 01:23:15] por lá
[01:23:15 - 01:23:16] tá bom
[01:23:16 - 01:23:17] quiser mandar áudio
[01:23:17 - 01:23:18] pode mandar
[01:23:18 - 01:23:18] vamos usar bastante
[01:23:18 - 01:23:19] o grupo
[01:23:19 - 01:23:22] e a gente ir lá
[01:23:22 - 01:23:24] e tirar essa dúvida
[01:23:24 - 01:23:24] se o Thiago
[01:23:24 - 01:23:25] tá sendo ótimo
[01:23:25 - 01:23:26] tá muito boas conversas
[01:23:26 - 01:23:26] aí cara
[01:23:26 - 01:23:27] umas perguntas difíceis
[01:23:27 - 01:23:28] mas assim que eu gosto
[01:23:28 - 01:23:29] mas manda no Telegram
[01:23:29 - 01:23:30] também tá
[01:23:30 - 01:23:31] aí a gente consegue
[01:23:31 - 01:23:32] enriquecer mais
[01:23:32 - 01:23:33] o conteúdo lá
[01:23:33 - 01:23:34] beleza pessoal
[01:23:34 - 01:23:35] Oi
[01:23:35 - 01:23:40] só uma última curiosidade
[01:23:40 - 01:23:40] esses clientes
[01:23:40 - 01:23:41] advogados
[01:23:41 - 01:23:42] que você disse
[01:23:42 - 01:23:43] são eles que operam
[01:23:43 - 01:23:44] e fazem as campanhas
[01:23:44 - 01:23:45] próprias
[01:23:45 - 01:23:46] ou eles arrumam
[01:23:46 - 01:23:47] alguém pra fazer
[01:23:47 - 01:23:49] olha custódia
[01:23:49 - 01:23:49] assim ó
[01:23:49 - 01:23:51] a gente
[01:23:51 - 01:23:51] a gente chama
[01:23:51 - 01:23:52] de lead user
[01:23:52 - 01:23:53] é aquele cara
[01:23:53 - 01:23:54] que ele próprio
[01:23:54 - 01:23:55] opera as coisas dele
[01:23:55 - 01:23:56] né
[01:23:56 - 01:23:56] sim
[01:23:56 - 01:23:58] a pandemia aumentou muito
[01:23:58 - 01:23:59] muito
[01:23:59 - 01:24:00] aham
[01:24:00 - 01:24:01] mas assim
[01:24:01 - 01:24:02] você vê que se
[01:24:02 - 01:24:03] o trabalho do cara
[01:24:03 - 01:24:05] é só montar aquilo
[01:24:05 - 01:24:07] é muito provável
[01:24:07 - 01:24:08] que ele mesmo faça
[01:24:08 - 01:24:09] sim
[01:24:09 - 01:24:10] então vamos supor
[01:24:10 - 01:24:10] eu vi
[01:24:10 - 01:24:11] a gente tem o Zeca Nunes
[01:24:11 - 01:24:12] por exemplo
[01:24:12 - 01:24:12] não tá na aula aqui
[01:24:12 - 01:24:13] mas tá no grupo lá
[01:24:13 - 01:24:14] o Zeca Nunes
[01:24:14 - 01:24:16] ele monta os cursos dele
[01:24:16 - 01:24:17] é profissão cloud
[01:24:17 - 01:24:18] o curso dele
[01:24:18 - 01:24:20] e ele mesmo
[01:24:20 - 01:24:21] ele já monta o marketing
[01:24:21 - 01:24:23] de acordo com o curso
[01:24:23 - 01:24:24] ele trabalha ali
[01:24:24 - 01:24:24] ele tem um cara
[01:24:24 - 01:24:25] que ajuda ele
[01:24:25 - 01:24:26] mas é ele que faz
[01:24:26 - 01:24:27] geralmente
[01:24:27 - 01:24:27] mas ele só trabalha
[01:24:27 - 01:24:28] com isso
[01:24:28 - 01:24:28] entendeu
[01:24:28 - 01:24:30] agora o advogado
[01:24:30 - 01:24:30] que tem que atender
[01:24:30 - 01:24:31] o cara
[01:24:31 - 01:24:31] ele geralmente
[01:24:31 - 01:24:32] terceiriza
[01:24:32 - 01:24:33] ele contrata
[01:24:33 - 01:24:34] mas é alguém
[01:24:34 - 01:24:35] que opera pra ele
[01:24:35 - 01:24:36] porque o trampo
[01:24:36 - 01:24:37] mesmo dele
[01:24:37 - 01:24:38] é atender o cara
[01:24:38 - 01:24:40] ele só usa o Maltic
[01:24:40 - 01:24:40] pra poder escalar
[01:24:40 - 01:24:41] isso daí
[01:24:41 - 01:24:42] entendeu não
[01:24:42 - 01:24:43] então sim
[01:24:43 - 01:24:44] eu perguntei isso
[01:24:44 - 01:24:45] porque aqui na minha terra
[01:24:45 - 01:24:47] tem mais advogado
[01:24:47 - 01:24:47] do que ação
[01:24:47 - 01:24:51] e assim
[01:24:51 - 01:24:53] e aí você vê
[01:24:53 - 01:24:53] a maneira
[01:24:53 - 01:24:54] com que cada
[01:24:54 - 01:24:55] rango de trabalho
[01:24:55 - 01:24:56] funciona
[01:24:56 - 01:24:57] o que a gente tem
[01:24:57 - 01:24:58] aqui por exemplo
[01:24:58 - 01:24:59] ele trabalha
[01:24:59 - 01:25:00] com um divórcio
[01:25:00 - 01:25:01] então ele fala
[01:25:01 - 01:25:02] o cara vem aqui
[01:25:02 - 01:25:03] a hora que eu começo
[01:25:03 - 01:25:04] a mandar pra ele
[01:25:04 - 01:25:06] o que tem que fazer
[01:25:06 - 01:25:07] o cara para ali já
[01:25:07 - 01:25:08] ele não chega nem
[01:25:08 - 01:25:09] a marcar
[01:25:09 - 01:25:10] uma consulta presencial
[01:25:10 - 01:25:11] que pra ele
[01:25:11 - 01:25:13] é dinheiro perdido
[01:25:13 - 01:25:13] porque ele fala assim
[01:25:13 - 01:25:14] eu tenho que marcar
[01:25:14 - 01:25:14] um horário
[01:25:14 - 01:25:15] que pode estar fazendo
[01:25:15 - 01:25:15] outra coisa
[01:25:15 - 01:25:17] eu tenho outros processos
[01:25:17 - 01:25:17] eu tenho secretário
[01:25:17 - 01:25:18] tem um monte de gente
[01:25:18 - 01:25:18] que eu tenho que pagar
[01:25:18 - 01:25:19] o cara vir aqui
[01:25:19 - 01:25:20] e não dá em nada
[01:25:20 - 01:25:22] ele já faz esse filtro antes
[01:25:22 - 01:25:23] entendeu não
[01:25:23 - 01:25:24] é como se fosse um funil
[01:25:24 - 01:25:24] que ele faz ali
[01:25:24 - 01:25:27] então só vai marcar mesmo
[01:25:27 - 01:25:28] quem entendeu
[01:25:28 - 01:25:29] o que vai acontecer ali
[01:25:29 - 01:25:30] que ele automatizou
[01:25:30 - 01:25:31] pelo Maltic
[01:25:31 - 01:25:32] e quiser mesmo
[01:25:32 - 01:25:34] o cara não quer mais
[01:25:34 - 01:25:34] entendeu não
[01:25:34 - 01:25:35] então assim
[01:25:35 - 01:25:36] pra você ver como é que é
[01:25:36 - 01:25:36] não tem nada a ver
[01:25:36 - 01:25:38] não é nem pós-venda
[01:25:38 - 01:25:38] não é nada
[01:25:38 - 01:25:39] é só mesmo uma
[01:25:39 - 01:25:41] ele manda os
[01:25:41 - 01:25:42] os itens
[01:25:42 - 01:25:42] ele manda documento
[01:25:42 - 01:25:43] ele manda link
[01:25:43 - 01:25:44] manda coisa
[01:25:44 - 01:25:44] ele fala assim
[01:25:44 - 01:25:44] ó
[01:25:44 - 01:25:46] isso aqui é o que acontece
[01:25:46 - 01:25:47] ele tem alguns vídeos gravados
[01:25:47 - 01:25:48] então assim
[01:25:48 - 01:25:50] é pra filtrar
[01:25:50 - 01:25:51] o atendimento
[01:25:51 - 01:25:52] presencial dele
[01:25:52 - 01:25:53] ele usa o digital
[01:25:53 - 01:25:54] é um pré-atendimento
[01:25:54 - 01:25:55] um pré-atendimento
[01:25:55 - 01:25:56] pré-atendimento
[01:25:56 - 01:25:56] é uma
[01:25:56 - 01:25:58] como é que fala
[01:25:58 - 01:25:58] um
[01:25:58 - 01:26:00] é um filtro
[01:26:00 - 01:26:01] um filtro mesmo ali
[01:26:01 - 01:26:02] uma triagem
[01:26:02 - 01:26:03] vamos dizer assim
[01:26:03 - 01:26:04] é exatamente
[01:26:04 - 01:26:05] então assim
[01:26:05 - 01:26:05] é um Maltic
[01:26:05 - 01:26:06] pequeno
[01:26:06 - 01:26:07] que não funciona
[01:26:07 - 01:26:07] muito
[01:26:07 - 01:26:08] mas economiza
[01:26:08 - 01:26:08] um tempão
[01:26:08 - 01:26:08] do cara
[01:26:08 - 01:26:09] é um funil
[01:26:09 - 01:26:10] literalmente
[01:26:10 - 01:26:10] entendeu não
[01:26:10 - 01:26:11] então assim
[01:26:11 - 01:26:12] cara
[01:26:12 - 01:26:12] você percebe
[01:26:12 - 01:26:13] assim
[01:26:13 - 01:26:13] eu tenho
[01:26:13 - 01:26:15] alguns clientes
[01:26:15 - 01:26:16] que trabalham
[01:26:16 - 01:26:17] com press release
[01:26:17 - 01:26:18] então assim
[01:26:18 - 01:26:19] é uma agência
[01:26:19 - 01:26:20] que trabalha
[01:26:20 - 01:26:20] com a empresa
[01:26:20 - 01:26:21] que a empresa
[01:26:21 - 01:26:22] faz trabalho social
[01:26:22 - 01:26:23] ele tem que comunicar
[01:26:23 - 01:26:24] esse trabalho social
[01:26:24 - 01:26:25] com um montão
[01:26:25 - 01:26:25] de jornalistas
[01:26:25 - 01:26:27] então assim
[01:26:27 - 01:26:28] o cara manda
[01:26:28 - 01:26:28] whatsapp
[01:26:28 - 01:26:29] manda
[01:26:29 - 01:26:29] manda
[01:26:29 - 01:26:30] e-mail
[01:26:30 - 01:26:31] ele tem que disparar
[01:26:31 - 01:26:31] esse
[01:26:31 - 01:26:32] então assim
[01:26:32 - 01:26:32] é uma
[01:26:32 - 01:26:33] é uma listinha
[01:26:33 - 01:26:34] fechada
[01:26:34 - 01:26:35] cara
[01:26:35 - 01:26:35] a taxa de abertura
[01:26:35 - 01:26:36] do cara
[01:26:36 - 01:26:36] é assim
[01:26:36 - 01:26:37] é 90%
[01:26:37 - 01:26:38] entendeu não
[01:26:38 - 01:26:39] mas pelo
[01:26:39 - 01:26:40] ele achou mais fácil
[01:26:40 - 01:26:40] fazer pelo Maltic
[01:26:40 - 01:26:41] entendeu não
[01:26:41 - 01:26:42] de fazer
[01:26:42 - 01:26:43] porque o custo
[01:26:43 - 01:26:43] o custo
[01:26:43 - 01:26:44] pra ele ficar
[01:26:44 - 01:26:45] praticamente fixo
[01:26:45 - 01:26:45] entendeu
[01:26:45 - 01:26:47] então você percebe
[01:26:47 - 01:26:47] que tem gente
[01:26:47 - 01:26:48] que usa assim
[01:26:48 - 01:26:49] das mais variadas
[01:26:49 - 01:26:50] eu tenho um cliente
[01:26:50 - 01:26:50] custódico
[01:26:50 - 01:26:51] que trabalha
[01:26:51 - 01:26:51] com o Maltic
[01:26:51 - 01:26:52] em academia
[01:26:52 - 01:26:54] que registra
[01:26:54 - 01:26:55] catraca no Maltic
[01:26:55 - 01:26:56] então ele passa
[01:26:56 - 01:26:57] na catraca
[01:26:57 - 01:26:57] da academia
[01:26:57 - 01:26:58] salvo
[01:26:58 - 01:26:59] dá um ping
[01:26:59 - 01:26:59] na peida
[01:26:59 - 01:27:00] ou se eu termino
[01:27:00 - 01:27:00] ele dá um ping
[01:27:00 - 01:27:00] na peida
[01:27:00 - 01:27:01] do Maltic
[01:27:01 - 01:27:01] ó o Luiz
[01:27:01 - 01:27:02] veio hoje
[01:27:02 - 01:27:03] assim que o Luiz
[01:27:03 - 01:27:04] fica x tempo
[01:27:04 - 01:27:04] ele começa
[01:27:04 - 01:27:05] a mandar e-mail
[01:27:05 - 01:27:06] mandar mensagem
[01:27:06 - 01:27:07] pra fazer
[01:27:07 - 01:27:08] então assim
[01:27:08 - 01:27:08] ele faz isso
[01:27:08 - 01:27:09] automaticamente
[01:27:09 - 01:27:09] ele não tem mão
[01:27:09 - 01:27:09] de obra
[01:27:09 - 01:27:10] pra fazer isso daí
[01:27:10 - 01:27:11] ele tem lá
[01:27:11 - 01:27:12] o pessoal
[01:27:12 - 01:27:12] que trabalha
[01:27:12 - 01:27:13] na recepção
[01:27:13 - 01:27:13] mas que
[01:27:13 - 01:27:14] a função
[01:27:14 - 01:27:15] daquele pessoal
[01:27:15 - 01:27:15] lá é receber
[01:27:17 - 01:27:18] quem deixou de vir
[01:27:18 - 01:27:18] ele deixou
[01:27:18 - 01:27:19] pro Maltic
[01:27:19 - 01:27:19] fazer
[01:27:19 - 01:27:20] então assim
[01:27:20 - 01:27:21] você percebe
[01:27:21 - 01:27:22] que o pessoal
[01:27:22 - 01:27:22] vai usando
[01:27:22 - 01:27:23] das mais variadas
[01:27:23 - 01:27:24] maneiras
[01:27:24 - 01:27:27] a ferramenta
[01:27:27 - 01:27:28] não só pra marketing
[01:27:28 - 01:27:29] mas pra comunicação
[01:27:29 - 01:27:29] mesmo
[01:27:29 - 01:27:31] criatividade
[01:27:31 - 01:27:31] isso aí é uma
[01:27:31 - 01:27:32] nova ação
[01:27:32 - 01:27:33] na academia
[01:27:33 - 01:27:35] é porque assim
[01:27:35 - 01:27:37] só pra pensar
[01:27:37 - 01:27:37] a quantidade
[01:27:37 - 01:27:38] do sistema
[01:27:38 - 01:27:39] eu tenho muito cliente
[01:27:39 - 01:27:39] que trabalha
[01:27:39 - 01:27:40] com software
[01:27:40 - 01:27:41] e ali cara
[01:27:41 - 01:27:43] o tracking
[01:27:43 - 01:27:43] do Maltic
[01:27:43 - 01:27:44] é fantástico
[01:27:44 - 01:27:44] esses caras
[01:27:44 - 01:27:45] o tracking
[01:27:45 - 01:27:45] resolve
[01:27:45 - 01:27:45] 100%
[01:27:45 - 01:27:46] do problema
[01:27:46 - 01:27:46] deles
[01:27:46 - 01:27:47] porque eles
[01:27:47 - 01:27:48] fazem isso daí
[01:27:48 - 01:27:48] eu tenho alguns
[01:27:48 - 01:27:49] clientes também
[01:27:49 - 01:27:49] que trabalham
[01:27:49 - 01:27:50] com loja
[01:27:50 - 01:27:52] mas assim
[01:27:52 - 01:27:52] loja mais
[01:27:52 - 01:27:53] customizada
[01:27:53 - 01:27:54] então também
[01:27:54 - 01:27:56] tem aplicabilidades
[01:27:56 - 01:27:56] assim
[01:27:56 - 01:27:57] de tamanho
[01:27:57 - 01:27:59] da roupa
[01:27:59 - 01:27:59] da pessoa
[01:27:59 - 01:28:00] tipo de
[01:28:00 - 01:28:01] linha
[01:28:01 - 01:28:02] tem gente
[01:28:02 - 01:28:03] que trabalha
[01:28:03 - 01:28:05] muito específico
[01:28:05 - 01:28:05] sabe assim
[01:28:05 - 01:28:06] e o Maltic
[01:28:06 - 01:28:06] é legal
[01:28:06 - 01:28:07] porque ele segmenta
[01:28:07 - 01:28:08] então assim
[01:28:08 - 01:28:09] chegou um pano
[01:28:09 - 01:28:10] pra eles
[01:28:10 - 01:28:10] ele sabe
[01:28:10 - 01:28:11] que ele tem
[01:28:11 - 01:28:12] três pessoas
[01:28:12 - 01:28:12] pra mandar
[01:28:12 - 01:28:13] mas aquelas
[01:28:13 - 01:28:13] três pessoas
[01:28:13 - 01:28:14] com certeza
[01:28:14 - 01:28:15] vão comprar dele
[01:28:15 - 01:28:16] então
[01:28:16 - 01:28:17] ele só não quer
[01:28:17 - 01:28:18] que ninguém
[01:28:18 - 01:28:19] perca tempo
[01:28:19 - 01:28:20] mandando um por um
[01:28:20 - 01:28:20] entendeu
[01:28:20 - 01:28:23] aquele esquema
[01:28:23 - 01:28:23] o cara
[01:28:23 - 01:28:24] entendeu
[01:28:24 - 01:28:24] que tem que escalar
[01:28:24 - 01:28:25] ele vai escalar
[01:28:25 - 01:28:26] se ele automatizar
[01:28:26 - 01:28:27] o negócio dele
[01:28:27 - 01:28:27] entendeu
[01:28:27 - 01:28:28] essa parte
[01:28:28 - 01:28:29] de comunicação
[01:28:29 - 01:28:30] o Maltic
[01:28:30 - 01:28:30] é perfeito
[01:28:30 - 01:28:32] um sistema
[01:28:32 - 01:28:32] interno
[01:28:32 - 01:28:33] de comunicação
[01:28:33 - 01:28:33] entendeu
[01:28:33 - 01:28:35] além do marketing
[01:28:35 - 01:28:36] o marketing
[01:28:36 - 01:28:36] tem gente que faz
[01:28:36 - 01:28:37] a gente não faz
[01:28:37 - 01:28:38] mas nossa
[01:28:38 - 01:28:40] pra pensar assim
[01:28:40 - 01:28:41] a aplicabilidade
[01:28:41 - 01:28:43] de uso
[01:28:43 - 01:28:47] tem uma loja
[01:28:47 - 01:28:49] que faz pós-venda
[01:28:49 - 01:28:51] então pra todo produto
[01:28:51 - 01:28:51] que vende
[01:28:51 - 01:28:53] eles mandam manual
[01:28:53 - 01:28:54] eles mandam link
[01:28:54 - 01:28:54] de tudo
[01:28:54 - 01:28:56] mas assim
[01:28:56 - 01:28:56] é automático
[01:28:56 - 01:28:58] eu tô acabando
[01:28:58 - 01:29:00] uma conferência
[01:29:00 - 01:29:00] aqui
[01:29:00 - 01:29:02] então sim
[01:29:02 - 01:29:03] você tem uma
[01:29:03 - 01:29:03] uma série
[01:29:03 - 01:29:04] de aplicabilidades
[01:29:04 - 01:29:05] que não tem a ver
[01:29:05 - 01:29:06] com o Maltic
[01:29:06 - 01:29:06] né
[01:29:06 - 01:29:07] você vai
[01:29:07 - 01:29:08] imagina assim
[01:29:08 - 01:29:09] o Thiago lá
[01:29:09 - 01:29:10] o Thiago tem uma loja
[01:29:10 - 01:29:11] de eletrônicos
[01:29:11 - 01:29:11] por exemplo
[01:29:11 - 01:29:13] uma loja de celular
[01:29:13 - 01:29:14] hoje em dia
[01:29:14 - 01:29:15] tem um montão de gente
[01:29:15 - 01:29:15] que vende celular
[01:29:15 - 01:29:17] ah o cara comprou
[01:29:17 - 01:29:18] um Android
[01:29:18 - 01:29:19] que é uma Samsung
[01:29:19 - 01:29:20] M52 aqui
[01:29:20 - 01:29:22] registrou lá
[01:29:22 - 01:29:23] o pedido
[01:29:23 - 01:29:23] o Enna2NV
[01:29:23 - 01:29:24] que comprou
[01:29:24 - 01:29:25] esse produto específico
[01:29:25 - 01:29:26] tem uma campanha
[01:29:26 - 01:29:26] que vai mandar
[01:29:26 - 01:29:27] uma série de
[01:29:27 - 01:29:28] algum vídeo
[01:29:28 - 01:29:29] de alguém
[01:29:29 - 01:29:30] no YouTube
[01:29:30 - 01:29:31] nem sei ele gravando
[01:29:31 - 01:29:31] o vídeo de alguém
[01:29:31 - 01:29:32] olha como é que configura
[01:29:32 - 01:29:33] cinco dicas
[01:29:33 - 01:29:34] o cara consegue
[01:29:34 - 01:29:35] montar uma maquininha
[01:29:35 - 01:29:36] pra ajudar
[01:29:36 - 01:29:37] o cliente dele
[01:29:37 - 01:29:38] o cara fica feliz
[01:29:38 - 01:29:39] esse cara que fica feliz
[01:29:39 - 01:29:40] daqui a um ano
[01:29:40 - 01:29:41] ele volta
[01:29:41 - 01:29:41] e compra um celular
[01:29:41 - 01:29:42] de novo com esse cara
[01:29:42 - 01:29:42] entendeu
[01:29:42 - 01:29:44] você tem uma série
[01:29:44 - 01:29:46] de aplicabilidades
[01:29:46 - 01:29:46] do Maltic
[01:29:46 - 01:29:47] não só pro marketing
[01:29:47 - 01:29:48] isso que é o
[01:29:48 - 01:29:49] que o Thiago falou
[01:29:49 - 01:29:50] isso que é inovação
[01:29:50 - 01:29:51] é você enxergar
[01:29:51 - 01:29:52] onde tem buraco
[01:29:52 - 01:29:53] de comunicação
[01:29:53 - 01:29:53] ali e lá
[01:29:53 - 01:29:55] e tampar esse buraco aí
[01:29:55 - 01:29:55] você vai lá
[01:29:55 - 01:29:56] e monta um produtinho
[01:29:56 - 01:29:57] monta um serviço
[01:29:57 - 01:29:58] que seja né
[01:29:58 - 01:29:59] e consegue
[01:29:59 - 01:30:01] fechar isso daí né
[01:30:01 - 01:30:05] beleza pessoal
[01:30:05 - 01:30:07] tem que buscar
[01:30:07 - 01:30:08] o menino na escola
[01:30:08 - 01:30:10] joia
[01:30:10 - 01:30:11] amanhã a gente conversa mais
[01:30:11 - 01:30:12] amanhã
[01:30:12 - 01:30:13] a gente bate mais um pouquinho
[01:30:13 - 01:30:14] de papo
[01:30:14 - 01:30:15] olha eu tô com dois
[01:30:15 - 01:30:16] mouse na minha mesa
[01:30:16 - 01:30:17] eu tô mexendo no mouse
[01:30:17 - 01:30:18] e é o outro
[01:30:18 - 01:30:21] um abração hein pessoal
[01:30:21 - 01:30:22] amanhã a gente conversa mais
[01:30:22 - 01:30:22] então hein
[01:30:22 - 01:30:23] falou
[01:30:23 - 01:30:24] obrigado
[01:30:24 - 01:30:24] até amanhã
[01:30:24 - 01:30:25] continuo
[01:30:25 - 01:30:26] qualquer dúvida
[01:30:26 - 01:30:27] manda pro telegram lá
[01:30:27 - 01:30:28] obrigado
[01:30:28 - 01:30:30] tchau
[01:30:30 - 01:30:30] tchau
[01:30:30 - 01:30:32] tchau

---

## 📄 Transcrição Integral Contínua

Então pessoal, o conteúdo dessa aula aqui agora vai ser sobre as crons do Malt, que a gente viu na aula passada, que eu tenho dois ambientes ali, né, eu tenho o ambiente do front-end, ali não tem muito o que fazer, mas na cron tem, né, eu acho que todo mundo que utilizou o Malt um dia pensou, né, nossa gente, demora meia hora pra poder rodar meu segmento, não aguento mais ficar esperando pra poder mandar o e-mail, né, acaba que assim, a gente vive num cenário, aqui da PowerTik, por exemplo,
eu vivo num, num, numa situação que eu tenho muito cliente que é sensível a tempo, então eu tenho que ajustar a cron pra que funcione no intervalo que não sobrecarrega o Malt e que seja suficientemente rápido pra ele não achar que não tá funcionando, né, então assim, às vezes acontece assim, dele disparar um e-mail, abrir o chat e nesse tempo de abrir o chat o e-mail chegou, por causa da cron, né, então assim, é importante a gente entender, tanto quem trabalha com o Malt próprio
quanto quem for trabalhar com consultoria também, eu faço muita consultoria de cron, né, porque vocês vão ver aqui que o Malt tem umas opções de cron, que a maioria das pessoas não conhecem, né, mas não é difícil de mexer, deixa eu só pôr a Sara como co-host, pra Sara poder resolver meus probleminhos aqui, a Sara é a, é o meu backup, gente, se eu tenho um clone, eu tenho um clone, é a Sara, tô formando a Sara o meu clone, né, Sara?
a Sara vai ficar com o cabelo branco também, espera a sua vez, Sara, espera.
Então, assim, a
a questão aqui da cron é essa, né, a gente
poder ajustar o Malt para que ele funcione
num tempo que seja suficientemente bom
para o seu lead poder receber
um e-mail, para que você possa processar
a informação e que também
não pese muito na máquina, né.
Eu tenho um artigo no meu blog, pessoal.
A cron, Rose, boa pergunta, Rose.
A cron é assim,
é como se fosse um despertador.
Então, você fala assim, olha, cron,
de 10 em 10 minutos,
execute uma ação pra mim.
Então, por exemplo,
de 10 em 10 minutos,
ela vai pegar todos os segmentos
e processar todos os seus segmentos do Maltic.
De 5 em 5 minutos,
ela vai verificar se tem um e-mail
pra disparar e vai disparar esse e-mail
que tem que disparar.
De 10 em 10 minutos,
ela vai ver que tem gente nova
com uma campanha,
vai colocar na campanha
e vai rodar a campanha pra aquele cara.
O Maltic faz isso o dia todo,
24 horas por dia.
Só que você define o intervalo
que você quer de uma coisa pra outra.
Entendeu?
Por padrão, né,
uma instalação do Maltic,
seja quem for que instalou pra vocês,
com certeza vem com a cron configurada.
O maior problema ali, Rose,
é o intervalo.
Entendeu?
Aqui na PowerTica,
a gente calcula o intervalo.
E o nosso,
eu tenho um robozinho aqui
que ele ajusta o tempo.
Então, o meu sistema mede
quanto tempo demora pra rodar a cron
e ele já ajusta a cron do cara
pra aquele tempo.
Só que, de novo,
o que eu falei pra vocês,
às vezes o pessoal reclama,
fala,
Luiz, não dá pra diminuir?
Pessoal, dá pra diminuir.
Mas, talvez, não faça efeito,
porque já é otimizado, né?
Cada Maltic meu
tem o seu próprio intervalo
de acordo com o tempo
que demora pra rodar.
Então, imagina assim,
imagina que uma cron
demore 10 minutos pra rodar.
Se eu colocar pra rodar
de 5 em 5,
não vai rodar de 5 em 5,
vai rodar de 10 em 10,
porque o Maltic
não roda duas crons
ao mesmo tempo,
a mesma cron.
Entende isso?
Não.
Então, imagina assim,
ó, eu vou rodar meu segmento.
Agora,
3 e 30.
3 e 30 começou a rodar.
Ela vai rodar até 3 e 40.
Se 3 e 35 eu tentar rodar
a mesma cron de novo,
o Maltic não roda.
Ele fala, opa, já tá rodando,
deixa acabar se tá rodando então.
Até 3 e 40.
Se 3 e 41 ele for rodar de novo a cron,
aí sim ele roda de novo.
Então, enquanto estiver rodando uma cron,
ele não roda de novo a mesma cron.
Ele tem um bloqueio interno
pra poder fazer isso daí, né?
Isso aí, vocês pegaram, pessoal?
A questão de o Maltic
não vai rodar duas vezes a mesma cron?
Seja segmento, campanha,
disparo de e-mail.
Se estiver rodando o comando,
ele vai esperar aquele comando
pra começar de novo
aquele mesmo comando.
Outro comando, ele roda.
Então, enquanto roda o segmento,
por exemplo,
ao mesmo tempo,
eu posso rodar uma campanha.
eu posso disparar um e-mail.
Ele faz isso, tá bom?
Ele não vai rodar junto
o mesmo comando.
E aí que tá o problema.
Lembra que eu falei pra vocês
que chega uma hora
que sobrecarrega a máquina?
Às vezes, pessoal,
começa a rodar segmento.
Enquanto tá rodando o segmento,
começou a rodar a campanha.
Enquanto roda a campanha,
começa a disparar e-mail.
Quando você vai ver, assim,
ó, tem 3, 4 comandos
rodando ao mesmo tempo
numa máquina com pouco recurso.
Então, assim,
a ideia de você calcular ali
o tempo da cron,
o que que eu faço, né?
Eu pego o meu celular aqui,
eu abro aqui o meu reloginho
e rodo o comandinho.
A gente vai ver
como é que eu rodo o comandinho
depois.
E eu aperto o play do cronômetro
e rodo o comando.
E fico esperando.
A hora que ele acaba,
eu aperto o stop e vê,
ah, o segmento demorou
8 minutos.
Então, eu vou configurar ele
pra rodar de 8 em 8 minutos.
Eu vou lá e rodo a campanha.
Aperto o meu play
no meu cronômetro aqui
e rodo a campanha.
Ah, demorou 12 minutos.
Então, configura a campanha
pra rodar de 12 em 12 minutos.
Por que que eu faço isso?
Se eu rodar menos,
não vai adiantar.
Ele não vai começar a rodar de novo
aquela campanha.
Então, ele vai rodar no mínimo
de 12 em 12 minutos.
Luiz, a primeira dica.
Luiz, o que que eu faço
pra reduzir esse tempo?
tranquilita o que você não usa mais.
Eu canso de ver a Sarah tá aqui.
A gente sempre fala, né?
Gente, aquela campanha da Páscoa
que não dispara mais nenhum e-mail,
ela tá consumindo recursos
do seu Maltic.
Consumindo memória, CPU e tempo.
Por quê?
Porque chega uma hora
que você tem lá 50 campanhas.
Como que o Maltic funciona
pra rodar as cronômetros dele?
Qualquer uma que seja.
Ele pega da primeira
e vai até a última.
Isso é importante entender, pessoal.
Porque se o segmento, por exemplo,
tá desabilitado,
ele não entra na Chrome.
O Maltic não vai rodar ele.
Então, se você tiver 50 segmentos
e só dois ligados,
o Maltic só vai rodar os dois.
Não tem problema.
Ah, Luiz, eu tenho aqui
uma série de e-mails
que eu dispararei ao longo dos anos.
É só ir lá e desabilitar ele.
Pessoal, desabilitar mesmo,
deixar ele vermelhinho
com aquele tugolzinho vermelhinho.
Se ele expirou,
ele ainda entra na campanha.
O Maltic consome
e perde tempo com ele.
Sabe quando você agenda
e já ultrapassou o tempo
que você pediu pra agendar?
Esse cara,
ele ainda entra no processamento.
Então, assim,
a primeira coisa que vocês fazem
pra diminuir tempo de campanha,
de rodar cron,
não precisa pagar.
É só desabilitar.
Deixa vermelhinho lá.
Coisas que vocês não usam.
Ah, Luiz,
a campanha de Natal.
Eu vejo muito Maltic
rodando campanha de Natal.
Assim,
não vai disparar e-mail pra ninguém,
mas você tá perdendo tempo ali.
Aí, pessoal,
a continha é bem simples.
Se eu tenho
seis segmentos,
cada um demora
dez segundos,
vai demorar
cinquenta segundos
pra rodar o último.
A hora que eu tenho
seis segmentos
e cada um demora
dez segundos,
eu nem sei quanto
alguém calcula pra mim aí.
Mas vai demorar
muito mais pra rodar.
Então,
o que eu vejo muito,
pessoal,
vocês que vão trabalhar
com consultoria,
vão trabalhar
ajudando as pessoas.
Quando a pessoa
reclama pra você,
assim,
Luiz,
tá lento.
Eu agendei o e-mail
pra sair
cinco e meia.
Ele foi sair
cinco e cinquenta.
Ou seja,
demorou vinte minutos
pra rodar esse e-mail.
Geralmente,
pessoal,
a primeira coisa
que eu olho,
vamos desabilitar
a coisa antiga.
Porque se chegou
a disparar o e-mail,
é porque não tem erro.
Se tivesse erro,
não disparava o e-mail.
Esse é um pensamento
que você tem que ter.
Se funcionou,
não tem erro.
Se demorou
pra funcionar,
significa que tem
coisa lá
que tá rodando
e não precisava mais rodar.
Você tá perdendo
tempo com ele.
Às vezes,
nem vai consumir
muita CPU,
nem vai consumir
muita memória,
mas vai consumir
a paciência de vocês.
E como a gente vive
hoje, pessoal,
o Maltic,
que eu falo pra vocês,
eu não sei se é
da minha bolha aqui,
mas as pessoas
estão cada vez
mais sensíveis
ao tempo.
Então,
ele não quer
esperar cinco minutos.
Ele quer que o negócio
rode logo.
Então,
a gente fala assim,
rodou a campanha hoje,
a campanha acabou hoje,
vai lá no final do dia
e desabilita.
Você tá ganhando tempo
com o seu Maltic.
tá?
Então,
assim,
é uma boa prática,
né,
que vocês,
eu tenho certeza
que vocês vão começar
a ter agora,
de, ó,
a campanha não precisa
mais da campanha,
desmarca ela.
Ah, não,
Luiz,
eu preciso ter
campanhas rodando,
não tem problema.
O problema maior
é tá rodando junto
coisas que não precisa
rodar.
Luiz,
eu,
eu desabilitei
as minhas campanhas,
eu tenho aqui
cem campanhas
e eu preciso
que as cem campanhas
rodem.
O Maltic também
tem maneiras
de fazer isso aí,
a gente vai ver também
daqui a pouco
que os parâmetros
pra isso daí.
Então, pessoal,
o Maltic,
ele,
ele ajuda a gente
nesse sentido,
como falei pra vocês,
né,
eu acho que quando eles
criaram lá,
eles não pensaram
nessa questão
de escalar,
mas ele é totalmente
escalável, né,
inclusive na questão
de você pegar um comando
e subdividir ele,
né,
então a melhor maneira
de você escalar o Maltic
é você usar aquela
famosa frase
dividir para conquistar,
né,
ia fazer a piada,
não vou fazer a piada não.
Então, assim,
essa questão,
lá, Luiz,
eu vou mandar e-mail
para 100 mil pessoas.
Como que o Maltic funciona?
Ele pega do primeiro
até o 100 mil.
Quanto tempo vai demorar
pro cara que é o 100 mil
receber esse e-mail?
Sendo que o Maltic
manda um por um
até chegar nele.
Né,
agora,
o que que eu posso fazer?
Eu posso criar
três comandos
e falar assim,
ó,
esse cara aqui roda
do 1 até o 30 mil,
esse do 30 mil e 1
até o 60 mil,
esse do 60 mil e 1
pra frente.
E ao mesmo tempo,
eu vou estar mandando e-mail
pra partes diferentes
da minha base de contatos.
Né,
isso aí que eu escalo.
Isso que a gente chama de escalar.
Então,
ao invés de eu estar
mandando um por um,
agora eu estou,
teoricamente,
mandando três ao mesmo tempo.
Eu vou dividir em três
o tempo que ia demorar
pro último cara
poder receber.
Então, pessoal,
entenda o seguinte,
no Maltic,
o último,
ele vai demorar,
porque o Maltic
vai percorrer todos.
Se você desligar,
você reduz esse caminho.
Ah, Luiz,
eu tenho 30 e-mails,
eu desabilitei 20,
então o Maltic vai,
esses 10,
mas entenda,
ele vai mandar o e-mail
que você criou agora,
é o último e-mail
que ele vai mandar,
ele vai passar por todos
os outros
até chegar nesse e-mail
que você criou agora, né?
Então, assim,
é importante ter essa noção,
tá, gente?
Que tudo que for recente
no Maltic,
ele processa por último.
É um comportamento
padrão dele.
Então, é bom a gente
sempre ficar atento
a isso daí.
Alguém tem alguma pergunta?
O custódio falou
que ia fazer a mesma piada
que eu.
O custódio,
eu sou vizinho
de Tremembé
aqui onde tem aquele
presídio que o pessoal
que corta o marido
fica, sabe?
Aí, por isso que eu falei
que ia fazer a piada
é melhor eu fazer,
porque...
Pessoal...
Ô, Luiz,
não faria mais sentido
o Maltic
processar primeiro
o que é mais recente
do que o que é mais antigo?
Olha, custódio,
a palavra sentido
é muito pesada.
É que assim,
pela ideia dele,
até é interessante
a ideia dos caras.
Eles falam assim,
eu vou rodar
de trás pra frente
porque, às vezes,
você configurou lá
um e-mail
de boas-vindas,
entendeu?
E, teoricamente,
esse e-mail de boas-vindas
tem que sair antes
da sua newsletter
que você acabou
de criar agora.
Então, eles consideram
que você criou
boas-vindas antes,
entendeu?
Então, assim,
faz um pouco
de sentido, né?
Mas eu queria
ter uma opção
no Maltic.
Como que você quer rodar?
Ah, eu quero rodar
em decrescente,
entendeu?
Então, eu quero que
primeiras coisas novas
rodem, né?
O ideal seria
ter essa opção, né?
Então, assim...
E outra, né?
Assim, outra coisa
importantíssima aqui,
pessoal,
o que o Sode falou, né?
Nessa sequência,
então, imagina que eu tenho
dez campanhas.
Então, o Maltic vai rodar
da primeira,
segunda,
terceira,
até chegar na décima.
Só que tem um problema aí.
Um problemão.
Se na quinta campanha
dá um erro,
ele para ali.
Ele não vai executar
a sexta,
nem a sétima,
nem a oitava.
Ele vai rodar
até a hora que dá um erro.
dá um erro,
ele para.
Então, se você tem
cem campanhas,
deu erro na primeira,
não roda nenhuma.
Então, assim,
por isso que é importante, né?
A gente entender
esse funcionamento,
porque quando você vai
pegar um Maltic
com problema,
a gente tem que ter
na cabeça, assim,
esse checklist,
vamos dizer assim, sabe?
Eu falei pra vocês,
não tá mandando e-mail,
vamos olhar a Chrome,
né?
O cara fala assim,
ó,
ô Luiz,
os meus segmentos aqui,
ó,
eu criei um segmento,
hoje,
e esse segmento
até agora não encheu.
Mas o de ontem encheu.
Então, você fala assim,
opa,
tá funcionando.
Ele parou no meio do caminho.
Então, assim,
você já começa a ter
uma ideia
de onde procurar.
Lembrando que, assim,
no Maltic,
no mundo do Maltic,
se der um erro
no meio do caminho,
ele vai optar
por parar o processamento.
Faz todo sentido, né?
Na programação,
a gente tem a questão
da atomicidade,
que diz o seguinte, né?
Assim,
é igual transação
de banco de dados, né?
Se ela não tiver 100% certa,
eu não vou rodar ela.
Entendeu?
Então,
o que o Maltic pensa?
Vai que
a campanha 5,
a campanha 5,
coloca o cara
na campanha 7.
Se a campanha 5
não rodou
e eu continuei,
vai dar pau
na campanha 7.
Entendeu?
Então, ele entende
que ele tem que rodar
em uma linha
e se alguma coisa
der errado,
ele para tudo.
Ele fala assim,
opa,
deu erro aqui,
eu não vou continuar
para que não dê
mais coisas erradas.
Faz todo sentido, né?
Então, assim,
é uma maneira
que ele foi bem polêmica, né?
Eu também acho
que deveria ter uma opção
lá do
o que você quer fazer.
Ah, eu quero que continue.
Deixa rodar.
Põe na mão de Deus.
Tinha que ter um botãozinho
assim, ó.
Põe na mão de Deus.
Então, assim,
travou?
Continua.
Vamos ver aqui,
vamos deixar quieto, né?
Mas o padrão dele é assim.
Então, pessoal,
é importante ter isso em mente.
Isso aqui é uma coisa
que, assim,
eu faço muito consultoria
para explicar sempre
as mesmas coisas, né?
As campanhas
são em ordem crescente.
Se der um problema em uma,
ele para.
E aí, pessoal,
existe uma
sequência não oficial
de em que ordem
eu devo rodar as coisas.
Não é regra, tá?
Gente, assim,
é um padrão
que ao longo do tempo
a gente encontrou
e a gente acaba
seguindo aqui na Power T,
que é a própria
como eu faço lá
o Docker oficial
que eu coloquei lá também,
porque daí, né?
Mas, assim,
eu primeiro rodo o segmento,
então, assim,
a primeira coisa que roda,
imagina assim,
virou a hora.
Primeira coisa
que a gente tem que rodar
é o segmento.
Por quê?
Porque como o segmento
é a base da campanha,
antes de rodar a campanha,
eu tenho que estar
com o meu segmento em dia.
Você concorda com isso daí?
Como é que eu vou rodar a campanha
se eu não terminei
de preencher o segmento?
Porque o segmento
é a base da campanha.
Então, eu primeiro
mexo em todos os meus segmentos.
A primeira cron
que eu vou rodar aqui
é o segmento.
Depois,
eu vou e rodo
o campanha Rebuild.
A gente vai ver
esses comandos
daqui a pouco aqui.
O campanha Rebuild
é uma cron do Malt
que tira e coloca
as pessoas das campanhas.
Então, em algum momento
a pessoa vai entrar
numa campanha,
é o Rebuild
que vai fazer isso,
e em algum momento
ela pode sair
de uma campanha.
É o Rebuild
que vai fazer isso.
Então,
quando você for calcular
o tempo de uma campanha,
entenda o seguinte,
eu vou ter que somar
o tempo do segmento,
mais o tempo do Rebuild,
mais o tempo
do Campanha Trigger,
que é o cara
que vai realmente
rodar a campanha.
Então,
eu tenho que esperar
três comandos
rodarem
para que aquela campanha
funcione.
Então,
assim,
ele é feito
dessa maneira
para que possa escalar,
mas se você colocar
dez minutos em casa,
vai demorar meia hora
para rodar a campanha
para o cara,
porque ele vai esperar
dez minutos
para rodar o segmento,
dez minutos
para poder rodar o Rebuild,
mais dez minutos
para poder rodar
o Trigger.
Então,
é importante também
ter essa noção
de como que o Malt
que lida
com esses comandos aí.
Nessa ordem,
é o ideal.
Então,
eu atualizo o segmento,
eu vejo quem entrou
e quem saiu do segmento,
eu atualizo a campanha
com o Rebuild,
vejo quem entrou
e quem saiu da campanha,
e aí sim,
eu vou lá
e executo a campanha,
rodo os comandos dela.
Depois disso aí,
eu vou rodar
a fila de e-mail,
que a gente chama
de Broadcast.
Então,
o Malt,
quando você agenda
um e-mail de Broadcast
no Malt,
o Chrome vai começar
a executar aquele e-mail
assim que chegar na hora
que você marcou
para que aquele e-mail
seja enviado.
Eu também faço isso
depois do segmento.
Por quê?
Porque o Broadcast
depende do segmento.
Então,
campanha e Broadcast
dependem do segmento.
Então,
a gente roda
primeiro o segmento.
Aqui também
tem um caso
que antigamente
a gente usava,
eu coloquei aqui
a fim de documentação,
que é o Caixa Monitorada.
é um recurso
que a ideia é muito boa,
mas dá muito problema.
Porque quando a pessoa
responder um e-mail
para você,
o Malt
pode executar
alguma coisa.
Você já viu, né,
essa questão
de ter lá a opção
de caso
a pessoa responda.
O problema,
pessoal,
é que assim,
não existe
um padrão
universal
para registrar
esse tipo de resposta.
Existe padrão
para formato de e-mail,
mas não tem padrão
para resposta.
Então,
nem toda resposta
o Malt
é capaz de saber
que aquela resposta,
aquele e-mail
é uma resposta
àquele e-mail.
O Gmail,
por exemplo,
que é o provedor
mais popular,
ele modifica
os cabeçalhos
do e-mail.
Então,
quando você manda
o e-mail
e a pessoa responde,
ele vem diferente,
o Malt
não consegue
de lá identificar.
Então,
assim,
funciona?
Funciona,
mas vai ter vários casos
que não vai funcionar.
Então,
eu prefiro,
invento um negócio
com a penha,
eu prefiro não usar.
Entendeu?
Essa questão
de Caixa Monitorada.
Mas tem um comando
que fica processando
isso daí.
Isso daí,
desculpa.
Um outro comando
também que é importante
e também acabou
ficando em desuso
é o que baixa
lá o banquinho
do MaxMind
e processa
a geolocalização.
Então,
quando a Rose
abre o e-mail,
o Malt
pega o IP
da Rose,
vai nesse banco
de dados
e fala assim,
esse IP
aqui é de onde?
Esse IP
aqui é de São Paulo.
Ele vai lá na Rose
e atualiza
o contato da Rose
e fala assim,
olha,
a Rose está em São Paulo.
nem sei se São Paulo
que a Rose está,
mas dando só um exemplo
da gente.
Então,
assim,
essa que é a ideia
desse comando
de alocalização.
O problema
desse comando aí,
ele ficou defasado
porque demora
muito
para o MaxMind
atualizar o banco
de dados dele.
Eu acho que são
sete dias.
Então,
quem mora em São Paulo,
por exemplo,
você entrou no viaduto,
você está num túnel.
Você entrou no túnel,
está com o IP.
Você saiu do túnel,
você está com outro IP.
já é outra torre
que está te dando
o IP.
Então,
assim,
num país como o nosso
que toda hora
fica mudando de IP,
eu moro no interior
de São Paulo.
Aqui onde eu moro,
o IP é praticamente fixo.
Onde eu estou agora
aqui,
eu estou com o IP fixo.
Mas assim,
na minha cidade,
não tem tanta pessoa
para ficar roteando
IP para elas.
Então,
acaba que aqui
o IP não muda muito.
Mas quem mora
em cidade grande,
o IP muda muito.
preferir você usar,
por exemplo,
um IP stack,
algum outro serviço,
o mouse tem opção
para usar ele,
que pega em tempo real
a geolocalização.
Então,
quem precisa
de geolocalização,
o mouse que hoje
tem soluções melhores.
Essa daqui acabou
que ficou mais defasada.
E o mouse também
tem um comando
que vai dar uma faxina
no seu banco.
Ele vai dar um grau
ali no banco de análise.
Também vai ver
esse comando aqui.
É bom até,
às vezes,
nem colocar ele na Chrome.
Eu coloco,
mas é bom não pôr na Chrome
dependendo do tamanho
do seu Maltic,
porque ele pode
ficar pisando
no seu banco ali.
Mas ele vai apagar
tudo o que ele considerar
que é lixo.
Então,
ajuda bastante
no desempenho do Maltic
você rodar aí
de tempos em tempos
esses comandos aí.
Tá bom?
Pessoal,
alguém tem algum comentário
aqui em relação
aos comandos?
Alguma dúvida aqui
em relação
à ordem dos comandos?
Ao modo como
os comandos funcionam?
Antes de a gente
entrar aqui mesmo
nos comandos?
Ô, Luiz.
Oi.
Olhando para essa sequência
eu me lembrei
de um caso
de uma lista
que eu me escrevi
uma vez
numa landing page
de um cidadão.
Eu nem lembro
quem era,
mas eu lembro
que eu vi
que era Maltic
que ele usava
como ferramenta
de automação.
E quando eu entrei
na lista dele
eu recebi
o e-mail
quase que instantâneo
a primeira vez
eu acho que eu devo
ter pegado
naquele momento
que estava processando
aí eu peguei
e me escrevi
com outro e-mail
para ver
se era verdade
o meu pensamento
e não
o e-mail chegou
instantâneo
de novo.
Esse cara
pelo jeito
ele não seguia
essa ordem
é que assim
se ele usava
o formulário
do Maltic
se você for
usar um formulário
autônomo
a gente vai ter
aula de formulário
se eu mandar
o e-mail
pelo formulário
autônomo
tem uma ação
lá no formulário
que é enviar e-mail
aquele ali
sai na hora
ele não passa
por fila
é o próprio
formulário
que o Roque
manda o e-mail
ele não
ele não
ele não
precisa da Chrome
agora se for
um formulário
de campanha
ou eu ter que
esperar um segmento
aí vai demorar mesmo
eu uso mais
formulário de campanha
é porque daí
ele passa
ele vai pular
o rebuild
então a pessoa
preencher o formulário
ela cai na campanha
mas vai ter que esperar
rodar a campanha
entendeu
se você usa o autônomo
o que a gente faz
ele fala assim
o autônomo é o seguinte
aquele obrigado
primeiro obrigado
lá você manda
pelo formulário mesmo
entendeu
o form já processa
na hora
aquele e-mail
ali pra você
e aí você marca
uma tag no cara
e aí o cara
entra no segmento
entra na campanha
mas ali
pode demorar
o que não pode demorar
é o obrigado
vamos dizer assim
ou então ali
o e-book dele
não faz o time
então assim
essa que é
essa que é a questão
o Maltic
ele tem esses dois formatos
pra ajudar mesmo nisso
mas tem um outro comando
que eu vou te mostrar
depois aqui também
que é o kickoff
é um comando
é um truquezinho
que o Maltic
criou no Maltic 3
que ele deixa você rodar
o primeiro evento
de uma campanha
e aí a gente põe
pra rodar de um em um minuto
da Power Tick
que a gente roda ele
de um em um minuto
então ele não é pesado
então dá pra rodar ele
loucamente ali
pra poder rodar
ainda ajudaria
no seu caso também
do seu e-mail
de formulário
do seu formulário
aí também
entendeu?
aqui ó
o Gerson comentou que
em alguns casos
moveu os leads
de um segmento
com um filtro
pra um segmento
sem filtro
compradores de um evento
exatamente
viu
Gerson
isso aqui é fantástico
Gerson
é o seguinte
tem segmento
que ele é
praticamente estático
assim
não que ele não
vai ser modificado
mas só vai entrar
a pessoa nele
nesse caso
se você usar filtro
ele vai processar
o segmento
não tem ninguém
processa
não tem ninguém
ele processa
não tem ninguém
se você não põe
filtro
o Maltic
não processa ele
e o que o pessoal faz
o pessoal
é justamente
o que você falou
o pessoal
pega uma campanha
roda uma campanha
que só vai pôr o cara
no segmento
ou um formulário mesmo
um formulário
assim que a pessoa
preenche o formulário
na própria ação
do formulário
é pôr o cara
no segmento
ou então
por API
então é isso
mesmo que você falou
você consegue
olhar o seu segmento
e você fala
putz
esse segmento aqui
ele é praticamente estável
de vez em quando
que eu vou inserir
um contato nele
se você conseguir
adicionar diretamente
o contato nele
ele não usar um filtro
você também ganha um bom tempo
aí na hora de executar
seus comandos do Maltic
é uma ideia
é uma ideia
um pouco mais avançada
o Gersh
mas está no caminho certo
isso aí assim
isso aí é um
que tem Maltic grande
é praticamente
obrigatório
usar esse conceito
a gente só usa
segmento dinâmico
assim mesmo
em alguns casos
entendeu
Maltic grande
é nesse mesmo modo
que você falou aí
certinho a sua ideia
então pessoal
a primeira cron
que a gente roda
é essa daqui
esse comandinho aqui
PHP
BIM
Console
Maltic
segmentos
update
eu tenho um Maltic
aberto aqui
deixa eu rodar
para vocês verem aqui
PHP
BIM
Console
Maltic
segmentos
update
o Maltic
tem um truque
que alguns comandos
você pode usar
só a primeira letra dele
e ele vai entender
então eu não preciso
escrever
Maltic
segmentos
update
se eu pôr
M de Maltic
S de segmento
U de update
ele entende também
então ele está espertinho
agora
ele consegue entender
isso aí para a gente
esse comandinho aqui
assim que eu apertar
enter aqui
por exemplo
eu tenho
esse Maltic
pouco segmento
ele vai rodar
pode ver
ele não tinha
nenhuma mudança
em nenhum segmento
que eu tenho aqui
então eu tenho aqui
alguns segmentos
ele mostra
nenhum contato
foi adicionado
nenhum contato
foi removido
e vocês viram
que ele rodou rapidinho
porque é uma base
pequena
porque não tinha
modificação
no contato
agora o problema
é que assim
quando eu ponho
um montão
de segmento
um montão
de filtro
e está toda hora
entrando gente
saindo gente
aí começa a ficar
complicada a coisa
você vai ver
que o seu Maltic
provavelmente
vai demorar muito
para rodar esse comando
aqui
então o que eu faço
gente
assim
eu gosto muito
de usar listinha
de tarefa
eu crio
uma tarefinha
para mim
porque uma vez
por mês
eu abro aqui
o Maltic
e eu sempre aconselho
isso com a consultoria
também
eu falo assim
custódio
vai lá
e roda esse comando
na mão
uma vez por mês
e vê aí
o quanto tempo
que demora
para rodar
ali você identifica
que o segmento
2
por exemplo
demorou 10 minutos
e todos os outros
demorou 5 segundos
para rodar
você fala assim
nossa
o que eu faço
desabilito
crio o outro
será que esse segmento
é importante mesmo
para mim
é só ter uma tarefinha
gente
um cuidado
com o Maltic
o Maltic
ele precisa
assim
de um
um cuidado
a mais
essa vistoria
vamos chamar assim
essa auditoria
que você faz
no seu Maltic
de vir aqui na mão
e rodar os comandos
ajuda a resolver
boa parte do problema
e o melhor
ajuda até
a você não ter problema
então se você
viu aqui
que ele começou
a rodar
e parou
no segmento
específico
ele vai mostrar ali
construindo
o segmento 6
ele pode ficar ali
você fala
eita
com problema
no 6
porque era
para ser rápido
e ele mostra
um progresso
para vocês
na tela
olha
estou pôr no 10
estou pôr no 100
estou pôr no 200
estou pôr no 300
se ficar parado
esse número
alguma coisa está errada
então esse segmento aí
você tem que anotar
no caderninho seu
e eu olho
com o meu bloquinho
de nota
aqui
eu vou lá
e anoto
olha
o segmento 50
aqui do Maltic
do custódio
ele está com problema
já manda lá
e-mail para o custódio
dá uma olhadinha
no seu segmento 50
porque
ele está demorando muito
está atrasando
todos os outros
e pode gerar um problema
para você
recomendo que você
refaça ele
ou crie outro
não sei
então assim
é um pequeno detalhe
pessoal
de você abrir o Maltic
e rodar esses comandos
que ajuda você
a ter um diagnóstico
o Tiago
perguntou
o Tiago Lourenço
perguntou
como que a gente
identifica
esses problemas aí
esse aqui
é uma maneira
Tiago
é você vir aqui
e rodar na mão
se o Maltic
está com erro
vai ficar vermelhão
gritando na tela
o erro
se tiver algum erro
de data
se quebrou alguma coisa
no seu Maltic
na hora que você
for rodar o comando
aqui
ele vai pegar
deixa eu rodar
um comando errado
para vocês
ver como é que fica
o erro ali
olha lá
ele dá
se aparecer
uma telinha vermelha
significa que
alguma coisa
deu erro
é só você ver
em qual segmento
que foi
então ele vai colocar
aqui ó
segmento 3
na hora que ele for rodar
se ele rodou
e deu certo
ele põe essas linhas
aqui embaixo
adicionei X
removi X
se na hora de rodar
o 3
der um erro
ele vai pôr o erro
que é tudo em vermelho
para vocês
então sim
esse aqui Tiago
é o melhor diagnóstico
é a melhor maneira
que tem de você ver
isso daí
o Carlos perguntou
como que eu chego
nessa tela
aí cara
é o seguinte
cada provedor
que você usa
cara
vai ter um jeito
se você usa
Docker
tem uma maneira
de rodar isso daqui
se você está
na Marroche
tem uma maneira
se você fez
no DigitalOcean
sem Docker
é de uma maneira
se você usa
o Agius Cloud
é uma outra maneira
então assim
cada provedor
vai ter a sua documentação
de como é que funciona
aqui na PowerTik
o Carlos
a gente tem um movimento
até um dos motivos
de eu assumir lá
faz 4 anos
que eu gerencio
o Docker oficial
do Maltic
é justamente
a gente padronizar
o ambiente
porque hoje
cada um
meio que puxa
o sardinho
para um lado
então eu pensei assim
ao invés de eu montar
um da PowerTik
eu vou
pedir permissão
para eles
para eu poder
gerenciar lá
o oficial deles
que pelo menos
eu consigo
ter uma
ajudar na padronização
porque como eu faço
manutenção
e eu acabo trabalhando
com o Maltic
dos outros
às vezes
estando nesse ambiente
aqui
ele está totalmente
padronizado
então
qualquer consultor
vai saber
como é que funciona
o MalticDocker
que ele é um padrão
hoje
o problema
é quando você
não usa o MalticDocker
aí meu amigo
tem que ver
qual o usuário
que é
aqui por exemplo
eu coloquei aqui
www.data
no MalticDocker
eu sempre tenho
que escrever
isso daqui
sudo-u
eu estou rodando
esse comando aqui
usando esse usuário
aqui
se eu não
colocar esse comandinho
aqui na frente
ou rodar
só o comandão direto
eu estou como root
eu vou mudar
a permissão
dos arquivos
mudando a permissão
dos arquivos
eu quebro
meu cache
todo mundo
que já viu
alguém falar
ah problema
no cache
uma das coisas
que causa problema
no cache
é você rodar
comando
com um usuário
diferente
daquele que o
servidor web
precisa
então o meu
servidor web
ele precisa
que seja
todos os arquivos
sejam
do dono
www.data
então toda vez
que eu rodo
um comando
eu rodo
o comando
dizendo que eu quero
que rode esse comando
com o dono
da da da
então eu não mudo
o dono do arquivo
isso aí pessoal
são detalhes
mas que
assim
nossa
mas quebra muito
mal de por aí
muito mal de por aí
quem instala
por exemplo
Bitnami
o Bitnami
teve uma época
que os arquivos
eram de um usuário
Ancno
então não tinha dono
você tinha que
fazer uma gambiarra
para poder rodar
no Agile Cloud
é um outro padrão
quem instala
pelo Amazon
pelo Amazon
Marketplace
é outro padrão
no Docker
vai ser sempre o mesmo
no Docker
a maioria
vai usar
o dono
da data
eu uso o arquivo
nessa pasta aqui
mas assim
aí o Carlos
vê quem instalou
para você
e aqui pessoal
é uma outra dica
que eu dou para vocês também
aqui na PowerTik
por exemplo
nosso Maltic
é gerenciado
então assim
os nossos robozinhos
gerenciam isso daqui
quem quiser mudar
alguma coisa aqui
fala com a Sara
e a Sara vai lá
muda
ou então eu vou lá
e mudo
ó gente
eu vou mudar aqui
para vocês
justamente porque
vocês não tem
esse trabalho aqui
mas caso alguém
instale o Maltic
para vocês
vocês tem que pedir
duas coisas para esse cara
quem que é o usuário
o nome do usuário
dono dos arquivos
e aonde que ele instalou
o Maltic
o caminho
no meu caso aqui
ó o caminho é
barra var
www
html
essa pastinha aqui
ó
essa pastinha
é onde estão
os arquivos do meu Maltic
então eu tenho que rodar
esse comando
nessa pastinha aqui
então assim
sempre que você pedir
para instalar isso daí
é
ó
ah Luiz
eu peguei um consultor
aqui
ele configurou o Maltic
para mim
manda um e-mail
para ele
um e-mail
e falar
migão
é
duas informações aqui
ó
o usuário
e a pasta
sem isso pessoal
vai ser difícil
até você chegar aqui
entendeu
então assim
são pequenos detalhes
que a gente
trabalha com consultoria
às vezes assim
no meu caso aqui
né
quando a pessoa pede
uma consultoria
no ambiente
que não é docker
hoje em dia
a gente praticamente
não faz
né
mas quando a gente faz
eu
retorno no relatório
isso daí
eu monto um Google Docs
lá e retorno
olha
seu Maltic é esse
está nessa versão
usuário é esse daqui
eu até ponho lá
uns exemplos de comandinho
para o cara poder rodar
então assim
quem for trabalhar
com consultoria
a gente sempre
acaba indo
para o caminho
de falar assim
ó
eu uso o docker
entendeu
pelo docker
você tem diversos
instaladores por aí
né
mas assim
pelo docker
você vai ter um problema
que é saber
gerenciar o docker
né
o problema do Maltic
é que assim
apesar de existir
o Maltic docker
o Maltic
acaba tendo
que ter uma manutenção
então se a pessoa
não entende
de manutenção
não adianta
ela nem usar o docker
ela vai ter que fazer
manutenção do mesmo jeito
então assim
com o docker
sem docker
o problema continua
o N2N
Metabase
e outros sistemas
eles já se
se viram sozinhos
né
tem um outro tipo
de setup
então acaba
que o fato
de usar o docker
resolve 100%
do problema
no Maltic
infelizmente não
Maltic
Wordpress
também não é assim
diversos sistemas
não são assim
tá gente
eles precisam mesmo
de um técnico
né
o Maltic
é um
que precisa de um técnico
o Carlos perguntou
se eu vou ensinar
a instalar
no
então
Carlos
esse instalador
que você usa
do N2N
a gente está desenvolvendo
aqui um upgrade
para que você possa
instalar também
um Maltic
o N2N
o MongoDB
que vai ser material
do curso
e um Metabase
então até o final
do curso
a gente vai estar
disponibilizado
para todo mundo
que é aluno
esses instaladores
entendeu
todos usando
docker
tudo né
mas eu foquei
primeiro no curso
e não no instalador
porque
é que eu falei
pra você
assim ó
usar o Maltic
todo mundo vai usar
fazer a manutenção
do Maltic
cara
10% vai fazer
então eu falei
então eu vou
na ONG
todo mundo interessa
que é usar
conhecer as ferramentas
depois a gente faz
uma aula extra
eu faço
que nem eu fiz
o N2N
eu fiz o instalador
gravei um cursinho
ensinando ele
poder usar
mas o foco maior
aqui é a gente
usar ele
mas vai ter
o instalador
e vai ter a aula extra
de como que instala
como que instala
e como que faz
a manutenção
do N2N
eu mostrei
como atualiza
tudo né
mas assim
o foco principal
agora é a gente
usar a ferramenta
porque instalar
cara
ou você já tem
instalado
ou é muito fácil
conseguir o Maltic
hoje instalado
também
mas assim
tem alguns detalhes
que a gente tem
que ficar atento
quando você for pedir
para alguém
vir instalar
para você
aonde está o Maltic
em que pasta
está o Maltic
e qual é o usuário
que é dono
dos arquivos
aí pessoal
então aqui
o Luiz
Oi
pode falar
aí
por exemplo
eu instalei o meu
né
aí
como que eu sei
que ele vai estar certo
então
é assim
Rosé
por isso que eu falo
que é bom
de usar o Docker
porque assim
a gente tem que ver
os parâmetros
que usou
para configurar
o server web
os parâmetros
que usaram
para configurar o PHP
como que instalou a Chrome
qual que é o usuário
que roda o Maltic
quando você usa o Docker
todo mundo
usa a mesma coisa
então o meu é igual ao seu
o Docker
ele é um padrão mesmo
como se fosse um CD
todo mundo roda
a mesma música
agora
quando a gente
quando a gente
faz fora desse mundo
é como se fosse um cover
então o refrão aqui
é diferente
a abertura ali
é outra
entendeu
então assim
até para a gente
diagnosticar um problema
é mais complicado
porque
por exemplo
aqui no Docker
o padrão do Docker
para quando roda no console
é qualquer erro do PHP
ser escrito no log
qualquer erro
então assim
o log de quem usa Docker
tem muito mais informação
do que o log
de quem não usa Docker
então assim
às vezes
no Maltic
não está com Docker
e não está configurado
por PHP
exibir todo tipo de erro
um errinho de cálculo
um errinho de data
não aparece no log
porque configuraram
para não mostrar aquilo
então assim
até para eu identificar
que tem uma data errada
nesse cenário
é mais difícil
para você ver como é
então assim
porque a gente fala assim
vamos usar o padrão
porque assim
a gente consegue
como é que eu vou dizer
para você assim
todo mundo que for trabalhar
eu consigo gravar um curso
eu posso montar um manual
hoje não tem como ter um manual
você já percebeu
que não tem livro de Maltic
o Rodrigo está escrevendo
um livro de Maltic
mas não tem livro de Maltic
por que que não tem
porque cada um
é um lugar diferente
assim
não tem um padrão
existe o Docker
nem quase vídeo
assim
não tem
tem pouco
assim
é assim
cada um faz de um jeito
entendeu
é o mesmo
que eu falei
são vícios
que vieram do WordPress
cada provedor
que você for rodar
o WordPress
também tem uma configuração
a vantagem do WordPress
é que ele é independente disso
o Maltic não
o Maltic é dependente disso
então para o Maltic
é uma desvantagem
eu tenho que ir lá
e rodar um comandinho
no WordPress
eu não rodo o comandinho nele
mas no Maltic
eu tenho que vir aqui
e rodar
no Maltic
eu tenho que ver
a permissão do arquivo
então nossa
a gente acaba usando
eu acho que o meu
está em Docker
não tem
mas
aí
bom
eu acho que durante o curso
a gente vai vendo
o que
porque eu não lembro
de ter feito essas configurações
de Chrome
nem nada
sim
e assim
cada um
faz um jeito
o bom do Docker
que assim
até o cara
perguntou o que é o Docker
o Docker
o cara diz assim
existem diversas maneiras
de eu poder
configurar um servidor
então assim
e esse é o problema
eu tenho uma visão
de como configurar
a Rose
pode ter outra
o custódio
pode ter outra
quando você usa o Docker
a gente usa
a visão oficial
da empresa
então a visão
oficial do mount
que o servidor
tem que ser dessa maneira
então sim
eu não estou
aí eu vou lá
e vejo manual
a Rose
vê o mesmo manual
que eu
custódio
vê o mesmo manual
que eu
todo mundo sabe
onde está
configurado
quando eu faço
do meu jeito
e eu não faço
o meu manual
quando a Rose
pega esse mount
para poder mexer
ela fala assim
nossa
o que o Luiz fez aqui
o Luiz está rodando
no usuário Luiz
a Chrome
ele pôs aonde
a Chrome
ele pôs a Chrome
no arquivo
ele pôs a Chrome
no usuário
a Chrome está salvo
no usuário
como que eu edito ela
então assim
o Docker
o que ele faz
ele padroniza
toda essa bagunça
é uma bagunça mesmo
o termo que eles usam
é bagunça
é o mess
ele pega toda aquela bagunça
que cada um faz
do seu jeito
e fala assim
a gente
a partir de agora
é essa receitinha aqui
então vai todo mundo
seguir a mesma receita
em todos os mautics
o Docker mautics
ele tem milhões de downloads
então assim
todos esses milhões
de mautics
todos estão iguais
literalmente iguais
com a mesma configuração
com os mesmos usuários
as mesmas pastas
tudo igualzinho
então assim
aí facilita a vida
de quem vai fazer a manutenção
e até mesmo
quem não é técnico
e quer dar uma fuçada
é mais fácil
para poder aprender também
porque você fala assim
nossa cara
eu vi um vídeo
do cara no YouTube
mexendo no Docker
e o meu é igual ao dele
o problema é que se você
for no YouTube
e achar um vídeo
com certeza
não é igual ao seu
aí bagunça tudo
porque aqui
eu estou usando o Portainer
e acessando o SSH
por aqui
na maioria das vezes
você tem que acessar o SSH
pelo PUT
então assim
eu não estou usando
nem o mesmo sistema
para poder acessar o SSH
entendeu
então assim
a ideia do Docker
é criar um padrão
para tudo
aqui na PowerTica
a gente tem essa missão
os nossos todos
rodam em Docker
e a gente sempre
instala em Docker também
a ideia de ter um instalador
futuramente
é a gente padronizar
ter uma
maneira mais simples
de você poder instalar
o Maltic
mas também ter uma maneira
de fazer a manutenção
a gente ter um instalador
antes da pandemia
na pandemia
a gente tirou ele
porque a pandemia
mudou muito o mercado
e acabou que não
não deu certo mais
mas assim
ajuda muito
esse meu instalador
teve mais de mil
instalações
então assim
acabou que foi um
foi um sucesso
para a gente
mas
eu não tinha curso
na época
eu não tinha uma
plataforma
era tudo muito
remendado
hoje que a gente
montou a plataforma
eu consigo ter mais controle
quem instalou o N2N
viu que
ele mostra as etapas
que você está instalando
se der algum erro ali
eu consigo saber
em qual etapa
que deu erro
então gente
está montando
essa maneira
de fazer
uma maneira
simples
para vocês
poderem fazer
e que vai instalar
um Maltic
padronizado
sem invenção
nenhuma
nossa
e que assim
ah Luiz
eu não quero que você mexa
eu quero que o outro
fulano mexa
beleza
eu tenho a consciência
que assim
está seguindo um padrão
ali
aquele cara com certeza
sabe o padrão que é
então assim
a gente tem que lidar
com muita coisa
sabe o Rosa
para poder
lançar um sistema
o Maltic
é um pouquinho
mais complicado
mas a gente vai conseguir
vencer essa batalha
que nem a gente conseguiu
vencer com o N2N
o meu instalador
do N2N
o primeiro cara
que instalou
o meu N2N
lá pelo meu instalador
foi o Jan Ober
que é o fundador
do N2N
porque não pode
ter instalador
do N2N
eu brigamos muito
lá com ele
e ele falou assim
beleza
deixa eu ver
como é que é
então assim
o primeiro teste real
que eu tive
foi do inventor
do negócio
você imagina
com o Fiqueiro
não dormi
nossa
eu fiquei desesperado
aqui assim
deu soa dor
em mim
mas ele instalou
gostou
ele permitiu
que a gente fizesse
porque ele é fechado
só para quem é aluno
ele não é aberto
mas assim
eu quero ter o mesmo esquema
com o Maltic
eu quero pegar o Maltic
e qualquer pessoa
consiga instalar
e na hora que for rodar
um comando
na hora que for fazer
uma atualização
eu não tenho nada
inventado ali
a ideia é usar
o máximo possível
de padrão
para poder fazer isso
para sair um pouco
desse problema
de cada um
ser de um jeito
aqui pessoal
deixa eu só mostrar
mais umas coisas
para vocês
em relação aos comandos
deixa eu limpar
aqui a minha tela
aqui ó
se eu rodar esse comando
ele vai rodar o comando
para mim
se eu apertar aqui
um traço H
para quem gosta
de fuçar
lembra que eu falei
para vocês
sempre tem o manualzinho
para a gente poder ver
esse traço H
no comando
é o manual dele
e aqui que está
a maior parte
do segredo do Maltic
boa parte
do segredo do Maltic
está aqui ó
isso aqui
não está documentado
no Maltic
não tem isso aqui
lá na documentação
no Maltic
mas tem aqui
no traço H
do comando
então uma dica
de ouro
para vocês aí
aqui ele fala
eu tenho diversos
parâmetros aqui
que permitem
que eu customize
o modo como a Chrome
funciona
isso aqui
é a base
para eu poder
escalar o Maltic
então quando eu
venho aqui
por exemplo
por padrão
aqui ele fala
padrão 300
ele vai pegar
imagina que eu tenho
uma base
de 100 mil contatos
ele vai pegar
300 contatos
na minha base
processa
pega 300
processa
pega 300
processa
às vezes
você tem uma máquina
boa
você tem várias CPUs
você vai ter
várias
bastante memória
você fala
Luiz
de 300 em 300
até rodar 100 mil
vai ficar uma hora
rodando isso daqui
e às vezes fica
você pode vir aqui
e mudar
traço B
1000
então ele vai pegar
de 1000 em 1000
ao invés de pegar
de 300 em 300
demorar uma vida
para poder rodar isso daí
ele vai pegar de 1000 em 1000
só de passar
um parâmetro
para o comando
então é muito bom
conhecer isso aqui
pessoal
essa
inclusive eu estou
montando um manual
da Chrome
onde eu vou
debulhar
vai fazer parte
da Universidade de Maltic
também
onde eu vou pegar
Chrome
assim
eu tenho esse artigo
aqui do nosso site
que é o artigo
nosso mais acessado
mas aqui
tem bastante coisa
mas não tem tudo
a ideia é
eu ter esse material
até para poder usar
como
eu tenho que fazer
o meu também
tem que pagar
o leito das crianças
tem dois fios
agora para cuidar
vou fazer um esqueminha
para a pessoa
poder vir aqui
e baixar
esse ebook
sabe
das Chrome
onde a gente vai
mostrar
todos os parâmetros
então aqui por exemplo
no Maltic
muito grande
e o Maltic
que tem a máquina
para rodar
eu posso vir aqui
e falar assim
olha
roda 3
em vez de pegar
300 contatos por vez
pega mil
pega 5 mil
5 mil é muito
mas
2 mil
já fiz com 2 mil
rodar com 2 em 2 mil
a CPU
fica lá no 100%
mas roda
entendeu
você consegue
ganhar tempo
de processamento ali
aqui pessoal
esse também é legal
porque aqui
você fala
aqui ó
esse traço M
eu não vou mostrar todos
mas eu vou mostrar
só os principais aqui
o traço M
o que ele faz
é quantos contatos
você quer processar
na execução
então olha só
por padrão
ele pega todos
então eu tenho
100 mil contatos
na minha base
ele vai precisar
100 mil contatos
na minha base
eu posso vir aqui
e falar
eu quero que essa lista
aqui ó
só tenha ali
os top 50
então eu posso
rodar com
traço M50
os meus segmentos
vão ter no máximo
50 contatos
então eu consigo limitar
o número de pessoas
que vão entrar ali
então sim
são maneiras
que a gente tem
de trabalhar
com o Maltic
vai ter algum caso
que isso aí
precisa ser desse jeito
então sim
é uma maneira interessante
da gente
como eu digo assim
manipular o padrão
do Maltic
aqui pela Chrome
nesses parâmetros
da Chrome
você tem uma infinidade
de opções
o Maltic
por si só já tem
aqui eu tenho mais ainda
mais opções ainda
e aí pessoal
aqui tem mais uma opção
que eu posso especificar
no traço I
então ficaria assim
por exemplo
segmento PD
traço I
então eu ponho lá
acho que 5
aqui tem segmento 5
olha lá
se eu pôr
traço I
espaço 5
eu só vou rodar
um segmento 5
não vou rodar
todos os outros
então sim
é mais uma maneira
que você tem
de você poder pegar
um segmento específico
e rodar ele
ali ao longo do dia
um segmento
que você quer rodar
ah Luiz
eu vou rodar
os meus segmentos
10, 10 minutos
mas esse segmento
número 5
eu quero rodar ele
de 1 em 1 minuto
então é perfeitamente
possível que aconteça isso
então pessoal
nas crons
todas as crons
elas tem
esse manualzinho aqui
e aqui ó
tem uma cron
que compensa
que eu vou mostrar
pra vocês
que é o
campaign trigger
deixa eu rodar
pra vocês verem
esse MCT
aqui né
o Maltic
campaign trigger
essa cron
aqui
ela é responsável
por executar
a campanha
só que ela também
tem truquezinhos
aqui ó
se eu apertar
o traço H
eu vou ver
o que o Maltic
permite que eu faça
com essa campanha
e aqui também
tá a outra
a outra parte
a outra magia
do Maltic
né
eu posso por exemplo
passar uma ID
um ID de uma campanha
então eu posso vir aqui
deixa eu ver
ele rodou umas campanhas
aqui ó
campanha 4
traço
e
4
só rodei a campanha 4
aí pessoal
lembra que eu falei
pra vocês
que o Maltic
ele permite
que você escale
imagina
que essa campanha
4 aqui
seja uma campanha
gigante
um Maltic
com um milhão
de contatos
e ela vai rodar
muita coisa
eu posso configurar
uma máquina
só pra rodar ela
só pra rodar
a campanha 4
então assim
ela não atrapalharia
as outras
né
essa campanha 4
vai rodar de hora
em hora
nesse Maltic
vai sobrecarregar
esse Maltic
mas o restante inteiro
outras crons
o segmento
tá numa máquina
de boinha
então eu jogo
o problema
terceiriza o problema
joga o problema
pra outra máquina
então o Maltic
permite que você
customize até mesmo
desse modo
aqui as campanhas
e aqui ó
ele tem algumas
outras opções
interessantes
não
é
contact ID
aqui por exemplo
aqui ó
min contact ID
e o max contact ID
isso aqui serve
pra eu poder
processar
só uma faixa
do meu Maltic
só uma
uma área
dos meus contatos
geralmente
a gente configura
um ajuste mais fino
assim
em Maltic
que quer fazer
um aquecimento
de IP
por exemplo
então ó
vamos trabalhar
com uma parte
da base
então se você tem lá
100 mil contatos
vamos configurar
as suas crons
pra que só trabalhe
com 30 mil contatos
então
por mais que ele tenha
100 mil
a cron
só processa
uma parte
da base dele
pra poder fazer
um aquecimento
de IP
ou então
como falei pra vocês
lá no Fargate
que eu vou criando
máquinas
pra rodar as coisas
eu posso vir aqui ó
usando o max threads
e o thread ID
e falar assim ó
Maltic
lembra que eu falei pra vocês
que o Maltic
não deixa rodar
o mesmo comando
mais de uma vez
então se eu tô rodando
esse comando aqui ó
Maltic campaign trigger
e ele demorar meia hora
nessa meia hora
eu não consigo rodar
rodar outro
campaign trigger
o Maltic
não tá rodando já
não vai rodar agora não
só que
ele tem
esse comando
especificamente aqui ó
ele tem esse cara aqui ó
max threads
e o thread ID
então eu posso pegar
esse comando aí
e falar assim
Maltic
eu vou rodar as campanhas
em 10 threads
ou seja
10 comandos
paralelos rodando
e aí a hora que eu for
configurar cada um deles
eu falo ó
esse aqui é o comando
1, 2, 3, 4, 5
até o décimo
então eu ponho o total
e eu especifico depois
cada um deles
isso aqui eu posso
pôr em cada um
numa máquina
então quando você
pensar assim
nossa Luiz
como é que funciona
o Maltic
com 5 milhões
de contatos
cara
é um 5 milhões
5 máquinas
cada máquina
rodando 1 milhão
pode ser certeza
e aí eu falo
eu configuro o Maltic
olha o Maltic
essa máquina aqui ó
ele é a thread
número 5
ou seja
ele vai pegar
a quinta parte
da execução
dessa campanha aí
isso aqui pessoal
é o que faz
com que a gente
possa escalar o Maltic
né
de uma maneira
que eu consiga
dividir ele em máquinas
né
e conseguir
quem tem um Maltic
grande
quem for trabalhar
com um cliente
com um Maltic
muito grande
consiga trabalhar
com volumes enormes
né
de novo né
dividindo pra conquistar
sem a piadinha
do custódio lá
ô Luiz
oi
essa thread
tem a ver
com a thread
da CPU
em teoria
seria bom
ter cada um
numa CPU
o problema
para o custódio
é que o Maltic
o PHP
não é multi-thread
entendeu não
então assim ó
o PHP
não vai conseguir
colocar cada thread
numa CPU
entendeu
só que daí
eu consigo pegar
o Docker
o Docker
eu consigo rodar
um container
cada CPU
então assim
tem maneira
de rodar isso
entendeu
mas assim
a ideia da thread
é só
ele permitir
que eu rode
o mesmo comando
em paralelo
só que cada comando
está pegando
uma parte
diferente da base
se o mesmo comando
pega a parte igual
ele duplica tudo
então
imagina que uma campanha
que dispara um e-mail
eu tenho ali
a mesma
eu tenho
rodando duas vezes
o mesmo comando
vai mandar dois e-mail
para o cara
dois e-mail igual
então
o que essa thread faz
é dividir a sua base
entendeu
então vai dividir
vamos supor
cem mil contatos
você põe dez threads
cada thread
trabalha com dez mil contatos
entendeu
agora pode rodar
na mesma máquina
pode rodar em máquina
separada
a grande vantagem
aqui
é que eu estou
dividindo a minha máquina
e estou rodando as coisas
ao mesmo tempo
daí
então imagina assim
imagina que demora
quinze
vinte minutos
para poder rodar
uma thread só
se eu ponho
quatro threads
vai demorar cinco minutos
eu vou estar mandando
quatro
quatro coisas ao mesmo tempo
ali
então se uma
demorar vinte
vinte por quatro
vai dar cinco
entendeu
então assim
a ideia da thread
é você usar mais a máquina
você usa mais CPU
usa mais memória
para ganhar tempo
para rodar as coisas
entendeu
isso aí cara
é um recurso
totalmente oculto
no Malte
não tem uma documentação
disso daí
e está ali
a gente usa isso aí
faz tempo já
para poder escalar a Malte
e você poder
falar assim
Luiz
eu quero usar mais
a minha máquina
como eu disse
às vezes você tem uma máquina
por exemplo
uma máquina com oito gigas
de memória
quatro CPU
você olha lá
o Htop
esse comandinho
é que essa máquina
tem muita coisa rodando
mas você vai ver
essa máquina minha
a máquina que eu uso
para fazer teste
ela tem quatro CPUs
não estou usando nada
está certo
esse mouse
também não tem nada
dele rodando
mas você vai ver
e falar assim
nossa cara
eu tenho quatro CPUs
e está usando
dois por cento
é hora de você
vir aqui
e começar a testar
as threads
configurar as crons
lá para rodar
nossa eu vou rodar
minha campanha
três threads
para poder ver
o que vai dar
você vai ver
que vai usar mais
a máquina
mas vai rodar
muito mais rápido
as suas campanhas
ele vai processar
muito mais coisas
ao mesmo tempo
essa que é a ideia
desses parâmetros aqui
é um módulo
mais avançado
tem que ter um conhecimento
de Linux
para poder acessar
aqui e mexer
mas é importante
que vocês tenham em mente
que o Maltic
faz isso
às vezes pessoal
isso aqui
é o que vai fazer
você fechar
ou não o contrato
a gente tem aqui
alguns clientes
gigantes
que a gente gerencia
e que
assim
se não fosse
essa opção
de thread
eu não conseguia
fazer o cara
o cara precisava
que fosse assim
ele tem que mandar
as coisas
em um intervalo
de tempo
muito pequeno
e eu sabendo
que o Maltic
tem essa divisão
eu consigo
falar para ele
beleza
olha eu consigo
fazer processamento
paralelo
com o Maltic
como ele vai ser
paralelo
ele vai reduzir
o tempo
de execução
então assim
sabendo que existe
mesmo que você
não saiba fazer
mas sabendo que existe
já é um caminho
tem consultoria gente
que a gente não faz
nada
eu falei para vocês
eu tenho cliente
aqui que eu nunca
vi o Maltic
o cara só vem
fala comigo
eu venho
mostro para ele
ele vai lá e faz
mas assim
é uma maneira
que eu tenho
de conseguir
essa consultoria
ele vem e conversa
comigo
porque ele sabe
que eu conheço
esses atalhos
aqui e agora
vocês conhecem
também
é só rodar o comandinho
põe um traço H
na frente dele
que ele vai te mostrar
aqui
aqui
custódia
então esse parâmetro
aqui
kickoff
only
esse kickoff
only
o que ele vai fazer
ele vai rodar a campanha
só o primeiro evento
que ele chama
de pontapé
então ele vai pegar
a primeira caixinha
da campanha
e vai rodar só ela
então sim
ele usa muito menos
memória
muito menos CPU
mas ele vai rodar
isso aí mais rápido
do que você
então se o seu primeiro evento
é disparar um e-mail
ele dispara o seu e-mail
rapidinho
depois
no outro processamento
de Chrome
que não tem esse parâmetro
kickoff
ele vai rodar a campanha inteira
entendeu não
então
às vezes pessoal
é aquele esquema
do dividir
para conquistar né
eu usando
esses parâmetros aqui
eu consigo melhorar
o Maltic
seja ele pessoal
numa instalação normal
numa VPS
lá de 10 dólares
até lá
dá para usar
desse jeito aqui
né
mas assim
geralmente eu vou usar
isso daqui
no Maltic
muito grande
então quem for
prospectar
em um cliente
que tem um Maltic
grande
que vai ter um Maltic
grande
tenha em mente
que dá para vir aqui
e fuçar aqui
nessas opções
das crons aqui
e ver que cada
cada cron
oferece uma coisa
diferente
se eu vier aqui
no Broadcast
por exemplo
Maltic
Broadcast
Send
o Broadcast
é o que manda
as newsletters
né
manda lá os e-mails
do segmento
eu posso vir aqui
eu posso colocar
aqui eu não tenho
a opção de thread
mas eu tenho a opção
da faixa de contato
Min Contact ID
Max Contact ID
então de novo
geralmente
quando ele está
numa fase
de aquecimento
de IP
o cara comprou
um IP dedicado
para ele
ou ele quer mesmo
fazer um aquecimento
da base dele
por aqui
você consegue falar
ele vai criar
um Broadcast
para uma campanha
vai pôr todo mundo
na campanha
eu estou forçando
o Maltic
mesmo tendo
100 mil contatos
naquele Broadcast
para mandar
eu posso vir aqui
e forçar o Maltic
a só mandar
para um grupo
específico
então assim
isso que a gente faz
aquecimento
a gente vai aos poucos
mandando para grupos
diferentes
então numa semana
eu vou mandar
para o grupo A
que é do 1
até o 10 mil
aí passou uma semana
eu pego do 10 mil e 1
até o 20 mil
então por mais
que ele enche
os segmentos
e a ideia
é ele não filtrar
mesmo
vai pôr todo mundo
na campanha lá
mas eu estou forçando
o meu Maltic
a trabalhar
com partes específicas
essa consultoria
sai muito também
porque quando você pega
um Maltic
com 100 mil contatos
a primeira coisa
que o cara quer fazer
é saber
quem está abrindo
quem não está abrindo
porque de novo
tem que alinhar
a expectativa dele
fala assim
amigo
vamos fazer o seguinte
esse primeiro mês aqui
é só fatiando
sua base
eu vou fatiar
sua base
para a gente poder
conhecer a base
a partir desse mês aqui
a gente vai
começar a mandar
para a base toda
mas assim
por aqui
você força
a pessoa
a trabalhar
com uma fatia
específica
da base dela
então cada comando
pessoal
tem os seus próprios parâmetros
cada comando
tem uma maneira
de trabalhar
eu posso vir aqui
e pôr o limite
quantos contatos
que eu vou
carregar da base
por vez
quantos que eu vou
mandar por vez
olha só
não sei se alguém
aqui usa o e-mail
em fila
no Maltic
todo mundo usa o e-mail
em fila
não tem lá a opção
de enviar e-mail
de imediato
que o e-mail
não cai na fila
ele já dispara direto
geralmente trava
trava por quê?
porque o padrão
aqui é 30
então o Maltic
sempre manda
30 e-mails
por vez
quando você está
no imediato
ou o batch
aqui por exemplo
desculpa
o padrão
que é 30
então assim
imagina que você vai
mandar 30 e-mails
por segundo
praticamente
30 e-mails
numa requisição
só
então às vezes
configurando lá
para o envio imediato
vindo aqui
colocando 1
ele vai mandar
um e-mail por vez
então assim
tudo aqui pessoal
é parametrizável
é importante vocês saberem
que existem as opções
mas aqui como eu disse
é uma coisa mais avançada
a gente ficaria
meses explicando
isso daqui
mas o importante
é saber que tem
tem muita gente
que usa o Maltic
há muitos anos
e nem imagina
que tem essa opção aqui
que tem todas
as opções aqui
então assim
como eu disse
é uma ferramenta
fantástica
é uma ferramenta
totalmente escalável
é uma ferramenta
que dá para atender
todos os pulos
do pequeno
até o grande
que tem muita coisa
no Maltic
que é escondido
isso aqui
é escondido
é uma coisa que assim
eu tenho que ir lá
no servidor
rodar o comando
para um traço H
para saber
que eu posso
trabalhar com uma fatia
da minha base
então assim
de novo
a ideia de montar
a Universidade de Maltic
é a gente
mostrar esses truques
mostrar esses segredos
eu quero que vocês
quando alguém
pedir uma informação
para vocês
vocês
Luiz eu não sei fazer
não tem problema
mas você sabe
que existe
você sabe
que dá para fazer
esse já é assim
meio caminho andado
saber fazer pessoal
tem gente
que não trabalha
com a parte técnica
mas assim
tem gente
que vocês vão
trabalhar com a cabeça
vocês vão saber
o limite da ferramenta
na hora de colocar
lá num contrato
vocês vão saber
o que vocês estão vendendo
vocês estão prometendo
uma coisa
que você sabe
que tem como fazer
ou alguma coisa
que você sabe
que o Maltic
não faz
então assim
aqui
aqui dá para você ver
por exemplo
que não tem como
só consigo mandar
para Hotmail
a não ser que você
crie um segmento
que só filtra
Hotmail
dá
mas por aqui
não dá
então vocês sabem
que até onde
o Maltic vai
e até onde
o Maltic não vai
esse que é o principal
objetivo nosso
essa aula aqui
que é uma aula de Chrome
é para mostrar para vocês
que tem muito mais
coisa para explorar
ele é totalmente
escalável
a maneira que vocês
usam hoje
não é errada
mas era padrão
então ela foi pensada
para todo mundo
genérico
mas quando você
começa a sair
fora da caixinha
nossa Luiz
o meu Maltic
aqui eu estou
com 80 mil contatos
numa máquina boa
e mesmo assim
está lento
é hora de vir
explorar
essas opções aqui
ah vamos colocar
o banco
no lugar gerenciado
vai no digital
hoje
dá uma máquina
aí de banco
gerenciado
eles mesmos
fazem a migração
para vocês
eu acho
então você desafoga
a máquina
o banco de dados
está num lugar
que tem apoio técnico
deles lá
que está pagando
para eles
para ter isso daí
já melhora
entendeu
ah Luiz
eu tenho um contato
aqui com 500 mil contatos
uma newsletter grande
isso aqui
ajuda 100%
a quantidade de clientes
que eu tenho
que só manda
newsletter
não tem nenhuma campanha
só manda newsletter
mas ele quer fazer
isso daqui
ele quer mandar
para partes específicas
uma newsletter dele
roda a semana inteira
mas só partes específicas
da base dele
não manda para todo mundo
num dia só
por questões de entregabilidade
entrega muito melhor
tudo né
assim
você mandar aos pouquinhos
não mandar de uma vez
é por aqui que eu configuro
para mandar aos pouquinhos
né
então é sempre bom
gente
a gente tem essa noção
né
de poder configurar
o Maltic
poder
entender
as possibilidades
que o Maltic
dá para a gente
né
para que vocês
possam na hora
de montar um contrato
na hora de uma consultoria
saber
vir aqui
e responder
pessoal
alguém tem alguma dúvida
em relação
aqui às crons
aqui nesse artigo
eu tenho
todos as crons
tá
todos os comandos
eu coloquei aqui
várias opções
né
que as opções
mais comuns
mas aqui no vídeo
eu mostrei muito mais
para vocês né
a parte de
escalar
a parte de thread
né
mas aqui nesse artigo
tem tudo documentadinho
então o que fica
para vocês
anotarem aí
depois eu também
põe na aula
lá na descrição
alguém instalou o Maltic
para você
pergunta
aonde está o Maltic
e
qual que é o usuário
dono dos arquivos
porque senão
você não vai conseguir
rodar isso daqui
sem quebrar o seu Maltic
né
o Tiago perguntou
se tem que ter o SSH
tem que ter o SSH
Tiago
pelo menos para poder
conectar aqui né
tem provedor que oferece
tem provedor que não oferece
tem que ver isso também
né
quem roda em VPS
a maioria oferece
acesso ao SSH
então todos
todos vai ter
o DigitalOcean
por exemplo
o Linode
eles tem lá
no próprio painel
deles um botãozinho
que você aperta
que você já entra
no SSH
então ajuda bastante
quase igual ao meu aqui né
é mais fácil
para poder acessar
pelo navegador aqui
então assim
é
é importante tá gente
saber que o Maltic
tem essa opção aqui
né
é muito importante
saber disso
como eu disse para vocês
eu fechei
muito contrato
porque eu
eu fucei isso daqui
né
eu estudei isso daqui
então é um item
importante
para que vocês
tenham em mente
não precisa saber fazer
mas é muito importante
que vocês conheçam
bem a ferramenta
nesse ponto
de conhecer
e descobrir
que existem
essas opções aqui
para poder aplicar
aí em projetos futuros
ou no que você já tem
né
o Thiago perguntou
sobre esse modelo
de contrato
de processos e serviços
consultoria Maltic
que você vai abordar
o seu longo treinamento
então Thiago
eu quero ver para vocês
depois me chama aqui
no Telegram aqui
porque a gente tem um
o Rodrigo tem um ebookzinho
que ele montou
justamente de contrato
me lembra aqui
que eu sou muito esquecido
me lembra aqui
que eu vejo para você
depois isso daí
tá bom
mas é legal
tem isso daí também
a gente pode abordar
isso aí
num conteúdo extra
porque aqui no curso
a gente vai ter
bastante conteúdo extra
que são horários
fora desse de aula
que a gente vai
bater papo ali
então a gente pode
pegar um dia
e falar disso daí
pessoal
alguma dúvida aqui
dessa aula?
desse conteúdo?
todas as dúvidas?
como eu disse
não precisa saber fazer
tá gente
não é uma obrigação
saber fazer
mas é bom saber
que o Maltic tem isso
algum dia
você vai precisar
então é bom
gravar isso daqui
eu vou subir a aula
hoje
vocês
arrumei lá
o meu sistema
para subir as aulas
assiste de novo
anota
o que vocês tiverem
de dúvida
comenta lá também
a gente tem um grupo
no Telegram
que é para comentar
eu respondo por áudio
eu respondo por texto
a ideia é a gente
usar bastante o canal
ali para tirar
as dúvidas mesmo
reassiste a aula lá
pausando
avançando
no vezes dois
e aí a gente vai
ajudando aí
vocês a
a despertar
esse Maltic
tá bom?
o Thiago perguntou
como que eu vou
não saber
é que assim
essa parte
que é uma parte técnica
ela não tem a ver
com o Maltic
você tem que imaginar
do servidor
tem que fazer um curso
de Linux
um curso de manutenção
é outro tipo
de curso
geralmente
a gente
tem custoria
que eu não rodo nada
para ninguém
eu não faço nada
eu só esclareço mesmo
eu só dou o caminho
entendeu?
eu falo assim
ó cara
você tem que fazer isso daqui
muita gente
Thiago
o Maltic é uma ferramenta
que muita gente
já tem uma pessoa
que presta serviço
para ele
só que de novo
o cara não foi curioso
de saber isso daqui
então ele fala com você
você mostra para ele
que tem isso daqui
que é o que eu faço
todo dia praticamente
ó gente
tem essa opção aqui
passa na pessoa
pra ele poder fazer
isso, isso, isso
e o cara vai lá
e executa
então por isso que eu falo
não necessariamente
precisa saber fazer
né
mas o consultor
ele é um cara
que ele abre as portas
ele não necessariamente
atravessa elas
né
mas ele mostra as opções
que tem
que é justamente
o que o Maltic
falta hoje
mão de obra técnica
Thiago
você vai achar um monte
para poder fazer
para você isso daqui
assim, desde freelancer
até gente que já
mexe com o Maltic
o que está faltando
hoje é o cara
que é o arquiteto
é o cara que pensa
fala assim
olha, para resolver
o seu problema
eu preciso fazer isso
e isso, isso
essa é a ideia do curso
né
a gente ter esse pensamento
então hoje vocês sabem
por exemplo
que do Maltic grande
eu tenho que dividir ele
e eu tenho que não só
dividir as máquinas
mas eu também
tenho que dividir as crons
eu posso dividir a base
no mesmo Maltic
eu posso trabalhar
com fatias
diferentes dela né
agora como desenvolver
isso aí
cara
tem que ser um cara
que mexe com TI
não é o foco do curso
mexer com TI
mas assim
é importante saber
que vai ser possível
fazer isso daí
às vezes no seu contrato
você põe no seu cliente
lá
fala ao cliente
o meu preço é X
e o rapaz aqui
que vai executar
o serviço é Y
geralmente você monta
esse tipo de contrato
é difícil uma pessoa
que saiba fazer tudo
que mexe com tudo
a não ser que você
realmente
assim
se aprofunde mesmo
na área
mas são áreas diferentes
hoje em dia
a gente é muito focado
em áreas específicas
vai no dentista
por exemplo
tem um dentista
que mexe com uma parte
tem um que põe o aparelho
tem um que faz a outra coisa
é difícil
tem um dentista
que faz tudo
então assim
é muito comum
nessa área
você fazer isso daí
você vai ter que ter
o pessoal aí
que ajuda você
eu por exemplo
Tiago
eu não executo
campanha pra ninguém
eu treino a pessoa
eu arrumo
o malte do cara
eu faço consultoria
com o cara
mas na hora de ir lá
e montar a campanha
eu não faço
a gente sempre tem um parceiro
aqui que faz pra gente
tem a Débora
eu acho que ela não está mais aqui
a Débora é jornalista
é a Débora que monta a COP
eu não vou montar a COP
eu monto as minhas
mas eu não vendo esse serviço
então no orçamento
eu vou lá e falo assim
pessoal
o valor é isso aqui
isso aqui em instalação
é a PowerChic
isso aqui é a montagem
de campanha
é a Rose
a Rose é especialista
em montar a campanha
mas a COP
é a Débora que faz
então assim
é um trabalho de
é difícil ter uma pessoa
que vai fazer tudo
é muito difícil
acontecer isso daí
mas é
é interessante
ter essa noção
essa que é a ideia
do consultor
é você ser o cara
que liga os pontos
você saber que existem
os pontos
que é o que eu estou mostrando aqui
e entender que
eu preciso de um cara técnico
para fazer esse trabalho aqui
isso aqui
o cara faz de uma hora
para você
agora a COP
já é mais demorada
a campanha lá
que a Rose
vai pensar em toda a campanha
já é um outro cara
com uma outra expertise
então assim
o Mautic
ele é um sistema
que vai trazer
muita gente
de áreas diferentes
de conhecimentos
diferentes
e trabalhar junto
você vai fazer parte
ali do trabalho
no meu caso
chega assim
eu tenho Mautic
que eu não falo
nunca vi
eu tenho que falar
eu mando e-mail
para o cara
e falo assim
você tem que rodar
esse comando aqui
mas eu não sei
nem que passo
que está
porque eu falei
são camadas
de trabalho
camadas de serviço
entendeu
e você percebe
que as empresas
são cada vez mais assim
você tem a menina lá
que faz a COP
a menina que aprova a COP
tem um cara
que pega as imagens
do banco de imagem
tem uma outra
que é a que montou
a campanha
abriu o Mautic
e montou a campanha
tem eu
que vou saber
resolver um problema
lá quando der um problema
é uma galera
que mexe
hoje em dia
olha lá
o custódio
falou que o meu montador
de campanha
me chama
é esse mesmo
a ideia do curso
que eu falei para vocês
aqui na PowerT
que o Tiago
a gente tem uma
uma carência
muito grande
de saber quem indicar
vira e mexe
eu não faço trabalho
Tiago
porque eu quero
estar livre disso
eu não quero
eu não faço
anúncio
eu não dou link
de cupom
de nada
assim de
ah eu vou indicar
o Digital Ocean
para a Rose
mas Rose
usa meu cupom aqui
para você poder
eu não faço isso também
entendeu
a gente evita várias coisas
porque eu não quero
que a pessoa ache
que eu estou querendo
convencer ela
e eu estou ganhando
alguma coisa com isso
entendeu
então assim
a gente não faz
campanha
por isso
porque eu tenho
um montão
de agência
que trabalha comigo
eu não quero
fazer o trabalho
de agência
senão eu vira
um concorrente
para eles
eu não faço
copy de e-mail
primeiro que eu não
tenho treinamento
para isso
segundo
porque eu tenho
um montão
de gente
que trabalha
comigo
que faz copy
também
e eu não quero
que eles enxerguem
eu como uma ameaça
entendeu
então acaba
que hoje
Tiago
hoje em dia
quando você pensa
no marketing
são várias pessoas
trabalhando
acabou aquela história
de ter o Highlander
o cara que vai
como é que chama
o
aquele cara
que mexe com tudo
acabou
de ter isso
o MacGyver
da campanha
que é o cara
que vai configurar
o servidor
vai montar a campanha
escrever a copy
mandar o e-mail
agendar o e-mail
fazer a landing page
assim
você tem que ter
uma noção
de como faz
isso daí
você pode até fazer
você vai poder fazer
mas geralmente
você vai ter
terceirizar isso daí
você tem que ter
um senso crítico
de saber se o serviço
foi bem feito
pelo outro
e você ir lá
e também
mexer um pouquinho
essa cadeia do curso
é vocês entenderem
essas ferramentas
você saber
disso daí
entendeu
então assim
é muito comum
acontecer esse cenário
hoje em dia
é muito comum
campanha que dá certo
eu tenho que
a gente tem o Vinicius
Vinicius não tá aqui hoje
o Vinicius por exemplo
ele é um caso
é um caso
de um cara
que ele vai estudando
ele mexe com campanha
ele mexe com copy
ele também mostrou
um cara que trabalha
com copy pra ele
um cara que só escreve
os textos pra ele
e ele também mexe
com instalação
então assim
ele já avançou
tem
mas assim
você vai ter que aprender
diversas áreas
entendeu
seria possível criar
um painel
uma função
dessa distância
dá sim
o Roger
né
Roger
o Roger
dá sim
por exemplo
no N20
ele tem a opção
de SSH
então pelo N20
você consegue
startar uma cron
do Maltic
e você
ao invés de usar
uma cron
do servidor do Maltic
você usa cron
do N20
pra poder rodar
isso daí
é perfeitamente possível
rodar assim
inclusive tem instalações
aqui de clientes
que rodam assim
ele prefere rodar lá
então assim
tem bastante coisa
gente
bastante área
pra gente poder
trabalhar ali
né
então Tiago
o modelo do Eugência
esse funciona
só que assim
parte de TI
cara
não tem como
o cara
assim
parte de TI
geralmente terceiriza
você consegue trabalhar
no Eugência
quando você monta a campanha
faz a copy
faz a landing page
nessa parte
mais do marketing mesmo
né
agora assim
o cara aderir
a parte técnica
de TI
é muita coisa
pra ele poder mexer
entendeu não
porque daí sim
são duas áreas
totalmente diferentes
elas tem
uma união
mas são áreas
diferentes
então assim
cara
é difícil
você falar
cara
você manja de Docker
manja de Linux
manja de copy
e manja de marketing
é muita coisa
pra manjar
entendeu não
ele conhece
mas assim
tem hora
que você tem que saber
mesmo fazer
né
assim
você tem que ir a fundo
mesmo na
na na
ali na
na sua expertise
né
e geralmente
e hoje
como tem muita mão de obra
cara
você terceiriza
você arruma um parceiro
esse cara aqui
é o cara que mexe pra mim
com a parte de TI
e cara
você se preocupa
com uma coisa só
porque senão
quem faz tudo
não faz nada
né
então assim
como são áreas
áreas que são
totalmente ligadas
você consegue gerenciar
mas elas
vamos pôr a minha parte
a minha parte de TI
e eu cara
eu não
eu me atrapalho
todo pra fazer marketing
todo
todo
todo
porque o meu foco
é outro
entendeu não
eu sei fazer
eu sei fazer
mas eu não me atrevo
entendeu
assim
não
não pego
porque a chance
de eu me enroscar
ali é enorme
eu sou de outra área
entendeu
então eu tento
não
não misturar muito
né
é
não dá tempo
de ter tudo
numa pessoa só
é muita
porque imagina
um cenário
Thiago
você tá com o Maltic
parado
e tem que lançar
uma campanha
o que você faz
você faz a campanha
ou você mexe com o Maltic
entendeu
então assim
às vezes
você tem que
assim
uma checklist
uma campanha
ah eu vou
mandar um broadcast
eu tenho
tem gente aqui
que fala pra você
tudo é questão de contrato
né
é o seu público
você tem que pegar
um público
que vai te pagar
né
e também a questão
do que você oferece
pra ele
antes de mandar um e-mail
passa no meio tester
verifica o DNS
verifica o servidor
eu tenho agências aqui
e urgência
como você diz
eu sou um cara
que trabalha sozinho
que ele monta
uma checklist enorme
do cara
mas a parte técnica
ele não mexe
se der um problema
ele é o cara
que vai achar alguém
que vai arrumar
pra ele
mas assim
o foco do cara
é outro
o foco do cara
é o marketing
a parte operacional
mesmo
ele terceiriza
porque senão
ele não escala
né
você consegue
atender
três pessoas por dia
você não escala
como é que vai ter
trinta clientes
entendeu
vai ter trinta clientes
você começar a delegar
né
e delegando
você consegue
ganhar
ganhar atração
escalar né
é aí sim
aí já é uma coisa
de mercado
né
Tiago
por exemplo
como é que eu vou
te explicar
assim
tem gente
que enxerga valor
vamos supor
o cara que está
ganhando dinheiro
com o Maltzki
ou seja assim
as campanhas dele
já vendem
os produtos dele
ele já está
com os e-mails
montados
por exemplo
esse cara
tem uma visão
quando você chega
nesse cara
e fala assim
amigo
vamos melhorar
ele entende
que melhorar
é mais vendas
ele já vende
a cabeça do cara
entende
que aquilo ali
é um negócio
não é um gasto
é um investimento
agora eu vou dizer
isso pra você
o cara está começando
está lá no comecinho mesmo
qualquer coisa
que você põe na frente dele
ele enxerga
nossa cara
vou ter que pagar
10 dólares
que eu falei
na aula de ontem
como que eu vou
como assim cara
vou rodar 50 dólares
você fala assim
não cara
mas você está
economizando pra caramba
então assim
depende muito
do público
quando você pega
um cara
que ele realmente
precisa daquilo
ele enxerga o custo
vamos supor
pagar você
se ele vê
que você consegue
resolver os problemas dele
ele enxerga
o preço
que você cobrou
diferente
então assim
é tudo questão
de saber
de sentir
o cliente ali
não tem fórmula
não tem livro
que você vai ler
é uma questão sua
pessoal
entendeu
mas assim
você vai ver
que tem gente
que você vai fazer
muito
e não dá valor
e tem gente
que você vai resolver
o problema do cara
o cara vira seu fã
entendeu
então assim
ali é a hora
de você
começar a perceber
o tipo
da pessoa
vamos supor
nossa
o Luiz aqui
eu vou
fazer a campanha dele
eu vou terceirizar
toda a parte de infra
e o Luiz está satisfeito
esse é o cara
ideal para você
agora aquele cara
que quer que você
resolva
domingo à noite
uma questão
de SSH
esse cara
é problema
porque assim
às vezes você não tem gente
para poder fazer aquilo ali
ou você não está
na hora do trabalho
para poder fazer aquilo ali
então assim
é tudo questão
de você pensar
assim
qual é o público
que você quer atingir
para quem você
quer trabalhar
para quem você
quer prestar
uma consultoria
entendeu
o que você vai oferecer
o valor
que você acredita
que seja o valor justo
para aquele trabalho
um valor
que você entende
que você vale
e um valor
que a pessoa
também entende
que vale
esse é o
que a gente procura
isso aí
é uma busca diária
eterna
assim
a pandemia
veio e mudou o parâmetro
agora que passou
um pouco a pandemia
voltou o parâmetro
pré-pandemia
isso aí cara
muda toda semana
você está sempre
tentando que
o dólar sobe
eu tenho que subir
o meu preço
aí o cara já reclama
fala
mas amiga
eu estou pagando também
eu também tenho custo
tem cara que entende
cara que não entende
então assim
é uma questão
de você sentir
para quem você
quer trabalhar
se ver qualquer pessoa
você está lascado
não dá
uma padaria
de alto padrão
ela espera um tipo
de cliente
a padaria
do meu bairro
que eu morava
por exemplo
lá já é diferente
as duas fazem pão
mas elas esperam
público de diferença
elas oferecem
coisas diferentes
para esses públicos
também
e só vai lá
quem topa pagar
entendeu
então assim
essa que é a questão
de você
o maldico
você consegue atender
qualquer tipo de cliente
o cliente começando
pegando na mão
você vai ter que do zero
o cara não tem nem site
o maldico funciona bem
para esse cara
desde que ele entenda
que existe um custo
aquele cara
que é gigantão
também
e está sobrecarregado
de pagar
eu tive campanha
e você fala
nossa cara
olha eu tenho uma solução
aqui ó
que faz exatamente
o que você precisa
por um terço do preço
praticamente
também você consegue atender
a questão de você
enxergar as oportunidades
aí né
a precificação
cara
ela é ruim né cara
porque ela varia
de região
e eu moro
no interior de São Paulo
na minha cidade
cara
zero automação
para ter uma ideia
cara
onde eu moro aqui
a empresa mais moderna
é onde a gente pede pizza
e eu faço por aplicativo
então assim
aqui o preço é um
não adianta
entendeu
o Rodrigo Moçócio
que mora em São Paulo
já é outro preço
outra praça
quem mora no norte
quem mora no sul
a precificação é muito assim
quem está no lugar ali
você vai entender a região
e você tem que ir lá
e sentir a região
e ver o que acontece ali
qual que é o público
qual que é o PIB da cidade
como que o comerciante
entende
preçador de serviço
aqui por exemplo
dificilmente cara
você peça um serviço
pra um comerciante
é muito difícil
é uma região muito difícil
eu não tenho nenhuma região
eu moro no Vale Paraíba
eu não tenho nenhum cliente aqui
nenhum
assim
então assim
é
é
é difícil né
a gente falar de precificação né
mas assim
é questão de você entender né
você conhecer a ferramenta
a ideia
é você conhecer a ferramenta
pra você poder buscar
às vezes
sair um pouco da bolha
ah Luiz
eu trabalho com público aqui
que
o ticket médio
desses caras aqui
não me ajuda
eu tenho que vender muito
pra poder ganhar um dinheiro
é questão de você talvez mudar
ou vá atrás de outras empresas
então
conhecendo a ferramenta
e fazendo uma boa proposta
pra elas né
pessoal
deu a minha hora aqui
mas a gente
continua o papo amanhã
amanhã eu entro um pouquinho
mais cedo tá
pra gente poder conversar
mais um pouquinho antes
mas é legal isso aí cara
essa conversa
que é interessante
a gente ter né
na aula né
a gente tá falando de cron
agora tá falando de preço
mas assim
o Maltic
ele abre muita oportunidade
eu tenho Maltic
de 3 mil contatos
tenho Maltic
de milhão de contatos
5 milhão
8 milhão de contatos
em todos eles
você consegue usar
a mesma ferramenta
pra poder
executar uma ação
mas cada uma
operando
esses Maltic
operando de forma
diferente
né
então assim
mas é
é interessante né
assim
é uma ferramenta
aberta pra todo mundo
aí né
é difícil
é que assim
geralmente
você vai resolver
o problema dos outros
a gente não cria
a solução né
de um problema
que não tem
então assim
você vai
por exemplo
você vai buscar
uma época
por exemplo
eu montei um artigo
sobre podcast
bem no começo
da pandemia
Maltic
pra quem faz podcast
e eu ganhei
muito cliente ali
gente que tinha podcast
montando podcast
e queria mandar
os
os links
do podcast
por e-mail
então se eu identifiquei
já que vai ter muito podcast
por aí
tava na
começou a pegar
a onda do podcast
eu vou fazer um artigo
pra indexar a palavra-chave
disso daí
mas assim
é um problema
que eles tinham
e eu dei a solução
eu não criei
nenhum problema
nem a solução
eu peguei um problema
que já tinha
e falei assim
eu vou
pôr a palavrinha Maltic
junto do podcast
ali
pra galera
que quer distribuir
os seus áudios
aí
o link do áudio
por e-mail
então geralmente
é assim que a gente faz
a gente vê
o que o cara tá precisando
você vê se tem uma demanda
pra aquilo
e aí você vai lá
e cria
algum tipo de solução
tudo assim
soluções customizadas
você consegue vender
por um preço mais alto
soluções em caixinha
você consegue escalar mais
mas o preço geralmente
não é tão mais alto
mas assim
geralmente cara
se você conseguir inovar
beleza
mas se você não conseguir inovar
se você conseguir montar
um bom produto
tá ótimo
pegar um nicho ali
eu tenho muito Maltic
que trabalha no setor de educação
muito Maltic
de educação
advogado
que usa Maltic
então você vai
você vê que tem
diversos
diversos nichos
que precisa se comunicar
não só marketing
né gente
o Maltic
é um fenômeno de comunicação
primariamente
então o cara não tá vendendo nada
ele tá fazendo um pós-venda
ele tá só educando
um cliente dele
mandando o material
que ele tem que mandar
com uma certa frequência
ou Maltic
que ele consegue atender
toda essa galera aí
questão da gente enxergar
aí a oportunidade
pessoal
obrigado viu
quem tiver alguma dúvida
manda no Telegram ali
a gente continua conversando
por lá
tá bom
quiser mandar áudio
pode mandar
vamos usar bastante
o grupo
e a gente ir lá
e tirar essa dúvida
se o Thiago
tá sendo ótimo
tá muito boas conversas
aí cara
umas perguntas difíceis
mas assim que eu gosto
mas manda no Telegram
também tá
aí a gente consegue
enriquecer mais
o conteúdo lá
beleza pessoal
Oi
só uma última curiosidade
esses clientes
advogados
que você disse
são eles que operam
e fazem as campanhas
próprias
ou eles arrumam
alguém pra fazer
olha custódia
assim ó
a gente
a gente chama
de lead user
é aquele cara
que ele próprio
opera as coisas dele
né
sim
a pandemia aumentou muito
muito
aham
mas assim
você vê que se
o trabalho do cara
é só montar aquilo
é muito provável
que ele mesmo faça
sim
então vamos supor
eu vi
a gente tem o Zeca Nunes
por exemplo
não tá na aula aqui
mas tá no grupo lá
o Zeca Nunes
ele monta os cursos dele
é profissão cloud
o curso dele
e ele mesmo
ele já monta o marketing
de acordo com o curso
ele trabalha ali
ele tem um cara
que ajuda ele
mas é ele que faz
geralmente
mas ele só trabalha
com isso
entendeu
agora o advogado
que tem que atender
o cara
ele geralmente
terceiriza
ele contrata
mas é alguém
que opera pra ele
porque o trampo
mesmo dele
é atender o cara
ele só usa o Maltic
pra poder escalar
isso daí
entendeu não
então sim
eu perguntei isso
porque aqui na minha terra
tem mais advogado
do que ação
e assim
e aí você vê
a maneira
com que cada
rango de trabalho
funciona
o que a gente tem
aqui por exemplo
ele trabalha
com um divórcio
então ele fala
o cara vem aqui
a hora que eu começo
a mandar pra ele
o que tem que fazer
o cara para ali já
ele não chega nem
a marcar
uma consulta presencial
que pra ele
é dinheiro perdido
porque ele fala assim
eu tenho que marcar
um horário
que pode estar fazendo
outra coisa
eu tenho outros processos
eu tenho secretário
tem um monte de gente
que eu tenho que pagar
o cara vir aqui
e não dá em nada
ele já faz esse filtro antes
entendeu não
é como se fosse um funil
que ele faz ali
então só vai marcar mesmo
quem entendeu
o que vai acontecer ali
que ele automatizou
pelo Maltic
e quiser mesmo
o cara não quer mais
entendeu não
então assim
pra você ver como é que é
não tem nada a ver
não é nem pós-venda
não é nada
é só mesmo uma
ele manda os
os itens
ele manda documento
ele manda link
manda coisa
ele fala assim
ó
isso aqui é o que acontece
ele tem alguns vídeos gravados
então assim
é pra filtrar
o atendimento
presencial dele
ele usa o digital
é um pré-atendimento
um pré-atendimento
pré-atendimento
é uma
como é que fala
um
é um filtro
um filtro mesmo ali
uma triagem
vamos dizer assim
é exatamente
então assim
é um Maltic
pequeno
que não funciona
muito
mas economiza
um tempão
do cara
é um funil
literalmente
entendeu não
então assim
cara
você percebe
assim
eu tenho
alguns clientes
que trabalham
com press release
então assim
é uma agência
que trabalha
com a empresa
que a empresa
faz trabalho social
ele tem que comunicar
esse trabalho social
com um montão
de jornalistas
então assim
o cara manda
whatsapp
manda
manda
e-mail
ele tem que disparar
esse
então assim
é uma
é uma listinha
fechada
cara
a taxa de abertura
do cara
é assim
é 90%
entendeu não
mas pelo
ele achou mais fácil
fazer pelo Maltic
entendeu não
de fazer
porque o custo
o custo
pra ele ficar
praticamente fixo
entendeu
então você percebe
que tem gente
que usa assim
das mais variadas
eu tenho um cliente
custódico
que trabalha
com o Maltic
em academia
que registra
catraca no Maltic
então ele passa
na catraca
da academia
salvo
dá um ping
na peida
ou se eu termino
ele dá um ping
na peida
do Maltic
ó o Luiz
veio hoje
assim que o Luiz
fica x tempo
ele começa
a mandar e-mail
mandar mensagem
pra fazer
então assim
ele faz isso
automaticamente
ele não tem mão
de obra
pra fazer isso daí
ele tem lá
o pessoal
que trabalha
na recepção
mas que
a função
daquele pessoal
lá é receber
quem deixou de vir
ele deixou
pro Maltic
fazer
então assim
você percebe
que o pessoal
vai usando
das mais variadas
maneiras
a ferramenta
não só pra marketing
mas pra comunicação
mesmo
criatividade
isso aí é uma
nova ação
na academia
é porque assim
só pra pensar
a quantidade
do sistema
eu tenho muito cliente
que trabalha
com software
e ali cara
o tracking
do Maltic
é fantástico
esses caras
o tracking
resolve
100%
do problema
deles
porque eles
fazem isso daí
eu tenho alguns
clientes também
que trabalham
com loja
mas assim
loja mais
customizada
então também
tem aplicabilidades
assim
de tamanho
da roupa
da pessoa
tipo de
linha
tem gente
que trabalha
muito específico
sabe assim
e o Maltic
é legal
porque ele segmenta
então assim
chegou um pano
pra eles
ele sabe
que ele tem
três pessoas
pra mandar
mas aquelas
três pessoas
com certeza
vão comprar dele
então
ele só não quer
que ninguém
perca tempo
mandando um por um
entendeu
aquele esquema
o cara
entendeu
que tem que escalar
ele vai escalar
se ele automatizar
o negócio dele
entendeu
essa parte
de comunicação
o Maltic
é perfeito
um sistema
interno
de comunicação
entendeu
além do marketing
o marketing
tem gente que faz
a gente não faz
mas nossa
pra pensar assim
a aplicabilidade
de uso
tem uma loja
que faz pós-venda
então pra todo produto
que vende
eles mandam manual
eles mandam link
de tudo
mas assim
é automático
eu tô acabando
uma conferência
aqui
então sim
você tem uma
uma série
de aplicabilidades
que não tem a ver
com o Maltic
né
você vai
imagina assim
o Thiago lá
o Thiago tem uma loja
de eletrônicos
por exemplo
uma loja de celular
hoje em dia
tem um montão de gente
que vende celular
ah o cara comprou
um Android
que é uma Samsung
M52 aqui
registrou lá
o pedido
o Enna2NV
que comprou
esse produto específico
tem uma campanha
que vai mandar
uma série de
algum vídeo
de alguém
no YouTube
nem sei ele gravando
o vídeo de alguém
olha como é que configura
cinco dicas
o cara consegue
montar uma maquininha
pra ajudar
o cliente dele
o cara fica feliz
esse cara que fica feliz
daqui a um ano
ele volta
e compra um celular
de novo com esse cara
entendeu
você tem uma série
de aplicabilidades
do Maltic
não só pro marketing
isso que é o
que o Thiago falou
isso que é inovação
é você enxergar
onde tem buraco
de comunicação
ali e lá
e tampar esse buraco aí
você vai lá
e monta um produtinho
monta um serviço
que seja né
e consegue
fechar isso daí né
beleza pessoal
tem que buscar
o menino na escola
joia
amanhã a gente conversa mais
amanhã
a gente bate mais um pouquinho
de papo
olha eu tô com dois
mouse na minha mesa
eu tô mexendo no mouse
e é o outro
um abração hein pessoal
amanhã a gente conversa mais
então hein
falou
obrigado
até amanhã
continuo
qualquer dúvida
manda pro telegram lá
obrigado
tchau
tchau
tchau
