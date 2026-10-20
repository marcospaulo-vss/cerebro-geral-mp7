---
tipo: transcricao-aula
curso: Formação - Promova Web
especialista: Luiz Eduardo Oliveira Fonseca (Promovaweb)
modulo: "04. Automação WhatsApp"
submodulo: ""
tag: "#F384"
message_id: 386
tamanho_mb: 257.17
atualizado: 2026-10-19
---

# #F384 04. Visão Geral do Manager da Evolution API

- **Curso:** [[cursos/formacao-promova-web/CURSO|Formação - Promova Web (Luiz Eduardo Fonseca)]]
- **Módulo:** `04. Automação WhatsApp`
- **Tamanho do Arquivo Original:** `257.17 MB`
- **Cérebro de Referência:** [[cerebros_referencias/Luiz_Eduardo_Promovaweb/PERFIL_E_FRAMEWORKS|Dossiê Promovaweb]]
- **Voltar ao Índice:** [[cursos/formacao-promova-web/00_INDICE_FORMACAO_PROMOVA_WEB|Índice de Aulas]]

---

## ⏱️ Transcrição Detalhada com Carimbos de Tempo

[00:00 - 00:10] Pessoal, então aqui, assim que você configurar a sua Evolution, você vai cair aqui na tela de acesso do Manager, tá?
[00:11 - 00:15] A minha tela tá assim, pessoal, ela tá bem diferente da tela que você vai ver no seu aí.
[00:16 - 00:20] Eu vou até abrir pra vocês verem aqui como é que fica, que é o seguinte, ó.
[00:21 - 00:24] Aqui vocês vão ver dessa maneira.
[00:25 - 00:29] Pessoal, aqui na Evolution, quando você abrir, não é pra você assustar.
[00:29 - 00:33] Eu comentei com vocês, já que a Evolution não tem uma interface, ela não tem uma cara, né?
[00:34 - 00:38] Você pode até abrir o Manager, mas por padrão ela não tem cara, ela não tem interface nenhuma, tá?
[00:38 - 00:39] Então vocês vão ver isso daqui.
[00:40 - 00:42] E aqui, ó, tem uma informação importante, ó.
[00:42 - 00:44] Tem que começar a ler, pessoal, começar a observar.
[00:45 - 00:46] Status 200.
[00:46 - 00:49] Status 200 significa tudo ok.
[00:50 - 00:52] Bem-vindo à Evolution API, está funcionando.
[00:52 - 00:56] Então se você ver essa tela aqui, significa que ela tá funcionando, tá?
[00:56 - 00:58] Então não é pra vocês se assustarem.
[00:58 - 01:02] Aqui no meu Chrome, pessoal, eu uso um plugin e eu vou deixar na aula pra vocês o link dele,
[01:03 - 01:04] que é esse daqui, ó.
[01:04 - 01:05] JSON Viewer.
[01:05 - 01:06] Então ele fica mais bonitinho.
[01:07 - 01:14] Ele fica mais apresentável aqui, pra que vocês possam ver, né, os JSON, né?
[01:14 - 01:17] Como a gente mexe muito com código, mexe muito com API,
[01:17 - 01:21] e às vezes a gente acessa até pelo navegador mesmo, pra fazer algum tipo de debug.
[01:21 - 01:24] Então essa extensão que é legal, ela é gratuita, sem estar no seu Chrome aí.
[01:24 - 01:26] Ela só formata bonitinho pra você o JSON.
[01:27 - 01:30] E aqui, pessoal, vem o meu manager.
[01:30 - 01:34] Então eu vou clicar aqui, você vai abrir a tela de login do seu manager.
[01:34 - 01:38] Aqui na tela de login, pessoal, já tem algumas informações interessantes, ó.
[01:38 - 01:43] Vai aparecer o server URL, ou seja, eu estou nesse meu servidor aqui, ó.
[01:43 - 01:48] E aqui, ó, vocês vão colocar o seu token global.
[01:48 - 01:50] Pessoal, de novo, tá?
[01:51 - 01:53] Token global, a pessoa faz tudo.
[01:54 - 01:58] Ela paga, ela cria, ela modifica, ela envia mensagem,
[01:58 - 02:01] ela muda foto de perfil, ela muda o nome de perfil,
[02:01 - 02:02] ela faz tudo.
[02:03 - 02:06] Então, fica atento na hora de compartilhar isso aqui com o cliente,
[02:06 - 02:08] porque é complicado, tá, gente?
[02:08 - 02:11] Como diz o Sérgio do Foguete lá, é complicado, né?
[02:12 - 02:16] E aqui, pessoal, pra você poder acessar, você vai ter que colocar o seu token.
[02:17 - 02:19] E aqui vai uma dica legal pra vocês, pessoal.
[02:19 - 02:21] Usa um sistema pra gerenciar a senha.
[02:21 - 02:24] Aqui eu uso o meu 1Password, né?
[02:24 - 02:26] Vocês podem ter aí outros sistemas.
[02:27 - 02:29] Existe o Bitwarden, eu acho que é um open source.
[02:30 - 02:33] Tem LastPass, tem vários sistemas que vocês podem utilizar aí.
[02:33 - 02:37] Eu gosto muito do 1Password, porque eu assino um plano aqui
[02:37 - 02:39] que eu tenho infinitos dispositivos.
[02:39 - 02:42] Aqui em casa, pessoal, se eu for somar tudo,
[02:42 - 02:45] dá uns 10, 15 dispositivos que tem...
[02:45 - 02:48] Tranquilo aí, uns 15 dispositivos que tem acesso.
[02:48 - 02:50] Eu tenho uma meia dúzia de Android aqui que a gente usa, né?
[02:51 - 02:53] Que eu tenho só no Android, a minha esposa também tem um que é Android.
[02:54 - 02:57] A gente tem dois tablets em casa, tem a televisão.
[02:57 - 02:59] Tem mais outras coisas que a gente usa aqui também que é Android.
[03:00 - 03:01] No iPhone, ele roda no Mac, né?
[03:01 - 03:02] Nos Mac e nos Windows.
[03:03 - 03:06] Ele integra super bem no Mac, integra super bem no Windows.
[03:06 - 03:09] No iPhone, integra com o Face ID ali.
[03:09 - 03:12] Você só olha pra tela assim, ele já desbloqueia pra você.
[03:12 - 03:14] Então, eu acabo gostando porque ele é muito fácil, né?
[03:14 - 03:17] E como eu divido a minha senha aqui em casa com todos os aparelhos,
[03:18 - 03:21] eu pago uma conta só e uso todo mundo junto aqui, sabe?
[03:22 - 03:25] E de novo, pessoal, é uma maneira segura de você armazenar as suas senhas, né?
[03:25 - 03:27] Ele criptografa as senhas.
[03:28 - 03:29] E de novo, né, gente?
[03:30 - 03:33] Às vezes, você vai ser a última barreira de um cliente.
[03:33 - 03:36] Na PowerTik, pessoal, aconteceu inúmeras vezes, na Promoveb também,
[03:36 - 03:41] o pessoal esquece senha de Portainer, esquece senha, chave de integração, esquece token.
[03:42 - 03:42] Vai ali, armazena.
[03:43 - 03:44] Eu gravo tudo ali, pessoal.
[03:45 - 03:46] Literalmente tudo ali.
[03:46 - 03:49] Então, fica mais prático pra mim, eu acho que é mais seguro também.
[03:50 - 03:52] E eu uso aquela ideia de única fonte da verdade.
[03:52 - 03:55] Então, eu sei que a minha senha tá ali, eu sei que eu posso contar ali.
[03:56 - 03:58] E aonde eu for, as minhas senhas estão juntos, tá?
[03:58 - 04:00] Lembrando que existe uma autenticação pra acessar ele.
[04:01 - 04:03] No meu caso aqui, ó, eu estou num Mac normal,
[04:03 - 04:05] então eu tenho que pôr uma senha mestra.
[04:05 - 04:08] Essa senha mestra vai permitir que eu acesse minhas senhas.
[04:08 - 04:11] Já em dispositivo mais moderno, vamos supor, nos Macs, nos MacBooks mais modernos,
[04:11 - 04:12] eu tenho lá o Touch ID.
[04:12 - 04:14] Eu põe minha digital lá, ele já libera a minha senha.
[04:15 - 04:16] No iPhone, no Android.
[04:16 - 04:19] Com biometria, ele libera a sua senha também.
[04:19 - 04:21] Então, fica mais fácil, tá gente?
[04:21 - 04:21] Recomendo, tá?
[04:21 - 04:22] Você aí, ó.
[04:22 - 04:25] Recomendo que você faça isso pra não perder, tá?
[04:25 - 04:26] Não pode perder, pessoal.
[04:27 - 04:29] Em 2024, a gente não pode perder senha, tá?
[04:29 - 04:33] Aí eu vou vir aqui e eu vou colocar, então, o meu token global.
[04:34 - 04:36] E pode ver, pessoal, que assim que você entra,
[04:37 - 04:39] ele já vai listar pra você as instâncias.
[04:39 - 04:43] E aqui tem alguns pontos muito interessantes nessa interface aqui, ó.
[04:43 - 04:45] Que eu queria passar com vocês.
[04:45 - 04:46] O primeiro é aqui embaixo, ó.
[04:47 - 04:47] Versão.
[04:47 - 04:49] Eu estou na versão 2.1 da Evolution.
[04:50 - 04:53] Eu estou usando que é uma versão que, inclusive, é homologue da Evolution.
[04:54 - 04:55] Não é uma versão final ainda.
[04:56 - 04:57] Mas aqui eu consigo ver.
[04:57 - 05:00] E o meu manager agora anda junto com a API.
[05:00 - 05:02] Então, vai sair uma versão da Evolution
[05:02 - 05:05] e vai sair a versão do manager compatível com a Evolution.
[05:06 - 05:08] Então, eu fico um pouco mais seguro em relação a isso daqui.
[05:09 - 05:14] Então, aqui é legal que só você logar, você já sabe que versão que você está da API.
[05:14 - 05:16] E eu não preciso ficar me preocupando agora.
[05:16 - 05:18] Nossa, será que o meu manager é compatível com a API?
[05:18 - 05:20] Na versão 2 sempre vai ser.
[05:21 - 05:26] Na listagem de instância, como eu entro com a API global, né, gente?
[05:26 - 05:27] Tem um ponto legal aqui.
[05:28 - 05:32] Eu já consigo ver como é uma visão geral.
[05:33 - 05:36] Isso aqui, pessoal, é o tipo de tela que você vai abrir de manhã, de tarde e de noite.
[05:36 - 05:38] Você vai meio que ficar viciado em abrir isso daqui.
[05:39 - 05:41] Só para ver alguns pontos importantes.
[05:42 - 05:44] O primeiro, pessoal, gestão de perfil.
[05:45 - 05:48] Então, o seu cliente, ele é cliente, pessoal.
[05:48 - 05:50] Ele não tem que saber as coisas técnicas.
[05:51 - 05:53] Ele contratou você para que você faça isso por ele.
[05:54 - 05:55] Ele sabe do negócio dele.
[05:56 - 05:58] Quem sabe de WhatsApp é você.
[05:58 - 06:00] Então, aqui tem um primeiro item.
[06:00 - 06:03] A gente vai ter depois uma aula falando sobre...
[06:03 - 06:05] Também falando sobre isso.
[06:05 - 06:06] Que é a construção do perfil.
[06:07 - 06:08] Então, aqui, por exemplo, esse número aqui.
[06:08 - 06:09] Aqui, olha, é o número meu.
[06:09 - 06:11] Esse aqui é o número secundário meu.
[06:11 - 06:13] Não é o meu principal.
[06:14 - 06:16] O meu principal eu deixo para a família, para outras coisas.
[06:16 - 06:17] Esse aqui é o que eu uso.
[06:17 - 06:19] Estou usando mais para trabalho.
[06:19 - 06:20] Então, são dois Luiz, né?
[06:20 - 06:21] A fotinha é diferente.
[06:21 - 06:22] Tudo diferente.
[06:23 - 06:26] Mas aqui é legal que só eu bater no olho, só de...
[06:26 - 06:27] Sabe quando você olha?
[06:28 - 06:29] Eu já vejo.
[06:29 - 06:31] Perfil, pessoal, é o meu nome.
[06:31 - 06:34] Então, eu quero falar com o Luiz e a minha conta se chama Luiz.
[06:34 - 06:35] É a minha foto.
[06:35 - 06:37] Eu quero falar com a Promovweb.
[06:37 - 06:40] Então, o nome da conta é Promovweb e é o louco da Promovweb.
[06:41 - 06:42] Tudo bonitinho aqui, pessoal.
[06:43 - 06:43] Tá?
[06:43 - 06:46] Ah, Luiz, mas eu tenho três setores diferentes.
[06:46 - 06:51] Promovweb atendimento, Promovweb financeiro, Promovweb vendas.
[06:52 - 06:55] Em todo caso, a pessoa pesquisar Promovweb no WhatsApp, vai aparecer você, né?
[06:56 - 06:58] Ela vai olhar a foto, vai saber que é você.
[06:59 - 06:59] O mesmo aqui.
[06:59 - 07:02] Então, construção básica de perfil, né?
[07:02 - 07:03] Para poder usar aqui, né, pessoal?
[07:03 - 07:07] Batendo o olho, eu já consigo ver que está conectado.
[07:08 - 07:12] Então, o número já está funcionando, está operacional, operando na Evolution.
[07:13 - 07:14] E tem esse botão aqui, pessoal.
[07:14 - 07:16] Tem que ficar muito esperto com ele, tá?
[07:16 - 07:17] Apertou, apagou.
[07:18 - 07:19] Então, fica de olho.
[07:20 - 07:21] Eu não vou clicar aqui, tá, gente?
[07:21 - 07:26] Para que vocês não vejam os meus tokens, mas aqui é o token da instância.
[07:27 - 07:33] Então, com a chave global, eu entro na Evolution e eu consigo gerenciar tudo.
[07:33 - 07:38] E com esse cara aqui, eu consigo gerenciar só essa instância que se chama LuizOF.
[07:39 - 07:43] Esse token aqui, ele deixa eu gerenciar só a instância atendimento, tá?
[07:43 - 07:45] Então, fica mais prático.
[07:46 - 07:48] Então, super simples, super fácil.
[07:48 - 07:53] Esse Manager tem Dark Mode e eu, particularmente, não gosto de usar.
[07:54 - 07:56] Eu já prefiro usar as coisas no Dark Mode.
[07:56 - 08:01] Você aí que usa o Windows 11, por exemplo, já tem lá automático, né, o Dark Mode nele.
[08:01 - 08:05] Nos Macs também, desde muito tempo tem, né?
[08:05 - 08:06] Você usa aqui o modo System.
[08:07 - 08:10] Esse Mac aqui, eu já uso ele por padrão no modo Dark, para poder gravar as aulas.
[08:11 - 08:14] Porque eu sei que muitos de vocês estão assistindo esse vídeo aqui à noite, vão assistir em outro horário.
[08:15 - 08:18] Então, eu não quero ficar uma tela branca na cara de vocês, mas é costume.
[08:18 - 08:22] Cada um tem um costume legal que o Manager tem isso daí, tá?
[08:23 - 08:26] E também, pessoal, ele já tem agora a tradução para português.
[08:27 - 08:31] Então, mais um ponto importante para vocês aí, ó, de poder não só acessar.
[08:31 - 08:40] Eu gosto de usar inglês, mania minha, mas você pode vir aqui agora e utilizar o seu Manager em português, né?
[08:40 - 08:41] Ponto muito positivo.
[08:42 - 08:52] Acessibilidade fica mais fácil, até para um usuário mais leigo, até para o iniciante, até para quem está começando agora nesse universo aqui da Evolution, né?
[08:53 - 08:57] Pessoal, aqui pode ver que eu tenho os status da minha Evolution, né?
[08:58 - 09:02] Então, eu tenho o desconectado, eu posso listar somente quem está desconectado.
[09:03 - 09:14] Eu posso listar quem está conectando, ou seja, está no processo de conexão, já com o QR Code gerado, e quem está efetivamente conectado, tá?
[09:15 - 09:18] Então, legal que dá para filtrar aqui, né?
[09:18 - 09:22] Para vocês que vão gerenciar várias instâncias, eu sei que vocês vão fazer, por mais que eu fique falando para não fazer,
[09:22 - 09:28] Então, vocês vão fazer várias instâncias no mesmo sistema, de novo, né?
[09:28 - 09:34] É uma questão muito mais de negócio do que técnica, fica mais fácil para você poder encontrar aqui as suas instâncias, né?
[09:34 - 09:35] Então, ponto muito positivo.
[09:36 - 09:41] Por aqui, pessoal, vocês vão vir aqui, ó, e vão poder criar instâncias.
[09:41 - 09:45] Deixa eu botar aqui ele para o escuro, para ficar mais fácil para a gente, né?
[09:46 - 09:49] Então, por aqui, pessoal, eu vou poder criar uma instância.
[09:50 - 09:52] Vocês vão vir aqui nesse botão, nova instância.
[09:54 - 09:55] E vai ter que dar um nome para ela.
[09:55 - 10:00] E olha, pessoal, como é que é legal aqui, ó, como é que ficou super, super, super fácil de fazer isso daqui.
[10:01 - 10:02] Então, eu vou chamar isso aqui de aula.
[10:03 - 10:09] Eu gosto, pessoal, de dar nomes minúsculos, sem espaço, sem acento para minhas instâncias.
[10:10 - 10:13] O nome da instância, eu vou usar também na URL.
[10:14 - 10:18] Então, vamos usar nomes compatíveis com a web, com URLs, tá?
[10:18 - 10:23] Então, tira o acento promocão, em vez de ser promoção, tá?
[10:23 - 10:24] Fica mais fácil para vocês.
[10:25 - 10:35] Pessoal, canal, você vai criar essa instância usando o Bales, usando o Cloud, e esse Bales é um recurso novo, né?
[10:35 - 10:40] Hoje à noite a gente vai conversar um pouco mais sobre isso daqui, até para trazer para vocês na aula, né?
[10:40 - 10:42] Mas o Bales ou o Evolution é quase a mesma coisa, tá, gente?
[10:42 - 10:44] Vamos conversar assim, tá?
[10:44 - 10:45] O Bales ou o Evolution.
[10:46 - 10:51] Então, aqui eu estou usando canais não oficiais, e aqui eu vou usar um canal oficial.
[10:51 - 10:54] Nesse canal oficial, o que ele pede para mim?
[10:54 - 10:57] O número e o Business ID, tá?
[10:57 - 10:58] E o meu token aqui, ó.
[10:58 - 11:06] Então, é a maneira que vocês têm de passar essas informações aqui lá para a Evolution, tá?
[11:06 - 11:08] Então, eu vou criar aqui um Bales, tá?
[11:08 - 11:12] Então, o nome da minha instância é aula, usando o canal Bales.
[11:13 - 11:15] E aqui, pessoal, eu vou ter o meu token.
[11:15 - 11:16] Eu vou clicar aqui em Salvar.
[11:17 - 11:23] Ele vai criar para mim essa instância, e essa instância, ela vem automaticamente desconectada.
[11:24 - 11:29] Então, eu tenho uma instância conectada, outra conectada, e essa daqui desconectada.
[11:30 - 11:32] Para poder até filtrar por aqui pelo painel, ó.
[11:32 - 11:36] Fica muito mais prático para vocês poderem ver isso daqui.
[11:36 - 11:39] Então, super simples, super fácil de fazer.
[11:40 - 11:42] Luiz, eu quero conectar.
[11:43 - 11:48] Para poder entrar numa instância, pessoal, vocês vão clicar nessa engrenagenzinha aqui, ó.
[11:48 - 11:54] Com o tempo, quem sabe, não existe uma melhoria da interface aqui e a gente possa entrar por um botão também.
[11:55 - 11:56] Mas é um pouco escondidinho, né?
[11:56 - 11:57] Tem gente que acha que é só um ícone.
[11:58 - 11:59] Mas não, isso aqui é um botão, ó.
[11:59 - 12:02] Então, eu vou clicar nesse aula, eu vou clicar nele.
[12:02 - 12:08] Agora eu entrei na minha instância, para poder efetivamente gerenciar essa instância aqui.
[12:09 - 12:10] Então, eu estou como global.
[12:11 - 12:14] Entrei como global e agora eu entrei numa instância.
[12:14 - 12:21] Tudo que eu fizer nessa tela aqui, pessoal, tem a ver única e exclusivamente com essa instância aqui, tá?
[12:21 - 12:23] E que fique bem claro para vocês.
[12:23 - 12:26] Não é difícil de entender, mas tem que ficar atento aí.
[12:26 - 12:29] Então, pode ver, pessoal, que eu estou desconectado.
[12:30 - 12:30] Né?
[12:31 - 12:32] Estou desconectado.
[12:32 - 12:38] Eu prefiro, pessoal, e a minha principal dica para vocês é assim.
[12:39 - 12:48] Crie a instância, faça as configurações que você tem que fazer na sua instância e depois você vai se conectar ao número aqui.
[12:48 - 12:50] Então, eu criei, que é a minha instância aula.
[12:51 - 12:58] E eu tenho aqui, pessoal, que definir alguns padrões antes de eu vir aqui e gerar um QR Code para poder me conectar nesse número.
[12:58 - 13:03] Então, por exemplo, eu vou navegar aqui nesse menu lateral em configurações.
[13:05 - 13:05] Cadê aqui?
[13:06 - 13:06] Opa.
[13:08 - 13:09] Comportamento.
[13:10 - 13:10] Mudou aqui, né?
[13:11 - 13:12] É que tem que ir em português.
[13:12 - 13:13] Deixa eu pôr em inglês mesmo.
[13:13 - 13:14] Ah, vai em português mesmo.
[13:15 - 13:16] Acostumado a usar ele em inglês, né?
[13:17 - 13:20] Mas assim, pessoal, então eu vou ter aqui, configurações, comportamento.
[13:21 - 13:26] Isso daqui são configurações gerais dessa instância aqui.
[13:26 - 13:30] Então, por exemplo, a Evolution tem uma opção de rejeitar chamadas.
[13:31 - 13:36] Então, se alguém me ligar, eu vou falar aqui, eu não quero receber ligações nesse número.
[13:36 - 13:40] Quando eu clicar para habilitar aqui, eu posso pôr uma mensagem padrão.
[13:40 - 13:45] Então, assim que chegar uma ligação para mim, ele já corta, já desliga e envia essa mensagem.
[13:45 - 13:47] Por favor, envia uma mensagem.
[13:48 - 13:50] Esse número não aceita ligações.
[13:51 - 13:55] Então, você pode vir aqui e colocar uma mensagem e desabilitar esse recurso.
[13:55 - 13:56] Fica a seu critério, né?
[13:56 - 14:00] De acordo com as regras de negócio da empresa aí, pode ser que seja importante.
[14:01 - 14:02] Pessoal, ignorar grupos.
[14:02 - 14:03] Isso aqui é importante.
[14:04 - 14:05] Seguinte.
[14:06 - 14:09] Luiz, eu vou ter aqui, eu estou no grupo do Clouderer, pessoal.
[14:09 - 14:11] Da automática do Clouderer.
[14:11 - 14:16] O Clouderer tem uns 100 grupos no WhatsApp e ali eu gira em torno, em cada um desses 100 grupos.
[14:16 - 14:18] Vai, vamos chutar abaixo.
[14:18 - 14:20] 500 mensagens por dia em cada um.
[14:21 - 14:23] Então, é um número considerável.
[14:23 - 14:26] Eu estou presente em 10 grupos.
[14:27 - 14:28] Facilmente, o meu WhatsApp...
[14:28 - 14:30] Vou olhar agora aqui para vocês verem.
[14:31 - 14:37] Eu estou com, nesse momento, 803 mensagens.
[14:37 - 14:38] Não lida, eu li mensagem.
[14:38 - 14:41] Eu zerei meu WhatsApp tem duas ou três horas atrás.
[14:41 - 14:46] Então, é um volume muito grande de mensagem que ficaria circulando pela minha Evolution.
[14:46 - 14:53] Então, se você vai montar um número para fazer automação, para falar com o cliente, seria ideal você ignorar grupo.
[14:54 - 14:57] Então, eu não estou ouvindo nada de nenhum grupo.
[14:58 - 15:04] Se alguém mandar uma mensagem para mim, de grupo, eu não vou receber no meu chat útil, eu não vou receber em lugar nenhum.
[15:05 - 15:07] Luiz, mas a minha ideia é gerenciar grupo.
[15:08 - 15:10] Então, você vem aqui e desabilita isso aqui, tá gente?
[15:10 - 15:14] Você não vai ignorar o grupo se o seu objetivo é gerenciar grupos, tá?
[15:15 - 15:20] Pessoal, esse sempre online aqui, também vai muito de cada um, né?
[15:21 - 15:23] Eu não gosto do sempre online.
[15:24 - 15:27] Porque dá uma ideia, realmente, que você está 24 horas ali.
[15:27 - 15:28] Tem negócio, tem que ser assim.
[15:28 - 15:32] Um suporte, por exemplo, você vai colocar um bot de A para atender.
[15:32 - 15:34] Esse é legal ser 24 horas.
[15:35 - 15:40] Mas se é um número de atendimento, se é um número de suporte que não é com bot,
[15:40 - 15:45] é um financeiro que tem horário para poder começar e parar,
[15:46 - 15:50] o online dá uma impressão que você está ali, mas você não quer responder.
[15:51 - 15:54] Então, é uma questão também para você poder optar se vai habilitar ou não, tá?
[15:55 - 15:59] Aqui, assim que receber a mensagem, já marcar como lida.
[15:59 - 16:00] Isso aqui é pior ainda, né?
[16:00 - 16:02] Aí a pessoa vai falar, pô, você não respondeu.
[16:03 - 16:04] Não, não li, é que a minha Evolution lê.
[16:05 - 16:06] Né, esse dia estava habilitado.
[16:06 - 16:07] Isso daqui deu a maior confusão para mim, isso daqui.
[16:09 - 16:10] Organizar o histórico completo.
[16:11 - 16:16] Também vai lá nas configurações da Evolution, na aula de setup.
[16:16 - 16:21] Vocês viram a variável de ambiente lá, que você pode configurar um chat root, por exemplo.
[16:21 - 16:25] Ele vai listar tudo e vai salvar todas as mensagens no banco ali, tá?
[16:25 - 16:28] E depois, inclusive, você pode importar isso aí no chat root.
[16:29 - 16:30] Arriscado.
[16:30 - 16:35] Não sei, não sei, mas vai de você acompanhar isso daqui, tá, gente?
[16:36 - 16:43] Então, eu faria essas configurações aqui antes de fazer a conexão com o QR Code, tá?
[16:43 - 16:47] Você, você é claro que vai optar por isso, tá?
[16:47 - 16:52] De fazer isso daqui, mas é um ponto importante para você pensar, tá, gente?
[16:52 - 16:57] Antes de começar mesmo ali no WhatsApp, eu já vou definir aqui qual que é o comportamento.
[16:57 - 16:59] Eu já vou marcar que eu quero rejeitar a grupo.
[16:59 - 17:00] Luiz, eu posso fazer isso depois?
[17:01 - 17:01] Pode.
[17:02 - 17:06] Mas é importante, pessoal, e nesse mercado, principalmente, que é um mercado muito rígido,
[17:06 - 17:12] que você comece a seguir rotinas e, principalmente, buscar sempre boas práticas.
[17:13 - 17:17] Então, ao longo do tempo, pessoal, eu acho que, assim, você precisa das mensagens sincronizadas.
[17:18 - 17:23] Então, você tem que primeiro marcar que você quer a mensagem para, quando conectar, ele escanear.
[17:24 - 17:26] Ele salvar as mensagens no banco.
[17:26 - 17:29] Então, eu acho que seria legal que você já pensasse nisso.
[17:30 - 17:34] Luiz, eu já vou definir padrões antes de, efetivamente, fazer a conexão, tá?
[17:36 - 17:39] Outro ponto importante, pessoal, aqui, é o webhook, tá?
[17:39 - 17:41] Então, por quê?
[17:41 - 17:46] Porque tem alguns webhooks aqui, seja através do webhook mesmo ou através do habit.
[17:47 - 17:50] Vocês vão ter o mesmo evento, só muda para onde vai.
[17:51 - 17:55] É importante aqui, pessoal, que você defina também antes de fazer a conexão.
[17:56 - 18:00] De novo, você pode fazer depois dessa configuração.
[18:00 - 18:02] Mas eu acho legal fazer antes, tá?
[18:02 - 18:06] Então, você pode vir aqui, ó, no caso do webhook, definir a URL,
[18:06 - 18:11] marcar se está ativo ou inativo e escolher quais são os eventos que você quer receber.
[18:11 - 18:14] O mesmo aqui vale para o habit, tá?
[18:15 - 18:17] Então, fica a seu critério.
[18:17 - 18:21] Então, configurações de comportamento, o webhook e habit,
[18:21 - 18:26] eu acho que é interessante de você vir aqui e fazer todo esse gerenciamento antes.
[18:27 - 18:29] Luiz, beleza, você criou lá o aula.
[18:30 - 18:32] Beleza, mas não quero mais.
[18:32 - 18:34] Quero apagar essa conexão aí.
[18:35 - 18:35] Ótimo, pessoal.
[18:36 - 18:38] Você pode vir aqui, ó, e apertar o excluir.
[18:38 - 18:39] Ele dá uma confirmação.
[18:39 - 18:41] Antes não tinha confirmação, tá?
[18:41 - 18:43] Você está excluindo a instância aula.
[18:44 - 18:50] Tem certeza que desde continuar, aí você vai efetivamente apagar essa instância daqui, tá?
[18:51 - 18:54] É importante entender, pessoal, que além desse apagar,
[18:54 - 18:56] vou pegar aqui o exemplo desse meu Luiz OF aqui, ó,
[18:56 - 18:58] você pode simplesmente desconectar.
[18:59 - 19:05] Então, ou você apaga a instância, ou você desconecta uma instância, tá?
[19:05 - 19:07] Você é livre para fazer os dois.
[19:08 - 19:12] O legal de você só desconectar é que o cliente não vai conectar de novo.
[19:12 - 19:16] Então, é meio que você, ah, eu tenho meu plano aqui, ó, o cara não me pagou.
[19:17 - 19:19] Então, eu vou vir aqui, eu vou travar ele.
[19:20 - 19:22] Não precisa apagar, você só vai e desconecta, tá?
[19:23 - 19:24] Agora, o apagar não.
[19:24 - 19:27] Você vai apagar tudo, as mensagens que são salvas no banco,
[19:27 - 19:29] as configurações, a integração que você fez,
[19:29 - 19:31] tudo isso vai para o lixo, tá?
[19:31 - 19:32] Aqui não tem uma lixeira.
[19:33 - 19:34] Apagou, apagou mesmo, tá?
[19:34 - 19:36] Então, só fique esperto com isso.
[19:36 - 19:39] Geralmente, você primeiro desconecta, depois você apaga, tá?
[19:40 - 19:43] E também, pessoal, para instâncias que já estão conectadas,
[19:43 - 19:45] como é esse meu exemplo aqui, né?
[19:45 - 19:47] Eu posso reiniciar uma instância.
[19:48 - 19:51] Por um bom tempo, pessoal, no início da Evolution,
[19:51 - 19:53] a gente tinha até o hábito de ficar reiniciando ela.
[19:55 - 19:56] Vamos colocar aí para o final do ano passado,
[19:57 - 20:01] tinha até um hábito, a galera tinha até workflows, tinha Chrome.
[20:01 - 20:03] Então, eu cheguei a fazer vídeo sobre isso,
[20:03 - 20:05] você criar lá um Chrome, né?
[20:05 - 20:08] A gente tinha que cada seis horas reiniciava a evolução.
[20:08 - 20:09] Hoje não precisa mais disso.
[20:09 - 20:11] Hoje ela está muito estável, tá, gente?
[20:11 - 20:13] Então, a gente não precisa ficar reiniciando à toa.
[20:14 - 20:16] Mas, de novo, você pode ter a sua rotina de manutenção
[20:16 - 20:18] e pode informar a Luiz.
[20:18 - 20:20] Uma vez por mês eu vou vir aqui e eu vou reiniciar.
[20:22 - 20:24] Reiniciar, pessoal, não desconecta.
[20:24 - 20:27] Ela só recarrega as configurações dos serviços ali, tá?
[20:27 - 20:31] Então, pode ser um critério seu aí que eu acho válido, tá?
[20:32 - 20:33] E legal, pessoal, quando você navega aqui,
[20:34 - 20:37] como eu estou desconectado, aqui em cima ele mostra desconectado.
[20:37 - 20:38] Para mim, né?
[20:39 - 20:40] Aqui, ó, aqui em cima.
[20:40 - 20:43] Então, fica visualmente mais fácil de entender
[20:43 - 20:45] como é que está funcionando aqui.
[20:46 - 20:47] Pode ver que como eu já estou conectado,
[20:47 - 20:49] eu não tenho mais botão para gerar QR Code,
[20:49 - 20:51] eu não tenho mais botão para fazer nada disso.
[20:52 - 20:55] nas instâncias desconectadas, eu tenho, tá?
[20:55 - 20:56] Então, já aconteceu.
[20:56 - 20:59] Luiz, não aparece o QR Code porque está conectado.
[20:59 - 21:00] Se está conectado, não aparece o QR Code.
[21:01 - 21:04] Para aparecer o QR Code, você tem que desconectar e solicitar a conexão.
[21:05 - 21:08] E pode ver aqui, pessoal, eu estou desconectado.
[21:08 - 21:08] Significa o quê?
[21:08 - 21:11] Eu não estou nem a ponto de ler um QR Code.
[21:12 - 21:15] Se eu venho aqui e peço para ele gerar QR Code para mim,
[21:15 - 21:20] agora sim, eu estou pronto para poder fazer uma conexão com o WhatsApp, tá?
[21:20 - 21:22] Lembrando sempre, pessoal, que esse QR Code,
[21:22 - 21:24] lá nas configurações da Evolution,
[21:25 - 21:27] você pode configurar ele, um tempo de vida para ele.
[21:28 - 21:32] Ou você pode configurar quantas vezes você quer atualizar o seu QR Code.
[21:33 - 21:36] Então, é importante, pessoal, que vocês observem isso, né?
[21:36 - 21:37] Esse QR Code aqui não é fixo.
[21:38 - 21:41] Não tem como você tirar a foto dele e encaminhar para o cliente, tá?
[21:41 - 21:43] Esse QR Code aqui, depois de um tempo, ele vai expirar.
[21:44 - 21:48] E você tem que ficar muito, muito, muito, muito atento a esses detalhes aí.
[21:48 - 21:52] E assim que ele expirar, ele vai criar um outro para você aqui, tá?
[21:52 - 21:55] Então, ele não é um negócio fixo, tá, gente?
[21:55 - 21:58] Ele não é fixo, ele vai ficar aqui, ele vai ter uma vida útil.
[21:59 - 22:01] Esse é o seu QR Code aqui e você vai ter que ficar atento
[22:01 - 22:03] nesses pequenos detalhes aí, tá?
[22:04 - 22:08] E pode ver, pessoal, como eu apertei agora a opção gerar QR Code,
[22:08 - 22:11] o status da minha instância mudou.
[22:11 - 22:15] Eu não estou mais desconectado, eu estou conectando.
[22:15 - 22:16] Significa o quê?
[22:16 - 22:23] Que o meu, essa minha instância, ela está gerando e aguardando uma conexão.
[22:24 - 22:27] Então, desconectado, eu não estou gerando QR Code.
[22:27 - 22:30] Conectando, eu estou gerando QR Code, tá?
[22:30 - 22:34] E o conectado significa que eu já escaneei o meu QR Code aqui, tá?
[22:34 - 22:41] Então, ah, Luiz, o cliente desistiu aqui, eu marquei com ele de conectar e ele não conseguiu.
[22:41 - 22:47] Então, você pode vir aqui nessa instância, apertar o desconectar para ela, ele volta a ser desconectado.
[22:47 - 22:49] Olha lá, então ele não vai ficar mais gerando QR Code.
[22:50 - 22:52] Lembrando, pessoal, que caso você configure, né?
[22:52 - 22:56] Mais para frente a gente vai ter uma aula sobre isso, sobre os eventos aqui de Webhook.
[22:57 - 23:06] Se você marcou aqui para o seu Webhook, enviar o Webhook de QR Code, de Connecting Update, de QR Code aqui, ele vai ficar enviando esses Webhooks para você, tá?
[23:06 - 23:10] Então, com o Manager ficou muito mais fácil.
[23:10 - 23:17] Então, muitas coisas que a gente fazia na versão 1, a gente deixou de fazer em prova aqui desse painel que é da versão 2.
[23:18 - 23:22] Então, esse painel aqui vai ser um parceirão seu do dia a dia aí, tá?
[23:22 - 23:24] É importante, pessoal, ficar atento a isso, tá?
[23:25 - 23:33] Se está desconectado, você vem aqui, aperta gerar QR Code, compartilha a tela para o cliente aí no Zoom, no Meet, tá?
[23:33 - 23:36] Faz uma calca com ele, pede para alguém da equipe fazer uma calca com ele.
[23:36 - 23:39] O cliente, ó, compartilhei a tela com você aqui, ó, só você escanear esse QR Code aí.
[23:40 - 23:44] Ele demorou muito, vem aqui e gera de novo, para poder escanear o QR Code.
[23:45 - 23:49] Se não deu, você já vem aqui, já desconecta, não tem mais que ir lá no Postman, fazer pelo Postman.
[23:50 - 23:52] Não que seja ruim, mas lá é menos prático, né?
[23:52 - 23:55] Aqui é muito mais prático para você poder fazer isso daí.
[23:55 - 24:01] Então, eu acho que é um grande ganho que você vai ter aí ao gerenciar a sua Evolution, né?
[24:01 - 24:08] Então, pegando, por exemplo, esse meu número aqui, ó, ele já mostra até quantos contatos que eu tenho nesse meu número.
[24:08 - 24:17] Então, esse número meu aqui é um número novo, eu devo ter uns dois meses, mas olha a quantidade de pessoas que me mandam mensagem aqui, por causa dos grupos, né?
[24:17 - 24:22] Então, em dois meses, isso aqui, ó, sem eu fazer nada, sem eu pedir nada.
[24:22 - 24:24] Simplesmente as pessoas mandam mensagem.
[24:24 - 24:28] Os chat que estão ali, né, que eu vou apagando as conversas conforme vai dando o tempo.
[24:29 - 24:33] E o número de mensagem, pessoal, ó, eu tenho um grupo só nesse número aqui, só um grupo.
[24:33 - 24:34] Olha o número de mensagem que tem nele.
[24:35 - 24:38] Então, é legal que por aqui eu consigo ter uma visão meio que geral, né?
[24:38 - 24:41] Olha lá, quantos contatos que eu tenho, quantas conversas, né?
[24:41 - 24:45] Esse número aqui, ó, quantos contatos que eu tenho, quantas conversas que eu vou ter aqui também.
[24:46 - 24:49] Esse daqui a gente faz uma limpeza também das conversas dele com o tempo,
[24:49 - 24:50] para não ficar ali, né?
[24:50 - 24:54] Para não ocupar espaço e para melhorar também aqui o desempenho, acredito eu, né?
[24:54 - 24:55] Das ferramentas.
[24:56 - 24:59] Mas ficou muito mais fácil, pessoal, para vocês poderem gerenciar isso daí.
[25:00 - 25:04] Ao longo do curso, a gente vai configurando, né, a Evolution.
[25:04 - 25:07] Então, a gente vai entrar, por exemplo, aqui, ó, nesse menu de integrações,
[25:08 - 25:10] aonde a gente vai poder configurar todas as integrações da Evolution.
[25:10 - 25:15] Então, ficou muito mais fácil você poder vir aqui, por exemplo, conectar um Typebot nele,
[25:15 - 25:18] conectar um DeFi, conectar o Flowize, um bot genérico.
[25:18 - 25:21] Tudo isso ficou muito mais fácil para você poder fazer.
[25:22 - 25:25] Essa gestão de webhooks, né, de eventos aqui dos webhooks.
[25:25 - 25:29] e as configurações gerais, né, tanto de comportamento quanto de proxy.
[25:30 - 25:34] A gente vai ver também como é que vocês vão configurar aqui o proxy na Evolution.
[25:34 - 25:36] Então, tudo será feito pelo painel.
[25:36 - 25:37] E aí, pessoal, de novo, tá?
[25:38 - 25:42] Eu falo para vocês assim, ó, Luiz, pelo painel, que vocês viram que é super simples,
[25:42 - 25:49] criar uma conexão, pegar o token, gerar o QR Code, apagar, desconectar, reiniciar
[25:49 - 25:55] e definir o padrão aqui de conexão da Evolution com o seu aparelho.
[25:56 - 25:59] Sempre conversando com o cliente o que ele quer para aquele cenário ali, né?
[26:00 - 26:01] Então, ficou muito mais fácil.
[26:01 - 26:03] Mas, de novo, pessoal, isso daqui é só casquinha do ovo.
[26:04 - 26:08] Lá no Postman ou diretamente pela API, você consegue muito mais opções,
[26:08 - 26:12] muito mais configurações, muito mais liberdade de poder liberar isso aqui,
[26:12 - 26:17] de gerenciar isso daqui, até mesmo fazer algum tipo de automação em cima disso daqui, né?
[26:17 - 26:23] Para quem for criar um SaaS, quem for trabalhar com a Evolution de uma maneira mais automatizada, né?
[26:23 - 26:28] Foge um pouco do escopo do nosso curso, mas exige essa possibilidade de trabalhar assim.
[26:28 - 26:32] Então, pessoal, super simples, super fácil fazer aqui, ó.
[26:32 - 26:34] Criei uma instância com vocês, vocês viram as opções que tem ali,
[26:35 - 26:38] onde vocês vão definir o token da sua instância, tudo certinho.
[26:38 - 26:42] Depois que criou a instância, ó, você pode vir na instância e ver o seu token.
[26:42 - 26:43] Então, pegar o aula aqui, por exemplo, ó.
[26:43 - 26:48] Eu posso copiar esse token para colar ele no NATN, por exemplo,
[26:48 - 26:50] para começar a enviar mensagens em massa, né?
[26:51 - 26:54] Eu posso ver o token aqui, eu posso só copiar o código dele.
[26:54 - 26:59] Então, ficou muito mais simples, muito mais prático escanear o QR Code.
[26:59 - 27:02] Esse manager, pessoal, vocês vão ter que se acostumar com ele,
[27:02 - 27:03] porque ao longo do curso a gente vai usar ele.
[27:04 - 27:07] E como ele é o manager oficial, então, vai fazer parte,
[27:07 - 27:10] vai ser papel fundamental aí na gestão da Evolution.
[27:11 - 27:14] Qualquer dúvida, pessoal, é só deixar o comentário aqui na aula.
[27:14 - 27:16] Um abraço e até a próxima aula.

