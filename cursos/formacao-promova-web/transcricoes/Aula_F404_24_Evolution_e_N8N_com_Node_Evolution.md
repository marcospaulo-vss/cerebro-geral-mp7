---
tipo: transcricao-aula
curso: Formação - Promova Web
especialista: Luiz Eduardo Oliveira Fonseca (Promovaweb)
modulo: "04. Automação WhatsApp"
submodulo: ""
tag: "#F404"
message_id: 406
tamanho_mb: 426.65
atualizado: 2026-10-19
---

# #F404 24. Evolution e N8N com Node Evolution

- **Curso:** [[cursos/formacao-promova-web/CURSO|Formação - Promova Web (Luiz Eduardo Fonseca)]]
- **Módulo:** `04. Automação WhatsApp`
- **Tamanho do Arquivo Original:** `426.65 MB`
- **Cérebro de Referência:** [[cerebros_referencias/Luiz_Eduardo_Promovaweb/PERFIL_E_FRAMEWORKS|Dossiê Promovaweb]]
- **Voltar ao Índice:** [[cursos/formacao-promova-web/00_INDICE_FORMACAO_PROMOVA_WEB|Índice de Aulas]]

---

## ⏱️ Transcrição Detalhada com Carimbos de Tempo

[00:00 - 00:10] Pessoal, uma opção muito comum para vocês usarem aí é usar o N8N para poder fazer o envio de mensagens pela Evolution.
[00:10 - 00:19] Existem dois modos de vocês fazerem isso, tá? Eu vou mostrar para vocês os dois modos, mas nesse vídeo aqui eu vou mostrar a maneira mais simples e mais fácil.
[00:20 - 00:24] Entenda, pessoal, eu queria muito que vocês entendessem que não é uma questão de certo ou errado.
[00:25 - 00:31] Ah, Luiz, é certo ou é errado? Não é isso, tá, gente? É uma questão de tempo. Qual é o tempo que você tem?
[00:31 - 00:38] Muitos dos problemas, pessoal, que eu vejo hoje dos alunos é questão, assim, é tempo.
[00:39 - 00:43] Tem o curso de produtividade aqui, eu tenho certeza que depois que você fizer ele você vai ganhar muito mais tempo.
[00:44 - 00:51] Mas, por exemplo, na Evolution eu consigo usar o Node.htp para poder fazer disparo de mensagens.
[00:51 - 00:58] Qual que é o problema ali? É a maneira mais recomendada, mas com certeza, pessoal, com certeza.
[00:59 - 01:07] Mas você vai ter que fazer um esforcinho de ir lá e ler a documentação, ler o post, aprender a configurar aquilo ali no Node.htp.
[01:08 - 01:26] Então, pessoal, eu sei que hoje, como vocês querem uma dinâmica muito maior nas coisas, vamos dizer assim, a versão 1 de um sistema, a versão 1 de um workflow que você mandou, a versão 1 de uma campanha sua, ela vai ser feia, vai ser torta, vai ficar capenga, você vai pôr um super bonder.
[01:26 - 01:29] É assim mesmo, pessoal. Se não for assim, você não vai lançar nunca.
[01:30 - 01:35] Tá, pessoal? Então, assim, não fiquem preocupados com isso, tá? Não fiquem preocupados com isso.
[01:35 - 01:38] A versão 2, eu já não perdoo, né?
[01:38 - 01:44] Eu falo, ó, cara, eu até entendo que o cliente te ligou no domingo à tarde e falou assim, ó, Luiz, tem que pôr no ar a campanha na terça-feira.
[01:44 - 01:48] Se você der sorte, porque geralmente ele te pede na segunda mesmo.
[01:48 - 01:52] E aí eu sei que vocês não vão ter tempo, mas assim, é essa daí.
[01:53 - 01:54] A campanha tá rodando.
[01:55 - 01:58] Se você não for lá no Mexeu, aí a culpa já é sua mesmo, tá, gente?
[01:59 - 02:09] Então, vamos dizer assim, esse Node que eu vou mostrar pra vocês não é errado, não é errado, porém, ele tem as suas limitações.
[02:10 - 02:12] Limitações diversas, tá, gente?
[02:12 - 02:14] Só que é muito mais prático.
[02:15 - 02:20] Você que tá começando, Luiz, esse aqui é o primeiro curso que eu faço, acabei de chegar aqui, tô começando agora.
[02:20 - 02:23] Tô sem tempo, o brasileiro padrão, pessoal.
[02:23 - 02:25] A gente tá sem tempo mesmo, a correria.
[02:26 - 02:26] Usa esse Node aqui.
[02:27 - 02:32] Usa ele primeiro, usa ele, ele vai servir você 100%, tá?
[02:32 - 02:37] O cara que é mais arrojado, pessoal, e com o tempo você vai ficando mais à vontade com as ferramentas,
[02:37 - 02:42] você vai se acostumando mais, você vai quebrando o gelo de como é que funciona, como que usa,
[02:43 - 02:44] você precisa de mais.
[02:45 - 02:46] Aí esse cara não vai te servir.
[02:46 - 02:49] Aí sim eu recomendo que você vá pro Node HTP.
[02:49 - 02:52] Então, nesse vídeo aqui eu vou mostrar pra vocês a versão fácil.
[02:52 - 02:55] No próximo vídeo vocês vão aprender a versão padrão.
[02:56 - 02:58] Não é difícil, pessoal, é a versão padrão, tá?
[02:59 - 03:00] Então, é o seguinte, pessoal.
[03:01 - 03:06] A comunidade, o Orion, lá do setup Orion, o William, ele criou esse Node.
[03:06 - 03:08] Eu ajudei ele aqui também com algumas coisas em relação ao Node.
[03:09 - 03:17] Mas é o Node que permite que você instale no seu NATN um componente, um Node da Evolution API 2, tá?
[03:17 - 03:20] Isso aqui não roda com a versão 1 da Evolution.
[03:21 - 03:24] O que é legal aqui, pessoal, ele é totalmente open source, tá?
[03:24 - 03:29] Então, você pode vir aqui pegar ele, fazer um fork, corrigir algo que você achou de errado,
[03:29 - 03:32] melhorar algo que você não gostou, criar a sua versão.
[03:33 - 03:34] O legal do open source é isso.
[03:34 - 03:36] Ele veio aqui, ele fez a parte dele.
[03:36 - 03:37] Agora você pode vir e fazer a sua.
[03:38 - 03:42] Luiz, nossa Luiz, eu tenho várias ideias aqui que eu acabei colocando lá.
[03:43 - 03:43] Perfeito, pessoal.
[03:44 - 03:45] Então, como é que funciona?
[03:45 - 03:53] No NATN, pessoal, a partir da versão 50, 52, eu acho, a gente já pode instalar community nodes nele
[03:53 - 03:55] sem ter aquele trabalhão de customizar a imagem.
[03:56 - 04:00] Graças a Deus, é um curso que eu tirei do sistema porque eu não queria mais fazer aquilo ali.
[04:00 - 04:04] É trabalhoso, é a maneira legal, é maravilhoso.
[04:04 - 04:07] Mas eu sei que para quem está começando é uma dor de cabeça danada, né, pessoal?
[04:08 - 04:14] Então, agora eu posso vir aqui, ó, nas configurações, settings, community nodes
[04:14 - 04:19] e ele permite que eu venha aqui, ó, e coloque só o nomezinho que eu quero, pessoal.
[04:20 - 04:21] Então, qual que é o nomezinho aqui, ó?
[04:21 - 04:24] 08nNodesEvolutionAPI.
[04:25 - 04:30] Eu vou copiar esse nome, eu vou colar aqui, eu vou marcar que eu entendo os riscos.
[04:30 - 04:33] Aqui na comunidade tem um vídeo falando sobre isso, tá?
[04:33 - 04:41] Eu vou deixar para vocês também aqui na aula, esse vídeo a mais, onde eu explico mais só sobre community nodes, tá, gente?
[04:42 - 04:46] Para não ficar repetitivo aqui no vídeo, eu vou apertar aqui o botão install.
[04:47 - 04:52] Vai baixar o pacote, ele vai instalar para você esse community node aqui,
[04:52 - 04:58] E aí você vai ter uma versão muito mais fácil de usar EvolutionAPI com o NATN, tá, gente?
[04:58 - 04:58] Muito mais fácil.
[04:59 - 05:02] Então, tá lá, ó, 0.2.72.
[05:03 - 05:04] O que esse cara faz, pessoal?
[05:04 - 05:11] Se eu vir aqui em credenciais, eu vou conseguir vir aqui e criar uma credencial da EvolutionAPI.
[05:12 - 05:18] Então, se eu clicar aqui em A de credencial e perguntar aqui, ó, Evolution, opa, apertei errado.
[05:18 - 05:20] Ó o Evernote que vem na minha cabeça, ó, tanto tempo usando.
[05:22 - 05:24] Eu posso vir aqui e criar uma credencial da Evolution.
[05:24 - 05:25] Eu vou apertar continuar.
[05:26 - 05:27] O que ele pede, pessoal?
[05:27 - 05:28] Use informações.
[05:28 - 05:33] O endereço da minha Evolution e a API Key Global.
[05:33 - 05:34] Pessoal, ó.
[05:35 - 05:36] É a Global.
[05:37 - 05:38] A Global, você já sabe, né, pessoal?
[05:38 - 05:40] A Global gerencia tudo.
[05:40 - 05:42] A Global mexe com tudo.
[05:42 - 05:47] A Global faz o que quiser na sua instância e envia a mensagem de qualquer instância da sua Evolution.
[05:48 - 05:50] Então, usa ela com cuidado, tá, gente?
[05:50 - 05:51] Não pode cair nisso daqui, não, tá, gente?
[05:51 - 05:53] Leva com seriedade isso daqui.
[05:53 - 05:54] Eu vou copiar aqui.
[05:56 - 05:57] Essa é a minha chave.
[05:58 - 05:59] Eu vou dar um CTRL-C aqui.
[06:00 - 06:01] E um CTRL-V.
[06:02 - 06:05] E aqui, pessoal, eu vou copiar a minha API Key Global.
[06:06 - 06:06] Ela tá onde?
[06:07 - 06:08] Tá lá no seu stack.
[06:09 - 06:09] Tá, pessoal?
[06:09 - 06:13] Lá no seu stack tem essa API Key Global.
[06:13 - 06:15] Então, você vai abrir o seu stack e vai pegar ali.
[06:16 - 06:20] Por enquanto, pessoal, não tem suporte ainda pra API Key de instâncias, tá, gente?
[06:20 - 06:24] É um sistema que ele vai montar, mas por enquanto não tem.
[06:25 - 06:28] Então, eu vou vir aqui e eu vou achar aqui a minha API Key, ó.
[06:28 - 06:30] Essa aqui é a minha API Key Global.
[06:30 - 06:33] Eu vou vir aqui e eu vou colocar aqui, ó.
[06:34 - 06:40] E eu vou nomear como WSAPI Promova Web.
[06:41 - 06:43] Sempre nomeia as credenciais, tá, gente?
[06:43 - 06:46] Porque aquela brincadeirinha que a gente faz, né?
[06:47 - 06:47] A gente brinca e fala assim, ó.
[06:47 - 06:50] No começo, só eu e Deus sabia.
[06:50 - 06:51] Agora, só Deus sabe, né?
[06:51 - 06:53] Então, sempre nomeia.
[06:53 - 06:55] Credencial 1 não é ninguém.
[06:56 - 07:00] A WSAPI Promova Web, eu sei que é esse endereço aqui, ó.
[07:00 - 07:03] A WSAPI fica mais fácil pra vocês, tá?
[07:03 - 07:04] Então, vem aqui, ó.
[07:04 - 07:06] Colocou credencial, que bonitinho, pessoal.
[07:06 - 07:07] Fica ali, ó, arrumadinho pra vocês já.
[07:08 - 07:12] Um node da Evolution, credencial da Evolution pra vocês utilizarem.
[07:13 - 07:15] Então, eu vou montar um workflow simplão aqui, pessoal.
[07:15 - 07:19] Só pra vocês pegarem a ideia de como que funciona.
[07:19 - 07:21] Então, vamos usar aquele nosso amigo clássico, né?
[07:22 - 07:25] O Customer Data Store, né?
[07:25 - 07:26] Vamos pegar aqui o Customer Data Store.
[07:27 - 07:28] Vou pegar uma pessoa só aqui mesmo.
[07:29 - 07:33] Só pra ele poder me dar aqui um exemplozinho de uma pessoa aqui, ó.
[07:33 - 07:34] Então, vai vir aqui.
[07:35 - 07:38] E agora, pessoal, eu posso vir aqui, ó, e usar o node Evolution API.
[07:39 - 07:39] Tá?
[07:39 - 07:43] Então, eu vou usar esse node Evolution API, que me dá várias opções.
[07:44 - 07:47] Se você for olhar aqui, ó, na listagem, ó.
[07:47 - 07:49] Ó o que que ele permite fazer.
[07:49 - 07:53] Criar a instância, conectar a instância, buscar a instância, né?
[07:53 - 07:58] Listar instâncias, definir comportamento, definir presença, reiniciar a instância,
[07:59 - 08:01] desconectar a instância, apagar a instância.
[08:02 - 08:04] Luiz, eu quero montar um SaaS, cara.
[08:04 - 08:08] Eu queria que o cliente, assim que ele assinar comigo,
[08:08 - 08:10] eu já quero vir na minha Evolution aqui,
[08:10 - 08:14] eu já quero conectar uma, criar uma instância pra ele.
[08:15 - 08:15] Beleza.
[08:15 - 08:17] Pelo Nation, agora você faz isso.
[08:17 - 08:18] Super simples, super fácil.
[08:19 - 08:23] Olha lá, ó, enviar mensagem, texto, enviar imagem, vídeo, áudio, documento, enquete e status.
[08:24 - 08:28] Também tem Webhook e Habit, tá, gente?
[08:29 - 08:32] Então, fica mais fácil pra vocês, né, de vir aqui e colocar.
[08:32 - 08:34] Eu acho que é um trigger, deixa eu ver aqui.
[08:38 - 08:39] Olha lá.
[08:42 - 08:43] Não é um trigger, não.
[08:43 - 08:44] Ele é um...
[08:44 - 08:44] Ele é uma mensagem normal.
[08:45 - 08:47] Acho que é pra configurar o Habit e configurar.
[08:47 - 08:48] Webhook.
[08:48 - 08:53] E configurar Proxy, configurar Bot, configurar Siteworks, Typebot.
[08:53 - 08:59] Ou seja, pessoal, com esse Node aqui, você consegue fazer todo um processo de automação,
[08:59 - 09:03] de configuração de Evolution, configuração de instâncias,
[09:04 - 09:07] pra quem quer montar um trabalho mais automatizado em cima disso.
[09:07 - 09:13] Mas, além disso, pessoal, no uso do dia a dia, você envia mensagem, envia imagem, envia um áudio.
[09:13 - 09:14] Fica legal.
[09:14 - 09:17] Então, simplifica muito o trabalho.
[09:17 - 09:20] Então, de novo, pessoal, não entendam que isso daqui é errado.
[09:21 - 09:23] Não é isso, não é isso mesmo, tá, gente?
[09:23 - 09:26] Isso aqui é um baita de uma produtividade que vocês vão ter, tá?
[09:26 - 09:28] É um baita de um atalho que vocês vão pegar.
[09:28 - 09:30] Luiz, qual que é a observação?
[09:30 - 09:31] Porque sempre tem uma observação.
[09:31 - 09:33] Tem a observação, pessoal.
[09:33 - 09:34] A observação é...
[09:34 - 09:36] Eu só posso fazer isso.
[09:36 - 09:40] Lá na Evolution, tem vários parâmetros, tem mais endpoints.
[09:41 - 09:46] Então, talvez, indo direto na API, você tenha mais controles, inclusive.
[09:47 - 09:49] E quando dá uma mensagem de erro, o que eu faço?
[09:49 - 09:50] Como que eu pego o código de erro?
[09:51 - 09:52] Aqui, pessoal, eu não tenho muito isso.
[09:53 - 09:54] A gente vai ver isso no próximo vídeo.
[09:54 - 10:00] Como que eu manipulo a API, como que eu posso melhorar muito o meu processo de utilização da API.
[10:00 - 10:05] Mas, infelizmente, eu não tenho isso daqui em relação ao community node.
[10:05 - 10:06] Porque não tem como ter, pessoal.
[10:06 - 10:07] Não é porque ele não fez.
[10:07 - 10:09] É porque o NATN não oferece isso.
[10:10 - 10:13] Só oferece algumas coisas lá no nodezinho HTTP, tá?
[10:14 - 10:15] Então, olha só, pessoal.
[10:15 - 10:15] Aqui eu vou ter, ó.
[10:15 - 10:21] Criar instância, enviar mensagem, enviar, configurar o evento, né?
[10:22 - 10:23] Definir aqui os webhooks.
[10:24 - 10:24] Olha lá.
[10:24 - 10:25] Webhook por evento.
[10:25 - 10:27] Quais são os eventos que eu quero vir aqui e configurar?
[10:28 - 10:32] Tudo que eu faço no manager, eu posso vir aqui e fazer pelo NATN.
[10:32 - 10:33] Lembrando, pessoal.
[10:33 - 10:34] Luiz, eu uso só para mim.
[10:34 - 10:36] Não uso isso daqui, pessoal.
[10:36 - 10:39] Isso daqui é para quem precisa automatizar esse processo.
[10:40 - 10:46] No dia a dia, você, eu, a maioria das pessoas que vai ter uma ou duas conexões de Evolution ali,
[10:46 - 10:47] eu vou usar o manager.
[10:47 - 10:49] O NATN não é para isso.
[10:49 - 10:50] É para quem quer automatizar.
[10:50 - 10:54] Porque senão, pessoal, vai cair naquela ideia de, ah, eu vou fazer tudo por aqui.
[10:54 - 10:55] É mais contramão.
[10:55 - 10:58] O manager aí é muito bem feito, é muito bonito, é muito mais prático.
[10:59 - 11:01] Isso daqui é só para automatizar, tá?
[11:01 - 11:02] Um exemplo, né?
[11:02 - 11:04] O cara foi lá, pagou um...
[11:04 - 11:08] Pagou o Stripe, assinou lá o seu Evolution Premium.
[11:09 - 11:09] Você recebeu um webhook.
[11:10 - 11:11] Olha, tem um novo cliente.
[11:11 - 11:12] Beleza, eu já vim aqui, ó.
[11:12 - 11:16] Eu já crio a instância, já pego o token da instância dele, já encaminho no WhatsApp dele.
[11:16 - 11:17] Ô, fulano, tá aqui, ó.
[11:17 - 11:18] Esse aqui, ó.
[11:18 - 11:20] Esse endereço é esse token.
[11:20 - 11:22] Faça bom uso da sua Evolution API.
[11:22 - 11:26] Já vem aqui, defina o Prox pra ele, já faz tudo pra ele já, tudo automatizado, tudo automatizado.
[11:27 - 11:29] Só pra quem precisa automatizar isso.
[11:29 - 11:32] Pra quem não precisa, vai continuar usando o Manager, tá, gente?
[11:33 - 11:33] Então, aqui, ó.
[11:33 - 11:34] Vamos pegar aqui, ó.
[11:34 - 11:36] Mensagem, enviar texto.
[11:36 - 11:37] Nome da instância.
[11:38 - 11:39] Qual que é o nome da minha instância, pessoal?
[11:40 - 11:42] A minha instância pessoal se chama Pessoal.
[11:42 - 11:43] Eu vou vir aqui.
[11:44 - 11:45] Eu vou pôr aqui o nome da minha instância.
[11:46 - 11:47] Número do destinatário.
[11:48 - 11:48] Então, por exemplo, ó.
[11:49 - 11:52] 55, 12, 9, 2, 4, 4, 4, 4, 2, 8, 6.
[11:52 - 11:53] É o meu outro número de telefone.
[11:54 - 11:55] E aqui vai vir a mensagem.
[11:56 - 11:57] Olá, mundo.
[11:59 - 12:00] Deixa eu pôr mais aqui na frente, né?
[12:00 - 12:01] Vamos fazer bonitinho.
[12:02 - 12:03] Vamos fazer o trabalho direito aqui, né?
[12:05 - 12:08] Quando você apertar, ele vai chamar a API da Evolution.
[12:08 - 12:08] Ó lá.
[12:09 - 12:11] E fez o envio da mensagem, né?
[12:11 - 12:14] Saiu desse celular aqui, veio pra esse outro celular aqui.
[12:15 - 12:18] Então, assim, Luiz, como que eu sei que deu certo?
[12:18 - 12:19] Porque a mensagem aqui, ó.
[12:19 - 12:22] É a mensagem de mensagem enviada.
[12:22 - 12:24] A mensagem fica como pending.
[12:25 - 12:26] Ela é pending, pessoal.
[12:26 - 12:28] Porque ela não tem aquele primeiro risquinho ainda.
[12:29 - 12:33] A mensagem chegou no meu aparelho, ela deixa de ser pending.
[12:33 - 12:34] Por onde que eu vou receber isso?
[12:35 - 12:37] Lá pelo meu habit do vídeo passado, tá?
[12:38 - 12:39] Então, lá.
[12:39 - 12:40] Mandou a mensagem pra mim, pessoal.
[12:40 - 12:41] Eu posso vir aqui, ó.
[12:41 - 12:42] Eu posso enviar uma imagem.
[12:43 - 12:43] Mesma coisa, pessoal.
[12:43 - 12:47] A diferença é, a imagem aqui é uma URL, tá, gente?
[12:47 - 12:49] Ou uma base 64.
[12:49 - 12:50] O que você tiver aí.
[12:51 - 12:53] Eu prefiro que você trabalhe com URLs.
[12:54 - 12:55] Porque se você usar o base 64,
[12:56 - 12:57] esse base 64 de uma imagem,
[12:57 - 12:59] que é um base 64 bem grande,
[13:00 - 13:02] ele vai ficar salvo no seu banco do NeyChene.
[13:02 - 13:04] Então, se é uma imagem com mega,
[13:05 - 13:08] vai ter no mínimo ali um mega de base 64
[13:08 - 13:09] pra salvar no banco.
[13:09 - 13:10] A URL, não.
[13:10 - 13:11] Ele não baixa a imagem aqui.
[13:11 - 13:13] Quem vai baixar a imagem lá é a Evolution, tá?
[13:14 - 13:16] Então, sempre que der pra você usar uma URL,
[13:17 - 13:18] usem uma URL, tá, gente?
[13:19 - 13:20] Mesma coisa, ó.
[13:20 - 13:21] Posso vir aqui, ó.
[13:21 - 13:22] Marcação fantasma.
[13:22 - 13:24] Isso aqui, pessoal, é aquele arrobazinho.
[13:24 - 13:26] Caso você for enviar uma mensagem pra um grupo,
[13:27 - 13:28] sabe como as pessoas odeiam?
[13:28 - 13:29] Quando você manda mensagem pra grupo
[13:29 - 13:31] e vem um arrobazinho na mensagem,
[13:31 - 13:32] é esse cara aqui, ó.
[13:33 - 13:34] Marcaçãozinha fantasma.
[13:34 - 13:35] Fala o teste pra você ver, pessoal.
[13:35 - 13:37] Se você tá de boa, ó.
[13:37 - 13:39] Luiz, tô sossegado hoje.
[13:39 - 13:40] Meu dia é maravilhoso, cara.
[13:40 - 13:42] Nossa, assisti aqui, ó,
[13:42 - 13:43] a série do Senhor dos Anéis.
[13:43 - 13:44] Vi lá, legal.
[13:45 - 13:46] Nossa, tá tudo certinho.
[13:47 - 13:48] Tem problema?
[13:48 - 13:49] Tô sem problema hoje.
[13:49 - 13:50] Faz um teste, pessoal.
[13:50 - 13:52] Entra num grupo do Clouderer,
[13:52 - 13:52] um grupo de alguém assim,
[13:53 - 13:54] manda mensagem lá com marcação fantasma.
[13:55 - 13:57] Só pro seu dia ficar um pouquinho mais animado, pessoal.
[13:57 - 13:59] Vai dar uma animaçãozinha legal ali
[13:59 - 14:00] pro seu dia isso daí, tá?
[14:01 - 14:02] Você vai receber um ratezinho?
[14:03 - 14:04] Talvez vai, mas é pouco.
[14:04 - 14:05] Mas é legal porque você vai ver os comentários,
[14:06 - 14:07] você vai receber um monte de ofensa,
[14:07 - 14:10] figurinhas pra você poder alimentar as suas figurinhas.
[14:11 - 14:12] Então, legal, pessoal, assim,
[14:12 - 14:14] a minha dica pra vocês é
[14:14 - 14:15] evitem ao máximo usar isso daqui.
[14:17 - 14:20] 99% das pessoas tem que passar longe desse botão aqui, ó.
[14:21 - 14:22] Enviar com marcação fantasma.
[14:23 - 14:24] Quem que é o 1%?
[14:25 - 14:26] É o dono do grupo.
[14:26 - 14:27] O dono do grupo pode.
[14:27 - 14:28] Concorda, pessoal?
[14:28 - 14:29] Concorda que o dono...
[14:29 - 14:30] Se você concorda,
[14:30 - 14:31] comenta aqui depois na aula com a Luiz,
[14:31 - 14:32] eu concordo que o dono do grupo,
[14:33 - 14:34] ele pode enviar uma mensagem
[14:34 - 14:35] com marcação fantasma.
[14:36 - 14:37] Ou algum admin do grupo.
[14:38 - 14:39] Ou alguma mensagem
[14:39 - 14:41] que seja realmente muito importante.
[14:41 - 14:42] Muito importante.
[14:42 - 14:44] Fora esses três cenários, pessoal,
[14:44 - 14:46] não usem esse botão aqui, tá?
[14:47 - 14:48] Porque as pessoas não gostam.
[14:48 - 14:49] Realmente elas não gostam.
[14:49 - 14:52] E aí o seu dia vai ficar muito mais animado.
[14:52 - 14:54] Você vai receber muitas mensagens
[14:54 - 14:56] de parabéns, felicitações.
[14:56 - 14:57] Fala o teste pra vocês verem.
[14:57 - 14:58] Depois manda um grupo lá
[14:58 - 14:58] com uma mensagenzinha
[14:58 - 14:59] com essa marcaçãozinha
[14:59 - 15:00] pra vocês verem como é que é.
[15:00 - 15:02] Pessoal, envia áudio.
[15:02 - 15:02] Mesma coisa.
[15:03 - 15:04] É só colocar aqui a URL
[15:04 - 15:06] ou o base64.
[15:06 - 15:07] Super simples, pessoal.
[15:07 - 15:08] O Node funciona
[15:08 - 15:10] maravilhosamente igual
[15:10 - 15:11] pra qualquer ação
[15:11 - 15:12] que você for fazer.
[15:12 - 15:13] Qualquer tipo de envio
[15:13 - 15:15] de mensagem aqui, pessoal,
[15:15 - 15:15] é igual.
[15:16 - 15:17] Só uma enquete que muda, né?
[15:17 - 15:18] O enquete eu vou vir aqui,
[15:18 - 15:20] vou pôr o título da enquete
[15:20 - 15:21] e eu posso vir aqui, ó,
[15:22 - 15:23] e pôr as opções.
[15:23 - 15:24] Então,
[15:24 - 15:25] mais fácil,
[15:25 - 15:25] mais simples, né?
[15:26 - 15:27] também de trabalhar.
[15:28 - 15:29] Então, pessoal,
[15:29 - 15:29] é muito,
[15:30 - 15:30] muito fácil
[15:30 - 15:31] de você vir aqui
[15:31 - 15:32] e utilizar.
[15:32 - 15:33] Não tem segredo,
[15:33 - 15:34] não tem que ler documentação,
[15:34 - 15:35] não tem que conhecer
[15:35 - 15:36] a API.
[15:36 - 15:37] Você nem sabe
[15:37 - 15:38] pra que endereço
[15:38 - 15:38] que a API
[15:38 - 15:39] que tá mandando, pessoal.
[15:40 - 15:41] E a ideia de um Node
[15:41 - 15:42] é porque você não saiba mesmo.
[15:43 - 15:43] Luiz,
[15:43 - 15:44] eu quero só usar, cara.
[15:44 - 15:45] Eu só quero vir aqui
[15:45 - 15:46] e viver minha vida.
[15:46 - 15:47] Eu não quero.
[15:47 - 15:48] Não me vem colocar.
[15:49 - 15:50] Eu já tô fazendo
[15:50 - 15:51] esse curso aqui, ó.
[15:51 - 15:51] Eu não quero fazer
[15:51 - 15:52] mais nenhum outro.
[15:52 - 15:53] Eu entendo você
[15:53 - 15:54] perfeitamente, pessoal.
[15:54 - 15:54] Então,
[15:54 - 15:55] esse Node aqui
[15:55 - 15:56] é pra você.
[15:57 - 15:57] Luiz,
[15:57 - 15:58] mas eu gosto, cara.
[15:58 - 15:58] Eu gosto de aprender,
[15:59 - 16:00] eu gosto de fuçar,
[16:00 - 16:01] eu gosto de quebrar as coisas,
[16:01 - 16:01] arrumar,
[16:02 - 16:03] eu gosto de trocar o braço
[16:03 - 16:03] de um a mim
[16:03 - 16:04] e pôr no outro.
[16:04 - 16:05] Eu quando era criança,
[16:05 - 16:06] eu desmontava a televisão,
[16:06 - 16:07] colocava a antena
[16:07 - 16:08] dentro da tela da televisão.
[16:09 - 16:10] Talvez esse Node aqui
[16:10 - 16:11] vai limitar você
[16:11 - 16:12] porque ele só faz
[16:12 - 16:12] o que tem aqui
[16:12 - 16:13] pra ele poder fazer.
[16:13 - 16:14] Na API,
[16:14 - 16:15] eu consigo desenvolver
[16:15 - 16:16] muito melhor
[16:16 - 16:18] diversas ações aqui,
[16:18 - 16:19] tá, gente?
[16:19 - 16:20] Então, é aqui, ó.
[16:20 - 16:21] Outra opção
[16:21 - 16:21] que eu vou ter aqui.
[16:22 - 16:23] aquelas de instância,
[16:23 - 16:24] criar instância,
[16:24 - 16:25] conectar instância.
[16:26 - 16:27] Tudinho aqui, pessoal, ó.
[16:27 - 16:27] Definir proxy,
[16:27 - 16:28] olha que maravilhoso, pessoal.
[16:29 - 16:30] Aqui, por exemplo, ó,
[16:30 - 16:30] eu vou ter um,
[16:30 - 16:31] legal,
[16:31 - 16:32] esse de instância.
[16:33 - 16:33] Cadê aqui, ó?
[16:35 - 16:36] Esse aqui, ó.
[16:36 - 16:37] Esse aqui é um uso
[16:37 - 16:37] que eu faria.
[16:38 - 16:39] Esse aqui eu faria,
[16:39 - 16:39] pessoal.
[16:39 - 16:40] Como que eu criaria aqui, ó.
[16:41 - 16:42] Fazer só pra fugir
[16:42 - 16:43] um pouco do meu roteiro aqui, ó.
[16:43 - 16:45] Eu criaria uma Chrome,
[16:45 - 16:46] um Schedule aqui,
[16:47 - 16:48] Schedule.
[16:49 - 16:50] Que dia que eu vou querer?
[16:50 - 16:51] Vamos ver aqui, ó.
[16:51 - 16:52] Da semana.
[16:54 - 16:55] Toda sexta-feira.
[16:59 - 16:59] Toda,
[16:59 - 17:00] cadê aqui, ó.
[17:00 - 17:01] Toda Friday.
[17:03 - 17:04] Que horas?
[17:04 - 17:05] Às 17 horas.
[17:07 - 17:08] Cadê aqui, ó.
[17:08 - 17:09] 5 da tarde.
[17:10 - 17:10] Então,
[17:11 - 17:12] toda quinta-feira,
[17:12 - 17:13] 5 horas da tarde,
[17:13 - 17:15] eu vou lá naquele meu WhatsApp,
[17:16 - 17:17] naquele Evolution API,
[17:18 - 17:18] eu vou vir aqui
[17:18 - 17:19] na uma instância,
[17:20 - 17:20] eu vou vir aqui
[17:20 - 17:22] em definir presença,
[17:22 - 17:23] e eu vou marcar
[17:23 - 17:24] que eu estou indisponível
[17:24 - 17:26] na minha instância pessoal.
[17:27 - 17:29] Na segunda-feira de manhã,
[17:29 - 17:30] eu volto lá e marco
[17:30 - 17:31] que eu estou disponível de novo.
[17:31 - 17:32] Então, pessoal,
[17:32 - 17:32] bobeirinha.
[17:32 - 17:34] Ó, um workflow com dois nodes.
[17:34 - 17:35] Mas já fica legalzinho.
[17:35 - 17:36] Sexta-feira à tarde,
[17:36 - 17:36] ó, gente.
[17:37 - 17:38] Não esquece.
[17:39 - 17:40] Segunda-feira de manhã,
[17:40 - 17:41] eu estou de volta, né?
[17:41 - 17:42] Então, até pra você vir
[17:42 - 17:43] no seu WhatsApp,
[17:43 - 17:44] marcar lá o disponível
[17:44 - 17:45] ou o indisponível,
[17:45 - 17:46] ele ajuda você a fazer.
[17:47 - 17:48] Muito mais simples,
[17:48 - 17:49] muito mais fácil,
[17:49 - 17:51] sem mexer uma vírgula de API,
[17:52 - 17:52] sem ter que fazer nada, pessoal.
[17:53 - 17:54] Eu só preenchi o nome
[17:54 - 17:55] da minha instância aqui, ó.
[17:55 - 17:55] Tá?
[17:55 - 17:57] Então, não tem segredo,
[17:57 - 17:57] realmente.
[17:58 - 17:58] É um trabalho muito legal.
[17:59 - 17:59] É um node bem simples.
[18:00 - 18:01] Se você for olhar o código dele,
[18:02 - 18:03] ele é um node muito simples,
[18:03 - 18:04] mas ele é muito prático.
[18:05 - 18:06] E ele é voltado
[18:06 - 18:06] pra esse público.
[18:06 - 18:08] O cara que não quer aprender mesmo,
[18:08 - 18:09] o cara que não quer
[18:09 - 18:10] ficar olhando Postman,
[18:10 - 18:11] ele não quer aprender
[18:11 - 18:12] node HTTP,
[18:12 - 18:13] eu entendo, pessoal.
[18:13 - 18:13] Tá certo.
[18:13 - 18:14] Eu acho que toda fase,
[18:15 - 18:16] eu acho que vai ter a fase
[18:16 - 18:17] que vocês vão querer ter
[18:17 - 18:19] realmente essas facilidades.
[18:19 - 18:19] Luiz,
[18:20 - 18:20] tô numa fase que eu quero,
[18:20 - 18:21] cara,
[18:21 - 18:21] eu preciso pra rodar.
[18:22 - 18:22] Eu tenho que provar
[18:22 - 18:24] pro meu cliente,
[18:24 - 18:25] eu tenho que provar
[18:25 - 18:25] pra mim mesmo
[18:25 - 18:27] o que o NHN é pra mim.
[18:27 - 18:27] Beleza.
[18:27 - 18:28] Isso aqui, pessoal,
[18:28 - 18:29] aqui é prova maior do que essa,
[18:30 - 18:30] né?
[18:30 - 18:31] Só que chega o dia seguinte,
[18:32 - 18:32] chega a semana seguinte,
[18:32 - 18:33] o mês seguinte,
[18:34 - 18:34] eu falo assim,
[18:34 - 18:35] nossa, Luiz,
[18:35 - 18:35] cara,
[18:35 - 18:36] tem um cliente ali,
[18:36 - 18:36] cara,
[18:36 - 18:36] aqui.
[18:37 - 18:39] Se eu enviar a mensagem
[18:39 - 18:39] e der erro,
[18:40 - 18:41] eu tenho que fazer alguma coisa,
[18:41 - 18:42] eu tenho que alertar ele
[18:42 - 18:43] que aquela mensagem
[18:43 - 18:44] não foi enviada,
[18:44 - 18:45] porque pode ser um contrato,
[18:45 - 18:47] uma automação de contrato,
[18:47 - 18:47] não sei o que que é,
[18:47 - 18:49] mas vamos supor que não pode,
[18:49 - 18:50] vamos supor que não pode.
[18:50 - 18:51] Não pode acontecer
[18:51 - 18:52] de não enviar aquela mensagem.
[18:53 - 18:54] Aí, pessoal,
[18:54 - 18:55] esse node já não funciona,
[18:55 - 18:56] já não é tão legal assim,
[18:57 - 18:58] eu já prefiro ir pro node
[18:58 - 18:59] HTTP.
[18:59 - 18:59] Então,
[19:00 - 19:00] eu acho que tudo, pessoal,
[19:00 - 19:01] é tempo.
[19:01 - 19:02] Com o tempo,
[19:02 - 19:03] você vai ter necessidade
[19:03 - 19:04] de aprender mais,
[19:04 - 19:05] você vai,
[19:05 - 19:05] um pouco,
[19:05 - 19:06] entendendo que
[19:06 - 19:07] quando você estudar,
[19:07 - 19:08] quando você se formar,
[19:08 - 19:09] quando você aprender algo,
[19:10 - 19:11] melhora a sua vida,
[19:11 - 19:12] você ganha produtividade,
[19:13 - 19:14] você ganha conhecimento,
[19:14 - 19:15] dorme mais tranquilo,
[19:15 - 19:16] mas eu acho que no começo
[19:16 - 19:17] a gente busca muito mais
[19:17 - 19:19] apertar o botão ali
[19:19 - 19:20] e resolver rápido.
[19:20 - 19:20] Então,
[19:21 - 19:22] vamos enxergar assim,
[19:22 - 19:22] vamos fazer esse acordo,
[19:22 - 19:23] pessoal.
[19:23 - 19:24] Começa aqui,
[19:24 - 19:25] começa aqui,
[19:25 - 19:26] usa esse cara,
[19:26 - 19:28] usa bastante esse node aqui,
[19:28 - 19:29] não deu mais,
[19:29 - 19:30] Luiz,
[19:30 - 19:30] cara,
[19:30 - 19:30] realmente,
[19:30 - 19:32] eu preciso dinamicamente
[19:32 - 19:33] setar parâmetros,
[19:33 - 19:34] eu preciso fazer um controle
[19:34 - 19:35] muito maior das coisas,
[19:35 - 19:36] aí sim,
[19:37 - 19:37] vai estudar API,
[19:38 - 19:39] vai estudar o Postma,
[19:39 - 19:40] o próximo vídeo é só sobre isso,
[19:41 - 19:42] para que vocês poderem
[19:42 - 19:43] aprender um pouco mais
[19:43 - 19:43] também isso daí.
[19:44 - 19:44] Então,
[19:45 - 19:46] não vamos entender
[19:46 - 19:47] como certo ou errado,
[19:47 - 19:48] é tudo o momento
[19:48 - 19:48] que você está.
[19:49 - 19:50] A minha função aqui
[19:50 - 19:51] é fazer o controle para vocês,
[19:52 - 19:53] a função de vocês
[19:53 - 19:55] é escolher melhor,
[19:55 - 19:55] Luiz,
[19:55 - 19:56] eu estou em uma fase
[19:56 - 19:56] e eu quero aprender.
[19:57 - 19:57] Beleza,
[19:58 - 19:58] não quero aprender.
[19:59 - 20:00] Beleza também,
[20:00 - 20:00] pessoal,
[20:00 - 20:01] cabe todo mundo aqui,
[20:01 - 20:01] tá?
[20:02 - 20:03] Então,
[20:03 - 20:03] aqui,
[20:03 - 20:03] pessoal,
[20:03 - 20:04] está tranquilo?
[20:04 - 20:05] Tem alguma dúvida,
[20:05 - 20:05] pessoal?
[20:05 - 20:06] Comenta,
[20:06 - 20:07] é um node simples,
[20:07 - 20:08] ele está em português,
[20:08 - 20:10] é só você ler a tela
[20:10 - 20:11] que você vai conseguir
[20:11 - 20:11] utilizar ele,
[20:12 - 20:13] mas caso tenha alguma dúvida,
[20:13 - 20:13] pessoal,
[20:14 - 20:15] comenta na aula aqui,
[20:15 - 20:15] ou vai no suporte,
[20:16 - 20:16] abre no suporte,
[20:17 - 20:19] mas é super simples,
[20:19 - 20:20] super fácil
[20:20 - 20:21] de você vir aqui
[20:21 - 20:22] arrastar uma informação,
[20:23 - 20:24] vou até fazer um exemplo
[20:24 - 20:24] aqui,
[20:24 - 20:24] para não ficar
[20:24 - 20:26] a aula sem esse exemplo.
[20:27 - 20:27] então eu tenho aqui
[20:27 - 20:28] qualquer node,
[20:28 - 20:29] nesse qualquer node
[20:29 - 20:30] eu vou ter
[20:30 - 20:32] um telefone
[20:32 - 20:35] que vai ser uma string
[20:35 - 20:36] com o valor
[20:36 - 20:36] 55,
[20:37 - 20:37] 12,
[20:37 - 20:37] 9,
[20:37 - 20:37] 12,
[20:38 - 20:38] 4,
[20:38 - 20:38] 2,
[20:38 - 20:38] 2,
[20:38 - 20:38] 8,
[20:39 - 20:39] 6,
[20:39 - 20:39] eu não sei o número
[20:39 - 20:40] do telefone ainda,
[20:40 - 20:41] só sei o número desse.
[20:43 - 20:43] Então,
[20:43 - 20:44] o que eu vou fazer aqui?
[20:44 - 20:44] Vou vir aqui,
[20:45 - 20:45] vou rodar,
[20:46 - 20:46] Luiz,
[20:46 - 20:47] eu tenho que jogar aqui
[20:47 - 20:48] o número do contato,
[20:48 - 20:48] pessoal,
[20:48 - 20:49] clicou,
[20:49 - 20:50] arrastou,
[20:50 - 20:50] é isso pessoal,
[20:51 - 20:51] é só isso daqui.
[20:52 - 20:52] a mensagem,
[20:53 - 20:54] você pode clicar aqui,
[20:54 - 20:55] nesse botãozinho aqui
[20:55 - 20:56] de baixo,
[20:56 - 20:57] e vir aqui escrever.
[20:58 - 20:58] Olá,
[20:58 - 20:59] tudo bem?
[20:59 - 21:01] Se você enviar o nome do cara
[21:01 - 21:01] é melhor ainda,
[21:01 - 21:01] né?
[21:02 - 21:03] Aqui,
[21:05 - 21:07] falamos da terra,
[21:07 - 21:08] querido,
[21:10 - 21:11] marciano,
[21:12 - 21:12] olha lá.
[21:13 - 21:13] Então,
[21:13 - 21:13] pessoal,
[21:14 - 21:14] simples,
[21:14 - 21:16] não tenho que errar aqui,
[21:16 - 21:18] não tenho que dar errado aqui,
[21:18 - 21:18] tá?
[21:19 - 21:20] Não pode errar o nome da instância,
[21:20 - 21:20] né?
[21:20 - 21:20] Então,
[21:20 - 21:21] tenho que dar errado assim,
[21:21 - 21:23] eu posso vir aqui para o ASDF,
[21:24 - 21:25] eu não tenho essa instância,
[21:25 - 21:26] se eu for mandar essa mensagem aqui,
[21:27 - 21:27] ele vai falar que não tem,
[21:28 - 21:29] a instância não existe.
[21:30 - 21:30] Luiz,
[21:30 - 21:32] como que eu sei mensagem de erro?
[21:33 - 21:35] Como que eu sei que não deu errado?
[21:35 - 21:35] Vai ficar assim pessoal,
[21:36 - 21:37] vai ficar vermelho no NetN.
[21:37 - 21:38] E aqui,
[21:38 - 21:39] aqui,
[21:39 - 21:40] está a mensagem de erro.
[21:40 - 21:42] Quando você for fazer o seu print,
[21:42 - 21:44] para pôr na nossa comunidade,
[21:45 - 21:46] ou em qualquer outro lugar,
[21:46 - 21:47] num grupo do WhatsApp,
[21:47 - 21:48] onde eu estiver,
[21:48 - 21:49] preciso de ajuda.
[21:50 - 21:50] Pessoal,
[21:50 - 21:52] não pega só um trechinho da tela,
[21:53 - 21:53] tira a print,
[21:54 - 21:54] isso aqui inteiro,
[21:54 - 21:55] eu preciso ver
[21:55 - 21:56] o que está entrando,
[21:57 - 21:58] o que foi configurado,
[21:58 - 21:59] e o que deu de errado.
[21:59 - 22:00] Eu preciso ver essa tela inteira,
[22:00 - 22:00] tá gente?
[22:01 - 22:01] Se der,
[22:02 - 22:02] melhor ainda,
[22:03 - 22:03] clica aqui,
[22:03 - 22:05] Other Info.
[22:05 - 22:06] Aqui pode ter ainda mais coisa
[22:06 - 22:07] para a gente poder ver.
[22:08 - 22:08] Então pessoal,
[22:08 - 22:09] qual que foi a mensagem?
[22:10 - 22:10] É só ler.
[22:11 - 22:12] 404,
[22:12 - 22:12] beleza?
[22:13 - 22:13] Status,
[22:13 - 22:14] 404,
[22:14 - 22:15] beleza?
[22:15 - 22:16] Não encontrado,
[22:17 - 22:17] beleza?
[22:18 - 22:18] Olha aqui,
[22:19 - 22:20] a instância
[22:20 - 22:22] ASDF
[22:22 - 22:23] não existe.
[22:23 - 22:23] Fala,
[22:23 - 22:24] nossa cara,
[22:24 - 22:24] é verdade,
[22:24 - 22:25] a minha instância
[22:25 - 22:26] chama pessoal.
[22:28 - 22:29] Só apertar agora aqui,
[22:29 - 22:30] economizou um ticket,
[22:30 - 22:31] economizou tempo todo mundo,
[22:32 - 22:33] ficou mais esperto
[22:33 - 22:34] para poder ficar mais,
[22:34 - 22:35] entender como é que funciona
[22:35 - 22:35] o erro.
[22:35 - 22:36] Olha que maravilha
[22:36 - 22:36] que foi esse erro,
[22:36 - 22:37] pessoal.
[22:37 - 22:38] Todo mundo que é feliz
[22:38 - 22:39] que você aprendeu,
[22:39 - 22:40] a melhor maneira de aprender
[22:40 - 22:41] e aprender com o erro,
[22:41 - 22:41] né?
[22:43 - 22:44] É claro que melhor ainda
[22:44 - 22:44] quando os outros,
[22:44 - 22:44] né?
[22:45 - 22:45] Pode ver,
[22:45 - 22:45] pessoal,
[22:46 - 22:47] que aqui eu coloquei
[22:47 - 22:48] uma quebrinha de linha,
[22:49 - 22:50] eu coloquei uma quebra de linha
[22:50 - 22:51] daqui para cá
[22:51 - 22:52] e mais uma daqui para cá.
[22:53 - 22:53] Então eu tenho
[22:53 - 22:54] duas quebras de linha.
[22:55 - 22:56] Olha aqui a mensagem,
[22:56 - 22:56] pessoal.
[22:57 - 22:57] Olha aqui,
[22:57 - 22:58] 2 barra N,
[22:58 - 22:59] barra N na programação
[22:59 - 23:00] é quebra de linha.
[23:01 - 23:01] Então,
[23:01 - 23:02] olha lá,
[23:02 - 23:02] tudo bem,
[23:02 - 23:02] quebrei linha,
[23:03 - 23:03] quebrei linha,
[23:04 - 23:05] enviei aqui a mensagem,
[23:05 - 23:05] tá gente?
[23:05 - 23:07] Então ele vai respeitar
[23:07 - 23:08] o que você colocar
[23:08 - 23:09] naquele campo mensagem,
[23:09 - 23:10] ele vai respeitar aqui
[23:10 - 23:11] na hora de enviá-la
[23:11 - 23:12] para a Evolution,
[23:12 - 23:13] você vai receber a mensagem
[23:13 - 23:15] com quebra de linha,
[23:15 - 23:15] tá?
[23:16 - 23:16] Então vai ficar
[23:16 - 23:17] super,
[23:17 - 23:18] super fácil para vocês,
[23:19 - 23:19] tá?
[23:19 - 23:21] Deixa eu só abrir aqui
[23:21 - 23:21] para vocês verem
[23:21 - 23:22] como é que eu recebi
[23:22 - 23:23] essa mensagem.
[23:23 - 23:24] Na verdade,
[23:24 - 23:25] eu vou mostrar o celular
[23:25 - 23:26] no qual eu mandei a mensagem,
[23:26 - 23:27] mas dá para vocês terem uma ideia
[23:27 - 23:28] sem problema nenhum,
[23:29 - 23:29] tá?
[23:31 - 23:32] Deixa eu pegar aqui.
[23:32 - 23:36] Deixa eu compartilhar
[23:36 - 23:37] aqui na tela
[23:37 - 23:37] para vocês verem
[23:37 - 23:39] só um minutinho.
[23:48 - 23:49] Aqui, pessoal,
[23:49 - 23:51] tá aqui a mensagem,
[23:51 - 23:52] rolar mundo
[23:52 - 23:53] que eu mandei hoje,
[23:53 - 23:53] olha lá,
[23:53 - 23:54] e a mensagem
[23:54 - 23:56] aqui falamos da terra,
[23:56 - 23:57] olha lá,
[23:58 - 23:59] querido marciano,
[23:59 - 24:00] então ele quebrou a linha,
[24:00 - 24:01] viu que ele quebrou a linha ali,
[24:01 - 24:02] então para vocês verem
[24:02 - 24:03] que ele quebra a linha mesmo,
[24:03 - 24:04] isso aqui é legal, pessoal,
[24:04 - 24:05] é um tipo de coisa
[24:05 - 24:06] que você coloca
[24:06 - 24:06] e fica legal
[24:06 - 24:08] aqui na sua mensagem,
[24:08 - 24:08] tá?
[24:08 - 24:08] Então,
[24:09 - 24:10] super simples de fazer ali,
[24:10 - 24:11] super fácil
[24:11 - 24:12] de fazer isso daí,
[24:12 - 24:13] lembrando sempre
[24:13 - 24:14] que fica como um pending
[24:14 - 24:16] porque você enviou a mensagem,
[24:17 - 24:17] ele só não vai deixar
[24:17 - 24:19] de ser pending
[24:19 - 24:20] quando o marvado do aparelho
[24:20 - 24:22] poder receber essa mensagem aqui.
[24:22 - 24:23] Enquanto não receber,
[24:23 - 24:25] essa mensagem é pending.
[24:25 - 24:26] Se ele não enviar,
[24:26 - 24:27] você não vê isso daqui,
[24:27 - 24:28] você vê
[24:28 - 24:30] aquele erro anterior ali,
[24:30 - 24:30] tá, gente?
[24:30 - 24:31] Super simples,
[24:31 - 24:32] super fácil de funcionar,
[24:33 - 24:33] tenho certeza
[24:33 - 24:35] que vocês vão usar bastante
[24:35 - 24:36] e a minha recomendação
[24:36 - 24:37] é que vocês passem
[24:37 - 24:38] um bom tempo
[24:38 - 24:39] usando esse node aqui
[24:39 - 24:41] antes de você ir
[24:41 - 24:42] para o próximo vídeo ali
[24:42 - 24:44] e usar a segunda técnica
[24:44 - 24:45] que é vocês usarem
[24:45 - 24:47] diretamente a API,
[24:47 - 24:47] tá, gente?
[24:47 - 24:48] Então,
[24:48 - 24:49] fica atento aí,
[24:49 - 24:50] super simples,
[24:50 - 24:51] super fácil
[24:51 - 24:52] de enviar mensagens
[24:52 - 24:53] pela Evolution API.

