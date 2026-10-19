---
tipo: transcricao-aula
curso: Claude Code Architect
especialista: Bruno Bracaioli
modulo: "05. Módulo 1 - Fundamentos"
tag: "#F33"
message_id: 35
duracao_minutos: 18.1
tamanho_mb: 220.17
atualizado: 2026-10-19
---

# #F33 04. Ecossistema Anthropic Claude Chat & Claude Code

- **Curso:** [[cursos/claude-code-architect-bracaioli/CURSO|Claude Code Architect (Bruno Bracaioli)]]
- **Módulo:** `05. Módulo 1 - Fundamentos`
- **Duração:** `18.1 min` | **Tamanho do Arquivo Original:** `220.17 MB`
- **Cérebro de Referência:** [[cerebros_referencias/Bruno_Bracaioli/PERFIL_E_FRAMEWORKS|Dossiê Bruno Bracaioli]]
- **Voltar ao Índice:** [[cursos/claude-code-architect-bracaioli/00_INDICE_CLAUDE_CODE_ARCHITECT|Índice de Aulas]]

---

## ⏱️ Transcrição Detalhada com Carimbos de Tempo

[00:00 - 00:27] Olá pessoal, bem-vindos a mais uma aula aqui do nosso treinamento e dessa vez vamos começar a conhecer o ecossistema da Anthropic, que é a empresa que criou o Cloud, o Cloud Opus, o Sonnet, o Haiku e todas essas inteligências, essas LLNs, Large Language Model, para que a gente possa utilizar, que a gente usa hoje no dia a dia, inclusive em coisas que a gente nem percebe às vezes que tem inteligência artificial embarcada.
[00:27 - 00:35] Então, vamos lá, nós vamos falar dos três principais, mas eu vou mostrar depois alguns outros que pouca gente sabe e nem imagina que existem.
[00:36 - 00:51] Mas temos então o Cloud Chat, que é aquele que provavelmente você já usou e que inclusive foi um produto principal, tanto da OpenAI com o Chat EPT, quanto o Cloud e o Gemini, que é basicamente aquilo, e você abre um chat, uma conversa,
[00:51 - 01:09] Oi, Cloud, como é que você está? Ele responde, aquilo é o chat. E hoje você tem, obviamente, no chat, funcionalidades muito mais avançadas, como o Deep Search, que é uma pesquisa profunda, o próprio Web Search Padrão, que é uma pesquisa ali para buscar uma informação atualizada fora da janela de treinamento do Cloud.
[01:09 - 01:13] Se você quiser, na verdade, se quiser não, eu que tenho que querer, né?
[01:13 - 01:19] Então, o Cloud, os modelos, as LLMs, elas foram, elas têm uma data de corte, né?
[01:19 - 01:21] Você já deve ter visto isso.
[01:21 - 01:23] O que significa isso?
[01:23 - 01:42] Quando eles vão lá desenhar e criar o Cloud, por exemplo, eles pegam muitos dados, muitos parâmetros, enfim, contextos, muitos dados, vamos, melhor dizendo, eles pegam esses dados até, não sei, a data de corte 2024, 10 do 10 de 2024.
[01:43 - 01:48] A partir do 10 de 2024 para trás, o modelo sabe tudo, tá?
[01:49 - 02:04] De 10 de 2024 para frente, ele não sabe, porque aqueles dados para trás foram os dados usados no treinamento, onde, então, aqueles dados são ali convertidos em chunks, né?
[02:04 - 02:22] Depois, são trechos, né? Que a gente pode chamar de tokens, e depois esses chunks são transformados em vetores matemáticos, e aí sim, depois são utilizados no treinamento, e aí tem uma série de outras camadas, fine-tune, etc., que eu não vou entrar aqui, tá? Nesse treinamento.
[02:23 - 02:25] Mas só para vocês saberem mais ou menos como existe.
[02:25 - 02:35] Então, essas ferramentas de websearch, elas são ideais para você buscar uma informação fora da janela de contexto de treinamento que a IA teve naquele modelo.
[02:35 - 02:47] Cada uma desses modelos tem uma data de corte mais recente, então, lançou o 4.7, provavelmente a data de corte dele é mais recente do que o modelo 4.6, e assim por diante.
[02:48 - 02:54] Então, temos aqui um resuminho, Cloud Chat, ele vai rodar no browser ou no app, eu vou mostrar os dois.
[02:54 - 03:10] Então, o browser é o cloud.ai, você vai lá, acessa, o app é a versão desktop que você baixa para utilizar na sua máquina, mas ele tem acesso ainda ao servidor da Anthrop, do cloud lá do servidor.
[03:10 - 03:19] Temos o cloud.work, e você vai trabalhar com ele, na verdade, no app, no desktop, e a ideia dele também ser colaborativo.
[03:19 - 03:32] Então, eu não vou entrar nesse sentido, né, que você tem os planos enterprise e o de plano team, e você consegue fazer configurações ali de equipes, né, com cada um acesso a uma coisa, ou cada um acesso a várias coisas ao mesmo tempo.
[03:33 - 03:41] Então, você pode fazer um trabalho colaborativo, mas a ideia principal do co-work é que ele seja um co-work seu.
[03:42 - 03:47] Então, ele pode executar tarefas que sejam a que você faria.
[03:47 - 04:00] Por exemplo, você pode deixar o cloud co-work, programar ele, né, criar uma tarefa para ele, para que ele execute todo dia de manhã, ele veja a sua caixa de e-mails, através do MCP, Model Context Protocol.
[04:01 - 04:16] Eu vou explicar já o que é isso no módulo 3, para que ele possa acessar a sua caixa de e-mails e resumir, e às vezes, ah, isso aqui é Espanha, isso aqui é não sei o que, isso aqui, o que importa é que seu chefe realmente falou algo que você precisa saber.
[04:16 - 04:18] Enfim, todo dia de manhã ele pode fazer isso para você.
[04:19 - 04:33] E assim como diversas outras coisas, calendário, tem o Cloud Browser, que eu vou falar depois, que ele pode executar atividades como até preencher formulário, até realizar compras no seu nome, obviamente você tem que dar essas permissões, mas só para você saber que existe.
[04:34 - 04:36] E o Cloud Code, que é o foco desse treinamento.
[04:36 - 04:40] Então, o Cloud Code, ele é uma ferramenta focada em desenvolvimento.
[04:40 - 04:44] Bruno, qual a diferença principal do Cloud Code para todas as outras?
[04:45 - 04:52] Na verdade, mais ou menos, mas a ideia do Cloud Code é que ele é uma especialização focada para projetos, para código, né?
[04:52 - 05:02] E a diferença principal também é que ele roda com acesso ao seu projeto, à sua máquina, às suas pastas que você tem de arquivos.
[05:03 - 05:10] Então, ao invés de você ter que explicar para ele, ó, meu projeto é assim, ele vai lá e acessa o seu projeto e ele mesmo vê como é que é.
[05:10 - 05:15] Então, essa é uma das principais características mais poderosas do Cloud, que é exatamente isso.
[05:15 - 05:17] Então, deixa eu ver só uma coisa.
[05:18 - 05:21] É, aqui vai, aqui, né, um pouquinho, essa apresentação eu vou deixar para vocês.
[05:22 - 05:29] Eu, inclusive, ela foi criada, inclusive, com o Cloud Design, que é uma das funcionalidades que já já eu abri para vocês verem.
[05:30 - 05:33] E a... e para você instalar ele é muito simples, né?
[05:33 - 05:39] Você vai utilizar esse comando, npm install, para você colocar ele na sua máquina.
[05:40 - 05:46] Tanto para... você pode instalar ele tanto para Mac, Windows, Linux, né, que são sistemas operacionais.
[05:47 - 05:56] E você vai acessar o seu projeto, isso aqui é uma linguagem Linux, né, então CD, meu projeto, que é para você acessar o projeto e depois simplesmente digitar...
[05:56 - 06:06] barra, é, simplesmente digitar Cloud e ele vai iniciar, você vai poder fazer ele iniciar o seu projeto utilizando o desenvolvimento agêntico, utilizando o Cloud.
[06:06 - 06:12] Só para você saber, tá, curiosidade, o Cloud Code não é a única ferramenta de desenvolvimento agêntico que a gente tem.
[06:12 - 06:15] Temos o Codex, que é da OpenAI, tá, e tem vários outros também.
[06:16 - 06:17] Mas essas são as duas principais.
[06:18 - 06:24] E o Cloud Code, então, ele roda local no seu código e não para terceiros.
[06:24 - 06:32] Então você está desenvolvendo ali na sua máquina, pode utilizar ele tanto pelo próprio chat lá no cloud.ai,
[06:32 - 06:44] você pode usar o Cloud Code no terminal do seu computador, sem nenhum, diretamente no terminal, sem nenhuma, nenhuma plataforma ali atuando, intermediando.
[06:44 - 06:56] Você pode usar o Cloud Code, que é um dos formatos que eu mais uso dentro do VS Code, que é esse aqui, e aqui, na verdade, através do WSL,
[06:56 - 07:05] que é o Windows, Windows for Linux, alguma coisa assim, Subsoftware, eu não lembro qual que é a definição.
[07:05 - 07:15] Mas você, e pode utilizar ele também, deixa eu só sair aqui, você pode utilizar ele também dentro do App Desktop,
[07:15 - 07:18] que a gente vai ver depois como faz para baixar.
[07:18 - 07:22] Então, tem todas essas opções que você pode utilizar.
[07:22 - 07:30] Então, Cloud Cowork, Cloud Chat, mas o nosso foco aqui é o Cloud, o Cloud Code.
[07:31 - 07:41] Nas próximas aulas, eu vou mostrar principalmente o desenvolvimento, na verdade, eu vou iniciar, acho que provavelmente eu vou iniciar aqui pelo próprio Dash,
[07:42 - 07:48] pelo desktop, ou pelo VS Code, para que a gente possa desenvolver mais rápido.
[07:48 - 07:54] Aliás, acho que fica até melhor, menos coisas para vocês fazerem, utilizando o próprio app, tá?
[07:54 - 07:57] Então, acredito que vai ser nesse sentido, então.
[07:58 - 08:06] Mas, é interessante, talvez eu deixe uma outra versão onde a gente pode utilizar também desktop, que é isso aqui, tá?
[08:06 - 08:09] Então, vamos lá. O que a gente pode brincar aqui?
[08:09 - 08:13] Vamos inicialmente mostrar o Cloud Chat, tá?
[08:13 - 08:17] Temos diversas funcionalidades, aqui está o Deep Search, que é a pesquisa profunda.
[08:18 - 08:21] Temos aqui também as Skills, tá?
[08:21 - 08:23] Qual a diferença de um Skill para um Connector?
[08:23 - 08:27] O Skill é uma descrição de como que ele executa algo.
[08:27 - 08:33] E o Connector é uma forma de ele se comunicar com algum serviço terceiro.
[08:34 - 08:44] Então, a Skill é, por exemplo, como ele vai escrever o e-mail e o Connector é como que ele vai acessar o e-mail.
[08:44 - 08:44] Entendeu?
[08:44 - 08:53] Então, ele vai utilizar aqui, por exemplo, não está conectado, mas ele pode utilizar o Connector do Gmail para acessar a sua caixa de e-mail.
[08:53 - 09:04] Aqui, só adiantando, isso aqui é depois, eu vou mostrar para vocês como desenvolver os agentes, a agência de tráfego pago 100% feita por IA.
[09:04 - 09:08] Então, aí eu utilizei o Cloud MVP, o MCP, só para você saber que já está conectado.
[09:09 - 09:19] E você pode, então, conectar ele com diversas plataformas de terceiro, inclusive conectar com, provavelmente você deve estar assistindo esse treinamento ou na Ruba,
[09:20 - 09:27] ou na minha própria área de membros, que é a primeira plataforma do mundo que é conectada ao Cloud VMCP.
[09:28 - 09:29] Model Contest Protocol.
[09:30 - 09:32] Então, aqui nós temos o Cloud Chat.
[09:33 - 09:41] O Cloud Chat, como eu disse depois, a gente vai falar mais de cada um deles, mas você pode adicionar projeto, tem um limite de arquivo,
[09:41 - 09:45] é diferente do Cloud Code, que ele acessa de fato e ele mesmo vai lá e analisa.
[09:46 - 09:51] Você pode adicionar arquivos, imagens, você pode definir o estilo com que ele vai falar com você.
[09:52 - 09:59] A diferença do Research para Web Research é Web Research, pesquisa rápida, acessa o meu site e vê isso aqui, ele vai lá e faz.
[09:59 - 10:02] Research é uma pesquisa profunda, Deep Search.
[10:02 - 10:09] Então, você quer, digamos que você queira fazer um estudo sobre todas as IAs do mercado e o que cada uma é melhor,
[10:10 - 10:16] considerando aqueles testes que a galera faz, que me fugiu agora a palavra,
[10:16 - 10:26] mas são testes que a galera faz para comparar ali como cada uma das IAs vai performar em determinados contextos.
[10:26 - 10:34] Então, você pode fazer e ele vai analisar diversas contas, ele vai comparar essas sem encontrar informações que sejam contraditórias,
[10:34 - 10:41] mas ele vai iniciar uma nova rama de pesquisa para matar aquilo e realmente ver até onde aquilo está certo,
[10:41 - 10:44] quem está com a informação errada, enfim, é bem completo.
[10:45 - 10:52] A pesquisa Web Search pode ir praticamente quase instantânea, demora menos de um minuto.
[10:52 - 10:57] A pesquisa de Research, que é a Deep Search, demora ali de 5 até mais de 50 minutos.
[10:57 - 11:00] Então, só para você saber o nível de profundidade que essa aqui vai.
[11:01 - 11:12] E aqui, para a gente, se você quiser, ah, os artefacts são como se fosse pequenas cápsulas de execução de alguma coisa.
[11:12 - 11:19] Então, desde texto, pode ser um documento, um PDF, um documento Word, um arquivo MD, que é Markdown,
[11:19 - 11:26] ou pode ser também um próprio site que ele cria ali dentro e tudo que ele roda fica só ali,
[11:26 - 11:31] que não se propaga para os outros projetos, fica apenas naquela janelinha de execução, tá?
[11:32 - 11:35] Então, aqui é um pouquinho sobre a interface do chat.
[11:36 - 11:40] Para você, se você quiser aqui, deixa eu ver aqui, podemos acessar aqui.
[11:41 - 11:45] Está aqui o code, né? Para mostrar os projetos, chat, search no chat.
[11:45 - 11:51] Aqui, se você clicar em design, vai abrir essa plataforma, que é a plataforma que eu usei para criar essa apresentação.
[11:52 - 11:59] Basicamente, você consegue definir sites para apresentações, e-books você pode usar para criar.
[11:59 - 12:02] Ele é bem legal, está bem top, foi lançado recentemente.
[12:02 - 12:04] Então, está sensacional.
[12:05 - 12:09] Mas não vou falar muito dela, só para você saber que existe, mas essa é a responsabilidade dela.
[12:09 - 12:11] Ela vai criar apresentações visuais, obviamente.
[12:13 - 12:18] Aqui, um negócio que é interessante, você deve sempre criar projetos
[12:18 - 12:23] para que, quando você, digamos, você vai utilizar o cloud ou qualquer outra ferramenta,
[12:23 - 12:25] o GPT, eu sei que obviamente tem,
[12:25 - 12:27] mas você pode criar projeto.
[12:27 - 12:28] O que é um projeto?
[12:28 - 12:34] O projeto, ele é como se fosse uma pasta onde você salva as conversas que você teve,
[12:34 - 12:38] e essas conversas, elas podem compartilhar contexto entre elas.
[12:38 - 12:43] Então, digamos que eu queira escrever um livro, e aí eu vou criar um projeto chamado livro do Bruno.
[12:44 - 12:52] E aí, todo o chat que eu criar dentro desse projeto, o próprio cloud, quando você iniciar qualquer novo chat,
[12:52 - 12:56] ele já vai saber do que se trata, daquele contexto, para você não ter que ficar repetindo informação.
[12:56 - 13:01] Então, por exemplo, aqui eu vou criar o livro do Bruno.
[13:02 - 13:10] E aqui você pode descrever o seu projeto, então vou só copiar e colar aqui, e create.
[13:11 - 13:19] Beleza, agora você pode adicionar aqui instruções, e essas instruções serão compartilhadas em todas as outras janelas,
[13:19 - 13:22] os chats que você iniciar, para você não ter que ficar repetindo.
[13:22 - 13:26] Então, você pode, por exemplo, colocar aqui o sumário do seu livro,
[13:27 - 13:32] e a instrução de qual é a sua história, uma sinopse, tal.
[13:33 - 13:36] E quando você for abrir novos chats, você fala,
[13:36 - 13:41] Cláudio, estamos construindo, estamos escrevendo o capítulo X.
[13:42 - 13:44] Ele já vai saber do que é, vai saber do que já fez antes,
[13:44 - 13:47] e você vai continuar a escrever de uma forma mais otimizada.
[13:47 - 13:52] E você pode compartilhar esses projetos com a sua empresa ou com a sua equipe,
[13:52 - 13:57] se você tiver um plano team, team, né, de time, não de team de jovem, mas de team,
[13:57 - 13:59] e também, ou team, sei lá,
[13:59 - 14:03] e você pode também compartilhar com a sua empresa se tiver no plano enterprise.
[14:03 - 14:07] Então, a diferença do plano team é que você pode compartilhar acesso,
[14:07 - 14:11] e o enterprise tem uma questão mais ali burocrática e de governança.
[14:11 - 14:17] Então, vai ter a pessoa, que é o admin, e ele vai conseguir determinar o que cada um vê,
[14:17 - 14:19] até onde cada um vai, tem essa questão de governança.
[14:19 - 14:23] Então, essa é a principal diferença do team, do time, para o enterprise.
[14:24 - 14:28] E, beleza, acho que demos um geral aqui pelo chat, tá?
[14:28 - 14:30] Vamos agora também...
[14:31 - 14:33] Já podemos falar do Cloud Code.
[14:34 - 14:35] Aqui você tem...
[14:38 - 14:43] Então, aqui temos a parte de chat do Cloud Code,
[14:44 - 14:46] mas não recomendo usar por aqui, tá?
[14:46 - 14:48] A ideia do Cloud Code é você usar na sua máquina,
[14:49 - 14:52] para você poder usar o poder dele, que é acessar o seu projeto.
[14:52 - 14:54] Então, vamos baixar o desktop.
[14:54 - 14:56] Você vai digitar aqui, Cloud Download.
[15:01 - 15:02] E você vai...
[15:03 - 15:05] Ah, dashboard aí, trocou sem querer.
[15:07 - 15:07] Download.
[15:09 - 15:11] E você pode clicar em Download para o Windows,
[15:11 - 15:17] ou você pode buscar aí para o seu sistema operacional.
[15:17 - 15:20] Então, temos aqui Download Cloud.
[15:20 - 15:23] Ele vai, acho que, já trazer para todos os formatos.
[15:23 - 15:23] Então, é isso aqui.
[15:24 - 15:28] Você pode utilizar o Cloud no Mac, o Windows,
[15:29 - 15:33] e também, provavelmente, tem a versão Linux aqui em algum lugar.
[15:33 - 15:37] Mas, você pode, então, fazer o download aqui,
[15:37 - 15:42] e eu recomendo que você faça para que a gente fique a mesma página, tá?
[15:42 - 15:44] Então, quando você iniciar uma nova sessão,
[15:45 - 15:48] aqui já está, na verdade, porque eu estou com um projeto criado.
[15:48 - 15:50] Então, tudo que isso aqui já é do meu próprio projeto.
[15:51 - 15:53] Vou mostrar algumas configurações depois aqui,
[15:53 - 15:55] mas o foco agora é fazer um overview.
[15:55 - 16:02] E, continuando sobre as outras funcionalidades do ecossistema do Cloud,
[16:02 - 16:05] temos aqui, então, Cloud Cowork, Cloud Secret.
[16:06 - 16:06] Ah, isso aqui é novo.
[16:06 - 16:07] Isso aqui lançou hoje, galera.
[16:08 - 16:09] Isso aqui lançou hoje.
[16:09 - 16:11] Isso aqui nem eu vi direito ainda.
[16:11 - 16:12] O Secret é novo.
[16:12 - 16:13] Então, from scan to fix.
[16:14 - 16:18] Eu sei que tem alguma coisa, tem uma integração bacana com o Cloud Code também.
[16:19 - 16:19] Então,
[16:19 - 16:26] se eu não me engano, ele te dá um comando, né?
[16:26 - 16:30] Vou deixar um arquivo aí para vocês, né?
[16:30 - 16:31] Para vocês estudarem também.
[16:32 - 16:33] Mas, basicamente,
[16:33 - 16:34] pelo Gending GIF,
[16:34 - 16:36] por enquanto, ele está ativo apenas para o plano
[16:36 - 16:40] Enterprise, tá?
[16:40 - 16:43] Então, é só para a gente não interessa agora,
[16:43 - 16:44] mas eu vou mostrar.
[16:44 - 16:48] Eu já criei para vocês praticamente um Cloud Security também,
[16:48 - 16:50] porque a gente usa o Cloud e ele vai executar vários
[16:50 - 16:54] prontos scripts de verificação de segurança.
[16:54 - 16:56] Então, só para saber que lançou hoje isso aí, bem legal.
[16:57 - 16:59] E temos o Cloud for Chrome,
[16:59 - 17:02] que é uma extensão do Chrome que você pode usar para executar ações,
[17:02 - 17:04] como realizar uma compra, preencher um formulário,
[17:05 - 17:08] ou fazer qualquer coisa chata que você faça todos os dias.
[17:08 - 17:10] Você pode utilizar o Cloud Chrome para isso.
[17:10 - 17:12] Temos o Cloud for Slack.
[17:12 - 17:13] Slack é uma...
[17:13 - 17:14] É uma...
[17:14 - 17:15] Como se fosse um...
[17:15 - 17:16] Tipo, um negócio de chat, né?
[17:17 - 17:19] Para entre, geralmente, equipes e empresas,
[17:19 - 17:21] principalmente de programação.
[17:22 - 17:23] Temos o Cloud for Excel.
[17:24 - 17:25] Ele já deve imaginar o que é o Excel.
[17:25 - 17:26] Plata planilha.
[17:26 - 17:28] Então, o Cloud que atua ali como um auxiliar
[17:28 - 17:30] para você desenvolver e encontrar informações no Excel.
[17:31 - 17:33] Cloud for PowerPoint, né?
[17:33 - 17:34] Também, auto-explicativo,
[17:34 - 17:38] para você utilizar ele para desenvolver e criar apresentações.
[17:38 - 17:39] For Word também.
[17:39 - 17:41] Então, parceria boa aí com a...
[17:41 - 17:43] Parceria boa, então, com a Microsoft.
[17:44 - 17:46] E as skills, que são aquilo, né?
[17:46 - 17:47] Que a gente...
[17:47 - 17:51] Que é aquilo como se você ensinasse o Cloud a fazer tal coisa.
[17:52 - 17:53] Então, eu acho que essa aula ficou grande.
[17:53 - 17:54] Ficou quase 20 minutos.
[17:55 - 17:56] Então, vamos...
[17:56 - 17:57] Eu vou encerrar por aqui.
[17:57 - 18:00] Na próxima aula, a gente continua com o nosso treinamento.
[18:00 - 18:01] Espero que tenham gostado.
[18:01 - 18:02] Fiquem com Deus e até a próxima.

