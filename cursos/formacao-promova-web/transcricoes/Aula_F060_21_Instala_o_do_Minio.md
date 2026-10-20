---
tipo: transcricao-aula
curso: Formação - Promova Web
especialista: Luiz Eduardo Oliveira Fonseca (Promovaweb)
modulo: "02. Setup das Aplicações"
submodulo: "2 Configuração dos Sistemas Base"
tag: "#F060"
message_id: 62
tamanho_mb: 391.41
atualizado: 2026-10-19
---

# #F060 21. Instalação do Minio

- **Curso:** [[cursos/formacao-promova-web/CURSO|Formação - Promova Web (Luiz Eduardo Fonseca)]]
- **Módulo:** `02. Setup das Aplicações` | **Submódulo:** `2 Configuração dos Sistemas Base`
- **Tamanho do Arquivo Original:** `391.41 MB`
- **Cérebro de Referência:** [[cerebros_referencias/Luiz_Eduardo_Promovaweb/PERFIL_E_FRAMEWORKS|Dossiê Promovaweb]]
- **Voltar ao Índice:** [[cursos/formacao-promova-web/00_INDICE_FORMACAO_PROMOVA_WEB|Índice de Aulas]]

---

## ⏱️ Transcrição Detalhada com Carimbos de Tempo

