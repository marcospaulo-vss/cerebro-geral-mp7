---
tipo: transcricao-aula
curso: Formação - Promova Web
especialista: Luiz Eduardo Oliveira Fonseca (Promovaweb)
modulo: "03. Integração N8N"
submodulo: "3 Fundamentos dos Core Nodes do N8N (Módulo Básico)"
tag: "#F166"
message_id: 168
tamanho_mb: 38.67
atualizado: 2026-10-19
---

# #F166 26. Gerando Erros com o node Stop and Error

- **Curso:** [[cursos/formacao-promova-web/CURSO|Formação - Promova Web (Luiz Eduardo Fonseca)]]
- **Módulo:** `03. Integração N8N` | **Submódulo:** `3 Fundamentos dos Core Nodes do N8N (Módulo Básico)`
- **Tamanho do Arquivo Original:** `38.67 MB`
- **Cérebro de Referência:** [[cerebros_referencias/Luiz_Eduardo_Promovaweb/PERFIL_E_FRAMEWORKS|Dossiê Promovaweb]]
- **Voltar ao Índice:** [[cursos/formacao-promova-web/00_INDICE_FORMACAO_PROMOVA_WEB|Índice de Aulas]]

---

## ⏱️ Transcrição Detalhada com Carimbos de Tempo

