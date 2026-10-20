---
tipo: transcricao-aula
curso: Formação - Promova Web
especialista: Luiz Eduardo Oliveira Fonseca (Promovaweb)
modulo: "02. Setup das Aplicações"
submodulo: "9. N8N"
tag: "#F137"
message_id: 139
tamanho_mb: 132.15
atualizado: 2026-10-19
---

# #F137 50. Configurando os Webhooks do N8N

- **Curso:** [[cursos/formacao-promova-web/CURSO|Formação - Promova Web (Luiz Eduardo Fonseca)]]
- **Módulo:** `02. Setup das Aplicações` | **Submódulo:** `9. N8N`
- **Tamanho do Arquivo Original:** `132.15 MB`
- **Cérebro de Referência:** [[cerebros_referencias/Luiz_Eduardo_Promovaweb/PERFIL_E_FRAMEWORKS|Dossiê Promovaweb]]
- **Voltar ao Índice:** [[cursos/formacao-promova-web/00_INDICE_FORMACAO_PROMOVA_WEB|Índice de Aulas]]

---

## ⏱️ Transcrição Detalhada com Carimbos de Tempo

[00:00 - 00:29] Pessoal, então agora que você já configurou o seu editor, vamos passar aqui para o stack do Webhook, mas eu vou deixar aberto aqui o meu stack do editor, porque eu vou copiar as variáveis de ambiente dele ali para o meu Webhook, então antes de copiar aqui as variáveis de ambiente, eu só vou passar com vocês aqui pelo stack do Webhook, para que fique mais prático para vocês e confundam menos a cabeça, então é o seguinte, aqui pessoal eu vou ter então esse meu serviço
[00:29 - 00:54] chamado NHN Webhook, então eu chamei meu editor de NHN Editor, eu vou chamar meu Webhook de NHN Webhook, tá? Aqui pessoal, eu vou ter que sempre manter o mesmo padrão de imagem, então a imagem que está no editor, ela também tem que estar no Webhook, eu não posso rodar o NHN cada parte dele com uma versão diferente, nunca façam isso, dá muito problema, tá pessoal?
[00:55 - 01:06] Pode ver que o Command aqui do meu editor, ele é Start, o Command do meu Webhook é o Webhook só, então eu estou iniciando o NHN no modo Webhook, tá?
[01:06 - 01:11] Configurei aqui a minha rede do Swarm, daqui a pouquinho eu volto com as variáveis de ambiente dele, tá?
[01:13 - 01:19] E aqui pessoal, no deploy dele já é bem mais legal ali do que o dos outros, né?
[01:19 - 01:33] Então olha só, no deploy dele eu vou rodar ele replicado, só que o Webhook eu posso e devo criar réplicas dele, o editor não, o editor eu só vou usar o editor, eu não vou criar nenhum tipo de réplica para ele, não pode rodar réplica para ele.
[01:34 - 01:51] Mas o Webhook pode pessoal, então eu até recomendo que de início, uma maquinazinha ali que tem ali os seus 4 GB de memória, você use até duas réplicas de Webhook, para já ter um load balancer, mesmo que mínimo, mesmo que bem básico, mas já tem um load balancer, tá?
[01:51 - 01:53] Então recomendo muito que vocês façam isso, tá?
[01:53 - 01:58] Então o nosso Webhook vai rodar como replicado, com duas réplicas, tá bom?
[01:59 - 02:04] Você vai poder rodar ele pessoal, no seu manager, ou você vai poder rodar em uma máquina específica.
[02:05 - 02:08] Luiz, eu vou ter um OneHN que vai ser mais carregadão.
[02:09 - 02:15] Aí pessoal, seria legal você colocar mais uma máquina no seu Swarm e jogar o Webhook lá para ele.
[02:15 - 02:22] E o mesmo vale para o worker, então teria uma máquina para rodar o editor, uma máquina, o editor, o banco, tudo, né?
[02:22 - 02:27] Uma outra máquina para rodar o Webhook, uma outra máquina para rodar os workers, tá?
[02:27 - 02:36] Lá no curso do NEHN pessoal, tem lá na parte de DevOps, tudinho isso aí em relação à escalabilidade, é um curso legal para vocês fazerem, onde eu explico muito mais a fundo.
[02:37 - 02:39] Então ele é muito modular, tá bom?
[02:39 - 02:43] Então no meu caso aqui, ó, eu vou acabar rodando ele no meu manager mesmo, tá?
[02:43 - 02:44] Não vou rodar ele em uma máquina específica.
[02:45 - 02:47] A ideia aqui desse curso é simplificar, né?
[02:48 - 02:56] E de novo pessoal, em relação ao recurso, vocês vão ter que acompanhar, vão ter que monitorar o quanto de CPU que usa, o quanto de memória que usa.
[02:56 - 02:59] Vocês já viram isso ao longo do curso, lá no Portainer.
[02:59 - 03:04] Daqui a pouquinho eu mostro novo para vocês como é que funciona isso daí, mas basicamente pessoal, é isso.
[03:05 - 03:10] Eu vou vir aqui, eu vou definir CPU e vou definir memória para ele, para ele poder rodar, tá?
[03:11 - 03:14] Lembrando sempre pessoal, tenha sempre isso aqui em mente.
[03:15 - 03:17] Isso daqui vale para cada réplica.
[03:18 - 03:27] Então se eu estou usando duas réplicas, eu estou informando que eu vou ter que ter duas CPUs, uma para um, outra para o outro, né?
[03:27 - 03:32] Se eu vim aqui e ponho três réplicas, eu teria que ter três CPUs disponível, tá?
[03:32 - 03:38] Então esse valor que está aqui é para cada réplica, não é um valor total para todas as réplicas, tá bom?
[03:38 - 03:40] É importante ter isso aí em mente.
[03:41 - 03:43] E aqui pessoal, eu vou ter os labels.
[03:43 - 03:48] Nesse nosso NATN aqui do editor, eu configurei aqui o seguinte endereço para ele, né?
[03:50 - 04:00] Eu vou vir aqui no stack do webhook e eu vou colocar aqui, ó, esse endereço.
[04:00 - 04:02] Só vou mexer aqui.
[04:02 - 04:05] O que quer dizer aqui essas variáveis do traffic?
[04:05 - 04:12] Pessoal, estou habilitando o traffic, estou informando para ele que qualquer requisição que chegar aqui nesse endereço
[04:12 - 04:17] é para o traffic receber e enviar para esse serviço aqui, ó, NATN webhook.
[04:18 - 04:23] O Docker, ele é esperto o suficiente para verificar que você tem duas réplicas.
[04:24 - 04:27] Então o Docker vai fazer um round robbing, cada hora ele manda para uma.
[04:27 - 04:29] Então eu recebi uma requisição, ele manda para cá.
[04:29 - 04:30] Recebi outra, vai para lá.
[04:30 - 04:31] A próxima, vem para cá.
[04:32 - 04:32] A outra, vai para lá.
[04:32 - 04:34] Ele nunca vai ficar enviando para uma só.
[04:34 - 04:37] Ele, cada requisição que ele vai fazer, ele vai caminhar para um.
[04:37 - 04:42] Então assim, você faz um load balancer, você distribui melhor a carga ali do sistema, tá pessoal?
[04:42 - 04:47] Então já é nativo, já é automático do Docker porque estamos usando aqui o traffic,
[04:48 - 04:51] estamos utilizando aqui a questão do swarm, tá?
[04:51 - 04:54] Então já tem dentro dele isso daí, eu não preciso configurar nada além disso, tá?
[04:54 - 04:58] Aqui eu estou informando que eu vou usar um entrepoint de segurança, ou seja,
[04:58 - 05:02] se chegar uma requisição HTTP, ele encaminha para HTTPS automaticamente para mim.
[05:03 - 05:07] Aqui eu estou informando que eu vou usar o Let's Encrypt para gerar o SSL, né?
[05:07 - 05:13] Aqui eu informo a porta que roda o sistema, então o NATN por padrão roda nas 5, 6, 7, 8, tá?
[05:13 - 05:17] E eu vou passar os cabeçalhos para ele, que eu preciso, em todo o sistema,
[05:17 - 05:20] para quem a gente precisa receber os cabeçalhos originais da requisição.
[05:21 - 05:23] Basicamente, pessoal, é isso daqui.
[05:24 - 05:27] Aqui nesse stack tem uma surpresinha para vocês, tá?
[05:27 - 05:30] Que é esse cara aqui, ó, update config.
[05:31 - 05:35] Isso aqui, pessoal, é um recurso do básico para o intermediário.
[05:35 - 05:38] Apesar desse curso aqui ser um curso básico, nesse momento,
[05:38 - 05:40] o curso avançado fica lá para o NATN, né?
[05:41 - 05:44] Eu queria muito que vocês aprendessem a utilizar isso daqui,
[05:44 - 05:48] porque eu acho que é um conceito importante desde o início.
[05:49 - 05:50] É o seguinte, pessoal,
[05:51 - 05:57] eu posso informar para o Docker como que eu quero atualizar a aplicação, tá?
[05:57 - 05:58] Então, guardem isso.
[05:58 - 06:00] Eu posso informar para o Docker como que eu quero atualizar.
[06:01 - 06:04] Isso aqui não funciona para qualquer sistema.
[06:05 - 06:07] Alguns sistemas têm suporte a isso.
[06:08 - 06:12] O NATN é um desses sistemas que tem suporte a isso.
[06:13 - 06:14] Então, vamos entender aqui, pessoal.
[06:15 - 06:17] Estou rodando duas réplicas, certo?
[06:18 - 06:19] Estou rodando duas réplicas.
[06:20 - 06:23] Eu vou temporariamente vir aqui, ó, e colocar o valor 5.
[06:24 - 06:28] Então, vamos imaginar, pessoal, que eu estou rodando 5 réplicas do NATN.
[06:29 - 06:32] O que eu configurei aqui no meu update config, ó?
[06:33 - 06:34] Paralelismo, 1.
[06:35 - 06:37] Delay, 30 segundos.
[06:37 - 06:40] Order, start to start first.
[06:41 - 06:45] E o file actions como rollback.
[06:46 - 06:47] Esse padrão aqui, pessoal,
[06:47 - 06:50] eu gostaria muito que vocês usassem do jeitinho que está aqui.
[06:50 - 06:52] Não precisa configurar isso daqui.
[06:52 - 06:53] Mas o que ele faz, pessoal?
[06:53 - 06:55] Eu tenho 5 réplicas.
[06:55 - 06:56] O paralelismo é o seguinte,
[06:56 - 06:58] eu mandei atualizar esse stack.
[06:58 - 07:00] Ou seja, eu vou atualizar o meu NATN.
[07:01 - 07:02] Eu tenho 5 réplicas de webhook.
[07:03 - 07:04] Paralelismo significa
[07:04 - 07:06] ele vai mexer só numa por vez.
[07:07 - 07:09] Esse delay aqui, pessoal, é o seguinte.
[07:10 - 07:12] Ele vai mexer nessa réplica aqui.
[07:12 - 07:13] Ele vai matar essa réplica.
[07:15 - 07:18] Ele vai lançar essa réplica com a versão nova.
[07:19 - 07:21] Ele vai esperar ela vir aqui, ó.
[07:21 - 07:23] Esse start to finish
[07:23 - 07:24] é começar de uma até o final.
[07:24 - 07:27] Ele não vai ficar sorteando aleatoriamente as réplicas, né?
[07:27 - 07:29] Então, ele vai pegar a primeira réplica,
[07:29 - 07:31] vai atualizar só ela.
[07:32 - 07:33] Se der certo,
[07:34 - 07:35] ele espera 30 segundos
[07:35 - 07:37] e atualiza a segunda réplica.
[07:38 - 07:39] Se der errado,
[07:40 - 07:40] ele faz o quê?
[07:41 - 07:42] Ele dá um rollback.
[07:42 - 07:42] Ou seja,
[07:43 - 07:45] ele volta para a versão anterior
[07:45 - 07:47] e mata ali o processo de atualização.
[07:48 - 07:49] Então, olha que legal, pessoal.
[07:49 - 07:51] Eu tenho 5 réplicas rodando.
[07:52 - 07:53] Fui tentar a primeira,
[07:53 - 07:54] porque o paralelismo é 1,
[07:54 - 07:55] então é uma por vez.
[07:56 - 07:57] Atualizei a primeira.
[07:57 - 07:58] Deu certo.
[07:58 - 07:59] Espero 30 segundos,
[08:00 - 08:01] que é tempo suficiente
[08:01 - 08:02] para esse cara aqui subir.
[08:03 - 08:04] Aí eu mato esse.
[08:05 - 08:05] Mato esse.
[08:06 - 08:07] Espero ele subir.
[08:08 - 08:09] Subiu com sucesso?
[08:09 - 08:09] Subiu.
[08:09 - 08:10] 30 segundos.
[08:10 - 08:11] Vou para o próximo.
[08:12 - 08:14] Assim, eu atualizo as 5 réplicas
[08:14 - 08:16] sem eu derrubar o meu NATN.
[08:16 - 08:19] Eu vou ter sempre 4 réplicas rodando.
[08:19 - 08:21] Só uma parada sendo atualizada.
[08:22 - 08:23] Se eu não usar isso daqui, pessoal,
[08:23 - 08:25] o Docker vai matar
[08:25 - 08:26] todas as minhas réplicas do webhook.
[08:27 - 08:27] Então,
[08:27 - 08:29] qualquer coisa que eu for receber agora aqui,
[08:29 - 08:30] eu não vou receber,
[08:30 - 08:31] porque eu matei todos ao mesmo tempo.
[08:32 - 08:33] Aí ele vai tentar atualizar.
[08:34 - 08:35] E aí elas vão subir.
[08:35 - 08:37] Nesse período que ele matou,
[08:37 - 08:38] baixou a imagem,
[08:38 - 08:39] subiu,
[08:39 - 08:40] o que eu recebi ali,
[08:40 - 08:40] eu perdi.
[08:42 - 08:42] Nesse modo aqui,
[08:43 - 08:43] não, pessoal.
[08:43 - 08:44] Eu tenho 5 réplicas.
[08:45 - 08:46] Eu matei só uma.
[08:46 - 08:47] Eu tenho outras 4 recebendo.
[08:48 - 08:49] Então, assim, pessoal,
[08:49 - 08:51] o Docker vai igual o dominó.
[08:51 - 08:52] Uma a uma.
[08:52 - 08:53] Atualizando.
[08:53 - 08:55] Terminou de atualizar tudo.
[08:55 - 08:56] Beleza.
[08:56 - 08:57] Ele mantém todo mundo na mesma versão.
[08:58 - 08:58] Luiz,
[08:58 - 09:00] falhou aqui a quarta.
[09:00 - 09:01] Sei lá por que,
[09:01 - 09:01] qual o motivo, pessoal.
[09:01 - 09:03] Não é comum acontecer isso, tá?
[09:03 - 09:03] Mas vamos supor que
[09:03 - 09:05] falhou aqui a quarta.
[09:06 - 09:07] Então, ele vai fazer o quê?
[09:07 - 09:07] Holdback.
[09:07 - 09:08] De tudo.
[09:08 - 09:10] Vai todo mundo voltar para a anterior.
[09:11 - 09:13] Então, olha como é que é esperto o Docker, pessoal.
[09:13 - 09:14] E olha como é que o Docker ajuda
[09:14 - 09:16] e é importante estudar
[09:16 - 09:17] para você poder aprender
[09:17 - 09:19] essas coisinhas um pouco mais avançadas.
[09:19 - 09:21] Então, é claro que vocês não vão fazer
[09:21 - 09:22] esse cenário aqui, né?
[09:22 - 09:24] Eu tenho certeza que não, tá, gente?
[09:24 - 09:27] Mas, vamos imaginar um lançamento aí.
[09:27 - 09:28] No meio do lançamento,
[09:28 - 09:30] você tem que fazer um update aqui, pessoal,
[09:30 - 09:31] que seja de recurso.
[09:32 - 09:33] Nem é versão.
[09:33 - 09:35] Eu só vou vir aqui, ó,
[09:35 - 09:35] e vou falar, nossa, cara,
[09:35 - 09:37] uma CPU tá muito...
[09:37 - 09:38] Tá pouco.
[09:38 - 09:39] Eu vou pôr mais aqui, ó.
[09:39 - 09:40] Eu vou pôr mais memória.
[09:40 - 09:41] Isso aqui, pessoal,
[09:41 - 09:42] pro NHN, pro Docker,
[09:43 - 09:43] é um update.
[09:44 - 09:45] Nem é versão.
[09:45 - 09:46] É o próprio...
[09:47 - 09:49] eu tô alocando mais recursos pra ele.
[09:49 - 09:51] Tá, então, ele vai fazer o quê?
[09:51 - 09:53] Eu tenho cinco rodando.
[09:53 - 09:54] Ele mata a primeira,
[09:55 - 09:56] sobe essa primeira aqui,
[09:56 - 09:57] na mesma versão,
[09:58 - 10:00] só que agora com duas CPU e dois gigas de memória.
[10:01 - 10:01] Então, sim,
[10:02 - 10:03] o que eu receber agora,
[10:03 - 10:05] eu tenho outros quatro recebendo pra mim.
[10:05 - 10:06] Não vai acontecer nada,
[10:06 - 10:07] vai fazer cosquinha.
[10:08 - 10:08] Mas, assim,
[10:08 - 10:10] eu consigo derrubar uma parte do serviço,
[10:11 - 10:12] atualizar ele.
[10:13 - 10:13] Se der errado,
[10:13 - 10:15] ele desfaz tudo e para.
[10:15 - 10:16] Se der certo,
[10:16 - 10:18] ele espera subir,
[10:18 - 10:19] mata o segundo,
[10:20 - 10:20] atualiza,
[10:20 - 10:21] deu certo,
[10:21 - 10:22] espera subir,
[10:22 - 10:23] mata o terceiro.
[10:23 - 10:24] Daqui a pouquinho,
[10:24 - 10:25] os cinco estão atualizados,
[10:25 - 10:27] sem nenhum downtime na aplicação.
[10:28 - 10:29] Então, olha como é que tem que bater palma, pessoal.
[10:29 - 10:31] Tem que bater palma pro Draco e falar,
[10:31 - 10:31] ó, Docker,
[10:31 - 10:32] obrigado, cara,
[10:32 - 10:33] por você fazer isso aí pra gente.
[10:34 - 10:36] Porque, olha que já salvou a gente aqui, pessoal.
[10:36 - 10:38] não só de versão,
[10:38 - 10:39] de upgrade do sistema,
[10:39 - 10:40] mas de alocar recurso mesmo.
[10:41 - 10:42] De você vir aqui,
[10:42 - 10:43] dar mais máquina,
[10:43 - 10:43] às vezes,
[10:43 - 10:44] pra aplicação
[10:44 - 10:46] e não pode parar a aplicação.
[10:47 - 10:47] Então, isso aqui, pessoal,
[10:48 - 10:49] desde o...
[10:49 - 10:50] nesse curso básico,
[10:51 - 10:53] eu já quero que vocês tenham isso aqui em mente, tá?
[10:54 - 10:56] Do jeitinho que tá aqui, ó,
[10:56 - 10:57] sem configurar nada,
[10:57 - 10:59] já vai ser muito bom pra vocês aí,
[10:59 - 10:59] tá bom?
[11:00 - 11:01] E aqui, pessoal,
[11:01 - 11:02] vou voltar, então, pro dois, tá?
[11:03 - 11:04] Temporalmente eu criei cinco réplicas ali.
[11:05 - 11:07] E aí, falta agora aqui,
[11:07 - 11:09] configurar as variáveis de ambiente, tá, gente?
[11:09 - 11:10] Então, eu vou vir aqui no meu editor.
[11:10 - 11:13] Pessoal, com todo o cuidado e atenção,
[11:14 - 11:16] vocês vão selecionar as variáveis de ambiente.
[11:16 - 11:16] Então, olha só,
[11:16 - 11:18] eu não estou pegando o Environment.
[11:19 - 11:22] Estou pegando a linha abaixo do Environment.
[11:22 - 11:24] Eu vou selecionar aqui
[11:24 - 11:26] todas as variáveis de ambiente.
[11:29 - 11:30] Eu vou copiar aqui, ó,
[11:30 - 11:32] até antes do deploy ali, ó.
[11:32 - 11:33] Dou um Ctrl C
[11:33 - 11:36] e dou um Ctrl V aqui, ó.
[11:36 - 11:37] Colei, pessoal.
[11:38 - 11:38] Prontinho.
[11:39 - 11:42] Luiz, eu preciso mudar uma configuração do meu NHN.
[11:43 - 11:44] Você vai vir aqui,
[11:44 - 11:45] nesse daqui,
[11:45 - 11:46] vai mudar aqui.
[11:46 - 11:47] Você vai vir aqui,
[11:47 - 11:48] vai mudar aqui.
[11:48 - 11:49] Você vai no Worker
[11:49 - 11:50] e muda no Worker também.
[11:51 - 11:52] Então, a partir de agora, pessoal,
[11:52 - 11:54] qualquer modificação que vocês façam em variáveis,
[11:55 - 11:57] tem que fazer nos três stacks.
[11:57 - 11:58] Tá bom?
[11:58 - 12:00] Então, para ficar bem claro para vocês,
[12:00 - 12:01] modificou uma variável,
[12:01 - 12:03] tem que modificar nos três stacks.
[12:04 - 12:05] Então, agora, pessoal,
[12:05 - 12:08] o meu Webhook também está configurado.
[12:08 - 12:09] Então, já configurei aqui,
[12:10 - 12:12] já veio as variáveis de ambiente configuradas,
[12:13 - 12:15] já ajustei também aqui o meu Traffic
[12:15 - 12:15] para poder receber.
[12:16 - 12:17] O meu Webhook está prontinho
[12:17 - 12:19] para ser instalado.

