---
tipo: transcricao-aula
curso: Formação - Promova Web
especialista: Luiz Eduardo Oliveira Fonseca (Promovaweb)
modulo: "02. Setup das Aplicações"
submodulo: "6. Chatwoot"
tag: "#F097"
message_id: 99
tamanho_mb: 152.02
atualizado: 2026-10-19
---

# #F097 71. Configurações do Stack do Editor

- **Curso:** [[cursos/formacao-promova-web/CURSO|Formação - Promova Web (Luiz Eduardo Fonseca)]]
- **Módulo:** `02. Setup das Aplicações` | **Submódulo:** `6. Chatwoot`
- **Tamanho do Arquivo Original:** `152.02 MB`
- **Cérebro de Referência:** [[cerebros_referencias/Luiz_Eduardo_Promovaweb/PERFIL_E_FRAMEWORKS|Dossiê Promovaweb]]
- **Voltar ao Índice:** [[cursos/formacao-promova-web/00_INDICE_FORMACAO_PROMOVA_WEB|Índice de Aulas]]

---

## ⏱️ Transcrição Detalhada com Carimbos de Tempo

[00:00 - 00:07] Pessoal, então eu vou passar aqui com vocês pelo stack do Chatwooch, eu vou começar aqui pelo admin, tá bom?
[00:07 - 00:11] Então está disponível aqui na aula para vocês o stack do admin.
[00:11 - 00:17] Pessoal, aqui no Chatwooch eu vou ter então esse serviço chamado Chatwooch Admin.
[00:18 - 00:27] No Chatwooch Admin, pessoal, a ideia de ter esse admin aqui é que ele vai ser a interface web no qual eu vou acessar o Chatwooch, tá bom?
[00:27 - 00:31] E aqui eu vou ter o Docker Hub dele com as versões, tá?
[00:31 - 00:34] Então eu vou abrir aqui para vocês verem, vamos abrir aqui o Docker Hub.
[00:36 - 00:39] Então ele vai ter, pessoal, olha só que legal que são as tags do Chatwooch, né?
[00:39 - 00:44] Eu vou ter uma develop, essa develop, pessoal, ela é constantemente atualizada com versões beta.
[00:45 - 00:48] Eu vou ter a latest, que eu não recomendo que vocês usem, né?
[00:48 - 00:49] Vocês sabem por quê?
[00:49 - 00:52] Porque a late, pessoal, hoje é a versão 3.
[00:52 - 00:56] Daqui a pouco sai o Chatwooch 4, por exemplo, ele vai virar latest.
[00:56 - 00:58] E pode ser que não seja compatível.
[00:58 - 01:03] Ou então pode ser que sai uma versão no Chatwooch e você não quer atualizar porque tem um bug,
[01:03 - 01:07] ou porque não é a hora, ou porque está muito movimentado e você não quer parar a aplicação.
[01:08 - 01:11] Então eu vou recomendar, pessoal, sempre que vocês usem,
[01:11 - 01:14] essa tag aqui, ó, de versão.
[01:15 - 01:19] No caso do Chatwooch, pessoal, tem aqui, ó, V3.10.2, tá vendo?
[01:19 - 01:23] Então eu recomendo que vocês usem nesse formato aqui.
[01:23 - 01:27] Então eu vou copiar aqui essa tag e eu vou colocar na minha imagem, ó.
[01:27 - 01:33] Então vai ficar Chatwooch barra Chatwooch dois pontos V3.10.2.
[01:34 - 01:36] Assim fica mais fácil pra você rodar.
[01:37 - 01:43] Pessoal, aqui você pode ver que existe a imagem do Chatwooch e a imagem CE, que tem um CE no final.
[01:43 - 01:46] Essa CE aqui, pessoal, é a Community Edition.
[01:46 - 01:51] É uma versão um pouquinho mais reduzida do Chatwooch, que tem algumas coisinhas que não tem na versão Enterprise dele, tá?
[01:52 - 01:58] Pra você, caso, mesmo como você não tem uma licença dele, tanto faz qual imagem que vocês usem, tá?
[01:58 - 02:03] Mas se vocês usarem a versão CE, vocês estão mais dentro do padrão, vamos dizer assim, né?
[02:03 - 02:05] Que é a versão Community Edition dele, tá bom?
[02:06 - 02:10] Então vai ficar Chatwooch barra Chatwooch 3.10.2.
[02:10 - 02:17] Quando você estiver assistindo esse vídeo, você vai ver qual é a versão que está aí, que você está assistindo, e você vai usar a versão mais recente, tá, gente?
[02:17 - 02:21] Lembrando, tá, eu estou gravando agora, então, essa é a versão que está aqui.
[02:21 - 02:27] No futuro aí, você que está assistindo, é só você acompanhar que versão que está aí, quando você estiver assistindo, e você coloca ela, tá?
[02:27 - 02:34] Só evita de utilizar a Latest e a Develop, pra você não ter uma surpresa ali, ou ter um upgrade indesejado que você não queira, tá?
[02:35 - 02:43] Pessoal, o Command dele é diferente também, porque nesse caso, eu vou ter dois serviços, e os dois serviços usam a mesma imagem.
[02:43 - 02:49] Assim como acontece no NATN, eu tenho uma imagem só, e eu inicio três serviços pela mesma imagem.
[02:49 - 02:55] O Typebot já é diferente, o Typebot, eu já vou ter uma imagem pra cada serviço, tá?
[02:55 - 03:00] No caso do Chatwooch aqui, é uma imagem pros dois serviços, o que vai mudar no caso aqui é o Command.
[03:01 - 03:05] Então, esse Command e o Entry Point, esses dois aqui numa imagem.
[03:05 - 03:11] Nessa imagem, inicio a versão web, e no outro serviço vai iniciar o Sidekick, tá bom?
[03:11 - 03:14] Então, não precisa mexer aqui nesse Command.
[03:15 - 03:21] Pessoal, eu vou colocar um volume aqui, mas no nosso caso, aqui no nosso curso, eu vou usar esse volume só pra arquivos temporários, tá?
[03:22 - 03:30] Mas a gente vai utilizar o Minion, então, tudo que foi enviado pro Chatwooch vai ficar salvo no Minion, não vai ficar salvo no volume dele, tá?
[03:30 - 03:34] Eu só vou deixar aqui mesmo, pra poder ele ficar como um cache, tá bom? Da aplicação.
[03:35 - 03:40] Aqui você vai definir a rede dele, então no nosso curso atual, é Network Swarm Public, tá?
[03:41 - 03:43] Lembrando que nos cursos anteriores, era só Network Public.
[03:44 - 03:49] E caso você tenha que customizar a sua rede, é só você ver o nome da rede aí, lembrando, né?
[03:49 - 03:50] Luiz, vamos mudar o nome da rede.
[03:51 - 03:54] Tem que mudar aqui em cima, e também tem que mudar aqui embaixo, ó.
[03:55 - 03:57] Em Networks, tem que estar com o mesmo nome ali, tá?
[03:58 - 04:01] E aqui, pessoal, a gente chega nas variáveis de ambiente do Chatwooch.
[04:02 - 04:05] E nas temas simples, não são muitas variáveis, tá?
[04:05 - 04:13] Inclusive, aqui no caso, pessoal, ó, essas 1, 2, 3, 4, essas 4 primeiras variáveis, hoje em dia, elas não têm muita função.
[04:14 - 04:17] Eu vou deixar aqui mais como documentação mesmo pra vocês, tá?
[04:17 - 04:20] Mas aqui, ó, tem essa Secret Key Base.
[04:21 - 04:24] De novo, pessoal, falando com vocês, já conversamos sobre esse assunto.
[04:25 - 04:31] Eu sei que tá muito batido, mas eu tenho que falar com vocês, mantenham a cópia do seu stack na sua máquina.
[04:32 - 04:38] Uma vez que você configurou o seu Secret Key Base, você não pode mais mexer nele, tá bom?
[04:38 - 04:41] Lembrando, pessoal, não pode mais mexer nele.
[04:42 - 04:43] Luiz, mas por quê?
[04:43 - 04:50] Porque essa chave aí, ela é usada pra criptografar e descriptografar as credenciais dentro do sistema.
[04:50 - 04:52] Uma série de parâmetros dentro do sistema.
[04:52 - 04:56] Login de usuário, sistemas que vocês foram ali configurar, nas caixas de entrada.
[04:57 - 04:58] Então, pessoal, não pode perder.
[04:59 - 05:03] Por isso que jamais salvem os seus stacks direto no Portainer.
[05:04 - 05:05] Salva o seu stack na sua máquina.
[05:06 - 05:08] Copia o conteúdo dele e cola no Portainer.
[05:08 - 05:14] Mas tem que ter uma versão do seu stack na sua máquina, porque tem informação aqui, ó, que você não pode perder, tá bom?
[05:15 - 05:16] Essa daqui é uma delas, tá?
[05:17 - 05:22] Eu vou deixar um site pra vocês aqui, pra que vocês possam gerar também os seus Secret Key Base aí.
[05:22 - 05:25] Mas fica à vontade de pôr um número aleatório aqui.
[05:26 - 05:29] Nunca mais vai poder mudar essa chave, tá?
[05:30 - 05:35] Aqui, pessoal, em front-end URL, você vai colocar o endereço do seu chat útil.
[05:35 - 05:36] Lembrando que tem um endereço só.
[05:37 - 05:43] Então, no meu caso, é o chat.agenciacinca.com.br
[05:43 - 05:48] E aí você vai e coloca o endereço que você achar mais apropriado aí no seu sistema, tá?
[05:48 - 05:52] Então, no meu caso aqui, ó, vai ficar como chat agenciacinca.com.br
[05:52 - 06:00] Pessoal, o local padrão aqui, eu vou pôr como end, mas você pode até vir aqui e colocar como ptbr, caso você queira.
[06:00 - 06:06] E eu, particularmente, gosto de deixar como end, depois eu vou na interface dele e mudo lá na interface dele.
[06:06 - 06:08] Eu acho que é mais recomendado fazer isso, tá?
[06:09 - 06:11] Até porque vai carregar menos coisas na aplicação também.
[06:12 - 06:15] Aqui, pessoal, eu tô informando que eu vou usar o SSL no back-end.
[06:16 - 06:19] Como a gente tá usando o traffic, então é importante fazer isso, tá?
[06:19 - 06:23] Então, porque eu vou ter o chat útil rodando, eu vou ter um proxy reverso na frente.
[06:23 - 06:29] Então, eu vou forçar o chat útil, sempre que gerar uma URL, gerar como HTTPS, tá?
[06:30 - 06:33] Esse cara aqui, pessoal, também é importante, tá?
[06:33 - 06:41] Daqui a pouquinho eu vou falar um pouco mais sobre ele com vocês, mas é onde vocês vão habilitar e desabilitar as contas do usuário, tá bom?
[06:41 - 06:42] Então, é importante ter isso daqui.
[06:43 - 06:47] Pessoal, aqui eu vou ter o RailsLogSTDout.
[06:48 - 06:53] Significa que eu vou poder ver os logs do chat útil lá nos logs do portainer.
[06:53 - 06:55] A gente já fez bastante isso aí no curso, né?
[06:55 - 06:57] De abrir o container e olhar o log.
[06:57 - 07:01] Então, deixa como true aqui pra ele poder escrever lá algum log, tá bom?
[07:02 - 07:05] Pessoal, o chat útil pode utilizar o Redis.
[07:05 - 07:07] Então, a gente já tem o Redis aqui no nosso servidor.
[07:08 - 07:10] A gente configurou o Redis no nosso curso, né?
[07:10 - 07:13] Então, eu vou vir aqui, por exemplo, eu vou ter aqui o Redis, cadê ele?
[07:13 - 07:14] Está aqui o nosso Redis, ó.
[07:14 - 07:17] O nome dele na rede interna é Redis mesmo.
[07:17 - 07:19] E no meu caso, eu não coloquei senha.
[07:19 - 07:22] Lembrando, pessoal, que o meu Redis não é exposto, eu não preciso colocar senha nele.
[07:23 - 07:26] Então, se você configurou o seu Redis, é só deixar essa linha como está aqui, tá?
[07:26 - 07:31] Caso você tenha colocado senha, tem que vir aqui, ó, e colocar, ó, Redis Password.
[07:32 - 07:33] Luiz, não tenho senha.
[07:33 - 07:35] Então, deixa comentado aqui mesmo, ó.
[07:35 - 07:37] Luiz, coloquei senha no meu Redis.
[07:37 - 07:42] Então, tem que comentar aqui e colocar a sua senha nessa variável, tá bom?
[07:43 - 07:46] Pessoal, aqui eu vou ter informações do banco de dados.
[07:46 - 07:50] Então, o chat útil vai usar um post gris, por padrão.
[07:50 - 07:52] Ele pergunta o hostname.
[07:52 - 07:54] No meu caso aqui, como eu estou dentro do Swarm, né, gente?
[07:54 - 08:00] Então, dentro do meu Swarm, o meu post gris, o nome do meu serviço do post gris é post gris mesmo.
[08:01 - 08:03] Sendo assim, o hostname dele também é post gris.
[08:04 - 08:07] Então, o hostname é sempre o nome do serviço internamente, tá?
[08:08 - 08:11] O username padrão dele é o post gris.
[08:11 - 08:14] Aqui você vai colocar a senha que você colocou no seu post gris.
[08:14 - 08:17] No meu caso aqui é senha, pessoal, para fim didático.
[08:17 - 08:20] Não usem de verdade uma senha assim, tá?
[08:21 - 08:24] E aqui, ó, é o nome do banco de dados que você quer para o chat útil.
[08:24 - 08:28] Pessoal, se você vai ter um chat útil só no seu servidor, beleza.
[08:28 - 08:30] Deixar o nome chat útil aqui.
[08:31 - 08:35] Luiz, eu vou ter mais de um chat útil no mesmo servidor.
[08:35 - 08:39] Aí eu recomendo que vocês usem o endereço do chat útil como nome do banco.
[08:39 - 08:41] Você só troca o ponto por underline.
[08:41 - 08:47] Então, no meu caso aqui, ó, meu chat útil, ele é chat.agenciacinca.com.br.
[08:47 - 08:54] Eu colocaria aqui, por exemplo, ó, chat, underline, agênciacinca, underline, com underline.br.
[08:54 - 08:55] Ficaria mais ou menos isso, tá?
[08:56 - 08:58] Você pode pôr o nome que você quiser aí.
[08:58 - 09:01] Lembrando, pessoal, que cada chat útil vai ter que ter o próprio banco.
[09:01 - 09:05] Então, você colocando o nome dele, eu acho que fica mais fácil também para vocês no futuro, tá?
[09:07 - 09:10] Pessoal, essa parte aqui é bom ficar atento, tá?
[09:10 - 09:13] Você tem que configurar aqui o SMTP dele.
[09:13 - 09:15] Então, eu deixei aqui o da Promovo Web.
[09:15 - 09:20] Já deixei prontinho para vocês aqui, ó, para usar o SMTP de HTP.
[09:20 - 09:22] Luiz, eu vou usar o SendGrid.
[09:22 - 09:23] Beleza, pessoal.
[09:23 - 09:28] Eu vou deixar um link para vocês aqui da documentação do SendGrid para você poder configurar aqui os valores.
[09:28 - 09:32] Então, nesse address aqui, ó, é o hostname lá do SendGrid.
[09:32 - 09:38] Autenticação, o domínio, que é o domínio do seu site, o domínio que você configurou no seu SendGrid, tá?
[09:38 - 09:41] No caso do SMTP de HTP, pessoal, aqui é false.
[09:41 - 09:44] Se você for usar o SendGrid, aqui é true, tá bom?
[09:45 - 09:52] A porta, né, no meu caso aqui é a porta 25, que é a porta do SMTP de HTP, o usuário e a senha do SMTP.
[09:52 - 09:53] Nosso caso aqui é o user e senha.
[09:53 - 09:58] Então, do jeitinho que está aqui, pessoal, se você tem o SMTP de HTP,
[09:58 - 10:02] rodando o seu servidor, já vai funcionar sem nenhum ajuste.
[10:02 - 10:04] Pelo menos você ganha tempo.
[10:04 - 10:08] Depois você vai lá e monta um workflow legal para você no SMTP de HTP
[10:08 - 10:12] e aí você envia os seus e-mails por API de qualquer provedor que você tem aí, tá bom?
[10:14 - 10:17] É até legal para você fazer algum tipo de controle também em relação a isso, né?
[10:17 - 10:20] E aqui, pessoal, vai ficar as configurações do Minion.
[10:21 - 10:26] Como eu vou usar o Minion, o Active Storage Service é o S3 Compatible.
[10:27 - 10:30] Aqui, pessoal, eu vou colocar o nome do banco, do bucket.
[10:30 - 10:34] Então, eu vou chamar esse bucket de ChatWoot.
[10:35 - 10:36] O que eu vou fazer, pessoal?
[10:36 - 10:38] Eu vou abrir aqui o meu Minion console.
[10:38 - 10:41] Então, você vai abrir aí o seu Minion console.
[10:41 - 10:42] Tá?
[10:42 - 10:44] Então, você tem que ter o Minion instalado no seu servidor.
[10:45 - 10:50] Se você seguir o nosso passo a passo lá, você tem aí o Minion instalado no seu servidor, né?
[10:50 - 10:51] Então, acessou aqui o seu Minion.
[10:51 - 10:52] Eu vou vir aqui em Buckets.
[10:53 - 10:55] Eu já tenho aqui um bucket do Typebot, né?
[10:55 - 10:56] Eu vou vir aqui, ó.
[10:56 - 10:58] Eu vou criar um bucket chamado ChatWoot.
[10:58 - 11:00] E eu vou criar ele, ó.
[11:00 - 11:01] Vou dar um Create Bucket aqui, ó.
[11:02 - 11:05] Nas permissões, pessoal, você não precisaria colocar, tá?
[11:05 - 11:07] Nas permissões aqui o acesso.
[11:07 - 11:11] Mas eu recomendo que você venha aqui no Anonymous e coloque o asterisco aqui, ó.
[11:13 - 11:16] E dá a opção Read Only para ele aqui também, tá?
[11:16 - 11:21] Então, estou permitindo aqui o acesso público ao meu bucket ChatWoot, tá bom?
[11:21 - 11:29] Pessoal, aqui no Access Key e no Access Secret Key, você pode colocar o usuário e senha do seu Minion.
[11:29 - 11:30] Isso aí está onde?
[11:30 - 11:31] Está lá no seu stack.
[11:32 - 11:33] Então, você vai vir aqui no stack do seu Minion.
[11:34 - 11:36] Vai clicar aqui no stack do Minion.
[11:36 - 11:36] Vai ter aqui, ó.
[11:37 - 11:39] Root User, Root Password.
[11:39 - 11:41] Você pode utilizar esse cara aqui, ó.
[11:41 - 11:45] Então, você vai vir aqui e vai colocar no Access Key ID o usuário.
[11:46 - 11:51] E no Minion Root Password vai ser o Secret Access Key, tá bom?
[11:53 - 11:56] Pessoal, essa variável aqui no caso do Minion, ela não é obrigatória.
[11:56 - 11:59] Eu só deixei aqui para fim de data para vocês, tá?
[11:59 - 12:01] E aqui vai vir, ó, o endereço.
[12:01 - 12:05] O meu Minion, pessoal, o console, o endereço que eu acesso é esse.
[12:06 - 12:09] Mas o endereço dele, ó, é esse S3 que a gente configurou nele, ó.
[12:09 - 12:15] Então, eu vou vir com esse endereço aqui e vou colocar esse aqui é o endereço do meu Minion.
[12:15 - 12:19] E aqui embaixo, pessoal, essa última variável aqui, ó, Force Storage Pet Style,
[12:19 - 12:24] significa que eu estou forçando, no caso aqui, o Rails, né, o Chatute,
[12:25 - 12:28] a usar o caminho na variável, né?
[12:28 - 12:33] Então, o S3 tem um esquema de usar subdomínio que não é compatível com esse formato aqui.
[12:33 - 12:37] Então, do jeitinho que está aqui, ó, vocês vão colocar o nome do seu bucket,
[12:37 - 12:40] vão criar o bucket do Minion e colocar o nome dele aqui,
[12:40 - 12:44] o usuário e a senha e o endereço público do seu Minion.
[12:44 - 12:47] Não é o endereço do console, é o endereço público dele,
[12:47 - 12:51] assim como a gente configurou lá na aula de instalação do Minion, tá?
[12:51 - 12:56] E lembrar sempre de deixar esse Storage Force Pet Style aqui como o True.
[12:57 - 13:00] Pessoal, simplesinho aqui as variáveis de ambiente do Chatute.
[13:01 - 13:04] Aqui em Deploy, pessoal, no caso do Admin,
[13:04 - 13:07] de início você não precisa replicar ele, tá?
[13:07 - 13:11] Por mais que você pode, sim, usar a réplica, não precisa.
[13:12 - 13:14] Ele é feito em Rails e ele usa um servidor web chamado Puma,
[13:15 - 13:17] que aguenta uma carga muito grande de trabalho.
[13:17 - 13:20] Geralmente, para você escalar ele antes de criar uma réplica,
[13:21 - 13:23] você vai trabalhar bastante aqui na CPU e memória.
[13:24 - 13:27] Então, aqui, ó, um giga uma CPU é o mínimo do mínimo
[13:27 - 13:29] para você poder começar a utilizar ele.
[13:29 - 13:32] E você vai vir aumentando isso daqui ao longo do tempo
[13:32 - 13:36] para que você possa extrair cada vez mais desempenho dessa ferramenta, né?
[13:36 - 13:38] Ele não é pesadão, tá, gente?
[13:38 - 13:40] Mas ele precisa de recurso, tá?
[13:40 - 13:43] Então, antes de criar uma réplica,
[13:43 - 13:45] dificilmente você vai vir aqui e vai criar uma réplica.
[13:46 - 13:48] Você vai vir aqui, ó, e você vai aumentando a memória,
[13:48 - 13:49] aumentando o CPU para ele, tá?
[13:50 - 13:53] Aqui embaixo, pessoal, nos labels,
[13:53 - 13:55] a gente vai ter o... habilitando o Traffic, né?
[13:55 - 13:58] Aqui você vai colocar o endereço que você quer.
[13:58 - 14:03] Então, no meu caso aqui, ele é chatagenciacinca.com.br.
[14:03 - 14:06] Então, qualquer requisição que chegar no meu Traffic, nesse endereço,
[14:07 - 14:09] ele vai encaminhar para esse serviço aqui.
[14:09 - 14:12] Eu estou informando que eu quero redirecionar o HTTP para HTTPS.
[14:12 - 14:17] Eu vou usar o LEDs Encrypt para poder receber as mensagens.
[14:17 - 14:20] Eu vou encaminhar as requisições desse endereço para esse serviço aqui.
[14:21 - 14:22] Ele roda na porta 3.000.
[14:23 - 14:23] Tá, pessoal?
[14:23 - 14:26] E aqui a gente tem esses outros dois parâmetros aqui, ó,
[14:26 - 14:28] que são importantes porque o ChatUt tem o WebSocket.
[14:29 - 14:33] Então, eu não vou deixar o WebSocket liberado por padrão no Traffic.
[14:34 - 14:36] Eu só vou habilitar ele na aplicação.
[14:36 - 14:40] No ATN tem, e aqui no ChatUt também tem essa linha aqui, ó,
[14:40 - 14:43] que permite que você utilize aí os WebSockets, tá?
[14:43 - 14:46] Muito simples, muito fácil de funcionar aqui.
[14:46 - 14:48] Lembrando, pessoal, que eu configurei um volume,
[14:48 - 14:50] mesmo não sendo necessário, porque eu vou salvar no Minion,
[14:51 - 14:54] mas eu deixei aqui só para cache e a rede dele, né?
[14:54 - 14:55] Caso você tenha customizado a sua rede,
[14:56 - 14:57] tem que mexer na rede lá em cima
[14:57 - 14:59] e também tem que mexer na rede aqui embaixo.

