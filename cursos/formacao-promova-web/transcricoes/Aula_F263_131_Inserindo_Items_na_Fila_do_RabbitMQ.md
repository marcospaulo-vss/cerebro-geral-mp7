---
tipo: transcricao-aula
curso: Formação - Promova Web
especialista: Luiz Eduardo Oliveira Fonseca (Promovaweb)
modulo: "03. Integração N8N"
submodulo: "11 Integração das Filas do RabbitMQ com N8N (Módulo Intermediário)"
tag: "#F263"
message_id: 265
tamanho_mb: 57.36
atualizado: 2026-10-19
---

# #F263 131. Inserindo Items na Fila do RabbitMQ

- **Curso:** [[cursos/formacao-promova-web/CURSO|Formação - Promova Web (Luiz Eduardo Fonseca)]]
- **Módulo:** `03. Integração N8N` | **Submódulo:** `11 Integração das Filas do RabbitMQ com N8N (Módulo Intermediário)`
- **Tamanho do Arquivo Original:** `57.36 MB`
- **Cérebro de Referência:** [[cerebros_referencias/Luiz_Eduardo_Promovaweb/PERFIL_E_FRAMEWORKS|Dossiê Promovaweb]]
- **Voltar ao Índice:** [[cursos/formacao-promova-web/00_INDICE_FORMACAO_PROMOVA_WEB|Índice de Aulas]]

---

## ⏱️ Transcrição Detalhada com Carimbos de Tempo

