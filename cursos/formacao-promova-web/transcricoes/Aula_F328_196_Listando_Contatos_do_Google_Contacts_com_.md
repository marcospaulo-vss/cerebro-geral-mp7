---
tipo: transcricao-aula
curso: Formação - Promova Web
especialista: Luiz Eduardo Oliveira Fonseca (Promovaweb)
modulo: "03. Integração N8N"
submodulo: "14 Integração das Ferramentas Google com N8N (Módulo Intermediário)"
tag: "#F328"
message_id: 330
tamanho_mb: 52.91
atualizado: 2026-10-19
---

# #F328 196. Listando Contatos do Google Contacts com N8N

- **Curso:** [[cursos/formacao-promova-web/CURSO|Formação - Promova Web (Luiz Eduardo Fonseca)]]
- **Módulo:** `03. Integração N8N` | **Submódulo:** `14 Integração das Ferramentas Google com N8N (Módulo Intermediário)`
- **Tamanho do Arquivo Original:** `52.91 MB`
- **Cérebro de Referência:** [[cerebros_referencias/Luiz_Eduardo_Promovaweb/PERFIL_E_FRAMEWORKS|Dossiê Promovaweb]]
- **Voltar ao Índice:** [[cursos/formacao-promova-web/00_INDICE_FORMACAO_PROMOVA_WEB|Índice de Aulas]]

---

## ⏱️ Transcrição Detalhada com Carimbos de Tempo

