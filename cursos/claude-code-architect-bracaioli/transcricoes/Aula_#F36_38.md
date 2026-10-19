---
tipo: transcricao-aula
curso: Claude Code Architect
especialista: Bruno Bracaioli
modulo: "06. Módulo 2 - Configurações"
tag: "#F36"
message_id: 38
duracao_minutos: 9.2
tamanho_mb: 107.65
atualizado: 2026-10-19
---

# #F36 02. CLAUDE.md O Coração da Configuração

- **Curso:** [[cursos/claude-code-architect-bracaioli/CURSO|Claude Code Architect (Bruno Bracaioli)]]
- **Módulo:** `06. Módulo 2 - Configurações`
- **Duração:** `9.2 min` | **Tamanho do Arquivo Original:** `107.65 MB`
- **Cérebro de Referência:** [[cerebros_referencias/Bruno_Bracaioli/PERFIL_E_FRAMEWORKS|Dossiê Bruno Bracaioli]]
- **Voltar ao Índice:** [[cursos/claude-code-architect-bracaioli/00_INDICE_CLAUDE_CODE_ARCHITECT|Índice de Aulas]]

---

## ⏱️ Transcrição Detalhada com Carimbos de Tempo

[00:00 - 00:10] Fala pessoal, bem-vindos a mais uma aula aqui do nosso treinamento e agora vamos falar sobre ele, que talvez seja o principal arquivo da configuração do Cloud Code, que é o Cloud MD.
[00:10 - 00:21] O Cloud MD praticamente, o Markdown, que eu falei, MD de Markdown, ele é como se fosse o guia principal que vai mostrar para o Cloud tudo o que ele precisa fazer.
[00:21 - 00:30] Esse guia é muito importante que ele seja enxuto, objetivo, porque ele é carregado toda vez que você inicia uma sessão, inicia uma nova conversa no Cloud Code.
[00:31 - 00:44] Isso quer dizer que se você iniciar o Cloud e iniciar a mandar qualquer coisa, nem que seja um Oi, ele já começa gastando tokens desse Oi mais o conteúdo do Cloud MD.
[00:44 - 00:58] E temos alguns tipos de Cloud MD, nós vamos falar sobre eles, cada um deles tem uma hierarquia diferente que pode ser colocada no seu projeto e eu vou explicar detalhadamente cada um deles aqui.
[00:59 - 01:11] O Cloud MD, ele precisa ter as instruções que são daqui, você pode colocar um Cloud MD que vai ser colocado no nível de usuário, a gente vai ver isso daqui a pouco,
[01:11 - 01:22] ou no nível do projeto ou até no nível de algum diretório, e diretório é a mesma coisa que pasta, específico, dando instruções relativas a edições locais ali.
[01:23 - 01:29] O Cloud MD, você precisa centralizar nele as principais instruções relativas ao projeto.
[01:29 - 01:40] Então, por exemplo, sempre atualize o Spec Driving, que a gente vai falar depois, que é como se fosse um guia de tudo que o IA precisa fazer.
[01:40 - 01:50] A arquitetura que você escolheu, tá? Então, você vai ser, vou falar um pouco também na parte prática de arquitetura monolítica, arquitetura de microserviços.
[01:51 - 01:55] Eu vou só citar microserviços, porque a gente não vai fazer isso agora, não há necessidade, inclusive.
[01:56 - 02:02] Eu parto do princípio que o projeto, né, você vai ter que pensar nele, e geralmente quando a gente está falando de projeto, a gente está pensando em MVP,
[02:02 - 02:10] mínima versão viável, e esse MVP você tem que criar ele pensando no negócio também.
[02:10 - 02:16] Não adianta você criar uma estrutura nível pentágono se você não vai precisar disso, né?
[02:16 - 02:26] Então, o bom arquiteto de software, ele sabe montar e criar uma estrutura que seja, que não atrapalhe o negócio, tá?
[02:26 - 02:30] Então, é muito importante isso. A arquitetura de software tem que estar alinhada com o negócio.
[02:31 - 02:33] Então, vamos lá, seguir o jogo aqui.
[02:35 - 02:37] Temos alguns tipos de Cloud MD.
[02:37 - 02:42] Temos o Cloud MD a nível da sua máquina, então o pessoal.
[02:42 - 02:50] Quando você baixa o Cloud, ele vai criar automaticamente um Cloud MD básico, mas você pode ir lá e editar ele.
[02:50 - 02:54] Tudo que você editar, e eu vou mostrar aqui daqui a pouco, tudo que você editar nele,
[02:55 - 03:00] você vai ser aplicado a todos os projetos que você iniciar, independentemente de qual ele seja.
[03:00 - 03:06] E aqui, depois, temos o Cloud a nível do projeto, na raiz do projeto.
[03:06 - 03:12] Esse Cloud aqui, esse Cloud MD, ele vai ser aplicado somente naquele projeto específico.
[03:12 - 03:20] E uma curiosidade que você tem que entender é que esse aqui, ele, como eu disse, ele é aplicado a todos os projetos,
[03:20 - 03:25] esse aqui é o projeto específico, mas quando você envia, abre uma sessão,
[03:26 - 03:29] esse conteúdo é acrescentado a esse, tá?
[03:29 - 03:31] Então, não é que um sobrepõe o outro.
[03:31 - 03:34] É que esse aqui, ele vai fazer um merge, né?
[03:34 - 03:38] Ele vai juntar os dois e enviar lá para o Cloud.
[03:38 - 03:39] Então, é interessante.
[03:40 - 03:44] Há menos, é claro, nesse conteúdo aqui, que nesse Cloud MD,
[03:44 - 03:50] você cria as configurações que sejam contradizentes a esse aqui.
[03:50 - 03:54] Aí vai valer essa versão, porque é a versão mais específica do projeto.
[03:54 - 03:59] Quanto mais próximo do projeto, mais ele tem prioridade.
[03:59 - 04:01] Então, assim, de hierarquia para o Cloud, né?
[04:01 - 04:04] Dele decidir quando, o que que está valendo aquela informação.
[04:05 - 04:12] Aqui temos o Cloud MD a nível do projeto também, mas dentro de um diretório.
[04:12 - 04:14] Então, diretório, lembra que é pasta.
[04:14 - 04:23] Então, digamos que você está criando lá, você cria um Cloud MD muito objetivo e específico falando de padrões de arquitetura aqui.
[04:24 - 04:26] Nesse, você especifica a tecnologia.
[04:27 - 04:34] Então, ah, eu vou utilizar, sei lá, TypeScript e vou utilizar o objetivo desse projeto.
[04:34 - 04:39] Então, ele vai ser, sei lá, uma página de login com integração a uma plataforma X.
[04:40 - 04:42] Você vai colocar essa informação aqui.
[04:43 - 04:43] Aqui não, né?
[04:43 - 04:44] Você vai colocar aqui.
[04:45 - 04:50] E neste aqui, você vai, digamos que seja CRC para login.
[04:50 - 04:53] E você vai colocar alguma especificação que você deseja.
[04:53 - 05:05] Por exemplo, utilize uma especificação de design, uma especificação de qualquer coisa que seja muito específica para aquele, aquela ação que vai ser desenvolvida ali.
[05:06 - 05:13] E o Cloud.local.md, a diferença dele para os outros Clouds, né?
[05:13 - 05:19] E, aliás, para o Cloud da nível de projeto, que é esse aqui, é que ele não é comitado.
[05:19 - 05:28] Vem de commit e commit, é como se você estivesse juntando, empacotando as mudanças que você fez e você vai enviar para o repositório.
[05:29 - 05:35] O repositório é lá do GitHub e é onde fica a cópia do seu projeto na nuvem, tá?
[05:35 - 05:44] Então, é como você coloca ele lá salvo para que você, digamos, troque de máquina algum dia, você possa simplesmente clonar aquele repositório e continuar trabalhando nele.
[05:45 - 05:51] Quando você coloca esse local, você precisa adicionar ele no Envy, no seu arquivo Envy.
[05:51 - 05:56] O arquivo Envy é um arquivo sigiloso onde você vai pôr todas as suas credenciais.
[05:56 - 05:58] Esse arquivo não deve ser comitado nunca.
[05:58 - 06:01] Nós vamos falar disso na parte de desenvolver projeto, na parte prática.
[06:02 - 06:06] Eu vou passar todas essas instruções de desenvolvimento e arquitetura na parte prática.
[06:06 - 06:11] Aqui é importante você entender, principalmente, que existem quatro tipos de Cloud MD.
[06:11 - 06:17] Um a nível do usuário na sua máquina, outro a nível do projeto, que vai ser específico para aquele projeto.
[06:17 - 06:20] O Cloud MD do usuário são configurações amplas.
[06:21 - 06:27] O Cloud MD a nível de subpasta, que é muito específico para aquilo que precisa ser feito.
[06:27 - 06:32] E o Cloud Local, que ele está ali na mesma hierarquia do Cloud a nível de projeto,
[06:32 - 06:39] só que ele não é comitado, você não inclui ele para ser divulgado, para ir para o repositório.
[06:39 - 06:43] Então, esses foram os quatro tipos de Cloud MD.
[06:44 - 06:48] Aqui temos o que você não deve colocar no Cloud MD.
[06:48 - 06:52] Então, você tem que tratar o Cloud MD como instruções de código, não como diário.
[06:53 - 06:58] Aqui você pode, aqui você deve colocar essa parte do diário, o que foi feito, o que não foi feito,
[06:58 - 07:03] essas atualizações, no spec lá de documentação, vou mostrar para vocês também,
[07:03 - 07:07] de forma que o Cloud, toda vez que ele for puxar a sessão, ele vai, se achar necessário,
[07:07 - 07:11] consultar esse diário para saber o que foi feito e o que não foi feito.
[07:11 - 07:12] Então, sob demanda.
[07:13 - 07:16] O Cloud MD, ele sempre é carregado, isso é muito importante.
[07:16 - 07:21] O Cloud MD, ele é sempre carregado em todas as sessões.
[07:22 - 07:27] As Skills e Hooks, elas são carregadas de forma otimizada, é só um trechinho,
[07:28 - 07:30] e elas são ativadas sob demanda, tá?
[07:30 - 07:31] Então, é otimização.
[07:31 - 07:38] Então, o Cloud MD, lembra, ele é sempre enviado para o Cloud Code, para gerar a resposta.
[07:38 - 07:43] Já as outras, as Skills e Hooks, elas são somente se o Cloud quiser, tá?
[07:43 - 07:44] É sobre ele que decide quando utilizar.
[07:45 - 07:49] Aqui, você vai dizer comandos e não como usar, tá?
[07:49 - 07:51] O próprio, na criação do comando, vai ter essa descrição.
[07:52 - 08:00] Você tem que colocar aqui sessões físicas, então existe uma estrutura do Cloud Code,
[08:00 - 08:03] perdão, do Cloud MD, eu vou passar para vocês.
[08:04 - 08:07] E aponte para arquivos, mas não copie o conteúdo.
[08:07 - 08:10] Então, você vai colocar, por exemplo, árvore de arquivos, tá?
[08:10 - 08:12] Árvore de arquivos é a estrutura do seu projeto.
[08:13 - 08:20] Então, temos ali o diretório, temos o back-end, o front-end, dentro dele tem, enfim, tem vários padrões que a gente pode utilizar de arquitetura.
[08:21 - 08:26] Mas, app, enfim, e você vai ter ali a estrutura.
[08:26 - 08:27] Bruno, eu vou fazer isso na unha?
[08:27 - 08:29] Não, você vai usar o Cloud para fazer para você, né?
[08:29 - 08:31] Eu vou mostrar para vocês como faz.
[08:31 - 08:34] Tem duas formas de você fazer isso.
[08:34 - 08:39] Do zero, utilizando algum template, igual eu mostrei para vocês lá, quando vocês adquiriram o curso.
[08:39 - 08:42] Vocês viram que tem o Cloud Bootstrap, que eu criei.
[08:42 - 08:47] Esse Cloud Bootstrap, ele já te dá um padrão de arquitetura pró que eu uso todos os dias.
[08:47 - 08:51] E se você não comprou, você vai poder comprar agora, vai estar no link aí.
[08:51 - 08:58] Caso contrário, você pode pedir para o Cloud criar para você, mas é interessante que você saiba especificar como que ele vai criar, tá?
[08:59 - 09:03] Então é isso, na aula prática veremos isso como de fato configurar.
[09:03 - 09:04] Espero que tenham gostado.
[09:05 - 09:07] Qualquer dúvida, escreva aí nos comentários.
[09:07 - 09:10] E tem a nossa IA também para tirar dúvida, para falar com vocês.
[09:10 - 09:12] Espero que tenham gostado, fiquem com Deus e até a próxima.

