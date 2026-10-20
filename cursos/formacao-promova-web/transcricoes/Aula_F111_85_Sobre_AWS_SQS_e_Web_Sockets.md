---
tipo: transcricao-aula
curso: Formação - Promova Web
especialista: Luiz Eduardo Oliveira Fonseca (Promovaweb)
modulo: "02. Setup das Aplicações"
submodulo: "7. Setup Evolution API 2"
tag: "#F111"
message_id: 113
tamanho_mb: 46.12
atualizado: 2026-10-19
---

# #F111 85. Sobre AWS SQS e Web Sockets

- **Curso:** [[cursos/formacao-promova-web/CURSO|Formação - Promova Web (Luiz Eduardo Fonseca)]]
- **Módulo:** `02. Setup das Aplicações` | **Submódulo:** `7. Setup Evolution API 2`
- **Tamanho do Arquivo Original:** `46.12 MB`
- **Cérebro de Referência:** [[cerebros_referencias/Luiz_Eduardo_Promovaweb/PERFIL_E_FRAMEWORKS|Dossiê Promovaweb]]
- **Voltar ao Índice:** [[cursos/formacao-promova-web/00_INDICE_FORMACAO_PROMOVA_WEB|Índice de Aulas]]

---

## ⏱️ Transcrição Detalhada com Carimbos de Tempo

