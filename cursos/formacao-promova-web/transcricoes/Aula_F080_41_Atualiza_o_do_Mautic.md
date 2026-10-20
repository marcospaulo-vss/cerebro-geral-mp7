---
tipo: transcricao-aula
curso: Formação - Promova Web
especialista: Luiz Eduardo Oliveira Fonseca (Promovaweb)
modulo: "02. Setup das Aplicações"
submodulo: "4. Mautic"
tag: "#F080"
message_id: 82
tamanho_mb: 80.46
atualizado: 2026-10-19
---

# #F080 41. Atualização do Mautic

- **Curso:** [[cursos/formacao-promova-web/CURSO|Formação - Promova Web (Luiz Eduardo Fonseca)]]
- **Módulo:** `02. Setup das Aplicações` | **Submódulo:** `4. Mautic`
- **Tamanho do Arquivo Original:** `80.46 MB`
- **Cérebro de Referência:** [[cerebros_referencias/Luiz_Eduardo_Promovaweb/PERFIL_E_FRAMEWORKS|Dossiê Promovaweb]]
- **Voltar ao Índice:** [[cursos/formacao-promova-web/00_INDICE_FORMACAO_PROMOVA_WEB|Índice de Aulas]]

---

## ⏱️ Transcrição Detalhada com Carimbos de Tempo

