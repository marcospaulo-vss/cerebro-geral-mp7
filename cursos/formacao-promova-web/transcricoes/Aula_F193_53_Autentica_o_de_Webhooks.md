---
tipo: transcricao-aula
curso: Formação - Promova Web
especialista: Luiz Eduardo Oliveira Fonseca (Promovaweb)
modulo: "03. Integração N8N"
submodulo: "5 Triggers e Webhook no N8N (Módulo Básico)"
tag: "#F193"
message_id: 195
tamanho_mb: 23.16
atualizado: 2026-10-19
---

# #F193 53. Autenticação de Webhooks

- **Curso:** [[cursos/formacao-promova-web/CURSO|Formação - Promova Web (Luiz Eduardo Fonseca)]]
- **Módulo:** `03. Integração N8N` | **Submódulo:** `5 Triggers e Webhook no N8N (Módulo Básico)`
- **Tamanho do Arquivo Original:** `23.16 MB`
- **Cérebro de Referência:** [[cerebros_referencias/Luiz_Eduardo_Promovaweb/PERFIL_E_FRAMEWORKS|Dossiê Promovaweb]]
- **Voltar ao Índice:** [[cursos/formacao-promova-web/00_INDICE_FORMACAO_PROMOVA_WEB|Índice de Aulas]]

---

## ⏱️ Transcrição Detalhada com Carimbos de Tempo

