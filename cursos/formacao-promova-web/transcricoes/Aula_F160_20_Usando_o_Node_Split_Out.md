---
tipo: transcricao-aula
curso: Formação - Promova Web
especialista: Luiz Eduardo Oliveira Fonseca (Promovaweb)
modulo: "03. Integração N8N"
submodulo: "3 Fundamentos dos Core Nodes do N8N (Módulo Básico)"
tag: "#F160"
message_id: 162
tamanho_mb: 29.57
atualizado: 2026-10-19
---

# #F160 20. Usando o Node Split Out

- **Curso:** [[cursos/formacao-promova-web/CURSO|Formação - Promova Web (Luiz Eduardo Fonseca)]]
- **Módulo:** `03. Integração N8N` | **Submódulo:** `3 Fundamentos dos Core Nodes do N8N (Módulo Básico)`
- **Tamanho do Arquivo Original:** `29.57 MB`
- **Cérebro de Referência:** [[cerebros_referencias/Luiz_Eduardo_Promovaweb/PERFIL_E_FRAMEWORKS|Dossiê Promovaweb]]
- **Voltar ao Índice:** [[cursos/formacao-promova-web/00_INDICE_FORMACAO_PROMOVA_WEB|Índice de Aulas]]

---

## ⏱️ Transcrição Detalhada com Carimbos de Tempo

[00:00 - 00:24] Pessoal, para quem é da antiga, vai lembrar do Node ItemList, então esse Node ItemList não existe mais no N8N, o N8N quebrou ele em Nodes específicos, em Nodes especialistas para executar as mesmas coisas que o ItemList executava.
[00:24 - 00:41] Por uma questão de design, porque daí eles vão poder incrementar ainda mais recursos nesses Nodes, mas é importante entender que aquele ItemList, que com certeza, quem já usa Netina há mais de um tempo, com certeza ele não existe mais, ele deu lugar aqui para diversos outros Nodes.
[00:41 - 00:53] E aqui eu tenho esse workflow, está disponível para vocês de exemplo aqui, que vai ter aqui o meu payload, aquele payload do pedido lá da Trey, e nesse meu item aqui pessoal,
[00:53 - 01:10] eu vou usar um item que é o SplitOut, então esse SplitOut, ele era uma ação do Node ItemList, e agora ele virou um Node próprio, então eu vou vir aqui no SplitOut, e esse cara pessoal, ele tem uma função que ele é muito importante no N8N, que é o seguinte,
[01:11 - 01:22] vamos supor que você quer aí, eu tenho aqui o meu itens, então eu tenho os itens do meu pedido, eu vou ter aqui três itens do meu pedido, e você fala assim,
[01:22 - 01:31] Luiz, eu queria trabalhar com esses três itens de maneira individual, então, como é que funcionaria isso pessoal?
[01:31 - 01:42] Esse SplitOut, ele vai pegar um array, então pode ver aqui, vai pegar um array, cadê o itens, eu vou vir aqui, eu vou arrastar para cá esse campo,
[01:42 - 01:54] ou então eu vou digitar o nome dele, e pode ver pessoal, que aqui está entrando um item, vai sair desse cara, três itens, pode ver, ele pegou aquele meu um item que entrou,
[01:55 - 01:58] dentro desse meu um item, tinha um array, e o que eu fiz com esse cara aqui?
[01:58 - 02:06] Eu peguei esse array, e eu converti ele em três itens para o N8N, pode ver, ele está aqui assim, entrou um item,
[02:06 - 02:14] dentro desse meu um item do meu pedido, tem um array, e saiu desse Node, então ele vai rodar uma vez aqui, vai rodar três vezes aqui,
[02:14 - 02:23] é uma transformação que você faz de dado, isso aqui pessoal, é muito legal de ter, em algum momento você vai esbarrar em algum workflow
[02:23 - 02:31] que precisa fazer isso daqui, então se você tem um item, e dentro desse um item tem um array, você vai poder trabalhar com cada item desse array,
[02:31 - 02:39] e aqui é interessante, porque você pode vir aqui, e incluir, ele pergunta, você quer incluir o que, nesse seu output aqui?
[02:40 - 02:45] Eu posso vir aqui e marcar, todos os outros campos, ele vai pegar o meu pedido inteiro,
[02:45 - 02:54] pedido inteiro, menos, olha lá, com o item ali, esse aqui é o item que ele extraiu,
[02:55 - 03:01] então pode ver pessoal, que ao invés de eu ter aqui, um pedido com três itens, no meu loop,
[03:01 - 03:09] eu vou ter três itens, com cada um dos itens do meu pedido, mais os próprios dados do pedido aqui,
[03:09 - 03:15] então pessoal, é um item bem mais avançado, bem mais técnico, até o próprio ícone dele, eu achei fantástico esse ícone dele,
[03:16 - 03:23] entra um item e sai vários nele, que é para você poder quebrar ele, então você quebra um array que entrou dentro de um item só,
[03:23 - 03:30] para outros itens, então se eu for rodar meu workflow agora aqui, ele vai rodar com cada um desses itens aí,
[03:30 - 03:36] se eu vier aqui nesse meu node static, por exemplo, deixa eu pôr para ele pegar todos os itens,
[03:37 - 03:41] olha lá, ele vai mostrar aqui todos os índices que entraram, todos os índices do pedido que entraram aqui,
[03:42 - 03:46] então pessoal, é uma maneira que você tem de trabalhar um pouco melhor com os seus dados,
[03:46 - 03:50] depende muito da estrutura como chegou os dados para você,
[03:50 - 03:52] Luiz, eu vou usar sempre?
[03:52 - 03:57] Não pessoal, mas em algum momento você vai esbarrar em algum node, em alguma situação que você precisa fazer isso,
[03:57 - 03:59] Luiz, eu tenho um array ali, eu queria trabalhar com esses arrays,
[04:00 - 04:04] com esse array de maneira independente, então você vai utilizar o node split out,
[04:04 - 04:10] ele vai pegar esse array e vai criar, vai mudar o loop, o loop aqui ele tem um item,
[04:10 - 04:17] o loop agora aqui tem três itens, porque ele converteu esse loop de um item para três itens do seu array,
[04:17 - 04:21] tá bom, então se um dia vocês se depararem com uma situação dessa,
[04:21 - 04:24] vocês já sabem qual que é o node que faz isso daí.

