---
tipo: transcricao-aula
curso: Formação - Promova Web
especialista: Luiz Eduardo Oliveira Fonseca (Promovaweb)
modulo: "05. Automação de Marketing"
submodulo: "1.03 - Formulários e Ativos do Mautic"
tag: "#F418"
message_id: 420
tamanho_mb: 206.0
atualizado: 2026-10-19
---

# #F418 10. Segmentação de Contatos (Parte 01)

- **Curso:** [[cursos/formacao-promova-web/CURSO|Formação - Promova Web (Luiz Eduardo Fonseca)]]
- **Módulo:** `05. Automação de Marketing` | **Submódulo:** `1.03 - Formulários e Ativos do Mautic`
- **Tamanho do Arquivo Original:** `206.0 MB`
- **Cérebro de Referência:** [[cerebros_referencias/Luiz_Eduardo_Promovaweb/PERFIL_E_FRAMEWORKS|Dossiê Promovaweb]]
- **Voltar ao Índice:** [[cursos/formacao-promova-web/00_INDICE_FORMACAO_PROMOVA_WEB|Índice de Aulas]]

---

## ⏱️ Transcrição Detalhada com Carimbos de Tempo

[00:00 - 00:19] Então, beleza. Então, nessa aula, a gente vai falar sobre segmentação de contato. Nas aulas anteriores, a gente conversou sobre criar lá os campos, né? A gente foi lá, criou um campo, por exemplo, criar um campo data, criar um campo numérico, né? Para poder alimentar o contato.
[00:20 - 00:26] Muita gente, pessoal, cria campo e não necessariamente segmenta, só deixa aqui como registro mesmo.
[00:27 - 00:32] O que eu falei para vocês, né? É comum você ter alguém que vai, algum Mautic, esse meu Mautic aqui, por exemplo, né?
[00:33 - 00:43] Eu tenho 21 itens aqui de contato aqui. É comum ter Mautic pequeno, assim, onde você consegue fazer uma abordagem mais íntima, né?
[00:43 - 00:49] Você vai abrir mesmo aqui o contato, olhar informações dele, né? Você vai salvar as informações aqui,
[00:49 - 00:53] mas não necessariamente você vai ficar segmentando um Mautic mais manual, vamos dizer assim.
[00:54 - 01:04] Só que na hora que chega ali e a sua base de contatos cresce, né? Vamos dizer assim, na hora que você percebe ali que o negócio está ficando bom,
[01:05 - 01:13] você já vai querer mesmo trabalhar em massa, né? Então, nossa, Luiz, eu não consigo olhar um por um de mil contatos, de 20 mil contatos.
[01:13 - 01:16] O Ricardo aqui, por exemplo, né? Que tem uma base grande de alunos.
[01:18 - 01:21] Vai ter que trabalhar em grupos, né? Em blocos, né?
[01:21 - 01:28] Então, eu vou, através desses campos que eu vou salvar no contato, eu vou começar a segmentar esses contatos, né?
[01:29 - 01:30] E o que é um segmento?
[01:30 - 01:39] No mundo do Mautic, um segmento nada mais é do que um filtro que o Mautic aplica no banco de dados
[01:39 - 01:42] para ele poder criar uma visualização de um grupo de contatos.
[01:43 - 01:48] Em outras plataformas, o segmento, né? A lista, ele vai englobar o contato.
[01:48 - 01:53] Então, eu coloco o contato no segmento, ele faz parte só daquele mundinho do segmento,
[01:53 - 01:56] ele não faz parte do restante da ferramenta.
[01:57 - 02:00] No Mautic não é assim. No Mautic, o contato é global, vamos dizer assim, né?
[02:01 - 02:04] Então, eu posso ter vários segmentos buscando o mesmo contato.
[02:05 - 02:10] Se eu alterar a informação desse contato, ele pode entrar ou sair de algum segmento, né?
[02:11 - 02:13] Então, é uma maneira mais inteligente, né?
[02:13 - 02:19] O Mautic, quando o Mautic surgiu, ele chamava o segmento de smart list, né?
[02:19 - 02:25] Justamente porque era uma ideia mais inteligente do que aquela de eu poder inserir o contato só no segmento.
[02:26 - 02:29] Então, imagina, pessoal, que eu fosse abrir aqui, por exemplo, antigamente, né?
[02:29 - 02:31] Você abrir aqui, eu tenho um contato.
[02:31 - 02:36] Esse cara aqui, ele só estava aqui dentro, ele não podia estar em nenhum outro segmento.
[02:37 - 02:39] Ele não existia mesmo ali dentro.
[02:39 - 02:46] Então, até 2015, 2016, a maioria das ferramentas trabalhava desse modo.
[02:47 - 02:50] Você importava a lista e o contato pertencia a lista.
[02:51 - 02:56] Então, o Mautic, ele começou com essa jornada aí de fazer o contato ali
[02:56 - 03:00] e eu vou montar listas que filtram os meus contatos.
[03:01 - 03:03] E esse é o grande barato do Mautic.
[03:04 - 03:11] Na aula passada, a gente viu que eu vou salvar ali uma data, um número, um valor,
[03:11 - 03:15] um campo verdadeiro, sim ou não, como atributo de um contato,
[03:16 - 03:20] justamente para que eu possa vir aqui e filtrar esse contato, né?
[03:20 - 03:26] Então, imagina que eu tenha um campo chamado quantidade de Mautics.
[03:26 - 03:27] Eu vou lá e faço um webinar.
[03:28 - 03:33] Vou fazer um webinar sobre Elementor ou um webinar sobre entregabilidade.
[03:33 - 03:37] E lá no formulário, eu pergunto, quantos Mautics você gerencia?
[03:38 - 03:40] Então, é uma forma que eu tenho de saber.
[03:41 - 03:45] Ah, ou entrou aqui o custódio que gerencia 20 Mautics, por exemplo.
[03:46 - 03:48] E eu posso criar um segmento.
[03:48 - 03:52] Eu quero saber quem são os contatos que gerenciam mais de 10 Mautics,
[03:52 - 03:53] entraria ali o custódio.
[03:54 - 03:57] E eu quero saber quem que gerencia menos de 10 Mautics,
[03:57 - 03:58] entraria, por exemplo, a Sara.
[03:59 - 04:01] Então, por quê?
[04:01 - 04:03] Porque eu vou criar um e-mail, eu vou criar uma cópia,
[04:03 - 04:08] eu vou criar uma ação para atingir esses dois contatos aí.
[04:09 - 04:11] Então, o custódio gerencia muito Mautics.
[04:12 - 04:13] Eu posso falar para ele, olha custódio,
[04:14 - 04:17] aqui no periante da PowerTik,
[04:17 - 04:21] você tem uma interface só para você poder gerenciar todos os seus Mautics.
[04:21 - 04:22] É uma abordagem.
[04:23 - 04:25] Agora, quem marcar lá que não tem nenhum Mautics,
[04:25 - 04:27] olha, tenho zero Mautics,
[04:27 - 04:29] eu posso mandar uma outra cópia.
[04:29 - 04:31] Falar, olha, você sabia que é muito fácil você poder executar,
[04:32 - 04:33] rodar um Mautics na PowerTik,
[04:33 - 04:36] em menos de dois minutos o seu Mautics está rodando.
[04:37 - 04:42] Então, são maneiras diferentes de eu abordar um público.
[04:42 - 04:44] Eu vou segmentar esses contatos,
[04:44 - 04:47] eu vou filtrar eles para poder me comunicar com eles.
[04:48 - 04:53] A Rose, por exemplo, ela pode criar um segmento de pessoas
[04:53 - 04:57] que solicitaram o e-book dela.
[04:57 - 04:58] Então, ela vai criar lá um segmento,
[04:59 - 05:01] ela vai aplicar uma tag no contato,
[05:01 - 05:06] uma tag e-book e filtrar, segmentar os contatos por tag.
[05:07 - 05:11] Ela também pode filtrar quem são as pessoas
[05:11 - 05:13] que baixaram um ativo do e-book.
[05:14 - 05:18] No próximo módulo nosso, de Jornadas do Mau,
[05:18 - 05:20] que a gente vai montar essa jornada inteira,
[05:20 - 05:21] vocês vão entender isso daí.
[05:22 - 05:22] Por quê?
[05:22 - 05:24] Porque eu posso filtrar quem se inscreveu
[05:25 - 05:27] para poder pegar o e-book,
[05:27 - 05:30] eu também posso filtrar quem baixou de fato
[05:30 - 05:31] e quem não baixou de fato.
[05:32 - 05:33] Então, a Rose pode falar assim,
[05:33 - 05:38] Luiz, teve mil pessoas que preencheram o formulário
[05:38 - 05:40] para poder ter o meu e-book.
[05:40 - 05:42] Só que teve só 100 pessoas que baixaram,
[05:42 - 05:43] que clicaram no ativo.
[05:43 - 05:45] O que fazer com essas 900 pessoas?
[05:45 - 05:47] Eu posso continuar outras campanhas com ela.
[05:48 - 05:52] Eu posso fazer uma nova jornada com esses contatos
[05:52 - 05:54] para tentar fazer ele engajar.
[05:55 - 05:56] Então, a ideia do segmento, pessoal,
[05:56 - 05:59] não é só você poder filtrar contato
[05:59 - 06:00] para colocar uma campanha,
[06:01 - 06:04] mas você pode também utilizar como uma forma de controle,
[06:04 - 06:06] uma forma de uma espécie de um relatório,
[06:06 - 06:07] vamos dizer assim.
[06:08 - 06:11] Aqui na Partico, por exemplo, eu tenho diversos segmentos,
[06:12 - 06:14] pessoas que entraram no sistema hoje,
[06:14 - 06:16] pessoas que assistiram uma aula,
[06:16 - 06:18] pessoas que já assistiram mais de 10 aulas.
[06:18 - 06:20] Eu tenho diversos tipos de segmentos
[06:20 - 06:22] que é para eu poder classificar
[06:22 - 06:24] o nível de engajamento das pessoas.
[06:25 - 06:27] Pessoas que estão comigo há mais de um ano,
[06:27 - 06:28] pessoas que estão comigo há um mês.
[06:29 - 06:34] Então, eu controlo o tempo da pessoa.
[06:34 - 06:36] Tudo através de segmentos.
[06:36 - 06:39] Alguns segmentos eu uso simplesmente para fins estatísticos.
[06:40 - 06:41] Então, quando começa um mês, por exemplo,
[06:41 - 06:42] eu olho aqui e falo,
[06:42 - 06:43] nossa, esse mês, olha,
[06:43 - 06:46] teve 300 pessoas que engajaram comigo
[06:46 - 06:49] navegando no mouse, navegando no sistema.
[06:50 - 06:51] Então, às vezes, eu não faço nada.
[06:51 - 06:53] Eu não uso nenhuma campanha de segmento.
[06:53 - 06:55] É só para eu bater o olho aqui e entender a minha base.
[06:56 - 06:58] Mas tem segmento, por exemplo, que,
[06:58 - 06:59] Aloysio, assim que a pessoa entrar,
[07:00 - 07:01] eu quero que no primeiro mês
[07:01 - 07:05] ela receba aí uma série de comunicações,
[07:05 - 07:06] uma série de e-mails
[07:06 - 07:09] para eu poder fazer um on-board,
[07:10 - 07:11] uma apresentação com ela.
[07:12 - 07:13] Então, fica assim,
[07:15 - 07:15] como é que eu vou dizer para você?
[07:16 - 07:17] Fica a seu critério como utilizar
[07:17 - 07:20] e lembre-se que um segmento
[07:20 - 07:21] pode perfeitamente ser usado
[07:21 - 07:23] como uma espécie de relatório
[07:23 - 07:26] e também uma informação analítica.
[07:26 - 07:29] só um número ali para você poder ter uma visão
[07:29 - 07:32] de como está funcionando o seu marketing.
[07:32 - 07:34] Pessoal, alguém tem alguma pergunta,
[07:34 - 07:37] alguma observação, algum comentário?
[07:38 - 07:40] Quem já utiliza o Maltic em algum tempo?
[07:40 - 07:44] ou quem está começando e está boiando na parte de segmento?
[07:47 - 07:47] Tranquilo?
[07:48 - 07:48] Posso continuar, então?
[07:51 - 07:52] Beleza.
[07:52 - 07:53] Na aula passada,
[07:54 - 07:56] eu conversei com vocês aqui
[07:56 - 07:59] sobre o que a gente chama de segmentos estáticos.
[08:00 - 08:01] Então, eu posso vir aqui, por exemplo,
[08:02 - 08:03] e importar um arquivo.
[08:04 - 08:05] Deixa eu ver se eu tenho um arquivo aqui.
[08:06 - 08:07] Eu posso importar um arquivo aqui
[08:07 - 08:09] que nada mais é do que um...
[08:11 - 08:13] Aqui não, audit log não.
[08:14 - 08:15] Deixa eu importar para vocês verem aqui.
[08:15 - 08:17] Eu posso vir aqui e importar um arquivo, ponto e vírgula,
[08:18 - 08:21] e inserir esses contatos
[08:21 - 08:24] diretamente no segmento.
[08:25 - 08:26] Esse segmento aqui, pessoal,
[08:26 - 08:28] a gente chama de segmento estático.
[08:28 - 08:31] Ou seja, ele não vai ter um filtro.
[08:31 - 08:34] Eu vou manualmente colocar um contato nesse segmento.
[08:35 - 08:38] Eu também posso fazer isso através da API.
[08:38 - 08:40] Lá pelo N2N,
[08:40 - 08:42] é facinho fazer isso daí.
[08:43 - 08:45] Uma das minhas colaborações com o N2N
[08:45 - 08:47] foi desenvolver essa ação
[08:47 - 08:49] lá no Node N2N do Maltic.
[08:49 - 08:51] Então, você tem a opção de adicionar
[08:51 - 08:52] ou remover uma pessoa de uma campanha,
[08:53 - 08:54] adicionar ou remover a pessoa de um segmento.
[08:56 - 08:57] Então, fica muito fácil.
[08:57 - 08:57] Por quê?
[08:58 - 09:00] Você economiza processamento do Maltic,
[09:00 - 09:01] porque esse segmento aqui,
[09:01 - 09:03] ele não vai ficar toda hora filtrando ele.
[09:04 - 09:05] As pessoas estão ali.
[09:05 - 09:07] É como se o Maltic ignorasse o segmento
[09:07 - 09:08] na hora de rodar a Chrome,
[09:09 - 09:10] porque ele não é filtrado.
[09:10 - 09:12] Ninguém vai entrar e vai sair pela Chrome.
[09:12 - 09:13] Vai entrar e sair manualmente.
[09:14 - 09:15] Então, uma campanha
[09:15 - 09:17] pode colocar a pessoa no segmento,
[09:17 - 09:18] um formulário,
[09:18 - 09:19] pode colocar a pessoa no segmento,
[09:19 - 09:20] um estático,
[09:20 - 09:22] a API e uma importação.
[09:23 - 09:25] Essa é a melhor maneira que tem
[09:25 - 09:26] de você poder montar,
[09:26 - 09:28] você tentar otimizar o seu Maltic.
[09:28 - 09:30] Você evitar do Maltic
[09:30 - 09:32] ficar o tempo todo
[09:32 - 09:33] processando contatos
[09:33 - 09:34] que não estão se modificando.
[09:35 - 09:36] Por exemplo, pessoal,
[09:37 - 09:38] lista de clientes.
[09:39 - 09:39] Então,
[09:39 - 09:41] a pessoa contratou a PowerTic.
[09:42 - 09:43] Eu vou manualmente
[09:43 - 09:44] e coloco ela no segmento.
[09:45 - 09:45] Por quê?
[09:45 - 09:45] Porque eu não preciso ficar
[09:45 - 09:47] de cinco, cinco minutos
[09:47 - 09:49] verificando se a pessoa cancelou,
[09:49 - 09:50] se a pessoa entrou.
[09:50 - 09:51] Assim que ela cancelar,
[09:51 - 09:52] a API remove
[09:52 - 09:53] e assim que ela contratar,
[09:53 - 09:54] a API coloca.
[09:54 - 09:55] Então,
[09:55 - 09:57] eu estou desafogando o meu Maltic.
[09:57 - 09:58] Estou fazendo o meu Maltic
[09:58 - 09:59] não se preocupar
[09:59 - 10:00] em processar isso daí.
[10:01 - 10:02] Deixa que externamente
[10:02 - 10:03] eu faço isso.
[10:04 - 10:04] Então,
[10:04 - 10:05] essa é uma maneira
[10:05 - 10:05] que você tem
[10:05 - 10:07] de otimizar o Maltic,
[10:07 - 10:08] seja ele grande ou pequeno.
[10:09 - 10:10] É lógico que no Maltic grande
[10:10 - 10:12] vai ter mais benefícios,
[10:12 - 10:13] que você vai ter
[10:13 - 10:13] um volume enorme
[10:13 - 10:14] de informação
[10:14 - 10:16] que você vai deixar
[10:16 - 10:17] de processar ali.
[10:17 - 10:18] Mas no Maltic pequeno,
[10:19 - 10:19] pessoal,
[10:19 - 10:20] o Maltic pequeno
[10:20 - 10:20] que eu digo assim,
[10:20 - 10:21] o Maltic está começando
[10:21 - 10:22] a utilizar ele
[10:22 - 10:23] numa máquina modesta,
[10:24 - 10:25] também é uma boa estratégia.
[10:26 - 10:26] Ah, Luiz,
[10:26 - 10:27] eu não fico mexendo
[10:27 - 10:27] no meu segmento,
[10:27 - 10:29] a minha base não gira tanto.
[10:31 - 10:31] Eu vou,
[10:31 - 10:32] a pessoa preencheu
[10:32 - 10:33] um formulário meu
[10:33 - 10:34] de newsletter,
[10:35 - 10:35] eu já vou colocar
[10:35 - 10:36] na newsletter,
[10:37 - 10:38] por Maltic
[10:38 - 10:38] não ter que ficar
[10:38 - 10:39] processando isso daí.
[10:40 - 10:40] Então,
[10:40 - 10:41] é uma maneira
[10:41 - 10:41] que você tem
[10:41 - 10:42] uma maneira mais inteligente,
[10:42 - 10:43] vamos dizer assim,
[10:43 - 10:44] de você economizar
[10:44 - 10:46] processamento do Maltic.
[10:46 - 10:47] Economizar processamento
[10:47 - 10:48] do Maltic
[10:48 - 10:49] significa usar menos memória,
[10:49 - 10:50] menos CPU
[10:50 - 10:52] e talvez até evitar
[10:52 - 10:53] um upgrade de máquina.
[10:53 - 10:54] Então,
[10:54 - 10:55] é bom ter essa noção,
[10:55 - 10:55] tá gente,
[10:55 - 10:56] assim,
[10:56 - 10:57] de esse segmento aqui
[10:57 - 10:58] que a gente chama de estático,
[10:58 - 11:00] onde eu vou manualmente
[11:00 - 11:01] e coloco contato nele,
[11:01 - 11:03] o Maltic não processa
[11:03 - 11:03] esse cara,
[11:03 - 11:04] ele não roda
[11:04 - 11:07] a cron para esse segmento aí.
[11:07 - 11:07] Então,
[11:08 - 11:09] você tem uma economia enorme
[11:09 - 11:11] aí de processamento.
[11:12 - 11:13] Alguém tem alguma pergunta
[11:13 - 11:14] em relação
[11:14 - 11:15] a esse segmento estático?
[11:18 - 11:19] Posso continuar então?
[11:21 - 11:22] E o outro tipo
[11:22 - 11:24] de segmento é o segmento dinâmico,
[11:25 - 11:26] que é onde,
[11:26 - 11:26] assim,
[11:26 - 11:27] lá no começo do Maltic,
[11:28 - 11:29] ele foi, assim,
[11:29 - 11:30] um dos carros-chefes
[11:30 - 11:31] da ferramenta,
[11:31 - 11:32] onde realmente
[11:32 - 11:34] chamava a atenção.
[11:34 - 11:35] Até hoje,
[11:35 - 11:35] pessoal,
[11:35 - 11:37] quando eu faço consultoria,
[11:37 - 11:38] quando eu faço
[11:38 - 11:40] apresentação da ferramenta,
[11:40 - 11:41] faço treinamento,
[11:42 - 11:44] eu também gosto,
[11:44 - 11:45] porque você vê
[11:45 - 11:45] na reação das pessoas,
[11:46 - 11:47] como que elas ficam
[11:47 - 11:48] interessadas
[11:48 - 11:49] nessa opção de filtro aqui.
[11:50 - 11:51] Porque é o que eu falei,
[11:51 - 11:51] se você pegar
[11:51 - 11:52] cada cliente
[11:52 - 11:53] que vocês têm aí,
[11:53 - 11:53] ou caso,
[11:53 - 11:54] você gerencia
[11:54 - 11:55] o seu próprio Maltic.
[11:55 - 11:56] Quando você começa
[11:56 - 11:57] a olhar nos campos
[11:57 - 11:58] do contato,
[11:58 - 12:00] você começa a pensar
[12:00 - 12:01] em oportunidades.
[12:02 - 12:03] E o que é o problema?
[12:03 - 12:04] O problema é que,
[12:04 - 12:04] geralmente,
[12:05 - 12:06] a gente não consegue
[12:06 - 12:07] fazer esse filtro.
[12:08 - 12:08] Então,
[12:08 - 12:08] ah, Luiz,
[12:08 - 12:09] está numa planilha.
[12:10 - 12:10] Você não tem
[12:10 - 12:12] o mesmo poder aqui
[12:12 - 12:13] numa planilha.
[12:13 - 12:14] Ah, Luiz,
[12:14 - 12:15] está num banco de dados,
[12:15 - 12:16] mas aí atrapalha
[12:16 - 12:16] um pouco mais
[12:16 - 12:17] você fazer esse filtro.
[12:18 - 12:19] Estando no Maltic,
[12:19 - 12:20] as informações
[12:20 - 12:21] do contato estando aqui,
[12:22 - 12:22] e as opções
[12:22 - 12:23] que ele dá
[12:23 - 12:24] de você poder ir lá
[12:24 - 12:25] e segmentar
[12:25 - 12:26] esse contato
[12:26 - 12:27] abre uma infinidade
[12:27 - 12:28] de possibilidades.
[12:28 - 12:29] Desde
[12:29 - 12:31] Campus Data,
[12:31 - 12:32] você verificar
[12:32 - 12:33] a última vez
[12:33 - 12:33] que a pessoa logou
[12:33 - 12:34] no sistema,
[12:35 - 12:35] a última vez
[12:35 - 12:36] que ela abriu
[12:36 - 12:36] um e-mail,
[12:37 - 12:38] quem abriu
[12:38 - 12:38] o e-mail
[12:38 - 12:39] nessa semana,
[12:39 - 12:40] um campo,
[12:40 - 12:40] por exemplo,
[12:40 - 12:41] de agendamento,
[12:41 - 12:42] quais são
[12:42 - 12:43] os agendamentos
[12:43 - 12:44] dessa semana,
[12:45 - 12:46] tanto datas
[12:46 - 12:47] do passado
[12:47 - 12:47] quanto datas
[12:47 - 12:48] do futuro.
[12:48 - 12:49] E aí você consegue,
[12:50 - 12:50] se você conseguir
[12:50 - 12:52] filtrar os contatos
[12:52 - 12:52] ali,
[12:53 - 12:54] você vai imaginar
[12:54 - 12:54] uma campanha
[12:54 - 12:55] para eles.
[12:56 - 12:56] Campo numérico,
[12:57 - 12:58] verificar maior,
[12:58 - 12:58] menor,
[12:58 - 12:59] igual,
[13:00 - 13:00] valores
[13:00 - 13:02] no range
[13:02 - 13:03] de valores,
[13:04 - 13:05] de novo,
[13:05 - 13:05] você vai conseguir
[13:05 - 13:07] pensar em
[13:07 - 13:08] oportunidades ali.
[13:09 - 13:10] então isso aqui,
[13:10 - 13:10] pessoal,
[13:10 - 13:10] geralmente
[13:10 - 13:11] quando a gente
[13:11 - 13:12] faz treinamento,
[13:13 - 13:13] assim que eu faço
[13:13 - 13:14] consultoria,
[13:15 - 13:15] eu sempre passo
[13:15 - 13:16] por aqui,
[13:16 - 13:17] principalmente
[13:17 - 13:18] quando a equipe
[13:18 - 13:18] não tem muita ideia.
[13:19 - 13:21] Aqui é o lugar
[13:21 - 13:22] que elas vão
[13:22 - 13:23] encontrar as ideias.
[13:23 - 13:24] então você chega
[13:24 - 13:24] de bobeira
[13:24 - 13:25] e fala assim,
[13:25 - 13:25] olha,
[13:26 - 13:27] dá para eu vir aqui
[13:27 - 13:28] no campo e-mail,
[13:28 - 13:29] por exemplo,
[13:30 - 13:31] e filtrar todo mundo
[13:31 - 13:32] que é Gmail.
[13:33 - 13:34] é uma possibilidade.
[13:35 - 13:36] Para quê?
[13:36 - 13:36] Ah, Luiz,
[13:36 - 13:37] para que eu vou fazer
[13:37 - 13:37] isso daí?
[13:37 - 13:38] Para você poder
[13:38 - 13:39] fazer um disparo.
[13:39 - 13:39] Gmail é muito
[13:39 - 13:40] mais fácil de entregar.
[13:41 - 13:41] Então,
[13:41 - 13:42] se você conseguir
[13:42 - 13:42] filtrar quem são
[13:42 - 13:43] as pessoas do Gmail,
[13:43 - 13:44] uma newsletter,
[13:45 - 13:46] você manda para elas
[13:46 - 13:47] essas pessoas de manhã
[13:47 - 13:48] e à tarde você
[13:48 - 13:49] manda para o restante
[13:49 - 13:50] que não é Gmail.
[13:51 - 13:52] É uma maneira assim,
[13:52 - 13:52] mesmo separando
[13:52 - 13:53] em dois a lista,
[13:54 - 13:55] é uma maneira
[13:55 - 13:55] que você tem
[13:55 - 13:56] de otimizar o processo,
[13:56 - 13:57] porque o Gmail
[13:57 - 13:58] vai entregar
[13:58 - 13:58] muito melhor.
[13:59 - 14:00] Então,
[14:01 - 14:02] é uma maneira
[14:02 - 14:02] que você tem
[14:02 - 14:05] de buscar oportunidades.
[14:05 - 14:06] E aí vai,
[14:06 - 14:07] nas tags
[14:07 - 14:09] dos contatos,
[14:09 - 14:10] os próprios
[14:10 - 14:11] campos de nome.
[14:12 - 14:13] O Maltic 4,
[14:13 - 14:13] aqui pessoal,
[14:13 - 14:14] eles mudaram
[14:14 - 14:15] um pouquinho
[14:15 - 14:16] aqui essa listagem,
[14:16 - 14:18] possui os mesmos recursos,
[14:18 - 14:19] só mudou um pouquinho
[14:19 - 14:19] aqui o visual.
[14:20 - 14:20] Então,
[14:20 - 14:21] no Maltic 4,
[14:21 - 14:21] eu tenho aqui
[14:21 - 14:22] o contato,
[14:23 - 14:23] ou seja,
[14:23 - 14:24] todos esses campos
[14:24 - 14:24] aqui,
[14:24 - 14:25] eles pertencem
[14:25 - 14:26] a um contato,
[14:26 - 14:27] por isso que tem
[14:27 - 14:28] esse alinhamento aqui.
[14:29 - 14:29] Aqui embaixo,
[14:29 - 14:30] eu vou ter a empresa,
[14:32 - 14:32] então,
[14:32 - 14:32] de novo,
[14:32 - 14:33] a empresa para cá,
[14:33 - 14:34] os campos da empresa
[14:34 - 14:35] estão indentados
[14:35 - 14:36] um pouquinho para frente,
[14:37 - 14:37] e aqui embaixo,
[14:37 - 14:38] ele vai ter o
[14:38 - 14:39] contact behavior,
[14:40 - 14:40] ou seja,
[14:40 - 14:41] o que as pessoas
[14:41 - 14:42] fizeram?
[14:43 - 14:44] Ah,
[14:44 - 14:44] o contato abriu
[14:44 - 14:45] um e-mail,
[14:45 - 14:47] ele visitou
[14:47 - 14:47] uma página,
[14:48 - 14:49] qual foi o dia
[14:49 - 14:50] que eu mandei
[14:50 - 14:50] o e-mail
[14:50 - 14:51] para esse cara?
[14:52 - 14:52] Então,
[14:52 - 14:52] assim,
[14:53 - 14:54] tem diversas
[14:54 - 14:56] ações
[14:57 - 14:58] que a pessoa faz,
[14:58 - 14:58] não são
[14:58 - 14:59] campos do contato,
[14:59 - 15:00] não são propriedades
[15:00 - 15:01] dele,
[15:01 - 15:02] são eventos
[15:02 - 15:03] que eles geraram,
[15:03 - 15:03] ele visitou
[15:03 - 15:04] uma página,
[15:04 - 15:05] clicou num link,
[15:05 - 15:06] ah,
[15:06 - 15:06] eu quero saber
[15:06 - 15:07] quem clicou
[15:07 - 15:08] no link tal,
[15:08 - 15:09] é por aqui,
[15:09 - 15:10] eu quero saber
[15:10 - 15:11] quem são as pessoas
[15:11 - 15:11] que leram
[15:11 - 15:12] tais e-mails,
[15:12 - 15:13] é por aqui,
[15:14 - 15:15] e além disso,
[15:15 - 15:15] e além disso,
[15:15 - 15:16] no Maltic 4,
[15:17 - 15:18] 4.3 em diante,
[15:19 - 15:19] temos aqui os
[15:19 - 15:21] Custom Objects,
[15:21 - 15:21] que vai ter
[15:21 - 15:23] uma parte
[15:23 - 15:23] no curso
[15:23 - 15:24] voltada para eles,
[15:24 - 15:26] mas o Maltic
[15:26 - 15:26] também separa,
[15:26 - 15:27] tá gente,
[15:27 - 15:28] a questão aqui
[15:28 - 15:30] dos Custom Objects,
[15:30 - 15:31] dessa maneira aqui,
[15:32 - 15:34] e é bem fácil
[15:34 - 15:34] montar um segmento
[15:34 - 15:35] do Maltic,
[15:35 - 15:35] tá bom?
[15:35 - 15:36] Alguém tem alguma dúvida?
[15:36 - 15:37] Alguém que nunca montou
[15:37 - 15:38] um segmento do Maltic?
[15:40 - 15:42] Ou já montou
[15:42 - 15:44] e não explorou muito?
[15:45 - 15:45] Ou já tá
[15:45 - 15:46] uma fera
[15:46 - 15:47] já aqui no segmento?
[15:49 - 15:50] Eu montei,
[15:50 - 15:52] mas não usei muito não,
[15:53 - 15:53] se você quiser
[15:53 - 15:54] falar um pouco.
[15:54 - 15:56] Mas você montou
[15:56 - 15:59] um segmento
[15:59 - 16:00] com vários itens
[16:00 - 16:01] ou você montou
[16:01 - 16:01] um simplesinho?
[16:02 - 16:03] Luiz,
[16:03 - 16:04] eu não tinha muito
[16:04 - 16:05] esse conceito
[16:05 - 16:06] da lista free,
[16:06 - 16:08] eu fiz um upload
[16:08 - 16:09] de uma planilha Excel,
[16:10 - 16:13] e não consegui
[16:13 - 16:14] utilizar muito,
[16:14 - 16:15] eu joguei
[16:15 - 16:15] num segmento,
[16:15 - 16:16] mas aí eu não sabia
[16:16 - 16:18] o que fazia com ele,
[16:18 - 16:19] entendeu?
[16:19 - 16:19] Entendi.
[16:20 - 16:21] É,
[16:21 - 16:21] para a lista free
[16:21 - 16:23] é legal também
[16:23 - 16:23] pelo seguinte,
[16:23 - 16:25] por exemplo,
[16:25 - 16:27] para quem não entende
[16:27 - 16:27] o conceito
[16:27 - 16:28] de lista free,
[16:29 - 16:29] você pega
[16:29 - 16:30] uma lista de contatos
[16:30 - 16:31] que você não
[16:31 - 16:33] conversa
[16:33 - 16:33] há algum tempo
[16:33 - 16:34] ou você nunca
[16:34 - 16:35] conversou com eles,
[16:35 - 16:37] mas é uma lista
[16:37 - 16:37] válida
[16:37 - 16:38] e você vai
[16:38 - 16:39] oferecer
[16:39 - 16:40] um serviço,
[16:41 - 16:41] vai montar
[16:41 - 16:41] uma cópia
[16:41 - 16:42] e vai tentar
[16:42 - 16:44] se apresentar
[16:44 - 16:44] e oferecer
[16:44 - 16:45] um serviço
[16:45 - 16:45] para ele.
[16:47 - 16:47] Então,
[16:47 - 16:47] assim,
[16:48 - 16:49] na segmentação,
[16:50 - 16:50] o que é interessante?
[16:51 - 16:51] Às vezes,
[16:51 - 16:52] você consegue,
[16:52 - 16:53] quando você consegue
[16:53 - 16:54] buscar aí,
[16:55 - 16:56] obter uma lista
[16:56 - 16:56] fria,
[16:58 - 16:58] pessoal,
[16:58 - 16:59] apesar de ter o nome
[16:59 - 17:00] lista fria,
[17:00 - 17:00] não quer dizer
[17:00 - 17:01] que é fria
[17:01 - 17:01] de ruim,
[17:02 - 17:02] tá, gente?
[17:02 - 17:03] É o conceito
[17:03 - 17:03] assim,
[17:03 - 17:05] como é uma lista
[17:05 - 17:06] que eu nunca falei
[17:06 - 17:06] com ela,
[17:06 - 17:07] então ela não
[17:07 - 17:07] está quente
[17:07 - 17:08] comigo,
[17:08 - 17:09] mas não quer dizer
[17:09 - 17:10] que quente
[17:10 - 17:11] e frio
[17:11 - 17:11] no sentido
[17:11 - 17:12] ruim,
[17:12 - 17:12] tá?
[17:12 - 17:13] É mais um termo
[17:13 - 17:14] do mercado,
[17:14 - 17:14] cold mail,
[17:15 - 17:15] que chama,
[17:15 - 17:15] né?
[17:15 - 17:16] Traduzir para
[17:16 - 17:16] lista fria,
[17:17 - 17:17] que aqui quer dizer
[17:17 - 17:18] um monte de coisa,
[17:18 - 17:18] né?
[17:20 - 17:21] Mas, assim,
[17:21 - 17:23] é um conceito
[17:23 - 17:25] hoje em dia
[17:25 - 17:26] muito usado.
[17:27 - 17:27] Oi?
[17:28 - 17:29] Isso é frio!
[17:30 - 17:30] É frio.
[17:31 - 17:32] É nesse sentido, né?
[17:32 - 17:33] Porque para a gente
[17:33 - 17:34] aqui a palavra fria
[17:34 - 17:35] quer dizer uma coisa
[17:35 - 17:35] pejorativa, né?
[17:35 - 17:36] Assim, não é legal, né?
[17:37 - 17:39] Mas a ideia desse frio aí,
[17:39 - 17:40] dessa lista fria,
[17:41 - 17:44] é que você obteve um contato
[17:44 - 17:46] da Rose sem a Rose
[17:46 - 17:47] me dar o e-mail.
[17:47 - 17:48] Eu fui lá e achei lá,
[17:48 - 17:49] eu comprei uma lista lá
[17:49 - 17:52] de alunos de um outro
[17:52 - 17:53] produtor de conteúdo,
[17:53 - 17:53] por exemplo.
[17:54 - 17:55] Está certo, pessoal,
[17:55 - 17:56] que não pode fazer muito,
[17:56 - 17:58] a GDPR não permite, né?
[17:58 - 17:59] Mas, lembra que a gente
[17:59 - 18:00] conversou com nós
[18:00 - 18:00] estamos no Brasil.
[18:01 - 18:02] Então, o que é permitido
[18:02 - 18:03] e não é permitido
[18:03 - 18:04] é uma outra questão.
[18:06 - 18:06] Aí, assim,
[18:06 - 18:08] eu obtive lá, né?
[18:08 - 18:09] Obtive lá uma lista,
[18:09 - 18:10] uma lista fria.
[18:11 - 18:12] Vamos supor que o Ricardo
[18:12 - 18:12] fala para mim assim,
[18:12 - 18:14] Luiz, eu tenho aqui,
[18:14 - 18:14] olha, meus alunos aqui,
[18:15 - 18:16] tem uma galera aqui, cara,
[18:17 - 18:18] que está com um problemão
[18:18 - 18:18] de maldique.
[18:19 - 18:20] E, olha aqui,
[18:20 - 18:21] manda um e-mail para eles
[18:21 - 18:23] para você poder oferecer
[18:23 - 18:24] o serviço da PowerChic
[18:24 - 18:24] para ele
[18:24 - 18:25] ou oferecer o curso.
[18:26 - 18:27] Pessoal, acontece muito isso,
[18:28 - 18:28] muito isso mesmo,
[18:29 - 18:31] de você poder pegar um...
[18:31 - 18:32] um parceiro comercial,
[18:33 - 18:33] por exemplo.
[18:34 - 18:34] Imagina a Rose, né?
[18:34 - 18:36] A Rose que vai trabalhar
[18:36 - 18:37] com ansiedade.
[18:38 - 18:38] Eu vou poder,
[18:38 - 18:39] eu vou falar assim,
[18:39 - 18:39] olha, Rose,
[18:39 - 18:40] praticamente a minha lista
[18:40 - 18:41] inteira é ansiosa.
[18:43 - 18:43] Mas, assim,
[18:43 - 18:44] eu posso falar assim,
[18:44 - 18:44] olha, Rose,
[18:44 - 18:46] oferece aqui o seu produto
[18:46 - 18:47] porque vai me ajudar,
[18:47 - 18:48] vai agregar aqui
[18:48 - 18:50] no meu marketing, né?
[18:50 - 18:52] Acontece muito isso, tá, gente?
[18:52 - 18:53] Essa troca, né?
[18:53 - 18:56] Tô aqui, vamos trocar.
[18:58 - 18:59] Bora montar um curso
[18:59 - 18:59] de ansiedade
[18:59 - 19:00] para empreendedor aí,
[19:00 - 19:01] Rose.
[19:01 - 19:01] Aí, Rose, ó.
[19:02 - 19:03] Bicho, vai pegar.
[19:05 - 19:06] A ansiedade,
[19:06 - 19:07] hoje, Rose,
[19:07 - 19:08] ela é medida em segundos, né?
[19:08 - 19:10] Porque você roda o negócio,
[19:10 - 19:11] no N2N,
[19:11 - 19:12] você aperta um botão,
[19:12 - 19:14] ele vai buscar uma PI lá,
[19:14 - 19:15] o cara fica ansioso
[19:15 - 19:16] porque demorou três segundos
[19:16 - 19:18] para poder responder para ele.
[19:18 - 19:19] É verdade.
[19:20 - 19:21] Nossa, tá demais.
[19:21 - 19:21] Aí, assim,
[19:22 - 19:23] aí vamos supor que o Ricardo
[19:23 - 19:23] fala assim,
[19:23 - 19:23] ó, Luiz,
[19:23 - 19:24] é o seguinte,
[19:24 - 19:25] eu tenho aqui uma turma
[19:25 - 19:25] que, ó,
[19:25 - 19:26] que, putz,
[19:26 - 19:27] o Maltic vai ser fantástico
[19:27 - 19:27] para eles.
[19:28 - 19:29] E ele me dá essa lista
[19:29 - 19:31] de boa vontade dele mesmo.
[19:31 - 19:32] Por que que ele faz isso?
[19:33 - 19:34] Porque para ele compensa
[19:34 - 19:36] que alguém treine a galera
[19:36 - 19:36] para ele,
[19:36 - 19:38] não ele treinar, né?
[19:38 - 19:40] Ele terceirizou o problema,
[19:40 - 19:41] vamos dizer assim, né?
[19:41 - 19:42] Ele quer que as pessoas
[19:42 - 19:43] usem o Maltic,
[19:44 - 19:44] mas ele não quer
[19:44 - 19:45] que ele treine elas.
[19:45 - 19:47] Então, para eles compensa
[19:47 - 19:48] aquela turma ali
[19:48 - 19:49] saber Maltic,
[19:49 - 19:50] mas ele não quer ter esse trabalho.
[19:50 - 19:51] Então, ó, Luiz,
[19:51 - 19:52] manda aí, cara,
[19:52 - 19:52] venda o seu curto
[19:52 - 19:53] para esses caras aí,
[19:53 - 19:55] oferece suporte para eles,
[19:55 - 19:56] hospedagem para eles,
[19:56 - 19:57] porque eu preciso
[19:57 - 19:58] desse pessoal
[19:58 - 19:59] com o Maltic funcionando.
[20:00 - 20:01] E aí vem a listinha,
[20:01 - 20:02] ele dá lá o arquivinho CSV,
[20:03 - 20:04] dando um exemplo
[20:04 - 20:05] de como é que funciona.
[20:05 - 20:06] Isso que é uma lista fria,
[20:06 - 20:07] tá, gente?
[20:07 - 20:08] Então, assim,
[20:08 - 20:08] a lista,
[20:08 - 20:09] para ele é quente, né?
[20:09 - 20:10] Para mim ela é fria.
[20:11 - 20:11] Então, assim,
[20:12 - 20:13] na hora de segmentar o Ricardo,
[20:14 - 20:15] você poderia,
[20:15 - 20:15] por exemplo,
[20:15 - 20:16] pensar assim,
[20:16 - 20:17] ah, Luiz,
[20:17 - 20:18] o Ricardo me mandou,
[20:18 - 20:18] por exemplo,
[20:19 - 20:20] o nome da pessoa,
[20:20 - 20:21] o e-mail da pessoa,
[20:22 - 20:25] o nome da empresa dela,
[20:25 - 20:27] a data de fundação
[20:27 - 20:27] da empresa dela,
[20:27 - 20:28] por exemplo,
[20:28 - 20:30] e o ramo que ela trabalha.
[20:30 - 20:31] Então, ele mandou empresas,
[20:31 - 20:33] consultores, advogados,
[20:33 - 20:34] ele mandou uma série
[20:34 - 20:34] de pessoas ali.
[20:35 - 20:37] Eu posso importar isso no Maltic,
[20:37 - 20:37] né?
[20:37 - 20:38] Vou criar os campos,
[20:38 - 20:39] eu vou importar,
[20:40 - 20:40] e eu vou montar uma,
[20:41 - 20:41] vou falar assim,
[20:41 - 20:41] ó,
[20:42 - 20:43] ao invés de eu mandar
[20:43 - 20:43] um e-mail frio
[20:43 - 20:44] para todo mundo,
[20:45 - 20:45] para todo mundo
[20:45 - 20:46] no mesmo balaio,
[20:47 - 20:48] eu vou ser um pouco
[20:48 - 20:49] mais esperto,
[20:49 - 20:49] eu vou seguir lá
[20:49 - 20:50] os conselhos
[20:50 - 20:51] do Natanael lá.
[20:52 - 20:53] Eu vou fazer o quê?
[20:53 - 20:54] Eu vou pegar
[20:54 - 20:55] todos os advogados
[20:55 - 20:55] e eu vou mandar
[20:55 - 20:57] um e-mail só para eles.
[20:57 - 20:57] Como?
[20:57 - 20:59] Eu vou criar um segmento
[20:59 - 21:00] para filtrar a base
[21:00 - 21:01] e pesquisar
[21:01 - 21:02] só os advogados.
[21:03 - 21:04] Eu vou pegar consultores,
[21:05 - 21:06] eu vou filtrar minha base,
[21:06 - 21:07] eu vou montar um segmento
[21:07 - 21:09] só para filtrar os consultores
[21:09 - 21:10] e vou mandar
[21:10 - 21:11] um outro e-mail para ele.
[21:11 - 21:12] Então, pessoal,
[21:12 - 21:13] acaba que tudo gira
[21:13 - 21:14] em torno do segmento.
[21:15 - 21:15] Se você vai montar
[21:15 - 21:17] uma campanha no Maltic,
[21:17 - 21:18] você tem que ter
[21:18 - 21:20] um segmento pronto
[21:20 - 21:21] para essa campanha.
[21:21 - 21:22] Se você vai mandar
[21:22 - 21:23] um e-mail de broadcast
[21:23 - 21:24] no Maltic,
[21:24 - 21:25] você tem que ter
[21:25 - 21:26] um segmento pronto
[21:26 - 21:28] que vai ser a origem
[21:28 - 21:29] desse envio de e-mail.
[21:29 - 21:30] Então, tudo no Maltic
[21:30 - 21:32] vai girar em torno
[21:32 - 21:33] do segmento.
[21:33 - 21:35] Então, não tem como
[21:35 - 21:35] a gente não ter
[21:35 - 21:36] um segmento no Maltic.
[21:37 - 21:38] Tem ferramenta
[21:38 - 21:39] que deixa você filtrar
[21:39 - 21:40] na hora lá.
[21:40 - 21:41] Então, vai mandar um e-mail
[21:41 - 21:42] na hora, você filtra.
[21:42 - 21:43] O Maltic não é assim.
[21:44 - 21:44] O Maltic,
[21:45 - 21:46] ele praticamente exige
[21:46 - 21:47] que você tenha
[21:47 - 21:49] pelo menos um segmento
[21:49 - 21:50] para startar um broadcast,
[21:51 - 21:51] um e-mail
[21:51 - 21:52] que você vai mandar em massa
[21:52 - 21:53] ou para startar
[21:53 - 21:54] uma campanha
[21:54 - 21:55] para você poder fazer
[21:55 - 21:56] a automação.
[21:57 - 21:58] Então, o segmento
[21:58 - 21:58] é obrigatório.
[21:59 - 22:00] Pelo menos um
[22:00 - 22:01] tem que ter.
[22:01 - 22:01] Ah, Luiz,
[22:01 - 22:02] eu tenho um segmento
[22:02 - 22:02] só que pega
[22:02 - 22:03] todos os contatos.
[22:03 - 22:04] Beleza.
[22:04 - 22:05] A gente já falou
[22:05 - 22:06] bastante sobre isso.
[22:06 - 22:07] É bom você dividir
[22:07 - 22:08] a sua base.
[22:08 - 22:09] Mas se você quer
[22:09 - 22:10] ter um segmento
[22:10 - 22:11] para lidar com todo mundo,
[22:12 - 22:12] não tem problema.
[22:12 - 22:13] Mas tem que ter
[22:13 - 22:14] esse segmento.
[22:14 - 22:14] Tá bom?
[22:16 - 22:17] Alguma dúvida aqui?
[22:21 - 22:22] Tranquilo aí, Luiz.
[22:23 - 22:23] Tiago,
[22:23 - 22:24] você já montou
[22:24 - 22:25] o segmento, Tiago?
[22:25 - 22:26] Eu já montei
[22:26 - 22:27] o segmento,
[22:27 - 22:28] mas bem simples, Luiz.
[22:28 - 22:29] Esse exemplo
[22:29 - 22:29] que você falou aí
[22:29 - 22:31] de segmento
[22:31 - 22:32] por e-mail,
[22:32 - 22:33] tipo Gmail,
[22:33 - 22:34] Hotmail.
[22:34 - 22:35] Às vezes,
[22:35 - 22:36] eu fiz um teste aqui
[22:36 - 22:37] só para montar
[22:37 - 22:37] o segmento,
[22:37 - 22:38] só brincando mesmo,
[22:38 - 22:39] na verdade,
[22:39 - 22:39] entendeu?
[22:39 - 22:40] Entendi.
[22:40 - 22:41] Já cheguei a fazer isso.
[22:43 - 22:44] É, também estou
[22:44 - 22:45] bem simples aqui.
[22:46 - 22:47] Sei lá,
[22:47 - 22:48] eu fiz assim,
[22:48 - 22:49] os vídeos antigos
[22:49 - 22:51] e os atuais,
[22:51 - 22:53] mas não estou falando
[22:53 - 22:54] com nenhum deles.
[22:55 - 22:56] Está osso, hein?
[22:58 - 22:59] E a ideia,
[22:59 - 23:00] assim, pessoal,
[23:00 - 23:00] a ideia do segmento
[23:00 - 23:01] é justamente
[23:01 - 23:02] você montar
[23:02 - 23:03] panelinhas,
[23:03 - 23:04] grupinhos, né?
[23:04 - 23:04] O Rodrigo Monsol
[23:04 - 23:05] sempre fala
[23:05 - 23:06] panelinhas,
[23:06 - 23:07] que são
[23:07 - 23:09] pessoas parecidas, né?
[23:09 - 23:09] Às vezes,
[23:09 - 23:10] é legal você
[23:10 - 23:11] ter o trabalho
[23:11 - 23:12] de se comunicar
[23:12 - 23:13] e se você conseguir
[23:13 - 23:14] se comunicar
[23:14 - 23:15] com contatos
[23:15 - 23:15] que tem
[23:15 - 23:17] os mesmos
[23:17 - 23:18] dados,
[23:18 - 23:18] as mesmas
[23:18 - 23:20] ideias ali,
[23:20 - 23:21] é mais fácil
[23:21 - 23:21] para você,
[23:21 - 23:21] entendeu?
[23:23 - 23:24] Então, assim,
[23:24 - 23:25] a questão
[23:25 - 23:27] de segmentar
[23:27 - 23:27] é mais essa,
[23:27 - 23:28] então eu preciso
[23:28 - 23:29] ter um segmento, tá?
[23:29 - 23:30] Então eu vou criar
[23:30 - 23:30] um segmento
[23:30 - 23:31] para vocês aqui
[23:31 - 23:32] e eu vou fazer o quê?
[23:32 - 23:33] Eu vou passar
[23:33 - 23:34] por cada tipo
[23:34 - 23:35] de campo,
[23:35 - 23:35] eu vou criar
[23:35 - 23:36] um segmento
[23:36 - 23:37] diferente,
[23:37 - 23:38] só para vocês
[23:38 - 23:38] poderem ver
[23:38 - 23:39] quais são as opções
[23:39 - 23:40] para cada tipo
[23:40 - 23:41] de campo.
[23:41 - 23:41] Daí,
[23:42 - 23:42] emenda na aula
[23:42 - 23:42] passada, né?
[23:42 - 23:43] Eu expliquei
[23:43 - 23:44] os campos
[23:44 - 23:44] para vocês,
[23:44 - 23:45] campo numérico,
[23:45 - 23:46] campo data,
[23:46 - 23:47] e agora como
[23:47 - 23:47] que a gente
[23:47 - 23:48] trabalha com eles.
[23:49 - 23:49] Então,
[23:49 - 23:50] qualquer dúvida,
[23:50 - 23:51] fica à vontade
[23:51 - 23:52] para perguntar,
[23:52 - 23:53] tá bom?
[23:54 - 23:55] Eu vou começar
[23:55 - 23:55] aqui, ó,
[23:55 - 23:56] com o segmento
[23:56 - 23:57] texto, né?
[23:57 - 23:57] O segmento texto
[23:57 - 23:58] é o mais comum
[23:58 - 23:59] e eu vou usar
[23:59 - 24:00] o campo e-mail
[24:00 - 24:01] como,
[24:01 - 24:02] como
[24:02 - 24:04] cobaia aqui,
[24:04 - 24:04] por exemplo,
[24:04 - 24:04] ó.
[24:05 - 24:06] Então o Tiago
[24:06 - 24:06] falou, né?
[24:07 - 24:07] Ah, Luiz,
[24:07 - 24:08] eu vou montar
[24:08 - 24:08] um segmento
[24:08 - 24:09] para poder filtrar
[24:09 - 24:10] contatos por
[24:10 - 24:11] texto, né?
[24:11 - 24:12] o caso do e-mail.
[24:12 - 24:13] Todo mundo
[24:13 - 24:13] tem a Gmail.
[24:14 - 24:16] O Maltic oferece
[24:16 - 24:18] alguns operadores
[24:18 - 24:20] que permitem
[24:20 - 24:21] que eu trabalhe
[24:21 - 24:22] com a informação.
[24:23 - 24:24] Então, por exemplo,
[24:24 - 24:24] assim, ó,
[24:24 - 24:25] o mais popular
[24:25 - 24:25] que tem
[24:25 - 24:26] é o igual.
[24:27 - 24:28] Então se eu
[24:28 - 24:28] vir aqui,
[24:28 - 24:28] por exemplo,
[24:29 - 24:29] ó,
[24:29 - 24:30] o campo e-mail
[24:30 - 24:31] está como igual.
[24:31 - 24:32] E eu digitar
[24:32 - 24:32] aqui, ó,
[24:32 - 24:34] LuizOF
[24:34 - 24:34] arroba
[24:34 - 24:36] gmail.com
[24:36 - 24:38] se eu tiver
[24:38 - 24:39] algum contato
[24:39 - 24:40] nessa base
[24:40 - 24:40] que tenha
[24:40 - 24:41] esse e-mail,
[24:41 - 24:42] ele entra,
[24:42 - 24:43] senão ele fica vazio.
[24:43 - 24:44] Por quê?
[24:44 - 24:44] Eu estou buscando
[24:44 - 24:45] igual.
[24:46 - 24:46] Quando você vai
[24:46 - 24:47] no igual,
[24:47 - 24:47] pessoal,
[24:47 - 24:48] você está buscando
[24:48 - 24:48] uma coisa
[24:48 - 24:50] muito específica.
[24:50 - 24:51] Então,
[24:51 - 24:51] por exemplo,
[24:51 - 24:51] ó,
[24:51 - 24:52] o campo e-mail
[24:52 - 24:54] é igual a gmail.
[24:55 - 24:56] Eu poderia,
[24:56 - 24:56] por exemplo,
[24:56 - 24:57] vir aqui também,
[24:57 - 24:57] ó,
[24:57 - 24:58] além do campo
[24:58 - 24:59] e-mail,
[24:59 - 25:00] deixa eu pegar
[25:00 - 25:00] para vocês verem
[25:00 - 25:01] aqui algum
[25:01 - 25:01] outro campo.
[25:05 - 25:05] Acho que eu não tenho
[25:05 - 25:06] nenhum.
[25:08 - 25:09] Membro do segmento
[25:09 - 25:10] não é.
[25:10 - 25:11] Modelo do dispositivo
[25:11 - 25:12] igual
[25:12 - 25:14] que Apple,
[25:14 - 25:14] né,
[25:14 - 25:15] por exemplo.
[25:15 - 25:16] Acho que o modelo
[25:16 - 25:16] não,
[25:16 - 25:17] acho que o
[25:17 - 25:17] sistema personal
[25:17 - 25:18] tem uma listinha.
[25:22 - 25:23] O sistema personal
[25:23 - 25:24] do dispositivo.
[25:25 - 25:25] É, ó.
[25:25 - 25:26] Então, assim,
[25:26 - 25:26] nesse caso
[25:26 - 25:27] do igual,
[25:28 - 25:28] né,
[25:28 - 25:29] eu vou ter
[25:29 - 25:30] esse campo aí
[25:30 - 25:32] que me diz
[25:32 - 25:32] assim, ó,
[25:32 - 25:33] o campo e-mail
[25:33 - 25:34] é igual a
[25:34 - 25:36] luis.gmail.com.
[25:36 - 25:37] Eu também posso
[25:37 - 25:39] utilizar o diferente,
[25:39 - 25:40] ou seja,
[25:40 - 25:41] o que não é igual.
[25:41 - 25:41] Então,
[25:41 - 25:42] se eu vier aqui
[25:42 - 25:43] e digitar assim, ó,
[25:43 - 25:46] luis.gmail.com,
[25:47 - 25:48] eu quero todo mundo,
[25:49 - 25:50] menos o Luiz.
[25:51 - 25:52] Então,
[25:52 - 25:52] por exemplo,
[25:52 - 25:53] lembra na aula passada,
[25:53 - 25:53] Rosa,
[25:53 - 25:54] que eu comentei
[25:54 - 25:56] de ter um campo lá
[25:56 - 25:57] para dizer o grau
[25:57 - 25:58] de ansiedade da pessoa?
[25:58 - 25:58] Que a pessoa
[25:58 - 25:59] poderia digitar lá
[25:59 - 26:00] um grau,
[26:00 - 26:01] estou muito ansioso,
[26:01 - 26:02] estou percebendo
[26:02 - 26:03] que estou ansioso
[26:03 - 26:04] ou estou...
[26:04 - 26:05] Está me atrapalhando
[26:05 - 26:05] muito.
[26:06 - 26:06] Você usaria
[26:06 - 26:08] o igual aqui,
[26:08 - 26:08] né?
[26:09 - 26:09] Então,
[26:09 - 26:09] ah, Luiz,
[26:09 - 26:09] eu quero pegar
[26:09 - 26:10] só quem está
[26:10 - 26:12] muito ansioso.
[26:12 - 26:13] Igual,
[26:14 - 26:14] e aqui,
[26:14 - 26:15] você ia listar
[26:15 - 26:16] aqui a opção
[26:16 - 26:17] do muito ansioso.
[26:17 - 26:18] Então,
[26:18 - 26:18] o igual
[26:18 - 26:19] e o diferente,
[26:19 - 26:19] pessoal,
[26:19 - 26:19] o igual
[26:19 - 26:20] e o diferente,
[26:20 - 26:21] você vai buscar
[26:21 - 26:22] itens específicos.
[26:22 - 26:22] O igual,
[26:22 - 26:23] ele é bem mais restrito,
[26:24 - 26:24] né?
[26:24 - 26:24] Então,
[26:24 - 26:25] eu não tenho como usar
[26:25 - 26:25] o igual,
[26:26 - 26:26] por exemplo,
[26:26 - 26:27] o gmail,
[26:27 - 26:27] né?
[26:28 - 26:28] eu vou ter que pôr
[26:28 - 26:29] um e-mail completo.
[26:29 - 26:31] Se eu pôr um gmail
[26:31 - 26:31] só aqui,
[26:32 - 26:32] por exemplo,
[26:33 - 26:33] ó, Luiz,
[26:33 - 26:34] não tem nenhum e-mail
[26:34 - 26:35] que o e-mail é gmail.
[26:36 - 26:36] Eu tenho
[26:36 - 26:38] luiz arroba gmail.com,
[26:38 - 26:39] mas gmail especificamente
[26:39 - 26:41] eu não tenho.
[26:41 - 26:41] Então,
[26:41 - 26:42] é bom ter esse mente,
[26:42 - 26:42] pessoal.
[26:42 - 26:43] Quando você vai usar
[26:43 - 26:44] um campo texto
[26:44 - 26:45] com valor igual,
[26:45 - 26:46] o que tiver aqui,
[26:46 - 26:46] ó,
[26:46 - 26:47] tem que ser igual
[26:47 - 26:48] ao que está salvo
[26:48 - 26:50] no campo do contato.
[26:51 - 26:52] Caso você use diferente,
[26:52 - 26:53] aqui,
[26:53 - 26:54] é a mesma regra,
[26:54 - 26:54] tá bom?
[26:55 - 26:56] Pegar essa parte aqui,
[26:56 - 26:57] pessoal,
[26:57 - 26:58] de você poder usar o igual,
[26:58 - 26:59] ele é bem mais...
[26:59 - 27:00] Para campo texto,
[27:00 - 27:01] a gente acaba não usando
[27:01 - 27:02] muito o igual.
[27:02 - 27:03] A gente usa o igual
[27:03 - 27:04] para campo numérico,
[27:04 - 27:05] depois a gente vai ver
[27:05 - 27:06] o campo do tipo selecione,
[27:07 - 27:07] que ele me dá
[27:07 - 27:08] uma listinha aqui,
[27:08 - 27:08] sabe?
[27:09 - 27:10] Mas o campo igual é assim,
[27:10 - 27:11] o que eu escrevi aqui,
[27:12 - 27:13] vamos supor que o nome
[27:13 - 27:15] seja Luiz, né?
[27:15 - 27:17] Está com L maiúsculo.
[27:17 - 27:19] Se eu colocar um L minúsculo aqui,
[27:19 - 27:20] ele não pega,
[27:20 - 27:21] porque não está igual.
[27:21 - 27:23] Se eu usei acento,
[27:23 - 27:24] não usei acento aqui,
[27:25 - 27:26] também não vai pegar.
[27:26 - 27:26] Tá bom?
[27:26 - 27:28] Então, é bom ficar atento
[27:28 - 27:29] nessa questão aqui do igual.
[27:31 - 27:31] Beleza?
[27:33 - 27:34] Posso continuar aqui?
[27:35 - 27:36] Pode continuar, Luiz.
[27:37 - 27:38] E tem o tal do vazio.
[27:38 - 27:40] Na aula passada,
[27:40 - 27:41] eu comentei com vocês
[27:41 - 27:43] sobre campos boleanos,
[27:44 - 27:44] que eu falei assim,
[27:44 - 27:46] eu posso ter um campo
[27:46 - 27:47] que tem informação,
[27:47 - 27:47] vamos supor,
[27:47 - 27:48] imagina um campo
[27:48 - 27:50] sim ou não, né?
[27:50 - 27:51] Pode ser sim,
[27:52 - 27:52] pode ser não,
[27:53 - 27:54] ou ele pode estar vazio,
[27:54 - 27:55] chama de nulo,
[27:55 - 27:55] ou seja,
[27:55 - 27:56] não está respondido,
[27:56 - 27:57] não está preenchido.
[27:58 - 27:58] Então,
[27:58 - 27:58] não é nem sim,
[27:58 - 27:59] nem não.
[28:00 - 28:01] Aqui no Maltic,
[28:01 - 28:02] eu tenho essa mesma opção.
[28:03 - 28:03] Então, imagina que a Rosa
[28:03 - 28:04] vai falar assim,
[28:04 - 28:04] Luiz,
[28:04 - 28:06] eu quero pegar todo mundo
[28:06 - 28:06] aqui,
[28:06 - 28:08] que não tem telefone,
[28:09 - 28:10] não tem telefone.
[28:11 - 28:11] Então,
[28:11 - 28:12] é todo mundo
[28:12 - 28:13] que o campo telefone
[28:13 - 28:15] está vazio.
[28:16 - 28:17] Então,
[28:17 - 28:17] todo mundo
[28:17 - 28:18] que o campo telefone
[28:18 - 28:19] não estiver preenchido,
[28:19 - 28:20] vai entrar
[28:20 - 28:21] nesse segmento aqui.
[28:22 - 28:22] Porque ela pode
[28:22 - 28:23] montar uma campanha
[28:23 - 28:24] e falar assim,
[28:24 - 28:25] olha gente,
[28:25 - 28:27] é uma campanha
[28:27 - 28:28] com formulário,
[28:28 - 28:28] por exemplo,
[28:28 - 28:29] para poder solicitar
[28:29 - 28:30] uma atualização
[28:30 - 28:31] cadastral,
[28:32 - 28:33] me ajude a conhecer
[28:33 - 28:34] melhor você,
[28:35 - 28:36] ela põe o nome,
[28:36 - 28:36] cidade,
[28:36 - 28:37] o telefone,
[28:37 - 28:37] entendeu?
[28:38 - 28:38] Então,
[28:38 - 28:40] aqui eu consigo pegar
[28:40 - 28:40] todo mundo
[28:40 - 28:41] que não tem
[28:41 - 28:42] um campo específico
[28:42 - 28:43] preenchido.
[28:44 - 28:45] Ou o contrário,
[28:45 - 28:47] eu quero todo mundo
[28:47 - 28:49] que tem telefone,
[28:49 - 28:49] ou seja,
[28:49 - 28:50] todo mundo
[28:50 - 28:51] que o campo telefone
[28:51 - 28:52] não está vazio,
[28:53 - 28:53] ou seja,
[28:53 - 28:54] o campo está preenchido,
[28:54 - 28:55] mesmo que esteja lá
[28:55 - 28:55] zero,
[28:55 - 28:56] zero,
[28:56 - 28:56] zero,
[28:56 - 28:56] zero,
[28:56 - 28:58] o campo está preenchido.
[28:58 - 28:59] Então,
[28:59 - 29:00] eu uso vazio
[29:00 - 29:01] para quem não tem
[29:01 - 29:02] informação
[29:02 - 29:04] e o não está vazio
[29:04 - 29:05] para verificar
[29:05 - 29:06] se o campo
[29:06 - 29:07] tem uma informação.
[29:08 - 29:08] Beleza?
[29:10 - 29:12] No caso do e-mail,
[29:12 - 29:13] a gente usa
[29:13 - 29:14] o famoso
[29:14 - 29:15] caso dos anônimos.
[29:16 - 29:16] Então,
[29:17 - 29:17] todo mundo
[29:17 - 29:18] que não está vazio,
[29:18 - 29:19] ou seja,
[29:19 - 29:20] eu quero todos os contatos
[29:20 - 29:21] que o Maltic tem
[29:21 - 29:22] que tem o e-mail
[29:22 - 29:23] preenchido,
[29:23 - 29:24] porque o cara
[29:24 - 29:25] que não tem,
[29:25 - 29:26] o cara que está no Maltic
[29:26 - 29:27] e não tem o e-mail
[29:27 - 29:28] preenchido
[29:28 - 29:29] é um anônimo,
[29:29 - 29:29] né?
[29:30 - 29:30] Então,
[29:30 - 29:31] esse aqui é um padrão
[29:31 - 29:32] em todo o segmento,
[29:32 - 29:33] pessoal,
[29:33 - 29:33] e eu gosto muito
[29:33 - 29:34] de todo,
[29:34 - 29:35] vou montar um segmento,
[29:36 - 29:37] a primeira coisa
[29:37 - 29:37] que eu coloco
[29:37 - 29:37] é esse daqui,
[29:38 - 29:39] todo mundo
[29:39 - 29:40] que tem e-mail,
[29:40 - 29:40] porque
[29:40 - 29:43] é mais fácil
[29:43 - 29:44] para você poder ir lá
[29:44 - 29:45] e filtrar seus contatos,
[29:45 - 29:46] porque caso você
[29:46 - 29:47] tenha o tracking
[29:47 - 29:47] no seu site,
[29:48 - 29:49] você vai ter uma série
[29:49 - 29:49] de contatos
[29:49 - 29:50] que estão lá
[29:50 - 29:51] só com o IP,
[29:51 - 29:51] né?
[29:51 - 29:52] A gente viu no ano passado,
[29:52 - 29:52] né?
[29:52 - 29:52] A gente pode limpar
[29:52 - 29:53] eles também, né?
[29:54 - 29:54] Mas eles estão ali
[29:54 - 29:55] só atrapalhando
[29:55 - 29:56] sua gente, né?
[29:56 - 29:58] O Maltic está ali
[29:58 - 29:59] só para poder registrar
[29:59 - 30:00] alguma atividade dele
[30:00 - 30:01] para quando ele
[30:01 - 30:02] converter o Maltic
[30:02 - 30:03] para poder puxar
[30:03 - 30:04] o histórico dele.
[30:04 - 30:06] Mas é uma opção interessante
[30:06 - 30:06] isso aqui,
[30:06 - 30:07] o e-mail não está vazio,
[30:08 - 30:09] é uma opção interessante
[30:09 - 30:10] você põe
[30:10 - 30:11] todos os seus e-mails.
[30:12 - 30:14] Alguma dúvida aqui, pessoal?
[30:16 - 30:17] Uma outra coisa
[30:17 - 30:18] que eu posso utilizar
[30:18 - 30:19] aqui no Maltic,
[30:19 - 30:19] né?
[30:20 - 30:21] É esse cara aqui,
[30:21 - 30:21] ó,
[30:21 - 30:21] como.
[30:23 - 30:24] Não sei se alguém aqui
[30:24 - 30:24] já trabalhou
[30:24 - 30:25] com banco de dados,
[30:27 - 30:28] trabalhou especificamente
[30:28 - 30:29] com banco de dados,
[30:30 - 30:31] mas lá no SQL
[30:31 - 30:32] tem o like, né?
[30:33 - 30:34] O like,
[30:34 - 30:35] esse como aqui,
[30:35 - 30:36] ele é diferente do igual.
[30:37 - 30:37] Por quê?
[30:38 - 30:38] Olha aqui
[30:38 - 30:39] para vocês verem, ó.
[30:39 - 30:40] Posso vir aqui
[30:40 - 30:43] colocar um...
[30:43 - 30:47] Quando você usa o como
[30:47 - 30:48] aqui no Maltic,
[30:48 - 30:49] essa opção do like,
[30:50 - 30:50] né?
[30:50 - 30:50] Do como,
[30:51 - 30:51] eu vou buscar
[30:51 - 30:54] um trecho específico
[30:54 - 30:54] em um texto.
[30:55 - 30:55] Então,
[30:55 - 30:56] o meu e-mail é
[30:56 - 30:57] luiz.powertick.com
[30:57 - 30:59] Quando eu uso a opção como,
[31:00 - 31:00] eu posso buscar
[31:00 - 31:01] só quem é
[31:01 - 31:03] arroba.powertick.com
[31:03 - 31:05] arroba.powertick.com
[31:05 - 31:06] tem lá no meu e-mail
[31:06 - 31:07] luiz.powertick.com
[31:07 - 31:07] Então,
[31:07 - 31:09] ele busca só esse trechinho.
[31:09 - 31:10] Só esse trechinho
[31:10 - 31:11] dentro daquele texto.
[31:12 - 31:13] É só essas letrinhas
[31:13 - 31:14] dentro daquele texto.
[31:14 - 31:15] E aí,
[31:15 - 31:15] você pode usar
[31:15 - 31:17] esse operador aqui, né?
[31:17 - 31:18] Que é o porcentagem
[31:18 - 31:18] no começo
[31:18 - 31:20] e o porcentagem
[31:20 - 31:20] no fim, né?
[31:20 - 31:21] Então,
[31:21 - 31:23] quando você usar o como,
[31:23 - 31:24] eu tenho que colocar
[31:24 - 31:25] essa porcentagem aqui
[31:25 - 31:26] no começo
[31:26 - 31:27] e no fim do meu texto.
[31:27 - 31:28] Ah, Luiz,
[31:28 - 31:28] eu posso pegar
[31:28 - 31:29] só quem é Luiz?
[31:30 - 31:30] Pode, ó.
[31:30 - 31:30] Então,
[31:30 - 31:32] todo mundo que tiver Luiz,
[31:33 - 31:33] independente
[31:33 - 31:35] de onde tiver esse Luiz.
[31:35 - 31:35] Está no começo,
[31:36 - 31:36] no meio,
[31:36 - 31:36] no fim,
[31:36 - 31:37] se o domínio for Luiz,
[31:37 - 31:39] se o nome da pessoa
[31:39 - 31:39] for Luiz,
[31:40 - 31:41] se for Luiz Eduardo,
[31:41 - 31:42] Eduardo Luiz,
[31:43 - 31:44] Rogério Luiz,
[31:44 - 31:45] Rose Luiz,
[31:45 - 31:46] vai aparecer.
[31:47 - 31:48] Onde tiver Luiz
[31:48 - 31:49] na palavra e-mail,
[31:50 - 31:51] ele vai aparecer.
[31:52 - 31:53] Pegaram, pessoal,
[31:53 - 31:53] essa questão aqui?
[31:55 - 31:56] e aqui tem um truque ainda.
[31:57 - 31:57] Então,
[31:57 - 31:58] nessa porcentagem aqui,
[31:58 - 31:58] ó,
[31:58 - 32:00] eu coloquei a porcentagem,
[32:00 - 32:01] nesse caso aqui,
[32:01 - 32:02] no começo da palavra.
[32:03 - 32:03] Ou seja,
[32:04 - 32:06] o final do texto
[32:06 - 32:07] tem que ser Luiz,
[32:08 - 32:09] porque ele parou aqui,
[32:09 - 32:09] ó,
[32:09 - 32:11] então ele quer que eu veja
[32:11 - 32:12] qualquer coisa
[32:12 - 32:13] antes de Luiz.
[32:13 - 32:13] Então,
[32:13 - 32:14] pode ser aqui,
[32:15 - 32:16] teste Luiz.
[32:16 - 32:18] O último trecho
[32:18 - 32:19] do e-mail
[32:19 - 32:21] tem que ser Luiz.
[32:21 - 32:22] no caso da PowerChic,
[32:22 - 32:22] por exemplo,
[32:22 - 32:23] aqui, ó,
[32:23 - 32:24] é Luiz
[32:24 - 32:24] arroba
[32:24 - 32:25] PowerChic.com.
[32:26 - 32:26] Então,
[32:26 - 32:27] eu quero pegar aqui, ó,
[32:27 - 32:28] PowerChic.com.
[32:29 - 32:30] Ou seja,
[32:30 - 32:32] ele quer todos os e-mails
[32:32 - 32:34] que terminam
[32:34 - 32:35] com PowerChic.com.
[32:37 - 32:38] Pegaram essa parte aqui,
[32:38 - 32:38] pessoal,
[32:38 - 32:39] de você pôr a porcentagem
[32:39 - 32:40] no começo,
[32:40 - 32:41] ele ignora o começo
[32:41 - 32:43] até chegar nessa palavrinha aqui.
[32:44 - 32:45] Só que tem um problema aqui.
[32:46 - 32:47] Do mesmo modo
[32:47 - 32:48] que ele pega
[32:48 - 32:49] o PowerChic.com,
[32:49 - 32:50] se eu tiver o,
[32:51 - 32:52] vamos supor,
[32:52 - 32:54] rose arroba
[32:54 - 32:56] jpowertic.com.
[32:57 - 32:58] Ela também entra?
[32:59 - 32:59] Porque o final
[32:59 - 33:00] dos dois é
[33:00 - 33:01] a PowerChic.com.
[33:01 - 33:02] Só que um domínio
[33:02 - 33:03] é PowerChic.com.
[33:03 - 33:04] O outro domínio
[33:04 - 33:05] é jpowertic.com.
[33:06 - 33:07] Por isso que eu gosto
[33:07 - 33:08] de pôr o arroba aqui, né?
[33:08 - 33:09] Daí eu evito
[33:09 - 33:10] esse erro aí.
[33:11 - 33:11] Então,
[33:11 - 33:12] tem que ser
[33:12 - 33:13] o arroba
[33:13 - 33:14] PowerChic.com.
[33:15 - 33:15] Luiz,
[33:15 - 33:16] eu quero todo mundo
[33:16 - 33:16] que seja gmail.
[33:17 - 33:17] Aqui, ó,
[33:17 - 33:18] asterisco,
[33:18 - 33:19] porcentagem,
[33:19 - 33:20] arroba
[33:20 - 33:21] gmail.com.
[33:22 - 33:22] E se o cara
[33:22 - 33:23] digitar
[33:23 - 33:24] gmail.com
[33:24 - 33:24] do BR,
[33:25 - 33:25] não entra.
[33:26 - 33:26] Se for
[33:26 - 33:28] gmail.co,
[33:28 - 33:28] né,
[33:28 - 33:29] não entra.
[33:30 - 33:30] Então,
[33:30 - 33:31] tem que ter
[33:31 - 33:32] o arroba
[33:32 - 33:33] gmail.com.
[33:33 - 33:33] Luiz,
[33:33 - 33:34] arroba,
[33:34 - 33:35] gmail.com,
[33:35 - 33:35] ele aceita.
[33:36 - 33:37] Então,
[33:37 - 33:37] é importante
[33:37 - 33:38] ter essa noção aqui,
[33:38 - 33:38] tá?
[33:38 - 33:39] Esse asterisco aqui,
[33:39 - 33:39] ó,
[33:39 - 33:40] o que tiver antes
[33:40 - 33:41] do arroba
[33:41 - 33:42] é como se fosse
[33:42 - 33:42] um coringa.
[33:43 - 33:43] Qualquer coisa
[33:43 - 33:44] ali,
[33:44 - 33:44] ele aceita.
[33:46 - 33:46] E tem o caso
[33:46 - 33:47] também de você
[33:47 - 33:48] pôr a porcentagem
[33:48 - 33:49] no final.
[33:49 - 33:49] Então,
[33:49 - 33:50] Luiz,
[33:50 - 33:51] porcentagem.
[33:52 - 33:53] Nesse caso aqui,
[33:53 - 33:53] ó,
[33:53 - 33:53] eu quero todos
[33:53 - 33:54] os e-mails
[33:54 - 33:55] que começam
[33:55 - 33:56] com Luiz.
[33:56 - 33:56] Então,
[33:57 - 33:58] Luiz.Eduardo,
[33:58 - 33:59] entra.
[33:59 - 34:00] Luiz.henrique,
[34:01 - 34:01] entra.
[34:02 - 34:02] Então,
[34:02 - 34:03] nesse caso aqui,
[34:03 - 34:05] ele vai fazer parte
[34:05 - 34:06] do segmento,
[34:06 - 34:06] né?
[34:07 - 34:07] Agora,
[34:07 - 34:08] vamos supor assim,
[34:08 - 34:10] é Roger Luiz,
[34:11 - 34:11] não entra,
[34:12 - 34:13] porque começa com Roger,
[34:13 - 34:14] não começa com Luiz.
[34:15 - 34:15] Então,
[34:15 - 34:16] é importante ter essa noção,
[34:16 - 34:16] tá,
[34:16 - 34:16] gente?
[34:17 - 34:19] Porcentagem no final,
[34:19 - 34:20] a palavra tem que começar,
[34:20 - 34:22] ou o e-mail tem que começar
[34:22 - 34:23] com essa palavrinha aqui,
[34:23 - 34:23] ó.
[34:24 - 34:25] porcentagem no começo,
[34:25 - 34:26] tem que terminar
[34:26 - 34:28] com essa palavrinha aqui,
[34:28 - 34:29] ó.
[34:30 - 34:31] Caso eu coloque
[34:31 - 34:33] porcentagem no começo
[34:33 - 34:33] e no fim,
[34:34 - 34:35] tanto faz a posição
[34:35 - 34:36] que tiver ali.
[34:36 - 34:37] Mesmo assim,
[34:37 - 34:38] ele vai encaixar,
[34:38 - 34:39] ele vai aceitar.
[34:39 - 34:40] Pegaram essa parte aqui,
[34:40 - 34:40] pessoal?
[34:41 - 34:41] Alguém tem alguma dúvida
[34:41 - 34:42] disso aqui?
[34:42 - 34:43] Isso aqui é importante,
[34:43 - 34:43] viu?
[34:43 - 34:43] A gente usa bastante
[34:43 - 34:44] isso aqui na hora
[34:44 - 34:45] de montar um segmento
[34:45 - 34:45] com texto, né?
[34:45 - 34:47] Ou buscar uma palavrinha
[34:47 - 34:48] específica no texto.
[34:51 - 34:52] Pegou?
[34:52 - 34:52] Pegou?
[34:52 - 34:54] Luiz, mas qual é o exemplo
[34:54 - 34:55] assim do dia a dia?
[34:56 - 34:57] É para domínio mesmo,
[34:57 - 34:58] ou de domínio mesmo.
[34:59 - 34:59] Ah, tá.
[35:00 - 35:00] Mas isso aí,
[35:01 - 35:02] quando quiser buscar,
[35:02 - 35:04] por exemplo...
[35:04 - 35:05] O exemplo caso assim,
[35:05 - 35:05] Tiago,
[35:06 - 35:06] assim, ó.
[35:06 - 35:07] Vou dar um exemplo assim.
[35:08 - 35:09] A gente tem uma lista
[35:09 - 35:10] com 10 mil contatos.
[35:10 - 35:11] Você fala assim,
[35:11 - 35:11] Luiz,
[35:11 - 35:12] eu vou mandar um e-mail hoje.
[35:12 - 35:13] Eu vou mandar um broadcast
[35:13 - 35:14] hoje.
[35:14 - 35:16] Você pode ter um segmento
[35:16 - 35:16] só com Gmail.
[35:17 - 35:19] O Gmail é o mais fácil
[35:19 - 35:21] de entregar e-mail, né?
[35:21 - 35:22] Então, você manda
[35:22 - 35:23] primeiro, você manda
[35:23 - 35:25] só para quem é Gmail.
[35:25 - 35:26] Você pode montar
[35:26 - 35:27] um outro segmento
[35:27 - 35:29] onde você vai colocar
[35:29 - 35:32] o complicado.
[35:32 - 35:34] O Hotmail e o iCloud,
[35:34 - 35:34] por exemplo.
[35:35 - 35:35] Então, você sabe
[35:35 - 35:36] que essa listinha aqui
[35:36 - 35:38] vai entregar mais fácil.
[35:38 - 35:39] Hotmail e iCloud
[35:39 - 35:41] são muito mais restritos.
[35:42 - 35:43] É numa segunda leva
[35:43 - 35:44] que você está fazendo.
[35:45 - 35:47] E uma outra lista
[35:47 - 35:48] que não é nem Gmail,
[35:48 - 35:49] nem Hotmail,
[35:49 - 35:49] nem iCloud.
[35:49 - 35:49] ou seja,
[35:49 - 35:50] todo o restante
[35:50 - 35:51] da sua base.
[35:51 - 35:52] Essa você manda
[35:52 - 35:53] por último,
[35:53 - 35:53] por exemplo.
[35:54 - 35:54] Então, assim,
[35:55 - 35:56] é mais comum
[35:56 - 35:57] usar nesse sentido,
[35:57 - 35:57] entendeu?
[35:58 - 35:59] Você queria separar
[35:59 - 36:01] pelos domínios populares, né?
[36:01 - 36:02] Então, o Gmail
[36:02 - 36:03] que é o mais popular
[36:03 - 36:03] primeiro,
[36:03 - 36:04] depois o restante.
[36:06 - 36:07] Essa parte aí eu entendi.
[36:08 - 36:08] A minha dúvida,
[36:08 - 36:09] na verdade,
[36:09 - 36:09] é a seguinte.
[36:09 - 36:10] Por exemplo,
[36:10 - 36:11] porque para fazer
[36:11 - 36:12] nesse sistema
[36:12 - 36:13] que você falou
[36:13 - 36:14] de mandar para o Gmail,
[36:14 - 36:15] Hotmail e Cloud,
[36:16 - 36:16] eu poderia usar
[36:16 - 36:17] a opção Contain, né?
[36:19 - 36:20] Pode ser a Contain também,
[36:20 - 36:21] aqui embaixo.
[36:22 - 36:22] A minha dúvida
[36:22 - 36:23] é ser...
[36:23 - 36:23] Só que o Contain,
[36:24 - 36:25] o Contain é isso aqui, ó.
[36:25 - 36:27] Do Contain para o Como, né?
[36:28 - 36:28] É questão,
[36:28 - 36:29] o Contain,
[36:29 - 36:30] ele é como se fosse
[36:30 - 36:31] esse com dois aqui, ó.
[36:31 - 36:32] Então, por exemplo,
[36:32 - 36:33] o Partip.com, certo?
[36:34 - 36:35] Certo.
[36:35 - 36:35] Aí, vamos supor
[36:35 - 36:36] que você fala assim,
[36:36 - 36:37] ó, Luiz,
[36:37 - 36:37] é,
[36:37 - 36:39] PowerTip.com.br,
[36:40 - 36:41] esse cara também aceita.
[36:42 - 36:43] Porque ele tem um asterisco,
[36:43 - 36:44] então pode ter o que quiser
[36:44 - 36:45] para o final aqui.
[36:46 - 36:47] Então, o Contain,
[36:47 - 36:47] vamos supor,
[36:47 - 36:49] no Gmail.com.
[36:49 - 36:50] Se a pessoa digitar
[36:50 - 36:52] Gmail.com.br,
[36:52 - 36:52] não existe.
[36:53 - 36:54] Então, é a maneira
[36:54 - 36:54] que você tem
[36:54 - 36:56] de fazer
[36:56 - 36:57] esse filtro dinâmico
[36:57 - 36:58] no texto, né?
[36:58 - 36:59] Vamos dizer assim,
[36:59 - 37:01] mas aplicar uma rigidez ali.
[37:01 - 37:01] Falar assim,
[37:01 - 37:01] olha,
[37:01 - 37:02] se for
[37:02 - 37:04] PowerTip.com.br,
[37:04 - 37:04] não entra.
[37:05 - 37:05] Por quê?
[37:05 - 37:07] Porque eu não tenho
[37:07 - 37:08] um asterisco no final aqui, ó.
[37:08 - 37:09] Então, tem que ser,
[37:09 - 37:10] tem que terminar
[37:10 - 37:11] com o PowerTip.com.
[37:12 - 37:13] Entendeu?
[37:13 - 37:13] Entendi.
[37:14 - 37:14] O Contain,
[37:15 - 37:16] aonde tiver
[37:16 - 37:17] a PowerTip.com,
[37:17 - 37:18] ele aceita.
[37:18 - 37:18] Então,
[37:19 - 37:20] pode ser,
[37:20 - 37:20] por exemplo,
[37:20 - 37:21] PowerTip.com,
[37:22 - 37:23] arroba gmail.com.
[37:24 - 37:25] Esse e-mail,
[37:25 - 37:26] ele iria aceitar.
[37:26 - 37:26] Entendeu?
[37:26 - 37:27] Entendi.
[37:27 - 37:28] Agora,
[37:28 - 37:28] aqui não.
[37:28 - 37:29] Aqui eu estou
[37:29 - 37:30] mandando que o final
[37:30 - 37:32] seja PowerTip.com.
[37:33 - 37:33] Só que,
[37:33 - 37:34] se eu pôr o arroba aqui,
[37:34 - 37:35] é melhor ainda,
[37:35 - 37:35] porque,
[37:35 - 37:35] eu falei para vocês,
[37:36 - 37:37] se eu não põe um arroba aqui,
[37:37 - 37:38] é,
[37:38 - 37:39] LuizPoerTip.com,
[37:40 - 37:40] imagina um e-mail
[37:40 - 37:41] chamado
[37:41 - 37:42] contato,
[37:42 - 37:42] arroba,
[37:43 - 37:44] LuizPoerTip.com.
[37:45 - 37:46] Ele ia aceitar,
[37:46 - 37:47] se tivesse,
[37:47 - 37:48] se tivesse esse,
[37:49 - 37:49] aqui, ó,
[37:49 - 37:50] sem o arroba ali,
[37:50 - 37:50] entendeu?
[37:50 - 37:53] você põe um arroba aqui
[37:53 - 37:55] para bloquear
[37:55 - 37:55] domínios,
[37:56 - 37:56] domínios,
[37:56 - 37:57] tipo phishing, né?
[37:58 - 37:59] Ele parece que é,
[37:59 - 37:59] mas não é,
[37:59 - 37:59] entendeu?
[38:01 - 38:02] Entendi.
[38:02 - 38:03] O contém,
[38:03 - 38:04] o contém é a mesma coisa,
[38:04 - 38:05] gente, ó,
[38:05 - 38:05] o contém é assim,
[38:06 - 38:06] ó,
[38:06 - 38:06] você não precisa pôr
[38:06 - 38:08] a porcentagem nele,
[38:09 - 38:09] mas, assim,
[38:09 - 38:11] aonde tiver a palavra
[38:11 - 38:12] que ele aceita.
[38:12 - 38:13] Então, a Rose,
[38:14 - 38:16] vamos supor que a Rose
[38:16 - 38:17] quer mandar um e-mail
[38:17 - 38:18] para todo mundo
[38:18 - 38:18] que se chama Tiago.
[38:19 - 38:19] Ela vai vir aqui,
[38:19 - 38:19] ó,
[38:19 - 38:20] vai pôr Tiago aqui, ó.
[38:20 - 38:23] Todos os contatos
[38:23 - 38:25] que tiverem Tiago
[38:25 - 38:26] em algum lugar
[38:26 - 38:27] do e-mail dele,
[38:28 - 38:29] tanto antes do arroba,
[38:29 - 38:30] quanto depois do arroba,
[38:31 - 38:32] vai entrar nesse segmento aqui,
[38:34 - 38:35] usando o contém, né?
[38:35 - 38:37] Então, o como Tiago
[38:37 - 38:38] é um pouco mais,
[38:38 - 38:39] é mais poderoso,
[38:39 - 38:40] vamos dizer assim, né?
[38:40 - 38:41] Porque você controla
[38:41 - 38:42] como que você quer, né?
[38:43 - 38:43] Então, olha,
[38:43 - 38:44] eu quero que comece
[38:44 - 38:45] com Tiago.
[38:47 - 38:47] Aqui, né?
[38:47 - 38:48] Então, tem que,
[38:48 - 38:49] as primeiras letras
[38:49 - 38:50] tem que ser Tiago.
[38:51 - 38:52] Eu coloquei o...
[38:52 - 38:53] Eu pus como como aqui
[38:53 - 38:56] e coloquei a porcentagem.
[38:56 - 38:57] Luiz Tiago
[38:57 - 38:58] não vai entrar,
[38:59 - 38:59] porque o Luiz
[38:59 - 39:00] começa com Luiz,
[39:00 - 39:01] não com Tiago.
[39:02 - 39:02] Entendeu, Tiago?
[39:03 - 39:03] Agora,
[39:03 - 39:05] se fosse o contém ali,
[39:05 - 39:06] ele ia aceitar
[39:06 - 39:07] o Luiz Tiago
[39:07 - 39:07] e ia entrar.
[39:08 - 39:08] Porque tanto faz
[39:08 - 39:09] para ele estar
[39:09 - 39:09] no começo,
[39:09 - 39:10] no fim.
[39:10 - 39:11] O que importa
[39:11 - 39:11] para o contém
[39:11 - 39:12] é que tenha
[39:12 - 39:12] a palavra Tiago
[39:12 - 39:13] no texto.
[39:15 - 39:15] Pegou?
[39:15 - 39:17] pegou ali?
[39:19 - 39:19] Tranquilo.
[39:20 - 39:20] É, vamos supor assim,
[39:20 - 39:21] imagina que você
[39:21 - 39:22] tem um campo ali,
[39:22 - 39:22] por exemplo,
[39:23 - 39:23] chamado
[39:23 - 39:27] último produto
[39:27 - 39:28] comprado.
[39:28 - 39:29] E você vai salvar
[39:29 - 39:30] lá o nome do produto.
[39:31 - 39:31] E você quer pegar
[39:31 - 39:32] todo mundo
[39:32 - 39:32] que comprou
[39:32 - 39:33] uma camiseta.
[39:34 - 39:35] Então, beleza,
[39:35 - 39:35] você vem aqui,
[39:35 - 39:36] contém
[39:36 - 39:37] e pôr
[39:37 - 39:39] camiseta.
[39:39 - 39:39] Então,
[39:39 - 39:40] todo mundo
[39:40 - 39:41] que tiver um campo
[39:41 - 39:41] lá,
[39:41 - 39:42] último produto,
[39:42 - 39:45] camiseta azul,
[39:45 - 39:46] camisa vermelha,
[39:46 - 39:47] tendo a camiseta
[39:47 - 39:47] no nome,
[39:48 - 39:49] ele vai aceitar.
[39:49 - 39:49] Entendeu?
[39:51 - 39:51] Entendeu, Tiago?
[39:51 - 39:52] Isso aqui?
[39:54 - 39:54] Entendi, Luiz.
[39:55 - 39:56] Tem as aplicações,
[39:56 - 39:57] né,
[39:57 - 39:57] assim,
[39:57 - 39:58] disso aqui.
[39:59 - 40:00] E temos também
[40:00 - 40:01] o não é.
[40:02 - 40:02] O não é
[40:02 - 40:04] é o contrário
[40:04 - 40:04] do como.
[40:05 - 40:05] Então,
[40:05 - 40:06] eu quero todo mundo
[40:06 - 40:09] que no campo
[40:09 - 40:09] e-mail
[40:09 - 40:11] não tenha
[40:11 - 40:12] em nenhum lugar
[40:12 - 40:13] aqui,
[40:13 - 40:13] ó,
[40:13 - 40:14] powertick.com.
[40:14 - 40:15] O caso aqui
[40:15 - 40:15] tem que pôr aqui,
[40:15 - 40:15] né?
[40:16 - 40:17] É o contrário
[40:17 - 40:18] do like,
[40:18 - 40:18] né?
[40:18 - 40:18] Então,
[40:18 - 40:19] eu vou pegar
[40:19 - 40:20] todos os e-mails
[40:20 - 40:21] menos o powertick.com.
[40:22 - 40:22] O que eu falei
[40:22 - 40:23] pra vocês,
[40:23 - 40:23] você pode criar
[40:23 - 40:24] uma lista
[40:24 - 40:24] pra pegar
[40:24 - 40:25] todo mundo
[40:25 - 40:25] que seja gmail
[40:25 - 40:27] e criar uma lista
[40:27 - 40:28] com todo mundo
[40:28 - 40:29] que não é gmail,
[40:29 - 40:30] né?
[40:30 - 40:30] Pra poder dividir
[40:30 - 40:31] a sua base
[40:31 - 40:31] em dois,
[40:31 - 40:32] por exemplo.
[40:32 - 40:33] Então,
[40:33 - 40:33] entenda que
[40:33 - 40:34] a sua métrica
[40:34 - 40:34] com gmail
[40:34 - 40:35] vai ser uma,
[40:35 - 40:36] mas a sua métrica
[40:36 - 40:37] com não gmail
[40:37 - 40:38] vai ser outra,
[40:38 - 40:38] né?
[40:39 - 40:39] A gente vai falar
[40:39 - 40:40] muito disso
[40:40 - 40:42] na hora de entregabilidade,
[40:42 - 40:42] né?
[40:42 - 40:43] Quando tiver no modo
[40:43 - 40:44] de entregabilidade.
[40:44 - 40:45] Mas isso aqui
[40:45 - 40:46] é um recurso
[40:46 - 40:47] muito poderoso
[40:47 - 40:47] do Maltic.
[40:47 - 40:48] Eu poder filtrar
[40:48 - 40:49] dessa maneira
[40:49 - 40:50] os contatos,
[40:50 - 40:50] né?
[40:50 - 40:51] Isso aí, Thiago,
[40:51 - 40:51] você vai usar
[40:51 - 40:52] pra domínio,
[40:52 - 40:53] pra,
[40:53 - 40:53] como eu disse,
[40:53 - 40:53] né?
[40:54 - 40:54] Assim,
[40:54 - 40:55] textinhos específicos
[40:55 - 40:56] no corpo,
[40:56 - 40:57] em algum lugar,
[40:57 - 40:58] em algum lugar ali.
[40:59 - 40:59] Então,
[40:59 - 40:59] assim,
[41:00 - 41:01] tem gente
[41:01 - 41:02] que monta segmento
[41:02 - 41:04] filtrando todo mundo
[41:04 - 41:05] que tenha contato
[41:05 - 41:06] no nome,
[41:06 - 41:06] né?
[41:06 - 41:07] Que são aqueles e-mails
[41:07 - 41:08] que não tem
[41:08 - 41:09] no nome de uma pessoa,
[41:09 - 41:09] né?
[41:09 - 41:10] São e-mails que não são
[41:10 - 41:11] de nome de pessoas.
[41:12 - 41:12] Contato,
[41:12 - 41:13] atendimento,
[41:13 - 41:14] suporte,
[41:15 - 41:15] financeiro,
[41:16 - 41:16] não responda,
[41:17 - 41:17] sabe esses e-mails assim?
[41:18 - 41:18] Então,
[41:18 - 41:19] você consegue filtrar
[41:19 - 41:21] quem são e-mails
[41:21 - 41:21] que,
[41:22 - 41:23] teoricamente,
[41:23 - 41:24] são de uma pessoa
[41:24 - 41:26] e quem são os e-mails
[41:26 - 41:28] que são desses contatos,
[41:29 - 41:29] a gente chama de
[41:29 - 41:30] role or business,
[41:30 - 41:30] né?
[41:30 - 41:31] E-mails
[41:31 - 41:32] de cargo
[41:32 - 41:33] ou de alguma coisa
[41:33 - 41:34] de negócio,
[41:34 - 41:34] né?
[41:35 - 41:36] Tem gente que não manda,
[41:36 - 41:37] eu conheço cliente
[41:37 - 41:38] que não manda e-mail
[41:38 - 41:39] que não cede
[41:39 - 41:40] para uma pessoa.
[41:40 - 41:40] Então,
[41:40 - 41:41] ele filtra aqui
[41:41 - 41:42] atendimento,
[41:42 - 41:42] suporte,
[41:43 - 41:43] help,
[41:43 - 41:44] ele busca
[41:44 - 41:45] essas palavrinhas.
[41:45 - 41:46] Tem essa palavrinha,
[41:46 - 41:47] ele não manda.
[41:48 - 41:50] Vai do seu critério aí,
[41:50 - 41:50] entendeu?
[41:51 - 41:52] Pegou aqui?
[41:55 - 41:55] Beleza.
[41:56 - 41:57] Esse de texto
[41:57 - 41:59] é o mais poderoso,
[41:59 - 41:59] né?
[41:59 - 41:59] Assim,
[41:59 - 42:00] de...
[42:00 - 42:01] Aí, pessoal,
[42:01 - 42:02] a gente também tem aqui
[42:02 - 42:03] a expressão regular.
[42:04 - 42:05] Expressão regular
[42:05 - 42:06] é um assunto
[42:06 - 42:07] super complexo,
[42:07 - 42:08] não sei se vocês já
[42:08 - 42:09] se depararam
[42:09 - 42:10] com uma questão
[42:10 - 42:11] de expressão regular.
[42:12 - 42:12] Então,
[42:12 - 42:12] imagina o seguinte,
[42:13 - 42:13] Tiago,
[42:14 - 42:15] você salvou aqui
[42:15 - 42:16] como texto
[42:16 - 42:18] o campo telefone,
[42:18 - 42:18] certo?
[42:20 - 42:21] E aí você fala assim,
[42:21 - 42:21] Luiz,
[42:21 - 42:22] eu quero saber
[42:22 - 42:23] todo mundo
[42:23 - 42:24] que me passou
[42:24 - 42:25] o DDD.
[42:27 - 42:28] Como fazer isso?
[42:29 - 42:29] Então,
[42:29 - 42:30] vai ter lá
[42:30 - 42:30] o custódio
[42:30 - 42:31] que preencheu
[42:31 - 42:32] de um jeito,
[42:32 - 42:33] vai ter a Sara
[42:33 - 42:34] que fez de outro
[42:34 - 42:35] e eu fui lá
[42:35 - 42:36] e coloquei de outro.
[42:36 - 42:37] Com expressão regular,
[42:38 - 42:39] você consegue
[42:39 - 42:40] trabalhar melhor
[42:40 - 42:42] essa cadeia de texto,
[42:42 - 42:43] né?
[42:43 - 42:43] Então,
[42:43 - 42:43] assim,
[42:43 - 42:44] é um...
[42:44 - 42:45] Você colaria aqui,
[42:45 - 42:45] né?
[42:45 - 42:45] Assim,
[42:45 - 42:46] você tem que achar
[42:46 - 42:47] um maluco aí
[42:47 - 42:47] que monte
[42:47 - 42:49] expressões regulares,
[42:50 - 42:50] né?
[42:50 - 42:51] E o Malte
[42:51 - 42:51] que vai fazer
[42:51 - 42:53] esse processamento.
[42:53 - 42:53] Então,
[42:53 - 42:54] basicamente,
[42:54 - 42:55] uma expressão regular,
[42:55 - 42:56] ela verifica
[42:56 - 42:57] itens na cadeia
[42:57 - 42:58] de caracteres.
[42:59 - 42:59] Então,
[42:59 - 43:00] imagina que a Rose
[43:00 - 43:00] vai falar,
[43:00 - 43:01] Luiz,
[43:01 - 43:02] eu quero todo mundo
[43:02 - 43:04] que não tenha...
[43:04 - 43:06] que tenha nome
[43:06 - 43:07] e sobrenome.
[43:08 - 43:08] Ou seja,
[43:08 - 43:09] a pessoa tem
[43:09 - 43:10] um conjunto
[43:10 - 43:11] de palavras,
[43:11 - 43:12] tem um espaço,
[43:13 - 43:14] mais um outro conjunto
[43:14 - 43:14] de palavras,
[43:14 - 43:15] por exemplo.
[43:16 - 43:16] Que,
[43:16 - 43:16] no caso,
[43:16 - 43:17] seria o sobrenome
[43:17 - 43:18] dela, né?
[43:19 - 43:20] Você consegue
[43:20 - 43:20] filtrar isso
[43:20 - 43:21] com expressão regular.
[43:21 - 43:23] Luiz,
[43:23 - 43:23] eu quero todo mundo
[43:23 - 43:24] que tenha número
[43:24 - 43:25] no e-mail.
[43:26 - 43:26] De novo,
[43:27 - 43:27] né?
[43:27 - 43:27] Tem gente
[43:27 - 43:28] que não gosta
[43:28 - 43:29] de entregar e-mail
[43:29 - 43:30] para quem tem número.
[43:30 - 43:31] Geralmente,
[43:31 - 43:31] o robozinho
[43:31 - 43:32] faz número
[43:32 - 43:32] no e-mail, né?
[43:33 - 43:34] Então,
[43:34 - 43:34] é um critério
[43:34 - 43:36] também de entregabilidade,
[43:36 - 43:36] né?
[43:36 - 43:36] Ó,
[43:36 - 43:37] eu vou filtrar
[43:37 - 43:37] minha base.
[43:37 - 43:38] Todo mundo
[43:38 - 43:38] que tem letras
[43:38 - 43:40] e eu vou filtrar
[43:40 - 43:41] quem é Gmail.
[43:41 - 43:41] Tem número
[43:41 - 43:42] de e-mail
[43:42 - 43:42] e não tem número,
[43:43 - 43:43] dando um exemplo.
[43:45 - 43:45] Então,
[43:45 - 43:45] assim,
[43:45 - 43:46] a expressão regular,
[43:46 - 43:47] ela permite
[43:47 - 43:48] que a pessoa trabalhe
[43:48 - 43:49] mais o termo.
[43:49 - 43:50] Porém,
[43:50 - 43:51] ela é um assunto
[43:51 - 43:53] extremamente complexo.
[43:53 - 43:54] Geralmente,
[43:54 - 43:54] você vai achar
[43:54 - 43:55] um código,
[43:55 - 43:56] um site
[43:56 - 43:56] que te dá
[43:56 - 43:57] um monte de código
[43:57 - 43:58] de expressão regular
[43:58 - 43:58] pronto
[43:58 - 44:00] e você vai utilizar ele,
[44:00 - 44:01] né?
[44:01 - 44:01] Então,
[44:02 - 44:02] assim,
[44:02 - 44:03] mas o Mount
[44:03 - 44:03] é uma das poucas
[44:03 - 44:04] ferramentas
[44:04 - 44:05] que permite
[44:05 - 44:06] que você use
[44:06 - 44:07] expressão regular
[44:07 - 44:09] para filtrar contato.
[44:10 - 44:10] Por quê, né?
[44:10 - 44:12] O processamento
[44:12 - 44:13] disso é muito grande.
[44:14 - 44:15] Se você fazer
[44:15 - 44:16] um segmento ali
[44:16 - 44:17] com um like,
[44:17 - 44:18] com como,
[44:18 - 44:19] com como tem,
[44:19 - 44:19] você vai ver
[44:19 - 44:20] que ele roda
[44:20 - 44:21] rapidinho até.
[44:22 - 44:22] Agora,
[44:23 - 44:23] quando você monta
[44:23 - 44:24] um segmento
[44:24 - 44:25] com expressão regular,
[44:26 - 44:27] aí o bicho pega.
[44:27 - 44:28] Aí demora mesmo, né?
[44:28 - 44:29] Porque ele tem
[44:29 - 44:30] muito mais processamento ali.
[44:31 - 44:32] Mas é legal você ver
[44:32 - 44:32] que o Mount
[44:32 - 44:34] tem esse poder aqui, né?
[44:34 - 44:34] De você poder
[44:34 - 44:35] utilizar isso daqui.
[44:37 - 44:37] Aí, pessoal,
[44:37 - 44:38] a gente tem aqui, ó,
[44:38 - 44:39] o começar com
[44:39 - 44:41] e finalizar com,
[44:41 - 44:42] que é o mesmo esquema
[44:42 - 44:43] que a gente viu
[44:43 - 44:44] aqui no como, né?
[44:44 - 44:45] Quando eu ponho lá
[44:45 - 44:46] a minha porcentagem.
[44:47 - 44:47] Então, eu quero
[44:47 - 44:48] todo o e-mail
[44:48 - 44:49] que finaliza
[44:49 - 44:50] com arroba
[44:50 - 44:52] powertik.com.
[44:53 - 44:54] Então, tem que ter um,
[44:54 - 44:56] tem que ser um e-mail mesmo, né?
[44:56 - 44:57] Para ter o arroba ali.
[44:57 - 44:58] Ah, ô Luiz,
[44:58 - 45:00] o powertik.com.br
[45:00 - 45:01] entra?
[45:01 - 45:02] Não, porque eu coloquei
[45:02 - 45:03] powertik.com só aqui.
[45:04 - 45:05] Ah, aqui eu quero
[45:05 - 45:05] todo mundo
[45:05 - 45:06] que finaliza
[45:06 - 45:07] com gmail.com.
[45:08 - 45:09] Ou que,
[45:09 - 45:10] aqui, ó,
[45:10 - 45:11] começar
[45:11 - 45:12] ou finalizar, né?
[45:12 - 45:13] Então, eu quero
[45:13 - 45:13] todo mundo
[45:13 - 45:14] que começa
[45:14 - 45:16] como contato.
[45:17 - 45:18] Eu posso vir aqui
[45:18 - 45:19] e colocar de novo,
[45:19 - 45:19] aqui, ó,
[45:19 - 45:20] e-mail.
[45:23 - 45:24] Ou
[45:24 - 45:27] começa
[45:27 - 45:27] com
[45:27 - 45:31] atendimento.
[45:31 - 45:33] Ou que começa
[45:33 - 45:34] com e-mail.
[45:35 - 45:36] Ou
[45:36 - 45:37] começa
[45:37 - 45:38] com
[45:38 - 45:41] suporte.
[45:42 - 45:43] Então, essa
[45:43 - 45:44] é uma maneira
[45:44 - 45:44] que você tem
[45:44 - 45:45] de fazer
[45:45 - 45:49] esse segmento
[45:49 - 45:49] aí de
[45:49 - 45:50] hold your business, né?
[45:50 - 45:50] Você
[45:50 - 45:52] filtrar quem
[45:52 - 45:53] não colocou
[45:53 - 45:54] o nome de pessoas
[45:54 - 45:54] ali, entendeu?
[45:55 - 45:56] E o mesmo acontece
[45:56 - 45:57] por finalizar com, né?
[45:57 - 45:58] Mas no caso
[45:58 - 45:59] de um e-mail,
[45:59 - 46:00] você começa
[46:00 - 46:00] com o nome
[46:00 - 46:01] e finaliza
[46:01 - 46:01] com o domínio, né?
[46:02 - 46:03] Mas tem essa diferença,
[46:04 - 46:04] entendeu?
[46:04 - 46:05] Imagina que você vai
[46:05 - 46:06] filtrar código
[46:06 - 46:06] de produto.
[46:07 - 46:08] Você quer
[46:08 - 46:09] todo o produto
[46:09 - 46:09] que começa
[46:09 - 46:10] com KB.
[46:11 - 46:11] Então,
[46:11 - 46:12] é começar com
[46:12 - 46:13] KB.
[46:14 - 46:15] Independente
[46:15 - 46:15] do qual seja
[46:15 - 46:16] o restante
[46:16 - 46:16] desse código
[46:16 - 46:17] de produto aí,
[46:17 - 46:17] mas que começa
[46:17 - 46:18] com KB.
[46:19 - 46:19] Ou você quer
[46:19 - 46:20] que todo o produto
[46:20 - 46:21] que finaliza
[46:21 - 46:22] com 2022,
[46:22 - 46:23] o final,
[46:23 - 46:24] os últimos
[46:24 - 46:24] dígitos desse produto
[46:24 - 46:25] são em 2022.
[46:26 - 46:26] Então,
[46:26 - 46:27] eu vou finalizar
[46:27 - 46:28] com...
[46:28 - 46:29] Beleza?
[46:29 - 46:29] Aqui, pessoal,
[46:29 - 46:30] essa questão aqui
[46:30 - 46:33] de fazer isso daqui?
[46:35 - 46:36] Ali,
[46:36 - 46:37] você coloca
[46:37 - 46:38] o E ou...
[46:38 - 46:39] Você coloca
[46:39 - 46:39] o OU, né?
[46:40 - 46:41] Mas o que significa
[46:41 - 46:42] isso?
[46:42 - 46:43] Explicar isso agora.
[46:44 - 46:45] A Rosa
[46:45 - 46:46] está conectada
[46:46 - 46:47] aqui.
[46:48 - 46:48] O E, pessoal,
[46:49 - 46:50] esse aqui é um operador
[46:50 - 46:50] lógico.
[46:51 - 46:51] Então,
[46:51 - 46:52] quando eu uso
[46:52 - 46:52] OU,
[46:53 - 46:53] aqui no caso
[46:53 - 46:54] eu usei o OU,
[46:54 - 46:55] qualquer um
[46:55 - 46:56] desses três
[46:56 - 46:57] que for verdadeiro,
[46:58 - 46:59] ele vai entrar
[46:59 - 47:00] nesse segmento aqui.
[47:01 - 47:01] Então,
[47:01 - 47:02] imagina o e-mail
[47:02 - 47:03] atendimento
[47:03 - 47:03] arroba
[47:03 - 47:04] powertic.com.
[47:04 - 47:05] Esse e-mail não existe,
[47:05 - 47:06] mas imagina ele.
[47:07 - 47:07] Como eu tenho
[47:07 - 47:08] atendimento aqui,
[47:08 - 47:09] ele vai entrar.
[47:10 - 47:10] Agora,
[47:10 - 47:11] imagina o e-mail
[47:11 - 47:12] help
[47:12 - 47:12] arroba
[47:12 - 47:13] powertic.com.
[47:14 - 47:15] Ele não está
[47:15 - 47:15] nem aqui,
[47:15 - 47:16] nem aqui,
[47:16 - 47:16] nem aqui.
[47:16 - 47:17] Nenhum dos três.
[47:18 - 47:18] Então,
[47:18 - 47:18] ele não vai entrar.
[47:19 - 47:20] Então,
[47:20 - 47:20] quando você usa
[47:20 - 47:21] o OU,
[47:21 - 47:22] qualquer um
[47:22 - 47:23] das opções
[47:23 - 47:23] que tiver aqui,
[47:24 - 47:25] qualquer uma,
[47:25 - 47:26] se tivesse
[47:26 - 47:26] 20 opções,
[47:26 - 47:27] se uma
[47:27 - 47:29] for verdadeira,
[47:29 - 47:30] ele dá
[47:30 - 47:30] como positivo.
[47:31 - 47:32] Quando você usa
[47:32 - 47:33] o E,
[47:33 - 47:34] operador E aqui,
[47:35 - 47:37] todas as três
[47:37 - 47:37] tem que bater.
[47:38 - 47:39] Todas as três
[47:39 - 47:39] tem que ser
[47:39 - 47:40] positivo.
[47:41 - 47:41] Entendeu?
[47:41 - 47:42] Então,
[47:42 - 47:42] assim,
[47:42 - 47:43] aí é mais restrito.
[47:44 - 47:44] Então,
[47:44 - 47:44] eu quero,
[47:46 - 47:46] assim,
[47:46 - 47:47] nesse caso
[47:47 - 47:48] que seria impossível
[47:48 - 47:49] eu usar isso daqui,
[47:49 - 47:50] mas imagina
[47:50 - 47:51] que a pessoa
[47:51 - 47:51] tem que ter
[47:51 - 47:52] Luiz no nome,
[47:53 - 47:53] tem que ter
[47:53 - 47:54] Eduardo no nome
[47:54 - 47:56] Luiz e Eduardo.
[47:56 - 47:56] Então,
[47:56 - 47:57] tem que ser
[47:57 - 47:57] Luiz Eduardo.
[47:58 - 47:58] Entendeu?
[47:59 - 47:59] Luiz Henrique
[47:59 - 48:00] vai entrar?
[48:00 - 48:00] Não,
[48:00 - 48:02] porque tem o Luiz,
[48:02 - 48:03] mas não tem o Eduardo,
[48:03 - 48:04] então ele não entra.
[48:04 - 48:04] Entendeu?
[48:05 - 48:05] Então,
[48:05 - 48:06] quando você usa o E,
[48:07 - 48:08] tudo que colocar aqui
[48:08 - 48:09] tem que dar positivo.
[48:10 - 48:10] Todos os filtros
[48:10 - 48:11] que tiverem aqui
[48:11 - 48:12] tem que atender.
[48:12 - 48:14] Quando você usa o OU,
[48:14 - 48:15] qualquer um,
[48:15 - 48:16] assim,
[48:16 - 48:17] se for todos,
[48:17 - 48:17] beleza,
[48:17 - 48:18] mas pelo menos um
[48:18 - 48:19] atender,
[48:20 - 48:20] ele vai poder
[48:20 - 48:21] entrar aqui.
[48:22 - 48:23] Pegaram essa parte
[48:23 - 48:24] do E ou do OU?
[48:26 - 48:27] Sim.
[48:27 - 48:28] Às vezes você
[48:28 - 48:28] quer usar
[48:28 - 48:29] E mesmo,
[48:29 - 48:30] então imagina assim,
[48:30 - 48:31] a Rosa fala assim,
[48:31 - 48:31] Luiz,
[48:31 - 48:32] eu quero todo mundo
[48:32 - 48:34] que já marcou
[48:34 - 48:35] uma consulta comigo
[48:35 - 48:37] e que já
[48:37 - 48:38] abriu um e-mail.
[48:38 - 48:38] Então,
[48:38 - 48:39] é um E,
[48:39 - 48:40] ela tem que ter
[48:40 - 48:40] consulta
[48:40 - 48:41] e tem que ter
[48:41 - 48:41] o e-mail.
[48:42 - 48:42] Rosa,
[48:42 - 48:42] tem uma pessoa
[48:42 - 48:43] que tem a consulta,
[48:43 - 48:45] mas nunca lê o e-mail.
[48:45 - 48:45] Isso,
[48:45 - 48:46] não entra,
[48:46 - 48:48] porque nenhum
[48:48 - 48:49] ali pode dar falso,
[48:49 - 48:49] entendeu?
[48:53 - 48:53] Pegaram isso
[48:53 - 48:54] para essa parte
[48:54 - 48:54] do E ou do OU?
[48:56 - 48:56] Beleza,
[48:56 - 48:57] Luiz,
[48:57 - 48:57] aí ficou claro.
[48:58 - 48:58] Conforme eu for
[48:58 - 48:59] adicionando o item
[48:59 - 49:00] da minha pilha aqui,
[49:00 - 49:02] o E é mais complicado,
[49:02 - 49:03] porque vai bater,
[49:03 - 49:04] quanto mais você colocar
[49:04 - 49:04] aqui,
[49:04 - 49:05] mais difícil fica.
[49:06 - 49:06] Então,
[49:06 - 49:07] imagina que o Thiago
[49:07 - 49:07] falasse assim,
[49:07 - 49:07] Luiz,
[49:07 - 49:08] eu quero pegar os caras
[49:08 - 49:09] que são
[49:09 - 49:11] totalmente engajados,
[49:12 - 49:12] ou seja,
[49:12 - 49:13] eu quero pegar o cara
[49:13 - 49:15] que tem que ler o e-mail
[49:15 - 49:16] e que tem ponto
[49:16 - 49:19] e que tem page view,
[49:19 - 49:20] visitou uma página
[49:20 - 49:22] e que é cliente,
[49:22 - 49:23] por exemplo.
[49:23 - 49:23] Então,
[49:23 - 49:24] tem que cumprir
[49:24 - 49:25] todos os requisitos,
[49:25 - 49:26] você vai cada vez
[49:26 - 49:27] mais afunilando
[49:27 - 49:28] seus contatos aí.
[49:28 - 49:30] Quando você usa o OU,
[49:30 - 49:30] nem tanto,
[49:31 - 49:31] se o cara nunca
[49:31 - 49:32] abriu o e-mail,
[49:33 - 49:33] mas ele tem
[49:33 - 49:34] um page hit,
[49:35 - 49:35] então ele entra
[49:35 - 49:37] no segmento.
[49:38 - 49:38] Ou seja,
[49:38 - 49:40] o E é para
[49:40 - 49:41] refinar a pesquisa,
[49:41 - 49:41] Luiz.
[49:41 - 49:41] Para refinar,
[49:42 - 49:42] refinar mais ainda.
[49:45 - 49:47] O OU também refira,
[49:47 - 49:47] vamos dizer assim,
[49:48 - 49:49] mas a ideia do OU,
[49:49 - 49:51] é justamente
[49:51 - 49:54] abrir um pouco
[49:54 - 49:55] mais o leque ali.
[49:56 - 49:56] Sim,
[49:56 - 49:57] ele é mais amplo.
[49:58 - 49:58] Isso.
[49:59 - 49:59] Agora,
[50:01 - 50:02] é mais amplo,
[50:02 - 50:04] mas vai de acordo
[50:04 - 50:05] com o que você
[50:05 - 50:05] precisa fazer.
[50:06 - 50:07] Às vezes,
[50:07 - 50:08] você vai usar o OU,
[50:08 - 50:08] às vezes,
[50:08 - 50:11] você vai usar o E.
[50:11 - 50:12] Você pode misturar
[50:12 - 50:12] também ali
[50:12 - 50:13] vários OU,
[50:13 - 50:14] vários E,
[50:14 - 50:15] como o áudio permite.
[50:16 - 50:17] Então, pessoal,
[50:17 - 50:18] esse segmento
[50:18 - 50:19] do tipo texto,
[50:19 - 50:20] eu começo sempre
[50:20 - 50:20] por ele,
[50:21 - 50:22] porque ele é
[50:22 - 50:23] bem poderoso,
[50:23 - 50:24] esse processamento
[50:24 - 50:24] de informações
[50:24 - 50:25] que no Maltic,
[50:25 - 50:26] ele é bem poderoso mesmo.
[50:27 - 50:28] Nem todas as ferramentas
[50:28 - 50:28] dão todas as opções
[50:28 - 50:29] aqui,
[50:30 - 50:30] porque como o Maltic,
[50:30 - 50:31] você controla
[50:31 - 50:32] o processamento
[50:32 - 50:33] da máquina,
[50:33 - 50:34] então fica mais fácil
[50:34 - 50:35] para você.
[50:35 - 50:36] Imagina um sistema
[50:36 - 50:36] que seja SaaS,
[50:37 - 50:38] roda num servidor lá,
[50:39 - 50:40] o cara vai querer
[50:40 - 50:41] economizar o máximo possível.
[50:42 - 50:42] Então,
[50:42 - 50:43] por isso que acaba
[50:43 - 50:44] que o Maltic tem
[50:44 - 50:44] e outros não tem,
[50:44 - 50:46] porque como é a gente
[50:46 - 50:46] que roda o Maltic,
[50:47 - 50:47] então beleza,
[50:47 - 50:47] essa máquina
[50:47 - 50:48] está sobrecarregada,
[50:49 - 50:49] é só ir lá
[50:49 - 50:50] fazer um upgrade dela.
[50:51 - 50:52] Mas isso aqui
[50:52 - 50:53] é fantástico,
[50:53 - 50:54] as possibilidades
[50:54 - 50:55] aqui são
[50:55 - 50:57] infinitas,
[50:57 - 50:58] dependendo
[50:58 - 50:59] do que você salvar
[50:59 - 51:00] no campo ali
[51:00 - 51:01] e você poder
[51:01 - 51:02] vir aqui
[51:02 - 51:04] e filtrar
[51:04 - 51:05] esses contatos.
[51:06 - 51:06] Pegaram, pessoal,
[51:06 - 51:07] essa parte aqui?
[51:09 - 51:09] Sim.
[51:09 - 51:10] Ô Luiz,
[51:10 - 51:11] aí tem esse
[51:11 - 51:13] negocinho
[51:13 - 51:14] que está em azul aí,
[51:15 - 51:16] esse aviso,
[51:16 - 51:16] está vendo?
[51:19 - 51:20] Porque não tem
[51:20 - 51:20] nenhum
[51:20 - 51:21] não tem nenhum
[51:21 - 51:22] contato,
[51:22 - 51:23] é isso?
[51:23 - 51:24] Não,
[51:24 - 51:25] aqui ele fala assim,
[51:25 - 51:27] não tem aquele esquema
[51:27 - 51:28] do segmento estático
[51:28 - 51:29] quando eu importo
[51:29 - 51:30] o contato já
[51:30 - 51:31] e coloco ele
[51:31 - 51:32] no segmento?
[51:32 - 51:33] Aqui ele está alertando
[51:33 - 51:34] que se eu colocar
[51:34 - 51:36] alguém nesse segmento
[51:36 - 51:37] aqui manualmente,
[51:37 - 51:38] independente do filtro,
[51:39 - 51:40] ele vai continuar ali,
[51:41 - 51:41] entendeu?
[51:42 - 51:43] Então imagina
[51:43 - 51:44] um segmento
[51:44 - 51:45] que filtra
[51:45 - 51:45] todo mundo
[51:45 - 51:45] que é Gmail,
[51:46 - 51:47] mas manualmente
[51:47 - 51:47] eu vou lá
[51:47 - 51:48] ou pego o Thiago
[51:48 - 51:49] Hotmail
[51:49 - 51:49] e coloco o Thiago
[51:49 - 51:50] Hotmail lá,
[51:51 - 51:51] ele vai ficar lá.
[51:53 - 51:54] O filtro
[51:54 - 51:54] não vai nem colocar
[51:54 - 51:55] e nem tirar ninguém,
[51:56 - 51:56] ninguém que foi
[51:56 - 51:58] posto manualmente,
[51:58 - 51:58] entendeu?
[51:59 - 52:01] Porque às vezes
[52:01 - 52:02] o pessoal fala assim,
[52:02 - 52:02] ah Luiz,
[52:02 - 52:02] eu vou importar
[52:02 - 52:03] e depois eu vou lá
[52:03 - 52:03] e tiro,
[52:03 - 52:04] não dá,
[52:04 - 52:05] ele não vai sair,
[52:05 - 52:05] tem que,
[52:05 - 52:07] quem é manual
[52:07 - 52:08] tem que ser manual,
[52:08 - 52:08] entendeu?
[52:09 - 52:09] Ah,
[52:09 - 52:10] entendi.
[52:10 - 52:11] Então aí,
[52:11 - 52:11] por exemplo,
[52:11 - 52:12] eu vou fazer
[52:12 - 52:13] um novo segmento,
[52:13 - 52:13] mas ele vai pegar
[52:13 - 52:15] de todos os contatos
[52:15 - 52:15] que eu tenho
[52:15 - 52:16] no Malti.
[52:16 - 52:16] De todos
[52:16 - 52:17] que eu tenho no Malti.
[52:17 - 52:19] Aqui a gente vai ver
[52:19 - 52:21] na próxima aula agora
[52:21 - 52:21] os outros tipos
[52:21 - 52:22] de campo
[52:22 - 52:24] e aí você vai combinando
[52:24 - 52:24] com data,
[52:24 - 52:25] com número,
[52:25 - 52:26] entendeu ou não?
[52:26 - 52:27] Aqui eu expliquei o texto
[52:27 - 52:28] porque ele é o maior,
[52:28 - 52:30] vou pôr nessa aula o maior,
[52:30 - 52:30] mas,
[52:31 - 52:31] ah Luiz,
[52:31 - 52:32] eu quero todo mundo,
[52:32 - 52:33] mas quero todo mundo
[52:33 - 52:34] de três meses para cá,
[52:34 - 52:35] aí é diferente.
[52:35 - 52:36] Todos os e-mails
[52:36 - 52:38] que leram um e-mail
[52:38 - 52:39] nesse ano,
[52:39 - 52:40] por exemplo.
[52:40 - 52:41] Então você vai conseguir
[52:41 - 52:43] melhorar esse segmento seu,
[52:43 - 52:44] essa segmentação sua,
[52:44 - 52:44] entendeu?
[52:44 - 52:47] com os outros tipos
[52:47 - 52:48] de campo
[52:48 - 52:48] do Malti.
[52:49 - 52:50] Pessoal,
[52:50 - 52:51] tranquilo então
[52:51 - 52:51] para essa aula aqui?
[52:53 - 52:54] Alguma pergunta
[52:54 - 52:55] em relação ao texto?
[52:55 - 52:56] Na próxima aula
[52:56 - 52:56] eu vou falar
[52:56 - 52:57] sobre os outros tipos
[52:57 - 52:58] de campos aqui
[52:58 - 52:59] e sobre os comportamentos
[52:59 - 53:00] também do Malti.
[53:01 - 53:02] Beleza?
[53:04 - 53:05] Beleza.
[53:05 - 53:05] Então vamos dar
[53:05 - 53:07] uma pausinha aqui
[53:07 - 53:09] e aí a gente já volta,
[53:09 - 53:09] tá bom?
[53:09 - 53:10] Já chamo vocês
[53:10 - 53:10] lá no grupo
[53:10 - 53:10] lá também.
[53:12 - 53:12] Obrigado, viu?
[53:12 - 53:18] Até mais.

