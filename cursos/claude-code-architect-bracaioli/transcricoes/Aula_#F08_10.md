---
tipo: transcricao-aula
curso: Claude Code Architect
especialista: Bruno Bracaioli
modulo: "03. Imersão AgêncIA - Gravações"
tag: "#F08"
message_id: 10
duracao_minutos: 66.0
tamanho_mb: 1375.71
atualizado: 2026-10-19
---

# #F08 03. 06 26 Criando um MCP Personalizado do Zero!

- **Curso:** [[cursos/claude-code-architect-bracaioli/CURSO|Claude Code Architect (Bruno Bracaioli)]]
- **Módulo:** `03. Imersão AgêncIA - Gravações`
- **Duração:** `66.0 min` | **Tamanho do Arquivo Original:** `1375.71 MB`
- **Cérebro de Referência:** [[cerebros_referencias/Bruno_Bracaioli/PERFIL_E_FRAMEWORKS|Dossiê Bruno Bracaioli]]
- **Voltar ao Índice:** [[cursos/claude-code-architect-bracaioli/00_INDICE_CLAUDE_CODE_ARCHITECT|Índice de Aulas]]

---

## ⏱️ Transcrição Detalhada com Carimbos de Tempo

[00:00 - 00:29] E aí
[00:30 - 00:59] E aí
[01:00 - 01:29] E aí
[01:30 - 01:35] E aí
[01:35 - 01:40] E aí
[01:40 - 01:45] E aí
[01:45 - 01:50] E aí
[01:50 - 01:55] E aí
[01:55 - 02:00] E aí
[02:00 - 02:05] E aí
[02:05 - 02:10] E aí
[02:10 - 02:16] E aí
[02:16 - 02:21] E aí
[02:21 - 02:26] E aí
[02:26 - 02:31] E aí
[02:31 - 02:36] E aí
[02:36 - 02:41] E aí
[02:41 - 02:46] E aí
[02:46 - 02:51] E aí
[02:51 - 02:57] E aí
[02:57 - 03:02] E aí
[03:02 - 03:07] E aí
[03:07 - 03:12] E aí
[03:12 - 03:17] E aí
[03:17 - 03:22] E aí
[03:22 - 03:27] E aí
[03:27 - 03:32] E aí
[03:32 - 03:32] E aí
[03:32 - 03:38] E aí
[03:38 - 03:43] E aí
[03:43 - 03:48] E aí
[03:48 - 03:53] E aí
[03:53 - 03:58] E aí
[03:58 - 03:58] E aí
[03:58 - 03:58] E aí
[03:58 - 04:03] E aí
[04:03 - 04:03] E aí
[04:03 - 04:08] E aí
[04:08 - 04:08] E aí
[04:08 - 04:13] E aí
[04:13 - 04:13] E aí
[04:13 - 04:18] E aí
[04:18 - 04:18] E aí
[04:18 - 04:24] E aí
[04:24 - 04:24] E aí
[04:24 - 04:29] E aí
[04:29 - 04:29] E aí
[04:29 - 04:29] E aí
[04:29 - 04:29] E aí
[04:29 - 04:34] E aí
[04:34 - 04:34] E aí
[04:34 - 04:34] E aí
[04:34 - 04:34] E aí
[04:34 - 04:36] E aí
[04:36 - 04:36] E aí
[04:36 - 04:38] E aí
[04:38 - 04:44] Som
[04:44 - 04:44] Som
[04:44 - 04:49] Alô
[04:49 - 04:57] Fala aí galera
[04:57 - 04:58] Beleza
[04:58 - 04:59] Como é que vocês estão?
[04:59 - 05:01] Começando um pouquinho mais tarde hoje
[05:01 - 05:02] Do que ontem
[05:02 - 05:04] Mas vamos pra cima
[05:04 - 05:06] Hoje nós vamos criar um MCP do zero
[05:06 - 05:08] Um MCP
[05:08 - 05:10] Que ontem nós falamos na teoria
[05:10 - 05:11] Hoje vai ser na prática
[05:11 - 05:13] Então se você não lembra
[05:13 - 05:14] O que é um MCP
[05:14 - 05:17] O MCP nada mais é do que um protocolo
[05:17 - 05:18] Que a Antropic criou
[05:18 - 05:19] Ela desenvolveu
[05:19 - 05:22] Que possibilita que a gente conecte
[05:22 - 05:24] gualquer API
[05:24 - 05:25] Qualquer função
[05:25 - 05:27] Que você crie
[05:27 - 05:30] Ao Cloud Code de qualquer pessoa
[05:30 - 05:30] Que se conecte a ele
[05:30 - 05:32] Obviamente que tem uma autentificação
[05:32 - 05:33] Etc
[05:33 - 05:35] Depende de como você configurar
[05:35 - 05:37] Hoje nós vamos
[05:37 - 05:38] Criar um MCP
[05:38 - 05:40] Que ele faz
[05:40 - 05:42] Principalmente três coisas
[05:42 - 05:43] A primeira dela
[05:43 - 05:43] Tá
[05:43 - 05:44] Então hoje
[05:44 - 05:45] A gente não vai criar um MCP
[05:45 - 05:46] Que vai fazer
[05:46 - 05:48] Algo muito absurdo
[05:48 - 05:49] Nem nada
[05:49 - 05:49] É só pra gente
[05:49 - 05:51] Só pra demonstrar
[05:51 - 05:51] Na prática
[05:51 - 05:52] Como que funciona
[05:52 - 05:55] Depois você consegue
[05:55 - 05:56] Depois que você
[05:56 - 05:57] Aprender
[05:57 - 05:58] Como funciona
[05:58 - 05:59] E como criar
[05:59 - 06:00] E tudo que eu vou mostrar
[06:00 - 06:01] Aí basta você
[06:01 - 06:03] Usar o próprio Cloud Code
[06:03 - 06:04] Para otimizar
[06:04 - 06:05] E colocar a função
[06:05 - 06:06] Que você quer
[06:06 - 06:07] Então
[06:07 - 06:09] Lá no
[06:09 - 06:12] Boa
[06:12 - 06:12] Então vambora
[06:12 - 06:13] Então
[06:13 - 06:15] Se você tiver alguma dúvida
[06:15 - 06:17] Basta deixar
[06:17 - 06:19] Aí nos comentários
[06:19 - 06:20] Do YouTube
[06:20 - 06:21] Que eu vou responder
[06:21 - 06:23] Quando eu olhar
[06:23 - 06:24] E ver ali
[06:24 - 06:24] E for
[06:24 - 06:26] E couber ali
[06:26 - 06:26] De responder
[06:26 - 06:27] Eu já
[06:27 - 06:28] Respondo na hora
[06:28 - 06:30] Essa live
[06:30 - 06:31] Ela vai ficar gravada
[06:31 - 06:32] Só que
[06:32 - 06:33] Apenas
[06:33 - 06:35] Para quem adquirir
[06:35 - 06:36] O ingresso
[06:36 - 06:37] Da imersão
[06:37 - 06:38] Do dia 20 do 6
[06:38 - 06:40] Onde eu vou montar
[06:40 - 06:41] Eu vou mostrar
[06:41 - 06:41] O passo a passo
[06:41 - 06:43] De como criar
[06:43 - 06:44] Sua própria agência
[06:44 - 06:47] De inteligências artificiais
[06:47 - 06:47] De tráfico pago
[06:47 - 06:49] E eles fazem
[06:49 - 06:50] Tudo que você possa imaginar
[06:50 - 06:52] Cria campanha
[06:52 - 06:53] Edita
[06:53 - 06:54] Cria landing page
[06:54 - 06:55] Faça traqueamento
[06:55 - 06:56] Configura DNS
[06:56 - 06:57] Configura
[06:57 - 06:58] Subdominal
[06:58 - 06:59] Tudo
[06:59 - 07:00] Eles fazem tudo
[07:00 - 07:02] Faz análise
[07:02 - 07:02] Edita
[07:02 - 07:04] Então
[07:04 - 07:06] Quem
[07:06 - 07:07] Se você é gestor de tráfego
[07:07 - 07:08] Cara
[07:08 - 07:09] Você obrigatoriamente
[07:09 - 07:10] Tem que estar nessa imersão
[07:10 - 07:11] Porque
[07:11 - 07:12] Eu não
[07:12 - 07:13] Todo mundo está falando
[07:13 - 07:14] Ah a gestão de tráfego
[07:14 - 07:14] Mudou
[07:14 - 07:15] Não sei o que
[07:15 - 07:16] Cara
[07:16 - 07:17] Eu digo
[07:17 - 07:17] Que a gestão
[07:17 - 07:19] A gestão de tráfego
[07:19 - 07:20] Morreu
[07:20 - 07:21] Do jeito que ela estava
[07:21 - 07:21] Antes
[07:21 - 07:22] Morreu
[07:22 - 07:23] Não existe mais
[07:23 - 07:23] Beleza
[07:23 - 07:24] O cara que vai acessar lá
[07:24 - 07:25] O gerenciador
[07:25 - 07:26] Que vai
[07:26 - 07:27] Né
[07:27 - 07:28] Que vai
[07:28 - 07:29] Vai criar campanha
[07:29 - 07:30] Na unha
[07:30 - 07:30] Tudo
[07:30 - 07:32] Isso não existe mais
[07:32 - 07:32] Hoje
[07:32 - 07:33] Se você não usar
[07:33 - 07:34] IA
[07:34 - 07:35] Você vai
[07:35 - 07:36] Alguma dessas opções
[07:36 - 07:38] Ou você vai perder muito tempo
[07:38 - 07:39] E vai virar um maluco
[07:39 - 07:40] Quando você começar a ter
[07:40 - 07:41] Muitos clientes
[07:41 - 07:42] Eu sei
[07:42 - 07:42] Eu sei
[07:42 - 07:43] Porque eu já fui
[07:43 - 07:43] Gestor de tráfego
[07:43 - 07:44] E
[07:44 - 07:46] E você
[07:46 - 07:47] Vai ser superado
[07:47 - 07:48] Por alguém
[07:48 - 07:49] Que vai
[07:49 - 07:50] Utilizar
[07:50 - 07:50] IA
[07:50 - 07:51] Da forma
[07:51 - 07:52] Com que eu vou mostrar
[07:52 - 07:53] Na imersão
[07:53 - 07:53] E eu não estou falando
[07:53 - 07:54] De usar IA
[07:54 - 07:55] No chat
[07:55 - 07:55] Doi
[07:55 - 07:56] Eu vou mandar
[07:56 - 07:56] Oi
[07:56 - 07:57] Lá
[07:57 - 07:57] Pedir para o Cloud
[07:57 - 07:58] Fazer alguma coisa
[07:58 - 07:59] Estou falando de
[07:59 - 08:00] Comandos
[08:00 - 08:01] Em que você
[08:01 - 08:01] Se você
[08:01 - 08:02] Nem
[08:02 - 08:02] Se você quiser
[08:02 - 08:03] Você nem precisa
[08:03 - 08:04] Dar comando
[08:04 - 08:04] Ele vai fazer
[08:04 - 08:05] Tudo sozinho
[08:05 - 08:06] Você basta
[08:06 - 08:07] Configurar lá
[08:07 - 08:08] Um processo
[08:08 - 08:09] Que a gente chama
[08:09 - 08:09] De Chrome
[08:09 - 08:11] Então
[08:11 - 08:12] Beleza
[08:12 - 08:13] Essa
[08:13 - 08:14] Essa interface
[08:14 - 08:14] Que vocês estão
[08:14 - 08:15] Vendo aí
[08:15 - 08:17] É a interface
[08:17 - 08:18] 2.0
[08:18 - 08:19] Do Ultron
[08:19 - 08:20] Deixa eu só
[08:20 - 08:21] Aqui vai
[08:21 - 08:22] Desconfigurar um pouco
[08:22 - 08:24] Mas só para vocês
[08:24 - 08:25] Verem melhor
[08:25 - 08:25] Aqui
[08:25 - 08:26] A interface
[08:26 - 08:28] Está ficando
[08:28 - 08:29] Bonita
[08:29 - 08:30] Tá
[08:30 - 08:31] Aqui está o Ultron
[08:31 - 08:31] Aqui no cantinho
[08:31 - 08:33] Ele
[08:33 - 08:35] Não está ativado
[08:35 - 08:35] Ainda
[08:35 - 08:36] Quando eu ativar
[08:36 - 08:36] Ele
[08:36 - 08:37] Ele começa
[08:37 - 08:38] A me ouvir
[08:38 - 08:38] Por enquanto
[08:38 - 08:39] Ele não está me ouvindo
[08:39 - 08:41] E o Ultron
[08:41 - 08:42] Ele comanda
[08:42 - 08:43] Ele consegue
[08:43 - 08:44] Executar
[08:44 - 08:45] A criação de campanhas
[08:45 - 08:46] Ele consegue
[08:46 - 08:47] Ativar os agentes
[08:47 - 08:48] Para fazer análise
[08:48 - 08:49] Ele consegue criar
[08:49 - 08:50] Landing pages
[08:50 - 08:51] E tudo mais
[08:51 - 08:52] Esse projeto
[08:52 - 08:53] Que vocês estão vendo
[08:53 - 08:53] Aí na tela
[08:53 - 08:54] É exatamente o projeto
[08:54 - 08:55] Que eu vou ensinar
[08:55 - 08:55] A criar
[08:55 - 08:56] Lá
[08:56 - 08:57] No dia
[08:57 - 08:57] 20
[08:57 - 08:58] Então
[08:58 - 08:59] É muito top
[08:59 - 09:00] Eu estou
[09:00 - 09:01] Ontem
[09:01 - 09:02] Eu dei uma
[09:02 - 09:03] Calibrada
[09:03 - 09:04] No
[09:04 - 09:06] Na configuração
[09:06 - 09:06] Para deixar
[09:06 - 09:07] Um espaçamento
[09:07 - 09:08] Maior
[09:08 - 09:09] Entre a minha
[09:09 - 09:09] Fala
[09:09 - 09:10] E o processo
[09:10 - 09:10] Dele
[09:10 - 09:10] Porque eu estou
[09:10 - 09:11] Testando
[09:11 - 09:11] Uma nova
[09:11 - 09:12] API
[09:12 - 09:12] Então
[09:12 - 09:13] Hoje ele está
[09:13 - 09:14] Um pouquinho
[09:14 - 09:14] Mais devagar
[09:14 - 09:15] Mas
[09:15 - 09:16] Ele mesmo assim
[09:16 - 09:17] Ele está
[09:17 - 09:18] Funcional
[09:18 - 09:19] E está
[09:19 - 09:20] Utilizando
[09:20 - 09:20] Tudo
[09:20 - 09:21] E
[09:21 - 09:21] E até
[09:21 - 09:22] Dia 20
[09:22 - 09:22] Ele vai
[09:22 - 09:22] Estar
[09:22 - 09:23] 100%
[09:23 - 09:24] Calibrado
[09:24 - 09:24] Vou colocar
[09:24 - 09:24] Aqui
[09:24 - 09:26] Deixa eu ver
[09:26 - 09:26] Só
[09:26 - 09:27] Mãos livres
[09:27 - 09:28] Fala
[09:28 - 09:28] Ultron
[09:28 - 09:29] Tudo bem?
[09:36 - 09:36] Fala
[09:36 - 09:37] Ultron
[09:37 - 09:37] Como é que você está?
[09:38 - 09:38] Tudo bem?
[09:38 - 09:48] E aí
[09:48 - 09:49] Tudo certo?
[09:49 - 09:50] Estou aqui
[09:50 - 09:52] E pronto para qualquer coisa que você precisar
[09:52 - 09:53] Seja rodar uma análise
[09:53 - 09:55] Criar ou ativar campanha
[09:55 - 09:56] Mexer em landing page
[09:56 - 09:58] Ou só conferir como está o desempenho dos clientes
[09:58 - 10:00] O que você quer fazer?
[10:01 - 10:01] Você
[10:01 - 10:03] Me confirma uma coisa
[10:03 - 10:06] Você já tem a funcionalidade de análise de campanha?
[10:06 - 10:07] Que eu estava editando
[10:07 - 10:08] Eu não sei se foi
[10:08 - 10:14] Vou conferir para você
[10:14 - 10:16] Qual é o cliente que você estava mexendo?
[10:17 - 10:19] E se souber o nome da campanha
[10:19 - 10:20] Melhor ainda
[10:20 - 10:21] Tá
[10:21 - 10:24] Na verdade eu quero que você puxa todas as campanhas ativas
[10:24 - 10:26] E o cliente é o Bruno Bracaioli
[10:26 - 10:27] Que é o único que a gente está testando por enquanto
[10:38 - 10:44] Perfeito
[10:44 - 10:44] Achei
[10:44 - 10:47] O Bruno tem 18 campanhas no total
[10:47 - 10:49] E só uma está active no momento
[10:49 - 10:50] A campanha
[10:50 - 10:51] E o Bruno Bracaioli
[10:51 - 10:51] E o Bruno Bracaioli
[10:51 - 10:51] E o Bruno Bracaioli
[10:51 - 10:51] O Bruno Bracaioli
[10:51 - 10:51] O Bruno Bracaioli
[10:51 - 10:52] O Bruno Bracaioli
[10:52 - 10:53] E o Bruno Bracaioli
[10:53 - 10:54] E o Bruno Bracaioli
[10:54 - 10:56] E o Bruno Bracaioli
[10:56 - 11:16] Outro me lembra de colocar a funcionalidade de você conseguir falar em inglês
[11:16 - 11:18] Porque você está falando o inglês terrível
[11:18 - 11:26] Anotado
[11:26 - 11:28] Vou melhorar o inglês
[11:28 - 11:29] Quando precisar falar com você
[11:29 - 11:31] Sobre campanhas e dados em inglês
[11:31 - 11:33] Por enquanto fico com o português mesmo
[11:33 - 11:34] Mas fica a nota
[11:34 - 11:37] Para depois a gente colocar isso em funcionamento direitinho
[11:37 - 11:37] E aí
[11:37 - 11:40] Quer que eu faça alguma coisa com essa campanha do Bruno
[11:40 - 11:42] Que está active
[11:42 - 11:44] Ou quer rodar uma análise agora
[11:44 - 11:45] Para ver como ela está performando
[11:45 - 11:46] Não, não
[11:46 - 11:49] Era só para mostrar você para a galera
[11:49 - 11:51] Mas é isso
[11:51 - 11:52] Hoje eu vou criar a MCP
[11:52 - 11:53] Mostrar para eles na prática
[11:53 - 12:01] Entendi
[12:01 - 12:01] Perfeito
[12:01 - 12:03] Você vai criar a MCP hoje
[12:03 - 12:05] E mostrar na prática para a galera como funciona
[12:05 - 12:06] Quando você estiver pronto para criar
[12:06 - 12:07] É só chamar
[12:07 - 12:10] A gente enfileira o pedido
[12:10 - 12:11] Ela nasce post
[12:11 - 12:13] E aí você mostra o fluxo inteiro
[12:13 - 12:13] Criação
[12:13 - 12:14] Análise
[12:14 - 12:15] E ativação
[12:15 - 12:16] Fico por aqui
[12:16 - 12:18] Era só para conhecer mesmo
[12:18 - 12:19] Qualquer coisa que precisar
[12:19 - 12:20] É só chamar
[12:20 - 12:22] Fechou, Tron
[12:22 - 12:23] Obrigado
[12:23 - 12:24] Manda um salve aí para todo mundo
[12:24 - 12:27] Salve
[12:27 - 12:28] Fico na espera por aqui
[12:28 - 12:29] Bora nessa com a MCP hoje
[12:29 - 12:32] Então vambora
[12:32 - 12:33] Pausei ele aqui
[12:33 - 12:34] Agora ele não vai mais me ouvir
[12:34 - 12:36] Então agora
[12:36 - 12:38] O que nós vamos
[12:38 - 12:40] Fazer de fato
[12:40 - 12:41] Primeiro eu vou mostrar o projeto
[12:41 - 12:42] Para vocês
[12:42 - 12:43] Está aqui
[12:43 - 12:44] Deixa eu colocar
[12:44 - 12:46] A galera do Instagram
[12:46 - 12:46] De lado aqui
[12:46 - 12:49] Então
[12:49 - 12:51] Mostrar
[12:51 - 12:52] Aqui é esse projeto
[12:52 - 12:53] Que a gente vai criar
[12:53 - 12:54] Ele faz
[12:54 - 12:55] Três coisas
[12:55 - 12:56] Ele faz na verdade
[12:56 - 12:56] Cinco
[12:56 - 12:58] Só que são três
[12:58 - 12:58] Que a gente
[12:58 - 12:59] E que as duas
[12:59 - 13:00] Primeiras lá
[13:00 - 13:01] São só para
[13:01 - 13:02] Testar
[13:02 - 13:02] Estava funcionando
[13:02 - 13:03] Uma
[13:03 - 13:04] A primeira coisa
[13:04 - 13:06] É gerar esses caracteres aqui
[13:06 - 13:07] Você
[13:07 - 13:08] O cloud
[13:08 - 13:09] Ele vai printar isso
[13:09 - 13:11] A outra
[13:11 - 13:12] Vai ser gerar QR code
[13:12 - 13:14] Então ele vai gerar QR code
[13:14 - 13:14] A partir de um link
[13:14 - 13:16] E a outra
[13:16 - 13:18] É buscar a cotação
[13:18 - 13:19] Do dólar
[13:19 - 13:20] E do Bitcoin
[13:20 - 13:20] Hoje
[13:20 - 13:22] Então a gente vai
[13:22 - 13:23] Nós vamos utilizar o MCP
[13:23 - 13:24] Vamos criar
[13:24 - 13:26] E vamos colocar esse MCP
[13:26 - 13:27] Online
[13:27 - 13:28] Utilizando a Versal
[13:28 - 13:29] Que é um servidor
[13:29 - 13:31] Que tem plano gratuito
[13:31 - 13:32] Muito amplo
[13:32 - 13:34] Que você pode utilizar
[13:34 - 13:36] Então vamos utilizar
[13:36 - 13:37] Também uma ferramenta
[13:37 - 13:38] Oficial da Antropic
[13:38 - 13:40] Para a gente testar o MCP
[13:40 - 13:43] E vou utilizar um fluxo
[13:43 - 13:44] Que eu criei aqui
[13:44 - 13:45] Só que
[13:45 - 13:46] O que eu imaginei
[13:46 - 13:48] Eu não sei se você é programador
[13:48 - 13:49] Se você não é
[13:49 - 13:50] Então eu vou
[13:50 - 13:51] Mostrar de uma forma
[13:51 - 13:52] Muito simples
[13:52 - 13:53] Tá
[13:53 - 13:53] Então
[13:53 - 13:54] Cara
[13:54 - 13:55] A gente vai
[13:55 - 13:56] Vocês vão entender
[13:56 - 13:57] O poder do cloud code
[13:57 - 13:58] Você não precisa ser programador
[13:58 - 13:59] Tá
[13:59 - 14:00] Isso que você tem que entender
[14:00 - 14:01] Então
[14:01 - 14:02] O que nós vamos fazer aqui
[14:02 - 14:03] É o seguinte
[14:03 - 14:04] Eu vou
[14:04 - 14:05] Iniciar um projeto
[14:05 - 14:06] Aqui do zero
[14:06 - 14:07] Eu vou deixar esse aqui
[14:07 - 14:07] Standby
[14:07 - 14:09] Já já a gente
[14:09 - 14:09] Aliás
[14:09 - 14:11] Vou mostrar ele funcionando
[14:11 - 14:12] Então aqui tá o cloud
[14:12 - 14:14] Eu vou fazer um exit
[14:14 - 14:15] Para a gente sair dessa sessão
[14:15 - 14:16] E aqui
[14:16 - 14:17] Eu vou iniciar
[14:17 - 14:18] Na verdade
[14:18 - 14:18] Eu vou dar um clear
[14:18 - 14:19] Para limpar
[14:19 - 14:20] E vou iniciar aqui
[14:20 - 14:22] Com o cloud
[14:22 - 14:24] Ele vai abrir aqui
[14:24 - 14:24] Bonitão
[14:24 - 14:25] Vamos ver se o MCP
[14:25 - 14:26] Tá lá
[14:26 - 14:27] Barra MCP
[14:27 - 14:28] Aqui
[14:28 - 14:29] Demo
[14:29 - 14:30] De demonstração
[14:30 - 14:31] Prod
[14:31 - 14:32] Que é o MCP
[14:32 - 14:33] De produção
[14:33 - 14:34] Agora eu vou falar
[14:34 - 14:36] Eu vou fazer o seguinte
[14:36 - 14:37] Eu vou colocar
[14:37 - 14:38] O http
[14:38 - 14:40] S
[14:40 - 14:41] Dois pontos
[14:41 - 14:43] Barra barra
[14:43 - 14:45] Instagram
[14:45 - 14:46] Deixa eu pegar aqui
[14:46 - 14:46] O meu Instagram
[14:46 - 14:47] Melhor
[14:47 - 14:47] Se não
[14:47 - 14:48] Será que eu pego
[14:48 - 14:49] O negócio errado aqui
[14:49 - 14:58] Que profile
[14:58 - 14:58] Vou pegar aqui
[14:58 - 15:01] Então eu vou falar
[15:01 - 15:03] Eu vou falar para ele assim
[15:03 - 15:04] Cloud
[15:04 - 15:05] Gera
[15:05 - 15:06] Um
[15:06 - 15:08] QR
[15:08 - 15:09] Code
[15:09 - 15:11] Do link
[15:11 - 15:11] A seguir
[15:11 - 15:15] Ele vai
[15:15 - 15:16] Vamos ver o processo
[15:16 - 15:18] De raciocínio dele aqui
[15:18 - 15:18] Deixa eu ver
[15:18 - 15:19] Se vocês estão
[15:19 - 15:23] Agora como que estou ok
[15:23 - 15:23] Vocês não estão vendo
[15:23 - 15:24] Meu rosto
[15:24 - 15:28] Voltei
[15:28 - 15:29] Agora estou aparecendo
[15:29 - 15:29] Aqui
[15:29 - 15:32] Mas enfim
[15:32 - 15:33] Vamos lá
[15:33 - 15:35] Vocês estão me ouvindo
[15:35 - 15:36] Quem está aí
[15:36 - 15:37] Nos comentários
[15:37 - 15:39] Então vamos embora
[15:39 - 15:41] Eu vou mostrar
[15:41 - 15:42] Para vocês
[15:42 - 15:42] Olha lá
[15:42 - 15:43] Gerou o QR Code
[15:43 - 15:44] Beleza
[15:44 - 15:45] Eu não vou pegar
[15:45 - 15:46] Meu celular para mostrar
[15:46 - 15:47] Porque está filmando
[15:47 - 15:48] Aqui o negócio do Instagram
[15:48 - 15:49] Mas
[15:49 - 15:51] Se você tirar um print
[15:51 - 15:52] Se você apontar
[15:52 - 15:53] Sua câmera
[15:53 - 15:53] Ele gerou
[15:53 - 15:54] Um QR Code
[15:54 - 15:57] Para o meu Instagram
[15:57 - 15:58] Então
[15:58 - 15:59] E você pode pedir
[15:59 - 16:00] Para ele gerar um PNG
[16:00 - 16:01] Disso
[16:01 - 16:02] E aí você pode utilizar
[16:02 - 16:03] Da forma que você quiser
[16:03 - 16:04] Então eu vou fechar aqui
[16:04 - 16:06] Eu não vou utilizar
[16:06 - 16:07] Eu não vou utilizar esse projeto
[16:07 - 16:08] Porque ele já está criado
[16:08 - 16:09] E eu vou
[16:09 - 16:10] Só que eu vou fazer o seguinte
[16:10 - 16:11] Eu vou
[16:11 - 16:12] Isso aqui
[16:12 - 16:14] Quando a gente vai desenvolver
[16:14 - 16:15] Existe um negócio chamado
[16:15 - 16:16] Spec
[16:16 - 16:17] Driven
[16:17 - 16:17] Development
[16:17 - 16:20] Que é um princípio
[16:20 - 16:21] Uma metodologia
[16:21 - 16:22] Uma técnica
[16:22 - 16:23] Que você primeiro
[16:23 - 16:24] Gera a documentação
[16:24 - 16:25] Do que você quer criar
[16:25 - 16:26] E aí
[16:26 - 16:27] Em seguida
[16:27 - 16:28] Você cria
[16:28 - 16:29] Então
[16:29 - 16:30] O que a gente vai fazer
[16:30 - 16:30] É
[16:30 - 16:31] Eu vou aproveitar
[16:31 - 16:32] Essa documentação
[16:32 - 16:32] Que eu já criei
[16:32 - 16:33] E vou
[16:33 - 16:34] Inclusive
[16:34 - 16:35] Eu vou deixar
[16:35 - 16:36] Para quem adquirir
[16:36 - 16:37] O ingresso
[16:37 - 16:37] Da imersão
[16:37 - 16:38] Essa documentação
[16:38 - 16:39] Vai estar lá
[16:39 - 16:40] Na plataforma
[16:40 - 16:41] Da área de membros
[16:41 - 16:42] Para você poder
[16:42 - 16:44] De criar
[16:44 - 16:45] Muito rápido
[16:45 - 16:46] O seu MCP
[16:46 - 16:47] Então aqui
[16:47 - 16:48] Eu vou selecionar
[16:48 - 16:49] Um folder
[16:49 - 16:50] Qualquer
[16:50 - 16:51] Pegar aqui
[16:51 - 16:52] Vou criar
[16:52 - 16:54] New
[16:54 - 16:56] Underline
[16:56 - 16:57] MCP
[16:57 - 16:59] Só isso
[16:59 - 17:00] Então
[17:00 - 17:02] Colocar
[17:02 - 17:02] Vai
[17:02 - 17:03] Class
[17:03 - 17:06] Select
[17:06 - 17:07] Folder
[17:07 - 17:09] E
[17:09 - 17:10] Agora
[17:10 - 17:13] Feito isso
[17:13 - 17:14] Eu vou apenas
[17:14 - 17:15] Fazer o download
[17:15 - 17:16] Do guia
[17:16 - 17:17] MCP
[17:17 - 17:17] Dev
[17:17 - 17:19] E o download
[17:19 - 17:19] Do guia
[17:19 - 17:20] MCP
[17:20 - 17:21] Prod
[17:21 - 17:22] Agora
[17:22 - 17:23] Eu vou
[17:23 - 17:24] Abrir aqui
[17:24 - 17:26] Os meus downloads
[17:26 - 17:28] Vou
[17:28 - 17:28] Apenas
[17:28 - 17:29] Simplesmente
[17:29 - 17:31] Arrastar
[17:31 - 17:33] Os arquivos
[17:33 - 17:34] Para cá
[17:34 - 17:41] Ele abriu
[17:41 - 17:41] Aqui
[17:41 - 17:41] Não era
[17:41 - 17:42] Para ter aberto
[17:42 - 17:44] Beleza
[17:44 - 17:44] Agora foi
[17:44 - 17:45] Então
[17:45 - 17:46] Agora
[17:46 - 17:46] Temos
[17:46 - 17:47] Aqui
[17:47 - 17:48] O nosso
[17:48 - 17:48] Vou minimizar
[17:48 - 17:49] Esse
[17:49 - 17:50] E vou
[17:50 - 17:51] Colocar
[17:51 - 17:52] Esse aqui
[17:52 - 17:53] Para cima
[17:53 - 17:56] Ok
[17:56 - 17:57] Estou utilizando
[17:57 - 17:57] O VS Code
[17:57 - 17:58] Bruno
[17:58 - 17:58] Você não vai mostrar
[17:58 - 17:59] Como instalar
[17:59 - 18:01] O VS Code
[18:01 - 18:02] Ou instalar
[18:02 - 18:03] O Cloud
[18:03 - 18:04] Hoje não
[18:04 - 18:04] Porque o foco
[18:04 - 18:05] Da aula
[18:05 - 18:05] É criar
[18:05 - 18:06] MCP
[18:06 - 18:06] Mas lá
[18:06 - 18:07] No dia
[18:07 - 18:07] Da imersão
[18:07 - 18:08] Eu vou
[18:08 - 18:09] Desde a instalação
[18:09 - 18:10] De todas as
[18:10 - 18:10] Ferramentas
[18:10 - 18:12] Qualquer coisa
[18:12 - 18:12] Que a gente
[18:12 - 18:12] For utilizar
[18:12 - 18:14] Desde o básico
[18:14 - 18:14] Então se você
[18:14 - 18:15] Não é programador
[18:15 - 18:16] Pode ficar tranquilo
[18:16 - 18:17] Que você vai conseguir
[18:17 - 18:19] Fazer tudo
[18:19 - 18:19] Que eu vou mostrar
[18:19 - 18:21] Então beleza
[18:21 - 18:21] Temos aqui
[18:21 - 18:22] Certo
[18:22 - 18:23] Agora
[18:23 - 18:23] Eu vou
[18:23 - 18:25] Abrir aqui
[18:25 - 18:25] O terminal
[18:25 - 18:27] Vou digitar
[18:27 - 18:27] Cloud
[18:27 - 18:28] Para ligar ele
[18:28 - 18:29] E agora
[18:29 - 18:30] Ele
[18:30 - 18:32] Ele aparece
[18:32 - 18:32] Para você
[18:32 - 18:34] Dizer se o
[18:34 - 18:35] Folder é confiável
[18:35 - 18:36] Eu vou dizer que sim
[18:36 - 18:37] E pronto
[18:37 - 18:37] Aí apareceu
[18:37 - 18:39] E já está configurado
[18:39 - 18:40] No Fable 5
[18:40 - 18:41] Que é o
[18:41 - 18:42] Mythos
[18:42 - 18:43] Que a gente vai ter
[18:43 - 18:44] Por enquanto
[18:44 - 18:44] Pelo menos
[18:44 - 18:45] Novo modelo
[18:45 - 18:46] Que é muito bom
[18:46 - 18:47] Diga-se de passagem
[18:47 - 18:48] Eu usei ele
[18:48 - 18:48] O dia inteiro
[18:48 - 18:48] Hoje
[18:48 - 18:49] Então
[18:49 - 18:50] Ok
[18:50 - 18:51] Inclusive
[18:51 - 18:51] Estou usando ainda
[18:51 - 18:52] Só que
[18:52 - 18:53] Vocês não estão vendo
[18:53 - 18:54] Mas está rodando
[18:54 - 18:55] O projeto aqui
[18:55 - 18:56] Enquanto eu estou
[18:56 - 18:57] Falando com vocês
[18:57 - 18:58] Então
[18:58 - 18:58] Agora
[18:58 - 18:59] O que eu vou fazer
[18:59 - 19:01] Eu vou simplesmente
[19:01 - 19:02] Usar o comando
[19:02 - 19:05] Init
[19:05 - 19:06] Para ele gerar
[19:06 - 19:07] Um Cloud
[19:07 - 19:07] MD
[19:07 - 19:09] Ele vai gerar
[19:09 - 19:12] Aqui no
[19:12 - 19:13] Nosso projeto
[19:13 - 19:13] É
[19:13 - 19:14] Está vazio
[19:14 - 19:14] Então
[19:14 - 19:16] O que ele vai gerar
[19:16 - 19:16] Aqui
[19:16 - 19:16] Basicamente
[19:16 - 19:18] Ele vai ler
[19:18 - 19:19] Ele vai entender
[19:19 - 19:19] Que isso aqui
[19:19 - 19:20] São documentos
[19:20 - 19:20] De spec
[19:20 - 19:21] E
[19:21 - 19:22] De spec
[19:22 - 19:22] Drive
[19:22 - 19:22] Development
[19:22 - 19:23] E aí
[19:23 - 19:24] Com isso
[19:24 - 19:25] Ele vai
[19:25 - 19:26] Entender
[19:26 - 19:27] O que é
[19:27 - 19:27] O projeto
[19:27 - 19:28] De forma geral
[19:28 - 19:29] Então
[19:29 - 19:30] Vamos só
[19:30 - 19:31] Aguardar ele
[19:31 - 19:31] Finalizar aqui
[19:31 - 19:32] A criação
[19:32 - 19:35] Enquanto isso
[19:35 - 19:36] Deixa eu ver
[19:36 - 19:39] Deixa eu abrir
[19:39 - 19:39] Aqui
[19:39 - 19:40] Enquanto
[19:40 - 19:42] Enquanto
[19:42 - 19:43] Ele está
[19:43 - 19:43] Pensando ali
[19:43 - 19:44] Ele vai criar rápido
[19:44 - 19:46] Uma coisa
[19:46 - 19:46] Que eu podia
[19:46 - 19:47] Fazer também
[19:47 - 19:49] Se você
[19:49 - 19:50] Já desenvolve
[19:50 - 19:50] Com Cloud
[19:50 - 19:50] Code
[19:50 - 19:52] Eu posso
[19:52 - 19:52] Olha
[19:52 - 19:53] Já gerou
[19:53 - 19:53] O Cloud
[19:53 - 19:53] MD ali
[19:53 - 19:54] Então
[19:54 - 19:55] Vou aguardar
[19:55 - 19:55] Ele finalizar
[19:55 - 19:58] Uma coisa
[19:58 - 19:58] Que
[19:58 - 19:59] A gente
[19:59 - 20:00] Uma coisa
[20:00 - 20:01] Que
[20:01 - 20:02] A gente
[20:02 - 20:02] Pode fazer
[20:02 - 20:03] É
[20:03 - 20:03] Por exemplo
[20:03 - 20:03] Eu
[20:03 - 20:04] Coloquei
[20:04 - 20:04] Esse
[20:04 - 20:06] Repositório
[20:06 - 20:06] Do GitHub
[20:06 - 20:07] Que é
[20:07 - 20:08] Basicamente
[20:08 - 20:08] Onde você
[20:08 - 20:09] Salva
[20:09 - 20:10] Seus projetos
[20:10 - 20:10] Seja ele
[20:10 - 20:10] Público
[20:10 - 20:11] Ou privado
[20:11 - 20:11] Esse aqui
[20:11 - 20:12] É público
[20:12 - 20:13] E você
[20:13 - 20:13] Consegue
[20:13 - 20:16] Ter configurações
[20:16 - 20:16] Boas
[20:16 - 20:17] Para você
[20:17 - 20:18] Boas práticas
[20:18 - 20:19] Para você
[20:19 - 20:20] Iniciar
[20:20 - 20:21] O seu desenvolvimento
[20:21 - 20:22] Então
[20:22 - 20:22] Aqui
[20:22 - 20:23] Tem o arquivo
[20:23 - 20:23] Web
[20:23 - 20:24] Deixa eu ver
[20:24 - 20:24] O que mais
[20:24 - 20:25] Que eu coloquei
[20:25 - 20:25] Nesse projeto
[20:25 - 20:26] Aqui
[20:26 - 20:26] Tem as
[20:26 - 20:26] Skills
[20:26 - 20:28] Skill de
[20:28 - 20:28] Commit
[20:28 - 20:29] Front-end
[20:29 - 20:29] Code
[20:29 - 20:30] Review
[20:30 - 20:32] Hooks
[20:32 - 20:32] Poderia
[20:32 - 20:33] Copiar
[20:33 - 20:33] Esse aqui
[20:33 - 20:34] Mas não vou
[20:34 - 20:34] Utilizar
[20:34 - 20:35] Hoje
[20:35 - 20:35] Porque
[20:35 - 20:36] Não há
[20:36 - 20:36] Necessidade
[20:36 - 20:37] Então
[20:37 - 20:37] O que eu vou
[20:37 - 20:38] Falar
[20:38 - 20:38] Olha
[20:38 - 20:38] Ele já
[20:38 - 20:39] Criou
[20:39 - 20:39] Beleza
[20:39 - 20:40] Criou
[20:40 - 20:40] Aqui
[20:40 - 20:41] Eu vou
[20:41 - 20:41] Dar um
[20:41 - 20:41] Exit
[20:41 - 20:42] Porque
[20:42 - 20:43] Quando você
[20:43 - 20:44] Cria o Cloud
[20:44 - 20:45] MD
[20:45 - 20:46] Naquela
[20:46 - 20:46] Sessão
[20:46 - 20:48] O Cloud
[20:48 - 20:48] MD
[20:48 - 20:49] Não
[20:49 - 20:50] Daquele que
[20:50 - 20:50] Criou
[20:50 - 20:51] Ele não
[20:51 - 20:51] Sobe
[20:51 - 20:52] Para ele
[20:52 - 20:52] Então
[20:52 - 20:53] Você tem
[20:53 - 20:53] Que reiniciar
[20:53 - 20:54] Você tem
[20:54 - 20:54] Que sair
[20:54 - 20:54] E entrar
[20:54 - 20:55] De novo
[20:55 - 20:55] Para que
[20:55 - 20:56] Esse Cloud
[20:56 - 20:56] MD
[20:56 - 20:57] Que você
[20:57 - 20:57] Criou
[20:57 - 20:58] De fato
[20:58 - 20:59] Possa
[20:59 - 21:01] Entrar
[21:01 - 21:01] Em vigor
[21:01 - 21:02] Então
[21:02 - 21:02] Ok
[21:02 - 21:03] Se eu
[21:03 - 21:04] Quisesse
[21:04 - 21:05] Utilizar
[21:05 - 21:06] Esse
[21:06 - 21:08] Starter Pack
[21:08 - 21:08] Que eu
[21:08 - 21:09] Criei
[21:09 - 21:09] Eu teria
[21:09 - 21:09] Que clonar
[21:09 - 21:10] O repositório
[21:10 - 21:11] Tá
[21:11 - 21:12] E ele
[21:12 - 21:12] Vem
[21:12 - 21:12] Tudo isso
[21:12 - 21:12] Aqui
[21:12 - 21:14] Uma série
[21:14 - 21:14] De coisas
[21:14 - 21:15] Eu vou
[21:15 - 21:16] Clonar
[21:16 - 21:16] Só para
[21:16 - 21:16] Aproveitar
[21:16 - 21:17] Fica um
[21:17 - 21:17] Conteúdo
[21:17 - 21:17] A mais
[21:17 - 21:18] Então
[21:18 - 21:19] Vou pegar
[21:19 - 21:19] Aqui
[21:19 - 21:22] Deixa eu
[21:22 - 21:22] Ver
[21:22 - 21:23] Aqui
[21:23 - 21:23] Vou
[21:23 - 21:24] Aumentar
[21:24 - 21:25] Essa tela
[21:25 - 21:26] Aqui
[21:26 - 21:27] Eu vou
[21:27 - 21:28] Dividir
[21:28 - 21:30] WSL
[21:30 - 21:32] Já estou
[21:32 - 21:32] Dentro
[21:32 - 21:33] Do diretório
[21:33 - 21:33] Do new
[21:33 - 21:34] MCP
[21:34 - 21:35] E agora
[21:35 - 21:36] Eu vou
[21:36 - 21:37] Utilizar
[21:37 - 21:38] Só colar
[21:38 - 21:39] Acabei de colar
[21:39 - 21:39] Aqui
[21:39 - 21:40] Está clonando
[21:40 - 21:41] E
[21:41 - 21:42] Beleza
[21:42 - 21:43] Ele clonou
[21:43 - 21:43] Aqui
[21:43 - 21:44] Apareceu
[21:44 - 21:45] Ok
[21:45 - 21:46] Acabou de clonar
[21:46 - 21:47] Eu posso
[21:47 - 21:48] Simplesmente
[21:48 - 21:48] Copiar
[21:48 - 21:49] Tudo isso aqui
[21:49 - 21:49] E jogar
[21:49 - 21:50] Para fora
[21:50 - 21:51] Da pasta
[21:51 - 21:52] Ou
[21:52 - 21:52] Se eu quiser
[21:52 - 21:53] Brincar
[21:53 - 21:54] De programador
[21:54 - 21:54] Eu posso
[21:54 - 21:55] Utilizar
[21:55 - 21:55] O comando
[21:55 - 21:57] CP
[21:57 - 21:58] E aí
[21:58 - 21:59] Eu coloco
[21:59 - 21:59] Aqui o
[21:59 - 22:00] Cloud Code
[22:00 - 22:00] Starter Pack
[22:00 - 22:03] Aqui
[22:03 - 22:03] Se eu não me engano
[22:03 - 22:04] Se é espaço
[22:04 - 22:04] Ponto
[22:04 - 22:05] Ou se é só ponto
[22:05 - 22:06] Eu acho que é só ponto
[22:06 - 22:07] Para fazer o que
[22:07 - 22:08] Ao invés de copiar
[22:08 - 22:09] O diretório
[22:09 - 22:09] Inteiro
[22:09 - 22:10] Eu quero copiar
[22:10 - 22:10] Só o que está dentro
[22:10 - 22:12] Desse diretório
[22:12 - 22:12] E
[22:12 - 22:14] Vou jogar ele
[22:14 - 22:17] Jogar entre aspas
[22:17 - 22:17] Jogar ele
[22:17 - 22:18] Para dentro
[22:18 - 22:19] Do nosso projeto
[22:19 - 22:20] Eu vou copiar
[22:20 - 22:20] Esse caminho
[22:20 - 22:20] Aqui
[22:20 - 22:24] Então
[22:24 - 22:26] Deixa eu ver se eu já dei espaço
[22:26 - 22:27] Espaço
[22:27 - 22:28] E copiar
[22:28 - 22:29] Esse caminho
[22:29 - 22:29] Aqui
[22:29 - 22:30] Deixa eu ver se ele vai dar
[22:30 - 22:31] Ele pediu
[22:31 - 22:33] Para especificar
[22:33 - 22:33] O menos R
[22:33 - 22:40] E agora
[22:40 - 22:41] E agora foi
[22:41 - 22:43] Acabou de copiar
[22:43 - 22:44] Tudo para cá
[22:44 - 22:45] E agora
[22:45 - 22:46] Que eu já copiei
[22:46 - 22:47] Eu posso
[22:47 - 22:48] Simplesmente
[22:48 - 22:49] Deletar
[22:49 - 22:50] O Cloud Code
[22:50 - 22:51] Starter Pack
[22:51 - 22:52] Que a gente não vai
[22:52 - 22:53] Precisar mais dele
[22:53 - 22:56] Só deixa eu
[22:56 - 22:56] Avisar a galera
[22:56 - 22:57] Aqui do Instagram
[22:57 - 23:00] Galera do Instagram
[23:00 - 23:01] Está sem áudio
[23:01 - 23:02] Propositalmente
[23:02 - 23:03] Clica no link
[23:03 - 23:04] Que está
[23:04 - 23:05] Cloud Code
[23:05 - 23:06] Na prática
[23:06 - 23:07] MCP
[23:07 - 23:08] Para você poder ir
[23:08 - 23:09] Para o YouTube
[23:09 - 23:10] Porque eu estou
[23:10 - 23:10] Compartilhando a tela
[23:10 - 23:11] No YouTube
[23:11 - 23:11] Não vai fazer sentido
[23:11 - 23:12] Você ficar só ouvindo
[23:12 - 23:13] Meu áudio
[23:13 - 23:13] Beleza
[23:13 - 23:13] Então
[23:13 - 23:14] Por isso que está
[23:14 - 23:15] Muto
[23:15 - 23:16] Vou
[23:16 - 23:18] Mutar de novo
[23:18 - 23:19] Aqui
[23:19 - 23:24] Boa
[23:24 - 23:24] Então
[23:24 - 23:26] Chega aí
[23:26 - 23:27] Celso
[23:27 - 23:28] Então
[23:28 - 23:28] Beleza
[23:28 - 23:30] Que mais
[23:30 - 23:31] Então acabamos de clonar
[23:31 - 23:32] O repositório
[23:32 - 23:32] Certo
[23:32 - 23:33] Acabei de
[23:33 - 23:34] A gente conseguiu aqui
[23:34 - 23:35] E os arquivos
[23:35 - 23:36] Estão aqui
[23:36 - 23:37] Porém
[23:37 - 23:38] Deixa eu dar uma olhada
[23:38 - 23:39] Aqui
[23:39 - 23:41] A princípio
[23:41 - 23:42] Ele não
[23:42 - 23:44] Ele não
[23:44 - 23:44] Acho que
[23:44 - 23:45] Talvez ele tenha
[23:45 - 23:46] Substituído
[23:46 - 23:47] Esse é um arquivo
[23:47 - 23:47] Lido pelo Cloud
[23:47 - 23:48] E esse caso
[23:48 - 23:48] Descrito
[23:48 - 23:49] Por Adão
[23:49 - 23:49] Beleza
[23:49 - 23:50] Então
[23:50 - 23:51] O que ele fez
[23:51 - 23:52] Ele substituiu
[23:52 - 23:52] O Cloud
[23:52 - 23:53] Que eu tinha criado
[23:53 - 23:54] Não tem problema
[23:54 - 23:55] Tá
[23:55 - 23:55] Foi
[23:55 - 23:56] Para a gente
[23:56 - 23:57] Para a gente
[23:57 - 23:59] Refazer aqui
[23:59 - 24:00] Sem BO nenhum
[24:00 - 24:01] O que eu vou fazer agora
[24:01 - 24:02] Eu vou
[24:02 - 24:04] Ele está conectado aqui
[24:04 - 24:05] Eu vou só
[24:05 - 24:07] Tirar o git
[24:07 - 24:08] Deixa eu ver aqui
[24:08 - 24:10] Se não me engano
[24:10 - 24:10] É git
[24:10 - 24:14] Remote
[24:14 - 24:18] Eu não lembro qual que é o comando
[24:18 - 24:18] Depois eu tiro
[24:18 - 24:19] Então
[24:19 - 24:20] Aqui
[24:20 - 24:21] Eu vou
[24:21 - 24:23] Fechar
[24:23 - 24:24] Deixa eu pegar ele aqui
[24:24 - 24:25] Rapidão
[24:25 - 24:31] Só para tirar ele
[24:31 - 24:32] Para deixar ele limpinho
[24:32 - 24:33] É
[24:33 - 24:46] Git
[24:46 - 24:49] Remove
[24:49 - 24:51] Remove
[24:51 - 24:52] Origin
[24:52 - 24:57] Então
[24:57 - 24:58] Então removeu
[24:58 - 24:59] Não estamos mais conectados
[24:59 - 25:00] Vamos certificar
[25:00 - 25:02] Git
[25:02 - 25:04] Remote
[25:04 - 25:06] Acho que é menos
[25:06 - 25:06] V
[25:06 - 25:12] Não estamos conectados
[25:12 - 25:12] A nada
[25:12 - 25:14] Então
[25:14 - 25:15] O que é isso aqui
[25:15 - 25:16] Ah
[25:16 - 25:17] Era o negócio de deletar
[25:17 - 25:17] Beleza
[25:17 - 25:18] Agora deletou
[25:18 - 25:19] Temos cloud plugin
[25:19 - 25:20] MCP
[25:20 - 25:21] Aqui
[25:21 - 25:22] Eu vou
[25:22 - 25:24] Acho que eu vou deletar
[25:24 - 25:25] Esse arquivo
[25:25 - 25:26] Para ele não confundir
[25:26 - 25:28] Que eu não preciso disso
[25:28 - 25:29] Então aqui
[25:29 - 25:30] Por que eu clonei
[25:30 - 25:31] Esse repositório
[25:31 - 25:33] Porque lembra
[25:33 - 25:34] Nas aulas passadas
[25:34 - 25:34] Que eu mostrei
[25:34 - 25:35] Para vocês
[25:35 - 25:35] Nas lives
[25:35 - 25:36] Que
[25:36 - 25:36] A gente
[25:36 - 25:37] Criava
[25:37 - 25:37] Hooks
[25:37 - 25:38] E
[25:38 - 25:39] Nós criávamos
[25:39 - 25:40] Também
[25:40 - 25:40] Skills
[25:40 - 25:41] Agents
[25:41 - 25:42] E esse
[25:42 - 25:43] Esse
[25:43 - 25:44] Repositório aqui
[25:44 - 25:44] Que está de graça
[25:44 - 25:45] Basta você
[25:45 - 25:46] Acessar
[25:46 - 25:46] Qualquer um
[25:46 - 25:47] Pode acessar
[25:47 - 25:48] Você
[25:48 - 25:49] Já obtém
[25:49 - 25:50] Skills
[25:50 - 25:50] E hooks
[25:50 - 25:52] Na medida certa
[25:52 - 25:53] Para você
[25:53 - 25:54] Iniciar seus projetos
[25:54 - 25:55] De forma legal
[25:55 - 25:56] E sem poluir
[25:56 - 25:57] Com coisas
[25:57 - 25:58] Que você não vai precisar
[25:58 - 25:59] Então aqui
[25:59 - 25:59] Só vou tirar
[25:59 - 26:00] Esse readme
[26:00 - 26:01] Também não precisa
[26:01 - 26:01] E esse
[26:01 - 26:03] Cloud
[26:03 - 26:04] Plugin
[26:04 - 26:04] Aqui
[26:04 - 26:05] Está tudo certo
[26:05 - 26:05] Ok
[26:05 - 26:06] Settings também
[26:06 - 26:07] Já com configuração
[26:07 - 26:08] De segurança
[26:08 - 26:09] Então
[26:09 - 26:09] Agora
[26:09 - 26:10] Que nós
[26:10 - 26:11] Já
[26:11 - 26:13] Já
[26:13 - 26:14] Preenchemos
[26:14 - 26:15] Eu vou novamente
[26:15 - 26:16] Usar o Cloud
[26:16 - 26:17] Init
[26:17 - 26:18] Porque aí ele vai
[26:18 - 26:19] Agora
[26:19 - 26:21] Ler o projeto
[26:21 - 26:21] Ele vai identificar
[26:21 - 26:22] O que já existe
[26:22 - 26:23] E
[26:23 - 26:24] Com isso
[26:24 - 26:25] Ele vai atualizar
[26:25 - 26:26] O Cloud
[26:26 - 26:27] MD
[26:27 - 26:28] Com
[26:28 - 26:29] As especificações
[26:29 - 26:30] E depois
[26:30 - 26:31] A gente vai
[26:31 - 26:32] Utilizar um comando
[26:32 - 26:33] Para ele começar
[26:33 - 26:34] A desenvolver
[26:34 - 26:34] O nosso
[26:34 - 26:35] O nosso
[26:35 - 26:36] MCP
[26:36 - 26:37] Do zero
[26:37 - 26:38] Ele vai criar
[26:38 - 26:39] Sozinho
[26:39 - 26:39] Praticamente
[26:39 - 26:42] Então vou aguardar
[26:42 - 26:43] Caso ele
[26:43 - 26:45] Talvez algumas etapas
[26:45 - 26:46] Eu vou precisar
[26:46 - 26:46] Eu mesmo
[26:46 - 26:47] Dar um comando
[26:47 - 26:48] Mas ele vai avisar a gente
[26:48 - 26:48] Então
[26:48 - 26:49] Sem
[26:49 - 26:50] Não tem problema
[26:50 - 26:51] Com relação a isso
[26:51 - 26:52] Então
[26:52 - 26:53] Aqui vamos só
[26:53 - 26:54] Aguardar ele
[26:54 - 26:55] Gerar o Cloud
[26:55 - 26:56] Ele está lendo os arquivos
[26:56 - 26:56] Olha
[26:56 - 26:57] Ele acessou
[26:57 - 26:57] Settings
[26:57 - 26:58] Acessou
[26:58 - 26:58] Plugin
[26:58 - 27:00] Ele vai acessar
[27:00 - 27:01] Depois os arquivos
[27:01 - 27:02] Do MCP
[27:02 - 27:03] Do MCP
[27:03 - 27:06] E com isso
[27:06 - 27:07] Aqui
[27:07 - 27:09] Nós poderemos
[27:09 - 27:10] Então
[27:10 - 27:10] Iniciar
[27:10 - 27:11] O nosso projeto
[27:11 - 27:12] Para a gente
[27:12 - 27:13] Conseguir
[27:13 - 27:14] Colocar ele online
[27:14 - 27:15] A gente vai utilizar
[27:15 - 27:15] A Verso
[27:15 - 27:16] Que eu já falei
[27:16 - 27:17] E
[27:17 - 27:19] Eu vou fazer isso
[27:19 - 27:19] De uma forma
[27:19 - 27:20] Pelo próprio
[27:20 - 27:21] Terminal aqui
[27:21 - 27:22] Não vai precisar
[27:22 - 27:23] Criar repositório
[27:23 - 27:23] E tal
[27:23 - 27:24] A única coisa
[27:24 - 27:24] Que você precisa
[27:24 - 27:25] Ter uma conta
[27:25 - 27:26] Uma conta
[27:26 - 27:28] Da Verso
[27:28 - 27:28] Habilitada
[27:28 - 27:29] Só para se você
[27:29 - 27:29] Não faz ideia
[27:29 - 27:30] Do que eu estou falando
[27:30 - 27:30] É isso aqui
[27:30 - 27:31] Verso.com
[27:31 - 27:33] Beleza
[27:33 - 27:34] Então aqui
[27:34 - 27:35] É uma plataforma
[27:35 - 27:36] Que inclusive
[27:36 - 27:37] Eu uso bastante
[27:37 - 27:38] Para MVP
[27:38 - 27:39] Enfim
[27:39 - 27:39] Que são
[27:39 - 27:40] Ele está atualizando
[27:40 - 27:41] Aqui
[27:41 - 27:41] O Cloud MD
[27:41 - 27:43] Com as
[27:43 - 27:44] Especificações
[27:44 - 27:45] Corretas
[27:45 - 27:46] Então
[27:46 - 27:47] Aqui você
[27:47 - 27:49] Eu tenho vários projetos
[27:49 - 27:49] Que estão rodando aqui
[27:49 - 27:51] E é uma forma
[27:51 - 27:52] Muito econômica
[27:52 - 27:53] De você colocar
[27:53 - 27:53] Seus projetos
[27:53 - 27:54] Em produção
[27:54 - 27:54] Então
[27:54 - 27:56] É muito top
[27:56 - 27:56] Eu recomendo
[27:56 - 27:57] Lá no treinamento
[27:57 - 27:58] Cloud Code Architect
[27:58 - 27:59] Inclusive
[27:59 - 28:00] Eu falo bastante dele
[28:00 - 28:01] Ok
[28:01 - 28:02] O Cloud já mudou
[28:02 - 28:03] Essas não comitadas
[28:03 - 28:03] Work Free
[28:03 - 28:04] Barará
[28:04 - 28:04] É porque ele está
[28:04 - 28:05] Com o Git
[28:05 - 28:06] Deixa eu
[28:06 - 28:08] Fazer um
[28:08 - 28:08] RM
[28:08 - 28:18] Ponto git
[28:18 - 28:34] Beleza
[28:34 - 28:35] Tá
[28:35 - 28:35] Agora foi
[28:35 - 28:36] Agora apaguei
[28:36 - 28:37] 100%
[28:37 - 28:37] O Git
[28:37 - 28:38] Posso até
[28:38 - 28:39] Fechar isso aqui
[28:39 - 28:40] Como a gente
[28:40 - 28:41] Já falou
[28:41 - 28:42] Vou
[28:42 - 28:43] Antes
[28:43 - 28:44] Eu vou
[28:44 - 28:45] Usar o comando
[28:45 - 28:46] Exit
[28:46 - 28:47] Para a gente sair
[28:47 - 28:48] E depois
[28:48 - 28:49] O comando
[28:49 - 28:50] Cloud novamente
[28:50 - 28:50] Para a gente voltar
[28:50 - 28:51] Ele está em uma nova
[28:51 - 28:52] Seleção
[28:52 - 28:53] E agora
[28:53 - 28:54] Deixa eu fazer de novo
[28:54 - 28:54] Só para
[28:54 - 28:57] Limpar a tela
[28:57 - 28:58] Para não ficar um negócio
[28:58 - 29:00] Vamos ficar um negócio
[29:00 - 29:00] Sujo
[29:00 - 29:06] Ok
[29:06 - 29:06] Então a tela
[29:06 - 29:07] Está limpinha
[29:07 - 29:08] E agora
[29:08 - 29:08] Eu vou falar
[29:08 - 29:09] Para ele o seguinte
[29:09 - 29:09] Cloud
[29:09 - 29:11] Leia
[29:11 - 29:15] Copiar aqui
[29:15 - 29:15] Copy
[29:15 - 29:17] Relative Path
[29:17 - 29:19] E
[29:19 - 29:22] Crie
[29:22 - 29:23] Todos
[29:23 - 29:24] Os arquivos
[29:24 - 29:26] Do
[29:26 - 29:28] Eu vou chamar
[29:28 - 29:28] De
[29:28 - 29:29] MCP
[29:29 - 29:33] Local
[29:33 - 29:35] Ou
[29:35 - 29:36] MCP
[29:36 - 29:37] Dev
[29:37 - 29:40] Então agora
[29:40 - 29:41] Vou utilizar o comando
[29:41 - 29:42] Aqui
[29:42 - 29:42] Ultra
[29:42 - 29:43] Think
[29:43 - 29:43] Está vendo
[29:43 - 29:44] Ficou colorido
[29:44 - 29:45] E vou
[29:45 - 29:46] Alt
[29:46 - 29:46] Tab
[29:46 - 29:48] Plan
[29:48 - 29:48] Mode
[29:48 - 29:49] Isso vai fazer
[29:49 - 29:50] O Cloud
[29:50 - 29:50] Entrar no modo
[29:50 - 29:52] De planejamento
[29:52 - 29:53] E com isso
[29:53 - 29:54] Ele vai me perguntar
[29:54 - 29:55] Caso ele tenha alguma dúvida
[29:55 - 29:56] E ele vai
[29:56 - 29:57] Pensar e refletir
[29:57 - 29:58] Mais sobre o que
[29:58 - 29:59] Precisa ser feito
[29:59 - 29:59] Então
[29:59 - 30:00] Eu vou dar um enter
[30:00 - 30:02] E vocês vão ver
[30:02 - 30:03] Como que ele vai
[30:03 - 30:04] Responder aqui
[30:04 - 30:05] Para a gente
[30:05 - 30:10] Enquanto isso
[30:10 - 30:11] Eu vou acessar aqui
[30:11 - 30:12] O site do
[30:12 - 30:15] Da imersão
[30:15 - 30:20] E vou jogar o link
[30:20 - 30:21] Para vocês
[30:21 - 30:24] Quem não comprou
[30:24 - 30:25] O ingresso
[30:25 - 30:26] Da imersão
[30:26 - 30:28] Corre o risco
[30:28 - 30:29] De perder
[30:29 - 30:30] O acesso
[30:30 - 30:31] De um primeiro lote
[30:31 - 30:32] Que é
[30:32 - 30:33] Um 4x7
[30:33 - 30:34] Antes de voltar
[30:34 - 30:35] A falar disso
[30:35 - 30:35] Ele falou
[30:35 - 30:37] Onde devo criar
[30:37 - 30:39] O projeto
[30:39 - 30:40] Então
[30:40 - 30:40] Aqui
[30:40 - 30:41] MCP
[30:41 - 30:44] É isso aí
[30:44 - 30:44] Então
[30:44 - 30:45] Deixa eu ver
[30:45 - 30:45] Aula
[30:45 - 30:46] MCP
[30:46 - 30:46] MCP
[30:46 - 30:47] Ah não
[30:47 - 30:48] Porque ele está
[30:48 - 30:49] Ele está achando
[30:49 - 30:49] Que eu estou em outro projeto
[30:49 - 30:50] Mas é aqui mesmo
[30:50 - 30:51] Sim
[30:51 - 30:52] Instalar
[30:52 - 30:53] E validar
[30:53 - 30:54] Então além de criar os arquivos
[30:54 - 30:55] Devo rodar em
[30:55 - 30:55] PM install
[30:55 - 30:56] Validar o servidor
[30:56 - 30:57] Sobe
[30:57 - 30:57] Sim
[30:57 - 30:58] E pronto
[30:58 - 30:59] Basicamente
[30:59 - 31:00] Isso demora mais
[31:00 - 31:01] Porém ele vai fazer
[31:01 - 31:01] Tudo sozinho
[31:01 - 31:02] Então
[31:02 - 31:04] Agora o que ele vai fazer
[31:04 - 31:04] Por isso que eu falo
[31:04 - 31:05] Você não precisa ser programador
[31:05 - 31:06] Você precisa saber
[31:06 - 31:07] Ali
[31:07 - 31:08] Comandar
[31:08 - 31:09] As execuções
[31:09 - 31:10] Então
[31:10 - 31:12] Quando a gente
[31:12 - 31:14] O que eu acabei de fazer
[31:14 - 31:15] Ele vai criar o código
[31:15 - 31:16] Ele vai instalar
[31:16 - 31:17] As dependências
[31:17 - 31:18] Que precisam
[31:18 - 31:18] As bibliotecas
[31:18 - 31:19] Ele vai
[31:19 - 31:21] Subir
[31:21 - 31:21] Gerar testes
[31:21 - 31:22] Ele vai fazer tudo
[31:22 - 31:23] E quando funcionar
[31:23 - 31:24] Ele vai falar
[31:24 - 31:24] Olha lá
[31:24 - 31:24] Tá pronto
[31:24 - 31:25] Funcionou
[31:25 - 31:26] Então
[31:26 - 31:26] Isso
[31:26 - 31:28] É o que a gente tem hoje
[31:28 - 31:28] Olha
[31:28 - 31:30] Ele acabou de atualizar o plano
[31:30 - 31:31] E ele pediu pra mim
[31:31 - 31:32] Ele perguntou
[31:32 - 31:33] Posso executar isso
[31:33 - 31:34] No modo automático
[31:34 - 31:36] Ou você quer ficar
[31:36 - 31:37] Aprovando tudo
[31:37 - 31:37] Não
[31:37 - 31:38] Eu vou falar que eu quero
[31:38 - 31:39] No modo automático
[31:39 - 31:41] E vou deixar ele
[31:41 - 31:42] Fazer
[31:42 - 31:44] O que ele sabe de melhor
[31:44 - 31:44] Que é
[31:44 - 31:45] Implementar
[31:45 - 31:47] E desenvolver o nosso projeto
[31:47 - 31:48] Falando
[31:48 - 31:48] Voltando aqui
[31:48 - 31:49] Do
[31:49 - 31:51] Falando da imersão
[31:51 - 31:52] Dia 20
[31:52 - 31:53] Se você
[31:53 - 31:54] Enrolar muito
[31:54 - 31:56] Você vai perder
[31:56 - 31:57] O acesso
[31:57 - 31:57] No primeiro lote
[31:57 - 31:58] São vagas
[31:58 - 31:59] Limitadas
[31:59 - 32:00] Vai ser um webinar
[32:00 - 32:01] Ao vivo
[32:01 - 32:02] Eu vou tirar dúvida
[32:02 - 32:03] Então
[32:03 - 32:04] Existe uma limitação
[32:04 - 32:05] Técnica
[32:05 - 32:06] De quantidade
[32:06 - 32:07] De pessoas
[32:07 - 32:08] No webinar
[32:08 - 32:09] Que a gente consegue
[32:09 - 32:10] Colocar lá
[32:10 - 32:10] Ainda mais
[32:10 - 32:11] Dependendo da plataforma
[32:11 - 32:12] Que a gente for utilizar
[32:12 - 32:12] Provavelmente vai ser
[32:12 - 32:13] Zoom
[32:13 - 32:14] Ou vai ser
[32:14 - 32:14] O Google Mini
[32:14 - 32:15] Então
[32:15 - 32:17] Como vai ser um processo
[32:17 - 32:18] Passa a passo
[32:18 - 32:19] Que eu vou tirar dúvida
[32:19 - 32:20] Tudo ali
[32:20 - 32:20] Ao vivo
[32:20 - 32:21] Mostrar
[32:21 - 32:22] E a galera
[32:22 - 32:23] Vai fazer junto comigo
[32:23 - 32:25] Existe uma métrica
[32:25 - 32:26] Existe um limite
[32:26 - 32:28] Que nós colocamos
[32:28 - 32:30] Para que a gente consiga
[32:30 - 32:31] Fazer um evento bom
[32:31 - 32:33] E dentro de 5 horas
[32:33 - 32:34] Que o evento vai começar
[32:34 - 32:36] A 1 da tarde
[32:36 - 32:38] E vai até as 18
[32:38 - 32:39] Então são 5 horas ali
[32:39 - 32:41] Acabou
[32:41 - 32:43] Então se ficar muita gente
[32:43 - 32:45] Além do que a gente planejou
[32:45 - 32:49] A gente não vai conseguir
[32:49 - 32:50] Fazer tudo
[32:50 - 32:51] Dentro desse tempo
[32:51 - 32:52] Então existe um cronograma
[32:52 - 32:54] E não é papo de vendedor
[32:54 - 32:55] Existe um cronograma
[32:55 - 32:57] Existe um porquê
[32:57 - 32:58] Que a gente definiu esse número
[32:58 - 33:00] Para que a gente consiga fazer
[33:00 - 33:02] Tudo passo a passo
[33:02 - 33:03] Com todo mundo acompanhando
[33:03 - 33:05] E conseguir gerar
[33:05 - 33:06] Sua própria agência
[33:06 - 33:08] E não só na sua máquina
[33:08 - 33:09] Ela vai estar online
[33:09 - 33:10] Qualquer pessoa
[33:10 - 33:12] Vai poder acessar
[33:12 - 33:12] E ver
[33:12 - 33:15] E fazer funcionar
[33:15 - 33:16] De qualquer lugar
[33:16 - 33:17] Do celular
[33:17 - 33:17] De qualquer lugar
[33:17 - 33:18] Então
[33:18 - 33:20] Novamente
[33:20 - 33:21] Adquira
[33:21 - 33:22] Agora
[33:22 - 33:23] A imersão
[33:23 - 33:24] Para você
[33:24 - 33:25] Não ficar de fora
[33:25 - 33:27] Se você
[33:27 - 33:28] Enrolar muito
[33:28 - 33:29] Pode ser que amanhã
[33:29 - 33:30] Já esteja
[33:30 - 33:30] O preço
[33:30 - 33:32] Do segundo lote
[33:32 - 33:32] Que é
[33:32 - 33:33] De R$4,97
[33:33 - 33:34] Beleza?
[33:35 - 33:36] E se você
[33:36 - 33:37] Adquirir
[33:37 - 33:38] Você ganha acesso
[33:38 - 33:39] As gravações
[33:39 - 33:40] De todas as lives
[33:40 - 33:41] Que eu estou fazendo
[33:41 - 33:42] Durante essa semana
[33:42 - 33:42] E a próxima
[33:42 - 33:43] Que também
[33:43 - 33:44] Vai ter
[33:44 - 33:45] Então
[33:45 - 33:46] Fica a dica aí
[33:46 - 33:47] Garanta agora
[33:47 - 33:49] E não perca tempo
[33:49 - 33:52] Quanto ele está gerando aqui
[33:52 - 33:55] Deixa eu ver
[33:55 - 33:56] A gente pode
[33:56 - 33:58] Fazer aqui
[33:58 - 33:59] De bacana
[33:59 - 34:05] Se alguém tiver
[34:05 - 34:06] Alguma dúvida
[34:06 - 34:07] Pode mandar aí
[34:07 - 34:07] Também
[34:07 - 34:22] Por isso
[34:22 - 34:35] Deixa eu ver aqui
[34:35 - 34:36] Um
[34:36 - 34:41] Autorizar aqui
[34:41 - 34:42] Um projeto
[34:42 - 34:45] Ele acabou
[34:45 - 34:47] De instalar aqui
[34:47 - 34:48] 32 pacotes
[34:48 - 34:50] No nosso projeto
[34:50 - 34:53] De instalar aqui no nosso projeto
[34:53 - 34:54] De instalar aqui no nosso projeto
[34:54 - 35:24] E aí
[35:24 - 35:51] Se você é dev e não utiliza o Cloud Code, ou seria quase impossível,
[35:51 - 35:54] mas se você ainda não utiliza, você está com certeza perdendo tempo.
[35:55 - 35:59] Por exemplo, enquanto eu estou fazendo a live com vocês, eu estou fazendo um outro projeto aqui,
[36:01 - 36:05] eu estou... tudo isso aqui são projetos, simultaneamente.
[36:06 - 36:11] E você só vai dando o comando para a IA fazer o que você quer que ela faça.
[36:13 - 36:18] Então, você de fato está deixando de ganhar muito dinheiro com isso.
[36:25 - 36:32] Enquanto a gente falava, eu pedi para a IA atualizar o Ultron.
[36:33 - 36:38] Então, agora é possível ver os resultados das campanhas.
[36:38 - 36:44] São campanhas que estão ativas, você consegue ver ali também visualmente.
[36:48 - 36:50] Então, vamos ver, ele concluiu aqui.
[36:51 - 36:55] Pronto, projeto está criado, instalado, validado e funcionando.
[36:57 - 36:59] Ok, zero vulnerabilidades.
[37:00 - 37:04] Para conectar ao Cloud Code, o comando com caminho real é...
[37:04 - 37:07] Porém, eu quero...
[37:07 - 37:10] Eu vou falar para ele que eu quero testar...
[37:10 - 37:15] Eu quero testar no MCP Inspector.
[37:17 - 37:19] Que é uma ferramenta oficial da Antropic.
[37:25 - 37:26] Vou falar para ele, ó...
[37:26 - 37:30] Quero testar no MCP Inspector como faço.
[37:32 - 37:35] E vou aguardar ele falar aqui para a gente.
[37:43 - 37:45] Então, ele falou, ó...
[37:45 - 37:46] O direto...
[37:46 - 37:49] Terminal separado, Spec.
[37:49 - 37:51] Então, eu vou fazer exatamente...
[37:51 - 37:53] Eu vou fechar aqui, porque provavelmente vai abrir automático.
[37:55 - 37:56] Então, vamos lá.
[37:56 - 37:58] Aqui...
[37:58 - 38:01] Vou entrar nesse diretório que ele falou.
[38:04 - 38:05] WSL.
[38:06 - 38:07] Control V.
[38:07 - 38:15] E aqui eu vou usar o comando para abrir o nosso Inspector.
[38:16 - 38:17] Ele vai pedir autorização.
[38:18 - 38:18] Enter.
[38:24 - 38:27] Ele falou que ele vai subir um servidor local.
[38:29 - 38:33] E ele abriu para a gente aqui o nosso...
[38:33 - 38:35] O nosso já colocou o...
[38:35 - 38:36] Aqui é do...
[38:36 - 38:38] Isso aqui, na verdade, estava salvo.
[38:38 - 38:40] Então, o que eu vou fazer agora?
[38:40 - 38:41] Eu vou pegar...
[38:42 - 38:43] Ele já gerou aqui o IRL.
[38:44 - 38:47] E o que eu preciso fazer...
[38:47 - 38:49] Deixa eu pegar aqui...
[38:49 - 38:57] Para pôr em...
[38:57 - 39:00] Você tem que pegar...
[39:00 - 39:02] Aqui é o IRL.
[39:02 - 39:04] Eu achei que era o nome tec, mas não é.
[39:04 - 39:21] Então, o IRL está falando que não precisa.
[39:22 - 39:22] Mas vamos ver.
[39:23 - 39:24] Se não me engano, eu precisava sim.
[39:24 - 39:25] Vou tirar isso aqui.
[39:27 - 39:29] Vamos lá, tentar um Connect, como eu falei.
[39:32 - 39:33] Ele...
[39:33 - 39:34] Ah, está em Studio.
[39:35 - 39:35] Foi mal.
[39:35 - 39:35] Eu, meu.
[39:36 - 39:36] Ele estava certo.
[39:37 - 39:42] É que eu tinha testado aqui nesse formato, que é o formato para a gente testar no em produção.
[39:42 - 39:43] Então, é Studio.
[39:43 - 39:44] Acho que agora vai.
[39:46 - 39:47] Deixa eu dar um F5.
[39:48 - 39:52] TS Index.
[39:52 - 39:56] Deixa eu ver se precisa só editar aqui.
[40:10 - 40:11] Conectou.
[40:11 - 40:14] Demorou uma penca, mas conectou.
[40:15 - 40:16] List Tools.
[40:16 - 40:21] Quando a gente clica aqui, aparecem as tools que foram configuradas, que a gente acabou de criar.
[40:21 - 40:23] Aqui, eu vou fazer o seguinte.
[40:23 - 40:25] Banner ANSI.
[40:25 - 40:31] Eu vou falar para ele gerar para a gente a palavra Cloud Code Architect.
[40:33 - 40:34] E vou clicar aqui em Run Tool.
[40:35 - 40:39] Ele funcionou, só que está meio esquisito, porque a tela estava coisa...
[40:39 - 40:40] Agora, beleza.
[40:40 - 40:41] Aparece aqui.
[40:41 - 40:42] Não sei se está mostrando para vocês.
[40:44 - 40:44] Acho que está.
[40:45 - 40:46] Então, ele gerou para a gente.
[40:46 - 40:48] E agora, eu vou pedir para ele gerar o...
[40:48 - 40:50] Aliás, eu vou pedir...
[40:50 - 40:55] Eu quero saber quanto está o dólar e o dólar e o bitcoin.
[40:55 - 40:57] Então, aqui eu vou gerar a tool novamente.
[40:58 - 40:58] Apareceu aqui.
[40:59 - 41:02] Dia 10 às 19h09.
[41:03 - 41:05] O dólar está 5h19.
[41:05 - 41:09] E o bitcoin está 300.018, barará.
[41:09 - 41:10] Então, beleza.
[41:10 - 41:10] Funcionou.
[41:11 - 41:14] Tem também a outra que a gente...
[41:14 - 41:20] Do QR Code, que aqui eu tenho que pôr uma URL que eu já tinha mostrado para vocês lá no outro.
[41:20 - 41:22] Deixa eu só dar uma diminuída aqui.
[41:23 - 41:25] Para pegar aqui, que eu acho que ele mostrou.
[41:25 - 41:26] Aqui, Bruno.
[41:26 - 41:34] Aqui, texto.
[41:34 - 41:38] E run tool gerou o nosso QR Code.
[41:38 - 41:42] Então, o nosso MCP está funcionando.
[41:43 - 41:46] Agora, está funcionando só na nossa máquina.
[41:46 - 41:48] Na verdade, nem na nossa máquina ainda.
[41:49 - 41:50] Porque a gente não rodou o cloud.
[41:51 - 41:57] O que a gente precisa fazer depois, para testar localmente, é instalar no nosso cloud.
[41:57 - 42:00] Para isso, nós vamos utilizar o comando.
[42:01 - 42:03] Aqui, ele tinha...
[42:03 - 42:04] Deixa eu ver.
[42:04 - 42:05] Observação.
[42:05 - 42:06] Saiu do código.
[42:07 - 42:10] Então, para a gente instalar ele, é isso aqui.
[42:10 - 42:11] Cloud MCP.
[42:13 - 42:14] Aqui.
[42:14 - 42:15] Certo?
[42:15 - 42:17] Então, eu vou sair aqui.
[42:18 - 42:19] Vou dar um CTRL C.
[42:20 - 42:20] Clear.
[42:22 - 42:24] Vou usar esse comando.
[42:24 - 42:25] Cloud MCP.
[42:27 - 42:30] Talvez eu tenha que acessar o diretório lá do MCP Dev.
[42:31 - 42:33] Mas, então, provavelmente eu vi o que aconteceu.
[42:33 - 42:34] Local String.
[42:34 - 42:35] Acho que foi.
[42:35 - 42:36] Vamos ver aqui.
[42:36 - 42:36] Cloud.
[42:37 - 42:39] Barra MCP.
[42:40 - 42:41] Ops.
[42:42 - 42:43] Barra MCP.
[42:45 - 42:47] Aqui tem o MCP Dev.
[42:47 - 42:47] Está instalado.
[42:48 - 42:52] O MCP Prod, que é o que eu instalei, que é o real, que eu já tinha criado.
[42:52 - 42:53] Está lá no servidor.
[42:54 - 42:57] E aqui o MCP Dev, que a gente acabou de configurar.
[42:58 - 42:59] Então, ele está instalado.
[42:59 - 43:00] Eu vou falar para ele aqui.
[43:02 - 43:03] Lembra que a gente falou?
[43:04 - 43:07] Você precisa colocar as descrições corretas.
[43:07 - 43:11] Então, o Cloud decide quando que ele deve ativar o MCP ou não.
[43:11 - 43:13] Então, aqui eu vou falar.
[43:13 - 43:15] Cloud, eu quero...
[43:15 - 43:20] Deixa eu ver se a gente pegar aqui e aproveitar que já estamos aqui com a URL.
[43:21 - 43:32] Cloud, quero que gere um QR Code para o link.
[43:32 - 43:36] Então, eu não pedi para ele usar o MCP.
[43:36 - 43:40] Só que ele vai ver que o MCP existe.
[43:40 - 43:47] Vou usar a tool QR Code do servidor MCP Demo Prod para gerar o QR Code.
[43:47 - 43:49] Deixa eu deixar a galera aqui me ouvindo, senão, sei lá.
[43:50 - 43:55] A galera que está no Instagram, eu estou fazendo uma live no YouTube e compartilha na minha tela.
[43:55 - 43:58] Então, se você quiser ver o que eu estou fazendo, clica no botão aí.
[43:59 - 44:00] Ok.
[44:00 - 44:01] Gerou.
[44:01 - 44:03] Está aqui o nosso QR Code.
[44:03 - 44:05] Então, o nosso MCP está zero bala.
[44:05 - 44:06] Está funcionando.
[44:06 - 44:12] Agora, eu vou usar o comando clear, que ele dá uma limpada no histórico.
[44:12 - 44:14] E eu vou fazer o seguinte.
[44:14 - 44:19] A gente instalou o nosso MCP, só que local.
[44:19 - 44:23] Agora, a gente quer enviar para a versão, para a Vercel, enfim.
[44:23 - 44:27] Que é o MCP onde a gente vai colocar que qualquer pessoa vai poder instalar.
[44:27 - 44:36] Inclusive, se você estiver utilizando o Cloud, você vai poder instalar exatamente agora e testar o que eu estou mostrando.
[44:37 - 44:49] Então, o que eu vou fazer aqui é, eu vou falar, Cloud, instalamos o MCP Dev.
[44:50 - 45:00] Agora, quero que implemente o MCP Server, que está aqui.
[45:00 - 45:07] Vou pegar aqui o guia, ou, perdão, o MCP Server, só que o MCP Prod.
[45:10 - 45:12] Use o spec.
[45:14 - 45:19] Vou utilizar o ultra-think para ele pensar mais e plan-mode, igual a gente fez.
[45:21 - 45:32] E aí, agora que ele já tinha, e agora que ele já criou o nosso MCP local de desenvolvimento,
[45:33 - 45:37] agora ele vai criar o de produção, que é o que a gente vai enviar, de fato, lá para a Vercel.
[45:38 - 45:39] Ou Vercel, enfim.
[45:40 - 45:43] Então, vamos só aguardar, ele vai ler o guia, está lendo.
[45:46 - 45:50] E prestem atenção aqui, está vendo que tem o MCP Dev?
[45:50 - 45:56] Ele vai criar um diretório novo e vai salvar os arquivos que são diferentes,
[45:56 - 46:00] porque na Vercel a configuração precisa ser diferente de local.
[46:00 - 46:06] Então, se você tentar enviar o MCP Dev lá para a Vercel, não vai funcionar,
[46:06 - 46:09] porque a Vercel tem características específicas.
[46:09 - 46:31] Ele está verificando aqui, ele identificou que já existe o MCP da versão instalado.
[46:33 - 46:37] verificou que não existe um projeto configurado.
[46:38 - 46:43] Ele está fazendo uma sondagem, ele está analisando o que já existe do nosso projeto
[46:43 - 46:48] e também o que já existe configurado, para que ele saiba exatamente qual o melhor caminho para ele seguir.
[46:57 - 46:59] Vamos ver se aqui deu uma atualizada.
[46:59 - 46:59] Vamos ver se aqui deu uma atualizada.
[46:59 - 47:03] Ainda não.
[47:03 - 47:23] Enquanto isso, vou reduzir aqui, vou ver aqui o que está com o projeto, como é que está aqui.
[47:23 - 47:35] Olha, ele já gerou o plano.
[47:38 - 47:42] Dessa vez ele nem perguntou, porque já estava muito claro o que ele tinha que fazer.
[47:42 - 48:01] E vou aprovar aqui o plano que ele criou.
[48:01 - 48:07] O correto é você ler o que ele está falando, para você ver se faz sentido.
[48:07 - 48:17] Mas como eu já criei o spec e eu já tinha criado esse projeto antes, então eu sei que ele vai fazer exatamente o que eu tinha programado já.
[48:17 - 48:18] Então, aqui...
[48:18 - 48:37] O servidor está off.
[48:39 - 48:41] Esse é de outro projeto, não tem nada a ver com o que a gente está fazendo aqui, tá?
[48:45 - 48:48] E aí, Ronan, não sei se você está vendo.
[48:56 - 48:57] Ronan, você está na live aí?
[48:59 - 49:03] Tá, se você conseguir ver o que eu estou mostrando aqui, ó.
[49:06 - 49:07] Vou carregar de novo para ter animação.
[49:07 - 49:19] CCAF, preparação.
[49:20 - 49:23] Se a pessoa clicar aqui, vai lá para o grupo de espera.
[49:24 - 49:27] As animações, landing page.
[49:29 - 49:30] As informações, parará.
[49:33 - 49:34] Está ficando boa agora a página, hein?
[49:34 - 49:39] Mandar aqui no grupo.
[49:59 - 50:10] Então, ele está, enquanto eu estou fazendo minhas outras coisas aqui, fora do escopo não mexer, não rodar, já feito, sem repo git novo, commits, a menos que o zero pass.
[50:10 - 50:18] Então, ele vai, ele está gerando aqui o nosso projeto.
[50:19 - 50:26] Depois, a gente vai enviar ele lá para a Vercel e pronto, qualquer pessoa vai poder utilizar, simples assim.
[50:27 - 50:31] E aí, talvez você esteja pensando, pô, mas que raio que é isso?
[50:31 - 50:32] Por que que serve?
[50:33 - 50:35] Por que que eu faria isso para alguém utilizar?
[50:36 - 50:37] Tem gente que ganha dinheiro com isso.
[50:38 - 50:49] Você constrói um MCP e nesse MCP você coloca uma autentificação, onde só vai conseguir utilizar o MCP se a pessoa tiver cada autenticada, né?
[50:49 - 50:52] Então, para isso ela tem que fazer um cadastro, ela tem que adquirir um plano e tudo e tal.
[50:53 - 50:59] E, com isso, ela, depois que ela adquire o plano, aí sim ela consegue usar o MCP.
[50:59 - 51:00] Quem faz isso?
[51:00 - 51:00] Supa Base.
[51:02 - 51:05] Todas as empresas de tecnologia têm uma versão de MCP.
[51:06 - 51:14] Só que, para utilizar, a pessoa obrigatoriamente tem que, a pessoa obrigatoriamente tem que adquirir o produto.
[51:14 - 51:17] Então, pensa no MCP aí, top, que você pode gerar.
[51:18 - 51:25] Por exemplo, um MCP bom, que provavelmente existe, mas você pode criar aí e começar a anunciar tráfego, fazer um micro SaaS disso.
[51:26 - 51:33] Você cria um MCP que pega vídeo lá do YouTube e transcreve e gera um resumo.
[51:33 - 51:42] Cara, é simples de fazer e você coloca isso dentro de um plano que a pessoa tem que pagar, sei lá, nove dólares por...
[51:42 - 51:48] Você cria para soltar no mundo, vai que viraliza e você, pô, da noite para o dia você começa a faturar dinheiro
[51:48 - 51:54] e apenas com essa função que é disponível para todos os usuários que usam o cloud.
[51:54 - 51:56] Você coloca lá no roda, começa a rodar anúncios e tal.
[51:57 - 52:03] Então, tem muita gente que ganha dinheiro com isso e muitas empresas criam seus próprios MCPs
[52:03 - 52:06] para que os próprios funcionários tenham acesso.
[52:06 - 52:14] E aí você pode colocar API, você pode colocar informações de pedido de usuário, estoque.
[52:14 - 52:17] Imagina que você tem lá, sei lá, se você é dropshipper.
[52:18 - 52:21] Eu não sei se a Shopify tem, mas digamos, você provavelmente deve ter agora.
[52:22 - 52:28] Então, você instala lá o MCP e o cloud AI tem acesso em tempo real ao seu estoque.
[52:28 - 52:36] Então, tem muitas aplicações práticas do MCP que as empresas utilizam e que todo mundo pode utilizar.
[52:36 - 52:37] Não é algo de outro mundo.
[52:38 - 52:46] Basta você simplesmente ter o método certo para você conseguir criar o seu próprio MCP
[52:46 - 52:48] e aí começar a ganhar dinheiro com isso.
[52:49 - 52:51] Esse MCP que eu estou criando aqui, ele é básico.
[52:52 - 52:55] Ele é só para a gente testar a funcionalidade.
[52:56 - 53:02] Lá no Cloud Code Architect, você, e inclusive essas aulas serão adicionadas agora,
[53:02 - 53:13] você consegue, além de dominar todos os conceitos, cloud, cloud MD, skills, agents, hooks, scripts lá personalizados,
[53:14 - 53:17] tudo que envolve programação e desenvolvimento de projeto.
[53:17 - 53:20] Eu falo também de arquitetura de software, que é a minha pós-graduação,
[53:21 - 53:23] que eu trabalho com isso há anos, já há 10 anos quase.
[53:24 - 53:31] Então, quem entra lá no Cloud Code Architect, que as vagas também vão abrir nesse mês,
[53:32 - 53:34] você consegue ter acesso a tudo isso.
[53:34 - 53:41] E, inclusive, tem cinco projetos práticos que eu já coloquei lá e que em breve eu vou adicionar mais.
[53:42 - 53:45] O próximo agora, que eu até falei hoje com um aluno lá,
[53:46 - 53:52] é o projeto de criação de posts em carrossel que eu utilizo todos os dias lá no meu Instagram.
[53:53 - 53:55] Então, se você me segue, você já viu lá os posts.
[53:56 - 53:57] Aquilo é gerado por IA, 100%.
[53:57 - 53:59] Então, de forma programática.
[53:59 - 54:05] Então, todo dia eu já sei qual post que vai gerar e eu pego aquele post e só posto.
[54:06 - 54:09] Bruno, dá para postar diretamente lá no Facebook e Instagram?
[54:10 - 54:11] Sim, porém é um pouco mais difícil.
[54:11 - 54:15] Você tem que usar API oficial ou alguma gambiarra que pode te dar algum bloqueio.
[54:15 - 54:18] Então, não recomendo, pelo menos por enquanto.
[54:19 - 54:21] Então, vamos lá. O que aconteceu?
[54:23 - 54:28] O folder criado, seis minutos, são agora as dependências.
[54:29 - 54:30] Então, ele está continuando aqui o desenvolvimento.
[54:32 - 54:39] E já já a gente vai concluir e teremos o nosso MCP disponível para qualquer pessoa utilizar.
[54:41 - 54:43] Então, vamos aguardar ele concluir.
[54:44 - 54:51] Deixa eu ver aqui outros projetos.
[54:51 - 54:51] Deixa eu ver aqui outros projetos.
[54:54 - 55:05] Deixa eu ver aqui.
[55:05 - 55:19] Deixa eu ver uma parada aqui, fazer um login.
[55:19 - 55:26] Ainda não atualizou.
[55:26 - 55:26] Ainda não atualizou.
[55:26 - 55:38] Deixa eu ver aqui.
[55:38 - 55:39] Obrigado.
[56:08 - 56:29] Agora está aqui.
[56:31 - 56:33] Bom, isso aqui eu ainda estou desenvolvendo.
[56:33 - 56:34] Vamos, deixa eu testar.
[56:35 - 56:36] Ultron, está me ouvindo aí?
[56:36 - 56:40] Acho que esse processo aqui é diferente, não é?
[56:40 - 56:42] Alô, você está me ouvindo aí?
[56:43 - 56:45] Ultron, está me ouvindo?
[56:53 - 56:55] Estou aqui, pode falar.
[56:55 - 57:00] Sou o Ultron, seu parceiro de estudo para a certificação CCAF da Anthropic.
[57:00 - 57:05] Me diz, quer revisar algum domínio, praticar questões ou tem uma dúvida específica?
[57:06 - 57:13] Agora, eu preciso ver o negócio, pressione para falar.
[57:14 - 57:16] O negócio está esquisito aqui, o negócio das mãos livres.
[57:23 - 57:24] Alô?
[57:24 - 57:26] É, está errado o negócio das mãos livres.
[57:27 - 57:29] Então, já já.
[57:30 - 57:31] Isso aqui não tem nada a ver com vocês, tá?
[57:32 - 57:34] Eu estou só testando aqui.
[57:34 - 57:35] E aí, eu vou fazer o negócio das mãos livres.
[57:35 - 57:35] Então, eu vou fazer o negócio das mãos livres.
[57:35 - 57:35] Então, eu vou fazer o negócio das mãos livres.
[57:35 - 57:35] Eu vou fazer o negócio das mãos livres.
[57:35 - 57:36] Eu vou fazer o negócio das mãos livres.
[57:36 - 57:37] Eu vou fazer o negócio das mãos livres.
[57:37 - 57:37] Eu vou fazer o negócio das mãos livres.
[57:37 - 57:38] Eu vou fazer o negócio das mãos livres.
[57:38 - 57:39] Eu vou fazer o negócio das mãos livres.
[57:39 - 57:40] Eu vou fazer o negócio das mãos livres.
[57:40 - 57:41] Eu vou fazer o negócio das mãos livres.
[57:41 - 57:42] Eu vou fazer o negócio das mãos livres.
[57:42 - 57:43] Eu vou fazer o negócio das mãos livres.
[57:43 - 57:44] Eu vou fazer o negócio das mãos livres.
[57:44 - 57:45] Eu vou fazer o negócio das mãos livres.
[57:45 - 57:46] Eu vou fazer o negócio das mãos livres.
[57:46 - 57:47] Eu vou fazer o negócio das mãos livres.
[57:47 - 57:48] Eu vou fazer o negócio das mãos livres.
[57:48 - 57:49] Eu vou fazer o negócio das mãos livres.
[57:49 - 57:50] Eu vou fazer o negócio das mãos livres.
[57:50 - 57:51] Eu vou fazer o negócio das mãos livres.
[57:51 - 57:52] Eu vou fazer o negócio das mãos livres.
[57:52 - 57:53] Eu vou fazer o negócio das mãos livres.
[57:53 - 57:54] Eu vou fazer o negócio das mãos livres.
[57:54 - 57:55] Eu vou fazer o negócio das mãos livres.
[57:55 - 57:56] Eu vou fazer o negócio das mãos livres.
[57:56 - 57:57] Eu vou fazer o negócio das mãos livres.
[57:57 - 57:58] Eu vou fazer o negócio das mãos livres.
[57:58 - 58:00] Eu vou fazer o negócio das mãos livres.
[58:00 - 58:02] Eu vou fazer o negócio das mãos livres.
[58:02 - 58:04] Eu vou fazer o negócio das mãos livres.
[58:04 - 58:06] Eu vou fazer o negócio das mãos livres.
[58:06 - 58:08] Eu vou fazer o negócio das mãos livres.
[58:08 - 58:10] Eu vou fazer o negócio das mãos livres.
[58:10 - 58:12] Eu vou fazer o negócio das mãos livres.
[58:12 - 58:14] Eu vou fazer o negócio das mãos livres.
[58:14 - 58:16] Eu vou fazer o negócio das mãos livres.
[58:16 - 58:18] Eu vou fazer o negócio das mãos livres.
[58:18 - 58:20] Eu vou fazer o negócio das mãos livres.
[58:20 - 58:22] Eu vou fazer o negócio das mãos livres.
[58:22 - 58:24] Eu vou fazer o negócio das mãos livres.
[58:24 - 58:26] Eu vou fazer o negócio das mãos livres.
[58:26 - 58:28] Eu vou fazer o negócio das mãos livres.
[58:28 - 58:30] Eu vou fazer o negócio das mãos livres.
[58:30 - 58:32] Eu vou fazer o negócio das mãos livres.
[58:32 - 58:34] Eu vou fazer o negócio das mãos livres.
[58:34 - 58:36] Eu vou fazer o negócio das mãos livres.
[58:36 - 58:38] Eu vou fazer o negócio das mãos livres.
[58:38 - 58:40] Eu vou fazer o negócio das mãos livres.
[58:40 - 58:42] Eu vou fazer o negócio das mãos livres.
[58:42 - 58:44] Eu vou fazer o negócio das mãos livres.
[58:44 - 58:46] Eu vou fazer o negócio das mãos livres.
[58:46 - 58:48] Eu vou fazer o negócio das mãos livres.
[58:48 - 58:50] Eu vou fazer o negócio das mãos livres.
[58:50 - 58:52] Eu vou fazer o negócio das mãos livres.
[58:52 - 58:54] Eu vou fazer o negócio das mãos livres.
[58:54 - 58:56] Eu vou fazer o negócio das mãos livres.
[58:56 - 58:58] Eu vou fazer o negócio das mãos livres.
[58:58 - 59:00] Eu vou fazer o negócio das mãos livres.
[59:00 - 59:02] Eu vou fazer o negócio das mãos livres.
[59:02 - 59:04] Eu vou fazer o negócio das mãos livres.
[59:04 - 59:06] Eu vou fazer o negócio das mãos livres.
[59:06 - 59:08] Eu vou fazer o negócio das mãos livres.
[59:08 - 59:10] Eu vou fazer o negócio das mãos livres.
[59:10 - 59:12] Eu vou fazer o negócio das mãos livres.
[59:12 - 59:14] Eu vou fazer o negócio das mãos livres.
[59:14 - 59:16] Eu vou fazer o negócio das mãos livres.
[59:16 - 59:18] Eu vou fazer o negócio das mãos livres.
[59:18 - 59:20] Eu vou fazer o negócio das mãos livres.
[59:20 - 59:22] Eu vou fazer o negócio das mãos livres.
[59:22 - 59:24] Eu vou fazer o negócio das mãos livres.
[59:24 - 59:26] Eu vou fazer o negócio das mãos livres.
[59:26 - 59:28] Eu vou fazer o negócio das mãos livres.
[59:28 - 59:30] Eu vou fazer o negócio das mãos livres.
[59:30 - 59:30] Eu vou fazer o negócio das mãos livres.
[59:30 - 59:32] Eu vou fazer o negócio das mãos livres.
[59:32 - 59:34] Eu vou fazer o negócio das mãos livres.
[59:34 - 59:36] Eu vou fazer o negócio das mãos livres.
[59:36 - 59:38] Eu vou fazer o negócio das mãos livres.
[59:38 - 59:43] Eu passei na prova do CCAF, que é a prova de Cloud Certificate Architect,
[59:43 - 59:48] que é a única credencial, é o único...
[59:48 - 59:49] Como a gente fala isso, meu Deus?
[59:49 - 59:53] A única certificação que a Anthropic disponibiliza.
[59:53 - 59:55] É oficial, é a única.
[59:55 - 59:56] Então...
[59:56 - 01:00:01] E, além disso, a minha empresa faz parte do Cloud Partner Network.
[01:00:01 - 01:00:06] Então, a partir disso, estou desenvolvendo uma plataforma
[01:00:06 - 01:00:13] que vai ser focada em treinar brasileiros e capacitar esses brasileiros
[01:00:13 - 01:00:17] a obterem a certificação do CCAF,
[01:00:17 - 01:00:20] que é uma certificação que é extremamente valorizada
[01:00:20 - 01:00:23] pelo mercado de desenvolvimento, de consultoria
[01:00:23 - 01:00:26] e todo tipo que você pode imaginar.
[01:00:26 - 01:00:32] Então, essa plataforma já já vai ser lançada.
[01:00:32 - 01:00:34] E, além disso, vai ter comunidade.
[01:00:34 - 01:00:37] Então, comunidade de pessoas ali que querem todo mundo se ajudar
[01:00:37 - 01:00:39] para passar no CCAF.
[01:00:39 - 01:00:41] Mentoria semanal em grupo.
[01:00:41 - 01:00:45] Então, tudo isso focando especificamente
[01:00:45 - 01:00:49] para quem quer passar na prova do CCAF.
[01:00:49 - 01:00:52] Bruno, eu não sei nada de Cloud Code.
[01:00:52 - 01:00:55] Eu posso me inscrever?
[01:00:55 - 01:00:57] Pode, deve.
[01:00:57 - 01:01:02] O lance é que você vai demorar um pouco mais, né?
[01:01:02 - 01:01:02] Você vai...
[01:01:02 - 01:01:04] Mas você já vai estar muito bem assessorado
[01:01:04 - 01:01:06] para você conseguir
[01:01:06 - 01:01:10] identificar quais temas que você tem que estudar.
[01:01:10 - 01:01:13] Por exemplo, aqui tem a trilha, bonitinho.
[01:01:13 - 01:01:17] E você vai ter acesso a alguém que passou, de fato, na prova.
[01:01:17 - 01:01:22] Então, tem outras empresas, outras pessoas vendendo preparação para o CCAF
[01:01:22 - 01:01:24] e nenhuma delas passou na prova.
[01:01:24 - 01:01:28] Então, vai de cada um aí querer arriscar, né?
[01:01:28 - 01:01:31] Então, no caso, eu de fato passei.
[01:01:31 - 01:01:32] Você...
[01:01:32 - 01:01:37] Para você saber se é verdade, você pode acessar o...
[01:01:37 - 01:01:39] Deixa eu pegar o meu LinkedIn aqui.
[01:01:40 - 01:01:41] O...
[01:01:41 - 01:01:42] Como é que fala?
[01:01:42 - 01:01:43] Alguém...
[01:01:43 - 01:01:44] Tem gente falsificando também.
[01:01:44 - 01:01:48] Mas a forma mais segura é você acessar...
[01:01:48 - 01:01:51] Pegar o certificado da pessoa e esse certificado...
[01:01:51 - 01:01:52] Quer ver?
[01:01:52 - 01:01:54] Onde é que tá esse treco?
[01:01:54 - 01:01:56] Pegar aqui...
[01:01:56 - 01:01:58] Você...
[01:01:58 - 01:01:59] Aqui...
[01:01:59 - 01:02:05] Você clica e ele tem que abrir o certificado digital da Antropic, tá vendo?
[01:02:05 - 01:02:08] Isso aqui é da própria Antropic, que é a Skilljar,
[01:02:08 - 01:02:10] que é a plataforma que eles utilizam.
[01:02:10 - 01:02:16] E a partir daqui você consegue ver a minha credencial, o meu certificado original.
[01:02:16 - 01:02:19] Então, cuidado para não ser enganado.
[01:02:19 - 01:02:21] Que malandro tem de sempre aí.
[01:02:22 - 01:02:23] Então, vamos ver o que aconteceu aqui.
[01:02:25 - 01:02:28] MCP Prod implementado, deployado, validado em produção.
[01:02:28 - 01:02:30] Ele fez tudo para a gente.
[01:02:30 - 01:02:32] Não sei se vocês se ligaram.
[01:02:33 - 01:02:35] Talvez eu deveria ter feito um processo...
[01:02:35 - 01:02:39] Na próxima eu faço um processo demorado na unha e depois eu faço ele fazendo o que ele faz sozinho.
[01:02:39 - 01:02:41] Tudo para a gente.
[01:02:41 - 01:02:43] Então, aqui...
[01:02:43 - 01:02:45] O MCP já tá conectado.
[01:02:45 - 01:02:46] Tudo ele se...
[01:02:46 - 01:02:48] Por que ele fez tudo sozinho?
[01:02:48 - 01:02:51] Porque eu já tinha conectado o MCP da própria Versa.
[01:02:51 - 01:02:54] Que, como eu falei, facilita a nossa vida.
[01:02:54 - 01:02:56] Então, esse projeto...
[01:02:56 - 01:02:58] E aquele outro que eu já coloquei...
[01:02:58 - 01:02:59] Ah, por exemplo...
[01:02:59 - 01:03:05] Como é que você aí faz para instalar na sua casa e testar se está funcionando?
[01:03:05 - 01:03:23] "Cloud, como eu instalo esse MCP em outro computador/cloudcode?"
[01:03:23 - 01:03:28] Ele vai gerar para a gente o comandinho.
[01:03:28 - 01:03:32] E eu vou colar aí para quem quiser depois testar.
[01:03:32 - 01:03:34] Então, o MCP/prod na Versa...
[01:03:34 - 01:03:35] Parará, tarará...
[01:03:35 - 01:03:36] Então, outros clientes...
[01:03:36 - 01:03:38] Mesmo URL serve para todos.
[01:03:38 - 01:03:39] A diferença...
[01:03:39 - 01:03:40] Parará...
[01:03:40 - 01:03:41] Cadê o URL aqui?
[01:03:42 - 01:03:43] Deixa eu ver...
[01:03:43 - 01:03:44] Deve aparecer...
[01:03:46 - 01:03:47] Deixa eu ver se ele...
[01:03:47 - 01:03:48] Deixa eu ver...
[01:03:48 - 01:03:49] Caminho...
[01:03:49 - 01:03:50] Tarará...
[01:03:50 - 01:03:51] Aqui...
[01:03:51 - 01:03:52] Cola...
[01:03:52 - 01:03:54] Que era o odprod mesmo.
[01:03:57 - 01:03:59] Ah, ele tinha adicionado aqui.
[01:03:59 - 01:04:00] Eu viajei.
[01:04:00 - 01:04:01] Então...
[01:04:03 - 01:04:05] Ó, você pega esse comando aqui.
[01:04:05 - 01:04:08] Eu vou colocar lá na aula também, para quem adquiriu.
[01:04:08 - 01:04:11] Vou colocar aqui no chat.
[01:04:11 - 01:04:25] E aqui tem um bar que é pronto.
[01:04:25 - 01:04:26] Então...
[01:04:26 - 01:04:27] Quem mandei aí, ó...
[01:04:27 - 01:04:32] Quem quiser, usa esse comando e você pode instalar o MCP que eu acabei de criar.
[01:04:32 - 01:04:36] E qualquer pessoa pode fazer isso e começar a distribuir suas soluções.
[01:04:36 - 01:04:39] Você pode ganhar nome de mercado, porque você está criando soluções para a comunidade.
[01:04:39 - 01:04:41] Seu repositório fica famoso.
[01:04:41 - 01:04:43] E você pode ganhar dinheiro com isso.
[01:04:43 - 01:04:44] Ou...
[01:04:44 - 01:04:45] Igual eu falei.
[01:04:45 - 01:04:46] Igual o Supabase e outras empresas fazem.
[01:04:46 - 01:04:48] Você gera uma assinatura.
[01:04:48 - 01:04:49] Ou cria um mini SaaS lá.
[01:04:49 - 01:04:55] E com isso, você cobre assinatura mensal para a pessoa ter acesso ao seu MCP.
[01:04:55 - 01:04:56] E a...
[01:04:56 - 01:04:57] Como que você...
[01:04:57 - 01:04:58] Ah, mas beleza.
[01:04:58 - 01:05:01] A pessoa compra uma vez e depois ela não precisa mais pagar?
[01:05:01 - 01:05:02] Não.
[01:05:02 - 01:05:07] Você simplesmente usa o cloud para implementar um sistema de autentificação
[01:05:07 - 01:05:13] que confere no banco de dados se aquele usuário está em dia com a mensalidade.
[01:05:13 - 01:05:15] Se ele estiver em dia, o MCP funciona.
[01:05:15 - 01:05:18] Se não, ele retorna um erro e o cloud avisa.
[01:05:18 - 01:05:20] Você precisa pagar o boleto.
[01:05:20 - 01:05:23] E aí o cara paga para continuar poder utilizando.
[01:05:23 - 01:05:26] Então, você consegue transformar isso em um negócio.
[01:05:26 - 01:05:27] E...
[01:05:27 - 01:05:28] É isso, galera.
[01:05:28 - 01:05:31] Então, hoje nós criamos do zero um MCP.
[01:05:31 - 01:05:32] Tá?
[01:05:32 - 01:05:36] Então, se você não sabia o que é um MCP agora, você não só sabe, na aula de ontem
[01:05:36 - 01:05:40] que a gente falou, como hoje você criou.
[01:05:40 - 01:05:43] Eu mostrei como criar um MCP ao vivo.
[01:05:43 - 01:05:44] Então, é isso.
[01:05:44 - 01:05:45] Eu espero que vocês tenham gostado.
[01:05:45 - 01:05:47] Vou encerrar a live por aqui.
[01:05:47 - 01:05:48] É...
[01:05:48 - 01:05:52] A gente pode se falar lá no grupo da comunidade, lá pelo Instagram.
[01:05:52 - 01:05:55] Manda um e-mail para mim, tá aqui no meu YouTube.
[01:05:55 - 01:05:57] E estou à disposição.
[01:05:57 - 01:05:59] Fiquem com Deus e até a próxima.

