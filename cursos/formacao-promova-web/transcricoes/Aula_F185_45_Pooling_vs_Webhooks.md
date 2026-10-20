---
tipo: transcricao-aula
curso: Formação - Promova Web
especialista: Luiz Eduardo Oliveira Fonseca (Promovaweb)
modulo: "03. Integração N8N"
submodulo: "5 Triggers e Webhook no N8N (Módulo Básico)"
tag: "#F185"
message_id: 187
tamanho_mb: 52.54
atualizado: 2026-10-19
---

# #F185 45. Pooling vs Webhooks

- **Curso:** [[cursos/formacao-promova-web/CURSO|Formação - Promova Web (Luiz Eduardo Fonseca)]]
- **Módulo:** `03. Integração N8N` | **Submódulo:** `5 Triggers e Webhook no N8N (Módulo Básico)`
- **Tamanho do Arquivo Original:** `52.54 MB`
- **Cérebro de Referência:** [[cerebros_referencias/Luiz_Eduardo_Promovaweb/PERFIL_E_FRAMEWORKS|Dossiê Promovaweb]]
- **Voltar ao Índice:** [[cursos/formacao-promova-web/00_INDICE_FORMACAO_PROMOVA_WEB|Índice de Aulas]]

---

## ⏱️ Transcrição Detalhada com Carimbos de Tempo

