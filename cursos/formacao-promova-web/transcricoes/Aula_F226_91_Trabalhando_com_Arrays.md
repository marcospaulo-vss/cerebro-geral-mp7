---
tipo: transcricao-aula
curso: Formação - Promova Web
especialista: Luiz Eduardo Oliveira Fonseca (Promovaweb)
modulo: "03. Integração N8N"
submodulo: "7 Trabalhando com Node Code no N8N (Módulo Básico)"
tag: "#F226"
message_id: 228
tamanho_mb: 71.67
atualizado: 2026-10-19
---

# #F226 91. Trabalhando com Arrays

- **Curso:** [[cursos/formacao-promova-web/CURSO|Formação - Promova Web (Luiz Eduardo Fonseca)]]
- **Módulo:** `03. Integração N8N` | **Submódulo:** `7 Trabalhando com Node Code no N8N (Módulo Básico)`
- **Tamanho do Arquivo Original:** `71.67 MB`
- **Cérebro de Referência:** [[cerebros_referencias/Luiz_Eduardo_Promovaweb/PERFIL_E_FRAMEWORKS|Dossiê Promovaweb]]
- **Voltar ao Índice:** [[cursos/formacao-promova-web/00_INDICE_FORMACAO_PROMOVA_WEB|Índice de Aulas]]

---

## ⏱️ Transcrição Detalhada com Carimbos de Tempo

