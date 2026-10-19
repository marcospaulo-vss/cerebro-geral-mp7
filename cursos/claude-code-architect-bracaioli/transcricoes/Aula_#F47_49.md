---
tipo: transcricao-aula
curso: Claude Code Architect
especialista: Bruno Bracaioli
modulo: "09. Módulo 5 - Construindo Projetos Reais com Claude Code"
tag: "#F47"
message_id: 49
duracao_minutos: 18.6
tamanho_mb: 304.37
atualizado: 2026-10-19
---

# #F47 01. Preparando o Ambiente VS Code, WSL e Claude Code

- **Curso:** [[cursos/claude-code-architect-bracaioli/CURSO|Claude Code Architect (Bruno Bracaioli)]]
- **Módulo:** `09. Módulo 5 - Construindo Projetos Reais com Claude Code`
- **Duração:** `18.6 min` | **Tamanho do Arquivo Original:** `304.37 MB`
- **Cérebro de Referência:** [[cerebros_referencias/Bruno_Bracaioli/PERFIL_E_FRAMEWORKS|Dossiê Bruno Bracaioli]]
- **Voltar ao Índice:** [[cursos/claude-code-architect-bracaioli/00_INDICE_CLAUDE_CODE_ARCHITECT|Índice de Aulas]]

---

## ⏱️ Transcrição Detalhada com Carimbos de Tempo

