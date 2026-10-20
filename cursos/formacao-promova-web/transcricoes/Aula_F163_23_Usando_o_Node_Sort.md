---
tipo: transcricao-aula
curso: Formação - Promova Web
especialista: Luiz Eduardo Oliveira Fonseca (Promovaweb)
modulo: "03. Integração N8N"
submodulo: "3 Fundamentos dos Core Nodes do N8N (Módulo Básico)"
tag: "#F163"
message_id: 165
tamanho_mb: 37.38
atualizado: 2026-10-19
---

# #F163 23. Usando o Node Sort

- **Curso:** [[cursos/formacao-promova-web/CURSO|Formação - Promova Web (Luiz Eduardo Fonseca)]]
- **Módulo:** `03. Integração N8N` | **Submódulo:** `3 Fundamentos dos Core Nodes do N8N (Módulo Básico)`
- **Tamanho do Arquivo Original:** `37.38 MB`
- **Cérebro de Referência:** [[cerebros_referencias/Luiz_Eduardo_Promovaweb/PERFIL_E_FRAMEWORKS|Dossiê Promovaweb]]
- **Voltar ao Índice:** [[cursos/formacao-promova-web/00_INDICE_FORMACAO_PROMOVA_WEB|Índice de Aulas]]

---

## ⏱️ Transcrição Detalhada com Carimbos de Tempo

