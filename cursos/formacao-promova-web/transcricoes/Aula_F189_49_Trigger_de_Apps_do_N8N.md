---
tipo: transcricao-aula
curso: Formação - Promova Web
especialista: Luiz Eduardo Oliveira Fonseca (Promovaweb)
modulo: "03. Integração N8N"
submodulo: "5 Triggers e Webhook no N8N (Módulo Básico)"
tag: "#F189"
message_id: 191
tamanho_mb: 42.61
atualizado: 2026-10-19
---

# #F189 49. Trigger de Apps do N8N

- **Curso:** [[cursos/formacao-promova-web/CURSO|Formação - Promova Web (Luiz Eduardo Fonseca)]]
- **Módulo:** `03. Integração N8N` | **Submódulo:** `5 Triggers e Webhook no N8N (Módulo Básico)`
- **Tamanho do Arquivo Original:** `42.61 MB`
- **Cérebro de Referência:** [[cerebros_referencias/Luiz_Eduardo_Promovaweb/PERFIL_E_FRAMEWORKS|Dossiê Promovaweb]]
- **Voltar ao Índice:** [[cursos/formacao-promova-web/00_INDICE_FORMACAO_PROMOVA_WEB|Índice de Aulas]]

---

## ⏱️ Transcrição Detalhada com Carimbos de Tempo

