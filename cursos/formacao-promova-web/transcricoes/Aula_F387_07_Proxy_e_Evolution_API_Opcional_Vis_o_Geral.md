---
tipo: transcricao-aula
curso: Formação - Promova Web
especialista: Luiz Eduardo Oliveira Fonseca (Promovaweb)
modulo: "04. Automação WhatsApp"
submodulo: ""
tag: "#F387"
message_id: 389
tamanho_mb: 48.74
atualizado: 2026-10-19
---

# #F387 07. Proxy e Evolution API (Opcional) - Visão Geral do Proxy para Evolution

- **Curso:** [[cursos/formacao-promova-web/CURSO|Formação - Promova Web (Luiz Eduardo Fonseca)]]
- **Módulo:** `04. Automação WhatsApp`
- **Tamanho do Arquivo Original:** `48.74 MB`
- **Cérebro de Referência:** [[cerebros_referencias/Luiz_Eduardo_Promovaweb/PERFIL_E_FRAMEWORKS|Dossiê Promovaweb]]
- **Voltar ao Índice:** [[cursos/formacao-promova-web/00_INDICE_FORMACAO_PROMOVA_WEB|Índice de Aulas]]

---

## ⏱️ Transcrição Detalhada com Carimbos de Tempo

[00:00 - 00:18] Pessoal, aqui eu quero falar com vocês sobre o proxy. Então vocês viram ali na Evolution que quando você vai configurar a sua instância, aqui em configurações, a gente tem aqui o comportamento, que aqui vamos colocar que isso daqui é obrigatório de fazer.
[00:18 - 00:39] Mas eu vou ter aqui informações do proxy. E aqui pessoal, não é obrigatório, mas é altamente recomendado que vocês usem algum tipo de proxy. E antes de mostrar para vocês um proxy, de novo pessoal, não tem melhor ou pior, eu tenho que escolher um para gravar a aula.
[00:39 - 00:53] Eu vou usar um que eu uso aqui, já conheço de outras épocas ele. E acabou que a Evolution, até o próprio Davidson usa também esse webshare também que eu vou mostrar para vocês aqui, mas eu quero que vocês entendam o que faz o proxy, tá?
[00:53 - 01:10] Então aqui pessoal, é o seguinte, a gente vai ter na Evolution, essa... uma instalação da Evolution, então essa instalação aqui, ela vai ter um IP dela, lá da sua VPS, né?
[01:10 - 01:18] E dentro da minha instalação da Evolution, eu vou ter várias instâncias. E por que que é importante que vocês entendam o papel do proxy aqui?
[01:19 - 01:33] Mesmo que você tenha só uma instância... Luiz, eu vou ter uma instância só, mesmo assim pessoal, é uma boa prática, não é obrigatório, mas se possível faça não usar o IP da VPS, tá?
[01:33 - 01:37] Para se comunicar com o WhatsApp. E como que funciona pessoal?
[01:37 - 01:41] A Evolution, ela vai se comunicar lá com a meta.
[01:42 - 01:52] Então, uma instância que não tem proxy, ela vai se comunicar diretamente com a meta usando o IP da VPS.
[01:53 - 02:01] Uma instância que tem proxy, ela vai passar pelo proxy as informações e a requisição vai ser feita pelo proxy.
[02:01 - 02:11] Então, nesse caso aqui, ó, da instância C, se eu mandar uma mensagem, por exemplo, a meta vai receber uma requisição desse servidor aqui.
[02:12 - 02:16] Nesse caso, que é a instância A e a instância B, cada um usa um proxy diferente.
[02:17 - 02:21] Então, a meta vai receber a requisição do proxy e não da VPS.
[02:22 - 02:34] Isso aí pessoal, para quem vai colocar mais de uma instância na Evolution, é fundamental, não é obrigatório fazer, você consegue usar perfeitamente sem proxy.
[02:35 - 02:44] Mas, na nossa listagem de teorias da conspiração, isso aqui tem um peso grande, você usar o proxy, tá?
[02:44 - 02:52] Porque daí, de novo, eu não estou, cada uma das minhas instâncias, clientes diferentes, ou até mesmo o mesmo cliente,
[02:53 - 02:56] eu não estou sobrecarregando a meta com o mesmo IP.
[02:57 - 03:04] Então, se algum desses caras aqui fizer bobeira, sei lá, mandou coisa errada, ou pisou muito no acelerador, mandou muita mensagem,
[03:05 - 03:08] a meta vai falar assim, ó, opa, esse IP aqui, ó, tá demais.
[03:09 - 03:13] Esse cara sofre, esse cara sofre, porque esse daqui mandou muita mensagem,
[03:13 - 03:22] E por causa disso, o IP da VPS entrou em algum tipo de block list, algum tipo de gray list, algum tipo de lista lá que não é boa.
[03:23 - 03:31] Quando eu uso proxy, esse cara aqui se comunica por um IP, esse daqui se comunica por outro IP,
[03:31 - 03:34] mesmo estando na mesma VPS, e esse daqui por um outro IP.
[03:35 - 03:41] Então, se esse cara faz bobeira, só esse cara, só ele, literalmente só ele roda.
[03:42 - 03:47] Esses outros aqui, ó, não vai acontecer literalmente nada com eles.
[03:47 - 03:51] Então, quando vocês forem planejar uma estrutura de Evolution,
[03:52 - 03:57] e se caso vocês forem utilizar mais de uma instância na mesma instalação,
[03:57 - 04:01] ou até mesmo usar uma instalação, uma instância por instalação,
[04:01 - 04:05] sempre cogita, pessoal, se está dentro do orçamento, o uso de um proxy.
[04:06 - 04:10] Eu acho que em qualquer situação, isso aqui vai ajudar vocês.
[04:11 - 04:15] Além do mais, pessoal, também ajuda até a ficar um pouquinho mais debugável.
[04:15 - 04:19] Daqui a pouquinho eu vou mostrar para vocês o que é isso daí, tá?
[04:20 - 04:25] Para vocês poderem entender o papel do proxy também, na hora de você depurar um problema,
[04:25 - 04:28] depurar um erro ali de comunicação e tudo mais, tá?
[04:29 - 04:32] Então, isso aqui, pessoal, eu acho que é importante para vocês, tá?
[04:32 - 04:34] O motivo de você poder usar um proxy,
[04:35 - 04:40] que é para você evitar de que uma instância interfira negativamente em outra,
[04:40 - 04:43] caso esse cliente faça alguma bobeira, tá?
[04:43 - 04:45] Esse é o principal, eu acho, é o principal, tá?
[04:46 - 04:51] E o segundo ponto é até mesmo você conseguir ter um pouco mais de crédito,
[04:52 - 04:57] porque quando você contrata um proxy, você pode escolher tipo de rede, tipo de conexão.
[04:57 - 05:00] De novo, tem diversos proxy por aí, tá?
[05:00 - 05:02] Que vocês vão poder escolher e testar.
[05:02 - 05:03] Isso aqui, pessoal, é teste.
[05:03 - 05:06] Infelizmente, não tem uma verdade absoluta isso daqui.
[05:06 - 05:08] Cada um vai encontrar um proxy diferente.
[05:09 - 05:11] E tomara que você encontre um proxy e ele sirva para você.
[05:12 - 05:16] Você vai ser o melhor fator de avaliação para você mesmo, né?
[05:16 - 05:17] É a sua experiência, tá, gente?
[05:18 - 05:21] Então, aqui, eu acho que é legal, porque, por exemplo, ó,
[05:21 - 05:26] esse instância A pode ser um cliente que vai fazer um plano mais simples
[05:26 - 05:29] e eu posso colocar ele num proxy mais comum,
[05:29 - 05:32] um proxy de datacenter, por exemplo,
[05:32 - 05:34] que vai ter um IP lá de datacenter.
[05:35 - 05:39] Esse cara aqui, eu posso cobrar um pouco mais dele
[05:39 - 05:41] e ele pode usar um proxy residencial.
[05:42 - 05:45] Então, na hora que essa instância fosse comunicar com a meta,
[05:46 - 05:48] a meta vai receber uma conexão,
[05:50 - 05:53] vai receber um envio de uma mensagem, vamos dizer assim,
[05:53 - 05:55] de um IP residencial.
[05:56 - 05:59] Então, vamos pensar lá com um chapeuzinho de alumínio
[05:59 - 06:02] como que poderia ser isso, né?
[06:02 - 06:03] Você, no papel da meta,
[06:04 - 06:08] você monta um sistema que é para aparelhos usarem.
[06:08 - 06:11] Aí você recebe uma mensagem de uma rede da Vivo, da Claro,
[06:12 - 06:14] ok, para a meta está ok.
[06:15 - 06:16] Você recebe uma mensagem da Hetzner?
[06:17 - 06:18] Já é outra história?
[06:19 - 06:21] Então, pessoal, acho que é importante.
[06:21 - 06:26] O proxy vai ajudar vocês em relação a evitar que um cliente interfira a outro,
[06:27 - 06:29] vai ajudar vocês a dar um pouco mais de confiança.
[06:30 - 06:33] De novo, pessoal, um pouco mais de confiança.
[06:33 - 06:36] É um fatorzinho a mais num grande conjunto.
[06:37 - 06:40] Isso aqui não é porque usa isso não vou ser banido, não.
[06:41 - 06:45] Porque você usa isso, você tirou ali alguma porcentagem de ser banido,
[06:45 - 06:47] mas ainda existe o grande risco, tá, gente?
[06:47 - 06:52] Lembra que o banimento depende muito mais de você, né, do que dos outros, né?
[06:52 - 06:55] E aqui, pessoal, nesse caso aqui, por exemplo,
[06:56 - 06:57] quando eu me comunicar com a meta,
[06:58 - 07:01] eu vou estar usando um IP lá da Hetzner nos Estados Unidos.
[07:02 - 07:04] Então, eu estou em Pindamonhangaba, vocês viram ali, né,
[07:04 - 07:05] eu tenho um WhatsApp em Pindamonhangaba
[07:05 - 07:07] e um outro aparece, um outro WhatsApp lá nos Estados Unidos.
[07:09 - 07:11] Aí você fala assim, ué, como? Como assim?
[07:12 - 07:17] Então, o legal do proxy é que você ainda assim pode colocar no seu país,
[07:18 - 07:21] que também vai ajudar você nessa heurística aí da meta
[07:21 - 07:23] poder avaliar as conexões,
[07:23 - 07:27] quais são as origens das conexões que ela está recebendo.
[07:27 - 07:29] Então, eu consigo rodar minha VPS lá nos Estados Unidos
[07:29 - 07:33] e enganar a meta que eu estou usando o WhatsApp no Brasil.
[07:34 - 07:36] Por quê? Porque o meu proxy está no Brasil, não a minha VPS.
[07:36 - 07:38] Então, eu posso usar a VPS literalmente onde eu quiser.
[07:39 - 07:41] Eu sei que vocês encontram diversos tipos de VPS
[07:41 - 07:44] cada vez mais longe, tranquilo.
[07:45 - 07:47] No fim das contas, quando a meta receber a mensagem,
[07:48 - 07:49] ela vai vir do proxy que está no Brasil.
[07:50 - 07:52] Então, aqui você pode rodar literalmente aonde você quiser,
[07:53 - 07:55] que isso aqui não vai mais ser um problema para você, tá?
[07:56 - 07:58] Então, importantíssimo fixar isso daqui, tá, gente?
[07:59 - 08:01] Importantíssimo fixar esse conceito aqui do proxy.

