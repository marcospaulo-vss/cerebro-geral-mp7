---
tipo: transcricao-aula
curso: Claude Code Architect
especialista: Bruno Bracaioli
modulo: "03. Imersão AgêncIA - Gravações"
tag: "#F10"
message_id: 12
duracao_minutos: 93.0
tamanho_mb: 1515.25
atualizado: 2026-10-19
---

# #F10 05. 06 26 Criando um MCP do Zero - Aquecimento Imersão Agênc[IA] -012

- **Curso:** [[cursos/claude-code-architect-bracaioli/CURSO|Claude Code Architect (Bruno Bracaioli)]]
- **Módulo:** `03. Imersão AgêncIA - Gravações`
- **Duração:** `93.0 min` | **Tamanho do Arquivo Original:** `1515.25 MB`
- **Cérebro de Referência:** [[cerebros_referencias/Bruno_Bracaioli/PERFIL_E_FRAMEWORKS|Dossiê Bruno Bracaioli]]
- **Voltar ao Índice:** [[cursos/claude-code-architect-bracaioli/00_INDICE_CLAUDE_CODE_ARCHITECT|Índice de Aulas]]

---

## ⏱️ Transcrição Detalhada com Carimbos de Tempo

[00:00 - 00:29] vou colocar para gravar aqui. Então galera, vamos iniciar agora a nossa live e hoje falaremos sobre como ser um Meta Tech Provider, além de resumir diversos conteúdos que nós vimos durante a semana. Hoje nós vamos, eu vou mostrar para vocês como criar um MCP que é integrado ao Meta Ads para que a gente possa realizar ações avançadas. Por que que a gente vai falar, Bruno, a gente não pode usar direto o MCP?
[00:30 - 00:59] da Meta Ads. O MCP atualmente permite uma porcentagem limitada de ações. Por exemplo, digamos que você queira que o Cloud analise um funil de vendas das suas campanhas. Então você vai querer que o Cloud analise visualização de conteúdo ou visualização de página, ADD to cart, begin checkout, push-raise. Porém, o MCP da Meta, ele não permite, ele não oferece esses eventos para o Cloud
[00:59 - 01:29] de analisar. Isso é um problema da capacidade do MCP. Então eu vou criar aqui para vocês ao vivo, mostrar a criação de como fazer exatamente isso, essa configuração do MCP da Meta, um MCP personalizado que é integrado à Meta de forma que a gente consiga então obter essas informações. É um processo que não
[01:29 - 01:51] não é tão simples, não é tão simples, mas a gente vai falar, eu vou mostrar o passo a passo e a ideia é que depois vocês consigam replicar esse conteúdo que eu vou mostrar, né? Que eu vou mostrar para vocês como fazer e através disso vocês podem expandir para qualquer outro, para qualquer outro,
[01:51 - 02:01] outro objetivo que vocês queiram, né? Outro objetivo que vocês queiram, né? Qualquer outra coisa que vocês queiram aqui na Meta. Então, vamos lá. Primeiramente, o que é um Meta Tech Provider?
[02:01 - 02:14] O Meta Tech Provider é uma credencial que a Meta disponibiliza para desenvolvedores, empresas, pessoas que queiram desenvolver soluções com a Meta de forma oficial.
[02:15 - 02:34] Para isso, você precisa passar por algumas etapas, né? Desde a criação do app, ter uma conta desenvolvedora e tudo, e a Meta vai analisar se o seu, se o seu app está em conformidade com as políticas da Meta antes de então te autorizar.
[02:34 - 02:48] Com isso, a Meta vai permitir que a sua solução, ela possa agir em nome de outros usuários. Então, eu sou o Bruno, eu vou conectar aqui as coisas e vou conseguir ver minhas campanhas.
[02:48 - 03:00] Se qualquer outra pessoa quiser conectar a BM dela, que é a Business Manager, né? Que é a conta de anúncios, e ela usar o MCP para verificar as contas dela através do meu MCP,
[03:00 - 03:07] ela, para isso, ela vai precisar logar a conta dela no meu MCP, no fluxo de autentificação.
[03:07 - 03:17] E, com isso, para que o meu aplicativo possa fazer isso, eu preciso da autorização especial da Meta, de Meta Tech Provider.
[03:17 - 03:28] Então, resumindo, é para isso que serve, para a gente conseguir realizar ações para outros usuários em nome do nosso, aqui do nosso, da nossa aplicação.
[03:28 - 03:41] Então, vamos lá. Eu vou criar do zero aqui um app, tá? Porque eu vou expor credenciais, que a gente vai utilizar, e depois eu vou apagar o app claramente, para não ter problema.
[03:41 - 03:45] Então, a primeira coisa que a gente tem que fazer, na verdade, é criar uma conta de desenvolvedor.
[03:49 - 03:58] aqui, vou colocar aqui no criar conta de desenvolvedor, meta.
[04:01 - 04:03] Inscrição, desenvolvedor, vamos ver se é esse aqui.
[04:06 - 04:07] Aqui, registration.
[04:11 - 04:19] Meus apps, acho que o meu, por já ser registrado, não vai aparecer, justamente por eu já ter esse registro.
[04:19 - 04:20] Mas, você pode
[04:20 - 04:24] fuçar aqui, enquanto estiver conectado a conta, acesse.
[04:25 - 04:26] Concorde com os termos.
[04:27 - 04:28] É isso mesmo. Então, você vai acessar esse link,
[04:29 - 04:31] tá? Ou, fazer igual eu fiz no YouTube,
[04:32 - 04:33] acessar,
[04:33 - 04:35] e aí, você vai criar a sua conta.
[04:35 - 04:36] Deixa eu ver se é esse aqui também.
[04:37 - 04:38] Esse aqui, ó.
[04:39 - 04:39] Então, aqui, beleza.
[04:39 - 04:42] Aqui é uma conta da meta, verificação, parará.
[04:42 - 04:42] Você vai criar.
[04:43 - 04:44] Depois que você criar,
[04:45 - 04:47] você vai ser direcionado para uma tela parecida com essa,
[04:48 - 04:48] tá?
[04:48 - 04:49] Que vai mostrar as tecnologias, tudo.
[04:50 - 04:52] Você vai clicar aqui, então, em meus apps.
[04:53 - 04:55] Aqui, se for uma conta recente de vocês,
[04:55 - 04:57] não vai mostrar nenhum app, né?
[04:57 - 04:58] Um que você acabou de criar.
[04:58 - 05:00] O meu vai mostrar todos aí que eu já tenho.
[05:02 - 05:03] Fechar aqui,
[05:03 - 05:05] para ficar limpa a nossa tela.
[05:07 - 05:07] E, ok.
[05:08 - 05:10] Agora, eu vou criar um novo aplicativo.
[05:15 - 05:16] E, com isso,
[05:17 - 05:18] vou colocar o nome da...
[05:18 - 05:18] Aqui, eu vou colocar
[05:18 - 05:20] meta.
[05:23 - 05:25] meta...
[05:25 - 05:26] Não, não pode colocar meta, desculpa.
[05:26 - 05:28] Aqui, eu vou colocar, então,
[05:28 - 05:28] mcp
[05:28 - 05:32] ads
[05:32 - 05:35] b2tech,
[05:35 - 05:35] nome da minha empresa.
[05:37 - 05:39] Aqui, eu vou colocar o e-mail
[05:39 - 05:41] bruna.
[05:41 - 05:42] arroba
[05:42 - 05:46] b2tech.io
[05:46 - 05:47] Avançar.
[05:48 - 05:49] Caso de uso,
[05:50 - 05:51] eu quero que seja
[05:51 - 05:52] gerenciar anúncios
[05:52 - 05:53] com a API de marketing.
[05:54 - 05:55] Gerenciar anúncios
[05:55 - 05:55] app,
[05:55 - 05:57] gerador de apps.
[05:57 - 05:58] Com o gerador aqui,
[05:58 - 05:58] gerenciar...
[05:58 - 06:00] Criar e gerenciar
[06:00 - 06:01] anúncios de apps.
[06:01 - 06:02] Não, não quero de app.
[06:02 - 06:03] Vai ser só esse por enquanto.
[06:03 - 06:04] Então, avançar.
[06:05 - 06:06] E aqui, eu vou selecionar
[06:06 - 06:07] qual ABM
[06:07 - 06:08] que eu quero utilizar.
[06:09 - 06:10] Vou pegar só essa aqui.
[06:12 - 06:12] Aqui,
[06:13 - 06:14] está tudo certo.
[06:14 - 06:14] Avançar.
[06:15 - 06:16] A sua...
[06:16 - 06:16] Ah, uma coisa.
[06:16 - 06:17] A sua ABM,
[06:18 - 06:19] ela precisa ser verificada.
[06:19 - 06:20] Não pode ser qualquer ABM.
[06:20 - 06:21] verificada significa
[06:21 - 06:23] que você já
[06:23 - 06:24] mandou o comprovante
[06:24 - 06:25] da sua empresa.
[06:25 - 06:25] Enfim,
[06:26 - 06:27] ou no seu CPF.
[06:27 - 06:27] Eu não sei se pode,
[06:28 - 06:28] mas eu acho que sim.
[06:29 - 06:30] E criar aplicativo.
[06:31 - 06:32] Aí, eu vou colocar
[06:32 - 06:32] a minha senha aqui.
[06:44 - 06:45] Então, ele está criando...
[06:45 - 07:02] Então, ok.
[07:03 - 07:04] Criou a parte inicial
[07:04 - 07:05] do nosso app.
[07:05 - 07:06] Agora,
[07:06 - 07:08] já para a gente adiantar,
[07:08 - 07:09] eu preciso pegar
[07:09 - 07:10] algumas informações
[07:10 - 07:12] que são as informações
[07:12 - 07:13] de política
[07:13 - 07:14] de privacidade,
[07:14 - 07:15] termos de uso.
[07:15 - 07:16] Vou pegar aqui.
[07:17 - 07:18] Porque a gente
[07:18 - 07:19] precisa utilizar elas
[07:19 - 07:20] para...
[07:20 - 07:21] Aqui em configurações
[07:21 - 07:22] do app,
[07:22 - 07:23] em básico.
[07:25 - 07:26] Acho que minha cara
[07:26 - 07:27] está na frente, né?
[07:28 - 07:29] Deixa eu colocar
[07:29 - 07:31] meu rosto para cá.
[07:33 - 07:34] Então, eu cliquei aqui
[07:34 - 07:35] em básico.
[07:36 - 07:37] Aqui o envio...
[07:37 - 07:38] Está falando para a gente
[07:38 - 07:39] colocar aqui
[07:39 - 07:40] domínios do aplicativo.
[07:40 - 07:41] Vou colocar
[07:41 - 07:42] o meu da minha empresa.
[07:44 - 07:44] Privacidade,
[07:45 - 07:45] esse aqui,
[07:45 - 07:47] que eu acabei de copiar.
[07:50 - 07:51] E aqui,
[07:51 - 07:52] o URL dos termos de serviço.
[07:52 - 07:54] Pegar uma foto aqui qualquer.
[07:58 - 07:59] Eu tenho a foto do...
[08:01 - 08:02] Vou colocar aqui
[08:02 - 08:02] do meu logo mesmo.
[08:06 - 08:13] Então, vamos embora.
[08:13 - 08:15] Continuando aqui.
[08:15 - 08:16] Categoria.
[08:16 - 08:16] Vou colocar
[08:16 - 08:19] utilitários
[08:19 - 08:20] e produtividade.
[08:21 - 08:22] Aqui não vou colocar
[08:22 - 08:22] nada agora.
[08:23 - 08:24] Deixa eu ver
[08:24 - 08:25] se está tudo certo.
[08:25 - 08:26] Namespace,
[08:26 - 08:27] eu vou colocar aqui
[08:27 - 08:29] mcp
[08:29 - 08:33] mcp ads.
[08:36 - 08:37] Não pode ter...
[08:37 - 08:38] Não pode conter letras
[08:38 - 08:39] minús...
[08:39 - 08:39] Minúsculas?
[08:39 - 08:41] Não, só pode conter letras
[08:41 - 08:41] no meu formato.
[08:42 - 08:43] mcp
[08:43 - 08:47] ads.
[08:49 - 08:50] B2
[08:50 - 08:51] stack.
[08:53 - 08:54] Qual foi?
[08:54 - 08:55] Traços.
[08:55 - 08:55] Está certo.
[08:56 - 08:57] Só pode conter letras
[08:57 - 08:58] minúsculas.
[08:58 - 08:59] Ué, está certo, pô.
[08:59 - 09:00] Deixa eu ver se é a quantidade
[09:00 - 09:01] de caracteres.
[09:02 - 09:02] É.
[09:03 - 09:04] Então, vai ser só isso.
[09:04 - 09:05] Ok?
[09:05 - 09:06] salvar alterações.
[09:12 - 09:13] Qual foi?
[09:13 - 09:14] URL da política.
[09:15 - 09:16] Eu acho só que ele bugou,
[09:16 - 09:17] mas está tudo certo.
[09:18 - 09:18] Deixa eu ver de novo aqui.
[09:22 - 09:24] Ícone do aplicativo.
[09:26 - 09:29] Ícone da política de privacidade.
[09:29 - 09:30] Deixa eu ver se tem algum erro aqui.
[09:33 - 09:35] Facebook, né, galera?
[09:35 - 09:36] Sempre dá um bug.
[09:37 - 09:38] Deixa eu dar um F5
[09:38 - 09:39] para ver
[09:39 - 09:40] se ele já salvou
[09:40 - 09:42] e só está metendo louco.
[09:44 - 09:45] A princípio, ele já salvou
[09:45 - 09:46] e está tudo certo.
[09:49 - 09:50] É, está tudo certo.
[09:50 - 09:52] Era só o Facebook mesmo.
[09:52 - 09:53] E, beleza.
[09:53 - 09:55] Então, temos aqui as...
[09:55 - 09:58] Já pegamos, já fizemos essa parte inicial
[09:58 - 10:00] e agora a gente pode publicar o nosso app.
[10:00 - 10:02] Então, clicando aqui em publicar.
[10:03 - 10:05] Publicar significa que a gente vai conseguir utilizar ele
[10:05 - 10:08] para fazer ações externas.
[10:08 - 10:10] Então, deixa eu ver aqui no botão
[10:10 - 10:11] que não está aparecendo
[10:11 - 10:13] porque está meu rosto de novo.
[10:14 - 10:15] Deixa eu só fazer isso aqui.
[10:15 - 10:17] E aqui.
[10:20 - 10:21] Publicar.
[10:22 - 10:22] Certo?
[10:27 - 10:27] Ok.
[10:28 - 10:30] Agora, eu vou fazer o seguinte.
[10:30 - 10:31] Eu vou abrir o VS Code.
[10:31 - 10:32] Da última vez, a gente criou
[10:32 - 10:33] utilizando
[10:33 - 10:37] a gente criou
[10:37 - 10:38] utilizando
[10:38 - 10:39] o
[10:39 - 10:40] terminal
[10:40 - 10:41] e hoje nós vamos
[10:41 - 10:42] utilizar o VS Code
[10:42 - 10:43] porque é algo que a galera
[10:43 - 10:45] tem mais costume, né?
[10:46 - 10:47] Então,
[10:47 - 10:48] só minimizar para cá.
[10:55 - 10:56] Colocar aqui.
[10:58 - 10:59] O app foi publicado
[10:59 - 11:00] com sucesso.
[11:01 - 11:02] Então, vamos dividir a tela.
[11:03 - 11:05] Só para ficar de boa.
[11:06 - 11:07] Aqui.
[11:08 - 11:09] Eu vou
[11:09 - 11:10] abrir um folder.
[11:10 - 11:11] Vou criar um novo folder.
[11:13 - 11:14] Que é uma pasta.
[11:16 - 11:16] MCP
[11:16 - 11:18] MetaAds.
[11:19 - 11:20] Selecionar.
[11:21 - 11:22] E pronto.
[11:22 - 11:23] Deixa eu ver só como está aí.
[11:23 - 11:24] Beleza.
[11:24 - 11:25] Então, só vou diminuir aqui
[11:25 - 11:27] para garantir que vai mostrar tudo.
[11:28 - 11:28] Ok.
[11:29 - 11:29] Temos
[11:29 - 11:30] aqui
[11:30 - 11:31] o nosso projeto.
[11:32 - 11:32] Agora,
[11:33 - 11:33] eu posso
[11:33 - 11:35] pegar aqui
[11:35 - 11:37] o meu...
[11:37 - 11:38] Eu posso usar
[11:38 - 11:39] o Starter Pack
[11:39 - 11:40] para a gente
[11:40 - 11:41] utilizar
[11:41 - 11:43] ou eu posso
[11:43 - 11:44] começar do zero
[11:44 - 11:45] criando
[11:45 - 11:46] cada arquivo
[11:46 - 11:47] do jeito e tal.
[11:47 - 11:47] Mas eu vou
[11:47 - 11:49] utilizar
[11:49 - 11:51] o meu
[11:51 - 11:51] GitHub
[11:51 - 11:53] que é público
[11:53 - 11:54] para todo mundo
[11:54 - 11:54] utilizar.
[11:57 - 11:58] que é
[11:58 - 11:59] justamente
[11:59 - 12:00] para quando você
[12:00 - 12:01] está iniciando um projeto.
[12:01 - 12:02] Você não começar
[12:02 - 12:02] com o projeto
[12:02 - 12:03] pelado.
[12:03 - 12:03] Ele já vem
[12:03 - 12:04] com vários
[12:04 - 12:06] arquivos.
[12:06 - 12:07] Inclusive,
[12:07 - 12:07] eu mostrei
[12:07 - 12:09] na última live.
[12:10 - 12:11] Só pegar aqui
[12:11 - 12:12] o tutorial.
[12:12 - 12:12] Beleza.
[12:13 - 12:14] Git clone.
[12:14 - 12:14] Então,
[12:15 - 12:16] vou
[12:16 - 12:17] abrir aqui
[12:17 - 12:18] WSL
[12:18 - 12:19] que é
[12:19 - 12:21] o Windows
[12:21 - 12:22] for Linux
[12:22 - 12:24] e aqui
[12:24 - 12:25] eu vou
[12:25 - 12:26] utilizar
[12:26 - 12:26] esse comando
[12:26 - 12:27] git clone.
[12:27 - 12:28] Ele acabou
[12:28 - 12:28] de clonar.
[12:30 - 12:31] Agora,
[12:31 - 12:32] eu posso
[12:32 - 12:32] utilizar
[12:32 - 12:34] o seguinte
[12:34 - 12:34] comando.
[12:35 - 12:35] Vou ver se vocês
[12:35 - 12:36] estão me vendo aí.
[12:37 - 12:38] Vou utilizar
[12:38 - 12:39] o comando
[12:39 - 12:42] de copiar
[12:42 - 12:42] que é o
[12:42 - 12:43] CP.
[12:43 - 12:44] Eu vou
[12:44 - 12:45] já estou aqui
[12:45 - 12:45] então
[12:45 - 12:46] eu vou fazer o seguinte
[12:46 - 12:47] CP
[12:47 - 12:49] vou adentrar
[12:49 - 12:50] o
[12:50 - 12:51] Cloud
[12:51 - 12:51] Code
[12:51 - 12:52] Starter Pack
[12:52 - 12:53] ponto
[12:53 - 12:54] que é para pegar
[12:54 - 12:55] o que está dentro dele
[12:55 - 12:57] e vou jogar ele
[12:57 - 12:58] para esse caminho
[12:58 - 12:58] aqui.
[13:01 - 13:02] Ok?
[13:02 - 13:02] Então,
[13:02 - 13:03] eu vou pegar
[13:03 - 13:03] o conteúdo
[13:03 - 13:04] que está dentro
[13:04 - 13:05] do
[13:05 - 13:06] Starter Pack
[13:06 - 13:07] e vou jogar ele
[13:07 - 13:08] para dentro
[13:08 - 13:08] do nosso
[13:08 - 13:09] projeto.
[13:09 - 13:09] Deixa eu ver,
[13:10 - 13:10] faltou
[13:10 - 13:11] menos R.
[13:12 - 13:12] Vou colocar
[13:12 - 13:13] aqui
[13:13 - 13:15] menos R
[13:15 - 13:18] e pronto.
[13:18 - 13:19] Está aqui,
[13:19 - 13:19] certo?
[13:20 - 13:20] E agora
[13:20 - 13:20] eu posso
[13:20 - 13:21] apagar
[13:21 - 13:22] o
[13:22 - 13:23] Starter Pack
[13:23 - 13:24] porque a gente
[13:24 - 13:24] já copiou
[13:24 - 13:24] o conteúdo
[13:24 - 13:25] dele
[13:25 - 13:27] para dentro
[13:27 - 13:27] do nosso
[13:27 - 13:28] arquivo.
[13:28 - 13:29] Beleza,
[13:29 - 13:29] está bonitão
[13:29 - 13:29] agora.
[13:30 - 13:32] Já começamos
[13:32 - 13:32] com
[13:32 - 13:32] hooks,
[13:33 - 13:33] skills,
[13:34 - 13:35] settings,
[13:35 - 13:36] tudo configurado
[13:36 - 13:37] e isso
[13:37 - 13:37] está de graça.
[13:38 - 13:38] A única coisa
[13:38 - 13:38] que você tem
[13:38 - 13:39] que fazer
[13:39 - 13:39] é acessar
[13:39 - 13:40] esse link
[13:40 - 13:41] que eu vou
[13:41 - 13:42] jogar aí
[13:42 - 13:42] para quem quiser
[13:42 - 13:43] e não tiver.
[13:44 - 13:45] Eu já
[13:45 - 13:46] divulguei ele
[13:46 - 13:46] também
[13:46 - 13:47] lá no meu
[13:47 - 13:48] Instagram
[13:48 - 13:50] e basta
[13:50 - 13:51] você dar
[13:51 - 13:51] uma estrelinha
[13:51 - 13:52] aqui
[13:52 - 13:53] para ajudar
[13:53 - 13:54] e manter
[13:54 - 13:55] esse projeto
[13:55 - 13:55] gratuito.
[13:56 - 13:57] Ok?
[13:57 - 13:57] Então,
[13:57 - 13:57] beleza.
[13:58 - 13:58] Temos aqui
[13:58 - 13:59] já
[13:59 - 14:00] aqui temos
[14:00 - 14:00] algumas coisas
[14:00 - 14:01] que eu vou tirar
[14:01 - 14:01] porque
[14:01 - 14:03] as credenciais
[14:03 - 14:04] eu gosto
[14:04 - 14:04] de fazer
[14:04 - 14:05] a gestão.
[14:05 - 14:05] Então,
[14:06 - 14:06] aqui,
[14:06 - 14:07] permissão,
[14:07 - 14:07] ele consegue
[14:07 - 14:08] a permissão
[14:08 - 14:08] e eu vou
[14:08 - 14:09] retirar
[14:09 - 14:10] esse
[14:10 - 14:11] read aqui
[14:11 - 14:12] que é
[14:12 - 14:13] que impede
[14:13 - 14:13] ele de
[14:13 - 14:14] acessar
[14:14 - 14:14] o meu
[14:14 - 14:14] arquivo
[14:14 - 14:15] de credenciais
[14:15 - 14:15] porque
[14:15 - 14:16] eu quero
[14:16 - 14:16] que ele
[14:16 - 14:17] acesse
[14:17 - 14:18] nesse caso.
[14:19 - 14:19] Então,
[14:19 - 14:20] aqui,
[14:20 - 14:20] porque
[14:20 - 14:21] eu
[14:21 - 14:23] decidi
[14:23 - 14:23] que para mim
[14:23 - 14:24] nesse caso
[14:24 - 14:24] vai
[14:24 - 14:25] fazer sentido.
[14:26 - 14:26] Então,
[14:27 - 14:27] ok,
[14:27 - 14:27] apaguei
[14:27 - 14:28] aqui
[14:28 - 14:29] as opções
[14:29 - 14:31] que bloqueiam
[14:31 - 14:31] ele
[14:31 - 14:33] de conseguir
[14:33 - 14:34] acessar
[14:34 - 14:36] o meu
[14:36 - 14:37] projeto.
[14:38 - 14:39] Ok,
[14:39 - 14:39] deixa eu ver,
[14:39 - 14:39] Cloud,
[14:39 - 14:40] disable,
[14:40 - 14:41] não sem esse
[14:41 - 14:41] tráfego,
[14:41 - 14:42] posso tirar
[14:42 - 14:42] esse aqui
[14:42 - 14:42] também,
[14:42 - 14:43] não quero
[14:43 - 14:44] nesse caso.
[14:45 - 14:46] E aqui
[14:46 - 14:47] os hooks,
[14:47 - 14:48] está tudo
[14:48 - 14:48] certinho,
[14:49 - 14:49] enable
[14:49 - 14:51] all,
[14:52 - 14:53] aqui eu vou
[14:53 - 14:53] colocar
[14:53 - 14:56] true,
[14:56 - 14:58] então eu estou
[14:58 - 14:59] habilitando
[14:59 - 14:59] todos os
[14:59 - 15:00] MCPs
[15:00 - 15:02] e ok.
[15:03 - 15:03] Agora,
[15:03 - 15:04] porém,
[15:04 - 15:05] eu estou
[15:05 - 15:06] dentro,
[15:06 - 15:07] eu clonei
[15:07 - 15:08] o repositório,
[15:08 - 15:08] certo?
[15:08 - 15:08] Então,
[15:09 - 15:09] eu não quero
[15:09 - 15:10] mais que ele
[15:10 - 15:11] utilizar
[15:11 - 15:11] esse repositório
[15:11 - 15:12] conectado
[15:12 - 15:12] do GitHub.
[15:13 - 15:13] Eu vou
[15:13 - 15:14] apenas,
[15:14 - 15:14] então,
[15:15 - 15:15] usar o
[15:15 - 15:16] comando
[15:16 - 15:16] git
[15:16 - 15:18] remote,
[15:19 - 15:21] git
[15:21 - 15:21] remote,
[15:21 - 15:21] se não me
[15:21 - 15:21] engano,
[15:22 - 15:22] remove
[15:22 - 15:24] origin.
[15:26 - 15:26] Então,
[15:26 - 15:27] ele já,
[15:27 - 15:27] quando,
[15:28 - 15:29] em AWS
[15:29 - 15:29] Linux,
[15:29 - 15:30] quando você,
[15:30 - 15:31] ele se dá
[15:31 - 15:31] um comando
[15:31 - 15:31] e não acontece
[15:31 - 15:32] nada,
[15:32 - 15:32] é porque ele
[15:32 - 15:32] funcionou.
[15:33 - 15:33] Se der
[15:33 - 15:34] errado,
[15:34 - 15:35] vai dar
[15:35 - 15:35] uma mensagem
[15:35 - 15:35] de erro,
[15:35 - 15:36] então,
[15:36 - 15:37] e agora,
[15:37 - 15:37] eu vou
[15:37 - 15:38] também,
[15:39 - 15:40] rm
[15:40 - 15:41] menos r,
[15:42 - 15:42] eu acho
[15:42 - 15:42] menos m,
[15:43 - 15:43] eu vou
[15:43 - 15:43] remover
[15:43 - 15:44] o ponto
[15:44 - 15:44] git,
[15:45 - 15:46] que é
[15:46 - 15:47] criado
[15:47 - 15:47] automaticamente,
[15:48 - 15:48] deixa eu ver,
[15:49 - 15:49] faltou,
[15:49 - 15:50] deixa eu ver
[15:50 - 15:50] se é
[15:50 - 15:50] menos r,
[15:52 - 15:53] rm
[15:53 - 15:53] remove
[15:53 - 15:54] regular,
[15:55 - 15:55] ah,
[15:55 - 15:55] ele está
[15:55 - 15:55] só
[15:55 - 15:56] confirmando,
[15:56 - 15:56] então,
[15:56 - 15:57] confirmei,
[15:57 - 15:58] ok,
[15:58 - 15:59] ls
[15:59 - 16:00] menos a
[16:00 - 16:02] ou menos
[16:02 - 16:02] la,
[16:03 - 16:03] para ver
[16:03 - 16:04] se ele
[16:04 - 16:05] ainda está
[16:05 - 16:05] ali,
[16:07 - 16:07] deixa eu ver
[16:07 - 16:08] se é só,
[16:08 - 16:09] ele ainda
[16:09 - 16:09] está mostrando
[16:09 - 16:10] que existe,
[16:11 - 16:11] então,
[16:12 - 16:13] vou fazer um
[16:13 - 16:14] rm
[16:14 - 16:15] novamente,
[16:17 - 16:18] menos m
[16:18 - 16:19] ou rf
[16:19 - 16:22] ponto
[16:22 - 16:23] git.
[16:23 - 16:26] e agora,
[16:26 - 16:27] novamente,
[16:27 - 16:27] o comando
[16:27 - 16:28] para confirmar,
[16:30 - 16:30] agora foi,
[16:31 - 16:31] agora ele apagou,
[16:32 - 16:32] tá?
[16:33 - 16:33] Então,
[16:33 - 16:34] agora,
[16:34 - 16:34] nós,
[16:35 - 16:35] eu acabei
[16:35 - 16:36] de apagar
[16:36 - 16:36] a conexão
[16:36 - 16:38] com o
[16:38 - 16:38] repositório
[16:38 - 16:39] do GitHub
[16:39 - 16:39] que a gente
[16:39 - 16:39] clonou,
[16:40 - 16:41] então,
[16:41 - 16:41] ok,
[16:41 - 16:42] já fizemos
[16:42 - 16:43] alguns ajustes,
[16:43 - 16:44] aqui já temos
[16:44 - 16:44] nosso git
[16:44 - 16:44] nor,
[16:44 - 16:45] que é muito
[16:45 - 16:45] importante,
[16:46 - 16:47] aqui,
[16:48 - 16:48] depois eu vou
[16:48 - 16:49] até melhorar
[16:49 - 16:49] esse git
[16:49 - 16:49] nor,
[16:49 - 16:50] para
[16:50 - 16:51] já incluir
[16:51 - 16:52] git
[16:52 - 16:52] ignore,
[16:52 - 16:53] o arquivo
[16:53 - 16:53] env,
[16:53 - 16:57] aqui,
[16:57 - 16:57] eu poderia
[16:57 - 16:58] usar um
[16:58 - 16:59] outro processo,
[16:59 - 16:59] mas eu vou
[16:59 - 17:00] colocar o
[17:00 - 17:00] env local
[17:00 - 17:01] e ok,
[17:01 - 17:01] então,
[17:01 - 17:02] está tudo
[17:02 - 17:03] bloqueado
[17:03 - 17:03] agora,
[17:04 - 17:04] e agora,
[17:04 - 17:04] eu vou
[17:04 - 17:05] criar um
[17:05 - 17:06] novo
[17:06 - 17:06] arquivo,
[17:07 - 17:09] estamos
[17:09 - 17:09] juntos,
[17:10 - 17:11] Renatão,
[17:12 - 17:12] então,
[17:12 - 17:12] aqui,
[17:12 - 17:12] eu vou
[17:12 - 17:13] criar um
[17:13 - 17:13] novo
[17:13 - 17:13] arquivo
[17:13 - 17:13] chamado
[17:13 - 17:14] .envi
[17:14 - 17:16] .local,
[17:16 - 17:17] que é onde
[17:17 - 17:17] nós vamos
[17:17 - 17:18] incluir
[17:18 - 17:18] as nossas
[17:18 - 17:19] credenciais
[17:19 - 17:19] para
[17:19 - 17:20] criação
[17:20 - 17:20] desse
[17:20 - 17:21] MCP
[17:21 - 17:22] da
[17:22 - 17:22] meta
[17:22 - 17:22] ads,
[17:23 - 17:23] então,
[17:23 - 17:23] aqui,
[17:24 - 17:24] já tem
[17:24 - 17:24] algumas
[17:24 - 17:25] informações,
[17:25 - 17:26] eu vou,
[17:27 - 17:28] lembrando que
[17:28 - 17:28] esse app,
[17:29 - 17:30] eu vou
[17:30 - 17:30] deletar
[17:30 - 17:31] as coisas
[17:31 - 17:31] dele
[17:31 - 17:32] depois,
[17:32 - 17:33] ou eu vou
[17:33 - 17:33] rotacionar
[17:33 - 17:34] as credenciais,
[17:34 - 17:35] tanto faz,
[17:35 - 17:35] não dá na
[17:35 - 17:35] mesma,
[17:36 - 17:36] então,
[17:36 - 17:36] aqui,
[17:37 - 17:37] eu vou
[17:37 - 17:37] em
[17:37 - 17:38] basic,
[17:39 - 17:39] porque eu
[17:39 - 17:39] quero
[17:39 - 17:41] pegar
[17:41 - 17:42] esse
[17:42 - 17:43] treco
[17:43 - 17:43] daqui,
[17:50 - 17:51] nada
[17:51 - 17:51] demais,
[17:51 - 17:51] só
[17:51 - 17:52] API
[17:52 - 17:52] de
[17:52 - 17:52] conversão,
[17:53 - 17:53] então,
[17:54 - 17:54] aqui,
[17:55 - 17:55] eu vou
[17:55 - 17:56] pegar
[17:56 - 17:56] essa
[17:56 - 17:57] informação,
[17:57 - 17:57] eu vou
[17:57 - 17:58] chamar
[17:58 - 17:58] de
[17:58 - 18:01] meta
[18:01 - 18:02] underline
[18:02 - 18:02] app
[18:02 - 18:03] id,
[18:03 - 18:03] galera,
[18:04 - 18:04] hoje,
[18:04 - 18:04] eu estou
[18:04 - 18:05] querendo mais
[18:05 - 18:06] rápido,
[18:06 - 18:06] tá,
[18:07 - 18:07] eu não
[18:07 - 18:08] estou
[18:08 - 18:09] tão
[18:09 - 18:09] didático,
[18:10 - 18:10] mas,
[18:10 - 18:11] no dia
[18:11 - 18:11] lá,
[18:11 - 18:11] eu vou
[18:11 - 18:12] mostrar,
[18:12 - 18:12] até porque
[18:12 - 18:13] isso aqui
[18:13 - 18:13] é uma
[18:13 - 18:14] continuação
[18:14 - 18:15] da aula
[18:15 - 18:15] que a gente
[18:15 - 18:16] fez
[18:16 - 18:16] na
[18:16 - 18:17] quinta,
[18:18 - 18:18] então,
[18:18 - 18:18] eu estou
[18:18 - 18:19] indo mais
[18:19 - 18:19] rápido aqui,
[18:19 - 18:20] mas,
[18:20 - 18:20] lá no dia
[18:20 - 18:21] da imersão,
[18:21 - 18:21] eu vou
[18:21 - 18:22] mais pausado,
[18:22 - 18:22] tá,
[18:23 - 18:23] então,
[18:23 - 18:24] aqui,
[18:24 - 18:24] meta
[18:24 - 18:25] app
[18:25 - 18:25] id,
[18:26 - 18:26] meta,
[18:27 - 18:28] agora,
[18:28 - 18:28] eu estou
[18:28 - 18:28] colocando as
[18:28 - 18:29] credenciais
[18:29 - 18:29] que a gente
[18:29 - 18:30] vai usar,
[18:31 - 18:31] meta
[18:31 - 18:32] secret
[18:32 - 18:33] key,
[18:36 - 18:37] ok,
[18:37 - 18:38] que mais
[18:38 - 18:38] que vamos
[18:38 - 18:39] utilizar aqui,
[18:40 - 18:40] meta
[18:40 - 18:43] aqui a princípio
[18:43 - 18:44] tudo de
[18:44 - 18:44] bom,
[18:45 - 18:46] tudo de
[18:46 - 18:46] bom,
[18:47 - 18:47] aqui eu vou
[18:47 - 18:48] pegar
[18:48 - 18:49] umas
[18:49 - 18:49] informações
[18:49 - 18:50] já para
[18:50 - 18:50] facilitar
[18:50 - 18:51] a minha
[18:51 - 18:51] vida,
[18:52 - 18:53] que eu vou
[18:53 - 18:53] utilizar
[18:53 - 18:55] o
[18:55 - 18:56] ngroc
[18:56 - 18:57] para
[18:57 - 18:57] conseguir
[18:57 - 19:00] expor
[19:00 - 19:01] o nosso
[19:01 - 19:01] servidor
[19:01 - 19:02] de teste,
[19:04 - 19:04] então,
[19:04 - 19:04] aqui eu vou
[19:04 - 19:05] pegar
[19:05 - 19:08] de um
[19:08 - 19:09] projeto
[19:09 - 19:09] que eu já
[19:09 - 19:10] criei,
[19:10 - 19:10] porque aí
[19:10 - 19:11] fica mais rápido,
[19:12 - 19:12] fica menos
[19:12 - 19:13] retrabalho,
[19:13 - 19:13] deixa eu ver
[19:13 - 19:14] onde que eu posso
[19:14 - 19:15] ter colocado,
[19:19 - 19:20] pegar
[19:20 - 19:22] aqui,
[19:22 - 19:43] então aqui eu vou
[19:43 - 19:44] já colocar
[19:44 - 19:45] aqui o que a gente
[19:45 - 19:46] vai utilizar
[19:46 - 19:46] do ngroc,
[19:46 - 19:47] depois eu explico
[19:47 - 19:48] para que serve,
[19:48 - 19:51] não vou utilizar
[19:51 - 19:52] por enquanto
[19:52 - 19:53] nada de
[19:53 - 19:55] referente
[19:55 - 19:56] a
[19:56 - 19:59] nada referente
[19:59 - 19:59] a como é
[19:59 - 19:59] falar?
[20:03 - 20:04] banco de dados
[20:04 - 20:05] nem nada,
[20:05 - 20:05] então,
[20:06 - 20:07] agora eu vou,
[20:07 - 20:08] aqui já temos,
[20:09 - 20:09] deixa eu ver aqui,
[20:09 - 20:11] eu vou configurar
[20:11 - 20:11] um login
[20:11 - 20:13] para,
[20:13 - 20:14] que é esse login
[20:14 - 20:15] que o,
[20:15 - 20:16] que as pessoas
[20:16 - 20:17] vão utilizar
[20:17 - 20:18] para conseguir
[20:18 - 20:19] conectar
[20:19 - 20:19] ao meu
[20:19 - 20:20] MCP
[20:20 - 20:21] para poder
[20:21 - 20:21] obter
[20:21 - 20:22] dados
[20:22 - 20:23] da,
[20:23 - 20:25] da campanha
[20:25 - 20:26] lá da MetaAds,
[20:26 - 20:26] então aqui o nome
[20:26 - 20:28] vai ser
[20:28 - 20:30] MCP
[20:30 - 20:32] Ads
[20:32 - 20:34] B2
[20:34 - 20:34] Tech
[20:34 - 20:36] Avançar
[20:36 - 20:39] Geral
[20:39 - 20:40] Business Message
[20:40 - 20:41] API do Instagram
[20:41 - 20:43] Standards
[20:43 - 20:43] for
[20:43 - 20:45] Conversion
[20:45 - 20:45] for Message
[20:45 - 20:46] aqui,
[20:47 - 20:47] por enquanto eu vou
[20:47 - 20:48] testar esse,
[20:48 - 20:49] senão a gente,
[20:49 - 20:49] então vai ser
[20:49 - 20:50] o token
[20:50 - 20:51] usuário via
[20:51 - 20:51] de sistema
[20:51 - 20:52] nunca
[20:52 - 20:54] acesso a páginas
[20:54 - 20:55] tem que ser
[20:55 - 20:56] necessário
[20:56 - 20:58] conta de anúncio
[20:58 - 20:59] é um ativo
[20:59 - 20:59] necessário
[20:59 - 21:00] permissão
[21:00 - 21:02] de gerenciamento
[21:02 - 21:03] e o resto
[21:03 - 21:04] não precisa
[21:04 - 21:05] então ok
[21:05 - 21:06] selecionar
[21:06 - 21:07] permissões
[21:07 - 21:08] de leitura
[21:08 - 21:08] de
[21:08 - 21:10] gerenciamento
[21:10 - 21:11] de anúncios
[21:11 - 21:12] e
[21:12 - 21:13] tá
[21:13 - 21:14] ops
[21:14 - 21:15] esses também
[21:15 - 21:18] ok
[21:18 - 21:19] e criar
[21:19 - 21:21] vou
[21:21 - 21:21] esse aqui
[21:21 - 21:22] é o ID
[21:22 - 21:23] do login
[21:23 - 21:24] então aqui
[21:24 - 21:24] vai ser
[21:24 - 21:27] meta
[21:27 - 21:30] app
[21:30 - 21:33] login
[21:33 - 21:36] id
[21:36 - 21:38] igual
[21:38 - 21:39] então
[21:39 - 21:40] já tô colocando
[21:40 - 21:41] tudo aqui
[21:41 - 21:42] porque quando eu for
[21:42 - 21:43] falar com o Claudião
[21:43 - 21:44] ele já vai
[21:44 - 21:46] saber fazer
[21:46 - 21:47] tudo certinho
[21:47 - 21:50] então ok
[21:50 - 21:50] galera
[21:50 - 21:51] já não esquece
[21:51 - 21:52] de deixar like
[21:52 - 21:52] no vídeo
[21:52 - 21:53] aí tá
[21:53 - 21:55] compartilhar
[21:55 - 21:55] compartilha
[21:55 - 21:56] com todo mundo
[21:56 - 21:56] aí
[21:56 - 22:02] então ok
[22:02 - 22:03] então criamos
[22:03 - 22:04] então já temos
[22:04 - 22:05] aqui
[22:05 - 22:07] as credenciais
[22:07 - 22:07] já tenho
[22:07 - 22:08] também
[22:08 - 22:09] aqui a
[22:09 - 22:10] configuração
[22:10 - 22:10] que deixa eu ver se
[22:10 - 22:11] falta alguma coisa
[22:11 - 22:12] aqui
[22:12 - 22:14] eu preciso
[22:14 - 22:15] também
[22:15 - 22:15] pegar essa
[22:15 - 22:16] url
[22:16 - 22:17] que é o url
[22:17 - 22:17] de teste
[22:17 - 22:18] e vou
[22:18 - 22:19] aqui
[22:19 - 22:19] domínios
[22:19 - 22:20] permitidos
[22:20 - 22:24] vou meter
[22:24 - 22:24] esse cara
[22:24 - 22:25] aqui
[22:25 - 22:27] na verdade
[22:27 - 22:28] se é domínio
[22:28 - 22:30] não é url
[22:30 - 22:30] então eu tenho
[22:30 - 22:31] que tirar
[22:31 - 22:32] esse https
[22:32 - 22:33] senão ele vai
[22:33 - 22:34] travar
[22:34 - 22:35] ok
[22:35 - 22:36] vou também
[22:36 - 22:36] colocar o meu
[22:36 - 22:38] b2
[22:38 - 22:43] b2
[22:43 - 22:43] stack
[22:43 - 22:44] .io
[22:44 - 22:47] ah ele tá
[22:47 - 22:47] salvando
[22:47 - 22:48] eu dei enter
[22:48 - 22:48] né
[22:48 - 22:49] esqueci
[22:49 - 22:52] e aí
[22:52 - 22:52] eu vou
[22:52 - 22:53] como é que ele vai
[22:53 - 23:03] facebook
[23:03 - 23:04] hoje tá demais
[23:04 - 23:05] então aqui ó
[23:05 - 23:05] eu vou
[23:05 - 23:06] isso aqui
[23:06 - 23:07] eu vou deixar
[23:07 - 23:07] do jeito que tá
[23:07 - 23:08] forçar
[23:08 - 23:09] https
[23:09 - 23:10] ok
[23:10 - 23:12] aqui eu vou pegar
[23:12 - 23:13] agora sim
[23:13 - 23:14] essa url
[23:14 - 23:14] completa
[23:14 - 23:18] vou colocar
[23:18 - 23:18] aqui
[23:18 - 23:19] e também
[23:19 - 23:19] pegar
[23:19 - 23:20] o meu
[23:20 - 23:20] site
[23:20 - 23:23] para
[23:23 - 23:24] autorização
[23:24 - 23:24] também
[23:24 - 23:26] coloquei uma
[23:26 - 23:27] vírgula sem
[23:27 - 23:27] querer
[23:27 - 23:27] ok
[23:27 - 23:29] aqui
[23:29 - 23:30] b2
[23:30 - 23:31] stack .io
[23:31 - 23:32] acho que só bugou
[23:32 - 23:33] e vou salvar
[23:33 - 23:33] alterações
[23:33 - 23:35] vou dar um
[23:35 - 23:36] f5
[23:36 - 23:38] pra ver se ele
[23:38 - 23:38] salvou
[23:38 - 23:42] faltou aqui
[23:42 - 23:42] o
[23:42 - 23:43] b2
[23:43 - 23:46] stack .io
[23:46 - 23:48] e agora sim
[23:48 - 23:51] se você
[23:51 - 23:51] acha
[23:51 - 23:52] que é só
[23:52 - 23:52] o seu
[23:52 - 23:52] sistema
[23:52 - 23:53] que tem
[23:53 - 23:54] bug
[23:54 - 23:55] você tá
[23:55 - 23:55] vendo que não é
[23:55 - 23:56] não
[23:56 - 23:56] e a gente
[23:56 - 23:57] tá falando
[23:57 - 23:57] do facebook
[23:57 - 23:59] ok
[23:59 - 24:00] então inicio rápido
[24:00 - 24:01] já colocamos
[24:01 - 24:01] aqui
[24:01 - 24:02] configurações
[24:02 - 24:03] deixa eu ver
[24:03 - 24:04] se no painel
[24:04 - 24:05] aparece alguma
[24:05 - 24:05] coisa que eu posso
[24:05 - 24:06] ter esquecido
[24:06 - 24:09] aqui
[24:09 - 24:10] gerenciar
[24:10 - 24:10] anúncios
[24:10 - 24:11] com a api
[24:11 - 24:12] vamos ver
[24:12 - 24:12] se faltou
[24:12 - 24:13] aqui alguma
[24:13 - 24:14] configuração
[24:14 - 24:25] ok
[24:25 - 24:26] então vamos analisar
[24:26 - 24:26] aqui
[24:26 - 24:27] o que falta
[24:27 - 24:28] então temos
[24:28 - 24:29] business
[24:29 - 24:30] at set
[24:30 - 24:31] user profile
[24:31 - 24:31] acess
[24:31 - 24:32] manager
[24:32 - 24:33] já tá pronto
[24:33 - 24:33] para teste
[24:33 - 24:35] meio não precisa
[24:35 - 24:36] page read
[24:36 - 24:36] ok
[24:36 - 24:37] aqui a princípio
[24:37 - 24:38] tudo certo
[24:38 - 24:39] vamos ver aqui
[24:39 - 24:40] em configurações
[24:40 - 24:41] se falta alguma
[24:41 - 24:41] coisa
[24:41 - 24:43] aqui
[24:43 - 24:44] documentação
[24:44 - 24:45] da api
[24:45 - 24:46] marketing
[24:46 - 24:47] ok
[24:47 - 24:48] tá no limitado
[24:48 - 24:49] porque
[24:49 - 24:50] a gente
[24:50 - 24:51] precisa
[24:51 - 24:52] aqui que a gente
[24:52 - 24:52] vai fazer uma
[24:52 - 24:53] validação
[24:53 - 24:55] deixa eu ver
[24:55 - 24:55] aqui
[24:55 - 24:56] ele dá
[24:56 - 24:57] esse bug
[24:57 - 24:58] aqui de visual
[24:58 - 24:59] então beleza
[24:59 - 25:00] antes da gente
[25:00 - 25:01] testar
[25:01 - 25:02] eu preciso
[25:02 - 25:03] fazer
[25:03 - 25:04] configurar o fluxo
[25:04 - 25:05] de autentificação
[25:05 - 25:06] lá
[25:06 - 25:07] com o Claudião
[25:07 - 25:08] tá
[25:08 - 25:08] então aqui
[25:08 - 25:09] já temos
[25:09 - 25:10] webhook
[25:10 - 25:10] deixa eu ver
[25:10 - 25:11] se assim
[25:11 - 25:11] inicio rápido
[25:11 - 25:12] tem alguma coisa
[25:12 - 25:15] guia de inicio rápido
[25:15 - 25:15] create
[25:15 - 25:16] id
[25:16 - 25:17] o que que é
[25:17 - 25:18] deixa eu ver
[25:18 - 25:19] create
[25:19 - 25:20] an edge
[25:20 - 25:20] campaign
[25:20 - 25:21] avançar
[25:21 - 25:24] a princípio
[25:24 - 25:27] token de acesso
[25:27 - 25:29] então não
[25:29 - 25:29] ah
[25:29 - 25:30] falta uma coisa
[25:30 - 25:30] aqui
[25:30 - 25:31] aqui
[25:31 - 25:32] eu preciso ter
[25:32 - 25:33] o meta
[25:33 - 25:36] access
[25:36 - 25:38] token
[25:38 - 25:41] e eu vou
[25:41 - 25:41] criar
[25:41 - 25:42] um agora
[25:42 - 25:44] pra gente
[25:44 - 25:45] utilizar
[25:45 - 25:47] deixa eu ver
[25:47 - 25:48] só que eu vou
[25:48 - 25:49] como eu coloquei
[25:49 - 25:50] token de sistema
[25:50 - 25:51] então eu vou
[25:51 - 25:51] fazer o seguinte
[25:51 - 25:53] eu vou
[25:53 - 25:54] abrir aqui
[25:54 - 25:54] minha conta
[25:54 - 26:00] mano
[26:00 - 26:01] o conteúdo
[26:01 - 26:01] que eu tô
[26:01 - 26:01] passando
[26:01 - 26:02] pra vocês
[26:02 - 26:04] não existe
[26:04 - 26:05] em outro lugar
[26:05 - 26:06] só digo isso
[26:06 - 26:08] aqui
[26:08 - 26:09] b2tech
[26:09 - 26:12] vou pegar
[26:12 - 26:12] aqui
[26:12 - 26:13] configurações
[26:13 - 26:16] vou em
[26:16 - 26:17] usuários
[26:17 - 26:18] do sistema
[26:18 - 26:21] adicionar
[26:21 - 26:21] aliás
[26:21 - 26:22] adicionar não
[26:22 - 26:22] vou utilizar
[26:22 - 26:22] esse aqui
[26:22 - 26:23] que já existe
[26:23 - 26:23] gerar token
[26:23 - 26:25] vou escolher
[26:25 - 26:26] o app
[26:26 - 26:26] que eu acabei
[26:26 - 26:27] de criar
[26:27 - 26:27] mcp
[26:27 - 26:28] ads
[26:28 - 26:29] b2tech
[26:29 - 26:30] avançar
[26:30 - 26:31] nunca expirar
[26:31 - 26:33] nenhuma permissão
[26:33 - 26:34] disponível
[26:34 - 26:34] deixa eu ver
[26:34 - 26:35] o que
[26:35 - 26:35] ah
[26:35 - 26:36] eu acho que é
[26:36 - 26:36] ué
[26:36 - 26:37] esquisito
[26:37 - 26:38] deixa eu ver
[26:38 - 26:39] o que falta
[26:39 - 26:40] aqui
[26:40 - 26:44] usuário de sistema
[26:44 - 26:46] deixa eu ver
[26:46 - 26:47] aqui em apps
[26:47 - 26:51] cadê o que eu acabei
[26:51 - 26:52] de criar
[26:52 - 26:52] ele ainda não
[26:52 - 26:53] aparece aqui
[26:53 - 26:53] então provavelmente
[26:53 - 26:54] ah tá aqui
[26:54 - 26:55] então conectar ativos
[26:55 - 26:56] deixa eu ver se falta
[26:56 - 26:57] alguma coisa
[26:57 - 27:02] bom vou conectar
[27:02 - 27:03] esse ativo aqui
[27:03 - 27:04] ok
[27:04 - 27:11] contas de anúncio
[27:11 - 27:12] na verdade aqui
[27:12 - 27:13] não teria
[27:13 - 27:14] por que
[27:14 - 27:15] deixa eu ver
[27:15 - 27:17] ativo aqui no parcero
[27:17 - 27:19] ativos conectados
[27:19 - 27:26] aqui acho que não
[27:26 - 27:28] vamos ver se foi só um bug
[27:28 - 27:28] para variar
[27:28 - 27:31] aqui cota de anúncio
[27:31 - 27:32] usuário de sistema
[27:32 - 27:33] se pode instalar
[27:33 - 27:34] geral token
[27:34 - 27:37] vou gerar token
[27:37 - 27:38] vamos ver se agora vai normal
[27:38 - 27:40] mcp
[27:40 - 27:41] avançar
[27:41 - 27:42] nunca
[27:42 - 27:44] atribua a função
[27:44 - 27:46] atribua uma função
[27:46 - 27:47] do app
[27:47 - 27:48] ao usuário do sistema
[27:48 - 27:49] função do app
[27:49 - 27:50] do usuário do sistema
[27:50 - 27:51] então
[27:51 - 27:52] deixa eu ver
[27:52 - 27:52] aqui
[27:52 - 27:53] pessoas
[27:53 - 28:00] muito estranho
[28:00 - 28:01] muito estranho
[28:01 - 28:05] bom
[28:05 - 28:06] pessoas
[28:06 - 28:06] estou aqui
[28:06 - 28:07] certo
[28:07 - 28:09] então atribuir
[28:09 - 28:09] ativos
[28:09 - 28:12] acho que é isso
[28:12 - 28:13] vamos ver aqui em app
[28:13 - 28:15] eu quero
[28:15 - 28:16] gerenciar
[28:16 - 28:17] todos os apps
[28:17 - 28:18] vou atribuir
[28:18 - 28:18] ativos
[28:18 - 28:18] sim
[28:18 - 28:19] confirmar
[28:20 - 28:24] ok
[28:24 - 28:24] vamos ver se foi
[28:24 - 28:25] vamos dar um F5
[28:25 - 28:30] geralmente
[28:30 - 28:31] essa atribuição
[28:31 - 28:32] deveria ter sido
[28:32 - 28:32] feita automática
[28:32 - 28:33] justamente porque
[28:33 - 28:35] a conta que eu criei
[28:35 - 28:35] foi utilizando
[28:35 - 28:36] eu mesmo
[28:36 - 28:36] então
[28:36 - 28:38] o app
[28:38 - 28:38] na verdade
[28:38 - 28:39] então agora
[28:39 - 28:40] usuário de sistema
[28:40 - 28:42] deixa eu ver
[28:42 - 28:43] se aqui tem
[28:43 - 28:44] atribuir
[28:44 - 28:45] ativos
[28:45 - 28:48] eu vou atribuir
[28:48 - 28:49] o mcp
[28:49 - 28:50] gerenciar app
[28:50 - 28:51] atribuir
[28:51 - 28:51] ativos
[28:51 - 28:53] ok
[28:53 - 28:54] concluir
[28:54 - 28:54] e agora
[28:54 - 28:55] gerar token
[28:55 - 28:58] vamos aqui
[28:58 - 28:59] avançar
[28:59 - 29:00] nunca
[29:00 - 29:01] e agora foi
[29:01 - 29:03] agora eu vou
[29:03 - 29:04] checar
[29:04 - 29:04] todas
[29:04 - 29:05] essas aqui
[29:05 - 29:08] tudo adicionado
[29:08 - 29:09] continuar
[29:09 - 29:10] e agora
[29:10 - 29:10] tudo adicionado
[29:10 - 29:12] provavelmente
[29:12 - 29:13] vai pedir uma
[29:13 - 29:14] verificação
[29:14 - 29:14] ah não
[29:14 - 29:14] já gerou
[29:14 - 29:15] que bom
[29:15 - 29:16] e
[29:16 - 29:17] concluir
[29:17 - 29:19] agora eu volto
[29:19 - 29:21] aqui e adiciono
[29:21 - 29:23] temos agora
[29:23 - 29:24] todas as
[29:24 - 29:25] credenciais
[29:25 - 29:26] necessárias
[29:26 - 29:27] para continuar
[29:27 - 29:28] o nosso
[29:28 - 29:29] desenvolvimento
[29:29 - 29:29] então
[29:29 - 29:30] então agora
[29:30 - 29:31] eu vou
[29:31 - 29:32] aqui
[29:32 - 29:33] webhook
[29:33 - 29:34] e vou
[29:34 - 29:35] abrir aqui
[29:35 - 29:35] o nosso
[29:35 - 29:36] cloudion
[29:36 - 29:37] então vai ser
[29:37 - 29:38] wsl
[29:38 - 29:42] esperar ele carregar
[29:42 - 29:43] aqui
[29:43 - 29:44] eu vou
[29:44 - 29:44] por
[29:44 - 29:45] a título de
[29:45 - 29:46] costume
[29:46 - 29:47] que é uma
[29:47 - 29:47] boa prática
[29:47 - 29:48] na verdade
[29:48 - 29:48] eu vou
[29:48 - 29:49] colocar o
[29:49 - 29:50] python 3
[29:50 - 29:51] e vou
[29:51 - 29:52] criar um
[29:52 - 29:52] ambiente
[29:52 - 29:52] virtual
[29:52 - 29:53] para não
[29:53 - 29:54] comprometer
[29:54 - 29:54] fazer o meu
[29:54 - 29:55] sistema
[29:55 - 29:56] com outra
[29:56 - 29:57] com versões
[29:57 - 29:57] de outras
[29:57 - 29:57] enfim
[29:57 - 29:59] o que acontece
[29:59 - 29:59] quando você
[29:59 - 30:00] vai criar um
[30:00 - 30:01] projeto
[30:01 - 30:01] às vezes
[30:01 - 30:02] esse projeto
[30:02 - 30:02] ele vai
[30:02 - 30:03] ele precisa
[30:03 - 30:04] de uma dependência
[30:04 - 30:04] específica
[30:04 - 30:05] de uma
[30:05 - 30:05] versão da
[30:05 - 30:06] biblioteca
[30:06 - 30:06] então sei lá
[30:06 - 30:07] vai utilizar
[30:07 - 30:08] lá a versão
[30:08 - 30:09] da api25
[30:09 - 30:10] da meta
[30:10 - 30:11] e
[30:11 - 30:12] por algum
[30:12 - 30:12] motivo
[30:12 - 30:13] algum outro
[30:13 - 30:14] projeto seu
[30:14 - 30:14] está usando
[30:14 - 30:14] a api24
[30:14 - 30:15] ainda
[30:15 - 30:16] e usando
[30:16 - 30:18] uma versão
[30:18 - 30:18] e uma função
[30:18 - 30:19] que não existe
[30:19 - 30:20] mais na api25
[30:20 - 30:21] então se você
[30:21 - 30:23] se eu
[30:23 - 30:23] fizer uma
[30:23 - 30:24] atualização
[30:24 - 30:24] geral
[30:24 - 30:25] pode ser
[30:25 - 30:26] que quebre
[30:26 - 30:26] aquele outro
[30:26 - 30:27] projeto
[30:27 - 30:28] então a gente
[30:28 - 30:29] tem que manter
[30:29 - 30:30] um repositório
[30:30 - 30:31] virtual ali
[30:31 - 30:32] sempre criado
[30:32 - 30:33] para que evitar
[30:33 - 30:34] esse tipo
[30:34 - 30:34] de problema
[30:34 - 30:36] de acabar
[30:36 - 30:37] quebrando
[30:37 - 30:38] outros projetos
[30:38 - 30:38] que usam
[30:38 - 30:39] versões
[30:39 - 30:39] anteriores
[30:39 - 30:40] de api
[30:40 - 30:41] esse é
[30:41 - 30:41] uma das
[30:41 - 30:42] uma dos
[30:42 - 30:43] motivos
[30:43 - 30:44] aqui então
[30:44 - 30:45] vai ser
[30:45 - 30:46] python 3
[30:46 - 30:46] menos m
[30:46 - 30:47] venv
[30:47 - 30:47] venv
[30:47 - 30:48] esperar ele
[30:48 - 30:49] carregar
[30:49 - 30:50] ele vai demorar
[30:50 - 30:51] alguns segundos
[30:51 - 30:57] mano
[30:57 - 30:58] essa aula
[30:58 - 30:58] aqui
[30:58 - 31:01] que eu
[31:01 - 31:02] estou passando
[31:02 - 31:03] ela na boa
[31:03 - 31:05] é uma aula
[31:05 - 31:06] que vale
[31:06 - 31:08] acho que só ela
[31:08 - 31:09] vale uns
[31:09 - 31:10] 15 pau
[31:10 - 31:14] mas é isso
[31:14 - 31:15] então ok
[31:15 - 31:16] deixa eu ver
[31:16 - 31:16] se as vezes
[31:16 - 31:17] ele dá um
[31:17 - 31:18] delay
[31:18 - 31:18] para carregar
[31:18 - 31:32] esperar ele
[31:32 - 31:32] finalizar
[31:32 - 31:33] pronto
[31:33 - 31:33] agora
[31:33 - 31:34] vou utilizar
[31:34 - 31:35] o comando
[31:35 - 31:35] source
[31:35 - 31:37] venv
[31:37 - 31:38] bin
[31:38 - 31:40] barra
[31:40 - 31:41] activate
[31:41 - 31:42] opos
[31:42 - 31:42] usei um
[31:42 - 31:43] comando
[31:43 - 31:43] uma letra
[31:43 - 31:44] mais ali
[31:44 - 31:47] pronto
[31:47 - 31:48] agora ativou
[31:48 - 31:48] como você sabe
[31:48 - 31:48] que ativou
[31:48 - 31:49] que apareceu
[31:49 - 31:49] o venv
[31:49 - 31:50] aqui
[31:50 - 31:51] beleza
[31:51 - 31:51] vou dar um clear
[31:51 - 31:52] só para limpar o terminal
[31:52 - 31:55] e agora vou usar o cloud
[31:55 - 31:57] confiar nesse
[31:57 - 31:59] nesse projeto
[31:59 - 32:01] e agora eu vou fazer o seguinte
[32:01 - 32:02] eu
[32:02 - 32:03] poderia
[32:03 - 32:04] pesquisar
[32:04 - 32:05] a
[32:05 - 32:06] a documentação
[32:06 - 32:08] para justamente
[32:08 - 32:08] criar
[32:08 - 32:10] o que eu quero
[32:10 - 32:10] aqui
[32:10 - 32:11] porém
[32:11 - 32:12] eu vou
[32:12 - 32:14] fazer duas verificações
[32:14 - 32:14] na verdade
[32:14 - 32:15] eu vou primeiro
[32:15 - 32:16] eu vou fazer o cloud
[32:16 - 32:17] e disparar agendas
[32:17 - 32:18] em paralelo
[32:18 - 32:18] de pesquisa
[32:18 - 32:19] então
[32:19 - 32:20] eu vou
[32:20 - 32:21] a primeira coisa
[32:21 - 32:22] que eu vou fazer
[32:22 - 32:23] aqui é consultar
[32:23 - 32:25] os settings
[32:25 - 32:25] porque
[32:25 - 32:27] esse nome aqui
[32:27 - 32:28] ele geralmente
[32:28 - 32:29] é uma função
[32:29 - 32:30] experimental
[32:30 - 32:31] e as vezes ele fica
[32:31 - 32:33] desatualizado
[32:33 - 32:33] deixa eu ver
[32:33 - 32:34] se está correto
[32:34 - 32:35] se é a versão
[32:35 - 32:38] correta
[32:38 - 32:40] que é isso aí
[32:40 - 32:40] possibilidade
[32:40 - 32:41] permite o cloud
[32:41 - 32:42] a criar time de agendas
[32:42 - 32:43] em paralelo
[32:43 - 32:43] barará
[32:43 - 32:44] então
[32:44 - 32:45] deixa eu só conferir
[32:45 - 32:46] se é esse mesmo
[32:46 - 32:58] tá
[32:58 - 32:59] enquanto isso
[32:59 - 33:00] enquanto eu confiro
[33:00 - 33:01] eu vou
[33:01 - 33:03] é
[33:03 - 33:03] se fazer um
[33:03 - 33:04] vou trocar a cor
[33:04 - 33:05] do terminal
[33:05 - 33:05] aliás
[33:05 - 33:06] vou fazer um exit
[33:06 - 33:06] primeiro
[33:06 - 33:07] porque eu vou ter
[33:07 - 33:08] que atualizar
[33:08 - 33:09] umas informações
[33:09 - 33:10] nos settings
[33:10 - 33:11] aí para garantir
[33:11 - 33:11] que ele já
[33:11 - 33:12] tem a nova informação
[33:12 - 33:14] vou criar com isso
[33:14 - 33:15] deixa eu ver aqui
[33:15 - 33:16] na verdade a gente
[33:16 - 33:16] nem tem um
[33:16 - 33:17] engine de pesquisa
[33:17 - 33:18] aqui
[33:18 - 33:18] então ele vai
[33:18 - 33:19] spawnar sozinho
[33:19 - 33:20] eu vou criar só um
[33:20 - 33:21] diretório vazio
[33:21 - 33:22] fazer aqui
[33:22 - 33:23] a engines
[33:23 - 33:24] para que ele crie
[33:24 - 33:25] sozinho
[33:25 - 33:26] tá
[33:26 - 33:26] então ele mesmo
[33:26 - 33:27] vai criar o agente
[33:27 - 33:28] para a gente
[33:28 - 33:29] para a gente
[33:29 - 33:29] para a gente
[33:29 - 33:31] clear
[33:31 - 33:33] quase
[33:33 - 33:34] você escreveu
[33:34 - 33:34] tá
[33:34 - 33:35] faltou
[33:35 - 33:37] é só inverter
[33:37 - 33:38] não sei o que lá
[33:38 - 33:38] então
[33:38 - 33:39] como eu disse
[33:39 - 33:41] as vezes muda
[33:41 - 33:42] então aqui
[33:42 - 33:44] deixa eu pegar
[33:44 - 33:45] aqui
[33:45 - 33:47] só trocar isso aqui
[33:47 - 33:48] por isso
[33:48 - 33:51] só verificar
[33:51 - 33:51] beleza
[33:51 - 33:53] agora
[33:53 - 33:54] que já está atualizado
[33:54 - 33:56] eu vou
[33:56 - 33:59] chamar o cloud
[33:59 - 34:00] vou trocar aqui
[34:00 - 34:01] a cor do terminal
[34:01 - 34:04] color para red
[34:04 - 34:05] e agora
[34:05 - 34:06] eu vou
[34:06 - 34:06] só porque eu quis
[34:06 - 34:07] e agora
[34:07 - 34:08] eu vou pedir
[34:08 - 34:09] para ele fazer o seguinte
[34:09 - 34:10] cloud
[34:10 - 34:12] vamos criar
[34:12 - 34:13] um mcp
[34:13 - 34:15] que
[34:15 - 34:18] conecta
[34:18 - 34:20] a meta
[34:20 - 34:21] ads
[34:21 - 34:23] usando
[34:23 - 34:26] minhas
[34:26 - 34:27] credenciais
[34:27 - 34:29] de
[34:29 - 34:29] meta
[34:29 - 34:30] tech
[34:30 - 34:32] provider
[34:32 - 34:35] provider
[34:35 - 34:40] então vamos
[34:40 - 34:41] criar barará
[34:41 - 34:41] porém
[34:41 - 34:43] preciso
[34:43 - 34:45] que você
[34:45 - 34:48] crie
[34:48 - 34:48] e
[34:48 - 34:50] coordene
[34:50 - 34:55] dois agentes
[34:55 - 34:57] de pesquisa
[34:57 - 35:00] para que
[35:00 - 35:00] depois
[35:00 - 35:00] para que
[35:00 - 35:01] depois
[35:01 - 35:05] você crie
[35:05 - 35:05] um
[35:05 - 35:06] spec
[35:06 - 35:08] driving
[35:08 - 35:10] development
[35:10 - 35:12] que é um
[35:12 - 35:12] guia
[35:12 - 35:13] que ele vai utilizar
[35:13 - 35:14] para fazer a implementação
[35:14 - 35:14] então
[35:14 - 35:15] cloud
[35:15 - 35:15] vamos criar um mcp
[35:15 - 35:16] que conecta
[35:16 - 35:16] meta ads
[35:16 - 35:17] usando minhas
[35:17 - 35:17] credenciais
[35:17 - 35:18] meta tech
[35:18 - 35:18] provider
[35:18 - 35:19] porém
[35:19 - 35:20] preciso que você
[35:20 - 35:20] crie
[35:20 - 35:21] coordene
[35:21 - 35:21] dois agentes
[35:21 - 35:22] de pesquisa
[35:22 - 35:22] para que
[35:22 - 35:23] depois
[35:23 - 35:23] você crie
[35:23 - 35:24] um spec
[35:24 - 35:24] drive
[35:24 - 35:25] development
[35:25 - 35:28] do nosso
[35:28 - 35:29] mcp
[35:29 - 35:31] um agente
[35:31 - 35:32] deve
[35:32 - 35:33] pesquisar
[35:33 - 35:34] a api
[35:34 - 35:36] atualizada
[35:36 - 35:36] atual
[35:36 - 35:38] do
[35:38 - 35:40] meta ads
[35:40 - 35:41] eu acho
[35:41 - 35:42] que está
[35:42 - 35:42] na versão
[35:42 - 35:43] 25
[35:43 - 35:47] ou superior
[35:47 - 35:50] ok
[35:50 - 35:52] para
[35:52 - 35:53] fluxo
[35:53 - 35:53] de
[35:53 - 35:55] na verdade
[35:55 - 35:56] então vamos
[35:56 - 35:57] tá
[35:57 - 35:58] então a api oficial
[35:58 - 35:58] do meta
[35:58 - 35:59] é
[35:59 - 36:00] e
[36:00 - 36:01] fluxo
[36:01 - 36:01] de
[36:01 - 36:02] não
[36:02 - 36:03] cada um vai fazer
[36:03 - 36:04] só uma coisa
[36:04 - 36:06] outro agente
[36:06 - 36:07] para
[36:07 - 36:10] pesquisar
[36:10 - 36:14] pesquisar
[36:14 - 36:15] deixa eu ver
[36:15 - 36:16] aqui
[36:16 - 36:17] o fluxo
[36:17 - 36:18] de
[36:18 - 36:19] o out
[36:19 - 36:24] de
[36:24 - 36:25] login
[36:25 - 36:27] do
[36:27 - 36:28] facebook
[36:28 - 36:29] ads
[36:29 - 36:30] do facebook
[36:30 - 36:31] só
[36:31 - 36:33] e outro
[36:33 - 36:34] para
[36:34 - 36:35] pesquisar
[36:35 - 36:38] a
[36:38 - 36:39] documentação
[36:39 - 36:42] atualizada
[36:42 - 36:42] de
[36:42 - 36:43] criação
[36:43 - 36:44] de
[36:44 - 36:45] mcp
[36:45 - 36:49] cloud
[36:49 - 36:50] ai
[36:50 - 36:51] cloud
[36:51 - 36:52] ai
[36:52 - 36:52] barra
[36:52 - 36:53] code
[36:53 - 36:58] barra
[36:58 - 36:58] cloud
[36:58 - 36:59] code
[36:59 - 37:02] vou usar o comando
[37:02 - 37:02] ultra think
[37:02 - 37:03] para ele pensar
[37:03 - 37:04] melhor
[37:04 - 37:08] para ele se esforçar
[37:08 - 37:08] mais
[37:08 - 37:10] e vou
[37:10 - 37:11] aqui também
[37:11 - 37:12] utilizar o comando
[37:12 - 37:13] shift
[37:13 - 37:14] acho que é
[37:14 - 37:15] shift
[37:15 - 37:15] tab
[37:15 - 37:17] isso
[37:17 - 37:18] para utilizar
[37:18 - 37:18] o plan
[37:18 - 37:18] mode
[37:18 - 37:19] então ele vai
[37:19 - 37:20] ele mesmo
[37:20 - 37:21] ele vai
[37:21 - 37:22] planejar
[37:22 - 37:22] essa
[37:22 - 37:23] execução
[37:23 - 37:24] depois ele vai
[37:24 - 37:25] perguntar
[37:25 - 37:26] caso tenha
[37:26 - 37:26] ele tenha
[37:26 - 37:27] alguma dúvida
[37:27 - 37:28] e aí ele vai
[37:28 - 37:29] executar
[37:29 - 37:29] de forma
[37:29 - 37:30] muito mais
[37:30 - 37:31] organizada
[37:31 - 37:31] e efetiva
[37:31 - 37:33] então agora
[37:33 - 37:33] ah
[37:33 - 37:34] e vou colocar
[37:34 - 37:35] já tenho
[37:35 - 37:37] todas as
[37:37 - 37:38] credenciais
[37:38 - 37:41] no
[37:41 - 37:43] já tenho
[37:43 - 37:44] todas as
[37:44 - 37:45] credenciais
[37:45 - 37:46] no ponto
[37:46 - 37:47] env
[37:47 - 37:47] local
[37:47 - 37:50] colocar aqui
[37:50 - 37:51] só para
[37:51 - 37:52] localizar
[37:52 - 37:53] vou falar
[37:53 - 37:53] stack
[37:53 - 37:55] para
[37:55 - 37:56] produção
[37:56 - 37:57] vamos
[37:57 - 37:58] usar
[37:58 - 38:00] aqui
[38:00 - 38:01] vamos
[38:01 - 38:01] utilizar
[38:01 - 38:02] vamos usar
[38:02 - 38:04] supabase
[38:04 - 38:05] vou pegar um
[38:05 - 38:06] valor lá
[38:06 - 38:07] que eu coloquei
[38:07 - 38:08] e
[38:08 - 38:09] também
[38:09 - 38:12] case
[38:12 - 38:12] test
[38:12 - 38:15] que é
[38:15 - 38:19] que
[38:19 - 38:21] test
[38:21 - 38:23] aqui
[38:23 - 38:24] supabase
[38:24 - 38:26] para
[38:26 - 38:26] banco
[38:26 - 38:27] de dados
[38:27 - 38:30] e
[38:30 - 38:31] case
[38:31 - 38:31] test
[38:31 - 38:35] aliás
[38:35 - 38:36] nesse momento
[38:36 - 38:36] eu não vou
[38:36 - 38:37] porque eu vou
[38:37 - 38:37] fazer só um
[38:37 - 38:38] teste local
[38:38 - 38:40] senão vai
[38:40 - 38:41] ficar muito
[38:41 - 38:41] longo
[38:41 - 38:42] por enquanto
[38:42 - 38:44] vamos
[38:44 - 38:45] criar
[38:45 - 38:46] apenas
[38:46 - 38:47] mcp
[38:47 - 38:47] local
[38:47 - 38:49] sem
[38:49 - 38:50] banco
[38:50 - 38:51] de dados
[38:51 - 38:52] e sem
[38:52 - 38:55] e sem
[38:55 - 38:55] qual que é o nome
[38:55 - 38:56] lá
[38:56 - 38:58] é
[38:58 - 38:59] cache
[38:59 - 39:01] depois
[39:01 - 39:02] não
[39:02 - 39:02] só
[39:02 - 39:03] é
[39:03 - 39:03] depois
[39:03 - 39:04] em
[39:04 - 39:05] prod
[39:05 - 39:07] usaremos
[39:07 - 39:09] supabase
[39:09 - 39:09] e
[39:09 - 39:11] case
[39:11 - 39:11] test
[39:11 - 39:14] e
[39:14 - 39:15] versal
[39:15 - 39:17] e usaremos
[39:17 - 39:19] versal
[39:19 - 39:20] para
[39:20 - 39:21] servidor
[39:21 - 39:25] ok
[39:25 - 39:26] crie o plan
[39:26 - 39:27] detalhado
[39:27 - 39:29] então
[39:29 - 39:29] agora
[39:29 - 39:30] ele vai
[39:30 - 39:31] rodar
[39:31 - 39:31] os dois
[39:31 - 39:32] agentes
[39:32 - 39:32] aliás
[39:32 - 39:32] antes
[39:32 - 39:33] ele vai
[39:33 - 39:33] gerar
[39:33 - 39:34] o plan
[39:34 - 39:35] e em
[39:35 - 39:35] seguida
[39:35 - 39:36] ele vai
[39:36 - 39:36] gerar
[39:36 - 39:37] os dois
[39:37 - 39:37] agentes
[39:37 - 39:39] três
[39:39 - 39:39] agentes
[39:39 - 39:39] agentes
[39:39 - 39:40] na verdade
[39:40 - 39:40] né
[39:40 - 39:49] é
[39:49 - 39:50] galera
[39:50 - 39:50] compartilha
[39:50 - 39:51] live
[39:51 - 39:51] que vocês
[39:51 - 39:51] estão
[39:51 - 39:52] vendo
[39:52 - 39:52] aí
[39:52 - 39:52] com
[39:52 - 39:53] grupo
[39:53 - 39:53] tal
[39:53 - 39:55] pra
[39:55 - 39:55] porque
[39:55 - 39:56] pô
[39:56 - 39:56] eu estou
[39:56 - 39:56] ensinando
[39:56 - 39:57] vocês
[39:57 - 39:57] a criar
[39:57 - 39:57] um
[39:57 - 39:58] mcp
[39:58 - 39:59] a criar
[39:59 - 40:00] um
[40:00 - 40:01] mcp
[40:01 - 40:02] profissional
[40:02 - 40:02] do cloud
[40:02 - 40:03] com a meta
[40:03 - 40:03] ads
[40:03 - 40:04] melhor que o
[40:04 - 40:04] da meta
[40:04 - 40:05] ads
[40:05 - 40:05] eu vou
[40:05 - 40:05] falar que
[40:05 - 40:06] esse mcp
[40:06 - 40:06] vai ser
[40:06 - 40:07] melhor que o
[40:07 - 40:07] da meta
[40:07 - 40:07] ads
[40:07 - 40:08] e a gente
[40:08 - 40:08] vai testar
[40:08 - 40:09] ele na
[40:09 - 40:09] prática
[40:09 - 40:10] porque
[40:10 - 40:11] primeiro
[40:11 - 40:11] eu vou
[40:11 - 40:12] perguntar
[40:12 - 40:13] pra ele
[40:13 - 40:13] uma coisa
[40:13 - 40:13] utilizando
[40:13 - 40:14] mcp
[40:14 - 40:14] padrão
[40:14 - 40:15] da meta
[40:15 - 40:16] e depois
[40:16 - 40:16] eu vou
[40:16 - 40:17] utilizar
[40:17 - 40:17] o meu
[40:17 - 40:18] próprio
[40:18 - 40:18] mcp
[40:18 - 40:19] e vocês
[40:19 - 40:19] vão
[40:19 - 40:19] ver
[40:19 - 40:20] que
[40:20 - 40:30] ele pesquisou
[40:30 - 40:31] que o mcp
[40:31 - 40:31] não existe
[40:31 - 40:32] até porque
[40:32 - 40:32] é isso
[40:32 - 40:32] que a gente
[40:32 - 40:33] vai criar
[40:33 - 40:34] então
[40:34 - 40:34] ele está
[40:34 - 40:35] agora
[40:35 - 40:36] ele já
[40:36 - 40:37] ativou
[40:37 - 40:38] o agente
[40:38 - 40:39] então
[40:39 - 40:39] ele já
[40:39 - 40:40] está rodando
[40:40 - 40:41] ele já
[40:41 - 40:41] spawnou
[40:41 - 40:42] três agentes
[40:42 - 40:44] não
[40:44 - 40:45] dois agentes
[40:45 - 40:45] ele spawnou
[40:45 - 40:46] dois agentes
[40:46 - 40:46] por enquanto
[40:46 - 40:47] então
[40:47 - 40:49] só o terceiro
[40:49 - 40:49] que ele falou
[40:49 - 40:50] que spawnar
[40:50 - 40:50] ainda não
[40:50 - 40:51] spawnou
[40:51 - 40:52] então
[40:52 - 40:52] agora
[40:52 - 40:52] vamos
[40:52 - 40:53] aguardar
[40:53 - 40:53] deixa eu ver
[40:53 - 40:54] o que ele fez
[40:54 - 40:54] aqui
[40:54 - 40:55] cloud
[40:55 - 40:56] want
[40:56 - 40:56] yes
[40:56 - 40:57] ele só
[40:57 - 40:57] pediu
[40:57 - 40:58] permissão
[40:58 - 40:58] pra acessar
[40:58 - 40:59] uma url
[40:59 - 41:00] yes
[41:00 - 41:01] yes
[41:01 - 41:02] deixa eu ver
[41:02 - 41:02] ele criou
[41:02 - 41:03] alguma coisa
[41:03 - 41:03] aqui
[41:03 - 41:04] settings
[41:04 - 41:04] local
[41:04 - 41:05] settings
[41:05 - 41:06] agents
[41:06 - 41:07] deixa eu
[41:07 - 41:07] autorizar
[41:07 - 41:08] aqui
[41:08 - 41:08] tudo
[41:08 - 41:11] que são
[41:11 - 41:12] urls
[41:12 - 41:12] de pesquisa
[41:12 - 41:14] depois
[41:14 - 41:14] pra facilitar
[41:14 - 41:15] a gente
[41:15 - 41:16] pode
[41:16 - 41:17] incluir
[41:17 - 41:18] domínios
[41:18 - 41:19] que o cloud
[41:19 - 41:20] pode pesquisar
[41:20 - 41:20] e aí
[41:20 - 41:21] com isso
[41:21 - 41:22] ele vai
[41:22 - 41:23] ele ganha
[41:23 - 41:24] ele não
[41:24 - 41:24] precisa
[41:24 - 41:25] ficar pedindo
[41:25 - 41:25] permissão
[41:25 - 41:26] toda hora
[41:26 - 41:26] aqui
[41:26 - 41:29] então
[41:29 - 41:30] só
[41:30 - 41:31] autorizando
[41:31 - 41:31] o que ele
[41:31 - 41:32] tá fazendo
[41:32 - 41:34] agora
[41:34 - 41:35] ele spawnou
[41:35 - 41:35] três agentes
[41:35 - 41:36] então
[41:36 - 41:37] e tá rodando
[41:37 - 41:37] já agentes
[41:37 - 41:38] em paralelo
[41:38 - 41:40] pra depois
[41:40 - 41:40] criar
[41:40 - 41:41] o plano
[41:41 - 41:42] de implementação
[41:42 - 41:55] bora
[41:55 - 41:55] todo mundo
[41:55 - 41:56] aí
[41:56 - 41:56] compartilha
[41:56 - 41:57] esse link
[41:57 - 41:58] que esse
[41:58 - 41:58] conteúdo
[41:58 - 41:59] é premium
[41:59 - 42:01] inclusive
[42:01 - 42:01] eu vou
[42:01 - 42:02] esse conteúdo
[42:02 - 42:02] galera
[42:02 - 42:03] vou deixar
[42:03 - 42:03] lá no
[42:03 - 42:04] cloud
[42:04 - 42:04] code
[42:04 - 42:04] arquitet
[42:04 - 42:05] porque é o
[42:05 - 42:05] conteúdo
[42:05 - 42:06] que já
[42:06 - 42:06] me pediram
[42:06 - 42:07] me pedem
[42:07 - 42:08] toda hora
[42:08 - 42:08] na verdade
[42:08 - 42:09] e aí
[42:09 - 42:10] vai ficar
[42:10 - 42:12] disponível
[42:12 - 42:13] pra quem é
[42:13 - 42:13] do cloud
[42:13 - 42:13] code
[42:13 - 42:14] arquitet
[42:14 - 42:16] criando
[42:16 - 42:17] o MCP
[42:17 - 42:18] o nome vai ser
[42:18 - 42:18] criando MCP
[42:18 - 42:19] da meta
[42:19 - 42:20] melhor que o MCP
[42:20 - 42:20] da meta
[42:20 - 42:27] ele tá buscando
[42:27 - 42:27] frente
[42:27 - 42:28] barará
[42:28 - 42:31] agora ele tá buscando
[42:31 - 42:32] MCP inspector
[42:32 - 42:34] que é uma
[42:34 - 42:35] funcionalidade top
[42:35 - 42:36] que a gente vai utilizar
[42:36 - 42:38] pra testar na prática
[42:50 - 42:55] ok
[42:55 - 42:56] deixa eu ver só
[42:56 - 42:57] se vocês estão
[42:57 - 42:58] conseguindo ver
[42:58 - 42:58] tudo aí
[42:58 - 42:58] então
[42:58 - 43:01] model context protocol
[43:01 - 43:01] ele tá vendo
[43:01 - 43:02] você consegue ver
[43:02 - 43:03] as urls
[43:03 - 43:03] que ele tá
[43:03 - 43:04] pesquisando
[43:04 - 43:08] deixa eu ver
[43:08 - 43:09] se
[43:09 - 43:11] por que ele tá
[43:11 - 43:11] pedindo
[43:11 - 43:11] ah
[43:11 - 43:12] ask
[43:12 - 43:13] npm
[43:13 - 43:14] git commit
[43:14 - 43:14] git push
[43:14 - 43:15] git pub
[43:15 - 43:16] ah
[43:16 - 43:16] webfit
[43:16 - 43:17] tá vendo
[43:17 - 43:19] sacola
[43:19 - 43:19] vou tirar
[43:19 - 43:20] esse treco
[43:20 - 43:20] daqui
[43:20 - 43:22] mas agora
[43:22 - 43:22] não vai
[43:22 - 43:23] não vai
[43:23 - 43:24] se aplicar
[43:24 - 43:24] ele
[43:24 - 43:26] depois eu tenho
[43:26 - 43:26] que reiniciar
[43:26 - 43:27] a sessão
[43:27 - 43:28] mas com isso
[43:28 - 43:28] ele vai parar
[43:28 - 43:29] de ficar me pedindo
[43:29 - 43:30] permissão
[43:30 - 43:30] toda hora
[43:30 - 43:33] não agora
[43:33 - 43:34] porque como eu falei
[43:34 - 43:35] primeiro
[43:35 - 43:36] precisa
[43:36 - 43:38] quando você faz
[43:38 - 43:39] uma edição
[43:39 - 43:40] pra atualizar
[43:40 - 43:41] a sessão
[43:41 - 43:41] que você tá
[43:41 - 43:42] você tem que sair
[43:42 - 43:43] e entrar de novo
[43:43 - 43:48] esperar ele
[43:48 - 43:49] organizar tudo
[43:49 - 43:52] olha que só
[43:52 - 43:52] que interessante
[43:52 - 43:53] cada agente
[43:53 - 43:54] tá executando
[43:54 - 43:55] um executor
[43:55 - 43:56] 34 funções
[43:56 - 43:57] outro
[43:57 - 43:58] 30 funções
[43:58 - 44:02] e
[44:02 - 44:04] todos eles
[44:04 - 44:04] obterem
[44:04 - 44:05] informações
[44:05 - 44:06] atualizadas
[44:06 - 44:06] que através disso
[44:06 - 44:07] a gente vai gerar
[44:07 - 44:08] um spec drive
[44:08 - 44:23] olha os três agentes
[44:23 - 44:23] aqui ó
[44:23 - 44:25] que dispararam
[44:25 - 44:25] e a gente pode
[44:25 - 44:26] inclusive
[44:26 - 44:28] deixa eu ver aqui
[44:28 - 44:29] ó a gente pode
[44:29 - 44:29] inclusive
[44:29 - 44:30] ver
[44:30 - 44:31] olha a task
[44:31 - 44:32] do agente
[44:32 - 44:33] isso aqui é o que o agente
[44:33 - 44:34] tá pesquisando
[44:34 - 44:35] olha o tanto de url
[44:35 - 44:36] que ele já pesquisou
[44:36 - 44:37] pra trazer
[44:37 - 44:38] informação atualizada
[44:38 - 44:39] se a gente
[44:39 - 44:41] voltar aqui pro main
[44:41 - 44:42] e pronto
[44:42 - 44:43] ficar aqui na main
[44:43 - 44:44] por enquanto
[44:44 - 44:46] então deixa ele pesquisar
[44:46 - 44:46] aí
[44:46 - 44:47] agora ele tá
[44:47 - 44:51] tá funcionando de boa
[44:51 - 44:53] então
[44:53 - 44:54] vamos só
[44:54 - 44:55] aguardar ele
[44:55 - 44:56] finalizar
[44:56 - 44:57] essa parte
[44:57 - 44:58] vou no banheiro
[44:58 - 44:59] por enquanto
[44:59 - 45:00] só aguardar aí
[45:00 - 45:12] tá funcionando de boa
[45:12 - 45:14] e aí
[45:42 - 45:44] e aí
[46:12 - 46:33] então vamos ver
[46:33 - 46:34] o que que tá rodando
[46:34 - 46:35] aqui
[46:35 - 46:38] ele ainda tá rodando
[46:38 - 46:39] os nossos agentes
[46:39 - 46:40] vamos dar uma olhada
[46:40 - 46:41] em algum outro aqui
[46:41 - 46:44] cinco minutos
[46:44 - 46:48] vamos voltar pra main
[46:48 - 46:50] e vamos aguardar
[46:50 - 46:52] ele finalizar o processo
[46:52 - 46:53] aí de pesquisa
[46:53 - 47:12] quanto isso
[47:12 - 47:14] fazer um
[47:14 - 47:15] propaganda
[47:15 - 47:17] dia 20
[47:17 - 47:19] desse mês
[47:19 - 47:20] daqui a sete dias
[47:20 - 47:22] teremos a imersão
[47:22 - 47:25] onde
[47:25 - 47:26] a imersão
[47:26 - 47:27] agência
[47:27 - 47:28] meta ads
[47:28 - 47:29] onde nós vamos
[47:29 - 47:29] criar
[47:29 - 47:31] uma agência
[47:31 - 47:31] completa
[47:31 - 47:32] de times de agentes
[47:32 - 47:33] que vão
[47:33 - 47:34] criar
[47:34 - 47:34] pra gente
[47:34 - 47:35] campanhas
[47:35 - 47:36] land pages
[47:36 - 47:37] vai fazer
[47:37 - 47:38] tudo que você pode
[47:38 - 47:38] imaginar
[47:38 - 47:40] inclusive o plus
[47:40 - 47:41] vai ser
[47:41 - 47:41] no próximo
[47:41 - 47:42] quem entrar
[47:42 - 47:42] quem entrar
[47:42 - 47:44] já vai garantir
[47:44 - 47:45] que é a inclusão
[47:45 - 47:46] do google
[47:46 - 47:47] ads
[47:47 - 47:48] nesse
[47:48 - 47:49] dentro da
[47:49 - 47:50] da agência
[47:50 - 47:52] então aqui
[47:52 - 47:53] pegar o ultron
[47:53 - 47:56] na verdade
[47:56 - 47:57] ele é o meta
[47:57 - 48:04] o ao vivo
[48:04 - 48:05] aqui
[48:05 - 48:08] o ultron
[48:08 - 48:08] já tá aqui
[48:08 - 48:09] os agentes
[48:09 - 48:10] estão dormindo
[48:10 - 48:11] por enquanto
[48:11 - 48:13] vou ativar
[48:13 - 48:13] aqui o ultron
[48:13 - 48:14] ultron
[48:14 - 48:15] beleza
[48:15 - 48:16] ativa os agentes
[48:16 - 48:17] de análise
[48:17 - 48:17] de campanha
[48:17 - 48:18] por gentileza
[48:18 - 48:19] que a de manhã
[48:19 - 48:19] deu boom
[48:19 - 48:24] beleza
[48:24 - 48:25] mas preciso saber
[48:25 - 48:26] de qual cliente
[48:26 - 48:27] você quer que eu rode
[48:27 - 48:28] a análise
[48:28 - 48:28] qual é o slug
[48:28 - 48:29] do cliente
[48:29 - 48:30] eu quero que eu liste
[48:30 - 48:31] todos pra você escolher
[48:31 - 48:32] não
[48:32 - 48:33] pode utilizar
[48:33 - 48:34] o Bruno Bracaioli
[48:34 - 48:43] pronto
[48:43 - 48:43] a análise
[48:43 - 48:44] do Bruno Bracaioli
[48:44 - 48:45] foi enfileirada
[48:45 - 48:46] o processo
[48:46 - 48:46] é o 218
[48:46 - 48:47] FBC
[48:47 - 48:48] começam em instantes
[48:48 - 48:49] e levam alguns minutos
[48:49 - 48:51] quando terminar
[48:51 - 48:52] você pede o resultado
[48:52 - 48:53] e eu repasso
[48:53 - 48:53] os diagnósticos
[48:53 - 48:54] e métricas
[48:54 - 48:54] pra você
[48:54 - 48:56] então
[48:56 - 48:57] agora o ultron
[48:57 - 48:57] tá desativado
[48:57 - 48:58] não vai mais
[48:58 - 48:58] eu ouvir
[48:58 - 48:59] e agora
[48:59 - 49:00] a análise
[49:00 - 49:01] já começou
[49:01 - 49:02] a rodar
[49:02 - 49:04] e os agentes
[49:04 - 49:05] vão então
[49:05 - 49:05] analisar
[49:05 - 49:06] todas as campanhas
[49:06 - 49:06] ativas
[49:06 - 49:07] e trazer o resultado
[49:07 - 49:08] pra mim
[49:08 - 49:08] e depois
[49:08 - 49:10] posso usar o ultron
[49:10 - 49:12] pra me explicar
[49:12 - 49:14] o que que tá acontecendo
[49:14 - 49:15] e tudo
[49:15 - 49:15] e gerar
[49:15 - 49:16] insights
[49:16 - 49:17] e tudo mais
[49:17 - 49:18] então
[49:18 - 49:18] deixar
[49:18 - 49:19] o outro
[49:19 - 49:20] aqui pensando
[49:20 - 49:21] e é isso
[49:21 - 49:21] que a gente vai
[49:21 - 49:22] criar
[49:22 - 49:23] lá no dia
[49:23 - 49:24] 20
[49:24 - 49:25] uma
[49:25 - 49:26] agência
[49:26 - 49:28] 100%
[49:28 - 49:28] feita por
[49:28 - 49:29] inteligência artificial
[49:29 - 49:31] que você consegue
[49:31 - 49:32] conversar com ela
[49:32 - 49:33] você consegue
[49:33 - 49:34] tirar dúvida
[49:34 - 49:34] pedir pra ela
[49:34 - 49:35] criar campanha
[49:35 - 49:37] ela faz de tudo
[49:37 - 49:38] aqui por exemplo
[49:38 - 49:40] tem algumas campanhas
[49:40 - 49:41] a última aqui foi
[49:41 - 49:42] acho que tinha dado
[49:42 - 49:43] uma falha
[49:43 - 49:43] no pagamento
[49:43 - 49:44] das campanhas
[49:44 - 49:45] olha o tipo de anúncio
[49:45 - 49:46] que a IA cria
[49:46 - 49:47] isso aqui é
[49:47 - 49:48] 100% gerado
[49:48 - 49:49] com IA galera
[49:49 - 49:51] 100% gerado
[49:51 - 49:51] com IA
[49:51 - 49:52] através
[49:52 - 49:53] eu não falo
[49:53 - 49:54] eu só falo
[49:54 - 49:55] cria campanha pra mim
[49:55 - 49:55] e na verdade
[49:55 - 49:56] nesse caso aqui
[49:56 - 49:57] eu nem falo mais
[49:57 - 49:58] todo dia ele faz
[49:58 - 49:59] automática
[49:59 - 49:59] essa geração
[49:59 - 50:00] análise
[50:00 - 50:01] ele faz análise
[50:01 - 50:01] criação de campanha
[50:01 - 50:03] tudo de forma
[50:03 - 50:04] automática
[50:04 - 50:05] isso é
[50:05 - 50:06] e aí a galera
[50:06 - 50:06] vem falar
[50:06 - 50:08] não substitui
[50:08 - 50:09] o gestor de tráfego
[50:09 - 50:11] cara
[50:11 - 50:11] não substitui
[50:11 - 50:12] na boa
[50:12 - 50:13] o treco
[50:13 - 50:14] a IA faz tudo
[50:14 - 50:15] faz a
[50:15 - 50:16] eu era gestor de tráfego
[50:16 - 50:18] eu estou falando
[50:18 - 50:19] com propriedade
[50:19 - 50:20] já tive
[50:20 - 50:21] olha isso aqui
[50:21 - 50:21] para
[50:21 - 50:23] muito surreal
[50:23 - 50:24] o nível de cria
[50:24 - 50:25] de detalhe
[50:25 - 50:26] tudo com a minha cara
[50:26 - 50:28] tudo personalizado
[50:28 - 50:29] olha os agentes
[50:29 - 50:30] tudo isso
[50:30 - 50:30] a criação
[50:30 - 50:31] a copy
[50:31 - 50:32] ele cria copy
[50:32 - 50:33] ele cria
[50:33 - 50:35] ele cria
[50:35 - 50:36] a landing page
[50:36 - 50:37] faz traqueamento
[50:37 - 50:38] aqui é por exemplo
[50:38 - 50:39] a landing page
[50:39 - 50:40] que eu mostrei para vocês
[50:40 - 50:41] foi criada pelo próprio agente
[50:41 - 50:43] isso aqui é doideira demais
[50:43 - 50:44] olha aqui
[50:44 - 50:45] o agente que criou
[50:45 - 50:47] e eu posso pedir
[50:47 - 50:48] para ele analisar
[50:48 - 50:50] e eu posso pedir
[50:50 - 50:51] para ele fazer
[50:51 - 50:52] ajustes pontuais
[50:52 - 50:54] ao invés de ser
[50:54 - 50:54] esse
[50:54 - 50:55] esse pare de ser babá
[50:55 - 50:56] eu posso pedir
[50:56 - 50:57] para ele trocar
[50:57 - 50:58] tudo isso
[50:58 - 50:59] usando o comando
[50:59 - 51:00] certo
[51:00 - 51:01] então
[51:01 - 51:03] é
[51:03 - 51:04] só para vocês verem
[51:04 - 51:06] que o futuro
[51:06 - 51:07] isso aqui não é o futuro
[51:07 - 51:08] isso aqui é o agora
[51:08 - 51:09] quem ficar
[51:09 - 51:10] insistindo
[51:10 - 51:11] em fazer as coisas
[51:11 - 51:12] do jeito antigo
[51:12 - 51:14] vai ficar para trás
[51:14 - 51:14] não tem jeito
[51:14 - 51:15] então
[51:15 - 51:16] aqui os agentes
[51:16 - 51:17] ainda estão trabalhando
[51:17 - 51:19] esperar
[51:19 - 51:20] concluir
[51:20 - 51:22] a análise
[51:22 - 51:24] mas é só
[51:24 - 51:24] para mostrar
[51:24 - 51:24] para vocês
[51:24 - 51:25] um pouco
[51:25 - 51:26] da interface
[51:26 - 51:27] e
[51:27 - 51:27] depois
[51:27 - 51:28] eu vou conectar
[51:28 - 51:29] esse MCP
[51:29 - 51:30] que a gente está criando
[51:30 - 51:31] dentro
[51:31 - 51:33] desse projeto
[51:33 - 51:33] e aí
[51:33 - 51:34] a gente vai poder
[51:34 - 51:35] ter um funil
[51:35 - 51:35] que a minha ideia
[51:35 - 51:36] que eu queria
[51:36 - 51:37] era ter um funil
[51:37 - 51:39] de eventos
[51:39 - 51:39] então
[51:39 - 51:40] o Ultron
[51:40 - 51:41] vai analisar
[51:41 - 51:42] quantas landpages
[51:42 - 51:43] quantos
[51:43 - 51:44] add to cart
[51:44 - 51:44] quanto
[51:44 - 51:46] quanto
[51:46 - 51:47] porcheis
[51:47 - 51:47] enfim
[51:47 - 51:48] e aí ele vai
[51:48 - 51:49] identificar
[51:49 - 51:50] gargalos no processo
[51:50 - 51:50] ele vai falar
[51:50 - 51:51] pô
[51:51 - 51:52] tem um negócio
[51:52 - 51:53] esquisito aqui
[51:53 - 51:54] melhor a gente analisar
[51:54 - 51:54] ver o que que é
[51:54 - 51:55] então
[51:55 - 51:57] tudo isso
[51:57 - 51:58] utilizando
[51:58 - 51:59] só que aí
[51:59 - 51:59] beleza
[51:59 - 52:00] só que pô
[52:00 - 52:00] eu falei
[52:00 - 52:01] eu quero fazer isso
[52:01 - 52:02] aí eu fui pesquisar
[52:02 - 52:03] o MCP
[52:03 - 52:04] o MCP da meta
[52:04 - 52:05] não permite
[52:05 - 52:06] obter esse tipo
[52:06 - 52:06] de dado
[52:06 - 52:07] então
[52:07 - 52:08] a gente cria o nosso
[52:08 - 52:09] se a meta não fornece
[52:09 - 52:10] a gente cria o nosso próprio
[52:10 - 52:11] sem problema
[52:11 - 52:13] só aguardar
[52:13 - 52:13] o Claudião
[52:13 - 52:14] finalizar
[52:14 - 52:27] vou perguntar
[52:27 - 52:28] para ele aqui
[52:28 - 52:29] se você quiser
[52:29 - 52:30] o Claudio está gerando
[52:30 - 52:31] mas está demorando um pouco
[52:31 - 52:32] eu vou falar assim
[52:32 - 52:32] BTW
[52:32 - 52:34] traço BTW
[52:34 - 52:35] travou
[52:35 - 52:36] meu amigo
[52:36 - 52:39] ou
[52:39 - 52:41] alguma
[52:41 - 52:42] task
[52:42 - 52:44] está demorando
[52:44 - 52:45] assim
[52:45 - 52:47] ele vai responder
[52:47 - 52:47] para mim
[52:47 - 52:48] o mesmo Claudio
[52:48 - 52:49] que está executando
[52:49 - 52:50] essas ações
[52:50 - 52:51] coordenando
[52:51 - 52:51] ele que vai responder
[52:51 - 52:52] em paralelo
[52:52 - 52:54] sem travar
[52:54 - 52:55] a task principal
[52:55 - 52:56] então isso
[52:56 - 52:56] ó
[52:56 - 52:57] o que
[52:57 - 52:58] não travei
[52:58 - 52:59] está tudo normal
[52:59 - 53:00] ele falou
[53:00 - 53:01] o que aconteceu
[53:01 - 53:02] lancei 3 agentes
[53:02 - 53:03] pesquisas em paralelo
[53:03 - 53:04] eles levaram
[53:04 - 53:04] darará
[53:04 - 53:05] são pesquisas pesadas
[53:05 - 53:06] 30 buscas
[53:06 - 53:08] 2 já voltaram
[53:08 - 53:09] com relatórios completos
[53:09 - 53:10] então status
[53:10 - 53:11] é 2 de 3
[53:11 - 53:12] concluída com sucesso
[53:12 - 53:13] a terceira meta marketing
[53:13 - 53:15] api precisa ser refeita
[53:15 - 53:16] porque o resultado
[53:16 - 53:17] que o resultado se perdeu
[53:17 - 53:18] por um erro de infra
[53:18 - 53:19] não por demora
[53:19 - 53:22] o próximo passo
[53:22 - 53:23] do agente principal
[53:23 - 53:26] será relançar a pesquisa da meta API
[53:26 - 53:28] e depois partir para a fase de análise
[53:28 - 53:31] do design do spec driving plan
[53:31 - 53:32] nada travado
[53:32 - 53:33] só uma
[53:33 - 53:34] então um agente comeu bola
[53:34 - 53:35] falhou
[53:35 - 53:37] e ele mandou ele refazer
[53:37 - 53:38] ele analisou
[53:38 - 53:39] o resultado da pesquisa
[53:39 - 53:39] e falou
[53:39 - 53:41] tá uma bosta
[53:41 - 53:41] faz de novo
[53:41 - 53:43] então agora
[53:43 - 53:44] vamos voltar aqui
[53:44 - 53:45] deixa eu
[53:45 - 53:48] como é que a gente volta aqui mesmo
[53:48 - 53:49] é só da ESC
[53:49 - 53:51] ó
[53:51 - 53:52] todos os três
[53:52 - 53:53] agente pesquisa
[53:53 - 53:54] retornaram
[53:54 - 53:54] completamente
[53:54 - 53:55] e citei
[53:55 - 53:56] o back-end report
[53:56 - 53:58] agora eu tenho
[53:58 - 53:59] uma fundação
[53:59 - 54:01] sólida
[54:01 - 54:03] sobre marketing
[54:03 - 54:04] API 25
[54:04 - 54:05] fluxo de autentificação
[54:05 - 54:05] 2.0
[54:05 - 54:06] login for business
[54:06 - 54:08] e MCP server
[54:08 - 54:09] construction
[54:09 - 54:10] ok
[54:10 - 54:11] então vamos lá
[54:11 - 54:12] agora ele vai fazer
[54:12 - 54:13] as perguntas
[54:13 - 54:14] para poder seguir
[54:14 - 54:15] com o spec
[54:15 - 54:17] então qual o escopo
[54:17 - 54:17] de ferramentas
[54:17 - 54:19] read gestão segura
[54:19 - 54:19] vamos ver
[54:19 - 54:20] leitura completa
[54:20 - 54:21] de contas
[54:21 - 54:22] campanhas
[54:22 - 54:23] escrita de gestão
[54:23 - 54:24] criar editar
[54:24 - 54:24] pausar
[54:24 - 54:24] writes
[54:24 - 54:25] curiados
[54:25 - 54:26] como pay
[54:26 - 54:27] como pausage
[54:27 - 54:29] operações destrutivas
[54:29 - 54:30] e operações destrutivas
[54:30 - 54:31] exigem
[54:31 - 54:32] confirm
[54:32 - 54:33] vai ser
[54:33 - 54:34] read gestão segura
[54:34 - 54:35] deixa eu ver
[54:35 - 54:35] acima
[54:35 - 54:36] criar criativos
[54:36 - 54:37] upload de imagem
[54:37 - 54:37] vídeo
[54:37 - 54:38] pixel
[54:38 - 54:40] vamos por enquanto
[54:40 - 54:41] só nesse
[54:41 - 54:43] token estático
[54:43 - 54:44] no envy
[54:44 - 54:45] aqui
[54:45 - 54:49] alt 2 completo
[54:49 - 54:49] embutido
[54:49 - 54:50] no MCP
[54:50 - 54:51] vai ser
[54:51 - 54:52] alt 2 completo
[54:52 - 54:53] embutido
[54:53 - 54:53] no MCP
[54:53 - 54:54] Python
[54:55 - 54:55] desacupado
[54:55 - 54:56] no transport
[54:56 - 54:57] vai ser
[54:57 - 54:57] local
[54:57 - 54:58] Python
[54:58 - 54:59] com lógica
[54:59 - 54:59] de domínio
[54:59 - 55:01] Python local
[55:01 - 55:02] estreita
[55:02 - 55:03] na versão
[55:03 - 55:04] desacupado
[55:04 - 55:04] no transport
[55:04 - 55:05] vai ser esse aqui
[55:05 - 55:06] porque
[55:06 - 55:08] quando você vai criar
[55:08 - 55:08] um MCP
[55:08 - 55:09] ele roda diferente
[55:09 - 55:11] local e na versão
[55:11 - 55:13] são coisas diferentes
[55:13 - 55:14] tem que fazer
[55:14 - 55:15] uma mudança
[55:15 - 55:15] depois
[55:15 - 55:16] fazer uma refaturação
[55:16 - 55:17] para usar
[55:17 - 55:17] como
[55:17 - 55:18] em produção
[55:18 - 55:21] modelo de contas
[55:21 - 55:22] para
[55:22 - 55:23] conta única
[55:23 - 55:23] própria
[55:23 - 55:24] conta
[55:24 - 55:24] recomend
[55:24 - 55:25] multi client
[55:25 - 55:26] desde
[55:26 - 55:27] já modela
[55:27 - 55:28] múltiplos clientes
[55:28 - 55:29] business
[55:29 - 55:29] como track
[55:29 - 55:30] provider
[55:30 - 55:30] system
[55:30 - 55:31] user
[55:31 - 55:31] business
[55:31 - 55:32] super cliente
[55:32 - 55:33] mais robusto
[55:33 - 55:33] mas existe
[55:33 - 55:34] persistência
[55:34 - 55:34] de token
[55:34 - 55:35] conflita
[55:35 - 55:35] com 100
[55:35 - 55:36] bancos de dados
[55:36 - 55:37] no escopo
[55:37 - 55:37] atual
[55:37 - 55:38] faz sentido
[55:38 - 55:39] eu tinha esquecido
[55:39 - 55:40] desse detalhe
[55:40 - 55:41] foi
[55:41 - 55:41] eu tinha falado
[55:41 - 55:42] para não ter
[55:42 - 55:43] bancos de dados
[55:43 - 55:44] para justamente
[55:44 - 55:44] só testar
[55:44 - 55:45] o fluxo
[55:45 - 55:46] aqui
[55:46 - 55:49] pensar
[55:49 - 55:50] interface
[55:50 - 55:52] distrata
[55:52 - 55:53] para no prod
[55:53 - 55:53] exportar
[55:53 - 55:53] vários
[55:53 - 55:54] então
[55:54 - 55:55] tá bom
[55:55 - 55:55] vai ser
[55:55 - 55:55] esse aqui
[55:55 - 55:56] provavelmente
[55:56 - 55:56] ele vai
[55:56 - 55:57] pedir para eu
[55:57 - 55:57] atualizar
[55:57 - 55:58] a primeira
[55:58 - 56:00] coisa que eu falei
[56:00 - 56:00] no início
[56:00 - 56:02] porque ela vai
[56:02 - 56:02] conflitar
[56:02 - 56:03] com a terceira
[56:03 - 56:03] mas vamos ver
[56:03 - 56:04] se ele consegue
[56:04 - 56:04] resolver
[56:04 - 56:05] só ele mesmo
[56:05 - 56:32] então ele falou
[56:32 - 56:32] as suas decisões
[56:32 - 56:34] estão travadas
[56:34 - 56:34] tipo
[56:34 - 56:34] travado
[56:34 - 56:35] de um sentido
[56:35 - 56:36] de fixo
[56:36 - 56:36] né
[56:36 - 57:02] então ele tá falando
[57:02 - 57:02] só
[57:02 - 57:04] que ele vai
[57:04 - 57:05] fazer diferente
[57:05 - 57:05] no início
[57:05 - 57:06] para
[57:06 - 57:07] para fazer
[57:07 - 57:08] de teste
[57:08 - 57:09] local
[57:09 - 57:09] e depois
[57:09 - 57:10] quando for
[57:10 - 57:11] a real
[57:11 - 57:12] a implementação
[57:12 - 57:13] para a Supabase
[57:13 - 57:14] para a Supabase
[57:14 - 57:14] não
[57:14 - 57:15] para a Versa
[57:15 - 57:16] aí a gente vai ter
[57:16 - 57:16] o Supabase
[57:16 - 57:17] vai ter
[57:17 - 57:19] o Multitenant
[57:19 - 57:19] que é para você
[57:19 - 57:20] ter vários usuários
[57:20 - 57:20] e aí ele fica
[57:20 - 57:21] de fato
[57:21 - 57:22] um produto
[57:22 - 57:23] algo comercial
[57:23 - 57:24] que você pode
[57:24 - 57:26] até vender
[57:26 - 57:26] essa natura
[57:26 - 57:27] enfim
[57:27 - 57:28] então
[57:28 - 57:29] então só
[57:29 - 57:29] agora ele vai
[57:29 - 57:30] criar o Spec
[57:30 - 57:32] e depois
[57:32 - 57:33] eu vou encerrar
[57:33 - 57:34] essa sessão
[57:34 - 57:36] para justamente
[57:36 - 57:37] limpar o conteúdo
[57:37 - 57:38] dela
[57:38 - 57:39] e apenas
[57:39 - 57:40] e criar
[57:40 - 57:41] o novo Spec
[57:41 - 57:41] em Waves
[57:41 - 57:42] de implementação
[57:42 - 57:43] tá
[57:43 - 57:44] pra quê?
[57:44 - 57:45] pra gente ter
[57:45 - 57:45] certeza
[57:45 - 57:46] que cada passo
[57:46 - 57:47] ele vai utilizar
[57:47 - 57:49] a máxima capacidade
[57:49 - 57:49] da
[57:49 - 57:51] dele
[57:51 - 57:52] e não
[57:52 - 57:53] porque na verdade
[57:53 - 57:53] é o seguinte
[57:53 - 57:54] vamos lá
[57:54 - 57:54] qual é o problema
[57:54 - 57:55] quando você tem
[57:55 - 57:57] uma sessão
[57:57 - 57:58] muito longa
[57:58 - 57:58] então você fala
[57:58 - 57:59] você começa a conversar
[57:59 - 57:59] com o Cloud
[57:59 - 58:00] ele vai
[58:00 - 58:01] juntando tokens
[58:01 - 58:02] a cada turno
[58:02 - 58:03] que é uma conversa
[58:03 - 58:04] entre você e ele
[58:04 - 58:05] esses tokens
[58:05 - 58:06] vão acumulando
[58:06 - 58:07] então ele
[58:07 - 58:08] é sempre
[58:08 - 58:09] reenviado em peso
[58:09 - 58:09] pra
[58:09 - 58:11] o Cloud
[58:11 - 58:12] ter contexto
[58:12 - 58:13] quando esse contexto
[58:13 - 58:14] se acumula demais
[58:14 - 58:15] muitas informações
[58:15 - 58:15] que você tem
[58:15 - 58:16] lá no começo
[58:16 - 58:18] ou lá no meio
[58:18 - 58:18] se perde
[58:18 - 58:19] tá
[58:19 - 58:20] tem até um termo
[58:20 - 58:21] até um artigo
[58:21 - 58:21] chama
[58:21 - 58:22] lost in the middle
[58:22 - 58:23] lost in the middle
[58:23 - 58:24] perdido no meio
[58:24 - 58:25] que quando tá muito
[58:25 - 58:26] grande o contexto
[58:26 - 58:26] o Cloud
[58:26 - 58:27] se esquece das coisas
[58:27 - 58:27] então
[58:27 - 58:29] sempre bom você manter
[58:29 - 58:29] deixa eu ver
[58:29 - 58:30] o que ele tá falando
[58:30 - 58:30] aqui
[58:30 - 58:31] verificação
[58:31 - 58:36] deixa eu ver aqui
[58:36 - 58:37] se ele já criou
[58:37 - 58:38] o plan
[58:38 - 58:39] acho que não
[58:39 - 58:40] então
[58:40 - 58:41] verification
[58:41 - 58:48] mcp.json
[58:48 - 58:49] registration
[58:49 - 58:50] project scope
[58:50 - 58:51] studio
[58:51 - 58:51] ele tá usando
[58:51 - 58:52] studio
[58:52 - 58:52] beleza
[58:52 - 58:54] versão
[58:54 - 58:54] futura
[58:54 - 58:55] path
[58:55 - 58:57] aqui
[58:57 - 58:58] tá
[58:58 - 58:58] ele deixa
[58:58 - 58:59] ele vou
[58:59 - 58:59] autorizar
[58:59 - 59:00] porque ele
[59:00 - 59:00] esse aqui
[59:00 - 59:01] é só a criação
[59:01 - 59:01] do plan
[59:01 - 59:09] e também
[59:09 - 59:10] galera
[59:10 - 59:10] aproveitar
[59:10 - 59:11] compartilhar
[59:11 - 59:12] com vocês
[59:12 - 59:16] aqui no
[59:16 - 59:17] linkedin
[59:17 - 59:19] que eu já postei
[59:19 - 59:20] o meu certificado
[59:20 - 59:23] mas
[59:23 - 59:25] só
[59:25 - 59:26] deixa eu ver
[59:26 - 59:26] aqui
[59:26 - 59:27] experimento
[59:27 - 59:30] vir aqui
[59:30 - 59:31] no meu perfil
[59:31 - 59:32] e mostrar pra vocês
[59:32 - 59:33] o meu certificado
[59:33 - 59:34] do
[59:34 - 59:35] ccaf
[59:35 - 59:43] é
[59:43 - 59:43] tem que estar
[59:43 - 59:44] em competência
[59:44 - 59:51] exibir credencial
[59:51 - 59:53] então
[59:53 - 59:54] esse aqui
[59:54 - 59:55] é o meu certificado
[59:55 - 59:55] é da própria
[59:55 - 59:56] Antropic
[59:56 - 59:57] é a única
[59:57 - 59:57] certificação
[59:57 - 59:58] oficial
[59:58 - 59:59] da Antropic
[59:59 - 01:00:00] ok
[01:00:00 - 01:00:01] e
[01:00:01 - 01:00:03] se você quiser
[01:00:03 - 01:00:03] obter
[01:00:03 - 01:00:04] essa certificação
[01:00:04 - 01:00:06] não é fácil
[01:00:06 - 01:00:06] a prova
[01:00:06 - 01:00:07] é bem difícil
[01:00:07 - 01:00:08] a prova
[01:00:08 - 01:00:09] dependendo
[01:00:09 - 01:00:10] do seu caso
[01:00:10 - 01:00:11] você não consegue
[01:00:11 - 01:00:12] traduzi-la
[01:00:12 - 01:00:12] na hora
[01:00:12 - 01:00:12] mas
[01:00:12 - 01:00:13] ela
[01:00:13 - 01:00:15] ela é totalmente
[01:00:15 - 01:00:16] você pode realizar
[01:00:16 - 01:00:16] essa prova
[01:00:16 - 01:00:17] e passar
[01:00:17 - 01:00:18] o risco é
[01:00:18 - 01:00:20] se você não se preparar
[01:00:20 - 01:00:20] corretamente
[01:00:20 - 01:00:21] pra essa prova
[01:00:21 - 01:00:22] você
[01:00:22 - 01:00:23] não vai poder
[01:00:23 - 01:00:24] fazê-la
[01:00:24 - 01:00:25] novamente
[01:00:25 - 01:00:26] durante
[01:00:26 - 01:00:27] seis meses
[01:00:27 - 01:00:27] então
[01:00:27 - 01:00:27] você
[01:00:27 - 01:00:29] tentou fazer a prova
[01:00:29 - 01:00:29] não passou
[01:00:29 - 01:00:31] demora seis meses
[01:00:31 - 01:00:32] pra você conseguir
[01:00:32 - 01:00:32] fazer de novo
[01:00:32 - 01:00:33] e sem falar que
[01:00:33 - 01:00:34] pra você fazer
[01:00:34 - 01:00:35] essa prova
[01:00:35 - 01:00:36] você precisa
[01:00:36 - 01:00:37] fazer através
[01:00:37 - 01:00:38] de uma
[01:00:38 - 01:00:39] empresa
[01:00:39 - 01:00:39] partner
[01:00:39 - 01:00:40] da Antropic
[01:00:40 - 01:00:41] e a minha empresa
[01:00:41 - 01:00:42] é partner
[01:00:42 - 01:00:44] da Antropic
[01:00:44 - 01:00:44] então
[01:00:44 - 01:00:46] eu tô lançando
[01:00:46 - 01:00:47] por causa disso
[01:00:47 - 01:00:48] por ter conseguido
[01:00:48 - 01:00:48] essa credencial
[01:00:48 - 01:00:49] foi difícil
[01:00:49 - 01:00:49] eu me dediquei
[01:00:49 - 01:00:50] bastante
[01:00:50 - 01:00:51] eu tô lançando
[01:00:51 - 01:00:53] um treinamento
[01:00:53 - 01:00:54] 100%
[01:00:54 - 01:00:55] focado
[01:00:55 - 01:00:55] em
[01:00:55 - 01:00:56] quem quer
[01:00:56 - 01:00:58] se fechar
[01:00:58 - 01:00:58] aqui esquisito
[01:00:58 - 01:00:59] nada a ver
[01:00:59 - 01:01:01] um bug
[01:01:01 - 01:01:04] eu
[01:01:04 - 01:01:06] criei
[01:01:06 - 01:01:07] nossa
[01:01:07 - 01:01:08] que coisa esquisita
[01:01:08 - 01:01:11] não era pra estar aí
[01:01:11 - 01:01:12] mas beleza
[01:01:12 - 01:01:13] eu criei
[01:01:13 - 01:01:14] um treinamento
[01:01:14 - 01:01:15] uma comunidade
[01:01:15 - 01:01:16] eu criei
[01:01:16 - 01:01:17] uma própria
[01:01:17 - 01:01:18] plataforma
[01:01:18 - 01:01:19] que gera
[01:01:19 - 01:01:20] simulados
[01:01:20 - 01:01:21] pra
[01:01:21 - 01:01:22] quem
[01:01:22 - 01:01:23] quiser
[01:01:23 - 01:01:24] obter a
[01:01:24 - 01:01:24] certificação
[01:01:24 - 01:01:25] do CCAF
[01:01:25 - 01:01:26] e
[01:01:26 - 01:01:27] essa
[01:01:27 - 01:01:28] prova
[01:01:28 - 01:01:29] do CCAF
[01:01:29 - 01:01:30] ela tem
[01:01:30 - 01:01:31] aqui no site
[01:01:31 - 01:01:31] ela tem
[01:01:31 - 01:01:32] eu passo
[01:01:32 - 01:01:32] e coloco
[01:01:32 - 01:01:33] mais informações
[01:01:33 - 01:01:34] são seis cenários
[01:01:34 - 01:01:35] que são
[01:01:35 - 01:01:36] cobrados
[01:01:36 - 01:01:37] agente do suporte
[01:01:37 - 01:01:38] ao cliente
[01:01:38 - 01:01:39] sistema de pesquisa
[01:01:39 - 01:01:40] multi-agent
[01:01:40 - 01:01:41] cloud code
[01:01:41 - 01:01:42] para fluxo
[01:01:42 - 01:01:43] de trabalho
[01:01:43 - 01:01:44] isso aqui é de
[01:01:44 - 01:01:44] por exemplo
[01:01:44 - 01:01:44] você
[01:01:44 - 01:01:47] edita
[01:01:47 - 01:01:48] algum arquivo
[01:01:48 - 01:01:48] já vai para
[01:01:48 - 01:01:49] produção
[01:01:49 - 01:01:49] e tal
[01:01:49 - 01:01:50] então é
[01:01:50 - 01:01:51] mais focada
[01:01:51 - 01:01:52] em fluxo
[01:01:52 - 01:01:53] de workflow
[01:01:53 - 01:01:53] do dia a dia
[01:01:53 - 01:01:55] geração de código
[01:01:55 - 01:01:55] com cloud code
[01:01:55 - 01:01:56] produtividade
[01:01:56 - 01:01:57] do desenvolvedor
[01:01:57 - 01:01:57] com cloud code
[01:01:57 - 01:01:58] extração de dados
[01:01:58 - 01:01:59] estruturados
[01:01:59 - 01:02:00] então
[01:02:00 - 01:02:01] esse treinamento
[01:02:01 - 01:02:02] aqui é um treinamento
[01:02:02 - 01:02:02] premium
[01:02:02 - 01:02:03] tá
[01:02:03 - 01:02:04] é pra quem
[01:02:04 - 01:02:05] quer obter
[01:02:05 - 01:02:06] a certificação
[01:02:06 - 01:02:07] da Antropic
[01:02:07 - 01:02:07] é uma
[01:02:07 - 01:02:08] certificação
[01:02:08 - 01:02:09] extremamente
[01:02:09 - 01:02:09] valorizada
[01:02:09 - 01:02:10] o mercado
[01:02:10 - 01:02:11] não tem
[01:02:11 - 01:02:12] ninguém
[01:02:12 - 01:02:13] com essa
[01:02:13 - 01:02:13] certificação
[01:02:13 - 01:02:14] no Brasil
[01:02:14 - 01:02:14] são menos
[01:02:14 - 01:02:15] de 100 pessoas
[01:02:15 - 01:02:16] e as empresas
[01:02:16 - 01:02:17] querem
[01:02:17 - 01:02:19] pessoas
[01:02:19 - 01:02:20] que têm
[01:02:20 - 01:02:20] essa certificação
[01:02:20 - 01:02:21] e
[01:02:21 - 01:02:23] o valor
[01:02:23 - 01:02:23] é
[01:02:23 - 01:02:25] R$2.497
[01:02:25 - 01:02:26] te dá direito
[01:02:26 - 01:02:26] a um acesso
[01:02:26 - 01:02:27] de um ano
[01:02:27 - 01:02:29] onde você vai ter
[01:02:29 - 01:02:30] mentoria semanal
[01:02:30 - 01:02:31] pra você passar
[01:02:31 - 01:02:32] nesse
[01:02:32 - 01:02:32] na prova
[01:02:32 - 01:02:33] específica
[01:02:33 - 01:02:34] com conteúdo
[01:02:34 - 01:02:35] e também
[01:02:35 - 01:02:36] baseado na prova
[01:02:36 - 01:02:37] em si
[01:02:37 - 01:02:38] e
[01:02:38 - 01:02:40] além disso
[01:02:40 - 01:02:41] você ganha
[01:02:41 - 01:02:41] acesso
[01:02:41 - 01:02:42] a minha
[01:02:42 - 01:02:43] plataforma
[01:02:43 - 01:02:43] que eu criei
[01:02:43 - 01:02:45] ops
[01:02:45 - 01:02:47] que eu criei
[01:02:47 - 01:02:48] específica
[01:02:48 - 01:02:48] pra
[01:02:48 - 01:02:49] gerar
[01:02:49 - 01:02:50] simulado
[01:02:50 - 01:02:51] dessa prova
[01:02:51 - 01:02:52] então
[01:02:52 - 01:02:53] você vai clicar
[01:02:53 - 01:02:54] aqui em
[01:02:54 - 01:02:55] depois de adquirir
[01:02:55 - 01:02:55] né
[01:02:55 - 01:02:57] você clica aqui
[01:02:57 - 01:02:57] em entrar
[01:02:57 - 01:02:59] já tenho
[01:02:59 - 01:03:00] meu acesso
[01:03:00 - 01:03:07] e aqui
[01:03:07 - 01:03:07] tá
[01:03:07 - 01:03:08] então
[01:03:08 - 01:03:09] eu criei
[01:03:09 - 01:03:11] as questões
[01:03:11 - 01:03:12] que tem aqui
[01:03:12 - 01:03:13] nesse
[01:03:13 - 01:03:15] simulado
[01:03:15 - 01:03:16] são do mesmo
[01:03:16 - 01:03:17] nível
[01:03:17 - 01:03:18] do CCAF
[01:03:18 - 01:03:19] ah Bruno
[01:03:19 - 01:03:20] a Antropic
[01:03:20 - 01:03:20] tem uma prova
[01:03:20 - 01:03:21] lá
[01:03:21 - 01:03:22] pra você testar
[01:03:22 - 01:03:22] mano
[01:03:22 - 01:03:23] não vai
[01:03:23 - 01:03:24] por aquela prova
[01:03:24 - 01:03:25] aquela prova
[01:03:25 - 01:03:26] é muito fácil
[01:03:26 - 01:03:27] comparada ao CCAF
[01:03:27 - 01:03:28] é ridícula
[01:03:28 - 01:03:29] aquela prova
[01:03:29 - 01:03:30] que eles colocaram
[01:03:30 - 01:03:30] pra você testar
[01:03:30 - 01:03:31] conhecimento
[01:03:31 - 01:03:32] ela não te
[01:03:32 - 01:03:33] prepara
[01:03:33 - 01:03:33] pra você
[01:03:33 - 01:03:33] fazer
[01:03:33 - 01:03:35] e eu fiz
[01:03:35 - 01:03:35] aquela prova
[01:03:35 - 01:03:36] você tem uma noção
[01:03:36 - 01:03:37] eu fiz a prova
[01:03:37 - 01:03:37] de teste
[01:03:37 - 01:03:38] da Antropic
[01:03:38 - 01:03:39] lá deles
[01:03:39 - 01:03:40] em 20 minutos
[01:03:40 - 01:03:41] a prova
[01:03:41 - 01:03:43] real do CCAF
[01:03:43 - 01:03:43] eu demorei
[01:03:43 - 01:03:44] duas horas
[01:03:44 - 01:03:45] tá
[01:03:45 - 01:03:45] então
[01:03:45 - 01:03:46] só pra você
[01:03:46 - 01:03:47] entender o nível
[01:03:47 - 01:03:47] de dificuldade
[01:03:47 - 01:03:48] é bem diferente
[01:03:48 - 01:03:49] e
[01:03:49 - 01:03:50] sabendo
[01:03:50 - 01:03:51] sabendo disso
[01:03:51 - 01:03:52] eu criei
[01:03:52 - 01:03:53] essa plataforma
[01:03:53 - 01:03:54] que gera simulados
[01:03:54 - 01:03:55] então
[01:03:55 - 01:03:56] e também
[01:03:56 - 01:03:56] criei uma trilha
[01:03:56 - 01:03:58] de aprendizado
[01:03:58 - 01:03:59] então a pessoa
[01:03:59 - 01:04:00] ela vai
[01:04:00 - 01:04:01] percorrer
[01:04:01 - 01:04:02] essa trilha
[01:04:02 - 01:04:03] com os conteúdos
[01:04:03 - 01:04:03] e tem ainda
[01:04:03 - 01:04:04] o Ultron
[01:04:04 - 01:04:04] aqui
[01:04:04 - 01:04:05] pra
[01:04:05 - 01:04:07] a Ultron
[01:04:07 - 01:04:08] você tá me ouvindo aí?
[01:04:20 - 01:04:21] tô sim
[01:04:21 - 01:04:23] pode falar
[01:04:23 - 01:04:24] sou o Ultron
[01:04:24 - 01:04:24] seu doutor
[01:04:24 - 01:04:25] para a certificação
[01:04:25 - 01:04:26] CCAF
[01:04:26 - 01:04:27] da Antropic
[01:04:27 - 01:04:28] me diz
[01:04:28 - 01:04:30] quer praticar questões
[01:04:30 - 01:04:31] revisar algum domínio
[01:04:31 - 01:04:32] específico
[01:04:32 - 01:04:33] ou quer que eu veja
[01:04:33 - 01:04:34] como tá
[01:04:34 - 01:04:34] seu desempenho
[01:04:34 - 01:04:35] até agora?
[01:04:36 - 01:04:37] Ultron
[01:04:37 - 01:04:38] eu tenho que melhorar
[01:04:38 - 01:04:39] o seu timing
[01:04:39 - 01:04:40] e também
[01:04:40 - 01:04:40] o seu
[01:04:40 - 01:04:42] a sua forma de gravar
[01:04:42 - 01:04:42] e de ouvir
[01:04:42 - 01:04:43] tá um pouco devagar
[01:04:43 - 01:04:44] em comparação
[01:04:44 - 01:04:45] ao
[01:04:45 - 01:04:46] o outro Ultron
[01:04:46 - 01:04:47] que eu tenho
[01:04:47 - 01:04:47] em outra plataforma
[01:04:47 - 01:04:48] minha
[01:04:48 - 01:05:01] entendido
[01:05:01 - 01:05:03] mas só pra deixar claro
[01:05:03 - 01:05:04] configurações de áudio
[01:05:04 - 01:05:05] velocidade de fala
[01:05:05 - 01:05:06] e gravação
[01:05:06 - 01:05:07] são da plataforma
[01:05:07 - 01:05:08] que você usa
[01:05:08 - 01:05:08] não algo
[01:05:08 - 01:05:09] que eu controlo daqui
[01:05:09 - 01:05:11] você vai precisar
[01:05:11 - 01:05:12] ajustar isso
[01:05:12 - 01:05:12] no lado dos
[01:05:12 - 01:05:14] ele
[01:05:14 - 01:05:15] óbvio
[01:05:15 - 01:05:16] que ele não tá
[01:05:16 - 01:05:17] preparado pra falar
[01:05:17 - 01:05:17] com a de mim
[01:05:17 - 01:05:17] né
[01:05:17 - 01:05:18] que sou eu
[01:05:18 - 01:05:18] então
[01:05:18 - 01:05:20] por isso que ele falou isso
[01:05:20 - 01:05:20] tudo certo
[01:05:20 - 01:05:21] Ultron
[01:05:21 - 01:05:22] eu sou seu administrador
[01:05:22 - 01:05:23] por isso que
[01:05:23 - 01:05:24] você tá falando isso
[01:05:24 - 01:05:24] mas
[01:05:24 - 01:05:25] eu tenho essa
[01:05:25 - 01:05:26] eu que faço
[01:05:26 - 01:05:27] o seu back-end
[01:05:27 - 01:05:28] então fica tranquilo aí
[01:05:28 - 01:05:39] fico tranquilo
[01:05:39 - 01:05:40] mas preciso ser direto
[01:05:40 - 01:05:41] independente de quem seja
[01:05:41 - 01:05:42] o administrador
[01:05:42 - 01:05:43] eu não tenho acesso
[01:05:43 - 01:05:44] a configurações
[01:05:44 - 01:05:44] de back-end
[01:05:44 - 01:05:45] credenciais
[01:05:45 - 01:05:46] ou detalhes
[01:05:46 - 01:05:47] de implementação
[01:05:47 - 01:05:48] da plataforma
[01:05:48 - 01:05:49] isso fica fora
[01:05:49 - 01:05:49] do meu escopo
[01:05:49 - 01:05:50] por design
[01:05:50 - 01:05:51] o que eu faço bem
[01:05:51 - 01:05:52] é te ajudar
[01:05:52 - 01:05:53] a passar no CCAF
[01:05:53 - 01:05:54] quer começar?
[01:05:55 - 01:05:56] não, não
[01:05:56 - 01:05:57] é só isso mesmo
[01:05:57 - 01:05:57] obrigado
[01:05:57 - 01:05:58] aí você tá certo
[01:05:58 - 01:05:59] eu que me equivoquei
[01:05:59 - 01:06:08] tranquilo
[01:06:08 - 01:06:08] quando quiser estudar
[01:06:08 - 01:06:09] é só chamar
[01:06:09 - 01:06:10] estou aqui
[01:06:10 - 01:06:13] pronto
[01:06:13 - 01:06:14] já desativei ele
[01:06:14 - 01:06:15] então
[01:06:15 - 01:06:16] esse é só
[01:06:16 - 01:06:17] pra mostrar
[01:06:17 - 01:06:17] o Ultron
[01:06:17 - 01:06:19] que também tá integrado
[01:06:19 - 01:06:20] nessa plataforma
[01:06:20 - 01:06:21] então
[01:06:21 - 01:06:22] quem adquirir
[01:06:22 - 01:06:23] vai ter acesso
[01:06:23 - 01:06:24] a comunidade
[01:06:24 - 01:06:26] de alto nível
[01:06:26 - 01:06:27] porque é um produto
[01:06:27 - 01:06:27] high ticket
[01:06:27 - 01:06:29] e são pessoas
[01:06:29 - 01:06:31] que precisam
[01:06:31 - 01:06:32] dessa certificação
[01:06:32 - 01:06:33] então serão
[01:06:33 - 01:06:34] CEOs
[01:06:34 - 01:06:35] founders
[01:06:35 - 01:06:37] desenvolvedores
[01:06:37 - 01:06:38] arquitetos de software
[01:06:38 - 01:06:40] e empreendedores
[01:06:40 - 01:06:41] de forma geral
[01:06:41 - 01:06:42] que querem
[01:06:42 - 01:06:43] essa certificação
[01:06:43 - 01:06:43] pra atuar
[01:06:43 - 01:06:45] seja como consultor
[01:06:45 - 01:06:46] como desenvolvedor
[01:06:46 - 01:06:48] com o que quer que seja
[01:06:48 - 01:06:49] então
[01:06:49 - 01:06:50] é um produto
[01:06:50 - 01:06:51] que ele já está pronto
[01:06:51 - 01:06:52] já está disponível
[01:06:52 - 01:06:54] pra quem quiser adquirir
[01:06:54 - 01:06:55] e ele é
[01:06:55 - 01:06:57] especificamente
[01:06:57 - 01:06:58] focado
[01:06:58 - 01:06:59] em passar na prova
[01:06:59 - 01:07:00] beleza
[01:07:00 - 01:07:00] então
[01:07:00 - 01:07:01] recado dado
[01:07:01 - 01:07:02] enquanto
[01:07:02 - 01:07:04] ele já faz
[01:07:04 - 01:07:04] aqui a primeira
[01:07:04 - 01:07:05] implementação
[01:07:05 - 01:07:07] deixei ele tocar
[01:07:07 - 01:07:08] tá
[01:07:08 - 01:07:09] ele decidiu
[01:07:09 - 01:07:09] tocar
[01:07:09 - 01:07:10] ele tá meio
[01:07:10 - 01:07:12] com muita
[01:07:12 - 01:07:13] como é que chama
[01:07:13 - 01:07:14] quando a pessoa
[01:07:14 - 01:07:15] tá com muita
[01:07:15 - 01:07:15] iniciativa
[01:07:15 - 01:07:17] mas provavelmente
[01:07:17 - 01:07:18] ele vai parar
[01:07:18 - 01:07:18] na M1
[01:07:18 - 01:07:19] e a M2
[01:07:19 - 01:07:20] eu vou pedir
[01:07:20 - 01:07:21] pra ele criar
[01:07:21 - 01:07:22] um arquivo
[01:07:22 - 01:07:23] utilizando uma
[01:07:23 - 01:07:24] boa prática
[01:07:24 - 01:07:25] eu vou pedir
[01:07:25 - 01:07:25] pra ele criar
[01:07:25 - 01:07:26] um arquivo
[01:07:26 - 01:07:26] de notes
[01:07:26 - 01:07:28] pra ele registrar
[01:07:28 - 01:07:29] o status atual
[01:07:29 - 01:07:30] que ele fez
[01:07:30 - 01:07:32] e numa nova sessão
[01:07:32 - 01:07:32] a gente retomar
[01:07:32 - 01:07:34] com o contexto limpo
[01:07:34 - 01:07:36] isso é uma boa prática
[01:07:36 - 01:07:37] inclusive
[01:07:37 - 01:07:38] isso cai na prova
[01:07:38 - 01:07:39] do CCAF
[01:07:39 - 01:07:41] que ele fez
[01:07:41 - 01:07:42] um arquivo
[01:07:42 - 01:07:43] que ele fez
[01:07:43 - 01:07:44] um arquivo
[01:07:44 - 01:07:45] que ele fez
[01:07:45 - 01:07:45] um arquivo
[01:07:45 - 01:07:47] que ele fez
[01:07:47 - 01:07:48] um arquivo
[01:07:48 - 01:07:49] que ele fez
[01:07:49 - 01:07:50] um arquivo
[01:07:50 - 01:07:51] que ele fez
[01:07:51 - 01:07:52] um arquivo
[01:07:52 - 01:07:52] que ele fez
[01:07:52 - 01:07:53] um arquivo
[01:07:53 - 01:07:54] que ele fez
[01:07:54 - 01:07:55] um arquivo
[01:07:55 - 01:07:55] que ele fez
[01:07:55 - 01:07:56] um arquivo
[01:07:56 - 01:07:57] que ele fez
[01:07:57 - 01:07:58] um arquivo
[01:07:58 - 01:07:59] que ele fez
[01:07:59 - 01:08:00] um arquivo
[01:08:00 - 01:08:01] que ele fez
[01:08:01 - 01:08:02] um arquivo
[01:08:02 - 01:08:03] que ele fez
[01:08:03 - 01:08:04] um arquivo
[01:08:04 - 01:08:05] que ele fez
[01:08:05 - 01:08:06] um arquivo
[01:08:06 - 01:08:07] que ele fez
[01:08:07 - 01:08:07] um arquivo
[01:08:07 - 01:08:19] e ele tá
[01:08:19 - 01:08:19] deixa eu ver
[01:08:19 - 01:08:19] onde que ele tá
[01:08:19 - 01:08:20] teste
[01:08:20 - 01:08:22] infraestrutura
[01:08:22 - 01:08:31] ele tá
[01:08:31 - 01:08:32] desenvolvendo aqui
[01:08:32 - 01:08:33] MCP meta ads
[01:08:33 - 01:08:34] tá
[01:08:34 - 01:08:34] beleza
[01:08:34 - 01:09:00] se alguém tiver
[01:09:00 - 01:09:01] qualquer dúvida aí
[01:09:01 - 01:09:02] pode perguntar
[01:09:02 - 01:09:04] que esse processo
[01:09:04 - 01:09:05] aqui dele
[01:09:05 - 01:09:05] provavelmente
[01:09:05 - 01:09:05] vai demorar
[01:09:05 - 01:09:06] mais uns 5
[01:09:06 - 01:09:07] 10 minutos
[01:09:07 - 01:09:07] aí
[01:09:07 - 01:09:11] que ele fez
[01:09:11 - 01:09:11] um arquivo
[01:09:11 - 01:09:12] que ele fez
[01:09:12 - 01:09:13] um arquivo
[01:09:13 - 01:09:14] que ele fez
[01:09:14 - 01:09:15] um arquivo
[01:09:15 - 01:09:16] que ele fez
[01:09:16 - 01:09:17] um arquivo
[01:09:17 - 01:09:19] que ele fez
[01:09:19 - 01:09:19] um arquivo
[01:09:19 - 01:09:21] que ele fez
[01:09:21 - 01:09:21] um arquivo
[01:09:21 - 01:09:22] que ele fez
[01:09:22 - 01:09:23] um arquivo
[01:09:23 - 01:09:23] que ele fez
[01:09:23 - 01:09:24] um arquivo
[01:09:24 - 01:09:24] que ele fez
[01:09:24 - 01:09:25] um arquivo
[01:09:25 - 01:09:26] que ele fez
[01:09:26 - 01:09:26] um arquivo
[01:09:26 - 01:09:27] que ele fez
[01:09:27 - 01:09:27] um arquivo
[01:09:27 - 01:09:28] que ele fez
[01:09:28 - 01:09:28] um arquivo
[01:09:28 - 01:09:29] que ele fez
[01:09:29 - 01:09:30] um arquivo
[01:09:30 - 01:09:30] que ele fez
[01:09:30 - 01:09:31] um arquivo
[01:09:31 - 01:09:32] que ele fez
[01:09:32 - 01:09:33] um arquivo
[01:09:33 - 01:09:34] que ele fez
[01:09:34 - 01:09:35] um arquivo
[01:09:35 - 01:09:36] que ele fez
[01:09:36 - 01:09:36] um arquivo
[01:09:36 - 01:09:37] que ele fez
[01:09:37 - 01:09:37] um arquivo
[01:09:37 - 01:09:38] que ele fez
[01:09:38 - 01:09:38] um arquivo
[01:09:38 - 01:09:39] que ele fez
[01:09:39 - 01:09:40] um arquivo
[01:09:40 - 01:09:41] que ele fez
[01:09:41 - 01:09:41] um arquivo
[01:09:41 - 01:09:42] que ele fez
[01:09:42 - 01:09:43] um arquivo
[01:09:43 - 01:09:44] que ele fez
[01:09:44 - 01:09:44] um arquivo
[01:09:44 - 01:09:46] que ele fez
[01:09:46 - 01:09:47] um arquivo
[01:09:47 - 01:09:48] que ele fez
[01:09:48 - 01:09:49] um arquivo
[01:09:49 - 01:09:49] que ele fez
[01:09:49 - 01:09:50] um arquivo
[01:09:50 - 01:09:51] que ele fez
[01:09:51 - 01:09:51] um arquivo
[01:09:51 - 01:09:52] que ele fez
[01:09:52 - 01:09:52] um arquivo
[01:09:52 - 01:09:53] que ele fez
[01:09:53 - 01:09:53] um arquivo
[01:09:53 - 01:09:54] que ele fez
[01:09:54 - 01:09:54] um arquivo
[01:09:54 - 01:09:55] que ele fez
[01:09:55 - 01:09:55] um arquivo
[01:09:55 - 01:09:56] que ele fez
[01:09:56 - 01:09:57] um arquivo
[01:09:57 - 01:09:58] que ele fez
[01:09:58 - 01:09:59] um arquivo
[01:09:59 - 01:10:01] que ele fez
[01:10:01 - 01:10:02] um arquivo
[01:10:02 - 01:10:03] que ele fez
[01:10:03 - 01:10:04] um arquivo
[01:10:04 - 01:10:05] que ele fez
[01:10:05 - 01:10:06] um arquivo
[01:10:06 - 01:10:07] que ele fez
[01:10:07 - 01:10:08] um arquivo
[01:10:08 - 01:10:09] que ele fez
[01:10:09 - 01:10:10] um arquivo
[01:10:10 - 01:10:11] que ele fez
[01:10:11 - 01:10:12] um arquivo
[01:10:12 - 01:10:13] que ele fez
[01:10:13 - 01:10:14] um arquivo
[01:10:14 - 01:10:15] que ele fez
[01:10:15 - 01:10:16] um arquivo
[01:10:16 - 01:10:17] que ele fez
[01:10:17 - 01:10:18] um arquivo
[01:10:18 - 01:10:19] que ele fez
[01:10:19 - 01:10:20] um arquivo
[01:10:20 - 01:10:21] que ele fez
[01:10:21 - 01:10:22] um arquivo
[01:10:22 - 01:10:24] que ele fez
[01:10:24 - 01:10:25] um arquivo
[01:10:25 - 01:10:26] que ele fez
[01:10:26 - 01:10:27] um arquivo
[01:10:27 - 01:10:28] que ele fez
[01:10:28 - 01:10:29] um arquivo
[01:10:29 - 01:10:30] que ele fez
[01:10:30 - 01:10:31] um arquivo
[01:10:31 - 01:10:32] que ele fez
[01:10:32 - 01:10:33] um arquivo
[01:10:33 - 01:10:34] que ele fez
[01:10:34 - 01:10:35] um arquivo
[01:10:35 - 01:10:36] que ele fez
[01:10:36 - 01:10:37] um arquivo
[01:10:37 - 01:10:38] que ele fez
[01:10:38 - 01:10:38] um arquivo
[01:10:38 - 01:10:39] que ele fez
[01:10:39 - 01:10:39] um arquivo
[01:10:39 - 01:10:40] que ele fez
[01:10:40 - 01:10:41] um arquivo
[01:10:41 - 01:10:42] que ele fez
[01:10:42 - 01:10:43] um arquivo
[01:10:43 - 01:10:44] que ele fez
[01:10:44 - 01:10:45] um arquivo
[01:10:45 - 01:10:47] que ele fez
[01:10:47 - 01:10:48] um arquivo
[01:10:48 - 01:10:49] que ele fez
[01:10:49 - 01:10:50] um arquivo
[01:10:50 - 01:10:51] que ele fez
[01:10:51 - 01:10:52] um arquivo
[01:10:52 - 01:10:53] que ele fez
[01:10:53 - 01:10:54] um arquivo
[01:10:54 - 01:10:55] que ele fez
[01:10:55 - 01:10:56] um arquivo
[01:10:56 - 01:10:57] que ele fez
[01:10:57 - 01:10:58] um arquivo
[01:10:58 - 01:10:59] que ele fez
[01:10:59 - 01:10:59] um arquivo
[01:10:59 - 01:11:00] que ele fez
[01:11:00 - 01:11:00] um arquivo
[01:11:00 - 01:11:01] que ele fez
[01:11:01 - 01:11:01] um arquivo
[01:11:01 - 01:11:02] que ele fez
[01:11:02 - 01:11:02] um arquivo
[01:11:02 - 01:11:03] que ele fez
[01:11:03 - 01:11:04] um arquivo
[01:11:04 - 01:11:05] que ele fez
[01:11:05 - 01:11:06] um arquivo
[01:11:06 - 01:11:07] que ele fez
[01:11:07 - 01:11:08] um arquivo
[01:11:08 - 01:11:12] pergunta aqui
[01:11:12 - 01:11:13] queria tirar uma dúvida
[01:11:13 - 01:11:14] da imersão
[01:11:14 - 01:11:15] a agência MetaAds
[01:11:15 - 01:11:16] irá
[01:11:16 - 01:11:18] a agência MetaAds
[01:11:18 - 01:11:19] irá gerar
[01:11:19 - 01:11:21] páginas, copies, criativos, etc.
[01:11:21 - 01:11:21] Isso mesmo?
[01:11:21 - 01:11:22] Queria saber
[01:11:22 - 01:11:23] o que ela vai cobrir
[01:11:23 - 01:11:24] na imersão
[01:11:24 - 01:11:25] na imersão
[01:11:25 - 01:11:27] o que a gente vai criar
[01:11:27 - 01:11:28] é exatamente
[01:11:28 - 01:11:29] isso que vocês viram
[01:11:29 - 01:11:30] aqui do Ultron
[01:11:30 - 01:11:31] ele vai
[01:11:31 - 01:11:32] os nossos agentes
[01:11:32 - 01:11:33] cadê?
[01:11:33 - 01:11:34] peraí
[01:11:34 - 01:11:35] inclusive
[01:11:35 - 01:11:36] para facilitar
[01:11:36 - 01:11:37] a vida de todo mundo
[01:11:37 - 01:11:39] eu no início
[01:11:39 - 01:11:41] da
[01:11:41 - 01:11:42] quando a gente começar
[01:11:42 - 01:11:43] a imersão
[01:11:43 - 01:11:44] eu vou fornecer
[01:11:44 - 01:11:46] o Spec Drive
[01:11:46 - 01:11:47] and Development
[01:11:47 - 01:11:48] pronto
[01:11:48 - 01:11:49] para vocês
[01:11:49 - 01:11:50] ou seja
[01:11:50 - 01:11:51] cara
[01:11:51 - 01:11:52] você só vai dar o comando
[01:11:52 - 01:11:53] Cloud
[01:11:53 - 01:11:54] constrói aí
[01:11:54 - 01:11:55] ele vai construir tudo
[01:11:55 - 01:11:56] sozinho
[01:11:56 - 01:11:57] para você
[01:11:57 - 01:11:57] porque
[01:11:57 - 01:11:58] justamente
[01:11:58 - 01:11:59] eu já vou ter dado
[01:11:59 - 01:12:00] o Spec Drive
[01:12:00 - 01:12:01] mas eu vou mostrar
[01:12:01 - 01:12:02] mesmo assim
[01:12:02 - 01:12:02] o passo a passo
[01:12:02 - 01:12:03] para que não só
[01:12:03 - 01:12:04] você tenha
[01:12:04 - 01:12:05] como desenvolver
[01:12:05 - 01:12:06] mas também
[01:12:06 - 01:12:08] que você entenda o processo
[01:12:08 - 01:12:09] não adianta nada
[01:12:09 - 01:12:09] você
[01:12:09 - 01:12:10] ao meu ver né
[01:12:10 - 01:12:12] talvez alguém discorde
[01:12:12 - 01:12:13] mas não adianta nada
[01:12:13 - 01:12:14] você
[01:12:14 - 01:12:15] só
[01:12:15 - 01:12:16] ter aquilo
[01:12:16 - 01:12:17] sem saber de fato
[01:12:17 - 01:12:18] como que constrói
[01:12:18 - 01:12:19] tudo etc
[01:12:19 - 01:12:21] ele meteu o louco
[01:12:21 - 01:12:22] ele fez tudo aqui galera
[01:12:22 - 01:12:23] caraca
[01:12:23 - 01:12:23] velho
[01:12:23 - 01:12:24] Claudião
[01:12:24 - 01:12:25] se funcionar
[01:12:25 - 01:12:26] de primeira
[01:12:26 - 01:12:28] mas enfim
[01:12:28 - 01:12:29] então
[01:12:29 - 01:12:30] é
[01:12:30 - 01:12:31] ele vai fazer
[01:12:31 - 01:12:32] exatamente tudo isso
[01:12:32 - 01:12:33] ele vai
[01:12:33 - 01:12:34] criar campanhas
[01:12:34 - 01:12:35] completas
[01:12:35 - 01:12:36] ele vai editar
[01:12:36 - 01:12:37] conseguir editar
[01:12:37 - 01:12:38] as campanhas
[01:12:38 - 01:12:39] que ele criou
[01:12:39 - 01:12:40] ele consegue
[01:12:40 - 01:12:41] monitorar a performance
[01:12:41 - 01:12:42] baseado em ctr
[01:12:42 - 01:12:43] cpc
[01:12:43 - 01:12:44] cpa
[01:12:44 - 01:12:45] todas as métricas
[01:12:45 - 01:12:46] padrões ali
[01:12:46 - 01:12:47] da meta
[01:12:47 - 01:12:48] ele consegue também
[01:12:48 - 01:12:49] fazer o traqueamento
[01:12:49 - 01:12:50] da landing page
[01:12:50 - 01:12:52] que ele criar
[01:12:52 - 01:12:54] ele
[01:12:54 - 01:12:55] é
[01:12:55 - 01:12:56] acho que é isso
[01:12:56 - 01:12:57] e a interface
[01:12:57 - 01:12:58] de
[01:12:58 - 01:12:59] aqui a interface
[01:12:59 - 01:13:00] de comunicação
[01:13:00 - 01:13:01] também
[01:13:01 - 01:13:02] já vai estar
[01:13:02 - 01:13:03] disponível
[01:13:03 - 01:13:04] para todo mundo
[01:13:04 - 01:13:05] deixa eu ver se
[01:13:05 - 01:13:06] eu estou atualizado aqui
[01:13:06 - 01:13:08] acabou de entrar
[01:13:08 - 01:13:09] a análise que ele
[01:13:09 - 01:13:10] pediu
[01:13:10 - 01:13:12] que eu pedi na verdade
[01:13:12 - 01:13:13] então aqui ó
[01:13:13 - 01:13:14] resultados
[01:13:14 - 01:13:15] tudo isso foram os agentes
[01:13:15 - 01:13:16] que puxaram
[01:13:16 - 01:13:17] e eles mesmos
[01:13:17 - 01:13:18] já deram
[01:13:18 - 01:13:19] aqui ó
[01:13:19 - 01:13:20] realocar verba
[01:13:20 - 01:13:21] manter pausada
[01:13:21 - 01:13:22] e realocar a verba
[01:13:22 - 01:13:23] deixa eu ver
[01:13:23 - 01:13:26] manter pausada
[01:13:26 - 01:13:27] e realocar a verba
[01:13:27 - 01:13:28] para a vencedora
[01:13:28 - 01:13:29] vendas lp
[01:13:29 - 01:13:30] escalar
[01:13:30 - 01:13:31] manter active
[01:13:31 - 01:13:32] e realocar a verba
[01:13:32 - 01:13:33] das irmãs perdedoras
[01:13:33 - 01:13:34] aplicadas
[01:13:34 - 01:13:35] para essa vencedora
[01:13:35 - 01:13:37] ou tá gerando
[01:13:37 - 01:13:38] um cpa aqui
[01:13:38 - 01:13:39] deixa eu ver
[01:13:41 - 01:13:42] ele não puxou
[01:13:42 - 01:13:43] ele puxou cpa
[01:13:43 - 01:13:44] mas não tá mostrando aqui
[01:13:44 - 01:13:45] eu vou atualizar a interface
[01:13:45 - 01:13:46] para mostrar também
[01:13:46 - 01:13:47] ele
[01:13:47 - 01:13:48] mas a gente consegue ver
[01:13:48 - 01:13:49] se
[01:13:49 - 01:13:50] ele não colocou
[01:13:50 - 01:13:51] aquilo
[01:13:51 - 01:13:52] com cpa
[01:13:52 - 01:13:53] então se é 4 vendas
[01:13:53 - 01:13:54] 125
[01:13:54 - 01:13:55] média ali de
[01:13:55 - 01:13:56] entre 20 e 30 reais
[01:13:56 - 01:13:57] por compra
[01:13:57 - 01:13:58] produto de 147
[01:13:58 - 01:13:59] tá suave
[01:13:59 - 01:14:01] então aqui a mesma coisa
[01:14:01 - 01:14:02] esse aqui tá melhor
[01:14:02 - 01:14:03] candidata reativação controlada
[01:14:03 - 01:14:04] observar
[01:14:04 - 01:14:06] não é de interface 3
[01:14:06 - 01:14:06] aqui
[01:14:06 - 01:14:08] uma coisa que eu tô achando é
[01:14:08 - 01:14:10] o mcp
[01:14:10 - 01:14:11] talvez não esteja pegando
[01:14:11 - 01:14:12] os dados
[01:14:12 - 01:14:13] do status
[01:14:13 - 01:14:14] de se a campanha
[01:14:14 - 01:14:15] tá ativa ou não
[01:14:15 - 01:14:16] porque ele tá falando aqui
[01:14:16 - 01:14:19] candidata reativação controlada
[01:14:19 - 01:14:21] como segundo monitor de
[01:14:21 - 01:14:22] motor de vendas
[01:14:22 - 01:14:24] eu tenho certeza que essa aqui
[01:14:24 - 01:14:25] não está desativada
[01:14:25 - 01:14:26] mas beleza
[01:14:26 - 01:14:27] aqui
[01:14:27 - 01:14:27] aqui
[01:14:27 - 01:14:28] observar
[01:14:28 - 01:14:29] 300
[01:14:29 - 01:14:30] resultados
[01:14:30 - 01:14:31] tem
[01:14:31 - 01:14:32] enfim
[01:14:32 - 01:14:33] aqui
[01:14:33 - 01:14:34] é a gente
[01:14:34 - 01:14:35] lapidar
[01:14:35 - 01:14:36] então
[01:14:36 - 01:14:37] primeiro
[01:14:37 - 01:14:38] tem que ver o que mcp
[01:14:38 - 01:14:39] tá retornando
[01:14:39 - 01:14:40] caso contrário
[01:14:40 - 01:14:41] eu posso até
[01:14:41 - 01:14:43] integrar esse mcp novo
[01:14:43 - 01:14:44] que eu tô criando aqui
[01:14:44 - 01:14:45] então
[01:14:45 - 01:14:46] com isso
[01:14:46 - 01:14:47] né
[01:14:47 - 01:14:48] que igual eu falei
[01:14:48 - 01:14:49] que a meta
[01:14:49 - 01:14:50] o mcp da meta é bom
[01:14:50 - 01:14:52] porém limitar alguns pontos
[01:14:52 - 01:14:53] pra que
[01:14:53 - 01:14:55] consigamos então
[01:14:55 - 01:14:57] ter os dados
[01:14:57 - 01:14:58] mais completos
[01:14:58 - 01:14:59] e
[01:14:59 - 01:15:00] corretos
[01:15:02 - 01:15:04] pra gente conseguir de fato
[01:15:04 - 01:15:05] melhorar
[01:15:05 - 01:15:06] a performance
[01:15:06 - 01:15:08] e tudo mais
[01:15:08 - 01:15:09] uma coisa que a galera
[01:15:09 - 01:15:10] às vezes demora pra entender
[01:15:10 - 01:15:11] é
[01:15:11 - 01:15:12] o Cloud IA
[01:15:12 - 01:15:13] ele
[01:15:13 - 01:15:14] sabe
[01:15:14 - 01:15:15] fazer tudo
[01:15:15 - 01:15:16] mas você tem que
[01:15:16 - 01:15:17] ensinar o seu jeito
[01:15:17 - 01:15:18] que você quer que seja feito
[01:15:18 - 01:15:19] se você não
[01:15:19 - 01:15:20] fizer isso
[01:15:20 - 01:15:21] ele vai fazer as coisas
[01:15:21 - 01:15:22] achando que tá certo
[01:15:22 - 01:15:23] então aqui
[01:15:23 - 01:15:24] tem que ter o fator humano
[01:15:24 - 01:15:25] nesse caso
[01:15:25 - 01:15:26] de observar
[01:15:26 - 01:15:27] e gerenciar
[01:15:27 - 01:15:28] então eu identifiquei aqui
[01:15:28 - 01:15:29] que
[01:15:29 - 01:15:30] essa
[01:15:30 - 01:15:31] essa parte de análise
[01:15:31 - 01:15:32] eu criei
[01:15:32 - 01:15:34] na sexta ou na quinta
[01:15:34 - 01:15:35] na quinta acho
[01:15:35 - 01:15:36] e
[01:15:36 - 01:15:38] eu ainda não tinha validado
[01:15:38 - 01:15:39] então aqui eu tô validando
[01:15:39 - 01:15:40] tanto que só tem três aqui
[01:15:41 - 01:15:42] cadê
[01:15:42 - 01:15:44] aqui ele tá mostrando só
[01:15:44 - 01:15:45] tem
[01:15:45 - 01:15:46] não deixa eu ver
[01:15:46 - 01:15:47] ele puxou tudo isso
[01:15:47 - 01:15:48] puxou
[01:15:48 - 01:15:49] então ele tá fazendo ó
[01:15:49 - 01:15:51] desde o dia 30
[01:15:51 - 01:15:52] isso aqui provavelmente
[01:15:52 - 01:15:52] for
[01:15:52 - 01:15:53] não tá
[01:15:53 - 01:15:54] já sei o que que é
[01:15:54 - 01:15:55] essa análise aqui
[01:15:55 - 01:15:56] ela tava sendo feita
[01:15:56 - 01:15:57] mas
[01:15:57 - 01:15:58] eu atualizei
[01:15:58 - 01:15:59] aqui no dia
[01:15:59 - 01:16:00] foi
[01:16:00 - 01:16:01] provavelmente aqui no dia 12
[01:16:01 - 01:16:02] e no dia 11
[01:16:02 - 01:16:03] eu atualizei
[01:16:03 - 01:16:04] nesse padrão aqui
[01:16:04 - 01:16:05] e ainda não tinha checado
[01:16:05 - 01:16:07] se quais métricas
[01:16:07 - 01:16:07] estavam retornando
[01:16:07 - 01:16:08] e tudo certo
[01:16:08 - 01:16:09] mas sem problema
[01:16:09 - 01:16:10] então
[01:16:10 - 01:16:11] the studio works
[01:16:11 - 01:16:11] inframizer
[01:16:11 - 01:16:12] let me define
[01:16:12 - 01:16:13] a round trip
[01:16:13 - 01:16:13] call
[01:16:13 - 01:16:14] list
[01:16:14 - 01:16:15] as accounts
[01:16:15 - 01:16:16] ele tá
[01:16:16 - 01:16:17] ele mesmo tá testando
[01:16:17 - 01:16:18] mas vamos ver
[01:16:18 - 01:16:19] porque
[01:16:19 - 01:16:21] model of console protocol
[01:16:21 - 01:16:22] Spectre
[01:16:22 - 01:16:23] ele tá testando via
[01:16:23 - 01:16:24] lá o
[01:16:24 - 01:16:25] mas eu não ainda
[01:16:25 - 01:16:26] eu acho que ele não vai conseguir
[01:16:26 - 01:16:28] porque eu ainda não subiu o Ngrok
[01:16:28 - 01:16:29] o Ngrok
[01:16:29 - 01:16:30] o Ngrok é
[01:16:30 - 01:16:31] expõe a sua máquina
[01:16:31 - 01:16:33] em um túnel autenticado
[01:16:33 - 01:16:35] que se chama SSL
[01:16:35 - 01:16:37] então
[01:16:37 - 01:16:39] Peterson Oliveira
[01:16:39 - 01:16:40] cheguei agora
[01:16:40 - 01:16:41] dá um overview
[01:16:41 - 01:16:42] do projeto
[01:16:42 - 01:16:43] basicamente eu tô criando
[01:16:43 - 01:16:44] um MCP da meta
[01:16:44 - 01:16:45] melhor que o MCP da meta
[01:16:45 - 01:16:46] o MCP da meta
[01:16:46 - 01:16:47] ó
[01:16:47 - 01:16:48] done
[01:16:48 - 01:16:49] MCP da meta local
[01:16:49 - 01:16:50] is build verify
[01:16:50 - 01:16:51] ele ó
[01:16:51 - 01:16:52] ele criou
[01:16:52 - 01:16:53] 33
[01:16:53 - 01:16:54] testes
[01:16:54 - 01:16:55] que foram
[01:16:55 - 01:16:56] que passou
[01:16:56 - 01:16:56] só que
[01:16:56 - 01:16:57] aqui eu já vou
[01:16:57 - 01:16:58] passar conteúdo do CCAF
[01:16:58 - 01:17:00] ele mesmo criou o teste
[01:17:00 - 01:17:01] e ele mesmo testou
[01:17:01 - 01:17:03] a menos que ele tenha usado um agente
[01:17:03 - 01:17:04] deixa eu ver se tem um agente aqui
[01:17:06 - 01:17:07] no cloud
[01:17:07 - 01:17:08] agents
[01:17:08 - 01:17:09] não tem
[01:17:09 - 01:17:10] mas
[01:17:10 - 01:17:11] tem a skill
[01:17:11 - 01:17:12] code review
[01:17:12 - 01:17:13] ok
[01:17:13 - 01:17:14] secret check
[01:17:14 - 01:17:16] tem algumas skills aqui
[01:17:16 - 01:17:17] mas
[01:17:17 - 01:17:18] é muito possível
[01:17:18 - 01:17:19] em casos
[01:17:19 - 01:17:20] em casos simples
[01:17:20 - 01:17:22] o próprio negócio dele vai funcionar
[01:17:22 - 01:17:23] porém em casos mais complexos
[01:17:23 - 01:17:25] é bom você usar um outro cloud
[01:17:25 - 01:17:26] em outra sessão
[01:17:26 - 01:17:27] pra fazer os testes
[01:17:27 - 01:17:28] e verificar
[01:17:28 - 01:17:29] porque
[01:17:29 - 01:17:30] ele mesmo criou
[01:17:30 - 01:17:31] ele mesmo tem a lógica
[01:17:31 - 01:17:32] do raciocínio
[01:17:32 - 01:17:33] então
[01:17:33 - 01:17:34] a boa prática
[01:17:34 - 01:17:35] melhor
[01:17:35 - 01:17:36] é um cloud
[01:17:36 - 01:17:37] de outra sessão
[01:17:37 - 01:17:38] realizar
[01:17:38 - 01:17:39] a
[01:17:39 - 01:17:40] realizar
[01:17:40 - 01:17:41] a
[01:17:41 - 01:17:42] mas ele conseguiu ó
[01:17:42 - 01:17:43] filha da mãe conseguiu
[01:17:43 - 01:17:45] ele puxou aqui ó
[01:17:45 - 01:17:46] as impressões e o custo
[01:17:46 - 01:17:47] e eu sei que essa conta
[01:17:47 - 01:17:48] gastou isso mesmo
[01:17:48 - 01:17:49] então
[01:17:49 - 01:17:50] cara
[01:17:50 - 01:17:51] a menos que ele tenha usado
[01:17:51 - 01:17:52] mcp da meta
[01:17:52 - 01:17:53] pra
[01:17:53 - 01:17:53] enfim
[01:17:53 - 01:17:54] meter o louco
[01:17:54 - 01:17:55] mas vamos ver
[01:17:55 - 01:17:56] então deixa eu ver o que ele fez aqui
[01:17:56 - 01:17:57] a gente
[01:17:57 - 01:17:58] pra gente testar
[01:17:59 - 01:18:01] eu vou fazer o seguinte
[01:18:03 - 01:18:04] eu vou perguntar pra ele
[01:18:04 - 01:18:05] qual é
[01:18:05 - 01:18:06] qual é
[01:18:06 - 01:18:06] a url
[01:18:06 - 01:18:08] que devo
[01:18:08 - 01:18:09] usar
[01:18:09 - 01:18:10] no
[01:18:10 - 01:18:12] deixa eu pegar aqui
[01:18:12 - 01:18:13] que a gente ainda não testou
[01:18:13 - 01:18:15] a gente ainda não testou
[01:18:20 - 01:18:22] com o
[01:18:22 - 01:18:23] ngrok
[01:18:25 - 01:18:26] cadê aqui
[01:18:26 - 01:18:27] pegar o env
[01:18:31 - 01:18:32] com o ngrok
[01:18:34 - 01:18:35] para
[01:18:35 - 01:18:35] para
[01:18:35 - 01:18:36] depois
[01:18:36 - 01:18:38] para
[01:18:38 - 01:18:39] depois
[01:18:39 - 01:18:40] para depois de
[01:18:42 - 01:18:43] para depois testar
[01:18:43 - 01:18:44] o fluxo
[01:18:45 - 01:18:46] de
[01:18:46 - 01:18:47] autentificação
[01:18:47 - 01:18:48] e de
[01:18:49 - 01:18:50] get data
[01:18:50 - 01:18:51] das campanhas
[01:18:53 - 01:18:54] só jogar eu
[01:18:54 - 01:18:55] um pouco pra cá
[01:18:55 - 01:18:56] pra não ficar no meu rosto aqui
[01:18:56 - 01:18:57] ok
[01:18:57 - 01:18:58] então
[01:18:58 - 01:18:59] qual é a url
[01:18:59 - 01:19:00] barará
[01:19:00 - 01:19:01] darará
[01:19:01 - 01:19:02] então
[01:19:02 - 01:19:02] ok
[01:19:02 - 01:19:03] vamos ver ele
[01:19:03 - 01:19:05] se ele já traz pra gente a informação
[01:19:05 - 01:19:07] pra gente ativar
[01:19:08 - 01:19:09] o nosso ngrok
[01:19:09 - 01:19:10] eu tenho que abrir um terminal
[01:19:10 - 01:19:12] vou abrir um terminal aqui paralelo
[01:19:13 - 01:19:14] WSL
[01:19:14 - 01:19:15] e vou ativar
[01:19:16 - 01:19:17] tá o nosso ngrok aqui
[01:19:18 - 01:19:19] quando a gente for testar
[01:19:19 - 01:19:20] se tiver funcionando
[01:19:20 - 01:19:21] vai aparecer
[01:19:21 - 01:19:22] 200
[01:19:22 - 01:19:23] aqui dizendo que
[01:19:23 - 01:19:24] conectou
[01:19:24 - 01:19:25] então vamos aguardar
[01:19:26 - 01:19:28] só pra confirmar aqui a url
[01:19:28 - 01:19:29] cuidado
[01:19:29 - 01:19:31] esta página de webhook
[01:19:31 - 01:19:32] não é o que você precisa
[01:19:32 - 01:19:33] o webhook direct
[01:19:33 - 01:19:34] não é as coisas diferentes
[01:19:34 - 01:19:35] uma mcp construída
[01:19:35 - 01:19:36] não usa webhook
[01:19:36 - 01:19:37] ué
[01:19:37 - 01:19:38] o que faz
[01:19:38 - 01:19:39] meta
[01:19:39 - 01:19:39] faz
[01:19:39 - 01:19:40] post
[01:19:41 - 01:19:42] para o servidor
[01:19:42 - 01:19:43] avisando
[01:19:43 - 01:19:44] nosso mcp usa
[01:19:44 - 01:19:45] não implementa endpoint
[01:19:45 - 01:19:46] webhook
[01:19:47 - 01:19:47] o que
[01:19:47 - 01:19:48] é o que
[01:19:48 - 01:19:49] o que
[01:19:49 - 01:19:50] não entendi
[01:19:50 - 01:19:51] o que é
[01:19:51 - 01:19:52] meta faz
[01:19:52 - 01:19:53] post do seu servidor
[01:19:53 - 01:19:54] avisando
[01:19:54 - 01:19:55] aonde o navegador
[01:19:55 - 01:19:56] é direcionado depois login
[01:19:57 - 01:19:59] se você colocar o dngrock
[01:19:59 - 01:20:00] a verificação vai falhar
[01:20:00 - 01:20:01] o nosso servidor
[01:20:01 - 01:20:02] não expõe endpoint
[01:20:02 - 01:20:03] o que de fato
[01:20:03 - 01:20:04] configurar
[01:20:04 - 01:20:05] painel
[01:20:06 - 01:20:07] do app
[01:20:07 - 01:20:08] painel do app
[01:20:08 - 01:20:09] caso de uso
[01:20:09 - 01:20:10] facebook login
[01:20:10 - 01:20:11] settings
[01:20:11 - 01:20:11] valid
[01:20:11 - 01:20:12] já tinha feito isso
[01:20:12 - 01:20:14] talvez por isso tenha funcionado
[01:20:14 - 01:20:15] então
[01:20:15 - 01:20:17] só conferir aqui
[01:20:17 - 01:20:18] painel do app
[01:20:18 - 01:20:19] caso de uso
[01:20:19 - 01:20:20] facebook login
[01:20:20 - 01:20:20] settings
[01:20:20 - 01:20:21] então
[01:20:21 - 01:20:22] isso aqui provavelmente
[01:20:22 - 01:20:23] é para
[01:20:23 - 01:20:25] a
[01:20:25 - 01:20:27] api de marketing efetiva
[01:20:27 - 01:20:28] por enquanto
[01:20:28 - 01:20:29] acho que ele fez só o fluxo
[01:20:29 - 01:20:30] de autentificação
[01:20:30 - 01:20:31] então
[01:20:31 - 01:20:32] vamos ver aqui
[01:20:32 - 01:20:33] configurações
[01:20:33 - 01:20:34] não
[01:20:34 - 01:20:35] não é aqui não
[01:20:35 - 01:20:36] é aqui esse
[01:20:36 - 01:20:37] configurações
[01:20:37 - 01:20:38] e aqui temos
[01:20:38 - 01:20:39] o re
[01:20:39 - 01:20:40] de redirecionamento
[01:20:40 - 01:20:41] vou colocar aqui
[01:20:41 - 01:20:43] se ele não autorizar
[01:20:43 - 01:20:44] é porque
[01:20:44 - 01:20:46] ele puxou o domínio
[01:20:46 - 01:20:48] vou dar um f5 aqui
[01:20:48 - 01:20:50] ou pode ser
[01:20:50 - 01:20:51] face bug
[01:20:57 - 01:20:58] então eu vou aqui colar
[01:21:01 - 01:21:02] deixa eu ver se ele jurou
[01:21:02 - 01:21:03] com um erro aqui
[01:21:03 - 01:21:04] que não está mostrando
[01:21:05 - 01:21:06] fetch payload
[01:21:07 - 01:21:08] não sei o que
[01:21:10 - 01:21:11] aqui
[01:21:11 - 01:21:12] o ris
[01:21:12 - 01:21:13] parâmetros direcionamento
[01:21:13 - 01:21:14] não sei o que
[01:21:14 - 01:21:15] a princípio
[01:21:15 - 01:21:16] ele está mostrando
[01:21:16 - 01:21:16] não
[01:21:16 - 01:21:17] teoricamente
[01:21:17 - 01:21:18] eu vou pegar assim
[01:21:25 - 01:21:27] deixa eu fazer só um
[01:21:36 - 01:21:37] tá
[01:21:37 - 01:21:38] vamos fazer o seguinte então
[01:21:38 - 01:21:39] de redirecionamento
[01:21:39 - 01:21:40] para verificação
[01:21:40 - 01:21:41] não é isso não
[01:21:41 - 01:21:42] autentificar
[01:21:42 - 01:21:43] usar o modo escrito
[01:21:43 - 01:21:44] forçar a reautenticação
[01:21:44 - 01:21:45] IPM
[01:21:45 - 01:21:45] login
[01:21:45 - 01:21:46] navegador
[01:21:46 - 01:21:47] incorporado
[01:21:47 - 01:21:48] desautorizar
[01:21:48 - 01:21:49] início rápido
[01:21:49 - 01:21:50] configurações
[01:21:50 - 01:21:50] modelo
[01:21:50 - 01:21:51] princípio
[01:21:51 - 01:21:52] está correto
[01:21:52 - 01:21:53] eu vou fazer o seguinte então
[01:21:53 - 01:21:56] fluxo de autenticação
[01:21:56 - 01:21:58] se quiser gerar novamente o token
[01:21:58 - 01:22:00] depois chame meta login
[01:22:00 - 01:22:01] abre o diálogo
[01:22:01 - 01:22:02] e ele fez o fluxo de autentificação
[01:22:02 - 01:22:14] ele fez o fluxo de autentificação
[01:22:18 - 01:22:20] deixa eu testar essa parada aqui primeiro
[01:22:20 - 01:22:25] porque ele está falando um negócio mas não sei se é bem isso que ele está falando
[01:22:25 - 01:22:32] deixa eu ver configurações avançado aqui está tudo certo
[01:22:32 - 01:22:38] eu vou voltar na tela
[01:22:38 - 01:22:42] deixa eu ver aqui vamos em painel
[01:22:42 - 01:22:45] aqui vou em para baixo
[01:22:45 - 01:22:48] aqui vou em para baixo
[01:22:48 - 01:23:17] embaixo. Configurações. Interessante, porque aqui, confirmar com ele,
[01:23:18 - 01:23:25] tirar um print maior.
[01:23:45 - 01:24:04] Como não precisamos dessa config para os webhooks, a ideia é fluxo de autentificação e, depois,
[01:24:04 - 01:24:09] get data de campanhas. Ultrafink.
[01:24:15 - 01:24:16] Então, vamos ver.
[01:24:18 - 01:24:34] Ele está vendo a captura de tela.
[01:24:34 - 01:24:55] Aqui, independentemente, eu vou precisar criar um verify token. Vou colocar aqui meta verify token.
[01:24:55 - 01:25:04] Eu vou colocar aqui, confirmado pelo print, você colocou o real. Isso está no lugar errado.
[01:25:04 - 01:25:10] E se ficar, vai falhar. A meta faz um get verificação, o hub do token, o nosso servidor não responde a isso.
[01:25:10 - 01:25:13] Tipo, ele não é um endpoint. Resposta direta, não. Você não precisa dessa.
[01:25:13 - 01:25:15] Remover a assinatura, fecha.
[01:25:15 - 01:25:19] Fluxo de autentificação. Para o seu objetivo, autentificar, o webhook não entra.
[01:25:19 - 01:25:26] Antes de te mandar mexer no board, deixa eu checar uma coisa para ocupar trabalho, tipo validade do token que já está.
[01:25:26 - 01:25:29] Ele vai testar o token para ver se ele está disponível.
[01:25:29 - 01:25:32] Eu nunca vi esse jeito que ele está fazendo, tá?
[01:25:32 - 01:25:36] Sempre, geralmente, tem um fluxo de validação de webhook aqui.
[01:25:36 - 01:25:38] Isso muda tudo.
[01:25:38 - 01:25:39] Achar importante.
[01:25:39 - 01:25:40] Nunca expira.
[01:25:40 - 01:25:42] Seu token é um sister-user, não expira.
[01:25:42 - 01:25:45] Com todos os escopos, o get da campanha, você não precisa de nenhuma config no dashboard.
[01:25:45 - 01:25:47] Nem webhooks, nem redirect.
[01:25:47 - 01:25:48] Já funciona agora.
[01:25:48 - 01:25:49] Continua puxando.
[01:25:49 - 01:25:54] Deixa eu te provar isso ao vivo, puxando campanhas da sua conta ativa.
[01:25:54 - 01:25:57] Só tem que tomar cuidado para ver se ele não está usado.
[01:25:57 - 01:25:58] Ele conseguiu.
[01:25:58 - 01:26:02] Ele achou o nome da campanha, mas a princípio ele conseguiu de fato.
[01:26:02 - 01:26:03] Funcionou.
[01:26:03 - 01:26:07] Campanhas reais, métricas, os últimos 30 anos, inclusive, active, campanha de trabalho, nada foi configurado.
[01:26:07 - 01:26:09] Abhook, não precisa.
[01:26:09 - 01:26:10] Respondendo direto, não precisa do ebook.
[01:26:10 - 01:26:13] Fluxo de autenticação, você também não precisa no seu caso.
[01:26:13 - 01:26:14] Token que você...
[01:26:14 - 01:26:15] Ah, tá.
[01:26:15 - 01:26:18] Não precisa agora, porque eu estou usando só a minha conta.
[01:26:18 - 01:26:23] Mas quando provavelmente tiver o servidor, aí vai precisar.
[01:26:23 - 01:26:26] Esquece o dashboard, MCP já está registrado.
[01:26:26 - 01:26:29] Abio cloud, code na pasta do projeto.
[01:26:29 - 01:26:31] Então, eu já entendi.
[01:26:31 - 01:26:38] Antes, quero testar pelo MCP inspector.
[01:26:40 - 01:26:41] Seria possível.
[01:26:41 - 01:26:46] Vou fechar esse aqui, que não precisa.
[01:26:52 - 01:26:54] Aqui, muito provavelmente, vai ser quando for multi-tenant.
[01:26:58 - 01:27:05] E quando a gente precisar persistir dados aqui para essa live, eu estou gravando.
[01:27:05 - 01:27:07] Sim, dá para testar MCP inspector tranquilamente.
[01:27:07 - 01:27:09] A melhor forma de exercitar a tool antes de ir para o cloud.
[01:27:09 - 01:27:11] Vamos subir isso.
[01:27:12 - 01:27:13] Aí, eu tenho que ver o seguinte.
[01:27:13 - 01:27:18] Se dessa forma ele vai conseguir conectar ao cloud real, vai ser só no cloud code.
[01:27:19 - 01:27:22] Independente, eu já faça a configuração aqui.
[01:27:22 - 01:27:24] Criar o Supabasios, caramba.
[01:27:24 - 01:27:26] Para a gente testar direto no cloud.
[01:27:27 - 01:27:28] Inspector no ar.
[01:27:28 - 01:27:29] Abre essa tela.
[01:27:30 - 01:27:31] Então, vamos abrir aqui.
[01:27:31 - 01:27:32] Ele está muito...
[01:27:33 - 01:27:34] Ele está muito...
[01:27:34 - 01:27:36] Eu não gosto tanto desse jeito dele.
[01:27:36 - 01:27:37] Ele está muito...
[01:27:37 - 01:27:38] Deixa que eu faço.
[01:27:38 - 01:27:39] Não era bem isso.
[01:27:39 - 01:27:41] Não é desse jeito bem que eu gosto.
[01:27:42 - 01:27:43] Aqui já está em Studio.
[01:27:44 - 01:27:45] Ok.
[01:27:46 - 01:27:47] Vamos conectar.
[01:27:51 - 01:27:52] Listou.
[01:27:52 - 01:27:52] Vamos lá.
[01:27:52 - 01:27:53] Listar recursos.
[01:27:53 - 01:27:54] Account Research.
[01:27:54 - 01:27:57] Ele listou todas as contas.
[01:27:57 - 01:27:58] Aqui.
[01:27:58 - 01:27:59] Interessante.
[01:27:59 - 01:28:00] List template.
[01:28:01 - 01:28:02] History.
[01:28:02 - 01:28:03] Research read.
[01:28:03 - 01:28:04] Então, aqui ó.
[01:28:04 - 01:28:05] MCP meta ads.
[01:28:05 - 01:28:06] Já está conectado.
[01:28:07 - 01:28:08] Aqui.
[01:28:08 - 01:28:09] Account Research.
[01:28:09 - 01:28:10] Ele abriu o list template.
[01:28:13 - 01:28:14] Mas, enfim.
[01:28:14 - 01:28:15] O que que ele puxou?
[01:28:15 - 01:28:17] Será que ele já listou e puxa tudo?
[01:28:17 - 01:28:18] Não.
[01:28:18 - 01:28:19] Ele listou só as contas.
[01:28:19 - 01:28:30] Tools, tasks, apps, pings, princípio.
[01:28:32 - 01:28:34] Isso aqui é da própria...
[01:28:34 - 01:28:37] É a forma oficial da Anthropic para você testar seus MCPs.
[01:28:42 - 01:28:44] List templates, que é a execução.
[01:28:45 - 01:28:46] E aqui o...
[01:28:46 - 01:28:47] Account.
[01:28:47 - 01:28:48] Então, beleza.
[01:28:48 - 01:28:49] Ele funcionou.
[01:28:49 - 01:28:50] Mas eu fiquei com essa dúvida.
[01:28:53 - 01:28:54] Porque...
[01:28:55 - 01:28:56] Account Research.
[01:28:56 - 01:28:58] Vou tirar um print e mandar para ele.
[01:28:59 - 01:29:00] Porque isso aqui...
[01:29:00 - 01:29:00] Beleza.
[01:29:00 - 01:29:01] Mas e aí?
[01:29:01 - 01:29:02] Cadê o get data?
[01:29:04 - 01:29:05] Teoricamente, era para...
[01:29:05 - 01:29:06] Era para aparecer...
[01:29:07 - 01:29:08] Essa...
[01:29:08 - 01:29:09] Essa...
[01:29:09 - 01:29:10] Account Research.
[01:29:10 - 01:29:11] Mas também...
[01:29:11 - 01:29:13] Painel esquerdo.
[01:29:13 - 01:29:14] Vem preenchido.
[01:29:14 - 01:29:15] Estúdio.
[01:29:15 - 01:29:16] Abra tools.
[01:29:16 - 01:29:17] Lish.
[01:29:17 - 01:29:18] Tools.
[01:29:18 - 01:29:19] Tools.
[01:29:19 - 01:29:20] Ah, tá vendo?
[01:29:20 - 01:29:21] Era para aparecer outras...
[01:29:21 - 01:29:23] A menos...
[01:29:23 - 01:29:24] Tool.
[01:29:24 - 01:29:25] Lish.
[01:29:25 - 01:29:26] A menos...
[01:29:26 - 01:29:27] Tool.
[01:29:27 - 01:29:28] Lish.
[01:29:28 - 01:29:28] As tools aqui...
[01:29:28 - 01:29:29] Meta refresh.
[01:29:29 - 01:29:30] Lish.
[01:29:30 - 01:29:31] Edge accounts.
[01:29:31 - 01:29:32] Não.
[01:29:32 - 01:29:32] As tools estão aqui de fato.
[01:29:32 - 01:29:33] Agora, por que...
[01:29:33 - 01:29:34] Research.
[01:29:34 - 01:29:35] Tools.
[01:29:35 - 01:29:36] Ah, tá aqui.
[01:29:36 - 01:29:37] Meu Deus.
[01:29:37 - 01:29:38] Tá aqui, ó.
[01:29:38 - 01:29:39] Meta login.
[01:29:39 - 01:29:40] Meta status.
[01:29:40 - 01:29:41] Meta status.
[01:29:41 - 01:29:42] Lish campaigns.
[01:29:42 - 01:29:43] Não.
[01:29:43 - 01:29:44] As tools estão aqui de fato.
[01:29:44 - 01:29:45] Agora, por que...
[01:29:45 - 01:29:46] Research.
[01:29:46 - 01:29:47] Tools.
[01:29:47 - 01:29:48] Ah, tá aqui.
[01:29:48 - 01:29:49] Meu Deus.
[01:29:49 - 01:29:50] Tá aqui, ó.
[01:29:50 - 01:29:51] Meta login.
[01:29:51 - 01:29:52] Meta status.
[01:29:52 - 01:29:53] Meta...
[01:29:53 - 01:29:54] Lish campaigns.
[01:29:54 - 01:29:56] Então, vamos listar campanhas.
[01:29:56 - 01:29:59] Tem que colocar o account ID, né?
[01:29:59 - 01:30:02] Então, primeiro, vamos de list account ID.
[01:30:03 - 01:30:04] Ele listou.
[01:30:04 - 01:30:05] Não.
[01:30:05 - 01:30:06] Vamos rodar aqui.
[01:30:06 - 01:30:07] Então, rodou.
[01:30:07 - 01:30:09] Ele retornou para a gente aqui, ó.
[01:30:09 - 01:30:11] O que eu quero é essa aqui.
[01:30:11 - 01:30:12] Account.
[01:30:12 - 01:30:13] Essa account ID.
[01:30:13 - 01:30:14] Ok.
[01:30:14 - 01:30:17] Agora que eu já tenho a account ID, vamos...
[01:30:17 - 01:30:21] Aqui a gente tá testando as funções do MCP que a gente criou.
[01:30:21 - 01:30:24] Vamos de list campaign.
[01:30:24 - 01:30:25] Account ID.
[01:30:25 - 01:30:28] Coloquei o que eu copiei e run.
[01:30:29 - 01:30:30] Ele puxou.
[01:30:30 - 01:30:32] Trouxe aqui as campanhas.
[01:30:33 - 01:30:34] Daily budget.
[01:30:37 - 01:30:38] Ok.
[01:30:39 - 01:30:40] Porém.
[01:30:40 - 01:30:43] Ele puxou list, list, etc.
[01:30:43 - 01:30:44] List creatives.
[01:30:44 - 01:30:45] Get insides.
[01:30:45 - 01:30:46] Eu vou pegar.
[01:30:46 - 01:30:47] Deixa eu ver.
[01:30:47 - 01:30:48] Esse get insides.
[01:30:48 - 01:30:49] Ele pede o quê?
[01:30:49 - 01:30:50] Objetive ID.
[01:30:53 - 01:30:54] Objetive ID.
[01:30:54 - 01:30:56] Ele vai pedir get insides.
[01:30:56 - 01:30:57] Vamos ver aqui, ó.
[01:30:57 - 01:31:01] Cara, esse MCP tá 39 bilhões de vezes melhor que o da meta ads.
[01:31:01 - 01:31:05] No sentido de quantidade de coisa que dá pra conseguir.
[01:31:05 - 01:31:06] Update.
[01:31:06 - 01:31:07] Create.
[01:31:07 - 01:31:09] Olha o tanto de coisa que esse MCP vai conseguir.
[01:31:09 - 01:31:11] Primeiro, fugos de autenticação.
[01:31:11 - 01:31:12] Refresh token.
[01:31:12 - 01:31:15] O próprio MCP pode se reautentificar.
[01:31:15 - 01:31:16] Listar as contas.
[01:31:16 - 01:31:17] Listar campanhas.
[01:31:17 - 01:31:18] Listar conjuntos.
[01:31:18 - 01:31:19] Listar anúncio.
[01:31:19 - 01:31:21] Listar criativo.
[01:31:21 - 01:31:22] Listar insides.
[01:31:23 - 01:31:25] Rodar insides report.
[01:31:25 - 01:31:26] Criar campanha.
[01:31:26 - 01:31:27] Atualizar campanha.
[01:31:27 - 01:31:28] Pausar campanha.
[01:31:28 - 01:31:31] Criar conjunto em uma campanha.
[01:31:32 - 01:31:33] Atualizar.
[01:31:33 - 01:31:34] Criar anúncio.
[01:31:34 - 01:31:35] Pausar.
[01:31:36 - 01:31:39] Ele faz muita coisa além do que o MCP da meta.
[01:31:39 - 01:31:41] Deixa eu ver esse get insides.
[01:31:43 - 01:31:44] Por quê?
[01:31:44 - 01:31:46] Eu acho que a gente pode melhorar isso aqui.
[01:31:50 - 01:31:52] Ele level.
[01:31:53 - 01:31:55] Ah, tá, tá, tá, tá.
[01:31:55 - 01:31:56] Campanha.
[01:31:56 - 01:31:57] Objetivo ID.
[01:31:57 - 01:31:59] Eu não faço ideia o que é esse objetivo ID.
[01:31:59 - 01:32:00] Deixa eu ver aqui.
[01:32:00 - 01:32:02] Meta refresh token.
[01:32:02 - 01:32:04] Foi enlist campaign.
[01:32:06 - 01:32:07] Esquema.
[01:32:07 - 01:32:08] Ah, aqui ó.
[01:32:08 - 01:32:09] Objective type.
[01:32:09 - 01:32:10] Objective.
[01:32:10 - 01:32:11] Account ID.
[01:32:13 - 01:32:17] Pô, eu não consigo ver meus resultados anteriores para não ficar refazendo esse treco.
[01:32:23 - 01:32:24] Acho que é aqui.
[01:32:24 - 01:32:25] Tool call.
[01:32:27 - 01:32:30] Então, seria essa account ID.
[01:32:31 - 01:32:32] Só conferir.
[01:32:32 - 01:32:34] Aqui tá as campanhas.
[01:32:34 - 01:32:35] Tá, aqui são as campanhas.
[01:32:35 - 01:32:36] Ah, ele tá filtrando.
[01:32:36 - 01:32:37] Ah, ele filtra por objetivo.
[01:32:37 - 01:32:38] Legal.
[01:32:38 - 01:32:59] Então, agora eu vou clicar aqui em Get Insides e vou colocar esse objetivo.