[00:00 - 00:08] Pessoal, e aqui a gente chega num ponto importante que eu quero que vocês prestem primeiro bastante atenção antes de ir lá e executar, tá bom?
[00:08 - 00:23] O Mautic, pessoal, ele por mais que ele exiba esse ícone aqui em cima e mostra que tem uma versão 4.4.12 disponível e que eu posso clicar aqui e atualizar agora, jamais façam isso.
[00:23 - 00:34] Não é, pessoal, um defeito no Maltic, é que existe uma circunstância ali que eu quero que vocês entendam ela para entender por que não pode apertar esse botão aqui.
[00:34 - 00:48] Um update de um sistema envolve duas etapas, atualizar os arquivos com a versão nova do sistema e também atualizar o banco de dados com um esquema novo, ou seja, algum campo que criou, algum índice que criou.
[00:49 - 00:58] Atualizar os arquivos, pessoal, é uma operação que demora segundos, as máquinas hoje são super rápidas, os HDs, o SSD, NVMe, é tudo super rápido.
[00:58 - 01:02] O problema é quando chega na parte do banco, porque o que acontece?
[01:03 - 01:08] Se eu for agora aqui, nesse Maltic zerado e apertar esse botão, ele vai funcionar, vai atualizar, pessoal.
[01:09 - 01:14] Um Maltic pequenininho ali, vai com menos de mil contatos, também talvez atualize.
[01:14 - 01:24] O problema, pessoal, está no seguinte, vamos supor que na Migration eles vão criar um índice, e vou ter um tabelinho lá com 15 mil registros.
[01:25 - 01:36] Pode ser, pessoal, que demore mais do que 30 segundos para poder executar isso aí, ou até menos, assim, 20 segundos, 15 segundos.
[01:36 - 01:39] Só que o Maltic vai executar várias ações.
[01:40 - 01:47] Então, vamos supor que eu tenho 10 índices para ser criado, um campo para ser criado, ou um índice para ser removido.
[01:47 - 01:55] O tempo total da operação, somando tudo, pode ser maior do que o timeout do meu servidor web.
[01:56 - 02:01] E quando eu aperto esse botão aqui, quem está rodando o comando para mim é o meu servidor web.
[02:02 - 02:05] O meu servidor web, ele tem no máximo um minuto de execução.
[02:06 - 02:08] É um padrão do Apache, é um padrão que a gente usa no Maltic também.
[02:09 - 02:14] Então, qualquer coisa que demore mais do que um minuto, o servidor web vai cortar.
[02:15 - 02:17] E aonde está o problema e aonde quebra o Maltic?
[02:18 - 02:21] Eu apertei esse botão no Malticzinho, que já tem algumas informações aqui.
[02:21 - 02:24] Ele foi lá, copiou o arquivo, rapidinho.
[02:24 - 02:27] Aí ele vem criando o índice, você fala, ai meu Deus do céu.
[02:28 - 02:32] Ele vai, então assim, ele já gastou 10 segundos para baixar o arquivo.
[02:32 - 02:34] Então, agora eu tenho 50 segundos ainda.
[02:35 - 02:37] Aí ele vai criar o índice, fica lá 30 segundos.
[02:38 - 02:40] Então, agora eu tenho 20 segundos restante.
[02:40 - 02:43] Aí ele vai criar um segundo índice, deu 30 segundos.
[02:43 - 02:45] Já matou a execução.
[02:45 - 02:48] Ele não terminou de fazer a atualização.
[02:48 - 02:50] O meu servidor web já matou a execução.
[02:51 - 02:54] E o meu Maltic ficou meio pé na uma versão, meio pé na outra.
[02:54 - 03:01] Então, pessoal, ao longo do tempo, é um dos motivos do Maltic 5 também não ter isso daí, né?
[03:01 - 03:03] Vários motivos, mas um é esse.
[03:04 - 03:06] A tendência é que o seu banco cresça.
[03:07 - 03:14] E aí, pessoal, com certeza vai demorar às vezes mais de um minuto para rolar uma atualização do Maltic.
[03:14 - 03:16] E aí que está o problema.
[03:16 - 03:22] Acontece, pessoal, e é comum acontecer ao longo dessa versão 4, só foram vários releases na versão 4,
[03:23 - 03:26] de não ter migration, não ter uma mudança no banco de dados.
[03:27 - 03:32] Então, ali sim, você podia vir no update, rodava, baixava o arquivo e, nossa, está rodando.
[03:32 - 03:34] Deu certo o update pela tela.
[03:34 - 03:40] Só que, pessoal, a não ser que você vá lá, acompanhe, olhe o código, para saber que versão tem, que versão não tem,
[03:40 - 03:43] a regra geral é jamais aperte esse botão aqui.
[03:44 - 03:48] Porque eu não sei o desempenho da sua máquina, eu não sei o tamanho do seu banco de dados,
[03:49 - 03:53] eu não sei quantos contatos tem, eu não sei o tempo que demora para criar ou apagar um índice.
[03:53 - 03:56] Eu sei, pessoal, que um minuto é pouco tempo.
[03:57 - 04:03] Então, a recomendação é, jamais aperte esse botão aqui, porque você tem uma grande chance de dar errado.
[04:03 - 04:05] Tem uma grande chance dele não concluir a operação.
[04:06 - 04:09] Então, sendo assim, pessoal, é só vir no console do Maltic,
[04:10 - 04:11] eu vou vir aqui no meu Portainer,
[04:12 - 04:14] eu vou clicar aqui no container do Maltic,
[04:14 - 04:15] Console,
[04:16 - 04:17] Connect,
[04:17 - 04:20] e eu vou cair aqui, eu estou na raiz do Maltic.
[04:21 - 04:23] Lembra no volume, que a gente configurou aqui,
[04:23 - 04:25] e eu falei, ó, meu volume é esse cara aqui, ó,
[04:25 - 04:27] cadê o meu volume aqui embaixo, aqui em cima?
[04:28 - 04:28] Olha lá,
[04:28 - 04:31] barravar www.html.
[04:31 - 04:33] Pode ver que no container, ó,
[04:33 - 04:34] eu estou nessa mesma pasta, ó,
[04:35 - 04:37] barravar www.html.
[04:37 - 04:39] Se eu dar um ls aqui, pessoal,
[04:39 - 04:40] eu estou na pasta do Maltic, ó,
[04:40 - 04:42] aqui estão todos os arquivos PHP do Maltic,
[04:43 - 04:44] PHP, CSS, JavaScript,
[04:45 - 04:46] está todinho aqui, tá bom?
[04:46 - 04:48] Então, meu Maltic está prontinho aqui.
[04:49 - 04:51] Aí, pessoal, eu vou vir aqui e vou fazer o seguinte, ó,
[04:52 - 04:54] o Maltic, para ajudar a gente,
[04:55 - 04:56] é, ele roda em PHP,
[04:56 - 04:57] ele usa o Apache,
[04:58 - 05:01] o Apache, ele é sensível à permissão de arquivo.
[05:02 - 05:03] Então, olha que legal isso aqui, pessoal,
[05:03 - 05:05] se eu rodar um ls-all,
[05:06 - 05:07] eu vou cair aqui, ó,
[05:08 - 05:10] ele vai listar os arquivos,
[05:10 - 05:12] e vai mostrar quem que é o dono desse arquivo.
[05:13 - 05:13] Pode ver, pessoal,
[05:13 - 05:15] que todos os arquivos que estão aqui, ó,
[05:15 - 05:16] nessa pasta do Maltic,
[05:16 - 05:17] quem que é o dono dele?
[05:17 - 05:18] É o usuário
[05:18 - 05:21] www-data.
[05:22 - 05:22] Então,
[05:23 - 05:24] tudo que eu for rodar no meu Maltic,
[05:25 - 05:27] eu não posso rodar como root.
[05:27 - 05:28] Se eu vier agora aqui rodar um comando,
[05:29 - 05:30] olha quem que está rodando o comando aqui, ó,
[05:31 - 05:32] é o root.
[05:32 - 05:33] Eu não quero isso,
[05:34 - 05:35] eu não quero que seja o root
[05:35 - 05:37] que esteja rodando o meu comando.
[05:37 - 05:39] Eu preciso que seja esse cara aqui.
[05:40 - 05:40] Porque, pessoal,
[05:40 - 05:42] no universo do Maltic,
[05:42 - 05:44] vai ter a famosa quebra de cache,
[05:45 - 05:47] vai ter o famoso item que quebrou ali
[05:47 - 05:48] porque não tem permissão.
[05:49 - 05:50] Então, vocês vão vir aqui
[05:50 - 05:51] e vão fazer o seguinte, ó,
[05:51 - 05:54] sudo menos u,
[05:55 - 05:57] eu vou rodar um comando, tá,
[05:57 - 05:58] como sudo,
[05:58 - 05:59] ou seja,
[05:59 - 06:00] como dono do sistema.
[06:01 - 06:02] Só que esse menos u,
[06:02 - 06:03] eu vou informar,
[06:03 - 06:03] olha,
[06:03 - 06:04] como eu sou o dono,
[06:05 - 06:06] eu posso rodar comandos
[06:06 - 06:08] em nome de outro usuário.
[06:08 - 06:09] Então, eu vou enganar o Linux.
[06:10 - 06:11] Eu sou o root,
[06:11 - 06:12] eu falo assim, ó,
[06:12 - 06:13] vai lá e faz,
[06:13 - 06:14] mas faz como
[06:14 - 06:16] www.data.
[06:18 - 06:19] Então, eu vim aqui, pessoal,
[06:19 - 06:20] eu como root,
[06:20 - 06:21] eu como dono,
[06:21 - 06:22] eu vim aqui e falo assim, ó,
[06:22 - 06:23] eu vou rodar um comando,
[06:23 - 06:24] mas eu não quero que você rode
[06:24 - 06:25] esse comando como root.
[06:26 - 06:27] Eu quero que você rode esse comando
[06:27 - 06:29] como www.data.
[06:29 - 06:30] Aí, pessoal,
[06:30 - 06:31] eu não vou quebrar o cache do Maltic,
[06:31 - 06:33] eu não vou modificar as permissões dele,
[06:34 - 06:35] não vou fazer nada disso.
[06:35 - 06:36] Então, eu vou poder vir aqui
[06:36 - 06:37] e rodar, ó,
[06:37 - 06:37] php,
[06:38 - 06:39] bin,
[06:39 - 06:40] barra console.
[06:41 - 06:42] Eu vou deixar na aula
[06:42 - 06:42] para vocês aqui, tá,
[06:42 - 06:44] a descrição dos comandinhos
[06:44 - 06:45] para vocês poderem rodar ele,
[06:45 - 06:45] tá bom?
[06:46 - 06:46] M,
[06:47 - 06:47] dois pontos,
[06:48 - 06:48] E,
[06:48 - 06:49] U,
[06:49 - 06:49] dois pontos,
[06:50 - 06:50] F.
[06:51 - 06:52] Esse comando,
[06:52 - 06:52] pessoal,
[06:52 - 06:53] é o
[06:53 - 06:53] Maltic,
[06:53 - 06:54] update,
[06:54 - 06:54] update,
[06:54 - 06:55] find.
[06:55 - 06:56] Se você vem aqui, ó,
[06:56 - 06:57] e roda um menos H,
[06:58 - 06:58] por exemplo,
[06:59 - 07:00] ele mostra todos os comandos
[07:00 - 07:01] para você,
[07:01 - 07:02] todos os comandos disponíveis
[07:02 - 07:02] no Maltic.
[07:03 - 07:04] Eu posso vir aqui, pessoal,
[07:05 - 07:06] aqui, ó,
[07:06 - 07:07] só rodar sem o menos H,
[07:07 - 07:07] tá, gente?
[07:07 - 07:08] Só rodar só o Maltic,
[07:08 - 07:09] bin,
[07:09 - 07:10] barra console.
[07:10 - 07:11] Eu vou ter aqui, ó,
[07:11 - 07:11] Maltic,
[07:11 - 07:12] update,
[07:12 - 07:13] find.
[07:13 - 07:13] Ó,
[07:14 - 07:17] ele busca uma atualização do Maltic.
[07:17 - 07:18] Eu vou ter o Maltic,
[07:18 - 07:19] update,
[07:19 - 07:20] apply.
[07:20 - 07:23] Ele atualiza efetivamente o Maltic.
[07:23 - 07:25] Só que eu sou preguiçoso.
[07:26 - 07:28] Se você digitar só a primeira letra,
[07:28 - 07:29] já é o suficiente.
[07:29 - 07:30] Então, eu não preciso escrever
[07:30 - 07:31] Maltic,
[07:31 - 07:31] update,
[07:31 - 07:32] apply.
[07:32 - 07:32] M,
[07:33 - 07:33] 2.U,
[07:33 - 07:34] 2.A.
[07:35 - 07:36] O Maltic vai entender,
[07:36 - 07:36] tá bom, pessoal?
[07:37 - 07:38] Então, eu vou vir aqui, ó,
[07:38 - 07:39] e vou rodar esse comando para vocês, ó.
[07:40 - 07:40] M,
[07:40 - 07:41] 2.U,
[07:41 - 07:42] 2.F.
[07:43 - 07:43] Maltic,
[07:44 - 07:45] 2.Update,
[07:45 - 07:46] 2.Find.
[07:47 - 07:49] Ele vai bater lá no servidor do Maltic,
[07:50 - 07:51] vai me falar assim, ó,
[07:51 - 07:55] a versão 4.4.12 do Maltic está disponível.
[07:55 - 07:56] No meu caso aqui, pessoal,
[07:56 - 07:57] do meu Maltic,
[07:57 - 07:59] eu estou na 4.4.9.
[08:00 - 08:01] Aqui embaixo, ó,
[08:01 - 08:02] fica a versão,
[08:02 - 08:03] bem no cantinho aqui, ó,
[08:03 - 08:03] para vocês verem aqui, ó,
[08:04 - 08:05] a versão bem no cantinho aqui, ó,
[08:05 - 08:06] do Maltic.
[08:06 - 08:07] 4.4.9,
[08:08 - 08:08] tá bom?
[08:09 - 08:09] Então, ele falou assim, ó,
[08:09 - 08:13] tem a versão 4.4.12 disponível.
[08:13 - 08:16] Para você poder efetivamente atualizar,
[08:16 - 08:17] porque esse Update Find,
[08:18 - 08:19] ele só me mostra que tem uma versão nova,
[08:19 - 08:20] ele não faz mais nada.
[08:20 - 08:22] Eu vou ter que utilizar, pessoal,
[08:22 - 08:23] o Update Apply,
[08:24 - 08:25] que é o M2.U,
[08:26 - 08:26] 2.A.
[08:27 - 08:28] Eu vou rodar ele,
[08:28 - 08:29] ele pergunta,
[08:29 - 08:30] tem certeza?
[08:30 - 08:31] Eu falo, não.
[08:32 - 08:32] Tô brincando, pessoal,
[08:33 - 08:33] tem assim, ó.
[08:34 - 08:34] Aí,
[08:34 - 08:36] ele vai baixar o arquivinho zip
[08:36 - 08:38] desse release,
[08:38 - 08:41] vai substituir todos os arquivos do Maltic,
[08:42 - 08:42] vai falar assim, ó,
[08:42 - 08:43] prontinho,
[08:43 - 08:44] troquei todos os arquivos.
[08:44 - 08:44] Pessoal,
[08:45 - 08:45] demorou segundos.
[08:46 - 08:48] Até porque não tem nada nesse Maltic aqui, né?
[08:48 - 08:48] Tá zeradão,
[08:48 - 08:50] mas acabamos de criar ele, né?
[08:50 - 08:52] Mas isso aqui demora algum tempinho,
[08:52 - 08:52] tá, gente?
[08:52 - 08:53] Para poder rodar.
[08:53 - 08:55] Alguns segundos a mais aí.
[08:55 - 08:56] Talvez até alguns minutos.
[08:57 - 08:57] E ele fala para mim,
[08:57 - 08:58] que olha,
[08:58 - 08:58] ele vai dar um warning, ó.
[08:59 - 09:01] É importante que você rode
[09:01 - 09:03] o si mesmo comando,
[09:03 - 09:05] porém com um traço,
[09:05 - 09:07] traço finish no final dele, ó.
[09:08 - 09:08] Ou seja,
[09:08 - 09:11] agora eu vou aplicar
[09:11 - 09:13] qualquer tipo de migration
[09:13 - 09:14] que existe no banco de dados.
[09:14 - 09:16] É esse cara que demora
[09:16 - 09:18] e é esse cara que quebra o update do Maltic
[09:18 - 09:19] lá pelo painel.
[09:20 - 09:21] No meu caso aqui, pessoal,
[09:21 - 09:22] não tem nada, né?
[09:22 - 09:23] Porque a máquina está zerada, né?
[09:23 - 09:23] Olha lá.
[09:24 - 09:26] Rodou em segundinhos ali,
[09:26 - 09:27] porque não tem nenhum contato
[09:27 - 09:28] nesse Maltic aqui.
[09:28 - 09:29] Mas é esse cara
[09:29 - 09:31] que talvez na sua máquina aí
[09:31 - 09:33] demore até alguns minutos para rodar.
[09:33 - 09:34] E é normal, tá, gente?
[09:34 - 09:35] Você rodar ele,
[09:35 - 09:37] ele pode demorar mesmo.
[09:37 - 09:38] já peguei Maltic
[09:38 - 09:40] demorar horas para atualizar.
[09:41 - 09:42] Porque ele vai criar índice,
[09:42 - 09:43] vai mexer no campo
[09:43 - 09:45] e até o MySQL fazer tudo aquilo
[09:45 - 09:47] num banco de gigas e gigas
[09:47 - 09:47] e gigas de espaço
[09:47 - 09:49] de tamanho às vezes.
[09:49 - 09:50] Então, pessoal,
[09:50 - 09:51] feito isso,
[09:51 - 09:52] está pronto.
[09:52 - 09:54] O seu Maltic está atualizado.
[09:54 - 09:56] Rodou o Maltic update find,
[09:56 - 09:58] verificou que tem uma versão,
[09:58 - 09:59] roda o apply,
[10:00 - 10:00] ele baixou,
[10:00 - 10:01] trocou os arquivos,
[10:02 - 10:03] roda o apply de novo com o finish,
[10:04 - 10:05] ele aplicou as migrations.
[10:06 - 10:07] Pronto, pessoal,
[10:07 - 10:08] o seu Maltic está prontinho,
[10:08 - 10:09] atualizado.
[10:09 - 10:10] Se eu venho agora aqui
[10:10 - 10:11] no meu dashboard,
[10:12 - 10:13] eu recarregar a tela,
[10:14 - 10:14] ele vai vir aqui,
[10:14 - 10:16] deixa eu recarregar para vocês verem.
[10:17 - 10:18] Pode ver,
[10:18 - 10:19] até demorou um pouquinho mais
[10:19 - 10:20] para carregar a tela
[10:20 - 10:22] porque ele recarregou a aplicação mesmo.
[10:22 - 10:23] Aqui no cantinho,
[10:23 - 10:23] está lá,
[10:23 - 10:25] 4.4.12.
[10:26 - 10:27] Então, agora eu estou com a versão
[10:27 - 10:29] mais recente mesmo aqui do Maltic
[10:29 - 10:30] no meu servidor.
[10:30 - 10:31] Então, super simples,
[10:31 - 10:32] super fácil,
[10:33 - 10:34] só tem que fazer com atenção,
[10:34 - 10:34] tá?
[10:35 - 10:35] Eu vou deixar aqui na hora
[10:35 - 10:37] para vocês os comandinhos
[10:37 - 10:38] para vocês rodarem,
[10:38 - 10:39] não tem segredo nenhum,
[10:39 - 10:40] não tem que ter medo nenhum.
[10:41 - 10:41] Só recomendo
[10:41 - 10:42] que você venha aqui
[10:42 - 10:43] e faça backup.
[10:44 - 10:45] Faz um backup do banco,
[10:45 - 10:46] caso você tenha um servidor
[10:46 - 10:47] com um banco de dados
[10:47 - 10:48] separado, né?
[10:48 - 10:50] Faz um backup desse servidor,
[10:50 - 10:51] depois vem,
[10:51 - 10:52] faz um backup dessa máquina
[10:52 - 10:53] e aí você roda.
[10:53 - 10:54] Luiz, deu errado,
[10:54 - 10:55] volta o backup.
[10:55 - 10:56] No caso do Maltic,
[10:56 - 10:57] pessoal, não tem como corrigir,
[10:57 - 10:58] tem que voltar o backup,
[10:58 - 10:59] tá bom?
[10:59 - 11:00] Então, dificilmente dá problema
[11:00 - 11:01] nisso daqui,
[11:01 - 11:02] mas é bom ser precavido, né?
[11:03 - 11:03] Vai que,
[11:03 - 11:05] vai que você é o sorteado.
[11:05 - 11:07] Então, faz um backup antes,
[11:07 - 11:08] aí você vem aqui
[11:08 - 11:09] e faz o update.

