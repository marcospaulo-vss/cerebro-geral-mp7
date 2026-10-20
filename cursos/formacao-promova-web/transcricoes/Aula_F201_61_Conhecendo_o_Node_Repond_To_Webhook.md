---
tipo: transcricao-aula
curso: Formação - Promova Web
especialista: Luiz Eduardo Oliveira Fonseca (Promovaweb)
modulo: "03. Integração N8N"
submodulo: "5 Triggers e Webhook no N8N (Módulo Básico)"
tag: "#F201"
message_id: 203
tamanho_mb: 70.16
atualizado: 2026-10-19
---

# #F201 61. Conhecendo o Node Repond To Webhook

- **Curso:** [[cursos/formacao-promova-web/CURSO|Formação - Promova Web (Luiz Eduardo Fonseca)]]
- **Módulo:** `03. Integração N8N` | **Submódulo:** `5 Triggers e Webhook no N8N (Módulo Básico)`
- **Tamanho do Arquivo Original:** `70.16 MB`
- **Cérebro de Referência:** [[cerebros_referencias/Luiz_Eduardo_Promovaweb/PERFIL_E_FRAMEWORKS|Dossiê Promovaweb]]
- **Voltar ao Índice:** [[cursos/formacao-promova-web/00_INDICE_FORMACAO_PROMOVA_WEB|Índice de Aulas]]

---

## ⏱️ Transcrição Detalhada com Carimbos de Tempo

