---
tipo: transcricao-aula
curso: Formação - Promova Web
especialista: Luiz Eduardo Oliveira Fonseca (Promovaweb)
modulo: "05. Automação de Marketing"
submodulo: "1.03 - Formulários e Ativos do Mautic"
tag: "#F424"
message_id: 426
tamanho_mb: 176.69
atualizado: 2026-10-19
---

# #F424 15. Gatilhos de Pontuação

- **Curso:** [[cursos/formacao-promova-web/CURSO|Formação - Promova Web (Luiz Eduardo Fonseca)]]
- **Módulo:** `05. Automação de Marketing` | **Submódulo:** `1.03 - Formulários e Ativos do Mautic`
- **Tamanho do Arquivo Original:** `176.69 MB`
- **Cérebro de Referência:** [[cerebros_referencias/Luiz_Eduardo_Promovaweb/PERFIL_E_FRAMEWORKS|Dossiê Promovaweb]]
- **Voltar ao Índice:** [[cursos/formacao-promova-web/00_INDICE_FORMACAO_PROMOVA_WEB|Índice de Aulas]]

---

## ⏱️ Transcrição Detalhada com Carimbos de Tempo

[00:00 - 00:17] Aquela mesma coisa de sempre, tá? Tem dúvida? Só perguntar, tá, gente? Vocês estão vendo minha tela aí? Tudo certinho, estamos ouvindo bem, né? Tudo certinho, né? Vocês estão vendo minha tela?
[00:19 - 00:22] Sempre está visível.
[00:23 - 00:44] Pessoal, o Mautic, ele, no marketing, né? A gente tem ali o famoso Lead Score, né? A gente vai ter uma aula mais pra frente falando só sobre isso, porque como é um assunto teórico, ele é mais, não queria colocar aqui agora, né? Mas o Mautic, ele tem alguns recursos pra quem trabalha com o Lead Score.
[00:44 - 00:58] Então, a grosso modo, né? O Lead Score é uma metodologia aí que você vai aplicando uma pontuação nos contatos e baseado na pontuação que ele tem, você vai executar alguma ação com ele.
[00:59 - 01:07] Então, imagina que você tenha um sistema de e-learning, né? Vou pegar aí o caso do... Ah, o Ricardo não voltou aqui pra segunda aula.
[01:07 - 01:28] Então, assim que a pessoa concluir uma aula, você quer dar um ponto pra ela. Então, quem tiver 30 pontos, teoricamente, concluiu 30 aulas, né? E tudo que a pessoa fizer, a pessoa se inscreveu no curso, ela ganha um ponto, a pessoa, ela assinou algum item seu, ela ganha mais um ponto.
[01:29 - 01:44] Chega em algum determinado momento, você fala assim, ó Luiz, quem tem ali 40 pontos, ou seja, um cara que ele... Pra ele conseguir 40 pontos, ele teve que comprar muita coisa, ou ele teve que assistir muita aula, ou ele teve que fazer ali, né? Alguma jornadinha que você criou.
[01:45 - 01:52] Então, um cara que tem 40 pontos, ele já é uma pessoa bem engajada, né? Pra ele conseguir aquele número ali, não foi fácil, entendeu?
[01:52 - 01:57] Então, ele teve que realmente interagir com materiais, com seus itens.
[01:59 - 02:04] Então, você fala assim, ó Luiz, quando a pessoa chega em 40 pontos, eu quero executar uma campanha pra ela.
[02:04 - 02:10] Eu quero mandar um parabéns pra ela, dizer que ela é uma pessoa que tá aqui no... é um contato.
[02:10 - 02:16] Eu posso até oferecer a minha agenda pra ela marcar um horário e conversar comigo, pra eu poder conhecer melhor ela,
[02:16 - 02:19] que depois eu vou pegar isso e vou alimentar o meu CRM, né?
[02:20 - 02:24] Mandar aquele formularozinho esperto, perguntando até o CPF dela, hein, que sabe?
[02:26 - 02:27] E aí, custódio, tudo bom?
[02:27 - 02:31] Olha, eu vi aqui que você tá interagindo bastante com o nosso material.
[02:32 - 02:39] Ô custódio, vamos bater um papo aqui, preenche esse formular aqui de 58 campos, né?
[02:40 - 02:42] Eu quero um sistema pra destruir esse site.
[02:44 - 02:45] Pra poder fazer isso daí, né?
[02:45 - 02:51] Então, assim, a pontuação, ela serve pra isso, pra você poder medir o engajamento.
[02:51 - 02:57] Quando a gente for falar sobre isso aí, né, a gente vai explorar mais, mas geralmente você dá ponto e tira ponto, né?
[02:57 - 03:01] Então, ah Luiz, eu mandei um e-mail pro cara, eu tiro um ponto.
[03:01 - 03:08] Ele abriu o e-mail, eu dou dois pontos pra dar o ponto que eu tirei, mais o ponto que ele ganhou por abrir o e-mail, né?
[03:09 - 03:11] E, ah, ele preencheu um formulário, ganha um ponto.
[03:12 - 03:13] Então, o que o Maltic faz?
[03:13 - 03:19] Mas pra facilitar a nossa vida, pra que tudo fique mais transparente, mais simples, né?
[03:19 - 03:25] O Maltic, ele quebra um galho nosso aí e oferece esse componente de pontos aqui, né?
[03:26 - 03:28] Um componente global de pontos.
[03:29 - 03:32] Tem alguns lugares que eu posso pôr ponto no contato.
[03:32 - 03:37] Eu posso pôr ponto no contato por API, mas eu tenho que montar a regra.
[03:37 - 03:41] Eu posso colocar ponto no contato por formulário, né?
[03:41 - 03:44] Então, eu tenho que também ir lá em todos os formulários e marcar isso daí.
[03:45 - 03:52] Eu posso dar um ponto pro contato quando ele é através de uma campanha, né?
[03:52 - 03:54] Então, numa campanha eu posso dar e tirar ponto também.
[03:55 - 03:58] Manualmente, eu também posso dar e tirar ponto do contato.
[03:58 - 04:02] Então, eu tenho diversos lugares onde eu posso dar e tirar ponto do contato.
[04:03 - 04:08] O problema, pessoal, é que conforme o seu marketing cresce, você fala assim,
[04:08 - 04:11] nossa, Luiz, eu não sei nem mais quantos pontos eu tô dando.
[04:11 - 04:13] Eu nem sei mais aonde eu tô dando pontos pros caras.
[04:14 - 04:17] Eu só sei que as pessoas estão ganhando pontos e tá meio fora de controle.
[04:18 - 04:21] Eu não tô confiando mais tanto, não, nesse meu lead score aqui.
[04:22 - 04:23] E aí começa a virar um problema, né, pessoal?
[04:23 - 04:25] Porque saem um pouco do controle.
[04:25 - 04:27] Porque eu vou ter pontuação no formulário, na API,
[04:27 - 04:31] o N2N dando ponto pro cara, as minhas campanhas dando ponto pro cara.
[04:32 - 04:34] O cara preencheu um formulário e ganhou ponto.
[04:34 - 04:35] Então, o Maltic fez o quê?
[04:36 - 04:37] Ele deu uma...
[04:37 - 04:39] Isso aqui tem desde sempre no Maltic, né?
[04:39 - 04:40] Mas é um recurso de novo, né?
[04:40 - 04:43] Aqueles recursos que ficam escondidinhos ali.
[04:44 - 04:46] O pessoal, às vezes, não dá muita atenção.
[04:46 - 04:48] E é um recurso poderoso, é um recurso legal, né?
[04:49 - 04:51] Que é uma central de pontos, vamos dizer assim, né?
[04:52 - 04:55] Até o próprio Maltibot aqui, né?
[04:55 - 04:57] Que é o nosso botzinho aqui do Maltic.
[04:58 - 04:59] Ele dá uma dica pra gente ali, né?
[05:00 - 05:01] Ele fala, né?
[05:01 - 05:05] Use as ações de ponto pra ajudar a ajustar a contagem de pontos de contato
[05:05 - 05:07] com base em eventos definidos.
[05:08 - 05:12] Lembrando que eu posso fazer as mesmas coisas
[05:12 - 05:14] nos campanhas, nos formulários.
[05:14 - 05:16] E eu também posso fazer aqui.
[05:17 - 05:20] A diferença é que aqui fica um pouco mais organizado.
[05:21 - 05:23] Eu vou diminuir o tamanho da minha campanha.
[05:23 - 05:26] Eu vou deixar o meu formulário um pouquinho mais rápido.
[05:27 - 05:28] E eu vou transferir pra cá
[05:28 - 05:33] essas ações de dar ou tirar ponto de contato.
[05:34 - 05:34] Entenderam, pessoal?
[05:35 - 05:38] Em linhas gerais, pra que funciona essa tela aqui?
[05:38 - 05:41] De você poder gerenciar por aqui?
[05:41 - 05:42] Então, olha só.
[05:42 - 05:43] Se eu vier aqui em pontos, ó.
[05:43 - 05:44] Eu vou ver no botão novo.
[05:46 - 05:48] O Maltic, ele vai perguntar uma coisinha bem simples pra mim.
[05:49 - 05:50] O nome da ação.
[05:51 - 05:52] Então, por exemplo, ó.
[05:54 - 06:00] Menos um ponto por ter recebido um e-mail.
[06:01 - 06:05] Então, toda vez que o meu Maltic mandar um ponto, eu vou vir aqui, ó.
[06:06 - 06:07] É enviado um e-mail.
[06:07 - 06:10] Tá vendo que na opção quando um contato, né?
[06:10 - 06:12] Quando foi enviado um e-mail pra ele.
[06:13 - 06:18] Se eu não preencher esse campinho de baixo, sempre que o Maltic mandar um e-mail pro contato,
[06:19 - 06:21] qualquer e-mail, eu vou vir aqui, ó.
[06:21 - 06:23] E eu vou dar um menos um pra ele.
[06:23 - 06:24] Eu vou tirar um ponto dele.
[06:25 - 06:25] Por quê?
[06:25 - 06:29] Porque eu quero manter o meu lead score em dia, né?
[06:29 - 06:37] Então, se eu for pontuar a pessoa com base nos e-mails que ela abre, nada mais justo do que eu tirar ponto com ela com os e-mails que ela recebe, né?
[06:37 - 06:41] Porque eu mandei um e-mail pro Martin, eu tirei um ponto dele.
[06:41 - 06:47] Então, agora o Martin interagiu com o meu e-mail, eu vou dar o ponto que eu tirei e mais um ponto pra ele.
[06:47 - 06:49] Então, o Martin vai ter um saldo de um ponto.
[06:49 - 06:51] Eu vou aumentar um ponto nele.
[06:51 - 06:54] Essa é uma estratégia muito comum de utilizar, né?
[06:55 - 06:57] E eu posso montar ela globalmente aqui.
[06:57 - 07:02] Então, tanto faz se for e-mail de campanha, e-mail de broadcast, qualquer e-mail que o Maltic mandar pra pessoa,
[07:03 - 07:04] ele vai lá e vai tirar um ponto dela.
[07:06 - 07:14] Pegar a pessoa essa questão aqui, ó, você dá um nome pra ele, você marca quantos pontos a pessoa vai receber ou você vai tirar dela, né?
[07:14 - 07:15] E qual que é a ação.
[07:16 - 07:23] E aqui na ação, pessoal, é interessante a gente observar também que o Maltic, ele, com o passar do tempo, ele vai melhorando isso daqui, né?
[07:23 - 07:24] Mas olha só.
[07:25 - 07:26] Quando a pessoa abrir um e-mail.
[07:28 - 07:30] Luiz, mas beleza, né?
[07:30 - 07:37] O custódio aqui, ele, eu mandei um e-mail pro custódio, o custódio abriu um e-mail meu.
[07:38 - 07:39] Eu vou dar um ponto pro custódio.
[07:39 - 07:42] Então, eu vou vir aqui e vou pôr um ponto pro custódio.
[07:42 - 07:47] E aí você fala assim, ó, mas Luiz, isso vai mandar 10 e-mails pro custódio.
[07:47 - 07:48] O que o Maltic faz?
[07:49 - 07:52] Eu tenho essa opção aqui, ó, é repetível.
[07:53 - 07:54] Teria ser repetitível, né?
[07:55 - 07:56] Que é o quê?
[07:57 - 08:00] Sempre que o custódio abrir um e-mail, eu vou dar um ponto pra ele.
[08:00 - 08:02] Toda vez que ele abrir o e-mail, eu vou dar um ponto pra ele.
[08:03 - 08:06] Luiz, mas e se ele abrir o mesmo e-mail duas vezes?
[08:06 - 08:08] Eu vou dar dois pontos pra ele, né?
[08:08 - 08:10] Porque ele vai, a questão aqui, ele abriu o e-mail.
[08:10 - 08:12] Então, ele interagiu com aquilo ali, né?
[08:12 - 08:15] Eu vou tirar um quando eu mandar, mas eu só vou mandar uma vez, né?
[08:16 - 08:21] Mas se ele abrir aquele e-mail que eu mandei, se ele abrir o e-mail 10 vezes, vai dar um ponto pra ele toda vez que ele abrir.
[08:22 - 08:25] E assim você vai construir no seu lead score, né?
[08:26 - 08:30] Então, aqui no caso, né, ó, eu posso dar um ponto quando a pessoa abre o e-mail.
[08:31 - 08:36] Eu posso dar ou tirar um ponto quando o Maltic envia um e-mail pra ela, né?
[08:37 - 08:37] Eu posso...
[08:37 - 08:40] E aqui, pessoal, é bom também mostrar o seguinte, né, ó.
[08:41 - 08:43] Eu posso criar aqui, ó.
[08:43 - 08:46] Eu posso listar quais e-mails eu quero que entre nessa regra aqui.
[08:47 - 08:50] Se eu não preencher nenhum, qualquer e-mail tá valendo.
[08:51 - 08:53] Tanto pro e-mail que enviou, quanto pro e-mail que leu.
[08:54 - 08:56] Agora, se eu vier aqui e limitar, ó.
[08:56 - 09:03] Então, se ele baixar, se ele abrir um desses três e-mails aqui, ó, aí sim eu vou vir aqui e eu vou dar um ponto pra ele.
[09:03 - 09:08] Pegaram essa questão, pessoal, de você limitar ou não a pontuação?
[09:08 - 09:12] Eu posso ir especificamente no item ou eu posso utilizar qualquer item, né?
[09:13 - 09:17] Isso aqui ajuda muito você a organizar o seu lead score, né?
[09:17 - 09:19] Pra que ele não vire uma bagunça, literalmente, né?
[09:19 - 09:21] Às vezes vira bagunça mesmo.
[09:21 - 09:23] Você tem um contato lá que tem dois mil pontos.
[09:23 - 09:24] Você fala, mas como assim, cara?
[09:24 - 09:25] Como é que você mede isso daí, né?
[09:25 - 09:26] Como é que...
[09:26 - 09:28] Qual que é a diferença do cara que tem um pro cara que tem dois mil?
[09:29 - 09:29] Entendeu?
[09:30 - 09:34] Então, aqui fica muito mais fácil pra que vocês não percam o controle, tá, gente?
[09:35 - 09:39] Tudo bem aqui em relação a essa parte aqui?
[09:40 - 09:43] Aí, ó, eu tenho a mesma coisa pra ativo.
[09:44 - 09:47] Eu, particularmente, gosto muito da questão do ativo.
[09:47 - 09:50] Porque em relação a abrir e-mail, a gente comentou um pouco no começo,
[09:50 - 09:54] a gente vai falar mais disso na aula de e-mail, também na aula de entregabilidade.
[09:55 - 09:57] O robôzinho também abre e-mail.
[09:58 - 10:00] Então, não necessariamente foi uma pessoa que abriu e-mail, né?
[10:00 - 10:01] Beleza, tá aí tudo bem.
[10:02 - 10:04] Só que vamos supor, no meu caso aqui, por exemplo,
[10:05 - 10:06] eu falo assim, ó, Luiz,
[10:08 - 10:09] aqui, ó, do ativo.
[10:10 - 10:13] Eu mandei um call to action, eu mandei um ativo no corpo do e-mail.
[10:13 - 10:15] Então, eu coloquei lá um link.
[10:15 - 10:18] Por exemplo, né, eu coloquei aqui o link da aula de vocês.
[10:18 - 10:21] Vamos supor que eu não estou usando Telegram, né?
[10:21 - 10:23] Ou, no caso aqui, eu estou usando Telegram.
[10:23 - 10:25] Toda vez que algum de vocês
[10:25 - 10:28] clicarem no link pra poder vir aqui no Zoom e assistir a aula,
[10:29 - 10:30] eu vou poder vir aqui,
[10:30 - 10:32] eu vou escolher lá o meu ativo, né?
[10:32 - 10:34] Olha lá o ativo lá de...
[10:34 - 10:35] da aula.
[10:35 - 10:37] E eu vou poder vir aqui e dar um ponto.
[10:38 - 10:39] Ou dar cinco pontos, né?
[10:40 - 10:41] De onde a gente está de um em um ponto, né?
[10:42 - 10:43] Eu vou vir, então, toda vez que o custódio,
[10:43 - 10:45] assistiu uma aula minha,
[10:45 - 10:47] o custódio vai ganhar um ponto.
[10:48 - 10:51] Agora, se eu não vier aqui e não escolher nenhum ativo,
[10:52 - 10:54] pra qualquer um, beleza.
[10:54 - 10:57] Às vezes, pessoal, você quer realmente...
[10:57 - 10:59] Fala assim, ó, Luiz, eu queria dar um ponto pro cara
[10:59 - 11:01] se ele baixasse o ativo.
[11:01 - 11:04] Eu tenho que montar uma campanha pra fazer isso?
[11:04 - 11:04] Não.
[11:05 - 11:07] Você pode vir aqui e criar isso daí, né?
[11:08 - 11:10] Ô, Luiz, toda vez que eu montar um formulário,
[11:10 - 11:13] eu tenho que ir lá e marcar que eu vou dar um ponto pro cara?
[11:14 - 11:14] Não.
[11:15 - 11:16] Você tem a opção também aqui, ó.
[11:17 - 11:18] Enviar um formulário.
[11:18 - 11:21] Você pode escolher qual formulário que você quer controlar, né?
[11:21 - 11:23] E você pode colocar aqui a pontuação.
[11:24 - 11:28] Lembrando sempre, pessoal, isso aqui existe pra que você se organize.
[11:29 - 11:32] Lá no formulário, eu posso dar o ponto pro custódio.
[11:32 - 11:33] Beleza.
[11:33 - 11:37] Mas na hora que eu for fazer uma visão geral das coisas,
[11:38 - 11:42] eu vou ter que abrir forma por forma pra poder ver quantos pontos que eu tô dando.
[11:42 - 11:45] Aqui é muito mais fácil você gerenciar isso daí, né?
[11:45 - 11:48] São dois lugares que fazem a mesma coisa, né?
[11:49 - 11:51] Então, aqui você vai ter uma visão mais ampla, né?
[11:51 - 11:57] De, olha, toda a minha pontuação, todas as minhas regras de lead score estão aqui, né?
[11:57 - 12:02] Falo pra vocês, nas consultorias, um dos problemas que as pessoas têm hoje,
[12:03 - 12:08] e que eu vejo toda vez, e eu fico muito chateado, é falta de organização.
[12:09 - 12:12] Vocês aí, como consultores, ou quem vai ter cliente,
[12:13 - 12:17] às vezes, o problema do cliente não é como ele usa o malte,
[12:17 - 12:21] que não é que o malte trava, não é que a campanha dele é ruim,
[12:21 - 12:24] é que é tudo uma bagunça muito grande, né?
[12:24 - 12:27] É tudo muito bagunçado, é tudo muito espalhado.
[12:27 - 12:31] Então, às vezes, só de você conseguir trazer uma lógica ali pras coisas,
[12:31 - 12:33] trazer uma lógica, literalmente, né?
[12:33 - 12:37] Você dar uma lógica ali pras coisas, já ajuda bastante
[12:37 - 12:41] você a organizar o malte do cliente, você identificar problemas,
[12:41 - 12:44] ou evitar os problemas, que é melhor ainda, né?
[12:45 - 12:47] O problema bom é aquele que você não tem, né?
[12:47 - 12:50] Então, assim, no caso aqui dessa pontuação,
[12:51 - 12:55] eu, ontem eu mostrei pra vocês como é que faz pra adicionar ponto no contato no formulário,
[12:55 - 12:58] eu sugiro, né, eu coloco assim,
[12:58 - 13:00] ó, Luiz, qual que é a sua dica?
[13:00 - 13:02] Eu sei que o Tiago vai perguntar isso aí.
[13:02 - 13:03] Luiz, qual que é a melhor opção?
[13:04 - 13:06] A melhor opção, Tiago, é usar aqui, né?
[13:06 - 13:10] Assim, toda a sua pontuação, você concentrar aqui,
[13:11 - 13:14] tanto pra quem abriu o e-mail, quanto pra quem baixou um ativo,
[13:15 - 13:18] quanto pra quem enviar um formulário.
[13:18 - 13:19] Ah, Luiz, mas eu quero aqui, então?
[13:19 - 13:20] Eu não quero.
[13:20 - 13:23] Esse ponto aqui, ó, o cara pegou um ativo aqui,
[13:24 - 13:25] esse ativo aqui, ó,
[13:26 - 13:28] eu só quero dar ponto pra ele uma vez.
[13:28 - 13:31] Então, você vem aqui, especifica o ativo que é,
[13:31 - 13:33] marca que não é pra repetir,
[13:33 - 13:35] se o cara baixar 10 vezes,
[13:35 - 13:37] eu só vou dar ponto pra ele uma vez.
[13:38 - 13:40] Então, você tem um controle sobre as coisas aqui, né?
[13:41 - 13:44] Também é bom você vir aqui, escolher lá a categoria, tudo, né?
[13:44 - 13:48] Mas você tem um controle, e você também pode marcar aqui, ó,
[13:49 - 13:51] pra quando vai valer a regra, né?
[13:51 - 13:53] Eu tenho alguns clientes, pessoal, que usam assim,
[13:54 - 13:57] se o cara abrir uma página do site dele, ele dá um ponto, né?
[13:57 - 14:00] Porque ele quer medir quem que consumiu mais conteúdo.
[14:00 - 14:01] Ele só dá ponto pra ele.
[14:01 - 14:03] Ele não dá ponto por e-mail, por formulário,
[14:03 - 14:04] é só por page hit.
[14:05 - 14:07] Aqui, ele resolveu no único lugar esse problema dele.
[14:07 - 14:11] Então, toda vez que a pessoa abrir uma página do site dele,
[14:11 - 14:12] vai ganhar um ponto.
[14:12 - 14:15] A hora que você vê lá o Tiago, o Tiago tem 600 pontos,
[14:16 - 14:18] e eu tenho 200 artigos,
[14:18 - 14:22] quer dizer que o Tiago, ele abriu 3 vezes meus artigos, por exemplo, né?
[14:23 - 14:26] Então, o Tiago é uma pessoa que ali realmente é engajado no meu site.
[14:26 - 14:28] Eu tô monitorando ele pela pontuação,
[14:28 - 14:30] ele tem uma pontuação muito alta, né?
[14:31 - 14:36] Então, assim, é sempre bom vocês terem essa noção aí, né?
[14:36 - 14:39] De que organizar aqui é uma boa prática.
[14:40 - 14:41] É obrigado a usar aqui?
[14:41 - 14:42] Não.
[14:42 - 14:43] Tem que usar aqui?
[14:43 - 14:44] Não.
[14:45 - 14:49] Mas, né, por aqui, você vai ter alguns benefícios, né?
[14:50 - 14:52] O Carlos perguntou sobre os anônimos.
[14:53 - 14:57] Então, Carlos, o anônimo, trabalhar com o anônimo é um problema.
[14:58 - 15:03] Aqui no caso, por exemplo, o e-mail não vai dar pra trabalhar com o anônimo, né?
[15:03 - 15:06] O ativo, a não ser que você deixe o ativo público no site,
[15:06 - 15:08] um anônimo vai poder ter contato com ele, né?
[15:09 - 15:12] Então, o e-mail a gente descarta, aqui a gente descarta, o formulário a gente descarta.
[15:13 - 15:14] Sobrou esses caras aqui embaixo, ó.
[15:14 - 15:19] O que eu vou mostrar pra vocês aqui também daqui a pouquinho, é que esses aqui é um pouco mais complexos.
[15:19 - 15:22] Mas dá pra trabalhar com o anônimo.
[15:22 - 15:28] O problema, Carlos, é que às vezes você tem tanto anônimo, que você tá processando mais anônimos do que contatos mesmo.
[15:28 - 15:32] E aí, sobrecarrega o somalte com o lixinho, vamos dizer assim, né?
[15:32 - 15:37] Eu, particularmente, gosto de só registrar o cara ali mesmo como anônimo, só pra saber o histórico dele.
[15:37 - 15:41] Mas pra trabalhar mesmo, eu prefiro com os contatos.
[15:41 - 15:46] Mas todos esses daqui, ó, eles só vão ser úteis pra contatos, né?
[15:46 - 15:52] Só esses dois últimos aqui, ó, que vamos dizer assim, são pontuações que estão expostas aos anônimos.
[15:53 - 15:54] Pontuações globais aqui, né?
[15:55 - 15:59] Então, é sempre bom também ficar atento isso daí, né?
[15:59 - 16:03] Essa pergunta do Carlos é legal, porque depende de como você trabalha o anônimo.
[16:03 - 16:07] Então, vamos supor, ah, Luiz, eu quero já pontuar o cara.
[16:07 - 16:10] Eu quero que a pessoa entre aqui já pontuada, né?
[16:10 - 16:13] Então, beleza, aí faz todo sentido, né?
[16:13 - 16:19] Mas não tem, vamos supor, eu falo pra você, a não ser que você dê o ativo pra um cara que não tá no seu malte,
[16:20 - 16:25] não tem como ganhar um ponto por ativo, não tem como ganhar um ponto por e-mail, nem por formulário, tá bom?
[16:27 - 16:29] Mas assim, beleza, né?
[16:29 - 16:32] Ah, Luiz, a minha estratégia se encaixa isso daí, né?
[16:32 - 16:35] Eu quero dar uma pontuação ali pra um anônimo, beleza?
[16:36 - 16:44] Pessoal, até aqui tudo bem, em relação aqui a dar e tirar ponto, pra tirar ponto eu tenho que pôr um valor negativo aqui, né?
[16:45 - 16:53] Aqui eu vou escolher o que eu quero dar ponto, qual foi a ação que a pessoa executou pra ela poder ganhar o ponto ou perder o ponto, né?
[16:54 - 16:56] Aqui eu posso especificar ainda alguns itens, né?
[16:57 - 17:02] Pra limitar, eu posso criar várias ações de ponto pra cada um dos meus e-mails importantes.
[17:03 - 17:08] Então, imagina que se o cara, lá eu tenho uma campanha que o cara recebe um e-mail falando assim,
[17:08 - 17:12] olha, é um baita do call to action lá, assim, olha, vamos marcar uma reunião.
[17:14 - 17:17] Se ele clicou, se ele abriu aquele e-mail, eu dou dois pontos pra ele.
[17:17 - 17:24] Se ele clicou no link lá, que manda pro Calendly, eu dou dez pontos pra ele, só pra eu poder aumentar o lead score dele, né?
[17:24 - 17:27] Depois a gente vai ver o que a gente faz com essa pontuação aí.
[17:27 - 17:30] Mas assim, fica a critério, não tem certo ou errado.
[17:31 - 17:38] Em cada caso aí, você volta de uma maneira, mas a regra é, quer organizar a pontuação, usa por aqui, tá bom?
[17:39 - 17:45] E por fim aqui, ó, nessa parte aqui de dar pontos, eu tenho esses dois caras aqui, ó.
[17:45 - 17:51] Então, eu posso dizer, né, que se o cara visitou uma landing page específica,
[17:51 - 17:56] no caso da landing page, eu tô falando das landing pages que eu crio aqui no Maltic, tá?
[17:56 - 17:58] Então, eu tenho aqui landing pages, né?
[17:58 - 18:03] Ah, Luiz, eu não uso landing page no Maltic, eu uso landing page no WordPress.
[18:03 - 18:05] Lá no meu WordPress, eu faço com Elementor.
[18:06 - 18:08] Então, não é essa opção aqui, ó.
[18:08 - 18:14] É essa opção aqui, ó, visitar URLs específicas.
[18:15 - 18:17] Então, aqui também é um recurso poderoso.
[18:17 - 18:21] E esse aqui, ó, Carlos, acho que é o único que é exposto mesmo ali por anônimo, né?
[18:22 - 18:28] Você vai poder controlar, pessoal, diversos aspectos da interação que a pessoa tem com o seu site.
[18:29 - 18:30] E isso aí ajuda bastante.
[18:31 - 18:33] Ele baixar um ativo é legal você controlar?
[18:33 - 18:33] Sim.
[18:33 - 18:35] O formulário também?
[18:35 - 18:35] Sim.
[18:35 - 18:37] Se ele abriu ou não o e-mail?
[18:37 - 18:39] Beleza, é mais questionável, mas beleza.
[18:40 - 18:41] Agora, no site, é muito mais comum.
[18:41 - 18:45] Hoje, a Sarah fez uma reunião comigo aqui, a Sarah me acompanha nas reuniões, né?
[18:46 - 18:55] De uma consultoria que o cara falou, ó, Luiz, ele precisa saber se a pessoa visitou tal página, tal página, e preencheu o formulário.
[18:56 - 18:58] Para ele poder startar a campanha dele.
[18:59 - 19:02] Então, aqui é legal, pessoal, porque eu posso dar pontuação através disso também.
[19:03 - 19:10] Então, vamos supor, assim, ó, um aluno que, talvez, o custódio, ele não tenha assistido a aula ao vivo.
[19:10 - 19:13] Então, ele não clicou naquele ativo, que dá um ponto para ele.
[19:14 - 19:19] Mas, eu quero saber se ele foi lá visitar a página da gravação, né?
[19:19 - 19:26] Então, assim, por exemplo, ó, quem clicar na aula ao vivo, eu posso dar dois pontos.
[19:26 - 19:31] Por ele ter participado aqui do ao vivo, que é um pouco mais difícil, com o horário, uma série de coisas.
[19:31 - 19:39] Mas, quem foi lá no meu app, powertick.com, e assistiu a gravação, eu posso falar assim, olha, aqui, ó, acessos na página, né?
[19:40 - 19:42] Número de vezes que a pessoa acessou a página.
[19:43 - 19:45] Então, por exemplo, ó, eu venho aqui e coloco, ó,
[19:46 - 19:58] .app.powertick.com.university.curses.xyz, que é o hashzinho desse curso aqui.
[19:59 - 20:00] É desse fundamento do Maltic.
[20:00 - 20:05] Então, se eu vou pôr um asterisco no final, que é um caractere coringa, né?
[20:05 - 20:18] Então, se o custódio acessou uma página, essa página aqui, ó, pelo menos 10 vezes, eu vou dar um ponto pra ele.
[20:19 - 20:34] Ou eu posso vir aqui e ser um pouco mais generoso e falar assim, olha, se ele acessar, eu tenho 20 aulas, se ele acessou 15 vezes, ah, 10, vai, 50%, eu vou vir aqui e eu vou dar 5 pontos pra ele.
[20:35 - 20:38] Então, é uma maneira que eu tenho de melhorar o meu lead score.
[20:39 - 20:46] Então, esse acessar, o que, pessoal, significa assim, ó, aqui poderia ser A, aqui poderia ser B, aqui poderia ser C, eu não sei o que tem depois.
[20:47 - 20:48] Por isso que eu venho aqui e coloco um asterisco.
[20:49 - 20:50] Entenderam que eu não?
[20:50 - 20:52] Eu vou ter a URL continua, né?
[20:53 - 20:55] Então, eu vou usar o asterisco nesse sentido, tá bom?
[20:56 - 21:01] Então, Luiz, eu não sei, eu posso ter UTM na URL, então eu tenho que vir aqui pro asterisco.
[21:01 - 21:10] Se eu tivesse UTM, se eu não pôr o asterisco aqui, por exemplo, ó, e a pessoa acessou essa URL com UTM, o Maltic não iria identificar ela, porque ele teria que ser igual ao que tá aqui.
[21:10 - 21:13] Então, o asterisco é um truque, é um caractere coringa, né?
[21:13 - 21:21] Então, independente do que tenha, continuando ali a URL, se ela tiver esse comecinho aqui, tá valendo, tá entrando na minha regra.
[21:22 - 21:29] Então, ó, se a pessoa acessar 10 vezes a minha página de curso, eu vou dar 5 pontos pra ela.
[21:29 - 21:37] Só que o Maltic vai além, porque a gente tem que entender, pessoal, naquele esquema do fluxo, né, que eu sempre comento com vocês aqui, aqui do livro, né?
[21:37 - 21:41] O fluxo é o seguinte, a pessoa vai navegando, navegando, navegando, navegando.
[21:41 - 21:53] Eu posso vir aqui, ó, e colocar, ó, vamos supor que eu queira dar, vamos supor aqui, ó, eu quero dar 10 pontos pra quem acessou 10 páginas,
[21:54 - 22:00] ó lá, ó, muda os pontos caso o contato retorna a URL em um período de tempo específico.
[22:01 - 22:11] Então, vamos supor que o custódio, ele, ele, ele visitou 10 páginas, mas no intervalo de 12 horas.
[22:11 - 22:19] Então, ele acessou de manhã 10 aulas, e em menos de 12 horas, ele consumiu mais 10 aulas.
[22:20 - 22:25] Nesse caso, eu posso dar, eu vou dar mais 10 pontos pra ele, porque ele executou uma ação muito maior comigo.
[22:26 - 22:27] Pegaram essa parte aqui, pessoal?
[22:28 - 22:31] Então, eu consigo ir um pouquinho além de um simples page hit.
[22:32 - 22:40] Eu tô verificando quantas vezes ele interagiu com o meu conteúdo, e qual intervalo de tempo aconteceu essa interação aí.
[22:41 - 22:42] Entendeu essa parte aqui, pessoal?
[22:44 - 22:48] De quantidade e o tempo entre as interações.
[22:50 - 22:54] E aqui, ó, eu posso vir aqui, ó lá, mudar os pontos do contato,
[22:54 - 22:58] caso ele retorne a uma URL, num tempo específico, em horas também.
[22:59 - 23:01] Então, eu vou pôr dias aqui, ó.
[23:03 - 23:11] Então, vamos supor que eu venha, aí ele tira lá em cima, né, o de cima, porque ele passa a valência de baixo aqui, né.
[23:11 - 23:14] Então, eu vou fazer o seguinte, eu vou dar 10 pontos pro custódio,
[23:14 - 23:24] se ele assistir 10 aulas, mas no intervalo aí, de um dia, entre uma levada de aulas e outra levada de aulas.
[23:25 - 23:27] Então, depende também de como é que você quer.
[23:27 - 23:32] Isso aqui é muito legal pra quem trabalha com e-commerce, pra você saber como que a pessoa tá acessando o seu e-commerce,
[23:32 - 23:34] a frequência que ela acessa o seu e-commerce, né.
[23:35 - 23:44] E aqui eu também tenho, pessoal, o tracking do Maltic, ele tem uma, um, o tracking do Maltic tenta, né, fazer o seguinte.
[23:45 - 23:48] É que nem sempre dá por causa da pessoa, às vezes ela sai muito errado da página.
[23:48 - 23:52] Quando o tracking do Maltic é carregado, ele starta um timer ali.
[23:52 - 23:53] Pra quê?
[23:53 - 23:58] Ele vai tentar registrar quanto tempo você ficou na página.
[23:59 - 24:00] Então, imagina que o custódio falasse,
[24:00 - 24:05] Luiz, eu quero saber, eu vou dar um ponto a mais aqui, ó, vou dar um ponto.
[24:06 - 24:13] Pra quem acessou, um pão aluno que acessou aqui e ficou pelo menos, pelo menos, meia hora na aula.
[24:14 - 24:17] Então, não adianta eu acessar só a página.
[24:17 - 24:21] Eu tenho que acessar a página e ficar meia hora nela.
[24:22 - 24:25] Se eu ficar meia hora nela, o custódio dá um ponto pra mim.
[24:26 - 24:30] Então, tudo isso aí, pessoal, serve pra que você classifique o contato, né.
[24:30 - 24:34] Então, a pessoa tá ali navegando no seu site, tá consumindo seu conteúdo,
[24:34 - 24:40] ela tá ali explorando os seus itens ali, né, os seus vídeos, a sua área de membros.
[24:40 - 24:45] E você vai dar essa pontuação pra classificar, pra diferenciar um de outro.
[24:45 - 24:49] Então, eu vou ter, por exemplo, a Sara, que vai ter 100 pontos.
[24:49 - 24:51] Ou seja, a Sara interagiu muito comigo.
[24:52 - 24:56] E ela entrou no mesmo dia que entrou o custódio, que tem 20 pontos.
[24:57 - 25:01] Então, se eu for montar uma campanha, eu vou falar assim, ó, quem tá mais preparado
[25:01 - 25:06] pra receber um material, uma live ou um conteúdo especial aí,
[25:06 - 25:08] pra que eu possa fidelizar aquele aluno.
[25:09 - 25:13] A Sara, que tá super engajada, ou o custódio, tá meio devagar.
[25:14 - 25:16] A estratégia pode ser pra cada um dos dois, né.
[25:16 - 25:23] Eu posso pegar quem tá muito engajado e mandar, por exemplo, artigo pra ela, né,
[25:23 - 25:23] pra ela poder ler.
[25:24 - 25:27] E eu posso pegar o custódio que eu sei que tá menos engajado
[25:27 - 25:30] e mandar e falar, o custódio, eu vou estar ao vivo amanhã.
[25:30 - 25:31] Você tem alguma dúvida?
[25:31 - 25:37] Você quer entrar lá pra tentar fazer esse cara voltar a continuar assistir as aulas, né.
[25:37 - 25:39] Então, como que eu vou medir os dois?
[25:39 - 25:40] Pela pontuação, né.
[25:41 - 25:43] Então, pensa nisso, pessoal.
[25:43 - 25:45] A gente vai ter uma aula só sobre isso daí, né.
[25:45 - 25:47] É um assunto muito legal de conversar.
[25:47 - 25:50] O Lead Score, né, ele tem várias etapas aí que você pode trabalhar ele.
[25:51 - 25:55] Mas é legal ver que o Malti, que se preocupou com isso daqui, né,
[25:55 - 26:00] de você ter um local pra que você possa vir aqui e organizar o seu Lead Score, né.
[26:00 - 26:02] E aqui fica mais fácil pra você ter suas regras.
[26:03 - 26:07] Numa campanha, num formulário, também é legal de colocar.
[26:08 - 26:11] Só que caso você for gerenciar uma aula de que é grande,
[26:11 - 26:13] que tem muitas campanhas, muitos formulários,
[26:13 - 26:15] talvez fica mais complicado.
[26:15 - 26:18] Então, eu recomendo que vocês usem por aqui, né.
[26:18 - 26:22] Assim, caso você consiga usar aqui por padrão, melhor ainda, né.
[26:23 - 26:24] Essa questão da pontuação aqui, né.
[26:24 - 26:26] Suas campanhas ficam menores, né.
[26:27 - 26:29] Enfim, né, você vai ter um ganho ali de tempo ali, né.
[26:31 - 26:32] Mas...
[26:32 - 26:33] É importante isso aqui, tá, gente.
[26:34 - 26:35] Pegaram, pessoal, essa parte aqui, então?
[26:35 - 26:38] Essa parte aqui da pontuação?
[26:40 - 26:40] Peguei, peguei.
[26:42 - 26:43] Eu fiquei com dúvida só, Luiz,
[26:44 - 26:46] de saber, por exemplo, como que você vai identificar
[26:46 - 26:48] que a pessoa ficou os 30 minutos no vídeo.
[26:48 - 26:49] É o...
[26:49 - 26:50] É o...
[26:50 - 26:52] É, no vídeo não, né.
[26:52 - 26:54] É na página que tá o vídeo, entendeu?
[26:55 - 26:56] Nesse caso aqui, né.
[26:56 - 26:57] Ah, entendi.
[26:58 - 27:01] No vídeo, seria pelo Tag Manager.
[27:01 - 27:02] Entendeu?
[27:02 - 27:03] Seria pelo Tag Manager.
[27:05 - 27:09] Aí eu posso criar um page hit a mais aqui, por exemplo, né.
[27:09 - 27:10] E verificar ele aqui, por exemplo, né.
[27:11 - 27:12] Então, imagina assim, ó.
[27:12 - 27:13] Imagina que o meu...
[27:13 - 27:14] Vou dar um exemplo, né.
[27:14 - 27:16] O Tag Manager, ele vai mandar...
[27:16 - 27:17] Ele vai mandar aqui, ó.
[27:18 - 27:18] Video...
[27:18 - 27:24] X, Y, Z...
[27:26 - 27:28] É, 30 min.
[27:30 - 27:34] Então, isso aqui é uma coisa que a gente vai fazer no twerking avançado.
[27:35 - 27:38] Então, eu vou criar um page hit com essa URL aqui, ó.
[27:38 - 27:38] No meu mount.
[27:39 - 27:40] Não é uma URL, né, gente.
[27:40 - 27:41] Não é uma HTTP.
[27:41 - 27:44] É uma URL virtual que ele deixou fazer.
[27:44 - 27:50] Então, lá no Tag Manager, ô Thiago, eu vou criar lá uma tagzinha no Tag Manager, que
[27:50 - 27:55] a hora que a pessoa chegar em 30 minutos, ele vai chamar o tracking do Maltic e vai falar
[27:55 - 27:58] assim, ó, lança pra mim aí esse page hit aqui, ó.
[27:59 - 28:00] Então, quer dizer o quê?
[28:00 - 28:03] Quer dizer que a pessoa chegou aos 30 minutos desse vídeo específico aqui.
[28:04 - 28:06] Vamos supor que é um vídeo muito importante.
[28:06 - 28:08] Eu posso vir aqui e dar 10 pontos pra ele.
[28:08 - 28:10] Então, eu não preciso usar esse cara aqui, ó.
[28:10 - 28:11] Não preciso usar nem esse.
[28:13 - 28:13] Nem esse, entendeu?
[28:14 - 28:15] Eu posso deixar...
[28:15 - 28:17] Eu posso usar só mesmo aqui o...
[28:17 - 28:18] Esse...
[28:18 - 28:19] Esse cara aqui, ó.
[28:20 - 28:20] Então, é...
[28:20 - 28:22] Eu vou criar uma...
[28:22 - 28:24] Eu vou criar um nomezinho, um tokenzinho
[28:24 - 28:27] específico pra alguma coisa que a pessoa fez.
[28:27 - 28:30] E eu vou salvar no mesmo lugar que eu salvo os page hits, né?
[28:31 - 28:31] Então, a gente vai...
[28:31 - 28:35] A gente vai ter essa aula mais pra frente pra explicar melhor, sei lá, na parte do...
[28:35 - 28:37] Do tracking avançado, né?
[28:37 - 28:39] Mas, basicamente, é isso daqui, ó.
[28:39 - 28:40] Beleza?
[28:42 - 28:42] Beleza, Luiz?
[28:42 - 28:45] Você pode criar um page hit que não é de uma página, entendeu?
[28:46 - 28:47] É um nome que você dá.
[28:47 - 28:48] E eu venho aqui e faço assim...
[28:48 - 28:52] Beleza, quando acontecer esse page hit, esse nome que eu criei aqui,
[28:53 - 28:54] eu quero dar X pontos pro cara, né?
[28:54 - 28:58] Então, se ele assistiu o vídeo no seu site lá, eu vou identificar isso daí.
[28:59 - 29:00] Pessoal, beleza?
[29:00 - 29:03] Então, em relação aqui aos pontos,
[29:04 - 29:05] esses ações de pontos.
[29:06 - 29:10] E aí, eu tenho aqui, ó, os gatilhos, né?
[29:10 - 29:13] Que é um segundo momento da pontuação.
[29:13 - 29:17] Então, no primeiro momento, eu vou pontuar as pessoas.
[29:18 - 29:21] E falo assim, ó, Luiz, quando que é legal pontuar as pessoas?
[29:21 - 29:23] Começa o quanto antes, né?
[29:24 - 29:26] Como a pontuação mede engajamento,
[29:27 - 29:30] ah, Luiz, eu não tenho nenhuma campanha agora pra fazer com pontuação,
[29:30 - 29:33] mas, pelo menos, define uma regra de pontuação
[29:33 - 29:36] e já começo a pontuar os contatos pra quem abriu o e-mail,
[29:36 - 29:38] quem enviou o formulário, quem baixou o ativo,
[29:39 - 29:40] só pra você poder trabalhar com isso daí.
[29:40 - 29:41] E aqui, ó.
[29:42 - 29:45] O que o Mountbot, o nosso robozinho aqui, fala, né?
[29:46 - 29:47] Eu tenho medo desse robô aqui,
[29:47 - 29:49] todo mundo tem medo desse robô aqui, não tem?
[29:50 - 29:51] Ele aparece quando, custódia?
[29:51 - 29:53] Quando que aparece esse robozinho aqui, ó?
[29:53 - 29:55] Quando dá um erro no e-mail, tipo.
[29:56 - 29:57] Eu tenho medo, né?
[29:57 - 30:00] O marketing desse robô aqui foi feito errado, né?
[30:01 - 30:02] Ele era pra ser o mascotinho legal,
[30:02 - 30:04] mas todo mundo tem medo dele.
[30:05 - 30:07] Ele só aparece em hora ruim, entendeu?
[30:07 - 30:09] Tinha que ser um outro, tinha que ser um bugzinho
[30:09 - 30:12] pra ninguém associar ele com o problema, né?
[30:12 - 30:15] Não sei vocês, mas eu, eu particularmente,
[30:15 - 30:17] olho pra esse robôzinho aqui e eu penso,
[30:17 - 30:19] ixi, deu coisa errada aí, né?
[30:21 - 30:22] Aqui, ó.
[30:22 - 30:24] Criar um gatilho pra executar uma ação
[30:24 - 30:28] quando um contato atingir uma certa pontuação.
[30:29 - 30:31] Você pode ajustar a campanha,
[30:31 - 30:32] enviar pra um CRM,
[30:33 - 30:34] mandar um e-mail,
[30:34 - 30:36] você pode mudar a cor, né?
[30:36 - 30:38] Ele muda uma corzinha simples dentro do módico ali.
[30:39 - 30:41] Então, vamos criar um gatilho aqui, ó.
[30:43 - 30:47] Isso aqui, pessoal, é o Lead Score gira em torno disso, né?
[30:47 - 30:50] Eu vou definir regras que pontuam as pessoas
[30:50 - 30:53] e assim que a pessoa alcança uma pontuação específica,
[30:53 - 30:55] eu vou fazer alguma coisa com ela.
[30:56 - 30:58] Luiz, eu posso criar um segmento que filtra?
[30:58 - 30:59] Beleza.
[30:59 - 31:04] Mas aqui tem alguns pontos interessantes aqui também pra vocês, né?
[31:05 - 31:06] Então, olha só, eu vou criar aqui.
[31:06 - 31:13] Imagina que eu tô, cada aluno que acessar uma aula,
[31:13 - 31:14] eu vou dar um ponto pra ele.
[31:15 - 31:16] E aí o módico pergunta o seguinte.
[31:17 - 31:19] Número mínimo de pontos.
[31:19 - 31:20] Eu vou vir aqui, ó.
[31:20 - 31:23] Olha, quando o cara chegar a 50 pontos, por exemplo,
[31:24 - 31:25] eu vou chamar isso aqui, ó.
[31:26 - 31:29] Envia e-mail da agenda.
[31:31 - 31:34] Então, assim que a pessoa chegar a 50 pontos,
[31:35 - 31:36] eu vou mandar o e-mail pra ela.
[31:38 - 31:40] Então, custódio chegou nos 50,
[31:40 - 31:41] o módico automaticamente.
[31:42 - 31:44] Não preciso criar uma campanha pra fazer isso,
[31:44 - 31:46] não preciso criar um segmento, um broadcast pra fazer isso.
[31:47 - 31:47] Poderia.
[31:48 - 31:49] Luiz, posso fazer uma campanha?
[31:50 - 31:50] Pode.
[31:51 - 31:53] Filtro lá quem tem mais de 50 pontos.
[31:54 - 31:55] Põe na campanha e manda o e-mail.
[31:55 - 31:56] Pode fazer.
[31:56 - 31:57] Mas por aqui eu tô economizando isso daí.
[31:58 - 31:59] Tô ganhando tempo com o módico, né?
[32:01 - 32:02] E aqui ele fala o seguinte.
[32:03 - 32:07] Quem já tá nesse nível, eu faço o quê com ele?
[32:07 - 32:10] Então, o Tiago tem 78 pontos.
[32:10 - 32:12] Então, ele tem mais de 50.
[32:12 - 32:14] Eu vou mandar esse e-mail pro Tiago ou não?
[32:15 - 32:15] Entendeu não?
[32:16 - 32:17] Sim, eu quero pegar todo mundo.
[32:17 - 32:19] Até mesmo quem já tem essa pontuação.
[32:20 - 32:23] Se eu marcar não, ele passa a considerar a partir de agora.
[32:23 - 32:27] Então, quem chegar a 50 a partir de hoje, agora,
[32:28 - 32:29] vai entrar nessa regra aqui.
[32:30 - 32:31] Beleza, pessoal?
[32:31 - 32:34] Essa questão aqui de você poder engatilhar os contatos existentes
[32:34 - 32:35] que são aplicáveis.
[32:37 - 32:39] Então, essa é a questão.
[32:39 - 32:41] A cor do contato, você pode pôr uma cor no contato.
[32:42 - 32:45] Na listagem de contato, o módico muda um quadradinho ali.
[32:45 - 32:48] É bem simplesinho, mas dá pra você ver.
[32:48 - 32:51] Então, você consegue não só ver a pontuação da pessoa,
[32:51 - 32:54] mas mudar a cor dela no módico, né?
[32:54 - 32:58] Eu acho que deveria ser mais visível em outros lugares
[32:58 - 33:00] essa cor do contato aqui, né?
[33:00 - 33:04] Mas acaba aqui no uso, porque ele é bem discretinho ali, né?
[33:05 - 33:08] Mesma regra que a gente viu anteriormente, né?
[33:08 - 33:15] É bom pôr uma categoria, marcar se a pessoa está publicada ou não,
[33:15 - 33:18] e eu posso marcar uma hora pra ela começar e ela terminar.
[33:18 - 33:24] Então, vamos supor que é só mesmo aqui, ó, Luiz, nesse mês agora, nesse mês,
[33:24 - 33:28] quem tiver X pontos vai ter uma campanha especial pra eles.
[33:28 - 33:30] Mas é só nesse mês, por exemplo.
[33:30 - 33:34] Então, fica a critério de vocês colocar aqui um limite, né?
[33:34 - 33:35] Uma data limite e uma data fim.
[33:36 - 33:37] Pessoal, até aqui, beleza?
[33:38 - 33:41] Alcançou os 50 pontos, o que que eu vou fazer, né?
[33:41 - 33:43] Aí eu vou vir nessa aba aqui, ó, eventos.
[33:44 - 33:45] E aí eu tenho alguns eventos aqui, ó.
[33:46 - 33:50] Lembrando que lá na campanha, vamos supor, se eu criasse um segmento
[33:50 - 33:53] que filtrasse todo mundo que tenha mais de 50 pontos,
[33:53 - 33:56] eu vou ter uma infinidade de opções que eu posso fazer com contato.
[33:56 - 33:58] Mas eu quero economizar uma campanha.
[33:59 - 34:00] Eu quero ganhar tempo, né?
[34:00 - 34:03] Eu quero organizar o meu lead score todinho aqui.
[34:03 - 34:04] Então, o que que eu vou deixar eu fazer?
[34:05 - 34:05] Olha só.
[34:06 - 34:08] O Luiz chegou em 50 pontos.
[34:09 - 34:13] Eu posso mudar uma tag, eu posso colocar ou tirar uma tag nele.
[34:14 - 34:17] Eu posso colocar ou tirar ele do segmento.
[34:18 - 34:21] Eu posso mandar um e-mail pra um usuário, né?
[34:21 - 34:23] Ou seja, um membro da minha equipe.
[34:23 - 34:26] Eu posso enviar um e-mail pro próprio contato.
[34:27 - 34:30] Eu posso mandar ele lá pra uma integração, pra um CRM.
[34:31 - 34:33] Ou eu posso colocar ele numa campanha direto.
[34:34 - 34:36] Pegaram aqui, pessoal, essas ações aqui?
[34:36 - 34:38] Parecidos com o formulário, né?
[34:38 - 34:39] O formulário que a gente viu lá, né?
[34:39 - 34:41] Então, se eu vier aqui, por exemplo, ó.
[34:42 - 34:44] Eu vou clicar aqui no alterar tags.
[34:45 - 34:48] Então, eu vou criar uma tag chamada
[34:48 - 34:51] Chegou 50 pontos.
[34:54 - 34:56] Então, eu vou pôr só a tag 50 pontos nele, né?
[34:56 - 34:57] Aperta aí, enter.
[34:59 - 35:02] Então, assim que o Luiz chegar a 50 pontos,
[35:02 - 35:04] eu vou marcar uma tag nele.
[35:06 - 35:07] Pessoal, por que que eu faria isso?
[35:08 - 35:09] Alguém consegue imaginar um cenário?
[35:10 - 35:10] Tem um cenário aí.
[35:10 - 35:12] Vamos ver se vocês estão bom de lógica.
[35:13 - 35:15] Por que que eu posso marcar 50 pontos no contato?
[35:18 - 35:19] Alguém consegue imaginar uma situação aí?
[35:23 - 35:25] Porque eu posso tirar ponto também, não posso?
[35:27 - 35:28] Então, eu só estou marcando que
[35:28 - 35:30] hoje eu vou olhar para o custódio
[35:30 - 35:32] e o custódio está com 10 pontos.
[35:33 - 35:36] Mas eu vou ver lá que o custódio, um dia,
[35:36 - 35:39] ele chegou a 50, porque eu marquei uma tag nisso.
[35:40 - 35:44] O custódio, um dia, ter 50 e hoje ter 10,
[35:44 - 35:46] quer dizer o que sobre o custódio?
[35:49 - 35:50] Que ele está desengajando.
[35:52 - 35:55] Então, tem muita gente que gosta de criar ações de ponto
[35:55 - 35:58] para marcar, olha, chegou a 10, chegou a 20,
[35:58 - 36:01] chegou a 30, chegou a 50, chegou a 100.
[36:02 - 36:02] Por quê?
[36:02 - 36:05] Porque a ideia do lead score é ele flutuar.
[36:06 - 36:08] Então, enquanto interage, aumenta,
[36:08 - 36:10] enquanto não interage, diminui, né?
[36:10 - 36:12] Para eu poder saber ali a quentura do contato.
[36:12 - 36:15] Então, eu fiz um webinar,
[36:16 - 36:17] mandei e-mail para o custódio,
[36:18 - 36:20] mandei três e-mails para o custódio,
[36:20 - 36:22] ele não abriu nenhum desses três e-mails,
[36:23 - 36:24] eu vou tirar um ponto dele.
[36:25 - 36:26] Quer dizer o quê?
[36:26 - 36:27] Quer dizer que eu fiz um webinar,
[36:28 - 36:30] convoquei ele e ele não compareceu.
[36:30 - 36:31] Então, eu vou tirar um ponto dele.
[36:31 - 36:34] Então, o custódio vai estar com 49 pontos agora.
[36:35 - 36:37] Passou um mês, eu lancei um e-book,
[36:37 - 36:38] o custódio não baixou.
[36:38 - 36:40] Eu fiz mais cinco webinars,
[36:40 - 36:41] não participou de nenhum.
[36:42 - 36:44] Ou seja, tirei mais 10 pontos do custódio.
[36:44 - 36:45] Então, agora está com 40 pontos.
[36:46 - 36:47] Eu posso vir aqui e falar assim,
[36:47 - 36:51] eu posso criar um segmento de desengajados.
[36:51 - 36:54] Olha aí, eu já falo na aula para vocês de score.
[36:55 - 36:55] Que é o quê?
[36:55 - 36:57] Aquele cara que ele subiu,
[36:57 - 37:00] chegou a uma pontuação e agora ele está indo embora.
[37:00 - 37:04] Você está perdendo ali o time do contato.
[37:04 - 37:07] Perdendo ali a onda dele, está descendo.
[37:08 - 37:11] Então, esse cara precisa de uma campanha
[37:11 - 37:14] para que ele volte a ter os 50 pontos dele de novo.
[37:15 - 37:16] Ele volte a engajar de novo.
[37:17 - 37:19] Então, é uma maneira pessoal que você tem
[37:19 - 37:22] de continuamente medir a sua base.
[37:23 - 37:24] O que eu falei para vocês,
[37:24 - 37:26] nem sempre as suas ações de marketing
[37:26 - 37:27] vão ser de comunicação.
[37:28 - 37:29] Você também vai usar o Maltic
[37:29 - 37:31] para poder medir as pessoas.
[37:32 - 37:34] Então, nossa, olha, tudo que eu faço aqui,
[37:34 - 37:35] o Tiago sempre aparece.
[37:35 - 37:36] O Tiago é um contato
[37:36 - 37:38] que ele está comigo desde sempre, né, Tiago?
[37:38 - 37:39] Não tem uma live que eu faço
[37:39 - 37:40] que o Tiago não está.
[37:40 - 37:42] Então, ele é um cara que ele só ia estar crescendo.
[37:43 - 37:45] O Tiago está com 100 pontos facilmente, entendeu?
[37:45 - 37:47] Porque ele é um cara que interessa.
[37:47 - 37:48] Interessa mesmo pelo Maltic.
[37:49 - 37:50] Só que você vai ter alguns contatos
[37:50 - 37:53] que você viu que participou, participou, participou.
[37:53 - 37:54] Do nada, ele sumiu.
[37:55 - 37:58] Talvez ele não interessa mais pelo Maltic.
[37:58 - 38:00] Talvez ele não interessa mais pela PowerTik.
[38:01 - 38:01] Enfim.
[38:02 - 38:04] Mas como que eu vou medir isso?
[38:04 - 38:05] Como que eu vou saber disso?
[38:06 - 38:07] É pela pontuação.
[38:07 - 38:10] Então, enquanto o Tiago estava lá acompanhando eu,
[38:10 - 38:13] ele tinha 50 pontos, 70 pontos, 100 pontos.
[38:13 - 38:17] Eu tinha ali um segmento que filtrava os meus top leads,
[38:17 - 38:20] por exemplo, só quem tinha mais de 50 pontos.
[38:21 - 38:23] Só que o Tiago parou de me seguir,
[38:23 - 38:24] parou de acompanhar,
[38:24 - 38:25] ele começou a perder ponto,
[38:26 - 38:27] ele saiu desse segmento aí, né?
[38:27 - 38:30] Saiu desse segmento dos top leads ali.
[38:31 - 38:32] Então, pessoal, é uma questão
[38:32 - 38:35] de você pensar no lead score,
[38:35 - 38:38] pensar nessas opções do Maltic aqui, né?
[38:39 - 38:40] E aplicar, né?
[38:40 - 38:41] Aplicar a sua estratégia.
[38:42 - 38:44] Geralmente, você vai usar isso aqui para medir.
[38:45 - 38:46] Então, imagina que o custódio falasse assim,
[38:46 - 38:50] ó, Luiz, assim que o contato chegar a 100 pontos,
[38:51 - 38:54] eu quero mandar um e-mail aqui para um atendente,
[38:54 - 38:55] eu vou mandar um e-mail para a Sara,
[38:55 - 38:57] que fala, Sara, pega o zap aí, ó,
[38:57 - 39:00] manda um oi para esse cara aqui e fala assim,
[39:00 - 39:03] olha, obrigado aí pela...
[39:03 - 39:04] por todo esse engajamento,
[39:04 - 39:06] seu com a partícula, o Luiz aqui, o Rodrigo,
[39:06 - 39:08] estão super felizes com isso daí, né?
[39:08 - 39:08] Não sei o que lá.
[39:09 - 39:10] Se você quiser marcar uma reunião,
[39:10 - 39:14] bater um papo aqui de uns 15, 20 minutos com a gente,
[39:14 - 39:17] está aqui o horário para você poder agendar um horário,
[39:18 - 39:20] é uma tensão a mais que você dá para um cara
[39:20 - 39:22] que está seguindo você, né?
[39:23 - 39:25] Então, assim, é uma coisa legal de se fazer.
[39:25 - 39:28] Eu, particularmente, acho interessante isso daí,
[39:28 - 39:30] ainda mais quem trabalha como influenciador
[39:30 - 39:32] ou, né, ou assim, médico, né?
[39:32 - 39:33] Ou alguém, imagina,
[39:34 - 39:36] toda vez que a pessoa marcar uma consulta com você,
[39:36 - 39:38] você dá 10, dá um ponto para ela.
[39:38 - 39:41] Quem tem 15 pontos marcou 15 consultos com você.
[39:42 - 39:44] Então, é um cara que ele só vai em você mesmo, né?
[39:44 - 39:46] O cara pega...
[39:46 - 39:48] Em custódia, o cara pega uma gripe por ano.
[39:48 - 39:50] Você olhou lá, o cara tem 15 pontos,
[39:50 - 39:52] então, faz 15 anos que esse cara está com você.
[39:53 - 39:54] Ele é o cara para você falar assim,
[39:54 - 39:55] olha, a partir de hoje,
[39:56 - 39:59] você pode informar aqui para a minha secretária,
[39:59 - 40:00] aqui para a minha atendente,
[40:00 - 40:01] para a pessoa que atende aqui,
[40:01 - 40:04] que você é uma pessoa preferencial, né?
[40:04 - 40:06] Para ela poder agilizar ali o seu atendimento.
[40:07 - 40:08] Aqui no interior tem muito disso, né?
[40:08 - 40:09] Eu vou no médico,
[40:09 - 40:11] eu vou nele desde quando eu nasci.
[40:12 - 40:14] E quando eu marco consulta nele,
[40:14 - 40:15] eu não espero mais do que um dia.
[40:16 - 40:18] Ele me atende rapidamente, assim, sabe?
[40:18 - 40:19] Então, assim,
[40:19 - 40:21] se você ligar lá, ele vai falar,
[40:21 - 40:23] nossa, só tem para semana que vem.
[40:23 - 40:24] É a maneira que ele tem.
[40:24 - 40:26] O CRM dele é esse, né?
[40:26 - 40:27] Assim, vamos dizer, né?
[40:27 - 40:29] Ele pega quem já está há muito tempo com ele
[40:29 - 40:30] e dá um agrado ali, né?
[40:30 - 40:31] Fala, Luiz,
[40:31 - 40:32] desde que você nasceu,
[40:32 - 40:34] você está vindo atender comigo aqui?
[40:34 - 40:35] Não vou fazer você esperar.
[40:36 - 40:37] Você é um cara que está comigo desde sempre,
[40:38 - 40:39] gastando dinheiro com ele.
[40:39 - 40:41] Está há 36 anos gastando dinheiro com ele, hein, Kustod?
[40:42 - 40:42] Aí sim, hein?
[40:43 - 40:45] Esse é um lifetime ótimo aí, né?
[40:46 - 40:46] Mas, assim,
[40:47 - 40:48] é questão, pessoal,
[40:48 - 40:49] de vocês acompanharem isso, né?
[40:49 - 40:50] O Lead Score serve para isso
[40:50 - 40:52] e o Mautico tem aqui as ferramentas
[40:52 - 40:56] para que você possa dar pontuação
[40:56 - 40:59] e executar eventos aqui globais, né?
[40:59 - 41:01] Num lugar organizado
[41:01 - 41:05] para quem alcançar estágios da pontuação.
[41:05 - 41:07] Esse aqui de marcar o checkpoint,
[41:07 - 41:09] eu acho que é fundamental
[41:09 - 41:11] todo o Mautico que tem pontuação
[41:11 - 41:11] tinha que ter.
[41:13 - 41:14] Principalmente, você tira ponto contato.
[41:15 - 41:16] Então, você vai marcando os picos dele, né?
[41:17 - 41:19] Um dia, o Martin teve 50.
[41:19 - 41:20] Hoje, o Martin tem 10.
[41:21 - 41:21] Então, eu vou falar,
[41:22 - 41:23] eu vou montar um webinar aqui,
[41:23 - 41:24] eu vou escolher qual público.
[41:25 - 41:26] Ah, eu quero montar um webinar
[41:26 - 41:28] para os desengajados.
[41:28 - 41:30] Ou seja, o caso do Martin.
[41:30 - 41:31] O Martin um dia teve 50 pontos,
[41:32 - 41:32] hoje ele tem 10.
[41:32 - 41:35] Então, ele está parando de me seguir.
[41:35 - 41:36] É esse cara que eu vou convidar.
[41:37 - 41:38] É esse cara que eu vou dar um cupom para ele.
[41:39 - 41:41] É esse cara que eu vou anunciar o curso para ele.
[41:41 - 41:42] Vou dar um desconto para ele, por exemplo.
[41:43 - 41:45] Então, é questão de você conhecer melhor a base
[41:45 - 41:47] e conseguir atingir a base ali.
[41:49 - 41:50] Pega a Rose, por exemplo.
[41:50 - 41:50] A Rose fala assim,
[41:50 - 41:51] Ah, Luiz,
[41:51 - 41:54] a pessoa que eu estou sempre fazendo live,
[41:54 - 41:56] sempre põe no artigo,
[41:56 - 41:58] as pessoas vão consumindo,
[41:58 - 41:59] vão aumentando a pontuação.
[42:00 - 42:01] Mas se eu mandar um e-mail para ela,
[42:01 - 42:03] eu vou tirar um ponto também.
[42:03 - 42:04] Então, assim,
[42:05 - 42:08] ela viu que um dia eu tive 50 pontos,
[42:08 - 42:09] hoje eu tive 10 pontos,
[42:10 - 42:11] quer dizer o que para ela?
[42:11 - 42:13] O Luiz sumiu, né?
[42:13 - 42:15] E aí ela pode bolar um e-mail.
[42:15 - 42:16] O Luiz sumiu por quê?
[42:17 - 42:20] O Luiz sumiu porque ele esqueceu de mim,
[42:20 - 42:22] mas ele precisa de mim ainda?
[42:22 - 42:24] Ou o Luiz sumiu porque ele conseguiu resolver
[42:24 - 42:26] o problema de ansiedade dele, né?
[42:26 - 42:29] É questão de mandar um e-mail e perguntar, né?
[42:29 - 42:29] Falar assim,
[42:29 - 42:30] Oi, Luiz, como é que está?
[42:30 - 42:33] Olha, há um tempo atrás você me seguiu aqui,
[42:33 - 42:36] você baixou meu e-book sobre ansiedade.
[42:36 - 42:38] Eu quero saber como é que você está, né?
[42:38 - 42:40] Se você conseguiu aí,
[42:40 - 42:41] ou se você precisa de ajuda ainda.
[42:41 - 42:43] A gente pode marcar aqui um horário,
[42:44 - 42:46] dá lá um ativo para o cara, né?
[42:46 - 42:47] E eu consegui.
[42:47 - 42:48] Se o cara clicar naquele ativo,
[42:48 - 42:50] quer dizer, ele vai para uma página, não sei.
[42:51 - 42:51] A ideia é só ver,
[42:52 - 42:53] só para ele escolher ali a opção
[42:53 - 42:56] que você quer que ele escolha, né?
[42:56 - 42:58] Então, nisso aqui, né?
[42:58 - 43:00] Um dia o Luiz teve 100 pontos,
[43:00 - 43:01] hoje o Luiz tem 10 pontos.
[43:02 - 43:04] Nossa, o Luiz, ele praticamente sumiu da minha base.
[43:04 - 43:06] Eu vou fazer o quê com esses contatos aí, né?
[43:07 - 43:10] Você já deve ter ouvido falar em reaquecer base, né?
[43:10 - 43:12] resgatar contato.
[43:13 - 43:15] Essa aqui é uma ótima oportunidade
[43:15 - 43:16] que tem de fazer isso.
[43:17 - 43:19] Pessoal, alguém tem alguma dúvida aí
[43:19 - 43:21] em relação à pontuação aqui,
[43:21 - 43:24] ao que fazer quando a pessoa alcança
[43:24 - 43:26] uma certa quantidade de pontos?
[43:28 - 43:29] Algum comentário?
[43:31 - 43:34] Ô Luiz, isso daí seria uma espécie de gamificação,
[43:34 - 43:35] a gente poderia chamar assim?
[43:35 - 43:36] Pode ser.
[43:37 - 43:40] A gamificação, Tiago, é justamente isso, né?
[43:40 - 43:43] Você dá para a pessoa algo
[43:43 - 43:46] porque ela cumpriu uma etapa, por exemplo.
[43:47 - 43:48] Então, vamos para o videogame, né?
[43:48 - 43:49] Que é onde surgiu isso daí, né?
[43:49 - 43:52] Você passou a fase, você ganha lá o ponto,
[43:52 - 43:53] ganha um coraçãozinho, entendeu?
[43:53 - 43:57] É basicamente a mesma ideia da pontuação.
[43:58 - 43:59] Acontece que na gamificação,
[43:59 - 44:00] você não tira do cara o bad dele.
[44:01 - 44:02] Na pontuação, posso tirar.
[44:03 - 44:03] Entendeu ou não?
[44:04 - 44:06] Então, assim, diferencia nisso, né?
[44:09 - 44:09] Entendi, entendi.
[44:11 - 44:13] Vamos supor assim, a Rose poderia
[44:13 - 44:18] montar, por exemplo, assim, uma área de membros
[44:18 - 44:21] para que as pessoas que baixaram o e-book,
[44:21 - 44:24] compraram o e-book dela, possam acessar.
[44:25 - 44:27] E lá ela vai falar que o Tiago
[44:27 - 44:30] tenha um selo que ele é membro,
[44:31 - 44:32] um outro selo que ele é membro pago.
[44:33 - 44:35] E assim que o Tiago fala assim,
[44:35 - 44:37] olha, Rose, obrigado aí, ó, consegui,
[44:37 - 44:39] sarei aqui, estou mais tranquilo agora.
[44:39 - 44:41] Ela pode marcar um selo no Tiago
[44:41 - 44:43] de venceu, por exemplo.
[44:43 - 44:43] Entendeu ou não?
[44:43 - 44:45] Essa que é a gamificação, vamos dizer assim, né?
[44:46 - 44:48] Então, naquele mundinho ali,
[44:48 - 44:50] você vai ter o seu status, né?
[44:51 - 44:52] O pessoal usa muito gamificação
[44:52 - 44:53] para fazer isso também, entendeu?
[44:54 - 44:58] Então, quem participa de fórum, por exemplo,
[44:58 - 44:59] o fórum sempre tem lá, né,
[44:59 - 45:02] o moderador, o cara que é um cara
[45:02 - 45:03] que responde muito rápido,
[45:03 - 45:05] um monte de bad jeans que ele te dá
[45:05 - 45:07] para dizer que você é um membro ativo
[45:07 - 45:08] na comunidade, entendeu?
[45:09 - 45:10] Usa-se muito esse conceito aí, né?
[45:10 - 45:11] Na pontuação, Tiago,
[45:11 - 45:15] a pontuação é mais terrível nesse sentido, né?
[45:15 - 45:17] Você fez, você ganha, você não fez, você perde.
[45:18 - 45:18] Entendeu ou não?
[45:18 - 45:21] A gamificação, geralmente, você não perde ela, né?
[45:24 - 45:25] Pessoal, alguma dúvida?
[45:25 - 45:26] Mais alguma dúvida?
[45:30 - 45:31] Tô achando que vocês estão ficando muito bom
[45:31 - 45:32] no Maltic já, hein?
[45:35 - 45:36] Ah, pá, eu tô usando tudo.
[45:38 - 45:39] Sério.
[45:39 - 45:42] Essa parte do lead score é legal, cara,
[45:42 - 45:43] assim, para aplicar, né?
[45:43 - 45:46] Tem diversas funções aí, né?
[45:47 - 45:48] Eu tô usando tudo assim,
[45:48 - 45:50] conforme eu tô assistindo a aula,
[45:50 - 45:51] eu tô criando, tô fazendo,
[45:51 - 45:53] tô deixando aqui já organizado, entendeu?
[45:54 - 45:56] Inclusive, a CMS eu consegui lá usar direitinho,
[45:56 - 45:56] tudo certinho,
[45:56 - 45:57] usei uma estratégia de botões
[45:57 - 45:58] para poder fazer,
[45:59 - 46:00] eu tô até morto, se não quiser,
[46:01 - 46:04] para poder conseguir perguntar com você
[46:04 - 46:06] no grupo do link, né,
[46:06 - 46:07] que tava ficando grande, não foi?
[46:07 - 46:08] Isso.
[46:08 - 46:09] Só cortando rapidamente,
[46:09 - 46:10] eu consegui resolver com botões
[46:10 - 46:11] dentro do WhatsApp.
[46:11 - 46:12] Ali, Carlos,
[46:12 - 46:13] vou adiantar para você aqui,
[46:14 - 46:15] porque é uma aula do curso,
[46:16 - 46:17] mas eu vou mostrar isso aí,
[46:17 - 46:18] mas só para...
[46:18 - 46:20] Vou cantar a bola.
[46:20 - 46:21] Sabe aquele campinho
[46:21 - 46:23] que você escreve ali a mensagem?
[46:24 - 46:25] Sim.
[46:25 - 46:26] O Maltic,
[46:26 - 46:28] ele permite que você monte um JSON ali.
[46:30 - 46:30] Muito bom.
[46:31 - 46:31] Muito bom.
[46:31 - 46:32] Vamos saber isso.
[46:32 - 46:33] Entendeu, né?
[46:33 - 46:33] Então,
[46:33 - 46:35] ao invés de você montar um texto,
[46:35 - 46:36] Olá, Luiz, tudo bem?
[46:37 - 46:39] E clique aqui para marcar um horário,
[46:40 - 46:40] esse é um texto,
[46:41 - 46:45] você poderia montar um JSON ali, né,
[46:45 - 46:47] que seria o começo do texto,
[46:47 - 46:48] por exemplo, né, assim,
[46:48 - 46:50] Olá, Luiz, tudo bem?
[46:50 - 46:52] Aí você põe, por exemplo,
[46:52 - 46:54] hashtag 1,
[46:55 - 46:56] aí você põe embaixo,
[46:56 - 46:57] cria o campo JSON, né,
[46:57 - 46:59] link 1 e põe esse link aí.
[47:00 - 47:01] Então, quando ele chegar no N2N,
[47:01 - 47:03] ele chega estruturado no N2N.
[47:03 - 47:04] Parabéns, entendi.
[47:04 - 47:06] E aí no N2N você monta,
[47:06 - 47:08] como se fosse máscara, assim,
[47:08 - 47:08] de campo, sabe?
[47:09 - 47:10] Não, entendi, entendi.
[47:10 - 47:11] Pela forma que eu fiz,
[47:11 - 47:12] eu mesmo ficou tranquilo,
[47:12 - 47:12] resolveu,
[47:12 - 47:13] está chegando de boa,
[47:13 - 47:14] enfim,
[47:14 - 47:15] mas não entendi,
[47:16 - 47:16] melhor ainda, sim.
[47:17 - 47:19] É, porque daí você já ganha um,
[47:19 - 47:20] você já manda para ele
[47:20 - 47:21] já formatadinho,
[47:21 - 47:22] vamos dizer assim, né,
[47:22 - 47:23] os dados ali, né,
[47:23 - 47:24] estruturados certinho,
[47:25 - 47:28] e o link vai como um campo JSON
[47:28 - 47:28] para você,
[47:29 - 47:30] já vai um linkão grandão,
[47:30 - 47:30] mesmo, assim, sabe?
[47:31 - 47:33] Aí lá você concatena, né,
[47:33 - 47:34] lá você monta a mensagem,
[47:34 - 47:34] sabe?
[47:35 - 47:36] Na hora eu vou mostrar
[47:36 - 47:36] como é que faz isso aí.
[47:37 - 47:38] Esse é o truque.
[47:42 - 47:42] Pessoal,
[47:42 - 47:43] alguém tem mais alguma,
[47:44 - 47:44] algum comentário aí?
[47:45 - 47:46] Dá vontade aí.
[47:48 - 47:48] Hoje a gente conseguiu
[47:48 - 47:50] cumprir o horário certinho,
[47:50 - 47:51] hein, milagrosamente.
[47:51 - 47:53] Tem uma pergunta aqui,
[47:54 - 47:54] no ponto de ação,
[47:54 - 47:56] eu vi que você pode ver
[47:56 - 47:57] o URL que ele abriu,
[47:58 - 48:00] mas no e-mail,
[48:00 - 48:01] se ele faz um clique no e-mail,
[48:02 - 48:02] tem uma pontuação
[48:02 - 48:03] do e-mail também?
[48:05 - 48:06] Para clique ali não tem,
[48:06 - 48:08] ali é só no e-mail mesmo.
[48:09 - 48:09] Deveria ter, né,
[48:09 - 48:11] já que ele tem abertura, né?
[48:11 - 48:12] Um clique, né?
[48:13 - 48:13] Mas assim,
[48:13 - 48:14] ali teoricamente,
[48:14 - 48:16] se ele foi para o URL,
[48:16 - 48:17] ali ele é mais global, né?
[48:18 - 48:18] Então vamos supor,
[48:18 - 48:19] para ele tanto faz,
[48:19 - 48:20] se clicou no e-mail
[48:20 - 48:20] e foi para home,
[48:21 - 48:22] ou se foi direto para home,
[48:23 - 48:23] ele só vai pegar
[48:23 - 48:24] que você foi para home, né?
[48:25 - 48:26] Aí nesse caso mais específico,
[48:26 - 48:28] aí teria que ser da campanha mesmo, né?
[48:28 - 48:29] Na campanha,
[48:29 - 48:30] dá pontuação para ele,
[48:30 - 48:31] se ele clicou naquele link ali.
[48:32 - 48:33] Ou você coloca o link
[48:33 - 48:34] como um ativo,
[48:34 - 48:36] cria um ativo para aquele link,
[48:36 - 48:37] e aí você controla ali
[48:37 - 48:38] o download daquele ativo,
[48:38 - 48:38] entendeu?
[48:39 - 48:40] Seria uma maneira
[48:40 - 48:40] de dar um,
[48:40 - 48:43] de dar um bypass aí, né?
[48:44 - 48:45] Nessa falta ali
[48:45 - 48:47] do clique do link, né?
[48:47 - 48:48] É certo.
[48:50 - 48:51] Pessoal, beleza,
[48:51 - 48:52] então eu vou subir a aula,
[48:52 - 48:54] hoje eu acho que eu converte menos,
[48:54 - 48:55] hoje as aulas tem menos de uma hora,
[48:56 - 48:57] então ontem consegui subir
[48:57 - 48:58] as aulas de ontem,
[48:58 - 48:59] estão lá no ar já,
[49:00 - 49:00] tá bom?
[49:01 - 49:02] E amanhã a gente está aqui.
[49:04 - 49:04] Beleza.
[49:05 - 49:06] Beleza?
[49:07 - 49:08] Pessoal, qualquer dúvida,
[49:08 - 49:09] aí amanhã cedinho,
[49:09 - 49:10] tá às oito,
[49:10 - 49:11] eu vou mandar para vocês certinho
[49:11 - 49:12] ali o link no grupo também,
[49:13 - 49:15] fazer essa reunião aí
[49:15 - 49:17] com o nosso amigo ali,
[49:17 - 49:18] só para poder tratar ali
[49:18 - 49:21] dos bounces do CES,
[49:21 - 49:22] é sobre N2N, né?
[49:22 - 49:23] Não tem a ver com o Maltic,
[49:24 - 49:25] mas pelo menos
[49:25 - 49:26] quem quiser aprender
[49:26 - 49:26] um pouquinho mais,
[49:27 - 49:27] eu vou pôr depois
[49:27 - 49:28] essa aula lá no curso também,
[49:29 - 49:31] para poder mostrar ali
[49:31 - 49:32] como é que a gente processa
[49:32 - 49:33] as informações
[49:33 - 49:34] que vêm do CES.
[49:34 - 49:35] Tem uns truques ali,
[49:35 - 49:36] bem simpleszinho,
[49:36 - 49:37] mas tem uns truquezinhos ali.
[49:38 - 49:38] Então,
[49:38 - 49:39] quem conseguir assistir,
[49:39 - 49:39] beleza,
[49:39 - 49:40] quem não conseguir assistir,
[49:40 - 49:41] fica tranquilo que eu vou subir
[49:41 - 49:41] o vídeo, tá?
[49:42 - 49:43] E eu encaminho no grupo
[49:43 - 49:43] para vocês ali.
[49:45 - 49:46] Eu estou precisando aprender
[49:46 - 49:47] a mexer no N2N,
[49:47 - 49:48] estou aprendendo as coisas
[49:48 - 49:50] para poder puxar no Facebook
[49:50 - 49:52] e aí quero fazer um tratamento
[49:52 - 49:52] e não sei como fazer.
[49:55 - 49:56] Tem o curso gravado lá,
[49:56 - 49:58] tem 22 horas de aula
[49:58 - 49:59] gravada lá do ano passado.
[50:00 - 50:01] Ele está em dia,
[50:01 - 50:02] a gente vai gravar de novo,
[50:02 - 50:03] mas aqui ele está em dia.
[50:04 - 50:04] Então,
[50:04 - 50:05] você pode...
[50:05 - 50:05] Espera aí,
[50:06 - 50:06] deixa eu ver qual é.
[50:07 - 50:08] Você vai acessar
[50:08 - 50:09] o link universidade
[50:09 - 50:10] e vai ter todos os cursos.
[50:11 - 50:12] Aí você vai ver
[50:12 - 50:13] vários cursos
[50:13 - 50:13] do N2N ali.
[50:13 - 50:14] N2N com Hotmart,
[50:15 - 50:16] N2N com...
[50:16 - 50:18] Tem o Introdução
[50:18 - 50:18] ao N2N também,
[50:18 - 50:20] que é um curso básico ali dele.
[50:21 - 50:23] E vai ter o N2N
[50:23 - 50:24] que é o que a gente gravou
[50:24 - 50:25] em outubro de 2022.
[50:26 - 50:27] E isso aí é gigantão.
[50:28 - 50:28] Ah,
[50:29 - 50:29] esse aqui, né?
[50:29 - 50:31] Que está junto com o Malky, né?
[50:31 - 50:31] Isso,
[50:31 - 50:32] isso.
[50:33 - 50:33] Bom,
[50:33 - 50:34] que beleza.
[50:35 - 50:35] Dá uma olhada nele.
[50:36 - 50:37] Pessoal,
[50:37 - 50:38] fica assim então.
[50:38 - 50:39] A gente vai conversando por lá, hein?
[50:39 - 50:39] Oi.
[50:40 - 50:41] Com relação à questão
[50:41 - 50:43] do que você comentou,
[50:43 - 50:46] você já está mexendo aí no...
[50:46 - 50:47] Para disponibilizar os comentários,
[50:48 - 50:49] as dúvidas embaixo da aula.
[50:49 - 50:49] Você tem ideia
[50:49 - 50:51] de quanto vai estar disponível ou não?
[50:51 - 50:52] Ainda não,
[50:52 - 50:53] porque eu estou mexendo nele
[50:53 - 50:54] e estou mexendo
[50:54 - 50:55] na sala de link também.
[50:55 - 50:55] Então,
[50:57 - 50:58] não estou com o meu horário
[50:58 - 50:58] muito apertado,
[50:58 - 50:59] mas eu acho que nessa semana,
[50:59 - 51:00] semana que vem,
[51:00 - 51:01] eu já disponibilizo.
[51:02 - 51:02] Então,
[51:03 - 51:03] beleza, então.
[51:03 - 51:03] Beleza.
[51:05 - 51:05] Valeu, Luiz.
[51:05 - 51:08] Mas pode publicar no fórum.
[51:08 - 51:09] Se quiser publicar no fórum
[51:09 - 51:10] e pôr o link no grupo,
[51:10 - 51:11] pode pôr também.
[51:11 - 51:12] Fica à vontade aí.
[51:12 - 51:13] Ah, beleza.
[51:13 - 51:15] A ideia é usar os dois aí.
[51:15 - 51:15] Vamos usar os dois.
[51:16 - 51:17] Por N2N, pessoal,
[51:17 - 51:18] eu vou criar um grupo
[51:18 - 51:20] só de N2N,
[51:20 - 51:22] que é a Universidade N2N.
[51:22 - 51:22] Então,
[51:23 - 51:23] para quem quiser
[51:23 - 51:24] só falar de N2N,
[51:25 - 51:25] para não misturar
[51:25 - 51:26] a turma do Malt
[51:26 - 51:27] com a turma do N2N, né?
[51:27 - 51:28] Depois eu vou abrir mais
[51:28 - 51:29] a do N2N.
[51:29 - 51:30] E aí,
[51:30 - 51:32] fica melhor o assunto lá, né?
[51:32 - 51:33] A gente vai fazer esse curso
[51:33 - 51:34] depois que acabar esse daqui.
[51:35 - 51:36] Mas eu já vou montando
[51:36 - 51:37] já o grupo ali,
[51:37 - 51:37] tá bom?
[51:37 - 51:38] Então,
[51:38 - 51:38] todo mundo que é aluno
[51:38 - 51:39] do Universidade de Malt
[51:39 - 51:41] que automaticamente
[51:41 - 51:41] está também no curso
[51:41 - 51:42] do N2N.
[51:43 - 51:43] Tá bom?
[51:45 - 51:46] Qualquer dúvida,
[51:46 - 51:47] chama lá.
[51:49 - 51:50] Valeu, Luiz.
[51:50 - 51:50] Valeu.
[51:50 - 51:51] Obrigado, hein?
[51:51 - 51:51] Um abraço.
[51:51 - 51:52] Valeu, Luiz.
[51:52 - 51:52] Até amanhã.
[51:53 - 51:53] Tchau, tchau.
[51:53 - 51:54] Tchau, tchau.

