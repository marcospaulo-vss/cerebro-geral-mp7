---
tipo: transcricao-aula
curso: Claude Code Architect
especialista: Bruno Bracaioli
modulo: "10. Módulo 6 - Meta Team Agents (Agência de Tráfego Pago 100_ Automática com Multi Team Agents e Meta Ad"
tag: "#F50"
message_id: 52
duracao_minutos: 77.8
tamanho_mb: 1025.17
atualizado: 2026-10-19
---

# #F50 01CONS~1

- **Curso:** [[cursos/claude-code-architect-bracaioli/CURSO|Claude Code Architect (Bruno Bracaioli)]]
- **Módulo:** `10. Módulo 6 - Meta Team Agents (Agência de Tráfego Pago 100_ Automática com Multi Team Agents e Meta Ad`
- **Duração:** `77.8 min` | **Tamanho do Arquivo Original:** `1025.17 MB`
- **Cérebro de Referência:** [[cerebros_referencias/Bruno_Bracaioli/PERFIL_E_FRAMEWORKS|Dossiê Bruno Bracaioli]]
- **Voltar ao Índice:** [[cursos/claude-code-architect-bracaioli/00_INDICE_CLAUDE_CODE_ARCHITECT|Índice de Aulas]]

---

## ⏱️ Transcrição Detalhada com Carimbos de Tempo

