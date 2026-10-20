---
tipo: transcricao-aula
curso: Formação - Promova Web
especialista: Luiz Eduardo Oliveira Fonseca (Promovaweb)
modulo: "03. Integração N8N"
submodulo: "5 Triggers e Webhook no N8N (Módulo Básico)"
tag: "#F197"
message_id: 199
tamanho_mb: 28.45
atualizado: 2026-10-19
---

# #F197 57. Recebendo Dados através de GET

- **Curso:** [[cursos/formacao-promova-web/CURSO|Formação - Promova Web (Luiz Eduardo Fonseca)]]
- **Módulo:** `03. Integração N8N` | **Submódulo:** `5 Triggers e Webhook no N8N (Módulo Básico)`
- **Tamanho do Arquivo Original:** `28.45 MB`
- **Cérebro de Referência:** [[cerebros_referencias/Luiz_Eduardo_Promovaweb/PERFIL_E_FRAMEWORKS|Dossiê Promovaweb]]
- **Voltar ao Índice:** [[cursos/formacao-promova-web/00_INDICE_FORMACAO_PROMOVA_WEB|Índice de Aulas]]

---

## ⏱️ Transcrição Detalhada com Carimbos de Tempo

[00:00 - 00:17] Pessoal, aqui no N8N, então, eu vou receber aqui, nesse meu Webhook, as informações, tá? E eu vou usar o GET, pra vocês entenderem um pouco como que ele funciona.
[00:18 - 00:24] De novo, tá? No universo de Webhook, o GET é pouco usado, tá gente? Vocês vão utilizar muito mais o post.
[00:24 - 00:27] Mas eu quero mostrar algumas informações importantes pra vocês aqui, ó.
[00:28 - 00:33] Quando você chama um Webhook no N8N, ele sempre vai dar essa resposta pra você aqui, ó.
[00:34 - 00:39] Workflow was started, tá? Daqui a pouquinho eu vou mostrar como é que vocês podem modificar isso daqui, tá?
[00:40 - 00:46] Mas pode ver, ó, que isso aqui significa que deu tudo certo, que eu recebi corretamente aqui os dados, né?
[00:46 - 00:50] E aqui estão todos os dados que eu recebi desse GET.
[00:51 - 00:59] Como eu enviei de um navegador, veio o cookie junto, veio o user-agente, veio um monte de coisa que o navegador manda pra requisição, tá?
[01:00 - 01:05] Talvez quando vocês receberem um Webhook mesmo, chegue de algum sistema, venha menos cabeçalhos aqui, tá?
[01:06 - 01:07] Mas o que eu vou fazer, pessoal?
[01:08 - 01:14] Sempre eu vou pinar os dados aqui pra eu poder observar e aprender um pouco mais sobre esses dados.
[01:15 - 01:21] Cada sistema que vocês forem utilizar, pessoal, eles vão seguir uma regra, eles vão seguir uma nomenclatura, eles vão trabalhar de maneira diferente.
[01:22 - 01:27] Então é legal quando você receber informação do sistema, você vir aqui, ó, e aprender mesmo, olhar os campos.
[01:28 - 01:36] Ó, então vem o host, vem o user-agente, vem um cookie, vem lá o x4d4 com o IP aqui, ó, isso aqui é o meu IP da minha máquina aqui, né?
[01:37 - 01:40] Então é interessante observar isso daqui.
[01:40 - 01:48] O get, pessoal, ele não vai ter esse body aqui, ó, eu acho errado, né, a gente deixar esse body aqui, eu acho que eles tinham que tirar o body desse get,
[01:48 - 01:53] porque o get não tem body, mas tem parâmetro, tem query string, daqui a pouquinho a gente vai ver isso daí, tá?
[01:54 - 02:02] Mas o get, geralmente, ele vai passar pra vocês parâmetros através desse query aqui, tá?
[02:02 - 02:04] Aqui a gente vai ver com mais calma, um pouquinho mais pra frente.
[02:04 - 02:08] Mas o principal aqui, pessoal, vocês entenderem que o get, tá?
[02:08 - 02:15] Ele não vai ter corpo, é uma URL que é acionada, os parâmetros dele não vêm no body.
[02:15 - 02:19] Quando você faz um post, os dados vêm aqui no body.
[02:19 - 02:23] O post, pessoal, vem no body, vem no parâmetros e vem no query.
[02:23 - 02:27] O get vai vir só no query e no parâmetros, tá bom?
[02:27 - 02:30] Então é importantíssimo ter essa noção aí.
[02:30 - 02:32] E de novo, né, pessoal, ele é menos utilizado, tá?
[02:32 - 02:38] E no nosso caso aqui, você vai receber um get quando você for montar uma API com a NETN.
[02:38 - 02:40] Luiz, posso montar uma API com a NETN?
[02:40 - 02:40] Pode, pessoal.
[02:40 - 02:43] Eu tenho aqui as minhas APIs internas que eu monto com a NETN.
[02:43 - 02:46] Não são APIs rápidas, é importante entender isso.
[02:47 - 02:48] Pessoal, nada supera o código.
[02:48 - 02:56] Nada supera um bom código feito, um bom PHP, um bom node, bem escrito, num servidor web, rodando rápido ali.
[02:56 - 02:57] Nada vai ser mais rápido que isso.
[02:58 - 03:01] Mas dá pra você trabalhar bastante com ele aí, né?
[03:01 - 03:07] Dependendo, se você for fazer pra uso próprio, principalmente, dá pra brincar bastante de montar algumas APIs
[03:07 - 03:10] utilizando aqui o próprio NETN, tá, gente?
[03:10 - 03:15] Então, aí nesse caso, talvez, vocês receberiam bastante requisições aí do tipo get.
[03:16 - 03:19] Mas, geralmente, no webhook, vocês não vão receber assim, tá?
[03:19 - 03:21] E sempre lembrar, tá, gente?
[03:21 - 03:22] Tem gente que...
[03:22 - 03:25] Vou bater isso até aqui, porque eu já peguei muito caso e a gente acha que é bug.
[03:26 - 03:27] Não é bug, tá, gente?
[03:27 - 03:28] Ele realmente não vai ter o body, tá?
[03:28 - 03:31] Não tem como passar um body numa requisição get, tá?
[03:32 - 03:34] Então, acho que é importante falar sobre isso.

