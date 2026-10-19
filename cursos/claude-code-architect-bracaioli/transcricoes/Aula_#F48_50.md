---
tipo: transcricao-aula
curso: Claude Code Architect
especialista: Bruno Bracaioli
modulo: "09. Módulo 5 - Construindo Projetos Reais com Claude Code"
tag: "#F48"
message_id: 50
duracao_minutos: 33.4
tamanho_mb: 440.79
atualizado: 2026-10-19
---

# #F48 02. Principais Comandos do Claude Code

- **Curso:** [[cursos/claude-code-architect-bracaioli/CURSO|Claude Code Architect (Bruno Bracaioli)]]
- **Módulo:** `09. Módulo 5 - Construindo Projetos Reais com Claude Code`
- **Duração:** `33.4 min` | **Tamanho do Arquivo Original:** `440.79 MB`
- **Cérebro de Referência:** [[cerebros_referencias/Bruno_Bracaioli/PERFIL_E_FRAMEWORKS|Dossiê Bruno Bracaioli]]
- **Voltar ao Índice:** [[cursos/claude-code-architect-bracaioli/00_INDICE_CLAUDE_CODE_ARCHITECT|Índice de Aulas]]

---

## ⏱️ Transcrição Detalhada com Carimbos de Tempo

[00:00 - 00:19] Fala pessoal, bem-vindos a mais uma aula aqui do nosso treinamento. Como vocês podem ver, eu estou mostrando aqui as três opções que temos para a gente trabalhar. Então, o CLI, temos o VS Code e temos também o Cloud Desktop.
[00:19 - 00:36] E a escolha que você vai fazer de qual deles você vai utilizar vai depender, como eu já falei, da sua familiaridade, principalmente, se você já está acostumado com algum deles e o seu nível, talvez, de nível de dev.
[00:36 - 00:46] Então, se você é um empreendedor full que não teve muito contato com o desenvolvimento, talvez você prefira o chat ou o VS Code.
[00:46 - 00:52] Se você é um sênior, um desenvolvedor sênior, talvez você esteja mais acostumado com linha de comando, né, o CLI.
[00:53 - 00:57] Você vai conseguir praticamente ter o mesmo resultado com os três.
[00:57 - 01:06] A questão é, como eu já expliquei na aula passada, que você tem algumas limitações com o Cloud, aqui o Cloud Desktop,
[01:06 - 01:10] mas ele é muito mais simples e intuitivo, talvez, de usar.
[01:10 - 01:13] Aqui você tem uma curva de aprendizado um pouco maior.
[01:14 - 01:23] Uma questão aqui que eu percebi também é que o Cloud Desktop, ele tem algumas opções de, algumas menos opções de comandos, tá?
[01:24 - 01:27] Então, aqui nós temos várias opções todas.
[01:27 - 01:31] Aqui, nesses dois aqui, a gente praticamente tem as mesmas, tá?
[01:31 - 01:38] Então, eu vou utilizar o CLI aqui só para exemplificar os comandos que nós temos, que a gente pode utilizar.
[01:39 - 01:42] Os principais comandos são muitos comandos, eu vou usar, eu vou citar aqui alguns, tá?
[01:42 - 01:44] Que eu utilizo mais no dia a dia.
[01:45 - 01:55] Então, aqui, por exemplo, se eu usar o comando aqui resume, não existe esse comando aqui, tá?
[01:55 - 02:03] O resume, ele é, aliás, deixa eu só para não falar besteira, porque eu estou numa conversa, uma conversa nova, né?
[02:03 - 02:05] De um projeto novo, que não existe chat ainda.
[02:05 - 02:09] Deixa eu pegar aqui alguma que eu já tenha feito.
[02:10 - 02:12] É, não tem resume mesmo, tá?
[02:13 - 02:14] Só conferir a última aqui.
[02:18 - 02:25] É, não tem resume aqui, tá?
[02:25 - 02:26] O que que é o resume?
[02:27 - 02:30] Eu vou utilizar esse aqui no CLI para mostrar.
[02:31 - 02:33] Vou ativar, primeiramente, o cloud, né?
[02:34 - 02:34] Tá aqui.
[02:35 - 02:37] E agora eu vou utilizar o resume.
[02:38 - 02:38] Tá vendo que ele aparece?
[02:39 - 02:45] Quando eu clicar em resume, ele aparece a última, as últimas conversas que eu tive.
[02:45 - 02:50] Então, eu posso, claro, imagina que, pô, eu tô, sei lá, agora é nove horas.
[02:50 - 02:53] Imagina que ontem eu fiquei, por exemplo, até duas horas da manhã gravando conteúdo.
[02:53 - 03:00] Se eu tivesse, eu tô ali fazendo alguma coisa e eu, pô, tô muito cansado, amanhã eu penso nisso,
[03:00 - 03:01] igual realmente aconteceu.
[03:02 - 03:08] E aí, pô, eu posso, no dia seguinte, simplesmente voltar na conversa que eu tava.
[03:08 - 03:11] É que aqui esse projeto é novo, então não tem nada.
[03:11 - 03:19] Mas, por exemplo, eu vou aqui, vou ask pra voltar e eu vou falar pra ele aqui.
[03:20 - 03:23] Deixa eu, aliás, deixa eu ver se eu consigo aproveitar algum comando.
[03:23 - 03:24] É, init.
[03:24 - 03:26] Vou utilizar o comando init, tá?
[03:26 - 03:29] Esse é o principal comando que você vai utilizar quando você inicia o projeto novo.
[03:30 - 03:35] O init, basicamente, ele vai analisar o projeto que você tem ali
[03:35 - 03:40] e vai criar o Cloud MD baseado na estrutura do seu projeto.
[03:40 - 03:48] Ele não vai criar arquivos lá de configurações, sessions e outros que a gente tem dentro do ponto Cloud.
[03:49 - 03:52] Mas ele vai criar o Cloud MD baseado no projeto.
[03:52 - 03:58] Então, se você já tem um projeto que você criou, que já tá em andamento, né,
[03:58 - 04:03] que você ali tá, já tá desenvolvendo, você vai digitar o barra init e ele vai já trazer,
[04:04 - 04:10] ele vai fazer uma análise do seu projeto e trazer ali, criar o Cloud MD pra você já da forma correta.
[04:10 - 04:11] Então, eu vou rodar o init.
[04:12 - 04:13] Abri a janela aqui.
[04:15 - 04:16] Tá, cheio de perna longa.
[04:18 - 04:20] Ele vai explorar o projeto.
[04:22 - 04:22] Aqui, ó.
[04:23 - 04:27] Tá vendo que eu tinha, acho que eu tinha comentado numa outra aula, não sei se foi pro vídeo,
[04:27 - 04:32] mas que eu uso o meu plano, é o max, né, que é o máximo que tem do plano.
[04:33 - 04:39] E eu tô com essa semana, pela primeira vez, apareceu essa mensagem aí de limite semanal.
[04:40 - 04:43] Mas vai, hoje é sábado que eu tô gravando, reseta às três da manhã.
[04:43 - 04:47] Então, é, vale a pena pra mim, como eu já acho que comentei também.
[04:48 - 05:01] Então, aí viu, que é um Starter, um Cloud Starter Pack, que não tem muitos arquivos aqui.
[05:02 - 05:12] Então, ele vai criar um Cloud MD genérico, placeholder, e vai, já pronto, ele criou aqui.
[05:13 - 05:15] Então, o Cloud MD has been re-har, ele reescreveu.
[05:16 - 05:26] Então, beleza, ele fez, e aí, se a gente quiser saber o conteúdo, eu posso aqui dar um barra exit,
[05:28 - 05:30] e agora, fazer um cat.
[05:36 - 05:44] Cloud, ops, ele é case-insenture, então é cloud.md, e aí a gente consegue ver o que ele criou, tá?
[05:44 - 05:45] Então, tá tudo aqui.
[05:46 - 05:48] O que ele criou aqui tá legal, beleza, não vou analisar.
[05:49 - 05:55] Mas, ele como foi um processo, foi um Cloud MD básico, porque não tem nada no projeto, só tem o Starter Pack.
[05:56 - 06:03] Então, agora, só pra voltar, vou usar o Cloud novamente, e vou usar o comando resume,
[06:03 - 06:05] só pra exemplificar novamente aqui, ó.
[06:05 - 06:08] Tá vendo? As duas conversas que a gente teve, eu posso voltar nessa conversa aqui.
[06:09 - 06:11] Beleza, vou voltar nessa conversa do resume.
[06:12 - 06:20] E aí, digamos que essa conversa esteja muito grande, e tá, ia, ia, ela tá, pô, já tá meio respondendo esquisito,
[06:20 - 06:26] ou então, que eu já iniciei, eu finalizei uma tarefa que eu tava fazendo, uma task,
[06:26 - 06:28] e agora eu vou iniciar uma nova tarefa.
[06:29 - 06:33] Então, sempre, quando você for iniciar tarefas diferentes, inicie uma nova sessão.
[06:33 - 06:37] Uma das formas de você iniciar uma, entre as mesmas, iniciar uma sessão nova,
[06:37 - 06:40] é você usar o comando barra clear.
[06:40 - 06:45] Ele vai limpar toda a, o histórico, sem preservar nada.
[06:46 - 06:50] E a partir daí, você pode voltar a fazer alguma coisa.
[06:51 - 06:55] Você tem também o comando, mais ou menos na mesma linha, que é o compact.
[06:56 - 07:01] Esse comando, ele vai resumir, de forma otimizada, o histórico da conversa.
[07:02 - 07:07] Então, você pode utilizar ele quando você tá numa tarefa longa,
[07:08 - 07:11] você tá lá, executando uma mesma tarefa durante muito tempo,
[07:11 - 07:13] e o contexto começa a ficar muito grande.
[07:13 - 07:16] E quando o contexto fica grande, você tem dois principais problemas,
[07:16 - 07:19] que é, o primeiro, é que começa a gastar muito.
[07:19 - 07:25] Então, quanto mais tokens tem na sessão, mais caro fica.
[07:29 - 07:33] Então, quanto mais tokens tem na sessão, mais caro ela vai ficar,
[07:33 - 07:38] e você vai gastar mais dinheiro, e o seu, a sua, seu, seu limite, né,
[07:38 - 07:43] o seu limite ali de uso semanal, e também diário, ele expira muito mais rápido.
[07:44 - 07:49] Então, você usa o compact pra isso, e além o outro fator, né, que eu citei só um,
[07:50 - 07:54] você, quando você tem uma sessão muito longa, um contexto muito grande,
[07:55 - 07:57] aí ela começa a se confundir, ela começa a se perder.
[07:57 - 08:01] Aquilo que você já fez lá atrás, ela não tá mais considerando.
[08:01 - 08:07] Então, você também é sempre bom você manter o contexto sempre otimizado e menor.
[08:07 - 08:09] Então, esse é o compact.
[08:10 - 08:13] Bruno, como eu faço pra saber o meu, quanto tá de contexto?
[08:13 - 08:15] Quanto que eu já gastei?
[08:15 - 08:17] Você vai usar o comando barra config.
[08:19 - 08:19] Beleza?
[08:20 - 08:22] Pô, perdão, é que eu tinha visto ele ali, depois a gente vai falar dele.
[08:24 - 08:27] Você vai usar o comando barra contest.
[08:29 - 08:36] E aí, você sobe um pouquinho, você vai ver quanto que você tem ali de tokens com o modelo que tá utilizando.
[08:36 - 08:39] Tá usando o 4.6, porque eu tô usando o Opus Plane, lembra?
[08:40 - 08:46] O Opus Plane, ele vai executar, ele vai usar o Sonnet pra qualquer coisa, e o Opus só pra planejar.
[08:46 - 08:48] Então, aqui você consegue saber.
[08:48 - 08:52] E ó, o System Prompt, que é o prompt que a IA usa pra gerar respostas.
[08:52 - 08:57] Tem 5.9, 5.900 tokens.
[08:57 - 09:01] Tem aqui os Prompt de Tools.
[09:02 - 09:04] Então, sempre é esse Prompt de Tools também.
[09:06 - 09:11] O System Tools, que é o prompt das ferramentas que ele pode utilizar.
[09:12 - 09:22] Os Custom Agents, que são também os agentes que ele cria, ou você cria lá no ponto cloud barra Agents.
[09:22 - 09:24] Você pode criar lá os seus sub-agents.
[09:25 - 09:33] Ou ele cria também, mas durante algum processo que tá ativado lá aquela funcionalidade do cloud criar times de agentes.
[09:34 - 09:45] Temos aqui também Memory Files, que são os arquivos, né, que você tem ali, de arquivo que você pede às vezes pra ele ler, que você envia um PDF, ou que pesquisa na internet, alguma coisa assim.
[09:46 - 09:47] Ele pode criar um arquivo MD lá.
[09:48 - 09:55] As Skills, que são aquele que a gente já sabe o que é, né, que são as habilidades especiais que a gente dá pro cloud pra ele executar.
[09:55 - 09:59] As Mensagens, que é onde você vai acumular token mais rápido.
[09:59 - 10:09] E aqui o espaço livre tem 70% do espaço livre, considerando que eu estou utilizando o Sonnet, que é só 200 mil tokens de espaço.
[10:10 - 10:21] O Opus, ele vai ter aqui, o Opus normal vai ter também acho que 200 mil tokens.
[10:21 - 10:30] E tem o Opus 1 milhão, e tem o Opus que tem 1 milhão de tokens, que é o Opus quando você tá com a telemetria ligada.
[10:31 - 10:35] Então, esse aqui é só um pouco de como é que funciona a memória.
[10:35 - 10:44] E aí, isso mostra pra gente que a gente não pode encher o cloud de, né, no nosso projeto de tools, né.
[10:44 - 10:47] Ah, eu quero o máximo de tools aí que a galera fala.
[10:47 - 10:52] 30, 30 Skills que vão transformar seu cloud, não sei o quê.
[10:52 - 10:55] Tudo isso que a galera divulga é mais marketing, tá.
[10:55 - 11:02] Então, você tem que saber exatamente quais Skills, as Tools, quais os Hooks, quais agentes que você realmente precisa
[11:02 - 11:05] pra que você mantenha sempre isso otimizado.
[11:05 - 11:14] Então, a parte do nosso trabalho como desenvolvedor é você manter os custos mais baixos possíveis, sem perder a qualidade.
[11:15 - 11:19] Então, aqui e aqui são também MCPs, tá.
[11:19 - 11:23] Então, o MCP do Canva, que vocês já sabem o que que é.
[11:23 - 11:26] Não do Canva especificamente, mas já sabem o que é o MCP.
[11:26 - 11:31] Do Google Drive, do Meta Ads, que eu baixei pra fazer o vídeo que eu já gravei.
[11:31 - 11:38] Nesse momento que eu tô gravando agora, eu já gravei a aula lá que eu crio o projeto dos agentes de Facebook.
[11:39 - 11:48] E, enfim, tem outros MCPs aqui, a plugin da Verso, e aí você consegue dar uma analisada aqui, os plugins, outras coisas que você pode.
[11:48 - 11:51] Aqui, Sugestions, Memory Files Using This Car.
[11:52 - 11:53] Save, tararã.
[11:55 - 11:57] Save, tá, ele tá falando pra eu conseguir.
[11:58 - 12:01] Vamos ver aqui, já aproveitar e usar o outro comando.
[12:02 - 12:02] Memory.
[12:03 - 12:09] Bom, galera, eu dei uma limpada aqui no terminal, que tava muito, começando a ficar cheio de coisa.
[12:09 - 12:12] Então, agora a gente tava em barra memory, né.
[12:13 - 12:15] Então, aqui, barra memory.
[12:15 - 12:19] Esse arquivo, ele mostra, eu tava também consultando a documentação.
[12:19 - 12:25] Esse arquivo, ele mostra basicamente o que que o seu cloud daquela seção tá utilizando na memória.
[12:25 - 12:27] Tá, então ele tá utilizando regras de segurança.
[12:28 - 12:33] Isso aqui são arquivos que são salvos a nível do meu usuário, não desse projeto.
[12:34 - 12:35] Por que que a gente sabe disso?
[12:35 - 12:41] Por causa desse símbolo aqui, que ele diz que ele aponta lá pra raiz dos arquivos que o cloud tá instalado,
[12:42 - 12:43] e é fora desse projeto.
[12:43 - 12:48] E aí você consegue saber o que que, né, quais memórias estão sendo utilizadas.
[12:48 - 12:55] E aí você pode, por exemplo, eu posso, se eu clicar em Enter aqui, ele vai abrir no VS Code.
[12:56 - 13:05] E ele tá vazio, tá, só de, mas, você pode, depois, minimizar, se esse arquivo tá muito grande,
[13:05 - 13:11] você pode otimizar ele, né, alguma coisa desse tipo, para que você economize memória.
[13:13 - 13:15] E aqui, posso fechar.
[13:16 - 13:23] E aí, provavelmente, ele abriria, se não tivesse o VS Code instalado, ele ia solicitar pra qual o editor de texto que ele ia abrir.
[13:24 - 13:30] Poderia abrir, inclusive, nesse negócio de nota aqui, TXT normal.
[13:31 - 13:33] Então, só ele abriu ali porque já tá no jeito.
[13:34 - 13:35] Já tá configurado pra isso.
[13:36 - 13:40] E aí, aproveitando o ensejo, que a gente tá falando de memory,
[13:41 - 13:45] nós podemos também acrescentar duas features que são bem interessantes.
[13:46 - 13:51] Vou só sair aqui, você pode ctrl-c duas vezes, ou usar o comando barra exit.
[13:51 - 13:56] E aí, eu posso, deixa ele tá em settings, vou fazer um cat.
[13:57 - 14:03] Eu posso, eu não preciso acessar o Cloud MD pra usar o cat, na verdade, nem o nano.
[14:03 - 14:06] Eu posso fazer o caminho do arquivo.
[14:06 - 14:09] Então, o cat é pra mostrar o texto e o nano é pra editar.
[14:09 - 14:10] Então, eu vou digitar o nano.
[14:11 - 14:18] Nano, e eu quero acessar o ponto cloud barra settings json.
[14:19 - 14:21] Pronto, ele abriu aqui, não preciso ficar navegando.
[14:22 - 14:25] E aí, aqui, eu vou adicionar o seguinte.
[14:26 - 14:30] Aqui, eu posso adicionar logo abaixo do model.
[14:31 - 14:47] Então, aqui, vou colocar auto, comando auto, memory, enable, fecha aqui, parênteses, dois pontos, true, que é boleia, né, que é true ou false, só.
[14:47 - 14:56] E aí, esse comando, ele permite que o Cloud, ele automaticamente, durante a sessão, ele salve a...
[14:57 - 15:02] Ele salve... Ele registre coisas na memória dele quando ele identificar que é importante.
[15:02 - 15:04] Então, por exemplo, decisões arquiteturais.
[15:05 - 15:07] E você... Ou resolução de bugs.
[15:07 - 15:11] Então, ele, pô, descobriu como resolver um problema ali que estava demorando para resolver.
[15:12 - 15:18] E aí, o Cloud, ele, a partir de quando você ativa esse comando, ele vai identificar que aquilo é relevante para o projeto.
[15:19 - 15:23] Ou se aquilo acontece várias... Se aconteceu várias vezes durante a conversa.
[15:23 - 15:27] E ele vai salvar aquilo na memória do projeto.
[15:27 - 15:28] Da memória dele no projeto.
[15:29 - 15:35] Então, isso também é muito bom para você deixar o Cloud cada vez mais inteligente lá no...
[15:35 - 15:37] Quando você está desenvolvendo o seu projeto.
[15:37 - 15:48] E aqui também temos uma outra funcionalidade que é bem legal, que é a AutoDreamEnable.
[15:49 - 15:51] Fecha, dois pontos, true também.
[15:52 - 15:54] Beleza, só alinhadinho aqui.
[15:56 - 16:03] Então, com esse comando, o AutoDreamEnable, ele, quando ele estiver com um contexto muito grande,
[16:03 - 16:10] a memória do projeto, ele automaticamente, ele começa a otimizar essa memória como se fosse um ser humano dormindo.
[16:10 - 16:13] Pelo menos essa foi a inspiração lá dos engenheiros.
[16:14 - 16:20] Imagina que você teve um dia difícil, que você, pô, fez muita coisa, você, sabe, fez várias coisas diferentes, você está cansado.
[16:21 - 16:22] E muita coisa na cabeça.
[16:22 - 16:27] E você dorme e você acorda no dia seguinte com a mente limpa, com a mente tranquila.
[16:28 - 16:33] Você até, às vezes, consegue resolver problemas que você estava com dificuldade no dia anterior.
[16:33 - 16:36] Então, esse AutoDreamEnable, ele faz mais ou menos isso.
[16:36 - 16:46] Ele tenta gerar ali uma consolidação do contexto do projeto, quando ele começa a ficar muito grande e pesado, digamos assim.
[16:46 - 16:57] Então, aqui, nós, com esses dois comandos, a gente consegue ter grandes bônus de performance e de economia também.
[16:58 - 17:04] Então, quanto menos contexto acumulado, mais otimizado é o cloud, né?
[17:04 - 17:09] E também, principalmente, quando o contexto é muito grande, com coisa inútil e que não serve de fato para o projeto.
[17:09 - 17:18] Então, quanto mais a gente consegue resumir de forma otimizada, mais performático, mais eficiente o cloud fica.
[17:19 - 17:25] Então, aqui, para a gente salvar, Ctrl O, Enter, Ctrl X para sair.
[17:26 - 17:27] Beleza.
[17:27 - 17:32] Então, falamos aí de, fizemos algumas edições referentes à memória.
[17:32 - 17:34] Agora, vamos voltar para o Cloud.
[17:37 - 17:38] Falamos do Memory.
[17:39 - 17:42] Deixa eu ver se tem alguma coisa aqui interessante de falar.
[17:43 - 17:45] Cloud API, Cloud Memory.
[17:46 - 17:47] Vamos falar do Config.
[17:48 - 17:53] Então, aqui você pode, de forma simples, né?
[17:53 - 17:58] Você consegue editar algumas configurações do seu Cloud John.
[17:58 - 18:01] Então, aqui, por exemplo, AutoCompact, ele já está ativado, né?
[18:01 - 18:03] Pela configuração que a gente fez.
[18:03 - 18:06] Reduz Emotional, Thinking Mode True, né?
[18:07 - 18:09] Fast Mode, aqui, interessante.
[18:10 - 18:12] Opus 4.6, Opus 4.6 Only.
[18:12 - 18:13] Nem estamos usando mais.
[18:13 - 18:16] Acho que deve estar defasado isso.
[18:17 - 18:18] Rewind Code Checkpoints True.
[18:18 - 18:21] Isso aqui é quando, isso é um comando bem top.
[18:22 - 18:22] Pouca gente usa.
[18:23 - 18:24] Depois eu vou explicar.
[18:25 - 18:27] Isso aqui é, na verdade, já para adiantar aqui.
[18:27 - 18:34] É quando, imagina que, pô, você está lá numa conversão longa e aí o Cloud, ele acaba cometendo um erro que você não percebeu.
[18:35 - 18:40] E aí você fez várias outras, enviou várias outras mensagens e o código virou uma bomba.
[18:40 - 18:41] Você não sabe mais o que aconteceu.
[18:41 - 18:50] Você pode usar o comando esse barra rewind para que ele volte tanto o contexto do Cloud naquele momento antes de editar o código.
[18:51 - 18:58] E ele também já, ele volta todo o seu código naquele momento antes da edição.
[18:58 - 19:00] Então, pô, isso é muito poderoso.
[19:00 - 19:02] Para várias vezes eu já utilizei, cara.
[19:02 - 19:04] Eu estava meio que doido lá.
[19:04 - 19:08] Aí eu voltei e ele reajusta o código até aquele checkpoint, tá?
[19:09 - 19:10] Então, true, isso é muito bom.
[19:14 - 19:15] Verbal use out.
[19:15 - 19:21] Acredito que isso aqui seja dele, meio que ele falar o que ele está fazendo, sabe?
[19:21 - 19:22] Tem aquelas reflexões.
[19:24 - 19:25] Terminal progress bar, ok.
[19:26 - 19:27] Não faço ideia o que é.
[19:27 - 19:29] Show turn duration, true.
[19:29 - 19:32] Default permission, mode, auto mode.
[19:33 - 19:34] Use auto mode during print.
[19:35 - 19:39] Ok, respect, git ignoring file, óbvio, né?
[19:39 - 19:42] A gente quer que ele respeite o git ignore sempre.
[19:42 - 19:45] Ship de, sei lá o que que é isso aí.
[19:45 - 19:47] Auto update channel.
[19:47 - 19:48] Ah, tá.
[19:48 - 19:50] Isso aqui é...
[19:50 - 19:51] Isso aqui é o seguinte.
[19:51 - 19:53] Tem até uma configuração lá que eu vou ajustar.
[19:54 - 19:54] Vou dar ask aqui.
[19:55 - 19:56] Só para a gente voltar, dark mode, beleza.
[19:57 - 20:00] Vamos ver isso aqui como que é o light mode.
[20:00 - 20:03] Bom, o dark mode é o que eu gosto.
[20:05 - 20:05] Vamos ver.
[20:06 - 20:08] Não mudou nada, né?
[20:08 - 20:09] Praticamente.
[20:12 - 20:13] Ah, para.
[20:13 - 20:14] O dark mode é bem mais bonito.
[20:22 - 20:24] Manter aqui para você trocar a cor.
[20:26 - 20:28] Então, deixa eu ver se é alguma coisa aqui que a gente pode falar.
[20:28 - 20:29] Editor mode.
[20:29 - 20:35] Pode alterar o modelo.
[20:39 - 20:41] Aqui conexão com algum terminal externo.
[20:42 - 20:43] Cloud em Chrome enable.
[20:44 - 20:46] Isso aqui é a outra funcionalidade lá que a gente falou nas aulas passadas.
[20:47 - 20:48] Team mode auto.
[20:48 - 20:50] A gente falou...
[20:50 - 20:52] Nós que habilitamos essa...
[20:52 - 20:52] Essa...
[20:52 - 20:52] Né?
[20:52 - 20:53] Naquela configuração.
[20:54 - 20:56] Default team mode model.
[20:56 - 21:01] Quem vai definir o team mode é o cloud ops 4.7.
[21:02 - 21:02] Então, beleza.
[21:02 - 21:04] Vou aproveitar aqui que a gente estava...
[21:04 - 21:07] Que eu estava falando do auto...
[21:07 - 21:09] Qual que era?
[21:09 - 21:10] Aqui é o output.
[21:12 - 21:14] Esse auto update channel.
[21:15 - 21:19] Isso aqui é um canal de atualização de...
[21:19 - 21:19] Que a...
[21:19 - 21:21] Que o cloud code tem com o Antropic.
[21:22 - 21:24] Então, se você desativar isso...
[21:24 - 21:25] Ele meio que ele cancela a telemetria.
[21:26 - 21:26] Tá?
[21:26 - 21:27] E é aquele problema que eu falei.
[21:27 - 21:29] Que ele para de avisar sobre erros, etc.
[21:30 - 21:31] Ele também cancela atualizações.
[21:32 - 21:33] Então...
[21:33 - 21:37] Eu vou desabilitar um negócio que a IA tinha gerado automaticamente ali.
[21:38 - 21:39] Por melhores práticas.
[21:40 - 21:42] Eu vou fazer um exit.
[21:44 - 21:46] Vou agora...
[21:46 - 21:48] Posso retornar naquele comando aqui.
[21:48 - 21:49] Dos settings.
[21:50 - 21:53] E aqui eu vou...
[21:53 - 21:57] Eu poderia comentar essa linha apenas.
[21:58 - 21:59] Desable more essential traffic.
[22:00 - 22:04] Mas eu vou apenas apagar ela.
[22:05 - 22:07] Para que fique mais limpo o código.
[22:10 - 22:10] Beleza?
[22:11 - 22:12] E aí, ctrl O para salvar.
[22:13 - 22:13] Enter.
[22:13 - 22:14] Ctrl X.
[22:14 - 22:14] Beleza.
[22:15 - 22:15] Está salvo.
[22:16 - 22:16] E aí...
[22:16 - 22:18] Vamos ver se...
[22:18 - 22:19] Fazer aqui o cloud.
[22:19 - 22:22] Vamos ver se mudou lá.
[22:24 - 22:24] Config.
[22:27 - 22:28] Temos aqui...
[22:28 - 22:31] Output Automate Channel.
[22:31 - 22:32] Está lasted.
[22:32 - 22:33] Porque acho que é a última versão.
[22:33 - 22:34] Então, mudou.
[22:34 - 22:35] Está funcionando agora.
[22:35 - 22:36] Já está de boa.
[22:36 - 22:37] Então, beleza.
[22:37 - 22:40] Você consegue alterar algumas configurações aqui com essa...
[22:40 - 22:43] com esse atalho.
[22:43 - 22:46] Vamos ver que mais que podemos utilizar aqui.
[22:46 - 22:47] Temos...
[22:47 - 22:48] Ah, o ReWid que eu falei.
[22:49 - 22:50] Então, esse...
[22:50 - 22:51] Essa sessão está limpa, né?
[22:51 - 22:52] ReWid, né?
[22:52 - 22:53] Essa sessão está limpa.
[22:53 - 22:54] Não vai...
[22:54 - 22:55] Mas ele está falando aqui, ó.
[22:55 - 22:59] Restore the code and or conversation to previous point.
[22:59 - 23:01] Que aí ele vai salvando cada sessão.
[23:02 - 23:03] Cada rodada de...
[23:03 - 23:05] Por exemplo, você manda uma com uma mensagem.
[23:05 - 23:05] Ele responde.
[23:05 - 23:06] É uma...
[23:06 - 23:07] É um checkpoint, tá?
[23:08 - 23:11] Então, aqui o que vamos fazer agora, ó.
[23:12 - 23:15] Aliás, a gente podia até ter começado com esse comando, que é o bar help.
[23:15 - 23:21] Ele vai te mostrar todos os comandos que você pode utilizar no Cláudio.
[23:21 - 23:24] Então, é para você quiser dar uma olhada aqui.
[23:24 - 23:25] Então, por exemplo...
[23:25 - 23:26] Deixa eu ver aqui.
[23:26 - 23:27] General.
[23:29 - 23:29] Temos...
[23:29 - 23:31] O que ele está falando?
[23:31 - 23:32] Ah, são...
[23:32 - 23:33] For Shell Mode.
[23:33 - 23:34] Ah, tá.
[23:34 - 23:34] Isso aqui é legal.
[23:34 - 23:35] For Comments.
[23:35 - 23:36] Arroba.
[23:36 - 23:37] For Farley Pads.
[23:38 - 23:39] For Background.
[23:39 - 23:40] Interessante isso aqui.
[23:40 - 23:42] Então, aqui...
[23:42 - 23:42] Isso aqui é bem legal.
[23:43 - 23:44] Então...
[23:44 - 23:47] To Learn Futures Most People Missed.
[23:47 - 23:48] Isso aqui é interessante.
[23:48 - 23:48] Vamos testar.
[23:48 - 23:49] Nunca tinha testado.
[23:50 - 23:53] Aqui temos alguns comandos que a gente pode utilizar.
[23:54 - 23:56] Vou abrir aqui o...
[23:56 - 23:58] Para a gente usar o VS Code.
[23:59 - 24:01] Apenas para a gente testar, né?
[24:06 - 24:07] Então...
[24:07 - 24:11] Então, aqui...
[24:11 - 24:12] Eu vou só mostrar o exemplo.
[24:13 - 24:21] Se eu colocar qualquer comando começando com esse ponto, você consegue executar um...
[24:21 - 24:23] Você executa um comando sem passar pelo cloud.
[24:23 - 24:28] Então, se eu falar oi, ele vai responder, certo?
[24:29 - 24:37] Se eu utilizar esse comando de exclamação e aí utilizar o comando git add para rodar git repository...
[24:38 - 24:38] Ah, foi mal.
[24:38 - 24:40] Esse repositório aqui não tem...
[24:40 - 24:42] Esse...
[24:42 - 24:44] Esse folder aqui não tem um repositório, né?
[24:44 - 24:45] Por isso que dá esse erro.
[24:46 - 24:48] Então, porque não tem um repositório conectado, vai dar esse erro.
[24:48 - 24:49] Então, vamos usar um outro aqui.
[24:49 - 24:50] Comando básico.
[24:50 - 24:56] Ele mostrou para mim quais arquivos tem dentro desse diretório e o cloud não respondeu.
[24:57 - 24:57] Então, é...
[24:57 - 25:03] Você meio que tira o cloud da jogada para você dar algum comando diretamente para o seu sistema, tá?
[25:04 - 25:05] Que mais estamos aqui?
[25:06 - 25:09] Então, for power, for comandos, que a gente já está testando, né?
[25:09 - 25:11] Que é a lista de comandos com barra.
[25:11 - 25:16] Então, a gente consegue aqui ativar vários comandos.
[25:17 - 25:18] Comando pra caramba.
[25:18 - 25:20] Não tem como a gente falar de todos, né?
[25:21 - 25:22] Mas tem uns simples que a gente...
[25:22 - 25:23] Ou tem alguns que a gente usa bastante.
[25:24 - 25:28] Então, temos aqui o arroba para a gente referenciar algum arquivo.
[25:29 - 25:37] Então, por exemplo, eu vou referenciar aqui o cloud e eu vou dizer, edit esse arquivo.
[25:37 - 25:48] Ou posso colocar, baseado nesse arquivo, faça x, y, z, entendeu?
[25:49 - 25:55] Então, você pode referenciar um arquivo para ancorar aquele arquivo na mensagem para o cloud acessar.
[25:55 - 25:56] Temos também...
[25:56 - 25:57] Ah, esse aqui é bem interessante.
[25:57 - 25:58] Esse aqui é novo, é recente.
[25:59 - 26:00] Se você utilizar...
[26:00 - 26:04] Digamos que você está rodando um comando que o cloud está lá na linha de raciocínio.
[26:04 - 26:07] Ele está há 10 minutos pensando, executando as coisas.
[26:08 - 26:11] E você quer executar alguma coisa em background.
[26:11 - 26:15] Ou seja, enquanto aquilo está acontecendo, você quer executar alguma outra coisa.
[26:15 - 26:18] Você vai utilizar o comando e.
[26:18 - 26:25] E aí, qualquer comando que você rodar com esse e na frente, ele vai ativar o comando em background.
[26:25 - 26:25] Tá?
[26:26 - 26:27] Então, isso é bem top.
[26:29 - 26:33] Então, isso é bem legal para você também conseguir ali velocidade de desenvolvimento.
[26:35 - 26:37] E um que eu uso bastante é o BTW.
[26:38 - 26:45] Esse BTW, você consegue mandar uma mensagem para o cloud fora da...
[26:45 - 26:46] Enquanto ele está fazendo algo.
[26:46 - 26:50] Só que é diferente do e-comercial.
[26:50 - 27:00] O e-comercial, você consegue fazer o cloud rodar algo, ativar algo, fazer algo, enquanto ele está fazendo a outra coisa.
[27:01 - 27:07] Enquanto que esse BTW, basicamente, ele te responde, mas ele não executa.
[27:07 - 27:07] Ele só...
[27:07 - 27:10] Você fala assim, ah, trava, por exemplo, já aconteceu várias vezes.
[27:10 - 27:13] Está lá, sei lá, 15 minutos rodando o comando.
[27:14 - 27:19] E aí, eu uso esse barra BTW e pergunto, travou ou está funcionando?
[27:19 - 27:21] Aí ele responde, não, está funcionando sim.
[27:22 - 27:24] Pode ficar tranquilo, só está demorando porque não sei o que lá.
[27:25 - 27:26] Então, esse é um comando bem legal também.
[27:27 - 27:35] E aqui do lado temos os comandos e aí é a lista de comandos que a gente já estava vendo lá e tem uma breve explicaçãozinha do que cada um faz.
[27:36 - 27:41] Então, barra agents, você consegue gerenciar a configuração dos agentes.
[27:41 - 27:41] Vamos ver.
[27:42 - 27:43] Isso aqui é só a listagem, né?
[27:43 - 27:48] Então, vou testar aqui no nosso outro barra agents.
[27:49 - 27:51] Consigo criar agentes por aqui.
[27:51 - 27:58] Então, aqui não tem nenhum agente rodando e eu consigo criar um agente novo do zero.
[27:59 - 28:00] Tem agente de plugin.
[28:01 - 28:03] Olha lá, bem legal isso aqui, bem interessante.
[28:03 - 28:07] Eu uso mais a questão aqui de criar um agente, né?
[28:07 - 28:16] Então, depois a gente vai ver de quando a gente quisesse, se necessário, a gente cria um agente e ele, e a gente pode usar esse atalho aqui que é bem top.
[28:16 - 28:18] Vou dar um esc para voltar.
[28:18 - 28:20] Vamos auto-compact.
[28:21 - 28:22] Isso aqui eu nunca utilizei.
[28:22 - 28:23] Vamos ver o que que é.
[28:24 - 28:28] Básico é, muito provavelmente é ao invés de você ficar...
[28:28 - 28:36] Deixa eu ver, tem alguns comandos que eu acho que é limitado aonde você está.
[28:36 - 28:37] É, é isso aí, está vendo?
[28:37 - 28:43] Tem, achamos um comando que não funciona no VS Code.
[28:46 - 28:47] Não, é auto-compact.
[28:49 - 28:49] É, não tem.
[28:50 - 28:53] Então, esse comando é exclusivo para o CLI.
[28:54 - 28:57] Então, aqui a gente consegue começar a ver que existem realmente diferenças.
[28:57 - 29:02] E quando você, da forma, qual ferramenta ou qual forma você escolhe para trabalhar.
[29:02 - 29:04] Então, aqui temos, deixa eu ver.
[29:05 - 29:10] Você pode colocar auto, ele vai fazer o auto-compact automaticamente.
[29:10 - 29:16] Aqui, você pode definir quando ficar em 100 mil tokens, ele vai fazer a compactação.
[29:16 - 29:20] 200 mil, 300 mil, 400 mil, até provavelmente um milhão.
[29:20 - 29:22] Então, deixa eu ver.
[29:22 - 29:31] Se você sobrescrever a regra do auto, você pode ter um aumento no caso de tokens, especialmente em sessões longas.
[29:31 - 29:33] Então, o recomendado é deixar em auto.
[29:34 - 29:36] Vamos só voltar na parte lá dos help.
[29:36 - 29:38] A gente estava aqui, auto-compact.
[29:38 - 29:39] E aí, galera?
[29:39 - 29:40] Pô, recomendo.
[29:41 - 29:41] Vamos ver.
[29:41 - 29:41] Color.
[29:42 - 29:43] Vamos ver esse barra color aqui.
[29:44 - 29:47] Recomendo que vocês deem uma olhada.
[29:47 - 29:48] Então, vamos lá.
[29:48 - 29:49] Color.
[29:50 - 29:50] Red.
[29:53 - 29:54] Ficou legal, né?
[29:54 - 29:55] Pô, top, cara.
[29:55 - 29:58] Eu gosto das personalizações de bobagem.
[29:59 - 29:59] Color.
[30:00 - 30:01] Deixa eu ver que cor temos aqui.
[30:03 - 30:05] Quero colocar...
[30:05 - 30:07] Eu gosto do red mesmo.
[30:07 - 30:07] Vamos ver a cor.
[30:08 - 30:08] Blue.
[30:10 - 30:11] Barra color.
[30:13 - 30:13] Green.
[30:15 - 30:16] Então, eu falei alguns.
[30:16 - 30:17] Vou voltar aqui.
[30:17 - 30:18] Deixa eu ver aqui.
[30:18 - 30:19] Se tem um default.
[30:21 - 30:23] Quero origin pink.
[30:23 - 30:24] Vamos ver se é...
[30:24 - 30:26] É, tá.
[30:26 - 30:27] Gostei do red.
[30:30 - 30:31] Beleza?
[30:31 - 30:33] Então, a gente consegue...
[30:33 - 30:37] E eu recomendo que você depois dê uma olhada aqui em todos os comandos,
[30:37 - 30:44] porque é impossível falar de todos aqui que nós temos, que a gente pode utilizar.
[30:45 - 30:46] Então, vamos ver.
[30:46 - 30:47] Configura Sruge.
[30:47 - 30:47] Usei.
[30:48 - 30:51] Export the current observation for a file or clipboard.
[30:51 - 30:52] É interessante.
[30:52 - 30:53] Então, doctor.
[30:53 - 30:57] Diagnose and verify your code installation settings.
[30:58 - 30:58] Diff.
[30:58 - 31:02] View and commitment changes and return diffs.
[31:02 - 31:04] Bom, tem bastante coisa aqui relacionada ao GitHub, né?
[31:05 - 31:06] Fast.
[31:06 - 31:07] Então, fast mode.
[31:08 - 31:09] Feedbacks.
[31:09 - 31:11] Permit feedback about cloud code.
[31:11 - 31:12] Focus.
[31:13 - 31:14] View show only.
[31:14 - 31:15] Prompt summary.
[31:16 - 31:17] Help.
[31:17 - 31:17] Que a gente já viu.
[31:17 - 31:18] Hooks.
[31:18 - 31:18] View hooks.
[31:19 - 31:20] Configuration for two events.
[31:20 - 31:20] Edo.
[31:21 - 31:21] Ege.
[31:22 - 31:23] Manage ege integrations.
[31:23 - 31:24] Init.
[31:24 - 31:24] Que a gente já falou.
[31:26 - 31:26] Reports.
[31:27 - 31:28] Analysis for a protocol session.
[31:30 - 31:31] Generator reports.
[31:31 - 31:31] Install GitHub.
[31:31 - 31:32] App App.
[31:32 - 31:32] Install.
[31:32 - 31:33] Install.
[31:33 - 31:33] Login.
[31:37 - 31:37] Login.
[31:37 - 31:38] Entrofic account.
[31:38 - 31:39] Ah, isso aqui é legal.
[31:39 - 31:40] Se você...
[31:40 - 31:43] Você pode logar com a sua conta, né?
[31:44 - 31:45] E deslogar também.
[31:46 - 31:46] Então...
[31:46 - 31:47] Mas, pô.
[31:47 - 31:48] Tem muita coisa legal.
[31:48 - 31:48] Tem muita coisa legal.
[31:48 - 31:49] Dá pra passar mó tempão aqui.
[31:50 - 31:51] Mobile show.
[31:51 - 31:52] Your QR code download.
[31:52 - 31:53] Cloud mobile app.
[31:54 - 31:55] Tem coisa que é meio inútil.
[31:56 - 31:56] Vamos ver.
[31:57 - 31:57] Permissions.
[31:58 - 31:58] Barra.
[32:01 - 32:02] Permissions.
[32:03 - 32:04] Ah, aqui é...
[32:04 - 32:06] Tem as permissões que o Cloud tem acesso.
[32:06 - 32:07] Então...
[32:08 - 32:08] Alô.
[32:09 - 32:12] E você também pode, depois que você criar...
[32:12 - 32:17] Por exemplo, quando você cria uma skill, você pode ativar ela usando o comando.
[32:18 - 32:21] Então, por exemplo, eu vou...
[32:21 - 32:23] Deixa eu lembrar aqui onde é que eu tenho essa skill.
[32:24 - 32:26] Utilizar aqui o barra exit.
[32:27 - 32:27] Clear.
[32:28 - 32:30] Aqui eu vou...
[32:30 - 32:33] Vou dar um barra clear, só um clear pra dar uma limpada.
[32:34 - 32:35] E agora...
[32:35 - 32:37] CD dois pontos...
[32:38 - 32:38] Cloud.
[32:39 - 32:40] Instalamos a...
[32:40 - 32:41] A gente...
[32:41 - 32:42] Eu transferi uma...
[32:42 - 32:46] Uma tool, uma skill pra dentro desse repositório.
[32:46 - 32:48] Pra dentro desse diretório, melhor dizendo.
[32:49 - 32:52] E aqui eu vou agora usar o comando barra commit.
[32:53 - 32:53] E veja.
[32:53 - 32:55] Agora o barra commit aparece.
[32:56 - 32:58] Esse barra commit, ele é muito útil.
[32:58 - 32:59] Uma skill personalizada.
[32:59 - 33:01] Que ele vai...
[33:01 - 33:03] Ele analisa tudo que ele fez naquela sessão de mudança.
[33:03 - 33:04] E ele cria já um commit.
[33:05 - 33:07] Pra você depois puxar lá pro seu repositório.
[33:08 - 33:09] Então, essa aula...
[33:09 - 33:10] Essa aula ficou meio grande.
[33:10 - 33:11] Mas...
[33:11 - 33:11] Foi...
[33:11 - 33:13] Acho que foi bastante proveitosa.
[33:14 - 33:14] E...
[33:14 - 33:15] Falamos aí dos...
[33:15 - 33:17] Lá dos...
[33:17 - 33:18] Dos comandos.
[33:18 - 33:22] E na próxima aula nós vamos, então, começar de fato a desenvolver nosso projeto.
[33:22 - 33:23] Estou à disposição.
[33:23 - 33:24] Fiquem com Deus.
[33:24 - 33:25] E até a próxima.

