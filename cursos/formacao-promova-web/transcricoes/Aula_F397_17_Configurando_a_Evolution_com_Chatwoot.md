---
tipo: transcricao-aula
curso: Formação - Promova Web
especialista: Luiz Eduardo Oliveira Fonseca (Promovaweb)
modulo: "04. Automação WhatsApp"
submodulo: ""
tag: "#F397"
message_id: 399
tamanho_mb: 231.58
atualizado: 2026-10-19
---

# #F397 17. Configurando a Evolution com Chatwoot

- **Curso:** [[cursos/formacao-promova-web/CURSO|Formação - Promova Web (Luiz Eduardo Fonseca)]]
- **Módulo:** `04. Automação WhatsApp`
- **Tamanho do Arquivo Original:** `231.58 MB`
- **Cérebro de Referência:** [[cerebros_referencias/Luiz_Eduardo_Promovaweb/PERFIL_E_FRAMEWORKS|Dossiê Promovaweb]]
- **Voltar ao Índice:** [[cursos/formacao-promova-web/00_INDICE_FORMACAO_PROMOVA_WEB|Índice de Aulas]]

---

## ⏱️ Transcrição Detalhada com Carimbos de Tempo

[00:00 - 00:16] Pessoal, então aqui eu vou configurar a conexão entre o Chatwooch e a Evolution, então essa configuração hoje, hoje em dia, ela é muito fácil de fazer, muito filhazinho, nossa, o David fez um trabalho muito bom.
[00:16 - 00:27] Antigamente, pessoal, quando não tinha Evolution ainda, a gente usava um conector, se vocês lembram do conector que tinha do CodeChat, a gente instalava o CodeChat, instalava um conector que enviava para o Chatwooch.
[00:28 - 00:38] dava problema demais, assim, demais mesmo, né? Depois a Evolution veio com a ideia de não ter mais conectores, ficar dentro dela essa própria configuração.
[00:39 - 00:47] Mas eu queria que vocês fizessem com bastante atenção, pessoal, porque tem alguns truquezinhos ali que pega 90%, tem um botão ali que pega 90% da galera.
[00:48 - 00:55] Então eu quero fazer com calma com vocês, assiste esse vídeo com calma, tá, gente? Para que fique bem prático para vocês.
[00:55 - 01:02] Então, eu vou criar uma instância, eu vou fazer do zero para pegar quem caiu de paraquedas nessa aula e não tem nem a instância conectada ainda, tá?
[01:02 - 01:04] Então eu vou vir aqui, eu vou criar uma instância.
[01:05 - 01:08] E aí, pessoal, você vai ter que ter um aparelho para você poder conectar.
[01:09 - 01:18] A dica que eu dou para vocês, e eu dei essa dica no curso anterior aqui da Evolution, é o seguinte, coloca o nome da instância, o nome, a função do aparelho.
[01:18 - 01:21] Então, no meu caso aqui, por exemplo, é um aparelho pessoal meu, tá?
[01:21 - 01:23] Então eu vou vir aqui, eu vou chamar de pessoal.
[01:24 - 01:30] Ah, Luiz, eu vou ter o atendimento, eu vou ter o financeiro, eu vou ter o suporte, nomes maravilhosos para você poder colocar aqui.
[01:31 - 01:32] Luiz, posso pôr o número?
[01:33 - 01:36] Pode até pôr o número, acho que seria legal também colocar o número.
[01:37 - 01:44] Dependendo de quem vai utilizar ali, o importante é que a pessoa identifique com qual número ela está falando.
[01:44 - 01:51] Imagina um chat útil, pessoal, que eu tenho ali 10 pessoas conectadas nele, 10 pessoas usando ele, com 5 números diferentes.
[01:52 - 01:56] O nome vai ser o que vai fazer a pessoa entender aonde que ela está ali, né?
[01:56 - 02:01] Então chama o financeiro de financeiro, chama o atendimento de atendimento, chama o suporte de suporte, fica mais fácil para vocês, tá?
[02:01 - 02:05] No meu caso aqui é o número pessoal mesmo, que você pode vir aqui e colocar.
[02:05 - 02:07] Aqui, pessoal, a gente vai usar o canal Bales.
[02:08 - 02:12] Lembrando que na Evolution 2, você pode utilizar o Bales.
[02:12 - 02:21] O Bales, ele vai escanear um QR Code e nesse QR Code eu vou colocar aqui, ele vai enviar a mensagem através do meu WhatsApp.
[02:22 - 02:30] Eu também posso conectar a API oficial e aqui vem a primeira dica para vocês, que é o primeiro, vamos dizer assim, a primeira pegadinha.
[02:31 - 02:33] Luiz, o chat útil não tem API oficial?
[02:34 - 02:43] Tem, pessoal. Então, você pode muito bem conectar o chat útil diretamente na API oficial, só que você perde todos os benefícios da Evolution.
[02:44 - 02:54] Então, por mais que tenha essa conexão direta, eu ainda prefiro que passe pela Evolution para poder usar IA, para poder pegar os webhooks, para poder fazer tudo.
[02:54 - 03:03] Então, eu acho que fica muito mais fácil para vocês, até mesmo numa situação de usar API oficial, que vocês usem pela Evolution, tá, gente?
[03:03 - 03:06] Mudar a cabeça. Evolution não é mais API não oficial.
[03:07 - 03:10] Evolution é API não oficial, é API oficial também, tá?
[03:10 - 03:16] Então, eu vou usar aqui o Bales. Esse token, pessoal, é o token da minha instância.
[03:16 - 03:20] Então, vocês viram já no curso que a gente cria lá um token global que gerencia tudo.
[03:21 - 03:27] Esse token gerencia, exclusivamente, somente esse número aqui, tá?
[03:27 - 03:31] Então, eu vou vir aqui, eu vou salvar, ele vai criar para mim essa instância.
[03:31 - 03:36] Eu vou clicar aqui nessa engrenagem e eu vou gerar o QR Code.
[03:36 - 03:38] Pode ver, pessoal, que tá bem na tela aqui, ó, bem fácil aqui, ó.
[03:38 - 03:39] Eu vou abrir aqui meu celular para vocês verem.
[03:39 - 03:41] Eu vou escanear aqui o QR Code.
[03:42 - 03:43] Deixa eu só escanear aqui.
[03:47 - 03:52] Hoje o WhatsApp do iPhone tá de mal comigo hoje.
[03:53 - 03:55] Aqui, ó, ele fica carregando, não abre, ó.
[03:56 - 04:02] Aí vocês vão vir aqui nas conexões e eu vou conectar ele como se fosse qualquer outro dispositivo na sua conta.
[04:02 - 04:04] Então, eu vou gerar aqui o QR Code.
[04:04 - 04:08] De preferência, pessoal, já deixa o dispositivo pronto para poder escanear.
[04:09 - 04:10] Então, o meu aqui, ó, já está escaneando.
[04:11 - 04:20] Eu falei com vocês no curso, né, que o ideal seria vocês colocarem primeiro configurar tudo e depois escanear, tá?
[04:21 - 04:22] Então, fica a seu critério.
[04:23 - 04:25] Luiz, eu prefiro escanear primeiro e depois configurar.
[04:26 - 04:28] Eu prefiro primeiro configurar e depois escanear.
[04:28 - 04:29] Fica a seu critério.
[04:29 - 04:33] Eu, particularmente, gosto de configurar primeiro tudo e depois escanear.
[04:33 - 04:37] Mas por uma questão, pessoal, de processo, de procedimento, né?
[04:37 - 04:39] A gente tem que ter um pouco de procedimento.
[04:39 - 04:44] Deixa eu só mostrar uma coisa para vocês aqui como é que fica, que é uma dúvida que a galera tem, que é o seguinte, ó.
[04:45 - 04:51] Quando vocês forem acompanhar aqui o seu WhatsApp, ele vai ficar assim, ó.
[04:52 - 04:55] Então, eu coloquei o nome de ChatWoot na minha conexão, né?
[04:55 - 04:57] Então, vai ficar ali como ChatWoot.
[04:57 - 05:00] Eu também tenho aqui um PC e um Mac conectado nesse número.
[05:01 - 05:03] Então, você pode colocar, né?
[05:03 - 05:08] A vantagem de usar o Business é que eu posto até três dispositivos.
[05:08 - 05:12] Se você tiver um dia bom aí, com um pouco mais de boa vontade, né?
[05:12 - 05:15] Dependendo do cliente também, pessoal, você pode conectar até mais.
[05:15 - 05:16] Até mais itens aqui, ó.
[05:16 - 05:26] Você vai fazer uma das assinaturas aí do WhatsApp para que vocês possam conectar ainda mais números nele, né?
[05:26 - 05:29] Então, é a maneira que vocês têm de fazer a conexão.
[05:29 - 05:33] Então, pode ver, pessoal, que já está conectado aqui em cima, mostrou que está conectado,
[05:33 - 05:36] carregou minha fotinha, tudo certinho ali, tá, gente?
[05:36 - 05:39] Então, bem simples e bem fácil de fazer.
[05:39 - 05:46] Então, quem que vocês já passaram pelo curso, já expliquei para vocês aqui as opções que vocês podem marcar aqui.
[05:47 - 05:53] Uma que é importante, pessoal, que eu acho que você tem que cogitar na hora de você poder configurar o ChatWoot,
[05:53 - 05:54] é você ignorar grupo.
[05:55 - 05:56] Por quê?
[05:56 - 06:01] Porque a Evolution, ela vai dar um suporte para você poder gerenciar os grupos pelo ChatWoot também.
[06:02 - 06:08] Então, ele vai criar uma conversa e naquela conversa ele vai criar várias mensagens das pessoas que escreveram no grupo.
[06:09 - 06:09] Então, fica legal.
[06:10 - 06:14] É uma maneira até legal de você poder gerenciar remotamente aí os seus grupos, né?
[06:14 - 06:19] Mas, Luiz, eu não vou usar grupo, ou pior, pessoal, que é o meu caso aqui, né?
[06:20 - 06:24] Nesse meu outro aparelho aqui, eu faço parte dos grupos do Clouderir, do meu amigo Clouderir lá.
[06:24 - 06:29] Então, tem 200 grupos, 2, 3 mil mensagens por dia.
[06:30 - 06:32] Aí, nesse caso, eu prefiro ignorar grupo.
[06:33 - 06:35] Então, é uma opção interessante aí de você marcar.
[06:35 - 06:38] Não vai gerenciar grupo pelo ChatWoot, pessoal.
[06:38 - 06:40] Vem aqui e marca essa opção aqui.
[06:40 - 06:42] Até por questão de privacidade também.
[06:42 - 06:45] Às vezes, tem um grupo da família ali, que você não quer que apareça, tá?
[06:45 - 06:47] Então, acho que é um ponto importante.
[06:47 - 06:49] Só apertar salvar aqui, ó.
[06:49 - 06:50] Já está funcionando, tá, gente?
[06:51 - 06:52] O que eu falei para vocês.
[06:52 - 06:53] Quer configurar antes?
[06:53 - 06:58] É só uma questão de trabalho mesmo, de procedimento ali, para você poder configurar.
[06:58 - 07:03] Mas, depois que você conectou, ou caso, você já tem uma Evolution funcionando, já tem uma instância conectada,
[07:04 - 07:05] não precisa mexer nada, pessoal.
[07:06 - 07:09] Na versão 2, eu não preciso mais ficar reiniciando a instância,
[07:09 - 07:11] eu não preciso mais ficar conectando e desconectando.
[07:12 - 07:14] Está muito bem feito, está muito bem arrumado isso daqui, tá?
[07:15 - 07:16] Então, conectou, pessoal?
[07:16 - 07:19] Sempre pergunte com o cliente, converse com o cliente.
[07:19 - 07:21] Põe lá no seu projeto.
[07:22 - 07:25] Vamos gerenciar grupos ou não vamos gerenciar grupos, tá, gente?
[07:25 - 07:28] Fica aí a seu critério, tá?
[07:28 - 07:31] E agora que eu já tenho aqui, então, o meu número conectado,
[07:31 - 07:36] eu vou vir aqui nesse menu com integrações e eu vou escolher aqui ChatWood.
[07:37 - 07:42] E o legal, pessoal, é que assim, o Davidson colocou todas as opções do ChatWood numa única tela,
[07:42 - 07:44] para não ter confusão, né?
[07:44 - 07:47] Isso aqui ficou muito bom, muito bom mesmo, tá, gente?
[07:48 - 07:52] Primeiro ponto, pessoal, aqui, ó, é você habilitar ou desabilitar a integração.
[07:53 - 07:55] Tá, então eu estou habilitando a integração.
[07:55 - 07:58] Então, não adianta você preencher tudo e não marcar essa opçãozinha em cima.
[07:59 - 08:02] Ela tem que estar habilitada para poder funcionar.
[08:03 - 08:08] Olha só, pessoal, eu vou pôr aqui no modo branco para ficar mais fácil de vocês enxergarem aqui os campos, tá?
[08:08 - 08:11] Eu acho que no Dark Mode, aí na máquina de vocês, fica legal.
[08:12 - 08:15] É que o Dark Mode, ele é muito preto, então não dá muito contraste, né?
[08:15 - 08:16] Assim vai ficar um pouco mais fácil.
[08:17 - 08:19] Vocês me perdoem só da tela branca aqui, tá, gente?
[08:19 - 08:21] Eu não gosto da tela branca, dá um choque na cara da gente.
[08:21 - 08:24] Ainda mais vocês que ficam assistindo o curso madrugada aí.
[08:25 - 08:25] Mas é assim.
[08:26 - 08:28] Pessoal, o URL do ChatWood.
[08:28 - 08:29] Então, eu tenho aqui o meu ChatWood.
[08:30 - 08:32] Eu vou colocar o endereço dele, pessoal.
[08:32 - 08:34] Então, é literalmente o URL dele.
[08:36 - 08:37] Sem barrinha no final.
[08:37 - 08:39] Luiz, pode ter barrinha no final?
[08:39 - 08:40] Evita, pessoal.
[08:40 - 08:41] Eu já vi vários problemas nisso daí.
[08:41 - 08:46] Lá na Evolution, ele trata, mas mesmo assim, vamos pegar a mania de não usar a barrinha no final, tá, gente?
[08:47 - 08:50] Então, coloquei aqui o endereço do meu ChatWood.
[08:51 - 08:53] Ele pergunta, pessoal, o ID da conta.
[08:54 - 08:59] Então, com muita calma, com todo cuidado do mundo, você vai clicar aqui nessa engrenagem,
[08:59 - 09:04] configurações, e vai aparecer aqui para vocês, ó, ID da conta.
[09:04 - 09:04] Aqui, ó.
[09:05 - 09:07] É só você clicar nesse copiar aqui, ó.
[09:07 - 09:09] Geralmente, pessoal, vai ser o número 1.
[09:09 - 09:15] Mas, de acordo com as contas que você cria no ChatWood, esse ID vai aumentando, tá?
[09:15 - 09:17] Então, é só você copiar o ID que está aqui.
[09:18 - 09:20] Se for 1, se for 2, se for 3, tá bom?
[09:21 - 09:25] Então, o meu caso aqui, ó, é a conta 1, tá bom?
[09:25 - 09:27] E eu tenho que colocar um token.
[09:28 - 09:31] Esse token, pessoal, é esse token aqui, ó.
[09:31 - 09:33] Eu vou vir aqui na minha fotinha.
[09:34 - 09:36] Eu vou clicar em configurações do perfil.
[09:37 - 09:39] Eu vou descer aqui essa tela.
[09:40 - 09:44] Lá no finalzinho da tela, pessoal, ó, token de acesso.
[09:44 - 09:46] Eu vou clicar em copiar.
[09:46 - 09:48] Ele vai copiar esse token para mim.
[09:48 - 09:50] E eu vou colar o token aqui.
[09:50 - 09:51] Só isso, pessoal.
[09:51 - 09:54] Super simples, super fácil de fazer.
[09:55 - 09:57] Isso daqui é obrigatório.
[09:57 - 10:01] O endereço, o ID da conta e o token, tá, gente?
[10:01 - 10:08] Agora, daqui para baixo, a gente tem que conversar bastante aqui e eu quero muita atenção de vocês, tá, gente?
[10:09 - 10:16] A primeira opção que você vai ter aqui, pessoal, e que já começa já com a polêmica, é a questão de assinar mensagens.
[10:17 - 10:18] O que quer dizer isso daí, pessoal?
[10:18 - 10:22] Lá no chat útil, vamos supor que estou eu e a Sara atendendo você.
[10:23 - 10:26] Então, eu tenho o meu usuário Luiz, a Sara tem o usuário Sara.
[10:27 - 10:29] E você está falando com a gente no mesmo número.
[10:29 - 10:35] Quando eu mandar a mensagem para você, vai colocar na mensagem que você vai receber, vai aparecer assim.
[10:36 - 10:37] Luiz, dois pontos.
[10:38 - 10:41] Ele vai quebrar a linha e vai colocar a mensagem que eu escrevi.
[10:42 - 10:47] Quando a Sara escrever para você, vai aparecer Sara, dois pontos e a mensagem que a Sara escreveu.
[10:48 - 10:50] Pessoal, isso não é o comum do WhatsApp.
[10:51 - 10:52] Muita gente não gosta disso.
[10:53 - 10:56] Inclusive, a gente conversou naquela aula sobre como evitar banimento do WhatsApp.
[10:57 - 11:01] Uma das teorias é que aquilo ali é facilmente detectável, tá gente?
[11:01 - 11:09] Então, acho que é interessante você pensar nisso, conversar com o cliente, verificar se realmente precisa disso daqui.
[11:09 - 11:17] Eu já vi usar isso daqui em médico, já vi usar isso aqui no suporte da minha internet, que eu uso aqui na minha internet.
[11:17 - 11:18] Também tem isso daí.
[11:19 - 11:23] Uma loja aqui que eu estou conversando para comprar eletrônico, eles também fazem assim.
[11:23 - 11:26] Então, é o único número, só que pessoas diferentes falam comigo.
[11:26 - 11:29] Então, fica bem claro que são pessoas diferentes.
[11:30 - 11:33] E aí você trabalha da maneira mais adequada.
[11:33 - 11:34] O legal, pessoal, é que é opcional.
[11:35 - 11:36] Então, você tem um recurso.
[11:36 - 11:36] Luiz, não quero.
[11:37 - 11:38] Eu, particularmente, gosto de tirar isso daqui.
[11:39 - 11:42] Eu acho legal esse recurso, mas para o meu caso, eu não gosto.
[11:42 - 11:43] Entendeu?
[11:43 - 11:44] Por que, pessoal?
[11:44 - 11:48] Porque vai de como você quer se apresentar para o cliente.
[11:48 - 11:50] Então, vamos pensar assim.
[11:50 - 11:52] Vamos fazer uma situação...
[11:52 - 11:54] Vamos pegar o caso da PromovWeb mesmo.
[11:55 - 11:56] Você fala com a PromovWeb.
[11:57 - 12:01] Então, na PromovWeb nós temos eu, a Sara e a Grades para responder você.
[12:01 - 12:02] Ou o Rodrigo.
[12:02 - 12:03] Então, nós fomos em quatro.
[12:05 - 12:07] Quando você fala com o número, você está falando com a empresa.
[12:08 - 12:10] Então, a gente impersona a pessoa.
[12:10 - 12:14] Então, a empresa passa a assumir o papel da pessoa ali.
[12:15 - 12:19] Então, tanto faz se é a Grades, se é o Luiz, se é a Sara que está falando com você.
[12:20 - 12:26] Agora, isso é bom porque você mantém a comunicação com a empresa e não com as pessoas.
[12:27 - 12:28] Por que, pessoal?
[12:28 - 12:35] Tem diversas situações que, às vezes, a pessoa se identifica com uma outra pessoa e ela só quer que aquela lá atenda ela.
[12:35 - 12:39] E isso vai prejudicando o seu suporte, vai prejudicando o seu atendimento.
[12:39 - 12:41] Pode virar um problema para você.
[12:41 - 12:43] Então, o legal de você ir impersonado e você falar assim.
[12:44 - 12:45] Não, você vai falar com esse número aqui.
[12:46 - 12:47] O número é PromovWeb.
[12:48 - 12:50] Independente de quem está ali atrás respondendo a mensagem para você.
[12:51 - 12:53] Quando eu assinar a mensagem, eu não tenho isso.
[12:54 - 12:57] Então, quando eu assinar a mensagem e a Sara responder, vai marcar lá que foi a Sara que respondeu.
[12:57 - 12:59] Quando a Grades responder, vai marcar que foi a Grades que respondeu.
[13:00 - 13:04] Então, tudo isso aqui, pessoal, é você negociar com o cliente e ver a melhor opção.
[13:04 - 13:08] Ver se se encaixa isso na estratégia de atendimento dele, tá, gente?
[13:08 - 13:12] Então, é um ponto importante aí para vocês terem em mente, tá?
[13:13 - 13:16] Pessoal, quando a gente for criar aqui a conexão,
[13:16 - 13:22] a Evolution vai criar para mim uma caixa de entrada automaticamente no chat útil, tá?
[13:22 - 13:28] E aqui, ela vai criar um usuário chamado Evolution API com o logo da Evolution API, tá?
[13:29 - 13:31] Luiz, eu não quero, eu quero fazer um white label.
[13:32 - 13:35] Eu não quero que apareça para o meu cliente que é a Evolution API.
[13:36 - 13:36] Ótimo, pessoal.
[13:37 - 13:38] É só você vir aqui e colocar um nome.
[13:39 - 13:42] Então, não vai ser mais Evolution, não vai ser mais QR Code lá para você.
[13:43 - 13:46] A organização e a URL de uma imagem que vai ser o logo.
[13:47 - 13:49] Então, você preenchendo aqui o nome da sua empresa.
[13:50 - 13:51] Põe o nome da sua empresa aqui e aqui.
[13:52 - 13:55] Geralmente, o pessoal usa um conectar QR Code.
[13:55 - 13:56] Você põe um nome desse assim, sabe?
[13:56 - 14:00] Porque daí você pode usar esse número para poder escanear o seu QR Code.
[14:00 - 14:03] Então, é a maneira que você tem de facilitar até um pouco para o usuário, tá?
[14:03 - 14:08] E aqui você pode pôr a URL de uma imagem que ele vai usar para ficar como foto do perfil,
[14:08 - 14:11] que pode muito bem ser o logo da sua empresa também, tá?
[14:11 - 14:15] Ou você pode até colocar um íconezinho de um QR Code também,
[14:15 - 14:18] que fica até mais fácil para o usuário poder, o brasileiro médio,
[14:18 - 14:21] conseguir chegar ali e enxergar, né?
[14:21 - 14:24] Ah, esse aqui é o usuário do QR Code, sim.
[14:24 - 14:25] Como que eu acho, Luiz?
[14:25 - 14:29] Olha, tem o nome QR Code e a foto dele também é o QR Code.
[14:29 - 14:31] Esse daí é o cara do QR Code.
[14:32 - 14:36] Então, assim, até para ajudar você nesse processo, pessoal, fica mais fácil, tá?
[14:36 - 14:38] O cliente, pessoal, ele vai ter dúvida.
[14:38 - 14:41] Por mais que você coloque uma setinha assim, ó, ele pergunta,
[14:41 - 14:44] é naquela seta ali que eu vou, assim, é a única seta que tem aquela.
[14:45 - 14:48] Então, a gente tem que pensar um pouquinho nisso e vocês podem customizar.
[14:48 - 14:51] Tá muito customizável isso daqui, pessoal, tá muito bom mesmo isso daqui.
[14:52 - 14:57] Aqui, pessoal, também preciso da atenção de vocês nessa questão da conversa,
[14:57 - 14:59] de como que eu vou receber a mensagem.
[14:59 - 15:03] E aqui o Davidson foi matador na maneira como recebe.
[15:03 - 15:07] A primeira opção é a maior pegadinha de todos os tempos,
[15:07 - 15:10] se eu pudesse listar, assim, ó, o top 10.
[15:10 - 15:12] Esse daqui seria o número 1, pessoal.
[15:12 - 15:13] Top 10 pegadinhas.
[15:14 - 15:15] Conversação pendente.
[15:16 - 15:16] Por quê, pessoal?
[15:16 - 15:19] Daqui a pouquinho vocês vão ver como é que eu vou receber uma mensagem ali.
[15:20 - 15:29] Mas aqui no Chatbot, quando você vai na sua caixa de mensagem, ela não aparece aqui, ela não aparece aqui, ela não aparece aqui.
[15:29 - 15:32] Eu tenho que vir aqui e filtrar para mostrar as pendentes.
[15:34 - 15:40] Internamente, pessoal, o Chatbot criou uma mensagem pendente para poder você utilizar o que ele chama de agente bot.
[15:41 - 15:42] Qual que é a ideia do Chatbot?
[15:43 - 15:46] A pessoa fala um oi para você, o atendente não vê.
[15:47 - 15:48] Passa pelo Chatbot.
[15:49 - 15:57] O Chatbot vai tentar filtrar essa conversa, verificar o que é, se ele pode responder automaticamente isso daí.
[15:58 - 16:02] Se ele não conseguir, aí sim ele atribui essa mensagem, essa conversa para alguém.
[16:03 - 16:03] Para quê, pessoal?
[16:03 - 16:05] Para desafogar um pouco o atendimento.
[16:05 - 16:09] Imagina uma empresa grande, é o dia inteiro a gente chamando para as coisas mais banais possíveis.
[16:10 - 16:12] Então, às vezes o IA resolve.
[16:12 - 16:16] Eu vou usar o ser humano ali só para o ser humano realmente resolver uma coisa mais complexa, né?
[16:17 - 16:19] Então, eu tenho essa pendente, essa conversa pendente.
[16:20 - 16:23] O problema, pessoal, é que tem gente que tem mania de vir aqui, vai ficar marcando tudo.
[16:24 - 16:26] Pessoal, tem que usar a cabeça, né?
[16:26 - 16:28] Tem que pensar assim, ó, eu vou marcar por quê?
[16:28 - 16:29] E o que acontece?
[16:29 - 16:30] Acontece o clássico.
[16:30 - 16:32] Olha no suporte, olha nos grupos.
[16:32 - 16:33] É o clássico, pessoal.
[16:33 - 16:36] O meu Chatbot não está gerando QR Code.
[16:36 - 16:38] O meu Chatbot não está recebendo mensagem.
[16:38 - 16:41] Eu mandei um oi para o Chatbot e não recebeu no Chatbot.
[16:41 - 16:44] Você vai olhar, está tudo certo.
[16:44 - 16:45] Adivinha o que é?
[16:45 - 16:49] O Marvado vem aqui, marcou para começar a conversa como pendente.
[16:49 - 16:51] Não aparece a conversa na interface dele.
[16:52 - 16:59] Então, pessoal, isso aqui é para situação muito, muito, muito, muito, muito, mas muito específica mesmo, tá, gente?
[16:59 - 17:02] Por padrão, deixa desabilitado, tá?
[17:02 - 17:03] Deixa desabilitado.
[17:03 - 17:04] Então, é uma pegadinha.
[17:04 - 17:05] Isso aqui atrapalha.
[17:05 - 17:08] Você fica bravo, você fica nervoso, você fica irritado.
[17:08 - 17:12] A instalação não funciona, o curso não é bom, o stack está com problema.
[17:12 - 17:14] Na verdade, você não recebeu lá o seu QR Code.
[17:14 - 17:18] Não recebeu lá a sua mensagem só porque você marcou ele.
[17:18 - 17:22] Porque você quis marcar tudo, habilitar tudo e não sabe nem o que está habilitando.
[17:22 - 17:23] Agora você sabe, né?
[17:23 - 17:25] Que eu expliquei, mas vai habilitando tudo.
[17:25 - 17:28] E aí, quando você olha, está lá, o negócio não está funcionando mesmo, né?
[17:28 - 17:29] Você marcou o negócio.
[17:29 - 17:32] Você marcou para ocultar, então ela não vai aparecer.
[17:32 - 17:35] Então, pessoal, ó, desabilitado isso daqui, tá, gente?
[17:36 - 17:40] Esse daqui, pessoal, reabrir conversa também é muito bom.
[17:40 - 17:47] Pelo seguinte, no chat útil, você vai recebendo conversa e dependendo como a empresa trabalha,
[17:47 - 17:51] e você vai ter que conversar com o seu cliente para ver como é que o seu cliente trabalha,
[17:51 - 17:54] você pode trabalhar da seguinte forma.
[17:54 - 18:00] Luiz, cada conversa, cada novo início de conversa, eu vou considerar que é um ticket novo.
[18:01 - 18:02] É uma abordagem nova.
[18:02 - 18:05] Então, eu vou lá e finalizo aquela conversa ali.
[18:06 - 18:06] Ótimo.
[18:07 - 18:09] Eu gosto de trabalhar assim, tá?
[18:09 - 18:14] Então, a pessoa me chamou, ele cria uma conversa, eu vou conversar com ela ali.
[18:14 - 18:17] Assim que eu resolver o problema dela, eu vou lá e finalizo a conversa.
[18:17 - 18:19] Não tem mais conversa para mim.
[18:19 - 18:24] Se ela quiser, ela me chama de novo e aí ele vai abrir uma nova conversa.
[18:25 - 18:28] Isso, pessoal, é o padrão da maioria dos sistemas de chat.
[18:28 - 18:36] Só que existe uma segunda abordagem, que também é muito popular, de você utilizar a famosa tripa.
[18:36 - 18:37] O que é a famosa tripa, pessoal?
[18:38 - 18:42] É quando a pessoa te chamar e você resolver lá a conversa,
[18:42 - 18:47] quando ela vir falar de novo com você, ele não vai criar uma nova conversa do zero.
[18:47 - 18:52] Ele vai pegar aquela anterior, vai reabrir e você vai continuar aquela conversa.
[18:52 - 18:56] Então, eu não vou ter uma nova conversa sempre que a pessoa me chamar.
[18:56 - 19:00] Eu vou sempre reaproveitar a conversa atual dela.
[19:00 - 19:02] Pessoal, qual que é a vantagem de um e de outro?
[19:03 - 19:07] Eu gosto de criar uma nova conversa porque eu acho que fica mais organizado.
[19:07 - 19:11] Eu sei se tem uma conversa ali, se ela está ali, é porque está pendente.
[19:12 - 19:14] Se ela não está ali, é porque eu já resolvi.
[19:14 - 19:20] Quando eu uso reabrir, fica um pouco complicado porque eu não vou ficar criando conversa da hora.
[19:20 - 19:21] Ele vai estar sempre ali.
[19:21 - 19:23] Tem gente, pessoal, que fica o dia inteiro no suporte.
[19:23 - 19:25] O cara dá um passo, não está no suporte.
[19:25 - 19:27] Então, vai estar sempre aquele cara ali.
[19:28 - 19:32] Então, é mais um item para você sentar com o seu cliente e conversar.
[19:32 - 19:37] Cliente, você quer que sempre que um assunto seja resolvido, ele foi finalizado,
[19:38 - 19:41] quando o cliente buscar de novo, ele crie uma nova conversa?
[19:42 - 19:44] Ou você quer que mantenha o histórico?
[19:44 - 19:48] Mantenha toda vez que o cliente chamar e eu fechar, ele vai ficar reabrindo.
[19:48 - 19:53] Então, da maneira assim, dentro do chat útil, é como se fosse uma conversa só.
[19:54 - 19:56] Pessoal, é questão de conversar.
[19:57 - 19:59] Não tem certo, não tem errado, não tem melhor, não tem pior.
[19:59 - 20:02] É a maneira como a empresa funciona, tá, gente?
[20:02 - 20:04] Então, isso aqui é um ponto importante.
[20:04 - 20:09] O padrão do chat útil, o padrão da Evolution, é reabrir conversa, tá?
[20:10 - 20:15] Eu vou vir aqui, eu vou desmarcar, porque eu gosto de trabalhar assim, dele ficar criando novas conversas.
[20:16 - 20:19] Me ajuda até na parte de relatório, na parte de métrica, tá bom?
[20:19 - 20:25] Mas, de novo, você vai conversar, não é um padrão que você vai abraçar, vai ficar a vida inteira.
[20:25 - 20:28] Isso aí, quem vai falar para você é o cliente, tá?
[20:28 - 20:31] O cliente vai te dar a ideia de como que ele gostaria que fosse.
[20:32 - 20:34] Ah, Luiz, eu vou dar um exemplo para vocês, pessoal.
[20:34 - 20:38] Aqui, quando você conversa com uma nova pessoa, eu estou aqui negociando um aparelho aqui.
[20:38 - 20:41] E, de ontem para hoje, eles fecharam a conversa.
[20:42 - 20:46] Porque eu conversei com o cara hoje, eu peguei a conversa hoje e já era outra história.
[20:46 - 20:48] Já não dá nem lembrar o que estava vendendo para mim.
[20:49 - 20:52] Então, nesse caso aqui, pessoal, de você reabrir a conversa, é interessante,
[20:52 - 20:58] porque se o seu cliente vende algo, ou se é um atendimento de várias interações,
[20:59 - 21:00] então é legal reabrir.
[21:00 - 21:04] Porque assim que a pessoa, a semana que vem, a hora que a pessoa fala de novo com você,
[21:04 - 21:08] ela vai reabrir o cara anterior, o atendente lá, o seu atendente,
[21:08 - 21:10] ele vai conseguir ver todo o histórico ali.
[21:11 - 21:14] Se eu venho aqui e desmarco, eu fechei hoje a conversa.
[21:14 - 21:16] Semana que vem a pessoa me chama de novo, vem zerado.
[21:17 - 21:18] É uma nova conversa.
[21:18 - 21:22] Vai estar lá no histórico dela, mas eu tenho que abrir o perfil dela, olhar o histórico dela.
[21:22 - 21:26] Então, é importante que vocês conversem isso com o cliente.
[21:26 - 21:28] A melhor maneira de implementar isso daqui, tá?
[21:30 - 21:33] Pessoal, importar contato e importar mensagem.
[21:33 - 21:37] Como eu já escaneei o QR Code, então não vai se aplicar, tá gente?
[21:38 - 21:38] O que é isso daqui?
[21:39 - 21:39] Vou ler para vocês.
[21:40 - 21:43] Primeiro configura tudo, depois escaneia, tá gente?
[21:43 - 21:46] Então, se eu marcar essas duas opções aqui, por exemplo,
[21:46 - 21:49] e aí sim eu fosse escanear o meu QR Code,
[21:50 - 21:53] ele já ia vir para mim, ele já ia importar contato e mensagem.
[21:54 - 21:56] Eu particularmente não gosto também.
[21:56 - 21:57] Eu acho que o que está no aparelho, ele deixa no aparelho lá,
[21:58 - 22:01] mas eu sei que também é uma coisa que você vai conversar com o seu cliente,
[22:01 - 22:04] você vai acertar com o cliente,
[22:04 - 22:07] para poder ele definir se ele quer que importe pelo menos os contatos.
[22:08 - 22:09] Gente, é uma maneira que você tem.
[22:09 - 22:10] Eu não gosto por causa de métrica,
[22:11 - 22:13] porque eu gosto de ter as conversinhas certinho ali.
[22:13 - 22:15] A partir do dia que eu comecei o projeto,
[22:15 - 22:18] é a partir daquele dia que eu vou conseguir considerar as métricas.
[22:18 - 22:20] Então, eu particularmente começo zerado
[22:20 - 22:25] e eu vou preenchendo até para depois eu poder defender o meu trabalho, né pessoal?
[22:25 - 22:26] Eu poder puxar sardinha para o meu lado,
[22:27 - 22:29] é mais fácil que já, ó, não tinha ninguém.
[22:29 - 22:32] Agora, esse mês atendemos 100 pessoas.
[22:32 - 22:36] Se eu importar, bagunça um pouquinho ali o meu histórico, né?
[22:36 - 22:39] Então, fica totalmente a seu critério
[22:39 - 22:41] e conversa com o cliente, se o cliente quer importar.
[22:41 - 22:43] Lembrando, pessoal, que tem que marcar isso daqui
[22:43 - 22:45] antes de escanear o QR Code, tá?
[22:45 - 22:47] E por fim, pessoal, nós temos aqui
[22:47 - 22:49] esse Ignorar GID.
[22:50 - 22:51] É um nome estranho, pessoal,
[22:51 - 22:54] mas GID é o identificador de um contato no WhatsApp.
[22:54 - 22:58] É o número da pessoa, arroba s.whatsapp.net.
[22:59 - 23:05] Se for grupo, pessoal, é o ID do grupo, arroba g.whatsapp.net.
[23:05 - 23:07] Então, qual que é a ideia aqui?
[23:07 - 23:11] Vamos imaginar uma situação que nesse meu número de telefone aqui, pessoal,
[23:11 - 23:14] aqui nesse telefone, eu uso mais para trabalhar.
[23:15 - 23:19] Mas eu tenho aqui, pessoal, a minha mãe, a minha irmã, a minha esposa.
[23:20 - 23:24] Então, eu queria que esses números não aparecessem no chat útil.
[23:24 - 23:27] Então, eu vou vir aqui e eu vou adicionar, tá?
[23:27 - 23:29] Eu vou adicionar, por exemplo, assim, ó.
[23:30 - 23:32] 12-992...
[23:32 - 23:33] Como é que está ali?
[23:34 - 23:43] 12-992-4422-86 arroba s.whatsapp.net.
[23:44 - 23:44] Olha lá.
[23:44 - 23:47] Então, esse aí é o meu outro número pessoal aqui, ó.
[23:47 - 23:49] Tem que pôr o 5-5 antes, tá, gente?
[23:49 - 23:50] É 5-5, 12, tá?
[23:51 - 23:56] Então, assim, você pode vir aqui e cadastrar os números que você quer que não apareçam no chat útil.
[23:57 - 23:58] Vai ficar no meu aparelho.
[23:58 - 24:00] Eu vou poder conversar normal com a pessoa do meu aparelho,
[24:00 - 24:03] mas no chat útil não vai aparecer, tá?
[24:03 - 24:04] Então, é uma questão de privacidade
[24:04 - 24:09] ou aqueles números que você realmente não quer que o atendimento veja, tudo, tá?
[24:09 - 24:12] Então, é um ponto muito legal, super fácil de fazer, né?
[24:12 - 24:14] Isso aqui é um negócio super legal de fazer, tá?
[24:14 - 24:18] De você poder não trazer aqui para a ferramenta algo que você não queira, tá?
[24:19 - 24:21] Assim que eu clicar no salvar,
[24:21 - 24:25] ele já vai salvar para a minha configuração aqui do chat útil
[24:25 - 24:29] e já vai aparecer para mim aqui a minha caixa de entrada.
[24:29 - 24:31] Está aqui a minha caixa pessoal.
[24:31 - 24:34] Então, aquele nome que eu usei lá, ele vai aparecer aqui para mim.
[24:35 - 24:38] E como eu já estou conectado, ele me enviou uma mensagem, pessoal,
[24:38 - 24:39] que eu já estou conectado.
[24:39 - 24:41] Se eu não estivesse conectado,
[24:42 - 24:44] ia começar a aparecer para mim aqui um montão de QR Code,
[24:44 - 24:46] o que é legal também, tá, gente?
[24:46 - 24:47] Então, isso aqui é muito importante.
[24:48 - 24:51] Tanto faz se você tem uma Evolution rodando
[24:51 - 24:52] ou se você está querendo uma Evolution nova,
[24:53 - 24:57] o chat útil vai entender que essa instância já está funcionando,
[24:57 - 24:59] tudo bonitinho, tudo certinho,
[24:59 - 25:03] ele avisa, ó, instância pessoal já está conectada, beleza.
[25:04 - 25:07] Se não, ia começar a pingar um montão de QR Code,
[25:07 - 25:10] aí é até mais fácil para você e para o cliente
[25:10 - 25:14] poder vir aqui e achar e escanear esse QR Code aí, tá, gente?
[25:14 - 25:17] Então, muito bem feito, é muito bem alinhadinho aqui
[25:17 - 25:20] essa questão da Evolution com o chat útil.
[25:21 - 25:22] E aqui, pessoal, está pronto.
[25:22 - 25:26] O Chatwood está pronto para você poder utilizar com a Evolution.