---

## 📄 Transcrição Integral Contínua

Pessoal, aqui no N8N, então, eu vou receber aqui, nesse meu Webhook, as informações, tá? E eu vou usar o GET, pra vocês entenderem um pouco como que ele funciona.
De novo, tá? No universo de Webhook, o GET é pouco usado, tá gente? Vocês vão utilizar muito mais o post.
Mas eu quero mostrar algumas informações importantes pra vocês aqui, ó.
Quando você chama um Webhook no N8N, ele sempre vai dar essa resposta pra você aqui, ó.
Workflow was started, tá? Daqui a pouquinho eu vou mostrar como é que vocês podem modificar isso daqui, tá?
Mas pode ver, ó, que isso aqui significa que deu tudo certo, que eu recebi corretamente aqui os dados, né?
E aqui estão todos os dados que eu recebi desse GET.
Como eu enviei de um navegador, veio o cookie junto, veio o user-agente, veio um monte de coisa que o navegador manda pra requisição, tá?
Talvez quando vocês receberem um Webhook mesmo, chegue de algum sistema, venha menos cabeçalhos aqui, tá?
Mas o que eu vou fazer, pessoal?
Sempre eu vou pinar os dados aqui pra eu poder observar e aprender um pouco mais sobre esses dados.
Cada sistema que vocês forem utilizar, pessoal, eles vão seguir uma regra, eles vão seguir uma nomenclatura, eles vão trabalhar de maneira diferente.
Então é legal quando você receber informação do sistema, você vir aqui, ó, e aprender mesmo, olhar os campos.
Ó, então vem o host, vem o user-agente, vem um cookie, vem lá o x4d4 com o IP aqui, ó, isso aqui é o meu IP da minha máquina aqui, né?
Então é interessante observar isso daqui.
O get, pessoal, ele não vai ter esse body aqui, ó, eu acho errado, né, a gente deixar esse body aqui, eu acho que eles tinham que tirar o body desse get,
porque o get não tem body, mas tem parâmetro, tem query string, daqui a pouquinho a gente vai ver isso daí, tá?
Mas o get, geralmente, ele vai passar pra vocês parâmetros através desse query aqui, tá?
Aqui a gente vai ver com mais calma, um pouquinho mais pra frente.
Mas o principal aqui, pessoal, vocês entenderem que o get, tá?
Ele não vai ter corpo, é uma URL que é acionada, os parâmetros dele não vêm no body.
Quando você faz um post, os dados vêm aqui no body.
O post, pessoal, vem no body, vem no parâmetros e vem no query.
O get vai vir só no query e no parâmetros, tá bom?
Então é importantíssimo ter essa noção aí.
E de novo, né, pessoal, ele é menos utilizado, tá?
E no nosso caso aqui, você vai receber um get quando você for montar uma API com a NETN.
Luiz, posso montar uma API com a NETN?
Pode, pessoal.
Eu tenho aqui as minhas APIs internas que eu monto com a NETN.
Não são APIs rápidas, é importante entender isso.
Pessoal, nada supera o código.
Nada supera um bom código feito, um bom PHP, um bom node, bem escrito, num servidor web, rodando rápido ali.
Nada vai ser mais rápido que isso.
Mas dá pra você trabalhar bastante com ele aí, né?
Dependendo, se você for fazer pra uso próprio, principalmente, dá pra brincar bastante de montar algumas APIs
utilizando aqui o próprio NETN, tá, gente?
Então, aí nesse caso, talvez, vocês receberiam bastante requisições aí do tipo get.
Mas, geralmente, no webhook, vocês não vão receber assim, tá?
E sempre lembrar, tá, gente?
Tem gente que...
Vou bater isso até aqui, porque eu já peguei muito caso e a gente acha que é bug.
Não é bug, tá, gente?
Ele realmente não vai ter o body, tá?
Não tem como passar um body numa requisição get, tá?
Então, acho que é importante falar sobre isso.
