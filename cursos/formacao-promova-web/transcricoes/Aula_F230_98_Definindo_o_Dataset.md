---
tipo: transcricao-aula
curso: Formação - Promova Web
especialista: Luiz Eduardo Oliveira Fonseca (Promovaweb)
modulo: "03. Integração N8N"
submodulo: "8 Integração do N8N e MongoDB (Módulo Intermediário)"
tag: "#F230"
message_id: 232
tamanho_mb: 35.18
atualizado: 2026-10-19
---

# #F230 98. Definindo o Dataset

- **Curso:** [[cursos/formacao-promova-web/CURSO|Formação - Promova Web (Luiz Eduardo Fonseca)]]
- **Módulo:** `03. Integração N8N` | **Submódulo:** `8 Integração do N8N e MongoDB (Módulo Intermediário)`
- **Tamanho do Arquivo Original:** `35.18 MB`
- **Cérebro de Referência:** [[cerebros_referencias/Luiz_Eduardo_Promovaweb/PERFIL_E_FRAMEWORKS|Dossiê Promovaweb]]
- **Voltar ao Índice:** [[cursos/formacao-promova-web/00_INDICE_FORMACAO_PROMOVA_WEB|Índice de Aulas]]

---

## ⏱️ Transcrição Detalhada com Carimbos de Tempo