[00:00 - 00:17] Pessoal, tem algumas situações no N8N que vocês vão ter que tomar uma decisão nele, de design aqui na hora de montar o seu workflow, se vocês querem continuar ou não a execução.
[00:18 - 00:37] Então vamos dizer assim, tem erros que acontecem externos, então você foi chamar uma API e a API está fora do ar, você foi chamar um sistema de validação e não tinha crédito, então tudo isso acontece e erro e o padrão do N8N é, aconteceu erro, acabou, parou de rodar o seu workflow.
[00:37 - 00:50] Só que existem situações pessoal que são erros mais lógicos, então não é um erro mesmo assim, um erro que vai ficar vermelhinho ali o node, mas que para você é importante que ele pare naquele momento.
[00:51 - 01:06] Eu fiz aqui um teste, eu vou deixar para vocês aqui só para vocês entendam esse conceito que é o seguinte, eu tenho aqui, eu coloquei um node qualquer aqui de teste e eu peguei aqui o valor do frete,
[01:06 - 01:14] Então eu tenho que ter frete para alguém, vamos supor, na minha loja aqui não tem frete grátis, e por algum motivo o valor do frete veio zerado.
[01:15 - 01:30] Eu não quero enviar notificação de novo pedido, eu não quero nem gerar lá uma ordem de entrega, eu não quero movimentar o meu estoque, porque eu já identifiquei que tem um problema nesse pedido, então eu quero parar esse workflow aqui.
[01:31 - 01:43] Então, o que eu vou fazer? O NHN tem essa opção aqui, no meu caso aqui eu fiz um simples if de verificar o valor do frete, se o valor do frete for maior do que zero, está tudo certo.
[01:44 - 01:47] No meu caso aqui o valor do frete é igual a zero, então está errado.
[01:47 - 01:58] Eu vou vir aqui, eu vou usar esse node que é o stop and error, então eu vou causar um erro no NHN, esse workflow meu vai rodar, vai ficar marcado como erro aqui.
[01:59 - 02:06] Então, você pode vir aqui inclusive nesse node e escrever uma mensagem, frete zerado em um pedido, dando um alerta aqui.
[02:07 - 02:15] Então, você pode vir aqui e fazer essa... você pode parar o seu workflow acusando um erro.
[02:15 - 02:18] Então, na hora que você for olhar a sua lista de execução, você vai ver que tem um erro ali.
[02:19 - 02:21] Por que é importante fazer isso, pessoal?
[02:21 - 02:25] Porque visualmente é importante você saber que tem um erro acontecendo.
[02:25 - 02:33] Eu poderia fazer um if aqui e, sei lá, eu poderia usar aqui em algum outro node e ninguém não quer saber que teve esse pedido com frete zerado.
[02:34 - 02:37] Mas eu vim aqui explicitamente e coloquei esse stop and error.
[02:38 - 02:42] Futuramente no curso a gente vai ter uma aula de tratamento de erro do NHN e a gente vai explorar mais isso daqui.
[02:43 - 02:45] Mas eu aconselho, pessoal, que vocês usem esse node.
[02:46 - 02:49] Tem muita gente que não gosta e fala assim, Luiz, dá susto ao usuário.
[02:49 - 02:53] Pessoal, o usuário assustado ele faz menos bobeira, tá?
[02:54 - 02:56] Então, assim, é melhor que fique muito claro.
[02:57 - 02:59] Olha, eu tratei aqui uma informação que é crítica.
[03:00 - 03:06] Não passou no meu teste, eu vou vir aqui, eu vou explicitamente falar, ó, para e gera erro.
[03:06 - 03:09] Isso aqui, pessoal, fica muito mais organizado o seu workflow.
[03:09 - 03:10] Fica muito mais profissional.
[03:11 - 03:15] De novo, pessoal, sempre vocês têm que pensar na entrega.
[03:15 - 03:16] Isso aqui enriquece a entrega.
[03:17 - 03:25] Não sei se vocês aqui, alguém de vocês aqui tem algum líder técnico, trabalha numa empresa que tem um gerente, tem algum cargo que vai ficar observando isso daqui.
[03:26 - 03:26] Isso aqui é importante.
[03:26 - 03:30] Na programação, pessoal, a gente usa o Outroll para lançar a exceção.
[03:30 - 03:33] Uma coisa está meio estranha, eu vou lançar uma exceção, eu vou parar.
[03:34 - 03:35] Eu vou gerar um erro e vou parar.
[03:35 - 03:42] Então, no NHN, vocês também podem utilizar essa mesma técnica de falar assim, ó, Luiz, eu tenho que fazer umas verificações importantes aqui.
[03:43 - 03:45] E se não passar, eu tenho que parar.
[03:45 - 03:48] Eu vou na Evolution verificar se o número do cara tem um WhatsApp.
[03:49 - 03:53] Se a Evolution falar para mim que o número do cara não tem um WhatsApp, eu vou gerar um erro.
[03:54 - 03:55] Número do WhatsApp inexistente.
[03:56 - 04:00] Esse meu workflow, ele não terminou ok, ele terminou com um erro.
[04:00 - 04:02] Então, eu tenho que saber disso, tá gente?
[04:02 - 04:05] Não sei se tem alguém que vai verificar os seus workflows com erro.
[04:06 - 04:06] De novo, né?
[04:07 - 04:09] Vai muito do seu processo aí, tá gente?
[04:09 - 04:16] Mas eu recomendo que se você identificou um erro, se você fez uma validação e algo não passou para validação,
[04:17 - 04:20] usa o Stopping Error, vem aqui e escreve o que foi que você encontrou.
[04:20 - 04:22] O token está errado.
[04:22 - 04:26] O Hotmart mandou um token errado para mim, tá?
[04:26 - 04:27] Então, vem aqui e escreve.
[04:28 - 04:31] Olha, fiz uma validação lógica aqui e não passou.
[04:31 - 04:35] Porque eu falei para vocês, pessoal, tem o erro do próprio Node, o erro da própria integração.
[04:36 - 04:37] Isso aí o Anetine faz sozinho para vocês.
[04:37 - 04:40] Vai sempre parar de rodar ali, ele faz sozinho.
[04:40 - 04:43] Mas aqui não, aqui é você que está validando os seus dados,
[04:43 - 04:46] você está olhando muito mais a fundo para o seu workflow.
[04:46 - 04:51] Luiz, cara, esse pedido aqui com frete zerado gera um problemão para a gente, cara.
[04:52 - 04:54] Não pode ir para frente isso daqui.
[04:55 - 04:59] A equipe de suporte vai entrar em contato com ele, então eu não posso gerar notificação para ele.
[05:00 - 05:04] Eu não posso gerar nenhum tipo de alerta, nenhum tipo de movimentação do estoque.
[05:04 - 05:06] É uma regra de negócio aqui que eu não posso mexer.
[05:07 - 05:07] Stopping Error.
[05:08 - 05:09] Então, vem aqui para o workflow.
[05:10 - 05:13] Então, pessoal, de novo, isso aqui que separa o profissional da galera.
[05:14 - 05:14] Entendeu, pessoal?
[05:14 - 05:18] Quem tem esse cuidado de perguntar para o cliente.
[05:18 - 05:19] Isso aqui é crítico para você?
[05:20 - 05:22] Cara, isso aí é crítico para mim.
[05:22 - 05:24] Então, eu vou fazer o workflow parar aqui.
[05:24 - 05:30] Porque já pensou se eu mando para o cara que o seu pedido foi recebido e eu sei que o pedido dele tem informação errada?
[05:31 - 05:34] Já pensou se eu falo assim, ó, o seu pedido já foi recebido?
[05:34 - 05:36] Vamos supor que o cara já pagou tudo.
[05:37 - 05:39] Então, a equipe de suporte, que se vira.
[05:39 - 05:40] Vou empurrar o problema lá para o suporte.
[05:40 - 05:42] Eu não vou aumentar o problema, tá, gente?
[05:43 - 05:45] Tem muita situação que vocês têm que fazer isso daqui.
[05:46 - 05:52] E aqui, pessoal, é a maneira que você tem de, no próprio NHN, informar para ele que algo está errado, tá?
[05:52 - 05:55] Informar para alguém que vai vir aqui olhar isso daqui que algo está errado.
[05:56 - 05:58] Ou simplesmente gerar esse report.
[05:58 - 06:01] Olha, rodei ali, cara, algumas coisas não ficaram ok.
[06:01 - 06:06] Na estatística está mostrando que, no geral, rodou mais workflows com sucesso do que com erro.
[06:06 - 06:09] Mas você veio aqui explicitamente também gerou erro, tá, gente?
[06:09 - 06:13] É muito, muito, muito importante vocês fazerem isso.
[06:13 - 06:16] Fica mais conforme, fica mais padronizado, né?
[06:17 - 06:20] Vocês têm ali um grau de controle maior.
[06:20 - 06:23] Porque você falou, é o tipo de coisa que passa batido, né?
[06:23 - 06:24] Passa batido.
[06:24 - 06:27] Eu poderia, muito bem, pessoal, eu vim aqui, ó, e não ter esse cara.
[06:27 - 06:28] Não ter esse cara.
[06:28 - 06:31] Então, eu vim aqui, ó, o pedido, o frete é maior que zero?
[06:32 - 06:32] Não.
[06:32 - 06:33] Então, deixa quieto.
[06:33 - 06:39] Mas eu falo para vocês, será que essa é a regra de negócio melhor para o meu cliente?
[06:40 - 06:43] Não, eu vou vir aqui e vou falar, ó, cara, fiz uma validação aqui, ó, vai gerar um erro.
[06:43 - 06:44] Ele vai alertar a gente.
[06:45 - 06:46] Vai alertar a gente que tem coisa errada.
[06:47 - 06:49] Tá, então, pessoal, muito importante fazer isso.
[06:50 - 06:53] O NHN tem esse node aqui, ele não está aqui à toa.
[06:54 - 06:59] É para você utilizar, para você pegar ele e aplicar ele no seu dia a dia.
[06:59 - 07:04] Que eu tenho certeza que vai ajudar muito você a enriquecer, a crescer profissionalmente.
[07:04 - 07:04] De novo, né?
[07:04 - 07:06] Uma visão mais de programador para as coisas.
[07:07 - 07:12] Para que você tenha essa visão mais séria, mais aprofundada dos problemas do seu cliente.
[07:12 - 07:16] Em muitos casos, pessoal, não é o NHN que vai gerar esse erro.
[07:16 - 07:17] É uma regra de negócio.
[07:17 - 07:21] Vocês têm que estar atentos às regras de negócio dos seus clientes.
[07:21 - 07:25] Então, fica atento aí e usem esse node.

