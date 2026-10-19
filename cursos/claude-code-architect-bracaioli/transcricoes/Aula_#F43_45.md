---
tipo: transcricao-aula
curso: Claude Code Architect
especialista: Bruno Bracaioli
modulo: "08. Módulo 4 - Arquitetura de Software, Stacks e Projetos que iremos construir"
tag: "#F43"
message_id: 45
duracao_minutos: 20.2
tamanho_mb: 277.65
atualizado: 2026-10-19
---

# #F43 01ARQU~1

- **Curso:** [[cursos/claude-code-architect-bracaioli/CURSO|Claude Code Architect (Bruno Bracaioli)]]
- **Módulo:** `08. Módulo 4 - Arquitetura de Software, Stacks e Projetos que iremos construir`
- **Duração:** `20.2 min` | **Tamanho do Arquivo Original:** `277.65 MB`
- **Cérebro de Referência:** [[cerebros_referencias/Bruno_Bracaioli/PERFIL_E_FRAMEWORKS|Dossiê Bruno Bracaioli]]
- **Voltar ao Índice:** [[cursos/claude-code-architect-bracaioli/00_INDICE_CLAUDE_CODE_ARCHITECT|Índice de Aulas]]

---

## ⏱️ Transcrição Detalhada com Carimbos de Tempo

