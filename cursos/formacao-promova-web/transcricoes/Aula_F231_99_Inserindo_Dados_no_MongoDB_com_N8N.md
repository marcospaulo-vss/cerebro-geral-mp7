---
tipo: transcricao-aula
curso: Formação - Promova Web
especialista: Luiz Eduardo Oliveira Fonseca (Promovaweb)
modulo: "03. Integração N8N"
submodulo: "8 Integração do N8N e MongoDB (Módulo Intermediário)"
tag: "#F231"
message_id: 233
tamanho_mb: 67.25
atualizado: 2026-10-19
---

# #F231 99. Inserindo Dados no MongoDB com N8N

- **Curso:** [[cursos/formacao-promova-web/CURSO|Formação - Promova Web (Luiz Eduardo Fonseca)]]
- **Módulo:** `03. Integração N8N` | **Submódulo:** `8 Integração do N8N e MongoDB (Módulo Intermediário)`
- **Tamanho do Arquivo Original:** `67.25 MB`
- **Cérebro de Referência:** [[cerebros_referencias/Luiz_Eduardo_Promovaweb/PERFIL_E_FRAMEWORKS|Dossiê Promovaweb]]
- **Voltar ao Índice:** [[cursos/formacao-promova-web/00_INDICE_FORMACAO_PROMOVA_WEB|Índice de Aulas]]

---

## ⏱️ Transcrição Detalhada com Carimbos de Tempo

