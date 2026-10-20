---
tipo: transcricao-aula
curso: Formação - Promova Web
especialista: Luiz Eduardo Oliveira Fonseca (Promovaweb)
modulo: "04. Automação WhatsApp"
submodulo: ""
tag: "#F385"
message_id: 387
tamanho_mb: 148.65
atualizado: 2026-10-19
---

# #F385 05. Configurando uma Instância da Evolution no Manager

- **Curso:** [[cursos/formacao-promova-web/CURSO|Formação - Promova Web (Luiz Eduardo Fonseca)]]
- **Módulo:** `04. Automação WhatsApp`
- **Tamanho do Arquivo Original:** `148.65 MB`
- **Cérebro de Referência:** [[cerebros_referencias/Luiz_Eduardo_Promovaweb/PERFIL_E_FRAMEWORKS|Dossiê Promovaweb]]
- **Voltar ao Índice:** [[cursos/formacao-promova-web/00_INDICE_FORMACAO_PROMOVA_WEB|Índice de Aulas]]

---

## ⏱️ Transcrição Detalhada com Carimbos de Tempo

[00:00 - 00:21] Pessoal, então aqui eu vou configurar com vocês uma instância do zero e eu quero passar para vocês também aqui uma pequena rotina para que vocês possam utilizar nessa versão 2 e espero que fique para vocês como um guia também para que vocês possam gerenciar da melhor maneira possível as instâncias de vocês aí.
[00:21 - 00:34] Então eu vou entrar aqui no manager, lembrando né gente que vocês vão entrar no manager sempre com API key global, então não tem como você entrar no manager ainda com API key de instância.
[00:34 - 00:51] Durante o processo da Evolution de você poder, como é que eu vou dizer assim, de desenvolvimento da Evolution, teve um período que podia sim entrar com API de instância, ele mostrava só a instância, depois eu devo se remover isso daí, agora por enquanto, por hora, só vai poder entrar com API key global.
[00:51 - 01:06] E aí pessoal, aquela aula que vocês já assistiram né, guarda com muito carinho e muito cuidado a sua API key global porque não é brincadeira tá gente, perdeu aquilo ali ou compartilhou, você corre sérios riscos mesmo tá.
[01:06 - 01:15] Então eu vou criar aqui uma instância, aqui nessa tela do manager, é uma tela vazia né, mas vocês caem aqui numa tela de instância, parece que realmente não tem nada aqui nessa tela.
[01:16 - 01:20] E quando você clicar aqui no nova instância, ele pergunta o nome da instância.
[01:20 - 01:28] Pessoal, a primeira regra, a principal regra, evitar assento, evitar espaço em branco, evitar tudo isso aí, vamos colocar tudo minúsculo tá.
[01:28 - 01:31] Então eu vou chamar aqui de atendimento.
[01:33 - 01:34] Então a minha instância no atendimento.
[01:35 - 01:48] E eu particularmente gosto de utilizar o nome da instância, literalmente com o departamento da empresa, caso de uma empresa que vai ter vários números né, ou o nome da pessoa, mas que o nome da instância pessoal identifique o que é esse número.
[01:48 - 01:55] Ah, é o telefone do Luiz, é o telefone da Grazi, é o telefone da Sara, é o atendimento, é o suporte, é o vendas.
[01:55 - 02:02] Fica mais fácil para você identificar tá, então vamos colocar um nome mais semântico, é o nome que faça mais sentido para vocês.
[02:03 - 02:13] Pessoal, aqui no canal, nós temos então esses dois canais que são os tradicionais né, a Evolution acabou de lançar esse terceiro canal aqui que é o seguinte, o Bails, é você usar API não oficial.
[02:14 - 02:17] Então eu vou pegar um celular e eu vou escanear um QR Code com ele.
[02:18 - 02:29] O WhatsApp Cloud API, esse daqui é para caso você for utilizar a API oficial, então a Evolution, tudo que tem na Evolution, vocês tem que pensar nela como um motor, tá.
[02:29 - 02:34] A gasolina é isso daqui ó, pode ser uma API não oficial ou pode ser uma API oficial.
[02:34 - 02:44] E tem também esse novo item, que ele é bem recente pessoal, que eu não usaria o WhatsApp, tá, é um chat genérico, vamos dizer assim.
[02:44 - 02:55] É uma API genérica, aonde você envia mensagens e recebe mensagens para você poder desenvolver um chat próprio seu, por exemplo, que não tem nenhum tipo de ligação com o WhatsApp.
[02:56 - 03:08] Então vamos entender pessoal, Bails é API não oficial, o WhatsApp Cloud API é API oficial e a Evolution que tá aqui, ela é um novo tipo de chat, vamos dizer assim.
[03:08 - 03:14] Que por enquanto não tá dentro do nosso curso, mas eu vou sim fazer com vocês mais pra frente um vídeo dele, tá.
[03:15 - 03:18] Pra quem quer desenvolver os próprios sistemas, tá bom.
[03:19 - 03:23] Aqui pessoal, você pode vir aqui e especificar esse token.
[03:23 - 03:25] Esse daqui é o token da instância.
[03:26 - 03:32] Então é com esse token aqui que você vai configurar, por exemplo, o seu NHN pra enviar mensagens.
[03:33 - 03:38] Geralmente, se você for fazer envio de mensagens, você usa esse token aqui.
[03:38 - 03:43] Então, eu tenho o token global e eu tenho esse daqui, tá, pra que vocês consigam entender.
[03:44 - 03:49] Aqui são dois tokens diferentes, já falei bastante com vocês sobre isso, tá.
[03:49 - 03:56] Então aqui a Evolution cria pra você aqui um token diferente, né, um hash grande aqui que vocês podem utilizar.
[03:56 - 04:02] Então assim que você criar aqui a instância, ela vai ficar disponível pra você aqui, né.
[04:02 - 04:06] E uma vez que ela tá disponível aqui, pessoal, vocês podem visualizar aqui o status dela.
[04:06 - 04:08] Eu posso vir aqui e apagar a instância.
[04:09 - 04:12] Esse botão é perigoso, porque quando você apagar, pessoal, ele apaga mesmo.
[04:12 - 04:16] Apaga lá o histórico do banco de dados, apaga as configurações que você fez.
[04:16 - 04:19] Então, sempre usar com cautela.
[04:19 - 04:25] Se você for oferecer o acesso pro cliente aqui da sua Evolution, instrui ele.
[04:25 - 04:29] Fala o cliente seguinte, cara, de tudo aqui, ó, só não aperta esse botão.
[04:30 - 04:33] Explica bem pra ele pra ele não poder apertar esse botão, tá, gente.
[04:33 - 04:36] Porque realmente vai dar um transtorninho pra vocês aí.
[04:37 - 04:41] Aqui de regra, né, pessoal, então eu posso copiar o meu token, eu posso ver o meu token, que é o token da instância.
[04:42 - 04:46] Então é importante, muito importante que vocês façam isso, tá.
[04:46 - 04:52] A primeira regra, pessoal, que eu queria passar pra vocês aqui, pra que vocês possam seguir, é a seguinte.
[04:52 - 04:55] Não conecte agora o telefone.
[04:56 - 05:01] Eu particularmente gosto de vir e fazer todas as configurações que eu preciso fazer.
[05:01 - 05:06] E por último, em última situação, eu vou conectar o meu aparelho.
[05:06 - 05:16] Então eu vou configurar proxy, eu vou fazer configurações gerais, eu vou configurar alguma integração, eu vou configurar o webhook, evento, seja lá o que for que você precise configurar.
[05:16 - 05:20] Primeiro eu configuro tudo, no final eu vou escanear o QR Code.
[05:21 - 05:23] Luiz, é obrigatório ser assim?
[05:23 - 05:25] Não, pessoal, mas é uma boa prática.
[05:25 - 05:35] Primeiro você faz todo o escaneamento aqui, você faz toda a configuração pra depois você vir aqui e fazer essa real conexão, tá.
[05:35 - 05:42] Então eu acho que é importante ter essa noção aqui pra vocês não entrarem fria, tá gente.
[05:43 - 05:49] Alguns webhooks que talvez você precise, você já precisa configurar primeiro pra depois usar o webhook.
[05:50 - 05:56] Então tem alguns detalhes que, se a gente for listar tudo, fica uma aula muito longa, é muita coisa pra vocês gravarem.
[05:57 - 06:01] Então de uso mesmo, de boa prática, configura tudo e depois conecta.
[06:01 - 06:04] A conexão vai ser sempre, sempre por último, tá.
[06:05 - 06:07] E aqui pessoal, ó, configurações gerais.
[06:07 - 06:10] Então vocês vão abrir aqui, vão vir aqui em configurações gerais.
[06:10 - 06:15] Pra quem tá usando em português, fica em configurações comportamento.
[06:16 - 06:19] Quem tá usando em inglês, fica em configuration settings, tá.
[06:20 - 06:24] Aqui pessoal, no settings, eu vou pôr em português que eu acho que vai ficar mais fácil.
[06:25 - 06:27] Ó, rejeitar chamadas.
[06:28 - 06:37] Falei pra vocês que quando a pessoa te ligar, né, ele vai automaticamente desligar a ligação, né, ele rejeita a ligação.
[06:37 - 06:42] E você pode configurar a mensagem aqui, que a pessoa vai receber de feedback do WhatsApp.
[06:42 - 06:46] Então pode ser que seja o seu caso de querer isso daí, tá.
[06:46 - 06:48] Só lembra pessoal, que qualquer ligação, tá.
[06:48 - 06:51] Qualquer ligação que você fizer, vai acontecer isso.
[06:52 - 06:58] E aqui pessoal, tem esse ignorar grupos, que também você precisa de uma, como é que eu vou dizer assim, uma...
[06:58 - 07:01] Uma certa precaução ao utilizar ele.
[07:01 - 07:05] Porque isso aqui pessoal, pode sobrecarregar demais.
[07:05 - 07:07] Mas demais mesmo o seu WhatsApp.
[07:07 - 07:11] Por exemplo pessoal, se a gente for pensar no dia a dia de um grupo.
[07:11 - 07:13] Vamos usar o exemplo do grupo da Promovweb.
[07:14 - 07:20] Ali pessoal, gira em torno, vai por, em média, 60 mensagens por dia, 80.
[07:20 - 07:22] É um pessoal que mexe pouco.
[07:22 - 07:26] É só quando tem alguma pergunta, mesmo que alguém vai lá a pergunta, tem dois, três que respondem.
[07:27 - 07:30] Às vezes tem um spanzinho ou outro lá de alguém fazendo algum tipo de anúncio, mas é pouca coisa.
[07:31 - 07:32] Então não atrapalha.
[07:32 - 07:34] Meu objetivo é fazer um grupo mesmo que não atrapalhe.
[07:35 - 07:39] Eu sei que quando você, quando tiver uma mensagem ali, vai valer a pena pra vocês olhar a mensagem.
[07:39 - 07:40] Não é um monte de bobeira.
[07:40 - 07:42] Não é gente querendo suporte o tempo inteiro.
[07:42 - 07:47] É um cuidado que eu tenho de selecionar um pouco também as pessoas que entram ali.
[07:48 - 07:49] Tem grupo que não é assim.
[07:49 - 07:51] Tem grupo que é na base da pancada.
[07:51 - 07:55] Você vai pôr mil pessoas lá dentro e os mil falam o dia inteiro.
[07:55 - 07:59] Você pega lançamento pessoal, tem grupo que é assim, grupo de faculdade, assim.
[07:59 - 08:04] Às vezes você está no mesmo número e entra no grupo da faculdade, que a galera, hoje é online, né?
[08:04 - 08:07] A minha esposa aqui tem 900 pessoas no grupo da faculdade.
[08:07 - 08:08] É o dia inteiro.
[08:08 - 08:10] 5, 6 mil mensagens por dia.
[08:11 - 08:12] Tudo as pessoas colocam ali.
[08:12 - 08:12] Tudo.
[08:13 - 08:13] O dia inteiro.
[08:14 - 08:16] Manhã, tarde, noite, madrugada.
[08:16 - 08:17] Tem gente naquele grupo.
[08:18 - 08:20] Imagina a Evolution recebendo isso.
[08:21 - 08:22] Atrapalha você.
[08:22 - 08:27] Então, pessoal, eu acho que seria interessante você cogitar, na medida do possível, é claro,
[08:27 - 08:29] de vocês ignorarem grupos.
[08:30 - 08:32] Luiz, mas eu vou, eu preciso do grupo, cara.
[08:32 - 08:33] Eu preciso ver grupo.
[08:34 - 08:34] Beleza.
[08:34 - 08:36] Se você precisa, pessoal, ótimo.
[08:36 - 08:39] Mais pra frente eu vou mostrar pra vocês algumas configurações legais.
[08:39 - 08:44] No chatbot, no typebot, que vocês podem fazer também pra ignorar grupos específicos.
[08:45 - 08:46] Mas aqui, pessoal, é assim.
[08:46 - 08:51] A regra é, não vai gerenciar grupo com a Evolution, ignora grupo.
[08:51 - 08:54] Você vai ter uma Evolution muito mais ágil, vamos dizer assim.
[08:55 - 09:01] Porque o grupo coloca um volume grande ali de requisições na API, tá?
[09:02 - 09:08] Pessoal, o sempre online também é importante que vocês sempre pensem se vale a pena, né?
[09:08 - 09:09] Ah, Luiz, eu vou pôr IA.
[09:09 - 09:12] Pessoal, com o IA eu acho que fica legal, com o bot fica legal.
[09:12 - 09:18] Porque a pessoa, uma hora da manhã vai mandar mensagem ali, aparece que você tá online, mas ela vai ter uma resposta do bot.
[09:19 - 09:21] Luiz, o meu atendimento, ele é mais humanizado.
[09:22 - 09:23] Aí já é ruim.
[09:23 - 09:27] Porque dá a intenção que você está online, mas você não quer responder a pessoa.
[09:27 - 09:31] E tem gente, pessoal, que é muito carente, fica enchendo o saco de mensagem lá mesmo.
[09:32 - 09:36] Então já é melhor que a pessoa veja que você não está online, pra ela entender que ela mandou uma mensagem.
[09:36 - 09:40] Você tá dormindo, você tem vida, você tem um monte de coisa pra fazer do seu dia aí.
[09:40 - 09:42] Assim que der, você vai responder ela.
[09:43 - 09:46] Então, esse sempre online aqui, pessoal, ficar atento, né?
[09:46 - 09:49] Se não vai gerar algum transtorno, de novo, né?
[09:49 - 09:54] Não é um problema técnico, é um problema de como é que as pessoas estão enxergando o seu atendimento.
[09:54 - 09:58] Se você for colocar bot, se você for colocar IA, perfeito, ficar online.
[09:59 - 10:00] A ideia é essa mesmo, né?
[10:00 - 10:03] A pessoa sabe que às duas da manhã ela pode perguntar ali, ela vai ter uma resposta.
[10:04 - 10:05] Não tem um ser humano lá respondendo ela.
[10:06 - 10:08] O visualizar, a mesma regra, né?
[10:08 - 10:10] Esse aqui dá briga demais, então, né?
[10:10 - 10:13] Até eu fiquei há um tempo com o meu aqui configurado.
[10:14 - 10:18] E, nossa, me deu do problema o pessoal de minha mãe mandando mensagem também.
[10:18 - 10:19] Pô, Luiz, você viu a mensagem de eu responder?
[10:19 - 10:20] Eu falei, mãe, não vi.
[10:21 - 10:24] Até que eu me toquei, até que eu tava revisando aqui o conteúdo do curso.
[10:25 - 10:27] Eu vi que eu marquei aqui pra visualizar a mensagem.
[10:27 - 10:28] Falei, nossa, é verdade, né?
[10:28 - 10:29] Eu tava lendo tudo o meu número.
[10:30 - 10:31] E eu não via, e eu até estranhava.
[10:32 - 10:34] Nossa, não tem ninguém falando comigo.
[10:35 - 10:38] Não era, as pessoas falavam e ficava lendo automático lá.
[10:38 - 10:40] Então, ficar atento.
[10:40 - 10:41] Tá, gente?
[10:42 - 10:43] Depende, é claro, de como é que você vai funcionar.
[10:44 - 10:47] Pra quem vai usar bot, pra quem vai usar IA, ok fazer isso daqui.
[10:47 - 10:53] Mas se o seu atendimento, ele é humanizado, o sempre online e o visualizar mensagem, fica esperto, tá?
[10:54 - 10:57] Pessoal, sincronizar o histórico completo.
[10:57 - 11:00] Assim que você ler o QR Code, né?
[11:00 - 11:01] Vamos marcar aqui, ó.
[11:01 - 11:06] Assim que você ler o QR Code, ele vai fazer essa sincronização inteira do histórico.
[11:06 - 11:10] Então, todas as mensagens do seu aparelho, ela vai vir pro banco da Evolution.
[11:11 - 11:12] Vai ficar ali no post-gris da Evolution.
[11:12 - 11:15] De novo, pessoal, você precisa disso?
[11:15 - 11:17] Luiz, eu preciso que tenha isso.
[11:17 - 11:17] Beleza.
[11:18 - 11:20] Luiz, pra mim, tanto faz o histórico.
[11:20 - 11:21] Eu não preciso do histórico.
[11:22 - 11:24] Então, opta por não sincronizar, tá, gente?
[11:25 - 11:26] Lembra que vai ocupar espaço.
[11:26 - 11:30] Lembra que, dependendo do tamanho do número, pode ser mensagem pra caramba.
[11:31 - 11:33] Então, ficar atento a esses detalhezinhos.
[11:33 - 11:37] A gente economiza em máquina, a gente economiza com memória, a gente economiza com disco,
[11:37 - 11:38] a gente economiza com CPU.
[11:39 - 11:40] Ainda quer sincronizar o histórico inteiro.
[11:41 - 11:43] Então, acho que tem que pensar um pouco aqui, pessoal.
[11:44 - 11:49] Gastar um tempo aí pensando até onde vale a pena e se vale a pena fazer isso daqui mesmo, tá?
[11:50 - 11:53] E aqui, pessoal, é marcar os status como visualizados também, né?
[11:53 - 11:57] Pelo menos fica lá, não fica aquela bordinha verde no status, né?
[11:57 - 12:00] Então, a maneira de você usar aí.
[12:00 - 12:05] Eu, pessoal, no meu dia a dia aqui eu uso assim, mas cada um de vocês não vai me copiar.
[12:05 - 12:16] Vocês vão pensar no seu negócio, pensar nesse número específico pra poder vir aqui e decidir qual opção que vai marcar, tá?
[12:16 - 12:18] Daqui a pouquinho a gente vai falar sobre proxy, mas é importante.
[12:19 - 12:24] E aí, pessoal, vocês vão chegar aqui nos eventos, né?
[12:24 - 12:34] Que também é um ponto importante pra que vocês possam configurar antes de habilitar, antes de conectar o QR Code aqui, antes de conectar o aparelho.
[12:34 - 12:36] Você precisa de webhook?
[12:36 - 12:37] E aí, pessoal, de novo, tá?
[12:37 - 12:39] Não é uma campanha contra, não, mas...
[12:40 - 12:43] Eu sou o webhook e o rabbit, eu sou do time do rabbit.
[12:44 - 12:47] Geralmente, você vai querer o webhook quando você precisa de algo mais em tempo real.
[12:48 - 12:51] Então, Luiz, eu preciso, cara, que seja em tempo real.
[12:51 - 12:52] Então, vai ter que ser o webhook.
[12:52 - 12:56] O webhook, ele pingou ali, você já pode executar uma ação com ele.
[12:56 - 13:01] Luiz, eu só quero fazer estatística, eu quero salvar no banco, eu quero salvar no CRM, eu quero registrar lá que a pessoa falou comigo.
[13:02 - 13:07] Eu quero atualizar um campo lá de última data de conversa, última mensagem recebida no meu Maltic.
[13:08 - 13:10] Aí, beleza, usar o rabbit vai ser assíncrono.
[13:11 - 13:15] O dia vai passando, ele vai rodando essas mensagens pra vocês aí, tá?
[13:16 - 13:18] Mas é importante entender, será que precisa?
[13:19 - 13:25] E tanto no rabbit quanto no webhook, pessoal, vocês vão ter que vir aqui e escolher o que vocês querem.
[13:25 - 13:29] Então, no rabbit, por exemplo, quais são os webhooks, né?
[13:29 - 13:32] Vou usar o recurso, você vai vir aqui e vai ativar, tá?
[13:32 - 13:38] Você vai ativar o rabbit, por exemplo, e vai vir aqui, ó, e vai escolher quais são os eventos que vocês querem.
[13:38 - 13:40] O mesmo pro webhook, tá?
[13:41 - 13:49] Vou usar o webhook, vou, informa aqui a URL dele, ativa o webhook e escolhe quais são os eventos que vocês querem receber.
[13:49 - 13:57] E a Evolution, assim que acontecer esse evento, ou ela te envia o webhook, ou ela te envia ali, ela coloca a mensagem na fila do rabbit pra você.
[13:58 - 14:00] Então, é um ponto importante.
[14:00 - 14:00] De novo, tá?
[14:00 - 14:01] Faz isso antes.
[14:02 - 14:07] Isso daqui, pessoal, tanto a configuração do webhook quanto do rabbit e o comportamento aqui, ó,
[14:07 - 14:13] eu posso perfeitamente fazer depois que eu escaneei o QR Code, depois que eu conectei o número.
[14:13 - 14:17] Mas eu queria pra vocês, pensar um pouco mais antes de agir, né?
[14:17 - 14:18] Então, pensa um pouquinho mais.
[14:19 - 14:28] Antes de conectar, antes do cliente escanear lá o QR Code, antes de eu colocar o time pra jogar, eu vou vir aqui, eu já vou definir isso aqui antes, ó, pra não ter dor de cabeça.
[14:29 - 14:35] Porque depois que você conectou o número, você viu que começou a chover o webhook, chover rabbit, aí já travou o servidor.
[14:36 - 14:39] Então, de novo, pessoal, pensar um pouquinho antes aqui, tá?
[14:40 - 14:43] E o mesmo vale pras integrações.
[14:43 - 14:46] Ao longo do curso, a gente vai configurar cada uma delas, né?
[14:46 - 14:49] O chat útil, o typebot, o open ID, o DeFi, né?
[14:49 - 14:56] Talvez o Flowise, entre o Flowise também, pode ser que eu ponha o Flowise, esse bot Evolution fica mais pra frente, porque isso aqui é muito novo, pessoal.
[14:56 - 15:00] Eu tenho que pensar até em casos de uso pra ele, mas vai ter também, tá?
[15:00 - 15:01] Pra ficar tranquilo que vamos falar dele também.
[15:02 - 15:07] Mas eu já gosto de vir aqui configurar antes de conectar também, né?
[15:07 - 15:08] É um critério seu, pessoal.
[15:08 - 15:10] É uma dica eu dou pra vocês a fazer isso, você não precisa.
[15:11 - 15:14] Luiz, já tem o número configurado rodando já há um bom tempo.
[15:14 - 15:16] Posso vir e pôr o chat útil?
[15:16 - 15:17] Pode, pessoal.
[15:17 - 15:19] O legal da Evolution é isso, tá?
[15:19 - 15:22] Você pode começar como você quer e depois você vai arrumando.
[15:23 - 15:27] Eu já prefiro pensar um pouquinho e já começar um pouco melhor.
[15:27 - 15:30] Já começar um pouco mais organizado, um pouco mais configurado aqui, tá?
[15:31 - 15:39] Então, essa daqui é a dica pra vocês, pra que vocês possam pensar um pouco mais antes de vir e escanear o QR Code.
[15:40 - 15:43] Principalmente, pessoal, se for um número de clientes, um número de terceiro,
[15:43 - 15:46] uma pessoa que às vezes você não tá nem vendo fisicamente, tá numa cálcula,
[15:47 - 15:53] Então, pensar mais antes de vir aqui e fazer a conexão do número, tá?

