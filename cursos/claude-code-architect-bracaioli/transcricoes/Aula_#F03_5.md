---
tipo: transcricao-aula
curso: Claude Code Architect
especialista: Bruno Bracaioli
modulo: "02. Gravações de Calls e Lives"
tag: "#F03"
message_id: 5
duracao_minutos: 78.5
tamanho_mb: 356.93
atualizado: 2026-10-19
---

# #F03 02. Aulão Claude Code Foundations

- **Curso:** [[cursos/claude-code-architect-bracaioli/CURSO|Claude Code Architect (Bruno Bracaioli)]]
- **Módulo:** `02. Gravações de Calls e Lives`
- **Duração:** `78.5 min` | **Tamanho do Arquivo Original:** `356.93 MB`
- **Cérebro de Referência:** [[cerebros_referencias/Bruno_Bracaioli/PERFIL_E_FRAMEWORKS|Dossiê Bruno Bracaioli]]
- **Voltar ao Índice:** [[cursos/claude-code-architect-bracaioli/00_INDICE_CLAUDE_CODE_ARCHITECT|Índice de Aulas]]

---

## ⏱️ Transcrição Detalhada com Carimbos de Tempo

[00:00 - 00:01] Estava te esperando
[00:01 - 00:11] Então vamos lá galera, deixa eu compartilhar minha tela aqui
[00:11 - 00:18] Vocês estão vendo?
[00:30 - 00:43] Então vamos embora
[00:43 - 00:50] Então a ideia galera dessa nossa cal
[00:50 - 00:54] É justamente da gente bater os pontos que muitas das vezes
[00:54 - 00:57] Talvez possa passar batido
[00:57 - 01:02] Mas que atrapalha da gente conseguir de fato ter conteúdos avançados
[01:02 - 01:05] Da gente conseguir de fato
[01:05 - 01:12] Pô, sei lá, começar a criar a própria skill de forma mais otimizada
[01:12 - 01:16] Entender os comandos básicos, entender a diferença terminal
[01:16 - 01:17] Eu acho também que um
[01:17 - 01:20] Assim, pensando no ponto de vista iniciante
[01:20 - 01:24] Muita gente confunde bastante o que é o Cloud Code
[01:24 - 01:27] O que é a Cloud API e o Cloud Chat
[01:27 - 01:29] No sentido de que
[01:29 - 01:32] Às vezes a pessoa pensa que vai
[01:32 - 01:34] Ah, sei lá, vou criar uma solução
[01:34 - 01:36] E a...
[01:36 - 01:38] Ah, o que você usa de...
[01:38 - 01:39] Ah, eu uso o Cloud Code
[01:39 - 01:40] Mas não é que...
[01:40 - 01:42] Ele não usa o Cloud Code na solução
[01:42 - 01:44] Ele usou o Cloud Code para desenvolver a solução
[01:44 - 01:50] E aí, no caso, o que ele usa de fato é uma API da Antropica
[01:50 - 01:51] Ou a API da OpenAI
[01:51 - 01:53] Ou a API de qualquer outra IA
[01:53 - 01:54] Às vezes as três juntas
[01:54 - 01:56] Como geralmente eu faço
[01:56 - 01:58] Coloca elas em cascata, né?
[01:58 - 02:01] Se eu quero uma operação que é mais trabalhosa
[02:01 - 02:02] Que é mais densa
[02:02 - 02:05] Eu coloco o Opus para raciocínio
[02:05 - 02:09] Se a API não estiver funcionando
[02:09 - 02:10] Vai para o Sonnet
[02:10 - 02:12] Se a Antropica inteira não está funcionando
[02:12 - 02:13] Vai para a OpenAI
[02:13 - 02:13] Vai para o Gemini
[02:13 - 02:15] Enfim, você cria um...
[02:15 - 02:17] O que a gente chama de LLM Router
[02:17 - 02:22] Que ela vai baseado ali na dificuldade
[02:22 - 02:24] Ou, enfim, nos critérios que você definir
[02:24 - 02:28] Ele vai usar aquele modelo que você colocar
[02:28 - 02:30] Mas, para a gente chegar nesse nível
[02:30 - 02:33] Da gente entender isso de fato
[02:33 - 02:35] A gente precisa entender a base, né?
[02:36 - 02:39] E aí, esse conteúdo aqui
[02:39 - 02:40] Ele está marcando duas horas
[02:40 - 02:43] Da gente conseguir ver tudo
[02:43 - 02:46] Deixa eu autorizar aqui
[02:46 - 02:51] Da gente conseguir ver tudo
[02:51 - 02:52] Mas depende
[02:52 - 02:54] Talvez seja mais, talvez seja menos
[02:54 - 02:55] Então, vamos lá
[02:55 - 02:58] Vamos ver também das dúvidas que podem surgir aí
[02:58 - 03:01] Então, aqui
[03:01 - 03:04] Aulão definitivo para entender Cloud Code
[03:04 - 03:06] Sem precisar ser programador
[03:06 - 03:08] Então, a ideia é de fato ser iniciante
[03:08 - 03:09] Evitar termos técnicos
[03:09 - 03:10] E usar analogias
[03:10 - 03:12] Para a gente entender alguns conceitos
[03:12 - 03:15] Então, deixa eu ver aqui
[03:15 - 03:29] Esse treco aqui está congelado
[03:29 - 03:30] Ah, tá
[03:30 - 03:36] Vocês ainda estão vendo tudo, né?
[03:39 - 03:40] Vocês ainda estão vendo minha tela?
[03:41 - 03:41] Beleza
[03:41 - 03:44] Então, essa
[03:44 - 03:50] Compartilhar com esse guia
[03:50 - 03:51] Já sei que eu estou usando
[03:51 - 04:00] Vocês sumiram, né?
[04:00 - 04:03] Vou colocar aqui para compartilhar a janela inteira
[04:03 - 04:04] Senão ele vai ficar me travando aqui
[04:04 - 04:11] Pronto
[04:11 - 04:14] Então, essa obviamente sou eu
[04:14 - 04:17] É que eu preparei essa apresentação
[04:17 - 04:19] Já pensando em possivelmente
[04:19 - 04:22] Iniciar o que o pessoal chama de lançamento pago
[04:22 - 04:24] Semanal a cada 15 dias
[04:24 - 04:27] Então, como eu sei que a galera é iniciante
[04:27 - 04:28] A maior parte
[04:28 - 04:30] Aqui eu já aproveitei
[04:30 - 04:32] E já mandei uma bala só
[04:32 - 04:34] Então, aqui
[04:34 - 04:36] Você está no lugar certo
[04:36 - 04:37] Se você não é programador
[04:37 - 04:38] Por que isso?
[04:38 - 04:41] O programador também ele conseguiria
[04:41 - 04:42] Mas, infelizmente
[04:42 - 04:44] Alguns programadores
[04:44 - 04:45] Têm uma resistência
[04:45 - 04:48] A conseguir utilizar a IA
[04:48 - 04:50] Então, no sentido de que
[04:50 - 04:52] O cara se acostuma a vida inteira
[04:52 - 04:52] A fazer um processo
[04:52 - 04:54] Pô, para mudar é difícil
[04:54 - 04:55] Mas, o que
[04:55 - 04:57] A vantagem do não programador é
[04:57 - 04:58] Ele tem a mente
[04:58 - 05:00] Livre
[05:00 - 05:01] Para conseguir preencher
[05:01 - 05:03] Com uma metodologia
[05:03 - 05:04] De desenvolvimento agêntico
[05:04 - 05:05] Talvez seja mais
[05:05 - 05:08] O programador talvez tenha alguma vantagem
[05:08 - 05:10] Porque ele entende o código lá
[05:10 - 05:11] E o que está acontecendo
[05:11 - 05:12] E na hora de você autorizar ali
[05:12 - 05:13] O que a IA vai fazer
[05:13 - 05:14] Isso é bom
[05:14 - 05:17] Mas, para o não programador
[05:17 - 05:19] Ele conseguir entender os conceitos
[05:19 - 05:23] Talvez ele consiga ter alguma vantagem
[05:23 - 05:25] No sentido do desenvolvimento agêntico
[05:25 - 05:27] Se ele aprender bem os fundamentos
[05:27 - 05:28] Que a gente vai falar
[05:28 - 05:30] Que é depois que será
[05:30 - 05:32] O bom spec drive
[05:32 - 05:34] Você conseguir entender
[05:34 - 05:35] O que a IA vai fazer
[05:35 - 05:36] Como ela vai fazer
[05:36 - 05:39] E o aprender a criar
[05:39 - 05:40] Configurar certinho
[05:40 - 05:42] Senão, você acaba criando
[05:42 - 05:44] Uma bomba
[05:44 - 05:45] Então, uma hora
[05:45 - 05:46] Aquele negócio vai explodir
[05:46 - 05:47] Na tua cara
[05:47 - 05:49] E, para a gente evitar isso
[05:49 - 05:51] Os conceitos fundamentais
[05:51 - 05:52] Têm que estar ali
[05:52 - 05:53] Então
[05:53 - 05:56] Vai, considerando que ninguém aqui
[05:56 - 05:56] É programador
[05:56 - 05:59] Você já ouviu falar
[05:59 - 05:59] Do Cloud Code
[05:59 - 06:00] A galera está desenvolvendo
[06:00 - 06:01] O cara aposta lá
[06:01 - 06:02] Um negócio incrível
[06:02 - 06:03] E fala
[06:03 - 06:04] Ah, é muito fácil
[06:04 - 06:05] Só usar o Cloud Code
[06:05 - 06:07] Então, esse conteúdo aqui
[06:07 - 06:09] Ele é focado para empreendedor
[06:09 - 06:09] Criador
[06:09 - 06:10] De
[06:10 - 06:12] Empreendedores de forma geral
[06:12 - 06:13] Que quer criar uma solução
[06:13 - 06:14] Para a própria empresa
[06:14 - 06:15] Ou abrir uma startup
[06:15 - 06:16] Ou, enfim
[06:16 - 06:17] Desenvolver um SaaS
[06:17 - 06:19] Profissional de marketing
[06:19 - 06:21] Que quer realizar uma automação
[06:21 - 06:24] Que quer criar um fluxo de automação
[06:24 - 06:27] De lá do Instagram
[06:27 - 06:29] Ou então de campanhas do Facebook
[06:29 - 06:30] Google Ads
[06:30 - 06:32] E um gestor técnico
[06:32 - 06:34] Que lidera uma equipe de tecnologia
[06:34 - 06:36] E esse cara talvez
[06:36 - 06:38] Tenha um pouco mais de vantagem
[06:38 - 06:39] Se o cara tiver uma formação ali
[06:39 - 06:40] De arquiteto
[06:40 - 06:40] Ele já
[06:40 - 06:42] Ele entende os conceitos
[06:42 - 06:42] E, enfim
[06:42 - 06:44] Basicamente o Cloud
[06:44 - 06:44] Na sua mão
[06:44 - 06:46] Ele vira uma equipe inteira
[06:46 - 06:48] De programadores geniais
[06:48 - 06:49] Tá?
[06:49 - 06:49] Então
[06:49 - 06:51] Enxergar o Cloud como isso
[06:51 - 06:51] Ele é um gênio
[06:51 - 06:53] Só que você tem que dar um norte
[06:53 - 06:55] Senão ele faz besteira
[06:55 - 06:56] Assim como qualquer
[06:56 - 06:58] Programador normal
[06:58 - 07:00] Então, vamos lá
[07:00 - 07:01] No final
[07:01 - 07:04] Você sabe
[07:04 - 07:04] Tá?
[07:04 - 07:06] Tô ainda olhando aqui
[07:06 - 07:07] Essa coisa aqui
[07:07 - 07:09] Deixa eu jogar vocês pra cá
[07:09 - 07:10] Então
[07:10 - 07:11] A diferença
[07:11 - 07:12] A gente vai aprender
[07:12 - 07:13] No final disso
[07:13 - 07:15] A diferença do Cloud AI
[07:15 - 07:15] Cloud API
[07:15 - 07:16] Cloud Code
[07:16 - 07:17] Onde cada um entra
[07:17 - 07:19] Se a gente usa só ele
[07:19 - 07:21] Só um e deixa de usar outro
[07:21 - 07:22] Enfim
[07:22 - 07:23] Vocabulário técnico
[07:23 - 07:24] A gente vai entender
[07:24 - 07:25] Sub-agents
[07:25 - 07:26] Skills
[07:26 - 07:26] Hooks
[07:26 - 07:27] MCP
[07:27 - 07:27] Cloud
[07:27 - 07:29] Tudo em detalhe
[07:29 - 07:30] Vamos falar também
[07:30 - 07:31] Um negócio que muita gente
[07:31 - 07:33] Surge dúvida
[07:33 - 07:33] Quando a gente vai colocar
[07:33 - 07:34] Tools
[07:34 - 07:35] Que a gente coloca lá
[07:35 - 07:36] Glob
[07:36 - 07:37] Dash
[07:37 - 07:38] Coloca
[07:38 - 07:40] Read
[07:40 - 07:41] Write
[07:41 - 07:42] Enfim
[07:42 - 07:43] São essas
[07:43 - 07:44] Tools
[07:44 - 07:44] Nativas
[07:44 - 07:45] Lá que a gente coloca
[07:45 - 07:46] Pra
[07:46 - 07:48] Que dá permissão
[07:48 - 07:48] Pro agente
[07:48 - 07:49] Ou pra skill
[07:49 - 07:50] Vamos também falar
[07:50 - 07:51] Vamos falar do modelo
[07:51 - 07:53] Mental de arquitetura
[07:53 - 07:54] Casos reais
[07:54 - 07:55] Que eu utilizo
[07:55 - 07:56] Cloud Code
[07:56 - 07:58] E o Roadmap
[07:58 - 07:59] Pra
[07:59 - 08:00] Isso aí é mais
[08:00 - 08:00] Pro
[08:00 - 08:01] De lá de pitch
[08:01 - 08:02] De venda
[08:02 - 08:02] Então não vai entrar
[08:02 - 08:03] No nosso caso
[08:03 - 08:05] Então
[08:05 - 08:05] Aqui
[08:05 - 08:07] 90%
[08:07 - 08:08] 90% das pessoas
[08:08 - 08:09] Não programadoras
[08:09 - 08:10] Confundem
[08:10 - 08:10] Essa parte
[08:10 - 08:11] Talvez até
[08:11 - 08:12] Alguns programadores
[08:12 - 08:13] Então
[08:13 - 08:14] Cloud Code
[08:14 - 08:15] É diferente de
[08:15 - 08:16] Agente de IA
[08:16 - 08:18] No sentido comum
[08:18 - 08:19] Que as pessoas usam
[08:19 - 08:20] O Cloud
[08:20 - 08:21] E IA
[08:21 - 08:22] Se alguém tiver
[08:22 - 08:23] Qualquer dúvida
[08:23 - 08:24] Me dá um berro
[08:24 - 08:25] Porque eu não consigo
[08:25 - 08:26] Ver vocês
[08:26 - 08:27] Porque eu minimizei
[08:27 - 08:28] Aqui a telinha
[08:28 - 08:28] Tá
[08:28 - 08:30] Então
[08:30 - 08:31] Fala eu
[08:31 - 08:31] Manda
[08:31 - 08:32] Deixa eu falar um negócio
[08:32 - 08:33] Quero tirar uma dúvida
[08:33 - 08:35] Enfim
[08:35 - 08:35] Então
[08:35 - 08:36] Vamos lá
[08:36 - 08:39] Pode falar
[08:39 - 08:40] Levantou a mão
[08:40 - 08:40] Só pra mostrar
[08:40 - 08:41] Que dá pra levantar a mão
[08:41 - 08:42] Ou vai falar alguma coisa
[08:42 - 08:43] É isso aí
[08:43 - 08:45] Só pra levantar a mão
[08:45 - 08:46] Pode puxar esse trem
[08:46 - 08:47] Tá tapando a tela
[08:47 - 08:48] Fecha ele
[08:48 - 08:49] Ah é
[08:49 - 08:50] Vocês estão vendo minha tela
[08:50 - 08:51] Esqueci
[08:51 - 08:52] Achei que era só
[08:52 - 08:52] Apreciar pra mim
[08:52 - 08:53] Esse negócio
[08:53 - 08:57] Então
[08:57 - 08:59] Beleza
[08:59 - 08:59] Vamos lá
[08:59 - 09:01] A Antropic
[09:01 - 09:02] Ela tem três
[09:02 - 09:03] Principais produtos
[09:03 - 09:03] Por que
[09:03 - 09:04] Três principais
[09:04 - 09:05] Porque tem uma penca
[09:05 - 09:07] Tem Cloud for Excel
[09:07 - 09:08] Cloud for Chrome
[09:08 - 09:09] Que é pra você usar
[09:09 - 09:09] Na extensão do Chrome
[09:09 - 09:11] Powerpoint
[09:11 - 09:11] Praticamente
[09:11 - 09:13] Tudo que a
[09:13 - 09:14] Microsoft tem
[09:14 - 09:15] A Antropic
[09:15 - 09:17] Ela tem uma solução
[09:17 - 09:17] Então
[09:17 - 09:18] Tem pra Slack
[09:18 - 09:19] Também
[09:19 - 09:20] Que é uma função ali
[09:20 - 09:21] De conversa
[09:21 - 09:22] Entre pra empresa
[09:22 - 09:24] Tem uma série
[09:24 - 09:25] Tem o Cloud Design
[09:25 - 09:25] Agora
[09:25 - 09:26] Que tá muito top
[09:26 - 09:26] Que inclusive
[09:26 - 09:27] Foi onde eu fiz
[09:27 - 09:28] Essa apresentação
[09:28 - 09:29] Então vocês estão vendo
[09:29 - 09:29] Aqui na abinha
[09:29 - 09:30] O Cloud Design
[09:30 - 09:32] Muito bom
[09:32 - 09:33] Pra fazer site
[09:33 - 09:34] Pra fazer
[09:34 - 09:35] Apresentações
[09:35 - 09:36] Qualquer coisa
[09:36 - 09:37] Que envolva design
[09:37 - 09:38] Então
[09:38 - 09:39] Cloud AI
[09:39 - 09:40] Que é o principal
[09:40 - 09:40] Que é o core
[09:40 - 09:41] Foi o início
[09:41 - 09:42] Lá com o Char de EPT
[09:42 - 09:43] Então
[09:43 - 09:44] É onde você
[09:44 - 09:45] Conversa com a AI
[09:45 - 09:46] Você gera ali
[09:46 - 09:47] Textos
[09:47 - 09:48] Você vai trocar ideia
[09:48 - 09:49] Ela te responde
[09:49 - 09:50] E é a base
[09:50 - 09:51] De todo
[09:51 - 09:52] De toda a LLM
[09:52 - 09:53] Large Language Model
[09:53 - 09:54] Ok
[09:54 - 09:55] Então
[09:55 - 09:56] Só pra vocês
[09:56 - 09:57] Uma curiosidade
[09:57 - 09:58] Quando
[09:58 - 09:59] A gente
[09:59 - 09:59] Quando
[09:59 - 10:01] Você manda uma imagem
[10:01 - 10:02] Pro Cloud
[10:02 - 10:04] Ele não vê a imagem
[10:04 - 10:04] Tá
[10:04 - 10:05] Ou pra qualquer AI
[10:05 - 10:06] Ele não vê
[10:06 - 10:08] O que acontece ali na frente
[10:08 - 10:09] É que aquela imagem
[10:09 - 10:11] É convertida
[10:11 - 10:11] Enfim
[10:11 - 10:12] Tem várias opções
[10:12 - 10:13] Base
[10:13 - 10:15] Base64
[10:15 - 10:15] Se não me engano
[10:15 - 10:17] Ou outras
[10:17 - 10:19] Outras linguagens
[10:19 - 10:20] Que viram texto
[10:20 - 10:21] E o texto em si
[10:21 - 10:22] É mandado pro Cloud
[10:22 - 10:23] Então
[10:23 - 10:24] Os modelos
[10:24 - 10:25] De
[10:25 - 10:26] As LLMs
[10:26 - 10:28] Elas só entendem texto
[10:28 - 10:29] Tanto na saída
[10:29 - 10:29] Quanto na entrada
[10:29 - 10:30] Ok
[10:30 - 10:31] Então
[10:31 - 10:32] O que criou-se
[10:32 - 10:34] É camadas de abstração
[10:34 - 10:35] Na frente
[10:35 - 10:36] Que
[10:36 - 10:37] Traduzem
[10:37 - 10:38] O que você quer enviar
[10:38 - 10:39] PDF
[10:39 - 10:39] Documento
[10:39 - 10:40] Enfim
[10:40 - 10:41] Pra IA
[10:41 - 10:42] Conseguir entender
[10:42 - 10:43] Só a curiosidade
[10:43 - 10:44] Ela só se comer
[10:44 - 10:45] E convir a texto
[10:45 - 10:47] Então
[10:47 - 10:47] Cloud AI
[10:47 - 10:49] Funciona
[10:49 - 10:50] No navegador
[10:50 - 10:51] Em app
[10:51 - 10:52] Se você baixar
[10:52 - 10:53] E a ideia é
[10:53 - 10:53] Conversa
[10:53 - 10:55] Você usa pra trocar ideia
[10:55 - 10:56] Não só trocar ideia
[10:56 - 10:57] Mas também gera documentos
[10:57 - 10:58] Em código
[10:58 - 10:59] Enfim
[10:59 - 11:00] Cloud API
[11:00 - 11:02] Aqui que tá
[11:02 - 11:02] Muita
[11:02 - 11:04] Que a galera confunde
[11:04 - 11:04] O Cloud
[11:04 - 11:05] API
[11:05 - 11:06] API
[11:06 - 11:08] É a função
[11:08 - 11:08] O endpoint
[11:08 - 11:09] Tá
[11:09 - 11:09] Então
[11:09 - 11:10] O que que é o endpoint
[11:10 - 11:12] A Antropic
[11:12 - 11:13] Ela disponibiliza
[11:13 - 11:14] Um endereço
[11:14 - 11:15] Onde você pode
[11:15 - 11:16] Fazer uma requisição
[11:16 - 11:17] Você envia um pedido
[11:17 - 11:18] E
[11:18 - 11:19] O Cloud
[11:19 - 11:20] IA
[11:20 - 11:21] Ela vai te responder
[11:21 - 11:22] Dentro
[11:22 - 11:24] Do seu sistema
[11:24 - 11:24] Tá
[11:24 - 11:25] Então
[11:25 - 11:26] Por exemplo
[11:26 - 11:26] Lá
[11:26 - 11:27] Uma
[11:27 - 11:28] Ultronchat
[11:28 - 11:29] Que eu tenho lá
[11:29 - 11:31] Utiliza a API da OpenAI
[11:31 - 11:32] Pra
[11:32 - 11:33] Como um bot
[11:33 - 11:34] De conversa
[11:34 - 11:35] Então
[11:35 - 11:37] Alguém manda
[11:37 - 11:38] Uma mensagem lá
[11:38 - 11:39] O sistema
[11:39 - 11:39] O sistema
[11:39 - 11:40] Manda
[11:40 - 11:41] Aquela mensagem
[11:41 - 11:42] Pro servidor
[11:42 - 11:43] Do Facebook
[11:43 - 11:44] Porque é o WhatsApp
[11:44 - 11:45] O servidor do Facebook
[11:45 - 11:48] Envia pro meu sistema
[11:48 - 11:49] O meu sistema
[11:49 - 11:50] Envia lá pra Antropic
[11:50 - 11:51] Antropic
[11:51 - 11:53] Que devolve a mensagem
[11:53 - 11:54] A resposta
[11:54 - 11:54] Da requisição
[11:54 - 11:55] E
[11:55 - 11:56] O meu sistema
[11:56 - 11:57] Envia de volta
[11:57 - 11:57] Pro Facebook
[11:57 - 11:58] Que envia de volta
[11:58 - 11:59] Pra pessoa
[11:59 - 12:00] Então é um caminho
[12:00 - 12:02] Que acontece em milésimos de segundo
[12:02 - 12:03] Tá
[12:03 - 12:05] Então
[12:05 - 12:06] O Cloud
[12:06 - 12:06] O Cloud
[12:06 - 12:07] API
[12:07 - 12:08] É onde você
[12:08 - 12:08] Cloud
[12:08 - 12:09] Você vai falar
[12:09 - 12:10] API
[12:10 - 12:10] Fala
[12:10 - 12:11] Cloud
[12:11 - 12:11] Sei lá
[12:11 - 12:12] Ele
[12:12 - 12:13] Essa
[12:13 - 12:15] É onde você coloca
[12:15 - 12:16] A IA
[12:16 - 12:17] Dentro da sua
[12:17 - 12:17] Aplicação
[12:17 - 12:18] Pra ela fazer
[12:18 - 12:19] Alguma coisa
[12:19 - 12:20] Ok
[12:20 - 12:22] O Cloud
[12:22 - 12:22] Code
[12:22 - 12:23] É
[12:23 - 12:24] Como se fosse
[12:24 - 12:25] Uma casca
[12:25 - 12:26] Que utiliza
[12:26 - 12:27] Também
[12:27 - 12:28] O Cloud
[12:28 - 12:28] API
[12:28 - 12:29] Só que
[12:29 - 12:30] Na sua máquina
[12:30 - 12:32] Então é como se fosse
[12:32 - 12:32] Um
[12:32 - 12:33] É
[12:33 - 12:33] Você bota
[12:33 - 12:34] Tipo um
[12:34 - 12:35] Sei lá
[12:35 - 12:36] Deixa eu ver
[12:36 - 12:37] Você
[12:37 - 12:39] Bota uma camada
[12:39 - 12:40] De especialização
[12:40 - 12:41] Na sua API
[12:41 - 12:41] Lá
[12:41 - 12:42] Tanto que
[12:42 - 12:43] Você faz
[12:43 - 12:44] Você utiliza
[12:44 - 12:45] Na verdade não
[12:45 - 12:45] Eu uso um caminho
[12:45 - 12:46] Diferente
[12:46 - 12:46] Me expressei mal
[12:46 - 12:47] O Cloud
[12:47 - 12:48] API
[12:48 - 12:48] É diferente
[12:48 - 12:49] Do Cloud
[12:49 - 12:49] Code
[12:49 - 12:50] Porque ele faz
[12:50 - 12:51] Uma autentificação
[12:51 - 12:52] Via a sua assinatura
[12:52 - 12:53] Que é a mesma
[12:53 - 12:54] Assinatura
[12:54 - 12:54] Do Cloud
[12:54 - 12:55] .ai
[12:55 - 12:56] Ok
[12:56 - 12:57] Então isso aqui
[12:57 - 12:57] É o chat
[12:57 - 12:58] O Cloud
[12:58 - 12:58] Code
[12:58 - 12:59] Vai utilizar
[12:59 - 13:00] A mesma assinatura
[13:00 - 13:00] Que você usa
[13:00 - 13:00] Aqui
[13:00 - 13:02] E aqui
[13:02 - 13:02] Não usa
[13:02 - 13:03] Essa assinatura
[13:03 - 13:04] Aqui você
[13:04 - 13:05] Vai pagar
[13:05 - 13:06] Por uso
[13:06 - 13:06] Tá
[13:06 - 13:07] Então você vai
[13:07 - 13:08] Pegar uma chave
[13:08 - 13:08] De API
[13:08 - 13:09] Vai armazenar
[13:09 - 13:09] No seu arquivo
[13:09 - 13:10] A gente vai falar
[13:10 - 13:10] Da estrutura
[13:10 - 13:12] De projeto
[13:12 - 13:13] O que é um
[13:13 - 13:14] .env
[13:14 - 13:14] Por que é
[13:14 - 13:15] .env
[13:15 - 13:16] Enfim
[13:16 - 13:17] Então aqui
[13:17 - 13:18] Você é diferente
[13:18 - 13:19] Você vai pagar
[13:19 - 13:20] Diretamente
[13:20 - 13:20] Lapa Antropic
[13:20 - 13:23] Alguma dúvida
[13:23 - 13:24] Nessa parte
[13:24 - 13:25] Pode seguir
[13:25 - 13:28] Silêncio
[13:28 - 13:28] Eu vou considerar
[13:28 - 13:29] Que ok
[13:29 - 13:30] Pode seguir
[13:30 - 13:31] Pode seguir
[13:31 - 13:33] Fechou
[13:33 - 13:36] Agora nem eu nem tu
[13:36 - 13:38] Cloud AI
[13:38 - 13:39] Então eu já adiantei
[13:39 - 13:41] Ele abre conversa
[13:41 - 13:42] Recebe resposta
[13:42 - 13:43] Igual a qualquer outro chat
[13:43 - 13:44] Brasor o app
[13:44 - 13:45] Ele faz análise
[13:45 - 13:46] Texto
[13:46 - 13:47] Código
[13:47 - 13:48] Imagens
[13:48 - 13:48] Na verdade
[13:48 - 13:49] Imagem aqui
[13:49 - 13:49] Só com
[13:49 - 13:50] Skill
[13:50 - 13:50] Ou plugin
[13:50 - 13:51] Ele não tem
[13:51 - 13:52] Nativo
[13:52 - 13:55] Ele não roda
[13:55 - 13:56] No seu projeto
[13:56 - 13:57] Ele não edita
[13:57 - 13:57] O arquivo
[13:57 - 13:58] No sentido
[13:58 - 13:58] De dentro
[13:58 - 13:59] Do seu projeto
[13:59 - 14:00] Durante muito tempo
[14:00 - 14:00] Quando não tinha
[14:00 - 14:01] Cloud Code
[14:01 - 14:02] Eu usava
[14:02 - 14:03] O Cloud AI
[14:03 - 14:04] Justamente
[14:04 - 14:05] Para geração
[14:05 - 14:06] De texto
[14:06 - 14:07] De edição
[14:07 - 14:08] De código
[14:08 - 14:09] Resolução de bug
[14:09 - 14:09] Essas coisas
[14:09 - 14:11] Ele não
[14:11 - 14:12] Ele não tem acesso
[14:12 - 14:12] Ao seu projeto
[14:12 - 14:13] Especificamente
[14:13 - 14:14] Você pode
[14:14 - 14:15] Anexar
[14:15 - 14:16] Ele vai conseguir
[14:16 - 14:16] Só que enfim
[14:16 - 14:17] Não é o objetivo
[14:17 - 14:19] Ele é o amigo
[14:19 - 14:19] Do telefone
[14:19 - 14:20] Conversa
[14:20 - 14:21] Você conversa
[14:21 - 14:22] Dá ideia
[14:22 - 14:23] Mas ele não
[14:23 - 14:24] Entra na casa
[14:24 - 14:25] Então eu falei
[14:25 - 14:26] Para colocar uma porrada
[14:26 - 14:27] De analogia
[14:27 - 14:28] Para quem
[14:28 - 14:29] Talvez
[14:29 - 14:29] Enfim
[14:29 - 14:30] Está iniciando total
[14:30 - 14:31] Fica mais fácil
[14:31 - 14:33] E o Cloud
[14:33 - 14:35] O Cloud AI
[14:35 - 14:36] Eu utilizo até hoje
[14:36 - 14:37] Então por exemplo
[14:37 - 14:38] Hoje eu estava lá
[14:38 - 14:39] Criando os specs
[14:39 - 14:40] Lá
[14:40 - 14:42] Utilizando
[14:42 - 14:43] Inclusive
[14:43 - 14:44] Nesse projeto
[14:44 - 14:44] Aqui
[14:44 - 14:45] Que vocês estão vendo
[14:45 - 14:46] E aí
[14:46 - 14:47] Algumas coisas
[14:47 - 14:48] Que a IA
[14:48 - 14:49] Falou que ia fazer
[14:49 - 14:49] Eu falei
[14:49 - 14:49] Pô
[14:49 - 14:51] Achei meio esquisito
[14:51 - 14:52] E aí pedi a opinião
[14:52 - 14:53] Do Cloud
[14:53 - 14:53] Aqui
[14:53 - 14:55] Poderia ter usado
[14:55 - 14:56] Tudo dentro
[14:56 - 14:57] Do
[14:57 - 14:58] Vem
[14:58 - 15:00] Vem
[15:00 - 15:03] Poderia ter usado
[15:03 - 15:04] Tudo dentro
[15:04 - 15:06] Do Cloud
[15:06 - 15:06] Code
[15:06 - 15:06] Sim
[15:06 - 15:07] A gente vai falar
[15:07 - 15:08] De alguns comandos
[15:08 - 15:08] Legais
[15:08 - 15:09] Que a gente pode utilizar
[15:09 - 15:10] Que é
[15:10 - 15:10] Barra
[15:10 - 15:11] BTW
[15:11 - 15:11] Que eu poderia
[15:11 - 15:11] Perguntar
[15:11 - 15:12] Para o próprio
[15:12 - 15:12] Cloud
[15:12 - 15:13] Por que que ele gerou
[15:13 - 15:14] Enquanto ele está gerando
[15:14 - 15:17] E eu posso abrir
[15:17 - 15:17] Um outro terminal
[15:17 - 15:20] Então tem várias formas
[15:20 - 15:21] Da gente
[15:21 - 15:22] Utilizar
[15:22 - 15:23] Cloud
[15:23 - 15:24] Code
[15:24 - 15:25] E também
[15:25 - 15:25] O Cloud
[15:25 - 15:26] AI
[15:26 - 15:28] Vai do seu costume
[15:28 - 15:29] Vai dar pressa
[15:29 - 15:29] Que você está
[15:29 - 15:29] Também
[15:29 - 15:32] As vezes a gente só quer resolver o bug
[15:32 - 15:33] E fechar o projeto
[15:33 - 15:34] Mas
[15:34 - 15:35] Então fica aí
[15:35 - 15:38] Você pode utilizar os dois
[15:38 - 15:39] E deve até
[15:39 - 15:43] E aqui
[15:43 - 15:44] Continuando
[15:44 - 15:45] O Cloud
[15:45 - 15:45] API
[15:45 - 15:48] Ele é a porta dos fundos
[15:48 - 15:48] A empresa
[15:48 - 15:50] Empresas usam
[15:50 - 15:51] Para construir seus projetos
[15:51 - 15:51] Produtos com
[15:51 - 15:52] IA
[15:52 - 15:52] IA embarcada
[15:52 - 15:53] Cara
[15:53 - 15:56] 99%
[15:56 - 15:58] Dos projetos
[15:58 - 15:59] Que você tem
[15:59 - 15:59] Por aí
[15:59 - 16:00] Que a pessoa fala
[16:00 - 16:02] Nossa própria IA
[16:02 - 16:03] Criamos
[16:03 - 16:04] Treinamos
[16:04 - 16:04] Uma IA
[16:04 - 16:05] Não sei o que
[16:05 - 16:06] Esse tipo de coisa
[16:06 - 16:07] Velho
[16:07 - 16:08] É tudo bobagem
[16:08 - 16:09] A pessoa só
[16:09 - 16:10] Integrou o Cloud
[16:10 - 16:10] API
[16:10 - 16:12] Dentro do projeto dela
[16:12 - 16:13] Botou ali
[16:13 - 16:14] Um prompt
[16:14 - 16:14] Para
[16:14 - 16:16] De system prompt
[16:16 - 16:17] E
[16:17 - 16:18] Já era
[16:18 - 16:19] Ali virou a IA
[16:19 - 16:20] Treinada dela
[16:20 - 16:21] Tá
[16:21 - 16:22] Nem fez um fine tuning
[16:22 - 16:23] Tá
[16:23 - 16:24] Então a gente vai falar também
[16:24 - 16:25] O que que é um fine tuning
[16:25 - 16:26] Na verdade não vou falar
[16:26 - 16:27] Mas só de curiosidade
[16:27 - 16:28] Porque é mais
[16:28 - 16:29] Começa a ficar mais avançado
[16:29 - 16:30] Mas o fine tuning
[16:30 - 16:31] É um treinamento
[16:31 - 16:31] Específico
[16:31 - 16:32] Onde você cria
[16:32 - 16:33] Um arquivo
[16:33 - 16:34] JSONL
[16:34 - 16:35] Que é um arquivo
[16:35 - 16:36] Baseado em
[16:36 - 16:38] Chave e valor
[16:38 - 16:39] No sentido de
[16:39 - 16:40] Pergunta e resposta
[16:40 - 16:41] Pergunta e resposta
[16:41 - 16:42] E aí você tem que fazer
[16:42 - 16:44] Pelo menos ali
[16:44 - 16:44] Umas mil
[16:44 - 16:46] Mil exemplos
[16:46 - 16:48] De pergunta e resposta
[16:48 - 16:49] Tem que ser
[16:49 - 16:50] Evento
[16:50 - 16:51] Tem que ser
[16:51 - 16:52] Respostas
[16:52 - 16:52] E
[16:52 - 16:54] Também
[16:54 - 16:55] Perguntas
[16:55 - 16:56] Variadas
[16:56 - 16:57] Porque se você
[16:57 - 16:59] Faz isso mal
[16:59 - 17:00] Feito
[17:00 - 17:01] Você tem uma série
[17:01 - 17:01] De consequências
[17:01 - 17:02] Ele fica hiper
[17:02 - 17:03] Especialista
[17:03 - 17:04] Em tópicos
[17:04 - 17:05] Em tópicos
[17:05 - 17:06] Específicos
[17:06 - 17:06] E ele não consegue
[17:06 - 17:07] Responder mais nada
[17:07 - 17:08] Então tem
[17:08 - 17:09] Para fazer um fine tuning
[17:09 - 17:10] Bem feito
[17:10 - 17:11] Existe uma técnica
[17:11 - 17:11] Também
[17:11 - 17:12] E aí
[17:12 - 17:13] Eventualmente
[17:13 - 17:15] Em algum outro momento
[17:15 - 17:16] Do treinamento
[17:16 - 17:16] Eu posso gravar
[17:16 - 17:17] Conteúdo disso
[17:17 - 17:18] Mas é um pouco
[17:18 - 17:19] Complicado
[17:19 - 17:21] Então
[17:21 - 17:23] Esse é o Cloud
[17:23 - 17:23] API
[17:23 - 17:24] Tá
[17:24 - 17:25] Então o usuário
[17:25 - 17:26] Aqui está o
[17:26 - 17:28] Aqui está o seu programa
[17:28 - 17:29] Seu app
[17:29 - 17:29] Seu
[17:29 - 17:30] Enfim
[17:30 - 17:31] Você
[17:31 - 17:32] O usuário
[17:32 - 17:33] Manda uma requisição
[17:33 - 17:34] Vai lá para o seu programa
[17:34 - 17:36] Você envia a requisição
[17:36 - 17:37] Para o servidor
[17:37 - 17:38] Da Antropic
[17:38 - 17:38] E Antropic
[17:38 - 17:39] Responde
[17:39 - 17:40] E você devolve
[17:40 - 17:40] Beleza
[17:40 - 17:42] Esse é o fluxo
[17:42 - 17:42] Aqui tem
[17:42 - 17:44] Uma estrutura
[17:44 - 17:45] Bem básica
[17:45 - 17:45] Da requisição
[17:45 - 17:46] De API
[17:46 - 17:48] Aqui ele colocou
[17:48 - 17:48] No exemplo
[17:48 - 17:50] Hardcoded
[17:50 - 17:51] Que a gente fala
[17:51 - 17:51] Que é
[17:51 - 17:53] Aqui seria
[17:53 - 17:54] Aqui seria
[17:54 - 17:55] A chave de API
[17:55 - 17:57] Mas você nunca vai fazer isso
[17:57 - 17:58] Tá
[17:58 - 17:58] Pelo menos
[17:58 - 18:00] Não é uma boa prática
[18:00 - 18:01] Você vai colocar isso aqui
[18:01 - 18:02] No arquivo env
[18:02 - 18:03] E vai importar
[18:03 - 18:04] Utilizando
[18:04 - 18:06] Do tenv
[18:06 - 18:06] Enfim
[18:06 - 18:08] Outras formas de você
[18:08 - 18:09] Conseguir colocar
[18:09 - 18:10] Dentro
[18:10 - 18:11] Do seu projeto
[18:11 - 18:12] E ele usou
[18:12 - 18:13] O sony de 4.5
[18:13 - 18:14] Está bem antigo
[18:14 - 18:15] Esse exemplo
[18:15 - 18:16] Então
[18:16 - 18:17] Cloud Code
[18:17 - 18:18] Chegamos nele
[18:18 - 18:19] Um programa
[18:19 - 18:20] Que você instala
[18:20 - 18:21] No seu computador
[18:21 - 18:22] E que age
[18:22 - 18:23] No seu sistema
[18:23 - 18:24] Isso aqui
[18:24 - 18:25] Foi revolucionário
[18:25 - 18:25] Tá
[18:25 - 18:26] Então
[18:26 - 18:26] A você
[18:26 - 18:27] A partir de então
[18:27 - 18:28] Você tem a IA
[18:28 - 18:29] Na sua máquina
[18:29 - 18:30] Com acesso
[18:30 - 18:32] Ao seu projeto
[18:32 - 18:32] Você não precisa
[18:32 - 18:32] Você não precisa
[18:32 - 18:33] Mais explicar
[18:33 - 18:34] Detalhadamente
[18:34 - 18:35] O seu projeto
[18:35 - 18:36] Ela vai lá
[18:36 - 18:36] E lê
[18:36 - 18:36] O seu projeto
[18:36 - 18:37] Basicamente
[18:37 - 18:38] Tem um comando
[18:38 - 18:39] Que chama
[18:39 - 18:39] Por exemplo
[18:39 - 18:40] Você está com o seu projeto
[18:40 - 18:41] Em andamento
[18:41 - 18:42] E aí você
[18:42 - 18:43] Não usou o Cloud Code
[18:43 - 18:44] Ainda naquele projeto
[18:44 - 18:45] Você usa o comando
[18:45 - 18:46] Você inicia o Cloud
[18:46 - 18:47] A gente vai mostrar
[18:47 - 18:48] Os comandos
[18:48 - 18:49] Mas inicia o Cloud
[18:49 - 18:51] Usa barra init
[18:51 - 18:53] E ele vai automaticamente
[18:53 - 18:54] Criar
[18:54 - 18:55] Ou ele vai analisar
[18:55 - 18:55] O seu projeto
[18:55 - 18:56] Todo e vai criar
[18:56 - 18:57] Um Cloud.md
[18:57 - 18:59] Ali já
[18:59 - 19:01] Com a análise
[19:01 - 19:02] Do seu projeto
[19:02 - 19:03] E vai facilitar
[19:03 - 19:04] As próximas sessões
[19:04 - 19:05] Então
[19:05 - 19:07] Você usa ele
[19:07 - 19:08] No terminal
[19:08 - 19:09] Dentro dos seus projetos
[19:09 - 19:10] Dentro
[19:10 - 19:11] Do seu id
[19:11 - 19:12] Que a gente chama
[19:12 - 19:13] Que é o
[19:13 - 19:13] Por exemplo
[19:13 - 19:15] Aqui o
[19:15 - 19:17] VS Code
[19:17 - 19:17] Tá
[19:17 - 19:18] Então eu uso os dois também
[19:18 - 19:19] Às vezes dependendo
[19:19 - 19:20] Do saco que eu estou
[19:20 - 19:21] E também
[19:21 - 19:22] Às vezes é bom
[19:22 - 19:22] Eu
[19:22 - 19:23] Por exemplo
[19:23 - 19:24] Aqui são todos os specs
[19:24 - 19:26] Só de curiosidade
[19:26 - 19:28] São documentos
[19:28 - 19:29] E specs
[19:29 - 19:30] Do projeto
[19:30 - 19:31] Tá
[19:31 - 19:32] Esse aqui é um projeto grande
[19:32 - 19:34] Diga-se de passagem
[19:34 - 19:35] E aí
[19:35 - 19:37] Então é
[19:37 - 19:37] Só para mostrar
[19:37 - 19:38] Então eu quero
[19:38 - 19:39] Ter ali
[19:39 - 19:39] Visualmente
[19:39 - 19:40] Bater o olho
[19:40 - 19:41] Clicar e conseguir ler o arquivo
[19:41 - 19:43] Usa o VS Code
[19:43 - 19:44] se eu
[19:44 - 19:44] Pô
[19:44 - 19:45] Se eu quero um negócio
[19:45 - 19:46] Mais
[19:46 - 19:47] Mais liberdade
[19:47 - 19:48] Digamos assim
[19:48 - 19:48] Para
[19:48 - 19:50] Porque tem alguns comandos
[19:50 - 19:50] Que o terminal
[19:50 - 19:52] Ele vai ter
[19:52 - 19:53] E o VS Code não
[19:53 - 19:54] Vou utilizar aqui
[19:54 - 19:55] O terminal
[19:55 - 19:55] Tá
[19:55 - 19:56] Usa os dois
[19:56 - 19:57] Não existe o melhor
[19:57 - 19:59] Existe o que você se adequa mais
[19:59 - 20:00] E tem por último
[20:00 - 20:02] Você conseguir
[20:02 - 20:03] Você utilizar ele
[20:03 - 20:04] Pelo app
[20:04 - 20:06] Que você baixa
[20:06 - 20:07] E aí você utiliza
[20:07 - 20:07] Para mim
[20:07 - 20:09] O que eu menos gosto
[20:09 - 20:10] É o mais bonitinho
[20:10 - 20:11] Mas é o que eu menos gosto
[20:11 - 20:12] Porque é muito limitado
[20:12 - 20:13] Uma série de comandos
[20:13 - 20:14] Que ele não tem
[20:14 - 20:16] Que você utiliza
[20:16 - 20:17] No terminal
[20:17 - 20:18] E no VS Code
[20:18 - 20:18] Que pô
[20:18 - 20:19] Faz falta para mim
[20:19 - 20:22] Mas para um usuário
[20:22 - 20:23] Talvez iniciante
[20:23 - 20:24] Fica talvez mais fácil
[20:24 - 20:25] Então
[20:25 - 20:27] Aqui
[20:27 - 20:28] Cloud Code
[20:28 - 20:29] Ele lê arquivos
[20:29 - 20:29] Escreve
[20:29 - 20:30] E por isso
[20:30 - 20:30] E por isso
[20:30 - 20:31] É chamado de agente
[20:31 - 20:32] No sentido literal
[20:32 - 20:34] Isso aqui é um conceito
[20:34 - 20:35] Parece bobagem
[20:35 - 20:35] Mas
[20:35 - 20:36] Até hoje
[20:36 - 20:37] A galera discute
[20:37 - 20:38] O que é um agente
[20:38 - 20:38] E o que não é
[20:38 - 20:39] Então
[20:39 - 20:40] O que é uma IA normal
[20:40 - 20:41] E o que é um agente
[20:41 - 20:42] Então
[20:42 - 20:43] Ele é o estagiário
[20:43 - 20:44] Que entra na casa
[20:44 - 20:45] Lê os arquivos
[20:45 - 20:46] Mexe nas coisas
[20:46 - 20:47] Executa a tarefa
[20:47 - 20:49] Sob sua supervisão
[20:49 - 20:50] Muita gente esquece disso
[20:50 - 20:51] Bota lá o Cloud
[20:51 - 20:52] Para rodar
[20:52 - 20:52] E só
[20:52 - 20:53] Yes, yes, yes
[20:53 - 20:53] E
[20:53 - 20:55] Depois
[20:55 - 20:55] Lá
[20:55 - 20:56] No começo
[20:56 - 20:56] Funciona
[20:56 - 20:57] Depois de um tempo
[20:57 - 20:58] Ele começa a mexer
[20:58 - 20:59] No que não deveria
[20:59 - 21:00] E o projeto
[21:00 - 21:00] Começa
[21:00 - 21:02] A desandar
[21:02 - 21:05] Então
[21:05 - 21:06] Aqui
[21:06 - 21:07] Uma pergunta resolve tudo
[21:07 - 21:08] O usuário final
[21:08 - 21:10] Vai ver isso?
[21:10 - 21:10] Tá
[21:10 - 21:11] Então deixa eu ver
[21:11 - 21:12] O que ele quis dizer aqui
[21:12 - 21:14] Você está construindo um produto
[21:14 - 21:15] Ah, tá
[21:15 - 21:17] A diferença
[21:17 - 21:17] O usuário penal
[21:17 - 21:18] Vai ter contato
[21:18 - 21:19] Com isso?
[21:19 - 21:19] Em que sentido?
[21:20 - 21:21] Você criou um app
[21:21 - 21:21] De qualquer
[21:21 - 21:22] Que usa IA
[21:22 - 21:24] O seu usuário final
[21:24 - 21:24] Vai ter acesso
[21:24 - 21:25] Vai ter contato
[21:25 - 21:26] Com o Cloud API
[21:26 - 21:27] Para
[21:27 - 21:29] Seja chatbot no site
[21:29 - 21:30] App com IA integrada
[21:30 - 21:31] Classificador de e-mail
[21:31 - 21:33] Tem uma série de
[21:33 - 21:33] Qualquer coisa
[21:33 - 21:34] Que você utilize IA
[21:34 - 21:36] Às vezes o usuário
[21:36 - 21:36] Nem
[21:36 - 21:37] Às vezes é um projeto
[21:37 - 21:38] Que teoricamente
[21:38 - 21:39] Nem parece que tem IA
[21:39 - 21:41] Mas que você
[21:41 - 21:43] Coloca ali
[21:43 - 21:43] Por exemplo
[21:43 - 21:45] Para fazer alguma
[21:45 - 21:46] Análise de dados
[21:46 - 21:46] Análise
[21:46 - 21:48] De uma coisa que é legal
[21:48 - 21:49] Que muita empresa faz
[21:49 - 21:51] Análise de comentários
[21:51 - 21:52] Em redes sociais
[21:52 - 21:53] Análise de
[21:53 - 21:55] De lá
[21:55 - 21:55] De chamados
[21:55 - 21:56] No reclame aqui
[21:56 - 21:58] E aí ele consegue analisar
[21:58 - 21:59] E gerar o sentimento
[21:59 - 22:01] Entender qual que é a maior parte
[22:01 - 22:03] Dos problemas
[22:03 - 22:05] Que são apontados
[22:05 - 22:05] Enfim
[22:05 - 22:06] Gera um relatório
[22:06 - 22:07] Muita empresa usa
[22:07 - 22:08] E a gente nem imagina
[22:08 - 22:10] E Cloud Code
[22:10 - 22:11] Você usa
[22:11 - 22:12] Na sua
[22:12 - 22:13] Na sua máquina
[22:13 - 22:14] Para desenvolver
[22:14 - 22:15] Tá
[22:15 - 22:16] Diferente
[22:16 - 22:18] Do projeto
[22:18 - 22:18] Do projeto
[22:18 - 22:19] Do Facebook
[22:19 - 22:19] Que é uma
[22:19 - 22:20] Gambiarra
[22:20 - 22:20] Tá
[22:20 - 22:22] Talvez a Antropic
[22:22 - 22:23] Vá bloquear isso
[22:23 - 22:23] Em algum momento
[22:23 - 22:24] Ela já bloqueou
[22:24 - 22:25] Com o Cloud
[22:25 - 22:27] Com o Opus
[22:27 - 22:28] Não
[22:28 - 22:28] Esqueci
[22:28 - 22:29] O Open Cloud
[22:29 - 22:30] Então antes
[22:30 - 22:31] A galera
[22:31 - 22:33] Botava lá
[22:33 - 22:34] Uma máquina virtual
[22:34 - 22:35] Fazia login
[22:35 - 22:36] Na conta
[22:36 - 22:37] Do próprio
[22:37 - 22:39] Da assinatura deles
[22:39 - 22:40] E utilizava o Tire
[22:40 - 22:41] Lá da assinatura
[22:41 - 22:42] Tire
[22:42 - 22:44] Significa
[22:44 - 22:46] A quantidade
[22:46 - 22:48] De requisições
[22:48 - 22:49] A quantidade de uso
[22:49 - 22:50] Que você pode ter
[22:50 - 22:52] Sem cobrar mais
[22:52 - 22:52] Tá
[22:52 - 22:54] Cada conta
[22:54 - 22:54] Vai tendo
[22:54 - 22:55] Tires aumentados
[22:55 - 22:56] Inclusive
[22:56 - 22:57] Tire também funciona
[22:57 - 22:57] Para API
[22:57 - 22:59] Quanto mais você usa
[22:59 - 23:00] Mais você
[23:00 - 23:01] Tem direito de usar
[23:01 - 23:02] Então eles vão
[23:02 - 23:03] Limitando aos poucos
[23:03 - 23:04] E vão
[23:04 - 23:04] Na verdade
[23:04 - 23:05] Você começa limitado
[23:05 - 23:06] E eles vão liberando
[23:06 - 23:07] Aos poucos
[23:07 - 23:08] E
[23:08 - 23:09] Aqui
[23:09 - 23:11] Então é isso
[23:11 - 23:11] Basicamente
[23:11 - 23:13] Acho que ficou bem claro
[23:13 - 23:13] A separação
[23:14 - 23:14] De Cloud
[23:14 - 23:15] API
[23:15 - 23:16] E Cloud
[23:16 - 23:16] Code
[23:16 - 23:17] Certo?
[23:19 - 23:20] Dá um aloha
[23:20 - 23:24] Aloha
[23:24 - 23:24] Entendido
[23:24 - 23:25] Mestre
[23:25 - 23:26] Beleza
[23:26 - 23:27] Então
[23:27 - 23:28] Ok
[23:28 - 23:28] Seguindo
[23:28 - 23:33] Então
[23:33 - 23:33] Antes
[23:33 - 23:33] Aqui
[23:33 - 23:34] Módulo 1
[23:34 - 23:35] 18 minutos
[23:35 - 23:35] Para não
[23:35 - 23:36] Deves
[23:36 - 23:36] Antes do
[23:36 - 23:36] Cloud
[23:36 - 23:37] Code
[23:37 - 23:37] E o
[23:37 - 23:37] Terreno
[23:37 - 23:38] Ah tá
[23:38 - 23:39] Então aqui
[23:39 - 23:40] Nós vamos começar
[23:40 - 23:40] Para a gente
[23:40 - 23:41] Entender o
[23:41 - 23:41] Desenvolvimento
[23:41 - 23:42] Agêntico
[23:42 - 23:43] Real
[23:43 - 23:44] Temos que entender
[23:44 - 23:45] O contexto
[23:45 - 23:46] Tá
[23:46 - 23:46] Então
[23:46 - 23:47] Terminal
[23:47 - 23:48] O que é um terminal
[23:48 - 23:49] Arquivos
[23:49 - 23:49] Git
[23:49 - 23:50] Variáveis
[23:50 - 23:51] Então
[23:51 - 23:52] Aqui a gente não vai entrar
[23:52 - 23:53] Em detalhes
[23:53 - 23:54] Extremamente técnicos
[23:54 - 23:56] Mas a gente
[23:56 - 23:57] Tem que conhecer
[23:57 - 23:58] Para saber o que é cada um
[23:58 - 24:05] Então vamos lá
[24:05 - 24:06] Terminal né
[24:06 - 24:08] Tela preta
[24:08 - 24:09] Com letras coloridas
[24:09 - 24:10] Que é o que eu tinha
[24:10 - 24:11] Mostrado aqui
[24:11 - 24:16] Que é esse terminal
[24:16 - 24:17] Esse aqui é o terminal
[24:17 - 24:18] Do PowerShell
[24:18 - 24:20] Que é a versão do Windows
[24:20 - 24:20] Para a gente sair
[24:20 - 24:21] Para a gente entrar
[24:21 - 24:22] No WSL
[24:22 - 24:24] Que é
[24:24 - 24:25] Se eu não me engano
[24:25 - 24:25] É
[24:25 - 24:29] É o Windows
[24:29 - 24:29] For Linux
[24:29 - 24:30] Bagulho
[24:30 - 24:30] Assim
[24:30 - 24:31] E aí
[24:31 - 24:32] Você
[24:32 - 24:33] Através daqui
[24:33 - 24:34] A gente consegue utilizar
[24:34 - 24:35] Por que que a gente não usa
[24:35 - 24:36] O PowerShell
[24:36 - 24:37] Para fazer
[24:37 - 24:38] O
[24:38 - 24:40] O que que não usa o PowerShell
[24:40 - 24:40] Ao invés
[24:40 - 24:42] Que é o nativo da Microsoft
[24:42 - 24:43] Porque
[24:43 - 24:44] O Cloud Code
[24:44 - 24:45] Ele foi desenhado
[24:45 - 24:47] Para programadores
[24:47 - 24:47] E
[24:47 - 24:48] A maior parte
[24:48 - 24:49] Dos sistemas
[24:49 - 24:49] Servidores
[24:49 - 24:50] Etc
[24:50 - 24:50] Utiliza
[24:50 - 24:51] Linux
[24:51 - 24:53] E o WSL
[24:53 - 24:53] É
[24:53 - 24:54] Adaptação
[24:54 - 24:55] A gambiarra
[24:55 - 24:56] Da Microsoft
[24:56 - 24:57] Para Linux
[24:57 - 24:58] Então
[24:58 - 24:58] É como se
[24:58 - 25:00] A mesma linguagem
[25:00 - 25:00] Tá
[25:00 - 25:02] Então ele só dá uma traduzida
[25:02 - 25:02] Para utilizar
[25:02 - 25:04] Terminal Linux
[25:04 - 25:06] E pra que que o
[25:06 - 25:06] Né
[25:06 - 25:07] E por que que mantém Linux
[25:07 - 25:08] Simplesmente porque
[25:08 - 25:09] Foi a origem
[25:09 - 25:09] Onde começou
[25:09 - 25:10] Toda
[25:10 - 25:11] A maior parte dos servidores
[25:11 - 25:11] Sistemas
[25:11 - 25:13] Utilizam Linux
[25:13 - 25:14] E é assim
[25:14 - 25:15] E é assim que vai ser
[25:15 - 25:16] E ele é muito bom
[25:16 - 25:16] Tá
[25:16 - 25:16] Então
[25:16 - 25:18] Quando você
[25:18 - 25:18] No primeiro momento
[25:18 - 25:20] Você fazer
[25:20 - 25:20] Sei lá
[25:20 - 25:20] Por exemplo
[25:20 - 25:21] Se eu quiser acessar
[25:21 - 25:22] Esse projeto
[25:22 - 25:22] CD
[25:22 - 25:23] Barra
[25:23 - 25:23] MNT
[25:23 - 25:24] Barra
[25:24 - 25:25] C
[25:25 - 25:25] Barra
[25:25 - 25:27] Contente
[25:27 - 25:28] Barará
[25:28 - 25:30] Se eu fazer isso
[25:30 - 25:30] No começo
[25:30 - 25:31] Pode ser que fala
[25:31 - 25:32] Pô é muito mais fácil
[25:32 - 25:32] Ir lá
[25:32 - 25:33] Clicar
[25:33 - 25:33] Abrir a pasta
[25:33 - 25:34] Depende
[25:34 - 25:34] Depende
[25:34 - 25:35] Você vai procurar
[25:35 - 25:36] Aqui por exemplo
[25:36 - 25:37] Aqui por exemplo
[25:37 - 25:37] Se eu quisesse
[25:37 - 25:39] Achar onde é que está
[25:39 - 25:40] E eu já estou dentro dele
[25:40 - 25:41] Né
[25:41 - 25:41] Mas se eu der um
[25:41 - 25:42] CD
[25:42 - 25:42] Dois pontos
[25:42 - 25:43] Ele sai
[25:43 - 25:44] Então aqui
[25:44 - 25:45] Se eu quiser
[25:45 - 25:46] Eu quero saber
[25:46 - 25:47] Se esse arquivo
[25:47 - 25:47] Está aqui
[25:47 - 25:49] Ao invés de ficar procurando
[25:49 - 25:50] Por negócio
[25:50 - 25:51] Por
[25:51 - 25:52] Visualmente
[25:52 - 25:53] Então ls
[25:53 - 25:54] Eu consigo ver
[25:54 - 25:55] Aqui
[25:55 - 25:55] O que é
[25:55 - 25:55] Ah
[25:55 - 25:56] Eu usei o comando errado
[25:56 - 25:59] Então eu consigo ver
[25:59 - 26:00] O que tem
[26:00 - 26:01] Aqui dentro dele
[26:01 - 26:03] Então depende
[26:03 - 26:03] Do que você
[26:03 - 26:04] Quer fazer
[26:04 - 26:05] Se eu der
[26:05 - 26:06] Só um ls
[26:06 - 26:06] Normal
[26:06 - 26:07] Eu liço
[26:07 - 26:08] Todos os arquivos
[26:08 - 26:08] Que tem aqui
[26:08 - 26:10] Dentro do terminal
[26:10 - 26:12] E você pode
[26:12 - 26:13] Usar comandos
[26:13 - 26:13] Concatenados
[26:13 - 26:14] Então
[26:14 - 26:15] Só vou dar uma limpada
[26:15 - 26:16] A gente vai usar o clear
[26:16 - 26:17] Para limpar
[26:17 - 26:18] Se você quiser
[26:18 - 26:19] Por exemplo
[26:19 - 26:20] Eu quero
[26:20 - 26:22] Eu quero acessar
[26:22 - 26:23] O
[26:23 - 26:25] Content
[26:25 - 26:26] Intelligence
[26:26 - 26:27] Depois
[26:27 - 26:29] Vou meter aqui
[26:29 - 26:30] Dois e comercial
[26:30 - 26:31] Quero acessar
[26:31 - 26:32] E já executar
[26:32 - 26:33] O cloud
[26:33 - 26:34] Pronto
[26:34 - 26:35] Eu entrei
[26:35 - 26:36] E executei
[26:36 - 26:37] O cloud
[26:37 - 26:38] Então
[26:38 - 26:39] A mesma
[26:39 - 26:39] Você consegue
[26:39 - 26:40] Quando você vai pegando
[26:40 - 26:41] A prática
[26:41 - 26:41] A acelerar
[26:41 - 26:42] O seu fluxo
[26:42 - 26:43] De desenvolvimento
[26:43 - 26:44] E por isso
[26:44 - 26:44] Que a galera
[26:44 - 26:45] Prefere
[26:45 - 26:45] Tá
[26:45 - 26:46] Então
[26:46 - 26:47] Aí você pode usar
[26:47 - 26:47] Comando
[26:47 - 26:48] Color
[26:48 - 26:49] Head
[26:49 - 26:49] Para trocar
[26:49 - 26:51] Você vai se adequando
[26:51 - 26:53] Só de curiosidade
[26:53 - 26:54] É
[26:54 - 26:55] E aí
[26:55 - 26:56] Beleza
[26:56 - 26:57] Então
[26:57 - 26:58] Essa é a diferença
[26:58 - 27:00] Tem a interface gráfica
[27:00 - 27:01] Você procura
[27:01 - 27:02] Pasta
[27:02 - 27:03] Acessa
[27:03 - 27:05] Procura arquivo visual
[27:05 - 27:05] Arrasta
[27:05 - 27:06] Né
[27:06 - 27:07] E você tem
[27:07 - 27:08] Via comando
[27:08 - 27:09] Linha de
[27:09 - 27:10] Linha de comando
[27:10 - 27:10] Né
[27:10 - 27:11] Então
[27:11 - 27:11] Via terminal
[27:11 - 27:13] E
[27:13 - 27:14] Aqui
[27:14 - 27:14] Então
[27:14 - 27:15] No primeiro momento
[27:15 - 27:17] Parece que é mais difícil
[27:17 - 27:18] Você utilizar o terminal
[27:18 - 27:18] Mas depois
[27:18 - 27:19] Quando você pega a prática
[27:19 - 27:20] Você consegue fazer
[27:20 - 27:21] Mais rápidas coisas
[27:21 - 27:22] E acaba valendo
[27:22 - 27:23] Mais a pena
[27:23 - 27:24] Mas vai de cada um
[27:24 - 27:26] Então
[27:26 - 27:27] O terminal
[27:27 - 27:29] Está desde sempre
[27:29 - 27:29] A gente só
[27:29 - 27:30] Não sabe
[27:30 - 27:31] Então
[27:31 - 27:32] Você nunca abriu
[27:32 - 27:33] No Mac
[27:33 - 27:33] Tem aqui
[27:33 - 27:34] Aperte para você
[27:34 - 27:34] Aperte para você
[27:34 - 27:35] Acessar o terminal
[27:35 - 27:36] Windows
[27:36 - 27:37] Que a gente já viu
[27:37 - 27:38] WSL
[27:38 - 27:38] Mais Ubuntu
[27:38 - 27:39] E o Linux
[27:39 - 27:40] Padrão
[27:40 - 27:41] Com o pinguinzinho
[27:41 - 27:42] Que é o símbolo
[27:42 - 27:43] Que é o mais
[27:43 - 27:45] Que é o original
[27:45 - 27:46] Entre aspas
[27:46 - 27:48] Alguma dúvida
[27:48 - 27:48] Por enquanto
[27:48 - 27:57] Então vamos lá
[27:57 - 28:05] Qualquer dúvida
[28:05 - 28:05] É só falar
[28:05 - 28:06] Então aqui
[28:06 - 28:07] A gente vai começar
[28:07 - 28:07] A adentrar
[28:07 - 28:08] Especificamente
[28:08 - 28:09] Tá
[28:09 - 28:09] Então
[28:09 - 28:10] É
[28:10 - 28:11] É uma
[28:11 - 28:12] É como é
[28:12 - 28:13] É a árvore
[28:13 - 28:13] A gente tem que entender
[28:13 - 28:14] A base
[28:14 - 28:14] Para começar
[28:14 - 28:15] A funilar
[28:15 - 28:17] Especificamente
[28:17 - 28:19] Então
[28:19 - 28:20] Só vai aumentando
[28:20 - 28:21] A complexidade
[28:21 - 28:21] Tá
[28:21 - 28:22] Então por isso que é bom
[28:22 - 28:23] Se tiver dúvida
[28:23 - 28:24] Só falar
[28:24 - 28:26] Então
[28:26 - 28:27] Tudo é uma árvore
[28:27 - 28:28] Hã?
[28:32 - 28:32] Fala alguma
[28:32 - 28:34] Demorou
[28:34 - 28:35] Então
[28:35 - 28:36] Tudo é uma árvore
[28:36 - 28:37] Pastas
[28:37 - 28:38] Pastas
[28:38 - 28:39] Dentro de pastas
[28:39 - 28:39] Arquivos
[28:39 - 28:40] Sua casa
[28:40 - 28:41] É um galho
[28:41 - 28:42] Específico
[28:42 - 28:42] Então
[28:42 - 28:43] Aqui
[28:43 - 28:43] A
[28:43 - 28:44] Tá falando do
[28:44 - 28:46] Do file system
[28:46 - 28:47] Então o usuário
[28:47 - 28:48] Bruno
[28:48 - 28:48] Que é onde eu tô
[28:48 - 28:49] Desktop
[28:49 - 28:50] Projetos
[28:50 - 28:51] App
[28:51 - 28:52] .cloud
[28:52 - 28:53] Aqui
[28:53 - 28:54] Ele
[28:54 - 28:55] Ah
[28:55 - 28:55] Tá
[28:55 - 28:56] Depois a gente vai falar
[28:56 - 28:57] Dos tipos de cloud
[28:57 - 28:58] Mas
[28:58 - 28:59] Então
[28:59 - 29:00] Tem aqui
[29:00 - 29:01] Isso tudo é árvore
[29:01 - 29:01] Tá
[29:01 - 29:02] Então árvore de arquivos
[29:02 - 29:03] E
[29:03 - 29:05] É um arquivo
[29:05 - 29:06] Então metáfora
[29:06 - 29:06] É um arquivo
[29:06 - 29:07] De uma empresa
[29:07 - 29:07] Sala
[29:07 - 29:08] Raiz
[29:08 - 29:08] Departamentos
[29:08 - 29:09] Pastas
[29:09 - 29:10] Documentos
[29:10 - 29:11] A raiz
[29:11 - 29:12] Aqui é
[29:12 - 29:13] Barra
[29:13 - 29:14] Barra invertida
[29:14 - 29:15] No Linux
[29:15 - 29:16] Na verdade
[29:16 - 29:17] A barra normal
[29:17 - 29:19] É no Linux
[29:19 - 29:19] E no C
[29:19 - 29:20] É a barra invertida
[29:20 - 29:22] No Windows
[29:22 - 29:23] Então
[29:23 - 29:23] Beleza
[29:23 - 29:26] 90%
[29:26 - 29:26] Do que
[29:26 - 29:27] Você vai
[29:27 - 29:28] Utilizar
[29:28 - 29:30] Aqui são comandos
[29:30 - 29:30] Pra gente
[29:30 - 29:31] Navegar no terminal
[29:31 - 29:32] Tá
[29:32 - 29:33] Então
[29:33 - 29:35] Então
[29:35 - 29:35] Se
[29:35 - 29:36] Alguém quiser
[29:36 - 29:37] Printar
[29:37 - 29:37] Ou sei lá
[29:37 - 29:37] Na verdade
[29:37 - 29:38] Eu criei uma apostila
[29:38 - 29:39] Depois eu vou mandar pra vocês
[29:39 - 29:40] Que é o mesmo conteúdo
[29:40 - 29:41] Que tá aqui
[29:41 - 29:42] E aí
[29:42 - 29:43] Só que
[29:43 - 29:44] Pra formato de PDF
[29:44 - 29:45] Então
[29:45 - 29:46] Aqui
[29:46 - 29:47] Você
[29:47 - 29:48] PWD
[29:48 - 29:50] Você mostra a pasta atual
[29:50 - 29:50] LS
[29:50 - 29:51] Quem já viu
[29:51 - 29:52] Lista arquivos
[29:52 - 29:53] LS
[29:53 - 29:54] Menos
[29:54 - 29:55] LA
[29:55 - 29:56] Lista
[29:56 - 29:58] Ou menos A
[29:58 - 29:58] Também
[29:58 - 29:59] Lista arquivos ocultos
[29:59 - 30:00] CD
[30:00 - 30:01] Pasta
[30:01 - 30:02] A gente acessa
[30:02 - 30:02] CD
[30:02 - 30:03] Dois pontos
[30:03 - 30:03] Volta
[30:03 - 30:04] Uma pasta
[30:04 - 30:05] Pra trás
[30:05 - 30:06] CD
[30:06 - 30:07] É
[30:07 - 30:08] Esse
[30:08 - 30:09] Símbolo aí
[30:09 - 30:10] Que eu esqueci o nome
[30:10 - 30:11] Você vai
[30:11 - 30:13] Pra origem de tudo
[30:13 - 30:13] Você volta
[30:13 - 30:14] A tudão
[30:14 - 30:14] Tá
[30:14 - 30:15] Então
[30:15 - 30:16] Por exemplo
[30:16 - 30:16] Aqui
[30:16 - 30:17] Se eu fizer
[30:17 - 30:18] 2C
[30:18 - 30:18] Pra gente sair
[30:18 - 30:20] Se eu fizer
[30:20 - 30:21] CD
[30:21 - 30:22] Aqui
[30:22 - 30:23] A gente volta
[30:23 - 30:24] Você viu que a gente saiu de tudo
[30:24 - 30:25] Voltamos lá pra base
[30:25 - 30:26] Sistema operacional
[30:26 - 30:27] LS
[30:27 - 30:28] A gente tem aqui
[30:28 - 30:29] As coisas
[30:29 - 30:30] Relacionadas
[30:30 - 30:31] Dentro
[30:31 - 30:33] Da origem
[30:33 - 30:33] Tá
[30:33 - 30:34] Então
[30:34 - 30:35] Aqui por exemplo
[30:35 - 30:36] Deixa eu ver
[30:36 - 30:37] Tem
[30:37 - 30:38] Se não me engano
[30:38 - 30:38] É .cloud
[30:38 - 30:38] Então
[30:38 - 30:38] Então
[30:38 - 30:39] Então se a gente meter
[30:39 - 30:40] Um menos A
[30:40 - 30:42] Lista os arquivos ocultos
[30:42 - 30:43] Aqui o .cloud
[30:43 - 30:44] Entendeu?
[30:44 - 30:45] Então
[30:45 - 30:47] O arquivo oculto
[30:47 - 30:48] Você quer que
[30:48 - 30:50] Não seja a amostra
[30:50 - 30:51] No primeiro momento
[30:51 - 30:52] Então
[30:52 - 30:52] O
[30:52 - 30:54] A gente vai falar disso depois
[30:54 - 30:55] Mas existem dois
[30:55 - 30:56] Tem quatro tipos
[30:56 - 30:57] Na verdade
[30:57 - 30:58] De .cloud
[30:58 - 30:58] MD
[30:58 - 30:59] Na verdade
[30:59 - 31:00] Cloud MD
[31:00 - 31:01] E
[31:01 - 31:02] Você tem
[31:02 - 31:04] E aqui
[31:04 - 31:05] Existe uma hierarquia
[31:05 - 31:06] Então
[31:06 - 31:07] Um deles
[31:07 - 31:08] Quando você instala o cloud
[31:08 - 31:09] É criado
[31:09 - 31:10] Na raiz de tudo
[31:10 - 31:12] Que é essa pasta aqui
[31:12 - 31:12] Certo?
[31:13 - 31:14] Então um deles é criado aqui
[31:14 - 31:15] E
[31:15 - 31:17] Se a gente acessar aqui
[31:17 - 31:17] Vou
[31:17 - 31:19] CD.cloud
[31:19 - 31:20] Estou dentro
[31:20 - 31:21] LS
[31:21 - 31:21] A gente vê
[31:21 - 31:22] Deixa eu
[31:22 - 31:23] Formar
[31:23 - 31:24] É clear
[31:24 - 31:27] LS aqui dentro
[31:27 - 31:27] A gente vê
[31:27 - 31:28] O que que tem
[31:28 - 31:29] Então
[31:29 - 31:30] Só de curiosidade
[31:30 - 31:31] Se eu quiser
[31:31 - 31:32] Deixa eu fazer aqui
[31:32 - 31:32] CD
[31:32 - 31:33] Deixa eu ver
[31:33 - 31:34] Tem skills, né?
[31:34 - 31:35] Então
[31:35 - 31:36] É .cloud
[31:36 - 31:37] Deixa eu ver se tem
[31:37 - 31:43] Tem
[31:43 - 31:45] Era pra fazer isso aqui
[31:45 - 31:46] Mas enfim
[31:46 - 31:47] Você vai navegando
[31:47 - 31:48] Você ia concatenar
[31:48 - 31:49] Mas não rolou
[31:49 - 31:50] Então
[31:50 - 31:51] É sempre bom
[31:51 - 31:52] Porque às vezes
[31:52 - 31:52] Pô
[31:52 - 31:53] Você tá criando lá os projetos
[31:53 - 31:55] E você vê que tá toda hora
[31:55 - 31:56] Ficando confuso
[31:56 - 31:58] Às vezes você baixou
[31:58 - 31:59] Uma penca de
[31:59 - 32:00] Ou o cloud se perde
[32:00 - 32:01] Ou você viu que a qualidade
[32:01 - 32:01] Piorou
[32:01 - 32:02] Aí você fala
[32:02 - 32:02] Pô
[32:02 - 32:03] A Antropic
[32:03 - 32:03] Que tá
[32:03 - 32:04] Deixando
[32:04 - 32:06] Eu já ouvi bastante
[32:06 - 32:07] Lá em comunidade
[32:07 - 32:09] A Antropic
[32:09 - 32:10] Baixou a
[32:10 - 32:11] Lançou
[32:11 - 32:12] Sei lá
[32:12 - 32:13] O Opus 7
[32:13 - 32:14] E
[32:14 - 32:15] Baixou
[32:15 - 32:17] O .7
[32:17 - 32:17] 4.7
[32:17 - 32:18] E baixou
[32:18 - 32:19] A inteligência
[32:19 - 32:19] O 4.6
[32:19 - 32:21] Muito provavelmente
[32:21 - 32:22] Isso pode acontecer
[32:22 - 32:22] Claro
[32:22 - 32:23] É
[32:23 - 32:23] Que é a questão
[32:23 - 32:24] De poder computacional
[32:24 - 32:25] Mas
[32:25 - 32:27] A maior parte
[32:27 - 32:27] Dos casos
[32:27 - 32:28] É porque o cara
[32:28 - 32:30] Tem muito
[32:30 - 32:31] Conteúdo poluído
[32:31 - 32:32] Dentro do
[32:32 - 32:32] Cloud
[32:32 - 32:34] Do ponto cloud
[32:34 - 32:34] Dele
[32:34 - 32:35] Do projeto
[32:35 - 32:36] Que ele tem
[32:36 - 32:36] E também
[32:36 - 32:37] Do próprio computador dele
[32:37 - 32:38] Que aqui é a nível
[32:38 - 32:38] De usuário
[32:38 - 32:39] Então
[32:39 - 32:40] É muita coisa
[32:40 - 32:41] Junta
[32:41 - 32:41] Que às vezes
[32:41 - 32:41] Você acha
[32:41 - 32:42] Nossa
[32:42 - 32:43] Peguei um pack
[32:43 - 32:43] Aqui
[32:43 - 32:44] Com
[32:44 - 32:45] 500 skills
[32:45 - 32:46] Pô
[32:46 - 32:47] Você bota lá
[32:47 - 32:48] Aquilo vai ficar carregando
[32:48 - 32:48] Toda a sessão
[32:48 - 32:50] Vai coluir
[32:50 - 32:50] O seu cloud
[32:50 - 32:51] Vai fazer você
[32:51 - 32:52] Gastar mais
[32:52 - 32:53] Aí o cara
[32:53 - 32:53] Manda um oi
[32:53 - 32:54] E acaba
[32:54 - 32:55] A cota dele
[32:55 - 32:56] Porque
[32:56 - 32:56] Enfim
[32:56 - 32:57] Tudo isso
[32:57 - 32:57] A gente tem
[32:57 - 32:58] Que observar
[32:58 - 33:00] Então
[33:00 - 33:00] Beleza
[33:00 - 33:01] Aqui são
[33:01 - 33:02] Alguns comandos
[33:02 - 33:02] Então
[33:02 - 33:03] CD
[33:03 - 33:04] Passa
[33:04 - 33:04] CD dois pontos
[33:04 - 33:04] CD
[33:04 - 33:06] Mkdir
[33:06 - 33:07] Menos p
[33:07 - 33:08] Cria pasta
[33:08 - 33:09] Aqui
[33:09 - 33:10] Touch
[33:10 - 33:11] Cria arquivo vazio
[33:11 - 33:12] Cat
[33:12 - 33:13] Ele mostra o conteúdo
[33:13 - 33:14] Nano
[33:14 - 33:15] A gente escreve
[33:15 - 33:16] Alguma coisa
[33:16 - 33:17] Dentro lá
[33:17 - 33:18] CP
[33:18 - 33:19] CP
[33:19 - 33:19] Copia
[33:19 - 33:20] MV
[33:20 - 33:20] Move
[33:20 - 33:21] RM
[33:21 - 33:23] Apaga
[33:23 - 33:23] Aí
[33:23 - 33:24] Menos R
[33:24 - 33:25] Copia sem volta
[33:25 - 33:27] Então é copia
[33:27 - 33:28] E já era
[33:28 - 33:30] Tem vários
[33:30 - 33:30] Aqui
[33:30 - 33:31] Uma coisa que
[33:31 - 33:31] Tipo
[33:31 - 33:33] Eu ainda não acho tão prático
[33:33 - 33:34] Mas
[33:34 - 33:35] Na verdade é prático sim
[33:35 - 33:36] Então se eu quisesse
[33:36 - 33:37] Escrever uma skill
[33:37 - 33:37] Aqui
[33:37 - 33:39] Eu estou dentro de skills
[33:39 - 33:40] A gente tem que criar
[33:40 - 33:41] A skill
[33:41 - 33:43] A lógica da skill é
[33:43 - 33:45] Você cria o diretório
[33:45 - 33:46] Que é o nome da skill
[33:46 - 33:47] E a skill em si
[33:47 - 33:49] É skill.md
[33:49 - 33:52] Então o nome da skill
[33:52 - 33:53] Ela é o nome do diretório
[33:53 - 33:56] Então ao invés de você utilizar o nano
[33:56 - 33:58] O nano é para criar arquivo
[33:58 - 33:59] Você tem que criar primeiro
[33:59 - 34:01] O mkdir
[34:01 - 34:02] Criar o diretório
[34:02 - 34:04] Aqui eu vou chamar
[34:04 - 34:06] A skill
[34:06 - 34:06] A skill
[34:06 - 34:07] É
[34:07 - 34:08] Vou chamar a skill
[34:08 - 34:09] De
[34:09 - 34:11] João
[34:11 - 34:12] Em homenagem
[34:12 - 34:14] Ao João Milani
[34:14 - 34:15] E depois vou dar
[34:15 - 34:16] E depois vou dar
[34:16 - 34:17] Dois
[34:17 - 34:18] Comandos
[34:18 - 34:19] Dois e
[34:19 - 34:21] E vou concatenar
[34:21 - 34:21] Já um comando
[34:21 - 34:22] Nano
[34:22 - 34:23] Escrever a
[34:23 - 34:25] Skill.md
[34:25 - 34:27] Abriu aqui a tela
[34:27 - 34:28] De edição
[34:28 - 34:30] Então agora a gente pode
[34:30 - 34:30] Sei lá
[34:30 - 34:32] Para você escrever o padrão
[34:32 - 34:32] Da skill
[34:32 - 34:34] É três traços
[34:34 - 34:35] Novamente aqui
[34:35 - 34:36] Três traços
[34:36 - 34:37] E aqui você bota
[34:37 - 34:39] Name
[34:39 - 34:41] Description
[34:41 - 34:44] Que é o básico
[34:44 - 34:45] Que vai carregar sempre
[34:45 - 34:48] E aqui você pode colocar também
[34:48 - 34:49] As tools
[34:49 - 34:50] Que a gente vai falar depois
[34:50 - 34:53] E de algumas outras configurações
[34:53 - 34:54] Você pode colocar fork
[34:54 - 34:56] Para ter um contexto próprio
[34:56 - 34:56] Enfim
[34:56 - 34:58] Tem configurações aqui
[34:58 - 34:58] Especialistas
[34:58 - 35:00] Abaixo disso aqui
[35:00 - 35:02] É terra de ninguém
[35:02 - 35:02] Você pode
[35:02 - 35:03] É o prompt
[35:03 - 35:05] Então aqui você pode colocar
[35:05 - 35:07] Personalidade
[35:07 - 35:10] Gente boa
[35:10 - 35:13] Mas fala bastante
[35:13 - 35:14] Tá ligado?
[35:14 - 35:14] Então
[35:14 - 35:15] Aqui é
[35:15 - 35:17] Mentira
[35:17 - 35:18] Agora você está
[35:18 - 35:19] Você está
[35:19 - 35:21] Você está objetivo pra caramba
[35:21 - 35:21] Então
[35:21 - 35:22] É sério
[35:22 - 35:24] Você está objetivo pra caramba mesmo
[35:24 - 35:25] Então aqui
[35:25 - 35:26] Gente boa
[35:26 - 35:26] Mas enfim
[35:26 - 35:27] Aí você vai criando
[35:27 - 35:28] Essa é a forma
[35:28 - 35:29] Aqui seria mais um processo
[35:29 - 35:31] Parecido de agente
[35:31 - 35:32] Mas é um pouco
[35:32 - 35:33] A mesma lógica
[35:33 - 35:35] A diferença do agente
[35:35 - 35:36] É que
[35:36 - 35:38] É um especialista
[35:38 - 35:38] O agente
[35:38 - 35:39] Você vai criar um especialista
[35:39 - 35:41] Onde é melhor
[35:41 - 35:42] Você
[35:42 - 35:43] Onde ele
[35:43 - 35:44] O contexto
[35:44 - 35:45] Do que ele vai fazer
[35:45 - 35:46] Não importa
[35:46 - 35:49] Para a sessão principal
[35:49 - 35:50] Tá?
[35:50 - 35:50] Então
[35:50 - 35:52] Quando que eu vou usar um agente
[35:52 - 35:53] E quando que eu vou
[35:53 - 35:55] Usar o próprio cloud
[35:55 - 35:55] Da sessão
[35:55 - 35:56] Que é aquele
[35:56 - 35:57] Quando você inicia o chat
[35:57 - 35:58] O agente
[35:58 - 35:59] Digamos que eu quero
[35:59 - 36:00] Pesquisar na internet
[36:00 - 36:01] Exemplo mais básico
[36:01 - 36:03] Quero fazer uma pesquisa
[36:03 - 36:03] Na internet
[36:03 - 36:05] E achar a documentação oficial
[36:05 - 36:06] O que que eu quero?
[36:06 - 36:07] Eu quero o conteúdo
[36:07 - 36:09] Da documentação oficial
[36:09 - 36:10] Eu não quero saber
[36:10 - 36:10] Os links
[36:10 - 36:11] Que ele vai acessar
[36:11 - 36:12] Aliás
[36:12 - 36:12] O link
[36:12 - 36:13] Correto
[36:13 - 36:13] Interessa
[36:13 - 36:14] Mas não interessa
[36:14 - 36:15] Quais tentativas
[36:15 - 36:16] Que ele fez
[36:16 - 36:17] Se ele tentou acessar
[36:17 - 36:18] E foi bloqueado
[36:18 - 36:20] Se ele pesquisou
[36:20 - 36:21] Também o repositório
[36:21 - 36:21] Lá do GitHub
[36:21 - 36:23] Isso não interessa
[36:23 - 36:24] Para o contexto
[36:24 - 36:25] Então
[36:25 - 36:26] Você cria um agente
[36:26 - 36:27] Especialista em pesquisa
[36:27 - 36:27] Na web
[36:27 - 36:29] Que ele vai só
[36:29 - 36:30] Jogar o conteúdo
[36:30 - 36:31] Para a gente
[36:31 - 36:32] A gente não quer
[36:32 - 36:32] Até poluir
[36:32 - 36:34] O nosso contexto
[36:34 - 36:34] Principal
[36:34 - 36:36] Com as tentativas
[36:36 - 36:36] E tarará
[36:36 - 36:37] Então
[36:37 - 36:38] Isso aí
[36:38 - 36:39] Aí pra gente
[36:39 - 36:40] Se a gente quiser salvar
[36:40 - 36:41] Isso aqui
[36:41 - 36:41] É ctrl o
[36:41 - 36:42] Enter
[36:42 - 36:44] E ctrl x
[36:44 - 36:45] Mas eu não quero salvar
[36:45 - 36:47] Vou só ctrl x
[36:47 - 36:47] E
[36:47 - 36:48] Aqui
[36:48 - 36:48] Vamos
[36:48 - 36:49] Save
[36:49 - 36:50] Não
[36:50 - 36:51] Então eu não quero não
[36:51 - 36:52] Beleza
[36:52 - 36:52] E aí
[36:52 - 36:53] Só que
[36:53 - 36:53] Vocês lembram
[36:53 - 36:55] Que eu criei o mkdir
[36:55 - 36:56] Ls
[36:56 - 36:57] Aparece lá
[36:57 - 36:58] O João
[36:58 - 36:59] Tá vendo ali
[36:59 - 36:59] O diretório João
[36:59 - 37:01] Tá ali
[37:01 - 37:01] Então
[37:01 - 37:03] Eu tenho que apagar ele
[37:03 - 37:03] Para não deixar o negócio
[37:03 - 37:05] Se eu não me engano
[37:05 - 37:06] Menos m
[37:06 - 37:07] Para diretório
[37:07 - 37:09] Ah
[37:09 - 37:10] Viajei
[37:10 - 37:10] Menos r
[37:10 - 37:15] Beleza
[37:15 - 37:16] Seu dls de novo
[37:16 - 37:17] O João sumiu
[37:17 - 37:18] Então
[37:18 - 37:19] É essa a lógica
[37:19 - 37:22] Continuando
[37:22 - 37:24] Essa parte aqui
[37:24 - 37:24] Mano
[37:24 - 37:25] Nem tenta gravar agora
[37:25 - 37:26] Isso aí
[37:26 - 37:26] Você pega no
[37:26 - 37:27] No
[37:27 - 37:28] No andamento
[37:28 - 37:29] Então
[37:29 - 37:30] Bota lá
[37:30 - 37:30] Se quiser
[37:30 - 37:31] Imprime um cartãozinho
[37:31 - 37:33] Deixa no canto ali
[37:33 - 37:33] Do computador
[37:33 - 37:34] E aí
[37:34 - 37:35] Você vai consultando
[37:35 - 37:35] Chega uma hora
[37:35 - 37:36] Que você pega
[37:36 - 37:43] Agora
[37:43 - 37:44] Essa parte
[37:44 - 37:44] Legal
[37:44 - 37:45] Essa parte aqui
[37:45 - 37:46] É importante
[37:46 - 37:47] Porque as vezes
[37:47 - 37:48] A gente passa
[37:48 - 37:49] Deixa passar batido
[37:49 - 37:50] E não presta atenção
[37:50 - 37:53] Cada tool
[37:53 - 37:54] É um super poder
[37:54 - 37:55] É um super poder
[37:55 - 37:56] Então lembra
[37:56 - 37:57] Que eu
[37:57 - 37:58] Quando eu estava criando
[37:58 - 37:58] Lá
[37:58 - 37:59] A skill
[37:59 - 37:59] João
[37:59 - 38:00] Eu tinha colocado
[38:00 - 38:01] Tool
[38:01 - 38:02] Cada tool
[38:02 - 38:03] Você
[38:03 - 38:04] A tool
[38:04 - 38:05] A tool que você coloca lá
[38:05 - 38:06] Ela é muito importante
[38:06 - 38:08] Porque isso vai determinar
[38:08 - 38:09] O que o agente
[38:09 - 38:10] Pode fazer
[38:10 - 38:13] E ajuda a ele se tornar
[38:13 - 38:16] Eficiente no que ele precisa fazer
[38:16 - 38:17] Então digamos que você
[38:17 - 38:20] É o agente lá de pesquisa
[38:20 - 38:21] Ou a skill
[38:21 - 38:21] Ou a skill de pesquisa
[38:21 - 38:23] Mas vamos colocar no contexto de agente
[38:23 - 38:24] Que é mais fácil de entender
[38:24 - 38:25] Você
[38:25 - 38:26] É um agente
[38:26 - 38:27] Que ele vai acessar a internet
[38:27 - 38:30] E salvar um documento
[38:30 - 38:30] Vai
[38:30 - 38:32] Ele vai escrever um documento
[38:32 - 38:33] Você
[38:33 - 38:34] Vai utilizar
[38:34 - 38:36] Tem uma tool específica
[38:36 - 38:37] Que é o web search
[38:37 - 38:39] Só que comumente
[38:39 - 38:40] Você também
[38:40 - 38:41] Dá junto
[38:41 - 38:42] O acesso de read
[38:42 - 38:42] Tá
[38:42 - 38:44] Então o read
[38:44 - 38:45] LS nem sempre
[38:45 - 38:47] Blob
[38:47 - 38:47] Ok
[38:47 - 38:49] E grip
[38:49 - 38:49] Também
[38:49 - 38:50] Então
[38:50 - 38:51] Pra que?
[38:51 - 38:52] Aqui a diferença é
[38:52 - 38:53] O read
[38:53 - 38:54] LS
[38:54 - 38:55] Glob
[38:55 - 38:56] E grip
[38:56 - 38:57] Ele olha pra dentro
[38:57 - 38:58] Do projeto
[38:58 - 38:58] Ele só tem acesso
[38:58 - 38:59] De leitura
[38:59 - 39:00] Isso aqui é bom
[39:00 - 39:01] Tá
[39:01 - 39:01] Então
[39:01 - 39:02] Geralmente
[39:02 - 39:03] Praticamente
[39:03 - 39:04] Todos os
[39:04 - 39:05] Casos
[39:05 - 39:06] Tirando casos
[39:06 - 39:07] Muito específicos
[39:07 - 39:08] Toda skill
[39:08 - 39:08] Ou todo agente
[39:08 - 39:09] Vai ter
[39:09 - 39:10] Pelo menos um deles
[39:10 - 39:11] Ele olha pra dentro
[39:11 - 39:12] E
[39:12 - 39:14] Aqui a web research
[39:14 - 39:15] Web search
[39:15 - 39:16] Olha pra fora
[39:16 - 39:16] Tá
[39:16 - 39:17] Então essa é a diferença
[39:17 - 39:18] Se você
[39:18 - 39:19] Ah então eu só vou colocar
[39:19 - 39:20] O web search
[39:20 - 39:21] Ele vai conseguir
[39:21 - 39:22] Fazer pesquisa
[39:22 - 39:22] Mas se você falou
[39:22 - 39:24] Que ele tem que salvar
[39:24 - 39:25] Isso em algum documento
[39:25 - 39:26] Ele não vai conseguir
[39:26 - 39:27] Porque ele não vai ter
[39:27 - 39:28] Acesso de leitura
[39:28 - 39:29] Então ele precisa saber
[39:29 - 39:30] Onde que ele vai salvar
[39:30 - 39:30] E
[39:30 - 39:31] Write
[39:31 - 39:32] Write né
[39:32 - 39:33] Pra ele escrever
[39:33 - 39:34] Nesse exemplo
[39:34 - 39:35] De
[39:35 - 39:36] De
[39:36 - 39:38] Criação de documento
[39:38 - 39:38] Ou
[39:38 - 39:39] Enfim
[39:39 - 39:40] Tem outras opções aqui
[39:40 - 39:42] Então vamos falar
[39:42 - 39:43] Especificamente
[39:43 - 39:43] Cada uma
[39:43 - 39:44] Read
[39:44 - 39:45] Lê o arquivo
[39:45 - 39:45] LS
[39:45 - 39:46] Lista
[39:46 - 39:47] A pasta
[39:47 - 39:48] Lista os arquivos
[39:48 - 39:49] Blob
[39:49 - 39:51] Glob na verdade
[39:51 - 39:52] Ele acha
[39:52 - 39:53] Por padrão
[39:53 - 39:54] Padrão
[39:54 - 39:54] Padrão
[39:54 - 39:55] Por exemplo
[39:55 - 39:56] Asterisco
[39:56 - 39:57] .py
[39:57 - 39:58] Alguma coisa assim
[39:58 - 39:59] Ele vai buscar
[39:59 - 40:00] Arquivos
[40:00 - 40:01] Num determinado padrão
[40:01 - 40:02] O
[40:02 - 40:02] Grap
[40:02 - 40:03] Ele busca
[40:03 - 40:04] Por rejex
[40:04 - 40:05] Então ele vai buscar
[40:05 - 40:06] Imagina que
[40:06 - 40:06] Pô
[40:06 - 40:07] Ele
[40:07 - 40:08] Ele quer
[40:08 - 40:09] Digamos
[40:09 - 40:09] Vai
[40:09 - 40:10] Ele usa direto
[40:10 - 40:11] Isso por exemplo
[40:11 - 40:12] Eu criei um projeto
[40:12 - 40:12] Lá
[40:12 - 40:13] E eu decidi
[40:13 - 40:14] No meio do projeto
[40:14 - 40:14] Que eu vou mudar
[40:14 - 40:15] O nome
[40:15 - 40:17] Do aplicativo
[40:17 - 40:18] Então não vai mais se chamar
[40:18 - 40:20] Igual aconteceu
[40:20 - 40:20] Moon
[40:20 - 40:21] Vai se chamar
[40:21 - 40:22] Ultron Chat
[40:22 - 40:23] Pô
[40:23 - 40:24] Imagina
[40:24 - 40:25] Eu posso fazer isso
[40:25 - 40:26] De várias formas
[40:26 - 40:26] Eu posso
[40:26 - 40:29] Utilizar
[40:29 - 40:29] O próprio
[40:29 - 40:30] VS Code
[40:30 - 40:30] Lá
[40:30 - 40:31] Que é mais fácil
[40:31 - 40:32] Mas se eu tiver
[40:32 - 40:33] Dentro do terminal
[40:33 - 40:34] Que é isso aqui
[40:34 - 40:36] Eu posso
[40:36 - 40:36] Primeiramente
[40:36 - 40:38] Utilizar o comando
[40:38 - 40:39] Grap
[40:39 - 40:40] Para
[40:40 - 40:40] Buscar
[40:40 - 40:42] O termo
[40:42 - 40:43] O termo
[40:43 - 40:43] Moon
[40:43 - 40:45] Dentro do projeto
[40:45 - 40:46] Inteiro
[40:46 - 40:47] E aí usar um comando
[40:47 - 40:48] Para substituir
[40:48 - 40:49] Toda vez que ele
[40:49 - 40:49] Encontrar o Moon
[40:49 - 40:50] Por
[40:50 - 40:52] O comando
[40:52 - 40:53] O trecho novo
[40:53 - 40:54] A string nova
[40:54 - 40:54] A string é texto
[40:54 - 40:55] Tá
[40:55 - 40:56] Então
[40:56 - 40:57] É
[40:57 - 40:58] Para isso você faz
[40:58 - 40:59] Para você conseguir
[40:59 - 41:00] Utilizar
[41:00 - 41:01] É só um exemplo
[41:01 - 41:02] De aplicação
[41:02 - 41:04] Fazer ações
[41:04 - 41:05] Ali mais rápida
[41:05 - 41:06] E cada um tem
[41:06 - 41:08] Um porquê de existir
[41:08 - 41:08] Escrita
[41:08 - 41:09] Write
[41:09 - 41:10] Edit
[41:10 - 41:10] Multi
[41:10 - 41:11] Edit
[41:11 - 41:12] Notebook
[41:12 - 41:12] Edit
[41:12 - 41:13] Write
[41:13 - 41:14] Escrever
[41:14 - 41:15] E sobrescrever
[41:15 - 41:16] Então ele vai conseguir
[41:16 - 41:18] Criar
[41:18 - 41:19] E mudar
[41:19 - 41:20] Arquivos
[41:20 - 41:21] O edit
[41:21 - 41:22] É apenas
[41:22 - 41:24] Edições cirúrgicas
[41:24 - 41:25] Ele não pode
[41:25 - 41:26] Criar arquivos
[41:26 - 41:27] E também não pode
[41:27 - 41:28] Substituir
[41:28 - 41:29] Simplesmente
[41:29 - 41:30] Um arquivo por outro
[41:30 - 41:31] Ele pode apenas
[41:31 - 41:32] Editar
[41:32 - 41:33] Arquivos existentes
[41:33 - 41:34] Multi
[41:34 - 41:35] Edit
[41:35 - 41:35] Ele
[41:35 - 41:36] Você permite
[41:36 - 41:37] Várias edições
[41:37 - 41:37] Tá
[41:37 - 41:38] Se eu não me engano
[41:38 - 41:39] Simultâneas
[41:39 - 41:41] Não me lembro exatamente
[41:41 - 41:42] Notebook edit
[41:42 - 41:44] É específico
[41:44 - 41:44] Para
[41:44 - 41:46] Jupyter Notebook
[41:46 - 41:46] Tá
[41:46 - 41:47] Então é um
[41:47 - 41:48] Isso aqui é mais
[41:48 - 41:50] Pouco utilizado
[41:50 - 41:50] É mais
[41:50 - 41:51] Eu geralmente
[41:51 - 41:52] Utilizava mais
[41:52 - 41:52] Quando eu estava
[41:52 - 41:53] Aprendendo
[41:53 - 41:55] Porque aí você consegue
[41:55 - 41:56] Executar
[41:56 - 41:56] Cada linha
[41:56 - 41:57] E ver se dá erro
[41:57 - 41:58] Ou não
[41:58 - 42:00] E execução
[42:00 - 42:02] As tools de execução
[42:02 - 42:02] Dash
[42:02 - 42:03] Ele roda
[42:03 - 42:04] Comandos
[42:04 - 42:05] Shell
[42:05 - 42:06] Então ele
[42:06 - 42:07] Por exemplo
[42:07 - 42:09] Teve um caso lá
[42:09 - 42:10] Que eu estava
[42:10 - 42:11] Eu estava
[42:11 - 42:13] Fazendo lá
[42:13 - 42:13] Um projeto
[42:13 - 42:14] Que estava com
[42:14 - 42:15] MCP
[42:15 - 42:16] Do Supabase
[42:16 - 42:17] E aí
[42:17 - 42:18] Pelo MCP
[42:18 - 42:19] Do Supabase
[42:19 - 42:20] Não tinha
[42:20 - 42:21] A ação necessária
[42:21 - 42:23] Aí ele falou
[42:23 - 42:24] Você tem que fazer manualmente
[42:24 - 42:25] Aí eu falei
[42:25 - 42:25] Não
[42:25 - 42:26] Utiliza comando bash
[42:26 - 42:27] Aí ele falou
[42:27 - 42:28] Beleza
[42:28 - 42:28] Vou usar
[42:28 - 42:29] Aí funcionou
[42:29 - 42:30] Então o comando bash
[42:30 - 42:31] Permite que a IA
[42:31 - 42:32] Execute
[42:32 - 42:33] Ações
[42:33 - 42:34] Por linha de comando
[42:34 - 42:36] Bash output
[42:36 - 42:37] Ele lê o output
[42:37 - 42:38] Em background
[42:38 - 42:39] BG
[42:39 - 42:40] Background
[42:40 - 42:41] Geralmente
[42:41 - 42:42] Quando você vê BG
[42:42 - 42:43] É sempre background
[42:43 - 42:45] Então ele lê o output
[42:45 - 42:46] E que o bash
[42:46 - 42:48] Ele mata um processo
[42:48 - 42:49] Então imagina que
[42:49 - 42:49] Pô
[42:49 - 42:51] Executou lá uma ação
[42:51 - 42:52] E aquele processo
[42:52 - 42:52] Está em looping
[42:52 - 42:53] O negócio
[42:53 - 42:54] Não sai de lá
[42:54 - 42:56] E está no mesmo status
[42:56 - 42:57] E está em looping
[42:57 - 42:58] Ele executa
[42:58 - 42:59] Ou você mesmo
[42:59 - 43:00] Executa
[43:00 - 43:01] Para todos esses comandos
[43:01 - 43:02] Aqui que vocês estão vendo
[43:02 - 43:03] Talvez tirando
[43:03 - 43:04] Websearch
[43:04 - 43:05] E Webfish
[43:05 - 43:05] Fitch
[43:05 - 43:06] Sei lá
[43:06 - 43:09] Você executa no terminal
[43:09 - 43:11] Aqui é nativo do Cloud Code
[43:11 - 43:13] E orquestração
[43:13 - 43:14] Task
[43:14 - 43:16] Ele pode despachar
[43:16 - 43:17] Aquila a ação
[43:17 - 43:18] Para um outro agente
[43:18 - 43:19] Então aqui a gente está falando
[43:19 - 43:20] De agents
[43:20 - 43:22] E todo o write
[43:22 - 43:23] Ele lista tarefas
[43:23 - 43:24] E slash command
[43:24 - 43:27] Ele pode ativar
[43:27 - 43:28] Comandos personalizados
[43:28 - 43:29] Skills personalizados
[43:29 - 43:31] Que você criar
[43:31 - 43:32] Tá
[43:32 - 43:33] Essa parte aqui
[43:33 - 43:34] Alguma dúvida
[43:34 - 43:38] Mais conceitual
[43:38 - 43:39] Decorar
[43:39 - 43:40] Pô
[43:40 - 43:41] Dificilmente decora agora
[43:41 - 43:41] Tá
[43:41 - 43:44] Mas se você não entendeu
[43:44 - 43:45] A diferença exatamente
[43:45 - 43:46] De um para o outro
[43:46 - 43:51] Eu acho que está bem
[43:51 - 43:53] Usando o dia a dia
[43:53 - 43:55] Ah com certeza
[43:55 - 43:57] Mas como eu falei
[43:57 - 43:58] Eu vou mandar o link da apostila
[43:58 - 43:59] Depois
[43:59 - 44:01] Então
[44:01 - 44:03] Então aqui
[44:03 - 44:04] Arquivos ocultos
[44:04 - 44:05] Que a gente já falou um pouco
[44:05 - 44:06] .cloud
[44:06 - 44:06] .git
[44:06 - 44:07] .env
[44:07 - 44:07] .env
[44:07 - 44:08] .env
[44:08 - 44:09] .env
[44:09 - 44:11] São arquivos muito importantes
[44:11 - 44:12] Principalmente esses dois aqui
[44:12 - 44:14] Quando a gente vai desenvolver projeto
[44:14 - 44:15] Que é o .env
[44:15 - 44:16] E o gitignore
[44:16 - 44:17] Você pô
[44:17 - 44:18] Todo dia
[44:18 - 44:20] A cada minuto
[44:20 - 44:22] Alguém faz um commit
[44:22 - 44:22] Do env
[44:22 - 44:23] Lá no github
[44:23 - 44:26] E tem programas especializados
[44:26 - 44:26] Em rodar
[44:26 - 44:28] Buscando
[44:28 - 44:29] Buscando
[44:29 - 44:30] Arquivos env
[44:30 - 44:31] Nos diretórios
[44:31 - 44:32] Porque você consegue pegar
[44:32 - 44:33] A chave
[44:33 - 44:33] De API
[44:33 - 44:34] De alguém
[44:34 - 44:36] E aí você bota na sua aplicação
[44:36 - 44:36] Fica
[44:36 - 44:37] Mota em pão
[44:37 - 44:38] Rodando lá de graça
[44:38 - 44:39] E a pessoa
[44:39 - 44:40] Depois vai ver a conta
[44:40 - 44:41] Ela
[44:41 - 44:42] Já
[44:42 - 44:42] Pô
[44:42 - 44:43] Já é tarde
[44:43 - 44:44] Então
[44:44 - 44:44] Nunca
[44:44 - 44:45] Commit
[44:45 - 44:46] O seu
[44:46 - 44:47] Commit
[44:47 - 44:48] É
[44:48 - 44:49] Empacotar
[44:49 - 44:49] Tá
[44:49 - 44:51] Então quando a gente vai falar de github
[44:51 - 44:53] Nós temos o git add
[44:53 - 44:55] Que é pra adicionar
[44:55 - 44:55] Aqueles
[44:55 - 44:57] Aqui é adicionar
[44:57 - 44:58] O que você quer enviar
[44:58 - 45:00] O git commit
[45:00 - 45:02] Ele empacota aquilo
[45:02 - 45:03] Coloca aí
[45:03 - 45:04] Como se fosse um negócio de carta
[45:04 - 45:06] O git add
[45:06 - 45:07] Ele pega a carta
[45:07 - 45:08] O git commit
[45:08 - 45:10] Ele bota dentro do envelope
[45:10 - 45:11] Escreve o remetente
[45:11 - 45:13] Coloca ali mensagens
[45:13 - 45:14] Pra onde ele vai
[45:14 - 45:14] Qual é o nome
[45:14 - 45:15] Enfim
[45:15 - 45:17] E o git push
[45:17 - 45:17] Ele envia
[45:17 - 45:18] Tá
[45:18 - 45:19] Tem outros comandos
[45:19 - 45:20] Git merge
[45:20 - 45:20] Enfim
[45:20 - 45:21] Mas a gente não vai falar disso hoje
[45:21 - 45:23] Então
[45:23 - 45:24] O git check out
[45:24 - 45:24] Tem vários
[45:24 - 45:26] Que são muito úteis
[45:26 - 45:27] Mas aí fica pra parte
[45:27 - 45:28] Mais especializada
[45:28 - 45:30] Então
[45:30 - 45:31] Temos o ponto
[45:31 - 45:31] Cloud
[45:31 - 45:32] Ponto git
[45:32 - 45:33] Ponto env
[45:33 - 45:34] E o ponto ignore
[45:34 - 45:35] O git
[45:35 - 45:37] O ponto git ignore
[45:37 - 45:38] É onde você coloca
[45:38 - 45:39] Os arquivos
[45:39 - 45:40] Que você não quer
[45:40 - 45:41] Que sejam enviados
[45:41 - 45:42] Pro seu repositório
[45:42 - 45:43] Tá
[45:43 - 45:44] Então
[45:44 - 45:45] O repositório
[45:45 - 45:45] É aquele link
[45:45 - 45:46] Do github
[45:46 - 45:47] E aí
[45:47 - 45:47] Por que
[45:47 - 45:47] Ah
[45:47 - 45:48] Mas por que
[45:48 - 45:49] Que alguém faz isso
[45:49 - 45:49] Porque muitas das vezes
[45:49 - 45:50] Você tem o seu
[45:50 - 45:51] O seu repositório
[45:51 - 45:52] Ele é público
[45:52 - 45:52] Ou seja
[45:52 - 45:54] Qualquer pessoa pode acessar
[45:54 - 45:56] E se você manda o seu env
[45:56 - 45:56] Pra lá
[45:56 - 45:57] Você vai
[45:57 - 45:59] Ter postado
[45:59 - 46:00] Suas credenciais
[46:00 - 46:01] Se o seu repositório
[46:01 - 46:03] Ele é privado
[46:03 - 46:04] Menos risco
[46:04 - 46:04] Porém
[46:04 - 46:05] Mesmo assim
[46:05 - 46:06] Nunca é bom
[46:06 - 46:08] Você enviar
[46:08 - 46:09] O ponto env
[46:09 - 46:10] O arquivo env
[46:10 - 46:11] Porque
[46:11 - 46:12] Digamos que um dia
[46:12 - 46:13] Você decida
[46:13 - 46:13] Abrir o repositório
[46:13 - 46:15] Aquele arquivo env
[46:15 - 46:15] Mesmo você apagar
[46:15 - 46:16] Ele fica no histórico
[46:16 - 46:17] Então
[46:17 - 46:19] Tem consequências
[46:19 - 46:19] Que não são boas
[46:19 - 46:21] Tem como resolver depois
[46:21 - 46:22] Mas enfim
[46:22 - 46:22] Não é pra agora
[46:22 - 46:23] Então
[46:23 - 46:25] Você roda ls
[46:25 - 46:26] Não vê
[46:26 - 46:27] O ponto cloud
[46:27 - 46:28] Acha que sumiu
[46:28 - 46:29] Ou que o arquivo
[46:29 - 46:29] Não existe
[46:29 - 46:30] Mas ele tá lá
[46:30 - 46:32] Você usa o ns.la
[46:32 - 46:33] Ou o ls
[46:33 - 46:35] O ls
[46:35 - 46:36] Traço a
[46:36 - 46:37] Ele vai
[46:37 - 46:38] Mostrar os arquivos
[46:38 - 46:39] Que a gente já viu
[46:39 - 46:39] Na prática
[46:39 - 46:42] Aí
[46:42 - 46:43] Temos o arquivo env
[46:43 - 46:44] Ele é o cofre
[46:44 - 46:45] Do projeto
[46:45 - 46:46] Chaves
[46:46 - 46:47] De APIs
[46:47 - 46:48] Elas
[46:48 - 46:49] Chaves de APIs
[46:49 - 46:50] E senhas
[46:50 - 46:51] Não ficam no código
[46:51 - 46:51] Ficam no arquivo
[46:51 - 46:52] Separado
[46:52 - 46:53] Fora do git
[46:53 - 46:54] Então
[46:54 - 46:55] O arquivo .env
[46:55 - 46:56] Nunca vai pro git
[46:56 - 46:56] Que eu já falei
[46:56 - 46:57] Sempre adicione
[46:57 - 46:58] No git ignore
[46:58 - 47:00] Git ignore
[47:00 - 47:01] E
[47:01 - 47:02] Ele é o cofre
[47:02 - 47:03] Funcionário
[47:03 - 47:04] Sabe que existe
[47:04 - 47:05] Sabem quando usar
[47:05 - 47:06] Mas a combinação
[47:06 - 47:07] Fica fora do manual
[47:07 - 47:08] Então
[47:08 - 47:09] Inclusive
[47:09 - 47:11] Dentro das settings
[47:11 - 47:12] Você pode definir
[47:12 - 47:12] Se você quer
[47:12 - 47:13] Que o cloud
[47:13 - 47:14] Tenha acesso
[47:14 - 47:16] Ao seu env
[47:16 - 47:17] Ou não
[47:17 - 47:17] Então
[47:17 - 47:19] Você pode definir
[47:19 - 47:19] Isso lá
[47:19 - 47:20] No settings
[47:20 - 47:21] E aqui tá um formato
[47:21 - 47:22] As API
[47:22 - 47:23] As API keys
[47:23 - 47:24] Então
[47:24 - 47:24] Stripe
[47:24 - 47:25] Database
[47:25 - 47:25] Database
[47:25 - 47:26] URL
[47:26 - 47:28] Antropic
[47:28 - 47:28] API key
[47:28 - 47:29] Então
[47:29 - 47:30] E aqui no git ignore
[47:30 - 47:31] Você coloca
[47:31 - 47:31] Os arquivos
[47:31 - 47:32] Que você não quer enviar
[47:32 - 47:41] E o git
[47:41 - 47:41] E o git
[47:41 - 47:42] É a máquina
[47:42 - 47:42] Do tempo
[47:42 - 47:43] Tá
[47:43 - 47:44] Então
[47:44 - 47:45] Você
[47:45 - 47:46] Aqui são os comandos
[47:46 - 47:46] Básicos
[47:46 - 47:47] Pra você
[47:47 - 47:49] Iniciar o repositório
[47:49 - 47:50] Você cria
[47:50 - 47:51] Você cria lá no github
[47:51 - 47:52] Primeiro
[47:52 - 47:53] E você utiliza
[47:53 - 47:54] O git nit
[47:54 - 47:55] Pra ele
[47:55 - 47:56] Iniciar
[47:56 - 47:57] Então ele vai salvar
[47:57 - 47:58] O ponto git
[47:58 - 48:00] O ponto git
[48:00 - 48:01] Dentro do seu sistema
[48:01 - 48:02] Quando você inicia
[48:02 - 48:03] Git status
[48:03 - 48:04] Pra você ver
[48:04 - 48:05] O que mudou
[48:05 - 48:06] Em relação
[48:06 - 48:07] Ao repositório local
[48:07 - 48:08] Então
[48:08 - 48:08] Pô
[48:08 - 48:10] Você colocou lá
[48:10 - 48:11] Você enviou um git
[48:11 - 48:12] E aí você editou
[48:12 - 48:12] Um arquivo localmente
[48:12 - 48:13] Git status
[48:13 - 48:14] Ele vai apontar
[48:14 - 48:15] O que tem de diferente
[48:15 - 48:16] Git add
[48:16 - 48:17] Ele prepara
[48:17 - 48:19] Ele adiciona os arquivos
[48:19 - 48:19] Pro commit
[48:19 - 48:20] Que o commit
[48:20 - 48:21] É essa parte
[48:21 - 48:21] Que eu falei
[48:21 - 48:23] Que é empacotar
[48:23 - 48:24] Colocar endereço
[48:24 - 48:24] Que é
[48:24 - 48:25] Que geralmente
[48:25 - 48:26] Quando você vai fazer
[48:26 - 48:27] O git commit
[48:27 - 48:28] Menos m
[48:28 - 48:29] É importante
[48:29 - 48:30] Você colocar
[48:30 - 48:31] Uma descrição
[48:31 - 48:31] Daquilo
[48:31 - 48:33] Que você tá enviando
[48:33 - 48:34] Fica muito mais fácil
[48:34 - 48:34] Você entender
[48:34 - 48:35] Depois o que foi feito
[48:35 - 48:37] Hoje
[48:37 - 48:37] Quando você
[48:37 - 48:39] Como o Cloud Code
[48:39 - 48:39] É muito mais fácil
[48:39 - 48:40] Você pedir
[48:40 - 48:41] Pra ele fazer
[48:41 - 48:42] Porque ele já gera
[48:42 - 48:44] Uma descrição
[48:44 - 48:46] Extremamente descritiva
[48:46 - 48:47] Pô
[48:47 - 48:47] Quem nunca
[48:47 - 48:48] Eu ontem
[48:48 - 48:49] Três horas da manhã
[48:49 - 48:51] Fazer um commit
[48:51 - 48:52] Git add
[48:52 - 48:53] Git
[48:53 - 48:54] Git add
[48:54 - 48:54] Ponto
[48:54 - 48:55] Que vai tudo
[48:55 - 48:56] É
[48:56 - 48:56] Nem
[48:56 - 48:57] O certo é você
[48:57 - 48:59] Fazer o git add
[48:59 - 49:00] E o caminho exato
[49:00 - 49:00] Do arquivo
[49:00 - 49:01] Que você vai enviar
[49:01 - 49:03] Pra você saber
[49:03 - 49:04] E poder voltar
[49:04 - 49:04] No tempo
[49:04 - 49:05] Igual fala aqui
[49:05 - 49:06] Caso você queira
[49:06 - 49:08] Mas pô
[49:08 - 49:09] Git add
[49:09 - 49:09] Que vai tudo
[49:09 - 49:10] Ele pega
[49:10 - 49:11] Tudo junto
[49:11 - 49:12] Git commit
[49:12 - 49:13] Menos m
[49:13 - 49:15] Aí você bota
[49:15 - 49:16] Lá o endereço
[49:16 - 49:17] Você coloca
[49:17 - 49:18] Qualquer coisa
[49:18 - 49:19] Você dá um tapa
[49:19 - 49:19] No teclado
[49:19 - 49:21] E envia
[49:21 - 49:22] Que aí você já
[49:22 - 49:22] Tá cansado
[49:22 - 49:23] Mas isso é ruim
[49:23 - 49:24] Depois pra você entender
[49:24 - 49:24] O que você fez
[49:24 - 49:26] E git push
[49:26 - 49:26] Ele envia
[49:26 - 49:27] Você pode enviar
[49:27 - 49:28] Pro
[49:28 - 49:29] Diretório principal
[49:29 - 49:30] Git push
[49:30 - 49:31] Origin main
[49:31 - 49:32] Se for main
[49:32 - 49:33] O seu diretório principal
[49:33 - 49:34] Ou você pode
[49:34 - 49:35] Criar um branch
[49:35 - 49:36] Que nós chamamos
[49:36 - 49:37] Que é como se fosse
[49:37 - 49:39] Uma ramificação
[49:39 - 49:40] Pra depois
[49:40 - 49:41] Você fazer um merge
[49:41 - 49:42] Que é
[49:42 - 49:43] Depois de estar tudo certo
[49:43 - 49:44] Você junta os dois
[49:44 - 49:45] Que é
[49:45 - 49:46] É pra você
[49:46 - 49:47] Enfim
[49:47 - 49:47] Imagina que você
[49:47 - 49:48] Tá em uma equipe
[49:48 - 49:50] Todo mundo mandando
[49:50 - 49:51] Git push
[49:51 - 49:52] Origin main
[49:52 - 49:54] E aí
[49:54 - 49:54] Pô
[49:54 - 49:55] Vira uma zona
[49:55 - 49:56] Todo mundo
[49:56 - 49:57] Tá mandando lá
[49:57 - 49:57] E
[49:57 - 49:58] É
[49:58 - 49:58] Às vezes
[49:58 - 50:00] O cara manda um negócio
[50:00 - 50:00] Que tá errado
[50:00 - 50:01] Aí você tá editando
[50:01 - 50:02] Outra parada
[50:02 - 50:02] E o bug
[50:02 - 50:03] Que ele criou
[50:03 - 50:04] Vai interferir
[50:04 - 50:04] Enfim
[50:04 - 50:05] Então cria-se
[50:05 - 50:06] Branches
[50:06 - 50:07] Pra que depois
[50:07 - 50:08] Faça ali
[50:08 - 50:09] A verificação
[50:09 - 50:10] Se tá correto
[50:10 - 50:10] E aí sim
[50:10 - 50:11] Você junte
[50:11 - 50:12] No projeto
[50:12 - 50:13] Final
[50:13 - 50:15] E agora sim
[50:15 - 50:16] Cloudion
[50:16 - 50:17] Vamos falar do
[50:17 - 50:18] Cloudion Code
[50:18 - 50:20] Então instalação
[50:20 - 50:21] Pasta mágica
[50:21 - 50:22] Memória do projeto
[50:22 - 50:22] Comandos
[50:22 - 50:24] Vamos lá
[50:24 - 50:25] Por que não usar
[50:25 - 50:25] O Cloud
[50:25 - 50:26] Só o Cloud AI
[50:26 - 50:27] Aqui a gente já falou
[50:27 - 50:28] Ele é mais focado
[50:28 - 50:29] Ali na conversação
[50:29 - 50:31] E dá mais trabalho
[50:31 - 50:32] Você ficar copiando
[50:32 - 50:33] E colando
[50:33 - 50:34] Arquivos lá
[50:34 - 50:34] Ou fazendo upload
[50:34 - 50:35] Enfim
[50:35 - 50:36] Cloud Code
[50:36 - 50:37] Ele consegue ler
[50:37 - 50:38] Os arquivos direto
[50:38 - 50:38] Ele edita
[50:38 - 50:40] Roda comandos
[50:40 - 50:42] Memória persistente
[50:42 - 50:43] Você pode automatizar
[50:43 - 50:43] Execuções
[50:43 - 50:45] Então cria lá um hook
[50:45 - 50:47] Pra ele salvar a documentação
[50:47 - 50:48] Teve até um cara
[50:48 - 50:49] Que perguntou lá
[50:49 - 50:50] No treinamento
[50:50 - 50:51] Ele perguntou
[50:51 - 50:51] Eu não entendi
[50:51 - 50:53] Para que serve os docs
[50:53 - 50:55] E como mantém ele atualizado
[50:55 - 50:58] Aí eu falei pra ele
[50:58 - 50:58] Eu falei
[50:58 - 50:59] O doc é um arquivo
[50:59 - 51:00] Apenas de leitura
[51:00 - 51:02] Pra você documentar
[51:02 - 51:02] Tudo que está sendo feito
[51:02 - 51:05] E pra você atualizar
[51:05 - 51:07] Ou você pode pedir
[51:07 - 51:08] Pra IA automaticamente
[51:08 - 51:10] A IA fazer isso pra você
[51:10 - 51:11] Depois de finalizar
[51:11 - 51:11] Alguma coisa
[51:11 - 51:13] Mas pra você
[51:13 - 51:14] Não esquecer
[51:14 - 51:15] Você pode criar um hook
[51:15 - 51:16] Que o hook
[51:16 - 51:17] Ele vai
[51:17 - 51:18] Tem dois
[51:18 - 51:18] A gente vai falar
[51:18 - 51:19] Acho que não falar de hook
[51:19 - 51:20] Nesse negócio
[51:20 - 51:21] Nessa apresentação
[51:21 - 51:23] Porque é um pouco
[51:23 - 51:23] Mais avançado
[51:23 - 51:24] Mas só de curiosidade
[51:24 - 51:25] O hook
[51:25 - 51:26] Você coloca
[51:26 - 51:26] Tem
[51:26 - 51:27] Acho que tem
[51:27 - 51:29] Dois ou três tipos
[51:29 - 51:30] Mas dois principais
[51:30 - 51:31] Com certeza
[51:31 - 51:32] Que é o
[51:32 - 51:33] Pre-to-use
[51:33 - 51:34] E post-to-use
[51:34 - 51:35] Então o pré
[51:35 - 51:36] Ele vai lembrar
[51:36 - 51:36] IA
[51:36 - 51:38] Antes dela fazer
[51:38 - 51:39] Alguma ação
[51:39 - 51:40] E o post-to-use
[51:40 - 51:42] Ele vai avisar
[51:42 - 51:42] IA
[51:42 - 51:44] Após ela executar
[51:44 - 51:44] Uma ação
[51:44 - 51:45] Então se ela
[51:45 - 51:46] Aditou um arquivo
[51:46 - 51:47] Vai aparecer lá
[51:47 - 51:48] Ó
[51:48 - 51:48] Lembra
[51:48 - 51:49] Verifica se você
[51:49 - 51:50] Precisa atualizar
[51:50 - 51:51] A documentação
[51:51 - 51:52] Então isso vai ficar
[51:52 - 51:52] Automático
[51:52 - 51:54] Você consegue definir isso
[51:54 - 51:55] E você
[51:55 - 51:56] Configura o hook
[51:56 - 51:57] Dentro de
[51:57 - 51:58] .cloud
[51:58 - 51:59] Barra hooks
[51:59 - 51:59] E aí
[51:59 - 52:00] Barra o
[52:00 - 52:01] Que você quer criar
[52:01 - 52:02] É um arquivo
[52:02 - 52:03] .sh
[52:03 - 52:04] Ele é
[52:04 - 52:05] Ou também
[52:05 - 52:05] JS
[52:05 - 52:07] Depende da complexidade
[52:07 - 52:09] E esse arquivo
[52:09 - 52:09] Ele é diferente
[52:09 - 52:10] Ele é realmente
[52:10 - 52:11] Ele é realmente código
[52:11 - 52:12] Então
[52:12 - 52:14] Ele precisa ter uma estrutura
[52:14 - 52:15] E precisa estar correto
[52:15 - 52:16] Aí pra
[52:16 - 52:17] Eu recomendo
[52:17 - 52:18] Utilizar IA
[52:18 - 52:19] Pra você criar ele
[52:19 - 52:20] Que aí é mais fácil
[52:20 - 52:21] Ao invés de ficar codando
[52:21 - 52:22] Lá
[52:22 - 52:23] Enfim
[52:23 - 52:24] E aí
[52:24 - 52:25] E aí
[52:25 - 52:26] Você coloca
[52:26 - 52:27] Referencia ele
[52:27 - 52:29] No settings.json
[52:29 - 52:30] Tá
[52:30 - 52:31] Então tem que colocar lá
[52:31 - 52:32] Pra IA saber
[52:32 - 52:33] Que existe o arquivo
[52:33 - 52:35] Então
[52:35 - 52:36] Cloud Code
[52:36 - 52:37] Para não programadores
[52:37 - 52:39] Imagine que ele é um estagiário
[52:39 - 52:40] Brilhante
[52:40 - 52:41] Ele é um programador sênior
[52:41 - 52:43] Ele já leu a internet inteira
[52:43 - 52:44] Tem acesso
[52:44 - 52:45] A sua mesa
[52:45 - 52:47] Sempre pergunta
[52:47 - 52:48] Antes de coisas sérias
[52:48 - 52:49] E esquece
[52:49 - 52:51] Quando vai embora
[52:51 - 52:52] Um estagiário brilhante
[52:52 - 52:53] Então
[52:53 - 52:55] Pode contratar
[52:55 - 52:57] E ele pode contratar especialistas
[52:57 - 52:58] Que são sub-agents
[52:58 - 53:00] A galera fala
[53:00 - 53:01] Agents
[53:01 - 53:01] Agents
[53:01 - 53:02] Team Agents
[53:02 - 53:03] Mas o termo oficial
[53:03 - 53:04] Da Antropic
[53:04 - 53:05] É sub-agents
[53:05 - 53:05] Tá
[53:05 - 53:07] Porque ela considera
[53:07 - 53:08] O próprio Cloud Code
[53:08 - 53:09] Da sessão
[53:09 - 53:10] Como um agent
[53:10 - 53:11] O oficial
[53:11 - 53:13] Então
[53:13 - 53:15] Estagiários especializados
[53:15 - 53:15] No que ele chama
[53:15 - 53:18] Com contextos específicos
[53:18 - 53:19] Então
[53:19 - 53:20] Imagina que
[53:20 - 53:20] Pô
[53:20 - 53:20] Você tá lá
[53:20 - 53:21] Desenvolvendo
[53:21 - 53:22] Você tá estressado
[53:22 - 53:22] O dia inteiro
[53:22 - 53:23] E aí
[53:23 - 53:25] Você quer resolver um problema
[53:25 - 53:26] E você já não tem
[53:26 - 53:28] Cabeça pra fazer aquilo
[53:28 - 53:29] Você chama um sub-agent
[53:29 - 53:30] Ele vai estar com a cabeça
[53:30 - 53:31] Fresca
[53:31 - 53:32] Fora do contexto
[53:32 - 53:32] E vai
[53:32 - 53:34] Às vezes
[53:34 - 53:35] Olhar por um outro ângulo
[53:35 - 53:36] Que você não viu
[53:36 - 53:39] Então aqui
[53:39 - 53:40] Três comandos
[53:40 - 53:41] Que você
[53:41 - 53:42] Quer?
[53:42 - 53:43] Três comandos
[53:43 - 53:43] Que você está usando
[53:43 - 53:45] Instalar
[53:45 - 53:45] Então
[53:45 - 53:46] Vou só dar um zoom
[53:46 - 53:46] Aqui
[53:46 - 53:49] Não funciona o zoom
[53:49 - 53:51] Então
[53:51 - 53:52] Aqui
[53:52 - 53:53] NPM
[53:53 - 53:54] Install
[53:54 - 53:54] Menor G
[53:54 - 53:55] Antropic
[53:55 - 53:56] AI
[53:56 - 53:56] Cloud Code
[53:56 - 53:57] Ele
[53:57 - 53:57] Ele
[53:57 - 53:57] Ele
[53:57 - 54:00] Quebrou linha
[54:00 - 54:01] Aqui
[54:01 - 54:02] Mas
[54:02 - 54:03] O comando
[54:03 - 54:06] É
[54:06 - 54:07] NPM
[54:07 - 54:10] Ou
[54:10 - 54:11] PNPM
[54:11 - 54:13] Depende do que você está usando
[54:13 - 54:14] Tem outros também
[54:14 - 54:14] Install
[54:14 - 54:16] Menor G
[54:16 - 54:16] Menor G
[54:16 - 54:17] Arroba
[54:17 - 54:21] Antropic
[54:21 - 54:23] Traço AI
[54:23 - 54:24] Barra
[54:24 - 54:26] Cloud
[54:26 - 54:27] Code
[54:27 - 54:28] Beleza?
[54:28 - 54:29] Aqui
[54:29 - 54:29] Aqui
[54:29 - 54:29] Não vou instalar
[54:29 - 54:30] Mas seria
[54:30 - 54:31] Essa linha
[54:31 - 54:31] Aqui de comando
[54:31 - 54:34] Inclusive
[54:34 - 54:35] Às vezes
[54:35 - 54:35] Muita gente
[54:35 - 54:36] Instala o cloud
[54:36 - 54:37] Em várias partes
[54:37 - 54:39] Do projeto
[54:39 - 54:39] Instala
[54:39 - 54:40] Na raiz
[54:40 - 54:41] Depois instala
[54:41 - 54:45] Então
[54:45 - 54:46] O NPM
[54:46 - 54:47] Ele é
[54:47 - 54:48] Ele é um
[54:48 - 54:48] Putz
[54:48 - 54:50] O NPM
[54:50 - 54:50] Ele é
[54:50 - 54:51] Um negócio
[54:51 - 54:51] Muito gigante
[54:51 - 54:53] Então o que foi hackeado
[54:53 - 54:53] É uma
[54:53 - 54:54] Um pacote
[54:54 - 54:55] Digamos assim
[54:55 - 54:56] Então
[54:56 - 54:57] Isso já aconteceu
[54:57 - 54:58] Outras vezes
[54:58 - 54:58] Não
[54:58 - 54:59] O NPM
[54:59 - 55:00] Em si
[55:00 - 55:01] Ele não foi hackeado
[55:01 - 55:02] O que foi hackeado
[55:02 - 55:03] É o pacote
[55:03 - 55:04] Lá dentro do NPM
[55:04 - 55:05] Por exemplo
[55:05 - 55:07] Eu criei uma vez
[55:07 - 55:08] O PIP
[55:08 - 55:10] É o equivalente
[55:10 - 55:11] Ao NPM
[55:11 - 55:12] Só que pra Python
[55:12 - 55:13] Tá
[55:13 - 55:13] Então
[55:13 - 55:15] Eu criei uma vez
[55:15 - 55:16] Um pacote
[55:16 - 55:17] Que você podia instalar
[55:17 - 55:19] Se eu não me engano
[55:19 - 55:19] Era
[55:19 - 55:20] Era
[55:20 - 55:22] B, M, M, I
[55:22 - 55:22] Eu não lembro
[55:22 - 55:23] Não lembro
[55:23 - 55:24] M, I
[55:24 - 55:25] Acho que era um pacote
[55:25 - 55:27] Que você conseguia instalar
[55:27 - 55:28] Por PIP
[55:28 - 55:29] Instal
[55:29 - 55:31] PIP
[55:31 - 55:31] Instal
[55:31 - 55:32] M, I
[55:32 - 55:32] E aí
[55:32 - 55:33] Ele era
[55:33 - 55:35] Era uma ramificação
[55:35 - 55:36] Daqueles
[55:36 - 55:37] Agentes
[55:37 - 55:38] Que hoje em dia
[55:38 - 55:39] Ele quase ninguém mais fala
[55:39 - 55:40] Aquele framework
[55:40 - 55:41] Lá do
[55:41 - 55:42] O cara que também chama João
[55:42 - 55:43] Esqueci o nome do framework
[55:43 - 55:44] Você lembra
[55:44 - 55:45] O João
[55:45 - 55:47] Crew AI
[55:47 - 55:48] Lembra aí
[55:48 - 55:49] Crew AI
[55:49 - 55:49] Isso é
[55:49 - 55:51] Crew AI
[55:51 - 55:51] Que é
[55:51 - 55:52] É
[55:52 - 55:55] É
[55:55 - 55:55] Mas
[55:55 - 55:57] Foi antes
[55:57 - 56:03] Ele ganhou 100 milhões
[56:03 - 56:03] Ali
[56:03 - 56:04] E tá feliz até hoje
[56:04 - 56:05] Eu acho que ele
[56:05 - 56:06] Eu acho que ele vendeu
[56:06 - 56:08] Ele continuou como CEO
[56:08 - 56:08] Mas eu acho que ele
[56:08 - 56:11] Se não me engano
[56:11 - 56:12] Ele vendeu
[56:12 - 56:13] Foi pra própria
[56:13 - 56:14] Open AI
[56:14 - 56:14] Não foi?
[56:14 - 56:16] A Open AI
[56:16 - 56:17] Na verdade lá
[56:17 - 56:18] Foi uma reunião
[56:18 - 56:20] De investimento
[56:20 - 56:21] Aí não foi nem venda
[56:21 - 56:22] Foi mesmo patrocínio
[56:23 - 56:23] Dela
[56:23 - 56:25] E aí
[56:25 - 56:26] Ficou por ele lá
[56:26 - 56:27] É
[56:27 - 56:27] 100 milhões
[56:27 - 56:28] Vocês tão falando
[56:28 - 56:29] Do João Moura
[56:29 - 56:31] É
[56:31 - 56:31] É
[56:31 - 56:33] Ele tá aqui
[56:33 - 56:34] No Vale do Silício
[56:34 - 56:35] Ele tá bombando aqui
[56:35 - 56:36] Ficou do mesmo jeito
[56:36 - 56:38] Mas com o Crew AI
[56:38 - 56:40] Com o Crew AI
[56:40 - 56:41] Ele ajudou pra caramba
[56:41 - 56:43] Os agentes hoje
[56:43 - 56:44] Basicamente
[56:44 - 56:45] Vender ele
[56:45 - 56:46] Essa função
[56:46 - 56:46] De tudo
[56:46 - 56:47] Que a gente tá usando
[56:47 - 56:48] De agentes hoje
[56:48 - 56:49] Foi do João Moura
[56:49 - 56:51] Ele é pico
[56:51 - 56:51] Que não vai
[56:51 - 56:52] Do Silício até hoje
[56:52 - 56:53] O Open
[56:53 - 56:54] O Open
[56:54 - 56:54] Cal
[56:54 - 56:55] Foi copiado dele
[56:55 - 56:57] Pico
[56:57 - 56:57] Que não vai
[56:57 - 56:59] Do Silício até hoje
[56:59 - 56:59] Então
[56:59 - 57:00] É que
[57:00 - 57:01] Na verdade
[57:01 - 57:04] Ele fez uma abstração
[57:04 - 57:05] Lá em cima
[57:05 - 57:06] De um negócio
[57:06 - 57:07] Que já existia também
[57:07 - 57:09] Que a gente já usava
[57:09 - 57:09] Que chamava
[57:09 - 57:11] Langchain
[57:11 - 57:12] Que é
[57:12 - 57:13] Ele
[57:13 - 57:14] É um processo
[57:14 - 57:15] Onde você
[57:15 - 57:16] Manualmente
[57:16 - 57:17] Consegue fazer
[57:17 - 57:19] Orquestração de agentes
[57:19 - 57:19] Tá
[57:19 - 57:20] Então
[57:20 - 57:21] Só que
[57:21 - 57:22] É mais
[57:22 - 57:23] O que ele fez
[57:23 - 57:25] Foi criar um SDK
[57:25 - 57:25] Que a gente chama também
[57:25 - 57:26] Então
[57:26 - 57:26] Por exemplo
[57:26 - 57:27] O Langchain
[57:27 - 57:28] Ele era
[57:28 - 57:29] Mais
[57:29 - 57:30] Bem focado
[57:30 - 57:31] Em programador
[57:31 - 57:32] Que você tinha que criar
[57:32 - 57:32] Os negócios lá
[57:32 - 57:33] Tudo
[57:33 - 57:34] O que ele fez
[57:34 - 57:35] Foi criar uma versão
[57:35 - 57:36] Simplificada
[57:36 - 57:38] Daquela abstração
[57:38 - 57:39] Então
[57:39 - 57:41] A função de agente
[57:41 - 57:42] Já meio que existia também
[57:42 - 57:42] Entendeu
[57:42 - 57:44] Só que o que ele fez
[57:44 - 57:44] Foi
[57:44 - 57:45] Tornar aquilo
[57:45 - 57:46] Mais palatável
[57:46 - 57:47] Utilizável
[57:47 - 57:48] Certo
[57:48 - 57:49] E
[57:49 - 57:51] Enfim
[57:51 - 57:51] Foi top
[57:51 - 57:52] Aquilo na época
[57:52 - 57:53] É que
[57:53 - 57:53] Eu digo
[57:53 - 57:54] No sentido
[57:54 - 57:54] De que
[57:54 - 57:55] Hoje
[57:55 - 57:55] Na mídia
[57:55 - 57:56] Não tá
[57:56 - 57:56] Na mídia
[57:56 - 57:57] Pelo menos
[57:57 - 57:58] Na nossa bolha
[57:58 - 57:59] Não
[57:59 - 57:59] Não
[57:59 - 57:59] Não
[57:59 - 58:01] Não vejo mais
[58:01 - 58:02] Provavelmente
[58:02 - 58:02] Ele
[58:02 - 58:03] Pô
[58:03 - 58:04] O cara tá ganha lá
[58:04 - 58:05] Mas
[58:05 - 58:06] Talvez
[58:06 - 58:07] Funcione em background
[58:07 - 58:08] De algumas coisas
[58:08 - 58:08] Enfim
[58:08 - 58:10] Não sei
[58:10 - 58:11] Não acompanho mais
[58:11 - 58:12] O no
[58:12 - 58:13] O leg press
[58:13 - 58:15] E o leg chain
[58:15 - 58:16] Evoluiu até agora
[58:16 - 58:17] Tá evoluindo
[58:17 - 58:17] E ele
[58:17 - 58:18] Você não vê mais
[58:18 - 58:19] Fique de nada
[58:19 - 58:21] Só lá mantendo
[58:21 - 58:22] O que já existe
[58:22 - 58:23] Se tiver
[58:23 - 58:24] Aqueles canvazinhos
[58:24 - 58:24] Mas assim
[58:24 - 58:26] Nada que surpreenda
[58:26 - 58:27] Que esses outros
[58:27 - 58:28] SDK
[58:28 - 58:29] É
[58:29 - 58:30] Mas o
[58:30 - 58:31] Enfim
[58:31 - 58:31] Foi
[58:31 - 58:32] Foi
[58:32 - 58:34] Foi muito interessante
[58:34 - 58:34] E muito
[58:34 - 58:35] E com certeza
[58:35 - 58:36] Ele foi precursor
[58:36 - 58:37] De várias tecnologias
[58:37 - 58:38] Que hoje
[58:38 - 58:40] Que a galera desenvolveu
[58:40 - 58:40] Né
[58:40 - 58:41] Porque
[58:41 - 58:42] É aquele negócio
[58:42 - 58:43] Às vezes o cara
[58:43 - 58:44] Ele faz uma solução A
[58:44 - 58:45] E aí
[58:45 - 58:46] Um cara
[58:46 - 58:47] Outro cara
[58:47 - 58:47] Ele vê aquele
[58:47 - 58:48] E fala
[58:48 - 58:49] Pô eu podia aplicar isso
[58:49 - 58:50] Dentro de outro contexto
[58:50 - 58:51] E não sei o que
[58:51 - 58:52] E aí quando você vê
[58:52 - 58:53] Cria uma
[58:53 - 58:55] Uma ramificação gigantesca
[58:55 - 58:57] Inclusive com ele ajudando
[58:57 - 58:58] Né
[58:58 - 58:59] Pelo que vocês falaram aí
[58:59 - 59:00] Mas eu particularmente
[59:00 - 59:01] Fazia tempo
[59:01 - 59:01] Que eu não
[59:01 - 59:02] Não parei
[59:02 - 59:02] De
[59:02 - 59:04] Até porque
[59:04 - 59:05] Hoje em dia
[59:05 - 59:06] Você tem opções
[59:06 - 59:06] Mais simples
[59:06 - 59:07] De utilizar
[59:07 - 59:08] Do que a
[59:08 - 59:09] Que o AI
[59:09 - 59:11] Mas
[59:11 - 59:11] Então vamos lá
[59:11 - 59:12] O próprio Cloud
[59:12 - 59:13] Tá investindo nisso
[59:13 - 59:13] Né
[59:13 - 59:14] Então
[59:14 - 59:15] Depois a gente vai falar
[59:15 - 59:16] Sobre isso
[59:16 - 59:17] Então
[59:17 - 59:18] Três comandos
[59:18 - 59:19] Que você está usando
[59:19 - 59:19] Barará
[59:19 - 59:20] Cloud
[59:20 - 59:21] Versium
[59:21 - 59:22] Aqui a gente
[59:22 - 59:23] Se você
[59:23 - 59:24] Se quiser saber
[59:24 - 59:24] Qual versão
[59:24 - 59:25] Que está instalada
[59:25 - 59:26] Deixa eu só
[59:26 - 59:27] Voltar para a raiz
[59:27 - 59:27] Aqui
[59:27 - 59:29] Você vai lá
[59:29 - 59:30] Parará
[59:30 - 59:37] Oh meu Deus
[59:37 - 59:38] Teclado está torto
[59:38 - 59:43] Então a minha versão
[59:43 - 59:44] Está aqui
[59:44 - 59:45] Está
[59:45 - 59:46] E
[59:46 - 59:48] Se não me engano
[59:48 - 59:49] Deixa eu ver se
[59:49 - 59:50] A gente
[59:50 - 59:51] Não lembro se
[59:51 - 59:51] Acho que é
[59:51 - 59:52] Só
[59:52 - 59:52] Up
[59:52 - 59:53] Up
[59:53 - 01:00:04] Ah não lembro qual
[01:00:04 - 01:00:04] Que é o comando
[01:00:04 - 01:00:09] Ah é esse aí
[01:00:09 - 01:00:09] Tá
[01:00:09 - 01:00:10] Dois traços
[01:00:10 - 01:00:11] Então
[01:00:11 - 01:00:12] Deixa eu ver se ele
[01:00:12 - 01:00:13] Buscou alguma coisa
[01:00:13 - 01:00:14] Checking updates
[01:00:14 - 01:00:17] Qual que era a versão
[01:00:17 - 01:00:19] Estou na versão mais atualizada
[01:00:19 - 01:00:20] Então beleza
[01:00:20 - 01:00:20] Aí
[01:00:20 - 01:00:22] Inclusive
[01:00:22 - 01:00:23] Não precisa se preocupar com isso
[01:00:23 - 01:00:25] Porque o próprio cloud
[01:00:25 - 01:00:26] Por default
[01:00:26 - 01:00:27] Default
[01:00:27 - 01:00:28] É um termo que significa padrão
[01:00:28 - 01:00:30] Então por padrão
[01:00:30 - 01:00:31] O cloud
[01:00:31 - 01:00:32] Ele mesmo
[01:00:32 - 01:00:33] Já deixa ativado
[01:00:33 - 01:00:34] As atualizações
[01:00:34 - 01:00:35] Então sempre que uma atualização
[01:00:35 - 01:00:36] Sai o próprio cloud
[01:00:36 - 01:00:37] Code
[01:00:37 - 01:00:38] Ele se atualiza
[01:00:38 - 01:00:39] Você pode desativar isso
[01:00:39 - 01:00:40] Mas não vale a pena
[01:00:40 - 01:00:41] Então
[01:00:41 - 01:00:43] Aqui são os principais comandos
[01:00:43 - 01:00:46] Então
[01:00:46 - 01:00:47] O diretório mágico
[01:00:47 - 01:00:48] Que é o ponto
[01:00:48 - 01:00:49] Cloud
[01:00:49 - 01:00:49] Tá
[01:00:49 - 01:00:51] Muita gente fala
[01:00:51 - 01:00:51] E todo mundo
[01:00:51 - 01:00:52] Enfim
[01:00:52 - 01:00:52] Basicamente
[01:00:52 - 01:00:53] Ele é
[01:00:53 - 01:00:54] O diretório
[01:00:54 - 01:00:55] Só que
[01:00:55 - 01:00:56] Muita gente fala
[01:00:56 - 01:00:56] Só que
[01:00:56 - 01:00:57] A maioria usa errado
[01:00:57 - 01:00:58] É
[01:00:58 - 01:00:59] Incrível que pareça
[01:00:59 - 01:01:00] Embora ele seja
[01:01:00 - 01:01:01] Básico
[01:01:01 - 01:01:02] E fácil de entender
[01:01:02 - 01:01:03] Então
[01:01:03 - 01:01:04] Tudo está dentro
[01:01:04 - 01:01:04] Do ponto cloud
[01:01:04 - 01:01:05] É interpretado
[01:01:05 - 01:01:06] Pelo cloud
[01:01:06 - 01:01:06] Code
[01:01:06 - 01:01:07] Automaticamente
[01:01:07 - 01:01:08] Então é aquilo
[01:01:08 - 01:01:09] Que eu tinha falado
[01:01:09 - 01:01:10] Você tem
[01:01:10 - 01:01:11] Quatro tipos
[01:01:11 - 01:01:12] Desse arquivo aqui
[01:01:12 - 01:01:14] E principalmente
[01:01:14 - 01:01:15] Do cloud MD
[01:01:15 - 01:01:15] Também
[01:01:15 - 01:01:16] Mas
[01:01:16 - 01:01:17] Esse
[01:01:17 - 01:01:18] Esse arquivo
[01:01:18 - 01:01:19] Ele
[01:01:19 - 01:01:20] É onde está
[01:01:20 - 01:01:21] A cabeça do cloud
[01:01:21 - 01:01:22] Code
[01:01:22 - 01:01:23] Digamos assim
[01:01:23 - 01:01:23] Tá
[01:01:23 - 01:01:24] Então
[01:01:24 - 01:01:25] Aqui você define
[01:01:25 - 01:01:26] Agents
[01:01:26 - 01:01:27] Skills
[01:01:27 - 01:01:27] Comands
[01:01:27 - 01:01:28] Rules
[01:01:28 - 01:01:29] Que são regras
[01:01:29 - 01:01:29] Do seu
[01:01:29 - 01:01:31] Do seu projeto
[01:01:31 - 01:01:32] Então imagina
[01:01:32 - 01:01:33] Que você
[01:01:33 - 01:01:34] E cada um
[01:01:34 - 01:01:34] Deles
[01:01:34 - 01:01:35] Você vai ter
[01:01:35 - 01:01:35] Um porquê
[01:01:35 - 01:01:36] De criar
[01:01:36 - 01:01:36] Tá
[01:01:36 - 01:01:37] Então
[01:01:37 - 01:01:38] O
[01:01:38 - 01:01:38] Agents
[01:01:38 - 01:01:39] Ele é um agente
[01:01:39 - 01:01:40] Que atua
[01:01:40 - 01:01:42] Fora do contexto
[01:01:42 - 01:01:43] Especializado
[01:01:43 - 01:01:44] A skill
[01:01:44 - 01:01:45] É um procedimento
[01:01:45 - 01:01:46] Sob demanda
[01:01:46 - 01:01:48] Então o próprio cloud
[01:01:48 - 01:01:48] Decide
[01:01:48 - 01:01:49] Se ele vai usar
[01:01:49 - 01:01:49] Ou não
[01:01:49 - 01:01:51] Comandos
[01:01:51 - 01:01:52] São atalhos
[01:01:52 - 01:01:52] Customizados
[01:01:52 - 01:01:53] Que você
[01:01:53 - 01:01:53] Predefine
[01:01:53 - 01:01:54] Para o cloud
[01:01:54 - 01:01:54] Utilizar
[01:01:54 - 01:01:55] Caso ele
[01:01:55 - 01:01:56] Sei lá
[01:01:56 - 01:01:56] Queira
[01:01:56 - 01:01:58] E skills
[01:01:58 - 01:01:58] Também
[01:01:58 - 01:01:59] Você pode criar
[01:01:59 - 01:02:00] Por exemplo
[01:02:00 - 01:02:01] Barra commit
[01:02:01 - 01:02:01] Tem gente que cria
[01:02:01 - 01:02:03] Esse evento
[01:02:03 - 01:02:04] De commit
[01:02:04 - 01:02:05] Em comandos
[01:02:05 - 01:02:06] Eu
[01:02:06 - 01:02:07] Por questão de hábito
[01:02:07 - 01:02:09] Coloco em skills
[01:02:09 - 01:02:10] Mas
[01:02:10 - 01:02:11] Eu aciono
[01:02:11 - 01:02:11] Enfim
[01:02:11 - 01:02:12] Mas
[01:02:12 - 01:02:13] Você
[01:02:13 - 01:02:14] Tanto faz
[01:02:14 - 01:02:15] E rules
[01:02:15 - 01:02:15] São regras
[01:02:15 - 01:02:16] Específicas
[01:02:16 - 01:02:17] Obrigatórias
[01:02:17 - 01:02:17] Do seu negócio
[01:02:17 - 01:02:18] Que você define
[01:02:18 - 01:02:19] Tá
[01:02:19 - 01:02:19] Então
[01:02:19 - 01:02:20] São outros
[01:02:20 - 01:02:21] Diretórios
[01:02:21 - 01:02:21] Também
[01:02:21 - 01:02:22] Tem o hooks
[01:02:22 - 01:02:22] Também
[01:02:22 - 01:02:23] Que eu já citei
[01:02:23 - 01:02:24] E enfim
[01:02:24 - 01:02:25] Tem outras opções
[01:02:25 - 01:02:26] Aqui que você pode criar
[01:02:26 - 01:02:27] Mas esses são os principais
[01:02:27 - 01:02:29] E a metáfora
[01:02:29 - 01:02:29] É a cozinha
[01:02:29 - 01:02:30] De um restaurante
[01:02:30 - 01:02:31] Você organiza
[01:02:31 - 01:02:32] Utensílios
[01:02:32 - 01:02:32] Receitas
[01:02:32 - 01:02:32] Regras
[01:02:32 - 01:02:33] E qualquer chefe
[01:02:33 - 01:02:34] Pode chegar
[01:02:34 - 01:02:35] E trabalhar igual
[01:02:35 - 01:02:38] Cloud MD
[01:02:38 - 01:02:40] O Cloud MD
[01:02:40 - 01:02:42] Você tem que pôr
[01:02:42 - 01:02:42] Apenas
[01:02:42 - 01:02:43] As regras
[01:02:43 - 01:02:45] Que você vai ter
[01:02:45 - 01:02:46] Naquele projeto
[01:02:46 - 01:02:47] Só que
[01:02:47 - 01:02:47] Sem entrar
[01:02:47 - 01:02:49] Em detalhe
[01:02:49 - 01:02:49] Assim
[01:02:49 - 01:02:50] No sentido de
[01:02:50 - 01:02:52] Se você quiser
[01:02:52 - 01:02:52] Colocar
[01:02:52 - 01:02:53] Documentação
[01:02:53 - 01:02:53] Etc
[01:02:53 - 01:02:54] Não é o lugar
[01:02:54 - 01:02:55] De você pôr nele
[01:02:55 - 01:02:56] Aqui você tem que pôr
[01:02:56 - 01:02:56] Apenas
[01:02:56 - 01:02:58] Você pode pôr
[01:02:58 - 01:02:58] Por exemplo
[01:02:58 - 01:03:00] Onde está a documentação
[01:03:00 - 01:03:00] Então
[01:03:00 - 01:03:02] Você pode colocar aqui
[01:03:02 - 01:03:03] Ah
[01:03:03 - 01:03:04] Lista de clientes
[01:03:04 - 01:03:05] Está salva
[01:03:05 - 01:03:06] No arquivo
[01:03:06 - 01:03:07] Docs
[01:03:07 - 01:03:07] Barra
[01:03:07 - 01:03:08] Client list
[01:03:08 - 01:03:09] E aí
[01:03:09 - 01:03:10] Use para
[01:03:10 - 01:03:11] Se quiser
[01:03:11 - 01:03:11] Tal coisa
[01:03:11 - 01:03:12] Então você
[01:03:12 - 01:03:14] Você coloca
[01:03:14 - 01:03:15] Você marca
[01:03:15 - 01:03:16] Registra onde está
[01:03:16 - 01:03:16] Mas você não coloca
[01:03:16 - 01:03:17] A lista de clientes aqui
[01:03:17 - 01:03:18] Porque
[01:03:18 - 01:03:20] Você quer deixar isso aqui
[01:03:20 - 01:03:21] Sempre enxuto
[01:03:21 - 01:03:22] Se eu não me engano
[01:03:22 - 01:03:23] A recomendação é
[01:03:23 - 01:03:25] Máximo 200 linhas
[01:03:25 - 01:03:25] Tá
[01:03:25 - 01:03:26] Máximo
[01:03:26 - 01:03:26] Não
[01:03:26 - 01:03:27] Máximo 300
[01:03:27 - 01:03:28] Porém o ideal
[01:03:28 - 01:03:29] É máximo 200
[01:03:29 - 01:03:30] E
[01:03:30 - 01:03:31] 200 linhas
[01:03:31 - 01:03:33] E aqui também
[01:03:33 - 01:03:33] Você utiliza
[01:03:33 - 01:03:34] É meio livre
[01:03:34 - 01:03:36] Você pode colocar
[01:03:36 - 01:03:37] Escrever
[01:03:37 - 01:03:37] É como se fosse um
[01:03:37 - 01:03:39] Prompt more
[01:03:39 - 01:03:40] Que você está criando aqui
[01:03:40 - 01:03:43] E se você já tiver um projeto em andamento
[01:03:43 - 01:03:44] E você utilizar o comando barra init
[01:03:44 - 01:03:46] Ele já cria o Cloud MD
[01:03:46 - 01:03:47] Automaticamente para você
[01:03:47 - 01:03:49] Na raiz do projeto
[01:03:49 - 01:03:52] Ele não falou
[01:03:52 - 01:03:52] Ele não falou
[01:03:52 - 01:03:53] Mas eu vou falar aqui
[01:03:53 - 01:03:56] Você tem diferentes tipos de Cloud MD
[01:03:56 - 01:03:58] Você pode criar a Cloud MD lá na raiz
[01:03:58 - 01:04:00] Que eu já falei aqui
[01:04:00 - 01:04:03] Você pode criar o Cloud MD dentro do projeto
[01:04:03 - 01:04:09] Você pode criar outro Cloud MD dentro de um diretório específico
[01:04:09 - 01:04:11] Isso aí
[01:04:11 - 01:04:17] Inclusive a própria Antropic não decidiu exatamente qual que é a instrução correta disso
[01:04:17 - 01:04:21] Porque você pode definir em rules também
[01:04:21 - 01:04:22] Regra de negócio
[01:04:22 - 01:04:25] Mas você também pode criar o Cloud MD dentro de um diretório
[01:04:25 - 01:04:26] Então como é que funciona?
[01:04:27 - 01:04:27] O Cloud
[01:04:27 - 01:04:30] Existe uma hierarquia
[01:04:30 - 01:04:34] O Cloud MD lá da raiz do seu computador
[01:04:34 - 01:04:36] Ele vai ser aplicado a todos
[01:04:36 - 01:04:38] Qualquer projeto que você for criar
[01:04:38 - 01:04:42] Então ele é o que tem que ser o mais enxuto possível
[01:04:42 - 01:04:46] Então em que você vai pôr nesse Cloud MD dentro lá da raiz do seu projeto
[01:04:46 - 01:04:49] Você vai pôr apenas especificações de arquitetura
[01:04:49 - 01:04:50] Então aqui
[01:04:50 - 01:04:50] Deixa eu ver
[01:04:50 - 01:04:51] Eu estou aqui
[01:04:51 - 01:04:53] Para a gente acessar ele
[01:04:53 - 01:04:55] Eu vou de cd.cloud
[01:04:55 - 01:04:57] Aqui
[01:04:57 - 01:04:59] Barra
[01:04:59 - 01:05:00] Não sei se está
[01:05:00 - 01:05:01] Barra
[01:05:01 - 01:05:02] Cloud MD
[01:05:02 - 01:05:04] Ou desculpa
[01:05:04 - 01:05:05] Cd
[01:05:05 - 01:05:06] Aqui Cloud
[01:05:06 - 01:05:08] E aí eu vou dar um catch
[01:05:08 - 01:05:14] Cloud.md
[01:05:14 - 01:05:17] Deixa eu ver o que ele está falando aqui
[01:05:17 - 01:05:19] Cd
[01:05:19 - 01:05:19] Barra
[01:05:19 - 01:05:19] Aqui
[01:05:19 - 01:05:24] Menos A
[01:05:24 - 01:05:24] Barra
[01:05:24 - 01:05:37] Ah
[01:05:37 - 01:05:38] Ué
[01:05:38 - 01:05:40] Por que ele não tinha dado então
[01:05:40 - 01:05:45] Beleza
[01:05:45 - 01:05:45] Está aqui
[01:05:45 - 01:05:47] Então
[01:05:47 - 01:05:52] Ah eu acho que eu não tinha colocado os dois E comerciais
[01:05:52 - 01:05:53] Para concatenar
[01:05:53 - 01:05:54] Enfim
[01:05:54 - 01:05:56] Então aqui está o Cloud MD
[01:05:56 - 01:05:58] Certo
[01:05:58 - 01:05:59] Esse Cloud MD aqui
[01:05:59 - 01:06:02] Ele só tem instruções de arquitetura
[01:06:02 - 01:06:04] Então eu falo que
[01:06:04 - 01:06:06] Arquitetura monolithic first
[01:06:06 - 01:06:07] Que é para você começar a desenvolver
[01:06:07 - 01:06:08] Uma
[01:06:08 - 01:06:10] Um MVP
[01:06:10 - 01:06:11] Isso é um
[01:06:11 - 01:06:12] Isso aqui é um protocolo
[01:06:12 - 01:06:14] Protocolo de arquitetura
[01:06:14 - 01:06:15] Então geralmente a gente parte do princípio de
[01:06:15 - 01:06:17] A monolithic first
[01:06:17 - 01:06:19] Que é aquele lá de você colocar front-end
[01:06:19 - 01:06:21] E back-end junto
[01:06:21 - 01:06:23] Obviamente não junto
[01:06:23 - 01:06:25] Mas dentro do mesmo repositório
[01:06:25 - 01:06:26] Lá do mesmo projeto
[01:06:26 - 01:06:29] Para que você tenha velocidade de desenvolvimento
[01:06:29 - 01:06:30] E adicione complexidade
[01:06:30 - 01:06:32] Caso
[01:06:32 - 01:06:33] Surja a necessidade
[01:06:33 - 01:06:38] Então que aí para a gente adicionar essa dificuldade
[01:06:38 - 01:06:41] A gente vai ter microservices
[01:06:41 - 01:06:41] Que estão
[01:06:41 - 01:06:42] Cada
[01:06:42 - 01:06:43] Você dividir em
[01:06:43 - 01:06:47] Cada servidor vai ser um serviço específico
[01:06:47 - 01:06:48] Focado só em alguma coisa
[01:06:48 - 01:06:50] E aí você consegue aqui
[01:06:50 - 01:06:51] Vertical Slice
[01:06:51 - 01:06:52] Arquitetura
[01:06:52 - 01:06:54] Que organize a feature
[01:06:54 - 01:06:55] Caso de uso
[01:06:55 - 01:06:56] Tem também
[01:06:56 - 01:06:57] Domain Drive
[01:06:57 - 01:06:57] Em design
[01:06:57 - 01:06:58] Então
[01:06:58 - 01:06:59] Cada arquivo
[01:06:59 - 01:07:01] Cada diretório
[01:07:01 - 01:07:04] Ele vai ter uma estrutura específica
[01:07:04 - 01:07:06] Cada diretório é um universo isolado
[01:07:06 - 01:07:07] Então por exemplo
[01:07:07 - 01:07:08] Antes
[01:07:08 - 01:07:09] A galera antiga
[01:07:09 - 01:07:12] Ela fazia lá o diretório
[01:07:12 - 01:07:13] E colocava
[01:07:13 - 01:07:15] O nome do projeto
[01:07:15 - 01:07:16] Aí barra
[01:07:16 - 01:07:17] Database
[01:07:17 - 01:07:19] Aí dentro do barra database
[01:07:19 - 01:07:21] Botava todas as tabelas
[01:07:21 - 01:07:22] E aí
[01:07:22 - 01:07:24] E depois criava lá
[01:07:24 - 01:07:25] Projeto barra API
[01:07:25 - 01:07:27] E colocava todas as APIs
[01:07:27 - 01:07:28] Enfim
[01:07:28 - 01:07:29] Hoje em dia
[01:07:29 - 01:07:30] O mais
[01:07:30 - 01:07:32] O melhor padrão
[01:07:32 - 01:07:33] De arquitetura
[01:07:33 - 01:07:33] É você utilizar
[01:07:33 - 01:07:34] Sobdomínio
[01:07:34 - 01:07:35] Então você vai colocar lá
[01:07:35 - 01:07:38] O exemplo
[01:07:38 - 01:07:38] Sei lá
[01:07:38 - 01:07:39] Deixa eu lembrar
[01:07:39 - 01:07:40] Um específico
[01:07:40 - 01:07:42] Barra cadastro
[01:07:42 - 01:07:43] E aí dentro de cadastro
[01:07:43 - 01:07:43] Vai ter
[01:07:43 - 01:07:47] Como eu esqueci o nome
[01:07:47 - 01:07:48] Da padrão de tabela
[01:07:48 - 01:07:49] Mas você vai colocar
[01:07:49 - 01:07:49] Sei lá
[01:07:49 - 01:07:50] Tipo
[01:07:50 - 01:07:51] Cadastro
[01:07:51 - 01:07:52] Que é
[01:07:52 - 01:07:53] Exatamente
[01:07:53 - 01:07:54] Que é o database lá
[01:07:54 - 01:07:55] Depois você vai colocar
[01:07:55 - 01:07:56] A API
[01:07:56 - 01:07:57] Daquele processo
[01:07:57 - 01:07:59] Então você cria
[01:07:59 - 01:08:00] Micro projetos
[01:08:00 - 01:08:01] Por
[01:08:01 - 01:08:02] Por
[01:08:02 - 01:08:03] Por
[01:08:03 - 01:08:03] É
[01:08:03 - 01:08:05] Por tema
[01:08:05 - 01:08:06] Por assunto
[01:08:06 - 01:08:07] Por especificação
[01:08:07 - 01:08:08] Por serviço
[01:08:08 - 01:08:08] Tá
[01:08:08 - 01:08:10] Então ao invés de ter isso
[01:08:10 - 01:08:11] De você centraliza
[01:08:11 - 01:08:12] Todos os arquivos
[01:08:12 - 01:08:13] Por tipo
[01:08:13 - 01:08:14] Você agora
[01:08:14 - 01:08:16] Organiza eles
[01:08:16 - 01:08:17] Por aplicação
[01:08:17 - 01:08:19] Então seria esse o resumo
[01:08:19 - 01:08:19] Correto
[01:08:19 - 01:08:21] Ao invés de ser por tipo
[01:08:21 - 01:08:22] Todas as tabelas
[01:08:22 - 01:08:22] Num lugar
[01:08:22 - 01:08:23] Você bota
[01:08:23 - 01:08:25] Eles dentro de
[01:08:25 - 01:08:26] Por aplicação
[01:08:26 - 01:08:27] Que ele vai executar
[01:08:27 - 01:08:29] E
[01:08:29 - 01:08:30] Esse
[01:08:30 - 01:08:31] Cloud MD
[01:08:31 - 01:08:33] Ele vai ser
[01:08:33 - 01:08:34] Ele vai ser
[01:08:34 - 01:08:35] Juntado
[01:08:35 - 01:08:36] Digamos assim
[01:08:36 - 01:08:37] Com
[01:08:37 - 01:08:38] O cloud
[01:08:38 - 01:08:39] Que tá no seu projeto
[01:08:39 - 01:08:40] Então
[01:08:40 - 01:08:40] Se
[01:08:40 - 01:08:41] Só que
[01:08:41 - 01:08:42] O cloud
[01:08:42 - 01:08:43] Do seu projeto
[01:08:43 - 01:08:43] Ele tem
[01:08:43 - 01:08:45] Ele tem
[01:08:45 - 01:08:47] Como é que fala isso
[01:08:47 - 01:08:49] Ele tem privilégio
[01:08:49 - 01:08:49] Ele tem
[01:08:49 - 01:08:50] Ele vai sobrepor
[01:08:50 - 01:08:51] O cloud
[01:08:51 - 01:08:52] Lá
[01:08:52 - 01:08:52] Do
[01:08:52 - 01:08:53] Que você colocar
[01:08:53 - 01:08:54] Aqui
[01:08:54 - 01:08:56] Na raiz do usuário
[01:08:56 - 01:08:57] Por quê?
[01:08:57 - 01:08:58] Digamos que você
[01:08:58 - 01:08:58] Cria um padrão
[01:08:58 - 01:08:59] De arquitetura
[01:08:59 - 01:09:00] Só que especificamente
[01:09:00 - 01:09:01] Nesse projeto aqui
[01:09:01 - 01:09:02] Você quer usar um outro
[01:09:02 - 01:09:03] Então o cloud
[01:09:03 - 01:09:04] Ele vai pegar
[01:09:04 - 01:09:05] Ele vai falar
[01:09:05 - 01:09:05] Opa
[01:09:05 - 01:09:06] Se tiver informações
[01:09:06 - 01:09:07] Desencontradas
[01:09:07 - 01:09:08] Vai valer
[01:09:08 - 01:09:09] O que o cloud
[01:09:09 - 01:09:10] Do projeto disser
[01:09:10 - 01:09:11] O cloud.md
[01:09:11 - 01:09:12] Do projeto disser
[01:09:12 - 01:09:13] Então ele
[01:09:13 - 01:09:15] Meio que sobrepõe
[01:09:15 - 01:09:15] Tá
[01:09:15 - 01:09:16] E
[01:09:16 - 01:09:17] Se você tiver um cloud.md
[01:09:17 - 01:09:18] Dentro de um diretório
[01:09:18 - 01:09:20] Específico
[01:09:20 - 01:09:21] O cloud
[01:09:21 - 01:09:22] Quanto mais próximo
[01:09:22 - 01:09:23] Do que ele vai fazer
[01:09:23 - 01:09:24] Mais ele vai sobrepor
[01:09:24 - 01:09:25] O anterior
[01:09:25 - 01:09:26] Então
[01:09:26 - 01:09:27] Quanto mais distante
[01:09:27 - 01:09:28] Do projeto
[01:09:28 - 01:09:29] Menos prioridade
[01:09:29 - 01:09:30] Ele tem
[01:09:30 - 01:09:30] Só pra vocês entenderem
[01:09:30 - 01:09:31] Só que ele junta
[01:09:31 - 01:09:32] Os três e manda
[01:09:32 - 01:09:34] Quando for o caso
[01:09:34 - 01:09:35] Então por isso
[01:09:35 - 01:09:35] Que ele tem que estar
[01:09:35 - 01:09:36] Sempre sucinto
[01:09:36 - 01:09:37] Objetivo
[01:09:37 - 01:09:38] Pra evitar
[01:09:38 - 01:09:39] Poluir
[01:09:39 - 01:09:40] O
[01:09:40 - 01:09:41] Poluir
[01:09:41 - 01:09:42] O que você tá fazendo
[01:09:42 - 01:09:44] Então
[01:09:44 - 01:09:45] Comandos nativos
[01:09:45 - 01:09:46] Dentro do cloud code
[01:09:46 - 01:09:48] Isso aqui é interessante
[01:09:48 - 01:09:49] Help
[01:09:49 - 01:09:50] Pra você listar
[01:09:50 - 01:09:51] Todos os comandos
[01:09:51 - 01:09:51] Barra clear
[01:09:51 - 01:09:53] Pra limpar o histórico atual
[01:09:53 - 01:09:53] Ou
[01:09:53 - 01:09:54] Mas aqui
[01:09:54 - 01:09:55] Às vezes é mais interessante
[01:09:55 - 01:09:57] Você preservar o histórico
[01:09:57 - 01:09:57] E só
[01:09:57 - 01:09:58] Ctrl C
[01:09:58 - 01:09:58] Pra sair
[01:09:58 - 01:10:00] E aí você inicia
[01:10:00 - 01:10:00] Uma nova sessão
[01:10:00 - 01:10:01] Porque aí se você quiser
[01:10:01 - 01:10:02] Voltar
[01:10:02 - 01:10:04] Naquele contexto anterior
[01:10:04 - 01:10:05] Você volta
[01:10:05 - 01:10:06] Você consegue ver
[01:10:06 - 01:10:07] O que foi feito
[01:10:07 - 01:10:09] Barra cost
[01:10:09 - 01:10:10] Pra você ver
[01:10:10 - 01:10:12] Quanto que gastou
[01:10:12 - 01:10:12] Naquela sessão
[01:10:12 - 01:10:14] Barra agents
[01:10:14 - 01:10:15] Pra você listar
[01:10:15 - 01:10:15] Pra você listar
[01:10:15 - 01:10:16] Os usuários
[01:10:16 - 01:10:17] Existentes
[01:10:17 - 01:10:18] E também
[01:10:18 - 01:10:19] Você pode usar
[01:10:19 - 01:10:19] Esse comando
[01:10:19 - 01:10:20] Pra criar também
[01:10:20 - 01:10:21] Tá
[01:10:21 - 01:10:22] Então você pode
[01:10:22 - 01:10:22] Usar ele
[01:10:22 - 01:10:23] Pra criar
[01:10:23 - 01:10:24] Um agente
[01:10:24 - 01:10:25] E aí você vai
[01:10:25 - 01:10:26] Inclusive a própria
[01:10:26 - 01:10:26] Antropic
[01:10:26 - 01:10:27] Recomenda
[01:10:27 - 01:10:28] Criar agentes
[01:10:28 - 01:10:29] Por esse caminho
[01:10:29 - 01:10:30] Que é
[01:10:30 - 01:10:31] Ele você vai
[01:10:31 - 01:10:31] Descrever
[01:10:31 - 01:10:31] O que você quer
[01:10:31 - 01:10:32] Que o agente
[01:10:32 - 01:10:32] Faça
[01:10:32 - 01:10:34] E o próprio cloud
[01:10:34 - 01:10:34] Vai criar o agente
[01:10:34 - 01:10:35] Pra você
[01:10:35 - 01:10:36] Rewind
[01:10:36 - 01:10:37] Esse aqui
[01:10:37 - 01:10:38] É muito útil
[01:10:38 - 01:10:40] Vejo pouca gente falando
[01:10:40 - 01:10:41] Esse comando aqui
[01:10:41 - 01:10:42] Digamos que você tá lá
[01:10:42 - 01:10:43] Tá escrevendo
[01:10:43 - 01:10:45] Tá gerando projeto
[01:10:45 - 01:10:46] E deu merda
[01:10:46 - 01:10:48] O cloud apagou
[01:10:48 - 01:10:48] Alguma coisa
[01:10:48 - 01:10:50] Que não devia ter apagado
[01:10:50 - 01:10:50] Você não viu
[01:10:50 - 01:10:52] E foi indo
[01:10:52 - 01:10:52] Foi indo
[01:10:52 - 01:10:53] Quando você vê
[01:10:53 - 01:10:54] Tá um caos
[01:10:54 - 01:10:55] Você consegue
[01:10:55 - 01:10:57] Utilizar o comando
[01:10:57 - 01:10:57] Barra
[01:10:57 - 01:10:58] Rewind
[01:10:58 - 01:11:00] Ele vai listar
[01:11:00 - 01:11:01] Todos os checkpoints
[01:11:01 - 01:11:02] Cada checkpoint
[01:11:02 - 01:11:04] É uma conversa
[01:11:04 - 01:11:05] É uma resposta
[01:11:05 - 01:11:06] Que o cloud te deu
[01:11:06 - 01:11:07] E aí você consegue
[01:11:07 - 01:11:08] Utilizando as setas
[01:11:08 - 01:11:10] Navegar
[01:11:10 - 01:11:11] Até aquele
[01:11:11 - 01:11:13] Até o momento
[01:11:13 - 01:11:14] Onde ele fez a cagada
[01:11:14 - 01:11:16] Você seleciona
[01:11:16 - 01:11:18] E você pode escolher
[01:11:18 - 01:11:18] Entre
[01:11:18 - 01:11:20] Só voltar na conversa
[01:11:20 - 01:11:22] Ou voltar na conversa
[01:11:22 - 01:11:23] E restaurar código
[01:11:23 - 01:11:24] Então
[01:11:24 - 01:11:26] Isso é muito bom
[01:11:26 - 01:11:26] Pra você
[01:11:26 - 01:11:28] Se dá algum erro
[01:11:28 - 01:11:29] Você consegue voltar
[01:11:29 - 01:11:31] Antes daquele erro
[01:11:31 - 01:11:31] Ser cometido
[01:11:31 - 01:11:32] E aí
[01:11:32 - 01:11:33] Isso é muito útil
[01:11:33 - 01:11:34] Demais
[01:11:34 - 01:11:35] Pra quando você tá desenvolvendo
[01:11:35 - 01:11:37] O barrenite
[01:11:37 - 01:11:38] Que a gente já falou
[01:11:38 - 01:11:38] Que ele vai
[01:11:38 - 01:11:39] Ler o projeto
[01:11:39 - 01:11:40] E criar um cloud MD
[01:11:40 - 01:11:41] Na raiz do projeto
[01:11:41 - 01:11:43] O barra compact
[01:11:43 - 01:11:46] Ele vai compactar
[01:11:46 - 01:11:48] A conversa
[01:11:48 - 01:11:49] Em um resumo
[01:11:49 - 01:11:50] Barra model
[01:11:50 - 01:11:52] Você consegue trocar de modelo
[01:11:52 - 01:11:53] Ou ver qual modelo
[01:11:53 - 01:11:54] Tá sendo utilizado
[01:11:54 - 01:11:55] Sonet
[01:11:55 - 01:11:55] Opus
[01:11:55 - 01:11:55] Raikul
[01:11:55 - 01:11:57] Barra permissions
[01:11:57 - 01:11:58] Você consegue gerenciar
[01:11:58 - 01:11:59] As permissões
[01:11:59 - 01:12:00] E a low list
[01:12:00 - 01:12:02] Aquilo que a gente define lá
[01:12:02 - 01:12:03] Em settings
[01:12:03 - 01:12:03] .json
[01:12:03 - 01:12:05] E o barra
[01:12:05 - 01:12:06] BWT
[01:12:06 - 01:12:08] Que é o que eu tinha falado
[01:12:08 - 01:12:09] Que você consegue
[01:12:09 - 01:12:10] Mandar mensagens
[01:12:10 - 01:12:11] Pontuais
[01:12:11 - 01:12:12] Para o cloud
[01:12:12 - 01:12:14] Então digamos que ele
[01:12:14 - 01:12:15] Está 8 minutos
[01:12:15 - 01:12:16] Gerando uma ação
[01:12:16 - 01:12:17] E está lá
[01:12:17 - 01:12:18] 8 minutos
[01:12:18 - 01:12:18] Você fala
[01:12:18 - 01:12:20] Mas parece que não está rodando
[01:12:20 - 01:12:21] Você utiliza o
[01:12:21 - 01:12:22] Barra
[01:12:22 - 01:12:23] BWT
[01:12:23 - 01:12:24] E pergunta
[01:12:24 - 01:12:24] Você travou
[01:12:24 - 01:12:25] Ou você está funcionando
[01:12:25 - 01:12:26] Aí ele fala
[01:12:26 - 01:12:27] Não, está funcionando sim
[01:12:27 - 01:12:28] Só estou esperando
[01:12:28 - 01:12:31] Terminar o deploy
[01:12:31 - 01:12:32] Porque às vezes
[01:12:32 - 01:12:33] Ele roda um comando lá
[01:12:33 - 01:12:34] Bash de deploy
[01:12:34 - 01:12:35] Você nem viu
[01:12:35 - 01:12:36] E está lá
[01:12:36 - 01:12:37] E demora
[01:12:37 - 01:12:38] Dependendo do que ele está
[01:12:38 - 01:12:38] Deployando
[01:12:38 - 01:12:39] Ou o que ele está
[01:12:39 - 01:12:40] Buildando
[01:12:40 - 01:12:41] Que é mais demorado
[01:12:41 - 01:12:41] Deploy é rápido
[01:12:41 - 01:12:43] Build que demora
[01:12:43 - 01:12:44] Então ele está
[01:12:44 - 01:12:45] Fazendo o build lá
[01:12:45 - 01:12:46] E aí ele está aguardando
[01:12:46 - 01:12:47] Então só é bom
[01:12:47 - 01:12:48] Para você saber
[01:12:48 - 01:12:49] É muito útil também
[01:12:49 - 01:12:50] Tem vários outros comandos
[01:12:50 - 01:12:52] Usa o barra help
[01:12:52 - 01:12:53] Para você poder
[01:12:53 - 01:12:55] Ter uma noção maior
[01:12:55 - 01:12:57] Então só voltar aqui
[01:12:57 - 01:12:58] Barra
[01:12:58 - 01:12:58] Tararã
[01:12:58 - 01:13:00] Clear
[01:13:00 - 01:13:01] CD
[01:13:01 - 01:13:02] Barra
[01:13:02 - 01:13:04] BMNT
[01:13:04 - 01:13:05] Barra
[01:13:05 - 01:13:05] C
[01:13:05 - 01:13:07] E aqui
[01:13:07 - 01:13:08] Sei lá
[01:13:08 - 01:13:09] Tem um astro
[01:13:09 - 01:13:09] Ops
[01:13:09 - 01:13:11] Astros
[01:13:11 - 01:13:13] E comercial
[01:13:13 - 01:13:17] E aqui
[01:13:17 - 01:13:18] Vamos de
[01:13:18 - 01:13:19] Cloud
[01:13:19 - 01:13:21] Então
[01:13:21 - 01:13:22] Acessei
[01:13:22 - 01:13:23] E ativei o Cloud
[01:13:23 - 01:13:24] Barra
[01:13:24 - 01:13:25] Help
[01:13:25 - 01:13:27] Aparece aqui
[01:13:27 - 01:13:28] Cloud
[01:13:28 - 01:13:28] Understand
[01:13:28 - 01:13:29] Barra
[01:13:29 - 01:13:30] O que ele está falando aqui
[01:13:30 - 01:13:31] Ah tá
[01:13:31 - 01:13:33] Você pode passar
[01:13:33 - 01:13:34] As setinhas aqui
[01:13:34 - 01:13:35] Então comando
[01:13:35 - 01:13:36] Você vai indo para baixo
[01:13:36 - 01:13:38] Vai aparecendo os comandos
[01:13:38 - 01:13:40] É porque está com a tela apertada aqui
[01:13:40 - 01:13:42] Então vai aparecendo para baixo
[01:13:42 - 01:13:43] Aqui
[01:13:43 - 01:13:43] E você vai
[01:13:43 - 01:13:44] E você pode ver
[01:13:44 - 01:13:45] O que cada um faz
[01:13:45 - 01:13:47] Ver o que é melhor para você
[01:13:47 - 01:13:49] Pode criar comandos
[01:13:49 - 01:13:51] Geralmente quando você
[01:13:51 - 01:13:52] Você baixa
[01:13:52 - 01:13:53] Algum
[01:13:53 - 01:13:54] Mais
[01:13:54 - 01:13:55] Algum skill
[01:13:55 - 01:13:55] Ou alguma coisa
[01:13:55 - 01:13:57] Ele vai aparecer aqui
[01:13:57 - 01:13:58] Por exemplo
[01:13:58 - 01:13:59] Aqui se eu não me engano
[01:13:59 - 01:13:59] Eu tenho
[01:13:59 - 01:14:01] Não
[01:14:01 - 01:14:02] Nesse aqui não tem não
[01:14:02 - 01:14:04] Mas enfim
[01:14:04 - 01:14:05] Então
[01:14:05 - 01:14:07] Aí se eu utilizar o
[01:14:07 - 01:14:07] Barra
[01:14:07 - 01:14:08] BW
[01:14:08 - 01:14:09] Não vai ter
[01:14:09 - 01:14:10] Não tem mensagem
[01:14:10 - 01:14:12] Porque ele não está
[01:14:12 - 01:14:15] Ele não está executando nada
[01:14:15 - 01:14:17] Vamos falar também rapidamente
[01:14:17 - 01:14:18] Isso aqui é novo
[01:14:18 - 01:14:19] Então vamos
[01:14:19 - 01:14:20] Para a gente
[01:14:20 - 01:14:21] Só para vocês verem
[01:14:21 - 01:14:23] Eu vou duas vezes aqui
[01:14:23 - 01:14:24] Para sair
[01:14:24 - 01:14:27] Clear
[01:14:27 - 01:14:29] E eu vou abrir
[01:14:29 - 01:14:29] A tela
[01:14:29 - 01:14:31] De visualização de agentes
[01:14:31 - 01:14:32] Então a gente vai usar
[01:14:32 - 01:14:32] O comando
[01:14:32 - 01:14:33] Cloud Agents
[01:14:33 - 01:14:35] É diferente
[01:14:35 - 01:14:36] Não é o mesmo
[01:14:36 - 01:14:38] Não é o terminal do cloud
[01:14:38 - 01:14:38] Tá
[01:14:38 - 01:14:42] Aqui
[01:14:42 - 01:14:43] Você consegue ver
[01:14:43 - 01:14:45] As últimas ações
[01:14:45 - 01:14:46] Que os agentes fizeram
[01:14:46 - 01:14:47] Então
[01:14:47 - 01:14:48] Fly.io
[01:14:48 - 01:14:49] Documentation Research
[01:14:49 - 01:14:50] Foi a aula do Facebook
[01:14:50 - 01:14:51] Que eu estava gravando
[01:14:51 - 01:14:54] Profile, drop-down
[01:14:54 - 01:14:55] Menu Implementation
[01:14:55 - 01:14:56] E aí você consegue usar
[01:14:56 - 01:14:57] Seta para abrir
[01:14:57 - 01:14:58] Então
[01:14:58 - 01:15:00] Seta para a esquerda
[01:15:00 - 01:15:02] Na verdade aqui
[01:15:02 - 01:15:02] Deixa eu ver
[01:15:02 - 01:15:03] Deixa eu dar um ask
[01:15:03 - 01:15:04] E voltar
[01:15:04 - 01:15:06] Seta para a esquerda
[01:15:06 - 01:15:06] Ele volta
[01:15:06 - 01:15:07] Seta para a direita
[01:15:07 - 01:15:08] Ele acessa
[01:15:08 - 01:15:10] Beleza
[01:15:10 - 01:15:10] Aí você consegue ver
[01:15:10 - 01:15:12] Deixa eu ver o que aconteceu aqui
[01:15:12 - 01:15:13] Vou voltar
[01:15:13 - 01:15:15] Deixa eu ver esses agentes aqui
[01:15:15 - 01:15:15] Está abrindo
[01:15:15 - 01:15:16] Aí
[01:15:16 - 01:15:17] Esse foi
[01:15:17 - 01:15:18] O lançamento
[01:15:18 - 01:15:20] Um dos lançamentos
[01:15:20 - 01:15:20] Da Antropic
[01:15:20 - 01:15:22] E aí você pode
[01:15:22 - 01:15:24] Deixa eu ver aqui
[01:15:24 - 01:15:25] O que mais que ele fala
[01:15:25 - 01:15:26] Space to happily
[01:15:26 - 01:15:27] Contra x
[01:15:27 - 01:15:28] To delete
[01:15:28 - 01:15:29] Shortcuts
[01:15:29 - 01:15:31] Enter to open
[01:15:31 - 01:15:33] Aí se você quiser
[01:15:33 - 01:15:34] Abrir um novo agente
[01:15:34 - 01:15:34] Basta você escrever
[01:15:34 - 01:15:35] Aqui embaixo
[01:15:35 - 01:15:36] Não precisa fazer nada
[01:15:36 - 01:15:36] Escrever
[01:15:36 - 01:15:39] Ele vai abrir uma nova
[01:15:39 - 01:15:40] Work free
[01:15:40 - 01:15:41] Work tree
[01:15:41 - 01:15:43] Que é uma árvore de trabalho
[01:15:43 - 01:15:45] Então isso é muito útil
[01:15:45 - 01:15:46] Para você
[01:15:46 - 01:15:48] Se você quiser criar
[01:15:48 - 01:15:50] Diversos times de agentes
[01:15:50 - 01:15:51] Que vão executar
[01:15:51 - 01:15:52] Mas
[01:15:52 - 01:15:53] Você tem que executar isso
[01:15:53 - 01:15:54] Da forma correta
[01:15:54 - 01:15:55] Porque
[01:15:55 - 01:15:56] Vocês lembram
[01:15:56 - 01:15:57] Que eu
[01:15:57 - 01:15:58] Estava no Astros
[01:15:58 - 01:15:59] Lembra
[01:15:59 - 01:16:00] Eu estava no projeto Astros
[01:16:00 - 01:16:01] Se você olhar aqui em cima
[01:16:01 - 01:16:03] Eu vou passando o mouse
[01:16:03 - 01:16:04] Ele vai trocando
[01:16:04 - 01:16:06] Quer ver aqui
[01:16:06 - 01:16:07] Astros
[01:16:07 - 01:16:08] Tal
[01:16:08 - 01:16:09] E aí dentro aqui
[01:16:09 - 01:16:10] De content
[01:16:10 - 01:16:11] Intelligence and Guine
[01:16:11 - 01:16:12] Então
[01:16:12 - 01:16:13] Ele vai
[01:16:13 - 01:16:14] Você consegue acessar
[01:16:14 - 01:16:15] Árvores de trabalho
[01:16:15 - 01:16:16] Diferentes
[01:16:16 - 01:16:17] Que você criou
[01:16:17 - 01:16:18] De um mesmo lugar
[01:16:18 - 01:16:19] Então você consegue
[01:16:19 - 01:16:20] Trocar projetos diferentes
[01:16:20 - 01:16:22] Dentro dessa telinha aqui
[01:16:22 - 01:16:23] Isso é top
[01:16:23 - 01:16:24] Porque
[01:16:24 - 01:16:25] Pô
[01:16:25 - 01:16:25] Imagina que você está trocando
[01:16:25 - 01:16:26] Cinco projetos
[01:16:26 - 01:16:27] Você consegue
[01:16:27 - 01:16:28] Criar eles aqui dentro
[01:16:28 - 01:16:29] Só que você tem que especificar
[01:16:29 - 01:16:30] Para ele
[01:16:30 - 01:16:31] Porque senão
[01:16:31 - 01:16:32] Ele cria tudo na mesma
[01:16:32 - 01:16:32] E você está achando
[01:16:32 - 01:16:33] Que você está editando
[01:16:33 - 01:16:34] O projeto X
[01:16:34 - 01:16:34] Ele está em Y
[01:16:34 - 01:16:35] Então
[01:16:35 - 01:16:37] Só tomar cuidado com isso
[01:16:37 - 01:16:38] Mas isso é
[01:16:38 - 01:16:39] Ainda vou gravar uma aula
[01:16:39 - 01:16:40] Só disso
[01:16:40 - 01:16:41] Que tem outras coisas também
[01:16:41 - 01:16:43] Então
[01:16:43 - 01:16:44] Beleza
[01:16:44 - 01:16:45] Alguma dúvida
[01:16:45 - 01:16:46] Por enquanto?
[01:16:49 - 01:16:50] Só explicar aí
[01:16:50 - 01:16:50] Professor
[01:16:50 - 01:16:51] Que
[01:16:51 - 01:16:52] Ele facilitou
[01:16:52 - 01:16:53] Em meio de cloud
[01:16:53 - 01:16:53] E a gente
[01:16:53 - 01:16:54] Lá no cloud
[01:16:54 - 01:16:55] Só apertar a setinha
[01:16:55 - 01:16:55] Para o lado esquerdo
[01:16:55 - 01:16:56] Assim
[01:16:56 - 01:16:56] Que ela abre
[01:16:56 - 01:16:57] Ah
[01:16:57 - 01:16:58] Dentro do cloud
[01:16:58 - 01:16:59] Da sessão do cloud
[01:16:59 - 01:17:00] É
[01:17:00 - 01:17:00] Sim
[01:17:00 - 01:17:03] É porque
[01:17:03 - 01:17:04] Porque para você
[01:17:04 - 01:17:05] Acessar ele direto
[01:17:05 - 01:17:06] Também tem esse atalho
[01:17:06 - 01:17:07] Mas sim
[01:17:07 - 01:17:08] Verdade
[01:17:08 - 01:17:08] Você consegue
[01:17:08 - 01:17:10] De dentro da sessão
[01:17:10 - 01:17:10] Lá
[01:17:10 - 01:17:11] Aí
[01:17:11 - 01:17:12] Aqui então
[01:17:12 - 01:17:13] Quatro maneiras
[01:17:13 - 01:17:16] De estender o cloud code
[01:17:16 - 01:17:17] Depois desse módulo
[01:17:17 - 01:17:18] Você nunca mais
[01:17:18 - 01:17:19] Vai confundir sub-agent
[01:17:19 - 01:17:20] Com hook
[01:17:20 - 01:17:23] Então vamos lá
[01:17:23 - 01:17:25] Cada um tem um papel diferente
[01:17:25 - 01:17:26] Sub-agent
[01:17:26 - 01:17:28] Ele fica dentro de agent
[01:17:28 - 01:17:29] Em um arquivo MD
[01:17:29 - 01:17:30] Markdown
[01:17:30 - 01:17:31] Quem consome
[01:17:31 - 01:17:33] LLM modelo
[01:17:33 - 01:17:34] Cloud da sessão
[01:17:34 - 01:17:36] Prosa livre
[01:17:36 - 01:17:36] Ou seja
[01:17:36 - 01:17:37] Você pode
[01:17:37 - 01:17:38] Escrever do jeito
[01:17:38 - 01:17:39] Você quiser
[01:17:39 - 01:17:40] O que você achar melhor
[01:17:40 - 01:17:41] Para que serve
[01:17:41 - 01:17:43] É uma persona
[01:17:43 - 01:17:44] Um agente
[01:17:44 - 01:17:45] É uma identidade
[01:17:45 - 01:17:46] Personalizada
[01:17:46 - 01:17:47] E aqui ele não colocou
[01:17:47 - 01:17:48] Mas é muito importante
[01:17:48 - 01:17:49] Entender
[01:17:49 - 01:17:50] De contexto
[01:17:50 - 01:17:51] Não compartilhado
[01:17:51 - 01:17:52] Tá
[01:17:52 - 01:17:53] Então quando ele
[01:17:53 - 01:17:54] Chama o agente
[01:17:54 - 01:17:55] Ele vai estar com
[01:17:55 - 01:17:55] Contexto livre
[01:17:55 - 01:17:56] Cabeça fresca
[01:17:56 - 01:17:58] Skill
[01:17:58 - 01:18:00] Ele vai ficar dentro
[01:18:00 - 01:18:01] Da pasta skills
[01:18:01 - 01:18:01] Aí aqui
[01:18:01 - 01:18:02] Onde está o asterisco
[01:18:02 - 01:18:04] É o nome da skill
[01:18:04 - 01:18:05] E sempre
[01:18:05 - 01:18:06] Skill.md
[01:18:06 - 01:18:07] Sempre
[01:18:07 - 01:18:08] Todas as skills
[01:18:08 - 01:18:09] Vão ter esse nome
[01:18:09 - 01:18:12] A LLM
[01:18:12 - 01:18:12] Que é o agente
[01:18:12 - 01:18:13] Da sessão
[01:18:13 - 01:18:14] Ativa sob demanda
[01:18:14 - 01:18:15] Você pode também
[01:18:15 - 01:18:16] Criar uma skill
[01:18:16 - 01:18:17] Que o próprio sub-agent
[01:18:17 - 01:18:18] Usa
[01:18:18 - 01:18:19] Tá
[01:18:19 - 01:18:20] Então o próprio sub-agent
[01:18:20 - 01:18:21] Se você referenciar lá
[01:18:21 - 01:18:21] Ele também
[01:18:21 - 01:18:22] Pode utilizar
[01:18:22 - 01:18:23] Uma skill personalizada
[01:18:23 - 01:18:26] O hook
[01:18:26 - 01:18:27] Ele fica em settings
[01:18:27 - 01:18:30] e/ou dentro do

