---
tipo: transcricao-aula
curso: Formação - Promova Web
especialista: Luiz Eduardo Oliveira Fonseca (Promovaweb)
modulo: "03. Integração N8N"
submodulo: "15 Configurações de Escalabilidade do N8N (Devops)"
tag: "#F334"
message_id: 336
tamanho_mb: 70.85
atualizado: 2026-10-19
---

# #F334 202. Escalabilidade dos Webhooks do N8N

- **Curso:** [[cursos/formacao-promova-web/CURSO|Formação - Promova Web (Luiz Eduardo Fonseca)]]
- **Módulo:** `03. Integração N8N` | **Submódulo:** `15 Configurações de Escalabilidade do N8N (Devops)`
- **Tamanho do Arquivo Original:** `70.85 MB`
- **Cérebro de Referência:** [[cerebros_referencias/Luiz_Eduardo_Promovaweb/PERFIL_E_FRAMEWORKS|Dossiê Promovaweb]]
- **Voltar ao Índice:** [[cursos/formacao-promova-web/00_INDICE_FORMACAO_PROMOVA_WEB|Índice de Aulas]]

---

## ⏱️ Transcrição Detalhada com Carimbos de Tempo

[00:00 - 00:22] E aqui pessoal, vou falar com vocês sobre o Webhook, então lá no curso que a gente fez aqui o curso de instalação, a gente configurou aqui o Webhook do N8N, e o que a gente tem aqui de importante para que vocês entendam?
[00:22 - 00:31] O Webhook vai ser a porta de entrada do seu N8N, através dele que os sistemas vão se comunicar com vocês, tá bom?
[00:31 - 00:43] Então é importante que você tenha, através do Webhook, o maior uptime possível, e para ter o maior uptime possível, através do Docker, eu posso vir aqui e criar réplicas,
[00:43 - 00:52] então eu posso ter mais de um container rodando, nesse meu exemplo aqui, vocês podem ver no meu portainer, que eu vou ter aqui, deixa eu arrumar para vocês verem aqui o meu stack,
[00:52 - 01:00] eu vou republicar aqui o meu stack, eu vou ter, aqui nesse meu exemplo, 5 réplicas, tá?
[01:00 - 01:13] Então eu vou ter pessoal, aqui eu vou pôr réplicas, 5, eu vou vir aqui e vou pôr 5 réplicas, ele vai rodar 5 containers para mim, literalmente 5 containers pessoal,
[01:13 - 01:22] ele vai vir aqui e vai criar 5 serviços, cada serviço com um container, isso daqui pessoal vai fazer o seguinte, ele vai distribuir para mim,
[01:22 - 01:28] o processamento em cada um desses containers, então assim que chegar um Webhook, ele encaminha para um container,
[01:29 - 01:35] assim que chegar uma outra requisição, ele encaminha para outro container, se você está utilizando um modelo de Swarm,
[01:36 - 01:44] que vocês estão com múltiplos provedores, múltiplos hosts, então a gente pode até dizer que você pode ter um Webhook recebendo no DigitalOcean,
[01:44 - 01:52] um Webhook recebendo no Linode, um Webhook recebendo na Retner ou na própria Retner ou no próprio DigitalOcean com máquinas separadas,
[01:53 - 01:57] a gente pode dizer que cada máquina ali está processando aquele Webhook que está chegando, tá bom?
[01:57 - 02:04] Então é importante pessoal, porque isso aqui é o conceito mais básico da escalabilidade, é você distribuir, você criar réplicas,
[02:04 - 02:10] para que essas réplicas possam estar aqui atuando no seu serviço.
[02:10 - 02:17] Então você pode ver pessoal, que cada hora aqui, cada um desses caras, o Swarm ele até numera para vocês aqui,
[02:17 - 02:25] deixa eu remover esse aqui que caiu aqui, atualizei o serviço, mas pode ver que eu vou ter aqui o Webhook 1, Webhook 2, 3, 4 e 5.
[02:26 - 02:29] Nesse meu exemplo, eu estou com uma máquina só, então ele está rodando uma máquina só,
[02:30 - 02:35] não tem problema você rodar várias réplicas numa máquina só, desde que a sua máquina tenha recursos, tá?
[02:36 - 02:38] Ah Luiz, qual que é melhor, uma máquina só ou várias?
[02:38 - 02:44] Pessoal, não tem melhor ou pior, é questão de você rodar ele e verificar o que vai acontecer.
[02:45 - 02:51] Tem situação que uma máquina só, uma máquina bem potente, vai rodar muito melhor do que várias máquinas pequenas.
[02:52 - 02:56] Tem situação que distribuir ele em vários provedores vai ser melhor do que ter uma máquina só.
[02:56 - 02:58] É você que vai decidir isso daí.
[02:58 - 03:03] Tem o grupo do Discord ali para você poder perguntar também alguma sugestão, mas cada caso é um caso pessoal.
[03:03 - 03:05] Aqui a gente não tem mais receitinha pronta, tá?
[03:05 - 03:08] Eu vou fazer um exemplo para vocês verem aqui, ó.
[03:08 - 03:14] Eu tenho aqui um Webhook de exemplo, deixa eu chamar ele aqui para vocês verem como que é interessante isso daqui.
[03:14 - 03:17] Então eu vou pegar aqui a URL dele, eu vou abrir aqui, ó, a URL dele.
[03:19 - 03:21] Beleza, ele não está em produção, deixa eu pôr ele em produção aqui, ó.
[03:22 - 03:25] Coloquei ele em produção e eu vou carregar aqui a URL dele.
[03:26 - 03:31] Então ele iniciou o workflow, beleza, ele não faz nada, só tem ali uma execução ali, né?
[03:31 - 03:39] Só que acontece pessoal, cada vez que eu chamar esse cara aqui, um container ali vai receber a requisição.
[03:40 - 03:42] Então se eu abrir aqui o primeiro, vamos abrir o 1.
[03:44 - 03:47] Ó, ele recebeu o 11, o container 1.
[03:47 - 03:49] Vamos ver o container 2.
[03:50 - 03:51] Ele recebeu o 13.
[03:52 - 03:54] Vamos ver o container 3.
[03:55 - 03:57] Ele não recebeu nenhum.
[03:57 - 03:58] Vamos rodar um para ver aqui, ó.
[03:58 - 03:59] Vamos rodar mais uma vez.
[04:00 - 04:01] Vamos ver se eu vim para o 13 agora.
[04:02 - 04:03] Até agora nada.
[04:04 - 04:05] Alguém recebeu esse cara aí, ó.
[04:05 - 04:05] Vamos ver.
[04:06 - 04:08] Aqui para cá não veio.
[04:08 - 04:10] Para o 4, vamos ver aqui, ó.
[04:10 - 04:11] Não veio.
[04:14 - 04:15] Olha lá, esse cara aqui recebeu, ó.
[04:16 - 04:18] O container 4 recebeu a requisição.
[04:18 - 04:21] Então o Docker, eu posso rodar várias vezes aqui, ó.
[04:21 - 04:24] Cada hora o Docker vai enviar para um container diferente, pessoal.
[04:25 - 04:28] Isso aqui ajuda bastante a você desafogar o sistema.
[04:29 - 04:31] Então, quando você abrir, por exemplo, ó.
[04:31 - 04:35] Vamos supor que eu estou rodando o meu Swarm com uma instância só, tá bom?
[04:35 - 04:37] Então eu vou voltar aqui no meu Webhook.
[04:37 - 04:40] Eu vou pedir para ele criar para mim só uma réplica.
[04:40 - 04:45] Para mostrar para vocês como que vocês vão avaliar a hora de mudar isso daqui, tá?
[04:45 - 04:47] Então eu vou vir aqui e eu vou pôr uma réplica.
[04:48 - 04:51] O item mais importante, pessoal, que vocês vão ter que olhar
[04:51 - 04:54] para saber se deve ou não criar uma réplica,
[04:54 - 04:56] devo ou não escalar,
[04:56 - 04:57] vocês não vão escalar à toa.
[04:58 - 05:02] Vocês não vão escalar porque vocês acordaram com vontade de escalar aqui o sistema
[05:02 - 05:03] e eu vou criar.
[05:03 - 05:05] Não é, pessoal, porque senão vocês vão gastar recurso.
[05:06 - 05:08] Escalabilidade consome memória, consome CPU.
[05:09 - 05:12] Então você tem que ter recurso e tem que precisar daquilo, tá bom?
[05:13 - 05:15] Então eu estou aqui, pessoal, ó, com um Webhook só, tá?
[05:16 - 05:18] Aqui no Portainer, vocês podem vir aqui em Stats.
[05:19 - 05:22] E aqui em Stats, ele vai mostrar para você o quanto de memória.
[05:22 - 05:24] Você pode pôr aqui para um segundo, ó.
[05:25 - 05:28] O quanto de memória e o quanto de CPU que está usando.
[05:28 - 05:31] Então esse meu container aqui, ó, especificamente ele,
[05:32 - 05:35] lembra que eu dei um limite de 1 GB e uma CPU para ele?
[05:35 - 05:38] Então como ele tem uma CPU, ele vai chegar aqui a 100%.
[05:38 - 05:42] Se ele tivesse 5 CPUs, ele ia chegar aqui a 500%, tá?
[05:42 - 05:43] E aqui está a memória.
[05:43 - 05:46] Eu dei 1024 bytes para ele de memória, 1 GB.
[05:46 - 05:48] E aqui está com 120 MB utilizado.
[05:49 - 05:52] Pessoal, a regra, a regra básica é aquela 80-20.
[05:53 - 05:58] 80% de recurso, assim que ele chegar ali a 80% de consumo,
[05:58 - 06:03] Então aqui, por exemplo, no CPU, está lá, está fixo lá, 80, 85, 90.
[06:03 - 06:07] A memória está com 900 MB utilizado, 800 MB utilizado.
[06:07 - 06:11] É hora de você vir aqui e aí sim criar uma réplica.
[06:11 - 06:13] Está com menos que isso, pessoal?
[06:13 - 06:14] Não precisa.
[06:14 - 06:16] Porque senão você vai gastar recurso.
[06:16 - 06:17] O Docker vai dividir.
[06:18 - 06:21] Mas ele vai dividir tanto que você vai gastar mais
[06:21 - 06:23] com o próprio NetChain rodando
[06:23 - 06:25] do que com a execução dos seus workflows.
[06:26 - 06:28] Então é importante ter essa distinção, pessoal,
[06:28 - 06:30] que não é porque existe que eu vou utilizar.
[06:31 - 06:32] Eu tenho que precisar disso.
[06:32 - 06:34] E quando que você precisa vir aqui
[06:34 - 06:37] e criar a sua segunda réplica, a terceira réplica,
[06:37 - 06:42] quando você vê que está 80%, pelo menos, 70% utilizado.
[06:42 - 06:44] A mesma regra para servidor.
[06:44 - 06:45] Quando que eu faço o upgrade do servidor?
[06:46 - 06:49] Quando chegar 80% de CPU, 90% de CPU.
[06:49 - 06:51] Aí é a hora de você ir lá, ou de memória.
[06:51 - 06:54] É a hora de você ir lá e fazer esse upgrade, pessoal.
[06:54 - 06:57] Então isso aqui é um componente básico.
[06:57 - 06:58] Bem básico mesmo.
[06:59 - 07:00] Mas é importante entender.
[07:00 - 07:03] E vocês vão ter que olhar o editor e o worker também.
[07:04 - 07:06] Então todos eles também têm aqui o stats
[07:06 - 07:08] para você poder vir aqui e acompanhar
[07:08 - 07:11] como que está o consumo de cada um deles.
[07:11 - 07:14] E aqui, pessoal, ainda falando sobre o webhook,
[07:15 - 07:18] eu conversei com vocês também na aula de instalação
[07:18 - 07:22] que vocês vão ter que dar esse limite aqui, né, pessoal?
[07:23 - 07:23] Limitar ele.
[07:24 - 07:28] O webhook, ele tem um papel pequeno no NTN.
[07:29 - 07:31] O seu worker vai consumir muito mais recursos
[07:31 - 07:32] porque ele vai rodar muito mais coisas.
[07:32 - 07:34] Mas o seu webhook, basicamente,
[07:34 - 07:37] só vai rodar o node webhook mesmo do seu workflow.
[07:38 - 07:39] Então, pessoal, é muito importante
[07:39 - 07:41] que vocês sempre tenham uma linha base.
[07:42 - 07:44] Vocês tenham um lugar para começar.
[07:44 - 07:47] Então eu vou começar com uma CPU e um giga.
[07:48 - 07:49] Vocês vão colocar aí
[07:49 - 07:52] para trabalhar em produção esse seu webhook.
[07:52 - 07:55] Vocês vão olhar ali aquele stats do Portainer.
[07:55 - 07:56] Chegou em 80%.
[07:56 - 07:59] Antes de eu vir aqui, pessoal, e criar uma réplica,
[07:59 - 08:01] antes de vir aqui e criar uma réplica,
[08:01 - 08:03] eu aconselho que vocês venham aqui
[08:03 - 08:06] e aumentem o CPU e memória.
[08:07 - 08:09] Então, Luiz, então quer dizer que eu não preciso
[08:09 - 08:10] ficar criando réplica?
[08:10 - 08:11] Não necessariamente, pessoal.
[08:11 - 08:12] Preciso criar réplica.
[08:12 - 08:16] Às vezes, é melhor você ter uma réplica com duas CPUs
[08:16 - 08:18] do que duas réplicas com uma CPU.
[08:19 - 08:20] Por uma questão muito simples, pessoal.
[08:20 - 08:22] Quando eu crio uma outra réplica,
[08:23 - 08:25] eu estou duplicando o meu NATN.
[08:25 - 08:28] Então, ele não está só carregado
[08:28 - 08:30] com as informações que estão chegando.
[08:30 - 08:33] Tem todo o sistema do NATN junto.
[08:33 - 08:37] Então, às vezes, na soma de você somar o NATN mais a carga,
[08:38 - 08:40] ter duas réplicas vai consumir mais
[08:40 - 08:42] do que você ter um NATN,
[08:42 - 08:43] só que com mais recursos.
[08:44 - 08:44] Entendeu?
[08:44 - 08:46] Então, é importante avaliar isso também.
[08:47 - 08:49] Eu aconselho vocês a primeiro vir aqui,
[08:49 - 08:52] aumentar a CPU, aumentar a memória,
[08:52 - 08:55] antes de criar a sua segunda, terceira, quarta réplica.
[08:56 - 08:58] Então, é uma dica que eu dou para vocês.
[08:58 - 08:59] Não é uma regra, tá, gente?
[09:00 - 09:02] Mas assim, vocês vão conseguir economizar recursos.
[09:02 - 09:05] Então, tenta ver se aumentando aqui,
[09:05 - 09:09] você realmente vai conseguir escalar a melhor aplicação.
[09:09 - 09:13] É lógico que, para o Webhook, isso aí está ok, tá?
[09:13 - 09:16] Até mesmo você poder ter réplicas, não tem problema, tá, pessoal?
[09:16 - 09:17] O Webhook, ele é mais levinho.
[09:17 - 09:19] Mas entenda que vai ter essa carguinha a mais.
[09:19 - 09:22] Então, eu vou ter o que eu estou recebendo ali,
[09:22 - 09:24] mais o próprio sistema.
[09:24 - 09:27] Então, vamos colocar que o NATN vai consumir em torno aí de...
[09:27 - 09:28] Vocês viram aqui, né?
[09:29 - 09:30] Esse NATN aqui, ele está parado,
[09:31 - 09:32] ele não tem nada funcionando,
[09:32 - 09:34] não tem nenhum workflow criado nele.
[09:34 - 09:37] Quer dizer, tem ali um workflow, só que eu criei agora,
[09:37 - 09:38] mas não tem nada rodando, tá?
[09:39 - 09:41] Esse meu NATN aqui, pessoal, parado,
[09:42 - 09:46] ele vai consumir 1% de CPU e quase ali 120 megas.
[09:47 - 09:49] Então, cada réplica que vocês criarem
[09:49 - 09:52] vai consumir mais 120 megas de memória
[09:52 - 09:54] e mais 1% de CPU.
[09:54 - 09:56] Então, é bom ficar atento a isso, tá, pessoal?
[09:57 - 10:00] Antes de criar a réplica, dá um pouquinho mais de recurso
[10:00 - 10:02] e aí, depois que você dá um pouquinho mais de recurso,
[10:02 - 10:06] aí sim, você vem e cria a réplica.

