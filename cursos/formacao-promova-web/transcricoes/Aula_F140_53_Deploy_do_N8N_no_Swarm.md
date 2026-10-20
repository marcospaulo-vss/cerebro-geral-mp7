---
tipo: transcricao-aula
curso: Formação - Promova Web
especialista: Luiz Eduardo Oliveira Fonseca (Promovaweb)
modulo: "02. Setup das Aplicações"
submodulo: "9. N8N"
tag: "#F140"
message_id: 142
tamanho_mb: 70.0
atualizado: 2026-10-19
---

# #F140 53. Deploy do N8N no Swarm

- **Curso:** [[cursos/formacao-promova-web/CURSO|Formação - Promova Web (Luiz Eduardo Fonseca)]]
- **Módulo:** `02. Setup das Aplicações` | **Submódulo:** `9. N8N`
- **Tamanho do Arquivo Original:** `70.0 MB`
- **Cérebro de Referência:** [[cerebros_referencias/Luiz_Eduardo_Promovaweb/PERFIL_E_FRAMEWORKS|Dossiê Promovaweb]]
- **Voltar ao Índice:** [[cursos/formacao-promova-web/00_INDICE_FORMACAO_PROMOVA_WEB|Índice de Aulas]]

---

## ⏱️ Transcrição Detalhada com Carimbos de Tempo

