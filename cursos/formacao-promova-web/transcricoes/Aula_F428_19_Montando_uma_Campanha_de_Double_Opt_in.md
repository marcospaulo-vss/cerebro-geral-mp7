---
tipo: transcricao-aula
curso: Formação - Promova Web
especialista: Luiz Eduardo Oliveira Fonseca (Promovaweb)
modulo: "05. Automação de Marketing"
submodulo: "1.04 - Automação de Campanhas do Mautic"
tag: "#F428"
message_id: 430
tamanho_mb: 266.35
atualizado: 2026-10-19
---

# #F428 19. Montando uma Campanha de Double Opt-in

- **Curso:** [[cursos/formacao-promova-web/CURSO|Formação - Promova Web (Luiz Eduardo Fonseca)]]
- **Módulo:** `05. Automação de Marketing` | **Submódulo:** `1.04 - Automação de Campanhas do Mautic`
- **Tamanho do Arquivo Original:** `266.35 MB`
- **Cérebro de Referência:** [[cerebros_referencias/Luiz_Eduardo_Promovaweb/PERFIL_E_FRAMEWORKS|Dossiê Promovaweb]]
- **Voltar ao Índice:** [[cursos/formacao-promova-web/00_INDICE_FORMACAO_PROMOVA_WEB|Índice de Aulas]]

---

## ⏱️ Transcrição Detalhada com Carimbos de Tempo

