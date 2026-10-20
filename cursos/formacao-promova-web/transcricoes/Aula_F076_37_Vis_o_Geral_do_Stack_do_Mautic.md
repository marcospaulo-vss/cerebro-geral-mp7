---
tipo: transcricao-aula
curso: Formação - Promova Web
especialista: Luiz Eduardo Oliveira Fonseca (Promovaweb)
modulo: "02. Setup das Aplicações"
submodulo: "4. Mautic"
tag: "#F076"
message_id: 78
tamanho_mb: 174.68
atualizado: 2026-10-19
---

# #F076 37. Visão Geral do Stack do Mautic

- **Curso:** [[cursos/formacao-promova-web/CURSO|Formação - Promova Web (Luiz Eduardo Fonseca)]]
- **Módulo:** `02. Setup das Aplicações` | **Submódulo:** `4. Mautic`
- **Tamanho do Arquivo Original:** `174.68 MB`
- **Cérebro de Referência:** [[cerebros_referencias/Luiz_Eduardo_Promovaweb/PERFIL_E_FRAMEWORKS|Dossiê Promovaweb]]
- **Voltar ao Índice:** [[cursos/formacao-promova-web/00_INDICE_FORMACAO_PROMOVA_WEB|Índice de Aulas]]

---

## ⏱️ Transcrição Detalhada com Carimbos de Tempo

