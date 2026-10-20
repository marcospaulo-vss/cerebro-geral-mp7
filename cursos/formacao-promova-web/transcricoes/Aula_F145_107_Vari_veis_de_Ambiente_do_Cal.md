---
tipo: transcricao-aula
curso: Formação - Promova Web
especialista: Luiz Eduardo Oliveira Fonseca (Promovaweb)
modulo: "02. Setup das Aplicações"
submodulo: "10. Setup Cal"
tag: "#F145"
message_id: 147
tamanho_mb: 136.7
atualizado: 2026-10-19
---

# #F145 107. Variáveis de Ambiente do Cal

- **Curso:** [[cursos/formacao-promova-web/CURSO|Formação - Promova Web (Luiz Eduardo Fonseca)]]
- **Módulo:** `02. Setup das Aplicações` | **Submódulo:** `10. Setup Cal`
- **Tamanho do Arquivo Original:** `136.7 MB`
- **Cérebro de Referência:** [[cerebros_referencias/Luiz_Eduardo_Promovaweb/PERFIL_E_FRAMEWORKS|Dossiê Promovaweb]]
- **Voltar ao Índice:** [[cursos/formacao-promova-web/00_INDICE_FORMACAO_PROMOVA_WEB|Índice de Aulas]]

---

## ⏱️ Transcrição Detalhada com Carimbos de Tempo