[00:00 - 00:20] Fala galera, bem-vindos a mais uma aula aqui do nosso treinamento Cloud Code e agora nós vamos falar dele, Introduction Meta-Ads iConnectors e basicamente isso aqui é o MCP, que significa Model Context Protocol, se você não pulou todas as aulas anteriores e você foi na aula de MCP, você sabe disso, né?
[00:21 - 00:50] Basicamente, resumindo, o MCP ele é nada mais é do que uma forma que a Anthropic criou de padronizar conexões externas ao cloud, então você tem o MCP, ele se divide em duas categorias, o MCP Client e o MCP Server, o MCP Client é o que fica no Cloud Code, na sua interface, no seu dashboard e o MCP Server é aquele que fica lá no servidor da empresa externa que está fornecendo as funcionalidades, lá ficam as tools, as descrições, as skills, tudo que essa empresa quer
[00:50 - 01:20] que o Cloud tem acesso, então basicamente isso é MCP e a meta lançou dia 29, basicamente o mundo do tráfego pago está desesperado para todo mundo entender como é que funciona, já vi alguns grandes players falando disso aqui e eu, na verdade zero choque que eles estão apenas raspando a superfície do que isso pode ser feito, porque você que está aqui nesse treinamento, além de conseguir fazer o que eles fazem, o que os grandes players fazem, a gente vai evoluir isso para
[01:20 - 01:39] tornar isso uma agência 100% automática, sim, é isso que eu estou falando, a gente vai construir uma agência 100% automática, então se você quer fazer isso, continua aí nesse treinamento e vamos lá, então manda bala aqui, então temos aqui o anúncio que a meta fez, tudo bonitinho, para variar a documentação deles é muito
[01:39 - 02:05] confusa, mas vocês adquirir o treinamento e eu já fiquei ontem mais de duas horas de madrugada estudando a documentação e vendo o que pode ser feito e batendo cabeça para identificar onde que o MCP deles ainda está engatinhando, então se der bug algumas coisas para vocês não tem problema, é normal porque eles estão ainda desenhando o MCP, mas aqui eu já fiz tudo o que dava para fazer para adiantar.
[02:05 - 02:32] Então vamos lá, antes até da gente começar, eu queria falar de uma coisa aqui que provavelmente você deve ter adquirido, se não adquiriu você vai poder adquirir agora caso queira, que é o Cloud Code Bootstrap Pro, isso aqui nada mais é do que o meu sistema, a minha arquitetura que eu uso em todos os projetos que eu desenvolvo, empacotado, bonitinho para você conseguir executar seus projetos, então ele provavelmente foi oferecido para você como order bump, se você não adquiriu naquela hora você vai poder adquirir agora.
[02:32 - 02:51] Bruno, para que isso serve? Isso aqui já vai, imagina que o Cloud Code quando você inicia um projeto ele começa burro, mais ou menos, ele não sabe nada do seu projeto, ele não sabe quais as skills, quais as técnicas, quais as habilidades, o que ele pode e não pode fazer, isso aqui é como se ele já começasse graduado em arquitetura de software.
[02:51 - 03:12] Então o Cloud ele iniciou o projeto, ele já vai saber o que é DevSecOps, ele sabe arquitetura monolítica first, depois ele miga para microserviços se for o caso, ele sabe o que é DocsCode, ele sabe o que é um RDA, ele sabe tudo isso para construir o seu projeto de uma forma profissional e segura e escalável.
[03:13 - 03:20] Então isso aí basicamente é um hack para você conseguir colocar no Cloud Code e ele pode ser adquirido.
[03:20 - 03:30] Quando você adquirir, você recebe um e-mail como este aqui, aqui está a sua cópia, está um repositório privado e você simplesmente clica no download e pronto, você baixa ele.
[03:30 - 03:33] Bruno, para que isso serve? É a arquitetura pronta para você utilizar.
[03:34 - 03:49] E aí, antes da gente ir lá para o, de fato, conectar o MCP, para você ativar o seu projeto, eu vou primeiro, deixa eu ver como eu vou fazer isso, eu vou aqui em download e vou, aqui está o que a gente acabou de baixar.
[03:49 - 03:54] Eu vou extrair, já vou jogar ele para onde a gente vai desenvolver, no arquivo C, beleza?
[03:55 - 04:00] Aqui eu acho que eu já tinha feito alguns testes, mas não tem problema, vou selecionar a pasta e vou extrair.
[04:01 - 04:03] Ok, então deixa eu ver onde que ele está.
[04:03 - 04:05] Então ele está aqui, beleza?
[04:05 - 04:26] E agora eu vou só trocar o nome dele para MCP, aliás, meta, agente, agente que, ads, só que na verdade eu vou trocar esse estreco aqui para underline e vou deixar tudo em minúsculo, por padrão, agents.
[04:26 - 04:28] Vai, meta, ads, agents, melhor.
[04:29 - 04:31] E ok, temos aqui o nosso projeto.
[04:31 - 04:48] Agora, eu vou abrir o VS Code, num projeto sem nada, está aqui, e vou vir em File, depois Open Folder, C e Meta Ads Agents, selecionar Folder.
[04:49 - 04:50] Aqui temos o projeto então.
[04:51 - 04:53] Aí, isso aqui é o que você encontra quando você adquirir.
[04:54 - 05:01] Ele já vem com estrutura de memória de agentes para o Cloud saber como que ele vai colocar memória em cada agente.
[05:01 - 05:06] Ele já vem com esses três agentes aqui, Code Reviewer, Test Runner e Thread Modeler.
[05:07 - 05:17] Temos comandos de deploy, hooks, que são aquelas tarefas, aquelas execuções que são feitas antes ou depois das ações do Cloud de forma automática.
[05:17 - 05:28] Isso serve para você garantir a segurança do código, lembrar dele atualizar a documentação, evitar de vazar segredos do seu projeto dentro do seu código para você fazer um commit tranquilo.
[05:29 - 05:38] Aqui temos Output Styles, para você, no caso ali, para ter um design mais legal em relação a documentos que ele for gerar.
[05:39 - 05:52] Aqui temos as regras, então como que ele faz para criar um agente, qual que é a forma que ele vai codar, que é uma forma de codar clara, com comentários, nem muito nem menos, para você poder entender o que está sendo feito.
[05:52 - 06:01] Aqui é o workflow, para quando você for fazer o commit, teste de segurança e também aqui como que ele executa esse teste.
[06:02 - 06:26] Em skills temos bastante coisa, temos a forma dele fazer o commit para o GitHub automático, como que ele vai fazer para resolver problemas, skill de front-end, como que ele faz um design que não é aquele design tosco que qualquer vibe coder faz no design profissional, como que ele faz para revisar, como que ele vai rodar um scan de segurança para saber se nada ficou fora do escopo e se está seguro a sua aplicação.
[06:26 - 06:44] Então, como que ele cria documentação de spec driving, outra aqui de design focado na usabilidade do usuário, então o design bonito aqui e aqui é focado na experiência do usuário, como que ele vai conseguir usar a sua plataforma, se está intuitiva, se está realmente usável, não só algo bonito que ninguém vai conseguir utilizar.
[06:45 - 07:11] Vertical slice, que é a forma, é uma das, uns padrões de arquitetura, para ele conseguir sempre manter o mesmo padrão, settings já estruturado, todo aqui, na verdade aqui eu vou apagar esses comentários, o de vocês não vai ter esses comentários aqui, mas, settings totalmente estruturado, bonitinho aqui com informações, docs, para onde ele vai salvar cada coisa, enfim, já está tudo zero bala aqui para você conseguir utilizar.
[07:11 - 07:38] E eu vou o Cloud MD, o nosso Cloud MD, que é fundamental, então ele já vem agnóstico, ou seja, você não importa qual ligode de programação, qual tecnologia, se você vai utilizar a Supa Base, se vai utilizar a AWS, se vai utilizar a Liversa, ou enfim, o Postgre direto, se vai utilizar o Google Cloud Platform, ele é agnóstico, ou seja, qualquer tecnologia que você for utilizar,
[07:38 - 07:44] ele vai conseguir encaixar aqui, em todo o projeto de forma natural.
[07:45 - 07:55] O git nor, que é muito importante, já com uma penca de arquivo aqui, para você não cometer o erro de comitar algum arquivo que seja sensível, então ele já vem todo bonitinho para você.
[07:56 - 08:07] Beleza? Zero bala, isso aqui vale muito a pena, isso aqui é um adianto gigantesco, e eu praticamente estou nem de graça para vocês, só um valor imbólico, porque isso aqui já é um adianto gigante.
[08:07 - 08:11] E fechou, beleza, apresento aqui para vocês esse projeto.
[08:12 - 08:18] E aí agora, para a gente começar a desenvolver de fato, nós vamos abrir aqui o nosso terminal?
[08:18 - 08:23] Não dessa vez, porque tem uma grande questão que pouca gente está entendendo como é que funciona.
[08:23 - 08:31] O MCP da meta, embora ele esteja de fato ali, já está disponível, ele tem algumas particularidades.
[08:31 - 08:40] Primeiro, ele não é oficial no sentido de ele não ter uma integração realmente nativa lá com o Cloud, você precisa criar um MCP personalizado, que a gente vai fazer isso aqui.
[08:40 - 08:48] E ele depende, ele tem uma regra lá de... ele tem uma regra de cores, que ele só aceita o IP do próprio Cloud.
[08:48 - 09:02] Então, se eu for tentar conectar aqui pelo meu terminal, ele vai com... ele vai como se fosse com a assinatura do meu computador, da minha máquina, da minha internet, do meu servidor ali que eu estou desenvolvendo.
[09:02 - 09:06] E ele vai bloquear, vai falar, opa, você não tem permissão de fazer isso aqui.
[09:06 - 09:08] Então, para resolver isso, a gente tem que usar o próprio Cloud.
[09:09 - 09:14] O terminal do Cloud dentro lá do Cloud Desktop ou então pelo Cloud Chat, seja aí no navegador.
[09:15 - 09:22] Então, vou fazer o seguinte, eu vou fechar esse projeto e vou abrir o Cloud no meu computador.
[09:23 - 09:28] Aqui eu já estava na parte de MCP, só voltar para mostrar que eu tinha testado e desconectei para a gente ver.
[09:29 - 09:32] Então, aqui temos o Cloud Desktop.
[09:35 - 09:36] Show, então está aqui.
[09:37 - 09:43] E o que nós vamos fazer aqui, na verdade, mostrar para você como faz esse download, vai fazer Cloud Download.
[09:44 - 09:46] Você vai clicar aqui, Download for Windows, ele já vai baixar.
[09:47 - 09:50] Caso contrário, baixa para Mac, enfim, tem todas as...
[09:50 - 09:58] Aqui, Antropic, tem todas as opções que você consegue baixar o Cloud Desktop.
[09:58 - 09:59] Zero bala.
[10:00 - 10:05] Então, feito o download, você vai acessar aqui, vai fazer o seu login no Cloud.
[10:05 - 10:10] E depois disso, você pode clicar tanto em chat como em code, tanto faz, onde você estiver.
[10:10 - 10:11] Você vai clicar aqui em Customize.
[10:12 - 10:18] Depois, você vai clicar em Connectors e aqui você vai adicionar um conector personalizado.
[10:18 - 10:25] Aqui, você vai colocar meta, Ads, MCP, nome descritivo.
[10:25 - 10:30] Aqui na URL, você vai colocar exatamente essa URL aqui, que eu já deixei separada.
[10:31 - 10:34] Não precisa colocar nada avançado, está tudo certinho.
[10:34 - 10:38] E vai, só conferir se não tem um espaço antes nem depois, que senão isso vai crachar.
[10:39 - 10:40] E vou adicionar.
[10:41 - 10:43] Feito isso, você vai clicar em Vincular.
[10:43 - 10:45] Ele vai abrir direto o navegador.
[10:46 - 10:49] Aqui eu já tinha feito a conexão, vou editar só para mostrar.
[10:49 - 10:53] Você vai escolher todas as contas que você quer conectar ao MCP.
[10:54 - 10:56] Então, usei essas três, vou clicar em Continuar.
[10:57 - 11:05] Aqui, tenha certeza que está aparecendo que ele pode ter acesso ao catálogo de contas de anúncio, estatísticas, tudo mais.
[11:06 - 11:07] E você vai clicar aqui em Salvar.
[11:08 - 11:09] Depois disso, entendi.
[11:09 - 11:12] E ele vai te direcionar de volta lá para o desktop.
[11:15 - 11:17] Está aqui a nossa integração.
[11:18 - 11:23] Para você não ficar aprovando toda hora, você pode clicar aqui nessa seta de vocês.
[11:23 - 11:24] Provavelmente vai estar assim.
[11:24 - 11:28] Você vai clicar em Sempre Permitir, porque aí fica mais rápido.
[11:28 - 11:30] E aqui estão todas as coisas que o Cloud pode fazer.
[11:31 - 11:32] Bora testar?
[11:32 - 11:33] Vamos fazer o seguinte.
[11:33 - 11:38] Isso aqui é o que todos os gurus aí que descobriu o IA ontem te mostram.
[11:39 - 11:40] Mais ou menos.
[11:40 - 11:44] Enfim, aqui eu vou acessar o Cloud normal.
[11:44 - 11:50] Vou falar, Claudião, testa o MCP da meta.
[11:52 - 12:00] Quais BMs, Business Manager, temos acesso?
[12:02 - 12:04] Então, ele vai fazer isso.
[12:04 - 12:05] Ainda não é o nosso projeto, tá?
[12:05 - 12:08] Porque, como eu disse, a gente vai criar uma agência automática.
[12:12 - 12:14] Está o MCP funcionando.
[12:17 - 12:18] Está respondendo direitinho.
[12:18 - 12:19] Aqui está o Paranama.
[12:19 - 12:24] Temos 55 contas de anúncios distribuídas, 30 BMs distintas.
[12:24 - 12:25] Ele está puxando aqui.
[12:26 - 12:26] Show!
[12:26 - 12:27] Legal, está funcionando.
[12:28 - 12:29] E aí, o que a gente vai fazer agora, galera?
[12:29 - 12:34] Vou fazer, na verdade, um teste inicial, porque para criar uma campanha, ele vai pedir uma série de informações.
[12:35 - 12:38] Desde imagens, se vai ser tráfego, qual que vai ser.
[12:38 - 12:44] Enfim, uma série de informações que ele vai pedir de você.
[12:44 - 12:46] Imagens, como é que vai fazer.
[12:46 - 12:48] Então, a gente vai fazer o seguinte.
[12:48 - 12:51] Eu vou mostrar aqui como é que faz esse teste inicial.
[12:51 - 12:52] Vou falar para ele mesmo.
[12:52 - 12:53] Vou fazer um prompt.
[12:53 - 13:00] Cláudio, vamos utilizar a conta do Potência Brasil.
[13:04 - 13:18] Monte um prompt default, que é o padrão, para testarmos a criação de campanha de tráfego.
[13:18 - 13:29] Use valores e configurações básicas para teste.
[13:31 - 13:36] Crie a campanha em pause.
[13:38 - 13:38] Use.
[13:40 - 13:44] Vou anexar aqui um arquivo.
[13:44 - 13:49] Use a imagem que anexei.
[13:49 - 13:57] E use o destino como...
[13:57 - 14:00] Deixa eu ver aqui.
[14:00 - 14:03] HTTPS...
[14:03 - 14:07] Dois pontos, barra, barra.
[14:07 - 14:10] Aqui eu vou colocar a própria land.
[14:10 - 14:11] Vou colocar meu site.
[14:11 - 14:13] B2TEC, mais rápido, ponto.io.
[14:15 - 14:16] Ok.
[14:17 - 14:30] Qualquer informação que eu não dei, decida você, por default.
[14:33 - 14:38] É para testar a criação de campanhas.
[14:40 - 14:41] Deixa eu ver aqui.
[14:42 - 14:43] Orçamento.
[14:43 - 14:44] Vou colocar a vintão.
[14:47 - 14:50] Aqui vou colocar a imagem.
[14:51 - 14:52] Utilizar essa aqui.
[14:54 - 14:55] E beleza.
[14:55 - 14:55] Caso...
[14:57 - 14:57] E beleza.
[14:58 - 15:00] Vou falar para ele gerar o prompt.
[15:02 - 15:03] E ele já criou aqui a campanha.
[15:05 - 15:12] Ele teve algum problema com relação ao URL, por causa que ele disse que não tem...
[15:12 - 15:14] O MCP não permite o apelote de imagem.
[15:14 - 15:16] Provavelmente só o URL público.
[15:16 - 15:19] Isso é fácil de resolver na nossa agência automática.
[15:20 - 15:22] E vamos ver o que ele conseguiu criar aqui até agora.
[15:22 - 15:24] Eu vou acessar a minha conta.
[15:24 - 15:25] Então, beleza.
[15:25 - 15:25] Criou.
[15:26 - 15:26] Certo?
[15:27 - 15:27] Bonitinho.
[15:27 - 15:28] Aqui.
[15:28 - 15:29] Zero bala.
[15:29 - 15:31] Mas isso é o básico.
[15:31 - 15:34] Isso é o que todo mundo aí está desesperado fazendo.
[15:35 - 15:36] O que vamos fazer agora...
[15:36 - 15:39] Ele disse ali da imagem que ele não conseguiu gerar, mas era previsto.
[15:40 - 15:42] Então, o que eu vou fazer é o seguinte.
[15:42 - 15:46] Eu vou copiar apenas essa conversa.
[15:49 - 15:51] Para servir de background do nosso projeto.
[15:52 - 15:55] Aqui, eu vou abrir agora a versão code.
[15:56 - 15:58] Vou criar uma nova sessão.
[15:58 - 15:59] O que é isso aqui?
[15:59 - 16:02] Requer entrada, MCP, blá, blá, blá.
[16:02 - 16:08] Então, aqui eu vou abrir um novo projeto, que vai ser...
[16:08 - 16:10] Não sei se eu estou gritando aqui para vocês.
[16:11 - 16:13] Mas eu vou abrir um novo projeto.
[16:14 - 16:14] O arquivo C.
[16:15 - 16:16] MetaAdsAgents.
[16:17 - 16:17] Está zero bala.
[16:17 - 16:20] Aquele que a gente baixou do...
[16:20 - 16:22] Do Bootstrap, né?
[16:22 - 16:23] Do Cloud Bootstrap.
[16:24 - 16:25] E aqui eu vou falar...
[16:26 - 16:27] Claudião.
[16:28 - 16:29] Projeto.
[16:31 - 16:32] Está virgem.
[16:34 - 16:38] Só o Cloud Code Bootstrap.
[16:39 - 16:40] Como você está?
[16:43 - 16:45] Aqui, confiar no Workspace.
[16:46 - 16:48] Então, suave chefia, só de boa.
[16:48 - 16:50] Vi aqui que o seu projeto é realmente um esqueleto.
[16:50 - 16:51] Barará, barará, barará.
[16:52 - 16:56] Então, aí ele está falando para a linguagem, para definir a stack e tal, não sei o quê.
[16:57 - 17:00] Agora eu vou falar para a gente começar a construir nossa agência.
[17:00 - 17:16] Claudio, vamos criar uma agência de agentes gestores de tráfego usando o MCP da meta.
[17:17 - 17:17] Ads.
[17:19 - 17:24] Já testei e o MCP está funcionando.
[17:25 - 17:25] Vamos...
[17:28 - 17:31] Vou definir a stack aqui.
[17:31 - 17:31] Stack.
[17:33 - 17:41] Front, end e back end será TypeScript.
[17:47 - 17:48] Colocar aqui.
[17:49 - 17:51] Back end Python.
[17:52 - 17:58] Apenas se for necessário para integração.
[18:01 - 18:04] Mas acho que não é necessário.
[18:04 - 18:05] Não é preciso.
[18:05 - 18:06] Só para não ficar redundante.
[18:07 - 18:08] Para não ficar, na verdade, enfim.
[18:09 - 18:12] Então, definimos aqui front end e back end.
[18:13 - 18:21] Em PROD, usaremos SUPABASE e VERSEL.
[18:25 - 18:42] VERSEL usaremos como server e como cron de ações agendadas.
[18:42 - 18:44] Tem a função lá.
[18:49 - 18:58] Usaremos também upstash para cache.
[19:03 - 19:04] Tudo free tire.
[19:05 - 19:06] Significa que é de graça.
[19:07 - 19:10] Para a gente não ter custo quando não precisa.
[19:11 - 19:11] Ok.
[19:11 - 19:17] Porém, nosso foco agora é testar...
[19:18 - 19:19] Aliás, testar não.
[19:21 - 19:21] É criar...
[19:21 - 19:36] Processo de criação, monitoramento e edição de campanhas no meta-ads.
[19:39 - 19:52] Será nossa agência de tráfego 100% automática.
[19:52 - 19:53] Certo?
[19:53 - 19:56] Será nossa agência 100% automática.
[19:56 - 20:04] Eu vou colocar aqui conversa que tive em outra sessão.
[20:05 - 20:07] Apenas de referência.
[20:08 - 20:27] Pelo que entendi, a API, ou melhor, o MCP, não aceita imagem ou vídeo, né?
[20:27 - 20:37] Ou vídeo sem ser link.
[20:37 - 20:47] Aqui a gente pode colocar R2 Cloudflare ou SUPABASE, né?
[20:47 - 20:49] Então, a gente tem que subir o objeto.
[20:49 - 20:53] Se você não está acostumado, qualquer coisa que seja...
[20:53 - 20:57] Pode ser até script, mas principalmente vídeo ou imagem, a gente chama de objeto.
[20:59 - 21:01] Pode ser em ser link.
[21:04 - 21:07] Ou SUPABASE para objetos.
[21:10 - 21:10] Certo?
[21:11 - 21:35] Monte o SpecDriven DVLOPMENT em formato de Step by Step, que é passo a passo.
[21:40 - 21:46] Já temos integração com o MCP da meta.
[21:46 - 22:09] Agora, precisamos definir e criar os scripts de criação de campanhas.
[22:10 - 22:18] Chrome de monitoramento de performance.
[22:23 - 22:32] Server para executar webhooks.
[22:32 - 22:38] se possível, porque tem que ver se o MCP...
[22:38 - 22:41] O API sim, tem, eu sei que tem, mas o MCP eu não sei.
[22:44 - 22:46] E etc.
[22:47 - 22:51] Deixo com você, meu velho.
[22:54 - 22:55] Então, beleza.
[22:55 - 22:56] Temos aqui o nosso Prompt inicial.
[22:56 - 23:05] Cria os specs para a gente iniciar.
[23:07 - 23:13] Eu estou acostumado aqui a utilizar os comandos de CLI, né?
[23:13 - 23:16] UltraFim, que eu não sei exatamente se aqui ele vai aceitar, né?
[23:16 - 23:22] Que eu prefiro utilizar lá no ID, que é o VS Code.
[23:23 - 23:25] Deixa eu ver aqui se ele...
[23:25 - 23:25] Ah, tá.
[23:25 - 23:26] Modo de planejamento.
[23:26 - 23:32] Você seta aqui meio que manual e extra-alto esforço máximo, que é o UltraFim.
[23:32 - 23:33] Beleza?
[23:33 - 23:35] Então, o UltraFim aqui não precisa.
[23:35 - 23:38] Lá no VS Code você digita o UltraFim que ele funciona.
[23:38 - 23:40] Barra plan também para ativar.
[23:41 - 23:41] Então, vamos lá.
[23:41 - 23:46] Já coloquei aqui e vamos ver a mágica do Cloud acontecer agora.
[23:47 - 23:50] Então, galera, vou atualizar vocês aqui.
[23:50 - 23:54] Eu dei uma cortada no vídeo para que a gente possa também ganhar tempo, né?
[23:54 - 23:55] E eu vou...
[23:55 - 23:56] Mas eu vou falar aqui o que aconteceu.
[23:57 - 23:58] Cloud gerou o spec.
[23:58 - 24:00] Falei para ele dar uns ajustes e tal, não sei o quê.
[24:00 - 24:06] Mudei ali a forma, a estratégia para que o projeto inteiro funcione corretamente.
[24:07 - 24:11] E eu já fiz alguns passos, né?
[24:11 - 24:14] Que eu vou mostrar aqui a etapa final de...
[24:14 - 24:16] Na verdade, eu acho que eu já até conectei.
[24:16 - 24:23] Mas, enfim, eu vou mostrar aqui que para a gente seguir com esse projeto, a gente vai precisar de três coisas, na verdade.
[24:23 - 24:24] O GitHub, né?
[24:24 - 24:25] Que depois a gente vai criar o repositório.
[24:26 - 24:30] Vamos precisar da Vercel, uma conta na Vercel.
[24:30 - 24:34] A Vercel é um servidor e ele tem um free tire, né?
[24:34 - 24:36] Que é um modo gratuito bem amplo.
[24:36 - 24:38] Você pode ter lá e usar sem problema.
[24:38 - 24:42] E também o Supabase, que é um banco de dados, tá?
[24:42 - 24:43] Por que a gente precisa deles?
[24:43 - 24:48] Porque a gente quer que a nossa funcionalidade seja 100% online.
[24:49 - 24:55] Que os crons, quando eles forem acontecer, que eles ativem o agente sem depender da gente, né?
[24:55 - 24:57] Então, nós vamos utilizar isso.
[24:57 - 25:02] E para que a gente consiga, então, você precisa ter uma conta inicialmente lá no Supabase.
[25:03 - 25:10] Aqui, basicamente, você vai só conectar o e-mail do seu gmail e você vai clicar em criar projeto.
[25:11 - 25:13] Você vai colocar a sua organização.
[25:13 - 25:16] Aqui eu já criei dois, que é o limite do base, do free, né?
[25:16 - 25:17] Do grátis.
[25:17 - 25:19] Mas você vai criar o seu projeto.
[25:19 - 25:22] A configuração default não tem segredo.
[25:22 - 25:24] Depois disso, você vai clicar nele aqui.
[25:25 - 25:26] Ele vai aparecer aqui.
[25:26 - 25:30] Quando você criar a primeira vez, vai ficar uns 5 minutos, máximo 10 minutos.
[25:31 - 25:32] Ele vai ir instalando e configurando tudo.
[25:33 - 25:38] Depois disso, para que você vai precisar de algumas informações, você vai clicar aqui em Connect.
[25:38 - 25:42] E você vai copiar essas credenciais aqui.
[25:42 - 25:45] E vai colar lá no seu Envy.
[25:45 - 25:48] Depois, seu Envy, deixa eu mostrar, né?
[25:48 - 25:49] Enfim.
[25:49 - 25:55] Você vai abrir aqui, você vai abrir aqui o seu arquivo Envy.
[25:55 - 26:01] E vai colar, você vai simplesmente copiar e colar.
[26:01 - 26:02] Você pode colar aqui embaixo, tá?
[26:03 - 26:05] Porque ele usa um formato diferente.
[26:06 - 26:12] Mas, depois disso, então você vai copiar, vai vir aqui, colar.
[26:12 - 26:15] Eu, obviamente, eu cortei aqui a credencial, né?
[26:15 - 26:16] Para não aparecer.
[26:16 - 26:21] E, depois disso, você vai...
[26:21 - 26:24] Nós precisamos ainda pegar a Supabase URL.
[26:25 - 26:30] Que, para você encontrar essa URL, que é essa aqui.
[26:30 - 26:34] Então, você vai aqui, Project URL.
[26:37 - 26:43] Vai voltar lá no seu Envy e vai colar aqui, beleza?
[26:44 - 26:51] Depois, vamos precisar do Supabase Anon Key e Supabase Service Role.
[26:51 - 27:00] Para a gente encontrar essas informações, nós vamos, aqui em API Keys, você vai trocar para esse Legacy.
[27:01 - 27:08] Vai copiar a sua chave do Anon Public e vai colar aqui.
[27:09 - 27:14] Depois, vai copiar essa chave aqui, que é secreta.
[27:14 - 27:19] E vai colar aqui, aliás, aqui, certo?
[27:19 - 27:21] Feito isso, fechou.
[27:21 - 27:27] Depois, você vai iniciar uma nova sessão do Cloud Code e vai vir aqui.
[27:28 - 27:37] Clicar em Connect, MCP e vai copiar essa URL aqui, tá?
[27:38 - 27:44] Você vai voltar lá no Cloud e vai simplesmente colar na conversa.
[27:44 - 27:45] Eu já fiz isso, tá?
[27:45 - 27:47] Então, ele já vai falar que já fez.
[27:48 - 27:51] Mas você vai fazer isso aqui e pronto.
[27:51 - 27:53] Ele vai funcionar.
[27:53 - 27:54] Então, ele falou, então, tá aqui.
[27:54 - 27:56] Ele falou que já tinha conectado.
[27:56 - 27:56] Fechou.
[27:57 - 28:03] Depois de fazer essa configuração, vou fechar aqui e ver se a gente não vai fazer agora.
[28:04 - 28:09] Eu vou, porque a gente precisa, enfim, ter praticamente tudo pronto lá para fazer o Deploy.
[28:10 - 28:11] Deploy é você enviar para a produção.
[28:12 - 28:15] Produção é para você deixar ele funcionando realmente, né?
[28:15 - 28:18] Para ter acesso de clientes, etc.
[28:19 - 28:23] E vamos voltar lá para o Cláudio.
[28:24 - 28:32] E aqui eu vou abrir uma nova sessão justamente porque, legal, ele referenciou ele mesmo como
[28:32 - 28:34] Claudião, é bom demais.
[28:34 - 28:40] Mas, enfim, eu vou copiar a última conversa que eu tive com ele, porque ele criou um plano
[28:40 - 28:42] para o próximo Cloud executar.
[28:42 - 28:51] Porque quando você faz a conexão com o MCP do Supabase, a janela que você está conversando
[28:51 - 28:55] com o Cláudio, ela precisa ser reaberta, porque é assim que funciona.
[28:55 - 28:58] Então, naquela conversa não vai pegar ainda.
[28:58 - 29:01] Então, eu vou clicar aqui em nova sessão, certo?
[29:02 - 29:14] E vou colar, vou falar o seguinte, Claudião, estamos desenvolvendo nossa agência de agentes
[29:14 - 29:20] de tráfego pago.
[29:20 - 29:41] analise as memórias e aqui abaixo está um trecho da nossa última conversa.
[29:41 - 30:09] Então, tive que iniciar uma nova sessão para você pegar o MCP do Supabase.
[30:09 - 30:20] Faça os comandos via conexão do MCP do Supabase
[30:20 - 30:30] ou, se não conseguir, use comandos bash.
[30:31 - 30:39] que são comandos que ele vai conseguir utilizar fora do MCP, tá?
[30:39 - 30:41] Usando o endpoint lá que a gente passou e a autenticação.
[30:43 - 30:46] Aqui, vou deixar como máximo.
[30:47 - 30:51] Aprovação automática, não precisa do plan mode, porque ele já fez, ele só vai seguir o plano.
[30:51 - 30:52] E vou dar enter.
[30:52 - 31:01] Só uma coisa aqui, eu estou usando, fazendo enquanto o Claudião está lá trabalhando, eu estou analisando outro projeto meu.
[31:01 - 31:09] E como ele é o plano gratuito do Supabase, se você fica um tempo sem utilizar ele, ele meio que dorme, tá?
[31:09 - 31:11] Então, eu estava reativando aqui, só de curiosidade.
[31:12 - 31:15] Ah, ele está pedindo para autorizar o Supabase que...
[31:15 - 31:16] Ah, nessa sim, enfim.
[31:16 - 31:18] Ele está pedindo para autorizar, eu já tinha autorizado, mas sem problema.
[31:18 - 31:20] Vou refazer aqui o que ele está pedindo.
[31:21 - 31:24] Eu estou conectado na minha outra conta, que eu acabei de trocar.
[31:24 - 31:27] Então, para isso, eu vou ter que refazer o login.
[31:29 - 31:33] Enquanto ele está reavaliando aqui, vou relogar.
[31:34 - 31:40] Agora sim, voltar lá no Claudião, autorizei, a autenticação foi um sucesso.
[31:41 - 31:42] Então, agora ele está conseguindo, tá?
[31:43 - 31:46] Ele já estava autenticado, eu acho que ele comeu bola, mas sem problema.
[31:46 - 31:47] Agora está fluindo.
[31:47 - 31:49] Enquanto isso, eu vou adiantar uma coisa aqui.
[31:51 - 31:54] Vou fechar o arquivo de Ames.
[31:54 - 32:10] E vou criar uma nova pasta chamada images, ou melhor, test-images.
[32:10 - 32:18] Para a gente testar, vou copiar essas três aqui.
[32:22 - 32:28] E show, ele está criando as tabelas, criou todas as tabelas lá no Superbase.
[32:29 - 32:31] Está fazendo o smoke test.
[32:31 - 32:36] Smoke test é basicamente como se fosse para saber se está funcionando.
[32:36 - 32:39] É um termo de dev.
[32:41 - 32:48] Ele faz um teste inicial sem consequência real, digamos assim.
[32:50 - 32:54] Ele faz, ele ativa para saber se sai fumaça.
[32:54 - 32:57] Para saber se vai pegar fogo quando a gente quiser.
[32:58 - 33:01] Aproveitando, enquanto isso, eu vou criar o repositório.
[33:01 - 33:04] Então, vamos lá no GitHub.
[33:06 - 33:08] Vou criar um novo aqui.
[33:08 - 33:13] Vou chamar de meta-ads-agents.
[33:16 - 33:19] Melhor, theme, agents.
[33:21 - 33:22] Vai ser privado.
[33:25 - 33:26] Não vou colocar a descrição agora.
[33:26 - 33:28] E create repository.
[33:30 - 33:31] Maravilha.
[33:32 - 33:34] Vamos voltar aqui.
[33:39 - 33:42] Vou, deixa eu ver se...
[33:42 - 33:45] Acho que tem já um MCP nativo.
[33:47 - 33:49] Boa, ele está pedindo um negócio que eu tinha esquecido.
[33:49 - 33:51] Então, ele quer...
[33:51 - 33:56] Quiser aqui adiante, mande o PNG do logo, mais conteúdo do Envy Local.
[33:58 - 33:59] Está maluco?
[34:00 - 34:06] O cara é que nunca colhe o conteúdo do Envy dentro do seu projeto, tá?
[34:06 - 34:07] Na conversa.
[34:07 - 34:09] Peça para ele acessar o Envy.
[34:10 - 34:13] Obviamente, verifique se você não tem...
[34:13 - 34:14] Se você...
[34:14 - 34:16] Claro, caso você queira isso, né?
[34:16 - 34:18] O padrão é você não permitir que ele acesse.
[34:18 - 34:29] Mas, caso você queira, você vai aqui no Cláudio, em ponto Cláudio, em Settings, coloco Ctrl F, Envy.
[34:30 - 34:33] E aqui, ó, eu estou bloqueado dele acessar o Envy.
[34:34 - 34:36] Eu vou tirar esse bloqueio.
[34:38 - 34:39] Vamos ver o que mais tem aqui.
[34:43 - 34:44] Permissions, beleza.
[34:45 - 34:46] Vou salvar.
[34:47 - 34:49] E agora ele pode acessar o Envy, tá?
[34:49 - 34:53] Por isso que, provavelmente, ele pediu para colar, porque ele deve ter tentado ler e não conseguiu.
[34:54 - 34:57] Eu vou fazer um outro esquema aqui.
[34:59 - 35:01] Eu tinha criado o Test Images.
[35:02 - 35:04] Eu vou...
[35:04 - 35:08] Deixa eu verificar se ele criou alguma pasta disso.
[35:09 - 35:10] Config...
[35:10 - 35:11] Parararã...
[35:11 - 35:14] Eu vou...
[35:14 - 35:17] Vou criar aqui...
[35:17 - 35:20] Em Test Images, eu vou...
[35:20 - 35:23] Eu vou criar uma pasta chamada...
[35:24 - 35:25] Ads Images.
[35:27 - 35:30] E vou criar uma outra chamada...
[35:30 - 35:31] Logo.
[35:34 - 35:36] E vou criar mais uma...
[35:39 - 35:41] Chamada...
[35:41 - 35:42] Ou Sá.
[35:43 - 35:44] Aqui...
[35:44 - 35:46] Chamada de...
[35:46 - 35:49] User Profile.
[35:52 - 35:53] Beleza?
[35:53 - 35:55] Vou colocar...
[35:55 - 35:58] Aqui no logo.
[36:02 - 36:04] Minuir isso aqui para eu passar cego.
[36:09 - 36:11] Está muito grande esse logo aqui.
[36:15 - 36:17] O logo eu vou colocar como...
[36:18 - 36:19] Para não quero usar nesse caso.
[36:20 - 36:21] Então, não vou precisar.
[36:24 - 36:25] Aqui em Test Images.
[36:25 - 36:28] Na verdade, nem vamos utilizar.
[36:28 - 36:29] Vamos fazer o fluxo do...
[36:30 - 36:33] O fluxo padrão, utilizando já o agente que vai criar as imagens.
[36:33 - 36:36] Então, não vou usar isso aqui.
[36:36 - 36:38] Ads Images, logo...
[36:38 - 36:39] User Profile.
[36:39 - 36:41] Só o User Profile que eu vou colocar.
[36:41 - 36:43] Então, vou pegar essa imagem.
[36:43 - 36:44] Vou salvar no banco.
[36:45 - 36:45] No meu...
[36:45 - 36:46] No download...
[36:46 - 36:47] Sacola.
[36:48 - 36:49] Colocar aqui...
[36:49 - 36:51] Vamos abrir ele aqui novamente.
[36:53 - 36:53] Beleza?
[36:53 - 36:55] Vou pegar você e jogar para cá.
[36:55 - 36:56] Show!
[36:57 - 36:59] Agora, vou fechar isso.
[37:01 - 37:01] Hum...
[37:01 - 37:01] Tá.
[37:02 - 37:03] Vou fazer um esquema aqui.
[37:03 - 37:03] Barra Exit.
[37:06 - 37:07] Ou melhor...
[37:07 - 37:10] Vou iniciar uma nova sessão.
[37:12 - 37:14] Aqui eu vou usar o comando barra resume.
[37:14 - 37:16] Que não tem aqui.
[37:16 - 37:17] No outro lá tem.
[37:23 - 37:24] De contar, viu?
[37:24 - 37:27] Talvez até saiba, mas eu não estou acostumado a usar esse terminal aqui.
[37:28 - 37:28] Eu uso...
[37:28 - 37:30] Aliás, esse dash board.
[37:31 - 37:33] Eu uso geralmente direto pelo terminal.
[37:33 - 37:37] Que aqui você tem um negócio chamado barra resume.
[37:38 - 37:39] E quando você faz isso...
[37:40 - 37:45] Aqui não vai aparecer porque não tem conversa nova, né?
[37:45 - 37:46] Nesse projeto.
[37:46 - 37:49] Eu estou fazendo tudo pelo desktop.
[37:50 - 37:55] Mas, agora, se eu meter um WSL e Cloud...
[37:58 - 38:01] Yes, use geral, MCP servers.
[38:01 - 38:01] Tá.
[38:01 - 38:03] E aqui eu fizer um barra resume.
[38:04 - 38:06] Aí aparecem as conversas.
[38:06 - 38:07] E tem essa aqui que eu tinha feito antes.
[38:08 - 38:09] Voltando, eu volto na conversa.
[38:10 - 38:11] Só que aqui eu acho que não sei fazer a um...
[38:11 - 38:14] Pelo menos agora eu não conheço como fazer isso.
[38:16 - 38:16] Inicialmente.
[38:19 - 38:22] Vou pegar, então, isso aqui.
[38:26 - 38:27] Nova.
[38:27 - 38:30] Cloud.
[38:30 - 38:30] Cloud.
[38:31 - 38:34] Nossa última sessão foi.
[38:38 - 38:44] Agora, eu liberei para você acesso ao .env.
[38:49 - 38:51] Dito isso...
[38:51 - 38:53] Manda bala.
[38:55 - 38:57] E vou falar aqui...
[38:57 - 38:58] Eu criei...
[38:58 - 39:02] Deixa eu ver...
[39:02 - 39:05] Eu criei um dir...
[39:05 - 39:06] Com...
[39:06 - 39:06] Com...
[39:06 - 39:11] Foto de perfil do usuário.
[39:12 - 39:13] Use...
[39:13 - 39:17] Envie junto...
[39:17 - 39:18] Do prompt...
[39:18 - 39:20] Da IA...
[39:20 - 39:22] Melhor chamar de agente do...
[39:22 - 39:22] Agent...
[39:22 - 39:27] Gerador de imagens.
[39:31 - 39:33] Não vamos usar logo...
[39:33 - 39:36] Nessa geração.
[39:38 - 39:39] Site...
[39:39 - 39:40] Destino...
[39:40 - 39:41] Destino...
[39:41 - 39:43] Será...
[39:43 - 39:44] Será...
[39:44 - 39:45] Aqui...
[39:45 - 39:47] Vamos de max...
[39:47 - 39:49] Jogar por...
[39:50 - 39:50] Alto.
[39:51 - 39:53] Não precisa tanto, ele só vai seguir...
[39:53 - 39:54] E pronto.
[39:54 - 39:56] Vamos ver se ele vai conseguir performar.
[40:00 - 40:00] Dito isso...
[40:00 - 40:02] Eu vou ver uma coisa na versão aqui.
[40:03 - 40:03] Ah...
[40:03 - 40:04] A gente estava falando do...
[40:04 - 40:08] Do GitHub, né?
[40:08 - 40:09] Eu vou...
[40:09 - 40:11] Vincular...
[40:11 - 40:13] O projeto aqui no git.
[40:17 - 40:19] Vou aproveitar uma nova sessão...
[40:19 - 40:22] E vou perguntar se ele consegue fazer via MCP.
[40:22 - 40:23] Não...
[40:23 - 40:24] Deixa eu ver se está bom.
[40:24 - 40:25] É melhor fazer isso antes.
[40:26 - 40:26] Ah...
[40:26 - 40:28] Aproveitando essa deixa...
[40:29 - 40:31] Vou mostrar aqui para vocês.
[40:32 - 40:33] Aliás...
[40:33 - 40:36] Talvez eu grave uma aula inicial sobre...
[40:36 - 40:39] Configurações aqui, para a gente conseguir deixar ele pensando aqui.
[40:40 - 40:43] Enquanto isso, eu vou clicar aqui em configurações.
[40:44 - 40:45] Aliás...
[40:45 - 40:46] Extensões...
[40:46 - 40:48] Deixa eu ver se aqui eu consigo acessar.
[40:48 - 40:50] Melhor eu voltar aqui para o "Customize".
[40:51 - 40:52] Conectores...
[40:52 - 40:54] Deixa eu ver se eu acho aqui do GitHub.
[40:54 - 40:55] Eu vou vincular.
[40:55 - 40:58] Que aí, a partir disso, eu consigo fazer...
[40:58 - 41:01] Mandar ele fazer os comandos sem precisar.
[41:03 - 41:03] Então, aqui...
[41:03 - 41:04] Estou autorizando.
[41:04 - 41:09] Eu ia fazendo a unha lá.
[41:09 - 41:11] Mas, já que a gente já está aqui...
[41:11 - 41:12] OpenDesk Top App.
[41:12 - 41:13] Ele vinculou.
[41:13 - 41:17] E beleza...
[41:17 - 41:19] Integração no GitHub está feita.
[41:20 - 41:24] Deixa eu voltar agora na nossa sessão.
[41:24 - 41:27] Shell EnvyVar vazias.
[41:27 - 41:29] Vou exportar em LINE.
[41:29 - 41:31] Tarararã...
[41:31 - 41:33] Preparar Ambiente.
[41:33 - 41:36] Provavelmente ele estava puxando o Envy.local.
[41:37 - 41:39] Que provavelmente no front-end, tá?
[41:39 - 41:41] O front-end que a gente está criando.
[41:42 - 41:48] Então, enquanto isso, eu vou falar para uma nova sessão.
[41:48 - 41:51] Deixa eu ver se aqui tem o W, B...
[41:51 - 41:53] Pô, tem.
[41:53 - 41:54] Legal.
[41:54 - 41:59] Então, com esse comando aqui, se for igual lá no terminal, eu posso falar para ele fazer
[41:59 - 42:00] alguma coisa em paralelo.
[42:00 - 42:02] Então, vou falar...
[42:02 - 42:02] Cláudio.
[42:05 - 42:16] E eu acabei de vincular o ItHubConnector.
[42:18 - 42:22] Pode fazer os commits.
[42:23 - 42:24] Meu chapa.
[42:27 - 42:29] Deixa eu pegar aqui, que eu vou...
[42:29 - 42:31] Só preciso pegar...
[42:31 - 42:34] Mostrar para ele que o repositório é esse.
[42:35 - 42:36] E, ah, se pegar tudo isso aqui já...
[42:38 - 42:39] Que aí o Claudião...
[42:42 - 42:43] Já manda a bala.
[42:44 - 42:45] Então, ó, tá vendo?
[42:45 - 42:47] Ele abriu como se fosse um chat em paralelo.
[42:50 - 42:51] Ele vai verificar, tá?
[42:52 - 43:00] Isso é porque lá naquele Cloud Bootstrap que eu criei, ele sempre dá que antes de fazer
[43:00 - 43:07] qualquer commit, qualquer enviar para deploy, etc., ele faz uma verificação no Envy, no
[43:07 - 43:13] Git Ignore e se tem algo que precisa ser editado por segurança antes de fazer o deploy.
[43:15 - 43:16] Ele tá falando...
[43:16 - 43:17] Enquanto a gente...
[43:18 - 43:20] Consigo minimizar isso aqui...
[43:21 - 43:22] Tá, deixa ele rodar.
[43:22 - 43:24] Mas só ele tá fazendo scrapping agora.
[43:25 - 43:26] Então, como é que funciona o nosso projeto aqui?
[43:28 - 43:29] Ele...
[43:29 - 43:31] Você dá um comando, né?
[43:32 - 43:36] A gente vai deixar isso automatizado depois, mas você dá um comando para ele criar uma campanha,
[43:37 - 43:43] ele pega o link, você só passa o link para ele, do seu produto, do seu site, enfim, da LinkPage.
[43:43 - 43:49] Ele pega isso, usa uma ferramenta de scrapping, que ele raspa o site, todo o conteúdo dele,
[43:49 - 43:56] pega isso, manda para um agente criador de imagem que usa a API da OpenAIMA G1,
[43:56 - 43:58] que é sensacional para criar imagem de anúncio,
[43:59 - 44:07] e ele retorna a imagem, passa para o próximo agente que vai pegar esse scrapping,
[44:07 - 44:09] vai criar uma copy de anúncio, vai salvar,
[44:10 - 44:17] depois passa para o próximo agente que vai pegar tudo isso, a copy, as imagens, a URL,
[44:17 - 44:22] e vai criar a campanha e ativar lá no Facebook Ads.
[44:22 - 44:26] Eu só não sei qual exatamente conta que ele vai utilizar.
[44:26 - 44:28] Não lembro se eu setei alguma por default.
[44:28 - 44:33] talvez eu tenha feito, mas é só para você entender o fluxo, tá?
[44:34 - 44:36] Então, aqui, vou colocar...
[44:36 - 44:39] Galera, eu vou gravar muita aula, porque é muito da hora isso aqui, velho.
[44:39 - 44:43] Mas, enfim, depois eu vou gravar uma aula sobre isso.
[44:43 - 44:48] Quando a gente vai falar de ecossistema de agentes e de tudo, né?
[44:48 - 44:54] Enfim, nós temos dois cenários, o Workflow e temos Agents, tá?
[44:56 - 45:02] Ambos são diferentes e eles, dependendo do cenário, você vai trabalhar com só um
[45:02 - 45:06] ou, na maior parte dos casos, que eu recomendo é você usar os dois.
[45:06 - 45:13] Quando você vai criar, utilizar agentes, você, geralmente, você quer...
[45:13 - 45:14] Você tem alguns motivos para isso.
[45:14 - 45:16] Quando você vai escolher os agentes.
[45:16 - 45:20] Quando a entrada, o input de valor pode ser dinâmico.
[45:20 - 45:22] Por exemplo, um prompt do usuário.
[45:22 - 45:24] Pode digitar qualquer coisa ali.
[45:24 - 45:30] E você quer que ele tenha esse gingado para saber lidar com essas informações.
[45:31 - 45:32] Quando ele pode ser criativo.
[45:32 - 45:38] Quando você precisa de uma ação ali que seja de linguagem natural.
[45:38 - 45:41] Ele vai pegar aquilo, ele vai pensar, ele vai refletir.
[45:41 - 45:46] E o Workflow é quando você tem exatamente um passo a passo detalhado.
[45:46 - 45:51] E você precisa, obrigatoriamente, ter um input determinado.
[45:51 - 45:54] O input é o texto que entra ou o conteúdo que entra.
[45:55 - 46:00] E você precisa ter controle total sobre essas informações e controle total pela saída.
[46:00 - 46:01] Então, aqui a gente está usando os dois.
[46:01 - 46:09] Workflow, a gente está utilizando para que, no sentido de orquestração de agentes.
[46:09 - 46:13] Então, o agente A, B, C, D, E é um Workflow.
[46:13 - 46:19] É uma atividade ali que tem que ser feita de forma síncrona.
[46:19 - 46:21] Aliás, síncrona não é...
[46:21 - 46:23] É síncrona que fala que tem...
[46:23 - 46:26] Porque o assíncrono é quando você faz várias coisas ao mesmo tempo.
[46:26 - 46:29] Então, ele faz de forma síncrona, sequencial.
[46:29 - 46:30] Deixa eu ver o que deu aqui.
[46:31 - 46:33] Está dando...
[46:33 - 46:33] Falhou.
[46:35 - 46:36] Hit status commit chegar de final.
[46:36 - 46:38] Se aparecer em...
[46:38 - 46:40] Faz...
[46:40 - 46:42] Deixa eu ver se eu bloqueio...
[46:42 - 46:44] Faz ou...
[46:46 - 46:46] Push.
[46:48 - 46:50] Talvez seja aqui um erro no formato da API, tá?
[46:50 - 46:52] Porque eu não passei para ele a documentação da API da OpenAI.
[46:53 - 46:55] Mas, depois a gente verifica.
[46:55 - 47:01] A ideia é, com as ferramentas que ele tem, lá naquele sistema que já vai...
[47:01 - 47:03] Que já vai...
[47:03 - 47:05] Aquele sistema do Cloud Code Bootstrap.
[47:06 - 47:09] Ele já tem ferramentas de caso ele vai testar.
[47:10 - 47:11] Olha lá, ele está editando aqui, ó.
[47:12 - 47:12] Está vendo?
[47:12 - 47:13] Ele está...
[47:13 - 47:15] Ele identificou o erro.
[47:15 - 47:16] Então, como é que funciona?
[47:16 - 47:18] Já coloquei os scripts lá.
[47:18 - 47:23] Ele faz a chamada de alguma API ou de alguma ação e retorna um erro.
[47:23 - 47:25] Ao invés de falar para você, ó, ó, deu um erro.
[47:25 - 47:26] O que ele faz?
[47:26 - 47:32] Ele pega esse erro, ele analisa aquele erro, ele pesquisa a documentação se for necessário,
[47:32 - 47:37] identifica que precisa de ajuste, faz o ajuste, testa de novo.
[47:37 - 47:39] Se funcionar, ele continua.
[47:39 - 47:39] Tá?
[47:39 - 47:43] Então, ele mesmo faz esse looping de verificação.
[47:43 - 47:49] Se acontecer, por exemplo, de, pô, realmente algo que está muito fora, a documentação está
[47:49 - 47:51] errada, ele não consegue, aí ele tem...
[47:51 - 48:02] Para ele não ficar eternamente, eternamente ali tentando e gastando token, ele tem um limite, se não me engano, acho que é 25 ou 30 ciclos de execução, de tentativa.
[48:03 - 48:03] Tá?
[48:03 - 48:05] E isso é só para uma medida de segurança.
[48:06 - 48:10] Então, vamos ver aqui se ele conseguiu.
[48:10 - 48:12] Eu acho que provavelmente eu tinha bloqueado.
[48:13 - 48:13] Deixa eu ver.
[48:14 - 48:15] É, está bloqueado.
[48:16 - 48:18] Então, deixa eu ver o que temos aqui de bloqueio.
[48:20 - 48:22] Vou tirar o git push.
[48:25 - 48:25] Ah, tá.
[48:25 - 48:28] Quero tirar tudo, tudo que for do git eu vou tirar.
[48:28 - 48:29] No meu caso, tá?
[48:30 - 48:32] De você, se você quiser, você pode manter.
[48:32 - 48:34] Aliás, é o melhor prático.
[48:34 - 48:38] Mas aqui eu quero deixar o processo toda hora e eu não ficar fazendo as coisas.
[48:39 - 48:45] Então, eu vou fazer o seguinte, eu vou matar essa execução, porque
[48:45 - 48:50] provavelmente essa alteração que eu fiz não pega nessa sessão.
[48:51 - 48:52] Eu vou só copiar isso aqui.
[48:54 - 48:55] Vou fechar.
[48:55 - 48:58] Meteu um barra W novamente.
[49:00 - 49:01] Espaço.
[49:02 - 49:02] Comando.
[49:04 - 49:05] E agora vamos ver se ele consegue.
[49:06 - 49:08] Eu acho que ele está com alguma dificuldade aqui.
[49:08 - 49:09] Deixa eu ver se aparece para nós.
[49:10 - 49:11] Consertado.
[49:12 - 49:13] Olha, ele consertou de novo.
[49:13 - 49:14] Então, ele está naquele ciclo.
[49:14 - 49:19] Se ele não conseguir, eu vou ver exatamente qual que é o erro e eu dito na unha.
[49:19 - 49:20] Mas, geralmente, ele consegue.
[49:21 - 49:25] Olha, agora ele conseguiu aqui no chat paralelo.
[49:26 - 49:27] Vamos ver se vai conseguir.
[49:28 - 49:31] Normalmente, esses erros de imagem é parâmetro.
[49:32 - 49:35] Tem um formato muito específico para funcionar.
[49:36 - 49:38] Está executando aí os comandos.
[49:38 - 49:39] Está em execução.
[49:40 - 49:42] Uma imagem, eu acho que foi.
[49:43 - 49:52] Faz um grab para ver se tem alguma config bloqueando o seu acesso.
[49:53 - 49:57] Caso contrário, testou MCP direto.
[49:57 - 50:00] Ele está lendo as imagens para ver se funcionou.
[50:01 - 50:03] Imagens excelentes.
[50:04 - 50:06] Então, temos.
[50:06 - 50:09] Então, deixa eu ver se ele salvou em...
[50:09 - 50:16] Não, ele deve ter salvado ou direto no banco, ou em alguma subpassa que ele mesmo criou.
[50:17 - 50:20] Tá, ele falou que ele consegue commit, mas não está conseguindo push.
[50:21 - 50:22] Deixa eu ver aqui.
[50:23 - 50:24] Ah, tá.
[50:24 - 50:25] Já sei o que é.
[50:26 - 50:34] Eu tirei o bloqueio, mas eu não adicionei aqui nos comandos liberados.
[50:35 - 50:36] Vírgula.
[50:37 - 50:38] Beleza, agora vai.
[50:39 - 50:41] Vou matar esse chat de novo.
[50:42 - 50:47] Vamos ver aqui o que o nosso Cloud Prime fez.
[50:48 - 50:55] Cloud ad set bloqueado pelo permission system impose.
[50:56 - 50:57] Só para confirmar.
[50:58 - 50:59] Pelo que eu entendi é o seguinte.
[51:01 - 51:05] Esse BTW está usando o mesmo cache dessa sessão.
[51:05 - 51:07] Então, ele não vai funcionar.
[51:08 - 51:09] Por causa disso que eu comentei.
[51:10 - 51:10] Então, eu vou fazer o seguinte.
[51:10 - 51:14] Eu vou fechar.
[51:14 - 51:16] Eu vou abrir uma nova sessão.
[51:18 - 51:19] Vou colar.
[51:20 - 51:23] E agora é muito provável que ele vá conseguir.
[51:23 - 51:24] Vamos voltar aqui só para ver.
[51:24 - 51:25] Sim, campanha criada.
[51:25 - 51:27] Em pause, sem spend, sem erro.
[51:27 - 51:32] O gate só bloqueou o ad set por ação financeira live.
[51:33 - 51:36] Então, só qual conta.
[51:37 - 51:42] Em qual conta de anúncio criou?
[51:44 - 51:46] Ah, ele falou aqui o ad set.
[51:48 - 51:50] Acredito que seja essa aqui.
[51:51 - 51:53] Então, temos um erro e vamos consertar.
[51:56 - 51:57] Vou fazer o seguinte.
[51:57 - 51:58] O que ele está fazendo aqui?
[52:00 - 52:01] Ele tentou.
[52:01 - 52:02] Não é que foi um erro.
[52:02 - 52:03] Não, foi um erro de flow.
[52:04 - 52:08] Ele tentou ativar a campanha e aí ele identificou o erro.
[52:09 - 52:11] E logo em seguida, ele...
[52:11 - 52:12] Ah, estava escrito aqui.
[52:12 - 52:12] Não chamado.
[52:12 - 52:13] Ele não criou mesmo.
[52:13 - 52:14] Então, ele não criou o ads.
[52:15 - 52:16] Agora, ele vai criar.
[52:16 - 52:23] E ato seguinte, se ficar tudo certinho, a gente tira o bloqueio para que o fluxo funcione normal.
[52:23 - 52:26] Bora, antes de comitar, subiu o chapa.
[52:26 - 52:29] 150 arquivos, projeto inteiro, não só o README.
[52:30 - 52:33] Então, tararã, dois cleanups que eu recomendo para o próximo commit.
[52:33 - 52:34] Não fiz agora para não inflar.
[52:35 - 52:36] Entrou no commit.
[52:36 - 52:38] É build artifact.
[52:39 - 52:40] Deixa no gitignor.
[52:41 - 52:42] Beleza.
[52:43 - 52:44] Quer que eu abra um...
[52:44 - 52:45] Manda bala.
[52:47 - 52:48] Então, deixa ele fazer as coisas aí.
[52:48 - 52:49] Funcionou.
[52:49 - 52:49] Tá?
[52:50 - 52:54] Então, se precisar ajustar, vocês já sabem como.
[52:55 - 52:56] Beleza?
[52:56 - 52:58] Ó, esses comandos aí.
[52:58 - 53:02] Se vocês quiserem, eu colo esse...
[53:02 - 53:05] Eu coloco esse material, né?
[53:05 - 53:05] Que eu usei nesse...
[53:05 - 53:06] Aliás, vai estar aí, né?
[53:06 - 53:07] Eu vou deixar o projeto.
[53:08 - 53:08] Esquece.
[53:08 - 53:09] Então, beleza.
[53:09 - 53:10] Sim, campanha.
[53:10 - 53:12] Agora, ele está criando o anúncio.
[53:13 - 53:13] Vamos aguardar.
[53:14 - 53:15] Vamos ver agora.
[53:15 - 53:16] Ele falou que executou.
[53:17 - 53:17] Tá aqui.
[53:18 - 53:18] Vamos abrir.
[53:19 - 53:20] Ele criou.
[53:20 - 53:22] E eu acho que ele criou.
[53:23 - 53:26] Eu não gostei da imagem, mas não foi erro dele.
[53:27 - 53:31] Isso foi erro da e a geração de imagem.
[53:31 - 53:34] Eu acho que ele gerou utilizando...
[53:34 - 53:35] Não utilizou...
[53:35 - 53:38] Ele não utilizou a...
[53:38 - 53:40] Exatamente o modelo que eu falei para ele usar.
[53:41 - 53:41] Vamos confirmar.
[53:42 - 53:43] Mas criou.
[53:43 - 53:43] Certo?
[53:44 - 53:46] Criou aqui com a prévia.
[53:47 - 53:48] Do site.
[53:49 - 53:49] Certinho.
[53:50 - 53:51] Criou a imagem.
[53:51 - 53:53] Essa cara é esquisita.
[53:54 - 53:55] Ele criou.
[53:55 - 53:57] Pelo que eu entendi, criou...
[53:57 - 53:59] Deixa eu ver aqui como é que está a Stories.
[53:59 - 54:01] Ele gerou uma imagem bem clean, né?
[54:01 - 54:06] Ele está utilizando a conta, a página do que eu não queria.
[54:07 - 54:09] Era para ter usado a minha, mas eu não especifiquei também.
[54:09 - 54:10] Tá?
[54:10 - 54:14] Então, eu vou depois trocar.
[54:15 - 54:18] Vou falar para ele trocar isso aqui para ficar com a página correta.
[54:18 - 54:20] Deixa eu pegar qual que é o ID da página.
[54:21 - 54:26] Não vou conseguir copiar estreco, mas eu posso falar que a página do Brunobracaioli ele vai entender.
[54:27 - 54:29] Então, vamos voltar aqui.
[54:30 - 54:39] Pega para mim qual foi o modelo de LLM que você...
[54:39 - 54:40] Ou melhor, que o script...
[54:40 - 54:42] Ou melhor, que o script...
[54:42 - 54:43] Não quero usar ele, né?
[54:43 - 54:53] O script usou foi da UI ou foi o image...
[54:53 - 54:58] Foi o gpt-image1.
[55:01 - 55:02] Quase certeza que usou da UI.
[55:03 - 55:05] Tá, então ele usou realmente o gpt-image1.
[55:06 - 55:07] Agora, por que ficou esquisito?
[55:07 - 55:10] Qual foi o prompt usado?
[55:12 - 55:16] A gente tem que descer cap e saber onde é que foi o erro.
[55:17 - 55:23] O scrapping do conteúdo do site foi enviado no prompt.
[55:24 - 55:25] Cadê a copy?
[55:25 - 55:25] Vamos ver.
[55:26 - 55:30] Bom, ele conseguiu porque ele pegou aqui o valor do treinamento.
[55:32 - 55:33] Nove sistemas.
[55:33 - 55:34] Ele entendeu.
[55:34 - 55:35] Tá bem...
[55:35 - 55:37] Meio básica, mas ele entendeu.
[55:38 - 55:42] Não diretamente, o script informou o prompt, mas eu mesmo redigi o texto à mão.
[55:42 - 55:46] Eu desviei desse template.
[55:47 - 55:48] Próximo do que fiz.
[55:48 - 55:49] A imagem ficou coesa visualmente.
[55:49 - 55:50] Bruno instrutor.
[55:50 - 55:51] Tech Atmosphere.
[55:53 - 55:54] Sugestão de fix para a próxima.
[55:55 - 55:57] Ter um image prompt builder.
[55:57 - 55:58] Subagents.
[56:00 - 56:00] Concordo.
[56:04 - 56:08] Precisamos melhorar o prompt.
[56:09 - 56:10] E aí, galera?
[56:10 - 56:14] Enfim, daí aqui, qual que é a ideia desse projeto?
[56:14 - 56:15] Ele fez a criação.
[56:16 - 56:16] Funcionou.
[56:18 - 56:19] Funcionou, a gente vai lapidar isso aqui.
[56:20 - 56:24] Só que a ideia é, eu vou lapidar com as minhas características, que eu quero.
[56:25 - 56:28] Então, quando você for rodar, você tem que lapidar com as suas características.
[56:28 - 56:33] Porque, por exemplo, eu vou falar para ele que quando eu colocar uma foto de pessoa, tem que ser exatamente o rosto que está ali.
[56:33 - 56:40] Eu vou dar um exemplo de anúncio que eu criei para ele entender.
[56:41 - 56:44] Então, a ideia é, você configura uma vez, depois deixa rodando.
[56:44 - 56:45] Ele vai fazer o ciclo.
[56:45 - 56:47] Mas, não adianta você configurar igual eu.
[56:48 - 56:49] Então, é para você entender o processo.
[56:50 - 57:00] Aí, aqui, deixa eu ver se eu já tenho um anúncio que, para a gente testar o Chrome.
[57:01 - 57:08] Eu vou testar o Chrome e também as ações, acho que era isso, né?
[57:08 - 57:10] Que era a proposta, era fazer o negócio.
[57:13 - 57:16] Agora, as ações de Chrome.
[57:17 - 57:21] E é, é o Chrome e fazer ele fazer o fluxo automaticamente, né?
[57:22 - 57:29] Então, vou aqui, deixa eu ver que mais que a gente pode fazer, que a gente pode brincar.
[57:30 - 57:46] E, mas eu vou fazer o seguinte, atualize o spec com o que fizemos até agora e crie um sub-spec de ajuste.
[57:48 - 57:50] Troque page para...
[57:53 - 57:57] Deixa eu ver se eu consigo puxar aqui para a gente ganhar tempo.
[57:58 - 57:59] Porque eu tenho mais de uma conta conectada.
[58:00 - 58:04] Então, vou falar para ele atualizar as informações que ele utilizou.
[58:07 - 58:09] Conta do Instagram, use.
[58:12 - 58:14] Então, vamos pegar aqui agora, páginas.
[58:15 - 58:15] Ok.
[58:18 - 58:19] Criar agente.
[58:20 - 58:21] Melhor, vou chamar de sub-agent.
[58:22 - 58:26] Que cria o, que cria prompt.
[58:29 - 58:33] Baseado no scrapping do site.
[58:37 - 58:47] Nesse caso, quero enviar para você uma imagem de exemplo.
[58:50 - 58:52] E aí, vou colar a imagem.
[58:54 - 58:54] Na verdade, não.
[58:55 - 58:59] Na verdade, eu vou salvar a imagem no projeto diretamente.
[59:01 - 59:03] Deixa eu ver se ele criou copywriter.
[59:04 - 59:04] Legal.
[59:05 - 59:06] Code review.
[59:07 - 59:11] Ele criou, eu acredito que ele criou sub-agents meio que efêmero, né?
[59:12 - 59:13] Então, deixa eu ver aqui, ó.
[59:13 - 59:14] Ads image.
[59:15 - 59:17] Só que eu vou chamar de, vou renomear para...
[59:17 - 59:21] Traço example.
[59:22 - 59:23] Porque aí fica óbvio.
[59:24 - 59:26] Tudo que você for colocar tem que ser descritivo, tá?
[59:27 - 59:32] Porque a IA é inteligente, mas ela não é vidente.
[59:33 - 59:34] Então, beleza.
[59:34 - 59:35] Coloquei aqui.
[59:36 - 59:39] Eu vou ajustar, que isso aqui está meio esquisito.
[59:39 - 59:48] Eu vou colocar ads1x1, que a IA vai entender que é a dimensão.
[59:49 - 01:00:06] Aqui, ads19, essa aqui é 180x920, que são as dimensões.
[01:00:06 - 01:00:06] E é essa?
[01:00:09 - 01:00:21] O rename é o ads1910 por 1,80.
[01:00:22 - 01:00:23] Se não me engano é isso.
[01:00:24 - 01:00:24] Beleza?
[01:00:25 - 01:00:25] É o contrário.
[01:00:26 - 01:00:28] Então, largura primeiro, depois altura.
[01:00:29 - 01:00:30] Show.
[01:00:30 - 01:00:33] Então, eu vou falar que eu coloquei imagens aqui de exemplo.
[01:00:36 - 01:00:37] Vou voltar para cá.
[01:00:38 - 01:00:44] Para o agent prompt usar.
[01:00:47 - 01:00:52] Eu vou chamar de agent image.
[01:00:53 - 01:00:58] Melhor, agent image prompt.
[01:01:02 - 01:01:03] Operator.
[01:01:05 - 01:01:05] Se eu crê isso.
[01:01:07 - 01:01:08] Ok.
[01:01:09 - 01:01:10] E outro erro.
[01:01:12 - 01:01:16] Ajustar outro erro.
[01:01:16 - 01:01:20] Que foi o seguinte.
[01:01:22 - 01:01:23] Subiu.
[01:01:25 - 01:01:25] Subiram.
[01:01:26 - 01:01:26] Apenas.
[01:01:27 - 01:01:28] Só melhor, subiu.
[01:01:29 - 01:01:30] Apenas.
[01:01:32 - 01:01:33] A imagem.
[01:01:36 - 01:01:37] Um x1.
[01:01:38 - 01:01:40] Para o anúncio.
[01:01:41 - 01:01:42] Ao invés.
[01:01:45 - 01:01:47] O correto.
[01:01:47 - 01:01:48] Era enviar.
[01:01:49 - 01:01:49] Também.
[01:01:51 - 01:01:52] A imagem.
[01:01:57 - 01:01:57] Um x1.
[01:01:57 - 01:01:58] O 0,80.
[01:01:59 - 01:02:00] Para stories.
[01:02:02 - 01:02:03] E a.
[01:02:09 - 01:02:10] Para.
[01:02:13 - 01:02:14] Para os outros.
[01:02:15 - 01:02:16] Locais.
[01:02:16 - 01:02:16] Sei lá.
[01:02:19 - 01:02:20] Então, agora ele vai criar o spec para mim.
[01:02:21 - 01:02:22] De ajuste.
[01:02:23 - 01:02:24] Beleza.
[01:02:26 - 01:02:27] Ato contínuo aqui.
[01:02:29 - 01:02:29] Eu vou.
[01:02:32 - 01:02:33] Deixa.
[01:02:33 - 01:02:34] Ele vai mapear o que já existe.
[01:02:34 - 01:02:36] Ele vai fazer os specs.
[01:02:38 - 01:02:39] Enquanto ele está pensando lá.
[01:02:39 - 01:02:40] Vou falar cloud.
[01:02:44 - 01:02:44] Finalizamos.
[01:02:46 - 01:02:50] A criação.
[01:02:50 - 01:02:51] De campanhas.
[01:02:52 - 01:02:53] De tráfego.
[01:02:53 - 01:02:54] Eu vou avançar, tá?
[01:02:54 - 01:02:55] Para a gente ganhar tempo.
[01:02:55 - 01:02:56] Senão eu vou ficar uma aula gigantesca.
[01:02:57 - 01:02:59] A campanha de tráfego.
[01:02:59 - 01:03:00] Agora.
[01:03:01 - 01:03:03] Quero que implemente.
[01:03:06 - 01:03:06] O cron.
[01:03:08 - 01:03:09] Mais.
[01:03:09 - 01:03:10] Ações.
[01:03:12 - 01:03:17] Mais scripts.
[01:03:24 - 01:03:24] Melhor.
[01:03:24 - 01:03:25] Sub-agent.
[01:03:28 - 01:03:34] De edição de campanhas via emcp.
[01:03:38 - 01:03:41] Edição de campanhas.
[01:03:41 - 01:03:42] Deixa eu ver.
[01:03:42 - 01:03:43] Sub-agents.
[01:03:45 - 01:03:46] Sub-agents.
[01:03:47 - 01:03:52] De análise de insights.
[01:03:53 - 01:03:55] Que é o termo que a API usa.
[01:03:56 - 01:03:57] De performance.
[01:03:57 - 01:04:01] E o sub-agents.
[01:04:05 - 01:04:09] De edição de campanhas.
[01:04:12 - 01:04:13] Tudo.
[01:04:14 - 01:04:14] Sempre.
[01:04:15 - 01:04:15] Via.
[01:04:16 - 01:04:17] MCP.
[01:04:21 - 01:04:22] Da meta.
[01:04:25 - 01:04:26] Aqui.
[01:04:27 - 01:04:27] Bora.
[01:04:28 - 01:04:29] Então deixa ele pensando aqui.
[01:04:30 - 01:04:31] Volta nessa sessão.
[01:04:32 - 01:04:34] Então ele está fazendo os ajustes.
[01:04:34 - 01:04:35] Por que que eu iniciei uma nova sessão aqui.
[01:04:35 - 01:04:36] Poderia utilizar.
[01:04:37 - 01:04:38] Aquele comando.
[01:04:39 - 01:04:40] Dele criar os próprios agentes.
[01:04:40 - 01:04:41] Mas nesse momento.
[01:04:41 - 01:04:42] Eu quis fazer dessa forma.
[01:04:42 - 01:04:43] Mais de controle.
[01:04:43 - 01:04:43] Então.
[01:04:44 - 01:04:44] Ele vai.
[01:04:45 - 01:04:46] Ele vai fazer.
[01:04:46 - 01:04:47] Uma outra operação.
[01:04:47 - 01:04:48] Que não tem.
[01:04:49 - 01:04:49] Que não prejudica.
[01:04:50 - 01:04:50] A outra.
[01:04:50 - 01:04:51] Que ele estava fazendo.
[01:04:51 - 01:04:52] Então para a gente ganhar tempo de desenvolvimento.
[01:04:53 - 01:04:54] Eu já cheguei a fazer.
[01:04:54 - 01:04:55] Cinco operações.
[01:04:55 - 01:04:56] De.
[01:04:56 - 01:04:57] Eu monitorando tudo.
[01:04:58 - 01:04:58] Automaticamente.
[01:04:59 - 01:04:59] Então.
[01:05:00 - 01:05:00] Deixa eu ver.
[01:05:00 - 01:05:01] Deixa eu confirmar.
[01:05:01 - 01:05:02] Uma restrição arquitetural.
[01:05:02 - 01:05:03] Crítica.
[01:05:03 - 01:05:04] Isso muda completamente o desenho.
[01:05:04 - 01:05:04] Deixa eu ver aqui.
[01:05:04 - 01:05:06] O que ele está falando aí.
[01:05:07 - 01:05:08] Agora sim.
[01:05:08 - 01:05:08] Meu irmão.
[01:05:09 - 01:05:10] Agora sim.
[01:05:12 - 01:05:13] O que você pediu.
[01:05:13 - 01:05:13] Chrome.
[01:05:13 - 01:05:14] Mais análise.
[01:05:14 - 01:05:14] Edição.
[01:05:15 - 01:05:15] Tudo via MCP.
[01:05:15 - 01:05:17] O que os ADRs dizem.
[01:05:17 - 01:05:17] MCP.
[01:05:17 - 01:05:19] Só funciona dentro do Cloud Code Session.
[01:05:19 - 01:05:20] Ok.
[01:05:20 - 01:05:21] Rodando.
[01:05:21 - 01:05:22] Então o Chrome.
[01:05:22 - 01:05:23] Mais subiante via MCP.
[01:05:23 - 01:05:24] Colide com as três.
[01:05:24 - 01:05:25] Três caminhos.
[01:05:25 - 01:05:25] Escolhe um.
[01:05:26 - 01:05:26] Um rar ADR.
[01:05:27 - 01:05:28] Versa o Chrome.
[01:05:28 - 01:05:29] Direta.
[01:05:29 - 01:05:29] Grava o Insights.
[01:05:29 - 01:05:30] Ameshot.
[01:05:30 - 01:05:30] Via.
[01:05:31 - 01:05:31] Execução.
[01:05:31 - 01:05:32] Via.
[01:05:32 - 01:05:32] Graphic.
[01:05:34 - 01:05:34] Não.
[01:05:34 - 01:05:35] Não quero.
[01:05:35 - 01:05:36] Graphic API.
[01:05:37 - 01:05:37] Por MCP.
[01:05:37 - 01:05:38] Via Cloud Code.
[01:05:38 - 01:05:39] Agendado.
[01:05:39 - 01:05:39] Usar a Schedule.
[01:05:39 - 01:05:41] Coloque o skill do próprio Cloud Code.
[01:05:41 - 01:05:42] Para criar.
[01:05:43 - 01:05:44] Funciona com a MVP nativa.
[01:05:45 - 01:05:46] Mas existe Cloud Code aberto.
[01:05:46 - 01:05:46] Rodando.
[01:05:47 - 01:05:48] Tem que ser B.
[01:05:52 - 01:05:54] A API.
[01:05:54 - 01:05:57] Pois o MCP.
[01:05:59 - 01:06:00] Só permite.
[01:06:02 - 01:06:03] Via.
[01:06:06 - 01:06:06] Origem.
[01:06:08 - 01:06:09] Oficial.
[01:06:10 - 01:06:11] Da Anthropic.
[01:06:14 - 01:06:15] Certo.
[01:06:15 - 01:06:16] E.
[01:06:17 - 01:06:18] Mas eu vou fazer o seguinte.
[01:06:20 - 01:06:23] Eu sei que existe uma.
[01:06:23 - 01:06:24] Bom.
[01:06:26 - 01:06:27] Em produção.
[01:06:28 - 01:06:29] Vamos.
[01:06:30 - 01:06:31] Usar.
[01:06:32 - 01:06:33] MV.
[01:06:33 - 01:06:34] Máquina virtual.
[01:06:36 - 01:06:36] Versa.
[01:06:36 - 01:06:38] Como se fosse.
[01:06:40 - 01:06:41] Como se fosse.
[01:06:42 - 01:06:42] Uma.
[01:06:44 - 01:06:44] MV.
[01:06:44 - 01:06:45] Máquina virtual.
[01:06:46 - 01:06:48] E eu lembro.
[01:06:48 - 01:06:49] Na verdade eu sei.
[01:06:50 - 01:06:51] Que existe.
[01:06:52 - 01:06:52] Uma.
[01:06:54 - 01:06:54] Técnica.
[01:06:54 - 01:06:55] Não lembro exatamente.
[01:06:55 - 01:06:56] Qual que era o nome.
[01:06:57 - 01:06:58] Barra.
[01:07:01 - 01:07:02] Forma.
[01:07:02 - 01:07:03] De.
[01:07:03 - 01:07:04] Você.
[01:07:04 - 01:07:05] Persistir.
[01:07:07 - 01:07:07] Sessões.
[01:07:08 - 01:07:09] Do.
[01:07:10 - 01:07:11] Cloud Code.
[01:07:11 - 01:07:12] De forma.
[01:07:12 - 01:07:14] Otimizada.
[01:07:16 - 01:07:16] Qual.
[01:07:16 - 01:07:17] Qual era.
[01:07:18 - 01:07:19] Essa forma.
[01:07:21 - 01:07:22] Responda.
[01:07:22 - 01:07:23] Antes.
[01:07:23 - 01:07:23] De.
[01:07:24 - 01:07:25] Partirmos.
[01:07:26 - 01:07:27] Para.
[01:07:27 - 01:07:29] Implementação.
[01:07:30 - 01:07:31] A técnica que você está lembrando.
[01:07:31 - 01:07:34] É provavelmente uma combinação de duas que se reforçam.
[01:07:35 - 01:07:35] Cloud Code.
[01:07:36 - 01:07:36] Resume.
[01:07:36 - 01:07:37] Session.
[01:07:37 - 01:07:37] Fixa.
[01:07:37 - 01:07:38] Pode ser.
[01:07:39 - 01:07:39] Cloud.
[01:07:40 - 01:07:40] Alias.
[01:07:40 - 01:07:41] Sprint.
[01:07:41 - 01:07:42] Resume.
[01:07:42 - 01:07:43] Está falando de sessões.
[01:07:43 - 01:07:43] Prompt.
[01:07:43 - 01:07:44] Caixa.
[01:07:44 - 01:07:44] Estendido uma hora.
[01:07:44 - 01:07:45] Em vez de cinco minutos.
[01:07:45 - 01:07:45] Cash.
[01:07:46 - 01:07:47] Por que isso?
[01:07:47 - 01:07:48] Casa com o seu caso.
[01:07:48 - 01:07:49] Chrome.
[01:07:49 - 01:07:49] Analise performance.
[01:07:50 - 01:07:51] A cada 15 minutos.
[01:07:51 - 01:07:52] Pode.
[01:07:52 - 01:07:53] Não precisa de 15 minutos.
[01:07:53 - 01:07:53] Né meu amigo.
[01:07:54 - 01:07:55] Pode ser a cada três dias.
[01:07:55 - 01:07:56] Cash.
[01:07:56 - 01:07:56] Reduz.
[01:07:56 - 01:07:56] Número.
[01:07:56 - 01:07:57] Lanteia.
[01:07:57 - 01:07:57] Escritório.
[01:07:57 - 01:07:57] Centro de cadastro.
[01:07:57 - 01:07:58] Esse template.
[01:07:59 - 01:08:00] Detalhe operacional.
[01:08:00 - 01:08:01] Cloud CLI.
[01:08:01 - 01:08:02] Precisa estar logada na máquina.
[01:08:02 - 01:08:03] Token.
[01:08:03 - 01:08:03] Subscription.
[01:08:04 - 01:08:05] Não é API key.
[01:08:05 - 01:08:06] Em VM RAM.
[01:08:07 - 01:08:07] Em produção.
[01:08:07 - 01:08:08] Isso é um ponto de fragilidade.
[01:08:09 - 01:08:09] Login inspira.
[01:08:10 - 01:08:11] E ninguém renova.
[01:08:11 - 01:08:11] Mitigação.
[01:08:12 - 01:08:12] Monitor.
[01:08:12 - 01:08:13] De última execução.
[01:08:13 - 01:08:13] Alerta.
[01:08:13 - 01:08:14] Telegram.
[01:08:14 - 01:08:14] E-mails.
[01:08:14 - 01:08:15] Contra lá.
[01:08:15 - 01:08:16] Duas vezes seguidas.
[01:08:16 - 01:08:17] É isso que você lembra?
[01:08:17 - 01:08:18] Ou tinha um motor técnico.
[01:08:19 - 01:08:20] Tipo o Session ID.
[01:08:20 - 01:08:20] Eu lembro que tinha um outro.
[01:08:21 - 01:08:22] Não era exatamente isso que ele estava falando.
[01:08:23 - 01:08:24] Mas.
[01:08:24 - 01:08:25] Eu acredito.
[01:08:25 - 01:08:25] Eu lembro.
[01:08:25 - 01:08:27] Para eu achar esse.
[01:08:28 - 01:08:29] Eu tinha estudado isso antes.
[01:08:32 - 01:08:32] Deixa eu pensar.
[01:08:32 - 01:08:33] O que a gente pode fazer aqui.
[01:08:34 - 01:08:35] Data analysis.
[01:08:37 - 01:08:37] Session.
[01:08:38 - 01:08:39] Não tem problema.
[01:08:39 - 01:08:40] Sim.
[01:08:41 - 01:08:43] Eu acesso uma vez.
[01:08:45 - 01:08:46] O sistema.
[01:08:47 - 01:08:49] Podemos criar um front.
[01:08:53 - 01:08:54] Não.
[01:08:54 - 01:08:56] Eu acesso.
[01:08:56 - 01:08:57] Uma vez.
[01:08:59 - 01:09:00] A VM.
[01:09:01 - 01:09:02] Via.
[01:09:02 - 01:09:03] Podemos usar aqui.
[01:09:03 - 01:09:04] Talvez.
[01:09:06 - 01:09:07] SSH.
[01:09:10 - 01:09:12] Outra forma.
[01:09:13 - 01:09:13] Faço.
[01:09:14 - 01:09:16] A conexão.
[01:09:18 - 01:09:18] Para funcionar.
[01:09:18 - 01:09:19] Para funcionar.
[01:09:20 - 01:09:21] Precisaríamos.
[01:09:22 - 01:09:23] Realmente.
[01:09:24 - 01:09:25] Criar uma VM.
[01:09:28 - 01:09:30] Como se fosse.
[01:09:30 - 01:09:30] Como se fosse.
[01:09:30 - 01:09:30] Como se fosse.
[01:09:34 - 01:09:35] Com o.
[01:09:36 - 01:09:37] Cloud Desk.
[01:09:38 - 01:09:38] Top.
[01:09:38 - 01:09:39] Inst.
[01:09:41 - 01:09:42] Instalado.
[01:09:44 - 01:09:44] Instalado.
[01:09:46 - 01:09:46] Não é?
[01:09:47 - 01:09:49] Que eu acho que seria isso.
[01:09:51 - 01:09:52] O melhor programador é o brasileiro.
[01:09:52 - 01:09:53] A gente é craque em fazer gambiarra.
[01:09:55 - 01:09:56] Deixa eu confirmar isso aqui.
[01:09:56 - 01:09:57] Que ele está falando.
[01:09:58 - 01:09:59] Talvez tenha sido só um bug de ontem.
[01:10:00 - 01:10:01] Isso aqui é de outro projeto meu.
[01:10:01 - 01:10:02] Tá galera?
[01:10:02 - 01:10:02] Não.
[01:10:04 - 01:10:06] Eu pedi para o meu.
[01:10:06 - 01:10:07] Enquanto eu estou gravando.
[01:10:08 - 01:10:09] Eu estou rodando um outro.
[01:10:10 - 01:10:11] Um outro sistema aqui.
[01:10:12 - 01:10:15] E eu autorizei ele a fazer a conexão com o servidor.
[01:10:16 - 01:10:18] Vai ser uma boa notícia para vocês isso aqui.
[01:10:19 - 01:10:22] Deixa eu tirar isso aqui agora.
[01:10:22 - 01:10:23] Já foi.
[01:10:23 - 01:10:24] Eu vou pesquisar aqui.
[01:10:27 - 01:10:28] Um negócio.
[01:10:30 - 01:10:31] Deixa eu ver como é que está o status do MCP.
[01:10:31 - 01:10:36] De novo.
[01:10:37 - 01:10:38] Pô.
[01:10:38 - 01:10:39] Está conectado cara.
[01:10:41 - 01:10:42] Isso muda tudo.
[01:10:43 - 01:10:47] Deixa eu ver aqui se ele está tentando utilizar o PlayHard para pegar esse código.
[01:10:48 - 01:10:49] Se funcionar galera.
[01:10:50 - 01:10:51] Ganhando.
[01:10:59 - 01:11:00] Porque o que acontece?
[01:11:01 - 01:11:02] Tinha um problema.
[01:11:02 - 01:11:04] Que é a limitação da meta.
[01:11:05 - 01:11:05] Do MCP da meta.
[01:11:06 - 01:11:12] Obrigatoriamente ele pedia que você utilizasse o próprio servidor do Cloud.
[01:11:12 - 01:11:14] Ou do da OpenAI para fazer a requisição.
[01:11:14 - 01:11:16] Quando eu uso aqui a minha máquina.
[01:11:17 - 01:11:18] Eu estou utilizando.
[01:11:19 - 01:11:19] Deixa eu ver aqui.
[01:11:19 - 01:11:27] Se ele conseguir listar as tools e as contas disponíveis.
[01:11:27 - 01:11:29] Ele então funciona o MCP.
[01:11:30 - 01:11:31] Então como eu estava falando.
[01:11:31 - 01:11:32] Quando você utiliza aqui.
[01:11:33 - 01:11:34] Você faz uma requisição.
[01:11:35 - 01:11:37] Ele vai utilizar a minha máquina.
[01:11:37 - 01:11:38] Ele vai utilizar.
[01:11:39 - 01:11:40] Estava rodando local aqui na minha máquina.
[01:11:41 - 01:11:43] Então a meta estava bloqueando.
[01:11:44 - 01:11:45] E dizendo que não poderia.
[01:11:45 - 01:11:46] Ele conseguiu hein.
[01:11:46 - 01:11:46] Eu a puta.
[01:11:47 - 01:11:47] Eu acho que vai.
[01:11:48 - 01:11:50] Vai simplificar muito o projeto.
[01:11:50 - 01:11:51] Nossa.
[01:11:51 - 01:11:54] Se isso funcionar vai simplificar muito o projeto.
[01:11:54 - 01:11:56] Vai ficar melhor ainda.
[01:11:57 - 01:11:57] Ele conseguiu.
[01:11:58 - 01:11:58] Hum.
[01:11:59 - 01:11:59] Ele conseguiu.
[01:12:00 - 01:12:00] Hum.
[01:12:00 - 01:12:01] Posso até largar lá.
[01:12:02 - 01:12:02] Posso seguir daqui galera.
[01:12:02 - 01:12:05] Vou até largar isso aqui.
[01:12:05 - 01:12:06] Não preciso mais.
[01:12:07 - 01:12:09] Mas provavelmente a conexão via MCP inicial.
[01:12:10 - 01:12:10] Precisa ser feita por aqui.
[01:12:11 - 01:12:14] Porque quando eu tinha tentado de tudo ontem.
[01:12:14 - 01:12:15] Não funcionava de nenhum.
[01:12:15 - 01:12:16] Porque até duas da manhã.
[01:12:16 - 01:12:18] Conectando MCP via o CLI.
[01:12:18 - 01:12:19] Não dava.
[01:12:20 - 01:12:21] Então agora é o seguinte.
[01:12:21 - 01:12:23] Eu só vou finalizar isso aqui.
[01:12:24 - 01:12:25] De qualquer forma.
[01:12:25 - 01:12:27] A gente vai precisar ativar um agente via MCP.
[01:12:28 - 01:12:29] Então acho que eu entendi o que ele está querendo dizer.
[01:12:29 - 01:12:30] Certo.
[01:12:30 - 01:12:31] Então.
[01:12:32 - 01:12:32] O Chrome.
[01:12:35 - 01:12:37] Ativaria o Cloud.
[01:12:37 - 01:12:38] CLI.
[01:12:39 - 01:12:40] Então é isso.
[01:12:40 - 01:12:41] Vai funcionar.
[01:12:41 - 01:12:42] Galera.
[01:12:42 - 01:12:42] É provável.
[01:12:43 - 01:12:43] Esse projeto aqui.
[01:12:44 - 01:12:45] Eu vou analisar ele depois com calma.
[01:12:45 - 01:12:46] Porque eu vou otimizar.
[01:12:46 - 01:12:47] Eu vou ver se eu consigo otimizar tudo.
[01:12:47 - 01:12:49] Mas não vai dar para eu gravar hoje.
[01:12:49 - 01:12:50] E se liberar para vocês.
[01:12:50 - 01:12:51] Então.
[01:12:51 - 01:12:54] Provavelmente vai ter uma versão 2.
[01:12:54 - 01:12:55] Desse projeto para vocês.
[01:12:56 - 01:12:57] Ele perguntou sobre duas.
[01:12:57 - 01:12:58] Tanto faz.
[01:12:58 - 01:12:58] Para o nosso objetivo.
[01:12:59 - 01:13:00] Vou falar para ele.
[01:13:00 - 01:13:00] Usar.
[01:13:00 - 01:13:01] Usa.
[01:13:02 - 01:13:03] A.
[01:13:04 - 01:13:04] Opção.
[01:13:05 - 01:13:06] Mais viável.
[01:13:07 - 01:13:08] E.
[01:13:11 - 01:13:11] Profissional.
[01:13:13 - 01:13:14] Otimizada.
[01:13:14 - 01:13:15] Para esse.
[01:13:15 - 01:13:16] Esse.
[01:13:16 - 01:13:16] Caso.
[01:13:19 - 01:13:20] Manda bala.
[01:13:21 - 01:13:22] Lembra.
[01:13:25 - 01:13:26] Estão.
[01:13:26 - 01:13:26] Vamos.
[01:13:27 - 01:13:28] Que vamos usar o versão.
[01:13:29 - 01:13:30] Maluco.
[01:13:30 - 01:13:31] Que vai rodar o Chrome a cada 15 minutos.
[01:13:32 - 01:13:33] Então.
[01:13:33 - 01:13:33] É isso galera.
[01:13:34 - 01:13:35] Estou mostrando aqui o desenvolvimento.
[01:13:36 - 01:13:37] Eu vou agora.
[01:13:38 - 01:13:39] Ainda para a gente finalizar essa aula.
[01:13:39 - 01:13:40] Porque eu vou ajustar.
[01:13:40 - 01:13:42] Mas vai funcionar o Chrome.
[01:13:45 - 01:13:46] Para a gente finalizar essa aula.
[01:13:46 - 01:13:47] Que está gigantesca.
[01:13:48 - 01:13:49] Eu vou só conectar.
[01:13:50 - 01:13:51] Esse projeto aqui.
[01:13:51 - 01:13:52] Na verdade eu preciso.
[01:13:53 - 01:13:54] Vincular ela na Verso.
[01:13:54 - 01:13:55] Então eu vou mostrar agora.
[01:13:55 - 01:13:55] Ok.
[01:13:55 - 01:13:56] A gente fecha essa aula.
[01:13:56 - 01:13:58] E depois fica o projeto pronto.
[01:13:59 - 01:14:00] Você vai fazer o seguinte.
[01:14:00 - 01:14:01] Você vai criar uma conta na Verso.
[01:14:02 - 01:14:02] Ou Vercell.
[01:14:02 - 01:14:03] Sei lá.
[01:14:03 - 01:14:03] Eu falo Verso.
[01:14:05 - 01:14:06] Vamos ver aqui onde é que está.
[01:14:08 - 01:14:10] Aqui é o outro projeto que eu estou rodando.
[01:14:10 - 01:14:11] Que é a minha área de membros.
[01:14:12 - 01:14:13] Isso aqui é normal.
[01:14:13 - 01:14:14] Não tem nem de page ainda.
[01:14:15 - 01:14:16] Então eu vou fazer o seguinte.
[01:14:16 - 01:14:16] Eu vou.
[01:14:18 - 01:14:20] Criar um novo projeto.
[01:14:23 - 01:14:24] Aqui new.
[01:14:25 - 01:14:29] Eu vou chamar esse projeto de.
[01:14:31 - 01:14:32] Meta ads.
[01:14:34 - 01:14:34] Agent.
[01:14:35 - 01:14:36] Theme.
[01:14:39 - 01:14:41] Vou fazer aqui.
[01:14:43 - 01:14:43] Aliás.
[01:14:43 - 01:14:44] Eu vou importar.
[01:14:44 - 01:14:46] Do meu repositório.
[01:14:48 - 01:14:49] Eu preciso.
[01:14:50 - 01:14:53] Eu preciso adicionar esse repositório.
[01:14:54 - 01:14:54] Que ele.
[01:14:55 - 01:14:55] Eu seleciono.
[01:14:55 - 01:14:57] Eu nunca dou permissão para todos.
[01:14:57 - 01:14:58] Eu seleciono.
[01:14:58 - 01:14:58] Então eu venho aqui.
[01:15:00 - 01:15:03] E vou selecionar o repo.
[01:15:04 - 01:15:04] Aqui.
[01:15:04 - 01:15:05] Meta ads agents.
[01:15:06 - 01:15:06] Save.
[01:15:07 - 01:15:08] Ok.
[01:15:08 - 01:15:09] Agora aparece.
[01:15:10 - 01:15:10] Aqui.
[01:15:10 - 01:15:11] Import.
[01:15:12 - 01:15:12] Beleza.
[01:15:13 - 01:15:15] Aí você vai vincular o seu repo.
[01:15:16 - 01:15:16] Aqui se eu não me engano.
[01:15:16 - 01:15:19] Aqui se eu não me engano ele já pega automático.
[01:15:19 - 01:15:21] Que não precisa mexer.
[01:15:21 - 01:15:22] Aqui também.
[01:15:22 - 01:15:23] Acho que não precisa.
[01:15:24 - 01:15:25] As variáveis.
[01:15:26 - 01:15:27] Precisa.
[01:15:27 - 01:15:27] Tá.
[01:15:28 - 01:15:29] Então eu vou.
[01:15:29 - 01:15:31] Eu não vou mostrar meu envi para vocês.
[01:15:31 - 01:15:31] Não sou maluco.
[01:15:32 - 01:15:32] Mas.
[01:15:32 - 01:15:33] Basicamente.
[01:15:33 - 01:15:35] Você vai copiar inteiro o seu arquivo de envi.
[01:15:35 - 01:15:36] Vai colar aqui.
[01:15:36 - 01:15:37] Ele vai fazer magicamente.
[01:15:37 - 01:15:38] Já adicionar tudo para você.
[01:15:39 - 01:15:39] Então.
[01:15:40 - 01:15:41] Vou pegar aqui.
[01:15:41 - 01:15:42] E vou cortar essa parte.
[01:15:44 - 01:15:45] Só resumindo.
[01:15:45 - 01:15:46] Você vai fazer o seguinte.
[01:15:46 - 01:15:46] Você vai só.
[01:15:47 - 01:15:48] Pegar todas as suas variáveis.
[01:15:48 - 01:15:50] Só que no seu arquivo envi real.
[01:15:50 - 01:15:50] Não esse de exemplo.
[01:15:51 - 01:15:52] E vai colar lá.
[01:15:52 - 01:15:53] Então aqui ó.
[01:15:53 - 01:15:54] Posso mostrar.
[01:15:54 - 01:15:54] Copiei.
[01:15:55 - 01:15:55] Colei aqui.
[01:15:55 - 01:15:56] Já está funcionando.
[01:15:58 - 01:15:59] Aqui é importante.
[01:16:00 - 01:16:00] Ó.
[01:16:00 - 01:16:00] Já marcar.
[01:16:01 - 01:16:04] Você tem que marcar as credenciais que são sigilosas.
[01:16:04 - 01:16:06] Com escadeadinho.
[01:16:06 - 01:16:07] Que aí ele fica protegido.
[01:16:08 - 01:16:10] Aqui upstash ainda não coloquei.
[01:16:10 - 01:16:11] Tá.
[01:16:11 - 01:16:13] Então não vai ter por enquanto.
[01:16:13 - 01:16:14] Vou minimizar.
[01:16:15 - 01:16:15] Minimizar.
[01:16:15 - 01:16:16] Aliás tirar né.
[01:16:17 - 01:16:18] Depois eu adiciono.
[01:16:18 - 01:16:19] Quando eu colocar.
[01:16:21 - 01:16:25] E vou colocar aqui em deploy.
[01:16:26 - 01:16:28] Então ele vai construir o nosso projeto.
[01:16:28 - 01:16:29] Se tiver tudo ok.
[01:16:29 - 01:16:31] Ele vai te avisar.
[01:16:32 - 01:16:33] Enquanto isso.
[01:16:33 - 01:16:35] Aqui ele está criando o cron.
[01:16:36 - 01:16:38] Que basicamente é a mesma coisa do processo de criação.
[01:16:39 - 01:16:41] Só que a diferença é que ele vai receber o insight.
[01:16:41 - 01:16:43] Então vai ter uma agente que vai ativar o MCP.
[01:16:43 - 01:16:45] Para obter os dados.
[01:16:46 - 01:16:47] De performance.
[01:16:47 - 01:16:49] E ele vai falar assim.
[01:16:49 - 01:16:49] Ah pô.
[01:16:49 - 01:16:51] Tá o CTR 3.
[01:16:51 - 01:16:51] É bom.
[01:16:52 - 01:16:52] Mantém.
[01:16:53 - 01:16:53] Faz 3 dias.
[01:16:54 - 01:16:56] A gente pode aumentar o...
[01:16:56 - 01:17:01] A gente pode aumentar o orçamento em 30%.
[01:17:01 - 01:17:02] Então você vai definir regras.
[01:17:02 - 01:17:04] Baseado na sua metodologia.
[01:17:04 - 01:17:04] Tá.
[01:17:04 - 01:17:05] Eu tenho a minha.
[01:17:05 - 01:17:08] Mas geralmente o padrão é se aumenta máximo 30% ali.
[01:17:09 - 01:17:11] E baseado nas métricas.
[01:17:11 - 01:17:11] O padrão.
[01:17:11 - 01:17:12] Sei lá.
[01:17:12 - 01:17:12] Eu não lembro.
[01:17:12 - 01:17:16] Acho que é CPC abaixo de 0.5.
[01:17:16 - 01:17:18] E CTR acima de 2.5.
[01:17:18 - 01:17:18] Tá ok.
[01:17:19 - 01:17:20] Então você coloca essas regras.
[01:17:20 - 01:17:20] Ou fala.
[01:17:21 - 01:17:21] Cláudia.
[01:17:21 - 01:17:23] Baseada nas melhores práticas de mercado.
[01:17:23 - 01:17:24] Que ele com certeza sabe.
[01:17:24 - 01:17:25] Melhor que todo gestor.
[01:17:26 - 01:17:27] E aí pronto.
[01:17:27 - 01:17:28] Deixa eu ver o que ele está fazendo aqui.
[01:17:29 - 01:17:30] Enfim.
[01:17:30 - 01:17:30] Ele vai testar.
[01:17:30 - 01:17:31] Ele vai identificar o erro.
[01:17:31 - 01:17:32] E vai ele mesmo consertar.
[01:17:33 - 01:17:33] Então.
[01:17:34 - 01:17:34] Beleza.
[01:17:34 - 01:17:35] A gente.
[01:17:35 - 01:17:36] Vamos aguardar ele funcionar.
[01:17:37 - 01:17:37] E depois.
[01:17:38 - 01:17:38] Eu vou.
[01:17:38 - 01:17:40] Deixar o projeto pronto aí para vocês.
[01:17:41 - 01:17:41] Caso necessário.
[01:17:41 - 01:17:42] Eu vou tomar outra aula.
[01:17:42 - 01:17:43] Falando de alguma atualização.
[01:17:44 - 01:17:45] Caso eu ache que seja relevante.
[01:17:46 - 01:17:46] Então é isso.
[01:17:46 - 01:17:47] Espero que tenham gostado.
[01:17:47 - 01:17:48] Fiquem com Deus.
[01:17:48 - 01:17:48] E até a próxima.