---

## 📄 Transcrição Integral Contínua

E aí
E aí
E aí
E aí
E aí
E aí
E aí
E aí
E aí
E aí
E aí
E aí
E aí
E aí
E aí
E aí
E aí
E aí
E aí
E aí
E aí
E aí
E aí
E aí
E aí
E aí
E aí
E aí
E aí
E aí
E aí
E aí
E aí
E aí
E aí
E aí
E aí
E aí
E aí
E aí
E aí
E aí
E aí
E aí
E aí
E aí
E aí
E aí
E aí
E aí
E aí
E aí
E aí
E aí
E aí
E aí
Som
Som
Alô
Fala aí galera
Beleza
Como é que vocês estão?
Começando um pouquinho mais tarde hoje
Do que ontem
Mas vamos pra cima
Hoje nós vamos criar um MCP do zero
Um MCP
Que ontem nós falamos na teoria
Hoje vai ser na prática
Então se você não lembra
O que é um MCP
O MCP nada mais é do que um protocolo
Que a Antropic criou
Ela desenvolveu
Que possibilita que a gente conecte
gualquer API
Qualquer função
Que você crie
Ao Cloud Code de qualquer pessoa
Que se conecte a ele
Obviamente que tem uma autentificação
Etc
Depende de como você configurar
Hoje nós vamos
Criar um MCP
Que ele faz
Principalmente três coisas
A primeira dela
Tá
Então hoje
A gente não vai criar um MCP
Que vai fazer
Algo muito absurdo
Nem nada
É só pra gente
Só pra demonstrar
Na prática
Como que funciona
Depois você consegue
Depois que você
Aprender
Como funciona
E como criar
E tudo que eu vou mostrar
Aí basta você
Usar o próprio Cloud Code
Para otimizar
E colocar a função
Que você quer
Então
Lá no
Boa
Então vambora
Então
Se você tiver alguma dúvida
Basta deixar
Aí nos comentários
Do YouTube
Que eu vou responder
Quando eu olhar
E ver ali
E for
E couber ali
De responder
Eu já
Respondo na hora
Essa live
Ela vai ficar gravada
Só que
Apenas
Para quem adquirir
O ingresso
Da imersão
Do dia 20 do 6
Onde eu vou montar
Eu vou mostrar
O passo a passo
De como criar
Sua própria agência
De inteligências artificiais
De tráfico pago
E eles fazem
Tudo que você possa imaginar
Cria campanha
Edita
Cria landing page
Faça traqueamento
Configura DNS
Configura
Subdominal
Tudo
Eles fazem tudo
Faz análise
Edita
Então
Quem
Se você é gestor de tráfego
Cara
Você obrigatoriamente
Tem que estar nessa imersão
Porque
Eu não
Todo mundo está falando
Ah a gestão de tráfego
Mudou
Não sei o que
Cara
Eu digo
Que a gestão
A gestão de tráfego
Morreu
Do jeito que ela estava
Antes
Morreu
Não existe mais
Beleza
O cara que vai acessar lá
O gerenciador
Que vai
Né
Que vai
Vai criar campanha
Na unha
Tudo
Isso não existe mais
Hoje
Se você não usar
IA
Você vai
Alguma dessas opções
Ou você vai perder muito tempo
E vai virar um maluco
Quando você começar a ter
Muitos clientes
Eu sei
Eu sei
Porque eu já fui
Gestor de tráfego
E
E você
Vai ser superado
Por alguém
Que vai
Utilizar
IA
Da forma
Com que eu vou mostrar
Na imersão
E eu não estou falando
De usar IA
No chat
Doi
Eu vou mandar
Oi
Lá
Pedir para o Cloud
Fazer alguma coisa
Estou falando de
Comandos
Em que você
Se você
Nem
Se você quiser
Você nem precisa
Dar comando
Ele vai fazer
Tudo sozinho
Você basta
Configurar lá
Um processo
Que a gente chama
De Chrome
Então
Beleza
Essa
Essa interface
Que vocês estão
Vendo aí
É a interface
2.0
Do Ultron
Deixa eu só
Aqui vai
Desconfigurar um pouco
Mas só para vocês
Verem melhor
Aqui
A interface
Está ficando
Bonita
Tá
Aqui está o Ultron
Aqui no cantinho
Ele
Não está ativado
Ainda
Quando eu ativar
Ele
Ele começa
A me ouvir
Por enquanto
Ele não está me ouvindo
E o Ultron
Ele comanda
Ele consegue
Executar
A criação de campanhas
Ele consegue
Ativar os agentes
Para fazer análise
Ele consegue criar
Landing pages
E tudo mais
Esse projeto
Que vocês estão vendo
Aí na tela
É exatamente o projeto
Que eu vou ensinar
A criar
Lá
No dia
20
Então
É muito top
Eu estou
Ontem
Eu dei uma
Calibrada
No
Na configuração
Para deixar
Um espaçamento
Maior
Entre a minha
Fala
E o processo
Dele
Porque eu estou
Testando
Uma nova
API
Então
Hoje ele está
Um pouquinho
Mais devagar
Mas
Ele mesmo assim
Ele está
Funcional
E está
Utilizando
Tudo
E
E até
Dia 20
Ele vai
Estar
100%
Calibrado
Vou colocar
Aqui
Deixa eu ver
Só
Mãos livres
Fala
Ultron
Tudo bem?
Fala
Ultron
Como é que você está?
Tudo bem?
E aí
Tudo certo?
Estou aqui
E pronto para qualquer coisa que você precisar
Seja rodar uma análise
Criar ou ativar campanha
Mexer em landing page
Ou só conferir como está o desempenho dos clientes
O que você quer fazer?
Você
Me confirma uma coisa
Você já tem a funcionalidade de análise de campanha?
Que eu estava editando
Eu não sei se foi
Vou conferir para você
Qual é o cliente que você estava mexendo?
E se souber o nome da campanha
Melhor ainda
Tá
Na verdade eu quero que você puxa todas as campanhas ativas
E o cliente é o Bruno Bracaioli
Que é o único que a gente está testando por enquanto
Perfeito
Achei
O Bruno tem 18 campanhas no total
E só uma está active no momento
A campanha
E o Bruno Bracaioli
E o Bruno Bracaioli
E o Bruno Bracaioli
O Bruno Bracaioli
O Bruno Bracaioli
O Bruno Bracaioli
E o Bruno Bracaioli
E o Bruno Bracaioli
E o Bruno Bracaioli
Outro me lembra de colocar a funcionalidade de você conseguir falar em inglês
Porque você está falando o inglês terrível
Anotado
Vou melhorar o inglês
Quando precisar falar com você
Sobre campanhas e dados em inglês
Por enquanto fico com o português mesmo
Mas fica a nota
Para depois a gente colocar isso em funcionamento direitinho
E aí
Quer que eu faça alguma coisa com essa campanha do Bruno
Que está active
Ou quer rodar uma análise agora
Para ver como ela está performando
Não, não
Era só para mostrar você para a galera
Mas é isso
Hoje eu vou criar a MCP
Mostrar para eles na prática
Entendi
Perfeito
Você vai criar a MCP hoje
E mostrar na prática para a galera como funciona
Quando você estiver pronto para criar
É só chamar
A gente enfileira o pedido
Ela nasce post
E aí você mostra o fluxo inteiro
Criação
Análise
E ativação
Fico por aqui
Era só para conhecer mesmo
Qualquer coisa que precisar
É só chamar
Fechou, Tron
Obrigado
Manda um salve aí para todo mundo
Salve
Fico na espera por aqui
Bora nessa com a MCP hoje
Então vambora
Pausei ele aqui
Agora ele não vai mais me ouvir
Então agora
O que nós vamos
Fazer de fato
Primeiro eu vou mostrar o projeto
Para vocês
Está aqui
Deixa eu colocar
A galera do Instagram
De lado aqui
Então
Mostrar
Aqui é esse projeto
Que a gente vai criar
Ele faz
Três coisas
Ele faz na verdade
Cinco
Só que são três
Que a gente
E que as duas
Primeiras lá
São só para
Testar
Estava funcionando
Uma
A primeira coisa
É gerar esses caracteres aqui
Você
O cloud
Ele vai printar isso
A outra
Vai ser gerar QR code
Então ele vai gerar QR code
A partir de um link
E a outra
É buscar a cotação
Do dólar
E do Bitcoin
Hoje
Então a gente vai
Nós vamos utilizar o MCP
Vamos criar
E vamos colocar esse MCP
Online
Utilizando a Versal
Que é um servidor
Que tem plano gratuito
Muito amplo
Que você pode utilizar
Então vamos utilizar
Também uma ferramenta
Oficial da Antropic
Para a gente testar o MCP
E vou utilizar um fluxo
Que eu criei aqui
Só que
O que eu imaginei
Eu não sei se você é programador
Se você não é
Então eu vou
Mostrar de uma forma
Muito simples
Tá
Então
Cara
A gente vai
Vocês vão entender
O poder do cloud code
Você não precisa ser programador
Tá
Isso que você tem que entender
Então
O que nós vamos fazer aqui
É o seguinte
Eu vou
Iniciar um projeto
Aqui do zero
Eu vou deixar esse aqui
Standby
Já já a gente
Aliás
Vou mostrar ele funcionando
Então aqui tá o cloud
Eu vou fazer um exit
Para a gente sair dessa sessão
E aqui
Eu vou iniciar
Na verdade
Eu vou dar um clear
Para limpar
E vou iniciar aqui
Com o cloud
Ele vai abrir aqui
Bonitão
Vamos ver se o MCP
Tá lá
Barra MCP
Aqui
Demo
De demonstração
Prod
Que é o MCP
De produção
Agora eu vou falar
Eu vou fazer o seguinte
Eu vou colocar
O http
S
Dois pontos
Barra barra
Instagram
Deixa eu pegar aqui
O meu Instagram
Melhor
Se não
Será que eu pego
O negócio errado aqui
Que profile
Vou pegar aqui
Então eu vou falar
Eu vou falar para ele assim
Cloud
Gera
Um
QR
Code
Do link
A seguir
Ele vai
Vamos ver o processo
De raciocínio dele aqui
Deixa eu ver
Se vocês estão
Agora como que estou ok
Vocês não estão vendo
Meu rosto
Voltei
Agora estou aparecendo
Aqui
Mas enfim
Vamos lá
Vocês estão me ouvindo
Quem está aí
Nos comentários
Então vamos embora
Eu vou mostrar
Para vocês
Olha lá
Gerou o QR Code
Beleza
Eu não vou pegar
Meu celular para mostrar
Porque está filmando
Aqui o negócio do Instagram
Mas
Se você tirar um print
Se você apontar
Sua câmera
Ele gerou
Um QR Code
Para o meu Instagram
Então
E você pode pedir
Para ele gerar um PNG
Disso
E aí você pode utilizar
Da forma que você quiser
Então eu vou fechar aqui
Eu não vou utilizar
Eu não vou utilizar esse projeto
Porque ele já está criado
E eu vou
Só que eu vou fazer o seguinte
Eu vou
Isso aqui
Quando a gente vai desenvolver
Existe um negócio chamado
Spec
Driven
Development
Que é um princípio
Uma metodologia
Uma técnica
Que você primeiro
Gera a documentação
Do que você quer criar
E aí
Em seguida
Você cria
Então
O que a gente vai fazer
É
Eu vou aproveitar
Essa documentação
Que eu já criei
E vou
Inclusive
Eu vou deixar
Para quem adquirir
O ingresso
Da imersão
Essa documentação
Vai estar lá
Na plataforma
Da área de membros
Para você poder
De criar
Muito rápido
O seu MCP
Então aqui
Eu vou selecionar
Um folder
Qualquer
Pegar aqui
Vou criar
New
Underline
MCP
Só isso
Então
Colocar
Vai
Class
Select
Folder
E
Agora
Feito isso
Eu vou apenas
Fazer o download
Do guia
MCP
Dev
E o download
Do guia
MCP
Prod
Agora
Eu vou
Abrir aqui
Os meus downloads
Vou
Apenas
Simplesmente
Arrastar
Os arquivos
Para cá
Ele abriu
Aqui
Não era
Para ter aberto
Beleza
Agora foi
Então
Agora
Temos
Aqui
O nosso
Vou minimizar
Esse
E vou
Colocar
Esse aqui
Para cima
Ok
Estou utilizando
O VS Code
Bruno
Você não vai mostrar
Como instalar
O VS Code
Ou instalar
O Cloud
Hoje não
Porque o foco
Da aula
É criar
MCP
Mas lá
No dia
Da imersão
Eu vou
Desde a instalação
De todas as
Ferramentas
Qualquer coisa
Que a gente
For utilizar
Desde o básico
Então se você
Não é programador
Pode ficar tranquilo
Que você vai conseguir
Fazer tudo
Que eu vou mostrar
Então beleza
Temos aqui
Certo
Agora
Eu vou
Abrir aqui
O terminal
Vou digitar
Cloud
Para ligar ele
E agora
Ele
Ele aparece
Para você
Dizer se o
Folder é confiável
Eu vou dizer que sim
E pronto
Aí apareceu
E já está configurado
No Fable 5
Que é o
Mythos
Que a gente vai ter
Por enquanto
Pelo menos
Novo modelo
Que é muito bom
Diga-se de passagem
Eu usei ele
O dia inteiro
Hoje
Então
Ok
Inclusive
Estou usando ainda
Só que
Vocês não estão vendo
Mas está rodando
O projeto aqui
Enquanto eu estou
Falando com vocês
Então
Agora
O que eu vou fazer
Eu vou simplesmente
Usar o comando
Init
Para ele gerar
Um Cloud
MD
Ele vai gerar
Aqui no
Nosso projeto
É
Está vazio
Então
O que ele vai gerar
Aqui
Basicamente
Ele vai ler
Ele vai entender
Que isso aqui
São documentos
De spec
E
De spec
Drive
Development
E aí
Com isso
Ele vai
Entender
O que é
O projeto
De forma geral
Então
Vamos só
Aguardar ele
Finalizar aqui
A criação
Enquanto isso
Deixa eu ver
Deixa eu abrir
Aqui
Enquanto
Enquanto
Ele está
Pensando ali
Ele vai criar rápido
Uma coisa
Que eu podia
Fazer também
Se você
Já desenvolve
Com Cloud
Code
Eu posso
Olha
Já gerou
O Cloud
MD ali
Então
Vou aguardar
Ele finalizar
Uma coisa
Que
A gente
Uma coisa
Que
A gente
Pode fazer
É
Por exemplo
Eu
Coloquei
Esse
Repositório
Do GitHub
Que é
Basicamente
Onde você
Salva
Seus projetos
Seja ele
Público
Ou privado
Esse aqui
É público
E você
Consegue
Ter configurações
Boas
Para você
Boas práticas
Para você
Iniciar
O seu desenvolvimento
Então
Aqui
Tem o arquivo
Web
Deixa eu ver
O que mais
Que eu coloquei
Nesse projeto
Aqui
Tem as
Skills
Skill de
Commit
Front-end
Code
Review
Hooks
Poderia
Copiar
Esse aqui
Mas não vou
Utilizar
Hoje
Porque
Não há
Necessidade
Então
O que eu vou
Falar
Olha
Ele já
Criou
Beleza
Criou
Aqui
Eu vou
Dar um
Exit
Porque
Quando você
Cria o Cloud
MD
Naquela
Sessão
O Cloud
MD
Não
Daquele que
Criou
Ele não
Sobe
Para ele
Então
Você tem
Que reiniciar
Você tem
Que sair
E entrar
De novo
Para que
Esse Cloud
MD
Que você
Criou
De fato
Possa
Entrar
Em vigor
Então
Ok
Se eu
Quisesse
Utilizar
Esse
Starter Pack
Que eu
Criei
Eu teria
Que clonar
O repositório
Tá
E ele
Vem
Tudo isso
Aqui
Uma série
De coisas
Eu vou
Clonar
Só para
Aproveitar
Fica um
Conteúdo
A mais
Então
Vou pegar
Aqui
Deixa eu
Ver
Aqui
Vou
Aumentar
Essa tela
Aqui
Eu vou
Dividir
WSL
Já estou
Dentro
Do diretório
Do new
MCP
E agora
Eu vou
Utilizar
Só colar
Acabei de colar
Aqui
Está clonando
E
Beleza
Ele clonou
Aqui
Apareceu
Ok
Acabou de clonar
Eu posso
Simplesmente
Copiar
Tudo isso aqui
E jogar
Para fora
Da pasta
Ou
Se eu quiser
Brincar
De programador
Eu posso
Utilizar
O comando
CP
E aí
Eu coloco
Aqui o
Cloud Code
Starter Pack
Aqui
Se eu não me engano
Se é espaço
Ponto
Ou se é só ponto
Eu acho que é só ponto
Para fazer o que
Ao invés de copiar
O diretório
Inteiro
Eu quero copiar
Só o que está dentro
Desse diretório
E
Vou jogar ele
Jogar entre aspas
Jogar ele
Para dentro
Do nosso projeto
Eu vou copiar
Esse caminho
Aqui
Então
Deixa eu ver se eu já dei espaço
Espaço
E copiar
Esse caminho
Aqui
Deixa eu ver se ele vai dar
Ele pediu
Para especificar
O menos R
E agora
E agora foi
Acabou de copiar
Tudo para cá
E agora
Que eu já copiei
Eu posso
Simplesmente
Deletar
O Cloud Code
Starter Pack
Que a gente não vai
Precisar mais dele
Só deixa eu
Avisar a galera
Aqui do Instagram
Galera do Instagram
Está sem áudio
Propositalmente
Clica no link
Que está
Cloud Code
Na prática
MCP
Para você poder ir
Para o YouTube
Porque eu estou
Compartilhando a tela
No YouTube
Não vai fazer sentido
Você ficar só ouvindo
Meu áudio
Beleza
Então
Por isso que está
Muto
Vou
Mutar de novo
Aqui
Boa
Então
Chega aí
Celso
Então
Beleza
Que mais
Então acabamos de clonar
O repositório
Certo
Acabei de
A gente conseguiu aqui
E os arquivos
Estão aqui
Porém
Deixa eu dar uma olhada
Aqui
A princípio
Ele não
Ele não
Acho que
Talvez ele tenha
Substituído
Esse é um arquivo
Lido pelo Cloud
E esse caso
Descrito
Por Adão
Beleza
Então
O que ele fez
Ele substituiu
O Cloud
Que eu tinha criado
Não tem problema
Tá
Foi
Para a gente
Para a gente
Refazer aqui
Sem BO nenhum
O que eu vou fazer agora
Eu vou
Ele está conectado aqui
Eu vou só
Tirar o git
Deixa eu ver aqui
Se não me engano
É git
Remote
Eu não lembro qual que é o comando
Depois eu tiro
Então
Aqui
Eu vou
Fechar
Deixa eu pegar ele aqui
Rapidão
Só para tirar ele
Para deixar ele limpinho
É
Git
Remove
Remove
Origin
Então
Então removeu
Não estamos mais conectados
Vamos certificar
Git
Remote
Acho que é menos
V
Não estamos conectados
A nada
Então
O que é isso aqui
Ah
Era o negócio de deletar
Beleza
Agora deletou
Temos cloud plugin
MCP
Aqui
Eu vou
Acho que eu vou deletar
Esse arquivo
Para ele não confundir
Que eu não preciso disso
Então aqui
Por que eu clonei
Esse repositório
Porque lembra
Nas aulas passadas
Que eu mostrei
Para vocês
Nas lives
Que
A gente
Criava
Hooks
E
Nós criávamos
Também
Skills
Agents
E esse
Esse
Repositório aqui
Que está de graça
Basta você
Acessar
Qualquer um
Pode acessar
Você
Já obtém
Skills
E hooks
Na medida certa
Para você
Iniciar seus projetos
De forma legal
E sem poluir
Com coisas
Que você não vai precisar
Então aqui
Só vou tirar
Esse readme
Também não precisa
E esse
Cloud
Plugin
Aqui
Está tudo certo
Ok
Settings também
Já com configuração
De segurança
Então
Agora
Que nós
Já
Já
Preenchemos
Eu vou novamente
Usar o Cloud
Init
Porque aí ele vai
Agora
Ler o projeto
Ele vai identificar
O que já existe
E
Com isso
Ele vai atualizar
O Cloud
MD
Com
As especificações
E depois
A gente vai
Utilizar um comando
Para ele começar
A desenvolver
O nosso
O nosso
MCP
Do zero
Ele vai criar
Sozinho
Praticamente
Então vou aguardar
Caso ele
Talvez algumas etapas
Eu vou precisar
Eu mesmo
Dar um comando
Mas ele vai avisar a gente
Então
Sem
Não tem problema
Com relação a isso
Então
Aqui vamos só
Aguardar ele
Gerar o Cloud
Ele está lendo os arquivos
Olha
Ele acessou
Settings
Acessou
Plugin
Ele vai acessar
Depois os arquivos
Do MCP
Do MCP
E com isso
Aqui
Nós poderemos
Então
Iniciar
O nosso projeto
Para a gente
Conseguir
Colocar ele online
A gente vai utilizar
A Verso
Que eu já falei
E
Eu vou fazer isso
De uma forma
Pelo próprio
Terminal aqui
Não vai precisar
Criar repositório
E tal
A única coisa
Que você precisa
Ter uma conta
Uma conta
Da Verso
Habilitada
Só para se você
Não faz ideia
Do que eu estou falando
É isso aqui
Verso.com
Beleza
Então aqui
É uma plataforma
Que inclusive
Eu uso bastante
Para MVP
Enfim
Que são
Ele está atualizando
Aqui
O Cloud MD
Com as
Especificações
Corretas
Então
Aqui você
Eu tenho vários projetos
Que estão rodando aqui
E é uma forma
Muito econômica
De você colocar
Seus projetos
Em produção
Então
É muito top
Eu recomendo
Lá no treinamento
Cloud Code Architect
Inclusive
Eu falo bastante dele
Ok
O Cloud já mudou
Essas não comitadas
Work Free
Barará
É porque ele está
Com o Git
Deixa eu
Fazer um
RM
Ponto git
Beleza
Tá
Agora foi
Agora apaguei
100%
O Git
Posso até
Fechar isso aqui
Como a gente
Já falou
Vou
Antes
Eu vou
Usar o comando
Exit
Para a gente sair
E depois
O comando
Cloud novamente
Para a gente voltar
Ele está em uma nova
Seleção
E agora
Deixa eu fazer de novo
Só para
Limpar a tela
Para não ficar um negócio
Vamos ficar um negócio
Sujo
Ok
Então a tela
Está limpinha
E agora
Eu vou falar
Para ele o seguinte
Cloud
Leia
Copiar aqui
Copy
Relative Path
E
Crie
Todos
Os arquivos
Do
Eu vou chamar
De
MCP
Local
Ou
MCP
Dev
Então agora
Vou utilizar o comando
Aqui
Ultra
Think
Está vendo
Ficou colorido
E vou
Alt
Tab
Plan
Mode
Isso vai fazer
O Cloud
Entrar no modo
De planejamento
E com isso
Ele vai me perguntar
Caso ele tenha alguma dúvida
E ele vai
Pensar e refletir
Mais sobre o que
Precisa ser feito
Então
Eu vou dar um enter
E vocês vão ver
Como que ele vai
Responder aqui
Para a gente
Enquanto isso
Eu vou acessar aqui
O site do
Da imersão
E vou jogar o link
Para vocês
Quem não comprou
O ingresso
Da imersão
Corre o risco
De perder
O acesso
De um primeiro lote
Que é
Um 4x7
Antes de voltar
A falar disso
Ele falou
Onde devo criar
O projeto
Então
Aqui
MCP
É isso aí
Então
Deixa eu ver
Aula
MCP
MCP
Ah não
Porque ele está
Ele está achando
Que eu estou em outro projeto
Mas é aqui mesmo
Sim
Instalar
E validar
Então além de criar os arquivos
Devo rodar em
PM install
Validar o servidor
Sobe
Sim
E pronto
Basicamente
Isso demora mais
Porém ele vai fazer
Tudo sozinho
Então
Agora o que ele vai fazer
Por isso que eu falo
Você não precisa ser programador
Você precisa saber
Ali
Comandar
As execuções
Então
Quando a gente
O que eu acabei de fazer
Ele vai criar o código
Ele vai instalar
As dependências
Que precisam
As bibliotecas
Ele vai
Subir
Gerar testes
Ele vai fazer tudo
E quando funcionar
Ele vai falar
Olha lá
Tá pronto
Funcionou
Então
Isso
É o que a gente tem hoje
Olha
Ele acabou de atualizar o plano
E ele pediu pra mim
Ele perguntou
Posso executar isso
No modo automático
Ou você quer ficar
Aprovando tudo
Não
Eu vou falar que eu quero
No modo automático
E vou deixar ele
Fazer
O que ele sabe de melhor
Que é
Implementar
E desenvolver o nosso projeto
Falando
Voltando aqui
Do
Falando da imersão
Dia 20
Se você
Enrolar muito
Você vai perder
O acesso
No primeiro lote
São vagas
Limitadas
Vai ser um webinar
Ao vivo
Eu vou tirar dúvida
Então
Existe uma limitação
Técnica
De quantidade
De pessoas
No webinar
Que a gente consegue
Colocar lá
Ainda mais
Dependendo da plataforma
Que a gente for utilizar
Provavelmente vai ser
Zoom
Ou vai ser
O Google Mini
Então
Como vai ser um processo
Passa a passo
Que eu vou tirar dúvida
Tudo ali
Ao vivo
Mostrar
E a galera
Vai fazer junto comigo
Existe uma métrica
Existe um limite
Que nós colocamos
Para que a gente consiga
Fazer um evento bom
E dentro de 5 horas
Que o evento vai começar
A 1 da tarde
E vai até as 18
Então são 5 horas ali
Acabou
Então se ficar muita gente
Além do que a gente planejou
A gente não vai conseguir
Fazer tudo
Dentro desse tempo
Então existe um cronograma
E não é papo de vendedor
Existe um cronograma
Existe um porquê
Que a gente definiu esse número
Para que a gente consiga fazer
Tudo passo a passo
Com todo mundo acompanhando
E conseguir gerar
Sua própria agência
E não só na sua máquina
Ela vai estar online
Qualquer pessoa
Vai poder acessar
E ver
E fazer funcionar
De qualquer lugar
Do celular
De qualquer lugar
Então
Novamente
Adquira
Agora
A imersão
Para você
Não ficar de fora
Se você
Enrolar muito
Pode ser que amanhã
Já esteja
O preço
Do segundo lote
Que é
De R$4,97
Beleza?
E se você
Adquirir
Você ganha acesso
As gravações
De todas as lives
Que eu estou fazendo
Durante essa semana
E a próxima
Que também
Vai ter
Então
Fica a dica aí
Garanta agora
E não perca tempo
Quanto ele está gerando aqui
Deixa eu ver
A gente pode
Fazer aqui
De bacana
Se alguém tiver
Alguma dúvida
Pode mandar aí
Também
Por isso
Deixa eu ver aqui
Um
Autorizar aqui
Um projeto
Ele acabou
De instalar aqui
32 pacotes
No nosso projeto
De instalar aqui no nosso projeto
De instalar aqui no nosso projeto
E aí
Se você é dev e não utiliza o Cloud Code, ou seria quase impossível,
mas se você ainda não utiliza, você está com certeza perdendo tempo.
Por exemplo, enquanto eu estou fazendo a live com vocês, eu estou fazendo um outro projeto aqui,
eu estou... tudo isso aqui são projetos, simultaneamente.
E você só vai dando o comando para a IA fazer o que você quer que ela faça.
Então, você de fato está deixando de ganhar muito dinheiro com isso.
Enquanto a gente falava, eu pedi para a IA atualizar o Ultron.
Então, agora é possível ver os resultados das campanhas.
São campanhas que estão ativas, você consegue ver ali também visualmente.
Então, vamos ver, ele concluiu aqui.
Pronto, projeto está criado, instalado, validado e funcionando.
Ok, zero vulnerabilidades.
Para conectar ao Cloud Code, o comando com caminho real é...
Porém, eu quero...
Eu vou falar para ele que eu quero testar...
Eu quero testar no MCP Inspector.
Que é uma ferramenta oficial da Antropic.
Vou falar para ele, ó...
Quero testar no MCP Inspector como faço.
E vou aguardar ele falar aqui para a gente.
Então, ele falou, ó...
O direto...
Terminal separado, Spec.
Então, eu vou fazer exatamente...
Eu vou fechar aqui, porque provavelmente vai abrir automático.
Então, vamos lá.
Aqui...
Vou entrar nesse diretório que ele falou.
WSL.
Control V.
E aqui eu vou usar o comando para abrir o nosso Inspector.
Ele vai pedir autorização.
Enter.
Ele falou que ele vai subir um servidor local.
E ele abriu para a gente aqui o nosso...
O nosso já colocou o...
Aqui é do...
Isso aqui, na verdade, estava salvo.
Então, o que eu vou fazer agora?
Eu vou pegar...
Ele já gerou aqui o IRL.
E o que eu preciso fazer...
Deixa eu pegar aqui...
Para pôr em...
Você tem que pegar...
Aqui é o IRL.
Eu achei que era o nome tec, mas não é.
Então, o IRL está falando que não precisa.
Mas vamos ver.
Se não me engano, eu precisava sim.
Vou tirar isso aqui.
Vamos lá, tentar um Connect, como eu falei.
Ele...
Ah, está em Studio.
Foi mal.
Eu, meu.
Ele estava certo.
É que eu tinha testado aqui nesse formato, que é o formato para a gente testar no em produção.
Então, é Studio.
Acho que agora vai.
Deixa eu dar um F5.
TS Index.
Deixa eu ver se precisa só editar aqui.
Conectou.
Demorou uma penca, mas conectou.
List Tools.
Quando a gente clica aqui, aparecem as tools que foram configuradas, que a gente acabou de criar.
Aqui, eu vou fazer o seguinte.
Banner ANSI.
Eu vou falar para ele gerar para a gente a palavra Cloud Code Architect.
E vou clicar aqui em Run Tool.
Ele funcionou, só que está meio esquisito, porque a tela estava coisa...
Agora, beleza.
Aparece aqui.
Não sei se está mostrando para vocês.
Acho que está.
Então, ele gerou para a gente.
E agora, eu vou pedir para ele gerar o...
Aliás, eu vou pedir...
Eu quero saber quanto está o dólar e o dólar e o bitcoin.
Então, aqui eu vou gerar a tool novamente.
Apareceu aqui.
Dia 10 às 19h09.
O dólar está 5h19.
E o bitcoin está 300.018, barará.
Então, beleza.
Funcionou.
Tem também a outra que a gente...
Do QR Code, que aqui eu tenho que pôr uma URL que eu já tinha mostrado para vocês lá no outro.
Deixa eu só dar uma diminuída aqui.
Para pegar aqui, que eu acho que ele mostrou.
Aqui, Bruno.
Aqui, texto.
E run tool gerou o nosso QR Code.
Então, o nosso MCP está funcionando.
Agora, está funcionando só na nossa máquina.
Na verdade, nem na nossa máquina ainda.
Porque a gente não rodou o cloud.
O que a gente precisa fazer depois, para testar localmente, é instalar no nosso cloud.
Para isso, nós vamos utilizar o comando.
Aqui, ele tinha...
Deixa eu ver.
Observação.
Saiu do código.
Então, para a gente instalar ele, é isso aqui.
Cloud MCP.
Aqui.
Certo?
Então, eu vou sair aqui.
Vou dar um CTRL C.
Clear.
Vou usar esse comando.
Cloud MCP.
Talvez eu tenha que acessar o diretório lá do MCP Dev.
Mas, então, provavelmente eu vi o que aconteceu.
Local String.
Acho que foi.
Vamos ver aqui.
Cloud.
Barra MCP.
Ops.
Barra MCP.
Aqui tem o MCP Dev.
Está instalado.
O MCP Prod, que é o que eu instalei, que é o real, que eu já tinha criado.
Está lá no servidor.
E aqui o MCP Dev, que a gente acabou de configurar.
Então, ele está instalado.
Eu vou falar para ele aqui.
Lembra que a gente falou?
Você precisa colocar as descrições corretas.
Então, o Cloud decide quando que ele deve ativar o MCP ou não.
Então, aqui eu vou falar.
Cloud, eu quero...
Deixa eu ver se a gente pegar aqui e aproveitar que já estamos aqui com a URL.
Cloud, quero que gere um QR Code para o link.
Então, eu não pedi para ele usar o MCP.
Só que ele vai ver que o MCP existe.
Vou usar a tool QR Code do servidor MCP Demo Prod para gerar o QR Code.
Deixa eu deixar a galera aqui me ouvindo, senão, sei lá.
A galera que está no Instagram, eu estou fazendo uma live no YouTube e compartilha na minha tela.
Então, se você quiser ver o que eu estou fazendo, clica no botão aí.
Ok.
Gerou.
Está aqui o nosso QR Code.
Então, o nosso MCP está zero bala.
Está funcionando.
Agora, eu vou usar o comando clear, que ele dá uma limpada no histórico.
E eu vou fazer o seguinte.
A gente instalou o nosso MCP, só que local.
Agora, a gente quer enviar para a versão, para a Vercel, enfim.
Que é o MCP onde a gente vai colocar que qualquer pessoa vai poder instalar.
Inclusive, se você estiver utilizando o Cloud, você vai poder instalar exatamente agora e testar o que eu estou mostrando.
Então, o que eu vou fazer aqui é, eu vou falar, Cloud, instalamos o MCP Dev.
Agora, quero que implemente o MCP Server, que está aqui.
Vou pegar aqui o guia, ou, perdão, o MCP Server, só que o MCP Prod.
Use o spec.
Vou utilizar o ultra-think para ele pensar mais e plan-mode, igual a gente fez.
E aí, agora que ele já tinha, e agora que ele já criou o nosso MCP local de desenvolvimento,
agora ele vai criar o de produção, que é o que a gente vai enviar, de fato, lá para a Vercel.
Ou Vercel, enfim.
Então, vamos só aguardar, ele vai ler o guia, está lendo.
E prestem atenção aqui, está vendo que tem o MCP Dev?
Ele vai criar um diretório novo e vai salvar os arquivos que são diferentes,
porque na Vercel a configuração precisa ser diferente de local.
Então, se você tentar enviar o MCP Dev lá para a Vercel, não vai funcionar,
porque a Vercel tem características específicas.
Ele está verificando aqui, ele identificou que já existe o MCP da versão instalado.
verificou que não existe um projeto configurado.
Ele está fazendo uma sondagem, ele está analisando o que já existe do nosso projeto
e também o que já existe configurado, para que ele saiba exatamente qual o melhor caminho para ele seguir.
Vamos ver se aqui deu uma atualizada.
Vamos ver se aqui deu uma atualizada.
Ainda não.
Enquanto isso, vou reduzir aqui, vou ver aqui o que está com o projeto, como é que está aqui.
Olha, ele já gerou o plano.
Dessa vez ele nem perguntou, porque já estava muito claro o que ele tinha que fazer.
E vou aprovar aqui o plano que ele criou.
O correto é você ler o que ele está falando, para você ver se faz sentido.
Mas como eu já criei o spec e eu já tinha criado esse projeto antes, então eu sei que ele vai fazer exatamente o que eu tinha programado já.
Então, aqui...
O servidor está off.
Esse é de outro projeto, não tem nada a ver com o que a gente está fazendo aqui, tá?
E aí, Ronan, não sei se você está vendo.
Ronan, você está na live aí?
Tá, se você conseguir ver o que eu estou mostrando aqui, ó.
Vou carregar de novo para ter animação.
CCAF, preparação.
Se a pessoa clicar aqui, vai lá para o grupo de espera.
As animações, landing page.
As informações, parará.
Está ficando boa agora a página, hein?
Mandar aqui no grupo.
Então, ele está, enquanto eu estou fazendo minhas outras coisas aqui, fora do escopo não mexer, não rodar, já feito, sem repo git novo, commits, a menos que o zero pass.
Então, ele vai, ele está gerando aqui o nosso projeto.
Depois, a gente vai enviar ele lá para a Vercel e pronto, qualquer pessoa vai poder utilizar, simples assim.
E aí, talvez você esteja pensando, pô, mas que raio que é isso?
Por que que serve?
Por que que eu faria isso para alguém utilizar?
Tem gente que ganha dinheiro com isso.
Você constrói um MCP e nesse MCP você coloca uma autentificação, onde só vai conseguir utilizar o MCP se a pessoa tiver cada autenticada, né?
Então, para isso ela tem que fazer um cadastro, ela tem que adquirir um plano e tudo e tal.
E, com isso, ela, depois que ela adquire o plano, aí sim ela consegue usar o MCP.
Quem faz isso?
Supa Base.
Todas as empresas de tecnologia têm uma versão de MCP.
Só que, para utilizar, a pessoa obrigatoriamente tem que, a pessoa obrigatoriamente tem que adquirir o produto.
Então, pensa no MCP aí, top, que você pode gerar.
Por exemplo, um MCP bom, que provavelmente existe, mas você pode criar aí e começar a anunciar tráfego, fazer um micro SaaS disso.
Você cria um MCP que pega vídeo lá do YouTube e transcreve e gera um resumo.
Cara, é simples de fazer e você coloca isso dentro de um plano que a pessoa tem que pagar, sei lá, nove dólares por...
Você cria para soltar no mundo, vai que viraliza e você, pô, da noite para o dia você começa a faturar dinheiro
e apenas com essa função que é disponível para todos os usuários que usam o cloud.
Você coloca lá no roda, começa a rodar anúncios e tal.
Então, tem muita gente que ganha dinheiro com isso e muitas empresas criam seus próprios MCPs
para que os próprios funcionários tenham acesso.
E aí você pode colocar API, você pode colocar informações de pedido de usuário, estoque.
Imagina que você tem lá, sei lá, se você é dropshipper.
Eu não sei se a Shopify tem, mas digamos, você provavelmente deve ter agora.
Então, você instala lá o MCP e o cloud AI tem acesso em tempo real ao seu estoque.
Então, tem muitas aplicações práticas do MCP que as empresas utilizam e que todo mundo pode utilizar.
Não é algo de outro mundo.
Basta você simplesmente ter o método certo para você conseguir criar o seu próprio MCP
e aí começar a ganhar dinheiro com isso.
Esse MCP que eu estou criando aqui, ele é básico.
Ele é só para a gente testar a funcionalidade.
Lá no Cloud Code Architect, você, e inclusive essas aulas serão adicionadas agora,
você consegue, além de dominar todos os conceitos, cloud, cloud MD, skills, agents, hooks, scripts lá personalizados,
tudo que envolve programação e desenvolvimento de projeto.
Eu falo também de arquitetura de software, que é a minha pós-graduação,
que eu trabalho com isso há anos, já há 10 anos quase.
Então, quem entra lá no Cloud Code Architect, que as vagas também vão abrir nesse mês,
você consegue ter acesso a tudo isso.
E, inclusive, tem cinco projetos práticos que eu já coloquei lá e que em breve eu vou adicionar mais.
O próximo agora, que eu até falei hoje com um aluno lá,
é o projeto de criação de posts em carrossel que eu utilizo todos os dias lá no meu Instagram.
Então, se você me segue, você já viu lá os posts.
Aquilo é gerado por IA, 100%.
Então, de forma programática.
Então, todo dia eu já sei qual post que vai gerar e eu pego aquele post e só posto.
Bruno, dá para postar diretamente lá no Facebook e Instagram?
Sim, porém é um pouco mais difícil.
Você tem que usar API oficial ou alguma gambiarra que pode te dar algum bloqueio.
Então, não recomendo, pelo menos por enquanto.
Então, vamos lá. O que aconteceu?
O folder criado, seis minutos, são agora as dependências.
Então, ele está continuando aqui o desenvolvimento.
E já já a gente vai concluir e teremos o nosso MCP disponível para qualquer pessoa utilizar.
Então, vamos aguardar ele concluir.
Deixa eu ver aqui outros projetos.
Deixa eu ver aqui outros projetos.
Deixa eu ver aqui.
Deixa eu ver uma parada aqui, fazer um login.
Ainda não atualizou.
Ainda não atualizou.
Deixa eu ver aqui.
Obrigado.
Agora está aqui.
Bom, isso aqui eu ainda estou desenvolvendo.
Vamos, deixa eu testar.
Ultron, está me ouvindo aí?
Acho que esse processo aqui é diferente, não é?
Alô, você está me ouvindo aí?
Ultron, está me ouvindo?
Estou aqui, pode falar.
Sou o Ultron, seu parceiro de estudo para a certificação CCAF da Anthropic.
Me diz, quer revisar algum domínio, praticar questões ou tem uma dúvida específica?
Agora, eu preciso ver o negócio, pressione para falar.
O negócio está esquisito aqui, o negócio das mãos livres.
Alô?
É, está errado o negócio das mãos livres.
Então, já já.
Isso aqui não tem nada a ver com vocês, tá?
Eu estou só testando aqui.
E aí, eu vou fazer o negócio das mãos livres.
Então, eu vou fazer o negócio das mãos livres.
Então, eu vou fazer o negócio das mãos livres.
Eu vou fazer o negócio das mãos livres.
Eu vou fazer o negócio das mãos livres.
Eu vou fazer o negócio das mãos livres.
Eu vou fazer o negócio das mãos livres.
Eu vou fazer o negócio das mãos livres.
Eu vou fazer o negócio das mãos livres.
Eu vou fazer o negócio das mãos livres.
Eu vou fazer o negócio das mãos livres.
Eu vou fazer o negócio das mãos livres.
Eu vou fazer o negócio das mãos livres.
Eu vou fazer o negócio das mãos livres.
Eu vou fazer o negócio das mãos livres.
Eu vou fazer o negócio das mãos livres.
Eu vou fazer o negócio das mãos livres.
Eu vou fazer o negócio das mãos livres.
Eu vou fazer o negócio das mãos livres.
Eu vou fazer o negócio das mãos livres.
Eu vou fazer o negócio das mãos livres.
Eu vou fazer o negócio das mãos livres.
Eu vou fazer o negócio das mãos livres.
Eu vou fazer o negócio das mãos livres.
Eu vou fazer o negócio das mãos livres.
Eu vou fazer o negócio das mãos livres.
Eu vou fazer o negócio das mãos livres.
Eu vou fazer o negócio das mãos livres.
Eu vou fazer o negócio das mãos livres.
Eu vou fazer o negócio das mãos livres.
Eu vou fazer o negócio das mãos livres.
Eu vou fazer o negócio das mãos livres.
Eu vou fazer o negócio das mãos livres.
Eu vou fazer o negócio das mãos livres.
Eu vou fazer o negócio das mãos livres.
Eu vou fazer o negócio das mãos livres.
Eu vou fazer o negócio das mãos livres.
Eu vou fazer o negócio das mãos livres.
Eu vou fazer o negócio das mãos livres.
Eu vou fazer o negócio das mãos livres.
Eu vou fazer o negócio das mãos livres.
Eu vou fazer o negócio das mãos livres.
Eu vou fazer o negócio das mãos livres.
Eu vou fazer o negócio das mãos livres.
Eu vou fazer o negócio das mãos livres.
Eu vou fazer o negócio das mãos livres.
Eu vou fazer o negócio das mãos livres.
Eu vou fazer o negócio das mãos livres.
Eu vou fazer o negócio das mãos livres.
Eu vou fazer o negócio das mãos livres.
Eu vou fazer o negócio das mãos livres.
Eu vou fazer o negócio das mãos livres.
Eu vou fazer o negócio das mãos livres.
Eu vou fazer o negócio das mãos livres.
Eu vou fazer o negócio das mãos livres.
Eu vou fazer o negócio das mãos livres.
Eu vou fazer o negócio das mãos livres.
Eu vou fazer o negócio das mãos livres.
Eu vou fazer o negócio das mãos livres.
Eu vou fazer o negócio das mãos livres.
Eu vou fazer o negócio das mãos livres.
Eu vou fazer o negócio das mãos livres.
Eu vou fazer o negócio das mãos livres.
Eu vou fazer o negócio das mãos livres.
Eu vou fazer o negócio das mãos livres.
Eu vou fazer o negócio das mãos livres.
Eu vou fazer o negócio das mãos livres.
Eu vou fazer o negócio das mãos livres.
Eu vou fazer o negócio das mãos livres.
Eu vou fazer o negócio das mãos livres.
Eu vou fazer o negócio das mãos livres.
Eu vou fazer o negócio das mãos livres.
Eu vou fazer o negócio das mãos livres.
Eu vou fazer o negócio das mãos livres.
Eu vou fazer o negócio das mãos livres.
Eu vou fazer o negócio das mãos livres.
Eu vou fazer o negócio das mãos livres.
Eu vou fazer o negócio das mãos livres.
Eu vou fazer o negócio das mãos livres.
Eu passei na prova do CCAF, que é a prova de Cloud Certificate Architect,
que é a única credencial, é o único...
Como a gente fala isso, meu Deus?
A única certificação que a Anthropic disponibiliza.
É oficial, é a única.
Então...
E, além disso, a minha empresa faz parte do Cloud Partner Network.
Então, a partir disso, estou desenvolvendo uma plataforma
que vai ser focada em treinar brasileiros e capacitar esses brasileiros
a obterem a certificação do CCAF,
que é uma certificação que é extremamente valorizada
pelo mercado de desenvolvimento, de consultoria
e todo tipo que você pode imaginar.
Então, essa plataforma já já vai ser lançada.
E, além disso, vai ter comunidade.
Então, comunidade de pessoas ali que querem todo mundo se ajudar
para passar no CCAF.
Mentoria semanal em grupo.
Então, tudo isso focando especificamente
para quem quer passar na prova do CCAF.
Bruno, eu não sei nada de Cloud Code.
Eu posso me inscrever?
Pode, deve.
O lance é que você vai demorar um pouco mais, né?
Você vai...
Mas você já vai estar muito bem assessorado
para você conseguir
identificar quais temas que você tem que estudar.
Por exemplo, aqui tem a trilha, bonitinho.
E você vai ter acesso a alguém que passou, de fato, na prova.
Então, tem outras empresas, outras pessoas vendendo preparação para o CCAF
e nenhuma delas passou na prova.
Então, vai de cada um aí querer arriscar, né?
Então, no caso, eu de fato passei.
Você...
Para você saber se é verdade, você pode acessar o...
Deixa eu pegar o meu LinkedIn aqui.
O...
Como é que fala?
Alguém...
Tem gente falsificando também.
Mas a forma mais segura é você acessar...
Pegar o certificado da pessoa e esse certificado...
Quer ver?
Onde é que tá esse treco?
Pegar aqui...
Você...
Aqui...
Você clica e ele tem que abrir o certificado digital da Antropic, tá vendo?
Isso aqui é da própria Antropic, que é a Skilljar,
que é a plataforma que eles utilizam.
E a partir daqui você consegue ver a minha credencial, o meu certificado original.
Então, cuidado para não ser enganado.
Que malandro tem de sempre aí.
Então, vamos ver o que aconteceu aqui.
MCP Prod implementado, deployado, validado em produção.
Ele fez tudo para a gente.
Não sei se vocês se ligaram.
Talvez eu deveria ter feito um processo...
Na próxima eu faço um processo demorado na unha e depois eu faço ele fazendo o que ele faz sozinho.
Tudo para a gente.
Então, aqui...
O MCP já tá conectado.
Tudo ele se...
Por que ele fez tudo sozinho?
Porque eu já tinha conectado o MCP da própria Versa.
Que, como eu falei, facilita a nossa vida.
Então, esse projeto...
E aquele outro que eu já coloquei...
Ah, por exemplo...
Como é que você aí faz para instalar na sua casa e testar se está funcionando?
"Cloud, como eu instalo esse MCP em outro computador/cloudcode?"
Ele vai gerar para a gente o comandinho.
E eu vou colar aí para quem quiser depois testar.
Então, o MCP/prod na Versa...
Parará, tarará...
Então, outros clientes...
Mesmo URL serve para todos.
A diferença...
Parará...
Cadê o URL aqui?
Deixa eu ver...
Deve aparecer...
Deixa eu ver se ele...
Deixa eu ver...
Caminho...
Tarará...
Aqui...
Cola...
Que era o odprod mesmo.
Ah, ele tinha adicionado aqui.
Eu viajei.
Então...
Ó, você pega esse comando aqui.
Eu vou colocar lá na aula também, para quem adquiriu.
Vou colocar aqui no chat.
E aqui tem um bar que é pronto.
Então...
Quem mandei aí, ó...
Quem quiser, usa esse comando e você pode instalar o MCP que eu acabei de criar.
E qualquer pessoa pode fazer isso e começar a distribuir suas soluções.
Você pode ganhar nome de mercado, porque você está criando soluções para a comunidade.
Seu repositório fica famoso.
E você pode ganhar dinheiro com isso.
Ou...
Igual eu falei.
Igual o Supabase e outras empresas fazem.
Você gera uma assinatura.
Ou cria um mini SaaS lá.
E com isso, você cobre assinatura mensal para a pessoa ter acesso ao seu MCP.
E a...
Como que você...
Ah, mas beleza.
A pessoa compra uma vez e depois ela não precisa mais pagar?
Não.
Você simplesmente usa o cloud para implementar um sistema de autentificação
que confere no banco de dados se aquele usuário está em dia com a mensalidade.
Se ele estiver em dia, o MCP funciona.
Se não, ele retorna um erro e o cloud avisa.
Você precisa pagar o boleto.
E aí o cara paga para continuar poder utilizando.
Então, você consegue transformar isso em um negócio.
E...
É isso, galera.
Então, hoje nós criamos do zero um MCP.
Tá?
Então, se você não sabia o que é um MCP agora, você não só sabe, na aula de ontem
que a gente falou, como hoje você criou.
Eu mostrei como criar um MCP ao vivo.
Então, é isso.
Eu espero que vocês tenham gostado.
Vou encerrar a live por aqui.
É...
A gente pode se falar lá no grupo da comunidade, lá pelo Instagram.
Manda um e-mail para mim, tá aqui no meu YouTube.
E estou à disposição.
Fiquem com Deus e até a próxima.