[00:00 - 00:24] Pessoal, aqui no N8N, vocês vão ter também o que ele chama de OnAppEvent, são os gatilhos de aplicativos, todos esses outros gatilhos aqui são internos do N8N, com exceção desse Other aqui, que daqui a pouquinho eu vou mostrar para vocês também,
[00:24 - 00:54] mas esse OnAppEvent, isso aqui é legal pessoal, porque isso aqui também é um dos pilares do N8N, ao longo do tempo a equipe do N8N, eles dizem que são mais de 250 integrações, eu nunca contei, mas eu acho que já tem mais hoje, esse slogan eles usam já desde 2021, 2021 para cá surgiram vários nodes aí né, mas cada aplicativo que vocês for utilizar pessoal, eu tenho certeza que o N8N já tem alguma integração com ele,
[00:54 - 01:12] a não ser que seja um aplicativo muito específico mesmo, algo novo, ou algum sistema nacional, aí talvez não tenha, vocês vão manipular através de API, na aula de amanhã a gente vai ver esse uso de API, mas pode ser ter, se for algum sistema grande, se for algum sistema popular, ele tem aqui, e o legal do OnAppEvent,
[01:12 - 01:29] eu vou pegar aqui o caso do Maltic para vocês verem, esse do Maltic aqui, é que isso aqui vai ficar, pode ver que ele tem aqui Actions, que são as ações que eu posso executar no Maltic, mas tem Trigger, que são eventos que acontecem no Maltic,
[01:29 - 01:45] e ele encaminha aqui para mim, para começar o meu workflow, pessoal, aqui na N8N, internamente, internamente, a grande maioria, a maioria esmagadora, dessas integrações de Triggers, elas por baixo do pano, elas são Webhooks,
[01:45 - 02:06] Eu vou mostrar para vocês aqui o caso do Maltic, para vocês entenderem o que eu estou falando, então eu vou abrir aqui o meu Maltic, pessoal, é um Maltic de teste, ele é totalmente zoado, bagunçado, que a função dele é CS, os meus Maltic são bonitinhos, mas o de teste, ele leva, ele é realmente um Maltic de teste,
[02:06 - 02:21] Então aqui no Maltic, pessoal, eu tenho aqui o Webhooks, então eu posso vir aqui no Maltic e configurar um Webhook para, assim que acontecer algum desses eventos no Maltic, ele encaminhar lá para mim, para o N8N, tá bom?
[02:21 - 02:31] Então, eu tenho que vir aqui manualmente e criar esses Webhooks, quando eu uso o Trigger do Maltic, pessoal, e a grande maioria dos Triggers que vocês vão utilizar, eles vão fazer a mesma coisa,
[02:31 - 02:44] Eu tenho aqui já esse meu Maltic conectado, é que sai um pouco do escopo do curso nesse momento, como é que eu faço isso, mas vamos supor, pessoal, que eu quero receber aqui um evento de contato atualizado,
[02:44 - 02:56] então eu vou ter aqui esse evento de Webhook, contato atualizado aqui, o que acontece, pessoal, assim que eu atualizar um contato no Maltic, ele vai chamar esse Webhook aqui, ele vai rodar esse workflow,
[02:57 - 03:03] Só que olha que legal, pessoal, se eu venho aqui e aperto esse botão teste, o que o N8N faz para mim?
[03:03 - 03:09] Ele vai lá no meu Maltic, ele cria um Webhook para mim, eu não tinha nenhum Webhook, agora eu tenho um, tá vendo?
[03:09 - 03:16] Esse Webhook, o próprio N8N criou para mim, se eu venho aqui e paro esse processo, ele apaga para mim o Webhook,
[03:16 - 03:28] Se eu venho aqui e ativo meu workflow, ele cria lá um Webhook para mim, se eu venho aqui e desativo meu workflow, ele apaga lá o Webhook para mim.
[03:29 - 03:40] Então, pessoal, no fim das contas, esse Node aqui e a grande maioria dos Nodes são Webhooks por trás, eles são Webhooks com uma carinha mais bonita,
[03:40 - 03:46] com o logo de algum sistema e com opções mais específicas, mas também são Webhooks, tá?
[03:46 - 03:52] Então, para muita gente que tem curiosidade de entender como é que as coisas funcionam, o Maltic é assim, tá?
[03:52 - 03:57] Então, ele vai criar para você um Webhook lá dentro.
[03:58 - 03:59] Luiz, só o Maltic é assim?
[03:59 - 04:01] A grande maioria não.
[04:01 - 04:07] Lógico, pessoal, que todos os sistemas cuja integração é através de um Webhook, vai ser feito dessa maneira.
[04:08 - 04:10] O que o N8N quis fazer com isso daqui, pessoal?
[04:11 - 04:19] Eliminar eu ter que criar um Webhook, eu ter que vir aqui no meu Maltic, cadastrar o meu Webhook, escolher os eventos, salvar.
[04:19 - 04:22] O N8N falou assim, deixa que eu faço do meu lado aqui.
[04:22 - 04:25] Então, eu vou na API do Maltic, eu vou criar um Webhook lá para você.
[04:26 - 04:28] Isso aqui, pessoal, chama economia de tempo, tá?
[04:28 - 04:29] É muito legal isso daqui.
[04:30 - 04:32] Quebra muito, muito, muito o nosso galho.
[04:32 - 04:39] Luiz, você quer dizer então que se eu apagar esse Node e utilizar o Node Webhook e ir lá manualmente cadastrado, dá na mesma?
[04:40 - 04:41] Exatamente a mesma.
[04:42 - 04:43] Dá exatamente a mesma.
[04:43 - 04:43] Tá bom, pessoal?
[04:43 - 04:50] Então, só para vocês entendam que esses triggers de aplicativos aqui, eles nada mais são do que o Webhooks, tá?
[04:50 - 04:57] Com exceção, é claro, dos triggers de aplicativo que não são Webhooks.
[04:57 - 05:00] Como, por exemplo, o nosso amigo Rabbit.
[05:00 - 05:02] Então, eu tenho aqui um Rabbit.
[05:04 - 05:06] O Rabbit é um String.
[05:06 - 05:09] Então, pode ver, eu tenho ações no Rabbit e eu também tenho aqui os eventos do Rabbit.
[05:10 - 05:11] Ele é uma String.
[05:12 - 05:22] Então, por ele ser uma String, ele vai abrir, assim que eu ativar esse workflow aqui, ele vai abrir uma conexão lá com o meu Rabbit.
[05:22 - 05:24] Ele vai abrir essa conexão com o meu Rabbit.
[05:25 - 05:29] Essa conexão vai ficar de pé até eu vir aqui e desativar o meu workflow.
[05:29 - 05:32] Luiz, só o Rabbit quer String?
[05:32 - 05:32] Não.
[05:33 - 05:40] Aqui, pessoal, de cabeça, o Redis, ele vai ter uma String, que é um sistema de PubSub do Redis.
[05:40 - 05:42] O Rabbit é uma String.
[05:42 - 05:47] Vocês vão ter aqui, por exemplo, alguns bancos de dados que também fazem String.
[05:47 - 05:50] Então, vocês vão ter algum sistema de arquivo que também faz String.
[05:51 - 05:53] Então, não são muitos os nodes.
[05:53 - 05:58] A grande maioria são Webhooks, mas o NETN tem suporte também para String.
[05:59 - 06:01] Então, é importante entender essa questão aqui.
[06:01 - 06:07] Esses nodes de aplicativos, pessoal, a própria equipe do NETN desenvolve para vocês.
[06:07 - 06:09] Então, eles vão vir aqui no Maltic.
[06:10 - 06:17] Eles vão criar para mim aqui, então, esse trigger de Webhooks do Maltic, que me ajudou bastante, pessoal.
[06:17 - 06:19] Isso aqui é um recurso muito legal de utilizar do Maltic.
[06:19 - 06:22] Então, por exemplo, eu escolhi aqui o evento de abertura de e-mail.
[06:22 - 06:24] Eu mandei um monte de e-mail hoje de manhã.
[06:24 - 06:31] Assim que alguém abrir esse e-mail, eu vou receber nesse workflow aqui todos os dados.
[06:31 - 06:35] Sobre a abertura dele, qual o lead que foi, qual o e-mail que foi.
[06:35 - 06:38] Então, assim, para eu poder alimentar um CRM, para eu poder trabalhar mais a informação.
[06:39 - 06:40] Isso aqui é maravilhoso, pessoal.
[06:41 - 06:44] Então, esses triggers, geralmente, são Webhooks por trás.
[06:45 - 06:48] E eu aconselho que vocês usem bastante esses triggers aqui.
[06:48 - 06:53] Esses específicos de aplicativo, porque eles resolvem muitos problemas, tá bom?

