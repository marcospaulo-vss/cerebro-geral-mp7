---
tipo: transcricao-aula
curso: Formação - Promova Web
especialista: Luiz Eduardo Oliveira Fonseca (Promovaweb)
modulo: "05. Automação de Marketing"
submodulo: "1.05 - Envio em Massa com Mautic"
tag: "#F438"
message_id: 440
tamanho_mb: 428.18
atualizado: 2026-10-19
---

# #F438 26. Construção de E-mails (Parte 03)

- **Curso:** [[cursos/formacao-promova-web/CURSO|Formação - Promova Web (Luiz Eduardo Fonseca)]]
- **Módulo:** `05. Automação de Marketing` | **Submódulo:** `1.05 - Envio em Massa com Mautic`
- **Tamanho do Arquivo Original:** `428.18 MB`
- **Cérebro de Referência:** [[cerebros_referencias/Luiz_Eduardo_Promovaweb/PERFIL_E_FRAMEWORKS|Dossiê Promovaweb]]
- **Voltar ao Índice:** [[cursos/formacao-promova-web/00_INDICE_FORMACAO_PROMOVA_WEB|Índice de Aulas]]

---

## ⏱️ Transcrição Detalhada com Carimbos de Tempo

[00:00 - 00:09] Pessoal, aquele mesmo esquema de sempre, tá? Quem tiver alguma dúvida aí, fica à vontade aí pra perguntar, tá bom?
[00:10 - 00:29] A gente viu na aula passada, né, as questões aqui do e-mail, as questões mais técnicas, né, vamos dizer assim, né, como agendar o e-mail, como publicar, se publicar, como é que o Mauro que trata o e-mail e tudo, né, aquela Bia avançado, o tipo do e-mail, né, hoje eu vou mostrar pra vocês mais algumas coisas de e-mail aqui,
[00:30 - 00:31] que também é importante saber.
[00:33 - 00:38] Acho que todo mundo que já montou um e-mail no Mauro, né, a gente já acabou montando aí algum e-mail no Mauro.
[00:39 - 00:47] O Mauro, pessoal, ele, ele, no corpo do e-mail aqui, ele permite um grau de customização.
[00:48 - 00:56] Eu acho que hoje, toda plataforma de e-mail permite que você venha aqui e insira um token, né, você insira aqui um, uma, um trechinho de texto,
[00:58 - 01:06] é o nome do contato, uma, um, algum campo que você tem ali, né, e o Maltic não é diferente.
[01:07 - 01:16] Só que no mundo do Maltic, é, é um pouquinho mais chatinho de fazer, né, o tokenzinho dele, né, mais ou menos ali o que a gente acaba fazendo no N2N também,
[01:17 - 01:22] pra poder pegar os campos dinâmicos ali que vêm na informação pra gente, né.
[01:23 - 01:29] Aqui no Maltic, pessoal, o token do Maltic, ele é feito aqui com, com chaves, né, ó, então eu vou fazer uma chave aqui,
[01:30 - 01:32] e ele começa com o Contact Field.
[01:35 - 01:44] Uma coisa importante é que no Maltic 3, até o Maltic 3, no Maltic 3.1, ele defasou o token Lead Field.
[01:45 - 01:53] Então a gente escrevia Lead Field e e-mail, pra poder pegar o e-mail do cara, né, do Maltic 3.1 pra frente, virou Contact Field, né,
[01:53 - 01:59] e gerou um bait transtorno, porque quem tinha muito e-mail configurado, os e-mails pararam de funcionar, tinha que ir lá e tinha que editar,
[01:59 - 02:02] mas é Contact Field, tá, gente?
[02:03 - 02:07] Então, uma vez que você abriu aqui a chave, escreveu Contact Field igual,
[02:08 - 02:10] você vai colocar o nome de um campo aqui.
[02:11 - 02:13] E aqui, ó, deixa eu mostrar pra vocês aqui um truquezinho.
[02:15 - 02:16] Aqui nos campos do Maltic, né.
[02:16 - 02:20] Quando a gente, lá na aula que a gente criou o campo, então a gente foi lá, criou alguns campos, né,
[02:21 - 02:22] eu criei aqui o campo Grau, por exemplo,
[02:23 - 02:27] esse pseudônimo aqui, ó, é ele que eu uso nos meus tokens.
[02:28 - 02:32] Então, se eu quiser colocar no corpo do e-mail qual é o grau do contato,
[02:32 - 02:35] eu vou vir aqui e escrever, ó, Grau, ó lá.
[02:35 - 02:39] Então, fica Contact Field igual a Grau.
[02:40 - 02:46] Aonde tiver esse textinho aqui, pessoal, o Maltic vai substituir e colocar qual que é o grau do contato.
[02:47 - 02:48] Ele vai buscar no banco de dados.
[02:49 - 02:51] Na hora que ele for mandar o e-mail pro Vinícius,
[02:52 - 02:54] ele vai no banco de dados e vai falar qual que é o grau do Vinícius.
[02:54 - 02:56] Ah, é o nível 1.
[02:56 - 02:59] Então, ele vai escrever no e-mail aqui nível 1, né.
[02:59 - 03:05] Então, por exemplo, não, o Vinícius poderia, eu poderia vir aqui e montar uma linha do meu e-mail assim.
[03:06 - 03:11] É, você que chegou no grau.
[03:12 - 03:14] Aí vai vir um token LIA, ó lá.
[03:14 - 03:17] Então, ele vai, na hora que o Maltic for compilar esse e-mail, né,
[03:18 - 03:20] ele vai colocar, ó, você que chegou no grau,
[03:20 - 03:25] aí ele vai, pra cada um dos contatos, vai verificar qual que é o grau do custódio,
[03:25 - 03:28] qual que é o grau do Vinícius, qual que é o grau do Tiago.
[03:28 - 03:31] E aí ele vai colocar o grau correspondente ali.
[03:32 - 03:34] Tudo certo aqui, pessoal, em relação ao token?
[03:34 - 03:36] Como é que funciona esse token aqui?
[03:41 - 03:42] Aí, o que acontece?
[03:43 - 03:44] Sim, sim, sim.
[03:44 - 03:47] Era justamente ele aqui no grau, não tem, né?
[03:48 - 03:49] Não tem.
[03:49 - 03:53] No legacy dele, a pessoa vê a etiqueta, né?
[03:53 - 03:57] Aí eu digo, como é que a gente sabe o que é que tem que colocar aí?
[03:57 - 04:01] Eles estão trabalhando pra poder voltar aqui um atalho ali pra gente, né?
[04:01 - 04:02] Mas faz falta, né?
[04:05 - 04:07] Eu, eu particularmente...
[04:07 - 04:10] É, que geralmente você...
[04:10 - 04:12] Faça a colinha ali, né?
[04:12 - 04:16] Faça uma colinha dos tokens que eu mais uso ali, né?
[04:16 - 04:18] Você vai pegar os nomes dos campos aqui, né?
[04:19 - 04:20] Pra poder colocar lá.
[04:21 - 04:23] Só que daí, pessoal, é...
[04:23 - 04:24] Acontece muito o seguinte.
[04:25 - 04:27] E se o Adonis não tem o grau?
[04:28 - 04:29] Vai ficar...
[04:29 - 04:34] Você que chegou no grau vazio, não vai preencher nada, certo?
[04:35 - 04:37] Eu posso vir aqui, ó, e colocar um pipe.
[04:37 - 04:38] Pipe é aquela...
[04:38 - 04:42] Aquele travessão, sabe aquele caractere que é um travessão?
[04:42 - 04:46] Fica do lado do shift no teclado ali, né?
[04:46 - 04:50] Ó, e aí eu posso colocar um teste aqui, por exemplo, ó.
[04:50 - 04:51] Vamos supor, se é um grau...
[04:51 - 04:53] Você que chegou no grau...
[04:54 - 04:55] É...
[04:56 - 05:00] No grau zero.
[05:03 - 05:05] Então, o que acontece?
[05:05 - 05:10] Se o Vinicius tem grau, o Maltico vai preencher o grau do Vinicius.
[05:10 - 05:14] Se o Vinicius não tem grau, o Maltico vai pôr o zero no lugar ali, ó.
[05:15 - 05:18] Então, é uma maneira que você tem que tratar campos que estão vazios, né?
[05:19 - 05:22] É lógico que você vai colocar uma informação ali que faça sentido, né?
[05:22 - 05:23] Assim, de...
[05:23 - 05:25] É...
[05:25 - 05:25] Por exemplo, se eu...
[05:25 - 05:28] Ah, eu vou começar o meu e-mail aqui, por exemplo, ó.
[05:29 - 05:29] Olá.
[05:31 - 05:32] Não, olha lá.
[05:32 - 05:32] Olá.
[05:34 - 05:36] Vou pegar o token aqui.
[05:37 - 05:39] Contact Field.
[05:41 - 05:43] Igual First Name.
[05:44 - 05:46] E eu não tenho o nome do contato.
[05:47 - 05:47] Né?
[05:47 - 05:48] E eu vou fazer o quê?
[05:48 - 05:50] Eu vou chamar ele de Malticiano.
[05:51 - 05:51] Né?
[05:51 - 05:53] Que é o nome horrível que o Maltico dá pra quem...
[05:53 - 05:54] Dava, né?
[05:54 - 05:57] Pra quem trabalhava com...
[05:57 - 06:00] Quem era uma pessoa que participava da comunidade Maltic, né?
[06:01 - 06:04] Então, se eu tiver o nome do Vinicius, ele vai colocar...
[06:04 - 06:05] Olá, Vinicius.
[06:06 - 06:08] Agora, vamos supor que chegou ali o Tiago...
[06:08 - 06:10] E eu não tenho salvo lá o nome do Tiago.
[06:10 - 06:12] Na hora de mandar o e-mail pra ele, vai...
[06:12 - 06:12] Vai ficar...
[06:12 - 06:13] Olá, Malticiano.
[06:14 - 06:14] Né?
[06:14 - 06:15] Ficou uma coisa...
[06:15 - 06:17] Misturou Maltic com Marciano.
[06:17 - 06:18] Ficou estranho, caramba.
[06:18 - 06:20] Ô, Luiz, me tira uma dúvida.
[06:20 - 06:20] Hum?
[06:21 - 06:29] Por exemplo, se eu não tiver esse Contact Field, por exemplo, se for vazio, tem uma condicional,
[06:29 - 06:30] tipo algo...
[06:30 - 06:30] Tipo um if...
[06:30 - 06:36] Se não tiver outra frase, em vez de você chegou no grau, já que não tem aquilo, por
[06:36 - 06:39] exemplo, deixaria vazio, ou você não tem...
[06:39 - 06:40] Existe esse if?
[06:41 - 06:41] É.
[06:43 - 06:49] Antigamente, eu podia instalar um plugin que ele adicionava mais condições pra gente
[06:49 - 06:52] no Twig, que é o cara que renderiza isso aqui, sabe?
[06:53 - 06:58] Mas no Maltic 4, no Maltic 3 pra frente, eles cortaram isso daí.
[06:58 - 07:00] Não tem mais como fazer essas condições.
[07:00 - 07:04] Eu posso montar no template, não tem a nível do Maltic, entendeu?
[07:06 - 07:06] Ah, entendi.
[07:06 - 07:08] Mas eu posso montar no template.
[07:08 - 07:13] No template, ele processa no back-end daí, de uma outra maneira que não é esse do corpo
[07:13 - 07:14] do e-mail, né?
[07:14 - 07:16] Então no template dá, mas é...
[07:16 - 07:17] Faltou, né?
[07:17 - 07:19] Faltou ter essas condicionais aí, né?
[07:19 - 07:19] Fazer...
[07:19 - 07:22] Você diz, em vez de fazer só um...
[07:22 - 07:23] Esse daqui, né?
[07:23 - 07:24] Fazer um if lá em cima, né?
[07:25 - 07:25] Exatamente.
[07:26 - 07:31] Porque aí a gente tem a opção de adicionar, caso não tenha dentro do field lá um valor,
[07:31 - 07:31] né?
[07:31 - 07:35] Mas, por exemplo, se eu não quiser colocar a frase inteira, né?
[07:35 - 07:36] Sabe?
[07:37 - 07:37] Deixa eu...
[07:37 - 07:39] Deixa eu colocar você aqui, ó.
[07:39 - 07:41] Ô Luiz, posso fazer um comentário aqui?
[07:41 - 07:42] Pode falar.
[07:42 - 07:43] Com a vontade.
[07:43 - 07:44] Legal.
[07:44 - 07:48] Eu tenho utilizado bastante o que você acabou de colocar aí, conteúdo dinâmico, cara.
[07:48 - 07:51] Que aí, por exemplo, eu fiz...
[07:51 - 07:55] Ah, até ajudei um amigo meu com um infoproduto, e de acordo com a dor do lead, ao invés
[07:55 - 07:57] da gente criar vários e-mails, o que eu fazia?
[07:58 - 08:01] Só aquele bloquinho eu colocava, olha, se você quer vender mais...
[08:01 - 08:04] E aí a cópia ali, enfim.
[08:04 - 08:06] Então aí a gente fazia com os conteúdos dinâmicos.
[08:06 - 08:09] Cara, funciona muito bem, eu achei bem legal mesmo.
[08:09 - 08:11] Aqui o...
[08:11 - 08:12] Legal, legal, interessante.
[08:13 - 08:17] Aqui, Tiago, aqui nesse corpo, ó, eu não tenho como fazer esse if, entendeu?
[08:18 - 08:20] O Mafia eu vou ter esse cara aqui, né?
[08:20 - 08:24] De ele poder fazer esse pipezinho pro campo vazio.
[08:24 - 08:26] Mas eu tenho esse componente aqui, ó.
[08:26 - 08:28] Eu tô com um componente texto, né?
[08:28 - 08:28] Tá vendo aqui, ó?
[08:28 - 08:31] Que é esse componente texto padrão aqui do Maltic.
[08:31 - 08:34] E eu tenho esse cara aqui de baixo, ó, que é o conteúdo dinâmico, tá vendo?
[08:35 - 08:39] O conteúdo dinâmico, ó, eu arrasto ele, ele vai criar um novo bloquinho de texto pra mim.
[08:40 - 08:44] Aqui, ó, ele tá perguntando o padrão, conteúdo padrão.
[08:45 - 08:48] Então imagina que eu vou criar um conteúdo padrão aqui que vai escrever teste, certo?
[08:49 - 08:50] Meu conteúdo padrão vai escrever teste.
[08:51 - 08:53] Eu ponho no novo aqui, ó.
[08:54 - 08:56] O Maltic deixa eu escrever mais alguma coisa.
[08:56 - 09:06] Então, obrigado por ser aluno da Universidade Maltic.
[09:07 - 09:09] Aí, ele permite que eu faça um filtro aqui, ó.
[09:10 - 09:12] Eu posso pegar um campo do contato.
[09:12 - 09:15] Imagina que você tem um campo aqui, um campo boleano, que seja, sabe?
[09:15 - 09:16] Um campo sim ou não.
[09:17 - 09:20] Então, vamos supor assim, é...
[09:20 - 09:21] Vamos pegar o...
[09:21 - 09:21] Aqui, ó.
[09:21 - 09:23] Vamos supor que seja um campo boleano simples.
[09:23 - 09:25] Acho que não tem nenhum campo boleano simples aqui.
[09:26 - 09:27] Vou mostrar pra vocês.
[09:27 - 09:28] Só tem campo...
[09:28 - 09:29] É, não vou ter.
[09:30 - 09:31] Imagina que seja um campo boleano.
[09:31 - 09:33] Se for igual a true, por exemplo, aqui, ó.
[09:34 - 09:36] Ele vai mostrar...
[09:36 - 09:38] Ele vai mostrar essa variação aqui, ó.
[09:38 - 09:39] A variação 1.
[09:40 - 09:40] Certo?
[09:40 - 09:41] Se o campo for true.
[09:43 - 09:44] Aí, eu posso vir aqui, ó.
[09:44 - 09:45] E criar mais uma variação.
[09:45 - 09:46] Se o campo for falso.
[09:47 - 09:48] Ah, perfeito.
[09:48 - 09:55] Isso aí resolve, então, essa questão do valor que eu gostaria que fosse diferente, no caso.
[09:55 - 09:55] Isso.
[09:55 - 09:56] Muito legal.
[09:56 - 09:56] Legal.
[09:56 - 09:58] Você não tem dentro do bloquinho, né?
[09:58 - 10:01] Mas tem um outro bloco inteiro que daí faz isso pra você.
[10:01 - 10:02] Entendi.
[10:02 - 10:02] Perfeito.
[10:03 - 10:04] Imagina que no caso da pontuação mesmo, né?
[10:05 - 10:07] Então, se o cara tiver um ponto, ele vai escrever isso daqui.
[10:08 - 10:10] Se o cara tiver 10 pontos...
[10:10 - 10:11] Vamos pegar o ponto de novo aqui, ó.
[10:12 - 10:13] Olha lá.
[10:13 - 10:14] Maior...
[10:14 - 10:21] Se ele for maior ou igual a 10 pontos, o Maltic vai renderizar essa variação 2 aqui.
[10:21 - 10:26] Agora, se ele não é nem maior que 10 e nem igual a 1, o Maltic vai mostrar o padrão pra ele.
[10:27 - 10:27] Entendeu?
[10:27 - 10:31] Que você pode, inclusive, deixar o padrão vazio pra não mostrar nada no lugar daí, né?
[10:32 - 10:32] Perfeito.
[10:32 - 10:35] Não, isso aí já resolve a minha dor, cara.
[10:35 - 10:35] Maravilha.
[10:36 - 10:37] E assim, a customização, né?
[10:37 - 10:39] Que nem o Vinícius falou, né?
[10:39 - 10:42] Assim, a customização que é infinita pra você, entendeu?
[10:43 - 10:47] Por exemplo, o cara, ele não é meu aluno, é o padrão, por exemplo.
[10:48 - 10:50] Agora, ele é aluno, mas ele é aluno do quê?
[10:50 - 10:51] Ele é aluno do Maltic?
[10:51 - 10:52] Eu posso pôr um testinho pra ele.
[10:52 - 10:56] Olha, pra incrementar o curso do Maltic, não sei o quê, não sei o quê, não sei o quê.
[10:56 - 10:58] O cara é aluno do curso do N2N?
[10:59 - 11:03] Olha, pra você que é aluno do curso do N2N, eu estou disponibilizando o curso do Maltic.
[11:04 - 11:08] Se o cara for aluno do Maltic, olha, pra você que é aluno do Maltic, eu estou disponibilizando o curso do N2N.
[11:08 - 11:11] Mas ele fica, a minha copy fica no padrão ainda, entendeu?
[11:14 - 11:15] Isso aqui é muito louco.
[11:15 - 11:17] Entendi, Luiz, perfeito, perfeito.
[11:18 - 11:18] Então, tem, né?
[11:18 - 11:19] Tem essa questão.
[11:19 - 11:23] Além de você ter a tag, pessoal, então, aqui, ó, a tagzinha, né?
[11:23 - 11:29] Aqui, pessoal, qualquer campo do Maltic que você tem aqui, você vai poder exibir aqui, tá?
[11:31 - 11:33] Nesse campo aqui, tá bom?
[11:33 - 11:34] Nesse formato, né?
[11:34 - 11:37] Contact Field igual o nome do campo, né?
[11:37 - 11:43] Caso esse campo aceite um valor vazio, você pode pôr um pipe e pôr um valor padrão pra ele.
[11:44 - 11:45] Beleza aqui, pessoal?
[11:47 - 11:51] É, uma outra coisa que é importante também, e aqui no grau, né?
[11:51 - 11:52] É importante a gente mostrar.
[11:53 - 11:54] Cadê aqui, ó?
[11:57 - 11:58] Não, no grau, não.
[11:58 - 12:00] Pegar um campo data, né?
[12:00 - 12:07] O campo data, pessoal, ele vai sair no formato que está configurado lá no formato americano, né?
[12:07 - 12:12] Por mais que você coloque o seu Maltic pra exibir data no formato brasileiro aqui, por exemplo,
[12:12 - 12:15] na hora de sair, ele vai sair no americano, tá bom?
[12:15 - 12:18] Tem alguns plugins que permitem que você customize isso.
[12:19 - 12:22] Mas aí cai naquela, né, de...
[12:22 - 12:25] Eu não gosto muito de plugin em áreas muito críticas.
[12:25 - 12:28] Vamos supor, enviar um e-mail é uma área crítica, né?
[12:29 - 12:34] Porque se der um pau no plugin, o meu Maltic perde totalmente a existência dele, entendeu?
[12:34 - 12:37] Então, assim, é uma coisa que eu digo pra vocês é o seguinte.
[12:38 - 12:41] Evitar o máximo possível de customizar nesse sentido, assim, sabe?
[12:41 - 12:44] De, ah, será que é importante mesmo o formato da data, entendeu?
[12:45 - 12:50] Colocar em risco, né, a operação inteira do Maltic só por causa de um formato de data.
[12:51 - 12:53] Então, assim, é...
[12:53 - 12:55] Ficar um pouco atento aí, tá bom, pessoal?
[12:55 - 12:56] Nessa questão aqui.
[12:56 - 13:00] Então, campo numérico, campo texto, qualquer tipo de campo funciona normalzinho.
[13:01 - 13:04] Mas se você for com um campo data, lembra que vai ter isso daí.
[13:05 - 13:09] Ô, Luiz, daí, o que que eu faço aqui, cara?
[13:09 - 13:12] Eu utilizo um conversor que eu fiz.
[13:12 - 13:14] Depois eu disponibilizo, se vocês quiserem.
[13:15 - 13:20] Que ele transforma o Markdown num template já padrãozinho que eu mando pras minhas coisas aqui.
[13:21 - 13:24] Que daí eu não preciso ficar interagindo muito com o editor de...
[13:24 - 13:26] Com o editor aí do Maltic.
[13:26 - 13:33] Então, ele gera o HTML, eu abro ele em modo código, colo lá e tô convivendo bem, muito bem com isso daí.
[13:34 - 13:38] Existe alguma marcação, algum token em que eu posso fazer conteúdo dinâmico
[13:38 - 13:45] sem precisar arrastar aquele quadradinho que você acabou de arrastar ali?
[13:45 - 13:47] É, o do e-mail não.
[13:47 - 13:48] O do e-mail é só ali mesmo.
[13:49 - 13:51] O modo do e-mail funciona.
[13:52 - 13:57] O que tem de conteúdo dinâmico e que tá meio bugado...
[13:57 - 14:00] Funciona mais ou menos, mas tá meio bugado é o conteúdo dinâmico da web, né?
[14:01 - 14:02] Você vai ver aqui, ó, esse conteúdo dinâmico aqui.
[14:03 - 14:08] Mas o do e-mail é só no editor ali mesmo que ele vai funcionar.
[14:08 - 14:11] Eu não consigo fazer como se fosse um if naquele...
[14:11 - 14:12] Igual aquelas...
[14:12 - 14:16] Aqueles sistemas de template que eu tenho de PHP, outras linguagens.
[14:16 - 14:18] Eu coloco um if, isso aí eu não consigo ainda, né?
[14:18 - 14:19] Como eu tenho com eles, né?
[14:19 - 14:23] Antigamente tinha um plugin que o Maltic usava o Twig pra poder fazer o template dele.
[14:24 - 14:28] Aí como saiu fora o Twig, aí ele não faz mais, entendeu?
[14:29 - 14:30] Não tem mais essa...
[14:30 - 14:30] Tá bom, obrigado.
[14:31 - 14:33] Aí, pessoal, é...
[14:33 - 14:39] Aqui também é importante mostrar um truque que o pessoal que monta e-mail faz muito, e eu gosto pra caramba.
[14:39 - 14:43] O Maltic 4, ele permitiu que você crie um campo testear...
[14:43 - 14:45] A gente chegou a ver esse campo lá na aula de criação de campo, né?
[14:46 - 14:48] Eu falei disso também, mas é bom reforçar aqui, ó.
[14:48 - 14:52] Um campo área de texto, eu poderia marcar essa opção aqui, ó.
[14:52 - 14:54] Permitir HTML, tá vendo?
[14:55 - 15:05] Se você criar um campo de texto e você permitir o HTML nele, por API ou alguma integração que você fizer, você já pode salvar, deixar pronto ali um snippzinho de texto.
[15:07 - 15:14] Então, vamos supor que você quer salvar ali um HTML padrão pra esse contato aqui.
[15:14 - 15:19] Então, toda vez que o Maltic mandar um e-mail pra esse cara, você quer colocar esse HTML ali embaixo.
[15:20 - 15:23] Você quer injetar já esse código no e-mail.
[15:23 - 15:26] Então, vai funcionar da mesma maneira que um campo comum aqui, né?
[15:26 - 15:32] Só que ao invés dele exibir aqui só o nome do Luiz, ele vai exibir um HTML inteiro aqui dentro.
[15:32 - 15:35] Então, você pode montar um trecho inteiro do e-mail ali.
[15:36 - 15:39] E isso aí também permite uma customização maior.
[15:39 - 15:41] Não digo nem uma customização, né?
[15:41 - 15:43] Assim, uma padronização do seu e-mail.
[15:44 - 15:49] Pra você poder injetar snippets específicos de e-mail.
[15:49 - 15:55] Imagina só, por exemplo, que o Vinícius, quem atende o Vinícius é a Sara, por exemplo.
[15:56 - 15:58] O Maltic tem como fazer isso, daqui a pouco eu vou explicar pra vocês.
[15:58 - 16:00] Mas imagina que é a Sara que atende o Vinícius.
[16:01 - 16:11] Eu posso criar um campo customizado chamado assinatura do consultor.
[16:12 - 16:17] Então, é um campo do tipo testiário, chamado assinatura do consultor, que permite HTML, né?
[16:18 - 16:23] Através da API, por exemplo, através de alguma integração, eu vou pegar lá a assinatura do e-mail da Sara,
[16:23 - 16:28] que é uma assinatura HTML, e-mail, então o nome dela, o telefone dela, igualzinha do e-mail dela.
[16:29 - 16:31] E eu vou imputar isso aqui no Vinícius.
[16:32 - 16:36] E aí, todo e-mail que eu fizer, eu vou vir aqui no finalzinho do e-mail aqui, por exemplo,
[16:36 - 16:41] e eu vou colocar o contact field, opa, não abri a chave ali,
[16:42 - 16:45] igual assinatura do consultor.
[16:45 - 16:47] Então, o Maltic vai fazer o quê?
[16:47 - 16:52] Ele vai escrever o e-mail, e no finalzinho vai colocar a assinatura, igualzinha a assinatura da Sara,
[16:53 - 16:55] porque eu injetei ela especificamente no Vinícius.
[16:56 - 17:02] Então, pode ser que, no caso do Tiago, ele não tenha nenhum consultor, por exemplo.
[17:03 - 17:07] Então, pode ser que o Tiago, para ele, não venha assinatura, o campo está vazio,
[17:08 - 17:11] eu não pus a barrinha lá, então eu quero que não apareça nada nesse trecho do e-mail,
[17:11 - 17:12] fique vazio mesmo, né?
[17:13 - 17:15] Mas como o Vinícius preencheu o campo do Vinícius,
[17:15 - 17:22] ele vai receber essa assinatura como se fosse a Sara mandando o e-mail para ele, entendeu?
[17:23 - 17:27] Então, tem muita gente, pessoal, que faz assim, um dos cases que eu achei mais legal
[17:27 - 17:32] aqui nisso daqui, é para poder fazer recomendação de produto.
[17:33 - 17:37] Então, o cara tinha um botzinho lá do Enanto N, nem era Enanto N, eu acho,
[17:37 - 17:41] acho que ele usava o make, antes e depois, ele usava o integromate, né?
[17:41 - 17:43] Antes que era o integromate, depois ele veio para o Enanto N,
[17:44 - 17:50] que pegava lá a recomendação do Vinícius, pegava aquele HTML e salvava no contato, né?
[17:51 - 17:53] Então, toda vez que ele mandava um e-mail para o Vinícius,
[17:53 - 17:55] ele mandava aquela mesma recomendação dele, né?
[17:55 - 18:00] Então, estava, vamos dizer, estava pré-definido a recomendação ali do Vinícius.
[18:00 - 18:04] Então, todo e-mail que saia para o Vinícius e ia aquele trechinho de recomendação de produto para ele.
[18:04 - 18:08] Então, é uma maneira que você tem aí de dar um bypass no mount, né?
[18:08 - 18:10] O mount não tem isso aí, infelizmente, né?
[18:10 - 18:13] De você buscar uma informação, fazer esse tipo de racionamento,
[18:13 - 18:17] mas eu posso já deixar meio pré-salvo ali no banco de dados.
[18:19 - 18:20] Beleza?
[18:20 - 18:25] Aqui, pessoal, essa parte aqui de você poder criar um campo e inserir o HTML nele,
[18:26 - 18:29] isso aqui é importante também, porque isso aí ajuda muito a estratégia, né?
[18:30 - 18:33] Assim, esse grau de customização, né?
[18:34 - 18:40] Imagina, por exemplo, que eu quero customizar, não é customizar, né?
[18:40 - 18:43] Eu quero padronizar trechos específicos do e-mail.
[18:43 - 18:48] Essa aqui é praticamente a única alternativa que você tem para fazer isso no mount, né?
[18:48 - 18:52] Ou você faz por conteúdo dinâmico, ou você faz por aqui, né?
[18:52 - 18:54] Por aqui você pode ir em um grau ainda maior, né?
[18:55 - 18:57] Cada contato pode ter o seu.
[18:57 - 18:59] No conteúdo dinâmico aqui, ó, que a gente montou,
[19:00 - 19:04] eu vou filtrar aqui, né, alguma informação do contato.
[19:04 - 19:07] Se ele entrar em alguma variação que eu defini aqui,
[19:07 - 19:09] ele vai preencher o e-mail, né?
[19:09 - 19:14] Esse parágrafo aqui, ele vai ser exibido aonde está esse conteúdo dinâmico aqui.
[19:14 - 19:18] Se eu não preenchi nada, se eu não faço parte de nenhuma variação aqui,
[19:19 - 19:20] ele vai me exibir o padrão.
[19:22 - 19:23] Alguma dúvida aqui?
[19:23 - 19:24] A Rose, o Thiago?
[19:26 - 19:30] É, essa parte aí, fecha um pouquinho aí essa tela.
[19:31 - 19:34] Não, aquela, lá no campo, onde você colocou.
[19:34 - 19:37] No meu não aparece esse negócio aí, permitir HTML, não.
[19:37 - 19:39] Isso, é só no mount 4.
[19:40 - 19:43] Ah, o meu está no 4, mas é 4.2.2.
[19:46 - 19:47] No campo área de texto não aparece?
[19:49 - 19:50] É o último campo aqui, ó.
[19:52 - 19:53] Texte área.
[19:54 - 19:55] Peraí, peraí.
[19:56 - 19:57] Área de texto?
[19:57 - 19:58] Isso.
[20:03 - 20:04] Ah, apareceu.
[20:05 - 20:06] É o campo área de texto.
[20:06 - 20:08] Tá aí no, antes.
[20:08 - 20:08] Ah, entendi.
[20:10 - 20:14] O Felipe perguntou se você pode usar o token e o pipe no campo assunto.
[20:14 - 20:15] Nunca testei, Felipe.
[20:16 - 20:18] Se você puder depois fazer o teste para poder...
[20:18 - 20:19] Joga no grupo lá, se deu certo.
[20:19 - 20:20] Seria legal também, né?
[20:20 - 20:20] Você pode organizar o...
[20:20 - 20:21] Vou fazer esse teste agora.
[20:22 - 20:23] Dá para usar o token lá, né?
[20:23 - 20:24] Porque eu acabei de disparar um...
[20:24 - 20:28] Sim, eu acabei de disparar o first name lá numa lista de 8 mil e-mails.
[20:28 - 20:32] Daí pode ter alguém que não tem o nome cadastrado lá.
[20:32 - 20:33] Daí eu vou testar isso agora.
[20:34 - 20:35] Daí fica...
[20:35 - 20:36] Aí você põe lá um...
[20:36 - 20:37] Você não põe mal, Tiziano, né?
[20:38 - 20:39] Puta, eu tenho uma raiva disso aí.
[20:40 - 20:42] O Dico eu pude parar de usar.
[20:42 - 20:44] É, o Dico eu pude parar de usar isso, cara.
[20:44 - 20:45] Eu erguei uma opção.
[20:45 - 20:46] Eu falei, obrigado, Deus.
[20:46 - 20:47] Passava vergonha, cara.
[20:47 - 20:49] De ter que mandar e-mail mal, Tiziano, para os outros.
[20:50 - 20:52] No Meetup lá também, né?
[20:52 - 20:53] Tinha lá o...
[20:53 - 20:54] O Maltzian.
[20:56 - 20:57] A Débora está aí?
[20:57 - 20:58] Ô, Débora, ainda usa...
[20:58 - 20:59] Ainda usa Maltzian?
[20:59 - 21:00] Em algum lugar no Maltzki?
[21:01 - 21:02] Ou eles...
[21:02 - 21:02] Ou...
[21:02 - 21:04] Quero na real lá e pararam com isso aí.
[21:05 - 21:07] Bah, confesso que eu não sei isso daí, cara.
[21:09 - 21:10] Era o nome que eles tinham, né?
[21:10 - 21:11] Quando mandava e-mail.
[21:12 - 21:13] A gente fala...
[21:13 - 21:16] Fala no chat, mas nas comunicações oficiais eu não lembro.
[21:16 - 21:18] Ainda fala o Maltzian ainda?
[21:20 - 21:22] Mas é um...
[21:22 - 21:23] Cada termo, né?
[21:23 - 21:24] Como é que seria o Maltzian, né?
[21:24 - 21:26] Seria o...
[21:26 - 21:27] Integrator...
[21:27 - 21:29] Integration, né?
[21:29 - 21:30] Uma coisa...
[21:30 - 21:32] Mas aqui, pessoal, ó.
[21:32 - 21:34] Então, ficou fixado para vocês, né?
[21:34 - 21:36] Se eu tiver o campo, o valor no campo, ele exibe.
[21:36 - 21:38] Se eu não tiver o valor no campo, eu não exibo.
[21:38 - 21:42] Num caso, onde eu não quero mostrar mesmo, vamos supor, assim, ó.
[21:42 - 21:43] Pra mim, tudo bem.
[21:44 - 21:45] O campo ficar vazio.
[21:45 - 21:48] O meu e-mail não vai ficar parecendo que faltou alguma coisa.
[21:49 - 21:51] Que nem o caso do assunto do Felipe, né, Felipe?
[21:51 - 21:51] Vamos supor.
[21:51 - 21:52] Olá?
[21:53 - 21:53] Tudo bem?
[21:54 - 21:54] Beleza.
[21:54 - 21:55] Dá pra enganar, né?
[21:55 - 21:57] Assim, a vírgula vai ficar um pouquinho mais pra frente, sim.
[21:57 - 21:58] Mas dá pra enganar.
[21:59 - 22:00] Mas às vezes fica feio, né?
[22:00 - 22:01] Aqui no caso aqui do grau, por exemplo.
[22:02 - 22:05] Você que chegou no grau e vazio...
[22:05 - 22:06] Que grau que é isso, né?
[22:06 - 22:07] Assim, o cara vai achar...
[22:07 - 22:09] Chegou no grau de tomar uma, né?
[22:09 - 22:10] Fica...
[22:10 - 22:11] Mas não é, né?
[22:11 - 22:12] Que eu tô mostrando aqui, né?
[22:12 - 22:14] Eu quero mostrar uma informação pra ele, né?
[22:15 - 22:18] E você que chegou no nível...
[22:18 - 22:18] Que nível, né?
[22:19 - 22:20] Assim, no nível 1, nível 2, né?
[22:21 - 22:23] O Érico Rocha tá usando esse campo de faixa, né?
[22:23 - 22:25] Eu tava vendo esses dias...
[22:25 - 22:28] Eu comentei...
[22:28 - 22:31] Eu citei o nome Érico Rocha na sala da minha casa.
[22:31 - 22:34] O meu Android TV ouviu...
[22:34 - 22:36] Do nada, brotou um comercial do Érico Rocha
[22:36 - 22:37] faixa preta no YouTube.
[22:37 - 22:38] Falei, caramba, bicho.
[22:38 - 22:40] O negócio tá ficando legal mesmo, né?
[22:40 - 22:42] Assim, não tá num nível que você não acredita.
[22:43 - 22:46] Um outro que eu recomendo que vocês façam o teste...
[22:46 - 22:48] Abre o aplicativo do Mercado Livre...
[22:48 - 22:49] E fala alguma coisa.
[22:50 - 22:51] É questão de segundos.
[22:52 - 22:54] Vai notificar pra você aquilo que você acabou de falar.
[22:57 - 22:59] Mas assim, no caso ali do Érico Rocha, né?
[22:59 - 23:01] O cara que tem lá o grau faixa branca...
[23:01 - 23:04] Faixa amarela, faixa ponta verde...
[23:04 - 23:05] Agora, o cara que não tem faixa nenhuma...
[23:05 - 23:07] Ele podia mostrar aqui, né?
[23:07 - 23:11] A faixa iniciante ou o padrão ser branco mesmo, né?
[23:12 - 23:15] Por isso, pessoal, que na aula de criação de campo aqui...
[23:15 - 23:19] Eu comentei com vocês que dependendo do que vocês forem fazer...
[23:19 - 23:22] É interessante pôr um valor padrão no campo, né?
[23:22 - 23:25] Principalmente se for um campo que você vai usar no corpo do e-mail.
[23:26 - 23:29] Nem todos os campos que eu crio, eu coloco aqui no corpo do e-mail.
[23:29 - 23:30] Não precisa, né?
[23:30 - 23:31] Geralmente não precisa.
[23:32 - 23:33] É dinâmica, de novo, né?
[23:33 - 23:35] Aquela mesma coisa que eu falo toda aula.
[23:35 - 23:36] Não é porque tem que eu vou usar, né?
[23:37 - 23:38] Mas é uma questão dinâmica, sim.
[23:39 - 23:40] Mas às vezes...
[23:40 - 23:42] Ah, Luiz, eu nunca vou colocar grau no corpo do e-mail.
[23:42 - 23:43] Então, beleza.
[23:43 - 23:44] Não tem problema.
[23:44 - 23:46] Mas quando eu for pensar num campo...
[23:47 - 23:48] Verifica, assim, ó...
[23:48 - 23:52] Existe a possibilidade de eu escrever esse valor no corpo do e-mail?
[23:53 - 23:53] Existe.
[23:53 - 23:56] Então, eu preferencialmente vou pôr um valor padrão nele.
[23:57 - 23:59] Para que o meu corpo do e-mail não fique faltando coisa, né?
[23:59 - 24:02] E também, pessoal, para você poder organizar o seu banco de dados.
[24:03 - 24:04] A gente conversou, né?
[24:04 - 24:05] Naquela aula do campo boleano.
[24:06 - 24:08] Eu tenho o verdadeiro, o falso e o nulo, né?
[24:08 - 24:09] O nulo não é falso.
[24:09 - 24:12] O nulo que significa que ninguém preencheu nada ainda.
[24:12 - 24:14] Ele pode preencher como verdadeiro ou com falso.
[24:14 - 24:16] Mas o nulo não...
[24:16 - 24:18] Está aí o Felipe, que é o...
[24:18 - 24:20] Trabalha com programação, né?
[24:20 - 24:23] O nulo está ali.
[24:23 - 24:24] Ele é um valor também, né?
[24:25 - 24:27] Eles inventaram uma marca lá para justificar.
[24:27 - 24:31] Fizeram um pipitinho lá e nulo não é nada.
[24:32 - 24:32] Nulo não é nada.
[24:33 - 24:35] E, assim, vamos supor assim, ó...
[24:35 - 24:37] Você é cliente, sim ou não?
[24:38 - 24:40] Então, tem quem é cliente, tem quem não é cliente.
[24:40 - 24:42] O cara que é nulo, ele não respondeu.
[24:43 - 24:44] É diferente, né?
[24:44 - 24:46] Eu não posso nem dizer que sim, nem dizer que não, né?
[24:47 - 24:50] Então, é bom considerar isso aí, tá, gente?
[24:50 - 24:51] Aqui na hora de montar o campo também.
[24:52 - 24:54] E se for um campo mais textual, assim, você vai poder vir aqui
[24:54 - 24:56] e colocar no corpo do texto.
[24:57 - 24:59] Uma pergunta que eu sempre vejo,
[24:59 - 25:01] que eu sempre, assim, nas consultorias,
[25:01 - 25:03] e o pessoal é muito curioso para perguntar as coisas, né?
[25:03 - 25:06] Luiz, tem limite de campos que eu posso colocar?
[25:06 - 25:07] Não tem.
[25:08 - 25:10] Isso aí deixa o e-mail mais lento?
[25:11 - 25:11] Não deixa.
[25:12 - 25:14] Porque o módico não vai carregar cada campo individualmente.
[25:14 - 25:17] Vai carregar o contato e já está carregando uma vez e carrega tudo, né?
[25:17 - 25:23] Então, não tem problema de você utilizar 10 tokens no e-mail.
[25:23 - 25:28] E aí, pessoal, cai naquela também do motivo de você querer colocar um token ali.
[25:30 - 25:34] Não é porque você colocou muito token que o seu e-mail está customizado.
[25:35 - 25:37] Porque, às vezes, o token que você colocou é tão óbvio, vamos dizer assim,
[25:37 - 25:39] que não transfere nada, né?
[25:40 - 25:44] Mas é legal, hoje em dia, você customizar o e-mail.
[25:45 - 25:46] Esse conteúdo dinâmico, né?
[25:46 - 25:48] Que o amigo perguntou ali naquela hora.
[25:49 - 25:50] Isso aqui é muito legal.
[25:50 - 25:52] Então, imagina que eu vou montar um e-mail
[25:52 - 25:54] para divulgar a Universidade Maltic
[25:54 - 25:58] e ali, na hora que eu for falar o preço, né?
[25:58 - 26:00] Eu vou colocar, olha, se você é cliente da PowerTIC,
[26:01 - 26:03] você não precisa pagar o curso, por exemplo, né?
[26:03 - 26:05] Dando um exemplo, assim, de uso.
[26:05 - 26:08] Se o cara já fez algum curso meu,
[26:08 - 26:10] ou se por algum motivo ele já tem...
[26:10 - 26:13] Eu tenho um campo no meu Maltic que é o conteúdo premium.
[26:13 - 26:14] É um boleano.
[26:14 - 26:18] Então, ali, eu tenho aquilo para poder customizar mesmo, né?
[26:18 - 26:19] Para saber quem tem, quem não tem, né?
[26:19 - 26:21] O meu sistema pela API informa o Maltic
[26:21 - 26:24] para nas comunicações eu saber para quem que eu mando, né?
[26:25 - 26:27] E quem é cliente ativo também eu tenho lá.
[26:27 - 26:29] Quem é cliente cancelado também eu tenho lá.
[26:30 - 26:33] E, assim, eu posso...
[26:33 - 26:35] Eu não posso colocar isso no corpo do e-mail,
[26:36 - 26:40] mas eu posso usar isso aqui como um valor de conteúdo dinâmico, né?
[26:40 - 26:42] Então, fica aqui, tá, pessoal?
[26:42 - 26:43] A dica para vocês, tá?
[26:43 - 26:45] Esse conteúdo dinâmico aqui, ó.
[26:45 - 26:47] Ele tem no Maltic sem o Grapes também.
[26:48 - 26:51] Ele tem lá esse comandinho aqui do conteúdo dinâmico, né?
[26:51 - 26:56] Mas é um item essencial, assim, de uso, tá?
[26:56 - 26:58] E eu recomendo muito que vocês façam isso daí, tá bom?
[26:59 - 27:01] Essa parte aqui de conteúdo dinâmico.
[27:02 - 27:07] Uma coisa que eu não sei no Maltic 4, porque até então eu nunca consegui utilizar,
[27:08 - 27:12] e até bom ver com vocês, depois a gente tem um grupo lá para a gente poder fazer mesmo o teste aí,
[27:12 - 27:14] como cada um que usa uma versão do Maltic,
[27:15 - 27:21] salvar uma URL no campo e colocar essa URL dinamicamente aqui no Maltic.
[27:22 - 27:24] Depois que a gente puder fazer esse teste aí, né?
[27:24 - 27:28] Então, vamos supor que eu quero salvar uma URL específica para o Vinícius,
[27:28 - 27:30] uma imagem que é específica do Vinícius, né?
[27:30 - 27:33] Para saber, porque até então o Maltic não deixava fazer isso.
[27:33 - 27:36] Depois que a gente puder fazer o teste, então a gente mesmo faz o teste ali,
[27:37 - 27:41] que é uma questão também legal aí de pegar.
[27:42 - 27:48] Pessoal, alguém tem algum comentário aqui em relação ao envio do e-mail?
[27:48 - 27:50] A construção do corpo do e-mail?
[27:51 - 27:55] A gente vai ter uma aula no módulo só de design de e-mails,
[27:55 - 27:58] onde a gente vai mostrar para vocês como é que é o responsivo,
[27:58 - 28:00] a gente vai usar os editores por aí, né?
[28:01 - 28:06] Hoje é só mesmo, tecnicamente, como que eu construo um e-mail no Maltic, né?
[28:06 - 28:08] Alguém tem alguma dúvida aqui?
[28:08 - 28:09] Eu posso arrastar um botão.
[28:10 - 28:15] Não é lá o botão mais bonito do mundo, mas é um botão, gente.
[28:15 - 28:17] Olhando assim, o cara vai e vê que é um botão.
[28:17 - 28:19] Nossa, olha, é um botão.
[28:19 - 28:20] É ali que eu devo clicar, né?
[28:21 - 28:21] Não esquece.
[28:21 - 28:23] O Felipe deve conhecer esse livro aqui, né, Felipe?
[28:23 - 28:24] Eu sempre falo nas aulas.
[28:25 - 28:25] Esse aqui, ó.
[28:26 - 28:26] Sim, conheço.
[28:26 - 28:29] Esse é o clássico dos clássicos, né?
[28:29 - 28:30] Ali ele fala, né?
[28:30 - 28:31] Assim, olha, gente.
[28:31 - 28:34] Faça com seus botões se pareçam com botões, né?
[28:34 - 28:35] Para a pessoa poder clicar.
[28:37 - 28:40] Outra coisa importante também de falar aqui, pessoal,
[28:40 - 28:42] uma dica que eu dou para vocês.
[28:42 - 28:47] Um dos primeiros artigos que eu criei na Power Tic de Maltic foi sobre imagem.
[28:47 - 28:49] Então, aqui no Grapes, né?
[28:49 - 28:51] Eu posso vir aqui e subir uma imagem, né?
[28:51 - 28:52] Olha, deixa eu vir aqui e pegar uma imagem.
[28:53 - 28:56] Essas imagens aqui já são do Maltic mesmo, né?
[28:56 - 28:57] Só que acontece.
[28:58 - 29:03] Eu, particularmente, recomendo que vocês não enviem imagens para o Maltic.
[29:05 - 29:06] Por um motivo assim.
[29:07 - 29:09] Imagina que o Felipe mandou 8 mil e-mails.
[29:09 - 29:10] Ele comentou aqui.
[29:10 - 29:11] Ele mandou 8 mil e-mails.
[29:12 - 29:16] Vamos supor que o Felipe tem uma taxa de abertura aí de 50%, por exemplo.
[29:17 - 29:20] Então, serão 4 mil aberturas.
[29:21 - 29:25] Cada abertura do Maltic vai fazer uma requisição para o Maltic
[29:25 - 29:29] para poder registrar a abertura dele, certo?
[29:29 - 29:31] Então, lembra do esquema do pixel?
[29:31 - 29:32] Quando você mandar o e-mail aqui,
[29:33 - 29:36] o Maltic vai colocar um pixelzinho, uma imagenzinha transparente aqui.
[29:36 - 29:38] A hora que essa imagem for carregada,
[29:38 - 29:41] ele considera que o e-mail foi aberto, né?
[29:42 - 29:44] Então, é assim que o Maltic funciona.
[29:44 - 29:45] Acho que a maioria funciona desse jeito também.
[29:46 - 29:49] Então, se 4 mil pessoas lerem o e-mail do Felipe,
[29:50 - 29:53] serão 4 mil requisições para o Maltic.
[29:54 - 29:56] O seu servidor, ele tem um limite que ele aguenta, né?
[29:57 - 29:59] A não ser que você configurou um que escale automaticamente,
[30:00 - 30:02] usando lá o Fargate do AWS, enfim.
[30:02 - 30:05] Você montou um negócio que ele se vira sozinho
[30:05 - 30:07] para crescer e para diminuir, por exemplo.
[30:07 - 30:09] Caso contrário, você vai ter um limite.
[30:10 - 30:11] Você vai ter limite.
[30:12 - 30:14] Geralmente, você chega no limite da máquina.
[30:14 - 30:17] Então, vai nessa montão de requisições.
[30:17 - 30:19] Vai usar CPU, vai usar memória.
[30:20 - 30:22] Às vezes, você chega até no limite do próprio software.
[30:22 - 30:25] Ainda mais se você não criou um ambiente escalável, né?
[30:25 - 30:27] Um sistema que se replica.
[30:28 - 30:31] Ele vai chegar no limite ali de requisições.
[30:32 - 30:35] Agora, se eu vier aqui e colocar 3 imagens no meu e-mail,
[30:35 - 30:37] subir lá o logo da empresa aqui em cima,
[30:38 - 30:39] coloquei o logo do Maltic,
[30:40 - 30:41] o logo branco do Maltic,
[30:41 - 30:43] que eu acho que é o logo mais bonito deles, né?
[30:43 - 30:44] Quando é tudo branco assim.
[30:45 - 30:47] Aquela versão dele que é a outra lá,
[30:47 - 30:47] eu não curto muito, não.
[30:48 - 30:48] Essa daqui, ó.
[30:49 - 30:50] Acho que é uma cor meio, sei lá.
[30:51 - 30:52] Essa aqui eu acho mais bonitinha.
[30:52 - 30:53] Então, aqui, ó.
[30:53 - 30:54] Eu vou ter o pixel.
[30:54 - 30:56] Sempre vou ter o pixel.
[30:56 - 30:58] Eu vou ter essa imagem e essa imagem.
[30:59 - 31:01] O meu servidor já está reclamando
[31:01 - 31:04] de registrar as aberturas.
[31:04 - 31:08] Aí eu vou e coloco mais duas requisições no Maltic,
[31:08 - 31:11] porque o Maltic também tem que servir essa imagem aqui.
[31:11 - 31:13] Então, a hora que a pessoa abrir o e-mail,
[31:13 - 31:16] vai carregar o pixel e vai carregar as duas imagens.
[31:17 - 31:19] Então, eu tenho três requisições nesse e-mail aqui.
[31:20 - 31:23] A hora que eu tiver 4 mil pessoas abrindo meus e-mails,
[31:23 - 31:26] e cada uma delas fizerem três requisições,
[31:27 - 31:29] são 12 mil requisições para o Maltic.
[31:29 - 31:31] O seu Maltic está pronto para aguentar isso?
[31:32 - 31:33] Essa que é a questão.
[31:34 - 31:36] Às vezes, pessoal, o Maltic roda normal,
[31:36 - 31:38] num volume mais ou menos ali.
[31:38 - 31:41] Mas caso você tenha uma lista muito engajada,
[31:41 - 31:43] caso você tenha uma lista grande,
[31:43 - 31:46] e que o pessoal interage bastante com você ali,
[31:46 - 31:47] esse aqui é um problemão.
[31:48 - 31:50] Quantas vezes eu não peguei consultoria
[31:50 - 31:51] do cara falar assim,
[31:51 - 31:53] Luiz, caiu muito minha taxa de abertura.
[31:54 - 31:55] Assim, na minha checklist aqui, pessoal,
[31:55 - 31:57] uma das coisas que eu olho
[31:57 - 32:00] é o seu Maltic está processando a informação
[32:00 - 32:00] que está chegando nele,
[32:01 - 32:02] porque às vezes as pessoas estão abrindo.
[32:03 - 32:04] O problema é que o Maltic não está registrando,
[32:04 - 32:07] porque ele não está aguentando registrar.
[32:07 - 32:09] Aí você vai ver, lá tem e-mail grande,
[32:09 - 32:11] imagem grande, tem cinco imagens.
[32:11 - 32:14] Olha, cara, olha como é que está o seu Apache aqui,
[32:14 - 32:16] o seu Nginx está abrindo o bico.
[32:17 - 32:19] Ele está servindo muita coisa.
[32:19 - 32:21] Então, o que eu gosto de fazer, pessoal?
[32:21 - 32:23] Eu, particularmente, gosto de colocar as minhas imagens
[32:23 - 32:24] no meu WordPress.
[32:25 - 32:27] Por que eu gosto de subir a imagem no meu WordPress?
[32:28 - 32:30] Primeiro, porque o WordPress já dá um grau na imagem ali,
[32:31 - 32:32] ele já processa ela,
[32:32 - 32:34] ele já tira Zip,
[32:34 - 32:36] ele tira um monte de coisa da imagem ali
[32:36 - 32:37] para dar uma diminuidinha no tamanho dela.
[32:38 - 32:40] E segundo, porque lá eu tenho um cache do Cloudflare, né?
[32:40 - 32:42] Então, só o fato de estar ali
[32:42 - 32:44] já está passando para essa DNA do Cloudflare.
[32:45 - 32:46] Então, essa imagem aqui,
[32:47 - 32:48] eu terceirizei o problema.
[32:48 - 32:49] Deixa que o meu WordPress,
[32:50 - 32:51] ou o meu Cloudflare, no caso,
[32:52 - 32:53] ele vai servir para mim, né?
[32:54 - 32:56] Uma coisa que eu...
[32:56 - 32:57] que também dá para você fazer,
[32:58 - 33:00] e aí depende da sua estratégia,
[33:00 - 33:02] é você hospedar as imagens
[33:02 - 33:03] numa nuvenzinha estática,
[33:03 - 33:04] um AWS,
[33:05 - 33:05] um S3,
[33:06 - 33:08] algum sistema que você pode hospedar a imagem
[33:08 - 33:09] estaticamente.
[33:10 - 33:11] Por que eu falo para vocês isso daí?
[33:12 - 33:16] Eu sempre gostei de seguir a Apple, né?
[33:16 - 33:17] Sempre gostei de seguir coisas da Apple.
[33:18 - 33:22] Eu já tive a minha fase do Apple Guy, né?
[33:22 - 33:23] Tudo era da maçã.
[33:24 - 33:26] Hoje eu me libertei disso daí,
[33:26 - 33:28] hoje eu estou usando Android e Windows, né?
[33:28 - 33:29] Eu fui para o outro lado da rua.
[33:31 - 33:32] E assim, nessa...
[33:32 - 33:33] É interessante porque
[33:33 - 33:36] se eu olhar uns e-mails da Apple lá atrás,
[33:36 - 33:37] naquela época bonita, né?
[33:37 - 33:39] Que era aquela interface Aqua, né?
[33:40 - 33:42] Vocês vão lembrar dessa interface Aqua aí?
[33:42 - 33:44] Era um azulzinho meio água,
[33:44 - 33:45] um fundinho meio cinza.
[33:46 - 33:49] Se você abrir um e-mail de 2007 da Apple,
[33:50 - 33:51] eu lembro que eu comprei um iPod,
[33:51 - 33:52] lembra aquele iPod Nano?
[33:52 - 33:53] 2007, mais ou menos,
[33:53 - 33:55] que tinha um...
[33:55 - 33:57] O e-mail do iPod Nano,
[33:57 - 33:58] ele ainda carrega as imagens tudo.
[33:59 - 34:01] Aí eu fui investigar, né?
[34:01 - 34:02] Falei, mas como assim, né?
[34:02 - 34:04] Porque você pega o e-mail do ano passado americano,
[34:04 - 34:05] já não carrega mais nada.
[34:05 - 34:06] Não carrega mais nada mesmo.
[34:07 - 34:09] Você desmonta inteiro o e-mail dos caras, né?
[34:09 - 34:10] Aí eu fui olhar.
[34:11 - 34:12] Estava na CDN deles.
[34:13 - 34:16] Então assim, é um pequeno cuidado que você tem com a marca,
[34:16 - 34:19] ainda mais quem pensa em montar mesmo uma marca
[34:19 - 34:22] que vai durar da pessoa daqui a seis meses.
[34:23 - 34:25] Se ela achar um e-mail lá e ela abrir aquele e-mail,
[34:26 - 34:27] aquele e-mail não vai se quebrar todo.
[34:27 - 34:28] Vai sumir o banner,
[34:29 - 34:30] subir o rodapé,
[34:30 - 34:31] vai sumir umas partezinhas dele, entendeu?
[34:32 - 34:32] Então assim,
[34:33 - 34:38] do mesmo modo que a gente monta um site,
[34:38 - 34:40] a gente pensa na CDN,
[34:40 - 34:43] como maneira de você poder otimizar,
[34:43 - 34:45] entregar mais também, né?
[34:45 - 34:46] De você deixar a informação estática lá.
[34:47 - 34:49] Então, ah, mudei a plataforma, mudei tudo.
[34:49 - 34:51] A imagem, meu amigo, está na mesma URL.
[34:51 - 34:52] Não é assim?
[34:53 - 34:54] Do mesmo modo que eu faço isso daí,
[34:55 - 34:57] eu gosto de trazer isso para o mundo do e-mail também.
[34:58 - 35:00] Então é uma dica que eu dou para vocês, né?
[35:00 - 35:01] Assim, ainda mais para quem,
[35:02 - 35:03] não sei o caso de vocês aqui,
[35:03 - 35:05] para quem trabalha pegando cliente
[35:05 - 35:06] e trabalha por projeto.
[35:07 - 35:08] Então, ah, o Vinicius contratou eu
[35:08 - 35:10] para fazer um projeto para ele.
[35:10 - 35:11] Então eu vou ficar três meses trabalhando com o Vinicius.
[35:12 - 35:13] No terceiro mês eu paro,
[35:13 - 35:15] não vou mais mexer.
[35:15 - 35:17] O Vinicius quer que aquilo ali fique funcionando.
[35:18 - 35:20] Não depende do Luiz, né?
[35:20 - 35:22] Aí ele vai ver que o Luiz colocou as imagens
[35:22 - 35:26] num outro lugar que ele não tem acesso, por exemplo.
[35:27 - 35:29] Aí ele quer editar o e-mail, não consegue.
[35:29 - 35:30] Quer trocar a imagem, não consegue.
[35:31 - 35:35] Então, pessoal, é muito bom você ser uma pessoa organizada nesse sentido,
[35:36 - 35:39] ainda mais quando você vai trabalhar aqui construindo e-mail
[35:39 - 35:42] e principalmente se você vai trabalhar com um terceiro, né?
[35:42 - 35:44] Se você vai trabalhar com uma outra pessoa,
[35:44 - 35:46] aí você tem que ser bom do padrão mesmo.
[35:46 - 35:47] Você tem que entregar as coisas certinhas.
[35:48 - 35:50] Você vai pôr até lá nos entregáveis.
[35:50 - 35:53] Olha, coloquei as imagens numa CDN
[35:53 - 35:55] para otimizar a entrega dos e-mails, né?
[35:56 - 35:58] Aliviar, tecnicamente a gente alivia o Maltic
[35:58 - 36:03] e comercialmente você faz uma coisa que é legal também para a pessoa, né?
[36:03 - 36:05] Então você ganha dos dois lados aí, né?
[36:06 - 36:07] E pode parecer bobeiro, tá, gente?
[36:07 - 36:11] Mas eu já peguei muito consultoria de taxa de abertura.
[36:12 - 36:13] O diagnóstico é esse.
[36:13 - 36:14] Minhas taxas de abertura caíram.
[36:15 - 36:17] Você vai ver, o cara está mandando mais e-mails.
[36:18 - 36:19] Então não foi porque ele mandou mais e-mails,
[36:19 - 36:22] foi porque o Maltic dele não estava registrando.
[36:22 - 36:26] Pode ser tabela quebrada, pode ser problema de cache,
[36:26 - 36:28] tem algumas coisas que acontecem mesmo que não registram a abertura.
[36:29 - 36:33] Mas tem também a questão do servidor web estar sobrecarregado, né?
[36:34 - 36:37] Então a maneira que você tem de não sobrecarregar ele,
[36:37 - 36:41] uma das maneiras, né, é você tentar não enfiar a imagem aqui.
[36:43 - 36:44] Alguma dúvida, pessoal?
[36:44 - 36:48] Algum comentário aqui em relação às imagens do seu e-mail?
[36:50 - 36:54] Eu coloco no S3 e passo o TINI PNG, aquele site.
[36:54 - 36:56] Daí ele deixa o TINI PNG pequenininho.
[36:56 - 36:57] Deixa o TINI PNG mesmo.
[36:58 - 37:01] Até hoje eu não consegui um TINI PNG mais otimizado que aqui.
[37:01 - 37:02] Fica no talo ali, né?
[37:03 - 37:04] Deus me livre.
[37:05 - 37:05] Sabe por quê, pessoal?
[37:05 - 37:09] Porque assim, o Spam Sacin, a gente falou sobre ele também, né?
[37:09 - 37:11] A gente vai ter na aula integrabilidade bastante sobre ele.
[37:12 - 37:19] Ele não valida o, vamos dizer assim, o tamanho da imagem, né?
[37:20 - 37:25] Ele avalia o peso da imagem em relação ao restante do e-mail.
[37:26 - 37:29] Então eu imagino que você tem uma imagem lá de 300 kbytes, né?
[37:30 - 37:34] E o seu e-mail inteiro, somando tudo, tem 50 kbytes.
[37:35 - 37:36] Ele vai falar assim, cara, olha só.
[37:37 - 37:39] Você tem mais imagem do que texto.
[37:39 - 37:41] Não por quantidade, né?
[37:41 - 37:43] Mas por peso ali, né?
[37:43 - 37:45] Então é bom ficar atento.
[37:45 - 37:49] Isso daí, pessoal, assim, de passar esses plugins aí que otimizam.
[37:50 - 37:53] Eu sei que quem usa o Mac, eu lembro quando...
[37:53 - 37:55] O Mac eu uso até hoje, né?
[37:55 - 37:56] O iPhone que eu larguei mão.
[37:57 - 37:59] Mas no Mac tem outro aplicativo que você arrasta a imagem ali
[37:59 - 38:05] para o iconezinho ali, ele processa ali e te dá uma imagem otimizada, né?
[38:06 - 38:07] Mas tem esses da web também, né?
[38:07 - 38:10] Você arrasta para a web lá e otimiza, né?
[38:11 - 38:12] Para e-mail, assim, para tudo, né?
[38:12 - 38:16] Para o site tem que ser também, porque vai reclamar lá de lentidão.
[38:16 - 38:20] Mas para o e-mail também tem que ficar atento daí, tá?
[38:22 - 38:24] Alguma questão, pessoal?
[38:24 - 38:25] Uma coisa também que eu recomendo para vocês
[38:25 - 38:30] é tentar não usar o webp no e-mail.
[38:31 - 38:33] Eu recebo, às vezes, alguns e-mails
[38:33 - 38:35] e você percebe que tem hora que quebra.
[38:35 - 38:36] Você vai ver sempre o webp.
[38:36 - 38:37] E eu sou...
[38:37 - 38:39] De novo, pessoal, eu falo toda a aula isso aí.
[38:40 - 38:43] Entra em todas as newsletters possíveis.
[38:43 - 38:44] Crie um e-mail, assim, ó.
[38:45 - 38:45] Luiz Newsletter, né?
[38:45 - 38:48] O Vinicius Newsletter, arroba gmail, ponto com.
[38:48 - 38:49] E sai...
[38:49 - 38:53] Onde você vê um pop-up e não é difícil de encontrá-los, né?
[38:53 - 38:55] Você vai lá e coloca o seu e-mail lá, entendeu?
[38:55 - 38:57] Só para você receber o e-mail da galera
[38:57 - 38:59] e ver aonde eles acertam e aonde eles erram.
[39:00 - 39:03] E você vai ver que direto você pega a imagem que está quebradinha assim,
[39:03 - 39:04] é o webp.
[39:04 - 39:09] Então, usa PNG, JPG, tentar evitar um pouco o webp no e-mail,
[39:09 - 39:10] no mundo do e-mail.
[39:11 - 39:14] Vamos usar ele na web normal mesmo, né?
[39:14 - 39:17] Mas no mundo do e-mail, o e-mail sempre vai demorar
[39:17 - 39:20] pelo menos 20 anos para dar um passo, né?
[39:21 - 39:24] O mundo do e-mail vai andando assim, de 20 em 20 anos, né?
[39:24 - 39:26] Ele vai avançando, né?
[39:27 - 39:28] Mas, assim, tentar evitar, tá, gente?
[39:28 - 39:32] É uma coisa que eu também recomendo para vocês.
[39:34 - 39:35] Alguma dúvida aqui?
[39:38 - 39:42] Um outro item que também é bom a gente...
[39:42 - 39:44] Como é que eu vou dizer assim?
[39:44 - 39:48] Você ficar atento no e-mail é em relação ao link.
[39:49 - 39:51] A gente conversou na aula de formulário,
[39:52 - 39:55] acho que foi o Pepe, o Pepe está aí hoje,
[39:55 - 39:58] que ele falou que para a gente evitar os redirects, né, Pepe?
[39:59 - 40:02] E aqui no e-mail é bom mesmo, né?
[40:02 - 40:03] A gente tentar fazer isso daí, sabe?
[40:03 - 40:05] A gente tentar não...
[40:05 - 40:11] Colocou um link no e-mail, passa ele aqui, ó.
[40:12 - 40:15] DBL, que é o Domain Blacklist.
[40:16 - 40:17] Spamhouse DBL.
[40:20 - 40:22] É um Domain Blacklist.
[40:23 - 40:24] Você vai colocar o Domain no seu aqui.
[40:25 - 40:27] E vai verificar se você vai...
[40:27 - 40:30] Esse site aqui, assim, a usabilidade, ele é a coisa mais linda do mundo, né?
[40:31 - 40:33] Duvido alguém enxergar o link aqui.
[40:33 - 40:35] Onde tem que clicar aqui.
[40:35 - 40:36] É aqui no cantinho, ó.
[40:37 - 40:38] Blocklist Removal Center.
[40:38 - 40:40] Ele podia pôr um botão grande no meio, não podia?
[40:41 - 40:42] Mas não, né?
[40:42 - 40:42] Tá aqui, né?
[40:42 - 40:43] Acho que ele não quer que a gente use.
[40:45 - 40:46] Tá em beta, né, ô Vinícius?
[40:46 - 40:48] Ele tá testando o recurso ali, escondidinho.
[40:48 - 40:49] Mas tá lá.
[40:49 - 40:50] Quem for esperto vai achar, né?
[40:51 - 40:52] Aí você vai abrir aqui, né?
[40:52 - 40:54] O check.spamhouse.org, né?
[40:54 - 40:55] Você vai pôr o domínio seu aqui.
[40:56 - 40:57] Por quê, pessoal?
[40:57 - 40:59] Porque a gente tem dois tipos de Blacklist, né?
[40:59 - 41:03] Tem a Blacklist do IP, que vai ser um problema pra você poder entregar e-mail.
[41:04 - 41:06] E você vai ter também a do domínio, né?
[41:07 - 41:10] Eu tive um cliente há alguns anos atrás que ele caiu no domínio.
[41:11 - 41:14] E assim, é ruim, né?
[41:15 - 41:19] O papel de consultor, não sei que alguém que faz trabalho como consultoria, é um trabalho
[41:19 - 41:20] ingrato.
[41:20 - 41:23] O Vinícius fala assim, ó, Luiz, eu não tô entregando e-mail.
[41:24 - 41:26] Aí você fala, Vinícius, troca o SendGrid, vai pro Amazon 6.
[41:26 - 41:27] Aí ele vai pro Amazon 6.
[41:28 - 41:29] Ô, Luiz, continue entregando e-mail.
[41:29 - 41:31] Você fala, então vai pro Elastic E-mail.
[41:31 - 41:33] Luiz, não tá chegando ainda.
[41:33 - 41:35] Aí você...
[41:35 - 41:36] Vamos ver o domínio, né?
[41:36 - 41:39] Aí você bate lá, The Tenetwork, lá, tá na Blacklist.
[41:40 - 41:41] Aí você fala, amigão, seguinte, cara.
[41:42 - 41:44] Tem que comprar outro domínio aí, né?
[41:45 - 41:49] Você não sabe se você enfia a cara por...
[41:49 - 41:50] A culpa não é minha disso aí.
[41:50 - 41:53] Ele que fez lá, mas você fica sem grato de falar pra ele.
[41:53 - 41:53] Entendeu?
[41:53 - 41:57] Porque eu acho que é a pior situação que pode acontecer, né?
[41:57 - 42:00] E assim, fica atento, tá, gente?
[42:00 - 42:02] Assim, a...
[42:02 - 42:02] Nessa coisa aqui.
[42:03 - 42:05] Então, sempre que você for colocar um link aqui...
[42:05 - 42:07] E aqui, pessoal, eu não tô falando do seu link, não.
[42:07 - 42:09] Até link de terceiro mesmo, né?
[42:10 - 42:13] Então, ah, eu tenho aqui um link de afiliado.
[42:13 - 42:16] Tem um infoprodutor que é amigo meu aqui.
[42:16 - 42:18] Você não sabe o que os caras fazem no e-mail dele, né?
[42:19 - 42:20] Aí você coloca um link de boa.
[42:20 - 42:22] Vai lá, põe um link pro site dele.
[42:22 - 42:23] Ferrou, né?
[42:23 - 42:25] Eu falei pra vocês também...
[42:25 - 42:27] Acho que eu comentei na aula aqui de um...
[42:27 - 42:31] De um cliente aqui que faz clipping.
[42:31 - 42:33] Falei pra vocês o que faz clipping de texto?
[42:34 - 42:36] A Débora que trabalha com jornalismo.
[42:36 - 42:38] E a Débora também deve fazer, né, Débora?
[42:38 - 42:39] Um clipping aí, né?
[42:40 - 42:41] E...
[42:41 - 42:42] Você faz ainda, Débora, clipping?
[42:42 - 42:43] Eu sou antigo.
[42:43 - 42:44] Eu sou da época do clipping.
[42:46 - 42:50] Que você vai lá e junta um monte de link e encaminha esses links.
[42:50 - 42:52] Às vezes você escreve em alguns lugares, você vai lá e encaminha.
[42:52 - 42:54] E numa dessas tava.
[42:55 - 42:57] O montão de Débora no mesmo e-mail.
[42:57 - 42:59] Ele mesmo entrou numa blacklist.
[43:00 - 43:00] Né?
[43:00 - 43:03] Porque os e-mails dele estarem em blacklist.
[43:03 - 43:04] Então fica esperto, pessoal.
[43:04 - 43:05] Geralmente, geralmente.
[43:05 - 43:06] Não é sempre, não.
[43:06 - 43:07] Mas geralmente.
[43:08 - 43:09] Encurtador tem problema.
[43:10 - 43:11] Por isso que a gente fala.
[43:11 - 43:14] Não coloca link encurtado do bit.ly, por exemplo.
[43:14 - 43:15] No e-mail.
[43:15 - 43:17] O problema não é o fato de estar encurtado ali.
[43:18 - 43:20] Pode ser o bit.ly que esteja em blacklist.
[43:20 - 43:22] Porque você não sabe o que o povo compartilha naquele domínio ali.
[43:23 - 43:23] Não é verdade mesmo?
[43:24 - 43:25] Você pode encurtar qualquer tipo de link.
[43:25 - 43:28] E se registraram lá, né?
[43:28 - 43:29] Esse sistema aqui.
[43:29 - 43:31] Ele é um sistema comunitário.
[43:31 - 43:34] Os provedores alimentam ele de informação.
[43:34 - 43:37] Então pode ser que alguém compartilhou lá uma coisa que é muito errado.
[43:38 - 43:39] Os provedores informaram e falaram.
[43:39 - 43:41] Olha, tá vindo desse lado de bit.ly aqui.
[43:41 - 43:45] E você foi lá e colocou de boa um bit.ly que encaminha pro seu PDF lá.
[43:46 - 43:46] Do seu e-book.
[43:47 - 43:49] Que você cai na mesmo, né?
[43:49 - 43:51] Por isso que é bom usar domínio customizado nas coisas.
[43:51 - 43:53] Por isso que é bom você ficar sempre atento, né?
[43:53 - 43:56] No que que você coloca no corpo do seu e-mail.
[43:56 - 44:00] Porque aqui você vai ser avaliado o tempo todo, né?
[44:00 - 44:04] As regras, elas são melhores, vamos dizer assim, do que as redes sociais.
[44:04 - 44:06] Acho que na primeira aula do e-mail eu falei pra você isso daí, né?
[44:06 - 44:10] O expansa sim, ele vai analisar cada linha do seu e-mail, né?
[44:10 - 44:12] Link quebrado, tem que evitar.
[44:13 - 44:14] Imagem grande, tem que evitar.
[44:15 - 44:16] Mais imagens do que texto.
[44:16 - 44:17] Imagina se eu venho aqui, ó.
[44:17 - 44:23] Eu coloco dois parágrafos de texto e eu ponho cinco imagens.
[44:24 - 44:26] Luiz, posso fazer isso?
[44:26 - 44:26] Pode.
[44:26 - 44:28] Mas o expansa sim vai reclamar.
[44:28 - 44:31] Você vai falar, olha, a proporção de imagem está maior que a proporção de texto.
[44:32 - 44:37] Então, assim, tem uma série de regrinhas, a gente vai ver isso quando chegar no módulo de integrabilidade,
[44:37 - 44:39] que é bom vocês ficarem atentos, tá?
[44:39 - 44:42] Mas o que dá pra vocês aplicarem hoje é assim, ó.
[44:42 - 44:47] Se você usa o link de terceiro no seu e-mail, que aponta pra algum outro domínio,
[44:47 - 44:50] e ainda mais, se for alguma coisa SaaS, vamos dizer assim, né?
[44:50 - 44:55] Tipo um bit, alguma coisa que tem várias pessoas que usam e você não sabe quem está usando,
[44:56 - 44:57] vem aqui, ó, e passa aqui.
[44:57 - 44:59] Eu vou pôr esse link na aula também pra vocês, lá, tá?
[44:59 - 45:00] Na parte de referências, lá.
[45:01 - 45:06] Porque é importante, pessoal, aqui tem muitos problemas de entrega de e-mail
[45:06 - 45:09] estão nos pequenininhos detalhes aqui, né?
[45:09 - 45:12] E isso aqui é um pequeno detalhe, né?
[45:12 - 45:15] Assim, um linkzinho à toa que estava ali e que eu não...
[45:15 - 45:17] Eu não estou lembrando agora o nome.
[45:17 - 45:20] Tinha um sistema antigamente, ah, o About Me.
[45:21 - 45:22] Alguém lembra do About Me?
[45:23 - 45:25] Você criava um perfilzinho lá que tinha um monte de link nele?
[45:26 - 45:30] Aquele domínio ficou anos em blacklist, até o domínio, né?
[45:31 - 45:34] E aí você montava, você põe na sua assinatura de e-mail
[45:34 - 45:38] o seu link do About Me, o meu perfil no About Me.
[45:38 - 45:39] Regaçava com a entrega, né?
[45:40 - 45:41] Então, sim, tem que ficar atento, tá, pessoal?
[45:42 - 45:44] Às vezes a gente cai mesmo nas armadilhas por aí, tá?
[45:44 - 45:46] Isso aqui é...
[45:46 - 45:48] Aí a gente não tem muito o que fazer, tá bom?
[45:50 - 45:52] Pessoal, tudo certo aqui em relação a isso daqui?
[45:53 - 45:55] Deixa eu mostrar uma outra coisa pra vocês aqui.
[45:55 - 45:58] Antes de acabar com essa aula aqui, mas eu vou mostrar o meu outro Maltic.
[45:59 - 46:01] Alguém tem alguma pergunta aqui do campo customizado?
[46:02 - 46:03] Em relação à imagem?
[46:05 - 46:06] Tá tudo tranquilo?
[46:08 - 46:09] Deixa eu mostrar aqui, ó.
[46:09 - 46:12] O Felipe falou que ele tem um encurtador no próprio domínio, né, Felipe?
[46:13 - 46:15] Aquela história, pessoal, não faz mal ter encurtador, né?
[46:15 - 46:19] O problema é quais são os domínios que estão envolvidos ali, né?
[46:20 - 46:22] Você pode ter um domínio bom, pode ter um domínio ruim, né?
[46:22 - 46:24] O Felipe tem certeza que ele cuida o dele.
[46:24 - 46:25] Então, beleza.
[46:25 - 46:28] Mas e quando você usa diretamente um outro aí, né?
[46:28 - 46:30] Você pode cair nas armadilhas da vida aí, né?
[46:32 - 46:32] Armadilhas da vida.
[46:33 - 46:34] Porém, vocês não esperavam.
[46:36 - 46:38] Alguma pergunta aí, na Rose?
[46:39 - 46:41] Eu ia perguntar, é...
[46:41 - 46:48] Tem plugin, né, que a gente encurta e-mail no próprio site.
[46:49 - 46:50] Aí é melhor.
[46:52 - 46:57] É, no meu da PowerTik, Rose, eu uso um plugin Nordpress, que é o PririLinks.
[46:58 - 46:59] Então...
[46:59 - 46:59] É, tem...
[46:59 - 47:04] É, pra encurtar os meus links, assim, não fica tão curtinho assim, né?
[47:04 - 47:06] Mas já diminui bastante, entendeu?
[47:06 - 47:09] Então eu prefiro usar, assim, é uma solução mais simples, né?
[47:09 - 47:09] Vamos dizer assim.
[47:10 - 47:12] Mas funciona, né?
[47:12 - 47:13] Assim de...
[47:13 - 47:14] É mais bonitinho.
[47:14 - 47:16] O próprio nome diz, né?
[47:16 - 47:17] PrisLink.
[47:17 - 47:17] Isso.
[47:17 - 47:18] Pra bonitinho, né?
[47:19 - 47:22] Aí fica seu critério, mas é uma boa.
[47:22 - 47:25] Aí, Rose, outra coisa também, né?
[47:25 - 47:28] Assim, aí tem só um porém aí, né?
[47:28 - 47:30] Ah, Luiz, vai ter muito tráfego.
[47:30 - 47:33] Então, só fica esperto pra não derrubar o seu site.
[47:33 - 47:36] Quando você usa ele próprio, é você que cuida.
[47:36 - 47:37] Vamos pôr o Bitly lá, por exemplo.
[47:37 - 47:40] Eu posso usar o Bitly e customizar o domínio.
[47:40 - 47:40] Aí, beleza.
[47:41 - 47:46] O ideal é você não usar o domínio dele, mas você pode usar o sistema dele.
[47:46 - 47:46] Entendeu?
[47:46 - 47:51] Então poderia ser, por exemplo, só gol.rose.com.br, por exemplo.
[47:52 - 47:53] Aí ficaria...
[47:53 - 47:54] Esse seria o seu...
[47:54 - 47:57] Você usa o Bitly, mas com o seu domínio.
[47:57 - 47:57] Entendeu?
[47:58 - 47:59] Aí, vamos supor assim, ó.
[47:59 - 48:03] Se teve um milhão de pessoas que acessou lá, beleza, né?
[48:03 - 48:04] Vamos dizer assim, né?
[48:04 - 48:05] Ele aguenta, entendeu?
[48:07 - 48:11] Pessoal, tem um site que é esse daqui, ó.
[48:11 - 48:11] Mail Tester.
[48:12 - 48:13] Acho que todo mundo conhece.
[48:14 - 48:16] E que ele não pode ficar de fora do seu workflow aí.
[48:17 - 48:24] Eu venho na Power Tester aqui faz pouco mais de um ano aí, que eu estou montando o e-mail first.
[48:25 - 48:26] Que é um sistema que ele...
[48:26 - 48:31] Esse cara que ele usa o Spans assim, eu também manipulo o API do Spans assim.
[48:32 - 48:33] E a gente está montando uma versão nossa aqui, né?
[48:34 - 48:36] Mas ele vai sair.
[48:37 - 48:44] Só que esse cara que é legal é porque ele vai avaliar o conteúdo do seu e-mail e também algumas coisas técnicas.
[48:44 - 48:45] E é bem simples.
[48:45 - 48:51] Assim que você acessar o site mail-tester.com, ele te dá esse e-mail estranhão aqui, ó.
[48:51 - 48:53] Você vai copiar esse e-mail aqui.
[48:54 - 48:55] Você vai vir no seu Maltic.
[48:55 - 48:57] Pega qualquer e-mail aqui do seu Maltic, né?
[48:57 - 48:59] E você vai clicar aqui nesse botãozinho aqui, ó.
[48:59 - 49:00] Enviar exemplo.
[49:01 - 49:06] Você vai vir aqui e vai encaminhar um exemplo lá de e-mails lá para o Mail Tester.
[49:07 - 49:07] Né?
[49:08 - 49:13] O Mail Tester, por sua vez aí, ele vai esperar receber aqui, né?
[49:13 - 49:14] O seu e-mail de teste.
[49:15 - 49:16] E...
[49:16 - 49:18] Nossa, o meu Maltic aqui está totalmente lento hoje.
[49:19 - 49:20] Eu fico instalando tranqueira nele.
[49:21 - 49:25] Por que que tiraram daquele plugin, esse...
[49:25 - 49:30] Já tinha um plugin aí do Maltic que tinha esse e-mail tester aí, que era uma mão na roda, viu?
[49:30 - 49:31] Tiraram, né?
[49:31 - 49:32] Tiraram do...
[49:32 - 49:32] O Cusmane lá tirou ele.
[49:34 - 49:34] Sacanagem, né?
[49:35 - 49:36] Aqui, ó.
[49:36 - 49:37] Demorou, mas foi, né?
[49:37 - 49:38] Já chegou aqui o...
[49:38 - 49:40] O meu teste no e-mail tester aqui, né?
[49:41 - 49:44] E aí ele me deu 9.5 porque tem um link quebrado.
[49:44 - 49:45] Eu estou numa blacklist.
[49:46 - 49:48] Eu uso o Amazon, então é normal, né?
[49:48 - 49:49] Vai ter mesmo.
[49:49 - 49:51] Não tem como...
[49:51 - 49:52] Como não está, né?
[49:52 - 49:54] Aqui tem vários tipos de blacklist.
[49:54 - 49:58] Tem algumas que tem a ver, tem algumas que não tem a ver, tem algumas que não faz mal
[49:58 - 49:59] nenhuma, né?
[49:59 - 50:01] Mas, enfim, né?
[50:01 - 50:02] Mas aqui, ó.
[50:02 - 50:07] Você ter uma nota acima de 9, 9 é o ideal.
[50:07 - 50:10] Acima de 8, dá para você enviar.
[50:10 - 50:17] Só que, assim, e-mail com nota 8, no mínimo 8, é aquela escala.
[50:17 - 50:19] Você manda, mas você finge que não viu, entendeu?
[50:20 - 50:22] Você fala assim, ah, mandei, né?
[50:22 - 50:24] Mas não contei para ninguém que eu mandei esse e-mail, entendeu?
[50:25 - 50:27] Agora, acima de 9, beleza, né?
[50:28 - 50:30] E também é bom ver, pessoal, a nota que ele dá, assim, ó.
[50:30 - 50:31] O que é que ficou ruim aqui?
[50:32 - 50:32] Por exemplo, ó.
[50:33 - 50:35] O Spansa assim gostou de você.
[50:36 - 50:37] Que bom, né?
[50:37 - 50:41] Porque, assim, já que ele é um sistema que avalia, então eu passei na avaliação dele.
[50:42 - 50:47] E o Spansa assim, hoje, pessoal, ele tem mais de 700 métricas, assim, 700 itens que ele avalia no seu e-mail.
[50:47 - 50:50] É um negócio gigante, assim, as coisas mais absurdas que você imaginar.
[50:51 - 51:00] Ah, o Vinícius colocou no rodapé do e-mail dele um link na cor azul e é um tom de azul clarinho que ele escolheu.
[51:00 - 51:04] Tipo o azul, azul do cantinho da tela aqui, ó, esse azul de cá aqui, ó.
[51:05 - 51:06] Bem azul, bem clarinho.
[51:07 - 51:08] O Spansa assim vai falar assim, ó.
[51:08 - 51:13] Você está com um link em baixo contraste em relação ao fundo do e-mail.
[51:14 - 51:18] Então, o fundo branco, um azul bem clarinho, ele vai reclamar para você.
[51:18 - 51:20] Ele vai tirar ponto seu aqui.
[51:20 - 51:24] Ele fala assim, ó, você tem que usar alto contraste em relação dos links, né?
[51:24 - 51:27] Então, o seu texto é preto, o seu link tem que ser azul, por exemplo.
[51:28 - 51:29] É por isso que o padrão do link é azul, né?
[51:30 - 51:31] Então, assim, ele é chato.
[51:31 - 51:32] Ele é chato.
[51:32 - 51:37] Se você mandou o seu e-mail e ele escreveu aqui, ó, ele gostou de você, sinta-se uma pessoa vitoriosa.
[51:37 - 51:39] Sinta-se abraçado pelo Spansa assim, né?
[51:39 - 51:40] Ele vai...
[51:41 - 51:48] Mas agora, assim, e aqui, né, ele vai te dizer o que que ele fez, o que que você passou, o que que você não passou.
[51:49 - 51:49] Então, aqui, ó.
[51:50 - 51:53] Ah, a mensagem tem Dequim, a gente vai ter uma aula sobre autenticação.
[51:53 - 51:56] Tem Dequim, o Dequim é válido, né, tudo.
[51:56 - 51:58] Olha, tem o...
[51:58 - 52:02] Achei HTML, olha, tem o SPF lá no seu...
[52:02 - 52:03] Tem ou não tem o SPF, né?
[52:03 - 52:05] Eu uso o Amazon aqui, ele não tem.
[52:06 - 52:08] Mas o meu SPF está certinho, passou.
[52:09 - 52:14] Ele vem aqui e fala, né, ó, você está autenticado adequadamente.
[52:15 - 52:21] Também é importante, não envie e-mail, pessoal, se isso aqui falhar, porque a chance de dar um problemão para você é enorme.
[52:22 - 52:28] Ele vai avaliar o DMARC, o Dequim, o SPF, ele vai fazer uma série de validações aqui para saber se está configurado.
[52:29 - 52:32] Luiz, como que eu sei que o meu SMTP está configurado certo?
[52:32 - 52:35] É só você mandar um teste aqui e ver se passou aqui, ó.
[52:35 - 52:41] Se você estiver adequadamente autenticado, está tudo certinho.
[52:42 - 52:46] Se falhar algum aqui, ó, ele já te mostra onde foi que falhou, né?
[52:47 - 52:51] Então, e aqui você tem também a sua mensagem está segura e bem formatada.
[52:52 - 52:56] Então, essa mensagem, como eu falei para vocês, né?
[52:56 - 52:57] Os meus e-mails, geralmente, eu não ponho imagem, né?
[52:58 - 52:59] Então, essa imagem não...
[52:59 - 53:00] Esse e-mail não tem imagem.
[53:01 - 53:06] Olha lá, eu tenho 5kb de mensagem, o conteúdo está seguro, né?
[53:06 - 53:11] Ele não tem iframes, javascript e applets, né?
[53:11 - 53:13] Não pode ter, tá, gente?
[53:14 - 53:19] Você não pode pôr um javascript, um Google Analytics no seu e-mail.
[53:19 - 53:20] Você não pode fazer isso daí.
[53:21 - 53:22] Então, ele validou aquilo que não tem mesmo.
[53:23 - 53:24] Olha lá, ó.
[53:24 - 53:26] Não encontramos URLs encurtadas, olha lá.
[53:27 - 53:30] Então, assim, aí o que ele faz aqui?
[53:31 - 53:36] Caso você tenha uma URL encurtada usando o bit.ly, ele pode até reclamar aqui.
[53:36 - 53:40] Ele vai falar, olha, recomendo que você não use o encurtador.
[53:41 - 53:46] Agora, se você usar o encurtador no seu domínio, ele não considera como um encurtador.
[53:46 - 53:47] Beleza?
[53:47 - 53:48] Mesmo sendo o bit.ly, né?
[53:48 - 53:52] O bit.ly com domínio customizado, ele considera como não é um encurtador.
[53:53 - 53:54] E aqui, ó.
[53:54 - 53:57] A sua mensagem contém um cabeçalho, list and subscribe.
[53:57 - 53:59] O Maltic faz isso para a gente.
[53:59 - 54:00] É automático do Maltic.
[54:00 - 54:02] Inclusive, vem com...
[54:02 - 54:03] Eu clicando nesse link aqui, por exemplo, ó.
[54:03 - 54:07] Eu vou cancelar a minha inscrição na lista da Partic, né?
[54:07 - 54:11] Então, o Maltic já faz o deverzinho de casa aí e coloca.
[54:11 - 54:13] E aqui, pessoal, tem essas duas opções aqui, né?
[54:13 - 54:18] Aqui também é importante a gente conversar sobre isso daqui.
[54:19 - 54:22] Às vezes você vai mandar um e-mail do Maltic e ele vai falar assim, ó.
[54:22 - 54:23] Tem um link quebrado.
[54:24 - 54:29] Normalmente é o ver na web ou é o unsubscribe, né?
[54:29 - 54:30] O link para a pessoa ceder a sua lista.
[54:31 - 54:36] Como eu mandei um exemplo, o exemplo não tem ver na web e o exemplo não tem unsubscribe.
[54:37 - 54:39] Então, por isso que pode ser que ele reclame de link quebrado.
[54:40 - 54:44] Ele vai listar todos os seus links aqui e vai...
[54:44 - 54:46] Eu tenho vários ativos no meu e-mail aqui, né?
[54:46 - 54:47] Ele vai falar assim, ó.
[54:47 - 54:48] Tá beleza.
[54:48 - 54:50] Tá tudo com redirect, tá tudo certinho.
[54:50 - 54:51] Não tem nenhum link quebrado.
[54:52 - 54:53] Beleza.
[54:53 - 54:55] Ah, Luiz, eu copiei o link errado e quebrou.
[54:55 - 54:57] Meu link tem carácter especial, quebrou.
[54:58 - 54:59] Ele vai mostrar aqui, tá bom?
[55:00 - 55:02] E aqui também, pessoal, tem essa questão da blacklist.
[55:03 - 55:05] Eu uso o Amazon, né?
[55:05 - 55:07] Esses IPs 54, que é tudo da Amazon.
[55:08 - 55:09] O que acontece, né?
[55:10 - 55:10] Cai naquela.
[55:11 - 55:14] Tem blacklist que ela é complicada, né?
[55:14 - 55:18] Tem blacklist que é porque a pessoa realmente, a barracuda, por exemplo, aqui, ó.
[55:18 - 55:20] Tem algumas blacklists que elas são...
[55:20 - 55:22] São um curva de rio, né?
[55:22 - 55:23] Você não pode jeito nenhum juntar nela.
[55:24 - 55:26] Tem algumas blacklists, mas no caso da Amazon aqui, né?
[55:26 - 55:27] Elas são rotativas.
[55:29 - 55:30] Então, por exemplo, pessoal.
[55:30 - 55:35] Eu mandei um teste desse IP que agora eu uso na Amazon em IP compartilhado.
[55:36 - 55:39] O próximo teste que eu fizer, com certeza vai vir com outro IP.
[55:40 - 55:45] Ou se vier com o mesmo IP, ele fica só um curto espaço de tempo associado comigo.
[55:45 - 55:47] Então, às vezes, num disparo de e-mail...
[55:47 - 55:48] Ah, Luiz, eu mandei...
[55:48 - 55:51] O Felipe já mandou 10 mil e-mails pela Amazon, por exemplo.
[55:51 - 55:52] Você usa qual, Felipe?
[55:52 - 55:52] Você usa a Amazon?
[55:54 - 55:54] Sim.
[55:55 - 56:01] Então, a Amazon vai sortear diversos IPs ali e mandar alguns e-mails nesse IP.
[56:01 - 56:09] Então, pode ser que dos 8 mil e-mails, o Felipe mandou 20 e-mails de um IP que estava na blacklist.
[56:09 - 56:12] E não é porque está em blacklist que não vai chegar.
[56:13 - 56:14] Tem uma série de questões ali, né?
[56:14 - 56:17] Como eu falei, o tipo de blacklist, a sua reputação.
[56:18 - 56:23] Então, por mais que o IP esteja em blacklist, mas a sua reputação é boa, a mensagem chega, né?
[56:23 - 56:25] Você consegue entregar esse e-mail ainda.
[56:26 - 56:28] Então, não é porque está em blacklist que é um problema.
[56:29 - 56:31] Então, você tem que avaliar o conjunto, né?
[56:31 - 56:36] Ah, Luiz, eu uso um provedor aqui que, nossa, cara, é todo o teste que eu faço está em blacklist.
[56:36 - 56:36] Aí já é problema.
[56:37 - 56:43] Se você usa um IP dedicado e está em blacklist, aí é um problemão sem solução, porque você só envia daquele IP.
[56:44 - 56:47] Se você colocou ele em blacklist, ok, meio que você envia, vai sair por ele.
[56:47 - 56:49] Ou seja, vai sair por blacklist.
[56:49 - 56:51] E aí fica um problema, né?
[56:52 - 56:59] Então, pessoal, não é porque está em blacklist aqui, caso você use um provedor com IP compartilhado, não o considere como um problemão.
[56:59 - 57:01] É um probleminha, tá?
[57:01 - 57:04] Mas entenda que na hora que você for fazer o disparo, ele vai sortear lá.
[57:06 - 57:09] A Amazon, eu já vi várias...
[57:09 - 57:12] Eu acompanho muito, né, essa parte de desenvolvimento de infra, né?
[57:12 - 57:20] A Amazon, ela tem um período ali que ela remove esses IPs que ficam em blacklist até que eles saiam do blacklist,
[57:20 - 57:22] ela devolve para o pool de novo.
[57:23 - 57:25] Eu acho que praticamente todos os provedores fazem isso, né?
[57:25 - 57:32] Então, caso você use um provedor que está com o IP compartilhado, entenda que é momentâneo.
[57:32 - 57:34] Então, fica só atento a isso daí, tá bom?
[57:36 - 57:38] Então, assim, essa é a dica que eu dou para vocês.
[57:38 - 57:41] Não se preocupem com uma blacklist no IP compartilhado.
[57:42 - 57:48] Agora, se você falar assim, ah, Luiz, todo e-mail que eu mando, todo teste que eu mandar vai marcar uma blacklist aqui.
[57:48 - 57:49] Aí você tem que ficar esperto, tá, gente?
[57:49 - 57:54] Pode ser que o provedor que você usa, todos os IPs do cara estejam em blacklist.
[57:54 - 57:56] E aí, pode ser que aconteça.
[57:57 - 57:59] Então, tem que ficar atento, tá?
[58:00 - 58:05] Pessoal, alguma pergunta aqui em relação ao nosso querido meio tester?
[58:10 - 58:13] Eu fiz o teste aqui e deu umas coisas estranhas aqui.
[58:14 - 58:15] Manda o link aí, Rose.
[58:15 - 58:17] Manda o link para mim que eu já olho.
[58:17 - 58:17] Pode ser?
[58:20 - 58:24] O link ali do meio teste e o teste e o barra teste?
[58:25 - 58:29] Isso, copia tudo lá e joga no chat aqui do Converso, aqui do Zoom.
[58:30 - 58:32] Eu fiz o computador e eu estou no tablet.
[58:33 - 58:34] Espera aí que eu vou copiar aqui.
[58:35 - 58:36] Ô, Luiz.
[58:36 - 58:36] Oi.
[58:37 - 58:45] O que que esse spam chatinho, isso é um chatinho, ele quer dizer com esta mensagem aqui.
[58:47 - 58:52] Deixa eu ler aqui para você, que até hoje eu me encafifo com isso.
[58:53 - 58:59] A mensagem apresenta uma assinatura de Kim, mas esta não é necessariamente válida.
[58:59 - 59:00] Aqui, olha.
[59:02 - 59:03] Aqui, olha.
[59:04 - 59:04] Fica assim, olha.
[59:05 - 59:06] São quatro, né?
[59:06 - 59:08] Ele, ele, é assim, olha.
[59:08 - 59:10] Ele, ele, ele, ele falou assim, olha.
[59:10 - 59:12] A mensagem tem que ter um de Kim.
[59:13 - 59:15] Então, passou nesse teste.
[59:16 - 59:16] Sim.
[59:16 - 59:17] Só que ele fala assim, olha.
[59:17 - 59:19] Não é porque tem que está válido.
[59:21 - 59:23] Aí, ele vai validar o de Kim.
[59:23 - 59:23] Olha lá.
[59:24 - 59:25] Ele fala aqui, olha.
[59:25 - 59:29] A mensagem apresenta uma assinatura de Kim ou de K, mas não é necessariamente válida, certo?
[59:30 - 59:31] Válida, isso.
[59:31 - 59:32] Aí, ele vem aqui e fala.
[59:32 - 59:33] Aí, ele validou ela, olha.
[59:33 - 59:37] A mensagem tem pelo menos uma assinatura de Kim válida.
[59:38 - 59:40] Então, aqui ele falou que tem, mas não é válida.
[59:41 - 59:42] Porque ele não validou ainda.
[59:43 - 59:44] Aqui, ele validou.
[59:44 - 59:44] Ele falou, olha.
[59:45 - 59:46] Tem mesmo e é válida.
[59:46 - 59:47] Está vendo aqui, olha.
[59:48 - 59:48] Sim.
[59:48 - 59:49] Aí, ele fala assim, olha.
[59:49 - 59:53] A mensagem tem uma assinatura de Kim válida a partir do remetente.
[59:55 - 59:59] Então, ele, ele validou o de Kim também comigo, entendeu ou não?
[59:59 - 01:00:00] É um remetente, sim.
[01:00:01 - 01:00:02] E aqui, ele fala, olha lá.
[01:00:02 - 01:00:05] A mensagem tem um de Kim válido no envelope from.
[01:00:06 - 01:00:07] Eu tenho o from.
[01:00:07 - 01:00:09] O meu from é esse daqui, olha.
[01:00:11 - 01:00:12] LuizRopartic.com.
[01:00:12 - 01:00:13] Está vendo aqui?
[01:00:13 - 01:00:13] Sim.
[01:00:14 - 01:00:15] O envelope from é esse cara aqui, olha.
[01:00:15 - 01:00:18] Ele vai acabar usando para o bounce também aqui, né?
[01:00:18 - 01:00:19] Deixa eu pegar na fonte aqui, olha.
[01:00:19 - 01:00:22] Você vai ver que ele mandou o e-mail.
[01:00:22 - 01:00:22] Cadê aqui, olha.
[01:00:22 - 01:00:23] Deixa eu ver, olha.
[01:00:26 - 01:00:27] LuizPowartic.com.
[01:00:27 - 01:00:28] Está vendo aqui?
[01:00:29 - 01:00:29] Sim.
[01:00:29 - 01:00:31] Mas o e-mail, olha lá.
[01:00:31 - 01:00:33] Ele tem uma assinatura aqui e uma assinatura aqui, olha.
[01:00:35 - 01:00:38] Um é Powartic.com, que é o meu from aqui, olha.
[01:00:39 - 01:00:46] O outro, que ele acaba colocando como endereço de mensagem de bounce aqui, por exemplo, é CES.
[01:00:46 - 01:00:46] Olha lá.
[01:00:47 - 01:00:47] É Amazon CES.
[01:00:48 - 01:00:49] Ele vem aqui e coloca aqui, olha lá.
[01:00:49 - 01:00:50] CES.com.
[01:00:51 - 01:00:56] Então, ele validou um dequim comigo, que sou o from, e deu certo.
[01:00:56 - 01:01:00] Ele validou o dequim do meu envelope from, e também viu que deu certo.
[01:01:01 - 01:01:01] Entendeu?
[01:01:01 - 01:01:06] Então, quando você manda pela Amazon, a maioria dos provedores que você usa de terceira, assim,
[01:01:06 - 01:01:11] ou send grids, cara, geralmente vai ter o from e envelope from diferente, né?
[01:01:12 - 01:01:13] E ele vai validar os dois dequim.
[01:01:14 - 01:01:15] Então, é o que ele falou aqui, né?
[01:01:15 - 01:01:16] Quer ver?
[01:01:16 - 01:01:16] Olha lá.
[01:01:18 - 01:01:18] Aqui, olha.
[01:01:18 - 01:01:22] A mensagem tem um dequim do envelope from, né?
[01:01:22 - 01:01:26] Então, o da Powartic está certo, e do Amazon C está certo também.
[01:01:26 - 01:01:30] Então, eu tenho aqui, eu tenho um outic aqui que está errado.
[01:01:30 - 01:01:33] Ele está dizendo, ele está reclamando dos envelopes.
[01:01:33 - 01:01:34] Os envelopes são diferentes.
[01:01:37 - 01:01:38] O envelope é de...
[01:01:38 - 01:01:39] É, tem que...
[01:01:39 - 01:01:40] Por onde que você manda?
[01:01:41 - 01:01:42] Pela Amazon.
[01:01:43 - 01:01:45] Mas você configurou lá para ele mandar aqui, olha.
[01:01:45 - 01:01:46] Ele vai dar...
[01:01:46 - 01:01:47] Geralmente, ele dá essa mensagem de frente.
[01:01:48 - 01:01:49] Nesse caso aqui, olha.
[01:01:49 - 01:01:51] Deixa eu abrir o meu...
[01:01:51 - 01:01:56] É o envelope from de segundo nível, domínio diferente.
[01:01:56 - 01:01:57] Aqui, por exemplo, olha.
[01:01:58 - 01:02:00] Aqui, ele está mostrando o arroba o quê?
[01:02:00 - 01:02:01] Arroba C...
[01:02:01 - 01:02:03] Arroba Amazon C's?
[01:02:05 - 01:02:06] Deixa eu olhar aqui.
[01:02:06 - 01:02:07] Espera aí.
[01:02:08 - 01:02:09] A Rosa colocou o dela aqui, olha.
[01:02:09 - 01:02:10] Deixa eu dar uma nadinha no dela também.
[01:02:12 - 01:02:13] É o de...
[01:02:13 - 01:02:14] É o de baixo.
[01:02:15 - 01:02:16] Eu coloquei...
[01:02:16 - 01:02:17] Erra.
[01:02:21 - 01:02:23] A nota está boa, mas...
[01:02:25 - 01:02:26] Está Amazon C's.
[01:02:27 - 01:02:27] O meu aqui.
[01:02:29 - 01:02:30] Aí.
[01:02:31 - 01:02:32] Aí tem que fazer o...
[01:02:32 - 01:02:34] Eu vou te mostrar já.
[01:02:34 - 01:02:35] Só abrir aqui, olha.
[01:02:38 - 01:02:39] Ô, Rosi, manda o link aqui, Rosi, olha.
[01:02:39 - 01:02:40] Mais fácil, olha.
[01:02:40 - 01:02:41] O link mesmo aqui, não é?
[01:02:42 - 01:02:43] Ou esse aqui é o link já?
[01:02:43 - 01:02:44] Ah, esse aqui já é o link, né?
[01:02:44 - 01:02:45] Esse aqui é o link.
[01:02:45 - 01:02:47] Só que é o de baixo, de cima aterrado.
[01:02:58 - 01:03:00] O Zoom não copia.
[01:03:00 - 01:03:01] Está uma raiva o Zoom não copiar as coisas.
[01:03:04 - 01:03:06] O Zoom de vocês copia, gente?
[01:03:06 - 01:03:06] O meu não copia.
[01:03:09 - 01:03:10] Eu estou copiando aqui.
[01:03:13 - 01:03:14] Alguém quer copiar e compartilhar a tela aí?
[01:03:16 - 01:03:16] É, olha.
[01:03:16 - 01:03:18] Eu tenho copiado, ele não copia.
[01:03:20 - 01:03:21] Aqui, custódio.
[01:03:21 - 01:03:23] Lá no Amazon C's, você vai lá no painel.
[01:03:23 - 01:03:24] Deixa eu abrir para você ver aqui, olha.
[01:03:25 - 01:03:28] Só tirar a tela um pouquinho, para não aparecer a minha senha.
[01:03:28 - 01:03:30] Já eu devolvo aqui a tela.
[01:03:36 - 01:03:37] Calma aí.
[01:03:37 - 01:03:37] Não copia, não.
[01:03:40 - 01:03:41] Não copia?
[01:03:43 - 01:03:45] Não, é só para selecionar e não copia.
[01:03:46 - 01:03:48] Ô, Rosi, põe o link mesmo assim, ó.
[01:03:49 - 01:03:50] HTPS, que eu acho que eu clicar ele abre.
[01:03:51 - 01:03:52] Deixa eu ver.
[01:03:55 - 01:03:56] Deixa eu abrir aqui para você.
[01:03:56 - 01:03:57] Aqui, custódio, ó.
[01:03:58 - 01:03:58] Está vendo a minha tela de novo aí?
[01:04:01 - 01:04:02] Sim.
[01:04:02 - 01:04:02] Está vendo?
[01:04:04 - 01:04:05] Você vai no domínio, né, ó.
[01:04:05 - 01:04:06] Partido.com.
[01:04:07 - 01:04:08] Aqui, ó.
[01:04:08 - 01:04:09] Você vai ter aqui, ó.
[01:04:09 - 01:04:09] Cadê?
[01:04:10 - 01:04:11] É que mudou esse painel novo aqui, cara.
[01:04:11 - 01:04:12] Ficou um negócio chato demais.
[01:04:16 - 01:04:17] Autorização, não.
[01:04:17 - 01:04:18] Authentication.
[01:04:20 - 01:04:21] Aqui, ó.
[01:04:21 - 01:04:21] Vamos ver.
[01:04:24 - 01:04:25] Não, também.
[01:04:29 - 01:04:30] Aqui, ó.
[01:04:30 - 01:04:31] Custom Mail From.
[01:04:31 - 01:04:32] Está como se eu ia...
[01:04:32 - 01:04:33] Aqui, ó.
[01:04:33 - 01:04:34] Você tem que marcar o seguinte, ó.
[01:04:34 - 01:04:34] No Custom Mail From.
[01:04:35 - 01:04:36] Olha lá.
[01:04:36 - 01:04:37] Use a Custom Mail From.
[01:04:38 - 01:04:38] Está vendo?
[01:04:39 - 01:04:45] Se você não usar o Custom Mail From, ele vai sair com o Mail From da Amazon, e não com o seu.
[01:04:47 - 01:04:47] Entendeu?
[01:04:48 - 01:04:49] Hum, entendi.
[01:04:50 - 01:04:51] Aí, ele não passa mesmo.
[01:04:52 - 01:04:54] Isso aí é um alinhamento do The Mark também, né?
[01:04:54 - 01:04:56] Tem a ver com o alinhamento do The Mark.
[01:04:57 - 01:04:58] Pegadinha do malandro.
[01:05:01 - 01:05:03] Aí, ele vem aqui e passa.
[01:05:04 - 01:05:05] Moleza.
[01:05:05 - 01:05:07] Essa aqui vai ser mais complicada.
[01:05:09 - 01:05:10] Vamos ver o da Rose.
[01:05:11 - 01:05:12] Aqui, Rose.
[01:05:12 - 01:05:13] Esse aqui, né?
[01:05:15 - 01:05:15] É.
[01:05:16 - 01:05:18] Aqui, o da Rose também está o custódio.
[01:05:18 - 01:05:19] Vamos ver aqui, ó.
[01:05:19 - 01:05:20] É igualzinho.
[01:05:20 - 01:05:21] É igualzinho, mano.
[01:05:21 - 01:05:22] É igual o seu aqui, né?
[01:05:22 - 01:05:22] Olha lá.
[01:05:23 - 01:05:24] Isso.
[01:05:24 - 01:05:27] Aí, você vem aqui e configura esse...
[01:05:27 - 01:05:28] Esse Mail From aqui, ó.
[01:05:28 - 01:05:29] Você vai pôr o endereço aqui e ele vai te dar um...
[01:05:29 - 01:05:32] Um DNS para você colocar lá também, né?
[01:05:33 - 01:05:34] Você vai...
[01:05:34 - 01:05:34] Aqui, ó.
[01:05:36 - 01:05:37] Ele dá um MX e um TXT, está vendo?
[01:05:37 - 01:05:38] Com o nome que você colocou ali.
[01:05:39 - 01:05:40] Aí, você põe isso.
[01:05:40 - 01:05:42] Marca para ele ser o padrão.
[01:05:42 - 01:05:42] Aqui, ó.
[01:05:43 - 01:05:47] Todo e-mail que o Malte que mandar, ele vai usar o default Mail From aqui, né?
[01:05:48 - 01:05:48] Certo.
[01:05:48 - 01:05:48] Aí, já era.
[01:05:49 - 01:05:50] Aí, ele passa aqui, ó.
[01:05:51 - 01:05:51] Porque, ó.
[01:05:51 - 01:05:53] Se eu for olhar aqui na mensagem, ó.
[01:05:53 - 01:05:54] Vamos ver o dequinho aqui, ó.
[01:05:56 - 01:05:58] Ah, aqui não.
[01:05:58 - 01:05:59] Aqui é o versão do texto.
[01:05:59 - 01:06:00] Cadê a fonte?
[01:06:02 - 01:06:02] Cara, para...
[01:06:02 - 01:06:03] Aqui, olha.
[01:06:03 - 01:06:05] Aqui, ele passou no...
[01:06:05 - 01:06:06] No expansa assim, está vendo?
[01:06:06 - 01:06:07] Isso aqui é do expansa assim, ó.
[01:06:08 - 01:06:13] E para montar o Felipe, o Felipe Programador, para montar esse parcial, esse aqui no e-mail
[01:06:13 - 01:06:13] first lá.
[01:06:13 - 01:06:14] Olha o bicho.
[01:06:15 - 01:06:15] Aí, ele vem aqui, ó.
[01:06:16 - 01:06:16] Cadê o dequinho?
[01:06:16 - 01:06:17] Olha lá o dequinho, ó.
[01:06:18 - 01:06:20] Um dequinho é o vida de ansiosa por conta do BR.
[01:06:20 - 01:06:21] E o outro dequinho...
[01:06:21 - 01:06:23] E esse outro não passou.
[01:06:23 - 01:06:23] Entendeu?
[01:06:25 - 01:06:27] Aí, você vai lá em a linha, né?
[01:06:27 - 01:06:30] Vamos supor que quando esse daqui for o mesmo domínio...
[01:06:30 - 01:06:30] Aí, ele vai passar...
[01:06:30 - 01:06:32] Ou na Amazon?
[01:06:33 - 01:06:33] Lá na Amazon.
[01:06:34 - 01:06:34] Aqui, nessa linha aqui, ó.
[01:06:34 - 01:06:37] Você vai vir no Custom Mail From.
[01:06:37 - 01:06:38] Vai clicar no Editar aqui.
[01:06:39 - 01:06:40] Vai digitar aqui.
[01:06:40 - 01:06:41] No meu caso, que eu pus CES, né?
[01:06:42 - 01:06:43] Você pode pôr qualquer nome aqui.
[01:06:43 - 01:06:44] Mailer.
[01:06:44 - 01:06:44] Qualquer nome.
[01:06:45 - 01:06:46] Aí, vai salvar aqui.
[01:06:46 - 01:06:47] Ele vai te dar essa...
[01:06:48 - 01:06:49] Esse aqui, ó.
[01:06:50 - 01:06:53] Você vai lançar no seu DNS lá o CES, né?
[01:06:53 - 01:06:55] No seu caso, aí, com esse valor aqui no MX.
[01:06:55 - 01:06:58] E o CES com esse valor aqui no SPF.
[01:06:59 - 01:07:00] No OTXT, quer dizer.
[01:07:00 - 01:07:01] Aí, ele vai validar pra você aqui.
[01:07:03 - 01:07:05] Ó, a Rose já fez o teste dela.
[01:07:06 - 01:07:07] O dela não tá em blacklist.
[01:07:07 - 01:07:08] Ela usou outro IP ali, né?
[01:07:09 - 01:07:10] O dela já não tá no mesmo blacklist.
[01:07:10 - 01:07:11] O meu teste que eu fiz...
[01:07:12 - 01:07:13] O meu não deu o link quebrado.
[01:07:13 - 01:07:14] Ela deu, né?
[01:07:14 - 01:07:16] Que é justamente o link do ver na web lá.
[01:07:16 - 01:07:17] Que o mouse que não tem.
[01:07:17 - 01:07:19] Então, isso que acontece...
[01:07:19 - 01:07:20] Quando você manda teste, acontece mesmo.
[01:07:21 - 01:07:22] Não é erro, não é bug, não é nada.
[01:07:23 - 01:07:24] Um teste não tem ver na web.
[01:07:24 - 01:07:26] E um teste não tem a subscribe.
[01:07:27 - 01:07:29] Então, possivelmente, ele vai dar uma...
[01:07:30 - 01:07:32] Uma mensagem dessa pra você também.
[01:07:33 - 01:07:33] É isso, né?
[01:07:36 - 01:07:37] Esse tipo...
[01:07:37 - 01:07:38] Esse...
[01:07:38 - 01:07:39] Isso aí não é nada?
[01:07:40 - 01:07:40] Não.
[01:07:40 - 01:07:41] Esse aqui de baixo, não.
[01:07:42 - 01:07:44] Quando você envia um teste, é assim mesmo.
[01:07:45 - 01:07:46] Porque, vamos supor só...
[01:07:46 - 01:07:49] Esse ver na web é associado com o contato.
[01:07:49 - 01:07:51] Quando eu mando um e-mail de teste pelo mouse,
[01:07:51 - 01:07:52] eu não associei com nenhum contato.
[01:07:52 - 01:07:54] Então, não tem como esse link funcionar.
[01:07:55 - 01:07:56] Aí, ele quebra mesmo.
[01:07:56 - 01:07:57] Então, esse aqui não tem problema quebrar, entendeu?
[01:07:58 - 01:07:58] Não.
[01:07:58 - 01:07:59] Esse view aqui, ó.
[01:07:59 - 01:08:00] E-mail, view.
[01:08:00 - 01:08:01] Se for esse link aqui, ó.
[01:08:02 - 01:08:03] Esse não tem problema que tá quebrado.
[01:08:04 - 01:08:05] Quando você manda teste.
[01:08:05 - 01:08:05] É padrão mesmo.
[01:08:06 - 01:08:08] Até acho que o mouse que devia tratar isso daí, né?
[01:08:08 - 01:08:09] Pra não dar problema, né?
[01:08:11 - 01:08:12] Ô, Luiz.
[01:08:12 - 01:08:12] Oi.
[01:08:13 - 01:08:15] Depois que eu faço essa alteração aí no front,
[01:08:16 - 01:08:19] e eu vou lá no registro, eu crio o SPF que ele manda aí,
[01:08:19 - 01:08:23] mas o SPF que já tem lá configurado, eu excluo ou deixo os dois?
[01:08:23 - 01:08:24] Não, você vai criar um SPF.
[01:08:24 - 01:08:26] O subdomínio você colocou lá.
[01:08:27 - 01:08:28] Ah, tá.
[01:08:28 - 01:08:29] Não é o do raiz.
[01:08:30 - 01:08:31] Tá, entendi.
[01:08:31 - 01:08:32] Entendeu?
[01:08:35 - 01:08:35] Aqui, ó, Rose, ó.
[01:08:37 - 01:08:38] Na mensagem da Rose, ó.
[01:08:38 - 01:08:38] Vamos ver.
[01:08:44 - 01:08:45] Olha lá.
[01:08:45 - 01:08:46] O IP da Rose.
[01:08:47 - 01:08:47] Tá certinho aqui.
[01:08:48 - 01:08:50] Só deu essa daqui mesmo de diferente, né?
[01:08:52 - 01:08:53] Certinho.
[01:08:53 - 01:08:54] Dá uma dedicação.
[01:08:56 - 01:08:58] Passou no The Mark.
[01:08:59 - 01:09:00] Certinho da Rose também, ó.
[01:09:04 - 01:09:06] Tá bom, deu nove, tá bom pra mandar, Rose.
[01:09:10 - 01:09:13] Acima de nove, não precisa ficar receioso, né?
[01:09:13 - 01:09:17] Mas, assim, abaixo de nove, pode ser que não chegue.
[01:09:17 - 01:09:17] Depende.
[01:09:18 - 01:09:19] Vamos posicionar a Microsoft, por exemplo, né?
[01:09:19 - 01:09:23] A Microsoft, ela vai olhar todos os detalhes do seu e-mail.
[01:09:23 - 01:09:24] Aí já é problema.
[01:09:25 - 01:09:28] Aí a gente tem que ficar esperto aí, né?
[01:09:28 - 01:09:30] Com esses pequenos detalhes aí, né?
[01:09:30 - 01:09:32] A minha base, por exemplo, vai dar a PowerTik,
[01:09:32 - 01:09:35] que acho que é um por cento, dois por cento de Microsoft só.
[01:09:35 - 01:09:37] Mas eu tento chegar ao melhor que eu posso.
[01:09:37 - 01:09:38] Mas, assim, ó.
[01:09:38 - 01:09:39] Eu não perco minha vida por causa disso.
[01:09:40 - 01:09:40] Né?
[01:09:40 - 01:09:42] Assim, o cara, infelizmente, eu vou ter que, né?
[01:09:43 - 01:09:44] A gente tem um...
[01:09:44 - 01:09:45] As pergas do caminho aí, né?
[01:09:46 - 01:09:49] Mas tentar estar acima de nove, tá tudo certo.
[01:09:50 - 01:09:51] Pessoal, aqui eu...
[01:09:51 - 01:09:52] Algumas poucas vezes na vida eu consegui dez.
[01:09:53 - 01:09:55] Às vezes dá pra pegar um dez ali.
[01:09:56 - 01:09:58] Eu consegui algumas poucas vezes.
[01:10:00 - 01:10:02] Aqui, pessoal, no teste, ó.
[01:10:03 - 01:10:03] Que eu mostrei pra vocês.
[01:10:04 - 01:10:06] Depois que você for lá e construir o e-mail,
[01:10:06 - 01:10:08] você pode enviar um teste.
[01:10:08 - 01:10:10] Pode ir pra até mais uma pessoa pra receber o teste aqui, né?
[01:10:11 - 01:10:15] Então, pessoal, os links do corpo do e-mail funcionam normal no Mount.
[01:10:15 - 01:10:18] O Mount não vai aplicar um tracking nesses links de teste, né?
[01:10:19 - 01:10:22] E também o Unsubscribe não vai funcionar.
[01:10:22 - 01:10:25] E o Ver na Web também não vai funcionar.
[01:10:25 - 01:10:28] Que eu vou mostrar pra vocês aqui esses dois tokens.
[01:10:29 - 01:10:31] Aqui, pessoal, o Mount que ele tem aqui, por exemplo, ó.
[01:10:31 - 01:10:33] Deixa eu pegar do meio da parte pra vocês verem aqui, ó.
[01:10:34 - 01:10:35] Tem uma configuração aqui nele.
[01:10:36 - 01:10:37] Só pra gente poder encerrar aqui essa aula.
[01:10:39 - 01:10:39] Aqui, ó.
[01:10:39 - 01:10:40] Eu vou em configurações do Mount,
[01:10:40 - 01:10:42] e-mail settings.
[01:10:42 - 01:10:45] Eu venho aqui no finalzinho do e-mail settings, ó.
[01:10:45 - 01:10:47] Ele me mostra essas duas caixinhas aqui, né?
[01:10:49 - 01:10:51] Onde eu colocar esse token aqui, ó.
[01:10:51 - 01:10:53] WebViewTest, tá vendo?
[01:10:54 - 01:10:56] Que é o que tava quebrado no da Rose lá, né?
[01:10:56 - 01:10:58] É um textinho que você coloca falando assim, ó.
[01:10:58 - 01:11:00] Tá com problema pra poder ver esse e-mail?
[01:11:01 - 01:11:02] Veja no Chrome daí.
[01:11:03 - 01:11:04] Em vez de ele ver no Gmail,
[01:11:05 - 01:11:08] o Maltic vai criar uma página dentro do Maltic
[01:11:08 - 01:11:10] pra mostrar o e-mail pra pessoa.
[01:11:11 - 01:11:13] Então, esse token aqui, onde você colocar ele,
[01:11:14 - 01:11:15] ele vai aparecer.
[01:11:15 - 01:11:16] Então, se eu vier no finalzinho do meu e-mail aqui, ó.
[01:11:16 - 01:11:17] Até tem aqui, né?
[01:11:17 - 01:11:19] WebViewTest, no finalzinho aqui.
[01:11:20 - 01:11:21] E o SubscribeTest, né?
[01:11:21 - 01:11:22] Então, esse aqui ele vai colocar.
[01:11:22 - 01:11:25] Caso esteja com problemas pra visualizar o e-mail, né?
[01:11:25 - 01:11:26] Clica aqui.
[01:11:26 - 01:11:28] Então, essa mensagem aqui,
[01:11:28 - 01:11:30] você vai configurar ela aqui, ó.
[01:11:31 - 01:11:31] Olha lá.
[01:11:32 - 01:11:34] Você pode vir aqui e traduzir pro português, né?
[01:11:34 - 01:11:36] Tá com problemas pra ver esse e-mail?
[01:11:37 - 01:11:37] Clica aqui.
[01:11:37 - 01:11:40] Então, o Maltic vai criar um link dinâmico pra você ali,
[01:11:40 - 01:11:43] aonde tiver essa palavrinha URL aqui.
[01:11:44 - 01:11:45] Alguma dúvida aqui, pessoal,
[01:11:45 - 01:11:47] em relação a esse WebViewTest aqui, ó.
[01:11:47 - 01:11:51] É um linkzinho especial que você coloca ali.
[01:11:51 - 01:11:54] Esse aqui, você não é obrigado a colocar, né?
[01:11:55 - 01:11:56] E também, acho que, assim,
[01:11:58 - 01:11:58] cai na queda, pessoal.
[01:11:59 - 01:12:01] Se a pessoa tá com problema pra ver o seu e-mail,
[01:12:02 - 01:12:05] significa que o e-mail tá errado, né?
[01:12:05 - 01:12:08] Então, a gente tem que ir lá e arrumar o e-mail.
[01:12:09 - 01:12:10] Se o e-mail tá errado,
[01:12:11 - 01:12:13] entenda que nem todo mundo vai ter a paciência
[01:12:13 - 01:12:15] de clicar e ver na web.
[01:12:15 - 01:12:17] O cara já vai apagar o e-mail na hora, né?
[01:12:18 - 01:12:20] Então, é um recurso que existe,
[01:12:20 - 01:12:22] mas a melhor opção é não utilizar ele.
[01:12:22 - 01:12:24] Então, o máximo possível,
[01:12:24 - 01:12:26] se a pessoa teve que clicar ali,
[01:12:26 - 01:12:27] é porque tem coisa errada.
[01:12:28 - 01:12:28] Tá bom?
[01:12:28 - 01:12:29] Essa é uma...
[01:12:29 - 01:12:30] Tem que assumir isso aí.
[01:12:30 - 01:12:31] Tem que vestir as camisas aí.
[01:12:32 - 01:12:34] Se teve que clicar no ver na web,
[01:12:34 - 01:12:35] significa que o meu e-mail tá errado.
[01:12:36 - 01:12:38] Beleza aqui, em relação ao ver na web?
[01:12:41 - 01:12:42] O meu já tava.
[01:12:43 - 01:12:43] Oi?
[01:12:44 - 01:12:46] O meu já tava configurado isso.
[01:12:46 - 01:12:47] Ah, não.
[01:12:47 - 01:12:49] Não tem problema em colocar, entendeu?
[01:12:49 - 01:12:51] Assim, eu também, às vezes, ponho,
[01:12:51 - 01:12:53] mas não é obrigado a colocar.
[01:12:53 - 01:12:55] Mas, assim, se você ver que...
[01:12:56 - 01:12:57] É aquela ideia, né?
[01:12:57 - 01:12:59] Vamos supor, se o e-mail tá arrumadinho,
[01:13:00 - 01:13:02] não tem por que a pessoa querer ver ele na web.
[01:13:02 - 01:13:03] Entendeu?
[01:13:03 - 01:13:05] Então, é um recurso que você dá,
[01:13:05 - 01:13:07] mas é um recurso que é melhor a gente...
[01:13:07 - 01:13:08] Assim, eu dou recurso à pessoa,
[01:13:08 - 01:13:09] mas eu faço do máximo possível
[01:13:09 - 01:13:10] pra que ela não use, entendeu?
[01:13:11 - 01:13:13] Mas é questão de formatar bem o e-mail,
[01:13:13 - 01:13:15] montar um e-mail menor e tudo, né?
[01:13:16 - 01:13:17] Tem um outro aqui, pessoal.
[01:13:17 - 01:13:19] Aqui é o Signature, aqui, ó.
[01:13:19 - 01:13:21] Vamos escrever ele que é mais fácil.
[01:13:21 - 01:13:22] Aqui, ó.
[01:13:27 - 01:13:29] Isso aqui não é um campo do contato, né?
[01:13:30 - 01:13:33] Ele é um token padrão do Maltic mesmo.
[01:13:33 - 01:13:35] Onde vai esse token aqui, ó?
[01:13:35 - 01:13:37] O Maltic vai substituir por esse valor que tá aqui, ó.
[01:13:38 - 01:13:39] E aqui você coloca, né?
[01:13:40 - 01:13:42] Atenciosamente Luiz, por exemplo, né?
[01:13:42 - 01:13:43] Você vem aqui e coloca...
[01:13:43 - 01:13:45] Se você pegar o from name,
[01:13:45 - 01:13:47] ele vai pegar o from name do e-mail, né?
[01:13:47 - 01:13:48] Pra colocar aqui.
[01:13:48 - 01:13:50] Ou você pode vir aqui e deixar fixo também.
[01:13:52 - 01:13:54] Também você pode vir aqui e customizar, tá?
[01:13:54 - 01:13:57] Você vem aqui e coloca uma assinatura legalzinha sua, tudo, né?
[01:14:00 - 01:14:02] Boa pergunta, viu, Felipe?
[01:14:02 - 01:14:04] Dá pra testar também isso aí, viu?
[01:14:04 - 01:14:04] Ali no...
[01:14:05 - 01:14:06] Ali no...
[01:14:06 - 01:14:09] Dentro do lugar ele vai renderizar os tokens de contato, né?
[01:14:10 - 01:14:11] Não sei se aqui ele vai renderizar.
[01:14:11 - 01:14:13] Eu tentei e-mail, eu tentei de tudo, cara.
[01:14:14 - 01:14:17] Porque tem um rodapé de compliance
[01:14:17 - 01:14:18] que a gente envia assim, olha,
[01:14:18 - 01:14:20] eu estou enviando para o e-mail
[01:14:20 - 01:14:22] luiz.gmail.com
[01:14:22 - 01:14:26] porque você se inscreveu em alguma das nossas listas.
[01:14:26 - 01:14:28] Tem um texto desse tamanho, você tá entendendo?
[01:14:29 - 01:14:30] Compliance.
[01:14:30 - 01:14:32] Daí eu queria utilizar esse mesmo texto,
[01:14:32 - 01:14:34] só que daí eu não consegui pegar de jeito nenhum
[01:14:34 - 01:14:36] o e-mail do contato.
[01:14:37 - 01:14:38] Não sei, não entendi porquê
[01:14:38 - 01:14:41] e acabei abandonando, tirando o e-mail só.
[01:14:41 - 01:14:41] Sim.
[01:14:44 - 01:14:48] Mas aqui montaria um padrãozinho mesmo, né?
[01:14:48 - 01:14:50] Mas eu acho que o campo do contato não deve...
[01:14:50 - 01:14:52] O mouse não deve processar os dados do contato aqui, né?
[01:14:53 - 01:14:53] Seria uma boa, né?
[01:14:53 - 01:14:55] Poder montar esse tipo de assinatura aí, né?
[01:14:56 - 01:14:57] Sim, exatamente.
[01:14:57 - 01:14:59] Porque facilita muito o compliance
[01:14:59 - 01:15:01] dos rodapés,
[01:15:01 - 01:15:04] que daí a gente tem que mandar um textão gigante lá.
[01:15:04 - 01:15:05] Sim.
[01:15:06 - 01:15:07] E um outro token, pessoal,
[01:15:08 - 01:15:08] que é esse daqui, olha.
[01:15:08 - 01:15:10] O unsubscribeTest.
[01:15:10 - 01:15:12] Que é esse cara aqui, olha.
[01:15:12 - 01:15:13] Nas configurações.
[01:15:13 - 01:15:15] Que é um link
[01:15:15 - 01:15:18] para a pessoa poder sair da sua lista.
[01:15:18 - 01:15:20] Esse aqui a gente é obrigado a colocar por lei.
[01:15:21 - 01:15:23] Luiz, posso não colocar?
[01:15:23 - 01:15:23] Pode.
[01:15:24 - 01:15:26] Mas, assim, de novo, né?
[01:15:26 - 01:15:27] Aqui no Brasil a gente...
[01:15:27 - 01:15:29] Sabe como é que a gente lê com a lei, né?
[01:15:29 - 01:15:31] Mas o problema maior não é nem questão da lei.
[01:15:32 - 01:15:33] Era pra ser, né?
[01:15:33 - 01:15:33] Mas não é.
[01:15:34 - 01:15:37] O problema é que se o cara quiser sair da sua lista
[01:15:37 - 01:15:39] e ele não achar o link,
[01:15:39 - 01:15:42] ele vai apertar o botãozinho ali do spam.
[01:15:42 - 01:15:44] E aí prejudica mesmo você.
[01:15:44 - 01:15:46] É melhor você deixar ali o link visível.
[01:15:47 - 01:15:49] Se o cara quer sair e que ele saia limpinho
[01:15:49 - 01:15:52] do que ele saia quebrando tudo, né?
[01:15:52 - 01:15:54] Então, assim, é...
[01:15:54 - 01:15:55] É sempre bom colocar...
[01:15:55 - 01:15:57] Jogar justo, vamos dizer assim, né?
[01:15:57 - 01:15:57] Deixa ali o link.
[01:15:58 - 01:15:58] O cara quer sair.
[01:15:58 - 01:15:59] Ô, amigo, por favor.
[01:16:00 - 01:16:01] Você não quer mais receber...
[01:16:01 - 01:16:02] A Rose.
[01:16:02 - 01:16:04] Rose, a Rose não quer mais receber meus e-mails.
[01:16:05 - 01:16:05] Você fala, Rose, pelo amor de Deus,
[01:16:05 - 01:16:07] aperta aí esse botão aqui, ó.
[01:16:07 - 01:16:08] Não aperta o outro, não, né?
[01:16:09 - 01:16:10] Então é uma questão, assim, de...
[01:16:10 - 01:16:12] Apesar de ter a parte da lei,
[01:16:12 - 01:16:15] mas para a reputação de vocês,
[01:16:16 - 01:16:18] ele também é importante, tá?
[01:16:18 - 01:16:20] Então esses dois tokens aqui, ó.
[01:16:20 - 01:16:23] Eles são importantes se você vai configurar eles aqui, né?
[01:16:23 - 01:16:25] Esse aqui, esse aqui e o assinatura também.
[01:16:26 - 01:16:27] O assinatura, pessoal,
[01:16:27 - 01:16:29] o mouse tem uma questão aqui que é a seguinte.
[01:16:30 - 01:16:31] A gente conversou, né,
[01:16:31 - 01:16:33] no começo da aula de configuração
[01:16:33 - 01:16:34] sobre o Mailer Zalner, né?
[01:16:34 - 01:16:35] O dono do contato.
[01:16:36 - 01:16:38] Então vamos supor que eu pego um contato aqui,
[01:16:38 - 01:16:39] eu pego a Rose
[01:16:39 - 01:16:42] e eu coloco que a Sara é a dona da Rose.
[01:16:43 - 01:16:45] Então, se eu boletar aqui, ó,
[01:16:45 - 01:16:46] Mailer Zalner,
[01:16:47 - 01:16:48] todo o e-mail que o Maltic for mandar,
[01:16:48 - 01:16:49] todos eles,
[01:16:49 - 01:16:50] todos os e-mails que o Maltic for mandar,
[01:16:51 - 01:16:53] todo mundo vai receber como Luiz,
[01:16:53 - 01:16:54] que é o padrão aqui,
[01:16:54 - 01:16:56] mas a Rose vai receber como Sara,
[01:16:57 - 01:16:59] porque eu estou informando para o Maltic
[01:16:59 - 01:16:59] que é para ele,
[01:17:00 - 01:17:02] caso o contato tenha um proprietário,
[01:17:03 - 01:17:05] é para usar os dados do proprietário
[01:17:05 - 01:17:06] como remetente, né?
[01:17:06 - 01:17:08] Então é uma opção global.
[01:17:08 - 01:17:09] E aqui também, né?
[01:17:10 - 01:17:11] Caso você habilite aqui, ó,
[01:17:12 - 01:17:14] como eu estou pegando dinamicamente aqui o From, né?
[01:17:15 - 01:17:16] Então todos os e-mails,
[01:17:17 - 01:17:19] o From vai ser Luiz Eduardo, né?
[01:17:20 - 01:17:21] No caso da Rose,
[01:17:21 - 01:17:23] que o proprietário da Rose é a Sara,
[01:17:23 - 01:17:24] o From aqui vai ser Sara.
[01:17:25 - 01:17:27] Então eu posso montar uma assinatura padrão aqui,
[01:17:27 - 01:17:29] mas se eu deixar esse token aqui,
[01:17:29 - 01:17:32] esse tokenzinho Pipe FromName Pipe,
[01:17:33 - 01:17:36] o Maltic vai verificar quem é o remetente do e-mail
[01:17:36 - 01:17:38] e vai usar o nome desse remetente
[01:17:38 - 01:17:39] aqui na assinatura,
[01:17:39 - 01:17:41] para não ficar um e-mail da Sara
[01:17:41 - 01:17:43] com o From do Luiz, né?
[01:17:43 - 01:17:44] Fica...
[01:17:44 - 01:17:46] Quem mandou foi a Sara,
[01:17:46 - 01:17:47] aparece o nome da Sara,
[01:17:47 - 01:17:48] mas no corpo do e-mail,
[01:17:48 - 01:17:49] na assinatura lá embaixo,
[01:17:49 - 01:17:50] está o meu nome.
[01:17:50 - 01:17:51] Aí fica estranho, né?
[01:17:52 - 01:17:53] É bom não acontecer isso.
[01:17:54 - 01:17:55] Então é uma maneira que o Maltic
[01:17:55 - 01:17:56] tem de deixar o e-mail mais dinâmico,
[01:17:57 - 01:17:57] tá bom?
[01:17:59 - 01:17:59] Pessoal,
[01:17:59 - 01:18:00] alguém tem alguma pergunta aqui
[01:18:00 - 01:18:02] em relação ao...
[01:18:02 - 01:18:04] Esse FromName,
[01:18:04 - 01:18:06] ele vai usar o nome...
[01:18:06 - 01:18:08] Do remetente.
[01:18:08 - 01:18:10] O nome do atual enviar o e-mail, né?
[01:18:10 - 01:18:11] Isso.
[01:18:11 - 01:18:11] Primeiro.
[01:18:11 - 01:18:12] Isso aqui.
[01:18:13 - 01:18:13] Agora,
[01:18:13 - 01:18:15] caso você delete o Owner,
[01:18:15 - 01:18:17] ele vai usar o nome do Owner,
[01:18:17 - 01:18:17] entendeu?
[01:18:18 - 01:18:19] Sim.
[01:18:20 - 01:18:21] Beleza aqui então, pessoal?
[01:18:26 - 01:18:27] Nenhuma pergunta aqui?
[01:18:28 - 01:18:28] Na próxima aula,
[01:18:28 - 01:18:30] a gente vai falar sobre estágios,
[01:18:30 - 01:18:30] tá bom?
[01:18:31 - 01:18:32] Então vamos dar aquela pausadinha
[01:18:32 - 01:18:34] esperta aqui de cinco minutinhos,
[01:18:34 - 01:18:36] e aí a gente...
[01:18:36 - 01:18:38] A gente volta aqui, tá bom?
[01:18:38 - 01:18:39] No próximo link ali.
[01:18:40 - 01:18:40] Beleza.
[01:18:42 - 01:18:43] Um abraço, pessoal.
[01:18:43 - 01:18:44] Até daqui a pouquinho.
[01:18:44 - 01:18:45] Até daqui a pouco.
[01:18:45 - 01:18:47] Já postei o link no grupo lá,
[01:18:47 - 01:18:49] mas eu vou dar um ok de novo nele lá, hein?
[01:18:51 - 01:18:51] Valeu.

