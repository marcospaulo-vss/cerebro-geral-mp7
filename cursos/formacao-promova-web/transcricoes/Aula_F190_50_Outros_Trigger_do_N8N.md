---
tipo: transcricao-aula
curso: Formação - Promova Web
especialista: Luiz Eduardo Oliveira Fonseca (Promovaweb)
modulo: "03. Integração N8N"
submodulo: "5 Triggers e Webhook no N8N (Módulo Básico)"
tag: "#F190"
message_id: 192
tamanho_mb: 32.36
atualizado: 2026-10-19
---

# #F190 50. Outros Trigger do N8N

- **Curso:** [[cursos/formacao-promova-web/CURSO|Formação - Promova Web (Luiz Eduardo Fonseca)]]
- **Módulo:** `03. Integração N8N` | **Submódulo:** `5 Triggers e Webhook no N8N (Módulo Básico)`
- **Tamanho do Arquivo Original:** `32.36 MB`
- **Cérebro de Referência:** [[cerebros_referencias/Luiz_Eduardo_Promovaweb/PERFIL_E_FRAMEWORKS|Dossiê Promovaweb]]
- **Voltar ao Índice:** [[cursos/formacao-promova-web/00_INDICE_FORMACAO_PROMOVA_WEB|Índice de Aulas]]

---

## ⏱️ Transcrição Detalhada com Carimbos de Tempo

