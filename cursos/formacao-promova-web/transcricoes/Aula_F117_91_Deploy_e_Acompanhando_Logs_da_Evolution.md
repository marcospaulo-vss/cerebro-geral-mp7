---
tipo: transcricao-aula
curso: Formação - Promova Web
especialista: Luiz Eduardo Oliveira Fonseca (Promovaweb)
modulo: "02. Setup das Aplicações"
submodulo: "7. Setup Evolution API 2"
tag: "#F117"
message_id: 119
tamanho_mb: 211.81
atualizado: 2026-10-19
---

# #F117 91. Deploy e Acompanhando Logs da Evolution

- **Curso:** [[cursos/formacao-promova-web/CURSO|Formação - Promova Web (Luiz Eduardo Fonseca)]]
- **Módulo:** `02. Setup das Aplicações` | **Submódulo:** `7. Setup Evolution API 2`
- **Tamanho do Arquivo Original:** `211.81 MB`
- **Cérebro de Referência:** [[cerebros_referencias/Luiz_Eduardo_Promovaweb/PERFIL_E_FRAMEWORKS|Dossiê Promovaweb]]
- **Voltar ao Índice:** [[cursos/formacao-promova-web/00_INDICE_FORMACAO_PROMOVA_WEB|Índice de Aulas]]

---

## ⏱️ Transcrição Detalhada com Carimbos de Tempo