[00:00 - 00:07] Além de fazer essa visão geral aqui do Stack, pessoal, vocês vão lidar aqui com as variáveis de ambiente do CAL.
[00:07 - 00:15] Não são muitas, tá? Inclusive tem algumas a mais aqui que eu vou explicar para vocês, mas basicamente, ó, ele tem uma variável de ambiente, pessoal,
[00:16 - 00:24] que é a Next Public License Consente, um belo nome, poderia ser uma sigla só para a gente, para facilitar a nossa vida, né?
[00:24 - 00:34] Mas, é, eu estou concordando com a licença dele. Se você for aqui no Docker Hub, no Docker Hub dele, ó, no Docker, é, carro com Docker.
[00:36 - 00:40] Curiosamente, eles fazem uma coisa que é muito difícil de a gente ver em sistema Open Source.
[00:41 - 00:46] Eles põem uma variável de ambiente aonde eu aceito a licença dele.
[00:47 - 00:53] Então, aqui, por exemplo, na licença dele, ele fala, né, ó, o código vai ficar Open Source,
[00:54 - 00:59] né, é, e também fala, eu não posso recompilar e não posso vender o código.
[01:01 - 01:06] Tá vendo, ó, então, então aqui, ó, eu tenho que vir aqui e pôr um agri aqui na minha licença.
[01:06 - 01:10] Se eu não colocar esse valorzinho aqui, ó, a instalação não acontece.
[01:10 - 01:15] Então, e, por incrível que pareça, na documentação deles, não tem o valor agri ali, né, ó.
[01:15 - 01:19] Depois você testa para vocês verem, se lança sem o agri, ele não instala.
[01:20 - 01:26] Então, eu vou pôr nessa variável e nessa variável aqui, só para poder concordar com a licença maluca dele.
[01:27 - 01:31] É um sistema Open Source que eu tenho que explicitamente concordar com a licença deles.
[01:32 - 01:35] Aqui, pessoal, eu vou definir o modo de execução do Node.
[01:35 - 01:38] O call, pessoal, boa parte do call é feito em Node.
[01:38 - 01:41] Então, ele meio que pré-compila para você a aplicação.
[01:42 - 01:46] E para pré-compilar bem a aplicação, ele tem que estar no modo, o Node tem que estar no modo produção.
[01:46 - 01:51] Então, eu só estou explicitamente informando isso para ele.
[01:51 - 01:54] No caso, pessoal, não tem como eu usar outro valor aqui, tá?
[01:54 - 01:58] Se você colocar outro valor aqui, tem que ser produção, tá bom?
[01:59 - 02:02] E aqui, pessoal, tem esses dois caras aqui, ó.
[02:02 - 02:05] Next Out Secret Calenzo Encryption Key.
[02:06 - 02:11] Esse Calenzo Encryption Key, ele ficou aqui, pessoal, para retrocompatibilidade, tá?
[02:12 - 02:16] Então, vamos acessar aquele site, depois eu vou deixar para vocês aqui o link que está na aula, vocês me cobram.
[02:17 - 02:20] Do Avast, que a gente já acessou aqui o do Avast.
[02:22 - 02:25] Para poder gerar uma chave grande aqui, né?
[02:25 - 02:35] Aqui, por exemplo, ele não coloca um exemplo viável, mas ele fala, pessoal, que tem que ter 32 posições.
[02:35 - 02:42] Então, vocês viram já que tem sistema que tem 40, 42, tem sistema que tem 15, aqui são 32 posições.
[02:42 - 02:45] Então, vocês vão vir aqui, ó, 32.
[02:45 - 02:49] É esse valor aqui que você vai copiar e vai colar aqui.
[02:49 - 02:52] Eu recomendo, pessoal, que você use o menos valor nos dois, tá?
[02:53 - 02:54] No de cima e no de baixo.
[02:54 - 02:59] Eu não fiz aqui porque o meu aqui é de teste, mas o que vocês colocarem aqui, vocês também coloquem aqui.
[03:00 - 03:04] Luiz, mas por que que você está usando o variável do Calenzo, sendo que ele não é mais Calenzo?
[03:05 - 03:05] Ele é...
[03:05 - 03:06] Nome horrível, né, pessoal?
[03:06 - 03:07] Não parece que escreveu errado mesmo.
[03:09 - 03:10] Ele é agora Cal.
[03:11 - 03:12] Por retrocompatibilidade.
[03:13 - 03:19] Eu não sei se internamente eles ainda usam isso, mas por muito tempo ainda ficou.
[03:19 - 03:28] Pode ver que aqui na própria Envy dele, ó, na própria Envy dele, do Cal, que foi mudado três meses atrás, ainda é essa variável Calenzo, ó.
[03:29 - 03:32] Tá, então, é...
[03:32 - 03:33] Ficar atentos daí, tá, gente?
[03:33 - 03:34] É esse nome aqui mesmo, tá?
[03:34 - 03:35] Não é Cal aqui não, tá?
[03:36 - 03:39] Então, o que você colocar aqui, você pode colocar aqui.
[03:39 - 03:44] Se você quiser pôr diferente, pode pôr diferente também, mas eu acho que fica legal manter as duas iguais ali, tá?
[03:45 - 03:49] Aí, pessoal, a gente vem aqui na confusão que eles fizeram ao longo do tempo de endereços.
[03:50 - 03:57] Então, se você for olhar aqui na variável de ambiente dele, ele fala, ó, que o base URL e o next public app URL
[03:58 - 04:00] parecem os nomes de variável do DeFi, né?
[04:01 - 04:02] Eles não têm mais, ó.
[04:02 - 04:04] Então, next public web app URL.
[04:05 - 04:05] Esse eu tenho aqui, ó.
[04:06 - 04:08] E o next public API v2.
[04:10 - 04:14] Então, em teoria, essas duas variáveis aqui, ó, elas são obrigatórias.
[04:15 - 04:21] Porém, ao longo do tempo, com a experiência, a gente foi detectando que ele precisa de outras variáveis
[04:21 - 04:24] para poder compilar e que elas não são documentadas.
[04:24 - 04:26] Se você for no código, você acha ela.
[04:27 - 04:29] O bom do open source, pessoal, é isso.
[04:30 - 04:34] Até é uma... é sempre uma... uma questão que eu sempre recebo na comunidade.
[04:34 - 04:36] Luiz, como é que eu monto um stack?
[04:36 - 04:39] Pessoal, o dev, ele tem que dar o stack para a gente.
[04:40 - 04:45] Ele tem que dar um arquivo env lá para a gente saber quais são as variáveis de ambiente, né?
[04:45 - 04:46] Que tem no sistema.
[04:47 - 04:49] Só que o dev, pessoal, ele é muito preguiçoso.
[04:50 - 04:51] Ele é muito preguiçoso.
[04:52 - 04:52] Né?
[04:52 - 04:56] Então, assim, a gente acaba ficando na mão.
[04:56 - 04:57] Então, pode ver, ó.
[04:58 - 05:00] Se eu venho aqui no Docker e olho a variável de ambiente do Docker,
[05:00 - 05:02] ela tem poucas variáveis.
[05:02 - 05:06] Se eu vou na aplicação e olho a variável de ambiente da aplicação,
[05:06 - 05:07] tem coisa pra caramba aqui.
[05:08 - 05:09] Olha só.
[05:09 - 05:13] Tudo isso aqui são opções de configuração dele, ó.
[05:14 - 05:17] Então, pessoal, é até difícil acompanhar, porque eles vão mexendo com o tempo.
[05:17 - 05:19] Olha que eu estou rodando até agora o mouse.
[05:20 - 05:23] Então, eu separei para vocês aqui no stack as que são mais críticas, tá?
[05:24 - 05:25] Mas tem tudo que eu li na aula.
[05:26 - 05:27] Eu põe para vocês também depois os links,
[05:28 - 05:30] para que vocês possam acompanhar aqui, tá?
[05:31 - 05:31] As variáveis.
[05:32 - 05:35] Mas essas variáveis aqui, pessoal, são as mais críticas.
[05:35 - 05:39] Então, vamos colocar o mesmo endereço em todas elas,
[05:39 - 05:40] com exceção dessa daqui.
[05:41 - 05:43] Eu vou até colocar um pouquinho mais para baixo aqui, ó.
[05:43 - 05:45] Para ficar mais fácil para vocês.
[05:46 - 05:49] Que não fiz no DeFi, para poder agrupar e visualmente a gente não errar, né?
[05:50 - 05:51] Então, olha só.
[05:52 - 05:54] Todas as variáveis vão ter o mesmo endereço.
[05:55 - 05:55] Tá bom?
[05:55 - 05:56] Só essa daqui, ó.
[05:56 - 05:59] Next public API, que vai ter um outro endereço que ele é local,
[05:59 - 06:02] porque eu não tenho API rodando nesse servidor, tá?
[06:02 - 06:04] Mas eu tenho que especificar essa variável,
[06:04 - 06:05] senão ele não funciona também sem essa variável aqui.
[06:05 - 06:09] E por fim, pessoal, a gente tem um ponto importante aqui.
[06:10 - 06:12] Isso aqui eu achei muito legal do Cal.
[06:12 - 06:14] Eu queria que todos os sistemas fizessem.
[06:15 - 06:16] Quem aqui fez nosso curso antigo?
[06:17 - 06:23] A gente usou o PgBalser para fazer uma espécie de proxy,
[06:23 - 06:25] um controle de conexão do Postgre.
[06:25 - 06:28] O PgBalser que é amplamente utilizado no universo do Postgre.
[06:29 - 06:32] Se você for usar um banco gerenciado em qualquer provedor por aí,
[06:32 - 06:34] com certeza vai ter um PgBalser lá.
[06:34 - 06:35] Só que tinha um problema, pessoal.
[06:36 - 06:40] Com o tempo, o Prisma, ele foi ficando incompatível com o PgBalser.
[06:41 - 06:44] No sentido de, quando ele ia rodar a Migration,
[06:44 - 06:46] se você estivesse usando o PgBalser,
[06:46 - 06:48] ele não rodava legal a Migration.
[06:49 - 06:51] Então, o que os sistemas fizeram, pessoal?
[06:51 - 06:54] Meio que tiraram fora o nosso amigo PgBalser.
[06:55 - 06:57] E nós estamos nesse momento.
[06:57 - 07:00] Tanto é que nesse curso novo, eu não coloquei o PgBalser ainda.
[07:00 - 07:05] Eu vou colocar sim que as aplicações voltarem a apertar a mão ali com ele.
[07:05 - 07:06] Mas por enquanto, eles estão brigados.
[07:07 - 07:11] O CAL, acredito eu, que até pelo SAS dele,
[07:12 - 07:13] eles fizeram um negócio legal aqui, que é o seguinte.
[07:14 - 07:15] Eu vou ter essa variável aqui.
[07:16 - 07:18] Deixa eu até arrumar o nomezinho, vou ficar bonitinho aqui.
[07:18 - 07:20] Eu vou ter essa variável aqui,
[07:21 - 07:23] que é a database URL.
[07:24 - 07:30] Aqui, pessoal, eu poderia perfeitamente colocar um endereço do meu PgBalser.
[07:31 - 07:33] E eu vou ter essa database direct URL.
[07:35 - 07:35] Então, o que acontece?
[07:36 - 07:38] Quando eu vou rodar a aplicação,
[07:39 - 07:40] ele roda aqui.
[07:40 - 07:42] Com o PgBalser, bonitinho.
[07:43 - 07:44] Onde está o problema?
[07:44 - 07:45] Nas migrations.
[07:46 - 07:48] Então, na hora que ele vai chamar as migrations,
[07:48 - 07:50] quando você inicia o sistema,
[07:50 - 07:52] ele usa essa variável aqui.
[07:53 - 07:54] Então, olha que legal.
[07:54 - 07:55] Olha como é que os caras foram
[07:55 - 07:58] pensar em uma solução extremamente simples
[07:58 - 08:00] e totalmente funcional.
[08:00 - 08:01] Estou na aplicação,
[08:02 - 08:03] eu vou com o PgBalser.
[08:03 - 08:04] Eu vou rodar a migration,
[08:04 - 08:06] eu não estou com o PgBalser.
[08:06 - 08:07] Simples.
[08:07 - 08:11] Então, se você aí ainda usa o PgBalser,
[08:12 - 08:14] então você vai colocar nessa URL de baixo
[08:14 - 08:16] o endereço do PgBalser,
[08:17 - 08:18] nessa URL de cima
[08:18 - 08:19] o endereço do PostGree.
[08:20 - 08:21] Se você não faz ideia do que eu estou falando,
[08:21 - 08:23] pessoal, Luiz, não sei nem o que é o PgBalser.
[08:24 - 08:25] Beleza, não tem problema nenhum.
[08:25 - 08:27] Vamos conectar direto todo mundo no PostGree, tá?
[08:28 - 08:31] Então, é aquela string de conexão clássica do PostGree
[08:31 - 08:33] que vocês estão cansados de ver aqui no curso.
[08:34 - 08:34] Driver,
[08:35 - 08:36] PostGree SQL,
[08:37 - 08:38] o nome do usuário,
[08:38 - 08:40] que por padrão é PostGree,
[08:40 - 08:43] lá no nosso stackzinho do PostGree,
[08:43 - 08:45] pessoal, já deixei bonitinho para vocês.
[08:46 - 08:48] Então, o nome do usuário é padrão aqui,
[08:48 - 08:49] a gente não customizou nada,
[08:49 - 08:51] não tem variável de ambiente aqui de nome do usuário.
[08:51 - 08:53] Então, o nome do usuário é PostGree.
[08:53 - 08:55] A senha do PostGree,
[08:55 - 08:56] que é essa senha.
[08:57 - 08:59] A minha senha, pessoal, chama a senha
[08:59 - 09:00] e no stack está a senha
[09:00 - 09:01] para que vocês não usem
[09:01 - 09:03] e para que fique mais fácil
[09:03 - 09:05] para eu poder gravar aqui a minha aula.
[09:05 - 09:05] Pelo amor de Deus, pessoal,
[09:06 - 09:08] se eu descobrir um servidor com senha na senha,
[09:08 - 09:09] aí eu vou xingar, hein?
[09:10 - 09:12] Arroba, endereço do host.
[09:12 - 09:13] Qual que é o endereço do host?
[09:14 - 09:15] É o nome do serviço.
[09:15 - 09:17] O meu serviço, o serviço PostGree,
[09:17 - 09:19] o service name dele é esse daqui,
[09:19 - 09:20] PostGree.
[09:20 - 09:22] Então, é esse nome que você vai colocar aqui.
[09:22 - 09:23] Dois pontos porta.
[09:24 - 09:26] No meu caso aqui é 5432,
[09:26 - 09:28] que é a porta padrão do PostGree,
[09:28 - 09:30] barra o nome do banco de dados.
[09:32 - 09:33] Então, pessoal, é uma string de conexão
[09:33 - 09:35] que hoje a maioria dos sistemas usa,
[09:35 - 09:36] Evolution usa assim,
[09:36 - 09:37] ou DeFi usa assim,
[09:37 - 09:38] diversos sistemas usam assim.
[09:38 - 09:40] E está cada vez mais comum
[09:40 - 09:41] vocês utilizarem assim.
[09:41 - 09:43] Então, é bom até vocês programarem
[09:43 - 09:44] a cabeça de vocês.
[09:45 - 09:46] Coloca aí no seu segundo cérebro
[09:46 - 09:48] essa anotação de falar
[09:48 - 09:49] Nossa, isso aqui é uma string de conexão.
[09:49 - 09:50] Aqui tem todas as informações
[09:50 - 09:52] do meu banco de dados.
[09:52 - 09:54] Não posso jamais compartilhar
[09:54 - 09:54] isso aqui com ninguém.
[09:55 - 09:55] Tá, gente?
[09:55 - 09:57] Então, nome do usuário,
[09:57 - 09:57] dois pontos senha,
[09:58 - 09:59] arroba, host,
[09:59 - 10:00] dois pontos porta,
[10:00 - 10:01] barra, banco de dados.
[10:02 - 10:03] Daqui a dez vezes
[10:03 - 10:05] que vocês fizerem isso aqui funcionar,
[10:05 - 10:06] vocês vão gravar isso daqui, tá?
[10:06 - 10:08] Então, não se preocupem com isso daí.
[10:08 - 10:10] Mesma coisa aqui embaixo, né?
[10:10 - 10:11] Lembrando que nesse daqui,
[10:12 - 10:12] em teoria,
[10:13 - 10:14] eu vou direto para o post gris.
[10:14 - 10:15] Nesse daqui,
[10:15 - 10:17] eu poderia ir para um pg-bouncer.
[10:18 - 10:19] Então, basicamente,
[10:19 - 10:20] é isso daqui, tá, gente?
[10:21 - 10:24] O cal não cria o banco para a gente.
[10:24 - 10:26] Então, o que eu vou ter que fazer aqui,
[10:26 - 10:26] pessoal?
[10:26 - 10:27] Eu vou vir aqui
[10:27 - 10:29] no containers,
[10:29 - 10:30] eu vou acessar aqui,
[10:30 - 10:31] post gris.
[10:32 - 10:33] Eu vou vir em console.
[10:34 - 10:36] Eu vou digitar no usuário aqui,
[10:36 - 10:37] para ficar mais fácil para mim.
[10:38 - 10:39] Post gris.
[10:40 - 10:41] E eu vou rodar o comandinho
[10:41 - 10:43] do console do post gris,
[10:43 - 10:44] que é o p-sql.
[10:45 - 10:47] Rodei o p-sql, pessoal.
[10:47 - 10:48] Estou dentro do console do post gris.
[10:49 - 10:50] Pode ver que mudou aqui, ó.
[10:50 - 10:51] E aqui eu vou rodar.
[10:51 - 10:52] Create
[10:52 - 10:54] Database
[10:54 - 10:56] CalCon.
[10:57 - 10:58] Vamos chamar de CalCon, né?
[10:58 - 10:58] Que é o nome dele.
[10:59 - 10:59] Dou um enter.
[11:00 - 11:01] Apareceu lá,
[11:01 - 11:02] Create Database.
[11:02 - 11:03] Significa que está tudo certo.
[11:04 - 11:05] Create Database,
[11:05 - 11:06] nome do banco,
[11:06 - 11:07] ponto e vírgula.
[11:08 - 11:08] Feito isso, pessoal,
[11:09 - 11:10] posso desconectar aqui.
[11:10 - 11:10] Beleza.
[11:11 - 11:13] O meu post gris já tem um banco vazio lá,
[11:13 - 11:14] chamado CalCon,
[11:14 - 11:15] para quando iniciar a aplicação,
[11:16 - 11:17] ele já preencher esse banco para mim.
[11:18 - 11:18] Então,
[11:18 - 11:19] simplesinho, pessoal.
[11:19 - 11:20] Daqui mesmo,
[11:20 - 11:22] o que eu recomendo que vocês mudem?
[11:22 - 11:23] Essa secret key.
[11:23 - 11:26] E aqui vocês vão ter que vir aqui, ó,
[11:26 - 11:27] e colocar o endereço que vocês querem
[11:27 - 11:30] do sistema, tá?
[11:30 - 11:31] Então, tem que fazer essa mudança aí.
[11:32 - 11:33] Mudou aqui em cima?
[11:33 - 11:35] Muda aqui embaixo também
[11:35 - 11:36] nas rotas do traffic.
[11:36 - 11:36] Então,
[11:36 - 11:37] esse aqui é para o traffic,
[11:38 - 11:39] esse daqui é para a aplicação
[11:39 - 11:40] poder saber
[11:40 - 11:41] o endereço dela.
[11:41 - 11:41] Pessoal,
[11:41 - 11:44] é um dos sistemas mais fáceis de configurar.
[11:44 - 11:45] Muito simples mesmo.
[11:45 - 11:47] Não tem onde errar aqui, tá?
[11:47 - 11:49] Mas se tiver alguma dúvida, pessoal,
[11:49 - 11:50] vai na comunidade,
[11:50 - 11:52] abra na comunidade um tópico
[11:52 - 11:53] na área de ajuda
[11:53 - 11:54] que a gente vai lá e responde vocês.