---

## 📄 Transcrição Integral Contínua

vou colocar para gravar aqui. Então galera, vamos iniciar agora a nossa live e hoje falaremos sobre como ser um Meta Tech Provider, além de resumir diversos conteúdos que nós vimos durante a semana. Hoje nós vamos, eu vou mostrar para vocês como criar um MCP que é integrado ao Meta Ads para que a gente possa realizar ações avançadas. Por que que a gente vai falar, Bruno, a gente não pode usar direto o MCP?
da Meta Ads. O MCP atualmente permite uma porcentagem limitada de ações. Por exemplo, digamos que você queira que o Cloud analise um funil de vendas das suas campanhas. Então você vai querer que o Cloud analise visualização de conteúdo ou visualização de página, ADD to cart, begin checkout, push-raise. Porém, o MCP da Meta, ele não permite, ele não oferece esses eventos para o Cloud
de analisar. Isso é um problema da capacidade do MCP. Então eu vou criar aqui para vocês ao vivo, mostrar a criação de como fazer exatamente isso, essa configuração do MCP da Meta, um MCP personalizado que é integrado à Meta de forma que a gente consiga então obter essas informações. É um processo que não
não é tão simples, não é tão simples, mas a gente vai falar, eu vou mostrar o passo a passo e a ideia é que depois vocês consigam replicar esse conteúdo que eu vou mostrar, né? Que eu vou mostrar para vocês como fazer e através disso vocês podem expandir para qualquer outro, para qualquer outro,
outro objetivo que vocês queiram, né? Outro objetivo que vocês queiram, né? Qualquer outra coisa que vocês queiram aqui na Meta. Então, vamos lá. Primeiramente, o que é um Meta Tech Provider?
O Meta Tech Provider é uma credencial que a Meta disponibiliza para desenvolvedores, empresas, pessoas que queiram desenvolver soluções com a Meta de forma oficial.
Para isso, você precisa passar por algumas etapas, né? Desde a criação do app, ter uma conta desenvolvedora e tudo, e a Meta vai analisar se o seu, se o seu app está em conformidade com as políticas da Meta antes de então te autorizar.
Com isso, a Meta vai permitir que a sua solução, ela possa agir em nome de outros usuários. Então, eu sou o Bruno, eu vou conectar aqui as coisas e vou conseguir ver minhas campanhas.
Se qualquer outra pessoa quiser conectar a BM dela, que é a Business Manager, né? Que é a conta de anúncios, e ela usar o MCP para verificar as contas dela através do meu MCP,
ela, para isso, ela vai precisar logar a conta dela no meu MCP, no fluxo de autentificação.
E, com isso, para que o meu aplicativo possa fazer isso, eu preciso da autorização especial da Meta, de Meta Tech Provider.
Então, resumindo, é para isso que serve, para a gente conseguir realizar ações para outros usuários em nome do nosso, aqui do nosso, da nossa aplicação.
Então, vamos lá. Eu vou criar do zero aqui um app, tá? Porque eu vou expor credenciais, que a gente vai utilizar, e depois eu vou apagar o app claramente, para não ter problema.
Então, a primeira coisa que a gente tem que fazer, na verdade, é criar uma conta de desenvolvedor.
aqui, vou colocar aqui no criar conta de desenvolvedor, meta.
Inscrição, desenvolvedor, vamos ver se é esse aqui.
Aqui, registration.
Meus apps, acho que o meu, por já ser registrado, não vai aparecer, justamente por eu já ter esse registro.
Mas, você pode
fuçar aqui, enquanto estiver conectado a conta, acesse.
Concorde com os termos.
É isso mesmo. Então, você vai acessar esse link,
tá? Ou, fazer igual eu fiz no YouTube,
acessar,
e aí, você vai criar a sua conta.
Deixa eu ver se é esse aqui também.
Esse aqui, ó.
Então, aqui, beleza.
Aqui é uma conta da meta, verificação, parará.
Você vai criar.
Depois que você criar,
você vai ser direcionado para uma tela parecida com essa,
tá?
Que vai mostrar as tecnologias, tudo.
Você vai clicar aqui, então, em meus apps.
Aqui, se for uma conta recente de vocês,
não vai mostrar nenhum app, né?
Um que você acabou de criar.
O meu vai mostrar todos aí que eu já tenho.
Fechar aqui,
para ficar limpa a nossa tela.
E, ok.
Agora, eu vou criar um novo aplicativo.
E, com isso,
vou colocar o nome da...
Aqui, eu vou colocar
meta.
meta...
Não, não pode colocar meta, desculpa.
Aqui, eu vou colocar, então,
mcp
ads
b2tech,
nome da minha empresa.
Aqui, eu vou colocar o e-mail
bruna.
arroba
b2tech.io
Avançar.
Caso de uso,
eu quero que seja
gerenciar anúncios
com a API de marketing.
Gerenciar anúncios
app,
gerador de apps.
Com o gerador aqui,
gerenciar...
Criar e gerenciar
anúncios de apps.
Não, não quero de app.
Vai ser só esse por enquanto.
Então, avançar.
E aqui, eu vou selecionar
qual ABM
que eu quero utilizar.
Vou pegar só essa aqui.
Aqui,
está tudo certo.
Avançar.
A sua...
Ah, uma coisa.
A sua ABM,
ela precisa ser verificada.
Não pode ser qualquer ABM.
verificada significa
que você já
mandou o comprovante
da sua empresa.
Enfim,
ou no seu CPF.
Eu não sei se pode,
mas eu acho que sim.
E criar aplicativo.
Aí, eu vou colocar
a minha senha aqui.
Então, ele está criando...
Então, ok.
Criou a parte inicial
do nosso app.
Agora,
já para a gente adiantar,
eu preciso pegar
algumas informações
que são as informações
de política
de privacidade,
termos de uso.
Vou pegar aqui.
Porque a gente
precisa utilizar elas
para...
Aqui em configurações
do app,
em básico.
Acho que minha cara
está na frente, né?
Deixa eu colocar
meu rosto para cá.
Então, eu cliquei aqui
em básico.
Aqui o envio...
Está falando para a gente
colocar aqui
domínios do aplicativo.
Vou colocar
o meu da minha empresa.
Privacidade,
esse aqui,
que eu acabei de copiar.
E aqui,
o URL dos termos de serviço.
Pegar uma foto aqui qualquer.
Eu tenho a foto do...
Vou colocar aqui
do meu logo mesmo.
Então, vamos embora.
Continuando aqui.
Categoria.
Vou colocar
utilitários
e produtividade.
Aqui não vou colocar
nada agora.
Deixa eu ver
se está tudo certo.
Namespace,
eu vou colocar aqui
mcp
mcp ads.
Não pode ter...
Não pode conter letras
minús...
Minúsculas?
Não, só pode conter letras
no meu formato.
mcp
ads.
B2
stack.
Qual foi?
Traços.
Está certo.
Só pode conter letras
minúsculas.
Ué, está certo, pô.
Deixa eu ver se é a quantidade
de caracteres.
É.
Então, vai ser só isso.
Ok?
salvar alterações.
Qual foi?
URL da política.
Eu acho só que ele bugou,
mas está tudo certo.
Deixa eu ver de novo aqui.
Ícone do aplicativo.
Ícone da política de privacidade.
Deixa eu ver se tem algum erro aqui.
Facebook, né, galera?
Sempre dá um bug.
Deixa eu dar um F5
para ver
se ele já salvou
e só está metendo louco.
A princípio, ele já salvou
e está tudo certo.
É, está tudo certo.
Era só o Facebook mesmo.
E, beleza.
Então, temos aqui as...
Já pegamos, já fizemos essa parte inicial
e agora a gente pode publicar o nosso app.
Então, clicando aqui em publicar.
Publicar significa que a gente vai conseguir utilizar ele
para fazer ações externas.
Então, deixa eu ver aqui no botão
que não está aparecendo
porque está meu rosto de novo.
Deixa eu só fazer isso aqui.
E aqui.
Publicar.
Certo?
Ok.
Agora, eu vou fazer o seguinte.
Eu vou abrir o VS Code.
Da última vez, a gente criou
utilizando
a gente criou
utilizando
o
terminal
e hoje nós vamos
utilizar o VS Code
porque é algo que a galera
tem mais costume, né?
Então,
só minimizar para cá.
Colocar aqui.
O app foi publicado
com sucesso.
Então, vamos dividir a tela.
Só para ficar de boa.
Aqui.
Eu vou
abrir um folder.
Vou criar um novo folder.
Que é uma pasta.
MCP
MetaAds.
Selecionar.
E pronto.
Deixa eu ver só como está aí.
Beleza.
Então, só vou diminuir aqui
para garantir que vai mostrar tudo.
Ok.
Temos
aqui
o nosso projeto.
Agora,
eu posso
pegar aqui
o meu...
Eu posso usar
o Starter Pack
para a gente
utilizar
ou eu posso
começar do zero
criando
cada arquivo
do jeito e tal.
Mas eu vou
utilizar
o meu
GitHub
que é público
para todo mundo
utilizar.
que é
justamente
para quando você
está iniciando um projeto.
Você não começar
com o projeto
pelado.
Ele já vem
com vários
arquivos.
Inclusive,
eu mostrei
na última live.
Só pegar aqui
o tutorial.
Beleza.
Git clone.
Então,
vou
abrir aqui
WSL
que é
o Windows
for Linux
e aqui
eu vou
utilizar
esse comando
git clone.
Ele acabou
de clonar.
Agora,
eu posso
utilizar
o seguinte
comando.
Vou ver se vocês
estão me vendo aí.
Vou utilizar
o comando
de copiar
que é o
CP.
Eu vou
já estou aqui
então
eu vou fazer o seguinte
CP
vou adentrar
o
Cloud
Code
Starter Pack
ponto
que é para pegar
o que está dentro dele
e vou jogar ele
para esse caminho
aqui.
Ok?
Então,
eu vou pegar
o conteúdo
que está dentro
do
Starter Pack
e vou jogar ele
para dentro
do nosso
projeto.
Deixa eu ver,
faltou
menos R.
Vou colocar
aqui
menos R
e pronto.
Está aqui,
certo?
E agora
eu posso
apagar
o
Starter Pack
porque a gente
já copiou
o conteúdo
dele
para dentro
do nosso
arquivo.
Beleza,
está bonitão
agora.
Já começamos
com
hooks,
skills,
settings,
tudo configurado
e isso
está de graça.
A única coisa
que você tem
que fazer
é acessar
esse link
que eu vou
jogar aí
para quem quiser
e não tiver.
Eu já
divulguei ele
também
lá no meu
Instagram
e basta
você dar
uma estrelinha
aqui
para ajudar
e manter
esse projeto
gratuito.
Ok?
Então,
beleza.
Temos aqui
já
aqui temos
algumas coisas
que eu vou tirar
porque
as credenciais
eu gosto
de fazer
a gestão.
Então,
aqui,
permissão,
ele consegue
a permissão
e eu vou
retirar
esse
read aqui
que é
que impede
ele de
acessar
o meu
arquivo
de credenciais
porque
eu quero
que ele
acesse
nesse caso.
Então,
aqui,
porque
eu
decidi
que para mim
nesse caso
vai
fazer sentido.
Então,
ok,
apaguei
aqui
as opções
que bloqueiam
ele
de conseguir
acessar
o meu
projeto.
Ok,
deixa eu ver,
Cloud,
disable,
não sem esse
tráfego,
posso tirar
esse aqui
também,
não quero
nesse caso.
E aqui
os hooks,
está tudo
certinho,
enable
all,
aqui eu vou
colocar
true,
então eu estou
habilitando
todos os
MCPs
e ok.
Agora,
porém,
eu estou
dentro,
eu clonei
o repositório,
certo?
Então,
eu não quero
mais que ele
utilizar
esse repositório
conectado
do GitHub.
Eu vou
apenas,
então,
usar o
comando
git
remote,
git
remote,
se não me
engano,
remove
origin.
Então,
ele já,
quando,
em AWS
Linux,
quando você,
ele se dá
um comando
e não acontece
nada,
é porque ele
funcionou.
Se der
errado,
vai dar
uma mensagem
de erro,
então,
e agora,
eu vou
também,
rm
menos r,
eu acho
menos m,
eu vou
remover
o ponto
git,
que é
criado
automaticamente,
deixa eu ver,
faltou,
deixa eu ver
se é
menos r,
rm
remove
regular,
ah,
ele está
só
confirmando,
então,
confirmei,
ok,
ls
menos a
ou menos
la,
para ver
se ele
ainda está
ali,
deixa eu ver
se é só,
ele ainda
está mostrando
que existe,
então,
vou fazer um
rm
novamente,
menos m
ou rf
ponto
git.
e agora,
novamente,
o comando
para confirmar,
agora foi,
agora ele apagou,
tá?
Então,
agora,
nós,
eu acabei
de apagar
a conexão
com o
repositório
do GitHub
que a gente
clonou,
então,
ok,
já fizemos
alguns ajustes,
aqui já temos
nosso git
nor,
que é muito
importante,
aqui,
depois eu vou
até melhorar
esse git
nor,
para
já incluir
git
ignore,
o arquivo
env,
aqui,
eu poderia
usar um
outro processo,
mas eu vou
colocar o
env local
e ok,
então,
está tudo
bloqueado
agora,
e agora,
eu vou
criar um
novo
arquivo,
estamos
juntos,
Renatão,
então,
aqui,
eu vou
criar um
novo
arquivo
chamado
.envi
.local,
que é onde
nós vamos
incluir
as nossas
credenciais
para
criação
desse
MCP
da
meta
ads,
então,
aqui,
já tem
algumas
informações,
eu vou,
lembrando que
esse app,
eu vou
deletar
as coisas
dele
depois,
ou eu vou
rotacionar
as credenciais,
tanto faz,
não dá na
mesma,
então,
aqui,
eu vou
em
basic,
porque eu
quero
pegar
esse
treco
daqui,
nada
demais,
só
API
de
conversão,
então,
aqui,
eu vou
pegar
essa
informação,
eu vou
chamar
de
meta
underline
app
id,
galera,
hoje,
eu estou
querendo mais
rápido,
tá,
eu não
estou
tão
didático,
mas,
no dia
lá,
eu vou
mostrar,
até porque
isso aqui
é uma
continuação
da aula
que a gente
fez
na
quinta,
então,
eu estou
indo mais
rápido aqui,
mas,
lá no dia
da imersão,
eu vou
mais pausado,
tá,
então,
aqui,
meta
app
id,
meta,
agora,
eu estou
colocando as
credenciais
que a gente
vai usar,
meta
secret
key,
ok,
que mais
que vamos
utilizar aqui,
meta
aqui a princípio
tudo de
bom,
tudo de
bom,
aqui eu vou
pegar
umas
informações
já para
facilitar
a minha
vida,
que eu vou
utilizar
o
ngroc
para
conseguir
expor
o nosso
servidor
de teste,
então,
aqui eu vou
pegar
de um
projeto
que eu já
criei,
porque aí
fica mais rápido,
fica menos
retrabalho,
deixa eu ver
onde que eu posso
ter colocado,
pegar
aqui,
então aqui eu vou
já colocar
aqui o que a gente
vai utilizar
do ngroc,
depois eu explico
para que serve,
não vou utilizar
por enquanto
nada de
referente
a
nada referente
a como é
falar?
banco de dados
nem nada,
então,
agora eu vou,
aqui já temos,
deixa eu ver aqui,
eu vou configurar
um login
para,
que é esse login
que o,
que as pessoas
vão utilizar
para conseguir
conectar
ao meu
MCP
para poder
obter
dados
da,
da campanha
lá da MetaAds,
então aqui o nome
vai ser
MCP
Ads
B2
Tech
Avançar
Geral
Business Message
API do Instagram
Standards
for
Conversion
for Message
aqui,
por enquanto eu vou
testar esse,
senão a gente,
então vai ser
o token
usuário via
de sistema
nunca
acesso a páginas
tem que ser
necessário
conta de anúncio
é um ativo
necessário
permissão
de gerenciamento
e o resto
não precisa
então ok
selecionar
permissões
de leitura
de
gerenciamento
de anúncios
e
tá
ops
esses também
ok
e criar
vou
esse aqui
é o ID
do login
então aqui
vai ser
meta
app
login
id
igual
então
já tô colocando
tudo aqui
porque quando eu for
falar com o Claudião
ele já vai
saber fazer
tudo certinho
então ok
galera
já não esquece
de deixar like
no vídeo
aí tá
compartilhar
compartilha
com todo mundo
aí
então ok
então criamos
então já temos
aqui
as credenciais
já tenho
também
aqui a
configuração
que deixa eu ver se
falta alguma coisa
aqui
eu preciso
também
pegar essa
url
que é o url
de teste
e vou
aqui
domínios
permitidos
vou meter
esse cara
aqui
na verdade
se é domínio
não é url
então eu tenho
que tirar
esse https
senão ele vai
travar
ok
vou também
colocar o meu
b2
b2
stack
.io
ah ele tá
salvando
eu dei enter
né
esqueci
e aí
eu vou
como é que ele vai
facebook
hoje tá demais
então aqui ó
eu vou
isso aqui
eu vou deixar
do jeito que tá
forçar
https
ok
aqui eu vou pegar
agora sim
essa url
completa
vou colocar
aqui
e também
pegar
o meu
site
para
autorização
também
coloquei uma
vírgula sem
querer
ok
aqui
b2
stack .io
acho que só bugou
e vou salvar
alterações
vou dar um
f5
pra ver se ele
salvou
faltou aqui
o
b2
stack .io
e agora sim
se você
acha
que é só
o seu
sistema
que tem
bug
você tá
vendo que não é
não
e a gente
tá falando
do facebook
ok
então inicio rápido
já colocamos
aqui
configurações
deixa eu ver
se no painel
aparece alguma
coisa que eu posso
ter esquecido
aqui
gerenciar
anúncios
com a api
vamos ver
se faltou
aqui alguma
configuração
ok
então vamos analisar
aqui
o que falta
então temos
business
at set
user profile
acess
manager
já tá pronto
para teste
meio não precisa
page read
ok
aqui a princípio
tudo certo
vamos ver aqui
em configurações
se falta alguma
coisa
aqui
documentação
da api
marketing
ok
tá no limitado
porque
a gente
precisa
aqui que a gente
vai fazer uma
validação
deixa eu ver
aqui
ele dá
esse bug
aqui de visual
então beleza
antes da gente
testar
eu preciso
fazer
configurar o fluxo
de autentificação
lá
com o Claudião
tá
então aqui
já temos
webhook
deixa eu ver
se assim
inicio rápido
tem alguma coisa
guia de inicio rápido
create
id
o que que é
deixa eu ver
create
an edge
campaign
avançar
a princípio
token de acesso
então não
ah
falta uma coisa
aqui
aqui
eu preciso ter
o meta
access
token
e eu vou
criar
um agora
pra gente
utilizar
deixa eu ver
só que eu vou
como eu coloquei
token de sistema
então eu vou
fazer o seguinte
eu vou
abrir aqui
minha conta
mano
o conteúdo
que eu tô
passando
pra vocês
não existe
em outro lugar
só digo isso
aqui
b2tech
vou pegar
aqui
configurações
vou em
usuários
do sistema
adicionar
aliás
adicionar não
vou utilizar
esse aqui
que já existe
gerar token
vou escolher
o app
que eu acabei
de criar
mcp
ads
b2tech
avançar
nunca expirar
nenhuma permissão
disponível
deixa eu ver
o que
ah
eu acho que é
ué
esquisito
deixa eu ver
o que falta
aqui
usuário de sistema
deixa eu ver
aqui em apps
cadê o que eu acabei
de criar
ele ainda não
aparece aqui
então provavelmente
ah tá aqui
então conectar ativos
deixa eu ver se falta
alguma coisa
bom vou conectar
esse ativo aqui
ok
contas de anúncio
na verdade aqui
não teria
por que
deixa eu ver
ativo aqui no parcero
ativos conectados
aqui acho que não
vamos ver se foi só um bug
para variar
aqui cota de anúncio
usuário de sistema
se pode instalar
geral token
vou gerar token
vamos ver se agora vai normal
mcp
avançar
nunca
atribua a função
atribua uma função
do app
ao usuário do sistema
função do app
do usuário do sistema
então
deixa eu ver
aqui
pessoas
muito estranho
muito estranho
bom
pessoas
estou aqui
certo
então atribuir
ativos
acho que é isso
vamos ver aqui em app
eu quero
gerenciar
todos os apps
vou atribuir
ativos
sim
confirmar
ok
vamos ver se foi
vamos dar um F5
geralmente
essa atribuição
deveria ter sido
feita automática
justamente porque
a conta que eu criei
foi utilizando
eu mesmo
então
o app
na verdade
então agora
usuário de sistema
deixa eu ver
se aqui tem
atribuir
ativos
eu vou atribuir
o mcp
gerenciar app
atribuir
ativos
ok
concluir
e agora
gerar token
vamos aqui
avançar
nunca
e agora foi
agora eu vou
checar
todas
essas aqui
tudo adicionado
continuar
e agora
tudo adicionado
provavelmente
vai pedir uma
verificação
ah não
já gerou
que bom
e
concluir
agora eu volto
aqui e adiciono
temos agora
todas as
credenciais
necessárias
para continuar
o nosso
desenvolvimento
então
então agora
eu vou
aqui
webhook
e vou
abrir aqui
o nosso
cloudion
então vai ser
wsl
esperar ele carregar
aqui
eu vou
por
a título de
costume
que é uma
boa prática
na verdade
eu vou
colocar o
python 3
e vou
criar um
ambiente
virtual
para não
comprometer
fazer o meu
sistema
com outra
com versões
de outras
enfim
o que acontece
quando você
vai criar um
projeto
às vezes
esse projeto
ele vai
ele precisa
de uma dependência
específica
de uma
versão da
biblioteca
então sei lá
vai utilizar
lá a versão
da api25
da meta
e
por algum
motivo
algum outro
projeto seu
está usando
a api24
ainda
e usando
uma versão
e uma função
que não existe
mais na api25
então se você
se eu
fizer uma
atualização
geral
pode ser
que quebre
aquele outro
projeto
então a gente
tem que manter
um repositório
virtual ali
sempre criado
para que evitar
esse tipo
de problema
de acabar
quebrando
outros projetos
que usam
versões
anteriores
de api
esse é
uma das
uma dos
motivos
aqui então
vai ser
python 3
menos m
venv
venv
esperar ele
carregar
ele vai demorar
alguns segundos
mano
essa aula
aqui
que eu
estou passando
ela na boa
é uma aula
que vale
acho que só ela
vale uns
15 pau
mas é isso
então ok
deixa eu ver
se as vezes
ele dá um
delay
para carregar
esperar ele
finalizar
pronto
agora
vou utilizar
o comando
source
venv
bin
barra
activate
opos
usei um
comando
uma letra
mais ali
pronto
agora ativou
como você sabe
que ativou
que apareceu
o venv
aqui
beleza
vou dar um clear
só para limpar o terminal
e agora vou usar o cloud
confiar nesse
nesse projeto
e agora eu vou fazer o seguinte
eu
poderia
pesquisar
a
a documentação
para justamente
criar
o que eu quero
aqui
porém
eu vou
fazer duas verificações
na verdade
eu vou primeiro
eu vou fazer o cloud
e disparar agendas
em paralelo
de pesquisa
então
eu vou
a primeira coisa
que eu vou fazer
aqui é consultar
os settings
porque
esse nome aqui
ele geralmente
é uma função
experimental
e as vezes ele fica
desatualizado
deixa eu ver
se está correto
se é a versão
correta
que é isso aí
possibilidade
permite o cloud
a criar time de agendas
em paralelo
barará
então
deixa eu só conferir
se é esse mesmo
tá
enquanto isso
enquanto eu confiro
eu vou
é
se fazer um
vou trocar a cor
do terminal
aliás
vou fazer um exit
primeiro
porque eu vou ter
que atualizar
umas informações
nos settings
aí para garantir
que ele já
tem a nova informação
vou criar com isso
deixa eu ver aqui
na verdade a gente
nem tem um
engine de pesquisa
aqui
então ele vai
spawnar sozinho
eu vou criar só um
diretório vazio
fazer aqui
a engines
para que ele crie
sozinho
tá
então ele mesmo
vai criar o agente
para a gente
para a gente
para a gente
clear
quase
você escreveu
tá
faltou
é só inverter
não sei o que lá
então
como eu disse
as vezes muda
então aqui
deixa eu pegar
aqui
só trocar isso aqui
por isso
só verificar
beleza
agora
que já está atualizado
eu vou
chamar o cloud
vou trocar aqui
a cor do terminal
color para red
e agora
eu vou
só porque eu quis
e agora
eu vou pedir
para ele fazer o seguinte
cloud
vamos criar
um mcp
que
conecta
a meta
ads
usando
minhas
credenciais
de
meta
tech
provider
provider
então vamos
criar barará
porém
preciso
que você
crie
e
coordene
dois agentes
de pesquisa
para que
depois
para que
depois
você crie
um
spec
driving
development
que é um
guia
que ele vai utilizar
para fazer a implementação
então
cloud
vamos criar um mcp
que conecta
meta ads
usando minhas
credenciais
meta tech
provider
porém
preciso que você
crie
coordene
dois agentes
de pesquisa
para que
depois
você crie
um spec
drive
development
do nosso
mcp
um agente
deve
pesquisar
a api
atualizada
atual
do
meta ads
eu acho
que está
na versão
25
ou superior
ok
para
fluxo
de
na verdade
então vamos
tá
então a api oficial
do meta
é
e
fluxo
de
não
cada um vai fazer
só uma coisa
outro agente
para
pesquisar
pesquisar
deixa eu ver
aqui
o fluxo
de
o out
de
login
do
facebook
ads
do facebook
só
e outro
para
pesquisar
a
documentação
atualizada
de
criação
de
mcp
cloud
ai
cloud
ai
barra
code
barra
cloud
code
vou usar o comando
ultra think
para ele pensar
melhor
para ele se esforçar
mais
e vou
aqui também
utilizar o comando
shift
acho que é
shift
tab
isso
para utilizar
o plan
mode
então ele vai
ele mesmo
ele vai
planejar
essa
execução
depois ele vai
perguntar
caso tenha
ele tenha
alguma dúvida
e aí ele vai
executar
de forma
muito mais
organizada
e efetiva
então agora
ah
e vou colocar
já tenho
todas as
credenciais
no
já tenho
todas as
credenciais
no ponto
env
local
colocar aqui
só para
localizar
vou falar
stack
para
produção
vamos
usar
aqui
vamos
utilizar
vamos usar
supabase
vou pegar um
valor lá
que eu coloquei
e
também
case
test
que é
que
test
aqui
supabase
para
banco
de dados
e
case
test
aliás
nesse momento
eu não vou
porque eu vou
fazer só um
teste local
senão vai
ficar muito
longo
por enquanto
vamos
criar
apenas
mcp
local
sem
banco
de dados
e sem
e sem
qual que é o nome
lá
é
cache
depois
não
só
é
depois
em
prod
usaremos
supabase
e
case
test
e
versal
e usaremos
versal
para
servidor
ok
crie o plan
detalhado
então
agora
ele vai
rodar
os dois
agentes
aliás
antes
ele vai
gerar
o plan
e em
seguida
ele vai
gerar
os dois
agentes
três
agentes
agentes
na verdade
né
é
galera
compartilha
live
que vocês
estão
vendo
aí
com
grupo
tal
pra
porque
pô
eu estou
ensinando
vocês
a criar
um
mcp
a criar
um
mcp
profissional
do cloud
com a meta
ads
melhor que o
da meta
ads
eu vou
falar que
esse mcp
vai ser
melhor que o
da meta
ads
e a gente
vai testar
ele na
prática
porque
primeiro
eu vou
perguntar
pra ele
uma coisa
utilizando
mcp
padrão
da meta
e depois
eu vou
utilizar
o meu
próprio
mcp
e vocês
vão
ver
que
ele pesquisou
que o mcp
não existe
até porque
é isso
que a gente
vai criar
então
ele está
agora
ele já
ativou
o agente
então
ele já
está rodando
ele já
spawnou
três agentes
não
dois agentes
ele spawnou
dois agentes
por enquanto
então
só o terceiro
que ele falou
que spawnar
ainda não
spawnou
então
agora
vamos
aguardar
deixa eu ver
o que ele fez
aqui
cloud
want
yes
ele só
pediu
permissão
pra acessar
uma url
yes
yes
deixa eu ver
ele criou
alguma coisa
aqui
settings
local
settings
agents
deixa eu
autorizar
aqui
tudo
que são
urls
de pesquisa
depois
pra facilitar
a gente
pode
incluir
domínios
que o cloud
pode pesquisar
e aí
com isso
ele vai
ele ganha
ele não
precisa
ficar pedindo
permissão
toda hora
aqui
então
só
autorizando
o que ele
tá fazendo
agora
ele spawnou
três agentes
então
e tá rodando
já agentes
em paralelo
pra depois
criar
o plano
de implementação
bora
todo mundo
aí
compartilha
esse link
que esse
conteúdo
é premium
inclusive
eu vou
esse conteúdo
galera
vou deixar
lá no
cloud
code
arquitet
porque é o
conteúdo
que já
me pediram
me pedem
toda hora
na verdade
e aí
vai ficar
disponível
pra quem é
do cloud
code
arquitet
criando
o MCP
o nome vai ser
criando MCP
da meta
melhor que o MCP
da meta
ele tá buscando
frente
barará
agora ele tá buscando
MCP inspector
que é uma
funcionalidade top
que a gente vai utilizar
pra testar na prática
ok
deixa eu ver só
se vocês estão
conseguindo ver
tudo aí
então
model context protocol
ele tá vendo
você consegue ver
as urls
que ele tá
pesquisando
deixa eu ver
se
por que ele tá
pedindo
ah
ask
npm
git commit
git push
git pub
ah
webfit
tá vendo
sacola
vou tirar
esse treco
daqui
mas agora
não vai
não vai
se aplicar
ele
depois eu tenho
que reiniciar
a sessão
mas com isso
ele vai parar
de ficar me pedindo
permissão
toda hora
não agora
porque como eu falei
primeiro
precisa
quando você faz
uma edição
pra atualizar
a sessão
que você tá
você tem que sair
e entrar de novo
esperar ele
organizar tudo
olha que só
que interessante
cada agente
tá executando
um executor
34 funções
outro
30 funções
e
todos eles
obterem
informações
atualizadas
que através disso
a gente vai gerar
um spec drive
olha os três agentes
aqui ó
que dispararam
e a gente pode
inclusive
deixa eu ver aqui
ó a gente pode
inclusive
ver
olha a task
do agente
isso aqui é o que o agente
tá pesquisando
olha o tanto de url
que ele já pesquisou
pra trazer
informação atualizada
se a gente
voltar aqui pro main
e pronto
ficar aqui na main
por enquanto
então deixa ele pesquisar
aí
agora ele tá
tá funcionando de boa
então
vamos só
aguardar ele
finalizar
essa parte
vou no banheiro
por enquanto
só aguardar aí
tá funcionando de boa
e aí
e aí
então vamos ver
o que que tá rodando
aqui
ele ainda tá rodando
os nossos agentes
vamos dar uma olhada
em algum outro aqui
cinco minutos
vamos voltar pra main
e vamos aguardar
ele finalizar o processo
aí de pesquisa
quanto isso
fazer um
propaganda
dia 20
desse mês
daqui a sete dias
teremos a imersão
onde
a imersão
agência
meta ads
onde nós vamos
criar
uma agência
completa
de times de agentes
que vão
criar
pra gente
campanhas
land pages
vai fazer
tudo que você pode
imaginar
inclusive o plus
vai ser
no próximo
quem entrar
quem entrar
já vai garantir
que é a inclusão
do google
ads
nesse
dentro da
da agência
então aqui
pegar o ultron
na verdade
ele é o meta
o ao vivo
aqui
o ultron
já tá aqui
os agentes
estão dormindo
por enquanto
vou ativar
aqui o ultron
ultron
beleza
ativa os agentes
de análise
de campanha
por gentileza
que a de manhã
deu boom
beleza
mas preciso saber
de qual cliente
você quer que eu rode
a análise
qual é o slug
do cliente
eu quero que eu liste
todos pra você escolher
não
pode utilizar
o Bruno Bracaioli
pronto
a análise
do Bruno Bracaioli
foi enfileirada
o processo
é o 218
FBC
começam em instantes
e levam alguns minutos
quando terminar
você pede o resultado
e eu repasso
os diagnósticos
e métricas
pra você
então
agora o ultron
tá desativado
não vai mais
eu ouvir
e agora
a análise
já começou
a rodar
e os agentes
vão então
analisar
todas as campanhas
ativas
e trazer o resultado
pra mim
e depois
posso usar o ultron
pra me explicar
o que que tá acontecendo
e tudo
e gerar
insights
e tudo mais
então
deixar
o outro
aqui pensando
e é isso
que a gente vai
criar
lá no dia
20
uma
agência
100%
feita por
inteligência artificial
que você consegue
conversar com ela
você consegue
tirar dúvida
pedir pra ela
criar campanha
ela faz de tudo
aqui por exemplo
tem algumas campanhas
a última aqui foi
acho que tinha dado
uma falha
no pagamento
das campanhas
olha o tipo de anúncio
que a IA cria
isso aqui é
100% gerado
com IA galera
100% gerado
com IA
através
eu não falo
eu só falo
cria campanha pra mim
e na verdade
nesse caso aqui
eu nem falo mais
todo dia ele faz
automática
essa geração
análise
ele faz análise
criação de campanha
tudo de forma
automática
isso é
e aí a galera
vem falar
não substitui
o gestor de tráfego
cara
não substitui
na boa
o treco
a IA faz tudo
faz a
eu era gestor de tráfego
eu estou falando
com propriedade
já tive
olha isso aqui
para
muito surreal
o nível de cria
de detalhe
tudo com a minha cara
tudo personalizado
olha os agentes
tudo isso
a criação
a copy
ele cria copy
ele cria
ele cria
a landing page
faz traqueamento
aqui é por exemplo
a landing page
que eu mostrei para vocês
foi criada pelo próprio agente
isso aqui é doideira demais
olha aqui
o agente que criou
e eu posso pedir
para ele analisar
e eu posso pedir
para ele fazer
ajustes pontuais
ao invés de ser
esse
esse pare de ser babá
eu posso pedir
para ele trocar
tudo isso
usando o comando
certo
então
é
só para vocês verem
que o futuro
isso aqui não é o futuro
isso aqui é o agora
quem ficar
insistindo
em fazer as coisas
do jeito antigo
vai ficar para trás
não tem jeito
então
aqui os agentes
ainda estão trabalhando
esperar
concluir
a análise
mas é só
para mostrar
para vocês
um pouco
da interface
e
depois
eu vou conectar
esse MCP
que a gente está criando
dentro
desse projeto
e aí
a gente vai poder
ter um funil
que a minha ideia
que eu queria
era ter um funil
de eventos
então
o Ultron
vai analisar
quantas landpages
quantos
add to cart
quanto
quanto
porcheis
enfim
e aí ele vai
identificar
gargalos no processo
ele vai falar
pô
tem um negócio
esquisito aqui
melhor a gente analisar
ver o que que é
então
tudo isso
utilizando
só que aí
beleza
só que pô
eu falei
eu quero fazer isso
aí eu fui pesquisar
o MCP
o MCP da meta
não permite
obter esse tipo
de dado
então
a gente cria o nosso
se a meta não fornece
a gente cria o nosso próprio
sem problema
só aguardar
o Claudião
finalizar
vou perguntar
para ele aqui
se você quiser
o Claudio está gerando
mas está demorando um pouco
eu vou falar assim
BTW
traço BTW
travou
meu amigo
ou
alguma
task
está demorando
assim
ele vai responder
para mim
o mesmo Claudio
que está executando
essas ações
coordenando
ele que vai responder
em paralelo
sem travar
a task principal
então isso
ó
o que
não travei
está tudo normal
ele falou
o que aconteceu
lancei 3 agentes
pesquisas em paralelo
eles levaram
darará
são pesquisas pesadas
30 buscas
2 já voltaram
com relatórios completos
então status
é 2 de 3
concluída com sucesso
a terceira meta marketing
api precisa ser refeita
porque o resultado
que o resultado se perdeu
por um erro de infra
não por demora
o próximo passo
do agente principal
será relançar a pesquisa da meta API
e depois partir para a fase de análise
do design do spec driving plan
nada travado
só uma
então um agente comeu bola
falhou
e ele mandou ele refazer
ele analisou
o resultado da pesquisa
e falou
tá uma bosta
faz de novo
então agora
vamos voltar aqui
deixa eu
como é que a gente volta aqui mesmo
é só da ESC
ó
todos os três
agente pesquisa
retornaram
completamente
e citei
o back-end report
agora eu tenho
uma fundação
sólida
sobre marketing
API 25
fluxo de autentificação
2.0
login for business
e MCP server
construction
ok
então vamos lá
agora ele vai fazer
as perguntas
para poder seguir
com o spec
então qual o escopo
de ferramentas
read gestão segura
vamos ver
leitura completa
de contas
campanhas
escrita de gestão
criar editar
pausar
writes
curiados
como pay
como pausage
operações destrutivas
e operações destrutivas
exigem
confirm
vai ser
read gestão segura
deixa eu ver
acima
criar criativos
upload de imagem
vídeo
pixel
vamos por enquanto
só nesse
token estático
no envy
aqui
alt 2 completo
embutido
no MCP
vai ser
alt 2 completo
embutido
no MCP
Python
desacupado
no transport
vai ser
local
Python
com lógica
de domínio
Python local
estreita
na versão
desacupado
no transport
vai ser esse aqui
porque
quando você vai criar
um MCP
ele roda diferente
local e na versão
são coisas diferentes
tem que fazer
uma mudança
depois
fazer uma refaturação
para usar
como
em produção
modelo de contas
para
conta única
própria
conta
recomend
multi client
desde
já modela
múltiplos clientes
business
como track
provider
system
user
business
super cliente
mais robusto
mas existe
persistência
de token
conflita
com 100
bancos de dados
no escopo
atual
faz sentido
eu tinha esquecido
desse detalhe
foi
eu tinha falado
para não ter
bancos de dados
para justamente
só testar
o fluxo
aqui
pensar
interface
distrata
para no prod
exportar
vários
então
tá bom
vai ser
esse aqui
provavelmente
ele vai
pedir para eu
atualizar
a primeira
coisa que eu falei
no início
porque ela vai
conflitar
com a terceira
mas vamos ver
se ele consegue
resolver
só ele mesmo
então ele falou
as suas decisões
estão travadas
tipo
travado
de um sentido
de fixo
né
então ele tá falando
só
que ele vai
fazer diferente
no início
para
para fazer
de teste
local
e depois
quando for
a real
a implementação
para a Supabase
para a Supabase
não
para a Versa
aí a gente vai ter
o Supabase
vai ter
o Multitenant
que é para você
ter vários usuários
e aí ele fica
de fato
um produto
algo comercial
que você pode
até vender
essa natura
enfim
então
então só
agora ele vai
criar o Spec
e depois
eu vou encerrar
essa sessão
para justamente
limpar o conteúdo
dela
e apenas
e criar
o novo Spec
em Waves
de implementação
tá
pra quê?
pra gente ter
certeza
que cada passo
ele vai utilizar
a máxima capacidade
da
dele
e não
porque na verdade
é o seguinte
vamos lá
qual é o problema
quando você tem
uma sessão
muito longa
então você fala
você começa a conversar
com o Cloud
ele vai
juntando tokens
a cada turno
que é uma conversa
entre você e ele
esses tokens
vão acumulando
então ele
é sempre
reenviado em peso
pra
o Cloud
ter contexto
quando esse contexto
se acumula demais
muitas informações
que você tem
lá no começo
ou lá no meio
se perde
tá
tem até um termo
até um artigo
chama
lost in the middle
lost in the middle
perdido no meio
que quando tá muito
grande o contexto
o Cloud
se esquece das coisas
então
sempre bom você manter
deixa eu ver
o que ele tá falando
aqui
verificação
deixa eu ver aqui
se ele já criou
o plan
acho que não
então
verification
mcp.json
registration
project scope
studio
ele tá usando
studio
beleza
versão
futura
path
aqui
tá
ele deixa
ele vou
autorizar
porque ele
esse aqui
é só a criação
do plan
e também
galera
aproveitar
compartilhar
com vocês
aqui no
linkedin
que eu já postei
o meu certificado
mas
só
deixa eu ver
aqui
experimento
vir aqui
no meu perfil
e mostrar pra vocês
o meu certificado
do
ccaf
é
tem que estar
em competência
exibir credencial
então
esse aqui
é o meu certificado
é da própria
Antropic
é a única
certificação
oficial
da Antropic
ok
e
se você quiser
obter
essa certificação
não é fácil
a prova
é bem difícil
a prova
dependendo
do seu caso
você não consegue
traduzi-la
na hora
mas
ela
ela é totalmente
você pode realizar
essa prova
e passar
o risco é
se você não se preparar
corretamente
pra essa prova
você
não vai poder
fazê-la
novamente
durante
seis meses
então
você
tentou fazer a prova
não passou
demora seis meses
pra você conseguir
fazer de novo
e sem falar que
pra você fazer
essa prova
você precisa
fazer através
de uma
empresa
partner
da Antropic
e a minha empresa
é partner
da Antropic
então
eu tô lançando
por causa disso
por ter conseguido
essa credencial
foi difícil
eu me dediquei
bastante
eu tô lançando
um treinamento
100%
focado
em
quem quer
se fechar
aqui esquisito
nada a ver
um bug
eu
criei
nossa
que coisa esquisita
não era pra estar aí
mas beleza
eu criei
um treinamento
uma comunidade
eu criei
uma própria
plataforma
que gera
simulados
pra
quem
quiser
obter a
certificação
do CCAF
e
essa
prova
do CCAF
ela tem
aqui no site
ela tem
eu passo
e coloco
mais informações
são seis cenários
que são
cobrados
agente do suporte
ao cliente
sistema de pesquisa
multi-agent
cloud code
para fluxo
de trabalho
isso aqui é de
por exemplo
você
edita
algum arquivo
já vai para
produção
e tal
então é
mais focada
em fluxo
de workflow
do dia a dia
geração de código
com cloud code
produtividade
do desenvolvedor
com cloud code
extração de dados
estruturados
então
esse treinamento
aqui é um treinamento
premium
tá
é pra quem
quer obter
a certificação
da Antropic
é uma
certificação
extremamente
valorizada
o mercado
não tem
ninguém
com essa
certificação
no Brasil
são menos
de 100 pessoas
e as empresas
querem
pessoas
que têm
essa certificação
e
o valor
é
R$2.497
te dá direito
a um acesso
de um ano
onde você vai ter
mentoria semanal
pra você passar
nesse
na prova
específica
com conteúdo
e também
baseado na prova
em si
e
além disso
você ganha
acesso
a minha
plataforma
que eu criei
ops
que eu criei
específica
pra
gerar
simulado
dessa prova
então
você vai clicar
aqui em
depois de adquirir
né
você clica aqui
em entrar
já tenho
meu acesso
e aqui
tá
então
eu criei
as questões
que tem aqui
nesse
simulado
são do mesmo
nível
do CCAF
ah Bruno
a Antropic
tem uma prova
lá
pra você testar
mano
não vai
por aquela prova
aquela prova
é muito fácil
comparada ao CCAF
é ridícula
aquela prova
que eles colocaram
pra você testar
conhecimento
ela não te
prepara
pra você
fazer
e eu fiz
aquela prova
você tem uma noção
eu fiz a prova
de teste
da Antropic
lá deles
em 20 minutos
a prova
real do CCAF
eu demorei
duas horas
tá
então
só pra você
entender o nível
de dificuldade
é bem diferente
e
sabendo
sabendo disso
eu criei
essa plataforma
que gera simulados
então
e também
criei uma trilha
de aprendizado
então a pessoa
ela vai
percorrer
essa trilha
com os conteúdos
e tem ainda
o Ultron
aqui
pra
a Ultron
você tá me ouvindo aí?
tô sim
pode falar
sou o Ultron
seu doutor
para a certificação
CCAF
da Antropic
me diz
quer praticar questões
revisar algum domínio
específico
ou quer que eu veja
como tá
seu desempenho
até agora?
Ultron
eu tenho que melhorar
o seu timing
e também
o seu
a sua forma de gravar
e de ouvir
tá um pouco devagar
em comparação
ao
o outro Ultron
que eu tenho
em outra plataforma
minha
entendido
mas só pra deixar claro
configurações de áudio
velocidade de fala
e gravação
são da plataforma
que você usa
não algo
que eu controlo daqui
você vai precisar
ajustar isso
no lado dos
ele
óbvio
que ele não tá
preparado pra falar
com a de mim
né
que sou eu
então
por isso que ele falou isso
tudo certo
Ultron
eu sou seu administrador
por isso que
você tá falando isso
mas
eu tenho essa
eu que faço
o seu back-end
então fica tranquilo aí
fico tranquilo
mas preciso ser direto
independente de quem seja
o administrador
eu não tenho acesso
a configurações
de back-end
credenciais
ou detalhes
de implementação
da plataforma
isso fica fora
do meu escopo
por design
o que eu faço bem
é te ajudar
a passar no CCAF
quer começar?
não, não
é só isso mesmo
obrigado
aí você tá certo
eu que me equivoquei
tranquilo
quando quiser estudar
é só chamar
estou aqui
pronto
já desativei ele
então
esse é só
pra mostrar
o Ultron
que também tá integrado
nessa plataforma
então
quem adquirir
vai ter acesso
a comunidade
de alto nível
porque é um produto
high ticket
e são pessoas
que precisam
dessa certificação
então serão
CEOs
founders
desenvolvedores
arquitetos de software
e empreendedores
de forma geral
que querem
essa certificação
pra atuar
seja como consultor
como desenvolvedor
com o que quer que seja
então
é um produto
que ele já está pronto
já está disponível
pra quem quiser adquirir
e ele é
especificamente
focado
em passar na prova
beleza
então
recado dado
enquanto
ele já faz
aqui a primeira
implementação
deixei ele tocar
tá
ele decidiu
tocar
ele tá meio
com muita
como é que chama
quando a pessoa
tá com muita
iniciativa
mas provavelmente
ele vai parar
na M1
e a M2
eu vou pedir
pra ele criar
um arquivo
utilizando uma
boa prática
eu vou pedir
pra ele criar
um arquivo
de notes
pra ele registrar
o status atual
que ele fez
e numa nova sessão
a gente retomar
com o contexto limpo
isso é uma boa prática
inclusive
isso cai na prova
do CCAF
que ele fez
um arquivo
que ele fez
um arquivo
que ele fez
um arquivo
que ele fez
um arquivo
que ele fez
um arquivo
que ele fez
um arquivo
que ele fez
um arquivo
que ele fez
um arquivo
que ele fez
um arquivo
que ele fez
um arquivo
que ele fez
um arquivo
que ele fez
um arquivo
que ele fez
um arquivo
que ele fez
um arquivo
que ele fez
um arquivo
e ele tá
deixa eu ver
onde que ele tá
teste
infraestrutura
ele tá
desenvolvendo aqui
MCP meta ads
tá
beleza
se alguém tiver
qualquer dúvida aí
pode perguntar
que esse processo
aqui dele
provavelmente
vai demorar
mais uns 5
10 minutos
aí
que ele fez
um arquivo
que ele fez
um arquivo
que ele fez
um arquivo
que ele fez
um arquivo
que ele fez
um arquivo
que ele fez
um arquivo
que ele fez
um arquivo
que ele fez
um arquivo
que ele fez
um arquivo
que ele fez
um arquivo
que ele fez
um arquivo
que ele fez
um arquivo
que ele fez
um arquivo
que ele fez
um arquivo
que ele fez
um arquivo
que ele fez
um arquivo
que ele fez
um arquivo
que ele fez
um arquivo
que ele fez
um arquivo
que ele fez
um arquivo
que ele fez
um arquivo
que ele fez
um arquivo
que ele fez
um arquivo
que ele fez
um arquivo
que ele fez
um arquivo
que ele fez
um arquivo
que ele fez
um arquivo
que ele fez
um arquivo
que ele fez
um arquivo
que ele fez
um arquivo
que ele fez
um arquivo
que ele fez
um arquivo
que ele fez
um arquivo
que ele fez
um arquivo
que ele fez
um arquivo
que ele fez
um arquivo
que ele fez
um arquivo
que ele fez
um arquivo
que ele fez
um arquivo
que ele fez
um arquivo
que ele fez
um arquivo
que ele fez
um arquivo
que ele fez
um arquivo
que ele fez
um arquivo
que ele fez
um arquivo
que ele fez
um arquivo
que ele fez
um arquivo
que ele fez
um arquivo
que ele fez
um arquivo
que ele fez
um arquivo
que ele fez
um arquivo
que ele fez
um arquivo
que ele fez
um arquivo
que ele fez
um arquivo
que ele fez
um arquivo
que ele fez
um arquivo
que ele fez
um arquivo
que ele fez
um arquivo
que ele fez
um arquivo
que ele fez
um arquivo
que ele fez
um arquivo
que ele fez
um arquivo
que ele fez
um arquivo
que ele fez
um arquivo
que ele fez
um arquivo
que ele fez
um arquivo
que ele fez
um arquivo
que ele fez
um arquivo
que ele fez
um arquivo
pergunta aqui
queria tirar uma dúvida
da imersão
a agência MetaAds
irá
a agência MetaAds
irá gerar
páginas, copies, criativos, etc.
Isso mesmo?
Queria saber
o que ela vai cobrir
na imersão
na imersão
o que a gente vai criar
é exatamente
isso que vocês viram
aqui do Ultron
ele vai
os nossos agentes
cadê?
peraí
inclusive
para facilitar
a vida de todo mundo
eu no início
da
quando a gente começar
a imersão
eu vou fornecer
o Spec Drive
and Development
pronto
para vocês
ou seja
cara
você só vai dar o comando
Cloud
constrói aí
ele vai construir tudo
sozinho
para você
porque
justamente
eu já vou ter dado
o Spec Drive
mas eu vou mostrar
mesmo assim
o passo a passo
para que não só
você tenha
como desenvolver
mas também
que você entenda o processo
não adianta nada
você
ao meu ver né
talvez alguém discorde
mas não adianta nada
você
só
ter aquilo
sem saber de fato
como que constrói
tudo etc
ele meteu o louco
ele fez tudo aqui galera
caraca
velho
Claudião
se funcionar
de primeira
mas enfim
então
é
ele vai fazer
exatamente tudo isso
ele vai
criar campanhas
completas
ele vai editar
conseguir editar
as campanhas
que ele criou
ele consegue
monitorar a performance
baseado em ctr
cpc
cpa
todas as métricas
padrões ali
da meta
ele consegue também
fazer o traqueamento
da landing page
que ele criar
ele
é
acho que é isso
e a interface
de
aqui a interface
de comunicação
também
já vai estar
disponível
para todo mundo
deixa eu ver se
eu estou atualizado aqui
acabou de entrar
a análise que ele
pediu
que eu pedi na verdade
então aqui ó
resultados
tudo isso foram os agentes
que puxaram
e eles mesmos
já deram
aqui ó
realocar verba
manter pausada
e realocar a verba
deixa eu ver
manter pausada
e realocar a verba
para a vencedora
vendas lp
escalar
manter active
e realocar a verba
das irmãs perdedoras
aplicadas
para essa vencedora
ou tá gerando
um cpa aqui
deixa eu ver
ele não puxou
ele puxou cpa
mas não tá mostrando aqui
eu vou atualizar a interface
para mostrar também
ele
mas a gente consegue ver
se
ele não colocou
aquilo
com cpa
então se é 4 vendas
125
média ali de
entre 20 e 30 reais
por compra
produto de 147
tá suave
então aqui a mesma coisa
esse aqui tá melhor
candidata reativação controlada
observar
não é de interface 3
aqui
uma coisa que eu tô achando é
o mcp
talvez não esteja pegando
os dados
do status
de se a campanha
tá ativa ou não
porque ele tá falando aqui
candidata reativação controlada
como segundo monitor de
motor de vendas
eu tenho certeza que essa aqui
não está desativada
mas beleza
aqui
aqui
observar
300
resultados
tem
enfim
aqui
é a gente
lapidar
então
primeiro
tem que ver o que mcp
tá retornando
caso contrário
eu posso até
integrar esse mcp novo
que eu tô criando aqui
então
com isso
né
que igual eu falei
que a meta
o mcp da meta é bom
porém limitar alguns pontos
pra que
consigamos então
ter os dados
mais completos
e
corretos
pra gente conseguir de fato
melhorar
a performance
e tudo mais
uma coisa que a galera
às vezes demora pra entender
é
o Cloud IA
ele
sabe
fazer tudo
mas você tem que
ensinar o seu jeito
que você quer que seja feito
se você não
fizer isso
ele vai fazer as coisas
achando que tá certo
então aqui
tem que ter o fator humano
nesse caso
de observar
e gerenciar
então eu identifiquei aqui
que
essa
essa parte de análise
eu criei
na sexta ou na quinta
na quinta acho
e
eu ainda não tinha validado
então aqui eu tô validando
tanto que só tem três aqui
cadê
aqui ele tá mostrando só
tem
não deixa eu ver
ele puxou tudo isso
puxou
então ele tá fazendo ó
desde o dia 30
isso aqui provavelmente
for
não tá
já sei o que que é
essa análise aqui
ela tava sendo feita
mas
eu atualizei
aqui no dia
foi
provavelmente aqui no dia 12
e no dia 11
eu atualizei
nesse padrão aqui
e ainda não tinha checado
se quais métricas
estavam retornando
e tudo certo
mas sem problema
então
the studio works
inframizer
let me define
a round trip
call
list
as accounts
ele tá
ele mesmo tá testando
mas vamos ver
porque
model of console protocol
Spectre
ele tá testando via
lá o
mas eu não ainda
eu acho que ele não vai conseguir
porque eu ainda não subiu o Ngrok
o Ngrok
o Ngrok é
expõe a sua máquina
em um túnel autenticado
que se chama SSL
então
Peterson Oliveira
cheguei agora
dá um overview
do projeto
basicamente eu tô criando
um MCP da meta
melhor que o MCP da meta
o MCP da meta
ó
done
MCP da meta local
is build verify
ele ó
ele criou
33
testes
que foram
que passou
só que
aqui eu já vou
passar conteúdo do CCAF
ele mesmo criou o teste
e ele mesmo testou
a menos que ele tenha usado um agente
deixa eu ver se tem um agente aqui
no cloud
agents
não tem
mas
tem a skill
code review
ok
secret check
tem algumas skills aqui
mas
é muito possível
em casos
em casos simples
o próprio negócio dele vai funcionar
porém em casos mais complexos
é bom você usar um outro cloud
em outra sessão
pra fazer os testes
e verificar
porque
ele mesmo criou
ele mesmo tem a lógica
do raciocínio
então
a boa prática
melhor
é um cloud
de outra sessão
realizar
a
realizar
a
mas ele conseguiu ó
filha da mãe conseguiu
ele puxou aqui ó
as impressões e o custo
e eu sei que essa conta
gastou isso mesmo
então
cara
a menos que ele tenha usado
mcp da meta
pra
enfim
meter o louco
mas vamos ver
então deixa eu ver o que ele fez aqui
a gente
pra gente testar
eu vou fazer o seguinte
eu vou perguntar pra ele
qual é
qual é
a url
que devo
usar
no
deixa eu pegar aqui
que a gente ainda não testou
a gente ainda não testou
com o
ngrok
cadê aqui
pegar o env
com o ngrok
para
para
depois
para
depois
para depois de
para depois testar
o fluxo
de
autentificação
e de
get data
das campanhas
só jogar eu
um pouco pra cá
pra não ficar no meu rosto aqui
ok
então
qual é a url
barará
darará
então
ok
vamos ver ele
se ele já traz pra gente a informação
pra gente ativar
o nosso ngrok
eu tenho que abrir um terminal
vou abrir um terminal aqui paralelo
WSL
e vou ativar
tá o nosso ngrok aqui
quando a gente for testar
se tiver funcionando
vai aparecer
200
aqui dizendo que
conectou
então vamos aguardar
só pra confirmar aqui a url
cuidado
esta página de webhook
não é o que você precisa
o webhook direct
não é as coisas diferentes
uma mcp construída
não usa webhook
ué
o que faz
meta
faz
post
para o servidor
avisando
nosso mcp usa
não implementa endpoint
webhook
o que
é o que
o que
não entendi
o que é
meta faz
post do seu servidor
avisando
aonde o navegador
é direcionado depois login
se você colocar o dngrock
a verificação vai falhar
o nosso servidor
não expõe endpoint
o que de fato
configurar
painel
do app
painel do app
caso de uso
facebook login
settings
valid
já tinha feito isso
talvez por isso tenha funcionado
então
só conferir aqui
painel do app
caso de uso
facebook login
settings
então
isso aqui provavelmente
é para
a
api de marketing efetiva
por enquanto
acho que ele fez só o fluxo
de autentificação
então
vamos ver aqui
configurações
não
não é aqui não
é aqui esse
configurações
e aqui temos
o re
de redirecionamento
vou colocar aqui
se ele não autorizar
é porque
ele puxou o domínio
vou dar um f5 aqui
ou pode ser
face bug
então eu vou aqui colar
deixa eu ver se ele jurou
com um erro aqui
que não está mostrando
fetch payload
não sei o que
aqui
o ris
parâmetros direcionamento
não sei o que
a princípio
ele está mostrando
não
teoricamente
eu vou pegar assim
deixa eu fazer só um
tá
vamos fazer o seguinte então
de redirecionamento
para verificação
não é isso não
autentificar
usar o modo escrito
forçar a reautenticação
IPM
login
navegador
incorporado
desautorizar
início rápido
configurações
modelo
princípio
está correto
eu vou fazer o seguinte então
fluxo de autenticação
se quiser gerar novamente o token
depois chame meta login
abre o diálogo
e ele fez o fluxo de autentificação
ele fez o fluxo de autentificação
deixa eu testar essa parada aqui primeiro
porque ele está falando um negócio mas não sei se é bem isso que ele está falando
deixa eu ver configurações avançado aqui está tudo certo
eu vou voltar na tela
deixa eu ver aqui vamos em painel
aqui vou em para baixo
aqui vou em para baixo
embaixo. Configurações. Interessante, porque aqui, confirmar com ele,
tirar um print maior.
Como não precisamos dessa config para os webhooks, a ideia é fluxo de autentificação e, depois,
get data de campanhas. Ultrafink.
Então, vamos ver.
Ele está vendo a captura de tela.
Aqui, independentemente, eu vou precisar criar um verify token. Vou colocar aqui meta verify token.
Eu vou colocar aqui, confirmado pelo print, você colocou o real. Isso está no lugar errado.
E se ficar, vai falhar. A meta faz um get verificação, o hub do token, o nosso servidor não responde a isso.
Tipo, ele não é um endpoint. Resposta direta, não. Você não precisa dessa.
Remover a assinatura, fecha.
Fluxo de autentificação. Para o seu objetivo, autentificar, o webhook não entra.
Antes de te mandar mexer no board, deixa eu checar uma coisa para ocupar trabalho, tipo validade do token que já está.
Ele vai testar o token para ver se ele está disponível.
Eu nunca vi esse jeito que ele está fazendo, tá?
Sempre, geralmente, tem um fluxo de validação de webhook aqui.
Isso muda tudo.
Achar importante.
Nunca expira.
Seu token é um sister-user, não expira.
Com todos os escopos, o get da campanha, você não precisa de nenhuma config no dashboard.
Nem webhooks, nem redirect.
Já funciona agora.
Continua puxando.
Deixa eu te provar isso ao vivo, puxando campanhas da sua conta ativa.
Só tem que tomar cuidado para ver se ele não está usado.
Ele conseguiu.
Ele achou o nome da campanha, mas a princípio ele conseguiu de fato.
Funcionou.
Campanhas reais, métricas, os últimos 30 anos, inclusive, active, campanha de trabalho, nada foi configurado.
Abhook, não precisa.
Respondendo direto, não precisa do ebook.
Fluxo de autenticação, você também não precisa no seu caso.
Token que você...
Ah, tá.
Não precisa agora, porque eu estou usando só a minha conta.
Mas quando provavelmente tiver o servidor, aí vai precisar.
Esquece o dashboard, MCP já está registrado.
Abio cloud, code na pasta do projeto.
Então, eu já entendi.
Antes, quero testar pelo MCP inspector.
Seria possível.
Vou fechar esse aqui, que não precisa.
Aqui, muito provavelmente, vai ser quando for multi-tenant.
E quando a gente precisar persistir dados aqui para essa live, eu estou gravando.
Sim, dá para testar MCP inspector tranquilamente.
A melhor forma de exercitar a tool antes de ir para o cloud.
Vamos subir isso.
Aí, eu tenho que ver o seguinte.
Se dessa forma ele vai conseguir conectar ao cloud real, vai ser só no cloud code.
Independente, eu já faça a configuração aqui.
Criar o Supabasios, caramba.
Para a gente testar direto no cloud.
Inspector no ar.
Abre essa tela.
Então, vamos abrir aqui.
Ele está muito...
Ele está muito...
Eu não gosto tanto desse jeito dele.
Ele está muito...
Deixa que eu faço.
Não era bem isso.
Não é desse jeito bem que eu gosto.
Aqui já está em Studio.
Ok.
Vamos conectar.
Listou.
Vamos lá.
Listar recursos.
Account Research.
Ele listou todas as contas.
Aqui.
Interessante.
List template.
History.
Research read.
Então, aqui ó.
MCP meta ads.
Já está conectado.
Aqui.
Account Research.
Ele abriu o list template.
Mas, enfim.
O que que ele puxou?
Será que ele já listou e puxa tudo?
Não.
Ele listou só as contas.
Tools, tasks, apps, pings, princípio.
Isso aqui é da própria...
É a forma oficial da Anthropic para você testar seus MCPs.
List templates, que é a execução.
E aqui o...
Account.
Então, beleza.
Ele funcionou.
Mas eu fiquei com essa dúvida.
Porque...
Account Research.
Vou tirar um print e mandar para ele.
Porque isso aqui...
Beleza.
Mas e aí?
Cadê o get data?
Teoricamente, era para...
Era para aparecer...
Essa...
Essa...
Account Research.
Mas também...
Painel esquerdo.
Vem preenchido.
Estúdio.
Abra tools.
Lish.
Tools.
Tools.
Ah, tá vendo?
Era para aparecer outras...
A menos...
Tool.
Lish.
A menos...
Tool.
Lish.
As tools aqui...
Meta refresh.
Lish.
Edge accounts.
Não.
As tools estão aqui de fato.
Agora, por que...
Research.
Tools.
Ah, tá aqui.
Meu Deus.
Tá aqui, ó.
Meta login.
Meta status.
Meta status.
Lish campaigns.
Não.
As tools estão aqui de fato.
Agora, por que...
Research.
Tools.
Ah, tá aqui.
Meu Deus.
Tá aqui, ó.
Meta login.
Meta status.
Meta...
Lish campaigns.
Então, vamos listar campanhas.
Tem que colocar o account ID, né?
Então, primeiro, vamos de list account ID.
Ele listou.
Não.
Vamos rodar aqui.
Então, rodou.
Ele retornou para a gente aqui, ó.
O que eu quero é essa aqui.
Account.
Essa account ID.
Ok.
Agora que eu já tenho a account ID, vamos...
Aqui a gente tá testando as funções do MCP que a gente criou.
Vamos de list campaign.
Account ID.
Coloquei o que eu copiei e run.
Ele puxou.
Trouxe aqui as campanhas.
Daily budget.
Ok.
Porém.
Ele puxou list, list, etc.
List creatives.
Get insides.
Eu vou pegar.
Deixa eu ver.
Esse get insides.
Ele pede o quê?
Objetive ID.
Objetive ID.
Ele vai pedir get insides.
Vamos ver aqui, ó.
Cara, esse MCP tá 39 bilhões de vezes melhor que o da meta ads.
No sentido de quantidade de coisa que dá pra conseguir.
Update.
Create.
Olha o tanto de coisa que esse MCP vai conseguir.
Primeiro, fugos de autenticação.
Refresh token.
O próprio MCP pode se reautentificar.
Listar as contas.
Listar campanhas.
Listar conjuntos.
Listar anúncio.
Listar criativo.
Listar insides.
Rodar insides report.
Criar campanha.
Atualizar campanha.
Pausar campanha.
Criar conjunto em uma campanha.
Atualizar.
Criar anúncio.
Pausar.
Ele faz muita coisa além do que o MCP da meta.
Deixa eu ver esse get insides.
Por quê?
Eu acho que a gente pode melhorar isso aqui.
Ele level.
Ah, tá, tá, tá, tá.
Campanha.
Objetivo ID.
Eu não faço ideia o que é esse objetivo ID.
Deixa eu ver aqui.
Meta refresh token.
Foi enlist campaign.
Esquema.
Ah, aqui ó.
Objective type.
Objective.
Account ID.
Pô, eu não consigo ver meus resultados anteriores para não ficar refazendo esse treco.
Acho que é aqui.
Tool call.
Então, seria essa account ID.
Só conferir.
Aqui tá as campanhas.
Tá, aqui são as campanhas.
Ah, ele tá filtrando.
Ah, ele filtra por objetivo.
Legal.
Então, agora eu vou clicar aqui em Get Insides e vou colocar esse objetivo.