[00:00 - 00:08] Fala pessoal, bem-vindos a mais uma aula aqui do nosso treinamento e na aula de hoje nós vamos falar sobre um tema que é a minha especialidade, que é arquitetura de software.
[00:09 - 00:22] Então, eu já trabalho há muitos anos, há 10 anos como arquiteto de software, me especializei nisso, além de cibersegurança também e data science e, por curiosidade, eu vim do data science e depois acabei indo para a arquitetura de software.
[00:23 - 00:34] Basicamente, a arquitetura de software, ela tem que responder uma pergunta que ela tem que ser feita no início do desenvolvimento do projeto, tá?
[00:34 - 00:50] Então, geralmente, quando a gente começa a estudar sobre a arquitetura de software, as soluções que tem no mercado, o que a gente pode utilizar e tudo mais, a gente acaba falando, nossa, talvez a gente possa cometer o equívoco de achar que a gente tem que construir a melhor tecnologia,
[00:50 - 01:06] a melhor estaque, os melhores serviços, a melhor plataforma, enfim, às vezes, né, você quer tudo que tem de melhor no mercado e acaba que você acaba, essas decisões acabam prejudicando o negócio e o andamento da operação.
[01:07 - 01:17] Então, o dev ops, ou melhor, a arquitetura de software, ela tem que ser uma aliada do negócio, ela tem que potencializar o negócio e não atrapalhar, tá?
[01:17 - 01:31] Um exemplo que acontece, né, às vezes você já trabalhou em outras empresas, em multinacional ou, né, empresas que sejam até de software house ou uma empresa de qualquer segmento,
[01:31 - 01:40] e aí, do nada, a empresa utilizava um sistema X e da noite para o dia passa a utilizar o sistema Y, que é totalmente diferente.
[01:41 - 01:48] E aí você tem uma curva de aprendizado gigantesca, você já tinha se habituado a utilizar aquela plataforma, aquele sistema,
[01:49 - 01:59] e aí você, do nada, tem que se adaptar de novo, você vai cometer erros, enfim, familiaridade, vai levar um tempo para você aprender e pegar para a equipe, principalmente, pegar aquilo.
[01:59 - 02:12] Então, você, e muitas das vezes foi uma decisão de mudança de arquitetura de software, lá de alguém, da empresa, que ao invés de ajudar, acabou atrapalhando.
[02:13 - 02:21] Claro, aí você pode perguntar, então, nunca a gente vai trocar uma arquitetura quando ela está em produção, quando já tem uma empresa ali em funcionamento?
[02:22 - 02:26] Claro que você pode trocar sim, e às vezes existem motivos para isso.
[02:26 - 02:32] Por exemplo, a empresa, ela cresce muito do nada, então ela tem um boom, ela viraliza, e geralmente acontece com startup.
[02:33 - 02:41] A startup está lá, está começando a crescer, e do nada, do nada não, mas enfim, em um curto período ela acaba recebendo bastante investimento,
[02:41 - 02:50] e com isso ela tem que migrar para uma estrutura que comporte o tamanho e o porte que ela vai ter dali para frente,
[02:51 - 02:57] ou, ao contrário, igual eu também estava citando, a empresa ela viraliza, né, da noite para o dia você cria um SaaS,
[02:57 - 02:59] e da noite para o dia aquilo viraliza.
[02:59 - 03:05] Um influencer, igual já ouviu dizer, um influencer na Índia grava um vídeo utilizando, lá mostrando, e pronto.
[03:05 - 03:08] Você tem, você sai de mil, de três mil usuários para trinta mil.
[03:08 - 03:16] Então, se você não desenhar, não pensar nesses cenários durante, antes de você desenvolver, você pode ter problema, tá?
[03:17 - 03:25] E aí, nesse caso, por exemplo, você, só para adiantar, eu vou entrar mais em detalhes sobre essas plataformas,
[03:25 - 03:27] os tipos de arquitetura que a gente pode utilizar, frameworks,
[03:27 - 03:38] mas você, a maioria dessas soluções, você tem opções de, aliás, você deve escolher opções que sejam, que escalem, né, escalem automaticamente, tá?
[03:39 - 03:40] Então, tem várias versões.
[03:40 - 03:45] Porém, é claro, você tem que entender qual é o objetivo do negócio, o que que você, naquele momento,
[03:46 - 03:51] qual a familiaridade que você tem com aquela tecnologia, porque isso vai interferir também.
[03:52 - 03:58] Então, são vários fatores que você tem que observar quando você vai escolher uma tecnologia, uma stack, né, que a gente chama,
[03:58 - 04:02] para potencializar o negócio e não ser um empecilho, tá?
[04:02 - 04:08] O arquiteto de software, ele não é aquele que fica numa cadeira lá no trono e fala assim,
[04:08 - 04:09] ah, vai ser isso e pronto.
[04:09 - 04:14] Ele vai, eu quero, pega o que tem de top no mercado e é isso, vai ser isso que vai acontecer.
[04:14 - 04:19] Não, o arquiteto de software, ele tem que estar próximo do negócio, ele tem que entender o momento,
[04:19 - 04:25] ver quais são as especialidades, as especialidades da equipe e a pensar o melhor caminho
[04:25 - 04:28] que tenha o menor prejuízo o cover de aprendizado ali.
[04:29 - 04:32] Então, vamos lá, falando aqui da nossa apresentação.
[04:33 - 04:38] Quando você vai iniciar um projeto, você não tem que perguntar qual a melhor stack, tá?
[04:38 - 04:41] Não tem que falar qual que que tem de melhor no mercado, não.
[04:41 - 04:46] Você tem que pensar em qual é a melhor stack para o momento da empresa e os objetivos do negócio.
[04:47 - 04:51] Então, igual eu falei, eu já acho que já citei de exemplo a Gitmon,
[04:52 - 04:57] que é a empresa que eu, é uma startup que eu tô, que eu criei de gamificação para desenvolvedores,
[04:58 - 04:59] conecta com o GitHub.
[05:00 - 05:02] E, pô, eu escolhi tecnologias, né?
[05:02 - 05:04] Nessa análise eu poderia ter criado.
[05:04 - 05:07] Igual eu já tenho outras soluções que eu também desenvolvo,
[05:07 - 05:10] que usam o Google Cloud Platform com microservices,
[05:11 - 05:16] com o Google Tasks, com o Cloud Scheduler,
[05:16 - 05:21] que vai ali e trabalha junto com o Task, com o Cloud Tasks para agendar tarefas,
[05:21 - 05:21] coisas do tipo.
[05:22 - 05:25] Banco de dados lá, postgres, banco de dados vetorial,
[05:26 - 05:27] já preparada para RAG, os caramba.
[05:28 - 05:31] Mas, porque essa operação, ela precisa disso.
[05:31 - 05:32] Segurança, tudo, enfim.
[05:33 - 05:36] Essa do Gitmon, cara, eu queria um projeto simples.
[05:36 - 05:37] Eu queria, não, eu quero...
[05:37 - 05:39] Simples, porém, seguro e eficiente.
[05:39 - 05:43] Claro, sem abrir mão dessas características.
[05:44 - 05:48] Mas, eu queria, não, eu quero focar no desenvolvimento do negócio,
[05:48 - 05:51] no core ali, que é a jogabilidade, a gamificação,
[05:51 - 05:53] a questão de coleta e análise dos dados,
[05:53 - 05:55] que é onde está o ouro da operação.
[05:56 - 06:03] E, com isso, eu decidi escolher plataformas de empresas terceiras
[06:03 - 06:06] que possam tirar esse peso operacional
[06:06 - 06:11] de eu cuidar de uma infraestrutura que seria como o GCP,
[06:12 - 06:13] que é o Google Cloud Platform,
[06:13 - 06:15] ou, então, a AWS também tem outras...
[06:15 - 06:18] Oracle, enfim, tem várias opções no mercado.
[06:18 - 06:21] Então, eu escolhi Supabase, que é banco de dados,
[06:21 - 06:23] que, inclusive, é a estrutura que eu recomendo para você.
[06:23 - 06:26] Pô, tem uma ideia de startup, que, como eu começo,
[06:26 - 06:27] Supabase, banco de dados,
[06:28 - 06:31] Verso, para você colocar o seu back-end,
[06:31 - 06:32] às vezes até o front-end junto,
[06:33 - 06:34] lá do...
[06:34 - 06:36] para você colocar como servidor,
[06:37 - 06:40] e Upstash para a cache.
[06:40 - 06:42] Por quê essas três, essa trinca?
[06:42 - 06:44] Porque todos eles têm planos gratuitos
[06:44 - 06:46] que são bem generosos.
[06:46 - 06:48] Então, pô, você está com a ideia de startup,
[06:48 - 06:50] você tem que validar, ver se vai ter tração e etc.
[06:50 - 06:53] Você não quer investir muito tempo e nem muito dinheiro naquilo,
[06:53 - 06:54] naquele momento.
[06:54 - 06:56] Só se você, nos testes iniciais,
[06:56 - 06:59] vê que tem um apelo, que tem mercado para aquilo.
[07:00 - 07:01] Então, é por isso.
[07:02 - 07:05] E, resumindo, a arquitetura não pode travar o business.
[07:05 - 07:06] Ela deve potencializar.
[07:07 - 07:09] E aí, critérios que você tem que levar
[07:09 - 07:10] para você tomar a decisão.
[07:11 - 07:12] Tempo de desenvolvimento disponível.
[07:12 - 07:14] Então, pô, às vezes você trabalha
[07:14 - 07:16] numa empresa durante o dia
[07:16 - 07:19] e à noite você quer desenvolver o seu próprio negócio.
[07:19 - 07:20] Então, às vezes você não vai ter tempo
[07:20 - 07:22] de começar, por exemplo,
[07:22 - 07:23] fazer um curso agora de AWS,
[07:23 - 07:24] arquiteto AWS.
[07:24 - 07:25] Pronto.
[07:25 - 07:27] Pô, é um mundo.
[07:27 - 07:29] A AWS é um mundo gigantesco, tá?
[07:30 - 07:32] Ou até de Google Cloud Platform,
[07:32 - 07:33] que também é outro mundo gigantesco.
[07:34 - 07:36] Mas você precisa também entender
[07:36 - 07:39] familiaridade da equipe com a stack, né?
[07:39 - 07:41] Com a tecnologia, com aquele sistema.
[07:43 - 07:45] Manutenção e gerenciamento da estrutura.
[07:45 - 07:48] Pô, você, principalmente o Dev Solo, né?
[07:48 - 07:50] Que é o cara que está ali e vai desenvolver tudo.
[07:51 - 07:53] Cara, às vezes, dependendo da tecnologia
[07:53 - 07:54] que você escolher,
[07:54 - 07:56] você vai precisar ter uma equipe
[07:56 - 07:57] só para gerenciar aquilo, tá?
[07:57 - 07:59] Então, depende do momento que você está.
[08:00 - 08:02] Compliance e lei de proteção de dados.
[08:02 - 08:03] Isso acontece, por exemplo,
[08:03 - 08:04] a Europa, se eu não me engano,
[08:04 - 08:07] já desenvolveu aplicação que tinha...
[08:07 - 08:07] Que também...
[08:07 - 08:09] Que a gente teve que criar lá.
[08:10 - 08:10] Que era o público.
[08:11 - 08:14] Também começou a ter usuários europeus.
[08:15 - 08:16] E aí a gente teve que criar
[08:16 - 08:18] um banco de dados lá só
[08:18 - 08:19] para que ele...
[08:19 - 08:22] Que não podia sair a legislação lá da Europa
[08:22 - 08:25] diz que os dados não podem sair de lá.
[08:25 - 08:27] Embora que isso seja praticamente quase impossível,
[08:28 - 08:30] mas você tem que ter ali o banco de dados lá.
[08:31 - 08:33] Tem que ter algumas regras.
[08:33 - 08:35] Enfim, basicamente, esse é o principal.
[08:35 - 08:36] Os dados têm que ficar na Europa.
[08:37 - 08:38] Está na Europa, tem que ficar na Europa.
[08:38 - 08:40] Então, a gente teve que criar um...
[08:40 - 08:43] Na verdade, a gente replicou, né?
[08:43 - 08:44] Um servidor lá
[08:44 - 08:46] e o banco de dados lá também.
[08:47 - 08:48] Então...
[08:48 - 08:49] Mas são características, né?
[08:50 - 08:53] Depende do que você está ali, está criando.
[08:54 - 08:56] Mas eu tenho também a TVP por causa da internet.
[08:57 - 08:58] Tenho projetos que cliente acessa da Europa
[08:58 - 08:59] e, pô...
[08:59 - 09:01] Ele que quiser acessar, não é eu
[09:01 - 09:04] que estou divulgando e mandando marketing para lá.
[09:05 - 09:05] Então...
[09:05 - 09:07] Mas, enfim, é sempre bom você pesquisar
[09:07 - 09:09] quem é o seu público-alvo
[09:09 - 09:11] para você ver se a região onde aquele público-alvo está
[09:11 - 09:16] ele acaba tendo regras específicas
[09:16 - 09:18] que você vai ter que respeitar, né?
[09:18 - 09:18] O compliance.
[09:19 - 09:20] E só de curiosidade, se não me engano,
[09:20 - 09:22] o servidor ficava na Bélgica.
[09:22 - 09:22] Tá?
[09:22 - 09:23] Então...
[09:23 - 09:25] E a gente tinha uma Bélgica e um São Paulo.
[09:26 - 09:27] Tivemos que ter.
[09:28 - 09:28] E...
[09:28 - 09:29] Beleza.
[09:29 - 09:32] E aí, temos aqui alguns tipos de infraestrutura, tá?
[09:32 - 09:34] Então, desde a mais complexa
[09:34 - 09:36] até as mais tranquilas, né?
[09:36 - 09:37] De você escolher.
[09:37 - 09:40] Por exemplo, temos esse SaaS, né?
[09:40 - 09:42] Que é Software as a Service.
[09:42 - 09:43] Então, você contrata ali,
[09:43 - 09:45] paga uma assinatura para o Superbase,
[09:45 - 09:46] para o Stripe, para o...
[09:46 - 09:47] Para o...
[09:47 - 09:49] Enfim, para essa outra plataforma.
[09:49 - 09:53] E você, pagando essa mensalidade,
[09:54 - 09:55] você contrata os serviços deles
[09:55 - 09:58] para cuidar de determinada parte do seu projeto.
[09:58 - 09:59] Meta de pagamento,
[10:00 - 10:01] autentificação,
[10:01 - 10:02] banco de dados.
[10:02 - 10:03] Superbase, ele consegue fazer autentificação
[10:03 - 10:04] e banco de dados junto.
[10:04 - 10:08] Então, é muito bom para você ter no seu projeto.
[10:09 - 10:10] Pass, né?
[10:10 - 10:12] Pass, que é Platform as a Service.
[10:12 - 10:14] Então, você usar...
[10:14 - 10:16] Você sobe o código, por exemplo,
[10:16 - 10:17] lá na Versa, o Cloud Run,
[10:18 - 10:19] que é do...
[10:19 - 10:20] Que é do Google Cloud Plataform.
[10:21 - 10:22] Você tem o Fly.io,
[10:22 - 10:23] que é como se fosse uma VM, né?
[10:23 - 10:24] Que você consegue utilizar.
[10:24 - 10:26] Inclusive, a gente vai utilizar lá no...
[10:26 - 10:27] Do Facebook, no projeto Facebook.
[10:28 - 10:29] Poderíamos usar Cloud Run,
[10:29 - 10:30] poderíamos usar Versa,
[10:30 - 10:31] mas por quê?
[10:31 - 10:32] Versa não, nesse caso.
[10:33 - 10:34] Aliás, a gente vai usar Versa
[10:34 - 10:35] para...
[10:35 - 10:36] Para o front-end,
[10:36 - 10:37] mas no...
[10:37 - 10:38] Que poderia ser qualquer outra tecnologia.
[10:39 - 10:40] Mas a gente...
[10:40 - 10:41] Para uma familiaridade minha,
[10:42 - 10:42] eu preferi Versa.
[10:43 - 10:44] E o Fly.io...
[10:44 - 10:46] O Fly.io é uma tecnologia que eu não usei.
[10:46 - 10:47] Só que eu pesquisei,
[10:48 - 10:49] dentre as opções disponíveis,
[10:49 - 10:50] lá tínhamos o Google Cloud Plataform,
[10:51 - 10:52] temos de máquina virtual, né?
[10:52 - 10:53] Tínhamos Oracle
[10:53 - 10:55] e tínhamos também a...
[10:55 - 10:56] Lá da AWS.
[10:57 - 10:58] Porém, a...
[10:58 - 10:59] Cara,
[10:59 - 11:01] Eu fiz ontem a configuração da AWS,
[11:01 - 11:02] consegui fazer tal,
[11:02 - 11:03] que a minha especialidade,
[11:04 - 11:04] na verdade,
[11:04 - 11:05] é a Google Cloud Plataform, né?
[11:05 - 11:06] Que eu sou parceiro do Google.
[11:07 - 11:08] Mas eu fiz lá,
[11:08 - 11:08] só que, pô,
[11:08 - 11:09] para eu gravar a aula daquilo,
[11:09 - 11:10] ia ser muito difícil,
[11:10 - 11:11] ia dar muito...
[11:11 - 11:12] Provavelmente vocês iam ter muito erro lá
[11:12 - 11:13] que ia ter que ajustar.
[11:13 - 11:14] Então, Fly.io,
[11:15 - 11:16] a gente vai criar lá
[11:16 - 11:17] um container Docker pronto
[11:17 - 11:18] e enviado
[11:18 - 11:19] para vocês vão ver na prática.
[11:19 - 11:20] E IaaS,
[11:20 - 11:22] que é Infra as a Service.
[11:22 - 11:23] Então, infraestrutura como serviço.
[11:24 - 11:25] E aí é onde você tem
[11:25 - 11:27] a maior capacidade
[11:27 - 11:29] de você...
[11:29 - 11:30] De controle.
[11:30 - 11:31] Então, você consegue ter
[11:31 - 11:32] um controle muito grande
[11:32 - 11:33] daquilo que você...
[11:33 - 11:34] Isso é outra questão
[11:34 - 11:35] que a gente tem que levar
[11:35 - 11:35] em consideração
[11:35 - 11:37] quando a gente vai escolher
[11:37 - 11:38] a arquitetura de software,
[11:38 - 11:41] que é o quão controle
[11:41 - 11:42] você quer ter sobre aquilo.
[11:43 - 11:43] Então...
[11:43 - 11:44] E personalização também.
[11:44 - 11:46] Então, com IaaS, né?
[11:46 - 11:48] Que é Infra as a Service,
[11:49 - 11:50] você consegue ter
[11:50 - 11:52] uma personalização muito grande.
[11:52 - 11:54] Você consegue exatamente
[11:54 - 11:54] desenvolver aquilo
[11:54 - 11:56] para a sua necessidade.
[11:56 - 11:57] Tem vários tipos de máquina,
[11:57 - 11:58] vários tipos ali
[11:58 - 11:59] de configuração,
[11:59 - 12:00] tamanho de banco de dados.
[12:00 - 12:01] Tudo isso você pode escolher ali.
[12:03 - 12:03] Enquanto que,
[12:04 - 12:04] geralmente,
[12:04 - 12:06] a plataforma as a Service
[12:06 - 12:08] e software as a Service,
[12:08 - 12:09] você vai ter que meio que depender
[12:09 - 12:11] das regras
[12:11 - 12:12] e das opções
[12:12 - 12:14] que aquele terceiro
[12:14 - 12:14] gera para você.
[12:15 - 12:15] Então,
[12:16 - 12:17] tem ali essa questão,
[12:17 - 12:17] mas,
[12:17 - 12:18] como eu disse,
[12:18 - 12:19] depende muito
[12:19 - 12:20] do momento que você está.
[12:20 - 12:20] E,
[12:21 - 12:21] muitas das vezes,
[12:21 - 12:22] inclusive,
[12:22 - 12:24] você vai ter um misto delas, né?
[12:24 - 12:24] Geralmente,
[12:24 - 12:26] a maior parte das empresas,
[12:26 - 12:27] ela não tem só
[12:27 - 12:28] Infra as a Service,
[12:29 - 12:30] plataformas as a Service
[12:30 - 12:31] ou software as a Service.
[12:31 - 12:32] Geralmente,
[12:32 - 12:33] as empresas misturam isso.
[12:33 - 12:34] Então,
[12:34 - 12:34] o mais comum é,
[12:34 - 12:35] às vezes,
[12:35 - 12:36] a empresa é gigante,
[12:36 - 12:38] ela tem Infra as a Service,
[12:38 - 12:38] né?
[12:38 - 12:39] Usa,
[12:39 - 12:39] às vezes,
[12:39 - 12:40] tem multi-tecnologia,
[12:40 - 12:41] arquitetura multi-cloud,
[12:42 - 12:43] às vezes,
[12:43 - 12:44] por redundância,
[12:44 - 12:45] para ter uma questão de segurança
[12:45 - 12:45] ou, às vezes,
[12:46 - 12:47] por motivos próprios dele,
[12:47 - 12:48] até por compliance também.
[12:48 - 12:49] Como eu falei,
[12:49 - 12:50] você precisa ter um servidor
[12:50 - 12:51] no determinado local,
[12:51 - 12:52] um banco de dados lá.
[12:53 - 12:53] Mas,
[12:53 - 12:54] geralmente,
[12:54 - 12:54] então,
[12:54 - 12:55] só para vocês entenderem,
[12:55 - 12:57] o multi-cloud é quando você tem uma,
[12:57 - 12:58] você faz uma opção,
[12:58 - 12:59] você faz uma escolha,
[12:59 - 13:00] uma decisão
[13:00 - 13:01] de,
[13:01 - 13:01] consciente,
[13:01 - 13:04] de você ter diferentes nuvens,
[13:04 - 13:05] né?
[13:05 - 13:05] Para,
[13:05 - 13:06] para o seu negócio.
[13:06 - 13:08] Você escolhe utilizar
[13:08 - 13:08] a Cloud Run,
[13:08 - 13:10] que é da Google Cloud Platform,
[13:10 - 13:13] com a AWS EC2,
[13:13 - 13:14] que é ali também
[13:14 - 13:16] uma máquina virtual,
[13:16 - 13:17] se não me engano.
[13:17 - 13:17] Então,
[13:18 - 13:19] você faz uma decisão ali
[13:19 - 13:20] e aí,
[13:20 - 13:20] geralmente,
[13:20 - 13:20] os motivos,
[13:20 - 13:21] como eu falei,
[13:21 - 13:22] você quer aproveitar
[13:22 - 13:23] as melhores,
[13:23 - 13:25] as melhores capacidades
[13:25 - 13:26] de cada uma
[13:26 - 13:26] dessas,
[13:27 - 13:28] desses fornecedores
[13:28 - 13:28] ou,
[13:29 - 13:29] às vezes,
[13:29 - 13:30] é para redundância,
[13:30 - 13:31] para você também
[13:31 - 13:33] não ficar muito preso
[13:33 - 13:34] àquele fornecedor
[13:34 - 13:35] caso dê algum problema.
[13:35 - 13:35] Então,
[13:35 - 13:36] imagina,
[13:36 - 13:37] o sistema do sem parar
[13:37 - 13:37] não pode,
[13:38 - 13:38] do nada,
[13:38 - 13:38] um dia,
[13:38 - 13:39] ficar fora do ar.
[13:39 - 13:39] Então,
[13:39 - 13:40] ele tem que ter um sistema
[13:40 - 13:42] de redundância bem forte,
[13:42 - 13:42] bem capaz ali
[13:42 - 13:43] para caso aconteça
[13:43 - 13:44] alguma coisa,
[13:44 - 13:45] ele tenha ali
[13:45 - 13:46] um backup
[13:46 - 13:47] para que ele continue
[13:47 - 13:48] funcionando.
[13:48 - 13:48] Então,
[13:48 - 13:49] tem essa questão
[13:49 - 13:50] também.
[13:51 - 13:52] Aqui temos
[13:52 - 13:54] uma stack
[13:54 - 13:54] que eu recomendo
[13:54 - 13:55] para MVP,
[13:56 - 13:56] tá?
[13:56 - 13:56] Então,
[13:56 - 13:57] stack,
[13:57 - 13:57] lembra,
[13:57 - 13:58] tecnologia ali,
[13:58 - 13:59] tudo que a gente vai utilizar,
[14:00 - 14:00] MVP,
[14:00 - 14:01] mínimo produto viável.
[14:01 - 14:02] Então,
[14:02 - 14:02] digamos,
[14:02 - 14:03] você está começando hoje,
[14:03 - 14:04] eu quero desenvolver um projeto,
[14:04 - 14:04] tá?
[14:05 - 14:05] Essa é uma stack
[14:05 - 14:06] que eu uso bastante,
[14:06 - 14:07] é um combo
[14:07 - 14:08] que eu gosto muito,
[14:08 - 14:09] que é Verso,
[14:09 - 14:09] front-end,
[14:09 - 14:10] API,
[14:10 - 14:10] back-end,
[14:11 - 14:13] Supabase para banco de dados,
[14:13 - 14:16] Upstash para cache e Fly.io,
[14:16 - 14:19] caso você precise de uma máquina virtual,
[14:19 - 14:19] workers,
[14:19 - 14:20] enfim,
[14:20 - 14:26] para que você consiga ter combinação melhor dos mundos e com custo baixíssimo.
[14:26 - 14:27] Então,
[14:27 - 14:29] essa é uma stack que eu recomendo.
[14:29 - 14:30] E aí,
[14:30 - 14:30] está monolito,
[14:31 - 14:31] tá?
[14:31 - 14:31] Então,
[14:31 - 14:32] monolito é você,
[14:32 - 14:32] pô,
[14:33 - 14:34] desenvolver ali o back-end,
[14:34 - 14:35] front-end,
[14:35 - 14:37] às vezes você vai manter sempre no mesmo repositório
[14:37 - 14:40] e também vai utilizar,
[14:40 - 14:42] vai subir tudo junto lá na Verso
[14:42 - 14:42] e, pô,
[14:42 - 14:43] a questão é,
[14:43 - 14:45] precisa colocar no mercado para a gente validar,
[14:45 - 14:45] testar,
[14:45 - 14:47] depois a gente começa a migrar.
[14:47 - 14:50] Claro que você pode fazer esse monolito,
[14:51 - 14:53] tem um termo lá que eu não lembro exatamente o nome,
[14:53 - 14:58] mas que você já desenha ele como algo monolítico, né?
[14:58 - 14:59] Que é tudo junto,
[14:59 - 15:02] só que utilizando ali domains, né?
[15:02 - 15:03] Uma configuração para domínios
[15:03 - 15:05] e vertical slice
[15:05 - 15:06] para que você possa,
[15:06 - 15:07] eventualmente,
[15:07 - 15:09] migrar para microservice
[15:09 - 15:13] de uma forma muito mais otimizada, tá?
[15:13 - 15:13] Então,
[15:13 - 15:14] tem essas questões.
[15:15 - 15:15] E,
[15:15 - 15:17] recomendo que caso vocês queiram se aprofundar nisso,
[15:18 - 15:19] eu estou falando vários termos,
[15:19 - 15:20] mas que, pô,
[15:20 - 15:21] utiliza a inteligência artificial,
[15:22 - 15:23] a integração que essa plataforma aqui tem
[15:23 - 15:25] com o MCP lá do cloud,
[15:26 - 15:26] então,
[15:26 - 15:27] você pode,
[15:27 - 15:29] provavelmente vai ter uma aula aí
[15:29 - 15:30] ensinando você fazer essa conexão
[15:30 - 15:31] e aí,
[15:32 - 15:32] você pode,
[15:32 - 15:33] pô,
[15:33 - 15:33] cara,
[15:33 - 15:34] quero me aprofundar nisso,
[15:35 - 15:35] gostei bastante,
[15:35 - 15:36] enfim,
[15:36 - 15:38] é que é uma pós-graduação, né?
[15:38 - 15:39] Então,
[15:39 - 15:39] não tem como
[15:39 - 15:41] em uma aula,
[15:41 - 15:41] em uma aula,
[15:41 - 15:43] eu já te passar tudo com o conteúdo.
[15:44 - 15:44] Mas,
[15:44 - 15:45] aqui,
[15:45 - 15:45] então,
[15:46 - 15:48] você tem essa opção,
[15:48 - 15:48] essa,
[15:49 - 15:50] que eu recomendo,
[15:50 - 15:50] que eu utilizo
[15:50 - 15:51] para os meus produtos
[15:51 - 15:53] que eu estou testando,
[15:53 - 15:53] então,
[15:54 - 15:54] é bem legal.
[15:55 - 15:55] E temos
[15:55 - 15:56] Stack Enterprise,
[15:57 - 15:58] essa aqui é só uma opção,
[15:58 - 15:58] tem várias outras
[15:58 - 15:59] que você pode utilizar,
[16:00 - 16:00] mas pode utilizar,
[16:01 - 16:02] o que eu gosto bastante,
[16:02 - 16:04] que os produtos que eu tenho,
[16:04 - 16:04] que são Enterprise,
[16:04 - 16:06] que tem milhares de acessos,
[16:06 - 16:06] etc.,
[16:06 - 16:08] eu uso o Cloud Code,
[16:08 - 16:09] o Cloud Code,
[16:09 - 16:10] o Google Cloud Platform,
[16:11 - 16:11] então,
[16:11 - 16:13] principalmente utilizando o Cloud Run,
[16:13 - 16:14] porque ele é serverless,
[16:14 - 16:15] serverless,
[16:15 - 16:17] significa que ele escala a zero,
[16:17 - 16:18] que significa que ele,
[16:19 - 16:20] se ele não está sendo utilizado,
[16:20 - 16:21] ele dorme,
[16:21 - 16:22] digamos assim,
[16:22 - 16:24] para que você pague apenas
[16:24 - 16:26] pelo tempo dele ativo,
[16:26 - 16:26] então,
[16:26 - 16:26] isso é muito bom,
[16:27 - 16:27] é claro,
[16:27 - 16:29] você consegue no Cloud Run,
[16:29 - 16:30] deixar uma instância sempre ligada,
[16:30 - 16:31] caso você queira,
[16:31 - 16:31] mas aí,
[16:32 - 16:35] raramente você tem essa necessidade,
[16:35 - 16:38] quando você escolhe uma tecnologia serverless,
[16:38 - 16:39] você justamente quer essa questão
[16:39 - 16:40] de só pagar pelo uso.
[16:41 - 16:41] Cloud SQL,
[16:42 - 16:43] Cloud Tasks,
[16:43 - 16:43] PubSub,
[16:43 - 16:44] enfim,
[16:44 - 16:44] você tem,
[16:44 - 16:46] você consegue tudo ali dentro,
[16:46 - 16:49] para balançador de carga,
[16:49 - 16:50] você consegue tudo dentro do Cloud,
[16:51 - 16:53] do Google Cloud Platform.
[16:53 - 16:54] A AWS também,
[16:54 - 16:56] que não é a minha especialidade,
[16:56 - 16:58] mas eu já dei uma olhada lá,
[16:58 - 16:58] então,
[16:58 - 16:58] ele tem,
[16:58 - 17:00] tem banco de imagens,
[17:01 - 17:01] que se não me engano,
[17:01 - 17:01] é o,
[17:02 - 17:03] acho que é S3,
[17:03 - 17:03] que eles chamam,
[17:04 - 17:05] tem a OEC2,
[17:06 - 17:06] que é tipo uma,
[17:06 - 17:07] como se fosse uma máquina virtual,
[17:08 - 17:09] tem também,
[17:10 - 17:11] ontem,
[17:11 - 17:12] LightSail,
[17:12 - 17:12] tem,
[17:12 - 17:12] pô,
[17:12 - 17:14] tem muita coisa lá,
[17:14 - 17:14] que você pode utilizar,
[17:15 - 17:16] Azure,
[17:16 - 17:16] prática,
[17:16 - 17:18] eu confesso que eu nunca entrei,
[17:18 - 17:18] tá,
[17:18 - 17:18] então,
[17:18 - 17:20] eu não vou citar os nomes dos sistemas
[17:20 - 17:20] que tem lá,
[17:21 - 17:21] mas,
[17:21 - 17:21] com certeza,
[17:22 - 17:22] tem,
[17:22 - 17:23] sempre tem o equivalente,
[17:24 - 17:24] ADR,
[17:24 - 17:25] ADR é um negócio interessante,
[17:26 - 17:26] ADR,
[17:27 - 17:27] você,
[17:28 - 17:28] significa,
[17:28 - 17:29] na verdade,
[17:29 - 17:29] é uma,
[17:29 - 17:31] é uma metodologia,
[17:31 - 17:32] onde você,
[17:32 - 17:35] você implementa arquitetura,
[17:35 - 17:36] decisões de arquitetura,
[17:37 - 17:37] ou melhor,
[17:37 - 17:39] registros de decisões de arquitetura,
[17:39 - 17:40] então,
[17:40 - 17:41] quando você vai iniciar um projeto,
[17:41 - 17:42] você fala,
[17:42 - 17:42] pô,
[17:42 - 17:43] eu vou escolher a stack,
[17:44 - 17:45] XYZ,
[17:45 - 17:46] por que que eu escolhi,
[17:46 - 17:48] por que que aquilo é melhor do que esse,
[17:49 - 17:50] por que que naquele momento,
[17:50 - 17:50] enfim,
[17:50 - 17:52] você tem que ter essa decisão,
[17:52 - 17:55] e é importante para que você deixe isso registrado,
[17:55 - 17:57] e utilize o formato de markdown,
[17:57 - 17:58] que é .md,
[17:59 - 17:59] então,
[17:59 - 18:01] eu coloco esse documento lá em docs,
[18:02 - 18:02] então,
[18:02 - 18:02] decisões,
[18:03 - 18:04] isso é muito relevante,
[18:04 - 18:04] para, por exemplo,
[18:04 - 18:06] você começa a desenvolver lá,
[18:06 - 18:06] e você acaba,
[18:07 - 18:08] encontro um investidor,
[18:08 - 18:09] e ele vai querer saber,
[18:09 - 18:11] por que que foi feita a tal escolha,
[18:12 - 18:15] e todas as outras documentações,
[18:15 - 18:16] que a gente já falou antes,
[18:16 - 18:16] então,
[18:17 - 18:17] e,
[18:17 - 18:19] o Terraform,
[18:19 - 18:20] que ele é muito bom,
[18:20 - 18:20] para você,
[18:21 - 18:23] ter esse desenvolvimento ágil,
[18:23 - 18:23] tá,
[18:23 - 18:23] então,
[18:23 - 18:24] eu uso o Terraform também,
[18:24 - 18:26] nesses projetos Enterprise,
[18:27 - 18:27] e,
[18:27 - 18:28] é basicamente,
[18:28 - 18:30] você constrói uma,
[18:31 - 18:32] você constrói ali,
[18:33 - 18:35] toda a configuração do seu projeto,
[18:35 - 18:36] que está em produção,
[18:36 - 18:37] você constrói ali,
[18:37 - 18:38] na sua maca,
[18:38 - 18:39] no seu repositório,
[18:39 - 18:39] enfim,
[18:40 - 18:41] de forma que,
[18:41 - 18:42] para você migrar isso,
[18:42 - 18:42] e você,
[18:42 - 18:43] pô,
[18:43 - 18:44] pegar isso e replicar em outra estrutura,
[18:44 - 18:45] é muito fácil,
[18:45 - 18:45] então,
[18:46 - 18:47] é uma boa prática também,
[18:47 - 18:48] utilizar Terraform,
[18:48 - 18:49] recomendo,
[18:49 - 18:50] e Observability,
[18:51 - 18:52] que é a questão de você,
[18:52 - 18:53] sempre ter logs,
[18:53 - 18:54] de tudo o que acontece,
[18:54 - 18:55] inclusive,
[18:56 - 18:57] tem compliance,
[18:58 - 18:58] regras de compliance,
[18:58 - 19:00] onde você tem que armazenar,
[19:00 - 19:00] dependendo da região,
[19:00 - 19:02] você tem que armazenar esses logs,
[19:02 - 19:03] por,
[19:03 - 19:03] por exemplo,
[19:03 - 19:03] um ano,
[19:04 - 19:04] tá,
[19:04 - 19:04] então,
[19:04 - 19:05] por exemplo,
[19:05 - 19:07] isso qualquer empresa,
[19:07 - 19:07] tá,
[19:07 - 19:07] então,
[19:08 - 19:08] é bom você,
[19:08 - 19:09] pelo menos um ano,
[19:09 - 19:11] é bom você sempre armazenar esses logs,
[19:11 - 19:12] o log é,
[19:12 - 19:14] registro de tudo que está acontecendo ali,
[19:15 - 19:15] na sua plataforma,
[19:15 - 19:16] e é muito bom,
[19:16 - 19:17] principalmente,
[19:17 - 19:18] para a segurança,
[19:18 - 19:19] para você saber se,
[19:19 - 19:19] por exemplo,
[19:20 - 19:20] tem algum usuário,
[19:21 - 19:22] que está tentando fazer um,
[19:22 - 19:24] um ataque ali,
[19:24 - 19:24] de,
[19:25 - 19:26] escala de privilégio,
[19:26 - 19:26] então,
[19:26 - 19:27] ele é um usuário,
[19:27 - 19:27] ele quer,
[19:28 - 19:30] está tentando ter acesso a um,
[19:31 - 19:31] a um,
[19:31 - 19:33] ele está tentando ter a credencial de admin,
[19:33 - 19:33] né,
[19:33 - 19:35] para fazer algo que ele não deveria,
[19:35 - 19:36] você pode,
[19:36 - 19:38] você pode analisar os logs do servidor,
[19:38 - 19:40] e ver que você está constantemente,
[19:40 - 19:42] sendo alvo de Brutal Force,
[19:42 - 19:43] que é uma,
[19:44 - 19:46] que é uma tentativa de quebrar uma senha,
[19:47 - 19:48] ser um bypass de alguma coisa,
[19:48 - 19:50] para invadir o seu sistema,
[19:50 - 19:50] então,
[19:51 - 19:54] existem formas de você se proteger de tudo isso,
[19:54 - 19:54] se vocês quiserem,
[19:54 - 19:56] eu faço um módulo só de Subsecurity,
[19:56 - 19:59] que também é o tema que eu pesquiso bastante,
[19:59 - 20:01] e também da minha aposta.
[20:01 - 20:05] Essa foi a aula sobre a Stack,
[20:05 - 20:06] espero que vocês tenham gostado,
[20:07 - 20:08] e fique com Deus,
[20:08 - 20:08] até a próxima,
[20:09 - 20:09] qualquer dúvida,
[20:09 - 20:10] estou à disposição.
[20:10 - 20:11] Um abraço.

