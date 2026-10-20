---
tipo: transcricao-aula
curso: Formação - Promova Web
especialista: Luiz Eduardo Oliveira Fonseca (Promovaweb)
modulo: "03. Integração N8N"
submodulo: "4 Extensões de Expressões do N8N (Módulo Básico)"
tag: "#F179"
message_id: 181
tamanho_mb: 21.78
atualizado: 2026-10-19
---

# #F179 39. Extraindo Informações de uma String

- **Curso:** [[cursos/formacao-promova-web/CURSO|Formação - Promova Web (Luiz Eduardo Fonseca)]]
- **Módulo:** `03. Integração N8N` | **Submódulo:** `4 Extensões de Expressões do N8N (Módulo Básico)`
- **Tamanho do Arquivo Original:** `21.78 MB`
- **Cérebro de Referência:** [[cerebros_referencias/Luiz_Eduardo_Promovaweb/PERFIL_E_FRAMEWORKS|Dossiê Promovaweb]]
- **Voltar ao Índice:** [[cursos/formacao-promova-web/00_INDICE_FORMACAO_PROMOVA_WEB|Índice de Aulas]]

---

## ⏱️ Transcrição Detalhada com Carimbos de Tempo

[00:00 - 00:22] Um ponto importante da N8N, pessoal, que eles fizeram também, e essas expressões aqui, são três expressões, foram as primeiras que eles fizeram, e eu sempre gostei, é isso daqui, deixa eu pegar para vocês verem aqui, eu vou pegar esse campo observações aqui mesmo.
[00:23 - 00:48] Tem uma expressão aqui, pessoal, que é muito legal, que é essa daqui, extract URL, olha que legal, pessoal, a extract URL, ela extrai as URLs de uma string, então aqui nessa minha string, nessa minha observações, eu tenho um link aqui, que é do Pix, se eu rodar esse cara aqui agora, ele retorna para mim só o link,
[00:48 - 01:00] então ele extrai, ele aplica uma expressão regular nesse texto, e extrai para mim só o link do texto, isso aqui é muito legal, pessoal, porque você consegue pegar de texto plano normal, uma mensagem de WhatsApp, por exemplo,
[01:00 - 01:12] alguém publicou lá num grupo seu, um link, e você quer verificar que link é esse, né, então você consegue extrair daquela mensagem texto, que tem um monte de caracteres a mais junto ali,
[01:12 - 01:23] você quer pegar só o link dela, então essa extract URL aqui, ela é fantástica, tá pessoal, um item muito legal mesmo, tenho certeza que em algum momento também vocês vão utilizar ela.
[01:23 - 01:35] Uma outra, pessoal, que vai ter, aqui, né, nesse esquema de extração de dados, é o, vou pegar aqui o campo e-mail, o campo cliente e-mail,
[01:37 - 01:49] a gente vai ter aqui o extract domain, aqui pessoal, tem um extract e-mail, tá, ele vai fazer a mesma coisa do URL, é que eu não tenho nenhum exemplo aqui,
[01:49 - 01:57] mas vamos supor que num texto lá, tem alguém que digitou um e-mail, então, do mesmo modo que esse aqui ele extrai uma URL de um texto qualquer,
[01:57 - 02:08] esse daqui extrai um e-mail de um texto qualquer, tá, esse de cima aqui, pessoal, eu preciso ter um e-mail, tá, ou um e-mail, ou uma URL,
[02:08 - 02:16] já não dá mais para ser um texto qualquer, tá bom, e ele vai retornar para mim, ó, só o domínio, então é legal, pessoal, o Maltic, por exemplo,
[02:16 - 02:22] o Maltic 4, ele salva no banco de dados dele o seu e-mail e o seu domínio, para que você possa montar algum tipo de estatística, tá,
[02:22 - 02:31] mas isso aqui é legal, porque você poderia criar um campo aqui, por exemplo, ó, Domain, Cliente, Domain,
[02:31 - 02:37] lá na hora que você for enviar a notificação para ele, você poderia criar um switch lá e fazer essa verificação,
[02:37 - 02:43] ah, ele é live, eu vou mandar pelo Node aqui da Microsoft, ele é Gmail, eu vou mandar pelo Node aqui do Gmail,
[02:44 - 02:50] ah, ele não é live e não é Gmail, então eu vou enviar pelo meu Node normal, pelo Amazon 6, por algum outro sistema aí,
[02:50 - 02:55] então fica legal, pessoal, é um itemzinho interessante para a gente poder trabalhar, né,
[02:55 - 03:00] e eu acho legal esse de extrair o URL de texto, eu acho muito legal para processar,
[03:00 - 03:04] ainda mais quem trabalha com WhatsApp, né, extrair e-mails também de texto é bem legal,
[03:05 - 03:10] e também esse de extrair o domínio aqui, tanto de um e-mail quanto de uma URL,
[03:11 - 03:13] para você poder fazer algum tipo de verificação ali, tá,
[03:13 - 03:17] então é um item poderoso aí que eu tenho certeza que vai ajudar vocês no seu dia a dia.
[03:17 - 03:20] Lembrando, pessoal, as três funções retornam string, tá,
[03:21 - 03:25] então as três vão retornar string, tem que configurar a expressão dela como string.

