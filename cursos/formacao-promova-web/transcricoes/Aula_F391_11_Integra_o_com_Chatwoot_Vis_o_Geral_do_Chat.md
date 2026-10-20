---
tipo: transcricao-aula
curso: Formação - Promova Web
especialista: Luiz Eduardo Oliveira Fonseca (Promovaweb)
modulo: "04. Automação WhatsApp"
submodulo: ""
tag: "#F391"
message_id: 393
tamanho_mb: 92.93
atualizado: 2026-10-19
---

# #F391 11. Integração com Chatwoot - Visão Geral do Chatwoot

- **Curso:** [[cursos/formacao-promova-web/CURSO|Formação - Promova Web (Luiz Eduardo Fonseca)]]
- **Módulo:** `04. Automação WhatsApp`
- **Tamanho do Arquivo Original:** `92.93 MB`
- **Cérebro de Referência:** [[cerebros_referencias/Luiz_Eduardo_Promovaweb/PERFIL_E_FRAMEWORKS|Dossiê Promovaweb]]
- **Voltar ao Índice:** [[cursos/formacao-promova-web/00_INDICE_FORMACAO_PROMOVA_WEB|Índice de Aulas]]

---

## ⏱️ Transcrição Detalhada com Carimbos de Tempo

[00:00 - 00:18] Pessoal, então nesse módulo aqui eu vou falar com vocês sobre o Chatwoot. O Chatwoot, pessoal, ele tem um lugar especial aqui na nossa formação, porque ele vai se encaixar ali como uma espécie de painel de visualização de tudo que acontece no seu WhatsApp.
[00:18 - 00:29] Então daqui a pouquinho eu vou explicar para vocês, tá, como é que funciona, mas a grosso modo é assim. Luiz, eu preciso do Chatwoot? Pessoal, você precisa do Chatwoot.
[00:30 - 00:39] Por quê? Se você for fazer um atendimento humano, você precisa dele. Ele vai ser infinitamente melhor do que você usar o WhatsApp Web, por exemplo.
[00:40 - 00:48] Se você vai fazer um atendimento multicanal, você precisa dele, tá? Luiz, não vou fazer nenhum tipo de atendimento humano.
[00:48 - 00:57] Mesmo assim, pessoal, é interessante você usar ele, porque no menor dos casos, na menor das situações, ele vai ser um grande debulgador.
[00:58 - 01:01] Através dele, eu vou poder ver as automações acontecendo.
[01:01 - 01:08] Eu vou poder ver o Tapbot respondendo, o DeFi respondendo, o OpenAI respondendo, o NHN enviando mensagem para as pessoas.
[01:09 - 01:12] Tudo, no fim das contas, vai aparecer para você no Chatwoot.
[01:12 - 01:19] Então, até para quem não vai usar algum tipo de atendimento humano, o Chatwoot tem ali o seu valor, tá?
[01:19 - 01:25] Então, eu queria passar com vocês um pouco sobre o que é esse tal de Chatwoot, tá, gente?
[01:25 - 01:34] Para quem nunca viu o Chatwoot, é a primeira vez que está vendo o Chatwoot, ele é esse cara aqui, uma plataforma muito bem feita, um código muito bem feito.
[01:34 - 01:36] Ele é feito sob o Rubion Reios.
[01:36 - 01:39] Eu trabalhei 10 anos com o Rubion Reios, conheço bastante do framework.
[01:40 - 01:44] Olhando o código, você percebe que ele é muito bem desenvolvido, tá?
[01:44 - 01:46] E ele é uma plataforma, pessoal, de atendimento.
[01:47 - 01:49] Inicialmente, vamos pensar assim, o que é o Chatwoot?
[01:49 - 01:51] Uma plataforma de atendimento, tá?
[01:52 - 01:57] Só que ele é um atendimento, pessoal, um pouco diferente do que vocês estão acostumados.
[01:57 - 02:00] Daqui a pouquinho eu vou passar com vocês, explicar um pouco mais isso para vocês.
[02:00 - 02:09] Mas existem camadas aqui que vocês têm que entender em relação ao Chatwoot.
[02:09 - 02:17] E o objetivo dessa formação é trazer para vocês esse conhecimento, trazer para vocês essa abordagem de entender qual é o papel dele, tá?
[02:17 - 02:22] Então, de início, pessoal, o nosso foco do curso é usar o Chatwoot com o WhatsApp.
[02:23 - 02:25] Só que o Chatwoot não para aí, pessoal.
[02:25 - 02:27] Ele tem integração com o Facebook Messenger.
[02:28 - 02:29] É uma integração um pouco mais complicada.
[02:30 - 02:31] Depois eu vou falar com vocês.
[02:31 - 02:35] Tem integração com o seu site.
[02:35 - 02:38] Ele tem integração com a API oficial do WhatsApp.
[02:39 - 02:41] Ele tem integração com uma API genérica.
[02:41 - 02:45] É em cima dessa API genérica que a gente vai utilizar a Evolution com ele, tá?
[02:46 - 02:49] E aqui, pessoal, a ideia dele ser Omnichannel, né?
[02:49 - 02:51] Ele literalmente é Omnichannel.
[02:52 - 02:57] Porque, de novo, eu posso colocar aqui um Gmail, eu posso colocar WhatsApp, eu posso pôr um Telegram, né?
[02:57 - 03:00] Você consegue ter numa aplicação só todo esse atendimento.
[03:01 - 03:04] O foco do nosso curso é ensinar para vocês a parte de WhatsApp.
[03:04 - 03:11] Porque todos os outros módulos, pessoal, exigem, no caso da meta, que você tenha uma aplicação homologada.
[03:11 - 03:12] E aí fica um pouco mais difícil, pessoal.
[03:12 - 03:14] Não é uma coisa acessível para todo mundo.
[03:15 - 03:20] Existem empresas que são especializadas em fazer a sua conta ser aprovada.
[03:20 - 03:22] Então, foge muito do escopo do nosso curso.
[03:22 - 03:28] O escopo do nosso curso é ensinar para vocês o chatute para que vocês usem com o WhatsApp, tá, gente?
[03:29 - 03:33] E no caso aqui, pessoal, ele realmente consegue substituir a grande parte.
[03:34 - 03:36] Eu já usei o HubSpot, eu ainda uso o HubSpot.
[03:37 - 03:42] Eu só uso o HubSpot na PowerTik, pessoal, porque eu tenho muitos e muitos e muitos anos de histórico ali.
[03:42 - 03:48] Mas eu vou dizer para vocês que o chatute dá um show no chat do HubSpot.
[03:48 - 03:49] Um show, tá?
[03:50 - 03:56] Se você usa qualquer outra ferramenta do mercado, pessoal, que faz o atendimento, dá uma avaliadinha no chatute.
[03:56 - 03:59] Tenho certeza que ele vai ser uma boa opção para você, tá?
[04:00 - 04:02] Ele tem a opção de equipe, tem colaboração.
[04:03 - 04:05] Dá para usar como SaaS, depois eu vou explicar para vocês isso daí.
[04:06 - 04:11] Ele tem automação, ele tem API, tudo o que você precisa para você ter um bom atendimento,
[04:11 - 04:13] ter uma boa plataforma de atendimento.
[04:13 - 04:17] Tem um aplicativo móvel que você instala no seu celular e, através desse aplicativo,
[04:17 - 04:23] qualquer vendedor na rua, qualquer pessoa na rua consegue conectar o seu chatute e visualizar ali as mensagens.
[04:24 - 04:30] Então, realmente, pessoal, é uma plataforma séria que você deve gerar, deve levar a sério
[04:30 - 04:36] e que vai permitir que você consiga alavancar o uso do seu WhatsApp, tá?
[04:36 - 04:37] Principalmente do WhatsApp.
[04:37 - 04:40] Hoje, pessoal, hoje o nosso foco maior é o WhatsApp.
[04:41 - 04:46] Então, o chatute vai ter um papel fundamental ali para vocês nessa etapa aí, tá bom?

