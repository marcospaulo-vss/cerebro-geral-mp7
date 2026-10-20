---
tipo: transcricao-aula
curso: Formação - Promova Web
especialista: Luiz Eduardo Oliveira Fonseca (Promovaweb)
modulo: "03. Integração N8N"
submodulo: "3 Fundamentos dos Core Nodes do N8N (Módulo Básico)"
tag: "#F159"
message_id: 161
tamanho_mb: 64.0
atualizado: 2026-10-19
---

# #F159 19. Estruturas Condicionais com Switch

- **Curso:** [[cursos/formacao-promova-web/CURSO|Formação - Promova Web (Luiz Eduardo Fonseca)]]
- **Módulo:** `03. Integração N8N` | **Submódulo:** `3 Fundamentos dos Core Nodes do N8N (Módulo Básico)`
- **Tamanho do Arquivo Original:** `64.0 MB`
- **Cérebro de Referência:** [[cerebros_referencias/Luiz_Eduardo_Promovaweb/PERFIL_E_FRAMEWORKS|Dossiê Promovaweb]]
- **Voltar ao Índice:** [[cursos/formacao-promova-web/00_INDICE_FORMACAO_PROMOVA_WEB|Índice de Aulas]]

---

## ⏱️ Transcrição Detalhada com Carimbos de Tempo