[00:00 - 00:17] Pessoal, o primeiro tópico que eu quero abordar com vocês aqui é em relação aos tipos de Webhook, os tipos de trigger que vocês vão ter no N8N.
[00:17 - 00:25] Na programação, no dia a dia aqui da programação, e isso foi transferido também para esse universo no code, vocês vão lidar com dois tipos.
[00:25 - 00:36] Na verdade, pessoal, são três, daqui a pouquinho eu vou falar de um terceiro, mas 99% das vezes vocês vão lidar com dois tipos, os pooling e os webhooks.
[00:36 - 00:43] No N8N, no universo do N8N, tanto um pooling quanto um webhook vai iniciar um workflow para vocês.
[00:43 - 00:50] Então pode ver que aqui nesse meu N8N aqui, ele até fala, adicione a primeira etapa.
[00:50 - 00:59] A primeira etapa que você vai adicionar aqui é um trigger, é um sistema que vai iniciar o seu workflow, que pode ser tanto um pooling quanto um webhook.
[01:00 - 01:03] E é importante entender, pessoal, a diferença entre esses dois.
[01:03 - 01:13] O universo do pooling, antes da web, antes de existir essa popularização da web, estou falando que lá do ano 2000, por exemplo, 2000, 2005,
[01:14 - 01:18] a gente programava, a gente já programava, mas a gente não tinha o conceito de webhook ainda.
[01:18 - 01:20] Então o que a gente fazia era um pooling.
[01:20 - 01:28] Ou seja, o meu sistema aqui, ele ia ficar toda hora perguntando para algum outro sistema se tinha informação para ele.
[01:28 - 01:31] Então vamos imaginar, pessoal, o cenário do Hotmart.
[01:31 - 01:36] Então você ia montar um sistema que ia ficar a cada minuto perguntando,
[01:36 - 01:38] Hotmart, tem um novo aluno aí? Não.
[01:38 - 01:40] Hotmart, tem um novo aluno aí? Não.
[01:41 - 01:43] Hotmart, tem um outro aluno aí? Ah, tem.
[01:43 - 01:46] Aí ele me passava lá os dados do novo aluno.
[01:46 - 01:52] Então o pooling é o seu sistema que vai buscar informação em um sistema externo.
[01:52 - 01:55] Então você cria, por exemplo, agendamento.
[01:55 - 01:59] A gente vai ver aqui o Node Schedule, que você pode definir um intervalo de tempo
[01:59 - 02:03] para o seu workflow iniciar e poder, por exemplo, buscar informações.
[02:04 - 02:08] Mas esse modelo, pessoal, ele não é defasado, tá bom?
[02:08 - 02:11] Muita gente acha que o webhook veio para substituir esse modelo.
[02:11 - 02:14] Não. Os dois funcionam. Você vai usar os dois, tá bom?
[02:15 - 02:18] Mas cada vez menos a gente usa o pooling.
[02:18 - 02:21] Tem aplicabilidade? Com certeza tem.
[02:22 - 02:25] Eu vou dizer para vocês, pessoal, no meu aqui da Promovweb,
[02:26 - 02:29] eu busco o tempo inteiro informação no Hotmart.
[02:29 - 02:32] Luiz, mas o Hotmart não manda o webhook?
[02:32 - 02:34] Manda, mas eu prefiro ir lá e buscar.
[02:34 - 02:36] É mais controlável, tá gente?
[02:36 - 02:38] Essa questão aqui é mais controlável.
[02:38 - 02:41] Então não me entendam que é uma maneira antiga de se fazer.
[02:41 - 02:46] Ela foi a primeira maneira de se fazer, depois que veio o webhook,
[02:46 - 02:51] mas hoje em dia você também vai utilizar os dois da mesma maneira.
[02:51 - 02:55] Então o pooling, pessoal, a sua aplicação vai verificar a informação.
[02:55 - 02:58] Por exemplo, você pode ficar a cada um minuto
[02:58 - 03:01] verificar se tem um novo registro no banco de dados.
[03:02 - 03:06] A cada um minuto, você pode ir buscar uma informação em um sistema terceiro
[03:06 - 03:08] para verificar se tem um novo post no WordPress,
[03:09 - 03:11] se tem um novo item em um RSS.
[03:12 - 03:14] Enfim, você pode ir buscar buscando informações
[03:14 - 03:16] no tempo em que você vai fazer isso de maneira regular.
[03:16 - 03:19] Você vai definir ali um cronograma,
[03:19 - 03:21] você vai definir uma maneira fixa
[03:21 - 03:23] de ficar buscando isso daí, tá bom?
[03:23 - 03:27] Talvez você acesse um banco de dados, talvez você acesse uma API,
[03:27 - 03:30] mas parte da sua aplicação e buscar essa informação.
[03:31 - 03:33] O webhook, pessoal, é o contrário.
[03:33 - 03:37] É a aplicação externa, assim que acontece um evento lá,
[03:37 - 03:39] assim que o Hotmart fizer uma venda,
[03:40 - 03:43] no mesmo instante ele encaminha para mim esse webhook.
[03:44 - 03:47] Então eu não precisaria ficar buscando informação lá.
[03:47 - 03:49] Assim que acontecer, ele vai me enviar.
[03:50 - 03:50] Tá bom?
[03:50 - 03:51] Então essa é a diferença.
[03:51 - 03:55] O pooling, você busca, de acordo com o intervalo de tempo,
[03:55 - 03:58] no webhook, assim que acontecer, você já recebe.
[03:59 - 04:00] Imagina o WhatsApp, por exemplo,
[04:01 - 04:04] ele ter que ficar a cada um minuto verificando
[04:04 - 04:05] se alguém mandou a mensagem para você
[04:05 - 04:07] e aí ia aparecer a mensagem para você.
[04:07 - 04:08] Então não é assim que funciona.
[04:08 - 04:09] No webhook, não.
[04:09 - 04:10] Assim que a pessoa mandou a mensagem,
[04:11 - 04:12] você já recebe a notificação,
[04:12 - 04:13] você já recebe a mensagem ali,
[04:13 - 04:15] praticamente em tempo real.
[04:15 - 04:17] Eu falei praticamente em tempo real
[04:17 - 04:19] porque existem,
[04:20 - 04:21] que é esse esquema que eu falei para vocês aqui,
[04:21 - 04:23] que é o terceiro, esse esquema.
[04:23 - 04:24] Que esse daqui, pessoal,
[04:24 - 04:25] o pooling e o webhook,
[04:25 - 04:27] são os modelos clássicos.
[04:27 - 04:29] Então ou você tem que buscar a informação
[04:29 - 04:32] ou a informação chega até você.
[04:32 - 04:32] Tá bom?
[04:33 - 04:34] A diferença, pessoal,
[04:34 - 04:35] é que no pooling,
[04:35 - 04:36] eu não fico,
[04:36 - 04:38] como é que eu posso dizer para vocês,
[04:38 - 04:39] eu não fico o tempo inteiro
[04:39 - 04:41] conectado nesse outro sistema.
[04:41 - 04:43] Então eu vou dar um exemplo do Hotmart.
[04:43 - 04:45] Eu vou na API do Hotmart,
[04:45 - 04:46] eu me conecto nela,
[04:46 - 04:47] eu faço uma pesquisa
[04:47 - 04:49] e eu fecho a conexão.
[04:49 - 04:50] Eu vou no banco de dados,
[04:50 - 04:52] eu me conecto no banco de dados,
[04:52 - 04:53] faço uma pesquisa,
[04:54 - 04:55] fecho a conexão com o banco de dados.
[04:55 - 04:57] Então no universo do pooling,
[04:58 - 05:00] eu tenho que conectar,
[05:00 - 05:01] pesquisar, desconectar,
[05:01 - 05:03] conectar, pesquisar, desconectar.
[05:03 - 05:05] No universo do webhook,
[05:05 - 05:06] a mesma coisa.
[05:06 - 05:08] Então quando existir lá
[05:08 - 05:09] uma nova venda no Hotmart,
[05:09 - 05:11] esse webhook vai se conectar
[05:11 - 05:13] no endereço meu aqui do meu NATN,
[05:13 - 05:15] vai enviar essa informação para mim
[05:15 - 05:16] e acabou ali
[05:16 - 05:18] a comunicação entre eles.
[05:18 - 05:20] Então nesses dois modelos,
[05:20 - 05:20] pessoal,
[05:20 - 05:21] eles são desconectados.
[05:22 - 05:24] O terceiro que eu falei para vocês,
[05:25 - 05:26] ele é relativamente novo.
[05:27 - 05:28] Eu digo relativamente novo
[05:28 - 05:29] porque esses dois aqui
[05:29 - 05:30] são bem antigos,
[05:30 - 05:31] mas esse outro,
[05:31 - 05:32] vamos colocar aí
[05:32 - 05:35] 10 anos no máximo
[05:35 - 05:35] que existe aí
[05:35 - 05:37] a questão aí de stream.
[05:38 - 05:39] O stream, pessoal,
[05:39 - 05:41] ele é um modelo um pouco diferente
[05:41 - 05:42] porque ele é o seguinte,
[05:42 - 05:43] ele é uma junção ali
[05:43 - 05:45] do pooling com o webhook,
[05:45 - 05:48] mas ele funciona literalmente
[05:48 - 05:48] em tempo real.
[05:49 - 05:50] Um exemplo que vocês vão ver
[05:50 - 05:51] aqui no curso
[05:51 - 05:52] é o próprio Rabbit.
[05:52 - 05:53] Então o Rabbit,
[05:54 - 05:55] quando vocês forem utilizar
[05:55 - 05:56] as filas do Rabbit,
[05:56 - 05:58] o seu NATN
[05:58 - 06:00] vai manter uma conexão ativa
[06:00 - 06:02] o tempo inteiro com o Rabbit.
[06:02 - 06:03] mais ou menos
[06:03 - 06:04] o que acontece com o pooling.
[06:04 - 06:06] Então o seu NATN
[06:06 - 06:07] vai até o Rabbit
[06:07 - 06:07] e fala assim,
[06:07 - 06:07] Rabbit,
[06:08 - 06:09] eu estou conectado aqui.
[06:10 - 06:11] Essa conexão, pessoal,
[06:11 - 06:12] vai demorar dias.
[06:12 - 06:13] Em teoria,
[06:13 - 06:14] nunca vai cair.
[06:14 - 06:15] Talvez ela só caia
[06:15 - 06:16] quando você atualizar
[06:16 - 06:17] o seu NATN
[06:17 - 06:19] ou quando você desativar
[06:19 - 06:20] ou despublicar
[06:20 - 06:21] um workflow.
[06:21 - 06:22] Mas se o seu workflow
[06:22 - 06:23] está ativo,
[06:23 - 06:25] o seu NATN
[06:25 - 06:26] está conectado
[06:26 - 06:26] com o seu Rabbit.
[06:27 - 06:27] Essa conexão
[06:27 - 06:28] nunca cai,
[06:28 - 06:28] tá bom?
[06:29 - 06:30] E assim que acontece
[06:30 - 06:31] um evento,
[06:31 - 06:32] ele envia para você
[06:32 - 06:33] através dessa comunicação
[06:33 - 06:34] que está sempre ativa.
[06:35 - 06:36] Então ele é um misto
[06:36 - 06:37] de pooling com o webhook,
[06:37 - 06:37] tá?
[06:38 - 06:39] O stream, pessoal,
[06:39 - 06:40] ele é muito voltado
[06:40 - 06:40] quando você tem
[06:40 - 06:41] um volume enorme
[06:41 - 06:42] de informações.
[06:42 - 06:43] Se eu tenho
[06:43 - 06:44] muita informação
[06:44 - 06:45] para buscar
[06:45 - 06:46] no pooling,
[06:46 - 06:47] eu vou ter um problema
[06:47 - 06:48] porque, nossa,
[06:48 - 06:49] imagina eu ter que ficar
[06:49 - 06:50] conectando 100 vezes
[06:50 - 06:51] num banco de dados
[06:51 - 06:52] para poder buscar isso daí.
[06:52 - 06:53] De novo,
[06:53 - 06:54] conecta, pesquisa, fecha.
[06:55 - 06:56] Conecta, pesquisa, fecha.
[06:56 - 06:57] Conecta, pesquisa, fecha.
[06:58 - 06:59] Tecnicamente é inviável.
[07:00 - 07:00] Para o webhook,
[07:00 - 07:01] é a mesma coisa.
[07:02 - 07:02] Então pegue lá
[07:02 - 07:03] um WhatsApp.
[07:03 - 07:04] O WhatsApp é um sistema
[07:04 - 07:05] de stream.
[07:06 - 07:07] Ele usa o WebSocket.
[07:07 - 07:08] Então ele fica o tempo
[07:08 - 07:08] tendo conectado
[07:08 - 07:09] verificando se tem
[07:09 - 07:10] novas mensagens.
[07:11 - 07:11] Assim que chega
[07:11 - 07:12] uma mensagem,
[07:12 - 07:13] essa conexão
[07:13 - 07:14] que já está ativa
[07:14 - 07:15] só busca a mensagem
[07:15 - 07:16] e exibe em tempo real
[07:16 - 07:16] para você.
[07:17 - 07:18] Imagina se fosse
[07:18 - 07:19] um webhook.
[07:19 - 07:20] Então ia ter que
[07:20 - 07:21] sair do servidor
[07:21 - 07:21] do WhatsApp
[07:21 - 07:22] para algum outro lugar
[07:22 - 07:23] para poder vir
[07:23 - 07:24] para o meu aparelho
[07:24 - 07:24] e até um delayzinho
[07:24 - 07:25] e até um tempo
[07:25 - 07:26] e poderia até
[07:26 - 07:28] correr alguma perca
[07:28 - 07:29] de mensagem
[07:29 - 07:31] nesse sistema.
[07:31 - 07:32] Então pessoal,
[07:32 - 07:32] é muito importante
[07:32 - 07:33] vocês entenderem
[07:33 - 07:33] esses três.
[07:33 - 07:34] O NeyChain
[07:34 - 07:35] tem suporte
[07:35 - 07:36] para esses três sistemas.
[07:36 - 07:37] a gente vai fazer
[07:37 - 07:38] pooling através
[07:38 - 07:39] do Node Schedule
[07:39 - 07:40] que é ficar
[07:40 - 07:40] agendando ali
[07:40 - 07:41] execuções
[07:41 - 07:42] dos seus workflows
[07:42 - 07:43] de tempos em tempos.
[07:43 - 07:44] Vocês vão utilizar
[07:44 - 07:45] o webhook
[07:45 - 07:46] na grande maioria
[07:46 - 07:46] dos casos.
[07:47 - 07:47] Vamos chutar
[07:47 - 07:48] o número
[07:48 - 07:49] para quem gosta
[07:49 - 07:49] de número.
[07:50 - 07:51] 90% das vezes
[07:51 - 07:52] vocês vão utilizar
[07:52 - 07:54] o webhook.
[07:54 - 07:55] O famoso
[07:55 - 07:55] data venha.
[07:56 - 07:56] Olha,
[07:57 - 07:57] dos meus aqui,
[07:57 - 07:58] por exemplo,
[07:58 - 07:59] 90% é o webhook.
[08:00 - 08:01] Algum workflow
[08:01 - 08:02] ou outro
[08:02 - 08:02] eu vou lá
[08:02 - 08:02] e busco
[08:02 - 08:03] do Hotmart.
[08:03 - 08:04] Então vamos colocar
[08:04 - 08:05] 5% para o pooling
[08:05 - 08:06] e 5% para o stream
[08:06 - 08:07] porque eu uso
[08:07 - 08:08] o filling em tudo.
[08:08 - 08:09] Tá bom?
[08:09 - 08:09] Mas assim,
[08:10 - 08:11] é nessa proporção.
[08:11 - 08:12] A esmagadora
[08:12 - 08:13] maioria das vezes
[08:13 - 08:14] vocês vão utilizar
[08:14 - 08:15] o webhook.
[08:16 - 08:17] Então são sistemas
[08:17 - 08:18] importantes
[08:18 - 08:18] para vocês entenderem.
[08:19 - 08:19] Pooling
[08:19 - 08:20] você vai buscar
[08:20 - 08:21] de tempos em tempos.
[08:21 - 08:22] O webhook
[08:22 - 08:23] ele chega para você
[08:23 - 08:24] automaticamente
[08:24 - 08:25] assim que alguma coisa
[08:25 - 08:25] acontece.
[08:26 - 08:27] E o stream
[08:27 - 08:28] ele fica o tempo
[08:28 - 08:29] inteiro conectado
[08:29 - 08:30] e assim que acontece
[08:30 - 08:31] algum evento
[08:31 - 08:32] ou se acontecer
[08:32 - 08:33] mil eventos
[08:33 - 08:34] você vai receber
[08:34 - 08:34] de uma maneira
[08:34 - 08:35] muito melhor
[08:35 - 08:36] essa informação.
[08:36 - 08:37] Então o NETN
[08:37 - 08:38] tem suporte para os três
[08:38 - 08:39] e a gente vai ver os três
[08:39 - 08:41] ao longo do curso
[08:41 - 08:42] aqui do NETN.
[08:42 - 08:42] Tá bom?
[08:42 - 08:43] Então é importante
[08:43 - 08:44] entender isso daqui.
[08:44 - 08:45] Então esse gráfico
[08:45 - 08:47] ele é bem interessante
[08:47 - 08:48] porque ele fica
[08:48 - 08:49] os meus dados
[08:49 - 08:50] estão prontos?
[08:50 - 08:50] Não.
[08:50 - 08:51] No pooling.
[08:51 - 08:52] Meu dado está pronto?
[08:52 - 08:53] Não.
[08:53 - 08:54] Está pronto?
[08:54 - 08:55] Agora está.
[08:55 - 08:56] Estou aqui os seus dados.
[08:56 - 08:57] Então aí o workflow
[08:57 - 08:57] vai lá e continua.
[08:58 - 08:59] Aqui no webhook não.
[09:00 - 09:01] aqui ele fala assim
[09:01 - 09:01] ó, me avisa aí
[09:01 - 09:02] quando está pronto.
[09:03 - 09:04] Então assim que acontecer
[09:04 - 09:04] lá um pedido
[09:04 - 09:05] ele fala
[09:05 - 09:06] ó, está aqui o pedido
[09:06 - 09:06] nesse endereço
[09:06 - 09:07] que você pediu
[09:07 - 09:08] para me colocar aqui.
[09:08 - 09:09] Então pessoal
[09:09 - 09:09] muito simples
[09:09 - 09:10] entender esses conceitos
[09:10 - 09:12] aqui, mas são conceitos
[09:12 - 09:14] mais aprofundados
[09:14 - 09:14] assim, mas é importante
[09:14 - 09:15] vocês entenderem.
[09:15 - 09:16] O que é um pooling
[09:16 - 09:17] o que é um webhook
[09:17 - 09:18] e o que é um stream.
[09:18 - 09:19] Tá bom?

