---
tipo: transcricao-aula
curso: Formação - Promova Web
especialista: Luiz Eduardo Oliveira Fonseca (Promovaweb)
modulo: "02. Setup das Aplicações"
submodulo: "9. N8N"
tag: "#F138"
message_id: 140
tamanho_mb: 213.57
atualizado: 2026-10-19
---

# #F138 51. Configurando os Workers do N8N

- **Curso:** [[cursos/formacao-promova-web/CURSO|Formação - Promova Web (Luiz Eduardo Fonseca)]]
- **Módulo:** `02. Setup das Aplicações` | **Submódulo:** `9. N8N`
- **Tamanho do Arquivo Original:** `213.57 MB`
- **Cérebro de Referência:** [[cerebros_referencias/Luiz_Eduardo_Promovaweb/PERFIL_E_FRAMEWORKS|Dossiê Promovaweb]]
- **Voltar ao Índice:** [[cursos/formacao-promova-web/00_INDICE_FORMACAO_PROMOVA_WEB|Índice de Aulas]]

---

## ⏱️ Transcrição Detalhada com Carimbos de Tempo

[00:00 - 00:15] Pessoal, e aí tem agora que configurar aqui os workers, tá bom? Então eu vou abrir aqui o meu editor para poder copiar as variáveis dele e também vou abrir aqui o meu worker. Pode ver que é um stack bem menor, mas não menos importante do que os outros, tá?
[00:15 - 00:29] Então aqui é o seguinte pessoal, mesma regra aqui ó, eu vou criar o N8N Worker, o meu N8N Editor se chama N8N Editor, o meu Webhook é N8N Underline Webhook, o meu worker é N8N Underline Worker.
[00:29 - 00:36] Seguir esse padrão, tá gente? Trabalhar com DevOps pessoal, na maioria das vezes é seguir padrão, até padrãozinho de nomenclatura, tá bom?
[00:36 - 00:46] A imagem pessoal, tem que ser a mesma, então a mesma imagem que eu vim aqui e coloquei no meu editor e no meu webhook, eu vou usar a mesma imagem no meu worker, tá bom?
[00:46 - 00:48] Tem que ser sempre assim, tá?
[00:49 - 01:01] Pode ver pessoal que o command aqui ó, é start, o command do webhook é o webhook, o command do worker é o worker, mas pode ver que tem um parâmetro aqui ó, tem uma configuraçãozinha aqui que é interessante.
[01:01 - 01:12] Esse valor aqui pessoal, é o valor padrão do N8N de concorrência, que é o seguinte, o meu worker, ele vai ser o cara que é responsável por rodar mesmo os seus workflows.
[01:13 - 01:25] Então eu tenho um editor que funciona pra mim, eu poder abrir o N8N e mexer nele, eu vou ter o webhook, que é pro sistema se comunicarem e enviarem informações pro meu workflow, né?
[01:25 - 01:27] Pro meu node ali, o webhook, eu vou ter o worker.
[01:27 - 01:38] Então chegou no webhook pessoal, o node webhook roda naquele serviço webhook, os próximos nodes, todos eles rodam no worker.
[01:38 - 01:43] Então chega uma parte, roda no container, o restante roda em outro container, tá?
[01:43 - 01:45] Em poucas palavras é isso.
[01:45 - 01:48] Isso daqui eu vou configurar concorrência.
[01:49 - 01:52] Então quantos workflows eu quero rodar em paralelo?
[01:52 - 01:57] Então se você tem muito workflow pra rodar, pessoal, é bom vir aqui com o tempo e ir ajustando.
[01:57 - 02:03] Não tem o número certo, mas 10 é um número muito bom, tá? Muito bom.
[02:03 - 02:12] Luiz, eu tô aqui com o maquinão e o meu N8N, cara, eu tô olhando aqui, ó, tá usando 30% da máquina só e eu tenho muita coisa pra rodar.
[02:12 - 02:18] Então vem aqui, põe 30%, 40%, 50%, 100%, ver qual que vai ser a melhor opção pra você configurar aqui de concorrência, tá?
[02:18 - 02:22] O quanto que você quer rodar ao mesmo tempo no seu N8N.
[02:22 - 02:24] Máquinas maiores, o número maior.
[02:25 - 02:27] Máquinas menores, o número menor.
[02:27 - 02:28] A regra é essa.
[02:29 - 02:31] Aqui eu vou definir a minha rede, que é a nossa rede, né?
[02:31 - 02:32] To work strong in public.
[02:33 - 02:34] A variável de ambiente.
[02:34 - 02:36] Daqui a pouquinho a gente volta e cola as variáveis aqui.
[02:37 - 02:38] E aqui, pessoal, é o seguinte.
[02:39 - 02:41] O worker também pode ser replicado.
[02:42 - 02:48] Então eu posso também ter aqui no meu worker mais de uma réplica, tá?
[02:48 - 02:48] Do N8N.
[02:49 - 02:53] E lembrando, pessoal, a concorrência é por réplica.
[02:53 - 02:58] Então se eu configurei 10 de concorrência e eu tenho duas réplicas,
[02:58 - 03:04] eu vou ter dois containers rodando o meu worker, cada um desses containers com 10 de concorrência.
[03:05 - 03:08] Somando tudo, eu vou ter 20 de concorrência, tá?
[03:08 - 03:10] A regra aqui, pessoal, é o seguinte.
[03:10 - 03:14] Quando você cria uma nova réplica, você replica a aplicação inteira.
[03:16 - 03:17] Então, se eu vou pensar assim, ó.
[03:17 - 03:20] O N8N já usa um X memória.
[03:21 - 03:24] Vamos supor que por padrão ali ele use 500 MB de memória.
[03:25 - 03:30] Então, se eu criar aqui, pessoal, uma réplica com 10,
[03:31 - 03:35] eu vou ter 500 MB de memória que vai utilizar 10 workflows.
[03:37 - 03:38] Se eu venho aqui e ponho 20,
[03:40 - 03:41] venho aqui, ó, ponho 20,
[03:42 - 03:45] eu vou ter 500 MB de memória que processa 20.
[03:46 - 03:48] Agora, se eu venho aqui e ponho 10,
[03:49 - 03:50] e eu venho aqui, ó, nas réplicas,
[03:50 - 03:52] eu crio duas réplicas,
[03:52 - 03:56] cada réplica vai ter lá os seus 500 MB de memória,
[03:56 - 03:59] ou seja, no total eu vou ter 1 GB sendo utilizado
[03:59 - 04:01] para rodar os mesmos 20 workflows.
[04:02 - 04:03] Entendeu? Entenderam a conta?
[04:03 - 04:06] Então, cada réplica é uma aplicação inteira na memória.
[04:07 - 04:08] Leva isso em consideração, tá?
[04:09 - 04:10] Porque daí eu falei pra vocês,
[04:10 - 04:12] se você tem uma operação pequena
[04:12 - 04:15] e você configura 5 réplicas,
[04:15 - 04:17] você vai ter vários N8N carregados
[04:17 - 04:19] e muito pouco uso.
[04:19 - 04:21] Então, o uso de memória vai ser alto,
[04:21 - 04:22] o CPU vai ser alto,
[04:22 - 04:24] mas com quase nenhum workflow rodando ali, tá bom?
[04:25 - 04:26] Então, é só cogitar isso.
[04:26 - 04:28] Lá no curso de escalabilidade do N8N,
[04:29 - 04:31] eu falei bastante sobre isso também,
[04:31 - 04:33] vá lá e assista o curso de escalabilidade do N8N.
[04:34 - 04:36] Pessoal, você pode rodar ele
[04:36 - 04:37] em qualquer lugar que você quiser.
[04:38 - 04:39] Luísa, eu posso rodar no Manager?
[04:39 - 04:39] Pode.
[04:40 - 04:41] Luísa, eu posso criar um Worker
[04:41 - 04:43] só para rodar os Worker do N8N?
[04:43 - 04:44] Pode.
[04:44 - 04:45] Fica a seu critério, tá, pessoal?
[04:46 - 04:46] No curso aqui,
[04:47 - 04:48] eu vou rodar no Manager mesmo, tá?
[04:49 - 04:51] E o limite, pessoal,
[04:51 - 04:52] é aquela regrinha que eu acabei de falar para vocês.
[04:53 - 04:55] Eu vou definir uma CPU em 1GB
[04:55 - 04:57] para esse container aqui.
[04:57 - 04:58] Se eu vier aqui, pessoal,
[04:58 - 05:00] e aí vocês vão ter que fazer a conta,
[05:00 - 05:01] mas não é uma conta exata.
[05:02 - 05:06] talvez, colocar aqui duas CPUs, 2GB,
[05:07 - 05:10] manter uma réplica só e a concorrência de 50,
[05:10 - 05:11] rode bem para você.
[05:12 - 05:13] Você vai ter que fazer essa brincadeirinha, hein, pessoal?
[05:13 - 05:15] Não tem uma receitinha para passar para vocês.
[05:16 - 05:18] Luís, quando que eu vou criar uma réplica?
[05:18 - 05:19] Em último caso.
[05:20 - 05:21] No caso do Worker, em último caso.
[05:22 - 05:25] Porque ele vai usar mais memória do que um Webhook, por exemplo.
[05:25 - 05:27] Então, eu, se eu fosse vocês,
[05:27 - 05:28] eu primeiro vim aqui, ó,
[05:29 - 05:30] aumentava recurso.
[05:31 - 05:33] Primeira ação minha para escalar o Worker.
[05:33 - 05:34] Aumenta o recurso.
[05:34 - 05:35] Eu vou dar mais máquina para ele.
[05:36 - 05:38] Resolveu o meu problema?
[05:38 - 05:38] Não.
[05:39 - 05:41] Então, eu vou continuar com bastante recurso.
[05:41 - 05:42] Eu vou vir aqui, ó,
[05:42 - 05:44] e eu vou aumentar a concorrência.
[05:45 - 05:45] Pus 20,
[05:46 - 05:46] pus 30,
[05:47 - 05:47] pus 50.
[05:48 - 05:49] Resolveu o meu problema?
[05:50 - 05:50] Não.
[05:50 - 05:52] Aí sim, agora eu vou vir aqui
[05:52 - 05:53] e vou aumentar a réplica.
[05:54 - 05:55] Então, primeiro recurso,
[05:55 - 05:56] depois concorrência,
[05:57 - 05:58] depois a réplica, tá?
[05:58 - 06:00] Então, a réplica é a última opção
[06:00 - 06:01] que você vai ter.
[06:02 - 06:02] E aqui, pessoal,
[06:03 - 06:04] no caso do Worker,
[06:04 - 06:05] eu também vou ter
[06:05 - 06:07] esse update config, né?
[06:08 - 06:09] Do mesmo jeitinho que eu tenho ali
[06:09 - 06:11] nos Webhooks.
[06:11 - 06:12] Só que tem uma coisinha a mais
[06:12 - 06:13] para explicar para vocês aqui.
[06:14 - 06:16] No caso do Worker,
[06:16 - 06:18] eu não vou ter problema,
[06:18 - 06:18] por exemplo,
[06:18 - 06:19] dele ficar fora do ar.
[06:20 - 06:21] O meu Webhook não pode
[06:21 - 06:21] ficar fora do ar.
[06:22 - 06:22] O meu Worker pode.
[06:23 - 06:23] Por quê?
[06:23 - 06:24] Porque é uma fila.
[06:24 - 06:26] A hora que voltar a funcionar
[06:26 - 06:27] o NHN,
[06:27 - 06:28] ele vai rodar ali para você.
[06:29 - 06:29] Então,
[06:30 - 06:31] para ficar bem claro
[06:31 - 06:31] para vocês isso, tá?
[06:31 - 06:32] Inclusive,
[06:32 - 06:33] eu deixei para vocês aqui
[06:33 - 06:35] um vídeo extra nesse curso,
[06:35 - 06:36] que é um vídeo
[06:36 - 06:37] no nosso YouTube
[06:37 - 06:38] explicando bem
[06:38 - 06:39] essa mecânica
[06:39 - 06:40] do NHN.
[06:41 - 06:42] Só que daí, pessoal,
[06:42 - 06:42] o que acontece?
[06:43 - 06:43] O Docker,
[06:43 - 06:44] ele vai fazer
[06:44 - 06:46] um desligamento limpo.
[06:47 - 06:47] Então,
[06:47 - 06:48] como é que funciona?
[06:48 - 06:49] Já expliquei para vocês
[06:49 - 06:52] isso em outros cursos também,
[06:52 - 06:53] mas só para recapitular.
[06:54 - 06:55] Quando eu for atualizar
[06:55 - 06:56] o meu Worker,
[06:56 - 06:56] então,
[06:57 - 06:58] o Docker vai enviar
[06:58 - 06:58] um sinal
[06:58 - 07:00] para o NHN,
[07:00 - 07:00] e fala,
[07:00 - 07:01] NHN,
[07:01 - 07:02] eu quero desligar.
[07:04 - 07:04] O NHN fala,
[07:04 - 07:04] beleza,
[07:05 - 07:05] espera aí,
[07:06 - 07:06] espera aí,
[07:07 - 07:08] que eu estou rodando
[07:08 - 07:09] um Workflow aqui.
[07:09 - 07:11] a hora que o NHN
[07:11 - 07:12] acabar de rodar
[07:12 - 07:13] esse Workflow,
[07:13 - 07:14] aí ele fala para o Docker,
[07:15 - 07:15] o Docker,
[07:15 - 07:16] agora pode reiniciar.
[07:17 - 07:17] Aí sim,
[07:17 - 07:18] o Docker vai lá
[07:18 - 07:19] e mata o processo
[07:19 - 07:20] e inicia outro.
[07:21 - 07:21] Então, pessoal,
[07:21 - 07:22] vai ser muito difícil
[07:22 - 07:23] acontecer
[07:23 - 07:24] de você ter
[07:24 - 07:25] um processo morto
[07:25 - 07:25] no meio,
[07:26 - 07:27] um Workflow que rodou
[07:27 - 07:27] metade
[07:27 - 07:28] e a outra não rodou.
[07:29 - 07:31] Caso você faça
[07:31 - 07:32] o update do stack,
[07:32 - 07:33] tudo bonitinho aqui, né?
[07:34 - 07:34] Então,
[07:34 - 07:35] é interessante, pessoal,
[07:35 - 07:36] que o NHN
[07:36 - 07:37] não vai matar na hora
[07:37 - 07:39] a execução do Workflow.
[07:39 - 07:40] Ele vai esperar
[07:40 - 07:41] que ele acabar.
[07:42 - 07:42] Então, vamos supor
[07:42 - 07:43] que eu tenho
[07:43 - 07:44] um paralelismo de 10.
[07:45 - 07:46] Ou seja,
[07:46 - 07:47] eu vou ter 10 Workflows
[07:47 - 07:48] ao mesmo tempo rodando.
[07:49 - 07:50] Eu pedi para atualizar
[07:50 - 07:50] o NHN aqui,
[07:50 - 07:52] eu aumentei memória,
[07:52 - 07:52] mudei versão,
[07:53 - 07:53] seja lá o que for.
[07:54 - 07:55] O NHN
[07:55 - 07:56] não vai mais pegar
[07:56 - 07:57] o Workflow para rodar.
[07:57 - 07:58] Ele pegou 10.
[07:59 - 07:59] A hora que acabar
[07:59 - 08:00] esses 10,
[08:01 - 08:01] como ele não pegou
[08:01 - 08:02] mais nenhum,
[08:02 - 08:03] aí ele envia para o Docker.
[08:03 - 08:04] O Docker
[08:04 - 08:05] pode matar
[08:05 - 08:06] que já acabei
[08:06 - 08:07] que tinha que fazer aqui.
[08:07 - 08:08] A hora que ele iniciar
[08:08 - 08:09] de novo,
[08:09 - 08:10] ele continua pegando 10
[08:10 - 08:10] e rodando.
[08:11 - 08:12] Então, pessoal,
[08:12 - 08:12] é uma maneira
[08:12 - 08:13] muito mais profissional
[08:13 - 08:15] de você lidar com isso, tá?
[08:15 - 08:17] Pode ver também, pessoal,
[08:17 - 08:17] que no Worker
[08:17 - 08:18] eu não tenho traffic,
[08:18 - 08:20] eu não preciso jogar TP
[08:20 - 08:21] aqui no Worker, tá?
[08:21 - 08:22] Então, eu não tenho
[08:22 - 08:23] nada de traffic nele,
[08:23 - 08:24] tá bom?
[08:25 - 08:26] Então, bem simples, pessoal.
[08:26 - 08:26] O que eu tenho
[08:26 - 08:27] que fazer agora aqui?
[08:27 - 08:29] Com toda a atenção do mundo,
[08:29 - 08:30] eu vou copiar as variáveis
[08:30 - 08:32] igual eu fiz lá no Webhook.
[08:32 - 08:32] Então,
[08:33 - 08:34] embaixo do Environment
[08:34 - 08:36] até em cima
[08:36 - 08:38] do Deploy ali, ó.
[08:40 - 08:41] Copiei as variáveis
[08:41 - 08:43] e colo as variáveis aqui.
[08:44 - 08:45] Luiz,
[08:45 - 08:45] tenho que fazer
[08:45 - 08:46] uma modificação
[08:46 - 08:47] nas variáveis de ambiente.
[08:48 - 08:49] Você faz a modificação
[08:49 - 08:50] no editor,
[08:50 - 08:51] copia
[08:51 - 08:52] e cola no Worker
[08:52 - 08:53] e também vai lá
[08:53 - 08:54] e cola no seu Webhook,
[08:54 - 08:54] tá?
[08:55 - 08:56] Então, modificou a variável
[08:56 - 08:57] de ambiente, pessoal,
[08:57 - 08:57] tem que atualizar
[08:57 - 08:59] os três stacks.
[08:59 - 09:00] As variáveis de ambiente
[09:00 - 09:01] tem que estar 100%
[09:01 - 09:03] igualzinha em todos eles, tá?
[09:03 - 09:04] E como vocês viram aqui,
[09:04 - 09:04] pessoal,
[09:04 - 09:05] não é difícil configurar,
[09:05 - 09:07] não é difícil configurar
[09:07 - 09:07] o NATN.

