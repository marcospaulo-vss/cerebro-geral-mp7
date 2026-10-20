---
tipo: transcricao-aula
curso: Formação - Promova Web
especialista: Luiz Eduardo Oliveira Fonseca (Promovaweb)
modulo: "02. Setup das Aplicações"
submodulo: "6. Chatwoot"
tag: "#F100"
message_id: 102
tamanho_mb: 47.64
atualizado: 2026-10-19
---

# #F100 74. Deploy do Chatwoot no Swarm

- **Curso:** [[cursos/formacao-promova-web/CURSO|Formação - Promova Web (Luiz Eduardo Fonseca)]]
- **Módulo:** `02. Setup das Aplicações` | **Submódulo:** `6. Chatwoot`
- **Tamanho do Arquivo Original:** `47.64 MB`
- **Cérebro de Referência:** [[cerebros_referencias/Luiz_Eduardo_Promovaweb/PERFIL_E_FRAMEWORKS|Dossiê Promovaweb]]
- **Voltar ao Índice:** [[cursos/formacao-promova-web/00_INDICE_FORMACAO_PROMOVA_WEB|Índice de Aulas]]

---

## ⏱️ Transcrição Detalhada com Carimbos de Tempo

[00:00 - 00:24] Pessoal, uma vez que eu já, então, criei o banco de dados, é a hora de rodar o stack do Chatwooch no servidor, então eu vou abrir aqui o stack do admin, eu primeiro, pessoal, eu vou rodar o stack do admin, tá bom? Então eu vou vir aqui, eu vou acessar meu Portainer, eu vou vir aqui em stacks, eu vou clicar em adicionar stack, e eu vou colar aqui o stack do Chatwooch.
[00:24 - 00:40] Colei aqui o stack, pessoal, aqui em cima eu vou ter Chatwooch admin, tá? Eu vou vir aqui e eu vou copiar esse nome para o nome da stack, então eu estou usando no curso esse padrão, espero que vocês sigam esse padrão também, o nome do stack vai ser sempre o nome do serviço, tá?
[00:41 - 00:48] Eu vou vir aqui e eu vou rodar esse stack, vim aqui e rodeio o stack. Vai acontecer aquele processo de sempre, né?
[00:48 - 00:55] O Docker vai baixar a imagem do Chatwooch, depois que ele baixou a imagem do Chatwooch, ele vai executar a aplicação.
[00:55 - 00:59] Enquanto tiver como preparing aqui, significa que ele está baixando essa imagem.
[00:59 - 01:03] Assim que tiver como running, significa que ele já rodou a aplicação.
[01:04 - 01:11] O Chatwooch, pessoal, ele tem aqui, ó, quase 700 MB de tamanho, então ele é relativamente grande a imagem dele, tá?
[01:11 - 01:15] Então demora um pouquinho para ele poder vir aqui e baixar essa imagem.
[01:15 - 01:21] Mas assim que ele baixar a imagem, ele já vai rodar a aplicação e a gente tem mais uma etapa para vir aqui e concluir.
[01:22 - 01:23] Então está baixando aqui a imagem ainda.
[01:25 - 01:29] Agora assim, ó, está como running, ou seja, já começou a rodar o Chatwooch.
[01:29 - 01:35] Se eu clicar aqui no Chatwooch admin, eu vou vir aqui em logs, eu já vou poder acompanhar o log aqui, ó.
[01:36 - 01:37] Então, prontinho aqui, ó.
[01:38 - 01:45] Deixa eu dar uma puxadinha aqui para ver mais linhas e tirar esse auto-refresh aqui, ó.
[01:45 - 01:45] Olha lá.
[01:46 - 01:50] Então ele começou aqui, fez a verificação, tudo, o banco existe, tudo certo.
[01:51 - 01:53] Pessoal, não começa aqui, tá?
[01:53 - 01:55] Não acaba aqui essa aula.
[01:56 - 01:59] Pode ver que no stack, pessoal, aqui nesse comentário de cima,
[01:59 - 02:01] Eu deixei um comando, ó.
[02:01 - 02:06] Para configurar o Chatwooch, execute o comando abaixo no console do container.
[02:07 - 02:07] Aqui, ó.
[02:07 - 02:10] Bundle exec, rails, db, Chatwooch, prepare.
[02:11 - 02:15] Pessoal, sempre que você instalar ou você atualizar o Chatwooch,
[02:16 - 02:18] você vai ter que rodar esse passo a passo aqui.
[02:19 - 02:20] Então vocês vão vir aqui, ó.
[02:20 - 02:21] Vão copiar esse comando.
[02:21 - 02:26] Eu vou voltar aqui no meu container, Chatwooch, console.
[02:26 - 02:29] Eu vou escolher aqui, ó, por exemplo, o hash.
[02:29 - 02:29] Vamos ver se ele tem o hash.
[02:30 - 02:31] Tem o hash.
[02:32 - 02:33] E eu vou colar aqui esse comando.
[02:34 - 02:35] Colei o comando, vou apertar enter.
[02:36 - 02:38] Agora, pessoal, ele vai rodar as migrations.
[02:39 - 02:42] Ele vai fazer uma série de operações aqui.
[02:42 - 02:45] E vai criar o banco lá para mim.
[02:45 - 02:46] Prontinho, pessoal.
[02:46 - 02:49] Agora sim está pronto a minha aplicação aqui.
[02:49 - 02:50] Então, Luiz, instalei o Chatwooch.
[02:51 - 02:54] Rodou o stack, espera ele rodar o container.
[02:54 - 02:57] Se conecta no console e roda esse comandinho aqui.
[02:57 - 03:00] Que é para ele poder rodar o seu banco de dados
[03:00 - 03:03] e criar o banco de dados lá na sua aplicação, tá?
[03:03 - 03:07] Então, agora sim, está prontinho aqui para ser usado o Chatwooch.
[03:07 - 03:09] E aí, pessoal, eu vou vir aqui agora
[03:09 - 03:11] e eu vou rodar o outro stack, né?
[03:11 - 03:13] Aqui eu vou pegar o outro stack, que é o Sidekick.
[03:14 - 03:15] Eu vou rodar aqui o Sidekick, ó.
[03:15 - 03:16] Eu vou copiar ele também.
[03:18 - 03:20] Copiei o stack do Sidekick.
[03:20 - 03:21] Eu venho aqui em stacks
[03:21 - 03:23] adicionar stack.
[03:23 - 03:25] E eu vou colar aqui a stack do Sidekick.
[03:27 - 03:31] Eu vou usar o nome do serviço como o nome do stack.
[03:31 - 03:35] Sempre isso daqui para ajudar vocês aí a manter a organização.
[03:35 - 03:36] Vou vir aqui, ó.
[03:36 - 03:38] E eu vou executar ele.
[03:38 - 03:41] Como ele usa a mesma imagem, não vai fazer nenhum download extra.
[03:42 - 03:44] E como eu já rodei aquele comando de preparem no admin,
[03:44 - 03:47] eu não preciso rodar ele no Sidekick.
[03:47 - 03:51] Então, vocês vão ver agora que eu já tenho aqui o Chatwooch Admin rodando
[03:51 - 03:54] e eu tenho o Chatwooch Sidekick também rodando.
[03:54 - 03:57] Você pode vir aqui também e olhar os logs dele, tá, pessoal?
[03:57 - 04:03] Então, bem simples e bem fácil que vocês rodarem ele no stack dele no Swarm.