[00:00 - 00:29] Fala galera, bem-vindos a mais uma aula aqui do nosso treinamento e agora vamos falar sobre o VS Code, tá? Ele é bem simples de instalar também, bem parecido com o Cloud Desktop. Você vai selecionar a versão de acordo com o seu sistema operacional, no meu caso aqui seria o Windows, tá? E aí ele já vai fazer o download rapidinho e aí depois basta você clicar aqui, que eu acho que estava no meu rosto na frente, mas o meu já está instalado, então por isso que
[00:29 - 00:59] ele deixa só, por favor, fecha-se então. O meu já está instalado, mas sempre default, pode seguir o default dele, que como eu falei, default é a configuração padrão. Depois, quando você fizer o download, ele vai abrir nessa configuração aqui, tá? Provavelmente vai ter mais uma aba, mas é muito parecido com isso. E aqui, só fazer um tour rapidamente, aqui você tem a questão, as opções de você abrir projeto, salvar, duplicar Workspace, eu não
[00:59 - 01:01] não vou entrar muito em detalhe nisso, tá?
[01:02 - 01:05] Muito provavelmente você já deve conhecer o Vias Code, né?
[01:05 - 01:08] Mas uma dica, dicas legais aí para você utilizar,
[01:09 - 01:13] para que você possa extrair o melhor dessa ferramenta,
[01:13 - 01:16] você vem aqui em Extensões,
[01:16 - 01:19] e aí você pode clicar em Recommended,
[01:19 - 01:21] Recomended, né? Recomendado.
[01:21 - 01:25] E aí aqui você pode escolher, por exemplo,
[01:25 - 01:27] relacionado à linguagem que você vai utilizar,
[01:27 - 01:30] como Python, Node, JavaScript, TypeScript,
[01:30 - 01:32] tem várias coisas aqui,
[01:32 - 01:34] integração com GitHub, enfim,
[01:35 - 01:36] aqui de Markdown, né, do MD,
[01:37 - 01:40] e tem várias outras aqui que você pode...
[01:40 - 01:43] Docker, que você pode dar depois uma fuçada
[01:43 - 01:44] para ver qual delas...
[01:44 - 01:47] E tudo isso aqui são extensões, né?
[01:47 - 01:50] São como se fossem programinhas que você baixa
[01:50 - 01:51] para muito da...
[01:51 - 01:53] Ah, tem esse P-Service aqui, que interessante,
[01:54 - 01:54] nem tinha visto.
[01:55 - 01:57] mas você...
[01:57 - 01:59] É, que você baixa para deixar,
[01:59 - 02:00] às vezes é uma questão ali
[02:00 - 02:03] de corretor automático, né?
[02:03 - 02:05] Porque tem até coisas mais legais,
[02:05 - 02:06] tipo, de colocar...
[02:06 - 02:08] Legais no sentido de...
[02:08 - 02:09] De hop, de zoeira,
[02:09 - 02:10] de colocar ali um som
[02:10 - 02:11] quando faz alguma coisa, enfim.
[02:12 - 02:14] Você depois dá uma navegada aqui,
[02:14 - 02:16] tem umas extensões bem interessantes.
[02:16 - 02:18] Mas eu recomendo basicamente as...
[02:18 - 02:20] Mais vi de produção, né?
[02:20 - 02:22] Do caso, então, por exemplo,
[02:22 - 02:23] o...
[02:23 - 02:24] Para Python, para como eu já...
[02:24 - 02:26] Javascript, como eu já citei.
[02:26 - 02:28] Então, beleza, esse aqui é o VS Code.
[02:29 - 02:31] E aí, para a gente trabalhar com VS Code,
[02:32 - 02:35] você vai digitar o ctrl aspas dupla.
[02:35 - 02:37] Ele abriu aqui no meu...
[02:37 - 02:38] No meu projeto, tá?
[02:38 - 02:40] Ele abriu, na verdade, na...
[02:40 - 02:41] Na raiz aqui do meu usuário.
[02:42 - 02:44] E você, na verdade,
[02:44 - 02:46] você vai abrir o seu folder,
[02:47 - 02:49] o que a gente já fez lá na aula passada, né?
[02:50 - 02:51] Que a gente...
[02:51 - 02:53] Nós clonamos o Starter Pack.
[02:53 - 02:55] Aliás, nós baixamos o zip.
[02:55 - 02:57] E ele está...
[02:57 - 02:59] Esse aqui é o download.
[02:59 - 03:03] Eu tinha criado ele dentro do...
[03:03 - 03:04] Deixa eu ver...
[03:04 - 03:04] Lembrei...
[03:04 - 03:05] Projects.
[03:05 - 03:05] Aqui.
[03:06 - 03:08] Então, select folder.
[03:08 - 03:11] E a gente começa a trabalhar com ele, tá?
[03:12 - 03:14] Então, aqui, já acessamos o projeto.
[03:14 - 03:15] E aí...
[03:15 - 03:18] E aí, para você começar a trabalhar com o Cloud,
[03:18 - 03:20] nós vamos, na verdade, primeiro,
[03:20 - 03:23] baixar o WSL, tá?
[03:23 - 03:25] Que é o mesmo comando que a gente utilizaria
[03:25 - 03:27] para trabalhar com o...
[03:27 - 03:28] Daria para usar o PowerShell,
[03:28 - 03:29] que é o do Windows.
[03:29 - 03:32] Mas o Cloud, ele foi feito para rodar
[03:32 - 03:33] em terminal Linux, né?
[03:33 - 03:37] Então, o mais indicado pela própria Anthropic
[03:37 - 03:39] é você utilizar o WSL for Windows
[03:39 - 03:42] e direto lá no Ubuntu,
[03:43 - 03:44] no terminal Linux direto,
[03:44 - 03:46] caso você tenha um computador Linux,
[03:47 - 03:48] que usa o sistema operacional Linux.
[03:49 - 03:50] Então, aqui, primeiramente,
[03:50 - 03:52] nós vamos instalar o WSL.
[03:53 - 03:53] Install.
[03:54 - 03:56] O meu já está instalado, tá?
[03:56 - 03:58] Então, não vou precisar...
[03:58 - 03:59] Por isso que ele deu esse erro aqui.
[03:59 - 04:00] Feita a instalação,
[04:00 - 04:02] depois que você fizer a instalação,
[04:02 - 04:04] você vai usar simplesmente o comando WSL.
[04:05 - 04:06] Muito provavelmente, em algum momento,
[04:06 - 04:07] durante a instalação,
[04:07 - 04:08] ou nesse comando de ativação,
[04:08 - 04:09] ele vai te dar...
[04:09 - 04:10] Vai falar para você colocar uma senha
[04:10 - 04:12] de administrador, né?
[04:12 - 04:13] Do sudo,
[04:13 - 04:15] para você conseguir executar comandos
[04:15 - 04:16] como administrador.
[04:16 - 04:18] Então, se ele pedir...
[04:18 - 04:19] Se estiver vendo aí,
[04:19 - 04:21] ele vai pedir para você criar uma senha.
[04:21 - 04:23] Depois, você vai usar o comando.
[04:23 - 04:25] Nós vamos atualizar o nosso sistema operacional,
[04:25 - 04:27] porque é uma boa prática, tá?
[04:28 - 04:31] Então, sempre vamos fazer isso.
[04:31 - 04:32] E aqui, vamos usar o comando
[04:32 - 04:36] sudo apt-update
[04:36 - 04:39] 2x comerciais
[04:39 - 04:47] sudo apt-upgrade-y
[04:47 - 04:50] aqui, eu vou colocar a minha senha.
[04:53 - 04:55] E ele vai fazer...
[04:55 - 04:56] Verificar as atualizações necessárias
[04:56 - 04:58] e vai fazer as atualizações.
[04:58 - 04:59] O meu já...
[04:59 - 05:01] Minha máquina já estava atualizada, né?
[05:01 - 05:03] Então, já não foi rápido.
[05:03 - 05:04] Mas, provavelmente,
[05:04 - 05:06] se eu for a primeira vez,
[05:06 - 05:07] vai demorar um tempinho.
[05:08 - 05:09] Não tem problema.
[05:09 - 05:12] Depois disso, nós temos que instalar o npm,
[05:12 - 05:14] só que o npm não dá para instalar ele diretamente.
[05:14 - 05:16] Para isso, temos que instalar o node.
[05:16 - 05:17] Então, você vai usar esse comando aqui
[05:17 - 05:21] e enter.
[05:21 - 05:23] E depois, esse comando aqui
[05:23 - 05:26] que vai estar todos eles
[05:26 - 05:28] aí para vocês no material.
[05:29 - 05:31] Vamos verificar a versão da instalação.
[05:31 - 05:32] Então, node
[05:32 - 05:34] version
[05:34 - 05:37] e depois npm
[05:37 - 05:39] ver se está tudo certinho
[05:39 - 05:42] version, tá?
[05:42 - 05:43] Então, zero bala.
[05:43 - 05:44] E agora, finalmente,
[05:44 - 05:45] vamos usar o comando
[05:45 - 05:46] npm
[05:46 - 05:48] install
[05:48 - 05:51] menos g
[05:51 - 05:53] arroba
[05:53 - 05:54] antropic
[05:54 - 05:55] traço
[05:55 - 05:55] ai
[05:55 - 05:57] barra
[05:57 - 05:58] cloud
[05:58 - 05:59] cloud
[05:59 - 06:01] code.
[06:01 - 06:01] E beleza.
[06:02 - 06:03] Adicionou dois pacotes aí.
[06:03 - 06:05] Enfim, já estava instalado.
[06:05 - 06:05] Barará.
[06:06 - 06:06] Alguma atualização.
[06:06 - 06:08] E para a gente saber
[06:08 - 06:09] se está tudo certo,
[06:10 - 06:11] cloud
[06:11 - 06:12] dois traços
[06:12 - 06:13] version.
[06:13 - 06:15] Então, está aqui
[06:15 - 06:16] nossa versão do Cláudio.
[06:16 - 06:18] E para garantir
[06:18 - 06:19] que, né,
[06:19 - 06:21] caso você vá desenvolver projetos em Python,
[06:21 - 06:22] você vai usar esse comando também
[06:22 - 06:25] que é a instalação.
[06:25 - 06:27] Deixa eu ver se eu certinho.
[06:27 - 06:27] Tá.
[06:28 - 06:29] A instalação do Python
[06:29 - 06:30] e também para criar
[06:30 - 06:32] a criação de ambientes virtuais
[06:32 - 06:32] e o pip.
[06:33 - 06:34] E aqui vamos ver as versões
[06:34 - 06:36] Python 3
[06:36 - 06:40] version
[06:40 - 06:40] e
[06:40 - 06:42] pip
[06:42 - 06:43] 3
[06:43 - 06:45] pip é o instalador, tá?
[06:47 - 06:48] Barra
[06:48 - 06:49] version.
[06:50 - 06:51] Beleza.
[06:51 - 06:52] Tudo instalado
[06:52 - 06:53] corretamente
[06:53 - 06:54] com,
[06:55 - 06:55] já com
[06:55 - 06:56] o nosso
[06:56 - 06:57] Cláudio rodando.
[06:57 - 06:57] E agora,
[06:57 - 06:58] para ativar o Cláudio,
[06:58 - 06:59] nós vamos digitar
[06:59 - 07:00] Cloud.
[07:02 - 07:03] Como ele está perguntando
[07:03 - 07:04] se pode confiar
[07:04 - 07:05] nesse folder,
[07:05 - 07:05] né,
[07:05 - 07:06] nesse diretório.
[07:07 - 07:08] E pronto.
[07:08 - 07:10] O Cláudio já está ativo.
[07:10 - 07:11] Obviamente,
[07:11 - 07:12] na primeira vez
[07:12 - 07:13] que você for usar,
[07:13 - 07:14] ele vai pedir para você
[07:14 - 07:15] conectar na conta
[07:15 - 07:16] da Anthropic.
[07:16 - 07:16] Então,
[07:16 - 07:17] provavelmente,
[07:17 - 07:17] ele vai gerar um link
[07:17 - 07:18] para você fazer a autentificação.
[07:19 - 07:20] Feito uma vez,
[07:20 - 07:20] pronto.
[07:20 - 07:22] Já vai conseguir utilizar
[07:22 - 07:23] tranquilamente.
[07:23 - 07:24] E aí,
[07:24 - 07:25] você pode mandar um oi.
[07:27 - 07:28] E o Cláudio,
[07:28 - 07:29] ele vai responder.
[07:29 - 07:29] Oi,
[07:29 - 07:30] como pode ajudar.
[07:31 - 07:31] Beleza?
[07:32 - 07:32] E,
[07:32 - 07:33] aproveitando
[07:33 - 07:35] numa caja dada só,
[07:35 - 07:36] nós vamos,
[07:36 - 07:38] já instalamos o WSL,
[07:38 - 07:38] né,
[07:38 - 07:38] então,
[07:38 - 07:40] vamos brincar um pouquinho
[07:40 - 07:40] só para mostrar
[07:40 - 07:41] bem por cima
[07:41 - 07:44] sobre o WSL,
[07:45 - 07:45] né,
[07:45 - 07:45] então,
[07:45 - 07:46] você vai digitar ali
[07:46 - 07:47] WSL.
[07:47 - 07:47] Então,
[07:47 - 07:48] aqui,
[07:48 - 07:49] para a gente acessar
[07:49 - 07:50] o nosso projeto,
[07:50 - 07:51] vamos utilizar o comando
[07:51 - 07:51] cd
[07:51 - 07:53] barra
[07:53 - 07:55] ali,
[07:55 - 07:56] mnt
[07:56 - 07:58] barra c.
[07:59 - 08:00] Estamos no arquivo c.
[08:00 - 08:01] Se você,
[08:01 - 08:02] aqui,
[08:02 - 08:02] novamente,
[08:02 - 08:03] vamos dizer cd,
[08:04 - 08:05] o nome do projeto é
[08:05 - 08:08] business dossier,
[08:08 - 08:09] ls,
[08:09 - 08:11] vemos aqui dois arquivos,
[08:11 - 08:12] aparecem só dois,
[08:12 - 08:13] porque o ls não mostra
[08:13 - 08:14] arquivos ocultos,
[08:15 - 08:16] para a gente ver os arquivos
[08:16 - 08:16] ocultos,
[08:16 - 08:17] ls menos,
[08:18 - 08:18] outros,
[08:18 - 08:19] menos a,
[08:20 - 08:20] está aqui,
[08:21 - 08:22] aparecem mais arquivos,
[08:22 - 08:23] cd,
[08:23 - 08:25] .cloud,
[08:25 - 08:26] .cloud,
[08:26 - 08:26] .cloud,
[08:26 - 08:30] ls menos a,
[08:30 - 08:31] novamente,
[08:32 - 08:34] temos aqui o nosso projeto
[08:34 - 08:36] também funcionando,
[08:36 - 08:36] aqui,
[08:37 - 08:37] vou dar um cd,
[08:37 - 08:38] dois pontos para voltar,
[08:39 - 08:41] e agora posso digitar cloud,
[08:42 - 08:43] confiar,
[08:43 - 08:44] e pronto,
[08:44 - 08:46] esse é o famoso cloud CLI,
[08:46 - 08:49] e você pode começar a pedir as coisas aqui
[08:49 - 08:50] para ele também,
[08:50 - 08:51] qual a diferença,
[08:53 - 08:54] é que aqui você tem uma,
[08:54 - 08:55] talvez,
[08:55 - 08:57] ele foi feito para rodar isso aqui,
[08:57 - 08:57] tá,
[08:57 - 08:58] então,
[08:58 - 08:59] esse é o caso principal,
[09:00 - 09:01] mas,
[09:01 - 09:03] muita gente acaba não gostando muito,
[09:03 - 09:04] porque tem algumas dificuldades,
[09:04 - 09:07] que você não tem editores de texto,
[09:07 - 09:07] para,
[09:08 - 09:08] no caso,
[09:08 - 09:09] na verdade tem,
[09:09 - 09:10] por exemplo,
[09:10 - 09:11] se eu,
[09:11 - 09:12] eu posso clicar aqui,
[09:13 - 09:13] deixa eu sair desse,
[09:14 - 09:15] do cloud,
[09:15 - 09:15] do,
[09:15 - 09:17] você clica,
[09:18 - 09:19] ctrl c,
[09:19 - 09:20] duas vezes para sair,
[09:21 - 09:22] eu já estou aqui dentro,
[09:22 - 09:24] só vou dar um clear para limpar o terminal,
[09:24 - 09:25] e aqui,
[09:25 - 09:25] eu vou,
[09:26 - 09:27] digamos que eu queria editar o arquivo settings,
[09:28 - 09:28] né,
[09:28 - 09:31] então eu vou fazer aqui um cd.cloud,
[09:32 - 09:34] ls está ali o arquivo,
[09:35 - 09:37] e vou editar o arquivo,
[09:37 - 09:38] se eu quiser só ver o conteúdo,
[09:38 - 09:40] eu vou usar o comando catch,
[09:41 - 09:44] settings.json,
[09:44 - 09:46] aparece aqui o conteúdo do arquivo,
[09:47 - 09:47] e,
[09:47 - 09:49] se eu quiser editar ele,
[09:49 - 09:51] eu vou agora usar o comando nano,
[09:52 - 09:57] settings.json,
[09:58 - 10:00] e agora eu posso editar esse arquivo,
[10:00 - 10:01] e aqui,
[10:01 - 10:01] por exemplo,
[10:02 - 10:03] eu posso colocar,
[10:04 - 10:04] aqui,
[10:04 - 10:06] já vamos aproveitar para configurar,
[10:07 - 10:07] o nosso,
[10:08 - 10:09] ops,
[10:10 - 10:10] aqui,
[10:11 - 10:14] vou configurar,
[10:15 - 10:16] escrever o comando,
[10:17 - 10:18] para que a gente consiga criar,
[10:19 - 10:20] super agentes,
[10:20 - 10:21] times de agentes,
[10:21 - 10:21] então,
[10:22 - 10:22] cloud,
[10:23 - 10:24] code,
[10:25 - 10:25] esse,
[10:26 - 10:26] na verdade,
[10:26 - 10:27] deixa eu lembrar,
[10:28 - 10:29] acho que é cloud code,
[10:30 - 10:31] experimental,
[10:32 - 10:33] é isso mesmo,
[10:33 - 10:33] é isso mesmo,
[10:33 - 10:33] então,
[10:33 - 10:34] é cloud code,
[10:34 - 10:35] sp,
[10:35 - 10:37] experimental,
[10:38 - 10:39] team,
[10:41 - 10:42] ou é agents,
[10:43 - 10:44] agents,
[10:45 - 10:45] team,
[10:45 - 10:46] acho que é isso,
[10:47 - 10:48] dois pontos,
[10:49 - 10:49] e aqui,
[10:50 - 10:50] colocar um,
[10:51 - 10:51] ele,
[10:52 - 10:53] ativa,
[10:54 - 10:54] tá,
[10:54 - 10:55] essa configuração,
[10:56 - 10:56] depois,
[10:56 - 10:57] para você salvar,
[10:57 - 10:58] você vai digitar,
[10:59 - 10:59] control,
[11:00 - 11:00] não me engano,
[11:00 - 11:01] acho que é control x,
[11:02 - 11:02] aí você vai dar,
[11:03 - 11:04] apertar enter,
[11:04 - 11:05] ou y,
[11:05 - 11:06] y,
[11:06 - 11:07] na verdade,
[11:08 - 11:08] e depois,
[11:09 - 11:10] control o,
[11:12 - 11:12] ah não,
[11:12 - 11:13] aí depois,
[11:13 - 11:13] enter,
[11:14 - 11:15] e vamos conferir,
[11:15 - 11:17] se foi feita a edição,
[11:17 - 11:18] vou digitar aqui,
[11:19 - 11:19] cat,
[11:21 - 11:23] settings.json,
[11:24 - 11:25] vamos ver aqui,
[11:25 - 11:26] se foi feita,
[11:26 - 11:27] tá aqui,
[11:27 - 11:28] cloud code,
[11:28 - 11:28] experimental,
[11:28 - 11:29] agents,
[11:29 - 11:29] sim,
[11:30 - 11:31] ao fazer isso,
[11:31 - 11:32] nós,
[11:32 - 11:33] nós,
[11:33 - 11:34] a definimos,
[11:34 - 11:34] né,
[11:34 - 11:35] nós criamos,
[11:36 - 11:36] a,
[11:37 - 11:37] ativamos,
[11:38 - 11:38] melhor dizendo,
[11:39 - 11:40] a criação de super agentes,
[11:40 - 11:41] de team agents,
[11:42 - 11:42] né,
[11:42 - 11:43] agentes que são criados ali,
[11:43 - 11:44] de forma efêmera,
[11:45 - 11:46] pelo próprio cloud,
[11:47 - 11:47] e aí,
[11:47 - 11:48] você fala,
[11:48 - 11:48] Bruno,
[11:48 - 11:49] mas pelo amor de Deus,
[11:49 - 11:51] eu vou ter que usar esse negócio de comando aí,
[11:51 - 11:51] não,
[11:51 - 11:52] você não vai precisar não,
[11:52 - 11:53] você pode utilizar,
[11:53 - 11:54] só que na verdade,
[11:54 - 11:56] você não vai conseguir fazer esse nível de edição,
[11:56 - 11:57] que eu fiz aqui,
[11:58 - 11:59] utilizando o cloud desktop,
[12:00 - 12:02] mas você pode utilizar o VS Code,
[12:02 - 12:03] fica muito mais simples,
[12:04 - 12:05] você vai vir aqui,
[12:05 - 12:06] no ponto cloud,
[12:07 - 12:08] e vai,
[12:08 - 12:10] aqui em settings,
[12:10 - 12:11] e descer aqui,
[12:11 - 12:12] beleza,
[12:12 - 12:14] a edição que nós tínhamos feito,
[12:15 - 12:18] e a gente pode editar diretamente por aqui também,
[12:18 - 12:18] então,
[12:18 - 12:18] por exemplo,
[12:18 - 12:19] vou aproveitar que eu já estou aqui,
[12:20 - 12:20] e vou,
[12:21 - 12:22] aliás,
[12:23 - 12:24] fora aqui de permissions,
[12:24 - 12:25] eu vou colocar
[12:25 - 12:27] uma nova,
[12:27 - 12:29] abrir aqui,
[12:29 - 12:30] uma nova chave,
[12:32 - 12:33] model,
[12:33 - 12:37] e vou escrever aqui,
[12:37 - 12:37] e vou escrever aqui,
[12:37 - 12:37] opus,
[12:37 - 12:39] plan,
[12:39 - 12:41] e a partir de agora,
[12:42 - 12:42] vírgula,
[12:42 - 12:42] né,
[12:42 - 12:43] para coisar,
[12:43 - 12:44] deixa eu só,
[12:44 - 12:45] deixa eu ver se é,
[12:45 - 12:45] ctrl shift,
[12:46 - 12:48] ctrl shift F,
[12:48 - 12:49] você aperta ctrl shift F,
[12:50 - 12:52] ele dá uma organizada no seu código,
[12:52 - 12:52] tá,
[12:52 - 12:53] então,
[12:53 - 12:54] ctrl S para salvar,
[12:54 - 12:57] e isso vai fazer com que o sistema utilize o opus,
[12:58 - 12:58] modelo mais inteligente,
[12:59 - 13:01] para fazer o planejamento do nosso projeto,
[13:02 - 13:02] enfim,
[13:02 - 13:04] obviamente você vai ter que usar o comando barra pleno,
[13:04 - 13:05] a gente vai ver depois,
[13:06 - 13:06] mas,
[13:06 - 13:08] e utilize o sonet,
[13:08 - 13:10] que é um modelo inteligente,
[13:10 - 13:11] porém um pouco mais leve,
[13:11 - 13:11] mais barato,
[13:12 - 13:14] para fazer de fato ali,
[13:14 - 13:15] criar o código,
[13:15 - 13:19] isso vai fazer com que você economize muitos tokens,
[13:19 - 13:19] tá,
[13:19 - 13:19] então,
[13:20 - 13:21] isso é bem legal,
[13:21 - 13:23] é uma configuração bem bacana,
[13:23 - 13:23] então,
[13:24 - 13:25] fizemos duas configurações aqui,
[13:26 - 13:28] o cloud code experimental agents tem,
[13:29 - 13:36] que faz com que o nosso sistema consiga criar agentes simultâneos,
[13:36 - 13:36] tá,
[13:37 - 13:40] sem a gente precisar de fato ali criar manualmente,
[13:40 - 13:42] e executar e orquestrar,
[13:42 - 13:43] então o cloud vai falar,
[13:43 - 13:43] não,
[13:43 - 13:44] faz isso,
[13:44 - 13:45] você faz aquilo,
[13:45 - 13:45] não sei o que,
[13:45 - 13:47] e ele vai monitorar o resultado,
[13:47 - 13:50] e aqui temos também a configuração,
[13:50 - 13:52] que faz o cloud,
[13:52 - 13:55] o sistema do cloud gastar menos,
[13:55 - 13:57] que ele vai usar o opus para pensar,
[13:58 - 13:59] e o sonet para executar,
[14:00 - 14:02] e aí aqui de volta no nosso CLI,
[14:02 - 14:08] se você aqui fizer o novo comando do catch settings,
[14:10 - 14:11] o outro json,
[14:12 - 14:15] você vai ver que a edição que nós fizemos aqui,
[14:16 - 14:16] do model,
[14:16 - 14:18] também já está feita,
[14:18 - 14:18] tá,
[14:19 - 14:19] então,
[14:19 - 14:20] se a gente executar aqui,
[14:21 - 14:23] se ele der dois pontos,
[14:24 - 14:24] cloud,
[14:26 - 14:26] ele,
[14:26 - 14:28] aqui ele puxou o opus plan,
[14:28 - 14:28] tá vendo,
[14:29 - 14:31] o opus plan é o que eu falei,
[14:31 - 14:33] que ele vai usar o comando,
[14:33 - 14:36] ele vai utilizar o opus para conseguir raciocinar,
[14:36 - 14:38] e para garantir,
[14:38 - 14:39] que garantir não,
[14:39 - 14:40] para isso funcionar de verdade,
[14:40 - 14:43] porque se eu mandar uma mensagem aqui,
[14:43 - 14:45] quem vai responder é o sonet,
[14:45 - 14:46] tá,
[14:46 - 14:47] então,
[14:47 - 14:48] o sonet respondeu,
[14:49 - 14:50] como é que eu sei que é o sonet?
[14:50 - 14:51] se eu digitar aqui,
[14:51 - 14:52] ctrl tab,
[14:53 - 14:56] não aparece a opção de auto mode,
[14:57 - 15:00] o auto mode é exclusivo do opus,
[15:01 - 15:01] tá,
[15:01 - 15:03] e se eu digitar aqui agora,
[15:04 - 15:04] model,
[15:05 - 15:06] enter,
[15:06 - 15:07] aparece os modelos,
[15:07 - 15:07] tá aqui,
[15:07 - 15:08] o opus plan,
[15:08 - 15:09] que a gente ativou,
[15:09 - 15:13] e aqui eu posso trocar para o opus 4.7,
[15:14 - 15:16] e agora se eu digitar shift tab,
[15:17 - 15:18] aparece o auto mode,
[15:18 - 15:19] tá,
[15:19 - 15:21] o auto mode é exclusivo do opus,
[15:21 - 15:23] que é aquilo que ele vai executar,
[15:23 - 15:25] sem pedir permissão para a maior parte das coisas,
[15:26 - 15:26] então,
[15:26 - 15:29] tem essa desvantagem quando você utiliza o opus plan,
[15:29 - 15:30] porque o sonet vai executar,
[15:30 - 15:32] ele vai ficar pedindo permissão,
[15:32 - 15:33] mas você economiza bastante,
[15:34 - 15:35] se você ativar,
[15:35 - 15:36] se você,
[15:36 - 15:37] vamos trocar aqui novamente,
[15:38 - 15:38] para o model,
[15:39 - 15:41] e escolher aqui o opus plan,
[15:42 - 15:43] que ele só aparece,
[15:43 - 15:45] se você fizer aquela configuração lá,
[15:45 - 15:45] tá,
[15:46 - 15:46] então,
[15:46 - 15:47] então,
[15:47 - 15:50] ele já falou que ele vai usar o opus,
[15:50 - 15:51] e se não o sonet,
[15:51 - 15:52] então aqui,
[15:52 - 15:54] para quando ele está utilizando,
[15:54 - 15:56] talvez alguém possa ter perguntado,
[15:56 - 15:56] pensar,
[15:57 - 15:58] alguém possa pensar,
[15:58 - 15:58] pô,
[15:58 - 15:59] mas,
[15:59 - 16:01] ao invés de ativar o opus plan,
[16:02 - 16:05] eu não poderia simplesmente utilizar o sonet,
[16:05 - 16:06] e só colocar aqui,
[16:07 - 16:07] plan,
[16:08 - 16:09] você poderia,
[16:09 - 16:11] só que o,
[16:11 - 16:12] isso vai fazer,
[16:12 - 16:15] o plano vai ser criado pelo sonet,
[16:15 - 16:15] né,
[16:15 - 16:16] se eu digitar aqui,
[16:17 - 16:18] barra,
[16:18 - 16:21] modo novamente,
[16:22 - 16:23] o sonet que vai criar o plano,
[16:23 - 16:25] e aí você perde a capacidade do opus,
[16:25 - 16:26] que é o mais inteligente,
[16:26 - 16:26] então,
[16:26 - 16:28] existe razão para isso,
[16:28 - 16:29] e,
[16:29 - 16:31] quando você executa,
[16:31 - 16:32] então,
[16:32 - 16:33] aquele comando lá,
[16:33 - 16:35] primeiro que ele vai habilitar para você o opus plan,
[16:35 - 16:36] e ele vai automaticamente,
[16:37 - 16:38] fazer essa configuração,
[16:38 - 16:39] essa troca,
[16:39 - 16:40] para o sonet,
[16:40 - 16:41] quando for executar,
[16:42 - 16:42] então,
[16:42 - 16:42] aqui,
[16:43 - 16:45] vamos jogar para cá novamente,
[16:46 - 16:46] mas,
[16:46 - 16:46] aqui,
[16:46 - 16:47] eu vou trocar,
[16:48 - 16:48] model,
[16:49 - 16:50] para opus plan,
[16:51 - 16:51] yes,
[16:51 - 16:52] swift,
[16:53 - 16:54] e aqui com play mode,
[16:54 - 16:54] beleza,
[16:55 - 16:56] agora,
[16:56 - 16:57] eu quero,
[16:57 - 16:58] digamos que a gente vai ali,
[16:58 - 16:59] executar,
[17:00 - 17:00] sei lá,
[17:00 - 17:01] eu quero que ele,
[17:01 - 17:02] eu posso,
[17:02 - 17:04] eu quero que ele use o máximo da capacidade dele,
[17:05 - 17:07] posso utilizar a barra e forte,
[17:09 - 17:09] e aí,
[17:09 - 17:11] você consegue escolher aqui,
[17:11 - 17:13] a nível de qual nível de inteligência,
[17:14 - 17:14] você quer que ele use,
[17:15 - 17:16] que é a mesma coisa,
[17:16 - 17:17] que a gente viu lá,
[17:17 - 17:18] no,
[17:18 - 17:18] aqui nesse,
[17:20 - 17:21] aqui nessa configuração do cloud desktop,
[17:22 - 17:22] né,
[17:23 - 17:24] só que aqui é mais legal,
[17:24 - 17:24] vai,
[17:24 - 17:25] é mais legal isso aqui,
[17:26 - 17:27] e aí,
[17:27 - 17:27] beleza,
[17:27 - 17:29] digamos que você colocou o high,
[17:30 - 17:31] se você quiser usar um atalho,
[17:31 - 17:33] você pode simplesmente digitar aqui,
[17:33 - 17:34] ultra think,
[17:35 - 17:36] também trocou a cor,
[17:36 - 17:38] isso já vai ativar automaticamente,
[17:38 - 17:39] o máximo de raciocínio dele,
[17:40 - 17:40] então,
[17:40 - 17:42] tem essas brincadeirinhas que a gente pode fazer,
[17:43 - 17:45] digamos que você está com um contexto gigantesco,
[17:46 - 17:46] aliás,
[17:46 - 17:47] eu vou deixar essa parte de comandos,
[17:47 - 17:48] para a próxima aula,
[17:48 - 17:49] porque ele vai ficar muito grande,
[17:49 - 17:49] então,
[17:50 - 17:50] mas,
[17:51 - 17:51] você acha que,
[17:51 - 17:53] você consegue fazer quase tudo em todos eles,
[17:54 - 17:54] menos,
[17:54 - 17:56] no cloud desktop,
[17:56 - 17:57] você não consegue editar na unha,
[17:57 - 17:58] igual a gente fez aqui,
[17:58 - 18:00] e algumas configurações iniciais,
[18:00 - 18:00] principalmente,
[18:01 - 18:02] se você não adquiriu,
[18:03 - 18:03] o,
[18:03 - 18:03] aquele,
[18:04 - 18:05] que eu criei,
[18:05 - 18:06] o repositório lá,
[18:06 - 18:08] com aquele atalho,
[18:08 - 18:09] o bootstrap,
[18:09 - 18:10] o cloud code bootstrap,
[18:10 - 18:11] você,
[18:11 - 18:11] talvez,
[18:11 - 18:13] tenha que editar algumas coisas na unha,
[18:13 - 18:14] para ficar mais poderoso,
[18:14 - 18:15] a sua configuração,
[18:16 - 18:16] mas,
[18:16 - 18:17] é isso,
[18:17 - 18:18] espero que tenham gostado dessa aula,
[18:18 - 18:19] na próxima aula,
[18:19 - 18:20] vamos falar sobre comandos,
[18:20 - 18:21] do cloud,
[18:22 - 18:22] aqui do cloud,
[18:23 - 18:23] que a gente pode utilizar,
[18:24 - 18:24] que,
[18:24 - 18:26] faz a gente ganhar muito tempo,
[18:26 - 18:27] de desenvolvimento,
[18:27 - 18:28] e é muito importante,
[18:28 - 18:30] para a gente conseguir ter resultados bons,
[18:30 - 18:30] então,
[18:30 - 18:30] é isso,
[18:31 - 18:31] espero que tenham gostado,
[18:31 - 18:32] fiquem com Deus,
[18:32 - 18:32] e,
[18:32 - 18:33] até a próxima aula.