[00:00 - 00:06] Pessoal, nesse curso eu vou mostrar pra vocês como configurar um sistema chamado Minio.
[00:07 - 00:16] Vocês vão poder utilizar o Minio em diversas aplicações, por exemplo, o Chatwoot, o Typebot e o NHN.
[00:16 - 00:24] O Minio é um Object Storage, ele é um servidor, ele é um sistema onde você vai poder armazenar arquivos nesse servidor.
[00:24 - 00:29] Ele é muito diferente de um FTP ou de qualquer outro sistema que vocês conheçam.
[00:29 - 00:38] E ele é compatível com o Amazon S3, o AWS S3, que é um sistema de armazenamento de objetos, de arquivos.
[00:39 - 00:43] Então pessoal, desse universo Open Source, o Minio é um dos mais populares.
[00:44 - 00:52] Por essa questão dele ser um dos primeiros a implementar quase que 100% ali do que o Amazon S3 oferece.
[00:52 - 00:58] E você poder ter toda essa infra aqui na sua VPS rodando aqui dentro do seu Swarm.
[00:58 - 01:03] Então é um sistema muito legal, pessoal, mas eu tenho que falar pra vocês que ele é bem opcional.
[01:03 - 01:09] Você pode rodar o seu Chatwoot sem o Minio, pode rodar o Typebot sem o Minio, sem problema nenhum.
[01:09 - 01:12] Mas, de novo, é um sistema interessante.
[01:12 - 01:19] Eu recomendo que vocês façam, instalem ele no servidor e explorem os benefícios que o Minio pode trazer pra você, tá?
[01:20 - 01:25] E aqui, pessoal, o Minio, ele não é uma imagem oficial do Docker ainda, tá?
[01:25 - 01:31] É uma empresa chamada Minio que oferece essa imagem aqui, tá?
[01:31 - 01:36] E no caso aqui, pessoal, o Minio, a gente também não vai utilizar ali o Latest.
[01:36 - 01:39] Luiz, posso usar o Latest no caso do Minio?
[01:39 - 01:41] Até poderia, pessoal.
[01:41 - 01:46] É que eu vou seguir a regra do curso de fazer vocês usarem uma versão específica, tá bom?
[01:46 - 01:52] Mas, no caso do Minio, o Latest não seria tanto um crime assim como é usar o banco de dados no Latest.
[01:53 - 01:54] Pessoal, de novo, né?
[01:54 - 01:58] O problema de usar o Latest é que ele vai ser sempre atualizado.
[01:59 - 02:03] Então, não tem como você fixar a versão utilizando o Latest.
[02:03 - 02:10] E pode ser que você não queira fazer um upgrade, ou pode ser que o upgrade seja um upgrade major, de mudar uma versão.
[02:11 - 02:19] Nesse caso, pessoal, é perigoso, porque essa versão nova, ela pode ser incompatível de diversas maneiras com a versão anterior.
[02:20 - 02:22] Então, às vezes, não tem como você fazer um downgrade.
[02:22 - 02:27] Então, no geral, pessoal, no âmbito geral, é um pouco complicado utilizar a versão Latest, tá?
[02:27 - 02:33] Então, eu vou seguir essa regra, por mais que o Minio, talvez, não tenha problema nenhum em utilizar o Latest.
[02:33 - 02:39] Eu acho que é uma boa prática vocês evitarem ao máximo possível de utilizar o Latest, tá?
[02:39 - 02:44] Então, aqui no nosso caso, pessoal, pode ver que na gravação desse vídeo, acabou de ter aqui um release, né?
[02:45 - 02:46] Esse release aqui.
[02:46 - 02:53] Então, a gente vai usar essa versão aqui, ó, do Minio, para poder utilizar aqui no curso.
[02:53 - 02:58] Então, eu vou fixar nessa versão aqui, 2024-05-27, tá?
[02:58 - 02:59] Essa vai ser a versão que eu vou utilizar.
[03:00 - 03:06] Quando você, no futuro, estiver assistindo aqui esse curso, é só vocês acessarem, eu vou deixar o link para vocês que querem na aula,
[03:06 - 03:11] acessarem aqui essa página para ver qual que é a versão mais recente que vocês querem, tá?
[03:11 - 03:14] Mas, de novo, pessoal, vamos evitar de utilizar o Latest aqui, tá?
[03:14 - 03:17] Para você ter mais segurança nas suas aplicações.
[03:19 - 03:27] Pessoal, para facilitar aí a vida de vocês, eu já deixei aqui mastigadinho para vocês o stack do Minio, tá?
[03:27 - 03:29] Tudo pronto, tudo documentado aqui, tá bom?
[03:30 - 03:33] Então, vocês vão abrir aqui o stack, eu vou fazer uma visão geral com vocês aqui.
[03:34 - 03:35] Pessoal, o Minio, ele vai rodar...
[03:35 - 03:37] Ele tem dois endereços, né?
[03:37 - 03:39] Daqui a pouco eu vou explicar para vocês um pouco mais sobre isso.
[03:39 - 03:42] Mas ele roda em cima de uma mesma aplicação.
[03:42 - 03:45] Então, você não tem dois serviços do Minio rodando.
[03:46 - 03:47] Luiz, eu poderia fazer?
[03:47 - 03:50] Poderia, pessoal, mas dá mais trabalho.
[03:50 - 03:55] Eu vou recomendar que vocês escalem o Minio lá na frente no nosso curso avançado.
[03:55 - 03:59] Por enquanto, pessoal, eu acho que a gente vai rodar o Minio dessa maneira.
[03:59 - 04:06] Ele vai ser mais que o suficiente para a grande maioria das aplicações que vocês vão conectar nele aqui, tá?
[04:06 - 04:09] Mas entenda, pessoal, que esse sistema Minio aqui, ele é muito poderoso.
[04:09 - 04:12] Então, você conseguiria, nossa, montar um cluster inteiro com ele, tá?
[04:13 - 04:17] Mas aqui no nosso curso, como é um curso básico, nesse momento aqui de nível 1,
[04:17 - 04:22] eu vou fazer com vocês o feijão com arroz para que vocês possam ter o seu Minio rodando.
[04:22 - 04:24] Então, o nosso serviço vai chamar Minio.
[04:24 - 04:27] Sempre que você for configurar o Minio internamente,
[04:27 - 04:32] ou você vai utilizar a URL dele ou até mesmo o nome do serviço.
[04:32 - 04:37] Mas na grande maioria dos casos, pessoal, a gente vai usar uma URL para se referenciar ao Minio.
[04:37 - 04:39] Não vai ser o nome do serviço.
[04:39 - 04:41] Assim como acontece com os bancos de dados, por exemplo, tá?
[04:42 - 04:44] Pessoal, a imagem do Minio vai ser essa daqui, ó.
[04:45 - 04:47] Minio barra Minio, dois pontos.
[04:47 - 04:49] Esse nome estranho que ele faz aqui.
[04:49 - 04:51] Eu nunca entendi o versionamento dele, né?
[04:52 - 04:54] Por que eles não usam o sem ver?
[04:54 - 04:56] Todos os outros usam o sem ver.
[04:57 - 04:58] Mas o release do Minio é feito dessa maneira.
[04:58 - 05:02] Então, eu vou deixar para vocês aqui o link do Docker Hub deles,
[05:02 - 05:05] para que vocês possam acompanhar aqui os releases do Minio.
[05:05 - 05:08] Também não é um sistema que vocês vão ficar sempre atualizando.
[05:09 - 05:11] Vai ser até um pouco difícil acontecer isso daí.
[05:11 - 05:16] Mas, para quem gosta de manter aí, estar sempre na crise da ontem, viver fortes emoções.
[05:17 - 05:20] Então, vocês vão poder acompanhar aqui e acompanhar esses releases, tá?
[05:20 - 05:23] Você pode ver, pessoal, que eles têm uma frequência de releases até que boa.
[05:24 - 05:29] Assim, praticamente aí, mensalmente, vocês vão ter algum pequeno update aqui no Minio, tá?
[05:29 - 05:32] Então, bem simples aqui essa questão da imagem dele.
[05:33 - 05:35] Só é um pouco diferente, só o nome, né?
[05:35 - 05:37] A tag aqui da imagem, né?
[05:37 - 05:43] Pessoal, o Minio, ele vai rodar através desse comando aqui, server,
[05:43 - 05:46] onde eu vou especificar para ele aonde estão os dados do Minio,
[05:46 - 05:49] então, é nesse barra data, né?
[05:49 - 05:52] E eu vou informar para ele o endereço do console, que é na porta 9001.
[05:53 - 05:54] Só que, pessoal, vocês não vão modificar.
[05:55 - 05:56] Nem aqui, nem aqui.
[05:56 - 05:58] Vamos deixar o jeitinho que está aqui, tá?
[05:58 - 06:01] Eu vou colocar ele no meu Docker Swarm público,
[06:01 - 06:02] para que o Traffic possa encontrar ele
[06:02 - 06:05] e outras aplicações também possa encontrar ele.
[06:05 - 06:08] E o Minio, pessoal, a gente vai salvar, né?
[06:08 - 06:12] Você vai ter aqui no Minio, esse volume, que é o Minio Data,
[06:12 - 06:15] que vai apontar dentro do container para a barra data.
[06:15 - 06:17] Pode ver, só que esse barra data aqui, ó,
[06:17 - 06:20] eu passei ele também aqui na hora que eu iniciei o servidor.
[06:20 - 06:24] Então, é ali que ele vai armazenar todos os arquivos que eu encaminhar para ele.
[06:24 - 06:28] Lembrando, pessoal, se você renomear o volume aqui em cima,
[06:28 - 06:31] tem que vir aqui embaixo, ó, e renomear também, tá?
[06:31 - 06:35] Então, o volume que está aí em cima também tem que estar definido aqui embaixo.
[06:35 - 06:39] Então, ele tem o mesmo nome e o external como true, tá bom?
[06:39 - 06:42] O Minio, pessoal, tem só quatro variáveis de ambiente,
[06:42 - 06:46] e acho que vai ser interessante conversar sobre essas variáveis de ambiente aqui.
[06:46 - 06:53] Então, eu vou ter aqui, ó, Minio Root User, que vai ser o usuário padrão principal da aplicação.
[06:53 - 06:55] Eu vou ter o Minio Root Password.
[06:55 - 06:58] Então, pessoal, esse usuário root aqui, ele é o dono da aplicação.
[06:59 - 07:00] Ele tem acesso a tudo.
[07:00 - 07:04] Com ele, você vai poder criar outros usuários dentro do Minio
[07:04 - 07:07] para compartilhar com o cliente, para configurar numa aplicação.
[07:08 - 07:12] Mas entenda que você vai colocar aqui no stack qual vai ser o usuário de senha principal.
[07:12 - 07:15] Uma vez que lançou isso aqui, pessoal, não tem como mudar.
[07:15 - 07:19] É assim com os bancos de dados, também é assim com o Minio, tá?
[07:19 - 07:23] Então, Luiz, estanciei o Minio, criei o Minio, rodei o Minio com esse usuário de senha.
[07:23 - 07:27] Mesmo que você venha aqui no stack e mude o usuário de senha, não vai valer.
[07:27 - 07:29] Pessoal, vai ser o usuário de senha que vocês definiram.
[07:29 - 07:32] Esse usuário já vai estar criado no banco de dados do Minio, tá?
[07:32 - 07:34] Aqui, pessoal, eu vou ter dois endereços.
[07:34 - 07:38] Eu vou ter o endereço do servidor e eu vou ter o endereço do console.
[07:39 - 07:44] O console, pessoal, é o painel que vocês vão utilizar para acessar o seu Minio.
[07:44 - 07:48] Então, eu achei legal ele fazer isso aí, porque ele tira tudo de um painel só.
[07:48 - 07:52] Então, um endereço vai ser para eu acessar o Minio e gerenciar ele.
[07:52 - 07:57] E o outro endereço, que é o server URL, é o endereço, pessoal, que eu vou utilizar
[07:57 - 07:59] para poder acessar publicamente o meu Minio.
[08:00 - 08:05] Então, quando eu for configurar, por exemplo, o ChatWoot, o TypeBot, o NHN,
[08:06 - 08:10] eu vou colocar esse endereço aqui, que vai ser o endereço público da aplicação.
[08:11 - 08:16] Esse daqui, pessoal, é um endereço secretinho meu para eu poder acessar aqui o meu Miniconsole.
[08:16 - 08:21] Então, eu já recomendo que vocês acessem aí o Cloudflare de vocês
[08:21 - 08:25] ou o provedor de DNS que vocês usam, não sei qual que vocês estão usando aí.
[08:25 - 08:31] E eu recomendo muito usar o Cloudflare e já lancem esses endereços apontando ele para o seu manager.
[08:31 - 08:32] Por quê, pessoal?
[08:32 - 08:33] Porque lembra da propagação?
[08:34 - 08:36] Aqui no Cloudflare, propaga em segundos.
[08:36 - 08:44] Mas, dependendo do que você, qual servidor que vocês usem aí de DNS, pode demorar de uma hora até um dia.
[08:44 - 08:45] Então, vai ser assim, pessoal.
[08:45 - 08:50] Eu vou colocar aqui no meu Minio Browser, ou seja, o meu console.
[08:50 - 09:02] Eu vou chamar ele de miniconsole.agenciacinca.com.br
[09:02 - 09:06] Esse daqui é o meu endereço de console, tá?
[09:06 - 09:12] Esse endereço aqui, pessoal, eu vou vir aqui no meu Cloudflare e eu vou lançar esse endereço aqui.
[09:12 - 09:18] Eu vou lançar um cname, miniconsole.agenciacinca, apontando para onde, pessoal?
[09:19 - 09:24] Para o meu manager1.manager01.agenciacinca.com.br
[09:24 - 09:27] Lembra da regrinha de colocar o cname?
[09:27 - 09:29] E no comentário que eu vou colocar, né?
[09:33 - 09:38] Administrativo do Minio Server.
[09:40 - 09:42] Tirar o proxy, sempre tirar o proxy.
[09:42 - 09:45] Então, ó, um cname, miniconsole.agenciacinca.
[09:45 - 09:47] Poderia até não precisar, tá, pessoal?
[09:47 - 09:48] Esse final, agência 5 aqui.
[09:49 - 09:52] Se você colocar o Cloudflare vai ignorar, mas se você deixar ele, ele deixa também, ó.
[09:53 - 09:56] Apontando para manager01.agenciacinca.com.br
[09:56 - 09:57] Salvei aqui.
[09:58 - 10:01] Agora eu vou fazer o seguinte, eu vou lançar o próximo aqui, ó.
[10:01 - 10:02] Que é o meu S3.
[10:03 - 10:11] Então, vai ser o meu S3.agenciacinca.com.br
[10:11 - 10:16] Então, todos os sistemas que eu for configurar, que vão utilizar o Minio, vão utilizar esse endereço.
[10:17 - 10:18] Então, ele é um cname.
[10:18 - 10:19] Eu vou colar aqui.
[10:20 - 10:21] Pode ver, ó, que o Cloudflare entendeu.
[10:22 - 10:24] Se eu venho aqui, pessoal, e removo isso daqui, ó.
[10:24 - 10:25] Repara aqui em cima.
[10:25 - 10:26] Mesmo apagando aqui, ó.
[10:26 - 10:27] Ele ainda entende, ó.
[10:27 - 10:28] Que é o meu S3.
[10:28 - 10:29] Então, tanto faz.
[10:29 - 10:32] Você pôs só o seu domínio, ou você pôs o endereço inteiro ali, tá?
[10:33 - 10:39] O destino, manager01.agenciacinca.com.br
[10:39 - 10:43] O Minio, pessoal, é um sistema acessado somente por HTTP, tá?
[10:44 - 10:47] Então, ó, manager01.agenciacinca.com.br
[10:47 - 10:54] Endereço público do Minio Server.
[10:55 - 10:56] Tiro o proxy.
[10:56 - 10:58] Não vou colocar proxy aqui.
[10:59 - 10:59] E vou clicar em salvar.
[11:00 - 11:04] Então, agora eu tenho os meus dois endereços já publicados aqui no meu DNS.
[11:05 - 11:07] Então, eles já estão em processo de propagação.
[11:08 - 11:11] Antes de eu lançar o stack no servidor, eu tenho que fazer isso daqui.
[11:12 - 11:13] E, pessoal, a regra aqui é clara, tá?
[11:13 - 11:18] Antes de lançar o stack, eu já tenho que estar com o meu endereço propagado.
[11:18 - 11:21] Porque o Minio, ele é um serviço HTTP.
[11:21 - 11:22] Ele precisa disso.
[11:22 - 11:25] A gente não precisa disso para lançar os bancos de dados.
[11:25 - 11:25] Vocês viram aqui, né?
[11:25 - 11:27] O Mongo, o Postgre, o Reds, o MySQL.
[11:28 - 11:34] Mas, para lançar os sistemas que fazem uso de HTTP, a gente tem que fazer isso, tá?
[11:34 - 11:46] Vocês primeiro vão lançar no seu DNS, aguardar a propagação e depois vocês vão fazer o acesso aí do Portainer para realmente instalar a aplicação, tá?
[11:46 - 11:49] Então, aqui, pessoal, continuando então com o nosso stack.
[11:50 - 11:53] Configurei aqui o usuário e senha e os dois endereços, beleza?
[11:53 - 11:59] O Minio, pessoal, ele vai rodar replicado com uma única regra, uma única réplica, tá?
[12:00 - 12:01] E eu vou rodar ele, pessoal, na onde?
[12:02 - 12:03] Eu vou rodar ele no meu manager.
[12:03 - 12:04] Eu vou deixar ele no meu manager.
[12:05 - 12:08] Luiz, a minha pretensão é ter um Minio grande.
[12:09 - 12:14] Pessoal, caso você tenha a pretensão de ter um Minio muito grande, que vai ter muito arquivo,
[12:14 - 12:16] eu recomendo que você crie uma máquina só para ele.
[12:17 - 12:22] Ele não faz muito uso de CPU, ele não faz muito uso de memória.
[12:22 - 12:24] Mas ele faz um uso muito grande de disco.
[12:25 - 12:28] Então, talvez seja interessante você ter uma maquinazinha dedicada só para ele.
[12:28 - 12:32] Por isso que eu não vou colocar ele com os bancos de dados, porque lá eu já vou ter os bancos de dados.
[12:33 - 12:34] O meu manager aqui, ó, está vazio.
[12:35 - 12:37] Então, eu vou colocar ele aqui no manager, está tudo bem.
[12:37 - 12:40] Mas, na hora que você for projetar a sua infra, pensar nisso.
[12:40 - 12:42] Luiz, vai ser um Minio grande, cara.
[12:42 - 12:48] Então, monta uma máquina só para ele, para ter um disco só para ele, memória só para ele e CPU só para ele, tá?
[12:48 - 12:52] Então, nesse meu caso aqui, de exemplo, eu vou usar ele no meu manager mesmo, tá?
[12:53 - 12:54] Pessoal, ele é um sistema muito leve.
[12:55 - 12:57] Então, eu vou colocar aqui uma CPU e 1 GB para ele.
[12:58 - 12:59] Mas, você adequa.
[12:59 - 13:00] Caso você...
[13:00 - 13:03] Se você achar que vai se fazer um uso mais extensivo, mais pesado dele,
[13:04 - 13:07] vem aqui, dá a dual CPU, 2 GB, 4 GB de memória.
[13:07 - 13:09] Você vai aumentando conforme necessário.
[13:10 - 13:16] E aqui, pessoal, o Minio, por ele ser um sistema HTTP, ele vai ter esses labels aqui.
[13:17 - 13:23] Que é onde eu vou configurar toda a minha tabela do proxy reverso, para poder colocar esse sistema para rodar, tá?
[13:24 - 13:26] Então, aqui, pessoal, olha como é que é bem legal isso daqui, tá?
[13:27 - 13:28] Eu vou vir aqui em cima.
[13:29 - 13:31] Não tem esse endereço aqui, ó, Minio Console.
[13:31 - 13:33] Eu vou copiar esse endereço.
[13:33 - 13:36] Aqui embaixo, pessoal, eu já deixei prontinho para vocês.
[13:36 - 13:38] Aqui embaixo, ó, Minio Console.
[13:39 - 13:46] Então, vocês vão trocar esse Minio Console.luisoepto.dev pelo endereço Minio Console que eu deixei para vocês, tá?
[13:47 - 13:49] E também eu vou ter aqui, ó, o meu S3, né?
[13:49 - 13:52] O meu S3.agênciaSinca.
[13:52 - 13:56] Vocês vão encontrar aqui, ó, S3.luisoepto.dev.
[13:56 - 13:57] Vocês vão trocar aqui.
[13:58 - 14:02] Basicamente, pessoal, é isso que vocês vão fazer aqui nesse stack.
[14:02 - 14:07] Só deixa eu explicar para vocês um pouco mais aqui sobre a tabela de DNS aqui do nosso Minio,
[14:07 - 14:09] que é a primeira vez que vocês veem isso, tá?
[14:09 - 14:13] Pessoal, no nosso curso, eu vou explicar muito mais o Traffic lá no modo avançado,
[14:14 - 14:16] porque é muita coisa para aprender agora, tá, pessoal?
[14:16 - 14:17] É um negócio muito técnico.
[14:18 - 14:21] Tem como vocês utilizarem o Traffic sem aprender muito a fundo ele.
[14:22 - 14:25] E o meu objetivo no curso agora é fazer isso com vocês.
[14:25 - 14:28] Você aí que quer aprender mais, quer dominar mais o Traffic,
[14:28 - 14:31] lá no nosso módulo avançado, eu vou fazer algumas mentorias com vocês
[14:31 - 14:35] explicando mais a fundo a utilização do Traffic, tá?
[14:35 - 14:36] Então, aqui, pessoal, é o seguinte.
[14:37 - 14:38] Eu vou ter duas tabelas.
[14:38 - 14:38] Pode ver aqui, ó.
[14:38 - 14:40] Eu vou ter uma tabela de roteamento.
[14:40 - 14:42] Minio Public, que é o meu S3,
[14:42 - 14:45] aonde eu informo qual porta que o Minio roda
[14:45 - 14:49] e qual que é o serviço que vai responder por esse Minio,
[14:49 - 14:51] que no meu caso que é Minio Public, né?
[14:51 - 14:56] Eu estou informando que é para ele redirecionar o HTTP para a HTTPS
[14:56 - 15:00] e que é para utilizar o Let's Encrypt para poder gerar um SSL.
[15:00 - 15:02] E eu vou ter o Minio Console.
[15:02 - 15:05] Aqui eu informo qual que é o endereço do meu Minio Console.
[15:05 - 15:08] Então, o Traffic vai receber uma requisição nesse endereço aqui
[15:08 - 15:11] e vai encaminhar para esse serviço Minio Console.
[15:11 - 15:12] Essa tabelinha aqui, ó.
[15:12 - 15:13] Minio Console.
[15:14 - 15:18] Estou informando que é para redirecionar o HTTP para a HTTPS.
[15:19 - 15:21] Estou informando que eu vou usar o Let's Encrypt
[15:21 - 15:23] para gerenciar aqui o SSL.
[15:23 - 15:25] Ele roda na porta 9001, tá bom?
[15:26 - 15:27] Então, aqui, pessoal, pode ver, ó.
[15:27 - 15:29] O Minio Public, ele roda na porta 9000.
[15:30 - 15:31] O Console roda na 9001.
[15:32 - 15:33] Então, é assim que eu informo para o Traffic
[15:33 - 15:37] qual que vai ser o roteamento que ele faz das portas.
[15:37 - 15:39] Pessoal, eu defini um volume para o Minio.
[15:39 - 15:41] A gente já falou sobre o volume dele, né?
[15:41 - 15:44] E também a rede, nossa rede, Network Swarm Público.
[15:45 - 15:47] Fica atento aí na sua rede, tá?
[15:47 - 15:49] Luiz, como que eu sei o nome da minha rede?
[15:49 - 15:51] Vem aqui no seu Portainer.
[15:51 - 15:53] Vamos abrir aqui o nosso Portainer.
[15:54 - 15:55] Nosso painel aqui.
[15:56 - 15:57] Vocês vão clicar aqui no seu Manager.
[15:58 - 15:59] Vão vir aqui, ó.
[16:00 - 16:00] Networks.
[16:01 - 16:03] Vocês vão encontrar aqui uma rede do tipo Overlay.
[16:04 - 16:06] Então, você vai ter o Ingress, que é uma rede padrão do Docker.
[16:06 - 16:09] A outra rede Overlay é a sua rede do Swarm.
[16:09 - 16:11] No nosso caso aqui, chama Network Swarm Público, tá?
[16:11 - 16:14] Então, é assim que vocês vão ver qual que é o nome da rede de vocês.
[16:15 - 16:18] Se você não customizou o nome da rede, vai ser sempre Network Swarm Público,
[16:18 - 16:20] seguindo aqui o padrão do curso.
[16:20 - 16:21] Vai por mim, pessoal.
[16:21 - 16:22] É o padrão que eu uso em produção.
[16:23 - 16:26] Eu tenho certeza que é um bom padrão para você poder utilizar também.
[16:27 - 16:28] E aqui, pessoal, está pronto o meu Minio.
[16:28 - 16:29] Então, olha só.
[16:29 - 16:34] Configurei o meu stack e configurei o DNS para poder rodar a aplicação, tá?
[16:34 - 16:39] Então, o próximo passo é a gente poder efetivamente instalar o Minio no servidor.
[16:40 - 16:47] Pessoal, então agora que eu já configurei aqui o meu stack do Minio, eu vou fazer então o deploy dele no servidor.
[16:48 - 16:50] Pessoal, eu tenho que dar um alerta para vocês aqui que é o seguinte.
[16:50 - 16:58] Toda aplicação que vocês forem instalar no servidor, vocês primeiro têm que ter certeza que o DNS dela está propagado.
[16:58 - 17:02] É uma limitação do Let's Encrypt que vai gerar o SSL para vocês.
[17:02 - 17:08] Então, lá no Let's Encrypt, pessoal, se ele for tentar gerar o SSL e ele não encontrar o DNS propagado,
[17:08 - 17:11] ele dá uma punição de 15 minutos para você.
[17:11 - 17:17] Então, assim que você lançar o stack do Minio no servidor, ele já vai tentar gerar o SSL para você.
[17:17 - 17:18] Na hora, em tempo real.
[17:19 - 17:21] Não conseguiu, vai ter que esperar 15 minutos.
[17:22 - 17:25] Daqui a 15 minutos, o Traffic tenta de novo.
[17:26 - 17:30] Se de novo, pessoal, não tiver propagado, você recebe mais 15 minutos.
[17:31 - 17:35] É por isso que muita gente enrosca na hora de lançar os sistemas no ar.
[17:35 - 17:37] Então, pessoal, ter essa consciência.
[17:37 - 17:39] Tem que ser um padrão para vocês a partir de agora.
[17:39 - 17:41] Configurar a cabeça de vocês para pensar assim.
[17:42 - 17:43] Primeiro eu vou lançar o DNS.
[17:44 - 17:47] Eu vou verificar se o DNS já foi propagado.
[17:47 - 17:49] E aí sim, eu vou instalar o sistema no servidor.
[17:50 - 17:54] O Cloudflare, que é o nosso sistema que eu mostrei para vocês como é que configura,
[17:54 - 17:56] ele propaga em pouquíssimos segundos.
[17:57 - 17:59] Praticamente, você não precisa nem esperar ele propagar, tá bom?
[17:59 - 18:05] Mas qualquer outro DNS que vocês forem utilizar, pessoal, vocês vão ter que aguardar a propagação.
[18:05 - 18:11] Eu vou deixar para vocês aqui na aula um link de um sistema que é o MX Toolbox.
[18:11 - 18:17] Aqui no MX Toolbox, pessoal, vocês vão conseguir verificar se o DNS está propagado.
[18:18 - 18:20] Então, é só clicar nesse link aqui da aula.
[18:20 - 18:23] Vocês vão navegar aqui, ó, pelas ferramentas.
[18:23 - 18:26] Pode ver, pessoal, que ele faz vários tipos de verificações aqui, né?
[18:27 - 18:29] Aqui no cantinho, ó, eu vou ter o CNAME, ó.
[18:30 - 18:35] Você pode clicar aqui nesse CNAME Lockup, colocar aqui o DNS lá, o endereço do Minio.
[18:35 - 18:38] No meu caso aqui, pessoal, eu vou verificar o Minio Console aqui então, ó.
[18:38 - 18:39] Minio Console.
[18:40 - 18:43] Você copia o endereço e clica nesse CNAME Lockup.
[18:44 - 18:47] Olha lá, ó, ele já vai achar, pessoal, ele já vai achar para você.
[18:47 - 18:54] Se ele mostrar aqui, ó, fica verdinho, olha lá, DNS publicado, significa, pessoal, que está tudo ok.
[18:54 - 18:57] Inclusive, você pode vir aqui e verificar, ó.
[18:57 - 19:01] O meu Minio Console aponta para o meu Manager 1.
[19:01 - 19:02] Perfeito, tá?
[19:02 - 19:08] E vou fazer a mesma coisa com o meu S3, porque aqui no caso do Minio, pessoal, especificamente no Minio,
[19:08 - 19:10] eu vou gerar dois endereços para ele, né?
[19:10 - 19:11] O S3 e o Console.
[19:11 - 19:15] Eu vou colocar aqui o endereço do meu S3 e vou clicar no Lockup.
[19:15 - 19:25] Também achou, pessoal, lá o S3, está apontando para o Manager 1, DNS publicado, registro DNS encontrado.
[19:26 - 19:29] Então, pessoal, muito prático de utilizar a QMX2Box.
[19:29 - 19:32] Então, agora eu tenho certeza que está rodando.
[19:32 - 19:33] Está usando o Cloudflare, pessoal?
[19:33 - 19:34] É instantâneo.
[19:35 - 19:36] Não está usando o Cloudflare?
[19:36 - 19:38] Vem aqui e faz esse teste.
[19:38 - 19:42] Assim que você encontrar os dois registros como publicado aqui embaixo, ó.
[19:42 - 19:47] O Result, DNS Record Found e o teste DNS Record Published.
[19:48 - 19:55] Assim que você encontrou esses dois, aí sim você vai poder continuar aqui e efetivamente fazer a instalação do Minio.
[19:57 - 19:59] Pessoal, DNS lançado e verificado.
[20:00 - 20:06] Agora sim, efetivamente, eu posso lançar o meu stack do Minio no servidor que eu vou conseguir gerar o SSL dele.
[20:07 - 20:09] Ele vai ser instalado perfeitamente aqui no nosso sistema.
[20:09 - 20:12] Então, eu vou copiar aqui o stack do Minio inteiro, né?
[20:12 - 20:14] Lembrando que o Minio é um stack só.
[20:14 - 20:16] Eu vou acessar o meu Portainer.
[20:16 - 20:21] Eu vou vir aqui em Stacks, adicionar stack e eu vou colar aqui o stack do Minio.
[20:21 - 20:26] O nome do meu stack aqui em cima, pessoal, eu vou chamar de Minio também, tá?
[20:26 - 20:28] Então, eu vou instalar ele como Minio.
[20:28 - 20:29] E beleza.
[20:29 - 20:33] Feito isso, pessoal, aqui embaixo, ó, desabilitar aqui o Access Control, porque a gente não vai utilizar.
[20:34 - 20:37] E apertar o botãozinho Deploy the Stack.
[20:38 - 20:39] O que vai acontecer, pessoal?
[20:39 - 20:42] Stack é executado com sucesso.
[20:42 - 20:44] Eu vou vir aqui em Serviços, em Services.
[20:45 - 20:48] Eu vou clicar aqui nessa setinha para poder acompanhar aqui, ó.
[20:48 - 20:50] Pode ver, pessoal, que o Minio é super pequeno, né?
[20:50 - 20:52] É uma imagem bem pequena.
[20:52 - 20:54] Então, já está rodando o meu Minio no servidor.
[20:54 - 20:57] No meu caso, aqui, ó, o Minio está rodando no meu Manager 1, tá?
[20:57 - 21:01] Então, se eu vir agora aqui em Containers, eu vou olhar aqui, ó, eu vou ver.
[21:01 - 21:03] Está tudo rodando no meu Manager 1, né?
[21:03 - 21:05] Os bancos de dados todos rodando lá no meu banco de dados.
[21:05 - 21:09] Mas o Minio, a minha aplicação Minio, está rodando no meu Manager 1.
[21:09 - 21:11] Eu posso vir aqui e acessar logs dele.
[21:11 - 21:12] Então, olha só, pessoal.
[21:13 - 21:16] Aqui, ó, quando você ver, ele vai mostrar para você aqui, ó.
[21:16 - 21:20] Uma série de mensagens assim que você instalar o Minio, tá?
[21:20 - 21:22] O mais importante aqui, pessoal, ó.
[21:22 - 21:26] O Minio foi com status 1 online, 0 offline.
[21:27 - 21:29] Significa que o meu Minio está rodando.
[21:29 - 21:32] O meu Minio, ele está funcionando, tá, pessoal?
[21:32 - 21:34] Então, esse daqui é o primeiro processo.
[21:34 - 21:35] Próximo passo, pessoal.
[21:36 - 21:38] Verificar se gerou o SSL.
[21:38 - 21:41] Então, eu vou pegar esse endereço aqui do meu Minio Console.
[21:41 - 21:44] O Minio Console, pessoal, eu tenho um painel para acessar.
[21:44 - 21:45] Olha lá, eu vou clicar aqui nele.
[21:46 - 21:47] Ele vai carregar para mim, ó.
[21:47 - 21:49] Minio Console, agenciacinca.com.br.
[21:50 - 21:51] Caiu aqui nessa telinha, pessoal.
[21:52 - 21:55] Significa que o seu Minio está devidamente instalado.
[21:55 - 21:59] Eu vou copiar aqui o usuário e senha, porque eu não salvei o usuário e senha dele ainda.
[21:59 - 22:03] Então, eu vou copiar aqui o usuário e senha que eu defini no meu stack.
[22:04 - 22:05] Eu vou colar aqui.
[22:06 - 22:06] De novo, pessoal.
[22:06 - 22:09] Usa aí o One Password, algum sistema, para gerenciar a sua senha, tá?
[22:09 - 22:11] Para ficar mais fácil para vocês, tá?
[22:11 - 22:12] Fiz isso, pessoal, ó.
[22:12 - 22:13] Salvei aqui, ó.
[22:13 - 22:14] Prontinho.
[22:14 - 22:16] Salvei o meu Minio.
[22:16 - 22:17] Já estou dentro do Minio.
[22:17 - 22:19] O meu Minio está funcionando perfeitamente.
[22:20 - 22:23] Agora, eu vou verificar o outro endereço, que é esse daqui, ó.
[22:23 - 22:24] Que é o meu S3.
[22:25 - 22:27] Ele tem que carregar alguma coisa, pessoal.
[22:27 - 22:29] Porque eu preciso carregar um arquivo, né?
[22:29 - 22:29] Olha lá.
[22:30 - 22:31] Então, ele vai fazer um redirect.
[22:31 - 22:36] Se ele fizer o redirect, significa que está funcionando corretamente.
[22:36 - 22:39] Tanto o Minio Console, quanto o S3, tá bom, pessoal?
[22:39 - 22:40] Então, aqui, ó.
[22:40 - 22:46] Eu já posso dizer que o meu Minio está devidamente instalado e configurado e pronto para ser utilizado.
[22:48 - 22:52] Pessoal, em algum momento vocês vão poder atualizar o seu Minio, tá?
[22:52 - 22:56] Então, você atualiza o Minio modificando aqui a imagem dele.
[22:56 - 22:58] Então, eu vou deixar para vocês o link, tá?
[22:58 - 23:00] Do Docker Hub dele, onde tem as tags.
[23:01 - 23:08] Então, assim que sair uma nova tag, uma nova versão do Minio, é só você copiar aqui esse nome maluco que ele dá aqui para tag.
[23:08 - 23:10] E você vai colocar a tag aqui, né?
[23:10 - 23:13] Então, pode ver, pessoal, que se você clicar numa tag...
[23:13 - 23:15] Vamos clicar nessa tag aqui, ó.
[23:15 - 23:17] O Docker deixa você copiar aqui em cima.
[23:18 - 23:25] Esse daqui é o nome da imagem que você tem que vir aqui e substituir aqui no seu Minio, tá bom?
[23:25 - 23:28] Então, é assim que você vai fazer o update do Minio.
[23:29 - 23:32] Outro item importante que vocês podem colocar aqui, né?
[23:33 - 23:34] É liberar recurso para ele.
[23:34 - 23:38] Aqui no nosso caso, no deploy, aqui no resources, né?
[23:38 - 23:43] Ah, Luiz, meu Minio, cara, tá com CPU alta ou memória alta.
[23:43 - 23:47] Lembrando sempre, pessoal, sempre, toda aplicação que vocês instalarem,
[23:47 - 23:51] vem aqui no Portainer, Containers, clica no Minio.
[23:51 - 23:56] Vocês vão vir aqui em Stats e vão poder acompanhar o consumo da aplicação.
[23:56 - 24:00] Então, aqui vocês vão ver quanto de memória ela tá usando e quanto de CPU ela tá utilizando.
[24:01 - 24:05] O meu Minio, pessoal, aqui, ó, tá com uma CPU e um giga de memória.
[24:05 - 24:07] Então, 1024 MB.
[24:07 - 24:09] Agora, tá usando 120 só.
[24:09 - 24:10] 100% CPU.
[24:11 - 24:15] Pode ver que, às vezes, dá algum pico aqui de CPU.
[24:15 - 24:16] Pessoal, mas muito pouco ainda.
[24:16 - 24:19] Então, uma CPU, pessoal, é 100%.
[24:19 - 24:21] Duas CPUs, 200%.
[24:21 - 24:22] Então, é só você acompanhar aqui.
[24:22 - 24:23] Luiz, minha CPU chegou...
[24:23 - 24:26] Chegou, tá em média, tá em média, que é 80%.
[24:26 - 24:30] A minha memória tá em média aqui, ó, 900 MB.
[24:30 - 24:35] É hora de vir aqui e dar um pouco mais de recurso pro sistema, tá, pessoal?
[24:35 - 24:36] Então, sempre assim, tá?
[24:36 - 24:38] Aumenta a CPU, aumenta a memória.
[24:39 - 24:42] Copiei aqui o stack com as atualizações que eu fiz.
[24:42 - 24:46] Eu vou vir aqui no meu Portainer, stacks, menu, editor.
[24:46 - 24:53] Eu vou apagar o stack que tá lá e eu vou colar no lugar dele o stack novo com as minhas modificações, tá, pessoal?
[24:53 - 24:59] Eu vou vir aqui, vou apertar o botão Prune Services pra ele limpar com qualquer lixinho que tiver ali.
[24:59 - 25:02] Update stack e eu vou apertar o botão Update, tá?
[25:03 - 25:07] Ele vai fazer o download da imagem pra mim, ele vai rodar o stack pra mim lá no servidor de novo.
[25:08 - 25:09] Ele vai matar...
[25:09 - 25:11] No meu caso, porque eu não mudei nada, né, então não chegou a atualizar nada.
[25:12 - 25:17] Mas ele vai matar o mini que tá rodando e vai atualizar pra você e vai rodar a versão nova no lugar, tá?
[25:18 - 25:23] Bem simples, bem fácil de fazer o update do mini no seu servidor.