[00:00 - 00:25] Pessoal, você pode também fazer uma pesquisa no Google Contacts, você pode simplesmente listar os contatos que tem lá, ou você pode pesquisar por um contato específico, a pesquisa é interessante para você poder utilizar em conjunto, por exemplo, com o Node Create, você pode, antes de criar o contato, verificar se ele existe, eu vou mostrar um exemplo aqui na sala para vocês,
[00:25 - 00:50] então, você não pode não só listar todos os contatos que tem lá, como você também pode verificar um específico, então olha só, eu tenho aqui o meu Node 7, está com nome, e-mail e telefone, e eu vou buscar aqui o Google Contacts, eu vou usar a opção Get Many Contacts, esse cara aqui, Get Many Contacts, ele vai retornar para mim todos os contatos da base, ou todos os contatos que obedecem a um filtro,
[00:50 - 01:16] então veja bem, se eu rodar ele aqui, ele vai dar erro, por quê? Porque eu não especifiquei nenhum campo aqui, ele fala, você tem que especificar alguns campos, geralmente pessoal, a gente acaba utilizando aqui os campos e-mail, fones, names e phone numbers, isso aqui é mais que o suficiente, para a gente poder pesquisar aqui os nossos contatos,
[01:16 - 01:33] não, então está aqui, tem 3 contatos, justamente os 3 que eu tenho aqui na Promovo Web, então retornou para mim também só o nome, e-mail e telefone, não vê aquele montuário de informação que ele tem lá, beleza, isso aqui é legal, porque você pode vir aqui marcar o Returnial, por exemplo,
[01:33 - 01:44] ele vai retornar todos os contatos da sua base, veio um negócio gigantão, ou você pode vir aqui e pôr um limite para retornar X contatos, né, só que olha só pessoal, isso aqui é importante o seguinte,
[01:45 - 01:56] se eu vier aqui na opção use query, eu posso vir e pesquisar pelos contatos, eu recomendo que você use o campo e-mail para fazer a pesquisa,
[01:56 - 02:05] porque essa query aqui, ela não é uma query do tipo like, que busca ao longo do texto, ela é uma query do tipo start switch,
[02:05 - 02:15] então ele começa com o texto, então, se eu usar o telefone, o meu telefone cadastrado tem que ser exatamente igual ao telefone que eu estou colocando,
[02:16 - 02:20] só o telefone é complicado, porque às vezes vem o 5.5, às vezes não vem o 5.5, às vezes tem o DDD, às vezes não tem o DDD,
[02:21 - 02:26] então é mais fácil de dar um erro ali na hora de pesquisar, então eu recomendo que você use o e-mail,
[02:26 - 02:31] porque o e-mail é o e-mail, o e-mail é completo, dificilmente você vai ter um e-mail pela metade, né,
[02:32 - 02:36] então eu venho aqui e arrasto o campo e-mail aqui para o query, se eu rodar essa pesquisa agora,
[02:36 - 02:44] ele vai retornar para mim só o contato da Promo Web, ele rodou lá, a pesquisa, achou esse contato e beleza,
[02:44 - 02:51] está tudo certo, então eu recomendo muito que vocês façam isso, quando vocês forem verificar se existe ou não um contato,
[02:52 - 02:59] essa operação de você verificar um contato específico, ele é muito útil se você for utilizar com o NodeCreateContact,
[02:59 - 03:04] então olha só, eu posso vir agora aqui, ele retornou, né, uma informação, eu posso fazer um if aqui,
[03:04 - 03:05] então eu vou fazer um if,
[03:08 - 03:10] e eu vou pôr uma condição do tipo string, né,
[03:10 - 03:17] aqui no valor eu vou colocar o seguinte, eu vou pôr uma expressão e eu vou só colocar aqui, ó, json, mais nada,
[03:18 - 03:21] e eu vou usar a opção is not empty,
[03:21 - 03:22] por que pessoal?
[03:22 - 03:25] porque caso ele encontre um contato,
[03:26 - 03:29] o NodeContact não vai estar vazio,
[03:29 - 03:32] caso ele não encontre um contato,
[03:32 - 03:34] então o NodeContact vai estar vazio,
[03:34 - 03:38] nesse caso, eu tenho que vir aqui ainda e marcar nas configurações do NodeContact
[03:38 - 03:41] para sempre dar um output de dados, tá,
[03:42 - 03:43] então se eu rodar agora aqui esse workflow,
[03:44 - 03:44] deixa eu pôr um
[03:44 - 03:47] um noop aqui, só para vocês verem o fluxo funcionando,
[03:48 - 03:53] então tem aqui, ó, tem o noop para o true e para o false,
[03:54 - 03:58] eu vou pesquisar, ele vai achar um contato e ele vai para o true, certo?
[03:58 - 03:59] aqui, ó, foi para o true,
[03:59 - 04:01] se eu vier aqui, por exemplo, agora,
[04:01 - 04:04] e fazer uma, mudar aqui o e-mail,
[04:04 - 04:05] .br, por exemplo,
[04:06 - 04:07] ele já não vai achar,
[04:08 - 04:09] então vamos lá, vamos rodar, ele vai vir para o false,
[04:12 - 04:13] olha lá, veio para o false,
[04:13 - 04:15] então é legal, porque você pode,
[04:15 - 04:16] caso ele venha aqui, né,
[04:16 - 04:18] ele não encontrou o contato,
[04:18 - 04:21] aqui sim você poderia vir e utilizar o NodeCreateContact
[04:22 - 04:24] para a partir daí ele criar um contato,
[04:24 - 04:26] se ele achou o contato,
[04:27 - 04:28] não precisa fazer nada daí,
[04:28 - 04:30] já tem lá o contato, então está tudo certo, né,
[04:30 - 04:32] ou você pode atualizar o contato,
[04:32 - 04:33] a gente vai ver na próxima aula
[04:33 - 04:34] como que atualiza um contato,
[04:35 - 04:36] então fica a seu critério,
[04:36 - 04:38] como que você vai querer usar isso daí, tá,
[04:38 - 04:41] é importante saber que o Node tem suporte para isso,
[04:41 - 04:43] o NTN tem suporte para isso também,
[04:44 - 04:45] de você verificar se já existe,
[04:46 - 04:48] se já existe, você pode executar uma ação,
[04:48 - 04:50] se ele não existe, você pode executar uma outra ação,
[04:51 - 04:53] então pensar nesse Node GetMan aí,
[04:53 - 04:54] nessa situação.

---

## 📄 Transcrição Integral Contínua