---

## 📄 Transcrição Integral Contínua

Pessoal, e aqui a gente chega num ponto importante que eu quero que vocês prestem primeiro bastante atenção antes de ir lá e executar, tá bom?
O Mautic, pessoal, ele por mais que ele exiba esse ícone aqui em cima e mostra que tem uma versão 4.4.12 disponível e que eu posso clicar aqui e atualizar agora, jamais façam isso.
Não é, pessoal, um defeito no Maltic, é que existe uma circunstância ali que eu quero que vocês entendam ela para entender por que não pode apertar esse botão aqui.
Um update de um sistema envolve duas etapas, atualizar os arquivos com a versão nova do sistema e também atualizar o banco de dados com um esquema novo, ou seja, algum campo que criou, algum índice que criou.
Atualizar os arquivos, pessoal, é uma operação que demora segundos, as máquinas hoje são super rápidas, os HDs, o SSD, NVMe, é tudo super rápido.
O problema é quando chega na parte do banco, porque o que acontece?
Se eu for agora aqui, nesse Maltic zerado e apertar esse botão, ele vai funcionar, vai atualizar, pessoal.
Um Maltic pequenininho ali, vai com menos de mil contatos, também talvez atualize.
O problema, pessoal, está no seguinte, vamos supor que na Migration eles vão criar um índice, e vou ter um tabelinho lá com 15 mil registros.
Pode ser, pessoal, que demore mais do que 30 segundos para poder executar isso aí, ou até menos, assim, 20 segundos, 15 segundos.
Só que o Maltic vai executar várias ações.
Então, vamos supor que eu tenho 10 índices para ser criado, um campo para ser criado, ou um índice para ser removido.
O tempo total da operação, somando tudo, pode ser maior do que o timeout do meu servidor web.
E quando eu aperto esse botão aqui, quem está rodando o comando para mim é o meu servidor web.
O meu servidor web, ele tem no máximo um minuto de execução.
É um padrão do Apache, é um padrão que a gente usa no Maltic também.
Então, qualquer coisa que demore mais do que um minuto, o servidor web vai cortar.
E aonde está o problema e aonde quebra o Maltic?
Eu apertei esse botão no Malticzinho, que já tem algumas informações aqui.
Ele foi lá, copiou o arquivo, rapidinho.
Aí ele vem criando o índice, você fala, ai meu Deus do céu.
Ele vai, então assim, ele já gastou 10 segundos para baixar o arquivo.
Então, agora eu tenho 50 segundos ainda.
Aí ele vai criar o índice, fica lá 30 segundos.
Então, agora eu tenho 20 segundos restante.
Aí ele vai criar um segundo índice, deu 30 segundos.
Já matou a execução.
Ele não terminou de fazer a atualização.
O meu servidor web já matou a execução.
E o meu Maltic ficou meio pé na uma versão, meio pé na outra.
Então, pessoal, ao longo do tempo, é um dos motivos do Maltic 5 também não ter isso daí, né?
Vários motivos, mas um é esse.
A tendência é que o seu banco cresça.
E aí, pessoal, com certeza vai demorar às vezes mais de um minuto para rolar uma atualização do Maltic.
E aí que está o problema.
Acontece, pessoal, e é comum acontecer ao longo dessa versão 4, só foram vários releases na versão 4,
de não ter migration, não ter uma mudança no banco de dados.
Então, ali sim, você podia vir no update, rodava, baixava o arquivo e, nossa, está rodando.
Deu certo o update pela tela.
Só que, pessoal, a não ser que você vá lá, acompanhe, olhe o código, para saber que versão tem, que versão não tem,
a regra geral é jamais aperte esse botão aqui.
Porque eu não sei o desempenho da sua máquina, eu não sei o tamanho do seu banco de dados,
eu não sei quantos contatos tem, eu não sei o tempo que demora para criar ou apagar um índice.
Eu sei, pessoal, que um minuto é pouco tempo.
Então, a recomendação é, jamais aperte esse botão aqui, porque você tem uma grande chance de dar errado.
Tem uma grande chance dele não concluir a operação.
Então, sendo assim, pessoal, é só vir no console do Maltic,
eu vou vir aqui no meu Portainer,
eu vou clicar aqui no container do Maltic,
Console,
Connect,
e eu vou cair aqui, eu estou na raiz do Maltic.
Lembra no volume, que a gente configurou aqui,
e eu falei, ó, meu volume é esse cara aqui, ó,
cadê o meu volume aqui embaixo, aqui em cima?
Olha lá,
barravar www.html.
Pode ver que no container, ó,
eu estou nessa mesma pasta, ó,
barravar www.html.
Se eu dar um ls aqui, pessoal,
eu estou na pasta do Maltic, ó,
aqui estão todos os arquivos PHP do Maltic,
PHP, CSS, JavaScript,
está todinho aqui, tá bom?
Então, meu Maltic está prontinho aqui.
Aí, pessoal, eu vou vir aqui e vou fazer o seguinte, ó,
o Maltic, para ajudar a gente,
é, ele roda em PHP,
ele usa o Apache,
o Apache, ele é sensível à permissão de arquivo.
Então, olha que legal isso aqui, pessoal,
se eu rodar um ls-all,
eu vou cair aqui, ó,
ele vai listar os arquivos,
e vai mostrar quem que é o dono desse arquivo.
Pode ver, pessoal,
que todos os arquivos que estão aqui, ó,
nessa pasta do Maltic,
quem que é o dono dele?
É o usuário
www-data.
Então,
tudo que eu for rodar no meu Maltic,
eu não posso rodar como root.
Se eu vier agora aqui rodar um comando,
olha quem que está rodando o comando aqui, ó,
é o root.
Eu não quero isso,
eu não quero que seja o root
que esteja rodando o meu comando.
Eu preciso que seja esse cara aqui.
Porque, pessoal,
no universo do Maltic,
vai ter a famosa quebra de cache,
vai ter o famoso item que quebrou ali
porque não tem permissão.
Então, vocês vão vir aqui
e vão fazer o seguinte, ó,
sudo menos u,
eu vou rodar um comando, tá,
como sudo,
ou seja,
como dono do sistema.
Só que esse menos u,
eu vou informar,
olha,
como eu sou o dono,
eu posso rodar comandos
em nome de outro usuário.
Então, eu vou enganar o Linux.
Eu sou o root,
eu falo assim, ó,
vai lá e faz,
mas faz como
www.data.
Então, eu vim aqui, pessoal,
eu como root,
eu como dono,
eu vim aqui e falo assim, ó,
eu vou rodar um comando,
mas eu não quero que você rode
esse comando como root.
Eu quero que você rode esse comando
como www.data.
Aí, pessoal,
eu não vou quebrar o cache do Maltic,
eu não vou modificar as permissões dele,
não vou fazer nada disso.
Então, eu vou poder vir aqui
e rodar, ó,
php,
bin,
barra console.
Eu vou deixar na aula
para vocês aqui, tá,
a descrição dos comandinhos
para vocês poderem rodar ele,
tá bom?
M,
dois pontos,
E,
U,
dois pontos,
F.
Esse comando,
pessoal,
é o
Maltic,
update,
update,
find.
Se você vem aqui, ó,
e roda um menos H,
por exemplo,
ele mostra todos os comandos
para você,
todos os comandos disponíveis
no Maltic.
Eu posso vir aqui, pessoal,
aqui, ó,
só rodar sem o menos H,
tá, gente?
Só rodar só o Maltic,
bin,
barra console.
Eu vou ter aqui, ó,
Maltic,
update,
find.
Ó,
ele busca uma atualização do Maltic.
Eu vou ter o Maltic,
update,
apply.
Ele atualiza efetivamente o Maltic.
Só que eu sou preguiçoso.
Se você digitar só a primeira letra,
já é o suficiente.
Então, eu não preciso escrever
Maltic,
update,
apply.
M,
2.U,
2.A.
O Maltic vai entender,
tá bom, pessoal?
Então, eu vou vir aqui, ó,
e vou rodar esse comando para vocês, ó.
M,
2.U,
2.F.
Maltic,
2.Update,
2.Find.
Ele vai bater lá no servidor do Maltic,
vai me falar assim, ó,
a versão 4.4.12 do Maltic está disponível.
No meu caso aqui, pessoal,
do meu Maltic,
eu estou na 4.4.9.
Aqui embaixo, ó,
fica a versão,
bem no cantinho aqui, ó,
para vocês verem aqui, ó,
a versão bem no cantinho aqui, ó,
do Maltic.
4.4.9,
tá bom?
Então, ele falou assim, ó,
tem a versão 4.4.12 disponível.
Para você poder efetivamente atualizar,
porque esse Update Find,
ele só me mostra que tem uma versão nova,
ele não faz mais nada.
Eu vou ter que utilizar, pessoal,
o Update Apply,
que é o M2.U,
2.A.
Eu vou rodar ele,
ele pergunta,
tem certeza?
Eu falo, não.
Tô brincando, pessoal,
tem assim, ó.
Aí,
ele vai baixar o arquivinho zip
desse release,
vai substituir todos os arquivos do Maltic,
vai falar assim, ó,
prontinho,
troquei todos os arquivos.
Pessoal,
demorou segundos.
Até porque não tem nada nesse Maltic aqui, né?
Tá zeradão,
mas acabamos de criar ele, né?
Mas isso aqui demora algum tempinho,
tá, gente?
Para poder rodar.
Alguns segundos a mais aí.
Talvez até alguns minutos.
E ele fala para mim,
que olha,
ele vai dar um warning, ó.
É importante que você rode
o si mesmo comando,
porém com um traço,
traço finish no final dele, ó.
Ou seja,
agora eu vou aplicar
qualquer tipo de migration
que existe no banco de dados.
É esse cara que demora
e é esse cara que quebra o update do Maltic
lá pelo painel.
No meu caso aqui, pessoal,
não tem nada, né?
Porque a máquina está zerada, né?
Olha lá.
Rodou em segundinhos ali,
porque não tem nenhum contato
nesse Maltic aqui.
Mas é esse cara
que talvez na sua máquina aí
demore até alguns minutos para rodar.
E é normal, tá, gente?
Você rodar ele,
ele pode demorar mesmo.
já peguei Maltic
demorar horas para atualizar.
Porque ele vai criar índice,
vai mexer no campo
e até o MySQL fazer tudo aquilo
num banco de gigas e gigas
e gigas de espaço
de tamanho às vezes.
Então, pessoal,
feito isso,
está pronto.
O seu Maltic está atualizado.
Rodou o Maltic update find,
verificou que tem uma versão,
roda o apply,
ele baixou,
trocou os arquivos,
roda o apply de novo com o finish,
ele aplicou as migrations.
Pronto, pessoal,
o seu Maltic está prontinho,
atualizado.
Se eu venho agora aqui
no meu dashboard,
eu recarregar a tela,
ele vai vir aqui,
deixa eu recarregar para vocês verem.
Pode ver,
até demorou um pouquinho mais
para carregar a tela
porque ele recarregou a aplicação mesmo.
Aqui no cantinho,
está lá,
4.4.12.
Então, agora eu estou com a versão
mais recente mesmo aqui do Maltic
no meu servidor.
Então, super simples,
super fácil,
só tem que fazer com atenção,
tá?
Eu vou deixar aqui na hora
para vocês os comandinhos
para vocês rodarem,
não tem segredo nenhum,
não tem que ter medo nenhum.
Só recomendo
que você venha aqui
e faça backup.
Faz um backup do banco,
caso você tenha um servidor
com um banco de dados
separado, né?
Faz um backup desse servidor,
depois vem,
faz um backup dessa máquina
e aí você roda.
Luiz, deu errado,
volta o backup.
No caso do Maltic,
pessoal, não tem como corrigir,
tem que voltar o backup,
tá bom?
Então, dificilmente dá problema
nisso daqui,
mas é bom ser precavido, né?
Vai que,
vai que você é o sorteado.
Então, faz um backup antes,
aí você vem aqui
e faz o update.