[00:00 - 00:16] Pessoal, além da estrutura do IF que a gente viu na aula anterior, existe uma outra estrutura aqui de condicional, que é o Switch.
[00:16 - 00:24] O Node Switch, ele já existe no NetChain há muito tempo, só que no ano passado o NetChain criou ali o Switch V2.
[00:25 - 00:29] E aí ele ficou bom, porque eu posso criar infinitos itens nele, tá?
[00:30 - 00:31] Então aqui nesse exemplo, eu vou fazer para vocês verem.
[00:32 - 00:35] O IF, ele vai fazer uma verificação muito simples.
[00:35 - 00:36] É sim ou é não?
[00:37 - 00:40] Então o IF, ele faz essa verificação.
[00:40 - 00:45] Às vezes, pessoal, na programação a gente usa isso, mas não é um negócio muito legal de utilizar.
[00:45 - 00:49] E aqui também a gente acaba utilizando o que a gente chama de IF encadeado.
[00:50 - 00:55] Então aqui, por exemplo, para vocês entenderem o que é um IF encadeado e por que o Switch é a melhor opção,
[00:56 - 00:58] eu quero fazer uma verificação simples aqui.
[00:58 - 01:00] Eu tenho esse campo que é o Country.
[01:01 - 01:08] Então, de acordo com o país da pessoa, eu quero continuar o meu workflow para um caminho diferente.
[01:09 - 01:11] Então aqui, por exemplo, olha que legal, pessoal.
[01:11 - 01:14] Está entrando aqui o Lead.
[01:14 - 01:17] Então você vai ter esse Value 1 aqui.
[01:18 - 01:19] Eu vou arrastar um campo para cá.
[01:19 - 01:21] Então no meu caso, eu arrastei o campo Country.
[01:21 - 01:26] E aqui embaixo, você vai criar o que ele chama de Routing Roles.
[01:26 - 01:31] Eu vou criar um outro Switch para vocês verem aqui do zero, para ficar mais fácil para vocês entenderem.
[01:31 - 01:34] Eu vou deixar esse na aula para vocês, para vocês verem o exemplo completo.
[01:34 - 01:40] Mas eu vou montar para vocês aqui um outro, aqui embaixo, só para vocês entenderem como que ele funciona.
[01:40 - 01:43] Então ele vem aqui, vou vir aqui, vou colocar o Country.
[01:45 - 01:49] Aí eu vou fazer essa verificação aqui.
[01:50 - 01:51] O Country.
[01:52 - 01:52] Cadê aqui?
[01:53 - 01:54] Routing Routing Roles.
[01:55 - 01:56] O Country
[01:56 - 01:59] É igual a...
[01:59 - 02:00] Aí vai ter aqui, o S.
[02:04 - 02:07] Se eu rodar ele, ele já me colocou ali.
[02:08 - 02:10] Colocou o item zero ali.
[02:10 - 02:12] Eu posso vir aqui e colocar de novo.
[02:12 - 02:18] No caso aqui, pessoal, o padrão do Node Switch é ele nomear por um índice.
[02:19 - 02:24] Então pode ver que a primeira verificação que eu fiz, ela tem o índice zero.
[02:24 - 02:25] Então ele vai sair no zero aqui.
[02:26 - 02:29] Podem ver que no exemplo que eu deixei para vocês aqui, eu coloquei o nomezinho aqui,
[02:29 - 02:31] que vai ficar muito mais fácil para vocês verem.
[02:32 - 02:35] Então aqui, você vem aqui e coloca Rename Output.
[02:35 - 02:37] Então eu vou renomear para o S.
[02:39 - 02:42] Então na hora que sair aqui do Node, vai sair como o S.
[02:42 - 02:46] Vai ficar mais fácil para vocês entenderem qual que é o Output que sai dele.
[02:47 - 02:52] Então se entrou um cara que é dos Estados Unidos, ele vai sair para o Output o S.
[02:53 - 02:56] Eu vou ter também aqui ainda o Output o K.
[02:57 - 02:58] O Night Kingdom.
[02:59 - 03:03] Nosso amigo Marcos conhece bem.
[03:03 - 03:05] Então eu vou vir aqui, eu vou arrastar para cá o Country.
[03:07 - 03:08] Olha lá.
[03:09 - 03:09] Eu vou verificar.
[03:09 - 03:12] Ele é igual ao K.
[03:12 - 03:15] E aqui, pessoal, você vai ter as mesmas verificações que você tem no IF.
[03:15 - 03:16] Isso que é o legal dele, tá bom?
[03:17 - 03:20] Então é igual ao K, eu vou jogar no Output o K.
[03:21 - 03:24] E aí você vai criando todo o seu Output.
[03:25 - 03:26] Todas as suas regrinhas.
[03:26 - 03:27] Quando você rodar o seu Work.
[03:27 - 03:28] Você falou, olha que legal.
[03:28 - 03:31] Quem for do S vem para cá.
[03:31 - 03:35] Deixa eu colocar aqui um Note para vocês verem a quantidade.
[03:35 - 03:37] Para ele poder mostrar aqui a quantidade.
[03:42 - 03:44] Então, entrou cinco itens.
[03:44 - 03:45] Cinco itens.
[03:45 - 03:45] Ele falou assim, olha.
[03:45 - 03:45] Beleza.
[03:46 - 03:48] Dois se encaixaram em o S.
[03:48 - 03:49] Esses dois vieram para cá.
[03:49 - 03:50] Então eu vou continuar o meu Workflow aqui.
[03:51 - 03:53] Um se encaixou no K.
[03:53 - 03:55] Então eu vou continuar o meu Workflow por aqui.
[03:56 - 04:02] Então, pessoal, você pode criar diversas regras.
[04:03 - 04:05] E cada regra vai ter o seu Output.
[04:05 - 04:10] Para que você possa continuar o seu Workflow naquele Output de acordo com as suas regras.
[04:10 - 04:11] Isso aqui, pessoal, é maravilhoso.
[04:11 - 04:18] O que é o IF encadeado que era o que a gente usava antes de ter esse switch nesse modo aqui?
[04:19 - 04:21] Eu tinha que verificar o seguinte.
[04:21 - 04:22] Ele é o S?
[04:22 - 04:23] Sim.
[04:23 - 04:25] Então ele ia para o caminho do S.
[04:25 - 04:28] Para o não, eu ia para o caminho não, eu colocava um outro IF.
[04:29 - 04:32] Então esse outro IF que está no não, eu já sei que ele não pode ser o S.
[04:33 - 04:33] Ele é o K?
[04:34 - 04:34] É.
[04:34 - 04:36] Então ele vai para o caminho true do K.
[04:36 - 04:38] E para o caminho falso, eu vou verificar.
[04:38 - 04:39] Ele é CO?
[04:39 - 04:45] Então você tinha que ter quatro, cinco IFs ali para poder resolver a mesma coisa que um único switch resolve para vocês.
[04:45 - 04:48] E aqui, pessoal, tem um outro ponto interessante do switch.
[04:48 - 04:49] Do comando switch.
[04:50 - 04:54] É que você pode vir aqui no options dele e tem aqui, Fallback Output.
[04:56 - 04:57] Quer dizer o que?
[04:57 - 05:01] O que vai ter nesse Fallback Output?
[05:01 - 05:03] Você pode vir aqui e colocar um Extra Output.
[05:04 - 05:09] Quando eu rodar ele, ele vai ter aqui o Fallback.
[05:10 - 05:11] Quer dizer o quê?
[05:11 - 05:13] Deixa eu pôr um no-op para vocês verem.
[05:13 - 05:17] São os caras que não se encaixaram em nenhuma das condições que eu coloquei.
[05:18 - 05:19] Eu tenho cinco leads entrando aqui.
[05:21 - 05:21] Aí ele verificou.
[05:22 - 05:23] É o S?
[05:23 - 05:23] É.
[05:23 - 05:25] Então veio dois para o S.
[05:25 - 05:26] É o K?
[05:26 - 05:26] É.
[05:26 - 05:27] Veio um.
[05:27 - 05:28] Então aqui eu tenho três.
[05:29 - 05:31] Sobrou dois que não são nem o S nem o K.
[05:31 - 05:37] Então esses dois que não se encaixaram em nenhuma das minhas condições aqui caíram nesse Fallback.
[05:38 - 05:40] Pessoal, isso aqui é poderosíssimo.
[05:40 - 05:45] A gente vai usar bastante isso aqui na hora de validar e-mail, por exemplo, na hora de verificar algumas informações dos leads.
[05:45 - 05:49] Você poderia verificar, por exemplo, aqui o domínio do cara.
[05:49 - 05:50] Ó, tem Gmail?
[05:51 - 05:51] Tem.
[05:52 - 05:55] Então ele carinha no Gmail aqui e você envia pelo nome do Gmail.
[05:55 - 05:58] Ah, é um e-mail arroba Outlook ou arroba Live?
[05:58 - 05:59] É.
[05:59 - 06:02] Então encaminha aqui pela minha conta aqui do Live.
[06:02 - 06:04] Ah, não é nenhum dos dois?
[06:04 - 06:05] É Fallback?
[06:05 - 06:08] Então encaminha lá pelo meu Amazon CESA e eu vou enviar para um outro SMTP.
[06:09 - 06:15] São pequenos detalhes, pessoal, que ajudam você a organizar melhor o seu fluxo e também a melhorar os seus workflowsos.
[06:15 - 06:18] Então esse cara aqui, pessoal, ele é fantástico.
[06:19 - 06:20] É um node bem simples.
[06:20 - 06:27] Cada verificação que você fizer aqui, eu recomendo que vocês renomeiem o Output para ficar mais claro, tá bom?
[06:27 - 06:31] Ainda aqui, pessoal, tem a opção de Ignore Case.
[06:32 - 06:37] Esse Ignore Case, pessoal, como você está comparando String e a String é Case Sensitive,
[06:37 - 06:42] então o S, por exemplo, o S maiúsculo é diferente do S minúsculo.
[06:43 - 06:51] Então quando você usa Ignore Case, ele vai ignorar a letra maiúscula ou minúscula da comparação, tá bom?
[06:51 - 06:56] Então dependendo da maneira como você recebe esse input de dados, é interessante marcar isso daqui.
[06:57 - 07:02] Essa opção, Less Strict Type Validation, é que às vezes você vai receber aqui, por exemplo,
[07:03 - 07:06] a gente tem aqui um caso, nesse próprio exemplo, que é o Nulo aqui.
[07:07 - 07:16] Então, com essa opção habilitada, e pode ver que ela já vem habilitada, eu estou comparando um texto.
[07:16 - 07:21] Só que passou pela verificação um cara que ele não é um texto, ele é Nulo.
[07:21 - 07:25] Então é importante entender, pessoal, que isso aqui ajuda você a eliminar alguns erros.
[07:26 - 07:31] Então é um item importante de você deixar habilitado aí também.
[07:31 - 07:35] Por padrão, ele já vem como True, mas deixa como True, tá bom?
[07:36 - 07:40] Você pode renomear esse Fallback, o padrão, o nome dele aqui é Fallback,
[07:41 - 07:44] mas você pode pôr aqui como Nenhum, por exemplo.
[07:44 - 07:48] Então na hora que você rodar o seu Node ali, o nomezinho que vai aparecer aqui é Nenhum.
[07:49 - 07:53] Eu gosto de utilizar o nome Fallback mesmo, mas você pode utilizar algum outro, enfim,
[07:53 - 07:55] você pode pôr o nome que você quiser ali.
[07:56 - 08:00] E aqui, esse cara aqui para mim não faz muito sentido.
[08:01 - 08:02] Deixa eu para você ver.
[08:05 - 08:06] Eu nunca entendi ele.
[08:07 - 08:14] O Send Data to All Matching Outputs, porque por padrão ele vai mandar todos os dados já para os itens que batem.
[08:15 - 08:17] Então bateu dois no S, ele mandou dois no S para cá.
[08:18 - 08:19] Bateu um no K, ele mandou um para cá.
[08:20 - 08:22] Teve dois que não bateram em um dos dois, ele mandou para cá.
[08:22 - 08:25] Então eu não entendi se é algum recurso que está desenvolvendo ainda.
[08:26 - 08:27] Mas tem a opção ali.
[08:27 - 08:29] Se alguém descobrir o que quer, publica no Discord e me avisa.
[08:30 - 08:35] Mas esse cara aqui, pessoal, também é muito legal, é fundamental aprender ele.
[08:35 - 08:39] Esse daqui, pessoal, esse switch aqui, ele já é o V3, tá?
[08:40 - 08:42] Esse que eu tenho aqui em cima, ele é o V2.
[08:42 - 08:43] Eu vou deixar os dois na aula para vocês, tá?
[08:44 - 08:47] Você pode ver que é um pouquinho diferente aqui a interface deles, tá bom?
[08:47 - 08:52] Eles fazem a mesma coisa, mas a interface é um pouco diferente.
[08:52 - 08:55] Então eu vou deixar esses dois aqui nesse exemplo lá para vocês,
[08:55 - 08:57] para que vocês tenham como referência também, tá?
[08:57 - 09:00] Eles fazem ali as mesmas verificações, tá?
[09:00 - 09:02] Então esse aqui de cima é o switch V2,
[09:03 - 09:05] esse daqui é o switch V3, tá?
[09:05 - 09:10] É o que vocês vão utilizar aí nas versões mais recentes do NHN.
[09:10 - 09:11] Fica atento aqui, pessoal.
[09:11 - 09:14] Eles fazem a mesma coisa, mas mudam um pouquinho só a tela, né?
[09:14 - 09:16] Eu gosto mais dessa experiência aqui, pessoal,
[09:16 - 09:18] que é um recurso novo do NHN,
[09:19 - 09:21] que ele agrupou, ficou muito mais fácil.
[09:21 - 09:22] Então dentro dessa caixinha aqui, ó,
[09:22 - 09:25] eu tenho todos os itens que estão relacionados, né?
[09:25 - 09:27] Na interface da versão 2,
[09:28 - 09:30] que já foi uma grande evolução para o switch,
[09:30 - 09:33] mas eu tenho essa linha aqui, ó, que corta.
[09:33 - 09:35] Então esses itens são relacionados,
[09:35 - 09:37] esses são relacionados e essa linha corta.
[09:38 - 09:40] Então acho que visualmente ficou mais fácil entender
[09:40 - 09:44] a interface desse modo aqui da versão 3, tá bom?
[09:44 - 09:47] Então fica mais simples, fica mais fácil para vocês trabalharem aí.

