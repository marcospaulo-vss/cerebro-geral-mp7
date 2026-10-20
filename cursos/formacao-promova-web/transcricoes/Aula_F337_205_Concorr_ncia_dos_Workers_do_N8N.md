---
tipo: transcricao-aula
curso: Formação - Promova Web
especialista: Luiz Eduardo Oliveira Fonseca (Promovaweb)
modulo: "03. Integração N8N"
submodulo: "15 Configurações de Escalabilidade do N8N (Devops)"
tag: "#F337"
message_id: 339
tamanho_mb: 62.91
atualizado: 2026-10-19
---

# #F337 205. Concorrência dos Workers do N8N

- **Curso:** [[cursos/formacao-promova-web/CURSO|Formação - Promova Web (Luiz Eduardo Fonseca)]]
- **Módulo:** `03. Integração N8N` | **Submódulo:** `15 Configurações de Escalabilidade do N8N (Devops)`
- **Tamanho do Arquivo Original:** `62.91 MB`
- **Cérebro de Referência:** [[cerebros_referencias/Luiz_Eduardo_Promovaweb/PERFIL_E_FRAMEWORKS|Dossiê Promovaweb]]
- **Voltar ao Índice:** [[cursos/formacao-promova-web/00_INDICE_FORMACAO_PROMOVA_WEB|Índice de Aulas]]

---

## ⏱️ Transcrição Detalhada com Carimbos de Tempo