---

## 📄 Transcrição Integral Contínua

Pessoal, então aqui, assim que você configurar a sua Evolution, você vai cair aqui na tela de acesso do Manager, tá?
A minha tela tá assim, pessoal, ela tá bem diferente da tela que você vai ver no seu aí.
Eu vou até abrir pra vocês verem aqui como é que fica, que é o seguinte, ó.
Aqui vocês vão ver dessa maneira.
Pessoal, aqui na Evolution, quando você abrir, não é pra você assustar.
Eu comentei com vocês, já que a Evolution não tem uma interface, ela não tem uma cara, né?
Você pode até abrir o Manager, mas por padrão ela não tem cara, ela não tem interface nenhuma, tá?
Então vocês vão ver isso daqui.
E aqui, ó, tem uma informação importante, ó.
Tem que começar a ler, pessoal, começar a observar.
Status 200.
Status 200 significa tudo ok.
Bem-vindo à Evolution API, está funcionando.
Então se você ver essa tela aqui, significa que ela tá funcionando, tá?
Então não é pra vocês se assustarem.
Aqui no meu Chrome, pessoal, eu uso um plugin e eu vou deixar na aula pra vocês o link dele,
que é esse daqui, ó.
JSON Viewer.
Então ele fica mais bonitinho.
Ele fica mais apresentável aqui, pra que vocês possam ver, né, os JSON, né?
Como a gente mexe muito com código, mexe muito com API,
e às vezes a gente acessa até pelo navegador mesmo, pra fazer algum tipo de debug.
Então essa extensão que é legal, ela é gratuita, sem estar no seu Chrome aí.
Ela só formata bonitinho pra você o JSON.
E aqui, pessoal, vem o meu manager.
Então eu vou clicar aqui, você vai abrir a tela de login do seu manager.
Aqui na tela de login, pessoal, já tem algumas informações interessantes, ó.
Vai aparecer o server URL, ou seja, eu estou nesse meu servidor aqui, ó.
E aqui, ó, vocês vão colocar o seu token global.
Pessoal, de novo, tá?
Token global, a pessoa faz tudo.
Ela paga, ela cria, ela modifica, ela envia mensagem,
ela muda foto de perfil, ela muda o nome de perfil,
ela faz tudo.
Então, fica atento na hora de compartilhar isso aqui com o cliente,
porque é complicado, tá, gente?
Como diz o Sérgio do Foguete lá, é complicado, né?
E aqui, pessoal, pra você poder acessar, você vai ter que colocar o seu token.
E aqui vai uma dica legal pra vocês, pessoal.
Usa um sistema pra gerenciar a senha.
Aqui eu uso o meu 1Password, né?
Vocês podem ter aí outros sistemas.
Existe o Bitwarden, eu acho que é um open source.
Tem LastPass, tem vários sistemas que vocês podem utilizar aí.
Eu gosto muito do 1Password, porque eu assino um plano aqui
que eu tenho infinitos dispositivos.
Aqui em casa, pessoal, se eu for somar tudo,
dá uns 10, 15 dispositivos que tem...
Tranquilo aí, uns 15 dispositivos que tem acesso.
Eu tenho uma meia dúzia de Android aqui que a gente usa, né?
Que eu tenho só no Android, a minha esposa também tem um que é Android.
A gente tem dois tablets em casa, tem a televisão.
Tem mais outras coisas que a gente usa aqui também que é Android.
No iPhone, ele roda no Mac, né?
Nos Mac e nos Windows.
Ele integra super bem no Mac, integra super bem no Windows.
No iPhone, integra com o Face ID ali.
Você só olha pra tela assim, ele já desbloqueia pra você.
Então, eu acabo gostando porque ele é muito fácil, né?
E como eu divido a minha senha aqui em casa com todos os aparelhos,
eu pago uma conta só e uso todo mundo junto aqui, sabe?
E de novo, pessoal, é uma maneira segura de você armazenar as suas senhas, né?
Ele criptografa as senhas.
E de novo, né, gente?
Às vezes, você vai ser a última barreira de um cliente.
Na PowerTik, pessoal, aconteceu inúmeras vezes, na Promoveb também,
o pessoal esquece senha de Portainer, esquece senha, chave de integração, esquece token.
Vai ali, armazena.
Eu gravo tudo ali, pessoal.
Literalmente tudo ali.
Então, fica mais prático pra mim, eu acho que é mais seguro também.
E eu uso aquela ideia de única fonte da verdade.
Então, eu sei que a minha senha tá ali, eu sei que eu posso contar ali.
E aonde eu for, as minhas senhas estão juntos, tá?
Lembrando que existe uma autenticação pra acessar ele.
No meu caso aqui, ó, eu estou num Mac normal,
então eu tenho que pôr uma senha mestra.
Essa senha mestra vai permitir que eu acesse minhas senhas.
Já em dispositivo mais moderno, vamos supor, nos Macs, nos MacBooks mais modernos,
eu tenho lá o Touch ID.
Eu põe minha digital lá, ele já libera a minha senha.
No iPhone, no Android.
Com biometria, ele libera a sua senha também.
Então, fica mais fácil, tá gente?
Recomendo, tá?
Você aí, ó.
Recomendo que você faça isso pra não perder, tá?
Não pode perder, pessoal.
Em 2024, a gente não pode perder senha, tá?
Aí eu vou vir aqui e eu vou colocar, então, o meu token global.
E pode ver, pessoal, que assim que você entra,
ele já vai listar pra você as instâncias.
E aqui tem alguns pontos muito interessantes nessa interface aqui, ó.
Que eu queria passar com vocês.
O primeiro é aqui embaixo, ó.
Versão.
Eu estou na versão 2.1 da Evolution.
Eu estou usando que é uma versão que, inclusive, é homologue da Evolution.
Não é uma versão final ainda.
Mas aqui eu consigo ver.
E o meu manager agora anda junto com a API.
Então, vai sair uma versão da Evolution
e vai sair a versão do manager compatível com a Evolution.
Então, eu fico um pouco mais seguro em relação a isso daqui.
Então, aqui é legal que só você logar, você já sabe que versão que você está da API.
E eu não preciso ficar me preocupando agora.
Nossa, será que o meu manager é compatível com a API?
Na versão 2 sempre vai ser.
Na listagem de instância, como eu entro com a API global, né, gente?
Tem um ponto legal aqui.
Eu já consigo ver como é uma visão geral.
Isso aqui, pessoal, é o tipo de tela que você vai abrir de manhã, de tarde e de noite.
Você vai meio que ficar viciado em abrir isso daqui.
Só para ver alguns pontos importantes.
O primeiro, pessoal, gestão de perfil.
Então, o seu cliente, ele é cliente, pessoal.
Ele não tem que saber as coisas técnicas.
Ele contratou você para que você faça isso por ele.
Ele sabe do negócio dele.
Quem sabe de WhatsApp é você.
Então, aqui tem um primeiro item.
A gente vai ter depois uma aula falando sobre...
Também falando sobre isso.
Que é a construção do perfil.
Então, aqui, por exemplo, esse número aqui.
Aqui, olha, é o número meu.
Esse aqui é o número secundário meu.
Não é o meu principal.
O meu principal eu deixo para a família, para outras coisas.
Esse aqui é o que eu uso.
Estou usando mais para trabalho.
Então, são dois Luiz, né?
A fotinha é diferente.
Tudo diferente.
Mas aqui é legal que só eu bater no olho, só de...
Sabe quando você olha?
Eu já vejo.
Perfil, pessoal, é o meu nome.
Então, eu quero falar com o Luiz e a minha conta se chama Luiz.
É a minha foto.
Eu quero falar com a Promovweb.
Então, o nome da conta é Promovweb e é o louco da Promovweb.
Tudo bonitinho aqui, pessoal.
Tá?
Ah, Luiz, mas eu tenho três setores diferentes.
Promovweb atendimento, Promovweb financeiro, Promovweb vendas.
Em todo caso, a pessoa pesquisar Promovweb no WhatsApp, vai aparecer você, né?
Ela vai olhar a foto, vai saber que é você.
O mesmo aqui.
Então, construção básica de perfil, né?
Para poder usar aqui, né, pessoal?
Batendo o olho, eu já consigo ver que está conectado.
Então, o número já está funcionando, está operacional, operando na Evolution.
E tem esse botão aqui, pessoal.
Tem que ficar muito esperto com ele, tá?
Apertou, apagou.
Então, fica de olho.
Eu não vou clicar aqui, tá, gente?
Para que vocês não vejam os meus tokens, mas aqui é o token da instância.
Então, com a chave global, eu entro na Evolution e eu consigo gerenciar tudo.
E com esse cara aqui, eu consigo gerenciar só essa instância que se chama LuizOF.
Esse token aqui, ele deixa eu gerenciar só a instância atendimento, tá?
Então, fica mais prático.
Então, super simples, super fácil.
Esse Manager tem Dark Mode e eu, particularmente, não gosto de usar.
Eu já prefiro usar as coisas no Dark Mode.
Você aí que usa o Windows 11, por exemplo, já tem lá automático, né, o Dark Mode nele.
Nos Macs também, desde muito tempo tem, né?
Você usa aqui o modo System.
Esse Mac aqui, eu já uso ele por padrão no modo Dark, para poder gravar as aulas.
Porque eu sei que muitos de vocês estão assistindo esse vídeo aqui à noite, vão assistir em outro horário.
Então, eu não quero ficar uma tela branca na cara de vocês, mas é costume.
Cada um tem um costume legal que o Manager tem isso daí, tá?
E também, pessoal, ele já tem agora a tradução para português.
Então, mais um ponto importante para vocês aí, ó, de poder não só acessar.
Eu gosto de usar inglês, mania minha, mas você pode vir aqui agora e utilizar o seu Manager em português, né?
Ponto muito positivo.
Acessibilidade fica mais fácil, até para um usuário mais leigo, até para o iniciante, até para quem está começando agora nesse universo aqui da Evolution, né?
Pessoal, aqui pode ver que eu tenho os status da minha Evolution, né?
Então, eu tenho o desconectado, eu posso listar somente quem está desconectado.
Eu posso listar quem está conectando, ou seja, está no processo de conexão, já com o QR Code gerado, e quem está efetivamente conectado, tá?
Então, legal que dá para filtrar aqui, né?
Para vocês que vão gerenciar várias instâncias, eu sei que vocês vão fazer, por mais que eu fique falando para não fazer,
Então, vocês vão fazer várias instâncias no mesmo sistema, de novo, né?
É uma questão muito mais de negócio do que técnica, fica mais fácil para você poder encontrar aqui as suas instâncias, né?
Então, ponto muito positivo.
Por aqui, pessoal, vocês vão vir aqui, ó, e vão poder criar instâncias.
Deixa eu botar aqui ele para o escuro, para ficar mais fácil para a gente, né?
Então, por aqui, pessoal, eu vou poder criar uma instância.
Vocês vão vir aqui nesse botão, nova instância.
E vai ter que dar um nome para ela.
E olha, pessoal, como é que é legal aqui, ó, como é que ficou super, super, super fácil de fazer isso daqui.
Então, eu vou chamar isso aqui de aula.
Eu gosto, pessoal, de dar nomes minúsculos, sem espaço, sem acento para minhas instâncias.
O nome da instância, eu vou usar também na URL.
Então, vamos usar nomes compatíveis com a web, com URLs, tá?
Então, tira o acento promocão, em vez de ser promoção, tá?
Fica mais fácil para vocês.
Pessoal, canal, você vai criar essa instância usando o Bales, usando o Cloud, e esse Bales é um recurso novo, né?
Hoje à noite a gente vai conversar um pouco mais sobre isso daqui, até para trazer para vocês na aula, né?
Mas o Bales ou o Evolution é quase a mesma coisa, tá, gente?
Vamos conversar assim, tá?
O Bales ou o Evolution.
Então, aqui eu estou usando canais não oficiais, e aqui eu vou usar um canal oficial.
Nesse canal oficial, o que ele pede para mim?
O número e o Business ID, tá?
E o meu token aqui, ó.
Então, é a maneira que vocês têm de passar essas informações aqui lá para a Evolution, tá?
Então, eu vou criar aqui um Bales, tá?
Então, o nome da minha instância é aula, usando o canal Bales.
E aqui, pessoal, eu vou ter o meu token.
Eu vou clicar aqui em Salvar.
Ele vai criar para mim essa instância, e essa instância, ela vem automaticamente desconectada.
Então, eu tenho uma instância conectada, outra conectada, e essa daqui desconectada.
Para poder até filtrar por aqui pelo painel, ó.
Fica muito mais prático para vocês poderem ver isso daqui.
Então, super simples, super fácil de fazer.
Luiz, eu quero conectar.
Para poder entrar numa instância, pessoal, vocês vão clicar nessa engrenagenzinha aqui, ó.
Com o tempo, quem sabe, não existe uma melhoria da interface aqui e a gente possa entrar por um botão também.
Mas é um pouco escondidinho, né?
Tem gente que acha que é só um ícone.
Mas não, isso aqui é um botão, ó.
Então, eu vou clicar nesse aula, eu vou clicar nele.
Agora eu entrei na minha instância, para poder efetivamente gerenciar essa instância aqui.
Então, eu estou como global.
Entrei como global e agora eu entrei numa instância.
Tudo que eu fizer nessa tela aqui, pessoal, tem a ver única e exclusivamente com essa instância aqui, tá?
E que fique bem claro para vocês.
Não é difícil de entender, mas tem que ficar atento aí.
Então, pode ver, pessoal, que eu estou desconectado.
Né?
Estou desconectado.
Eu prefiro, pessoal, e a minha principal dica para vocês é assim.
Crie a instância, faça as configurações que você tem que fazer na sua instância e depois você vai se conectar ao número aqui.
Então, eu criei, que é a minha instância aula.
E eu tenho aqui, pessoal, que definir alguns padrões antes de eu vir aqui e gerar um QR Code para poder me conectar nesse número.
Então, por exemplo, eu vou navegar aqui nesse menu lateral em configurações.
Cadê aqui?
Opa.
Comportamento.
Mudou aqui, né?
É que tem que ir em português.
Deixa eu pôr em inglês mesmo.
Ah, vai em português mesmo.
Acostumado a usar ele em inglês, né?
Mas assim, pessoal, então eu vou ter aqui, configurações, comportamento.
Isso daqui são configurações gerais dessa instância aqui.
Então, por exemplo, a Evolution tem uma opção de rejeitar chamadas.
Então, se alguém me ligar, eu vou falar aqui, eu não quero receber ligações nesse número.
Quando eu clicar para habilitar aqui, eu posso pôr uma mensagem padrão.
Então, assim que chegar uma ligação para mim, ele já corta, já desliga e envia essa mensagem.
Por favor, envia uma mensagem.
Esse número não aceita ligações.
Então, você pode vir aqui e colocar uma mensagem e desabilitar esse recurso.
Fica a seu critério, né?
De acordo com as regras de negócio da empresa aí, pode ser que seja importante.
Pessoal, ignorar grupos.
Isso aqui é importante.
Seguinte.
Luiz, eu vou ter aqui, eu estou no grupo do Clouderer, pessoal.
Da automática do Clouderer.
O Clouderer tem uns 100 grupos no WhatsApp e ali eu gira em torno, em cada um desses 100 grupos.
Vai, vamos chutar abaixo.
500 mensagens por dia em cada um.
Então, é um número considerável.
Eu estou presente em 10 grupos.
Facilmente, o meu WhatsApp...
Vou olhar agora aqui para vocês verem.
Eu estou com, nesse momento, 803 mensagens.
Não lida, eu li mensagem.
Eu zerei meu WhatsApp tem duas ou três horas atrás.
Então, é um volume muito grande de mensagem que ficaria circulando pela minha Evolution.
Então, se você vai montar um número para fazer automação, para falar com o cliente, seria ideal você ignorar grupo.
Então, eu não estou ouvindo nada de nenhum grupo.
Se alguém mandar uma mensagem para mim, de grupo, eu não vou receber no meu chat útil, eu não vou receber em lugar nenhum.
Luiz, mas a minha ideia é gerenciar grupo.
Então, você vem aqui e desabilita isso aqui, tá gente?
Você não vai ignorar o grupo se o seu objetivo é gerenciar grupos, tá?
Pessoal, esse sempre online aqui, também vai muito de cada um, né?
Eu não gosto do sempre online.
Porque dá uma ideia, realmente, que você está 24 horas ali.
Tem negócio, tem que ser assim.
Um suporte, por exemplo, você vai colocar um bot de A para atender.
Esse é legal ser 24 horas.
Mas se é um número de atendimento, se é um número de suporte que não é com bot,
é um financeiro que tem horário para poder começar e parar,
o online dá uma impressão que você está ali, mas você não quer responder.
Então, é uma questão também para você poder optar se vai habilitar ou não, tá?
Aqui, assim que receber a mensagem, já marcar como lida.
Isso aqui é pior ainda, né?
Aí a pessoa vai falar, pô, você não respondeu.
Não, não li, é que a minha Evolution lê.
Né, esse dia estava habilitado.
Isso daqui deu a maior confusão para mim, isso daqui.
Organizar o histórico completo.
Também vai lá nas configurações da Evolution, na aula de setup.
Vocês viram a variável de ambiente lá, que você pode configurar um chat root, por exemplo.
Ele vai listar tudo e vai salvar todas as mensagens no banco ali, tá?
E depois, inclusive, você pode importar isso aí no chat root.
Arriscado.
Não sei, não sei, mas vai de você acompanhar isso daqui, tá, gente?
Então, eu faria essas configurações aqui antes de fazer a conexão com o QR Code, tá?
Você, você é claro que vai optar por isso, tá?
De fazer isso daqui, mas é um ponto importante para você pensar, tá, gente?
Antes de começar mesmo ali no WhatsApp, eu já vou definir aqui qual que é o comportamento.
Eu já vou marcar que eu quero rejeitar a grupo.
Luiz, eu posso fazer isso depois?
Pode.
Mas é importante, pessoal, e nesse mercado, principalmente, que é um mercado muito rígido,
que você comece a seguir rotinas e, principalmente, buscar sempre boas práticas.
Então, ao longo do tempo, pessoal, eu acho que, assim, você precisa das mensagens sincronizadas.
Então, você tem que primeiro marcar que você quer a mensagem para, quando conectar, ele escanear.
Ele salvar as mensagens no banco.
Então, eu acho que seria legal que você já pensasse nisso.
Luiz, eu já vou definir padrões antes de, efetivamente, fazer a conexão, tá?
Outro ponto importante, pessoal, aqui, é o webhook, tá?
Então, por quê?
Porque tem alguns webhooks aqui, seja através do webhook mesmo ou através do habit.
Vocês vão ter o mesmo evento, só muda para onde vai.
É importante aqui, pessoal, que você defina também antes de fazer a conexão.
De novo, você pode fazer depois dessa configuração.
Mas eu acho legal fazer antes, tá?
Então, você pode vir aqui, ó, no caso do webhook, definir a URL,
marcar se está ativo ou inativo e escolher quais são os eventos que você quer receber.
O mesmo aqui vale para o habit, tá?
Então, fica a seu critério.
Então, configurações de comportamento, o webhook e habit,
eu acho que é interessante de você vir aqui e fazer todo esse gerenciamento antes.
Luiz, beleza, você criou lá o aula.
Beleza, mas não quero mais.
Quero apagar essa conexão aí.
Ótimo, pessoal.
Você pode vir aqui, ó, e apertar o excluir.
Ele dá uma confirmação.
Antes não tinha confirmação, tá?
Você está excluindo a instância aula.
Tem certeza que desde continuar, aí você vai efetivamente apagar essa instância daqui, tá?
É importante entender, pessoal, que além desse apagar,
vou pegar aqui o exemplo desse meu Luiz OF aqui, ó,
você pode simplesmente desconectar.
Então, ou você apaga a instância, ou você desconecta uma instância, tá?
Você é livre para fazer os dois.
O legal de você só desconectar é que o cliente não vai conectar de novo.
Então, é meio que você, ah, eu tenho meu plano aqui, ó, o cara não me pagou.
Então, eu vou vir aqui, eu vou travar ele.
Não precisa apagar, você só vai e desconecta, tá?
Agora, o apagar não.
Você vai apagar tudo, as mensagens que são salvas no banco,
as configurações, a integração que você fez,
tudo isso vai para o lixo, tá?
Aqui não tem uma lixeira.
Apagou, apagou mesmo, tá?
Então, só fique esperto com isso.
Geralmente, você primeiro desconecta, depois você apaga, tá?
E também, pessoal, para instâncias que já estão conectadas,
como é esse meu exemplo aqui, né?
Eu posso reiniciar uma instância.
Por um bom tempo, pessoal, no início da Evolution,
a gente tinha até o hábito de ficar reiniciando ela.
Vamos colocar aí para o final do ano passado,
tinha até um hábito, a galera tinha até workflows, tinha Chrome.
Então, eu cheguei a fazer vídeo sobre isso,
você criar lá um Chrome, né?
A gente tinha que cada seis horas reiniciava a evolução.
Hoje não precisa mais disso.
Hoje ela está muito estável, tá, gente?
Então, a gente não precisa ficar reiniciando à toa.
Mas, de novo, você pode ter a sua rotina de manutenção
e pode informar a Luiz.
Uma vez por mês eu vou vir aqui e eu vou reiniciar.
Reiniciar, pessoal, não desconecta.
Ela só recarrega as configurações dos serviços ali, tá?
Então, pode ser um critério seu aí que eu acho válido, tá?
E legal, pessoal, quando você navega aqui,
como eu estou desconectado, aqui em cima ele mostra desconectado.
Para mim, né?
Aqui, ó, aqui em cima.
Então, fica visualmente mais fácil de entender
como é que está funcionando aqui.
Pode ver que como eu já estou conectado,
eu não tenho mais botão para gerar QR Code,
eu não tenho mais botão para fazer nada disso.
nas instâncias desconectadas, eu tenho, tá?
Então, já aconteceu.
Luiz, não aparece o QR Code porque está conectado.
Se está conectado, não aparece o QR Code.
Para aparecer o QR Code, você tem que desconectar e solicitar a conexão.
E pode ver aqui, pessoal, eu estou desconectado.
Significa o quê?
Eu não estou nem a ponto de ler um QR Code.
Se eu venho aqui e peço para ele gerar QR Code para mim,
agora sim, eu estou pronto para poder fazer uma conexão com o WhatsApp, tá?
Lembrando sempre, pessoal, que esse QR Code,
lá nas configurações da Evolution,
você pode configurar ele, um tempo de vida para ele.
Ou você pode configurar quantas vezes você quer atualizar o seu QR Code.
Então, é importante, pessoal, que vocês observem isso, né?
Esse QR Code aqui não é fixo.
Não tem como você tirar a foto dele e encaminhar para o cliente, tá?
Esse QR Code aqui, depois de um tempo, ele vai expirar.
E você tem que ficar muito, muito, muito, muito atento a esses detalhes aí.
E assim que ele expirar, ele vai criar um outro para você aqui, tá?
Então, ele não é um negócio fixo, tá, gente?
Ele não é fixo, ele vai ficar aqui, ele vai ter uma vida útil.
Esse é o seu QR Code aqui e você vai ter que ficar atento
nesses pequenos detalhes aí, tá?
E pode ver, pessoal, como eu apertei agora a opção gerar QR Code,
o status da minha instância mudou.
Eu não estou mais desconectado, eu estou conectando.
Significa o quê?
Que o meu, essa minha instância, ela está gerando e aguardando uma conexão.
Então, desconectado, eu não estou gerando QR Code.
Conectando, eu estou gerando QR Code, tá?
E o conectado significa que eu já escaneei o meu QR Code aqui, tá?
Então, ah, Luiz, o cliente desistiu aqui, eu marquei com ele de conectar e ele não conseguiu.
Então, você pode vir aqui nessa instância, apertar o desconectar para ela, ele volta a ser desconectado.
Olha lá, então ele não vai ficar mais gerando QR Code.
Lembrando, pessoal, que caso você configure, né?
Mais para frente a gente vai ter uma aula sobre isso, sobre os eventos aqui de Webhook.
Se você marcou aqui para o seu Webhook, enviar o Webhook de QR Code, de Connecting Update, de QR Code aqui, ele vai ficar enviando esses Webhooks para você, tá?
Então, com o Manager ficou muito mais fácil.
Então, muitas coisas que a gente fazia na versão 1, a gente deixou de fazer em prova aqui desse painel que é da versão 2.
Então, esse painel aqui vai ser um parceirão seu do dia a dia aí, tá?
É importante, pessoal, ficar atento a isso, tá?
Se está desconectado, você vem aqui, aperta gerar QR Code, compartilha a tela para o cliente aí no Zoom, no Meet, tá?
Faz uma calca com ele, pede para alguém da equipe fazer uma calca com ele.
O cliente, ó, compartilhei a tela com você aqui, ó, só você escanear esse QR Code aí.
Ele demorou muito, vem aqui e gera de novo, para poder escanear o QR Code.
Se não deu, você já vem aqui, já desconecta, não tem mais que ir lá no Postman, fazer pelo Postman.
Não que seja ruim, mas lá é menos prático, né?
Aqui é muito mais prático para você poder fazer isso daí.
Então, eu acho que é um grande ganho que você vai ter aí ao gerenciar a sua Evolution, né?
Então, pegando, por exemplo, esse meu número aqui, ó, ele já mostra até quantos contatos que eu tenho nesse meu número.
Então, esse número meu aqui é um número novo, eu devo ter uns dois meses, mas olha a quantidade de pessoas que me mandam mensagem aqui, por causa dos grupos, né?
Então, em dois meses, isso aqui, ó, sem eu fazer nada, sem eu pedir nada.
Simplesmente as pessoas mandam mensagem.
Os chat que estão ali, né, que eu vou apagando as conversas conforme vai dando o tempo.
E o número de mensagem, pessoal, ó, eu tenho um grupo só nesse número aqui, só um grupo.
Olha o número de mensagem que tem nele.
Então, é legal que por aqui eu consigo ter uma visão meio que geral, né?
Olha lá, quantos contatos que eu tenho, quantas conversas, né?
Esse número aqui, ó, quantos contatos que eu tenho, quantas conversas que eu vou ter aqui também.
Esse daqui a gente faz uma limpeza também das conversas dele com o tempo,
para não ficar ali, né?
Para não ocupar espaço e para melhorar também aqui o desempenho, acredito eu, né?
Das ferramentas.
Mas ficou muito mais fácil, pessoal, para vocês poderem gerenciar isso daí.
Ao longo do curso, a gente vai configurando, né, a Evolution.
Então, a gente vai entrar, por exemplo, aqui, ó, nesse menu de integrações,
aonde a gente vai poder configurar todas as integrações da Evolution.
Então, ficou muito mais fácil você poder vir aqui, por exemplo, conectar um Typebot nele,
conectar um DeFi, conectar o Flowize, um bot genérico.
Tudo isso ficou muito mais fácil para você poder fazer.
Essa gestão de webhooks, né, de eventos aqui dos webhooks.
e as configurações gerais, né, tanto de comportamento quanto de proxy.
A gente vai ver também como é que vocês vão configurar aqui o proxy na Evolution.
Então, tudo será feito pelo painel.
E aí, pessoal, de novo, tá?
Eu falo para vocês assim, ó, Luiz, pelo painel, que vocês viram que é super simples,
criar uma conexão, pegar o token, gerar o QR Code, apagar, desconectar, reiniciar
e definir o padrão aqui de conexão da Evolution com o seu aparelho.
Sempre conversando com o cliente o que ele quer para aquele cenário ali, né?
Então, ficou muito mais fácil.
Mas, de novo, pessoal, isso daqui é só casquinha do ovo.
Lá no Postman ou diretamente pela API, você consegue muito mais opções,
muito mais configurações, muito mais liberdade de poder liberar isso aqui,
de gerenciar isso daqui, até mesmo fazer algum tipo de automação em cima disso daqui, né?
Para quem for criar um SaaS, quem for trabalhar com a Evolution de uma maneira mais automatizada, né?
Foge um pouco do escopo do nosso curso, mas exige essa possibilidade de trabalhar assim.
Então, pessoal, super simples, super fácil fazer aqui, ó.
Criei uma instância com vocês, vocês viram as opções que tem ali,
onde vocês vão definir o token da sua instância, tudo certinho.
Depois que criou a instância, ó, você pode vir na instância e ver o seu token.
Então, pegar o aula aqui, por exemplo, ó.
Eu posso copiar esse token para colar ele no NATN, por exemplo,
para começar a enviar mensagens em massa, né?
Eu posso ver o token aqui, eu posso só copiar o código dele.
Então, ficou muito mais simples, muito mais prático escanear o QR Code.
Esse manager, pessoal, vocês vão ter que se acostumar com ele,
porque ao longo do curso a gente vai usar ele.
E como ele é o manager oficial, então, vai fazer parte,
vai ser papel fundamental aí na gestão da Evolution.
Qualquer dúvida, pessoal, é só deixar o comentário aqui na aula.
Um abraço e até a próxima aula.
