---
tipo: transcricao-aula
curso: Formação - Promova Web
especialista: Luiz Eduardo Oliveira Fonseca (Promovaweb)
modulo: "01. Configuração da VPS"
submodulo: "1. Hetzner"
tag: "#F005"
message_id: 7
tamanho_mb: 148.93
atualizado: 2026-10-19
---

# #F005 05. Configurando uma VPS para Banco de Dados

- **Curso:** [[cursos/formacao-promova-web/CURSO|Formação - Promova Web (Luiz Eduardo Fonseca)]]
- **Módulo:** `01. Configuração da VPS` | **Submódulo:** `1. Hetzner`
- **Tamanho do Arquivo Original:** `148.93 MB`
- **Cérebro de Referência:** [[cerebros_referencias/Luiz_Eduardo_Promovaweb/PERFIL_E_FRAMEWORKS|Dossiê Promovaweb]]
- **Voltar ao Índice:** [[cursos/formacao-promova-web/00_INDICE_FORMACAO_PROMOVA_WEB|Índice de Aulas]]

---

## ⏱️ Transcrição Detalhada com Carimbos de Tempo

[00:00 - 00:09] Pessoal, aqui no nosso curso, eu vou utilizar, apesar de ser um curso nível 1, eu vou montar um Swarm com vocês, com duas máquinas.
[00:09 - 00:23] Assim, vocês, desde o início, desde o começo, vocês vão adotar uma ótima, ótima prática, não é nem uma boa prática, é uma ótima prática de vocês poderem separar o banco de dados da aplicação.
[00:23 - 00:35] Então, isso aqui, pessoal, é o mínimo, tá? Eu nem tô falando de escalabilidade, que vai ser muito bom pra você, isso sim, eu tô falando, pessoal, do mínimo de organização, é o mínimo pra você.
[00:36 - 00:48] O que eu gostaria muito, muito que vocês evitassem, é utilizar uma máquina só. Por quê, pessoal? Tecnicamente, funciona, mas os sistemas, eles são expansivos.
[00:48 - 00:55] O que quer dizer isso daí, pessoal? Quer dizer que o Maltic, o NHN, o Chatute, eles vão crescer ao longo do tempo.
[00:56 - 01:04] Então, quanto mais tempo passar que vocês utilizarem essas aplicações, mais espaço em disco, o banco de dados desses caras vão crescer, eles vão utilizar.
[01:05 - 01:14] Então, quando eu uso uma máquina só, pessoal, naquela mesma máquina, eu vou ter o banco de dados crescendo, eu vou ter as imagens dos sistemas, os códigos fontes dos sistemas,
[01:14 - 01:17] uma log, eu vou ter um monte de coisa pra um disco só.
[01:18 - 01:25] Pessoal, hoje em dia, pessoal, vocês aí têm o HD externo que vocês usam, o celular de vocês tem backup também, vocês já compram o celular com disco grande.
[01:26 - 01:28] Tá, então, qual que é a minha recomendação, pessoal?
[01:29 - 01:37] Eu vou ter uma máquina onde vai ficar só os meus bancos de dados, vai ficar meu Postgre, meu MySQL e o Redis,
[01:37 - 01:40] e uma outra máquina onde vai ficar a aplicação.
[01:40 - 01:46] Do ponto de vista técnico, pessoal, isso aqui é muito importante, porque a máquina de banco de dados,
[01:46 - 01:53] ela precisa sempre estar o mais livre possível, porque o banco é o que vai ter mais prioridade de processamento da sua máquina.
[01:54 - 01:56] Já a máquina de aplicação, pessoal, nem tanto.
[01:57 - 01:58] Às vezes a máquina de aplicação está de boa.
[01:59 - 02:01] Ela está sobrecarregando o banco, mas ela mesmo está de boa.
[02:02 - 02:04] Então, é legal separar esse papel.
[02:04 - 02:08] O banco vai ter o espaço dele, o banco vai ter a CPU dele, a memória dele,
[02:08 - 02:12] e a aplicação vai ter o espaço dela, a CPU e a memória dela.
[02:12 - 02:14] E aí, pessoal, um não conflita com o outro.
[02:14 - 02:17] São duas partes importantíssimas da sua aplicação,
[02:18 - 02:22] que aqui no curso eu sugiro pra vocês que desde o começo,
[02:22 - 02:25] qualquer sistema, qualquer projetinho que vocês pegarem pra fazer aí, pessoal,
[02:26 - 02:29] duas máquinas, uma pra aplicação, uma pro banco de dados,
[02:29 - 02:31] pra você ter o mínimo.
[02:31 - 02:33] Isso aqui, pessoal, é o mínimo, tá?
[02:33 - 02:35] Vocês viram o preço da máquina.
[02:35 - 02:36] Não é caro, pessoal.
[02:36 - 02:37] Então, vamos lá.
[02:37 - 02:39] Tem que ter essa separação aí, tá bom?
[02:40 - 02:43] Então, aqui, eu vou criar mais uma máquina.
[02:43 - 02:44] Só que pra essa máquina, pessoal,
[02:45 - 02:46] eu não vou precisar alocar um IP pra ela.
[02:47 - 02:49] Eu só vou alocar IP pro Manager.
[02:49 - 02:51] Essa máquina vai usar a mesma rede interna
[02:51 - 02:53] e o mesmo Placement Group.
[02:53 - 02:54] Então, agora vai ficar mais fácil.
[02:55 - 02:57] Eu vou vir aqui, eu vou colocar essa máquina
[02:57 - 02:59] no mesmo lugar que tá a minha aplicação,
[02:59 - 03:01] no nosso caso aqui é Ashburn,
[03:01 - 03:03] vai ser um Debian 12 também,
[03:04 - 03:06] uma CPU compartilhada.
[03:06 - 03:07] Eu vou pegar aqui essa máquina
[03:07 - 03:10] de três CPUs e quatro gigas.
[03:10 - 03:12] Pessoal, é banco de dados.
[03:12 - 03:14] Se você for somar tudo ali, pessoal,
[03:14 - 03:16] tá muito em conta esse projeto aqui.
[03:16 - 03:18] Vocês vão colocar um Chatute,
[03:18 - 03:19] um NHN, um Maltic,
[03:19 - 03:20] um Typebot, uma Evolution.
[03:21 - 03:22] É sistema pra caramba.
[03:22 - 03:23] Tem que ter recurso,
[03:23 - 03:25] tem que ter máquina, tá bom?
[03:26 - 03:27] Eu vou vir aqui,
[03:27 - 03:29] eu vou desabilitar o IPv6,
[03:29 - 03:31] eu só vou deixar o IPv4,
[03:31 - 03:34] eu vou marcar a opção de Privy Network
[03:34 - 03:36] e eu vou escolher a minha rede.
[03:36 - 03:38] Não pode pular isso daqui, tá, pessoal?
[03:39 - 03:40] Não vou colocar SH agora,
[03:40 - 03:41] não vou pôr volume,
[03:41 - 03:42] não vou fazer firewall agora.
[03:43 - 03:44] Vou habilitar o backup.
[03:44 - 03:46] Essa máquina aqui, pessoal, olha.
[03:46 - 03:47] Pessoal,
[03:48 - 03:50] tem que ter backup, tá?
[03:50 - 03:51] Tem que ter backup.
[03:51 - 03:52] Não vem com história.
[03:53 - 03:55] Mas no banco de dados,
[03:55 - 03:56] tem que ter backup.
[03:57 - 03:58] Ah, Luiz, a minha aplicação,
[03:58 - 03:59] o meu manager,
[03:59 - 04:00] eu posso deixar sem backup?
[04:00 - 04:01] Se você gosta, pessoal,
[04:01 - 04:03] de viver a vida no limite,
[04:03 - 04:03] beleza.
[04:04 - 04:05] Ah, Luiz, eu gosto de emoção,
[04:06 - 04:06] entendeu?
[04:06 - 04:06] Beleza,
[04:06 - 04:08] roda aquela máquina sem backup.
[04:09 - 04:10] Pra viver na emoção mesmo,
[04:10 - 04:11] viver no limite, né?
[04:12 - 04:13] Mas o banco não, pessoal.
[04:13 - 04:14] O banco é loucura,
[04:14 - 04:15] é barato.
[04:15 - 04:16] Vocês viram o preço ali.
[04:17 - 04:19] É muito caro perder a informação,
[04:19 - 04:19] pessoal.
[04:19 - 04:21] Então, não cometam esse erro
[04:21 - 04:24] de não habilitar o backup aqui.
[04:24 - 04:26] Eu vou escolher o meu Plansman Group.
[04:27 - 04:27] Eu vou vir aqui embaixo
[04:27 - 04:28] e eu vou escrever o nome.
[04:30 - 04:32] Banco de dados 01.
[04:33 - 04:33] Olha lá.
[04:33 - 04:34] Ah, Luiz,
[04:34 - 04:35] eu posso pôr nome em inglês?
[04:35 - 04:35] Pode.
[04:36 - 04:36] Eu posso pôr um outro nome?
[04:37 - 04:37] Pode.
[04:37 - 04:38] Pessoal,
[04:38 - 04:39] o nome é o que for mais prático
[04:39 - 04:40] pra vocês, tá?
[04:41 - 04:42] Então, banco de dados 01.
[04:42 - 04:45] Mesma regra de utilizar a numeração
[04:45 - 04:45] com zero, né?
[04:45 - 04:47] O leading zero, que chama.
[04:47 - 04:48] E o manager, então,
[04:48 - 04:49] eu tenho o manager 01,
[04:49 - 04:50] onde vai rodar a aplicação.
[04:50 - 04:52] E eu tenho o banco de dados 01,
[04:52 - 04:54] onde só vão rodar os bancos de dados.
[04:55 - 04:55] Então, eu vou vir aqui, pessoal.
[04:56 - 04:56] Olha lá.
[04:56 - 04:57] R$ 8,96.
[04:57 - 04:58] Ficou o mesmo preço da outra.
[04:59 - 05:00] Eu vou criar também essa máquina aqui.
[05:01 - 05:01] Então, agora,
[05:01 - 05:03] eu vou ter duas máquinas
[05:03 - 05:05] aqui pro meu swarming.
[05:05 - 05:06] Uma máquina é o meu manager,
[05:06 - 05:09] outra máquina é o meu banco de dados.
[05:09 - 05:09] Isso aqui, pessoal,
[05:10 - 05:10] é o mínimo.
[05:11 - 05:12] Luiz, mas vai ficar caro.
[05:12 - 05:13] Beleza, pessoal.
[05:13 - 05:14] Vai ficar um preço justo.
[05:15 - 05:16] Eu posso pegar a máquina menor?
[05:17 - 05:17] Pode também,
[05:17 - 05:18] sem problema, pessoal.
[05:18 - 05:19] Mas você vai ter que fazer
[05:19 - 05:20] um upgrade mais rápido.
[05:20 - 05:21] Essa máquina aqui,
[05:21 - 05:22] ela vai durar um bom tempo, viu?
[05:23 - 05:24] Essa máquina aqui vai durar
[05:24 - 05:24] um bom tempo.
[05:25 - 05:26] Mas você pode, sim,
[05:27 - 05:29] pegar a sua máquina,
[05:30 - 05:30] uma máquina menor,
[05:31 - 05:31] caso você queira,
[05:31 - 05:33] e depois você vai fazendo
[05:33 - 05:34] o upgrade dela sem problema.
[05:34 - 05:35] Mas essa daqui,
[05:35 - 05:36] a gente definiu ela aqui
[05:36 - 05:37] como o mínimo
[05:37 - 05:38] pra rodar bem
[05:38 - 05:39] as aplicações.
[05:39 - 05:40] Obrigado.

