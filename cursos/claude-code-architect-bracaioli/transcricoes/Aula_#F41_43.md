---
tipo: transcricao-aula
curso: Claude Code Architect
especialista: Bruno Bracaioli
modulo: "07. Módulo 3 - Escala"
tag: "#F41"
message_id: 43
duracao_minutos: 9.2
tamanho_mb: 115.47
atualizado: 2026-10-19
---

# #F41 03. Spec-Driven Development A Metodologia Que Resolve Alucinação

- **Curso:** [[cursos/claude-code-architect-bracaioli/CURSO|Claude Code Architect (Bruno Bracaioli)]]
- **Módulo:** `07. Módulo 3 - Escala`
- **Duração:** `9.2 min` | **Tamanho do Arquivo Original:** `115.47 MB`
- **Cérebro de Referência:** [[cerebros_referencias/Bruno_Bracaioli/PERFIL_E_FRAMEWORKS|Dossiê Bruno Bracaioli]]
- **Voltar ao Índice:** [[cursos/claude-code-architect-bracaioli/00_INDICE_CLAUDE_CODE_ARCHITECT|Índice de Aulas]]

---

## ⏱️ Transcrição Detalhada com Carimbos de Tempo

[00:00 - 00:17] Fala galera, bem-vindos a mais uma aula aqui do nosso treinamento e dessa vez vamos falar sobre o Spec Driving Development, que basicamente é como se fosse o plano de ação que o código, que o Cloud Code, que o seu projeto vai utilizar durante todo o desenvolvimento.
[00:17 - 00:30] O Spec Driving Development tem uma estrutura e essa estrutura tem que ser bem organizada porque, como eu falei, ela vai ser utilizada durante todo o processo de desenvolvimento.
[00:30 - 00:49] É muito importante que essa etapa seja bem feita, porque é ela que vai servir como base e que pode ou criar um projeto que é bom e que vai manter a coesão, ou um projeto que vai virar uma bomba no futuro, que vai quebrar alguma coisa, que vai ter problema.
[00:49 - 00:58] Um dos principais problemas que programadores ou, enfim, pessoas que utilizam Cloud Code possuem chama-se alucinação.
[00:58 - 01:15] Então, você define que o Cloud Care tenha que fazer alguma coisa e ele faz outra ou ele inventa cenários que não deveriam existir e isso acontece muito provavelmente por falta de um Spec, por falta de um plano ali de ação, falta de monitoramento e atualização daquele plano.
[01:15 - 01:35] Então, uma das formas de você conseguir ter resultados realmente que são muito acima da média é você criar um bom Spec Drive Development e aqui vou aproveitar para dar algumas informações sobre coisas que a gente tem que colocar lá no Spec Drive, que é interessante você saber antes de você seguir.
[01:35 - 01:48] Então, uma das metodologias que é uma que chama Doc S Code, então você primeiro documenta, entende o que precisa ser feito, coloca e aí sim você começa a gerar código.
[01:48 - 01:50] Então, a documentação vem antes e não depois.
[01:51 - 01:54] Então, a arquitetura de software vem antes e não depois.
[01:54 - 02:08] Então, por exemplo, digamos que nós queiramos, vai, quando eu, vai um projeto prático que eu criei, o Gitmon, que é ali o Tamagotchi AI, que a pessoa tem, basta conectar, basta que ela conecte o próprio GitHub dela.
[02:09 - 02:20] Então, quando eu desenhei o projeto, eu sabia que eu queria um projeto monolítico first, porque eu queria algo simples, que fosse rápido de desenvolver, que não me trouxesse ali um over-engineer, né?
[02:20 - 02:27] Tipo, uma complexidade desnecessária, porque nesse projeto velocidade era muito importante.
[02:27 - 02:30] Então, ainda é. Então, é um hype. Preciso aproveitar isso.
[02:31 - 02:40] Então, eu decidi que eu queria, e outra coisa que eu decidi que eu queria é, eu não quero gastar com esse projeto, porque eu tenho projetos, já tive projetos também que eu desenvolvi,
[02:40 - 02:46] que me gerava muito custo mensal de manutenção devido à complexidade e à tecnologia que eu utilizava.
[02:46 - 02:54] Então, isso a gente aprende com a prática. Foi bastante tempo isso, mas foi um aprendizado que, na época, foi um prejuízo.
[02:54 - 03:05] Mas, enfim. Então, eu decidi que eu queria, que eu queria utilizar para a produção o servidor, banco de dados e o cash.
[03:05 - 03:09] Eu queria não pagar por isso. Eu queria ferramentas que fossem gratuitas, porém boas.
[03:10 - 03:19] A última, né, de hoje em dia, nós temos plataformas que são muito boas e que têm um free tire bem generoso.
[03:19 - 03:23] Por exemplo, para banco de dados, você pode utilizar o Supabase.
[03:24 - 03:25] Então, o que é banco de dados?
[03:25 - 03:31] Banco de dados é onde você vai armazenar as informações dos seus usuários, do...
[03:31 - 03:38] Aliás, você pode armazenar ali qualquer tipo de dado, imagem, que você for utilizar no seu projeto.
[03:38 - 03:45] Então, digamos que você, sei lá, fez ali um scrapping de um site de concorrente.
[03:45 - 03:51] Você armazena isso lá no banco de dados, que você vai utilizar isso depois de um tempo.
[03:51 - 03:59] Qualquer dado, qualquer informação, qualquer arquivo, qualquer, por exemplo, sei lá, PDF, você pode armazenar no banco de dados.
[03:59 - 04:08] Digamos que você vai criar uma aplicação que utilize RAG, que vai consultar um banco de dados e você tenha milhares e milhares de textos armazenados lá.
[04:09 - 04:11] RAG, se você não sabe, é Retrieval Augment Generation.
[04:11 - 04:23] Então, ele, basicamente, ele tem uma forma otimizada de buscar informações do banco de dados e ele vai trazer chunks, que são pedaços daquela informação.
[04:23 - 04:36] E para que o banco de dados funcione, essa funcionalidade, você precisa fazer uma edição específica, que é você colocar esse banco de dados,
[04:36 - 04:43] transformar em um banco de dados vetorial e basta você instalar uma extensão PG Vector, por exemplo, e o Supabase consegue fazer isso.
[04:44 - 04:50] Mas eu estou fazendo um overview gigantesco aqui de várias funcionalidades que você depois utiliza a IA ou, enfim,
[04:50 - 04:56] para saber qual seria a melhor arquitetura para você, caso você não tenha familiaridade.
[04:56 - 05:02] Então, quando eu, só voltando, eu estava, quando eu lá desenhei o Gitmon, a arquitetura do Gitmon,
[05:02 - 05:09] eu sabia que eu queria o Supabase, banco de dados Postgres, SQL, não precisava de RAG, né?
[05:10 - 05:15] Eu queria um servidor gratuito, um servidor que tivesse ali, que eu pudesse agendar algumas coisas, né?
[05:15 - 05:18] Fazer um scheduler ou fazer um cron, que é um agendamento de alguma ação.
[05:18 - 05:20] O Versal tem tudo isso.
[05:20 - 05:27] Então, o Versal, ele basicamente está centralizado tudo lá, as funcionalidades, e ele é gratuito.
[05:27 - 05:32] E cria também o cache, cache que é uma, diferente do banco de dados,
[05:32 - 05:36] o banco de dados é algo que você armazenifica para você usar de forma constante, enfim.
[05:37 - 05:39] O cache é um banco de dados que ele expira, tá?
[05:39 - 05:44] Então, informação ali, por exemplo, carregou uma página, tem aquele delayzinho, né?
[05:44 - 05:45] Que a página carrega.
[05:45 - 05:50] Quando você sai e volta nessa página de novo, se tiver cache, a página carrega imediatamente,
[05:50 - 05:51] sem ter aquele download, né?
[05:51 - 05:56] Porque aquela informação foi salva naquele cache, naquela memória RAM, tá?
[05:57 - 05:58] Se você for, né? De computador.
[05:59 - 06:03] Então, o banco de dados é o HD, e o cache é a memória RAM.
[06:03 - 06:07] Então, a memória ali de curto prazo, de rápido uso.
[06:07 - 06:10] Então, eu usei o AppStash porque ele é gratuito.
[06:10 - 06:15] Mas, ativo de curiosidade, eu tenho projetos que eu uso o Google Cloud Platform, a AWS, tá?
[06:15 - 06:19] Que são soluções ali mais robustas, que a gente chama de infra...
[06:19 - 06:21] Infraiza Service, né?
[06:21 - 06:21] Enfim.
[06:22 - 06:28] Que você, por exemplo, eu posso utilizar o Cloud Run para fazer...
[06:28 - 06:37] Para ter um servidor serverless, ou seja, que ele escala a zero e isso significa que esse servidor, ele desliga quando não está sendo utilizado.
[06:38 - 06:44] Você pode utilizar ali o Google Scheduler para fazer atividades para agendar execuções.
[06:45 - 06:49] Por exemplo, todo dia de manhã, disparar mensagens para os seus clientes nativos.
[06:50 - 06:50] Você pode configurar lá.
[06:51 - 06:59] Você utiliza também o Google Tasks para executar ações em escalas simultâneas.
[06:59 - 07:02] Então, isso depende da... Tudo depende.
[07:02 - 07:14] Não adianta você querer, por exemplo, ah, Bruno, eu quero fazer um curso de DevSecOps focado ali em a arquitetura multi-cloud, por exemplo.
[07:14 - 07:21] Onde você vai utilizar certas funcionalidades da AWS e certas funcionalidades do Google Cloud Platform.
[07:21 - 07:30] Enfim, quando você vai desenhar um spec e quando você vai decidir tomar as decisões de arquitetura, você tem que ter em mente o negócio.
[07:31 - 07:36] Então, o negócio tem que estar sempre alinhado com a arquitetura que você for escolher.
[07:37 - 07:49] Você não pode ter um over-engineer da NED, pô, eu quero criar uma arquitetura surreal com segurança absurda lá, sendo que não é necessário.
[07:49 - 07:56] Por exemplo, você utiliza o Supabase lá para fazer a autentificação, ele mesmo faz, ele tem certas configurações lá que adiantam a gente
[07:56 - 08:00] e utiliza a integração de login do GitHub.
[08:01 - 08:03] Então, não preciso me preocupar com isso.
[08:03 - 08:05] Terceirizo para um fornecedor bom, obviamente.
[08:06 - 08:09] Então, se eu pudesse...
[08:09 - 08:16] Vou até criar um documentinho aí para quem está começando agora, para começar um negócio e, pô, quero criar um MVP,
[08:16 - 08:19] uma mínima versão viável para disparar para o mercado.
[08:19 - 08:27] E eu vou colocar aí para você uma arquitetura que eu recomendo, já para adiantar bastante o lado aí de caso você não esteja familiarizado com esses conceitos.
[08:27 - 08:31] Que, cara, enfim, é muita coisa, não tem como você saber de tudo.
[08:31 - 08:42] O SPAC, ele tem essa divisão, então, intenção, comportamentos, contratos, caso de uso, o plano, então, o que vai acontecer se tem risco, ordem de execução.
[08:42 - 08:49] Building, o building, então, agentes que implementam contra o SPAC, então, ele implementa e verifica no SPAC, implementa e verifica.
[08:50 - 09:00] E o verify, que é a questão ali de verificar se está tudo de acordo e, caso esteja, ele marca como verde e fecha aquela execução.
[09:00 - 09:10] Então, isso é muito importante para você manter o processo sempre atualizado e coeso, evitar alucinação e ter qualidade no seu desenvolvimento.
[09:10 - 09:11] É muito importante isso.
[09:12 - 09:13] Então, é isso. Espero que tenham gostado dessa aula.
[09:13 - 09:15] Fiquem com Deus e até a próxima.

