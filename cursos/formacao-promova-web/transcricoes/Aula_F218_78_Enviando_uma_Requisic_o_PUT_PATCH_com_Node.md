---
tipo: transcricao-aula
curso: Formação - Promova Web
especialista: Luiz Eduardo Oliveira Fonseca (Promovaweb)
modulo: "03. Integração N8N"
submodulo: "6 Dominando API HTTP no N8N (Módulo Básico)"
tag: "#F218"
message_id: 220
tamanho_mb: 29.83
atualizado: 2026-10-19
---

# #F218 78. Enviando uma Requisicão PUT PATCH com Node HTTP

- **Curso:** [[cursos/formacao-promova-web/CURSO|Formação - Promova Web (Luiz Eduardo Fonseca)]]
- **Módulo:** `03. Integração N8N` | **Submódulo:** `6 Dominando API HTTP no N8N (Módulo Básico)`
- **Tamanho do Arquivo Original:** `29.83 MB`
- **Cérebro de Referência:** [[cerebros_referencias/Luiz_Eduardo_Promovaweb/PERFIL_E_FRAMEWORKS|Dossiê Promovaweb]]
- **Voltar ao Índice:** [[cursos/formacao-promova-web/00_INDICE_FORMACAO_PROMOVA_WEB|Índice de Aulas]]

---

## ⏱️ Transcrição Detalhada com Carimbos de Tempo