---

## 📄 Transcrição Integral Contínua

Pessoal, então aqui eu vou configurar a conexão entre o Chatwooch e a Evolution, então essa configuração hoje, hoje em dia, ela é muito fácil de fazer, muito filhazinho, nossa, o David fez um trabalho muito bom.
Antigamente, pessoal, quando não tinha Evolution ainda, a gente usava um conector, se vocês lembram do conector que tinha do CodeChat, a gente instalava o CodeChat, instalava um conector que enviava para o Chatwooch.
dava problema demais, assim, demais mesmo, né? Depois a Evolution veio com a ideia de não ter mais conectores, ficar dentro dela essa própria configuração.
Mas eu queria que vocês fizessem com bastante atenção, pessoal, porque tem alguns truquezinhos ali que pega 90%, tem um botão ali que pega 90% da galera.
Então eu quero fazer com calma com vocês, assiste esse vídeo com calma, tá, gente? Para que fique bem prático para vocês.
Então, eu vou criar uma instância, eu vou fazer do zero para pegar quem caiu de paraquedas nessa aula e não tem nem a instância conectada ainda, tá?
Então eu vou vir aqui, eu vou criar uma instância.
E aí, pessoal, você vai ter que ter um aparelho para você poder conectar.
A dica que eu dou para vocês, e eu dei essa dica no curso anterior aqui da Evolution, é o seguinte, coloca o nome da instância, o nome, a função do aparelho.
Então, no meu caso aqui, por exemplo, é um aparelho pessoal meu, tá?
Então eu vou vir aqui, eu vou chamar de pessoal.
Ah, Luiz, eu vou ter o atendimento, eu vou ter o financeiro, eu vou ter o suporte, nomes maravilhosos para você poder colocar aqui.
Luiz, posso pôr o número?
Pode até pôr o número, acho que seria legal também colocar o número.
Dependendo de quem vai utilizar ali, o importante é que a pessoa identifique com qual número ela está falando.
Imagina um chat útil, pessoal, que eu tenho ali 10 pessoas conectadas nele, 10 pessoas usando ele, com 5 números diferentes.
O nome vai ser o que vai fazer a pessoa entender aonde que ela está ali, né?
Então chama o financeiro de financeiro, chama o atendimento de atendimento, chama o suporte de suporte, fica mais fácil para vocês, tá?
No meu caso aqui é o número pessoal mesmo, que você pode vir aqui e colocar.
Aqui, pessoal, a gente vai usar o canal Bales.
Lembrando que na Evolution 2, você pode utilizar o Bales.
O Bales, ele vai escanear um QR Code e nesse QR Code eu vou colocar aqui, ele vai enviar a mensagem através do meu WhatsApp.
Eu também posso conectar a API oficial e aqui vem a primeira dica para vocês, que é o primeiro, vamos dizer assim, a primeira pegadinha.
Luiz, o chat útil não tem API oficial?
Tem, pessoal. Então, você pode muito bem conectar o chat útil diretamente na API oficial, só que você perde todos os benefícios da Evolution.
Então, por mais que tenha essa conexão direta, eu ainda prefiro que passe pela Evolution para poder usar IA, para poder pegar os webhooks, para poder fazer tudo.
Então, eu acho que fica muito mais fácil para vocês, até mesmo numa situação de usar API oficial, que vocês usem pela Evolution, tá, gente?
Mudar a cabeça. Evolution não é mais API não oficial.
Evolution é API não oficial, é API oficial também, tá?
Então, eu vou usar aqui o Bales. Esse token, pessoal, é o token da minha instância.
Então, vocês viram já no curso que a gente cria lá um token global que gerencia tudo.
Esse token gerencia, exclusivamente, somente esse número aqui, tá?
Então, eu vou vir aqui, eu vou salvar, ele vai criar para mim essa instância.
Eu vou clicar aqui nessa engrenagem e eu vou gerar o QR Code.
Pode ver, pessoal, que tá bem na tela aqui, ó, bem fácil aqui, ó.
Eu vou abrir aqui meu celular para vocês verem.
Eu vou escanear aqui o QR Code.
Deixa eu só escanear aqui.
Hoje o WhatsApp do iPhone tá de mal comigo hoje.
Aqui, ó, ele fica carregando, não abre, ó.
Aí vocês vão vir aqui nas conexões e eu vou conectar ele como se fosse qualquer outro dispositivo na sua conta.
Então, eu vou gerar aqui o QR Code.
De preferência, pessoal, já deixa o dispositivo pronto para poder escanear.
Então, o meu aqui, ó, já está escaneando.
Eu falei com vocês no curso, né, que o ideal seria vocês colocarem primeiro configurar tudo e depois escanear, tá?
Então, fica a seu critério.
Luiz, eu prefiro escanear primeiro e depois configurar.
Eu prefiro primeiro configurar e depois escanear.
Fica a seu critério.
Eu, particularmente, gosto de configurar primeiro tudo e depois escanear.
Mas por uma questão, pessoal, de processo, de procedimento, né?
A gente tem que ter um pouco de procedimento.
Deixa eu só mostrar uma coisa para vocês aqui como é que fica, que é uma dúvida que a galera tem, que é o seguinte, ó.
Quando vocês forem acompanhar aqui o seu WhatsApp, ele vai ficar assim, ó.
Então, eu coloquei o nome de ChatWoot na minha conexão, né?
Então, vai ficar ali como ChatWoot.
Eu também tenho aqui um PC e um Mac conectado nesse número.
Então, você pode colocar, né?
A vantagem de usar o Business é que eu posto até três dispositivos.
Se você tiver um dia bom aí, com um pouco mais de boa vontade, né?
Dependendo do cliente também, pessoal, você pode conectar até mais.
Até mais itens aqui, ó.
Você vai fazer uma das assinaturas aí do WhatsApp para que vocês possam conectar ainda mais números nele, né?
Então, é a maneira que vocês têm de fazer a conexão.
Então, pode ver, pessoal, que já está conectado aqui em cima, mostrou que está conectado,
carregou minha fotinha, tudo certinho ali, tá, gente?
Então, bem simples e bem fácil de fazer.
Então, quem que vocês já passaram pelo curso, já expliquei para vocês aqui as opções que vocês podem marcar aqui.
Uma que é importante, pessoal, que eu acho que você tem que cogitar na hora de você poder configurar o ChatWoot,
é você ignorar grupo.
Por quê?
Porque a Evolution, ela vai dar um suporte para você poder gerenciar os grupos pelo ChatWoot também.
Então, ele vai criar uma conversa e naquela conversa ele vai criar várias mensagens das pessoas que escreveram no grupo.
Então, fica legal.
É uma maneira até legal de você poder gerenciar remotamente aí os seus grupos, né?
Mas, Luiz, eu não vou usar grupo, ou pior, pessoal, que é o meu caso aqui, né?
Nesse meu outro aparelho aqui, eu faço parte dos grupos do Clouderir, do meu amigo Clouderir lá.
Então, tem 200 grupos, 2, 3 mil mensagens por dia.
Aí, nesse caso, eu prefiro ignorar grupo.
Então, é uma opção interessante aí de você marcar.
Não vai gerenciar grupo pelo ChatWoot, pessoal.
Vem aqui e marca essa opção aqui.
Até por questão de privacidade também.
Às vezes, tem um grupo da família ali, que você não quer que apareça, tá?
Então, acho que é um ponto importante.
Só apertar salvar aqui, ó.
Já está funcionando, tá, gente?
O que eu falei para vocês.
Quer configurar antes?
É só uma questão de trabalho mesmo, de procedimento ali, para você poder configurar.
Mas, depois que você conectou, ou caso, você já tem uma Evolution funcionando, já tem uma instância conectada,
não precisa mexer nada, pessoal.
Na versão 2, eu não preciso mais ficar reiniciando a instância,
eu não preciso mais ficar conectando e desconectando.
Está muito bem feito, está muito bem arrumado isso daqui, tá?
Então, conectou, pessoal?
Sempre pergunte com o cliente, converse com o cliente.
Põe lá no seu projeto.
Vamos gerenciar grupos ou não vamos gerenciar grupos, tá, gente?
Fica aí a seu critério, tá?
E agora que eu já tenho aqui, então, o meu número conectado,
eu vou vir aqui nesse menu com integrações e eu vou escolher aqui ChatWood.
E o legal, pessoal, é que assim, o Davidson colocou todas as opções do ChatWood numa única tela,
para não ter confusão, né?
Isso aqui ficou muito bom, muito bom mesmo, tá, gente?
Primeiro ponto, pessoal, aqui, ó, é você habilitar ou desabilitar a integração.
Tá, então eu estou habilitando a integração.
Então, não adianta você preencher tudo e não marcar essa opçãozinha em cima.
Ela tem que estar habilitada para poder funcionar.
Olha só, pessoal, eu vou pôr aqui no modo branco para ficar mais fácil de vocês enxergarem aqui os campos, tá?
Eu acho que no Dark Mode, aí na máquina de vocês, fica legal.
É que o Dark Mode, ele é muito preto, então não dá muito contraste, né?
Assim vai ficar um pouco mais fácil.
Vocês me perdoem só da tela branca aqui, tá, gente?
Eu não gosto da tela branca, dá um choque na cara da gente.
Ainda mais vocês que ficam assistindo o curso madrugada aí.
Mas é assim.
Pessoal, o URL do ChatWood.
Então, eu tenho aqui o meu ChatWood.
Eu vou colocar o endereço dele, pessoal.
Então, é literalmente o URL dele.
Sem barrinha no final.
Luiz, pode ter barrinha no final?
Evita, pessoal.
Eu já vi vários problemas nisso daí.
Lá na Evolution, ele trata, mas mesmo assim, vamos pegar a mania de não usar a barrinha no final, tá, gente?
Então, coloquei aqui o endereço do meu ChatWood.
Ele pergunta, pessoal, o ID da conta.
Então, com muita calma, com todo cuidado do mundo, você vai clicar aqui nessa engrenagem,
configurações, e vai aparecer aqui para vocês, ó, ID da conta.
Aqui, ó.
É só você clicar nesse copiar aqui, ó.
Geralmente, pessoal, vai ser o número 1.
Mas, de acordo com as contas que você cria no ChatWood, esse ID vai aumentando, tá?
Então, é só você copiar o ID que está aqui.
Se for 1, se for 2, se for 3, tá bom?
Então, o meu caso aqui, ó, é a conta 1, tá bom?
E eu tenho que colocar um token.
Esse token, pessoal, é esse token aqui, ó.
Eu vou vir aqui na minha fotinha.
Eu vou clicar em configurações do perfil.
Eu vou descer aqui essa tela.
Lá no finalzinho da tela, pessoal, ó, token de acesso.
Eu vou clicar em copiar.
Ele vai copiar esse token para mim.
E eu vou colar o token aqui.
Só isso, pessoal.
Super simples, super fácil de fazer.
Isso daqui é obrigatório.
O endereço, o ID da conta e o token, tá, gente?
Agora, daqui para baixo, a gente tem que conversar bastante aqui e eu quero muita atenção de vocês, tá, gente?
A primeira opção que você vai ter aqui, pessoal, e que já começa já com a polêmica, é a questão de assinar mensagens.
O que quer dizer isso daí, pessoal?
Lá no chat útil, vamos supor que estou eu e a Sara atendendo você.
Então, eu tenho o meu usuário Luiz, a Sara tem o usuário Sara.
E você está falando com a gente no mesmo número.
Quando eu mandar a mensagem para você, vai colocar na mensagem que você vai receber, vai aparecer assim.
Luiz, dois pontos.
Ele vai quebrar a linha e vai colocar a mensagem que eu escrevi.
Quando a Sara escrever para você, vai aparecer Sara, dois pontos e a mensagem que a Sara escreveu.
Pessoal, isso não é o comum do WhatsApp.
Muita gente não gosta disso.
Inclusive, a gente conversou naquela aula sobre como evitar banimento do WhatsApp.
Uma das teorias é que aquilo ali é facilmente detectável, tá gente?
Então, acho que é interessante você pensar nisso, conversar com o cliente, verificar se realmente precisa disso daqui.
Eu já vi usar isso daqui em médico, já vi usar isso aqui no suporte da minha internet, que eu uso aqui na minha internet.
Também tem isso daí.
Uma loja aqui que eu estou conversando para comprar eletrônico, eles também fazem assim.
Então, é o único número, só que pessoas diferentes falam comigo.
Então, fica bem claro que são pessoas diferentes.
E aí você trabalha da maneira mais adequada.
O legal, pessoal, é que é opcional.
Então, você tem um recurso.
Luiz, não quero.
Eu, particularmente, gosto de tirar isso daqui.
Eu acho legal esse recurso, mas para o meu caso, eu não gosto.
Entendeu?
Por que, pessoal?
Porque vai de como você quer se apresentar para o cliente.
Então, vamos pensar assim.
Vamos fazer uma situação...
Vamos pegar o caso da PromovWeb mesmo.
Você fala com a PromovWeb.
Então, na PromovWeb nós temos eu, a Sara e a Grades para responder você.
Ou o Rodrigo.
Então, nós fomos em quatro.
Quando você fala com o número, você está falando com a empresa.
Então, a gente impersona a pessoa.
Então, a empresa passa a assumir o papel da pessoa ali.
Então, tanto faz se é a Grades, se é o Luiz, se é a Sara que está falando com você.
Agora, isso é bom porque você mantém a comunicação com a empresa e não com as pessoas.
Por que, pessoal?
Tem diversas situações que, às vezes, a pessoa se identifica com uma outra pessoa e ela só quer que aquela lá atenda ela.
E isso vai prejudicando o seu suporte, vai prejudicando o seu atendimento.
Pode virar um problema para você.
Então, o legal de você ir impersonado e você falar assim.
Não, você vai falar com esse número aqui.
O número é PromovWeb.
Independente de quem está ali atrás respondendo a mensagem para você.
Quando eu assinar a mensagem, eu não tenho isso.
Então, quando eu assinar a mensagem e a Sara responder, vai marcar lá que foi a Sara que respondeu.
Quando a Grades responder, vai marcar que foi a Grades que respondeu.
Então, tudo isso aqui, pessoal, é você negociar com o cliente e ver a melhor opção.
Ver se se encaixa isso na estratégia de atendimento dele, tá, gente?
Então, é um ponto importante aí para vocês terem em mente, tá?
Pessoal, quando a gente for criar aqui a conexão,
a Evolution vai criar para mim uma caixa de entrada automaticamente no chat útil, tá?
E aqui, ela vai criar um usuário chamado Evolution API com o logo da Evolution API, tá?
Luiz, eu não quero, eu quero fazer um white label.
Eu não quero que apareça para o meu cliente que é a Evolution API.
Ótimo, pessoal.
É só você vir aqui e colocar um nome.
Então, não vai ser mais Evolution, não vai ser mais QR Code lá para você.
A organização e a URL de uma imagem que vai ser o logo.
Então, você preenchendo aqui o nome da sua empresa.
Põe o nome da sua empresa aqui e aqui.
Geralmente, o pessoal usa um conectar QR Code.
Você põe um nome desse assim, sabe?
Porque daí você pode usar esse número para poder escanear o seu QR Code.
Então, é a maneira que você tem de facilitar até um pouco para o usuário, tá?
E aqui você pode pôr a URL de uma imagem que ele vai usar para ficar como foto do perfil,
que pode muito bem ser o logo da sua empresa também, tá?
Ou você pode até colocar um íconezinho de um QR Code também,
que fica até mais fácil para o usuário poder, o brasileiro médio,
conseguir chegar ali e enxergar, né?
Ah, esse aqui é o usuário do QR Code, sim.
Como que eu acho, Luiz?
Olha, tem o nome QR Code e a foto dele também é o QR Code.
Esse daí é o cara do QR Code.
Então, assim, até para ajudar você nesse processo, pessoal, fica mais fácil, tá?
O cliente, pessoal, ele vai ter dúvida.
Por mais que você coloque uma setinha assim, ó, ele pergunta,
é naquela seta ali que eu vou, assim, é a única seta que tem aquela.
Então, a gente tem que pensar um pouquinho nisso e vocês podem customizar.
Tá muito customizável isso daqui, pessoal, tá muito bom mesmo isso daqui.
Aqui, pessoal, também preciso da atenção de vocês nessa questão da conversa,
de como que eu vou receber a mensagem.
E aqui o Davidson foi matador na maneira como recebe.
A primeira opção é a maior pegadinha de todos os tempos,
se eu pudesse listar, assim, ó, o top 10.
Esse daqui seria o número 1, pessoal.
Top 10 pegadinhas.
Conversação pendente.
Por quê, pessoal?
Daqui a pouquinho vocês vão ver como é que eu vou receber uma mensagem ali.
Mas aqui no Chatbot, quando você vai na sua caixa de mensagem, ela não aparece aqui, ela não aparece aqui, ela não aparece aqui.
Eu tenho que vir aqui e filtrar para mostrar as pendentes.
Internamente, pessoal, o Chatbot criou uma mensagem pendente para poder você utilizar o que ele chama de agente bot.
Qual que é a ideia do Chatbot?
A pessoa fala um oi para você, o atendente não vê.
Passa pelo Chatbot.
O Chatbot vai tentar filtrar essa conversa, verificar o que é, se ele pode responder automaticamente isso daí.
Se ele não conseguir, aí sim ele atribui essa mensagem, essa conversa para alguém.
Para quê, pessoal?
Para desafogar um pouco o atendimento.
Imagina uma empresa grande, é o dia inteiro a gente chamando para as coisas mais banais possíveis.
Então, às vezes o IA resolve.
Eu vou usar o ser humano ali só para o ser humano realmente resolver uma coisa mais complexa, né?
Então, eu tenho essa pendente, essa conversa pendente.
O problema, pessoal, é que tem gente que tem mania de vir aqui, vai ficar marcando tudo.
Pessoal, tem que usar a cabeça, né?
Tem que pensar assim, ó, eu vou marcar por quê?
E o que acontece?
Acontece o clássico.
Olha no suporte, olha nos grupos.
É o clássico, pessoal.
O meu Chatbot não está gerando QR Code.
O meu Chatbot não está recebendo mensagem.
Eu mandei um oi para o Chatbot e não recebeu no Chatbot.
Você vai olhar, está tudo certo.
Adivinha o que é?
O Marvado vem aqui, marcou para começar a conversa como pendente.
Não aparece a conversa na interface dele.
Então, pessoal, isso aqui é para situação muito, muito, muito, muito, muito, mas muito específica mesmo, tá, gente?
Por padrão, deixa desabilitado, tá?
Deixa desabilitado.
Então, é uma pegadinha.
Isso aqui atrapalha.
Você fica bravo, você fica nervoso, você fica irritado.
A instalação não funciona, o curso não é bom, o stack está com problema.
Na verdade, você não recebeu lá o seu QR Code.
Não recebeu lá a sua mensagem só porque você marcou ele.
Porque você quis marcar tudo, habilitar tudo e não sabe nem o que está habilitando.
Agora você sabe, né?
Que eu expliquei, mas vai habilitando tudo.
E aí, quando você olha, está lá, o negócio não está funcionando mesmo, né?
Você marcou o negócio.
Você marcou para ocultar, então ela não vai aparecer.
Então, pessoal, ó, desabilitado isso daqui, tá, gente?
Esse daqui, pessoal, reabrir conversa também é muito bom.
Pelo seguinte, no chat útil, você vai recebendo conversa e dependendo como a empresa trabalha,
e você vai ter que conversar com o seu cliente para ver como é que o seu cliente trabalha,
você pode trabalhar da seguinte forma.
Luiz, cada conversa, cada novo início de conversa, eu vou considerar que é um ticket novo.
É uma abordagem nova.
Então, eu vou lá e finalizo aquela conversa ali.
Ótimo.
Eu gosto de trabalhar assim, tá?
Então, a pessoa me chamou, ele cria uma conversa, eu vou conversar com ela ali.
Assim que eu resolver o problema dela, eu vou lá e finalizo a conversa.
Não tem mais conversa para mim.
Se ela quiser, ela me chama de novo e aí ele vai abrir uma nova conversa.
Isso, pessoal, é o padrão da maioria dos sistemas de chat.
Só que existe uma segunda abordagem, que também é muito popular, de você utilizar a famosa tripa.
O que é a famosa tripa, pessoal?
É quando a pessoa te chamar e você resolver lá a conversa,
quando ela vir falar de novo com você, ele não vai criar uma nova conversa do zero.
Ele vai pegar aquela anterior, vai reabrir e você vai continuar aquela conversa.
Então, eu não vou ter uma nova conversa sempre que a pessoa me chamar.
Eu vou sempre reaproveitar a conversa atual dela.
Pessoal, qual que é a vantagem de um e de outro?
Eu gosto de criar uma nova conversa porque eu acho que fica mais organizado.
Eu sei se tem uma conversa ali, se ela está ali, é porque está pendente.
Se ela não está ali, é porque eu já resolvi.
Quando eu uso reabrir, fica um pouco complicado porque eu não vou ficar criando conversa da hora.
Ele vai estar sempre ali.
Tem gente, pessoal, que fica o dia inteiro no suporte.
O cara dá um passo, não está no suporte.
Então, vai estar sempre aquele cara ali.
Então, é mais um item para você sentar com o seu cliente e conversar.
Cliente, você quer que sempre que um assunto seja resolvido, ele foi finalizado,
quando o cliente buscar de novo, ele crie uma nova conversa?
Ou você quer que mantenha o histórico?
Mantenha toda vez que o cliente chamar e eu fechar, ele vai ficar reabrindo.
Então, da maneira assim, dentro do chat útil, é como se fosse uma conversa só.
Pessoal, é questão de conversar.
Não tem certo, não tem errado, não tem melhor, não tem pior.
É a maneira como a empresa funciona, tá, gente?
Então, isso aqui é um ponto importante.
O padrão do chat útil, o padrão da Evolution, é reabrir conversa, tá?
Eu vou vir aqui, eu vou desmarcar, porque eu gosto de trabalhar assim, dele ficar criando novas conversas.
Me ajuda até na parte de relatório, na parte de métrica, tá bom?
Mas, de novo, você vai conversar, não é um padrão que você vai abraçar, vai ficar a vida inteira.
Isso aí, quem vai falar para você é o cliente, tá?
O cliente vai te dar a ideia de como que ele gostaria que fosse.
Ah, Luiz, eu vou dar um exemplo para vocês, pessoal.
Aqui, quando você conversa com uma nova pessoa, eu estou aqui negociando um aparelho aqui.
E, de ontem para hoje, eles fecharam a conversa.
Porque eu conversei com o cara hoje, eu peguei a conversa hoje e já era outra história.
Já não dá nem lembrar o que estava vendendo para mim.
Então, nesse caso aqui, pessoal, de você reabrir a conversa, é interessante,
porque se o seu cliente vende algo, ou se é um atendimento de várias interações,
então é legal reabrir.
Porque assim que a pessoa, a semana que vem, a hora que a pessoa fala de novo com você,
ela vai reabrir o cara anterior, o atendente lá, o seu atendente,
ele vai conseguir ver todo o histórico ali.
Se eu venho aqui e desmarco, eu fechei hoje a conversa.
Semana que vem a pessoa me chama de novo, vem zerado.
É uma nova conversa.
Vai estar lá no histórico dela, mas eu tenho que abrir o perfil dela, olhar o histórico dela.
Então, é importante que vocês conversem isso com o cliente.
A melhor maneira de implementar isso daqui, tá?
Pessoal, importar contato e importar mensagem.
Como eu já escaneei o QR Code, então não vai se aplicar, tá gente?
O que é isso daqui?
Vou ler para vocês.
Primeiro configura tudo, depois escaneia, tá gente?
Então, se eu marcar essas duas opções aqui, por exemplo,
e aí sim eu fosse escanear o meu QR Code,
ele já ia vir para mim, ele já ia importar contato e mensagem.
Eu particularmente não gosto também.
Eu acho que o que está no aparelho, ele deixa no aparelho lá,
mas eu sei que também é uma coisa que você vai conversar com o seu cliente,
você vai acertar com o cliente,
para poder ele definir se ele quer que importe pelo menos os contatos.
Gente, é uma maneira que você tem.
Eu não gosto por causa de métrica,
porque eu gosto de ter as conversinhas certinho ali.
A partir do dia que eu comecei o projeto,
é a partir daquele dia que eu vou conseguir considerar as métricas.
Então, eu particularmente começo zerado
e eu vou preenchendo até para depois eu poder defender o meu trabalho, né pessoal?
Eu poder puxar sardinha para o meu lado,
é mais fácil que já, ó, não tinha ninguém.
Agora, esse mês atendemos 100 pessoas.
Se eu importar, bagunça um pouquinho ali o meu histórico, né?
Então, fica totalmente a seu critério
e conversa com o cliente, se o cliente quer importar.
Lembrando, pessoal, que tem que marcar isso daqui
antes de escanear o QR Code, tá?
E por fim, pessoal, nós temos aqui
esse Ignorar GID.
É um nome estranho, pessoal,
mas GID é o identificador de um contato no WhatsApp.
É o número da pessoa, arroba s.whatsapp.net.
Se for grupo, pessoal, é o ID do grupo, arroba g.whatsapp.net.
Então, qual que é a ideia aqui?
Vamos imaginar uma situação que nesse meu número de telefone aqui, pessoal,
aqui nesse telefone, eu uso mais para trabalhar.
Mas eu tenho aqui, pessoal, a minha mãe, a minha irmã, a minha esposa.
Então, eu queria que esses números não aparecessem no chat útil.
Então, eu vou vir aqui e eu vou adicionar, tá?
Eu vou adicionar, por exemplo, assim, ó.
12-992...
Como é que está ali?
12-992-4422-86 arroba s.whatsapp.net.
Olha lá.
Então, esse aí é o meu outro número pessoal aqui, ó.
Tem que pôr o 5-5 antes, tá, gente?
É 5-5, 12, tá?
Então, assim, você pode vir aqui e cadastrar os números que você quer que não apareçam no chat útil.
Vai ficar no meu aparelho.
Eu vou poder conversar normal com a pessoa do meu aparelho,
mas no chat útil não vai aparecer, tá?
Então, é uma questão de privacidade
ou aqueles números que você realmente não quer que o atendimento veja, tudo, tá?
Então, é um ponto muito legal, super fácil de fazer, né?
Isso aqui é um negócio super legal de fazer, tá?
De você poder não trazer aqui para a ferramenta algo que você não queira, tá?
Assim que eu clicar no salvar,
ele já vai salvar para a minha configuração aqui do chat útil
e já vai aparecer para mim aqui a minha caixa de entrada.
Está aqui a minha caixa pessoal.
Então, aquele nome que eu usei lá, ele vai aparecer aqui para mim.
E como eu já estou conectado, ele me enviou uma mensagem, pessoal,
que eu já estou conectado.
Se eu não estivesse conectado,
ia começar a aparecer para mim aqui um montão de QR Code,
o que é legal também, tá, gente?
Então, isso aqui é muito importante.
Tanto faz se você tem uma Evolution rodando
ou se você está querendo uma Evolution nova,
o chat útil vai entender que essa instância já está funcionando,
tudo bonitinho, tudo certinho,
ele avisa, ó, instância pessoal já está conectada, beleza.
Se não, ia começar a pingar um montão de QR Code,
aí é até mais fácil para você e para o cliente
poder vir aqui e achar e escanear esse QR Code aí, tá, gente?
Então, muito bem feito, é muito bem alinhadinho aqui
essa questão da Evolution com o chat útil.
E aqui, pessoal, está pronto.
O Chatwood está pronto para você poder utilizar com a Evolution.
