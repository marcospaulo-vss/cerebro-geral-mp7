---
tipo: transcricao-aula
curso: Formação - Promova Web
especialista: Luiz Eduardo Oliveira Fonseca (Promovaweb)
modulo: "02. Setup das Aplicações"
submodulo: "8. Dify"
tag: "#F128"
message_id: 130
tamanho_mb: 86.19
atualizado: 2026-10-19
---

# #F128 102. Deploy do Dify no Swarm

- **Curso:** [[cursos/formacao-promova-web/CURSO|Formação - Promova Web (Luiz Eduardo Fonseca)]]
- **Módulo:** `02. Setup das Aplicações` | **Submódulo:** `8. Dify`
- **Tamanho do Arquivo Original:** `86.19 MB`
- **Cérebro de Referência:** [[cerebros_referencias/Luiz_Eduardo_Promovaweb/PERFIL_E_FRAMEWORKS|Dossiê Promovaweb]]
- **Voltar ao Índice:** [[cursos/formacao-promova-web/00_INDICE_FORMACAO_PROMOVA_WEB|Índice de Aulas]]

---

## ⏱️ Transcrição Detalhada com Carimbos de Tempo

[00:00 - 00:26] Pessoal, então eu vou rodar aqui para vocês o stack do DeFi, até então a gente seguiu a ordem, né, então eu tenho que ter um PostGree, um Redis, já criei o PG Vector, já criei o Sandbox, o próximo é o Web, eu recomendo muito que você rode primeiro o Web, depois o API, depois o Worker, tá gente, vamos seguir essa regra para poder fazer a aplicação subir corretamente.
[00:26 - 00:53] Então vamos vir aqui, ó, eu vou literalmente copiar o meu stack, porque eu já configurei tudo nele, né, então eu vou copiar aqui o meu stack, eu vou abrir o meu Portainer, stacks, adicionar stack, e eu vou colar aqui o meu stack do Web, então eu vou usar o mesmo nome do serviço aqui no nome do meu stack, e eu vou dar um deploy aqui, então vai acontecer aquela magia do Docker, né, ele vai baixar a imagem, ele vai iniciar o serviço,
[00:53 - 01:08] se você vem aqui, por exemplo, já vai aparecer para você como prepare, enquanto ele está baixando a imagem, terminou de baixar a imagem, e o DeFi não é um sistema tão grande assim, ó, já está como o running lá, por exemplo, ó, ele vai começar a vir aqui e rodar, vamos dar uma olhadinha no log dele?
[01:09 - 01:26] Então assim que ele dá como running, pode ver, pessoal, que ele é bem verboso também aqui, né, por mais que eu coloquei lá o warning no level log, ele vai escrever bastantinho até para vocês aqui, então olha só, começou no PM2, isso aqui pessoal, uma informação, quando eu entrei nesse universo, quando eu montei a promo web,
[01:26 - 01:42] a comunidade na época, era praticamente não existia Docker, não se falava de Docker, foi o patinho fake que chegou ali e falou de Docker com a galera, né, naquela época, e foi assim por um bom tempo, né, encontrei muita resistência no universo do chat root, no universo do typebot,
[01:43 - 01:54] quem já estava mexendo ali com o curso, né, de NHN, já tinha script que instalava, era tudo no PM2 também, dificilmente, ou era o Docker sem suarme, foi um bom momento, consegui introduzir,
[01:54 - 02:05] eu sou muito grato também por ter participado disso, né, porque realmente ali era uma moção azul, pra mim ninguém conhecia esse trem aí, e eu sempre falava, gente, não tem diferenciação do Docker para o PM2,
[02:05 - 02:17] eles rodam junto, aí o DeFi colocou, ó, então eu tenho o PM2 dentro do Docker, para rodar o DeFi, olha que coisa, então aqui pessoal, ele vem, ó, ele começa a iniciar,
[02:17 - 02:27] ele me dá algumas informações aqui, ó, DeFi web, launching, tudo certinho, ele mostrou que rodou duas instânciazinhas, então ele roda dois workzinhos aqui dentro,
[02:27 - 02:35] por isso eu não preciso replicar lá o meu web, tá, ele já, vamos dizer assim, ele já é replicado aqui dentro, tá, então, funcionou, pessoal,
[02:35 - 02:45] se ele não funcionar, ele não fica running, ele vai ficar caindo, tá bom, então, funcionou, próximo passo agora, é eu vim aqui e fazer o deploy da API,
[02:45 - 03:02] então vamos vir aqui, vamos copiar esse daqui, stacks, adicionar stack, vamos vir aqui, DeFi API, eu vim aqui, colei o nomezinho dele, fazer com bastante, calma, tá, gente,
[03:02 - 03:12] para não errar aqui, tá, então ele vai baixar ali a imagenzinha, ele vai ficar como preparing, até que ele vai lá e vai rodar,
[03:12 - 03:20] então lembrando que ele está rodando aqui a versão 0.6.15 e aqui também a 0.6.15, mas mudou a imagem, né,
[03:20 - 03:25] então eu tenho uma imagem aqui, eu tenho outra imagem aqui agora, ó, então ele vai baixar essa imagem aqui,
[03:28 - 03:36] esse talvez demora um pouquinho mais do que o outro, lembrando, né, pessoal, que são realmente imagens diferentes, né,
[03:36 - 03:41] então pode ser até que o tamanho seja diferente na hora de baixar ali.
[03:41 - 03:47] O Docker, pessoal, ele também faz um rate limit, então às vezes o portainer fica tentando baixar a imagem,
[03:48 - 03:54] e aí até que ele consiga efetivamente baixar a imagem, pode demorar um pouquinho, tá, mas já baixou, ó, deve ser tamanho mesmo aqui, ó.
[03:54 - 04:01] Então agora eu tenho o meu web, eu tenho o meu sandbox e agora eu tenho o API, vamos abrir aqui o API e vamos olhar o log dele.
[04:03 - 04:11] Mesma coisa, pessoal, vamos vir aqui, ó, vamos pôr 100 aqui, ó, vamos pôr 100 no log, vamos pôr 1000 linhas aqui e vamos tirar o auto-refresh
[04:11 - 04:19] para poder ter dignidade aqui, para poder ler o log, porque senão ele vai ficar toda hora modificando e a gente fica correndo atrás do log aqui, ó.
[04:20 - 04:24] Pessoal, pode ver que assim que eu iniciei o API, ele começou a fazer a migration do banco.
[04:24 - 04:28] Então o web não roda a migration, quem roda a migration é o API, tá?
[04:28 - 04:33] Olha lá, prepare database migration, start database migration e ele vem rodando a migration, ó.
[04:33 - 04:39] Ele vai criando as tabelas do banco, vai modificando o banco, olha quanto a migration tem aqui, pessoal, bastante migration mesmo.
[04:40 - 04:43] Até que ele me informa, ó, database migration sucessful.
[04:43 - 04:49] Rodou. Significa, então, que tá tudo lindo, tudo funcionando aqui no meu API também.
[04:50 - 04:52] E por fim, pessoal, vamos rodar o stack do worker.
[04:52 - 04:55] Eu preciso do worker para fazer o processamento segundo plano.
[04:55 - 04:57] Então eu vou copiar o stack do worker.
[04:58 - 05:00] Eu vou vir aqui, adicionar stack.
[05:00 - 05:01] Chatinho, tá, gente?
[05:01 - 05:05] Tem que ser bem metódico, porque é assim que funciona trabalhar com TI.
[05:06 - 05:11] Não é um tipo de coisa que você fica feliz em contar para os outros o que você faz, né?
[05:11 - 05:13] É um negócio bem chato, na verdade.
[05:13 - 05:14] Ô, profissãozinho, viu?
[05:15 - 05:16] Vou vir aqui, vou dar um deploy.
[05:17 - 05:19] E a imagem já tem ali, né?
[05:19 - 05:21] Então ele vai rodar isso aqui mais rápido.
[05:21 - 05:22] Cadê o worker?
[05:23 - 05:24] Já tá como running o meu worker.
[05:25 - 05:27] Vamos vir aqui e vamos abrir o log dele.
[05:27 - 05:30] Pessoal, sempre que eu rodar um sistema, vem aqui e roda o log.
[05:30 - 05:33] Pode ver que ele já até marcou aqui, ó, running migrations, né?
[05:33 - 05:39] Então ele tentou rodar a migration, já rodou pela API, então ele não precisa rodar agora de novo pelo worker, tá?
[05:40 - 05:41] E tá tudo pronto lá.
[05:42 - 05:45] Database, migration sucesso, tudo, tudo, tudo pontinho.
[05:45 - 05:50] Tá rodando aqui o meu DeFi completo agora.
[05:50 - 05:58] Então eu tô com o worker, tô com o web, tô com o API e tô com o sandbox, tô com o pg-vector, o minio, o reds e o post-gree.
[05:59 - 06:02] O bichinho tá completo aqui, prontinho e funcionando.