[00:00 - 00:25] O N8N, a gente já conversou também sobre isso aí no módulo de fundamentos, ele trabalha baseado em arrays, então um array é um conjunto de dados, então se eu pegar aqui o Customer Data Store, eu tenho a opção aqui de buscar uma pessoa, então eu estou trabalhando com uma pessoa,
[00:25 - 00:51] mas entenda que pro N8N, ele é um array com um item, então eu nunca trabalho com um item só, eu trabalho sempre com arrays, e pode ser um array com um item, mas nunca um item sem ser um array, esse é o padrão dele, tá, por quê? Porque ele é um sistema que ele interage, então ele roda, depois ele roda, pra ele poder fazer isso daí, ele tem que estar organizado no formato de um array,
[00:51 - 01:12] se eu vier aqui no Customer Data Store e buscar várias pessoas, eu vou ter um array de pessoas, né, continua a marcação aqui, ó, a diferença é que ao invés de eu ter só um desse daqui, eu vou ter vários, ó, então aqui dentro eu posso ter um ou mais itens, tá, então o padrão dele é sempre trabalhar com arrays, né,
[01:12 - 01:27] e o legal é que quando você chega aqui no Node Function, no Function Item e no Function, você vai trabalhar com array, e aqui no Node Code, ele trouxe uma camadinha a mais de poder e ao mesmo tempo de complexidade,
[01:28 - 01:36] para que a gente possa trabalhar com os nossos arrays, né, então, geralmente, você quer saber o quê? Quantos itens tem no array?
[01:36 - 01:48] Você quer criar mais itens em um array? É muito comum isso daí, e principalmente, é, tratar a informação para armazenar ou enviar numa API.
[01:48 - 01:55] Quem já utilizou a API do Maltic, sem ser pelo Node Maltic, mas a API diretamente mesmo, a gente vai ter um curso só disso daí também,
[01:56 - 01:59] a API do Maltic, ela pede a informação num formato muito específico.
[02:00 - 02:07] O HubSpot também é assim, né, ele pede que você converta a informação para enviar para ele num padrãozinho muito específico ali.
[02:08 - 02:12] Se você não tem o controle sobre os arrays, fica complicado.
[02:12 - 02:17] No Maltic, por exemplo, adicionar tag no contato é por array, né, e por aí vai.
[02:17 - 02:24] Então, é importante você ter uma noção básica de como que funciona um array aqui no JavaScript, né, ó.
[02:24 - 02:30] Então, eu vou fazer o quê? Eu vou pegar para vocês verem aqui, ó, esse Node Customer Data Store.
[02:30 - 02:32] Deixa eu conectar ele aqui.
[02:34 - 02:37] Eu vou rodar de novo ele aqui para ele poder preencher certinho agora.
[02:38 - 02:43] Então, eu vou entrar aqui no meu Customer Data Store, cinco contatos, ó, cinco itens, né.
[02:44 - 02:49] E eu vou fazer o quê? Eu vou criar mais arrays dentro de cada um desses contatos aqui.
[02:50 - 02:57] Eu falei para vocês, às vezes, com a mesma informação que está aqui, eu só preciso adaptar ela num formato um pouco diferente, né.
[02:57 - 03:05] A gente já falou um pouco sobre isso também lá no Node, no curso de fundamentos, né, mas é bom a gente reforçar um pouquinho aqui, né, ó.
[03:05 - 03:12] Então, olha só, eu vou criar aqui um array, e para declarar um array, deixa eu pegar isso daqui, ó, let aluno.
[03:17 - 03:21] Então, declarei uma variável aluno e joguei dentro da variável aluno o JSON.
[03:21 - 03:24] Agora, eu vou declarar um array, né, ó.
[03:24 - 03:25] Por exemplo, ó, cursos.
[03:27 - 03:30] Eu vou declarar um array dessa maneira aqui, ó, com essa anotação.
[03:30 - 03:34] Então, um objeto é assim, um array é assim, certo?
[03:34 - 03:35] E eu vou fazer o quê?
[03:35 - 03:38] Eu vou colocar dentro do aluno os cursos.
[03:38 - 03:48] Então, vai ficar aluno.aluno.cursos igual cursos, por exemplo, ó.
[03:50 - 03:57] E aqui eu vou devolver para o meu input item igual aluno.
[03:57 - 03:58] Isso aqui vai complicar a vida.
[03:58 - 03:59] E muita gente que está acostumado a usar o Node Function.
[04:02 - 04:05] Então, eu vou criar um array ali dentro do aluno, né, ó.
[04:05 - 04:08] Está vazio, né, um array chamado cursos, certo?
[04:10 - 04:18] Por eu ter declarado essa variável cursos aqui, e ela ser um array, né, eu declarei a variável
[04:18 - 04:25] e já disse que ela é um array, fica disponível para mim alguns métodos específicos do array
[04:25 - 04:26] aqui no JavaScript.
[04:27 - 04:32] Então, por exemplo, ó, eu poderia vir agora aqui em cursos e dizer o seguinte, ó.
[04:32 - 04:36] Cursos igual, né, eu declarei como um array vazio, agora eu vou preencher esse array.
[04:37 - 04:43] Eu poderia vir aqui e colocar o Maltic N8N.
[04:43 - 04:46] Então, agora o meu array tem dois itens, né, ó.
[04:46 - 04:52] Então, quando eu for preencher aqui a variável do aluno, o curso não vai vir mais vazio, né.
[04:53 - 04:57] Então, todo mundo tem o curso Maltic e N8N.
[04:57 - 04:59] Essa daqui é uma maneira de fazer isso.
[05:00 - 05:07] Declara o array vazio, preenche o array e atribui o array aqui para o seu objeto.
[05:08 - 05:11] Essa é uma maneira com três linhas de resolver esse problema.
[05:11 - 05:14] Às vezes, pessoal, você já quer resolver tudo de uma vez só.
[05:15 - 05:17] Então, eu não quero declarar nada aqui, ó.
[05:17 - 05:19] Não vou declarar essas variáveis aqui.
[05:19 - 05:21] Eu já vou direto no aluno.
[05:21 - 05:24] Eu já vou criar no aluno direto o array cursos vazio.
[05:24 - 05:28] Então, eu economizei linha de código aí, ó, e tive o mesmo resultado, né.
[05:29 - 05:30] Só que foi para vocês.
[05:30 - 05:35] A vantagem de você declarar uma variável e colocar um valor vazio nela
[05:35 - 05:41] é que, automaticamente, aquela variável passa a ser daquele tipo.
[05:41 - 05:44] Então, a variável aluno cursos, ela é um array.
[05:44 - 05:46] Porque eu coloquei um array.
[05:46 - 05:48] Mesmo sendo vazio, ela é um array vazio.
[05:49 - 05:54] Por ela ser um array, eu vou ter alguns métodos para poder incluir itens nesse array.
[05:54 - 05:59] Então, por exemplo, ó, eu posso vir aqui, ó, aluno cursos push.
[05:59 - 06:04] Esse método push, ele vai incluir um item no array, né.
[06:04 - 06:07] Ele vai jogar esse item lá no final do array, né.
[06:07 - 06:12] Então, através do push, eu vou adicionando itens do meu array.
[06:12 - 06:14] Então, linha por linha, no caso aqui, né, ó.
[06:14 - 06:16] Então, push, moutic.
[06:17 - 06:22] Se eu rodar agora aqui, ó, vai ter o curso moutic no aluno.
[06:23 - 06:25] Na linha de baixo aqui, ó, eu posso copiar e colar.
[06:26 - 06:31] Eu posso adicionar agora, no final do meu array, o n to n.
[06:34 - 06:38] E eu falei para vocês, né, que eu estou colocando uma string, mas poderia ser qualquer coisa, né.
[06:38 - 06:45] Então, agora eu tenho aqui um array de, ó, eu vou incluir tags para poder jogar na API do moutic e por aí vai, né.
[06:46 - 06:52] Então, esse push, ele vai ajudar você a ir adicionando itens no final do array.
[06:54 - 06:55] Tranquilo, pessoal, aqui?
[06:55 - 07:03] Então, você pode declarar o array já preenchendo ele, ou você pode declarar o array depois e inserir no item por item.
[07:04 - 07:06] Você pode fazer um loop ali de itens, né.
[07:06 - 07:14] Aluno, e eu posso ir no node dos cursos, fazer um loop do curso e incluir aqui no item, né.
[07:14 - 07:18] Então, assim, não é difícil, tá, gente, de fazer o array, né.
[07:18 - 07:20] Deu para entender essa questão aqui.
[07:21 - 07:27] Você pode, ainda, se referenciar ao array pelo índice dele.
[07:28 - 07:34] Então, por exemplo, aluno.curso.primeirocurso.
[07:34 - 07:35] Vai ser o quê?
[07:36 - 07:39] Vai ser o aluno.cursos0.
[07:41 - 07:47] Então, o primeiro curso do aluno vai ser o primeiro curso do meu array cursos, né.
[07:48 - 07:50] Então, o primeiro curso que vai ser moutic, ó.
[07:51 - 07:53] Então, se eu quiser pegar o n-to-n, seria 1.
[07:53 - 07:55] MetaBase seria 2.
[07:55 - 07:59] E por aí vai, lembrando sempre que arrays começam do 0, tá.
[07:59 - 08:04] Para manipular arrays, tem que sempre lembrar que o array começa do 0.
[08:05 - 08:10] Você pode, ainda, né, apagar um item do array.
[08:10 - 08:18] Para você poder apagar, e o método do JavaScript que apaga item do array, ele tem dois modos, né.
[08:18 - 08:21] Eu só vou adicionar mais um aqui, ó, para ficar bem claro para vocês.
[08:22 - 08:24] Então, eu vou colocar o curso aqui do BaseRoll também, ó.
[08:26 - 08:28] Então, agora eu tenho 4 itens do meu array aqui, né.
[08:29 - 08:34] Para você poder apagar um item do array, você tem que saber o índice dele.
[08:34 - 08:38] Tem que passar para o JavaScript o índice dele.
[08:38 - 08:43] Então, por exemplo, aluno, cursos, né.
[08:43 - 08:48] O método que vai fazer essa remoção é o splice, né.
[08:48 - 08:51] Então, eu vou vir aqui, ó, splice.
[08:52 - 08:56] O método splice, ele aceita dois argumentos.
[08:56 - 08:59] E tem uma diferença grande entre eles, pessoal, que faz toda a diferença, tá.
[08:59 - 09:04] Então, ó, o meu item 1, o meu item 2, no caso aqui, ó, é o MetaBase, certo?
[09:04 - 09:10] Se eu rodar agora aqui, deixa eu só eu jogar aqui nele de novo, né.
[09:11 - 09:13] Deixa eu só rodar o, só um minutinho.
[09:14 - 09:15] Aluno.
[09:25 - 09:32] Então, eu estou removendo aqui, ó, ó, do 2 para frente, certo?
[09:32 - 09:42] Só que pode ver, ó, que ele, como eu só passei um parâmetro, eu estou dizendo para o splice o seguinte, splice, remove do 2 para frente.
[09:43 - 09:47] Ou seja, remove do 2 e o que mais tiver depois, você remove também.
[09:48 - 09:50] Nem sempre é isso que eu quero.
[09:51 - 09:55] Às vezes, eu só quero remover o 2 mesmo, só ele, só um item, né, ó.
[09:55 - 10:01] Então, eu tenho que passar um segundo parâmetro para ele, que é a quantidade de itens que eu quero remover.
[10:02 - 10:04] Se eu não passar esse parâmetro, ele vai remover tudo.
[10:05 - 10:09] Se eu passar esse parâmetro, ele só vai remover esse item 2 aqui, ó.
[10:09 - 10:17] Então, o meu array cursos, cadê aqui, ó, 2, ué, MetaBase, é que MetaBase está como o último ali, né, ó.
[10:19 - 10:20] Deixa eu remover ele aqui, ó.
[10:21 - 10:24] Ele vai remover só um item do meu array.
[10:25 - 10:28] Olha lá, eu estava pondo a variável ali antes, né, ó.
[10:29 - 10:33] Olha lá, então ele removeu o MetaBase do meu curso.
[10:33 - 10:37] Então, pessoal, vocês têm que ter essa noção de trabalhar com array,
[10:37 - 10:42] porque muita API pede que você adapte a informação, tá?
[10:43 - 10:44] Muita API mesmo trabalha com isso daí.
[10:45 - 10:48] Lá no curso do Mongo, a gente vai fazer um uso muito grande disso daí,
[10:48 - 10:51] porque o Mongo, eu vou salvar o JSON inteiro nele.
[10:51 - 10:53] Ele é um banco de dados que armazena o JSON, né.
[10:54 - 10:58] Então, você vai querer deixar a informação bem arrumadinha mesmo
[10:58 - 11:03] para armazená-la perfeitamente lá e depois poder filtrar esse banco de dados,
[11:03 - 11:05] fazer pesquisa nele, né.
[11:05 - 11:10] Então, você poder adicionar itens e remover item é importante, tá?
[11:10 - 11:13] É muito importante vocês fazerem isso daí.
[11:14 - 11:17] Alguém tem alguma dúvida aqui em relação ao array por enquanto?
[11:18 - 11:19] Ao splice, tudo ali?
[11:20 - 11:20] Tranquilo?
[11:20 - 11:26] Um outro ponto aqui, pessoal, é o seguinte, ó.
[11:26 - 11:28] Às vezes, você quer mandar um e-mail para a pessoa,
[11:28 - 11:31] e a gente já viu aqui, né, mas você quer colocar, fazer uma lista para ela.
[11:32 - 11:40] Então, por exemplo, ó, alunos, aluno, ponto mensagem, igual.
[11:41 - 11:53] Seus cursos, espaço, mais, aí olha só, aluno, ponto, cursos, join.
[11:55 - 11:57] E eu vou fazer, a gente já viu o join, né, na aula anterior, ó.
[11:58 - 12:06] Eu vou agrupar os itens do array numa string, né,
[12:06 - 12:09] e eu vou separar ela aqui, ó, por vírgula.
[12:10 - 12:11] E ele não coloca no último item.
[12:13 - 12:15] Então, ó, seus cursos, maldito, n, outra vez.
[12:16 - 12:18] Às vezes, você tem aqui uma lista de pedidos de uma pessoa,
[12:19 - 12:22] e você quer mandar para ela num texto um pouco mais natural, né.
[12:23 - 12:23] Olá, Luiz, tudo bom?
[12:24 - 12:25] Ó, esses aqui são os seus cursos, tá, tá, tá, tá, tá.
[12:25 - 12:27] Fica muito mais prático de fazer.
[12:28 - 12:30] Então, é importante manipular array, de novo, né,
[12:31 - 12:32] não só para salvar no banco de dados,
[12:33 - 12:34] não só para enviar para uma API,
[12:35 - 12:37] mas também para você poder manipular o texto
[12:37 - 12:40] e deixar uma mensagem um pouco mais amigável, né.
[12:40 - 12:43] Isso aqui eu já usei demais para poder montar mensagem para o pessoal, né,
[12:43 - 12:47] nesse formato aí de você poder agrupar os dados, né.
[12:47 - 12:49] Então, assim, é importante a gente ter essa noção
[12:49 - 12:53] incluir itens do array, remover itens do array.
[12:54 - 12:56] Lá no curso de fundamentos, a gente falou sobre o item list,
[12:56 - 13:00] que ajuda também a você trabalhar um pouquinho em relação ao array, né,
[13:00 - 13:02] mas ele permite trabalhar com array em lote, né.
[13:02 - 13:06] Aqui eu posso trabalhar especificamente os elementos do array, né,
[13:06 - 13:11] e faz parte do nosso dia a dia manipular os arrays aí, tá bom?
[13:11 - 13:12] Tá bom?