---

## 📄 Transcrição Integral Contínua

Pessoal, o primeiro tópico que eu quero abordar com vocês aqui é em relação aos tipos de Webhook, os tipos de trigger que vocês vão ter no N8N.
Na programação, no dia a dia aqui da programação, e isso foi transferido também para esse universo no code, vocês vão lidar com dois tipos.
Na verdade, pessoal, são três, daqui a pouquinho eu vou falar de um terceiro, mas 99% das vezes vocês vão lidar com dois tipos, os pooling e os webhooks.
No N8N, no universo do N8N, tanto um pooling quanto um webhook vai iniciar um workflow para vocês.
Então pode ver que aqui nesse meu N8N aqui, ele até fala, adicione a primeira etapa.
A primeira etapa que você vai adicionar aqui é um trigger, é um sistema que vai iniciar o seu workflow, que pode ser tanto um pooling quanto um webhook.
E é importante entender, pessoal, a diferença entre esses dois.
O universo do pooling, antes da web, antes de existir essa popularização da web, estou falando que lá do ano 2000, por exemplo, 2000, 2005,
a gente programava, a gente já programava, mas a gente não tinha o conceito de webhook ainda.
Então o que a gente fazia era um pooling.
Ou seja, o meu sistema aqui, ele ia ficar toda hora perguntando para algum outro sistema se tinha informação para ele.
Então vamos imaginar, pessoal, o cenário do Hotmart.
Então você ia montar um sistema que ia ficar a cada minuto perguntando,
Hotmart, tem um novo aluno aí? Não.
Hotmart, tem um novo aluno aí? Não.
Hotmart, tem um outro aluno aí? Ah, tem.
Aí ele me passava lá os dados do novo aluno.
Então o pooling é o seu sistema que vai buscar informação em um sistema externo.
Então você cria, por exemplo, agendamento.
A gente vai ver aqui o Node Schedule, que você pode definir um intervalo de tempo
para o seu workflow iniciar e poder, por exemplo, buscar informações.
Mas esse modelo, pessoal, ele não é defasado, tá bom?
Muita gente acha que o webhook veio para substituir esse modelo.
Não. Os dois funcionam. Você vai usar os dois, tá bom?
Mas cada vez menos a gente usa o pooling.
Tem aplicabilidade? Com certeza tem.
Eu vou dizer para vocês, pessoal, no meu aqui da Promovweb,
eu busco o tempo inteiro informação no Hotmart.
Luiz, mas o Hotmart não manda o webhook?
Manda, mas eu prefiro ir lá e buscar.
É mais controlável, tá gente?
Essa questão aqui é mais controlável.
Então não me entendam que é uma maneira antiga de se fazer.
Ela foi a primeira maneira de se fazer, depois que veio o webhook,
mas hoje em dia você também vai utilizar os dois da mesma maneira.
Então o pooling, pessoal, a sua aplicação vai verificar a informação.
Por exemplo, você pode ficar a cada um minuto
verificar se tem um novo registro no banco de dados.
A cada um minuto, você pode ir buscar uma informação em um sistema terceiro
para verificar se tem um novo post no WordPress,
se tem um novo item em um RSS.
Enfim, você pode ir buscar buscando informações
no tempo em que você vai fazer isso de maneira regular.
Você vai definir ali um cronograma,
você vai definir uma maneira fixa
de ficar buscando isso daí, tá bom?
Talvez você acesse um banco de dados, talvez você acesse uma API,
mas parte da sua aplicação e buscar essa informação.
O webhook, pessoal, é o contrário.
É a aplicação externa, assim que acontece um evento lá,
assim que o Hotmart fizer uma venda,
no mesmo instante ele encaminha para mim esse webhook.
Então eu não precisaria ficar buscando informação lá.
Assim que acontecer, ele vai me enviar.
Tá bom?
Então essa é a diferença.
O pooling, você busca, de acordo com o intervalo de tempo,
no webhook, assim que acontecer, você já recebe.
Imagina o WhatsApp, por exemplo,
ele ter que ficar a cada um minuto verificando
se alguém mandou a mensagem para você
e aí ia aparecer a mensagem para você.
Então não é assim que funciona.
No webhook, não.
Assim que a pessoa mandou a mensagem,
você já recebe a notificação,
você já recebe a mensagem ali,
praticamente em tempo real.
Eu falei praticamente em tempo real
porque existem,
que é esse esquema que eu falei para vocês aqui,
que é o terceiro, esse esquema.
Que esse daqui, pessoal,
o pooling e o webhook,
são os modelos clássicos.
Então ou você tem que buscar a informação
ou a informação chega até você.
Tá bom?
A diferença, pessoal,
é que no pooling,
eu não fico,
como é que eu posso dizer para vocês,
eu não fico o tempo inteiro
conectado nesse outro sistema.
Então eu vou dar um exemplo do Hotmart.
Eu vou na API do Hotmart,
eu me conecto nela,
eu faço uma pesquisa
e eu fecho a conexão.
Eu vou no banco de dados,
eu me conecto no banco de dados,
faço uma pesquisa,
fecho a conexão com o banco de dados.
Então no universo do pooling,
eu tenho que conectar,
pesquisar, desconectar,
conectar, pesquisar, desconectar.
No universo do webhook,
a mesma coisa.
Então quando existir lá
uma nova venda no Hotmart,
esse webhook vai se conectar
no endereço meu aqui do meu NATN,
vai enviar essa informação para mim
e acabou ali
a comunicação entre eles.
Então nesses dois modelos,
pessoal,
eles são desconectados.
O terceiro que eu falei para vocês,
ele é relativamente novo.
Eu digo relativamente novo
porque esses dois aqui
são bem antigos,
mas esse outro,
vamos colocar aí
10 anos no máximo
que existe aí
a questão aí de stream.
O stream, pessoal,
ele é um modelo um pouco diferente
porque ele é o seguinte,
ele é uma junção ali
do pooling com o webhook,
mas ele funciona literalmente
em tempo real.
Um exemplo que vocês vão ver
aqui no curso
é o próprio Rabbit.
Então o Rabbit,
quando vocês forem utilizar
as filas do Rabbit,
o seu NATN
vai manter uma conexão ativa
o tempo inteiro com o Rabbit.
mais ou menos
o que acontece com o pooling.
Então o seu NATN
vai até o Rabbit
e fala assim,
Rabbit,
eu estou conectado aqui.
Essa conexão, pessoal,
vai demorar dias.
Em teoria,
nunca vai cair.
Talvez ela só caia
quando você atualizar
o seu NATN
ou quando você desativar
ou despublicar
um workflow.
Mas se o seu workflow
está ativo,
o seu NATN
está conectado
com o seu Rabbit.
Essa conexão
nunca cai,
tá bom?
E assim que acontece
um evento,
ele envia para você
através dessa comunicação
que está sempre ativa.
Então ele é um misto
de pooling com o webhook,
tá?
O stream, pessoal,
ele é muito voltado
quando você tem
um volume enorme
de informações.
Se eu tenho
muita informação
para buscar
no pooling,
eu vou ter um problema
porque, nossa,
imagina eu ter que ficar
conectando 100 vezes
num banco de dados
para poder buscar isso daí.
De novo,
conecta, pesquisa, fecha.
Conecta, pesquisa, fecha.
Conecta, pesquisa, fecha.
Tecnicamente é inviável.
Para o webhook,
é a mesma coisa.
Então pegue lá
um WhatsApp.
O WhatsApp é um sistema
de stream.
Ele usa o WebSocket.
Então ele fica o tempo
tendo conectado
verificando se tem
novas mensagens.
Assim que chega
uma mensagem,
essa conexão
que já está ativa
só busca a mensagem
e exibe em tempo real
para você.
Imagina se fosse
um webhook.
Então ia ter que
sair do servidor
do WhatsApp
para algum outro lugar
para poder vir
para o meu aparelho
e até um delayzinho
e até um tempo
e poderia até
correr alguma perca
de mensagem
nesse sistema.
Então pessoal,
é muito importante
vocês entenderem
esses três.
O NeyChain
tem suporte
para esses três sistemas.
a gente vai fazer
pooling através
do Node Schedule
que é ficar
agendando ali
execuções
dos seus workflows
de tempos em tempos.
Vocês vão utilizar
o webhook
na grande maioria
dos casos.
Vamos chutar
o número
para quem gosta
de número.
90% das vezes
vocês vão utilizar
o webhook.
O famoso
data venha.
Olha,
dos meus aqui,
por exemplo,
90% é o webhook.
Algum workflow
ou outro
eu vou lá
e busco
do Hotmart.
Então vamos colocar
5% para o pooling
e 5% para o stream
porque eu uso
o filling em tudo.
Tá bom?
Mas assim,
é nessa proporção.
A esmagadora
maioria das vezes
vocês vão utilizar
o webhook.
Então são sistemas
importantes
para vocês entenderem.
Pooling
você vai buscar
de tempos em tempos.
O webhook
ele chega para você
automaticamente
assim que alguma coisa
acontece.
E o stream
ele fica o tempo
inteiro conectado
e assim que acontece
algum evento
ou se acontecer
mil eventos
você vai receber
de uma maneira
muito melhor
essa informação.
Então o NETN
tem suporte para os três
e a gente vai ver os três
ao longo do curso
aqui do NETN.
Tá bom?
Então é importante
entender isso daqui.
Então esse gráfico
ele é bem interessante
porque ele fica
os meus dados
estão prontos?
Não.
No pooling.
Meu dado está pronto?
Não.
Está pronto?
Agora está.
Estou aqui os seus dados.
Então aí o workflow
vai lá e continua.
Aqui no webhook não.
aqui ele fala assim
ó, me avisa aí
quando está pronto.
Então assim que acontecer
lá um pedido
ele fala
ó, está aqui o pedido
nesse endereço
que você pediu
para me colocar aqui.
Então pessoal
muito simples
entender esses conceitos
aqui, mas são conceitos
mais aprofundados
assim, mas é importante
vocês entenderem.
O que é um pooling
o que é um webhook
e o que é um stream.
Tá bom?