---

## 📄 Transcrição Integral Contínua

Pessoal, então eu vou passar aqui com vocês pelo stack do Chatwooch, eu vou começar aqui pelo admin, tá bom?
Então está disponível aqui na aula para vocês o stack do admin.
Pessoal, aqui no Chatwooch eu vou ter então esse serviço chamado Chatwooch Admin.
No Chatwooch Admin, pessoal, a ideia de ter esse admin aqui é que ele vai ser a interface web no qual eu vou acessar o Chatwooch, tá bom?
E aqui eu vou ter o Docker Hub dele com as versões, tá?
Então eu vou abrir aqui para vocês verem, vamos abrir aqui o Docker Hub.
Então ele vai ter, pessoal, olha só que legal que são as tags do Chatwooch, né?
Eu vou ter uma develop, essa develop, pessoal, ela é constantemente atualizada com versões beta.
Eu vou ter a latest, que eu não recomendo que vocês usem, né?
Vocês sabem por quê?
Porque a late, pessoal, hoje é a versão 3.
Daqui a pouco sai o Chatwooch 4, por exemplo, ele vai virar latest.
E pode ser que não seja compatível.
Ou então pode ser que sai uma versão no Chatwooch e você não quer atualizar porque tem um bug,
ou porque não é a hora, ou porque está muito movimentado e você não quer parar a aplicação.
Então eu vou recomendar, pessoal, sempre que vocês usem,
essa tag aqui, ó, de versão.
No caso do Chatwooch, pessoal, tem aqui, ó, V3.10.2, tá vendo?
Então eu recomendo que vocês usem nesse formato aqui.
Então eu vou copiar aqui essa tag e eu vou colocar na minha imagem, ó.
Então vai ficar Chatwooch barra Chatwooch dois pontos V3.10.2.
Assim fica mais fácil pra você rodar.
Pessoal, aqui você pode ver que existe a imagem do Chatwooch e a imagem CE, que tem um CE no final.
Essa CE aqui, pessoal, é a Community Edition.
É uma versão um pouquinho mais reduzida do Chatwooch, que tem algumas coisinhas que não tem na versão Enterprise dele, tá?
Pra você, caso, mesmo como você não tem uma licença dele, tanto faz qual imagem que vocês usem, tá?
Mas se vocês usarem a versão CE, vocês estão mais dentro do padrão, vamos dizer assim, né?
Que é a versão Community Edition dele, tá bom?
Então vai ficar Chatwooch barra Chatwooch 3.10.2.
Quando você estiver assistindo esse vídeo, você vai ver qual é a versão que está aí, que você está assistindo, e você vai usar a versão mais recente, tá, gente?
Lembrando, tá, eu estou gravando agora, então, essa é a versão que está aqui.
No futuro aí, você que está assistindo, é só você acompanhar que versão que está aí, quando você estiver assistindo, e você coloca ela, tá?
Só evita de utilizar a Latest e a Develop, pra você não ter uma surpresa ali, ou ter um upgrade indesejado que você não queira, tá?
Pessoal, o Command dele é diferente também, porque nesse caso, eu vou ter dois serviços, e os dois serviços usam a mesma imagem.
Assim como acontece no NATN, eu tenho uma imagem só, e eu inicio três serviços pela mesma imagem.
O Typebot já é diferente, o Typebot, eu já vou ter uma imagem pra cada serviço, tá?
No caso do Chatwooch aqui, é uma imagem pros dois serviços, o que vai mudar no caso aqui é o Command.
Então, esse Command e o Entry Point, esses dois aqui numa imagem.
Nessa imagem, inicio a versão web, e no outro serviço vai iniciar o Sidekick, tá bom?
Então, não precisa mexer aqui nesse Command.
Pessoal, eu vou colocar um volume aqui, mas no nosso caso, aqui no nosso curso, eu vou usar esse volume só pra arquivos temporários, tá?
Mas a gente vai utilizar o Minion, então, tudo que foi enviado pro Chatwooch vai ficar salvo no Minion, não vai ficar salvo no volume dele, tá?
Eu só vou deixar aqui mesmo, pra poder ele ficar como um cache, tá bom? Da aplicação.
Aqui você vai definir a rede dele, então no nosso curso atual, é Network Swarm Public, tá?
Lembrando que nos cursos anteriores, era só Network Public.
E caso você tenha que customizar a sua rede, é só você ver o nome da rede aí, lembrando, né?
Luiz, vamos mudar o nome da rede.
Tem que mudar aqui em cima, e também tem que mudar aqui embaixo, ó.
Em Networks, tem que estar com o mesmo nome ali, tá?
E aqui, pessoal, a gente chega nas variáveis de ambiente do Chatwooch.
E nas temas simples, não são muitas variáveis, tá?
Inclusive, aqui no caso, pessoal, ó, essas 1, 2, 3, 4, essas 4 primeiras variáveis, hoje em dia, elas não têm muita função.
Eu vou deixar aqui mais como documentação mesmo pra vocês, tá?
Mas aqui, ó, tem essa Secret Key Base.
De novo, pessoal, falando com vocês, já conversamos sobre esse assunto.
Eu sei que tá muito batido, mas eu tenho que falar com vocês, mantenham a cópia do seu stack na sua máquina.
Uma vez que você configurou o seu Secret Key Base, você não pode mais mexer nele, tá bom?
Lembrando, pessoal, não pode mais mexer nele.
Luiz, mas por quê?
Porque essa chave aí, ela é usada pra criptografar e descriptografar as credenciais dentro do sistema.
Uma série de parâmetros dentro do sistema.
Login de usuário, sistemas que vocês foram ali configurar, nas caixas de entrada.
Então, pessoal, não pode perder.
Por isso que jamais salvem os seus stacks direto no Portainer.
Salva o seu stack na sua máquina.
Copia o conteúdo dele e cola no Portainer.
Mas tem que ter uma versão do seu stack na sua máquina, porque tem informação aqui, ó, que você não pode perder, tá bom?
Essa daqui é uma delas, tá?
Eu vou deixar um site pra vocês aqui, pra que vocês possam gerar também os seus Secret Key Base aí.
Mas fica à vontade de pôr um número aleatório aqui.
Nunca mais vai poder mudar essa chave, tá?
Aqui, pessoal, em front-end URL, você vai colocar o endereço do seu chat útil.
Lembrando que tem um endereço só.
Então, no meu caso, é o chat.agenciacinca.com.br
E aí você vai e coloca o endereço que você achar mais apropriado aí no seu sistema, tá?
Então, no meu caso aqui, ó, vai ficar como chat agenciacinca.com.br
Pessoal, o local padrão aqui, eu vou pôr como end, mas você pode até vir aqui e colocar como ptbr, caso você queira.
E eu, particularmente, gosto de deixar como end, depois eu vou na interface dele e mudo lá na interface dele.
Eu acho que é mais recomendado fazer isso, tá?
Até porque vai carregar menos coisas na aplicação também.
Aqui, pessoal, eu tô informando que eu vou usar o SSL no back-end.
Como a gente tá usando o traffic, então é importante fazer isso, tá?
Então, porque eu vou ter o chat útil rodando, eu vou ter um proxy reverso na frente.
Então, eu vou forçar o chat útil, sempre que gerar uma URL, gerar como HTTPS, tá?
Esse cara aqui, pessoal, também é importante, tá?
Daqui a pouquinho eu vou falar um pouco mais sobre ele com vocês, mas é onde vocês vão habilitar e desabilitar as contas do usuário, tá bom?
Então, é importante ter isso daqui.
Pessoal, aqui eu vou ter o RailsLogSTDout.
Significa que eu vou poder ver os logs do chat útil lá nos logs do portainer.
A gente já fez bastante isso aí no curso, né?
De abrir o container e olhar o log.
Então, deixa como true aqui pra ele poder escrever lá algum log, tá bom?
Pessoal, o chat útil pode utilizar o Redis.
Então, a gente já tem o Redis aqui no nosso servidor.
A gente configurou o Redis no nosso curso, né?
Então, eu vou vir aqui, por exemplo, eu vou ter aqui o Redis, cadê ele?
Está aqui o nosso Redis, ó.
O nome dele na rede interna é Redis mesmo.
E no meu caso, eu não coloquei senha.
Lembrando, pessoal, que o meu Redis não é exposto, eu não preciso colocar senha nele.
Então, se você configurou o seu Redis, é só deixar essa linha como está aqui, tá?
Caso você tenha colocado senha, tem que vir aqui, ó, e colocar, ó, Redis Password.
Luiz, não tenho senha.
Então, deixa comentado aqui mesmo, ó.
Luiz, coloquei senha no meu Redis.
Então, tem que comentar aqui e colocar a sua senha nessa variável, tá bom?
Pessoal, aqui eu vou ter informações do banco de dados.
Então, o chat útil vai usar um post gris, por padrão.
Ele pergunta o hostname.
No meu caso aqui, como eu estou dentro do Swarm, né, gente?
Então, dentro do meu Swarm, o meu post gris, o nome do meu serviço do post gris é post gris mesmo.
Sendo assim, o hostname dele também é post gris.
Então, o hostname é sempre o nome do serviço internamente, tá?
O username padrão dele é o post gris.
Aqui você vai colocar a senha que você colocou no seu post gris.
No meu caso aqui é senha, pessoal, para fim didático.
Não usem de verdade uma senha assim, tá?
E aqui, ó, é o nome do banco de dados que você quer para o chat útil.
Pessoal, se você vai ter um chat útil só no seu servidor, beleza.
Deixar o nome chat útil aqui.
Luiz, eu vou ter mais de um chat útil no mesmo servidor.
Aí eu recomendo que vocês usem o endereço do chat útil como nome do banco.
Você só troca o ponto por underline.
Então, no meu caso aqui, ó, meu chat útil, ele é chat.agenciacinca.com.br.
Eu colocaria aqui, por exemplo, ó, chat, underline, agênciacinca, underline, com underline.br.
Ficaria mais ou menos isso, tá?
Você pode pôr o nome que você quiser aí.
Lembrando, pessoal, que cada chat útil vai ter que ter o próprio banco.
Então, você colocando o nome dele, eu acho que fica mais fácil também para vocês no futuro, tá?
Pessoal, essa parte aqui é bom ficar atento, tá?
Você tem que configurar aqui o SMTP dele.
Então, eu deixei aqui o da Promovo Web.
Já deixei prontinho para vocês aqui, ó, para usar o SMTP de HTP.
Luiz, eu vou usar o SendGrid.
Beleza, pessoal.
Eu vou deixar um link para vocês aqui da documentação do SendGrid para você poder configurar aqui os valores.
Então, nesse address aqui, ó, é o hostname lá do SendGrid.
Autenticação, o domínio, que é o domínio do seu site, o domínio que você configurou no seu SendGrid, tá?
No caso do SMTP de HTP, pessoal, aqui é false.
Se você for usar o SendGrid, aqui é true, tá bom?
A porta, né, no meu caso aqui é a porta 25, que é a porta do SMTP de HTP, o usuário e a senha do SMTP.
Nosso caso aqui é o user e senha.
Então, do jeitinho que está aqui, pessoal, se você tem o SMTP de HTP,
rodando o seu servidor, já vai funcionar sem nenhum ajuste.
Pelo menos você ganha tempo.
Depois você vai lá e monta um workflow legal para você no SMTP de HTP
e aí você envia os seus e-mails por API de qualquer provedor que você tem aí, tá bom?
É até legal para você fazer algum tipo de controle também em relação a isso, né?
E aqui, pessoal, vai ficar as configurações do Minion.
Como eu vou usar o Minion, o Active Storage Service é o S3 Compatible.
Aqui, pessoal, eu vou colocar o nome do banco, do bucket.
Então, eu vou chamar esse bucket de ChatWoot.
O que eu vou fazer, pessoal?
Eu vou abrir aqui o meu Minion console.
Então, você vai abrir aí o seu Minion console.
Tá?
Então, você tem que ter o Minion instalado no seu servidor.
Se você seguir o nosso passo a passo lá, você tem aí o Minion instalado no seu servidor, né?
Então, acessou aqui o seu Minion.
Eu vou vir aqui em Buckets.
Eu já tenho aqui um bucket do Typebot, né?
Eu vou vir aqui, ó.
Eu vou criar um bucket chamado ChatWoot.
E eu vou criar ele, ó.
Vou dar um Create Bucket aqui, ó.
Nas permissões, pessoal, você não precisaria colocar, tá?
Nas permissões aqui o acesso.
Mas eu recomendo que você venha aqui no Anonymous e coloque o asterisco aqui, ó.
E dá a opção Read Only para ele aqui também, tá?
Então, estou permitindo aqui o acesso público ao meu bucket ChatWoot, tá bom?
Pessoal, aqui no Access Key e no Access Secret Key, você pode colocar o usuário e senha do seu Minion.
Isso aí está onde?
Está lá no seu stack.
Então, você vai vir aqui no stack do seu Minion.
Vai clicar aqui no stack do Minion.
Vai ter aqui, ó.
Root User, Root Password.
Você pode utilizar esse cara aqui, ó.
Então, você vai vir aqui e vai colocar no Access Key ID o usuário.
E no Minion Root Password vai ser o Secret Access Key, tá bom?
Pessoal, essa variável aqui no caso do Minion, ela não é obrigatória.
Eu só deixei aqui para fim de data para vocês, tá?
E aqui vai vir, ó, o endereço.
O meu Minion, pessoal, o console, o endereço que eu acesso é esse.
Mas o endereço dele, ó, é esse S3 que a gente configurou nele, ó.
Então, eu vou vir com esse endereço aqui e vou colocar esse aqui é o endereço do meu Minion.
E aqui embaixo, pessoal, essa última variável aqui, ó, Force Storage Pet Style,
significa que eu estou forçando, no caso aqui, o Rails, né, o Chatute,
a usar o caminho na variável, né?
Então, o S3 tem um esquema de usar subdomínio que não é compatível com esse formato aqui.
Então, do jeitinho que está aqui, ó, vocês vão colocar o nome do seu bucket,
vão criar o bucket do Minion e colocar o nome dele aqui,
o usuário e a senha e o endereço público do seu Minion.
Não é o endereço do console, é o endereço público dele,
assim como a gente configurou lá na aula de instalação do Minion, tá?
E lembrar sempre de deixar esse Storage Force Pet Style aqui como o True.
Pessoal, simplesinho aqui as variáveis de ambiente do Chatute.
Aqui em Deploy, pessoal, no caso do Admin,
de início você não precisa replicar ele, tá?
Por mais que você pode, sim, usar a réplica, não precisa.
Ele é feito em Rails e ele usa um servidor web chamado Puma,
que aguenta uma carga muito grande de trabalho.
Geralmente, para você escalar ele antes de criar uma réplica,
você vai trabalhar bastante aqui na CPU e memória.
Então, aqui, ó, um giga uma CPU é o mínimo do mínimo
para você poder começar a utilizar ele.
E você vai vir aumentando isso daqui ao longo do tempo
para que você possa extrair cada vez mais desempenho dessa ferramenta, né?
Ele não é pesadão, tá, gente?
Mas ele precisa de recurso, tá?
Então, antes de criar uma réplica,
dificilmente você vai vir aqui e vai criar uma réplica.
Você vai vir aqui, ó, e você vai aumentando a memória,
aumentando o CPU para ele, tá?
Aqui embaixo, pessoal, nos labels,
a gente vai ter o... habilitando o Traffic, né?
Aqui você vai colocar o endereço que você quer.
Então, no meu caso aqui, ele é chatagenciacinca.com.br.
Então, qualquer requisição que chegar no meu Traffic, nesse endereço,
ele vai encaminhar para esse serviço aqui.
Eu estou informando que eu quero redirecionar o HTTP para HTTPS.
Eu vou usar o LEDs Encrypt para poder receber as mensagens.
Eu vou encaminhar as requisições desse endereço para esse serviço aqui.
Ele roda na porta 3.000.
Tá, pessoal?
E aqui a gente tem esses outros dois parâmetros aqui, ó,
que são importantes porque o ChatUt tem o WebSocket.
Então, eu não vou deixar o WebSocket liberado por padrão no Traffic.
Eu só vou habilitar ele na aplicação.
No ATN tem, e aqui no ChatUt também tem essa linha aqui, ó,
que permite que você utilize aí os WebSockets, tá?
Muito simples, muito fácil de funcionar aqui.
Lembrando, pessoal, que eu configurei um volume,
mesmo não sendo necessário, porque eu vou salvar no Minion,
mas eu deixei aqui só para cache e a rede dele, né?
Caso você tenha customizado a sua rede,
tem que mexer na rede lá em cima
e também tem que mexer na rede aqui embaixo.