---

## 📄 Transcrição Integral Contínua

Pessoal, então agora que você já configurou o seu editor, vamos passar aqui para o stack do Webhook, mas eu vou deixar aberto aqui o meu stack do editor, porque eu vou copiar as variáveis de ambiente dele ali para o meu Webhook, então antes de copiar aqui as variáveis de ambiente, eu só vou passar com vocês aqui pelo stack do Webhook, para que fique mais prático para vocês e confundam menos a cabeça, então é o seguinte, aqui pessoal eu vou ter então esse meu serviço
chamado NHN Webhook, então eu chamei meu editor de NHN Editor, eu vou chamar meu Webhook de NHN Webhook, tá? Aqui pessoal, eu vou ter que sempre manter o mesmo padrão de imagem, então a imagem que está no editor, ela também tem que estar no Webhook, eu não posso rodar o NHN cada parte dele com uma versão diferente, nunca façam isso, dá muito problema, tá pessoal?
Pode ver que o Command aqui do meu editor, ele é Start, o Command do meu Webhook é o Webhook só, então eu estou iniciando o NHN no modo Webhook, tá?
Configurei aqui a minha rede do Swarm, daqui a pouquinho eu volto com as variáveis de ambiente dele, tá?
E aqui pessoal, no deploy dele já é bem mais legal ali do que o dos outros, né?
Então olha só, no deploy dele eu vou rodar ele replicado, só que o Webhook eu posso e devo criar réplicas dele, o editor não, o editor eu só vou usar o editor, eu não vou criar nenhum tipo de réplica para ele, não pode rodar réplica para ele.
Mas o Webhook pode pessoal, então eu até recomendo que de início, uma maquinazinha ali que tem ali os seus 4 GB de memória, você use até duas réplicas de Webhook, para já ter um load balancer, mesmo que mínimo, mesmo que bem básico, mas já tem um load balancer, tá?
Então recomendo muito que vocês façam isso, tá?
Então o nosso Webhook vai rodar como replicado, com duas réplicas, tá bom?
Você vai poder rodar ele pessoal, no seu manager, ou você vai poder rodar em uma máquina específica.
Luiz, eu vou ter um OneHN que vai ser mais carregadão.
Aí pessoal, seria legal você colocar mais uma máquina no seu Swarm e jogar o Webhook lá para ele.
E o mesmo vale para o worker, então teria uma máquina para rodar o editor, uma máquina, o editor, o banco, tudo, né?
Uma outra máquina para rodar o Webhook, uma outra máquina para rodar os workers, tá?
Lá no curso do NEHN pessoal, tem lá na parte de DevOps, tudinho isso aí em relação à escalabilidade, é um curso legal para vocês fazerem, onde eu explico muito mais a fundo.
Então ele é muito modular, tá bom?
Então no meu caso aqui, ó, eu vou acabar rodando ele no meu manager mesmo, tá?
Não vou rodar ele em uma máquina específica.
A ideia aqui desse curso é simplificar, né?
E de novo pessoal, em relação ao recurso, vocês vão ter que acompanhar, vão ter que monitorar o quanto de CPU que usa, o quanto de memória que usa.
Vocês já viram isso ao longo do curso, lá no Portainer.
Daqui a pouquinho eu mostro novo para vocês como é que funciona isso daí, mas basicamente pessoal, é isso.
Eu vou vir aqui, eu vou definir CPU e vou definir memória para ele, para ele poder rodar, tá?
Lembrando sempre pessoal, tenha sempre isso aqui em mente.
Isso daqui vale para cada réplica.
Então se eu estou usando duas réplicas, eu estou informando que eu vou ter que ter duas CPUs, uma para um, outra para o outro, né?
Se eu vim aqui e ponho três réplicas, eu teria que ter três CPUs disponível, tá?
Então esse valor que está aqui é para cada réplica, não é um valor total para todas as réplicas, tá bom?
É importante ter isso aí em mente.
E aqui pessoal, eu vou ter os labels.
Nesse nosso NATN aqui do editor, eu configurei aqui o seguinte endereço para ele, né?
Eu vou vir aqui no stack do webhook e eu vou colocar aqui, ó, esse endereço.
Só vou mexer aqui.
O que quer dizer aqui essas variáveis do traffic?
Pessoal, estou habilitando o traffic, estou informando para ele que qualquer requisição que chegar aqui nesse endereço
é para o traffic receber e enviar para esse serviço aqui, ó, NATN webhook.
O Docker, ele é esperto o suficiente para verificar que você tem duas réplicas.
Então o Docker vai fazer um round robbing, cada hora ele manda para uma.
Então eu recebi uma requisição, ele manda para cá.
Recebi outra, vai para lá.
A próxima, vem para cá.
A outra, vai para lá.
Ele nunca vai ficar enviando para uma só.
Ele, cada requisição que ele vai fazer, ele vai caminhar para um.
Então assim, você faz um load balancer, você distribui melhor a carga ali do sistema, tá pessoal?
Então já é nativo, já é automático do Docker porque estamos usando aqui o traffic,
estamos utilizando aqui a questão do swarm, tá?
Então já tem dentro dele isso daí, eu não preciso configurar nada além disso, tá?
Aqui eu estou informando que eu vou usar um entrepoint de segurança, ou seja,
se chegar uma requisição HTTP, ele encaminha para HTTPS automaticamente para mim.
Aqui eu estou informando que eu vou usar o Let's Encrypt para gerar o SSL, né?
Aqui eu informo a porta que roda o sistema, então o NATN por padrão roda nas 5, 6, 7, 8, tá?
E eu vou passar os cabeçalhos para ele, que eu preciso, em todo o sistema,
para quem a gente precisa receber os cabeçalhos originais da requisição.
Basicamente, pessoal, é isso daqui.
Aqui nesse stack tem uma surpresinha para vocês, tá?
Que é esse cara aqui, ó, update config.
Isso aqui, pessoal, é um recurso do básico para o intermediário.
Apesar desse curso aqui ser um curso básico, nesse momento,
o curso avançado fica lá para o NATN, né?
Eu queria muito que vocês aprendessem a utilizar isso daqui,
porque eu acho que é um conceito importante desde o início.
É o seguinte, pessoal,
eu posso informar para o Docker como que eu quero atualizar a aplicação, tá?
Então, guardem isso.
Eu posso informar para o Docker como que eu quero atualizar.
Isso aqui não funciona para qualquer sistema.
Alguns sistemas têm suporte a isso.
O NATN é um desses sistemas que tem suporte a isso.
Então, vamos entender aqui, pessoal.
Estou rodando duas réplicas, certo?
Estou rodando duas réplicas.
Eu vou temporariamente vir aqui, ó, e colocar o valor 5.
Então, vamos imaginar, pessoal, que eu estou rodando 5 réplicas do NATN.
O que eu configurei aqui no meu update config, ó?
Paralelismo, 1.
Delay, 30 segundos.
Order, start to start first.
E o file actions como rollback.
Esse padrão aqui, pessoal,
eu gostaria muito que vocês usassem do jeitinho que está aqui.
Não precisa configurar isso daqui.
Mas o que ele faz, pessoal?
Eu tenho 5 réplicas.
O paralelismo é o seguinte,
eu mandei atualizar esse stack.
Ou seja, eu vou atualizar o meu NATN.
Eu tenho 5 réplicas de webhook.
Paralelismo significa
ele vai mexer só numa por vez.
Esse delay aqui, pessoal, é o seguinte.
Ele vai mexer nessa réplica aqui.
Ele vai matar essa réplica.
Ele vai lançar essa réplica com a versão nova.
Ele vai esperar ela vir aqui, ó.
Esse start to finish
é começar de uma até o final.
Ele não vai ficar sorteando aleatoriamente as réplicas, né?
Então, ele vai pegar a primeira réplica,
vai atualizar só ela.
Se der certo,
ele espera 30 segundos
e atualiza a segunda réplica.
Se der errado,
ele faz o quê?
Ele dá um rollback.
Ou seja,
ele volta para a versão anterior
e mata ali o processo de atualização.
Então, olha que legal, pessoal.
Eu tenho 5 réplicas rodando.
Fui tentar a primeira,
porque o paralelismo é 1,
então é uma por vez.
Atualizei a primeira.
Deu certo.
Espero 30 segundos,
que é tempo suficiente
para esse cara aqui subir.
Aí eu mato esse.
Mato esse.
Espero ele subir.
Subiu com sucesso?
Subiu.
30 segundos.
Vou para o próximo.
Assim, eu atualizo as 5 réplicas
sem eu derrubar o meu NATN.
Eu vou ter sempre 4 réplicas rodando.
Só uma parada sendo atualizada.
Se eu não usar isso daqui, pessoal,
o Docker vai matar
todas as minhas réplicas do webhook.
Então,
qualquer coisa que eu for receber agora aqui,
eu não vou receber,
porque eu matei todos ao mesmo tempo.
Aí ele vai tentar atualizar.
E aí elas vão subir.
Nesse período que ele matou,
baixou a imagem,
subiu,
o que eu recebi ali,
eu perdi.
Nesse modo aqui,
não, pessoal.
Eu tenho 5 réplicas.
Eu matei só uma.
Eu tenho outras 4 recebendo.
Então, assim, pessoal,
o Docker vai igual o dominó.
Uma a uma.
Atualizando.
Terminou de atualizar tudo.
Beleza.
Ele mantém todo mundo na mesma versão.
Luiz,
falhou aqui a quarta.
Sei lá por que,
qual o motivo, pessoal.
Não é comum acontecer isso, tá?
Mas vamos supor que
falhou aqui a quarta.
Então, ele vai fazer o quê?
Holdback.
De tudo.
Vai todo mundo voltar para a anterior.
Então, olha como é que é esperto o Docker, pessoal.
E olha como é que o Docker ajuda
e é importante estudar
para você poder aprender
essas coisinhas um pouco mais avançadas.
Então, é claro que vocês não vão fazer
esse cenário aqui, né?
Eu tenho certeza que não, tá, gente?
Mas, vamos imaginar um lançamento aí.
No meio do lançamento,
você tem que fazer um update aqui, pessoal,
que seja de recurso.
Nem é versão.
Eu só vou vir aqui, ó,
e vou falar, nossa, cara,
uma CPU tá muito...
Tá pouco.
Eu vou pôr mais aqui, ó.
Eu vou pôr mais memória.
Isso aqui, pessoal,
pro NHN, pro Docker,
é um update.
Nem é versão.
É o próprio...
eu tô alocando mais recursos pra ele.
Tá, então, ele vai fazer o quê?
Eu tenho cinco rodando.
Ele mata a primeira,
sobe essa primeira aqui,
na mesma versão,
só que agora com duas CPU e dois gigas de memória.
Então, sim,
o que eu receber agora,
eu tenho outros quatro recebendo pra mim.
Não vai acontecer nada,
vai fazer cosquinha.
Mas, assim,
eu consigo derrubar uma parte do serviço,
atualizar ele.
Se der errado,
ele desfaz tudo e para.
Se der certo,
ele espera subir,
mata o segundo,
atualiza,
deu certo,
espera subir,
mata o terceiro.
Daqui a pouquinho,
os cinco estão atualizados,
sem nenhum downtime na aplicação.
Então, olha como é que tem que bater palma, pessoal.
Tem que bater palma pro Draco e falar,
ó, Docker,
obrigado, cara,
por você fazer isso aí pra gente.
Porque, olha que já salvou a gente aqui, pessoal.
não só de versão,
de upgrade do sistema,
mas de alocar recurso mesmo.
De você vir aqui,
dar mais máquina,
às vezes,
pra aplicação
e não pode parar a aplicação.
Então, isso aqui, pessoal,
desde o...
nesse curso básico,
eu já quero que vocês tenham isso aqui em mente, tá?
Do jeitinho que tá aqui, ó,
sem configurar nada,
já vai ser muito bom pra vocês aí,
tá bom?
E aqui, pessoal,
vou voltar, então, pro dois, tá?
Temporalmente eu criei cinco réplicas ali.
E aí, falta agora aqui,
configurar as variáveis de ambiente, tá, gente?
Então, eu vou vir aqui no meu editor.
Pessoal, com todo o cuidado e atenção,
vocês vão selecionar as variáveis de ambiente.
Então, olha só,
eu não estou pegando o Environment.
Estou pegando a linha abaixo do Environment.
Eu vou selecionar aqui
todas as variáveis de ambiente.
Eu vou copiar aqui, ó,
até antes do deploy ali, ó.
Dou um Ctrl C
e dou um Ctrl V aqui, ó.
Colei, pessoal.
Prontinho.
Luiz, eu preciso mudar uma configuração do meu NHN.
Você vai vir aqui,
nesse daqui,
vai mudar aqui.
Você vai vir aqui,
vai mudar aqui.
Você vai no Worker
e muda no Worker também.
Então, a partir de agora, pessoal,
qualquer modificação que vocês façam em variáveis,
tem que fazer nos três stacks.
Tá bom?
Então, para ficar bem claro para vocês,
modificou uma variável,
tem que modificar nos três stacks.
Então, agora, pessoal,
o meu Webhook também está configurado.
Então, já configurei aqui,
já veio as variáveis de ambiente configuradas,
já ajustei também aqui o meu Traffic
para poder receber.
O meu Webhook está prontinho
para ser instalado.