[00:00 - 00:29] E também pessoal, aqui na N8N, quando você clica aqui, você vai ter esse Other Ways, Outras Maneiras, e aqui vai estar listada uma série de triggers, o N8N considera como secundários, eu não diria que são secundários, eu acho que isso aqui está escondido, isso aqui é muito valioso, mas é o seguinte, você vai ter lá o Webhook, que é uma maneira genérica,
[00:29 - 00:58] de receber informação, e com certeza é o mais utilizado, você vai ter ali o Schedule, que vai trabalhar de tempos em tempos, então também é bem utilizado, você vai ter aqueles de aplicativos, que já são implementações, e também quebram um galho enorme, economizam um tempão, vocês viram no mouse, ele mesmo vai lá e cria o Webhook lá no mouse para mim, ele mesmo apaga para mim, então eu não tenho que me preocupar com isso, e aqui pessoal, então, aqui está escondidinho aqui nesse Other Ways, alguns triggers bem interessantes,
[00:59 - 01:10] esse primeiro aqui pessoal, é o famoso trigger do LangChain, o LangChain já está disponível no N8N, ele ainda não foi lançado oficialmente, ainda não teve um boom, então pode dizer que ele está aqui,
[01:11 - 01:26] não mais como beta, mas como um release candidate, ou até mesmo como um golden, um golden release, que é quando você já tem a versão pronta, só que você não fez o lançamento dele efetivamente ainda, tá?
[01:27 - 01:38] Esse do IMAP, que é bem legal, vocês podem conectar o N8N numa conta IMAP, ou seja, no seu e-mail, qualquer provedor vai ter um acesso IMAP aí, você vai definir aqui o intervalo,
[01:39 - 01:52] o N8N vai, tempo em tempo, buscando novas mensagens, mensagens que não estão lidas, você pode especificar uma caixa de entrada, você pode especificar ali alguns parâmetros de pesquisa, então assim que pingar um e-mail novo,
[01:52 - 02:02] assim que o pooling dele, ele vai ficar verificando aqui, esperando, daqui a pouquinho ele vai lá e reconecta, reconectou lá, opa, tem um e-mail novo, ele traz esse conteúdo do e-mail para você,
[02:03 - 02:08] então também é muito legal, porque a gente quer montar algum tipo de caixa de e-mail monitorada, também é bem interessante.
[02:08 - 02:17] O Error Trigger, a gente vai ter um curso aqui no nosso curso, um módulo do nosso curso, só sobre tratamento de erros, então é assim, quando acontecer um erro num workflow,
[02:17 - 02:26] workflow, você pode configurar um outro workflow para receber esse erro, e o trigger desse outro workflow é esse node aqui, então gera um erro no workflow A,
[02:27 - 02:36] o workflow A vai enviar o erro para o workflow B, e esse workflow B vai estar através desse node aqui, então a gente vai ver tudo isso aí no curso também, tá?
[02:37 - 02:42] Aqui pessoal, vocês podem monitorar uma pasta ou um arquivo, tá?
[02:42 - 02:51] Então é muito comum, né, eu já implementei uma única vez daqui, que é um cara que ele subia um arquivo CSV por FTP,
[02:51 - 02:57] então ele precisava importar isso aí no banco, então ele fazia o upload no arquivo, ele sobrescrevia todo dia esse arquivo,
[02:57 - 03:04] era um sistema que ele tinha que escrevia esse CSV, e assim que o arquivo é escrito, termina de ser escrito pelo Linux, né,
[03:04 - 03:11] o NATN vai lá e fala assim, opa, esse arquivo foi modificado, e aí ele vai lá e importa no workflow aqui e continua rodando,
[03:12 - 03:15] então você pode monitorar algum arquivo local do seu servidor.
[03:15 - 03:20] Aqui pessoal, são ações do próprio NATN, então por exemplo, vou pegar para vocês verem aqui,
[03:20 - 03:26] quando uma instância inicia, então assim que, olha lá, when a instância start, né,
[03:26 - 03:33] quando um NATN é iniciado, quando um NATN é reiniciado, esse cara aqui ele roda.
[03:34 - 03:37] Então é legal para você verificar se travou o seu NATN e ele voltou, né.
[03:38 - 03:42] Aqui é a questão do formulário que eu falei para vocês, né, que ainda está um recurso muito novo ainda,
[03:42 - 03:45] mas que vai ser bem legal, então assim que a pessoa preencher um formulário,
[03:46 - 03:49] esse cara aqui vai receber esses dados, né.
[03:49 - 03:54] O SSE, pessoal, está sendo um pouquinho defasado no NATN, ao longo do tempo ele vai ser removido,
[03:54 - 03:58] são ações que acontecem no servidor com o NATN, tá.
[03:59 - 04:04] Então é um item que vai, com o passar do tempo, vai ser removido do NATN.
[04:05 - 04:07] E esse workflow aqui, que é quando a gente modulariza ele,
[04:07 - 04:12] eu posso, em vez de ter um workflow gigantão, eu posso ter dois, três, quatro workflows menores,
[04:13 - 04:15] mas eles passam informação um para o outro.
[04:16 - 04:18] A gente vai ver também isso aqui no curso de modularização.
[04:19 - 04:22] Então além desses caras aqui, que são os top populares,
[04:22 - 04:25] ainda tem esses caras aqui, ó, que ficam no cantinho ali,
[04:25 - 04:30] mas que eu sei que para algum de vocês aqui ele vai ter algum tipo de aplicabilidade,
[04:30 - 04:35] vocês vão em algum momento, algum dia, utilizar alguns desses nodes aqui, tá.
[04:35 - 04:37] Então vale muito a pena a gente observar.
[04:37 - 04:41] Esse chat trigger aqui, pessoal, assim que ele for efetivamente lançado no NATN,
[04:41 - 04:44] ele vai ser movido para essa lista principal aqui, né,
[04:44 - 04:48] porque ele vai ser um item, com certeza, um carro-chefe aí do NATN,
[04:48 - 04:51] você ter um LinkedIn, mas ele está escondidinho aqui por enquanto,
[04:51 - 04:55] porque eles não fizeram ainda esse boom, esse lançamento do recurso, tá.
[04:55 - 04:58] Tá.

---

## 📄 Transcrição Integral Contínua

