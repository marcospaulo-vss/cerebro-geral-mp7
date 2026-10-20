---
tipo: transcricao-aula
curso: Formação - Promova Web
especialista: Luiz Eduardo Oliveira Fonseca (Promovaweb)
modulo: "02. Setup das Aplicações"
submodulo: "2 Configuração dos Sistemas Base"
tag: "#F061"
message_id: 63
tamanho_mb: 264.17
atualizado: 2026-10-19
---

# #F061 22. Instalação do RabbitMQ

- **Curso:** [[cursos/formacao-promova-web/CURSO|Formação - Promova Web (Luiz Eduardo Fonseca)]]
- **Módulo:** `02. Setup das Aplicações` | **Submódulo:** `2 Configuração dos Sistemas Base`
- **Tamanho do Arquivo Original:** `264.17 MB`
- **Cérebro de Referência:** [[cerebros_referencias/Luiz_Eduardo_Promovaweb/PERFIL_E_FRAMEWORKS|Dossiê Promovaweb]]
- **Voltar ao Índice:** [[cursos/formacao-promova-web/00_INDICE_FORMACAO_PROMOVA_WEB|Índice de Aulas]]

---

## ⏱️ Transcrição Detalhada com Carimbos de Tempo

[00:00 - 00:15] Pessoal, nesse módulo eu vou mostrar pra vocês como instalar e configurar o RabbitMQ. O RabbitMQ é um dos sistemas de fila mais populares dentro do universo Open Source e que é largamente utilizado no mundo da programação.
[00:15 - 00:24] É interessante pessoal que esse recurso que é muito usado na programação também é bem utilizado aqui no universo NoCode.
[00:24 - 00:35] Então há dois anos atrás eu comecei a fazer conteúdo de RabbitMQ e acabou que ele se popularizou ali no sistema, principalmente nesse universo aqui do N8N.
[00:35 - 00:48] Pessoal, o RabbitMQ também é totalmente opcional, mas eu recomendo demais que vocês instalem ele e usem o RabbitMQ, por exemplo, com a Evolution API e também com o N8N.
[00:48 - 00:58] A Evolution API pode colocar todas as mensagens que vocês recebem, todos os webhooks dela dentro do Rabbit, ao invés de você receber como um webhook.
[00:59 - 01:02] E no N8N pessoal, você vai poder ter uma fila de verdade.
[01:02 - 01:12] Aqui na PromoveWeb tem um curso de RabbitMQ com N8N pra que você possa fazer muito bom uso dessa fila profissional,
[01:12 - 01:20] Dessa fila que é uma fila de mercado mesmo, é um sistema que compensa muito vocês investirem um tempo e aprender mais sobre ele, tá?
[01:20 - 01:26] E aqui pessoal, a gente vai utilizar a imagem oficial do Rabbit, que também é uma imagem oficial aqui do Docker, tá?
[01:27 - 01:34] Então o Rabbit também foi embarcado aí nessas imagens oficiais do Docker Hub aqui, tá pessoal?
[01:34 - 01:39] A versão que eu vou usar com vocês aqui é a seguinte, deixa eu dar um zoom pra vocês verem aqui, ó.
[01:40 - 01:46] 3.12.14, então na gravação dessa aula, pessoal, essa aqui é a última versão do Rabbit.
[01:46 - 01:55] Então quando você estiver assistindo essa aula, acessa esse link que eu vou deixar aqui e verifica qual que é a versão adequada e a versão mais recente pra você poder utilizar.
[01:55 - 02:06] Pessoal, é o seguinte, o Rabbit tá na versão 3, ainda nesse ano em 2024 eu acredito que o Rabbit vá pra versão 4, já tá em beta, já tá em teste a versão 4 do Rabbit
[02:06 - 02:12] e vai ter uma série de modificações ali, então eu acredito que nós vamos ficar um bom tempo rodando a versão 3 aqui, tá?
[02:12 - 02:25] E recomendo pessoal que vocês fixem essa versão aqui 3.12.14 ou quando vocês forem utilizar aí no futuro, verifica qual que é a versão estável aqui do Rabbit, tá?
[02:25 - 02:31] Quando vocês forem instalar ele. Por que, pessoal? Porque às vezes vocês não querem algum tipo de update.
[02:31 - 02:43] Dentro do mundo 3.12 do Rabbit, beleza. Então vai tranquilo quando sair, por exemplo, o 3.12.15, mas quando for pro 3.13, já fica atento, tá pessoal?
[02:44 - 02:53] Observe na comunidade aqui se tem algum alerta, se tem algum vídeo no nosso YouTube falando dessa versão, se tem alguma incompatibilidade ali, porque é um sistema muito crítico, pessoal.
[02:53 - 02:57] E também não é um sistema que vocês vão ficar sempre atualizando.
[02:57 - 03:04] Geralmente você pega uma versão do Rabbit e você fica com ela até ter real necessidade de fazer um update, tá pessoal?
[03:04 - 03:05] Então, fica com alerta.
[03:05 - 03:07] Outro ponto aqui, pessoal, é o seguinte.
[03:07 - 03:14] O Rabbit, você pode ter ele só o motor dele, só o Rabbit, só o sistema básico, só a API.
[03:15 - 03:20] E também tem essa versão, essa imagem, Management, que você vai ter ali o painel administrativo dele.
[03:21 - 03:27] Então se eu pegar aqui a 3.12.14 Alpine, é só o Rabbit, é só a API, sem o painel.
[03:28 - 03:36] Essa versão 3.12.14 Management Alpine, essa versão aqui vai ter o painel que a gente vai utilizar no curso.
[03:36 - 03:40] É um curso de no-code, então eu tenho que ter painel para gerenciar as coisas.
[03:41 - 03:45] Geralmente em produção, a gente até tira o painel, deixa só rodando mesmo lá a API.
[03:45 - 03:47] Mas, pessoal, isso aí é para o usuário extremamente experiente.
[03:48 - 03:50] No nosso caso aqui, a gente vai usar assim com o painel.
[03:51 - 03:55] E a versão Alpine, pessoal, é só para ter um ganho aí de disco, né?
[03:55 - 03:59] Então pode ver, a versão Alpine tem, cadê aqui?
[04:01 - 04:02] 75 MB.
[04:02 - 04:04] A versão sem ser Alpine tem 107 MB.
[04:04 - 04:09] Então eu consigo reduzir um pouco ali o uso do disco usando essas imagens que são Alpine, né?
[04:09 - 04:14] Então ele saiu aqui na gravação desse vídeo há 22 dias atrás, esse release aqui.
[04:14 - 04:16] Então eu vou usar esse release nessa aula.
[04:16 - 04:25] Você aí no futuro que estiver assistindo esse curso, abre esse link do Docker Hub e verifica qual que vai ser a versão que vocês vão utilizar aí na tração de vocês.
[04:26 - 04:36] Pessoal, deixei aqui então uma chegadinha para vocês o stack do Revit, todo documentado, todo comentado, para que vocês possam entender cada item dele, tá?
[04:36 - 04:41] É um stack bem simples também, mas tem que ter alguma tensão aqui em alguns detalhes, tá?
[04:41 - 04:46] Então, pessoal, eu vou ter um Revit MQ, um serviço chamado Revit MQ na minha rede.
[04:46 - 04:53] Então, geralmente, quando você for configurar ele, você vai utilizar esse nome interno dentro do seu Swarm, tá?
[04:53 - 04:58] Então fica mais prático para vocês também fazerem esse acesso, tá bom?
[04:59 - 05:03] A imagem, pessoal, vai ser a 3.12.14 Management Alpine, né?
[05:03 - 05:05] Então vocês vão acessar lá o Docker Hub.
[05:06 - 05:07] Eu deixei para vocês aqui o link, né?
[05:08 - 05:10] Do Docker Hub para vocês verem qual que é a versão mais recente.
[05:11 - 05:13] Só evita de utilizar o Latest, tá, pessoal?
[05:13 - 05:17] Vamos evitar aqui no curso de evitar de usar a versão Latest.
[05:18 - 05:23] Aqui, pessoal, o Revit, especificamente, ele tem um conceito interno dele
[05:23 - 05:28] que ele vai armazenar o banco de dados com o nome do hostname do servidor.
[05:29 - 05:31] E aí nós temos um problema no universo do Docker.
[05:32 - 05:37] Quando você usa o Revit no Docker, cada vez que você cria um container,
[05:37 - 05:39] o Docker muda o hostname daquele container.
[05:40 - 05:44] Então, em teoria, sempre que eu atualizar, ou sempre que eu reiniciar,
[05:44 - 05:46] ou sempre que ele travar e criar um novo container,
[05:47 - 05:48] ele vai perder o banco de dados.
[05:49 - 05:52] Para evitar isso, o Docker permite que eu fixe o hostname,
[05:53 - 05:54] que é o que eu fiz aqui com vocês.
[05:54 - 05:58] Então, desse modo, pessoal, vocês não vão perder o banco de dados do Revit,
[05:58 - 06:01] independente de atualizar, reiniciar, fazer update, tá bom?
[06:02 - 06:05] Então, o nosso hostname vai ser RevitMQ, tá?
[06:05 - 06:08] Se você vier futuramente mudar esse nome, você vai perder o seu banco de dados.
[06:09 - 06:11] Então, tem como resolver isso no Docker,
[06:11 - 06:14] mas é uma maneira que o Revit tem de trabalhar, tá bom?
[06:15 - 06:17] Aqui, pessoal, no EntryPoint, ele tem um EntryPoint, né?
[06:17 - 06:20] Vai ser o DockerEntryPointSH, o clássico, né?
[06:20 - 06:21] Esse EntryPoint aqui.
[06:22 - 06:24] E o comando que eu vou passar vai ser RevitMQServer,
[06:24 - 06:27] que é para instanciar mesmo ali a aplicação,
[06:27 - 06:29] sem passar nenhum parâmetro para ele, tá?
[06:30 - 06:33] Pessoal, esse nosso Revit vai rodar na nossa rede Network SwarmPublic.
[06:33 - 06:36] Então, aqui embaixo, ela também está declarada, né?
[06:36 - 06:38] Nossa rede Network SwarmPublic.
[06:39 - 06:40] Caso você tenha outra rede,
[06:40 - 06:43] caso você tenha feito uma customização de rede,
[06:43 - 06:46] tem que mudar lá em cima e tem que mudar aqui embaixo também, tá bom?
[06:46 - 06:48] E, pessoal, variável de ambiente,
[06:48 - 06:49] são quatro variáveis de ambiente.
[06:50 - 06:52] Aqui, pessoal, eu vou configurar um cookie,
[06:52 - 06:54] que é um cookie de autenticação do Revit.
[06:54 - 06:59] Uma vez que vocês configuraram isso, vocês nunca mais vão poder modificar esse cookie,
[06:59 - 07:01] senão vocês perdem um banco de dados,
[07:01 - 07:02] perdem o acesso ao Revit.
[07:03 - 07:05] Por isso que é importante editar o stack na sua máquina,
[07:05 - 07:09] manter uma cópia dele e colocar essa cópia no servidor,
[07:09 - 07:11] porque eu não posso perder isso daqui, tá, pessoal?
[07:12 - 07:15] Então, uma vez que vocês vão colocar aqui uma sequência de caracteres,
[07:15 - 07:17] vocês podem colocar qualquer sequência de caracteres,
[07:17 - 07:20] só não coloquem caracteres especiais, espaço em branco,
[07:20 - 07:21] evita isso daí, tá?
[07:21 - 07:23] Isso aqui vai ter que ficar fixo,
[07:23 - 07:25] nunca mais vai ser modificado aqui no seu Revit.
[07:26 - 07:29] Pessoal, o hostname padrão do Revit é uma barra.
[07:30 - 07:33] Isso aí torna ele um pouco incompatível com alguns sistemas,
[07:33 - 07:34] fica bem difícil de configurar.
[07:35 - 07:38] Então, eu vou definir aqui um hostname diferente,
[07:38 - 07:40] não vai ser barra, vai ser default.
[07:40 - 07:43] Você pode, inclusive, vir aqui e colocar um outro nome,
[07:43 - 07:45] mas eu recomendo que você use esse default aqui
[07:45 - 07:47] para ficar padrãozinho para vocês, né?
[07:47 - 07:49] Desculpa aí o trocadilho do padrão com default,
[07:50 - 07:52] mas pelo menos vai ficar mais padronizado para vocês
[07:52 - 07:55] esse nome aí ao longo do tempo, tá?
[07:55 - 07:58] Aqui vocês vão especificar qual vai ser o usuário e senha
[07:58 - 08:02] que vocês vão utilizar para configurar o Revit nos sistemas
[08:02 - 08:03] e esse mesmo usuário e senha,
[08:04 - 08:05] vocês vão acessar o painel.
[08:05 - 08:07] Então, cria um usuário e cria uma senha forte aí,
[08:07 - 08:10] eu vou deixar para vocês aqui um link
[08:10 - 08:13] para vocês poderem criar esse usuário e senha forte.
[08:13 - 08:15] Aqui no curso, para fim didático,
[08:15 - 08:16] eu vou usar esse daqui mesmo, tá?
[08:17 - 08:19] Pessoal, aqui no deploy,
[08:19 - 08:21] ele vai ser replicado somente uma réplica,
[08:21 - 08:22] a gente não se...
[08:22 - 08:25] se você não faz uma...
[08:25 - 08:27] você não vai replicar aí o Revit, tá bom?
[08:27 - 08:28] E no nosso caso, pessoal,
[08:29 - 08:31] eu vou rodar ele no meu manager também.
[08:32 - 08:32] De novo, pessoal,
[08:32 - 08:34] Luiz, eu vou ter um Revit grande,
[08:34 - 08:35] eu vou ter um sistema aqui
[08:35 - 08:37] que vai ter uma carga de trabalho muito grande,
[08:37 - 08:38] cria um servidorzinho,
[08:39 - 08:40] uma VPS só para ele,
[08:41 - 08:45] coloca no seu Swarm e instala e move o seu Revit para lá.
[08:46 - 08:47] Luiz, não vai ser um Revit grande,
[08:48 - 08:49] é um Revit comum,
[08:49 - 08:50] você pode pôr no manager,
[08:50 - 08:51] você pode pôr com os bancos de dados.
[08:52 - 08:53] No meu caso aqui, pessoal,
[08:53 - 08:57] a minha ideia aqui nesse curso é proteger um pouco vocês de possíveis problemas.
[08:57 - 09:00] Então eu prefiro colocar o Revit aqui no meu manager
[09:00 - 09:01] do que colocar o Revit no banco de dados.
[09:02 - 09:05] Eu vou deixar todo o recurso do banco de dados para banco de dados.
[09:05 - 09:06] Fila é uma coisa temporária,
[09:07 - 09:07] então ele vai criar,
[09:07 - 09:08] ele vai apagar,
[09:08 - 09:08] ele vai criar,
[09:08 - 09:09] ele vai apagar,
[09:09 - 09:11] então a fila vai ficar se mexendo ali ao longo do tempo.
[09:11 - 09:13] O banco não é uma outra pegada,
[09:13 - 09:13] tá bom?
[09:14 - 09:14] Então no meu caso aqui,
[09:14 - 09:19] eu vou rodar ele no meu manager mesmo,
[09:19 - 09:22] mas você fica livre para rodar ele no seu Swarm,
[09:22 - 09:23] aonde você quiser, tá?
[09:23 - 09:26] Só não recomendo que você rode ele junto aos bancos de dados.
[09:27 - 09:28] E se for um Revit grande,
[09:28 - 09:31] se você tem a pretensão de utilizar bastante mesmo ele,
[09:32 - 09:33] crie uma VPS só para ele,
[09:33 - 09:34] dá lá recurso só para ele, tá bom?
[09:35 - 09:35] E aqui, pessoal,
[09:35 - 09:38] como eu não vou fazer um uso tão extenso dele,
[09:38 - 09:41] eu vou liberar para ele uma CPU e um giga de memória,
[09:41 - 09:44] que vai ser o nosso padrão aqui para a instalação das aplicações.
[09:45 - 09:47] Lembrando que você vai ter que acompanhar o uso da ferramenta,
[09:47 - 09:48] vai ter que monitorar ela,
[09:49 - 09:51] para vir aqui e fazer algum upgrade de recurso.
[09:52 - 09:55] Pessoal, o Revit vai ter um acesso a HTTP,
[09:55 - 09:58] então eu tenho um painel web para poder gerenciar ele.
[09:58 - 09:59] Então o que eu tenho que fazer?
[09:59 - 10:01] Aqui nos labels,
[10:02 - 10:03] vocês vão vir aqui no label, pessoal,
[10:03 - 10:04] e eu vou mudar esse endereço aqui.
[10:05 - 10:07] Eu vou chamar de RMQ,
[10:07 - 10:09] que é um padrão que eu uso de Revit,
[10:09 - 10:13] só nunca usem, pessoal, o nome do sistema na URL, tá?
[10:13 - 10:14] Então não coloquem Revit aqui,
[10:15 - 10:16] usa alguma sigla,
[10:16 - 10:17] usa algum outro nome, tá bom?
[10:17 - 10:18] Filas,
[10:18 - 10:20] o que você achar mais interessante,
[10:20 - 10:22] só não coloca o nome da aplicação,
[10:22 - 10:23] na URL.
[10:23 - 10:27] Então no meu caso aqui é agenciacinca.com.br.
[10:28 - 10:29] Então eu vou ter aqui o meu
[10:29 - 10:33] rmq.agenciacinca.com.br.
[10:33 - 10:34] O que eu vou fazer?
[10:34 - 10:36] Eu vou acessar o meu Cloudflare
[10:36 - 10:38] e eu vou lá adicionar essa entrada
[10:38 - 10:40] lá no meu DNS,
[10:40 - 10:42] para poder aguardá-la propagar
[10:42 - 10:45] e aí sim eu continuar com a minha instalação, tá pessoal?
[10:45 - 10:46] Então eu vou acessar aqui o meu Cloudflare.
[10:46 - 10:47] se você usa o Cloudflare,
[10:48 - 10:50] fica tranquilo porque ele propaga na hora, né?
[10:50 - 10:51] Se você não usa o Cloudflare,
[10:51 - 10:54] você vai ter que aguardar a propagação, tá?
[10:54 - 10:56] Então eu vou adicionar aqui uma nova entrada
[10:56 - 10:57] do tipo CNAME,
[10:57 - 10:59] que vai ter esse nome, né?
[10:59 - 11:02] rmq.agenciacinca.com.br
[11:02 - 11:03] apontando para o meu
[11:03 - 11:08] manager01.agenciacinca.com.br.
[11:10 - 11:11] Então vai ficar muito mais prático
[11:11 - 11:13] para mim trabalhar assim, né?
[11:13 - 11:15] Tiro o proxy e coloco
[11:15 - 11:19] painel administrativo
[11:21 - 11:25] do Revit.mq.
[11:26 - 11:27] Eu vou salvar
[11:27 - 11:28] sempre comentando
[11:28 - 11:30] as entradas de DNS
[11:30 - 11:31] para que fique mais fácil
[11:31 - 11:32] para vocês entenderem
[11:32 - 11:34] no futuro o que é
[11:34 - 11:36] cada uma dessas entradas aqui, tá?
[11:36 - 11:37] Feito isso, pessoal,
[11:37 - 11:38] vamos continuar aqui o nosso stack então.
[11:39 - 11:40] Vou explicar um pouquinho para vocês.
[11:40 - 11:42] Então eu estou habilitando o traffic nele.
[11:43 - 11:44] Eu estou informando
[11:44 - 11:45] qual vai ser a URL
[11:45 - 11:47] que vai receber as requisições
[11:47 - 11:48] para esse serviço, né?
[11:48 - 11:48] Ou seja,
[11:48 - 11:49] qual que é a URL
[11:49 - 11:50] e o endereço do meu traffic.
[11:51 - 11:51] Estou informando
[11:51 - 11:52] que se chegar
[11:52 - 11:53] uma requisição HTTP
[11:53 - 11:54] é para dar um redirect
[11:54 - 11:55] para HTTPS.
[11:56 - 11:56] Estou informando
[11:56 - 11:57] que eu vou usar
[11:57 - 11:58] o Let's Encrypt aqui.
[11:58 - 11:59] O Revit, pessoal,
[11:59 - 12:01] ele roda nessa porta aqui, ó.
[12:02 - 12:03] 15672, tá?
[12:03 - 12:05] Então a porta HTTP do Revit.
[12:06 - 12:07] Essa porta aqui, tá bom?
[12:07 - 12:08] E aqui, pessoal,
[12:08 - 12:08] aqui em cima
[12:08 - 12:09] eu vou demonstrar
[12:09 - 12:11] para vocês um ponto importante
[12:11 - 12:12] também que é esse ports aqui, ó.
[12:13 - 12:14] Nesse ports, pessoal,
[12:15 - 12:16] eu coloquei o seguinte aqui.
[12:17 - 12:18] O Revit, por padrão,
[12:18 - 12:20] tem a porta 5672.
[12:20 - 12:22] É a porta padrão dele.
[12:22 - 12:23] Então eu vou deixar
[12:23 - 12:24] essa porta exposta
[12:24 - 12:25] porque pode ser
[12:25 - 12:27] que você queira acessar
[12:27 - 12:27] o seu Revit
[12:27 - 12:28] de uma outra máquina.
[12:29 - 12:30] Uma máquina externa
[12:30 - 12:31] ao seu Swarm.
[12:31 - 12:32] E é muito comum
[12:32 - 12:33] as pessoas fazerem isso.
[12:33 - 12:34] Você montar ali
[12:34 - 12:35] um servidor
[12:35 - 12:36] totalmente fora
[12:36 - 12:36] do seu Swarm
[12:36 - 12:37] e ele ser
[12:37 - 12:39] o seu servidor de filas, tá?
[12:39 - 12:40] Até para compartilhar
[12:40 - 12:41] entre projetos, tudo, né?
[12:41 - 12:42] Então eu não sei
[12:42 - 12:43] como é que você vai fazer
[12:43 - 12:44] a sua infra aí,
[12:44 - 12:45] mas geralmente
[12:45 - 12:46] você vai querer acessar.
[12:46 - 12:47] Lembrando, pessoal,
[12:47 - 12:48] de configurar
[12:48 - 12:49] essa porta aqui
[12:49 - 12:51] no Firewall, tá bom?
[12:51 - 12:52] Na grande maioria
[12:52 - 12:53] das vezes, pessoal,
[12:53 - 12:54] você não vai querer
[12:54 - 12:55] acessar o seu Revit externamente.
[12:55 - 12:56] Então você pode vir aqui, ó,
[12:56 - 12:57] e publicar.
[12:57 - 12:58] Eu vou deixar
[12:58 - 12:59] a minha despublicada,
[13:00 - 13:01] a minha porta comentada,
[13:01 - 13:02] porque eu não vou
[13:02 - 13:03] querer utilizar isso daí.
[13:03 - 13:04] Mas eu tenho certeza, pessoal,
[13:04 - 13:04] que em algum momento
[13:04 - 13:05] você vai precisar
[13:05 - 13:07] fazer esse acesso.
[13:07 - 13:08] Então é só você vir aqui
[13:08 - 13:11] e remover esse comentário aqui, ó,
[13:11 - 13:13] remover essa entradinha aqui, ó,
[13:13 - 13:15] adicionar esse portes aqui
[13:15 - 13:16] para que você possa fazer.
[13:16 - 13:17] Então fica a seu critério, pessoal.
[13:17 - 13:18] No meu caso,
[13:18 - 13:18] aqui no curso,
[13:19 - 13:19] eu não vou fazer
[13:19 - 13:20] acesso externo,
[13:20 - 13:21] então eu não vou deixar.
[13:21 - 13:23] Mas se você for fazer
[13:23 - 13:23] um acesso externo,
[13:24 - 13:25] você vai publicar a porta,
[13:25 - 13:27] você vai configurar
[13:27 - 13:27] um Firewall nela,
[13:28 - 13:28] tá bom?
[13:28 - 13:30] E aí você vai permitir
[13:30 - 13:31] que os IPs acessarem,
[13:31 - 13:32] IPs específicos
[13:32 - 13:33] acessarem
[13:33 - 13:34] a porta do seu Revit.
[13:35 - 13:36] E eu vou ter um volume, pessoal,
[13:36 - 13:37] o Revit e o McData.
[13:38 - 13:39] Que dentro do container
[13:39 - 13:39] fica em
[13:39 - 13:40] barra var lib
[13:40 - 13:42] Revit MQ.
[13:42 - 13:43] E aqui embaixo
[13:43 - 13:44] eu vou ter a definição
[13:44 - 13:45] desse volume, né,
[13:45 - 13:46] o nome do volume
[13:46 - 13:46] como,
[13:46 - 13:47] marcado como externo,
[13:48 - 13:49] o mesmo para a rede, né,
[13:49 - 13:50] a rede também aqui
[13:50 - 13:51] está marcada como externo.
[13:51 - 13:52] Então, recapitulando, pessoal,
[13:53 - 13:54] verificar a versão
[13:54 - 13:55] que vocês querem utilizar.
[13:56 - 13:56] Vem aqui, ó,
[13:56 - 13:58] configura o usuário
[13:58 - 13:58] e a senha,
[13:59 - 14:00] usuário e senha.
[14:00 - 14:01] E aqui embaixo
[14:01 - 14:01] vocês mudam
[14:01 - 14:02] o nome,
[14:02 - 14:03] o endereço
[14:03 - 14:04] que vai ter o painel
[14:04 - 14:04] do seu Revit
[14:04 - 14:05] antes de ir lá
[14:05 - 14:06] e publicar ele
[14:06 - 14:08] lá no seu Swarm.
[14:09 - 14:11] Antes de executar
[14:11 - 14:12] o Revit MQ
[14:12 - 14:12] ali no Swarm,
[14:12 - 14:13] eu preciso ter certeza
[14:13 - 14:14] que o DNS
[14:14 - 14:15] foi propagado.
[14:16 - 14:16] Então, eu vou copiar
[14:16 - 14:17] aqui o endereço
[14:17 - 14:19] que eu quero, né,
[14:19 - 14:19] que eu lancei
[14:19 - 14:20] lá no Cloudflare.
[14:21 - 14:22] Lembrando, pessoal,
[14:22 - 14:23] se você usa o Cloudflare
[14:23 - 14:24] é imediato
[14:24 - 14:25] praticamente a propagação.
[14:25 - 14:26] Se você não usa
[14:26 - 14:27] o Cloudflare,
[14:27 - 14:28] recomendo que vocês
[14:28 - 14:29] façam esse procedimento
[14:29 - 14:30] aqui
[14:30 - 14:31] para verificar
[14:31 - 14:32] se realmente
[14:32 - 14:33] está propagado
[14:33 - 14:34] o DNS.
[14:34 - 14:35] eu vou vir aqui
[14:35 - 14:36] para baixo,
[14:36 - 14:37] vai ter aqui a opção
[14:37 - 14:37] CNAME,
[14:37 - 14:38] eu vou clicar aqui
[14:38 - 14:39] no CNAME
[14:39 - 14:40] e eu vou colar
[14:40 - 14:40] o meu endereço aqui
[14:40 - 14:41] e eu vou clicar
[14:41 - 14:42] em CNAME LOCAP.
[14:43 - 14:44] Olha lá, pessoal,
[14:44 - 14:44] já propagou,
[14:45 - 14:45] ele já encontrou
[14:45 - 14:49] aqui o endereço, né?
[14:49 - 14:49] Então,
[14:50 - 14:50] RMQ,
[14:50 - 14:51] agência 5,
[14:51 - 14:52] apontando para o Manager 1,
[14:52 - 14:53] tá do tipo CNAME,
[14:54 - 14:55] registro DNS publicado,
[14:56 - 14:58] registro DNS encontrado.
[14:58 - 14:58] Então,
[14:58 - 14:59] significa que está
[14:59 - 15:00] devidamente publicado
[15:00 - 15:00] aqui
[15:00 - 15:02] o meu DNS.
[15:02 - 15:04] Então, pessoal,
[15:04 - 15:04] fazer isso daí
[15:04 - 15:06] antes de executar
[15:06 - 15:07] o stack no servidor,
[15:07 - 15:08] senão o traffic
[15:08 - 15:09] não vai gerar
[15:09 - 15:10] para você o SSL
[15:10 - 15:11] e aí você vai receber
[15:11 - 15:12] uma punição
[15:12 - 15:13] de 15 minutos
[15:13 - 15:14] e a cada tentativa
[15:14 - 15:15] mais 15 minutos
[15:15 - 15:16] e vai atrapalhar você
[15:16 - 15:17] de instalar o sistema.
[15:17 - 15:18] Então,
[15:18 - 15:18] primeiro,
[15:19 - 15:19] lança o DNS,
[15:20 - 15:21] configura o stack,
[15:21 - 15:22] depois lança o stack
[15:22 - 15:23] no Swarm
[15:23 - 15:25] só quando o seu DNS
[15:25 - 15:26] estiver propagado.
[15:27 - 15:28] Pessoal,
[15:28 - 15:29] agora que eu já
[15:29 - 15:30] configurei aqui
[15:30 - 15:31] e já verifiquei, né?
[15:31 - 15:32] a propagação do meu DNS,
[15:33 - 15:34] eu vou efetivamente
[15:34 - 15:36] instalar o RabbitMQ
[15:36 - 15:38] lá no meu Swarm.
[15:38 - 15:38] Então,
[15:38 - 15:39] eu vou copiar aqui
[15:39 - 15:40] o meu stack, né?
[15:40 - 15:40] Lembrando sempre
[15:40 - 15:42] de editar ele na sua máquina
[15:42 - 15:43] e depois você vem aqui
[15:43 - 15:44] e cola.
[15:44 - 15:45] Eu vou clicar aqui
[15:45 - 15:46] em stacks,
[15:46 - 15:47] adicionar stack
[15:47 - 15:48] e eu vou colar aqui
[15:48 - 15:50] o meu RabbitMQ.
[15:50 - 15:51] Tá, pessoal?
[15:51 - 15:51] Copiar aqui
[15:51 - 15:53] o nome do serviço.
[15:53 - 15:53] Então,
[15:53 - 15:54] o nome do stack
[15:54 - 15:55] vai ser o mesmo nome
[15:55 - 15:56] do serviço
[15:56 - 15:57] para manter aqui
[15:57 - 15:57] o padrão
[15:57 - 15:59] do nosso curso, tá?
[15:59 - 16:00] eu vou habilitar aqui
[16:00 - 16:00] o botão
[16:00 - 16:02] deploy stack.
[16:02 - 16:03] Ele vai fazer o quê, pessoal?
[16:03 - 16:03] Ele já vai criar
[16:03 - 16:04] para mim aqui
[16:04 - 16:04] o serviço
[16:04 - 16:05] do Rabbit.
[16:05 - 16:05] Olha lá.
[16:06 - 16:07] Vai fazer como
[16:07 - 16:08] preparem aqui, né?
[16:08 - 16:08] Ou seja,
[16:08 - 16:09] está baixando essa imagem
[16:09 - 16:10] aqui no meu manager
[16:10 - 16:11] para efetivamente
[16:11 - 16:12] ele poder
[16:12 - 16:13] executar a aplicação.
[16:14 - 16:15] Demora poucos segundos.
[16:16 - 16:17] Eu já tenho aqui
[16:17 - 16:18] o RabbitMQ
[16:18 - 16:19] então rodando
[16:19 - 16:20] no meu servidor.
[16:20 - 16:21] Eu posso clicar aqui
[16:21 - 16:22] e acompanhar
[16:22 - 16:23] os logs dele, né?
[16:23 - 16:23] Então,
[16:23 - 16:25] aqui estão os logs dele.
[16:25 - 16:26] Tudo certinho.
[16:26 - 16:27] Eu também posso, pessoal,
[16:27 - 16:29] vir aqui no meu RabbitMQ
[16:29 - 16:30] e acompanhar os stats.
[16:30 - 16:30] Então,
[16:31 - 16:31] aqui nos stats
[16:31 - 16:32] vocês vão poder ter
[16:32 - 16:33] essa noção
[16:33 - 16:35] de consumo dele.
[16:35 - 16:36] O quanto de CPU
[16:36 - 16:37] e o quanto de memória.
[16:37 - 16:37] Então,
[16:37 - 16:38] eu tenho uma CPU
[16:38 - 16:39] então vai até 100%.
[16:39 - 16:41] O quanto de memória
[16:41 - 16:42] vai até 1024.
[16:43 - 16:43] Então,
[16:43 - 16:43] vocês vão ficar
[16:43 - 16:44] balanceando isso daí.
[16:44 - 16:45] Luiz,
[16:45 - 16:45] preciso fazer um upgrade
[16:45 - 16:46] de CPU.
[16:46 - 16:47] Vai no stack,
[16:47 - 16:48] muda a CPU,
[16:48 - 16:49] atualiza o stack
[16:49 - 16:50] e está tudo beleza.
[16:50 - 16:51] Pode ver, pessoal,
[16:51 - 16:51] que ele é um sistema
[16:51 - 16:53] super leve.
[16:53 - 16:54] Ele roda bem levinho mesmo.
[16:55 - 16:55] Dificilmente vocês vão ter
[16:55 - 16:56] algum problema ali.
[16:56 - 16:58] em rodar o RabbitMQ.
[16:58 - 16:59] Mas está prontinho
[16:59 - 17:01] e está configurado.
[17:01 - 17:02] Agora, pessoal,
[17:02 - 17:03] eu vou testar então
[17:03 - 17:03] o painel dele.
[17:04 - 17:06] Que é o nosso RMQ.
[17:06 - 17:08] Eu vou clicar nesse RMQ
[17:08 - 17:09] e eu vou acessar
[17:09 - 17:10] aqui no navegador.
[17:13 - 17:14] Ele vai pedir para mim
[17:14 - 17:15] aqui um usuário e senha.
[17:15 - 17:17] Que é aquele usuário e senha
[17:17 - 17:18] que eu especifiquei
[17:18 - 17:18] aqui no stack.
[17:18 - 17:19] Que no meu caso
[17:19 - 17:20] é o usuário e senha mesmo.
[17:21 - 17:21] Então,
[17:21 - 17:22] eu vou pôr o usuário
[17:22 - 17:23] e senha.
[17:23 - 17:24] Você vai colocar aí
[17:24 - 17:25] as informações
[17:25 - 17:26] que você definiu.
[17:27 - 17:28] Feito isso, pessoal,
[17:28 - 17:28] está aqui,
[17:28 - 17:29] prontinho,
[17:30 - 17:30] instalado
[17:30 - 17:32] e configurado
[17:32 - 17:33] o meu RabbitMQ
[17:33 - 17:34] já com SSL,
[17:34 - 17:35] já com acesso
[17:35 - 17:36] aqui via web
[17:36 - 17:38] sem problema nenhum.
[17:38 - 17:39] Está rodando aqui
[17:39 - 17:39] o meu node.
[17:40 - 17:41] Tudo bonitinho, pessoal.
[17:41 - 17:41] Então,
[17:42 - 17:43] facinho de instalar
[17:43 - 17:43] e configurar
[17:43 - 17:44] o RabbitMQ.
[17:46 - 17:46] Pessoal,
[17:46 - 17:47] em algum momento
[17:47 - 17:48] você vai querer atualizar
[17:48 - 17:48] o seu Rabbit.
[17:49 - 17:50] Mas, de novo,
[17:50 - 17:51] vou frisar aqui para vocês.
[17:52 - 17:53] O Rabbit, pessoal,
[17:53 - 17:54] não é um sistema
[17:54 - 17:55] que vocês ficam atualizando
[17:55 - 17:56] o tempo inteiro.
[17:56 - 17:56] Então,
[17:57 - 17:58] geralmente,
[17:58 - 17:59] você não vai fazer
[17:59 - 18:00] um update na imagem,
[18:01 - 18:02] a não ser que você queira
[18:02 - 18:02] e entenda
[18:02 - 18:04] que é um processo
[18:04 - 18:04] que você tem que fazer
[18:04 - 18:05] testes ali,
[18:05 - 18:05] tudo.
[18:06 - 18:07] Não tem como fazer
[18:07 - 18:08] downgrade do Rabbit,
[18:08 - 18:09] tá bom?
[18:09 - 18:11] E mais comum
[18:11 - 18:11] vai ser você fazer
[18:11 - 18:12] um update ali
[18:12 - 18:13] de recurso,
[18:13 - 18:13] de CPU,
[18:13 - 18:14] de memória.
[18:14 - 18:15] Então,
[18:15 - 18:16] aqui, pessoal,
[18:16 - 18:16] se você for fazer
[18:16 - 18:18] um update de versão dele,
[18:18 - 18:19] é só você colocar
[18:19 - 18:20] aqui a versão.
[18:21 - 18:21] Então,
[18:21 - 18:22] você vai acessar
[18:22 - 18:23] aqui o Docker Hub dele
[18:23 - 18:24] e você vai copiar
[18:24 - 18:25] aqui essa versão,
[18:25 - 18:27] o RabbitMQ 3.12.14,
[18:27 - 18:28] por exemplo,
[18:28 - 18:29] e vai colocar ali
[18:29 - 18:30] sempre pegando
[18:30 - 18:31] a imagem management
[18:31 - 18:32] para poder ter
[18:32 - 18:33] o painel administrativo
[18:33 - 18:34] dele, né?
[18:34 - 18:35] E também você pode
[18:35 - 18:35] vir aqui
[18:35 - 18:37] e melhorar
[18:37 - 18:38] os recursos, né?
[18:38 - 18:39] Ah, Luiz,
[18:39 - 18:40] vou pôr 2 GB
[18:40 - 18:41] de memória para ele.
[18:43 - 18:44] Por exemplo,
[18:44 - 18:46] para poder...
[18:46 - 18:52] Coloquei 2 GB
[18:52 - 18:52] de memória
[18:52 - 18:53] para ele aqui,
[18:53 - 18:53] uma CPU,
[18:54 - 18:54] ou você pode
[18:54 - 18:56] pôr 1.5 CPU,
[18:56 - 18:56] uma CPU e meia,
[18:57 - 18:57] ou você pode
[18:57 - 18:59] pôr duas CPUs,
[18:59 - 18:59] enfim,
[18:59 - 19:00] você pode vir aqui
[19:00 - 19:00] e definir
[19:00 - 19:03] o quanto de recurso
[19:03 - 19:03] que você quer
[19:03 - 19:04] oferecer
[19:04 - 19:05] para esse seu Rabbit.
[19:05 - 19:06] Aí você vai vir
[19:06 - 19:07] no Portainer,
[19:07 - 19:08] Stacks,
[19:09 - 19:09] vai achar
[19:09 - 19:10] aqui o stack
[19:10 - 19:11] do seu Rabbit,
[19:11 - 19:12] vai clicar em Editor,
[19:12 - 19:13] você vai apagar
[19:13 - 19:14] esse stack
[19:14 - 19:14] que está aqui,
[19:14 - 19:15] vai colar
[19:15 - 19:15] esse novo
[19:15 - 19:16] no lugar,
[19:16 - 19:17] vai apertar
[19:17 - 19:18] aqui a opção
[19:18 - 19:18] Prune,
[19:18 - 19:19] caso você queira
[19:19 - 19:20] fazer o download
[19:20 - 19:21] da imagem
[19:21 - 19:22] mais recente,
[19:22 - 19:23] você habilita,
[19:23 - 19:23] se você não quiser
[19:23 - 19:25] fazer um update,
[19:25 - 19:26] você desabilita
[19:26 - 19:26] isso daqui,
[19:27 - 19:27] e aí pronto,
[19:27 - 19:28] ele vai matar
[19:28 - 19:29] lá o seu Rabbit,
[19:29 - 19:30] ele vai criar
[19:30 - 19:30] um outro Rabbit
[19:30 - 19:31] no lugar agora
[19:31 - 19:32] com duas CPUs
[19:32 - 19:33] e 2 GB
[19:33 - 19:33] de memória,
[19:34 - 19:34] tá?
[19:34 - 19:34] Ele vai fazer
[19:34 - 19:35] isso aí rapidinho
[19:35 - 19:35] para você,
[19:36 - 19:36] é um sistema
[19:36 - 19:37] super lab,
[19:37 - 19:38] sobe super rápido,
[19:38 - 19:39] está prontinho lá,
[19:39 - 19:39] pessoal.
[19:40 - 19:40] Clicou aqui
[19:40 - 19:41] no Rabbit
[19:41 - 19:41] que está rodando,
[19:41 - 19:42] vem aqui em Logs
[19:42 - 19:43] e dá uma conferidinha,
[19:44 - 19:45] está tudo certinho.
[19:46 - 19:46] Olha lá,
[19:46 - 19:48] servidor iniciado
[19:48 - 19:51] com o Startup Complete,
[19:51 - 19:52] então ele rodou
[19:52 - 19:53] efetivamente aqui
[19:53 - 19:54] o seu Rabbit,
[19:55 - 19:55] está tudo funcionando,
[19:56 - 19:56] você pode até vir aqui
[19:56 - 19:57] e remover
[19:57 - 19:58] essa versão vermelhinha
[19:58 - 19:59] aqui para liberar
[19:59 - 20:00] espaço para vocês ali,
[20:00 - 20:00] tá?
[20:01 - 20:02] Super simples,
[20:02 - 20:03] super fácil
[20:03 - 20:04] de fazer o update
[20:04 - 20:04] do seu Rabbit.

