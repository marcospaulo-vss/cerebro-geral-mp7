---
tipo: transcricao-aula
curso: Formação - Promova Web
especialista: Luiz Eduardo Oliveira Fonseca (Promovaweb)
modulo: "03. Integração N8N"
submodulo: "10 Integração do Redis com N8N (Módulo Intermediário)"
tag: "#F258"
message_id: 260
tamanho_mb: 141.58
atualizado: 2026-10-19
---

# #F258 126. Publicando e Recuperando Mensagens em um Canal do Redis

- **Curso:** [[cursos/formacao-promova-web/CURSO|Formação - Promova Web (Luiz Eduardo Fonseca)]]
- **Módulo:** `03. Integração N8N` | **Submódulo:** `10 Integração do Redis com N8N (Módulo Intermediário)`
- **Tamanho do Arquivo Original:** `141.58 MB`
- **Cérebro de Referência:** [[cerebros_referencias/Luiz_Eduardo_Promovaweb/PERFIL_E_FRAMEWORKS|Dossiê Promovaweb]]
- **Voltar ao Índice:** [[cursos/formacao-promova-web/00_INDICE_FORMACAO_PROMOVA_WEB|Índice de Aulas]]

---

## ⏱️ Transcrição Detalhada com Carimbos de Tempo

[00:00 - 00:08] Então eu tenho aqui um Workflow para você poder baixar aqui dessa aula, é só você importar aí na sua instalação para poder acompanhar a aula, tá bom?
[00:08 - 00:29] Então vamos lá, é só você importar aqui esse Workflow, enviando mensagens com o Redis, e em paralelo eu vou pedir para vocês também importarem num outro Workflow, esse outro cara aqui que é o cara que vai ficar ouvindo.
[00:30 - 00:36] Como eles acontecem em tempo real, então eu preciso ter os dois para que vocês vejam o funcionamento.
[00:36 - 00:51] Aqui pessoal, não tem fila, não tem espera, não tem pilha, nada disso, esse cara aqui, ele vai publicar uma mensagem, no mesmo exato momento, esse cara aqui de um outro Workflow vai receber a mensagem.
[00:52 - 01:00] Você pode ter quantos Workflows você quiser, aguardando a mesma mensagem, mas entendam que todos eles vão rodar ao mesmo tempo, tá?
[01:00 - 01:13] Então quando eu publicar esse cara aqui, esse cara aqui roda na hora, ele não salva em nenhum lugar, ele não fica num cache, ele não fica num banco de dados, ele não fica numa fila, ele é um sistema de stream, ele roda na hora, tá?
[01:13 - 01:17] Então é interessante você notar que tem esse modo de funcionar.
[01:17 - 01:37] É bom fazer um disclaimer aqui, né, que como eu não estou usando uma fila, não estou usando o Habit, estou usando um PubSub, se eu tiver 10 mensagens sendo publicadas ao mesmo tempo, e eu tenho 5 Workflows ouvindo essas mensagens, eu vou ter no mesmo segundo ali, 50 Workflows rodando.
[01:37 - 01:47] Então é interessante você adotar esse mandatologia aqui, tem casos de usos fantásticos para você utilizar, mas pensa bem como você vai utilizar esse daqui, tá?
[01:47 - 01:56] Tem sim muita aplicabilidade, é um pouco diferente da fila, ela vai trabalhar mais rápido da fila, porém ela vai trabalhar, usar muito mais recursos da sua máquina, tá bom?
[01:57 - 02:05] Então aqui pessoal, olha só que legal, eu vou ter aqui, ó, uma ação, aqui na, uma operação no Redis, que é o Publish.
[02:05 - 02:09] Esse Publish, olha lá, ele vai publicar uma mensagem no Redis Channel.
[02:10 - 02:14] Que mensagem é essa? Eu vou publicar um JSON do Customer aqui, ó, certo?
[02:14 - 02:20] Então ele vai pegar o, eu vou dar um JSON Signify em todo esse JSON aqui, num canal chamado PubSub.
[02:21 - 02:23] Você pode nomear o canal como você quiser.
[02:24 - 02:33] Esse cara aqui, ó, que é o Redis Trigger, ele tá aqui, ó, ele é um, ele é um Trigger, né, ele fica na, na lista de gatilhos ali do, do Redis.
[02:33 - 02:42] Ele tá ouvindo esse canal PubSub, né, então assim que a mensagem for publicada, automaticamente ela vai chegar aqui.
[02:42 - 02:48] Então é uma maneira que você tem de utilizar o conceito aí de múltiplos Workflows em paralelo.
[02:48 - 02:56] É importante também falar, pessoal, que o NTN tem lá o Execute Workflow, só que o Execute Workflow, ele é síncrono.
[02:56 - 03:06] Então imagina que você tem o seu Workflow funcionando, você chama o Execute Workflow, o NTN vai aguardar ele terminar pra continuar o seu Workflow principal aqui.
[03:06 - 03:08] Nesse caso do PubSub não.
[03:08 - 03:11] Chegou nesse cara, ele publicou a mensagem, ele continua.
[03:12 - 03:16] Os outros caras vão ser instanciados ao mesmo, vão ser instanciados em paralelo.
[03:16 - 03:23] Então você vai ter ali um sistema de threads, vamos dizer assim, né, você tá estartando várias threads pra poder rodar alguma coisa.
[03:23 - 03:32] Então vai ter sim muita aplicabilidade nisso nos seus Workflows aí, pra quem trabalha com muitas informações, notificações em tempo real, etc, né, sem utilizar a fila.
[03:32 - 03:36] Você não quer utilizar a fila, né, mas entenda que ele é assíncrono.
[03:37 - 03:40] Assim que você publicar a mensagem, o seu Workflow continua.
[03:40 - 03:42] Os outros que vão ser instanciados, né.
[03:43 - 03:48] Então é bom ter isso em mente também quando você for desenhar aqui um Workflow que utiliza aqui o PubSub.
[03:49 - 03:59] Então eu vou fazer o que, ó, eu vou utilizar dois options que tem aqui no NTN, que é o pegar o conteúdo da mensagem e já transformar ela em JSON.
[04:00 - 04:05] E eu não quero trabalhar com os cabeçalhos da mensagem, eu só quero trabalhar com a mensagem em si, né.
[04:05 - 04:06] Então eu vou fazer o que?
[04:06 - 04:13] Eu vou vir aqui, ó, eu vou chamar ele de recebe mensagem e eu vou ativar ele.
[04:14 - 04:16] Você vai ativar aqui o Workflow.
[04:16 - 04:20] Então agora, pessoal, ele criou um listener lá no Redis.
[04:21 - 04:26] Tá, então ele foi no servidorzinho do Redis, tá, está lá no seu servidor aí e criou lá um listener.
[04:26 - 04:32] E olha, assim que chegar uma mensagem no canal PubSub aí, você me aciona, tá.
[04:32 - 04:34] Vou pôr aqui no executivo pra você ver.
[04:34 - 04:41] A hora que eu apertar o Play aqui e ele publicar a mensagem, automaticamente o outro já vai funcionar.
[04:42 - 04:46] Então vamos publicar pra vocês verem aqui, ó, automaticamente já chega aqui a mensagem, ó.
[04:47 - 04:53] Eu vou até dividir a tela pra ficar um pouco mais fácil pra vocês verem como é que ele funciona em tempo real, tá.
[04:53 - 04:54] Ele não é uma fila.
[04:55 - 04:59] A fila, você tem ali a questão do primeiro que entra, o primeiro que sai, tudo isso aí.
[04:59 - 05:03] Aqui não, aqui eu tô trabalhando com notificações, com mensageria em tempo real.
[05:03 - 05:05] Rodou o Node e chegou no outro, tá.
[05:05 - 05:10] Então, pessoal, isso aqui dá uma flexibilidade muito grande pra você poder rodar os seus workflows aí,
[05:10 - 05:19] pra você poder rodar o modo como você modela mesmo e organiza os seus workflows pra trabalhar com suas informações aí.
[05:19 - 05:25] Ah, Luiz, ao invés de eu ter um workflow gigantão, eu vou usar aqui então o PubSub e eu vou quebrar meu workflow em partes.
[05:25 - 05:26] Ótimo.
[05:26 - 05:30] Lembrando que o Execute Workflow, ele vai aguardar, ele vai ter que esperar.
[05:30 - 05:34] Então, se for uma operação demorada, nossa, até rodar tudo demora uma vida.
[05:34 - 05:39] Dependendo do que você tá fazendo ali, você pode trabalhar em paralelo, você pode trabalhar ele assíncrono, né.
[05:39 - 05:46] Então, assim, você roda a mensagem, você tem ali três workflows que vão enviar uma mensagem pro WhatsApp,
[05:46 - 05:50] vai jogar o cara no Mount, vai jogar o cara no HubSpot, isso aí é o mesmo tempo, tá.
[05:50 - 05:57] Sempre tem que aguardar jogar o cara no Mount, aguardar jogar o cara no HubSpot, aguardar enviar mensagem no WhatsApp.
[05:57 - 06:04] Então, pensa bem, como que você pode aplicar esse modelo nos seus workflows, é super útil na programação.
[06:04 - 06:10] A gente usa demais isso daqui, a gente usa até com o WebSocket, tem várias tecnologias que funcionam, né,
[06:10 - 06:15] que funcionam dessa maneira aqui, pra que você possa ter essa assincronidade das informações,
[06:16 - 06:19] e é um recurso muito legal pra você poder adotar aí no seu NTN.
[06:19 - 06:20] Um abraço, pessoal!

