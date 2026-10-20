---
tipo: transcricao-aula
curso: Formação - Promova Web
especialista: Luiz Eduardo Oliveira Fonseca (Promovaweb)
modulo: "03. Integração N8N"
submodulo: ""
tag: "#F375"
message_id: 377
tamanho_mb: 40.87
atualizado: 2026-10-19
---

# #F375 10. Usando Dados de Testes no Workflow

- **Curso:** [[cursos/formacao-promova-web/CURSO|Formação - Promova Web (Luiz Eduardo Fonseca)]]
- **Módulo:** `03. Integração N8N`
- **Tamanho do Arquivo Original:** `40.87 MB`
- **Cérebro de Referência:** [[cerebros_referencias/Luiz_Eduardo_Promovaweb/PERFIL_E_FRAMEWORKS|Dossiê Promovaweb]]
- **Voltar ao Índice:** [[cursos/formacao-promova-web/00_INDICE_FORMACAO_PROMOVA_WEB|Índice de Aulas]]

---

## ⏱️ Transcrição Detalhada com Carimbos de Tempo

[00:00 - 00:21] Pessoal, e como a N8N usa o JSON, isso aí permite também uma outra facilidade para a gente, que é a seguinte, vocês vão ver ao longo do curso, que vocês vão, conforme vocês vão utilizando a ferramenta, vocês vão querendo pegar alguns atalhos, tá?
[00:21 - 00:31] Quando vocês forem montar um workflow, a gente vai montar vários workflows ao longo do curso, vocês vão ter que ter dados de teste, ou seja, um JSON de teste.
[00:32 - 00:45] Então, por exemplo, eu quero pegar aqui esse meu pedido, e eu não vou, não é legal, pessoal, toda vez que você quiser testar o seu workflow, você vai lá na loja da Trey e cria um pedido.
[00:45 - 00:51] Às vezes, não é viável, porque às vezes você nem tem acesso, ou às vezes nem pode fazer.
[00:52 - 00:59] Tem sistema que eu rodo aqui, porque é um monte de pessoal que está em produção mesmo, então não tem como fazer um negócio fake lá, vamos dizer assim, né?
[01:00 - 01:10] O que a N8N fez, pessoal? Eu posso vir aqui, eu posso copiar um exemplo desse JSON, e aqui eu vou aplicar um termo para vocês, que é o payload.
[01:10 - 01:17] O payload, pessoal, é a informação que está entrando no sistema, tá?
[01:17 - 01:24] Então, o Trey está me mandando um webhook, o Maltic me mandou um lead, o Hotmart me mandou um pedido.
[01:24 - 01:28] O que ele mandou para mim, eu chamo de payload, tá?
[01:29 - 01:34] Então, esses dados aqui, que pode ser um pedido do Hotmart, pode ser um envio de formulário, qualquer informação.
[01:35 - 01:43] Toda vez que eu for criar lá, eu vou ter que ir lá no Trey, fazer todo o processo, na minha loja, criar um pedido, eu vou receber aqui, aí eu vou ter que ir lá, vou ter que apagar o pedido.
[01:44 - 01:44] Não.
[01:44 - 01:52] Vocês vão pegar, vocês vão fazer isso uma vez só, vai copiar aqui o JSON, vocês vão poder abrir aqui esse node, ó, e tem esse lapisinho aqui em cima.
[01:53 - 01:58] Que você vai poder vir aqui e colar esses dados.
[01:58 - 02:07] Então, você está fixando nesse node, ó, eu fixei nesse node, um exemplo de como que é o payload que eu espero, tá?
[02:07 - 02:18] Então, você pode, isso por exemplo, nesse node manual, você pode utilizar o node webhook, todos os nodes do NHN tem esse lapisinho aqui, ó, para você vir aqui e chumbar uma informação.
[02:19 - 02:27] Então, a hora que eu apertar aqui e testar, eu não vou ter que ir lá criar um pedido, ele já começou o workflow para mim com esse modelinho que eu coloquei de informação aqui.
[02:27 - 02:39] E o interessante, pessoal, é o seguinte, isso é muito bom para homologar o sistema, porque quando estiver em produção, ele não vai usar esse que você fixou aqui, ele vai usar a informação que chegou em produção.
[02:40 - 02:51] Nesse modo que eu estou, que é o modo desenvolvimento, é o modo que eu vou apertar esse botão aqui, ó, essas informações que eu fixei aqui, elas só vão funcionar quando eu apertar esse botão aqui.
[02:51 - 02:58] Então, é legal, porque em produção não vai atrapalhar o seu workflow, mas em desenvolvimento, ó, você apertou um botão e já começa a rodar.
[02:58 - 03:09] Isso aqui, pessoal, vai por mim, usa bastante daqui, porque ajuda você a economizar um tempão, ajuda na paciência de vocês aí, ajuda na vibe de vocês, de trabalhar com a ferramenta, né?
[03:09 - 03:14] E é um grande atrativo aí, até para os olhos leigos, né?
[03:14 - 03:17] Então, às vezes você não tem acesso ao sistema, às vezes você não tem muita informação, né?
[03:17 - 03:19] Às vezes você está montando uma coisa no escuro.
[03:19 - 03:23] Pessoal, o que eu já montei de workflow no escuro, que é o cliente não me dá nada.
[03:23 - 03:27] Eu tinha que entregar para ele um arquivo do workflow, mas eu não tinha acesso a nada.
[03:27 - 03:33] Então, eu ia lá na documentação, copiava lá o JSON da documentação deles, colocava aqui e trabalhava com ele assim.
[03:34 - 03:35] Então, é muito comum, pessoal.
[03:35 - 03:38] Esse universo aí, ele é maravilhoso por causa disso, né?
[03:38 - 03:40] Mas é um recurso muito interessante.
[03:41 - 03:46] Nesse caso aqui, pessoal, eu copiei uma informação externa e coloquei aqui, tá bom?
[03:47 - 03:50] Existe uma segunda opção, eu vou pôr para vocês aqui, ó.
[03:51 - 03:53] Deixa eu pôr aqui o Customer Data Store.
[03:54 - 03:56] Que é o seguinte, eu posso rodar o Node.
[03:56 - 03:58] Então, eu vim aqui e rodei o Node qualquer, tá?
[03:59 - 04:03] Se você abrir o Node, vai ter esse cara aqui, ó, que é o PinData.
[04:03 - 04:04] Ele faz a mesma coisa.
[04:05 - 04:09] A diferença é que no lapizinho, eu peguei uma informação externa e joguei na NetN.
[04:09 - 04:14] No PinData, eu estou pegando algo que o próprio NetN processou e eu estou congelando.
[04:14 - 04:17] Então, se eu apertar aqui, ó, é o mesmo efeito.
[04:17 - 04:21] A hora que eu rodar esse cara aqui, ele não vai buscar nada em lugar nenhum.
[04:21 - 04:26] Ele vai jogar para frente, aqui para o meu workflow, esses dados que eu congelei aqui.
[04:27 - 04:30] De novo, sempre no ambiente de desenvolvimento, no ambiente de produção,
[04:30 - 04:33] o Oriente vai ignorar esses dados que você congelou aqui.
[04:33 - 04:38] Então, você pode manualmente pegar um JSON e injetar num Node,
[04:39 - 04:42] ou você pode pegar o próprio resultado do Node, que foi processado aqui, e salvar.
[04:43 - 04:45] Quando que é legal usar isso daqui, pessoal?
[04:45 - 04:47] Vou dar um exemplo, o OpenAI.
[04:47 - 04:50] Você está montando lá uma integração do OpenAI, que consome dinheiro.
[04:52 - 04:57] Toda vez que você for rodar o Node, ele chamar a API para dar o mesmo resultado, não compensa.
[04:58 - 04:58] Por quê?
[04:58 - 05:00] Você está gastando dinheiro para ter a mesma resposta.
[05:01 - 05:03] Então, já vem aqui, ó, e já congela a resposta.
[05:03 - 05:07] Ele não vai chamar mais a API nenhuma, ele já tem salvo aqui uma resposta dela.
[05:07 - 05:09] Então, ele vai sempre utilizar ela.
[05:09 - 05:10] É só um exemplo, tá, gente?
[05:11 - 05:16] Às vezes, você vai criar lead em sistema, e você fica lá, lead 1, lead 2, lead 3, lead 4, lead 5.
[05:17 - 05:17] Não precisa.
[05:17 - 05:21] Cria um lead, vem aqui, ó, e pina.
[05:21 - 05:30] Então, esse Node vai considerar que ele criou um lead, você vai ter uma resposta com o que você precisa do Node, para você poder continuar o seu workflow.
[05:31 - 05:45] Então, ao longo do curso, a gente vai usar bastante esse recurso aqui, mas assiste essa aula de novo, olha para os seus workflows aí, tenta aplicar essa regrinha de tanto pinar dado externo, ou você pinar os dados que são do próprio workflow.
[05:45 - 05:52] Fica até mais rápido para rodar o seu workflow, o link que você está desenvolvendo ele, e você consome menos APIs de modo desnecessário.
[05:53 - 05:54] Consome menos crédito.
[05:54 - 06:04] Imagina um sistema que está montando de validação de e-mail, que toda vez que eu apertar esse botão aqui, ó, e você aperta muitas vezes esse botão aqui, ele vai validar o e-mail e vai consumir um crédito seu.
[06:04 - 06:07] Só de teste, ele vai ser em crédito fácil para desenvolver um workflow.
[06:08 - 06:08] Então, não precisa.
[06:08 - 06:12] Você vem aqui, pina, o NHN não vai processar esse Node.
[06:12 - 06:17] Ele vai, só vai jogar para frente aqui os dados que foram pinados.
[06:17 - 06:19] Então, você vai ter uma economia aí.
[06:19 - 06:24] Economia de tempo e, dependendo do que você está montando aí, uma economia de dinheiro também, tá pessoal?
[06:24 - 06:26] Então, é um recurso bem legal aqui.
[06:26 - 06:31] Ajuda até mesmo a documentação aqui dos seus nodes, tá bom?