[00:00 - 00:16] Pessoal, além do Rabbit, do Webhook, que vamos colocar ali também que nem todo mundo vai usar, mas tem dois aqui que eu acredito que a maioria não vai usar mesmo e é bom explicar para vocês o que eles fazem, mesmo que vocês não vão usar no dia a dia.
[00:16 - 00:26] O primeiro aqui, pessoal, é o SQS. O SQS é um serviço da Amazon, que é o Simple QS Service, né? Tudo na Amazon, o primeiro S é de Simple.
[00:27 - 00:39] Então, ele é como se fosse um Rabbit, ele é um sistema de fila, só que ele é um sistema de fila da Amazon, no modelo Amazon DC, tudo na Amazon é um pouco mais complicado, apesar de ele colocar o Simple no nome ali, né?
[00:39 - 00:45] Então, no nosso dia a dia aqui, para trabalhar com o NHN, por exemplo, o SQS não tem um trigger.
[00:46 - 00:52] Então, pelo NHN, eu consigo salvar um item no SQS, mas eu não consigo buscar um item do SQS.
[00:52 - 00:56] Existe um community node que faz isso, mas é uma outra história.
[00:56 - 01:03] Mas, por ele não ser nativo no NHN, então eu optei, né, há alguns anos atrás, por utilizar o Rabbit, né?
[01:03 - 01:07] E eu, com certeza, gostaria de utilizar o SQS para fazer isso daqui.
[01:07 - 01:17] Para ter uma ideia pessoal de custo, o SQS te dá um milhão de itens na fila de graça por mês, e os próximos 10 milhões você paga um dólar ou um milhão.
[01:18 - 01:21] Então, você pode usar demais aqui, talvez você nem pague ele.
[01:21 - 01:27] E é um serviço na nuvem, você simplesmente usa, ele aguenta uma carga tremenda de trabalho, gigante mesmo, né?
[01:27 - 01:36] Tem algumas regras bem interessantes de quantidade de vezes que você pode buscar um item, tempo de vida do item, enfim, ele é bem interessante.
[01:36 - 01:39] Mas, vamos colocar ele como um item avançado.
[01:39 - 01:45] Quem sabe o NHN lança um trigger do SQS para que a gente não tenha que usar o community node?
[01:46 - 01:47] Porque o community node lá é por Chrome, né?
[01:47 - 01:48] Não é legal.
[01:49 - 01:52] Mas, se um dia aparecer, a gente vai usar ele.
[01:52 - 01:55] Mas, para quem desenvolve o sistema, ele é muito bom.
[01:55 - 01:59] Aqui na promo web, eu uso o SQS para algumas tarefas, né?
[01:59 - 02:02] Porque por a fila dele aguentar uma carga muito grande de acesso.
[02:02 - 02:07] Então, para a Evolution aqui, eu acho que o Davis colocou muito mais, porque ele deve usar em alguma coisa,
[02:08 - 02:11] ou algum cliente grande deve querer utilizar isso aí.
[02:11 - 02:15] Então, tudo que seria enviado pelo Habit, tudo que seria enviado pelo Webhook,
[02:15 - 02:21] nesse caso aqui, vai ser enviado para um SQS, para uma fila do SQS.
[02:21 - 02:23] Então, de novo, né pessoal?
[02:23 - 02:27] É uma questão aí de uso dele, eu acredito, tá?
[02:27 - 02:31] Então, por padrão aqui, ele vem desabilitado, tá?
[02:31 - 02:33] E também temos aqui o Websocket.
[02:34 - 02:37] O Websocket também, muito específico, né?
[02:37 - 02:37] Isso daqui.
[02:38 - 02:42] Eu acho legal o Websocket, talvez, para quem for utilizar algum tipo de SaaS,
[02:42 - 02:43] quem for montar um chat, por exemplo.
[02:44 - 02:45] Vamos pegar o Evolution, né?
[02:45 - 02:49] O Evolution, o ChatWoot tem o Websocket, o NHN tem o Websocket,
[02:50 - 02:51] que basicamente é assim.
[02:51 - 02:56] Ele deixa você trabalhar em tempo real, com as coisas rodando no front-end, não no back-end.
[02:57 - 03:01] Então, por exemplo, chegou uma mensagem, uma nova mensagem no WhatsApp.
[03:01 - 03:05] O meu sistema aqui, vamos imaginar que eu montei um chat aqui para mim.
[03:06 - 03:08] O meu sistema não tem que ficar toda hora indo buscar no back-end,
[03:09 - 03:10] se chegou uma nova mensagem.
[03:11 - 03:13] O meu sistema fica parado, ouvindo um Websocket.
[03:14 - 03:16] Ou seja, assim que chegar uma mensagem nele,
[03:16 - 03:19] ele vai executar uma rotina para mim, para poder exibir essa mensagem na tela.
[03:19 - 03:22] Então, ele fica uma conexão o tempo inteiro aberta.
[03:22 - 03:26] Assim que chegar uma mensagem, essa mensagem é encaminhada para um Websocket,
[03:27 - 03:29] que vai exibir isso aí na tela, sem passar por back-end nenhum.
[03:30 - 03:31] Tudo acontece no front.
[03:31 - 03:34] Então, é uma maneira que se criou ao longo dos anos
[03:34 - 03:37] para você dar mais agilidade para o sistema
[03:37 - 03:39] e para que você possa ter coisa em tempo real.
[03:39 - 03:42] Então, quem assiste, por exemplo, futebol aqui na Globo,
[03:42 - 03:45] no site da Globo, ou alguma casa de esporte,
[03:45 - 03:48] você vê lá que em tempo real, sem recarregar a página,
[03:48 - 03:50] vai mudando algumas coisas na tela.
[03:50 - 03:52] Aquilo ali é um Websocket, com certeza.
[03:52 - 03:54] Chegou para o Websocket uma informação do placar,
[03:54 - 03:57] ele foi lá e atualizou só aquele numerozinho ali da tela.
[03:58 - 04:01] Então, na Evolution, eu acredito que seja muito por isso,
[04:01 - 04:05] para que vocês possam configurar sistemas que vão funcionar em tempo real.
[04:06 - 04:09] Mas no nosso dia a dia aqui, nesse universo do OpenSearch,
[04:09 - 04:11] eu acho que nenhum vai trabalhar com isso aí dessa maneira.
[04:11 - 04:14] O ChatWoot, por mais que ele tenha o Websocket, é assim.
[04:15 - 04:18] A Evolution manda para o back-end do ChatWoot,
[04:18 - 04:20] o back-end do ChatWoot põe no Websocket
[04:20 - 04:22] para que ele apareça para você na tela ali.
[04:23 - 04:25] Então, é para você ver como é que é legal a programação, né?
[04:25 - 04:26] A coisa dá várias voltas.
[04:26 - 04:28] Isso aí em milésimos de segundo
[04:28 - 04:29] para poder aparecer para você na tela ali, sabe?
[04:30 - 04:31] Então, de novo, tá?
[04:31 - 04:34] São dois recursos que existem, estão aqui,
[04:34 - 04:37] mas são totalmente fora da nossa realidade,
[04:37 - 04:40] do nosso uso aqui do dia a dia com a Evolution.

---

## 📄 Transcrição Integral Contínua

