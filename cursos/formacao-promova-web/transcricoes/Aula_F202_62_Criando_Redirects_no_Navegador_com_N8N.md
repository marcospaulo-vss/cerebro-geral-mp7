---
tipo: transcricao-aula
curso: Formação - Promova Web
especialista: Luiz Eduardo Oliveira Fonseca (Promovaweb)
modulo: "03. Integração N8N"
submodulo: "5 Triggers e Webhook no N8N (Módulo Básico)"
tag: "#F202"
message_id: 204
tamanho_mb: 27.18
atualizado: 2026-10-19
---

# #F202 62. Criando Redirects no Navegador com N8N

- **Curso:** [[cursos/formacao-promova-web/CURSO|Formação - Promova Web (Luiz Eduardo Fonseca)]]
- **Módulo:** `03. Integração N8N` | **Submódulo:** `5 Triggers e Webhook no N8N (Módulo Básico)`
- **Tamanho do Arquivo Original:** `27.18 MB`
- **Cérebro de Referência:** [[cerebros_referencias/Luiz_Eduardo_Promovaweb/PERFIL_E_FRAMEWORKS|Dossiê Promovaweb]]
- **Voltar ao Índice:** [[cursos/formacao-promova-web/00_INDICE_FORMACAO_PROMOVA_WEB|Índice de Aulas]]

---

## ⏱️ Transcrição Detalhada com Carimbos de Tempo

[00:00 - 00:27] Pessoal, e tem um item importante também aqui, de abordar com vocês, que no Responde to Webhook, vocês vão ter uma opção aqui que o pessoal usa bastante para poder criar links monitorados, então vamos ver se vocês entendem aqui comigo, eu vou ter aqui no meu Responde to Webhook,
[00:27 - 00:43] eu vou usar a opção Responde with, eu vou pôr aqui Redirect, e eu vou encaminhar o cara para promover o web, tá bom? Então eu vou aqui pelo navegador, o cara vai clicar num link de um e-mail, um link de WhatsApp, ele vai vir aqui para o meu Webhook,
[00:44 - 01:01] aqui no meu Webhook pessoal, tá os dados dele, tá aqui aquele caminho que eu coloquei, a query string dele, tudo certinho, só que olha que legal pessoal, eu vou clicar aqui, eu vou atualizar aqui, ele vai me encaminhar lá para promover o web, olha lá, ele encaminhou para promover o web,
[01:02 - 01:10] só que o que foi legal aqui pessoal, eu posso vir aqui agora, você pode ver que esse Responde to Webhook, ele vai ter todos os dados da requisição,
[01:10 - 01:20] o que acontece pessoal, deixa eu pôr um wait aqui, que vai ficar mais fácil para vocês entenderem, eu vou pôr um wait aqui de 30 segundos, vai, vai ficar mais fácil,
[01:21 - 01:31] vamos vir aqui, vou pôr um wait de 30 segundos, deixa eu torcer para ele voltar aqui, voltou, então eu vou de novo rodar aqui, tá gente,
[01:32 - 01:41] eu vou atualizar aqui, ele me encaminhou para promover o web, só que pode ver pessoal, ele chamou a requisição, eu posso rodar uma série de nodes no meio,
[01:41 - 01:48] ele me mandou lá para promover o web, acabou aqui, aqui acabou a parte HTTP, mas o meu workflow continua rodando,
[01:49 - 01:55] então eu poderia pegar esses dados aqui, porque eu sei que quem clicou nesse link é o cliente promover o web,
[01:55 - 02:00] é esse e-mail com essa idade aqui, que poderia ser o ID do cara, o telefone do cara, o e-mail do cara,
[02:00 - 02:08] então a maneira que vocês têm de criar algum tipo de link monitorado, tá, então você recebeu, o cara clicou,
[02:08 - 02:16] o NHN pegou os dados que estão na URL, encaminhou o cara para o destino, algum destino ali, então vamos supor que esse link aqui,
[02:16 - 02:22] encaminho o cara para uma live minha, tá, e aí eu vou mandar um monte de mensagem de WhatsApp,
[02:22 - 02:29] e no link dessa mensagem vai estar o ID de cada um de vocês, então eu sei qual de vocês clicou para poder acessar a minha live,
[02:30 - 02:35] e o que é legal aqui pessoal, vocês vão clicar, vocês não vão ter que esperar eu fazer uma série de operações,
[02:35 - 02:42] vocês viram aqui ó, vocês vão clicar, eu já vou encaminhar vocês, o meu workflow vai continuar aqui ó, e aqui eu vou salvar no meu MongoDB lá aqui,
[02:43 - 02:49] o João, o Sérgio clicou, o Brasilino clicou, a Sara clicou, aí eu vou poder rodar em segundo plano,
[02:49 - 02:53] uma série de operações, eu vou no meu mouse, eu dou um ponto para vocês,
[02:53 - 02:55] eu posso enviar uma mensagem de obrigado,
[02:56 - 03:00] Olá Sérgio, obrigado aí por participar aqui do webinar, não sei o que, tá,
[03:01 - 03:03] então é legal pessoal, porque vocês conseguem criar algum tipo de redirect,
[03:03 - 03:06] e fazer mais ações do que só o redirect,
[03:06 - 03:08] tá, então você tem que criar um webhook,
[03:08 - 03:12] geralmente você vai querer passar parans ou query,
[03:12 - 03:14] aqui no meus dois tem os dois, para fim didático,
[03:14 - 03:17] mas pode ser parans, pode ser query também,
[03:17 - 03:17] tá bom,
[03:18 - 03:20] vocês vão utilizar o responde to webhook,
[03:20 - 03:22] para poder fazer um redirect para algum lugar,
[03:23 - 03:24] e aqui continua o seu workflow,
[03:25 - 03:26] agora que você captou os dados do cara,
[03:26 - 03:29] você só simplesmente continua a sua vida aí no seu workflow,
[03:30 - 03:31] simples e fácil pessoal,
[03:31 - 03:32] e é um recurso poderosíssimo,
[03:32 - 03:33] tenho certeza,
[03:33 - 03:35] que muitos de vocês que trabalham com marketing,
[03:35 - 03:37] vão usar bastante esse recurso aqui,
[03:37 - 03:38] tá,