---

## 📄 Transcrição Integral Contínua

Fala pessoal, bem-vindos a mais uma aula aqui do nosso treinamento e na aula de hoje nós vamos falar sobre um tema que é a minha especialidade, que é arquitetura de software.
Então, eu já trabalho há muitos anos, há 10 anos como arquiteto de software, me especializei nisso, além de cibersegurança também e data science e, por curiosidade, eu vim do data science e depois acabei indo para a arquitetura de software.
Basicamente, a arquitetura de software, ela tem que responder uma pergunta que ela tem que ser feita no início do desenvolvimento do projeto, tá?
Então, geralmente, quando a gente começa a estudar sobre a arquitetura de software, as soluções que tem no mercado, o que a gente pode utilizar e tudo mais, a gente acaba falando, nossa, talvez a gente possa cometer o equívoco de achar que a gente tem que construir a melhor tecnologia,
a melhor estaque, os melhores serviços, a melhor plataforma, enfim, às vezes, né, você quer tudo que tem de melhor no mercado e acaba que você acaba, essas decisões acabam prejudicando o negócio e o andamento da operação.
Então, o dev ops, ou melhor, a arquitetura de software, ela tem que ser uma aliada do negócio, ela tem que potencializar o negócio e não atrapalhar, tá?
Um exemplo que acontece, né, às vezes você já trabalhou em outras empresas, em multinacional ou, né, empresas que sejam até de software house ou uma empresa de qualquer segmento,
e aí, do nada, a empresa utilizava um sistema X e da noite para o dia passa a utilizar o sistema Y, que é totalmente diferente.
E aí você tem uma curva de aprendizado gigantesca, você já tinha se habituado a utilizar aquela plataforma, aquele sistema,
e aí você, do nada, tem que se adaptar de novo, você vai cometer erros, enfim, familiaridade, vai levar um tempo para você aprender e pegar para a equipe, principalmente, pegar aquilo.
Então, você, e muitas das vezes foi uma decisão de mudança de arquitetura de software, lá de alguém, da empresa, que ao invés de ajudar, acabou atrapalhando.
Claro, aí você pode perguntar, então, nunca a gente vai trocar uma arquitetura quando ela está em produção, quando já tem uma empresa ali em funcionamento?
Claro que você pode trocar sim, e às vezes existem motivos para isso.
Por exemplo, a empresa, ela cresce muito do nada, então ela tem um boom, ela viraliza, e geralmente acontece com startup.
A startup está lá, está começando a crescer, e do nada, do nada não, mas enfim, em um curto período ela acaba recebendo bastante investimento,
e com isso ela tem que migrar para uma estrutura que comporte o tamanho e o porte que ela vai ter dali para frente,
ou, ao contrário, igual eu também estava citando, a empresa ela viraliza, né, da noite para o dia você cria um SaaS,
e da noite para o dia aquilo viraliza.
Um influencer, igual já ouviu dizer, um influencer na Índia grava um vídeo utilizando, lá mostrando, e pronto.
Você tem, você sai de mil, de três mil usuários para trinta mil.
Então, se você não desenhar, não pensar nesses cenários durante, antes de você desenvolver, você pode ter problema, tá?
E aí, nesse caso, por exemplo, você, só para adiantar, eu vou entrar mais em detalhes sobre essas plataformas,
os tipos de arquitetura que a gente pode utilizar, frameworks,
mas você, a maioria dessas soluções, você tem opções de, aliás, você deve escolher opções que sejam, que escalem, né, escalem automaticamente, tá?
Então, tem várias versões.
Porém, é claro, você tem que entender qual é o objetivo do negócio, o que que você, naquele momento,
qual a familiaridade que você tem com aquela tecnologia, porque isso vai interferir também.
Então, são vários fatores que você tem que observar quando você vai escolher uma tecnologia, uma stack, né, que a gente chama,
para potencializar o negócio e não ser um empecilho, tá?
O arquiteto de software, ele não é aquele que fica numa cadeira lá no trono e fala assim,
ah, vai ser isso e pronto.
Ele vai, eu quero, pega o que tem de top no mercado e é isso, vai ser isso que vai acontecer.
Não, o arquiteto de software, ele tem que estar próximo do negócio, ele tem que entender o momento,
ver quais são as especialidades, as especialidades da equipe e a pensar o melhor caminho
que tenha o menor prejuízo o cover de aprendizado ali.
Então, vamos lá, falando aqui da nossa apresentação.
Quando você vai iniciar um projeto, você não tem que perguntar qual a melhor stack, tá?
Não tem que falar qual que que tem de melhor no mercado, não.
Você tem que pensar em qual é a melhor stack para o momento da empresa e os objetivos do negócio.
Então, igual eu falei, eu já acho que já citei de exemplo a Gitmon,
que é a empresa que eu, é uma startup que eu tô, que eu criei de gamificação para desenvolvedores,
conecta com o GitHub.
E, pô, eu escolhi tecnologias, né?
Nessa análise eu poderia ter criado.
Igual eu já tenho outras soluções que eu também desenvolvo,
que usam o Google Cloud Platform com microservices,
com o Google Tasks, com o Cloud Scheduler,
que vai ali e trabalha junto com o Task, com o Cloud Tasks para agendar tarefas,
coisas do tipo.
Banco de dados lá, postgres, banco de dados vetorial,
já preparada para RAG, os caramba.
Mas, porque essa operação, ela precisa disso.
Segurança, tudo, enfim.
Essa do Gitmon, cara, eu queria um projeto simples.
Eu queria, não, eu quero...
Simples, porém, seguro e eficiente.
Claro, sem abrir mão dessas características.
Mas, eu queria, não, eu quero focar no desenvolvimento do negócio,
no core ali, que é a jogabilidade, a gamificação,
a questão de coleta e análise dos dados,
que é onde está o ouro da operação.
E, com isso, eu decidi escolher plataformas de empresas terceiras
que possam tirar esse peso operacional
de eu cuidar de uma infraestrutura que seria como o GCP,
que é o Google Cloud Platform,
ou, então, a AWS também tem outras...
Oracle, enfim, tem várias opções no mercado.
Então, eu escolhi Supabase, que é banco de dados,
que, inclusive, é a estrutura que eu recomendo para você.
Pô, tem uma ideia de startup, que, como eu começo,
Supabase, banco de dados,
Verso, para você colocar o seu back-end,
às vezes até o front-end junto,
lá do...
para você colocar como servidor,
e Upstash para a cache.
Por quê essas três, essa trinca?
Porque todos eles têm planos gratuitos
que são bem generosos.
Então, pô, você está com a ideia de startup,
você tem que validar, ver se vai ter tração e etc.
Você não quer investir muito tempo e nem muito dinheiro naquilo,
naquele momento.
Só se você, nos testes iniciais,
vê que tem um apelo, que tem mercado para aquilo.
Então, é por isso.
E, resumindo, a arquitetura não pode travar o business.
Ela deve potencializar.
E aí, critérios que você tem que levar
para você tomar a decisão.
Tempo de desenvolvimento disponível.
Então, pô, às vezes você trabalha
numa empresa durante o dia
e à noite você quer desenvolver o seu próprio negócio.
Então, às vezes você não vai ter tempo
de começar, por exemplo,
fazer um curso agora de AWS,
arquiteto AWS.
Pronto.
Pô, é um mundo.
A AWS é um mundo gigantesco, tá?
Ou até de Google Cloud Platform,
que também é outro mundo gigantesco.
Mas você precisa também entender
familiaridade da equipe com a stack, né?
Com a tecnologia, com aquele sistema.
Manutenção e gerenciamento da estrutura.
Pô, você, principalmente o Dev Solo, né?
Que é o cara que está ali e vai desenvolver tudo.
Cara, às vezes, dependendo da tecnologia
que você escolher,
você vai precisar ter uma equipe
só para gerenciar aquilo, tá?
Então, depende do momento que você está.
Compliance e lei de proteção de dados.
Isso acontece, por exemplo,
a Europa, se eu não me engano,
já desenvolveu aplicação que tinha...
Que também...
Que a gente teve que criar lá.
Que era o público.
Também começou a ter usuários europeus.
E aí a gente teve que criar
um banco de dados lá só
para que ele...
Que não podia sair a legislação lá da Europa
diz que os dados não podem sair de lá.
Embora que isso seja praticamente quase impossível,
mas você tem que ter ali o banco de dados lá.
Tem que ter algumas regras.
Enfim, basicamente, esse é o principal.
Os dados têm que ficar na Europa.
Está na Europa, tem que ficar na Europa.
Então, a gente teve que criar um...
Na verdade, a gente replicou, né?
Um servidor lá
e o banco de dados lá também.
Então...
Mas são características, né?
Depende do que você está ali, está criando.
Mas eu tenho também a TVP por causa da internet.
Tenho projetos que cliente acessa da Europa
e, pô...
Ele que quiser acessar, não é eu
que estou divulgando e mandando marketing para lá.
Então...
Mas, enfim, é sempre bom você pesquisar
quem é o seu público-alvo
para você ver se a região onde aquele público-alvo está
ele acaba tendo regras específicas
que você vai ter que respeitar, né?
O compliance.
E só de curiosidade, se não me engano,
o servidor ficava na Bélgica.
Tá?
Então...
E a gente tinha uma Bélgica e um São Paulo.
Tivemos que ter.
E...
Beleza.
E aí, temos aqui alguns tipos de infraestrutura, tá?
Então, desde a mais complexa
até as mais tranquilas, né?
De você escolher.
Por exemplo, temos esse SaaS, né?
Que é Software as a Service.
Então, você contrata ali,
paga uma assinatura para o Superbase,
para o Stripe, para o...
Para o...
Enfim, para essa outra plataforma.
E você, pagando essa mensalidade,
você contrata os serviços deles
para cuidar de determinada parte do seu projeto.
Meta de pagamento,
autentificação,
banco de dados.
Superbase, ele consegue fazer autentificação
e banco de dados junto.
Então, é muito bom para você ter no seu projeto.
Pass, né?
Pass, que é Platform as a Service.
Então, você usar...
Você sobe o código, por exemplo,
lá na Versa, o Cloud Run,
que é do...
Que é do Google Cloud Plataform.
Você tem o Fly.io,
que é como se fosse uma VM, né?
Que você consegue utilizar.
Inclusive, a gente vai utilizar lá no...
Do Facebook, no projeto Facebook.
Poderíamos usar Cloud Run,
poderíamos usar Versa,
mas por quê?
Versa não, nesse caso.
Aliás, a gente vai usar Versa
para...
Para o front-end,
mas no...
Que poderia ser qualquer outra tecnologia.
Mas a gente...
Para uma familiaridade minha,
eu preferi Versa.
E o Fly.io...
O Fly.io é uma tecnologia que eu não usei.
Só que eu pesquisei,
dentre as opções disponíveis,
lá tínhamos o Google Cloud Plataform,
temos de máquina virtual, né?
Tínhamos Oracle
e tínhamos também a...
Lá da AWS.
Porém, a...
Cara,
Eu fiz ontem a configuração da AWS,
consegui fazer tal,
que a minha especialidade,
na verdade,
é a Google Cloud Plataform, né?
Que eu sou parceiro do Google.
Mas eu fiz lá,
só que, pô,
para eu gravar a aula daquilo,
ia ser muito difícil,
ia dar muito...
Provavelmente vocês iam ter muito erro lá
que ia ter que ajustar.
Então, Fly.io,
a gente vai criar lá
um container Docker pronto
e enviado
para vocês vão ver na prática.
E IaaS,
que é Infra as a Service.
Então, infraestrutura como serviço.
E aí é onde você tem
a maior capacidade
de você...
De controle.
Então, você consegue ter
um controle muito grande
daquilo que você...
Isso é outra questão
que a gente tem que levar
em consideração
quando a gente vai escolher
a arquitetura de software,
que é o quão controle
você quer ter sobre aquilo.
Então...
E personalização também.
Então, com IaaS, né?
Que é Infra as a Service,
você consegue ter
uma personalização muito grande.
Você consegue exatamente
desenvolver aquilo
para a sua necessidade.
Tem vários tipos de máquina,
vários tipos ali
de configuração,
tamanho de banco de dados.
Tudo isso você pode escolher ali.
Enquanto que,
geralmente,
a plataforma as a Service
e software as a Service,
você vai ter que meio que depender
das regras
e das opções
que aquele terceiro
gera para você.
Então,
tem ali essa questão,
mas,
como eu disse,
depende muito
do momento que você está.
E,
muitas das vezes,
inclusive,
você vai ter um misto delas, né?
Geralmente,
a maior parte das empresas,
ela não tem só
Infra as a Service,
plataformas as a Service
ou software as a Service.
Geralmente,
as empresas misturam isso.
Então,
o mais comum é,
às vezes,
a empresa é gigante,
ela tem Infra as a Service,
né?
Usa,
às vezes,
tem multi-tecnologia,
arquitetura multi-cloud,
às vezes,
por redundância,
para ter uma questão de segurança
ou, às vezes,
por motivos próprios dele,
até por compliance também.
Como eu falei,
você precisa ter um servidor
no determinado local,
um banco de dados lá.
Mas,
geralmente,
então,
só para vocês entenderem,
o multi-cloud é quando você tem uma,
você faz uma opção,
você faz uma escolha,
uma decisão
de,
consciente,
de você ter diferentes nuvens,
né?
Para,
para o seu negócio.
Você escolhe utilizar
a Cloud Run,
que é da Google Cloud Platform,
com a AWS EC2,
que é ali também
uma máquina virtual,
se não me engano.
Então,
você faz uma decisão ali
e aí,
geralmente,
os motivos,
como eu falei,
você quer aproveitar
as melhores,
as melhores capacidades
de cada uma
dessas,
desses fornecedores
ou,
às vezes,
é para redundância,
para você também
não ficar muito preso
àquele fornecedor
caso dê algum problema.
Então,
imagina,
o sistema do sem parar
não pode,
do nada,
um dia,
ficar fora do ar.
Então,
ele tem que ter um sistema
de redundância bem forte,
bem capaz ali
para caso aconteça
alguma coisa,
ele tenha ali
um backup
para que ele continue
funcionando.
Então,
tem essa questão
também.
Aqui temos
uma stack
que eu recomendo
para MVP,
tá?
Então,
stack,
lembra,
tecnologia ali,
tudo que a gente vai utilizar,
MVP,
mínimo produto viável.
Então,
digamos,
você está começando hoje,
eu quero desenvolver um projeto,
tá?
Essa é uma stack
que eu uso bastante,
é um combo
que eu gosto muito,
que é Verso,
front-end,
API,
back-end,
Supabase para banco de dados,
Upstash para cache e Fly.io,
caso você precise de uma máquina virtual,
workers,
enfim,
para que você consiga ter combinação melhor dos mundos e com custo baixíssimo.
Então,
essa é uma stack que eu recomendo.
E aí,
está monolito,
tá?
Então,
monolito é você,
pô,
desenvolver ali o back-end,
front-end,
às vezes você vai manter sempre no mesmo repositório
e também vai utilizar,
vai subir tudo junto lá na Verso
e, pô,
a questão é,
precisa colocar no mercado para a gente validar,
testar,
depois a gente começa a migrar.
Claro que você pode fazer esse monolito,
tem um termo lá que eu não lembro exatamente o nome,
mas que você já desenha ele como algo monolítico, né?
Que é tudo junto,
só que utilizando ali domains, né?
Uma configuração para domínios
e vertical slice
para que você possa,
eventualmente,
migrar para microservice
de uma forma muito mais otimizada, tá?
Então,
tem essas questões.
E,
recomendo que caso vocês queiram se aprofundar nisso,
eu estou falando vários termos,
mas que, pô,
utiliza a inteligência artificial,
a integração que essa plataforma aqui tem
com o MCP lá do cloud,
então,
você pode,
provavelmente vai ter uma aula aí
ensinando você fazer essa conexão
e aí,
você pode,
pô,
cara,
quero me aprofundar nisso,
gostei bastante,
enfim,
é que é uma pós-graduação, né?
Então,
não tem como
em uma aula,
em uma aula,
eu já te passar tudo com o conteúdo.
Mas,
aqui,
então,
você tem essa opção,
essa,
que eu recomendo,
que eu utilizo
para os meus produtos
que eu estou testando,
então,
é bem legal.
E temos
Stack Enterprise,
essa aqui é só uma opção,
tem várias outras
que você pode utilizar,
mas pode utilizar,
o que eu gosto bastante,
que os produtos que eu tenho,
que são Enterprise,
que tem milhares de acessos,
etc.,
eu uso o Cloud Code,
o Cloud Code,
o Google Cloud Platform,
então,
principalmente utilizando o Cloud Run,
porque ele é serverless,
serverless,
significa que ele escala a zero,
que significa que ele,
se ele não está sendo utilizado,
ele dorme,
digamos assim,
para que você pague apenas
pelo tempo dele ativo,
então,
isso é muito bom,
é claro,
você consegue no Cloud Run,
deixar uma instância sempre ligada,
caso você queira,
mas aí,
raramente você tem essa necessidade,
quando você escolhe uma tecnologia serverless,
você justamente quer essa questão
de só pagar pelo uso.
Cloud SQL,
Cloud Tasks,
PubSub,
enfim,
você tem,
você consegue tudo ali dentro,
para balançador de carga,
você consegue tudo dentro do Cloud,
do Google Cloud Platform.
A AWS também,
que não é a minha especialidade,
mas eu já dei uma olhada lá,
então,
ele tem,
tem banco de imagens,
que se não me engano,
é o,
acho que é S3,
que eles chamam,
tem a OEC2,
que é tipo uma,
como se fosse uma máquina virtual,
tem também,
ontem,
LightSail,
tem,
pô,
tem muita coisa lá,
que você pode utilizar,
Azure,
prática,
eu confesso que eu nunca entrei,
tá,
então,
eu não vou citar os nomes dos sistemas
que tem lá,
mas,
com certeza,
tem,
sempre tem o equivalente,
ADR,
ADR é um negócio interessante,
ADR,
você,
significa,
na verdade,
é uma,
é uma metodologia,
onde você,
você implementa arquitetura,
decisões de arquitetura,
ou melhor,
registros de decisões de arquitetura,
então,
quando você vai iniciar um projeto,
você fala,
pô,
eu vou escolher a stack,
XYZ,
por que que eu escolhi,
por que que aquilo é melhor do que esse,
por que que naquele momento,
enfim,
você tem que ter essa decisão,
e é importante para que você deixe isso registrado,
e utilize o formato de markdown,
que é .md,
então,
eu coloco esse documento lá em docs,
então,
decisões,
isso é muito relevante,
para, por exemplo,
você começa a desenvolver lá,
e você acaba,
encontro um investidor,
e ele vai querer saber,
por que que foi feita a tal escolha,
e todas as outras documentações,
que a gente já falou antes,
então,
e,
o Terraform,
que ele é muito bom,
para você,
ter esse desenvolvimento ágil,
tá,
então,
eu uso o Terraform também,
nesses projetos Enterprise,
e,
é basicamente,
você constrói uma,
você constrói ali,
toda a configuração do seu projeto,
que está em produção,
você constrói ali,
na sua maca,
no seu repositório,
enfim,
de forma que,
para você migrar isso,
e você,
pô,
pegar isso e replicar em outra estrutura,
é muito fácil,
então,
é uma boa prática também,
utilizar Terraform,
recomendo,
e Observability,
que é a questão de você,
sempre ter logs,
de tudo o que acontece,
inclusive,
tem compliance,
regras de compliance,
onde você tem que armazenar,
dependendo da região,
você tem que armazenar esses logs,
por,
por exemplo,
um ano,
tá,
então,
por exemplo,
isso qualquer empresa,
tá,
então,
é bom você,
pelo menos um ano,
é bom você sempre armazenar esses logs,
o log é,
registro de tudo que está acontecendo ali,
na sua plataforma,
e é muito bom,
principalmente,
para a segurança,
para você saber se,
por exemplo,
tem algum usuário,
que está tentando fazer um,
um ataque ali,
de,
escala de privilégio,
então,
ele é um usuário,
ele quer,
está tentando ter acesso a um,
a um,
ele está tentando ter a credencial de admin,
né,
para fazer algo que ele não deveria,
você pode,
você pode analisar os logs do servidor,
e ver que você está constantemente,
sendo alvo de Brutal Force,
que é uma,
que é uma tentativa de quebrar uma senha,
ser um bypass de alguma coisa,
para invadir o seu sistema,
então,
existem formas de você se proteger de tudo isso,
se vocês quiserem,
eu faço um módulo só de Subsecurity,
que também é o tema que eu pesquiso bastante,
e também da minha aposta.
Essa foi a aula sobre a Stack,
espero que vocês tenham gostado,
e fique com Deus,
até a próxima,
qualquer dúvida,
estou à disposição.
Um abraço.
