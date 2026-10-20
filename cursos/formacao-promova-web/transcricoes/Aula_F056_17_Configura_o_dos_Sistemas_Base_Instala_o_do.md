---
tipo: transcricao-aula
curso: Formação - Promova Web
especialista: Luiz Eduardo Oliveira Fonseca (Promovaweb)
modulo: "02. Setup das Aplicações"
submodulo: "2 Configuração dos Sistemas Base"
tag: "#F056"
message_id: 58
tamanho_mb: 225.26
atualizado: 2026-10-19
---

# #F056 17. Configuração dos Sistemas Base - Instalação do Postgres

- **Curso:** [[cursos/formacao-promova-web/CURSO|Formação - Promova Web (Luiz Eduardo Fonseca)]]
- **Módulo:** `02. Setup das Aplicações` | **Submódulo:** `2 Configuração dos Sistemas Base`
- **Tamanho do Arquivo Original:** `225.26 MB`
- **Cérebro de Referência:** [[cerebros_referencias/Luiz_Eduardo_Promovaweb/PERFIL_E_FRAMEWORKS|Dossiê Promovaweb]]
- **Voltar ao Índice:** [[cursos/formacao-promova-web/00_INDICE_FORMACAO_PROMOVA_WEB|Índice de Aulas]]

---

## ⏱️ Transcrição Detalhada com Carimbos de Tempo