---

## 📄 Transcrição Integral Contínua

Então eu tenho aqui um Workflow para você poder baixar aqui dessa aula, é só você importar aí na sua instalação para poder acompanhar a aula, tá bom?
Então vamos lá, é só você importar aqui esse Workflow, enviando mensagens com o Redis, e em paralelo eu vou pedir para vocês também importarem num outro Workflow, esse outro cara aqui que é o cara que vai ficar ouvindo.
Como eles acontecem em tempo real, então eu preciso ter os dois para que vocês vejam o funcionamento.
Aqui pessoal, não tem fila, não tem espera, não tem pilha, nada disso, esse cara aqui, ele vai publicar uma mensagem, no mesmo exato momento, esse cara aqui de um outro Workflow vai receber a mensagem.
Você pode ter quantos Workflows você quiser, aguardando a mesma mensagem, mas entendam que todos eles vão rodar ao mesmo tempo, tá?
Então quando eu publicar esse cara aqui, esse cara aqui roda na hora, ele não salva em nenhum lugar, ele não fica num cache, ele não fica num banco de dados, ele não fica numa fila, ele é um sistema de stream, ele roda na hora, tá?
Então é interessante você notar que tem esse modo de funcionar.
É bom fazer um disclaimer aqui, né, que como eu não estou usando uma fila, não estou usando o Habit, estou usando um PubSub, se eu tiver 10 mensagens sendo publicadas ao mesmo tempo, e eu tenho 5 Workflows ouvindo essas mensagens, eu vou ter no mesmo segundo ali, 50 Workflows rodando.
Então é interessante você adotar esse mandatologia aqui, tem casos de usos fantásticos para você utilizar, mas pensa bem como você vai utilizar esse daqui, tá?
Tem sim muita aplicabilidade, é um pouco diferente da fila, ela vai trabalhar mais rápido da fila, porém ela vai trabalhar, usar muito mais recursos da sua máquina, tá bom?
Então aqui pessoal, olha só que legal, eu vou ter aqui, ó, uma ação, aqui na, uma operação no Redis, que é o Publish.
Esse Publish, olha lá, ele vai publicar uma mensagem no Redis Channel.
Que mensagem é essa? Eu vou publicar um JSON do Customer aqui, ó, certo?
Então ele vai pegar o, eu vou dar um JSON Signify em todo esse JSON aqui, num canal chamado PubSub.
Você pode nomear o canal como você quiser.
Esse cara aqui, ó, que é o Redis Trigger, ele tá aqui, ó, ele é um, ele é um Trigger, né, ele fica na, na lista de gatilhos ali do, do Redis.
Ele tá ouvindo esse canal PubSub, né, então assim que a mensagem for publicada, automaticamente ela vai chegar aqui.
Então é uma maneira que você tem de utilizar o conceito aí de múltiplos Workflows em paralelo.
É importante também falar, pessoal, que o NTN tem lá o Execute Workflow, só que o Execute Workflow, ele é síncrono.
Então imagina que você tem o seu Workflow funcionando, você chama o Execute Workflow, o NTN vai aguardar ele terminar pra continuar o seu Workflow principal aqui.
Nesse caso do PubSub não.
Chegou nesse cara, ele publicou a mensagem, ele continua.
Os outros caras vão ser instanciados ao mesmo, vão ser instanciados em paralelo.
Então você vai ter ali um sistema de threads, vamos dizer assim, né, você tá estartando várias threads pra poder rodar alguma coisa.
Então vai ter sim muita aplicabilidade nisso nos seus Workflows aí, pra quem trabalha com muitas informações, notificações em tempo real, etc, né, sem utilizar a fila.
Você não quer utilizar a fila, né, mas entenda que ele é assíncrono.
Assim que você publicar a mensagem, o seu Workflow continua.
Os outros que vão ser instanciados, né.
Então é bom ter isso em mente também quando você for desenhar aqui um Workflow que utiliza aqui o PubSub.
Então eu vou fazer o que, ó, eu vou utilizar dois options que tem aqui no NTN, que é o pegar o conteúdo da mensagem e já transformar ela em JSON.
E eu não quero trabalhar com os cabeçalhos da mensagem, eu só quero trabalhar com a mensagem em si, né.
Então eu vou fazer o que?
Eu vou vir aqui, ó, eu vou chamar ele de recebe mensagem e eu vou ativar ele.
Você vai ativar aqui o Workflow.
Então agora, pessoal, ele criou um listener lá no Redis.
Tá, então ele foi no servidorzinho do Redis, tá, está lá no seu servidor aí e criou lá um listener.
E olha, assim que chegar uma mensagem no canal PubSub aí, você me aciona, tá.
Vou pôr aqui no executivo pra você ver.
A hora que eu apertar o Play aqui e ele publicar a mensagem, automaticamente o outro já vai funcionar.
Então vamos publicar pra vocês verem aqui, ó, automaticamente já chega aqui a mensagem, ó.
Eu vou até dividir a tela pra ficar um pouco mais fácil pra vocês verem como é que ele funciona em tempo real, tá.
Ele não é uma fila.
A fila, você tem ali a questão do primeiro que entra, o primeiro que sai, tudo isso aí.
Aqui não, aqui eu tô trabalhando com notificações, com mensageria em tempo real.
Rodou o Node e chegou no outro, tá.
Então, pessoal, isso aqui dá uma flexibilidade muito grande pra você poder rodar os seus workflows aí,
pra você poder rodar o modo como você modela mesmo e organiza os seus workflows pra trabalhar com suas informações aí.
Ah, Luiz, ao invés de eu ter um workflow gigantão, eu vou usar aqui então o PubSub e eu vou quebrar meu workflow em partes.
Ótimo.
Lembrando que o Execute Workflow, ele vai aguardar, ele vai ter que esperar.
Então, se for uma operação demorada, nossa, até rodar tudo demora uma vida.
Dependendo do que você tá fazendo ali, você pode trabalhar em paralelo, você pode trabalhar ele assíncrono, né.
Então, assim, você roda a mensagem, você tem ali três workflows que vão enviar uma mensagem pro WhatsApp,
vai jogar o cara no Mount, vai jogar o cara no HubSpot, isso aí é o mesmo tempo, tá.
Sempre tem que aguardar jogar o cara no Mount, aguardar jogar o cara no HubSpot, aguardar enviar mensagem no WhatsApp.
Então, pensa bem, como que você pode aplicar esse modelo nos seus workflows, é super útil na programação.
A gente usa demais isso daqui, a gente usa até com o WebSocket, tem várias tecnologias que funcionam, né,
que funcionam dessa maneira aqui, pra que você possa ter essa assincronidade das informações,
e é um recurso muito legal pra você poder adotar aí no seu NTN.
Um abraço, pessoal!