---

## 📄 Transcrição Integral Contínua

Olá pessoal, bem-vindos a mais uma aula aqui do nosso treinamento e dessa vez vamos começar a conhecer o ecossistema da Anthropic, que é a empresa que criou o Cloud, o Cloud Opus, o Sonnet, o Haiku e todas essas inteligências, essas LLNs, Large Language Model, para que a gente possa utilizar, que a gente usa hoje no dia a dia, inclusive em coisas que a gente nem percebe às vezes que tem inteligência artificial embarcada.
Então, vamos lá, nós vamos falar dos três principais, mas eu vou mostrar depois alguns outros que pouca gente sabe e nem imagina que existem.
Mas temos então o Cloud Chat, que é aquele que provavelmente você já usou e que inclusive foi um produto principal, tanto da OpenAI com o Chat EPT, quanto o Cloud e o Gemini, que é basicamente aquilo, e você abre um chat, uma conversa,
Oi, Cloud, como é que você está? Ele responde, aquilo é o chat. E hoje você tem, obviamente, no chat, funcionalidades muito mais avançadas, como o Deep Search, que é uma pesquisa profunda, o próprio Web Search Padrão, que é uma pesquisa ali para buscar uma informação atualizada fora da janela de treinamento do Cloud.
Se você quiser, na verdade, se quiser não, eu que tenho que querer, né?
Então, o Cloud, os modelos, as LLMs, elas foram, elas têm uma data de corte, né?
Você já deve ter visto isso.
O que significa isso?
Quando eles vão lá desenhar e criar o Cloud, por exemplo, eles pegam muitos dados, muitos parâmetros, enfim, contextos, muitos dados, vamos, melhor dizendo, eles pegam esses dados até, não sei, a data de corte 2024, 10 do 10 de 2024.
A partir do 10 de 2024 para trás, o modelo sabe tudo, tá?
De 10 de 2024 para frente, ele não sabe, porque aqueles dados para trás foram os dados usados no treinamento, onde, então, aqueles dados são ali convertidos em chunks, né?
Depois, são trechos, né? Que a gente pode chamar de tokens, e depois esses chunks são transformados em vetores matemáticos, e aí sim, depois são utilizados no treinamento, e aí tem uma série de outras camadas, fine-tune, etc., que eu não vou entrar aqui, tá? Nesse treinamento.
Mas só para vocês saberem mais ou menos como existe.
Então, essas ferramentas de websearch, elas são ideais para você buscar uma informação fora da janela de contexto de treinamento que a IA teve naquele modelo.
Cada uma desses modelos tem uma data de corte mais recente, então, lançou o 4.7, provavelmente a data de corte dele é mais recente do que o modelo 4.6, e assim por diante.
Então, temos aqui um resuminho, Cloud Chat, ele vai rodar no browser ou no app, eu vou mostrar os dois.
Então, o browser é o cloud.ai, você vai lá, acessa, o app é a versão desktop que você baixa para utilizar na sua máquina, mas ele tem acesso ainda ao servidor da Anthrop, do cloud lá do servidor.
Temos o cloud.work, e você vai trabalhar com ele, na verdade, no app, no desktop, e a ideia dele também ser colaborativo.
Então, eu não vou entrar nesse sentido, né, que você tem os planos enterprise e o de plano team, e você consegue fazer configurações ali de equipes, né, com cada um acesso a uma coisa, ou cada um acesso a várias coisas ao mesmo tempo.
Então, você pode fazer um trabalho colaborativo, mas a ideia principal do co-work é que ele seja um co-work seu.
Então, ele pode executar tarefas que sejam a que você faria.
Por exemplo, você pode deixar o cloud co-work, programar ele, né, criar uma tarefa para ele, para que ele execute todo dia de manhã, ele veja a sua caixa de e-mails, através do MCP, Model Context Protocol.
Eu vou explicar já o que é isso no módulo 3, para que ele possa acessar a sua caixa de e-mails e resumir, e às vezes, ah, isso aqui é Espanha, isso aqui é não sei o que, isso aqui, o que importa é que seu chefe realmente falou algo que você precisa saber.
Enfim, todo dia de manhã ele pode fazer isso para você.
E assim como diversas outras coisas, calendário, tem o Cloud Browser, que eu vou falar depois, que ele pode executar atividades como até preencher formulário, até realizar compras no seu nome, obviamente você tem que dar essas permissões, mas só para você saber que existe.
E o Cloud Code, que é o foco desse treinamento.
Então, o Cloud Code, ele é uma ferramenta focada em desenvolvimento.
Bruno, qual a diferença principal do Cloud Code para todas as outras?
Na verdade, mais ou menos, mas a ideia do Cloud Code é que ele é uma especialização focada para projetos, para código, né?
E a diferença principal também é que ele roda com acesso ao seu projeto, à sua máquina, às suas pastas que você tem de arquivos.
Então, ao invés de você ter que explicar para ele, ó, meu projeto é assim, ele vai lá e acessa o seu projeto e ele mesmo vê como é que é.
Então, essa é uma das principais características mais poderosas do Cloud, que é exatamente isso.
Então, deixa eu ver só uma coisa.
É, aqui vai, aqui, né, um pouquinho, essa apresentação eu vou deixar para vocês.
Eu, inclusive, ela foi criada, inclusive, com o Cloud Design, que é uma das funcionalidades que já já eu abri para vocês verem.
E a... e para você instalar ele é muito simples, né?
Você vai utilizar esse comando, npm install, para você colocar ele na sua máquina.
Tanto para... você pode instalar ele tanto para Mac, Windows, Linux, né, que são sistemas operacionais.
E você vai acessar o seu projeto, isso aqui é uma linguagem Linux, né, então CD, meu projeto, que é para você acessar o projeto e depois simplesmente digitar...
barra, é, simplesmente digitar Cloud e ele vai iniciar, você vai poder fazer ele iniciar o seu projeto utilizando o desenvolvimento agêntico, utilizando o Cloud.
Só para você saber, tá, curiosidade, o Cloud Code não é a única ferramenta de desenvolvimento agêntico que a gente tem.
Temos o Codex, que é da OpenAI, tá, e tem vários outros também.
Mas essas são as duas principais.
E o Cloud Code, então, ele roda local no seu código e não para terceiros.
Então você está desenvolvendo ali na sua máquina, pode utilizar ele tanto pelo próprio chat lá no cloud.ai,
você pode usar o Cloud Code no terminal do seu computador, sem nenhum, diretamente no terminal, sem nenhuma, nenhuma plataforma ali atuando, intermediando.
Você pode usar o Cloud Code, que é um dos formatos que eu mais uso dentro do VS Code, que é esse aqui, e aqui, na verdade, através do WSL,
que é o Windows, Windows for Linux, alguma coisa assim, Subsoftware, eu não lembro qual que é a definição.
Mas você, e pode utilizar ele também, deixa eu só sair aqui, você pode utilizar ele também dentro do App Desktop,
que a gente vai ver depois como faz para baixar.
Então, tem todas essas opções que você pode utilizar.
Então, Cloud Cowork, Cloud Chat, mas o nosso foco aqui é o Cloud, o Cloud Code.
Nas próximas aulas, eu vou mostrar principalmente o desenvolvimento, na verdade, eu vou iniciar, acho que provavelmente eu vou iniciar aqui pelo próprio Dash,
pelo desktop, ou pelo VS Code, para que a gente possa desenvolver mais rápido.
Aliás, acho que fica até melhor, menos coisas para vocês fazerem, utilizando o próprio app, tá?
Então, acredito que vai ser nesse sentido, então.
Mas, é interessante, talvez eu deixe uma outra versão onde a gente pode utilizar também desktop, que é isso aqui, tá?
Então, vamos lá. O que a gente pode brincar aqui?
Vamos inicialmente mostrar o Cloud Chat, tá?
Temos diversas funcionalidades, aqui está o Deep Search, que é a pesquisa profunda.
Temos aqui também as Skills, tá?
Qual a diferença de um Skill para um Connector?
O Skill é uma descrição de como que ele executa algo.
E o Connector é uma forma de ele se comunicar com algum serviço terceiro.
Então, a Skill é, por exemplo, como ele vai escrever o e-mail e o Connector é como que ele vai acessar o e-mail.
Entendeu?
Então, ele vai utilizar aqui, por exemplo, não está conectado, mas ele pode utilizar o Connector do Gmail para acessar a sua caixa de e-mail.
Aqui, só adiantando, isso aqui é depois, eu vou mostrar para vocês como desenvolver os agentes, a agência de tráfego pago 100% feita por IA.
Então, aí eu utilizei o Cloud MVP, o MCP, só para você saber que já está conectado.
E você pode, então, conectar ele com diversas plataformas de terceiro, inclusive conectar com, provavelmente você deve estar assistindo esse treinamento ou na Ruba,
ou na minha própria área de membros, que é a primeira plataforma do mundo que é conectada ao Cloud VMCP.
Model Contest Protocol.
Então, aqui nós temos o Cloud Chat.
O Cloud Chat, como eu disse depois, a gente vai falar mais de cada um deles, mas você pode adicionar projeto, tem um limite de arquivo,
é diferente do Cloud Code, que ele acessa de fato e ele mesmo vai lá e analisa.
Você pode adicionar arquivos, imagens, você pode definir o estilo com que ele vai falar com você.
A diferença do Research para Web Research é Web Research, pesquisa rápida, acessa o meu site e vê isso aqui, ele vai lá e faz.
Research é uma pesquisa profunda, Deep Search.
Então, você quer, digamos que você queira fazer um estudo sobre todas as IAs do mercado e o que cada uma é melhor,
considerando aqueles testes que a galera faz, que me fugiu agora a palavra,
mas são testes que a galera faz para comparar ali como cada uma das IAs vai performar em determinados contextos.
Então, você pode fazer e ele vai analisar diversas contas, ele vai comparar essas sem encontrar informações que sejam contraditórias,
mas ele vai iniciar uma nova rama de pesquisa para matar aquilo e realmente ver até onde aquilo está certo,
quem está com a informação errada, enfim, é bem completo.
A pesquisa Web Search pode ir praticamente quase instantânea, demora menos de um minuto.
A pesquisa de Research, que é a Deep Search, demora ali de 5 até mais de 50 minutos.
Então, só para você saber o nível de profundidade que essa aqui vai.
E aqui, para a gente, se você quiser, ah, os artefacts são como se fosse pequenas cápsulas de execução de alguma coisa.
Então, desde texto, pode ser um documento, um PDF, um documento Word, um arquivo MD, que é Markdown,
ou pode ser também um próprio site que ele cria ali dentro e tudo que ele roda fica só ali,
que não se propaga para os outros projetos, fica apenas naquela janelinha de execução, tá?
Então, aqui é um pouquinho sobre a interface do chat.
Para você, se você quiser aqui, deixa eu ver aqui, podemos acessar aqui.
Está aqui o code, né? Para mostrar os projetos, chat, search no chat.
Aqui, se você clicar em design, vai abrir essa plataforma, que é a plataforma que eu usei para criar essa apresentação.
Basicamente, você consegue definir sites para apresentações, e-books você pode usar para criar.
Ele é bem legal, está bem top, foi lançado recentemente.
Então, está sensacional.
Mas não vou falar muito dela, só para você saber que existe, mas essa é a responsabilidade dela.
Ela vai criar apresentações visuais, obviamente.
Aqui, um negócio que é interessante, você deve sempre criar projetos
para que, quando você, digamos, você vai utilizar o cloud ou qualquer outra ferramenta,
o GPT, eu sei que obviamente tem,
mas você pode criar projeto.
O que é um projeto?
O projeto, ele é como se fosse uma pasta onde você salva as conversas que você teve,
e essas conversas, elas podem compartilhar contexto entre elas.
Então, digamos que eu queira escrever um livro, e aí eu vou criar um projeto chamado livro do Bruno.
E aí, todo o chat que eu criar dentro desse projeto, o próprio cloud, quando você iniciar qualquer novo chat,
ele já vai saber do que se trata, daquele contexto, para você não ter que ficar repetindo informação.
Então, por exemplo, aqui eu vou criar o livro do Bruno.
E aqui você pode descrever o seu projeto, então vou só copiar e colar aqui, e create.
Beleza, agora você pode adicionar aqui instruções, e essas instruções serão compartilhadas em todas as outras janelas,
os chats que você iniciar, para você não ter que ficar repetindo.
Então, você pode, por exemplo, colocar aqui o sumário do seu livro,
e a instrução de qual é a sua história, uma sinopse, tal.
E quando você for abrir novos chats, você fala,
Cláudio, estamos construindo, estamos escrevendo o capítulo X.
Ele já vai saber do que é, vai saber do que já fez antes,
e você vai continuar a escrever de uma forma mais otimizada.
E você pode compartilhar esses projetos com a sua empresa ou com a sua equipe,
se você tiver um plano team, team, né, de time, não de team de jovem, mas de team,
e também, ou team, sei lá,
e você pode também compartilhar com a sua empresa se tiver no plano enterprise.
Então, a diferença do plano team é que você pode compartilhar acesso,
e o enterprise tem uma questão mais ali burocrática e de governança.
Então, vai ter a pessoa, que é o admin, e ele vai conseguir determinar o que cada um vê,
até onde cada um vai, tem essa questão de governança.
Então, essa é a principal diferença do team, do time, para o enterprise.
E, beleza, acho que demos um geral aqui pelo chat, tá?
Vamos agora também...
Já podemos falar do Cloud Code.
Aqui você tem...
Então, aqui temos a parte de chat do Cloud Code,
mas não recomendo usar por aqui, tá?
A ideia do Cloud Code é você usar na sua máquina,
para você poder usar o poder dele, que é acessar o seu projeto.
Então, vamos baixar o desktop.
Você vai digitar aqui, Cloud Download.
E você vai...
Ah, dashboard aí, trocou sem querer.
Download.
E você pode clicar em Download para o Windows,
ou você pode buscar aí para o seu sistema operacional.
Então, temos aqui Download Cloud.
Ele vai, acho que, já trazer para todos os formatos.
Então, é isso aqui.
Você pode utilizar o Cloud no Mac, o Windows,
e também, provavelmente, tem a versão Linux aqui em algum lugar.
Mas, você pode, então, fazer o download aqui,
e eu recomendo que você faça para que a gente fique a mesma página, tá?
Então, quando você iniciar uma nova sessão,
aqui já está, na verdade, porque eu estou com um projeto criado.
Então, tudo que isso aqui já é do meu próprio projeto.
Vou mostrar algumas configurações depois aqui,
mas o foco agora é fazer um overview.
E, continuando sobre as outras funcionalidades do ecossistema do Cloud,
temos aqui, então, Cloud Cowork, Cloud Secret.
Ah, isso aqui é novo.
Isso aqui lançou hoje, galera.
Isso aqui lançou hoje.
Isso aqui nem eu vi direito ainda.
O Secret é novo.
Então, from scan to fix.
Eu sei que tem alguma coisa, tem uma integração bacana com o Cloud Code também.
Então,
se eu não me engano, ele te dá um comando, né?
Vou deixar um arquivo aí para vocês, né?
Para vocês estudarem também.
Mas, basicamente,
pelo Gending GIF,
por enquanto, ele está ativo apenas para o plano
Enterprise, tá?
Então, é só para a gente não interessa agora,
mas eu vou mostrar.
Eu já criei para vocês praticamente um Cloud Security também,
porque a gente usa o Cloud e ele vai executar vários
prontos scripts de verificação de segurança.
Então, só para saber que lançou hoje isso aí, bem legal.
E temos o Cloud for Chrome,
que é uma extensão do Chrome que você pode usar para executar ações,
como realizar uma compra, preencher um formulário,
ou fazer qualquer coisa chata que você faça todos os dias.
Você pode utilizar o Cloud Chrome para isso.
Temos o Cloud for Slack.
Slack é uma...
É uma...
Como se fosse um...
Tipo, um negócio de chat, né?
Para entre, geralmente, equipes e empresas,
principalmente de programação.
Temos o Cloud for Excel.
Ele já deve imaginar o que é o Excel.
Plata planilha.
Então, o Cloud que atua ali como um auxiliar
para você desenvolver e encontrar informações no Excel.
Cloud for PowerPoint, né?
Também, auto-explicativo,
para você utilizar ele para desenvolver e criar apresentações.
For Word também.
Então, parceria boa aí com a...
Parceria boa, então, com a Microsoft.
E as skills, que são aquilo, né?
Que a gente...
Que é aquilo como se você ensinasse o Cloud a fazer tal coisa.
Então, eu acho que essa aula ficou grande.
Ficou quase 20 minutos.
Então, vamos...
Eu vou encerrar por aqui.
Na próxima aula, a gente continua com o nosso treinamento.
Espero que tenham gostado.
Fiquem com Deus e até a próxima.