[00:00 - 00:28] Pessoal, deixei para vocês aqui na aula o stack do Mautic, então o Mautic ele vai ter um stack só, é importante vocês entenderem pessoal o seguinte, nesse nosso Mautic para até 100 mil contatos ele roda realmente no único container, então ali eu vou ter a parte da web, eu vou ter a parte da Chrome, tá e a parte web, a parte Chrome para que vocês possam ter a ferramenta
[00:28 - 00:53] num curso posterior, quando a gente for escalar mesmo o Mautic, a gente divide ele em partes, imagina novo, é só quando você precisa realmente chegar nesse ponto, e às vezes pessoal, não precisa, às vezes dando máquina para ele é o suficiente, então por enquanto vai ser um stack só, tá, para a gente poder mexer, mas entenda que quando for escalar o Mautic, a gente escala o Mautic dividindo ele em partes, tá bom?
[00:54 - 01:13] Então esse stack pessoal, ele está todinho comentado para vocês, a gente vai usar aqui o Mautic 4, tá, e eu quero de novo aqui vir e fazer uma observação para vocês em relação ao Mautic que é o seguinte, o Mautic 4 pessoal tem 3 anos, faz 3 anos que ele é testado por diversas empresas no mundo
[01:13 - 01:23] o Mautic 5 já saiu, provavelmente vamos ter curso de Mautic 5 aqui na promo web, a questão é, eu tenho que esperar ele ficar estável
[01:23 - 01:33] o Mautic, por ele ser muito grande e complexo, e pode ser certeza pessoal, em termos de complexidade, ele é mais complexo de qualquer outra ferramenta que você conheça
[01:33 - 01:45] e que você usa aqui na promo web, é realmente gigante o código do Mautic, porque muitos sistemas acabam usando bibliotecas, usando frameworks, o Mautic foi escrito praticamente do zero
[01:45 - 01:52] tudo que tem no Mautic pessoal, foi escrito, ele não usou ali uma biblioteca que faz isso, uma outra que faz aquilo, eles montaram tudo
[01:52 - 02:01] então ele realmente anda a passos mais lentos, tá, e é por isso que eu tenho que ter uma cautela muito grande com o Mautic pessoal
[02:01 - 02:09] porque se eu tiver um bug no NATN hoje, em uma semana eles arrumam, se tiver um bug na Evolution, em um ou dois dias o Davis arruma
[02:09 - 02:13] o Typebot todo mês tem um release, o Mautic pessoal, às vezes é semestral o release dele
[02:13 - 02:21] então se eu fizer a bobeira de ir para uma versão e tiver um bug lá, eu vou ter que me acostumar com esse bug até sair a correção dele
[02:21 - 02:30] então eu entendo que ele anda num ritmo muito mais lento do que os outros, tá, não é um defeito, é uma característica dele, ele é muito complexo, muito grande
[02:30 - 02:34] entendeu, então acho que é importante também a gente bater esse papo
[02:34 - 02:37] por isso a opção aqui por utilizar o Maltic 4
[02:37 - 02:41] e eu acredito que nesse ano 2024 a gente vai usar o Maltic 4
[02:41 - 02:45] quando sair o 5.1 e se o 5.1 for estável
[02:45 - 02:49] a gente vem aqui, regrava o curso e eu faço com o 5.1 com vocês, tá, mas
[02:49 - 02:52] por enquanto o nosso objetivo aqui é o Maltic 4
[02:52 - 02:57] e aqui pessoal, vocês vão utilizar a imagem Maltic barra Maltic
[02:57 - 02:58] a imagem V4
[02:58 - 03:02] aqui é diferente dos outros sistemas também
[03:03 - 03:06] porque assim como o WordPress, o Maltic é feito em PHP
[03:06 - 03:11] então os sistemas, geralmente sistemas em PHP pessoal, eles não são embarcados
[03:11 - 03:13] ou seja, eles não estão dentro da imagem
[03:13 - 03:16] eles estão dentro de um volume ali
[03:16 - 03:19] o PHP é aquele famoso sistema que a gente brinca, né
[03:19 - 03:20] ah, é um monte de arquivinho ali
[03:20 - 03:22] e realmente é assim, né
[03:22 - 03:23] por ele ser interpretado
[03:23 - 03:25] ele tem vários arquivos ali
[03:25 - 03:27] então quando você instalar o Maltic
[03:27 - 03:29] ele vai instalar o Maltic
[03:29 - 03:30] vai baixar o Maltic
[03:30 - 03:32] vai pôr o Maltic num volume
[03:32 - 03:34] que é esse volume aqui, ó, Maltic data
[03:34 - 03:38] tá, e ali estão todos os arquivos da aplicação
[03:38 - 03:41] se você atualizar a imagem
[03:41 - 03:44] você não vai atualizar a aplicação
[03:44 - 03:47] porque a aplicação não está na imagem
[03:47 - 03:49] a aplicação está no seu volume
[03:49 - 03:50] tá, então
[03:50 - 03:53] isso é diferente de todos os outros sistemas
[03:53 - 03:55] todos os outros você vai atualizar a imagem
[03:55 - 03:57] e beleza, atualizei junto o sistema
[03:57 - 03:58] no Maltic não é assim
[03:58 - 04:00] então a imagem
[04:00 - 04:02] ela é, vamos dizer, desconectada
[04:02 - 04:04] da aplicação, tá bom
[04:04 - 04:05] então não tem motivo nenhum
[04:05 - 04:07] para você utilizar esse
[04:07 - 04:08] você vai usar por um bom tempo
[04:08 - 04:09] essa imagem em V4
[04:09 - 04:11] quando você for para o V5
[04:11 - 04:13] vai ser a mesma abordagem, tá bom
[04:13 - 04:14] então o Maltic
[04:14 - 04:15] você não vai atualizar o Maltic
[04:15 - 04:17] vindo aqui e mudando a imagem dele
[04:17 - 04:18] você vai atualizar o Maltic
[04:18 - 04:20] na linha de comando do Maltic
[04:20 - 04:23] modificando os arquivos deles do volume, tá
[04:23 - 04:25] então também é diferente
[04:25 - 04:26] das outras aplicações
[04:26 - 04:28] com o tempo que vocês acostumam com isso, tá
[04:28 - 04:29] isso pessoal
[04:29 - 04:31] no Maltic 5 vai ser mudado também
[04:31 - 04:33] então no Maltic 4 é assim
[04:33 - 04:34] no Maltic 5 com o tempo
[04:34 - 04:36] o Maltic 5 vai ser atualizado também
[04:36 - 04:37] através de imagem
[04:37 - 04:40] mas no 4 não é assim, tá
[04:40 - 04:42] aqui pessoal a gente vai ter
[04:42 - 04:44] o entrepoint dele
[04:44 - 04:45] que é esse padrão aqui
[04:45 - 04:47] o command que vai rodar o Apache
[04:47 - 04:49] aí de novo vai vir alguém falar
[04:49 - 04:51] nossa Luiz, o Apache
[04:51 - 04:53] pessoal o Apache é muito poderoso
[04:53 - 04:54] muito poderoso
[04:54 - 04:57] e esse Apache também é bem customizado
[04:57 - 05:00] a ponto de o mais recomendado
[05:00 - 05:02] e oficialmente para o Maltic
[05:02 - 05:03] é o Apache, tá
[05:03 - 05:05] o Apache sem configuração
[05:05 - 05:06] ele é uma coisa pré-histórica
[05:06 - 05:08] o Apache ajustadinho
[05:08 - 05:09] ele é muito bom
[05:09 - 05:10] então aqui tem
[05:10 - 05:12] anos e anos e anos de ajuste
[05:12 - 05:14] nesse Apache aí
[05:14 - 05:15] para poder rodar ele com o Maltic
[05:15 - 05:18] então não julguem o livro pela capa
[05:18 - 05:19] tá gente
[05:19 - 05:21] aqui você vai ter o volume
[05:21 - 05:23] então falei para vocês
[05:23 - 05:25] todos os arquivos do Maltic
[05:25 - 05:26] vão ficar nesse volume aqui
[05:26 - 05:28] toda a aplicação do Maltic
[05:28 - 05:29] as configurações dele
[05:29 - 05:32] ficam nesse volume aqui
[05:32 - 05:32] tá
[05:32 - 05:33] dentro do container
[05:33 - 05:35] vai ficar na pasta padrão
[05:35 - 05:36] do Apache
[05:36 - 05:36] que é
[05:36 - 05:37] barra var
[05:37 - 05:39] www.html
[05:39 - 05:39] tá bom
[05:39 - 05:41] então é importante saber disso
[05:41 - 05:41] porque
[05:41 - 05:43] se você apagar a imagem
[05:43 - 05:45] se você apagar o container
[05:45 - 05:46] apagar o stack
[05:46 - 05:47] você não perdeu o seu Maltic
[05:47 - 05:48] o seu Maltic
[05:48 - 05:49] tá bem salvo ali
[05:49 - 05:50] dentro desse volume
[05:50 - 05:51] Maltic Data aí
[05:51 - 05:53] só não pode apagar o volume
[05:53 - 05:53] tá gente
[05:53 - 05:53] então
[05:53 - 05:54] de novo
[05:54 - 05:55] ele é o único ali
[05:55 - 05:56] que ele é desconectado
[05:56 - 05:57] ele e o WordPress
[05:57 - 05:58] os dois são desconectados
[05:58 - 06:00] a aplicação
[06:00 - 06:01] da imagem
[06:01 - 06:02] tá bom
[06:02 - 06:03] eu coloquei na nossa rede
[06:03 - 06:05] Network Swarm Public
[06:05 - 06:05] tá
[06:05 - 06:06] de novo pessoal
[06:06 - 06:08] se você tem um outro nome de rede
[06:08 - 06:09] ou se você customizou
[06:09 - 06:11] o nome da rede
[06:11 - 06:12] ou se você fez os cursos anteriores
[06:12 - 06:13] da promo web
[06:13 - 06:14] é só você verificar
[06:14 - 06:16] qual que é o nome da sua rede
[06:16 - 06:16] tá
[06:16 - 06:17] anteriormente
[06:17 - 06:18] nossa rede chamava
[06:18 - 06:19] Network
[06:19 - 06:20] Network Public
[06:20 - 06:22] agora é Network Swarm Public
[06:22 - 06:23] tá
[06:23 - 06:24] aqui pessoal
[06:24 - 06:24] eu vou ter
[06:24 - 06:26] efetivamente
[06:26 - 06:27] as variáveis de ambiente dele
[06:27 - 06:29] e as variáveis de ambiente dele
[06:29 - 06:30] são poucas
[06:30 - 06:31] por que pessoal
[06:31 - 06:32] porque o Maltic
[06:32 - 06:33] ele não é manipulado
[06:33 - 06:35] pelas variáveis de ambiente
[06:35 - 06:36] o Maltic
[06:36 - 06:36] ele é manipulado
[06:36 - 06:38] pelo arquivo de configuração dele
[06:38 - 06:39] então lá no volume dele
[06:39 - 06:40] vai ter um arquivo
[06:40 - 06:42] chamado local.php
[06:42 - 06:43] é ali que estão
[06:43 - 06:44] todas as configurações
[06:44 - 06:44] do Maltic
[06:44 - 06:46] então nisso também
[06:46 - 06:46] ele é diferente
[06:46 - 06:48] das aplicações
[06:48 - 06:49] que vocês estão mais habituados
[06:49 - 06:49] né
[06:49 - 06:50] porque ele não
[06:50 - 06:51] ele não vai ficar lendo
[06:51 - 06:52] isso daqui
[06:52 - 06:53] isso daqui pessoal
[06:53 - 06:54] só vai ser usado
[06:54 - 06:55] quando você rodar o Maltic
[06:55 - 06:56] pela primeira vez
[06:56 - 06:58] tanto é que
[06:58 - 06:58] se você vier aqui
[06:58 - 06:59] mudar algum valor
[06:59 - 07:01] depois que você rodou o Maltic
[07:01 - 07:02] pela primeira vez
[07:02 - 07:03] tanto faz pra ele
[07:03 - 07:04] ele vai ignorar totalmente
[07:04 - 07:04] isso daqui
[07:04 - 07:06] então de novo pessoal
[07:06 - 07:07] o NHN
[07:07 - 07:09] o ChatWoot
[07:09 - 07:10] TypeBot
[07:10 - 07:11] mudou a variável
[07:11 - 07:12] de ambiente
[07:12 - 07:13] atualizou o serviço ali
[07:13 - 07:15] aquelas configurações
[07:15 - 07:16] já estão aplicadas
[07:16 - 07:17] no Maltic
[07:17 - 07:17] não
[07:17 - 07:18] só vai rodar
[07:18 - 07:19] isso aqui a primeira vez
[07:19 - 07:20] na segunda vez
[07:20 - 07:23] ele não vai ler mais daqui
[07:23 - 07:24] ele já vai ter salvo
[07:24 - 07:25] a cópia dele
[07:25 - 07:26] e vai ser a cópia dele
[07:26 - 07:27] que ele vai utilizar
[07:27 - 07:28] então é bom também
[07:28 - 07:29] ter essa noção
[07:29 - 07:30] não adianta vir aqui
[07:30 - 07:31] mudar nada depois
[07:31 - 07:32] que não vai resolver
[07:32 - 07:33] uma vez que rodou
[07:33 - 07:34] a primeira vez
[07:34 - 07:35] você pode ignorar
[07:35 - 07:35] isso daqui
[07:35 - 07:36] não precisa nunca mais
[07:36 - 07:37] você vir aqui
[07:37 - 07:38] e mexer
[07:38 - 07:40] e aqui eu vou colocar
[07:40 - 07:40] o nome do meu banco
[07:40 - 07:42] o nome do meu banco
[07:42 - 07:43] é Maltic
[07:43 - 07:44] assim como o WordPress
[07:44 - 07:45] pessoal
[07:45 - 07:46] ele vai testar
[07:46 - 07:47] se esse banco existe
[07:47 - 07:48] então quando eu rodar
[07:48 - 07:49] o Maltic
[07:49 - 07:49] ele vai verificar
[07:49 - 07:51] o banco Maltic existe
[07:51 - 07:51] existe
[07:51 - 07:53] então eu vou usar ele
[07:53 - 07:55] o banco Maltic não existe
[07:55 - 07:55] então ele vai criar
[07:55 - 07:56] o banco para você
[07:56 - 07:58] aqui é o nome do host
[07:58 - 07:59] do seu MySQL
[07:59 - 08:01] então na nossa rede
[08:01 - 08:02] aqui o nosso MySQL
[08:02 - 08:03] se chama MySQL mesmo
[08:03 - 08:04] é o nome do serviço
[08:04 - 08:05] a porta padrão
[08:05 - 08:06] do MySQL
[08:06 - 08:07] 3306
[08:07 - 08:08] o Maltic
[08:08 - 08:10] só roda com o MySQL
[08:10 - 08:10] não roda com nenhum
[08:10 - 08:11] outro tipo de banco de dados
[08:11 - 08:12] tá pessoal
[08:12 - 08:13] o nosso usuário
[08:13 - 08:14] vai ser root
[08:14 - 08:14] e a minha senha
[08:14 - 08:15] aqui é senha
[08:15 - 08:16] de novo pessoal
[08:16 - 08:18] não usem a senha
[08:18 - 08:18] senha
[08:18 - 08:19] como eu fiz aqui
[08:19 - 08:19] tá
[08:19 - 08:20] eu só fiz assim
[08:20 - 08:21] porque é mais fácil
[08:21 - 08:22] no curso
[08:22 - 08:23] para poder copiar os stacks
[08:23 - 08:24] e lembrar a senha
[08:24 - 08:25] do banco de dados
[08:25 - 08:26] no seu aí
[08:26 - 08:27] usa uma senha segura
[08:27 - 08:28] eu vou deixar para vocês aqui
[08:28 - 08:29] um link
[08:29 - 08:30] de um sisteminha
[08:30 - 08:31] que gera uma senha
[08:31 - 08:32] forte para você
[08:32 - 08:32] tá
[08:32 - 08:32] mas
[08:32 - 08:34] põe uma senha confiável
[08:34 - 08:36] eu só não recomendo
[08:36 - 08:36] que vocês usem
[08:36 - 08:37] caracteres especiais
[08:37 - 08:38] na senha
[08:38 - 08:39] por causa de limitações
[08:39 - 08:40] no stack
[08:40 - 08:40] tá
[08:40 - 08:41] mas
[08:41 - 08:42] faz uma senha grande
[08:42 - 08:43] letras
[08:43 - 08:43] números
[08:43 - 08:44] maiúsculo
[08:44 - 08:44] minúsculo
[08:44 - 08:46] para facilitar aí
[08:46 - 08:47] a sua vida
[08:47 - 08:47] tá bom
[08:47 - 08:48] pessoal
[08:48 - 08:49] quando você rodar
[08:49 - 08:50] o Maltic a primeira vez
[08:50 - 08:52] ele vai criar um usuário
[08:52 - 08:53] para você
[08:53 - 08:54] então aqui
[08:54 - 08:54] você vai colocar
[08:54 - 08:55] o e-mail
[08:55 - 08:57] desse usuário padrão
[08:57 - 08:58] a senha
[08:58 - 08:59] que você quer
[08:59 - 09:00] para esse usuário padrão
[09:00 - 09:02] e o nome de usuário
[09:02 - 09:03] desse usuário padrão
[09:03 - 09:03] tá
[09:03 - 09:04] lembrando pessoal
[09:04 - 09:05] que uma vez
[09:05 - 09:06] que rodou isso aqui
[09:06 - 09:07] a primeira vez
[09:07 - 09:08] ele vai criar
[09:08 - 09:08] esse usuário
[09:08 - 09:09] no banco de dados
[09:09 - 09:10] ele não vai mais
[09:10 - 09:11] ler daqui
[09:11 - 09:12] então não adianta
[09:12 - 09:13] você voltar aqui
[09:13 - 09:14] depois e criar
[09:14 - 09:14] um outro usuário
[09:14 - 09:14] aqui
[09:14 - 09:15] não é assim que funciona
[09:15 - 09:16] é só
[09:16 - 09:17] literalmente
[09:17 - 09:18] quando eu rodar o Maltic
[09:18 - 09:19] a primeira vez
[09:19 - 09:20] Luiz
[09:20 - 09:21] faz 10 anos
[09:21 - 09:22] que eu uso o Maltic
[09:22 - 09:22] beleza
[09:22 - 09:23] na primeira vez
[09:23 - 09:23] que você rodou
[09:23 - 09:24] ele leu isso daqui
[09:24 - 09:25] nos últimos 9 anos
[09:25 - 09:26] ele não
[09:26 - 09:27] ele está ignorando
[09:27 - 09:28] essa opção aqui
[09:28 - 09:28] tá
[09:28 - 09:29] para vocês entenderem
[09:29 - 09:30] é assim que ele funciona
[09:30 - 09:31] tá bom pessoal
[09:31 - 09:33] aqui vocês vão colocar
[09:33 - 09:35] o endereço do Maltic
[09:35 - 09:35] tá
[09:35 - 09:36] porque ele vai criar
[09:36 - 09:37] uma configuraçãozinha lá
[09:37 - 09:38] todas as urls
[09:38 - 09:39] que ele for ajustar
[09:39 - 09:40] para você
[09:40 - 09:41] quando mandar um e-mail
[09:41 - 09:42] ele vai usar
[09:42 - 09:43] esse valor aqui
[09:43 - 09:43] tá bom
[09:43 - 09:45] mesma coisa pessoal
[09:45 - 09:45] Luiz
[09:45 - 09:46] mudei o endereço
[09:46 - 09:47] do meu Maltic
[09:47 - 09:47] não é aqui
[09:47 - 09:48] que você vai fazer isso
[09:48 - 09:50] é só no processo
[09:50 - 09:51] de instalação
[09:51 - 09:52] que ele usa isso
[09:52 - 09:52] tá
[09:52 - 09:53] ele não vai fazer
[09:53 - 09:53] isso aí depois
[09:53 - 09:54] e aqui pessoal
[09:54 - 09:55] é um truster proxies
[09:55 - 09:57] é uma variável
[09:57 - 09:57] que está aqui
[09:57 - 09:58] ela é importante
[09:58 - 09:59] porque é o seguinte
[09:59 - 09:59] a gente vai usar
[09:59 - 10:01] o traffic na frente dele
[10:01 - 10:02] então por eu ter
[10:02 - 10:03] um proxy reverte
[10:03 - 10:04] na frente do Maltic
[10:04 - 10:05] eu vou ter que colocar
[10:05 - 10:06] essa regrinha aqui
[10:06 - 10:07] para poder ele entender
[10:07 - 10:08] que ele está
[10:08 - 10:09] atrás de um proxy
[10:09 - 10:09] tá
[10:09 - 10:10] então é um detalhezinho
[10:10 - 10:10] técnico
[10:10 - 10:12] mas para o nosso caso
[10:12 - 10:12] aqui a gente vai
[10:12 - 10:13] ter que colocar
[10:13 - 10:14] pessoal
[10:14 - 10:15] o Maltic
[10:15 - 10:16] ele roda
[10:16 - 10:17] replicado
[10:17 - 10:18] com uma réplica
[10:18 - 10:19] então é um modo
[10:19 - 10:20] do Docker de dizer
[10:20 - 10:20] né
[10:20 - 10:21] eu acho que o Docker
[10:21 - 10:22] de vir ponto
[10:22 - 10:22] não é isso daqui
[10:22 - 10:24] mas o replicado
[10:24 - 10:25] com uma réplica
[10:25 - 10:26] é para sistemas
[10:26 - 10:27] que não podem ser
[10:27 - 10:28] replicados
[10:28 - 10:28] né
[10:28 - 10:29] então se ele pudesse
[10:29 - 10:30] ser replicado
[10:30 - 10:30] ele teria mais
[10:30 - 10:31] mais de uma réplica
[10:31 - 10:31] aqui
[10:31 - 10:32] então você vai usar
[10:32 - 10:34] o modo replicado
[10:34 - 10:35] mas sempre
[10:35 - 10:36] somente uma réplica
[10:36 - 10:36] tá bom
[10:36 - 10:38] você vai escolher
[10:38 - 10:39] aonde você vai rodar
[10:39 - 10:40] o seu Maltic
[10:40 - 10:40] no nosso curso
[10:40 - 10:41] que eu vou rodar
[10:41 - 10:41] no Manager
[10:41 - 10:42] tá
[10:42 - 10:42] pessoal
[10:42 - 10:43] o Maltic
[10:43 - 10:44] ele é pesado
[10:44 - 10:46] se você pretende
[10:46 - 10:47] ter um Maltic
[10:47 - 10:48] grandinho
[10:48 - 10:49] vamos colocar assim
[10:49 - 10:50] 50 mil contatos
[10:50 - 10:52] se você já tem
[10:52 - 10:52] essa pretensão
[10:52 - 10:53] logo no começo
[10:53 - 10:54] aqui
[10:54 - 10:55] já cria um
[10:55 - 10:55] servidorzinho
[10:55 - 10:55] para ele
[10:55 - 10:57] porque ele vai
[10:57 - 10:57] usar memória
[10:57 - 10:58] CPU
[10:58 - 11:00] ele é fogo
[11:00 - 11:00] ele vai usar
[11:00 - 11:01] tá gente
[11:01 - 11:01] então assim
[11:01 - 11:04] não subestimem ele
[11:04 - 11:04] tá bom
[11:04 - 11:05] Luiz
[11:05 - 11:05] meu cliente
[11:05 - 11:05] cara
[11:05 - 11:06] tem 10 mil contatos
[11:06 - 11:07] tem 5 mil contatos
[11:07 - 11:08] tem mil contatos
[11:08 - 11:09] mas a minha ideia
[11:09 - 11:09] cara
[11:09 - 11:10] é até o final do ano
[11:10 - 11:11] eu aumentar isso aí
[11:11 - 11:13] então pessoal
[11:13 - 11:14] já cria uma maquinazinha
[11:14 - 11:15] e já roda ele
[11:15 - 11:16] uma maquinazinha a parte
[11:16 - 11:17] tá bom
[11:17 - 11:18] eu acho que é uma boa prática
[11:18 - 11:20] mas se você quiser rodar ele junto
[11:20 - 11:21] com outra aplicação
[11:21 - 11:22] sem problema nenhum
[11:22 - 11:23] também tá
[11:23 - 11:24] lembrando sempre né
[11:24 - 11:25] de vir aqui
[11:25 - 11:26] e limitar ele
[11:26 - 11:27] uma CPU
[11:27 - 11:28] e 2 GB
[11:28 - 11:29] é pouco
[11:29 - 11:31] mas eu acho que é um bom começo
[11:31 - 11:32] para vocês
[11:32 - 11:34] para vocês terem uma métrica
[11:34 - 11:35] então
[11:35 - 11:36] vamos começar com
[11:36 - 11:37] 100 contatos
[11:37 - 11:38] vamos ver
[11:38 - 11:38] o quanto que vai utilizar
[11:38 - 11:39] daqui a pouquinho
[11:39 - 11:40] vocês estão com mil contatos
[11:40 - 11:41] o quanto está utilizando
[11:41 - 11:42] e vocês vêm aqui
[11:42 - 11:44] e vão aumentando com o tempo
[11:44 - 11:45] esse limite pessoal
[11:45 - 11:47] para que você dê mais recursos
[11:47 - 11:48] para a aplicação
[11:48 - 11:48] tá bom
[11:48 - 11:51] e aqui tem as variáveis
[11:51 - 11:52] do traffic né
[11:52 - 11:53] sempre lembrando pessoal
[11:53 - 11:54] daquela regrinha
[11:54 - 11:55] que eu gosto de dizer para vocês né
[11:55 - 11:56] o nome do serviço
[11:56 - 11:57] aqui em cima
[11:57 - 11:58] nos services
[11:58 - 11:59] eu uso esse mesmo nome
[11:59 - 12:01] aqui embaixo
[12:01 - 12:01] para criar
[12:01 - 12:04] o roteamento do traffic
[12:04 - 12:06] então se você modificou
[12:06 - 12:06] lá em cima
[12:06 - 12:07] o nome do seu
[12:07 - 12:08] serviço
[12:08 - 12:09] vem aqui
[12:09 - 12:10] e modifica também
[12:10 - 12:11] o nome do
[12:11 - 12:13] do roteamento
[12:13 - 12:14] aqui para ficar mais padronizado
[12:14 - 12:15] não é obrigatório
[12:15 - 12:16] fazer isso
[12:16 - 12:17] mas eu acho que fica legal
[12:17 - 12:17] tá gente
[12:17 - 12:19] o Maltic roda na porta 80
[12:19 - 12:20] dentro do container
[12:20 - 12:21] eu vou utilizar
[12:21 - 12:22] let's encrypt
[12:22 - 12:24] para gerar um SSL para ele
[12:24 - 12:25] se chegar uma requisição
[12:25 - 12:25] HTTP
[12:25 - 12:27] eu vou redirecionar
[12:27 - 12:27] para o HTTPS
[12:27 - 12:28] tá bom
[12:28 - 12:29] eu vou precisar passar
[12:29 - 12:30] os host readers
[12:30 - 12:31] ele precisa de
[12:31 - 12:31] escrever play
[12:31 - 12:32] para ele poder funcionar
[12:32 - 12:33] e aqui
[12:33 - 12:34] você vai colocar
[12:34 - 12:35] o endereço do seu Maltic
[12:35 - 12:37] então o mesmo endereço
[12:37 - 12:37] que eu colocar aqui
[12:37 - 12:38] o meu vai ser
[12:38 - 12:39] mkt
[12:39 - 12:40] agência
[12:40 - 12:42] sinca
[12:42 - 12:44] .com.br
[12:44 - 12:46] então esse mesmo endereço
[12:46 - 12:46] pessoal
[12:46 - 12:47] que você vai colocar aqui
[12:47 - 12:49] você vai vir aqui
[12:49 - 12:50] e vai mudar
[12:50 - 12:51] aqui embaixo
[12:51 - 12:52] eu vou vir aqui
[12:52 - 12:54] e eu vou mudar
[12:54 - 12:54] aqui embaixo
[12:54 - 12:56] só aqui
[12:56 - 12:57] mais nada
[12:57 - 12:58] Luiz
[12:58 - 12:58] quero mudar
[12:58 - 12:59] o endereço
[12:59 - 13:00] do meu Maltic
[13:00 - 13:00] beleza
[13:00 - 13:01] aqui pessoal
[13:01 - 13:03] não vai usar mais
[13:03 - 13:04] mas para padronizar
[13:04 - 13:05] vem aqui
[13:05 - 13:06] põe o endereço novo aqui
[13:06 - 13:08] e põe o endereço novo aqui embaixo
[13:08 - 13:08] é esse aqui
[13:08 - 13:10] que vai valer mesmo
[13:10 - 13:11] é esse endereço
[13:11 - 13:11] que o traffic
[13:11 - 13:12] vai utilizar
[13:12 - 13:13] para poder identificar
[13:13 - 13:14] que chegou uma requisição
[13:14 - 13:15] nesse endereço
[13:15 - 13:16] é para o Maltic
[13:16 - 13:17] que ele tem que enviar
[13:17 - 13:18] tá bom
[13:18 - 13:20] e aqui tem definição
[13:20 - 13:21] eu vou ter então
[13:21 - 13:21] o meu volume
[13:21 - 13:23] sempre volume
[13:23 - 13:24] como externo
[13:24 - 13:25] e eu vou ter a minha rede
[13:25 - 13:26] sempre rede
[13:26 - 13:27] como externo
[13:27 - 13:27] tá bom pessoal
[13:27 - 13:28] então
[13:28 - 13:29] bem simples
[13:29 - 13:30] bem básico
[13:30 - 13:31] o stack do Maltic
[13:31 - 13:33] é até brincadeira
[13:33 - 13:33] mas é só isso aqui mesmo
[13:33 - 13:34] que você precisa
[13:34 - 13:35] para poder rodar ele
[13:35 - 13:36] ele é bem simplesinho
[13:36 - 13:36] de instalar
[13:36 - 13:37] tá bom
[13:37 - 13:38] mas é bom
[13:38 - 13:39] ficar atento aqui
[13:39 - 13:40] no meu caso
[13:40 - 13:40] aqui
[13:40 - 13:42] eu vou criar
[13:42 - 13:43] luizuf
[13:43 - 13:45] arroba
[13:45 - 13:49] gmail.com
[13:49 - 13:51] tá aqui
[13:51 - 13:52] o meu usuário
[13:52 - 13:52] do Maltic

