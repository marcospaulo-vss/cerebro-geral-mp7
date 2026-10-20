---
tipo: transcricao-aula
curso: Formação - Promova Web
especialista: Luiz Eduardo Oliveira Fonseca (Promovaweb)
modulo: "03. Integração N8N"
submodulo: "8 Integração do N8N e MongoDB (Módulo Intermediário)"
tag: "#F232"
message_id: 234
tamanho_mb: 32.65
atualizado: 2026-10-19
---

# #F232 100. Atualizando Dados no MongoDB com N8N

- **Curso:** [[cursos/formacao-promova-web/CURSO|Formação - Promova Web (Luiz Eduardo Fonseca)]]
- **Módulo:** `03. Integração N8N` | **Submódulo:** `8 Integração do N8N e MongoDB (Módulo Intermediário)`
- **Tamanho do Arquivo Original:** `32.65 MB`
- **Cérebro de Referência:** [[cerebros_referencias/Luiz_Eduardo_Promovaweb/PERFIL_E_FRAMEWORKS|Dossiê Promovaweb]]
- **Voltar ao Índice:** [[cursos/formacao-promova-web/00_INDICE_FORMACAO_PROMOVA_WEB|Índice de Aulas]]

---

## ⏱️ Transcrição Detalhada com Carimbos de Tempo

