---
tipo: transcricao-aula
curso: Formação - Promova Web
especialista: Luiz Eduardo Oliveira Fonseca (Promovaweb)
modulo: "03. Integração N8N"
submodulo: "3 Fundamentos dos Core Nodes do N8N (Módulo Básico)"
tag: "#F164"
message_id: 166
tamanho_mb: 34.32
atualizado: 2026-10-19
---

# #F164 24. Usando o Node Remove Duplicates

- **Curso:** [[cursos/formacao-promova-web/CURSO|Formação - Promova Web (Luiz Eduardo Fonseca)]]
- **Módulo:** `03. Integração N8N` | **Submódulo:** `3 Fundamentos dos Core Nodes do N8N (Módulo Básico)`
- **Tamanho do Arquivo Original:** `34.32 MB`
- **Cérebro de Referência:** [[cerebros_referencias/Luiz_Eduardo_Promovaweb/PERFIL_E_FRAMEWORKS|Dossiê Promovaweb]]
- **Voltar ao Índice:** [[cursos/formacao-promova-web/00_INDICE_FORMACAO_PROMOVA_WEB|Índice de Aulas]]

---

## ⏱️ Transcrição Detalhada com Carimbos de Tempo

[00:00 - 00:29] Um load também que é muito útil pessoal e é uma operaçãozinha chata de fazer, chata, olha, pensa num negócio chato, esse daqui é chato pessoal, é o seguinte, eu vou ter aqui do meu customer da data store, o country aqui, eu vou ter dois caras que são o S, em algum momento pessoal, vocês vão receber algum payload de alguma coisa,
[00:30 - 00:58] e já aconteceu muito, até mesmo num banco de dados, de vir informação repetida, você fala assim, Luiz, cara, eu recebi aqui 10 mensagens, só que eu vi que tem 5 repetidas, como que eu faço pra eliminar elas, pessoal, fazer verificação de repetição é chatinho, sem um banco de dados ali é difícil de fazer, o N8N resolveu maravilhosamente pra gente, com esse cara aqui, remove duplicates, tá,
[00:58 - 01:28] é claro que ele deixou uma pegadinha ali pra gente, né, vou mostrar pra vocês aqui uma solução pra ela, mas, olha só pessoal, eu vou vir aqui e ele vai perguntar pra mim, ó, você quer comparar o que, tá, aqui já deu a pegadinha, já deu um spoiler pra vocês ali, pessoal, eu quero comparar todos os campos, então eu vou ter aqui, ó, o meu customer da data store, eu vou comparar todos os campos, é claro que todos os campos não vão ser repetidos, geralmente não é assim, tá,
[01:28 - 01:36] mas você pode vir aqui, ó, e falar assim, ó, eu quero comparar todos os campos, exceto um campo específico, já melhorou?
[01:37 - 01:46] ou, eu quero comparar um campo específico, então no caso aqui, por exemplo, ele até mostra o e-mail, o nome, no meu caso aqui, ó, eu vou comparar o campo country
[01:46 - 01:52] então, ele vai remover, ele vai deixar pra mim a primeira ocorrência de um valor
[01:52 - 01:55] então, eu vou ter esse jgetsby aqui, que é o primeiro
[01:55 - 01:58] e eu vou ter esse maxsendac, que é o segundo
[01:58 - 02:02] tá, então, ele vai falar assim, opa, achei um S
[02:02 - 02:04] ele vai vir, vai vir, opa, achei outro S
[02:04 - 02:06] esse daqui ele descarta
[02:06 - 02:08] tá, ele vai deixar só um S pra mim
[02:08 - 02:11] então, pessoal, isso aqui ajuda bastante
[02:11 - 02:13] nossa, o que eu já sofri com isso daqui no NetChain
[02:13 - 02:16] né, de ter que fazer gambiarra mesmo ali
[02:16 - 02:19] e agora tem um Node que faz isso maravilhosamente pra mim
[02:19 - 02:20] só que
[02:20 - 02:22] tem a pegadinha, pessoal
[02:22 - 02:25] isso aqui eu acho que, com certeza, vai vir num próximo release
[02:25 - 02:27] se eles
[02:27 - 02:29] fizerem isso
[02:29 - 02:30] eu trago aqui o conteúdo pra vocês
[02:30 - 02:32] tá, eu regravo aqui essa aula
[02:32 - 02:34] mas, até o momento, não tem solução
[02:34 - 02:35] pra isso daqui
[02:35 - 02:39] o meu campo country, que é o campo que eu vou comparar aqui
[02:39 - 02:41] ele tem um valor nele que é nulo
[02:41 - 02:44] ou seja, isso aqui é texto
[02:44 - 02:45] isso aqui é texto
[02:45 - 02:46] isso aqui é texto
[02:46 - 02:46] isso aqui não é texto
[02:46 - 02:47] isso aqui é nulo
[02:47 - 02:50] pro JavaScript, texto e nulo são coisas diferentes
[02:50 - 02:53] a hora que eu rodo ele, ele vai dar uma mensagem de erro pra mim
[02:53 - 02:53] e falar assim, ó
[02:53 - 02:56] o campo country, ele não é sempre do mesmo tipo
[02:56 - 02:57] ou seja
[02:57 - 03:00] ele reclamou pra mim ali
[03:00 - 03:02] falou assim, ó Luiz, se eu tô testando um texto aqui
[03:02 - 03:03] você me mandou um nulo
[03:03 - 03:06] então não tem como eu verificar se esse cara já existe
[03:06 - 03:08] eu só tô trabalhando com texto aqui
[03:08 - 03:08] tá bom
[03:08 - 03:11] então pessoal, tem um troquezinho aqui
[03:11 - 03:12] que vocês vão poder fazer, tá
[03:12 - 03:14] eu vou ter que antecipar pra vocês aqui
[03:14 - 03:16] um item, tá
[03:16 - 03:17] eu vou dar um spoiler de um curso
[03:17 - 03:18] que a gente vai ter aqui
[03:18 - 03:19] que é o curso de expressões, tá
[03:19 - 03:20] que é o seguinte, ó
[03:20 - 03:22] esse meu campo country aqui
[03:22 - 03:24] deixa eu pegar ele aqui
[03:24 - 03:25] eu vou criar ele aqui
[03:25 - 03:27] eu vou criar um set, tá
[03:27 - 03:28] vou colocar um set aqui
[03:28 - 03:30] e eu vou colocar o valor dele aqui, ó
[03:30 - 03:33] então eu vou passar esse country pra lá
[03:33 - 03:35] vou incluir todos os campos aqui, ó
[03:35 - 03:37] então passei e tá aqui o nulo, certo
[03:37 - 03:38] no javascript, pessoal
[03:38 - 03:40] você vai ter esse cara aqui, ó
[03:40 - 03:41] que é as duas barrinhas
[03:41 - 03:44] eu não sei como é que vocês chamam isso daí
[03:44 - 03:46] mas eu conheço ele por pipe
[03:46 - 03:48] ele não é nem a barra invertida pra lá
[03:48 - 03:49] nem a barra invertida pra cá
[03:49 - 03:51] é a barra de pé, tá bom
[03:51 - 03:52] e aí vocês vêm aqui
[03:52 - 03:53] eu coloco uma aspas duplas
[03:53 - 03:56] então eu tô informando o que pra ele aqui, ó
[03:56 - 03:59] me devolve o country
[03:59 - 04:01] se o country for nulo
[04:01 - 04:03] me devolve o vazio
[04:03 - 04:05] olha lá
[04:05 - 04:07] só que o vazio, pessoal
[04:07 - 04:08] vamos ver se o vazio vai rodar
[04:08 - 04:09] porque o vazio também não é texto
[04:09 - 04:10] acho que ele deve aceitar
[04:10 - 04:11] aceitou
[04:11 - 04:13] então pode ver que o NATN
[04:13 - 04:15] ele mostra valores vazios pra mim aqui
[04:15 - 04:16] como o empty
[04:16 - 04:17] tá vendo
[04:17 - 04:18] aí ele passou aqui, ó
[04:18 - 04:19] então o empty
[04:19 - 04:20] ele considera como vazio
[04:20 - 04:22] então pode ver, pessoal
[04:22 - 04:23] que eu tinha dois os aqui
[04:23 - 04:26] ele deixou só uma
[04:26 - 04:27] ele deixou só a primeira ocorrência
[04:27 - 04:28] ele deixou só o gets by aqui, ó
[04:28 - 04:30] o outro cara aqui
[04:30 - 04:31] que era o s também, ó
[04:31 - 04:32] ele removeu
[04:32 - 04:32] tá vendo
[04:32 - 04:33] então ele deixou um uk
[04:33 - 04:35] um us
[04:35 - 04:36] um co
[04:36 - 04:37] e um vazio
[04:37 - 04:39] então esse node aqui, pessoal
[04:39 - 04:40] acho que seria importante
[04:40 - 04:42] que vocês fizessem
[04:42 - 04:44] essa pequena validação aqui
[04:44 - 04:46] antes de utilizar ele
[04:46 - 04:47] caso vocês vejam
[04:47 - 04:49] que possuem valores vazios
[04:49 - 04:51] valores nulos, tá bom
[04:51 - 04:52] o vazio
[04:52 - 04:53] vocês viram que ele aceita
[04:53 - 04:54] o nulo
[04:54 - 04:55] ele não aceita, tá
[04:55 - 04:56] então é um truquezinho
[04:56 - 04:58] talvez vocês não precisem
[04:58 - 04:59] mas se vocês precisarem
[04:59 - 05:01] tem aqui o sniftzinho
[05:01 - 05:02] na aula pra vocês, tá
[05:02 - 05:04] então esse node aqui
[05:04 - 05:05] é muito legal, pessoal
[05:05 - 05:06] muito legal mesmo
[05:06 - 05:07] ele vai resolver
[05:07 - 05:09] vai quebrar um galho enorme
[05:09 - 05:11] de fazer essa validação
[05:11 - 05:11] pra gente aqui
[05:11 - 05:12] de remover
[05:12 - 05:14] esses caras duplicados
[05:14 - 05:15] fazer essa sanitização
[05:15 - 05:16] dos dados aqui
[05:16 - 05:18] é um node que eu quis muito utilizar
[05:18 - 05:20] ele realmente é bem prático
[05:20 - 05:22] ele surgiu ainda
[05:22 - 05:23] dentro do node item list
[05:23 - 05:24] depois ele foi removido
[05:24 - 05:26] pra um node a parte
[05:26 - 05:28] mas faz todo sentido, pessoal
[05:28 - 05:28] eu tenho certeza
[05:28 - 05:29] que em algum momento
[05:29 - 05:31] vocês vão esbarrar aí
[05:31 - 05:32] em ter que remover
[05:32 - 05:33] informação duplicada
[05:33 - 05:35] e é esse cara aqui
[05:35 - 05:36] que vai ajudar vocês
[05:36 - 05:36] tá
[05:36 - 05:37] então é um node bem útil
[05:37 - 05:39] é um core node
[05:39 - 05:40] fantástico aí
[05:40 - 05:41] do NHN
[05:41 - 05:42] E aí