[00:00 - 00:29] E aí pessoal, eu vou então rodar a minha Evolution. Antes de vir aqui na prática e rodar ela no servidor, eu vou fazer aquele teste que eu fiz com vocês nos outros cursos, né? O meu endereço da Evolution aqui é WSAPI, certo? Então eu vou acessar aqui o MX2Box. Nesse MX2Box, pessoal, pessoal, às vezes eu falo para vocês, ó gente, eu vou pôr o link aqui, se eu esquecer de pôr o link, vocês me cobram, mas vocês podem olhar no navegador aqui o link, ó, mxtubox.com e digitar também, ele abre o normal, tá?
[00:30 - 00:50] Mas se eu esqueci lá, pessoal, vocês por favor me lembrem, mas não fiquem esperando eu publicar o link, se vocês podem acessar o link por ali, tá gente? Ó, eu vou vir aqui, ele é um registro CNAME, então eu vou achar o CNAME, olha aqui ó, tá aqui o CNAME, ó, eu vou clicar aqui, DNS CNAME LOCAP e eu vou pesquisar, vou pedir para ele vir aqui e pesquisar.
[00:52 - 01:06] Eu lancei esse endereço quando a gente começou a gravar a aula, então a gente tem bastante tempo que está gravando a aula aqui já, já deu tempo de propagar e é sempre bom reforçar, pessoal, no Cloudflare, geralmente é questão de segundos, se não for segundos, são alguns minutos.
[01:06 - 01:24] Se demorar mais do que alguns minutos, tem coisa errada aí. Agora, em qualquer outro provedor, pessoal, não tem como saber. No Godere, no Registro BR, na LocalWeb, no Cepanel, no Hostgator, sei lá o que vocês estão nesses lugares ainda, mas caso vocês usem, vocês vão ter que ficar testando aqui até aparecer.
[01:24 - 01:35] Pode ver que ele achou, ó, ele achou o endereço aqui, ó, DNS Record Published, DNS Record Found. Se ele não achar, ele vai falar que não foi publicado, que não foi encontrado.
[01:36 - 01:44] Você tem que aguardar. Infelizmente, pessoal, não depende de mim, não é um problema com o sistema, não é um problema com o meu stack, não é um problema com o instalador, não tem a ver com o problema do web.
[01:44 - 01:55] É a internet que é assim, pessoal. A gente tem que entender que estamos na internet. Ela funciona do jeito delas, né? Então, a internet vai ter um tempo de propagação e vocês vão ter que aguardar, tá, gente?
[01:55 - 02:02] Se eu pudesse, eu tenho certeza que eu ia lá e ligava o fio para funcionar, mas eu não posso fazer isso, pessoal. Então, tem que esperar, tá bom?
[02:04 - 02:13] Esperou, apareceu aqui, agora sim eu posso vir e lançar o meu stack aqui no Portainer. Então, eu venho aqui, ó, seleciono tudo, Ctrl C.
[02:14 - 02:22] Com a maior calma do mundo, vou vir aqui e vou dar um Ctrl V. Só isso, pessoal. A gente fez isso em todos os stacks que tem agora do curso.
[02:22 - 02:27] E, como regra do curso, né, ó, selecionar o nome do serviço e colocar como nome da stack.
[02:27 - 02:34] Então, vai chamar Evolution 2 o meu serviço, vai chamar Evolution 2 a minha stack. E eu vou dar um deploy.
[02:35 - 02:43] Pessoal, nesse processo de deploy, você vem aqui em Services, você vai ver que ele vai ficar como Preparing aqui, enquanto ele baixa a imagem.
[02:43 - 02:51] Assim que ele baixou a imagem, ele fica como Running. Pode ser, pessoal, que ele dê um Rejected aqui.
[02:51 - 02:58] O Rejected é quando você erra o nome. Então, se eu vier aqui, pô, 2.0.11, ele não existe essa imagem lá.
[02:59 - 03:03] Então, ele fica como Rejected. Ele falou assim, ah, Luiz, não achei, está viajando. Não achei essa imagem aí.
[03:04 - 03:10] Então, enquanto fica como Preparing, significa que está tudo certo. Deu Running. Está tudo mais certo ainda, tá, gente?
[03:11 - 03:16] Eu vou abrir aqui esse Container e eu vou clicar em Logs só para a gente poder ver se está tudo certo aqui mesmo, ó.
[03:16 - 03:20] Tudo certinho. Deixa eu puxar aqui desde o começo para vocês.
[03:20 - 03:25] Para a gente poder reparar alguns pontos aqui que tem que reparar, tá, gente?
[03:25 - 03:28] Trabalho do programador é reparar. Nossa, a gente ganha vida reparando em tudo.
[03:29 - 03:33] Para a minha esposa é uma dor de cabeça, porque a gente repara em tudo mesmo, né?
[03:33 - 03:36] Então, está dirigindo, você repara nos outros. Está no supermercado, você repara alguma coisa.
[03:36 - 03:38] A cabeça do programador, pessoal, é reparar.
[03:38 - 03:40] A gente bate o olho e a gente acha, né?
[03:40 - 03:43] Tudo é um pró e um contra, né?
[03:44 - 03:49] Mas aqui ele se diverte comigo que tem hora que a gente repara em coisas que não é para reparar, né?
[03:50 - 03:53] Então, olha só, pessoal. Comecei lá, rodou o Container.
[03:54 - 03:58] A Evolution, ela vai executar uma pancada de operações para a gente.
[03:58 - 04:00] Uma pancada de operações para a gente.
[04:01 - 04:05] De novo, ela ficou mais complexa, ela ficou maior, então ela faz mais coisas.
[04:05 - 04:10] Então, pode ver, ó. Primeira coisa que ela faz, ela testa o seu banco de dados.
[04:10 - 04:12] Então, ela vem aqui, ó, e testa o seu banco de dados.
[04:13 - 04:17] Se você errou a senha, errou o nome do banco, errou lá o nome do servidor,
[04:17 - 04:20] ele já para aqui, já fica vermelho aqui, tá?
[04:20 - 04:21] Aí ele vem vindo, ó.
[04:22 - 04:24] Carregou as configurações da variável de ambiente.
[04:24 - 04:27] Então, ele preencheu a Envy pelo Docker e carregou.
[04:28 - 04:29] Aí ele vem aqui de novo, ó.
[04:30 - 04:35] O seu banco de dados está neste post-gree, nessa porta,
[04:36 - 04:38] o nome do banco é Evolution no esquema público.
[04:39 - 04:42] Olha lá, aí ele vem aqui e mostra, pessoal, olha que legal que é isso daqui, ó.
[04:42 - 04:44] Banco de dados criado.
[04:45 - 04:47] Porque eu não tinha esse banco, eu não acessei o banco.
[04:47 - 04:50] Você que fez os outros cursos, você viu que eu acessei o banco lá, o terminalzinho,
[04:51 - 04:57] digitei psql, create database nhtn, create database chatroot, typebot.
[04:57 - 04:59] Na Evolution precisa, o Davidson fez isso para a gente.
[05:00 - 05:01] Ele economizou um passo aí.
[05:01 - 05:10] E como eu acabei de criar, e essa versão 2.0.10, ele falou assim, ó, encontrei 31 migrations no banco.
[05:11 - 05:11] O que é isso, pessoal?
[05:11 - 05:16] É assim, o banco de dados, um sistema bem feito, ele é versionado.
[05:17 - 05:23] Então, cada campinho, cada tabela, cada índice, tudo que for criado, tudo que for feito no banco,
[05:24 - 05:25] tem que ter um versionamento.
[05:26 - 05:28] Isso a gente chama de migration, né?
[05:28 - 05:30] Que é esse versionamento que vai dar uma cara para o banco.
[05:31 - 05:38] Então, ali, pode ver que começou com 31, ou seja, desde quando saiu a versão 2.0 até a 2.0.10,
[05:38 - 05:40] já tem 31 modificações que foram feitas no banco.
[05:40 - 05:42] É assim que funciona, e vai ser assim.
[05:42 - 05:44] Cada versão vai vir mais coisa mudando.
[05:44 - 05:47] Ele veio, rodou tudo, normal, pessoal.
[05:47 - 05:53] Instalou uma Evolution, vai vir aqui, ó, e vai vir, ó, não tem nenhuma palavrinha error aqui, tá?
[05:53 - 05:59] Até porque ele colocaria em vermelho se tivesse, porque a Evolution é legal o suficiente para mostrar para a gente as coisas, ó.
[05:59 - 06:02] Todas as migrations foram executadas com sucesso.
[06:03 - 06:05] Significa que criou o banco para mim.
[06:06 - 06:08] Primeiro passo, conectar, conectou.
[06:08 - 06:10] Segundo passo, rodar migration, rodou.
[06:10 - 06:11] Beleza.
[06:12 - 06:16] Ele continua, ó, ele continua vindo aqui, daqui a pouco ele busca uma integraçãozinha, ó, lá, ó.
[06:16 - 06:20] Chamou o Redis aqui, ó, iniciou o Redis Cache para grupo,
[06:21 - 06:22] iniciou o Redis para instância,
[06:23 - 06:24] iniciou o Abails,
[06:24 - 06:26] iniciou o Estádio HI aqui para o Redis, ó.
[06:27 - 06:28] Tudo funcionando, pessoal.
[06:28 - 06:29] Beleza.
[06:29 - 06:33] Foi lá, verificou o AMPQ aqui no caso.
[06:34 - 06:35] Deixa eu sair da tela para vocês verem aqui, ó.
[06:36 - 06:38] Esse AMPQ aqui, por exemplo, ó,
[06:39 - 06:40] ele é o Rebit.
[06:40 - 06:41] Então, ele iniciou o Rebit,
[06:42 - 06:43] tudo certo.
[06:43 - 06:46] Ele veio aqui, ó, e iniciou o S3,
[06:47 - 06:47] tudo certo.
[06:47 - 06:49] Então, as credenciais do meu Mino estão ok,
[06:49 - 06:51] as credenciais do meu Rebit estão ok,
[06:52 - 06:54] as credenciais do meu Redis estão ok,
[06:54 - 06:55] do meu Banco está ok.
[06:55 - 06:58] Pessoal, é fazer, é só rodar e olhar.
[06:59 - 07:00] Se chegou até aqui e deu tudo ok,
[07:00 - 07:04] significa que ele foi devidamente instalado com sucesso.
[07:04 - 07:06] Deu qualquer erro, pessoal.
[07:06 - 07:08] É só você vir nesse mesmo log,
[07:08 - 07:10] a hora que ele der o erro, ele para.
[07:11 - 07:12] O que você faz?
[07:12 - 07:13] Eu, eu,
[07:14 - 07:15] um conselho para vocês,
[07:15 - 07:16] quem sou eu para dar um conselho para alguém,
[07:17 - 07:18] mas um conselho para vocês, pessoal.
[07:20 - 07:20] Analise o log.
[07:21 - 07:22] Antes de perguntar,
[07:23 - 07:23] antes de ir no grupo,
[07:24 - 07:24] antes de ir na comunidade,
[07:25 - 07:26] vem aqui, ó,
[07:26 - 07:27] aqui em cima,
[07:27 - 07:28] Lines,
[07:28 - 07:28] põe mil.
[07:29 - 07:30] Vamos buscar bastante coisa.
[07:31 - 07:32] Dá um Enter.
[07:32 - 07:33] Ele buscou mil, lindo log.
[07:33 - 07:34] Vem aqui, ó,
[07:34 - 07:36] e tire esse auto-refresh,
[07:36 - 07:38] para ele não ficar pôndo lindo no fundo,
[07:38 - 07:39] porque senão ele atrapalha a sua rolagem aqui.
[07:40 - 07:41] E vem lendo, pessoal.
[07:41 - 07:43] Está escrito em inglês aqui as coisas, ó.
[07:43 - 07:44] Então, você vai encontrar,
[07:44 - 07:45] geralmente mais para o final,
[07:45 - 07:47] você vai encontrar qual foi o erro.
[07:48 - 07:49] Se foi aqui, ó,
[07:49 - 07:49] se ele deu um erro,
[07:49 - 07:51] não encontrei a senha do bucket,
[07:51 - 07:52] não encontrei a senha do habit,
[07:53 - 07:54] usuário inválido do banco de dados,
[07:55 - 07:56] seja lá qual for o erro,
[07:56 - 07:57] vai estar escrito aqui.
[07:57 - 07:58] Então, é até bom, pessoal,
[07:58 - 07:59] porque eu brinquei com vocês,
[07:59 - 08:01] que a gente tem o olho treinado,
[08:01 - 08:02] é bom que vocês treinem o olho também.
[08:03 - 08:04] Porque isso aqui, pessoal,
[08:04 - 08:05] é economizar tempo.
[08:05 - 08:07] Até você postar,
[08:07 - 08:08] até você perguntar,
[08:08 - 08:09] até alguém responder,
[08:09 - 08:11] se você tiver essa curiosidade de olhar aqui,
[08:11 - 08:12] você resolve os seus problemas
[08:12 - 08:15] antes desse tempo do terceiro.
[08:15 - 08:16] Até eu ver,
[08:16 - 08:17] até eu responder,
[08:18 - 08:18] você já pode falar,
[08:19 - 08:20] nossa, escreveu ali, ó,
[08:20 - 08:21] que a senha está errada.
[08:21 - 08:23] Putz, errei a senha do post-gree.
[08:23 - 08:25] Vai lá, configura a senha do post-gree
[08:25 - 08:25] e roda de novo.
[08:26 - 08:27] Foi muito mais rápido
[08:27 - 08:28] do que você já parar.
[08:29 - 08:29] Pessoal,
[08:29 - 08:31] um ponto muito importante para vocês.
[08:31 - 08:32] Eu aprendi isso na faculdade
[08:32 - 08:35] e eu sempre fui muito perfeccionista.
[08:36 - 08:36] Sempre fui, né?
[08:36 - 08:38] Hoje eu sou 50% só,
[08:38 - 08:39] mas eu fui muito pior já.
[08:40 - 08:41] O professor meu,
[08:41 - 08:42] o nome dele era Gato,
[08:42 - 08:43] ele era no português,
[08:43 - 08:44] ele falava uma coisa que eu aprendi
[08:44 - 08:45] e eu carreguei para mim.
[08:46 - 08:46] Ele falava assim, ó,
[08:46 - 08:48] o primeiro sistema seu vai ser feio,
[08:48 - 08:50] os botões vão ser azul,
[08:50 - 08:52] os campos do formulário vão ser verde,
[08:52 - 08:53] a gente fazia no desktop na época, né?
[08:54 - 08:55] Talvez vai faltar uma DLL,
[08:56 - 08:57] o seu setup vai ser o setup,
[08:57 - 08:58] o install shield,
[08:59 - 09:00] aquele mais sem vergonha que tem.
[09:01 - 09:02] Você vai ter que ir lá no cliente
[09:02 - 09:04] e copiar uma DLL que vai faltar.
[09:04 - 09:05] É normal acontecer isso daí.
[09:06 - 09:07] No seu quinto,
[09:07 - 09:08] já não pode acontecer isso.
[09:09 - 09:10] Então, eu falo só no primeiro,
[09:11 - 09:11] no segundo,
[09:12 - 09:12] no terceiro,
[09:12 - 09:14] você vai errar, pessoal.
[09:14 - 09:15] A probabilidade é maior contra você
[09:15 - 09:16] do que a favor de você.
[09:17 - 09:18] Mas no quinto,
[09:18 - 09:19] no décimo,
[09:19 - 09:20] já é para errar menos?
[09:21 - 09:22] É o que se espera.
[09:23 - 09:23] Agora,
[09:23 - 09:25] se você já encontra um problema
[09:25 - 09:26] logo na primeira vez que você rodou,
[09:27 - 09:27] e você já para ali,
[09:27 - 09:28] pessoal,
[09:28 - 09:30] você não cresce profissionalmente,
[09:30 - 09:31] você não consegue avançar.
[09:31 - 09:32] Essa é uma área, pessoal,
[09:32 - 09:33] técnica.
[09:33 - 09:34] Isso daqui,
[09:34 - 09:36] por mais que seja um arquivo de texto,
[09:36 - 09:36] um stack,
[09:37 - 09:39] se você for entrar nessa área,
[09:39 - 09:40] você vai ficar ali
[09:40 - 09:42] três, quatro, cinco anos estudando.
[09:42 - 09:44] É uma área super, super, super complexa
[09:44 - 09:45] a parte do DevOps.
[09:45 - 09:47] A gente está aqui na casquinha do ovo dela.
[09:48 - 09:49] E já é um negócio complexo.
[09:50 - 09:51] Já é um negócio muito complexo de fazer.
[09:52 - 09:54] Aqui a gente mastiga, mastiga, mastiga
[09:54 - 09:55] para que vocês possam ter
[09:55 - 09:56] o fino ali,
[09:56 - 09:58] a camada,
[09:58 - 10:00] a abstração máxima de um stack,
[10:00 - 10:01] a abstração máxima de um sistema,
[10:01 - 10:03] desde pegar o servidor
[10:03 - 10:04] e pôr o mesmo nome nos bancos,
[10:05 - 10:06] pôr os mesmos nomes no Hades,
[10:06 - 10:07] pôr os mesmos nomes no Traffic,
[10:08 - 10:09] padronizar tudo,
[10:09 - 10:10] tudo, tudo, tudo, tudo, tudo,
[10:11 - 10:12] para que vocês não tenham
[10:12 - 10:13] nem que se tocar disso.
[10:14 - 10:15] Mas exige, pessoal,
[10:15 - 10:17] uma atenção mínima sua ainda
[10:17 - 10:19] de pelo menos ter a curiosidade
[10:19 - 10:21] de vir aqui e olhar o log.
[10:21 - 10:22] Luiz, olhei o log,
[10:23 - 10:24] não achei nada.
[10:25 - 10:25] Normal, pessoal,
[10:25 - 10:27] você vai ser treinado
[10:27 - 10:29] o primeiro, o segundo, o terceiro.
[10:30 - 10:31] Uma hora você vai conseguir entender
[10:31 - 10:32] isso daqui.
[10:32 - 10:33] Se você nunca ler,
[10:34 - 10:35] essa hora nunca vai chegar.
[10:35 - 10:36] Mas se você começar a ler,
[10:37 - 10:37] você pode ter certeza
[10:37 - 10:38] que essa hora vai chegar
[10:38 - 10:40] e você vai ser plenamente capaz
[10:40 - 10:41] de vir aqui e entender o log.
[10:42 - 10:43] Luiz, olhei, não entendi.
[10:44 - 10:45] Pessoal, eu atendo vocês
[10:45 - 10:46] com o maior prazer,
[10:46 - 10:47] eu e a Sarinha aqui,
[10:47 - 10:48] o pessoal que dá para o meu web,
[10:48 - 10:49] a gente gosta muito,
[10:49 - 10:51] mas é só você vir agora aqui
[10:51 - 10:52] e apertar esse botão,
[10:52 - 10:52] downloads.
[10:52 - 10:54] aí vai lá
[10:54 - 10:57] e abre um tique no suporte
[10:57 - 10:58] que a gente ajuda você.
[10:59 - 11:00] Mas, de novo, pessoal,
[11:01 - 11:01] economiza tempo.
[11:02 - 11:03] Você mesmo vai ser capaz.
[11:04 - 11:05] Não tem muita opção aqui,
[11:05 - 11:05] pessoal,
[11:05 - 11:06] não tem muita coisa
[11:06 - 11:07] que pode dar errado aqui.
[11:08 - 11:08] Geralmente,
[11:08 - 11:09] são as mesmas coisas.
[11:09 - 11:10] E se você tiver essa curiosidade
[11:10 - 11:11] de bater o olho aqui
[11:11 - 11:12] e começar a ler,
[11:13 - 11:14] hum, prisma,
[11:14 - 11:14] o que será que é prisma?
[11:15 - 11:15] Aqui, ó,
[11:15 - 11:16] carregou o prisma.
[11:16 - 11:17] Nossa, então,
[11:17 - 11:17] até aqui, ó,
[11:17 - 11:18] até aqui funcionou.
[11:19 - 11:20] Até aqui ele deu o que deu certo.
[11:20 - 11:21] Ele parou aqui
[11:21 - 11:22] na hora que fala de heads.
[11:22 - 11:23] Então, o problema no heads.
[11:23 - 11:24] Aí ele deu problema ali
[11:24 - 11:26] na hora que fala de S3.
[11:26 - 11:27] Então, o problema é no habit.
[11:27 - 11:28] É no Minion.
[11:29 - 11:30] Você começa a observar, pessoal,
[11:30 - 11:31] vai ser muito melhor para vocês, tá?
[11:31 - 11:33] Então, é uma dica que eu dou para vocês
[11:33 - 11:34] porque a Evolution agora
[11:34 - 11:36] vai precisar que você observe ela.
[11:37 - 11:37] Ela vai precisar
[11:37 - 11:38] que você venha aqui
[11:38 - 11:39] de tempos em tempos
[11:39 - 11:40] nesse cara aqui, ó,
[11:40 - 11:41] uma vez por semana,
[11:41 - 11:42] duas vezes por semana
[11:42 - 11:44] e dê uma brincadinha aqui
[11:44 - 11:44] e fica,
[11:44 - 11:45] nossa, cara,
[11:45 - 11:46] que será que é esse lock
[11:46 - 11:47] que apareceu aqui?
[11:48 - 11:49] Não faço a menor ideia.
[11:49 - 11:50] E vamos ter que correr atrás.
[11:51 - 11:51] Aqui na Promovive
[11:51 - 11:53] tem um curso de segundo cérebro
[11:53 - 11:54] para você poder organizar
[11:54 - 11:55] essas informações também sua
[11:55 - 11:57] para que você consiga fazer
[11:57 - 12:00] essa gestão do conhecimento
[12:00 - 12:01] das informações
[12:01 - 12:02] porque é você, pessoal.
[12:02 - 12:03] Isso aqui é com você.
[12:03 - 12:04] A gente está aqui,
[12:04 - 12:04] a gente ajuda,
[12:04 - 12:06] mas você vai ter que resolver
[12:06 - 12:07] os seus problemas aí.
[12:07 - 12:08] E é muito importante
[12:08 - 12:10] que você consiga resolver
[12:10 - 12:11] os seus problemas
[12:11 - 12:12] para que você possa avançar,
[12:13 - 12:14] para que você não fique dependente
[12:14 - 12:16] de ninguém dar o passo por você, né?
[12:16 - 12:17] Você é capaz
[12:17 - 12:19] de dar os seus passos aí, né?
[12:19 - 12:20] Então, é legal, pessoal.
[12:20 - 12:21] Evolution, de novo,
[12:21 - 12:23] vai exigir disso.
[12:23 - 12:24] Não é difícil.
[12:24 - 12:24] Você tem uma coisa
[12:24 - 12:25] que não é difícil.
[12:25 - 12:26] Só que tem que ter atenção.
[12:27 - 12:28] Tem que parar, respirar.
[12:29 - 12:30] Pega um copinho de café, pessoal.
[12:30 - 12:30] Copinho de café
[12:30 - 12:31] está sempre comigo aqui, ó.
[12:31 - 12:32] Vocês sempre vão ver
[12:32 - 12:33] um copinho branco,
[12:33 - 12:33] um amarelo,
[12:33 - 12:34] um vermelho.
[12:34 - 12:36] São os meus copos de café.
[12:36 - 12:37] Porque eu fico aqui, ó.
[12:37 - 12:38] O meu dia é isso, cara.
[12:38 - 12:39] Eu fico olhando isso aqui, ó.
[12:39 - 12:40] Eu fico olhando, olhando, olhando.
[12:40 - 12:42] Nossa, o que será que é isso daqui?
[12:42 - 12:45] Então, vocês vão ter que ter essa mania também.
[12:46 - 12:47] Porque cada vez mais,
[12:47 - 12:48] quando for o DeFi,
[12:48 - 12:49] o DeFi é mais complexo que a Evolution ainda
[12:49 - 12:51] para poder manter.
[12:51 - 12:52] É um sistema maravilhoso.
[12:52 - 12:53] Mas vocês vão ver.
[12:53 - 12:55] O NATN cada vez mais
[12:55 - 12:56] ficando mais complexo também.
[12:56 - 12:57] Então, vocês vão ter que ter
[12:57 - 12:59] essa habilidade, pessoal.
[12:59 - 13:00] Vão ter que ter esse feeling
[13:00 - 13:01] de olhar log,
[13:01 - 13:03] de observar log,
[13:03 - 13:04] de pôr no GPT,
[13:04 - 13:05] de ir na comunidade.
[13:06 - 13:07] Mas a dica que eu dou para vocês, pessoal,
[13:07 - 13:08] antes de ir na comunidade
[13:08 - 13:09] e, principalmente,
[13:10 - 13:11] antes de ir no GPT,
[13:12 - 13:13] tenta você entender.
[13:13 - 13:14] Tenta ler e ver
[13:14 - 13:15] se ali está,
[13:15 - 13:16] o que está escrito
[13:16 - 13:18] para você aprender isso.
[13:18 - 13:19] É uma coisa para você, tá?
[13:20 - 13:20] Vamos,
[13:20 - 13:22] o atalho tem que ser a última opção.
[13:22 - 13:23] Você aprender,
[13:23 - 13:24] você passar por aquilo ali,
[13:24 - 13:25] você absorver que,
[13:26 - 13:27] nossa, eu tenho que preencher a senha
[13:27 - 13:28] com cuidado,
[13:28 - 13:29] eu tenho que copiar e colar com cuidado,
[13:29 - 13:31] eu tenho que verificar as portas,
[13:31 - 13:32] eu tenho que verificar tudo.
[13:32 - 13:34] Isso aí vai ser muito melhor para você
[13:34 - 13:35] do que você só copiar e colar ali
[13:35 - 13:39] e qualquer lombada na sua frente,
[13:39 - 13:40] você já para o carro,
[13:40 - 13:40] já desce do carro,
[13:40 - 13:41] já não quer mais dirigir o carro.
[13:42 - 13:43] Não é assim que a vida funciona, tá, gente?
[13:43 - 13:43] Então,
[13:44 - 13:45] é uma dica que eu dou para vocês,
[13:45 - 13:49] para que vocês possam crescer, né?
[13:49 - 13:50] Porque eu gosto de ver vocês
[13:50 - 13:52] não precisando de mim.
[13:52 - 13:53] Quanto mais gente,
[13:53 - 13:54] quanto menos gente precisa de mim,
[13:54 - 13:55] mais feliz eu fico,
[13:56 - 13:57] porque a minha missão é essa,
[13:57 - 14:00] que vocês consigam tocar a vida de vocês.
[14:00 - 14:01] Assim como ao longo do tempo,
[14:02 - 14:03] eu fui precisando de menos pessoas,
[14:03 - 14:04] eu consegui guiar a minha vida
[14:04 - 14:05] mais sozinho.
[14:06 - 14:07] Eu acho que é um caminho bom para vocês também
[14:07 - 14:08] nesse sentido aí, tá?