[00:00 - 00:26] Quem tiver alguma dúvida aí, fica à vontade. Hoje é uma aula prática, né? Mas a gente vai mostrar para vocês como fazer aqui um double opt-in, o famoso double opt-in. Mas primeiro eu tenho que explicar o que é o opt-in. Todos vocês aqui entendem o que é um opt-in e o que é o double opt-in? Ou não faz a menor ideia?
[00:28 - 00:29] Você conhece o Rosi?
[00:32 - 00:32] Conheço, sim.
[00:32 - 00:51] O Tiago também, né? É assim, pessoal, pelas regras, a pessoa tem que pedir para poder fazer parte da sua lista. Então, pela regra, eu tenho que abrir um site, abrir um formulário, abrir alguma coisa ali e fazer parte da lista, né?
[00:51 - 00:53] Tem que me inscrever lá.
[00:53 - 00:55] Só que o que acontece, né?
[00:55 - 01:01] Aí, só isso, geralmente, não é o suficiente, né?
[01:01 - 01:07] Para que você possa considerar aquela pessoa como um contato viável, vamos dizer assim.
[01:09 - 01:09] Então, o que acontece?
[01:10 - 01:12] Inventar o tal do opt-in, né?
[01:12 - 01:15] Da pessoa ir lá e solicitar, ela vai lá e preenche o e-mail.
[01:16 - 01:20] Só que acontece, um bot pode fazer isso também.
[01:20 - 01:24] O concorrente, se eu, pode fazer isso também.
[01:24 - 01:26] E aí, avançou, né?
[01:26 - 01:27] O mercado avançou.
[01:27 - 01:30] Antigamente, a gente não tinha o double opt-in, só tinha a questão do opt-in.
[01:31 - 01:33] Então, entre aspas, assim, né?
[01:33 - 01:36] Eu não deveria importar um contato na minha base, né?
[01:37 - 01:40] Ele deveria se cadastrar.
[01:41 - 01:43] Só que a gente sabe que as coisas, às vezes, não acontecem assim.
[01:43 - 01:46] Todo mundo tem uma listinha aí que quer importar.
[01:46 - 01:49] Todo mundo tem essa...
[01:49 - 01:52] Uma outra fonte de entrada de contatos, né?
[01:53 - 01:58] Então, o opt-in, com o tempo, ele se mostrou um sistema um pouco ineficaz, né?
[01:58 - 02:00] De medir qualidade, vamos dizer assim.
[02:00 - 02:06] Ainda mais quando a gente começou a falar aí de inbound marketing, né?
[02:06 - 02:08] De marketing de conteúdo, essas coisas, né?
[02:08 - 02:13] Que daí a pessoa entrava num site, ela se empolgava lá com o artigo e ela se inscrevia.
[02:14 - 02:18] Só que aquilo ali, ela se inscrevia por se inscrever, né?
[02:18 - 02:23] Então, o custódio falava assim, nossa, Luiz, olha, entrou aqui 100 pessoas no meu malto aqui hoje.
[02:26 - 02:29] O custódio, como já está há bastante tempo no mercado, ele não vai enxergar
[02:29 - 02:32] enxergar como 100 oportunidades de negócio.
[02:33 - 02:38] Mas com o tempo, o pessoal foi começando a observar as coisas assim.
[02:38 - 02:42] Entrava alguém na base, você já achava que ia vender, né?
[02:42 - 02:45] Até hoje tem muita gente que enxerga as coisas assim.
[02:45 - 02:48] Só que o mercado não gira desse jeito, né?
[02:49 - 02:52] E quando começou a ficar mais na moda, o inbound, né?
[02:52 - 02:58] Quando começou mesmo assim a ser utilizado, surgiu essa questão de você falar assim,
[02:58 - 03:00] ó, beleza, o Luiz, ele pediu o meu e-book.
[03:01 - 03:08] Só que pode ser um bot pedindo meu e-book, pode ser algum sistema de spam entrando na minha base,
[03:08 - 03:11] pode ser alguém de sacanagem colocando ali.
[03:13 - 03:18] E gerava um problema, pessoal, que é assim, se a Rose configurou o sistema dela,
[03:18 - 03:23] assim que a pessoa se cadastrar e receber o e-mail, isso a pessoa digitou errado, vai gerar um bounce.
[03:24 - 03:27] Lá atrás, era complicado a questão do bounce, né?
[03:27 - 03:29] Você tinha que ter muito menos bounce.
[03:30 - 03:32] Era muito mais rigoroso isso daí, né?
[03:33 - 03:36] Hoje ainda é bem rigoroso, mas acho que antes era pior ainda, né?
[03:36 - 03:41] Os próprios sistemas não tinham muito controle, então eles levavam o nível lá em cima, né?
[03:42 - 03:47] Aí acontece, pessoal, a Rose pediu um e-book, digitou lá GMAW,
[03:47 - 03:50] o meu maldico mandava o e-book pro GMAW, que não existe,
[03:51 - 03:55] o Amazon acusava um erro e eu perdi a pontuação com a Amazon.
[03:56 - 04:02] Então, assim, imagina que a Rose não trabalhava a qualidade da lista dela, né?
[04:02 - 04:05] O termo, usa-se o termo qualidade mesmo, né?
[04:05 - 04:08] E aí a Rose falou assim, ah, nem controlou.
[04:08 - 04:12] A Rose não controlou que aquele e-mail voltou, né?
[04:12 - 04:17] E amanhã a Rose ia pegar um artigo do site dela e ia mandar o e-mail pra mim de novo.
[04:18 - 04:22] Então eu entrei, coloquei um e-mail inválido, ela mandou um e-mail pra mim, deu bounce.
[04:23 - 04:27] Hoje ela montou um segmento, mandou o e-mail de novo pra mim, deu outro bounce.
[04:28 - 04:31] E assim ia, até o dia que a Rose perdia a conta dela.
[04:32 - 04:34] Isso aí, pessoal, foi a realidade de muitas empresas.
[04:36 - 04:38] Assim, 2016, 2017.
[04:39 - 04:45] Eu lembro, né, o começo do maldico aí, como que era difícil essa questão aí, né?
[04:46 - 04:48] E aí entrava o double opt-in, né?
[04:48 - 04:52] Então eu saí do opt-in que a pessoa entrar, ela pedir pra receber.
[04:52 - 04:54] E agora eu passei a fazer o double opt-in, que é assim.
[04:55 - 04:58] A Rose vai receber esse cadastro, né?
[04:58 - 05:00] Só que daí, o que acontece, né?
[05:00 - 05:07] A Rose recebeu o cadastro, ela manda um e-mail de volta e fala assim, ó, Luiz, eu preciso que você confirme a sua inscrição.
[05:08 - 05:13] Enquanto você não confirmar a sua inscrição, você não vai receber mais nada, nem esse e-book aqui.
[05:14 - 05:16] E era bem assim mesmo.
[05:16 - 05:17] Até hoje é assim.
[05:17 - 05:21] Então, a pessoa entra na sua base, você manda um e-mail de teste.
[05:21 - 05:23] Vamos chamar um teste, um desafio pra ela.
[05:24 - 05:25] Olha, tem que clicar aqui.
[05:25 - 05:31] Se você clicar aqui, eu vou considerar que você é uma pessoa mesmo, que você tá interessado mesmo.
[05:31 - 05:34] Aí sim a campanha da Rose ia disparar o e-book.
[05:35 - 05:38] Aí sim a Rose ia segmentar aquele contato e mandava no newsletter.
[05:39 - 05:43] Enquanto a pessoa não completasse o opt-in, a Rose não ia fazer isso daí.
[05:44 - 05:46] Vocês entenderam, pessoal, a questão do double opt-in?
[05:46 - 05:51] Você tem um e-mail intermediário, um primeiro e-mail aí, que é uma confirmação.
[05:52 - 05:53] Pegaram aqui?
[05:53 - 05:55] Por questões técnicas, né?
[05:55 - 06:01] Pra evitar da Rose cair no bounce, pra evitar da Rose perder a reputação no domínio dela.
[06:03 - 06:06] Isso, pessoal, eu ainda tô contando como é que era lá atrás.
[06:07 - 06:13] Só que passou o tempo, graças a Deus, tudo foi avançando, né?
[06:13 - 06:18] E também essa questão do bounce, do opt-in, também foi avançando, né?
[06:19 - 06:23] Então, hoje em dia, como você tem sistemas mais modernos de bounce,
[06:23 - 06:26] você tem aí o N20, e nem é questão do N20, né?
[06:26 - 06:30] O N20 ainda é novo nessa história, mas pega lá atrás, tinha o Zapper, o Make, né?
[06:30 - 06:31] O Integromat na época.
[06:32 - 06:36] Ou até mesmo quem tinha ali um dev que podia fazer,
[06:36 - 06:38] você podia fazer uma validação do e-mail.
[06:38 - 06:39] Então a Rose falou assim,
[06:39 - 06:43] Ah, Luiz, ao invés de ficar fazendo opt-in, ficar atormentando a minha base,
[06:44 - 06:48] às vezes o cara pediu o e-book, ele nem viu que eu mandei a confirmação pra ele, né?
[06:48 - 06:49] Eu vou fazer o quê?
[06:49 - 06:50] Eu vou validar o e-mail.
[06:50 - 06:53] Então eu vou receber o cadastro, eu vou lá, valido.
[06:54 - 06:59] Se validou, eu marco uma tag no cara, então eu sei que o e-mail é válido e segue o jogo.
[06:59 - 07:02] Então chegou uma época, pessoal, que esse double opt-in,
[07:03 - 07:07] ele não servia mais pra validar se a pessoa existe ou não, né?
[07:07 - 07:11] Porque é uma coisa que atrapalhava você com o seu provedor de envio, né?
[07:12 - 07:15] Então você fazia o opt-in pra se defender.
[07:15 - 07:18] E foi assim por um bom tempo.
[07:19 - 07:25] Eu lembro que na pandemia, né, eu escrevo aqui, né, na Power Tick, tem muita coisa que eu rascunho, né,
[07:25 - 07:28] e eu acabo não publicando, né?
[07:28 - 07:32] E um pouquinho antes da pandemia, eu fiz um artigo que era
[07:32 - 07:34] Será que o opt-in compensa ainda?
[07:35 - 07:39] E é justamente isso, né, como os sistemas de bounce hoje estão muito mais modernos,
[07:39 - 07:41] ele manda em tempo real o webhook pra mim,
[07:42 - 07:46] como eu tenho a validação, que eu posso fazer uma validação antes de disparar o primeiro e-mail pra pessoa,
[07:46 - 07:48] será que compensa eu fazer o opt-in?
[07:49 - 07:52] Será que ainda compensa eu, a Rose, pedir um e-book,
[07:52 - 07:55] eu mandar um e-mail pra Rose que não é o e-book,
[07:55 - 08:00] pedir pra Rose clicar num link pra daí disparar o e-mail do e-book pra ela?
[08:01 - 08:03] Será que ainda compensa fazer essa jornada aí?
[08:04 - 08:08] Eu acho que ainda continua uma discussão filosófica esse negócio.
[08:08 - 08:09] Fica.
[08:09 - 08:11] E assim, eu lembro que ele me deu um...
[08:11 - 08:12] Assim, eu recebo...
[08:12 - 08:14] Quando eu mando por e-mail, né,
[08:14 - 08:16] eu tive uma época que mandava muito e-mail pra base.
[08:16 - 08:19] Hoje eu mando menos, né, mas eu vou voltar e enviar de novo.
[08:20 - 08:21] Porque é o nosso ciclo aqui, né,
[08:21 - 08:25] o ciclo do final do ano, ele é mais ativo do que o ciclo do começo do ano.
[08:26 - 08:28] Aí acontece, eu tive um monte de respostas.
[08:28 - 08:29] Luiz, você tá ficando louco?
[08:30 - 08:31] Que é o que o Todd falou.
[08:32 - 08:34] Aquela história, será que eu faço isso ou não faço isso?
[08:35 - 08:39] Eu tive um rapaz que me respondeu, que até, assim, eu achei legal,
[08:39 - 08:41] que ele me deu uma nova abordagem.
[08:42 - 08:44] Eu ainda tava pensando em questão técnica.
[08:45 - 08:50] Em questão técnica, eu podia resolver com a validação e o bounce,
[08:50 - 08:52] esses bounces modernos por webhook.
[08:52 - 08:58] Ele falou assim, ó, Luiz, eu faço o opt-in pra medir a pessoa.
[08:58 - 09:01] Porque daí, assim, deixou de ser, então, uma validação técnica,
[09:01 - 09:06] se a Rose existe ou não existe, eu passei a medir um interesse real da Rose.
[09:07 - 09:10] Então ele falou assim, ó, Luiz, o cara que ele, pelo menos,
[09:10 - 09:13] confirma um opt-in, ele dá um passo pra mim.
[09:14 - 09:17] O cara que nem quis perder tempo, ele pediu o e-book,
[09:17 - 09:20] mas não valeu nem a pena pra ele confirmar o meu e-mail,
[09:21 - 09:23] eu prefiro ter uma ressalva em relação a ele.
[09:24 - 09:25] A minha linha é essa daí.
[09:26 - 09:27] Eu também comprou essa linha.
[09:28 - 09:32] Aí eu acabei, é a linha do custódio, né?
[09:32 - 09:33] Eu acabei pensando nisso.
[09:33 - 09:34] Nossa, mudou, né?
[09:34 - 09:39] Mudou o mesmo sistema, a tecnologia avançou, resolveu ele,
[09:39 - 09:44] mas ele continuou mais como um teste mesmo pra pessoa.
[09:45 - 09:48] Isso é pra pensar, pessoal, hoje, eu sempre falo disso,
[09:48 - 09:50] porque eu tô sempre vendo isso daí, né?
[09:50 - 09:53] O maior problema de entrega de e-mail hoje
[09:53 - 09:55] é isso que o custódio falou,
[09:55 - 09:57] aquela linha do custódio, essa linha que eu expliquei pra vocês.
[09:58 - 10:00] A gente não quer saber se a pessoa tá interessada mesmo
[10:00 - 10:02] em receber o e-mail.
[10:02 - 10:06] E você gera dois problemas, pelo menos dois problemas.
[10:06 - 10:08] O primeiro, que eu acho que é o pior,
[10:08 - 10:11] é que você alimenta uma expectativa que não é real.
[10:12 - 10:15] Então, nossa, eu tenho 500 pessoas aqui,
[10:15 - 10:17] você acha que as 500 pessoas vão abrir o e-mail,
[10:17 - 10:20] as 500 pessoas vão interagir com aquilo ali.
[10:20 - 10:24] E não é, é uma fatia pequena só que vai interagir com isso daí.
[10:24 - 10:28] E o segundo é a questão, aí entra a questão técnica, né?
[10:28 - 10:32] Eu mandei 500 e-mails pra uma galera que eu mais ou menos já sabia
[10:32 - 10:36] que tinha no máximo 50 que ia interagir.
[10:37 - 10:39] Então, eu queimei 450 envios.
[10:40 - 10:42] É lógico que o envio é muito barato,
[10:42 - 10:46] a questão financeira só vai valer aí pra um envio muito grande,
[10:46 - 10:48] mas tem a questão da reputação, né?
[10:48 - 10:52] Se você mandar pouco e-mail e todo mundo interage,
[10:52 - 10:53] aumenta a sua reputação.
[10:53 - 10:57] Se você mandar muito e-mail e aquele mesmo pouco interage,
[10:57 - 11:00] diminui a sua reputação.
[11:00 - 11:01] Então, o opt-in, pessoal,
[11:01 - 11:04] ele deixou de ser essa validação da pessoa,
[11:04 - 11:06] do contato, né, da técnico,
[11:07 - 11:09] e passou a ser uma validação da própria pessoa,
[11:09 - 11:10] do interesse da pessoa.
[11:11 - 11:13] Se o custódio marcou lá que quer fazer um webinar,
[11:15 - 11:15] o webinar, pessoal,
[11:15 - 11:17] se a gente for parar pra pensar, assim,
[11:17 - 11:19] a Rose, que produz material também.
[11:20 - 11:22] Eu tenho aqui uma estrutura que eu montei,
[11:23 - 11:24] eu tenho os meus horários da minha agenda,
[11:24 - 11:26] eu tenho a minha rotina aqui.
[11:26 - 11:29] Eu vou parar pra falar uma hora de um assunto
[11:29 - 11:32] que eu tenho certeza que em outros lugares
[11:32 - 11:34] cobraria muito caro pra resolver pra ele.
[11:35 - 11:37] E eu vou falar ali de graça com a galera,
[11:37 - 11:39] porque faz parte da minha estratégia
[11:39 - 11:40] atrair a comunidade.
[11:41 - 11:44] Se não vale a pena pro cara confirmar
[11:44 - 11:45] a inscrição dele,
[11:46 - 11:48] qual é o valor que ele dá praquilo ali?
[11:49 - 11:50] Eu sei o valor que tem.
[11:51 - 11:52] Agora, se o custódio vai ser custódio.
[11:52 - 11:53] Eu vou fazer um webinar,
[11:53 - 11:54] a gente vai fazer essa semana um webinar
[11:54 - 11:57] com o pessoal ali do grupo ali
[11:57 - 11:59] sobre como é que você trabalha
[11:59 - 12:01] com a questão do e-commerce subscription,
[12:01 - 12:03] com o e-commerce membership,
[12:03 - 12:04] com a galera que usa, né?
[12:04 - 12:06] Não tem material disso.
[12:06 - 12:06] Não tem.
[12:07 - 12:08] Eu pesquisei pra poder ver alguma referência,
[12:08 - 12:09] eu não achei material.
[12:10 - 12:12] Eu achei como é que manipula a API.
[12:12 - 12:15] Não achei como é que faz toda a manipulação.
[12:15 - 12:17] Então, a gente vai ser praticamente
[12:17 - 12:18] o primeiro a fazer material nisso daí.
[12:20 - 12:21] Será?
[12:21 - 12:25] Se pro custódio não valeu nem a pena confirmar,
[12:26 - 12:27] será que eu vou alimentar uma expectativa
[12:27 - 12:29] que o custódio vai comprar o meu curso?
[12:31 - 12:32] Entendeu a questão?
[12:32 - 12:34] Custódio, você usa a mesma abordagem, né?
[12:34 - 12:36] Assim, do interesse da pessoa, né?
[12:37 - 12:38] Se ela não fez nem aquilo,
[12:39 - 12:41] eu nem crio expectativa com ela, né?
[12:41 - 12:42] Mais ou menos isso, né?
[12:42 - 12:44] Exatamente, Luiz.
[12:44 - 12:46] No começo, eu achava também,
[12:46 - 12:49] eu entrava naquela expectativa falsa.
[12:49 - 12:51] Não por falta de experiência, porque eu já conhecia,
[12:51 - 12:53] porque a minha área sempre foi vendas.
[12:53 - 12:57] Mas eu, no começo, eu alimentava aquela expectativa
[12:57 - 13:01] de criar bases de contatos grandes
[13:01 - 13:03] e achando que isso ia valer a pena.
[13:03 - 13:06] E depois, com o tempo, você vai vendo que não.
[13:07 - 13:09] Em termos de e-mail, é lead engajado.
[13:10 - 13:14] Não interessa a quantidade, tem que ter qualidade de engajamento.
[13:14 - 13:16] O canal só estava perdendo tempo e se iludindo.
[13:18 - 13:21] E, assim, isso aí é um problema que quem for trabalhar,
[13:22 - 13:24] ah, Luiz, eu vou trabalhar por conta própria,
[13:24 - 13:26] ou na empresa que eu trabalho aqui, vocês vão ter.
[13:27 - 13:29] E quem trabalha para cliente, né?
[13:29 - 13:30] Vai ter mais ainda, né, Gustavo?
[13:30 - 13:31] Daí é em escala, né?
[13:32 - 13:35] Porque vai chegando gente, vai chegando...
[13:35 - 13:36] Hoje não entrou aqui o Adonis, né?
[13:36 - 13:38] O Adonis trabalha com tráfego.
[13:38 - 13:40] Então, vai entrando gente no formulário ali,
[13:40 - 13:42] mas, assim, eu tenho que testar aquele cara.
[13:43 - 13:45] Talvez aquela empolgação dele de falar,
[13:45 - 13:46] nossa, legal, né, tudo.
[13:47 - 13:48] E eu vendo um produto que é o curso gravado,
[13:48 - 13:49] que é o curso em vídeo.
[13:50 - 13:50] O cara entrou.
[13:51 - 13:54] Se ele quer fazer um vídeo, se é gratuito aquele vídeo,
[13:55 - 13:58] ele não compensou para ele nem confirmar
[13:58 - 14:01] a presença ali no conteúdo que é gratuito,
[14:01 - 14:04] quanto mais nem escapago, né?
[14:04 - 14:06] Então, o opt-in, pessoal,
[14:06 - 14:10] enxerguem hoje o opt-in como um item, assim,
[14:11 - 14:12] como é que eu vou dizer para vocês, assim,
[14:12 - 14:13] de qualidade.
[14:14 - 14:16] Não mais de qualidade de entrega,
[14:16 - 14:17] mas de qualidade da base, né?
[14:18 - 14:19] A par da entrega,
[14:19 - 14:21] hoje você tem outros meios de fazer, né?
[14:21 - 14:24] Aqui no sistema, no app PowerT,
[14:24 - 14:25] que tem um curso gravado do e-mail first,
[14:26 - 14:28] como é que você faz uma validação simples,
[14:29 - 14:31] gratuita ali pelo API do e-mail first?
[14:31 - 14:34] Então, é só assistir lá um curso, assim,
[14:34 - 14:35] de menos de uma hora.
[14:35 - 14:37] Você cria um token para você,
[14:37 - 14:39] você pega o workflow lá e funciona.
[14:40 - 14:41] Essa parte aí é importantíssima,
[14:41 - 14:44] mas enxerguem o opt-in não mais como isso.
[14:45 - 14:46] Eu quero ver o custódio.
[14:46 - 14:47] Será que o custódio...
[14:47 - 14:48] Eu quero vender um produto custódio,
[14:48 - 14:49] que é um vídeo.
[14:50 - 14:52] Eu vou dar um vídeo de graça para ele,
[14:53 - 14:54] mas eu quero que ele confirme.
[14:54 - 14:57] Se ele não confirmou,
[14:57 - 14:58] a minha expectativa com o custódio
[14:58 - 15:00] já caiu em relação à venda.
[15:01 - 15:03] O que é diferente, por exemplo, da Sara.
[15:03 - 15:05] A Sara entrou, preencheu o formulário,
[15:05 - 15:06] eu mandei um e-mail para ela,
[15:07 - 15:09] ela foi lá, ela confirmou, né?
[15:09 - 15:09] Então, assim,
[15:09 - 15:10] a minha expectativa com a Sara,
[15:10 - 15:11] eu mantei para...
[15:11 - 15:13] Opa, o interesse que ela teve comigo
[15:13 - 15:16] foi maior do que o do custódio.
[15:16 - 15:17] Então, eu não posso dizer
[15:17 - 15:19] que os dois são iguais, né?
[15:19 - 15:20] Então, pessoal,
[15:20 - 15:23] entendam o processo de opt-in como isso, né?
[15:23 - 15:26] E você faz isso geralmente, né?
[15:26 - 15:27] E aí entra uma outra questão
[15:27 - 15:28] que eu também acho que o custódio
[15:28 - 15:30] pode me ajudar também aí,
[15:30 - 15:33] que é também aquela questão filosófica, né?
[15:33 - 15:34] O custódio do...
[15:34 - 15:37] Assim, eu vendo basicamente três produtos.
[15:38 - 15:40] Hoje a PowerChic tem a consultoria,
[15:41 - 15:43] que a gente está indo para um caminho mais...
[15:43 - 15:44] uma consultoria mais contínua.
[15:45 - 15:47] Eu tenho agora esse produto
[15:47 - 15:50] que vai ser eterno, vamos dizer, né?
[15:50 - 15:51] Que são os treinamentos, né?
[15:51 - 15:53] Então, a gente vai estar sempre fazendo, né?
[15:53 - 15:55] Então, o negócio que eu vou ter uma gravação,
[15:55 - 15:56] eu vou acumular muito conteúdo,
[15:56 - 15:57] mas eu vou estar sempre fazendo.
[15:58 - 15:59] E eu tenho a hospedagem.
[15:59 - 16:01] Então, eu tenho três tópicos.
[16:01 - 16:02] Eu tenho três assuntos.
[16:03 - 16:05] E eu não posso considerar, pessoal,
[16:05 - 16:08] que a Sara, ela é interessada nos três.
[16:09 - 16:11] A Sara, ela está aqui por um motivo.
[16:11 - 16:13] O custódio está aqui por um motivo, né?
[16:13 - 16:16] Eu tenho um cliente que entra aqui
[16:16 - 16:18] e eu tenho um cliente que vê a gravação.
[16:19 - 16:22] Eu tenho que ter essa noção, né?
[16:22 - 16:23] De quem é o cara que vê a gravação
[16:23 - 16:25] e quem é o cara...
[16:25 - 16:25] Por exemplo, a gente...
[16:25 - 16:27] Eu tenho uma média hoje
[16:27 - 16:29] que eu olhei na semana passada, né?
[16:29 - 16:30] A média da semana passada
[16:30 - 16:34] foram 202 pessoas únicas
[16:34 - 16:36] que assistiram às aulas da semana passada.
[16:36 - 16:38] A média é das cinco aulas...
[16:38 - 16:39] Às dez aulas da semana passada.
[16:40 - 16:42] Mas ao vivo aqui, ó, a gente tem seis.
[16:43 - 16:45] Então, eu posso considerar,
[16:45 - 16:47] vamos dizer assim, numa avaliação,
[16:48 - 16:50] que se eu for fazer alguma coisa ao vivo,
[16:50 - 16:50] uma coisa que tem interação,
[16:52 - 16:55] vocês são mais propensos a consumir
[16:55 - 16:57] do que o restante que prefere ver gravado,
[16:58 - 16:58] prefere avançar.
[16:58 - 16:59] O Vimeo mostra, né?
[16:59 - 17:03] Todo mundo avança o treinamento lá em 1.5, sabe?
[17:04 - 17:06] O pessoal gosta de ver o conteúdo de meia hora,
[17:06 - 17:07] quer ver em 15 minutos,
[17:07 - 17:08] mas não quer estar pulando.
[17:08 - 17:09] Então, ele assiste mais rápido.
[17:10 - 17:12] Eu, particularmente, não gosto de assistir nada rápido.
[17:12 - 17:14] Eu gosto de ver pausando mesmo, assim, sabe?
[17:15 - 17:15] É o meu jeito, né?
[17:15 - 17:17] Mas tem gente que gosta de acelerar mesmo, né?
[17:18 - 17:19] Tá no ônibus ali, tá indo embora pra cá,
[17:20 - 17:21] tá no serviço, né?
[17:21 - 17:23] E consome o conteúdo em diversos lugares, né?
[17:24 - 17:26] Eu acelero duas vezes.
[17:26 - 17:29] Ah, mas ó a ansiedade, Rose.
[17:29 - 17:30] Segura o seu ansiedade aí.
[17:31 - 17:34] Eu até acelero, mas depois que...
[17:34 - 17:37] Geralmente, eu assisto o mesmo vídeo duas ou três vezes.
[17:37 - 17:39] Na verdade, é uma primeira vez que eu assisto ele normal
[17:39 - 17:43] e, posteriormente, eu posso até assistir ele acelerado.
[17:45 - 17:48] Então, assim, eu tenho que ter essa medição, né?
[17:48 - 17:50] Então, o opt-in, pessoal,
[17:50 - 17:54] ele não só você vai medir lá o primeiro interesse do custódio comigo.
[17:54 - 17:57] Então, o custódio acabou de entrar na minha base, né?
[17:57 - 17:59] E ele tá buscando o material aqui,
[17:59 - 18:02] a gente tenta fazer o material mais legal, né?
[18:02 - 18:04] Então, é um curso longo, né?
[18:04 - 18:06] A gente vai lançar alguns e-books também esse ano,
[18:07 - 18:10] grandes também, explicando mesmo o assunto, né?
[18:10 - 18:12] A gente saiu um pouco do raso,
[18:12 - 18:13] a gente quis aprofundar um pouco mais.
[18:14 - 18:15] O mal de que amadureceu, né?
[18:15 - 18:17] Quando a pergunta amadurece,
[18:17 - 18:19] eu quero buscar esses caras que são mais maduros.
[18:20 - 18:26] Então, assim, como que eu sei que o custódio tá em relação a cada um desses tópicos?
[18:27 - 18:30] Então, eu vou avaliar o cara que acabou de me conhecer
[18:30 - 18:33] e, como ele tá buscando material que é bom,
[18:33 - 18:35] eu quero que ele confirme, né?
[18:35 - 18:37] Então, essa é a minha troca, eu quero um bom contato.
[18:37 - 18:39] Eu não quero só um contato.
[18:39 - 18:41] Eu quero um bom contato.
[18:41 - 18:44] E, ao longo do tempo, pessoal, eu também tenho que conhecer ele.
[18:44 - 18:47] Ele tem que fazer um opt-in, vamos dizer assim,
[18:47 - 18:49] dos meus produtos, né?
[18:49 - 18:50] Ele tem que dar alguma indicação
[18:50 - 18:53] que ele tenha um interesse naquilo, né?
[18:54 - 18:57] Ainda mais, hoje em dia, que você vai ter um site, geralmente,
[18:58 - 19:00] ou você vai ter ali um vídeo,
[19:00 - 19:02] você vai fazer uma série de itens
[19:02 - 19:04] e você tem vários produtos que você vende.
[19:05 - 19:07] Eu não posso vender pro custódio um produto
[19:07 - 19:09] que, talvez, ele também venda, né?
[19:09 - 19:10] Que é um...
[19:10 - 19:12] Eu tenho que conhecer o custódio.
[19:12 - 19:12] Eu vou ao custódio.
[19:12 - 19:15] Ah, o custódio, ele presta consultoria.
[19:16 - 19:20] Então, geralmente, o custódio não vai contratar a minha consultoria.
[19:20 - 19:22] Mas, como eu estou sempre pesquisando tecnologia,
[19:23 - 19:26] o custódio vai me acompanhar pra aprender outras tecnologias.
[19:26 - 19:31] Então, assim, é um outro tipo de seguidor.
[19:31 - 19:33] Vamos dizer assim, ah, a Rose está começando.
[19:33 - 19:37] Então, a Rose, ela vai mesmo continuar aqui me seguindo.
[19:37 - 19:40] Eu vou entender os dois diferente, né?
[19:40 - 19:43] Se eu chegasse e falasse assim, gente, olha só, descobri aqui um sistema novo.
[19:44 - 19:45] Eu posso mandar pra Rose?
[19:46 - 19:46] Posso.
[19:46 - 19:49] Mas a chance da Rose falar assim, nossa, eu estou começando ainda.
[19:50 - 19:51] Essa eu vou pular.
[19:51 - 19:55] É maior do que a do custódio, que é justamente o que ele procura.
[19:55 - 19:56] É justamente o que ele precisa.
[19:56 - 19:59] Então, o custódio fez opt-in nesse tipo de produto meu,
[20:00 - 20:01] nesse tipo de serviço meu.
[20:01 - 20:02] A Rose não fez, né?
[20:03 - 20:06] Eu já participei, eu já fiz vários webinars e ela não participou, né?
[20:07 - 20:09] Ou então, ela até entrou lá, mas de novo, né, pessoal?
[20:09 - 20:12] Uma coisa muito pessoal, né?
[20:12 - 20:16] Ela até se inscreveu, mas na hora de confirmar, ela não confirmou.
[20:17 - 20:19] Quando você põe pra pessoa uma confirmação,
[20:20 - 20:22] é um teste que nem todo mundo passa, né?
[20:23 - 20:25] E ali você consegue medir a efetividade.
[20:25 - 20:26] Eu tenho contato?
[20:26 - 20:27] Tenho.
[20:27 - 20:30] Eu vou fazer alguma campanha pra esse contato?
[20:30 - 20:30] Vou.
[20:31 - 20:35] Mas aqueles que confirmaram, eu vou ter muito mais expectativa.
[20:35 - 20:37] Então, dos meus 10 mil contatos,
[20:38 - 20:41] eu tenho 2 mil que eu tenho uma expectativa com eles, né?
[20:45 - 20:46] É o custódio falou, né?
[20:46 - 20:47] É o N2N, né?
[20:47 - 20:48] Assim, o N2N é assim.
[20:49 - 20:50] Então, pessoal, assim,
[20:50 - 20:56] eu tenho que saber o que uma pessoa quer que uma pessoa não quer, entendeu?
[20:56 - 21:00] Por exemplo, eu vou dar um outro exemplo pra vocês de opt-in.
[21:01 - 21:03] Quando eu anunciei a Universidade de Maltic,
[21:03 - 21:05] eu mandei a Universidade de Maltic
[21:05 - 21:07] pra quem eu tenho aqui na minha segmentação
[21:07 - 21:11] que tinha em vínculo com o Maltic já há um bom tempo, né?
[21:12 - 21:14] Ou que tinha, assim, eu pulei uma faixa de tempo, né?
[21:14 - 21:16] Eu peguei assim, que era muito antigo,
[21:16 - 21:18] e eu pulei quem era o meio ali, né?
[21:18 - 21:20] Eu peguei o muito antigo e o muito novo.
[21:22 - 21:23] E de propósito, né?
[21:23 - 21:24] Eu fiz isso aí.
[21:24 - 21:26] Então, eu peguei os contatos com as antigas,
[21:26 - 21:28] peguei o custódio, o Thiago, né?
[21:28 - 21:30] Que tá há bastante tempo aqui acompanhando a gente.
[21:31 - 21:33] E também chegou na Rose, né?
[21:33 - 21:36] Chegou em várias pessoas também que tá há pouco tempo seguindo a gente.
[21:37 - 21:40] Então, assim, eu busquei esses dois.
[21:40 - 21:42] Eu falei pra eles, Universidade Maltic.
[21:43 - 21:47] A hora que eu mandei o e-mail pro meio da base, né?
[21:47 - 21:50] Aquela galera que também tinha interesse em outras coisas,
[21:51 - 21:53] me responderam, falando, Luiz, e o do N2N?
[21:54 - 21:58] Aí eu falei assim, não, mas tem no Universidade de Maltic, também tem o N2N.
[21:59 - 21:59] E teve um...
[21:59 - 22:00] Eu comentei, né?
[22:00 - 22:03] Falei, olha, vai ter assim, vai ter uma semana ali de N2N.
[22:04 - 22:06] A gente vai pegar a legal ali pra poder aprender o N2N.
[22:06 - 22:09] O cara respondeu assim, ele respondeu uma linha.
[22:09 - 22:11] Uma semana, interrogação.
[22:12 - 22:13] Acho que é pouco.
[22:13 - 22:14] Eu falei, caramba, cara.
[22:15 - 22:16] Mas por quê, pessoal?
[22:16 - 22:18] Porque pro cara que vai mexer com o Maltic,
[22:19 - 22:22] uma semana mexendo com o Maltic e o N2N é bastante tempo.
[22:22 - 22:26] Dá pra gente ver bastante coisa no mundo do Maltic.
[22:26 - 22:29] Mas ele me deu uma indicação que ele quer aprender o N2N.
[22:30 - 22:31] Ele não tá interessado no Maltic.
[22:32 - 22:34] Então, aí sim, é pouco tempo.
[22:34 - 22:38] Então, vamos dizer que esse cara, ele fez um opt-in, vamos dizer assim.
[22:38 - 22:39] Eu posso classificar ele.
[22:40 - 22:41] Ele entrou numa...
[22:41 - 22:45] Ele deu uma diretriz pra mim de um curso mais longo.
[22:45 - 22:48] Só sobre N2N, que é o que a gente vai lançar aqui.
[22:48 - 22:50] E eu recebi diversos desses.
[22:51 - 22:53] Então, pessoal, é bom você separar isso daí, né?
[22:53 - 22:55] Vamos supor assim, eu vou mandar um e-mail
[22:55 - 22:57] pra pessoas que eu identifiquei
[22:57 - 23:01] que pode ter uma relação com aquilo ali, né?
[23:01 - 23:04] O opt-in é uma maneira boa de você fazer isso.
[23:04 - 23:07] Uma maneira que eu acho legal de fazer, né?
[23:07 - 23:09] Assim, eu recebi há um tempo atrás.
[23:09 - 23:12] Eu quero depois achar esse e-mail e vou tirar um print dele.
[23:13 - 23:16] É uma empresa que eu sigo de no-code, né?
[23:16 - 23:19] E eles vão começar também a falar sobre low-code.
[23:20 - 23:22] Então, o no-code não tem código mesmo.
[23:22 - 23:25] O low-code ainda tem lá um pouquinho, né?
[23:25 - 23:27] Às vezes, um pouquinho mais, um pouquinho menos.
[23:27 - 23:30] Mas ainda tem a questão de você poder colocar um código.
[23:30 - 23:31] O no-code a gente não tem.
[23:32 - 23:34] E eu sigo eles há muito tempo já sobre no-code.
[23:34 - 23:37] Eles mandaram um e-mail com um botão
[23:37 - 23:41] dizendo, sim, também quero receber informações
[23:41 - 23:42] sobre low-code.
[23:43 - 23:44] Eu achei aquilo ali fantástico.
[23:44 - 23:46] É um opt-in que ele fez, assim...
[23:46 - 23:48] Ele fez um opt-in com uma base dele.
[23:49 - 23:50] Ele falou assim, ah, Luiz,
[23:50 - 23:52] eu falo com você sobre o no-code.
[23:53 - 23:56] Só que eu vou abrir um pouco mais meu leque aqui
[23:56 - 23:57] e também vou falar com você.
[23:57 - 24:00] Eu também vou começar a falar sobre low-code.
[24:01 - 24:02] Você quer participar disso?
[24:02 - 24:04] Gente, eu faço parte da base dele.
[24:04 - 24:07] Ele poderia muito bem começar a mandar o e-mail para mim
[24:07 - 24:08] e beleza.
[24:08 - 24:11] E assim, talvez eu não ia nem perceber, né?
[24:11 - 24:12] Mas ele quis separar.
[24:13 - 24:17] Vamos dizer assim, ele respeitou a opção da base dele,
[24:17 - 24:18] que é o opt-in, né?
[24:19 - 24:21] Então ele perguntou, olha, eu vou mudar um pouco de assunto.
[24:22 - 24:24] Você quer receber esse novo assunto
[24:24 - 24:27] ou eu continuo mandando só sobre esse outro para você?
[24:28 - 24:29] Isso aí, pessoal, aumenta o engajamento.
[24:30 - 24:33] A expectativa dele em relação à base muda.
[24:33 - 24:35] Ele pode criar um segmento de pessoas
[24:35 - 24:37] também interessadas em low-code
[24:37 - 24:40] para ele falar assim, nossa, metade da minha base
[24:40 - 24:42] tem interesse em low-code também.
[24:42 - 24:45] Eu posso criar novos cursos, novos produtos.
[24:45 - 24:47] Pode simplesmente ser um teste aquilo.
[24:47 - 24:49] Mas é esse opt-in
[24:49 - 24:51] que eu acho que falta hoje
[24:51 - 24:53] muita campanha que eu vejo, né?
[24:53 - 24:55] A galera não está preocupada com isso aí.
[24:55 - 24:57] Eles não estão se preocupando em perguntar.
[24:57 - 25:00] Ô, custódio, você quer saber sobre a N2N?
[25:00 - 25:01] Olha, é uma ferramenta fantástica.
[25:02 - 25:07] Sobre integração aí, sobre ETL.
[25:07 - 25:09] Você quer saber um pouco mais sobre ele?
[25:09 - 25:10] Você tem interesse?
[25:11 - 25:12] Sim, Luiz.
[25:12 - 25:12] Quero, né?
[25:12 - 25:15] Encaminha ele para um e-book, para um webinar
[25:15 - 25:17] só para pegar o clique, né?
[25:17 - 25:18] Ali você...
[25:18 - 25:21] Ele, para mim, fez um opt-in, né?
[25:21 - 25:22] Uma maneira de ele fazer um opt-in
[25:22 - 25:24] no assunto N2N, né?
[25:24 - 25:27] Ele poderia clicar lá, não, né?
[25:27 - 25:28] Não quero.
[25:28 - 25:30] Geralmente, você não põe o botão não, né?
[25:30 - 25:31] Você subentende.
[25:31 - 25:33] Se não aconteceu nada, é não, né?
[25:33 - 25:35] Mas você tenta buscar o sim, né?
[25:36 - 25:38] Entenderam, pessoal, essa questão aqui
[25:38 - 25:41] de você não só fazer um opt-in do contato,
[25:41 - 25:43] mas também fazer um opt-in nos assuntos?
[25:44 - 25:45] Essa questão aqui?
[25:48 - 25:49] Pegaram aqui?
[25:49 - 25:50] Tiago, custódio?
[25:51 - 25:52] Sem dúvida.
[25:52 - 25:54] Isso economiza bastante tempo,
[25:54 - 25:57] mas o assunto é bem filosófico,
[25:57 - 25:58] dá muita discussão,
[25:58 - 26:00] depende da maturidade da empresa,
[26:00 - 26:02] depende da mentalidade do produto.
[26:02 - 26:03] Eu me lembrei agora de um caso
[26:03 - 26:04] que aconteceu comigo,
[26:05 - 26:06] até conversando com um amigo
[26:06 - 26:07] que é dono de uma empresa
[26:07 - 26:10] que desenvolve softwares contábeis.
[26:11 - 26:12] Uma vez eu conversei com ele
[26:12 - 26:13] sobre o Maltique,
[26:13 - 26:15] sobre isso que a gente discute aqui,
[26:15 - 26:17] spam, não sei o que lá, né?
[26:18 - 26:18] Ele falou para mim,
[26:18 - 26:19] nossa, isso é muito complicado,
[26:20 - 26:22] eu prefiro mandar 3, 5,
[26:22 - 26:23] 10 milhões de e-mails,
[26:23 - 26:27] disparar e aguardar 0,5% de fechamento,
[26:27 - 26:28] que para mim está de bom tamanho.
[26:28 - 26:29] Isso mesmo.
[26:29 - 26:31] Acontece direto isso aí,
[26:31 - 26:32] direto, direto,
[26:32 - 26:33] porque assim,
[26:33 - 26:35] vamos dizer assim,
[26:35 - 26:37] esse é o caminho mais fácil, né?
[26:37 - 26:39] Você dispara para Deus e o mundo,
[26:40 - 26:42] mas você enviou tanto e-mail
[26:42 - 26:44] que se 0,5% vier,
[26:44 - 26:45] já é muito, né?
[26:46 - 26:47] Então,
[26:47 - 26:48] mas assim,
[26:49 - 26:49] isso aí,
[26:49 - 26:52] geralmente o inbound não é assim, né?
[26:52 - 26:53] Essas campanhas
[26:53 - 26:55] que a gente monta não são assim,
[26:56 - 26:59] a gente tenta ser o máximo possível assertivo, né?
[26:59 - 27:02] E também vai na questão de a expectativa dele, né?
[27:02 - 27:04] Ele já tem a expectativa do 0,5%.
[27:04 - 27:05] Exatamente.
[27:06 - 27:06] Agora,
[27:06 - 27:08] e quando o cara tem lá 10 milhões de e-mail,
[27:08 - 27:10] ele acha que vai mandar 20%,
[27:10 - 27:11] 30%,
[27:11 - 27:12] entendeu não?
[27:12 - 27:13] Esse aí, né?
[27:14 - 27:16] Que é uma coisa que eu pego direto aqui,
[27:16 - 27:16] eu falo assim,
[27:16 - 27:16] cara,
[27:16 - 27:17] se esquentou,
[27:17 - 27:17] assim,
[27:18 - 27:20] essa questão do opt-in,
[27:20 - 27:20] pessoal,
[27:20 - 27:21] ela deveria ser assim,
[27:21 - 27:24] o primeiro passo de todos, né?
[27:24 - 27:25] Eu vou mostrar um caso para vocês,
[27:26 - 27:27] vou mostrar como é que eu monto mais ou menos por aqui,
[27:28 - 27:29] mas assim,
[27:30 - 27:32] ele não só deve ser usado
[27:32 - 27:34] como um fator técnico,
[27:34 - 27:34] como eu falei para vocês,
[27:35 - 27:37] como também com esse fator de qualidade, né?
[27:37 - 27:37] Mas assim,
[27:38 - 27:39] a expectativa,
[27:39 - 27:42] ela é o que afunda ou levanta um sistema.
[27:43 - 27:44] Quando você tem uma expectativa
[27:44 - 27:47] e você não passa nem perto dela,
[27:48 - 27:50] fica difícil, né?
[27:50 - 27:51] Então assim,
[27:51 - 27:53] por isso que é bom jogar limpo.
[27:53 - 27:54] Ah, Luiz,
[27:54 - 27:55] eu não faço opt-in
[27:55 - 28:01] porque minha base não participa.
[28:01 - 28:02] E aí você vai ver
[28:02 - 28:03] que a base também não vem,
[28:03 - 28:04] não compra.
[28:06 - 28:06] Então você fala,
[28:06 - 28:07] cara,
[28:07 - 28:07] está certinho.
[28:08 - 28:09] O fato dos caras nem compensar
[28:09 - 28:10] fazer um opt-in
[28:10 - 28:11] é justamente o motivo
[28:11 - 28:13] deles também não comprarem.
[28:13 - 28:15] O cara não está interessado.
[28:15 - 28:17] Talvez a sua cópia não está legal,
[28:17 - 28:18] talvez que você está vendendo
[28:18 - 28:19] o produto para o cara errado, né?
[28:20 - 28:21] Eu estou vendendo consultoria
[28:21 - 28:22] para o consultor,
[28:22 - 28:22] entendeu?
[28:23 - 28:25] Não é assim que funciona.
[28:25 - 28:27] Você tem que conhecer a galera, né?
[28:28 - 28:28] Então,
[28:28 - 28:29] o que eu só te falou, né?
[28:29 - 28:29] Geralmente,
[28:29 - 28:30] quando a gente vai falar de inbound,
[28:30 - 28:33] a pessoa lá quer mesmo estar ali
[28:33 - 28:35] e você vai testar ela
[28:35 - 28:36] o máximo possível.
[28:37 - 28:38] Esse teste
[28:38 - 28:40] é só para alinhar a expectativa.
[28:41 - 28:42] Porque se eu tenho mil pessoas
[28:42 - 28:43] que entraram na minha base,
[28:44 - 28:46] eu tenho 400 que fizeram opt-in,
[28:46 - 28:48] a minha expectativa é
[28:48 - 28:49] possibilidade de vendas
[28:49 - 28:50] para as pessoas
[28:50 - 28:52] que optaram pelo opt-in.
[28:52 - 28:53] Já é um passo,
[28:53 - 28:55] ela já deu um passo, né?
[28:55 - 28:56] Que a gente sabe
[28:56 - 28:57] que a maioria ali não deu.
[28:58 - 28:59] E esses caras que não deram opt-in?
[28:59 - 29:01] Eu vou tentando, né?
[29:01 - 29:01] Eu vou tentando.
[29:02 - 29:04] E você vai ver que tem gente
[29:04 - 29:05] que não faz mesmo.
[29:05 - 29:06] Não faz, assim.
[29:06 - 29:07] Aquele cara ali,
[29:07 - 29:09] ele entrou ali na empolgação
[29:09 - 29:13] e teve 600 pessoas
[29:13 - 29:14] que entraram ali na empolgação.
[29:15 - 29:16] Eu mandei para ele um botão
[29:16 - 29:16] para ele confirmar,
[29:16 - 29:17] ele não confirmou.
[29:17 - 29:18] Eu fiz três vezes isso daí.
[29:19 - 29:20] Ele não confirmou
[29:20 - 29:21] e eu vou falar,
[29:21 - 29:21] beleza,
[29:21 - 29:23] não foi tão bom assim.
[29:23 - 29:24] Entrou mil,
[29:25 - 29:26] mas no fim das contas
[29:26 - 29:27] sobrou só 400, né?
[29:28 - 29:30] A gente não pode cair
[29:30 - 29:31] na ideia de entender
[29:31 - 29:32] que entrou mil,
[29:32 - 29:33] eu vou fazer mil vendas,
[29:33 - 29:34] eu vou fazer mil inscrições.
[29:34 - 29:35] Não é assim.
[29:36 - 29:36] Não vai ser assim.
[29:37 - 29:37] Isso aí,
[29:37 - 29:38] é isso que atrapalha
[29:38 - 29:40] a galera que começa
[29:40 - 29:41] a trabalhar com o Maltic,
[29:42 - 29:44] porque é incrível, pessoal.
[29:44 - 29:46] O contato ali vem, né?
[29:46 - 29:47] Eu falo para vocês daí
[29:47 - 29:48] porque a minha fonte
[29:48 - 29:49] de contato é o Google.
[29:50 - 29:51] E todo dia
[29:51 - 29:52] entra gente na minha base.
[29:52 - 29:53] Todo santo dia
[29:53 - 29:54] entra gente na minha base
[29:54 - 29:55] por diversos canais,
[29:55 - 29:55] mas entra.
[29:55 - 29:57] Todo dia entra gente
[29:57 - 29:57] na minha base.
[29:58 - 29:58] Mas você vê que
[29:58 - 29:59] nem todo mundo interage.
[30:00 - 30:01] Nem todo mundo assiste,
[30:01 - 30:02] eu mando e-mail de gravação,
[30:03 - 30:03] eu mando lá
[30:03 - 30:04] um e-mail de boas-vindas,
[30:04 - 30:05] dou um monte de link
[30:05 - 30:05] para o cara.
[30:06 - 30:07] Você vê que nem todo mundo
[30:07 - 30:08] faz isso.
[30:08 - 30:09] Mais da metade faz.
[30:10 - 30:10] Mas eu tenho
[30:10 - 30:11] essa metade
[30:11 - 30:12] de peso morto.
[30:12 - 30:12] Metade, pessoal,
[30:12 - 30:13] é muita coisa.
[30:14 - 30:15] Nem que eu estou
[30:15 - 30:15] de metade
[30:15 - 30:16] de dois a um, né?
[30:16 - 30:17] Se você se introduz
[30:17 - 30:18] duas pessoas hoje,
[30:18 - 30:19] eu só vou conseguir
[30:19 - 30:20] falar com uma.
[30:21 - 30:22] Então, assim...
[30:22 - 30:23] Mas por isso
[30:23 - 30:24] que é um funil, né?
[30:24 - 30:25] Por isso que é um funil,
[30:26 - 30:27] que o pessoal esquece
[30:27 - 30:27] do funil, né?
[30:28 - 30:29] E lá no comecinho
[30:29 - 30:30] do funil é
[30:30 - 30:31] você deve fazer
[30:31 - 30:32] parte desse funil
[30:32 - 30:34] porque, vamos supor,
[30:34 - 30:35] que o Thiago
[30:35 - 30:35] fala assim,
[30:35 - 30:36] Luiz, arrumei um cliente
[30:36 - 30:37] aqui que vai vender
[30:37 - 30:39] produto para cabelo,
[30:39 - 30:39] por exemplo.
[30:40 - 30:41] E aí ele quer vender
[30:41 - 30:42] produto para cabelo
[30:42 - 30:42] para o cara careca,
[30:43 - 30:43] entendeu?
[30:44 - 30:45] Não vai dar,
[30:45 - 30:45] entendeu?
[30:45 - 30:47] Não vai dar certo, né?
[30:47 - 30:49] Não adianta pôr no funil,
[30:49 - 30:50] não adianta fazer a cópia,
[30:50 - 30:51] aquele cara não era
[30:51 - 30:52] para estar ali, né?
[30:53 - 30:54] Ou não era para estar ali
[30:54 - 30:55] ou ele não quis estar ali.
[30:56 - 30:57] Qual é a chance
[30:57 - 30:58] de vender para esse cara?
[30:58 - 30:59] Anda na rua
[30:59 - 30:59] para vocês verem
[30:59 - 31:01] e deixa o cara
[31:01 - 31:02] segurar o CPCV, né?
[31:02 - 31:03] Esse sábado agora
[31:03 - 31:05] eu estava ali na cidade
[31:05 - 31:06] dando a voltinha
[31:06 - 31:07] com eles aqui,
[31:08 - 31:08] né?
[31:08 - 31:11] E tem uma ótica ali,
[31:11 - 31:11] aqui em Pinda
[31:11 - 31:13] abriu cinco óticas novas
[31:13 - 31:15] nesses últimos dois meses aí.
[31:16 - 31:16] Então, todo sábado
[31:16 - 31:17] tem uma ótica
[31:17 - 31:18] dando pipoquinha.
[31:19 - 31:20] Aqui é o centro da cidade, né?
[31:21 - 31:23] Ah, aqui é o...
[31:23 - 31:24] Aí, custódio,
[31:24 - 31:25] eu passei na porta
[31:25 - 31:27] e tinha um...
[31:27 - 31:29] um rapaz assim
[31:29 - 31:31] e você percebe
[31:31 - 31:32] na abordagem
[31:32 - 31:33] que ele...
[31:33 - 31:34] Assim, ele vê você de óculos
[31:34 - 31:35] e quer vender o óculos
[31:35 - 31:35] para você.
[31:36 - 31:36] Então, assim,
[31:37 - 31:38] não tem por que
[31:38 - 31:39] eu entrar ali,
[31:40 - 31:40] entendeu?
[31:41 - 31:42] É legal...
[31:42 - 31:43] Eu acho que ele podia
[31:43 - 31:44] usar um outro discurso,
[31:44 - 31:44] sabe?
[31:44 - 31:45] Ele podia usar
[31:45 - 31:46] uma outra abordagem,
[31:47 - 31:47] né?
[31:47 - 31:48] Assim, de...
[31:48 - 31:49] Por exemplo,
[31:49 - 31:51] se você está com o seu óculos,
[31:52 - 31:53] vamos fazer um exame aqui
[31:53 - 31:54] para ver se ele está
[31:54 - 31:55] bom ainda.
[31:55 - 31:57] É diferente, né?
[31:57 - 31:58] Quem sabe eu descubro
[31:58 - 31:58] que está ruim
[31:58 - 31:59] e aí eu compro o outro.
[32:00 - 32:01] Mas, é...
[32:01 - 32:02] Você passa,
[32:02 - 32:02] ele pergunta,
[32:02 - 32:03] vamos entrar aqui
[32:03 - 32:04] para você comprar um óculos,
[32:04 - 32:04] amigo?
[32:04 - 32:04] Eu falo,
[32:05 - 32:05] não, cara,
[32:05 - 32:05] não quero,
[32:05 - 32:06] você está vindo aqui?
[32:08 - 32:09] Não é assim que vai vender.
[32:10 - 32:10] Então, assim,
[32:10 - 32:11] o opt-in ali
[32:11 - 32:12] não foi feito, né?
[32:12 - 32:13] Eu não fiz o opt-in.
[32:14 - 32:14] Agora,
[32:14 - 32:14] a partir do momento
[32:14 - 32:15] que ele me convida
[32:15 - 32:15] para entrar,
[32:16 - 32:17] para testar o meu óculos,
[32:18 - 32:18] porque aí, gente,
[32:18 - 32:20] a probabilidade
[32:20 - 32:21] de uma galera
[32:21 - 32:22] realmente ter dúvida,
[32:22 - 32:23] quem usa óculos sabe, né?
[32:24 - 32:25] o meu já tem um tempo já,
[32:26 - 32:28] mas eu fiz o exame
[32:28 - 32:29] não tem muito tempo
[32:29 - 32:30] para poder renovar
[32:30 - 32:31] a minha carta,
[32:31 - 32:31] estava tudo ok,
[32:32 - 32:32] entendeu?
[32:32 - 32:32] Então,
[32:32 - 32:33] eu estava chegando bem,
[32:33 - 32:33] certinho,
[32:34 - 32:34] então eu falei,
[32:34 - 32:34] ah,
[32:34 - 32:35] vou dar mais uma vida
[32:35 - 32:36] para esse meu óculos aqui.
[32:36 - 32:37] Mas, assim,
[32:37 - 32:38] o fato da pessoa
[32:38 - 32:40] não querer estar ali
[32:40 - 32:43] não é o mais importante, né?
[32:44 - 32:45] Até o fato, assim,
[32:45 - 32:46] de, ah, Luiz,
[32:46 - 32:48] eu segmentei errado.
[32:49 - 32:50] O segmentar errado,
[32:50 - 32:50] pessoal,
[32:50 - 32:50] vamos supor,
[32:51 - 32:52] eu posso segmentar errado
[32:52 - 32:53] e vender ainda.
[32:54 - 32:55] O que não pode acontecer
[32:55 - 32:56] é eu pôr um cara
[32:56 - 32:58] que não tinha que estar ali mesmo,
[32:58 - 32:59] ele não pediu de jeito nenhum,
[32:59 - 33:00] ele não deu nenhuma indicação
[33:00 - 33:01] para estar ali.
[33:02 - 33:03] Que é o que o Sode falou, né?
[33:03 - 33:04] Mandou 10 milhões de e-mail,
[33:05 - 33:06] meio por cento,
[33:06 - 33:07] vendeu.
[33:07 - 33:08] Beleza, né?
[33:08 - 33:09] Nem todo mundo tem
[33:09 - 33:10] 10 milhões de contato,
[33:10 - 33:11] nem todo mundo
[33:11 - 33:11] vai ficar bancando
[33:11 - 33:12] um Malte,
[33:12 - 33:13] que é um sistema,
[33:13 - 33:13] para ficar mandando
[33:13 - 33:14] essa quantidade aí.
[33:15 - 33:16] Tem muito risco envolvido.
[33:18 - 33:18] Então,
[33:18 - 33:19] a gente acaba optando
[33:19 - 33:20] mais pela qualidade,
[33:21 - 33:22] mais por essa sequência
[33:22 - 33:22] aí de ir lá
[33:22 - 33:23] e perguntar ao custódio,
[33:23 - 33:23] olha,
[33:24 - 33:25] confirma aqui
[33:25 - 33:26] o seu cadastro para mim,
[33:26 - 33:28] para eu poder te enviar
[33:28 - 33:28] o e-book,
[33:28 - 33:29] eu preciso que você
[33:29 - 33:30] faça a confirmação.
[33:31 - 33:32] Se a pessoa leu
[33:32 - 33:32] aquilo ali,
[33:33 - 33:34] se ela abriu aquele e-mail
[33:34 - 33:35] e ela não fez,
[33:35 - 33:36] você já abaixa
[33:36 - 33:36] a expectativa
[33:36 - 33:37] com elas.
[33:38 - 33:39] Beleza aqui, pessoal?
[33:39 - 33:40] Algum comentário
[33:40 - 33:40] em relação a isso aqui?
[33:41 - 33:42] Esse pessoal
[33:42 - 33:47] que faz essa estratégia
[33:47 - 33:48] de mandar
[33:48 - 33:49] 5,
[33:49 - 33:50] 10 milhões
[33:50 - 33:51] de e-mail,
[33:51 - 33:52] deve ser cliente
[33:52 - 33:53] para a Rose
[33:53 - 33:55] aí de ansiedade.
[33:57 - 33:57] É porque, imagina,
[33:57 - 33:58] você fala um disparo
[33:58 - 33:59] desse,
[33:59 - 33:59] você fica esperando,
[33:59 - 34:00] né?
[34:00 - 34:00] Assim.
[34:01 - 34:02] Nem falha,
[34:02 - 34:02] não.
[34:03 - 34:04] E não tem resposta
[34:04 - 34:05] daí.
[34:06 - 34:06] É porque assim,
[34:07 - 34:07] Rose,
[34:07 - 34:07] assim,
[34:07 - 34:08] e aí tem outra questão
[34:08 - 34:08] também, pessoal,
[34:08 - 34:10] em relação ao double opt-in,
[34:10 - 34:12] até agora foi uma defesa dele,
[34:12 - 34:12] né?
[34:12 - 34:13] Agora vamos falar mal dele.
[34:14 - 34:15] que é o que o Custódio
[34:15 - 34:16] falou, né?
[34:16 - 34:16] É uma questão
[34:16 - 34:17] que divide a galera.
[34:19 - 34:20] Ao mesmo tempo
[34:20 - 34:21] que você vai,
[34:21 - 34:22] ah, eu vou testar o cara,
[34:22 - 34:23] eu quero ver se ele está ali mesmo,
[34:24 - 34:26] eu tenho que entender
[34:26 - 34:27] o meu público
[34:27 - 34:28] e ver se isso aí
[34:28 - 34:30] faz parte da rotina
[34:30 - 34:30] do cara.
[34:32 - 34:33] Então, assim,
[34:33 - 34:34] a Rose vai oferecer
[34:34 - 34:36] um e-book de ansiedade.
[34:37 - 34:38] Vamos dizer assim,
[34:39 - 34:40] o quanto antes
[34:40 - 34:40] eu entregar isso
[34:40 - 34:41] para a Rose
[34:41 - 34:41] é melhor
[34:41 - 34:43] por causa do público,
[34:44 - 34:44] né?
[34:44 - 34:45] Então, assim,
[34:45 - 34:46] agora eu vou ter que fazer
[34:46 - 34:48] o cara sair do meu site,
[34:48 - 34:49] ir lá no e-mail,
[34:50 - 34:51] clicar no confirmar
[34:51 - 34:52] para esperar
[34:52 - 34:53] cinco minutinhos
[34:53 - 34:54] e o mal
[34:54 - 34:55] que mandar um e-book
[34:55 - 34:55] para ele,
[34:55 - 34:56] a chance desse cara
[34:56 - 34:57] ler o e-book
[34:57 - 34:57] é menor.
[34:58 - 34:59] Porque eu
[34:59 - 35:00] mandei para cá,
[35:00 - 35:01] voltou para cá,
[35:01 - 35:02] demorou para chegar,
[35:02 - 35:03] lá e o cara falou assim,
[35:03 - 35:03] ah, deixa quieto
[35:03 - 35:04] esse e-book da Rose
[35:04 - 35:04] que eu vou,
[35:05 - 35:05] porque ele é um cara
[35:05 - 35:06] que ele não para,
[35:07 - 35:07] entendeu?
[35:08 - 35:08] Então, assim,
[35:09 - 35:09] tem também, pessoal,
[35:09 - 35:10] essa questão,
[35:10 - 35:12] o opt-in
[35:12 - 35:13] funciona para qualquer empresa?
[35:13 - 35:14] Não.
[35:15 - 35:15] Você tem que conhecer
[35:15 - 35:16] o público,
[35:16 - 35:17] você tem que perceber
[35:17 - 35:18] isso daí,
[35:18 - 35:19] né?
[35:19 - 35:19] Por exemplo, assim,
[35:20 - 35:21] no meu caso ali,
[35:21 - 35:22] eu tenho uma,
[35:23 - 35:24] eu fiz uma live
[35:24 - 35:24] com o Vinícius,
[35:24 - 35:25] acho que foi com o Vinícius,
[35:25 - 35:26] foi antes do Vinícius,
[35:26 - 35:26] não sei,
[35:27 - 35:27] foi do Vinícius
[35:27 - 35:28] lá aqui do WhatsApp
[35:28 - 35:29] que eu dei lá
[35:29 - 35:30] o workflow.
[35:31 - 35:32] E o meu mount,
[35:32 - 35:34] que ele é mais lentinho mesmo,
[35:34 - 35:35] eu deixo ele mais de boinha
[35:35 - 35:36] porque é o modo
[35:36 - 35:37] que ele opera.
[35:37 - 35:37] Então,
[35:37 - 35:38] o mount é aquele jeito,
[35:39 - 35:39] ele opera igual
[35:39 - 35:40] para todo mundo, né?
[35:41 - 35:41] Então,
[35:41 - 35:42] como eu pisei no freio
[35:42 - 35:43] em relação à campanha,
[35:43 - 35:44] também vai mandar e-mail
[35:44 - 35:45] devagar.
[35:46 - 35:46] Então,
[35:46 - 35:46] às vezes,
[35:46 - 35:47] você vai lá
[35:47 - 35:47] e preenche lá
[35:47 - 35:48] um formulário
[35:48 - 35:49] para poder baixar o e-book
[35:49 - 35:51] e poder baixar o workflow
[35:51 - 35:52] lá e demora
[35:52 - 35:53] para chegar o e-mail.
[35:53 - 35:54] A quantidade de gente
[35:54 - 35:55] que entra no chat,
[35:55 - 35:56] que me manda e-mail
[35:56 - 35:56] e fala que demorou
[35:56 - 35:57] para chegar.
[35:58 - 35:58] Então,
[35:58 - 35:58] assim,
[35:58 - 36:00] imagina se eu colocasse
[36:00 - 36:00] um opt-in
[36:00 - 36:01] na frente do cara.
[36:02 - 36:02] Então,
[36:02 - 36:03] o Thiago está ali.
[36:03 - 36:03] O Thiago,
[36:03 - 36:05] ele quer resolver agora
[36:05 - 36:06] o problema dele.
[36:06 - 36:08] Ele foi no YouTube
[36:08 - 36:10] como buscar contatos
[36:10 - 36:10] no N2N.
[36:11 - 36:12] Achou lá o meu vídeo.
[36:12 - 36:13] Aí,
[36:13 - 36:13] eu mostrei,
[36:13 - 36:13] falei,
[36:13 - 36:14] nossa,
[36:14 - 36:14] que legal.
[36:14 - 36:14] E eu falo,
[36:14 - 36:15] gente,
[36:15 - 36:16] pode baixar aqui o workflow.
[36:17 - 36:17] Ele vai lá e baixa,
[36:18 - 36:19] vai na minha landing page.
[36:19 - 36:20] Olha só,
[36:20 - 36:20] ele estava no YouTube,
[36:21 - 36:22] foi para a landing page,
[36:22 - 36:23] para a minha landing page,
[36:23 - 36:24] preencheu um formulário
[36:24 - 36:26] e aí ele fica esperando.
[36:28 - 36:28] E aí,
[36:28 - 36:29] demora 3,
[36:29 - 36:30] 4 minutos,
[36:30 - 36:31] chega um e-mail para ele,
[36:31 - 36:33] confirme a sua inscrição.
[36:33 - 36:34] O Thiago vai falar,
[36:34 - 36:35] ah,
[36:35 - 36:35] sai para lá.
[36:36 - 36:37] Assim,
[36:37 - 36:37] ele já perdeu
[36:37 - 36:39] aquele pique que ele estava
[36:39 - 36:40] de fazer aquilo ali.
[36:40 - 36:40] Entendeu?
[36:41 - 36:41] E outra,
[36:41 - 36:43] vai que ele confirma a inscrição,
[36:44 - 36:45] ainda vai demorar um pouquinho
[36:45 - 36:46] para chegar o outro e-mail
[36:46 - 36:46] para ele,
[36:47 - 36:48] que é realmente
[36:48 - 36:49] o e-mail que ele quer.
[36:50 - 36:50] Então, pessoal,
[36:50 - 36:51] ao mesmo tempo
[36:51 - 36:52] que a gente defende
[36:52 - 36:52] o opt-in
[36:52 - 36:53] e realmente
[36:53 - 36:55] é um item
[36:55 - 36:56] que tem que ser defendido,
[36:56 - 36:58] porque serve para muitos,
[36:58 - 36:59] mas não serve para todos.
[37:00 - 37:02] É bom você olhar
[37:02 - 37:03] na sua empresa,
[37:03 - 37:03] na sua realidade,
[37:04 - 37:05] os clientes que você atende.
[37:05 - 37:06] Será que se eu colocar
[37:06 - 37:07] um opt-in ali,
[37:07 - 37:08] eu não estou dando um tiro no pé?
[37:09 - 37:10] Porque às vezes
[37:10 - 37:11] você vai ver
[37:11 - 37:12] que ninguém continua
[37:12 - 37:12] a sua campanha
[37:12 - 37:13] porque não passou no opt-in.
[37:14 - 37:15] Eu vejo muito isso daí,
[37:16 - 37:16] pessoal.
[37:16 - 37:17] A campanha aqui,
[37:18 - 37:20] na sexta-feira de manhã
[37:20 - 37:20] eu fiz uma
[37:20 - 37:21] e hoje de manhã
[37:21 - 37:22] eu fiz outra,
[37:23 - 37:23] que é um cliente
[37:23 - 37:24] que eu atendo recorrente aqui.
[37:25 - 37:26] Ele trabalha
[37:26 - 37:27] com um empréstimo.
[37:28 - 37:29] Ele manda um e-mail,
[37:29 - 37:30] o custódio entra
[37:30 - 37:30] no site dele,
[37:31 - 37:32] faz uma simulação
[37:32 - 37:33] de empréstimo,
[37:34 - 37:35] o mouse que recebe
[37:35 - 37:36] e manda o e-mail.
[37:38 - 37:38] E aí
[37:38 - 37:40] a reclamação
[37:40 - 37:40] foi a seguinte.
[37:41 - 37:41] Ô Luiz,
[37:42 - 37:43] as minhas campanhas
[37:43 - 37:44] não estão funcionando,
[37:44 - 37:44] as pessoas
[37:44 - 37:45] não estão recebendo os e-mails.
[37:46 - 37:47] É sempre assim,
[37:47 - 37:48] o custódio
[37:48 - 37:48] é sempre assim,
[37:48 - 37:50] o mouse não está funcionando.
[37:51 - 37:52] Aí eu vou,
[37:52 - 37:52] lá vou eu,
[37:52 - 37:53] olha o log,
[37:53 - 37:54] olha o servidor,
[37:54 - 37:55] olha o cron,
[37:55 - 37:56] tudo no...
[37:56 - 37:57] O Maltic é bugado,
[37:58 - 37:59] vamos exagerar também.
[37:59 - 38:00] Mas também não é assim,
[38:00 - 38:00] né?
[38:01 - 38:02] Aí você vai lá
[38:02 - 38:03] a campanha,
[38:03 - 38:03] está lá a campanha,
[38:04 - 38:05] mandou um e-mail
[38:05 - 38:05] para o cara,
[38:06 - 38:07] a campanha só continua
[38:07 - 38:08] se ele clicar no link.
[38:09 - 38:10] Eu falei,
[38:10 - 38:10] cara,
[38:10 - 38:11] ninguém clicou no link.
[38:12 - 38:13] A campanha está funcionando,
[38:13 - 38:14] é que ninguém
[38:14 - 38:15] se interessou
[38:15 - 38:15] em clicar no link.
[38:17 - 38:17] Então assim,
[38:17 - 38:17] pessoal,
[38:18 - 38:19] imagina se eu pôr um opt-in
[38:19 - 38:20] para esse cara aí,
[38:20 - 38:21] se no e-mail
[38:21 - 38:22] que a pessoa acabou de simular,
[38:23 - 38:23] ele mandou um e-mail
[38:23 - 38:25] com a simulação,
[38:25 - 38:26] o cara já não clicou,
[38:27 - 38:29] imagina que para receber
[38:29 - 38:29] ali a simulação
[38:29 - 38:31] ele tem que fazer um opt-in,
[38:31 - 38:32] aí ele não tem lead mesmo,
[38:33 - 38:33] né?
[38:33 - 38:34] Então assim,
[38:34 - 38:35] tem alguns casos,
[38:35 - 38:35] pessoal,
[38:35 - 38:37] que não se aplica o opt-in,
[38:38 - 38:38] né?
[38:38 - 38:38] Assim,
[38:38 - 38:39] não se aplica assim,
[38:39 - 38:41] é pior ter o opt-in,
[38:41 - 38:41] né?
[38:41 - 38:43] E aí você pode fazer um opt-in
[38:43 - 38:45] um pouco mais implícito,
[38:45 - 38:45] né?
[38:45 - 38:46] Vamos dizer assim,
[38:46 - 38:47] um pouquinho mais simples.
[38:48 - 38:48] Oi?
[38:49 - 38:50] Deixa eu só dar uma parte,
[38:51 - 38:52] você falou uma coisa interessante,
[38:53 - 38:55] eu vou te dar um outro exemplo
[38:55 - 38:56] desse negócio aí,
[38:56 - 38:59] eu fiz um esquema desse
[38:59 - 39:01] para um cliente,
[39:02 - 39:04] onde eu fiz um pouco diferente,
[39:05 - 39:07] o cliente entrava no site,
[39:07 - 39:08] no formulário lá,
[39:08 - 39:09] ele tinha a parte de simulação
[39:09 - 39:11] de empréstimo,
[39:12 - 39:13] onde ele colocava
[39:13 - 39:14] o valor que ele queria,
[39:15 - 39:16] as parcelas,
[39:16 - 39:17] quantos meses,
[39:18 - 39:19] e aí o que que acontecia?
[39:20 - 39:23] O Maltique mandava um e-mail
[39:23 - 39:24] para a pessoa responsável
[39:24 - 39:26] por essas análises
[39:26 - 39:26] na empresa,
[39:27 - 39:30] só que aí a pessoa
[39:30 - 39:31] tinha que entrar em contato
[39:31 - 39:32] com o cliente
[39:32 - 39:33] ou pelo WhatsApp
[39:33 - 39:36] ou por telefone,
[39:37 - 39:38] e eu fiquei espantado
[39:38 - 39:39] com aquilo,
[39:39 - 39:40] porque ela falou assim
[39:40 - 39:41] para mim,
[39:41 - 39:42] história impressionante,
[39:43 - 39:45] cai aqui no meu e-mail,
[39:45 - 39:46] está bem rápido o negócio,
[39:47 - 39:48] eu já entro em contato
[39:48 - 39:48] com a pessoa,
[39:48 - 39:49] de cada 10 que eu tento
[39:49 - 39:50] fazer contato,
[39:51 - 39:52] dois me atendem,
[39:52 - 39:54] e a pessoa entrou lá no site
[39:54 - 39:55] e está pedindo para eu,
[39:55 - 39:57] está pedindo valor,
[39:57 - 39:58] e nem assim os caras
[39:58 - 39:59] te retornam,
[39:59 - 40:01] é impressionante.
[40:02 - 40:03] E qual que é o problema aí pessoal?
[40:03 - 40:04] O cara vê que tem
[40:04 - 40:05] 10 pessoas entrando,
[40:06 - 40:07] ele contrata gente
[40:07 - 40:08] para atender para ele,
[40:08 - 40:09] mas no fim mesmo
[40:09 - 40:10] não gerou nada,
[40:11 - 40:11] entendeu?
[40:11 - 40:11] Então,
[40:12 - 40:13] eu não posso considerar
[40:13 - 40:14] assim como bom
[40:14 - 40:15] se as pessoas
[40:15 - 40:16] entram na loja,
[40:17 - 40:18] eu vou considerar como bom
[40:18 - 40:19] se elas compraram na loja,
[40:19 - 40:19] né?
[40:20 - 40:20] Aí sim,
[40:20 - 40:21] mas só entrar ali
[40:21 - 40:22] vai ter gente,
[40:22 - 40:22] tem gente que,
[40:23 - 40:24] eu trabalhei em comércio
[40:24 - 40:24] aqui na minha cidade,
[40:24 - 40:25] uma loja,
[40:25 - 40:25] uma lojão,
[40:25 - 40:26] trabalhei muitos anos nela,
[40:27 - 40:28] a gente fazia um BI
[40:28 - 40:29] meio arcaico,
[40:29 - 40:30] antes da era do BI,
[40:31 - 40:31] que assim,
[40:32 - 40:33] estava nublado o tempo,
[40:33 - 40:34] estava nublado,
[40:35 - 40:36] e se fosse chover,
[40:37 - 40:38] eles mudavam as araras
[40:38 - 40:39] de posição,
[40:39 - 40:40] punha tudo perto da porta,
[40:41 - 40:42] porque na hora que chovesse
[40:42 - 40:42] o povo ia correr
[40:42 - 40:43] para esconder,
[40:43 - 40:44] que a loja é bem grande,
[40:44 - 40:45] então ficou um montão
[40:45 - 40:46] de gente ali,
[40:46 - 40:47] era a chance
[40:47 - 40:48] de ver as promoções,
[40:48 - 40:48] né?
[40:49 - 40:49] Então assim,
[40:49 - 40:51] a loja funcionava
[40:51 - 40:52] de acordo com o dia da semana,
[40:52 - 40:53] com o que estava
[40:53 - 40:54] por vir aí,
[40:54 - 40:54] sabe?
[40:55 - 40:56] Então assim,
[40:56 - 40:56] era,
[40:57 - 40:59] a gente tem que
[40:59 - 40:59] observar isso,
[40:59 - 41:00] não é porque entrou
[41:00 - 41:01] na loja
[41:01 - 41:02] que vai comprar,
[41:03 - 41:03] né?
[41:03 - 41:03] Então,
[41:04 - 41:05] o problema que se gera
[41:05 - 41:05] é esse,
[41:06 - 41:08] se você usar como parâmetro
[41:08 - 41:08] o número de pessoas
[41:08 - 41:09] que entram,
[41:10 - 41:10] você pode
[41:10 - 41:11] sobreestimar as coisas,
[41:11 - 41:12] né?
[41:12 - 41:13] É bom você,
[41:13 - 41:13] como o Cristócio falou,
[41:13 - 41:14] se 10 preencheu,
[41:14 - 41:15] mas 1 comprou,
[41:16 - 41:17] você tem que
[41:17 - 41:18] considerar que é 1,
[41:18 - 41:19] né Cristócio?
[41:19 - 41:20] Vamos dizer assim,
[41:20 - 41:21] eu tenho que fazer
[41:21 - 41:22] a minha base
[41:22 - 41:23] em cima desse 1 aí,
[41:23 - 41:24] não em cima dos 10,
[41:24 - 41:24] né?
[41:25 - 41:25] Então,
[41:25 - 41:26] se eu tenho
[41:26 - 41:28] uma base ativa
[41:28 - 41:28] de contatos,
[41:28 - 41:30] de 300 contatos,
[41:30 - 41:31] e eu tenho
[41:31 - 41:32] 10 mil contatos
[41:32 - 41:33] na minha base,
[41:33 - 41:33] eu tenho que alinhar
[41:33 - 41:34] a minha expectativa
[41:34 - 41:35] para os 300,
[41:35 - 41:36] não para os 10 mil,
[41:37 - 41:37] né?
[41:37 - 41:38] O que você conseguir
[41:38 - 41:40] vender para os 10 mil,
[41:40 - 41:40] beleza,
[41:41 - 41:42] mas alinha a expectativa
[41:42 - 41:43] em relação aos 300.
[41:44 - 41:44] Isso aí,
[41:44 - 41:45] pessoal,
[41:45 - 41:46] é para começar
[41:46 - 41:47] o negócio a funcionar,
[41:47 - 41:48] né?
[41:48 - 41:49] e desde o começo,
[41:50 - 41:50] quem for trabalhar
[41:50 - 41:51] com cliente,
[41:51 - 41:52] desde o começo,
[41:52 - 41:54] você jogar a real nele,
[41:54 - 41:55] vai falar assim,
[41:55 - 41:55] olha amigo,
[41:55 - 41:57] está andando assim,
[41:58 - 41:58] Luiz,
[41:58 - 41:59] não está bom,
[41:59 - 42:00] então vamos mudar,
[42:00 - 42:01] mas o problema é,
[42:01 - 42:01] mas assim,
[42:01 - 42:03] você ver que está ruim,
[42:03 - 42:03] não é problema pessoal,
[42:04 - 42:04] o problema é você
[42:04 - 42:05] achar que está bom
[42:05 - 42:06] e não está,
[42:07 - 42:07] não está,
[42:08 - 42:09] a conta não está fechando,
[42:09 - 42:09] né?
[42:09 - 42:10] Ah não,
[42:10 - 42:10] nossa,
[42:10 - 42:11] eu fiz aqui a campanha,
[42:11 - 42:12] entrou lead para caramba,
[42:13 - 42:13] tá,
[42:13 - 42:14] mas e aí,
[42:14 - 42:15] o que esses caras fizeram
[42:15 - 42:16] depois que eles entraram,
[42:16 - 42:16] entendeu?
[42:17 - 42:18] Então o opt-in
[42:18 - 42:19] é uma maneira que você tem
[42:19 - 42:20] de medir isso aí,
[42:21 - 42:22] beleza aqui pessoal?
[42:23 - 42:24] Essa parte do opt-in,
[42:24 - 42:25] então a gente falou bem
[42:25 - 42:25] e falou mal dele,
[42:26 - 42:26] tá?
[42:27 - 42:27] Avaliar bem
[42:27 - 42:28] se o opt-in
[42:28 - 42:29] serve para você,
[42:30 - 42:31] pode ser que não sirva,
[42:31 - 42:32] né?
[42:32 - 42:33] E não tem pessoal,
[42:33 - 42:34] entenda também outra coisa,
[42:34 - 42:34] né?
[42:34 - 42:36] não tem só esse opt-in
[42:36 - 42:37] de e-mail,
[42:38 - 42:39] existem outros tipos
[42:39 - 42:40] de opt-in
[42:40 - 42:41] que,
[42:41 - 42:41] como eu falei para vocês,
[42:41 - 42:43] são esses mais implícitos,
[42:43 - 42:43] né?
[42:43 - 42:44] Por exemplo,
[42:44 - 42:45] a Sara está aqui,
[42:45 - 42:46] a Sara vira e mexe,
[42:46 - 42:46] aparece alguém
[42:46 - 42:48] e fala assim,
[42:48 - 42:49] ah Luiz,
[42:49 - 42:49] o fulano de tal
[42:49 - 42:50] está precisando de ajuda,
[42:52 - 42:52] aí,
[42:52 - 42:53] ah,
[42:53 - 42:54] acessa a minha agenda
[42:54 - 42:56] e a agenda pessoal,
[42:56 - 42:56] é legal porque assim,
[42:56 - 42:57] a minha agenda,
[42:58 - 42:58] ela deixa você agendar
[42:58 - 43:00] só um dia para frente,
[43:00 - 43:01] então para hoje
[43:01 - 43:01] não tem para agendar,
[43:02 - 43:02] mas para amanhã já dá
[43:02 - 43:04] e realmente tem dia
[43:04 - 43:05] que está tudo cheio mesmo,
[43:06 - 43:07] se o cara acessou ali
[43:07 - 43:08] e ele viu que só tem
[43:08 - 43:09] horário quinta-feira,
[43:10 - 43:11] se ele quer mesmo
[43:11 - 43:12] falar com você,
[43:12 - 43:14] se ele está precisando
[43:14 - 43:15] mesmo falar com você,
[43:15 - 43:16] ele agenda para quinta-feira,
[43:17 - 43:18] e ele pode até
[43:18 - 43:19] agendar para quinta-feira
[43:19 - 43:20] e vir no chat aqui
[43:20 - 43:21] e dar um verde na Sara,
[43:21 - 43:24] não tem como o Luiz puxar um pouquinho
[43:24 - 43:24] antes não,
[43:25 - 43:26] acontece sempre isso daí,
[43:26 - 43:27] mas ali você percebe
[43:27 - 43:28] que a pessoa realmente
[43:28 - 43:29] está interessada,
[43:29 - 43:31] então se alguém cancelar,
[43:31 - 43:32] eu até coloco ele no lugar,
[43:33 - 43:34] agora tem aqueles
[43:34 - 43:35] que eles querem falar,
[43:35 - 43:36] estou com um problemão,
[43:37 - 43:37] você fala assim,
[43:37 - 43:38] vamos marcar um horário,
[43:38 - 43:39] a marca aqui é um horário,
[43:39 - 43:40] o cara não marca,
[43:41 - 43:42] então assim,
[43:42 - 43:44] será mesmo que eu precisaria
[43:44 - 43:46] criar um negócio com aquilo ali,
[43:47 - 43:50] todo agendamento que eu faço
[43:50 - 43:50] no meu calendário,
[43:51 - 43:52] eu crio um negócio no HubSpot,
[43:52 - 43:54] então se será que,
[43:54 - 43:56] vamos dizer assim,
[43:56 - 43:57] esse cara que ele estava
[43:57 - 43:58] com um problemão enorme,
[43:58 - 43:59] mas ele não quis nem
[43:59 - 44:01] agendar uma coisa para conversar,
[44:01 - 44:02] será que era um problemão
[44:02 - 44:02] tão grande,
[44:02 - 44:03] será que eu vou perder
[44:03 - 44:04] o meu tempo com ele
[44:04 - 44:06] porque eu reviso manualmente
[44:06 - 44:06] isso daí,
[44:07 - 44:08] então eu quero ter mais certeza
[44:08 - 44:10] que compensa fazer aquilo
[44:10 - 44:11] com aquela pessoa
[44:11 - 44:12] do que eu só ficar pegando,
[44:12 - 44:13] aqui no interior a gente
[44:13 - 44:14] chama de faísca,
[44:15 - 44:16] ele passa faísca,
[44:16 - 44:17] mas não pega fogo,
[44:17 - 44:17] entendeu?
[44:18 - 44:19] Então assim,
[44:19 - 44:20] é importante só
[44:20 - 44:21] para você poder medir a base,
[44:22 - 44:23] então não tem só
[44:23 - 44:24] esse opt-in de e-mail,
[44:24 - 44:26] você pode criar
[44:26 - 44:27] algumas barreiras
[44:27 - 44:28] para a pessoa poder entrar,
[44:29 - 44:30] não impedir que ela entra,
[44:30 - 44:32] mas dependendo
[44:32 - 44:34] do que você está querendo
[44:34 - 44:36] conseguir ali,
[44:37 - 44:39] você testar
[44:39 - 44:40] se ela realmente
[44:40 - 44:41] está interessada
[44:41 - 44:42] porque só gerar volume
[44:42 - 44:43] ali de acesso
[44:43 - 44:44] de lead
[44:44 - 44:46] pode atrapalhar vocês,
[44:46 - 44:46] e eu vejo
[44:46 - 44:47] muita estratégia aqui
[44:47 - 44:49] que está ruim,
[44:49 - 44:50] que não está dando direito,
[44:51 - 44:51] assim,
[44:51 - 44:52] é lindo,
[44:52 - 44:53] o pessoal manda e-mail,
[44:53 - 44:53] o pessoal abre e-mail,
[44:53 - 44:54] mas não compra,
[44:55 - 44:55] por quê?
[44:55 - 44:56] Porque não está
[44:56 - 44:57] bem alinhado ali
[44:57 - 44:58] a expectativa,
[44:58 - 44:58] né?
[45:00 - 45:00] Beleza aqui,
[45:00 - 45:01] pessoal?
[45:04 - 45:05] Alguém já viu
[45:05 - 45:05] o formulário
[45:05 - 45:07] que abre um pop-up
[45:07 - 45:09] e ele pergunta
[45:09 - 45:10] seu nome,
[45:10 - 45:11] você preenche o nome,
[45:11 - 45:11] ele avança,
[45:12 - 45:13] aí ele pergunta
[45:13 - 45:14] seu telefone,
[45:15 - 45:16] aí ele avança,
[45:16 - 45:16] aí ele pergunta
[45:16 - 45:17] seu e-mail,
[45:17 - 45:18] e aí ele já manda,
[45:19 - 45:21] tem uma técnica
[45:21 - 45:22] que o pessoal usa aí
[45:22 - 45:23] que é você,
[45:23 - 45:24] ao invés de você dar
[45:24 - 45:24] um formulário
[45:24 - 45:25] quando a pessoa
[45:25 - 45:26] já vê tudo,
[45:26 - 45:27] você vai perguntando
[45:27 - 45:28] um por vez
[45:28 - 45:29] para ela,
[45:29 - 45:30] para ver se ela
[45:30 - 45:31] vai ter a paciência
[45:31 - 45:32] de preencher
[45:32 - 45:32] aquele um por vez,
[45:32 - 45:34] se ela não tiver a paciência
[45:34 - 45:34] de preencher
[45:34 - 45:35] aquele um por vez,
[45:36 - 45:37] você já elimina o cara,
[45:38 - 45:38] tá entendendo?
[45:38 - 45:39] É um opt-in
[45:39 - 45:40] que você está fazendo,
[45:40 - 45:40] é uma maneira
[45:40 - 45:41] de você saber
[45:41 - 45:41] se aquele cara
[45:41 - 45:42] quer mesmo estar ali
[45:42 - 45:43] ou não,
[45:43 - 45:43] né?
[45:44 - 45:44] E aí fica
[45:44 - 45:45] a critério de vocês,
[45:45 - 45:45] né?
[45:45 - 45:47] Como controlar
[45:47 - 45:47] isso daí.
[45:48 - 45:50] Plugin Fluent Forms
[45:50 - 45:51] faz isso.
[45:51 - 45:52] Fluent Forms,
[45:52 - 45:52] né?
[45:52 - 45:54] Tem gente que põe
[45:54 - 45:54] um bot,
[45:55 - 45:55] né?
[45:55 - 45:55] Põe um bot
[45:55 - 45:56] para dar uma filtrada ali,
[45:57 - 45:58] então o cara chega
[45:58 - 45:58] e fala,
[45:58 - 45:58] nossa cara,
[45:58 - 45:59] eu estou com um problemão aqui,
[46:00 - 46:01] aí o bot,
[46:01 - 46:02] ok,
[46:02 - 46:03] você precisa de
[46:03 - 46:03] financeiro,
[46:03 - 46:04] suporte,
[46:04 - 46:05] o cara nem responde.
[46:06 - 46:07] Então não era um problemão
[46:07 - 46:07] tanto assim,
[46:08 - 46:08] você já perguntou
[46:08 - 46:09] para ver se ele vai
[46:09 - 46:10] passar aquela barreira.
[46:11 - 46:12] Passou aquela barreira,
[46:12 - 46:13] beleza,
[46:13 - 46:13] entendeu?
[46:14 - 46:14] Então assim,
[46:14 - 46:15] é uma maneira pessoal
[46:15 - 46:16] que você tem
[46:16 - 46:17] de segmentar mais.
[46:18 - 46:18] No e-mail
[46:18 - 46:20] é muito bom
[46:20 - 46:20] ter isso daí,
[46:21 - 46:21] no e-mail
[46:21 - 46:22] é muito bom
[46:22 - 46:22] ter isso daí,
[46:22 - 46:22] porque
[46:22 - 46:25] como você vai montar
[46:25 - 46:26] uma sequência,
[46:27 - 46:28] é legal você já
[46:28 - 46:29] de antemão saber
[46:29 - 46:30] se vai compensar
[46:30 - 46:32] fazer aquela sequência,
[46:32 - 46:33] porque tem um desgaste,
[46:34 - 46:34] né?
[46:34 - 46:34] O pessoal
[46:34 - 46:36] que não faz o opt-in,
[46:37 - 46:38] eles têm que entender
[46:38 - 46:40] que existe um desgaste
[46:40 - 46:41] seu com a base.
[46:42 - 46:43] Cada mensagem
[46:43 - 46:44] que você manda,
[46:44 - 46:45] ou você está
[46:45 - 46:46] melhorando
[46:46 - 46:46] com a pessoa,
[46:47 - 46:47] ou você está
[46:47 - 46:48] se desgastando
[46:48 - 46:48] com ela,
[46:49 - 46:49] né?
[46:49 - 46:50] E tem que ter
[46:50 - 46:50] essa noção,
[46:51 - 46:51] um cara que não
[46:51 - 46:52] fez o opt-in,
[46:52 - 46:53] um cara que para ele
[46:53 - 46:54] não valeu nem a pena
[46:54 - 46:55] fazer aquilo ali,
[46:55 - 46:55] para ele receber
[46:55 - 46:56] um e-mail seu
[46:56 - 46:58] com uma promoção,
[46:58 - 46:58] uma coisinha,
[46:58 - 47:00] ele marcar um spam lá
[47:00 - 47:00] é um pulo.
[47:01 - 47:02] E isso aí é prejudicial
[47:02 - 47:03] para os próximos
[47:03 - 47:03] envios seu,
[47:04 - 47:04] não para ele,
[47:04 - 47:05] mas para o restante
[47:05 - 47:06] da galera, né?
[47:06 - 47:06] Ah, Luiz,
[47:06 - 47:07] eu tenho aqui
[47:07 - 47:09] mil contatos.
[47:09 - 47:10] Pessoal,
[47:10 - 47:11] dos mil contatos,
[47:11 - 47:12] se 10 apertar
[47:12 - 47:13] o botão
[47:13 - 47:14] seu do spam
[47:14 - 47:14] e você está
[47:14 - 47:15] na Amazon,
[47:15 - 47:16] já é o suficiente
[47:16 - 47:17] para a Amazon
[47:17 - 47:18] começar a abrir
[47:18 - 47:19] alertinha no painel
[47:19 - 47:20] para você,
[47:20 - 47:21] te mandar uns e-mails
[47:21 - 47:22] aqui do customer
[47:22 - 47:23] success dele ali,
[47:23 - 47:24] sabe?
[47:25 - 47:26] 10 pessoas,
[47:26 - 47:27] não precisa nem ser muito,
[47:27 - 47:27] 10 pessoas.
[47:28 - 47:28] Então,
[47:29 - 47:29] ficar bem atento,
[47:29 - 47:30] tá, gente?
[47:30 - 47:30] É um assunto
[47:30 - 47:31] que o pessoal
[47:31 - 47:34] dá um migué ali,
[47:34 - 47:35] mas é importante
[47:35 - 47:36] a gente estar
[47:36 - 47:37] sempre falando dele
[47:37 - 47:38] e vocês têm
[47:38 - 47:39] essa noção aí,
[47:39 - 47:39] beleza?
[47:41 - 47:42] Alguma pergunta
[47:42 - 47:42] aqui, pessoal?
[47:46 - 47:47] Estou tranquilo?
[47:49 - 47:50] Acontece, né?
[47:50 - 47:51] A implementação
[47:51 - 47:53] do opt-in,
[47:53 - 47:54] ela também é um,
[47:54 - 47:55] ela é assim,
[47:55 - 47:56] não tem um jeito
[47:56 - 47:57] certo de fazer,
[47:57 - 47:58] não tem um jeito
[47:58 - 47:59] errado de fazer.
[47:59 - 48:00] Se eu pegar
[48:00 - 48:01] cada um de vocês aqui,
[48:01 - 48:02] tem certeza
[48:02 - 48:02] que cada um
[48:02 - 48:03] mostra de uma maneira.
[48:04 - 48:05] O custódio
[48:05 - 48:05] vai falar assim,
[48:05 - 48:05] ah, Luiz,
[48:05 - 48:06] eu ponho no segmento,
[48:06 - 48:08] depois eu tiro do segmento,
[48:08 - 48:08] o Thiago,
[48:08 - 48:08] ah, Luiz,
[48:08 - 48:09] eu ponho uma tag,
[48:09 - 48:10] tiro uma tag,
[48:11 - 48:12] eu coloco num campo,
[48:12 - 48:13] tiro num campo,
[48:13 - 48:14] assim,
[48:15 - 48:15] cada um aqui
[48:15 - 48:16] vai ter uma ideia
[48:16 - 48:19] de como fazer
[48:19 - 48:19] um opt-in.
[48:19 - 48:20] O custódio,
[48:20 - 48:21] você monta como o seu?
[48:21 - 48:22] Você monta por tag,
[48:23 - 48:23] por campo,
[48:23 - 48:24] por segmento,
[48:24 - 48:24] como é que você faz?
[48:25 - 48:26] Por estágio?
[48:28 - 48:28] Eu monto
[48:28 - 48:30] por segmento.
[48:30 - 48:31] Você põe no segmento
[48:31 - 48:32] ou tira do segmento?
[48:32 - 48:34] Eu já fiz as duas formas,
[48:34 - 48:35] eu já fiz por tag,
[48:35 - 48:36] eu já fiz por segmento,
[48:36 - 48:36] exatamente,
[48:37 - 48:37] eu ponho no segmento,
[48:37 - 48:38] tiro no segmento.
[48:40 - 48:40] É, porque assim,
[48:41 - 48:42] eu particularmente,
[48:42 - 48:43] eu vou mostrar para vocês aqui,
[48:43 - 48:44] eu já gosto de usar
[48:44 - 48:47] a questão de um campo,
[48:47 - 48:47] né?
[48:48 - 48:49] Então, por exemplo,
[48:49 - 48:50] eu venho aqui,
[48:50 - 48:51] eu crio um campo,
[48:52 - 48:53] eu vou aqui nos campos
[48:53 - 48:54] personalizados,
[48:54 - 48:56] eu vou criar um campo ali
[48:56 - 48:57] chamado de opt-in,
[48:57 - 48:57] por exemplo,
[48:58 - 48:58] né?
[48:58 - 48:58] Então,
[48:59 - 49:00] vamos pegar aqui,
[49:01 - 49:02] um campo novo,
[49:02 - 49:03] um novo campo,
[49:03 - 49:03] né?
[49:04 - 49:05] Eu vou chamar ele de
[49:05 - 49:06] opt-in,
[49:07 - 49:07] vamos pô,
[49:08 - 49:10] realizou o opt-in.
[49:13 - 49:13] Esse é um,
[49:13 - 49:14] vamos perguntar para mim,
[49:14 - 49:14] Luiz,
[49:15 - 49:16] por que que você faz
[49:16 - 49:17] num campo?
[49:18 - 49:18] Né?
[49:19 - 49:19] Claro pra vocês,
[49:20 - 49:21] não tem jeito certo,
[49:21 - 49:22] não tem jeito errado,
[49:23 - 49:23] né?
[49:23 - 49:23] Assim,
[49:23 - 49:24] de fazer isso daí,
[49:24 - 49:26] dá para fazer a mesma coisa
[49:26 - 49:27] com tag,
[49:27 - 49:28] com segmento,
[49:28 - 49:29] com estágio,
[49:29 - 49:29] né?
[49:30 - 49:31] A mesma coisa.
[49:32 - 49:33] A única vantagem
[49:33 - 49:34] que eu dou de dica
[49:34 - 49:35] para vocês
[49:35 - 49:36] em fazer com o campo
[49:36 - 49:38] é que quando eu uso
[49:38 - 49:38] um campo,
[49:38 - 49:39] eu posso utilizar
[49:39 - 49:40] o recurso
[49:40 - 49:41] do conteúdo dinâmico.
[49:42 - 49:42] A gente viu
[49:42 - 49:43] na aula do e-mail,
[49:44 - 49:44] né?
[49:44 - 49:45] A gente pode pôr
[49:45 - 49:46] ali um conteúdo dinâmico.
[49:46 - 49:47] Às vezes,
[49:47 - 49:48] para a pessoa
[49:48 - 49:49] que fez o opt-in,
[49:50 - 49:51] você pode pôr
[49:51 - 49:52] um conteúdo a mais
[49:52 - 49:52] para ela.
[49:52 - 49:53] Ou a pessoa
[49:53 - 49:54] que não fez o opt-in,
[49:54 - 49:55] não concluiu ainda,
[49:56 - 49:57] você pode colocar
[49:57 - 49:58] um outro conteúdo
[49:58 - 49:58] para ela,
[49:58 - 49:59] né?
[49:59 - 49:59] Então,
[49:59 - 50:01] na sua newsletter
[50:01 - 50:01] normal,
[50:02 - 50:03] no seu,
[50:03 - 50:04] você pode só
[50:04 - 50:05] dar um blefe.
[50:05 - 50:06] Então,
[50:06 - 50:07] a pessoa fez o opt-in,
[50:08 - 50:09] porque lá no campo dinâmico,
[50:09 - 50:09] pessoal,
[50:09 - 50:10] no conteúdo dinâmico,
[50:11 - 50:12] eu só vou conseguir buscar
[50:12 - 50:13] informações de campos
[50:13 - 50:14] do contato,
[50:14 - 50:14] né?
[50:14 - 50:15] Eu não consigo buscar
[50:15 - 50:16] tag, segmento lá,
[50:16 - 50:18] acaba sendo mais os campos.
[50:18 - 50:19] Então,
[50:19 - 50:20] eu salvando a informação
[50:20 - 50:20] no campo,
[50:21 - 50:22] eu tenho esse benefício
[50:22 - 50:22] de ali.
[50:23 - 50:23] Então,
[50:23 - 50:23] imagina que
[50:23 - 50:24] nas minhas
[50:24 - 50:25] newsletters normais,
[50:25 - 50:25] né?
[50:26 - 50:27] Eu vou ter uma
[50:27 - 50:28] verificação lá.
[50:29 - 50:29] Se o cara for
[50:29 - 50:32] para o contato meu,
[50:32 - 50:33] ele fez o opt-in,
[50:34 - 50:34] né?
[50:34 - 50:35] Eu posso pôr uma mensagem
[50:35 - 50:36] lá para ele.
[50:36 - 50:37] Ou eu posso deixar
[50:37 - 50:37] em branco.
[50:38 - 50:39] Se o cara não
[50:39 - 50:40] fez o opt-in,
[50:40 - 50:41] eu posso dar um blefe
[50:41 - 50:42] lá para conseguir
[50:42 - 50:43] o opt-in dele,
[50:43 - 50:43] né?
[50:43 - 50:44] Eu posso colocar assim,
[50:44 - 50:44] ó.
[50:45 - 50:45] Olá, Thiago,
[50:45 - 50:46] tudo bem?
[50:47 - 50:47] Você ainda não
[50:47 - 50:49] confirmou a sua
[50:49 - 50:50] inscrição na
[50:50 - 50:50] minha newsletter.
[50:51 - 50:52] Clique aqui para
[50:52 - 50:54] confirmar e evitar,
[50:54 - 50:54] né?
[50:55 - 50:56] E evitar aí de você
[50:56 - 50:57] parar de receber
[50:57 - 50:58] as minhas
[50:58 - 50:59] comunicações,
[50:59 - 50:59] por exemplo.
[51:00 - 51:01] Eu não vou fazer isso,
[51:01 - 51:02] mas eu estou
[51:02 - 51:03] dando um caô
[51:03 - 51:04] no Thiago ali,
[51:04 - 51:04] tá entendendo?
[51:05 - 51:05] Vamos ver se o Thiago
[51:05 - 51:06] vai clicar nesse link aqui.
[51:07 - 51:07] Não,
[51:07 - 51:08] se ele ler o meu e-mail,
[51:08 - 51:09] ele vai ver aquilo ali.
[51:09 - 51:10] Quem sabe aquilo ali
[51:10 - 51:11] não faz com que ele
[51:11 - 51:12] clique lá e confirme
[51:12 - 51:13] o opt-in.
[51:13 - 51:14] Né?
[51:14 - 51:15] Porque às vezes,
[51:15 - 51:15] pessoal,
[51:15 - 51:16] a pessoa não confirma
[51:16 - 51:17] o seu opt-in
[51:17 - 51:19] no e-mail de opt-in,
[51:19 - 51:21] mas ela pode confirmar
[51:21 - 51:21] esse opt-in aí
[51:21 - 51:22] de outra maneira,
[51:22 - 51:22] né?
[51:23 - 51:23] Eu só quero saber
[51:23 - 51:25] se ela teve a boa vontade,
[51:25 - 51:27] se ela teve ali a...
[51:27 - 51:28] se compensou mesmo
[51:28 - 51:29] para ela
[51:29 - 51:30] confirmar o cadastro
[51:30 - 51:31] comigo, né?
[51:31 - 51:32] Uma coisa é o teu
[51:32 - 51:33] Thiago na base,
[51:33 - 51:34] outra coisa é o teu
[51:34 - 51:35] Thiago na base
[51:35 - 51:36] e ele falando
[51:36 - 51:37] que ele quer receber
[51:37 - 51:38] o meu conteúdo,
[51:38 - 51:38] né?
[51:38 - 51:39] É um passo a mais
[51:39 - 51:40] que ele deu, né?
[51:41 - 51:42] É...
[51:42 - 51:43] Aquela história,
[51:43 - 51:44] o pessoal fala,
[51:44 - 51:44] né?
[51:44 - 51:45] Uma coisa é namorar,
[51:45 - 51:45] outra coisa é namorar
[51:45 - 51:46] sério, né?
[51:47 - 51:47] Então, assim,
[51:47 - 51:48] eu tenho que ter
[51:48 - 51:50] essa noção, né?
[51:50 - 51:51] Eu tenho que ter
[51:51 - 51:52] essa separação
[51:52 - 51:52] na minha base.
[51:53 - 51:53] Então,
[51:54 - 51:54] ah, Luiz,
[51:54 - 51:55] a minha campanha
[51:55 - 51:56] de opt-in
[51:56 - 51:57] é uma campanha
[51:57 - 51:57] que ela se estende.
[51:58 - 51:58] Enquanto o cara
[51:58 - 51:59] não fizer,
[52:00 - 52:01] eu vou dar chance
[52:01 - 52:02] para ele fazer, né?
[52:02 - 52:02] Eu vou continuar
[52:02 - 52:03] mandando e-mail
[52:03 - 52:03] para ele,
[52:04 - 52:04] sem problema,
[52:04 - 52:05] mesmo estando
[52:05 - 52:06] com pouca expectativa.
[52:06 - 52:07] mas eu quero
[52:07 - 52:08] insistentemente
[52:08 - 52:09] saber
[52:09 - 52:10] até o dia
[52:10 - 52:11] que demorou
[52:11 - 52:11] para o Thiago
[52:11 - 52:11] ir ali
[52:11 - 52:12] e clicar
[52:12 - 52:13] naquele campo,
[52:13 - 52:14] né?
[52:14 - 52:15] Então, pessoal,
[52:15 - 52:16] é uma maneira
[52:16 - 52:16] que vocês têm
[52:16 - 52:18] de conhecer
[52:18 - 52:19] melhor a sua base,
[52:19 - 52:19] né?
[52:19 - 52:21] e oferecer
[52:21 - 52:22] essa possibilidade
[52:22 - 52:22] não só
[52:22 - 52:23] nessa campanhazinha
[52:23 - 52:24] que é mais simples
[52:24 - 52:25] de mandar um opt-in,
[52:25 - 52:27] clicou lá no ativo,
[52:27 - 52:27] eu mudo o valor
[52:27 - 52:28] do campo dele,
[52:28 - 52:30] não só ali, né?
[52:30 - 52:32] Mas você dá
[52:32 - 52:33] mais possibilidades
[52:33 - 52:34] de opt-in.
[52:34 - 52:35] Fazendo pelo campo,
[52:35 - 52:36] eu posso colocar
[52:36 - 52:37] no conteúdo dinâmico.
[52:38 - 52:38] Beleza aqui?
[52:40 - 52:42] Alguém tem algum comentário
[52:42 - 52:42] aqui,
[52:42 - 52:43] alguma dúvida aqui?
[52:45 - 52:47] Outro motivo...
[52:47 - 52:47] Luiz.
[52:47 - 52:47] Oi?
[52:48 - 52:49] Se o cara, por exemplo,
[52:50 - 52:51] não clicar
[52:51 - 52:52] no primeiro e-mail
[52:52 - 52:53] de dupla confirmação,
[52:54 - 52:54] eu posso mandar
[52:54 - 52:55] uma mensagem
[52:55 - 52:56] de WhatsApp
[52:56 - 52:56] meio que para dar
[52:56 - 52:57] uma acelerada nele
[52:57 - 52:57] falando,
[52:58 - 52:58] ó, vai lá no seu e-mail
[52:58 - 52:59] que tem um link
[52:59 - 53:01] para você confirmar.
[53:01 - 53:02] Pode?
[53:02 - 53:03] Pode também.
[53:03 - 53:04] Assim,
[53:04 - 53:05] aí, ô Thiago,
[53:05 - 53:06] aí é boa
[53:06 - 53:07] essa pergunta sua
[53:07 - 53:08] pelo seguinte,
[53:08 - 53:09] dependendo
[53:09 - 53:10] de quantos canais
[53:10 - 53:11] você usa,
[53:11 - 53:12] você pode querer
[53:12 - 53:13] fazer o opt-in
[53:13 - 53:14] por canal.
[53:15 - 53:16] Então,
[53:16 - 53:16] imagina, Thiago,
[53:17 - 53:17] num e-mail,
[53:17 - 53:18] num formulário
[53:18 - 53:18] que eu pedi
[53:18 - 53:19] o seu nome
[53:19 - 53:20] e o telefone,
[53:20 - 53:20] né?
[53:21 - 53:22] E aí você vai criar,
[53:22 - 53:22] ok,
[53:23 - 53:23] ó,
[53:23 - 53:23] você pôs assim,
[53:23 - 53:23] ó,
[53:23 - 53:25] realizou o opt-in
[53:25 - 53:26] e-mail,
[53:27 - 53:27] né?
[53:27 - 53:27] Eu vou ter um campo
[53:27 - 53:28] onde eu vou controlar
[53:28 - 53:30] se você apertou
[53:30 - 53:31] que quer receber
[53:31 - 53:32] num e-mail,
[53:32 - 53:32] né?
[53:33 - 53:34] Mas que você falou,
[53:34 - 53:35] eu posso mandar
[53:35 - 53:36] um zap também
[53:36 - 53:37] para o custódio.
[53:37 - 53:37] Fala, custódio,
[53:37 - 53:38] tudo bom?
[53:39 - 53:40] É,
[53:40 - 53:41] o WhatsApp,
[53:42 - 53:43] se você usar lá
[53:43 - 53:44] a API oficial,
[53:44 - 53:45] ou até o mesmo aí,
[53:45 - 53:47] dependendo de quem usa
[53:47 - 53:48] aquelas APIs paralelas,
[53:49 - 53:49] também tem a opção
[53:49 - 53:50] de você pôr o botão,
[53:50 - 53:50] né?
[53:51 - 53:51] Então,
[53:52 - 53:53] o Carlos montou
[53:53 - 53:53] uma campanha,
[53:53 - 53:54] o custódio entrou
[53:54 - 53:55] na campanha do Carlos,
[53:55 - 53:56] o Carlos mandou
[53:56 - 53:56] um e-mail para ele,
[53:57 - 53:57] custódio,
[53:57 - 53:57] tudo bom?
[53:58 - 53:59] Confirma aqui
[53:59 - 53:59] que você quer
[53:59 - 54:00] continuar recebendo
[54:00 - 54:01] as minhas newsletters,
[54:02 - 54:02] né?
[54:02 - 54:03] Para eu poder
[54:03 - 54:03] continuar conversando
[54:03 - 54:04] com você aqui,
[54:05 - 54:05] né?
[54:05 - 54:05] E o custódio
[54:05 - 54:06] vai lá e confirma
[54:06 - 54:07] no e-mail.
[54:07 - 54:10] Aí o Carlos
[54:10 - 54:11] espera uma hora
[54:11 - 54:12] e ele manda
[54:12 - 54:12] um zap
[54:12 - 54:13] para o custódio.
[54:13 - 54:13] Oi, custódio,
[54:13 - 54:14] tudo bom?
[54:14 - 54:15] Vamos supor que o custódio
[54:15 - 54:16] confirmou lá o e-mail.
[54:17 - 54:18] O Carlos
[54:18 - 54:19] fala assim,
[54:19 - 54:19] ó, custódio,
[54:19 - 54:19] tudo bom?
[54:20 - 54:20] Olha só,
[54:20 - 54:22] eu também posso
[54:22 - 54:23] comunicar por aqui
[54:23 - 54:24] quando eu fizer
[54:24 - 54:25] novos webinars,
[54:26 - 54:26] né?
[54:26 - 54:26] Então,
[54:26 - 54:27] assim você vai poder
[54:27 - 54:28] participar dos eventos
[54:28 - 54:29] ao vivo,
[54:29 - 54:29] né?
[54:29 - 54:30] Ou então conteúdos
[54:30 - 54:31] que eu só mando
[54:31 - 54:31] pelo WhatsApp,
[54:32 - 54:32] eu não mando
[54:32 - 54:33] por e-mail.
[54:33 - 54:34] Vamos supor que você
[54:34 - 54:34] faça isso daí,
[54:35 - 54:35] né?
[54:35 - 54:36] E aí o custódio
[54:36 - 54:36] falou,
[54:36 - 54:37] aí marcou não.
[54:38 - 54:38] Então,
[54:38 - 54:39] no e-mail,
[54:39 - 54:40] o custódio fez
[54:40 - 54:41] o opt-in.
[54:41 - 54:42] No WhatsApp,
[54:42 - 54:43] o custódio não fez.
[54:44 - 54:44] Entendeu ou não?
[54:45 - 54:46] Vamos dizer assim,
[54:46 - 54:48] ele pode
[54:48 - 54:49] montar
[54:49 - 54:50] essa regra,
[54:50 - 54:50] né?
[54:51 - 54:52] E por campo,
[54:52 - 54:53] fica legal,
[54:53 - 54:53] né?
[54:53 - 54:54] Fica legal fazer isso daí.
[54:54 - 54:55] Imagina,
[54:55 - 54:55] Tiago,
[54:55 - 54:56] que uma pessoa
[54:56 - 54:58] no e-mail,
[54:58 - 54:58] né?
[54:58 - 54:59] No e-mail,
[55:00 - 55:01] você poder colocar
[55:01 - 55:02] lá um conteúdo
[55:02 - 55:02] dinâmico
[55:02 - 55:03] para quem não
[55:03 - 55:04] fez o opt-in
[55:04 - 55:05] ou para quem
[55:05 - 55:05] está pendente,
[55:05 - 55:06] a gente vai ver aqui
[55:06 - 55:07] que são três status,
[55:07 - 55:07] né?
[55:07 - 55:08] Eu tenho três
[55:08 - 55:09] níveis de opt-in,
[55:09 - 55:11] enquanto a pessoa
[55:11 - 55:13] não fez o opt-in,
[55:13 - 55:14] eu posso pôr um
[55:14 - 55:15] textinho no e-mail
[55:15 - 55:16] para ela falando
[55:16 - 55:17] de outros canais também.
[55:17 - 55:17] Olha,
[55:17 - 55:18] você também pode
[55:18 - 55:19] receber meus conteúdos
[55:19 - 55:20] no WhatsApp
[55:20 - 55:20] para a pessoa
[55:20 - 55:21] poder clicar ali,
[55:21 - 55:22] entendeu?
[55:22 - 55:22] Então,
[55:22 - 55:23] se ela falou que não,
[55:23 - 55:24] eu não mostro mais.
[55:25 - 55:26] Se ela falou que sim,
[55:26 - 55:27] eu não mostro mais.
[55:27 - 55:28] Se ela não falou nada,
[55:28 - 55:29] eu continuo mostrando,
[55:29 - 55:29] entendeu?
[55:30 - 55:30] Então,
[55:30 - 55:31] essa maneira de você
[55:31 - 55:32] fazer com campo
[55:32 - 55:32] fica um pouquinho
[55:32 - 55:33] mais flexível
[55:33 - 55:34] para você.
[55:35 - 55:35] Até para você
[55:35 - 55:36] poder usar
[55:36 - 55:37] em outros canais.
[55:39 - 55:39] Beleza?
[55:39 - 55:42] meu campo aqui,
[55:42 - 55:43] eu vou chamar então agora,
[55:44 - 55:45] em homenagem ao Tiago,
[55:45 - 55:46] eu vou chamar opt-in e-mail.
[55:47 - 55:48] E eu vou nomear ele aqui,
[55:48 - 55:50] opt-in e-mail.
[55:52 - 55:54] E aí entra mais uma dica
[55:54 - 55:54] para vocês.
[55:55 - 55:56] Luiz,
[55:56 - 55:57] não podia ser segmento,
[55:57 - 55:57] tag,
[55:58 - 55:58] estágio?
[55:59 - 55:59] Pode.
[55:59 - 56:01] Eu gosto de colocar por campo
[56:01 - 56:01] porque a gente vai ter
[56:01 - 56:02] aula do Metabase.
[56:03 - 56:04] Na hora de você montar
[56:04 - 56:06] um relatório,
[56:06 - 56:07] é legal você poder
[56:07 - 56:08] montar um relatório
[56:08 - 56:09] através do opt-in do cara.
[56:10 - 56:10] Então,
[56:10 - 56:12] eu tenho taxa de abertura
[56:12 - 56:13] para quem fez opt-in
[56:13 - 56:14] e eu tenho taxa de abertura
[56:14 - 56:15] para quem não fez opt-in.
[56:16 - 56:17] Eu salvando a informação
[56:17 - 56:18] no próprio contato,
[56:19 - 56:19] fica mais fácil
[56:19 - 56:21] eu poder juntar os dados
[56:21 - 56:21] ali na hora de montar
[56:21 - 56:22] um relatório.
[56:22 - 56:23] Eu tenho uma tabela
[56:23 - 56:24] menos para pesquisar.
[56:24 - 56:26] Como já está no contato,
[56:26 - 56:27] fica mais fácil.
[56:28 - 56:29] Que também é uma informação
[56:29 - 56:30] que a maioria das pessoas
[56:30 - 56:31] simplesmente ignora.
[56:32 - 56:34] Se eu vou ter uma taxa
[56:34 - 56:35] de opt-in
[56:35 - 56:36] para o cara
[56:36 - 56:37] que deu um passo além
[56:37 - 56:38] e marcou lá
[56:38 - 56:39] que quer receber
[56:39 - 56:40] e eu vou ter
[56:40 - 56:41] uma outra taxa de opt-in
[56:41 - 56:42] para essa turma aí
[56:42 - 56:43] que,
[56:43 - 56:44] uma taxa de abertura,
[56:44 - 56:45] para essa turma aí
[56:45 - 56:46] que não se deu o trabalho
[56:46 - 56:47] de confirmar.
[56:47 - 56:49] Pode até ser
[56:49 - 56:50] que o cara abra o seu e-mail,
[56:50 - 56:51] participe,
[56:52 - 56:54] e você continue
[56:54 - 56:55] tentando o opt-in dele,
[56:56 - 56:57] assim ali,
[56:57 - 56:58] mas é bom você ter
[56:58 - 57:00] essa avaliação.
[57:01 - 57:01] Taxa de abertura,
[57:02 - 57:02] taxa de engajamento
[57:02 - 57:03] para quem confirmou,
[57:03 - 57:04] taxa de abertura,
[57:04 - 57:05] taxa de engajamento
[57:05 - 57:06] para quem não confirmou.
[57:07 - 57:08] Eu, particularmente,
[57:09 - 57:10] não sou muito fã
[57:10 - 57:12] de você ignorar
[57:12 - 57:13] o cara que não fez opt-in.
[57:14 - 57:15] Eu acho que se ele entrou ali,
[57:16 - 57:16] beleza,
[57:17 - 57:18] mas lembra-se disso.
[57:18 - 57:20] Quando vocês lembraram do opt-in,
[57:20 - 57:21] lembrem em relação
[57:21 - 57:22] à expectativa.
[57:22 - 57:24] Não alimentem a expectativa
[57:24 - 57:25] com esse cara,
[57:25 - 57:27] mas continuam ali
[57:27 - 57:28] a comunicação com ele.
[57:29 - 57:29] Beleza aqui?
[57:29 - 57:30] Tudo certo, Thiago?
[57:30 - 57:31] A Rose?
[57:32 - 57:33] O Carlos?
[57:34 - 57:35] Beleza, beleza.
[57:37 - 57:37] Belezinha.
[57:39 - 57:39] Beleza.
[57:40 - 57:40] Aí, pessoal,
[57:40 - 57:41] eu tenho aqui
[57:41 - 57:43] o campo selecione.
[57:43 - 57:45] E nesse campo selecione,
[57:45 - 57:46] eu gosto de criar
[57:46 - 57:47] três status
[57:47 - 57:48] para o meu opt-in.
[57:48 - 57:49] Eu vou ter um status
[57:49 - 57:50] chamado
[57:50 - 57:51] pendente,
[57:51 - 57:55] peraí,
[57:56 - 57:56] não é pendente não,
[57:56 - 57:58] é o...
[57:58 - 58:00] Ai, que nome que eu uso mesmo.
[58:02 - 58:03] É o não
[58:03 - 58:06] iniciado.
[58:07 - 58:09] Eu vou ter o pendente.
[58:11 - 58:13] Eu vou ter o realizado.
[58:14 - 58:15] Se você quiser,
[58:15 - 58:16] se você for realmente
[58:16 - 58:17] muito...
[58:17 - 58:18] Vamos usar o pendente,
[58:18 - 58:19] o não
[58:19 - 58:20] realizar.
[58:21 - 58:22] Então, vamos fazer com três
[58:22 - 58:22] para ficar mais fácil
[58:22 - 58:23] para vocês.
[58:24 - 58:25] Por padrão, pessoal,
[58:25 - 58:27] todo mundo vai ser pendente.
[58:28 - 58:28] Ou seja,
[58:28 - 58:29] entrou na minha base,
[58:30 - 58:30] opt-in
[58:30 - 58:31] descarta pendente.
[58:32 - 58:33] A parte boa
[58:33 - 58:34] de você fazer assim
[58:34 - 58:35] é que você vai forçar
[58:35 - 58:36] todo mundo
[58:36 - 58:36] a fazer
[58:36 - 58:37] esse opt-in
[58:37 - 58:38] até mesmo
[58:38 - 58:40] quem já é contato.
[58:40 - 58:41] Então,
[58:41 - 58:41] eu vou vir aqui,
[58:41 - 58:42] por exemplo,
[58:42 - 58:42] e eu vou colocar,
[58:43 - 58:43] eu vou salvar
[58:43 - 58:45] como pendente
[58:45 - 58:48] realizado
[58:48 - 58:50] e aqui eu vou
[58:50 - 58:51] pôr como não
[58:51 - 58:52] realizado.
[58:53 - 58:54] Lembrando sempre,
[58:54 - 58:54] pessoal,
[58:54 - 58:55] que eu estou fazendo
[58:55 - 58:56] daqui dessa maneira,
[58:56 - 58:57] organizando meu banco
[58:57 - 58:58] de dados bonitinho
[58:58 - 58:58] assim,
[58:59 - 58:59] para lá na frente
[58:59 - 59:00] a gente poder usar
[59:00 - 59:01] isso aqui do Metabase,
[59:01 - 59:02] para a gente poder
[59:02 - 59:03] montar um relatório.
[59:03 - 59:03] Então,
[59:04 - 59:04] eu posso,
[59:05 - 59:05] eu vou ter pendente,
[59:06 - 59:06] ou seja,
[59:06 - 59:07] todo mundo que está
[59:07 - 59:08] no meu Maltic,
[59:09 - 59:09] ele está com
[59:09 - 59:10] opt-in pendente.
[59:11 - 59:12] Eu vou mandar
[59:12 - 59:13] uma série de e-mails
[59:13 - 59:14] ali para ele,
[59:14 - 59:15] imagina o Tiago
[59:15 - 59:15] vai falar assim,
[59:15 - 59:15] ah, Luiz,
[59:15 - 59:16] eu mandei,
[59:16 - 59:17] quem falou,
[59:17 - 59:18] três e-mails
[59:18 - 59:18] para o cara,
[59:18 - 59:19] mandei três e-mails
[59:19 - 59:19] para o Luiz.
[59:21 - 59:22] Enquanto o Luiz
[59:22 - 59:23] está na campanha,
[59:24 - 59:25] o Luiz é pendente.
[59:25 - 59:26] Se o Luiz
[59:26 - 59:27] confirmar
[59:27 - 59:28] em algum
[59:28 - 59:29] desses três e-mails,
[59:30 - 59:30] eu marco
[59:30 - 59:31] como opt-in
[59:31 - 59:31] realizado.
[59:32 - 59:33] Mas passou
[59:33 - 59:34] o terceiro e-mail,
[59:34 - 59:35] eu esperei
[59:35 - 59:36] mais uma semana
[59:36 - 59:36] ainda,
[59:36 - 59:37] para ver se dava
[59:37 - 59:38] chance do Luiz
[59:38 - 59:39] clicar lá no ativo,
[59:39 - 59:41] Luiz não
[59:41 - 59:41] clicou mesmo,
[59:41 - 59:42] eu vou mudar
[59:42 - 59:43] para não realizado.
[59:44 - 59:44] Ou seja,
[59:44 - 59:46] ele não é mais pendente.
[59:46 - 59:46] O pendente,
[59:46 - 59:48] eu não fiz
[59:48 - 59:49] ou estou fazendo
[59:49 - 59:50] o opt-in
[59:50 - 59:50] dele.
[59:51 - 59:51] Esse cara aqui,
[59:51 - 59:53] eu fiz a campanha,
[59:53 - 59:54] mas ele não passou.
[59:55 - 59:55] E esse cara aqui,
[59:56 - 59:56] eu fiz a campanha,
[59:56 - 59:57] ele passou.
[59:57 - 59:58] Pegaram aqui,
[59:58 - 59:58] pessoal,
[59:58 - 59:59] essa questão aqui?
[01:00:00 - 01:00:00] Luiz,
[01:00:00 - 01:00:02] mas depois que você
[01:00:02 - 01:00:02] coloca lá
[01:00:02 - 01:00:03] não realizado,
[01:00:03 - 01:00:04] vamos supor que
[01:00:04 - 01:00:05] esse contato daqui
[01:00:05 - 01:00:06] a 30 dias
[01:00:06 - 01:00:06] ele vai lá
[01:00:06 - 01:00:07] e clica,
[01:00:07 - 01:00:08] aí ele muda
[01:00:08 - 01:00:09] o status, né?
[01:00:10 - 01:00:10] Isso,
[01:00:11 - 01:00:11] porque eu vou fazer
[01:00:11 - 01:00:12] uma outra campanha
[01:00:12 - 01:00:13] para confirmar isso daqui.
[01:00:13 - 01:00:15] que eu fico vendo
[01:00:15 - 01:00:16] nas minhas listagens,
[01:00:16 - 01:00:17] tem gente que demora
[01:00:17 - 01:00:17] 30,
[01:00:17 - 01:00:19] 40 dias para abrir e-mail.
[01:00:19 - 01:00:20] E outra,
[01:00:20 - 01:00:22] também vai em questão
[01:00:22 - 01:00:22] de confiança,
[01:00:22 - 01:00:23] porque assim,
[01:00:23 - 01:00:24] uma outra coisa que é legal
[01:00:24 - 01:00:25] vocês fazerem,
[01:00:25 - 01:00:26] como o Maltic salva
[01:00:26 - 01:00:28] a data que a pessoa entrou,
[01:00:28 - 01:00:30] você pode montar
[01:00:30 - 01:00:31] uma campanha inicial
[01:00:31 - 01:00:32] obrigatória
[01:00:32 - 01:00:33] para passar,
[01:00:33 - 01:00:33] mas essa daí,
[01:00:34 - 01:00:36] se o cara não confirmou,
[01:00:36 - 01:00:37] mas ele está abrindo e-mail,
[01:00:37 - 01:00:38] você pode fazer
[01:00:38 - 01:00:39] uma vista grossa
[01:00:39 - 01:00:39] para ele,
[01:00:39 - 01:00:40] vamos dizer assim.
[01:00:40 - 01:00:41] mas vai ter aquele cara
[01:00:41 - 01:00:42] que está seis meses
[01:00:42 - 01:00:43] na base
[01:00:43 - 01:00:45] e ele abriu,
[01:00:45 - 01:00:46] vamos supor que o custódio
[01:00:46 - 01:00:47] manda e-mail toda semana,
[01:00:48 - 01:00:49] e o cara está seis meses
[01:00:49 - 01:00:50] na base
[01:00:50 - 01:00:51] e abriu menos
[01:00:51 - 01:00:52] de cinco e-mails.
[01:00:53 - 01:00:54] Esse aí
[01:00:54 - 01:00:55] é um cara
[01:00:55 - 01:00:55] que você pode vir aqui
[01:00:55 - 01:00:56] e marcar ele
[01:00:56 - 01:00:57] como não realizado
[01:00:57 - 01:00:59] e filtrar esses caras
[01:00:59 - 01:01:00] e fazer uma nova
[01:01:00 - 01:01:01] campanha para ele.
[01:01:02 - 01:01:02] Então,
[01:01:02 - 01:01:03] eu vou ter uma campanha
[01:01:03 - 01:01:04] oficial para quem
[01:01:04 - 01:01:04] entrou hoje
[01:01:04 - 01:01:06] e daqui a três meses
[01:01:06 - 01:01:08] ou daqui a seis meses
[01:01:08 - 01:01:08] eu posso fazer
[01:01:08 - 01:01:09] uma outra campanha
[01:01:09 - 01:01:10] para esse cara
[01:01:10 - 01:01:12] para ver se dessa vez
[01:01:12 - 01:01:13] ele engaja.
[01:01:14 - 01:01:15] Pegou, pessoal,
[01:01:15 - 01:01:15] essa questão aqui?
[01:01:15 - 01:01:15] Então,
[01:01:16 - 01:01:17] de eu ter três status,
[01:01:17 - 01:01:18] todo mundo vai ser pendente,
[01:01:19 - 01:01:20] todo mundo é pendente,
[01:01:21 - 01:01:21] né?
[01:01:21 - 01:01:22] Quem confirmar
[01:01:22 - 01:01:24] vai ser realizado,
[01:01:24 - 01:01:25] quem passar pela...
[01:01:25 - 01:01:26] Aqui eu fiz errado aqui,
[01:01:26 - 01:01:27] realizado.
[01:01:28 - 01:01:29] Quem passar pela campanha
[01:01:29 - 01:01:32] e não clicar em lugar nenhum
[01:01:32 - 01:01:34] vai ser um não realizado.
[01:01:35 - 01:01:35] Beleza?
[01:01:35 - 01:01:35] Aqui?
[01:01:38 - 01:01:38] Aqui.
[01:01:40 - 01:01:44] Então,
[01:01:44 - 01:01:44] assim,
[01:01:44 - 01:01:45] aí também,
[01:01:46 - 01:01:47] vai também de vocês
[01:01:47 - 01:01:49] como que vocês vão
[01:01:49 - 01:01:51] organizar a sua base.
[01:01:52 - 01:01:53] Uma outra coisa
[01:01:53 - 01:01:54] que eu dou de dica
[01:01:54 - 01:01:54] para vocês,
[01:01:54 - 01:01:56] na listagem de contato,
[01:01:56 - 01:01:57] legal você colocar lá.
[01:01:58 - 01:01:58] Então,
[01:01:58 - 01:01:59] você vem aqui em configurações,
[01:01:59 - 01:02:00] a gente viu
[01:02:00 - 01:02:00] isso aqui na hora
[01:02:00 - 01:02:01] de configurações,
[01:02:01 - 01:02:03] configurações de contato,
[01:02:03 - 01:02:05] eu posso pôr que opt-in e-mail,
[01:02:06 - 01:02:06] né?
[01:02:06 - 01:02:06] Então,
[01:02:06 - 01:02:07] eu vou tirar,
[01:02:07 - 01:02:07] por exemplo,
[01:02:07 - 01:02:07] aqui,
[01:02:08 - 01:02:09] aqui,
[01:02:09 - 01:02:10] eu vou colocar
[01:02:10 - 01:02:12] no finalzinho,
[01:02:12 - 01:02:13] opt-in e-mail.
[01:02:14 - 01:02:15] Salvar aqui.
[01:02:16 - 01:02:16] Então,
[01:02:16 - 01:02:17] na hora que eu for listar lá
[01:02:17 - 01:02:18] os contatos,
[01:02:18 - 01:02:18] vai aparecer para mim
[01:02:18 - 01:02:20] se a pessoa tem opt-in,
[01:02:20 - 01:02:20] não tem opt-in, né?
[01:02:21 - 01:02:22] Beleza aqui, pessoal,
[01:02:22 - 01:02:23] essa parte de criar o campo
[01:02:23 - 01:02:24] e marcar os três status?
[01:02:24 - 01:02:25] Tudo tranquilo?
[01:02:27 - 01:02:28] Alguma dúvida aqui?
[01:02:28 - 01:02:28] Posso continuar?
[01:02:31 - 01:02:34] Aí, pessoal,
[01:02:34 - 01:02:34] o que acontece?
[01:02:35 - 01:02:36] Eu vou vir aqui,
[01:02:36 - 01:02:37] você viu que tem uma galera
[01:02:37 - 01:02:39] que está com opt-in em branco?
[01:02:40 - 01:02:41] É uma coisa que a gente vai ter
[01:02:41 - 01:02:42] que lidar com isso aqui,
[01:02:43 - 01:02:44] opt-in em branco
[01:02:44 - 01:02:45] e o pendente,
[01:02:45 - 01:02:46] eu vou considerar
[01:02:46 - 01:02:47] como a mesma coisa, tá?
[01:02:47 - 01:02:48] Daqui a pouco,
[01:02:48 - 01:02:48] a gente vai montar
[01:02:48 - 01:02:49] um segmento isso daqui.
[01:02:50 - 01:02:51] E o que vai fazer a pessoa
[01:02:51 - 01:02:53] fazer o opt-in comigo?
[01:02:53 - 01:02:55] Eu vou criar um ativo.
[01:02:55 - 01:02:56] Então,
[01:02:56 - 01:02:57] eu vou criar um asset aqui.
[01:02:57 - 01:02:58] Esse ativo,
[01:02:59 - 01:03:00] eu vou colocar ele
[01:03:00 - 01:03:01] em todos os meus e-mails.
[01:03:01 - 01:03:02] vai ser o confirma
[01:03:02 - 01:03:05] opt-in.
[01:03:05 - 01:03:06] Esse ativo aqui, ó.
[01:03:07 - 01:03:08] É o que o Custodio perguntou, né?
[01:03:08 - 01:03:09] O Custodio falou assim,
[01:03:10 - 01:03:10] ah, Luiz,
[01:03:11 - 01:03:12] eu mandei o e-mail para o cara,
[01:03:12 - 01:03:13] esperou uma semana,
[01:03:14 - 01:03:15] ele não interagiu
[01:03:15 - 01:03:16] com nenhum dos e-mails
[01:03:16 - 01:03:16] que eu mandei,
[01:03:17 - 01:03:18] eu vou marcar como não realizado
[01:03:18 - 01:03:20] para ter um controle aqui.
[01:03:20 - 01:03:21] Mas e o dia
[01:03:21 - 01:03:22] que ele abrisse?
[01:03:22 - 01:03:24] E se ele voltou lá,
[01:03:24 - 01:03:27] o cara voltou no tempo aí,
[01:03:27 - 01:03:28] ele abriu lá o e-mail dele,
[01:03:28 - 01:03:29] o primeiro e-mail,
[01:03:29 - 01:03:30] ele achou lá e falou,
[01:03:30 - 01:03:33] vou confirmar aqui, né?
[01:03:33 - 01:03:34] Ele clicou.
[01:03:34 - 01:03:35] Aí sim,
[01:03:35 - 01:03:36] eu vou montar uma outra campanha
[01:03:36 - 01:03:37] para tratar essa exceção aí, né?
[01:03:38 - 01:03:39] Essa galera que confirma depois.
[01:03:40 - 01:03:42] Mas o que vai fazer o cara sair
[01:03:42 - 01:03:44] para realizado
[01:03:44 - 01:03:46] vai ser ele baixar esse ativo aqui.
[01:03:47 - 01:03:48] Tudo certo aqui, pessoal,
[01:03:48 - 01:03:49] em relação a isso daqui?
[01:03:50 - 01:03:50] Esse ativo,
[01:03:51 - 01:03:52] eu vou pôr em todos os meus e-mails, né?
[01:03:52 - 01:03:53] A vantagem para vocês,
[01:03:53 - 01:03:56] a vantagem de eu ter um campo
[01:03:56 - 01:03:58] controlando o status do meu opt-in
[01:03:58 - 01:04:00] é que eu vou poder criar
[01:04:00 - 01:04:01] um conteúdo dinâmico no e-mail, né?
[01:04:01 - 01:04:05] Então, se o contato for diferente
[01:04:05 - 01:04:07] de realizado,
[01:04:07 - 01:04:08] ou seja, está vazio,
[01:04:08 - 01:04:08] qualquer coisa,
[01:04:08 - 01:04:09] qualquer outra coisa,
[01:04:09 - 01:04:10] não seja realizado,
[01:04:10 - 01:04:12] eu posso mostrar um textinho
[01:04:12 - 01:04:14] lá no corpo do e-mail.
[01:04:14 - 01:04:15] Ei, Luiz, tudo bem?
[01:04:15 - 01:04:18] Olha, você ainda não fez o opt-in comigo, né?
[01:04:18 - 01:04:19] Aí você põe, né?
[01:04:19 - 01:04:20] Quem faz o opt-in
[01:04:20 - 01:04:22] recebe mais e-mails, novidades, né?
[01:04:23 - 01:04:24] Não fique de fora dessa.
[01:04:24 - 01:04:25] Campanha de rádio, né?
[01:04:26 - 01:04:26] Então, assim,
[01:04:26 - 01:04:27] você vai poder utilizar.
[01:04:28 - 01:04:29] Até aqui, tudo bem, pessoal?
[01:04:29 - 01:04:30] Essa questão aqui de você
[01:04:30 - 01:04:33] utilizar um ativo
[01:04:33 - 01:04:34] para confirmar o opt-in?
[01:04:34 - 01:04:35] Vou pôr um e-mail qualquer,
[01:04:35 - 01:04:36] uma página qualquer aqui, tá bom?
[01:04:38 - 01:04:39] Você vai criar uma página bonitinha
[01:04:39 - 01:04:41] de obrigado lá no seu site, né?
[01:04:41 - 01:04:42] Quando a pessoa clicar,
[01:04:42 - 01:04:43] você dá um joinha para ela e fala,
[01:04:43 - 01:04:44] ó, tamo junto.
[01:04:45 - 01:04:46] Beleza aqui, pessoal?
[01:04:46 - 01:04:47] Essa questão aqui?
[01:04:48 - 01:04:50] Criar um ativo para opt-in?
[01:04:50 - 01:04:51] Então, ok.
[01:04:52 - 01:04:54] Baixar este ativo.
[01:04:56 - 01:04:58] Recebe a marcação
[01:04:58 - 01:05:04] que realizou o opt-in.
[01:05:05 - 01:05:06] Tranquilo, tranquilo aqui, pessoal?
[01:05:08 - 01:05:09] Tiago, Rose.
[01:05:12 - 01:05:13] Tranquilo.
[01:05:14 - 01:05:15] Deixa eu ver se eu tenho aqui.
[01:05:15 - 01:05:16] Eu criei algumas.
[01:05:16 - 01:05:17] Vamos chamar de onboard.
[01:05:18 - 01:05:18] Oi.
[01:05:19 - 01:05:19] Oi.
[01:05:22 - 01:05:23] Tranquilo, Rose?
[01:05:24 - 01:05:24] Tranquilo.
[01:05:26 - 01:05:27] Aí, ó,
[01:05:27 - 01:05:28] vamos montar primeiro
[01:05:28 - 01:05:29] essa campanha aqui, então.
[01:05:29 - 01:05:30] Então, eu vou vir aqui, ó,
[01:05:30 - 01:05:32] eu vou montar um segmento.
[01:05:33 - 01:05:34] Esse segmento aqui, ó,
[01:05:34 - 01:05:35] ele vai...

