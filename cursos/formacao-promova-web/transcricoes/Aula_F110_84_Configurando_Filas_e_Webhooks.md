---
tipo: transcricao-aula
curso: Formação - Promova Web
especialista: Luiz Eduardo Oliveira Fonseca (Promovaweb)
modulo: "02. Setup das Aplicações"
submodulo: "7. Setup Evolution API 2"
tag: "#F110"
message_id: 112
tamanho_mb: 154.7
atualizado: 2026-10-19
---

# #F110 84. Configurando Filas e Webhooks

- **Curso:** [[cursos/formacao-promova-web/CURSO|Formação - Promova Web (Luiz Eduardo Fonseca)]]
- **Módulo:** `02. Setup das Aplicações` | **Submódulo:** `7. Setup Evolution API 2`
- **Tamanho do Arquivo Original:** `154.7 MB`
- **Cérebro de Referência:** [[cerebros_referencias/Luiz_Eduardo_Promovaweb/PERFIL_E_FRAMEWORKS|Dossiê Promovaweb]]
- **Voltar ao Índice:** [[cursos/formacao-promova-web/00_INDICE_FORMACAO_PROMOVA_WEB|Índice de Aulas]]

---

## ⏱️ Transcrição Detalhada com Carimbos de Tempo

[00:00 - 00:25] Pessoal, também tem aqui a questão do feedback, né, vamos chamar de feedback, fallback, não sei, callback, cada um dá um nome pra essas coisas aí, né, que é o seguinte, tudo que acontece na Evolution, ela pode enviar pra você o que a gente chama de evento, então eu mandei uma mensagem, é um evento, então ela vai mandar pro meu rabbit que eu enviei aquela mensagem, eu recebi uma mensagem, ele manda também esse evento de recebimento de mensagem,
[00:25 - 00:54] a pessoa abriu a mensagem, ele manda pra mim esse evento que a pessoa abriu a mensagem, ou seja, o tempo todo eu tô recebendo evento de Evolution, o modo padrão tradicional e que a gente pode configurar lá no manager também, né, é pra você poder habilitar o webhook, tá, então até tem aqui, ó, eu vou até misturar essas duas partes pra vocês pra explicar de uma maneira mais fácil, então eu vou ter aqui os webhooks, eu vou até remover esses webhooks aqui, porque eles não são tão utilizados assim,
[00:54 - 00:58] até pra dar uma limpadinha no stack pra vocês, tá, então, beleza.
[01:00 - 01:14] Então é o seguinte, vamos pegar aqui, ó, o rabbit é uma maneira que você tem de receber esses eventos usando uma fila, o webhook é uma maneira que você tem de receber esses eventos em tempo real,
[01:15 - 01:23] então as mesmas informações que você pode receber por webhooks, são as mesmas informações que você pode receber por rabbit.
[01:23 - 01:28] Aonde tá a diferença aí, pessoal? Tá na confiabilidade do meio.
[01:29 - 01:33] O webhook, pessoal, é um sistema chamando um outro sistema uma vez só.
[01:34 - 01:38] Meu irmão, tem uma carta aí, pum, putz, caiu aqui a carta, perdeu.
[01:39 - 01:40] É mais ou menos isso, o webhook é isso.
[01:40 - 01:42] É uma chance que você tem de acertar.
[01:43 - 01:46] Segundo problema de webhook, eu preciso escalar ele,
[01:47 - 01:52] porque pode ser que você tenha um cliente aí que tenha muitos eventos o tempo inteiro no WhatsApp dele.
[01:52 - 01:55] Então é o tempo inteiro mandando webhook.
[01:55 - 02:02] O seu sistema aqui, por exemplo, o NHN, ele tem que ter uma carga grande de ficar aguentando receber aquela quantidade de webhook.
[02:02 - 02:08] Então você não só não tem tanta confiança no trânsito da informação, como também você tem que se preocupar em escalar ela.
[02:09 - 02:10] Aí entra a fila.
[02:11 - 02:12] A ideia da fila, o que que é?
[02:12 - 02:15] Olha, tem um novo webhook, uma nova mensagem aqui.
[02:15 - 02:16] Põe na fila.
[02:16 - 02:21] Daqui a pouco eu vou lá e leio isso daí, a hora que eu quiser ou a hora que o sistema precisar.
[02:21 - 02:27] Eu tenho aqui um workflow do NHN que fica pegando toda hora essas mensagens, processando 24 horas por dia.
[02:27 - 02:29] Mas eu saio do tempo real.
[02:29 - 02:32] Então a informação chega, cai na fila e beleza.
[02:33 - 02:33] Beleza.
[02:33 - 02:36] Em algum momento eu vou buscar essa informação e processar ela.
[02:36 - 02:37] Mas não precisa ser em tempo real.
[02:38 - 02:40] Então pessoal, o webhook, com o passar do tempo,
[02:42 - 02:45] a gente pode brincar que ele virou um problema.
[02:46 - 02:51] Então geralmente, pessoal, você vai vir aqui e você não vai querer usar o webhook global.
[02:51 - 02:56] Até porque, pessoal, esse webhook global aqui, ele tem mais um agravante.
[02:56 - 02:59] Ele funciona para todas as instâncias.
[03:00 - 03:01] Então, toda e qualquer instância.
[03:01 - 03:05] Vamos pegar um cenário comum aí, que você tem uma Evolution só e cinco instâncias nela.
[03:06 - 03:11] Esse endereço aqui, olha, ele vai receber o tempo inteiro informações de todas as cinco instâncias.
[03:12 - 03:15] Então o que o Davidson fez em algum momento na Evolution 1 ainda?
[03:16 - 03:16] Ele falou assim, olha, beleza.
[03:17 - 03:21] Então, além de poder ter o webhook global, que é menos utilizado,
[03:22 - 03:24] eu vou poder ter o webhook por instância.
[03:25 - 03:27] A gente vai ver isso aí mais para frente no curso.
[03:27 - 03:31] Então, eu recomendo, pessoal, até para você que faz um uso mais básico,
[03:32 - 03:34] talvez quem desenvolve algum sistema,
[03:34 - 03:37] talvez quem faz um uso muito avançado precise disso.
[03:37 - 03:41] Mas, de novo, 99% das pessoas não precisam disso aqui.
[03:42 - 03:45] Então, vamos deixar por padrão desabilitado.
[03:45 - 03:47] Luiz, eu preciso de webhook para esse cliente aqui.
[03:48 - 03:49] Então, vamos na instância dele lá no manager
[03:49 - 03:52] e vamos configurar lá o webhook só para ele.
[03:52 - 03:55] Os outros clientes seus aqui, olha, não estão mandando nada, tá, pessoal?
[03:55 - 03:59] Então, com o passar do tempo, isso aqui ficou um recurso menos usado.
[04:00 - 04:01] O webhook é usado.
[04:01 - 04:02] Estou falando do global.
[04:02 - 04:03] O global é menos usado.
[04:04 - 04:05] O webhook de instância, beleza.
[04:06 - 04:08] Você vai ter muito uso para ele.
[04:08 - 04:11] E a mesma regra, pessoal, aqui para o Revit.
[04:12 - 04:15] Então, de novo, você precisa processar isso.
[04:16 - 04:18] Você precisa receber essas informações.
[04:18 - 04:20] Você quer fazer algo com elas?
[04:20 - 04:22] Então, vamos vir aqui e vamos habilitar o Revit.
[04:23 - 04:25] Eu prefiro muito mais que vocês usem o Revit
[04:25 - 04:28] do que vocês usem o webhook, tá?
[04:28 - 04:30] Até para você que vai usar o NHN.
[04:31 - 04:35] Você que vai usar o NHN, melhor ainda usar o Revit.
[04:35 - 04:38] Deixa a Evolution alimentar a fila.
[04:38 - 04:41] A gente vai criando workflows ali para poder consumir essa fila, tá?
[04:42 - 04:43] E aqui, pessoal, é o seguinte.
[04:43 - 04:45] Você vai ter que vir lá no seu Revit.
[04:46 - 04:47] Então, eu tenho aqui um Revit rodando.
[04:48 - 04:49] Eu vou vir aqui no meu Revit.
[04:50 - 04:52] Lá no seu Revit, a gente viu no curso de Revit,
[04:52 - 04:57] você passa usuário, senha e o virtual host.
[04:57 - 05:00] De novo, pessoal, no meu caso aqui,
[05:00 - 05:03] é só para fins didáticos, tá, gente?
[05:04 - 05:07] O meu usuário é usuário, a minha senha, a senha, tá, gente?
[05:07 - 05:10] Mas, pelo amor de Deus, não faz isso no de vocês aí, tá?
[05:10 - 05:13] Está aqui só porque o professor precisa mostrar para vocês.
[05:13 - 05:16] De novo, se eu colocar uma senha aqui,
[05:16 - 05:17] vocês vão usar a senha que eu coloquei aqui.
[05:18 - 05:19] Então, eu coloquei essa, porque eu tenho certeza que essa daqui,
[05:20 - 05:21] vocês não vão deixar rodando.
[05:21 - 05:22] Isso aqui não pode já passar, pessoal.
[05:22 - 05:23] Eu vou testar depois, hein?
[05:23 - 05:26] Eu vou abrir uns três Revit depois aí.
[05:26 - 05:29] Quero ver quem colocou o usuário e senha lá para poder pegar, hein?
[05:30 - 05:32] Então, pessoal, esse nome aqui, o do v-host,
[05:33 - 05:35] o padrão do Revit, é uma barra, tá?
[05:36 - 05:37] É o root ali, né?
[05:38 - 05:40] Com o passar do tempo, quem aqui é aluno a mais tempo,
[05:40 - 05:45] lá em 2022, eu optei por utilizar default como nome.
[05:45 - 05:47] Esse nome, pessoal, não tem nenhuma ligação com o Revit.
[05:47 - 05:53] É o nome que eu escolhi de nome padrão, né?
[05:53 - 05:56] Até porque, na literatura, o pessoal acaba usando kiwi, né?
[05:56 - 05:57] Usando como fila.
[05:57 - 05:59] Mas eu não gosto de usar kiwi, eu prefiro usar o nome default, né?
[06:00 - 06:02] Então, de novo, né?
[06:02 - 06:06] Tem que ter o nome do v-host, tem que ter o usuário e tem que ter a senha.
[06:07 - 06:09] Lembrando que o meu Revit está aqui, ó.
[06:09 - 06:11] Revit MQ, tá?
[06:11 - 06:12] Então, é o nome do meu serviço.
[06:13 - 06:15] Eu vou vir aqui na minha variável de ambiente, ó.
[06:15 - 06:16] Usuário 2.senha.
[06:17 - 06:19] Então, no meu caso aqui dá certinho.
[06:19 - 06:21] O nome de vocês, pelo amor de Deus, né?
[06:21 - 06:21] Mude isso daqui.
[06:22 - 06:26] Arroba Revit MQ, que é o nome do meu serviço.
[06:26 - 06:28] Ele vai rodar internamente no Docker.
[06:28 - 06:30] Ele não vai lá para o HTTP.
[06:31 - 06:32] Ele não passa pelo endereço dele.
[06:32 - 06:33] Ele não passa pelo traffic.
[06:34 - 06:35] Ele roda internamente no Swarm.
[06:36 - 06:39] É Revit MQ na porta 5672.
[06:40 - 06:45] que é a porta padrão aqui do Revit, barra default, tá?
[06:45 - 06:46] Barra nome do virtual host.
[06:47 - 06:48] Só isso, pessoal.
[06:48 - 06:53] Vem aqui, põe como true e vem aqui e preenche com bastante atenção isso daqui.
[06:53 - 06:58] É só você abrir o seu stack, olhar o seu stack e reproduzir aqui, ó.
[06:59 - 07:04] O usuário, a senha, o nome do serviço, a porta e o nome do virtual host.
[07:04 - 07:05] Simples, pessoal.
[07:06 - 07:10] Aqui, pessoal, você pode vir aqui e configurar esse Revit Global Enable.
[07:11 - 07:15] Esse daqui, pessoal, eu recomendo também que fique como false.
[07:16 - 07:17] Por quê?
[07:17 - 07:22] Porque esse daqui, qualquer evento de qualquer instância, ele vai tacar o terror no seu Revit.
[07:22 - 07:26] Então, você vai receber muita coisa desnecessária.
[07:26 - 07:31] O Revit, pessoal, a gente também vai no Manager e gerenciar ele lá pelo Manager.
[07:31 - 07:35] O evento específico que você quer, da instância que você quer.
[07:35 - 07:38] Aqui, são só as configurações globais dele.
[07:38 - 07:40] Então, eu recomendo demais, pessoal.
[07:40 - 07:44] Deixe desabilitado esse Global e habilita somente o serviço.
[07:44 - 07:49] Então, aqui eu estou habilitando o Revit e aqui eu estou desabilitando o Global, tá?
[07:50 - 07:53] Eu vou no painel e, por instância, eu vou habilitar o Revit para mim.
[07:54 - 07:56] E aqui, pessoal, você pode vir aqui e mudar o nome da Exchange.
[07:57 - 08:01] Eu recomendo que você crie esse nome de Exchange aqui mesmo, tá?
[08:01 - 08:04] Luiz, eu tenho cinco Evolutions diferentes.
[08:05 - 08:08] Então, eu recomendo que você case o nome do seu serviço.
[08:09 - 08:11] O meu serviço aqui é Evolution V2.
[08:12 - 08:18] Então, o nome da minha Exchange, ela vai ser também Evolution V2 aqui, ó.
[08:18 - 08:20] Igual eu usei aqui em cima para o banco de dados, né?
[08:20 - 08:25] O banco de dados também é o Evolution V2, o mesmo nome que eu coloquei para o serviço.
[08:25 - 08:27] Só para padronizar.
[08:27 - 08:29] Então, você vai ter lá o Evolution 3.
[08:30 - 08:34] Aí, o nome do serviço é Evolution 3, o cliente do banco de dados é Evolution 3.
[08:34 - 08:37] E aqui no seu Revit também vai ser o Exchange do Evolution 3, tá?
[08:38 - 08:41] Então, é só para mostrar para vocês que vocês podem organizar isso daí.
[08:42 - 08:45] Luiz, dentro do meu Revit eu tenho o Virtual Hosts.
[08:45 - 08:47] Na Promoveb tem o curso de Revit para vocês entenderem isso daí, tá?
[08:48 - 08:52] Então, você pode ter vários Virtual Hosts dentro do seu Revit.
[08:52 - 08:56] É só você vir aqui e trocar o default pelo nome que você criou do seu Virtual Host.
[08:56 - 09:05] Então, no mesmo Revit você vai poder trocando de Virtual Hosts e olhando que cada Virtual Host vai ter lá as suas filas, os seus exchanges aqui de Evolutions específicas, tá?
[09:06 - 09:09] Então, pessoal, o Davidson está de parabéns.
[09:09 - 09:17] Ele deixou flexível num ponto que quem vai usar o mínimo possível é só vir aqui para o True, trocar o usuário e a senha.
[09:18 - 09:22] Isso aqui com certeza é o padrão do sistema, a porta é padrão do sistema, o default é padrão do sistema.
[09:23 - 09:25] Você só tem que literalmente vir aqui e mudar o usuário e senha.
[09:25 - 09:37] Para quem é mais avançado, para quem quer aprofundar mais ou para quem já mexe há bastante tempo com isso, ele deu as outras opções aqui que é para vocês ficarem felizes demais mesmo e mandar um panetone para ele no final do ano, tá, gente?
[09:37 - 09:41] Então, muito, muito legal isso daqui e que fique claro para vocês.
[09:42 - 09:46] Se você vai usar o WebHook, se você vai usar o Revit, habilita.
[09:46 - 09:50] Se você não vai usar, não habilita porque não tem motivo.
[09:50 - 09:59] Lembrando, pessoal, se você habilitar o Revit aqui e habilitar esse global aqui, ele vai encher a sua fila com tudo, de qualquer instância.
[09:59 - 10:01] Então, pessoal, para e pensa.
[10:01 - 10:04] Pensa com o cliente, desenhe o seu projeto.
[10:05 - 10:12] Fala assim, ó, Luiz, o meu setup aqui, cara, eu vou usar o DeFi, eu vou usar o Chatoot, eu vou usar o NHA no Typebot.
[10:13 - 10:17] Nunca vou pôr a mão aqui no Revit, não preciso do Revit, não preciso do Revit, não preciso do WebHook.
[10:17 - 10:27] Ótimo, pessoal, é só você vir aqui, ó, Revit enable como false, WebHook enable igual a false, tá tudo certo, tá bom?