[00:00 - 00:29] Pessoal, nesse módulo, eu vou mostrar pra vocês como instalar e configurar o PostGree. O PostGree, pessoal, é o banco de dados mais popular hoje. Por muitos anos, esse cargo foi do MySQL. De, vamos pegar aí, 10 anos pra cá, teve todo esse movimento, principalmente do universo Node, né, que abocanhou praticamente todo o mercado aí, e junto disso veio essa mudança também daquele kit, né, MySQL PHP, agora virou Node e PostGree.
[00:30 - 00:54] Então, hoje, pessoal, praticamente todas as aplicações, fora o WordPress e o Maltic, que a gente vai usar aqui na Promoveb, todas elas usam o PostGree. Então, é importante saber gerenciar esse banco de dados aqui, entender as configurações dele, tá, pessoal, vocês entenderem como que vocês vão utilizar o PostGree daqui pra frente, pra que vocês não entrem em enrascada, tá bom, pessoal?
[00:54 - 01:09] Então, é um banco de dados muito poderoso, ao mesmo tempo, ele é um banco de dados muito sensível, e eu queria muito, pessoal, que vocês tivessem essa noção que esse servidor que vocês têm de banco de dados, pessoal, ele tem que ser cuidado com muita atenção, com muito carinho.
[01:09 - 01:20] Habilitar o backup dele, evitar de ficar reiniciando, pessoal, o banco de dados não se atualiza, banco de dados você não fica reiniciando, banco de dados você não fica mexendo.
[01:20 - 01:23] Ele é feito pra você instalar e deixar lá e esquecer dele.
[01:24 - 01:31] Finge que nem vê, que às vezes você olha e ele reinicia, então você finge que nem vê o banco de dados lá, pessoal, porque é um tipo de sistema que você tem que ficar
[01:31 - 01:33] muito atento.
[01:33 - 01:37] E aqui no curso, aqui olhando no Docker Hub
[01:37 - 01:38] do PostGree, pessoal, vocês podem ver
[01:38 - 01:41] que o PostGree, ele também é uma imagem
[01:41 - 01:43] oficial do Docker, então ele não vai
[01:43 - 01:45] ter lá na hora de você configurar a imagem
[01:45 - 01:47] aquela barrinha, né? Então vocês vão escrever
[01:47 - 01:49] diretamente PostGree lá
[01:49 - 01:51] e a versão atual dele, pessoal,
[01:52 - 01:53] que vocês vão ter que é a versão
[01:53 - 01:55] 16.3.
[01:56 - 01:57] Olhando aqui nas tags do
[01:57 - 01:59] PostGree, a gente já consegue entender
[01:59 - 02:01] que ele não tem aquela
[02:01 - 02:02] tagzinha lá que é só
[02:02 - 02:04] 16, né? O MySQL tem a tagzinha lá que é só
[02:04 - 02:06] 8. Aqui a gente vai ter essa
[02:06 - 02:08] 16 Alpine.
[02:09 - 02:11] Tá bom, pessoal? Então essa versão aqui, pessoal,
[02:11 - 02:13] essa versão 16 Alpine,
[02:13 - 02:14] ela engloba
[02:14 - 02:17] qualquer versão 16 do
[02:17 - 02:18] PostGree, mas não
[02:18 - 02:20] engloba nem a 15 nem a 17.
[02:21 - 02:23] Então, pessoal, eu colocando essa tag,
[02:23 - 02:24] assim como eu fiz no MySQL,
[02:25 - 02:26] eu vou garantir também
[02:26 - 02:28] pequenos upgrades no meu banco.
[02:29 - 02:31] Mas nada que vá atrapalhar,
[02:31 - 02:33] nada que vá ser incompatível.
[02:33 - 02:35] Então aqui, pessoal, se por um acaso
[02:35 - 02:36] reiniciar minha aplicação,
[02:37 - 02:38] tudo reiniciar meu servidor,
[02:38 - 02:39] ele vai fazer o upgrade, mas
[02:39 - 02:41] de uma versão minor.
[02:42 - 02:43] No universo de banco de dados,
[02:43 - 02:44] pessoal, você fazer um upgrade
[02:44 - 02:46] minor não tem problema.
[02:47 - 02:49] O que tem problema aí
[02:49 - 02:50] é você fazer o Major.
[02:50 - 02:52] É eu ir do 16 para o 17.
[02:53 - 02:54] Então, você vai poder
[02:54 - 02:56] utilizar esse 16 Alpine.
[02:57 - 02:59] Luiz, eu quero fixar a versão mesmo.
[02:59 - 03:03] você pode vir aqui, ó, e fixar a versão 16.3.
[03:04 - 03:07] Então, assim, qualquer subversão dentro da 16.3,
[03:08 - 03:11] você vai poder continuar recebendo update, né?
[03:11 - 03:13] Ou você pode vir direto aqui
[03:13 - 03:16] e pegar o Alpine 3.20, né?
[03:17 - 03:19] que aí é quando você já recebe direto aí
[03:19 - 03:21] essa versão 3.20
[03:21 - 03:24] da versão 16.3.20.
[03:24 - 03:26] Eu vou recomendar, pessoal,
[03:26 - 03:27] que vocês usem
[03:27 - 03:28] essa versão aqui, ó,
[03:28 - 03:30] a 16 Alpine, tá?
[03:30 - 03:30] Então, de novo, pessoal,
[03:30 - 03:31] para recapitular,
[03:32 - 03:33] é um banco muito poderoso,
[03:33 - 03:34] muito famoso,
[03:35 - 03:36] é um dos bancos mais antigos que tem,
[03:36 - 03:37] pessoal.
[03:37 - 03:39] Ele aguenta cargas gigantescas
[03:39 - 03:41] ali de trabalho, tá, pessoal?
[03:41 - 03:43] muito, muito bom mesmo, tá?
[03:43 - 03:44] Mas, de novo,
[03:44 - 03:45] é um pouco sensível
[03:45 - 03:46] como todo banco de dados.
[03:47 - 03:48] Então, é um sistema
[03:48 - 03:49] que vai exigir
[03:49 - 03:50] muito cuidado,
[03:50 - 03:51] muita atenção
[03:51 - 03:52] da sua parte.
[03:53 - 03:55] Pessoal, para deixar mastigadinho
[03:55 - 03:56] para vocês,
[03:56 - 03:57] aqui nessa aula tem o download
[03:57 - 04:00] do stack do Postgris, tá?
[04:00 - 04:02] Comentado, documentado,
[04:02 - 04:03] para que você possa entender
[04:03 - 04:05] aí todos os parâmetros
[04:05 - 04:06] de configuração dele.
[04:06 - 04:07] Então, aqui, ó,
[04:07 - 04:07] eu vou abrir meu stack,
[04:08 - 04:09] eu vou abrir aqui no meu VS Code.
[04:09 - 04:10] Então, está aqui, né?
[04:11 - 04:12] O nome do serviço, pessoal,
[04:12 - 04:13] eu vou colocar como Postgris.
[04:14 - 04:15] Então, lá no NHN,
[04:15 - 04:17] no Chatult, no TapBot,
[04:17 - 04:17] ele vai perguntar
[04:17 - 04:18] qual que é o hostname
[04:18 - 04:19] do banco de dados.
[04:20 - 04:20] Então, eu vou colocar
[04:20 - 04:21] o nome do serviço,
[04:22 - 04:23] que vai ser Postgris, tá?
[04:24 - 04:25] Eu vou usar aqui, então, pessoal,
[04:25 - 04:26] a imagem 16, né?
[04:26 - 04:28] Então, como a gente já viu aqui, ó,
[04:28 - 04:30] eu vou ter aqui a opção 16.
[04:30 - 04:31] Vamos pegar aqui o 16 Alpine.
[04:32 - 04:33] O Alpine, pessoal,
[04:33 - 04:34] é uma imagem bem menor.
[04:35 - 04:35] Então, é legal,
[04:35 - 04:36] porque ela vai ocupar
[04:36 - 04:37] menos espaço
[04:37 - 04:40] do seu servidor, tá?
[04:40 - 04:41] Então, eu vou usar aqui
[04:41 - 04:42] a versão 16.
[04:42 - 04:43] Então, qualquer outro upgrade,
[04:44 - 04:44] quer dizer, update
[04:44 - 04:46] que existe dentro do universo
[04:46 - 04:47] da versão 16,
[04:48 - 04:49] eu vou aceitar aqui
[04:49 - 04:50] que ele faça no meu stack.
[04:50 - 04:52] Luiz, eu quero fixar a versão.
[04:52 - 04:53] Então, você vai no Docker Hub,
[04:53 - 04:55] e pega lá uma versão específica
[04:55 - 04:57] e você fica abraçado com ela
[04:57 - 04:58] sem problema nenhum, tá?
[04:58 - 04:59] Pessoal, eu vou colocar
[04:59 - 05:00] o meu Postgris
[05:00 - 05:02] na nossa rede network public.
[05:02 - 05:03] Então, de novo, né, pessoal?
[05:03 - 05:05] Para que ele possa se comunicar
[05:05 - 05:07] com os sistemas ali dentro, tá?
[05:07 - 05:08] Olha que legal, pessoal.
[05:08 - 05:10] No Postgris, eu vou especificar
[05:10 - 05:11] um entry point, né,
[05:11 - 05:13] que se chama Docker entry point.
[05:13 - 05:14] É meio que um nome padrão.
[05:15 - 05:16] A grande maioria das imagens
[05:16 - 05:18] que seguem padrões, né,
[05:18 - 05:19] geralmente nomeiam
[05:19 - 05:21] como Docker entry point, né?
[05:21 - 05:22] Então, aqui no Postgris,
[05:22 - 05:23] a gente não muda
[05:23 - 05:24] esse valor aqui, tá?
[05:24 - 05:25] Aqui, pessoal,
[05:26 - 05:27] então, a gente vai colocar
[05:27 - 05:27] o command, né?
[05:28 - 05:29] Então, o command vai ser
[05:29 - 05:30] chamar o executável
[05:30 - 05:31] Postgris,
[05:32 - 05:33] eu vou passar um parâmetro
[05:33 - 05:33] para ele, pessoal,
[05:33 - 05:34] que é o número máximo
[05:34 - 05:35] de conexões.
[05:36 - 05:37] Na versão anterior do curso,
[05:37 - 05:39] eu coloquei o PGBouncer
[05:39 - 05:41] na frente para vocês ali.
[05:41 - 05:42] Só que aí, pessoal,
[05:42 - 05:43] eu considero o PGBouncer
[05:43 - 05:45] um item mais avançado.
[05:45 - 05:46] Então, agora,
[05:46 - 05:47] nesse módulo aqui,
[05:47 - 05:47] a gente não precisa
[05:47 - 05:49] se preocupar com ele, tá bom?
[05:49 - 05:50] Eu vou deixar o PGBouncer,
[05:51 - 05:52] mas para quem vai ter ali
[05:52 - 05:54] muitos sistemas conectados
[05:54 - 05:55] mesmo no Postgris e tudo,
[05:55 - 05:57] então, vai ser muito mais
[05:57 - 05:58] um conteúdo para o nível 2.
[05:59 - 06:00] Agora, não vou gastar
[06:00 - 06:01] o tempo de vocês
[06:01 - 06:02] explicando o PGBouncer,
[06:02 - 06:03] até porque, pessoal,
[06:03 - 06:04] eu vi ali nos últimos
[06:04 - 06:05] seis meses que,
[06:07 - 06:08] tá, ele resolve vários
[06:08 - 06:10] problemas, mas não precisa,
[06:11 - 06:11] tá bom, pessoal?
[06:11 - 06:12] Então, dá para você rodar
[06:12 - 06:13] muito bem a sua infra aí
[06:13 - 06:15] agora sem o PGBouncer.
[06:15 - 06:16] No futuro,
[06:16 - 06:17] vocês vão se preocupar
[06:17 - 06:18] com isso daí,
[06:18 - 06:19] aí vai ter o conteúdo
[06:19 - 06:20] no nível 2
[06:20 - 06:21] falando do PGBouncer,
[06:21 - 06:22] tá, pessoal?
[06:22 - 06:22] Então, por enquanto,
[06:23 - 06:24] a gente não vai lidar com isso.
[06:24 - 06:25] E aqui, eu estou configurando
[06:25 - 06:26] que o meu Postgris
[06:26 - 06:28] vai aceitar 200 conexões.
[06:28 - 06:29] Pessoal, é conexão
[06:29 - 06:30] para Dedel,
[06:30 - 06:31] 200 conexões.
[06:32 - 06:33] Dá para você rodar o ChatUlt,
[06:33 - 06:33] TypeBot,
[06:34 - 06:34] NHN,
[06:34 - 06:35] Metabase,
[06:35 - 06:36] o que mais você quiser
[06:36 - 06:37] nesse seu servidor aqui
[06:37 - 06:38] que ele vai dar conta
[06:38 - 06:40] de receber essas 200 conexões, tá?
[06:41 - 06:42] E aqui, pessoal,
[06:42 - 06:43] tem dois truquezinhos
[06:43 - 06:44] que eu coloquei
[06:44 - 06:45] para vocês aqui, tá?
[06:45 - 06:46] em teoria,
[06:46 - 06:46] em teoria,
[06:46 - 06:47] eles são opcionais,
[06:47 - 06:48] mas eu quero que vocês
[06:48 - 06:48] rodem ele,
[06:49 - 06:49] que é o seguinte,
[06:50 - 06:50] pessoal,
[06:50 - 06:50] o Postgris,
[06:50 - 06:51] ele vai ter um parâmetro,
[06:51 - 06:52] ele tem um componente
[06:52 - 06:53] que se chama UOL,
[06:53 - 06:55] White Ahead Log,
[06:55 - 06:56] que é assim,
[06:56 - 06:57] ele meio que reserva
[06:57 - 06:58] alguns IDs
[06:58 - 06:59] para na hora que ele for
[06:59 - 07:00] escrever no sistema,
[07:01 - 07:02] ele poder utilizar
[07:02 - 07:03] aqueles IDs ali.
[07:04 - 07:04] Isso aí, pessoal,
[07:04 - 07:06] é para quem usa o Postgris
[07:06 - 07:07] em réplicas, tá,
[07:07 - 07:08] num cluster de réplicas.
[07:09 - 07:09] Não é o nosso caso,
[07:09 - 07:10] a gente vai rodar
[07:10 - 07:11] um Postgris só.
[07:11 - 07:12] Então, no nosso caso,
[07:12 - 07:13] eu não preciso utilizar
[07:13 - 07:13] isso daí.
[07:14 - 07:14] Isso aí, pessoal,
[07:14 - 07:15] é um campeão
[07:15 - 07:16] de quebrar a Postgris.
[07:17 - 07:17] Então, como eu sei
[07:17 - 07:18] que vocês acabam
[07:18 - 07:19] reiniciando o servidor,
[07:19 - 07:20] vocês vão mexer,
[07:20 - 07:20] não adianta que eu sei
[07:20 - 07:21] que vocês vão mexer,
[07:21 - 07:23] porque a ideia é ser curioso
[07:23 - 07:23] mesmo ir lá e mexer.
[07:24 - 07:25] Então, eu coloquei
[07:25 - 07:25] essa configuração
[07:25 - 07:27] para ajudar vocês
[07:27 - 07:28] a corromperem menos
[07:28 - 07:29] os seus bancos de dados aí,
[07:29 - 07:29] tá bom?
[07:29 - 07:30] Mas, de novo, pessoal,
[07:30 - 07:31] tem algum problema aí?
[07:32 - 07:32] Backup.
[07:33 - 07:34] Corrompeu o banco, pessoal,
[07:35 - 07:36] não tem opção.
[07:36 - 07:37] A opção que você tem,
[07:37 - 07:39] a única opção que você tem
[07:39 - 07:40] é ter feito um backup
[07:40 - 07:41] da sua máquina.
[07:41 - 07:42] É ele que vai te salvar
[07:42 - 07:43] backup diário,
[07:44 - 07:45] no mínimo, tá bom?
[07:46 - 07:47] E aqui, pessoal,
[07:47 - 07:47] eu vou configurar, então,
[07:47 - 07:48] as portas.
[07:48 - 07:49] Lembrando, né,
[07:49 - 07:49] que o nosso Postgris
[07:49 - 07:51] roda na porta 5, 4, 3, 2.
[07:52 - 07:53] Então, é essa porta aqui
[07:53 - 07:54] que eu vou acessar.
[07:54 - 07:55] Eu vou deixar essa porta
[07:55 - 07:57] publicada, por quê, pessoal?
[07:57 - 07:58] Porque lá no meu firewall
[07:58 - 08:00] já está configurada a regrinha.
[08:00 - 08:00] Então, ela é fechada
[08:00 - 08:01] para o mundo inteiro,
[08:02 - 08:02] só é aberta
[08:02 - 08:04] para as próprias máquinas
[08:04 - 08:05] ali do meu Swarm
[08:05 - 08:06] e também aqui
[08:06 - 08:08] para o meu PC, tá bom?
[08:08 - 08:10] Então, vou deixar publicado.
[08:10 - 08:11] Luiz, não vou usar,
[08:11 - 08:12] nunca vou acessar
[08:12 - 08:12] o Postgris.
[08:13 - 08:13] Então, você pode
[08:13 - 08:14] vir aqui, pessoal,
[08:15 - 08:16] e deixar ele
[08:16 - 08:17] dessa maneira.
[08:17 - 08:18] Mas eu não aconselho,
[08:18 - 08:18] tá, pessoal?
[08:18 - 08:19] Até para que você,
[08:20 - 08:20] lá no nível 2,
[08:21 - 08:21] a gente vai trabalhar
[08:21 - 08:22] com backup
[08:22 - 08:23] de banco de dados,
[08:23 - 08:24] eu vou precisar
[08:24 - 08:25] da porta exposta.
[08:25 - 08:26] Então, pessoal,
[08:26 - 08:27] deixa a porta exposta,
[08:27 - 08:28] vai lá e configura o firewall.
[08:29 - 08:29] Luiz, mas eu estou
[08:29 - 08:30] na contábil,
[08:30 - 08:31] não tem.
[08:31 - 08:32] Então, sai da contábil, pessoal.
[08:32 - 08:33] Não fica sem o firewall.
[08:34 - 08:35] Fica sem a contábil,
[08:35 - 08:36] mas não fica sem o firewall,
[08:36 - 08:37] tá bom?
[08:37 - 08:38] Aqui, pessoal,
[08:38 - 08:38] é o seguinte,
[08:39 - 08:39] o nosso curso,
[08:39 - 08:40] nesse momento do nosso curso,
[08:40 - 08:42] a gente vai salvar ele
[08:42 - 08:42] num volume mesmo
[08:42 - 08:43] aqui do Docker.
[08:43 - 08:44] Então, o Postgre,
[08:44 - 08:45] ele salva o banco de dados
[08:45 - 08:45] deles em
[08:45 - 08:46] barra var,
[08:46 - 08:47] barra lib,
[08:47 - 08:48] barra postgre,
[08:48 - 08:49] SQL barra data.
[08:50 - 08:51] Então, é ali que fica salvo
[08:51 - 08:53] os dados do Postgre.
[08:53 - 08:54] Então, eu criei um volume
[08:54 - 08:55] aqui, ó,
[08:55 - 08:56] para poder armazenar
[08:56 - 08:56] esses dados.
[08:56 - 08:57] Então, conforme eu for
[08:57 - 08:58] recriando o meu banco de dados,
[08:58 - 08:59] atualizando o meu banco de dados,
[09:00 - 09:01] ele não perde as informações.
[09:01 - 09:02] Lembrando sempre
[09:02 - 09:03] que uma vez que você,
[09:03 - 09:04] caso você modifique
[09:04 - 09:04] lá em cima,
[09:05 - 09:06] tem que vir aqui embaixo
[09:06 - 09:06] no volume
[09:06 - 09:08] e modificar aqui embaixo
[09:08 - 09:09] também, tá?
[09:10 - 09:11] Pessoal, assim como
[09:11 - 09:11] no MySQL,
[09:12 - 09:12] o Postgre,
[09:12 - 09:13] ele vai pedir para você
[09:13 - 09:14] uma variável de ambiente
[09:14 - 09:16] aonde você vai configurar
[09:16 - 09:16] a senha.
[09:16 - 09:18] Eu vou deixar para vocês
[09:18 - 09:18] aqui um link
[09:18 - 09:19] de um sistema
[09:19 - 09:20] para que vocês possam
[09:20 - 09:21] criar uma senha forte,
[09:22 - 09:22] mas eu recomendo
[09:22 - 09:24] que vocês sempre usem
[09:24 - 09:25] senhas fortes,
[09:25 - 09:26] mas não coloque
[09:26 - 09:27] caractere especial,
[09:27 - 09:28] tá, pessoal?
[09:28 - 09:29] Porque atrapalha
[09:29 - 09:30] aqui no stack e tudo,
[09:30 - 09:30] então,
[09:31 - 09:32] crie uma senha grande,
[09:32 - 09:32] mas evite de usar
[09:32 - 09:33] caractere especial,
[09:34 - 09:34] até porque, pessoal,
[09:35 - 09:35] o seu banco de dados
[09:35 - 09:36] está protegido com firewall,
[09:37 - 09:37] tá bom?
[09:37 - 09:38] Então, é importante,
[09:38 - 09:39] sempre importante
[09:39 - 09:40] ter essa noção aí.
[09:41 - 09:42] E aqui, pessoal,
[09:42 - 09:42] tem um parâmetro
[09:42 - 09:43] que a gente passa,
[09:44 - 09:45] que no caso do MySQL
[09:45 - 09:46] a gente passa por parâmetro
[09:46 - 09:47] no Command e no Postgre,
[09:47 - 09:48] eu passo por variável
[09:48 - 09:49] que é informar
[09:49 - 09:50] que eu vou habilitar
[09:50 - 09:52] aqui a autenticação
[09:52 - 09:53] através de senha.
[09:53 - 09:53] Por padrão,
[09:53 - 09:54] ela vem desabilitada
[09:54 - 09:56] na versão 16
[09:56 - 09:56] do Postgre.
[09:56 - 09:57] Então, o Postgre
[09:57 - 09:58] até a versão 15
[09:58 - 09:59] não tinha esse problema
[09:59 - 10:00] na versão 16.
[10:00 - 10:01] Eu tenho que colocar
[10:01 - 10:03] essa variável aqui
[10:03 - 10:03] para poder permitir
[10:03 - 10:04] que ele faça o login
[10:04 - 10:05] nas aplicações.
[10:06 - 10:06] Pessoal,
[10:06 - 10:07] aqui em deploy,
[10:07 - 10:08] padrão de banco de dados
[10:08 - 10:10] não é replicado.
[10:10 - 10:11] Eu vou rodar ele
[10:11 - 10:12] naquela nossa máquina, né?
[10:12 - 10:13] Então, eu vou comentar aqui,
[10:14 - 10:15] eu vou tirar do node role
[10:15 - 10:16] e eu vou colocar
[10:16 - 10:17] no node hostname.
[10:18 - 10:19] O nosso hostname
[10:19 - 10:22] é o banco de dados 01,
[10:22 - 10:22] certo?
[10:22 - 10:23] Então,
[10:23 - 10:24] vamos olhar no nosso arm.
[10:25 - 10:26] Vou vir aqui no meu swarm,
[10:26 - 10:27] clicar aqui em swarm.
[10:28 - 10:28] Olha lá,
[10:28 - 10:29] banco de dados 01.
[10:30 - 10:30] Já estou rodando
[10:30 - 10:31] o MySQL lá.
[10:31 - 10:32] Agora, eu vou rodar
[10:32 - 10:34] o Postgre lá também.
[10:34 - 10:36] Então, é node.hostname
[10:36 - 10:37] para eu poder apontar
[10:37 - 10:38] o meu banco de dados
[10:38 - 10:39] para lá, tá bom?
[10:39 - 10:41] Então, fica bem distribuído
[10:41 - 10:42] aqui a nossa aplicação,
[10:42 - 10:42] tá bom?
[10:43 - 10:43] Pessoal,
[10:43 - 10:44] resources.
[10:44 - 10:45] De novo,
[10:45 - 10:46] mesma regra do MySQL.
[10:47 - 10:48] Vamos colocar uma CPU
[10:48 - 10:49] e um giga.
[10:49 - 10:50] Deixa ele rodar minimamente.
[10:51 - 10:52] Vamos acompanhar
[10:52 - 10:52] os stats
[10:52 - 10:54] para que você possa
[10:54 - 10:55] ir fazendo upgrades,
[10:55 - 10:56] dando mais recursos
[10:56 - 10:57] para o seu sistema.
[10:57 - 10:58] É uma boa prática.
[10:58 - 11:00] É assim que eu queria muito
[11:00 - 11:01] que vocês seguissem
[11:01 - 11:02] e lembrando, pessoal,
[11:02 - 11:03] de acompanhar.
[11:03 - 11:04] Luiz, eu achei que está
[11:04 - 11:05] um pouco lento aqui,
[11:05 - 11:06] cara,
[11:06 - 11:07] o meu chat-out,
[11:07 - 11:08] está um pouco lento,
[11:08 - 11:09] o meu NHN.
[11:09 - 11:10] Então, vai nos stats,
[11:10 - 11:11] olha,
[11:11 - 11:12] como está o consumo
[11:12 - 11:13] do Postgre,
[11:13 - 11:14] memória, CPU.
[11:14 - 11:14] Vem aqui
[11:14 - 11:16] e libera um pouco mais
[11:16 - 11:16] para ele.
[11:17 - 11:18] Só para recapitular, pessoal,
[11:18 - 11:19] memória é sempre
[11:19 - 11:19] um número inteiro,
[11:20 - 11:20] tá?
[11:20 - 11:21] É em megabytes, né?
[11:22 - 11:22] E aqui eu posso vir
[11:22 - 11:23] por fração.
[11:23 - 11:24] Então, eu posso dar
[11:24 - 11:25] uma CPU e meia,
[11:25 - 11:26] eu posso dar
[11:26 - 11:27] duas CPUs,
[11:27 - 11:27] três CPUs,
[11:28 - 11:29] 1.9,
[11:29 - 11:30] 1.7 CPU,
[11:30 - 11:31] você é livre
[11:31 - 11:32] para colocar a CPU
[11:32 - 11:33] que você quiser.
[11:34 - 11:35] E aqui embaixo, né, pessoal,
[11:35 - 11:36] o volume, né?
[11:36 - 11:37] Então, eu declarei
[11:37 - 11:38] um volume aqui em cima,
[11:38 - 11:39] que é o meu
[11:39 - 11:40] Postgrease Data
[11:40 - 11:41] e eu vou colocar
[11:41 - 11:42] esse Postgrease Data
[11:42 - 11:43] aqui no volume
[11:43 - 11:44] e eu também declarei
[11:44 - 11:44] uma rede, né?
[11:45 - 11:46] A nossa Network Swarm Pública,
[11:46 - 11:47] que é a rede padrão
[11:47 - 11:49] aqui do nosso curso,
[11:49 - 11:50] também está declarado aqui
[11:50 - 11:52] ambos como external, tá?
[11:52 - 11:53] Porque eles são criados,
[11:53 - 11:54] porque eles são referenciados
[11:54 - 11:56] fora do stack também.
[11:56 - 11:57] Pessoal,
[11:57 - 11:58] basicamente é isso daqui.
[11:59 - 11:59] Está configuradinho
[11:59 - 12:00] o seu Postgre
[12:00 - 12:01] pronto para fazer
[12:01 - 12:02] deploy
[12:02 - 12:03] lá no nosso Swarm.
[12:04 - 12:04] Pessoal,
[12:04 - 12:05] e agora que eu já
[12:05 - 12:06] configurei aqui
[12:06 - 12:06] meu stack,
[12:06 - 12:08] eu vou copiar ele
[12:08 - 12:09] aqui da minha máquina
[12:09 - 12:10] e eu vou lá
[12:10 - 12:11] no meu Portainer
[12:11 - 12:12] Stacks,
[12:13 - 12:14] adicionar stack,
[12:14 - 12:15] eu vou colar ele
[12:15 - 12:16] aqui no editor
[12:16 - 12:17] do Portainer
[12:17 - 12:18] e eu vou nomear
[12:18 - 12:19] esse meu stack
[12:19 - 12:20] como Postgrease também
[12:20 - 12:21] para manter
[12:21 - 12:22] o nosso padrão
[12:22 - 12:23] aqui do curso, tá?
[12:23 - 12:23] Então, eu vou ter
[12:23 - 12:24] o Postgrease,
[12:24 - 12:25] o stack Postgrease,
[12:26 - 12:28] o serviço Postgrease, tá?
[12:28 - 12:29] Aqui embaixo,
[12:29 - 12:30] eu vou desabilitar
[12:30 - 12:31] então essa opção
[12:31 - 12:33] de Access Control,
[12:33 - 12:33] que eu só tenho
[12:33 - 12:34] um usuário
[12:34 - 12:35] aqui no meu Portainer
[12:35 - 12:36] e eu vou publicar
[12:36 - 12:37] então, fazer o deploy
[12:37 - 12:39] do Postgrease.
[12:39 - 12:40] Pode ver aqui
[12:40 - 12:41] em Services, pessoal,
[12:41 - 12:42] que ele vai mostrar
[12:42 - 12:42] aqui em Services
[12:42 - 12:44] que ele está
[12:44 - 12:44] como Preparing.
[12:45 - 12:46] O que significa isso?
[12:46 - 12:47] Ele está baixando
[12:47 - 12:47] essa imagem,
[12:48 - 12:49] olha o host aqui, pessoal,
[12:49 - 12:50] lá no meu banco de dados 1,
[12:51 - 12:52] então, está baixando,
[12:52 - 12:53] não é no meu Manager,
[12:53 - 12:54] é lá no meu banco de dados,
[12:54 - 12:55] assim que ele baixar
[12:55 - 12:55] a imagem lá,
[12:56 - 12:57] ele vai iniciar a aplicação
[12:57 - 12:58] e o meu Postgre
[12:58 - 12:59] vai estar running.
[13:00 - 13:01] Então, eu vou atualizar aqui,
[13:01 - 13:02] já está como running.
[13:02 - 13:03] Então, se eu vir agora
[13:03 - 13:03] aqui em Containers,
[13:04 - 13:04] está aqui,
[13:04 - 13:05] meu Postgrease
[13:05 - 13:06] como running,
[13:07 - 13:08] rodando lá no meu Node,
[13:08 - 13:10] lá no meu Worker,
[13:10 - 13:11] banco de dados 01.
[13:11 - 13:12] Eu vou clicar aqui,
[13:13 - 13:13] ele vai exibir aqui,
[13:13 - 13:14] eu vou poder vir aqui
[13:14 - 13:15] acessar os logs
[13:15 - 13:17] do Postgre,
[13:17 - 13:18] então, está aqui,
[13:18 - 13:19] a mensagem,
[13:19 - 13:20] está bem clara aqui,
[13:20 - 13:23] o database está pronto
[13:23 - 13:24] para aceitar conexões,
[13:24 - 13:25] significa que o Postgre
[13:25 - 13:27] está tudo certinho com ele.
[13:28 - 13:28] Pessoal,
[13:28 - 13:29] eu posso vir aqui
[13:29 - 13:29] em Stats,
[13:29 - 13:30] onde eu falei para vocês
[13:30 - 13:32] que vocês vão acompanhar
[13:32 - 13:33] para poder fazer
[13:33 - 13:34] algum tipo de update,
[13:34 - 13:35] aqui ele mostra
[13:35 - 13:36] o consumo de memória
[13:36 - 13:37] e CPU.
[13:37 - 13:38] Pode ver, pessoal,
[13:38 - 13:38] com MySQL,
[13:38 - 13:40] ocupava 500 MB de memória
[13:40 - 13:40] sem fazer nada,
[13:41 - 13:42] de brincadeira ali.
[13:42 - 13:45] O nosso Postgrease
[13:45 - 13:46] já está ocupando aqui
[13:46 - 13:47] 70 MB,
[13:47 - 13:48] que diferença de um para o outro,
[13:48 - 13:50] bem mais leve
[13:50 - 13:51] nesse sentido.
[13:51 - 13:52] Ainda aqui, pessoal,
[13:52 - 13:53] eu posso me conectar
[13:53 - 13:54] no console
[13:54 - 13:56] do Postgrease
[13:56 - 13:57] e aqui tem um truque
[13:57 - 13:58] legal para vocês,
[13:58 - 13:58] quando vocês forem
[13:58 - 14:00] se conectar ao console,
[14:00 - 14:01] eu vou usar aqui,
[14:01 - 14:01] por exemplo,
[14:01 - 14:02] o SH mesmo,
[14:02 - 14:03] o usuário,
[14:03 - 14:04] eu vou colocar
[14:04 - 14:05] Postgrease.
[14:08 - 14:09] Não vou conectar
[14:09 - 14:09] como root,
[14:10 - 14:10] então,
[14:11 - 14:11] vai ficar mais fácil
[14:11 - 14:12] para vocês poderem
[14:12 - 14:12] acessar,
[14:12 - 14:13] por exemplo,
[14:13 - 14:14] o PSQL
[14:14 - 14:16] aqui do Postgrease.
[14:16 - 14:16] Então,
[14:16 - 14:17] é um truque
[14:17 - 14:18] para vocês,
[14:19 - 14:20] fica mais fácil
[14:20 - 14:20] para vocês poderem
[14:20 - 14:21] acessar
[14:21 - 14:22] o seu banco de dados
[14:22 - 14:23] do Postgrease.
[14:23 - 14:23] Então,
[14:23 - 14:24] está aqui, pessoal,
[14:24 - 14:25] prontinho,
[14:25 - 14:25] instalado,
[14:25 - 14:26] configurado no Postgrease,
[14:27 - 14:27] pronto para aceitar
[14:27 - 14:28] a conexão
[14:28 - 14:29] de qualquer aplicação.
[14:30 - 14:30] Então,
[14:30 - 14:31] você pode vir aqui
[14:31 - 14:32] acompanhar os logs,
[14:32 - 14:34] acompanhar as estatísticas
[14:34 - 14:35] e também se conectar
[14:35 - 14:36] ao console
[14:36 - 14:37] do banco de dados.
[14:38 - 14:39] Pessoal,
[14:39 - 14:39] em algum momento
[14:39 - 14:40] vocês vão querer
[14:40 - 14:41] fazer algum tipo
[14:41 - 14:42] de upgrade
[14:42 - 14:42] ou update
[14:42 - 14:43] no Postgrease.
[14:44 - 14:44] Então,
[14:44 - 14:45] lembrando que tudo
[14:45 - 14:46] é feito no stack.
[14:47 - 14:47] Então,
[14:47 - 14:48] de novo, pessoal,
[14:48 - 14:49] geralmente a gente
[14:49 - 14:50] não fica mexendo
[14:50 - 14:51] em versão
[14:51 - 14:52] de banco de dados,
[14:52 - 14:53] é por isso que a gente
[14:53 - 14:53] trava aqui
[14:53 - 14:55] esse Postgrease
[14:55 - 14:56] na versão 16,
[14:56 - 14:57] por exemplo.
[14:57 - 14:57] Então,
[14:57 - 14:57] ele não vai pegar
[14:57 - 14:58] nunca uma versão 17
[14:58 - 14:59] quando sair,
[14:59 - 15:00] ele vai ficar sempre
[15:00 - 15:02] dentro da versão 16 ali,
[15:02 - 15:02] tá?
[15:03 - 15:03] E,
[15:03 - 15:04] geralmente,
[15:04 - 15:04] pessoal,
[15:04 - 15:05] como não é muito comum
[15:05 - 15:07] mexer aqui na imagem,
[15:07 - 15:08] mas é mais comum
[15:08 - 15:09] que vocês mexam aqui,
[15:09 - 15:10] por exemplo,
[15:11 - 15:11] nesses limites.
[15:12 - 15:12] Então,
[15:12 - 15:13] eu coloquei aqui
[15:13 - 15:13] uma CPU
[15:13 - 15:15] e 1 GB de memória,
[15:15 - 15:15] tá?
[15:15 - 15:15] Então,
[15:15 - 15:16] é mais comum
[15:16 - 15:17] que você mexa aqui
[15:17 - 15:18] nisso daqui.
[15:18 - 15:18] Ah, Luiz,
[15:18 - 15:19] eu quero dar aqui,
[15:19 - 15:21] então, 1.5 CPU
[15:21 - 15:23] e 2 GB de memória
[15:23 - 15:24] para o meu Postgrease.
[15:26 - 15:27] Então,
[15:27 - 15:28] agora sim,
[15:28 - 15:29] eu vou poder,
[15:29 - 15:29] então,
[15:29 - 15:30] fazer um update.
[15:30 - 15:31] Eu vou copiar
[15:31 - 15:31] o meu stack,
[15:32 - 15:33] eu vou voltar aqui
[15:33 - 15:33] no Portainer,
[15:33 - 15:34] eu vou acessar
[15:34 - 15:35] o menu stacks,
[15:35 - 15:36] eu vou acessar aqui
[15:36 - 15:37] o menu do Postgrease,
[15:37 - 15:37] editor,
[15:38 - 15:39] eu vou apagar
[15:39 - 15:40] esse stack que está lá,
[15:40 - 15:40] eu vou colar
[15:40 - 15:41] esse novo
[15:41 - 15:42] que tem a minha
[15:42 - 15:43] modificação.
[15:43 - 15:43] lembrando,
[15:43 - 15:44] né, pessoal,
[15:44 - 15:45] não modificar direto,
[15:45 - 15:46] modifica na sua máquina.
[15:47 - 15:48] Eu vou apertar a opção
[15:48 - 15:49] Prune Services
[15:49 - 15:50] para ele poder limpar
[15:50 - 15:51] lá o Postgre
[15:51 - 15:52] que está rodando atualmente.
[15:52 - 15:53] Caso você queira
[15:53 - 15:54] fazer o download
[15:54 - 15:55] da imagem mais recente,
[15:55 - 15:57] você clica no Repull,
[15:57 - 15:58] senão você desabilita
[15:58 - 15:59] e dá um update,
[16:00 - 16:01] ele vai atualizar
[16:01 - 16:02] para você o Postgre.
[16:02 - 16:03] Se você vem aqui
[16:03 - 16:05] agora em Containers,
[16:05 - 16:06] você vai verificar,
[16:06 - 16:06] pessoal,
[16:06 - 16:07] que ele vai matar
[16:07 - 16:08] ali um serviço,
[16:08 - 16:10] vai matar esse antigo
[16:10 - 16:11] e vai criar
[16:11 - 16:12] um Postgrease novo
[16:12 - 16:12] aqui.
[16:12 - 16:13] Esse Postgrease
[16:13 - 16:14] está com 2 GB
[16:14 - 16:15] de memória
[16:15 - 16:16] e 1.5 CPU.
[16:17 - 16:17] Então, ele vai ter
[16:17 - 16:18] um pouco mais
[16:18 - 16:19] de recurso aí.
[16:20 - 16:20] Fez o update,
[16:20 - 16:21] deu tudo certo,
[16:21 - 16:22] você pode vir aqui
[16:22 - 16:23] e remover
[16:23 - 16:25] essa imagem.
[16:26 - 16:26] Então, prontinho,
[16:26 - 16:27] pessoal,
[16:27 - 16:27] você instalou,
[16:28 - 16:28] atualizou,
[16:28 - 16:29] caso necessário também,
[16:30 - 16:31] aqui o seu Postgrease.