---

## 📄 Transcrição Integral Contínua

Pessoal, aqui eu quero falar com vocês sobre o proxy. Então vocês viram ali na Evolution que quando você vai configurar a sua instância, aqui em configurações, a gente tem aqui o comportamento, que aqui vamos colocar que isso daqui é obrigatório de fazer.
Mas eu vou ter aqui informações do proxy. E aqui pessoal, não é obrigatório, mas é altamente recomendado que vocês usem algum tipo de proxy. E antes de mostrar para vocês um proxy, de novo pessoal, não tem melhor ou pior, eu tenho que escolher um para gravar a aula.
Eu vou usar um que eu uso aqui, já conheço de outras épocas ele. E acabou que a Evolution, até o próprio Davidson usa também esse webshare também que eu vou mostrar para vocês aqui, mas eu quero que vocês entendam o que faz o proxy, tá?
Então aqui pessoal, é o seguinte, a gente vai ter na Evolution, essa... uma instalação da Evolution, então essa instalação aqui, ela vai ter um IP dela, lá da sua VPS, né?
E dentro da minha instalação da Evolution, eu vou ter várias instâncias. E por que que é importante que vocês entendam o papel do proxy aqui?
Mesmo que você tenha só uma instância... Luiz, eu vou ter uma instância só, mesmo assim pessoal, é uma boa prática, não é obrigatório, mas se possível faça não usar o IP da VPS, tá?
Para se comunicar com o WhatsApp. E como que funciona pessoal?
A Evolution, ela vai se comunicar lá com a meta.
Então, uma instância que não tem proxy, ela vai se comunicar diretamente com a meta usando o IP da VPS.
Uma instância que tem proxy, ela vai passar pelo proxy as informações e a requisição vai ser feita pelo proxy.
Então, nesse caso aqui, ó, da instância C, se eu mandar uma mensagem, por exemplo, a meta vai receber uma requisição desse servidor aqui.
Nesse caso, que é a instância A e a instância B, cada um usa um proxy diferente.
Então, a meta vai receber a requisição do proxy e não da VPS.
Isso aí pessoal, para quem vai colocar mais de uma instância na Evolution, é fundamental, não é obrigatório fazer, você consegue usar perfeitamente sem proxy.
Mas, na nossa listagem de teorias da conspiração, isso aqui tem um peso grande, você usar o proxy, tá?
Porque daí, de novo, eu não estou, cada uma das minhas instâncias, clientes diferentes, ou até mesmo o mesmo cliente,
eu não estou sobrecarregando a meta com o mesmo IP.
Então, se algum desses caras aqui fizer bobeira, sei lá, mandou coisa errada, ou pisou muito no acelerador, mandou muita mensagem,
a meta vai falar assim, ó, opa, esse IP aqui, ó, tá demais.
Esse cara sofre, esse cara sofre, porque esse daqui mandou muita mensagem,
E por causa disso, o IP da VPS entrou em algum tipo de block list, algum tipo de gray list, algum tipo de lista lá que não é boa.
Quando eu uso proxy, esse cara aqui se comunica por um IP, esse daqui se comunica por outro IP,
mesmo estando na mesma VPS, e esse daqui por um outro IP.
Então, se esse cara faz bobeira, só esse cara, só ele, literalmente só ele roda.
Esses outros aqui, ó, não vai acontecer literalmente nada com eles.
Então, quando vocês forem planejar uma estrutura de Evolution,
e se caso vocês forem utilizar mais de uma instância na mesma instalação,
ou até mesmo usar uma instalação, uma instância por instalação,
sempre cogita, pessoal, se está dentro do orçamento, o uso de um proxy.
Eu acho que em qualquer situação, isso aqui vai ajudar vocês.
Além do mais, pessoal, também ajuda até a ficar um pouquinho mais debugável.
Daqui a pouquinho eu vou mostrar para vocês o que é isso daí, tá?
Para vocês poderem entender o papel do proxy também, na hora de você depurar um problema,
depurar um erro ali de comunicação e tudo mais, tá?
Então, isso aqui, pessoal, eu acho que é importante para vocês, tá?
O motivo de você poder usar um proxy,
que é para você evitar de que uma instância interfira negativamente em outra,
caso esse cliente faça alguma bobeira, tá?
Esse é o principal, eu acho, é o principal, tá?
E o segundo ponto é até mesmo você conseguir ter um pouco mais de crédito,
porque quando você contrata um proxy, você pode escolher tipo de rede, tipo de conexão.
De novo, tem diversos proxy por aí, tá?
Que vocês vão poder escolher e testar.
Isso aqui, pessoal, é teste.
Infelizmente, não tem uma verdade absoluta isso daqui.
Cada um vai encontrar um proxy diferente.
E tomara que você encontre um proxy e ele sirva para você.
Você vai ser o melhor fator de avaliação para você mesmo, né?
É a sua experiência, tá, gente?
Então, aqui, eu acho que é legal, porque, por exemplo, ó,
esse instância A pode ser um cliente que vai fazer um plano mais simples
e eu posso colocar ele num proxy mais comum,
um proxy de datacenter, por exemplo,
que vai ter um IP lá de datacenter.
Esse cara aqui, eu posso cobrar um pouco mais dele
e ele pode usar um proxy residencial.
Então, na hora que essa instância fosse comunicar com a meta,
a meta vai receber uma conexão,
vai receber um envio de uma mensagem, vamos dizer assim,
de um IP residencial.
Então, vamos pensar lá com um chapeuzinho de alumínio
como que poderia ser isso, né?
Você, no papel da meta,
você monta um sistema que é para aparelhos usarem.
Aí você recebe uma mensagem de uma rede da Vivo, da Claro,
ok, para a meta está ok.
Você recebe uma mensagem da Hetzner?
Já é outra história?
Então, pessoal, acho que é importante.
O proxy vai ajudar vocês em relação a evitar que um cliente interfira a outro,
vai ajudar vocês a dar um pouco mais de confiança.
De novo, pessoal, um pouco mais de confiança.
É um fatorzinho a mais num grande conjunto.
Isso aqui não é porque usa isso não vou ser banido, não.
Porque você usa isso, você tirou ali alguma porcentagem de ser banido,
mas ainda existe o grande risco, tá, gente?
Lembra que o banimento depende muito mais de você, né, do que dos outros, né?
E aqui, pessoal, nesse caso aqui, por exemplo,
quando eu me comunicar com a meta,
eu vou estar usando um IP lá da Hetzner nos Estados Unidos.
Então, eu estou em Pindamonhangaba, vocês viram ali, né,
eu tenho um WhatsApp em Pindamonhangaba
e um outro aparece, um outro WhatsApp lá nos Estados Unidos.
Aí você fala assim, ué, como? Como assim?
Então, o legal do proxy é que você ainda assim pode colocar no seu país,
que também vai ajudar você nessa heurística aí da meta
poder avaliar as conexões,
quais são as origens das conexões que ela está recebendo.
Então, eu consigo rodar minha VPS lá nos Estados Unidos
e enganar a meta que eu estou usando o WhatsApp no Brasil.
Por quê? Porque o meu proxy está no Brasil, não a minha VPS.
Então, eu posso usar a VPS literalmente onde eu quiser.
Eu sei que vocês encontram diversos tipos de VPS
cada vez mais longe, tranquilo.
No fim das contas, quando a meta receber a mensagem,
ela vai vir do proxy que está no Brasil.
Então, aqui você pode rodar literalmente aonde você quiser,
que isso aqui não vai mais ser um problema para você, tá?
Então, importantíssimo fixar isso daqui, tá, gente?
Importantíssimo fixar esse conceito aqui do proxy.