[00:00 - 00:26] Olá, nesse vídeo eu vou mostrar para vocês como inserir itens na fila do Rabbit, então uma vez que você já adicionou as credenciais, já instalou o Rabbit no seu servidor, tudo certinho, a gente vai criar um workflow para poder adicionar itens na fila, então eu vou fazer um exemplo aqui para vocês, de um workflow,
[00:26 - 00:30] vou pegar aqui aquela Customer.store
[00:30 - 00:52] onde ele vai mostrar para mim aqui alguns itens, então eu vou vir aqui e vou pedir para ele retornar aqui todas as cinco pessoas desse banco de dados de exemplo do próprio N8N, muito bom ter isso daqui, ajuda bastante aqui a nossa vida para poder fazer as aulas, então ele me retorna aqui um JSON com cinco itens
[00:52 - 01:10] aqui do N8N, muito bom ter isso aqui para poder adicionar a gente aqui para poder adicionar os dados do N8N, que eu vou fazer o que eu vou criar um N8N na frente, eu vou criar um N8N, esse N8N aqui vai ser o meu modelo, então aqui eu tenho a minha tabela de clientes,
[01:10 - 01:28] tá, eu vou ter os meus clientes, e aqui eu vou ter o meu modelo, por que que eu vou ter um modelo pessoal? Eu sou obrigado a ter um modelo? Não é obrigado a ter um modelo, tá? Mas entendo o seguinte, quando você, o que tiver no modelo é o que vai ser inserido no Rabbit.
[01:28 - 01:49] Tá bom? Então, aqui por exemplo, eu posso vir aqui e deixar passar tudo do modelo diretamente para o meu Rabbit, tranquilo, né? Sem problema nenhum.
[01:49 - 01:59] Ah, Luiz, mas eu quero processar uma informação, eu quero ajustar um item que vem meio bagunçado, então eu recomendo que antes de jogar o item no Rabbit, você use aqui
[01:59 - 02:09] ou um Node Code, caso você se sinta mais confortável utilizando ele, né? Ou você use mesmo aqui um Node 7 para poder criar um campo ou outro, remover alguma informação ou outra
[02:09 - 02:19] que você não quer que alguém veja, né? Enfim. E aí sim você vai incluir aqui o Node do Rabbit, que é o Node comum, então é o Node regular, não é o Trigger ainda, tá bom?
[02:19 - 02:32] No Node regular. Aqui no Rabbit, você vai escolher a sua conta, tá bom? Você vai escolher aqui aquela conta que a gente criou na aula anterior, o modo, e aqui pessoal, é interessante uma coisa, tá?
[02:32 - 02:48] Na implementação do Rabbit com o ntn, o Rabbit simplificou nossa vida. No modelo normal do Rabbit, eu teria que ter um exchange, a mensagem chega no exchange, no exchange eu roteio essa mensagem para a fila.
[02:48 - 03:01] Esse é o modo clássico de utilizar o Rabbit MQ, tá? O ntn, ele facilitou a nossa vida praticamente eliminando essa etapa. Por quê? Porque fica um pouquinho complexo, né? Eu fico um pouquinho complexo.
[03:01 - 03:22] E outra, eu posso rotear isso no próprio ntn, eu posso colocar 4 ou 5 nodes do Rabbit ali e inserir a pessoa em 4 ou 5 filas diferentes. É o que eu faço na promovo web. Então, em teoria, eu consigo pular essa etapa do exchange. Por quê? Porque o próprio ntn é capaz de me dar esse mesmo recurso.
[03:22 - 03:32] E fica muito mais simples, né? Então, eu escolho o Q aqui, por exemplo, eu escolho a fila. A minha fila, ela se chama leads, certo? Olha só, a fila que chama leads, a gente criou, né?
[03:32 - 03:43] Eu vou digitar leads aqui. E tem uma peculiaridade aqui, que é o seguinte, ó. Send Input Data. Tá vendo esse Send Input Data? Quer dizer o quê?
[03:43 - 03:57] Quer dizer que o que tiver chegando aqui do node anterior é o que vai ser inserido na fila. Por isso que eu tenho aquele modelo ali. Porque ali você pode modelar o dado da maneira como você achar mais interessante, né?
[03:57 - 04:05] Às vezes vem muito crua a informação. Você quer fazer um pequeno ajuste de uma coisa ou outra e inserir, né? De uma vez, né?
[04:05 - 04:16] Um webhook, por exemplo. Um webhook, você acaba inserindo o cabeçalho da requisição, o bora da requisição. Sendo que às vezes não precisa. A gente já conversou já no curso de fundamentos, né?
[04:16 - 04:25] Que é interessante você trabalhar bem a informação no ntn para consumir menos recurso dele, evitar travamento, né? E fazer ele funcionar mais rápido, né? Também.
[04:26 - 04:35] Então, escolhi fila. Coloquei o nome da fila aonde eu quero inserir. Eu vou deixar aqui a opção de Send Input Data. Então, vai vir do meu modelo.
[04:35 - 04:41] E vai ser inserido. Eu tenho que colocar uma coisa aqui, pessoal. Um item a mais que é um cabeçalho.
[04:42 - 04:52] Porque como eu estou utilizando o tipo de fila Quorum, e esse tipo de fila é relativamente novo no Habit, o ntn não tem por padrão um suporte para esse tipo de fila.
[04:53 - 04:59] Então, o que eu tenho que fazer? Eu tenho que vir aqui e colocar um cabeçalho chamado xqType.
[04:59 - 05:02] Então, e aí você vai ditar Quorum.
[05:04 - 05:07] Só isso. Fez isso, ele funciona, tá?
[05:07 - 05:10] Então, eu adicionei um argumento a mais aqui. Por quê?
[05:10 - 05:13] Porque a minha fila, ela tem esse argumento aqui, ó.
[05:13 - 05:15] Olha lá, ele tem esse argumento, né?
[05:15 - 05:17] Outro ponto interessante que eu vou colocar aqui, ó.
[05:18 - 05:19] Eu vou dizer que ele é durável, né?
[05:19 - 05:24] Ó, eu vou informar que ele é um item que ele tem que sobreviver, né?
[05:25 - 05:27] Caso o meu servidor seja reiniciado.
[05:27 - 05:29] Eu não posso perder esse item da fila.
[05:30 - 05:30] Por quê, pessoal?
[05:30 - 05:34] Tem sistemas que você pode perder informação, vamos dizer assim.
[05:34 - 05:36] Se ele não notificou, não tem problema.
[05:36 - 05:37] Daqui a pouco ele notifica de novo.
[05:37 - 05:39] Vem informação, vem continuamente.
[05:40 - 05:45] Então, se eu perder um ou outro, tá dentro de uma área segura, vamos dizer assim, né?
[05:45 - 05:45] Mas tem sistema.
[05:46 - 05:49] Não, vamos supor um abruco do hotmark de novo aluno.
[05:49 - 05:55] Se eu perder ele, o aluno vai me chamar no suporte, vai gerar um transtorno, vai gerar uma satisfação do aluno.
[05:55 - 05:57] É o tipo de informação que eu não posso perder, tá?
[05:58 - 06:01] Então, sempre marca como durável e sempre coloca esse cabeçalho aqui.
[06:02 - 06:04] Até o N2N resolver isso pra gente, né?
[06:04 - 06:09] Até, quem sabe eu não desenvolvo isso aqui lá pra eles também, né?
[06:09 - 06:12] De já inserir esse tipo de fila por padrão.
[06:12 - 06:16] Porque é o padrão hoje do Habit praticamente, é esse tipo de fila quorum, né?
[06:17 - 06:21] Então, uma vez que você fez isso, assim que você rodar o seu workflow,
[06:22 - 06:26] o que tiver no Node 7 já vai ser injetado na sua fila.
[06:26 - 06:28] Você pode ver que ele é rápido, ele injeta rapidinho mesmo, né?
[06:29 - 06:34] Quando você vem aqui na sua fila, opa, aqui no overview da sua fila,
[06:34 - 06:37] ele tem uma atualização aqui de a cada 5 segundos,
[06:38 - 06:40] ele dá um refresh automático na página pra você.
[06:40 - 06:45] Então, já mostrou aqui, ó, que eu tenho 5 itens aguardando na fila, né?
[06:45 - 06:49] Então, quantas vezes você rodar isso aqui, ele vai inserir no item.
[06:50 - 06:52] Eu lembro pra vocês, pode ser um fluxo contínuo,
[06:52 - 06:54] imagina que você quer pegar informações de um banco de dados
[06:54 - 06:56] e enviar pra outro sistema.
[06:57 - 06:59] Você pode pegar do banco e jogar na sua fila do Habit.
[07:00 - 07:04] Webhooks que vêm constantemente de hotmart em época de lançamento,
[07:05 - 07:08] de carrinho abandonado, de pedido, de status de pedido,
[07:08 - 07:09] quem tem e-commerce, né?
[07:09 - 07:12] Acaba recebendo muito esse tipo de webhook.
[07:12 - 07:15] Então, conforme você for recebendo essa informação,
[07:15 - 07:18] você já vai lá e já joga direto no seu Habit, né?
[07:18 - 07:23] Então, essa aqui é a etapa mais importante, vamos dizer assim.
[07:23 - 07:26] É onde você tá realmente salvando a informação.
[07:27 - 07:29] A partir daqui, você não perde mais, né?
[07:29 - 07:31] Se eu não estivesse utilizando o Habit aqui,
[07:31 - 07:32] ou se eu enviasse esse cara pro Maltic,
[07:33 - 07:36] e o Maltic travasse, eu perdi a informação.
[07:36 - 07:37] Eu não salvei em nenhum lugar,
[07:38 - 07:39] o Maltic travou também, não salvou,
[07:39 - 07:42] e a informação ficou perdida no espaço aí, né?
[07:42 - 07:44] Aqui não, aqui ela tá na fila.
[07:44 - 07:46] Então, uma vez na fila, beleza.
[07:47 - 07:50] Ela só vai sair da fila quando eu disser que tá tudo bem,
[07:50 - 07:52] e que ela pode ser removida da fila.
[07:52 - 07:55] Enquanto isso, a informação tá ali, pendente de processamento.
[07:55 - 07:57] Ele até chama de read aqui, né?
[07:57 - 08:03] Então, esse aqui é o modo como você pode inserir itens no Habit.
[08:04 - 08:06] A dica que eu dou pra vocês aqui é a seguinte.
[08:08 - 08:12] Caso vocês façam uma inserção muito grande,
[08:12 - 08:15] Luiz, tô buscando mil itens de um banco de dados,
[08:16 - 08:18] e eu vou inserir os mil itens no Habit.
[08:19 - 08:21] Aí, pessoal, pra não sobrecarregar o seu Habit,
[08:21 - 08:24] eu recomendo que vocês utilizem, por exemplo,
[08:24 - 08:27] um Splitting Batches, né?
[08:27 - 08:28] Usa um Splitting Batches,
[08:29 - 08:31] que vai separar esse cara aí em lotes,
[08:32 - 08:34] pode ser até o padrão aqui de 10 mesmo, né?
[08:34 - 08:36] Mas, e coloca um wait aqui no meio,
[08:36 - 08:40] pra esperar pelo menos aí um segundinho
[08:40 - 08:42] pro seu Habit poder respirar.
[08:42 - 08:44] Então, você vai esperar um segundo,
[08:45 - 08:46] então ele vai pegar,
[08:46 - 08:48] aqui tem mil itens, né?
[08:49 - 08:49] Ele vai pegar,
[08:50 - 08:51] se eu colocar aqui um, por exemplo,
[08:51 - 08:53] eu consigo rodar pra que vocês vejam.
[08:54 - 08:56] Então, ele vai pegar um item,
[08:57 - 08:57] joga no Habit,
[08:58 - 08:59] ele espera um segundo,
[09:00 - 09:00] joga no Habit,
[09:01 - 09:01] espera um segundo,
[09:01 - 09:02] joga no Habit.
[09:03 - 09:05] Ah, Luiz, eu tenho 10 mil itens aqui.
[09:05 - 09:07] coloca uma fila ali de pelo menos um 100 por vez,
[09:07 - 09:09] não sobrecarrega o seu servidor.
[09:09 - 09:09] Tá, gente?
[09:09 - 09:10] Esse aqui é um,
[09:10 - 09:12] esse recurso do Splitting Batches,
[09:12 - 09:13] o principal uso dele,
[09:14 - 09:16] em conjunto aí com o Node Wait,
[09:16 - 09:18] é você dar uma desafogada em sistemas
[09:18 - 09:20] onde você tá inserindo informação,
[09:21 - 09:23] e o Habit está inserindo informação nele.
[09:23 - 09:24] Por mais que seja robusto,
[09:25 - 09:26] se você for sair nele,
[09:26 - 09:27] ele sobrecarrega, tá?
[09:27 - 09:27] Então,
[09:28 - 09:29] caso você for fazer
[09:29 - 09:31] uma inserção muito grande
[09:31 - 09:32] de reinformações no Habit,
[09:33 - 09:34] usa aqui essa técnica, tá?
[09:34 - 09:36] Coloca um Splitting Batches,
[09:36 - 09:37] coloca um Wait
[09:37 - 09:38] pra esperar um ou dois segundos,
[09:39 - 09:40] volta ali do Habit
[09:40 - 09:41] pro seu Splitting Batches,
[09:41 - 09:43] e aí você vai conseguir fazer
[09:43 - 09:45] essa inserção de uma maneira tranquila,
[09:45 - 09:47] sem sobrecarregar o seu servidor.
[09:48 - 09:49] Uma vez que a informação
[09:49 - 09:51] é inserida no Habit,
[09:51 - 09:53] ela vai ficar disponível aqui na sua fila,
[09:53 - 09:54] até você dizer
[09:54 - 09:56] que ela pode ser removida.
[09:57 - 09:57] Tá certo?
[09:58 - 09:59] Pessoal, um abraço,
[09:59 - 09:59] até mais!

