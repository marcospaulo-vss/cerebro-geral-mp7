---
tipo: transcricao-aula
curso: Formação - Promova Web
especialista: Luiz Eduardo Oliveira Fonseca (Promovaweb)
modulo: "03. Integração N8N"
submodulo: "9 Integração do MySQL com N8N (Módulo Intermediário)"
tag: "#F244"
message_id: 246
tamanho_mb: 186.06
atualizado: 2026-10-19
---

# #F244 112. Usando Paginação no MySQL com N8N

- **Curso:** [[cursos/formacao-promova-web/CURSO|Formação - Promova Web (Luiz Eduardo Fonseca)]]
- **Módulo:** `03. Integração N8N` | **Submódulo:** `9 Integração do MySQL com N8N (Módulo Intermediário)`
- **Tamanho do Arquivo Original:** `186.06 MB`
- **Cérebro de Referência:** [[cerebros_referencias/Luiz_Eduardo_Promovaweb/PERFIL_E_FRAMEWORKS|Dossiê Promovaweb]]
- **Voltar ao Índice:** [[cursos/formacao-promova-web/00_INDICE_FORMACAO_PROMOVA_WEB|Índice de Aulas]]

---

## ⏱️ Transcrição Detalhada com Carimbos de Tempo

[00:00 - 00:06] Pessoal, nessa aula eu vou mostrar como é que você pode fazer uma paginação no MySQL.
[00:06 - 00:13] A paginação é um assunto que gera muita polêmica na programação, porque tem várias maneiras de fazer.
[00:13 - 00:20] Eu particularmente venho utilizando esse método que eu vou ensinar para vocês aqui no meu MySQL.
[00:20 - 00:25] É uma maneira que eu encontrei de rodar adaptado aqui para a realidade do NETN.
[00:25 - 00:31] É claro que se você for montar um sistema, for fazer a programação do sistema, você vai utilizar de uma outra maneira, com offset, com limite.
[00:32 - 00:33] Tem várias maneiras de fazer.
[00:34 - 00:40] Mas o que se encaixou melhor no NETN, e é o que eu uso aqui em produção, eu faço nas consultorias para os clientes,
[00:41 - 00:42] é esse modo que eu vou utilizar aqui.
[00:42 - 00:50] Esse workflow está disponível para download para vocês e vocês podem utilizar ele como modelo para começar os seus workflows,
[00:50 - 00:53] as suas rotinas de sincronização de dados, por exemplo.
[00:53 - 01:01] Então aqui eu vou abrir esse MySQL, eu vou configurar aqui a minha credencial, e eu uso essa query aqui.
[01:01 - 01:08] Eu vou aplicar um comandinho floor no ID, para poder gerar as páginas.
[01:08 - 01:12] Eu vou depois agrupar pela página, eu vou gerar uma listagem das páginas.
[01:13 - 01:18] Esse 50 aqui é o número de páginas de registro que eu quero por página.
[01:18 - 01:22] Então quando você vai fazer uma paginação, você tem que informar dois parâmetros.
[01:22 - 01:29] A página que você quer, e o limite de registros por página, para ele poder fazer o cálculo e montar a paginação.
[01:30 - 01:36] Nesse exemplo aqui, eu estou utilizando 50, então eu vou separar o meu banco de dados por páginas de 50 registros.
[01:37 - 01:43] É o suficiente por a gente ir trabalhar rápido, eu não vou sobrecarregar ele, e eu vou conseguir ler o meu banco de dados em lotes, tá bom?
[01:44 - 01:50] Então se você quiser uma paginação maior ou menor, é só você vir aqui e trocar esse valor dos 50.
[01:50 - 01:51] Eu vou rodar esse node.
[01:52 - 02:00] Ele vai gerar para mim uma série de listas, uma lista com vários registros, de acordo com o número de registros do meu banco de dados.
[02:00 - 02:03] Então no meu caso aqui, eu tenho 300 leads no banco de dados.
[02:03 - 02:07] Eu estou separando por 50, então vai gerar 6 páginas para mim.
[02:07 - 02:11] E olha só que legal, o Ntn, ele trabalha em forma de loop.
[02:12 - 02:27] Então eu vou pegar a primeira página, eu vou aplicar ela no MySQL, eu vou voltar, eu vou ter o número da segunda página, eu vou rodar a consulta, eu vou ter o terceiro, eu vou rodar a consulta, e assim eu vou fazer o meu loop, até acabar as páginas do meu MySQL, tá?
[02:27 - 02:32] É a maneira que eu encontrei na realidade do Ntn mais simples e mais fácil para trabalhar.
[02:33 - 02:38] Então olha só, eu tenho aqui então do 0 ao 6, tá bom?
[02:38 - 02:42] Como eu usei o floor, ele vai arredondar o número para baixo, então vai ser do 0 ao 6.
[02:43 - 02:46] Eu preciso que seja do 0 ao 6 mesmo, então não pode ser do 1 ao 7, tá?
[02:47 - 02:50] É uma continha que ele faz, daqui a pouco eu vou mostrar para vocês.
[02:50 - 02:58] Eu vou separar aqui o splitting batches, para poder pegar a primeira página, eu vou pôr no splitting batches e eu vou rodar esses dados aqui.
[02:59 - 03:03] Depois eu pego a segunda página, coloco no splitting batches e rodo o meu workflow.
[03:03 - 03:12] Assim eu desafogo totalmente o meu banco de dados, eu desafogo o Ntn, eu posso trabalhar com volume grande de dados, mas sempre em bloquinhos menores, tá bom?
[03:14 - 03:20] Aí no meu MySQL aqui, deixa eu rodar os nodes anteriores para vocês verem, vai vir para mim aqui a página 0, né?
[03:20 - 03:25] Eu vou montar, eu tenho que montar, pessoal, a mesma consulta que eu fiz aqui, né?
[03:25 - 03:26] Então eu coloquei esse where aqui, ó.
[03:28 - 03:36] Todos os contatos que tenha o campo email não está vazio, eu tenho que rodar essa mesma consulta aqui no meu MySQL depois, tá?
[03:36 - 03:46] A diferença é que, olha só, eu vou rodar o ID, email, first name, from leads, where emails, not null, mesma consulta, limite 50, certo?
[03:46 - 03:50] Eu estou pegando 50 registros, é o mesmo limite que eu coloquei aqui, tá?
[03:50 - 03:56] Estou dividindo por 50, aqui eu estou pondo limite 50, só que a minha página aqui, deixa eu rodar ele aqui,
[03:57 - 04:04] só que a minha página, eu vou pegar o valor que está vindo da paginação e eu vou multiplicar por 50 para poder fazer o meu offset.
[04:04 - 04:10] Então eu vou rodar o workflow inteiro para vocês verem, não dê como por ter um splitting batch ali, ele dá erro na hora que roda em partes, né?
[04:11 - 04:13] Então o meu workflow vai rodar sete vezes, né?
[04:13 - 04:17] Porque eu tenho aqui sete registros, e aí o que vai acontecer?
[04:18 - 04:24] Ele vai rodar esse loop, ele vai uma vez no banco para a página 1, depois vai para a página 2, depois vai para a página 3,
[04:24 - 04:26] terminou, acabou de executar o meu workflow.
[04:26 - 04:29] Então aqui, ó, ele rodou sete vezes, tá?
[04:29 - 04:37] Então olha só, se eu for olhar aquele meu histórico do MySQL, ó, aqui ele rodou limite 50, offset zero.
[04:37 - 04:39] Então estou pegando do primeiro registro, tá?
[04:39 - 04:42] No 2, ó, ele pegou a página 1, certo?
[04:42 - 04:44] Veio aqui para a minha página 1, ó.
[04:44 - 04:48] A página 1, então, vai do 50, limite 50, offset 50.
[04:49 - 04:50] Como que é o offset?
[04:51 - 04:55] Então eu estou lendo 300 registros do banco de dados, limitado a 50.
[04:56 - 04:58] Só não põe o offset, ele lê os primeiros 50.
[04:59 - 05:04] A hora que eu coloco o offset, eu falo para ele, ó, me leia 50, dando um offset de 50.
[05:05 - 05:09] Ou seja, eu estou pulando 50 registros e lendo os próximos 50 registros.
[05:10 - 05:13] A página 2 vai ser 100 o offset.
[05:13 - 05:16] Então ele vai ler 50 pulando os primeiros 100.
[05:17 - 05:17] Por quê?
[05:17 - 05:24] Porque a página 0 eu leio o primeiro lote, a página 1 eu leio o segundo, a página 2 eu leio o terceiro, e por aí vai.
[05:24 - 05:27] Essa que é a maneira de você fazer uma paginação no MySQL, tá?
[05:29 - 05:34] Então aí ele vai rodar, né, até que ele roda no final aqui, e carregou lá os 288 leads que eu tenho no meu mount.
[05:35 - 05:40] Exatamente esse valor que tem aqui, ó, do 50 dando um offset de 300 nele, né?
[05:40 - 05:44] Então ele viu que não tem mais nada para rodar depois, e aí acabou de executar o meu workflow.
[05:44 - 05:51] Esse daqui, pessoal, é a maneira mais simples que eu encontrei de você poder carregar e utilizar paginação no NTN.
[05:52 - 05:55] É claro que você vai encontrar por aí diversas maneiras de fazer isso.
[05:55 - 05:59] Não existe o certo ou o errado, é só mesmo a questão de maneira de fazer.
[06:00 - 06:03] Nas minhas consultorias, eu venho utilizando isso daqui dessa maneira,
[06:03 - 06:06] porque eu acho que fica mais simples adaptado para o NTN.
[06:06 - 06:10] Eu já vou colocar no Node o número de registros, o número de entradas ali,
[06:11 - 06:12] de cada uma das páginas.
[06:12 - 06:18] Eu poderia, por exemplo, pegar esse número e jogar no Habit e fazer uma fila.
[06:18 - 06:22] Então, cada hora que eu pesquisar ali, conforme for crescendo o número de registros,
[06:22 - 06:25] eu vou rodar de manhã, vai ter lá 50 páginas.
[06:25 - 06:28] Então eu vou fazer 50 inserções no meu Habit.
[06:28 - 06:33] E lá no meu Habit, eu faço o offset, de acordo com o ID que entrou,
[06:33 - 06:35] o número da página que entrou.
[06:35 - 06:39] Esse seria o melhor cenário, bem otimizado, inclusive.
[06:39 - 06:42] Você fazer uma fila, você não estressa o seu banco e você garante
[06:42 - 06:48] que todo o seu banco de dados foi contemplado ali pela leitura das páginas.
[06:49 - 06:49] Use em fila.
[06:50 - 06:52] O máximo que você puder utilizar a fila, usa a fila, tá, gente?
[06:53 - 06:57] Então esse modo aqui é o modo mais simples de você estar fazendo paginação.

