---
tipo: transcricao-aula
curso: Formação - Promova Web
especialista: Luiz Eduardo Oliveira Fonseca (Promovaweb)
modulo: "03. Integração N8N"
submodulo: "15 Configurações de Escalabilidade do N8N (Devops)"
tag: "#F332"
message_id: 334
tamanho_mb: 32.51
atualizado: 2026-10-19
---

# #F332 200. Arquitetura do N8N

- **Curso:** [[cursos/formacao-promova-web/CURSO|Formação - Promova Web (Luiz Eduardo Fonseca)]]
- **Módulo:** `03. Integração N8N` | **Submódulo:** `15 Configurações de Escalabilidade do N8N (Devops)`
- **Tamanho do Arquivo Original:** `32.51 MB`
- **Cérebro de Referência:** [[cerebros_referencias/Luiz_Eduardo_Promovaweb/PERFIL_E_FRAMEWORKS|Dossiê Promovaweb]]
- **Voltar ao Índice:** [[cursos/formacao-promova-web/00_INDICE_FORMACAO_PROMOVA_WEB|Índice de Aulas]]

---

## ⏱️ Transcrição Detalhada com Carimbos de Tempo

[00:00 - 00:11] Primeira coisa que a gente tem que aprender com o N8N é a arquitetura dele.
[00:11 - 00:19] O N8N é um sistema totalmente componentizado e ele já foi desenvolvido para ser trabalhado dessa maneira.
[00:20 - 00:27] Alguns sistemas, pessoal, por exemplo, o WordPress, o Maltic, eles não são nativamente escaláveis.
[00:27 - 00:34] A gente acaba utilizando muito mais do que o Docker tem para oferecer para a gente para poder escalar alguns sistemas.
[00:34 - 00:38] O Chatwoot também é assim, o Typebot também é assim.
[00:38 - 00:42] Eles não possuem internamente componentes para facilitar a nossa vida.
[00:42 - 00:45] O N8N não, ele já foi pensado dessa maneira.
[00:45 - 00:50] Eu até brinco, pessoal, aqui nas consultorias que a maior diferença do N8N para o Active Pieces,
[00:50 - 00:56] que hoje é o maior concorrente open search dele, é que o Active Pieces não é tão flexível na escalabilidade.
[00:56 - 01:00] O N8N, vocês vão ver aqui nesse curso, que ele tem um montão de parâmetros interessantes ali,
[01:01 - 01:05] que vocês vão poder trabalhar para poder fazer ele aguentar uma carga enorme.
[01:05 - 01:12] E aqui, eu tenho esse desenho, onde eu tenho uma representação da estrutura do N8N.
[01:12 - 01:16] Pessoal, vocês viram aqui do curso de instalação pelo Docker,
[01:16 - 01:22] e é importante entender, pessoal, que por aqui é importante que vocês façam o curso de Docker
[01:22 - 01:25] e também façam aqui o curso de instalação avançado do N8N,
[01:26 - 01:27] que é ali através do Docker Swarm,
[01:28 - 01:33] porque ali vocês vão poder manipular mesmo o stack e fazer aqui a escalabilidade dele.
[01:33 - 01:36] Então, ali no curso, a gente viu que eu tenho três serviços do N8N.
[01:36 - 01:40] Eu tenho o editor, eu tenho os webhooks e eu tenho os workers.
[01:41 - 01:45] O editor, pessoal, ele é um cara que tem um papel fundamental no N8N,
[01:46 - 01:50] porque ele vai permitir que você acesse a interface do N8N
[01:50 - 01:52] para poder montar os seus workflows.
[01:52 - 01:57] Assim que chegar uma requisição de um webhook, por exemplo,
[01:58 - 01:59] ele não passa pelo editor.
[02:00 - 02:05] Ele já salva direto no post-gri e depois, quando esse workflow for executado,
[02:05 - 02:08] ele não é executado no webhook, ele é executado no worker.
[02:08 - 02:13] Então, o editor, pessoal, ele vai funcionar basicamente para te dar a interface,
[02:13 - 02:15] não para processar os seus workflows.
[02:15 - 02:17] O seu workflow é processado pelo worker.
[02:18 - 02:22] Mas também é papel do editor trabalhar com o Node Schedule,
[02:23 - 02:25] aquela cron que a gente tem de ficar de tempos em tempos rodando,
[02:26 - 02:30] ela roda, aquele Node roda no Node do editor.
[02:30 - 02:33] E para quem usa o Habit, ou qualquer outro sistema de trigger
[02:33 - 02:36] que é feito através de stream, não é um webhook,
[02:36 - 02:38] ele também roda no editor.
[02:38 - 02:42] Então, quando você roda um Node ali com o Habit, o Habit Trigger,
[02:42 - 02:45] a gente vai ver futuramente no curso aqui sobre o Habit Trigger,
[02:45 - 02:49] ele inicia pelo editor e depois joga o processamento para o worker.
[02:49 - 02:53] Então, é um componente fundamental, pessoal, você ter aqui o editor.
[02:54 - 02:56] Eu não posso rodar o NHN sem ele.
[02:57 - 02:57] Muita gente fala assim,
[02:57 - 03:00] Luiz, eu preciso rodar o NHN, eu posso remover o editor?
[03:01 - 03:02] Não, tem que estar rodando ele,
[03:02 - 03:05] porque ele é parte fundamental do processo do NHN.
[03:06 - 03:08] E também vou ter, pessoal, o webhook.
[03:08 - 03:13] O webhook vai ser o ponto de entrada de informações externas no seu NHN.
[03:14 - 03:17] Praticamente, 90% dos nodes que tem no NHN hoje,
[03:17 - 03:20] eles operam através de algum tipo de webhook.
[03:20 - 03:22] Então, não só o node e o webhook,
[03:22 - 03:24] mas diversos outros nodes ali que são triggers,
[03:25 - 03:28] por detrás ali, eles também têm um webhook.
[03:28 - 03:31] Então, o webhook, pessoal, ele vai receber esse payload,
[03:31 - 03:34] um pedido do Hotmart, um novo lead de um formulário,
[03:35 - 03:36] e você vai poder escalar ele.
[03:36 - 03:38] Já vi aqui no curso como é que você faz para escalar ele.
[03:39 - 03:44] E é interessante entender que a informação chega nesse serviço,
[03:44 - 03:46] eu vou ter um container de webhook rodando,
[03:47 - 03:48] ele chega a informação nele,
[03:49 - 03:51] aquele node, que é o node webhook,
[03:51 - 03:52] roda nesse container,
[03:53 - 03:56] o próximo node já roda no worker.
[03:56 - 03:58] O NHN faz um trabalho ali,
[03:58 - 04:00] ele tem um conceito que se chama de bus,
[04:01 - 04:03] que é uma comunicação entre os serviços.
[04:03 - 04:04] Então, chega no webhook,
[04:04 - 04:06] ele salva no post-gris,
[04:06 - 04:07] ele coloca no Redis,
[04:08 - 04:09] e assim que ele colocar no Redis,
[04:09 - 04:14] o worker vem e puxa essa execução aqui do Redis.
[04:14 - 04:15] Então, é dessa maneira, pessoal,
[04:15 - 04:19] o NHN consegue distribuir melhor o serviço.
[04:19 - 04:20] E é maravilhoso daqui, né?
[04:20 - 04:22] Porque a maioria dos sistemas,
[04:22 - 04:24] eles vão processar tudo num container só.
[04:24 - 04:26] Chega num container, ele roda nele.
[04:26 - 04:28] Aqui não, aqui vai chegar nesse cara,
[04:28 - 04:31] em qualquer réplica que tiver aqui do seu webhook,
[04:32 - 04:34] ele vai salvar no post-gris,
[04:34 - 04:35] vai colocar no Redis,
[04:36 - 04:38] o segundo node em diante,
[04:38 - 04:39] ele já roda no worker.
[04:39 - 04:42] Daqui a pouquinho eu vou mostrar um exemplo prático para vocês,
[04:42 - 04:44] para vocês poderem ver como é que funciona isso daqui, tá?
[04:45 - 04:47] Então, é importante entender esses papéis, pessoal.
[04:48 - 04:50] E o worker, como o nome diz, né?
[04:51 - 04:55] É ele que vai efetivamente processar todinho o seu workflow.
[04:55 - 04:58] Luiz, quer dizer então que eu tenho um workflow com cinco componentes?
[04:59 - 05:01] Um componente é um webhook.
[05:01 - 05:03] Então, esse componente webhook,
[05:03 - 05:06] ele vai rodar nesse container webhook.
[05:06 - 05:08] Assim que passar para o segundo node,
[05:09 - 05:11] que pode ser qualquer outro componente daí,
[05:11 - 05:15] ele vai ser processado pelo container do worker.
[05:15 - 05:16] Luiz, eu tenho um Chrome.
[05:17 - 05:19] O Chrome, o node Chrome, roda no editor.
[05:20 - 05:21] O segundo node depois dele, né?
[05:21 - 05:23] O próximo node depois dele,
[05:23 - 05:24] já vem para o worker.
[05:24 - 05:30] Então, o NETN, pessoal, ele faz trabalho de ficar o tempo inteiro jogando para lá e para cá a execução.
[05:31 - 05:35] E isso aqui é maravilhoso, porque isso aqui vai ajudar muito vocês a escalar melhor o sistema.
[05:35 - 05:38] Ele já foi feito assim, ele já foi desenvolvido assim.
[05:39 - 05:44] E dessa maneira, vocês vão conseguir mesmo trabalhar eles em partes, rodar em provedores diferentes,
[05:44 - 05:46] escalar na horizontal, na vertical.
[05:46 - 05:49] Eu vou falar um pouco com vocês sobre esses assuntos aqui hoje ainda, tá bom?
[05:50 - 05:51] Mas é importante entender essa estrutura, pessoal.
[05:52 - 05:55] Chega uma requisição, começa a executar um workflow,
[05:55 - 05:57] ele salva no post-gris,
[05:57 - 05:59] depois coloca no Redis,
[05:59 - 06:02] e o worker vai vir puxar do Redis essas execuções.
[06:02 - 06:05] O Redis aqui, pessoal, ele faz uma fila.
[06:05 - 06:08] Então, conforme for entrando informações no webhook,
[06:09 - 06:11] ele vai alimentar essa fila no Redis,
[06:11 - 06:12] e a partir dessa fila,
[06:12 - 06:17] ele vai começar a executar para vocês aqui o restante do workflow.
[06:17 - 06:20] Então é muito importante conhecer aqui esse funcionamento, tá bom?