---

## 📄 Transcrição Integral Contínua

Pessoal, para quem é da antiga, vai lembrar do Node ItemList, então esse Node ItemList não existe mais no N8N, o N8N quebrou ele em Nodes específicos, em Nodes especialistas para executar as mesmas coisas que o ItemList executava.
Por uma questão de design, porque daí eles vão poder incrementar ainda mais recursos nesses Nodes, mas é importante entender que aquele ItemList, que com certeza, quem já usa Netina há mais de um tempo, com certeza ele não existe mais, ele deu lugar aqui para diversos outros Nodes.
E aqui eu tenho esse workflow, está disponível para vocês de exemplo aqui, que vai ter aqui o meu payload, aquele payload do pedido lá da Trey, e nesse meu item aqui pessoal,
eu vou usar um item que é o SplitOut, então esse SplitOut, ele era uma ação do Node ItemList, e agora ele virou um Node próprio, então eu vou vir aqui no SplitOut, e esse cara pessoal, ele tem uma função que ele é muito importante no N8N, que é o seguinte,
vamos supor que você quer aí, eu tenho aqui o meu itens, então eu tenho os itens do meu pedido, eu vou ter aqui três itens do meu pedido, e você fala assim,
Luiz, eu queria trabalhar com esses três itens de maneira individual, então, como é que funcionaria isso pessoal?
Esse SplitOut, ele vai pegar um array, então pode ver aqui, vai pegar um array, cadê o itens, eu vou vir aqui, eu vou arrastar para cá esse campo,
ou então eu vou digitar o nome dele, e pode ver pessoal, que aqui está entrando um item, vai sair desse cara, três itens, pode ver, ele pegou aquele meu um item que entrou,
dentro desse meu um item, tinha um array, e o que eu fiz com esse cara aqui?
Eu peguei esse array, e eu converti ele em três itens para o N8N, pode ver, ele está aqui assim, entrou um item,
dentro desse meu um item do meu pedido, tem um array, e saiu desse Node, então ele vai rodar uma vez aqui, vai rodar três vezes aqui,
é uma transformação que você faz de dado, isso aqui pessoal, é muito legal de ter, em algum momento você vai esbarrar em algum workflow
que precisa fazer isso daqui, então se você tem um item, e dentro desse um item tem um array, você vai poder trabalhar com cada item desse array,
e aqui é interessante, porque você pode vir aqui, e incluir, ele pergunta, você quer incluir o que, nesse seu output aqui?
Eu posso vir aqui e marcar, todos os outros campos, ele vai pegar o meu pedido inteiro,
pedido inteiro, menos, olha lá, com o item ali, esse aqui é o item que ele extraiu,
então pode ver pessoal, que ao invés de eu ter aqui, um pedido com três itens, no meu loop,
eu vou ter três itens, com cada um dos itens do meu pedido, mais os próprios dados do pedido aqui,
então pessoal, é um item bem mais avançado, bem mais técnico, até o próprio ícone dele, eu achei fantástico esse ícone dele,
entra um item e sai vários nele, que é para você poder quebrar ele, então você quebra um array que entrou dentro de um item só,
para outros itens, então se eu for rodar meu workflow agora aqui, ele vai rodar com cada um desses itens aí,
se eu vier aqui nesse meu node static, por exemplo, deixa eu pôr para ele pegar todos os itens,
olha lá, ele vai mostrar aqui todos os índices que entraram, todos os índices do pedido que entraram aqui,
então pessoal, é uma maneira que você tem de trabalhar um pouco melhor com os seus dados,
depende muito da estrutura como chegou os dados para você,
Luiz, eu vou usar sempre?
Não pessoal, mas em algum momento você vai esbarrar em algum node, em alguma situação que você precisa fazer isso,
Luiz, eu tenho um array ali, eu queria trabalhar com esses arrays,
com esse array de maneira independente, então você vai utilizar o node split out,
ele vai pegar esse array e vai criar, vai mudar o loop, o loop aqui ele tem um item,
o loop agora aqui tem três itens, porque ele converteu esse loop de um item para três itens do seu array,
tá bom, então se um dia vocês se depararem com uma situação dessa,
vocês já sabem qual que é o node que faz isso daí.