---

## 📄 Transcrição Integral Contínua

Pessoal, também tem aqui a questão do feedback, né, vamos chamar de feedback, fallback, não sei, callback, cada um dá um nome pra essas coisas aí, né, que é o seguinte, tudo que acontece na Evolution, ela pode enviar pra você o que a gente chama de evento, então eu mandei uma mensagem, é um evento, então ela vai mandar pro meu rabbit que eu enviei aquela mensagem, eu recebi uma mensagem, ele manda também esse evento de recebimento de mensagem,
a pessoa abriu a mensagem, ele manda pra mim esse evento que a pessoa abriu a mensagem, ou seja, o tempo todo eu tô recebendo evento de Evolution, o modo padrão tradicional e que a gente pode configurar lá no manager também, né, é pra você poder habilitar o webhook, tá, então até tem aqui, ó, eu vou até misturar essas duas partes pra vocês pra explicar de uma maneira mais fácil, então eu vou ter aqui os webhooks, eu vou até remover esses webhooks aqui, porque eles não são tão utilizados assim,
até pra dar uma limpadinha no stack pra vocês, tá, então, beleza.
Então é o seguinte, vamos pegar aqui, ó, o rabbit é uma maneira que você tem de receber esses eventos usando uma fila, o webhook é uma maneira que você tem de receber esses eventos em tempo real,
então as mesmas informações que você pode receber por webhooks, são as mesmas informações que você pode receber por rabbit.
Aonde tá a diferença aí, pessoal? Tá na confiabilidade do meio.
O webhook, pessoal, é um sistema chamando um outro sistema uma vez só.
Meu irmão, tem uma carta aí, pum, putz, caiu aqui a carta, perdeu.
É mais ou menos isso, o webhook é isso.
É uma chance que você tem de acertar.
Segundo problema de webhook, eu preciso escalar ele,
porque pode ser que você tenha um cliente aí que tenha muitos eventos o tempo inteiro no WhatsApp dele.
Então é o tempo inteiro mandando webhook.
O seu sistema aqui, por exemplo, o NHN, ele tem que ter uma carga grande de ficar aguentando receber aquela quantidade de webhook.
Então você não só não tem tanta confiança no trânsito da informação, como também você tem que se preocupar em escalar ela.
Aí entra a fila.
A ideia da fila, o que que é?
Olha, tem um novo webhook, uma nova mensagem aqui.
Põe na fila.
Daqui a pouco eu vou lá e leio isso daí, a hora que eu quiser ou a hora que o sistema precisar.
Eu tenho aqui um workflow do NHN que fica pegando toda hora essas mensagens, processando 24 horas por dia.
Mas eu saio do tempo real.
Então a informação chega, cai na fila e beleza.
Beleza.
Em algum momento eu vou buscar essa informação e processar ela.
Mas não precisa ser em tempo real.
Então pessoal, o webhook, com o passar do tempo,
a gente pode brincar que ele virou um problema.
Então geralmente, pessoal, você vai vir aqui e você não vai querer usar o webhook global.
Até porque, pessoal, esse webhook global aqui, ele tem mais um agravante.
Ele funciona para todas as instâncias.
Então, toda e qualquer instância.
Vamos pegar um cenário comum aí, que você tem uma Evolution só e cinco instâncias nela.
Esse endereço aqui, olha, ele vai receber o tempo inteiro informações de todas as cinco instâncias.
Então o que o Davidson fez em algum momento na Evolution 1 ainda?
Ele falou assim, olha, beleza.
Então, além de poder ter o webhook global, que é menos utilizado,
eu vou poder ter o webhook por instância.
A gente vai ver isso aí mais para frente no curso.
Então, eu recomendo, pessoal, até para você que faz um uso mais básico,
talvez quem desenvolve algum sistema,
talvez quem faz um uso muito avançado precise disso.
Mas, de novo, 99% das pessoas não precisam disso aqui.
Então, vamos deixar por padrão desabilitado.
Luiz, eu preciso de webhook para esse cliente aqui.
Então, vamos na instância dele lá no manager
e vamos configurar lá o webhook só para ele.
Os outros clientes seus aqui, olha, não estão mandando nada, tá, pessoal?
Então, com o passar do tempo, isso aqui ficou um recurso menos usado.
O webhook é usado.
Estou falando do global.
O global é menos usado.
O webhook de instância, beleza.
Você vai ter muito uso para ele.
E a mesma regra, pessoal, aqui para o Revit.
Então, de novo, você precisa processar isso.
Você precisa receber essas informações.
Você quer fazer algo com elas?
Então, vamos vir aqui e vamos habilitar o Revit.
Eu prefiro muito mais que vocês usem o Revit
do que vocês usem o webhook, tá?
Até para você que vai usar o NHN.
Você que vai usar o NHN, melhor ainda usar o Revit.
Deixa a Evolution alimentar a fila.
A gente vai criando workflows ali para poder consumir essa fila, tá?
E aqui, pessoal, é o seguinte.
Você vai ter que vir lá no seu Revit.
Então, eu tenho aqui um Revit rodando.
Eu vou vir aqui no meu Revit.
Lá no seu Revit, a gente viu no curso de Revit,
você passa usuário, senha e o virtual host.
De novo, pessoal, no meu caso aqui,
é só para fins didáticos, tá, gente?
O meu usuário é usuário, a minha senha, a senha, tá, gente?
Mas, pelo amor de Deus, não faz isso no de vocês aí, tá?
Está aqui só porque o professor precisa mostrar para vocês.
De novo, se eu colocar uma senha aqui,
vocês vão usar a senha que eu coloquei aqui.
Então, eu coloquei essa, porque eu tenho certeza que essa daqui,
vocês não vão deixar rodando.
Isso aqui não pode já passar, pessoal.
Eu vou testar depois, hein?
Eu vou abrir uns três Revit depois aí.
Quero ver quem colocou o usuário e senha lá para poder pegar, hein?
Então, pessoal, esse nome aqui, o do v-host,
o padrão do Revit, é uma barra, tá?
É o root ali, né?
Com o passar do tempo, quem aqui é aluno a mais tempo,
lá em 2022, eu optei por utilizar default como nome.
Esse nome, pessoal, não tem nenhuma ligação com o Revit.
É o nome que eu escolhi de nome padrão, né?
Até porque, na literatura, o pessoal acaba usando kiwi, né?
Usando como fila.
Mas eu não gosto de usar kiwi, eu prefiro usar o nome default, né?
Então, de novo, né?
Tem que ter o nome do v-host, tem que ter o usuário e tem que ter a senha.
Lembrando que o meu Revit está aqui, ó.
Revit MQ, tá?
Então, é o nome do meu serviço.
Eu vou vir aqui na minha variável de ambiente, ó.
Usuário 2.senha.
Então, no meu caso aqui dá certinho.
O nome de vocês, pelo amor de Deus, né?
Mude isso daqui.
Arroba Revit MQ, que é o nome do meu serviço.
Ele vai rodar internamente no Docker.
Ele não vai lá para o HTTP.
Ele não passa pelo endereço dele.
Ele não passa pelo traffic.
Ele roda internamente no Swarm.
É Revit MQ na porta 5672.
que é a porta padrão aqui do Revit, barra default, tá?
Barra nome do virtual host.
Só isso, pessoal.
Vem aqui, põe como true e vem aqui e preenche com bastante atenção isso daqui.
É só você abrir o seu stack, olhar o seu stack e reproduzir aqui, ó.
O usuário, a senha, o nome do serviço, a porta e o nome do virtual host.
Simples, pessoal.
Aqui, pessoal, você pode vir aqui e configurar esse Revit Global Enable.
Esse daqui, pessoal, eu recomendo também que fique como false.
Por quê?
Porque esse daqui, qualquer evento de qualquer instância, ele vai tacar o terror no seu Revit.
Então, você vai receber muita coisa desnecessária.
O Revit, pessoal, a gente também vai no Manager e gerenciar ele lá pelo Manager.
O evento específico que você quer, da instância que você quer.
Aqui, são só as configurações globais dele.
Então, eu recomendo demais, pessoal.
Deixe desabilitado esse Global e habilita somente o serviço.
Então, aqui eu estou habilitando o Revit e aqui eu estou desabilitando o Global, tá?
Eu vou no painel e, por instância, eu vou habilitar o Revit para mim.
E aqui, pessoal, você pode vir aqui e mudar o nome da Exchange.
Eu recomendo que você crie esse nome de Exchange aqui mesmo, tá?
Luiz, eu tenho cinco Evolutions diferentes.
Então, eu recomendo que você case o nome do seu serviço.
O meu serviço aqui é Evolution V2.
Então, o nome da minha Exchange, ela vai ser também Evolution V2 aqui, ó.
Igual eu usei aqui em cima para o banco de dados, né?
O banco de dados também é o Evolution V2, o mesmo nome que eu coloquei para o serviço.
Só para padronizar.
Então, você vai ter lá o Evolution 3.
Aí, o nome do serviço é Evolution 3, o cliente do banco de dados é Evolution 3.
E aqui no seu Revit também vai ser o Exchange do Evolution 3, tá?
Então, é só para mostrar para vocês que vocês podem organizar isso daí.
Luiz, dentro do meu Revit eu tenho o Virtual Hosts.
Na Promoveb tem o curso de Revit para vocês entenderem isso daí, tá?
Então, você pode ter vários Virtual Hosts dentro do seu Revit.
É só você vir aqui e trocar o default pelo nome que você criou do seu Virtual Host.
Então, no mesmo Revit você vai poder trocando de Virtual Hosts e olhando que cada Virtual Host vai ter lá as suas filas, os seus exchanges aqui de Evolutions específicas, tá?
Então, pessoal, o Davidson está de parabéns.
Ele deixou flexível num ponto que quem vai usar o mínimo possível é só vir aqui para o True, trocar o usuário e a senha.
Isso aqui com certeza é o padrão do sistema, a porta é padrão do sistema, o default é padrão do sistema.
Você só tem que literalmente vir aqui e mudar o usuário e senha.
Para quem é mais avançado, para quem quer aprofundar mais ou para quem já mexe há bastante tempo com isso, ele deu as outras opções aqui que é para vocês ficarem felizes demais mesmo e mandar um panetone para ele no final do ano, tá, gente?
Então, muito, muito legal isso daqui e que fique claro para vocês.
Se você vai usar o WebHook, se você vai usar o Revit, habilita.
Se você não vai usar, não habilita porque não tem motivo.
Lembrando, pessoal, se você habilitar o Revit aqui e habilitar esse global aqui, ele vai encher a sua fila com tudo, de qualquer instância.
Então, pessoal, para e pensa.
Pensa com o cliente, desenhe o seu projeto.
Fala assim, ó, Luiz, o meu setup aqui, cara, eu vou usar o DeFi, eu vou usar o Chatoot, eu vou usar o NHA no Typebot.
Nunca vou pôr a mão aqui no Revit, não preciso do Revit, não preciso do Revit, não preciso do WebHook.
Ótimo, pessoal, é só você vir aqui, ó, Revit enable como false, WebHook enable igual a false, tá tudo certo, tá bom?