[00:00 - 00:12] Pessoal, além de escalar os Webhooks, vocês vão poder também escalar os Worker.
[00:13 - 00:16] É bem diferente a maneira como a gente escala um em outro.
[00:16 - 00:24] O Webhook é mais complicado, porque eu vou ter que trabalhar com URLs específicas, eu vou ter que ficar criando rotas, tudo isso.
[00:25 - 00:29] E eu posso criar serviços diferentes, como a gente viu ali.
[00:29 - 00:35] O Worker não, o Worker é bem mais simples de escalar, a ideia dele é bem mais simples.
[00:35 - 00:40] Então eu vou abrir para vocês verem aqui o meu stack do Worker, também vou deixar disponível para vocês.
[00:41 - 00:44] É o mesmo stack da aula de instalação do N8N.
[00:44 - 00:49] E aqui no Worker, pessoal, vocês vão trabalhar com dois itens importantes aqui.
[00:49 - 00:54] A gente vai ter no Command esse cara aqui, que é o Concurrence.
[00:54 - 00:59] O padrão do N8N é trabalhar com 10, e aqui embaixo,
[00:59 - 01:02] vocês vão poder também ter as suas réplicas.
[01:02 - 01:05] Olhando aqui naquele esquema que eu passei para vocês,
[01:05 - 01:08] esse esquema aqui do N8N,
[01:09 - 01:13] geralmente, pessoal, na parte de cima, na parte de Webhook,
[01:13 - 01:19] vai estar uma quantidade X de informação chegando.
[01:19 - 01:25] essa informação chega, ela está sendo salva no banco, o N8N dá toda uma prioridade para isso.
[01:25 - 01:30] Ela é colocada na fila do Redis, para que posteriormente você possa vir aqui e colocar.
[01:31 - 01:38] Só que pode ver, pessoal, que assim, a medida que eu uso para o Webhook é quantidade de requisições por segundo,
[01:38 - 01:39] que ele aguenta.
[01:39 - 01:45] Porque como ele faz só uma operaçãozinha, então geralmente ele não demora mais do que um segundo mesmo.
[01:45 - 01:50] Então, o Webhook, o tempo dele vai ser assim, recebeu requisição, salvou no post gris,
[01:51 - 01:52] colocou no Redis, morreu.
[01:52 - 01:53] Parou.
[01:53 - 01:56] Então, um segundo, dois segundinhos, no máximo ali,
[01:56 - 02:00] é o tempo que o Webhook trabalha, por requisição.
[02:01 - 02:01] O Worker não.
[02:02 - 02:04] O Worker depende muito do seu Workflow.
[02:04 - 02:07] Se você coloca lá um timer, por exemplo, um node wait,
[02:07 - 02:11] ou se o seu Webhook, ou se o seu Workflow, ele fica chamando a API,
[02:11 - 02:13] e tem a API que demora para responder,
[02:13 - 02:16] ou você faz um loop lá no splitting batch,
[02:16 - 02:18] que vai ficar rodando aquilo ali por um bom tempo,
[02:18 - 02:21] até terminar todas as iterações que tem que fazer.
[02:21 - 02:22] A gente vai ver tudo isso no curso, né?
[02:22 - 02:25] Vou explicar também mais para vocês sobre isso no curso.
[02:25 - 02:28] Mas o tempo aqui, que demora um ou dois segundinhos,
[02:28 - 02:29] com certeza não é aqui.
[02:30 - 02:33] Aqui no Worker, pessoal, vocês vão trabalhar com concorrência.
[02:34 - 02:35] E a concorrência é o seguinte.
[02:36 - 02:37] Aqui ele vai alimentar itens na fila.
[02:38 - 02:41] Vai chegar o momento que você vai ter lá mil itens na fila do seu Redis.
[02:42 - 02:46] E como o Workflow vai ter vários nodes,
[02:47 - 02:49] então o seu Worker vai buscar um,
[02:49 - 02:51] ele vai processar aquele cara.
[02:52 - 02:53] O que você vai definir aqui,
[02:54 - 02:57] nesse parâmetro que vocês viram aqui do stack dele,
[02:57 - 03:02] é quanto que ele vai processar ao mesmo tempo, em paralelo.
[03:03 - 03:06] Então imagina, pessoal, que eu tenho uma fila de mil itens,
[03:07 - 03:08] e você vai formar assim,
[03:08 - 03:11] só pode passar de 10 em 10.
[03:12 - 03:13] Então ele vai pegar um, vai processar,
[03:15 - 03:17] só que ele vai pegar 10 ao mesmo tempo e vai processar.
[03:17 - 03:19] Assim que terminar o primeiro,
[03:20 - 03:22] ele, em teoria, vai ter 9 processando, certo?
[03:22 - 03:23] Ele vai lá e pega mais um.
[03:23 - 03:26] Então ele vai sempre ter 10 em processamento.
[03:26 - 03:29] Ele nunca vai ter 11 rodando, tá?
[03:29 - 03:31] Isso aqui, pessoal, é assim.
[03:31 - 03:36] O NHN não deixa a gente escalar ele especificamente por Workflow.
[03:36 - 03:37] É por item da fila.
[03:37 - 03:38] Então vamos supor que fosse,
[03:38 - 03:40] Luiz, eu tenho aqui, cara,
[03:40 - 03:43] 3 Workflows que não são grandes,
[03:44 - 03:47] mas a quantidade de execução dele ao longo do dia é muito alta.
[03:47 - 03:50] São 20, 30, 40 mil execuções por dia.
[03:50 - 03:54] Então, pessoal, imagina você ter 40 mil execuções para fazer
[03:54 - 03:56] e você rodar de 10 em 10.
[03:57 - 03:59] O tempo que vai demorar para rodar aquilo.
[03:59 - 04:01] Então é nessa hora que você vai vir aqui, por exemplo,
[04:02 - 04:03] e vai pôr lá 50, por exemplo.
[04:04 - 04:05] Então você vai vir aqui e vai falar assim,
[04:05 - 04:08] ah, Luiz, então eu tenho aqui mil execuções para fazer,
[04:08 - 04:09] por fazer,
[04:10 - 04:11] e eu vou rodar de 50 em 50.
[04:11 - 04:13] Então ele vai pegar 50,
[04:13 - 04:16] ele vai rodar cada uma delas individualmente,
[04:16 - 04:18] assim que acabar alguma,
[04:18 - 04:23] ele já pega outra sempre trabalhando com no máximo 50 ao mesmo tempo.
[04:24 - 04:26] E aqui, pessoal, é importante que vocês tenham noção
[04:26 - 04:28] de que isso aqui vai usar memória,
[04:28 - 04:29] vai usar CPU.
[04:30 - 04:33] Então vocês vão ter que trabalhar ao mesmo tempo aí,
[04:34 - 04:35] aumentando a concorrência
[04:35 - 04:38] e também aumentando a quantidade de recursos
[04:38 - 04:40] que vocês dão para os seus Workflows.
[04:41 - 04:45] Por isso que eu gosto de deixar aqui 10 e 1 giga.
[04:45 - 04:48] Luiz, está demorando muito para rodar,
[04:48 - 04:49] mas é importante, pessoal,
[04:49 - 04:51] que vocês tenham uma noção assim,
[04:51 - 04:53] com 10 ao mesmo tempo e 1 giga,
[04:54 - 04:55] está bom ou está ruim para você?
[04:55 - 04:56] Luiz, está ruim.
[04:56 - 04:57] Está demorando muito, cara.
[04:57 - 04:58] Fica um tempão ali.
[04:58 - 04:59] Às vezes chega um webhook,
[04:59 - 05:01] até eu receber a notificação,
[05:01 - 05:02] demora um tempão.
[05:02 - 05:03] Por exemplo,
[05:03 - 05:04] um sistema de notificação que você tenha.
[05:05 - 05:06] Então, eu primeiro, pessoal,
[05:07 - 05:07] eu venho aqui,
[05:07 - 05:09] eu vou dobrando o valor.
[05:09 - 05:10] Então, eu estava com 10,
[05:10 - 05:11] eu vou pôr 20.
[05:12 - 05:13] E aí eu vou vir aqui e vou ver.
[05:14 - 05:18] Será que com 20 eu preciso aumentar CPU e memória?
[05:18 - 05:22] Vocês vão atualizar o seu stack no Portainer,
[05:23 - 05:24] mudando só a concorrência
[05:24 - 05:26] e vão olhar na estatística do container,
[05:27 - 05:27] lá no status dele.
[05:28 - 05:29] Está com quanto CPU,
[05:29 - 05:30] quanto de memória?
[05:30 - 05:30] Nossa, Luiz,
[05:30 - 05:31] de 10 para 20,
[05:31 - 05:33] bateu quase 100%.
[05:33 - 05:34] Aí sim eu venho aqui
[05:34 - 05:36] e coloco 2
[05:36 - 05:37] e, por exemplo,
[05:38 - 05:38] 2.048,
[05:39 - 05:40] 2 GB de memória.
[05:43 - 05:44] Então, aí, beleza.
[05:44 - 05:44] Então, aí,
[05:45 - 05:46] primeiro você aumenta aqui,
[05:47 - 05:47] vê como é que ficou,
[05:48 - 05:49] depois você aumenta aqui.
[05:49 - 05:50] Então, você sabe
[05:50 - 05:52] que com uma concorrência de 20,
[05:52 - 05:54] você vai precisar de duas CPUs
[05:54 - 05:56] e de 2 GB.
[05:57 - 05:58] Aí, pessoal,
[05:58 - 05:59] vocês vão ter um parâmetro
[05:59 - 06:00] para poder conhecer melhor
[06:00 - 06:01] esse NETN
[06:01 - 06:03] a algum outro cliente seu,
[06:03 - 06:03] pessoal,
[06:03 - 06:04] é outra história.
[06:04 - 06:05] Por isso que é importante
[06:05 - 06:06] vocês terem uma planilha,
[06:06 - 06:07] terem um Notion,
[06:07 - 06:08] um bloquinho de papel,
[06:09 - 06:10] algum lugar para poder anotar,
[06:10 - 06:10] falar,
[06:10 - 06:10] ó,
[06:10 - 06:11] esse meu cliente aqui
[06:11 - 06:13] com concorrência de 20,
[06:14 - 06:16] eu tive que dar duas CPUs
[06:16 - 06:17] e 2 GB.
[06:17 - 06:18] Luiz,
[06:18 - 06:19] o cliente vai dobrar
[06:19 - 06:20] a operação dele,
[06:20 - 06:20] cara,
[06:20 - 06:22] eu vou receber o dobro agora.
[06:22 - 06:23] Ele mandava lá
[06:23 - 06:25] 10 mil e-mails por dia,
[06:25 - 06:26] vai mandar 20 mil e-mails
[06:26 - 06:27] por dia agora.
[06:27 - 06:28] Então,
[06:28 - 06:30] você sabe que você vai
[06:30 - 06:30] dobrar aqui,
[06:30 - 06:31] ó,
[06:31 - 06:31] então vai para 40,
[06:32 - 06:34] então eu vou pôr 4 CPUs
[06:34 - 06:35] e 4 GB.
[06:36 - 06:37] É bem básico,
[06:37 - 06:37] pessoal,
[06:37 - 06:38] mas é assim que funciona.
[06:38 - 06:40] Se você já dá um recurso
[06:40 - 06:40] muito grande para ele
[06:40 - 06:41] de uma vez,
[06:41 - 06:43] você perde a referência
[06:43 - 06:44] da métrica
[06:44 - 06:44] de saber
[06:44 - 06:45] com que passo
[06:45 - 06:47] que vai crescer isso daí,
[06:47 - 06:48] com que passo
[06:48 - 06:49] que você vai ter que fazer
[06:49 - 06:50] o upgrade.
[06:51 - 06:52] É claro que se eu venho aqui,
[06:52 - 06:52] vamos pôr,
[06:52 - 06:53] uma máquina muito grande,
[06:53 - 06:54] eu venho aqui,
[06:54 - 06:55] ponho 100 de concorrência
[06:55 - 06:57] e mando aqui dar 4 CPUs
[06:57 - 06:58] para ele,
[06:58 - 06:58] beleza,
[06:58 - 06:59] ele vai aguentar tranquilo,
[07:00 - 07:01] vai rodar dando risada,
[07:01 - 07:01] né,
[07:02 - 07:03] mas eu perco esse fator,
[07:03 - 07:03] pessoal,
[07:03 - 07:05] eu perco o meu parâmetro,
[07:05 - 07:05] né,
[07:06 - 07:06] então é importante
[07:06 - 07:08] que você tenha esse controle,
[07:08 - 07:09] algum tipo de controle,
[07:09 - 07:11] algum tipo de observação,
[07:11 - 07:12] de métrica,
[07:12 - 07:12] para você falar assim,
[07:12 - 07:12] ó,
[07:13 - 07:14] então com 10,
[07:14 - 07:15] 1 giga deu,
[07:15 - 07:16] com 20,
[07:16 - 07:17] 2 gigas deu,
[07:17 - 07:18] com 40,
[07:18 - 07:19] 4 gigas deu,
[07:19 - 07:20] para você poder conhecer
[07:20 - 07:22] melhor esse NETN aqui,
[07:22 - 07:23] tá pessoal,
[07:23 - 07:24] então a concorrência
[07:24 - 07:25] vai ser assim,
[07:25 - 07:26] ele é bem mais simples
[07:26 - 07:27] de trabalhar do que o Webhook,
[07:27 - 07:28] você primeiro vai aumentar
[07:28 - 07:29] a concorrência,
[07:29 - 07:31] você vai puxar fatias maiores
[07:31 - 07:32] da fila,
[07:32 - 07:33] para poder processar
[07:33 - 07:34] ao mesmo tempo,
[07:35 - 07:36] lembrando que ele nunca
[07:36 - 07:36] vai ultrapassar
[07:36 - 07:37] essa quantidade,
[07:38 - 07:38] ele vai rodar
[07:38 - 07:39] com essa quantidade
[07:39 - 07:40] para menos,
[07:40 - 07:40] tá,
[07:40 - 07:40] então,
[07:41 - 07:41] tem 1 mil,
[07:41 - 07:42] acabou um,
[07:42 - 07:42] pega outro,
[07:43 - 07:43] acabou um,
[07:43 - 07:43] pega outro,
[07:44 - 07:45] se você usa Revit,
[07:45 - 07:46] pessoal,
[07:47 - 07:47] é importante entender
[07:47 - 07:49] que lá no Revit,
[07:49 - 07:50] a gente pode configurar
[07:50 - 07:51] um parâmetro lá
[07:51 - 07:52] de paralelismo,
[07:52 - 07:52] né,
[07:52 - 07:53] a gente vai ver bastante
[07:53 - 07:54] isso no curso
[07:54 - 07:55] avançado mais para frente,
[07:56 - 07:58] mas é importante também
[07:58 - 07:58] que você case
[07:58 - 08:00] aquele paralelismo lá
[08:00 - 08:02] com a concorrência aqui,
[08:02 - 08:02] tá bom,
[08:03 - 08:04] então é importante
[08:04 - 08:04] ter essa noção aí,
[08:05 - 08:06] e outro ponto pessoal,
[08:06 - 08:07] é que isso daqui
[08:07 - 08:08] equivale para
[08:08 - 08:09] 1,
[08:09 - 08:10] uma réplica,
[08:10 - 08:11] então,
[08:11 - 08:12] nesse meu caso,
[08:12 - 08:14] eu tenho 1 réplica
[08:14 - 08:15] que consegue pegar 20,
[08:16 - 08:17] essa minha 1 réplica
[08:17 - 08:18] tem 2,
[08:18 - 08:19] 2 CPUs
[08:19 - 08:21] e 2 GB de memória,
[08:22 - 08:23] se eu venho aqui,
[08:23 - 08:23] pessoal,
[08:23 - 08:25] e crio mais 1 réplica
[08:25 - 08:25] agora,
[08:26 - 08:26] quer dizer o que?
[08:27 - 08:27] quer dizer que agora
[08:27 - 08:27] eu vou ter
[08:27 - 08:29] 2 réplicas,
[08:29 - 08:30] cada uma delas,
[08:30 - 08:31] cada uma delas
[08:31 - 08:32] pode processar 20
[08:32 - 08:33] ao mesmo tempo
[08:33 - 08:35] e cada uma delas
[08:35 - 08:36] pode utilizar
[08:36 - 08:37] 2 CPUs
[08:37 - 08:38] e 2 GB de memória,
[08:38 - 08:39] então,
[08:39 - 08:40] eu estou dobrando
[08:40 - 08:41] o consumo
[08:41 - 08:42] do meu servidor,
[08:42 - 08:42] tá,
[08:43 - 08:43] então,
[08:43 - 08:45] para vocês,
[08:45 - 08:45] para vocês,
[08:45 - 08:45] para vocês,
[09:13 - 09:14] mais ali,
[09:15 - 09:16] 1% de CPU
[09:16 - 09:17] para ele ficar paradão,
[09:17 - 09:18] para ele ficar ido lá,
[09:18 - 09:19] para ele ficar quietinho ali,
[09:20 - 09:20] então,
[09:20 - 09:21] cada réplica sua
[09:21 - 09:22] já vai embora
[09:22 - 09:23] e vamos colocar
[09:23 - 09:24] 120,
[09:24 - 09:25] 150 metros de memória,
[09:25 - 09:27] só para ficar réplica mudando,
[09:27 - 09:27] então,
[09:27 - 09:28] tem que passar bem nisso,
[09:28 - 09:28] gente,
[09:28 - 09:29] então,
[09:29 - 09:30] é importante,
[09:30 - 09:31] vamos aumentar
[09:31 - 09:33] primeiro a concorrência,
[09:33 - 09:35] depois recurso,
[09:35 - 09:36] por último,
[09:36 - 09:37] réplica,
[09:37 - 09:37] tá,
[09:37 - 09:37] então,
[09:37 - 09:39] aqui no caso do Worker,
[09:39 - 09:40] esse é o meu conselho
[09:40 - 09:41] para vocês,
[09:41 - 09:41] tá,
[09:41 - 09:42] e é muito importante
[09:42 - 09:43] entender também,
[09:43 - 09:43] pessoal,
[09:43 - 09:45] que se o Worker para,
[09:45 - 09:47] os seus Workflows
[09:47 - 09:48] não são executados,
[09:48 - 09:50] mas os seus Workflows
[09:50 - 09:51] continuam funcionando,
[09:51 - 09:54] tá,