[00:00 - 00:10] Pessoal, uma característica dos Webhooks é que eles são abertos ao mundo.
[00:11 - 00:16] Quem aqui fez o nosso curso de auditoria, tem uma aula que eu falo de auditoria no curso de manutenção,
[00:17 - 00:23] e lá quando você roda o comandinho da auditoria, se você tiver um Webhook e esse Webhook não é autenticado,
[00:23 - 00:26] ele vai entrar na sua auditoria como um item inseguro.
[00:27 - 00:34] É para assustar vocês mesmo, mas na grande maioria dos casos, pessoal, infelizmente não tem o que fazer.
[00:35 - 00:39] Então, por exemplo, o Hotmart me manda aqui os pedidos, uma informação crítica, pessoal.
[00:39 - 00:43] O Hotmart me manda os pedidos e não tem nenhum tipo de login nessa informação.
[00:44 - 00:49] O Hotmart não loga no meu Webhook para enviar isso aí para mim, ele não tem opção de autenticação lá.
[00:49 - 00:54] A grande maioria dos Webhooks não tem nenhum sistema de autenticação.
[00:55 - 01:02] Então, fique atento aí para que vocês possam verificar a segurança do sistema.
[01:02 - 01:03] Vai trabalhar com o Webhook, pessoal?
[01:04 - 01:08] Vocês geralmente vão trabalhar com o Webhook de maneira deslogada.
[01:08 - 01:16] Existe um movimento, começou em 2023, da Mozilla com o Google, de fazer a web mais segura.
[01:16 - 01:22] Eles sempre fazem esse movimento, mas eles pegaram mais firme em 2023, tá?
[01:23 - 01:29] Um dos itens é que os sistemas comecem a adotar autenticação em um Webhook.
[01:30 - 01:35] Então, o Hotmart, em teoria, vai mandar para o meu internet, mas ele vai logar no meu internet e vai poder mandar para mim.
[01:36 - 01:39] Se eu mudar a minha senha aqui, o Hotmart não vai conseguir enviar mais.
[01:40 - 01:46] Hoje não, pessoal. Hoje, grande parte dos Webhooks são totalmente abertas ao mundo, tá bom?
[01:47 - 01:52] Então, aqui, você pode vir aqui no seu Webhook e configurar três tipos de autenticação.
[01:52 - 01:58] O noni é nenhum tipo de autenticação, então é o padrão dele, ele já vem assim, sem autenticação.
[01:58 - 02:02] Você pode configurar um header out e um basic out, tá?
[02:02 - 02:08] O basic out, pessoal, você vai criar uma credencial do tipo basic out, ele é um usuário e senha, tá?
[02:08 - 02:12] Então, você pode vir aqui, definir um usuário, criar uma credencial de usuário e senha.
[02:13 - 02:18] Quando a pessoa for chamar o seu Webhook, ela vai ter que passar esse basic out, esse usuário e senha,
[02:19 - 02:21] para que o internet possa receber a requisição.
[02:21 - 02:23] Senão, ele nem recebe a requisição.
[02:23 - 02:25] E o outro é o header out, né?
[02:25 - 02:30] Que daí você vai utilizar um cabeçalho, um bearer, algum outro tipo de cabeçalho nesse sentido,
[02:31 - 02:35] que você vai definir aqui o nome do cabeçalho, o valor dele,
[02:35 - 02:40] para o internet bater e falar assim, ó, beleza, passou aqui na autenticação.
[02:40 - 02:44] Existem vários tipos de autenticação, eu não entendi até hoje,
[02:45 - 02:47] porque aqui o internet ofereceu só esses dois aqui.
[02:47 - 02:50] Eu queria muito utilizar o query out, tá?
[02:50 - 02:55] Se tivesse o query out aqui, a gente ia poder fazer uma autenticação mais legal no NHN,
[02:55 - 02:58] mas ao longo do curso eu vou mostrar algumas dicas para vocês também,
[02:58 - 03:01] de como que vocês podem burlar isso daí, tá bom?
[03:02 - 03:05] Mas é importante entender, pessoal, basic out e header out.
[03:05 - 03:08] Esses dois aqui, pessoal, são muito utilizados em APIs.
[03:09 - 03:11] Então, se você vai montar uma API com o NHN,
[03:12 - 03:17] você vai com certeza utilizar esses caras aqui para poder fazer a autenticação, tá?
[03:17 - 03:21] Em algumas situações, pessoal, você vai fazer o que a gente chama de autenticação tardia, né?
[03:22 - 03:25] Que ele é aberto, então o sistema vai conseguir enviar dados para ele,
[03:25 - 03:29] mas ao longo do workflow você vai fazer algum tipo de verificação,
[03:29 - 03:30] algum tipo de autenticação.
[03:30 - 03:34] Se falhar, ele não continua a execução, tá?
[03:34 - 03:37] Então, existem essas duas maneiras, tá?
[03:37 - 03:40] Ou você configura já a autenticação aqui, a informação nem chega,
[03:40 - 03:44] ou você deixa ele aberto, a informação chega e você verifica posteriormente
[03:44 - 03:48] algum tipo de autenticação ali, ou se aquela pessoa, aquele usuário,
[03:48 - 03:51] aquele sistema realmente pode enviar informação para você, tá?
[03:51 - 03:55] Então, é um ponto bem interessante aqui, tá, pessoal?
[03:55 - 03:58] E eu recomendo que vocês usem, tá?
[03:58 - 04:02] Sempre que possível, usem a autenticação nos seus webhooks.
[04:02 - 04:05] Se está montando uma API, vai ser obrigatório utilizar, tá?
[04:05 - 04:08] Mas, infelizmente, o problema não está do lado do NATN.
[04:09 - 04:13] Está do lado dos outros sistemas que têm que enviar para vocês essa autenticação
[04:13 - 04:14] e, geralmente, eles não enviam.
[04:15 - 04:18] Eles vão sempre trabalhar com os webhooks abertos, tá bom?

---

## 📄 Transcrição Integral Contínua