[00:00 - 00:14] Pessoal, e tem também aqui esse cara que é o Sort, esse daqui é legal pra caramba, porque esse aqui vai resolver alguns problemas bem legais pra vocês, tá?
[00:15 - 00:23] Então olha só, eu vou ter aqui, eu vou rodar esse meu Customer da DataStore, ele me retornou 5 itens, né? Sempre ele retorna 5 itens.
[00:23 - 00:40] E eu posso vir aqui, eu posso ter 3 tipos de ordenação. A simples, tá? Então o simples é esse cara aqui, eu vou escolher um campo, no caso aqui, eu vou escolher o campo nome, e eu vou ordenar ele do modo ascendente, né?
[00:40 - 00:52] Então eu vou ordenar em ordem alfabética aqui os nomes, tá? Ou eu posso vir aqui e marcar de forma descendente pra ele poder organizar em forma decrescente aí, né? Os nomes, tá bom?
[00:52 - 01:01] Então você escolhe um campo dos seus dados, ele vai ordenar pra você ali esses campos. E você pode vir aqui e pôr mais de uma condição, tá bom?
[01:01 - 01:07] Então às vezes você quer ordenar por cidade, ele agrupa por cidade, e depois dentro de cidade você quer organizar por nome.
[01:07 - 01:11] Então ele permite que você faça vários níveis aí de ordenação.
[01:12 - 01:13] Tem o modo code.
[01:14 - 01:23] Esse daqui, pessoal, é interessante porque ele vai te dar um poder enorme, mas é pros caras que são bem mais avançados aqui no uso do javascript, tá pessoal?
[01:23 - 01:25] Então pensa num dev. Um dev vai usar esse daqui.
[01:26 - 01:30] O cara do no code, não sei, talvez não faça muito sentido pra ele, tá bom?
[01:30 - 01:32] Mas aqui ele dá uma documentaçãozinha bem legal, ó.
[01:32 - 01:43] Se retornar menos 1, retornar menos 1, se o A for menor que B, retornar 1, se A for maior que A, retornar 0, não tem diferença.
[01:44 - 01:50] Então ele vai fazer um sort ali, ele vai ajustar isso daí, tá bom, pessoal?
[01:50 - 01:53] Então é pra situações muito específicas.
[01:53 - 01:56] O simple, com certeza, é o que você vai mais utilizar.
[01:57 - 02:03] Eu, pessoal, tenho um toque de organização, então eu fiquei muito feliz quando surgiu esse node sort.
[02:03 - 02:06] Ele já existia dentro do item list, mas era um pouco diferente.
[02:07 - 02:09] Quando criou o node, ele tem muito mais opções.
[02:09 - 02:14] Ah, eu prefiro trabalhar com a informação em ordenadinha, porque eu acho que é mais fácil trabalhar assim, tá?
[02:14 - 02:16] E tem esse cara aqui que é um random.
[02:18 - 02:22] Pessoal, esse random aqui, ó, ele resolve o probleminha que a galera tem aí.
[02:22 - 02:26] Eu vejo muito nos grupos do WhatsApp aqui, da Evolution, da Promovweb.
[02:26 - 02:30] Luiz, eu queria atribuir um número anônimo pro cara.
[02:31 - 02:32] Eu queria criar um array aqui.
[02:32 - 02:36] Você pode criar um array, pessoal, de bons dias, boas tardes e boas noites,
[02:37 - 02:41] com cinco bons dias diferentes, cinco boa tarde diferentes, cinco boa noite diferentes.
[02:41 - 02:44] E você pode pedir pra ele dar um random ali, ó, escolhe um pra mim aí.
[02:45 - 02:46] Escolhe um bom dia pra mim.
[02:46 - 02:48] Ah, eu vou usar esse terceiro bom dia aqui.
[02:48 - 02:53] Tá, então cada vez que você rodar ele, ele vai bagunçar o seu array.
[02:53 - 02:55] Ele vai reordenar o seu array.
[02:55 - 02:58] E aí você casa ele com qual cara que acabou de ver, que é o limite.
[02:59 - 03:01] Então eu tenho cinco itens.
[03:01 - 03:02] Certo? Meu limite tá como um ali, ó.
[03:03 - 03:04] Então olha só.
[03:04 - 03:05] Eu tenho cinco itens.
[03:05 - 03:07] Eu pedi pra ele bagunçar o cinco.
[03:07 - 03:07] Certo?
[03:08 - 03:09] Ele bagunçou o cinco.
[03:09 - 03:09] Eu quero o primeiro.
[03:10 - 03:13] Aí depois eu peço pra ele bagunçar de novo o cinco.
[03:13 - 03:14] Ah, eu quero o primeiro de novo.
[03:14 - 03:15] O primeiro vai vir outro cara aqui, ó.
[03:16 - 03:22] Então, pessoal, a maneira que vocês têm de fazer esse random, fazer essa bagunça no seu array,
[03:22 - 03:28] e ou você queira trabalhar ele de modo aleatório, fazer um tipo de sorteio, por exemplo.
[03:28 - 03:36] Então você vai puxar do banco de dados lá, pessoas que se inscreveram, os leads recentes que se inscreveram ali na sua lista.
[03:36 - 03:42] Puxou lá 50 pessoas, você vem aqui, ó, dá um random aí, então, ó, bagunça esse cara aí.
[03:42 - 03:43] Reordena pra mim.
[03:43 - 03:45] Vai bagunçar, ele vai reordenar.
[03:45 - 03:48] Aí você usa o limite e fala assim, ó, eu quero o primeiro só.
[03:48 - 03:50] Então me devolve só um item aí.
[03:50 - 03:53] Me devolve o primeiro dessa bagunça que você fez.
[03:53 - 03:54] Então você criou um sorteio.
[03:54 - 03:56] Esse primeiro aqui vai ganhar lá uma hora de consultoria com você.
[03:57 - 04:02] Então é legal, pessoal, que com dois nodes totalmente no code, você consegue fazer essa baguncinha aí.
[04:03 - 04:07] Uma outra situação que é legal também, pessoal, no Maltic, a gente pode atribuir um dono pro contato.
[04:08 - 04:15] Então você poderia chamar a API do Maltic, listar todos os donos, passar eles pelo random, pelo sorte, pelo random do sorte,
[04:16 - 04:18] escolher o primeiro e esse cara vai ser o dono do lead.
[04:19 - 04:23] Então, aleatoriamente, você vai conseguir atribuir donos pra lead, tá?
[04:23 - 04:31] Então, casando o sorte, o sorte já é legal por si só, mas casando ele com o limite, vocês têm esse recurso a mais do NetChain, né?
[04:31 - 04:38] Eu até acho que seria legal esse random aqui, ele ter uma opção a mais de eu poder definir uma quantidade de itens que eu quero.
[04:38 - 04:40] Então, ó, embaralha e me dá um.
[04:40 - 04:46] Acho que ficaria maravilhoso, mas eu tenho lá o node limite que permite eu fazer isso daí.
[04:46 - 04:49] Então, é uma situaçãozinha que eu vejo muito ali nos grupos, eu falo,
[04:49 - 04:53] Nossa, cara, é com dois nodezinhos na NetChain, vocês resolvem isso aí sem choradeira.
[04:54 - 04:56] Vocês poderiam criar um node code ali, por exemplo.
[04:57 - 04:59] A gente vai ver isso no curso do node code, né?
[05:00 - 05:07] Vocês criarem uma array que vai ter essas variações e através desses nodes aqui vocês vão bagunçar essas variações
[05:07 - 05:11] e puxar uma dessas bagunças que vocês fizeram.
[05:11 - 05:16] Pra cada vez que vocês mandarem um bom dia pra alguém, um bom dia é diferente.
[05:16 - 05:20] Então, vocês conseguem fazer isso daí com muito pouco, muito, muito pouco código mesmo, né?
[05:21 - 05:24] O NetChain só não tem pra gente ainda o nodezinho de criar array.
[05:24 - 05:28] Esse daí tá vindo, mas a hora que ele chegar vai fazer a festa pra gente, né?
[05:28 - 05:33] Mas já tem como processar array, como sortear array e como limitar array, tá, gente?
[05:33 - 05:35] Então, usa bastante esse sort aí.
[05:35 - 05:40] Eu tenho esse toque de sempre trabalho com a informação ordenada, né?
[05:40 - 05:43] Então, eu já gosto de vir aqui sempre e colocar isso daqui, né?
[05:43 - 05:44] De falar, não, vamos organizar isso aí.
[05:45 - 05:48] Vamos ver por ordem alfabética ali, por ordem numérica, não sei.
[05:48 - 05:53] É uma maneira que eu tenho, mas importante, é um node importante pra vocês trabalharem aí.

