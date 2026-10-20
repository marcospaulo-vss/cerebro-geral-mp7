---
tipo: transcricao-aula
curso: Formação - Promova Web
especialista: Luiz Eduardo Oliveira Fonseca (Promovaweb)
modulo: "03. Integração N8N"
submodulo: ""
tag: "#F366"
message_id: 368
tamanho_mb: 97.26
atualizado: 2026-10-19
---

# #F366 01. Fundamento do N8N (Módulo Básico) - Visão Geral do N8N

- **Curso:** [[cursos/formacao-promova-web/CURSO|Formação - Promova Web (Luiz Eduardo Fonseca)]]
- **Módulo:** `03. Integração N8N`
- **Tamanho do Arquivo Original:** `97.26 MB`
- **Cérebro de Referência:** [[cerebros_referencias/Luiz_Eduardo_Promovaweb/PERFIL_E_FRAMEWORKS|Dossiê Promovaweb]]
- **Voltar ao Índice:** [[cursos/formacao-promova-web/00_INDICE_FORMACAO_PROMOVA_WEB|Índice de Aulas]]

---

## ⏱️ Transcrição Detalhada com Carimbos de Tempo

[00:00 - 00:19] Olá, bem-vindo ao curso de Fundamentos do N8N. Pessoal, nesse curso aqui, eu vou passar com vocês pelos primeiros passos mesmo com a ferramenta, tá bom?
[00:19 - 00:29] É um curso voltado para o público totalmente iniciante, tá? Se você já usa o N8N, fala assim, Luiz, meu tempo está curto aqui, cara.
[00:29 - 00:34] Olha, pessoal, eu até vou desculpar e vou falar para a gente, beleza, esse curso eu não preciso fazer, tá bom?
[00:34 - 00:42] Mas eu gosto de fazer, eu acho que é sempre bom vocês fazerem esses cursos mesmo já sabendo, porque sempre tem uma coisinha ou outra ali que passa,
[00:42 - 00:47] que às vezes é importante que vocês entendam, tá? Mas é um curso muito mais voltado para o público iniciante, tá bom?
[00:47 - 00:56] Esse módulo aqui específico é para isso, então, se você nunca viu o N8N, esse curso aqui é para você, para poder pegar desde o comecinho,
[00:56 - 00:59] para que não fique dúvidas de como que a ferramenta funciona, tá?
[01:00 - 01:08] O nosso curso para o meu, pessoal, ele vai ser progressivo, então, cada módulo que vocês fizerem, eu vou aumentando um pouquinho a dificuldade,
[01:08 - 01:12] eu vou aumentando um pouquinho a complexidade e vou mostrando para vocês mais opções, tá?
[01:12 - 01:17] O N8N, ele não é uma ferramenta difícil, tá gente? Assim, eu posso dizer para vocês,
[01:17 - 01:20] que dessa ferramenta que a gente tem aqui, ele é uma das mais simples.
[01:20 - 01:24] A questão maior é que você tem que ter uma lógica para utilizar ele, tá?
[01:24 - 01:27] Então, a ferramenta em si, ela é tranquila.
[01:27 - 01:34] A maior questão aqui é como que você entendeu como é que ela funciona e como que você vai resolver o seu problema nela, tá?
[01:34 - 01:41] Então, o objetivo desse curso, pessoal, esse curso básico aqui, é trazer para vocês esses fundamentos,
[01:41 - 01:48] para que vocês possam utilizar cada vez melhor a ferramenta, que eu tenho certeza que isso aqui é um universo sem fim, pessoal.
[01:48 - 01:52] Aqui você pode montar o workflow a vida inteira, você pode viver isso daqui,
[01:52 - 02:00] que cada dia que passa aparece mais e mais situações para que vocês possam desenvolver, tá gente?
[02:01 - 02:07] E o N8N, pessoal, falando um pouco da ferramenta, eu gosto muito desse slogan aqui, pessoal,
[02:07 - 02:12] porque assim, eu que faço conteúdo, a gente tenta criar blog, vídeo para o YouTube,
[02:12 - 02:16] a gente tenta criar ali uma chamadinha que vai chamar a atenção da pessoa, né?
[02:17 - 02:19] Esse aqui, para mim, é o melhor de todos.
[02:19 - 02:23] Eu não uso ele, porque todo mundo sabe que já é deles, né?
[02:23 - 02:28] Mas, se eu tivesse um pouco menos de vergonha, eu usaria.
[02:29 - 02:36] Aqui, ó, construa automações complexas, 10 vezes mais rápido, sem ter que ficar brigando com a API.
[02:37 - 02:38] Pessoal, perfeito isso daqui.
[02:39 - 02:43] Para quem nunca usou o N8N, não imagina para que serve o N8N assim, pessoal.
[02:43 - 02:46] Antes dele, a gente usava esse cara aqui, ó.
[02:47 - 02:48] O Zapier.
[02:48 - 02:52] O Zapier, ele reinou por muito tempo, muito tempo, pessoal.
[02:52 - 02:58] Eu fui um que, quando comecei a trabalhar com automação, comecei a trabalhar aqui com sistemas,
[02:59 - 03:01] eu corri aqui para o Zapier, tá?
[03:01 - 03:02] Vou dizer para vocês que eu corri para ele.
[03:03 - 03:10] Depois dele, temos esse cara aqui, ó, que era o antigo Integromat e que virou Make, tá?
[03:10 - 03:12] Então, esse cara aqui também, tá?
[03:12 - 03:13] Esse Make aqui.
[03:14 - 03:16] O Zapier, ele sempre foi muito caro.
[03:16 - 03:18] O Make sempre foi muito simples.
[03:19 - 03:24] Então, a gente não tinha, assim, ou você, se você precisasse de algo mais poderoso,
[03:25 - 03:26] você tinha que pagar muito para o Zapier.
[03:27 - 03:29] O mesmo valia para o Make.
[03:29 - 03:30] Ele tem um plano aqui, né?
[03:30 - 03:36] Então, de acordo com o plano que você pega, ó, você pode rodar 10 mil vezes, você pode rodar 20 mil vezes.
[03:37 - 03:43] Pessoal, nesses, vamos colocar aí uns 3 anos que eu fiquei, de 2016, 3 não, mais.
[03:43 - 03:50] De 2016 até 2020, nesses 4 anos aí, pessoal, era uma briga sem fim.
[03:50 - 03:56] Porque ou eu tinha que falar para o cliente que era muito caro, ou acontecia o pior,
[03:56 - 04:03] que era o cliente pegar um plano mais básico e você ter que se virar para fazer as coisas funcionarem.
[04:03 - 04:10] Então, você tinha pouca execução, você tinha pouco espaço para trabalhar e tinha que ir lá e fazer a coisa acontecer.
[04:11 - 04:13] Eu tinha que conectar o meu Maltic no meu HubSpot.
[04:14 - 04:16] Isso aí, pessoal, limitou muito a gente.
[04:16 - 04:21] Quem aqui conhece alguém que trabalha nessa área e que era nessa época?
[04:22 - 04:27] Quando eu conheci o NHN, a primeira coisa que eu conheci o NHN, que eu fiquei de queixo caído,
[04:28 - 04:33] é que eu ia poder utilizar uma integração sem ter limite.
[04:33 - 04:36] Porque uma coisa, pessoal, aqui, por exemplo, vocês estão vendo aqui na tela dele, né?
[04:36 - 04:38] Ele tem esse videozinho que fica rodando aqui na tela.
[04:39 - 04:44] Cada componentezinho desse daqui, pessoal, no Zapier e no Make, ele conta como crédito.
[04:46 - 04:48] Então, eu pus esse, eu pus o Google Sheets, eu pus...
[04:48 - 04:50] Cada um dele me comia um crédito.
[04:51 - 04:57] Então, eu tinha que montar um negócio pensando assim, eu tenho que consumir o menor número de créditos possível.
[04:58 - 05:01] Então, você sempre trabalhava de uma maneira limitada.
[05:02 - 05:03] Sempre, pessoal, era muito limitado isso daqui.
[05:04 - 05:07] Esse mercado aqui, pessoal, ele não...
[05:07 - 05:08] É uma categoria chamada IPAS.
[05:09 - 05:09] IPAS.
[05:10 - 05:12] Integration Platform as a Service.
[05:12 - 05:16] Essa categoria aqui, pessoal, ela sempre foi vista...
[05:16 - 05:20] Se vocês pesquisarem aí, vocês vão achar muitos artigos de sites famosos,
[05:20 - 05:24] vocês vão achar muitas empresas falando que é a categoria do futuro.
[05:24 - 05:27] Porque hoje as empresas precisam integrar.
[05:27 - 05:33] Não importa o quê, você vai encontrar muita, muita, muita coisa que precisa ser integrada em uma empresa.
[05:33 - 05:36] Então, você tem o desejo do mercado para uma ferramenta,
[05:37 - 05:40] Vocês têm a ferramenta, só que você tinha limite.
[05:41 - 05:42] E fica caro, pessoal.
[05:43 - 05:50] Então, quando chegou o NHN, o NHN, ele desbloqueou nesse mercado uma ideia de que fala assim,
[05:50 - 05:52] Beleza, eu vou pagar...
[05:52 - 05:58] Porque o NHN, pessoal, se você for usar ele pago, ele SaaS lá com o NHN mesmo,
[05:58 - 06:02] o plano deles não cobra cada conexão aqui.
[06:02 - 06:03] Cobra o workflow inteiro.
[06:04 - 06:06] Então, já é muito diferente em relação aos outros.
[06:06 - 06:09] Quando surgiu isso, pessoal, lá para o ano de 2020,
[06:10 - 06:13] aí sim o mercado começou a olhar melhor para isso daqui.
[06:14 - 06:19] Eu até brinco, de modelo de negócio, até hoje que eu vi, pessoal, o NHN foi o melhor.
[06:19 - 06:25] Porque ele realmente, ele é um cara open source que conseguiu dar uma sacudida no mercado.
[06:26 - 06:29] Então, assim, olha o poder que tem essa ferramenta aqui.
[06:30 - 06:32] E o legal nele, pessoal, o que eu mais gostei nele era isso.
[06:32 - 06:40] Eu posso montar os meus fluxos de automação sem eu ter que ficar preocupado de quantos conectores tem ali.
[06:40 - 06:43] No open search dele, que é o que a gente vai usar aqui no curso, não tem limite.
[06:43 - 06:48] Se eu quiser montar um workflow com 10 componentes, eu vou poder rodar eles o quanto eu quiser.
[06:48 - 06:52] Eu não tenho lá aqueles créditos contando, olha, você tem 10 mil.
[06:53 - 06:55] Agora você tem 9.700.
[06:55 - 06:57] Ó, agora tem 9.200.
[06:57 - 07:01] Você ficava, gente, acabou o mês e estou no meio do mês e não tenho mais crédito.
[07:02 - 07:06] Então, pessoal, isso aí pode, para quem não é dessa área, pode falar assim,
[07:06 - 07:08] pô, Luiz, mas é só você ir lá e fazer um upgrade.
[07:08 - 07:09] É muito caro, pessoal.
[07:10 - 07:18] Eu já peguei operação de Maltic, que o valor do Zapper era 4 vezes mais alto do que o valor do próprio Maltic.
[07:19 - 07:21] E o coração do negócio era o Maltic, não era o Zapper.
[07:22 - 07:27] Então, assim, o NHN, pessoal, ele resolve, ele é muito poderoso.
[07:27 - 07:30] Eu não vou entrar nessa parte de mérito, porque ele é muito poderoso,
[07:30 - 07:34] mas ele conseguiu virar a chavinha desse mercado aí.
[07:34 - 07:39] E de lá para cá, ficou muito mais popular essa questão de EPS.
[07:39 - 07:44] As plataformas tiveram que melhorar os planos, o Integromat virou Make.
[07:45 - 07:46] Eles tiveram que se mexer.
[07:46 - 07:49] O NHN realmente mexeu com esse mercado aí, tá, pessoal?
[07:49 - 07:51] Então, é uma ferramenta fantástica, tá bom?
[07:51 - 07:58] E aqui, pessoal, aqui entra uma coisa do NHN que não é que eu não gosto.
[07:58 - 08:00] E aqui eu discordo, é diferente.
[08:01 - 08:04] Eles falam que aqui, ó, você vai dar poder para as pessoas técnicas.
[08:05 - 08:09] Eu discordo no seguinte, pessoal, eu sou um cara técnico, sou programador,
[08:10 - 08:13] eu sou formado nessa área, trabalho 20, mais de 20 anos nessa área.
[08:13 - 08:17] Então, eu entro nessa estatística deles aí, tá?
[08:17 - 08:22] Mas como eu também sou consultor, eu sou instrutor, eu faço as minhas consultorias,
[08:23 - 08:28] as mentorias, eu vejo que quem não é técnico também consegue utilizar, pessoal.
[08:28 - 08:29] E eu fico impressionado.
[08:29 - 08:34] Porque esse mercado aqui, pessoal, ele sempre foi uma reserva de mercado.
[08:35 - 08:39] Eu, como programador, eu usava isso daqui e falava, beleza, isso aqui vai ajudar muito
[08:39 - 08:43] a eu a utilizar, a resolver um problema.
[08:43 - 08:47] Só que eu sabia que o meu cliente lá não estava interessado nisso daqui.
[08:48 - 08:52] Pessoal, eu não sei se foi a pandemia que mudou, porque a pandemia mudou muito o nosso comportamento.
[08:52 - 08:54] Mas, de lá pra cá mudou muita coisa.
[08:55 - 08:56] Muita coisa, pessoal.
[08:57 - 08:58] E isso aqui mudou.
[08:58 - 09:04] As pessoas comuns, que não são as pessoas técnicas, elas querem resolver os seus próprios problemas hoje.
[09:05 - 09:09] Então, o NHN, ele é um dos caras que permitem isso.
[09:10 - 09:13] Eu faço consultoria, pessoal, com gente que está empacado em alguma coisa.
[09:14 - 09:19] Então, o cara conseguiu instalar o NHN, até mesmo com aluno aqui, com quem me acha pelo YouTube.
[09:19 - 09:23] Ele tem lá o NHN funcionando, ele tem um montão de workflow pronto, mas ele travou alguma coisa ali.
[09:24 - 09:27] Só que você vai ver, pessoal, você fala assim, nossa, o cara travou nisso daqui, beleza.
[09:27 - 09:29] Tem algumas coisas que são muito mais técnicas mesmo.
[09:30 - 09:34] Mas quando você olha a quantidade de coisas que ele já fez, a quantidade de coisas que está rodando,
[09:34 - 09:41] por um cara, pessoal, que não é programador, ele não é da área, mas ele conseguiu entender a regra do jogo.
[09:42 - 09:45] Então, é legal, pessoal, porque o NHN, ele traz essa facilidade pra vocês.
[09:46 - 09:51] O que eu falei pra vocês, ele não é difícil de aprender, mas boa parte das consultorias que eu pego,
[09:51 - 09:56] boa parte do que eu vejo, os alunos com problema, que eu acompanho nos grupos, que as pessoas têm problemas,
[09:57 - 10:00] é porque elas não fizeram ali o fundamento, não fizeram o beabá dele,
[10:01 - 10:04] que é o que eu vou ensinar pra vocês nesse curso e no próximo.
[10:04 - 10:07] Então, por isso que é importante, pessoal, que vocês prestem pouquinho atenção,
[10:07 - 10:09] porque vocês vão ver que ele é muito intuitivo.
[10:10 - 10:16] Eu arrisco dizer que um ou dois dias de uso do NHN, você já consegue dominar boa parte dele.
[10:16 - 10:20] Se você tiver esse treinamento, se você tiver essa boa base,
[10:21 - 10:25] esse bom fundamento, eu tenho certeza que em menos de uma semana,
[10:25 - 10:31] você já consegue se sentir confiante em pegar trabalhos pra fazer com o NHN.
[10:31 - 10:34] Eu já vivi isso aí na prática, tá, gente?
[10:34 - 10:38] De viver na prática as pessoas em uma semana, já ficando confiantes, já pegando projetinho pra fazer.
[10:39 - 10:41] Então, assim, é uma ferramenta fantástica.
[10:41 - 10:43] Eu, Luiz, tá, gente?
[10:43 - 10:44] Olha só, tô falando de mim aqui.
[10:45 - 10:48] Se eu fosse começar hoje, eu começaria com isso daqui.
[10:49 - 10:51] Eu começaria com no code, com certeza.
[10:51 - 10:53] Eu faria um curso de programação.
[10:54 - 10:55] Eu acho que é muito válido fazer um curso de programação,
[10:56 - 10:57] não pra que você esteja um programador,
[10:57 - 11:00] mas pra que você desbloqueie algumas coisas na sua cabeça.
[11:01 - 11:03] Tá, mas eu iria pra esse universo de integração,
[11:03 - 11:05] esse universo no code, low code aqui.
[11:06 - 11:09] Porque aqui, pessoal, você não vai fazer tudo, tá, gente?
[11:09 - 11:11] Vamos ser realistas aqui, tá?
[11:12 - 11:14] Mas 90% você faz.
[11:14 - 11:16] Hoje, pessoal, hoje na minha realidade aqui,
[11:17 - 11:18] eu tenho essas duas empresas,
[11:18 - 11:19] eu tenho a PowerTik, eu tenho a Promovweb.
[11:20 - 11:22] Eu tenho integração pra tudo.
[11:23 - 11:26] O meu dia, hoje, pessoal, é ficar olhando pra tela.
[11:26 - 11:27] Não é mais ficar mexendo na tela.
[11:28 - 11:31] Então, eu só tenho que olhar se as coisas funcionaram,
[11:31 - 11:32] porque as coisas vão funcionar sozinho.
[11:33 - 11:35] Então, o NITN, ele chega nesse grau.
[11:35 - 11:37] Luiz, a minha operação é gigante, cara.
[11:37 - 11:38] Você pode ter certeza.
[11:38 - 11:40] Você consegue fazer muita coisa com ele.
[11:41 - 11:42] Luiz, a minha operação ainda é pequena.
[11:43 - 11:44] Maravilhoso.
[11:44 - 11:45] Você vai liberar muito tempo da sua vida
[11:45 - 11:47] em coisas repetitivas,
[11:47 - 11:49] porque você vai conseguir vir aqui
[11:49 - 11:50] e vai automatizar.
[11:50 - 11:52] Então, pessoal, faz com carinho,
[11:52 - 11:53] faz com atenção,
[11:53 - 11:56] olhe pra NITN como uma ferramenta
[11:56 - 11:58] que possivelmente vai ser
[11:58 - 12:00] uma ótima fonte de renda pra você.
[12:01 - 12:03] É uma ferramenta que ela não vai defasar
[12:03 - 12:06] e o conhecimento que você vai ter de NITN
[12:06 - 12:09] vai ajudar muito você a utilizar outras ferramentas,
[12:10 - 12:11] porque ele não é tão limitado.
[12:12 - 12:13] As outras são bem limitadas.
[12:13 - 12:15] Esse daqui não é tão limitado.
[12:15 - 12:19] Então, você já vai começar aprendendo
[12:19 - 12:22] no modo hard já, vamos dizer assim, sabe?
[12:22 - 12:23] E quando você vai pro mais fácil,
[12:23 - 12:24] fica tudo mais fácil.
[12:25 - 12:26] Então, eu acho que vale muito a pena, pessoal.
[12:26 - 12:28] Se você tem aí, olha Luiz,
[12:28 - 12:29] tem na minha equipe aqui um rapaz,
[12:29 - 12:31] uma menina que ele quer aprender a mexer,
[12:32 - 12:33] é o NITN, pessoal.
[12:33 - 12:33] É o NITN.
[12:34 - 12:35] Faz esse curso.
[12:35 - 12:36] Começa desde o começo aqui comigo
[12:36 - 12:39] pra que vocês consigam entender melhor
[12:39 - 12:39] a ferramenta,
[12:40 - 12:42] esse beabac da ferramenta,
[12:42 - 12:44] porque vocês vão ver que é muito simples
[12:44 - 12:46] e com uma boa base
[12:46 - 12:48] vocês conseguem ir bem longe
[12:48 - 12:49] aí com a ferramenta, tá bom?