Pessoal, uma característica dos Webhooks é que eles são abertos ao mundo.
Quem aqui fez o nosso curso de auditoria, tem uma aula que eu falo de auditoria no curso de manutenção,
e lá quando você roda o comandinho da auditoria, se você tiver um Webhook e esse Webhook não é autenticado,
ele vai entrar na sua auditoria como um item inseguro.
É para assustar vocês mesmo, mas na grande maioria dos casos, pessoal, infelizmente não tem o que fazer.
Então, por exemplo, o Hotmart me manda aqui os pedidos, uma informação crítica, pessoal.
O Hotmart me manda os pedidos e não tem nenhum tipo de login nessa informação.
O Hotmart não loga no meu Webhook para enviar isso aí para mim, ele não tem opção de autenticação lá.
A grande maioria dos Webhooks não tem nenhum sistema de autenticação.
Então, fique atento aí para que vocês possam verificar a segurança do sistema.
Vai trabalhar com o Webhook, pessoal?
Vocês geralmente vão trabalhar com o Webhook de maneira deslogada.
Existe um movimento, começou em 2023, da Mozilla com o Google, de fazer a web mais segura.
Eles sempre fazem esse movimento, mas eles pegaram mais firme em 2023, tá?
Um dos itens é que os sistemas comecem a adotar autenticação em um Webhook.
Então, o Hotmart, em teoria, vai mandar para o meu internet, mas ele vai logar no meu internet e vai poder mandar para mim.
Se eu mudar a minha senha aqui, o Hotmart não vai conseguir enviar mais.
Hoje não, pessoal. Hoje, grande parte dos Webhooks são totalmente abertas ao mundo, tá bom?
Então, aqui, você pode vir aqui no seu Webhook e configurar três tipos de autenticação.
O noni é nenhum tipo de autenticação, então é o padrão dele, ele já vem assim, sem autenticação.
Você pode configurar um header out e um basic out, tá?
O basic out, pessoal, você vai criar uma credencial do tipo basic out, ele é um usuário e senha, tá?
Então, você pode vir aqui, definir um usuário, criar uma credencial de usuário e senha.
Quando a pessoa for chamar o seu Webhook, ela vai ter que passar esse basic out, esse usuário e senha,
para que o internet possa receber a requisição.
Senão, ele nem recebe a requisição.
E o outro é o header out, né?
Que daí você vai utilizar um cabeçalho, um bearer, algum outro tipo de cabeçalho nesse sentido,
que você vai definir aqui o nome do cabeçalho, o valor dele,
para o internet bater e falar assim, ó, beleza, passou aqui na autenticação.
Existem vários tipos de autenticação, eu não entendi até hoje,
porque aqui o internet ofereceu só esses dois aqui.
Eu queria muito utilizar o query out, tá?
Se tivesse o query out aqui, a gente ia poder fazer uma autenticação mais legal no NHN,
mas ao longo do curso eu vou mostrar algumas dicas para vocês também,
de como que vocês podem burlar isso daí, tá bom?
Mas é importante entender, pessoal, basic out e header out.
Esses dois aqui, pessoal, são muito utilizados em APIs.
Então, se você vai montar uma API com o NHN,
você vai com certeza utilizar esses caras aqui para poder fazer a autenticação, tá?
Em algumas situações, pessoal, você vai fazer o que a gente chama de autenticação tardia, né?
Que ele é aberto, então o sistema vai conseguir enviar dados para ele,
mas ao longo do workflow você vai fazer algum tipo de verificação,
algum tipo de autenticação.
Se falhar, ele não continua a execução, tá?
Então, existem essas duas maneiras, tá?
Ou você configura já a autenticação aqui, a informação nem chega,
ou você deixa ele aberto, a informação chega e você verifica posteriormente
algum tipo de autenticação ali, ou se aquela pessoa, aquele usuário,
aquele sistema realmente pode enviar informação para você, tá?
Então, é um ponto bem interessante aqui, tá, pessoal?
E eu recomendo que vocês usem, tá?
Sempre que possível, usem a autenticação nos seus webhooks.
Se está montando uma API, vai ser obrigatório utilizar, tá?
Mas, infelizmente, o problema não está do lado do NATN.
Está do lado dos outros sistemas que têm que enviar para vocês essa autenticação
e, geralmente, eles não enviam.
Eles vão sempre trabalhar com os webhooks abertos, tá bom?