---

## 📄 Transcrição Integral Contínua

Então, beleza. Então, nessa aula, a gente vai falar sobre segmentação de contato. Nas aulas anteriores, a gente conversou sobre criar lá os campos, né? A gente foi lá, criou um campo, por exemplo, criar um campo data, criar um campo numérico, né? Para poder alimentar o contato.
Muita gente, pessoal, cria campo e não necessariamente segmenta, só deixa aqui como registro mesmo.
O que eu falei para vocês, né? É comum você ter alguém que vai, algum Mautic, esse meu Mautic aqui, por exemplo, né?
Eu tenho 21 itens aqui de contato aqui. É comum ter Mautic pequeno, assim, onde você consegue fazer uma abordagem mais íntima, né?
Você vai abrir mesmo aqui o contato, olhar informações dele, né? Você vai salvar as informações aqui,
mas não necessariamente você vai ficar segmentando um Mautic mais manual, vamos dizer assim.
Só que na hora que chega ali e a sua base de contatos cresce, né? Vamos dizer assim, na hora que você percebe ali que o negócio está ficando bom,
você já vai querer mesmo trabalhar em massa, né? Então, nossa, Luiz, eu não consigo olhar um por um de mil contatos, de 20 mil contatos.
O Ricardo aqui, por exemplo, né? Que tem uma base grande de alunos.
Vai ter que trabalhar em grupos, né? Em blocos, né?
Então, eu vou, através desses campos que eu vou salvar no contato, eu vou começar a segmentar esses contatos, né?
E o que é um segmento?
No mundo do Mautic, um segmento nada mais é do que um filtro que o Mautic aplica no banco de dados
para ele poder criar uma visualização de um grupo de contatos.
Em outras plataformas, o segmento, né? A lista, ele vai englobar o contato.
Então, eu coloco o contato no segmento, ele faz parte só daquele mundinho do segmento,
ele não faz parte do restante da ferramenta.
No Mautic não é assim. No Mautic, o contato é global, vamos dizer assim, né?
Então, eu posso ter vários segmentos buscando o mesmo contato.
Se eu alterar a informação desse contato, ele pode entrar ou sair de algum segmento, né?
Então, é uma maneira mais inteligente, né?
O Mautic, quando o Mautic surgiu, ele chamava o segmento de smart list, né?
Justamente porque era uma ideia mais inteligente do que aquela de eu poder inserir o contato só no segmento.
Então, imagina, pessoal, que eu fosse abrir aqui, por exemplo, antigamente, né?
Você abrir aqui, eu tenho um contato.
Esse cara aqui, ele só estava aqui dentro, ele não podia estar em nenhum outro segmento.
Ele não existia mesmo ali dentro.
Então, até 2015, 2016, a maioria das ferramentas trabalhava desse modo.
Você importava a lista e o contato pertencia a lista.
Então, o Mautic, ele começou com essa jornada aí de fazer o contato ali
e eu vou montar listas que filtram os meus contatos.
E esse é o grande barato do Mautic.
Na aula passada, a gente viu que eu vou salvar ali uma data, um número, um valor,
um campo verdadeiro, sim ou não, como atributo de um contato,
justamente para que eu possa vir aqui e filtrar esse contato, né?
Então, imagina que eu tenha um campo chamado quantidade de Mautics.
Eu vou lá e faço um webinar.
Vou fazer um webinar sobre Elementor ou um webinar sobre entregabilidade.
E lá no formulário, eu pergunto, quantos Mautics você gerencia?
Então, é uma forma que eu tenho de saber.
Ah, ou entrou aqui o custódio que gerencia 20 Mautics, por exemplo.
E eu posso criar um segmento.
Eu quero saber quem são os contatos que gerenciam mais de 10 Mautics,
entraria ali o custódio.
E eu quero saber quem que gerencia menos de 10 Mautics,
entraria, por exemplo, a Sara.
Então, por quê?
Porque eu vou criar um e-mail, eu vou criar uma cópia,
eu vou criar uma ação para atingir esses dois contatos aí.
Então, o custódio gerencia muito Mautics.
Eu posso falar para ele, olha custódio,
aqui no periante da PowerTik,
você tem uma interface só para você poder gerenciar todos os seus Mautics.
É uma abordagem.
Agora, quem marcar lá que não tem nenhum Mautics,
olha, tenho zero Mautics,
eu posso mandar uma outra cópia.
Falar, olha, você sabia que é muito fácil você poder executar,
rodar um Mautics na PowerTik,
em menos de dois minutos o seu Mautics está rodando.
Então, são maneiras diferentes de eu abordar um público.
Eu vou segmentar esses contatos,
eu vou filtrar eles para poder me comunicar com eles.
A Rose, por exemplo, ela pode criar um segmento de pessoas
que solicitaram o e-book dela.
Então, ela vai criar lá um segmento,
ela vai aplicar uma tag no contato,
uma tag e-book e filtrar, segmentar os contatos por tag.
Ela também pode filtrar quem são as pessoas
que baixaram um ativo do e-book.
No próximo módulo nosso, de Jornadas do Mau,
que a gente vai montar essa jornada inteira,
vocês vão entender isso daí.
Por quê?
Porque eu posso filtrar quem se inscreveu
para poder pegar o e-book,
eu também posso filtrar quem baixou de fato
e quem não baixou de fato.
Então, a Rose pode falar assim,
Luiz, teve mil pessoas que preencheram o formulário
para poder ter o meu e-book.
Só que teve só 100 pessoas que baixaram,
que clicaram no ativo.
O que fazer com essas 900 pessoas?
Eu posso continuar outras campanhas com ela.
Eu posso fazer uma nova jornada com esses contatos
para tentar fazer ele engajar.
Então, a ideia do segmento, pessoal,
não é só você poder filtrar contato
para colocar uma campanha,
mas você pode também utilizar como uma forma de controle,
uma forma de uma espécie de um relatório,
vamos dizer assim.
Aqui na Partico, por exemplo, eu tenho diversos segmentos,
pessoas que entraram no sistema hoje,
pessoas que assistiram uma aula,
pessoas que já assistiram mais de 10 aulas.
Eu tenho diversos tipos de segmentos
que é para eu poder classificar
o nível de engajamento das pessoas.
Pessoas que estão comigo há mais de um ano,
pessoas que estão comigo há um mês.
Então, eu controlo o tempo da pessoa.
Tudo através de segmentos.
Alguns segmentos eu uso simplesmente para fins estatísticos.
Então, quando começa um mês, por exemplo,
eu olho aqui e falo,
nossa, esse mês, olha,
teve 300 pessoas que engajaram comigo
navegando no mouse, navegando no sistema.
Então, às vezes, eu não faço nada.
Eu não uso nenhuma campanha de segmento.
É só para eu bater o olho aqui e entender a minha base.
Mas tem segmento, por exemplo, que,
Aloysio, assim que a pessoa entrar,
eu quero que no primeiro mês
ela receba aí uma série de comunicações,
uma série de e-mails
para eu poder fazer um on-board,
uma apresentação com ela.
Então, fica assim,
como é que eu vou dizer para você?
Fica a seu critério como utilizar
e lembre-se que um segmento
pode perfeitamente ser usado
como uma espécie de relatório
e também uma informação analítica.
só um número ali para você poder ter uma visão
de como está funcionando o seu marketing.
Pessoal, alguém tem alguma pergunta,
alguma observação, algum comentário?
Quem já utiliza o Maltic em algum tempo?
ou quem está começando e está boiando na parte de segmento?
Tranquilo?
Posso continuar, então?
Beleza.
Na aula passada,
eu conversei com vocês aqui
sobre o que a gente chama de segmentos estáticos.
Então, eu posso vir aqui, por exemplo,
e importar um arquivo.
Deixa eu ver se eu tenho um arquivo aqui.
Eu posso importar um arquivo aqui
que nada mais é do que um...
Aqui não, audit log não.
Deixa eu importar para vocês verem aqui.
Eu posso vir aqui e importar um arquivo, ponto e vírgula,
e inserir esses contatos
diretamente no segmento.
Esse segmento aqui, pessoal,
a gente chama de segmento estático.
Ou seja, ele não vai ter um filtro.
Eu vou manualmente colocar um contato nesse segmento.
Eu também posso fazer isso através da API.
Lá pelo N2N,
é facinho fazer isso daí.
Uma das minhas colaborações com o N2N
foi desenvolver essa ação
lá no Node N2N do Maltic.
Então, você tem a opção de adicionar
ou remover uma pessoa de uma campanha,
adicionar ou remover a pessoa de um segmento.
Então, fica muito fácil.
Por quê?
Você economiza processamento do Maltic,
porque esse segmento aqui,
ele não vai ficar toda hora filtrando ele.
As pessoas estão ali.
É como se o Maltic ignorasse o segmento
na hora de rodar a Chrome,
porque ele não é filtrado.
Ninguém vai entrar e vai sair pela Chrome.
Vai entrar e sair manualmente.
Então, uma campanha
pode colocar a pessoa no segmento,
um formulário,
pode colocar a pessoa no segmento,
um estático,
a API e uma importação.
Essa é a melhor maneira que tem
de você poder montar,
você tentar otimizar o seu Maltic.
Você evitar do Maltic
ficar o tempo todo
processando contatos
que não estão se modificando.
Por exemplo, pessoal,
lista de clientes.
Então,
a pessoa contratou a PowerTic.
Eu vou manualmente
e coloco ela no segmento.
Por quê?
Porque eu não preciso ficar
de cinco, cinco minutos
verificando se a pessoa cancelou,
se a pessoa entrou.
Assim que ela cancelar,
a API remove
e assim que ela contratar,
a API coloca.
Então,
eu estou desafogando o meu Maltic.
Estou fazendo o meu Maltic
não se preocupar
em processar isso daí.
Deixa que externamente
eu faço isso.
Então,
essa é uma maneira
que você tem
de otimizar o Maltic,
seja ele grande ou pequeno.
É lógico que no Maltic grande
vai ter mais benefícios,
que você vai ter
um volume enorme
de informação
que você vai deixar
de processar ali.
Mas no Maltic pequeno,
pessoal,
o Maltic pequeno
que eu digo assim,
o Maltic está começando
a utilizar ele
numa máquina modesta,
também é uma boa estratégia.
Ah, Luiz,
eu não fico mexendo
no meu segmento,
a minha base não gira tanto.
Eu vou,
a pessoa preencheu
um formulário meu
de newsletter,
eu já vou colocar
na newsletter,
por Maltic
não ter que ficar
processando isso daí.
Então,
é uma maneira
que você tem
uma maneira mais inteligente,
vamos dizer assim,
de você economizar
processamento do Maltic.
Economizar processamento
do Maltic
significa usar menos memória,
menos CPU
e talvez até evitar
um upgrade de máquina.
Então,
é bom ter essa noção,
tá gente,
assim,
de esse segmento aqui
que a gente chama de estático,
onde eu vou manualmente
e coloco contato nele,
o Maltic não processa
esse cara,
ele não roda
a cron para esse segmento aí.
Então,
você tem uma economia enorme
aí de processamento.
Alguém tem alguma pergunta
em relação
a esse segmento estático?
Posso continuar então?
E o outro tipo
de segmento é o segmento dinâmico,
que é onde,
assim,
lá no começo do Maltic,
ele foi, assim,
um dos carros-chefes
da ferramenta,
onde realmente
chamava a atenção.
Até hoje,
pessoal,
quando eu faço consultoria,
quando eu faço
apresentação da ferramenta,
faço treinamento,
eu também gosto,
porque você vê
na reação das pessoas,
como que elas ficam
interessadas
nessa opção de filtro aqui.
Porque é o que eu falei,
se você pegar
cada cliente
que vocês têm aí,
ou caso,
você gerencia
o seu próprio Maltic.
Quando você começa
a olhar nos campos
do contato,
você começa a pensar
em oportunidades.
E o que é o problema?
O problema é que,
geralmente,
a gente não consegue
fazer esse filtro.
Então,
ah, Luiz,
está numa planilha.
Você não tem
o mesmo poder aqui
numa planilha.
Ah, Luiz,
está num banco de dados,
mas aí atrapalha
um pouco mais
você fazer esse filtro.
Estando no Maltic,
as informações
do contato estando aqui,
e as opções
que ele dá
de você poder ir lá
e segmentar
esse contato
abre uma infinidade
de possibilidades.
Desde
Campus Data,
você verificar
a última vez
que a pessoa logou
no sistema,
a última vez
que ela abriu
um e-mail,
quem abriu
o e-mail
nessa semana,
um campo,
por exemplo,
de agendamento,
quais são
os agendamentos
dessa semana,
tanto datas
do passado
quanto datas
do futuro.
E aí você consegue,
se você conseguir
filtrar os contatos
ali,
você vai imaginar
uma campanha
para eles.
Campo numérico,
verificar maior,
menor,
igual,
valores
no range
de valores,
de novo,
você vai conseguir
pensar em
oportunidades ali.
então isso aqui,
pessoal,
geralmente
quando a gente
faz treinamento,
assim que eu faço
consultoria,
eu sempre passo
por aqui,
principalmente
quando a equipe
não tem muita ideia.
Aqui é o lugar
que elas vão
encontrar as ideias.
então você chega
de bobeira
e fala assim,
olha,
dá para eu vir aqui
no campo e-mail,
por exemplo,
e filtrar todo mundo
que é Gmail.
é uma possibilidade.
Para quê?
Ah, Luiz,
para que eu vou fazer
isso daí?
Para você poder
fazer um disparo.
Gmail é muito
mais fácil de entregar.
Então,
se você conseguir
filtrar quem são
as pessoas do Gmail,
uma newsletter,
você manda para elas
essas pessoas de manhã
e à tarde você
manda para o restante
que não é Gmail.
É uma maneira assim,
mesmo separando
em dois a lista,
é uma maneira
que você tem
de otimizar o processo,
porque o Gmail
vai entregar
muito melhor.
Então,
é uma maneira
que você tem
de buscar oportunidades.
E aí vai,
nas tags
dos contatos,
os próprios
campos de nome.
O Maltic 4,
aqui pessoal,
eles mudaram
um pouquinho
aqui essa listagem,
possui os mesmos recursos,
só mudou um pouquinho
aqui o visual.
Então,
no Maltic 4,
eu tenho aqui
o contato,
ou seja,
todos esses campos
aqui,
eles pertencem
a um contato,
por isso que tem
esse alinhamento aqui.
Aqui embaixo,
eu vou ter a empresa,
então,
de novo,
a empresa para cá,
os campos da empresa
estão indentados
um pouquinho para frente,
e aqui embaixo,
ele vai ter o
contact behavior,
ou seja,
o que as pessoas
fizeram?
Ah,
o contato abriu
um e-mail,
ele visitou
uma página,
qual foi o dia
que eu mandei
o e-mail
para esse cara?
Então,
assim,
tem diversas
ações
que a pessoa faz,
não são
campos do contato,
não são propriedades
dele,
são eventos
que eles geraram,
ele visitou
uma página,
clicou num link,
ah,
eu quero saber
quem clicou
no link tal,
é por aqui,
eu quero saber
quem são as pessoas
que leram
tais e-mails,
é por aqui,
e além disso,
e além disso,
no Maltic 4,
4.3 em diante,
temos aqui os
Custom Objects,
que vai ter
uma parte
no curso
voltada para eles,
mas o Maltic
também separa,
tá gente,
a questão aqui
dos Custom Objects,
dessa maneira aqui,
e é bem fácil
montar um segmento
do Maltic,
tá bom?
Alguém tem alguma dúvida?
Alguém que nunca montou
um segmento do Maltic?
Ou já montou
e não explorou muito?
Ou já tá
uma fera
já aqui no segmento?
Eu montei,
mas não usei muito não,
se você quiser
falar um pouco.
Mas você montou
um segmento
com vários itens
ou você montou
um simplesinho?
Luiz,
eu não tinha muito
esse conceito
da lista free,
eu fiz um upload
de uma planilha Excel,
e não consegui
utilizar muito,
eu joguei
num segmento,
mas aí eu não sabia
o que fazia com ele,
entendeu?
Entendi.
É,
para a lista free
é legal também
pelo seguinte,
por exemplo,
para quem não entende
o conceito
de lista free,
você pega
uma lista de contatos
que você não
conversa
há algum tempo
ou você nunca
conversou com eles,
mas é uma lista
válida
e você vai
oferecer
um serviço,
vai montar
uma cópia
e vai tentar
se apresentar
e oferecer
um serviço
para ele.
Então,
assim,
na segmentação,
o que é interessante?
Às vezes,
você consegue,
quando você consegue
buscar aí,
obter uma lista
fria,
pessoal,
apesar de ter o nome
lista fria,
não quer dizer
que é fria
de ruim,
tá, gente?
É o conceito
assim,
como é uma lista
que eu nunca falei
com ela,
então ela não
está quente
comigo,
mas não quer dizer
que quente
e frio
no sentido
ruim,
tá?
É mais um termo
do mercado,
cold mail,
que chama,
né?
Traduzir para
lista fria,
que aqui quer dizer
um monte de coisa,
né?
Mas, assim,
é um conceito
hoje em dia
muito usado.
Oi?
Isso é frio!
É frio.
É nesse sentido, né?
Porque para a gente
aqui a palavra fria
quer dizer uma coisa
pejorativa, né?
Assim, não é legal, né?
Mas a ideia desse frio aí,
dessa lista fria,
é que você obteve um contato
da Rose sem a Rose
me dar o e-mail.
Eu fui lá e achei lá,
eu comprei uma lista lá
de alunos de um outro
produtor de conteúdo,
por exemplo.
Está certo, pessoal,
que não pode fazer muito,
a GDPR não permite, né?
Mas, lembra que a gente
conversou com nós
estamos no Brasil.
Então, o que é permitido
e não é permitido
é uma outra questão.
Aí, assim,
eu obtive lá, né?
Obtive lá uma lista,
uma lista fria.
Vamos supor que o Ricardo
fala para mim assim,
Luiz, eu tenho aqui,
olha, meus alunos aqui,
tem uma galera aqui, cara,
que está com um problemão
de maldique.
E, olha aqui,
manda um e-mail para eles
para você poder oferecer
o serviço da PowerChic
para ele
ou oferecer o curso.
Pessoal, acontece muito isso,
muito isso mesmo,
de você poder pegar um...
um parceiro comercial,
por exemplo.
Imagina a Rose, né?
A Rose que vai trabalhar
com ansiedade.
Eu vou poder,
eu vou falar assim,
olha, Rose,
praticamente a minha lista
inteira é ansiosa.
Mas, assim,
eu posso falar assim,
olha, Rose,
oferece aqui o seu produto
porque vai me ajudar,
vai agregar aqui
no meu marketing, né?
Acontece muito isso, tá, gente?
Essa troca, né?
Tô aqui, vamos trocar.
Bora montar um curso
de ansiedade
para empreendedor aí,
Rose.
Aí, Rose, ó.
Bicho, vai pegar.
A ansiedade,
hoje, Rose,
ela é medida em segundos, né?
Porque você roda o negócio,
no N2N,
você aperta um botão,
ele vai buscar uma PI lá,
o cara fica ansioso
porque demorou três segundos
para poder responder para ele.
É verdade.
Nossa, tá demais.
Aí, assim,
aí vamos supor que o Ricardo
fala assim,
ó, Luiz,
é o seguinte,
eu tenho aqui uma turma
que, ó,
que, putz,
o Maltic vai ser fantástico
para eles.
E ele me dá essa lista
de boa vontade dele mesmo.
Por que que ele faz isso?
Porque para ele compensa
que alguém treine a galera
para ele,
não ele treinar, né?
Ele terceirizou o problema,
vamos dizer assim, né?
Ele quer que as pessoas
usem o Maltic,
mas ele não quer
que ele treine elas.
Então, para eles compensa
aquela turma ali
saber Maltic,
mas ele não quer ter esse trabalho.
Então, ó, Luiz,
manda aí, cara,
venda o seu curto
para esses caras aí,
oferece suporte para eles,
hospedagem para eles,
porque eu preciso
desse pessoal
com o Maltic funcionando.
E aí vem a listinha,
ele dá lá o arquivinho CSV,
dando um exemplo
de como é que funciona.
Isso que é uma lista fria,
tá, gente?
Então, assim,
a lista,
para ele é quente, né?
Para mim ela é fria.
Então, assim,
na hora de segmentar o Ricardo,
você poderia,
por exemplo,
pensar assim,
ah, Luiz,
o Ricardo me mandou,
por exemplo,
o nome da pessoa,
o e-mail da pessoa,
o nome da empresa dela,
a data de fundação
da empresa dela,
por exemplo,
e o ramo que ela trabalha.
Então, ele mandou empresas,
consultores, advogados,
ele mandou uma série
de pessoas ali.
Eu posso importar isso no Maltic,
né?
Vou criar os campos,
eu vou importar,
e eu vou montar uma,
vou falar assim,
ó,
ao invés de eu mandar
um e-mail frio
para todo mundo,
para todo mundo
no mesmo balaio,
eu vou ser um pouco
mais esperto,
eu vou seguir lá
os conselhos
do Natanael lá.
Eu vou fazer o quê?
Eu vou pegar
todos os advogados
e eu vou mandar
um e-mail só para eles.
Como?
Eu vou criar um segmento
para filtrar a base
e pesquisar
só os advogados.
Eu vou pegar consultores,
eu vou filtrar minha base,
eu vou montar um segmento
só para filtrar os consultores
e vou mandar
um outro e-mail para ele.
Então, pessoal,
acaba que tudo gira
em torno do segmento.
Se você vai montar
uma campanha no Maltic,
você tem que ter
um segmento pronto
para essa campanha.
Se você vai mandar
um e-mail de broadcast
no Maltic,
você tem que ter
um segmento pronto
que vai ser a origem
desse envio de e-mail.
Então, tudo no Maltic
vai girar em torno
do segmento.
Então, não tem como
a gente não ter
um segmento no Maltic.
Tem ferramenta
que deixa você filtrar
na hora lá.
Então, vai mandar um e-mail
na hora, você filtra.
O Maltic não é assim.
O Maltic,
ele praticamente exige
que você tenha
pelo menos um segmento
para startar um broadcast,
um e-mail
que você vai mandar em massa
ou para startar
uma campanha
para você poder fazer
a automação.
Então, o segmento
é obrigatório.
Pelo menos um
tem que ter.
Ah, Luiz,
eu tenho um segmento
só que pega
todos os contatos.
Beleza.
A gente já falou
bastante sobre isso.
É bom você dividir
a sua base.
Mas se você quer
ter um segmento
para lidar com todo mundo,
não tem problema.
Mas tem que ter
esse segmento.
Tá bom?
Alguma dúvida aqui?
Tranquilo aí, Luiz.
Tiago,
você já montou
o segmento, Tiago?
Eu já montei
o segmento,
mas bem simples, Luiz.
Esse exemplo
que você falou aí
de segmento
por e-mail,
tipo Gmail,
Hotmail.
Às vezes,
eu fiz um teste aqui
só para montar
o segmento,
só brincando mesmo,
na verdade,
entendeu?
Entendi.
Já cheguei a fazer isso.
É, também estou
bem simples aqui.
Sei lá,
eu fiz assim,
os vídeos antigos
e os atuais,
mas não estou falando
com nenhum deles.
Está osso, hein?
E a ideia,
assim, pessoal,
a ideia do segmento
é justamente
você montar
panelinhas,
grupinhos, né?
O Rodrigo Monsol
sempre fala
panelinhas,
que são
pessoas parecidas, né?
Às vezes,
é legal você
ter o trabalho
de se comunicar
e se você conseguir
se comunicar
com contatos
que tem
os mesmos
dados,
as mesmas
ideias ali,
é mais fácil
para você,
entendeu?
Então, assim,
a questão
de segmentar
é mais essa,
então eu preciso
ter um segmento, tá?
Então eu vou criar
um segmento
para vocês aqui
e eu vou fazer o quê?
Eu vou passar
por cada tipo
de campo,
eu vou criar
um segmento
diferente,
só para vocês
poderem ver
quais são as opções
para cada tipo
de campo.
Daí,
emenda na aula
passada, né?
Eu expliquei
os campos
para vocês,
campo numérico,
campo data,
e agora como
que a gente
trabalha com eles.
Então,
qualquer dúvida,
fica à vontade
para perguntar,
tá bom?
Eu vou começar
aqui, ó,
com o segmento
texto, né?
O segmento texto
é o mais comum
e eu vou usar
o campo e-mail
como,
como
cobaia aqui,
por exemplo,
ó.
Então o Tiago
falou, né?
Ah, Luiz,
eu vou montar
um segmento
para poder filtrar
contatos por
texto, né?
o caso do e-mail.
Todo mundo
tem a Gmail.
O Maltic oferece
alguns operadores
que permitem
que eu trabalhe
com a informação.
Então, por exemplo,
assim, ó,
o mais popular
que tem
é o igual.
Então se eu
vir aqui,
por exemplo,
ó,
o campo e-mail
está como igual.
E eu digitar
aqui, ó,
LuizOF
arroba
gmail.com
se eu tiver
algum contato
nessa base
que tenha
esse e-mail,
ele entra,
senão ele fica vazio.
Por quê?
Eu estou buscando
igual.
Quando você vai
no igual,
pessoal,
você está buscando
uma coisa
muito específica.
Então,
por exemplo,
ó,
o campo e-mail
é igual a gmail.
Eu poderia,
por exemplo,
vir aqui também,
ó,
além do campo
e-mail,
deixa eu pegar
para vocês verem
aqui algum
outro campo.
Acho que eu não tenho
nenhum.
Membro do segmento
não é.
Modelo do dispositivo
igual
que Apple,
né,
por exemplo.
Acho que o modelo
não,
acho que o
sistema personal
tem uma listinha.
O sistema personal
do dispositivo.
É, ó.
Então, assim,
nesse caso
do igual,
né,
eu vou ter
esse campo aí
que me diz
assim, ó,
o campo e-mail
é igual a
luis.gmail.com.
Eu também posso
utilizar o diferente,
ou seja,
o que não é igual.
Então,
se eu vier aqui
e digitar assim, ó,
luis.gmail.com,
eu quero todo mundo,
menos o Luiz.
Então,
por exemplo,
lembra na aula passada,
Rosa,
que eu comentei
de ter um campo lá
para dizer o grau
de ansiedade da pessoa?
Que a pessoa
poderia digitar lá
um grau,
estou muito ansioso,
estou percebendo
que estou ansioso
ou estou...
Está me atrapalhando
muito.
Você usaria
o igual aqui,
né?
Então,
ah, Luiz,
eu quero pegar
só quem está
muito ansioso.
Igual,
e aqui,
você ia listar
aqui a opção
do muito ansioso.
Então,
o igual
e o diferente,
pessoal,
o igual
e o diferente,
você vai buscar
itens específicos.
O igual,
ele é bem mais restrito,
né?
Então,
eu não tenho como usar
o igual,
por exemplo,
o gmail,
né?
eu vou ter que pôr
um e-mail completo.
Se eu pôr um gmail
só aqui,
por exemplo,
ó, Luiz,
não tem nenhum e-mail
que o e-mail é gmail.
Eu tenho
luiz arroba gmail.com,
mas gmail especificamente
eu não tenho.
Então,
é bom ter esse mente,
pessoal.
Quando você vai usar
um campo texto
com valor igual,
o que tiver aqui,
ó,
tem que ser igual
ao que está salvo
no campo do contato.
Caso você use diferente,
aqui,
é a mesma regra,
tá bom?
Pegar essa parte aqui,
pessoal,
de você poder usar o igual,
ele é bem mais...
Para campo texto,
a gente acaba não usando
muito o igual.
A gente usa o igual
para campo numérico,
depois a gente vai ver
o campo do tipo selecione,
que ele me dá
uma listinha aqui,
sabe?
Mas o campo igual é assim,
o que eu escrevi aqui,
vamos supor que o nome
seja Luiz, né?
Está com L maiúsculo.
Se eu colocar um L minúsculo aqui,
ele não pega,
porque não está igual.
Se eu usei acento,
não usei acento aqui,
também não vai pegar.
Tá bom?
Então, é bom ficar atento
nessa questão aqui do igual.
Beleza?
Posso continuar aqui?
Pode continuar, Luiz.
E tem o tal do vazio.
Na aula passada,
eu comentei com vocês
sobre campos boleanos,
que eu falei assim,
eu posso ter um campo
que tem informação,
vamos supor,
imagina um campo
sim ou não, né?
Pode ser sim,
pode ser não,
ou ele pode estar vazio,
chama de nulo,
ou seja,
não está respondido,
não está preenchido.
Então,
não é nem sim,
nem não.
Aqui no Maltic,
eu tenho essa mesma opção.
Então, imagina que a Rosa
vai falar assim,
Luiz,
eu quero pegar todo mundo
aqui,
que não tem telefone,
não tem telefone.
Então,
é todo mundo
que o campo telefone
está vazio.
Então,
todo mundo
que o campo telefone
não estiver preenchido,
vai entrar
nesse segmento aqui.
Porque ela pode
montar uma campanha
e falar assim,
olha gente,
é uma campanha
com formulário,
por exemplo,
para poder solicitar
uma atualização
cadastral,
me ajude a conhecer
melhor você,
ela põe o nome,
cidade,
o telefone,
entendeu?
Então,
aqui eu consigo pegar
todo mundo
que não tem
um campo específico
preenchido.
Ou o contrário,
eu quero todo mundo
que tem telefone,
ou seja,
todo mundo
que o campo telefone
não está vazio,
ou seja,
o campo está preenchido,
mesmo que esteja lá
zero,
zero,
zero,
zero,
o campo está preenchido.
Então,
eu uso vazio
para quem não tem
informação
e o não está vazio
para verificar
se o campo
tem uma informação.
Beleza?
No caso do e-mail,
a gente usa
o famoso
caso dos anônimos.
Então,
todo mundo
que não está vazio,
ou seja,
eu quero todos os contatos
que o Maltic tem
que tem o e-mail
preenchido,
porque o cara
que não tem,
o cara que está no Maltic
e não tem o e-mail
preenchido
é um anônimo,
né?
Então,
esse aqui é um padrão
em todo o segmento,
pessoal,
e eu gosto muito
de todo,
vou montar um segmento,
a primeira coisa
que eu coloco
é esse daqui,
todo mundo
que tem e-mail,
porque
é mais fácil
para você poder ir lá
e filtrar seus contatos,
porque caso você
tenha o tracking
no seu site,
você vai ter uma série
de contatos
que estão lá
só com o IP,
né?
A gente viu no ano passado,
né?
A gente pode limpar
eles também, né?
Mas eles estão ali
só atrapalhando
sua gente, né?
O Maltic está ali
só para poder registrar
alguma atividade dele
para quando ele
converter o Maltic
para poder puxar
o histórico dele.
Mas é uma opção interessante
isso aqui,
o e-mail não está vazio,
é uma opção interessante
você põe
todos os seus e-mails.
Alguma dúvida aqui, pessoal?
Uma outra coisa
que eu posso utilizar
aqui no Maltic,
né?
É esse cara aqui,
ó,
como.
Não sei se alguém aqui
já trabalhou
com banco de dados,
trabalhou especificamente
com banco de dados,
mas lá no SQL
tem o like, né?
O like,
esse como aqui,
ele é diferente do igual.
Por quê?
Olha aqui
para vocês verem, ó.
Posso vir aqui
colocar um...
Quando você usa o como
aqui no Maltic,
essa opção do like,
né?
Do como,
eu vou buscar
um trecho específico
em um texto.
Então,
o meu e-mail é
luiz.powertick.com
Quando eu uso a opção como,
eu posso buscar
só quem é
arroba.powertick.com
arroba.powertick.com
tem lá no meu e-mail
luiz.powertick.com
Então,
ele busca só esse trechinho.
Só esse trechinho
dentro daquele texto.
É só essas letrinhas
dentro daquele texto.
E aí,
você pode usar
esse operador aqui, né?
Que é o porcentagem
no começo
e o porcentagem
no fim, né?
Então,
quando você usar o como,
eu tenho que colocar
essa porcentagem aqui
no começo
e no fim do meu texto.
Ah, Luiz,
eu posso pegar
só quem é Luiz?
Pode, ó.
Então,
todo mundo que tiver Luiz,
independente
de onde tiver esse Luiz.
Está no começo,
no meio,
no fim,
se o domínio for Luiz,
se o nome da pessoa
for Luiz,
se for Luiz Eduardo,
Eduardo Luiz,
Rogério Luiz,
Rose Luiz,
vai aparecer.
Onde tiver Luiz
na palavra e-mail,
ele vai aparecer.
Pegaram, pessoal,
essa questão aqui?
e aqui tem um truque ainda.
Então,
nessa porcentagem aqui,
ó,
eu coloquei a porcentagem,
nesse caso aqui,
no começo da palavra.
Ou seja,
o final do texto
tem que ser Luiz,
porque ele parou aqui,
ó,
então ele quer que eu veja
qualquer coisa
antes de Luiz.
Então,
pode ser aqui,
teste Luiz.
O último trecho
do e-mail
tem que ser Luiz.
no caso da PowerChic,
por exemplo,
aqui, ó,
é Luiz
arroba
PowerChic.com.
Então,
eu quero pegar aqui, ó,
PowerChic.com.
Ou seja,
ele quer todos os e-mails
que terminam
com PowerChic.com.
Pegaram essa parte aqui,
pessoal,
de você pôr a porcentagem
no começo,
ele ignora o começo
até chegar nessa palavrinha aqui.
Só que tem um problema aqui.
Do mesmo modo
que ele pega
o PowerChic.com,
se eu tiver o,
vamos supor,
rose arroba
jpowertic.com.
Ela também entra?
Porque o final
dos dois é
a PowerChic.com.
Só que um domínio
é PowerChic.com.
O outro domínio
é jpowertic.com.
Por isso que eu gosto
de pôr o arroba aqui, né?
Daí eu evito
esse erro aí.
Então,
tem que ser
o arroba
PowerChic.com.
Luiz,
eu quero todo mundo
que seja gmail.
Aqui, ó,
asterisco,
porcentagem,
arroba
gmail.com.
E se o cara
digitar
gmail.com
do BR,
não entra.
Se for
gmail.co,
né,
não entra.
Então,
tem que ter
o arroba
gmail.com.
Luiz,
arroba,
gmail.com,
ele aceita.
Então,
é importante
ter essa noção aqui,
tá?
Esse asterisco aqui,
ó,
o que tiver antes
do arroba
é como se fosse
um coringa.
Qualquer coisa
ali,
ele aceita.
E tem o caso
também de você
pôr a porcentagem
no final.
Então,
Luiz,
porcentagem.
Nesse caso aqui,
ó,
eu quero todos
os e-mails
que começam
com Luiz.
Então,
Luiz.Eduardo,
entra.
Luiz.henrique,
entra.
Então,
nesse caso aqui,
ele vai fazer parte
do segmento,
né?
Agora,
vamos supor assim,
é Roger Luiz,
não entra,
porque começa com Roger,
não começa com Luiz.
Então,
é importante ter essa noção,
tá,
gente?
Porcentagem no final,
a palavra tem que começar,
ou o e-mail tem que começar
com essa palavrinha aqui,
ó.
porcentagem no começo,
tem que terminar
com essa palavrinha aqui,
ó.
Caso eu coloque
porcentagem no começo
e no fim,
tanto faz a posição
que tiver ali.
Mesmo assim,
ele vai encaixar,
ele vai aceitar.
Pegaram essa parte aqui,
pessoal?
Alguém tem alguma dúvida
disso aqui?
Isso aqui é importante,
viu?
A gente usa bastante
isso aqui na hora
de montar um segmento
com texto, né?
Ou buscar uma palavrinha
específica no texto.
Pegou?
Pegou?
Luiz, mas qual é o exemplo
assim do dia a dia?
É para domínio mesmo,
ou de domínio mesmo.
Ah, tá.
Mas isso aí,
quando quiser buscar,
por exemplo...
O exemplo caso assim,
Tiago,
assim, ó.
Vou dar um exemplo assim.
A gente tem uma lista
com 10 mil contatos.
Você fala assim,
Luiz,
eu vou mandar um e-mail hoje.
Eu vou mandar um broadcast
hoje.
Você pode ter um segmento
só com Gmail.
O Gmail é o mais fácil
de entregar e-mail, né?
Então, você manda
primeiro, você manda
só para quem é Gmail.
Você pode montar
um outro segmento
onde você vai colocar
o complicado.
O Hotmail e o iCloud,
por exemplo.
Então, você sabe
que essa listinha aqui
vai entregar mais fácil.
Hotmail e iCloud
são muito mais restritos.
É numa segunda leva
que você está fazendo.
E uma outra lista
que não é nem Gmail,
nem Hotmail,
nem iCloud.
ou seja,
todo o restante
da sua base.
Essa você manda
por último,
por exemplo.
Então, assim,
é mais comum
usar nesse sentido,
entendeu?
Você queria separar
pelos domínios populares, né?
Então, o Gmail
que é o mais popular
primeiro,
depois o restante.
Essa parte aí eu entendi.
A minha dúvida,
na verdade,
é a seguinte.
Por exemplo,
porque para fazer
nesse sistema
que você falou
de mandar para o Gmail,
Hotmail e Cloud,
eu poderia usar
a opção Contain, né?
Pode ser a Contain também,
aqui embaixo.
A minha dúvida
é ser...
Só que o Contain,
o Contain é isso aqui, ó.
Do Contain para o Como, né?
É questão,
o Contain,
ele é como se fosse
esse com dois aqui, ó.
Então, por exemplo,
o Partip.com, certo?
Certo.
Aí, vamos supor
que você fala assim,
ó, Luiz,
é,
PowerTip.com.br,
esse cara também aceita.
Porque ele tem um asterisco,
então pode ter o que quiser
para o final aqui.
Então, o Contain,
vamos supor,
no Gmail.com.
Se a pessoa digitar
Gmail.com.br,
não existe.
Então, é a maneira
que você tem
de fazer
esse filtro dinâmico
no texto, né?
Vamos dizer assim,
mas aplicar uma rigidez ali.
Falar assim,
olha,
se for
PowerTip.com.br,
não entra.
Por quê?
Porque eu não tenho
um asterisco no final aqui, ó.
Então, tem que ser,
tem que terminar
com o PowerTip.com.
Entendeu?
Entendi.
O Contain,
aonde tiver
a PowerTip.com,
ele aceita.
Então,
pode ser,
por exemplo,
PowerTip.com,
arroba gmail.com.
Esse e-mail,
ele iria aceitar.
Entendeu?
Entendi.
Agora,
aqui não.
Aqui eu estou
mandando que o final
seja PowerTip.com.
Só que,
se eu pôr o arroba aqui,
é melhor ainda,
porque,
eu falei para vocês,
se eu não põe um arroba aqui,
é,
LuizPoerTip.com,
imagina um e-mail
chamado
contato,
arroba,
LuizPoerTip.com.
Ele ia aceitar,
se tivesse,
se tivesse esse,
aqui, ó,
sem o arroba ali,
entendeu?
você põe um arroba aqui
para bloquear
domínios,
domínios,
tipo phishing, né?
Ele parece que é,
mas não é,
entendeu?
Entendi.
O contém,
o contém é a mesma coisa,
gente, ó,
o contém é assim,
ó,
você não precisa pôr
a porcentagem nele,
mas, assim,
aonde tiver a palavra
que ele aceita.
Então, a Rose,
vamos supor que a Rose
quer mandar um e-mail
para todo mundo
que se chama Tiago.
Ela vai vir aqui,
ó,
vai pôr Tiago aqui, ó.
Todos os contatos
que tiverem Tiago
em algum lugar
do e-mail dele,
tanto antes do arroba,
quanto depois do arroba,
vai entrar nesse segmento aqui,
usando o contém, né?
Então, o como Tiago
é um pouco mais,
é mais poderoso,
vamos dizer assim, né?
Porque você controla
como que você quer, né?
Então, olha,
eu quero que comece
com Tiago.
Aqui, né?
Então, tem que,
as primeiras letras
tem que ser Tiago.
Eu coloquei o...
Eu pus como como aqui
e coloquei a porcentagem.
Luiz Tiago
não vai entrar,
porque o Luiz
começa com Luiz,
não com Tiago.
Entendeu, Tiago?
Agora,
se fosse o contém ali,
ele ia aceitar
o Luiz Tiago
e ia entrar.
Porque tanto faz
para ele estar
no começo,
no fim.
O que importa
para o contém
é que tenha
a palavra Tiago
no texto.
Pegou?
pegou ali?
Tranquilo.
É, vamos supor assim,
imagina que você
tem um campo ali,
por exemplo,
chamado
último produto
comprado.
E você vai salvar
lá o nome do produto.
E você quer pegar
todo mundo
que comprou
uma camiseta.
Então, beleza,
você vem aqui,
contém
e pôr
camiseta.
Então,
todo mundo
que tiver um campo
lá,
último produto,
camiseta azul,
camisa vermelha,
tendo a camiseta
no nome,
ele vai aceitar.
Entendeu?
Entendeu, Tiago?
Isso aqui?
Entendi, Luiz.
Tem as aplicações,
né,
assim,
disso aqui.
E temos também
o não é.
O não é
é o contrário
do como.
Então,
eu quero todo mundo
que no campo
e-mail
não tenha
em nenhum lugar
aqui,
ó,
powertick.com.
O caso aqui
tem que pôr aqui,
né?
É o contrário
do like,
né?
Então,
eu vou pegar
todos os e-mails
menos o powertick.com.
O que eu falei
pra vocês,
você pode criar
uma lista
pra pegar
todo mundo
que seja gmail
e criar uma lista
com todo mundo
que não é gmail,
né?
Pra poder dividir
a sua base
em dois,
por exemplo.
Então,
entenda que
a sua métrica
com gmail
vai ser uma,
mas a sua métrica
com não gmail
vai ser outra,
né?
A gente vai falar
muito disso
na hora de entregabilidade,
né?
Quando tiver no modo
de entregabilidade.
Mas isso aqui
é um recurso
muito poderoso
do Maltic.
Eu poder filtrar
dessa maneira
os contatos,
né?
Isso aí, Thiago,
você vai usar
pra domínio,
pra,
como eu disse,
né?
Assim,
textinhos específicos
no corpo,
em algum lugar,
em algum lugar ali.
Então,
assim,
tem gente
que monta segmento
filtrando todo mundo
que tenha contato
no nome,
né?
Que são aqueles e-mails
que não tem
no nome de uma pessoa,
né?
São e-mails que não são
de nome de pessoas.
Contato,
atendimento,
suporte,
financeiro,
não responda,
sabe esses e-mails assim?
Então,
você consegue filtrar
quem são e-mails
que,
teoricamente,
são de uma pessoa
e quem são os e-mails
que são desses contatos,
a gente chama de
role or business,
né?
E-mails
de cargo
ou de alguma coisa
de negócio,
né?
Tem gente que não manda,
eu conheço cliente
que não manda e-mail
que não cede
para uma pessoa.
Então,
ele filtra aqui
atendimento,
suporte,
help,
ele busca
essas palavrinhas.
Tem essa palavrinha,
ele não manda.
Vai do seu critério aí,
entendeu?
Pegou aqui?
Beleza.
Esse de texto
é o mais poderoso,
né?
Assim,
de...
Aí, pessoal,
a gente também tem aqui
a expressão regular.
Expressão regular
é um assunto
super complexo,
não sei se vocês já
se depararam
com uma questão
de expressão regular.
Então,
imagina o seguinte,
Tiago,
você salvou aqui
como texto
o campo telefone,
certo?
E aí você fala assim,
Luiz,
eu quero saber
todo mundo
que me passou
o DDD.
Como fazer isso?
Então,
vai ter lá
o custódio
que preencheu
de um jeito,
vai ter a Sara
que fez de outro
e eu fui lá
e coloquei de outro.
Com expressão regular,
você consegue
trabalhar melhor
essa cadeia de texto,
né?
Então,
assim,
é um...
Você colaria aqui,
né?
Assim,
você tem que achar
um maluco aí
que monte
expressões regulares,
né?
E o Malte
que vai fazer
esse processamento.
Então,
basicamente,
uma expressão regular,
ela verifica
itens na cadeia
de caracteres.
Então,
imagina que a Rose
vai falar,
Luiz,
eu quero todo mundo
que não tenha...
que tenha nome
e sobrenome.
Ou seja,
a pessoa tem
um conjunto
de palavras,
tem um espaço,
mais um outro conjunto
de palavras,
por exemplo.
Que,
no caso,
seria o sobrenome
dela, né?
Você consegue
filtrar isso
com expressão regular.
Luiz,
eu quero todo mundo
que tenha número
no e-mail.
De novo,
né?
Tem gente
que não gosta
de entregar e-mail
para quem tem número.
Geralmente,
o robozinho
faz número
no e-mail, né?
Então,
é um critério
também de entregabilidade,
né?
Ó,
eu vou filtrar
minha base.
Todo mundo
que tem letras
e eu vou filtrar
quem é Gmail.
Tem número
de e-mail
e não tem número,
dando um exemplo.
Então,
assim,
a expressão regular,
ela permite
que a pessoa trabalhe
mais o termo.
Porém,
ela é um assunto
extremamente complexo.
Geralmente,
você vai achar
um código,
um site
que te dá
um monte de código
de expressão regular
pronto
e você vai utilizar ele,
né?
Então,
assim,
mas o Mount
é uma das poucas
ferramentas
que permite
que você use
expressão regular
para filtrar contato.
Por quê, né?
O processamento
disso é muito grande.
Se você fazer
um segmento ali
com um like,
com como,
com como tem,
você vai ver
que ele roda
rapidinho até.
Agora,
quando você monta
um segmento
com expressão regular,
aí o bicho pega.
Aí demora mesmo, né?
Porque ele tem
muito mais processamento ali.
Mas é legal você ver
que o Mount
tem esse poder aqui, né?
De você poder
utilizar isso daqui.
Aí, pessoal,
a gente tem aqui, ó,
o começar com
e finalizar com,
que é o mesmo esquema
que a gente viu
aqui no como, né?
Quando eu ponho lá
a minha porcentagem.
Então, eu quero
todo o e-mail
que finaliza
com arroba
powertik.com.
Então, tem que ter um,
tem que ser um e-mail mesmo, né?
Para ter o arroba ali.
Ah, ô Luiz,
o powertik.com.br
entra?
Não, porque eu coloquei
powertik.com só aqui.
Ah, aqui eu quero
todo mundo
que finaliza
com gmail.com.
Ou que,
aqui, ó,
começar
ou finalizar, né?
Então, eu quero
todo mundo
que começa
como contato.
Eu posso vir aqui
e colocar de novo,
aqui, ó,
e-mail.
Ou
começa
com
atendimento.
Ou que começa
com e-mail.
Ou
começa
com
suporte.
Então, essa
é uma maneira
que você tem
de fazer
esse segmento
aí de
hold your business, né?
Você
filtrar quem
não colocou
o nome de pessoas
ali, entendeu?
E o mesmo acontece
por finalizar com, né?
Mas no caso
de um e-mail,
você começa
com o nome
e finaliza
com o domínio, né?
Mas tem essa diferença,
entendeu?
Imagina que você vai
filtrar código
de produto.
Você quer
todo o produto
que começa
com KB.
Então,
é começar com
KB.
Independente
do qual seja
o restante
desse código
de produto aí,
mas que começa
com KB.
Ou você quer
que todo o produto
que finaliza
com 2022,
o final,
os últimos
dígitos desse produto
são em 2022.
Então,
eu vou finalizar
com...
Beleza?
Aqui, pessoal,
essa questão aqui
de fazer isso daqui?
Ali,
você coloca
o E ou...
Você coloca
o OU, né?
Mas o que significa
isso?
Explicar isso agora.
A Rosa
está conectada
aqui.
O E, pessoal,
esse aqui é um operador
lógico.
Então,
quando eu uso
OU,
aqui no caso
eu usei o OU,
qualquer um
desses três
que for verdadeiro,
ele vai entrar
nesse segmento aqui.
Então,
imagina o e-mail
atendimento
arroba
powertic.com.
Esse e-mail não existe,
mas imagina ele.
Como eu tenho
atendimento aqui,
ele vai entrar.
Agora,
imagina o e-mail
help
arroba
powertic.com.
Ele não está
nem aqui,
nem aqui,
nem aqui.
Nenhum dos três.
Então,
ele não vai entrar.
Então,
quando você usa
o OU,
qualquer um
das opções
que tiver aqui,
qualquer uma,
se tivesse
20 opções,
se uma
for verdadeira,
ele dá
como positivo.
Quando você usa
o E,
operador E aqui,
todas as três
tem que bater.
Todas as três
tem que ser
positivo.
Entendeu?
Então,
assim,
aí é mais restrito.
Então,
eu quero,
assim,
nesse caso
que seria impossível
eu usar isso daqui,
mas imagina
que a pessoa
tem que ter
Luiz no nome,
tem que ter
Eduardo no nome
Luiz e Eduardo.
Então,
tem que ser
Luiz Eduardo.
Entendeu?
Luiz Henrique
vai entrar?
Não,
porque tem o Luiz,
mas não tem o Eduardo,
então ele não entra.
Entendeu?
Então,
quando você usa o E,
tudo que colocar aqui
tem que dar positivo.
Todos os filtros
que tiverem aqui
tem que atender.
Quando você usa o OU,
qualquer um,
assim,
se for todos,
beleza,
mas pelo menos um
atender,
ele vai poder
entrar aqui.
Pegaram essa parte
do E ou do OU?
Sim.
Às vezes você
quer usar
E mesmo,
então imagina assim,
a Rosa fala assim,
Luiz,
eu quero todo mundo
que já marcou
uma consulta comigo
e que já
abriu um e-mail.
Então,
é um E,
ela tem que ter
consulta
e tem que ter
o e-mail.
Rosa,
tem uma pessoa
que tem a consulta,
mas nunca lê o e-mail.
Isso,
não entra,
porque nenhum
ali pode dar falso,
entendeu?
Pegaram isso
para essa parte
do E ou do OU?
Beleza,
Luiz,
aí ficou claro.
Conforme eu for
adicionando o item
da minha pilha aqui,
o E é mais complicado,
porque vai bater,
quanto mais você colocar
aqui,
mais difícil fica.
Então,
imagina que o Thiago
falasse assim,
Luiz,
eu quero pegar os caras
que são
totalmente engajados,
ou seja,
eu quero pegar o cara
que tem que ler o e-mail
e que tem ponto
e que tem page view,
visitou uma página
e que é cliente,
por exemplo.
Então,
tem que cumprir
todos os requisitos,
você vai cada vez
mais afunilando
seus contatos aí.
Quando você usa o OU,
nem tanto,
se o cara nunca
abriu o e-mail,
mas ele tem
um page hit,
então ele entra
no segmento.
Ou seja,
o E é para
refinar a pesquisa,
Luiz.
Para refinar,
refinar mais ainda.
O OU também refira,
vamos dizer assim,
mas a ideia do OU,
é justamente
abrir um pouco
mais o leque ali.
Sim,
ele é mais amplo.
Isso.
Agora,
é mais amplo,
mas vai de acordo
com o que você
precisa fazer.
Às vezes,
você vai usar o OU,
às vezes,
você vai usar o E.
Você pode misturar
também ali
vários OU,
vários E,
como o áudio permite.
Então, pessoal,
esse segmento
do tipo texto,
eu começo sempre
por ele,
porque ele é
bem poderoso,
esse processamento
de informações
que no Maltic,
ele é bem poderoso mesmo.
Nem todas as ferramentas
dão todas as opções
aqui,
porque como o Maltic,
você controla
o processamento
da máquina,
então fica mais fácil
para você.
Imagina um sistema
que seja SaaS,
roda num servidor lá,
o cara vai querer
economizar o máximo possível.
Então,
por isso que acaba
que o Maltic tem
e outros não tem,
porque como é a gente
que roda o Maltic,
então beleza,
essa máquina
está sobrecarregada,
é só ir lá
fazer um upgrade dela.
Mas isso aqui
é fantástico,
as possibilidades
aqui são
infinitas,
dependendo
do que você salvar
no campo ali
e você poder
vir aqui
e filtrar
esses contatos.
Pegaram, pessoal,
essa parte aqui?
Sim.
Ô Luiz,
aí tem esse
negocinho
que está em azul aí,
esse aviso,
está vendo?
Porque não tem
nenhum
não tem nenhum
contato,
é isso?
Não,
aqui ele fala assim,
não tem aquele esquema
do segmento estático
quando eu importo
o contato já
e coloco ele
no segmento?
Aqui ele está alertando
que se eu colocar
alguém nesse segmento
aqui manualmente,
independente do filtro,
ele vai continuar ali,
entendeu?
Então imagina
um segmento
que filtra
todo mundo
que é Gmail,
mas manualmente
eu vou lá
ou pego o Thiago
Hotmail
e coloco o Thiago
Hotmail lá,
ele vai ficar lá.
O filtro
não vai nem colocar
e nem tirar ninguém,
ninguém que foi
posto manualmente,
entendeu?
Porque às vezes
o pessoal fala assim,
ah Luiz,
eu vou importar
e depois eu vou lá
e tiro,
não dá,
ele não vai sair,
tem que,
quem é manual
tem que ser manual,
entendeu?
Ah,
entendi.
Então aí,
por exemplo,
eu vou fazer
um novo segmento,
mas ele vai pegar
de todos os contatos
que eu tenho
no Malti.
De todos
que eu tenho no Malti.
Aqui a gente vai ver
na próxima aula agora
os outros tipos
de campo
e aí você vai combinando
com data,
com número,
entendeu ou não?
Aqui eu expliquei o texto
porque ele é o maior,
vou pôr nessa aula o maior,
mas,
ah Luiz,
eu quero todo mundo,
mas quero todo mundo
de três meses para cá,
aí é diferente.
Todos os e-mails
que leram um e-mail
nesse ano,
por exemplo.
Então você vai conseguir
melhorar esse segmento seu,
essa segmentação sua,
entendeu?
com os outros tipos
de campo
do Malti.
Pessoal,
tranquilo então
para essa aula aqui?
Alguma pergunta
em relação ao texto?
Na próxima aula
eu vou falar
sobre os outros tipos
de campos aqui
e sobre os comportamentos
também do Malti.
Beleza?
Beleza.
Então vamos dar
uma pausinha aqui
e aí a gente já volta,
tá bom?
Já chamo vocês
lá no grupo
lá também.
Obrigado, viu?
Até mais.