---

## 📄 Transcrição Integral Contínua

Pessoal, então eu vou rodar aqui para vocês o stack do DeFi, até então a gente seguiu a ordem, né, então eu tenho que ter um PostGree, um Redis, já criei o PG Vector, já criei o Sandbox, o próximo é o Web, eu recomendo muito que você rode primeiro o Web, depois o API, depois o Worker, tá gente, vamos seguir essa regra para poder fazer a aplicação subir corretamente.
Então vamos vir aqui, ó, eu vou literalmente copiar o meu stack, porque eu já configurei tudo nele, né, então eu vou copiar aqui o meu stack, eu vou abrir o meu Portainer, stacks, adicionar stack, e eu vou colar aqui o meu stack do Web, então eu vou usar o mesmo nome do serviço aqui no nome do meu stack, e eu vou dar um deploy aqui, então vai acontecer aquela magia do Docker, né, ele vai baixar a imagem, ele vai iniciar o serviço,
se você vem aqui, por exemplo, já vai aparecer para você como prepare, enquanto ele está baixando a imagem, terminou de baixar a imagem, e o DeFi não é um sistema tão grande assim, ó, já está como o running lá, por exemplo, ó, ele vai começar a vir aqui e rodar, vamos dar uma olhadinha no log dele?
Então assim que ele dá como running, pode ver, pessoal, que ele é bem verboso também aqui, né, por mais que eu coloquei lá o warning no level log, ele vai escrever bastantinho até para vocês aqui, então olha só, começou no PM2, isso aqui pessoal, uma informação, quando eu entrei nesse universo, quando eu montei a promo web,
a comunidade na época, era praticamente não existia Docker, não se falava de Docker, foi o patinho fake que chegou ali e falou de Docker com a galera, né, naquela época, e foi assim por um bom tempo, né, encontrei muita resistência no universo do chat root, no universo do typebot,
quem já estava mexendo ali com o curso, né, de NHN, já tinha script que instalava, era tudo no PM2 também, dificilmente, ou era o Docker sem suarme, foi um bom momento, consegui introduzir,
eu sou muito grato também por ter participado disso, né, porque realmente ali era uma moção azul, pra mim ninguém conhecia esse trem aí, e eu sempre falava, gente, não tem diferenciação do Docker para o PM2,
eles rodam junto, aí o DeFi colocou, ó, então eu tenho o PM2 dentro do Docker, para rodar o DeFi, olha que coisa, então aqui pessoal, ele vem, ó, ele começa a iniciar,
ele me dá algumas informações aqui, ó, DeFi web, launching, tudo certinho, ele mostrou que rodou duas instânciazinhas, então ele roda dois workzinhos aqui dentro,
por isso eu não preciso replicar lá o meu web, tá, ele já, vamos dizer assim, ele já é replicado aqui dentro, tá, então, funcionou, pessoal,
se ele não funcionar, ele não fica running, ele vai ficar caindo, tá bom, então, funcionou, próximo passo agora, é eu vim aqui e fazer o deploy da API,
então vamos vir aqui, vamos copiar esse daqui, stacks, adicionar stack, vamos vir aqui, DeFi API, eu vim aqui, colei o nomezinho dele, fazer com bastante, calma, tá, gente,
para não errar aqui, tá, então ele vai baixar ali a imagenzinha, ele vai ficar como preparing, até que ele vai lá e vai rodar,
então lembrando que ele está rodando aqui a versão 0.6.15 e aqui também a 0.6.15, mas mudou a imagem, né,
então eu tenho uma imagem aqui, eu tenho outra imagem aqui agora, ó, então ele vai baixar essa imagem aqui,
esse talvez demora um pouquinho mais do que o outro, lembrando, né, pessoal, que são realmente imagens diferentes, né,
então pode ser até que o tamanho seja diferente na hora de baixar ali.
O Docker, pessoal, ele também faz um rate limit, então às vezes o portainer fica tentando baixar a imagem,
e aí até que ele consiga efetivamente baixar a imagem, pode demorar um pouquinho, tá, mas já baixou, ó, deve ser tamanho mesmo aqui, ó.
Então agora eu tenho o meu web, eu tenho o meu sandbox e agora eu tenho o API, vamos abrir aqui o API e vamos olhar o log dele.
Mesma coisa, pessoal, vamos vir aqui, ó, vamos pôr 100 aqui, ó, vamos pôr 100 no log, vamos pôr 1000 linhas aqui e vamos tirar o auto-refresh
para poder ter dignidade aqui, para poder ler o log, porque senão ele vai ficar toda hora modificando e a gente fica correndo atrás do log aqui, ó.
Pessoal, pode ver que assim que eu iniciei o API, ele começou a fazer a migration do banco.
Então o web não roda a migration, quem roda a migration é o API, tá?
Olha lá, prepare database migration, start database migration e ele vem rodando a migration, ó.
Ele vai criando as tabelas do banco, vai modificando o banco, olha quanto a migration tem aqui, pessoal, bastante migration mesmo.
Até que ele me informa, ó, database migration sucessful.
Rodou. Significa, então, que tá tudo lindo, tudo funcionando aqui no meu API também.
E por fim, pessoal, vamos rodar o stack do worker.
Eu preciso do worker para fazer o processamento segundo plano.
Então eu vou copiar o stack do worker.
Eu vou vir aqui, adicionar stack.
Chatinho, tá, gente?
Tem que ser bem metódico, porque é assim que funciona trabalhar com TI.
Não é um tipo de coisa que você fica feliz em contar para os outros o que você faz, né?
É um negócio bem chato, na verdade.
Ô, profissãozinho, viu?
Vou vir aqui, vou dar um deploy.
E a imagem já tem ali, né?
Então ele vai rodar isso aqui mais rápido.
Cadê o worker?
Já tá como running o meu worker.
Vamos vir aqui e vamos abrir o log dele.
Pessoal, sempre que eu rodar um sistema, vem aqui e roda o log.
Pode ver que ele já até marcou aqui, ó, running migrations, né?
Então ele tentou rodar a migration, já rodou pela API, então ele não precisa rodar agora de novo pelo worker, tá?
E tá tudo pronto lá.
Database, migration sucesso, tudo, tudo, tudo pontinho.
Tá rodando aqui o meu DeFi completo agora.
Então eu tô com o worker, tô com o web, tô com o API e tô com o sandbox, tô com o pg-vector, o minio, o reds e o post-gree.
O bichinho tá completo aqui, prontinho e funcionando.
