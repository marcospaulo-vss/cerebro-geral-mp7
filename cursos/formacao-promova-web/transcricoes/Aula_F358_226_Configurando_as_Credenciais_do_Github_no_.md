---
tipo: transcricao-aula
curso: Formação - Promova Web
especialista: Luiz Eduardo Oliveira Fonseca (Promovaweb)
modulo: "03. Integração N8N"
submodulo: "18 Backup e Versionamento dos Workflows no Github"
tag: "#F358"
message_id: 360
tamanho_mb: 22.76
atualizado: 2026-10-19
---

# #F358 226. Configurando as Credenciais do Github no N8N

- **Curso:** [[cursos/formacao-promova-web/CURSO|Formação - Promova Web (Luiz Eduardo Fonseca)]]
- **Módulo:** `03. Integração N8N` | **Submódulo:** `18 Backup e Versionamento dos Workflows no Github`
- **Tamanho do Arquivo Original:** `22.76 MB`
- **Cérebro de Referência:** [[cerebros_referencias/Luiz_Eduardo_Promovaweb/PERFIL_E_FRAMEWORKS|Dossiê Promovaweb]]
- **Voltar ao Índice:** [[cursos/formacao-promova-web/00_INDICE_FORMACAO_PROMOVA_WEB|Índice de Aulas]]

---

## ⏱️ Transcrição Detalhada com Carimbos de Tempo