---

## 📄 Transcrição Integral Contínua

Um load também que é muito útil pessoal e é uma operaçãozinha chata de fazer, chata, olha, pensa num negócio chato, esse daqui é chato pessoal, é o seguinte, eu vou ter aqui do meu customer da data store, o country aqui, eu vou ter dois caras que são o S, em algum momento pessoal, vocês vão receber algum payload de alguma coisa,
e já aconteceu muito, até mesmo num banco de dados, de vir informação repetida, você fala assim, Luiz, cara, eu recebi aqui 10 mensagens, só que eu vi que tem 5 repetidas, como que eu faço pra eliminar elas, pessoal, fazer verificação de repetição é chatinho, sem um banco de dados ali é difícil de fazer, o N8N resolveu maravilhosamente pra gente, com esse cara aqui, remove duplicates, tá,
é claro que ele deixou uma pegadinha ali pra gente, né, vou mostrar pra vocês aqui uma solução pra ela, mas, olha só pessoal, eu vou vir aqui e ele vai perguntar pra mim, ó, você quer comparar o que, tá, aqui já deu a pegadinha, já deu um spoiler pra vocês ali, pessoal, eu quero comparar todos os campos, então eu vou ter aqui, ó, o meu customer da data store, eu vou comparar todos os campos, é claro que todos os campos não vão ser repetidos, geralmente não é assim, tá,
mas você pode vir aqui, ó, e falar assim, ó, eu quero comparar todos os campos, exceto um campo específico, já melhorou?
ou, eu quero comparar um campo específico, então no caso aqui, por exemplo, ele até mostra o e-mail, o nome, no meu caso aqui, ó, eu vou comparar o campo country
então, ele vai remover, ele vai deixar pra mim a primeira ocorrência de um valor
então, eu vou ter esse jgetsby aqui, que é o primeiro
e eu vou ter esse maxsendac, que é o segundo
tá, então, ele vai falar assim, opa, achei um S
ele vai vir, vai vir, opa, achei outro S
esse daqui ele descarta
tá, ele vai deixar só um S pra mim
então, pessoal, isso aqui ajuda bastante
nossa, o que eu já sofri com isso daqui no NetChain
né, de ter que fazer gambiarra mesmo ali
e agora tem um Node que faz isso maravilhosamente pra mim
só que
tem a pegadinha, pessoal
isso aqui eu acho que, com certeza, vai vir num próximo release
se eles
fizerem isso
eu trago aqui o conteúdo pra vocês
tá, eu regravo aqui essa aula
mas, até o momento, não tem solução
pra isso daqui
o meu campo country, que é o campo que eu vou comparar aqui
ele tem um valor nele que é nulo
ou seja, isso aqui é texto
isso aqui é texto
isso aqui é texto
isso aqui não é texto
isso aqui é nulo
pro JavaScript, texto e nulo são coisas diferentes
a hora que eu rodo ele, ele vai dar uma mensagem de erro pra mim
e falar assim, ó
o campo country, ele não é sempre do mesmo tipo
ou seja
ele reclamou pra mim ali
falou assim, ó Luiz, se eu tô testando um texto aqui
você me mandou um nulo
então não tem como eu verificar se esse cara já existe
eu só tô trabalhando com texto aqui
tá bom
então pessoal, tem um troquezinho aqui
que vocês vão poder fazer, tá
eu vou ter que antecipar pra vocês aqui
um item, tá
eu vou dar um spoiler de um curso
que a gente vai ter aqui
que é o curso de expressões, tá
que é o seguinte, ó
esse meu campo country aqui
deixa eu pegar ele aqui
eu vou criar ele aqui
eu vou criar um set, tá
vou colocar um set aqui
e eu vou colocar o valor dele aqui, ó
então eu vou passar esse country pra lá
vou incluir todos os campos aqui, ó
então passei e tá aqui o nulo, certo
no javascript, pessoal
você vai ter esse cara aqui, ó
que é as duas barrinhas
eu não sei como é que vocês chamam isso daí
mas eu conheço ele por pipe
ele não é nem a barra invertida pra lá
nem a barra invertida pra cá
é a barra de pé, tá bom
e aí vocês vêm aqui
eu coloco uma aspas duplas
então eu tô informando o que pra ele aqui, ó
me devolve o country
se o country for nulo
me devolve o vazio
olha lá
só que o vazio, pessoal
vamos ver se o vazio vai rodar
porque o vazio também não é texto
acho que ele deve aceitar
aceitou
então pode ver que o NATN
ele mostra valores vazios pra mim aqui
como o empty
tá vendo
aí ele passou aqui, ó
então o empty
ele considera como vazio
então pode ver, pessoal
que eu tinha dois os aqui
ele deixou só uma
ele deixou só a primeira ocorrência
ele deixou só o gets by aqui, ó
o outro cara aqui
que era o s também, ó
ele removeu
tá vendo
então ele deixou um uk
um us
um co
e um vazio
então esse node aqui, pessoal
acho que seria importante
que vocês fizessem
essa pequena validação aqui
antes de utilizar ele
caso vocês vejam
que possuem valores vazios
valores nulos, tá bom
o vazio
vocês viram que ele aceita
o nulo
ele não aceita, tá
então é um truquezinho
talvez vocês não precisem
mas se vocês precisarem
tem aqui o sniftzinho
na aula pra vocês, tá
então esse node aqui
é muito legal, pessoal
muito legal mesmo
ele vai resolver
vai quebrar um galho enorme
de fazer essa validação
pra gente aqui
de remover
esses caras duplicados
fazer essa sanitização
dos dados aqui
é um node que eu quis muito utilizar
ele realmente é bem prático
ele surgiu ainda
dentro do node item list
depois ele foi removido
pra um node a parte
mas faz todo sentido, pessoal
eu tenho certeza
que em algum momento
vocês vão esbarrar aí
em ter que remover
informação duplicada
e é esse cara aqui
que vai ajudar vocês
tá
então é um node bem útil
é um core node
fantástico aí
do NHN
E aí