[00:00 - 00:26] Então agora que você já definiu o seu modelo de dados, você veio aqui, utilizou o node set para tratar a informação, utilizou o node code caso você queira, renomeou o campo para o campo ficar no padrão que você quer também, então é hora de inserir aqui o node do MongoDB.
[00:26 - 00:35] Pessoal, esse workflow aqui está disponível na aula para você poder fazer o download aqui, caso você queira já importar ele para poder ganhar tempo, não ter que montar tudo isso daqui.
[00:36 - 00:45] Uma vez que você inseriu aqui o node do MongoDB, você vai escolher a sua credencial, então eu vou escolher aqui o meu data lake, e eu tenho a operação.
[00:46 - 00:54] O MongoDB pessoal, ele tem alguns truques, eu tenho por exemplo o insert, o insert pessoal, você tem que pensar nele no seguinte,
[00:54 - 01:02] Eu vou utilizar ele toda vez que eu quero inserir informação, mesmo que essa informação seja repetida.
[01:03 - 01:10] Então imagina o sistema de log, onde você vai estar repetindo as vezes, várias vezes a mesma informação, em repetição.
[01:12 - 01:14] Então você vai utilizar o insert nesse cenário.
[01:15 - 01:18] Eu vou inserir, mesmo sabendo que posso duplicar.
[01:19 - 01:21] Só que isso é um problema, concorda?
[01:21 - 01:33] Porque imagina que você vai salvar, por exemplo, contato, e o contato tem um e-mail, você recebeu esse lead do Maltic, e salvou ele no seu MongoDB, utilizando aqui o insert.
[01:33 - 01:42] Quando você receber o mesmo lead do HubSpot, ele vai duplicar o contato, porque ele não vai verificar se já existe antes de inserir.
[01:43 - 01:52] Então, quando você for utilizar, dessa maneira de você poder inserir, independente se está repetido ou não, você vai utilizar o insert.
[01:53 - 02:01] Quando você precisar verificar se o contato existe antes de inserir, você vai utilizar o update.
[02:02 - 02:07] No mundo dos bancos de dados, a gente tem uma operação chamada de upsert.
[02:07 - 02:09] O upsert é o que?
[02:09 - 02:19] Eu vou definir um campo chave, então nesse meu exemplo aqui, eu vou utilizar o campo e-mail, eu vou definir o e-mail como chave, e ele vai fazer uma verificação.
[02:19 - 02:21] Existe algum contato com esse e-mail?
[02:22 - 02:22] Sim, existe.
[02:23 - 02:26] Então ele vai atualizar aquele contato, ele não vai duplicar a informação.
[02:27 - 02:31] Caso não exista nenhum contato com aquele e-mail, então ele vai lá e insere.
[02:32 - 02:38] Então o próprio banco MongoDB já faz para você essa verificação, para você não ter que repetir a informação.
[02:39 - 02:45] Então tendo ali um campo chave, que pode ser o e-mail, o telefone, o CPF, um pedido, por exemplo, pode ser o número do pedido.
[02:46 - 02:51] Você pode utilizar esse campo para falar assim, olha Mongo, se tiver, atualiza, se não tiver, cria.
[02:51 - 02:58] Então lembra sempre disso, vai inserir e não importa a repetição, é o insert.
[02:58 - 03:05] Agora se você for inserir, mas você não quer duplicar, você usa o update e marca aqui a opção de upsert.
[03:06 - 03:08] Aqui eu vou definir a minha coleção.
[03:09 - 03:14] Então lá no meu estúdio 3T, eu criei a coleção chamada Customers.
[03:14 - 03:20] Então eu vou informar o banco, olha, eu quero trabalhar com a coleção Customers.
[03:21 - 03:23] Tudo certinho tem aqui, né?
[03:23 - 03:24] Então eu criei a coleção Customers.
[03:25 - 03:31] Eu vou escolher qual que vai ser a minha chave de inserção.
[03:31 - 03:33] Eu tenho aqui o meu Customer ID.
[03:33 - 03:37] Então eu vou falar, olha, Mongo, é o Customer ID.
[03:37 - 03:47] Quando eu jogar a informação no Mongo, se existir, ele atualiza, se não existir, ele insere baseado nesse campo Customers.
[03:47 - 03:50] E aqui vem mais uma dica de ouro para vocês.
[03:51 - 03:59] O MongoDB, assim como a maioria dos bancos de dados aqui existentes no N2N, eu tenho que informar manualmente todos os campos que eu quero.
[03:59 - 04:05] Então eu tenho que vir aqui e colocar name, email, notes e assim vai.
[04:06 - 04:07] Tem dois problemas aí, pessoal.
[04:08 - 04:10] Nem sempre a informação vem assim.
[04:11 - 04:16] Desse modo aqui, ele foi feito dessa maneira para que você mantenha o padrão.
[04:17 - 04:19] Acontece que às vezes não tem padrão.
[04:20 - 04:26] Por exemplo, um e-commerce, ele vai mandar para você um webhook, um JSON ali no webhook.
[04:27 - 04:32] Só que pode ser que dependendo da forma de pagamento, ele insira alguns campos a mais.
[04:33 - 04:40] Então, vamos supor que a pessoa optou por entregar o pedido por uma operadora de entrega.
[04:41 - 04:42] Pode ser que ele crie alguns campos a mais.
[04:43 - 04:44] E aí, como é que eu vou fazer aqui?
[04:45 - 04:49] Então, utiliza esse modo aqui de você inserir manualmente,
[04:50 - 04:55] ou inserir ou atualizar manualmente, caso você queira manter um padrão de campos.
[04:56 - 05:03] Como geralmente não é isso que acontece, eu vou pôr um código aqui e está aqui para você estar na aula, essa expressão.
[05:04 - 05:08] Eu tenho como dinamicamente definir os campos.
[05:08 - 05:10] Então, eu vou criar uma expressão aqui.
[05:10 - 05:13] Eu vou usar o JSON, ele é um objeto do JavaScript.
[05:13 - 05:15] Então, eu vou utilizar a classe Object.
[05:16 - 05:17] Eu vou usar o método Keys.
[05:18 - 05:24] O método Keys, ele pega todas as propriedades de um objeto.
[05:24 - 05:27] O JSON aqui, ele é o que está entrando no meu Node.
[05:28 - 05:32] Então, eu estou buscando todas as propriedades desse objeto JSON.
[05:33 - 05:41] Eu vou dar um join aqui nele, para poder juntar ele, separado por vírgula.
[05:41 - 05:42] Então, eu dei um join.
[05:42 - 05:45] Esse código, pessoal, está aqui na aula, para você poder copiar.
[05:45 - 05:46] Então, o que acontece?
[05:46 - 05:48] Pode ver que ele criou todos os campos aqui para mim.
[05:49 - 05:52] Então, independentemente de quais são as propriedades que tem aqui,
[05:53 - 05:58] eu estou informando para o Node aqui, que é para ele mapear todos os campos que estão aqui e inserir.
[05:58 - 06:01] Se nesse cara de baixo tiver campo diferente, beleza.
[06:01 - 06:07] Na hora que for inserir esse cara aqui, ele vai mapear os campos desse cara e vai inserir.
[06:07 - 06:11] Então, isso aqui é uma dica que eu dou para vocês, para que vocês não percam nenhuma informação.
[06:11 - 06:12] E fica a dica, né?
[06:13 - 06:14] Quer manter um padrão?
[06:14 - 06:15] Põe manualmente.
[06:16 - 06:21] Se o que você está recebendo não tem padrão, então utiliza aqui esse Snippet, tá?
[06:21 - 06:23] Então, só para resumir o que a gente fez aqui.
[06:24 - 06:28] Coloquei a operação de Update, porque eu não quero duplicar a informação.
[06:28 - 06:30] Então, não é só um Insert, né?
[06:30 - 06:36] Eu vou utilizar o Customer ID como chave, o que significa que se já existir esse contato, ele atualiza.
[06:37 - 06:38] Se não existir, ele cria.
[06:38 - 06:41] Eu defini aqui o que eu quero na minha coleção Customers.
[06:41 - 06:47] Quando eu rodar aqui o Update, o comando de Execute, ele vai fazer o quê?
[06:48 - 06:50] Ele vai inserir para você lá todos os dados.
[06:51 - 06:56] Se você vem aqui no seu Estúdio 3D e você clicar no botão direito e abrir aqui o IntelliShell,
[06:57 - 06:58] ele vai fazer uma pesquisa.
[06:58 - 07:02] Lá no curso de Fundamentos tem todas essas questões aqui de pesquisa, né?
[07:02 - 07:04] E está aqui, salvou as informações.
[07:05 - 07:06] E aqui eu deixei um truque para vocês, né?
[07:07 - 07:09] Para vocês verem como é que funciona a questão do Update.
[07:09 - 07:11] Então, como não tinha nada na tabela, ele inseriu.
[07:12 - 07:14] Só que daí eu falei, nossa, eu esqueci de um campo.
[07:15 - 07:17] O campo Created é Data.
[07:17 - 07:21] Olha só, ele salvou o campo Customers ID como Number.
[07:22 - 07:27] Ele criou um campo Underline ID, que é um campo interno do MongoDB.
[07:27 - 07:29] Não tem como você mexer nesse campo.
[07:29 - 07:30] Esse campo é de controle dele.
[07:31 - 07:32] Aqui no próprio NTN, ele mostra.
[07:33 - 07:35] Então, não tem o que fazer em relação a isso, tá?
[07:35 - 07:37] O meu Customers ID está lá.
[07:38 - 07:41] Por isso eu dei a dica para vocês de não utilizar um campo com nome de ID, né?
[07:42 - 07:46] Renomeia os seus IDs para outro nome, para não confundir, tá bom?
[07:46 - 07:50] Mas eu falei, nossa, Luiz, eu queria colocar o meu campo Data como Data.
[07:50 - 07:51] Por quê?
[07:51 - 07:52] Porque senão eu não consigo fazer.
[07:52 - 07:55] Está como um String, eu não consigo fazer nenhum tipo de operação com esse campo.
[07:56 - 08:04] A vantagem de utilizar o Update com o Upsert é que eu posso rodar quantas vezes eu quiser isso daqui,
[08:04 - 08:07] que agora ele não vai inserir mais, ele vai atualizar.
[08:08 - 08:10] Então, se eu vier aqui no meu...
[08:10 - 08:11] Eu rodei de novo, né?
[08:11 - 08:15] Então, se eu vier aqui agora e rodar o Play aqui, ó, vão estar aqui os mesmos registros.
[08:15 - 08:18] Os mesmos cinco registros que ele inseriu.
[08:18 - 08:19] Ele não duplicou nada.
[08:20 - 08:25] Aqui no MongoDB, pessoal, você tem que fazer manualmente e informar para ele quais são os campos Data
[08:25 - 08:28] para o Node poder fazer a conversão.
[08:29 - 08:33] Então, aqui em Date Fields, ó, você vai vir aqui em Opções, Date Fields,
[08:33 - 08:38] e você vai informar quais são os campos que você quer informar para ele como Data.
[08:38 - 08:40] Então, eu vou pôr aqui o Created, ó.
[08:41 - 08:42] É o meu campo Data aqui, né?
[08:42 - 08:45] Então, agora quando eu rodar isso daqui, o que vai acontecer?
[08:45 - 08:48] Ele vai atualizar esse campo para mim, né?
[08:48 - 08:49] Então, se eu voltar aqui, ó, rodou.
[08:50 - 08:53] Eu venho aqui no meu Studio 3T, ó, está como String, né?
[08:53 - 08:55] O meu campo Data.
[08:55 - 08:58] Quando eu rodar o Play aqui, ó, ele vem como Data do MongoDB agora, né?
[08:58 - 08:59] O Use Date.
[09:00 - 09:02] Então, para vocês verem como é que é poderoso esse Upsert aqui.
[09:03 - 09:05] Esse Update com o parâmetro Upsert.
[09:06 - 09:07] Se não existe, ele insere.
[09:07 - 09:08] Se existe, ele atualiza.
[09:09 - 09:13] Então, eu consegui inserir informação, mudei de ideia, eu quero mudar o que eu inseri.
[09:14 - 09:17] Então, o Upsert, ele resolve para vocês esses dois problemas, tá?
[09:17 - 09:18] Bem simples, né?
[09:18 - 09:25] Você pode, agora que você salvou, você poderia continuar o seu Workflow aqui, já sabendo que esse download está salvo no MongoDB.
[09:26 - 09:30] O maior valor do MongoDB aqui no mundo do NTN é justamente esse.
[09:31 - 09:35] A gente vai explorar aqui na promo web ainda o AppSmit, que vai fazer muito uso aqui do MongoDB.
[09:36 - 09:37] Mas o mais legal é isso, né?
[09:37 - 09:43] Eu recebo uma informação no Workflow, eu venho aqui, armazeno essa informação dentro de um banco de dados,
[09:43 - 09:47] trato a informação, coloco o data como data, coloco o número como número, né?
[09:47 - 09:51] E aí eu posso continuar o meu Workflow, tendo a certeza que essa informação aqui está salva.
[09:52 - 09:55] Então, você pode utilizar isso daqui em diversos cenários, né?
[09:56 - 09:59] Você atualizou um lead do Mautico, você pode salvar aqui o ID do contato.
[09:59 - 10:02] Você criou um lead em algum lugar, você pode salvar aqui.
[10:02 - 10:08] Você mandou uma mensagem do WhatsApp, você pode salvar aqui a mensagem que você mandou e ter um histórico, por exemplo, né?
[10:08 - 10:11] Então, super simples de utilizar o MongoDB, pessoal.
[10:12 - 10:13] Utiliza bastante mesmo.
[10:13 - 10:16] Eu faço uso extensivo disso aqui nas minhas automações aqui.
[10:16 - 10:20] A maioria dos meus clientes, eu implementei o MongoDB para eles, né?
[10:20 - 10:22] E pode ver que é muito legal.
[10:22 - 10:28] Instala aqui o Estúdio 3T para você poder acompanhar as informações que você veio aqui e inseriu, né?
[10:28 - 10:29] E é isso, né?
[10:29 - 10:32] Essa aqui é a parte de inserção de dados do MongoDB.