---

## 📄 Transcrição Integral Contínua

Olá, nesse vídeo eu vou mostrar para vocês como inserir itens na fila do Rabbit, então uma vez que você já adicionou as credenciais, já instalou o Rabbit no seu servidor, tudo certinho, a gente vai criar um workflow para poder adicionar itens na fila, então eu vou fazer um exemplo aqui para vocês, de um workflow,
vou pegar aqui aquela Customer.store
onde ele vai mostrar para mim aqui alguns itens, então eu vou vir aqui e vou pedir para ele retornar aqui todas as cinco pessoas desse banco de dados de exemplo do próprio N8N, muito bom ter isso daqui, ajuda bastante aqui a nossa vida para poder fazer as aulas, então ele me retorna aqui um JSON com cinco itens
aqui do N8N, muito bom ter isso aqui para poder adicionar a gente aqui para poder adicionar os dados do N8N, que eu vou fazer o que eu vou criar um N8N na frente, eu vou criar um N8N, esse N8N aqui vai ser o meu modelo, então aqui eu tenho a minha tabela de clientes,
tá, eu vou ter os meus clientes, e aqui eu vou ter o meu modelo, por que que eu vou ter um modelo pessoal? Eu sou obrigado a ter um modelo? Não é obrigado a ter um modelo, tá? Mas entendo o seguinte, quando você, o que tiver no modelo é o que vai ser inserido no Rabbit.
Tá bom? Então, aqui por exemplo, eu posso vir aqui e deixar passar tudo do modelo diretamente para o meu Rabbit, tranquilo, né? Sem problema nenhum.
Ah, Luiz, mas eu quero processar uma informação, eu quero ajustar um item que vem meio bagunçado, então eu recomendo que antes de jogar o item no Rabbit, você use aqui
ou um Node Code, caso você se sinta mais confortável utilizando ele, né? Ou você use mesmo aqui um Node 7 para poder criar um campo ou outro, remover alguma informação ou outra
que você não quer que alguém veja, né? Enfim. E aí sim você vai incluir aqui o Node do Rabbit, que é o Node comum, então é o Node regular, não é o Trigger ainda, tá bom?
No Node regular. Aqui no Rabbit, você vai escolher a sua conta, tá bom? Você vai escolher aqui aquela conta que a gente criou na aula anterior, o modo, e aqui pessoal, é interessante uma coisa, tá?
Na implementação do Rabbit com o ntn, o Rabbit simplificou nossa vida. No modelo normal do Rabbit, eu teria que ter um exchange, a mensagem chega no exchange, no exchange eu roteio essa mensagem para a fila.
Esse é o modo clássico de utilizar o Rabbit MQ, tá? O ntn, ele facilitou a nossa vida praticamente eliminando essa etapa. Por quê? Porque fica um pouquinho complexo, né? Eu fico um pouquinho complexo.
E outra, eu posso rotear isso no próprio ntn, eu posso colocar 4 ou 5 nodes do Rabbit ali e inserir a pessoa em 4 ou 5 filas diferentes. É o que eu faço na promovo web. Então, em teoria, eu consigo pular essa etapa do exchange. Por quê? Porque o próprio ntn é capaz de me dar esse mesmo recurso.
E fica muito mais simples, né? Então, eu escolho o Q aqui, por exemplo, eu escolho a fila. A minha fila, ela se chama leads, certo? Olha só, a fila que chama leads, a gente criou, né?
Eu vou digitar leads aqui. E tem uma peculiaridade aqui, que é o seguinte, ó. Send Input Data. Tá vendo esse Send Input Data? Quer dizer o quê?
Quer dizer que o que tiver chegando aqui do node anterior é o que vai ser inserido na fila. Por isso que eu tenho aquele modelo ali. Porque ali você pode modelar o dado da maneira como você achar mais interessante, né?
Às vezes vem muito crua a informação. Você quer fazer um pequeno ajuste de uma coisa ou outra e inserir, né? De uma vez, né?
Um webhook, por exemplo. Um webhook, você acaba inserindo o cabeçalho da requisição, o bora da requisição. Sendo que às vezes não precisa. A gente já conversou já no curso de fundamentos, né?
Que é interessante você trabalhar bem a informação no ntn para consumir menos recurso dele, evitar travamento, né? E fazer ele funcionar mais rápido, né? Também.
Então, escolhi fila. Coloquei o nome da fila aonde eu quero inserir. Eu vou deixar aqui a opção de Send Input Data. Então, vai vir do meu modelo.
E vai ser inserido. Eu tenho que colocar uma coisa aqui, pessoal. Um item a mais que é um cabeçalho.
Porque como eu estou utilizando o tipo de fila Quorum, e esse tipo de fila é relativamente novo no Habit, o ntn não tem por padrão um suporte para esse tipo de fila.
Então, o que eu tenho que fazer? Eu tenho que vir aqui e colocar um cabeçalho chamado xqType.
Então, e aí você vai ditar Quorum.
Só isso. Fez isso, ele funciona, tá?
Então, eu adicionei um argumento a mais aqui. Por quê?
Porque a minha fila, ela tem esse argumento aqui, ó.
Olha lá, ele tem esse argumento, né?
Outro ponto interessante que eu vou colocar aqui, ó.
Eu vou dizer que ele é durável, né?
Ó, eu vou informar que ele é um item que ele tem que sobreviver, né?
Caso o meu servidor seja reiniciado.
Eu não posso perder esse item da fila.
Por quê, pessoal?
Tem sistemas que você pode perder informação, vamos dizer assim.
Se ele não notificou, não tem problema.
Daqui a pouco ele notifica de novo.
Vem informação, vem continuamente.
Então, se eu perder um ou outro, tá dentro de uma área segura, vamos dizer assim, né?
Mas tem sistema.
Não, vamos supor um abruco do hotmark de novo aluno.
Se eu perder ele, o aluno vai me chamar no suporte, vai gerar um transtorno, vai gerar uma satisfação do aluno.
É o tipo de informação que eu não posso perder, tá?
Então, sempre marca como durável e sempre coloca esse cabeçalho aqui.
Até o N2N resolver isso pra gente, né?
Até, quem sabe eu não desenvolvo isso aqui lá pra eles também, né?
De já inserir esse tipo de fila por padrão.
Porque é o padrão hoje do Habit praticamente, é esse tipo de fila quorum, né?
Então, uma vez que você fez isso, assim que você rodar o seu workflow,
o que tiver no Node 7 já vai ser injetado na sua fila.
Você pode ver que ele é rápido, ele injeta rapidinho mesmo, né?
Quando você vem aqui na sua fila, opa, aqui no overview da sua fila,
ele tem uma atualização aqui de a cada 5 segundos,
ele dá um refresh automático na página pra você.
Então, já mostrou aqui, ó, que eu tenho 5 itens aguardando na fila, né?
Então, quantas vezes você rodar isso aqui, ele vai inserir no item.
Eu lembro pra vocês, pode ser um fluxo contínuo,
imagina que você quer pegar informações de um banco de dados
e enviar pra outro sistema.
Você pode pegar do banco e jogar na sua fila do Habit.
Webhooks que vêm constantemente de hotmart em época de lançamento,
de carrinho abandonado, de pedido, de status de pedido,
quem tem e-commerce, né?
Acaba recebendo muito esse tipo de webhook.
Então, conforme você for recebendo essa informação,
você já vai lá e já joga direto no seu Habit, né?
Então, essa aqui é a etapa mais importante, vamos dizer assim.
É onde você tá realmente salvando a informação.
A partir daqui, você não perde mais, né?
Se eu não estivesse utilizando o Habit aqui,
ou se eu enviasse esse cara pro Maltic,
e o Maltic travasse, eu perdi a informação.
Eu não salvei em nenhum lugar,
o Maltic travou também, não salvou,
e a informação ficou perdida no espaço aí, né?
Aqui não, aqui ela tá na fila.
Então, uma vez na fila, beleza.
Ela só vai sair da fila quando eu disser que tá tudo bem,
e que ela pode ser removida da fila.
Enquanto isso, a informação tá ali, pendente de processamento.
Ele até chama de read aqui, né?
Então, esse aqui é o modo como você pode inserir itens no Habit.
A dica que eu dou pra vocês aqui é a seguinte.
Caso vocês façam uma inserção muito grande,
Luiz, tô buscando mil itens de um banco de dados,
e eu vou inserir os mil itens no Habit.
Aí, pessoal, pra não sobrecarregar o seu Habit,
eu recomendo que vocês utilizem, por exemplo,
um Splitting Batches, né?
Usa um Splitting Batches,
que vai separar esse cara aí em lotes,
pode ser até o padrão aqui de 10 mesmo, né?
Mas, e coloca um wait aqui no meio,
pra esperar pelo menos aí um segundinho
pro seu Habit poder respirar.
Então, você vai esperar um segundo,
então ele vai pegar,
aqui tem mil itens, né?
Ele vai pegar,
se eu colocar aqui um, por exemplo,
eu consigo rodar pra que vocês vejam.
Então, ele vai pegar um item,
joga no Habit,
ele espera um segundo,
joga no Habit,
espera um segundo,
joga no Habit.
Ah, Luiz, eu tenho 10 mil itens aqui.
coloca uma fila ali de pelo menos um 100 por vez,
não sobrecarrega o seu servidor.
Tá, gente?
Esse aqui é um,
esse recurso do Splitting Batches,
o principal uso dele,
em conjunto aí com o Node Wait,
é você dar uma desafogada em sistemas
onde você tá inserindo informação,
e o Habit está inserindo informação nele.
Por mais que seja robusto,
se você for sair nele,
ele sobrecarrega, tá?
Então,
caso você for fazer
uma inserção muito grande
de reinformações no Habit,
usa aqui essa técnica, tá?
Coloca um Splitting Batches,
coloca um Wait
pra esperar um ou dois segundos,
volta ali do Habit
pro seu Splitting Batches,
e aí você vai conseguir fazer
essa inserção de uma maneira tranquila,
sem sobrecarregar o seu servidor.
Uma vez que a informação
é inserida no Habit,
ela vai ficar disponível aqui na sua fila,
até você dizer
que ela pode ser removida.
Tá certo?
Pessoal, um abraço,
até mais!