---

## 📄 Transcrição Integral Contínua

Pessoal, deixei para vocês aqui na aula o stack do Mautic, então o Mautic ele vai ter um stack só, é importante vocês entenderem pessoal o seguinte, nesse nosso Mautic para até 100 mil contatos ele roda realmente no único container, então ali eu vou ter a parte da web, eu vou ter a parte da Chrome, tá e a parte web, a parte Chrome para que vocês possam ter a ferramenta
num curso posterior, quando a gente for escalar mesmo o Mautic, a gente divide ele em partes, imagina novo, é só quando você precisa realmente chegar nesse ponto, e às vezes pessoal, não precisa, às vezes dando máquina para ele é o suficiente, então por enquanto vai ser um stack só, tá, para a gente poder mexer, mas entenda que quando for escalar o Mautic, a gente escala o Mautic dividindo ele em partes, tá bom?
Então esse stack pessoal, ele está todinho comentado para vocês, a gente vai usar aqui o Mautic 4, tá, e eu quero de novo aqui vir e fazer uma observação para vocês em relação ao Mautic que é o seguinte, o Mautic 4 pessoal tem 3 anos, faz 3 anos que ele é testado por diversas empresas no mundo
o Mautic 5 já saiu, provavelmente vamos ter curso de Mautic 5 aqui na promo web, a questão é, eu tenho que esperar ele ficar estável
o Mautic, por ele ser muito grande e complexo, e pode ser certeza pessoal, em termos de complexidade, ele é mais complexo de qualquer outra ferramenta que você conheça
e que você usa aqui na promo web, é realmente gigante o código do Mautic, porque muitos sistemas acabam usando bibliotecas, usando frameworks, o Mautic foi escrito praticamente do zero
tudo que tem no Mautic pessoal, foi escrito, ele não usou ali uma biblioteca que faz isso, uma outra que faz aquilo, eles montaram tudo
então ele realmente anda a passos mais lentos, tá, e é por isso que eu tenho que ter uma cautela muito grande com o Mautic pessoal
porque se eu tiver um bug no NATN hoje, em uma semana eles arrumam, se tiver um bug na Evolution, em um ou dois dias o Davis arruma
o Typebot todo mês tem um release, o Mautic pessoal, às vezes é semestral o release dele
então se eu fizer a bobeira de ir para uma versão e tiver um bug lá, eu vou ter que me acostumar com esse bug até sair a correção dele
então eu entendo que ele anda num ritmo muito mais lento do que os outros, tá, não é um defeito, é uma característica dele, ele é muito complexo, muito grande
entendeu, então acho que é importante também a gente bater esse papo
por isso a opção aqui por utilizar o Maltic 4
e eu acredito que nesse ano 2024 a gente vai usar o Maltic 4
quando sair o 5.1 e se o 5.1 for estável
a gente vem aqui, regrava o curso e eu faço com o 5.1 com vocês, tá, mas
por enquanto o nosso objetivo aqui é o Maltic 4
e aqui pessoal, vocês vão utilizar a imagem Maltic barra Maltic
a imagem V4
aqui é diferente dos outros sistemas também
porque assim como o WordPress, o Maltic é feito em PHP
então os sistemas, geralmente sistemas em PHP pessoal, eles não são embarcados
ou seja, eles não estão dentro da imagem
eles estão dentro de um volume ali
o PHP é aquele famoso sistema que a gente brinca, né
ah, é um monte de arquivinho ali
e realmente é assim, né
por ele ser interpretado
ele tem vários arquivos ali
então quando você instalar o Maltic
ele vai instalar o Maltic
vai baixar o Maltic
vai pôr o Maltic num volume
que é esse volume aqui, ó, Maltic data
tá, e ali estão todos os arquivos da aplicação
se você atualizar a imagem
você não vai atualizar a aplicação
porque a aplicação não está na imagem
a aplicação está no seu volume
tá, então
isso é diferente de todos os outros sistemas
todos os outros você vai atualizar a imagem
e beleza, atualizei junto o sistema
no Maltic não é assim
então a imagem
ela é, vamos dizer, desconectada
da aplicação, tá bom
então não tem motivo nenhum
para você utilizar esse
você vai usar por um bom tempo
essa imagem em V4
quando você for para o V5
vai ser a mesma abordagem, tá bom
então o Maltic
você não vai atualizar o Maltic
vindo aqui e mudando a imagem dele
você vai atualizar o Maltic
na linha de comando do Maltic
modificando os arquivos deles do volume, tá
então também é diferente
das outras aplicações
com o tempo que vocês acostumam com isso, tá
isso pessoal
no Maltic 5 vai ser mudado também
então no Maltic 4 é assim
no Maltic 5 com o tempo
o Maltic 5 vai ser atualizado também
através de imagem
mas no 4 não é assim, tá
aqui pessoal a gente vai ter
o entrepoint dele
que é esse padrão aqui
o command que vai rodar o Apache
aí de novo vai vir alguém falar
nossa Luiz, o Apache
pessoal o Apache é muito poderoso
muito poderoso
e esse Apache também é bem customizado
a ponto de o mais recomendado
e oficialmente para o Maltic
é o Apache, tá
o Apache sem configuração
ele é uma coisa pré-histórica
o Apache ajustadinho
ele é muito bom
então aqui tem
anos e anos e anos de ajuste
nesse Apache aí
para poder rodar ele com o Maltic
então não julguem o livro pela capa
tá gente
aqui você vai ter o volume
então falei para vocês
todos os arquivos do Maltic
vão ficar nesse volume aqui
toda a aplicação do Maltic
as configurações dele
ficam nesse volume aqui
tá
dentro do container
vai ficar na pasta padrão
do Apache
que é
barra var
www.html
tá bom
então é importante saber disso
porque
se você apagar a imagem
se você apagar o container
apagar o stack
você não perdeu o seu Maltic
o seu Maltic
tá bem salvo ali
dentro desse volume
Maltic Data aí
só não pode apagar o volume
tá gente
então
de novo
ele é o único ali
que ele é desconectado
ele e o WordPress
os dois são desconectados
a aplicação
da imagem
tá bom
eu coloquei na nossa rede
Network Swarm Public
tá
de novo pessoal
se você tem um outro nome de rede
ou se você customizou
o nome da rede
ou se você fez os cursos anteriores
da promo web
é só você verificar
qual que é o nome da sua rede
tá
anteriormente
nossa rede chamava
Network
Network Public
agora é Network Swarm Public
tá
aqui pessoal
eu vou ter
efetivamente
as variáveis de ambiente dele
e as variáveis de ambiente dele
são poucas
por que pessoal
porque o Maltic
ele não é manipulado
pelas variáveis de ambiente
o Maltic
ele é manipulado
pelo arquivo de configuração dele
então lá no volume dele
vai ter um arquivo
chamado local.php
é ali que estão
todas as configurações
do Maltic
então nisso também
ele é diferente
das aplicações
que vocês estão mais habituados
né
porque ele não
ele não vai ficar lendo
isso daqui
isso daqui pessoal
só vai ser usado
quando você rodar o Maltic
pela primeira vez
tanto é que
se você vier aqui
mudar algum valor
depois que você rodou o Maltic
pela primeira vez
tanto faz pra ele
ele vai ignorar totalmente
isso daqui
então de novo pessoal
o NHN
o ChatWoot
TypeBot
mudou a variável
de ambiente
atualizou o serviço ali
aquelas configurações
já estão aplicadas
no Maltic
não
só vai rodar
isso aqui a primeira vez
na segunda vez
ele não vai ler mais daqui
ele já vai ter salvo
a cópia dele
e vai ser a cópia dele
que ele vai utilizar
então é bom também
ter essa noção
não adianta vir aqui
mudar nada depois
que não vai resolver
uma vez que rodou
a primeira vez
você pode ignorar
isso daqui
não precisa nunca mais
você vir aqui
e mexer
e aqui eu vou colocar
o nome do meu banco
o nome do meu banco
é Maltic
assim como o WordPress
pessoal
ele vai testar
se esse banco existe
então quando eu rodar
o Maltic
ele vai verificar
o banco Maltic existe
existe
então eu vou usar ele
o banco Maltic não existe
então ele vai criar
o banco para você
aqui é o nome do host
do seu MySQL
então na nossa rede
aqui o nosso MySQL
se chama MySQL mesmo
é o nome do serviço
a porta padrão
do MySQL
3306
o Maltic
só roda com o MySQL
não roda com nenhum
outro tipo de banco de dados
tá pessoal
o nosso usuário
vai ser root
e a minha senha
aqui é senha
de novo pessoal
não usem a senha
senha
como eu fiz aqui
tá
eu só fiz assim
porque é mais fácil
no curso
para poder copiar os stacks
e lembrar a senha
do banco de dados
no seu aí
usa uma senha segura
eu vou deixar para vocês aqui
um link
de um sisteminha
que gera uma senha
forte para você
tá
mas
põe uma senha confiável
eu só não recomendo
que vocês usem
caracteres especiais
na senha
por causa de limitações
no stack
tá
mas
faz uma senha grande
letras
números
maiúsculo
minúsculo
para facilitar aí
a sua vida
tá bom
pessoal
quando você rodar
o Maltic a primeira vez
ele vai criar um usuário
para você
então aqui
você vai colocar
o e-mail
desse usuário padrão
a senha
que você quer
para esse usuário padrão
e o nome de usuário
desse usuário padrão
tá
lembrando pessoal
que uma vez
que rodou isso aqui
a primeira vez
ele vai criar
esse usuário
no banco de dados
ele não vai mais
ler daqui
então não adianta
você voltar aqui
depois e criar
um outro usuário
aqui
não é assim que funciona
é só
literalmente
quando eu rodar o Maltic
a primeira vez
Luiz
faz 10 anos
que eu uso o Maltic
beleza
na primeira vez
que você rodou
ele leu isso daqui
nos últimos 9 anos
ele não
ele está ignorando
essa opção aqui
tá
para vocês entenderem
é assim que ele funciona
tá bom pessoal
aqui vocês vão colocar
o endereço do Maltic
tá
porque ele vai criar
uma configuraçãozinha lá
todas as urls
que ele for ajustar
para você
quando mandar um e-mail
ele vai usar
esse valor aqui
tá bom
mesma coisa pessoal
Luiz
mudei o endereço
do meu Maltic
não é aqui
que você vai fazer isso
é só no processo
de instalação
que ele usa isso
tá
ele não vai fazer
isso aí depois
e aqui pessoal
é um truster proxies
é uma variável
que está aqui
ela é importante
porque é o seguinte
a gente vai usar
o traffic na frente dele
então por eu ter
um proxy reverte
na frente do Maltic
eu vou ter que colocar
essa regrinha aqui
para poder ele entender
que ele está
atrás de um proxy
tá
então é um detalhezinho
técnico
mas para o nosso caso
aqui a gente vai
ter que colocar
pessoal
o Maltic
ele roda
replicado
com uma réplica
então é um modo
do Docker de dizer
né
eu acho que o Docker
de vir ponto
não é isso daqui
mas o replicado
com uma réplica
é para sistemas
que não podem ser
replicados
né
então se ele pudesse
ser replicado
ele teria mais
mais de uma réplica
aqui
então você vai usar
o modo replicado
mas sempre
somente uma réplica
tá bom
você vai escolher
aonde você vai rodar
o seu Maltic
no nosso curso
que eu vou rodar
no Manager
tá
pessoal
o Maltic
ele é pesado
se você pretende
ter um Maltic
grandinho
vamos colocar assim
50 mil contatos
se você já tem
essa pretensão
logo no começo
aqui
já cria um
servidorzinho
para ele
porque ele vai
usar memória
CPU
ele é fogo
ele vai usar
tá gente
então assim
não subestimem ele
tá bom
Luiz
meu cliente
cara
tem 10 mil contatos
tem 5 mil contatos
tem mil contatos
mas a minha ideia
cara
é até o final do ano
eu aumentar isso aí
então pessoal
já cria uma maquinazinha
e já roda ele
uma maquinazinha a parte
tá bom
eu acho que é uma boa prática
mas se você quiser rodar ele junto
com outra aplicação
sem problema nenhum
também tá
lembrando sempre né
de vir aqui
e limitar ele
uma CPU
e 2 GB
é pouco
mas eu acho que é um bom começo
para vocês
para vocês terem uma métrica
então
vamos começar com
100 contatos
vamos ver
o quanto que vai utilizar
daqui a pouquinho
vocês estão com mil contatos
o quanto está utilizando
e vocês vêm aqui
e vão aumentando com o tempo
esse limite pessoal
para que você dê mais recursos
para a aplicação
tá bom
e aqui tem as variáveis
do traffic né
sempre lembrando pessoal
daquela regrinha
que eu gosto de dizer para vocês né
o nome do serviço
aqui em cima
nos services
eu uso esse mesmo nome
aqui embaixo
para criar
o roteamento do traffic
então se você modificou
lá em cima
o nome do seu
serviço
vem aqui
e modifica também
o nome do
do roteamento
aqui para ficar mais padronizado
não é obrigatório
fazer isso
mas eu acho que fica legal
tá gente
o Maltic roda na porta 80
dentro do container
eu vou utilizar
let's encrypt
para gerar um SSL para ele
se chegar uma requisição
HTTP
eu vou redirecionar
para o HTTPS
tá bom
eu vou precisar passar
os host readers
ele precisa de
escrever play
para ele poder funcionar
e aqui
você vai colocar
o endereço do seu Maltic
então o mesmo endereço
que eu colocar aqui
o meu vai ser
mkt
agência
sinca
.com.br
então esse mesmo endereço
pessoal
que você vai colocar aqui
você vai vir aqui
e vai mudar
aqui embaixo
eu vou vir aqui
e eu vou mudar
aqui embaixo
só aqui
mais nada
Luiz
quero mudar
o endereço
do meu Maltic
beleza
aqui pessoal
não vai usar mais
mas para padronizar
vem aqui
põe o endereço novo aqui
e põe o endereço novo aqui embaixo
é esse aqui
que vai valer mesmo
é esse endereço
que o traffic
vai utilizar
para poder identificar
que chegou uma requisição
nesse endereço
é para o Maltic
que ele tem que enviar
tá bom
e aqui tem definição
eu vou ter então
o meu volume
sempre volume
como externo
e eu vou ter a minha rede
sempre rede
como externo
tá bom pessoal
então
bem simples
bem básico
o stack do Maltic
é até brincadeira
mas é só isso aqui mesmo
que você precisa
para poder rodar ele
ele é bem simplesinho
de instalar
tá bom
mas é bom
ficar atento aqui
no meu caso
aqui
eu vou criar
luizuf
arroba
gmail.com
tá aqui
o meu usuário
do Maltic
