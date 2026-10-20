---
tipo: transcricao-aula
curso: Formação - Promova Web
especialista: Luiz Eduardo Oliveira Fonseca (Promovaweb)
modulo: "03. Integração N8N"
submodulo: ""
tag: "#F370"
message_id: 372
tamanho_mb: 26.73
atualizado: 2026-10-19
---

# #F370 05. Conhecendo o Editor do N8N

- **Curso:** [[cursos/formacao-promova-web/CURSO|Formação - Promova Web (Luiz Eduardo Fonseca)]]
- **Módulo:** `03. Integração N8N`
- **Tamanho do Arquivo Original:** `26.73 MB`
- **Cérebro de Referência:** [[cerebros_referencias/Luiz_Eduardo_Promovaweb/PERFIL_E_FRAMEWORKS|Dossiê Promovaweb]]
- **Voltar ao Índice:** [[cursos/formacao-promova-web/00_INDICE_FORMACAO_PROMOVA_WEB|Índice de Aulas]]

---

## ⏱️ Transcrição Detalhada com Carimbos de Tempo

[00:00 - 00:14] E aqui pessoal, vou abrir, vou criar um novo Workflow, então vou clicar aqui em adicionar o Workflow, vocês vão cair aqui no palco dele, tá?
[00:14 - 00:21] Aqui é onde vocês vão montar todo o seu fluxo de trabalho, é aqui que vocês vão desenvolver os seus Workflows.
[00:22 - 00:29] Workflow é o nome que ele dá para o fluxo de trabalho, que é essa conexão, essas etapas que a informação passa,
[00:29 - 00:31] de uma origem até um destino, tá bom?
[00:32 - 00:40] Então aqui pessoal, no N8N, assim que você cria um Workflow, ele vem aqui com esse cara, adicionar a primeira etapa.
[00:40 - 00:50] E aqui é importante vocês entenderem o seguinte, o N8N, ele tem dois tipos de Node, Node é o componente visual aqui da tela.
[00:50 - 00:53] Dois tipos, o Trigger e o Regular.
[00:54 - 00:57] O Trigger pessoal, a gente vai ter um curso aqui só sobre Triggers, tá?
[00:57 - 01:02] Mas o Trigger é o Node que vai começar o Workflow.
[01:02 - 01:06] É através do Trigger que esse Workflow vai ser iniciado.
[01:06 - 01:10] Então pode ser um sistema se comunicando com você através de um Webhook,
[01:10 - 01:16] pode ser um horário específico, tem uma série de ações que podem gerar esse gatilho,
[01:16 - 01:20] que vai falar assim, opa, agora é hora de rodar esse Workflow, tá?
[01:20 - 01:24] Então vocês vão ter que sempre trabalhar com isso daqui.
[01:25 - 01:29] E no N8N, pessoal, na versão 1, eles fizeram essa atualização que ficou maravilhosa aqui na interface,
[01:29 - 01:35] quando você clica nele, ele já faz para você a pergunta, é um evento de um aplicativo?
[01:36 - 01:40] Então ele vai mostrar aqui todos os gatilhos de todas as integrações que ele tem.
[01:40 - 01:41] Isso aqui é maravilhoso, pessoal.
[01:42 - 01:45] É numa data específica, é um agendamento?
[01:46 - 01:48] Então ele vai, por exemplo, carregar aqui um componente,
[01:49 - 01:50] a gente vai ter aula sobre ele mais para frente,
[01:51 - 01:55] que vai, numa hora do dia, iniciar esse Workflow para você automaticamente.
[01:55 - 01:59] É um Webhook, ou seja, é um outro sistema te enviando uma mensagem,
[02:00 - 02:01] e assim que ele te enviesse a mensagem,
[02:02 - 02:05] o N8N pega essa mensagem e continua o Workflow.
[02:05 - 02:08] Esse recurso do formulário, pessoal, ele é muito beta ainda,
[02:08 - 02:10] eu não vou abordar ele no curso nesse momento,
[02:11 - 02:13] assim que eles terminarem esse recurso,
[02:13 - 02:15] ficar bem invalidadinho assim, eu vou utilizar.
[02:16 - 02:19] Mas é um formulário que roda dentro do N8N,
[02:19 - 02:21] para que você possa, você mesmo,
[02:21 - 02:23] passar alguns parâmetros ali para o Workflow, tá?
[02:24 - 02:27] Ou manualmente, quando eu apertar esse botão aqui embaixo,
[02:27 - 02:28] testar o Workflow.
[02:29 - 02:30] Pessoal, na maioria das vezes,
[02:31 - 02:32] a gente vai utilizar esse componente aqui,
[02:33 - 02:35] para poder iniciar o nosso Workflow, tá?
[02:36 - 02:39] Também tem um Workflow,
[02:39 - 02:41] pode chamar outro Workflow,
[02:41 - 02:45] para que você possa modularizar o seu N8N, tá?
[02:45 - 02:46] Então, também interessante.
[02:47 - 02:48] E aqui tem, pessoal, outras maneiras,
[02:49 - 02:50] que são menos utilizadas, né?
[02:51 - 02:53] Por exemplo, o Chat Trigger,
[02:53 - 02:55] ele ainda não está na gravação desse recurso aqui, pessoal,
[02:55 - 02:57] ele não está disponível oficialmente ainda,
[02:57 - 03:00] mas já é um recurso que está disponível no N8N,
[03:00 - 03:01] mas não está oficialmente.
[03:02 - 03:04] Que é para você poder usar o LangChain aqui dentro, tá?
[03:05 - 03:06] Então, ele também pode monitorar um e-mail
[03:06 - 03:07] através de map.
[03:07 - 03:09] Assim que chegar um e-mail novo para você,
[03:09 - 03:11] numa conta de e-mail e map sua,
[03:11 - 03:12] ele inicia o Workflow.
[03:13 - 03:13] Erro Trigger, né?
[03:13 - 03:15] Você pode configurar um Workflow
[03:15 - 03:18] para ser um sistema de erro de um outro Workflow
[03:18 - 03:21] quando um arquivo for modificado.
[03:21 - 03:25] Então, assim, tem uma série de ações aqui
[03:25 - 03:27] que você vai poder utilizar, tá, gente?
[03:28 - 03:31] Então, no geral, na maioria dos casos,
[03:31 - 03:33] na esmagadora maioria dos casos,
[03:33 - 03:35] você vai utilizar onAppEvent,
[03:36 - 03:38] onSchedule e onWebHoccal.
[03:38 - 03:39] Esses três aqui
[03:39 - 03:40] é o que a gente vai usar aqui
[03:40 - 03:43] ao longo de praticamente todo o curso, tá?
[03:43 - 03:43] Esse daqui.
[03:44 - 03:44] Os outros, pessoal,
[03:44 - 03:47] são situações muito específicas,
[03:47 - 03:49] mas é legal ver que o N8N também está aberto
[03:49 - 03:52] a essas situações bem específicas.
[03:53 - 03:54] Uma vez que eu adicionei um Trigger na tela,
[03:55 - 03:57] se você clicar de novo no mais agora aqui,
[03:57 - 03:59] ele não mostra mais Trigger para você,
[03:59 - 04:01] vai mostrar os Nodes regulares.
[04:02 - 04:03] Então, Triggers,
[04:03 - 04:05] eles iniciam o Workflow,
[04:05 - 04:06] os Nodes regulares
[04:06 - 04:09] continuam a execução do Workflow.
[04:09 - 04:10] e você pode adicionar
[04:10 - 04:12] quantos Nodes regulares
[04:12 - 04:14] você quiser aqui, tá, gente?
[04:14 - 04:17] Então, tem umas centenas aqui
[04:17 - 04:18] de centenas e centenas
[04:18 - 04:19] de componentes, tá?
[04:20 - 04:20] A gente vai ver aqui
[04:20 - 04:22] muitos deles aqui no curso ainda, tá?
[04:22 - 04:24] Nesse curso, no próximo também.
[04:24 - 04:26] Tá, mas é interessante entender só que
[04:26 - 04:28] você vai ter que ter um gatilho.
[04:28 - 04:31] Esse gatilho vai iniciar o seu Workflow
[04:31 - 04:33] e uma vez que iniciou o seu Workflow,
[04:33 - 04:35] você vai criar outros Nodes,
[04:35 - 04:36] você vai utilizar outros Nodes aqui
[04:36 - 04:37] para que ele possa continuar
[04:37 - 04:39] com a execução.
[04:39 - 04:40] Obrigado.