---

## 📄 Transcrição Integral Contínua

Pessoal, aquele mesmo esquema de sempre, tá? Quem tiver alguma dúvida aí, fica à vontade aí pra perguntar, tá bom?
A gente viu na aula passada, né, as questões aqui do e-mail, as questões mais técnicas, né, vamos dizer assim, né, como agendar o e-mail, como publicar, se publicar, como é que o Mauro que trata o e-mail e tudo, né, aquela Bia avançado, o tipo do e-mail, né, hoje eu vou mostrar pra vocês mais algumas coisas de e-mail aqui,
que também é importante saber.
Acho que todo mundo que já montou um e-mail no Mauro, né, a gente já acabou montando aí algum e-mail no Mauro.
O Mauro, pessoal, ele, ele, no corpo do e-mail aqui, ele permite um grau de customização.
Eu acho que hoje, toda plataforma de e-mail permite que você venha aqui e insira um token, né, você insira aqui um, uma, um trechinho de texto,
é o nome do contato, uma, um, algum campo que você tem ali, né, e o Maltic não é diferente.
Só que no mundo do Maltic, é, é um pouquinho mais chatinho de fazer, né, o tokenzinho dele, né, mais ou menos ali o que a gente acaba fazendo no N2N também,
pra poder pegar os campos dinâmicos ali que vêm na informação pra gente, né.
Aqui no Maltic, pessoal, o token do Maltic, ele é feito aqui com, com chaves, né, ó, então eu vou fazer uma chave aqui,
e ele começa com o Contact Field.
Uma coisa importante é que no Maltic 3, até o Maltic 3, no Maltic 3.1, ele defasou o token Lead Field.
Então a gente escrevia Lead Field e e-mail, pra poder pegar o e-mail do cara, né, do Maltic 3.1 pra frente, virou Contact Field, né,
e gerou um bait transtorno, porque quem tinha muito e-mail configurado, os e-mails pararam de funcionar, tinha que ir lá e tinha que editar,
mas é Contact Field, tá, gente?
Então, uma vez que você abriu aqui a chave, escreveu Contact Field igual,
você vai colocar o nome de um campo aqui.
E aqui, ó, deixa eu mostrar pra vocês aqui um truquezinho.
Aqui nos campos do Maltic, né.
Quando a gente, lá na aula que a gente criou o campo, então a gente foi lá, criou alguns campos, né,
eu criei aqui o campo Grau, por exemplo,
esse pseudônimo aqui, ó, é ele que eu uso nos meus tokens.
Então, se eu quiser colocar no corpo do e-mail qual é o grau do contato,
eu vou vir aqui e escrever, ó, Grau, ó lá.
Então, fica Contact Field igual a Grau.
Aonde tiver esse textinho aqui, pessoal, o Maltic vai substituir e colocar qual que é o grau do contato.
Ele vai buscar no banco de dados.
Na hora que ele for mandar o e-mail pro Vinícius,
ele vai no banco de dados e vai falar qual que é o grau do Vinícius.
Ah, é o nível 1.
Então, ele vai escrever no e-mail aqui nível 1, né.
Então, por exemplo, não, o Vinícius poderia, eu poderia vir aqui e montar uma linha do meu e-mail assim.
É, você que chegou no grau.
Aí vai vir um token LIA, ó lá.
Então, ele vai, na hora que o Maltic for compilar esse e-mail, né,
ele vai colocar, ó, você que chegou no grau,
aí ele vai, pra cada um dos contatos, vai verificar qual que é o grau do custódio,
qual que é o grau do Vinícius, qual que é o grau do Tiago.
E aí ele vai colocar o grau correspondente ali.
Tudo certo aqui, pessoal, em relação ao token?
Como é que funciona esse token aqui?
Aí, o que acontece?
Sim, sim, sim.
Era justamente ele aqui no grau, não tem, né?
Não tem.
No legacy dele, a pessoa vê a etiqueta, né?
Aí eu digo, como é que a gente sabe o que é que tem que colocar aí?
Eles estão trabalhando pra poder voltar aqui um atalho ali pra gente, né?
Mas faz falta, né?
Eu, eu particularmente...
É, que geralmente você...
Faça a colinha ali, né?
Faça uma colinha dos tokens que eu mais uso ali, né?
Você vai pegar os nomes dos campos aqui, né?
Pra poder colocar lá.
Só que daí, pessoal, é...
Acontece muito o seguinte.
E se o Adonis não tem o grau?
Vai ficar...
Você que chegou no grau vazio, não vai preencher nada, certo?
Eu posso vir aqui, ó, e colocar um pipe.
Pipe é aquela...
Aquele travessão, sabe aquele caractere que é um travessão?
Fica do lado do shift no teclado ali, né?
Ó, e aí eu posso colocar um teste aqui, por exemplo, ó.
Vamos supor, se é um grau...
Você que chegou no grau...
É...
No grau zero.
Então, o que acontece?
Se o Vinicius tem grau, o Maltico vai preencher o grau do Vinicius.
Se o Vinicius não tem grau, o Maltico vai pôr o zero no lugar ali, ó.
Então, é uma maneira que você tem que tratar campos que estão vazios, né?
É lógico que você vai colocar uma informação ali que faça sentido, né?
Assim, de...
É...
Por exemplo, se eu...
Ah, eu vou começar o meu e-mail aqui, por exemplo, ó.
Olá.
Não, olha lá.
Olá.
Vou pegar o token aqui.
Contact Field.
Igual First Name.
E eu não tenho o nome do contato.
Né?
E eu vou fazer o quê?
Eu vou chamar ele de Malticiano.
Né?
Que é o nome horrível que o Maltico dá pra quem...
Dava, né?
Pra quem trabalhava com...
Quem era uma pessoa que participava da comunidade Maltic, né?
Então, se eu tiver o nome do Vinicius, ele vai colocar...
Olá, Vinicius.
Agora, vamos supor que chegou ali o Tiago...
E eu não tenho salvo lá o nome do Tiago.
Na hora de mandar o e-mail pra ele, vai...
Vai ficar...
Olá, Malticiano.
Né?
Ficou uma coisa...
Misturou Maltic com Marciano.
Ficou estranho, caramba.
Ô, Luiz, me tira uma dúvida.
Hum?
Por exemplo, se eu não tiver esse Contact Field, por exemplo, se for vazio, tem uma condicional,
tipo algo...
Tipo um if...
Se não tiver outra frase, em vez de você chegou no grau, já que não tem aquilo, por
exemplo, deixaria vazio, ou você não tem...
Existe esse if?
É.
Antigamente, eu podia instalar um plugin que ele adicionava mais condições pra gente
no Twig, que é o cara que renderiza isso aqui, sabe?
Mas no Maltic 4, no Maltic 3 pra frente, eles cortaram isso daí.
Não tem mais como fazer essas condições.
Eu posso montar no template, não tem a nível do Maltic, entendeu?
Ah, entendi.
Mas eu posso montar no template.
No template, ele processa no back-end daí, de uma outra maneira que não é esse do corpo
do e-mail, né?
Então no template dá, mas é...
Faltou, né?
Faltou ter essas condicionais aí, né?
Fazer...
Você diz, em vez de fazer só um...
Esse daqui, né?
Fazer um if lá em cima, né?
Exatamente.
Porque aí a gente tem a opção de adicionar, caso não tenha dentro do field lá um valor,
né?
Mas, por exemplo, se eu não quiser colocar a frase inteira, né?
Sabe?
Deixa eu...
Deixa eu colocar você aqui, ó.
Ô Luiz, posso fazer um comentário aqui?
Pode falar.
Com a vontade.
Legal.
Eu tenho utilizado bastante o que você acabou de colocar aí, conteúdo dinâmico, cara.
Que aí, por exemplo, eu fiz...
Ah, até ajudei um amigo meu com um infoproduto, e de acordo com a dor do lead, ao invés
da gente criar vários e-mails, o que eu fazia?
Só aquele bloquinho eu colocava, olha, se você quer vender mais...
E aí a cópia ali, enfim.
Então aí a gente fazia com os conteúdos dinâmicos.
Cara, funciona muito bem, eu achei bem legal mesmo.
Aqui o...
Legal, legal, interessante.
Aqui, Tiago, aqui nesse corpo, ó, eu não tenho como fazer esse if, entendeu?
O Mafia eu vou ter esse cara aqui, né?
De ele poder fazer esse pipezinho pro campo vazio.
Mas eu tenho esse componente aqui, ó.
Eu tô com um componente texto, né?
Tá vendo aqui, ó?
Que é esse componente texto padrão aqui do Maltic.
E eu tenho esse cara aqui de baixo, ó, que é o conteúdo dinâmico, tá vendo?
O conteúdo dinâmico, ó, eu arrasto ele, ele vai criar um novo bloquinho de texto pra mim.
Aqui, ó, ele tá perguntando o padrão, conteúdo padrão.
Então imagina que eu vou criar um conteúdo padrão aqui que vai escrever teste, certo?
Meu conteúdo padrão vai escrever teste.
Eu ponho no novo aqui, ó.
O Maltic deixa eu escrever mais alguma coisa.
Então, obrigado por ser aluno da Universidade Maltic.
Aí, ele permite que eu faça um filtro aqui, ó.
Eu posso pegar um campo do contato.
Imagina que você tem um campo aqui, um campo boleano, que seja, sabe?
Um campo sim ou não.
Então, vamos supor assim, é...
Vamos pegar o...
Aqui, ó.
Vamos supor que seja um campo boleano simples.
Acho que não tem nenhum campo boleano simples aqui.
Vou mostrar pra vocês.
Só tem campo...
É, não vou ter.
Imagina que seja um campo boleano.
Se for igual a true, por exemplo, aqui, ó.
Ele vai mostrar...
Ele vai mostrar essa variação aqui, ó.
A variação 1.
Certo?
Se o campo for true.
Aí, eu posso vir aqui, ó.
E criar mais uma variação.
Se o campo for falso.
Ah, perfeito.
Isso aí resolve, então, essa questão do valor que eu gostaria que fosse diferente, no caso.
Isso.
Muito legal.
Legal.
Você não tem dentro do bloquinho, né?
Mas tem um outro bloco inteiro que daí faz isso pra você.
Entendi.
Perfeito.
Imagina que no caso da pontuação mesmo, né?
Então, se o cara tiver um ponto, ele vai escrever isso daqui.
Se o cara tiver 10 pontos...
Vamos pegar o ponto de novo aqui, ó.
Olha lá.
Maior...
Se ele for maior ou igual a 10 pontos, o Maltic vai renderizar essa variação 2 aqui.
Agora, se ele não é nem maior que 10 e nem igual a 1, o Maltic vai mostrar o padrão pra ele.
Entendeu?
Que você pode, inclusive, deixar o padrão vazio pra não mostrar nada no lugar daí, né?
Perfeito.
Não, isso aí já resolve a minha dor, cara.
Maravilha.
E assim, a customização, né?
Que nem o Vinícius falou, né?
Assim, a customização que é infinita pra você, entendeu?
Por exemplo, o cara, ele não é meu aluno, é o padrão, por exemplo.
Agora, ele é aluno, mas ele é aluno do quê?
Ele é aluno do Maltic?
Eu posso pôr um testinho pra ele.
Olha, pra incrementar o curso do Maltic, não sei o quê, não sei o quê, não sei o quê.
O cara é aluno do curso do N2N?
Olha, pra você que é aluno do curso do N2N, eu estou disponibilizando o curso do Maltic.
Se o cara for aluno do Maltic, olha, pra você que é aluno do Maltic, eu estou disponibilizando o curso do N2N.
Mas ele fica, a minha copy fica no padrão ainda, entendeu?
Isso aqui é muito louco.
Entendi, Luiz, perfeito, perfeito.
Então, tem, né?
Tem essa questão.
Além de você ter a tag, pessoal, então, aqui, ó, a tagzinha, né?
Aqui, pessoal, qualquer campo do Maltic que você tem aqui, você vai poder exibir aqui, tá?
Nesse campo aqui, tá bom?
Nesse formato, né?
Contact Field igual o nome do campo, né?
Caso esse campo aceite um valor vazio, você pode pôr um pipe e pôr um valor padrão pra ele.
Beleza aqui, pessoal?
É, uma outra coisa que é importante também, e aqui no grau, né?
É importante a gente mostrar.
Cadê aqui, ó?
Não, no grau, não.
Pegar um campo data, né?
O campo data, pessoal, ele vai sair no formato que está configurado lá no formato americano, né?
Por mais que você coloque o seu Maltic pra exibir data no formato brasileiro aqui, por exemplo,
na hora de sair, ele vai sair no americano, tá bom?
Tem alguns plugins que permitem que você customize isso.
Mas aí cai naquela, né, de...
Eu não gosto muito de plugin em áreas muito críticas.
Vamos supor, enviar um e-mail é uma área crítica, né?
Porque se der um pau no plugin, o meu Maltic perde totalmente a existência dele, entendeu?
Então, assim, é uma coisa que eu digo pra vocês é o seguinte.
Evitar o máximo possível de customizar nesse sentido, assim, sabe?
De, ah, será que é importante mesmo o formato da data, entendeu?
Colocar em risco, né, a operação inteira do Maltic só por causa de um formato de data.
Então, assim, é...
Ficar um pouco atento aí, tá bom, pessoal?
Nessa questão aqui.
Então, campo numérico, campo texto, qualquer tipo de campo funciona normalzinho.
Mas se você for com um campo data, lembra que vai ter isso daí.
Ô, Luiz, daí, o que que eu faço aqui, cara?
Eu utilizo um conversor que eu fiz.
Depois eu disponibilizo, se vocês quiserem.
Que ele transforma o Markdown num template já padrãozinho que eu mando pras minhas coisas aqui.
Que daí eu não preciso ficar interagindo muito com o editor de...
Com o editor aí do Maltic.
Então, ele gera o HTML, eu abro ele em modo código, colo lá e tô convivendo bem, muito bem com isso daí.
Existe alguma marcação, algum token em que eu posso fazer conteúdo dinâmico
sem precisar arrastar aquele quadradinho que você acabou de arrastar ali?
É, o do e-mail não.
O do e-mail é só ali mesmo.
O modo do e-mail funciona.
O que tem de conteúdo dinâmico e que tá meio bugado...
Funciona mais ou menos, mas tá meio bugado é o conteúdo dinâmico da web, né?
Você vai ver aqui, ó, esse conteúdo dinâmico aqui.
Mas o do e-mail é só no editor ali mesmo que ele vai funcionar.
Eu não consigo fazer como se fosse um if naquele...
Igual aquelas...
Aqueles sistemas de template que eu tenho de PHP, outras linguagens.
Eu coloco um if, isso aí eu não consigo ainda, né?
Como eu tenho com eles, né?
Antigamente tinha um plugin que o Maltic usava o Twig pra poder fazer o template dele.
Aí como saiu fora o Twig, aí ele não faz mais, entendeu?
Não tem mais essa...
Tá bom, obrigado.
Aí, pessoal, é...
Aqui também é importante mostrar um truque que o pessoal que monta e-mail faz muito, e eu gosto pra caramba.
O Maltic 4, ele permitiu que você crie um campo testear...
A gente chegou a ver esse campo lá na aula de criação de campo, né?
Eu falei disso também, mas é bom reforçar aqui, ó.
Um campo área de texto, eu poderia marcar essa opção aqui, ó.
Permitir HTML, tá vendo?
Se você criar um campo de texto e você permitir o HTML nele, por API ou alguma integração que você fizer, você já pode salvar, deixar pronto ali um snippzinho de texto.
Então, vamos supor que você quer salvar ali um HTML padrão pra esse contato aqui.
Então, toda vez que o Maltic mandar um e-mail pra esse cara, você quer colocar esse HTML ali embaixo.
Você quer injetar já esse código no e-mail.
Então, vai funcionar da mesma maneira que um campo comum aqui, né?
Só que ao invés dele exibir aqui só o nome do Luiz, ele vai exibir um HTML inteiro aqui dentro.
Então, você pode montar um trecho inteiro do e-mail ali.
E isso aí também permite uma customização maior.
Não digo nem uma customização, né?
Assim, uma padronização do seu e-mail.
Pra você poder injetar snippets específicos de e-mail.
Imagina só, por exemplo, que o Vinícius, quem atende o Vinícius é a Sara, por exemplo.
O Maltic tem como fazer isso, daqui a pouco eu vou explicar pra vocês.
Mas imagina que é a Sara que atende o Vinícius.
Eu posso criar um campo customizado chamado assinatura do consultor.
Então, é um campo do tipo testiário, chamado assinatura do consultor, que permite HTML, né?
Através da API, por exemplo, através de alguma integração, eu vou pegar lá a assinatura do e-mail da Sara,
que é uma assinatura HTML, e-mail, então o nome dela, o telefone dela, igualzinha do e-mail dela.
E eu vou imputar isso aqui no Vinícius.
E aí, todo e-mail que eu fizer, eu vou vir aqui no finalzinho do e-mail aqui, por exemplo,
e eu vou colocar o contact field, opa, não abri a chave ali,
igual assinatura do consultor.
Então, o Maltic vai fazer o quê?
Ele vai escrever o e-mail, e no finalzinho vai colocar a assinatura, igualzinha a assinatura da Sara,
porque eu injetei ela especificamente no Vinícius.
Então, pode ser que, no caso do Tiago, ele não tenha nenhum consultor, por exemplo.
Então, pode ser que o Tiago, para ele, não venha assinatura, o campo está vazio,
eu não pus a barrinha lá, então eu quero que não apareça nada nesse trecho do e-mail,
fique vazio mesmo, né?
Mas como o Vinícius preencheu o campo do Vinícius,
ele vai receber essa assinatura como se fosse a Sara mandando o e-mail para ele, entendeu?
Então, tem muita gente, pessoal, que faz assim, um dos cases que eu achei mais legal
aqui nisso daqui, é para poder fazer recomendação de produto.
Então, o cara tinha um botzinho lá do Enanto N, nem era Enanto N, eu acho,
acho que ele usava o make, antes e depois, ele usava o integromate, né?
Antes que era o integromate, depois ele veio para o Enanto N,
que pegava lá a recomendação do Vinícius, pegava aquele HTML e salvava no contato, né?
Então, toda vez que ele mandava um e-mail para o Vinícius,
ele mandava aquela mesma recomendação dele, né?
Então, estava, vamos dizer, estava pré-definido a recomendação ali do Vinícius.
Então, todo e-mail que saia para o Vinícius e ia aquele trechinho de recomendação de produto para ele.
Então, é uma maneira que você tem aí de dar um bypass no mount, né?
O mount não tem isso aí, infelizmente, né?
De você buscar uma informação, fazer esse tipo de racionamento,
mas eu posso já deixar meio pré-salvo ali no banco de dados.
Beleza?
Aqui, pessoal, essa parte aqui de você poder criar um campo e inserir o HTML nele,
isso aqui é importante também, porque isso aí ajuda muito a estratégia, né?
Assim, esse grau de customização, né?
Imagina, por exemplo, que eu quero customizar, não é customizar, né?
Eu quero padronizar trechos específicos do e-mail.
Essa aqui é praticamente a única alternativa que você tem para fazer isso no mount, né?
Ou você faz por conteúdo dinâmico, ou você faz por aqui, né?
Por aqui você pode ir em um grau ainda maior, né?
Cada contato pode ter o seu.
No conteúdo dinâmico aqui, ó, que a gente montou,
eu vou filtrar aqui, né, alguma informação do contato.
Se ele entrar em alguma variação que eu defini aqui,
ele vai preencher o e-mail, né?
Esse parágrafo aqui, ele vai ser exibido aonde está esse conteúdo dinâmico aqui.
Se eu não preenchi nada, se eu não faço parte de nenhuma variação aqui,
ele vai me exibir o padrão.
Alguma dúvida aqui?
A Rose, o Thiago?
É, essa parte aí, fecha um pouquinho aí essa tela.
Não, aquela, lá no campo, onde você colocou.
No meu não aparece esse negócio aí, permitir HTML, não.
Isso, é só no mount 4.
Ah, o meu está no 4, mas é 4.2.2.
No campo área de texto não aparece?
É o último campo aqui, ó.
Texte área.
Peraí, peraí.
Área de texto?
Isso.
Ah, apareceu.
É o campo área de texto.
Tá aí no, antes.
Ah, entendi.
O Felipe perguntou se você pode usar o token e o pipe no campo assunto.
Nunca testei, Felipe.
Se você puder depois fazer o teste para poder...
Joga no grupo lá, se deu certo.
Seria legal também, né?
Você pode organizar o...
Vou fazer esse teste agora.
Dá para usar o token lá, né?
Porque eu acabei de disparar um...
Sim, eu acabei de disparar o first name lá numa lista de 8 mil e-mails.
Daí pode ter alguém que não tem o nome cadastrado lá.
Daí eu vou testar isso agora.
Daí fica...
Aí você põe lá um...
Você não põe mal, Tiziano, né?
Puta, eu tenho uma raiva disso aí.
O Dico eu pude parar de usar.
É, o Dico eu pude parar de usar isso, cara.
Eu erguei uma opção.
Eu falei, obrigado, Deus.
Passava vergonha, cara.
De ter que mandar e-mail mal, Tiziano, para os outros.
No Meetup lá também, né?
Tinha lá o...
O Maltzian.
A Débora está aí?
Ô, Débora, ainda usa...
Ainda usa Maltzian?
Em algum lugar no Maltzki?
Ou eles...
Ou...
Quero na real lá e pararam com isso aí.
Bah, confesso que eu não sei isso daí, cara.
Era o nome que eles tinham, né?
Quando mandava e-mail.
A gente fala...
Fala no chat, mas nas comunicações oficiais eu não lembro.
Ainda fala o Maltzian ainda?
Mas é um...
Cada termo, né?
Como é que seria o Maltzian, né?
Seria o...
Integrator...
Integration, né?
Uma coisa...
Mas aqui, pessoal, ó.
Então, ficou fixado para vocês, né?
Se eu tiver o campo, o valor no campo, ele exibe.
Se eu não tiver o valor no campo, eu não exibo.
Num caso, onde eu não quero mostrar mesmo, vamos supor, assim, ó.
Pra mim, tudo bem.
O campo ficar vazio.
O meu e-mail não vai ficar parecendo que faltou alguma coisa.
Que nem o caso do assunto do Felipe, né, Felipe?
Vamos supor.
Olá?
Tudo bem?
Beleza.
Dá pra enganar, né?
Assim, a vírgula vai ficar um pouquinho mais pra frente, sim.
Mas dá pra enganar.
Mas às vezes fica feio, né?
Aqui no caso aqui do grau, por exemplo.
Você que chegou no grau e vazio...
Que grau que é isso, né?
Assim, o cara vai achar...
Chegou no grau de tomar uma, né?
Fica...
Mas não é, né?
Que eu tô mostrando aqui, né?
Eu quero mostrar uma informação pra ele, né?
E você que chegou no nível...
Que nível, né?
Assim, no nível 1, nível 2, né?
O Érico Rocha tá usando esse campo de faixa, né?
Eu tava vendo esses dias...
Eu comentei...
Eu citei o nome Érico Rocha na sala da minha casa.
O meu Android TV ouviu...
Do nada, brotou um comercial do Érico Rocha
faixa preta no YouTube.
Falei, caramba, bicho.
O negócio tá ficando legal mesmo, né?
Assim, não tá num nível que você não acredita.
Um outro que eu recomendo que vocês façam o teste...
Abre o aplicativo do Mercado Livre...
E fala alguma coisa.
É questão de segundos.
Vai notificar pra você aquilo que você acabou de falar.
Mas assim, no caso ali do Érico Rocha, né?
O cara que tem lá o grau faixa branca...
Faixa amarela, faixa ponta verde...
Agora, o cara que não tem faixa nenhuma...
Ele podia mostrar aqui, né?
A faixa iniciante ou o padrão ser branco mesmo, né?
Por isso, pessoal, que na aula de criação de campo aqui...
Eu comentei com vocês que dependendo do que vocês forem fazer...
É interessante pôr um valor padrão no campo, né?
Principalmente se for um campo que você vai usar no corpo do e-mail.
Nem todos os campos que eu crio, eu coloco aqui no corpo do e-mail.
Não precisa, né?
Geralmente não precisa.
É dinâmica, de novo, né?
Aquela mesma coisa que eu falo toda aula.
Não é porque tem que eu vou usar, né?
Mas é uma questão dinâmica, sim.
Mas às vezes...
Ah, Luiz, eu nunca vou colocar grau no corpo do e-mail.
Então, beleza.
Não tem problema.
Mas quando eu for pensar num campo...
Verifica, assim, ó...
Existe a possibilidade de eu escrever esse valor no corpo do e-mail?
Existe.
Então, eu preferencialmente vou pôr um valor padrão nele.
Para que o meu corpo do e-mail não fique faltando coisa, né?
E também, pessoal, para você poder organizar o seu banco de dados.
A gente conversou, né?
Naquela aula do campo boleano.
Eu tenho o verdadeiro, o falso e o nulo, né?
O nulo não é falso.
O nulo que significa que ninguém preencheu nada ainda.
Ele pode preencher como verdadeiro ou com falso.
Mas o nulo não...
Está aí o Felipe, que é o...
Trabalha com programação, né?
O nulo está ali.
Ele é um valor também, né?
Eles inventaram uma marca lá para justificar.
Fizeram um pipitinho lá e nulo não é nada.
Nulo não é nada.
E, assim, vamos supor assim, ó...
Você é cliente, sim ou não?
Então, tem quem é cliente, tem quem não é cliente.
O cara que é nulo, ele não respondeu.
É diferente, né?
Eu não posso nem dizer que sim, nem dizer que não, né?
Então, é bom considerar isso aí, tá, gente?
Aqui na hora de montar o campo também.
E se for um campo mais textual, assim, você vai poder vir aqui
e colocar no corpo do texto.
Uma pergunta que eu sempre vejo,
que eu sempre, assim, nas consultorias,
e o pessoal é muito curioso para perguntar as coisas, né?
Luiz, tem limite de campos que eu posso colocar?
Não tem.
Isso aí deixa o e-mail mais lento?
Não deixa.
Porque o módico não vai carregar cada campo individualmente.
Vai carregar o contato e já está carregando uma vez e carrega tudo, né?
Então, não tem problema de você utilizar 10 tokens no e-mail.
E aí, pessoal, cai naquela também do motivo de você querer colocar um token ali.
Não é porque você colocou muito token que o seu e-mail está customizado.
Porque, às vezes, o token que você colocou é tão óbvio, vamos dizer assim,
que não transfere nada, né?
Mas é legal, hoje em dia, você customizar o e-mail.
Esse conteúdo dinâmico, né?
Que o amigo perguntou ali naquela hora.
Isso aqui é muito legal.
Então, imagina que eu vou montar um e-mail
para divulgar a Universidade Maltic
e ali, na hora que eu for falar o preço, né?
Eu vou colocar, olha, se você é cliente da PowerTIC,
você não precisa pagar o curso, por exemplo, né?
Dando um exemplo, assim, de uso.
Se o cara já fez algum curso meu,
ou se por algum motivo ele já tem...
Eu tenho um campo no meu Maltic que é o conteúdo premium.
É um boleano.
Então, ali, eu tenho aquilo para poder customizar mesmo, né?
Para saber quem tem, quem não tem, né?
O meu sistema pela API informa o Maltic
para nas comunicações eu saber para quem que eu mando, né?
E quem é cliente ativo também eu tenho lá.
Quem é cliente cancelado também eu tenho lá.
E, assim, eu posso...
Eu não posso colocar isso no corpo do e-mail,
mas eu posso usar isso aqui como um valor de conteúdo dinâmico, né?
Então, fica aqui, tá, pessoal?
A dica para vocês, tá?
Esse conteúdo dinâmico aqui, ó.
Ele tem no Maltic sem o Grapes também.
Ele tem lá esse comandinho aqui do conteúdo dinâmico, né?
Mas é um item essencial, assim, de uso, tá?
E eu recomendo muito que vocês façam isso daí, tá bom?
Essa parte aqui de conteúdo dinâmico.
Uma coisa que eu não sei no Maltic 4, porque até então eu nunca consegui utilizar,
e até bom ver com vocês, depois a gente tem um grupo lá para a gente poder fazer mesmo o teste aí,
como cada um que usa uma versão do Maltic,
salvar uma URL no campo e colocar essa URL dinamicamente aqui no Maltic.
Depois que a gente puder fazer esse teste aí, né?
Então, vamos supor que eu quero salvar uma URL específica para o Vinícius,
uma imagem que é específica do Vinícius, né?
Para saber, porque até então o Maltic não deixava fazer isso.
Depois que a gente puder fazer o teste, então a gente mesmo faz o teste ali,
que é uma questão também legal aí de pegar.
Pessoal, alguém tem algum comentário aqui em relação ao envio do e-mail?
A construção do corpo do e-mail?
A gente vai ter uma aula no módulo só de design de e-mails,
onde a gente vai mostrar para vocês como é que é o responsivo,
a gente vai usar os editores por aí, né?
Hoje é só mesmo, tecnicamente, como que eu construo um e-mail no Maltic, né?
Alguém tem alguma dúvida aqui?
Eu posso arrastar um botão.
Não é lá o botão mais bonito do mundo, mas é um botão, gente.
Olhando assim, o cara vai e vê que é um botão.
Nossa, olha, é um botão.
É ali que eu devo clicar, né?
Não esquece.
O Felipe deve conhecer esse livro aqui, né, Felipe?
Eu sempre falo nas aulas.
Esse aqui, ó.
Sim, conheço.
Esse é o clássico dos clássicos, né?
Ali ele fala, né?
Assim, olha, gente.
Faça com seus botões se pareçam com botões, né?
Para a pessoa poder clicar.
Outra coisa importante também de falar aqui, pessoal,
uma dica que eu dou para vocês.
Um dos primeiros artigos que eu criei na Power Tic de Maltic foi sobre imagem.
Então, aqui no Grapes, né?
Eu posso vir aqui e subir uma imagem, né?
Olha, deixa eu vir aqui e pegar uma imagem.
Essas imagens aqui já são do Maltic mesmo, né?
Só que acontece.
Eu, particularmente, recomendo que vocês não enviem imagens para o Maltic.
Por um motivo assim.
Imagina que o Felipe mandou 8 mil e-mails.
Ele comentou aqui.
Ele mandou 8 mil e-mails.
Vamos supor que o Felipe tem uma taxa de abertura aí de 50%, por exemplo.
Então, serão 4 mil aberturas.
Cada abertura do Maltic vai fazer uma requisição para o Maltic
para poder registrar a abertura dele, certo?
Então, lembra do esquema do pixel?
Quando você mandar o e-mail aqui,
o Maltic vai colocar um pixelzinho, uma imagenzinha transparente aqui.
A hora que essa imagem for carregada,
ele considera que o e-mail foi aberto, né?
Então, é assim que o Maltic funciona.
Acho que a maioria funciona desse jeito também.
Então, se 4 mil pessoas lerem o e-mail do Felipe,
serão 4 mil requisições para o Maltic.
O seu servidor, ele tem um limite que ele aguenta, né?
A não ser que você configurou um que escale automaticamente,
usando lá o Fargate do AWS, enfim.
Você montou um negócio que ele se vira sozinho
para crescer e para diminuir, por exemplo.
Caso contrário, você vai ter um limite.
Você vai ter limite.
Geralmente, você chega no limite da máquina.
Então, vai nessa montão de requisições.
Vai usar CPU, vai usar memória.
Às vezes, você chega até no limite do próprio software.
Ainda mais se você não criou um ambiente escalável, né?
Um sistema que se replica.
Ele vai chegar no limite ali de requisições.
Agora, se eu vier aqui e colocar 3 imagens no meu e-mail,
subir lá o logo da empresa aqui em cima,
coloquei o logo do Maltic,
o logo branco do Maltic,
que eu acho que é o logo mais bonito deles, né?
Quando é tudo branco assim.
Aquela versão dele que é a outra lá,
eu não curto muito, não.
Essa daqui, ó.
Acho que é uma cor meio, sei lá.
Essa aqui eu acho mais bonitinha.
Então, aqui, ó.
Eu vou ter o pixel.
Sempre vou ter o pixel.
Eu vou ter essa imagem e essa imagem.
O meu servidor já está reclamando
de registrar as aberturas.
Aí eu vou e coloco mais duas requisições no Maltic,
porque o Maltic também tem que servir essa imagem aqui.
Então, a hora que a pessoa abrir o e-mail,
vai carregar o pixel e vai carregar as duas imagens.
Então, eu tenho três requisições nesse e-mail aqui.
A hora que eu tiver 4 mil pessoas abrindo meus e-mails,
e cada uma delas fizerem três requisições,
são 12 mil requisições para o Maltic.
O seu Maltic está pronto para aguentar isso?
Essa que é a questão.
Às vezes, pessoal, o Maltic roda normal,
num volume mais ou menos ali.
Mas caso você tenha uma lista muito engajada,
caso você tenha uma lista grande,
e que o pessoal interage bastante com você ali,
esse aqui é um problemão.
Quantas vezes eu não peguei consultoria
do cara falar assim,
Luiz, caiu muito minha taxa de abertura.
Assim, na minha checklist aqui, pessoal,
uma das coisas que eu olho
é o seu Maltic está processando a informação
que está chegando nele,
porque às vezes as pessoas estão abrindo.
O problema é que o Maltic não está registrando,
porque ele não está aguentando registrar.
Aí você vai ver, lá tem e-mail grande,
imagem grande, tem cinco imagens.
Olha, cara, olha como é que está o seu Apache aqui,
o seu Nginx está abrindo o bico.
Ele está servindo muita coisa.
Então, o que eu gosto de fazer, pessoal?
Eu, particularmente, gosto de colocar as minhas imagens
no meu WordPress.
Por que eu gosto de subir a imagem no meu WordPress?
Primeiro, porque o WordPress já dá um grau na imagem ali,
ele já processa ela,
ele já tira Zip,
ele tira um monte de coisa da imagem ali
para dar uma diminuidinha no tamanho dela.
E segundo, porque lá eu tenho um cache do Cloudflare, né?
Então, só o fato de estar ali
já está passando para essa DNA do Cloudflare.
Então, essa imagem aqui,
eu terceirizei o problema.
Deixa que o meu WordPress,
ou o meu Cloudflare, no caso,
ele vai servir para mim, né?
Uma coisa que eu...
que também dá para você fazer,
e aí depende da sua estratégia,
é você hospedar as imagens
numa nuvenzinha estática,
um AWS,
um S3,
algum sistema que você pode hospedar a imagem
estaticamente.
Por que eu falo para vocês isso daí?
Eu sempre gostei de seguir a Apple, né?
Sempre gostei de seguir coisas da Apple.
Eu já tive a minha fase do Apple Guy, né?
Tudo era da maçã.
Hoje eu me libertei disso daí,
hoje eu estou usando Android e Windows, né?
Eu fui para o outro lado da rua.
E assim, nessa...
É interessante porque
se eu olhar uns e-mails da Apple lá atrás,
naquela época bonita, né?
Que era aquela interface Aqua, né?
Vocês vão lembrar dessa interface Aqua aí?
Era um azulzinho meio água,
um fundinho meio cinza.
Se você abrir um e-mail de 2007 da Apple,
eu lembro que eu comprei um iPod,
lembra aquele iPod Nano?
2007, mais ou menos,
que tinha um...
O e-mail do iPod Nano,
ele ainda carrega as imagens tudo.
Aí eu fui investigar, né?
Falei, mas como assim, né?
Porque você pega o e-mail do ano passado americano,
já não carrega mais nada.
Não carrega mais nada mesmo.
Você desmonta inteiro o e-mail dos caras, né?
Aí eu fui olhar.
Estava na CDN deles.
Então assim, é um pequeno cuidado que você tem com a marca,
ainda mais quem pensa em montar mesmo uma marca
que vai durar da pessoa daqui a seis meses.
Se ela achar um e-mail lá e ela abrir aquele e-mail,
aquele e-mail não vai se quebrar todo.
Vai sumir o banner,
subir o rodapé,
vai sumir umas partezinhas dele, entendeu?
Então assim,
do mesmo modo que a gente monta um site,
a gente pensa na CDN,
como maneira de você poder otimizar,
entregar mais também, né?
De você deixar a informação estática lá.
Então, ah, mudei a plataforma, mudei tudo.
A imagem, meu amigo, está na mesma URL.
Não é assim?
Do mesmo modo que eu faço isso daí,
eu gosto de trazer isso para o mundo do e-mail também.
Então é uma dica que eu dou para vocês, né?
Assim, ainda mais para quem,
não sei o caso de vocês aqui,
para quem trabalha pegando cliente
e trabalha por projeto.
Então, ah, o Vinicius contratou eu
para fazer um projeto para ele.
Então eu vou ficar três meses trabalhando com o Vinicius.
No terceiro mês eu paro,
não vou mais mexer.
O Vinicius quer que aquilo ali fique funcionando.
Não depende do Luiz, né?
Aí ele vai ver que o Luiz colocou as imagens
num outro lugar que ele não tem acesso, por exemplo.
Aí ele quer editar o e-mail, não consegue.
Quer trocar a imagem, não consegue.
Então, pessoal, é muito bom você ser uma pessoa organizada nesse sentido,
ainda mais quando você vai trabalhar aqui construindo e-mail
e principalmente se você vai trabalhar com um terceiro, né?
Se você vai trabalhar com uma outra pessoa,
aí você tem que ser bom do padrão mesmo.
Você tem que entregar as coisas certinhas.
Você vai pôr até lá nos entregáveis.
Olha, coloquei as imagens numa CDN
para otimizar a entrega dos e-mails, né?
Aliviar, tecnicamente a gente alivia o Maltic
e comercialmente você faz uma coisa que é legal também para a pessoa, né?
Então você ganha dos dois lados aí, né?
E pode parecer bobeiro, tá, gente?
Mas eu já peguei muito consultoria de taxa de abertura.
O diagnóstico é esse.
Minhas taxas de abertura caíram.
Você vai ver, o cara está mandando mais e-mails.
Então não foi porque ele mandou mais e-mails,
foi porque o Maltic dele não estava registrando.
Pode ser tabela quebrada, pode ser problema de cache,
tem algumas coisas que acontecem mesmo que não registram a abertura.
Mas tem também a questão do servidor web estar sobrecarregado, né?
Então a maneira que você tem de não sobrecarregar ele,
uma das maneiras, né, é você tentar não enfiar a imagem aqui.
Alguma dúvida, pessoal?
Algum comentário aqui em relação às imagens do seu e-mail?
Eu coloco no S3 e passo o TINI PNG, aquele site.
Daí ele deixa o TINI PNG pequenininho.
Deixa o TINI PNG mesmo.
Até hoje eu não consegui um TINI PNG mais otimizado que aqui.
Fica no talo ali, né?
Deus me livre.
Sabe por quê, pessoal?
Porque assim, o Spam Sacin, a gente falou sobre ele também, né?
A gente vai ter na aula integrabilidade bastante sobre ele.
Ele não valida o, vamos dizer assim, o tamanho da imagem, né?
Ele avalia o peso da imagem em relação ao restante do e-mail.
Então eu imagino que você tem uma imagem lá de 300 kbytes, né?
E o seu e-mail inteiro, somando tudo, tem 50 kbytes.
Ele vai falar assim, cara, olha só.
Você tem mais imagem do que texto.
Não por quantidade, né?
Mas por peso ali, né?
Então é bom ficar atento.
Isso daí, pessoal, assim, de passar esses plugins aí que otimizam.
Eu sei que quem usa o Mac, eu lembro quando...
O Mac eu uso até hoje, né?
O iPhone que eu larguei mão.
Mas no Mac tem outro aplicativo que você arrasta a imagem ali
para o iconezinho ali, ele processa ali e te dá uma imagem otimizada, né?
Mas tem esses da web também, né?
Você arrasta para a web lá e otimiza, né?
Para e-mail, assim, para tudo, né?
Para o site tem que ser também, porque vai reclamar lá de lentidão.
Mas para o e-mail também tem que ficar atento daí, tá?
Alguma questão, pessoal?
Uma coisa também que eu recomendo para vocês
é tentar não usar o webp no e-mail.
Eu recebo, às vezes, alguns e-mails
e você percebe que tem hora que quebra.
Você vai ver sempre o webp.
E eu sou...
De novo, pessoal, eu falo toda a aula isso aí.
Entra em todas as newsletters possíveis.
Crie um e-mail, assim, ó.
Luiz Newsletter, né?
O Vinicius Newsletter, arroba gmail, ponto com.
E sai...
Onde você vê um pop-up e não é difícil de encontrá-los, né?
Você vai lá e coloca o seu e-mail lá, entendeu?
Só para você receber o e-mail da galera
e ver aonde eles acertam e aonde eles erram.
E você vai ver que direto você pega a imagem que está quebradinha assim,
é o webp.
Então, usa PNG, JPG, tentar evitar um pouco o webp no e-mail,
no mundo do e-mail.
Vamos usar ele na web normal mesmo, né?
Mas no mundo do e-mail, o e-mail sempre vai demorar
pelo menos 20 anos para dar um passo, né?
O mundo do e-mail vai andando assim, de 20 em 20 anos, né?
Ele vai avançando, né?
Mas, assim, tentar evitar, tá, gente?
É uma coisa que eu também recomendo para vocês.
Alguma dúvida aqui?
Um outro item que também é bom a gente...
Como é que eu vou dizer assim?
Você ficar atento no e-mail é em relação ao link.
A gente conversou na aula de formulário,
acho que foi o Pepe, o Pepe está aí hoje,
que ele falou que para a gente evitar os redirects, né, Pepe?
E aqui no e-mail é bom mesmo, né?
A gente tentar fazer isso daí, sabe?
A gente tentar não...
Colocou um link no e-mail, passa ele aqui, ó.
DBL, que é o Domain Blacklist.
Spamhouse DBL.
É um Domain Blacklist.
Você vai colocar o Domain no seu aqui.
E vai verificar se você vai...
Esse site aqui, assim, a usabilidade, ele é a coisa mais linda do mundo, né?
Duvido alguém enxergar o link aqui.
Onde tem que clicar aqui.
É aqui no cantinho, ó.
Blocklist Removal Center.
Ele podia pôr um botão grande no meio, não podia?
Mas não, né?
Tá aqui, né?
Acho que ele não quer que a gente use.
Tá em beta, né, ô Vinícius?
Ele tá testando o recurso ali, escondidinho.
Mas tá lá.
Quem for esperto vai achar, né?
Aí você vai abrir aqui, né?
O check.spamhouse.org, né?
Você vai pôr o domínio seu aqui.
Por quê, pessoal?
Porque a gente tem dois tipos de Blacklist, né?
Tem a Blacklist do IP, que vai ser um problema pra você poder entregar e-mail.
E você vai ter também a do domínio, né?
Eu tive um cliente há alguns anos atrás que ele caiu no domínio.
E assim, é ruim, né?
O papel de consultor, não sei que alguém que faz trabalho como consultoria, é um trabalho
ingrato.
O Vinícius fala assim, ó, Luiz, eu não tô entregando e-mail.
Aí você fala, Vinícius, troca o SendGrid, vai pro Amazon 6.
Aí ele vai pro Amazon 6.
Ô, Luiz, continue entregando e-mail.
Você fala, então vai pro Elastic E-mail.
Luiz, não tá chegando ainda.
Aí você...
Vamos ver o domínio, né?
Aí você bate lá, The Tenetwork, lá, tá na Blacklist.
Aí você fala, amigão, seguinte, cara.
Tem que comprar outro domínio aí, né?
Você não sabe se você enfia a cara por...
A culpa não é minha disso aí.
Ele que fez lá, mas você fica sem grato de falar pra ele.
Entendeu?
Porque eu acho que é a pior situação que pode acontecer, né?
E assim, fica atento, tá, gente?
Assim, a...
Nessa coisa aqui.
Então, sempre que você for colocar um link aqui...
E aqui, pessoal, eu não tô falando do seu link, não.
Até link de terceiro mesmo, né?
Então, ah, eu tenho aqui um link de afiliado.
Tem um infoprodutor que é amigo meu aqui.
Você não sabe o que os caras fazem no e-mail dele, né?
Aí você coloca um link de boa.
Vai lá, põe um link pro site dele.
Ferrou, né?
Eu falei pra vocês também...
Acho que eu comentei na aula aqui de um...
De um cliente aqui que faz clipping.
Falei pra vocês o que faz clipping de texto?
A Débora que trabalha com jornalismo.
E a Débora também deve fazer, né, Débora?
Um clipping aí, né?
E...
Você faz ainda, Débora, clipping?
Eu sou antigo.
Eu sou da época do clipping.
Que você vai lá e junta um monte de link e encaminha esses links.
Às vezes você escreve em alguns lugares, você vai lá e encaminha.
E numa dessas tava.
O montão de Débora no mesmo e-mail.
Ele mesmo entrou numa blacklist.
Né?
Porque os e-mails dele estarem em blacklist.
Então fica esperto, pessoal.
Geralmente, geralmente.
Não é sempre, não.
Mas geralmente.
Encurtador tem problema.
Por isso que a gente fala.
Não coloca link encurtado do bit.ly, por exemplo.
No e-mail.
O problema não é o fato de estar encurtado ali.
Pode ser o bit.ly que esteja em blacklist.
Porque você não sabe o que o povo compartilha naquele domínio ali.
Não é verdade mesmo?
Você pode encurtar qualquer tipo de link.
E se registraram lá, né?
Esse sistema aqui.
Ele é um sistema comunitário.
Os provedores alimentam ele de informação.
Então pode ser que alguém compartilhou lá uma coisa que é muito errado.
Os provedores informaram e falaram.
Olha, tá vindo desse lado de bit.ly aqui.
E você foi lá e colocou de boa um bit.ly que encaminha pro seu PDF lá.
Do seu e-book.
Que você cai na mesmo, né?
Por isso que é bom usar domínio customizado nas coisas.
Por isso que é bom você ficar sempre atento, né?
No que que você coloca no corpo do seu e-mail.
Porque aqui você vai ser avaliado o tempo todo, né?
As regras, elas são melhores, vamos dizer assim, do que as redes sociais.
Acho que na primeira aula do e-mail eu falei pra você isso daí, né?
O expansa sim, ele vai analisar cada linha do seu e-mail, né?
Link quebrado, tem que evitar.
Imagem grande, tem que evitar.
Mais imagens do que texto.
Imagina se eu venho aqui, ó.
Eu coloco dois parágrafos de texto e eu ponho cinco imagens.
Luiz, posso fazer isso?
Pode.
Mas o expansa sim vai reclamar.
Você vai falar, olha, a proporção de imagem está maior que a proporção de texto.
Então, assim, tem uma série de regrinhas, a gente vai ver isso quando chegar no módulo de integrabilidade,
que é bom vocês ficarem atentos, tá?
Mas o que dá pra vocês aplicarem hoje é assim, ó.
Se você usa o link de terceiro no seu e-mail, que aponta pra algum outro domínio,
e ainda mais, se for alguma coisa SaaS, vamos dizer assim, né?
Tipo um bit, alguma coisa que tem várias pessoas que usam e você não sabe quem está usando,
vem aqui, ó, e passa aqui.
Eu vou pôr esse link na aula também pra vocês, lá, tá?
Na parte de referências, lá.
Porque é importante, pessoal, aqui tem muitos problemas de entrega de e-mail
estão nos pequenininhos detalhes aqui, né?
E isso aqui é um pequeno detalhe, né?
Assim, um linkzinho à toa que estava ali e que eu não...
Eu não estou lembrando agora o nome.
Tinha um sistema antigamente, ah, o About Me.
Alguém lembra do About Me?
Você criava um perfilzinho lá que tinha um monte de link nele?
Aquele domínio ficou anos em blacklist, até o domínio, né?
E aí você montava, você põe na sua assinatura de e-mail
o seu link do About Me, o meu perfil no About Me.
Regaçava com a entrega, né?
Então, sim, tem que ficar atento, tá, pessoal?
Às vezes a gente cai mesmo nas armadilhas por aí, tá?
Isso aqui é...
Aí a gente não tem muito o que fazer, tá bom?
Pessoal, tudo certo aqui em relação a isso daqui?
Deixa eu mostrar uma outra coisa pra vocês aqui.
Antes de acabar com essa aula aqui, mas eu vou mostrar o meu outro Maltic.
Alguém tem alguma pergunta aqui do campo customizado?
Em relação à imagem?
Tá tudo tranquilo?
Deixa eu mostrar aqui, ó.
O Felipe falou que ele tem um encurtador no próprio domínio, né, Felipe?
Aquela história, pessoal, não faz mal ter encurtador, né?
O problema é quais são os domínios que estão envolvidos ali, né?
Você pode ter um domínio bom, pode ter um domínio ruim, né?
O Felipe tem certeza que ele cuida o dele.
Então, beleza.
Mas e quando você usa diretamente um outro aí, né?
Você pode cair nas armadilhas da vida aí, né?
Armadilhas da vida.
Porém, vocês não esperavam.
Alguma pergunta aí, na Rose?
Eu ia perguntar, é...
Tem plugin, né, que a gente encurta e-mail no próprio site.
Aí é melhor.
É, no meu da PowerTik, Rose, eu uso um plugin Nordpress, que é o PririLinks.
Então...
É, tem...
É, pra encurtar os meus links, assim, não fica tão curtinho assim, né?
Mas já diminui bastante, entendeu?
Então eu prefiro usar, assim, é uma solução mais simples, né?
Vamos dizer assim.
Mas funciona, né?
Assim de...
É mais bonitinho.
O próprio nome diz, né?
PrisLink.
Isso.
Pra bonitinho, né?
Aí fica seu critério, mas é uma boa.
Aí, Rose, outra coisa também, né?
Assim, aí tem só um porém aí, né?
Ah, Luiz, vai ter muito tráfego.
Então, só fica esperto pra não derrubar o seu site.
Quando você usa ele próprio, é você que cuida.
Vamos pôr o Bitly lá, por exemplo.
Eu posso usar o Bitly e customizar o domínio.
Aí, beleza.
O ideal é você não usar o domínio dele, mas você pode usar o sistema dele.
Entendeu?
Então poderia ser, por exemplo, só gol.rose.com.br, por exemplo.
Aí ficaria...
Esse seria o seu...
Você usa o Bitly, mas com o seu domínio.
Entendeu?
Aí, vamos supor assim, ó.
Se teve um milhão de pessoas que acessou lá, beleza, né?
Vamos dizer assim, né?
Ele aguenta, entendeu?
Pessoal, tem um site que é esse daqui, ó.
Mail Tester.
Acho que todo mundo conhece.
E que ele não pode ficar de fora do seu workflow aí.
Eu venho na Power Tester aqui faz pouco mais de um ano aí, que eu estou montando o e-mail first.
Que é um sistema que ele...
Esse cara que ele usa o Spans assim, eu também manipulo o API do Spans assim.
E a gente está montando uma versão nossa aqui, né?
Mas ele vai sair.
Só que esse cara que é legal é porque ele vai avaliar o conteúdo do seu e-mail e também algumas coisas técnicas.
E é bem simples.
Assim que você acessar o site mail-tester.com, ele te dá esse e-mail estranhão aqui, ó.
Você vai copiar esse e-mail aqui.
Você vai vir no seu Maltic.
Pega qualquer e-mail aqui do seu Maltic, né?
E você vai clicar aqui nesse botãozinho aqui, ó.
Enviar exemplo.
Você vai vir aqui e vai encaminhar um exemplo lá de e-mails lá para o Mail Tester.
Né?
O Mail Tester, por sua vez aí, ele vai esperar receber aqui, né?
O seu e-mail de teste.
E...
Nossa, o meu Maltic aqui está totalmente lento hoje.
Eu fico instalando tranqueira nele.
Por que que tiraram daquele plugin, esse...
Já tinha um plugin aí do Maltic que tinha esse e-mail tester aí, que era uma mão na roda, viu?
Tiraram, né?
Tiraram do...
O Cusmane lá tirou ele.
Sacanagem, né?
Aqui, ó.
Demorou, mas foi, né?
Já chegou aqui o...
O meu teste no e-mail tester aqui, né?
E aí ele me deu 9.5 porque tem um link quebrado.
Eu estou numa blacklist.
Eu uso o Amazon, então é normal, né?
Vai ter mesmo.
Não tem como...
Como não está, né?
Aqui tem vários tipos de blacklist.
Tem algumas que tem a ver, tem algumas que não tem a ver, tem algumas que não faz mal
nenhuma, né?
Mas, enfim, né?
Mas aqui, ó.
Você ter uma nota acima de 9, 9 é o ideal.
Acima de 8, dá para você enviar.
Só que, assim, e-mail com nota 8, no mínimo 8, é aquela escala.
Você manda, mas você finge que não viu, entendeu?
Você fala assim, ah, mandei, né?
Mas não contei para ninguém que eu mandei esse e-mail, entendeu?
Agora, acima de 9, beleza, né?
E também é bom ver, pessoal, a nota que ele dá, assim, ó.
O que é que ficou ruim aqui?
Por exemplo, ó.
O Spansa assim gostou de você.
Que bom, né?
Porque, assim, já que ele é um sistema que avalia, então eu passei na avaliação dele.
E o Spansa assim, hoje, pessoal, ele tem mais de 700 métricas, assim, 700 itens que ele avalia no seu e-mail.
É um negócio gigante, assim, as coisas mais absurdas que você imaginar.
Ah, o Vinícius colocou no rodapé do e-mail dele um link na cor azul e é um tom de azul clarinho que ele escolheu.
Tipo o azul, azul do cantinho da tela aqui, ó, esse azul de cá aqui, ó.
Bem azul, bem clarinho.
O Spansa assim vai falar assim, ó.
Você está com um link em baixo contraste em relação ao fundo do e-mail.
Então, o fundo branco, um azul bem clarinho, ele vai reclamar para você.
Ele vai tirar ponto seu aqui.
Ele fala assim, ó, você tem que usar alto contraste em relação dos links, né?
Então, o seu texto é preto, o seu link tem que ser azul, por exemplo.
É por isso que o padrão do link é azul, né?
Então, assim, ele é chato.
Ele é chato.
Se você mandou o seu e-mail e ele escreveu aqui, ó, ele gostou de você, sinta-se uma pessoa vitoriosa.
Sinta-se abraçado pelo Spansa assim, né?
Ele vai...
Mas agora, assim, e aqui, né, ele vai te dizer o que que ele fez, o que que você passou, o que que você não passou.
Então, aqui, ó.
Ah, a mensagem tem Dequim, a gente vai ter uma aula sobre autenticação.
Tem Dequim, o Dequim é válido, né, tudo.
Olha, tem o...
Achei HTML, olha, tem o SPF lá no seu...
Tem ou não tem o SPF, né?
Eu uso o Amazon aqui, ele não tem.
Mas o meu SPF está certinho, passou.
Ele vem aqui e fala, né, ó, você está autenticado adequadamente.
Também é importante, não envie e-mail, pessoal, se isso aqui falhar, porque a chance de dar um problemão para você é enorme.
Ele vai avaliar o DMARC, o Dequim, o SPF, ele vai fazer uma série de validações aqui para saber se está configurado.
Luiz, como que eu sei que o meu SMTP está configurado certo?
É só você mandar um teste aqui e ver se passou aqui, ó.
Se você estiver adequadamente autenticado, está tudo certinho.
Se falhar algum aqui, ó, ele já te mostra onde foi que falhou, né?
Então, e aqui você tem também a sua mensagem está segura e bem formatada.
Então, essa mensagem, como eu falei para vocês, né?
Os meus e-mails, geralmente, eu não ponho imagem, né?
Então, essa imagem não...
Esse e-mail não tem imagem.
Olha lá, eu tenho 5kb de mensagem, o conteúdo está seguro, né?
Ele não tem iframes, javascript e applets, né?
Não pode ter, tá, gente?
Você não pode pôr um javascript, um Google Analytics no seu e-mail.
Você não pode fazer isso daí.
Então, ele validou aquilo que não tem mesmo.
Olha lá, ó.
Não encontramos URLs encurtadas, olha lá.
Então, assim, aí o que ele faz aqui?
Caso você tenha uma URL encurtada usando o bit.ly, ele pode até reclamar aqui.
Ele vai falar, olha, recomendo que você não use o encurtador.
Agora, se você usar o encurtador no seu domínio, ele não considera como um encurtador.
Beleza?
Mesmo sendo o bit.ly, né?
O bit.ly com domínio customizado, ele considera como não é um encurtador.
E aqui, ó.
A sua mensagem contém um cabeçalho, list and subscribe.
O Maltic faz isso para a gente.
É automático do Maltic.
Inclusive, vem com...
Eu clicando nesse link aqui, por exemplo, ó.
Eu vou cancelar a minha inscrição na lista da Partic, né?
Então, o Maltic já faz o deverzinho de casa aí e coloca.
E aqui, pessoal, tem essas duas opções aqui, né?
Aqui também é importante a gente conversar sobre isso daqui.
Às vezes você vai mandar um e-mail do Maltic e ele vai falar assim, ó.
Tem um link quebrado.
Normalmente é o ver na web ou é o unsubscribe, né?
O link para a pessoa ceder a sua lista.
Como eu mandei um exemplo, o exemplo não tem ver na web e o exemplo não tem unsubscribe.
Então, por isso que pode ser que ele reclame de link quebrado.
Ele vai listar todos os seus links aqui e vai...
Eu tenho vários ativos no meu e-mail aqui, né?
Ele vai falar assim, ó.
Tá beleza.
Tá tudo com redirect, tá tudo certinho.
Não tem nenhum link quebrado.
Beleza.
Ah, Luiz, eu copiei o link errado e quebrou.
Meu link tem carácter especial, quebrou.
Ele vai mostrar aqui, tá bom?
E aqui também, pessoal, tem essa questão da blacklist.
Eu uso o Amazon, né?
Esses IPs 54, que é tudo da Amazon.
O que acontece, né?
Cai naquela.
Tem blacklist que ela é complicada, né?
Tem blacklist que é porque a pessoa realmente, a barracuda, por exemplo, aqui, ó.
Tem algumas blacklists que elas são...
São um curva de rio, né?
Você não pode jeito nenhum juntar nela.
Tem algumas blacklists, mas no caso da Amazon aqui, né?
Elas são rotativas.
Então, por exemplo, pessoal.
Eu mandei um teste desse IP que agora eu uso na Amazon em IP compartilhado.
O próximo teste que eu fizer, com certeza vai vir com outro IP.
Ou se vier com o mesmo IP, ele fica só um curto espaço de tempo associado comigo.
Então, às vezes, num disparo de e-mail...
Ah, Luiz, eu mandei...
O Felipe já mandou 10 mil e-mails pela Amazon, por exemplo.
Você usa qual, Felipe?
Você usa a Amazon?
Sim.
Então, a Amazon vai sortear diversos IPs ali e mandar alguns e-mails nesse IP.
Então, pode ser que dos 8 mil e-mails, o Felipe mandou 20 e-mails de um IP que estava na blacklist.
E não é porque está em blacklist que não vai chegar.
Tem uma série de questões ali, né?
Como eu falei, o tipo de blacklist, a sua reputação.
Então, por mais que o IP esteja em blacklist, mas a sua reputação é boa, a mensagem chega, né?
Você consegue entregar esse e-mail ainda.
Então, não é porque está em blacklist que é um problema.
Então, você tem que avaliar o conjunto, né?
Ah, Luiz, eu uso um provedor aqui que, nossa, cara, é todo o teste que eu faço está em blacklist.
Aí já é problema.
Se você usa um IP dedicado e está em blacklist, aí é um problemão sem solução, porque você só envia daquele IP.
Se você colocou ele em blacklist, ok, meio que você envia, vai sair por ele.
Ou seja, vai sair por blacklist.
E aí fica um problema, né?
Então, pessoal, não é porque está em blacklist aqui, caso você use um provedor com IP compartilhado, não o considere como um problemão.
É um probleminha, tá?
Mas entenda que na hora que você for fazer o disparo, ele vai sortear lá.
A Amazon, eu já vi várias...
Eu acompanho muito, né, essa parte de desenvolvimento de infra, né?
A Amazon, ela tem um período ali que ela remove esses IPs que ficam em blacklist até que eles saiam do blacklist,
ela devolve para o pool de novo.
Eu acho que praticamente todos os provedores fazem isso, né?
Então, caso você use um provedor que está com o IP compartilhado, entenda que é momentâneo.
Então, fica só atento a isso daí, tá bom?
Então, assim, essa é a dica que eu dou para vocês.
Não se preocupem com uma blacklist no IP compartilhado.
Agora, se você falar assim, ah, Luiz, todo e-mail que eu mando, todo teste que eu mandar vai marcar uma blacklist aqui.
Aí você tem que ficar esperto, tá, gente?
Pode ser que o provedor que você usa, todos os IPs do cara estejam em blacklist.
E aí, pode ser que aconteça.
Então, tem que ficar atento, tá?
Pessoal, alguma pergunta aqui em relação ao nosso querido meio tester?
Eu fiz o teste aqui e deu umas coisas estranhas aqui.
Manda o link aí, Rose.
Manda o link para mim que eu já olho.
Pode ser?
O link ali do meio teste e o teste e o barra teste?
Isso, copia tudo lá e joga no chat aqui do Converso, aqui do Zoom.
Eu fiz o computador e eu estou no tablet.
Espera aí que eu vou copiar aqui.
Ô, Luiz.
Oi.
O que que esse spam chatinho, isso é um chatinho, ele quer dizer com esta mensagem aqui.
Deixa eu ler aqui para você, que até hoje eu me encafifo com isso.
A mensagem apresenta uma assinatura de Kim, mas esta não é necessariamente válida.
Aqui, olha.
Aqui, olha.
Fica assim, olha.
São quatro, né?
Ele, ele, é assim, olha.
Ele, ele, ele, ele falou assim, olha.
A mensagem tem que ter um de Kim.
Então, passou nesse teste.
Sim.
Só que ele fala assim, olha.
Não é porque tem que está válido.
Aí, ele vai validar o de Kim.
Olha lá.
Ele fala aqui, olha.
A mensagem apresenta uma assinatura de Kim ou de K, mas não é necessariamente válida, certo?
Válida, isso.
Aí, ele vem aqui e fala.
Aí, ele validou ela, olha.
A mensagem tem pelo menos uma assinatura de Kim válida.
Então, aqui ele falou que tem, mas não é válida.
Porque ele não validou ainda.
Aqui, ele validou.
Ele falou, olha.
Tem mesmo e é válida.
Está vendo aqui, olha.
Sim.
Aí, ele fala assim, olha.
A mensagem tem uma assinatura de Kim válida a partir do remetente.
Então, ele, ele validou o de Kim também comigo, entendeu ou não?
É um remetente, sim.
E aqui, ele fala, olha lá.
A mensagem tem um de Kim válido no envelope from.
Eu tenho o from.
O meu from é esse daqui, olha.
LuizRopartic.com.
Está vendo aqui?
Sim.
O envelope from é esse cara aqui, olha.
Ele vai acabar usando para o bounce também aqui, né?
Deixa eu pegar na fonte aqui, olha.
Você vai ver que ele mandou o e-mail.
Cadê aqui, olha.
Deixa eu ver, olha.
LuizPowartic.com.
Está vendo aqui?
Sim.
Mas o e-mail, olha lá.
Ele tem uma assinatura aqui e uma assinatura aqui, olha.
Um é Powartic.com, que é o meu from aqui, olha.
O outro, que ele acaba colocando como endereço de mensagem de bounce aqui, por exemplo, é CES.
Olha lá.
É Amazon CES.
Ele vem aqui e coloca aqui, olha lá.
CES.com.
Então, ele validou um dequim comigo, que sou o from, e deu certo.
Ele validou o dequim do meu envelope from, e também viu que deu certo.
Entendeu?
Então, quando você manda pela Amazon, a maioria dos provedores que você usa de terceira, assim,
ou send grids, cara, geralmente vai ter o from e envelope from diferente, né?
E ele vai validar os dois dequim.
Então, é o que ele falou aqui, né?
Quer ver?
Olha lá.
Aqui, olha.
A mensagem tem um dequim do envelope from, né?
Então, o da Powartic está certo, e do Amazon C está certo também.
Então, eu tenho aqui, eu tenho um outic aqui que está errado.
Ele está dizendo, ele está reclamando dos envelopes.
Os envelopes são diferentes.
O envelope é de...
É, tem que...
Por onde que você manda?
Pela Amazon.
Mas você configurou lá para ele mandar aqui, olha.
Ele vai dar...
Geralmente, ele dá essa mensagem de frente.
Nesse caso aqui, olha.
Deixa eu abrir o meu...
É o envelope from de segundo nível, domínio diferente.
Aqui, por exemplo, olha.
Aqui, ele está mostrando o arroba o quê?
Arroba C...
Arroba Amazon C's?
Deixa eu olhar aqui.
Espera aí.
A Rosa colocou o dela aqui, olha.
Deixa eu dar uma nadinha no dela também.
É o de...
É o de baixo.
Eu coloquei...
Erra.
A nota está boa, mas...
Está Amazon C's.
O meu aqui.
Aí.
Aí tem que fazer o...
Eu vou te mostrar já.
Só abrir aqui, olha.
Ô, Rosi, manda o link aqui, Rosi, olha.
Mais fácil, olha.
O link mesmo aqui, não é?
Ou esse aqui é o link já?
Ah, esse aqui já é o link, né?
Esse aqui é o link.
Só que é o de baixo, de cima aterrado.
O Zoom não copia.
Está uma raiva o Zoom não copiar as coisas.
O Zoom de vocês copia, gente?
O meu não copia.
Eu estou copiando aqui.
Alguém quer copiar e compartilhar a tela aí?
É, olha.
Eu tenho copiado, ele não copia.
Aqui, custódio.
Lá no Amazon C's, você vai lá no painel.
Deixa eu abrir para você ver aqui, olha.
Só tirar a tela um pouquinho, para não aparecer a minha senha.
Já eu devolvo aqui a tela.
Calma aí.
Não copia, não.
Não copia?
Não, é só para selecionar e não copia.
Ô, Rosi, põe o link mesmo assim, ó.
HTPS, que eu acho que eu clicar ele abre.
Deixa eu ver.
Deixa eu abrir aqui para você.
Aqui, custódio, ó.
Está vendo a minha tela de novo aí?
Sim.
Está vendo?
Você vai no domínio, né, ó.
Partido.com.
Aqui, ó.
Você vai ter aqui, ó.
Cadê?
É que mudou esse painel novo aqui, cara.
Ficou um negócio chato demais.
Autorização, não.
Authentication.
Aqui, ó.
Vamos ver.
Não, também.
Aqui, ó.
Custom Mail From.
Está como se eu ia...
Aqui, ó.
Você tem que marcar o seguinte, ó.
No Custom Mail From.
Olha lá.
Use a Custom Mail From.
Está vendo?
Se você não usar o Custom Mail From, ele vai sair com o Mail From da Amazon, e não com o seu.
Entendeu?
Hum, entendi.
Aí, ele não passa mesmo.
Isso aí é um alinhamento do The Mark também, né?
Tem a ver com o alinhamento do The Mark.
Pegadinha do malandro.
Aí, ele vem aqui e passa.
Moleza.
Essa aqui vai ser mais complicada.
Vamos ver o da Rose.
Aqui, Rose.
Esse aqui, né?
É.
Aqui, o da Rose também está o custódio.
Vamos ver aqui, ó.
É igualzinho.
É igualzinho, mano.
É igual o seu aqui, né?
Olha lá.
Isso.
Aí, você vem aqui e configura esse...
Esse Mail From aqui, ó.
Você vai pôr o endereço aqui e ele vai te dar um...
Um DNS para você colocar lá também, né?
Você vai...
Aqui, ó.
Ele dá um MX e um TXT, está vendo?
Com o nome que você colocou ali.
Aí, você põe isso.
Marca para ele ser o padrão.
Aqui, ó.
Todo e-mail que o Malte que mandar, ele vai usar o default Mail From aqui, né?
Certo.
Aí, já era.
Aí, ele passa aqui, ó.
Porque, ó.
Se eu for olhar aqui na mensagem, ó.
Vamos ver o dequinho aqui, ó.
Ah, aqui não.
Aqui é o versão do texto.
Cadê a fonte?
Cara, para...
Aqui, olha.
Aqui, ele passou no...
No expansa assim, está vendo?
Isso aqui é do expansa assim, ó.
E para montar o Felipe, o Felipe Programador, para montar esse parcial, esse aqui no e-mail
first lá.
Olha o bicho.
Aí, ele vem aqui, ó.
Cadê o dequinho?
Olha lá o dequinho, ó.
Um dequinho é o vida de ansiosa por conta do BR.
E o outro dequinho...
E esse outro não passou.
Entendeu?
Aí, você vai lá em a linha, né?
Vamos supor que quando esse daqui for o mesmo domínio...
Aí, ele vai passar...
Ou na Amazon?
Lá na Amazon.
Aqui, nessa linha aqui, ó.
Você vai vir no Custom Mail From.
Vai clicar no Editar aqui.
Vai digitar aqui.
No meu caso, que eu pus CES, né?
Você pode pôr qualquer nome aqui.
Mailer.
Qualquer nome.
Aí, vai salvar aqui.
Ele vai te dar essa...
Esse aqui, ó.
Você vai lançar no seu DNS lá o CES, né?
No seu caso, aí, com esse valor aqui no MX.
E o CES com esse valor aqui no SPF.
No OTXT, quer dizer.
Aí, ele vai validar pra você aqui.
Ó, a Rose já fez o teste dela.
O dela não tá em blacklist.
Ela usou outro IP ali, né?
O dela já não tá no mesmo blacklist.
O meu teste que eu fiz...
O meu não deu o link quebrado.
Ela deu, né?
Que é justamente o link do ver na web lá.
Que o mouse que não tem.
Então, isso que acontece...
Quando você manda teste, acontece mesmo.
Não é erro, não é bug, não é nada.
Um teste não tem ver na web.
E um teste não tem a subscribe.
Então, possivelmente, ele vai dar uma...
Uma mensagem dessa pra você também.
É isso, né?
Esse tipo...
Esse...
Isso aí não é nada?
Não.
Esse aqui de baixo, não.
Quando você envia um teste, é assim mesmo.
Porque, vamos supor só...
Esse ver na web é associado com o contato.
Quando eu mando um e-mail de teste pelo mouse,
eu não associei com nenhum contato.
Então, não tem como esse link funcionar.
Aí, ele quebra mesmo.
Então, esse aqui não tem problema quebrar, entendeu?
Não.
Esse view aqui, ó.
E-mail, view.
Se for esse link aqui, ó.
Esse não tem problema que tá quebrado.
Quando você manda teste.
É padrão mesmo.
Até acho que o mouse que devia tratar isso daí, né?
Pra não dar problema, né?
Ô, Luiz.
Oi.
Depois que eu faço essa alteração aí no front,
e eu vou lá no registro, eu crio o SPF que ele manda aí,
mas o SPF que já tem lá configurado, eu excluo ou deixo os dois?
Não, você vai criar um SPF.
O subdomínio você colocou lá.
Ah, tá.
Não é o do raiz.
Tá, entendi.
Entendeu?
Aqui, ó, Rose, ó.
Na mensagem da Rose, ó.
Vamos ver.
Olha lá.
O IP da Rose.
Tá certinho aqui.
Só deu essa daqui mesmo de diferente, né?
Certinho.
Dá uma dedicação.
Passou no The Mark.
Certinho da Rose também, ó.
Tá bom, deu nove, tá bom pra mandar, Rose.
Acima de nove, não precisa ficar receioso, né?
Mas, assim, abaixo de nove, pode ser que não chegue.
Depende.
Vamos posicionar a Microsoft, por exemplo, né?
A Microsoft, ela vai olhar todos os detalhes do seu e-mail.
Aí já é problema.
Aí a gente tem que ficar esperto aí, né?
Com esses pequenos detalhes aí, né?
A minha base, por exemplo, vai dar a PowerTik,
que acho que é um por cento, dois por cento de Microsoft só.
Mas eu tento chegar ao melhor que eu posso.
Mas, assim, ó.
Eu não perco minha vida por causa disso.
Né?
Assim, o cara, infelizmente, eu vou ter que, né?
A gente tem um...
As pergas do caminho aí, né?
Mas tentar estar acima de nove, tá tudo certo.
Pessoal, aqui eu...
Algumas poucas vezes na vida eu consegui dez.
Às vezes dá pra pegar um dez ali.
Eu consegui algumas poucas vezes.
Aqui, pessoal, no teste, ó.
Que eu mostrei pra vocês.
Depois que você for lá e construir o e-mail,
você pode enviar um teste.
Pode ir pra até mais uma pessoa pra receber o teste aqui, né?
Então, pessoal, os links do corpo do e-mail funcionam normal no Mount.
O Mount não vai aplicar um tracking nesses links de teste, né?
E também o Unsubscribe não vai funcionar.
E o Ver na Web também não vai funcionar.
Que eu vou mostrar pra vocês aqui esses dois tokens.
Aqui, pessoal, o Mount que ele tem aqui, por exemplo, ó.
Deixa eu pegar do meio da parte pra vocês verem aqui, ó.
Tem uma configuração aqui nele.
Só pra gente poder encerrar aqui essa aula.
Aqui, ó.
Eu vou em configurações do Mount,
e-mail settings.
Eu venho aqui no finalzinho do e-mail settings, ó.
Ele me mostra essas duas caixinhas aqui, né?
Onde eu colocar esse token aqui, ó.
WebViewTest, tá vendo?
Que é o que tava quebrado no da Rose lá, né?
É um textinho que você coloca falando assim, ó.
Tá com problema pra poder ver esse e-mail?
Veja no Chrome daí.
Em vez de ele ver no Gmail,
o Maltic vai criar uma página dentro do Maltic
pra mostrar o e-mail pra pessoa.
Então, esse token aqui, onde você colocar ele,
ele vai aparecer.
Então, se eu vier no finalzinho do meu e-mail aqui, ó.
Até tem aqui, né?
WebViewTest, no finalzinho aqui.
E o SubscribeTest, né?
Então, esse aqui ele vai colocar.
Caso esteja com problemas pra visualizar o e-mail, né?
Clica aqui.
Então, essa mensagem aqui,
você vai configurar ela aqui, ó.
Olha lá.
Você pode vir aqui e traduzir pro português, né?
Tá com problemas pra ver esse e-mail?
Clica aqui.
Então, o Maltic vai criar um link dinâmico pra você ali,
aonde tiver essa palavrinha URL aqui.
Alguma dúvida aqui, pessoal,
em relação a esse WebViewTest aqui, ó.
É um linkzinho especial que você coloca ali.
Esse aqui, você não é obrigado a colocar, né?
E também, acho que, assim,
cai na queda, pessoal.
Se a pessoa tá com problema pra ver o seu e-mail,
significa que o e-mail tá errado, né?
Então, a gente tem que ir lá e arrumar o e-mail.
Se o e-mail tá errado,
entenda que nem todo mundo vai ter a paciência
de clicar e ver na web.
O cara já vai apagar o e-mail na hora, né?
Então, é um recurso que existe,
mas a melhor opção é não utilizar ele.
Então, o máximo possível,
se a pessoa teve que clicar ali,
é porque tem coisa errada.
Tá bom?
Essa é uma...
Tem que assumir isso aí.
Tem que vestir as camisas aí.
Se teve que clicar no ver na web,
significa que o meu e-mail tá errado.
Beleza aqui, em relação ao ver na web?
O meu já tava.
Oi?
O meu já tava configurado isso.
Ah, não.
Não tem problema em colocar, entendeu?
Assim, eu também, às vezes, ponho,
mas não é obrigado a colocar.
Mas, assim, se você ver que...
É aquela ideia, né?
Vamos supor, se o e-mail tá arrumadinho,
não tem por que a pessoa querer ver ele na web.
Entendeu?
Então, é um recurso que você dá,
mas é um recurso que é melhor a gente...
Assim, eu dou recurso à pessoa,
mas eu faço do máximo possível
pra que ela não use, entendeu?
Mas é questão de formatar bem o e-mail,
montar um e-mail menor e tudo, né?
Tem um outro aqui, pessoal.
Aqui é o Signature, aqui, ó.
Vamos escrever ele que é mais fácil.
Aqui, ó.
Isso aqui não é um campo do contato, né?
Ele é um token padrão do Maltic mesmo.
Onde vai esse token aqui, ó?
O Maltic vai substituir por esse valor que tá aqui, ó.
E aqui você coloca, né?
Atenciosamente Luiz, por exemplo, né?
Você vem aqui e coloca...
Se você pegar o from name,
ele vai pegar o from name do e-mail, né?
Pra colocar aqui.
Ou você pode vir aqui e deixar fixo também.
Também você pode vir aqui e customizar, tá?
Você vem aqui e coloca uma assinatura legalzinha sua, tudo, né?
Boa pergunta, viu, Felipe?
Dá pra testar também isso aí, viu?
Ali no...
Ali no...
Dentro do lugar ele vai renderizar os tokens de contato, né?
Não sei se aqui ele vai renderizar.
Eu tentei e-mail, eu tentei de tudo, cara.
Porque tem um rodapé de compliance
que a gente envia assim, olha,
eu estou enviando para o e-mail
luiz.gmail.com
porque você se inscreveu em alguma das nossas listas.
Tem um texto desse tamanho, você tá entendendo?
Compliance.
Daí eu queria utilizar esse mesmo texto,
só que daí eu não consegui pegar de jeito nenhum
o e-mail do contato.
Não sei, não entendi porquê
e acabei abandonando, tirando o e-mail só.
Sim.
Mas aqui montaria um padrãozinho mesmo, né?
Mas eu acho que o campo do contato não deve...
O mouse não deve processar os dados do contato aqui, né?
Seria uma boa, né?
Poder montar esse tipo de assinatura aí, né?
Sim, exatamente.
Porque facilita muito o compliance
dos rodapés,
que daí a gente tem que mandar um textão gigante lá.
Sim.
E um outro token, pessoal,
que é esse daqui, olha.
O unsubscribeTest.
Que é esse cara aqui, olha.
Nas configurações.
Que é um link
para a pessoa poder sair da sua lista.
Esse aqui a gente é obrigado a colocar por lei.
Luiz, posso não colocar?
Pode.
Mas, assim, de novo, né?
Aqui no Brasil a gente...
Sabe como é que a gente lê com a lei, né?
Mas o problema maior não é nem questão da lei.
Era pra ser, né?
Mas não é.
O problema é que se o cara quiser sair da sua lista
e ele não achar o link,
ele vai apertar o botãozinho ali do spam.
E aí prejudica mesmo você.
É melhor você deixar ali o link visível.
Se o cara quer sair e que ele saia limpinho
do que ele saia quebrando tudo, né?
Então, assim, é...
É sempre bom colocar...
Jogar justo, vamos dizer assim, né?
Deixa ali o link.
O cara quer sair.
Ô, amigo, por favor.
Você não quer mais receber...
A Rose.
Rose, a Rose não quer mais receber meus e-mails.
Você fala, Rose, pelo amor de Deus,
aperta aí esse botão aqui, ó.
Não aperta o outro, não, né?
Então é uma questão, assim, de...
Apesar de ter a parte da lei,
mas para a reputação de vocês,
ele também é importante, tá?
Então esses dois tokens aqui, ó.
Eles são importantes se você vai configurar eles aqui, né?
Esse aqui, esse aqui e o assinatura também.
O assinatura, pessoal,
o mouse tem uma questão aqui que é a seguinte.
A gente conversou, né,
no começo da aula de configuração
sobre o Mailer Zalner, né?
O dono do contato.
Então vamos supor que eu pego um contato aqui,
eu pego a Rose
e eu coloco que a Sara é a dona da Rose.
Então, se eu boletar aqui, ó,
Mailer Zalner,
todo o e-mail que o Maltic for mandar,
todos eles,
todos os e-mails que o Maltic for mandar,
todo mundo vai receber como Luiz,
que é o padrão aqui,
mas a Rose vai receber como Sara,
porque eu estou informando para o Maltic
que é para ele,
caso o contato tenha um proprietário,
é para usar os dados do proprietário
como remetente, né?
Então é uma opção global.
E aqui também, né?
Caso você habilite aqui, ó,
como eu estou pegando dinamicamente aqui o From, né?
Então todos os e-mails,
o From vai ser Luiz Eduardo, né?
No caso da Rose,
que o proprietário da Rose é a Sara,
o From aqui vai ser Sara.
Então eu posso montar uma assinatura padrão aqui,
mas se eu deixar esse token aqui,
esse tokenzinho Pipe FromName Pipe,
o Maltic vai verificar quem é o remetente do e-mail
e vai usar o nome desse remetente
aqui na assinatura,
para não ficar um e-mail da Sara
com o From do Luiz, né?
Fica...
Quem mandou foi a Sara,
aparece o nome da Sara,
mas no corpo do e-mail,
na assinatura lá embaixo,
está o meu nome.
Aí fica estranho, né?
É bom não acontecer isso.
Então é uma maneira que o Maltic
tem de deixar o e-mail mais dinâmico,
tá bom?
Pessoal,
alguém tem alguma pergunta aqui
em relação ao...
Esse FromName,
ele vai usar o nome...
Do remetente.
O nome do atual enviar o e-mail, né?
Isso.
Primeiro.
Isso aqui.
Agora,
caso você delete o Owner,
ele vai usar o nome do Owner,
entendeu?
Sim.
Beleza aqui então, pessoal?
Nenhuma pergunta aqui?
Na próxima aula,
a gente vai falar sobre estágios,
tá bom?
Então vamos dar aquela pausadinha
esperta aqui de cinco minutinhos,
e aí a gente...
A gente volta aqui, tá bom?
No próximo link ali.
Beleza.
Um abraço, pessoal.
Até daqui a pouquinho.
Até daqui a pouco.
Já postei o link no grupo lá,
mas eu vou dar um ok de novo nele lá, hein?
Valeu.