Pessoal, além do Rabbit, do Webhook, que vamos colocar ali também que nem todo mundo vai usar, mas tem dois aqui que eu acredito que a maioria não vai usar mesmo e é bom explicar para vocês o que eles fazem, mesmo que vocês não vão usar no dia a dia.
O primeiro aqui, pessoal, é o SQS. O SQS é um serviço da Amazon, que é o Simple QS Service, né? Tudo na Amazon, o primeiro S é de Simple.
Então, ele é como se fosse um Rabbit, ele é um sistema de fila, só que ele é um sistema de fila da Amazon, no modelo Amazon DC, tudo na Amazon é um pouco mais complicado, apesar de ele colocar o Simple no nome ali, né?
Então, no nosso dia a dia aqui, para trabalhar com o NHN, por exemplo, o SQS não tem um trigger.
Então, pelo NHN, eu consigo salvar um item no SQS, mas eu não consigo buscar um item do SQS.
Existe um community node que faz isso, mas é uma outra história.
Mas, por ele não ser nativo no NHN, então eu optei, né, há alguns anos atrás, por utilizar o Rabbit, né?
E eu, com certeza, gostaria de utilizar o SQS para fazer isso daqui.
Para ter uma ideia pessoal de custo, o SQS te dá um milhão de itens na fila de graça por mês, e os próximos 10 milhões você paga um dólar ou um milhão.
Então, você pode usar demais aqui, talvez você nem pague ele.
E é um serviço na nuvem, você simplesmente usa, ele aguenta uma carga tremenda de trabalho, gigante mesmo, né?
Tem algumas regras bem interessantes de quantidade de vezes que você pode buscar um item, tempo de vida do item, enfim, ele é bem interessante.
Mas, vamos colocar ele como um item avançado.
Quem sabe o NHN lança um trigger do SQS para que a gente não tenha que usar o community node?
Porque o community node lá é por Chrome, né?
Não é legal.
Mas, se um dia aparecer, a gente vai usar ele.
Mas, para quem desenvolve o sistema, ele é muito bom.
Aqui na promo web, eu uso o SQS para algumas tarefas, né?
Porque por a fila dele aguentar uma carga muito grande de acesso.
Então, para a Evolution aqui, eu acho que o Davis colocou muito mais, porque ele deve usar em alguma coisa,
ou algum cliente grande deve querer utilizar isso aí.
Então, tudo que seria enviado pelo Habit, tudo que seria enviado pelo Webhook,
nesse caso aqui, vai ser enviado para um SQS, para uma fila do SQS.
Então, de novo, né pessoal?
É uma questão aí de uso dele, eu acredito, tá?
Então, por padrão aqui, ele vem desabilitado, tá?
E também temos aqui o Websocket.
O Websocket também, muito específico, né?
Isso daqui.
Eu acho legal o Websocket, talvez, para quem for utilizar algum tipo de SaaS,
quem for montar um chat, por exemplo.
Vamos pegar o Evolution, né?
O Evolution, o ChatWoot tem o Websocket, o NHN tem o Websocket,
que basicamente é assim.
Ele deixa você trabalhar em tempo real, com as coisas rodando no front-end, não no back-end.
Então, por exemplo, chegou uma mensagem, uma nova mensagem no WhatsApp.
O meu sistema aqui, vamos imaginar que eu montei um chat aqui para mim.
O meu sistema não tem que ficar toda hora indo buscar no back-end,
se chegou uma nova mensagem.
O meu sistema fica parado, ouvindo um Websocket.
Ou seja, assim que chegar uma mensagem nele,
ele vai executar uma rotina para mim, para poder exibir essa mensagem na tela.
Então, ele fica uma conexão o tempo inteiro aberta.
Assim que chegar uma mensagem, essa mensagem é encaminhada para um Websocket,
que vai exibir isso aí na tela, sem passar por back-end nenhum.
Tudo acontece no front.
Então, é uma maneira que se criou ao longo dos anos
para você dar mais agilidade para o sistema
e para que você possa ter coisa em tempo real.
Então, quem assiste, por exemplo, futebol aqui na Globo,
no site da Globo, ou alguma casa de esporte,
você vê lá que em tempo real, sem recarregar a página,
vai mudando algumas coisas na tela.
Aquilo ali é um Websocket, com certeza.
Chegou para o Websocket uma informação do placar,
ele foi lá e atualizou só aquele numerozinho ali da tela.
Então, na Evolution, eu acredito que seja muito por isso,
para que vocês possam configurar sistemas que vão funcionar em tempo real.
Mas no nosso dia a dia aqui, nesse universo do OpenSearch,
eu acho que nenhum vai trabalhar com isso aí dessa maneira.
O ChatWoot, por mais que ele tenha o Websocket, é assim.
A Evolution manda para o back-end do ChatWoot,
o back-end do ChatWoot põe no Websocket
para que ele apareça para você na tela ali.
Então, é para você ver como é que é legal a programação, né?
A coisa dá várias voltas.
Isso aí em milésimos de segundo
para poder aparecer para você na tela ali, sabe?
Então, de novo, tá?
São dois recursos que existem, estão aqui,
mas são totalmente fora da nossa realidade,
do nosso uso aqui do dia a dia com a Evolution.