---

## 📄 Transcrição Integral Contínua

Pessoal, uma opção muito comum para vocês usarem aí é usar o N8N para poder fazer o envio de mensagens pela Evolution.
Existem dois modos de vocês fazerem isso, tá? Eu vou mostrar para vocês os dois modos, mas nesse vídeo aqui eu vou mostrar a maneira mais simples e mais fácil.
Entenda, pessoal, eu queria muito que vocês entendessem que não é uma questão de certo ou errado.
Ah, Luiz, é certo ou é errado? Não é isso, tá, gente? É uma questão de tempo. Qual é o tempo que você tem?
Muitos dos problemas, pessoal, que eu vejo hoje dos alunos é questão, assim, é tempo.
Tem o curso de produtividade aqui, eu tenho certeza que depois que você fizer ele você vai ganhar muito mais tempo.
Mas, por exemplo, na Evolution eu consigo usar o Node.htp para poder fazer disparo de mensagens.
Qual que é o problema ali? É a maneira mais recomendada, mas com certeza, pessoal, com certeza.
Mas você vai ter que fazer um esforcinho de ir lá e ler a documentação, ler o post, aprender a configurar aquilo ali no Node.htp.
Então, pessoal, eu sei que hoje, como vocês querem uma dinâmica muito maior nas coisas, vamos dizer assim, a versão 1 de um sistema, a versão 1 de um workflow que você mandou, a versão 1 de uma campanha sua, ela vai ser feia, vai ser torta, vai ficar capenga, você vai pôr um super bonder.
É assim mesmo, pessoal. Se não for assim, você não vai lançar nunca.
Tá, pessoal? Então, assim, não fiquem preocupados com isso, tá? Não fiquem preocupados com isso.
A versão 2, eu já não perdoo, né?
Eu falo, ó, cara, eu até entendo que o cliente te ligou no domingo à tarde e falou assim, ó, Luiz, tem que pôr no ar a campanha na terça-feira.
Se você der sorte, porque geralmente ele te pede na segunda mesmo.
E aí eu sei que vocês não vão ter tempo, mas assim, é essa daí.
A campanha tá rodando.
Se você não for lá no Mexeu, aí a culpa já é sua mesmo, tá, gente?
Então, vamos dizer assim, esse Node que eu vou mostrar pra vocês não é errado, não é errado, porém, ele tem as suas limitações.
Limitações diversas, tá, gente?
Só que é muito mais prático.
Você que tá começando, Luiz, esse aqui é o primeiro curso que eu faço, acabei de chegar aqui, tô começando agora.
Tô sem tempo, o brasileiro padrão, pessoal.
A gente tá sem tempo mesmo, a correria.
Usa esse Node aqui.
Usa ele primeiro, usa ele, ele vai servir você 100%, tá?
O cara que é mais arrojado, pessoal, e com o tempo você vai ficando mais à vontade com as ferramentas,
você vai se acostumando mais, você vai quebrando o gelo de como é que funciona, como que usa,
você precisa de mais.
Aí esse cara não vai te servir.
Aí sim eu recomendo que você vá pro Node HTP.
Então, nesse vídeo aqui eu vou mostrar pra vocês a versão fácil.
No próximo vídeo vocês vão aprender a versão padrão.
Não é difícil, pessoal, é a versão padrão, tá?
Então, é o seguinte, pessoal.
A comunidade, o Orion, lá do setup Orion, o William, ele criou esse Node.
Eu ajudei ele aqui também com algumas coisas em relação ao Node.
Mas é o Node que permite que você instale no seu NATN um componente, um Node da Evolution API 2, tá?
Isso aqui não roda com a versão 1 da Evolution.
O que é legal aqui, pessoal, ele é totalmente open source, tá?
Então, você pode vir aqui pegar ele, fazer um fork, corrigir algo que você achou de errado,
melhorar algo que você não gostou, criar a sua versão.
O legal do open source é isso.
Ele veio aqui, ele fez a parte dele.
Agora você pode vir e fazer a sua.
Luiz, nossa Luiz, eu tenho várias ideias aqui que eu acabei colocando lá.
Perfeito, pessoal.
Então, como é que funciona?
No NATN, pessoal, a partir da versão 50, 52, eu acho, a gente já pode instalar community nodes nele
sem ter aquele trabalhão de customizar a imagem.
Graças a Deus, é um curso que eu tirei do sistema porque eu não queria mais fazer aquilo ali.
É trabalhoso, é a maneira legal, é maravilhoso.
Mas eu sei que para quem está começando é uma dor de cabeça danada, né, pessoal?
Então, agora eu posso vir aqui, ó, nas configurações, settings, community nodes
e ele permite que eu venha aqui, ó, e coloque só o nomezinho que eu quero, pessoal.
Então, qual que é o nomezinho aqui, ó?
08nNodesEvolutionAPI.
Eu vou copiar esse nome, eu vou colar aqui, eu vou marcar que eu entendo os riscos.
Aqui na comunidade tem um vídeo falando sobre isso, tá?
Eu vou deixar para vocês também aqui na aula, esse vídeo a mais, onde eu explico mais só sobre community nodes, tá, gente?
Para não ficar repetitivo aqui no vídeo, eu vou apertar aqui o botão install.
Vai baixar o pacote, ele vai instalar para você esse community node aqui,
E aí você vai ter uma versão muito mais fácil de usar EvolutionAPI com o NATN, tá, gente?
Muito mais fácil.
Então, tá lá, ó, 0.2.72.
O que esse cara faz, pessoal?
Se eu vir aqui em credenciais, eu vou conseguir vir aqui e criar uma credencial da EvolutionAPI.
Então, se eu clicar aqui em A de credencial e perguntar aqui, ó, Evolution, opa, apertei errado.
Ó o Evernote que vem na minha cabeça, ó, tanto tempo usando.
Eu posso vir aqui e criar uma credencial da Evolution.
Eu vou apertar continuar.
O que ele pede, pessoal?
Use informações.
O endereço da minha Evolution e a API Key Global.
Pessoal, ó.
É a Global.
A Global, você já sabe, né, pessoal?
A Global gerencia tudo.
A Global mexe com tudo.
A Global faz o que quiser na sua instância e envia a mensagem de qualquer instância da sua Evolution.
Então, usa ela com cuidado, tá, gente?
Não pode cair nisso daqui, não, tá, gente?
Leva com seriedade isso daqui.
Eu vou copiar aqui.
Essa é a minha chave.
Eu vou dar um CTRL-C aqui.
E um CTRL-V.
E aqui, pessoal, eu vou copiar a minha API Key Global.
Ela tá onde?
Tá lá no seu stack.
Tá, pessoal?
Lá no seu stack tem essa API Key Global.
Então, você vai abrir o seu stack e vai pegar ali.
Por enquanto, pessoal, não tem suporte ainda pra API Key de instâncias, tá, gente?
É um sistema que ele vai montar, mas por enquanto não tem.
Então, eu vou vir aqui e eu vou achar aqui a minha API Key, ó.
Essa aqui é a minha API Key Global.
Eu vou vir aqui e eu vou colocar aqui, ó.
E eu vou nomear como WSAPI Promova Web.
Sempre nomeia as credenciais, tá, gente?
Porque aquela brincadeirinha que a gente faz, né?
A gente brinca e fala assim, ó.
No começo, só eu e Deus sabia.
Agora, só Deus sabe, né?
Então, sempre nomeia.
Credencial 1 não é ninguém.
A WSAPI Promova Web, eu sei que é esse endereço aqui, ó.
A WSAPI fica mais fácil pra vocês, tá?
Então, vem aqui, ó.
Colocou credencial, que bonitinho, pessoal.
Fica ali, ó, arrumadinho pra vocês já.
Um node da Evolution, credencial da Evolution pra vocês utilizarem.
Então, eu vou montar um workflow simplão aqui, pessoal.
Só pra vocês pegarem a ideia de como que funciona.
Então, vamos usar aquele nosso amigo clássico, né?
O Customer Data Store, né?
Vamos pegar aqui o Customer Data Store.
Vou pegar uma pessoa só aqui mesmo.
Só pra ele poder me dar aqui um exemplozinho de uma pessoa aqui, ó.
Então, vai vir aqui.
E agora, pessoal, eu posso vir aqui, ó, e usar o node Evolution API.
Tá?
Então, eu vou usar esse node Evolution API, que me dá várias opções.
Se você for olhar aqui, ó, na listagem, ó.
Ó o que que ele permite fazer.
Criar a instância, conectar a instância, buscar a instância, né?
Listar instâncias, definir comportamento, definir presença, reiniciar a instância,
desconectar a instância, apagar a instância.
Luiz, eu quero montar um SaaS, cara.
Eu queria que o cliente, assim que ele assinar comigo,
eu já quero vir na minha Evolution aqui,
eu já quero conectar uma, criar uma instância pra ele.
Beleza.
Pelo Nation, agora você faz isso.
Super simples, super fácil.
Olha lá, ó, enviar mensagem, texto, enviar imagem, vídeo, áudio, documento, enquete e status.
Também tem Webhook e Habit, tá, gente?
Então, fica mais fácil pra vocês, né, de vir aqui e colocar.
Eu acho que é um trigger, deixa eu ver aqui.
Olha lá.
Não é um trigger, não.
Ele é um...
Ele é uma mensagem normal.
Acho que é pra configurar o Habit e configurar.
Webhook.
E configurar Proxy, configurar Bot, configurar Siteworks, Typebot.
Ou seja, pessoal, com esse Node aqui, você consegue fazer todo um processo de automação,
de configuração de Evolution, configuração de instâncias,
pra quem quer montar um trabalho mais automatizado em cima disso.
Mas, além disso, pessoal, no uso do dia a dia, você envia mensagem, envia imagem, envia um áudio.
Fica legal.
Então, simplifica muito o trabalho.
Então, de novo, pessoal, não entendam que isso daqui é errado.
Não é isso, não é isso mesmo, tá, gente?
Isso aqui é um baita de uma produtividade que vocês vão ter, tá?
É um baita de um atalho que vocês vão pegar.
Luiz, qual que é a observação?
Porque sempre tem uma observação.
Tem a observação, pessoal.
A observação é...
Eu só posso fazer isso.
Lá na Evolution, tem vários parâmetros, tem mais endpoints.
Então, talvez, indo direto na API, você tenha mais controles, inclusive.
E quando dá uma mensagem de erro, o que eu faço?
Como que eu pego o código de erro?
Aqui, pessoal, eu não tenho muito isso.
A gente vai ver isso no próximo vídeo.
Como que eu manipulo a API, como que eu posso melhorar muito o meu processo de utilização da API.
Mas, infelizmente, eu não tenho isso daqui em relação ao community node.
Porque não tem como ter, pessoal.
Não é porque ele não fez.
É porque o NATN não oferece isso.
Só oferece algumas coisas lá no nodezinho HTTP, tá?
Então, olha só, pessoal.
Aqui eu vou ter, ó.
Criar instância, enviar mensagem, enviar, configurar o evento, né?
Definir aqui os webhooks.
Olha lá.
Webhook por evento.
Quais são os eventos que eu quero vir aqui e configurar?
Tudo que eu faço no manager, eu posso vir aqui e fazer pelo NATN.
Lembrando, pessoal.
Luiz, eu uso só para mim.
Não uso isso daqui, pessoal.
Isso daqui é para quem precisa automatizar esse processo.
No dia a dia, você, eu, a maioria das pessoas que vai ter uma ou duas conexões de Evolution ali,
eu vou usar o manager.
O NATN não é para isso.
É para quem quer automatizar.
Porque senão, pessoal, vai cair naquela ideia de, ah, eu vou fazer tudo por aqui.
É mais contramão.
O manager aí é muito bem feito, é muito bonito, é muito mais prático.
Isso daqui é só para automatizar, tá?
Um exemplo, né?
O cara foi lá, pagou um...
Pagou o Stripe, assinou lá o seu Evolution Premium.
Você recebeu um webhook.
Olha, tem um novo cliente.
Beleza, eu já vim aqui, ó.
Eu já crio a instância, já pego o token da instância dele, já encaminho no WhatsApp dele.
Ô, fulano, tá aqui, ó.
Esse aqui, ó.
Esse endereço é esse token.
Faça bom uso da sua Evolution API.
Já vem aqui, defina o Prox pra ele, já faz tudo pra ele já, tudo automatizado, tudo automatizado.
Só pra quem precisa automatizar isso.
Pra quem não precisa, vai continuar usando o Manager, tá, gente?
Então, aqui, ó.
Vamos pegar aqui, ó.
Mensagem, enviar texto.
Nome da instância.
Qual que é o nome da minha instância, pessoal?
A minha instância pessoal se chama Pessoal.
Eu vou vir aqui.
Eu vou pôr aqui o nome da minha instância.
Número do destinatário.
Então, por exemplo, ó.
55, 12, 9, 2, 4, 4, 4, 4, 2, 8, 6.
É o meu outro número de telefone.
E aqui vai vir a mensagem.
Olá, mundo.
Deixa eu pôr mais aqui na frente, né?
Vamos fazer bonitinho.
Vamos fazer o trabalho direito aqui, né?
Quando você apertar, ele vai chamar a API da Evolution.
Ó lá.
E fez o envio da mensagem, né?
Saiu desse celular aqui, veio pra esse outro celular aqui.
Então, assim, Luiz, como que eu sei que deu certo?
Porque a mensagem aqui, ó.
É a mensagem de mensagem enviada.
A mensagem fica como pending.
Ela é pending, pessoal.
Porque ela não tem aquele primeiro risquinho ainda.
A mensagem chegou no meu aparelho, ela deixa de ser pending.
Por onde que eu vou receber isso?
Lá pelo meu habit do vídeo passado, tá?
Então, lá.
Mandou a mensagem pra mim, pessoal.
Eu posso vir aqui, ó.
Eu posso enviar uma imagem.
Mesma coisa, pessoal.
A diferença é, a imagem aqui é uma URL, tá, gente?
Ou uma base 64.
O que você tiver aí.
Eu prefiro que você trabalhe com URLs.
Porque se você usar o base 64,
esse base 64 de uma imagem,
que é um base 64 bem grande,
ele vai ficar salvo no seu banco do NeyChene.
Então, se é uma imagem com mega,
vai ter no mínimo ali um mega de base 64
pra salvar no banco.
A URL, não.
Ele não baixa a imagem aqui.
Quem vai baixar a imagem lá é a Evolution, tá?
Então, sempre que der pra você usar uma URL,
usem uma URL, tá, gente?
Mesma coisa, ó.
Posso vir aqui, ó.
Marcação fantasma.
Isso aqui, pessoal, é aquele arrobazinho.
Caso você for enviar uma mensagem pra um grupo,
sabe como as pessoas odeiam?
Quando você manda mensagem pra grupo
e vem um arrobazinho na mensagem,
é esse cara aqui, ó.
Marcaçãozinha fantasma.
Fala o teste pra você ver, pessoal.
Se você tá de boa, ó.
Luiz, tô sossegado hoje.
Meu dia é maravilhoso, cara.
Nossa, assisti aqui, ó,
a série do Senhor dos Anéis.
Vi lá, legal.
Nossa, tá tudo certinho.
Tem problema?
Tô sem problema hoje.
Faz um teste, pessoal.
Entra num grupo do Clouderer,
um grupo de alguém assim,
manda mensagem lá com marcação fantasma.
Só pro seu dia ficar um pouquinho mais animado, pessoal.
Vai dar uma animaçãozinha legal ali
pro seu dia isso daí, tá?
Você vai receber um ratezinho?
Talvez vai, mas é pouco.
Mas é legal porque você vai ver os comentários,
você vai receber um monte de ofensa,
figurinhas pra você poder alimentar as suas figurinhas.
Então, legal, pessoal, assim,
a minha dica pra vocês é
evitem ao máximo usar isso daqui.
99% das pessoas tem que passar longe desse botão aqui, ó.
Enviar com marcação fantasma.
Quem que é o 1%?
É o dono do grupo.
O dono do grupo pode.
Concorda, pessoal?
Concorda que o dono...
Se você concorda,
comenta aqui depois na aula com a Luiz,
eu concordo que o dono do grupo,
ele pode enviar uma mensagem
com marcação fantasma.
Ou algum admin do grupo.
Ou alguma mensagem
que seja realmente muito importante.
Muito importante.
Fora esses três cenários, pessoal,
não usem esse botão aqui, tá?
Porque as pessoas não gostam.
Realmente elas não gostam.
E aí o seu dia vai ficar muito mais animado.
Você vai receber muitas mensagens
de parabéns, felicitações.
Fala o teste pra vocês verem.
Depois manda um grupo lá
com uma mensagenzinha
com essa marcaçãozinha
pra vocês verem como é que é.
Pessoal, envia áudio.
Mesma coisa.
É só colocar aqui a URL
ou o base64.
Super simples, pessoal.
O Node funciona
maravilhosamente igual
pra qualquer ação
que você for fazer.
Qualquer tipo de envio
de mensagem aqui, pessoal,
é igual.
Só uma enquete que muda, né?
O enquete eu vou vir aqui,
vou pôr o título da enquete
e eu posso vir aqui, ó,
e pôr as opções.
Então,
mais fácil,
mais simples, né?
também de trabalhar.
Então, pessoal,
é muito,
muito fácil
de você vir aqui
e utilizar.
Não tem segredo,
não tem que ler documentação,
não tem que conhecer
a API.
Você nem sabe
pra que endereço
que a API
que tá mandando, pessoal.
E a ideia de um Node
é porque você não saiba mesmo.
Luiz,
eu quero só usar, cara.
Eu só quero vir aqui
e viver minha vida.
Eu não quero.
Não me vem colocar.
Eu já tô fazendo
esse curso aqui, ó.
Eu não quero fazer
mais nenhum outro.
Eu entendo você
perfeitamente, pessoal.
Então,
esse Node aqui
é pra você.
Luiz,
mas eu gosto, cara.
Eu gosto de aprender,
eu gosto de fuçar,
eu gosto de quebrar as coisas,
arrumar,
eu gosto de trocar o braço
de um a mim
e pôr no outro.
Eu quando era criança,
eu desmontava a televisão,
colocava a antena
dentro da tela da televisão.
Talvez esse Node aqui
vai limitar você
porque ele só faz
o que tem aqui
pra ele poder fazer.
Na API,
eu consigo desenvolver
muito melhor
diversas ações aqui,
tá, gente?
Então, é aqui, ó.
Outra opção
que eu vou ter aqui.
aquelas de instância,
criar instância,
conectar instância.
Tudinho aqui, pessoal, ó.
Definir proxy,
olha que maravilhoso, pessoal.
Aqui, por exemplo, ó,
eu vou ter um,
legal,
esse de instância.
Cadê aqui, ó?
Esse aqui, ó.
Esse aqui é um uso
que eu faria.
Esse aqui eu faria,
pessoal.
Como que eu criaria aqui, ó.
Fazer só pra fugir
um pouco do meu roteiro aqui, ó.
Eu criaria uma Chrome,
um Schedule aqui,
Schedule.
Que dia que eu vou querer?
Vamos ver aqui, ó.
Da semana.
Toda sexta-feira.
Toda,
cadê aqui, ó.
Toda Friday.
Que horas?
Às 17 horas.
Cadê aqui, ó.
5 da tarde.
Então,
toda quinta-feira,
5 horas da tarde,
eu vou lá naquele meu WhatsApp,
naquele Evolution API,
eu vou vir aqui
na uma instância,
eu vou vir aqui
em definir presença,
e eu vou marcar
que eu estou indisponível
na minha instância pessoal.
Na segunda-feira de manhã,
eu volto lá e marco
que eu estou disponível de novo.
Então, pessoal,
bobeirinha.
Ó, um workflow com dois nodes.
Mas já fica legalzinho.
Sexta-feira à tarde,
ó, gente.
Não esquece.
Segunda-feira de manhã,
eu estou de volta, né?
Então, até pra você vir
no seu WhatsApp,
marcar lá o disponível
ou o indisponível,
ele ajuda você a fazer.
Muito mais simples,
muito mais fácil,
sem mexer uma vírgula de API,
sem ter que fazer nada, pessoal.
Eu só preenchi o nome
da minha instância aqui, ó.
Tá?
Então, não tem segredo,
realmente.
É um trabalho muito legal.
É um node bem simples.
Se você for olhar o código dele,
ele é um node muito simples,
mas ele é muito prático.
E ele é voltado
pra esse público.
O cara que não quer aprender mesmo,
o cara que não quer
ficar olhando Postman,
ele não quer aprender
node HTTP,
eu entendo, pessoal.
Tá certo.
Eu acho que toda fase,
eu acho que vai ter a fase
que vocês vão querer ter
realmente essas facilidades.
Luiz,
tô numa fase que eu quero,
cara,
eu preciso pra rodar.
Eu tenho que provar
pro meu cliente,
eu tenho que provar
pra mim mesmo
o que o NHN é pra mim.
Beleza.
Isso aqui, pessoal,
aqui é prova maior do que essa,
né?
Só que chega o dia seguinte,
chega a semana seguinte,
o mês seguinte,
eu falo assim,
nossa, Luiz,
cara,
tem um cliente ali,
cara,
aqui.
Se eu enviar a mensagem
e der erro,
eu tenho que fazer alguma coisa,
eu tenho que alertar ele
que aquela mensagem
não foi enviada,
porque pode ser um contrato,
uma automação de contrato,
não sei o que que é,
mas vamos supor que não pode,
vamos supor que não pode.
Não pode acontecer
de não enviar aquela mensagem.
Aí, pessoal,
esse node já não funciona,
já não é tão legal assim,
eu já prefiro ir pro node
HTTP.
Então,
eu acho que tudo, pessoal,
é tempo.
Com o tempo,
você vai ter necessidade
de aprender mais,
você vai,
um pouco,
entendendo que
quando você estudar,
quando você se formar,
quando você aprender algo,
melhora a sua vida,
você ganha produtividade,
você ganha conhecimento,
dorme mais tranquilo,
mas eu acho que no começo
a gente busca muito mais
apertar o botão ali
e resolver rápido.
Então,
vamos enxergar assim,
vamos fazer esse acordo,
pessoal.
Começa aqui,
começa aqui,
usa esse cara,
usa bastante esse node aqui,
não deu mais,
Luiz,
cara,
realmente,
eu preciso dinamicamente
setar parâmetros,
eu preciso fazer um controle
muito maior das coisas,
aí sim,
vai estudar API,
vai estudar o Postma,
o próximo vídeo é só sobre isso,
para que vocês poderem
aprender um pouco mais
também isso daí.
Então,
não vamos entender
como certo ou errado,
é tudo o momento
que você está.
A minha função aqui
é fazer o controle para vocês,
a função de vocês
é escolher melhor,
Luiz,
eu estou em uma fase
e eu quero aprender.
Beleza,
não quero aprender.
Beleza também,
pessoal,
cabe todo mundo aqui,
tá?
Então,
aqui,
pessoal,
está tranquilo?
Tem alguma dúvida,
pessoal?
Comenta,
é um node simples,
ele está em português,
é só você ler a tela
que você vai conseguir
utilizar ele,
mas caso tenha alguma dúvida,
pessoal,
comenta na aula aqui,
ou vai no suporte,
abre no suporte,
mas é super simples,
super fácil
de você vir aqui
arrastar uma informação,
vou até fazer um exemplo
aqui,
para não ficar
a aula sem esse exemplo.
então eu tenho aqui
qualquer node,
nesse qualquer node
eu vou ter
um telefone
que vai ser uma string
com o valor
55,
12,
9,
12,
4,
2,
2,
8,
6,
eu não sei o número
do telefone ainda,
só sei o número desse.
Então,
o que eu vou fazer aqui?
Vou vir aqui,
vou rodar,
Luiz,
eu tenho que jogar aqui
o número do contato,
pessoal,
clicou,
arrastou,
é isso pessoal,
é só isso daqui.
a mensagem,
você pode clicar aqui,
nesse botãozinho aqui
de baixo,
e vir aqui escrever.
Olá,
tudo bem?
Se você enviar o nome do cara
é melhor ainda,
né?
Aqui,
falamos da terra,
querido,
marciano,
olha lá.
Então,
pessoal,
simples,
não tenho que errar aqui,
não tenho que dar errado aqui,
tá?
Não pode errar o nome da instância,
né?
Então,
tenho que dar errado assim,
eu posso vir aqui para o ASDF,
eu não tenho essa instância,
se eu for mandar essa mensagem aqui,
ele vai falar que não tem,
a instância não existe.
Luiz,
como que eu sei mensagem de erro?
Como que eu sei que não deu errado?
Vai ficar assim pessoal,
vai ficar vermelho no NetN.
E aqui,
aqui,
está a mensagem de erro.
Quando você for fazer o seu print,
para pôr na nossa comunidade,
ou em qualquer outro lugar,
num grupo do WhatsApp,
onde eu estiver,
preciso de ajuda.
Pessoal,
não pega só um trechinho da tela,
tira a print,
isso aqui inteiro,
eu preciso ver
o que está entrando,
o que foi configurado,
e o que deu de errado.
Eu preciso ver essa tela inteira,
tá gente?
Se der,
melhor ainda,
clica aqui,
Other Info.
Aqui pode ter ainda mais coisa
para a gente poder ver.
Então pessoal,
qual que foi a mensagem?
É só ler.
404,
beleza?
Status,
404,
beleza?
Não encontrado,
beleza?
Olha aqui,
a instância
ASDF
não existe.
Fala,
nossa cara,
é verdade,
a minha instância
chama pessoal.
Só apertar agora aqui,
economizou um ticket,
economizou tempo todo mundo,
ficou mais esperto
para poder ficar mais,
entender como é que funciona
o erro.
Olha que maravilha
que foi esse erro,
pessoal.
Todo mundo que é feliz
que você aprendeu,
a melhor maneira de aprender
e aprender com o erro,
né?
É claro que melhor ainda
quando os outros,
né?
Pode ver,
pessoal,
que aqui eu coloquei
uma quebrinha de linha,
eu coloquei uma quebra de linha
daqui para cá
e mais uma daqui para cá.
Então eu tenho
duas quebras de linha.
Olha aqui a mensagem,
pessoal.
Olha aqui,
2 barra N,
barra N na programação
é quebra de linha.
Então,
olha lá,
tudo bem,
quebrei linha,
quebrei linha,
enviei aqui a mensagem,
tá gente?
Então ele vai respeitar
o que você colocar
naquele campo mensagem,
ele vai respeitar aqui
na hora de enviá-la
para a Evolution,
você vai receber a mensagem
com quebra de linha,
tá?
Então vai ficar
super,
super fácil para vocês,
tá?
Deixa eu só abrir aqui
para vocês verem
como é que eu recebi
essa mensagem.
Na verdade,
eu vou mostrar o celular
no qual eu mandei a mensagem,
mas dá para vocês terem uma ideia
sem problema nenhum,
tá?
Deixa eu pegar aqui.
Deixa eu compartilhar
aqui na tela
para vocês verem
só um minutinho.
Aqui, pessoal,
tá aqui a mensagem,
rolar mundo
que eu mandei hoje,
olha lá,
e a mensagem
aqui falamos da terra,
olha lá,
querido marciano,
então ele quebrou a linha,
viu que ele quebrou a linha ali,
então para vocês verem
que ele quebra a linha mesmo,
isso aqui é legal, pessoal,
é um tipo de coisa
que você coloca
e fica legal
aqui na sua mensagem,
tá?
Então,
super simples de fazer ali,
super fácil
de fazer isso daí,
lembrando sempre
que fica como um pending
porque você enviou a mensagem,
ele só não vai deixar
de ser pending
quando o marvado do aparelho
poder receber essa mensagem aqui.
Enquanto não receber,
essa mensagem é pending.
Se ele não enviar,
você não vê isso daqui,
você vê
aquele erro anterior ali,
tá, gente?
Super simples,
super fácil de funcionar,
tenho certeza
que vocês vão usar bastante
e a minha recomendação
é que vocês passem
um bom tempo
usando esse node aqui
antes de você ir
para o próximo vídeo ali
e usar a segunda técnica
que é vocês usarem
diretamente a API,
tá, gente?
Então,
fica atento aí,
super simples,
super fácil
de enviar mensagens
pela Evolution API.