[00:00 - 00:29] Então, agora que eu já tenho informações no meu banco de dados, se eu vier aqui no meu estúdio 3T eu tenho aqui alguns contatos, eu vou fazer uma simulação aqui que está chegando uma informação para mim, aqui do contato gets by, então eu criei aqui o node set, que seria praticamente um webhook, o que eu vou fazer aqui, eu vou criar um array, eu vou adicionar um array,
[00:29 - 00:59] para esse contato, isso aqui pessoal, só para exemplificar para vocês, como é que eu vou alterar o contato, mas olha só, usando o node code, você pode enriquecer ainda mais o seu contato, nesse caso aqui, eu estou adicionando nesse contato aqui, duas, um array chamado tags, estou colocando duas tags nele, Mautic e Ntn, muito comum acontecer isso daqui, se você recebe por exemplo os dados de um formulário, você pode utilizar essa técnica aqui de vir aqui e criar essas tags no contato
[00:59 - 01:22] para marcar lá que ele veio desse formulário específico, por exemplo, o que eu vou fazer, primeiro eu vou dar um find nesse contato, vou dar um find e update, o que acontece pessoal, o MongoDB tem aqui a opção desse find e update, ele é parecido com o update que a gente utilizou,
[01:22 - 01:36] a diferença, a diferença é que nesse caso aqui, é que ele vai pesquisar, eu vou rodar para vocês verem, eu vou pesquisar o cara pelo e-mail, e eu vou atualizar o cara pelas tags,
[01:36 - 01:52] e eu posso até mesmo vir aqui e habilitar o upsert, para você poder, caso não exista esse registro aqui, ele cria ainda por cima, baseado no caso aqui pelo e-mail, na aula de criação do contato, utilizei o campo
[01:52 - 02:08] o customer ID, como eu não tenho aqui o customer ID, eu vou utilizar o que eu tenho, o que eu tenho aqui é o e-mail, o e-mail também é um campo único, na minha tabela de customers aqui, então você pode utilizar o upsert, se ele não encontrar esse registro, ele vai criar para você, esse registro aqui,
[02:08 - 02:28] esse registro aqui, então se eu vier aqui no meu estúdio 3T, e procurar esse contato aí, pode ver que ele criou aqui um campo tags, só esse cara que tem tags, se eu vier aqui no modo de visualizar o json, eu vou ver aqui o array, então ele criou um array aqui de tags dentro desse registro,
[02:28 - 02:58] o MongoDB é fantástico, ele vai armazenar para você literalmente o json, então tanto faz se você utilizar o upsert ou não aqui nesse caso, nesse caso aqui, caso, ah Luiz, é só uma atualização mesmo, se não tiver o registro, não é para mexer em nada, então tira ali o upsert, mas sempre veja, você não precisa necessariamente usar os campos de ID, qualquer campo que seja o único na sua tabela, você vai poder utilizar para armazenar, e aqui no fields,
[02:58 - 03:18] é a mesma regra da aula de inserção, você pode definir, e geralmente aqui nesse caso você vai definir esse mesmo, de você querer definir os campos, ou você pode pôr aqui aquela expressão que dinamicamente verifica para você as informações, para você poder fazer a atualização,
[03:18 - 03:29] então se eu vier aqui, por exemplo, e dar um execute nesse cara aqui, ele vai mostrar para mim a informação que ele está salva mesmo lá no banco de dados, que eu inclusive posso ver pelo
[03:29 - 03:47] estúdio 3D aqui, então ele realmente alterou esse contato aqui e aplicou as tags, ainda aqui no contexto do update, aqui do find e update, ele não é destrutivo, o que isso significa?
[03:48 - 03:59] E nesse registro aqui, eu tenho mais informações, eu tenho aqui, por exemplo, o nome, o campo notes, o campo country, né, então o que ele vai fazer?
[03:59 - 04:05] Ele vai, usando o find e update, ele vai adicionar esses campos no que eu já tenho no registro.
[04:06 - 04:21] Além disso, pessoal, você pode utilizar o find e replace, é a mesma coisa, você pode usar o upsert nele, você vai definir um campo chave para ele, você vai especificar quais campos você quer inserir, só que tem um porém.
[04:22 - 04:32] Ele não vai pegar os registros que tem aqui, os campos que já tem, e vai adicionar o campo tags, ele vai trocar tudo pelo que tem aqui agora.
[04:32 - 04:41] Então, por exemplo, se eu rodar esse cara aqui agora com o find e replace, eu vou, vamos dizer, perder a informação, né, ele vai rodar ali, rodou com sucesso.
[04:41 - 04:58] Se eu venho aqui, ó, aqui agora, no meu JSON aqui, ó, e rodo, olha como é que ficou meu registro, ficou com 3 campos, ó, ou seja, ele trocou tudo, ele apagou tudo e inseriu e trocou por essa informação que está aqui.
[04:58 - 05:03] Então, muito cuidado para utilizar o find e replace e o find e update, tá?
[05:04 - 05:11] Na aula de inserção, eu até mostrei aqui o update, né, mas, é, esse, aquele update e o find e update, eles fazem a mesma coisa.
[05:12 - 05:15] Só fique esperto com o find e replace, tá?
[05:15 - 05:22] O find e replace, pessoal, você perde a informação se você utilizar ele e você não passar tudo nele, né?
[05:22 - 05:46] Então, fica bem atento, tá, vai atualizar contato, tá, 99% das vezes você vai utilizar o find e update ou você vai utilizar lá o update, tá, o, o find e replace somente nesses casos onde você quer realmente substituir toda a informação que tem naquele registro lá por essa daqui, tá, então, ficar bem atento aí a essas diferenças do find e update pro find e replace.
[05:46 - 05:47] Obrigado.

---

## 📄 Transcrição Integral Contínua