---

## 📄 Transcrição Integral Contínua

Pessoal, e como a N8N usa o JSON, isso aí permite também uma outra facilidade para a gente, que é a seguinte, vocês vão ver ao longo do curso, que vocês vão, conforme vocês vão utilizando a ferramenta, vocês vão querendo pegar alguns atalhos, tá?
Quando vocês forem montar um workflow, a gente vai montar vários workflows ao longo do curso, vocês vão ter que ter dados de teste, ou seja, um JSON de teste.
Então, por exemplo, eu quero pegar aqui esse meu pedido, e eu não vou, não é legal, pessoal, toda vez que você quiser testar o seu workflow, você vai lá na loja da Trey e cria um pedido.
Às vezes, não é viável, porque às vezes você nem tem acesso, ou às vezes nem pode fazer.
Tem sistema que eu rodo aqui, porque é um monte de pessoal que está em produção mesmo, então não tem como fazer um negócio fake lá, vamos dizer assim, né?
O que a N8N fez, pessoal? Eu posso vir aqui, eu posso copiar um exemplo desse JSON, e aqui eu vou aplicar um termo para vocês, que é o payload.
O payload, pessoal, é a informação que está entrando no sistema, tá?
Então, o Trey está me mandando um webhook, o Maltic me mandou um lead, o Hotmart me mandou um pedido.
O que ele mandou para mim, eu chamo de payload, tá?
Então, esses dados aqui, que pode ser um pedido do Hotmart, pode ser um envio de formulário, qualquer informação.
Toda vez que eu for criar lá, eu vou ter que ir lá no Trey, fazer todo o processo, na minha loja, criar um pedido, eu vou receber aqui, aí eu vou ter que ir lá, vou ter que apagar o pedido.
Não.
Vocês vão pegar, vocês vão fazer isso uma vez só, vai copiar aqui o JSON, vocês vão poder abrir aqui esse node, ó, e tem esse lapisinho aqui em cima.
Que você vai poder vir aqui e colar esses dados.
Então, você está fixando nesse node, ó, eu fixei nesse node, um exemplo de como que é o payload que eu espero, tá?
Então, você pode, isso por exemplo, nesse node manual, você pode utilizar o node webhook, todos os nodes do NHN tem esse lapisinho aqui, ó, para você vir aqui e chumbar uma informação.
Então, a hora que eu apertar aqui e testar, eu não vou ter que ir lá criar um pedido, ele já começou o workflow para mim com esse modelinho que eu coloquei de informação aqui.
E o interessante, pessoal, é o seguinte, isso é muito bom para homologar o sistema, porque quando estiver em produção, ele não vai usar esse que você fixou aqui, ele vai usar a informação que chegou em produção.
Nesse modo que eu estou, que é o modo desenvolvimento, é o modo que eu vou apertar esse botão aqui, ó, essas informações que eu fixei aqui, elas só vão funcionar quando eu apertar esse botão aqui.
Então, é legal, porque em produção não vai atrapalhar o seu workflow, mas em desenvolvimento, ó, você apertou um botão e já começa a rodar.
Isso aqui, pessoal, vai por mim, usa bastante daqui, porque ajuda você a economizar um tempão, ajuda na paciência de vocês aí, ajuda na vibe de vocês, de trabalhar com a ferramenta, né?
E é um grande atrativo aí, até para os olhos leigos, né?
Então, às vezes você não tem acesso ao sistema, às vezes você não tem muita informação, né?
Às vezes você está montando uma coisa no escuro.
Pessoal, o que eu já montei de workflow no escuro, que é o cliente não me dá nada.
Eu tinha que entregar para ele um arquivo do workflow, mas eu não tinha acesso a nada.
Então, eu ia lá na documentação, copiava lá o JSON da documentação deles, colocava aqui e trabalhava com ele assim.
Então, é muito comum, pessoal.
Esse universo aí, ele é maravilhoso por causa disso, né?
Mas é um recurso muito interessante.
Nesse caso aqui, pessoal, eu copiei uma informação externa e coloquei aqui, tá bom?
Existe uma segunda opção, eu vou pôr para vocês aqui, ó.
Deixa eu pôr aqui o Customer Data Store.
Que é o seguinte, eu posso rodar o Node.
Então, eu vim aqui e rodei o Node qualquer, tá?
Se você abrir o Node, vai ter esse cara aqui, ó, que é o PinData.
Ele faz a mesma coisa.
A diferença é que no lapizinho, eu peguei uma informação externa e joguei na NetN.
No PinData, eu estou pegando algo que o próprio NetN processou e eu estou congelando.
Então, se eu apertar aqui, ó, é o mesmo efeito.
A hora que eu rodar esse cara aqui, ele não vai buscar nada em lugar nenhum.
Ele vai jogar para frente, aqui para o meu workflow, esses dados que eu congelei aqui.
De novo, sempre no ambiente de desenvolvimento, no ambiente de produção,
o Oriente vai ignorar esses dados que você congelou aqui.
Então, você pode manualmente pegar um JSON e injetar num Node,
ou você pode pegar o próprio resultado do Node, que foi processado aqui, e salvar.
Quando que é legal usar isso daqui, pessoal?
Vou dar um exemplo, o OpenAI.
Você está montando lá uma integração do OpenAI, que consome dinheiro.
Toda vez que você for rodar o Node, ele chamar a API para dar o mesmo resultado, não compensa.
Por quê?
Você está gastando dinheiro para ter a mesma resposta.
Então, já vem aqui, ó, e já congela a resposta.
Ele não vai chamar mais a API nenhuma, ele já tem salvo aqui uma resposta dela.
Então, ele vai sempre utilizar ela.
É só um exemplo, tá, gente?
Às vezes, você vai criar lead em sistema, e você fica lá, lead 1, lead 2, lead 3, lead 4, lead 5.
Não precisa.
Cria um lead, vem aqui, ó, e pina.
Então, esse Node vai considerar que ele criou um lead, você vai ter uma resposta com o que você precisa do Node, para você poder continuar o seu workflow.
Então, ao longo do curso, a gente vai usar bastante esse recurso aqui, mas assiste essa aula de novo, olha para os seus workflows aí, tenta aplicar essa regrinha de tanto pinar dado externo, ou você pinar os dados que são do próprio workflow.
Fica até mais rápido para rodar o seu workflow, o link que você está desenvolvendo ele, e você consome menos APIs de modo desnecessário.
Consome menos crédito.
Imagina um sistema que está montando de validação de e-mail, que toda vez que eu apertar esse botão aqui, ó, e você aperta muitas vezes esse botão aqui, ele vai validar o e-mail e vai consumir um crédito seu.
Só de teste, ele vai ser em crédito fácil para desenvolver um workflow.
Então, não precisa.
Você vem aqui, pina, o NHN não vai processar esse Node.
Ele vai, só vai jogar para frente aqui os dados que foram pinados.
Então, você vai ter uma economia aí.
Economia de tempo e, dependendo do que você está montando aí, uma economia de dinheiro também, tá pessoal?
Então, é um recurso bem legal aqui.
Ajuda até mesmo a documentação aqui dos seus nodes, tá bom?