---

## 📄 Transcrição Integral Contínua

Pessoal, além da estrutura do IF que a gente viu na aula anterior, existe uma outra estrutura aqui de condicional, que é o Switch.
O Node Switch, ele já existe no NetChain há muito tempo, só que no ano passado o NetChain criou ali o Switch V2.
E aí ele ficou bom, porque eu posso criar infinitos itens nele, tá?
Então aqui nesse exemplo, eu vou fazer para vocês verem.
O IF, ele vai fazer uma verificação muito simples.
É sim ou é não?
Então o IF, ele faz essa verificação.
Às vezes, pessoal, na programação a gente usa isso, mas não é um negócio muito legal de utilizar.
E aqui também a gente acaba utilizando o que a gente chama de IF encadeado.
Então aqui, por exemplo, para vocês entenderem o que é um IF encadeado e por que o Switch é a melhor opção,
eu quero fazer uma verificação simples aqui.
Eu tenho esse campo que é o Country.
Então, de acordo com o país da pessoa, eu quero continuar o meu workflow para um caminho diferente.
Então aqui, por exemplo, olha que legal, pessoal.
Está entrando aqui o Lead.
Então você vai ter esse Value 1 aqui.
Eu vou arrastar um campo para cá.
Então no meu caso, eu arrastei o campo Country.
E aqui embaixo, você vai criar o que ele chama de Routing Roles.
Eu vou criar um outro Switch para vocês verem aqui do zero, para ficar mais fácil para vocês entenderem.
Eu vou deixar esse na aula para vocês, para vocês verem o exemplo completo.
Mas eu vou montar para vocês aqui um outro, aqui embaixo, só para vocês entenderem como que ele funciona.
Então ele vem aqui, vou vir aqui, vou colocar o Country.
Aí eu vou fazer essa verificação aqui.
O Country.
Cadê aqui?
Routing Routing Roles.
O Country
É igual a...
Aí vai ter aqui, o S.
Se eu rodar ele, ele já me colocou ali.
Colocou o item zero ali.
Eu posso vir aqui e colocar de novo.
No caso aqui, pessoal, o padrão do Node Switch é ele nomear por um índice.
Então pode ver que a primeira verificação que eu fiz, ela tem o índice zero.
Então ele vai sair no zero aqui.
Podem ver que no exemplo que eu deixei para vocês aqui, eu coloquei o nomezinho aqui,
que vai ficar muito mais fácil para vocês verem.
Então aqui, você vem aqui e coloca Rename Output.
Então eu vou renomear para o S.
Então na hora que sair aqui do Node, vai sair como o S.
Vai ficar mais fácil para vocês entenderem qual que é o Output que sai dele.
Então se entrou um cara que é dos Estados Unidos, ele vai sair para o Output o S.
Eu vou ter também aqui ainda o Output o K.
O Night Kingdom.
Nosso amigo Marcos conhece bem.
Então eu vou vir aqui, eu vou arrastar para cá o Country.
Olha lá.
Eu vou verificar.
Ele é igual ao K.
E aqui, pessoal, você vai ter as mesmas verificações que você tem no IF.
Isso que é o legal dele, tá bom?
Então é igual ao K, eu vou jogar no Output o K.
E aí você vai criando todo o seu Output.
Todas as suas regrinhas.
Quando você rodar o seu Work.
Você falou, olha que legal.
Quem for do S vem para cá.
Deixa eu colocar aqui um Note para vocês verem a quantidade.
Para ele poder mostrar aqui a quantidade.
Então, entrou cinco itens.
Cinco itens.
Ele falou assim, olha.
Beleza.
Dois se encaixaram em o S.
Esses dois vieram para cá.
Então eu vou continuar o meu Workflow aqui.
Um se encaixou no K.
Então eu vou continuar o meu Workflow por aqui.
Então, pessoal, você pode criar diversas regras.
E cada regra vai ter o seu Output.
Para que você possa continuar o seu Workflow naquele Output de acordo com as suas regras.
Isso aqui, pessoal, é maravilhoso.
O que é o IF encadeado que era o que a gente usava antes de ter esse switch nesse modo aqui?
Eu tinha que verificar o seguinte.
Ele é o S?
Sim.
Então ele ia para o caminho do S.
Para o não, eu ia para o caminho não, eu colocava um outro IF.
Então esse outro IF que está no não, eu já sei que ele não pode ser o S.
Ele é o K?
É.
Então ele vai para o caminho true do K.
E para o caminho falso, eu vou verificar.
Ele é CO?
Então você tinha que ter quatro, cinco IFs ali para poder resolver a mesma coisa que um único switch resolve para vocês.
E aqui, pessoal, tem um outro ponto interessante do switch.
Do comando switch.
É que você pode vir aqui no options dele e tem aqui, Fallback Output.
Quer dizer o que?
O que vai ter nesse Fallback Output?
Você pode vir aqui e colocar um Extra Output.
Quando eu rodar ele, ele vai ter aqui o Fallback.
Quer dizer o quê?
Deixa eu pôr um no-op para vocês verem.
São os caras que não se encaixaram em nenhuma das condições que eu coloquei.
Eu tenho cinco leads entrando aqui.
Aí ele verificou.
É o S?
É.
Então veio dois para o S.
É o K?
É.
Veio um.
Então aqui eu tenho três.
Sobrou dois que não são nem o S nem o K.
Então esses dois que não se encaixaram em nenhuma das minhas condições aqui caíram nesse Fallback.
Pessoal, isso aqui é poderosíssimo.
A gente vai usar bastante isso aqui na hora de validar e-mail, por exemplo, na hora de verificar algumas informações dos leads.
Você poderia verificar, por exemplo, aqui o domínio do cara.
Ó, tem Gmail?
Tem.
Então ele carinha no Gmail aqui e você envia pelo nome do Gmail.
Ah, é um e-mail arroba Outlook ou arroba Live?
É.
Então encaminha aqui pela minha conta aqui do Live.
Ah, não é nenhum dos dois?
É Fallback?
Então encaminha lá pelo meu Amazon CESA e eu vou enviar para um outro SMTP.
São pequenos detalhes, pessoal, que ajudam você a organizar melhor o seu fluxo e também a melhorar os seus workflowsos.
Então esse cara aqui, pessoal, ele é fantástico.
É um node bem simples.
Cada verificação que você fizer aqui, eu recomendo que vocês renomeiem o Output para ficar mais claro, tá bom?
Ainda aqui, pessoal, tem a opção de Ignore Case.
Esse Ignore Case, pessoal, como você está comparando String e a String é Case Sensitive,
então o S, por exemplo, o S maiúsculo é diferente do S minúsculo.
Então quando você usa Ignore Case, ele vai ignorar a letra maiúscula ou minúscula da comparação, tá bom?
Então dependendo da maneira como você recebe esse input de dados, é interessante marcar isso daqui.
Essa opção, Less Strict Type Validation, é que às vezes você vai receber aqui, por exemplo,
a gente tem aqui um caso, nesse próprio exemplo, que é o Nulo aqui.
Então, com essa opção habilitada, e pode ver que ela já vem habilitada, eu estou comparando um texto.
Só que passou pela verificação um cara que ele não é um texto, ele é Nulo.
Então é importante entender, pessoal, que isso aqui ajuda você a eliminar alguns erros.
Então é um item importante de você deixar habilitado aí também.
Por padrão, ele já vem como True, mas deixa como True, tá bom?
Você pode renomear esse Fallback, o padrão, o nome dele aqui é Fallback,
mas você pode pôr aqui como Nenhum, por exemplo.
Então na hora que você rodar o seu Node ali, o nomezinho que vai aparecer aqui é Nenhum.
Eu gosto de utilizar o nome Fallback mesmo, mas você pode utilizar algum outro, enfim,
você pode pôr o nome que você quiser ali.
E aqui, esse cara aqui para mim não faz muito sentido.
Deixa eu para você ver.
Eu nunca entendi ele.
O Send Data to All Matching Outputs, porque por padrão ele vai mandar todos os dados já para os itens que batem.
Então bateu dois no S, ele mandou dois no S para cá.
Bateu um no K, ele mandou um para cá.
Teve dois que não bateram em um dos dois, ele mandou para cá.
Então eu não entendi se é algum recurso que está desenvolvendo ainda.
Mas tem a opção ali.
Se alguém descobrir o que quer, publica no Discord e me avisa.
Mas esse cara aqui, pessoal, também é muito legal, é fundamental aprender ele.
Esse daqui, pessoal, esse switch aqui, ele já é o V3, tá?
Esse que eu tenho aqui em cima, ele é o V2.
Eu vou deixar os dois na aula para vocês, tá?
Você pode ver que é um pouquinho diferente aqui a interface deles, tá bom?
Eles fazem a mesma coisa, mas a interface é um pouco diferente.
Então eu vou deixar esses dois aqui nesse exemplo lá para vocês,
para que vocês tenham como referência também, tá?
Eles fazem ali as mesmas verificações, tá?
Então esse aqui de cima é o switch V2,
esse daqui é o switch V3, tá?
É o que vocês vão utilizar aí nas versões mais recentes do NHN.
Fica atento aqui, pessoal.
Eles fazem a mesma coisa, mas mudam um pouquinho só a tela, né?
Eu gosto mais dessa experiência aqui, pessoal,
que é um recurso novo do NHN,
que ele agrupou, ficou muito mais fácil.
Então dentro dessa caixinha aqui, ó,
eu tenho todos os itens que estão relacionados, né?
Na interface da versão 2,
que já foi uma grande evolução para o switch,
mas eu tenho essa linha aqui, ó, que corta.
Então esses itens são relacionados,
esses são relacionados e essa linha corta.
Então acho que visualmente ficou mais fácil entender
a interface desse modo aqui da versão 3, tá bom?
Então fica mais simples, fica mais fácil para vocês trabalharem aí.