---

## 📄 Transcrição Integral Contínua

Pessoal, nesse módulo, eu vou mostrar pra vocês como instalar e configurar o PostGree. O PostGree, pessoal, é o banco de dados mais popular hoje. Por muitos anos, esse cargo foi do MySQL. De, vamos pegar aí, 10 anos pra cá, teve todo esse movimento, principalmente do universo Node, né, que abocanhou praticamente todo o mercado aí, e junto disso veio essa mudança também daquele kit, né, MySQL PHP, agora virou Node e PostGree.
Então, hoje, pessoal, praticamente todas as aplicações, fora o WordPress e o Maltic, que a gente vai usar aqui na Promoveb, todas elas usam o PostGree. Então, é importante saber gerenciar esse banco de dados aqui, entender as configurações dele, tá, pessoal, vocês entenderem como que vocês vão utilizar o PostGree daqui pra frente, pra que vocês não entrem em enrascada, tá bom, pessoal?
Então, é um banco de dados muito poderoso, ao mesmo tempo, ele é um banco de dados muito sensível, e eu queria muito, pessoal, que vocês tivessem essa noção que esse servidor que vocês têm de banco de dados, pessoal, ele tem que ser cuidado com muita atenção, com muito carinho.
Habilitar o backup dele, evitar de ficar reiniciando, pessoal, o banco de dados não se atualiza, banco de dados você não fica reiniciando, banco de dados você não fica mexendo.
Ele é feito pra você instalar e deixar lá e esquecer dele.
Finge que nem vê, que às vezes você olha e ele reinicia, então você finge que nem vê o banco de dados lá, pessoal, porque é um tipo de sistema que você tem que ficar
muito atento.
E aqui no curso, aqui olhando no Docker Hub
do PostGree, pessoal, vocês podem ver
que o PostGree, ele também é uma imagem
oficial do Docker, então ele não vai
ter lá na hora de você configurar a imagem
aquela barrinha, né? Então vocês vão escrever
diretamente PostGree lá
e a versão atual dele, pessoal,
que vocês vão ter que é a versão
16.3.
Olhando aqui nas tags do
PostGree, a gente já consegue entender
que ele não tem aquela
tagzinha lá que é só
16, né? O MySQL tem a tagzinha lá que é só
8. Aqui a gente vai ter essa
16 Alpine.
Tá bom, pessoal? Então essa versão aqui, pessoal,
essa versão 16 Alpine,
ela engloba
qualquer versão 16 do
PostGree, mas não
engloba nem a 15 nem a 17.
Então, pessoal, eu colocando essa tag,
assim como eu fiz no MySQL,
eu vou garantir também
pequenos upgrades no meu banco.
Mas nada que vá atrapalhar,
nada que vá ser incompatível.
Então aqui, pessoal, se por um acaso
reiniciar minha aplicação,
tudo reiniciar meu servidor,
ele vai fazer o upgrade, mas
de uma versão minor.
No universo de banco de dados,
pessoal, você fazer um upgrade
minor não tem problema.
O que tem problema aí
é você fazer o Major.
É eu ir do 16 para o 17.
Então, você vai poder
utilizar esse 16 Alpine.
Luiz, eu quero fixar a versão mesmo.
você pode vir aqui, ó, e fixar a versão 16.3.
Então, assim, qualquer subversão dentro da 16.3,
você vai poder continuar recebendo update, né?
Ou você pode vir direto aqui
e pegar o Alpine 3.20, né?
que aí é quando você já recebe direto aí
essa versão 3.20
da versão 16.3.20.
Eu vou recomendar, pessoal,
que vocês usem
essa versão aqui, ó,
a 16 Alpine, tá?
Então, de novo, pessoal,
para recapitular,
é um banco muito poderoso,
muito famoso,
é um dos bancos mais antigos que tem,
pessoal.
Ele aguenta cargas gigantescas
ali de trabalho, tá, pessoal?
muito, muito bom mesmo, tá?
Mas, de novo,
é um pouco sensível
como todo banco de dados.
Então, é um sistema
que vai exigir
muito cuidado,
muita atenção
da sua parte.
Pessoal, para deixar mastigadinho
para vocês,
aqui nessa aula tem o download
do stack do Postgris, tá?
Comentado, documentado,
para que você possa entender
aí todos os parâmetros
de configuração dele.
Então, aqui, ó,
eu vou abrir meu stack,
eu vou abrir aqui no meu VS Code.
Então, está aqui, né?
O nome do serviço, pessoal,
eu vou colocar como Postgris.
Então, lá no NHN,
no Chatult, no TapBot,
ele vai perguntar
qual que é o hostname
do banco de dados.
Então, eu vou colocar
o nome do serviço,
que vai ser Postgris, tá?
Eu vou usar aqui, então, pessoal,
a imagem 16, né?
Então, como a gente já viu aqui, ó,
eu vou ter aqui a opção 16.
Vamos pegar aqui o 16 Alpine.
O Alpine, pessoal,
é uma imagem bem menor.
Então, é legal,
porque ela vai ocupar
menos espaço
do seu servidor, tá?
Então, eu vou usar aqui
a versão 16.
Então, qualquer outro upgrade,
quer dizer, update
que existe dentro do universo
da versão 16,
eu vou aceitar aqui
que ele faça no meu stack.
Luiz, eu quero fixar a versão.
Então, você vai no Docker Hub,
e pega lá uma versão específica
e você fica abraçado com ela
sem problema nenhum, tá?
Pessoal, eu vou colocar
o meu Postgris
na nossa rede network public.
Então, de novo, né, pessoal?
Para que ele possa se comunicar
com os sistemas ali dentro, tá?
Olha que legal, pessoal.
No Postgris, eu vou especificar
um entry point, né,
que se chama Docker entry point.
É meio que um nome padrão.
A grande maioria das imagens
que seguem padrões, né,
geralmente nomeiam
como Docker entry point, né?
Então, aqui no Postgris,
a gente não muda
esse valor aqui, tá?
Aqui, pessoal,
então, a gente vai colocar
o command, né?
Então, o command vai ser
chamar o executável
Postgris,
eu vou passar um parâmetro
para ele, pessoal,
que é o número máximo
de conexões.
Na versão anterior do curso,
eu coloquei o PGBouncer
na frente para vocês ali.
Só que aí, pessoal,
eu considero o PGBouncer
um item mais avançado.
Então, agora,
nesse módulo aqui,
a gente não precisa
se preocupar com ele, tá bom?
Eu vou deixar o PGBouncer,
mas para quem vai ter ali
muitos sistemas conectados
mesmo no Postgris e tudo,
então, vai ser muito mais
um conteúdo para o nível 2.
Agora, não vou gastar
o tempo de vocês
explicando o PGBouncer,
até porque, pessoal,
eu vi ali nos últimos
seis meses que,
tá, ele resolve vários
problemas, mas não precisa,
tá bom, pessoal?
Então, dá para você rodar
muito bem a sua infra aí
agora sem o PGBouncer.
No futuro,
vocês vão se preocupar
com isso daí,
aí vai ter o conteúdo
no nível 2
falando do PGBouncer,
tá, pessoal?
Então, por enquanto,
a gente não vai lidar com isso.
E aqui, eu estou configurando
que o meu Postgris
vai aceitar 200 conexões.
Pessoal, é conexão
para Dedel,
200 conexões.
Dá para você rodar o ChatUlt,
TypeBot,
NHN,
Metabase,
o que mais você quiser
nesse seu servidor aqui
que ele vai dar conta
de receber essas 200 conexões, tá?
E aqui, pessoal,
tem dois truquezinhos
que eu coloquei
para vocês aqui, tá?
em teoria,
em teoria,
eles são opcionais,
mas eu quero que vocês
rodem ele,
que é o seguinte,
pessoal,
o Postgris,
ele vai ter um parâmetro,
ele tem um componente
que se chama UOL,
White Ahead Log,
que é assim,
ele meio que reserva
alguns IDs
para na hora que ele for
escrever no sistema,
ele poder utilizar
aqueles IDs ali.
Isso aí, pessoal,
é para quem usa o Postgris
em réplicas, tá,
num cluster de réplicas.
Não é o nosso caso,
a gente vai rodar
um Postgris só.
Então, no nosso caso,
eu não preciso utilizar
isso daí.
Isso aí, pessoal,
é um campeão
de quebrar a Postgris.
Então, como eu sei
que vocês acabam
reiniciando o servidor,
vocês vão mexer,
não adianta que eu sei
que vocês vão mexer,
porque a ideia é ser curioso
mesmo ir lá e mexer.
Então, eu coloquei
essa configuração
para ajudar vocês
a corromperem menos
os seus bancos de dados aí,
tá bom?
Mas, de novo, pessoal,
tem algum problema aí?
Backup.
Corrompeu o banco, pessoal,
não tem opção.
A opção que você tem,
a única opção que você tem
é ter feito um backup
da sua máquina.
É ele que vai te salvar
backup diário,
no mínimo, tá bom?
E aqui, pessoal,
eu vou configurar, então,
as portas.
Lembrando, né,
que o nosso Postgris
roda na porta 5, 4, 3, 2.
Então, é essa porta aqui
que eu vou acessar.
Eu vou deixar essa porta
publicada, por quê, pessoal?
Porque lá no meu firewall
já está configurada a regrinha.
Então, ela é fechada
para o mundo inteiro,
só é aberta
para as próprias máquinas
ali do meu Swarm
e também aqui
para o meu PC, tá bom?
Então, vou deixar publicado.
Luiz, não vou usar,
nunca vou acessar
o Postgris.
Então, você pode
vir aqui, pessoal,
e deixar ele
dessa maneira.
Mas eu não aconselho,
tá, pessoal?
Até para que você,
lá no nível 2,
a gente vai trabalhar
com backup
de banco de dados,
eu vou precisar
da porta exposta.
Então, pessoal,
deixa a porta exposta,
vai lá e configura o firewall.
Luiz, mas eu estou
na contábil,
não tem.
Então, sai da contábil, pessoal.
Não fica sem o firewall.
Fica sem a contábil,
mas não fica sem o firewall,
tá bom?
Aqui, pessoal,
é o seguinte,
o nosso curso,
nesse momento do nosso curso,
a gente vai salvar ele
num volume mesmo
aqui do Docker.
Então, o Postgre,
ele salva o banco de dados
deles em
barra var,
barra lib,
barra postgre,
SQL barra data.
Então, é ali que fica salvo
os dados do Postgre.
Então, eu criei um volume
aqui, ó,
para poder armazenar
esses dados.
Então, conforme eu for
recriando o meu banco de dados,
atualizando o meu banco de dados,
ele não perde as informações.
Lembrando sempre
que uma vez que você,
caso você modifique
lá em cima,
tem que vir aqui embaixo
no volume
e modificar aqui embaixo
também, tá?
Pessoal, assim como
no MySQL,
o Postgre,
ele vai pedir para você
uma variável de ambiente
aonde você vai configurar
a senha.
Eu vou deixar para vocês
aqui um link
de um sistema
para que vocês possam
criar uma senha forte,
mas eu recomendo
que vocês sempre usem
senhas fortes,
mas não coloque
caractere especial,
tá, pessoal?
Porque atrapalha
aqui no stack e tudo,
então,
crie uma senha grande,
mas evite de usar
caractere especial,
até porque, pessoal,
o seu banco de dados
está protegido com firewall,
tá bom?
Então, é importante,
sempre importante
ter essa noção aí.
E aqui, pessoal,
tem um parâmetro
que a gente passa,
que no caso do MySQL
a gente passa por parâmetro
no Command e no Postgre,
eu passo por variável
que é informar
que eu vou habilitar
aqui a autenticação
através de senha.
Por padrão,
ela vem desabilitada
na versão 16
do Postgre.
Então, o Postgre
até a versão 15
não tinha esse problema
na versão 16.
Eu tenho que colocar
essa variável aqui
para poder permitir
que ele faça o login
nas aplicações.
Pessoal,
aqui em deploy,
padrão de banco de dados
não é replicado.
Eu vou rodar ele
naquela nossa máquina, né?
Então, eu vou comentar aqui,
eu vou tirar do node role
e eu vou colocar
no node hostname.
O nosso hostname
é o banco de dados 01,
certo?
Então,
vamos olhar no nosso arm.
Vou vir aqui no meu swarm,
clicar aqui em swarm.
Olha lá,
banco de dados 01.
Já estou rodando
o MySQL lá.
Agora, eu vou rodar
o Postgre lá também.
Então, é node.hostname
para eu poder apontar
o meu banco de dados
para lá, tá bom?
Então, fica bem distribuído
aqui a nossa aplicação,
tá bom?
Pessoal,
resources.
De novo,
mesma regra do MySQL.
Vamos colocar uma CPU
e um giga.
Deixa ele rodar minimamente.
Vamos acompanhar
os stats
para que você possa
ir fazendo upgrades,
dando mais recursos
para o seu sistema.
É uma boa prática.
É assim que eu queria muito
que vocês seguissem
e lembrando, pessoal,
de acompanhar.
Luiz, eu achei que está
um pouco lento aqui,
cara,
o meu chat-out,
está um pouco lento,
o meu NHN.
Então, vai nos stats,
olha,
como está o consumo
do Postgre,
memória, CPU.
Vem aqui
e libera um pouco mais
para ele.
Só para recapitular, pessoal,
memória é sempre
um número inteiro,
tá?
É em megabytes, né?
E aqui eu posso vir
por fração.
Então, eu posso dar
uma CPU e meia,
eu posso dar
duas CPUs,
três CPUs,
1.9,
1.7 CPU,
você é livre
para colocar a CPU
que você quiser.
E aqui embaixo, né, pessoal,
o volume, né?
Então, eu declarei
um volume aqui em cima,
que é o meu
Postgrease Data
e eu vou colocar
esse Postgrease Data
aqui no volume
e eu também declarei
uma rede, né?
A nossa Network Swarm Pública,
que é a rede padrão
aqui do nosso curso,
também está declarado aqui
ambos como external, tá?
Porque eles são criados,
porque eles são referenciados
fora do stack também.
Pessoal,
basicamente é isso daqui.
Está configuradinho
o seu Postgre
pronto para fazer
deploy
lá no nosso Swarm.
Pessoal,
e agora que eu já
configurei aqui
meu stack,
eu vou copiar ele
aqui da minha máquina
e eu vou lá
no meu Portainer
Stacks,
adicionar stack,
eu vou colar ele
aqui no editor
do Portainer
e eu vou nomear
esse meu stack
como Postgrease também
para manter
o nosso padrão
aqui do curso, tá?
Então, eu vou ter
o Postgrease,
o stack Postgrease,
o serviço Postgrease, tá?
Aqui embaixo,
eu vou desabilitar
então essa opção
de Access Control,
que eu só tenho
um usuário
aqui no meu Portainer
e eu vou publicar
então, fazer o deploy
do Postgrease.
Pode ver aqui
em Services, pessoal,
que ele vai mostrar
aqui em Services
que ele está
como Preparing.
O que significa isso?
Ele está baixando
essa imagem,
olha o host aqui, pessoal,
lá no meu banco de dados 1,
então, está baixando,
não é no meu Manager,
é lá no meu banco de dados,
assim que ele baixar
a imagem lá,
ele vai iniciar a aplicação
e o meu Postgre
vai estar running.
Então, eu vou atualizar aqui,
já está como running.
Então, se eu vir agora
aqui em Containers,
está aqui,
meu Postgrease
como running,
rodando lá no meu Node,
lá no meu Worker,
banco de dados 01.
Eu vou clicar aqui,
ele vai exibir aqui,
eu vou poder vir aqui
acessar os logs
do Postgre,
então, está aqui,
a mensagem,
está bem clara aqui,
o database está pronto
para aceitar conexões,
significa que o Postgre
está tudo certinho com ele.
Pessoal,
eu posso vir aqui
em Stats,
onde eu falei para vocês
que vocês vão acompanhar
para poder fazer
algum tipo de update,
aqui ele mostra
o consumo de memória
e CPU.
Pode ver, pessoal,
com MySQL,
ocupava 500 MB de memória
sem fazer nada,
de brincadeira ali.
O nosso Postgrease
já está ocupando aqui
70 MB,
que diferença de um para o outro,
bem mais leve
nesse sentido.
Ainda aqui, pessoal,
eu posso me conectar
no console
do Postgrease
e aqui tem um truque
legal para vocês,
quando vocês forem
se conectar ao console,
eu vou usar aqui,
por exemplo,
o SH mesmo,
o usuário,
eu vou colocar
Postgrease.
Não vou conectar
como root,
então,
vai ficar mais fácil
para vocês poderem
acessar,
por exemplo,
o PSQL
aqui do Postgrease.
Então,
é um truque
para vocês,
fica mais fácil
para vocês poderem
acessar
o seu banco de dados
do Postgrease.
Então,
está aqui, pessoal,
prontinho,
instalado,
configurado no Postgrease,
pronto para aceitar
a conexão
de qualquer aplicação.
Então,
você pode vir aqui
acompanhar os logs,
acompanhar as estatísticas
e também se conectar
ao console
do banco de dados.
Pessoal,
em algum momento
vocês vão querer
fazer algum tipo
de upgrade
ou update
no Postgrease.
Então,
lembrando que tudo
é feito no stack.
Então,
de novo, pessoal,
geralmente a gente
não fica mexendo
em versão
de banco de dados,
é por isso que a gente
trava aqui
esse Postgrease
na versão 16,
por exemplo.
Então,
ele não vai pegar
nunca uma versão 17
quando sair,
ele vai ficar sempre
dentro da versão 16 ali,
tá?
E,
geralmente,
pessoal,
como não é muito comum
mexer aqui na imagem,
mas é mais comum
que vocês mexam aqui,
por exemplo,
nesses limites.
Então,
eu coloquei aqui
uma CPU
e 1 GB de memória,
tá?
Então,
é mais comum
que você mexa aqui
nisso daqui.
Ah, Luiz,
eu quero dar aqui,
então, 1.5 CPU
e 2 GB de memória
para o meu Postgrease.
Então,
agora sim,
eu vou poder,
então,
fazer um update.
Eu vou copiar
o meu stack,
eu vou voltar aqui
no Portainer,
eu vou acessar
o menu stacks,
eu vou acessar aqui
o menu do Postgrease,
editor,
eu vou apagar
esse stack que está lá,
eu vou colar
esse novo
que tem a minha
modificação.
lembrando,
né, pessoal,
não modificar direto,
modifica na sua máquina.
Eu vou apertar a opção
Prune Services
para ele poder limpar
lá o Postgre
que está rodando atualmente.
Caso você queira
fazer o download
da imagem mais recente,
você clica no Repull,
senão você desabilita
e dá um update,
ele vai atualizar
para você o Postgre.
Se você vem aqui
agora em Containers,
você vai verificar,
pessoal,
que ele vai matar
ali um serviço,
vai matar esse antigo
e vai criar
um Postgrease novo
aqui.
Esse Postgrease
está com 2 GB
de memória
e 1.5 CPU.
Então, ele vai ter
um pouco mais
de recurso aí.
Fez o update,
deu tudo certo,
você pode vir aqui
e remover
essa imagem.
Então, prontinho,
pessoal,
você instalou,
atualizou,
caso necessário também,
aqui o seu Postgrease.