[00:00 - 00:22] E agora pessoal, eu vou instalar então o N8N no Swarm, então olha só, repassando aqui, configuramos lá o DNS, esperamos propagar o DNS, configuramos o stack, os três stacks, então a gente configurou o worker, o webhook, o editor, a gente criou o banco de dados e agora eu vou vir aqui e eu vou instalar
[00:22 - 00:33] Pessoal, aqui no curso, por eu ter que explicar para vocês, é meio maçante, eu sei, tá? Mas vocês vão ver na prática, no dia a dia, que vocês fazem isso aqui em 5 minutos, é rápido mesmo, tá?
[00:34 - 00:50] Mas eu recomendo pessoal, que você faça de novo esse curso, uma, duas, três vezes e principalmente faça mais vezes, eu aprendi a instalar, e toda aplicação que eu faço pessoal, eu faço assim, eu instalo ela 10 vezes, literalmente, esses dias mesmo eu estava até brinquei no grupo ali que o DigitalOcean me bloqueou
[00:51 - 01:02] Tanto vps que eu criei e apaguei, porque eu já faço uma rotina normal, diária do sistema, de rodar o setup no DigitalOcean do instalador, para ver se não mudou nada, né?
[01:02 - 01:11] Porque eles podem mudar alguma coisa lá também, né? E aí somando isso, mais os meus testes, eu, vira e mexe, eu recebo um bloqueiozinho lá, eu abro o ticket no suporte e explico, ó, estou testando
[01:11 - 01:16] Mas nada melhor do que isso aí pessoal, não precisa ficar pagando, criando, você pode formatar a máquina e fazer de novo
[01:16 - 01:23] Mas pega essa milhagem pessoal, instala, paga, instala, paga, instala, paga, para você poder pegar a manha de fazer isso daqui
[01:23 - 01:30] É um processo, literalmente só 5 minutinhos, você configura tudo aqui e você consegue instalar o seu sistema
[01:30 - 01:39] E aqui pessoal, a regra vai ser a seguinte, como eu já tenho o DNS lançado e o banco cadastrado, e está tudo prontinho aqui no meu stack
[01:39 - 01:43] Eu sempre vou rodar, eu sempre vou começar pelo editor
[01:43 - 01:48] Então eu vou clicar no editor, eu vou copiar aqui o stack do meu editor
[01:48 - 01:53] Você vai dar um CTRL C nele, tá pessoal? De novo, tá gente? De novo, o stack na máquina, tá bom?
[01:54 - 01:58] Copia ele, vem aqui no stack do Portainer e cola
[01:58 - 02:01] Eu vou vir aqui, ó, eu vou colar o meu stack
[02:01 - 02:04] Feito isso, pessoal, eu tenho que nomear ele, certo?
[02:04 - 02:06] Eu vou vir aqui, ó, vou pegar o meu nome do serviço
[02:06 - 02:09] O stack vai ser net in editor
[02:09 - 02:11] O mesmo nome do serviço
[02:11 - 02:14] E vem aqui no deploy
[02:14 - 02:19] Pessoal, eu não vou rodar o webhook worker
[02:19 - 02:23] Enquanto não estiver rodando o editor
[02:23 - 02:25] Por quê? Já contei pra vocês
[02:25 - 02:26] As migrations
[02:26 - 02:31] Então eu vou deixar que sempre o editor rode as migrations
[02:31 - 02:33] Pessoal, e é importante
[02:33 - 02:35] Os três podem rodar migrations
[02:35 - 02:36] Esse que é o problema
[02:36 - 02:38] O Anet, ele não filtrou isso aí pra gente
[02:38 - 02:40] Então eu vou rodar o editor
[02:40 - 02:43] Eu vou esperar ele rodar as migrations
[02:43 - 02:45] Eu vou esperar ele subir
[02:45 - 02:48] Aí eu posso rodar o webhook worker
[02:48 - 02:51] Nunca rode os três ao mesmo tempo
[02:51 - 02:53] Ou rode o editor
[02:53 - 02:55] O webhook e o worker
[02:55 - 02:58] Enquanto estiver rodando aqui o editor, tá?
[02:59 - 03:00] Então você vai poder ver, pessoal
[03:00 - 03:01] Que ele vai vir aqui, ó
[03:01 - 03:03] Deixa eu achar aqui o NHN
[03:03 - 03:04] Ele vai fazer o download
[03:04 - 03:06] Ele fica lá como preparing lá
[03:06 - 03:07] Vai ficar baixando a imagem
[03:07 - 03:09] Acabou de baixar a imagem
[03:09 - 03:10] Ele vira running
[03:10 - 03:13] Se você vem aqui agora na sua listagem
[03:13 - 03:13] Tá ele aqui, ó
[03:13 - 03:15] NHN editor
[03:15 - 03:17] Eu vou clicar aqui
[03:17 - 03:18] E vou vir em logs
[03:18 - 03:21] Aqui, pessoal, vocês vão ver o log
[03:21 - 03:23] Olha aqui pra vocês, pessoal
[03:23 - 03:24] É aqui que mora o perigo
[03:24 - 03:24] Tá?
[03:24 - 03:26] Essa aqui é a dica de ouro
[03:26 - 03:27] Do professor pra vocês aí, tá?
[03:28 - 03:28] Vou vir aqui
[03:28 - 03:30] Vou puxar mais linhas
[03:30 - 03:31] Ó
[03:31 - 03:33] Inicializando o NHN
[03:33 - 03:35] Primeira linha, ó
[03:35 - 03:35] Inicializando o NHN
[03:35 - 03:38] NHN pronto
[03:38 - 03:40] Migrations in progress
[03:40 - 03:42] Não para esse processo
[03:42 - 03:44] Pessoal, eu não posso parar
[03:44 - 03:45] O processo de migration
[03:45 - 03:47] Ele tá fazendo uma série
[03:47 - 03:48] De modificações do banco
[03:48 - 03:49] Então, olha só
[03:49 - 03:50] Um monte, pessoal
[03:50 - 03:51] Um monte, ó
[03:51 - 03:53] Enquanto eu não acabar isso daqui
[03:53 - 03:56] Ele não vinha aqui pra mim assim, ó
[03:56 - 03:56] E falar, ó
[03:56 - 03:59] O editor agora está acessível
[03:59 - 04:01] Eu não vou rodar os outros stacks
[04:01 - 04:03] Isso aqui, pessoal
[04:03 - 04:03] É o seguinte
[04:03 - 04:05] Daqui a pouquinho eu vou falar mais com vocês
[04:05 - 04:05] Sobre
[04:05 - 04:08] Atualização
[04:08 - 04:10] Mas vale também pra atualização, tá?
[04:11 - 04:12] Então, rodou tudo
[04:12 - 04:13] Agora que ele rodou tudo
[04:13 - 04:14] Eu vou vir aqui, ó
[04:14 - 04:15] E eu vou rodar agora
[04:15 - 04:17] O segundo stack
[04:17 - 04:18] No meu caso aqui, ó
[04:18 - 04:19] É o webhook
[04:19 - 04:21] Então eu vou vir aqui
[04:21 - 04:22] Eu vou copiar
[04:22 - 04:26] E eu vou colar aqui o webhook
[04:26 - 04:29] Vou copiar o nome do serviço
[04:29 - 04:31] E pôr como nome do stack
[04:31 - 04:33] E vou dar um deploy aqui embaixo
[04:33 - 04:37] Como ele já tem a imagem
[04:37 - 04:38] Ele já vai iniciar, ó
[04:38 - 04:39] Pode ver
[04:39 - 04:40] Já iniciou inclusive dois
[04:40 - 04:41] Tá vendo?
[04:41 - 04:43] Eu vou abrir um pra vocês verem aqui, pessoal
[04:43 - 04:44] Eu vou vir aqui e vou abrir um
[04:44 - 04:46] Olha só, pessoal
[04:46 - 04:48] Ele iniciou o processo
[04:48 - 04:50] E já não falou que vai rodar
[04:50 - 04:51] Não vai rodar a migration pra mim
[04:51 - 04:54] Então já resolveu o meu problema
[04:54 - 04:56] A migration já rodou
[04:56 - 04:58] Ele não tem que rodar agora
[04:58 - 05:00] E eu vou fazer a mesma coisa
[05:00 - 05:02] Lançar o stack agora do worker
[05:02 - 05:04] Vou vir aqui no worker
[05:04 - 05:06] Eu vou copiar o meu worker
[05:06 - 05:09] E vou colar no portainer
[05:09 - 05:14] Copia aqui o nome do serviço
[05:14 - 05:16] Põe como nome do stack
[05:16 - 05:18] E dá um deploy
[05:18 - 05:21] Se você for observar o worker
[05:21 - 05:23] Ele também já vai aparecer aqui, ó
[05:23 - 05:25] Vamos em log
[05:25 - 05:26] Tá lá
[05:26 - 05:28] Worker tá pronto
[05:28 - 05:30] Concorrência de 10
[05:30 - 05:31] Prontinho, pessoal
[05:31 - 05:33] Isso aqui é o suficiente
[05:33 - 05:36] Pra você poder considerar o seu NATN
[05:36 - 05:38] Como instalado no servidor
[05:38 - 05:39] No meu caso aqui, ó
[05:39 - 05:40] Eu vou ter um editor
[05:40 - 05:42] Eu vou ter dois webhooks
[05:42 - 05:44] E eu vou ter um worker
[05:44 - 05:46] Esse aqui é o kit inicial
[05:46 - 05:47] Com isso daqui
[05:47 - 05:49] Você vai rodar por muito tempo o seu NATN
[05:49 - 05:50] Tá?
[05:50 - 05:51] Não precisa de mais que isso
[05:51 - 05:52] Luiz, a minha operação
[05:52 - 05:53] Ela já é grande
[05:53 - 05:54] Aí sim
[05:54 - 05:55] Vai lá
[05:55 - 05:57] Faz o curso de escalabilidade
[05:57 - 05:59] E você vai conseguir rodar legal aí
[05:59 - 06:00] O seu setup
[06:00 - 06:00] Tá?
[06:00 - 06:01] Mas isso aqui, pessoal
[06:01 - 06:02] De início
[06:02 - 06:04] Já pode considerar ele
[06:04 - 06:05] Como instalado
[06:05 - 06:05] Obrigado.