---

## 📄 Transcrição Integral Contínua

Olá, bem-vindo ao curso de Fundamentos do N8N. Pessoal, nesse curso aqui, eu vou passar com vocês pelos primeiros passos mesmo com a ferramenta, tá bom?
É um curso voltado para o público totalmente iniciante, tá? Se você já usa o N8N, fala assim, Luiz, meu tempo está curto aqui, cara.
Olha, pessoal, eu até vou desculpar e vou falar para a gente, beleza, esse curso eu não preciso fazer, tá bom?
Mas eu gosto de fazer, eu acho que é sempre bom vocês fazerem esses cursos mesmo já sabendo, porque sempre tem uma coisinha ou outra ali que passa,
que às vezes é importante que vocês entendam, tá? Mas é um curso muito mais voltado para o público iniciante, tá bom?
Esse módulo aqui específico é para isso, então, se você nunca viu o N8N, esse curso aqui é para você, para poder pegar desde o comecinho,
para que não fique dúvidas de como que a ferramenta funciona, tá?
O nosso curso para o meu, pessoal, ele vai ser progressivo, então, cada módulo que vocês fizerem, eu vou aumentando um pouquinho a dificuldade,
eu vou aumentando um pouquinho a complexidade e vou mostrando para vocês mais opções, tá?
O N8N, ele não é uma ferramenta difícil, tá gente? Assim, eu posso dizer para vocês,
que dessa ferramenta que a gente tem aqui, ele é uma das mais simples.
A questão maior é que você tem que ter uma lógica para utilizar ele, tá?
Então, a ferramenta em si, ela é tranquila.
A maior questão aqui é como que você entendeu como é que ela funciona e como que você vai resolver o seu problema nela, tá?
Então, o objetivo desse curso, pessoal, esse curso básico aqui, é trazer para vocês esses fundamentos,
para que vocês possam utilizar cada vez melhor a ferramenta, que eu tenho certeza que isso aqui é um universo sem fim, pessoal.
Aqui você pode montar o workflow a vida inteira, você pode viver isso daqui,
que cada dia que passa aparece mais e mais situações para que vocês possam desenvolver, tá gente?
E o N8N, pessoal, falando um pouco da ferramenta, eu gosto muito desse slogan aqui, pessoal,
porque assim, eu que faço conteúdo, a gente tenta criar blog, vídeo para o YouTube,
a gente tenta criar ali uma chamadinha que vai chamar a atenção da pessoa, né?
Esse aqui, para mim, é o melhor de todos.
Eu não uso ele, porque todo mundo sabe que já é deles, né?
Mas, se eu tivesse um pouco menos de vergonha, eu usaria.
Aqui, ó, construa automações complexas, 10 vezes mais rápido, sem ter que ficar brigando com a API.
Pessoal, perfeito isso daqui.
Para quem nunca usou o N8N, não imagina para que serve o N8N assim, pessoal.
Antes dele, a gente usava esse cara aqui, ó.
O Zapier.
O Zapier, ele reinou por muito tempo, muito tempo, pessoal.
Eu fui um que, quando comecei a trabalhar com automação, comecei a trabalhar aqui com sistemas,
eu corri aqui para o Zapier, tá?
Vou dizer para vocês que eu corri para ele.
Depois dele, temos esse cara aqui, ó, que era o antigo Integromat e que virou Make, tá?
Então, esse cara aqui também, tá?
Esse Make aqui.
O Zapier, ele sempre foi muito caro.
O Make sempre foi muito simples.
Então, a gente não tinha, assim, ou você, se você precisasse de algo mais poderoso,
você tinha que pagar muito para o Zapier.
O mesmo valia para o Make.
Ele tem um plano aqui, né?
Então, de acordo com o plano que você pega, ó, você pode rodar 10 mil vezes, você pode rodar 20 mil vezes.
Pessoal, nesses, vamos colocar aí uns 3 anos que eu fiquei, de 2016, 3 não, mais.
De 2016 até 2020, nesses 4 anos aí, pessoal, era uma briga sem fim.
Porque ou eu tinha que falar para o cliente que era muito caro, ou acontecia o pior,
que era o cliente pegar um plano mais básico e você ter que se virar para fazer as coisas funcionarem.
Então, você tinha pouca execução, você tinha pouco espaço para trabalhar e tinha que ir lá e fazer a coisa acontecer.
Eu tinha que conectar o meu Maltic no meu HubSpot.
Isso aí, pessoal, limitou muito a gente.
Quem aqui conhece alguém que trabalha nessa área e que era nessa época?
Quando eu conheci o NHN, a primeira coisa que eu conheci o NHN, que eu fiquei de queixo caído,
é que eu ia poder utilizar uma integração sem ter limite.
Porque uma coisa, pessoal, aqui, por exemplo, vocês estão vendo aqui na tela dele, né?
Ele tem esse videozinho que fica rodando aqui na tela.
Cada componentezinho desse daqui, pessoal, no Zapier e no Make, ele conta como crédito.
Então, eu pus esse, eu pus o Google Sheets, eu pus...
Cada um dele me comia um crédito.
Então, eu tinha que montar um negócio pensando assim, eu tenho que consumir o menor número de créditos possível.
Então, você sempre trabalhava de uma maneira limitada.
Sempre, pessoal, era muito limitado isso daqui.
Esse mercado aqui, pessoal, ele não...
É uma categoria chamada IPAS.
IPAS.
Integration Platform as a Service.
Essa categoria aqui, pessoal, ela sempre foi vista...
Se vocês pesquisarem aí, vocês vão achar muitos artigos de sites famosos,
vocês vão achar muitas empresas falando que é a categoria do futuro.
Porque hoje as empresas precisam integrar.
Não importa o quê, você vai encontrar muita, muita, muita coisa que precisa ser integrada em uma empresa.
Então, você tem o desejo do mercado para uma ferramenta,
Vocês têm a ferramenta, só que você tinha limite.
E fica caro, pessoal.
Então, quando chegou o NHN, o NHN, ele desbloqueou nesse mercado uma ideia de que fala assim,
Beleza, eu vou pagar...
Porque o NHN, pessoal, se você for usar ele pago, ele SaaS lá com o NHN mesmo,
o plano deles não cobra cada conexão aqui.
Cobra o workflow inteiro.
Então, já é muito diferente em relação aos outros.
Quando surgiu isso, pessoal, lá para o ano de 2020,
aí sim o mercado começou a olhar melhor para isso daqui.
Eu até brinco, de modelo de negócio, até hoje que eu vi, pessoal, o NHN foi o melhor.
Porque ele realmente, ele é um cara open source que conseguiu dar uma sacudida no mercado.
Então, assim, olha o poder que tem essa ferramenta aqui.
E o legal nele, pessoal, o que eu mais gostei nele era isso.
Eu posso montar os meus fluxos de automação sem eu ter que ficar preocupado de quantos conectores tem ali.
No open search dele, que é o que a gente vai usar aqui no curso, não tem limite.
Se eu quiser montar um workflow com 10 componentes, eu vou poder rodar eles o quanto eu quiser.
Eu não tenho lá aqueles créditos contando, olha, você tem 10 mil.
Agora você tem 9.700.
Ó, agora tem 9.200.
Você ficava, gente, acabou o mês e estou no meio do mês e não tenho mais crédito.
Então, pessoal, isso aí pode, para quem não é dessa área, pode falar assim,
pô, Luiz, mas é só você ir lá e fazer um upgrade.
É muito caro, pessoal.
Eu já peguei operação de Maltic, que o valor do Zapper era 4 vezes mais alto do que o valor do próprio Maltic.
E o coração do negócio era o Maltic, não era o Zapper.
Então, assim, o NHN, pessoal, ele resolve, ele é muito poderoso.
Eu não vou entrar nessa parte de mérito, porque ele é muito poderoso,
mas ele conseguiu virar a chavinha desse mercado aí.
E de lá para cá, ficou muito mais popular essa questão de EPS.
As plataformas tiveram que melhorar os planos, o Integromat virou Make.
Eles tiveram que se mexer.
O NHN realmente mexeu com esse mercado aí, tá, pessoal?
Então, é uma ferramenta fantástica, tá bom?
E aqui, pessoal, aqui entra uma coisa do NHN que não é que eu não gosto.
E aqui eu discordo, é diferente.
Eles falam que aqui, ó, você vai dar poder para as pessoas técnicas.
Eu discordo no seguinte, pessoal, eu sou um cara técnico, sou programador,
eu sou formado nessa área, trabalho 20, mais de 20 anos nessa área.
Então, eu entro nessa estatística deles aí, tá?
Mas como eu também sou consultor, eu sou instrutor, eu faço as minhas consultorias,
as mentorias, eu vejo que quem não é técnico também consegue utilizar, pessoal.
E eu fico impressionado.
Porque esse mercado aqui, pessoal, ele sempre foi uma reserva de mercado.
Eu, como programador, eu usava isso daqui e falava, beleza, isso aqui vai ajudar muito
a eu a utilizar, a resolver um problema.
Só que eu sabia que o meu cliente lá não estava interessado nisso daqui.
Pessoal, eu não sei se foi a pandemia que mudou, porque a pandemia mudou muito o nosso comportamento.
Mas, de lá pra cá mudou muita coisa.
Muita coisa, pessoal.
E isso aqui mudou.
As pessoas comuns, que não são as pessoas técnicas, elas querem resolver os seus próprios problemas hoje.
Então, o NHN, ele é um dos caras que permitem isso.
Eu faço consultoria, pessoal, com gente que está empacado em alguma coisa.
Então, o cara conseguiu instalar o NHN, até mesmo com aluno aqui, com quem me acha pelo YouTube.
Ele tem lá o NHN funcionando, ele tem um montão de workflow pronto, mas ele travou alguma coisa ali.
Só que você vai ver, pessoal, você fala assim, nossa, o cara travou nisso daqui, beleza.
Tem algumas coisas que são muito mais técnicas mesmo.
Mas quando você olha a quantidade de coisas que ele já fez, a quantidade de coisas que está rodando,
por um cara, pessoal, que não é programador, ele não é da área, mas ele conseguiu entender a regra do jogo.
Então, é legal, pessoal, porque o NHN, ele traz essa facilidade pra vocês.
O que eu falei pra vocês, ele não é difícil de aprender, mas boa parte das consultorias que eu pego,
boa parte do que eu vejo, os alunos com problema, que eu acompanho nos grupos, que as pessoas têm problemas,
é porque elas não fizeram ali o fundamento, não fizeram o beabá dele,
que é o que eu vou ensinar pra vocês nesse curso e no próximo.
Então, por isso que é importante, pessoal, que vocês prestem pouquinho atenção,
porque vocês vão ver que ele é muito intuitivo.
Eu arrisco dizer que um ou dois dias de uso do NHN, você já consegue dominar boa parte dele.
Se você tiver esse treinamento, se você tiver essa boa base,
esse bom fundamento, eu tenho certeza que em menos de uma semana,
você já consegue se sentir confiante em pegar trabalhos pra fazer com o NHN.
Eu já vivi isso aí na prática, tá, gente?
De viver na prática as pessoas em uma semana, já ficando confiantes, já pegando projetinho pra fazer.
Então, assim, é uma ferramenta fantástica.
Eu, Luiz, tá, gente?
Olha só, tô falando de mim aqui.
Se eu fosse começar hoje, eu começaria com isso daqui.
Eu começaria com no code, com certeza.
Eu faria um curso de programação.
Eu acho que é muito válido fazer um curso de programação,
não pra que você esteja um programador,
mas pra que você desbloqueie algumas coisas na sua cabeça.
Tá, mas eu iria pra esse universo de integração,
esse universo no code, low code aqui.
Porque aqui, pessoal, você não vai fazer tudo, tá, gente?
Vamos ser realistas aqui, tá?
Mas 90% você faz.
Hoje, pessoal, hoje na minha realidade aqui,
eu tenho essas duas empresas,
eu tenho a PowerTik, eu tenho a Promovweb.
Eu tenho integração pra tudo.
O meu dia, hoje, pessoal, é ficar olhando pra tela.
Não é mais ficar mexendo na tela.
Então, eu só tenho que olhar se as coisas funcionaram,
porque as coisas vão funcionar sozinho.
Então, o NITN, ele chega nesse grau.
Luiz, a minha operação é gigante, cara.
Você pode ter certeza.
Você consegue fazer muita coisa com ele.
Luiz, a minha operação ainda é pequena.
Maravilhoso.
Você vai liberar muito tempo da sua vida
em coisas repetitivas,
porque você vai conseguir vir aqui
e vai automatizar.
Então, pessoal, faz com carinho,
faz com atenção,
olhe pra NITN como uma ferramenta
que possivelmente vai ser
uma ótima fonte de renda pra você.
É uma ferramenta que ela não vai defasar
e o conhecimento que você vai ter de NITN
vai ajudar muito você a utilizar outras ferramentas,
porque ele não é tão limitado.
As outras são bem limitadas.
Esse daqui não é tão limitado.
Então, você já vai começar aprendendo
no modo hard já, vamos dizer assim, sabe?
E quando você vai pro mais fácil,
fica tudo mais fácil.
Então, eu acho que vale muito a pena, pessoal.
Se você tem aí, olha Luiz,
tem na minha equipe aqui um rapaz,
uma menina que ele quer aprender a mexer,
é o NITN, pessoal.
É o NITN.
Faz esse curso.
Começa desde o começo aqui comigo
pra que vocês consigam entender melhor
a ferramenta,
esse beabac da ferramenta,
porque vocês vão ver que é muito simples
e com uma boa base
vocês conseguem ir bem longe
aí com a ferramenta, tá bom?