E também pessoal, aqui na N8N, quando você clica aqui, você vai ter esse Other Ways, Outras Maneiras, e aqui vai estar listada uma série de triggers, o N8N considera como secundários, eu não diria que são secundários, eu acho que isso aqui está escondido, isso aqui é muito valioso, mas é o seguinte, você vai ter lá o Webhook, que é uma maneira genérica,
de receber informação, e com certeza é o mais utilizado, você vai ter ali o Schedule, que vai trabalhar de tempos em tempos, então também é bem utilizado, você vai ter aqueles de aplicativos, que já são implementações, e também quebram um galho enorme, economizam um tempão, vocês viram no mouse, ele mesmo vai lá e cria o Webhook lá no mouse para mim, ele mesmo apaga para mim, então eu não tenho que me preocupar com isso, e aqui pessoal, então, aqui está escondidinho aqui nesse Other Ways, alguns triggers bem interessantes,
esse primeiro aqui pessoal, é o famoso trigger do LangChain, o LangChain já está disponível no N8N, ele ainda não foi lançado oficialmente, ainda não teve um boom, então pode dizer que ele está aqui,
não mais como beta, mas como um release candidate, ou até mesmo como um golden, um golden release, que é quando você já tem a versão pronta, só que você não fez o lançamento dele efetivamente ainda, tá?
Esse do IMAP, que é bem legal, vocês podem conectar o N8N numa conta IMAP, ou seja, no seu e-mail, qualquer provedor vai ter um acesso IMAP aí, você vai definir aqui o intervalo,
o N8N vai, tempo em tempo, buscando novas mensagens, mensagens que não estão lidas, você pode especificar uma caixa de entrada, você pode especificar ali alguns parâmetros de pesquisa, então assim que pingar um e-mail novo,
assim que o pooling dele, ele vai ficar verificando aqui, esperando, daqui a pouquinho ele vai lá e reconecta, reconectou lá, opa, tem um e-mail novo, ele traz esse conteúdo do e-mail para você,
então também é muito legal, porque a gente quer montar algum tipo de caixa de e-mail monitorada, também é bem interessante.
O Error Trigger, a gente vai ter um curso aqui no nosso curso, um módulo do nosso curso, só sobre tratamento de erros, então é assim, quando acontecer um erro num workflow,
workflow, você pode configurar um outro workflow para receber esse erro, e o trigger desse outro workflow é esse node aqui, então gera um erro no workflow A,
o workflow A vai enviar o erro para o workflow B, e esse workflow B vai estar através desse node aqui, então a gente vai ver tudo isso aí no curso também, tá?
Aqui pessoal, vocês podem monitorar uma pasta ou um arquivo, tá?
Então é muito comum, né, eu já implementei uma única vez daqui, que é um cara que ele subia um arquivo CSV por FTP,
então ele precisava importar isso aí no banco, então ele fazia o upload no arquivo, ele sobrescrevia todo dia esse arquivo,
era um sistema que ele tinha que escrevia esse CSV, e assim que o arquivo é escrito, termina de ser escrito pelo Linux, né,
o NATN vai lá e fala assim, opa, esse arquivo foi modificado, e aí ele vai lá e importa no workflow aqui e continua rodando,
então você pode monitorar algum arquivo local do seu servidor.
Aqui pessoal, são ações do próprio NATN, então por exemplo, vou pegar para vocês verem aqui,
quando uma instância inicia, então assim que, olha lá, when a instância start, né,
quando um NATN é iniciado, quando um NATN é reiniciado, esse cara aqui ele roda.
Então é legal para você verificar se travou o seu NATN e ele voltou, né.
Aqui é a questão do formulário que eu falei para vocês, né, que ainda está um recurso muito novo ainda,
mas que vai ser bem legal, então assim que a pessoa preencher um formulário,
esse cara aqui vai receber esses dados, né.
O SSE, pessoal, está sendo um pouquinho defasado no NATN, ao longo do tempo ele vai ser removido,
são ações que acontecem no servidor com o NATN, tá.
Então é um item que vai, com o passar do tempo, vai ser removido do NATN.
E esse workflow aqui, que é quando a gente modulariza ele,
eu posso, em vez de ter um workflow gigantão, eu posso ter dois, três, quatro workflows menores,
mas eles passam informação um para o outro.
A gente vai ver também isso aqui no curso de modularização.
Então além desses caras aqui, que são os top populares,
ainda tem esses caras aqui, ó, que ficam no cantinho ali,
mas que eu sei que para algum de vocês aqui ele vai ter algum tipo de aplicabilidade,
vocês vão em algum momento, algum dia, utilizar alguns desses nodes aqui, tá.
Então vale muito a pena a gente observar.
Esse chat trigger aqui, pessoal, assim que ele for efetivamente lançado no NATN,
ele vai ser movido para essa lista principal aqui, né,
porque ele vai ser um item, com certeza, um carro-chefe aí do NATN,
você ter um LinkedIn, mas ele está escondidinho aqui por enquanto,
porque eles não fizeram ainda esse boom, esse lançamento do recurso, tá.
Tá.