Então, agora que eu já tenho informações no meu banco de dados, se eu vier aqui no meu estúdio 3T eu tenho aqui alguns contatos, eu vou fazer uma simulação aqui que está chegando uma informação para mim, aqui do contato gets by, então eu criei aqui o node set, que seria praticamente um webhook, o que eu vou fazer aqui, eu vou criar um array, eu vou adicionar um array,
para esse contato, isso aqui pessoal, só para exemplificar para vocês, como é que eu vou alterar o contato, mas olha só, usando o node code, você pode enriquecer ainda mais o seu contato, nesse caso aqui, eu estou adicionando nesse contato aqui, duas, um array chamado tags, estou colocando duas tags nele, Mautic e Ntn, muito comum acontecer isso daqui, se você recebe por exemplo os dados de um formulário, você pode utilizar essa técnica aqui de vir aqui e criar essas tags no contato
para marcar lá que ele veio desse formulário específico, por exemplo, o que eu vou fazer, primeiro eu vou dar um find nesse contato, vou dar um find e update, o que acontece pessoal, o MongoDB tem aqui a opção desse find e update, ele é parecido com o update que a gente utilizou,
a diferença, a diferença é que nesse caso aqui, é que ele vai pesquisar, eu vou rodar para vocês verem, eu vou pesquisar o cara pelo e-mail, e eu vou atualizar o cara pelas tags,
e eu posso até mesmo vir aqui e habilitar o upsert, para você poder, caso não exista esse registro aqui, ele cria ainda por cima, baseado no caso aqui pelo e-mail, na aula de criação do contato, utilizei o campo
o customer ID, como eu não tenho aqui o customer ID, eu vou utilizar o que eu tenho, o que eu tenho aqui é o e-mail, o e-mail também é um campo único, na minha tabela de customers aqui, então você pode utilizar o upsert, se ele não encontrar esse registro, ele vai criar para você, esse registro aqui,
esse registro aqui, então se eu vier aqui no meu estúdio 3T, e procurar esse contato aí, pode ver que ele criou aqui um campo tags, só esse cara que tem tags, se eu vier aqui no modo de visualizar o json, eu vou ver aqui o array, então ele criou um array aqui de tags dentro desse registro,
o MongoDB é fantástico, ele vai armazenar para você literalmente o json, então tanto faz se você utilizar o upsert ou não aqui nesse caso, nesse caso aqui, caso, ah Luiz, é só uma atualização mesmo, se não tiver o registro, não é para mexer em nada, então tira ali o upsert, mas sempre veja, você não precisa necessariamente usar os campos de ID, qualquer campo que seja o único na sua tabela, você vai poder utilizar para armazenar, e aqui no fields,
é a mesma regra da aula de inserção, você pode definir, e geralmente aqui nesse caso você vai definir esse mesmo, de você querer definir os campos, ou você pode pôr aqui aquela expressão que dinamicamente verifica para você as informações, para você poder fazer a atualização,
então se eu vier aqui, por exemplo, e dar um execute nesse cara aqui, ele vai mostrar para mim a informação que ele está salva mesmo lá no banco de dados, que eu inclusive posso ver pelo
estúdio 3D aqui, então ele realmente alterou esse contato aqui e aplicou as tags, ainda aqui no contexto do update, aqui do find e update, ele não é destrutivo, o que isso significa?
E nesse registro aqui, eu tenho mais informações, eu tenho aqui, por exemplo, o nome, o campo notes, o campo country, né, então o que ele vai fazer?
Ele vai, usando o find e update, ele vai adicionar esses campos no que eu já tenho no registro.
Além disso, pessoal, você pode utilizar o find e replace, é a mesma coisa, você pode usar o upsert nele, você vai definir um campo chave para ele, você vai especificar quais campos você quer inserir, só que tem um porém.
Ele não vai pegar os registros que tem aqui, os campos que já tem, e vai adicionar o campo tags, ele vai trocar tudo pelo que tem aqui agora.
Então, por exemplo, se eu rodar esse cara aqui agora com o find e replace, eu vou, vamos dizer, perder a informação, né, ele vai rodar ali, rodou com sucesso.
Se eu venho aqui, ó, aqui agora, no meu JSON aqui, ó, e rodo, olha como é que ficou meu registro, ficou com 3 campos, ó, ou seja, ele trocou tudo, ele apagou tudo e inseriu e trocou por essa informação que está aqui.
Então, muito cuidado para utilizar o find e replace e o find e update, tá?
Na aula de inserção, eu até mostrei aqui o update, né, mas, é, esse, aquele update e o find e update, eles fazem a mesma coisa.
Só fique esperto com o find e replace, tá?
O find e replace, pessoal, você perde a informação se você utilizar ele e você não passar tudo nele, né?
Então, fica bem atento, tá, vai atualizar contato, tá, 99% das vezes você vai utilizar o find e update ou você vai utilizar lá o update, tá, o, o find e replace somente nesses casos onde você quer realmente substituir toda a informação que tem naquele registro lá por essa daqui, tá, então, ficar bem atento aí a essas diferenças do find e update pro find e replace.
Obrigado.