---

## 📄 Transcrição Integral Contínua

Aquela mesma coisa de sempre, tá? Tem dúvida? Só perguntar, tá, gente? Vocês estão vendo minha tela aí? Tudo certinho, estamos ouvindo bem, né? Tudo certinho, né? Vocês estão vendo minha tela?
Sempre está visível.
Pessoal, o Mautic, ele, no marketing, né? A gente tem ali o famoso Lead Score, né? A gente vai ter uma aula mais pra frente falando só sobre isso, porque como é um assunto teórico, ele é mais, não queria colocar aqui agora, né? Mas o Mautic, ele tem alguns recursos pra quem trabalha com o Lead Score.
Então, a grosso modo, né? O Lead Score é uma metodologia aí que você vai aplicando uma pontuação nos contatos e baseado na pontuação que ele tem, você vai executar alguma ação com ele.
Então, imagina que você tenha um sistema de e-learning, né? Vou pegar aí o caso do... Ah, o Ricardo não voltou aqui pra segunda aula.
Então, assim que a pessoa concluir uma aula, você quer dar um ponto pra ela. Então, quem tiver 30 pontos, teoricamente, concluiu 30 aulas, né? E tudo que a pessoa fizer, a pessoa se inscreveu no curso, ela ganha um ponto, a pessoa, ela assinou algum item seu, ela ganha mais um ponto.
Chega em algum determinado momento, você fala assim, ó Luiz, quem tem ali 40 pontos, ou seja, um cara que ele... Pra ele conseguir 40 pontos, ele teve que comprar muita coisa, ou ele teve que assistir muita aula, ou ele teve que fazer ali, né? Alguma jornadinha que você criou.
Então, um cara que tem 40 pontos, ele já é uma pessoa bem engajada, né? Pra ele conseguir aquele número ali, não foi fácil, entendeu?
Então, ele teve que realmente interagir com materiais, com seus itens.
Então, você fala assim, ó Luiz, quando a pessoa chega em 40 pontos, eu quero executar uma campanha pra ela.
Eu quero mandar um parabéns pra ela, dizer que ela é uma pessoa que tá aqui no... é um contato.
Eu posso até oferecer a minha agenda pra ela marcar um horário e conversar comigo, pra eu poder conhecer melhor ela,
que depois eu vou pegar isso e vou alimentar o meu CRM, né?
Mandar aquele formularozinho esperto, perguntando até o CPF dela, hein, que sabe?
E aí, custódio, tudo bom?
Olha, eu vi aqui que você tá interagindo bastante com o nosso material.
Ô custódio, vamos bater um papo aqui, preenche esse formular aqui de 58 campos, né?
Eu quero um sistema pra destruir esse site.
Pra poder fazer isso daí, né?
Então, assim, a pontuação, ela serve pra isso, pra você poder medir o engajamento.
Quando a gente for falar sobre isso aí, né, a gente vai explorar mais, mas geralmente você dá ponto e tira ponto, né?
Então, ah Luiz, eu mandei um e-mail pro cara, eu tiro um ponto.
Ele abriu o e-mail, eu dou dois pontos pra dar o ponto que eu tirei, mais o ponto que ele ganhou por abrir o e-mail, né?
E, ah, ele preencheu um formulário, ganha um ponto.
Então, o que o Maltic faz?
Mas pra facilitar a nossa vida, pra que tudo fique mais transparente, mais simples, né?
O Maltic, ele quebra um galho nosso aí e oferece esse componente de pontos aqui, né?
Um componente global de pontos.
Tem alguns lugares que eu posso pôr ponto no contato.
Eu posso pôr ponto no contato por API, mas eu tenho que montar a regra.
Eu posso colocar ponto no contato por formulário, né?
Então, eu tenho que também ir lá em todos os formulários e marcar isso daí.
Eu posso dar um ponto pro contato quando ele é através de uma campanha, né?
Então, numa campanha eu posso dar e tirar ponto também.
Manualmente, eu também posso dar e tirar ponto do contato.
Então, eu tenho diversos lugares onde eu posso dar e tirar ponto do contato.
O problema, pessoal, é que conforme o seu marketing cresce, você fala assim,
nossa, Luiz, eu não sei nem mais quantos pontos eu tô dando.
Eu nem sei mais aonde eu tô dando pontos pros caras.
Eu só sei que as pessoas estão ganhando pontos e tá meio fora de controle.
Eu não tô confiando mais tanto, não, nesse meu lead score aqui.
E aí começa a virar um problema, né, pessoal?
Porque saem um pouco do controle.
Porque eu vou ter pontuação no formulário, na API,
o N2N dando ponto pro cara, as minhas campanhas dando ponto pro cara.
O cara preencheu um formulário e ganhou ponto.
Então, o Maltic fez o quê?
Ele deu uma...
Isso aqui tem desde sempre no Maltic, né?
Mas é um recurso de novo, né?
Aqueles recursos que ficam escondidinhos ali.
O pessoal, às vezes, não dá muita atenção.
E é um recurso poderoso, é um recurso legal, né?
Que é uma central de pontos, vamos dizer assim, né?
Até o próprio Maltibot aqui, né?
Que é o nosso botzinho aqui do Maltic.
Ele dá uma dica pra gente ali, né?
Ele fala, né?
Use as ações de ponto pra ajudar a ajustar a contagem de pontos de contato
com base em eventos definidos.
Lembrando que eu posso fazer as mesmas coisas
nos campanhas, nos formulários.
E eu também posso fazer aqui.
A diferença é que aqui fica um pouco mais organizado.
Eu vou diminuir o tamanho da minha campanha.
Eu vou deixar o meu formulário um pouquinho mais rápido.
E eu vou transferir pra cá
essas ações de dar ou tirar ponto de contato.
Entenderam, pessoal?
Em linhas gerais, pra que funciona essa tela aqui?
De você poder gerenciar por aqui?
Então, olha só.
Se eu vier aqui em pontos, ó.
Eu vou ver no botão novo.
O Maltic, ele vai perguntar uma coisinha bem simples pra mim.
O nome da ação.
Então, por exemplo, ó.
Menos um ponto por ter recebido um e-mail.
Então, toda vez que o meu Maltic mandar um ponto, eu vou vir aqui, ó.
É enviado um e-mail.
Tá vendo que na opção quando um contato, né?
Quando foi enviado um e-mail pra ele.
Se eu não preencher esse campinho de baixo, sempre que o Maltic mandar um e-mail pro contato,
qualquer e-mail, eu vou vir aqui, ó.
E eu vou dar um menos um pra ele.
Eu vou tirar um ponto dele.
Por quê?
Porque eu quero manter o meu lead score em dia, né?
Então, se eu for pontuar a pessoa com base nos e-mails que ela abre, nada mais justo do que eu tirar ponto com ela com os e-mails que ela recebe, né?
Porque eu mandei um e-mail pro Martin, eu tirei um ponto dele.
Então, agora o Martin interagiu com o meu e-mail, eu vou dar o ponto que eu tirei e mais um ponto pra ele.
Então, o Martin vai ter um saldo de um ponto.
Eu vou aumentar um ponto nele.
Essa é uma estratégia muito comum de utilizar, né?
E eu posso montar ela globalmente aqui.
Então, tanto faz se for e-mail de campanha, e-mail de broadcast, qualquer e-mail que o Maltic mandar pra pessoa,
ele vai lá e vai tirar um ponto dela.
Pegar a pessoa essa questão aqui, ó, você dá um nome pra ele, você marca quantos pontos a pessoa vai receber ou você vai tirar dela, né?
E qual que é a ação.
E aqui na ação, pessoal, é interessante a gente observar também que o Maltic, ele, com o passar do tempo, ele vai melhorando isso daqui, né?
Mas olha só.
Quando a pessoa abrir um e-mail.
Luiz, mas beleza, né?
O custódio aqui, ele, eu mandei um e-mail pro custódio, o custódio abriu um e-mail meu.
Eu vou dar um ponto pro custódio.
Então, eu vou vir aqui e vou pôr um ponto pro custódio.
E aí você fala assim, ó, mas Luiz, isso vai mandar 10 e-mails pro custódio.
O que o Maltic faz?
Eu tenho essa opção aqui, ó, é repetível.
Teria ser repetitível, né?
Que é o quê?
Sempre que o custódio abrir um e-mail, eu vou dar um ponto pra ele.
Toda vez que ele abrir o e-mail, eu vou dar um ponto pra ele.
Luiz, mas e se ele abrir o mesmo e-mail duas vezes?
Eu vou dar dois pontos pra ele, né?
Porque ele vai, a questão aqui, ele abriu o e-mail.
Então, ele interagiu com aquilo ali, né?
Eu vou tirar um quando eu mandar, mas eu só vou mandar uma vez, né?
Mas se ele abrir aquele e-mail que eu mandei, se ele abrir o e-mail 10 vezes, vai dar um ponto pra ele toda vez que ele abrir.
E assim você vai construir no seu lead score, né?
Então, aqui no caso, né, ó, eu posso dar um ponto quando a pessoa abre o e-mail.
Eu posso dar ou tirar um ponto quando o Maltic envia um e-mail pra ela, né?
Eu posso...
E aqui, pessoal, é bom também mostrar o seguinte, né, ó.
Eu posso criar aqui, ó.
Eu posso listar quais e-mails eu quero que entre nessa regra aqui.
Se eu não preencher nenhum, qualquer e-mail tá valendo.
Tanto pro e-mail que enviou, quanto pro e-mail que leu.
Agora, se eu vier aqui e limitar, ó.
Então, se ele baixar, se ele abrir um desses três e-mails aqui, ó, aí sim eu vou vir aqui e eu vou dar um ponto pra ele.
Pegaram essa questão, pessoal, de você limitar ou não a pontuação?
Eu posso ir especificamente no item ou eu posso utilizar qualquer item, né?
Isso aqui ajuda muito você a organizar o seu lead score, né?
Pra que ele não vire uma bagunça, literalmente, né?
Às vezes vira bagunça mesmo.
Você tem um contato lá que tem dois mil pontos.
Você fala, mas como assim, cara?
Como é que você mede isso daí, né?
Como é que...
Qual que é a diferença do cara que tem um pro cara que tem dois mil?
Entendeu?
Então, aqui fica muito mais fácil pra que vocês não percam o controle, tá, gente?
Tudo bem aqui em relação a essa parte aqui?
Aí, ó, eu tenho a mesma coisa pra ativo.
Eu, particularmente, gosto muito da questão do ativo.
Porque em relação a abrir e-mail, a gente comentou um pouco no começo,
a gente vai falar mais disso na aula de e-mail, também na aula de entregabilidade.
O robôzinho também abre e-mail.
Então, não necessariamente foi uma pessoa que abriu e-mail, né?
Beleza, tá aí tudo bem.
Só que vamos supor, no meu caso aqui, por exemplo,
eu falo assim, ó, Luiz,
aqui, ó, do ativo.
Eu mandei um call to action, eu mandei um ativo no corpo do e-mail.
Então, eu coloquei lá um link.
Por exemplo, né, eu coloquei aqui o link da aula de vocês.
Vamos supor que eu não estou usando Telegram, né?
Ou, no caso aqui, eu estou usando Telegram.
Toda vez que algum de vocês
clicarem no link pra poder vir aqui no Zoom e assistir a aula,
eu vou poder vir aqui,
eu vou escolher lá o meu ativo, né?
Olha lá o ativo lá de...
da aula.
E eu vou poder vir aqui e dar um ponto.
Ou dar cinco pontos, né?
De onde a gente está de um em um ponto, né?
Eu vou vir, então, toda vez que o custódio,
assistiu uma aula minha,
o custódio vai ganhar um ponto.
Agora, se eu não vier aqui e não escolher nenhum ativo,
pra qualquer um, beleza.
Às vezes, pessoal, você quer realmente...
Fala assim, ó, Luiz, eu queria dar um ponto pro cara
se ele baixasse o ativo.
Eu tenho que montar uma campanha pra fazer isso?
Não.
Você pode vir aqui e criar isso daí, né?
Ô, Luiz, toda vez que eu montar um formulário,
eu tenho que ir lá e marcar que eu vou dar um ponto pro cara?
Não.
Você tem a opção também aqui, ó.
Enviar um formulário.
Você pode escolher qual formulário que você quer controlar, né?
E você pode colocar aqui a pontuação.
Lembrando sempre, pessoal, isso aqui existe pra que você se organize.
Lá no formulário, eu posso dar o ponto pro custódio.
Beleza.
Mas na hora que eu for fazer uma visão geral das coisas,
eu vou ter que abrir forma por forma pra poder ver quantos pontos que eu tô dando.
Aqui é muito mais fácil você gerenciar isso daí, né?
São dois lugares que fazem a mesma coisa, né?
Então, aqui você vai ter uma visão mais ampla, né?
De, olha, toda a minha pontuação, todas as minhas regras de lead score estão aqui, né?
Falo pra vocês, nas consultorias, um dos problemas que as pessoas têm hoje,
e que eu vejo toda vez, e eu fico muito chateado, é falta de organização.
Vocês aí, como consultores, ou quem vai ter cliente,
às vezes, o problema do cliente não é como ele usa o malte,
que não é que o malte trava, não é que a campanha dele é ruim,
é que é tudo uma bagunça muito grande, né?
É tudo muito bagunçado, é tudo muito espalhado.
Então, às vezes, só de você conseguir trazer uma lógica ali pras coisas,
trazer uma lógica, literalmente, né?
Você dar uma lógica ali pras coisas, já ajuda bastante
você a organizar o malte do cliente, você identificar problemas,
ou evitar os problemas, que é melhor ainda, né?
O problema bom é aquele que você não tem, né?
Então, assim, no caso aqui dessa pontuação,
eu, ontem eu mostrei pra vocês como é que faz pra adicionar ponto no contato no formulário,
eu sugiro, né, eu coloco assim,
ó, Luiz, qual que é a sua dica?
Eu sei que o Tiago vai perguntar isso aí.
Luiz, qual que é a melhor opção?
A melhor opção, Tiago, é usar aqui, né?
Assim, toda a sua pontuação, você concentrar aqui,
tanto pra quem abriu o e-mail, quanto pra quem baixou um ativo,
quanto pra quem enviar um formulário.
Ah, Luiz, mas eu quero aqui, então?
Eu não quero.
Esse ponto aqui, ó, o cara pegou um ativo aqui,
esse ativo aqui, ó,
eu só quero dar ponto pra ele uma vez.
Então, você vem aqui, especifica o ativo que é,
marca que não é pra repetir,
se o cara baixar 10 vezes,
eu só vou dar ponto pra ele uma vez.
Então, você tem um controle sobre as coisas aqui, né?
Também é bom você vir aqui, escolher lá a categoria, tudo, né?
Mas você tem um controle, e você também pode marcar aqui, ó,
pra quando vai valer a regra, né?
Eu tenho alguns clientes, pessoal, que usam assim,
se o cara abrir uma página do site dele, ele dá um ponto, né?
Porque ele quer medir quem que consumiu mais conteúdo.
Ele só dá ponto pra ele.
Ele não dá ponto por e-mail, por formulário,
é só por page hit.
Aqui, ele resolveu no único lugar esse problema dele.
Então, toda vez que a pessoa abrir uma página do site dele,
vai ganhar um ponto.
A hora que você vê lá o Tiago, o Tiago tem 600 pontos,
e eu tenho 200 artigos,
quer dizer que o Tiago, ele abriu 3 vezes meus artigos, por exemplo, né?
Então, o Tiago é uma pessoa que ali realmente é engajado no meu site.
Eu tô monitorando ele pela pontuação,
ele tem uma pontuação muito alta, né?
Então, assim, é sempre bom vocês terem essa noção aí, né?
De que organizar aqui é uma boa prática.
É obrigado a usar aqui?
Não.
Tem que usar aqui?
Não.
Mas, né, por aqui, você vai ter alguns benefícios, né?
O Carlos perguntou sobre os anônimos.
Então, Carlos, o anônimo, trabalhar com o anônimo é um problema.
Aqui no caso, por exemplo, o e-mail não vai dar pra trabalhar com o anônimo, né?
O ativo, a não ser que você deixe o ativo público no site,
um anônimo vai poder ter contato com ele, né?
Então, o e-mail a gente descarta, aqui a gente descarta, o formulário a gente descarta.
Sobrou esses caras aqui embaixo, ó.
O que eu vou mostrar pra vocês aqui também daqui a pouquinho, é que esses aqui é um pouco mais complexos.
Mas dá pra trabalhar com o anônimo.
O problema, Carlos, é que às vezes você tem tanto anônimo, que você tá processando mais anônimos do que contatos mesmo.
E aí, sobrecarrega o somalte com o lixinho, vamos dizer assim, né?
Eu, particularmente, gosto de só registrar o cara ali mesmo como anônimo, só pra saber o histórico dele.
Mas pra trabalhar mesmo, eu prefiro com os contatos.
Mas todos esses daqui, ó, eles só vão ser úteis pra contatos, né?
Só esses dois últimos aqui, ó, que vamos dizer assim, são pontuações que estão expostas aos anônimos.
Pontuações globais aqui, né?
Então, é sempre bom também ficar atento isso daí, né?
Essa pergunta do Carlos é legal, porque depende de como você trabalha o anônimo.
Então, vamos supor, ah, Luiz, eu quero já pontuar o cara.
Eu quero que a pessoa entre aqui já pontuada, né?
Então, beleza, aí faz todo sentido, né?
Mas não tem, vamos supor, eu falo pra você, a não ser que você dê o ativo pra um cara que não tá no seu malte,
não tem como ganhar um ponto por ativo, não tem como ganhar um ponto por e-mail, nem por formulário, tá bom?
Mas assim, beleza, né?
Ah, Luiz, a minha estratégia se encaixa isso daí, né?
Eu quero dar uma pontuação ali pra um anônimo, beleza?
Pessoal, até aqui tudo bem, em relação aqui a dar e tirar ponto, pra tirar ponto eu tenho que pôr um valor negativo aqui, né?
Aqui eu vou escolher o que eu quero dar ponto, qual foi a ação que a pessoa executou pra ela poder ganhar o ponto ou perder o ponto, né?
Aqui eu posso especificar ainda alguns itens, né?
Pra limitar, eu posso criar várias ações de ponto pra cada um dos meus e-mails importantes.
Então, imagina que se o cara, lá eu tenho uma campanha que o cara recebe um e-mail falando assim,
olha, é um baita do call to action lá, assim, olha, vamos marcar uma reunião.
Se ele clicou, se ele abriu aquele e-mail, eu dou dois pontos pra ele.
Se ele clicou no link lá, que manda pro Calendly, eu dou dez pontos pra ele, só pra eu poder aumentar o lead score dele, né?
Depois a gente vai ver o que a gente faz com essa pontuação aí.
Mas assim, fica a critério, não tem certo ou errado.
Em cada caso aí, você volta de uma maneira, mas a regra é, quer organizar a pontuação, usa por aqui, tá bom?
E por fim aqui, ó, nessa parte aqui de dar pontos, eu tenho esses dois caras aqui, ó.
Então, eu posso dizer, né, que se o cara visitou uma landing page específica,
no caso da landing page, eu tô falando das landing pages que eu crio aqui no Maltic, tá?
Então, eu tenho aqui landing pages, né?
Ah, Luiz, eu não uso landing page no Maltic, eu uso landing page no WordPress.
Lá no meu WordPress, eu faço com Elementor.
Então, não é essa opção aqui, ó.
É essa opção aqui, ó, visitar URLs específicas.
Então, aqui também é um recurso poderoso.
E esse aqui, ó, Carlos, acho que é o único que é exposto mesmo ali por anônimo, né?
Você vai poder controlar, pessoal, diversos aspectos da interação que a pessoa tem com o seu site.
E isso aí ajuda bastante.
Ele baixar um ativo é legal você controlar?
Sim.
O formulário também?
Sim.
Se ele abriu ou não o e-mail?
Beleza, é mais questionável, mas beleza.
Agora, no site, é muito mais comum.
Hoje, a Sarah fez uma reunião comigo aqui, a Sarah me acompanha nas reuniões, né?
De uma consultoria que o cara falou, ó, Luiz, ele precisa saber se a pessoa visitou tal página, tal página, e preencheu o formulário.
Para ele poder startar a campanha dele.
Então, aqui é legal, pessoal, porque eu posso dar pontuação através disso também.
Então, vamos supor, assim, ó, um aluno que, talvez, o custódio, ele não tenha assistido a aula ao vivo.
Então, ele não clicou naquele ativo, que dá um ponto para ele.
Mas, eu quero saber se ele foi lá visitar a página da gravação, né?
Então, assim, por exemplo, ó, quem clicar na aula ao vivo, eu posso dar dois pontos.
Por ele ter participado aqui do ao vivo, que é um pouco mais difícil, com o horário, uma série de coisas.
Mas, quem foi lá no meu app, powertick.com, e assistiu a gravação, eu posso falar assim, olha, aqui, ó, acessos na página, né?
Número de vezes que a pessoa acessou a página.
Então, por exemplo, ó, eu venho aqui e coloco, ó,
.app.powertick.com.university.curses.xyz, que é o hashzinho desse curso aqui.
É desse fundamento do Maltic.
Então, se eu vou pôr um asterisco no final, que é um caractere coringa, né?
Então, se o custódio acessou uma página, essa página aqui, ó, pelo menos 10 vezes, eu vou dar um ponto pra ele.
Ou eu posso vir aqui e ser um pouco mais generoso e falar assim, olha, se ele acessar, eu tenho 20 aulas, se ele acessou 15 vezes, ah, 10, vai, 50%, eu vou vir aqui e eu vou dar 5 pontos pra ele.
Então, é uma maneira que eu tenho de melhorar o meu lead score.
Então, esse acessar, o que, pessoal, significa assim, ó, aqui poderia ser A, aqui poderia ser B, aqui poderia ser C, eu não sei o que tem depois.
Por isso que eu venho aqui e coloco um asterisco.
Entenderam que eu não?
Eu vou ter a URL continua, né?
Então, eu vou usar o asterisco nesse sentido, tá bom?
Então, Luiz, eu não sei, eu posso ter UTM na URL, então eu tenho que vir aqui pro asterisco.
Se eu tivesse UTM, se eu não pôr o asterisco aqui, por exemplo, ó, e a pessoa acessou essa URL com UTM, o Maltic não iria identificar ela, porque ele teria que ser igual ao que tá aqui.
Então, o asterisco é um truque, é um caractere coringa, né?
Então, independente do que tenha, continuando ali a URL, se ela tiver esse comecinho aqui, tá valendo, tá entrando na minha regra.
Então, ó, se a pessoa acessar 10 vezes a minha página de curso, eu vou dar 5 pontos pra ela.
Só que o Maltic vai além, porque a gente tem que entender, pessoal, naquele esquema do fluxo, né, que eu sempre comento com vocês aqui, aqui do livro, né?
O fluxo é o seguinte, a pessoa vai navegando, navegando, navegando, navegando.
Eu posso vir aqui, ó, e colocar, ó, vamos supor que eu queira dar, vamos supor aqui, ó, eu quero dar 10 pontos pra quem acessou 10 páginas,
ó lá, ó, muda os pontos caso o contato retorna a URL em um período de tempo específico.
Então, vamos supor que o custódio, ele, ele, ele visitou 10 páginas, mas no intervalo de 12 horas.
Então, ele acessou de manhã 10 aulas, e em menos de 12 horas, ele consumiu mais 10 aulas.
Nesse caso, eu posso dar, eu vou dar mais 10 pontos pra ele, porque ele executou uma ação muito maior comigo.
Pegaram essa parte aqui, pessoal?
Então, eu consigo ir um pouquinho além de um simples page hit.
Eu tô verificando quantas vezes ele interagiu com o meu conteúdo, e qual intervalo de tempo aconteceu essa interação aí.
Entendeu essa parte aqui, pessoal?
De quantidade e o tempo entre as interações.
E aqui, ó, eu posso vir aqui, ó lá, mudar os pontos do contato,
caso ele retorne a uma URL, num tempo específico, em horas também.
Então, eu vou pôr dias aqui, ó.
Então, vamos supor que eu venha, aí ele tira lá em cima, né, o de cima, porque ele passa a valência de baixo aqui, né.
Então, eu vou fazer o seguinte, eu vou dar 10 pontos pro custódio,
se ele assistir 10 aulas, mas no intervalo aí, de um dia, entre uma levada de aulas e outra levada de aulas.
Então, depende também de como é que você quer.
Isso aqui é muito legal pra quem trabalha com e-commerce, pra você saber como que a pessoa tá acessando o seu e-commerce,
a frequência que ela acessa o seu e-commerce, né.
E aqui eu também tenho, pessoal, o tracking do Maltic, ele tem uma, um, o tracking do Maltic tenta, né, fazer o seguinte.
É que nem sempre dá por causa da pessoa, às vezes ela sai muito errado da página.
Quando o tracking do Maltic é carregado, ele starta um timer ali.
Pra quê?
Ele vai tentar registrar quanto tempo você ficou na página.
Então, imagina que o custódio falasse,
Luiz, eu quero saber, eu vou dar um ponto a mais aqui, ó, vou dar um ponto.
Pra quem acessou, um pão aluno que acessou aqui e ficou pelo menos, pelo menos, meia hora na aula.
Então, não adianta eu acessar só a página.
Eu tenho que acessar a página e ficar meia hora nela.
Se eu ficar meia hora nela, o custódio dá um ponto pra mim.
Então, tudo isso aí, pessoal, serve pra que você classifique o contato, né.
Então, a pessoa tá ali navegando no seu site, tá consumindo seu conteúdo,
ela tá ali explorando os seus itens ali, né, os seus vídeos, a sua área de membros.
E você vai dar essa pontuação pra classificar, pra diferenciar um de outro.
Então, eu vou ter, por exemplo, a Sara, que vai ter 100 pontos.
Ou seja, a Sara interagiu muito comigo.
E ela entrou no mesmo dia que entrou o custódio, que tem 20 pontos.
Então, se eu for montar uma campanha, eu vou falar assim, ó, quem tá mais preparado
pra receber um material, uma live ou um conteúdo especial aí,
pra que eu possa fidelizar aquele aluno.
A Sara, que tá super engajada, ou o custódio, tá meio devagar.
A estratégia pode ser pra cada um dos dois, né.
Eu posso pegar quem tá muito engajado e mandar, por exemplo, artigo pra ela, né,
pra ela poder ler.
E eu posso pegar o custódio que eu sei que tá menos engajado
e mandar e falar, o custódio, eu vou estar ao vivo amanhã.
Você tem alguma dúvida?
Você quer entrar lá pra tentar fazer esse cara voltar a continuar assistir as aulas, né.
Então, como que eu vou medir os dois?
Pela pontuação, né.
Então, pensa nisso, pessoal.
A gente vai ter uma aula só sobre isso daí, né.
É um assunto muito legal de conversar.
O Lead Score, né, ele tem várias etapas aí que você pode trabalhar ele.
Mas é legal ver que o Malti, que se preocupou com isso daqui, né,
de você ter um local pra que você possa vir aqui e organizar o seu Lead Score, né.
E aqui fica mais fácil pra você ter suas regras.
Numa campanha, num formulário, também é legal de colocar.
Só que caso você for gerenciar uma aula de que é grande,
que tem muitas campanhas, muitos formulários,
talvez fica mais complicado.
Então, eu recomendo que vocês usem por aqui, né.
Assim, caso você consiga usar aqui por padrão, melhor ainda, né.
Essa questão da pontuação aqui, né.
Suas campanhas ficam menores, né.
Enfim, né, você vai ter um ganho ali de tempo ali, né.
Mas...
É importante isso aqui, tá, gente.
Pegaram, pessoal, essa parte aqui, então?
Essa parte aqui da pontuação?
Peguei, peguei.
Eu fiquei com dúvida só, Luiz,
de saber, por exemplo, como que você vai identificar
que a pessoa ficou os 30 minutos no vídeo.
É o...
É o...
É, no vídeo não, né.
É na página que tá o vídeo, entendeu?
Nesse caso aqui, né.
Ah, entendi.
No vídeo, seria pelo Tag Manager.
Entendeu?
Seria pelo Tag Manager.
Aí eu posso criar um page hit a mais aqui, por exemplo, né.
E verificar ele aqui, por exemplo, né.
Então, imagina assim, ó.
Imagina que o meu...
Vou dar um exemplo, né.
O Tag Manager, ele vai mandar...
Ele vai mandar aqui, ó.
Video...
X, Y, Z...
É, 30 min.
Então, isso aqui é uma coisa que a gente vai fazer no twerking avançado.
Então, eu vou criar um page hit com essa URL aqui, ó.
No meu mount.
Não é uma URL, né, gente.
Não é uma HTTP.
É uma URL virtual que ele deixou fazer.
Então, lá no Tag Manager, ô Thiago, eu vou criar lá uma tagzinha no Tag Manager, que
a hora que a pessoa chegar em 30 minutos, ele vai chamar o tracking do Maltic e vai falar
assim, ó, lança pra mim aí esse page hit aqui, ó.
Então, quer dizer o quê?
Quer dizer que a pessoa chegou aos 30 minutos desse vídeo específico aqui.
Vamos supor que é um vídeo muito importante.
Eu posso vir aqui e dar 10 pontos pra ele.
Então, eu não preciso usar esse cara aqui, ó.
Não preciso usar nem esse.
Nem esse, entendeu?
Eu posso deixar...
Eu posso usar só mesmo aqui o...
Esse...
Esse cara aqui, ó.
Então, é...
Eu vou criar uma...
Eu vou criar um nomezinho, um tokenzinho
específico pra alguma coisa que a pessoa fez.
E eu vou salvar no mesmo lugar que eu salvo os page hits, né?
Então, a gente vai...
A gente vai ter essa aula mais pra frente pra explicar melhor, sei lá, na parte do...
Do tracking avançado, né?
Mas, basicamente, é isso daqui, ó.
Beleza?
Beleza, Luiz?
Você pode criar um page hit que não é de uma página, entendeu?
É um nome que você dá.
E eu venho aqui e faço assim...
Beleza, quando acontecer esse page hit, esse nome que eu criei aqui,
eu quero dar X pontos pro cara, né?
Então, se ele assistiu o vídeo no seu site lá, eu vou identificar isso daí.
Pessoal, beleza?
Então, em relação aqui aos pontos,
esses ações de pontos.
E aí, eu tenho aqui, ó, os gatilhos, né?
Que é um segundo momento da pontuação.
Então, no primeiro momento, eu vou pontuar as pessoas.
E falo assim, ó, Luiz, quando que é legal pontuar as pessoas?
Começa o quanto antes, né?
Como a pontuação mede engajamento,
ah, Luiz, eu não tenho nenhuma campanha agora pra fazer com pontuação,
mas, pelo menos, define uma regra de pontuação
e já começo a pontuar os contatos pra quem abriu o e-mail,
quem enviou o formulário, quem baixou o ativo,
só pra você poder trabalhar com isso daí.
E aqui, ó.
O que o Mountbot, o nosso robozinho aqui, fala, né?
Eu tenho medo desse robô aqui,
todo mundo tem medo desse robô aqui, não tem?
Ele aparece quando, custódia?
Quando que aparece esse robozinho aqui, ó?
Quando dá um erro no e-mail, tipo.
Eu tenho medo, né?
O marketing desse robô aqui foi feito errado, né?
Ele era pra ser o mascotinho legal,
mas todo mundo tem medo dele.
Ele só aparece em hora ruim, entendeu?
Tinha que ser um outro, tinha que ser um bugzinho
pra ninguém associar ele com o problema, né?
Não sei vocês, mas eu, eu particularmente,
olho pra esse robôzinho aqui e eu penso,
ixi, deu coisa errada aí, né?
Aqui, ó.
Criar um gatilho pra executar uma ação
quando um contato atingir uma certa pontuação.
Você pode ajustar a campanha,
enviar pra um CRM,
mandar um e-mail,
você pode mudar a cor, né?
Ele muda uma corzinha simples dentro do módico ali.
Então, vamos criar um gatilho aqui, ó.
Isso aqui, pessoal, é o Lead Score gira em torno disso, né?
Eu vou definir regras que pontuam as pessoas
e assim que a pessoa alcança uma pontuação específica,
eu vou fazer alguma coisa com ela.
Luiz, eu posso criar um segmento que filtra?
Beleza.
Mas aqui tem alguns pontos interessantes aqui também pra vocês, né?
Então, olha só, eu vou criar aqui.
Imagina que eu tô, cada aluno que acessar uma aula,
eu vou dar um ponto pra ele.
E aí o módico pergunta o seguinte.
Número mínimo de pontos.
Eu vou vir aqui, ó.
Olha, quando o cara chegar a 50 pontos, por exemplo,
eu vou chamar isso aqui, ó.
Envia e-mail da agenda.
Então, assim que a pessoa chegar a 50 pontos,
eu vou mandar o e-mail pra ela.
Então, custódio chegou nos 50,
o módico automaticamente.
Não preciso criar uma campanha pra fazer isso,
não preciso criar um segmento, um broadcast pra fazer isso.
Poderia.
Luiz, posso fazer uma campanha?
Pode.
Filtro lá quem tem mais de 50 pontos.
Põe na campanha e manda o e-mail.
Pode fazer.
Mas por aqui eu tô economizando isso daí.
Tô ganhando tempo com o módico, né?
E aqui ele fala o seguinte.
Quem já tá nesse nível, eu faço o quê com ele?
Então, o Tiago tem 78 pontos.
Então, ele tem mais de 50.
Eu vou mandar esse e-mail pro Tiago ou não?
Entendeu não?
Sim, eu quero pegar todo mundo.
Até mesmo quem já tem essa pontuação.
Se eu marcar não, ele passa a considerar a partir de agora.
Então, quem chegar a 50 a partir de hoje, agora,
vai entrar nessa regra aqui.
Beleza, pessoal?
Essa questão aqui de você poder engatilhar os contatos existentes
que são aplicáveis.
Então, essa é a questão.
A cor do contato, você pode pôr uma cor no contato.
Na listagem de contato, o módico muda um quadradinho ali.
É bem simplesinho, mas dá pra você ver.
Então, você consegue não só ver a pontuação da pessoa,
mas mudar a cor dela no módico, né?
Eu acho que deveria ser mais visível em outros lugares
essa cor do contato aqui, né?
Mas acaba aqui no uso, porque ele é bem discretinho ali, né?
Mesma regra que a gente viu anteriormente, né?
É bom pôr uma categoria, marcar se a pessoa está publicada ou não,
e eu posso marcar uma hora pra ela começar e ela terminar.
Então, vamos supor que é só mesmo aqui, ó, Luiz, nesse mês agora, nesse mês,
quem tiver X pontos vai ter uma campanha especial pra eles.
Mas é só nesse mês, por exemplo.
Então, fica a critério de vocês colocar aqui um limite, né?
Uma data limite e uma data fim.
Pessoal, até aqui, beleza?
Alcançou os 50 pontos, o que que eu vou fazer, né?
Aí eu vou vir nessa aba aqui, ó, eventos.
E aí eu tenho alguns eventos aqui, ó.
Lembrando que lá na campanha, vamos supor, se eu criasse um segmento
que filtrasse todo mundo que tenha mais de 50 pontos,
eu vou ter uma infinidade de opções que eu posso fazer com contato.
Mas eu quero economizar uma campanha.
Eu quero ganhar tempo, né?
Eu quero organizar o meu lead score todinho aqui.
Então, o que que eu vou deixar eu fazer?
Olha só.
O Luiz chegou em 50 pontos.
Eu posso mudar uma tag, eu posso colocar ou tirar uma tag nele.
Eu posso colocar ou tirar ele do segmento.
Eu posso mandar um e-mail pra um usuário, né?
Ou seja, um membro da minha equipe.
Eu posso enviar um e-mail pro próprio contato.
Eu posso mandar ele lá pra uma integração, pra um CRM.
Ou eu posso colocar ele numa campanha direto.
Pegaram aqui, pessoal, essas ações aqui?
Parecidos com o formulário, né?
O formulário que a gente viu lá, né?
Então, se eu vier aqui, por exemplo, ó.
Eu vou clicar aqui no alterar tags.
Então, eu vou criar uma tag chamada
Chegou 50 pontos.
Então, eu vou pôr só a tag 50 pontos nele, né?
Aperta aí, enter.
Então, assim que o Luiz chegar a 50 pontos,
eu vou marcar uma tag nele.
Pessoal, por que que eu faria isso?
Alguém consegue imaginar um cenário?
Tem um cenário aí.
Vamos ver se vocês estão bom de lógica.
Por que que eu posso marcar 50 pontos no contato?
Alguém consegue imaginar uma situação aí?
Porque eu posso tirar ponto também, não posso?
Então, eu só estou marcando que
hoje eu vou olhar para o custódio
e o custódio está com 10 pontos.
Mas eu vou ver lá que o custódio, um dia,
ele chegou a 50, porque eu marquei uma tag nisso.
O custódio, um dia, ter 50 e hoje ter 10,
quer dizer o que sobre o custódio?
Que ele está desengajando.
Então, tem muita gente que gosta de criar ações de ponto
para marcar, olha, chegou a 10, chegou a 20,
chegou a 30, chegou a 50, chegou a 100.
Por quê?
Porque a ideia do lead score é ele flutuar.
Então, enquanto interage, aumenta,
enquanto não interage, diminui, né?
Para eu poder saber ali a quentura do contato.
Então, eu fiz um webinar,
mandei e-mail para o custódio,
mandei três e-mails para o custódio,
ele não abriu nenhum desses três e-mails,
eu vou tirar um ponto dele.
Quer dizer o quê?
Quer dizer que eu fiz um webinar,
convoquei ele e ele não compareceu.
Então, eu vou tirar um ponto dele.
Então, o custódio vai estar com 49 pontos agora.
Passou um mês, eu lancei um e-book,
o custódio não baixou.
Eu fiz mais cinco webinars,
não participou de nenhum.
Ou seja, tirei mais 10 pontos do custódio.
Então, agora está com 40 pontos.
Eu posso vir aqui e falar assim,
eu posso criar um segmento de desengajados.
Olha aí, eu já falo na aula para vocês de score.
Que é o quê?
Aquele cara que ele subiu,
chegou a uma pontuação e agora ele está indo embora.
Você está perdendo ali o time do contato.
Perdendo ali a onda dele, está descendo.
Então, esse cara precisa de uma campanha
para que ele volte a ter os 50 pontos dele de novo.
Ele volte a engajar de novo.
Então, é uma maneira pessoal que você tem
de continuamente medir a sua base.
O que eu falei para vocês,
nem sempre as suas ações de marketing
vão ser de comunicação.
Você também vai usar o Maltic
para poder medir as pessoas.
Então, nossa, olha, tudo que eu faço aqui,
o Tiago sempre aparece.
O Tiago é um contato
que ele está comigo desde sempre, né, Tiago?
Não tem uma live que eu faço
que o Tiago não está.
Então, ele é um cara que ele só ia estar crescendo.
O Tiago está com 100 pontos facilmente, entendeu?
Porque ele é um cara que interessa.
Interessa mesmo pelo Maltic.
Só que você vai ter alguns contatos
que você viu que participou, participou, participou.
Do nada, ele sumiu.
Talvez ele não interessa mais pelo Maltic.
Talvez ele não interessa mais pela PowerTik.
Enfim.
Mas como que eu vou medir isso?
Como que eu vou saber disso?
É pela pontuação.
Então, enquanto o Tiago estava lá acompanhando eu,
ele tinha 50 pontos, 70 pontos, 100 pontos.
Eu tinha ali um segmento que filtrava os meus top leads,
por exemplo, só quem tinha mais de 50 pontos.
Só que o Tiago parou de me seguir,
parou de acompanhar,
ele começou a perder ponto,
ele saiu desse segmento aí, né?
Saiu desse segmento dos top leads ali.
Então, pessoal, é uma questão
de você pensar no lead score,
pensar nessas opções do Maltic aqui, né?
E aplicar, né?
Aplicar a sua estratégia.
Geralmente, você vai usar isso aqui para medir.
Então, imagina que o custódio falasse assim,
ó, Luiz, assim que o contato chegar a 100 pontos,
eu quero mandar um e-mail aqui para um atendente,
eu vou mandar um e-mail para a Sara,
que fala, Sara, pega o zap aí, ó,
manda um oi para esse cara aqui e fala assim,
olha, obrigado aí pela...
por todo esse engajamento,
seu com a partícula, o Luiz aqui, o Rodrigo,
estão super felizes com isso daí, né?
Não sei o que lá.
Se você quiser marcar uma reunião,
bater um papo aqui de uns 15, 20 minutos com a gente,
está aqui o horário para você poder agendar um horário,
é uma tensão a mais que você dá para um cara
que está seguindo você, né?
Então, assim, é uma coisa legal de se fazer.
Eu, particularmente, acho interessante isso daí,
ainda mais quem trabalha como influenciador
ou, né, ou assim, médico, né?
Ou alguém, imagina,
toda vez que a pessoa marcar uma consulta com você,
você dá 10, dá um ponto para ela.
Quem tem 15 pontos marcou 15 consultos com você.
Então, é um cara que ele só vai em você mesmo, né?
O cara pega...
Em custódia, o cara pega uma gripe por ano.
Você olhou lá, o cara tem 15 pontos,
então, faz 15 anos que esse cara está com você.
Ele é o cara para você falar assim,
olha, a partir de hoje,
você pode informar aqui para a minha secretária,
aqui para a minha atendente,
para a pessoa que atende aqui,
que você é uma pessoa preferencial, né?
Para ela poder agilizar ali o seu atendimento.
Aqui no interior tem muito disso, né?
Eu vou no médico,
eu vou nele desde quando eu nasci.
E quando eu marco consulta nele,
eu não espero mais do que um dia.
Ele me atende rapidamente, assim, sabe?
Então, assim,
se você ligar lá, ele vai falar,
nossa, só tem para semana que vem.
É a maneira que ele tem.
O CRM dele é esse, né?
Assim, vamos dizer, né?
Ele pega quem já está há muito tempo com ele
e dá um agrado ali, né?
Fala, Luiz,
desde que você nasceu,
você está vindo atender comigo aqui?
Não vou fazer você esperar.
Você é um cara que está comigo desde sempre,
gastando dinheiro com ele.
Está há 36 anos gastando dinheiro com ele, hein, Kustod?
Aí sim, hein?
Esse é um lifetime ótimo aí, né?
Mas, assim,
é questão, pessoal,
de vocês acompanharem isso, né?
O Lead Score serve para isso
e o Mautico tem aqui as ferramentas
para que você possa dar pontuação
e executar eventos aqui globais, né?
Num lugar organizado
para quem alcançar estágios da pontuação.
Esse aqui de marcar o checkpoint,
eu acho que é fundamental
todo o Mautico que tem pontuação
tinha que ter.
Principalmente, você tira ponto contato.
Então, você vai marcando os picos dele, né?
Um dia, o Martin teve 50.
Hoje, o Martin tem 10.
Então, eu vou falar,
eu vou montar um webinar aqui,
eu vou escolher qual público.
Ah, eu quero montar um webinar
para os desengajados.
Ou seja, o caso do Martin.
O Martin um dia teve 50 pontos,
hoje ele tem 10.
Então, ele está parando de me seguir.
É esse cara que eu vou convidar.
É esse cara que eu vou dar um cupom para ele.
É esse cara que eu vou anunciar o curso para ele.
Vou dar um desconto para ele, por exemplo.
Então, é questão de você conhecer melhor a base
e conseguir atingir a base ali.
Pega a Rose, por exemplo.
A Rose fala assim,
Ah, Luiz,
a pessoa que eu estou sempre fazendo live,
sempre põe no artigo,
as pessoas vão consumindo,
vão aumentando a pontuação.
Mas se eu mandar um e-mail para ela,
eu vou tirar um ponto também.
Então, assim,
ela viu que um dia eu tive 50 pontos,
hoje eu tive 10 pontos,
quer dizer o que para ela?
O Luiz sumiu, né?
E aí ela pode bolar um e-mail.
O Luiz sumiu por quê?
O Luiz sumiu porque ele esqueceu de mim,
mas ele precisa de mim ainda?
Ou o Luiz sumiu porque ele conseguiu resolver
o problema de ansiedade dele, né?
É questão de mandar um e-mail e perguntar, né?
Falar assim,
Oi, Luiz, como é que está?
Olha, há um tempo atrás você me seguiu aqui,
você baixou meu e-book sobre ansiedade.
Eu quero saber como é que você está, né?
Se você conseguiu aí,
ou se você precisa de ajuda ainda.
A gente pode marcar aqui um horário,
dá lá um ativo para o cara, né?
E eu consegui.
Se o cara clicar naquele ativo,
quer dizer, ele vai para uma página, não sei.
A ideia é só ver,
só para ele escolher ali a opção
que você quer que ele escolha, né?
Então, nisso aqui, né?
Um dia o Luiz teve 100 pontos,
hoje o Luiz tem 10 pontos.
Nossa, o Luiz, ele praticamente sumiu da minha base.
Eu vou fazer o quê com esses contatos aí, né?
Você já deve ter ouvido falar em reaquecer base, né?
resgatar contato.
Essa aqui é uma ótima oportunidade
que tem de fazer isso.
Pessoal, alguém tem alguma dúvida aí
em relação à pontuação aqui,
ao que fazer quando a pessoa alcança
uma certa quantidade de pontos?
Algum comentário?
Ô Luiz, isso daí seria uma espécie de gamificação,
a gente poderia chamar assim?
Pode ser.
A gamificação, Tiago, é justamente isso, né?
Você dá para a pessoa algo
porque ela cumpriu uma etapa, por exemplo.
Então, vamos para o videogame, né?
Que é onde surgiu isso daí, né?
Você passou a fase, você ganha lá o ponto,
ganha um coraçãozinho, entendeu?
É basicamente a mesma ideia da pontuação.
Acontece que na gamificação,
você não tira do cara o bad dele.
Na pontuação, posso tirar.
Entendeu ou não?
Então, assim, diferencia nisso, né?
Entendi, entendi.
Vamos supor assim, a Rose poderia
montar, por exemplo, assim, uma área de membros
para que as pessoas que baixaram o e-book,
compraram o e-book dela, possam acessar.
E lá ela vai falar que o Tiago
tenha um selo que ele é membro,
um outro selo que ele é membro pago.
E assim que o Tiago fala assim,
olha, Rose, obrigado aí, ó, consegui,
sarei aqui, estou mais tranquilo agora.
Ela pode marcar um selo no Tiago
de venceu, por exemplo.
Entendeu ou não?
Essa que é a gamificação, vamos dizer assim, né?
Então, naquele mundinho ali,
você vai ter o seu status, né?
O pessoal usa muito gamificação
para fazer isso também, entendeu?
Então, quem participa de fórum, por exemplo,
o fórum sempre tem lá, né,
o moderador, o cara que é um cara
que responde muito rápido,
um monte de bad jeans que ele te dá
para dizer que você é um membro ativo
na comunidade, entendeu?
Usa-se muito esse conceito aí, né?
Na pontuação, Tiago,
a pontuação é mais terrível nesse sentido, né?
Você fez, você ganha, você não fez, você perde.
Entendeu ou não?
A gamificação, geralmente, você não perde ela, né?
Pessoal, alguma dúvida?
Mais alguma dúvida?
Tô achando que vocês estão ficando muito bom
no Maltic já, hein?
Ah, pá, eu tô usando tudo.
Sério.
Essa parte do lead score é legal, cara,
assim, para aplicar, né?
Tem diversas funções aí, né?
Eu tô usando tudo assim,
conforme eu tô assistindo a aula,
eu tô criando, tô fazendo,
tô deixando aqui já organizado, entendeu?
Inclusive, a CMS eu consegui lá usar direitinho,
tudo certinho,
usei uma estratégia de botões
para poder fazer,
eu tô até morto, se não quiser,
para poder conseguir perguntar com você
no grupo do link, né,
que tava ficando grande, não foi?
Isso.
Só cortando rapidamente,
eu consegui resolver com botões
dentro do WhatsApp.
Ali, Carlos,
vou adiantar para você aqui,
porque é uma aula do curso,
mas eu vou mostrar isso aí,
mas só para...
Vou cantar a bola.
Sabe aquele campinho
que você escreve ali a mensagem?
Sim.
O Maltic,
ele permite que você monte um JSON ali.
Muito bom.
Muito bom.
Vamos saber isso.
Entendeu, né?
Então,
ao invés de você montar um texto,
Olá, Luiz, tudo bem?
E clique aqui para marcar um horário,
esse é um texto,
você poderia montar um JSON ali, né,
que seria o começo do texto,
por exemplo, né, assim,
Olá, Luiz, tudo bem?
Aí você põe, por exemplo,
hashtag 1,
aí você põe embaixo,
cria o campo JSON, né,
link 1 e põe esse link aí.
Então, quando ele chegar no N2N,
ele chega estruturado no N2N.
Parabéns, entendi.
E aí no N2N você monta,
como se fosse máscara, assim,
de campo, sabe?
Não, entendi, entendi.
Pela forma que eu fiz,
eu mesmo ficou tranquilo,
resolveu,
está chegando de boa,
enfim,
mas não entendi,
melhor ainda, sim.
É, porque daí você já ganha um,
você já manda para ele
já formatadinho,
vamos dizer assim, né,
os dados ali, né,
estruturados certinho,
e o link vai como um campo JSON
para você,
já vai um linkão grandão,
mesmo, assim, sabe?
Aí lá você concatena, né,
lá você monta a mensagem,
sabe?
Na hora eu vou mostrar
como é que faz isso aí.
Esse é o truque.
Pessoal,
alguém tem mais alguma,
algum comentário aí?
Dá vontade aí.
Hoje a gente conseguiu
cumprir o horário certinho,
hein, milagrosamente.
Tem uma pergunta aqui,
no ponto de ação,
eu vi que você pode ver
o URL que ele abriu,
mas no e-mail,
se ele faz um clique no e-mail,
tem uma pontuação
do e-mail também?
Para clique ali não tem,
ali é só no e-mail mesmo.
Deveria ter, né,
já que ele tem abertura, né?
Um clique, né?
Mas assim,
ali teoricamente,
se ele foi para o URL,
ali ele é mais global, né?
Então vamos supor,
para ele tanto faz,
se clicou no e-mail
e foi para home,
ou se foi direto para home,
ele só vai pegar
que você foi para home, né?
Aí nesse caso mais específico,
aí teria que ser da campanha mesmo, né?
Na campanha,
dá pontuação para ele,
se ele clicou naquele link ali.
Ou você coloca o link
como um ativo,
cria um ativo para aquele link,
e aí você controla ali
o download daquele ativo,
entendeu?
Seria uma maneira
de dar um,
de dar um bypass aí, né?
Nessa falta ali
do clique do link, né?
É certo.
Pessoal, beleza,
então eu vou subir a aula,
hoje eu acho que eu converte menos,
hoje as aulas tem menos de uma hora,
então ontem consegui subir
as aulas de ontem,
estão lá no ar já,
tá bom?
E amanhã a gente está aqui.
Beleza.
Beleza?
Pessoal, qualquer dúvida,
aí amanhã cedinho,
tá às oito,
eu vou mandar para vocês certinho
ali o link no grupo também,
fazer essa reunião aí
com o nosso amigo ali,
só para poder tratar ali
dos bounces do CES,
é sobre N2N, né?
Não tem a ver com o Maltic,
mas pelo menos
quem quiser aprender
um pouquinho mais,
eu vou pôr depois
essa aula lá no curso também,
para poder mostrar ali
como é que a gente processa
as informações
que vêm do CES.
Tem uns truques ali,
bem simpleszinho,
mas tem uns truquezinhos ali.
Então,
quem conseguir assistir,
beleza,
quem não conseguir assistir,
fica tranquilo que eu vou subir
o vídeo, tá?
E eu encaminho no grupo
para vocês ali.
Eu estou precisando aprender
a mexer no N2N,
estou aprendendo as coisas
para poder puxar no Facebook
e aí quero fazer um tratamento
e não sei como fazer.
Tem o curso gravado lá,
tem 22 horas de aula
gravada lá do ano passado.
Ele está em dia,
a gente vai gravar de novo,
mas aqui ele está em dia.
Então,
você pode...
Espera aí,
deixa eu ver qual é.
Você vai acessar
o link universidade
e vai ter todos os cursos.
Aí você vai ver
vários cursos
do N2N ali.
N2N com Hotmart,
N2N com...
Tem o Introdução
ao N2N também,
que é um curso básico ali dele.
E vai ter o N2N
que é o que a gente gravou
em outubro de 2022.
E isso aí é gigantão.
Ah,
esse aqui, né?
Que está junto com o Malky, né?
Isso,
isso.
Bom,
que beleza.
Dá uma olhada nele.
Pessoal,
fica assim então.
A gente vai conversando por lá, hein?
Oi.
Com relação à questão
do que você comentou,
você já está mexendo aí no...
Para disponibilizar os comentários,
as dúvidas embaixo da aula.
Você tem ideia
de quanto vai estar disponível ou não?
Ainda não,
porque eu estou mexendo nele
e estou mexendo
na sala de link também.
Então,
não estou com o meu horário
muito apertado,
mas eu acho que nessa semana,
semana que vem,
eu já disponibilizo.
Então,
beleza, então.
Beleza.
Valeu, Luiz.
Mas pode publicar no fórum.
Se quiser publicar no fórum
e pôr o link no grupo,
pode pôr também.
Fica à vontade aí.
Ah, beleza.
A ideia é usar os dois aí.
Vamos usar os dois.
Por N2N, pessoal,
eu vou criar um grupo
só de N2N,
que é a Universidade N2N.
Então,
para quem quiser
só falar de N2N,
para não misturar
a turma do Malt
com a turma do N2N, né?
Depois eu vou abrir mais
a do N2N.
E aí,
fica melhor o assunto lá, né?
A gente vai fazer esse curso
depois que acabar esse daqui.
Mas eu já vou montando
já o grupo ali,
tá bom?
Então,
todo mundo que é aluno
do Universidade de Malt
que automaticamente
está também no curso
do N2N.
Tá bom?
Qualquer dúvida,
chama lá.
Valeu, Luiz.
Valeu.
Obrigado, hein?
Um abraço.
Valeu, Luiz.
Até amanhã.
Tchau, tchau.
Tchau, tchau.