---

## 📄 Transcrição Integral Contínua

E agora pessoal, eu vou instalar então o N8N no Swarm, então olha só, repassando aqui, configuramos lá o DNS, esperamos propagar o DNS, configuramos o stack, os três stacks, então a gente configurou o worker, o webhook, o editor, a gente criou o banco de dados e agora eu vou vir aqui e eu vou instalar
Pessoal, aqui no curso, por eu ter que explicar para vocês, é meio maçante, eu sei, tá? Mas vocês vão ver na prática, no dia a dia, que vocês fazem isso aqui em 5 minutos, é rápido mesmo, tá?
Mas eu recomendo pessoal, que você faça de novo esse curso, uma, duas, três vezes e principalmente faça mais vezes, eu aprendi a instalar, e toda aplicação que eu faço pessoal, eu faço assim, eu instalo ela 10 vezes, literalmente, esses dias mesmo eu estava até brinquei no grupo ali que o DigitalOcean me bloqueou
Tanto vps que eu criei e apaguei, porque eu já faço uma rotina normal, diária do sistema, de rodar o setup no DigitalOcean do instalador, para ver se não mudou nada, né?
Porque eles podem mudar alguma coisa lá também, né? E aí somando isso, mais os meus testes, eu, vira e mexe, eu recebo um bloqueiozinho lá, eu abro o ticket no suporte e explico, ó, estou testando
Mas nada melhor do que isso aí pessoal, não precisa ficar pagando, criando, você pode formatar a máquina e fazer de novo
Mas pega essa milhagem pessoal, instala, paga, instala, paga, instala, paga, para você poder pegar a manha de fazer isso daqui
É um processo, literalmente só 5 minutinhos, você configura tudo aqui e você consegue instalar o seu sistema
E aqui pessoal, a regra vai ser a seguinte, como eu já tenho o DNS lançado e o banco cadastrado, e está tudo prontinho aqui no meu stack
Eu sempre vou rodar, eu sempre vou começar pelo editor
Então eu vou clicar no editor, eu vou copiar aqui o stack do meu editor
Você vai dar um CTRL C nele, tá pessoal? De novo, tá gente? De novo, o stack na máquina, tá bom?
Copia ele, vem aqui no stack do Portainer e cola
Eu vou vir aqui, ó, eu vou colar o meu stack
Feito isso, pessoal, eu tenho que nomear ele, certo?
Eu vou vir aqui, ó, vou pegar o meu nome do serviço
O stack vai ser net in editor
O mesmo nome do serviço
E vem aqui no deploy
Pessoal, eu não vou rodar o webhook worker
Enquanto não estiver rodando o editor
Por quê? Já contei pra vocês
As migrations
Então eu vou deixar que sempre o editor rode as migrations
Pessoal, e é importante
Os três podem rodar migrations
Esse que é o problema
O Anet, ele não filtrou isso aí pra gente
Então eu vou rodar o editor
Eu vou esperar ele rodar as migrations
Eu vou esperar ele subir
Aí eu posso rodar o webhook worker
Nunca rode os três ao mesmo tempo
Ou rode o editor
O webhook e o worker
Enquanto estiver rodando aqui o editor, tá?
Então você vai poder ver, pessoal
Que ele vai vir aqui, ó
Deixa eu achar aqui o NHN
Ele vai fazer o download
Ele fica lá como preparing lá
Vai ficar baixando a imagem
Acabou de baixar a imagem
Ele vira running
Se você vem aqui agora na sua listagem
Tá ele aqui, ó
NHN editor
Eu vou clicar aqui
E vou vir em logs
Aqui, pessoal, vocês vão ver o log
Olha aqui pra vocês, pessoal
É aqui que mora o perigo
Tá?
Essa aqui é a dica de ouro
Do professor pra vocês aí, tá?
Vou vir aqui
Vou puxar mais linhas
Ó
Inicializando o NHN
Primeira linha, ó
Inicializando o NHN
NHN pronto
Migrations in progress
Não para esse processo
Pessoal, eu não posso parar
O processo de migration
Ele tá fazendo uma série
De modificações do banco
Então, olha só
Um monte, pessoal
Um monte, ó
Enquanto eu não acabar isso daqui
Ele não vinha aqui pra mim assim, ó
E falar, ó
O editor agora está acessível
Eu não vou rodar os outros stacks
Isso aqui, pessoal
É o seguinte
Daqui a pouquinho eu vou falar mais com vocês
Sobre
Atualização
Mas vale também pra atualização, tá?
Então, rodou tudo
Agora que ele rodou tudo
Eu vou vir aqui, ó
E eu vou rodar agora
O segundo stack
No meu caso aqui, ó
É o webhook
Então eu vou vir aqui
Eu vou copiar
E eu vou colar aqui o webhook
Vou copiar o nome do serviço
E pôr como nome do stack
E vou dar um deploy aqui embaixo
Como ele já tem a imagem
Ele já vai iniciar, ó
Pode ver
Já iniciou inclusive dois
Tá vendo?
Eu vou abrir um pra vocês verem aqui, pessoal
Eu vou vir aqui e vou abrir um
Olha só, pessoal
Ele iniciou o processo
E já não falou que vai rodar
Não vai rodar a migration pra mim
Então já resolveu o meu problema
A migration já rodou
Ele não tem que rodar agora
E eu vou fazer a mesma coisa
Lançar o stack agora do worker
Vou vir aqui no worker
Eu vou copiar o meu worker
E vou colar no portainer
Copia aqui o nome do serviço
Põe como nome do stack
E dá um deploy
Se você for observar o worker
Ele também já vai aparecer aqui, ó
Vamos em log
Tá lá
Worker tá pronto
Concorrência de 10
Prontinho, pessoal
Isso aqui é o suficiente
Pra você poder considerar o seu NATN
Como instalado no servidor
No meu caso aqui, ó
Eu vou ter um editor
Eu vou ter dois webhooks
E eu vou ter um worker
Esse aqui é o kit inicial
Com isso daqui
Você vai rodar por muito tempo o seu NATN
Tá?
Não precisa de mais que isso
Luiz, a minha operação
Ela já é grande
Aí sim
Vai lá
Faz o curso de escalabilidade
E você vai conseguir rodar legal aí
O seu setup
Tá?
Mas isso aqui, pessoal
De início
Já pode considerar ele
Como instalado
Obrigado.