[00:00 - 00:20] Pessoal, ainda aqui eu vou fazer uma simulação com vocês do uso do path, então eu vou usar o put e o path, eu vou fazer um só, só para que vocês entendam como é que funciona.
[00:20 - 00:41] Então aqui no mouth, você vai ter aqui, edit contact, e aqui, olha só pessoal, se eu mandar um path, ele só atualiza uma informação, se eu mandar um put, ele vai atualizar o contato inteiro,
[00:41 - 00:56] Só que ele fala, o put, ele é capaz de criar um contato, se o id não existe, o path não, o path, se eu mandar ele atualizar um contato que não existe, ele não é capaz de criar para mim,
[00:56 - 01:08] então o mouth tem esse truque ainda, cada peri pessoal, tem os seus truques, tá bom, mas sempre lembrando pessoal, o path, ele vai ter o mesmo endereço aqui do put, tá vendo, é sempre assim, tá,
[01:08 - 01:18] A diferença é que o path geralmente atualiza só uma informação, o put vai atualizar o item inteiro, tá, então eu vou fazer só um para vocês aqui, para economizar o tempo de vocês,
[01:19 - 01:28] eles fazem a mesma coisa, só tem esse detalhezinho aí, tá, então eu vim aqui ó, eu vou pôr um put, vou pôr um path, mais fácil, ele me informa a URL,
[01:28 - 01:36] Qual que é a URL que eu tenho que chamar? Aqui pessoal, ó, olha só, tem um truquezinho aqui, tá bom, eu vou chamar aqui ó,
[01:36 - 01:38] HTPS, dois ponto, barra, barra,
[01:39 - 01:40] Maltic,
[01:40 - 01:43] Luiz, euf, ponto, dev,
[01:43 - 01:44] Barra, API,
[01:45 - 01:46] Eu vou colar aqui o endereço deles, ó,
[01:46 - 01:48] Repara pessoal, aqui ó, barra, API, barra,
[01:49 - 01:50] Contacts, barra, ID,
[01:51 - 01:53] Barra, Edit, tá,
[01:53 - 02:02] Esse ID aqui pessoal, ele pode ser uma expressão, tá, então eu poderia ter aqui no node, eu vou criar um node set aqui para exemplificar para vocês, ó,
[02:02 - 02:04] Eu poderia criar um campo chamado ID aqui,
[02:05 - 02:11] Eu venho aqui no meu Maltic, eu sei que esse cara aqui ó, é o 13376,
[02:12 - 02:18] Cada sistema pessoal, vai ter uma maneira de olhar o HubSpot, por exemplo, ele usa o e-mail do cara como ID,
[02:19 - 02:22] Então é um pouco mais fácil, o Maltic não, o Maltic você teria que fazer uma consulta no Maltic,
[02:23 - 02:28] Para buscar um contato específico, achar esse contato, pegar o ID dele e passar o ID dele aqui, tá bom?
[02:29 - 02:33] Mas, de novo, né, não é um curso de API do Maltic, é só para vocês entenderem como é que funciona.
[02:33 - 02:36] Então geralmente pessoal, esse ID aqui ó, você vai acabar mapeando,
[02:37 - 02:41] Então você vai abrir uma expressão aqui ó, eu vou abrir uma expressão aqui,
[02:41 - 02:43] Que vai ser a famosa
[02:43 - 02:46] JSON.id, olha lá,
[02:48 - 02:57] Então pode ver que a minha URL agora ó, tá Maltic.luizof.dev/api/contacts/id do meu contato/edit,
[02:57 - 03:01] Eu posso fazer um patch ou um put para esse endereço aí, tá bom?
[03:01 - 03:07] Eu vou vir aqui, eu vou colocar a minha credencial pré-definida, do tipo Maltic API,
[03:07 - 03:10] Eu vou selecionar aqui a minha conta do Maltic, tá?
[03:10 - 03:13] E eu vou passar os dados por body, tá bom?
[03:13 - 03:20] Eu vou mudar aqui pessoal, o nome, o name dele aqui ó, o name, o first name, né,
[03:20 - 03:22] Que é o primeiro nome do contato.
[03:22 - 03:26] Então hoje o meu first name,
[03:26 - 03:28] First name,
[03:28 - 03:35] Ele tá como jgetsby aqui ó, eu vou deixar só como j, tá?
[03:35 - 03:36] Então vai ficar só j.
[03:36 - 03:40] Então eu vou vir aqui ó, e vou fazer um teste da minha requisição.
[03:40 - 03:43] Vamos ver se o Maltic vai aceitar.
[03:43 - 03:46] Aceitou, né, então agora é só atualizar esse cara aqui ó,
[03:46 - 03:49] Vou tocar só como j.
[03:49 - 03:52] Olha lá, só como j ó.
[03:52 - 04:00] Eu poderia vir aqui e passar mais informações, o last name,
[04:00 - 04:03] Como getsby.
[04:03 - 04:08] Então se eu chamar de novo aqui, agora ele vai voltar a ser jgetsby,
[04:08 - 04:14] Mas com o first name como j, o last name como getsby, tá lá.
[04:14 - 04:18] Então j, então pra vocês verem pessoal como que funciona, tá?
[04:18 - 04:23] Então fazendo path, ele vai mudar só esses campos, fazendo put, ele mudaria tudo, tá bom?
[04:23 - 04:27] Então eu acho que é importante, muito importante ter essa noção aqui, tá?
[04:27 - 04:33] Pelo path, fica bem, bem mais fácil de vocês alterarem contatos, tá?
[04:33 - 04:38] É só você olhar na documentação da API que vocês vão utilizar, se é assim que funciona.
[04:38 - 04:41] Aqui você pode mapear informações pro body,
[04:41 - 04:44] Você geralmente vai mapear uma informação que ir pra URL,
[04:44 - 04:50] Pra passar um identificador do contato, então é bem dessa maneira aqui que vocês vão utilizar, tá bom?

---

## 📄 Transcrição Integral Contínua