[00:00 - 00:29] Eu tenho aqui esse workflow de exemplo, você pode fazer o download desse workflow, está aqui na aula, está bem aqui embaixo o link do workflow, e importar aí no seu N8N, e aqui vem a primeira explicação em relação ao MongoDB, eu vou usar aqui o nosso querido e amado Customer Database, que é um node do N2N aqui para quem vai fazer alguma explicação, ele cria ali algumas informações, alguns registros,
[00:30 - 00:58] e eu vou utilizar esse node como exemplo aqui para vocês, então ele vai gerar para mim aqui, alguns dados fake, vamos dizer assim, algumas informações falsas, e aqui pessoal, vem a primeira grande dica para vocês utilizarem o N9N com o MongoDB, lá no curso de fundamentos, também no curso de modelagem de dados, tem algumas aulas que eu falo assim, vamos tratar a informação antes de armazenar ela, pode ver aqui alguns pequenos detalhes pessoal,
[00:58 - 01:21] olha, o ID é um número, só que ele não está como um número aqui, ele está como uma string, então ele não está como um número, outro ponto importante também, em relação a integração do MongoDB, é que não é uma boa prática, você salvar no MongoDB, um campo chamado ID, não recomendo que você faça isso,
[01:21 - 01:38] porque o MongoDB, porque o MongoDB ele tem um campo chamado underline ID, e muitas integrações, inclusive o próprio Ntn aqui, ele pode se confundir aí com ID, o underline ID, então não é uma boa prática, tá, você salvar um ID, um campo ID, no seu MongoDB,
[01:38 - 01:56] então aqui eu criei um campo chamado modelo, nesse campo, nesse dataset modelo, o que eu fiz? Eu peguei esse campo ID, e eu transformei ele em número, então eu utilizei aqui a funçãozinha number, só para transformar aquele texto,
[01:56 - 02:03] aquela string em um campo numérico, aqui no Ntn, no modo JSON aqui, você vai ver as informações numéricas verdes, né,
[02:03 - 02:06] a string sempre vai ser azul, né, o texto sempre vai ser azul,
[02:07 - 02:21] Então nesse campo modelo, antes de você inserir informações no MongoDB, aconselho que você padronize nome de campo, que você padronize a informação, verifica, por exemplo, né, o campo country, tá tudo em maiúsculo, né,
[02:21 - 02:29] faça essa verificação lá no curso do Fundamentos, lá também no curso de modelagem de dados, dou essas dicas para vocês, e aqui no Ntn é facílimo de fazer, né,
[02:29 - 02:40] que é fantástico, você pode utilizar o Node Code, se você é familiarizado com ele, você pode utilizar o Node Set, também, para você poder vir aqui e montar o seu modelo de dados, tá,
[02:40 - 02:51] e aqui, por exemplo, eu poderia não salvar algumas informações, por exemplo, o campo Notas, né, eu não quero o campo Notas, então você poderia utilizar aqui o Keep Only Set,
[02:51 - 02:59] e você vai criando aqui nesse lado, só os campos que você quer desse lado, né, então essa opção aqui do Keep Only Set,
[02:59 - 03:07] ele não vai trazer tudo para cá, ele só vai manter o que eu configurei aqui, então eu posso configurar aqui o campo e-mail, por exemplo,
[03:08 - 03:19] aí eu venho aqui, arrasto o e-mail, e eu posso configurar o campo Name, arrasto aqui o Name, e eu vou montando o meu dataset, né,
[03:19 - 03:27] a informação que eu vou salvar no Mongo, lembrando que o Mongo vai salvar o JSON mesmo, né, o que tiver aqui, ele vai salvar desse jeitinho lá,
[03:27 - 03:34] então, é uma dica para vocês, nesse caso aqui, eu quero salvar tudo mesmo, tá, acontece você querer salvar tudo,
[03:34 - 03:38] mas escolhe bem o que você salva, às vezes tem informação que você não precisa,
[03:38 - 03:43] para que vai armazenar uma coisa que você não precisa, né, então, e também fica atento em relação
[03:43 - 03:48] à formatação, à padronização, né, viu que tem um número, ele não está como número,
[03:48 - 03:58] passa aqui a funçãozinha Number, lá no curso de, aqui na Universidade de NTN vai ter o curso de processamento de dados com Node Code, né,
[03:58 - 04:04] então lá tem uma série de funções aqui, que você pode utilizar para processar a informação, fazer conversão, etc.
[04:05 - 04:12] Então, essa aqui é a primeira dica, né, você montar aqui o seu modelo, o seu model, antes de você armazenar isso,
[04:12 - 04:20] e como eu tenho um campo ID e eu não quero o campo ID, você pode utilizar o Node Rename Keys, né,
[04:20 - 04:30] então eu vou renomear o campo ID para User ID, ou no meu caso, eu vou como Customer, Customer ID,
[04:30 - 04:37] então esse Node Rename Keys serve para fazer isso, a função dele é só essa, é pegar um campo que está aqui e dar um outro nome para ele,
[04:37 - 04:43] então, agora eu tenho aqui nome, e-mail, notas, country, data de criação e o Customer ID, né,
[04:43 - 04:49] transformou aquele ID num Customer ID para mim, então, usando o Node 7 e usando o Rename Keys,
[04:50 - 04:56] você pode montar um modelinho para salvar no Mongo, tá, fica a seu critério, pessoal, isso aqui é só uma recomendação,
[04:56 - 05:00] Luiz, estou obrigado a fazer isso? Não, você pode pegar a informação e salvá-la como você quiser no Mongo,
[05:01 - 05:05] para ele está tudo bem, mas isso aqui, pessoal, é um detalhezinho que faz toda a diferença,
[05:05 - 05:09] então, vai armazenar ali um cadastro de cliente, vai armazenar uma informação de pedido,
[05:09 - 05:14] converte lá o número do pedido para número, converte o valor do pedido para número, né,
[05:15 - 05:18] faz, trata um pouco a informação antes de alimentar o banco de dados,
[05:19 - 05:23] muitas das informações desses bancos de dados aqui, lá na frente, a gente vai ver no curso do AppSmith,
[05:24 - 05:30] então, dá para você poder manipular informações pelo NTN e também manipular e visualizar as informações
[05:30 - 05:35] de um banco de dados do MongoDB pelo AppSmith, então, pensa nessa jogadinha, né,
[05:35 - 05:44] agora pode ser que não tenha tanto sentido, mas armazena para o futuro e se preocupa em salvar o tipo de dado certo na informação, tá bom?

---

## 📄 Transcrição Integral Contínua