---

## 📄 Transcrição Integral Contínua

Pessoal, nessa aula eu vou mostrar como é que você pode fazer uma paginação no MySQL.
A paginação é um assunto que gera muita polêmica na programação, porque tem várias maneiras de fazer.
Eu particularmente venho utilizando esse método que eu vou ensinar para vocês aqui no meu MySQL.
É uma maneira que eu encontrei de rodar adaptado aqui para a realidade do NETN.
É claro que se você for montar um sistema, for fazer a programação do sistema, você vai utilizar de uma outra maneira, com offset, com limite.
Tem várias maneiras de fazer.
Mas o que se encaixou melhor no NETN, e é o que eu uso aqui em produção, eu faço nas consultorias para os clientes,
é esse modo que eu vou utilizar aqui.
Esse workflow está disponível para download para vocês e vocês podem utilizar ele como modelo para começar os seus workflows,
as suas rotinas de sincronização de dados, por exemplo.
Então aqui eu vou abrir esse MySQL, eu vou configurar aqui a minha credencial, e eu uso essa query aqui.
Eu vou aplicar um comandinho floor no ID, para poder gerar as páginas.
Eu vou depois agrupar pela página, eu vou gerar uma listagem das páginas.
Esse 50 aqui é o número de páginas de registro que eu quero por página.
Então quando você vai fazer uma paginação, você tem que informar dois parâmetros.
A página que você quer, e o limite de registros por página, para ele poder fazer o cálculo e montar a paginação.
Nesse exemplo aqui, eu estou utilizando 50, então eu vou separar o meu banco de dados por páginas de 50 registros.
É o suficiente por a gente ir trabalhar rápido, eu não vou sobrecarregar ele, e eu vou conseguir ler o meu banco de dados em lotes, tá bom?
Então se você quiser uma paginação maior ou menor, é só você vir aqui e trocar esse valor dos 50.
Eu vou rodar esse node.
Ele vai gerar para mim uma série de listas, uma lista com vários registros, de acordo com o número de registros do meu banco de dados.
Então no meu caso aqui, eu tenho 300 leads no banco de dados.
Eu estou separando por 50, então vai gerar 6 páginas para mim.
E olha só que legal, o Ntn, ele trabalha em forma de loop.
Então eu vou pegar a primeira página, eu vou aplicar ela no MySQL, eu vou voltar, eu vou ter o número da segunda página, eu vou rodar a consulta, eu vou ter o terceiro, eu vou rodar a consulta, e assim eu vou fazer o meu loop, até acabar as páginas do meu MySQL, tá?
É a maneira que eu encontrei na realidade do Ntn mais simples e mais fácil para trabalhar.
Então olha só, eu tenho aqui então do 0 ao 6, tá bom?
Como eu usei o floor, ele vai arredondar o número para baixo, então vai ser do 0 ao 6.
Eu preciso que seja do 0 ao 6 mesmo, então não pode ser do 1 ao 7, tá?
É uma continha que ele faz, daqui a pouco eu vou mostrar para vocês.
Eu vou separar aqui o splitting batches, para poder pegar a primeira página, eu vou pôr no splitting batches e eu vou rodar esses dados aqui.
Depois eu pego a segunda página, coloco no splitting batches e rodo o meu workflow.
Assim eu desafogo totalmente o meu banco de dados, eu desafogo o Ntn, eu posso trabalhar com volume grande de dados, mas sempre em bloquinhos menores, tá bom?
Aí no meu MySQL aqui, deixa eu rodar os nodes anteriores para vocês verem, vai vir para mim aqui a página 0, né?
Eu vou montar, eu tenho que montar, pessoal, a mesma consulta que eu fiz aqui, né?
Então eu coloquei esse where aqui, ó.
Todos os contatos que tenha o campo email não está vazio, eu tenho que rodar essa mesma consulta aqui no meu MySQL depois, tá?
A diferença é que, olha só, eu vou rodar o ID, email, first name, from leads, where emails, not null, mesma consulta, limite 50, certo?
Eu estou pegando 50 registros, é o mesmo limite que eu coloquei aqui, tá?
Estou dividindo por 50, aqui eu estou pondo limite 50, só que a minha página aqui, deixa eu rodar ele aqui,
só que a minha página, eu vou pegar o valor que está vindo da paginação e eu vou multiplicar por 50 para poder fazer o meu offset.
Então eu vou rodar o workflow inteiro para vocês verem, não dê como por ter um splitting batch ali, ele dá erro na hora que roda em partes, né?
Então o meu workflow vai rodar sete vezes, né?
Porque eu tenho aqui sete registros, e aí o que vai acontecer?
Ele vai rodar esse loop, ele vai uma vez no banco para a página 1, depois vai para a página 2, depois vai para a página 3,
terminou, acabou de executar o meu workflow.
Então aqui, ó, ele rodou sete vezes, tá?
Então olha só, se eu for olhar aquele meu histórico do MySQL, ó, aqui ele rodou limite 50, offset zero.
Então estou pegando do primeiro registro, tá?
No 2, ó, ele pegou a página 1, certo?
Veio aqui para a minha página 1, ó.
A página 1, então, vai do 50, limite 50, offset 50.
Como que é o offset?
Então eu estou lendo 300 registros do banco de dados, limitado a 50.
Só não põe o offset, ele lê os primeiros 50.
A hora que eu coloco o offset, eu falo para ele, ó, me leia 50, dando um offset de 50.
Ou seja, eu estou pulando 50 registros e lendo os próximos 50 registros.
A página 2 vai ser 100 o offset.
Então ele vai ler 50 pulando os primeiros 100.
Por quê?
Porque a página 0 eu leio o primeiro lote, a página 1 eu leio o segundo, a página 2 eu leio o terceiro, e por aí vai.
Essa que é a maneira de você fazer uma paginação no MySQL, tá?
Então aí ele vai rodar, né, até que ele roda no final aqui, e carregou lá os 288 leads que eu tenho no meu mount.
Exatamente esse valor que tem aqui, ó, do 50 dando um offset de 300 nele, né?
Então ele viu que não tem mais nada para rodar depois, e aí acabou de executar o meu workflow.
Esse daqui, pessoal, é a maneira mais simples que eu encontrei de você poder carregar e utilizar paginação no NTN.
É claro que você vai encontrar por aí diversas maneiras de fazer isso.
Não existe o certo ou o errado, é só mesmo a questão de maneira de fazer.
Nas minhas consultorias, eu venho utilizando isso daqui dessa maneira,
porque eu acho que fica mais simples adaptado para o NTN.
Eu já vou colocar no Node o número de registros, o número de entradas ali,
de cada uma das páginas.
Eu poderia, por exemplo, pegar esse número e jogar no Habit e fazer uma fila.
Então, cada hora que eu pesquisar ali, conforme for crescendo o número de registros,
eu vou rodar de manhã, vai ter lá 50 páginas.
Então eu vou fazer 50 inserções no meu Habit.
E lá no meu Habit, eu faço o offset, de acordo com o ID que entrou,
o número da página que entrou.
Esse seria o melhor cenário, bem otimizado, inclusive.
Você fazer uma fila, você não estressa o seu banco e você garante
que todo o seu banco de dados foi contemplado ali pela leitura das páginas.
Use em fila.
O máximo que você puder utilizar a fila, usa a fila, tá, gente?
Então esse modo aqui é o modo mais simples de você estar fazendo paginação.