Pessoal, ainda aqui eu vou fazer uma simulação com vocês do uso do path, então eu vou usar o put e o path, eu vou fazer um só, só para que vocês entendam como é que funciona.
Então aqui no mouth, você vai ter aqui, edit contact, e aqui, olha só pessoal, se eu mandar um path, ele só atualiza uma informação, se eu mandar um put, ele vai atualizar o contato inteiro,
Só que ele fala, o put, ele é capaz de criar um contato, se o id não existe, o path não, o path, se eu mandar ele atualizar um contato que não existe, ele não é capaz de criar para mim,
então o mouth tem esse truque ainda, cada peri pessoal, tem os seus truques, tá bom, mas sempre lembrando pessoal, o path, ele vai ter o mesmo endereço aqui do put, tá vendo, é sempre assim, tá,
A diferença é que o path geralmente atualiza só uma informação, o put vai atualizar o item inteiro, tá, então eu vou fazer só um para vocês aqui, para economizar o tempo de vocês,
eles fazem a mesma coisa, só tem esse detalhezinho aí, tá, então eu vim aqui ó, eu vou pôr um put, vou pôr um path, mais fácil, ele me informa a URL,
Qual que é a URL que eu tenho que chamar? Aqui pessoal, ó, olha só, tem um truquezinho aqui, tá bom, eu vou chamar aqui ó,
HTPS, dois ponto, barra, barra,
Maltic,
Luiz, euf, ponto, dev,
Barra, API,
Eu vou colar aqui o endereço deles, ó,
Repara pessoal, aqui ó, barra, API, barra,
Contacts, barra, ID,
Barra, Edit, tá,
Esse ID aqui pessoal, ele pode ser uma expressão, tá, então eu poderia ter aqui no node, eu vou criar um node set aqui para exemplificar para vocês, ó,
Eu poderia criar um campo chamado ID aqui,
Eu venho aqui no meu Maltic, eu sei que esse cara aqui ó, é o 13376,
Cada sistema pessoal, vai ter uma maneira de olhar o HubSpot, por exemplo, ele usa o e-mail do cara como ID,
Então é um pouco mais fácil, o Maltic não, o Maltic você teria que fazer uma consulta no Maltic,
Para buscar um contato específico, achar esse contato, pegar o ID dele e passar o ID dele aqui, tá bom?
Mas, de novo, né, não é um curso de API do Maltic, é só para vocês entenderem como é que funciona.
Então geralmente pessoal, esse ID aqui ó, você vai acabar mapeando,
Então você vai abrir uma expressão aqui ó, eu vou abrir uma expressão aqui,
Que vai ser a famosa
JSON.id, olha lá,
Então pode ver que a minha URL agora ó, tá Maltic.luizof.dev/api/contacts/id do meu contato/edit,
Eu posso fazer um patch ou um put para esse endereço aí, tá bom?
Eu vou vir aqui, eu vou colocar a minha credencial pré-definida, do tipo Maltic API,
Eu vou selecionar aqui a minha conta do Maltic, tá?
E eu vou passar os dados por body, tá bom?
Eu vou mudar aqui pessoal, o nome, o name dele aqui ó, o name, o first name, né,
Que é o primeiro nome do contato.
Então hoje o meu first name,
First name,
Ele tá como jgetsby aqui ó, eu vou deixar só como j, tá?
Então vai ficar só j.
Então eu vou vir aqui ó, e vou fazer um teste da minha requisição.
Vamos ver se o Maltic vai aceitar.
Aceitou, né, então agora é só atualizar esse cara aqui ó,
Vou tocar só como j.
Olha lá, só como j ó.
Eu poderia vir aqui e passar mais informações, o last name,
Como getsby.
Então se eu chamar de novo aqui, agora ele vai voltar a ser jgetsby,
Mas com o first name como j, o last name como getsby, tá lá.
Então j, então pra vocês verem pessoal como que funciona, tá?
Então fazendo path, ele vai mudar só esses campos, fazendo put, ele mudaria tudo, tá bom?
Então eu acho que é importante, muito importante ter essa noção aqui, tá?
Pelo path, fica bem, bem mais fácil de vocês alterarem contatos, tá?
É só você olhar na documentação da API que vocês vão utilizar, se é assim que funciona.
Aqui você pode mapear informações pro body,
Você geralmente vai mapear uma informação que ir pra URL,
Pra passar um identificador do contato, então é bem dessa maneira aqui que vocês vão utilizar, tá bom?