[00:00 - 00:24] Pessoal, deixei essa parte aqui para o final para vocês, não porque ela não é importante, é porque é um assunto um pouco mais extenso, e eu acho que ele é extremamente importante para a gente conversar, que é a opção de quando que você vai responder uma requisição, é o que caracteriza uma API, tá bom?
[00:24 - 00:52] Então aqui por exemplo, eu vou rodar aqui a minha requisição, eu vou chamar aqui, ele já vai responder, por quê? Porque eu configurei o meu node para responder imediatamente, eu tenho aqui mais duas opções, quando o node rodar o último node, então por exemplo, eu vou vir aqui, eu vou colocar um Customer Data Store, que é aquele nodezinho que vocês sabem que é para treinamento, menos o N8N, não serve para nada, ele só serve para poder dar dado de exemplo para a gente, tá?
[00:52 - 01:13] Então eu vou vir aqui, vou marcar quando o último node, ele terminar, tá bom? E eu vou falar para ele colocar aqui todas as entradas, então eu vou rodar aqui a minha API, ele vai retornar para mim, olha lá, os dados do Customer Data Store agora, então isso aqui é o básico do básico de uma API, vamos chamar assim, tá?
[01:13 - 01:38] Então você pode dar um ponto de entrada para a pessoa, você pode dar uma autenticação, e você vai informar assim, eu quero que quando o último node terminar, eu quero responder todos os dados desse node, ou eu posso pegar só o primeiro dado, ou eu posso não responder nada, ou o caso seja um node que trabalha com binário, você gerou lá uma imagem no OpenAI, você gerou algum tipo de imagem, baixou algum arquivo no N8N, você quer oferecer o arquivo para o cara, entendeu?
[01:38 - 02:02] Então é uma maneira que vocês tem bem simples aí, bem simplório, de trabalhar nesse modelo de API, então você poderia ter vários nodes aqui, você pode ir de acordo com a informação que o cliente passou ali numa query string, num parã, ou num post que ele fez e passou dado no corpo da requisição, você rodar nodes, o último node, ele que vai ser a resposta aqui da sua entre astas API, tá?
[02:02 - 02:13] Entre astas API pessoal, é uma API, na prática é uma API, tá bom? Mas eu sei que muita gente não gosta dessa abordagem, tá? Eu até respeito, eu uso, tá? Mas eu até entendo essa questão aí, mas na prática é uma API, tá bom?
[02:14 - 02:17] Então, esse aqui é a maneira 1 de se fazer.
[02:18 - 02:34] O cara mesmo pessoal, é esse daqui, ó. Então, olhando aqui por exemplo, esse node, esse próprio node webhook, eu sou capaz de configurar então, o último node vai responder, quais são os dados que serão respondidos,
[02:34 - 02:41] e eu posso vir aqui ainda, ó, e dizer pra ele assim, olha, o código de resposta é 200, tá bom?
[02:42 - 02:43] Então, isso aqui é o básico.
[02:43 - 02:47] Poderia colocar uma autenticação, a gente conversou sobre isso, né?
[02:47 - 02:54] Daí a pessoa teria que passar um header ou uma autenticação, e aqui pessoal, tem um item novo, que tá disponível nesse webhook,
[02:55 - 03:00] recentemente no NHN, que é que assim, ó, se eu faço uma requisição de um sistema,
[03:00 - 03:04] essa requisição é feita de um servidor, então não se aplica o cores.
[03:05 - 03:10] Se eu fizer uma requisição de um navegador, aí se aplica a cores, que é o seguinte,
[03:10 - 03:14] de qual domínio eu posso fazer essa requisição?
[03:14 - 03:19] Então, por exemplo, se eu vir aqui e coloco, por exemplo, ó, promovaweb.com,
[03:20 - 03:24] então eu configurei ele aqui pra poder fazer a requisição,
[03:26 - 03:34] Olha lá, ele não vai responder pra mim direitinho o que eu coloquei ali,
[03:34 - 03:38] porque eu não fiz a requisição do promovaweb.com, tá pessoal?
[03:38 - 03:43] Então, isso aqui é importante pelo seguinte, é uma proteção que você tem, tá?
[03:44 - 03:47] De trabalhar quando você faz a requisição por navegador.
[03:47 - 03:52] Então, o cores é uma proteção que acontece no navegador, o cores não é respeitado no servidor.
[03:52 - 03:57] Então, se fosse o mouse que envia a informação pra cá, o mouse tá pouco se importando pro cores,
[03:57 - 03:58] pra ele não se aplica.
[03:58 - 04:02] Mas no Chrome, no Safari, no Firefox, aí o cores se aplica.
[04:02 - 04:05] Então, o NETN colocou aqui esse recurso, eu acho que é legal.
[04:06 - 04:11] Muita gente gosta de fazer validação em formulário e usa o NETN pra poder fazer essa validação.
[04:12 - 04:15] E fala assim, Luiz, eu não queria que qualquer site pudesse enviar informação pra cá.
[04:15 - 04:17] Então, você habilita um cores.
[04:17 - 04:18] É um assunto um pouco mais extenso.
[04:18 - 04:21] Tem um vídeo na Promovo Web onde eu falo sobre ele, tá?
[04:21 - 04:24] Procura aqui no nosso YouTube que você vai achar, tá bom?
[04:24 - 04:25] Onde eu falo sobre cores.
[04:25 - 04:29] Mas não tinha essa opção aqui, agora ficou muito mais fácil de trabalhar.
[04:30 - 04:35] O Ignore Bots, pessoal, aqui desse Webhook, é que ele tem uma listinha de bots do Google,
[04:35 - 04:41] do HFs, do SEMrush, do Bing, de outros sistemas aí,
[04:41 - 04:45] que ele fala assim, se for esse cara que é acessando, eu vou ignorar, eu não vou receber a requisição.
[04:46 - 04:49] Pra situações onde você coloca essas URLs aí públicas, né?
[04:50 - 04:56] O Howbody é você receber mesmo a requisição sem que o NETN processe ela e transforme no JSON.
[04:57 - 05:01] Nunca utilizei isso daqui, mas tem sim bastante aplicabilidade.
[05:01 - 05:06] O Binary Property é quando você vai receber um arquivo na sua requisição.
[05:06 - 05:12] Então, Luiz, a minha requisição aqui, vai vir um anexo, vai vir um arquivo, uma foto, algum item, um PDF, um zip.
[05:12 - 05:15] Então, você vem aqui e marca essa opção, tá, pessoal?
[05:15 - 05:22] Então, é importante entender que o próprio Node Webhook, ele é capaz de lidar aí com esses itens, né?
[05:22 - 05:28] E só com ele eu sou capaz de vir aqui e montar uma espécie de API pra mim, tá bom?
[05:29 - 05:31] Então, que fique bem claro isso daqui, tá?
[05:32 - 05:38] Agora, eu vou ter um cara que é esse daqui, ó, Responde to Webhook.
[05:39 - 05:43] Então, esse daqui dá um baita poder pros seus Webhooks aí.
[05:44 - 05:47] E você tem que vir aqui no seu Webhook e informar pra ele aqui, ó.
[05:48 - 05:51] Ó, eu vou usar um Responde to Webhook.
[05:51 - 05:58] Ou seja, eu terceirizei pra esse Responde to Webhook todas as configurações de resposta, tá bom?
[05:58 - 05:59] Então, olha que legal, ó, pessoal.
[06:00 - 06:03] Então, eu vim aqui, ó, você pode ver que o próprio Netinho ocultou um monte de opção que tinha ali, né?
[06:04 - 06:06] Então, eu falei pra ele assim, ó, Responde imediato.
[06:07 - 06:07] Ele já dá um OK.
[06:08 - 06:10] Responde quando o último Node finalizar.
[06:11 - 06:13] O próprio Webhook vai ser o responsável por responder.
[06:14 - 06:16] Usa o Responde to Webhook.
[06:16 - 06:18] O Webhook vai receber requisição.
[06:18 - 06:20] O seu Workflow vai continuar.
[06:20 - 06:22] Mas quem vai responder vai ser esse outro Node aqui, ó.
[06:22 - 06:28] Que ele fica no final, ele vira o último Node do seu Workflow, que é o Responde to Webhook.
[06:28 - 06:31] E esse cara aqui, pessoal, ó, você vai fazer a mesma coisa.
[06:31 - 06:32] O que que ele vai responder?
[06:33 - 06:37] O primeiro item, ele vai responder um JSON específico.
[06:37 - 06:39] Ele vai responder um arquivo.
[06:39 - 06:42] Ah, é um arquivo binário aqui, é uma imagem do OpenAI.
[06:42 - 06:45] Você não quer responder nada, a resposta vazia.
[06:45 - 06:51] Você quer dar um redirect, você quer encaminhar o cara pra uma outra URL, né?
[06:51 - 06:55] Você quer responder um texto normal, um texto plano, sem ser JSON, sem ser nada.
[06:56 - 06:59] Ou você quer responder todos os itens que estão entrando aqui.
[07:00 - 07:06] Aqui você pode vir, ó, e customizar o código de resposta, customizar os seus cabeçalhos, tá?
[07:07 - 07:08] Aqui, por exemplo, ó.
[07:09 - 07:12] Eu posso vir aqui e criar um cabeçalho específico da minha requisição.
[07:13 - 07:17] Então, quando você usa esse Node e você vem aqui e faz a requisição,
[07:17 - 07:19] na prática, pessoal, não é a mesma, tá bom?
[07:19 - 07:25] Mas esse cara aqui, ó, me dá muita flexibilidade por ter todas as opções aqui, ó.
[07:25 - 07:28] Por exemplo, ó, às vezes você quer responder um OK.
[07:28 - 07:31] Você quer responder o código 200 e um OK.
[07:31 - 07:33] Então, eu vou vir aqui, ó, eu vou responder um OK.
[07:34 - 07:34] Olha lá.
[07:36 - 07:37] Deixa eu apertar aqui.
[07:39 - 07:41] É isso aqui que eu tenho que testar.
[07:41 - 07:42] Eu vou vir aqui e vou responder um OK.
[07:43 - 07:43] Olha lá.
[07:44 - 07:44] Não é JSON.
[07:45 - 07:47] Ele me respondeu um OK como texto plano.
[07:48 - 07:51] Às vezes, pessoal, eu quero vir aqui, ó, e dar uma resposta 204.
[07:52 - 07:55] 204, pessoal, significa sem conteúdo.
[07:55 - 07:58] É uma coisa de sucesso, mas que não tem data.
[07:58 - 07:58] Não tem dados.
[07:59 - 08:00] Ele não tem o que responder para mim.
[08:01 - 08:01] Tá bom?
[08:01 - 08:03] Então, eu vou vir aqui, ó, vou configurar a minha API.
[08:03 - 08:05] Ele me mandou alguma informação e eu...
[08:05 - 08:06] Beleza.
[08:06 - 08:06] Ah, tá bom.
[08:06 - 08:07] Mas eu não tenho...
[08:07 - 08:09] Eu não tenho o que te responder.
[08:10 - 08:13] Eu não tenho o que te responder aqui na requisição.
[08:13 - 08:14] Tá?
[08:14 - 08:16] E fica por isso mesmo.
[08:16 - 08:16] Entendeu?
[08:16 - 08:23] Ele vai dar lá uma mensagem, um 204 na sua requisição.
[08:23 - 08:29] Então, esse cara aqui, pessoal, ele vai ajudar bastante você a criar algum tipo de API com a NHN.
[08:29 - 08:32] A única ressalva de criar uma API com a NHN é a questão de desempenho.
[08:33 - 08:36] Vai ser um pouquinho mais lento do que uma API normal por questão de otimização, né?
[08:37 - 08:38] Mas funciona.
[08:38 - 08:39] Eu uso aqui.
[08:39 - 08:42] Eu posso dizer para vocês que eu uso no meu dia a dia.
[08:42 - 08:42] Tá, pessoal?
[08:42 - 08:45] Então, vale muito a pena vocês explorarem mais esse Node aqui.
[08:46 - 08:48] Se tiver dúvida, pessoal, coloca ali no grupo, tá bom?
[08:49 - 08:53] Mas vocês podem, sim, customizar essa resposta do Webhook.
[08:53 - 08:59] Tanto no próprio Webhook, quanto utilizando aqui o Responde to Webhook.