---

## 📄 Transcrição Integral Contínua

Fala pessoal, bem-vindos a mais uma aula aqui do nosso treinamento e agora vamos falar sobre ele, que talvez seja o principal arquivo da configuração do Cloud Code, que é o Cloud MD.
O Cloud MD praticamente, o Markdown, que eu falei, MD de Markdown, ele é como se fosse o guia principal que vai mostrar para o Cloud tudo o que ele precisa fazer.
Esse guia é muito importante que ele seja enxuto, objetivo, porque ele é carregado toda vez que você inicia uma sessão, inicia uma nova conversa no Cloud Code.
Isso quer dizer que se você iniciar o Cloud e iniciar a mandar qualquer coisa, nem que seja um Oi, ele já começa gastando tokens desse Oi mais o conteúdo do Cloud MD.
E temos alguns tipos de Cloud MD, nós vamos falar sobre eles, cada um deles tem uma hierarquia diferente que pode ser colocada no seu projeto e eu vou explicar detalhadamente cada um deles aqui.
O Cloud MD, ele precisa ter as instruções que são daqui, você pode colocar um Cloud MD que vai ser colocado no nível de usuário, a gente vai ver isso daqui a pouco,
ou no nível do projeto ou até no nível de algum diretório, e diretório é a mesma coisa que pasta, específico, dando instruções relativas a edições locais ali.
O Cloud MD, você precisa centralizar nele as principais instruções relativas ao projeto.
Então, por exemplo, sempre atualize o Spec Driving, que a gente vai falar depois, que é como se fosse um guia de tudo que o IA precisa fazer.
A arquitetura que você escolheu, tá? Então, você vai ser, vou falar um pouco também na parte prática de arquitetura monolítica, arquitetura de microserviços.
Eu vou só citar microserviços, porque a gente não vai fazer isso agora, não há necessidade, inclusive.
Eu parto do princípio que o projeto, né, você vai ter que pensar nele, e geralmente quando a gente está falando de projeto, a gente está pensando em MVP,
mínima versão viável, e esse MVP você tem que criar ele pensando no negócio também.
Não adianta você criar uma estrutura nível pentágono se você não vai precisar disso, né?
Então, o bom arquiteto de software, ele sabe montar e criar uma estrutura que seja, que não atrapalhe o negócio, tá?
Então, é muito importante isso. A arquitetura de software tem que estar alinhada com o negócio.
Então, vamos lá, seguir o jogo aqui.
Temos alguns tipos de Cloud MD.
Temos o Cloud MD a nível da sua máquina, então o pessoal.
Quando você baixa o Cloud, ele vai criar automaticamente um Cloud MD básico, mas você pode ir lá e editar ele.
Tudo que você editar, e eu vou mostrar aqui daqui a pouco, tudo que você editar nele,
você vai ser aplicado a todos os projetos que você iniciar, independentemente de qual ele seja.
E aqui, depois, temos o Cloud a nível do projeto, na raiz do projeto.
Esse Cloud aqui, esse Cloud MD, ele vai ser aplicado somente naquele projeto específico.
E uma curiosidade que você tem que entender é que esse aqui, ele, como eu disse, ele é aplicado a todos os projetos,
esse aqui é o projeto específico, mas quando você envia, abre uma sessão,
esse conteúdo é acrescentado a esse, tá?
Então, não é que um sobrepõe o outro.
É que esse aqui, ele vai fazer um merge, né?
Ele vai juntar os dois e enviar lá para o Cloud.
Então, é interessante.
Há menos, é claro, nesse conteúdo aqui, que nesse Cloud MD,
você cria as configurações que sejam contradizentes a esse aqui.
Aí vai valer essa versão, porque é a versão mais específica do projeto.
Quanto mais próximo do projeto, mais ele tem prioridade.
Então, assim, de hierarquia para o Cloud, né?
Dele decidir quando, o que que está valendo aquela informação.
Aqui temos o Cloud MD a nível do projeto também, mas dentro de um diretório.
Então, diretório, lembra que é pasta.
Então, digamos que você está criando lá, você cria um Cloud MD muito objetivo e específico falando de padrões de arquitetura aqui.
Nesse, você especifica a tecnologia.
Então, ah, eu vou utilizar, sei lá, TypeScript e vou utilizar o objetivo desse projeto.
Então, ele vai ser, sei lá, uma página de login com integração a uma plataforma X.
Você vai colocar essa informação aqui.
Aqui não, né?
Você vai colocar aqui.
E neste aqui, você vai, digamos que seja CRC para login.
E você vai colocar alguma especificação que você deseja.
Por exemplo, utilize uma especificação de design, uma especificação de qualquer coisa que seja muito específica para aquele, aquela ação que vai ser desenvolvida ali.
E o Cloud.local.md, a diferença dele para os outros Clouds, né?
E, aliás, para o Cloud da nível de projeto, que é esse aqui, é que ele não é comitado.
Vem de commit e commit, é como se você estivesse juntando, empacotando as mudanças que você fez e você vai enviar para o repositório.
O repositório é lá do GitHub e é onde fica a cópia do seu projeto na nuvem, tá?
Então, é como você coloca ele lá salvo para que você, digamos, troque de máquina algum dia, você possa simplesmente clonar aquele repositório e continuar trabalhando nele.
Quando você coloca esse local, você precisa adicionar ele no Envy, no seu arquivo Envy.
O arquivo Envy é um arquivo sigiloso onde você vai pôr todas as suas credenciais.
Esse arquivo não deve ser comitado nunca.
Nós vamos falar disso na parte de desenvolver projeto, na parte prática.
Eu vou passar todas essas instruções de desenvolvimento e arquitetura na parte prática.
Aqui é importante você entender, principalmente, que existem quatro tipos de Cloud MD.
Um a nível do usuário na sua máquina, outro a nível do projeto, que vai ser específico para aquele projeto.
O Cloud MD do usuário são configurações amplas.
O Cloud MD a nível de subpasta, que é muito específico para aquilo que precisa ser feito.
E o Cloud Local, que ele está ali na mesma hierarquia do Cloud a nível de projeto,
só que ele não é comitado, você não inclui ele para ser divulgado, para ir para o repositório.
Então, esses foram os quatro tipos de Cloud MD.
Aqui temos o que você não deve colocar no Cloud MD.
Então, você tem que tratar o Cloud MD como instruções de código, não como diário.
Aqui você pode, aqui você deve colocar essa parte do diário, o que foi feito, o que não foi feito,
essas atualizações, no spec lá de documentação, vou mostrar para vocês também,
de forma que o Cloud, toda vez que ele for puxar a sessão, ele vai, se achar necessário,
consultar esse diário para saber o que foi feito e o que não foi feito.
Então, sob demanda.
O Cloud MD, ele sempre é carregado, isso é muito importante.
O Cloud MD, ele é sempre carregado em todas as sessões.
As Skills e Hooks, elas são carregadas de forma otimizada, é só um trechinho,
e elas são ativadas sob demanda, tá?
Então, é otimização.
Então, o Cloud MD, lembra, ele é sempre enviado para o Cloud Code, para gerar a resposta.
Já as outras, as Skills e Hooks, elas são somente se o Cloud quiser, tá?
É sobre ele que decide quando utilizar.
Aqui, você vai dizer comandos e não como usar, tá?
O próprio, na criação do comando, vai ter essa descrição.
Você tem que colocar aqui sessões físicas, então existe uma estrutura do Cloud Code,
perdão, do Cloud MD, eu vou passar para vocês.
E aponte para arquivos, mas não copie o conteúdo.
Então, você vai colocar, por exemplo, árvore de arquivos, tá?
Árvore de arquivos é a estrutura do seu projeto.
Então, temos ali o diretório, temos o back-end, o front-end, dentro dele tem, enfim, tem vários padrões que a gente pode utilizar de arquitetura.
Mas, app, enfim, e você vai ter ali a estrutura.
Bruno, eu vou fazer isso na unha?
Não, você vai usar o Cloud para fazer para você, né?
Eu vou mostrar para vocês como faz.
Tem duas formas de você fazer isso.
Do zero, utilizando algum template, igual eu mostrei para vocês lá, quando vocês adquiriram o curso.
Vocês viram que tem o Cloud Bootstrap, que eu criei.
Esse Cloud Bootstrap, ele já te dá um padrão de arquitetura pró que eu uso todos os dias.
E se você não comprou, você vai poder comprar agora, vai estar no link aí.
Caso contrário, você pode pedir para o Cloud criar para você, mas é interessante que você saiba especificar como que ele vai criar, tá?
Então é isso, na aula prática veremos isso como de fato configurar.
Espero que tenham gostado.
Qualquer dúvida, escreva aí nos comentários.
E tem a nossa IA também para tirar dúvida, para falar com vocês.
Espero que tenham gostado, fiquem com Deus e até a próxima.