---

## 📄 Transcrição Integral Contínua

Pessoal, nesse módulo eu vou mostrar pra vocês como instalar e configurar o RabbitMQ. O RabbitMQ é um dos sistemas de fila mais populares dentro do universo Open Source e que é largamente utilizado no mundo da programação.
É interessante pessoal que esse recurso que é muito usado na programação também é bem utilizado aqui no universo NoCode.
Então há dois anos atrás eu comecei a fazer conteúdo de RabbitMQ e acabou que ele se popularizou ali no sistema, principalmente nesse universo aqui do N8N.
Pessoal, o RabbitMQ também é totalmente opcional, mas eu recomendo demais que vocês instalem ele e usem o RabbitMQ, por exemplo, com a Evolution API e também com o N8N.
A Evolution API pode colocar todas as mensagens que vocês recebem, todos os webhooks dela dentro do Rabbit, ao invés de você receber como um webhook.
E no N8N pessoal, você vai poder ter uma fila de verdade.
Aqui na PromoveWeb tem um curso de RabbitMQ com N8N pra que você possa fazer muito bom uso dessa fila profissional,
Dessa fila que é uma fila de mercado mesmo, é um sistema que compensa muito vocês investirem um tempo e aprender mais sobre ele, tá?
E aqui pessoal, a gente vai utilizar a imagem oficial do Rabbit, que também é uma imagem oficial aqui do Docker, tá?
Então o Rabbit também foi embarcado aí nessas imagens oficiais do Docker Hub aqui, tá pessoal?
A versão que eu vou usar com vocês aqui é a seguinte, deixa eu dar um zoom pra vocês verem aqui, ó.
3.12.14, então na gravação dessa aula, pessoal, essa aqui é a última versão do Rabbit.
Então quando você estiver assistindo essa aula, acessa esse link que eu vou deixar aqui e verifica qual que é a versão adequada e a versão mais recente pra você poder utilizar.
Pessoal, é o seguinte, o Rabbit tá na versão 3, ainda nesse ano em 2024 eu acredito que o Rabbit vá pra versão 4, já tá em beta, já tá em teste a versão 4 do Rabbit
e vai ter uma série de modificações ali, então eu acredito que nós vamos ficar um bom tempo rodando a versão 3 aqui, tá?
E recomendo pessoal que vocês fixem essa versão aqui 3.12.14 ou quando vocês forem utilizar aí no futuro, verifica qual que é a versão estável aqui do Rabbit, tá?
Quando vocês forem instalar ele. Por que, pessoal? Porque às vezes vocês não querem algum tipo de update.
Dentro do mundo 3.12 do Rabbit, beleza. Então vai tranquilo quando sair, por exemplo, o 3.12.15, mas quando for pro 3.13, já fica atento, tá pessoal?
Observe na comunidade aqui se tem algum alerta, se tem algum vídeo no nosso YouTube falando dessa versão, se tem alguma incompatibilidade ali, porque é um sistema muito crítico, pessoal.
E também não é um sistema que vocês vão ficar sempre atualizando.
Geralmente você pega uma versão do Rabbit e você fica com ela até ter real necessidade de fazer um update, tá pessoal?
Então, fica com alerta.
Outro ponto aqui, pessoal, é o seguinte.
O Rabbit, você pode ter ele só o motor dele, só o Rabbit, só o sistema básico, só a API.
E também tem essa versão, essa imagem, Management, que você vai ter ali o painel administrativo dele.
Então se eu pegar aqui a 3.12.14 Alpine, é só o Rabbit, é só a API, sem o painel.
Essa versão 3.12.14 Management Alpine, essa versão aqui vai ter o painel que a gente vai utilizar no curso.
É um curso de no-code, então eu tenho que ter painel para gerenciar as coisas.
Geralmente em produção, a gente até tira o painel, deixa só rodando mesmo lá a API.
Mas, pessoal, isso aí é para o usuário extremamente experiente.
No nosso caso aqui, a gente vai usar assim com o painel.
E a versão Alpine, pessoal, é só para ter um ganho aí de disco, né?
Então pode ver, a versão Alpine tem, cadê aqui?
75 MB.
A versão sem ser Alpine tem 107 MB.
Então eu consigo reduzir um pouco ali o uso do disco usando essas imagens que são Alpine, né?
Então ele saiu aqui na gravação desse vídeo há 22 dias atrás, esse release aqui.
Então eu vou usar esse release nessa aula.
Você aí no futuro que estiver assistindo esse curso, abre esse link do Docker Hub e verifica qual que vai ser a versão que vocês vão utilizar aí na tração de vocês.
Pessoal, deixei aqui então uma chegadinha para vocês o stack do Revit, todo documentado, todo comentado, para que vocês possam entender cada item dele, tá?
É um stack bem simples também, mas tem que ter alguma tensão aqui em alguns detalhes, tá?
Então, pessoal, eu vou ter um Revit MQ, um serviço chamado Revit MQ na minha rede.
Então, geralmente, quando você for configurar ele, você vai utilizar esse nome interno dentro do seu Swarm, tá?
Então fica mais prático para vocês também fazerem esse acesso, tá bom?
A imagem, pessoal, vai ser a 3.12.14 Management Alpine, né?
Então vocês vão acessar lá o Docker Hub.
Eu deixei para vocês aqui o link, né?
Do Docker Hub para vocês verem qual que é a versão mais recente.
Só evita de utilizar o Latest, tá, pessoal?
Vamos evitar aqui no curso de evitar de usar a versão Latest.
Aqui, pessoal, o Revit, especificamente, ele tem um conceito interno dele
que ele vai armazenar o banco de dados com o nome do hostname do servidor.
E aí nós temos um problema no universo do Docker.
Quando você usa o Revit no Docker, cada vez que você cria um container,
o Docker muda o hostname daquele container.
Então, em teoria, sempre que eu atualizar, ou sempre que eu reiniciar,
ou sempre que ele travar e criar um novo container,
ele vai perder o banco de dados.
Para evitar isso, o Docker permite que eu fixe o hostname,
que é o que eu fiz aqui com vocês.
Então, desse modo, pessoal, vocês não vão perder o banco de dados do Revit,
independente de atualizar, reiniciar, fazer update, tá bom?
Então, o nosso hostname vai ser RevitMQ, tá?
Se você vier futuramente mudar esse nome, você vai perder o seu banco de dados.
Então, tem como resolver isso no Docker,
mas é uma maneira que o Revit tem de trabalhar, tá bom?
Aqui, pessoal, no EntryPoint, ele tem um EntryPoint, né?
Vai ser o DockerEntryPointSH, o clássico, né?
Esse EntryPoint aqui.
E o comando que eu vou passar vai ser RevitMQServer,
que é para instanciar mesmo ali a aplicação,
sem passar nenhum parâmetro para ele, tá?
Pessoal, esse nosso Revit vai rodar na nossa rede Network SwarmPublic.
Então, aqui embaixo, ela também está declarada, né?
Nossa rede Network SwarmPublic.
Caso você tenha outra rede,
caso você tenha feito uma customização de rede,
tem que mudar lá em cima e tem que mudar aqui embaixo também, tá bom?
E, pessoal, variável de ambiente,
são quatro variáveis de ambiente.
Aqui, pessoal, eu vou configurar um cookie,
que é um cookie de autenticação do Revit.
Uma vez que vocês configuraram isso, vocês nunca mais vão poder modificar esse cookie,
senão vocês perdem um banco de dados,
perdem o acesso ao Revit.
Por isso que é importante editar o stack na sua máquina,
manter uma cópia dele e colocar essa cópia no servidor,
porque eu não posso perder isso daqui, tá, pessoal?
Então, uma vez que vocês vão colocar aqui uma sequência de caracteres,
vocês podem colocar qualquer sequência de caracteres,
só não coloquem caracteres especiais, espaço em branco,
evita isso daí, tá?
Isso aqui vai ter que ficar fixo,
nunca mais vai ser modificado aqui no seu Revit.
Pessoal, o hostname padrão do Revit é uma barra.
Isso aí torna ele um pouco incompatível com alguns sistemas,
fica bem difícil de configurar.
Então, eu vou definir aqui um hostname diferente,
não vai ser barra, vai ser default.
Você pode, inclusive, vir aqui e colocar um outro nome,
mas eu recomendo que você use esse default aqui
para ficar padrãozinho para vocês, né?
Desculpa aí o trocadilho do padrão com default,
mas pelo menos vai ficar mais padronizado para vocês
esse nome aí ao longo do tempo, tá?
Aqui vocês vão especificar qual vai ser o usuário e senha
que vocês vão utilizar para configurar o Revit nos sistemas
e esse mesmo usuário e senha,
vocês vão acessar o painel.
Então, cria um usuário e cria uma senha forte aí,
eu vou deixar para vocês aqui um link
para vocês poderem criar esse usuário e senha forte.
Aqui no curso, para fim didático,
eu vou usar esse daqui mesmo, tá?
Pessoal, aqui no deploy,
ele vai ser replicado somente uma réplica,
a gente não se...
se você não faz uma...
você não vai replicar aí o Revit, tá bom?
E no nosso caso, pessoal,
eu vou rodar ele no meu manager também.
De novo, pessoal,
Luiz, eu vou ter um Revit grande,
eu vou ter um sistema aqui
que vai ter uma carga de trabalho muito grande,
cria um servidorzinho,
uma VPS só para ele,
coloca no seu Swarm e instala e move o seu Revit para lá.
Luiz, não vai ser um Revit grande,
é um Revit comum,
você pode pôr no manager,
você pode pôr com os bancos de dados.
No meu caso aqui, pessoal,
a minha ideia aqui nesse curso é proteger um pouco vocês de possíveis problemas.
Então eu prefiro colocar o Revit aqui no meu manager
do que colocar o Revit no banco de dados.
Eu vou deixar todo o recurso do banco de dados para banco de dados.
Fila é uma coisa temporária,
então ele vai criar,
ele vai apagar,
ele vai criar,
ele vai apagar,
então a fila vai ficar se mexendo ali ao longo do tempo.
O banco não é uma outra pegada,
tá bom?
Então no meu caso aqui,
eu vou rodar ele no meu manager mesmo,
mas você fica livre para rodar ele no seu Swarm,
aonde você quiser, tá?
Só não recomendo que você rode ele junto aos bancos de dados.
E se for um Revit grande,
se você tem a pretensão de utilizar bastante mesmo ele,
crie uma VPS só para ele,
dá lá recurso só para ele, tá bom?
E aqui, pessoal,
como eu não vou fazer um uso tão extenso dele,
eu vou liberar para ele uma CPU e um giga de memória,
que vai ser o nosso padrão aqui para a instalação das aplicações.
Lembrando que você vai ter que acompanhar o uso da ferramenta,
vai ter que monitorar ela,
para vir aqui e fazer algum upgrade de recurso.
Pessoal, o Revit vai ter um acesso a HTTP,
então eu tenho um painel web para poder gerenciar ele.
Então o que eu tenho que fazer?
Aqui nos labels,
vocês vão vir aqui no label, pessoal,
e eu vou mudar esse endereço aqui.
Eu vou chamar de RMQ,
que é um padrão que eu uso de Revit,
só nunca usem, pessoal, o nome do sistema na URL, tá?
Então não coloquem Revit aqui,
usa alguma sigla,
usa algum outro nome, tá bom?
Filas,
o que você achar mais interessante,
só não coloca o nome da aplicação,
na URL.
Então no meu caso aqui é agenciacinca.com.br.
Então eu vou ter aqui o meu
rmq.agenciacinca.com.br.
O que eu vou fazer?
Eu vou acessar o meu Cloudflare
e eu vou lá adicionar essa entrada
lá no meu DNS,
para poder aguardá-la propagar
e aí sim eu continuar com a minha instalação, tá pessoal?
Então eu vou acessar aqui o meu Cloudflare.
se você usa o Cloudflare,
fica tranquilo porque ele propaga na hora, né?
Se você não usa o Cloudflare,
você vai ter que aguardar a propagação, tá?
Então eu vou adicionar aqui uma nova entrada
do tipo CNAME,
que vai ter esse nome, né?
rmq.agenciacinca.com.br
apontando para o meu
manager01.agenciacinca.com.br.
Então vai ficar muito mais prático
para mim trabalhar assim, né?
Tiro o proxy e coloco
painel administrativo
do Revit.mq.
Eu vou salvar
sempre comentando
as entradas de DNS
para que fique mais fácil
para vocês entenderem
no futuro o que é
cada uma dessas entradas aqui, tá?
Feito isso, pessoal,
vamos continuar aqui o nosso stack então.
Vou explicar um pouquinho para vocês.
Então eu estou habilitando o traffic nele.
Eu estou informando
qual vai ser a URL
que vai receber as requisições
para esse serviço, né?
Ou seja,
qual que é a URL
e o endereço do meu traffic.
Estou informando
que se chegar
uma requisição HTTP
é para dar um redirect
para HTTPS.
Estou informando
que eu vou usar
o Let's Encrypt aqui.
O Revit, pessoal,
ele roda nessa porta aqui, ó.
15672, tá?
Então a porta HTTP do Revit.
Essa porta aqui, tá bom?
E aqui, pessoal,
aqui em cima
eu vou demonstrar
para vocês um ponto importante
também que é esse ports aqui, ó.
Nesse ports, pessoal,
eu coloquei o seguinte aqui.
O Revit, por padrão,
tem a porta 5672.
É a porta padrão dele.
Então eu vou deixar
essa porta exposta
porque pode ser
que você queira acessar
o seu Revit
de uma outra máquina.
Uma máquina externa
ao seu Swarm.
E é muito comum
as pessoas fazerem isso.
Você montar ali
um servidor
totalmente fora
do seu Swarm
e ele ser
o seu servidor de filas, tá?
Até para compartilhar
entre projetos, tudo, né?
Então eu não sei
como é que você vai fazer
a sua infra aí,
mas geralmente
você vai querer acessar.
Lembrando, pessoal,
de configurar
essa porta aqui
no Firewall, tá bom?
Na grande maioria
das vezes, pessoal,
você não vai querer
acessar o seu Revit externamente.
Então você pode vir aqui, ó,
e publicar.
Eu vou deixar
a minha despublicada,
a minha porta comentada,
porque eu não vou
querer utilizar isso daí.
Mas eu tenho certeza, pessoal,
que em algum momento
você vai precisar
fazer esse acesso.
Então é só você vir aqui
e remover esse comentário aqui, ó,
remover essa entradinha aqui, ó,
adicionar esse portes aqui
para que você possa fazer.
Então fica a seu critério, pessoal.
No meu caso,
aqui no curso,
eu não vou fazer
acesso externo,
então eu não vou deixar.
Mas se você for fazer
um acesso externo,
você vai publicar a porta,
você vai configurar
um Firewall nela,
tá bom?
E aí você vai permitir
que os IPs acessarem,
IPs específicos
acessarem
a porta do seu Revit.
E eu vou ter um volume, pessoal,
o Revit e o McData.
Que dentro do container
fica em
barra var lib
Revit MQ.
E aqui embaixo
eu vou ter a definição
desse volume, né,
o nome do volume
como,
marcado como externo,
o mesmo para a rede, né,
a rede também aqui
está marcada como externo.
Então, recapitulando, pessoal,
verificar a versão
que vocês querem utilizar.
Vem aqui, ó,
configura o usuário
e a senha,
usuário e senha.
E aqui embaixo
vocês mudam
o nome,
o endereço
que vai ter o painel
do seu Revit
antes de ir lá
e publicar ele
lá no seu Swarm.
Antes de executar
o Revit MQ
ali no Swarm,
eu preciso ter certeza
que o DNS
foi propagado.
Então, eu vou copiar
aqui o endereço
que eu quero, né,
que eu lancei
lá no Cloudflare.
Lembrando, pessoal,
se você usa o Cloudflare
é imediato
praticamente a propagação.
Se você não usa
o Cloudflare,
recomendo que vocês
façam esse procedimento
aqui
para verificar
se realmente
está propagado
o DNS.
eu vou vir aqui
para baixo,
vai ter aqui a opção
CNAME,
eu vou clicar aqui
no CNAME
e eu vou colar
o meu endereço aqui
e eu vou clicar
em CNAME LOCAP.
Olha lá, pessoal,
já propagou,
ele já encontrou
aqui o endereço, né?
Então,
RMQ,
agência 5,
apontando para o Manager 1,
tá do tipo CNAME,
registro DNS publicado,
registro DNS encontrado.
Então,
significa que está
devidamente publicado
aqui
o meu DNS.
Então, pessoal,
fazer isso daí
antes de executar
o stack no servidor,
senão o traffic
não vai gerar
para você o SSL
e aí você vai receber
uma punição
de 15 minutos
e a cada tentativa
mais 15 minutos
e vai atrapalhar você
de instalar o sistema.
Então,
primeiro,
lança o DNS,
configura o stack,
depois lança o stack
no Swarm
só quando o seu DNS
estiver propagado.
Pessoal,
agora que eu já
configurei aqui
e já verifiquei, né?
a propagação do meu DNS,
eu vou efetivamente
instalar o RabbitMQ
lá no meu Swarm.
Então,
eu vou copiar aqui
o meu stack, né?
Lembrando sempre
de editar ele na sua máquina
e depois você vem aqui
e cola.
Eu vou clicar aqui
em stacks,
adicionar stack
e eu vou colar aqui
o meu RabbitMQ.
Tá, pessoal?
Copiar aqui
o nome do serviço.
Então,
o nome do stack
vai ser o mesmo nome
do serviço
para manter aqui
o padrão
do nosso curso, tá?
eu vou habilitar aqui
o botão
deploy stack.
Ele vai fazer o quê, pessoal?
Ele já vai criar
para mim aqui
o serviço
do Rabbit.
Olha lá.
Vai fazer como
preparem aqui, né?
Ou seja,
está baixando essa imagem
aqui no meu manager
para efetivamente
ele poder
executar a aplicação.
Demora poucos segundos.
Eu já tenho aqui
o RabbitMQ
então rodando
no meu servidor.
Eu posso clicar aqui
e acompanhar
os logs dele, né?
Então,
aqui estão os logs dele.
Tudo certinho.
Eu também posso, pessoal,
vir aqui no meu RabbitMQ
e acompanhar os stats.
Então,
aqui nos stats
vocês vão poder ter
essa noção
de consumo dele.
O quanto de CPU
e o quanto de memória.
Então,
eu tenho uma CPU
então vai até 100%.
O quanto de memória
vai até 1024.
Então,
vocês vão ficar
balanceando isso daí.
Luiz,
preciso fazer um upgrade
de CPU.
Vai no stack,
muda a CPU,
atualiza o stack
e está tudo beleza.
Pode ver, pessoal,
que ele é um sistema
super leve.
Ele roda bem levinho mesmo.
Dificilmente vocês vão ter
algum problema ali.
em rodar o RabbitMQ.
Mas está prontinho
e está configurado.
Agora, pessoal,
eu vou testar então
o painel dele.
Que é o nosso RMQ.
Eu vou clicar nesse RMQ
e eu vou acessar
aqui no navegador.
Ele vai pedir para mim
aqui um usuário e senha.
Que é aquele usuário e senha
que eu especifiquei
aqui no stack.
Que no meu caso
é o usuário e senha mesmo.
Então,
eu vou pôr o usuário
e senha.
Você vai colocar aí
as informações
que você definiu.
Feito isso, pessoal,
está aqui,
prontinho,
instalado
e configurado
o meu RabbitMQ
já com SSL,
já com acesso
aqui via web
sem problema nenhum.
Está rodando aqui
o meu node.
Tudo bonitinho, pessoal.
Então,
facinho de instalar
e configurar
o RabbitMQ.
Pessoal,
em algum momento
você vai querer atualizar
o seu Rabbit.
Mas, de novo,
vou frisar aqui para vocês.
O Rabbit, pessoal,
não é um sistema
que vocês ficam atualizando
o tempo inteiro.
Então,
geralmente,
você não vai fazer
um update na imagem,
a não ser que você queira
e entenda
que é um processo
que você tem que fazer
testes ali,
tudo.
Não tem como fazer
downgrade do Rabbit,
tá bom?
E mais comum
vai ser você fazer
um update ali
de recurso,
de CPU,
de memória.
Então,
aqui, pessoal,
se você for fazer
um update de versão dele,
é só você colocar
aqui a versão.
Então,
você vai acessar
aqui o Docker Hub dele
e você vai copiar
aqui essa versão,
o RabbitMQ 3.12.14,
por exemplo,
e vai colocar ali
sempre pegando
a imagem management
para poder ter
o painel administrativo
dele, né?
E também você pode
vir aqui
e melhorar
os recursos, né?
Ah, Luiz,
vou pôr 2 GB
de memória para ele.
Por exemplo,
para poder...
Coloquei 2 GB
de memória
para ele aqui,
uma CPU,
ou você pode
pôr 1.5 CPU,
uma CPU e meia,
ou você pode
pôr duas CPUs,
enfim,
você pode vir aqui
e definir
o quanto de recurso
que você quer
oferecer
para esse seu Rabbit.
Aí você vai vir
no Portainer,
Stacks,
vai achar
aqui o stack
do seu Rabbit,
vai clicar em Editor,
você vai apagar
esse stack
que está aqui,
vai colar
esse novo
no lugar,
vai apertar
aqui a opção
Prune,
caso você queira
fazer o download
da imagem
mais recente,
você habilita,
se você não quiser
fazer um update,
você desabilita
isso daqui,
e aí pronto,
ele vai matar
lá o seu Rabbit,
ele vai criar
um outro Rabbit
no lugar agora
com duas CPUs
e 2 GB
de memória,
tá?
Ele vai fazer
isso aí rapidinho
para você,
é um sistema
super lab,
sobe super rápido,
está prontinho lá,
pessoal.
Clicou aqui
no Rabbit
que está rodando,
vem aqui em Logs
e dá uma conferidinha,
está tudo certinho.
Olha lá,
servidor iniciado
com o Startup Complete,
então ele rodou
efetivamente aqui
o seu Rabbit,
está tudo funcionando,
você pode até vir aqui
e remover
essa versão vermelhinha
aqui para liberar
espaço para vocês ali,
tá?
Super simples,
super fácil
de fazer o update
do seu Rabbit.