Eu tenho aqui esse workflow de exemplo, você pode fazer o download desse workflow, está aqui na aula, está bem aqui embaixo o link do workflow, e importar aí no seu N8N, e aqui vem a primeira explicação em relação ao MongoDB, eu vou usar aqui o nosso querido e amado Customer Database, que é um node do N2N aqui para quem vai fazer alguma explicação, ele cria ali algumas informações, alguns registros,
e eu vou utilizar esse node como exemplo aqui para vocês, então ele vai gerar para mim aqui, alguns dados fake, vamos dizer assim, algumas informações falsas, e aqui pessoal, vem a primeira grande dica para vocês utilizarem o N9N com o MongoDB, lá no curso de fundamentos, também no curso de modelagem de dados, tem algumas aulas que eu falo assim, vamos tratar a informação antes de armazenar ela, pode ver aqui alguns pequenos detalhes pessoal,
olha, o ID é um número, só que ele não está como um número aqui, ele está como uma string, então ele não está como um número, outro ponto importante também, em relação a integração do MongoDB, é que não é uma boa prática, você salvar no MongoDB, um campo chamado ID, não recomendo que você faça isso,
porque o MongoDB, porque o MongoDB ele tem um campo chamado underline ID, e muitas integrações, inclusive o próprio Ntn aqui, ele pode se confundir aí com ID, o underline ID, então não é uma boa prática, tá, você salvar um ID, um campo ID, no seu MongoDB,
então aqui eu criei um campo chamado modelo, nesse campo, nesse dataset modelo, o que eu fiz? Eu peguei esse campo ID, e eu transformei ele em número, então eu utilizei aqui a funçãozinha number, só para transformar aquele texto,
aquela string em um campo numérico, aqui no Ntn, no modo JSON aqui, você vai ver as informações numéricas verdes, né,
a string sempre vai ser azul, né, o texto sempre vai ser azul,
Então nesse campo modelo, antes de você inserir informações no MongoDB, aconselho que você padronize nome de campo, que você padronize a informação, verifica, por exemplo, né, o campo country, tá tudo em maiúsculo, né,
faça essa verificação lá no curso do Fundamentos, lá também no curso de modelagem de dados, dou essas dicas para vocês, e aqui no Ntn é facílimo de fazer, né,
que é fantástico, você pode utilizar o Node Code, se você é familiarizado com ele, você pode utilizar o Node Set, também, para você poder vir aqui e montar o seu modelo de dados, tá,
e aqui, por exemplo, eu poderia não salvar algumas informações, por exemplo, o campo Notas, né, eu não quero o campo Notas, então você poderia utilizar aqui o Keep Only Set,
e você vai criando aqui nesse lado, só os campos que você quer desse lado, né, então essa opção aqui do Keep Only Set,
ele não vai trazer tudo para cá, ele só vai manter o que eu configurei aqui, então eu posso configurar aqui o campo e-mail, por exemplo,
aí eu venho aqui, arrasto o e-mail, e eu posso configurar o campo Name, arrasto aqui o Name, e eu vou montando o meu dataset, né,
a informação que eu vou salvar no Mongo, lembrando que o Mongo vai salvar o JSON mesmo, né, o que tiver aqui, ele vai salvar desse jeitinho lá,
então, é uma dica para vocês, nesse caso aqui, eu quero salvar tudo mesmo, tá, acontece você querer salvar tudo,
mas escolhe bem o que você salva, às vezes tem informação que você não precisa,
para que vai armazenar uma coisa que você não precisa, né, então, e também fica atento em relação
à formatação, à padronização, né, viu que tem um número, ele não está como número,
passa aqui a funçãozinha Number, lá no curso de, aqui na Universidade de NTN vai ter o curso de processamento de dados com Node Code, né,
então lá tem uma série de funções aqui, que você pode utilizar para processar a informação, fazer conversão, etc.
Então, essa aqui é a primeira dica, né, você montar aqui o seu modelo, o seu model, antes de você armazenar isso,
e como eu tenho um campo ID e eu não quero o campo ID, você pode utilizar o Node Rename Keys, né,
então eu vou renomear o campo ID para User ID, ou no meu caso, eu vou como Customer, Customer ID,
então esse Node Rename Keys serve para fazer isso, a função dele é só essa, é pegar um campo que está aqui e dar um outro nome para ele,
então, agora eu tenho aqui nome, e-mail, notas, country, data de criação e o Customer ID, né,
transformou aquele ID num Customer ID para mim, então, usando o Node 7 e usando o Rename Keys,
você pode montar um modelinho para salvar no Mongo, tá, fica a seu critério, pessoal, isso aqui é só uma recomendação,
Luiz, estou obrigado a fazer isso? Não, você pode pegar a informação e salvá-la como você quiser no Mongo,
para ele está tudo bem, mas isso aqui, pessoal, é um detalhezinho que faz toda a diferença,
então, vai armazenar ali um cadastro de cliente, vai armazenar uma informação de pedido,
converte lá o número do pedido para número, converte o valor do pedido para número, né,
faz, trata um pouco a informação antes de alimentar o banco de dados,
muitas das informações desses bancos de dados aqui, lá na frente, a gente vai ver no curso do AppSmith,
então, dá para você poder manipular informações pelo NTN e também manipular e visualizar as informações
de um banco de dados do MongoDB pelo AppSmith, então, pensa nessa jogadinha, né,
agora pode ser que não tenha tanto sentido, mas armazena para o futuro e se preocupa em salvar o tipo de dado certo na informação, tá bom?