---

## 📄 Transcrição Integral Contínua

Um ponto importante da N8N, pessoal, que eles fizeram também, e essas expressões aqui, são três expressões, foram as primeiras que eles fizeram, e eu sempre gostei, é isso daqui, deixa eu pegar para vocês verem aqui, eu vou pegar esse campo observações aqui mesmo.
Tem uma expressão aqui, pessoal, que é muito legal, que é essa daqui, extract URL, olha que legal, pessoal, a extract URL, ela extrai as URLs de uma string, então aqui nessa minha string, nessa minha observações, eu tenho um link aqui, que é do Pix, se eu rodar esse cara aqui agora, ele retorna para mim só o link,
então ele extrai, ele aplica uma expressão regular nesse texto, e extrai para mim só o link do texto, isso aqui é muito legal, pessoal, porque você consegue pegar de texto plano normal, uma mensagem de WhatsApp, por exemplo,
alguém publicou lá num grupo seu, um link, e você quer verificar que link é esse, né, então você consegue extrair daquela mensagem texto, que tem um monte de caracteres a mais junto ali,
você quer pegar só o link dela, então essa extract URL aqui, ela é fantástica, tá pessoal, um item muito legal mesmo, tenho certeza que em algum momento também vocês vão utilizar ela.
Uma outra, pessoal, que vai ter, aqui, né, nesse esquema de extração de dados, é o, vou pegar aqui o campo e-mail, o campo cliente e-mail,
a gente vai ter aqui o extract domain, aqui pessoal, tem um extract e-mail, tá, ele vai fazer a mesma coisa do URL, é que eu não tenho nenhum exemplo aqui,
mas vamos supor que num texto lá, tem alguém que digitou um e-mail, então, do mesmo modo que esse aqui ele extrai uma URL de um texto qualquer,
esse daqui extrai um e-mail de um texto qualquer, tá, esse de cima aqui, pessoal, eu preciso ter um e-mail, tá, ou um e-mail, ou uma URL,
já não dá mais para ser um texto qualquer, tá bom, e ele vai retornar para mim, ó, só o domínio, então é legal, pessoal, o Maltic, por exemplo,
o Maltic 4, ele salva no banco de dados dele o seu e-mail e o seu domínio, para que você possa montar algum tipo de estatística, tá,
mas isso aqui é legal, porque você poderia criar um campo aqui, por exemplo, ó, Domain, Cliente, Domain,
lá na hora que você for enviar a notificação para ele, você poderia criar um switch lá e fazer essa verificação,
ah, ele é live, eu vou mandar pelo Node aqui da Microsoft, ele é Gmail, eu vou mandar pelo Node aqui do Gmail,
ah, ele não é live e não é Gmail, então eu vou enviar pelo meu Node normal, pelo Amazon 6, por algum outro sistema aí,
então fica legal, pessoal, é um itemzinho interessante para a gente poder trabalhar, né,
e eu acho legal esse de extrair o URL de texto, eu acho muito legal para processar,
ainda mais quem trabalha com WhatsApp, né, extrair e-mails também de texto é bem legal,
e também esse de extrair o domínio aqui, tanto de um e-mail quanto de uma URL,
para você poder fazer algum tipo de verificação ali, tá,
então é um item poderoso aí que eu tenho certeza que vai ajudar vocês no seu dia a dia.
Lembrando, pessoal, as três funções retornam string, tá,
então as três vão retornar string, tem que configurar a expressão dela como string.