---

## 📄 Transcrição Integral Contínua

Fala pessoal, bem-vindos a mais uma aula aqui do nosso treinamento. Como vocês podem ver, eu estou mostrando aqui as três opções que temos para a gente trabalhar. Então, o CLI, temos o VS Code e temos também o Cloud Desktop.
E a escolha que você vai fazer de qual deles você vai utilizar vai depender, como eu já falei, da sua familiaridade, principalmente, se você já está acostumado com algum deles e o seu nível, talvez, de nível de dev.
Então, se você é um empreendedor full que não teve muito contato com o desenvolvimento, talvez você prefira o chat ou o VS Code.
Se você é um sênior, um desenvolvedor sênior, talvez você esteja mais acostumado com linha de comando, né, o CLI.
Você vai conseguir praticamente ter o mesmo resultado com os três.
A questão é, como eu já expliquei na aula passada, que você tem algumas limitações com o Cloud, aqui o Cloud Desktop,
mas ele é muito mais simples e intuitivo, talvez, de usar.
Aqui você tem uma curva de aprendizado um pouco maior.
Uma questão aqui que eu percebi também é que o Cloud Desktop, ele tem algumas opções de, algumas menos opções de comandos, tá?
Então, aqui nós temos várias opções todas.
Aqui, nesses dois aqui, a gente praticamente tem as mesmas, tá?
Então, eu vou utilizar o CLI aqui só para exemplificar os comandos que nós temos, que a gente pode utilizar.
Os principais comandos são muitos comandos, eu vou usar, eu vou citar aqui alguns, tá?
Que eu utilizo mais no dia a dia.
Então, aqui, por exemplo, se eu usar o comando aqui resume, não existe esse comando aqui, tá?
O resume, ele é, aliás, deixa eu só para não falar besteira, porque eu estou numa conversa, uma conversa nova, né?
De um projeto novo, que não existe chat ainda.
Deixa eu pegar aqui alguma que eu já tenha feito.
É, não tem resume mesmo, tá?
Só conferir a última aqui.
É, não tem resume aqui, tá?
O que que é o resume?
Eu vou utilizar esse aqui no CLI para mostrar.
Vou ativar, primeiramente, o cloud, né?
Tá aqui.
E agora eu vou utilizar o resume.
Tá vendo que ele aparece?
Quando eu clicar em resume, ele aparece a última, as últimas conversas que eu tive.
Então, eu posso, claro, imagina que, pô, eu tô, sei lá, agora é nove horas.
Imagina que ontem eu fiquei, por exemplo, até duas horas da manhã gravando conteúdo.
Se eu tivesse, eu tô ali fazendo alguma coisa e eu, pô, tô muito cansado, amanhã eu penso nisso,
igual realmente aconteceu.
E aí, pô, eu posso, no dia seguinte, simplesmente voltar na conversa que eu tava.
É que aqui esse projeto é novo, então não tem nada.
Mas, por exemplo, eu vou aqui, vou ask pra voltar e eu vou falar pra ele aqui.
Deixa eu, aliás, deixa eu ver se eu consigo aproveitar algum comando.
É, init.
Vou utilizar o comando init, tá?
Esse é o principal comando que você vai utilizar quando você inicia o projeto novo.
O init, basicamente, ele vai analisar o projeto que você tem ali
e vai criar o Cloud MD baseado na estrutura do seu projeto.
Ele não vai criar arquivos lá de configurações, sessions e outros que a gente tem dentro do ponto Cloud.
Mas ele vai criar o Cloud MD baseado no projeto.
Então, se você já tem um projeto que você criou, que já tá em andamento, né,
que você ali tá, já tá desenvolvendo, você vai digitar o barra init e ele vai já trazer,
ele vai fazer uma análise do seu projeto e trazer ali, criar o Cloud MD pra você já da forma correta.
Então, eu vou rodar o init.
Abri a janela aqui.
Tá, cheio de perna longa.
Ele vai explorar o projeto.
Aqui, ó.
Tá vendo que eu tinha, acho que eu tinha comentado numa outra aula, não sei se foi pro vídeo,
mas que eu uso o meu plano, é o max, né, que é o máximo que tem do plano.
E eu tô com essa semana, pela primeira vez, apareceu essa mensagem aí de limite semanal.
Mas vai, hoje é sábado que eu tô gravando, reseta às três da manhã.
Então, é, vale a pena pra mim, como eu já acho que comentei também.
Então, aí viu, que é um Starter, um Cloud Starter Pack, que não tem muitos arquivos aqui.
Então, ele vai criar um Cloud MD genérico, placeholder, e vai, já pronto, ele criou aqui.
Então, o Cloud MD has been re-har, ele reescreveu.
Então, beleza, ele fez, e aí, se a gente quiser saber o conteúdo, eu posso aqui dar um barra exit,
e agora, fazer um cat.
Cloud, ops, ele é case-insenture, então é cloud.md, e aí a gente consegue ver o que ele criou, tá?
Então, tá tudo aqui.
O que ele criou aqui tá legal, beleza, não vou analisar.
Mas, ele como foi um processo, foi um Cloud MD básico, porque não tem nada no projeto, só tem o Starter Pack.
Então, agora, só pra voltar, vou usar o Cloud novamente, e vou usar o comando resume,
só pra exemplificar novamente aqui, ó.
Tá vendo? As duas conversas que a gente teve, eu posso voltar nessa conversa aqui.
Beleza, vou voltar nessa conversa do resume.
E aí, digamos que essa conversa esteja muito grande, e tá, ia, ia, ela tá, pô, já tá meio respondendo esquisito,
ou então, que eu já iniciei, eu finalizei uma tarefa que eu tava fazendo, uma task,
e agora eu vou iniciar uma nova tarefa.
Então, sempre, quando você for iniciar tarefas diferentes, inicie uma nova sessão.
Uma das formas de você iniciar uma, entre as mesmas, iniciar uma sessão nova,
é você usar o comando barra clear.
Ele vai limpar toda a, o histórico, sem preservar nada.
E a partir daí, você pode voltar a fazer alguma coisa.
Você tem também o comando, mais ou menos na mesma linha, que é o compact.
Esse comando, ele vai resumir, de forma otimizada, o histórico da conversa.
Então, você pode utilizar ele quando você tá numa tarefa longa,
você tá lá, executando uma mesma tarefa durante muito tempo,
e o contexto começa a ficar muito grande.
E quando o contexto fica grande, você tem dois principais problemas,
que é, o primeiro, é que começa a gastar muito.
Então, quanto mais tokens tem na sessão, mais caro fica.
Então, quanto mais tokens tem na sessão, mais caro ela vai ficar,
e você vai gastar mais dinheiro, e o seu, a sua, seu, seu limite, né,
o seu limite ali de uso semanal, e também diário, ele expira muito mais rápido.
Então, você usa o compact pra isso, e além o outro fator, né, que eu citei só um,
você, quando você tem uma sessão muito longa, um contexto muito grande,
aí ela começa a se confundir, ela começa a se perder.
Aquilo que você já fez lá atrás, ela não tá mais considerando.
Então, você também é sempre bom você manter o contexto sempre otimizado e menor.
Então, esse é o compact.
Bruno, como eu faço pra saber o meu, quanto tá de contexto?
Quanto que eu já gastei?
Você vai usar o comando barra config.
Beleza?
Pô, perdão, é que eu tinha visto ele ali, depois a gente vai falar dele.
Você vai usar o comando barra contest.
E aí, você sobe um pouquinho, você vai ver quanto que você tem ali de tokens com o modelo que tá utilizando.
Tá usando o 4.6, porque eu tô usando o Opus Plane, lembra?
O Opus Plane, ele vai executar, ele vai usar o Sonnet pra qualquer coisa, e o Opus só pra planejar.
Então, aqui você consegue saber.
E ó, o System Prompt, que é o prompt que a IA usa pra gerar respostas.
Tem 5.9, 5.900 tokens.
Tem aqui os Prompt de Tools.
Então, sempre é esse Prompt de Tools também.
O System Tools, que é o prompt das ferramentas que ele pode utilizar.
Os Custom Agents, que são também os agentes que ele cria, ou você cria lá no ponto cloud barra Agents.
Você pode criar lá os seus sub-agents.
Ou ele cria também, mas durante algum processo que tá ativado lá aquela funcionalidade do cloud criar times de agentes.
Temos aqui também Memory Files, que são os arquivos, né, que você tem ali, de arquivo que você pede às vezes pra ele ler, que você envia um PDF, ou que pesquisa na internet, alguma coisa assim.
Ele pode criar um arquivo MD lá.
As Skills, que são aquele que a gente já sabe o que é, né, que são as habilidades especiais que a gente dá pro cloud pra ele executar.
As Mensagens, que é onde você vai acumular token mais rápido.
E aqui o espaço livre tem 70% do espaço livre, considerando que eu estou utilizando o Sonnet, que é só 200 mil tokens de espaço.
O Opus, ele vai ter aqui, o Opus normal vai ter também acho que 200 mil tokens.
E tem o Opus 1 milhão, e tem o Opus que tem 1 milhão de tokens, que é o Opus quando você tá com a telemetria ligada.
Então, esse aqui é só um pouco de como é que funciona a memória.
E aí, isso mostra pra gente que a gente não pode encher o cloud de, né, no nosso projeto de tools, né.
Ah, eu quero o máximo de tools aí que a galera fala.
30, 30 Skills que vão transformar seu cloud, não sei o quê.
Tudo isso que a galera divulga é mais marketing, tá.
Então, você tem que saber exatamente quais Skills, as Tools, quais os Hooks, quais agentes que você realmente precisa
pra que você mantenha sempre isso otimizado.
Então, a parte do nosso trabalho como desenvolvedor é você manter os custos mais baixos possíveis, sem perder a qualidade.
Então, aqui e aqui são também MCPs, tá.
Então, o MCP do Canva, que vocês já sabem o que que é.
Não do Canva especificamente, mas já sabem o que é o MCP.
Do Google Drive, do Meta Ads, que eu baixei pra fazer o vídeo que eu já gravei.
Nesse momento que eu tô gravando agora, eu já gravei a aula lá que eu crio o projeto dos agentes de Facebook.
E, enfim, tem outros MCPs aqui, a plugin da Verso, e aí você consegue dar uma analisada aqui, os plugins, outras coisas que você pode.
Aqui, Sugestions, Memory Files Using This Car.
Save, tararã.
Save, tá, ele tá falando pra eu conseguir.
Vamos ver aqui, já aproveitar e usar o outro comando.
Memory.
Bom, galera, eu dei uma limpada aqui no terminal, que tava muito, começando a ficar cheio de coisa.
Então, agora a gente tava em barra memory, né.
Então, aqui, barra memory.
Esse arquivo, ele mostra, eu tava também consultando a documentação.
Esse arquivo, ele mostra basicamente o que que o seu cloud daquela seção tá utilizando na memória.
Tá, então ele tá utilizando regras de segurança.
Isso aqui são arquivos que são salvos a nível do meu usuário, não desse projeto.
Por que que a gente sabe disso?
Por causa desse símbolo aqui, que ele diz que ele aponta lá pra raiz dos arquivos que o cloud tá instalado,
e é fora desse projeto.
E aí você consegue saber o que que, né, quais memórias estão sendo utilizadas.
E aí você pode, por exemplo, eu posso, se eu clicar em Enter aqui, ele vai abrir no VS Code.
E ele tá vazio, tá, só de, mas, você pode, depois, minimizar, se esse arquivo tá muito grande,
você pode otimizar ele, né, alguma coisa desse tipo, para que você economize memória.
E aqui, posso fechar.
E aí, provavelmente, ele abriria, se não tivesse o VS Code instalado, ele ia solicitar pra qual o editor de texto que ele ia abrir.
Poderia abrir, inclusive, nesse negócio de nota aqui, TXT normal.
Então, só ele abriu ali porque já tá no jeito.
Já tá configurado pra isso.
E aí, aproveitando o ensejo, que a gente tá falando de memory,
nós podemos também acrescentar duas features que são bem interessantes.
Vou só sair aqui, você pode ctrl-c duas vezes, ou usar o comando barra exit.
E aí, eu posso, deixa ele tá em settings, vou fazer um cat.
Eu posso, eu não preciso acessar o Cloud MD pra usar o cat, na verdade, nem o nano.
Eu posso fazer o caminho do arquivo.
Então, o cat é pra mostrar o texto e o nano é pra editar.
Então, eu vou digitar o nano.
Nano, e eu quero acessar o ponto cloud barra settings json.
Pronto, ele abriu aqui, não preciso ficar navegando.
E aí, aqui, eu vou adicionar o seguinte.
Aqui, eu posso adicionar logo abaixo do model.
Então, aqui, vou colocar auto, comando auto, memory, enable, fecha aqui, parênteses, dois pontos, true, que é boleia, né, que é true ou false, só.
E aí, esse comando, ele permite que o Cloud, ele automaticamente, durante a sessão, ele salve a...
Ele salve... Ele registre coisas na memória dele quando ele identificar que é importante.
Então, por exemplo, decisões arquiteturais.
E você... Ou resolução de bugs.
Então, ele, pô, descobriu como resolver um problema ali que estava demorando para resolver.
E aí, o Cloud, ele, a partir de quando você ativa esse comando, ele vai identificar que aquilo é relevante para o projeto.
Ou se aquilo acontece várias... Se aconteceu várias vezes durante a conversa.
E ele vai salvar aquilo na memória do projeto.
Da memória dele no projeto.
Então, isso também é muito bom para você deixar o Cloud cada vez mais inteligente lá no...
Quando você está desenvolvendo o seu projeto.
E aqui também temos uma outra funcionalidade que é bem legal, que é a AutoDreamEnable.
Fecha, dois pontos, true também.
Beleza, só alinhadinho aqui.
Então, com esse comando, o AutoDreamEnable, ele, quando ele estiver com um contexto muito grande,
a memória do projeto, ele automaticamente, ele começa a otimizar essa memória como se fosse um ser humano dormindo.
Pelo menos essa foi a inspiração lá dos engenheiros.
Imagina que você teve um dia difícil, que você, pô, fez muita coisa, você, sabe, fez várias coisas diferentes, você está cansado.
E muita coisa na cabeça.
E você dorme e você acorda no dia seguinte com a mente limpa, com a mente tranquila.
Você até, às vezes, consegue resolver problemas que você estava com dificuldade no dia anterior.
Então, esse AutoDreamEnable, ele faz mais ou menos isso.
Ele tenta gerar ali uma consolidação do contexto do projeto, quando ele começa a ficar muito grande e pesado, digamos assim.
Então, aqui, nós, com esses dois comandos, a gente consegue ter grandes bônus de performance e de economia também.
Então, quanto menos contexto acumulado, mais otimizado é o cloud, né?
E também, principalmente, quando o contexto é muito grande, com coisa inútil e que não serve de fato para o projeto.
Então, quanto mais a gente consegue resumir de forma otimizada, mais performático, mais eficiente o cloud fica.
Então, aqui, para a gente salvar, Ctrl O, Enter, Ctrl X para sair.
Beleza.
Então, falamos aí de, fizemos algumas edições referentes à memória.
Agora, vamos voltar para o Cloud.
Falamos do Memory.
Deixa eu ver se tem alguma coisa aqui interessante de falar.
Cloud API, Cloud Memory.
Vamos falar do Config.
Então, aqui você pode, de forma simples, né?
Você consegue editar algumas configurações do seu Cloud John.
Então, aqui, por exemplo, AutoCompact, ele já está ativado, né?
Pela configuração que a gente fez.
Reduz Emotional, Thinking Mode True, né?
Fast Mode, aqui, interessante.
Opus 4.6, Opus 4.6 Only.
Nem estamos usando mais.
Acho que deve estar defasado isso.
Rewind Code Checkpoints True.
Isso aqui é quando, isso é um comando bem top.
Pouca gente usa.
Depois eu vou explicar.
Isso aqui é, na verdade, já para adiantar aqui.
É quando, imagina que, pô, você está lá numa conversão longa e aí o Cloud, ele acaba cometendo um erro que você não percebeu.
E aí você fez várias outras, enviou várias outras mensagens e o código virou uma bomba.
Você não sabe mais o que aconteceu.
Você pode usar o comando esse barra rewind para que ele volte tanto o contexto do Cloud naquele momento antes de editar o código.
E ele também já, ele volta todo o seu código naquele momento antes da edição.
Então, pô, isso é muito poderoso.
Para várias vezes eu já utilizei, cara.
Eu estava meio que doido lá.
Aí eu voltei e ele reajusta o código até aquele checkpoint, tá?
Então, true, isso é muito bom.
Verbal use out.
Acredito que isso aqui seja dele, meio que ele falar o que ele está fazendo, sabe?
Tem aquelas reflexões.
Terminal progress bar, ok.
Não faço ideia o que é.
Show turn duration, true.
Default permission, mode, auto mode.
Use auto mode during print.
Ok, respect, git ignoring file, óbvio, né?
A gente quer que ele respeite o git ignore sempre.
Ship de, sei lá o que que é isso aí.
Auto update channel.
Ah, tá.
Isso aqui é...
Isso aqui é o seguinte.
Tem até uma configuração lá que eu vou ajustar.
Vou dar ask aqui.
Só para a gente voltar, dark mode, beleza.
Vamos ver isso aqui como que é o light mode.
Bom, o dark mode é o que eu gosto.
Vamos ver.
Não mudou nada, né?
Praticamente.
Ah, para.
O dark mode é bem mais bonito.
Manter aqui para você trocar a cor.
Então, deixa eu ver se é alguma coisa aqui que a gente pode falar.
Editor mode.
Pode alterar o modelo.
Aqui conexão com algum terminal externo.
Cloud em Chrome enable.
Isso aqui é a outra funcionalidade lá que a gente falou nas aulas passadas.
Team mode auto.
A gente falou...
Nós que habilitamos essa...
Essa...
Né?
Naquela configuração.
Default team mode model.
Quem vai definir o team mode é o cloud ops 4.7.
Então, beleza.
Vou aproveitar aqui que a gente estava...
Que eu estava falando do auto...
Qual que era?
Aqui é o output.
Esse auto update channel.
Isso aqui é um canal de atualização de...
Que a...
Que o cloud code tem com o Antropic.
Então, se você desativar isso...
Ele meio que ele cancela a telemetria.
Tá?
E é aquele problema que eu falei.
Que ele para de avisar sobre erros, etc.
Ele também cancela atualizações.
Então...
Eu vou desabilitar um negócio que a IA tinha gerado automaticamente ali.
Por melhores práticas.
Eu vou fazer um exit.
Vou agora...
Posso retornar naquele comando aqui.
Dos settings.
E aqui eu vou...
Eu poderia comentar essa linha apenas.
Desable more essential traffic.
Mas eu vou apenas apagar ela.
Para que fique mais limpo o código.
Beleza?
E aí, ctrl O para salvar.
Enter.
Ctrl X.
Beleza.
Está salvo.
E aí...
Vamos ver se...
Fazer aqui o cloud.
Vamos ver se mudou lá.
Config.
Temos aqui...
Output Automate Channel.
Está lasted.
Porque acho que é a última versão.
Então, mudou.
Está funcionando agora.
Já está de boa.
Então, beleza.
Você consegue alterar algumas configurações aqui com essa...
com esse atalho.
Vamos ver que mais que podemos utilizar aqui.
Temos...
Ah, o ReWid que eu falei.
Então, esse...
Essa sessão está limpa, né?
ReWid, né?
Essa sessão está limpa.
Não vai...
Mas ele está falando aqui, ó.
Restore the code and or conversation to previous point.
Que aí ele vai salvando cada sessão.
Cada rodada de...
Por exemplo, você manda uma com uma mensagem.
Ele responde.
É uma...
É um checkpoint, tá?
Então, aqui o que vamos fazer agora, ó.
Aliás, a gente podia até ter começado com esse comando, que é o bar help.
Ele vai te mostrar todos os comandos que você pode utilizar no Cláudio.
Então, é para você quiser dar uma olhada aqui.
Então, por exemplo...
Deixa eu ver aqui.
General.
Temos...
O que ele está falando?
Ah, são...
For Shell Mode.
Ah, tá.
Isso aqui é legal.
For Comments.
Arroba.
For Farley Pads.
For Background.
Interessante isso aqui.
Então, aqui...
Isso aqui é bem legal.
Então...
To Learn Futures Most People Missed.
Isso aqui é interessante.
Vamos testar.
Nunca tinha testado.
Aqui temos alguns comandos que a gente pode utilizar.
Vou abrir aqui o...
Para a gente usar o VS Code.
Apenas para a gente testar, né?
Então...
Então, aqui...
Eu vou só mostrar o exemplo.
Se eu colocar qualquer comando começando com esse ponto, você consegue executar um...
Você executa um comando sem passar pelo cloud.
Então, se eu falar oi, ele vai responder, certo?
Se eu utilizar esse comando de exclamação e aí utilizar o comando git add para rodar git repository...
Ah, foi mal.
Esse repositório aqui não tem...
Esse...
Esse folder aqui não tem um repositório, né?
Por isso que dá esse erro.
Então, porque não tem um repositório conectado, vai dar esse erro.
Então, vamos usar um outro aqui.
Comando básico.
Ele mostrou para mim quais arquivos tem dentro desse diretório e o cloud não respondeu.
Então, é...
Você meio que tira o cloud da jogada para você dar algum comando diretamente para o seu sistema, tá?
Que mais estamos aqui?
Então, for power, for comandos, que a gente já está testando, né?
Que é a lista de comandos com barra.
Então, a gente consegue aqui ativar vários comandos.
Comando pra caramba.
Não tem como a gente falar de todos, né?
Mas tem uns simples que a gente...
Ou tem alguns que a gente usa bastante.
Então, temos aqui o arroba para a gente referenciar algum arquivo.
Então, por exemplo, eu vou referenciar aqui o cloud e eu vou dizer, edit esse arquivo.
Ou posso colocar, baseado nesse arquivo, faça x, y, z, entendeu?
Então, você pode referenciar um arquivo para ancorar aquele arquivo na mensagem para o cloud acessar.
Temos também...
Ah, esse aqui é bem interessante.
Esse aqui é novo, é recente.
Se você utilizar...
Digamos que você está rodando um comando que o cloud está lá na linha de raciocínio.
Ele está há 10 minutos pensando, executando as coisas.
E você quer executar alguma coisa em background.
Ou seja, enquanto aquilo está acontecendo, você quer executar alguma outra coisa.
Você vai utilizar o comando e.
E aí, qualquer comando que você rodar com esse e na frente, ele vai ativar o comando em background.
Tá?
Então, isso é bem top.
Então, isso é bem legal para você também conseguir ali velocidade de desenvolvimento.
E um que eu uso bastante é o BTW.
Esse BTW, você consegue mandar uma mensagem para o cloud fora da...
Enquanto ele está fazendo algo.
Só que é diferente do e-comercial.
O e-comercial, você consegue fazer o cloud rodar algo, ativar algo, fazer algo, enquanto ele está fazendo a outra coisa.
Enquanto que esse BTW, basicamente, ele te responde, mas ele não executa.
Ele só...
Você fala assim, ah, trava, por exemplo, já aconteceu várias vezes.
Está lá, sei lá, 15 minutos rodando o comando.
E aí, eu uso esse barra BTW e pergunto, travou ou está funcionando?
Aí ele responde, não, está funcionando sim.
Pode ficar tranquilo, só está demorando porque não sei o que lá.
Então, esse é um comando bem legal também.
E aqui do lado temos os comandos e aí é a lista de comandos que a gente já estava vendo lá e tem uma breve explicaçãozinha do que cada um faz.
Então, barra agents, você consegue gerenciar a configuração dos agentes.
Vamos ver.
Isso aqui é só a listagem, né?
Então, vou testar aqui no nosso outro barra agents.
Consigo criar agentes por aqui.
Então, aqui não tem nenhum agente rodando e eu consigo criar um agente novo do zero.
Tem agente de plugin.
Olha lá, bem legal isso aqui, bem interessante.
Eu uso mais a questão aqui de criar um agente, né?
Então, depois a gente vai ver de quando a gente quisesse, se necessário, a gente cria um agente e ele, e a gente pode usar esse atalho aqui que é bem top.
Vou dar um esc para voltar.
Vamos auto-compact.
Isso aqui eu nunca utilizei.
Vamos ver o que que é.
Básico é, muito provavelmente é ao invés de você ficar...
Deixa eu ver, tem alguns comandos que eu acho que é limitado aonde você está.
É, é isso aí, está vendo?
Tem, achamos um comando que não funciona no VS Code.
Não, é auto-compact.
É, não tem.
Então, esse comando é exclusivo para o CLI.
Então, aqui a gente consegue começar a ver que existem realmente diferenças.
E quando você, da forma, qual ferramenta ou qual forma você escolhe para trabalhar.
Então, aqui temos, deixa eu ver.
Você pode colocar auto, ele vai fazer o auto-compact automaticamente.
Aqui, você pode definir quando ficar em 100 mil tokens, ele vai fazer a compactação.
200 mil, 300 mil, 400 mil, até provavelmente um milhão.
Então, deixa eu ver.
Se você sobrescrever a regra do auto, você pode ter um aumento no caso de tokens, especialmente em sessões longas.
Então, o recomendado é deixar em auto.
Vamos só voltar na parte lá dos help.
A gente estava aqui, auto-compact.
E aí, galera?
Pô, recomendo.
Vamos ver.
Color.
Vamos ver esse barra color aqui.
Recomendo que vocês deem uma olhada.
Então, vamos lá.
Color.
Red.
Ficou legal, né?
Pô, top, cara.
Eu gosto das personalizações de bobagem.
Color.
Deixa eu ver que cor temos aqui.
Quero colocar...
Eu gosto do red mesmo.
Vamos ver a cor.
Blue.
Barra color.
Green.
Então, eu falei alguns.
Vou voltar aqui.
Deixa eu ver aqui.
Se tem um default.
Quero origin pink.
Vamos ver se é...
É, tá.
Gostei do red.
Beleza?
Então, a gente consegue...
E eu recomendo que você depois dê uma olhada aqui em todos os comandos,
porque é impossível falar de todos aqui que nós temos, que a gente pode utilizar.
Então, vamos ver.
Configura Sruge.
Usei.
Export the current observation for a file or clipboard.
É interessante.
Então, doctor.
Diagnose and verify your code installation settings.
Diff.
View and commitment changes and return diffs.
Bom, tem bastante coisa aqui relacionada ao GitHub, né?
Fast.
Então, fast mode.
Feedbacks.
Permit feedback about cloud code.
Focus.
View show only.
Prompt summary.
Help.
Que a gente já viu.
Hooks.
View hooks.
Configuration for two events.
Edo.
Ege.
Manage ege integrations.
Init.
Que a gente já falou.
Reports.
Analysis for a protocol session.
Generator reports.
Install GitHub.
App App.
Install.
Install.
Login.
Login.
Entrofic account.
Ah, isso aqui é legal.
Se você...
Você pode logar com a sua conta, né?
E deslogar também.
Então...
Mas, pô.
Tem muita coisa legal.
Tem muita coisa legal.
Dá pra passar mó tempão aqui.
Mobile show.
Your QR code download.
Cloud mobile app.
Tem coisa que é meio inútil.
Vamos ver.
Permissions.
Barra.
Permissions.
Ah, aqui é...
Tem as permissões que o Cloud tem acesso.
Então...
Alô.
E você também pode, depois que você criar...
Por exemplo, quando você cria uma skill, você pode ativar ela usando o comando.
Então, por exemplo, eu vou...
Deixa eu lembrar aqui onde é que eu tenho essa skill.
Utilizar aqui o barra exit.
Clear.
Aqui eu vou...
Vou dar um barra clear, só um clear pra dar uma limpada.
E agora...
CD dois pontos...
Cloud.
Instalamos a...
A gente...
Eu transferi uma...
Uma tool, uma skill pra dentro desse repositório.
Pra dentro desse diretório, melhor dizendo.
E aqui eu vou agora usar o comando barra commit.
E veja.
Agora o barra commit aparece.
Esse barra commit, ele é muito útil.
Uma skill personalizada.
Que ele vai...
Ele analisa tudo que ele fez naquela sessão de mudança.
E ele cria já um commit.
Pra você depois puxar lá pro seu repositório.
Então, essa aula...
Essa aula ficou meio grande.
Mas...
Foi...
Acho que foi bastante proveitosa.
E...
Falamos aí dos...
Lá dos...
Dos comandos.
E na próxima aula nós vamos, então, começar de fato a desenvolver nosso projeto.
Estou à disposição.
Fiquem com Deus.
E até a próxima.