---

## 📄 Transcrição Integral Contínua

Pessoal, e tem também aqui esse cara que é o Sort, esse daqui é legal pra caramba, porque esse aqui vai resolver alguns problemas bem legais pra vocês, tá?
Então olha só, eu vou ter aqui, eu vou rodar esse meu Customer da DataStore, ele me retornou 5 itens, né? Sempre ele retorna 5 itens.
E eu posso vir aqui, eu posso ter 3 tipos de ordenação. A simples, tá? Então o simples é esse cara aqui, eu vou escolher um campo, no caso aqui, eu vou escolher o campo nome, e eu vou ordenar ele do modo ascendente, né?
Então eu vou ordenar em ordem alfabética aqui os nomes, tá? Ou eu posso vir aqui e marcar de forma descendente pra ele poder organizar em forma decrescente aí, né? Os nomes, tá bom?
Então você escolhe um campo dos seus dados, ele vai ordenar pra você ali esses campos. E você pode vir aqui e pôr mais de uma condição, tá bom?
Então às vezes você quer ordenar por cidade, ele agrupa por cidade, e depois dentro de cidade você quer organizar por nome.
Então ele permite que você faça vários níveis aí de ordenação.
Tem o modo code.
Esse daqui, pessoal, é interessante porque ele vai te dar um poder enorme, mas é pros caras que são bem mais avançados aqui no uso do javascript, tá pessoal?
Então pensa num dev. Um dev vai usar esse daqui.
O cara do no code, não sei, talvez não faça muito sentido pra ele, tá bom?
Mas aqui ele dá uma documentaçãozinha bem legal, ó.
Se retornar menos 1, retornar menos 1, se o A for menor que B, retornar 1, se A for maior que A, retornar 0, não tem diferença.
Então ele vai fazer um sort ali, ele vai ajustar isso daí, tá bom, pessoal?
Então é pra situações muito específicas.
O simple, com certeza, é o que você vai mais utilizar.
Eu, pessoal, tenho um toque de organização, então eu fiquei muito feliz quando surgiu esse node sort.
Ele já existia dentro do item list, mas era um pouco diferente.
Quando criou o node, ele tem muito mais opções.
Ah, eu prefiro trabalhar com a informação em ordenadinha, porque eu acho que é mais fácil trabalhar assim, tá?
E tem esse cara aqui que é um random.
Pessoal, esse random aqui, ó, ele resolve o probleminha que a galera tem aí.
Eu vejo muito nos grupos do WhatsApp aqui, da Evolution, da Promovweb.
Luiz, eu queria atribuir um número anônimo pro cara.
Eu queria criar um array aqui.
Você pode criar um array, pessoal, de bons dias, boas tardes e boas noites,
com cinco bons dias diferentes, cinco boa tarde diferentes, cinco boa noite diferentes.
E você pode pedir pra ele dar um random ali, ó, escolhe um pra mim aí.
Escolhe um bom dia pra mim.
Ah, eu vou usar esse terceiro bom dia aqui.
Tá, então cada vez que você rodar ele, ele vai bagunçar o seu array.
Ele vai reordenar o seu array.
E aí você casa ele com qual cara que acabou de ver, que é o limite.
Então eu tenho cinco itens.
Certo? Meu limite tá como um ali, ó.
Então olha só.
Eu tenho cinco itens.
Eu pedi pra ele bagunçar o cinco.
Certo?
Ele bagunçou o cinco.
Eu quero o primeiro.
Aí depois eu peço pra ele bagunçar de novo o cinco.
Ah, eu quero o primeiro de novo.
O primeiro vai vir outro cara aqui, ó.
Então, pessoal, a maneira que vocês têm de fazer esse random, fazer essa bagunça no seu array,
e ou você queira trabalhar ele de modo aleatório, fazer um tipo de sorteio, por exemplo.
Então você vai puxar do banco de dados lá, pessoas que se inscreveram, os leads recentes que se inscreveram ali na sua lista.
Puxou lá 50 pessoas, você vem aqui, ó, dá um random aí, então, ó, bagunça esse cara aí.
Reordena pra mim.
Vai bagunçar, ele vai reordenar.
Aí você usa o limite e fala assim, ó, eu quero o primeiro só.
Então me devolve só um item aí.
Me devolve o primeiro dessa bagunça que você fez.
Então você criou um sorteio.
Esse primeiro aqui vai ganhar lá uma hora de consultoria com você.
Então é legal, pessoal, que com dois nodes totalmente no code, você consegue fazer essa baguncinha aí.
Uma outra situação que é legal também, pessoal, no Maltic, a gente pode atribuir um dono pro contato.
Então você poderia chamar a API do Maltic, listar todos os donos, passar eles pelo random, pelo sorte, pelo random do sorte,
escolher o primeiro e esse cara vai ser o dono do lead.
Então, aleatoriamente, você vai conseguir atribuir donos pra lead, tá?
Então, casando o sorte, o sorte já é legal por si só, mas casando ele com o limite, vocês têm esse recurso a mais do NetChain, né?
Eu até acho que seria legal esse random aqui, ele ter uma opção a mais de eu poder definir uma quantidade de itens que eu quero.
Então, ó, embaralha e me dá um.
Acho que ficaria maravilhoso, mas eu tenho lá o node limite que permite eu fazer isso daí.
Então, é uma situaçãozinha que eu vejo muito ali nos grupos, eu falo,
Nossa, cara, é com dois nodezinhos na NetChain, vocês resolvem isso aí sem choradeira.
Vocês poderiam criar um node code ali, por exemplo.
A gente vai ver isso no curso do node code, né?
Vocês criarem uma array que vai ter essas variações e através desses nodes aqui vocês vão bagunçar essas variações
e puxar uma dessas bagunças que vocês fizeram.
Pra cada vez que vocês mandarem um bom dia pra alguém, um bom dia é diferente.
Então, vocês conseguem fazer isso daí com muito pouco, muito, muito pouco código mesmo, né?
O NetChain só não tem pra gente ainda o nodezinho de criar array.
Esse daí tá vindo, mas a hora que ele chegar vai fazer a festa pra gente, né?
Mas já tem como processar array, como sortear array e como limitar array, tá, gente?
Então, usa bastante esse sort aí.
Eu tenho esse toque de sempre trabalho com a informação ordenada, né?
Então, eu já gosto de vir aqui sempre e colocar isso daqui, né?
De falar, não, vamos organizar isso aí.
Vamos ver por ordem alfabética ali, por ordem numérica, não sei.
É uma maneira que eu tenho, mas importante, é um node importante pra vocês trabalharem aí.