Pessoal, você pode também fazer uma pesquisa no Google Contacts, você pode simplesmente listar os contatos que tem lá, ou você pode pesquisar por um contato específico, a pesquisa é interessante para você poder utilizar em conjunto, por exemplo, com o Node Create, você pode, antes de criar o contato, verificar se ele existe, eu vou mostrar um exemplo aqui na sala para vocês,
então, você não pode não só listar todos os contatos que tem lá, como você também pode verificar um específico, então olha só, eu tenho aqui o meu Node 7, está com nome, e-mail e telefone, e eu vou buscar aqui o Google Contacts, eu vou usar a opção Get Many Contacts, esse cara aqui, Get Many Contacts, ele vai retornar para mim todos os contatos da base, ou todos os contatos que obedecem a um filtro,
então veja bem, se eu rodar ele aqui, ele vai dar erro, por quê? Porque eu não especifiquei nenhum campo aqui, ele fala, você tem que especificar alguns campos, geralmente pessoal, a gente acaba utilizando aqui os campos e-mail, fones, names e phone numbers, isso aqui é mais que o suficiente, para a gente poder pesquisar aqui os nossos contatos,
não, então está aqui, tem 3 contatos, justamente os 3 que eu tenho aqui na Promovo Web, então retornou para mim também só o nome, e-mail e telefone, não vê aquele montuário de informação que ele tem lá, beleza, isso aqui é legal, porque você pode vir aqui marcar o Returnial, por exemplo,
ele vai retornar todos os contatos da sua base, veio um negócio gigantão, ou você pode vir aqui e pôr um limite para retornar X contatos, né, só que olha só pessoal, isso aqui é importante o seguinte,
se eu vier aqui na opção use query, eu posso vir e pesquisar pelos contatos, eu recomendo que você use o campo e-mail para fazer a pesquisa,
porque essa query aqui, ela não é uma query do tipo like, que busca ao longo do texto, ela é uma query do tipo start switch,
então ele começa com o texto, então, se eu usar o telefone, o meu telefone cadastrado tem que ser exatamente igual ao telefone que eu estou colocando,
só o telefone é complicado, porque às vezes vem o 5.5, às vezes não vem o 5.5, às vezes tem o DDD, às vezes não tem o DDD,
então é mais fácil de dar um erro ali na hora de pesquisar, então eu recomendo que você use o e-mail,
porque o e-mail é o e-mail, o e-mail é completo, dificilmente você vai ter um e-mail pela metade, né,
então eu venho aqui e arrasto o campo e-mail aqui para o query, se eu rodar essa pesquisa agora,
ele vai retornar para mim só o contato da Promo Web, ele rodou lá, a pesquisa, achou esse contato e beleza,
está tudo certo, então eu recomendo muito que vocês façam isso, quando vocês forem verificar se existe ou não um contato,
essa operação de você verificar um contato específico, ele é muito útil se você for utilizar com o NodeCreateContact,
então olha só, eu posso vir agora aqui, ele retornou, né, uma informação, eu posso fazer um if aqui,
então eu vou fazer um if,
e eu vou pôr uma condição do tipo string, né,
aqui no valor eu vou colocar o seguinte, eu vou pôr uma expressão e eu vou só colocar aqui, ó, json, mais nada,
e eu vou usar a opção is not empty,
por que pessoal?
porque caso ele encontre um contato,
o NodeContact não vai estar vazio,
caso ele não encontre um contato,
então o NodeContact vai estar vazio,
nesse caso, eu tenho que vir aqui ainda e marcar nas configurações do NodeContact
para sempre dar um output de dados, tá,
então se eu rodar agora aqui esse workflow,
deixa eu pôr um
um noop aqui, só para vocês verem o fluxo funcionando,
então tem aqui, ó, tem o noop para o true e para o false,
eu vou pesquisar, ele vai achar um contato e ele vai para o true, certo?
aqui, ó, foi para o true,
se eu vier aqui, por exemplo, agora,
e fazer uma, mudar aqui o e-mail,
.br, por exemplo,
ele já não vai achar,
então vamos lá, vamos rodar, ele vai vir para o false,
olha lá, veio para o false,
então é legal, porque você pode,
caso ele venha aqui, né,
ele não encontrou o contato,
aqui sim você poderia vir e utilizar o NodeCreateContact
para a partir daí ele criar um contato,
se ele achou o contato,
não precisa fazer nada daí,
já tem lá o contato, então está tudo certo, né,
ou você pode atualizar o contato,
a gente vai ver na próxima aula
como que atualiza um contato,
então fica a seu critério,
como que você vai querer usar isso daí, tá,
é importante saber que o Node tem suporte para isso,
o NTN tem suporte para isso também,
de você verificar se já existe,
se já existe, você pode executar uma ação,
se ele não existe, você pode executar uma outra ação,
então pensar nesse Node GetMan aí,
nessa situação.