[00:00 - 00:13] Agora que você já criou a sua conta no GitHub, é hora de a gente configurar a credencial dele lá no N8N.
[00:13 - 00:16] Eu vou usar aqui no curso com vocês a credencial do tipo OAuth.
[00:17 - 00:22] É importante entender, pessoal, que as credenciais do tipo OAuth, elas duram um ano.
[00:22 - 00:29] Um ano para elas ficarem inativas. O Git só vai expirar a sua API se ela ficar mais de um ano inativa, tá bom?
[00:29 - 00:39] Em algumas situações, pessoal, e não é uma questão física, é uma questão fixa, ele pode, a cada 60 dias, expirar a sua credencial se você não utilizar.
[00:40 - 00:45] Como eu vou rodar o meu workflow todo dia, então eu vou estar todo dia chamando aqui o Git, então eu não vou ter esse problema.
[00:45 - 00:54] Mas se você ficar pelo menos dois meses sem utilizar a credencial, ela vai expirar e aí o seu workflow vai parar de funcionar, tá bom?
[00:54 - 00:57] Então aqui no Git, você vai acessar aqui o seu perfil de usuário.
[00:58 - 01:02] Aqui embaixo, ó, tem aqui Settings, você vai clicar em Settings.
[01:03 - 01:07] Aqui mais para baixo, ó, você vai encontrar aqui, ó, Developer Settings.
[01:07 - 01:09] Para mim, hoje aqui é o último item da minha lista.
[01:10 - 01:12] E eu vou clicar aqui em OAuth Apps.
[01:13 - 01:17] Eu vou vir aqui e eu vou registrar um novo OAuth App, tá?
[01:17 - 01:21] Eu vou chamar ele, pessoal, de NHN 5.
[01:26 - 01:34] Para cada cliente que você for colocar na sua conta, caso você queira colocar todos os clientes na sua conta, você vai ter que criar um aplicativo, tá bom?
[01:34 - 01:38] Aqui ele pede o endereço da home, eu vou colocar aqui o próprio endereço do meu NHN, tá?
[01:39 - 01:42] E ele vai pedir também, pessoal, aqui, ó, o Callback URL.
[01:42 - 01:48] Então eu vou vir aqui no meu NHN, eu vou clicar em Credenciais, eu vou pesquisar aqui pelo GitHub.
[01:48 - 01:52] Vai ter aqui, ó, GitHub OAuth 2 API, tá?
[01:52 - 01:55] É o GitHub, tá, pessoal? Não é o GitLab, tá?
[01:55 - 01:59] Então eu vou clicar aqui no GitHub OAuth 2 API e eu vou clicar em Continuar.
[01:59 - 02:01] Tá aqui, ó, a minha Redirect URL.
[02:01 - 02:03] Eu vou clicar nele, eu vou copiar esse valor, ó.
[02:03 - 02:08] Então ele dá essa opção que dá para poder copiar o valor e eu vou colar aqui, tá?
[02:08 - 02:12] Eu não vou marcar essa opção aqui de Enable Device Flow, tá?
[02:12 - 02:14] Então eu vou vir aqui e vou registrar a minha aplicação.
[02:15 - 02:17] Logo de cara, pessoal, ele me dá o Cliente ID.
[02:18 - 02:20] Você pode ver que eu tenho que colocar o Cliente ID aqui, né?
[02:20 - 02:24] Então eu vou copiar isso daqui e vou colar aqui, ó, o Cliente ID.
[02:25 - 02:27] E depois eu vou ter que criar um Secret.
[02:27 - 02:30] Então eu vou vir aqui, eu vou gerar um novo Secret.
[02:30 - 02:35] Ele vai mostrar aqui, ó, ele dá uma mensagem, pessoal, que ele não vai exibir de novo isso daqui.
[02:35 - 02:38] Então é a chance que você tem de copiar e colar agora, tá?
[02:38 - 02:41] Então copiou e colou, beleza, ele não vai mostrar.
[02:41 - 02:46] Se eu recarregar aqui a página, esse meu Secret aqui, ele vai sumir, tá bom?
[02:46 - 02:48] Então eu vou vir aqui, ó, eu vou clicar em Salvar.
[02:49 - 02:53] Clicou em Salvar, pessoal, eu vou ter que vir aqui, ó, e clicar em Connect My Account.
[02:54 - 02:56] Ele vai abrir um pop-up para vocês, tá bom?
[02:56 - 03:00] Vai mostrar aqui as opções que ele vai fazer aqui para você.
[03:00 - 03:03] E eu vou vir aqui, ó, e clicar em Autorize.
[03:04 - 03:08] Eu vou autorizar e ele vai mostrar para mim aqui, ó, a conta conectada.
[03:08 - 03:12] Significa que o NHN conseguiu conectar na minha conta com sucesso.
[03:12 - 03:17] Isso aqui, pessoal, é o único passo mais complicado que eu tenho, que é fazer a conexão com o GitHub.
[03:17 - 03:20] Eu recomendo até que você renomeie, tá?
[03:20 - 03:23] No caso aqui, ó, eu vou pôr GitHub 5.
[03:24 - 03:25] Para que você renomeie.
[03:25 - 03:29] Ah, Luiz, eu tenho um NHN aqui que eu tenho vários clientes conectados.
[03:29 - 03:32] Então nomeia cada conexão que você fizer com conta de cliente.
[03:32 - 03:35] Então aqui está o meu Cliente ID, o meu Secret.
[03:35 - 03:40] Se eu recarregar aqui a página, ó, eu não vou poder mais ver aqui o meu Secret, tá bom?
[03:40 - 03:45] Então ele vai ficar pronto aqui, mas está prontinho, está conectado aqui o meu NHN no GitHub.
[03:45 - 03:48] Se inscreva no canal e ative o sininho.

---

## 📄 Transcrição Integral Contínua