---

## 📄 Transcrição Integral Contínua

Pessoal, deixei essa parte aqui para o final para vocês, não porque ela não é importante, é porque é um assunto um pouco mais extenso, e eu acho que ele é extremamente importante para a gente conversar, que é a opção de quando que você vai responder uma requisição, é o que caracteriza uma API, tá bom?
Então aqui por exemplo, eu vou rodar aqui a minha requisição, eu vou chamar aqui, ele já vai responder, por quê? Porque eu configurei o meu node para responder imediatamente, eu tenho aqui mais duas opções, quando o node rodar o último node, então por exemplo, eu vou vir aqui, eu vou colocar um Customer Data Store, que é aquele nodezinho que vocês sabem que é para treinamento, menos o N8N, não serve para nada, ele só serve para poder dar dado de exemplo para a gente, tá?
Então eu vou vir aqui, vou marcar quando o último node, ele terminar, tá bom? E eu vou falar para ele colocar aqui todas as entradas, então eu vou rodar aqui a minha API, ele vai retornar para mim, olha lá, os dados do Customer Data Store agora, então isso aqui é o básico do básico de uma API, vamos chamar assim, tá?
Então você pode dar um ponto de entrada para a pessoa, você pode dar uma autenticação, e você vai informar assim, eu quero que quando o último node terminar, eu quero responder todos os dados desse node, ou eu posso pegar só o primeiro dado, ou eu posso não responder nada, ou o caso seja um node que trabalha com binário, você gerou lá uma imagem no OpenAI, você gerou algum tipo de imagem, baixou algum arquivo no N8N, você quer oferecer o arquivo para o cara, entendeu?
Então é uma maneira que vocês tem bem simples aí, bem simplório, de trabalhar nesse modelo de API, então você poderia ter vários nodes aqui, você pode ir de acordo com a informação que o cliente passou ali numa query string, num parã, ou num post que ele fez e passou dado no corpo da requisição, você rodar nodes, o último node, ele que vai ser a resposta aqui da sua entre astas API, tá?
Entre astas API pessoal, é uma API, na prática é uma API, tá bom? Mas eu sei que muita gente não gosta dessa abordagem, tá? Eu até respeito, eu uso, tá? Mas eu até entendo essa questão aí, mas na prática é uma API, tá bom?
Então, esse aqui é a maneira 1 de se fazer.
O cara mesmo pessoal, é esse daqui, ó. Então, olhando aqui por exemplo, esse node, esse próprio node webhook, eu sou capaz de configurar então, o último node vai responder, quais são os dados que serão respondidos,
e eu posso vir aqui ainda, ó, e dizer pra ele assim, olha, o código de resposta é 200, tá bom?
Então, isso aqui é o básico.
Poderia colocar uma autenticação, a gente conversou sobre isso, né?
Daí a pessoa teria que passar um header ou uma autenticação, e aqui pessoal, tem um item novo, que tá disponível nesse webhook,
recentemente no NHN, que é que assim, ó, se eu faço uma requisição de um sistema,
essa requisição é feita de um servidor, então não se aplica o cores.
Se eu fizer uma requisição de um navegador, aí se aplica a cores, que é o seguinte,
de qual domínio eu posso fazer essa requisição?
Então, por exemplo, se eu vir aqui e coloco, por exemplo, ó, promovaweb.com,
então eu configurei ele aqui pra poder fazer a requisição,
Olha lá, ele não vai responder pra mim direitinho o que eu coloquei ali,
porque eu não fiz a requisição do promovaweb.com, tá pessoal?
Então, isso aqui é importante pelo seguinte, é uma proteção que você tem, tá?
De trabalhar quando você faz a requisição por navegador.
Então, o cores é uma proteção que acontece no navegador, o cores não é respeitado no servidor.
Então, se fosse o mouse que envia a informação pra cá, o mouse tá pouco se importando pro cores,
pra ele não se aplica.
Mas no Chrome, no Safari, no Firefox, aí o cores se aplica.
Então, o NETN colocou aqui esse recurso, eu acho que é legal.
Muita gente gosta de fazer validação em formulário e usa o NETN pra poder fazer essa validação.
E fala assim, Luiz, eu não queria que qualquer site pudesse enviar informação pra cá.
Então, você habilita um cores.
É um assunto um pouco mais extenso.
Tem um vídeo na Promovo Web onde eu falo sobre ele, tá?
Procura aqui no nosso YouTube que você vai achar, tá bom?
Onde eu falo sobre cores.
Mas não tinha essa opção aqui, agora ficou muito mais fácil de trabalhar.
O Ignore Bots, pessoal, aqui desse Webhook, é que ele tem uma listinha de bots do Google,
do HFs, do SEMrush, do Bing, de outros sistemas aí,
que ele fala assim, se for esse cara que é acessando, eu vou ignorar, eu não vou receber a requisição.
Pra situações onde você coloca essas URLs aí públicas, né?
O Howbody é você receber mesmo a requisição sem que o NETN processe ela e transforme no JSON.
Nunca utilizei isso daqui, mas tem sim bastante aplicabilidade.
O Binary Property é quando você vai receber um arquivo na sua requisição.
Então, Luiz, a minha requisição aqui, vai vir um anexo, vai vir um arquivo, uma foto, algum item, um PDF, um zip.
Então, você vem aqui e marca essa opção, tá, pessoal?
Então, é importante entender que o próprio Node Webhook, ele é capaz de lidar aí com esses itens, né?
E só com ele eu sou capaz de vir aqui e montar uma espécie de API pra mim, tá bom?
Então, que fique bem claro isso daqui, tá?
Agora, eu vou ter um cara que é esse daqui, ó, Responde to Webhook.
Então, esse daqui dá um baita poder pros seus Webhooks aí.
E você tem que vir aqui no seu Webhook e informar pra ele aqui, ó.
Ó, eu vou usar um Responde to Webhook.
Ou seja, eu terceirizei pra esse Responde to Webhook todas as configurações de resposta, tá bom?
Então, olha que legal, ó, pessoal.
Então, eu vim aqui, ó, você pode ver que o próprio Netinho ocultou um monte de opção que tinha ali, né?
Então, eu falei pra ele assim, ó, Responde imediato.
Ele já dá um OK.
Responde quando o último Node finalizar.
O próprio Webhook vai ser o responsável por responder.
Usa o Responde to Webhook.
O Webhook vai receber requisição.
O seu Workflow vai continuar.
Mas quem vai responder vai ser esse outro Node aqui, ó.
Que ele fica no final, ele vira o último Node do seu Workflow, que é o Responde to Webhook.
E esse cara aqui, pessoal, ó, você vai fazer a mesma coisa.
O que que ele vai responder?
O primeiro item, ele vai responder um JSON específico.
Ele vai responder um arquivo.
Ah, é um arquivo binário aqui, é uma imagem do OpenAI.
Você não quer responder nada, a resposta vazia.
Você quer dar um redirect, você quer encaminhar o cara pra uma outra URL, né?
Você quer responder um texto normal, um texto plano, sem ser JSON, sem ser nada.
Ou você quer responder todos os itens que estão entrando aqui.
Aqui você pode vir, ó, e customizar o código de resposta, customizar os seus cabeçalhos, tá?
Aqui, por exemplo, ó.
Eu posso vir aqui e criar um cabeçalho específico da minha requisição.
Então, quando você usa esse Node e você vem aqui e faz a requisição,
na prática, pessoal, não é a mesma, tá bom?
Mas esse cara aqui, ó, me dá muita flexibilidade por ter todas as opções aqui, ó.
Por exemplo, ó, às vezes você quer responder um OK.
Você quer responder o código 200 e um OK.
Então, eu vou vir aqui, ó, eu vou responder um OK.
Olha lá.
Deixa eu apertar aqui.
É isso aqui que eu tenho que testar.
Eu vou vir aqui e vou responder um OK.
Olha lá.
Não é JSON.
Ele me respondeu um OK como texto plano.
Às vezes, pessoal, eu quero vir aqui, ó, e dar uma resposta 204.
204, pessoal, significa sem conteúdo.
É uma coisa de sucesso, mas que não tem data.
Não tem dados.
Ele não tem o que responder para mim.
Tá bom?
Então, eu vou vir aqui, ó, vou configurar a minha API.
Ele me mandou alguma informação e eu...
Beleza.
Ah, tá bom.
Mas eu não tenho...
Eu não tenho o que te responder.
Eu não tenho o que te responder aqui na requisição.
Tá?
E fica por isso mesmo.
Entendeu?
Ele vai dar lá uma mensagem, um 204 na sua requisição.
Então, esse cara aqui, pessoal, ele vai ajudar bastante você a criar algum tipo de API com a NHN.
A única ressalva de criar uma API com a NHN é a questão de desempenho.
Vai ser um pouquinho mais lento do que uma API normal por questão de otimização, né?
Mas funciona.
Eu uso aqui.
Eu posso dizer para vocês que eu uso no meu dia a dia.
Tá, pessoal?
Então, vale muito a pena vocês explorarem mais esse Node aqui.
Se tiver dúvida, pessoal, coloca ali no grupo, tá bom?
Mas vocês podem, sim, customizar essa resposta do Webhook.
Tanto no próprio Webhook, quanto utilizando aqui o Responde to Webhook.