---

## 📄 Transcrição Integral Contínua

E aqui pessoal, vou falar com vocês sobre o Webhook, então lá no curso que a gente fez aqui o curso de instalação, a gente configurou aqui o Webhook do N8N, e o que a gente tem aqui de importante para que vocês entendam?
O Webhook vai ser a porta de entrada do seu N8N, através dele que os sistemas vão se comunicar com vocês, tá bom?
Então é importante que você tenha, através do Webhook, o maior uptime possível, e para ter o maior uptime possível, através do Docker, eu posso vir aqui e criar réplicas,
então eu posso ter mais de um container rodando, nesse meu exemplo aqui, vocês podem ver no meu portainer, que eu vou ter aqui, deixa eu arrumar para vocês verem aqui o meu stack,
eu vou republicar aqui o meu stack, eu vou ter, aqui nesse meu exemplo, 5 réplicas, tá?
Então eu vou ter pessoal, aqui eu vou pôr réplicas, 5, eu vou vir aqui e vou pôr 5 réplicas, ele vai rodar 5 containers para mim, literalmente 5 containers pessoal,
ele vai vir aqui e vai criar 5 serviços, cada serviço com um container, isso daqui pessoal vai fazer o seguinte, ele vai distribuir para mim,
o processamento em cada um desses containers, então assim que chegar um Webhook, ele encaminha para um container,
assim que chegar uma outra requisição, ele encaminha para outro container, se você está utilizando um modelo de Swarm,
que vocês estão com múltiplos provedores, múltiplos hosts, então a gente pode até dizer que você pode ter um Webhook recebendo no DigitalOcean,
um Webhook recebendo no Linode, um Webhook recebendo na Retner ou na própria Retner ou no próprio DigitalOcean com máquinas separadas,
a gente pode dizer que cada máquina ali está processando aquele Webhook que está chegando, tá bom?
Então é importante pessoal, porque isso aqui é o conceito mais básico da escalabilidade, é você distribuir, você criar réplicas,
para que essas réplicas possam estar aqui atuando no seu serviço.
Então você pode ver pessoal, que cada hora aqui, cada um desses caras, o Swarm ele até numera para vocês aqui,
deixa eu remover esse aqui que caiu aqui, atualizei o serviço, mas pode ver que eu vou ter aqui o Webhook 1, Webhook 2, 3, 4 e 5.
Nesse meu exemplo, eu estou com uma máquina só, então ele está rodando uma máquina só,
não tem problema você rodar várias réplicas numa máquina só, desde que a sua máquina tenha recursos, tá?
Ah Luiz, qual que é melhor, uma máquina só ou várias?
Pessoal, não tem melhor ou pior, é questão de você rodar ele e verificar o que vai acontecer.
Tem situação que uma máquina só, uma máquina bem potente, vai rodar muito melhor do que várias máquinas pequenas.
Tem situação que distribuir ele em vários provedores vai ser melhor do que ter uma máquina só.
É você que vai decidir isso daí.
Tem o grupo do Discord ali para você poder perguntar também alguma sugestão, mas cada caso é um caso pessoal.
Aqui a gente não tem mais receitinha pronta, tá?
Eu vou fazer um exemplo para vocês verem aqui, ó.
Eu tenho aqui um Webhook de exemplo, deixa eu chamar ele aqui para vocês verem como que é interessante isso daqui.
Então eu vou pegar aqui a URL dele, eu vou abrir aqui, ó, a URL dele.
Beleza, ele não está em produção, deixa eu pôr ele em produção aqui, ó.
Coloquei ele em produção e eu vou carregar aqui a URL dele.
Então ele iniciou o workflow, beleza, ele não faz nada, só tem ali uma execução ali, né?
Só que acontece pessoal, cada vez que eu chamar esse cara aqui, um container ali vai receber a requisição.
Então se eu abrir aqui o primeiro, vamos abrir o 1.
Ó, ele recebeu o 11, o container 1.
Vamos ver o container 2.
Ele recebeu o 13.
Vamos ver o container 3.
Ele não recebeu nenhum.
Vamos rodar um para ver aqui, ó.
Vamos rodar mais uma vez.
Vamos ver se eu vim para o 13 agora.
Até agora nada.
Alguém recebeu esse cara aí, ó.
Vamos ver.
Aqui para cá não veio.
Para o 4, vamos ver aqui, ó.
Não veio.
Olha lá, esse cara aqui recebeu, ó.
O container 4 recebeu a requisição.
Então o Docker, eu posso rodar várias vezes aqui, ó.
Cada hora o Docker vai enviar para um container diferente, pessoal.
Isso aqui ajuda bastante a você desafogar o sistema.
Então, quando você abrir, por exemplo, ó.
Vamos supor que eu estou rodando o meu Swarm com uma instância só, tá bom?
Então eu vou voltar aqui no meu Webhook.
Eu vou pedir para ele criar para mim só uma réplica.
Para mostrar para vocês como que vocês vão avaliar a hora de mudar isso daqui, tá?
Então eu vou vir aqui e eu vou pôr uma réplica.
O item mais importante, pessoal, que vocês vão ter que olhar
para saber se deve ou não criar uma réplica,
devo ou não escalar,
vocês não vão escalar à toa.
Vocês não vão escalar porque vocês acordaram com vontade de escalar aqui o sistema
e eu vou criar.
Não é, pessoal, porque senão vocês vão gastar recurso.
Escalabilidade consome memória, consome CPU.
Então você tem que ter recurso e tem que precisar daquilo, tá bom?
Então eu estou aqui, pessoal, ó, com um Webhook só, tá?
Aqui no Portainer, vocês podem vir aqui em Stats.
E aqui em Stats, ele vai mostrar para você o quanto de memória.
Você pode pôr aqui para um segundo, ó.
O quanto de memória e o quanto de CPU que está usando.
Então esse meu container aqui, ó, especificamente ele,
lembra que eu dei um limite de 1 GB e uma CPU para ele?
Então como ele tem uma CPU, ele vai chegar aqui a 100%.
Se ele tivesse 5 CPUs, ele ia chegar aqui a 500%, tá?
E aqui está a memória.
Eu dei 1024 bytes para ele de memória, 1 GB.
E aqui está com 120 MB utilizado.
Pessoal, a regra, a regra básica é aquela 80-20.
80% de recurso, assim que ele chegar ali a 80% de consumo,
Então aqui, por exemplo, no CPU, está lá, está fixo lá, 80, 85, 90.
A memória está com 900 MB utilizado, 800 MB utilizado.
É hora de você vir aqui e aí sim criar uma réplica.
Está com menos que isso, pessoal?
Não precisa.
Porque senão você vai gastar recurso.
O Docker vai dividir.
Mas ele vai dividir tanto que você vai gastar mais
com o próprio NetChain rodando
do que com a execução dos seus workflows.
Então é importante ter essa distinção, pessoal,
que não é porque existe que eu vou utilizar.
Eu tenho que precisar disso.
E quando que você precisa vir aqui
e criar a sua segunda réplica, a terceira réplica,
quando você vê que está 80%, pelo menos, 70% utilizado.
A mesma regra para servidor.
Quando que eu faço o upgrade do servidor?
Quando chegar 80% de CPU, 90% de CPU.
Aí é a hora de você ir lá, ou de memória.
É a hora de você ir lá e fazer esse upgrade, pessoal.
Então isso aqui é um componente básico.
Bem básico mesmo.
Mas é importante entender.
E vocês vão ter que olhar o editor e o worker também.
Então todos eles também têm aqui o stats
para você poder vir aqui e acompanhar
como que está o consumo de cada um deles.
E aqui, pessoal, ainda falando sobre o webhook,
eu conversei com vocês também na aula de instalação
que vocês vão ter que dar esse limite aqui, né, pessoal?
Limitar ele.
O webhook, ele tem um papel pequeno no NTN.
O seu worker vai consumir muito mais recursos
porque ele vai rodar muito mais coisas.
Mas o seu webhook, basicamente,
só vai rodar o node webhook mesmo do seu workflow.
Então, pessoal, é muito importante
que vocês sempre tenham uma linha base.
Vocês tenham um lugar para começar.
Então eu vou começar com uma CPU e um giga.
Vocês vão colocar aí
para trabalhar em produção esse seu webhook.
Vocês vão olhar ali aquele stats do Portainer.
Chegou em 80%.
Antes de eu vir aqui, pessoal, e criar uma réplica,
antes de vir aqui e criar uma réplica,
eu aconselho que vocês venham aqui
e aumentem o CPU e memória.
Então, Luiz, então quer dizer que eu não preciso
ficar criando réplica?
Não necessariamente, pessoal.
Preciso criar réplica.
Às vezes, é melhor você ter uma réplica com duas CPUs
do que duas réplicas com uma CPU.
Por uma questão muito simples, pessoal.
Quando eu crio uma outra réplica,
eu estou duplicando o meu NATN.
Então, ele não está só carregado
com as informações que estão chegando.
Tem todo o sistema do NATN junto.
Então, às vezes, na soma de você somar o NATN mais a carga,
ter duas réplicas vai consumir mais
do que você ter um NATN,
só que com mais recursos.
Entendeu?
Então, é importante avaliar isso também.
Eu aconselho vocês a primeiro vir aqui,
aumentar a CPU, aumentar a memória,
antes de criar a sua segunda, terceira, quarta réplica.
Então, é uma dica que eu dou para vocês.
Não é uma regra, tá, gente?
Mas assim, vocês vão conseguir economizar recursos.
Então, tenta ver se aumentando aqui,
você realmente vai conseguir escalar a melhor aplicação.
É lógico que, para o Webhook, isso aí está ok, tá?
Até mesmo você poder ter réplicas, não tem problema, tá, pessoal?
O Webhook, ele é mais levinho.
Mas entenda que vai ter essa carguinha a mais.
Então, eu vou ter o que eu estou recebendo ali,
mais o próprio sistema.
Então, vamos colocar que o NATN vai consumir em torno aí de...
Vocês viram aqui, né?
Esse NATN aqui, ele está parado,
ele não tem nada funcionando,
não tem nenhum workflow criado nele.
Quer dizer, tem ali um workflow, só que eu criei agora,
mas não tem nada rodando, tá?
Esse meu NATN aqui, pessoal, parado,
ele vai consumir 1% de CPU e quase ali 120 megas.
Então, cada réplica que vocês criarem
vai consumir mais 120 megas de memória
e mais 1% de CPU.
Então, é bom ficar atento a isso, tá, pessoal?
Antes de criar a réplica, dá um pouquinho mais de recurso
e aí, depois que você dá um pouquinho mais de recurso,
aí sim, você vem e cria a réplica.