---

## 📄 Transcrição Integral Contínua

E aí pessoal, eu vou então rodar a minha Evolution. Antes de vir aqui na prática e rodar ela no servidor, eu vou fazer aquele teste que eu fiz com vocês nos outros cursos, né? O meu endereço da Evolution aqui é WSAPI, certo? Então eu vou acessar aqui o MX2Box. Nesse MX2Box, pessoal, pessoal, às vezes eu falo para vocês, ó gente, eu vou pôr o link aqui, se eu esquecer de pôr o link, vocês me cobram, mas vocês podem olhar no navegador aqui o link, ó, mxtubox.com e digitar também, ele abre o normal, tá?
Mas se eu esqueci lá, pessoal, vocês por favor me lembrem, mas não fiquem esperando eu publicar o link, se vocês podem acessar o link por ali, tá gente? Ó, eu vou vir aqui, ele é um registro CNAME, então eu vou achar o CNAME, olha aqui ó, tá aqui o CNAME, ó, eu vou clicar aqui, DNS CNAME LOCAP e eu vou pesquisar, vou pedir para ele vir aqui e pesquisar.
Eu lancei esse endereço quando a gente começou a gravar a aula, então a gente tem bastante tempo que está gravando a aula aqui já, já deu tempo de propagar e é sempre bom reforçar, pessoal, no Cloudflare, geralmente é questão de segundos, se não for segundos, são alguns minutos.
Se demorar mais do que alguns minutos, tem coisa errada aí. Agora, em qualquer outro provedor, pessoal, não tem como saber. No Godere, no Registro BR, na LocalWeb, no Cepanel, no Hostgator, sei lá o que vocês estão nesses lugares ainda, mas caso vocês usem, vocês vão ter que ficar testando aqui até aparecer.
Pode ver que ele achou, ó, ele achou o endereço aqui, ó, DNS Record Published, DNS Record Found. Se ele não achar, ele vai falar que não foi publicado, que não foi encontrado.
Você tem que aguardar. Infelizmente, pessoal, não depende de mim, não é um problema com o sistema, não é um problema com o meu stack, não é um problema com o instalador, não tem a ver com o problema do web.
É a internet que é assim, pessoal. A gente tem que entender que estamos na internet. Ela funciona do jeito delas, né? Então, a internet vai ter um tempo de propagação e vocês vão ter que aguardar, tá, gente?
Se eu pudesse, eu tenho certeza que eu ia lá e ligava o fio para funcionar, mas eu não posso fazer isso, pessoal. Então, tem que esperar, tá bom?
Esperou, apareceu aqui, agora sim eu posso vir e lançar o meu stack aqui no Portainer. Então, eu venho aqui, ó, seleciono tudo, Ctrl C.
Com a maior calma do mundo, vou vir aqui e vou dar um Ctrl V. Só isso, pessoal. A gente fez isso em todos os stacks que tem agora do curso.
E, como regra do curso, né, ó, selecionar o nome do serviço e colocar como nome da stack.
Então, vai chamar Evolution 2 o meu serviço, vai chamar Evolution 2 a minha stack. E eu vou dar um deploy.
Pessoal, nesse processo de deploy, você vem aqui em Services, você vai ver que ele vai ficar como Preparing aqui, enquanto ele baixa a imagem.
Assim que ele baixou a imagem, ele fica como Running. Pode ser, pessoal, que ele dê um Rejected aqui.
O Rejected é quando você erra o nome. Então, se eu vier aqui, pô, 2.0.11, ele não existe essa imagem lá.
Então, ele fica como Rejected. Ele falou assim, ah, Luiz, não achei, está viajando. Não achei essa imagem aí.
Então, enquanto fica como Preparing, significa que está tudo certo. Deu Running. Está tudo mais certo ainda, tá, gente?
Eu vou abrir aqui esse Container e eu vou clicar em Logs só para a gente poder ver se está tudo certo aqui mesmo, ó.
Tudo certinho. Deixa eu puxar aqui desde o começo para vocês.
Para a gente poder reparar alguns pontos aqui que tem que reparar, tá, gente?
Trabalho do programador é reparar. Nossa, a gente ganha vida reparando em tudo.
Para a minha esposa é uma dor de cabeça, porque a gente repara em tudo mesmo, né?
Então, está dirigindo, você repara nos outros. Está no supermercado, você repara alguma coisa.
A cabeça do programador, pessoal, é reparar.
A gente bate o olho e a gente acha, né?
Tudo é um pró e um contra, né?
Mas aqui ele se diverte comigo que tem hora que a gente repara em coisas que não é para reparar, né?
Então, olha só, pessoal. Comecei lá, rodou o Container.
A Evolution, ela vai executar uma pancada de operações para a gente.
Uma pancada de operações para a gente.
De novo, ela ficou mais complexa, ela ficou maior, então ela faz mais coisas.
Então, pode ver, ó. Primeira coisa que ela faz, ela testa o seu banco de dados.
Então, ela vem aqui, ó, e testa o seu banco de dados.
Se você errou a senha, errou o nome do banco, errou lá o nome do servidor,
ele já para aqui, já fica vermelho aqui, tá?
Aí ele vem vindo, ó.
Carregou as configurações da variável de ambiente.
Então, ele preencheu a Envy pelo Docker e carregou.
Aí ele vem aqui de novo, ó.
O seu banco de dados está neste post-gree, nessa porta,
o nome do banco é Evolution no esquema público.
Olha lá, aí ele vem aqui e mostra, pessoal, olha que legal que é isso daqui, ó.
Banco de dados criado.
Porque eu não tinha esse banco, eu não acessei o banco.
Você que fez os outros cursos, você viu que eu acessei o banco lá, o terminalzinho,
digitei psql, create database nhtn, create database chatroot, typebot.
Na Evolution precisa, o Davidson fez isso para a gente.
Ele economizou um passo aí.
E como eu acabei de criar, e essa versão 2.0.10, ele falou assim, ó, encontrei 31 migrations no banco.
O que é isso, pessoal?
É assim, o banco de dados, um sistema bem feito, ele é versionado.
Então, cada campinho, cada tabela, cada índice, tudo que for criado, tudo que for feito no banco,
tem que ter um versionamento.
Isso a gente chama de migration, né?
Que é esse versionamento que vai dar uma cara para o banco.
Então, ali, pode ver que começou com 31, ou seja, desde quando saiu a versão 2.0 até a 2.0.10,
já tem 31 modificações que foram feitas no banco.
É assim que funciona, e vai ser assim.
Cada versão vai vir mais coisa mudando.
Ele veio, rodou tudo, normal, pessoal.
Instalou uma Evolution, vai vir aqui, ó, e vai vir, ó, não tem nenhuma palavrinha error aqui, tá?
Até porque ele colocaria em vermelho se tivesse, porque a Evolution é legal o suficiente para mostrar para a gente as coisas, ó.
Todas as migrations foram executadas com sucesso.
Significa que criou o banco para mim.
Primeiro passo, conectar, conectou.
Segundo passo, rodar migration, rodou.
Beleza.
Ele continua, ó, ele continua vindo aqui, daqui a pouco ele busca uma integraçãozinha, ó, lá, ó.
Chamou o Redis aqui, ó, iniciou o Redis Cache para grupo,
iniciou o Redis para instância,
iniciou o Abails,
iniciou o Estádio HI aqui para o Redis, ó.
Tudo funcionando, pessoal.
Beleza.
Foi lá, verificou o AMPQ aqui no caso.
Deixa eu sair da tela para vocês verem aqui, ó.
Esse AMPQ aqui, por exemplo, ó,
ele é o Rebit.
Então, ele iniciou o Rebit,
tudo certo.
Ele veio aqui, ó, e iniciou o S3,
tudo certo.
Então, as credenciais do meu Mino estão ok,
as credenciais do meu Rebit estão ok,
as credenciais do meu Redis estão ok,
do meu Banco está ok.
Pessoal, é fazer, é só rodar e olhar.
Se chegou até aqui e deu tudo ok,
significa que ele foi devidamente instalado com sucesso.
Deu qualquer erro, pessoal.
É só você vir nesse mesmo log,
a hora que ele der o erro, ele para.
O que você faz?
Eu, eu,
um conselho para vocês,
quem sou eu para dar um conselho para alguém,
mas um conselho para vocês, pessoal.
Analise o log.
Antes de perguntar,
antes de ir no grupo,
antes de ir na comunidade,
vem aqui, ó,
aqui em cima,
Lines,
põe mil.
Vamos buscar bastante coisa.
Dá um Enter.
Ele buscou mil, lindo log.
Vem aqui, ó,
e tire esse auto-refresh,
para ele não ficar pôndo lindo no fundo,
porque senão ele atrapalha a sua rolagem aqui.
E vem lendo, pessoal.
Está escrito em inglês aqui as coisas, ó.
Então, você vai encontrar,
geralmente mais para o final,
você vai encontrar qual foi o erro.
Se foi aqui, ó,
se ele deu um erro,
não encontrei a senha do bucket,
não encontrei a senha do habit,
usuário inválido do banco de dados,
seja lá qual for o erro,
vai estar escrito aqui.
Então, é até bom, pessoal,
porque eu brinquei com vocês,
que a gente tem o olho treinado,
é bom que vocês treinem o olho também.
Porque isso aqui, pessoal,
é economizar tempo.
Até você postar,
até você perguntar,
até alguém responder,
se você tiver essa curiosidade de olhar aqui,
você resolve os seus problemas
antes desse tempo do terceiro.
Até eu ver,
até eu responder,
você já pode falar,
nossa, escreveu ali, ó,
que a senha está errada.
Putz, errei a senha do post-gree.
Vai lá, configura a senha do post-gree
e roda de novo.
Foi muito mais rápido
do que você já parar.
Pessoal,
um ponto muito importante para vocês.
Eu aprendi isso na faculdade
e eu sempre fui muito perfeccionista.
Sempre fui, né?
Hoje eu sou 50% só,
mas eu fui muito pior já.
O professor meu,
o nome dele era Gato,
ele era no português,
ele falava uma coisa que eu aprendi
e eu carreguei para mim.
Ele falava assim, ó,
o primeiro sistema seu vai ser feio,
os botões vão ser azul,
os campos do formulário vão ser verde,
a gente fazia no desktop na época, né?
Talvez vai faltar uma DLL,
o seu setup vai ser o setup,
o install shield,
aquele mais sem vergonha que tem.
Você vai ter que ir lá no cliente
e copiar uma DLL que vai faltar.
É normal acontecer isso daí.
No seu quinto,
já não pode acontecer isso.
Então, eu falo só no primeiro,
no segundo,
no terceiro,
você vai errar, pessoal.
A probabilidade é maior contra você
do que a favor de você.
Mas no quinto,
no décimo,
já é para errar menos?
É o que se espera.
Agora,
se você já encontra um problema
logo na primeira vez que você rodou,
e você já para ali,
pessoal,
você não cresce profissionalmente,
você não consegue avançar.
Essa é uma área, pessoal,
técnica.
Isso daqui,
por mais que seja um arquivo de texto,
um stack,
se você for entrar nessa área,
você vai ficar ali
três, quatro, cinco anos estudando.
É uma área super, super, super complexa
a parte do DevOps.
A gente está aqui na casquinha do ovo dela.
E já é um negócio complexo.
Já é um negócio muito complexo de fazer.
Aqui a gente mastiga, mastiga, mastiga
para que vocês possam ter
o fino ali,
a camada,
a abstração máxima de um stack,
a abstração máxima de um sistema,
desde pegar o servidor
e pôr o mesmo nome nos bancos,
pôr os mesmos nomes no Hades,
pôr os mesmos nomes no Traffic,
padronizar tudo,
tudo, tudo, tudo, tudo, tudo,
para que vocês não tenham
nem que se tocar disso.
Mas exige, pessoal,
uma atenção mínima sua ainda
de pelo menos ter a curiosidade
de vir aqui e olhar o log.
Luiz, olhei o log,
não achei nada.
Normal, pessoal,
você vai ser treinado
o primeiro, o segundo, o terceiro.
Uma hora você vai conseguir entender
isso daqui.
Se você nunca ler,
essa hora nunca vai chegar.
Mas se você começar a ler,
você pode ter certeza
que essa hora vai chegar
e você vai ser plenamente capaz
de vir aqui e entender o log.
Luiz, olhei, não entendi.
Pessoal, eu atendo vocês
com o maior prazer,
eu e a Sarinha aqui,
o pessoal que dá para o meu web,
a gente gosta muito,
mas é só você vir agora aqui
e apertar esse botão,
downloads.
aí vai lá
e abre um tique no suporte
que a gente ajuda você.
Mas, de novo, pessoal,
economiza tempo.
Você mesmo vai ser capaz.
Não tem muita opção aqui,
pessoal,
não tem muita coisa
que pode dar errado aqui.
Geralmente,
são as mesmas coisas.
E se você tiver essa curiosidade
de bater o olho aqui
e começar a ler,
hum, prisma,
o que será que é prisma?
Aqui, ó,
carregou o prisma.
Nossa, então,
até aqui, ó,
até aqui funcionou.
Até aqui ele deu o que deu certo.
Ele parou aqui
na hora que fala de heads.
Então, o problema no heads.
Aí ele deu problema ali
na hora que fala de S3.
Então, o problema é no habit.
É no Minion.
Você começa a observar, pessoal,
vai ser muito melhor para vocês, tá?
Então, é uma dica que eu dou para vocês
porque a Evolution agora
vai precisar que você observe ela.
Ela vai precisar
que você venha aqui
de tempos em tempos
nesse cara aqui, ó,
uma vez por semana,
duas vezes por semana
e dê uma brincadinha aqui
e fica,
nossa, cara,
que será que é esse lock
que apareceu aqui?
Não faço a menor ideia.
E vamos ter que correr atrás.
Aqui na Promovive
tem um curso de segundo cérebro
para você poder organizar
essas informações também sua
para que você consiga fazer
essa gestão do conhecimento
das informações
porque é você, pessoal.
Isso aqui é com você.
A gente está aqui,
a gente ajuda,
mas você vai ter que resolver
os seus problemas aí.
E é muito importante
que você consiga resolver
os seus problemas
para que você possa avançar,
para que você não fique dependente
de ninguém dar o passo por você, né?
Você é capaz
de dar os seus passos aí, né?
Então, é legal, pessoal.
Evolution, de novo,
vai exigir disso.
Não é difícil.
Você tem uma coisa
que não é difícil.
Só que tem que ter atenção.
Tem que parar, respirar.
Pega um copinho de café, pessoal.
Copinho de café
está sempre comigo aqui, ó.
Vocês sempre vão ver
um copinho branco,
um amarelo,
um vermelho.
São os meus copos de café.
Porque eu fico aqui, ó.
O meu dia é isso, cara.
Eu fico olhando isso aqui, ó.
Eu fico olhando, olhando, olhando.
Nossa, o que será que é isso daqui?
Então, vocês vão ter que ter essa mania também.
Porque cada vez mais,
quando for o DeFi,
o DeFi é mais complexo que a Evolution ainda
para poder manter.
É um sistema maravilhoso.
Mas vocês vão ver.
O NATN cada vez mais
ficando mais complexo também.
Então, vocês vão ter que ter
essa habilidade, pessoal.
Vão ter que ter esse feeling
de olhar log,
de observar log,
de pôr no GPT,
de ir na comunidade.
Mas a dica que eu dou para vocês, pessoal,
antes de ir na comunidade
e, principalmente,
antes de ir no GPT,
tenta você entender.
Tenta ler e ver
se ali está,
o que está escrito
para você aprender isso.
É uma coisa para você, tá?
Vamos,
o atalho tem que ser a última opção.
Você aprender,
você passar por aquilo ali,
você absorver que,
nossa, eu tenho que preencher a senha
com cuidado,
eu tenho que copiar e colar com cuidado,
eu tenho que verificar as portas,
eu tenho que verificar tudo.
Isso aí vai ser muito melhor para você
do que você só copiar e colar ali
e qualquer lombada na sua frente,
você já para o carro,
já desce do carro,
já não quer mais dirigir o carro.
Não é assim que a vida funciona, tá, gente?
Então,
é uma dica que eu dou para vocês,
para que vocês possam crescer, né?
Porque eu gosto de ver vocês
não precisando de mim.
Quanto mais gente,
quanto menos gente precisa de mim,
mais feliz eu fico,
porque a minha missão é essa,
que vocês consigam tocar a vida de vocês.
Assim como ao longo do tempo,
eu fui precisando de menos pessoas,
eu consegui guiar a minha vida
mais sozinho.
Eu acho que é um caminho bom para vocês também
nesse sentido aí, tá?