---

## 📄 Transcrição Integral Contínua

Pessoal, tem algumas situações no N8N que vocês vão ter que tomar uma decisão nele, de design aqui na hora de montar o seu workflow, se vocês querem continuar ou não a execução.
Então vamos dizer assim, tem erros que acontecem externos, então você foi chamar uma API e a API está fora do ar, você foi chamar um sistema de validação e não tinha crédito, então tudo isso acontece e erro e o padrão do N8N é, aconteceu erro, acabou, parou de rodar o seu workflow.
Só que existem situações pessoal que são erros mais lógicos, então não é um erro mesmo assim, um erro que vai ficar vermelhinho ali o node, mas que para você é importante que ele pare naquele momento.
Eu fiz aqui um teste, eu vou deixar para vocês aqui só para vocês entendam esse conceito que é o seguinte, eu tenho aqui, eu coloquei um node qualquer aqui de teste e eu peguei aqui o valor do frete,
Então eu tenho que ter frete para alguém, vamos supor, na minha loja aqui não tem frete grátis, e por algum motivo o valor do frete veio zerado.
Eu não quero enviar notificação de novo pedido, eu não quero nem gerar lá uma ordem de entrega, eu não quero movimentar o meu estoque, porque eu já identifiquei que tem um problema nesse pedido, então eu quero parar esse workflow aqui.
Então, o que eu vou fazer? O NHN tem essa opção aqui, no meu caso aqui eu fiz um simples if de verificar o valor do frete, se o valor do frete for maior do que zero, está tudo certo.
No meu caso aqui o valor do frete é igual a zero, então está errado.
Eu vou vir aqui, eu vou usar esse node que é o stop and error, então eu vou causar um erro no NHN, esse workflow meu vai rodar, vai ficar marcado como erro aqui.
Então, você pode vir aqui inclusive nesse node e escrever uma mensagem, frete zerado em um pedido, dando um alerta aqui.
Então, você pode vir aqui e fazer essa... você pode parar o seu workflow acusando um erro.
Então, na hora que você for olhar a sua lista de execução, você vai ver que tem um erro ali.
Por que é importante fazer isso, pessoal?
Porque visualmente é importante você saber que tem um erro acontecendo.
Eu poderia fazer um if aqui e, sei lá, eu poderia usar aqui em algum outro node e ninguém não quer saber que teve esse pedido com frete zerado.
Mas eu vim aqui explicitamente e coloquei esse stop and error.
Futuramente no curso a gente vai ter uma aula de tratamento de erro do NHN e a gente vai explorar mais isso daqui.
Mas eu aconselho, pessoal, que vocês usem esse node.
Tem muita gente que não gosta e fala assim, Luiz, dá susto ao usuário.
Pessoal, o usuário assustado ele faz menos bobeira, tá?
Então, assim, é melhor que fique muito claro.
Olha, eu tratei aqui uma informação que é crítica.
Não passou no meu teste, eu vou vir aqui, eu vou explicitamente falar, ó, para e gera erro.
Isso aqui, pessoal, fica muito mais organizado o seu workflow.
Fica muito mais profissional.
De novo, pessoal, sempre vocês têm que pensar na entrega.
Isso aqui enriquece a entrega.
Não sei se vocês aqui, alguém de vocês aqui tem algum líder técnico, trabalha numa empresa que tem um gerente, tem algum cargo que vai ficar observando isso daqui.
Isso aqui é importante.
Na programação, pessoal, a gente usa o Outroll para lançar a exceção.
Uma coisa está meio estranha, eu vou lançar uma exceção, eu vou parar.
Eu vou gerar um erro e vou parar.
Então, no NHN, vocês também podem utilizar essa mesma técnica de falar assim, ó, Luiz, eu tenho que fazer umas verificações importantes aqui.
E se não passar, eu tenho que parar.
Eu vou na Evolution verificar se o número do cara tem um WhatsApp.
Se a Evolution falar para mim que o número do cara não tem um WhatsApp, eu vou gerar um erro.
Número do WhatsApp inexistente.
Esse meu workflow, ele não terminou ok, ele terminou com um erro.
Então, eu tenho que saber disso, tá gente?
Não sei se tem alguém que vai verificar os seus workflows com erro.
De novo, né?
Vai muito do seu processo aí, tá gente?
Mas eu recomendo que se você identificou um erro, se você fez uma validação e algo não passou para validação,
usa o Stopping Error, vem aqui e escreve o que foi que você encontrou.
O token está errado.
O Hotmart mandou um token errado para mim, tá?
Então, vem aqui e escreve.
Olha, fiz uma validação lógica aqui e não passou.
Porque eu falei para vocês, pessoal, tem o erro do próprio Node, o erro da própria integração.
Isso aí o Anetine faz sozinho para vocês.
Vai sempre parar de rodar ali, ele faz sozinho.
Mas aqui não, aqui é você que está validando os seus dados,
você está olhando muito mais a fundo para o seu workflow.
Luiz, cara, esse pedido aqui com frete zerado gera um problemão para a gente, cara.
Não pode ir para frente isso daqui.
A equipe de suporte vai entrar em contato com ele, então eu não posso gerar notificação para ele.
Eu não posso gerar nenhum tipo de alerta, nenhum tipo de movimentação do estoque.
É uma regra de negócio aqui que eu não posso mexer.
Stopping Error.
Então, vem aqui para o workflow.
Então, pessoal, de novo, isso aqui que separa o profissional da galera.
Entendeu, pessoal?
Quem tem esse cuidado de perguntar para o cliente.
Isso aqui é crítico para você?
Cara, isso aí é crítico para mim.
Então, eu vou fazer o workflow parar aqui.
Porque já pensou se eu mando para o cara que o seu pedido foi recebido e eu sei que o pedido dele tem informação errada?
Já pensou se eu falo assim, ó, o seu pedido já foi recebido?
Vamos supor que o cara já pagou tudo.
Então, a equipe de suporte, que se vira.
Vou empurrar o problema lá para o suporte.
Eu não vou aumentar o problema, tá, gente?
Tem muita situação que vocês têm que fazer isso daqui.
E aqui, pessoal, é a maneira que você tem de, no próprio NHN, informar para ele que algo está errado, tá?
Informar para alguém que vai vir aqui olhar isso daqui que algo está errado.
Ou simplesmente gerar esse report.
Olha, rodei ali, cara, algumas coisas não ficaram ok.
Na estatística está mostrando que, no geral, rodou mais workflows com sucesso do que com erro.
Mas você veio aqui explicitamente também gerou erro, tá, gente?
É muito, muito, muito importante vocês fazerem isso.
Fica mais conforme, fica mais padronizado, né?
Vocês têm ali um grau de controle maior.
Porque você falou, é o tipo de coisa que passa batido, né?
Passa batido.
Eu poderia, muito bem, pessoal, eu vim aqui, ó, e não ter esse cara.
Não ter esse cara.
Então, eu vim aqui, ó, o pedido, o frete é maior que zero?
Não.
Então, deixa quieto.
Mas eu falo para vocês, será que essa é a regra de negócio melhor para o meu cliente?
Não, eu vou vir aqui e vou falar, ó, cara, fiz uma validação aqui, ó, vai gerar um erro.
Ele vai alertar a gente.
Vai alertar a gente que tem coisa errada.
Tá, então, pessoal, muito importante fazer isso.
O NHN tem esse node aqui, ele não está aqui à toa.
É para você utilizar, para você pegar ele e aplicar ele no seu dia a dia.
Que eu tenho certeza que vai ajudar muito você a enriquecer, a crescer profissionalmente.
De novo, né?
Uma visão mais de programador para as coisas.
Para que você tenha essa visão mais séria, mais aprofundada dos problemas do seu cliente.
Em muitos casos, pessoal, não é o NHN que vai gerar esse erro.
É uma regra de negócio.
Vocês têm que estar atentos às regras de negócio dos seus clientes.
Então, fica atento aí e usem esse node.