---

## 📄 Transcrição Integral Contínua

E aqui pessoal, vou abrir, vou criar um novo Workflow, então vou clicar aqui em adicionar o Workflow, vocês vão cair aqui no palco dele, tá?
Aqui é onde vocês vão montar todo o seu fluxo de trabalho, é aqui que vocês vão desenvolver os seus Workflows.
Workflow é o nome que ele dá para o fluxo de trabalho, que é essa conexão, essas etapas que a informação passa,
de uma origem até um destino, tá bom?
Então aqui pessoal, no N8N, assim que você cria um Workflow, ele vem aqui com esse cara, adicionar a primeira etapa.
E aqui é importante vocês entenderem o seguinte, o N8N, ele tem dois tipos de Node, Node é o componente visual aqui da tela.
Dois tipos, o Trigger e o Regular.
O Trigger pessoal, a gente vai ter um curso aqui só sobre Triggers, tá?
Mas o Trigger é o Node que vai começar o Workflow.
É através do Trigger que esse Workflow vai ser iniciado.
Então pode ser um sistema se comunicando com você através de um Webhook,
pode ser um horário específico, tem uma série de ações que podem gerar esse gatilho,
que vai falar assim, opa, agora é hora de rodar esse Workflow, tá?
Então vocês vão ter que sempre trabalhar com isso daqui.
E no N8N, pessoal, na versão 1, eles fizeram essa atualização que ficou maravilhosa aqui na interface,
quando você clica nele, ele já faz para você a pergunta, é um evento de um aplicativo?
Então ele vai mostrar aqui todos os gatilhos de todas as integrações que ele tem.
Isso aqui é maravilhoso, pessoal.
É numa data específica, é um agendamento?
Então ele vai, por exemplo, carregar aqui um componente,
a gente vai ter aula sobre ele mais para frente,
que vai, numa hora do dia, iniciar esse Workflow para você automaticamente.
É um Webhook, ou seja, é um outro sistema te enviando uma mensagem,
e assim que ele te enviesse a mensagem,
o N8N pega essa mensagem e continua o Workflow.
Esse recurso do formulário, pessoal, ele é muito beta ainda,
eu não vou abordar ele no curso nesse momento,
assim que eles terminarem esse recurso,
ficar bem invalidadinho assim, eu vou utilizar.
Mas é um formulário que roda dentro do N8N,
para que você possa, você mesmo,
passar alguns parâmetros ali para o Workflow, tá?
Ou manualmente, quando eu apertar esse botão aqui embaixo,
testar o Workflow.
Pessoal, na maioria das vezes,
a gente vai utilizar esse componente aqui,
para poder iniciar o nosso Workflow, tá?
Também tem um Workflow,
pode chamar outro Workflow,
para que você possa modularizar o seu N8N, tá?
Então, também interessante.
E aqui tem, pessoal, outras maneiras,
que são menos utilizadas, né?
Por exemplo, o Chat Trigger,
ele ainda não está na gravação desse recurso aqui, pessoal,
ele não está disponível oficialmente ainda,
mas já é um recurso que está disponível no N8N,
mas não está oficialmente.
Que é para você poder usar o LangChain aqui dentro, tá?
Então, ele também pode monitorar um e-mail
através de map.
Assim que chegar um e-mail novo para você,
numa conta de e-mail e map sua,
ele inicia o Workflow.
Erro Trigger, né?
Você pode configurar um Workflow
para ser um sistema de erro de um outro Workflow
quando um arquivo for modificado.
Então, assim, tem uma série de ações aqui
que você vai poder utilizar, tá, gente?
Então, no geral, na maioria dos casos,
na esmagadora maioria dos casos,
você vai utilizar onAppEvent,
onSchedule e onWebHoccal.
Esses três aqui
é o que a gente vai usar aqui
ao longo de praticamente todo o curso, tá?
Esse daqui.
Os outros, pessoal,
são situações muito específicas,
mas é legal ver que o N8N também está aberto
a essas situações bem específicas.
Uma vez que eu adicionei um Trigger na tela,
se você clicar de novo no mais agora aqui,
ele não mostra mais Trigger para você,
vai mostrar os Nodes regulares.
Então, Triggers,
eles iniciam o Workflow,
os Nodes regulares
continuam a execução do Workflow.
e você pode adicionar
quantos Nodes regulares
você quiser aqui, tá, gente?
Então, tem umas centenas aqui
de centenas e centenas
de componentes, tá?
A gente vai ver aqui
muitos deles aqui no curso ainda, tá?
Nesse curso, no próximo também.
Tá, mas é interessante entender só que
você vai ter que ter um gatilho.
Esse gatilho vai iniciar o seu Workflow
e uma vez que iniciou o seu Workflow,
você vai criar outros Nodes,
você vai utilizar outros Nodes aqui
para que ele possa continuar
com a execução.
Obrigado.