---

## 📄 Transcrição Integral Contínua

Fala galera, bem-vindos a mais uma aula aqui do nosso treinamento e agora vamos falar sobre o VS Code, tá? Ele é bem simples de instalar também, bem parecido com o Cloud Desktop. Você vai selecionar a versão de acordo com o seu sistema operacional, no meu caso aqui seria o Windows, tá? E aí ele já vai fazer o download rapidinho e aí depois basta você clicar aqui, que eu acho que estava no meu rosto na frente, mas o meu já está instalado, então por isso que
ele deixa só, por favor, fecha-se então. O meu já está instalado, mas sempre default, pode seguir o default dele, que como eu falei, default é a configuração padrão. Depois, quando você fizer o download, ele vai abrir nessa configuração aqui, tá? Provavelmente vai ter mais uma aba, mas é muito parecido com isso. E aqui, só fazer um tour rapidamente, aqui você tem a questão, as opções de você abrir projeto, salvar, duplicar Workspace, eu não
não vou entrar muito em detalhe nisso, tá?
Muito provavelmente você já deve conhecer o Vias Code, né?
Mas uma dica, dicas legais aí para você utilizar,
para que você possa extrair o melhor dessa ferramenta,
você vem aqui em Extensões,
e aí você pode clicar em Recommended,
Recomended, né? Recomendado.
E aí aqui você pode escolher, por exemplo,
relacionado à linguagem que você vai utilizar,
como Python, Node, JavaScript, TypeScript,
tem várias coisas aqui,
integração com GitHub, enfim,
aqui de Markdown, né, do MD,
e tem várias outras aqui que você pode...
Docker, que você pode dar depois uma fuçada
para ver qual delas...
E tudo isso aqui são extensões, né?
São como se fossem programinhas que você baixa
para muito da...
Ah, tem esse P-Service aqui, que interessante,
nem tinha visto.
mas você...
É, que você baixa para deixar,
às vezes é uma questão ali
de corretor automático, né?
Porque tem até coisas mais legais,
tipo, de colocar...
Legais no sentido de...
De hop, de zoeira,
de colocar ali um som
quando faz alguma coisa, enfim.
Você depois dá uma navegada aqui,
tem umas extensões bem interessantes.
Mas eu recomendo basicamente as...
Mais vi de produção, né?
Do caso, então, por exemplo,
o...
Para Python, para como eu já...
Javascript, como eu já citei.
Então, beleza, esse aqui é o VS Code.
E aí, para a gente trabalhar com VS Code,
você vai digitar o ctrl aspas dupla.
Ele abriu aqui no meu...
No meu projeto, tá?
Ele abriu, na verdade, na...
Na raiz aqui do meu usuário.
E você, na verdade,
você vai abrir o seu folder,
o que a gente já fez lá na aula passada, né?
Que a gente...
Nós clonamos o Starter Pack.
Aliás, nós baixamos o zip.
E ele está...
Esse aqui é o download.
Eu tinha criado ele dentro do...
Deixa eu ver...
Lembrei...
Projects.
Aqui.
Então, select folder.
E a gente começa a trabalhar com ele, tá?
Então, aqui, já acessamos o projeto.
E aí...
E aí, para você começar a trabalhar com o Cloud,
nós vamos, na verdade, primeiro,
baixar o WSL, tá?
Que é o mesmo comando que a gente utilizaria
para trabalhar com o...
Daria para usar o PowerShell,
que é o do Windows.
Mas o Cloud, ele foi feito para rodar
em terminal Linux, né?
Então, o mais indicado pela própria Anthropic
é você utilizar o WSL for Windows
e direto lá no Ubuntu,
no terminal Linux direto,
caso você tenha um computador Linux,
que usa o sistema operacional Linux.
Então, aqui, primeiramente,
nós vamos instalar o WSL.
Install.
O meu já está instalado, tá?
Então, não vou precisar...
Por isso que ele deu esse erro aqui.
Feita a instalação,
depois que você fizer a instalação,
você vai usar simplesmente o comando WSL.
Muito provavelmente, em algum momento,
durante a instalação,
ou nesse comando de ativação,
ele vai te dar...
Vai falar para você colocar uma senha
de administrador, né?
Do sudo,
para você conseguir executar comandos
como administrador.
Então, se ele pedir...
Se estiver vendo aí,
ele vai pedir para você criar uma senha.
Depois, você vai usar o comando.
Nós vamos atualizar o nosso sistema operacional,
porque é uma boa prática, tá?
Então, sempre vamos fazer isso.
E aqui, vamos usar o comando
sudo apt-update
2x comerciais
sudo apt-upgrade-y
aqui, eu vou colocar a minha senha.
E ele vai fazer...
Verificar as atualizações necessárias
e vai fazer as atualizações.
O meu já...
Minha máquina já estava atualizada, né?
Então, já não foi rápido.
Mas, provavelmente,
se eu for a primeira vez,
vai demorar um tempinho.
Não tem problema.
Depois disso, nós temos que instalar o npm,
só que o npm não dá para instalar ele diretamente.
Para isso, temos que instalar o node.
Então, você vai usar esse comando aqui
e enter.
E depois, esse comando aqui
que vai estar todos eles
aí para vocês no material.
Vamos verificar a versão da instalação.
Então, node
version
e depois npm
ver se está tudo certinho
version, tá?
Então, zero bala.
E agora, finalmente,
vamos usar o comando
npm
install
menos g
arroba
antropic
traço
ai
barra
cloud
cloud
code.
E beleza.
Adicionou dois pacotes aí.
Enfim, já estava instalado.
Barará.
Alguma atualização.
E para a gente saber
se está tudo certo,
cloud
dois traços
version.
Então, está aqui
nossa versão do Cláudio.
E para garantir
que, né,
caso você vá desenvolver projetos em Python,
você vai usar esse comando também
que é a instalação.
Deixa eu ver se eu certinho.
Tá.
A instalação do Python
e também para criar
a criação de ambientes virtuais
e o pip.
E aqui vamos ver as versões
Python 3
version
e
pip
3
pip é o instalador, tá?
Barra
version.
Beleza.
Tudo instalado
corretamente
com,
já com
o nosso
Cláudio rodando.
E agora,
para ativar o Cláudio,
nós vamos digitar
Cloud.
Como ele está perguntando
se pode confiar
nesse folder,
né,
nesse diretório.
E pronto.
O Cláudio já está ativo.
Obviamente,
na primeira vez
que você for usar,
ele vai pedir para você
conectar na conta
da Anthropic.
Então,
provavelmente,
ele vai gerar um link
para você fazer a autentificação.
Feito uma vez,
pronto.
Já vai conseguir utilizar
tranquilamente.
E aí,
você pode mandar um oi.
E o Cláudio,
ele vai responder.
Oi,
como pode ajudar.
Beleza?
E,
aproveitando
numa caja dada só,
nós vamos,
já instalamos o WSL,
né,
então,
vamos brincar um pouquinho
só para mostrar
bem por cima
sobre o WSL,
né,
então,
você vai digitar ali
WSL.
Então,
aqui,
para a gente acessar
o nosso projeto,
vamos utilizar o comando
cd
barra
ali,
mnt
barra c.
Estamos no arquivo c.
Se você,
aqui,
novamente,
vamos dizer cd,
o nome do projeto é
business dossier,
ls,
vemos aqui dois arquivos,
aparecem só dois,
porque o ls não mostra
arquivos ocultos,
para a gente ver os arquivos
ocultos,
ls menos,
outros,
menos a,
está aqui,
aparecem mais arquivos,
cd,
.cloud,
.cloud,
.cloud,
ls menos a,
novamente,
temos aqui o nosso projeto
também funcionando,
aqui,
vou dar um cd,
dois pontos para voltar,
e agora posso digitar cloud,
confiar,
e pronto,
esse é o famoso cloud CLI,
e você pode começar a pedir as coisas aqui
para ele também,
qual a diferença,
é que aqui você tem uma,
talvez,
ele foi feito para rodar isso aqui,
tá,
então,
esse é o caso principal,
mas,
muita gente acaba não gostando muito,
porque tem algumas dificuldades,
que você não tem editores de texto,
para,
no caso,
na verdade tem,
por exemplo,
se eu,
eu posso clicar aqui,
deixa eu sair desse,
do cloud,
do,
você clica,
ctrl c,
duas vezes para sair,
eu já estou aqui dentro,
só vou dar um clear para limpar o terminal,
e aqui,
eu vou,
digamos que eu queria editar o arquivo settings,
né,
então eu vou fazer aqui um cd.cloud,
ls está ali o arquivo,
e vou editar o arquivo,
se eu quiser só ver o conteúdo,
eu vou usar o comando catch,
settings.json,
aparece aqui o conteúdo do arquivo,
e,
se eu quiser editar ele,
eu vou agora usar o comando nano,
settings.json,
e agora eu posso editar esse arquivo,
e aqui,
por exemplo,
eu posso colocar,
aqui,
já vamos aproveitar para configurar,
o nosso,
ops,
aqui,
vou configurar,
escrever o comando,
para que a gente consiga criar,
super agentes,
times de agentes,
então,
cloud,
code,
esse,
na verdade,
deixa eu lembrar,
acho que é cloud code,
experimental,
é isso mesmo,
é isso mesmo,
então,
é cloud code,
sp,
experimental,
team,
ou é agents,
agents,
team,
acho que é isso,
dois pontos,
e aqui,
colocar um,
ele,
ativa,
tá,
essa configuração,
depois,
para você salvar,
você vai digitar,
control,
não me engano,
acho que é control x,
aí você vai dar,
apertar enter,
ou y,
y,
na verdade,
e depois,
control o,
ah não,
aí depois,
enter,
e vamos conferir,
se foi feita a edição,
vou digitar aqui,
cat,
settings.json,
vamos ver aqui,
se foi feita,
tá aqui,
cloud code,
experimental,
agents,
sim,
ao fazer isso,
nós,
nós,
a definimos,
né,
nós criamos,
a,
ativamos,
melhor dizendo,
a criação de super agentes,
de team agents,
né,
agentes que são criados ali,
de forma efêmera,
pelo próprio cloud,
e aí,
você fala,
Bruno,
mas pelo amor de Deus,
eu vou ter que usar esse negócio de comando aí,
não,
você não vai precisar não,
você pode utilizar,
só que na verdade,
você não vai conseguir fazer esse nível de edição,
que eu fiz aqui,
utilizando o cloud desktop,
mas você pode utilizar o VS Code,
fica muito mais simples,
você vai vir aqui,
no ponto cloud,
e vai,
aqui em settings,
e descer aqui,
beleza,
a edição que nós tínhamos feito,
e a gente pode editar diretamente por aqui também,
então,
por exemplo,
vou aproveitar que eu já estou aqui,
e vou,
aliás,
fora aqui de permissions,
eu vou colocar
uma nova,
abrir aqui,
uma nova chave,
model,
e vou escrever aqui,
e vou escrever aqui,
opus,
plan,
e a partir de agora,
vírgula,
né,
para coisar,
deixa eu só,
deixa eu ver se é,
ctrl shift,
ctrl shift F,
você aperta ctrl shift F,
ele dá uma organizada no seu código,
tá,
então,
ctrl S para salvar,
e isso vai fazer com que o sistema utilize o opus,
modelo mais inteligente,
para fazer o planejamento do nosso projeto,
enfim,
obviamente você vai ter que usar o comando barra pleno,
a gente vai ver depois,
mas,
e utilize o sonet,
que é um modelo inteligente,
porém um pouco mais leve,
mais barato,
para fazer de fato ali,
criar o código,
isso vai fazer com que você economize muitos tokens,
tá,
então,
isso é bem legal,
é uma configuração bem bacana,
então,
fizemos duas configurações aqui,
o cloud code experimental agents tem,
que faz com que o nosso sistema consiga criar agentes simultâneos,
tá,
sem a gente precisar de fato ali criar manualmente,
e executar e orquestrar,
então o cloud vai falar,
não,
faz isso,
você faz aquilo,
não sei o que,
e ele vai monitorar o resultado,
e aqui temos também a configuração,
que faz o cloud,
o sistema do cloud gastar menos,
que ele vai usar o opus para pensar,
e o sonet para executar,
e aí aqui de volta no nosso CLI,
se você aqui fizer o novo comando do catch settings,
o outro json,
você vai ver que a edição que nós fizemos aqui,
do model,
também já está feita,
tá,
então,
se a gente executar aqui,
se ele der dois pontos,
cloud,
ele,
aqui ele puxou o opus plan,
tá vendo,
o opus plan é o que eu falei,
que ele vai usar o comando,
ele vai utilizar o opus para conseguir raciocinar,
e para garantir,
que garantir não,
para isso funcionar de verdade,
porque se eu mandar uma mensagem aqui,
quem vai responder é o sonet,
tá,
então,
o sonet respondeu,
como é que eu sei que é o sonet?
se eu digitar aqui,
ctrl tab,
não aparece a opção de auto mode,
o auto mode é exclusivo do opus,
tá,
e se eu digitar aqui agora,
model,
enter,
aparece os modelos,
tá aqui,
o opus plan,
que a gente ativou,
e aqui eu posso trocar para o opus 4.7,
e agora se eu digitar shift tab,
aparece o auto mode,
tá,
o auto mode é exclusivo do opus,
que é aquilo que ele vai executar,
sem pedir permissão para a maior parte das coisas,
então,
tem essa desvantagem quando você utiliza o opus plan,
porque o sonet vai executar,
ele vai ficar pedindo permissão,
mas você economiza bastante,
se você ativar,
se você,
vamos trocar aqui novamente,
para o model,
e escolher aqui o opus plan,
que ele só aparece,
se você fizer aquela configuração lá,
tá,
então,
então,
ele já falou que ele vai usar o opus,
e se não o sonet,
então aqui,
para quando ele está utilizando,
talvez alguém possa ter perguntado,
pensar,
alguém possa pensar,
pô,
mas,
ao invés de ativar o opus plan,
eu não poderia simplesmente utilizar o sonet,
e só colocar aqui,
plan,
você poderia,
só que o,
isso vai fazer,
o plano vai ser criado pelo sonet,
né,
se eu digitar aqui,
barra,
modo novamente,
o sonet que vai criar o plano,
e aí você perde a capacidade do opus,
que é o mais inteligente,
então,
existe razão para isso,
e,
quando você executa,
então,
aquele comando lá,
primeiro que ele vai habilitar para você o opus plan,
e ele vai automaticamente,
fazer essa configuração,
essa troca,
para o sonet,
quando for executar,
então,
aqui,
vamos jogar para cá novamente,
mas,
aqui,
eu vou trocar,
model,
para opus plan,
yes,
swift,
e aqui com play mode,
beleza,
agora,
eu quero,
digamos que a gente vai ali,
executar,
sei lá,
eu quero que ele,
eu posso,
eu quero que ele use o máximo da capacidade dele,
posso utilizar a barra e forte,
e aí,
você consegue escolher aqui,
a nível de qual nível de inteligência,
você quer que ele use,
que é a mesma coisa,
que a gente viu lá,
no,
aqui nesse,
aqui nessa configuração do cloud desktop,
né,
só que aqui é mais legal,
vai,
é mais legal isso aqui,
e aí,
beleza,
digamos que você colocou o high,
se você quiser usar um atalho,
você pode simplesmente digitar aqui,
ultra think,
também trocou a cor,
isso já vai ativar automaticamente,
o máximo de raciocínio dele,
então,
tem essas brincadeirinhas que a gente pode fazer,
digamos que você está com um contexto gigantesco,
aliás,
eu vou deixar essa parte de comandos,
para a próxima aula,
porque ele vai ficar muito grande,
então,
mas,
você acha que,
você consegue fazer quase tudo em todos eles,
menos,
no cloud desktop,
você não consegue editar na unha,
igual a gente fez aqui,
e algumas configurações iniciais,
principalmente,
se você não adquiriu,
o,
aquele,
que eu criei,
o repositório lá,
com aquele atalho,
o bootstrap,
o cloud code bootstrap,
você,
talvez,
tenha que editar algumas coisas na unha,
para ficar mais poderoso,
a sua configuração,
mas,
é isso,
espero que tenham gostado dessa aula,
na próxima aula,
vamos falar sobre comandos,
do cloud,
aqui do cloud,
que a gente pode utilizar,
que,
faz a gente ganhar muito tempo,
de desenvolvimento,
e é muito importante,
para a gente conseguir ter resultados bons,
então,
é isso,
espero que tenham gostado,
fiquem com Deus,
e,
até a próxima aula.