---

## 📄 Transcrição Integral Contínua

Além de fazer essa visão geral aqui do Stack, pessoal, vocês vão lidar aqui com as variáveis de ambiente do CAL.
Não são muitas, tá? Inclusive tem algumas a mais aqui que eu vou explicar para vocês, mas basicamente, ó, ele tem uma variável de ambiente, pessoal,
que é a Next Public License Consente, um belo nome, poderia ser uma sigla só para a gente, para facilitar a nossa vida, né?
Mas, é, eu estou concordando com a licença dele. Se você for aqui no Docker Hub, no Docker Hub dele, ó, no Docker, é, carro com Docker.
Curiosamente, eles fazem uma coisa que é muito difícil de a gente ver em sistema Open Source.
Eles põem uma variável de ambiente aonde eu aceito a licença dele.
Então, aqui, por exemplo, na licença dele, ele fala, né, ó, o código vai ficar Open Source,
né, é, e também fala, eu não posso recompilar e não posso vender o código.
Tá vendo, ó, então, então aqui, ó, eu tenho que vir aqui e pôr um agri aqui na minha licença.
Se eu não colocar esse valorzinho aqui, ó, a instalação não acontece.
Então, e, por incrível que pareça, na documentação deles, não tem o valor agri ali, né, ó.
Depois você testa para vocês verem, se lança sem o agri, ele não instala.
Então, eu vou pôr nessa variável e nessa variável aqui, só para poder concordar com a licença maluca dele.
É um sistema Open Source que eu tenho que explicitamente concordar com a licença deles.
Aqui, pessoal, eu vou definir o modo de execução do Node.
O call, pessoal, boa parte do call é feito em Node.
Então, ele meio que pré-compila para você a aplicação.
E para pré-compilar bem a aplicação, ele tem que estar no modo, o Node tem que estar no modo produção.
Então, eu só estou explicitamente informando isso para ele.
No caso, pessoal, não tem como eu usar outro valor aqui, tá?
Se você colocar outro valor aqui, tem que ser produção, tá bom?
E aqui, pessoal, tem esses dois caras aqui, ó.
Next Out Secret Calenzo Encryption Key.
Esse Calenzo Encryption Key, ele ficou aqui, pessoal, para retrocompatibilidade, tá?
Então, vamos acessar aquele site, depois eu vou deixar para vocês aqui o link que está na aula, vocês me cobram.
Do Avast, que a gente já acessou aqui o do Avast.
Para poder gerar uma chave grande aqui, né?
Aqui, por exemplo, ele não coloca um exemplo viável, mas ele fala, pessoal, que tem que ter 32 posições.
Então, vocês viram já que tem sistema que tem 40, 42, tem sistema que tem 15, aqui são 32 posições.
Então, vocês vão vir aqui, ó, 32.
É esse valor aqui que você vai copiar e vai colar aqui.
Eu recomendo, pessoal, que você use o menos valor nos dois, tá?
No de cima e no de baixo.
Eu não fiz aqui porque o meu aqui é de teste, mas o que vocês colocarem aqui, vocês também coloquem aqui.
Luiz, mas por que que você está usando o variável do Calenzo, sendo que ele não é mais Calenzo?
Ele é...
Nome horrível, né, pessoal?
Não parece que escreveu errado mesmo.
Ele é agora Cal.
Por retrocompatibilidade.
Eu não sei se internamente eles ainda usam isso, mas por muito tempo ainda ficou.
Pode ver que aqui na própria Envy dele, ó, na própria Envy dele, do Cal, que foi mudado três meses atrás, ainda é essa variável Calenzo, ó.
Tá, então, é...
Ficar atentos daí, tá, gente?
É esse nome aqui mesmo, tá?
Não é Cal aqui não, tá?
Então, o que você colocar aqui, você pode colocar aqui.
Se você quiser pôr diferente, pode pôr diferente também, mas eu acho que fica legal manter as duas iguais ali, tá?
Aí, pessoal, a gente vem aqui na confusão que eles fizeram ao longo do tempo de endereços.
Então, se você for olhar aqui na variável de ambiente dele, ele fala, ó, que o base URL e o next public app URL
parecem os nomes de variável do DeFi, né?
Eles não têm mais, ó.
Então, next public web app URL.
Esse eu tenho aqui, ó.
E o next public API v2.
Então, em teoria, essas duas variáveis aqui, ó, elas são obrigatórias.
Porém, ao longo do tempo, com a experiência, a gente foi detectando que ele precisa de outras variáveis
para poder compilar e que elas não são documentadas.
Se você for no código, você acha ela.
O bom do open source, pessoal, é isso.
Até é uma... é sempre uma... uma questão que eu sempre recebo na comunidade.
Luiz, como é que eu monto um stack?
Pessoal, o dev, ele tem que dar o stack para a gente.
Ele tem que dar um arquivo env lá para a gente saber quais são as variáveis de ambiente, né?
Que tem no sistema.
Só que o dev, pessoal, ele é muito preguiçoso.
Ele é muito preguiçoso.
Né?
Então, assim, a gente acaba ficando na mão.
Então, pode ver, ó.
Se eu venho aqui no Docker e olho a variável de ambiente do Docker,
ela tem poucas variáveis.
Se eu vou na aplicação e olho a variável de ambiente da aplicação,
tem coisa pra caramba aqui.
Olha só.
Tudo isso aqui são opções de configuração dele, ó.
Então, pessoal, é até difícil acompanhar, porque eles vão mexendo com o tempo.
Olha que eu estou rodando até agora o mouse.
Então, eu separei para vocês aqui no stack as que são mais críticas, tá?
Mas tem tudo que eu li na aula.
Eu põe para vocês também depois os links,
para que vocês possam acompanhar aqui, tá?
As variáveis.
Mas essas variáveis aqui, pessoal, são as mais críticas.
Então, vamos colocar o mesmo endereço em todas elas,
com exceção dessa daqui.
Eu vou até colocar um pouquinho mais para baixo aqui, ó.
Para ficar mais fácil para vocês.
Que não fiz no DeFi, para poder agrupar e visualmente a gente não errar, né?
Então, olha só.
Todas as variáveis vão ter o mesmo endereço.
Tá bom?
Só essa daqui, ó.
Next public API, que vai ter um outro endereço que ele é local,
porque eu não tenho API rodando nesse servidor, tá?
Mas eu tenho que especificar essa variável,
senão ele não funciona também sem essa variável aqui.
E por fim, pessoal, a gente tem um ponto importante aqui.
Isso aqui eu achei muito legal do Cal.
Eu queria que todos os sistemas fizessem.
Quem aqui fez nosso curso antigo?
A gente usou o PgBalser para fazer uma espécie de proxy,
um controle de conexão do Postgre.
O PgBalser que é amplamente utilizado no universo do Postgre.
Se você for usar um banco gerenciado em qualquer provedor por aí,
com certeza vai ter um PgBalser lá.
Só que tinha um problema, pessoal.
Com o tempo, o Prisma, ele foi ficando incompatível com o PgBalser.
No sentido de, quando ele ia rodar a Migration,
se você estivesse usando o PgBalser,
ele não rodava legal a Migration.
Então, o que os sistemas fizeram, pessoal?
Meio que tiraram fora o nosso amigo PgBalser.
E nós estamos nesse momento.
Tanto é que nesse curso novo, eu não coloquei o PgBalser ainda.
Eu vou colocar sim que as aplicações voltarem a apertar a mão ali com ele.
Mas por enquanto, eles estão brigados.
O CAL, acredito eu, que até pelo SAS dele,
eles fizeram um negócio legal aqui, que é o seguinte.
Eu vou ter essa variável aqui.
Deixa eu até arrumar o nomezinho, vou ficar bonitinho aqui.
Eu vou ter essa variável aqui,
que é a database URL.
Aqui, pessoal, eu poderia perfeitamente colocar um endereço do meu PgBalser.
E eu vou ter essa database direct URL.
Então, o que acontece?
Quando eu vou rodar a aplicação,
ele roda aqui.
Com o PgBalser, bonitinho.
Onde está o problema?
Nas migrations.
Então, na hora que ele vai chamar as migrations,
quando você inicia o sistema,
ele usa essa variável aqui.
Então, olha que legal.
Olha como é que os caras foram
pensar em uma solução extremamente simples
e totalmente funcional.
Estou na aplicação,
eu vou com o PgBalser.
Eu vou rodar a migration,
eu não estou com o PgBalser.
Simples.
Então, se você aí ainda usa o PgBalser,
então você vai colocar nessa URL de baixo
o endereço do PgBalser,
nessa URL de cima
o endereço do PostGree.
Se você não faz ideia do que eu estou falando,
pessoal, Luiz, não sei nem o que é o PgBalser.
Beleza, não tem problema nenhum.
Vamos conectar direto todo mundo no PostGree, tá?
Então, é aquela string de conexão clássica do PostGree
que vocês estão cansados de ver aqui no curso.
Driver,
PostGree SQL,
o nome do usuário,
que por padrão é PostGree,
lá no nosso stackzinho do PostGree,
pessoal, já deixei bonitinho para vocês.
Então, o nome do usuário é padrão aqui,
a gente não customizou nada,
não tem variável de ambiente aqui de nome do usuário.
Então, o nome do usuário é PostGree.
A senha do PostGree,
que é essa senha.
A minha senha, pessoal, chama a senha
e no stack está a senha
para que vocês não usem
e para que fique mais fácil
para eu poder gravar aqui a minha aula.
Pelo amor de Deus, pessoal,
se eu descobrir um servidor com senha na senha,
aí eu vou xingar, hein?
Arroba, endereço do host.
Qual que é o endereço do host?
É o nome do serviço.
O meu serviço, o serviço PostGree,
o service name dele é esse daqui,
PostGree.
Então, é esse nome que você vai colocar aqui.
Dois pontos porta.
No meu caso aqui é 5432,
que é a porta padrão do PostGree,
barra o nome do banco de dados.
Então, pessoal, é uma string de conexão
que hoje a maioria dos sistemas usa,
Evolution usa assim,
ou DeFi usa assim,
diversos sistemas usam assim.
E está cada vez mais comum
vocês utilizarem assim.
Então, é bom até vocês programarem
a cabeça de vocês.
Coloca aí no seu segundo cérebro
essa anotação de falar
Nossa, isso aqui é uma string de conexão.
Aqui tem todas as informações
do meu banco de dados.
Não posso jamais compartilhar
isso aqui com ninguém.
Tá, gente?
Então, nome do usuário,
dois pontos senha,
arroba, host,
dois pontos porta,
barra, banco de dados.
Daqui a dez vezes
que vocês fizerem isso aqui funcionar,
vocês vão gravar isso daqui, tá?
Então, não se preocupem com isso daí.
Mesma coisa aqui embaixo, né?
Lembrando que nesse daqui,
em teoria,
eu vou direto para o post gris.
Nesse daqui,
eu poderia ir para um pg-bouncer.
Então, basicamente,
é isso daqui, tá, gente?
O cal não cria o banco para a gente.
Então, o que eu vou ter que fazer aqui,
pessoal?
Eu vou vir aqui
no containers,
eu vou acessar aqui,
post gris.
Eu vou vir em console.
Eu vou digitar no usuário aqui,
para ficar mais fácil para mim.
Post gris.
E eu vou rodar o comandinho
do console do post gris,
que é o p-sql.
Rodei o p-sql, pessoal.
Estou dentro do console do post gris.
Pode ver que mudou aqui, ó.
E aqui eu vou rodar.
Create
Database
CalCon.
Vamos chamar de CalCon, né?
Que é o nome dele.
Dou um enter.
Apareceu lá,
Create Database.
Significa que está tudo certo.
Create Database,
nome do banco,
ponto e vírgula.
Feito isso, pessoal,
posso desconectar aqui.
Beleza.
O meu post gris já tem um banco vazio lá,
chamado CalCon,
para quando iniciar a aplicação,
ele já preencher esse banco para mim.
Então,
simplesinho, pessoal.
Daqui mesmo,
o que eu recomendo que vocês mudem?
Essa secret key.
E aqui vocês vão ter que vir aqui, ó,
e colocar o endereço que vocês querem
do sistema, tá?
Então, tem que fazer essa mudança aí.
Mudou aqui em cima?
Muda aqui embaixo também
nas rotas do traffic.
Então,
esse aqui é para o traffic,
esse daqui é para a aplicação
poder saber
o endereço dela.
Pessoal,
é um dos sistemas mais fáceis de configurar.
Muito simples mesmo.
Não tem onde errar aqui, tá?
Mas se tiver alguma dúvida, pessoal,
vai na comunidade,
abra na comunidade um tópico
na área de ajuda
que a gente vai lá e responde vocês.