---

## 📄 Transcrição Integral Contínua

Pessoal, então nesse módulo aqui eu vou falar com vocês sobre o Chatwoot. O Chatwoot, pessoal, ele tem um lugar especial aqui na nossa formação, porque ele vai se encaixar ali como uma espécie de painel de visualização de tudo que acontece no seu WhatsApp.
Então daqui a pouquinho eu vou explicar para vocês, tá, como é que funciona, mas a grosso modo é assim. Luiz, eu preciso do Chatwoot? Pessoal, você precisa do Chatwoot.
Por quê? Se você for fazer um atendimento humano, você precisa dele. Ele vai ser infinitamente melhor do que você usar o WhatsApp Web, por exemplo.
Se você vai fazer um atendimento multicanal, você precisa dele, tá? Luiz, não vou fazer nenhum tipo de atendimento humano.
Mesmo assim, pessoal, é interessante você usar ele, porque no menor dos casos, na menor das situações, ele vai ser um grande debulgador.
Através dele, eu vou poder ver as automações acontecendo.
Eu vou poder ver o Tapbot respondendo, o DeFi respondendo, o OpenAI respondendo, o NHN enviando mensagem para as pessoas.
Tudo, no fim das contas, vai aparecer para você no Chatwoot.
Então, até para quem não vai usar algum tipo de atendimento humano, o Chatwoot tem ali o seu valor, tá?
Então, eu queria passar com vocês um pouco sobre o que é esse tal de Chatwoot, tá, gente?
Para quem nunca viu o Chatwoot, é a primeira vez que está vendo o Chatwoot, ele é esse cara aqui, uma plataforma muito bem feita, um código muito bem feito.
Ele é feito sob o Rubion Reios.
Eu trabalhei 10 anos com o Rubion Reios, conheço bastante do framework.
Olhando o código, você percebe que ele é muito bem desenvolvido, tá?
E ele é uma plataforma, pessoal, de atendimento.
Inicialmente, vamos pensar assim, o que é o Chatwoot?
Uma plataforma de atendimento, tá?
Só que ele é um atendimento, pessoal, um pouco diferente do que vocês estão acostumados.
Daqui a pouquinho eu vou passar com vocês, explicar um pouco mais isso para vocês.
Mas existem camadas aqui que vocês têm que entender em relação ao Chatwoot.
E o objetivo dessa formação é trazer para vocês esse conhecimento, trazer para vocês essa abordagem de entender qual é o papel dele, tá?
Então, de início, pessoal, o nosso foco do curso é usar o Chatwoot com o WhatsApp.
Só que o Chatwoot não para aí, pessoal.
Ele tem integração com o Facebook Messenger.
É uma integração um pouco mais complicada.
Depois eu vou falar com vocês.
Tem integração com o seu site.
Ele tem integração com a API oficial do WhatsApp.
Ele tem integração com uma API genérica.
É em cima dessa API genérica que a gente vai utilizar a Evolution com ele, tá?
E aqui, pessoal, a ideia dele ser Omnichannel, né?
Ele literalmente é Omnichannel.
Porque, de novo, eu posso colocar aqui um Gmail, eu posso colocar WhatsApp, eu posso pôr um Telegram, né?
Você consegue ter numa aplicação só todo esse atendimento.
O foco do nosso curso é ensinar para vocês a parte de WhatsApp.
Porque todos os outros módulos, pessoal, exigem, no caso da meta, que você tenha uma aplicação homologada.
E aí fica um pouco mais difícil, pessoal.
Não é uma coisa acessível para todo mundo.
Existem empresas que são especializadas em fazer a sua conta ser aprovada.
Então, foge muito do escopo do nosso curso.
O escopo do nosso curso é ensinar para vocês o chatute para que vocês usem com o WhatsApp, tá, gente?
E no caso aqui, pessoal, ele realmente consegue substituir a grande parte.
Eu já usei o HubSpot, eu ainda uso o HubSpot.
Eu só uso o HubSpot na PowerTik, pessoal, porque eu tenho muitos e muitos e muitos anos de histórico ali.
Mas eu vou dizer para vocês que o chatute dá um show no chat do HubSpot.
Um show, tá?
Se você usa qualquer outra ferramenta do mercado, pessoal, que faz o atendimento, dá uma avaliadinha no chatute.
Tenho certeza que ele vai ser uma boa opção para você, tá?
Ele tem a opção de equipe, tem colaboração.
Dá para usar como SaaS, depois eu vou explicar para vocês isso daí.
Ele tem automação, ele tem API, tudo o que você precisa para você ter um bom atendimento,
ter uma boa plataforma de atendimento.
Tem um aplicativo móvel que você instala no seu celular e, através desse aplicativo,
qualquer vendedor na rua, qualquer pessoa na rua consegue conectar o seu chatute e visualizar ali as mensagens.
Então, realmente, pessoal, é uma plataforma séria que você deve gerar, deve levar a sério
e que vai permitir que você consiga alavancar o uso do seu WhatsApp, tá?
Principalmente do WhatsApp.
Hoje, pessoal, hoje o nosso foco maior é o WhatsApp.
Então, o chatute vai ter um papel fundamental ali para vocês nessa etapa aí, tá bom?