---

## 📄 Transcrição Integral Contínua

Pessoal, e tem um item importante também aqui, de abordar com vocês, que no Responde to Webhook, vocês vão ter uma opção aqui que o pessoal usa bastante para poder criar links monitorados, então vamos ver se vocês entendem aqui comigo, eu vou ter aqui no meu Responde to Webhook,
eu vou usar a opção Responde with, eu vou pôr aqui Redirect, e eu vou encaminhar o cara para promover o web, tá bom? Então eu vou aqui pelo navegador, o cara vai clicar num link de um e-mail, um link de WhatsApp, ele vai vir aqui para o meu Webhook,
aqui no meu Webhook pessoal, tá os dados dele, tá aqui aquele caminho que eu coloquei, a query string dele, tudo certinho, só que olha que legal pessoal, eu vou clicar aqui, eu vou atualizar aqui, ele vai me encaminhar lá para promover o web, olha lá, ele encaminhou para promover o web,
só que o que foi legal aqui pessoal, eu posso vir aqui agora, você pode ver que esse Responde to Webhook, ele vai ter todos os dados da requisição,
o que acontece pessoal, deixa eu pôr um wait aqui, que vai ficar mais fácil para vocês entenderem, eu vou pôr um wait aqui de 30 segundos, vai, vai ficar mais fácil,
vamos vir aqui, vou pôr um wait de 30 segundos, deixa eu torcer para ele voltar aqui, voltou, então eu vou de novo rodar aqui, tá gente,
eu vou atualizar aqui, ele me encaminhou para promover o web, só que pode ver pessoal, ele chamou a requisição, eu posso rodar uma série de nodes no meio,
ele me mandou lá para promover o web, acabou aqui, aqui acabou a parte HTTP, mas o meu workflow continua rodando,
então eu poderia pegar esses dados aqui, porque eu sei que quem clicou nesse link é o cliente promover o web,
é esse e-mail com essa idade aqui, que poderia ser o ID do cara, o telefone do cara, o e-mail do cara,
então a maneira que vocês têm de criar algum tipo de link monitorado, tá, então você recebeu, o cara clicou,
o NHN pegou os dados que estão na URL, encaminhou o cara para o destino, algum destino ali, então vamos supor que esse link aqui,
encaminho o cara para uma live minha, tá, e aí eu vou mandar um monte de mensagem de WhatsApp,
e no link dessa mensagem vai estar o ID de cada um de vocês, então eu sei qual de vocês clicou para poder acessar a minha live,
e o que é legal aqui pessoal, vocês vão clicar, vocês não vão ter que esperar eu fazer uma série de operações,
vocês viram aqui ó, vocês vão clicar, eu já vou encaminhar vocês, o meu workflow vai continuar aqui ó, e aqui eu vou salvar no meu MongoDB lá aqui,
o João, o Sérgio clicou, o Brasilino clicou, a Sara clicou, aí eu vou poder rodar em segundo plano,
uma série de operações, eu vou no meu mouse, eu dou um ponto para vocês,
eu posso enviar uma mensagem de obrigado,
Olá Sérgio, obrigado aí por participar aqui do webinar, não sei o que, tá,
então é legal pessoal, porque vocês conseguem criar algum tipo de redirect,
e fazer mais ações do que só o redirect,
tá, então você tem que criar um webhook,
geralmente você vai querer passar parans ou query,
aqui no meus dois tem os dois, para fim didático,
mas pode ser parans, pode ser query também,
tá bom,
vocês vão utilizar o responde to webhook,
para poder fazer um redirect para algum lugar,
e aqui continua o seu workflow,
agora que você captou os dados do cara,
você só simplesmente continua a sua vida aí no seu workflow,
simples e fácil pessoal,
e é um recurso poderosíssimo,
tenho certeza,
que muitos de vocês que trabalham com marketing,
vão usar bastante esse recurso aqui,
tá,