---

## 📄 Transcrição Integral Contínua

Pessoal, e aí tem agora que configurar aqui os workers, tá bom? Então eu vou abrir aqui o meu editor para poder copiar as variáveis dele e também vou abrir aqui o meu worker. Pode ver que é um stack bem menor, mas não menos importante do que os outros, tá?
Então aqui é o seguinte pessoal, mesma regra aqui ó, eu vou criar o N8N Worker, o meu N8N Editor se chama N8N Editor, o meu Webhook é N8N Underline Webhook, o meu worker é N8N Underline Worker.
Seguir esse padrão, tá gente? Trabalhar com DevOps pessoal, na maioria das vezes é seguir padrão, até padrãozinho de nomenclatura, tá bom?
A imagem pessoal, tem que ser a mesma, então a mesma imagem que eu vim aqui e coloquei no meu editor e no meu webhook, eu vou usar a mesma imagem no meu worker, tá bom?
Tem que ser sempre assim, tá?
Pode ver pessoal que o command aqui ó, é start, o command do webhook é o webhook, o command do worker é o worker, mas pode ver que tem um parâmetro aqui ó, tem uma configuraçãozinha aqui que é interessante.
Esse valor aqui pessoal, é o valor padrão do N8N de concorrência, que é o seguinte, o meu worker, ele vai ser o cara que é responsável por rodar mesmo os seus workflows.
Então eu tenho um editor que funciona pra mim, eu poder abrir o N8N e mexer nele, eu vou ter o webhook, que é pro sistema se comunicarem e enviarem informações pro meu workflow, né?
Pro meu node ali, o webhook, eu vou ter o worker.
Então chegou no webhook pessoal, o node webhook roda naquele serviço webhook, os próximos nodes, todos eles rodam no worker.
Então chega uma parte, roda no container, o restante roda em outro container, tá?
Em poucas palavras é isso.
Isso daqui eu vou configurar concorrência.
Então quantos workflows eu quero rodar em paralelo?
Então se você tem muito workflow pra rodar, pessoal, é bom vir aqui com o tempo e ir ajustando.
Não tem o número certo, mas 10 é um número muito bom, tá? Muito bom.
Luiz, eu tô aqui com o maquinão e o meu N8N, cara, eu tô olhando aqui, ó, tá usando 30% da máquina só e eu tenho muita coisa pra rodar.
Então vem aqui, põe 30%, 40%, 50%, 100%, ver qual que vai ser a melhor opção pra você configurar aqui de concorrência, tá?
O quanto que você quer rodar ao mesmo tempo no seu N8N.
Máquinas maiores, o número maior.
Máquinas menores, o número menor.
A regra é essa.
Aqui eu vou definir a minha rede, que é a nossa rede, né?
To work strong in public.
A variável de ambiente.
Daqui a pouquinho a gente volta e cola as variáveis aqui.
E aqui, pessoal, é o seguinte.
O worker também pode ser replicado.
Então eu posso também ter aqui no meu worker mais de uma réplica, tá?
Do N8N.
E lembrando, pessoal, a concorrência é por réplica.
Então se eu configurei 10 de concorrência e eu tenho duas réplicas,
eu vou ter dois containers rodando o meu worker, cada um desses containers com 10 de concorrência.
Somando tudo, eu vou ter 20 de concorrência, tá?
A regra aqui, pessoal, é o seguinte.
Quando você cria uma nova réplica, você replica a aplicação inteira.
Então, se eu vou pensar assim, ó.
O N8N já usa um X memória.
Vamos supor que por padrão ali ele use 500 MB de memória.
Então, se eu criar aqui, pessoal, uma réplica com 10,
eu vou ter 500 MB de memória que vai utilizar 10 workflows.
Se eu venho aqui e ponho 20,
venho aqui, ó, ponho 20,
eu vou ter 500 MB de memória que processa 20.
Agora, se eu venho aqui e ponho 10,
e eu venho aqui, ó, nas réplicas,
eu crio duas réplicas,
cada réplica vai ter lá os seus 500 MB de memória,
ou seja, no total eu vou ter 1 GB sendo utilizado
para rodar os mesmos 20 workflows.
Entendeu? Entenderam a conta?
Então, cada réplica é uma aplicação inteira na memória.
Leva isso em consideração, tá?
Porque daí eu falei pra vocês,
se você tem uma operação pequena
e você configura 5 réplicas,
você vai ter vários N8N carregados
e muito pouco uso.
Então, o uso de memória vai ser alto,
o CPU vai ser alto,
mas com quase nenhum workflow rodando ali, tá bom?
Então, é só cogitar isso.
Lá no curso de escalabilidade do N8N,
eu falei bastante sobre isso também,
vá lá e assista o curso de escalabilidade do N8N.
Pessoal, você pode rodar ele
em qualquer lugar que você quiser.
Luísa, eu posso rodar no Manager?
Pode.
Luísa, eu posso criar um Worker
só para rodar os Worker do N8N?
Pode.
Fica a seu critério, tá, pessoal?
No curso aqui,
eu vou rodar no Manager mesmo, tá?
E o limite, pessoal,
é aquela regrinha que eu acabei de falar para vocês.
Eu vou definir uma CPU em 1GB
para esse container aqui.
Se eu vier aqui, pessoal,
e aí vocês vão ter que fazer a conta,
mas não é uma conta exata.
talvez, colocar aqui duas CPUs, 2GB,
manter uma réplica só e a concorrência de 50,
rode bem para você.
Você vai ter que fazer essa brincadeirinha, hein, pessoal?
Não tem uma receitinha para passar para vocês.
Luís, quando que eu vou criar uma réplica?
Em último caso.
No caso do Worker, em último caso.
Porque ele vai usar mais memória do que um Webhook, por exemplo.
Então, eu, se eu fosse vocês,
eu primeiro vim aqui, ó,
aumentava recurso.
Primeira ação minha para escalar o Worker.
Aumenta o recurso.
Eu vou dar mais máquina para ele.
Resolveu o meu problema?
Não.
Então, eu vou continuar com bastante recurso.
Eu vou vir aqui, ó,
e eu vou aumentar a concorrência.
Pus 20,
pus 30,
pus 50.
Resolveu o meu problema?
Não.
Aí sim, agora eu vou vir aqui
e vou aumentar a réplica.
Então, primeiro recurso,
depois concorrência,
depois a réplica, tá?
Então, a réplica é a última opção
que você vai ter.
E aqui, pessoal,
no caso do Worker,
eu também vou ter
esse update config, né?
Do mesmo jeitinho que eu tenho ali
nos Webhooks.
Só que tem uma coisinha a mais
para explicar para vocês aqui.
No caso do Worker,
eu não vou ter problema,
por exemplo,
dele ficar fora do ar.
O meu Webhook não pode
ficar fora do ar.
O meu Worker pode.
Por quê?
Porque é uma fila.
A hora que voltar a funcionar
o NHN,
ele vai rodar ali para você.
Então,
para ficar bem claro
para vocês isso, tá?
Inclusive,
eu deixei para vocês aqui
um vídeo extra nesse curso,
que é um vídeo
no nosso YouTube
explicando bem
essa mecânica
do NHN.
Só que daí, pessoal,
o que acontece?
O Docker,
ele vai fazer
um desligamento limpo.
Então,
como é que funciona?
Já expliquei para vocês
isso em outros cursos também,
mas só para recapitular.
Quando eu for atualizar
o meu Worker,
então,
o Docker vai enviar
um sinal
para o NHN,
e fala,
NHN,
eu quero desligar.
O NHN fala,
beleza,
espera aí,
espera aí,
que eu estou rodando
um Workflow aqui.
a hora que o NHN
acabar de rodar
esse Workflow,
aí ele fala para o Docker,
o Docker,
agora pode reiniciar.
Aí sim,
o Docker vai lá
e mata o processo
e inicia outro.
Então, pessoal,
vai ser muito difícil
acontecer
de você ter
um processo morto
no meio,
um Workflow que rodou
metade
e a outra não rodou.
Caso você faça
o update do stack,
tudo bonitinho aqui, né?
Então,
é interessante, pessoal,
que o NHN
não vai matar na hora
a execução do Workflow.
Ele vai esperar
que ele acabar.
Então, vamos supor
que eu tenho
um paralelismo de 10.
Ou seja,
eu vou ter 10 Workflows
ao mesmo tempo rodando.
Eu pedi para atualizar
o NHN aqui,
eu aumentei memória,
mudei versão,
seja lá o que for.
O NHN
não vai mais pegar
o Workflow para rodar.
Ele pegou 10.
A hora que acabar
esses 10,
como ele não pegou
mais nenhum,
aí ele envia para o Docker.
O Docker
pode matar
que já acabei
que tinha que fazer aqui.
A hora que ele iniciar
de novo,
ele continua pegando 10
e rodando.
Então, pessoal,
é uma maneira
muito mais profissional
de você lidar com isso, tá?
Pode ver também, pessoal,
que no Worker
eu não tenho traffic,
eu não preciso jogar TP
aqui no Worker, tá?
Então, eu não tenho
nada de traffic nele,
tá bom?
Então, bem simples, pessoal.
O que eu tenho
que fazer agora aqui?
Com toda a atenção do mundo,
eu vou copiar as variáveis
igual eu fiz lá no Webhook.
Então,
embaixo do Environment
até em cima
do Deploy ali, ó.
Copiei as variáveis
e colo as variáveis aqui.
Luiz,
tenho que fazer
uma modificação
nas variáveis de ambiente.
Você faz a modificação
no editor,
copia
e cola no Worker
e também vai lá
e cola no seu Webhook,
tá?
Então, modificou a variável
de ambiente, pessoal,
tem que atualizar
os três stacks.
As variáveis de ambiente
tem que estar 100%
igualzinha em todos eles, tá?
E como vocês viram aqui,
pessoal,
não é difícil configurar,
não é difícil configurar
o NATN.