---

## 📄 Transcrição Integral Contínua

Pessoal, além de escalar os Webhooks, vocês vão poder também escalar os Worker.
É bem diferente a maneira como a gente escala um em outro.
O Webhook é mais complicado, porque eu vou ter que trabalhar com URLs específicas, eu vou ter que ficar criando rotas, tudo isso.
E eu posso criar serviços diferentes, como a gente viu ali.
O Worker não, o Worker é bem mais simples de escalar, a ideia dele é bem mais simples.
Então eu vou abrir para vocês verem aqui o meu stack do Worker, também vou deixar disponível para vocês.
É o mesmo stack da aula de instalação do N8N.
E aqui no Worker, pessoal, vocês vão trabalhar com dois itens importantes aqui.
A gente vai ter no Command esse cara aqui, que é o Concurrence.
O padrão do N8N é trabalhar com 10, e aqui embaixo,
vocês vão poder também ter as suas réplicas.
Olhando aqui naquele esquema que eu passei para vocês,
esse esquema aqui do N8N,
geralmente, pessoal, na parte de cima, na parte de Webhook,
vai estar uma quantidade X de informação chegando.
essa informação chega, ela está sendo salva no banco, o N8N dá toda uma prioridade para isso.
Ela é colocada na fila do Redis, para que posteriormente você possa vir aqui e colocar.
Só que pode ver, pessoal, que assim, a medida que eu uso para o Webhook é quantidade de requisições por segundo,
que ele aguenta.
Porque como ele faz só uma operaçãozinha, então geralmente ele não demora mais do que um segundo mesmo.
Então, o Webhook, o tempo dele vai ser assim, recebeu requisição, salvou no post gris,
colocou no Redis, morreu.
Parou.
Então, um segundo, dois segundinhos, no máximo ali,
é o tempo que o Webhook trabalha, por requisição.
O Worker não.
O Worker depende muito do seu Workflow.
Se você coloca lá um timer, por exemplo, um node wait,
ou se o seu Webhook, ou se o seu Workflow, ele fica chamando a API,
e tem a API que demora para responder,
ou você faz um loop lá no splitting batch,
que vai ficar rodando aquilo ali por um bom tempo,
até terminar todas as iterações que tem que fazer.
A gente vai ver tudo isso no curso, né?
Vou explicar também mais para vocês sobre isso no curso.
Mas o tempo aqui, que demora um ou dois segundinhos,
com certeza não é aqui.
Aqui no Worker, pessoal, vocês vão trabalhar com concorrência.
E a concorrência é o seguinte.
Aqui ele vai alimentar itens na fila.
Vai chegar o momento que você vai ter lá mil itens na fila do seu Redis.
E como o Workflow vai ter vários nodes,
então o seu Worker vai buscar um,
ele vai processar aquele cara.
O que você vai definir aqui,
nesse parâmetro que vocês viram aqui do stack dele,
é quanto que ele vai processar ao mesmo tempo, em paralelo.
Então imagina, pessoal, que eu tenho uma fila de mil itens,
e você vai formar assim,
só pode passar de 10 em 10.
Então ele vai pegar um, vai processar,
só que ele vai pegar 10 ao mesmo tempo e vai processar.
Assim que terminar o primeiro,
ele, em teoria, vai ter 9 processando, certo?
Ele vai lá e pega mais um.
Então ele vai sempre ter 10 em processamento.
Ele nunca vai ter 11 rodando, tá?
Isso aqui, pessoal, é assim.
O NHN não deixa a gente escalar ele especificamente por Workflow.
É por item da fila.
Então vamos supor que fosse,
Luiz, eu tenho aqui, cara,
3 Workflows que não são grandes,
mas a quantidade de execução dele ao longo do dia é muito alta.
São 20, 30, 40 mil execuções por dia.
Então, pessoal, imagina você ter 40 mil execuções para fazer
e você rodar de 10 em 10.
O tempo que vai demorar para rodar aquilo.
Então é nessa hora que você vai vir aqui, por exemplo,
e vai pôr lá 50, por exemplo.
Então você vai vir aqui e vai falar assim,
ah, Luiz, então eu tenho aqui mil execuções para fazer,
por fazer,
e eu vou rodar de 50 em 50.
Então ele vai pegar 50,
ele vai rodar cada uma delas individualmente,
assim que acabar alguma,
ele já pega outra sempre trabalhando com no máximo 50 ao mesmo tempo.
E aqui, pessoal, é importante que vocês tenham noção
de que isso aqui vai usar memória,
vai usar CPU.
Então vocês vão ter que trabalhar ao mesmo tempo aí,
aumentando a concorrência
e também aumentando a quantidade de recursos
que vocês dão para os seus Workflows.
Por isso que eu gosto de deixar aqui 10 e 1 giga.
Luiz, está demorando muito para rodar,
mas é importante, pessoal,
que vocês tenham uma noção assim,
com 10 ao mesmo tempo e 1 giga,
está bom ou está ruim para você?
Luiz, está ruim.
Está demorando muito, cara.
Fica um tempão ali.
Às vezes chega um webhook,
até eu receber a notificação,
demora um tempão.
Por exemplo,
um sistema de notificação que você tenha.
Então, eu primeiro, pessoal,
eu venho aqui,
eu vou dobrando o valor.
Então, eu estava com 10,
eu vou pôr 20.
E aí eu vou vir aqui e vou ver.
Será que com 20 eu preciso aumentar CPU e memória?
Vocês vão atualizar o seu stack no Portainer,
mudando só a concorrência
e vão olhar na estatística do container,
lá no status dele.
Está com quanto CPU,
quanto de memória?
Nossa, Luiz,
de 10 para 20,
bateu quase 100%.
Aí sim eu venho aqui
e coloco 2
e, por exemplo,
2.048,
2 GB de memória.
Então, aí, beleza.
Então, aí,
primeiro você aumenta aqui,
vê como é que ficou,
depois você aumenta aqui.
Então, você sabe
que com uma concorrência de 20,
você vai precisar de duas CPUs
e de 2 GB.
Aí, pessoal,
vocês vão ter um parâmetro
para poder conhecer melhor
esse NETN
a algum outro cliente seu,
pessoal,
é outra história.
Por isso que é importante
vocês terem uma planilha,
terem um Notion,
um bloquinho de papel,
algum lugar para poder anotar,
falar,
ó,
esse meu cliente aqui
com concorrência de 20,
eu tive que dar duas CPUs
e 2 GB.
Luiz,
o cliente vai dobrar
a operação dele,
cara,
eu vou receber o dobro agora.
Ele mandava lá
10 mil e-mails por dia,
vai mandar 20 mil e-mails
por dia agora.
Então,
você sabe que você vai
dobrar aqui,
ó,
então vai para 40,
então eu vou pôr 4 CPUs
e 4 GB.
É bem básico,
pessoal,
mas é assim que funciona.
Se você já dá um recurso
muito grande para ele
de uma vez,
você perde a referência
da métrica
de saber
com que passo
que vai crescer isso daí,
com que passo
que você vai ter que fazer
o upgrade.
É claro que se eu venho aqui,
vamos pôr,
uma máquina muito grande,
eu venho aqui,
ponho 100 de concorrência
e mando aqui dar 4 CPUs
para ele,
beleza,
ele vai aguentar tranquilo,
vai rodar dando risada,
né,
mas eu perco esse fator,
pessoal,
eu perco o meu parâmetro,
né,
então é importante
que você tenha esse controle,
algum tipo de controle,
algum tipo de observação,
de métrica,
para você falar assim,
ó,
então com 10,
1 giga deu,
com 20,
2 gigas deu,
com 40,
4 gigas deu,
para você poder conhecer
melhor esse NETN aqui,
tá pessoal,
então a concorrência
vai ser assim,
ele é bem mais simples
de trabalhar do que o Webhook,
você primeiro vai aumentar
a concorrência,
você vai puxar fatias maiores
da fila,
para poder processar
ao mesmo tempo,
lembrando que ele nunca
vai ultrapassar
essa quantidade,
ele vai rodar
com essa quantidade
para menos,
tá,
então,
tem 1 mil,
acabou um,
pega outro,
acabou um,
pega outro,
se você usa Revit,
pessoal,
é importante entender
que lá no Revit,
a gente pode configurar
um parâmetro lá
de paralelismo,
né,
a gente vai ver bastante
isso no curso
avançado mais para frente,
mas é importante também
que você case
aquele paralelismo lá
com a concorrência aqui,
tá bom,
então é importante
ter essa noção aí,
e outro ponto pessoal,
é que isso daqui
equivale para
1,
uma réplica,
então,
nesse meu caso,
eu tenho 1 réplica
que consegue pegar 20,
essa minha 1 réplica
tem 2,
2 CPUs
e 2 GB de memória,
se eu venho aqui,
pessoal,
e crio mais 1 réplica
agora,
quer dizer o que?
quer dizer que agora
eu vou ter
2 réplicas,
cada uma delas,
cada uma delas
pode processar 20
ao mesmo tempo
e cada uma delas
pode utilizar
2 CPUs
e 2 GB de memória,
então,
eu estou dobrando
o consumo
do meu servidor,
tá,
então,
para vocês,
para vocês,
para vocês,
mais ali,
1% de CPU
para ele ficar paradão,
para ele ficar ido lá,
para ele ficar quietinho ali,
então,
cada réplica sua
já vai embora
e vamos colocar
120,
150 metros de memória,
só para ficar réplica mudando,
então,
tem que passar bem nisso,
gente,
então,
é importante,
vamos aumentar
primeiro a concorrência,
depois recurso,
por último,
réplica,
tá,
então,
aqui no caso do Worker,
esse é o meu conselho
para vocês,
tá,
e é muito importante
entender também,
pessoal,
que se o Worker para,
os seus Workflows
não são executados,
mas os seus Workflows
continuam funcionando,
tá,