---

## 📄 Transcrição Integral Contínua

Primeira coisa que a gente tem que aprender com o N8N é a arquitetura dele.
O N8N é um sistema totalmente componentizado e ele já foi desenvolvido para ser trabalhado dessa maneira.
Alguns sistemas, pessoal, por exemplo, o WordPress, o Maltic, eles não são nativamente escaláveis.
A gente acaba utilizando muito mais do que o Docker tem para oferecer para a gente para poder escalar alguns sistemas.
O Chatwoot também é assim, o Typebot também é assim.
Eles não possuem internamente componentes para facilitar a nossa vida.
O N8N não, ele já foi pensado dessa maneira.
Eu até brinco, pessoal, aqui nas consultorias que a maior diferença do N8N para o Active Pieces,
que hoje é o maior concorrente open search dele, é que o Active Pieces não é tão flexível na escalabilidade.
O N8N, vocês vão ver aqui nesse curso, que ele tem um montão de parâmetros interessantes ali,
que vocês vão poder trabalhar para poder fazer ele aguentar uma carga enorme.
E aqui, eu tenho esse desenho, onde eu tenho uma representação da estrutura do N8N.
Pessoal, vocês viram aqui do curso de instalação pelo Docker,
e é importante entender, pessoal, que por aqui é importante que vocês façam o curso de Docker
e também façam aqui o curso de instalação avançado do N8N,
que é ali através do Docker Swarm,
porque ali vocês vão poder manipular mesmo o stack e fazer aqui a escalabilidade dele.
Então, ali no curso, a gente viu que eu tenho três serviços do N8N.
Eu tenho o editor, eu tenho os webhooks e eu tenho os workers.
O editor, pessoal, ele é um cara que tem um papel fundamental no N8N,
porque ele vai permitir que você acesse a interface do N8N
para poder montar os seus workflows.
Assim que chegar uma requisição de um webhook, por exemplo,
ele não passa pelo editor.
Ele já salva direto no post-gri e depois, quando esse workflow for executado,
ele não é executado no webhook, ele é executado no worker.
Então, o editor, pessoal, ele vai funcionar basicamente para te dar a interface,
não para processar os seus workflows.
O seu workflow é processado pelo worker.
Mas também é papel do editor trabalhar com o Node Schedule,
aquela cron que a gente tem de ficar de tempos em tempos rodando,
ela roda, aquele Node roda no Node do editor.
E para quem usa o Habit, ou qualquer outro sistema de trigger
que é feito através de stream, não é um webhook,
ele também roda no editor.
Então, quando você roda um Node ali com o Habit, o Habit Trigger,
a gente vai ver futuramente no curso aqui sobre o Habit Trigger,
ele inicia pelo editor e depois joga o processamento para o worker.
Então, é um componente fundamental, pessoal, você ter aqui o editor.
Eu não posso rodar o NHN sem ele.
Muita gente fala assim,
Luiz, eu preciso rodar o NHN, eu posso remover o editor?
Não, tem que estar rodando ele,
porque ele é parte fundamental do processo do NHN.
E também vou ter, pessoal, o webhook.
O webhook vai ser o ponto de entrada de informações externas no seu NHN.
Praticamente, 90% dos nodes que tem no NHN hoje,
eles operam através de algum tipo de webhook.
Então, não só o node e o webhook,
mas diversos outros nodes ali que são triggers,
por detrás ali, eles também têm um webhook.
Então, o webhook, pessoal, ele vai receber esse payload,
um pedido do Hotmart, um novo lead de um formulário,
e você vai poder escalar ele.
Já vi aqui no curso como é que você faz para escalar ele.
E é interessante entender que a informação chega nesse serviço,
eu vou ter um container de webhook rodando,
ele chega a informação nele,
aquele node, que é o node webhook,
roda nesse container,
o próximo node já roda no worker.
O NHN faz um trabalho ali,
ele tem um conceito que se chama de bus,
que é uma comunicação entre os serviços.
Então, chega no webhook,
ele salva no post-gris,
ele coloca no Redis,
e assim que ele colocar no Redis,
o worker vem e puxa essa execução aqui do Redis.
Então, é dessa maneira, pessoal,
o NHN consegue distribuir melhor o serviço.
E é maravilhoso daqui, né?
Porque a maioria dos sistemas,
eles vão processar tudo num container só.
Chega num container, ele roda nele.
Aqui não, aqui vai chegar nesse cara,
em qualquer réplica que tiver aqui do seu webhook,
ele vai salvar no post-gris,
vai colocar no Redis,
o segundo node em diante,
ele já roda no worker.
Daqui a pouquinho eu vou mostrar um exemplo prático para vocês,
para vocês poderem ver como é que funciona isso daqui, tá?
Então, é importante entender esses papéis, pessoal.
E o worker, como o nome diz, né?
É ele que vai efetivamente processar todinho o seu workflow.
Luiz, quer dizer então que eu tenho um workflow com cinco componentes?
Um componente é um webhook.
Então, esse componente webhook,
ele vai rodar nesse container webhook.
Assim que passar para o segundo node,
que pode ser qualquer outro componente daí,
ele vai ser processado pelo container do worker.
Luiz, eu tenho um Chrome.
O Chrome, o node Chrome, roda no editor.
O segundo node depois dele, né?
O próximo node depois dele,
já vem para o worker.
Então, o NETN, pessoal, ele faz trabalho de ficar o tempo inteiro jogando para lá e para cá a execução.
E isso aqui é maravilhoso, porque isso aqui vai ajudar muito vocês a escalar melhor o sistema.
Ele já foi feito assim, ele já foi desenvolvido assim.
E dessa maneira, vocês vão conseguir mesmo trabalhar eles em partes, rodar em provedores diferentes,
escalar na horizontal, na vertical.
Eu vou falar um pouco com vocês sobre esses assuntos aqui hoje ainda, tá bom?
Mas é importante entender essa estrutura, pessoal.
Chega uma requisição, começa a executar um workflow,
ele salva no post-gris,
depois coloca no Redis,
e o worker vai vir puxar do Redis essas execuções.
O Redis aqui, pessoal, ele faz uma fila.
Então, conforme for entrando informações no webhook,
ele vai alimentar essa fila no Redis,
e a partir dessa fila,
ele vai começar a executar para vocês aqui o restante do workflow.
Então é muito importante conhecer aqui esse funcionamento, tá bom?