---

## 📄 Transcrição Integral Contínua

Pessoal, nesse curso eu vou mostrar pra vocês como configurar um sistema chamado Minio.
Vocês vão poder utilizar o Minio em diversas aplicações, por exemplo, o Chatwoot, o Typebot e o NHN.
O Minio é um Object Storage, ele é um servidor, ele é um sistema onde você vai poder armazenar arquivos nesse servidor.
Ele é muito diferente de um FTP ou de qualquer outro sistema que vocês conheçam.
E ele é compatível com o Amazon S3, o AWS S3, que é um sistema de armazenamento de objetos, de arquivos.
Então pessoal, desse universo Open Source, o Minio é um dos mais populares.
Por essa questão dele ser um dos primeiros a implementar quase que 100% ali do que o Amazon S3 oferece.
E você poder ter toda essa infra aqui na sua VPS rodando aqui dentro do seu Swarm.
Então é um sistema muito legal, pessoal, mas eu tenho que falar pra vocês que ele é bem opcional.
Você pode rodar o seu Chatwoot sem o Minio, pode rodar o Typebot sem o Minio, sem problema nenhum.
Mas, de novo, é um sistema interessante.
Eu recomendo que vocês façam, instalem ele no servidor e explorem os benefícios que o Minio pode trazer pra você, tá?
E aqui, pessoal, o Minio, ele não é uma imagem oficial do Docker ainda, tá?
É uma empresa chamada Minio que oferece essa imagem aqui, tá?
E no caso aqui, pessoal, o Minio, a gente também não vai utilizar ali o Latest.
Luiz, posso usar o Latest no caso do Minio?
Até poderia, pessoal.
É que eu vou seguir a regra do curso de fazer vocês usarem uma versão específica, tá bom?
Mas, no caso do Minio, o Latest não seria tanto um crime assim como é usar o banco de dados no Latest.
Pessoal, de novo, né?
O problema de usar o Latest é que ele vai ser sempre atualizado.
Então, não tem como você fixar a versão utilizando o Latest.
E pode ser que você não queira fazer um upgrade, ou pode ser que o upgrade seja um upgrade major, de mudar uma versão.
Nesse caso, pessoal, é perigoso, porque essa versão nova, ela pode ser incompatível de diversas maneiras com a versão anterior.
Então, às vezes, não tem como você fazer um downgrade.
Então, no geral, pessoal, no âmbito geral, é um pouco complicado utilizar a versão Latest, tá?
Então, eu vou seguir essa regra, por mais que o Minio, talvez, não tenha problema nenhum em utilizar o Latest.
Eu acho que é uma boa prática vocês evitarem ao máximo possível de utilizar o Latest, tá?
Então, aqui no nosso caso, pessoal, pode ver que na gravação desse vídeo, acabou de ter aqui um release, né?
Esse release aqui.
Então, a gente vai usar essa versão aqui, ó, do Minio, para poder utilizar aqui no curso.
Então, eu vou fixar nessa versão aqui, 2024-05-27, tá?
Essa vai ser a versão que eu vou utilizar.
Quando você, no futuro, estiver assistindo aqui esse curso, é só vocês acessarem, eu vou deixar o link para vocês que querem na aula,
acessarem aqui essa página para ver qual que é a versão mais recente que vocês querem, tá?
Mas, de novo, pessoal, vamos evitar de utilizar o Latest aqui, tá?
Para você ter mais segurança nas suas aplicações.
Pessoal, para facilitar aí a vida de vocês, eu já deixei aqui mastigadinho para vocês o stack do Minio, tá?
Tudo pronto, tudo documentado aqui, tá bom?
Então, vocês vão abrir aqui o stack, eu vou fazer uma visão geral com vocês aqui.
Pessoal, o Minio, ele vai rodar...
Ele tem dois endereços, né?
Daqui a pouco eu vou explicar para vocês um pouco mais sobre isso.
Mas ele roda em cima de uma mesma aplicação.
Então, você não tem dois serviços do Minio rodando.
Luiz, eu poderia fazer?
Poderia, pessoal, mas dá mais trabalho.
Eu vou recomendar que vocês escalem o Minio lá na frente no nosso curso avançado.
Por enquanto, pessoal, eu acho que a gente vai rodar o Minio dessa maneira.
Ele vai ser mais que o suficiente para a grande maioria das aplicações que vocês vão conectar nele aqui, tá?
Mas entenda, pessoal, que esse sistema Minio aqui, ele é muito poderoso.
Então, você conseguiria, nossa, montar um cluster inteiro com ele, tá?
Mas aqui no nosso curso, como é um curso básico, nesse momento aqui de nível 1,
eu vou fazer com vocês o feijão com arroz para que vocês possam ter o seu Minio rodando.
Então, o nosso serviço vai chamar Minio.
Sempre que você for configurar o Minio internamente,
ou você vai utilizar a URL dele ou até mesmo o nome do serviço.
Mas na grande maioria dos casos, pessoal, a gente vai usar uma URL para se referenciar ao Minio.
Não vai ser o nome do serviço.
Assim como acontece com os bancos de dados, por exemplo, tá?
Pessoal, a imagem do Minio vai ser essa daqui, ó.
Minio barra Minio, dois pontos.
Esse nome estranho que ele faz aqui.
Eu nunca entendi o versionamento dele, né?
Por que eles não usam o sem ver?
Todos os outros usam o sem ver.
Mas o release do Minio é feito dessa maneira.
Então, eu vou deixar para vocês aqui o link do Docker Hub deles,
para que vocês possam acompanhar aqui os releases do Minio.
Também não é um sistema que vocês vão ficar sempre atualizando.
Vai ser até um pouco difícil acontecer isso daí.
Mas, para quem gosta de manter aí, estar sempre na crise da ontem, viver fortes emoções.
Então, vocês vão poder acompanhar aqui e acompanhar esses releases, tá?
Você pode ver, pessoal, que eles têm uma frequência de releases até que boa.
Assim, praticamente aí, mensalmente, vocês vão ter algum pequeno update aqui no Minio, tá?
Então, bem simples aqui essa questão da imagem dele.
Só é um pouco diferente, só o nome, né?
A tag aqui da imagem, né?
Pessoal, o Minio, ele vai rodar através desse comando aqui, server,
onde eu vou especificar para ele aonde estão os dados do Minio,
então, é nesse barra data, né?
E eu vou informar para ele o endereço do console, que é na porta 9001.
Só que, pessoal, vocês não vão modificar.
Nem aqui, nem aqui.
Vamos deixar o jeitinho que está aqui, tá?
Eu vou colocar ele no meu Docker Swarm público,
para que o Traffic possa encontrar ele
e outras aplicações também possa encontrar ele.
E o Minio, pessoal, a gente vai salvar, né?
Você vai ter aqui no Minio, esse volume, que é o Minio Data,
que vai apontar dentro do container para a barra data.
Pode ver, só que esse barra data aqui, ó,
eu passei ele também aqui na hora que eu iniciei o servidor.
Então, é ali que ele vai armazenar todos os arquivos que eu encaminhar para ele.
Lembrando, pessoal, se você renomear o volume aqui em cima,
tem que vir aqui embaixo, ó, e renomear também, tá?
Então, o volume que está aí em cima também tem que estar definido aqui embaixo.
Então, ele tem o mesmo nome e o external como true, tá bom?
O Minio, pessoal, tem só quatro variáveis de ambiente,
e acho que vai ser interessante conversar sobre essas variáveis de ambiente aqui.
Então, eu vou ter aqui, ó, Minio Root User, que vai ser o usuário padrão principal da aplicação.
Eu vou ter o Minio Root Password.
Então, pessoal, esse usuário root aqui, ele é o dono da aplicação.
Ele tem acesso a tudo.
Com ele, você vai poder criar outros usuários dentro do Minio
para compartilhar com o cliente, para configurar numa aplicação.
Mas entenda que você vai colocar aqui no stack qual vai ser o usuário de senha principal.
Uma vez que lançou isso aqui, pessoal, não tem como mudar.
É assim com os bancos de dados, também é assim com o Minio, tá?
Então, Luiz, estanciei o Minio, criei o Minio, rodei o Minio com esse usuário de senha.
Mesmo que você venha aqui no stack e mude o usuário de senha, não vai valer.
Pessoal, vai ser o usuário de senha que vocês definiram.
Esse usuário já vai estar criado no banco de dados do Minio, tá?
Aqui, pessoal, eu vou ter dois endereços.
Eu vou ter o endereço do servidor e eu vou ter o endereço do console.
O console, pessoal, é o painel que vocês vão utilizar para acessar o seu Minio.
Então, eu achei legal ele fazer isso aí, porque ele tira tudo de um painel só.
Então, um endereço vai ser para eu acessar o Minio e gerenciar ele.
E o outro endereço, que é o server URL, é o endereço, pessoal, que eu vou utilizar
para poder acessar publicamente o meu Minio.
Então, quando eu for configurar, por exemplo, o ChatWoot, o TypeBot, o NHN,
eu vou colocar esse endereço aqui, que vai ser o endereço público da aplicação.
Esse daqui, pessoal, é um endereço secretinho meu para eu poder acessar aqui o meu Miniconsole.
Então, eu já recomendo que vocês acessem aí o Cloudflare de vocês
ou o provedor de DNS que vocês usam, não sei qual que vocês estão usando aí.
E eu recomendo muito usar o Cloudflare e já lancem esses endereços apontando ele para o seu manager.
Por quê, pessoal?
Porque lembra da propagação?
Aqui no Cloudflare, propaga em segundos.
Mas, dependendo do que você, qual servidor que vocês usem aí de DNS, pode demorar de uma hora até um dia.
Então, vai ser assim, pessoal.
Eu vou colocar aqui no meu Minio Browser, ou seja, o meu console.
Eu vou chamar ele de miniconsole.agenciacinca.com.br
Esse daqui é o meu endereço de console, tá?
Esse endereço aqui, pessoal, eu vou vir aqui no meu Cloudflare e eu vou lançar esse endereço aqui.
Eu vou lançar um cname, miniconsole.agenciacinca, apontando para onde, pessoal?
Para o meu manager1.manager01.agenciacinca.com.br
Lembra da regrinha de colocar o cname?
E no comentário que eu vou colocar, né?
Administrativo do Minio Server.
Tirar o proxy, sempre tirar o proxy.
Então, ó, um cname, miniconsole.agenciacinca.
Poderia até não precisar, tá, pessoal?
Esse final, agência 5 aqui.
Se você colocar o Cloudflare vai ignorar, mas se você deixar ele, ele deixa também, ó.
Apontando para manager01.agenciacinca.com.br
Salvei aqui.
Agora eu vou fazer o seguinte, eu vou lançar o próximo aqui, ó.
Que é o meu S3.
Então, vai ser o meu S3.agenciacinca.com.br
Então, todos os sistemas que eu for configurar, que vão utilizar o Minio, vão utilizar esse endereço.
Então, ele é um cname.
Eu vou colar aqui.
Pode ver, ó, que o Cloudflare entendeu.
Se eu venho aqui, pessoal, e removo isso daqui, ó.
Repara aqui em cima.
Mesmo apagando aqui, ó.
Ele ainda entende, ó.
Que é o meu S3.
Então, tanto faz.
Você pôs só o seu domínio, ou você pôs o endereço inteiro ali, tá?
O destino, manager01.agenciacinca.com.br
O Minio, pessoal, é um sistema acessado somente por HTTP, tá?
Então, ó, manager01.agenciacinca.com.br
Endereço público do Minio Server.
Tiro o proxy.
Não vou colocar proxy aqui.
E vou clicar em salvar.
Então, agora eu tenho os meus dois endereços já publicados aqui no meu DNS.
Então, eles já estão em processo de propagação.
Antes de eu lançar o stack no servidor, eu tenho que fazer isso daqui.
E, pessoal, a regra aqui é clara, tá?
Antes de lançar o stack, eu já tenho que estar com o meu endereço propagado.
Porque o Minio, ele é um serviço HTTP.
Ele precisa disso.
A gente não precisa disso para lançar os bancos de dados.
Vocês viram aqui, né?
O Mongo, o Postgre, o Reds, o MySQL.
Mas, para lançar os sistemas que fazem uso de HTTP, a gente tem que fazer isso, tá?
Vocês primeiro vão lançar no seu DNS, aguardar a propagação e depois vocês vão fazer o acesso aí do Portainer para realmente instalar a aplicação, tá?
Então, aqui, pessoal, continuando então com o nosso stack.
Configurei aqui o usuário e senha e os dois endereços, beleza?
O Minio, pessoal, ele vai rodar replicado com uma única regra, uma única réplica, tá?
E eu vou rodar ele, pessoal, na onde?
Eu vou rodar ele no meu manager.
Eu vou deixar ele no meu manager.
Luiz, a minha pretensão é ter um Minio grande.
Pessoal, caso você tenha a pretensão de ter um Minio muito grande, que vai ter muito arquivo,
eu recomendo que você crie uma máquina só para ele.
Ele não faz muito uso de CPU, ele não faz muito uso de memória.
Mas ele faz um uso muito grande de disco.
Então, talvez seja interessante você ter uma maquinazinha dedicada só para ele.
Por isso que eu não vou colocar ele com os bancos de dados, porque lá eu já vou ter os bancos de dados.
O meu manager aqui, ó, está vazio.
Então, eu vou colocar ele aqui no manager, está tudo bem.
Mas, na hora que você for projetar a sua infra, pensar nisso.
Luiz, vai ser um Minio grande, cara.
Então, monta uma máquina só para ele, para ter um disco só para ele, memória só para ele e CPU só para ele, tá?
Então, nesse meu caso aqui, de exemplo, eu vou usar ele no meu manager mesmo, tá?
Pessoal, ele é um sistema muito leve.
Então, eu vou colocar aqui uma CPU e 1 GB para ele.
Mas, você adequa.
Caso você...
Se você achar que vai se fazer um uso mais extensivo, mais pesado dele,
vem aqui, dá a dual CPU, 2 GB, 4 GB de memória.
Você vai aumentando conforme necessário.
E aqui, pessoal, o Minio, por ele ser um sistema HTTP, ele vai ter esses labels aqui.
Que é onde eu vou configurar toda a minha tabela do proxy reverso, para poder colocar esse sistema para rodar, tá?
Então, aqui, pessoal, olha como é que é bem legal isso daqui, tá?
Eu vou vir aqui em cima.
Não tem esse endereço aqui, ó, Minio Console.
Eu vou copiar esse endereço.
Aqui embaixo, pessoal, eu já deixei prontinho para vocês.
Aqui embaixo, ó, Minio Console.
Então, vocês vão trocar esse Minio Console.luisoepto.dev pelo endereço Minio Console que eu deixei para vocês, tá?
E também eu vou ter aqui, ó, o meu S3, né?
O meu S3.agênciaSinca.
Vocês vão encontrar aqui, ó, S3.luisoepto.dev.
Vocês vão trocar aqui.
Basicamente, pessoal, é isso que vocês vão fazer aqui nesse stack.
Só deixa eu explicar para vocês um pouco mais aqui sobre a tabela de DNS aqui do nosso Minio,
que é a primeira vez que vocês veem isso, tá?
Pessoal, no nosso curso, eu vou explicar muito mais o Traffic lá no modo avançado,
porque é muita coisa para aprender agora, tá, pessoal?
É um negócio muito técnico.
Tem como vocês utilizarem o Traffic sem aprender muito a fundo ele.
E o meu objetivo no curso agora é fazer isso com vocês.
Você aí que quer aprender mais, quer dominar mais o Traffic,
lá no nosso módulo avançado, eu vou fazer algumas mentorias com vocês
explicando mais a fundo a utilização do Traffic, tá?
Então, aqui, pessoal, é o seguinte.
Eu vou ter duas tabelas.
Pode ver aqui, ó.
Eu vou ter uma tabela de roteamento.
Minio Public, que é o meu S3,
aonde eu informo qual porta que o Minio roda
e qual que é o serviço que vai responder por esse Minio,
que no meu caso que é Minio Public, né?
Eu estou informando que é para ele redirecionar o HTTP para a HTTPS
e que é para utilizar o Let's Encrypt para poder gerar um SSL.
E eu vou ter o Minio Console.
Aqui eu informo qual que é o endereço do meu Minio Console.
Então, o Traffic vai receber uma requisição nesse endereço aqui
e vai encaminhar para esse serviço Minio Console.
Essa tabelinha aqui, ó.
Minio Console.
Estou informando que é para redirecionar o HTTP para a HTTPS.
Estou informando que eu vou usar o Let's Encrypt
para gerenciar aqui o SSL.
Ele roda na porta 9001, tá bom?
Então, aqui, pessoal, pode ver, ó.
O Minio Public, ele roda na porta 9000.
O Console roda na 9001.
Então, é assim que eu informo para o Traffic
qual que vai ser o roteamento que ele faz das portas.
Pessoal, eu defini um volume para o Minio.
A gente já falou sobre o volume dele, né?
E também a rede, nossa rede, Network Swarm Público.
Fica atento aí na sua rede, tá?
Luiz, como que eu sei o nome da minha rede?
Vem aqui no seu Portainer.
Vamos abrir aqui o nosso Portainer.
Nosso painel aqui.
Vocês vão clicar aqui no seu Manager.
Vão vir aqui, ó.
Networks.
Vocês vão encontrar aqui uma rede do tipo Overlay.
Então, você vai ter o Ingress, que é uma rede padrão do Docker.
A outra rede Overlay é a sua rede do Swarm.
No nosso caso aqui, chama Network Swarm Público, tá?
Então, é assim que vocês vão ver qual que é o nome da rede de vocês.
Se você não customizou o nome da rede, vai ser sempre Network Swarm Público,
seguindo aqui o padrão do curso.
Vai por mim, pessoal.
É o padrão que eu uso em produção.
Eu tenho certeza que é um bom padrão para você poder utilizar também.
E aqui, pessoal, está pronto o meu Minio.
Então, olha só.
Configurei o meu stack e configurei o DNS para poder rodar a aplicação, tá?
Então, o próximo passo é a gente poder efetivamente instalar o Minio no servidor.
Pessoal, então agora que eu já configurei aqui o meu stack do Minio, eu vou fazer então o deploy dele no servidor.
Pessoal, eu tenho que dar um alerta para vocês aqui que é o seguinte.
Toda aplicação que vocês forem instalar no servidor, vocês primeiro têm que ter certeza que o DNS dela está propagado.
É uma limitação do Let's Encrypt que vai gerar o SSL para vocês.
Então, lá no Let's Encrypt, pessoal, se ele for tentar gerar o SSL e ele não encontrar o DNS propagado,
ele dá uma punição de 15 minutos para você.
Então, assim que você lançar o stack do Minio no servidor, ele já vai tentar gerar o SSL para você.
Na hora, em tempo real.
Não conseguiu, vai ter que esperar 15 minutos.
Daqui a 15 minutos, o Traffic tenta de novo.
Se de novo, pessoal, não tiver propagado, você recebe mais 15 minutos.
É por isso que muita gente enrosca na hora de lançar os sistemas no ar.
Então, pessoal, ter essa consciência.
Tem que ser um padrão para vocês a partir de agora.
Configurar a cabeça de vocês para pensar assim.
Primeiro eu vou lançar o DNS.
Eu vou verificar se o DNS já foi propagado.
E aí sim, eu vou instalar o sistema no servidor.
O Cloudflare, que é o nosso sistema que eu mostrei para vocês como é que configura,
ele propaga em pouquíssimos segundos.
Praticamente, você não precisa nem esperar ele propagar, tá bom?
Mas qualquer outro DNS que vocês forem utilizar, pessoal, vocês vão ter que aguardar a propagação.
Eu vou deixar para vocês aqui na aula um link de um sistema que é o MX Toolbox.
Aqui no MX Toolbox, pessoal, vocês vão conseguir verificar se o DNS está propagado.
Então, é só clicar nesse link aqui da aula.
Vocês vão navegar aqui, ó, pelas ferramentas.
Pode ver, pessoal, que ele faz vários tipos de verificações aqui, né?
Aqui no cantinho, ó, eu vou ter o CNAME, ó.
Você pode clicar aqui nesse CNAME Lockup, colocar aqui o DNS lá, o endereço do Minio.
No meu caso aqui, pessoal, eu vou verificar o Minio Console aqui então, ó.
Minio Console.
Você copia o endereço e clica nesse CNAME Lockup.
Olha lá, ó, ele já vai achar, pessoal, ele já vai achar para você.
Se ele mostrar aqui, ó, fica verdinho, olha lá, DNS publicado, significa, pessoal, que está tudo ok.
Inclusive, você pode vir aqui e verificar, ó.
O meu Minio Console aponta para o meu Manager 1.
Perfeito, tá?
E vou fazer a mesma coisa com o meu S3, porque aqui no caso do Minio, pessoal, especificamente no Minio,
eu vou gerar dois endereços para ele, né?
O S3 e o Console.
Eu vou colocar aqui o endereço do meu S3 e vou clicar no Lockup.
Também achou, pessoal, lá o S3, está apontando para o Manager 1, DNS publicado, registro DNS encontrado.
Então, pessoal, muito prático de utilizar a QMX2Box.
Então, agora eu tenho certeza que está rodando.
Está usando o Cloudflare, pessoal?
É instantâneo.
Não está usando o Cloudflare?
Vem aqui e faz esse teste.
Assim que você encontrar os dois registros como publicado aqui embaixo, ó.
O Result, DNS Record Found e o teste DNS Record Published.
Assim que você encontrou esses dois, aí sim você vai poder continuar aqui e efetivamente fazer a instalação do Minio.
Pessoal, DNS lançado e verificado.
Agora sim, efetivamente, eu posso lançar o meu stack do Minio no servidor que eu vou conseguir gerar o SSL dele.
Ele vai ser instalado perfeitamente aqui no nosso sistema.
Então, eu vou copiar aqui o stack do Minio inteiro, né?
Lembrando que o Minio é um stack só.
Eu vou acessar o meu Portainer.
Eu vou vir aqui em Stacks, adicionar stack e eu vou colar aqui o stack do Minio.
O nome do meu stack aqui em cima, pessoal, eu vou chamar de Minio também, tá?
Então, eu vou instalar ele como Minio.
E beleza.
Feito isso, pessoal, aqui embaixo, ó, desabilitar aqui o Access Control, porque a gente não vai utilizar.
E apertar o botãozinho Deploy the Stack.
O que vai acontecer, pessoal?
Stack é executado com sucesso.
Eu vou vir aqui em Serviços, em Services.
Eu vou clicar aqui nessa setinha para poder acompanhar aqui, ó.
Pode ver, pessoal, que o Minio é super pequeno, né?
É uma imagem bem pequena.
Então, já está rodando o meu Minio no servidor.
No meu caso, aqui, ó, o Minio está rodando no meu Manager 1, tá?
Então, se eu vir agora aqui em Containers, eu vou olhar aqui, ó, eu vou ver.
Está tudo rodando no meu Manager 1, né?
Os bancos de dados todos rodando lá no meu banco de dados.
Mas o Minio, a minha aplicação Minio, está rodando no meu Manager 1.
Eu posso vir aqui e acessar logs dele.
Então, olha só, pessoal.
Aqui, ó, quando você ver, ele vai mostrar para você aqui, ó.
Uma série de mensagens assim que você instalar o Minio, tá?
O mais importante aqui, pessoal, ó.
O Minio foi com status 1 online, 0 offline.
Significa que o meu Minio está rodando.
O meu Minio, ele está funcionando, tá, pessoal?
Então, esse daqui é o primeiro processo.
Próximo passo, pessoal.
Verificar se gerou o SSL.
Então, eu vou pegar esse endereço aqui do meu Minio Console.
O Minio Console, pessoal, eu tenho um painel para acessar.
Olha lá, eu vou clicar aqui nele.
Ele vai carregar para mim, ó.
Minio Console, agenciacinca.com.br.
Caiu aqui nessa telinha, pessoal.
Significa que o seu Minio está devidamente instalado.
Eu vou copiar aqui o usuário e senha, porque eu não salvei o usuário e senha dele ainda.
Então, eu vou copiar aqui o usuário e senha que eu defini no meu stack.
Eu vou colar aqui.
De novo, pessoal.
Usa aí o One Password, algum sistema, para gerenciar a sua senha, tá?
Para ficar mais fácil para vocês, tá?
Fiz isso, pessoal, ó.
Salvei aqui, ó.
Prontinho.
Salvei o meu Minio.
Já estou dentro do Minio.
O meu Minio está funcionando perfeitamente.
Agora, eu vou verificar o outro endereço, que é esse daqui, ó.
Que é o meu S3.
Ele tem que carregar alguma coisa, pessoal.
Porque eu preciso carregar um arquivo, né?
Olha lá.
Então, ele vai fazer um redirect.
Se ele fizer o redirect, significa que está funcionando corretamente.
Tanto o Minio Console, quanto o S3, tá bom, pessoal?
Então, aqui, ó.
Eu já posso dizer que o meu Minio está devidamente instalado e configurado e pronto para ser utilizado.
Pessoal, em algum momento vocês vão poder atualizar o seu Minio, tá?
Então, você atualiza o Minio modificando aqui a imagem dele.
Então, eu vou deixar para vocês o link, tá?
Do Docker Hub dele, onde tem as tags.
Então, assim que sair uma nova tag, uma nova versão do Minio, é só você copiar aqui esse nome maluco que ele dá aqui para tag.
E você vai colocar a tag aqui, né?
Então, pode ver, pessoal, que se você clicar numa tag...
Vamos clicar nessa tag aqui, ó.
O Docker deixa você copiar aqui em cima.
Esse daqui é o nome da imagem que você tem que vir aqui e substituir aqui no seu Minio, tá bom?
Então, é assim que você vai fazer o update do Minio.
Outro item importante que vocês podem colocar aqui, né?
É liberar recurso para ele.
Aqui no nosso caso, no deploy, aqui no resources, né?
Ah, Luiz, meu Minio, cara, tá com CPU alta ou memória alta.
Lembrando sempre, pessoal, sempre, toda aplicação que vocês instalarem,
vem aqui no Portainer, Containers, clica no Minio.
Vocês vão vir aqui em Stats e vão poder acompanhar o consumo da aplicação.
Então, aqui vocês vão ver quanto de memória ela tá usando e quanto de CPU ela tá utilizando.
O meu Minio, pessoal, aqui, ó, tá com uma CPU e um giga de memória.
Então, 1024 MB.
Agora, tá usando 120 só.
100% CPU.
Pode ver que, às vezes, dá algum pico aqui de CPU.
Pessoal, mas muito pouco ainda.
Então, uma CPU, pessoal, é 100%.
Duas CPUs, 200%.
Então, é só você acompanhar aqui.
Luiz, minha CPU chegou...
Chegou, tá em média, tá em média, que é 80%.
A minha memória tá em média aqui, ó, 900 MB.
É hora de vir aqui e dar um pouco mais de recurso pro sistema, tá, pessoal?
Então, sempre assim, tá?
Aumenta a CPU, aumenta a memória.
Copiei aqui o stack com as atualizações que eu fiz.
Eu vou vir aqui no meu Portainer, stacks, menu, editor.
Eu vou apagar o stack que tá lá e eu vou colar no lugar dele o stack novo com as minhas modificações, tá, pessoal?
Eu vou vir aqui, vou apertar o botão Prune Services pra ele limpar com qualquer lixinho que tiver ali.
Update stack e eu vou apertar o botão Update, tá?
Ele vai fazer o download da imagem pra mim, ele vai rodar o stack pra mim lá no servidor de novo.
Ele vai matar...
No meu caso, porque eu não mudei nada, né, então não chegou a atualizar nada.
Mas ele vai matar o mini que tá rodando e vai atualizar pra você e vai rodar a versão nova no lugar, tá?
Bem simples, bem fácil de fazer o update do mini no seu servidor.