---

## 📄 Transcrição Integral Contínua

O N8N, a gente já conversou também sobre isso aí no módulo de fundamentos, ele trabalha baseado em arrays, então um array é um conjunto de dados, então se eu pegar aqui o Customer Data Store, eu tenho a opção aqui de buscar uma pessoa, então eu estou trabalhando com uma pessoa,
mas entenda que pro N8N, ele é um array com um item, então eu nunca trabalho com um item só, eu trabalho sempre com arrays, e pode ser um array com um item, mas nunca um item sem ser um array, esse é o padrão dele, tá, por quê? Porque ele é um sistema que ele interage, então ele roda, depois ele roda, pra ele poder fazer isso daí, ele tem que estar organizado no formato de um array,
se eu vier aqui no Customer Data Store e buscar várias pessoas, eu vou ter um array de pessoas, né, continua a marcação aqui, ó, a diferença é que ao invés de eu ter só um desse daqui, eu vou ter vários, ó, então aqui dentro eu posso ter um ou mais itens, tá, então o padrão dele é sempre trabalhar com arrays, né,
e o legal é que quando você chega aqui no Node Function, no Function Item e no Function, você vai trabalhar com array, e aqui no Node Code, ele trouxe uma camadinha a mais de poder e ao mesmo tempo de complexidade,
para que a gente possa trabalhar com os nossos arrays, né, então, geralmente, você quer saber o quê? Quantos itens tem no array?
Você quer criar mais itens em um array? É muito comum isso daí, e principalmente, é, tratar a informação para armazenar ou enviar numa API.
Quem já utilizou a API do Maltic, sem ser pelo Node Maltic, mas a API diretamente mesmo, a gente vai ter um curso só disso daí também,
a API do Maltic, ela pede a informação num formato muito específico.
O HubSpot também é assim, né, ele pede que você converta a informação para enviar para ele num padrãozinho muito específico ali.
Se você não tem o controle sobre os arrays, fica complicado.
No Maltic, por exemplo, adicionar tag no contato é por array, né, e por aí vai.
Então, é importante você ter uma noção básica de como que funciona um array aqui no JavaScript, né, ó.
Então, eu vou fazer o quê? Eu vou pegar para vocês verem aqui, ó, esse Node Customer Data Store.
Deixa eu conectar ele aqui.
Eu vou rodar de novo ele aqui para ele poder preencher certinho agora.
Então, eu vou entrar aqui no meu Customer Data Store, cinco contatos, ó, cinco itens, né.
E eu vou fazer o quê? Eu vou criar mais arrays dentro de cada um desses contatos aqui.
Eu falei para vocês, às vezes, com a mesma informação que está aqui, eu só preciso adaptar ela num formato um pouco diferente, né.
A gente já falou um pouco sobre isso também lá no Node, no curso de fundamentos, né, mas é bom a gente reforçar um pouquinho aqui, né, ó.
Então, olha só, eu vou criar aqui um array, e para declarar um array, deixa eu pegar isso daqui, ó, let aluno.
Então, declarei uma variável aluno e joguei dentro da variável aluno o JSON.
Agora, eu vou declarar um array, né, ó.
Por exemplo, ó, cursos.
Eu vou declarar um array dessa maneira aqui, ó, com essa anotação.
Então, um objeto é assim, um array é assim, certo?
E eu vou fazer o quê?
Eu vou colocar dentro do aluno os cursos.
Então, vai ficar aluno.aluno.cursos igual cursos, por exemplo, ó.
E aqui eu vou devolver para o meu input item igual aluno.
Isso aqui vai complicar a vida.
E muita gente que está acostumado a usar o Node Function.
Então, eu vou criar um array ali dentro do aluno, né, ó.
Está vazio, né, um array chamado cursos, certo?
Por eu ter declarado essa variável cursos aqui, e ela ser um array, né, eu declarei a variável
e já disse que ela é um array, fica disponível para mim alguns métodos específicos do array
aqui no JavaScript.
Então, por exemplo, ó, eu poderia vir agora aqui em cursos e dizer o seguinte, ó.
Cursos igual, né, eu declarei como um array vazio, agora eu vou preencher esse array.
Eu poderia vir aqui e colocar o Maltic N8N.
Então, agora o meu array tem dois itens, né, ó.
Então, quando eu for preencher aqui a variável do aluno, o curso não vai vir mais vazio, né.
Então, todo mundo tem o curso Maltic e N8N.
Essa daqui é uma maneira de fazer isso.
Declara o array vazio, preenche o array e atribui o array aqui para o seu objeto.
Essa é uma maneira com três linhas de resolver esse problema.
Às vezes, pessoal, você já quer resolver tudo de uma vez só.
Então, eu não quero declarar nada aqui, ó.
Não vou declarar essas variáveis aqui.
Eu já vou direto no aluno.
Eu já vou criar no aluno direto o array cursos vazio.
Então, eu economizei linha de código aí, ó, e tive o mesmo resultado, né.
Só que foi para vocês.
A vantagem de você declarar uma variável e colocar um valor vazio nela
é que, automaticamente, aquela variável passa a ser daquele tipo.
Então, a variável aluno cursos, ela é um array.
Porque eu coloquei um array.
Mesmo sendo vazio, ela é um array vazio.
Por ela ser um array, eu vou ter alguns métodos para poder incluir itens nesse array.
Então, por exemplo, ó, eu posso vir aqui, ó, aluno cursos push.
Esse método push, ele vai incluir um item no array, né.
Ele vai jogar esse item lá no final do array, né.
Então, através do push, eu vou adicionando itens do meu array.
Então, linha por linha, no caso aqui, né, ó.
Então, push, moutic.
Se eu rodar agora aqui, ó, vai ter o curso moutic no aluno.
Na linha de baixo aqui, ó, eu posso copiar e colar.
Eu posso adicionar agora, no final do meu array, o n to n.
E eu falei para vocês, né, que eu estou colocando uma string, mas poderia ser qualquer coisa, né.
Então, agora eu tenho aqui um array de, ó, eu vou incluir tags para poder jogar na API do moutic e por aí vai, né.
Então, esse push, ele vai ajudar você a ir adicionando itens no final do array.
Tranquilo, pessoal, aqui?
Então, você pode declarar o array já preenchendo ele, ou você pode declarar o array depois e inserir no item por item.
Você pode fazer um loop ali de itens, né.
Aluno, e eu posso ir no node dos cursos, fazer um loop do curso e incluir aqui no item, né.
Então, assim, não é difícil, tá, gente, de fazer o array, né.
Deu para entender essa questão aqui.
Você pode, ainda, se referenciar ao array pelo índice dele.
Então, por exemplo, aluno.curso.primeirocurso.
Vai ser o quê?
Vai ser o aluno.cursos0.
Então, o primeiro curso do aluno vai ser o primeiro curso do meu array cursos, né.
Então, o primeiro curso que vai ser moutic, ó.
Então, se eu quiser pegar o n-to-n, seria 1.
MetaBase seria 2.
E por aí vai, lembrando sempre que arrays começam do 0, tá.
Para manipular arrays, tem que sempre lembrar que o array começa do 0.
Você pode, ainda, né, apagar um item do array.
Para você poder apagar, e o método do JavaScript que apaga item do array, ele tem dois modos, né.
Eu só vou adicionar mais um aqui, ó, para ficar bem claro para vocês.
Então, eu vou colocar o curso aqui do BaseRoll também, ó.
Então, agora eu tenho 4 itens do meu array aqui, né.
Para você poder apagar um item do array, você tem que saber o índice dele.
Tem que passar para o JavaScript o índice dele.
Então, por exemplo, aluno, cursos, né.
O método que vai fazer essa remoção é o splice, né.
Então, eu vou vir aqui, ó, splice.
O método splice, ele aceita dois argumentos.
E tem uma diferença grande entre eles, pessoal, que faz toda a diferença, tá.
Então, ó, o meu item 1, o meu item 2, no caso aqui, ó, é o MetaBase, certo?
Se eu rodar agora aqui, deixa eu só eu jogar aqui nele de novo, né.
Deixa eu só rodar o, só um minutinho.
Aluno.
Então, eu estou removendo aqui, ó, ó, do 2 para frente, certo?
Só que pode ver, ó, que ele, como eu só passei um parâmetro, eu estou dizendo para o splice o seguinte, splice, remove do 2 para frente.
Ou seja, remove do 2 e o que mais tiver depois, você remove também.
Nem sempre é isso que eu quero.
Às vezes, eu só quero remover o 2 mesmo, só ele, só um item, né, ó.
Então, eu tenho que passar um segundo parâmetro para ele, que é a quantidade de itens que eu quero remover.
Se eu não passar esse parâmetro, ele vai remover tudo.
Se eu passar esse parâmetro, ele só vai remover esse item 2 aqui, ó.
Então, o meu array cursos, cadê aqui, ó, 2, ué, MetaBase, é que MetaBase está como o último ali, né, ó.
Deixa eu remover ele aqui, ó.
Ele vai remover só um item do meu array.
Olha lá, eu estava pondo a variável ali antes, né, ó.
Olha lá, então ele removeu o MetaBase do meu curso.
Então, pessoal, vocês têm que ter essa noção de trabalhar com array,
porque muita API pede que você adapte a informação, tá?
Muita API mesmo trabalha com isso daí.
Lá no curso do Mongo, a gente vai fazer um uso muito grande disso daí,
porque o Mongo, eu vou salvar o JSON inteiro nele.
Ele é um banco de dados que armazena o JSON, né.
Então, você vai querer deixar a informação bem arrumadinha mesmo
para armazená-la perfeitamente lá e depois poder filtrar esse banco de dados,
fazer pesquisa nele, né.
Então, você poder adicionar itens e remover item é importante, tá?
É muito importante vocês fazerem isso daí.
Alguém tem alguma dúvida aqui em relação ao array por enquanto?
Ao splice, tudo ali?
Tranquilo?
Um outro ponto aqui, pessoal, é o seguinte, ó.
Às vezes, você quer mandar um e-mail para a pessoa,
e a gente já viu aqui, né, mas você quer colocar, fazer uma lista para ela.
Então, por exemplo, ó, alunos, aluno, ponto mensagem, igual.
Seus cursos, espaço, mais, aí olha só, aluno, ponto, cursos, join.
E eu vou fazer, a gente já viu o join, né, na aula anterior, ó.
Eu vou agrupar os itens do array numa string, né,
e eu vou separar ela aqui, ó, por vírgula.
E ele não coloca no último item.
Então, ó, seus cursos, maldito, n, outra vez.
Às vezes, você tem aqui uma lista de pedidos de uma pessoa,
e você quer mandar para ela num texto um pouco mais natural, né.
Olá, Luiz, tudo bom?
Ó, esses aqui são os seus cursos, tá, tá, tá, tá, tá.
Fica muito mais prático de fazer.
Então, é importante manipular array, de novo, né,
não só para salvar no banco de dados,
não só para enviar para uma API,
mas também para você poder manipular o texto
e deixar uma mensagem um pouco mais amigável, né.
Isso aqui eu já usei demais para poder montar mensagem para o pessoal, né,
nesse formato aí de você poder agrupar os dados, né.
Então, assim, é importante a gente ter essa noção
incluir itens do array, remover itens do array.
Lá no curso de fundamentos, a gente falou sobre o item list,
que ajuda também a você trabalhar um pouquinho em relação ao array, né,
mas ele permite trabalhar com array em lote, né.
Aqui eu posso trabalhar especificamente os elementos do array, né,
e faz parte do nosso dia a dia manipular os arrays aí, tá bom?
Tá bom?