Agora que você já criou a sua conta no GitHub, é hora de a gente configurar a credencial dele lá no N8N.
Eu vou usar aqui no curso com vocês a credencial do tipo OAuth.
É importante entender, pessoal, que as credenciais do tipo OAuth, elas duram um ano.
Um ano para elas ficarem inativas. O Git só vai expirar a sua API se ela ficar mais de um ano inativa, tá bom?
Em algumas situações, pessoal, e não é uma questão física, é uma questão fixa, ele pode, a cada 60 dias, expirar a sua credencial se você não utilizar.
Como eu vou rodar o meu workflow todo dia, então eu vou estar todo dia chamando aqui o Git, então eu não vou ter esse problema.
Mas se você ficar pelo menos dois meses sem utilizar a credencial, ela vai expirar e aí o seu workflow vai parar de funcionar, tá bom?
Então aqui no Git, você vai acessar aqui o seu perfil de usuário.
Aqui embaixo, ó, tem aqui Settings, você vai clicar em Settings.
Aqui mais para baixo, ó, você vai encontrar aqui, ó, Developer Settings.
Para mim, hoje aqui é o último item da minha lista.
E eu vou clicar aqui em OAuth Apps.
Eu vou vir aqui e eu vou registrar um novo OAuth App, tá?
Eu vou chamar ele, pessoal, de NHN 5.
Para cada cliente que você for colocar na sua conta, caso você queira colocar todos os clientes na sua conta, você vai ter que criar um aplicativo, tá bom?
Aqui ele pede o endereço da home, eu vou colocar aqui o próprio endereço do meu NHN, tá?
E ele vai pedir também, pessoal, aqui, ó, o Callback URL.
Então eu vou vir aqui no meu NHN, eu vou clicar em Credenciais, eu vou pesquisar aqui pelo GitHub.
Vai ter aqui, ó, GitHub OAuth 2 API, tá?
É o GitHub, tá, pessoal? Não é o GitLab, tá?
Então eu vou clicar aqui no GitHub OAuth 2 API e eu vou clicar em Continuar.
Tá aqui, ó, a minha Redirect URL.
Eu vou clicar nele, eu vou copiar esse valor, ó.
Então ele dá essa opção que dá para poder copiar o valor e eu vou colar aqui, tá?
Eu não vou marcar essa opção aqui de Enable Device Flow, tá?
Então eu vou vir aqui e vou registrar a minha aplicação.
Logo de cara, pessoal, ele me dá o Cliente ID.
Você pode ver que eu tenho que colocar o Cliente ID aqui, né?
Então eu vou copiar isso daqui e vou colar aqui, ó, o Cliente ID.
E depois eu vou ter que criar um Secret.
Então eu vou vir aqui, eu vou gerar um novo Secret.
Ele vai mostrar aqui, ó, ele dá uma mensagem, pessoal, que ele não vai exibir de novo isso daqui.
Então é a chance que você tem de copiar e colar agora, tá?
Então copiou e colou, beleza, ele não vai mostrar.
Se eu recarregar aqui a página, esse meu Secret aqui, ele vai sumir, tá bom?
Então eu vou vir aqui, ó, eu vou clicar em Salvar.
Clicou em Salvar, pessoal, eu vou ter que vir aqui, ó, e clicar em Connect My Account.
Ele vai abrir um pop-up para vocês, tá bom?
Vai mostrar aqui as opções que ele vai fazer aqui para você.
E eu vou vir aqui, ó, e clicar em Autorize.
Eu vou autorizar e ele vai mostrar para mim aqui, ó, a conta conectada.
Significa que o NHN conseguiu conectar na minha conta com sucesso.
Isso aqui, pessoal, é o único passo mais complicado que eu tenho, que é fazer a conexão com o GitHub.
Eu recomendo até que você renomeie, tá?
No caso aqui, ó, eu vou pôr GitHub 5.
Para que você renomeie.
Ah, Luiz, eu tenho um NHN aqui que eu tenho vários clientes conectados.
Então nomeia cada conexão que você fizer com conta de cliente.
Então aqui está o meu Cliente ID, o meu Secret.
Se eu recarregar aqui a página, ó, eu não vou poder mais ver aqui o meu Secret, tá bom?
Então ele vai ficar pronto aqui, mas está prontinho, está conectado aqui o meu NHN no GitHub.
Se inscreva no canal e ative o sininho.