---

## 📄 Transcrição Integral Contínua

Pessoal, então aqui eu vou configurar com vocês uma instância do zero e eu quero passar para vocês também aqui uma pequena rotina para que vocês possam utilizar nessa versão 2 e espero que fique para vocês como um guia também para que vocês possam gerenciar da melhor maneira possível as instâncias de vocês aí.
Então eu vou entrar aqui no manager, lembrando né gente que vocês vão entrar no manager sempre com API key global, então não tem como você entrar no manager ainda com API key de instância.
Durante o processo da Evolution de você poder, como é que eu vou dizer assim, de desenvolvimento da Evolution, teve um período que podia sim entrar com API de instância, ele mostrava só a instância, depois eu devo se remover isso daí, agora por enquanto, por hora, só vai poder entrar com API key global.
E aí pessoal, aquela aula que vocês já assistiram né, guarda com muito carinho e muito cuidado a sua API key global porque não é brincadeira tá gente, perdeu aquilo ali ou compartilhou, você corre sérios riscos mesmo tá.
Então eu vou criar aqui uma instância, aqui nessa tela do manager, é uma tela vazia né, mas vocês caem aqui numa tela de instância, parece que realmente não tem nada aqui nessa tela.
E quando você clicar aqui no nova instância, ele pergunta o nome da instância.
Pessoal, a primeira regra, a principal regra, evitar assento, evitar espaço em branco, evitar tudo isso aí, vamos colocar tudo minúsculo tá.
Então eu vou chamar aqui de atendimento.
Então a minha instância no atendimento.
E eu particularmente gosto de utilizar o nome da instância, literalmente com o departamento da empresa, caso de uma empresa que vai ter vários números né, ou o nome da pessoa, mas que o nome da instância pessoal identifique o que é esse número.
Ah, é o telefone do Luiz, é o telefone da Grazi, é o telefone da Sara, é o atendimento, é o suporte, é o vendas.
Fica mais fácil para você identificar tá, então vamos colocar um nome mais semântico, é o nome que faça mais sentido para vocês.
Pessoal, aqui no canal, nós temos então esses dois canais que são os tradicionais né, a Evolution acabou de lançar esse terceiro canal aqui que é o seguinte, o Bails, é você usar API não oficial.
Então eu vou pegar um celular e eu vou escanear um QR Code com ele.
O WhatsApp Cloud API, esse daqui é para caso você for utilizar a API oficial, então a Evolution, tudo que tem na Evolution, vocês tem que pensar nela como um motor, tá.
A gasolina é isso daqui ó, pode ser uma API não oficial ou pode ser uma API oficial.
E tem também esse novo item, que ele é bem recente pessoal, que eu não usaria o WhatsApp, tá, é um chat genérico, vamos dizer assim.
É uma API genérica, aonde você envia mensagens e recebe mensagens para você poder desenvolver um chat próprio seu, por exemplo, que não tem nenhum tipo de ligação com o WhatsApp.
Então vamos entender pessoal, Bails é API não oficial, o WhatsApp Cloud API é API oficial e a Evolution que tá aqui, ela é um novo tipo de chat, vamos dizer assim.
Que por enquanto não tá dentro do nosso curso, mas eu vou sim fazer com vocês mais pra frente um vídeo dele, tá.
Pra quem quer desenvolver os próprios sistemas, tá bom.
Aqui pessoal, você pode vir aqui e especificar esse token.
Esse daqui é o token da instância.
Então é com esse token aqui que você vai configurar, por exemplo, o seu NHN pra enviar mensagens.
Geralmente, se você for fazer envio de mensagens, você usa esse token aqui.
Então, eu tenho o token global e eu tenho esse daqui, tá, pra que vocês consigam entender.
Aqui são dois tokens diferentes, já falei bastante com vocês sobre isso, tá.
Então aqui a Evolution cria pra você aqui um token diferente, né, um hash grande aqui que vocês podem utilizar.
Então assim que você criar aqui a instância, ela vai ficar disponível pra você aqui, né.
E uma vez que ela tá disponível aqui, pessoal, vocês podem visualizar aqui o status dela.
Eu posso vir aqui e apagar a instância.
Esse botão é perigoso, porque quando você apagar, pessoal, ele apaga mesmo.
Apaga lá o histórico do banco de dados, apaga as configurações que você fez.
Então, sempre usar com cautela.
Se você for oferecer o acesso pro cliente aqui da sua Evolution, instrui ele.
Fala o cliente seguinte, cara, de tudo aqui, ó, só não aperta esse botão.
Explica bem pra ele pra ele não poder apertar esse botão, tá, gente.
Porque realmente vai dar um transtorninho pra vocês aí.
Aqui de regra, né, pessoal, então eu posso copiar o meu token, eu posso ver o meu token, que é o token da instância.
Então é importante, muito importante que vocês façam isso, tá.
A primeira regra, pessoal, que eu queria passar pra vocês aqui, pra que vocês possam seguir, é a seguinte.
Não conecte agora o telefone.
Eu particularmente gosto de vir e fazer todas as configurações que eu preciso fazer.
E por último, em última situação, eu vou conectar o meu aparelho.
Então eu vou configurar proxy, eu vou fazer configurações gerais, eu vou configurar alguma integração, eu vou configurar o webhook, evento, seja lá o que for que você precise configurar.
Primeiro eu configuro tudo, no final eu vou escanear o QR Code.
Luiz, é obrigatório ser assim?
Não, pessoal, mas é uma boa prática.
Primeiro você faz todo o escaneamento aqui, você faz toda a configuração pra depois você vir aqui e fazer essa real conexão, tá.
Então eu acho que é importante ter essa noção aqui pra vocês não entrarem fria, tá gente.
Alguns webhooks que talvez você precise, você já precisa configurar primeiro pra depois usar o webhook.
Então tem alguns detalhes que, se a gente for listar tudo, fica uma aula muito longa, é muita coisa pra vocês gravarem.
Então de uso mesmo, de boa prática, configura tudo e depois conecta.
A conexão vai ser sempre, sempre por último, tá.
E aqui pessoal, ó, configurações gerais.
Então vocês vão abrir aqui, vão vir aqui em configurações gerais.
Pra quem tá usando em português, fica em configurações comportamento.
Quem tá usando em inglês, fica em configuration settings, tá.
Aqui pessoal, no settings, eu vou pôr em português que eu acho que vai ficar mais fácil.
Ó, rejeitar chamadas.
Falei pra vocês que quando a pessoa te ligar, né, ele vai automaticamente desligar a ligação, né, ele rejeita a ligação.
E você pode configurar a mensagem aqui, que a pessoa vai receber de feedback do WhatsApp.
Então pode ser que seja o seu caso de querer isso daí, tá.
Só lembra pessoal, que qualquer ligação, tá.
Qualquer ligação que você fizer, vai acontecer isso.
E aqui pessoal, tem esse ignorar grupos, que também você precisa de uma, como é que eu vou dizer assim, uma...
Uma certa precaução ao utilizar ele.
Porque isso aqui pessoal, pode sobrecarregar demais.
Mas demais mesmo o seu WhatsApp.
Por exemplo pessoal, se a gente for pensar no dia a dia de um grupo.
Vamos usar o exemplo do grupo da Promovweb.
Ali pessoal, gira em torno, vai por, em média, 60 mensagens por dia, 80.
É um pessoal que mexe pouco.
É só quando tem alguma pergunta, mesmo que alguém vai lá a pergunta, tem dois, três que respondem.
Às vezes tem um spanzinho ou outro lá de alguém fazendo algum tipo de anúncio, mas é pouca coisa.
Então não atrapalha.
Meu objetivo é fazer um grupo mesmo que não atrapalhe.
Eu sei que quando você, quando tiver uma mensagem ali, vai valer a pena pra vocês olhar a mensagem.
Não é um monte de bobeira.
Não é gente querendo suporte o tempo inteiro.
É um cuidado que eu tenho de selecionar um pouco também as pessoas que entram ali.
Tem grupo que não é assim.
Tem grupo que é na base da pancada.
Você vai pôr mil pessoas lá dentro e os mil falam o dia inteiro.
Você pega lançamento pessoal, tem grupo que é assim, grupo de faculdade, assim.
Às vezes você está no mesmo número e entra no grupo da faculdade, que a galera, hoje é online, né?
A minha esposa aqui tem 900 pessoas no grupo da faculdade.
É o dia inteiro.
5, 6 mil mensagens por dia.
Tudo as pessoas colocam ali.
Tudo.
O dia inteiro.
Manhã, tarde, noite, madrugada.
Tem gente naquele grupo.
Imagina a Evolution recebendo isso.
Atrapalha você.
Então, pessoal, eu acho que seria interessante você cogitar, na medida do possível, é claro,
de vocês ignorarem grupos.
Luiz, mas eu vou, eu preciso do grupo, cara.
Eu preciso ver grupo.
Beleza.
Se você precisa, pessoal, ótimo.
Mais pra frente eu vou mostrar pra vocês algumas configurações legais.
No chatbot, no typebot, que vocês podem fazer também pra ignorar grupos específicos.
Mas aqui, pessoal, é assim.
A regra é, não vai gerenciar grupo com a Evolution, ignora grupo.
Você vai ter uma Evolution muito mais ágil, vamos dizer assim.
Porque o grupo coloca um volume grande ali de requisições na API, tá?
Pessoal, o sempre online também é importante que vocês sempre pensem se vale a pena, né?
Ah, Luiz, eu vou pôr IA.
Pessoal, com o IA eu acho que fica legal, com o bot fica legal.
Porque a pessoa, uma hora da manhã vai mandar mensagem ali, aparece que você tá online, mas ela vai ter uma resposta do bot.
Luiz, o meu atendimento, ele é mais humanizado.
Aí já é ruim.
Porque dá a intenção que você está online, mas você não quer responder a pessoa.
E tem gente, pessoal, que é muito carente, fica enchendo o saco de mensagem lá mesmo.
Então já é melhor que a pessoa veja que você não está online, pra ela entender que ela mandou uma mensagem.
Você tá dormindo, você tem vida, você tem um monte de coisa pra fazer do seu dia aí.
Assim que der, você vai responder ela.
Então, esse sempre online aqui, pessoal, ficar atento, né?
Se não vai gerar algum transtorno, de novo, né?
Não é um problema técnico, é um problema de como é que as pessoas estão enxergando o seu atendimento.
Se você for colocar bot, se você for colocar IA, perfeito, ficar online.
A ideia é essa mesmo, né?
A pessoa sabe que às duas da manhã ela pode perguntar ali, ela vai ter uma resposta.
Não tem um ser humano lá respondendo ela.
O visualizar, a mesma regra, né?
Esse aqui dá briga demais, então, né?
Até eu fiquei há um tempo com o meu aqui configurado.
E, nossa, me deu do problema o pessoal de minha mãe mandando mensagem também.
Pô, Luiz, você viu a mensagem de eu responder?
Eu falei, mãe, não vi.
Até que eu me toquei, até que eu tava revisando aqui o conteúdo do curso.
Eu vi que eu marquei aqui pra visualizar a mensagem.
Falei, nossa, é verdade, né?
Eu tava lendo tudo o meu número.
E eu não via, e eu até estranhava.
Nossa, não tem ninguém falando comigo.
Não era, as pessoas falavam e ficava lendo automático lá.
Então, ficar atento.
Tá, gente?
Depende, é claro, de como é que você vai funcionar.
Pra quem vai usar bot, pra quem vai usar IA, ok fazer isso daqui.
Mas se o seu atendimento, ele é humanizado, o sempre online e o visualizar mensagem, fica esperto, tá?
Pessoal, sincronizar o histórico completo.
Assim que você ler o QR Code, né?
Vamos marcar aqui, ó.
Assim que você ler o QR Code, ele vai fazer essa sincronização inteira do histórico.
Então, todas as mensagens do seu aparelho, ela vai vir pro banco da Evolution.
Vai ficar ali no post-gris da Evolution.
De novo, pessoal, você precisa disso?
Luiz, eu preciso que tenha isso.
Beleza.
Luiz, pra mim, tanto faz o histórico.
Eu não preciso do histórico.
Então, opta por não sincronizar, tá, gente?
Lembra que vai ocupar espaço.
Lembra que, dependendo do tamanho do número, pode ser mensagem pra caramba.
Então, ficar atento a esses detalhezinhos.
A gente economiza em máquina, a gente economiza com memória, a gente economiza com disco,
a gente economiza com CPU.
Ainda quer sincronizar o histórico inteiro.
Então, acho que tem que pensar um pouco aqui, pessoal.
Gastar um tempo aí pensando até onde vale a pena e se vale a pena fazer isso daqui mesmo, tá?
E aqui, pessoal, é marcar os status como visualizados também, né?
Pelo menos fica lá, não fica aquela bordinha verde no status, né?
Então, a maneira de você usar aí.
Eu, pessoal, no meu dia a dia aqui eu uso assim, mas cada um de vocês não vai me copiar.
Vocês vão pensar no seu negócio, pensar nesse número específico pra poder vir aqui e decidir qual opção que vai marcar, tá?
Daqui a pouquinho a gente vai falar sobre proxy, mas é importante.
E aí, pessoal, vocês vão chegar aqui nos eventos, né?
Que também é um ponto importante pra que vocês possam configurar antes de habilitar, antes de conectar o QR Code aqui, antes de conectar o aparelho.
Você precisa de webhook?
E aí, pessoal, de novo, tá?
Não é uma campanha contra, não, mas...
Eu sou o webhook e o rabbit, eu sou do time do rabbit.
Geralmente, você vai querer o webhook quando você precisa de algo mais em tempo real.
Então, Luiz, eu preciso, cara, que seja em tempo real.
Então, vai ter que ser o webhook.
O webhook, ele pingou ali, você já pode executar uma ação com ele.
Luiz, eu só quero fazer estatística, eu quero salvar no banco, eu quero salvar no CRM, eu quero registrar lá que a pessoa falou comigo.
Eu quero atualizar um campo lá de última data de conversa, última mensagem recebida no meu Maltic.
Aí, beleza, usar o rabbit vai ser assíncrono.
O dia vai passando, ele vai rodando essas mensagens pra vocês aí, tá?
Mas é importante entender, será que precisa?
E tanto no rabbit quanto no webhook, pessoal, vocês vão ter que vir aqui e escolher o que vocês querem.
Então, no rabbit, por exemplo, quais são os webhooks, né?
Vou usar o recurso, você vai vir aqui e vai ativar, tá?
Você vai ativar o rabbit, por exemplo, e vai vir aqui, ó, e vai escolher quais são os eventos que vocês querem.
O mesmo pro webhook, tá?
Vou usar o webhook, vou, informa aqui a URL dele, ativa o webhook e escolhe quais são os eventos que vocês querem receber.
E a Evolution, assim que acontecer esse evento, ou ela te envia o webhook, ou ela te envia ali, ela coloca a mensagem na fila do rabbit pra você.
Então, é um ponto importante.
De novo, tá?
Faz isso antes.
Isso daqui, pessoal, tanto a configuração do webhook quanto do rabbit e o comportamento aqui, ó,
eu posso perfeitamente fazer depois que eu escaneei o QR Code, depois que eu conectei o número.
Mas eu queria pra vocês, pensar um pouco mais antes de agir, né?
Então, pensa um pouquinho mais.
Antes de conectar, antes do cliente escanear lá o QR Code, antes de eu colocar o time pra jogar, eu vou vir aqui, eu já vou definir isso aqui antes, ó, pra não ter dor de cabeça.
Porque depois que você conectou o número, você viu que começou a chover o webhook, chover rabbit, aí já travou o servidor.
Então, de novo, pessoal, pensar um pouquinho antes aqui, tá?
E o mesmo vale pras integrações.
Ao longo do curso, a gente vai configurar cada uma delas, né?
O chat útil, o typebot, o open ID, o DeFi, né?
Talvez o Flowise, entre o Flowise também, pode ser que eu ponha o Flowise, esse bot Evolution fica mais pra frente, porque isso aqui é muito novo, pessoal.
Eu tenho que pensar até em casos de uso pra ele, mas vai ter também, tá?
Pra ficar tranquilo que vamos falar dele também.
Mas eu já gosto de vir aqui configurar antes de conectar também, né?
É um critério seu, pessoal.
É uma dica eu dou pra vocês a fazer isso, você não precisa.
Luiz, já tem o número configurado rodando já há um bom tempo.
Posso vir e pôr o chat útil?
Pode, pessoal.
O legal da Evolution é isso, tá?
Você pode começar como você quer e depois você vai arrumando.
Eu já prefiro pensar um pouquinho e já começar um pouco melhor.
Já começar um pouco mais organizado, um pouco mais configurado aqui, tá?
Então, essa daqui é a dica pra vocês, pra que vocês possam pensar um pouco mais antes de vir e escanear o QR Code.
Principalmente, pessoal, se for um número de clientes, um número de terceiro,
uma pessoa que às vezes você não tá nem vendo fisicamente, tá numa cálcula,
Então, pensar mais antes de vir aqui e fazer a conexão do número, tá?