---

## 📄 Transcrição Integral Contínua

Estava te esperando
Então vamos lá galera, deixa eu compartilhar minha tela aqui
Vocês estão vendo?
Então vamos embora
Então a ideia galera dessa nossa cal
É justamente da gente bater os pontos que muitas das vezes
Talvez possa passar batido
Mas que atrapalha da gente conseguir de fato ter conteúdos avançados
Da gente conseguir de fato
Pô, sei lá, começar a criar a própria skill de forma mais otimizada
Entender os comandos básicos, entender a diferença terminal
Eu acho também que um
Assim, pensando no ponto de vista iniciante
Muita gente confunde bastante o que é o Cloud Code
O que é a Cloud API e o Cloud Chat
No sentido de que
Às vezes a pessoa pensa que vai
Ah, sei lá, vou criar uma solução
E a...
Ah, o que você usa de...
Ah, eu uso o Cloud Code
Mas não é que...
Ele não usa o Cloud Code na solução
Ele usou o Cloud Code para desenvolver a solução
E aí, no caso, o que ele usa de fato é uma API da Antropica
Ou a API da OpenAI
Ou a API de qualquer outra IA
Às vezes as três juntas
Como geralmente eu faço
Coloca elas em cascata, né?
Se eu quero uma operação que é mais trabalhosa
Que é mais densa
Eu coloco o Opus para raciocínio
Se a API não estiver funcionando
Vai para o Sonnet
Se a Antropica inteira não está funcionando
Vai para a OpenAI
Vai para o Gemini
Enfim, você cria um...
O que a gente chama de LLM Router
Que ela vai baseado ali na dificuldade
Ou, enfim, nos critérios que você definir
Ele vai usar aquele modelo que você colocar
Mas, para a gente chegar nesse nível
Da gente entender isso de fato
A gente precisa entender a base, né?
E aí, esse conteúdo aqui
Ele está marcando duas horas
Da gente conseguir ver tudo
Deixa eu autorizar aqui
Da gente conseguir ver tudo
Mas depende
Talvez seja mais, talvez seja menos
Então, vamos lá
Vamos ver também das dúvidas que podem surgir aí
Então, aqui
Aulão definitivo para entender Cloud Code
Sem precisar ser programador
Então, a ideia é de fato ser iniciante
Evitar termos técnicos
E usar analogias
Para a gente entender alguns conceitos
Então, deixa eu ver aqui
Esse treco aqui está congelado
Ah, tá
Vocês ainda estão vendo tudo, né?
Vocês ainda estão vendo minha tela?
Beleza
Então, essa
Compartilhar com esse guia
Já sei que eu estou usando
Vocês sumiram, né?
Vou colocar aqui para compartilhar a janela inteira
Senão ele vai ficar me travando aqui
Pronto
Então, essa obviamente sou eu
É que eu preparei essa apresentação
Já pensando em possivelmente
Iniciar o que o pessoal chama de lançamento pago
Semanal a cada 15 dias
Então, como eu sei que a galera é iniciante
A maior parte
Aqui eu já aproveitei
E já mandei uma bala só
Então, aqui
Você está no lugar certo
Se você não é programador
Por que isso?
O programador também ele conseguiria
Mas, infelizmente
Alguns programadores
Têm uma resistência
A conseguir utilizar a IA
Então, no sentido de que
O cara se acostuma a vida inteira
A fazer um processo
Pô, para mudar é difícil
Mas, o que
A vantagem do não programador é
Ele tem a mente
Livre
Para conseguir preencher
Com uma metodologia
De desenvolvimento agêntico
Talvez seja mais
O programador talvez tenha alguma vantagem
Porque ele entende o código lá
E o que está acontecendo
E na hora de você autorizar ali
O que a IA vai fazer
Isso é bom
Mas, para o não programador
Ele conseguir entender os conceitos
Talvez ele consiga ter alguma vantagem
No sentido do desenvolvimento agêntico
Se ele aprender bem os fundamentos
Que a gente vai falar
Que é depois que será
O bom spec drive
Você conseguir entender
O que a IA vai fazer
Como ela vai fazer
E o aprender a criar
Configurar certinho
Senão, você acaba criando
Uma bomba
Então, uma hora
Aquele negócio vai explodir
Na tua cara
E, para a gente evitar isso
Os conceitos fundamentais
Têm que estar ali
Então
Vai, considerando que ninguém aqui
É programador
Você já ouviu falar
Do Cloud Code
A galera está desenvolvendo
O cara aposta lá
Um negócio incrível
E fala
Ah, é muito fácil
Só usar o Cloud Code
Então, esse conteúdo aqui
Ele é focado para empreendedor
Criador
De
Empreendedores de forma geral
Que quer criar uma solução
Para a própria empresa
Ou abrir uma startup
Ou, enfim
Desenvolver um SaaS
Profissional de marketing
Que quer realizar uma automação
Que quer criar um fluxo de automação
De lá do Instagram
Ou então de campanhas do Facebook
Google Ads
E um gestor técnico
Que lidera uma equipe de tecnologia
E esse cara talvez
Tenha um pouco mais de vantagem
Se o cara tiver uma formação ali
De arquiteto
Ele já
Ele entende os conceitos
E, enfim
Basicamente o Cloud
Na sua mão
Ele vira uma equipe inteira
De programadores geniais
Tá?
Então
Enxergar o Cloud como isso
Ele é um gênio
Só que você tem que dar um norte
Senão ele faz besteira
Assim como qualquer
Programador normal
Então, vamos lá
No final
Você sabe
Tá?
Tô ainda olhando aqui
Essa coisa aqui
Deixa eu jogar vocês pra cá
Então
A diferença
A gente vai aprender
No final disso
A diferença do Cloud AI
Cloud API
Cloud Code
Onde cada um entra
Se a gente usa só ele
Só um e deixa de usar outro
Enfim
Vocabulário técnico
A gente vai entender
Sub-agents
Skills
Hooks
MCP
Cloud
Tudo em detalhe
Vamos falar também
Um negócio que muita gente
Surge dúvida
Quando a gente vai colocar
Tools
Que a gente coloca lá
Glob
Dash
Coloca
Read
Write
Enfim
São essas
Tools
Nativas
Lá que a gente coloca
Pra
Que dá permissão
Pro agente
Ou pra skill
Vamos também falar
Vamos falar do modelo
Mental de arquitetura
Casos reais
Que eu utilizo
Cloud Code
E o Roadmap
Pra
Isso aí é mais
Pro
De lá de pitch
De venda
Então não vai entrar
No nosso caso
Então
Aqui
90%
90% das pessoas
Não programadoras
Confundem
Essa parte
Talvez até
Alguns programadores
Então
Cloud Code
É diferente de
Agente de IA
No sentido comum
Que as pessoas usam
O Cloud
E IA
Se alguém tiver
Qualquer dúvida
Me dá um berro
Porque eu não consigo
Ver vocês
Porque eu minimizei
Aqui a telinha
Tá
Então
Fala eu
Manda
Deixa eu falar um negócio
Quero tirar uma dúvida
Enfim
Então
Vamos lá
Pode falar
Levantou a mão
Só pra mostrar
Que dá pra levantar a mão
Ou vai falar alguma coisa
É isso aí
Só pra levantar a mão
Pode puxar esse trem
Tá tapando a tela
Fecha ele
Ah é
Vocês estão vendo minha tela
Esqueci
Achei que era só
Apreciar pra mim
Esse negócio
Então
Beleza
Vamos lá
A Antropic
Ela tem três
Principais produtos
Por que
Três principais
Porque tem uma penca
Tem Cloud for Excel
Cloud for Chrome
Que é pra você usar
Na extensão do Chrome
Powerpoint
Praticamente
Tudo que a
Microsoft tem
A Antropic
Ela tem uma solução
Então
Tem pra Slack
Também
Que é uma função ali
De conversa
Entre pra empresa
Tem uma série
Tem o Cloud Design
Agora
Que tá muito top
Que inclusive
Foi onde eu fiz
Essa apresentação
Então vocês estão vendo
Aqui na abinha
O Cloud Design
Muito bom
Pra fazer site
Pra fazer
Apresentações
Qualquer coisa
Que envolva design
Então
Cloud AI
Que é o principal
Que é o core
Foi o início
Lá com o Char de EPT
Então
É onde você
Conversa com a AI
Você gera ali
Textos
Você vai trocar ideia
Ela te responde
E é a base
De todo
De toda a LLM
Large Language Model
Ok
Então
Só pra vocês
Uma curiosidade
Quando
A gente
Quando
Você manda uma imagem
Pro Cloud
Ele não vê a imagem
Tá
Ou pra qualquer AI
Ele não vê
O que acontece ali na frente
É que aquela imagem
É convertida
Enfim
Tem várias opções
Base
Base64
Se não me engano
Ou outras
Outras linguagens
Que viram texto
E o texto em si
É mandado pro Cloud
Então
Os modelos
De
As LLMs
Elas só entendem texto
Tanto na saída
Quanto na entrada
Ok
Então
O que criou-se
É camadas de abstração
Na frente
Que
Traduzem
O que você quer enviar
PDF
Documento
Enfim
Pra IA
Conseguir entender
Só a curiosidade
Ela só se comer
E convir a texto
Então
Cloud AI
Funciona
No navegador
Em app
Se você baixar
E a ideia é
Conversa
Você usa pra trocar ideia
Não só trocar ideia
Mas também gera documentos
Em código
Enfim
Cloud API
Aqui que tá
Muita
Que a galera confunde
O Cloud
API
API
É a função
O endpoint
Tá
Então
O que que é o endpoint
A Antropic
Ela disponibiliza
Um endereço
Onde você pode
Fazer uma requisição
Você envia um pedido
E
O Cloud
IA
Ela vai te responder
Dentro
Do seu sistema
Tá
Então
Por exemplo
Lá
Uma
Ultronchat
Que eu tenho lá
Utiliza a API da OpenAI
Pra
Como um bot
De conversa
Então
Alguém manda
Uma mensagem lá
O sistema
O sistema
Manda
Aquela mensagem
Pro servidor
Do Facebook
Porque é o WhatsApp
O servidor do Facebook
Envia pro meu sistema
O meu sistema
Envia lá pra Antropic
Antropic
Que devolve a mensagem
A resposta
Da requisição
E
O meu sistema
Envia de volta
Pro Facebook
Que envia de volta
Pra pessoa
Então é um caminho
Que acontece em milésimos de segundo
Tá
Então
O Cloud
O Cloud
API
É onde você
Cloud
Você vai falar
API
Fala
Cloud
Sei lá
Ele
Essa
É onde você coloca
A IA
Dentro da sua
Aplicação
Pra ela fazer
Alguma coisa
Ok
O Cloud
Code
É
Como se fosse
Uma casca
Que utiliza
Também
O Cloud
API
Só que
Na sua máquina
Então é como se fosse
Um
É
Você bota
Tipo um
Sei lá
Deixa eu ver
Você
Bota uma camada
De especialização
Na sua API
Lá
Tanto que
Você faz
Você utiliza
Na verdade não
Eu uso um caminho
Diferente
Me expressei mal
O Cloud
API
É diferente
Do Cloud
Code
Porque ele faz
Uma autentificação
Via a sua assinatura
Que é a mesma
Assinatura
Do Cloud
.ai
Ok
Então isso aqui
É o chat
O Cloud
Code
Vai utilizar
A mesma assinatura
Que você usa
Aqui
E aqui
Não usa
Essa assinatura
Aqui você
Vai pagar
Por uso
Tá
Então você vai
Pegar uma chave
De API
Vai armazenar
No seu arquivo
A gente vai falar
Da estrutura
De projeto
O que é um
.env
Por que é
.env
Enfim
Então aqui
Você é diferente
Você vai pagar
Diretamente
Lapa Antropic
Alguma dúvida
Nessa parte
Pode seguir
Silêncio
Eu vou considerar
Que ok
Pode seguir
Pode seguir
Fechou
Agora nem eu nem tu
Cloud AI
Então eu já adiantei
Ele abre conversa
Recebe resposta
Igual a qualquer outro chat
Brasor o app
Ele faz análise
Texto
Código
Imagens
Na verdade
Imagem aqui
Só com
Skill
Ou plugin
Ele não tem
Nativo
Ele não roda
No seu projeto
Ele não edita
O arquivo
No sentido
De dentro
Do seu projeto
Durante muito tempo
Quando não tinha
Cloud Code
Eu usava
O Cloud AI
Justamente
Para geração
De texto
De edição
De código
Resolução de bug
Essas coisas
Ele não
Ele não tem acesso
Ao seu projeto
Especificamente
Você pode
Anexar
Ele vai conseguir
Só que enfim
Não é o objetivo
Ele é o amigo
Do telefone
Conversa
Você conversa
Dá ideia
Mas ele não
Entra na casa
Então eu falei
Para colocar uma porrada
De analogia
Para quem
Talvez
Enfim
Está iniciando total
Fica mais fácil
E o Cloud
O Cloud AI
Eu utilizo até hoje
Então por exemplo
Hoje eu estava lá
Criando os specs
Lá
Utilizando
Inclusive
Nesse projeto
Aqui
Que vocês estão vendo
E aí
Algumas coisas
Que a IA
Falou que ia fazer
Eu falei
Pô
Achei meio esquisito
E aí pedi a opinião
Do Cloud
Aqui
Poderia ter usado
Tudo dentro
Do
Vem
Vem
Poderia ter usado
Tudo dentro
Do Cloud
Code
Sim
A gente vai falar
De alguns comandos
Legais
Que a gente pode utilizar
Que é
Barra
BTW
Que eu poderia
Perguntar
Para o próprio
Cloud
Por que que ele gerou
Enquanto ele está gerando
E eu posso abrir
Um outro terminal
Então tem várias formas
Da gente
Utilizar
Cloud
Code
E também
O Cloud
AI
Vai do seu costume
Vai dar pressa
Que você está
Também
As vezes a gente só quer resolver o bug
E fechar o projeto
Mas
Então fica aí
Você pode utilizar os dois
E deve até
E aqui
Continuando
O Cloud
API
Ele é a porta dos fundos
A empresa
Empresas usam
Para construir seus projetos
Produtos com
IA
IA embarcada
Cara
99%
Dos projetos
Que você tem
Por aí
Que a pessoa fala
Nossa própria IA
Criamos
Treinamos
Uma IA
Não sei o que
Esse tipo de coisa
Velho
É tudo bobagem
A pessoa só
Integrou o Cloud
API
Dentro do projeto dela
Botou ali
Um prompt
Para
De system prompt
E
Já era
Ali virou a IA
Treinada dela
Tá
Nem fez um fine tuning
Tá
Então a gente vai falar também
O que que é um fine tuning
Na verdade não vou falar
Mas só de curiosidade
Porque é mais
Começa a ficar mais avançado
Mas o fine tuning
É um treinamento
Específico
Onde você cria
Um arquivo
JSONL
Que é um arquivo
Baseado em
Chave e valor
No sentido de
Pergunta e resposta
Pergunta e resposta
E aí você tem que fazer
Pelo menos ali
Umas mil
Mil exemplos
De pergunta e resposta
Tem que ser
Evento
Tem que ser
Respostas
E
Também
Perguntas
Variadas
Porque se você
Faz isso mal
Feito
Você tem uma série
De consequências
Ele fica hiper
Especialista
Em tópicos
Em tópicos
Específicos
E ele não consegue
Responder mais nada
Então tem
Para fazer um fine tuning
Bem feito
Existe uma técnica
Também
E aí
Eventualmente
Em algum outro momento
Do treinamento
Eu posso gravar
Conteúdo disso
Mas é um pouco
Complicado
Então
Esse é o Cloud
API
Tá
Então o usuário
Aqui está o
Aqui está o seu programa
Seu app
Seu
Enfim
Você
O usuário
Manda uma requisição
Vai lá para o seu programa
Você envia a requisição
Para o servidor
Da Antropic
E Antropic
Responde
E você devolve
Beleza
Esse é o fluxo
Aqui tem
Uma estrutura
Bem básica
Da requisição
De API
Aqui ele colocou
No exemplo
Hardcoded
Que a gente fala
Que é
Aqui seria
Aqui seria
A chave de API
Mas você nunca vai fazer isso
Tá
Pelo menos
Não é uma boa prática
Você vai colocar isso aqui
No arquivo env
E vai importar
Utilizando
Do tenv
Enfim
Outras formas de você
Conseguir colocar
Dentro
Do seu projeto
E ele usou
O sony de 4.5
Está bem antigo
Esse exemplo
Então
Cloud Code
Chegamos nele
Um programa
Que você instala
No seu computador
E que age
No seu sistema
Isso aqui
Foi revolucionário
Tá
Então
A você
A partir de então
Você tem a IA
Na sua máquina
Com acesso
Ao seu projeto
Você não precisa
Você não precisa
Mais explicar
Detalhadamente
O seu projeto
Ela vai lá
E lê
O seu projeto
Basicamente
Tem um comando
Que chama
Por exemplo
Você está com o seu projeto
Em andamento
E aí você
Não usou o Cloud Code
Ainda naquele projeto
Você usa o comando
Você inicia o Cloud
A gente vai mostrar
Os comandos
Mas inicia o Cloud
Usa barra init
E ele vai automaticamente
Criar
Ou ele vai analisar
O seu projeto
Todo e vai criar
Um Cloud.md
Ali já
Com a análise
Do seu projeto
E vai facilitar
As próximas sessões
Então
Você usa ele
No terminal
Dentro dos seus projetos
Dentro
Do seu id
Que a gente chama
Que é o
Por exemplo
Aqui o
VS Code
Tá
Então eu uso os dois também
Às vezes dependendo
Do saco que eu estou
E também
Às vezes é bom
Eu
Por exemplo
Aqui são todos os specs
Só de curiosidade
São documentos
E specs
Do projeto
Tá
Esse aqui é um projeto grande
Diga-se de passagem
E aí
Então é
Só para mostrar
Então eu quero
Ter ali
Visualmente
Bater o olho
Clicar e conseguir ler o arquivo
Usa o VS Code
se eu
Pô
Se eu quero um negócio
Mais
Mais liberdade
Digamos assim
Para
Porque tem alguns comandos
Que o terminal
Ele vai ter
E o VS Code não
Vou utilizar aqui
O terminal
Tá
Usa os dois
Não existe o melhor
Existe o que você se adequa mais
E tem por último
Você conseguir
Você utilizar ele
Pelo app
Que você baixa
E aí você utiliza
Para mim
O que eu menos gosto
É o mais bonitinho
Mas é o que eu menos gosto
Porque é muito limitado
Uma série de comandos
Que ele não tem
Que você utiliza
No terminal
E no VS Code
Que pô
Faz falta para mim
Mas para um usuário
Talvez iniciante
Fica talvez mais fácil
Então
Aqui
Cloud Code
Ele lê arquivos
Escreve
E por isso
E por isso
É chamado de agente
No sentido literal
Isso aqui é um conceito
Parece bobagem
Mas
Até hoje
A galera discute
O que é um agente
E o que não é
Então
O que é uma IA normal
E o que é um agente
Então
Ele é o estagiário
Que entra na casa
Lê os arquivos
Mexe nas coisas
Executa a tarefa
Sob sua supervisão
Muita gente esquece disso
Bota lá o Cloud
Para rodar
E só
Yes, yes, yes
E
Depois
Lá
No começo
Funciona
Depois de um tempo
Ele começa a mexer
No que não deveria
E o projeto
Começa
A desandar
Então
Aqui
Uma pergunta resolve tudo
O usuário final
Vai ver isso?
Tá
Então deixa eu ver
O que ele quis dizer aqui
Você está construindo um produto
Ah, tá
A diferença
O usuário penal
Vai ter contato
Com isso?
Em que sentido?
Você criou um app
De qualquer
Que usa IA
O seu usuário final
Vai ter acesso
Vai ter contato
Com o Cloud API
Para
Seja chatbot no site
App com IA integrada
Classificador de e-mail
Tem uma série de
Qualquer coisa
Que você utilize IA
Às vezes o usuário
Nem
Às vezes é um projeto
Que teoricamente
Nem parece que tem IA
Mas que você
Coloca ali
Por exemplo
Para fazer alguma
Análise de dados
Análise
De uma coisa que é legal
Que muita empresa faz
Análise de comentários
Em redes sociais
Análise de
De lá
De chamados
No reclame aqui
E aí ele consegue analisar
E gerar o sentimento
Entender qual que é a maior parte
Dos problemas
Que são apontados
Enfim
Gera um relatório
Muita empresa usa
E a gente nem imagina
E Cloud Code
Você usa
Na sua
Na sua máquina
Para desenvolver
Tá
Diferente
Do projeto
Do projeto
Do Facebook
Que é uma
Gambiarra
Tá
Talvez a Antropic
Vá bloquear isso
Em algum momento
Ela já bloqueou
Com o Cloud
Com o Opus
Não
Esqueci
O Open Cloud
Então antes
A galera
Botava lá
Uma máquina virtual
Fazia login
Na conta
Do próprio
Da assinatura deles
E utilizava o Tire
Lá da assinatura
Tire
Significa
A quantidade
De requisições
A quantidade de uso
Que você pode ter
Sem cobrar mais
Tá
Cada conta
Vai tendo
Tires aumentados
Inclusive
Tire também funciona
Para API
Quanto mais você usa
Mais você
Tem direito de usar
Então eles vão
Limitando aos poucos
E vão
Na verdade
Você começa limitado
E eles vão liberando
Aos poucos
E
Aqui
Então é isso
Basicamente
Acho que ficou bem claro
A separação
De Cloud
API
E Cloud
Code
Certo?
Dá um aloha
Aloha
Entendido
Mestre
Beleza
Então
Ok
Seguindo
Então
Antes
Aqui
Módulo 1
18 minutos
Para não
Deves
Antes do
Cloud
Code
E o
Terreno
Ah tá
Então aqui
Nós vamos começar
Para a gente
Entender o
Desenvolvimento
Agêntico
Real
Temos que entender
O contexto
Tá
Então
Terminal
O que é um terminal
Arquivos
Git
Variáveis
Então
Aqui a gente não vai entrar
Em detalhes
Extremamente técnicos
Mas a gente
Tem que conhecer
Para saber o que é cada um
Então vamos lá
Terminal né
Tela preta
Com letras coloridas
Que é o que eu tinha
Mostrado aqui
Que é esse terminal
Esse aqui é o terminal
Do PowerShell
Que é a versão do Windows
Para a gente sair
Para a gente entrar
No WSL
Que é
Se eu não me engano
É
É o Windows
For Linux
Bagulho
Assim
E aí
Você
Através daqui
A gente consegue utilizar
Por que que a gente não usa
O PowerShell
Para fazer
O
O que que não usa o PowerShell
Ao invés
Que é o nativo da Microsoft
Porque
O Cloud Code
Ele foi desenhado
Para programadores
E
A maior parte
Dos sistemas
Servidores
Etc
Utiliza
Linux
E o WSL
É
Adaptação
A gambiarra
Da Microsoft
Para Linux
Então
É como se
A mesma linguagem
Tá
Então ele só dá uma traduzida
Para utilizar
Terminal Linux
E pra que que o
Né
E por que que mantém Linux
Simplesmente porque
Foi a origem
Onde começou
Toda
A maior parte dos servidores
Sistemas
Utilizam Linux
E é assim
E é assim que vai ser
E ele é muito bom
Tá
Então
Quando você
No primeiro momento
Você fazer
Sei lá
Por exemplo
Se eu quiser acessar
Esse projeto
CD
Barra
MNT
Barra
C
Barra
Contente
Barará
Se eu fazer isso
No começo
Pode ser que fala
Pô é muito mais fácil
Ir lá
Clicar
Abrir a pasta
Depende
Depende
Você vai procurar
Aqui por exemplo
Aqui por exemplo
Se eu quisesse
Achar onde é que está
E eu já estou dentro dele
Né
Mas se eu der um
CD
Dois pontos
Ele sai
Então aqui
Se eu quiser
Eu quero saber
Se esse arquivo
Está aqui
Ao invés de ficar procurando
Por negócio
Por
Visualmente
Então ls
Eu consigo ver
Aqui
O que é
Ah
Eu usei o comando errado
Então eu consigo ver
O que tem
Aqui dentro dele
Então depende
Do que você
Quer fazer
Se eu der
Só um ls
Normal
Eu liço
Todos os arquivos
Que tem aqui
Dentro do terminal
E você pode
Usar comandos
Concatenados
Então
Só vou dar uma limpada
A gente vai usar o clear
Para limpar
Se você quiser
Por exemplo
Eu quero
Eu quero acessar
O
Content
Intelligence
Depois
Vou meter aqui
Dois e comercial
Quero acessar
E já executar
O cloud
Pronto
Eu entrei
E executei
O cloud
Então
A mesma
Você consegue
Quando você vai pegando
A prática
A acelerar
O seu fluxo
De desenvolvimento
E por isso
Que a galera
Prefere
Tá
Então
Aí você pode usar
Comando
Color
Head
Para trocar
Você vai se adequando
Só de curiosidade
É
E aí
Beleza
Então
Essa é a diferença
Tem a interface gráfica
Você procura
Pasta
Acessa
Procura arquivo visual
Arrasta
Né
E você tem
Via comando
Linha de
Linha de comando
Né
Então
Via terminal
E
Aqui
Então
No primeiro momento
Parece que é mais difícil
Você utilizar o terminal
Mas depois
Quando você pega a prática
Você consegue fazer
Mais rápidas coisas
E acaba valendo
Mais a pena
Mas vai de cada um
Então
O terminal
Está desde sempre
A gente só
Não sabe
Então
Você nunca abriu
No Mac
Tem aqui
Aperte para você
Aperte para você
Acessar o terminal
Windows
Que a gente já viu
WSL
Mais Ubuntu
E o Linux
Padrão
Com o pinguinzinho
Que é o símbolo
Que é o mais
Que é o original
Entre aspas
Alguma dúvida
Por enquanto
Então vamos lá
Qualquer dúvida
É só falar
Então aqui
A gente vai começar
A adentrar
Especificamente
Tá
Então
É
É uma
É como é
É a árvore
A gente tem que entender
A base
Para começar
A funilar
Especificamente
Então
Só vai aumentando
A complexidade
Tá
Então por isso que é bom
Se tiver dúvida
Só falar
Então
Tudo é uma árvore
Hã?
Fala alguma
Demorou
Então
Tudo é uma árvore
Pastas
Pastas
Dentro de pastas
Arquivos
Sua casa
É um galho
Específico
Então
Aqui
A
Tá falando do
Do file system
Então o usuário
Bruno
Que é onde eu tô
Desktop
Projetos
App
.cloud
Aqui
Ele
Ah
Tá
Depois a gente vai falar
Dos tipos de cloud
Mas
Então
Tem aqui
Isso tudo é árvore
Tá
Então árvore de arquivos
E
É um arquivo
Então metáfora
É um arquivo
De uma empresa
Sala
Raiz
Departamentos
Pastas
Documentos
A raiz
Aqui é
Barra
Barra invertida
No Linux
Na verdade
A barra normal
É no Linux
E no C
É a barra invertida
No Windows
Então
Beleza
90%
Do que
Você vai
Utilizar
Aqui são comandos
Pra gente
Navegar no terminal
Tá
Então
Então
Se
Alguém quiser
Printar
Ou sei lá
Na verdade
Eu criei uma apostila
Depois eu vou mandar pra vocês
Que é o mesmo conteúdo
Que tá aqui
E aí
Só que
Pra formato de PDF
Então
Aqui
Você
PWD
Você mostra a pasta atual
LS
Quem já viu
Lista arquivos
LS
Menos
LA
Lista
Ou menos A
Também
Lista arquivos ocultos
CD
Pasta
A gente acessa
CD
Dois pontos
Volta
Uma pasta
Pra trás
CD
É
Esse
Símbolo aí
Que eu esqueci o nome
Você vai
Pra origem de tudo
Você volta
A tudão
Tá
Então
Por exemplo
Aqui
Se eu fizer
2C
Pra gente sair
Se eu fizer
CD
Aqui
A gente volta
Você viu que a gente saiu de tudo
Voltamos lá pra base
Sistema operacional
LS
A gente tem aqui
As coisas
Relacionadas
Dentro
Da origem
Tá
Então
Aqui por exemplo
Deixa eu ver
Tem
Se não me engano
É .cloud
Então
Então
Então se a gente meter
Um menos A
Lista os arquivos ocultos
Aqui o .cloud
Entendeu?
Então
O arquivo oculto
Você quer que
Não seja a amostra
No primeiro momento
Então
O
A gente vai falar disso depois
Mas existem dois
Tem quatro tipos
Na verdade
De .cloud
MD
Na verdade
Cloud MD
E
Você tem
E aqui
Existe uma hierarquia
Então
Um deles
Quando você instala o cloud
É criado
Na raiz de tudo
Que é essa pasta aqui
Certo?
Então um deles é criado aqui
E
Se a gente acessar aqui
Vou
CD.cloud
Estou dentro
LS
A gente vê
Deixa eu
Formar
É clear
LS aqui dentro
A gente vê
O que que tem
Então
Só de curiosidade
Se eu quiser
Deixa eu fazer aqui
CD
Deixa eu ver
Tem skills, né?
Então
É .cloud
Deixa eu ver se tem
Tem
Era pra fazer isso aqui
Mas enfim
Você vai navegando
Você ia concatenar
Mas não rolou
Então
É sempre bom
Porque às vezes
Pô
Você tá criando lá os projetos
E você vê que tá toda hora
Ficando confuso
Às vezes você baixou
Uma penca de
Ou o cloud se perde
Ou você viu que a qualidade
Piorou
Aí você fala
Pô
A Antropic
Que tá
Deixando
Eu já ouvi bastante
Lá em comunidade
A Antropic
Baixou a
Lançou
Sei lá
O Opus 7
E
Baixou
O .7
4.7
E baixou
A inteligência
O 4.6
Muito provavelmente
Isso pode acontecer
Claro
É
Que é a questão
De poder computacional
Mas
A maior parte
Dos casos
É porque o cara
Tem muito
Conteúdo poluído
Dentro do
Cloud
Do ponto cloud
Dele
Do projeto
Que ele tem
E também
Do próprio computador dele
Que aqui é a nível
De usuário
Então
É muita coisa
Junta
Que às vezes
Você acha
Nossa
Peguei um pack
Aqui
Com
500 skills
Pô
Você bota lá
Aquilo vai ficar carregando
Toda a sessão
Vai coluir
O seu cloud
Vai fazer você
Gastar mais
Aí o cara
Manda um oi
E acaba
A cota dele
Porque
Enfim
Tudo isso
A gente tem
Que observar
Então
Beleza
Aqui são
Alguns comandos
Então
CD
Passa
CD dois pontos
CD
Mkdir
Menos p
Cria pasta
Aqui
Touch
Cria arquivo vazio
Cat
Ele mostra o conteúdo
Nano
A gente escreve
Alguma coisa
Dentro lá
CP
CP
Copia
MV
Move
RM
Apaga
Aí
Menos R
Copia sem volta
Então é copia
E já era
Tem vários
Aqui
Uma coisa que
Tipo
Eu ainda não acho tão prático
Mas
Na verdade é prático sim
Então se eu quisesse
Escrever uma skill
Aqui
Eu estou dentro de skills
A gente tem que criar
A skill
A lógica da skill é
Você cria o diretório
Que é o nome da skill
E a skill em si
É skill.md
Então o nome da skill
Ela é o nome do diretório
Então ao invés de você utilizar o nano
O nano é para criar arquivo
Você tem que criar primeiro
O mkdir
Criar o diretório
Aqui eu vou chamar
A skill
A skill
É
Vou chamar a skill
De
João
Em homenagem
Ao João Milani
E depois vou dar
E depois vou dar
Dois
Comandos
Dois e
E vou concatenar
Já um comando
Nano
Escrever a
Skill.md
Abriu aqui a tela
De edição
Então agora a gente pode
Sei lá
Para você escrever o padrão
Da skill
É três traços
Novamente aqui
Três traços
E aqui você bota
Name
Description
Que é o básico
Que vai carregar sempre
E aqui você pode colocar também
As tools
Que a gente vai falar depois
E de algumas outras configurações
Você pode colocar fork
Para ter um contexto próprio
Enfim
Tem configurações aqui
Especialistas
Abaixo disso aqui
É terra de ninguém
Você pode
É o prompt
Então aqui você pode colocar
Personalidade
Gente boa
Mas fala bastante
Tá ligado?
Então
Aqui é
Mentira
Agora você está
Você está
Você está objetivo pra caramba
Então
É sério
Você está objetivo pra caramba mesmo
Então aqui
Gente boa
Mas enfim
Aí você vai criando
Essa é a forma
Aqui seria mais um processo
Parecido de agente
Mas é um pouco
A mesma lógica
A diferença do agente
É que
É um especialista
O agente
Você vai criar um especialista
Onde é melhor
Você
Onde ele
O contexto
Do que ele vai fazer
Não importa
Para a sessão principal
Tá?
Então
Quando que eu vou usar um agente
E quando que eu vou
Usar o próprio cloud
Da sessão
Que é aquele
Quando você inicia o chat
O agente
Digamos que eu quero
Pesquisar na internet
Exemplo mais básico
Quero fazer uma pesquisa
Na internet
E achar a documentação oficial
O que que eu quero?
Eu quero o conteúdo
Da documentação oficial
Eu não quero saber
Os links
Que ele vai acessar
Aliás
O link
Correto
Interessa
Mas não interessa
Quais tentativas
Que ele fez
Se ele tentou acessar
E foi bloqueado
Se ele pesquisou
Também o repositório
Lá do GitHub
Isso não interessa
Para o contexto
Então
Você cria um agente
Especialista em pesquisa
Na web
Que ele vai só
Jogar o conteúdo
Para a gente
A gente não quer
Até poluir
O nosso contexto
Principal
Com as tentativas
E tarará
Então
Isso aí
Aí pra gente
Se a gente quiser salvar
Isso aqui
É ctrl o
Enter
E ctrl x
Mas eu não quero salvar
Vou só ctrl x
E
Aqui
Vamos
Save
Não
Então eu não quero não
Beleza
E aí
Só que
Vocês lembram
Que eu criei o mkdir
Ls
Aparece lá
O João
Tá vendo ali
O diretório João
Tá ali
Então
Eu tenho que apagar ele
Para não deixar o negócio
Se eu não me engano
Menos m
Para diretório
Ah
Viajei
Menos r
Beleza
Seu dls de novo
O João sumiu
Então
É essa a lógica
Continuando
Essa parte aqui
Mano
Nem tenta gravar agora
Isso aí
Você pega no
No
No andamento
Então
Bota lá
Se quiser
Imprime um cartãozinho
Deixa no canto ali
Do computador
E aí
Você vai consultando
Chega uma hora
Que você pega
Agora
Essa parte
Legal
Essa parte aqui
É importante
Porque as vezes
A gente passa
Deixa passar batido
E não presta atenção
Cada tool
É um super poder
É um super poder
Então lembra
Que eu
Quando eu estava criando
Lá
A skill
João
Eu tinha colocado
Tool
Cada tool
Você
A tool
A tool que você coloca lá
Ela é muito importante
Porque isso vai determinar
O que o agente
Pode fazer
E ajuda a ele se tornar
Eficiente no que ele precisa fazer
Então digamos que você
É o agente lá de pesquisa
Ou a skill
Ou a skill de pesquisa
Mas vamos colocar no contexto de agente
Que é mais fácil de entender
Você
É um agente
Que ele vai acessar a internet
E salvar um documento
Vai
Ele vai escrever um documento
Você
Vai utilizar
Tem uma tool específica
Que é o web search
Só que comumente
Você também
Dá junto
O acesso de read
Tá
Então o read
LS nem sempre
Blob
Ok
E grip
Também
Então
Pra que?
Aqui a diferença é
O read
LS
Glob
E grip
Ele olha pra dentro
Do projeto
Ele só tem acesso
De leitura
Isso aqui é bom
Tá
Então
Geralmente
Praticamente
Todos os
Casos
Tirando casos
Muito específicos
Toda skill
Ou todo agente
Vai ter
Pelo menos um deles
Ele olha pra dentro
E
Aqui a web research
Web search
Olha pra fora
Tá
Então essa é a diferença
Se você
Ah então eu só vou colocar
O web search
Ele vai conseguir
Fazer pesquisa
Mas se você falou
Que ele tem que salvar
Isso em algum documento
Ele não vai conseguir
Porque ele não vai ter
Acesso de leitura
Então ele precisa saber
Onde que ele vai salvar
E
Write
Write né
Pra ele escrever
Nesse exemplo
De
De
Criação de documento
Ou
Enfim
Tem outras opções aqui
Então vamos falar
Especificamente
Cada uma
Read
Lê o arquivo
LS
Lista
A pasta
Lista os arquivos
Blob
Glob na verdade
Ele acha
Por padrão
Padrão
Padrão
Por exemplo
Asterisco
.py
Alguma coisa assim
Ele vai buscar
Arquivos
Num determinado padrão
O
Grap
Ele busca
Por rejex
Então ele vai buscar
Imagina que
Pô
Ele
Ele quer
Digamos
Vai
Ele usa direto
Isso por exemplo
Eu criei um projeto
Lá
E eu decidi
No meio do projeto
Que eu vou mudar
O nome
Do aplicativo
Então não vai mais se chamar
Igual aconteceu
Moon
Vai se chamar
Ultron Chat
Pô
Imagina
Eu posso fazer isso
De várias formas
Eu posso
Utilizar
O próprio
VS Code
Lá
Que é mais fácil
Mas se eu tiver
Dentro do terminal
Que é isso aqui
Eu posso
Primeiramente
Utilizar o comando
Grap
Para
Buscar
O termo
O termo
Moon
Dentro do projeto
Inteiro
E aí usar um comando
Para substituir
Toda vez que ele
Encontrar o Moon
Por
O comando
O trecho novo
A string nova
A string é texto
Tá
Então
É
Para isso você faz
Para você conseguir
Utilizar
É só um exemplo
De aplicação
Fazer ações
Ali mais rápida
E cada um tem
Um porquê de existir
Escrita
Write
Edit
Multi
Edit
Notebook
Edit
Write
Escrever
E sobrescrever
Então ele vai conseguir
Criar
E mudar
Arquivos
O edit
É apenas
Edições cirúrgicas
Ele não pode
Criar arquivos
E também não pode
Substituir
Simplesmente
Um arquivo por outro
Ele pode apenas
Editar
Arquivos existentes
Multi
Edit
Ele
Você permite
Várias edições
Tá
Se eu não me engano
Simultâneas
Não me lembro exatamente
Notebook edit
É específico
Para
Jupyter Notebook
Tá
Então é um
Isso aqui é mais
Pouco utilizado
É mais
Eu geralmente
Utilizava mais
Quando eu estava
Aprendendo
Porque aí você consegue
Executar
Cada linha
E ver se dá erro
Ou não
E execução
As tools de execução
Dash
Ele roda
Comandos
Shell
Então ele
Por exemplo
Teve um caso lá
Que eu estava
Eu estava
Fazendo lá
Um projeto
Que estava com
MCP
Do Supabase
E aí
Pelo MCP
Do Supabase
Não tinha
A ação necessária
Aí ele falou
Você tem que fazer manualmente
Aí eu falei
Não
Utiliza comando bash
Aí ele falou
Beleza
Vou usar
Aí funcionou
Então o comando bash
Permite que a IA
Execute
Ações
Por linha de comando
Bash output
Ele lê o output
Em background
BG
Background
Geralmente
Quando você vê BG
É sempre background
Então ele lê o output
E que o bash
Ele mata um processo
Então imagina que
Pô
Executou lá uma ação
E aquele processo
Está em looping
O negócio
Não sai de lá
E está no mesmo status
E está em looping
Ele executa
Ou você mesmo
Executa
Para todos esses comandos
Aqui que vocês estão vendo
Talvez tirando
Websearch
E Webfish
Fitch
Sei lá
Você executa no terminal
Aqui é nativo do Cloud Code
E orquestração
Task
Ele pode despachar
Aquila a ação
Para um outro agente
Então aqui a gente está falando
De agents
E todo o write
Ele lista tarefas
E slash command
Ele pode ativar
Comandos personalizados
Skills personalizados
Que você criar
Tá
Essa parte aqui
Alguma dúvida
Mais conceitual
Decorar
Pô
Dificilmente decora agora
Tá
Mas se você não entendeu
A diferença exatamente
De um para o outro
Eu acho que está bem
Usando o dia a dia
Ah com certeza
Mas como eu falei
Eu vou mandar o link da apostila
Depois
Então
Então aqui
Arquivos ocultos
Que a gente já falou um pouco
.cloud
.git
.env
.env
.env
.env
São arquivos muito importantes
Principalmente esses dois aqui
Quando a gente vai desenvolver projeto
Que é o .env
E o gitignore
Você pô
Todo dia
A cada minuto
Alguém faz um commit
Do env
Lá no github
E tem programas especializados
Em rodar
Buscando
Buscando
Arquivos env
Nos diretórios
Porque você consegue pegar
A chave
De API
De alguém
E aí você bota na sua aplicação
Fica
Mota em pão
Rodando lá de graça
E a pessoa
Depois vai ver a conta
Ela
Já
Pô
Já é tarde
Então
Nunca
Commit
O seu
Commit
É
Empacotar
Tá
Então quando a gente vai falar de github
Nós temos o git add
Que é pra adicionar
Aqueles
Aqui é adicionar
O que você quer enviar
O git commit
Ele empacota aquilo
Coloca aí
Como se fosse um negócio de carta
O git add
Ele pega a carta
O git commit
Ele bota dentro do envelope
Escreve o remetente
Coloca ali mensagens
Pra onde ele vai
Qual é o nome
Enfim
E o git push
Ele envia
Tá
Tem outros comandos
Git merge
Enfim
Mas a gente não vai falar disso hoje
Então
O git check out
Tem vários
Que são muito úteis
Mas aí fica pra parte
Mais especializada
Então
Temos o ponto
Cloud
Ponto git
Ponto env
E o ponto ignore
O git
O ponto git ignore
É onde você coloca
Os arquivos
Que você não quer
Que sejam enviados
Pro seu repositório
Tá
Então
O repositório
É aquele link
Do github
E aí
Por que
Ah
Mas por que
Que alguém faz isso
Porque muitas das vezes
Você tem o seu
O seu repositório
Ele é público
Ou seja
Qualquer pessoa pode acessar
E se você manda o seu env
Pra lá
Você vai
Ter postado
Suas credenciais
Se o seu repositório
Ele é privado
Menos risco
Porém
Mesmo assim
Nunca é bom
Você enviar
O ponto env
O arquivo env
Porque
Digamos que um dia
Você decida
Abrir o repositório
Aquele arquivo env
Mesmo você apagar
Ele fica no histórico
Então
Tem consequências
Que não são boas
Tem como resolver depois
Mas enfim
Não é pra agora
Então
Você roda ls
Não vê
O ponto cloud
Acha que sumiu
Ou que o arquivo
Não existe
Mas ele tá lá
Você usa o ns.la
Ou o ls
O ls
Traço a
Ele vai
Mostrar os arquivos
Que a gente já viu
Na prática
Aí
Temos o arquivo env
Ele é o cofre
Do projeto
Chaves
De APIs
Elas
Chaves de APIs
E senhas
Não ficam no código
Ficam no arquivo
Separado
Fora do git
Então
O arquivo .env
Nunca vai pro git
Que eu já falei
Sempre adicione
No git ignore
Git ignore
E
Ele é o cofre
Funcionário
Sabe que existe
Sabem quando usar
Mas a combinação
Fica fora do manual
Então
Inclusive
Dentro das settings
Você pode definir
Se você quer
Que o cloud
Tenha acesso
Ao seu env
Ou não
Então
Você pode definir
Isso lá
No settings
E aqui tá um formato
As API
As API keys
Então
Stripe
Database
Database
URL
Antropic
API key
Então
E aqui no git ignore
Você coloca
Os arquivos
Que você não quer enviar
E o git
E o git
É a máquina
Do tempo
Tá
Então
Você
Aqui são os comandos
Básicos
Pra você
Iniciar o repositório
Você cria
Você cria lá no github
Primeiro
E você utiliza
O git nit
Pra ele
Iniciar
Então ele vai salvar
O ponto git
O ponto git
Dentro do seu sistema
Quando você inicia
Git status
Pra você ver
O que mudou
Em relação
Ao repositório local
Então
Pô
Você colocou lá
Você enviou um git
E aí você editou
Um arquivo localmente
Git status
Ele vai apontar
O que tem de diferente
Git add
Ele prepara
Ele adiciona os arquivos
Pro commit
Que o commit
É essa parte
Que eu falei
Que é empacotar
Colocar endereço
Que é
Que geralmente
Quando você vai fazer
O git commit
Menos m
É importante
Você colocar
Uma descrição
Daquilo
Que você tá enviando
Fica muito mais fácil
Você entender
Depois o que foi feito
Hoje
Quando você
Como o Cloud Code
É muito mais fácil
Você pedir
Pra ele fazer
Porque ele já gera
Uma descrição
Extremamente descritiva
Pô
Quem nunca
Eu ontem
Três horas da manhã
Fazer um commit
Git add
Git
Git add
Ponto
Que vai tudo
É
Nem
O certo é você
Fazer o git add
E o caminho exato
Do arquivo
Que você vai enviar
Pra você saber
E poder voltar
No tempo
Igual fala aqui
Caso você queira
Mas pô
Git add
Que vai tudo
Ele pega
Tudo junto
Git commit
Menos m
Aí você bota
Lá o endereço
Você coloca
Qualquer coisa
Você dá um tapa
No teclado
E envia
Que aí você já
Tá cansado
Mas isso é ruim
Depois pra você entender
O que você fez
E git push
Ele envia
Você pode enviar
Pro
Diretório principal
Git push
Origin main
Se for main
O seu diretório principal
Ou você pode
Criar um branch
Que nós chamamos
Que é como se fosse
Uma ramificação
Pra depois
Você fazer um merge
Que é
Depois de estar tudo certo
Você junta os dois
Que é
É pra você
Enfim
Imagina que você
Tá em uma equipe
Todo mundo mandando
Git push
Origin main
E aí
Pô
Vira uma zona
Todo mundo
Tá mandando lá
E
É
Às vezes
O cara manda um negócio
Que tá errado
Aí você tá editando
Outra parada
E o bug
Que ele criou
Vai interferir
Enfim
Então cria-se
Branches
Pra que depois
Faça ali
A verificação
Se tá correto
E aí sim
Você junte
No projeto
Final
E agora sim
Cloudion
Vamos falar do
Cloudion Code
Então instalação
Pasta mágica
Memória do projeto
Comandos
Vamos lá
Por que não usar
O Cloud
Só o Cloud AI
Aqui a gente já falou
Ele é mais focado
Ali na conversação
E dá mais trabalho
Você ficar copiando
E colando
Arquivos lá
Ou fazendo upload
Enfim
Cloud Code
Ele consegue ler
Os arquivos direto
Ele edita
Roda comandos
Memória persistente
Você pode automatizar
Execuções
Então cria lá um hook
Pra ele salvar a documentação
Teve até um cara
Que perguntou lá
No treinamento
Ele perguntou
Eu não entendi
Para que serve os docs
E como mantém ele atualizado
Aí eu falei pra ele
Eu falei
O doc é um arquivo
Apenas de leitura
Pra você documentar
Tudo que está sendo feito
E pra você atualizar
Ou você pode pedir
Pra IA automaticamente
A IA fazer isso pra você
Depois de finalizar
Alguma coisa
Mas pra você
Não esquecer
Você pode criar um hook
Que o hook
Ele vai
Tem dois
A gente vai falar
Acho que não falar de hook
Nesse negócio
Nessa apresentação
Porque é um pouco
Mais avançado
Mas só de curiosidade
O hook
Você coloca
Tem
Acho que tem
Dois ou três tipos
Mas dois principais
Com certeza
Que é o
Pre-to-use
E post-to-use
Então o pré
Ele vai lembrar
IA
Antes dela fazer
Alguma ação
E o post-to-use
Ele vai avisar
IA
Após ela executar
Uma ação
Então se ela
Aditou um arquivo
Vai aparecer lá
Ó
Lembra
Verifica se você
Precisa atualizar
A documentação
Então isso vai ficar
Automático
Você consegue definir isso
E você
Configura o hook
Dentro de
.cloud
Barra hooks
E aí
Barra o
Que você quer criar
É um arquivo
.sh
Ele é
Ou também
JS
Depende da complexidade
E esse arquivo
Ele é diferente
Ele é realmente
Ele é realmente código
Então
Ele precisa ter uma estrutura
E precisa estar correto
Aí pra
Eu recomendo
Utilizar IA
Pra você criar ele
Que aí é mais fácil
Ao invés de ficar codando
Lá
Enfim
E aí
E aí
Você coloca
Referencia ele
No settings.json
Tá
Então tem que colocar lá
Pra IA saber
Que existe o arquivo
Então
Cloud Code
Para não programadores
Imagine que ele é um estagiário
Brilhante
Ele é um programador sênior
Ele já leu a internet inteira
Tem acesso
A sua mesa
Sempre pergunta
Antes de coisas sérias
E esquece
Quando vai embora
Um estagiário brilhante
Então
Pode contratar
E ele pode contratar especialistas
Que são sub-agents
A galera fala
Agents
Agents
Team Agents
Mas o termo oficial
Da Antropic
É sub-agents
Tá
Porque ela considera
O próprio Cloud Code
Da sessão
Como um agent
O oficial
Então
Estagiários especializados
No que ele chama
Com contextos específicos
Então
Imagina que
Pô
Você tá lá
Desenvolvendo
Você tá estressado
O dia inteiro
E aí
Você quer resolver um problema
E você já não tem
Cabeça pra fazer aquilo
Você chama um sub-agent
Ele vai estar com a cabeça
Fresca
Fora do contexto
E vai
Às vezes
Olhar por um outro ângulo
Que você não viu
Então aqui
Três comandos
Que você
Quer?
Três comandos
Que você está usando
Instalar
Então
Vou só dar um zoom
Aqui
Não funciona o zoom
Então
Aqui
NPM
Install
Menor G
Antropic
AI
Cloud Code
Ele
Ele
Ele
Quebrou linha
Aqui
Mas
O comando
É
NPM
Ou
PNPM
Depende do que você está usando
Tem outros também
Install
Menor G
Menor G
Arroba
Antropic
Traço AI
Barra
Cloud
Code
Beleza?
Aqui
Aqui
Não vou instalar
Mas seria
Essa linha
Aqui de comando
Inclusive
Às vezes
Muita gente
Instala o cloud
Em várias partes
Do projeto
Instala
Na raiz
Depois instala
Então
O NPM
Ele é
Ele é um
Putz
O NPM
Ele é
Um negócio
Muito gigante
Então o que foi hackeado
É uma
Um pacote
Digamos assim
Então
Isso já aconteceu
Outras vezes
Não
O NPM
Em si
Ele não foi hackeado
O que foi hackeado
É o pacote
Lá dentro do NPM
Por exemplo
Eu criei uma vez
O PIP
É o equivalente
Ao NPM
Só que pra Python
Tá
Então
Eu criei uma vez
Um pacote
Que você podia instalar
Se eu não me engano
Era
Era
B, M, M, I
Eu não lembro
Não lembro
M, I
Acho que era um pacote
Que você conseguia instalar
Por PIP
Instal
PIP
Instal
M, I
E aí
Ele era
Era uma ramificação
Daqueles
Agentes
Que hoje em dia
Ele quase ninguém mais fala
Aquele framework
Lá do
O cara que também chama João
Esqueci o nome do framework
Você lembra
O João
Crew AI
Lembra aí
Crew AI
Isso é
Crew AI
Que é
É
É
Mas
Foi antes
Ele ganhou 100 milhões
Ali
E tá feliz até hoje
Eu acho que ele
Eu acho que ele vendeu
Ele continuou como CEO
Mas eu acho que ele
Se não me engano
Ele vendeu
Foi pra própria
Open AI
Não foi?
A Open AI
Na verdade lá
Foi uma reunião
De investimento
Aí não foi nem venda
Foi mesmo patrocínio
Dela
E aí
Ficou por ele lá
É
100 milhões
Vocês tão falando
Do João Moura
É
É
Ele tá aqui
No Vale do Silício
Ele tá bombando aqui
Ficou do mesmo jeito
Mas com o Crew AI
Com o Crew AI
Ele ajudou pra caramba
Os agentes hoje
Basicamente
Vender ele
Essa função
De tudo
Que a gente tá usando
De agentes hoje
Foi do João Moura
Ele é pico
Que não vai
Do Silício até hoje
O Open
O Open
Cal
Foi copiado dele
Pico
Que não vai
Do Silício até hoje
Então
É que
Na verdade
Ele fez uma abstração
Lá em cima
De um negócio
Que já existia também
Que a gente já usava
Que chamava
Langchain
Que é
Ele
É um processo
Onde você
Manualmente
Consegue fazer
Orquestração de agentes
Tá
Então
Só que
É mais
O que ele fez
Foi criar um SDK
Que a gente chama também
Então
Por exemplo
O Langchain
Ele era
Mais
Bem focado
Em programador
Que você tinha que criar
Os negócios lá
Tudo
O que ele fez
Foi criar uma versão
Simplificada
Daquela abstração
Então
A função de agente
Já meio que existia também
Entendeu
Só que o que ele fez
Foi
Tornar aquilo
Mais palatável
Utilizável
Certo
E
Enfim
Foi top
Aquilo na época
É que
Eu digo
No sentido
De que
Hoje
Na mídia
Não tá
Na mídia
Pelo menos
Na nossa bolha
Não
Não
Não
Não vejo mais
Provavelmente
Ele
Pô
O cara tá ganha lá
Mas
Talvez
Funcione em background
De algumas coisas
Enfim
Não sei
Não acompanho mais
O no
O leg press
E o leg chain
Evoluiu até agora
Tá evoluindo
E ele
Você não vê mais
Fique de nada
Só lá mantendo
O que já existe
Se tiver
Aqueles canvazinhos
Mas assim
Nada que surpreenda
Que esses outros
SDK
É
Mas o
Enfim
Foi
Foi
Foi muito interessante
E muito
E com certeza
Ele foi precursor
De várias tecnologias
Que hoje
Que a galera desenvolveu
Né
Porque
É aquele negócio
Às vezes o cara
Ele faz uma solução A
E aí
Um cara
Outro cara
Ele vê aquele
E fala
Pô eu podia aplicar isso
Dentro de outro contexto
E não sei o que
E aí quando você vê
Cria uma
Uma ramificação gigantesca
Inclusive com ele ajudando
Né
Pelo que vocês falaram aí
Mas eu particularmente
Fazia tempo
Que eu não
Não parei
De
Até porque
Hoje em dia
Você tem opções
Mais simples
De utilizar
Do que a
Que o AI
Mas
Então vamos lá
O próprio Cloud
Tá investindo nisso
Né
Então
Depois a gente vai falar
Sobre isso
Então
Três comandos
Que você está usando
Barará
Cloud
Versium
Aqui a gente
Se você
Se quiser saber
Qual versão
Que está instalada
Deixa eu só
Voltar para a raiz
Aqui
Você vai lá
Parará
Oh meu Deus
Teclado está torto
Então a minha versão
Está aqui
Está
E
Se não me engano
Deixa eu ver se
A gente
Não lembro se
Acho que é
Só
Up
Up
Ah não lembro qual
Que é o comando
Ah é esse aí
Tá
Dois traços
Então
Deixa eu ver se ele
Buscou alguma coisa
Checking updates
Qual que era a versão
Estou na versão mais atualizada
Então beleza
Aí
Inclusive
Não precisa se preocupar com isso
Porque o próprio cloud
Por default
Default
É um termo que significa padrão
Então por padrão
O cloud
Ele mesmo
Já deixa ativado
As atualizações
Então sempre que uma atualização
Sai o próprio cloud
Code
Ele se atualiza
Você pode desativar isso
Mas não vale a pena
Então
Aqui são os principais comandos
Então
O diretório mágico
Que é o ponto
Cloud
Tá
Muita gente fala
E todo mundo
Enfim
Basicamente
Ele é
O diretório
Só que
Muita gente fala
Só que
A maioria usa errado
É
Incrível que pareça
Embora ele seja
Básico
E fácil de entender
Então
Tudo está dentro
Do ponto cloud
É interpretado
Pelo cloud
Code
Automaticamente
Então é aquilo
Que eu tinha falado
Você tem
Quatro tipos
Desse arquivo aqui
E principalmente
Do cloud MD
Também
Mas
Esse
Esse arquivo
Ele
É onde está
A cabeça do cloud
Code
Digamos assim
Tá
Então
Aqui você define
Agents
Skills
Comands
Rules
Que são regras
Do seu
Do seu projeto
Então imagina
Que você
E cada um
Deles
Você vai ter
Um porquê
De criar
Tá
Então
O
Agents
Ele é um agente
Que atua
Fora do contexto
Especializado
A skill
É um procedimento
Sob demanda
Então o próprio cloud
Decide
Se ele vai usar
Ou não
Comandos
São atalhos
Customizados
Que você
Predefine
Para o cloud
Utilizar
Caso ele
Sei lá
Queira
E skills
Também
Você pode criar
Por exemplo
Barra commit
Tem gente que cria
Esse evento
De commit
Em comandos
Eu
Por questão de hábito
Coloco em skills
Mas
Eu aciono
Enfim
Mas
Você
Tanto faz
E rules
São regras
Específicas
Obrigatórias
Do seu negócio
Que você define
Tá
Então
São outros
Diretórios
Também
Tem o hooks
Também
Que eu já citei
E enfim
Tem outras opções
Aqui que você pode criar
Mas esses são os principais
E a metáfora
É a cozinha
De um restaurante
Você organiza
Utensílios
Receitas
Regras
E qualquer chefe
Pode chegar
E trabalhar igual
Cloud MD
O Cloud MD
Você tem que pôr
Apenas
As regras
Que você vai ter
Naquele projeto
Só que
Sem entrar
Em detalhe
Assim
No sentido de
Se você quiser
Colocar
Documentação
Etc
Não é o lugar
De você pôr nele
Aqui você tem que pôr
Apenas
Você pode pôr
Por exemplo
Onde está a documentação
Então
Você pode colocar aqui
Ah
Lista de clientes
Está salva
No arquivo
Docs
Barra
Client list
E aí
Use para
Se quiser
Tal coisa
Então você
Você coloca
Você marca
Registra onde está
Mas você não coloca
A lista de clientes aqui
Porque
Você quer deixar isso aqui
Sempre enxuto
Se eu não me engano
A recomendação é
Máximo 200 linhas
Tá
Máximo
Não
Máximo 300
Porém o ideal
É máximo 200
E
200 linhas
E aqui também
Você utiliza
É meio livre
Você pode colocar
Escrever
É como se fosse um
Prompt more
Que você está criando aqui
E se você já tiver um projeto em andamento
E você utilizar o comando barra init
Ele já cria o Cloud MD
Automaticamente para você
Na raiz do projeto
Ele não falou
Ele não falou
Mas eu vou falar aqui
Você tem diferentes tipos de Cloud MD
Você pode criar a Cloud MD lá na raiz
Que eu já falei aqui
Você pode criar o Cloud MD dentro do projeto
Você pode criar outro Cloud MD dentro de um diretório específico
Isso aí
Inclusive a própria Antropic não decidiu exatamente qual que é a instrução correta disso
Porque você pode definir em rules também
Regra de negócio
Mas você também pode criar o Cloud MD dentro de um diretório
Então como é que funciona?
O Cloud
Existe uma hierarquia
O Cloud MD lá da raiz do seu computador
Ele vai ser aplicado a todos
Qualquer projeto que você for criar
Então ele é o que tem que ser o mais enxuto possível
Então em que você vai pôr nesse Cloud MD dentro lá da raiz do seu projeto
Você vai pôr apenas especificações de arquitetura
Então aqui
Deixa eu ver
Eu estou aqui
Para a gente acessar ele
Eu vou de cd.cloud
Aqui
Barra
Não sei se está
Barra
Cloud MD
Ou desculpa
Cd
Aqui Cloud
E aí eu vou dar um catch
Cloud.md
Deixa eu ver o que ele está falando aqui
Cd
Barra
Aqui
Menos A
Barra
Ah
Ué
Por que ele não tinha dado então
Beleza
Está aqui
Então
Ah eu acho que eu não tinha colocado os dois E comerciais
Para concatenar
Enfim
Então aqui está o Cloud MD
Certo
Esse Cloud MD aqui
Ele só tem instruções de arquitetura
Então eu falo que
Arquitetura monolithic first
Que é para você começar a desenvolver
Uma
Um MVP
Isso é um
Isso aqui é um protocolo
Protocolo de arquitetura
Então geralmente a gente parte do princípio de
A monolithic first
Que é aquele lá de você colocar front-end
E back-end junto
Obviamente não junto
Mas dentro do mesmo repositório
Lá do mesmo projeto
Para que você tenha velocidade de desenvolvimento
E adicione complexidade
Caso
Surja a necessidade
Então que aí para a gente adicionar essa dificuldade
A gente vai ter microservices
Que estão
Cada
Você dividir em
Cada servidor vai ser um serviço específico
Focado só em alguma coisa
E aí você consegue aqui
Vertical Slice
Arquitetura
Que organize a feature
Caso de uso
Tem também
Domain Drive
Em design
Então
Cada arquivo
Cada diretório
Ele vai ter uma estrutura específica
Cada diretório é um universo isolado
Então por exemplo
Antes
A galera antiga
Ela fazia lá o diretório
E colocava
O nome do projeto
Aí barra
Database
Aí dentro do barra database
Botava todas as tabelas
E aí
E depois criava lá
Projeto barra API
E colocava todas as APIs
Enfim
Hoje em dia
O mais
O melhor padrão
De arquitetura
É você utilizar
Sobdomínio
Então você vai colocar lá
O exemplo
Sei lá
Deixa eu lembrar
Um específico
Barra cadastro
E aí dentro de cadastro
Vai ter
Como eu esqueci o nome
Da padrão de tabela
Mas você vai colocar
Sei lá
Tipo
Cadastro
Que é
Exatamente
Que é o database lá
Depois você vai colocar
A API
Daquele processo
Então você cria
Micro projetos
Por
Por
Por
É
Por tema
Por assunto
Por especificação
Por serviço
Tá
Então ao invés de ter isso
De você centraliza
Todos os arquivos
Por tipo
Você agora
Organiza eles
Por aplicação
Então seria esse o resumo
Correto
Ao invés de ser por tipo
Todas as tabelas
Num lugar
Você bota
Eles dentro de
Por aplicação
Que ele vai executar
E
Esse
Cloud MD
Ele vai ser
Ele vai ser
Juntado
Digamos assim
Com
O cloud
Que tá no seu projeto
Então
Se
Só que
O cloud
Do seu projeto
Ele tem
Ele tem
Como é que fala isso
Ele tem privilégio
Ele tem
Ele vai sobrepor
O cloud
Lá
Do
Que você colocar
Aqui
Na raiz do usuário
Por quê?
Digamos que você
Cria um padrão
De arquitetura
Só que especificamente
Nesse projeto aqui
Você quer usar um outro
Então o cloud
Ele vai pegar
Ele vai falar
Opa
Se tiver informações
Desencontradas
Vai valer
O que o cloud
Do projeto disser
O cloud.md
Do projeto disser
Então ele
Meio que sobrepõe
Tá
E
Se você tiver um cloud.md
Dentro de um diretório
Específico
O cloud
Quanto mais próximo
Do que ele vai fazer
Mais ele vai sobrepor
O anterior
Então
Quanto mais distante
Do projeto
Menos prioridade
Ele tem
Só pra vocês entenderem
Só que ele junta
Os três e manda
Quando for o caso
Então por isso
Que ele tem que estar
Sempre sucinto
Objetivo
Pra evitar
Poluir
O
Poluir
O que você tá fazendo
Então
Comandos nativos
Dentro do cloud code
Isso aqui é interessante
Help
Pra você listar
Todos os comandos
Barra clear
Pra limpar o histórico atual
Ou
Mas aqui
Às vezes é mais interessante
Você preservar o histórico
E só
Ctrl C
Pra sair
E aí você inicia
Uma nova sessão
Porque aí se você quiser
Voltar
Naquele contexto anterior
Você volta
Você consegue ver
O que foi feito
Barra cost
Pra você ver
Quanto que gastou
Naquela sessão
Barra agents
Pra você listar
Pra você listar
Os usuários
Existentes
E também
Você pode usar
Esse comando
Pra criar também
Tá
Então você pode
Usar ele
Pra criar
Um agente
E aí você vai
Inclusive a própria
Antropic
Recomenda
Criar agentes
Por esse caminho
Que é
Ele você vai
Descrever
O que você quer
Que o agente
Faça
E o próprio cloud
Vai criar o agente
Pra você
Rewind
Esse aqui
É muito útil
Vejo pouca gente falando
Esse comando aqui
Digamos que você tá lá
Tá escrevendo
Tá gerando projeto
E deu merda
O cloud apagou
Alguma coisa
Que não devia ter apagado
Você não viu
E foi indo
Foi indo
Quando você vê
Tá um caos
Você consegue
Utilizar o comando
Barra
Rewind
Ele vai listar
Todos os checkpoints
Cada checkpoint
É uma conversa
É uma resposta
Que o cloud te deu
E aí você consegue
Utilizando as setas
Navegar
Até aquele
Até o momento
Onde ele fez a cagada
Você seleciona
E você pode escolher
Entre
Só voltar na conversa
Ou voltar na conversa
E restaurar código
Então
Isso é muito bom
Pra você
Se dá algum erro
Você consegue voltar
Antes daquele erro
Ser cometido
E aí
Isso é muito útil
Demais
Pra quando você tá desenvolvendo
O barrenite
Que a gente já falou
Que ele vai
Ler o projeto
E criar um cloud MD
Na raiz do projeto
O barra compact
Ele vai compactar
A conversa
Em um resumo
Barra model
Você consegue trocar de modelo
Ou ver qual modelo
Tá sendo utilizado
Sonet
Opus
Raikul
Barra permissions
Você consegue gerenciar
As permissões
E a low list
Aquilo que a gente define lá
Em settings
.json
E o barra
BWT
Que é o que eu tinha falado
Que você consegue
Mandar mensagens
Pontuais
Para o cloud
Então digamos que ele
Está 8 minutos
Gerando uma ação
E está lá
8 minutos
Você fala
Mas parece que não está rodando
Você utiliza o
Barra
BWT
E pergunta
Você travou
Ou você está funcionando
Aí ele fala
Não, está funcionando sim
Só estou esperando
Terminar o deploy
Porque às vezes
Ele roda um comando lá
Bash de deploy
Você nem viu
E está lá
E demora
Dependendo do que ele está
Deployando
Ou o que ele está
Buildando
Que é mais demorado
Deploy é rápido
Build que demora
Então ele está
Fazendo o build lá
E aí ele está aguardando
Então só é bom
Para você saber
É muito útil também
Tem vários outros comandos
Usa o barra help
Para você poder
Ter uma noção maior
Então só voltar aqui
Barra
Tararã
Clear
CD
Barra
BMNT
Barra
C
E aqui
Sei lá
Tem um astro
Ops
Astros
E comercial
E aqui
Vamos de
Cloud
Então
Acessei
E ativei o Cloud
Barra
Help
Aparece aqui
Cloud
Understand
Barra
O que ele está falando aqui
Ah tá
Você pode passar
As setinhas aqui
Então comando
Você vai indo para baixo
Vai aparecendo os comandos
É porque está com a tela apertada aqui
Então vai aparecendo para baixo
Aqui
E você vai
E você pode ver
O que cada um faz
Ver o que é melhor para você
Pode criar comandos
Geralmente quando você
Você baixa
Algum
Mais
Algum skill
Ou alguma coisa
Ele vai aparecer aqui
Por exemplo
Aqui se eu não me engano
Eu tenho
Não
Nesse aqui não tem não
Mas enfim
Então
Aí se eu utilizar o
Barra
BW
Não vai ter
Não tem mensagem
Porque ele não está
Ele não está executando nada
Vamos falar também rapidamente
Isso aqui é novo
Então vamos
Para a gente
Só para vocês verem
Eu vou duas vezes aqui
Para sair
Clear
E eu vou abrir
A tela
De visualização de agentes
Então a gente vai usar
O comando
Cloud Agents
É diferente
Não é o mesmo
Não é o terminal do cloud
Tá
Aqui
Você consegue ver
As últimas ações
Que os agentes fizeram
Então
Fly.io
Documentation Research
Foi a aula do Facebook
Que eu estava gravando
Profile, drop-down
Menu Implementation
E aí você consegue usar
Seta para abrir
Então
Seta para a esquerda
Na verdade aqui
Deixa eu ver
Deixa eu dar um ask
E voltar
Seta para a esquerda
Ele volta
Seta para a direita
Ele acessa
Beleza
Aí você consegue ver
Deixa eu ver o que aconteceu aqui
Vou voltar
Deixa eu ver esses agentes aqui
Está abrindo
Aí
Esse foi
O lançamento
Um dos lançamentos
Da Antropic
E aí você pode
Deixa eu ver aqui
O que mais que ele fala
Space to happily
Contra x
To delete
Shortcuts
Enter to open
Aí se você quiser
Abrir um novo agente
Basta você escrever
Aqui embaixo
Não precisa fazer nada
Escrever
Ele vai abrir uma nova
Work free
Work tree
Que é uma árvore de trabalho
Então isso é muito útil
Para você
Se você quiser criar
Diversos times de agentes
Que vão executar
Mas
Você tem que executar isso
Da forma correta
Porque
Vocês lembram
Que eu
Estava no Astros
Lembra
Eu estava no projeto Astros
Se você olhar aqui em cima
Eu vou passando o mouse
Ele vai trocando
Quer ver aqui
Astros
Tal
E aí dentro aqui
De content
Intelligence and Guine
Então
Ele vai
Você consegue acessar
Árvores de trabalho
Diferentes
Que você criou
De um mesmo lugar
Então você consegue
Trocar projetos diferentes
Dentro dessa telinha aqui
Isso é top
Porque
Pô
Imagina que você está trocando
Cinco projetos
Você consegue
Criar eles aqui dentro
Só que você tem que especificar
Para ele
Porque senão
Ele cria tudo na mesma
E você está achando
Que você está editando
O projeto X
Ele está em Y
Então
Só tomar cuidado com isso
Mas isso é
Ainda vou gravar uma aula
Só disso
Que tem outras coisas também
Então
Beleza
Alguma dúvida
Por enquanto?
Só explicar aí
Professor
Que
Ele facilitou
Em meio de cloud
E a gente
Lá no cloud
Só apertar a setinha
Para o lado esquerdo
Assim
Que ela abre
Ah
Dentro do cloud
Da sessão do cloud
É
Sim
É porque
Porque para você
Acessar ele direto
Também tem esse atalho
Mas sim
Verdade
Você consegue
De dentro da sessão
Lá
Aí
Aqui então
Quatro maneiras
De estender o cloud code
Depois desse módulo
Você nunca mais
Vai confundir sub-agent
Com hook
Então vamos lá
Cada um tem um papel diferente
Sub-agent
Ele fica dentro de agent
Em um arquivo MD
Markdown
Quem consome
LLM modelo
Cloud da sessão
Prosa livre
Ou seja
Você pode
Escrever do jeito
Você quiser
O que você achar melhor
Para que serve
É uma persona
Um agente
É uma identidade
Personalizada
E aqui ele não colocou
Mas é muito importante
Entender
De contexto
Não compartilhado
Tá
Então quando ele
Chama o agente
Ele vai estar com
Contexto livre
Cabeça fresca
Skill
Ele vai ficar dentro
Da pasta skills
Aí aqui
Onde está o asterisco
É o nome da skill
E sempre
Skill.md
Sempre
Todas as skills
Vão ter esse nome
A LLM
Que é o agente
Da sessão
Ativa sob demanda
Você pode também
Criar uma skill
Que o próprio sub-agent
Usa
Tá
Então o próprio sub-agent
Se você referenciar lá
Ele também
Pode utilizar
Uma skill personalizada
O hook
Ele fica em settings
e/ou dentro do