---

## 📄 Transcrição Integral Contínua

Fala galera, bem-vindos a mais uma aula aqui do nosso treinamento Cloud Code e agora nós vamos falar dele, Introduction Meta-Ads iConnectors e basicamente isso aqui é o MCP, que significa Model Context Protocol, se você não pulou todas as aulas anteriores e você foi na aula de MCP, você sabe disso, né?
Basicamente, resumindo, o MCP ele é nada mais é do que uma forma que a Anthropic criou de padronizar conexões externas ao cloud, então você tem o MCP, ele se divide em duas categorias, o MCP Client e o MCP Server, o MCP Client é o que fica no Cloud Code, na sua interface, no seu dashboard e o MCP Server é aquele que fica lá no servidor da empresa externa que está fornecendo as funcionalidades, lá ficam as tools, as descrições, as skills, tudo que essa empresa quer
que o Cloud tem acesso, então basicamente isso é MCP e a meta lançou dia 29, basicamente o mundo do tráfego pago está desesperado para todo mundo entender como é que funciona, já vi alguns grandes players falando disso aqui e eu, na verdade zero choque que eles estão apenas raspando a superfície do que isso pode ser feito, porque você que está aqui nesse treinamento, além de conseguir fazer o que eles fazem, o que os grandes players fazem, a gente vai evoluir isso para
tornar isso uma agência 100% automática, sim, é isso que eu estou falando, a gente vai construir uma agência 100% automática, então se você quer fazer isso, continua aí nesse treinamento e vamos lá, então manda bala aqui, então temos aqui o anúncio que a meta fez, tudo bonitinho, para variar a documentação deles é muito
confusa, mas vocês adquirir o treinamento e eu já fiquei ontem mais de duas horas de madrugada estudando a documentação e vendo o que pode ser feito e batendo cabeça para identificar onde que o MCP deles ainda está engatinhando, então se der bug algumas coisas para vocês não tem problema, é normal porque eles estão ainda desenhando o MCP, mas aqui eu já fiz tudo o que dava para fazer para adiantar.
Então vamos lá, antes até da gente começar, eu queria falar de uma coisa aqui que provavelmente você deve ter adquirido, se não adquiriu você vai poder adquirir agora caso queira, que é o Cloud Code Bootstrap Pro, isso aqui nada mais é do que o meu sistema, a minha arquitetura que eu uso em todos os projetos que eu desenvolvo, empacotado, bonitinho para você conseguir executar seus projetos, então ele provavelmente foi oferecido para você como order bump, se você não adquiriu naquela hora você vai poder adquirir agora.
Bruno, para que isso serve? Isso aqui já vai, imagina que o Cloud Code quando você inicia um projeto ele começa burro, mais ou menos, ele não sabe nada do seu projeto, ele não sabe quais as skills, quais as técnicas, quais as habilidades, o que ele pode e não pode fazer, isso aqui é como se ele já começasse graduado em arquitetura de software.
Então o Cloud ele iniciou o projeto, ele já vai saber o que é DevSecOps, ele sabe arquitetura monolítica first, depois ele miga para microserviços se for o caso, ele sabe o que é DocsCode, ele sabe o que é um RDA, ele sabe tudo isso para construir o seu projeto de uma forma profissional e segura e escalável.
Então isso aí basicamente é um hack para você conseguir colocar no Cloud Code e ele pode ser adquirido.
Quando você adquirir, você recebe um e-mail como este aqui, aqui está a sua cópia, está um repositório privado e você simplesmente clica no download e pronto, você baixa ele.
Bruno, para que isso serve? É a arquitetura pronta para você utilizar.
E aí, antes da gente ir lá para o, de fato, conectar o MCP, para você ativar o seu projeto, eu vou primeiro, deixa eu ver como eu vou fazer isso, eu vou aqui em download e vou, aqui está o que a gente acabou de baixar.
Eu vou extrair, já vou jogar ele para onde a gente vai desenvolver, no arquivo C, beleza?
Aqui eu acho que eu já tinha feito alguns testes, mas não tem problema, vou selecionar a pasta e vou extrair.
Ok, então deixa eu ver onde que ele está.
Então ele está aqui, beleza?
E agora eu vou só trocar o nome dele para MCP, aliás, meta, agente, agente que, ads, só que na verdade eu vou trocar esse estreco aqui para underline e vou deixar tudo em minúsculo, por padrão, agents.
Vai, meta, ads, agents, melhor.
E ok, temos aqui o nosso projeto.
Agora, eu vou abrir o VS Code, num projeto sem nada, está aqui, e vou vir em File, depois Open Folder, C e Meta Ads Agents, selecionar Folder.
Aqui temos o projeto então.
Aí, isso aqui é o que você encontra quando você adquirir.
Ele já vem com estrutura de memória de agentes para o Cloud saber como que ele vai colocar memória em cada agente.
Ele já vem com esses três agentes aqui, Code Reviewer, Test Runner e Thread Modeler.
Temos comandos de deploy, hooks, que são aquelas tarefas, aquelas execuções que são feitas antes ou depois das ações do Cloud de forma automática.
Isso serve para você garantir a segurança do código, lembrar dele atualizar a documentação, evitar de vazar segredos do seu projeto dentro do seu código para você fazer um commit tranquilo.
Aqui temos Output Styles, para você, no caso ali, para ter um design mais legal em relação a documentos que ele for gerar.
Aqui temos as regras, então como que ele faz para criar um agente, qual que é a forma que ele vai codar, que é uma forma de codar clara, com comentários, nem muito nem menos, para você poder entender o que está sendo feito.
Aqui é o workflow, para quando você for fazer o commit, teste de segurança e também aqui como que ele executa esse teste.
Em skills temos bastante coisa, temos a forma dele fazer o commit para o GitHub automático, como que ele vai fazer para resolver problemas, skill de front-end, como que ele faz um design que não é aquele design tosco que qualquer vibe coder faz no design profissional, como que ele faz para revisar, como que ele vai rodar um scan de segurança para saber se nada ficou fora do escopo e se está seguro a sua aplicação.
Então, como que ele cria documentação de spec driving, outra aqui de design focado na usabilidade do usuário, então o design bonito aqui e aqui é focado na experiência do usuário, como que ele vai conseguir usar a sua plataforma, se está intuitiva, se está realmente usável, não só algo bonito que ninguém vai conseguir utilizar.
Vertical slice, que é a forma, é uma das, uns padrões de arquitetura, para ele conseguir sempre manter o mesmo padrão, settings já estruturado, todo aqui, na verdade aqui eu vou apagar esses comentários, o de vocês não vai ter esses comentários aqui, mas, settings totalmente estruturado, bonitinho aqui com informações, docs, para onde ele vai salvar cada coisa, enfim, já está tudo zero bala aqui para você conseguir utilizar.
E eu vou o Cloud MD, o nosso Cloud MD, que é fundamental, então ele já vem agnóstico, ou seja, você não importa qual ligode de programação, qual tecnologia, se você vai utilizar a Supa Base, se vai utilizar a AWS, se vai utilizar a Liversa, ou enfim, o Postgre direto, se vai utilizar o Google Cloud Platform, ele é agnóstico, ou seja, qualquer tecnologia que você for utilizar,
ele vai conseguir encaixar aqui, em todo o projeto de forma natural.
O git nor, que é muito importante, já com uma penca de arquivo aqui, para você não cometer o erro de comitar algum arquivo que seja sensível, então ele já vem todo bonitinho para você.
Beleza? Zero bala, isso aqui vale muito a pena, isso aqui é um adianto gigantesco, e eu praticamente estou nem de graça para vocês, só um valor imbólico, porque isso aqui já é um adianto gigante.
E fechou, beleza, apresento aqui para vocês esse projeto.
E aí agora, para a gente começar a desenvolver de fato, nós vamos abrir aqui o nosso terminal?
Não dessa vez, porque tem uma grande questão que pouca gente está entendendo como é que funciona.
O MCP da meta, embora ele esteja de fato ali, já está disponível, ele tem algumas particularidades.
Primeiro, ele não é oficial no sentido de ele não ter uma integração realmente nativa lá com o Cloud, você precisa criar um MCP personalizado, que a gente vai fazer isso aqui.
E ele depende, ele tem uma regra lá de... ele tem uma regra de cores, que ele só aceita o IP do próprio Cloud.
Então, se eu for tentar conectar aqui pelo meu terminal, ele vai com... ele vai como se fosse com a assinatura do meu computador, da minha máquina, da minha internet, do meu servidor ali que eu estou desenvolvendo.
E ele vai bloquear, vai falar, opa, você não tem permissão de fazer isso aqui.
Então, para resolver isso, a gente tem que usar o próprio Cloud.
O terminal do Cloud dentro lá do Cloud Desktop ou então pelo Cloud Chat, seja aí no navegador.
Então, vou fazer o seguinte, eu vou fechar esse projeto e vou abrir o Cloud no meu computador.
Aqui eu já estava na parte de MCP, só voltar para mostrar que eu tinha testado e desconectei para a gente ver.
Então, aqui temos o Cloud Desktop.
Show, então está aqui.
E o que nós vamos fazer aqui, na verdade, mostrar para você como faz esse download, vai fazer Cloud Download.
Você vai clicar aqui, Download for Windows, ele já vai baixar.
Caso contrário, baixa para Mac, enfim, tem todas as...
Aqui, Antropic, tem todas as opções que você consegue baixar o Cloud Desktop.
Zero bala.
Então, feito o download, você vai acessar aqui, vai fazer o seu login no Cloud.
E depois disso, você pode clicar tanto em chat como em code, tanto faz, onde você estiver.
Você vai clicar aqui em Customize.
Depois, você vai clicar em Connectors e aqui você vai adicionar um conector personalizado.
Aqui, você vai colocar meta, Ads, MCP, nome descritivo.
Aqui na URL, você vai colocar exatamente essa URL aqui, que eu já deixei separada.
Não precisa colocar nada avançado, está tudo certinho.
E vai, só conferir se não tem um espaço antes nem depois, que senão isso vai crachar.
E vou adicionar.
Feito isso, você vai clicar em Vincular.
Ele vai abrir direto o navegador.
Aqui eu já tinha feito a conexão, vou editar só para mostrar.
Você vai escolher todas as contas que você quer conectar ao MCP.
Então, usei essas três, vou clicar em Continuar.
Aqui, tenha certeza que está aparecendo que ele pode ter acesso ao catálogo de contas de anúncio, estatísticas, tudo mais.
E você vai clicar aqui em Salvar.
Depois disso, entendi.
E ele vai te direcionar de volta lá para o desktop.
Está aqui a nossa integração.
Para você não ficar aprovando toda hora, você pode clicar aqui nessa seta de vocês.
Provavelmente vai estar assim.
Você vai clicar em Sempre Permitir, porque aí fica mais rápido.
E aqui estão todas as coisas que o Cloud pode fazer.
Bora testar?
Vamos fazer o seguinte.
Isso aqui é o que todos os gurus aí que descobriu o IA ontem te mostram.
Mais ou menos.
Enfim, aqui eu vou acessar o Cloud normal.
Vou falar, Claudião, testa o MCP da meta.
Quais BMs, Business Manager, temos acesso?
Então, ele vai fazer isso.
Ainda não é o nosso projeto, tá?
Porque, como eu disse, a gente vai criar uma agência automática.
Está o MCP funcionando.
Está respondendo direitinho.
Aqui está o Paranama.
Temos 55 contas de anúncios distribuídas, 30 BMs distintas.
Ele está puxando aqui.
Show!
Legal, está funcionando.
E aí, o que a gente vai fazer agora, galera?
Vou fazer, na verdade, um teste inicial, porque para criar uma campanha, ele vai pedir uma série de informações.
Desde imagens, se vai ser tráfego, qual que vai ser.
Enfim, uma série de informações que ele vai pedir de você.
Imagens, como é que vai fazer.
Então, a gente vai fazer o seguinte.
Eu vou mostrar aqui como é que faz esse teste inicial.
Vou falar para ele mesmo.
Vou fazer um prompt.
Cláudio, vamos utilizar a conta do Potência Brasil.
Monte um prompt default, que é o padrão, para testarmos a criação de campanha de tráfego.
Use valores e configurações básicas para teste.
Crie a campanha em pause.
Use.
Vou anexar aqui um arquivo.
Use a imagem que anexei.
E use o destino como...
Deixa eu ver aqui.
HTTPS...
Dois pontos, barra, barra.
Aqui eu vou colocar a própria land.
Vou colocar meu site.
B2TEC, mais rápido, ponto.io.
Ok.
Qualquer informação que eu não dei, decida você, por default.
É para testar a criação de campanhas.
Deixa eu ver aqui.
Orçamento.
Vou colocar a vintão.
Aqui vou colocar a imagem.
Utilizar essa aqui.
E beleza.
Caso...
E beleza.
Vou falar para ele gerar o prompt.
E ele já criou aqui a campanha.
Ele teve algum problema com relação ao URL, por causa que ele disse que não tem...
O MCP não permite o apelote de imagem.
Provavelmente só o URL público.
Isso é fácil de resolver na nossa agência automática.
E vamos ver o que ele conseguiu criar aqui até agora.
Eu vou acessar a minha conta.
Então, beleza.
Criou.
Certo?
Bonitinho.
Aqui.
Zero bala.
Mas isso é o básico.
Isso é o que todo mundo aí está desesperado fazendo.
O que vamos fazer agora...
Ele disse ali da imagem que ele não conseguiu gerar, mas era previsto.
Então, o que eu vou fazer é o seguinte.
Eu vou copiar apenas essa conversa.
Para servir de background do nosso projeto.
Aqui, eu vou abrir agora a versão code.
Vou criar uma nova sessão.
O que é isso aqui?
Requer entrada, MCP, blá, blá, blá.
Então, aqui eu vou abrir um novo projeto, que vai ser...
Não sei se eu estou gritando aqui para vocês.
Mas eu vou abrir um novo projeto.
O arquivo C.
MetaAdsAgents.
Está zero bala.
Aquele que a gente baixou do...
Do Bootstrap, né?
Do Cloud Bootstrap.
E aqui eu vou falar...
Claudião.
Projeto.
Está virgem.
Só o Cloud Code Bootstrap.
Como você está?
Aqui, confiar no Workspace.
Então, suave chefia, só de boa.
Vi aqui que o seu projeto é realmente um esqueleto.
Barará, barará, barará.
Então, aí ele está falando para a linguagem, para definir a stack e tal, não sei o quê.
Agora eu vou falar para a gente começar a construir nossa agência.
Claudio, vamos criar uma agência de agentes gestores de tráfego usando o MCP da meta.
Ads.
Já testei e o MCP está funcionando.
Vamos...
Vou definir a stack aqui.
Stack.
Front, end e back end será TypeScript.
Colocar aqui.
Back end Python.
Apenas se for necessário para integração.
Mas acho que não é necessário.
Não é preciso.
Só para não ficar redundante.
Para não ficar, na verdade, enfim.
Então, definimos aqui front end e back end.
Em PROD, usaremos SUPABASE e VERSEL.
VERSEL usaremos como server e como cron de ações agendadas.
Tem a função lá.
Usaremos também upstash para cache.
Tudo free tire.
Significa que é de graça.
Para a gente não ter custo quando não precisa.
Ok.
Porém, nosso foco agora é testar...
Aliás, testar não.
É criar...
Processo de criação, monitoramento e edição de campanhas no meta-ads.
Será nossa agência de tráfego 100% automática.
Certo?
Será nossa agência 100% automática.
Eu vou colocar aqui conversa que tive em outra sessão.
Apenas de referência.
Pelo que entendi, a API, ou melhor, o MCP, não aceita imagem ou vídeo, né?
Ou vídeo sem ser link.
Aqui a gente pode colocar R2 Cloudflare ou SUPABASE, né?
Então, a gente tem que subir o objeto.
Se você não está acostumado, qualquer coisa que seja...
Pode ser até script, mas principalmente vídeo ou imagem, a gente chama de objeto.
Pode ser em ser link.
Ou SUPABASE para objetos.
Certo?
Monte o SpecDriven DVLOPMENT em formato de Step by Step, que é passo a passo.
Já temos integração com o MCP da meta.
Agora, precisamos definir e criar os scripts de criação de campanhas.
Chrome de monitoramento de performance.
Server para executar webhooks.
se possível, porque tem que ver se o MCP...
O API sim, tem, eu sei que tem, mas o MCP eu não sei.
E etc.
Deixo com você, meu velho.
Então, beleza.
Temos aqui o nosso Prompt inicial.
Cria os specs para a gente iniciar.
Eu estou acostumado aqui a utilizar os comandos de CLI, né?
UltraFim, que eu não sei exatamente se aqui ele vai aceitar, né?
Que eu prefiro utilizar lá no ID, que é o VS Code.
Deixa eu ver aqui se ele...
Ah, tá.
Modo de planejamento.
Você seta aqui meio que manual e extra-alto esforço máximo, que é o UltraFim.
Beleza?
Então, o UltraFim aqui não precisa.
Lá no VS Code você digita o UltraFim que ele funciona.
Barra plan também para ativar.
Então, vamos lá.
Já coloquei aqui e vamos ver a mágica do Cloud acontecer agora.
Então, galera, vou atualizar vocês aqui.
Eu dei uma cortada no vídeo para que a gente possa também ganhar tempo, né?
E eu vou...
Mas eu vou falar aqui o que aconteceu.
Cloud gerou o spec.
Falei para ele dar uns ajustes e tal, não sei o quê.
Mudei ali a forma, a estratégia para que o projeto inteiro funcione corretamente.
E eu já fiz alguns passos, né?
Que eu vou mostrar aqui a etapa final de...
Na verdade, eu acho que eu já até conectei.
Mas, enfim, eu vou mostrar aqui que para a gente seguir com esse projeto, a gente vai precisar de três coisas, na verdade.
O GitHub, né?
Que depois a gente vai criar o repositório.
Vamos precisar da Vercel, uma conta na Vercel.
A Vercel é um servidor e ele tem um free tire, né?
Que é um modo gratuito bem amplo.
Você pode ter lá e usar sem problema.
E também o Supabase, que é um banco de dados, tá?
Por que a gente precisa deles?
Porque a gente quer que a nossa funcionalidade seja 100% online.
Que os crons, quando eles forem acontecer, que eles ativem o agente sem depender da gente, né?
Então, nós vamos utilizar isso.
E para que a gente consiga, então, você precisa ter uma conta inicialmente lá no Supabase.
Aqui, basicamente, você vai só conectar o e-mail do seu gmail e você vai clicar em criar projeto.
Você vai colocar a sua organização.
Aqui eu já criei dois, que é o limite do base, do free, né?
Do grátis.
Mas você vai criar o seu projeto.
A configuração default não tem segredo.
Depois disso, você vai clicar nele aqui.
Ele vai aparecer aqui.
Quando você criar a primeira vez, vai ficar uns 5 minutos, máximo 10 minutos.
Ele vai ir instalando e configurando tudo.
Depois disso, para que você vai precisar de algumas informações, você vai clicar aqui em Connect.
E você vai copiar essas credenciais aqui.
E vai colar lá no seu Envy.
Depois, seu Envy, deixa eu mostrar, né?
Enfim.
Você vai abrir aqui, você vai abrir aqui o seu arquivo Envy.
E vai colar, você vai simplesmente copiar e colar.
Você pode colar aqui embaixo, tá?
Porque ele usa um formato diferente.
Mas, depois disso, então você vai copiar, vai vir aqui, colar.
Eu, obviamente, eu cortei aqui a credencial, né?
Para não aparecer.
E, depois disso, você vai...
Nós precisamos ainda pegar a Supabase URL.
Que, para você encontrar essa URL, que é essa aqui.
Então, você vai aqui, Project URL.
Vai voltar lá no seu Envy e vai colar aqui, beleza?
Depois, vamos precisar do Supabase Anon Key e Supabase Service Role.
Para a gente encontrar essas informações, nós vamos, aqui em API Keys, você vai trocar para esse Legacy.
Vai copiar a sua chave do Anon Public e vai colar aqui.
Depois, vai copiar essa chave aqui, que é secreta.
E vai colar aqui, aliás, aqui, certo?
Feito isso, fechou.
Depois, você vai iniciar uma nova sessão do Cloud Code e vai vir aqui.
Clicar em Connect, MCP e vai copiar essa URL aqui, tá?
Você vai voltar lá no Cloud e vai simplesmente colar na conversa.
Eu já fiz isso, tá?
Então, ele já vai falar que já fez.
Mas você vai fazer isso aqui e pronto.
Ele vai funcionar.
Então, ele falou, então, tá aqui.
Ele falou que já tinha conectado.
Fechou.
Depois de fazer essa configuração, vou fechar aqui e ver se a gente não vai fazer agora.
Eu vou, porque a gente precisa, enfim, ter praticamente tudo pronto lá para fazer o Deploy.
Deploy é você enviar para a produção.
Produção é para você deixar ele funcionando realmente, né?
Para ter acesso de clientes, etc.
E vamos voltar lá para o Cláudio.
E aqui eu vou abrir uma nova sessão justamente porque, legal, ele referenciou ele mesmo como
Claudião, é bom demais.
Mas, enfim, eu vou copiar a última conversa que eu tive com ele, porque ele criou um plano
para o próximo Cloud executar.
Porque quando você faz a conexão com o MCP do Supabase, a janela que você está conversando
com o Cláudio, ela precisa ser reaberta, porque é assim que funciona.
Então, naquela conversa não vai pegar ainda.
Então, eu vou clicar aqui em nova sessão, certo?
E vou colar, vou falar o seguinte, Claudião, estamos desenvolvendo nossa agência de agentes
de tráfego pago.
analise as memórias e aqui abaixo está um trecho da nossa última conversa.
Então, tive que iniciar uma nova sessão para você pegar o MCP do Supabase.
Faça os comandos via conexão do MCP do Supabase
ou, se não conseguir, use comandos bash.
que são comandos que ele vai conseguir utilizar fora do MCP, tá?
Usando o endpoint lá que a gente passou e a autenticação.
Aqui, vou deixar como máximo.
Aprovação automática, não precisa do plan mode, porque ele já fez, ele só vai seguir o plano.
E vou dar enter.
Só uma coisa aqui, eu estou usando, fazendo enquanto o Claudião está lá trabalhando, eu estou analisando outro projeto meu.
E como ele é o plano gratuito do Supabase, se você fica um tempo sem utilizar ele, ele meio que dorme, tá?
Então, eu estava reativando aqui, só de curiosidade.
Ah, ele está pedindo para autorizar o Supabase que...
Ah, nessa sim, enfim.
Ele está pedindo para autorizar, eu já tinha autorizado, mas sem problema.
Vou refazer aqui o que ele está pedindo.
Eu estou conectado na minha outra conta, que eu acabei de trocar.
Então, para isso, eu vou ter que refazer o login.
Enquanto ele está reavaliando aqui, vou relogar.
Agora sim, voltar lá no Claudião, autorizei, a autenticação foi um sucesso.
Então, agora ele está conseguindo, tá?
Ele já estava autenticado, eu acho que ele comeu bola, mas sem problema.
Agora está fluindo.
Enquanto isso, eu vou adiantar uma coisa aqui.
Vou fechar o arquivo de Ames.
E vou criar uma nova pasta chamada images, ou melhor, test-images.
Para a gente testar, vou copiar essas três aqui.
E show, ele está criando as tabelas, criou todas as tabelas lá no Superbase.
Está fazendo o smoke test.
Smoke test é basicamente como se fosse para saber se está funcionando.
É um termo de dev.
Ele faz um teste inicial sem consequência real, digamos assim.
Ele faz, ele ativa para saber se sai fumaça.
Para saber se vai pegar fogo quando a gente quiser.
Aproveitando, enquanto isso, eu vou criar o repositório.
Então, vamos lá no GitHub.
Vou criar um novo aqui.
Vou chamar de meta-ads-agents.
Melhor, theme, agents.
Vai ser privado.
Não vou colocar a descrição agora.
E create repository.
Maravilha.
Vamos voltar aqui.
Vou, deixa eu ver se...
Acho que tem já um MCP nativo.
Boa, ele está pedindo um negócio que eu tinha esquecido.
Então, ele quer...
Quiser aqui adiante, mande o PNG do logo, mais conteúdo do Envy Local.
Está maluco?
O cara é que nunca colhe o conteúdo do Envy dentro do seu projeto, tá?
Na conversa.
Peça para ele acessar o Envy.
Obviamente, verifique se você não tem...
Se você...
Claro, caso você queira isso, né?
O padrão é você não permitir que ele acesse.
Mas, caso você queira, você vai aqui no Cláudio, em ponto Cláudio, em Settings, coloco Ctrl F, Envy.
E aqui, ó, eu estou bloqueado dele acessar o Envy.
Eu vou tirar esse bloqueio.
Vamos ver o que mais tem aqui.
Permissions, beleza.
Vou salvar.
E agora ele pode acessar o Envy, tá?
Por isso que, provavelmente, ele pediu para colar, porque ele deve ter tentado ler e não conseguiu.
Eu vou fazer um outro esquema aqui.
Eu tinha criado o Test Images.
Eu vou...
Deixa eu verificar se ele criou alguma pasta disso.
Config...
Parararã...
Eu vou...
Vou criar aqui...
Em Test Images, eu vou...
Eu vou criar uma pasta chamada...
Ads Images.
E vou criar uma outra chamada...
Logo.
E vou criar mais uma...
Chamada...
Ou Sá.
Aqui...
Chamada de...
User Profile.
Beleza?
Vou colocar...
Aqui no logo.
Minuir isso aqui para eu passar cego.
Está muito grande esse logo aqui.
O logo eu vou colocar como...
Para não quero usar nesse caso.
Então, não vou precisar.
Aqui em Test Images.
Na verdade, nem vamos utilizar.
Vamos fazer o fluxo do...
O fluxo padrão, utilizando já o agente que vai criar as imagens.
Então, não vou usar isso aqui.
Ads Images, logo...
User Profile.
Só o User Profile que eu vou colocar.
Então, vou pegar essa imagem.
Vou salvar no banco.
No meu...
No download...
Sacola.
Colocar aqui...
Vamos abrir ele aqui novamente.
Beleza?
Vou pegar você e jogar para cá.
Show!
Agora, vou fechar isso.
Hum...
Tá.
Vou fazer um esquema aqui.
Barra Exit.
Ou melhor...
Vou iniciar uma nova sessão.
Aqui eu vou usar o comando barra resume.
Que não tem aqui.
No outro lá tem.
De contar, viu?
Talvez até saiba, mas eu não estou acostumado a usar esse terminal aqui.
Eu uso...
Aliás, esse dash board.
Eu uso geralmente direto pelo terminal.
Que aqui você tem um negócio chamado barra resume.
E quando você faz isso...
Aqui não vai aparecer porque não tem conversa nova, né?
Nesse projeto.
Eu estou fazendo tudo pelo desktop.
Mas, agora, se eu meter um WSL e Cloud...
Yes, use geral, MCP servers.
Tá.
E aqui eu fizer um barra resume.
Aí aparecem as conversas.
E tem essa aqui que eu tinha feito antes.
Voltando, eu volto na conversa.
Só que aqui eu acho que não sei fazer a um...
Pelo menos agora eu não conheço como fazer isso.
Inicialmente.
Vou pegar, então, isso aqui.
Nova.
Cloud.
Cloud.
Nossa última sessão foi.
Agora, eu liberei para você acesso ao .env.
Dito isso...
Manda bala.
E vou falar aqui...
Eu criei...
Deixa eu ver...
Eu criei um dir...
Com...
Com...
Foto de perfil do usuário.
Use...
Envie junto...
Do prompt...
Da IA...
Melhor chamar de agente do...
Agent...
Gerador de imagens.
Não vamos usar logo...
Nessa geração.
Site...
Destino...
Destino...
Será...
Será...
Aqui...
Vamos de max...
Jogar por...
Alto.
Não precisa tanto, ele só vai seguir...
E pronto.
Vamos ver se ele vai conseguir performar.
Dito isso...
Eu vou ver uma coisa na versão aqui.
Ah...
A gente estava falando do...
Do GitHub, né?
Eu vou...
Vincular...
O projeto aqui no git.
Vou aproveitar uma nova sessão...
E vou perguntar se ele consegue fazer via MCP.
Não...
Deixa eu ver se está bom.
É melhor fazer isso antes.
Ah...
Aproveitando essa deixa...
Vou mostrar aqui para vocês.
Aliás...
Talvez eu grave uma aula inicial sobre...
Configurações aqui, para a gente conseguir deixar ele pensando aqui.
Enquanto isso, eu vou clicar aqui em configurações.
Aliás...
Extensões...
Deixa eu ver se aqui eu consigo acessar.
Melhor eu voltar aqui para o "Customize".
Conectores...
Deixa eu ver se eu acho aqui do GitHub.
Eu vou vincular.
Que aí, a partir disso, eu consigo fazer...
Mandar ele fazer os comandos sem precisar.
Então, aqui...
Estou autorizando.
Eu ia fazendo a unha lá.
Mas, já que a gente já está aqui...
OpenDesk Top App.
Ele vinculou.
E beleza...
Integração no GitHub está feita.
Deixa eu voltar agora na nossa sessão.
Shell EnvyVar vazias.
Vou exportar em LINE.
Tarararã...
Preparar Ambiente.
Provavelmente ele estava puxando o Envy.local.
Que provavelmente no front-end, tá?
O front-end que a gente está criando.
Então, enquanto isso, eu vou falar para uma nova sessão.
Deixa eu ver se aqui tem o W, B...
Pô, tem.
Legal.
Então, com esse comando aqui, se for igual lá no terminal, eu posso falar para ele fazer
alguma coisa em paralelo.
Então, vou falar...
Cláudio.
E eu acabei de vincular o ItHubConnector.
Pode fazer os commits.
Meu chapa.
Deixa eu pegar aqui, que eu vou...
Só preciso pegar...
Mostrar para ele que o repositório é esse.
E, ah, se pegar tudo isso aqui já...
Que aí o Claudião...
Já manda a bala.
Então, ó, tá vendo?
Ele abriu como se fosse um chat em paralelo.
Ele vai verificar, tá?
Isso é porque lá naquele Cloud Bootstrap que eu criei, ele sempre dá que antes de fazer
qualquer commit, qualquer enviar para deploy, etc., ele faz uma verificação no Envy, no
Git Ignore e se tem algo que precisa ser editado por segurança antes de fazer o deploy.
Ele tá falando...
Enquanto a gente...
Consigo minimizar isso aqui...
Tá, deixa ele rodar.
Mas só ele tá fazendo scrapping agora.
Então, como é que funciona o nosso projeto aqui?
Ele...
Você dá um comando, né?
A gente vai deixar isso automatizado depois, mas você dá um comando para ele criar uma campanha,
ele pega o link, você só passa o link para ele, do seu produto, do seu site, enfim, da LinkPage.
Ele pega isso, usa uma ferramenta de scrapping, que ele raspa o site, todo o conteúdo dele,
pega isso, manda para um agente criador de imagem que usa a API da OpenAIMA G1,
que é sensacional para criar imagem de anúncio,
e ele retorna a imagem, passa para o próximo agente que vai pegar esse scrapping,
vai criar uma copy de anúncio, vai salvar,
depois passa para o próximo agente que vai pegar tudo isso, a copy, as imagens, a URL,
e vai criar a campanha e ativar lá no Facebook Ads.
Eu só não sei qual exatamente conta que ele vai utilizar.
Não lembro se eu setei alguma por default.
talvez eu tenha feito, mas é só para você entender o fluxo, tá?
Então, aqui, vou colocar...
Galera, eu vou gravar muita aula, porque é muito da hora isso aqui, velho.
Mas, enfim, depois eu vou gravar uma aula sobre isso.
Quando a gente vai falar de ecossistema de agentes e de tudo, né?
Enfim, nós temos dois cenários, o Workflow e temos Agents, tá?
Ambos são diferentes e eles, dependendo do cenário, você vai trabalhar com só um
ou, na maior parte dos casos, que eu recomendo é você usar os dois.
Quando você vai criar, utilizar agentes, você, geralmente, você quer...
Você tem alguns motivos para isso.
Quando você vai escolher os agentes.
Quando a entrada, o input de valor pode ser dinâmico.
Por exemplo, um prompt do usuário.
Pode digitar qualquer coisa ali.
E você quer que ele tenha esse gingado para saber lidar com essas informações.
Quando ele pode ser criativo.
Quando você precisa de uma ação ali que seja de linguagem natural.
Ele vai pegar aquilo, ele vai pensar, ele vai refletir.
E o Workflow é quando você tem exatamente um passo a passo detalhado.
E você precisa, obrigatoriamente, ter um input determinado.
O input é o texto que entra ou o conteúdo que entra.
E você precisa ter controle total sobre essas informações e controle total pela saída.
Então, aqui a gente está usando os dois.
Workflow, a gente está utilizando para que, no sentido de orquestração de agentes.
Então, o agente A, B, C, D, E é um Workflow.
É uma atividade ali que tem que ser feita de forma síncrona.
Aliás, síncrona não é...
É síncrona que fala que tem...
Porque o assíncrono é quando você faz várias coisas ao mesmo tempo.
Então, ele faz de forma síncrona, sequencial.
Deixa eu ver o que deu aqui.
Está dando...
Falhou.
Hit status commit chegar de final.
Se aparecer em...
Faz...
Deixa eu ver se eu bloqueio...
Faz ou...
Push.
Talvez seja aqui um erro no formato da API, tá?
Porque eu não passei para ele a documentação da API da OpenAI.
Mas, depois a gente verifica.
A ideia é, com as ferramentas que ele tem, lá naquele sistema que já vai...
Que já vai...
Aquele sistema do Cloud Code Bootstrap.
Ele já tem ferramentas de caso ele vai testar.
Olha lá, ele está editando aqui, ó.
Está vendo?
Ele está...
Ele identificou o erro.
Então, como é que funciona?
Já coloquei os scripts lá.
Ele faz a chamada de alguma API ou de alguma ação e retorna um erro.
Ao invés de falar para você, ó, ó, deu um erro.
O que ele faz?
Ele pega esse erro, ele analisa aquele erro, ele pesquisa a documentação se for necessário,
identifica que precisa de ajuste, faz o ajuste, testa de novo.
Se funcionar, ele continua.
Tá?
Então, ele mesmo faz esse looping de verificação.
Se acontecer, por exemplo, de, pô, realmente algo que está muito fora, a documentação está
errada, ele não consegue, aí ele tem...
Para ele não ficar eternamente, eternamente ali tentando e gastando token, ele tem um limite, se não me engano, acho que é 25 ou 30 ciclos de execução, de tentativa.
Tá?
E isso é só para uma medida de segurança.
Então, vamos ver aqui se ele conseguiu.
Eu acho que provavelmente eu tinha bloqueado.
Deixa eu ver.
É, está bloqueado.
Então, deixa eu ver o que temos aqui de bloqueio.
Vou tirar o git push.
Ah, tá.
Quero tirar tudo, tudo que for do git eu vou tirar.
No meu caso, tá?
De você, se você quiser, você pode manter.
Aliás, é o melhor prático.
Mas aqui eu quero deixar o processo toda hora e eu não ficar fazendo as coisas.
Então, eu vou fazer o seguinte, eu vou matar essa execução, porque
provavelmente essa alteração que eu fiz não pega nessa sessão.
Eu vou só copiar isso aqui.
Vou fechar.
Meteu um barra W novamente.
Espaço.
Comando.
E agora vamos ver se ele consegue.
Eu acho que ele está com alguma dificuldade aqui.
Deixa eu ver se aparece para nós.
Consertado.
Olha, ele consertou de novo.
Então, ele está naquele ciclo.
Se ele não conseguir, eu vou ver exatamente qual que é o erro e eu dito na unha.
Mas, geralmente, ele consegue.
Olha, agora ele conseguiu aqui no chat paralelo.
Vamos ver se vai conseguir.
Normalmente, esses erros de imagem é parâmetro.
Tem um formato muito específico para funcionar.
Está executando aí os comandos.
Está em execução.
Uma imagem, eu acho que foi.
Faz um grab para ver se tem alguma config bloqueando o seu acesso.
Caso contrário, testou MCP direto.
Ele está lendo as imagens para ver se funcionou.
Imagens excelentes.
Então, temos.
Então, deixa eu ver se ele salvou em...
Não, ele deve ter salvado ou direto no banco, ou em alguma subpassa que ele mesmo criou.
Tá, ele falou que ele consegue commit, mas não está conseguindo push.
Deixa eu ver aqui.
Ah, tá.
Já sei o que é.
Eu tirei o bloqueio, mas eu não adicionei aqui nos comandos liberados.
Vírgula.
Beleza, agora vai.
Vou matar esse chat de novo.
Vamos ver aqui o que o nosso Cloud Prime fez.
Cloud ad set bloqueado pelo permission system impose.
Só para confirmar.
Pelo que eu entendi é o seguinte.
Esse BTW está usando o mesmo cache dessa sessão.
Então, ele não vai funcionar.
Por causa disso que eu comentei.
Então, eu vou fazer o seguinte.
Eu vou fechar.
Eu vou abrir uma nova sessão.
Vou colar.
E agora é muito provável que ele vá conseguir.
Vamos voltar aqui só para ver.
Sim, campanha criada.
Em pause, sem spend, sem erro.
O gate só bloqueou o ad set por ação financeira live.
Então, só qual conta.
Em qual conta de anúncio criou?
Ah, ele falou aqui o ad set.
Acredito que seja essa aqui.
Então, temos um erro e vamos consertar.
Vou fazer o seguinte.
O que ele está fazendo aqui?
Ele tentou.
Não é que foi um erro.
Não, foi um erro de flow.
Ele tentou ativar a campanha e aí ele identificou o erro.
E logo em seguida, ele...
Ah, estava escrito aqui.
Não chamado.
Ele não criou mesmo.
Então, ele não criou o ads.
Agora, ele vai criar.
E ato seguinte, se ficar tudo certinho, a gente tira o bloqueio para que o fluxo funcione normal.
Bora, antes de comitar, subiu o chapa.
150 arquivos, projeto inteiro, não só o README.
Então, tararã, dois cleanups que eu recomendo para o próximo commit.
Não fiz agora para não inflar.
Entrou no commit.
É build artifact.
Deixa no gitignor.
Beleza.
Quer que eu abra um...
Manda bala.
Então, deixa ele fazer as coisas aí.
Funcionou.
Tá?
Então, se precisar ajustar, vocês já sabem como.
Beleza?
Ó, esses comandos aí.
Se vocês quiserem, eu colo esse...
Eu coloco esse material, né?
Que eu usei nesse...
Aliás, vai estar aí, né?
Eu vou deixar o projeto.
Esquece.
Então, beleza.
Sim, campanha.
Agora, ele está criando o anúncio.
Vamos aguardar.
Vamos ver agora.
Ele falou que executou.
Tá aqui.
Vamos abrir.
Ele criou.
E eu acho que ele criou.
Eu não gostei da imagem, mas não foi erro dele.
Isso foi erro da e a geração de imagem.
Eu acho que ele gerou utilizando...
Não utilizou...
Ele não utilizou a...
Exatamente o modelo que eu falei para ele usar.
Vamos confirmar.
Mas criou.
Certo?
Criou aqui com a prévia.
Do site.
Certinho.
Criou a imagem.
Essa cara é esquisita.
Ele criou.
Pelo que eu entendi, criou...
Deixa eu ver aqui como é que está a Stories.
Ele gerou uma imagem bem clean, né?
Ele está utilizando a conta, a página do que eu não queria.
Era para ter usado a minha, mas eu não especifiquei também.
Tá?
Então, eu vou depois trocar.
Vou falar para ele trocar isso aqui para ficar com a página correta.
Deixa eu pegar qual que é o ID da página.
Não vou conseguir copiar estreco, mas eu posso falar que a página do Brunobracaioli ele vai entender.
Então, vamos voltar aqui.
Pega para mim qual foi o modelo de LLM que você...
Ou melhor, que o script...
Ou melhor, que o script...
Não quero usar ele, né?
O script usou foi da UI ou foi o image...
Foi o gpt-image1.
Quase certeza que usou da UI.
Tá, então ele usou realmente o gpt-image1.
Agora, por que ficou esquisito?
Qual foi o prompt usado?
A gente tem que descer cap e saber onde é que foi o erro.
O scrapping do conteúdo do site foi enviado no prompt.
Cadê a copy?
Vamos ver.
Bom, ele conseguiu porque ele pegou aqui o valor do treinamento.
Nove sistemas.
Ele entendeu.
Tá bem...
Meio básica, mas ele entendeu.
Não diretamente, o script informou o prompt, mas eu mesmo redigi o texto à mão.
Eu desviei desse template.
Próximo do que fiz.
A imagem ficou coesa visualmente.
Bruno instrutor.
Tech Atmosphere.
Sugestão de fix para a próxima.
Ter um image prompt builder.
Subagents.
Concordo.
Precisamos melhorar o prompt.
E aí, galera?
Enfim, daí aqui, qual que é a ideia desse projeto?
Ele fez a criação.
Funcionou.
Funcionou, a gente vai lapidar isso aqui.
Só que a ideia é, eu vou lapidar com as minhas características, que eu quero.
Então, quando você for rodar, você tem que lapidar com as suas características.
Porque, por exemplo, eu vou falar para ele que quando eu colocar uma foto de pessoa, tem que ser exatamente o rosto que está ali.
Eu vou dar um exemplo de anúncio que eu criei para ele entender.
Então, a ideia é, você configura uma vez, depois deixa rodando.
Ele vai fazer o ciclo.
Mas, não adianta você configurar igual eu.
Então, é para você entender o processo.
Aí, aqui, deixa eu ver se eu já tenho um anúncio que, para a gente testar o Chrome.
Eu vou testar o Chrome e também as ações, acho que era isso, né?
Que era a proposta, era fazer o negócio.
Agora, as ações de Chrome.
E é, é o Chrome e fazer ele fazer o fluxo automaticamente, né?
Então, vou aqui, deixa eu ver que mais que a gente pode fazer, que a gente pode brincar.
E, mas eu vou fazer o seguinte, atualize o spec com o que fizemos até agora e crie um sub-spec de ajuste.
Troque page para...
Deixa eu ver se eu consigo puxar aqui para a gente ganhar tempo.
Porque eu tenho mais de uma conta conectada.
Então, vou falar para ele atualizar as informações que ele utilizou.
Conta do Instagram, use.
Então, vamos pegar aqui agora, páginas.
Ok.
Criar agente.
Melhor, vou chamar de sub-agent.
Que cria o, que cria prompt.
Baseado no scrapping do site.
Nesse caso, quero enviar para você uma imagem de exemplo.
E aí, vou colar a imagem.
Na verdade, não.
Na verdade, eu vou salvar a imagem no projeto diretamente.
Deixa eu ver se ele criou copywriter.
Legal.
Code review.
Ele criou, eu acredito que ele criou sub-agents meio que efêmero, né?
Então, deixa eu ver aqui, ó.
Ads image.
Só que eu vou chamar de, vou renomear para...
Traço example.
Porque aí fica óbvio.
Tudo que você for colocar tem que ser descritivo, tá?
Porque a IA é inteligente, mas ela não é vidente.
Então, beleza.
Coloquei aqui.
Eu vou ajustar, que isso aqui está meio esquisito.
Eu vou colocar ads1x1, que a IA vai entender que é a dimensão.
Aqui, ads19, essa aqui é 180x920, que são as dimensões.
E é essa?
O rename é o ads1910 por 1,80.
Se não me engano é isso.
Beleza?
É o contrário.
Então, largura primeiro, depois altura.
Show.
Então, eu vou falar que eu coloquei imagens aqui de exemplo.
Vou voltar para cá.
Para o agent prompt usar.
Eu vou chamar de agent image.
Melhor, agent image prompt.
Operator.
Se eu crê isso.
Ok.
E outro erro.
Ajustar outro erro.
Que foi o seguinte.
Subiu.
Subiram.
Apenas.
Só melhor, subiu.
Apenas.
A imagem.
Um x1.
Para o anúncio.
Ao invés.
O correto.
Era enviar.
Também.
A imagem.
Um x1.
O 0,80.
Para stories.
E a.
Para.
Para os outros.
Locais.
Sei lá.
Então, agora ele vai criar o spec para mim.
De ajuste.
Beleza.
Ato contínuo aqui.
Eu vou.
Deixa.
Ele vai mapear o que já existe.
Ele vai fazer os specs.
Enquanto ele está pensando lá.
Vou falar cloud.
Finalizamos.
A criação.
De campanhas.
De tráfego.
Eu vou avançar, tá?
Para a gente ganhar tempo.
Senão eu vou ficar uma aula gigantesca.
A campanha de tráfego.
Agora.
Quero que implemente.
O cron.
Mais.
Ações.
Mais scripts.
Melhor.
Sub-agent.
De edição de campanhas via emcp.
Edição de campanhas.
Deixa eu ver.
Sub-agents.
Sub-agents.
De análise de insights.
Que é o termo que a API usa.
De performance.
E o sub-agents.
De edição de campanhas.
Tudo.
Sempre.
Via.
MCP.
Da meta.
Aqui.
Bora.
Então deixa ele pensando aqui.
Volta nessa sessão.
Então ele está fazendo os ajustes.
Por que que eu iniciei uma nova sessão aqui.
Poderia utilizar.
Aquele comando.
Dele criar os próprios agentes.
Mas nesse momento.
Eu quis fazer dessa forma.
Mais de controle.
Então.
Ele vai.
Ele vai fazer.
Uma outra operação.
Que não tem.
Que não prejudica.
A outra.
Que ele estava fazendo.
Então para a gente ganhar tempo de desenvolvimento.
Eu já cheguei a fazer.
Cinco operações.
De.
Eu monitorando tudo.
Automaticamente.
Então.
Deixa eu ver.
Deixa eu confirmar.
Uma restrição arquitetural.
Crítica.
Isso muda completamente o desenho.
Deixa eu ver aqui.
O que ele está falando aí.
Agora sim.
Meu irmão.
Agora sim.
O que você pediu.
Chrome.
Mais análise.
Edição.
Tudo via MCP.
O que os ADRs dizem.
MCP.
Só funciona dentro do Cloud Code Session.
Ok.
Rodando.
Então o Chrome.
Mais subiante via MCP.
Colide com as três.
Três caminhos.
Escolhe um.
Um rar ADR.
Versa o Chrome.
Direta.
Grava o Insights.
Ameshot.
Via.
Execução.
Via.
Graphic.
Não.
Não quero.
Graphic API.
Por MCP.
Via Cloud Code.
Agendado.
Usar a Schedule.
Coloque o skill do próprio Cloud Code.
Para criar.
Funciona com a MVP nativa.
Mas existe Cloud Code aberto.
Rodando.
Tem que ser B.
A API.
Pois o MCP.
Só permite.
Via.
Origem.
Oficial.
Da Anthropic.
Certo.
E.
Mas eu vou fazer o seguinte.
Eu sei que existe uma.
Bom.
Em produção.
Vamos.
Usar.
MV.
Máquina virtual.
Versa.
Como se fosse.
Como se fosse.
Uma.
MV.
Máquina virtual.
E eu lembro.
Na verdade eu sei.
Que existe.
Uma.
Técnica.
Não lembro exatamente.
Qual que era o nome.
Barra.
Forma.
De.
Você.
Persistir.
Sessões.
Do.
Cloud Code.
De forma.
Otimizada.
Qual.
Qual era.
Essa forma.
Responda.
Antes.
De.
Partirmos.
Para.
Implementação.
A técnica que você está lembrando.
É provavelmente uma combinação de duas que se reforçam.
Cloud Code.
Resume.
Session.
Fixa.
Pode ser.
Cloud.
Alias.
Sprint.
Resume.
Está falando de sessões.
Prompt.
Caixa.
Estendido uma hora.
Em vez de cinco minutos.
Cash.
Por que isso?
Casa com o seu caso.
Chrome.
Analise performance.
A cada 15 minutos.
Pode.
Não precisa de 15 minutos.
Né meu amigo.
Pode ser a cada três dias.
Cash.
Reduz.
Número.
Lanteia.
Escritório.
Centro de cadastro.
Esse template.
Detalhe operacional.
Cloud CLI.
Precisa estar logada na máquina.
Token.
Subscription.
Não é API key.
Em VM RAM.
Em produção.
Isso é um ponto de fragilidade.
Login inspira.
E ninguém renova.
Mitigação.
Monitor.
De última execução.
Alerta.
Telegram.
E-mails.
Contra lá.
Duas vezes seguidas.
É isso que você lembra?
Ou tinha um motor técnico.
Tipo o Session ID.
Eu lembro que tinha um outro.
Não era exatamente isso que ele estava falando.
Mas.
Eu acredito.
Eu lembro.
Para eu achar esse.
Eu tinha estudado isso antes.
Deixa eu pensar.
O que a gente pode fazer aqui.
Data analysis.
Session.
Não tem problema.
Sim.
Eu acesso uma vez.
O sistema.
Podemos criar um front.
Não.
Eu acesso.
Uma vez.
A VM.
Via.
Podemos usar aqui.
Talvez.
SSH.
Outra forma.
Faço.
A conexão.
Para funcionar.
Para funcionar.
Precisaríamos.
Realmente.
Criar uma VM.
Como se fosse.
Como se fosse.
Como se fosse.
Com o.
Cloud Desk.
Top.
Inst.
Instalado.
Instalado.
Não é?
Que eu acho que seria isso.
O melhor programador é o brasileiro.
A gente é craque em fazer gambiarra.
Deixa eu confirmar isso aqui.
Que ele está falando.
Talvez tenha sido só um bug de ontem.
Isso aqui é de outro projeto meu.
Tá galera?
Não.
Eu pedi para o meu.
Enquanto eu estou gravando.
Eu estou rodando um outro.
Um outro sistema aqui.
E eu autorizei ele a fazer a conexão com o servidor.
Vai ser uma boa notícia para vocês isso aqui.
Deixa eu tirar isso aqui agora.
Já foi.
Eu vou pesquisar aqui.
Um negócio.
Deixa eu ver como é que está o status do MCP.
De novo.
Pô.
Está conectado cara.
Isso muda tudo.
Deixa eu ver aqui se ele está tentando utilizar o PlayHard para pegar esse código.
Se funcionar galera.
Ganhando.
Porque o que acontece?
Tinha um problema.
Que é a limitação da meta.
Do MCP da meta.
Obrigatoriamente ele pedia que você utilizasse o próprio servidor do Cloud.
Ou do da OpenAI para fazer a requisição.
Quando eu uso aqui a minha máquina.
Eu estou utilizando.
Deixa eu ver aqui.
Se ele conseguir listar as tools e as contas disponíveis.
Ele então funciona o MCP.
Então como eu estava falando.
Quando você utiliza aqui.
Você faz uma requisição.
Ele vai utilizar a minha máquina.
Ele vai utilizar.
Estava rodando local aqui na minha máquina.
Então a meta estava bloqueando.
E dizendo que não poderia.
Ele conseguiu hein.
Eu a puta.
Eu acho que vai.
Vai simplificar muito o projeto.
Nossa.
Se isso funcionar vai simplificar muito o projeto.
Vai ficar melhor ainda.
Ele conseguiu.
Hum.
Ele conseguiu.
Hum.
Posso até largar lá.
Posso seguir daqui galera.
Vou até largar isso aqui.
Não preciso mais.
Mas provavelmente a conexão via MCP inicial.
Precisa ser feita por aqui.
Porque quando eu tinha tentado de tudo ontem.
Não funcionava de nenhum.
Porque até duas da manhã.
Conectando MCP via o CLI.
Não dava.
Então agora é o seguinte.
Eu só vou finalizar isso aqui.
De qualquer forma.
A gente vai precisar ativar um agente via MCP.
Então acho que eu entendi o que ele está querendo dizer.
Certo.
Então.
O Chrome.
Ativaria o Cloud.
CLI.
Então é isso.
Vai funcionar.
Galera.
É provável.
Esse projeto aqui.
Eu vou analisar ele depois com calma.
Porque eu vou otimizar.
Eu vou ver se eu consigo otimizar tudo.
Mas não vai dar para eu gravar hoje.
E se liberar para vocês.
Então.
Provavelmente vai ter uma versão 2.
Desse projeto para vocês.
Ele perguntou sobre duas.
Tanto faz.
Para o nosso objetivo.
Vou falar para ele.
Usar.
Usa.
A.
Opção.
Mais viável.
E.
Profissional.
Otimizada.
Para esse.
Esse.
Caso.
Manda bala.
Lembra.
Estão.
Vamos.
Que vamos usar o versão.
Maluco.
Que vai rodar o Chrome a cada 15 minutos.
Então.
É isso galera.
Estou mostrando aqui o desenvolvimento.
Eu vou agora.
Ainda para a gente finalizar essa aula.
Porque eu vou ajustar.
Mas vai funcionar o Chrome.
Para a gente finalizar essa aula.
Que está gigantesca.
Eu vou só conectar.
Esse projeto aqui.
Na verdade eu preciso.
Vincular ela na Verso.
Então eu vou mostrar agora.
Ok.
A gente fecha essa aula.
E depois fica o projeto pronto.
Você vai fazer o seguinte.
Você vai criar uma conta na Verso.
Ou Vercell.
Sei lá.
Eu falo Verso.
Vamos ver aqui onde é que está.
Aqui é o outro projeto que eu estou rodando.
Que é a minha área de membros.
Isso aqui é normal.
Não tem nem de page ainda.
Então eu vou fazer o seguinte.
Eu vou.
Criar um novo projeto.
Aqui new.
Eu vou chamar esse projeto de.
Meta ads.
Agent.
Theme.
Vou fazer aqui.
Aliás.
Eu vou importar.
Do meu repositório.
Eu preciso.
Eu preciso adicionar esse repositório.
Que ele.
Eu seleciono.
Eu nunca dou permissão para todos.
Eu seleciono.
Então eu venho aqui.
E vou selecionar o repo.
Aqui.
Meta ads agents.
Save.
Ok.
Agora aparece.
Aqui.
Import.
Beleza.
Aí você vai vincular o seu repo.
Aqui se eu não me engano.
Aqui se eu não me engano ele já pega automático.
Que não precisa mexer.
Aqui também.
Acho que não precisa.
As variáveis.
Precisa.
Tá.
Então eu vou.
Eu não vou mostrar meu envi para vocês.
Não sou maluco.
Mas.
Basicamente.
Você vai copiar inteiro o seu arquivo de envi.
Vai colar aqui.
Ele vai fazer magicamente.
Já adicionar tudo para você.
Então.
Vou pegar aqui.
E vou cortar essa parte.
Só resumindo.
Você vai fazer o seguinte.
Você vai só.
Pegar todas as suas variáveis.
Só que no seu arquivo envi real.
Não esse de exemplo.
E vai colar lá.
Então aqui ó.
Posso mostrar.
Copiei.
Colei aqui.
Já está funcionando.
Aqui é importante.
Ó.
Já marcar.
Você tem que marcar as credenciais que são sigilosas.
Com escadeadinho.
Que aí ele fica protegido.
Aqui upstash ainda não coloquei.
Tá.
Então não vai ter por enquanto.
Vou minimizar.
Minimizar.
Aliás tirar né.
Depois eu adiciono.
Quando eu colocar.
E vou colocar aqui em deploy.
Então ele vai construir o nosso projeto.
Se tiver tudo ok.
Ele vai te avisar.
Enquanto isso.
Aqui ele está criando o cron.
Que basicamente é a mesma coisa do processo de criação.
Só que a diferença é que ele vai receber o insight.
Então vai ter uma agente que vai ativar o MCP.
Para obter os dados.
De performance.
E ele vai falar assim.
Ah pô.
Tá o CTR 3.
É bom.
Mantém.
Faz 3 dias.
A gente pode aumentar o...
A gente pode aumentar o orçamento em 30%.
Então você vai definir regras.
Baseado na sua metodologia.
Tá.
Eu tenho a minha.
Mas geralmente o padrão é se aumenta máximo 30% ali.
E baseado nas métricas.
O padrão.
Sei lá.
Eu não lembro.
Acho que é CPC abaixo de 0.5.
E CTR acima de 2.5.
Tá ok.
Então você coloca essas regras.
Ou fala.
Cláudia.
Baseada nas melhores práticas de mercado.
Que ele com certeza sabe.
Melhor que todo gestor.
E aí pronto.
Deixa eu ver o que ele está fazendo aqui.
Enfim.
Ele vai testar.
Ele vai identificar o erro.
E vai ele mesmo consertar.
Então.
Beleza.
A gente.
Vamos aguardar ele funcionar.
E depois.
Eu vou.
Deixar o projeto pronto aí para vocês.
Caso necessário.
Eu vou tomar outra aula.
Falando de alguma atualização.
Caso eu ache que seja relevante.
Então é isso.
Espero que tenham gostado.
Fiquem com Deus.
E até a próxima.