---

## 📄 Transcrição Integral Contínua

Pessoal, uma vez que eu já, então, criei o banco de dados, é a hora de rodar o stack do Chatwooch no servidor, então eu vou abrir aqui o stack do admin, eu primeiro, pessoal, eu vou rodar o stack do admin, tá bom? Então eu vou vir aqui, eu vou acessar meu Portainer, eu vou vir aqui em stacks, eu vou clicar em adicionar stack, e eu vou colar aqui o stack do Chatwooch.
Colei aqui o stack, pessoal, aqui em cima eu vou ter Chatwooch admin, tá? Eu vou vir aqui e eu vou copiar esse nome para o nome da stack, então eu estou usando no curso esse padrão, espero que vocês sigam esse padrão também, o nome do stack vai ser sempre o nome do serviço, tá?
Eu vou vir aqui e eu vou rodar esse stack, vim aqui e rodeio o stack. Vai acontecer aquele processo de sempre, né?
O Docker vai baixar a imagem do Chatwooch, depois que ele baixou a imagem do Chatwooch, ele vai executar a aplicação.
Enquanto tiver como preparing aqui, significa que ele está baixando essa imagem.
Assim que tiver como running, significa que ele já rodou a aplicação.
O Chatwooch, pessoal, ele tem aqui, ó, quase 700 MB de tamanho, então ele é relativamente grande a imagem dele, tá?
Então demora um pouquinho para ele poder vir aqui e baixar essa imagem.
Mas assim que ele baixar a imagem, ele já vai rodar a aplicação e a gente tem mais uma etapa para vir aqui e concluir.
Então está baixando aqui a imagem ainda.
Agora assim, ó, está como running, ou seja, já começou a rodar o Chatwooch.
Se eu clicar aqui no Chatwooch admin, eu vou vir aqui em logs, eu já vou poder acompanhar o log aqui, ó.
Então, prontinho aqui, ó.
Deixa eu dar uma puxadinha aqui para ver mais linhas e tirar esse auto-refresh aqui, ó.
Olha lá.
Então ele começou aqui, fez a verificação, tudo, o banco existe, tudo certo.
Pessoal, não começa aqui, tá?
Não acaba aqui essa aula.
Pode ver que no stack, pessoal, aqui nesse comentário de cima,
Eu deixei um comando, ó.
Para configurar o Chatwooch, execute o comando abaixo no console do container.
Aqui, ó.
Bundle exec, rails, db, Chatwooch, prepare.
Pessoal, sempre que você instalar ou você atualizar o Chatwooch,
você vai ter que rodar esse passo a passo aqui.
Então vocês vão vir aqui, ó.
Vão copiar esse comando.
Eu vou voltar aqui no meu container, Chatwooch, console.
Eu vou escolher aqui, ó, por exemplo, o hash.
Vamos ver se ele tem o hash.
Tem o hash.
E eu vou colar aqui esse comando.
Colei o comando, vou apertar enter.
Agora, pessoal, ele vai rodar as migrations.
Ele vai fazer uma série de operações aqui.
E vai criar o banco lá para mim.
Prontinho, pessoal.
Agora sim está pronto a minha aplicação aqui.
Então, Luiz, instalei o Chatwooch.
Rodou o stack, espera ele rodar o container.
Se conecta no console e roda esse comandinho aqui.
Que é para ele poder rodar o seu banco de dados
e criar o banco de dados lá na sua aplicação, tá?
Então, agora sim, está prontinho aqui para ser usado o Chatwooch.
E aí, pessoal, eu vou vir aqui agora
e eu vou rodar o outro stack, né?
Aqui eu vou pegar o outro stack, que é o Sidekick.
Eu vou rodar aqui o Sidekick, ó.
Eu vou copiar ele também.
Copiei o stack do Sidekick.
Eu venho aqui em stacks
adicionar stack.
E eu vou colar aqui a stack do Sidekick.
Eu vou usar o nome do serviço como o nome do stack.
Sempre isso daqui para ajudar vocês aí a manter a organização.
Vou vir aqui, ó.
E eu vou executar ele.
Como ele usa a mesma imagem, não vai fazer nenhum download extra.
E como eu já rodei aquele comando de preparem no admin,
eu não preciso rodar ele no Sidekick.
Então, vocês vão ver agora que eu já tenho aqui o Chatwooch Admin rodando
e eu tenho o Chatwooch Sidekick também rodando.
Você pode vir aqui também e olhar os logs dele, tá, pessoal?
Então, bem simples e bem fácil que vocês rodarem ele no stack dele no Swarm.
