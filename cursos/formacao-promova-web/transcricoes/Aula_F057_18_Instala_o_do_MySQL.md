---
tipo: transcricao-aula
curso: Formação - Promova Web
especialista: Luiz Eduardo Oliveira Fonseca (Promovaweb)
modulo: "02. Setup das Aplicações"
submodulo: "2 Configuração dos Sistemas Base"
tag: "#F057"
message_id: 59
tamanho_mb: 284.58
atualizado: 2026-10-19
---

# #F057 18. Instalação do MySQL

- **Curso:** [[cursos/formacao-promova-web/CURSO|Formação - Promova Web (Luiz Eduardo Fonseca)]]
- **Módulo:** `02. Setup das Aplicações` | **Submódulo:** `2 Configuração dos Sistemas Base`
- **Tamanho do Arquivo Original:** `284.58 MB`
- **Cérebro de Referência:** [[cerebros_referencias/Luiz_Eduardo_Promovaweb/PERFIL_E_FRAMEWORKS|Dossiê Promovaweb]]
- **Voltar ao Índice:** [[cursos/formacao-promova-web/00_INDICE_FORMACAO_PROMOVA_WEB|Índice de Aulas]]

---

## ⏱️ Transcrição Detalhada com Carimbos de Tempo

[00:00 - 00:16] Olá pessoal, tudo jóia? Nesse curso eu vou mostrar para vocês como instalar e configurar o MySQL 8. Pessoal, o MySQL 8 no nosso curso vai ser usado pelo Maltic e pelo WordPress, tá bom?
[00:16 - 00:29] Então, Luiz, eu não vou utilizar nem o Maltic nem o WordPress, então pessoal, faz esse curso aqui, mas não necessariamente precisa instalar no servidor, só essas duas aplicações vão fazer o uso do MySQL por enquanto aqui na Promovweb, tá bom?
[00:29 - 00:37] Mas é importante que vocês instalem e aprendam a instalar, até porque em algum momento vocês vão instalar um WordPress ou um Maltic no servidor de vocês, tá bom?
[00:38 - 00:56] Aqui pessoal, nesse curso eu vou utilizar o Percona, então é assim pessoal, o MySQL ele era open source, ele era aberto, a Sun comprou o MySQL, a Oracle comprou a Sun, nesse período todo ele ficou um binário fechado, então ele não é mais open source, né?
[00:58 - 01:02] Mas existem os forks, existem outros sistemas, né?
[01:02 - 01:10] Como por exemplo o MariaDB e o próprio Percona que ainda herdaram esse código fonte de quando o MySQL era mais aberto, tá pessoal?
[01:10 - 01:16] Então é um MySQL, só que é um MySQL feito por outra empresa que não é a Oracle, tá?
[01:17 - 01:29] Então no caso do Percona pessoal, é um dos melhores MySQL que vocês vão encontrar por aí, pra Maltic não tem outro, não se usa MySQL normal com Maltic e não se usa MariaDB com Maltic.
[01:29 - 01:44] A gente sempre usa o Percona pela característica do próprio Maltic de ficar escrevendo 24 horas por dia no banco de dados e algumas consultinhas mais pesadinhas que eles fazem também, então acaba que o Percona se dá melhor.
[01:44 - 01:59] Ele tem um motor de banco de dados diferente também, que não é o Winodb, é o ExtraDb, que possui mais otimizações, configurações ali, pra trabalhar melhor complicações, por exemplo, como o caso do Maltic, tá?
[01:59 - 02:02] E aqui pessoal, no nosso caso, a gente vai usar a versão 8 do MySQL.
[02:03 - 02:13] Então o MySQL 5.7, que ele descansa em paz, usamos ele por muito tempo, eu usei o MySQL 5.7 por pelo menos uns 15 anos da minha vida, né?
[02:13 - 02:18] E não sinto saudades, estamos agora já há um bom tempo usando a versão 8.
[02:19 - 02:24] E aqui no Docker Hub, pessoal, vocês vão encontrar a tag aqui ó, 8, só 8.
[02:25 - 02:31] Então quer dizer o quê? Qualquer atualização que tiver no MySQL 8, ele vai comportar.
[02:32 - 02:37] Então pode ser o 8.0, pode ser o 8.1, mas se for o 9, ele não pega.
[02:38 - 02:40] Então eu vou utilizar o MySQL 8.
[02:40 - 02:47] Assim, pessoal, eu fixo a tag dele, assim eu fixo a versão dele, nessa versão major, né?
[02:47 - 02:50] Nessa versão maior, que é a versão 8 do MySQL.
[02:51 - 02:58] Então isso significa que eu nunca vou utilizar o 5 e nem qualquer nova versão que surja, que não seja a versão 8.
[02:58 - 03:02] Luiz, eu queria fixar aqui ó, a 8.0.
[03:02 - 03:05] Então você pode vir aqui ó, e utilizar a versão 8.0.
[03:06 - 03:11] Qualquer nova versão que surja dentro da 8.0, você vai conseguir fazer updates nela.
[03:12 - 03:15] Mas ele nunca vai pra 8.1, por exemplo, tá?
[03:15 - 03:19] Então pessoal, como você pode ver aqui ó, tá na versão 8.0.36.
[03:21 - 03:28] Não, então tá, tem bastante versão já, bastante versão minor do MySQL pra poder rodar.
[03:28 - 03:28] Tá bom?
[03:28 - 03:33] Então eu vou focar com vocês no curso na versão 8 do MySQL, que já é a versão há um bom tempo aí.
[03:33 - 03:40] É a versão mantida, é a versão que as aplicações estão utilizando já, já são compatíveis há muitos anos.
[03:41 - 03:44] Não compensa utilizar aqui o 5.7, tá pessoal?
[03:44 - 03:48] Já compensa você começar a utilizar aqui uma SQL 8.
[03:48 - 03:52] No nosso caso aqui, eu vou usar o Percona 8 com vocês.
[03:53 - 03:58] Pessoal, e pra ajudar vocês aí, já deixei aqui pra download pra vocês esse arquivinho aqui ó.
[03:58 - 04:04] Um único stack, pra que vocês possam configurar aí o seu MySQL 8.
[04:05 - 04:06] No nosso caso aqui é o Percona 8.
[04:07 - 04:13] Então vamos começar o stack pessoal, pelo começo, pra que vocês entendam aqui as configurações dele, tá?
[04:13 - 04:18] Então eu tenho aqui ó, em Services, eu vou definir então esse meu servidor interno do meu Docker,
[04:18 - 04:19] que eu vou chamar de MySQL.
[04:20 - 04:25] Quando eu vou configurar o Maltic, quando eu for configurar o WordPress, ele pergunta qual que é o hostname do banco de dados.
[04:26 - 04:29] Eu vou colocar o nome do serviço, eu vou colocar MySQL.
[04:29 - 04:32] Eu não preciso colocar nenhum IP, nada disso, tá bom?
[04:32 - 04:35] Aqui pessoal, eu tô definindo a imagem então do Percona 8.
[04:36 - 04:38] Só pra ficar aqui a fim de exemplo, tá?
[04:39 - 04:42] O Percona pessoal, ele é uma imagem oficial do Docker.
[04:43 - 04:48] Isso significa que ele não pertence a nenhuma organização, ele não pertence ao Percona.
[04:48 - 04:51] Agora, essa imagem pertence ao próprio Docker.
[04:52 - 04:55] Por isso que aqui na hora que eu declaro ela, eu não ponho aquela barra.
[04:55 - 04:58] Então eu poderia ter aqui, por exemplo, Percona, barra Percona.
[04:58 - 05:04] Como ela passou a ser uma imagem oficial, eu só declaro o nome da imagem em dois pontos a tag.
[05:04 - 05:06] Então no meu caso aqui eu quero a 8, tá?
[05:06 - 05:12] Então eu vou utilizar todas as versões da série 8 do Percona.
[05:12 - 05:16] Ele nunca vai utilizar nenhuma outra versão que não seja uma versão 8 do Percona.
[05:16 - 05:18] É assim que vocês lidam com o banco de dados.
[05:19 - 05:21] É assim que vocês versionam o banco de dados.
[05:21 - 05:23] Tem que fixar a versão ali, tá?
[05:23 - 05:26] Principalmente fixar a versão major, tá bom pessoal?
[05:27 - 05:29] Que é o primeiro número da versão ali, tá?
[05:29 - 05:32] Então o MySQL permite isso, maravilhoso.
[05:32 - 05:36] Eu queria que todos os sistemas permitissem que a gente fizesse esse tipo de versionamento.
[05:36 - 05:39] Nem todos são assim, mas vamos aproveitar aqui.
[05:39 - 05:47] Pessoal, aqui no Command, eu falei para vocês que o Command serve para a gente passar parâmetro para a aplicação.
[05:47 - 05:53] Então o Entry Point é o próprio comando MySQL, mas eu não preciso definir ele nesse stack aqui.
[05:53 - 05:56] Então por isso que a gente não tem um Entry Point aqui nesse stack.
[05:56 - 05:58] Mas nós temos aqui um Command, tá?
[05:59 - 06:04] Então pessoal, eu vou passar para o MySQL uma série de parâmetros de linha de comando
[06:04 - 06:10] para que na hora que suba o servidor, ele já suba o servidor com essas configurações.
[06:10 - 06:16] Então aqui por exemplo, como a gente usa, o português do Brasil usa caracteres especiais, acentos.
[06:16 - 06:20] Hoje em dia, a gente salva muito emoji em banco de dados, tudo.
[06:20 - 06:27] Eu tenho que utilizar o UTF-8 MB4 como o char set do MySQL.
[06:27 - 06:32] Então aqui pessoal, esses dois parâmetros aqui, eles informam que toda vez que eu for criar um banco
[06:32 - 06:37] e eu não especificar nada, ele vai por padrão utilizar isso daqui.
[06:37 - 06:43] Toda vez que eu for criar uma tabela e eu não especificar nada, por padrão, ele vai utilizar isso daqui.
[06:43 - 06:49] Então vai ficar padrão no seu servidor MySQL, esse char set e esse collation aqui, tá bom?
[06:49 - 06:53] Porque senão, toda vez que eu for criar um banco e uma tabela, eu vou ter que especificar lá.
[06:53 - 06:56] E aí o dev esquece, tem sistema que não faz isso.
[06:56 - 07:00] Para não correr risco, a gente já coloca isso como padrão no banco, tá?
[07:00 - 07:03] Aqui pessoal, tem um ponto importante que é o seguinte.
[07:04 - 07:09] Esse MySQL aqui, eu vou recomendar para vocês ele só para usar com o Maltic e o WordPress.
[07:10 - 07:13] Luiz, eu tenho uma outra aplicação que precisa do MySQL.
[07:14 - 07:18] Aí eu recomendo que vocês criem um outro MySQL aqui no seu form para ela.
[07:18 - 07:22] É só você lançar um outro stack com outro nome de serviço.
[07:22 - 07:25] Não pode ter dois stacks com o mesmo nome de conversão sobre isso, né?
[07:25 - 07:29] Então eu posso sim ter o MySQL 1 e o MySQL 2.
[07:29 - 07:30] Por quê, pessoal?
[07:30 - 07:31] Por causa desse cara aqui, ó.
[07:31 - 07:33] O Maltic precisa que eu habilite essa opção.
[07:34 - 07:35] Para o WordPress, tanto faz.
[07:35 - 07:38] O WordPress não faz uso disso, mas o Maltic faz.
[07:38 - 07:42] Então por eu desabilitar o SQL Mode, por eu limpar o SQL Mode,
[07:43 - 07:48] pode ser que alguma outra aplicação fique incompatível com isso daqui.
[07:48 - 07:49] Então, recomendo.
[07:49 - 07:52] Luiz, eu quero ter o MySQL aqui para o Maltic e um outro MySQL
[07:52 - 07:55] para outras aplicações que eu tenho aqui que usam o MySQL.
[07:55 - 07:56] Beleza, pessoal.
[07:56 - 07:57] Ou então testa.
[07:57 - 07:59] Vê se vai funcionar bem assim, tá bom?
[07:59 - 08:02] Se funcionar bem assim, pode usar esse MySQL aqui mesmo, tá?
[08:03 - 08:06] Aqui, pessoal, o MySQL na versão 8, ele mudou a autenticação dele.
[08:06 - 08:10] Então eu estou informando que o padrão aqui é continuar usando o senha,
[08:10 - 08:13] porque o WordPress trabalha assim e o Maltic trabalham assim,
[08:13 - 08:15] especificando senha para o MySQL.
[08:16 - 08:19] Eu aumentei, né, esse valor aqui, pessoal, é 128.
[08:19 - 08:22] Eu aumentei para 512 o número do pacote,
[08:22 - 08:24] porque o Maltic usa isso.
[08:24 - 08:27] Às vezes o Maltic busca um segmento, busca um e-mail,
[08:27 - 08:31] busca uma série de contatos e é muita informação que está trafegando ali.
[08:31 - 08:36] Então eu tenho 512 MB de buffer para poder fazer essa utilização.
[08:36 - 08:40] É buffer para dar sobra aí, é melhor sobrado que faltar, tá, pessoal?
[08:41 - 08:45] E aqui eu estou especificando que eu vou querer rodar o meu MySQL na porta 3306.
[08:46 - 08:48] Luiz, consigo mudar a porta do MySQL?
[08:48 - 08:49] Consegue, pessoal.
[08:49 - 08:53] Primeiro você vai vir aqui e vai modificar essa porta aqui.
[08:53 - 08:56] Então eu estou iniciando o MySQL em outra porta,
[08:57 - 09:02] depois vocês vão vir aqui embaixo em portos e colocar o outro número que vocês vão utilizar, tá bom?
[09:02 - 09:05] Então basicamente é isso aqui em relação ao Command.
[09:05 - 09:11] Estou colocando o nosso MySQL na nossa rede do Swarm para que as aplicações,
[09:11 - 09:14] o Maltic, o WordPress, possam encontrar esse MySQL.
[09:15 - 09:21] E aqui, pessoal, como eu já protegi a porta no FIRO, eu vou deixar para vocês essa porta já exposta.
[09:21 - 09:23] Luiz, eu não preciso.
[09:23 - 09:31] Então você vai ali e vai remover aquelas duas linhas ou comentar aquelas duas linhas para que você não fique com ela exposta.
[09:31 - 09:36] Lembrando, pessoal, se você não configurou o FIRO, fica atento, tá?
[09:36 - 09:41] Fica atento porque você está expondo uma porta para o mundo aí e pode ter uma invasão.
[09:42 - 09:44] Então tem que colocar o FIRO, tá, pessoal?
[09:44 - 09:46] Por que eu vou expor a porta?
[09:46 - 09:49] Porque eu quero conectar a minha máquina aqui nesse servidor.
[09:49 - 09:52] Então eu vou deixar essa porta exposta.
[09:52 - 09:52] Por quê?
[09:52 - 09:54] Porque eu configurei um FIRO, eu bloqueei o mundo inteiro.
[09:54 - 09:59] Eu só liberei a minha máquina para poder acessar essa porta 3306 aqui do MySQL.
[09:59 - 10:02] Luiz, não quero, não preciso, não vou fazer isso.
[10:02 - 10:03] Então você vem aqui, ó.
[10:04 - 10:07] Hashtag no ports, hashtag no 3306.
[10:07 - 10:12] Comentou, pessoal, esse recurso está desabilitado no seu MySQL.
[10:12 - 10:16] Então agora você tem o MySQL rodando, a porta está exposta dentro da rede do Docker,
[10:16 - 10:20] mas não está exposta para o mundo, caso você desabilite esse recurso.
[10:20 - 10:25] Pessoal, o MySQL, ele salva todos os dados do seu banco de dados na pasta, por padrão, né?
[10:25 - 10:27] Barra var lib MySQL.
[10:28 - 10:31] Então eu vou colocar essa pasta num volume, porque caso reinicie o container,
[10:32 - 10:35] caso eu faça algum tipo de update no container,
[10:36 - 10:38] os meus dados do banco de dados não vão se perder.
[10:38 - 10:41] Se eu não colocar esse volume aqui, pessoal, eu vou rodar um banco de dados.
[10:41 - 10:44] Assim que eu reiniciar o container, eu apago todos os meus dados.
[10:45 - 10:46] Então tem que deixar fixo aqui, tá?
[10:47 - 10:48] Está certinho desse jeito aqui, tá bom?
[10:49 - 10:54] Luiz, eu criei outro MySQL, eu vou ter cinco MySQL no meu servidor.
[10:54 - 10:57] Então além de mudar o nome do serviço, pessoal, vai ter que mudar o nome do volume também, tá?
[10:58 - 11:00] Cada MySQL vai ter que ter o seu próprio volume,
[11:00 - 11:04] caso você rode vários MySQL no seu servidor, tá bom?
[11:04 - 11:06] O que roda SAS, né? Gosta de fazer assim.
[11:07 - 11:12] E aqui, pessoal, nas variáveis de ambiente, eu vou especificar a senha do MySQL.
[11:12 - 11:15] Então, por padrão, pessoal, o MySQL vai ter um usuário root,
[11:16 - 11:18] o Docker vai utilizar esse usuário root,
[11:19 - 11:21] e eu vou especificar aqui qual que é a senha.
[11:22 - 11:24] Pessoal, evita colocar caracteres especiais.
[11:25 - 11:28] Faz uma senha longa, mas não coloca caracteres especiais na sua senha
[11:28 - 11:30] por diversos motivos, tá, pessoal?
[11:31 - 11:32] De novo, tá, gente?
[11:32 - 11:34] O MySQL está bloqueado.
[11:34 - 11:37] Então, por mais que a pessoa saiba da minha senha do MySQL,
[11:38 - 11:39] eu não permiti a conexão.
[11:40 - 11:43] Então é uma barreira a mais que você põe de segurança.
[11:43 - 11:46] Mas, claro que o principal é a pessoa nunca saber a sua senha.
[11:47 - 11:50] Mas caso vaze por algum motivo, o firewall protege, tá bom?
[11:51 - 11:53] Então aqui você vai especificar essa senha,
[11:53 - 11:55] que depois, lá na frente, no Malti, no WordPress,
[11:56 - 11:58] a gente vai utilizar para poder configurar essas aplicações.
[11:59 - 12:01] E o MySQL, pessoal, para quem vai usar o Metabase,
[12:02 - 12:05] para poder gerar aí relatório, construir seus relatórios,
[12:06 - 12:08] eu estou informando para o MySQL
[12:08 - 12:11] que é para ele trabalhar no modo América Fortaleza,
[12:12 - 12:14] que é o nosso time zone aqui, não é a São Paulo, tá, pessoal?
[12:14 - 12:16] Acaba sendo Fortaleza mesmo, tá?
[12:16 - 12:18] Então, desse modo aqui, o MySQL vai...
[12:18 - 12:20] eu vou forçar o motor do MySQL a entender
[12:20 - 12:23] que eu estou a menos três horas aqui,
[12:23 - 12:24] menos duas horas, né?
[12:24 - 12:26] De time zone, tá bom?
[12:26 - 12:28] Então, importantíssima essa variável aqui.
[12:28 - 12:31] O MySQL não roda replicável,
[12:31 - 12:33] então ele é replicado com uma réplica.
[12:34 - 12:35] Eu vou rodar ele, pessoal.
[12:36 - 12:39] Lembra que a gente configurou o nosso Swarm?
[12:39 - 12:41] Então eu tenho aqui, ó, se eu vier aqui em Swarm,
[12:41 - 12:43] eu consigo ver as minhas máquinas, olha lá.
[12:43 - 12:44] Então eu vou ter o meu manager,
[12:44 - 12:47] e eu vou ter aqui, ó, banco de dados 01.
[12:47 - 12:49] Então eu vou informar aqui, pessoal, ó,
[12:49 - 12:51] eu vou tirar esse node role daqui,
[12:52 - 12:54] e eu vou colocar essa cara aqui, ó,
[12:54 - 12:55] node hostname,
[12:56 - 12:59] banco de dados 01.
[13:00 - 13:00] Opa!
[13:02 - 13:03] Olha lá, banco de dados 01.
[13:03 - 13:05] Eu estou informando para o Docker
[13:05 - 13:07] que eu quero pegar esse stack aqui,
[13:07 - 13:07] esse MySQL,
[13:08 - 13:09] e rodar ele naquele servidor
[13:09 - 13:12] que o nome dele chama banco de dados 01.
[13:13 - 13:14] Por isso que é importante, pessoal,
[13:14 - 13:15] lá na hora de criar a VPS,
[13:16 - 13:19] vocês já criarem a VPS com nome legal
[13:19 - 13:21] para poder ter esse hostname aqui, ok,
[13:21 - 13:23] e ser mais fácil você poder manipular ele
[13:23 - 13:25] aqui no Docker.
[13:25 - 13:28] Então, ó, banco de dados 01, tá?
[13:28 - 13:30] E aqui eu vou ter que especificar esse mesmo nome aqui,
[13:31 - 13:32] banco de dados 01.
[13:32 - 13:33] Então, na hora que eu rodar esse stack,
[13:34 - 13:35] eu vou rodar ele no manager,
[13:35 - 13:36] eu vou no manager,
[13:36 - 13:38] no portainer executar ele,
[13:38 - 13:40] mas ele vai ser alocado lá
[13:40 - 13:41] para aquela VPS.
[13:41 - 13:43] Então, ele vai usar os recursos daquela VPS,
[13:43 - 13:44] ele não vai usar o recurso do manager.
[13:45 - 13:46] E aqui, pessoal,
[13:46 - 13:48] vocês vão definir alguns limites
[13:48 - 13:49] para o MySQL.
[13:50 - 13:51] No meu caso, pessoal,
[13:51 - 13:53] se eu for olhar aqui, né, ó,
[13:53 - 13:55] essa máquina, banco de dados 01,
[13:55 - 13:57] ela tem 3 CPUs
[13:57 - 13:58] e 4 GB de memória.
[13:59 - 14:00] Então, pessoal,
[14:00 - 14:01] eu vou alocar uma CPU
[14:01 - 14:03] só para o MySQL por enquanto.
[14:03 - 14:05] Então, eu estou reservando 33%
[14:05 - 14:07] da minha máquina para ele, tá bom?
[14:08 - 14:09] Eu poderia vir aqui, ó,
[14:09 - 14:09] e colocar 3 também.
[14:10 - 14:12] Então, eu reservaria as 3 CPUs
[14:12 - 14:12] para eu utilizar,
[14:13 - 14:14] mas não é uma boa prática.
[14:14 - 14:15] Eu recomendo, pessoal,
[14:15 - 14:16] que aos poucos,
[14:16 - 14:18] ao avançar do tempo,
[14:18 - 14:20] você vai aumentando
[14:20 - 14:22] esses limites aqui, tá?
[14:22 - 14:23] Que você vai aumentando.
[14:23 - 14:24] A gente viu lá no curso de Portainer
[14:24 - 14:26] que eu tenho lá o botãozinho Stats
[14:26 - 14:27] que eu consigo acompanhar
[14:27 - 14:29] o consumo de CPU e memória
[14:29 - 14:30] do meu container.
[14:30 - 14:31] Então, na hora que eu vi
[14:31 - 14:33] que a CPU está muito alta do MySQL
[14:33 - 14:34] ou que a memória está muito alta
[14:34 - 14:35] do MySQL,
[14:35 - 14:36] eu vou vir aqui
[14:36 - 14:37] nesses CPUs
[14:37 - 14:38] e nesse Memory
[14:38 - 14:39] e eu vou dar um pouquinho mais
[14:39 - 14:41] de CPU para ele.
[14:41 - 14:42] No caso da memória, pessoal,
[14:42 - 14:44] são números inteiros.
[14:44 - 14:45] No caso da CPU,
[14:45 - 14:46] pode ser fracionado.
[14:47 - 14:47] Então, aqui, ó,
[14:47 - 14:48] eu estou dando uma CPU e meia
[14:48 - 14:49] para ele.
[14:49 - 14:50] 1.5,
[14:50 - 14:51] 1.50, né,
[14:51 - 14:53] aqui de CPU, tá?
[14:53 - 14:54] É um número inteiro, tá bom?
[14:55 - 14:56] Então, aqui eu dou uma CPU,
[14:57 - 14:59] eu posso dar 1.9 CPU,
[14:59 - 15:00] eu posso dar 2 CPU,
[15:01 - 15:02] 2.5 CPU,
[15:02 - 15:03] você decide,
[15:03 - 15:03] tá?
[15:03 - 15:05] Mas eu recomendo que no começo,
[15:05 - 15:05] no início,
[15:05 - 15:06] para pequenas aplicações,
[15:07 - 15:08] começa com esse valor base
[15:08 - 15:10] e com esse valor base
[15:10 - 15:11] você vai avançando.
[15:12 - 15:13] E como eu defini aqui em cima,
[15:13 - 15:13] pessoal,
[15:14 - 15:14] um volume
[15:14 - 15:16] chamado MySQL Data,
[15:16 - 15:17] eu vim aqui embaixo, ó,
[15:17 - 15:18] e defini esse volume
[15:18 - 15:19] MySQL Data
[15:19 - 15:20] e coloquei ele
[15:20 - 15:21] como external.
[15:21 - 15:22] A gente já conversou sobre isso
[15:22 - 15:24] no curso de stack.
[15:24 - 15:25] E o mesmo para a rede, né?
[15:25 - 15:26] A rede se chama
[15:26 - 15:27] Networks,
[15:27 - 15:27] Swarm Public,
[15:28 - 15:28] então você vai ver aí
[15:28 - 15:29] qual que é o nome da rede
[15:29 - 15:32] que você tem no seu sistema.
[15:33 - 15:33] Luiz,
[15:33 - 15:34] como que eu vejo
[15:34 - 15:34] o nome da rede?
[15:35 - 15:35] De novo, pessoal,
[15:36 - 15:36] aqui no Portainer,
[15:36 - 15:37] vocês vão ver aqui, ó,
[15:37 - 15:38] Networks,
[15:39 - 15:40] vocês vão ver aqui, ó,
[15:40 - 15:40] aqui ó,
[15:40 - 15:41] Rede Overlay, ó,
[15:41 - 15:42] eu vou ter aqui, ó,
[15:42 - 15:42] Networks,
[15:42 - 15:43] Swarm Public.
[15:44 - 15:45] Então aqui você vai encontrar
[15:45 - 15:46] qual que é a rede Overlay.
[15:47 - 15:47] Quando a gente criou,
[15:48 - 15:49] rodou o comandinho, né,
[15:49 - 15:49] para criar a rede,
[15:49 - 15:50] a gente criou uma rede
[15:50 - 15:51] do tipo Overlay, tá bom?
[15:51 - 15:53] Então é ali que você vai ver
[15:53 - 15:54] o nome da sua rede,
[15:54 - 15:55] mas, de novo, pessoal,
[15:55 - 15:56] é só você ter essa colinha aí, tá?
[15:56 - 15:58] Se você seguiu aqui o curso,
[15:58 - 15:59] o nome da sua rede vai ser
[15:59 - 16:00] Networks,
[16:00 - 16:01] Swarm Public,
[16:01 - 16:03] não precisa mudar nada, tá bom?
[16:03 - 16:04] Mas se você gosta de customizar,
[16:05 - 16:06] é importante ficar atento
[16:06 - 16:07] que tem que mudar aqui embaixo
[16:07 - 16:09] e tem que mudar aqui em cima
[16:09 - 16:10] do Networks.
[16:10 - 16:11] Pessoal, isso aqui, ó,
[16:12 - 16:14] é simples configurar uma MySQL,
[16:14 - 16:16] você protegeu já o seu MySQL
[16:16 - 16:17] com uma senha forte aqui
[16:17 - 16:18] e também com o Firewall.
[16:19 - 16:20] Definimos padrões
[16:20 - 16:22] para o nosso MySQL,
[16:22 - 16:23] agora é só rodar ele
[16:23 - 16:24] no nosso servidor.
[16:25 - 16:26] Pessoal, uma vez, então,
[16:26 - 16:27] que eu já configurei aqui
[16:27 - 16:28] o meu stack,
[16:28 - 16:29] e, de novo, tá, gente,
[16:29 - 16:30] só para reforçar,
[16:30 - 16:31] só para ser chato
[16:31 - 16:32] vocês brigarem comigo depois,
[16:33 - 16:34] eu editei o arquivo
[16:34 - 16:35] no meu computador,
[16:35 - 16:37] eu vou copiar esse arquivo
[16:37 - 16:38] e eu vou colar lá
[16:38 - 16:39] no meu Portainer, tá bom?
[16:39 - 16:40] Então eu não estou editando
[16:40 - 16:41] ele no Portainer.
[16:42 - 16:43] Aqui no curso, pessoal,
[16:43 - 16:45] eu vou usar essa senha fraca aqui
[16:45 - 16:46] que é mais prático
[16:46 - 16:47] para poder gravar as aulas,
[16:47 - 16:48] tá bom?
[16:48 - 16:50] Mas eu recomendo fortemente
[16:50 - 16:51] que você venha aqui
[16:51 - 16:52] e crie uma senha forte.
[16:53 - 16:54] Eu vou deixar um link
[16:54 - 16:55] para vocês aqui, tá,
[16:55 - 16:56] para que vocês possam usar
[16:56 - 16:58] um gerador de senha forte,
[16:58 - 16:58] tá bom?
[16:58 - 16:59] Mas você pode pôr a senha
[16:59 - 17:00] que você quiser.
[17:01 - 17:02] Só não recomendo, pessoal,
[17:02 - 17:03] que vocês fiquem repetindo senha
[17:03 - 17:04] em servidores.
[17:05 - 17:05] Cada servidor que você configurar,
[17:06 - 17:06] pessoal,
[17:06 - 17:07] crie uma senha nova para ele,
[17:07 - 17:08] crie uma senha longa para ele, tá?
[17:09 - 17:11] Usa esse link que está aqui na descrição
[17:11 - 17:13] para que você possa gerar a senha.
[17:14 - 17:16] Então, para instalar o MySQL efetivamente,
[17:16 - 17:17] pessoal, olha que difícil que é.
[17:18 - 17:18] Eu vou copiar o stack.
[17:19 - 17:21] Então, já configurei tudo certinho, né?
[17:22 - 17:23] Eu vou vir no meu Portainer,
[17:23 - 17:25] eu vou vir aqui em stacks,
[17:25 - 17:26] adicionar stack
[17:26 - 17:29] e eu vou colar aqui, ó,
[17:29 - 17:29] esse stack.
[17:30 - 17:32] Não vou editar aqui
[17:32 - 17:33] porque ele já vem pronto
[17:33 - 17:34] da minha máquina, tá?
[17:34 - 17:36] Eu vou copiar, pessoal,
[17:36 - 17:37] esse nome aqui do serviço,
[17:37 - 17:38] e eu vou colocar o nome do serviço
[17:38 - 17:40] como o nome do stack também.
[17:40 - 17:42] Então, o meu stack é MySQL,
[17:42 - 17:44] o meu serviço é MySQL, tá, pessoal?
[17:44 - 17:45] Eu vou vir aqui, ó,
[17:45 - 17:46] eu vou desabilitar isso daqui
[17:46 - 17:48] porque eu só tenho um usuário
[17:48 - 17:48] no meu Portainer,
[17:48 - 17:49] então eu não preciso daquilo ali.
[17:50 - 17:51] E eu vou apertar o botão
[17:51 - 17:52] deploy stack.
[17:53 - 17:54] Pode ver, pessoal,
[17:54 - 17:57] stack é executado ali com sucesso.
[17:58 - 18:00] Se eu vir agora aqui em container,
[18:00 - 18:01] em services,
[18:01 - 18:02] vocês vão ver, pessoal,
[18:02 - 18:03] que já aparece aqui, ó,
[18:03 - 18:03] e olha só,
[18:04 - 18:05] ele tá como preparing.
[18:05 - 18:06] Significa o quê?
[18:06 - 18:07] Significa que o Docker
[18:07 - 18:08] tá baixando essa imagem
[18:08 - 18:10] lá nesse servidor aqui, ó.
[18:10 - 18:11] Não é no meu manager,
[18:12 - 18:13] é lá no meu banco de dados 01.
[18:14 - 18:16] Assim que ele baixar essa imagem
[18:16 - 18:17] lá no banco de dados 01
[18:17 - 18:20] e ele executar o MySQL,
[18:21 - 18:22] ele muda esse cara aqui.
[18:22 - 18:23] Então eu posso atualizar aqui
[18:23 - 18:24] a página, ó.
[18:26 - 18:26] Olha lá, já tá running.
[18:27 - 18:28] Se eu vir agora aqui em containers,
[18:29 - 18:29] olha lá,
[18:29 - 18:30] tá rodando meu MySQL,
[18:31 - 18:32] ele mostra o host, ó.
[18:32 - 18:35] O host é o banco de dados 01.
[18:35 - 18:36] Então o meu MySQL
[18:36 - 18:37] tá funcionando,
[18:37 - 18:38] mas tá rodando
[18:38 - 18:39] lá naquela outra máquina.
[18:40 - 18:41] se eu clicar aqui no MySQL,
[18:41 - 18:42] pessoal,
[18:42 - 18:43] eu vou poder vir aqui, ó,
[18:43 - 18:44] e acompanhar os logs dele.
[18:45 - 18:45] Então olha que legal,
[18:46 - 18:47] aqui eu posso ver todos os logs.
[18:48 - 18:48] Eu viro e mexo,
[18:48 - 18:49] eu peço pra vocês.
[18:49 - 18:50] Pessoal,
[18:50 - 18:51] manda pra mim o log.
[18:51 - 18:52] É só vir aqui
[18:52 - 18:52] e mudar,
[18:53 - 18:54] e clicar nesse botãozinho log.
[18:54 - 18:55] Luiz,
[18:55 - 18:56] eu quero baixar o log
[18:56 - 18:58] pra poder enviar pro suporte.
[18:58 - 19:00] Então vocês vão vir aqui em lines,
[19:00 - 19:01] vão colocar aqui, ó,
[19:01 - 19:02] bastante linha aqui,
[19:02 - 19:03] pode pôr 10 mil,
[19:03 - 19:04] mil, não sei,
[19:04 - 19:06] e clica nesse botãozinho aqui, ó,
[19:06 - 19:06] download logs.
[19:07 - 19:09] Ele vai baixar o arquivo em txt, ó,
[19:09 - 19:11] com todos os logs pra vocês.
[19:11 - 19:12] Esse arquivo aqui é maravilhoso
[19:12 - 19:15] porque vocês vão passar o log pro suporte
[19:15 - 19:16] aqui ou ali no fórum
[19:16 - 19:17] pra gente poder analisar, tá?
[19:18 - 19:19] Fica tranquilo, pessoal,
[19:19 - 19:20] que não tem informação sensível sua
[19:20 - 19:22] aqui nos logs, tá?
[19:22 - 19:23] Dificilmente você vai ver alguma senha,
[19:23 - 19:24] algo assim,
[19:24 - 19:25] nos logs, tá bom?
[19:26 - 19:27] Aqui, pessoal,
[19:27 - 19:29] vocês vão ter também a parte do stats
[19:29 - 19:31] que eu comentei com vocês, né,
[19:31 - 19:31] de vocês virem aqui, ó,
[19:31 - 19:33] e acompanhar o uso da CPU.
[19:34 - 19:35] Então olha só, pessoal,
[19:35 - 19:36] subiu o MySQL,
[19:37 - 19:37] sem nada,
[19:37 - 19:38] não tem nenhuma aplicação rodando.
[19:39 - 19:40] Ele já tá usando aqui, ó,
[19:40 - 19:42] 493 MB de memória,
[19:43 - 19:44] quase 500 MB de memória.
[19:44 - 19:45] Eu dei um giga pra ele, né,
[19:45 - 19:46] de memória,
[19:46 - 19:47] então já tá na metade.
[19:48 - 19:50] E zero CPU,
[19:50 - 19:51] meio por cento de CPU.
[19:51 - 19:53] Luiz, aqui, cara,
[19:53 - 19:54] tá batendo cem por cento,
[19:54 - 19:55] tá batendo lá mil e vinte e quatro,
[19:55 - 19:56] que é o número que eu dei.
[19:57 - 19:58] Aí sim é hora de vir
[19:58 - 19:59] e fazer um update de memória
[19:59 - 20:00] lá no seu stack
[20:00 - 20:01] e depois atualizar aqui
[20:01 - 20:02] no servidor.
[20:03 - 20:04] Luiz, tá batendo cem por cento de CPU,
[20:05 - 20:06] noventa por cento de CPU.
[20:06 - 20:07] É hora de vir aqui
[20:07 - 20:08] e dar mais um pouquinho
[20:08 - 20:10] de CPU pro seu serviço.
[20:10 - 20:11] Tá, pessoal?
[20:11 - 20:12] Então, isso aqui, ó,
[20:12 - 20:13] bem legal mesmo
[20:13 - 20:15] de vocês poderem acompanhar.
[20:16 - 20:16] Tá bom?
[20:16 - 20:17] E por fim, pessoal,
[20:17 - 20:18] vocês vão ter o console.
[20:19 - 20:20] Então, eu vou clicar aqui em console
[20:20 - 20:22] caso eu precise acessar o console
[20:22 - 20:24] do MySQL.
[20:24 - 20:25] Então, aqui, pessoal,
[20:25 - 20:26] vamos tentar o Bash.
[20:26 - 20:27] Às vezes não tem o Bash.
[20:27 - 20:28] Ah, o MySQL tem o Bash, ó.
[20:29 - 20:31] Então, aqui eu tô no console
[20:31 - 20:32] do MySQL
[20:32 - 20:34] pra poder acessar ali o banco de dados
[20:34 - 20:36] e rodar algum comando, tá bom?
[20:36 - 20:37] Lembrando sempre, pessoal,
[20:37 - 20:39] clicou no Conect,
[20:39 - 20:39] no Conector,
[20:40 - 20:41] escolhe um dos três aqui
[20:41 - 20:42] pra gente poder ver.
[20:42 - 20:43] O SH, geralmente,
[20:44 - 20:45] ele vai acessar todos os sistemas,
[20:46 - 20:46] tá, pessoal?
[20:46 - 20:47] O SH é padrão do Linux,
[20:48 - 20:49] mas se tiver o Bash,
[20:49 - 20:49] melhor,
[20:49 - 20:50] porque o Bash
[20:50 - 20:51] é um pouco mais amigável
[20:51 - 20:53] pra gerenciar.
[20:53 - 20:53] Então, facinho, ó,
[20:54 - 20:55] já tô com o meu MySQL
[20:55 - 20:56] rodando aqui no meu servidor.
[20:58 - 20:59] Pessoal, em algum momento
[20:59 - 21:00] vocês vão querer fazer
[21:00 - 21:01] algum tipo de atualização
[21:01 - 21:02] no MySQL.
[21:03 - 21:04] Então, a mais comum
[21:04 - 21:06] é você vir aqui no container
[21:06 - 21:07] e acompanhar mesmo aqui
[21:07 - 21:09] essas estatísticas.
[21:09 - 21:10] Então, por quê, pessoal?
[21:10 - 21:11] Porque a gente não muda
[21:11 - 21:12] tanto versão de banco.
[21:12 - 21:13] A verdade é essa.
[21:13 - 21:14] É muito difícil
[21:14 - 21:14] você ficar mudando
[21:14 - 21:15] versão de banco de dados.
[21:16 - 21:16] Daqui a pouquinho
[21:16 - 21:17] eu vou explicar
[21:17 - 21:18] como é que você mudaria
[21:18 - 21:19] uma versão dele.
[21:19 - 21:20] Mas aqui, pessoal,
[21:20 - 21:21] isso aqui faz parte
[21:21 - 21:21] da sua rotina.
[21:22 - 21:24] Eu recomendo que você coloque
[21:24 - 21:25] no seu monitoramento,
[21:25 - 21:26] que você coloque
[21:26 - 21:27] nas suas tarefas
[21:27 - 21:27] do dia a dia,
[21:28 - 21:29] para que você possa
[21:29 - 21:31] fazer esse acompanhamento aqui,
[21:31 - 21:32] para que você possa
[21:32 - 21:32] uma vez por semana,
[21:32 - 21:33] duas vezes por semana
[21:33 - 21:35] ou durante o lançamento
[21:35 - 21:36] abrir essa tela aqui
[21:36 - 21:37] de stats, né?
[21:37 - 21:38] Então, você vai abrir
[21:38 - 21:38] o container.
[21:39 - 21:40] Isso aqui, pessoal,
[21:40 - 21:41] para todas as aplicações
[21:41 - 21:42] que você precisa gerenciar, tá?
[21:43 - 21:44] Clicar aqui em stats
[21:44 - 21:45] e observar.
[21:45 - 21:46] Você pode até pôr aqui
[21:46 - 21:47] a um segundo.
[21:47 - 21:48] Então, de um em um segundo
[21:48 - 21:49] ele vai buscar aqui
[21:49 - 21:51] informações lá
[21:51 - 21:52] do servidor para vocês.
[21:52 - 21:53] Por quê, pessoal?
[21:53 - 21:54] Para que vocês possam
[21:54 - 21:55] acompanhar o quanto
[21:55 - 21:56] que está sendo usado
[21:56 - 21:56] desse servidor.
[21:57 - 21:58] Aqui no curso,
[21:58 - 21:59] eu defini para vocês
[21:59 - 22:00] um limite aqui, né?
[22:00 - 22:01] Que é um limite base,
[22:02 - 22:03] que é para ter uma base
[22:03 - 22:04] sólida para você poder
[22:04 - 22:05] fazer as suas métricas.
[22:05 - 22:06] Então, um em um.
[22:06 - 22:08] Um giga e uma CPU.
[22:08 - 22:09] Então, pessoal,
[22:09 - 22:11] memória vai até 1024.
[22:11 - 22:12] Então, eu estou usando metade.
[22:13 - 22:14] CPU vai de 0 a 100.
[22:14 - 22:16] Então, ele vai vir aqui, ó.
[22:16 - 22:17] Luiz, eu coloquei
[22:17 - 22:18] duas CPUs.
[22:18 - 22:19] Pessoal,
[22:19 - 22:20] com duas CPUs,
[22:20 - 22:21] vai de 0 a 200.
[22:22 - 22:22] Luiz,
[22:22 - 22:24] coloquei quatro CPUs.
[22:24 - 22:25] Então, vai de 0 a 400.
[22:26 - 22:27] É assim que funciona
[22:27 - 22:29] a métrica aqui do Docker, tá?
[22:29 - 22:29] Então, às vezes
[22:29 - 22:30] aparece 200%.
[22:30 - 22:31] Luiz, está com 200%.
[22:31 - 22:32] É, mas você deu
[22:32 - 22:33] três CPUs para ele.
[22:33 - 22:34] Então, está sobrando
[22:34 - 22:35] recurso ainda aí.
[22:35 - 22:36] Então, pessoal,
[22:36 - 22:37] geralmente você vai
[22:37 - 22:38] verificar aqui.
[22:38 - 22:39] Você vai ver que precisa
[22:39 - 22:40] fazer algum tipo
[22:40 - 22:41] de update.
[22:42 - 22:43] Então, vocês vão vir aqui
[22:43 - 22:43] no seu stack,
[22:43 - 22:44] vão colocar, por exemplo,
[22:44 - 22:47] lá 1.5 CPU para ele, né?
[22:48 - 22:49] Liberar ali um pouquinho
[22:49 - 22:52] mais de memória, por exemplo, né?
[22:52 - 22:53] Aí vocês vão copiar
[22:53 - 22:54] esse stack
[22:54 - 22:55] e vão efetivamente
[22:55 - 22:57] vir aqui, ó,
[22:57 - 22:57] no stacks,
[22:57 - 22:58] mais SQL,
[22:59 - 22:59] editor,
[23:00 - 23:01] e vai colar aqui
[23:01 - 23:03] esse stack
[23:03 - 23:04] com a modificação
[23:04 - 23:05] que você fez.
[23:05 - 23:06] Não modifique direto
[23:06 - 23:07] no portainer.
[23:07 - 23:08] Fez isso, pessoal?
[23:09 - 23:10] Recomendo que vocês
[23:10 - 23:10] cliquem nesse
[23:10 - 23:11] Prune Services.
[23:12 - 23:12] Aqui, pessoal,
[23:12 - 23:13] ele vai fazer o quê?
[23:13 - 23:14] Ele vai limpar
[23:14 - 23:15] o que está lá
[23:15 - 23:16] e vai atualizar
[23:16 - 23:17] esse no lugar.
[23:17 - 23:17] Então, a hora que eu
[23:17 - 23:18] clicar no update aqui,
[23:19 - 23:20] ele vai baixar
[23:20 - 23:21] alguma imagem nova
[23:21 - 23:23] que tem do MySQL e tudo
[23:23 - 23:25] dentro da versão 8
[23:25 - 23:25] porque eu fixei
[23:25 - 23:27] que eu estou usando o 8, tá?
[23:28 - 23:28] E aí ele vai fazer
[23:28 - 23:29] todo esse processo,
[23:29 - 23:31] enfim, até que ele vai lá
[23:31 - 23:33] e vai rodar de novo
[23:33 - 23:34] o MySQL para mim.
[23:34 - 23:35] Agora, esse MySQL aqui,
[23:35 - 23:37] ele tem 1.5 de CPU
[23:37 - 23:40] e 2 GB de memória.
[23:40 - 23:41] Então, conforme vocês
[23:41 - 23:42] forem olhar aqui
[23:42 - 23:42] as estatísticas,
[23:43 - 23:45] depois do seu update,
[23:45 - 23:46] você vai verificar
[23:46 - 23:47] que os gráficos
[23:47 - 23:48] diminuíram.
[23:48 - 23:48] Então, pessoal,
[23:48 - 23:49] vai ser comum
[23:49 - 23:50] você fazer esse tipo
[23:50 - 23:51] de controle, tá?
[23:51 - 23:53] Vai ser um ponto importante.
[23:53 - 23:55] Luiz, quero mudar a versão.
[23:55 - 23:56] Apesar de eu recomendar
[23:56 - 23:57] que você não faça isso,
[23:57 - 23:58] mas eu sei que vocês
[23:58 - 23:58] vão querer fazer
[23:58 - 23:59] em algum momento,
[23:59 - 24:00] é só vir aqui na imagem,
[24:01 - 24:02] escolher a imagem correta,
[24:02 - 24:04] no nosso caso aqui, né?
[24:04 - 24:05] olhar aqui no Percona
[24:05 - 24:06] e ver qual imagem
[24:06 - 24:07] que é que vocês
[24:07 - 24:08] querem utilizar, tá?
[24:09 - 24:10] Ah, Luiz, eu quero usar aqui, ó,
[24:10 - 24:11] PS 8.0.
[24:12 - 24:13] É a mesma imagem, pessoal,
[24:13 - 24:14] mas só para exemplificar
[24:14 - 24:15] para vocês aqui, tá?
[24:15 - 24:16] Então, eu quero usar
[24:16 - 24:17] o PS 8.0.
[24:18 - 24:19] Modifiquei na minha máquina,
[24:19 - 24:21] copiei o conteúdo,
[24:22 - 24:23] eu vou vir aqui
[24:23 - 24:24] no meu container,
[24:24 - 24:25] no stack,
[24:25 - 24:26] editor,
[24:26 - 24:27] eu vou apagar
[24:27 - 24:27] esse stack,
[24:27 - 24:28] eu vou colar
[24:28 - 24:29] esse no lugar
[24:29 - 24:30] e eu vou clicar
[24:30 - 24:31] no Prune Services
[24:31 - 24:31] e vou pedir
[24:31 - 24:32] para ele fazer o repull.
[24:33 - 24:34] Aqui no repull, pessoal,
[24:34 - 24:35] é para vocês,
[24:35 - 24:35] ele vai baixar
[24:35 - 24:36] a imagem nova.
[24:36 - 24:37] Luiz, eu quero fazer
[24:37 - 24:38] um update
[24:38 - 24:39] sem mexer na imagem,
[24:39 - 24:40] então desabilita
[24:40 - 24:42] esse repull aqui
[24:42 - 24:43] que ele não vai baixar
[24:43 - 24:43] para você
[24:43 - 24:44] nenhum tipo de imagem,
[24:45 - 24:45] tá bom?
[24:45 - 24:46] E aí, pessoal,
[24:46 - 24:46] de novo,
[24:46 - 24:47] ele vai apagar
[24:47 - 24:48] o que está rodando,
[24:49 - 24:51] como é a mesma imagem,
[24:51 - 24:52] ele já vai rodar aqui,
[24:52 - 24:52] então pode ver,
[24:52 - 24:53] eu tenho
[24:53 - 24:54] dois perconas aqui
[24:54 - 24:55] mortos
[24:55 - 24:56] com percona 8,
[24:57 - 24:57] essa daqui
[24:57 - 24:58] é a mesma imagem,
[24:58 - 24:59] é só uma tag diferente,
[25:00 - 25:01] então ele não baixou nada,
[25:01 - 25:01] já estava aqui
[25:01 - 25:02] essa imagem, tá?
[25:02 - 25:04] Ela é o mesmo código,
[25:04 - 25:04] tudo igualzinho,
[25:05 - 25:05] ela só tem
[25:05 - 25:07] um nome diferente mesmo.
[25:07 - 25:08] Luiz, atualizei,
[25:08 - 25:08] cara, ó,
[25:08 - 25:09] deu certinho aqui, ó,
[25:09 - 25:10] vindo o log,
[25:10 - 25:11] rodando,
[25:11 - 25:12] pronto para aceitar
[25:12 - 25:13] a conexão aqui, ó,
[25:13 - 25:15] read the power for connections,
[25:15 - 25:15] tudo prontinho,
[25:16 - 25:16] então quer dizer
[25:16 - 25:17] que o seu update aí,
[25:18 - 25:19] seja ele de versão,
[25:19 - 25:20] seja ele de memória,
[25:20 - 25:20] CPU,
[25:21 - 25:21] deu certo,
[25:21 - 25:22] você pode vir aqui, ó,
[25:22 - 25:23] e apagar esses dois vermelhinhos aqui,
[25:24 - 25:25] porque como deu certo,
[25:26 - 25:28] não preciso mais deles aqui,
[25:28 - 25:29] ocupando espaço,
[25:29 - 25:29] tá, pessoal?
[25:29 - 25:29] Então,
[25:30 - 25:31] prontinho,
[25:31 - 25:33] o seu MySQL está atualizado,
[25:33 - 25:33] tanto de versão,
[25:34 - 25:35] quanto de capacidade,
[25:35 - 25:36] quanto de recurso.