---

## 📄 Transcrição Integral Contínua

Fala galera, bem-vindos a mais uma aula aqui do nosso treinamento e dessa vez vamos falar sobre o Spec Driving Development, que basicamente é como se fosse o plano de ação que o código, que o Cloud Code, que o seu projeto vai utilizar durante todo o desenvolvimento.
O Spec Driving Development tem uma estrutura e essa estrutura tem que ser bem organizada porque, como eu falei, ela vai ser utilizada durante todo o processo de desenvolvimento.
É muito importante que essa etapa seja bem feita, porque é ela que vai servir como base e que pode ou criar um projeto que é bom e que vai manter a coesão, ou um projeto que vai virar uma bomba no futuro, que vai quebrar alguma coisa, que vai ter problema.
Um dos principais problemas que programadores ou, enfim, pessoas que utilizam Cloud Code possuem chama-se alucinação.
Então, você define que o Cloud Care tenha que fazer alguma coisa e ele faz outra ou ele inventa cenários que não deveriam existir e isso acontece muito provavelmente por falta de um Spec, por falta de um plano ali de ação, falta de monitoramento e atualização daquele plano.
Então, uma das formas de você conseguir ter resultados realmente que são muito acima da média é você criar um bom Spec Drive Development e aqui vou aproveitar para dar algumas informações sobre coisas que a gente tem que colocar lá no Spec Drive, que é interessante você saber antes de você seguir.
Então, uma das metodologias que é uma que chama Doc S Code, então você primeiro documenta, entende o que precisa ser feito, coloca e aí sim você começa a gerar código.
Então, a documentação vem antes e não depois.
Então, a arquitetura de software vem antes e não depois.
Então, por exemplo, digamos que nós queiramos, vai, quando eu, vai um projeto prático que eu criei, o Gitmon, que é ali o Tamagotchi AI, que a pessoa tem, basta conectar, basta que ela conecte o próprio GitHub dela.
Então, quando eu desenhei o projeto, eu sabia que eu queria um projeto monolítico first, porque eu queria algo simples, que fosse rápido de desenvolver, que não me trouxesse ali um over-engineer, né?
Tipo, uma complexidade desnecessária, porque nesse projeto velocidade era muito importante.
Então, ainda é. Então, é um hype. Preciso aproveitar isso.
Então, eu decidi que eu queria, e outra coisa que eu decidi que eu queria é, eu não quero gastar com esse projeto, porque eu tenho projetos, já tive projetos também que eu desenvolvi,
que me gerava muito custo mensal de manutenção devido à complexidade e à tecnologia que eu utilizava.
Então, isso a gente aprende com a prática. Foi bastante tempo isso, mas foi um aprendizado que, na época, foi um prejuízo.
Mas, enfim. Então, eu decidi que eu queria, que eu queria utilizar para a produção o servidor, banco de dados e o cash.
Eu queria não pagar por isso. Eu queria ferramentas que fossem gratuitas, porém boas.
A última, né, de hoje em dia, nós temos plataformas que são muito boas e que têm um free tire bem generoso.
Por exemplo, para banco de dados, você pode utilizar o Supabase.
Então, o que é banco de dados?
Banco de dados é onde você vai armazenar as informações dos seus usuários, do...
Aliás, você pode armazenar ali qualquer tipo de dado, imagem, que você for utilizar no seu projeto.
Então, digamos que você, sei lá, fez ali um scrapping de um site de concorrente.
Você armazena isso lá no banco de dados, que você vai utilizar isso depois de um tempo.
Qualquer dado, qualquer informação, qualquer arquivo, qualquer, por exemplo, sei lá, PDF, você pode armazenar no banco de dados.
Digamos que você vai criar uma aplicação que utilize RAG, que vai consultar um banco de dados e você tenha milhares e milhares de textos armazenados lá.
RAG, se você não sabe, é Retrieval Augment Generation.
Então, ele, basicamente, ele tem uma forma otimizada de buscar informações do banco de dados e ele vai trazer chunks, que são pedaços daquela informação.
E para que o banco de dados funcione, essa funcionalidade, você precisa fazer uma edição específica, que é você colocar esse banco de dados,
transformar em um banco de dados vetorial e basta você instalar uma extensão PG Vector, por exemplo, e o Supabase consegue fazer isso.
Mas eu estou fazendo um overview gigantesco aqui de várias funcionalidades que você depois utiliza a IA ou, enfim,
para saber qual seria a melhor arquitetura para você, caso você não tenha familiaridade.
Então, quando eu, só voltando, eu estava, quando eu lá desenhei o Gitmon, a arquitetura do Gitmon,
eu sabia que eu queria o Supabase, banco de dados Postgres, SQL, não precisava de RAG, né?
Eu queria um servidor gratuito, um servidor que tivesse ali, que eu pudesse agendar algumas coisas, né?
Fazer um scheduler ou fazer um cron, que é um agendamento de alguma ação.
O Versal tem tudo isso.
Então, o Versal, ele basicamente está centralizado tudo lá, as funcionalidades, e ele é gratuito.
E cria também o cache, cache que é uma, diferente do banco de dados,
o banco de dados é algo que você armazenifica para você usar de forma constante, enfim.
O cache é um banco de dados que ele expira, tá?
Então, informação ali, por exemplo, carregou uma página, tem aquele delayzinho, né?
Que a página carrega.
Quando você sai e volta nessa página de novo, se tiver cache, a página carrega imediatamente,
sem ter aquele download, né?
Porque aquela informação foi salva naquele cache, naquela memória RAM, tá?
Se você for, né? De computador.
Então, o banco de dados é o HD, e o cache é a memória RAM.
Então, a memória ali de curto prazo, de rápido uso.
Então, eu usei o AppStash porque ele é gratuito.
Mas, ativo de curiosidade, eu tenho projetos que eu uso o Google Cloud Platform, a AWS, tá?
Que são soluções ali mais robustas, que a gente chama de infra...
Infraiza Service, né?
Enfim.
Que você, por exemplo, eu posso utilizar o Cloud Run para fazer...
Para ter um servidor serverless, ou seja, que ele escala a zero e isso significa que esse servidor, ele desliga quando não está sendo utilizado.
Você pode utilizar ali o Google Scheduler para fazer atividades para agendar execuções.
Por exemplo, todo dia de manhã, disparar mensagens para os seus clientes nativos.
Você pode configurar lá.
Você utiliza também o Google Tasks para executar ações em escalas simultâneas.
Então, isso depende da... Tudo depende.
Não adianta você querer, por exemplo, ah, Bruno, eu quero fazer um curso de DevSecOps focado ali em a arquitetura multi-cloud, por exemplo.
Onde você vai utilizar certas funcionalidades da AWS e certas funcionalidades do Google Cloud Platform.
Enfim, quando você vai desenhar um spec e quando você vai decidir tomar as decisões de arquitetura, você tem que ter em mente o negócio.
Então, o negócio tem que estar sempre alinhado com a arquitetura que você for escolher.
Você não pode ter um over-engineer da NED, pô, eu quero criar uma arquitetura surreal com segurança absurda lá, sendo que não é necessário.
Por exemplo, você utiliza o Supabase lá para fazer a autentificação, ele mesmo faz, ele tem certas configurações lá que adiantam a gente
e utiliza a integração de login do GitHub.
Então, não preciso me preocupar com isso.
Terceirizo para um fornecedor bom, obviamente.
Então, se eu pudesse...
Vou até criar um documentinho aí para quem está começando agora, para começar um negócio e, pô, quero criar um MVP,
uma mínima versão viável para disparar para o mercado.
E eu vou colocar aí para você uma arquitetura que eu recomendo, já para adiantar bastante o lado aí de caso você não esteja familiarizado com esses conceitos.
Que, cara, enfim, é muita coisa, não tem como você saber de tudo.
O SPAC, ele tem essa divisão, então, intenção, comportamentos, contratos, caso de uso, o plano, então, o que vai acontecer se tem risco, ordem de execução.
Building, o building, então, agentes que implementam contra o SPAC, então, ele implementa e verifica no SPAC, implementa e verifica.
E o verify, que é a questão ali de verificar se está tudo de acordo e, caso esteja, ele marca como verde e fecha aquela execução.
Então, isso é muito importante para você manter o processo sempre atualizado e coeso, evitar alucinação e ter qualidade no seu desenvolvimento.
É muito importante isso.
Então, é isso. Espero que tenham gostado dessa aula.
Fiquem com Deus e até a próxima.