---

## 📄 Transcrição Integral Contínua

Quem tiver alguma dúvida aí, fica à vontade. Hoje é uma aula prática, né? Mas a gente vai mostrar para vocês como fazer aqui um double opt-in, o famoso double opt-in. Mas primeiro eu tenho que explicar o que é o opt-in. Todos vocês aqui entendem o que é um opt-in e o que é o double opt-in? Ou não faz a menor ideia?
Você conhece o Rosi?
Conheço, sim.
O Tiago também, né? É assim, pessoal, pelas regras, a pessoa tem que pedir para poder fazer parte da sua lista. Então, pela regra, eu tenho que abrir um site, abrir um formulário, abrir alguma coisa ali e fazer parte da lista, né?
Tem que me inscrever lá.
Só que o que acontece, né?
Aí, só isso, geralmente, não é o suficiente, né?
Para que você possa considerar aquela pessoa como um contato viável, vamos dizer assim.
Então, o que acontece?
Inventar o tal do opt-in, né?
Da pessoa ir lá e solicitar, ela vai lá e preenche o e-mail.
Só que acontece, um bot pode fazer isso também.
O concorrente, se eu, pode fazer isso também.
E aí, avançou, né?
O mercado avançou.
Antigamente, a gente não tinha o double opt-in, só tinha a questão do opt-in.
Então, entre aspas, assim, né?
Eu não deveria importar um contato na minha base, né?
Ele deveria se cadastrar.
Só que a gente sabe que as coisas, às vezes, não acontecem assim.
Todo mundo tem uma listinha aí que quer importar.
Todo mundo tem essa...
Uma outra fonte de entrada de contatos, né?
Então, o opt-in, com o tempo, ele se mostrou um sistema um pouco ineficaz, né?
De medir qualidade, vamos dizer assim.
Ainda mais quando a gente começou a falar aí de inbound marketing, né?
De marketing de conteúdo, essas coisas, né?
Que daí a pessoa entrava num site, ela se empolgava lá com o artigo e ela se inscrevia.
Só que aquilo ali, ela se inscrevia por se inscrever, né?
Então, o custódio falava assim, nossa, Luiz, olha, entrou aqui 100 pessoas no meu malto aqui hoje.
O custódio, como já está há bastante tempo no mercado, ele não vai enxergar
enxergar como 100 oportunidades de negócio.
Mas com o tempo, o pessoal foi começando a observar as coisas assim.
Entrava alguém na base, você já achava que ia vender, né?
Até hoje tem muita gente que enxerga as coisas assim.
Só que o mercado não gira desse jeito, né?
E quando começou a ficar mais na moda, o inbound, né?
Quando começou mesmo assim a ser utilizado, surgiu essa questão de você falar assim,
ó, beleza, o Luiz, ele pediu o meu e-book.
Só que pode ser um bot pedindo meu e-book, pode ser algum sistema de spam entrando na minha base,
pode ser alguém de sacanagem colocando ali.
E gerava um problema, pessoal, que é assim, se a Rose configurou o sistema dela,
assim que a pessoa se cadastrar e receber o e-mail, isso a pessoa digitou errado, vai gerar um bounce.
Lá atrás, era complicado a questão do bounce, né?
Você tinha que ter muito menos bounce.
Era muito mais rigoroso isso daí, né?
Hoje ainda é bem rigoroso, mas acho que antes era pior ainda, né?
Os próprios sistemas não tinham muito controle, então eles levavam o nível lá em cima, né?
Aí acontece, pessoal, a Rose pediu um e-book, digitou lá GMAW,
o meu maldico mandava o e-book pro GMAW, que não existe,
o Amazon acusava um erro e eu perdi a pontuação com a Amazon.
Então, assim, imagina que a Rose não trabalhava a qualidade da lista dela, né?
O termo, usa-se o termo qualidade mesmo, né?
E aí a Rose falou assim, ah, nem controlou.
A Rose não controlou que aquele e-mail voltou, né?
E amanhã a Rose ia pegar um artigo do site dela e ia mandar o e-mail pra mim de novo.
Então eu entrei, coloquei um e-mail inválido, ela mandou um e-mail pra mim, deu bounce.
Hoje ela montou um segmento, mandou o e-mail de novo pra mim, deu outro bounce.
E assim ia, até o dia que a Rose perdia a conta dela.
Isso aí, pessoal, foi a realidade de muitas empresas.
Assim, 2016, 2017.
Eu lembro, né, o começo do maldico aí, como que era difícil essa questão aí, né?
E aí entrava o double opt-in, né?
Então eu saí do opt-in que a pessoa entrar, ela pedir pra receber.
E agora eu passei a fazer o double opt-in, que é assim.
A Rose vai receber esse cadastro, né?
Só que daí, o que acontece, né?
A Rose recebeu o cadastro, ela manda um e-mail de volta e fala assim, ó, Luiz, eu preciso que você confirme a sua inscrição.
Enquanto você não confirmar a sua inscrição, você não vai receber mais nada, nem esse e-book aqui.
E era bem assim mesmo.
Até hoje é assim.
Então, a pessoa entra na sua base, você manda um e-mail de teste.
Vamos chamar um teste, um desafio pra ela.
Olha, tem que clicar aqui.
Se você clicar aqui, eu vou considerar que você é uma pessoa mesmo, que você tá interessado mesmo.
Aí sim a campanha da Rose ia disparar o e-book.
Aí sim a Rose ia segmentar aquele contato e mandava no newsletter.
Enquanto a pessoa não completasse o opt-in, a Rose não ia fazer isso daí.
Vocês entenderam, pessoal, a questão do double opt-in?
Você tem um e-mail intermediário, um primeiro e-mail aí, que é uma confirmação.
Pegaram aqui?
Por questões técnicas, né?
Pra evitar da Rose cair no bounce, pra evitar da Rose perder a reputação no domínio dela.
Isso, pessoal, eu ainda tô contando como é que era lá atrás.
Só que passou o tempo, graças a Deus, tudo foi avançando, né?
E também essa questão do bounce, do opt-in, também foi avançando, né?
Então, hoje em dia, como você tem sistemas mais modernos de bounce,
você tem aí o N20, e nem é questão do N20, né?
O N20 ainda é novo nessa história, mas pega lá atrás, tinha o Zapper, o Make, né?
O Integromat na época.
Ou até mesmo quem tinha ali um dev que podia fazer,
você podia fazer uma validação do e-mail.
Então a Rose falou assim,
Ah, Luiz, ao invés de ficar fazendo opt-in, ficar atormentando a minha base,
às vezes o cara pediu o e-book, ele nem viu que eu mandei a confirmação pra ele, né?
Eu vou fazer o quê?
Eu vou validar o e-mail.
Então eu vou receber o cadastro, eu vou lá, valido.
Se validou, eu marco uma tag no cara, então eu sei que o e-mail é válido e segue o jogo.
Então chegou uma época, pessoal, que esse double opt-in,
ele não servia mais pra validar se a pessoa existe ou não, né?
Porque é uma coisa que atrapalhava você com o seu provedor de envio, né?
Então você fazia o opt-in pra se defender.
E foi assim por um bom tempo.
Eu lembro que na pandemia, né, eu escrevo aqui, né, na Power Tick, tem muita coisa que eu rascunho, né,
e eu acabo não publicando, né?
E um pouquinho antes da pandemia, eu fiz um artigo que era
Será que o opt-in compensa ainda?
E é justamente isso, né, como os sistemas de bounce hoje estão muito mais modernos,
ele manda em tempo real o webhook pra mim,
como eu tenho a validação, que eu posso fazer uma validação antes de disparar o primeiro e-mail pra pessoa,
será que compensa eu fazer o opt-in?
Será que ainda compensa eu, a Rose, pedir um e-book,
eu mandar um e-mail pra Rose que não é o e-book,
pedir pra Rose clicar num link pra daí disparar o e-mail do e-book pra ela?
Será que ainda compensa fazer essa jornada aí?
Eu acho que ainda continua uma discussão filosófica esse negócio.
Fica.
E assim, eu lembro que ele me deu um...
Assim, eu recebo...
Quando eu mando por e-mail, né,
eu tive uma época que mandava muito e-mail pra base.
Hoje eu mando menos, né, mas eu vou voltar e enviar de novo.
Porque é o nosso ciclo aqui, né,
o ciclo do final do ano, ele é mais ativo do que o ciclo do começo do ano.
Aí acontece, eu tive um monte de respostas.
Luiz, você tá ficando louco?
Que é o que o Todd falou.
Aquela história, será que eu faço isso ou não faço isso?
Eu tive um rapaz que me respondeu, que até, assim, eu achei legal,
que ele me deu uma nova abordagem.
Eu ainda tava pensando em questão técnica.
Em questão técnica, eu podia resolver com a validação e o bounce,
esses bounces modernos por webhook.
Ele falou assim, ó, Luiz, eu faço o opt-in pra medir a pessoa.
Porque daí, assim, deixou de ser, então, uma validação técnica,
se a Rose existe ou não existe, eu passei a medir um interesse real da Rose.
Então ele falou assim, ó, Luiz, o cara que ele, pelo menos,
confirma um opt-in, ele dá um passo pra mim.
O cara que nem quis perder tempo, ele pediu o e-book,
mas não valeu nem a pena pra ele confirmar o meu e-mail,
eu prefiro ter uma ressalva em relação a ele.
A minha linha é essa daí.
Eu também comprou essa linha.
Aí eu acabei, é a linha do custódio, né?
Eu acabei pensando nisso.
Nossa, mudou, né?
Mudou o mesmo sistema, a tecnologia avançou, resolveu ele,
mas ele continuou mais como um teste mesmo pra pessoa.
Isso é pra pensar, pessoal, hoje, eu sempre falo disso,
porque eu tô sempre vendo isso daí, né?
O maior problema de entrega de e-mail hoje
é isso que o custódio falou,
aquela linha do custódio, essa linha que eu expliquei pra vocês.
A gente não quer saber se a pessoa tá interessada mesmo
em receber o e-mail.
E você gera dois problemas, pelo menos dois problemas.
O primeiro, que eu acho que é o pior,
é que você alimenta uma expectativa que não é real.
Então, nossa, eu tenho 500 pessoas aqui,
você acha que as 500 pessoas vão abrir o e-mail,
as 500 pessoas vão interagir com aquilo ali.
E não é, é uma fatia pequena só que vai interagir com isso daí.
E o segundo é a questão, aí entra a questão técnica, né?
Eu mandei 500 e-mails pra uma galera que eu mais ou menos já sabia
que tinha no máximo 50 que ia interagir.
Então, eu queimei 450 envios.
É lógico que o envio é muito barato,
a questão financeira só vai valer aí pra um envio muito grande,
mas tem a questão da reputação, né?
Se você mandar pouco e-mail e todo mundo interage,
aumenta a sua reputação.
Se você mandar muito e-mail e aquele mesmo pouco interage,
diminui a sua reputação.
Então, o opt-in, pessoal,
ele deixou de ser essa validação da pessoa,
do contato, né, da técnico,
e passou a ser uma validação da própria pessoa,
do interesse da pessoa.
Se o custódio marcou lá que quer fazer um webinar,
o webinar, pessoal,
se a gente for parar pra pensar, assim,
a Rose, que produz material também.
Eu tenho aqui uma estrutura que eu montei,
eu tenho os meus horários da minha agenda,
eu tenho a minha rotina aqui.
Eu vou parar pra falar uma hora de um assunto
que eu tenho certeza que em outros lugares
cobraria muito caro pra resolver pra ele.
E eu vou falar ali de graça com a galera,
porque faz parte da minha estratégia
atrair a comunidade.
Se não vale a pena pro cara confirmar
a inscrição dele,
qual é o valor que ele dá praquilo ali?
Eu sei o valor que tem.
Agora, se o custódio vai ser custódio.
Eu vou fazer um webinar,
a gente vai fazer essa semana um webinar
com o pessoal ali do grupo ali
sobre como é que você trabalha
com a questão do e-commerce subscription,
com o e-commerce membership,
com a galera que usa, né?
Não tem material disso.
Não tem.
Eu pesquisei pra poder ver alguma referência,
eu não achei material.
Eu achei como é que manipula a API.
Não achei como é que faz toda a manipulação.
Então, a gente vai ser praticamente
o primeiro a fazer material nisso daí.
Será?
Se pro custódio não valeu nem a pena confirmar,
será que eu vou alimentar uma expectativa
que o custódio vai comprar o meu curso?
Entendeu a questão?
Custódio, você usa a mesma abordagem, né?
Assim, do interesse da pessoa, né?
Se ela não fez nem aquilo,
eu nem crio expectativa com ela, né?
Mais ou menos isso, né?
Exatamente, Luiz.
No começo, eu achava também,
eu entrava naquela expectativa falsa.
Não por falta de experiência, porque eu já conhecia,
porque a minha área sempre foi vendas.
Mas eu, no começo, eu alimentava aquela expectativa
de criar bases de contatos grandes
e achando que isso ia valer a pena.
E depois, com o tempo, você vai vendo que não.
Em termos de e-mail, é lead engajado.
Não interessa a quantidade, tem que ter qualidade de engajamento.
O canal só estava perdendo tempo e se iludindo.
E, assim, isso aí é um problema que quem for trabalhar,
ah, Luiz, eu vou trabalhar por conta própria,
ou na empresa que eu trabalho aqui, vocês vão ter.
E quem trabalha para cliente, né?
Vai ter mais ainda, né, Gustavo?
Daí é em escala, né?
Porque vai chegando gente, vai chegando...
Hoje não entrou aqui o Adonis, né?
O Adonis trabalha com tráfego.
Então, vai entrando gente no formulário ali,
mas, assim, eu tenho que testar aquele cara.
Talvez aquela empolgação dele de falar,
nossa, legal, né, tudo.
E eu vendo um produto que é o curso gravado,
que é o curso em vídeo.
O cara entrou.
Se ele quer fazer um vídeo, se é gratuito aquele vídeo,
ele não compensou para ele nem confirmar
a presença ali no conteúdo que é gratuito,
quanto mais nem escapago, né?
Então, o opt-in, pessoal,
enxerguem hoje o opt-in como um item, assim,
como é que eu vou dizer para vocês, assim,
de qualidade.
Não mais de qualidade de entrega,
mas de qualidade da base, né?
A par da entrega,
hoje você tem outros meios de fazer, né?
Aqui no sistema, no app PowerT,
que tem um curso gravado do e-mail first,
como é que você faz uma validação simples,
gratuita ali pelo API do e-mail first?
Então, é só assistir lá um curso, assim,
de menos de uma hora.
Você cria um token para você,
você pega o workflow lá e funciona.
Essa parte aí é importantíssima,
mas enxerguem o opt-in não mais como isso.
Eu quero ver o custódio.
Será que o custódio...
Eu quero vender um produto custódio,
que é um vídeo.
Eu vou dar um vídeo de graça para ele,
mas eu quero que ele confirme.
Se ele não confirmou,
a minha expectativa com o custódio
já caiu em relação à venda.
O que é diferente, por exemplo, da Sara.
A Sara entrou, preencheu o formulário,
eu mandei um e-mail para ela,
ela foi lá, ela confirmou, né?
Então, assim,
a minha expectativa com a Sara,
eu mantei para...
Opa, o interesse que ela teve comigo
foi maior do que o do custódio.
Então, eu não posso dizer
que os dois são iguais, né?
Então, pessoal,
entendam o processo de opt-in como isso, né?
E você faz isso geralmente, né?
E aí entra uma outra questão
que eu também acho que o custódio
pode me ajudar também aí,
que é também aquela questão filosófica, né?
O custódio do...
Assim, eu vendo basicamente três produtos.
Hoje a PowerChic tem a consultoria,
que a gente está indo para um caminho mais...
uma consultoria mais contínua.
Eu tenho agora esse produto
que vai ser eterno, vamos dizer, né?
Que são os treinamentos, né?
Então, a gente vai estar sempre fazendo, né?
Então, o negócio que eu vou ter uma gravação,
eu vou acumular muito conteúdo,
mas eu vou estar sempre fazendo.
E eu tenho a hospedagem.
Então, eu tenho três tópicos.
Eu tenho três assuntos.
E eu não posso considerar, pessoal,
que a Sara, ela é interessada nos três.
A Sara, ela está aqui por um motivo.
O custódio está aqui por um motivo, né?
Eu tenho um cliente que entra aqui
e eu tenho um cliente que vê a gravação.
Eu tenho que ter essa noção, né?
De quem é o cara que vê a gravação
e quem é o cara...
Por exemplo, a gente...
Eu tenho uma média hoje
que eu olhei na semana passada, né?
A média da semana passada
foram 202 pessoas únicas
que assistiram às aulas da semana passada.
A média é das cinco aulas...
Às dez aulas da semana passada.
Mas ao vivo aqui, ó, a gente tem seis.
Então, eu posso considerar,
vamos dizer assim, numa avaliação,
que se eu for fazer alguma coisa ao vivo,
uma coisa que tem interação,
vocês são mais propensos a consumir
do que o restante que prefere ver gravado,
prefere avançar.
O Vimeo mostra, né?
Todo mundo avança o treinamento lá em 1.5, sabe?
O pessoal gosta de ver o conteúdo de meia hora,
quer ver em 15 minutos,
mas não quer estar pulando.
Então, ele assiste mais rápido.
Eu, particularmente, não gosto de assistir nada rápido.
Eu gosto de ver pausando mesmo, assim, sabe?
É o meu jeito, né?
Mas tem gente que gosta de acelerar mesmo, né?
Tá no ônibus ali, tá indo embora pra cá,
tá no serviço, né?
E consome o conteúdo em diversos lugares, né?
Eu acelero duas vezes.
Ah, mas ó a ansiedade, Rose.
Segura o seu ansiedade aí.
Eu até acelero, mas depois que...
Geralmente, eu assisto o mesmo vídeo duas ou três vezes.
Na verdade, é uma primeira vez que eu assisto ele normal
e, posteriormente, eu posso até assistir ele acelerado.
Então, assim, eu tenho que ter essa medição, né?
Então, o opt-in, pessoal,
ele não só você vai medir lá o primeiro interesse do custódio comigo.
Então, o custódio acabou de entrar na minha base, né?
E ele tá buscando o material aqui,
a gente tenta fazer o material mais legal, né?
Então, é um curso longo, né?
A gente vai lançar alguns e-books também esse ano,
grandes também, explicando mesmo o assunto, né?
A gente saiu um pouco do raso,
a gente quis aprofundar um pouco mais.
O mal de que amadureceu, né?
Quando a pergunta amadurece,
eu quero buscar esses caras que são mais maduros.
Então, assim, como que eu sei que o custódio tá em relação a cada um desses tópicos?
Então, eu vou avaliar o cara que acabou de me conhecer
e, como ele tá buscando material que é bom,
eu quero que ele confirme, né?
Então, essa é a minha troca, eu quero um bom contato.
Eu não quero só um contato.
Eu quero um bom contato.
E, ao longo do tempo, pessoal, eu também tenho que conhecer ele.
Ele tem que fazer um opt-in, vamos dizer assim,
dos meus produtos, né?
Ele tem que dar alguma indicação
que ele tenha um interesse naquilo, né?
Ainda mais, hoje em dia, que você vai ter um site, geralmente,
ou você vai ter ali um vídeo,
você vai fazer uma série de itens
e você tem vários produtos que você vende.
Eu não posso vender pro custódio um produto
que, talvez, ele também venda, né?
Que é um...
Eu tenho que conhecer o custódio.
Eu vou ao custódio.
Ah, o custódio, ele presta consultoria.
Então, geralmente, o custódio não vai contratar a minha consultoria.
Mas, como eu estou sempre pesquisando tecnologia,
o custódio vai me acompanhar pra aprender outras tecnologias.
Então, assim, é um outro tipo de seguidor.
Vamos dizer assim, ah, a Rose está começando.
Então, a Rose, ela vai mesmo continuar aqui me seguindo.
Eu vou entender os dois diferente, né?
Se eu chegasse e falasse assim, gente, olha só, descobri aqui um sistema novo.
Eu posso mandar pra Rose?
Posso.
Mas a chance da Rose falar assim, nossa, eu estou começando ainda.
Essa eu vou pular.
É maior do que a do custódio, que é justamente o que ele procura.
É justamente o que ele precisa.
Então, o custódio fez opt-in nesse tipo de produto meu,
nesse tipo de serviço meu.
A Rose não fez, né?
Eu já participei, eu já fiz vários webinars e ela não participou, né?
Ou então, ela até entrou lá, mas de novo, né, pessoal?
Uma coisa muito pessoal, né?
Ela até se inscreveu, mas na hora de confirmar, ela não confirmou.
Quando você põe pra pessoa uma confirmação,
é um teste que nem todo mundo passa, né?
E ali você consegue medir a efetividade.
Eu tenho contato?
Tenho.
Eu vou fazer alguma campanha pra esse contato?
Vou.
Mas aqueles que confirmaram, eu vou ter muito mais expectativa.
Então, dos meus 10 mil contatos,
eu tenho 2 mil que eu tenho uma expectativa com eles, né?
É o custódio falou, né?
É o N2N, né?
Assim, o N2N é assim.
Então, pessoal, assim,
eu tenho que saber o que uma pessoa quer que uma pessoa não quer, entendeu?
Por exemplo, eu vou dar um outro exemplo pra vocês de opt-in.
Quando eu anunciei a Universidade de Maltic,
eu mandei a Universidade de Maltic
pra quem eu tenho aqui na minha segmentação
que tinha em vínculo com o Maltic já há um bom tempo, né?
Ou que tinha, assim, eu pulei uma faixa de tempo, né?
Eu peguei assim, que era muito antigo,
e eu pulei quem era o meio ali, né?
Eu peguei o muito antigo e o muito novo.
E de propósito, né?
Eu fiz isso aí.
Então, eu peguei os contatos com as antigas,
peguei o custódio, o Thiago, né?
Que tá há bastante tempo aqui acompanhando a gente.
E também chegou na Rose, né?
Chegou em várias pessoas também que tá há pouco tempo seguindo a gente.
Então, assim, eu busquei esses dois.
Eu falei pra eles, Universidade Maltic.
A hora que eu mandei o e-mail pro meio da base, né?
Aquela galera que também tinha interesse em outras coisas,
me responderam, falando, Luiz, e o do N2N?
Aí eu falei assim, não, mas tem no Universidade de Maltic, também tem o N2N.
E teve um...
Eu comentei, né?
Falei, olha, vai ter assim, vai ter uma semana ali de N2N.
A gente vai pegar a legal ali pra poder aprender o N2N.
O cara respondeu assim, ele respondeu uma linha.
Uma semana, interrogação.
Acho que é pouco.
Eu falei, caramba, cara.
Mas por quê, pessoal?
Porque pro cara que vai mexer com o Maltic,
uma semana mexendo com o Maltic e o N2N é bastante tempo.
Dá pra gente ver bastante coisa no mundo do Maltic.
Mas ele me deu uma indicação que ele quer aprender o N2N.
Ele não tá interessado no Maltic.
Então, aí sim, é pouco tempo.
Então, vamos dizer que esse cara, ele fez um opt-in, vamos dizer assim.
Eu posso classificar ele.
Ele entrou numa...
Ele deu uma diretriz pra mim de um curso mais longo.
Só sobre N2N, que é o que a gente vai lançar aqui.
E eu recebi diversos desses.
Então, pessoal, é bom você separar isso daí, né?
Vamos supor assim, eu vou mandar um e-mail
pra pessoas que eu identifiquei
que pode ter uma relação com aquilo ali, né?
O opt-in é uma maneira boa de você fazer isso.
Uma maneira que eu acho legal de fazer, né?
Assim, eu recebi há um tempo atrás.
Eu quero depois achar esse e-mail e vou tirar um print dele.
É uma empresa que eu sigo de no-code, né?
E eles vão começar também a falar sobre low-code.
Então, o no-code não tem código mesmo.
O low-code ainda tem lá um pouquinho, né?
Às vezes, um pouquinho mais, um pouquinho menos.
Mas ainda tem a questão de você poder colocar um código.
O no-code a gente não tem.
E eu sigo eles há muito tempo já sobre no-code.
Eles mandaram um e-mail com um botão
dizendo, sim, também quero receber informações
sobre low-code.
Eu achei aquilo ali fantástico.
É um opt-in que ele fez, assim...
Ele fez um opt-in com uma base dele.
Ele falou assim, ah, Luiz,
eu falo com você sobre o no-code.
Só que eu vou abrir um pouco mais meu leque aqui
e também vou falar com você.
Eu também vou começar a falar sobre low-code.
Você quer participar disso?
Gente, eu faço parte da base dele.
Ele poderia muito bem começar a mandar o e-mail para mim
e beleza.
E assim, talvez eu não ia nem perceber, né?
Mas ele quis separar.
Vamos dizer assim, ele respeitou a opção da base dele,
que é o opt-in, né?
Então ele perguntou, olha, eu vou mudar um pouco de assunto.
Você quer receber esse novo assunto
ou eu continuo mandando só sobre esse outro para você?
Isso aí, pessoal, aumenta o engajamento.
A expectativa dele em relação à base muda.
Ele pode criar um segmento de pessoas
também interessadas em low-code
para ele falar assim, nossa, metade da minha base
tem interesse em low-code também.
Eu posso criar novos cursos, novos produtos.
Pode simplesmente ser um teste aquilo.
Mas é esse opt-in
que eu acho que falta hoje
muita campanha que eu vejo, né?
A galera não está preocupada com isso aí.
Eles não estão se preocupando em perguntar.
Ô, custódio, você quer saber sobre a N2N?
Olha, é uma ferramenta fantástica.
Sobre integração aí, sobre ETL.
Você quer saber um pouco mais sobre ele?
Você tem interesse?
Sim, Luiz.
Quero, né?
Encaminha ele para um e-book, para um webinar
só para pegar o clique, né?
Ali você...
Ele, para mim, fez um opt-in, né?
Uma maneira de ele fazer um opt-in
no assunto N2N, né?
Ele poderia clicar lá, não, né?
Não quero.
Geralmente, você não põe o botão não, né?
Você subentende.
Se não aconteceu nada, é não, né?
Mas você tenta buscar o sim, né?
Entenderam, pessoal, essa questão aqui
de você não só fazer um opt-in do contato,
mas também fazer um opt-in nos assuntos?
Essa questão aqui?
Pegaram aqui?
Tiago, custódio?
Sem dúvida.
Isso economiza bastante tempo,
mas o assunto é bem filosófico,
dá muita discussão,
depende da maturidade da empresa,
depende da mentalidade do produto.
Eu me lembrei agora de um caso
que aconteceu comigo,
até conversando com um amigo
que é dono de uma empresa
que desenvolve softwares contábeis.
Uma vez eu conversei com ele
sobre o Maltique,
sobre isso que a gente discute aqui,
spam, não sei o que lá, né?
Ele falou para mim,
nossa, isso é muito complicado,
eu prefiro mandar 3, 5,
10 milhões de e-mails,
disparar e aguardar 0,5% de fechamento,
que para mim está de bom tamanho.
Isso mesmo.
Acontece direto isso aí,
direto, direto,
porque assim,
vamos dizer assim,
esse é o caminho mais fácil, né?
Você dispara para Deus e o mundo,
mas você enviou tanto e-mail
que se 0,5% vier,
já é muito, né?
Então,
mas assim,
isso aí,
geralmente o inbound não é assim, né?
Essas campanhas
que a gente monta não são assim,
a gente tenta ser o máximo possível assertivo, né?
E também vai na questão de a expectativa dele, né?
Ele já tem a expectativa do 0,5%.
Exatamente.
Agora,
e quando o cara tem lá 10 milhões de e-mail,
ele acha que vai mandar 20%,
30%,
entendeu não?
Esse aí, né?
Que é uma coisa que eu pego direto aqui,
eu falo assim,
cara,
se esquentou,
assim,
essa questão do opt-in,
pessoal,
ela deveria ser assim,
o primeiro passo de todos, né?
Eu vou mostrar um caso para vocês,
vou mostrar como é que eu monto mais ou menos por aqui,
mas assim,
ele não só deve ser usado
como um fator técnico,
como eu falei para vocês,
como também com esse fator de qualidade, né?
Mas assim,
a expectativa,
ela é o que afunda ou levanta um sistema.
Quando você tem uma expectativa
e você não passa nem perto dela,
fica difícil, né?
Então assim,
por isso que é bom jogar limpo.
Ah, Luiz,
eu não faço opt-in
porque minha base não participa.
E aí você vai ver
que a base também não vem,
não compra.
Então você fala,
cara,
está certinho.
O fato dos caras nem compensar
fazer um opt-in
é justamente o motivo
deles também não comprarem.
O cara não está interessado.
Talvez a sua cópia não está legal,
talvez que você está vendendo
o produto para o cara errado, né?
Eu estou vendendo consultoria
para o consultor,
entendeu?
Não é assim que funciona.
Você tem que conhecer a galera, né?
Então,
o que eu só te falou, né?
Geralmente,
quando a gente vai falar de inbound,
a pessoa lá quer mesmo estar ali
e você vai testar ela
o máximo possível.
Esse teste
é só para alinhar a expectativa.
Porque se eu tenho mil pessoas
que entraram na minha base,
eu tenho 400 que fizeram opt-in,
a minha expectativa é
possibilidade de vendas
para as pessoas
que optaram pelo opt-in.
Já é um passo,
ela já deu um passo, né?
Que a gente sabe
que a maioria ali não deu.
E esses caras que não deram opt-in?
Eu vou tentando, né?
Eu vou tentando.
E você vai ver que tem gente
que não faz mesmo.
Não faz, assim.
Aquele cara ali,
ele entrou ali na empolgação
e teve 600 pessoas
que entraram ali na empolgação.
Eu mandei para ele um botão
para ele confirmar,
ele não confirmou.
Eu fiz três vezes isso daí.
Ele não confirmou
e eu vou falar,
beleza,
não foi tão bom assim.
Entrou mil,
mas no fim das contas
sobrou só 400, né?
A gente não pode cair
na ideia de entender
que entrou mil,
eu vou fazer mil vendas,
eu vou fazer mil inscrições.
Não é assim.
Não vai ser assim.
Isso aí,
é isso que atrapalha
a galera que começa
a trabalhar com o Maltic,
porque é incrível, pessoal.
O contato ali vem, né?
Eu falo para vocês daí
porque a minha fonte
de contato é o Google.
E todo dia
entra gente na minha base.
Todo santo dia
entra gente na minha base
por diversos canais,
mas entra.
Todo dia entra gente
na minha base.
Mas você vê que
nem todo mundo interage.
Nem todo mundo assiste,
eu mando e-mail de gravação,
eu mando lá
um e-mail de boas-vindas,
dou um monte de link
para o cara.
Você vê que nem todo mundo
faz isso.
Mais da metade faz.
Mas eu tenho
essa metade
de peso morto.
Metade, pessoal,
é muita coisa.
Nem que eu estou
de metade
de dois a um, né?
Se você se introduz
duas pessoas hoje,
eu só vou conseguir
falar com uma.
Então, assim...
Mas por isso
que é um funil, né?
Por isso que é um funil,
que o pessoal esquece
do funil, né?
E lá no comecinho
do funil é
você deve fazer
parte desse funil
porque, vamos supor,
que o Thiago
fala assim,
Luiz, arrumei um cliente
aqui que vai vender
produto para cabelo,
por exemplo.
E aí ele quer vender
produto para cabelo
para o cara careca,
entendeu?
Não vai dar,
entendeu?
Não vai dar certo, né?
Não adianta pôr no funil,
não adianta fazer a cópia,
aquele cara não era
para estar ali, né?
Ou não era para estar ali
ou ele não quis estar ali.
Qual é a chance
de vender para esse cara?
Anda na rua
para vocês verem
e deixa o cara
segurar o CPCV, né?
Esse sábado agora
eu estava ali na cidade
dando a voltinha
com eles aqui,
né?
E tem uma ótica ali,
aqui em Pinda
abriu cinco óticas novas
nesses últimos dois meses aí.
Então, todo sábado
tem uma ótica
dando pipoquinha.
Aqui é o centro da cidade, né?
Ah, aqui é o...
Aí, custódio,
eu passei na porta
e tinha um...
um rapaz assim
e você percebe
na abordagem
que ele...
Assim, ele vê você de óculos
e quer vender o óculos
para você.
Então, assim,
não tem por que
eu entrar ali,
entendeu?
É legal...
Eu acho que ele podia
usar um outro discurso,
sabe?
Ele podia usar
uma outra abordagem,
né?
Assim, de...
Por exemplo,
se você está com o seu óculos,
vamos fazer um exame aqui
para ver se ele está
bom ainda.
É diferente, né?
Quem sabe eu descubro
que está ruim
e aí eu compro o outro.
Mas, é...
Você passa,
ele pergunta,
vamos entrar aqui
para você comprar um óculos,
amigo?
Eu falo,
não, cara,
não quero,
você está vindo aqui?
Não é assim que vai vender.
Então, assim,
o opt-in ali
não foi feito, né?
Eu não fiz o opt-in.
Agora,
a partir do momento
que ele me convida
para entrar,
para testar o meu óculos,
porque aí, gente,
a probabilidade
de uma galera
realmente ter dúvida,
quem usa óculos sabe, né?
o meu já tem um tempo já,
mas eu fiz o exame
não tem muito tempo
para poder renovar
a minha carta,
estava tudo ok,
entendeu?
Então,
eu estava chegando bem,
certinho,
então eu falei,
ah,
vou dar mais uma vida
para esse meu óculos aqui.
Mas, assim,
o fato da pessoa
não querer estar ali
não é o mais importante, né?
Até o fato, assim,
de, ah, Luiz,
eu segmentei errado.
O segmentar errado,
pessoal,
vamos supor,
eu posso segmentar errado
e vender ainda.
O que não pode acontecer
é eu pôr um cara
que não tinha que estar ali mesmo,
ele não pediu de jeito nenhum,
ele não deu nenhuma indicação
para estar ali.
Que é o que o Sode falou, né?
Mandou 10 milhões de e-mail,
meio por cento,
vendeu.
Beleza, né?
Nem todo mundo tem
10 milhões de contato,
nem todo mundo
vai ficar bancando
um Malte,
que é um sistema,
para ficar mandando
essa quantidade aí.
Tem muito risco envolvido.
Então,
a gente acaba optando
mais pela qualidade,
mais por essa sequência
aí de ir lá
e perguntar ao custódio,
olha,
confirma aqui
o seu cadastro para mim,
para eu poder te enviar
o e-book,
eu preciso que você
faça a confirmação.
Se a pessoa leu
aquilo ali,
se ela abriu aquele e-mail
e ela não fez,
você já abaixa
a expectativa
com elas.
Beleza aqui, pessoal?
Algum comentário
em relação a isso aqui?
Esse pessoal
que faz essa estratégia
de mandar
5,
10 milhões
de e-mail,
deve ser cliente
para a Rose
aí de ansiedade.
É porque, imagina,
você fala um disparo
desse,
você fica esperando,
né?
Assim.
Nem falha,
não.
E não tem resposta
daí.
É porque assim,
Rose,
assim,
e aí tem outra questão
também, pessoal,
em relação ao double opt-in,
até agora foi uma defesa dele,
né?
Agora vamos falar mal dele.
que é o que o Custódio
falou, né?
É uma questão
que divide a galera.
Ao mesmo tempo
que você vai,
ah, eu vou testar o cara,
eu quero ver se ele está ali mesmo,
eu tenho que entender
o meu público
e ver se isso aí
faz parte da rotina
do cara.
Então, assim,
a Rose vai oferecer
um e-book de ansiedade.
Vamos dizer assim,
o quanto antes
eu entregar isso
para a Rose
é melhor
por causa do público,
né?
Então, assim,
agora eu vou ter que fazer
o cara sair do meu site,
ir lá no e-mail,
clicar no confirmar
para esperar
cinco minutinhos
e o mal
que mandar um e-book
para ele,
a chance desse cara
ler o e-book
é menor.
Porque eu
mandei para cá,
voltou para cá,
demorou para chegar,
lá e o cara falou assim,
ah, deixa quieto
esse e-book da Rose
que eu vou,
porque ele é um cara
que ele não para,
entendeu?
Então, assim,
tem também, pessoal,
essa questão,
o opt-in
funciona para qualquer empresa?
Não.
Você tem que conhecer
o público,
você tem que perceber
isso daí,
né?
Por exemplo, assim,
no meu caso ali,
eu tenho uma,
eu fiz uma live
com o Vinícius,
acho que foi com o Vinícius,
foi antes do Vinícius,
não sei,
foi do Vinícius
lá aqui do WhatsApp
que eu dei lá
o workflow.
E o meu mount,
que ele é mais lentinho mesmo,
eu deixo ele mais de boinha
porque é o modo
que ele opera.
Então,
o mount é aquele jeito,
ele opera igual
para todo mundo, né?
Então,
como eu pisei no freio
em relação à campanha,
também vai mandar e-mail
devagar.
Então,
às vezes,
você vai lá
e preenche lá
um formulário
para poder baixar o e-book
e poder baixar o workflow
lá e demora
para chegar o e-mail.
A quantidade de gente
que entra no chat,
que me manda e-mail
e fala que demorou
para chegar.
Então,
assim,
imagina se eu colocasse
um opt-in
na frente do cara.
Então,
o Thiago está ali.
O Thiago,
ele quer resolver agora
o problema dele.
Ele foi no YouTube
como buscar contatos
no N2N.
Achou lá o meu vídeo.
Aí,
eu mostrei,
falei,
nossa,
que legal.
E eu falo,
gente,
pode baixar aqui o workflow.
Ele vai lá e baixa,
vai na minha landing page.
Olha só,
ele estava no YouTube,
foi para a landing page,
para a minha landing page,
preencheu um formulário
e aí ele fica esperando.
E aí,
demora 3,
4 minutos,
chega um e-mail para ele,
confirme a sua inscrição.
O Thiago vai falar,
ah,
sai para lá.
Assim,
ele já perdeu
aquele pique que ele estava
de fazer aquilo ali.
Entendeu?
E outra,
vai que ele confirma a inscrição,
ainda vai demorar um pouquinho
para chegar o outro e-mail
para ele,
que é realmente
o e-mail que ele quer.
Então, pessoal,
ao mesmo tempo
que a gente defende
o opt-in
e realmente
é um item
que tem que ser defendido,
porque serve para muitos,
mas não serve para todos.
É bom você olhar
na sua empresa,
na sua realidade,
os clientes que você atende.
Será que se eu colocar
um opt-in ali,
eu não estou dando um tiro no pé?
Porque às vezes
você vai ver
que ninguém continua
a sua campanha
porque não passou no opt-in.
Eu vejo muito isso daí,
pessoal.
A campanha aqui,
na sexta-feira de manhã
eu fiz uma
e hoje de manhã
eu fiz outra,
que é um cliente
que eu atendo recorrente aqui.
Ele trabalha
com um empréstimo.
Ele manda um e-mail,
o custódio entra
no site dele,
faz uma simulação
de empréstimo,
o mouse que recebe
e manda o e-mail.
E aí
a reclamação
foi a seguinte.
Ô Luiz,
as minhas campanhas
não estão funcionando,
as pessoas
não estão recebendo os e-mails.
É sempre assim,
o custódio
é sempre assim,
o mouse não está funcionando.
Aí eu vou,
lá vou eu,
olha o log,
olha o servidor,
olha o cron,
tudo no...
O Maltic é bugado,
vamos exagerar também.
Mas também não é assim,
né?
Aí você vai lá
a campanha,
está lá a campanha,
mandou um e-mail
para o cara,
a campanha só continua
se ele clicar no link.
Eu falei,
cara,
ninguém clicou no link.
A campanha está funcionando,
é que ninguém
se interessou
em clicar no link.
Então assim,
pessoal,
imagina se eu pôr um opt-in
para esse cara aí,
se no e-mail
que a pessoa acabou de simular,
ele mandou um e-mail
com a simulação,
o cara já não clicou,
imagina que para receber
ali a simulação
ele tem que fazer um opt-in,
aí ele não tem lead mesmo,
né?
Então assim,
tem alguns casos,
pessoal,
que não se aplica o opt-in,
né?
Assim,
não se aplica assim,
é pior ter o opt-in,
né?
E aí você pode fazer um opt-in
um pouco mais implícito,
né?
Vamos dizer assim,
um pouquinho mais simples.
Oi?
Deixa eu só dar uma parte,
você falou uma coisa interessante,
eu vou te dar um outro exemplo
desse negócio aí,
eu fiz um esquema desse
para um cliente,
onde eu fiz um pouco diferente,
o cliente entrava no site,
no formulário lá,
ele tinha a parte de simulação
de empréstimo,
onde ele colocava
o valor que ele queria,
as parcelas,
quantos meses,
e aí o que que acontecia?
O Maltique mandava um e-mail
para a pessoa responsável
por essas análises
na empresa,
só que aí a pessoa
tinha que entrar em contato
com o cliente
ou pelo WhatsApp
ou por telefone,
e eu fiquei espantado
com aquilo,
porque ela falou assim
para mim,
história impressionante,
cai aqui no meu e-mail,
está bem rápido o negócio,
eu já entro em contato
com a pessoa,
de cada 10 que eu tento
fazer contato,
dois me atendem,
e a pessoa entrou lá no site
e está pedindo para eu,
está pedindo valor,
e nem assim os caras
te retornam,
é impressionante.
E qual que é o problema aí pessoal?
O cara vê que tem
10 pessoas entrando,
ele contrata gente
para atender para ele,
mas no fim mesmo
não gerou nada,
entendeu?
Então,
eu não posso considerar
assim como bom
se as pessoas
entram na loja,
eu vou considerar como bom
se elas compraram na loja,
né?
Aí sim,
mas só entrar ali
vai ter gente,
tem gente que,
eu trabalhei em comércio
aqui na minha cidade,
uma loja,
uma lojão,
trabalhei muitos anos nela,
a gente fazia um BI
meio arcaico,
antes da era do BI,
que assim,
estava nublado o tempo,
estava nublado,
e se fosse chover,
eles mudavam as araras
de posição,
punha tudo perto da porta,
porque na hora que chovesse
o povo ia correr
para esconder,
que a loja é bem grande,
então ficou um montão
de gente ali,
era a chance
de ver as promoções,
né?
Então assim,
a loja funcionava
de acordo com o dia da semana,
com o que estava
por vir aí,
sabe?
Então assim,
era,
a gente tem que
observar isso,
não é porque entrou
na loja
que vai comprar,
né?
Então,
o problema que se gera
é esse,
se você usar como parâmetro
o número de pessoas
que entram,
você pode
sobreestimar as coisas,
né?
É bom você,
como o Cristócio falou,
se 10 preencheu,
mas 1 comprou,
você tem que
considerar que é 1,
né Cristócio?
Vamos dizer assim,
eu tenho que fazer
a minha base
em cima desse 1 aí,
não em cima dos 10,
né?
Então,
se eu tenho
uma base ativa
de contatos,
de 300 contatos,
e eu tenho
10 mil contatos
na minha base,
eu tenho que alinhar
a minha expectativa
para os 300,
não para os 10 mil,
né?
O que você conseguir
vender para os 10 mil,
beleza,
mas alinha a expectativa
em relação aos 300.
Isso aí,
pessoal,
é para começar
o negócio a funcionar,
né?
e desde o começo,
quem for trabalhar
com cliente,
desde o começo,
você jogar a real nele,
vai falar assim,
olha amigo,
está andando assim,
Luiz,
não está bom,
então vamos mudar,
mas o problema é,
mas assim,
você ver que está ruim,
não é problema pessoal,
o problema é você
achar que está bom
e não está,
não está,
a conta não está fechando,
né?
Ah não,
nossa,
eu fiz aqui a campanha,
entrou lead para caramba,
tá,
mas e aí,
o que esses caras fizeram
depois que eles entraram,
entendeu?
Então o opt-in
é uma maneira que você tem
de medir isso aí,
beleza aqui pessoal?
Essa parte do opt-in,
então a gente falou bem
e falou mal dele,
tá?
Avaliar bem
se o opt-in
serve para você,
pode ser que não sirva,
né?
E não tem pessoal,
entenda também outra coisa,
né?
não tem só esse opt-in
de e-mail,
existem outros tipos
de opt-in
que,
como eu falei para vocês,
são esses mais implícitos,
né?
Por exemplo,
a Sara está aqui,
a Sara vira e mexe,
aparece alguém
e fala assim,
ah Luiz,
o fulano de tal
está precisando de ajuda,
aí,
ah,
acessa a minha agenda
e a agenda pessoal,
é legal porque assim,
a minha agenda,
ela deixa você agendar
só um dia para frente,
então para hoje
não tem para agendar,
mas para amanhã já dá
e realmente tem dia
que está tudo cheio mesmo,
se o cara acessou ali
e ele viu que só tem
horário quinta-feira,
se ele quer mesmo
falar com você,
se ele está precisando
mesmo falar com você,
ele agenda para quinta-feira,
e ele pode até
agendar para quinta-feira
e vir no chat aqui
e dar um verde na Sara,
não tem como o Luiz puxar um pouquinho
antes não,
acontece sempre isso daí,
mas ali você percebe
que a pessoa realmente
está interessada,
então se alguém cancelar,
eu até coloco ele no lugar,
agora tem aqueles
que eles querem falar,
estou com um problemão,
você fala assim,
vamos marcar um horário,
a marca aqui é um horário,
o cara não marca,
então assim,
será mesmo que eu precisaria
criar um negócio com aquilo ali,
todo agendamento que eu faço
no meu calendário,
eu crio um negócio no HubSpot,
então se será que,
vamos dizer assim,
esse cara que ele estava
com um problemão enorme,
mas ele não quis nem
agendar uma coisa para conversar,
será que era um problemão
tão grande,
será que eu vou perder
o meu tempo com ele
porque eu reviso manualmente
isso daí,
então eu quero ter mais certeza
que compensa fazer aquilo
com aquela pessoa
do que eu só ficar pegando,
aqui no interior a gente
chama de faísca,
ele passa faísca,
mas não pega fogo,
entendeu?
Então assim,
é importante só
para você poder medir a base,
então não tem só
esse opt-in de e-mail,
você pode criar
algumas barreiras
para a pessoa poder entrar,
não impedir que ela entra,
mas dependendo
do que você está querendo
conseguir ali,
você testar
se ela realmente
está interessada
porque só gerar volume
ali de acesso
de lead
pode atrapalhar vocês,
e eu vejo
muita estratégia aqui
que está ruim,
que não está dando direito,
assim,
é lindo,
o pessoal manda e-mail,
o pessoal abre e-mail,
mas não compra,
por quê?
Porque não está
bem alinhado ali
a expectativa,
né?
Beleza aqui,
pessoal?
Alguém já viu
o formulário
que abre um pop-up
e ele pergunta
seu nome,
você preenche o nome,
ele avança,
aí ele pergunta
seu telefone,
aí ele avança,
aí ele pergunta
seu e-mail,
e aí ele já manda,
tem uma técnica
que o pessoal usa aí
que é você,
ao invés de você dar
um formulário
quando a pessoa
já vê tudo,
você vai perguntando
um por vez
para ela,
para ver se ela
vai ter a paciência
de preencher
aquele um por vez,
se ela não tiver a paciência
de preencher
aquele um por vez,
você já elimina o cara,
tá entendendo?
É um opt-in
que você está fazendo,
é uma maneira
de você saber
se aquele cara
quer mesmo estar ali
ou não,
né?
E aí fica
a critério de vocês,
né?
Como controlar
isso daí.
Plugin Fluent Forms
faz isso.
Fluent Forms,
né?
Tem gente que põe
um bot,
né?
Põe um bot
para dar uma filtrada ali,
então o cara chega
e fala,
nossa cara,
eu estou com um problemão aqui,
aí o bot,
ok,
você precisa de
financeiro,
suporte,
o cara nem responde.
Então não era um problemão
tanto assim,
você já perguntou
para ver se ele vai
passar aquela barreira.
Passou aquela barreira,
beleza,
entendeu?
Então assim,
é uma maneira pessoal
que você tem
de segmentar mais.
No e-mail
é muito bom
ter isso daí,
no e-mail
é muito bom
ter isso daí,
porque
como você vai montar
uma sequência,
é legal você já
de antemão saber
se vai compensar
fazer aquela sequência,
porque tem um desgaste,
né?
O pessoal
que não faz o opt-in,
eles têm que entender
que existe um desgaste
seu com a base.
Cada mensagem
que você manda,
ou você está
melhorando
com a pessoa,
ou você está
se desgastando
com ela,
né?
E tem que ter
essa noção,
um cara que não
fez o opt-in,
um cara que para ele
não valeu nem a pena
fazer aquilo ali,
para ele receber
um e-mail seu
com uma promoção,
uma coisinha,
ele marcar um spam lá
é um pulo.
E isso aí é prejudicial
para os próximos
envios seu,
não para ele,
mas para o restante
da galera, né?
Ah, Luiz,
eu tenho aqui
mil contatos.
Pessoal,
dos mil contatos,
se 10 apertar
o botão
seu do spam
e você está
na Amazon,
já é o suficiente
para a Amazon
começar a abrir
alertinha no painel
para você,
te mandar uns e-mails
aqui do customer
success dele ali,
sabe?
10 pessoas,
não precisa nem ser muito,
10 pessoas.
Então,
ficar bem atento,
tá, gente?
É um assunto
que o pessoal
dá um migué ali,
mas é importante
a gente estar
sempre falando dele
e vocês têm
essa noção aí,
beleza?
Alguma pergunta
aqui, pessoal?
Estou tranquilo?
Acontece, né?
A implementação
do opt-in,
ela também é um,
ela é assim,
não tem um jeito
certo de fazer,
não tem um jeito
errado de fazer.
Se eu pegar
cada um de vocês aqui,
tem certeza
que cada um
mostra de uma maneira.
O custódio
vai falar assim,
ah, Luiz,
eu ponho no segmento,
depois eu tiro do segmento,
o Thiago,
ah, Luiz,
eu ponho uma tag,
tiro uma tag,
eu coloco num campo,
tiro num campo,
assim,
cada um aqui
vai ter uma ideia
de como fazer
um opt-in.
O custódio,
você monta como o seu?
Você monta por tag,
por campo,
por segmento,
como é que você faz?
Por estágio?
Eu monto
por segmento.
Você põe no segmento
ou tira do segmento?
Eu já fiz as duas formas,
eu já fiz por tag,
eu já fiz por segmento,
exatamente,
eu ponho no segmento,
tiro no segmento.
É, porque assim,
eu particularmente,
eu vou mostrar para vocês aqui,
eu já gosto de usar
a questão de um campo,
né?
Então, por exemplo,
eu venho aqui,
eu crio um campo,
eu vou aqui nos campos
personalizados,
eu vou criar um campo ali
chamado de opt-in,
por exemplo,
né?
Então,
vamos pegar aqui,
um campo novo,
um novo campo,
né?
Eu vou chamar ele de
opt-in,
vamos pô,
realizou o opt-in.
Esse é um,
vamos perguntar para mim,
Luiz,
por que que você faz
num campo?
Né?
Claro pra vocês,
não tem jeito certo,
não tem jeito errado,
né?
Assim,
de fazer isso daí,
dá para fazer a mesma coisa
com tag,
com segmento,
com estágio,
né?
A mesma coisa.
A única vantagem
que eu dou de dica
para vocês
em fazer com o campo
é que quando eu uso
um campo,
eu posso utilizar
o recurso
do conteúdo dinâmico.
A gente viu
na aula do e-mail,
né?
A gente pode pôr
ali um conteúdo dinâmico.
Às vezes,
para a pessoa
que fez o opt-in,
você pode pôr
um conteúdo a mais
para ela.
Ou a pessoa
que não fez o opt-in,
não concluiu ainda,
você pode colocar
um outro conteúdo
para ela,
né?
Então,
na sua newsletter
normal,
no seu,
você pode só
dar um blefe.
Então,
a pessoa fez o opt-in,
porque lá no campo dinâmico,
pessoal,
no conteúdo dinâmico,
eu só vou conseguir buscar
informações de campos
do contato,
né?
Eu não consigo buscar
tag, segmento lá,
acaba sendo mais os campos.
Então,
eu salvando a informação
no campo,
eu tenho esse benefício
de ali.
Então,
imagina que
nas minhas
newsletters normais,
né?
Eu vou ter uma
verificação lá.
Se o cara for
para o contato meu,
ele fez o opt-in,
né?
Eu posso pôr uma mensagem
lá para ele.
Ou eu posso deixar
em branco.
Se o cara não
fez o opt-in,
eu posso dar um blefe
lá para conseguir
o opt-in dele,
né?
Eu posso colocar assim,
ó.
Olá, Thiago,
tudo bem?
Você ainda não
confirmou a sua
inscrição na
minha newsletter.
Clique aqui para
confirmar e evitar,
né?
E evitar aí de você
parar de receber
as minhas
comunicações,
por exemplo.
Eu não vou fazer isso,
mas eu estou
dando um caô
no Thiago ali,
tá entendendo?
Vamos ver se o Thiago
vai clicar nesse link aqui.
Não,
se ele ler o meu e-mail,
ele vai ver aquilo ali.
Quem sabe aquilo ali
não faz com que ele
clique lá e confirme
o opt-in.
Né?
Porque às vezes,
pessoal,
a pessoa não confirma
o seu opt-in
no e-mail de opt-in,
mas ela pode confirmar
esse opt-in aí
de outra maneira,
né?
Eu só quero saber
se ela teve a boa vontade,
se ela teve ali a...
se compensou mesmo
para ela
confirmar o cadastro
comigo, né?
Uma coisa é o teu
Thiago na base,
outra coisa é o teu
Thiago na base
e ele falando
que ele quer receber
o meu conteúdo,
né?
É um passo a mais
que ele deu, né?
É...
Aquela história,
o pessoal fala,
né?
Uma coisa é namorar,
outra coisa é namorar
sério, né?
Então, assim,
eu tenho que ter
essa noção, né?
Eu tenho que ter
essa separação
na minha base.
Então,
ah, Luiz,
a minha campanha
de opt-in
é uma campanha
que ela se estende.
Enquanto o cara
não fizer,
eu vou dar chance
para ele fazer, né?
Eu vou continuar
mandando e-mail
para ele,
sem problema,
mesmo estando
com pouca expectativa.
mas eu quero
insistentemente
saber
até o dia
que demorou
para o Thiago
ir ali
e clicar
naquele campo,
né?
Então, pessoal,
é uma maneira
que vocês têm
de conhecer
melhor a sua base,
né?
e oferecer
essa possibilidade
não só
nessa campanhazinha
que é mais simples
de mandar um opt-in,
clicou lá no ativo,
eu mudo o valor
do campo dele,
não só ali, né?
Mas você dá
mais possibilidades
de opt-in.
Fazendo pelo campo,
eu posso colocar
no conteúdo dinâmico.
Beleza aqui?
Alguém tem algum comentário
aqui,
alguma dúvida aqui?
Outro motivo...
Luiz.
Oi?
Se o cara, por exemplo,
não clicar
no primeiro e-mail
de dupla confirmação,
eu posso mandar
uma mensagem
de WhatsApp
meio que para dar
uma acelerada nele
falando,
ó, vai lá no seu e-mail
que tem um link
para você confirmar.
Pode?
Pode também.
Assim,
aí, ô Thiago,
aí é boa
essa pergunta sua
pelo seguinte,
dependendo
de quantos canais
você usa,
você pode querer
fazer o opt-in
por canal.
Então,
imagina, Thiago,
num e-mail,
num formulário
que eu pedi
o seu nome
e o telefone,
né?
E aí você vai criar,
ok,
ó,
você pôs assim,
ó,
realizou o opt-in
e-mail,
né?
Eu vou ter um campo
onde eu vou controlar
se você apertou
que quer receber
num e-mail,
né?
Mas que você falou,
eu posso mandar
um zap também
para o custódio.
Fala, custódio,
tudo bom?
É,
o WhatsApp,
se você usar lá
a API oficial,
ou até o mesmo aí,
dependendo de quem usa
aquelas APIs paralelas,
também tem a opção
de você pôr o botão,
né?
Então,
o Carlos montou
uma campanha,
o custódio entrou
na campanha do Carlos,
o Carlos mandou
um e-mail para ele,
custódio,
tudo bom?
Confirma aqui
que você quer
continuar recebendo
as minhas newsletters,
né?
Para eu poder
continuar conversando
com você aqui,
né?
E o custódio
vai lá e confirma
no e-mail.
Aí o Carlos
espera uma hora
e ele manda
um zap
para o custódio.
Oi, custódio,
tudo bom?
Vamos supor que o custódio
confirmou lá o e-mail.
O Carlos
fala assim,
ó, custódio,
tudo bom?
Olha só,
eu também posso
comunicar por aqui
quando eu fizer
novos webinars,
né?
Então,
assim você vai poder
participar dos eventos
ao vivo,
né?
Ou então conteúdos
que eu só mando
pelo WhatsApp,
eu não mando
por e-mail.
Vamos supor que você
faça isso daí,
né?
E aí o custódio
falou,
aí marcou não.
Então,
no e-mail,
o custódio fez
o opt-in.
No WhatsApp,
o custódio não fez.
Entendeu ou não?
Vamos dizer assim,
ele pode
montar
essa regra,
né?
E por campo,
fica legal,
né?
Fica legal fazer isso daí.
Imagina,
Tiago,
que uma pessoa
no e-mail,
né?
No e-mail,
você poder colocar
lá um conteúdo
dinâmico
para quem não
fez o opt-in
ou para quem
está pendente,
a gente vai ver aqui
que são três status,
né?
Eu tenho três
níveis de opt-in,
enquanto a pessoa
não fez o opt-in,
eu posso pôr um
textinho no e-mail
para ela falando
de outros canais também.
Olha,
você também pode
receber meus conteúdos
no WhatsApp
para a pessoa
poder clicar ali,
entendeu?
Então,
se ela falou que não,
eu não mostro mais.
Se ela falou que sim,
eu não mostro mais.
Se ela não falou nada,
eu continuo mostrando,
entendeu?
Então,
essa maneira de você
fazer com campo
fica um pouquinho
mais flexível
para você.
Até para você
poder usar
em outros canais.
Beleza?
meu campo aqui,
eu vou chamar então agora,
em homenagem ao Tiago,
eu vou chamar opt-in e-mail.
E eu vou nomear ele aqui,
opt-in e-mail.
E aí entra mais uma dica
para vocês.
Luiz,
não podia ser segmento,
tag,
estágio?
Pode.
Eu gosto de colocar por campo
porque a gente vai ter
aula do Metabase.
Na hora de você montar
um relatório,
é legal você poder
montar um relatório
através do opt-in do cara.
Então,
eu tenho taxa de abertura
para quem fez opt-in
e eu tenho taxa de abertura
para quem não fez opt-in.
Eu salvando a informação
no próprio contato,
fica mais fácil
eu poder juntar os dados
ali na hora de montar
um relatório.
Eu tenho uma tabela
menos para pesquisar.
Como já está no contato,
fica mais fácil.
Que também é uma informação
que a maioria das pessoas
simplesmente ignora.
Se eu vou ter uma taxa
de opt-in
para o cara
que deu um passo além
e marcou lá
que quer receber
e eu vou ter
uma outra taxa de opt-in
para essa turma aí
que,
uma taxa de abertura,
para essa turma aí
que não se deu o trabalho
de confirmar.
Pode até ser
que o cara abra o seu e-mail,
participe,
e você continue
tentando o opt-in dele,
assim ali,
mas é bom você ter
essa avaliação.
Taxa de abertura,
taxa de engajamento
para quem confirmou,
taxa de abertura,
taxa de engajamento
para quem não confirmou.
Eu, particularmente,
não sou muito fã
de você ignorar
o cara que não fez opt-in.
Eu acho que se ele entrou ali,
beleza,
mas lembra-se disso.
Quando vocês lembraram do opt-in,
lembrem em relação
à expectativa.
Não alimentem a expectativa
com esse cara,
mas continuam ali
a comunicação com ele.
Beleza aqui?
Tudo certo, Thiago?
A Rose?
O Carlos?
Beleza, beleza.
Belezinha.
Beleza.
Aí, pessoal,
eu tenho aqui
o campo selecione.
E nesse campo selecione,
eu gosto de criar
três status
para o meu opt-in.
Eu vou ter um status
chamado
pendente,
peraí,
não é pendente não,
é o...
Ai, que nome que eu uso mesmo.
É o não
iniciado.
Eu vou ter o pendente.
Eu vou ter o realizado.
Se você quiser,
se você for realmente
muito...
Vamos usar o pendente,
o não
realizar.
Então, vamos fazer com três
para ficar mais fácil
para vocês.
Por padrão, pessoal,
todo mundo vai ser pendente.
Ou seja,
entrou na minha base,
opt-in
descarta pendente.
A parte boa
de você fazer assim
é que você vai forçar
todo mundo
a fazer
esse opt-in
até mesmo
quem já é contato.
Então,
eu vou vir aqui,
por exemplo,
e eu vou colocar,
eu vou salvar
como pendente
realizado
e aqui eu vou
pôr como não
realizado.
Lembrando sempre,
pessoal,
que eu estou fazendo
daqui dessa maneira,
organizando meu banco
de dados bonitinho
assim,
para lá na frente
a gente poder usar
isso aqui do Metabase,
para a gente poder
montar um relatório.
Então,
eu posso,
eu vou ter pendente,
ou seja,
todo mundo que está
no meu Maltic,
ele está com
opt-in pendente.
Eu vou mandar
uma série de e-mails
ali para ele,
imagina o Tiago
vai falar assim,
ah, Luiz,
eu mandei,
quem falou,
três e-mails
para o cara,
mandei três e-mails
para o Luiz.
Enquanto o Luiz
está na campanha,
o Luiz é pendente.
Se o Luiz
confirmar
em algum
desses três e-mails,
eu marco
como opt-in
realizado.
Mas passou
o terceiro e-mail,
eu esperei
mais uma semana
ainda,
para ver se dava
chance do Luiz
clicar lá no ativo,
Luiz não
clicou mesmo,
eu vou mudar
para não realizado.
Ou seja,
ele não é mais pendente.
O pendente,
eu não fiz
ou estou fazendo
o opt-in
dele.
Esse cara aqui,
eu fiz a campanha,
mas ele não passou.
E esse cara aqui,
eu fiz a campanha,
ele passou.
Pegaram aqui,
pessoal,
essa questão aqui?
Luiz,
mas depois que você
coloca lá
não realizado,
vamos supor que
esse contato daqui
a 30 dias
ele vai lá
e clica,
aí ele muda
o status, né?
Isso,
porque eu vou fazer
uma outra campanha
para confirmar isso daqui.
que eu fico vendo
nas minhas listagens,
tem gente que demora
30,
40 dias para abrir e-mail.
E outra,
também vai em questão
de confiança,
porque assim,
uma outra coisa que é legal
vocês fazerem,
como o Maltic salva
a data que a pessoa entrou,
você pode montar
uma campanha inicial
obrigatória
para passar,
mas essa daí,
se o cara não confirmou,
mas ele está abrindo e-mail,
você pode fazer
uma vista grossa
para ele,
vamos dizer assim.
mas vai ter aquele cara
que está seis meses
na base
e ele abriu,
vamos supor que o custódio
manda e-mail toda semana,
e o cara está seis meses
na base
e abriu menos
de cinco e-mails.
Esse aí
é um cara
que você pode vir aqui
e marcar ele
como não realizado
e filtrar esses caras
e fazer uma nova
campanha para ele.
Então,
eu vou ter uma campanha
oficial para quem
entrou hoje
e daqui a três meses
ou daqui a seis meses
eu posso fazer
uma outra campanha
para esse cara
para ver se dessa vez
ele engaja.
Pegou, pessoal,
essa questão aqui?
Então,
de eu ter três status,
todo mundo vai ser pendente,
todo mundo é pendente,
né?
Quem confirmar
vai ser realizado,
quem passar pela...
Aqui eu fiz errado aqui,
realizado.
Quem passar pela campanha
e não clicar em lugar nenhum
vai ser um não realizado.
Beleza?
Aqui?
Aqui.
Então,
assim,
aí também,
vai também de vocês
como que vocês vão
organizar a sua base.
Uma outra coisa
que eu dou de dica
para vocês,
na listagem de contato,
legal você colocar lá.
Então,
você vem aqui em configurações,
a gente viu
isso aqui na hora
de configurações,
configurações de contato,
eu posso pôr que opt-in e-mail,
né?
Então,
eu vou tirar,
por exemplo,
aqui,
aqui,
eu vou colocar
no finalzinho,
opt-in e-mail.
Salvar aqui.
Então,
na hora que eu for listar lá
os contatos,
vai aparecer para mim
se a pessoa tem opt-in,
não tem opt-in, né?
Beleza aqui, pessoal,
essa parte de criar o campo
e marcar os três status?
Tudo tranquilo?
Alguma dúvida aqui?
Posso continuar?
Aí, pessoal,
o que acontece?
Eu vou vir aqui,
você viu que tem uma galera
que está com opt-in em branco?
É uma coisa que a gente vai ter
que lidar com isso aqui,
opt-in em branco
e o pendente,
eu vou considerar
como a mesma coisa, tá?
Daqui a pouco,
a gente vai montar
um segmento isso daqui.
E o que vai fazer a pessoa
fazer o opt-in comigo?
Eu vou criar um ativo.
Então,
eu vou criar um asset aqui.
Esse ativo,
eu vou colocar ele
em todos os meus e-mails.
vai ser o confirma
opt-in.
Esse ativo aqui, ó.
É o que o Custodio perguntou, né?
O Custodio falou assim,
ah, Luiz,
eu mandei o e-mail para o cara,
esperou uma semana,
ele não interagiu
com nenhum dos e-mails
que eu mandei,
eu vou marcar como não realizado
para ter um controle aqui.
Mas e o dia
que ele abrisse?
E se ele voltou lá,
o cara voltou no tempo aí,
ele abriu lá o e-mail dele,
o primeiro e-mail,
ele achou lá e falou,
vou confirmar aqui, né?
Ele clicou.
Aí sim,
eu vou montar uma outra campanha
para tratar essa exceção aí, né?
Essa galera que confirma depois.
Mas o que vai fazer o cara sair
para realizado
vai ser ele baixar esse ativo aqui.
Tudo certo aqui, pessoal,
em relação a isso daqui?
Esse ativo,
eu vou pôr em todos os meus e-mails, né?
A vantagem para vocês,
a vantagem de eu ter um campo
controlando o status do meu opt-in
é que eu vou poder criar
um conteúdo dinâmico no e-mail, né?
Então, se o contato for diferente
de realizado,
ou seja, está vazio,
qualquer coisa,
qualquer outra coisa,
não seja realizado,
eu posso mostrar um textinho
lá no corpo do e-mail.
Ei, Luiz, tudo bem?
Olha, você ainda não fez o opt-in comigo, né?
Aí você põe, né?
Quem faz o opt-in
recebe mais e-mails, novidades, né?
Não fique de fora dessa.
Campanha de rádio, né?
Então, assim,
você vai poder utilizar.
Até aqui, tudo bem, pessoal?
Essa questão aqui de você
utilizar um ativo
para confirmar o opt-in?
Vou pôr um e-mail qualquer,
uma página qualquer aqui, tá bom?
Você vai criar uma página bonitinha
de obrigado lá no seu site, né?
Quando a pessoa clicar,
você dá um joinha para ela e fala,
ó, tamo junto.
Beleza aqui, pessoal?
Essa questão aqui?
Criar um ativo para opt-in?
Então, ok.
Baixar este ativo.
Recebe a marcação
que realizou o opt-in.
Tranquilo, tranquilo aqui, pessoal?
Tiago, Rose.
Tranquilo.
Deixa eu ver se eu tenho aqui.
Eu criei algumas.
Vamos chamar de onboard.
Oi.
Oi.
Tranquilo, Rose?
Tranquilo.
Aí, ó,
vamos montar primeiro
essa campanha aqui, então.
Então, eu vou vir aqui, ó,
eu vou montar um segmento.
Esse segmento aqui, ó,
ele vai...