---

## 📄 Transcrição Integral Contínua

Pessoal, aqui no nosso curso, eu vou utilizar, apesar de ser um curso nível 1, eu vou montar um Swarm com vocês, com duas máquinas.
Assim, vocês, desde o início, desde o começo, vocês vão adotar uma ótima, ótima prática, não é nem uma boa prática, é uma ótima prática de vocês poderem separar o banco de dados da aplicação.
Então, isso aqui, pessoal, é o mínimo, tá? Eu nem tô falando de escalabilidade, que vai ser muito bom pra você, isso sim, eu tô falando, pessoal, do mínimo de organização, é o mínimo pra você.
O que eu gostaria muito, muito que vocês evitassem, é utilizar uma máquina só. Por quê, pessoal? Tecnicamente, funciona, mas os sistemas, eles são expansivos.
O que quer dizer isso daí, pessoal? Quer dizer que o Maltic, o NHN, o Chatute, eles vão crescer ao longo do tempo.
Então, quanto mais tempo passar que vocês utilizarem essas aplicações, mais espaço em disco, o banco de dados desses caras vão crescer, eles vão utilizar.
Então, quando eu uso uma máquina só, pessoal, naquela mesma máquina, eu vou ter o banco de dados crescendo, eu vou ter as imagens dos sistemas, os códigos fontes dos sistemas,
uma log, eu vou ter um monte de coisa pra um disco só.
Pessoal, hoje em dia, pessoal, vocês aí têm o HD externo que vocês usam, o celular de vocês tem backup também, vocês já compram o celular com disco grande.
Tá, então, qual que é a minha recomendação, pessoal?
Eu vou ter uma máquina onde vai ficar só os meus bancos de dados, vai ficar meu Postgre, meu MySQL e o Redis,
e uma outra máquina onde vai ficar a aplicação.
Do ponto de vista técnico, pessoal, isso aqui é muito importante, porque a máquina de banco de dados,
ela precisa sempre estar o mais livre possível, porque o banco é o que vai ter mais prioridade de processamento da sua máquina.
Já a máquina de aplicação, pessoal, nem tanto.
Às vezes a máquina de aplicação está de boa.
Ela está sobrecarregando o banco, mas ela mesmo está de boa.
Então, é legal separar esse papel.
O banco vai ter o espaço dele, o banco vai ter a CPU dele, a memória dele,
e a aplicação vai ter o espaço dela, a CPU e a memória dela.
E aí, pessoal, um não conflita com o outro.
São duas partes importantíssimas da sua aplicação,
que aqui no curso eu sugiro pra vocês que desde o começo,
qualquer sistema, qualquer projetinho que vocês pegarem pra fazer aí, pessoal,
duas máquinas, uma pra aplicação, uma pro banco de dados,
pra você ter o mínimo.
Isso aqui, pessoal, é o mínimo, tá?
Vocês viram o preço da máquina.
Não é caro, pessoal.
Então, vamos lá.
Tem que ter essa separação aí, tá bom?
Então, aqui, eu vou criar mais uma máquina.
Só que pra essa máquina, pessoal,
eu não vou precisar alocar um IP pra ela.
Eu só vou alocar IP pro Manager.
Essa máquina vai usar a mesma rede interna
e o mesmo Placement Group.
Então, agora vai ficar mais fácil.
Eu vou vir aqui, eu vou colocar essa máquina
no mesmo lugar que tá a minha aplicação,
no nosso caso aqui é Ashburn,
vai ser um Debian 12 também,
uma CPU compartilhada.
Eu vou pegar aqui essa máquina
de três CPUs e quatro gigas.
Pessoal, é banco de dados.
Se você for somar tudo ali, pessoal,
tá muito em conta esse projeto aqui.
Vocês vão colocar um Chatute,
um NHN, um Maltic,
um Typebot, uma Evolution.
É sistema pra caramba.
Tem que ter recurso,
tem que ter máquina, tá bom?
Eu vou vir aqui,
eu vou desabilitar o IPv6,
eu só vou deixar o IPv4,
eu vou marcar a opção de Privy Network
e eu vou escolher a minha rede.
Não pode pular isso daqui, tá, pessoal?
Não vou colocar SH agora,
não vou pôr volume,
não vou fazer firewall agora.
Vou habilitar o backup.
Essa máquina aqui, pessoal, olha.
Pessoal,
tem que ter backup, tá?
Tem que ter backup.
Não vem com história.
Mas no banco de dados,
tem que ter backup.
Ah, Luiz, a minha aplicação,
o meu manager,
eu posso deixar sem backup?
Se você gosta, pessoal,
de viver a vida no limite,
beleza.
Ah, Luiz, eu gosto de emoção,
entendeu?
Beleza,
roda aquela máquina sem backup.
Pra viver na emoção mesmo,
viver no limite, né?
Mas o banco não, pessoal.
O banco é loucura,
é barato.
Vocês viram o preço ali.
É muito caro perder a informação,
pessoal.
Então, não cometam esse erro
de não habilitar o backup aqui.
Eu vou escolher o meu Plansman Group.
Eu vou vir aqui embaixo
e eu vou escrever o nome.
Banco de dados 01.
Olha lá.
Ah, Luiz,
eu posso pôr nome em inglês?
Pode.
Eu posso pôr um outro nome?
Pode.
Pessoal,
o nome é o que for mais prático
pra vocês, tá?
Então, banco de dados 01.
Mesma regra de utilizar a numeração
com zero, né?
O leading zero, que chama.
E o manager, então,
eu tenho o manager 01,
onde vai rodar a aplicação.
E eu tenho o banco de dados 01,
onde só vão rodar os bancos de dados.
Então, eu vou vir aqui, pessoal.
Olha lá.
R$ 8,96.
Ficou o mesmo preço da outra.
Eu vou criar também essa máquina aqui.
Então, agora,
eu vou ter duas máquinas
aqui pro meu swarming.
Uma máquina é o meu manager,
outra máquina é o meu banco de dados.
Isso aqui, pessoal,
é o mínimo.
Luiz, mas vai ficar caro.
Beleza, pessoal.
Vai ficar um preço justo.
Eu posso pegar a máquina menor?
Pode também,
sem problema, pessoal.
Mas você vai ter que fazer
um upgrade mais rápido.
Essa máquina aqui,
ela vai durar um bom tempo, viu?
Essa máquina aqui vai durar
um bom tempo.
Mas você pode, sim,
pegar a sua máquina,
uma máquina menor,
caso você queira,
e depois você vai fazendo
o upgrade dela sem problema.
Mas essa daqui,
a gente definiu ela aqui
como o mínimo
pra rodar bem
as aplicações.
Obrigado.