---

## 📄 Transcrição Integral Contínua

Então agora que você já definiu o seu modelo de dados, você veio aqui, utilizou o node set para tratar a informação, utilizou o node code caso você queira, renomeou o campo para o campo ficar no padrão que você quer também, então é hora de inserir aqui o node do MongoDB.
Pessoal, esse workflow aqui está disponível na aula para você poder fazer o download aqui, caso você queira já importar ele para poder ganhar tempo, não ter que montar tudo isso daqui.
Uma vez que você inseriu aqui o node do MongoDB, você vai escolher a sua credencial, então eu vou escolher aqui o meu data lake, e eu tenho a operação.
O MongoDB pessoal, ele tem alguns truques, eu tenho por exemplo o insert, o insert pessoal, você tem que pensar nele no seguinte,
Eu vou utilizar ele toda vez que eu quero inserir informação, mesmo que essa informação seja repetida.
Então imagina o sistema de log, onde você vai estar repetindo as vezes, várias vezes a mesma informação, em repetição.
Então você vai utilizar o insert nesse cenário.
Eu vou inserir, mesmo sabendo que posso duplicar.
Só que isso é um problema, concorda?
Porque imagina que você vai salvar, por exemplo, contato, e o contato tem um e-mail, você recebeu esse lead do Maltic, e salvou ele no seu MongoDB, utilizando aqui o insert.
Quando você receber o mesmo lead do HubSpot, ele vai duplicar o contato, porque ele não vai verificar se já existe antes de inserir.
Então, quando você for utilizar, dessa maneira de você poder inserir, independente se está repetido ou não, você vai utilizar o insert.
Quando você precisar verificar se o contato existe antes de inserir, você vai utilizar o update.
No mundo dos bancos de dados, a gente tem uma operação chamada de upsert.
O upsert é o que?
Eu vou definir um campo chave, então nesse meu exemplo aqui, eu vou utilizar o campo e-mail, eu vou definir o e-mail como chave, e ele vai fazer uma verificação.
Existe algum contato com esse e-mail?
Sim, existe.
Então ele vai atualizar aquele contato, ele não vai duplicar a informação.
Caso não exista nenhum contato com aquele e-mail, então ele vai lá e insere.
Então o próprio banco MongoDB já faz para você essa verificação, para você não ter que repetir a informação.
Então tendo ali um campo chave, que pode ser o e-mail, o telefone, o CPF, um pedido, por exemplo, pode ser o número do pedido.
Você pode utilizar esse campo para falar assim, olha Mongo, se tiver, atualiza, se não tiver, cria.
Então lembra sempre disso, vai inserir e não importa a repetição, é o insert.
Agora se você for inserir, mas você não quer duplicar, você usa o update e marca aqui a opção de upsert.
Aqui eu vou definir a minha coleção.
Então lá no meu estúdio 3T, eu criei a coleção chamada Customers.
Então eu vou informar o banco, olha, eu quero trabalhar com a coleção Customers.
Tudo certinho tem aqui, né?
Então eu criei a coleção Customers.
Eu vou escolher qual que vai ser a minha chave de inserção.
Eu tenho aqui o meu Customer ID.
Então eu vou falar, olha, Mongo, é o Customer ID.
Quando eu jogar a informação no Mongo, se existir, ele atualiza, se não existir, ele insere baseado nesse campo Customers.
E aqui vem mais uma dica de ouro para vocês.
O MongoDB, assim como a maioria dos bancos de dados aqui existentes no N2N, eu tenho que informar manualmente todos os campos que eu quero.
Então eu tenho que vir aqui e colocar name, email, notes e assim vai.
Tem dois problemas aí, pessoal.
Nem sempre a informação vem assim.
Desse modo aqui, ele foi feito dessa maneira para que você mantenha o padrão.
Acontece que às vezes não tem padrão.
Por exemplo, um e-commerce, ele vai mandar para você um webhook, um JSON ali no webhook.
Só que pode ser que dependendo da forma de pagamento, ele insira alguns campos a mais.
Então, vamos supor que a pessoa optou por entregar o pedido por uma operadora de entrega.
Pode ser que ele crie alguns campos a mais.
E aí, como é que eu vou fazer aqui?
Então, utiliza esse modo aqui de você inserir manualmente,
ou inserir ou atualizar manualmente, caso você queira manter um padrão de campos.
Como geralmente não é isso que acontece, eu vou pôr um código aqui e está aqui para você estar na aula, essa expressão.
Eu tenho como dinamicamente definir os campos.
Então, eu vou criar uma expressão aqui.
Eu vou usar o JSON, ele é um objeto do JavaScript.
Então, eu vou utilizar a classe Object.
Eu vou usar o método Keys.
O método Keys, ele pega todas as propriedades de um objeto.
O JSON aqui, ele é o que está entrando no meu Node.
Então, eu estou buscando todas as propriedades desse objeto JSON.
Eu vou dar um join aqui nele, para poder juntar ele, separado por vírgula.
Então, eu dei um join.
Esse código, pessoal, está aqui na aula, para você poder copiar.
Então, o que acontece?
Pode ver que ele criou todos os campos aqui para mim.
Então, independentemente de quais são as propriedades que tem aqui,
eu estou informando para o Node aqui, que é para ele mapear todos os campos que estão aqui e inserir.
Se nesse cara de baixo tiver campo diferente, beleza.
Na hora que for inserir esse cara aqui, ele vai mapear os campos desse cara e vai inserir.
Então, isso aqui é uma dica que eu dou para vocês, para que vocês não percam nenhuma informação.
E fica a dica, né?
Quer manter um padrão?
Põe manualmente.
Se o que você está recebendo não tem padrão, então utiliza aqui esse Snippet, tá?
Então, só para resumir o que a gente fez aqui.
Coloquei a operação de Update, porque eu não quero duplicar a informação.
Então, não é só um Insert, né?
Eu vou utilizar o Customer ID como chave, o que significa que se já existir esse contato, ele atualiza.
Se não existir, ele cria.
Eu defini aqui o que eu quero na minha coleção Customers.
Quando eu rodar aqui o Update, o comando de Execute, ele vai fazer o quê?
Ele vai inserir para você lá todos os dados.
Se você vem aqui no seu Estúdio 3D e você clicar no botão direito e abrir aqui o IntelliShell,
ele vai fazer uma pesquisa.
Lá no curso de Fundamentos tem todas essas questões aqui de pesquisa, né?
E está aqui, salvou as informações.
E aqui eu deixei um truque para vocês, né?
Para vocês verem como é que funciona a questão do Update.
Então, como não tinha nada na tabela, ele inseriu.
Só que daí eu falei, nossa, eu esqueci de um campo.
O campo Created é Data.
Olha só, ele salvou o campo Customers ID como Number.
Ele criou um campo Underline ID, que é um campo interno do MongoDB.
Não tem como você mexer nesse campo.
Esse campo é de controle dele.
Aqui no próprio NTN, ele mostra.
Então, não tem o que fazer em relação a isso, tá?
O meu Customers ID está lá.
Por isso eu dei a dica para vocês de não utilizar um campo com nome de ID, né?
Renomeia os seus IDs para outro nome, para não confundir, tá bom?
Mas eu falei, nossa, Luiz, eu queria colocar o meu campo Data como Data.
Por quê?
Porque senão eu não consigo fazer.
Está como um String, eu não consigo fazer nenhum tipo de operação com esse campo.
A vantagem de utilizar o Update com o Upsert é que eu posso rodar quantas vezes eu quiser isso daqui,
que agora ele não vai inserir mais, ele vai atualizar.
Então, se eu vier aqui no meu...
Eu rodei de novo, né?
Então, se eu vier aqui agora e rodar o Play aqui, ó, vão estar aqui os mesmos registros.
Os mesmos cinco registros que ele inseriu.
Ele não duplicou nada.
Aqui no MongoDB, pessoal, você tem que fazer manualmente e informar para ele quais são os campos Data
para o Node poder fazer a conversão.
Então, aqui em Date Fields, ó, você vai vir aqui em Opções, Date Fields,
e você vai informar quais são os campos que você quer informar para ele como Data.
Então, eu vou pôr aqui o Created, ó.
É o meu campo Data aqui, né?
Então, agora quando eu rodar isso daqui, o que vai acontecer?
Ele vai atualizar esse campo para mim, né?
Então, se eu voltar aqui, ó, rodou.
Eu venho aqui no meu Studio 3T, ó, está como String, né?
O meu campo Data.
Quando eu rodar o Play aqui, ó, ele vem como Data do MongoDB agora, né?
O Use Date.
Então, para vocês verem como é que é poderoso esse Upsert aqui.
Esse Update com o parâmetro Upsert.
Se não existe, ele insere.
Se existe, ele atualiza.
Então, eu consegui inserir informação, mudei de ideia, eu quero mudar o que eu inseri.
Então, o Upsert, ele resolve para vocês esses dois problemas, tá?
Bem simples, né?
Você pode, agora que você salvou, você poderia continuar o seu Workflow aqui, já sabendo que esse download está salvo no MongoDB.
O maior valor do MongoDB aqui no mundo do NTN é justamente esse.
A gente vai explorar aqui na promo web ainda o AppSmit, que vai fazer muito uso aqui do MongoDB.
Mas o mais legal é isso, né?
Eu recebo uma informação no Workflow, eu venho aqui, armazeno essa informação dentro de um banco de dados,
trato a informação, coloco o data como data, coloco o número como número, né?
E aí eu posso continuar o meu Workflow, tendo a certeza que essa informação aqui está salva.
Então, você pode utilizar isso daqui em diversos cenários, né?
Você atualizou um lead do Mautico, você pode salvar aqui o ID do contato.
Você criou um lead em algum lugar, você pode salvar aqui.
Você mandou uma mensagem do WhatsApp, você pode salvar aqui a mensagem que você mandou e ter um histórico, por exemplo, né?
Então, super simples de utilizar o MongoDB, pessoal.
Utiliza bastante mesmo.
Eu faço uso extensivo disso aqui nas minhas automações aqui.
A maioria dos meus clientes, eu implementei o MongoDB para eles, né?
E pode ver que é muito legal.
Instala aqui o Estúdio 3T para você poder acompanhar as informações que você veio aqui e inseriu, né?
E é isso, né?
Essa aqui é a parte de inserção de dados do MongoDB.