---

## 📄 Transcrição Integral Contínua

Olá pessoal, tudo jóia? Nesse curso eu vou mostrar para vocês como instalar e configurar o MySQL 8. Pessoal, o MySQL 8 no nosso curso vai ser usado pelo Maltic e pelo WordPress, tá bom?
Então, Luiz, eu não vou utilizar nem o Maltic nem o WordPress, então pessoal, faz esse curso aqui, mas não necessariamente precisa instalar no servidor, só essas duas aplicações vão fazer o uso do MySQL por enquanto aqui na Promovweb, tá bom?
Mas é importante que vocês instalem e aprendam a instalar, até porque em algum momento vocês vão instalar um WordPress ou um Maltic no servidor de vocês, tá bom?
Aqui pessoal, nesse curso eu vou utilizar o Percona, então é assim pessoal, o MySQL ele era open source, ele era aberto, a Sun comprou o MySQL, a Oracle comprou a Sun, nesse período todo ele ficou um binário fechado, então ele não é mais open source, né?
Mas existem os forks, existem outros sistemas, né?
Como por exemplo o MariaDB e o próprio Percona que ainda herdaram esse código fonte de quando o MySQL era mais aberto, tá pessoal?
Então é um MySQL, só que é um MySQL feito por outra empresa que não é a Oracle, tá?
Então no caso do Percona pessoal, é um dos melhores MySQL que vocês vão encontrar por aí, pra Maltic não tem outro, não se usa MySQL normal com Maltic e não se usa MariaDB com Maltic.
A gente sempre usa o Percona pela característica do próprio Maltic de ficar escrevendo 24 horas por dia no banco de dados e algumas consultinhas mais pesadinhas que eles fazem também, então acaba que o Percona se dá melhor.
Ele tem um motor de banco de dados diferente também, que não é o Winodb, é o ExtraDb, que possui mais otimizações, configurações ali, pra trabalhar melhor complicações, por exemplo, como o caso do Maltic, tá?
E aqui pessoal, no nosso caso, a gente vai usar a versão 8 do MySQL.
Então o MySQL 5.7, que ele descansa em paz, usamos ele por muito tempo, eu usei o MySQL 5.7 por pelo menos uns 15 anos da minha vida, né?
E não sinto saudades, estamos agora já há um bom tempo usando a versão 8.
E aqui no Docker Hub, pessoal, vocês vão encontrar a tag aqui ó, 8, só 8.
Então quer dizer o quê? Qualquer atualização que tiver no MySQL 8, ele vai comportar.
Então pode ser o 8.0, pode ser o 8.1, mas se for o 9, ele não pega.
Então eu vou utilizar o MySQL 8.
Assim, pessoal, eu fixo a tag dele, assim eu fixo a versão dele, nessa versão major, né?
Nessa versão maior, que é a versão 8 do MySQL.
Então isso significa que eu nunca vou utilizar o 5 e nem qualquer nova versão que surja, que não seja a versão 8.
Luiz, eu queria fixar aqui ó, a 8.0.
Então você pode vir aqui ó, e utilizar a versão 8.0.
Qualquer nova versão que surja dentro da 8.0, você vai conseguir fazer updates nela.
Mas ele nunca vai pra 8.1, por exemplo, tá?
Então pessoal, como você pode ver aqui ó, tá na versão 8.0.36.
Não, então tá, tem bastante versão já, bastante versão minor do MySQL pra poder rodar.
Tá bom?
Então eu vou focar com vocês no curso na versão 8 do MySQL, que já é a versão há um bom tempo aí.
É a versão mantida, é a versão que as aplicações estão utilizando já, já são compatíveis há muitos anos.
Não compensa utilizar aqui o 5.7, tá pessoal?
Já compensa você começar a utilizar aqui uma SQL 8.
No nosso caso aqui, eu vou usar o Percona 8 com vocês.
Pessoal, e pra ajudar vocês aí, já deixei aqui pra download pra vocês esse arquivinho aqui ó.
Um único stack, pra que vocês possam configurar aí o seu MySQL 8.
No nosso caso aqui é o Percona 8.
Então vamos começar o stack pessoal, pelo começo, pra que vocês entendam aqui as configurações dele, tá?
Então eu tenho aqui ó, em Services, eu vou definir então esse meu servidor interno do meu Docker,
que eu vou chamar de MySQL.
Quando eu vou configurar o Maltic, quando eu for configurar o WordPress, ele pergunta qual que é o hostname do banco de dados.
Eu vou colocar o nome do serviço, eu vou colocar MySQL.
Eu não preciso colocar nenhum IP, nada disso, tá bom?
Aqui pessoal, eu tô definindo a imagem então do Percona 8.
Só pra ficar aqui a fim de exemplo, tá?
O Percona pessoal, ele é uma imagem oficial do Docker.
Isso significa que ele não pertence a nenhuma organização, ele não pertence ao Percona.
Agora, essa imagem pertence ao próprio Docker.
Por isso que aqui na hora que eu declaro ela, eu não ponho aquela barra.
Então eu poderia ter aqui, por exemplo, Percona, barra Percona.
Como ela passou a ser uma imagem oficial, eu só declaro o nome da imagem em dois pontos a tag.
Então no meu caso aqui eu quero a 8, tá?
Então eu vou utilizar todas as versões da série 8 do Percona.
Ele nunca vai utilizar nenhuma outra versão que não seja uma versão 8 do Percona.
É assim que vocês lidam com o banco de dados.
É assim que vocês versionam o banco de dados.
Tem que fixar a versão ali, tá?
Principalmente fixar a versão major, tá bom pessoal?
Que é o primeiro número da versão ali, tá?
Então o MySQL permite isso, maravilhoso.
Eu queria que todos os sistemas permitissem que a gente fizesse esse tipo de versionamento.
Nem todos são assim, mas vamos aproveitar aqui.
Pessoal, aqui no Command, eu falei para vocês que o Command serve para a gente passar parâmetro para a aplicação.
Então o Entry Point é o próprio comando MySQL, mas eu não preciso definir ele nesse stack aqui.
Então por isso que a gente não tem um Entry Point aqui nesse stack.
Mas nós temos aqui um Command, tá?
Então pessoal, eu vou passar para o MySQL uma série de parâmetros de linha de comando
para que na hora que suba o servidor, ele já suba o servidor com essas configurações.
Então aqui por exemplo, como a gente usa, o português do Brasil usa caracteres especiais, acentos.
Hoje em dia, a gente salva muito emoji em banco de dados, tudo.
Eu tenho que utilizar o UTF-8 MB4 como o char set do MySQL.
Então aqui pessoal, esses dois parâmetros aqui, eles informam que toda vez que eu for criar um banco
e eu não especificar nada, ele vai por padrão utilizar isso daqui.
Toda vez que eu for criar uma tabela e eu não especificar nada, por padrão, ele vai utilizar isso daqui.
Então vai ficar padrão no seu servidor MySQL, esse char set e esse collation aqui, tá bom?
Porque senão, toda vez que eu for criar um banco e uma tabela, eu vou ter que especificar lá.
E aí o dev esquece, tem sistema que não faz isso.
Para não correr risco, a gente já coloca isso como padrão no banco, tá?
Aqui pessoal, tem um ponto importante que é o seguinte.
Esse MySQL aqui, eu vou recomendar para vocês ele só para usar com o Maltic e o WordPress.
Luiz, eu tenho uma outra aplicação que precisa do MySQL.
Aí eu recomendo que vocês criem um outro MySQL aqui no seu form para ela.
É só você lançar um outro stack com outro nome de serviço.
Não pode ter dois stacks com o mesmo nome de conversão sobre isso, né?
Então eu posso sim ter o MySQL 1 e o MySQL 2.
Por quê, pessoal?
Por causa desse cara aqui, ó.
O Maltic precisa que eu habilite essa opção.
Para o WordPress, tanto faz.
O WordPress não faz uso disso, mas o Maltic faz.
Então por eu desabilitar o SQL Mode, por eu limpar o SQL Mode,
pode ser que alguma outra aplicação fique incompatível com isso daqui.
Então, recomendo.
Luiz, eu quero ter o MySQL aqui para o Maltic e um outro MySQL
para outras aplicações que eu tenho aqui que usam o MySQL.
Beleza, pessoal.
Ou então testa.
Vê se vai funcionar bem assim, tá bom?
Se funcionar bem assim, pode usar esse MySQL aqui mesmo, tá?
Aqui, pessoal, o MySQL na versão 8, ele mudou a autenticação dele.
Então eu estou informando que o padrão aqui é continuar usando o senha,
porque o WordPress trabalha assim e o Maltic trabalham assim,
especificando senha para o MySQL.
Eu aumentei, né, esse valor aqui, pessoal, é 128.
Eu aumentei para 512 o número do pacote,
porque o Maltic usa isso.
Às vezes o Maltic busca um segmento, busca um e-mail,
busca uma série de contatos e é muita informação que está trafegando ali.
Então eu tenho 512 MB de buffer para poder fazer essa utilização.
É buffer para dar sobra aí, é melhor sobrado que faltar, tá, pessoal?
E aqui eu estou especificando que eu vou querer rodar o meu MySQL na porta 3306.
Luiz, consigo mudar a porta do MySQL?
Consegue, pessoal.
Primeiro você vai vir aqui e vai modificar essa porta aqui.
Então eu estou iniciando o MySQL em outra porta,
depois vocês vão vir aqui embaixo em portos e colocar o outro número que vocês vão utilizar, tá bom?
Então basicamente é isso aqui em relação ao Command.
Estou colocando o nosso MySQL na nossa rede do Swarm para que as aplicações,
o Maltic, o WordPress, possam encontrar esse MySQL.
E aqui, pessoal, como eu já protegi a porta no FIRO, eu vou deixar para vocês essa porta já exposta.
Luiz, eu não preciso.
Então você vai ali e vai remover aquelas duas linhas ou comentar aquelas duas linhas para que você não fique com ela exposta.
Lembrando, pessoal, se você não configurou o FIRO, fica atento, tá?
Fica atento porque você está expondo uma porta para o mundo aí e pode ter uma invasão.
Então tem que colocar o FIRO, tá, pessoal?
Por que eu vou expor a porta?
Porque eu quero conectar a minha máquina aqui nesse servidor.
Então eu vou deixar essa porta exposta.
Por quê?
Porque eu configurei um FIRO, eu bloqueei o mundo inteiro.
Eu só liberei a minha máquina para poder acessar essa porta 3306 aqui do MySQL.
Luiz, não quero, não preciso, não vou fazer isso.
Então você vem aqui, ó.
Hashtag no ports, hashtag no 3306.
Comentou, pessoal, esse recurso está desabilitado no seu MySQL.
Então agora você tem o MySQL rodando, a porta está exposta dentro da rede do Docker,
mas não está exposta para o mundo, caso você desabilite esse recurso.
Pessoal, o MySQL, ele salva todos os dados do seu banco de dados na pasta, por padrão, né?
Barra var lib MySQL.
Então eu vou colocar essa pasta num volume, porque caso reinicie o container,
caso eu faça algum tipo de update no container,
os meus dados do banco de dados não vão se perder.
Se eu não colocar esse volume aqui, pessoal, eu vou rodar um banco de dados.
Assim que eu reiniciar o container, eu apago todos os meus dados.
Então tem que deixar fixo aqui, tá?
Está certinho desse jeito aqui, tá bom?
Luiz, eu criei outro MySQL, eu vou ter cinco MySQL no meu servidor.
Então além de mudar o nome do serviço, pessoal, vai ter que mudar o nome do volume também, tá?
Cada MySQL vai ter que ter o seu próprio volume,
caso você rode vários MySQL no seu servidor, tá bom?
O que roda SAS, né? Gosta de fazer assim.
E aqui, pessoal, nas variáveis de ambiente, eu vou especificar a senha do MySQL.
Então, por padrão, pessoal, o MySQL vai ter um usuário root,
o Docker vai utilizar esse usuário root,
e eu vou especificar aqui qual que é a senha.
Pessoal, evita colocar caracteres especiais.
Faz uma senha longa, mas não coloca caracteres especiais na sua senha
por diversos motivos, tá, pessoal?
De novo, tá, gente?
O MySQL está bloqueado.
Então, por mais que a pessoa saiba da minha senha do MySQL,
eu não permiti a conexão.
Então é uma barreira a mais que você põe de segurança.
Mas, claro que o principal é a pessoa nunca saber a sua senha.
Mas caso vaze por algum motivo, o firewall protege, tá bom?
Então aqui você vai especificar essa senha,
que depois, lá na frente, no Malti, no WordPress,
a gente vai utilizar para poder configurar essas aplicações.
E o MySQL, pessoal, para quem vai usar o Metabase,
para poder gerar aí relatório, construir seus relatórios,
eu estou informando para o MySQL
que é para ele trabalhar no modo América Fortaleza,
que é o nosso time zone aqui, não é a São Paulo, tá, pessoal?
Acaba sendo Fortaleza mesmo, tá?
Então, desse modo aqui, o MySQL vai...
eu vou forçar o motor do MySQL a entender
que eu estou a menos três horas aqui,
menos duas horas, né?
De time zone, tá bom?
Então, importantíssima essa variável aqui.
O MySQL não roda replicável,
então ele é replicado com uma réplica.
Eu vou rodar ele, pessoal.
Lembra que a gente configurou o nosso Swarm?
Então eu tenho aqui, ó, se eu vier aqui em Swarm,
eu consigo ver as minhas máquinas, olha lá.
Então eu vou ter o meu manager,
e eu vou ter aqui, ó, banco de dados 01.
Então eu vou informar aqui, pessoal, ó,
eu vou tirar esse node role daqui,
e eu vou colocar essa cara aqui, ó,
node hostname,
banco de dados 01.
Opa!
Olha lá, banco de dados 01.
Eu estou informando para o Docker
que eu quero pegar esse stack aqui,
esse MySQL,
e rodar ele naquele servidor
que o nome dele chama banco de dados 01.
Por isso que é importante, pessoal,
lá na hora de criar a VPS,
vocês já criarem a VPS com nome legal
para poder ter esse hostname aqui, ok,
e ser mais fácil você poder manipular ele
aqui no Docker.
Então, ó, banco de dados 01, tá?
E aqui eu vou ter que especificar esse mesmo nome aqui,
banco de dados 01.
Então, na hora que eu rodar esse stack,
eu vou rodar ele no manager,
eu vou no manager,
no portainer executar ele,
mas ele vai ser alocado lá
para aquela VPS.
Então, ele vai usar os recursos daquela VPS,
ele não vai usar o recurso do manager.
E aqui, pessoal,
vocês vão definir alguns limites
para o MySQL.
No meu caso, pessoal,
se eu for olhar aqui, né, ó,
essa máquina, banco de dados 01,
ela tem 3 CPUs
e 4 GB de memória.
Então, pessoal,
eu vou alocar uma CPU
só para o MySQL por enquanto.
Então, eu estou reservando 33%
da minha máquina para ele, tá bom?
Eu poderia vir aqui, ó,
e colocar 3 também.
Então, eu reservaria as 3 CPUs
para eu utilizar,
mas não é uma boa prática.
Eu recomendo, pessoal,
que aos poucos,
ao avançar do tempo,
você vai aumentando
esses limites aqui, tá?
Que você vai aumentando.
A gente viu lá no curso de Portainer
que eu tenho lá o botãozinho Stats
que eu consigo acompanhar
o consumo de CPU e memória
do meu container.
Então, na hora que eu vi
que a CPU está muito alta do MySQL
ou que a memória está muito alta
do MySQL,
eu vou vir aqui
nesses CPUs
e nesse Memory
e eu vou dar um pouquinho mais
de CPU para ele.
No caso da memória, pessoal,
são números inteiros.
No caso da CPU,
pode ser fracionado.
Então, aqui, ó,
eu estou dando uma CPU e meia
para ele.
1.5,
1.50, né,
aqui de CPU, tá?
É um número inteiro, tá bom?
Então, aqui eu dou uma CPU,
eu posso dar 1.9 CPU,
eu posso dar 2 CPU,
2.5 CPU,
você decide,
tá?
Mas eu recomendo que no começo,
no início,
para pequenas aplicações,
começa com esse valor base
e com esse valor base
você vai avançando.
E como eu defini aqui em cima,
pessoal,
um volume
chamado MySQL Data,
eu vim aqui embaixo, ó,
e defini esse volume
MySQL Data
e coloquei ele
como external.
A gente já conversou sobre isso
no curso de stack.
E o mesmo para a rede, né?
A rede se chama
Networks,
Swarm Public,
então você vai ver aí
qual que é o nome da rede
que você tem no seu sistema.
Luiz,
como que eu vejo
o nome da rede?
De novo, pessoal,
aqui no Portainer,
vocês vão ver aqui, ó,
Networks,
vocês vão ver aqui, ó,
aqui ó,
Rede Overlay, ó,
eu vou ter aqui, ó,
Networks,
Swarm Public.
Então aqui você vai encontrar
qual que é a rede Overlay.
Quando a gente criou,
rodou o comandinho, né,
para criar a rede,
a gente criou uma rede
do tipo Overlay, tá bom?
Então é ali que você vai ver
o nome da sua rede,
mas, de novo, pessoal,
é só você ter essa colinha aí, tá?
Se você seguiu aqui o curso,
o nome da sua rede vai ser
Networks,
Swarm Public,
não precisa mudar nada, tá bom?
Mas se você gosta de customizar,
é importante ficar atento
que tem que mudar aqui embaixo
e tem que mudar aqui em cima
do Networks.
Pessoal, isso aqui, ó,
é simples configurar uma MySQL,
você protegeu já o seu MySQL
com uma senha forte aqui
e também com o Firewall.
Definimos padrões
para o nosso MySQL,
agora é só rodar ele
no nosso servidor.
Pessoal, uma vez, então,
que eu já configurei aqui
o meu stack,
e, de novo, tá, gente,
só para reforçar,
só para ser chato
vocês brigarem comigo depois,
eu editei o arquivo
no meu computador,
eu vou copiar esse arquivo
e eu vou colar lá
no meu Portainer, tá bom?
Então eu não estou editando
ele no Portainer.
Aqui no curso, pessoal,
eu vou usar essa senha fraca aqui
que é mais prático
para poder gravar as aulas,
tá bom?
Mas eu recomendo fortemente
que você venha aqui
e crie uma senha forte.
Eu vou deixar um link
para vocês aqui, tá,
para que vocês possam usar
um gerador de senha forte,
tá bom?
Mas você pode pôr a senha
que você quiser.
Só não recomendo, pessoal,
que vocês fiquem repetindo senha
em servidores.
Cada servidor que você configurar,
pessoal,
crie uma senha nova para ele,
crie uma senha longa para ele, tá?
Usa esse link que está aqui na descrição
para que você possa gerar a senha.
Então, para instalar o MySQL efetivamente,
pessoal, olha que difícil que é.
Eu vou copiar o stack.
Então, já configurei tudo certinho, né?
Eu vou vir no meu Portainer,
eu vou vir aqui em stacks,
adicionar stack
e eu vou colar aqui, ó,
esse stack.
Não vou editar aqui
porque ele já vem pronto
da minha máquina, tá?
Eu vou copiar, pessoal,
esse nome aqui do serviço,
e eu vou colocar o nome do serviço
como o nome do stack também.
Então, o meu stack é MySQL,
o meu serviço é MySQL, tá, pessoal?
Eu vou vir aqui, ó,
eu vou desabilitar isso daqui
porque eu só tenho um usuário
no meu Portainer,
então eu não preciso daquilo ali.
E eu vou apertar o botão
deploy stack.
Pode ver, pessoal,
stack é executado ali com sucesso.
Se eu vir agora aqui em container,
em services,
vocês vão ver, pessoal,
que já aparece aqui, ó,
e olha só,
ele tá como preparing.
Significa o quê?
Significa que o Docker
tá baixando essa imagem
lá nesse servidor aqui, ó.
Não é no meu manager,
é lá no meu banco de dados 01.
Assim que ele baixar essa imagem
lá no banco de dados 01
e ele executar o MySQL,
ele muda esse cara aqui.
Então eu posso atualizar aqui
a página, ó.
Olha lá, já tá running.
Se eu vir agora aqui em containers,
olha lá,
tá rodando meu MySQL,
ele mostra o host, ó.
O host é o banco de dados 01.
Então o meu MySQL
tá funcionando,
mas tá rodando
lá naquela outra máquina.
se eu clicar aqui no MySQL,
pessoal,
eu vou poder vir aqui, ó,
e acompanhar os logs dele.
Então olha que legal,
aqui eu posso ver todos os logs.
Eu viro e mexo,
eu peço pra vocês.
Pessoal,
manda pra mim o log.
É só vir aqui
e mudar,
e clicar nesse botãozinho log.
Luiz,
eu quero baixar o log
pra poder enviar pro suporte.
Então vocês vão vir aqui em lines,
vão colocar aqui, ó,
bastante linha aqui,
pode pôr 10 mil,
mil, não sei,
e clica nesse botãozinho aqui, ó,
download logs.
Ele vai baixar o arquivo em txt, ó,
com todos os logs pra vocês.
Esse arquivo aqui é maravilhoso
porque vocês vão passar o log pro suporte
aqui ou ali no fórum
pra gente poder analisar, tá?
Fica tranquilo, pessoal,
que não tem informação sensível sua
aqui nos logs, tá?
Dificilmente você vai ver alguma senha,
algo assim,
nos logs, tá bom?
Aqui, pessoal,
vocês vão ter também a parte do stats
que eu comentei com vocês, né,
de vocês virem aqui, ó,
e acompanhar o uso da CPU.
Então olha só, pessoal,
subiu o MySQL,
sem nada,
não tem nenhuma aplicação rodando.
Ele já tá usando aqui, ó,
493 MB de memória,
quase 500 MB de memória.
Eu dei um giga pra ele, né,
de memória,
então já tá na metade.
E zero CPU,
meio por cento de CPU.
Luiz, aqui, cara,
tá batendo cem por cento,
tá batendo lá mil e vinte e quatro,
que é o número que eu dei.
Aí sim é hora de vir
e fazer um update de memória
lá no seu stack
e depois atualizar aqui
no servidor.
Luiz, tá batendo cem por cento de CPU,
noventa por cento de CPU.
É hora de vir aqui
e dar mais um pouquinho
de CPU pro seu serviço.
Tá, pessoal?
Então, isso aqui, ó,
bem legal mesmo
de vocês poderem acompanhar.
Tá bom?
E por fim, pessoal,
vocês vão ter o console.
Então, eu vou clicar aqui em console
caso eu precise acessar o console
do MySQL.
Então, aqui, pessoal,
vamos tentar o Bash.
Às vezes não tem o Bash.
Ah, o MySQL tem o Bash, ó.
Então, aqui eu tô no console
do MySQL
pra poder acessar ali o banco de dados
e rodar algum comando, tá bom?
Lembrando sempre, pessoal,
clicou no Conect,
no Conector,
escolhe um dos três aqui
pra gente poder ver.
O SH, geralmente,
ele vai acessar todos os sistemas,
tá, pessoal?
O SH é padrão do Linux,
mas se tiver o Bash,
melhor,
porque o Bash
é um pouco mais amigável
pra gerenciar.
Então, facinho, ó,
já tô com o meu MySQL
rodando aqui no meu servidor.
Pessoal, em algum momento
vocês vão querer fazer
algum tipo de atualização
no MySQL.
Então, a mais comum
é você vir aqui no container
e acompanhar mesmo aqui
essas estatísticas.
Então, por quê, pessoal?
Porque a gente não muda
tanto versão de banco.
A verdade é essa.
É muito difícil
você ficar mudando
versão de banco de dados.
Daqui a pouquinho
eu vou explicar
como é que você mudaria
uma versão dele.
Mas aqui, pessoal,
isso aqui faz parte
da sua rotina.
Eu recomendo que você coloque
no seu monitoramento,
que você coloque
nas suas tarefas
do dia a dia,
para que você possa
fazer esse acompanhamento aqui,
para que você possa
uma vez por semana,
duas vezes por semana
ou durante o lançamento
abrir essa tela aqui
de stats, né?
Então, você vai abrir
o container.
Isso aqui, pessoal,
para todas as aplicações
que você precisa gerenciar, tá?
Clicar aqui em stats
e observar.
Você pode até pôr aqui
a um segundo.
Então, de um em um segundo
ele vai buscar aqui
informações lá
do servidor para vocês.
Por quê, pessoal?
Para que vocês possam
acompanhar o quanto
que está sendo usado
desse servidor.
Aqui no curso,
eu defini para vocês
um limite aqui, né?
Que é um limite base,
que é para ter uma base
sólida para você poder
fazer as suas métricas.
Então, um em um.
Um giga e uma CPU.
Então, pessoal,
memória vai até 1024.
Então, eu estou usando metade.
CPU vai de 0 a 100.
Então, ele vai vir aqui, ó.
Luiz, eu coloquei
duas CPUs.
Pessoal,
com duas CPUs,
vai de 0 a 200.
Luiz,
coloquei quatro CPUs.
Então, vai de 0 a 400.
É assim que funciona
a métrica aqui do Docker, tá?
Então, às vezes
aparece 200%.
Luiz, está com 200%.
É, mas você deu
três CPUs para ele.
Então, está sobrando
recurso ainda aí.
Então, pessoal,
geralmente você vai
verificar aqui.
Você vai ver que precisa
fazer algum tipo
de update.
Então, vocês vão vir aqui
no seu stack,
vão colocar, por exemplo,
lá 1.5 CPU para ele, né?
Liberar ali um pouquinho
mais de memória, por exemplo, né?
Aí vocês vão copiar
esse stack
e vão efetivamente
vir aqui, ó,
no stacks,
mais SQL,
editor,
e vai colar aqui
esse stack
com a modificação
que você fez.
Não modifique direto
no portainer.
Fez isso, pessoal?
Recomendo que vocês
cliquem nesse
Prune Services.
Aqui, pessoal,
ele vai fazer o quê?
Ele vai limpar
o que está lá
e vai atualizar
esse no lugar.
Então, a hora que eu
clicar no update aqui,
ele vai baixar
alguma imagem nova
que tem do MySQL e tudo
dentro da versão 8
porque eu fixei
que eu estou usando o 8, tá?
E aí ele vai fazer
todo esse processo,
enfim, até que ele vai lá
e vai rodar de novo
o MySQL para mim.
Agora, esse MySQL aqui,
ele tem 1.5 de CPU
e 2 GB de memória.
Então, conforme vocês
forem olhar aqui
as estatísticas,
depois do seu update,
você vai verificar
que os gráficos
diminuíram.
Então, pessoal,
vai ser comum
você fazer esse tipo
de controle, tá?
Vai ser um ponto importante.
Luiz, quero mudar a versão.
Apesar de eu recomendar
que você não faça isso,
mas eu sei que vocês
vão querer fazer
em algum momento,
é só vir aqui na imagem,
escolher a imagem correta,
no nosso caso aqui, né?
olhar aqui no Percona
e ver qual imagem
que é que vocês
querem utilizar, tá?
Ah, Luiz, eu quero usar aqui, ó,
PS 8.0.
É a mesma imagem, pessoal,
mas só para exemplificar
para vocês aqui, tá?
Então, eu quero usar
o PS 8.0.
Modifiquei na minha máquina,
copiei o conteúdo,
eu vou vir aqui
no meu container,
no stack,
editor,
eu vou apagar
esse stack,
eu vou colar
esse no lugar
e eu vou clicar
no Prune Services
e vou pedir
para ele fazer o repull.
Aqui no repull, pessoal,
é para vocês,
ele vai baixar
a imagem nova.
Luiz, eu quero fazer
um update
sem mexer na imagem,
então desabilita
esse repull aqui
que ele não vai baixar
para você
nenhum tipo de imagem,
tá bom?
E aí, pessoal,
de novo,
ele vai apagar
o que está rodando,
como é a mesma imagem,
ele já vai rodar aqui,
então pode ver,
eu tenho
dois perconas aqui
mortos
com percona 8,
essa daqui
é a mesma imagem,
é só uma tag diferente,
então ele não baixou nada,
já estava aqui
essa imagem, tá?
Ela é o mesmo código,
tudo igualzinho,
ela só tem
um nome diferente mesmo.
Luiz, atualizei,
cara, ó,
deu certinho aqui, ó,
vindo o log,
rodando,
pronto para aceitar
a conexão aqui, ó,
read the power for connections,
tudo prontinho,
então quer dizer
que o seu update aí,
seja ele de versão,
seja ele de memória,
CPU,
deu certo,
você pode vir aqui, ó,
e apagar esses dois vermelhinhos aqui,
porque como deu certo,
não preciso mais deles aqui,
ocupando espaço,
tá, pessoal?
Então,
prontinho,
o seu MySQL está atualizado,
tanto de versão,
quanto de capacidade,
quanto de recurso.