---

## 📄 Transcrição Integral Contínua

Pessoal, aqui no N8N, vocês vão ter também o que ele chama de OnAppEvent, são os gatilhos de aplicativos, todos esses outros gatilhos aqui são internos do N8N, com exceção desse Other aqui, que daqui a pouquinho eu vou mostrar para vocês também,
mas esse OnAppEvent, isso aqui é legal pessoal, porque isso aqui também é um dos pilares do N8N, ao longo do tempo a equipe do N8N, eles dizem que são mais de 250 integrações, eu nunca contei, mas eu acho que já tem mais hoje, esse slogan eles usam já desde 2021, 2021 para cá surgiram vários nodes aí né, mas cada aplicativo que vocês for utilizar pessoal, eu tenho certeza que o N8N já tem alguma integração com ele,
a não ser que seja um aplicativo muito específico mesmo, algo novo, ou algum sistema nacional, aí talvez não tenha, vocês vão manipular através de API, na aula de amanhã a gente vai ver esse uso de API, mas pode ser ter, se for algum sistema grande, se for algum sistema popular, ele tem aqui, e o legal do OnAppEvent,
eu vou pegar aqui o caso do Maltic para vocês verem, esse do Maltic aqui, é que isso aqui vai ficar, pode ver que ele tem aqui Actions, que são as ações que eu posso executar no Maltic, mas tem Trigger, que são eventos que acontecem no Maltic,
e ele encaminha aqui para mim, para começar o meu workflow, pessoal, aqui na N8N, internamente, internamente, a grande maioria, a maioria esmagadora, dessas integrações de Triggers, elas por baixo do pano, elas são Webhooks,
Eu vou mostrar para vocês aqui o caso do Maltic, para vocês entenderem o que eu estou falando, então eu vou abrir aqui o meu Maltic, pessoal, é um Maltic de teste, ele é totalmente zoado, bagunçado, que a função dele é CS, os meus Maltic são bonitinhos, mas o de teste, ele leva, ele é realmente um Maltic de teste,
Então aqui no Maltic, pessoal, eu tenho aqui o Webhooks, então eu posso vir aqui no Maltic e configurar um Webhook para, assim que acontecer algum desses eventos no Maltic, ele encaminhar lá para mim, para o N8N, tá bom?
Então, eu tenho que vir aqui manualmente e criar esses Webhooks, quando eu uso o Trigger do Maltic, pessoal, e a grande maioria dos Triggers que vocês vão utilizar, eles vão fazer a mesma coisa,
Eu tenho aqui já esse meu Maltic conectado, é que sai um pouco do escopo do curso nesse momento, como é que eu faço isso, mas vamos supor, pessoal, que eu quero receber aqui um evento de contato atualizado,
então eu vou ter aqui esse evento de Webhook, contato atualizado aqui, o que acontece, pessoal, assim que eu atualizar um contato no Maltic, ele vai chamar esse Webhook aqui, ele vai rodar esse workflow,
Só que olha que legal, pessoal, se eu venho aqui e aperto esse botão teste, o que o N8N faz para mim?
Ele vai lá no meu Maltic, ele cria um Webhook para mim, eu não tinha nenhum Webhook, agora eu tenho um, tá vendo?
Esse Webhook, o próprio N8N criou para mim, se eu venho aqui e paro esse processo, ele apaga para mim o Webhook,
Se eu venho aqui e ativo meu workflow, ele cria lá um Webhook para mim, se eu venho aqui e desativo meu workflow, ele apaga lá o Webhook para mim.
Então, pessoal, no fim das contas, esse Node aqui e a grande maioria dos Nodes são Webhooks por trás, eles são Webhooks com uma carinha mais bonita,
com o logo de algum sistema e com opções mais específicas, mas também são Webhooks, tá?
Então, para muita gente que tem curiosidade de entender como é que as coisas funcionam, o Maltic é assim, tá?
Então, ele vai criar para você um Webhook lá dentro.
Luiz, só o Maltic é assim?
A grande maioria não.
Lógico, pessoal, que todos os sistemas cuja integração é através de um Webhook, vai ser feito dessa maneira.
O que o N8N quis fazer com isso daqui, pessoal?
Eliminar eu ter que criar um Webhook, eu ter que vir aqui no meu Maltic, cadastrar o meu Webhook, escolher os eventos, salvar.
O N8N falou assim, deixa que eu faço do meu lado aqui.
Então, eu vou na API do Maltic, eu vou criar um Webhook lá para você.
Isso aqui, pessoal, chama economia de tempo, tá?
É muito legal isso daqui.
Quebra muito, muito, muito o nosso galho.
Luiz, você quer dizer então que se eu apagar esse Node e utilizar o Node Webhook e ir lá manualmente cadastrado, dá na mesma?
Exatamente a mesma.
Dá exatamente a mesma.
Tá bom, pessoal?
Então, só para vocês entendam que esses triggers de aplicativos aqui, eles nada mais são do que o Webhooks, tá?
Com exceção, é claro, dos triggers de aplicativo que não são Webhooks.
Como, por exemplo, o nosso amigo Rabbit.
Então, eu tenho aqui um Rabbit.
O Rabbit é um String.
Então, pode ver, eu tenho ações no Rabbit e eu também tenho aqui os eventos do Rabbit.
Ele é uma String.
Então, por ele ser uma String, ele vai abrir, assim que eu ativar esse workflow aqui, ele vai abrir uma conexão lá com o meu Rabbit.
Ele vai abrir essa conexão com o meu Rabbit.
Essa conexão vai ficar de pé até eu vir aqui e desativar o meu workflow.
Luiz, só o Rabbit quer String?
Não.
Aqui, pessoal, de cabeça, o Redis, ele vai ter uma String, que é um sistema de PubSub do Redis.
O Rabbit é uma String.
Vocês vão ter aqui, por exemplo, alguns bancos de dados que também fazem String.
Então, vocês vão ter algum sistema de arquivo que também faz String.
Então, não são muitos os nodes.
A grande maioria são Webhooks, mas o NETN tem suporte também para String.
Então, é importante entender essa questão aqui.
Esses nodes de aplicativos, pessoal, a própria equipe do NETN desenvolve para vocês.
Então, eles vão vir aqui no Maltic.
Eles vão criar para mim aqui, então, esse trigger de Webhooks do Maltic, que me ajudou bastante, pessoal.
Isso aqui é um recurso muito legal de utilizar do Maltic.
Então, por exemplo, eu escolhi aqui o evento de abertura de e-mail.
Eu mandei um monte de e-mail hoje de manhã.
Assim que alguém abrir esse e-mail, eu vou receber nesse workflow aqui todos os dados.
Sobre a abertura dele, qual o lead que foi, qual o e-mail que foi.
Então, assim, para eu poder alimentar um CRM, para eu poder trabalhar mais a informação.
Isso aqui é maravilhoso, pessoal.
Então, esses triggers, geralmente, são Webhooks por trás.
E eu aconselho que vocês usem bastante esses triggers aqui.
Esses específicos de aplicativo, porque eles resolvem muitos problemas, tá bom?
