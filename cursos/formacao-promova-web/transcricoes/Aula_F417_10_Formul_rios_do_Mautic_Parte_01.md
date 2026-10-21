---
tipo: transcricao-aula
curso: Formação - Promova Web
especialista: Luiz Eduardo Oliveira Fonseca (Promovaweb)
modulo: "05. Automação de Marketing"
submodulo: "1.03 - Formulários e Ativos do Mautic"
tag: "#F417"
message_id: 419
tamanho_mb: 311.79
atualizado: 2026-10-19
---

# #F417 10. Formulários do Mautic (Parte 01)

- **Curso:** [[cursos/formacao-promova-web/CURSO|Formação - Promova Web (Luiz Eduardo Fonseca)]]
- **Módulo:** `05. Automação de Marketing` | **Submódulo:** `1.03 - Formulários e Ativos do Mautic`
- **Tamanho do Arquivo Original:** `311.79 MB`
- **Cérebro de Referência:** [[cerebros_referencias/Luiz_Eduardo_Promovaweb/PERFIL_E_FRAMEWORKS|Dossiê Promovaweb]]
- **Voltar ao Índice:** [[cursos/formacao-promova-web/00_INDICE_FORMACAO_PROMOVA_WEB|Índice de Aulas]]

---

## ⏱️ Transcrição Detalhada com Carimbos de Tempo

[00:00 - 00:22] Então beleza pessoal, hoje a gente vai falar aqui sobre formulários, que é um recurso aí do Mautic, e que tem também bastante truquezinhos aí, que o pessoal às vezes no dia a dia acaba não conhecendo, acaba não usando, e é um dos carro-chefes também do Mautic.
[00:23 - 00:29] Todos vocês já usaram formulários do Mautic? Ou alguém nunca montou um formulário do Mautic?
[00:30 - 00:31] Todo mundo já usou, né?
[00:32 - 00:41] Eu já tentei aprender a ver como é que funciona esse formulário aí, mas não aprendi direito não, vai, e aí a aula tem que ter aprendido, os trucos.
[00:42 - 00:52] É, o formulário, ele é o maior modo de você ter um input no Mautic, né, então você vai sempre aí utilizar um formulário em uma landing page,
[00:52 - 00:58] que é o que a gente chama hoje de modo tradicional, né, desde o começo aí da automação de marketing,
[00:59 - 01:00] do inbound marketing,
[01:01 - 01:03] o formulário, ele tá aí, né,
[01:03 - 01:07] na vanguarda aí, pra poder ajudar a gente a acolher,
[01:07 - 01:09] acolher o lead, né, capturar o lead.
[01:10 - 01:11] Só que passou o tempo...
[01:11 - 01:12] Onde ele vai conseguir,
[01:12 - 01:15] onde ele vai conseguir, é,
[01:15 - 01:17] ter os dados, né, do cliente,
[01:17 - 01:19] pra poder entrar em contato com ele, né?
[01:19 - 01:23] Isso, é onde vai entrar ali o cara no Mautic,
[01:23 - 01:23] entendeu?
[01:24 - 01:31] Então, assim, muita, é, existe uma teoria, pessoal, até nesse livro aqui mesmo, que eu, de novo, falando dele pra vocês,
[01:31 - 01:33] recomendo muito que vocês comprem.
[01:34 - 01:38] Eu vou colocar um link lá, eu não gosto de colocar link, porque o pessoal acha que eu tô fazendo link de afiliados, sabe?
[01:38 - 01:41] Mas eu vou pôr o link diretão lá da Amazon,
[01:41 - 01:42] que é onde foi, onde eu comprei,
[01:43 - 01:44] chegou em um dia o livro pra mim.
[01:45 - 01:47] Mas, assim, ali ele fala, né, que o formulário,
[01:47 - 01:49] ele é uma barreira pro contato,
[01:49 - 01:50] com uma pessoa normal.
[01:51 - 01:52] Esquece que o cara é um contato, né,
[01:52 - 01:53] aqui ele sempre fala, né,
[01:53 - 01:56] a gente tem que tirar as camadas da pessoa,
[01:56 - 01:57] entender que é um ser humano que tá ali.
[01:58 - 02:00] E é um ser humano que tem, assim,
[02:00 - 02:01] a própria história,
[02:01 - 02:04] um grau de conhecimento específico,
[02:04 - 02:04] enfim,
[02:04 - 02:06] a gente acaba pensando muito em lead,
[02:07 - 02:07] em contato,
[02:08 - 02:10] você esquece do fator pessoa, né?
[02:10 - 02:11] Ele acaba sendo só um número, né,
[02:12 - 02:14] só mais um objeto ali dentro da sua automação,
[02:15 - 02:16] e não uma pessoa, né?
[02:17 - 02:18] Quando você começa a pensar na pessoa,
[02:19 - 02:20] você percebe assim,
[02:20 - 02:22] imagina uma pessoa de 40 anos,
[02:22 - 02:27] que é tecnologicamente ativa.
[02:28 - 02:30] Ela entende perfeitamente o que é um formulário,
[02:30 - 02:32] porque ela entra num banco,
[02:32 - 02:34] ela entra numa rede social,
[02:34 - 02:36] ela preenche formulários, né,
[02:36 - 02:37] ao longo do tempo.
[02:37 - 02:38] Às vezes o cara se cadastra no sistema.
[02:39 - 02:41] Então tem gente que tem uma afinidade com o formulário.
[02:42 - 02:45] Essas pessoas, elas tendem, né,
[02:45 - 02:48] a não hesitar em preencher um formulário.
[02:49 - 02:52] Mas tem aquele grupo que já é assim,
[02:52 - 02:54] não é tão, assim,
[02:54 - 02:56] não tem uma afinidade tão grande com a tecnologia.
[02:57 - 02:58] Muitas dessas pessoas, pessoal,
[02:58 - 02:59] eles não têm.
[03:00 - 03:03] O formulário pode ser uma enorme barreira pra eles.
[03:04 - 03:06] Então quando a gente fala em campanha de colher leads,
[03:07 - 03:08] é importante ter lá, né,
[03:08 - 03:09] a persona,
[03:09 - 03:11] você montar lá o avatar na persona
[03:11 - 03:12] pra falar assim,
[03:12 - 03:13] olha, esse cara aqui,
[03:13 - 03:14] ele é fulano de tal,
[03:15 - 03:15] ele tem tal,
[03:15 - 03:16] total característica,
[03:17 - 03:18] e é uma pessoa que,
[03:19 - 03:19] né,
[03:19 - 03:21] você montou um público ali,
[03:21 - 03:22] é uma pessoa que vai,
[03:23 - 03:25] vai ter uma afinidade com a tecnologia.
[03:27 - 03:27] Só que às vezes, pessoal,
[03:28 - 03:30] dependendo do público que vocês vão trabalhar,
[03:31 - 03:34] o formulário vai ser extremamente simples.
[03:35 - 03:38] Você não pode perguntar muitas coisas, né,
[03:38 - 03:40] dependendo do que você pergunta,
[03:40 - 03:41] também é bom não colher.
[03:42 - 03:43] Eu trabalhei muito tempo
[03:43 - 03:45] aqui com um cliente
[03:45 - 03:47] que era um advogado criminal.
[03:48 - 03:49] E ele falava,
[03:49 - 03:51] Luiz, as pessoas não dão o telefone.
[03:52 - 03:54] Mas por que não dá o telefone?
[03:54 - 03:56] Porque elas acham que eu vou rastrear
[03:56 - 03:57] o celular delas pela torre,
[03:57 - 03:57] entendeu?
[03:58 - 03:59] Então, assim,
[03:59 - 04:00] é pra você ver como é que, assim,
[04:00 - 04:02] eu montaria facilmente um formulário
[04:02 - 04:04] com nome, e-mail e telefone
[04:04 - 04:05] pra falar assim,
[04:05 - 04:06] olha, eu vou te mandar um WhatsApp,
[04:07 - 04:08] eu vou te mandar uma mensagem,
[04:08 - 04:08] ele falou,
[04:08 - 04:09] olha, não é assim que começa.
[04:10 - 04:11] Ele até dá o WhatsApp,
[04:11 - 04:13] mas geralmente ele dá o WhatsApp
[04:13 - 04:14] quando ele tá com você
[04:14 - 04:14] frente a frente.
[04:15 - 04:15] Assim,
[04:16 - 04:17] a primeira vez,
[04:17 - 04:18] o primeiro contato,
[04:19 - 04:20] ele tem que pedir
[04:20 - 04:21] o mínimo de informação da pessoa,
[04:22 - 04:22] né,
[04:22 - 04:24] e trabalhar a pessoa
[04:24 - 04:25] pra daí sim
[04:25 - 04:26] ele se sentir confiante
[04:26 - 04:28] e oferecer mais dados pra ele.
[04:28 - 04:30] Eu fiz duas consultorias com ele,
[04:30 - 04:31] né,
[04:31 - 04:32] e eu aprendi muito ali isso daí.
[04:33 - 04:34] Que dependendo do público,
[04:35 - 04:35] o formulário,
[04:35 - 04:37] ele é um problemão, né.
[04:37 - 04:39] Tem campanha que dá errado
[04:39 - 04:41] porque tem um formulário grande lá.
[04:41 - 04:42] E tem muita gente
[04:42 - 04:43] que não acredita nisso,
[04:43 - 04:45] muita gente que não leva isso a sério, né.
[04:45 - 04:46] Aqui na Power Tico, pessoal,
[04:47 - 04:47] por muito tempo também
[04:47 - 04:49] a gente colhe só nome e e-mail.
[04:50 - 04:52] Alguns eventos
[04:52 - 04:53] eu tô pegando o telefone,
[04:53 - 04:55] alguns eu pego o cargo, né,
[04:55 - 04:57] mas eu tô optando
[04:57 - 04:58] por escolher muito
[04:58 - 04:59] o que eu pego da pessoa
[04:59 - 05:01] num formulário, né.
[05:01 - 05:02] E assim,
[05:03 - 05:04] eu não sei qual que é o público de vocês,
[05:05 - 05:05] quem atende aí
[05:05 - 05:06] mais de um cliente, né,
[05:07 - 05:08] é sempre bom pensar nisso,
[05:09 - 05:09] assim,
[05:09 - 05:10] sair um pouquinho da caixa,
[05:10 - 05:11] vamos dizer assim,
[05:12 - 05:12] e pensar assim,
[05:12 - 05:13] olha,
[05:13 - 05:14] pra esse público aqui,
[05:14 - 05:16] eu preciso saber o nome da pessoa,
[05:17 - 05:17] né,
[05:17 - 05:18] eu preciso saber o sobrenome,
[05:18 - 05:19] tem gente que separa,
[05:19 - 05:20] tem que pôr o nome,
[05:20 - 05:21] o sobrenome,
[05:21 - 05:23] você vai usar onde isso, né.
[05:24 - 05:25] Por que, pessoal?
[05:25 - 05:26] Imagina uma campanha
[05:26 - 05:26] de um lead,
[05:27 - 05:28] ninguém usa o sobrenome da pessoa.
[05:29 - 05:31] Você vai poder pegar o primeiro nome,
[05:31 - 05:32] às vezes,
[05:32 - 05:33] pra customizar o e-mail.
[05:34 - 05:34] Olá, Luiz,
[05:34 - 05:35] tudo bem?
[05:35 - 05:35] Aí sim,
[05:36 - 05:36] mas o sobrenome não.
[05:37 - 05:38] Então,
[05:38 - 05:38] eu vou fazer o quê?
[05:39 - 05:41] Eu vou pedir só o nome e o e-mail,
[05:41 - 05:42] o primeiro nome.
[05:43 - 05:43] Mas, Luiz,
[05:43 - 05:45] eu tenho aqui um curso
[05:45 - 05:48] e eu preciso do nome e sobrenome
[05:48 - 05:50] pra poder gerar um certificado pra pessoa.
[05:51 - 05:52] O cara vai comprar o seu curso.
[05:52 - 05:54] Lá pelo gateway de pagamento,
[05:54 - 05:56] você pega todos os dados dele,
[05:56 - 05:57] porque daí sim.
[05:57 - 05:59] Mas enquanto ele for um contato seu,
[06:00 - 06:01] você não vai precisar,
[06:01 - 06:03] você vai gerar o certificado se ele comprar.
[06:03 - 06:04] Se ele não comprou,
[06:04 - 06:05] ele não tem certificado.
[06:06 - 06:07] Lá na hora de comprar,
[06:07 - 06:08] a pessoa entende
[06:08 - 06:09] que ela tem que oferecer o nome,
[06:09 - 06:10] o telefone,
[06:10 - 06:11] o CPF,
[06:11 - 06:12] o hotmart,
[06:12 - 06:13] que eu posso perguntar tudo pro cara.
[06:13 - 06:14] RG, sei lá,
[06:14 - 06:16] eu posso perguntar todos os dados dele.
[06:17 - 06:18] Mas lá é um gateway de pagamento.
[06:18 - 06:19] Lá a pessoa entende
[06:19 - 06:21] que ela tá fazendo uma compra
[06:21 - 06:24] e o uso comum mostra
[06:24 - 06:25] que num processo de compra
[06:25 - 06:27] você vai dar os seus dados mesmo.
[06:28 - 06:28] Então, assim,
[06:29 - 06:30] eu tenho que pensar, pessoal,
[06:30 - 06:32] será que eu preciso dessa informação?
[06:32 - 06:33] Porque vai,
[06:33 - 06:34] na cabeça da pessoa,
[06:35 - 06:36] vai frear ela.
[06:37 - 06:37] Ela vai chegar,
[06:37 - 06:38] ela vai preencher um,
[06:39 - 06:40] às vezes ela olha
[06:40 - 06:41] que o formulário é muito longo,
[06:41 - 06:42] ela não preenche.
[06:43 - 06:44] Já contei pra vocês aqui também
[06:44 - 06:45] um caso,
[06:45 - 06:46] aqui meu mesmo,
[06:47 - 06:48] de uma pessoa que respondeu
[06:48 - 06:49] o e-mail pra mim,
[06:50 - 06:50] brava, né,
[06:50 - 06:52] super xingando,
[06:53 - 06:53] porque eu coloquei,
[06:54 - 06:54] vai xingando assim,
[06:54 - 06:54] tava,
[06:55 - 06:56] o cara não foi legal,
[06:56 - 06:57] mas eu entendi o ponto dele.
[06:58 - 06:59] Eu perguntei lá, né,
[06:59 - 06:59] o cargo,
[06:59 - 07:01] o nome da empresa que trabalha
[07:01 - 07:01] e tava desempregado.
[07:02 - 07:03] Então, assim,
[07:03 - 07:05] tudo isso faz a gente pensar,
[07:05 - 07:05] né,
[07:05 - 07:07] quando eu vou montar um formulário,
[07:08 - 07:08] eu tenho que pensar,
[07:08 - 07:08] nossa,
[07:08 - 07:09] o Malte que me dá
[07:09 - 07:10] uma infinidade de recursos,
[07:11 - 07:11] beleza,
[07:12 - 07:14] mas eu estou montando algo
[07:14 - 07:15] que vai ter um contato direto
[07:15 - 07:16] com uma pessoa,
[07:16 - 07:17] com um ser humano ali,
[07:18 - 07:18] né,
[07:18 - 07:19] até onde eu,
[07:19 - 07:20] aonde eu vou quebrar?
[07:21 - 07:22] Eu usar muitos dados,
[07:23 - 07:23] né,
[07:23 - 07:24] usar muitos recursos do Malte,
[07:24 - 07:27] e eu conseguir fazer com que a pessoa
[07:27 - 07:29] preenche tudo aquilo pra mim.
[07:30 - 07:30] Então,
[07:30 - 07:31] eu sou partidário
[07:31 - 07:35] de montar um formulário simples,
[07:35 - 07:38] você perguntar só o que você precisa,
[07:38 - 07:40] ainda mais numa campanha
[07:40 - 07:42] onde você tá super lá no topo do funil,
[07:42 - 07:42] porque,
[07:43 - 07:43] imagina só,
[07:43 - 07:43] pessoal,
[07:44 - 07:44] eu vou fazer um webinar,
[07:45 - 07:46] eu vou pegar o nome e o e-mail,
[07:46 - 07:47] eu só preciso disso.
[07:48 - 07:48] Aí,
[07:48 - 07:49] na semana que vem,
[07:49 - 07:50] eu faço um outro webinar.
[07:51 - 07:53] eu posso muito bem pegar praquele cara
[07:53 - 07:54] que eu já tenho
[07:54 - 07:55] na minha base,
[07:56 - 07:57] encaminhar ele pra uma landing page,
[07:58 - 08:00] um formulário,
[08:00 - 08:02] pra ele completar o cadastro dele,
[08:02 - 08:02] mas assim,
[08:02 - 08:03] já não é mais a primeira vez
[08:03 - 08:04] que ele fala comigo.
[08:05 - 08:05] Agora,
[08:05 - 08:06] aquela campanha que eu faço
[08:06 - 08:07] lá no anúncio,
[08:07 - 08:08] que o cara vai descobrir eu
[08:08 - 08:09] e vai vir pra cá,
[08:10 - 08:11] essa daí eu faço pequenininha.
[08:12 - 08:12] Então,
[08:12 - 08:13] eu vou ao longo do tempo
[08:13 - 08:15] colher informações,
[08:15 - 08:15] né?
[08:15 - 08:18] Ao longo aí de dois ou três webinars,
[08:18 - 08:20] ou depois do webinar,
[08:20 - 08:21] eu ofereço um e-book,
[08:21 - 08:23] e no e-book pra esse cara
[08:23 - 08:25] que eu já tenho o nome e o e-mail,
[08:26 - 08:27] quando eu for oferecer o e-book,
[08:27 - 08:28] eu ponho mais campos pra ele.
[08:29 - 08:31] Quando eu fizer uma campanha no Facebook,
[08:31 - 08:33] pro cara poder vir direto pra cá,
[08:33 - 08:34] essa landing page aí,
[08:35 - 08:37] eu só vou pegar o nome e o e-mail.
[08:38 - 08:40] Então, eu aprendi a separar isso daí.
[08:40 - 08:40] Assim,
[08:41 - 08:43] é muito mais fácil
[08:43 - 08:44] pra vocês poderem
[08:44 - 08:48] convencer a pessoa
[08:48 - 08:49] a preencher aquilo,
[08:50 - 08:51] porque é um convencimento.
[08:52 - 08:53] Ela vai entrar numa landing page,
[08:54 - 08:55] ela vai ver ali
[08:55 - 08:56] o que você tem a dizer.
[08:56 - 08:57] Aqui nesse livro mostra
[08:57 - 08:59] que as pessoas não leem,
[08:59 - 09:00] as pessoas rastreiam,
[09:01 - 09:04] as pessoas não leem a fundo.
[09:04 - 09:05] Até brinco,
[09:05 - 09:06] que eu coloquei na Universidade de Maltic,
[09:07 - 09:09] em diversos pontos da landing page,
[09:10 - 09:11] que o curso é começando dia 27.
[09:11 - 09:13] Você tem noção da quantidade de pessoas
[09:13 - 09:15] que lá no Maltic mostrou
[09:15 - 09:16] que ele acessou a página cinco vezes
[09:16 - 09:18] e ele perguntou pra mim
[09:18 - 09:19] quando eu ia começar o curso.
[09:20 - 09:22] Mesmo tendo em vários lugares lá
[09:22 - 09:23] quando eu ia começar o curso.
[09:24 - 09:24] Então, assim,
[09:25 - 09:27] é assim que funciona.
[09:27 - 09:28] É essa regra do jogo, entendeu?
[09:29 - 09:29] Então,
[09:29 - 09:31] quando for montar um formulário pessoal,
[09:32 - 09:33] monta um negócio simples,
[09:33 - 09:36] principalmente se for o primeiro contato.
[09:36 - 09:37] você está montando um material
[09:37 - 09:38] de entrada de lead.
[09:39 - 09:40] Ali vai entrar o lead,
[09:41 - 09:42] deixa ele entrar
[09:42 - 09:43] do modo mais facinho possível.
[09:44 - 09:44] Ah, Luiz,
[09:44 - 09:46] mas eu preciso dos dados dele.
[09:47 - 09:48] Aí é questão da estratégia,
[09:48 - 09:49] é questão de você montar
[09:49 - 09:50] outros materiais,
[09:51 - 09:52] outras campanhas aí,
[09:52 - 09:53] outros conteúdos
[09:54 - 09:56] para que você possa cada vez mais
[09:56 - 09:58] explorar esses dados do lead, né?
[09:58 - 10:00] Obter lá a empresa que ele trabalha,
[10:01 - 10:03] obter o número de funcionários da empresa,
[10:03 - 10:04] se ele usa o Maltic,
[10:05 - 10:06] no meu caso aqui, por exemplo, né?
[10:06 - 10:08] Agora, logo de cara,
[10:08 - 10:10] se não vai ter um formulário
[10:10 - 10:11] para o cara poder preencher,
[10:12 - 10:14] tende a dar errado, né?
[10:14 - 10:18] Não é uma das melhores experiências, entendeu?
[10:18 - 10:19] Alguém que tem algum caso
[10:19 - 10:21] que quer compartilhar aí
[10:21 - 10:21] de uso
[10:21 - 10:23] de formulários aí,
[10:23 - 10:25] que fez algum teste
[10:25 - 10:26] e deu certo?
[10:27 - 10:28] Acho que a maioria
[10:28 - 10:29] que usa formulários
[10:29 - 10:30] na Zandpase, né?
[10:31 - 10:33] para poder conseguir lead.
[10:34 - 10:35] Ô Luiz,
[10:35 - 10:36] eu sempre pedi o e-mail,
[10:37 - 10:38] o nome da pessoa
[10:38 - 10:43] e já cheguei a pedir o WhatsApp também, né?
[10:43 - 10:44] Telefone e o WhatsApp, já.
[10:45 - 10:47] Mas nunca pedi nada mais do que isso, não.
[10:48 - 10:49] É, o telefone,
[10:50 - 10:50] geralmente,
[10:50 - 10:52] o pessoal acaba não colocando ele
[10:52 - 10:54] como obrigatório, né?
[10:54 - 10:55] Porque tem gente que realmente...
[10:55 - 10:56] Até porque, assim,
[10:56 - 10:59] a permissão que ele te dá
[10:59 - 11:00] ao informar o e-mail
[11:00 - 11:01] é uma.
[11:01 - 11:03] A permissão que ele dá
[11:03 - 11:04] ao te dar o telefone
[11:04 - 11:06] é totalmente diferente, né?
[11:06 - 11:09] Eu comentei com vocês,
[11:09 - 11:10] acho, na primeira aula
[11:10 - 11:14] que eu me cadastrei aqui na...
[11:14 - 11:15] Estavam andando na minha cidade aqui
[11:15 - 11:16] e me cadastrei
[11:16 - 11:17] num formulário de...
[11:19 - 11:20] para o meu menino
[11:20 - 11:21] poder fazer curso de inglês.
[11:21 - 11:23] E estava legal até então, né?
[11:24 - 11:25] Só que eu marquei
[11:25 - 11:26] uma reunião com o pessoal
[11:26 - 11:26] e acabou que
[11:26 - 11:28] a aula do meu menino atrasou
[11:28 - 11:29] e eu não pude ir
[11:29 - 11:30] no dia que eu marquei
[11:30 - 11:31] a aula com eles, né?
[11:31 - 11:32] E eu avisei, né?
[11:32 - 11:33] Que eu não podia ir.
[11:34 - 11:35] Só que desde então
[11:35 - 11:36] eu recebi
[11:36 - 11:38] 22 ligações
[11:38 - 11:38] dos caras.
[11:39 - 11:40] Em dois...
[11:40 - 11:41] Em três dias.
[11:41 - 11:42] 22 ligações.
[11:43 - 11:44] E aí eu retornei.
[11:44 - 11:44] Falei,
[11:44 - 11:44] ó, moço,
[11:44 - 11:44] seguinte,
[11:45 - 11:45] eu marquei com você
[11:45 - 11:46] e eu não podia aviser
[11:46 - 11:47] que eu não pude ir.
[11:47 - 11:48] Falei que eu vou remarcar,
[11:49 - 11:49] né?
[11:50 - 11:50] Mas, assim,
[11:50 - 11:51] eu falei,
[11:51 - 11:51] ó,
[11:51 - 11:52] tá me incomodando muito.
[11:52 - 11:53] A moça começa a me ligar
[11:53 - 11:55] às sete e meia da manhã
[11:55 - 11:56] e chegou a me ligar
[11:56 - 11:57] quase dez da noite.
[11:57 - 11:58] E eu falei,
[11:58 - 11:59] eu vou te mandar um print
[11:59 - 11:59] aqui pelo WhatsApp
[11:59 - 12:01] da quantidade de ligações
[12:01 - 12:02] que vocês fizeram.
[12:02 - 12:03] Então, assim,
[12:03 - 12:04] a permissão que a gente dá,
[12:04 - 12:04] pessoal,
[12:04 - 12:06] quando a pessoa me fornece
[12:06 - 12:07] o telefone,
[12:07 - 12:08] ela é diferente.
[12:08 - 12:09] Eu tenho que ser
[12:09 - 12:11] muito mais cuidadoso,
[12:11 - 12:12] porque é algo que incomoda
[12:12 - 12:13] muito mais, né?
[12:14 - 12:15] Acho que a maioria de vocês aqui
[12:15 - 12:16] tem um celular
[12:16 - 12:18] e tem o e-mail no celular
[12:18 - 12:21] e acredito que a maioria
[12:21 - 12:23] não tem notificação no e-mail, né?
[12:24 - 12:25] Mas tem no WhatsApp,
[12:25 - 12:25] tem no telefone.
[12:25 - 12:26] O telefone toca,
[12:26 - 12:27] ele faz barulho.
[12:27 - 12:28] O WhatsApp toca,
[12:28 - 12:29] faz barulho.
[12:29 - 12:30] Mas, geralmente,
[12:31 - 12:33] quando o e-mail recebe lá um e-mail,
[12:33 - 12:34] ele não faz nada.
[12:34 - 12:35] No meu aqui, por exemplo,
[12:35 - 12:36] não faz barulho.
[12:37 - 12:38] Notificações importantes,
[12:39 - 12:40] o meu Gmail mostra, né?
[12:40 - 12:41] que o Gmail classificou
[12:41 - 12:42] como importante, ele mostra.
[12:43 - 12:43] Mas, assim,
[12:44 - 12:45] o e-mail,
[12:45 - 12:45] ele é um canal
[12:45 - 12:46] que você consegue ser
[12:46 - 12:47] um pouco mais ativo com ele.
[12:48 - 12:49] Então, se eles me mandassem
[12:49 - 12:50] um e-mail por dia,
[12:50 - 12:52] perguntando se cada dia
[12:52 - 12:53] me respondesse lá um e-mail,
[12:54 - 12:56] seria menos chato.
[12:57 - 12:59] Agora, ficar ligando insistentemente,
[13:00 - 13:02] assim, já é diferente, né?
[13:02 - 13:05] É uma permissão que a gente não dá, né?
[13:05 - 13:06] É um canal muito sensível
[13:06 - 13:08] que está sendo muito explorado.
[13:08 - 13:09] Aí é complicado, entendeu?
[13:09 - 13:10] Então,
[13:10 - 13:13] alguém tem algum comentário
[13:13 - 13:13] sobre isso daí?
[13:13 - 13:15] Sobre formulários?
[13:16 - 13:17] É, na verdade,
[13:18 - 13:20] eu até pensei em colocar
[13:20 - 13:21] em formulário
[13:21 - 13:21] e não funciona.
[13:22 - 13:23] O que se faz hoje
[13:23 - 13:26] é você colocar um call to action
[13:26 - 13:28] e oferecer um grupo
[13:28 - 13:30] no WhatsApp
[13:30 - 13:31] ou especificamente no Telegram.
[13:32 - 13:32] Ou seja,
[13:33 - 13:33] e mesmo assim,
[13:34 - 13:35] tem que controlar
[13:35 - 13:36] a quantidade de mensagens.
[13:37 - 13:37] Exatamente.
[13:37 - 13:39] alguém pegou
[13:39 - 13:40] meu celular
[13:40 - 13:42] e me colocou,
[13:42 - 13:43] fez uma interação
[13:43 - 13:44] comigo hoje,
[13:44 - 13:45] desse pessoal
[13:45 - 13:46] de marketing digital,
[13:47 - 13:47] que eu recebi
[13:47 - 13:49] dez mensagens automáticas
[13:49 - 13:50] uma em seguir a outra.
[13:50 - 13:51] Isso foi ontem,
[13:51 - 13:52] um cara famosinho aí.
[13:53 - 13:55] Também está um abuso
[13:55 - 13:56] do uso dessa ferramenta.
[13:58 - 13:59] E assim,
[13:59 - 14:00] ali a chance
[14:00 - 14:01] de você ganhar um bloco
[14:01 - 14:02] ou de você
[14:02 - 14:03] se queimar
[14:03 - 14:05] com a pessoa, né?
[14:05 - 14:06] Então, sim,
[14:06 - 14:06] que eu falo assim,
[14:06 - 14:07] olha gente,
[14:07 - 14:09] no formulário seu,
[14:09 - 14:10] você vai usar o WhatsApp?
[14:10 - 14:11] Você vai usar
[14:11 - 14:12] algum tipo de mensagem?
[14:13 - 14:13] Não.
[14:13 - 14:14] Então,
[14:14 - 14:14] nesse momento
[14:14 - 14:15] não pede.
[14:16 - 14:17] Mas quando for utilizar,
[14:17 - 14:18] quando colocar lá
[14:18 - 14:19] um campinho,
[14:19 - 14:20] põe embaixo
[14:20 - 14:21] os termos,
[14:21 - 14:21] escreva,
[14:22 - 14:23] que nem o Pé falou,
[14:23 - 14:25] eu entro em grupo também.
[14:25 - 14:26] Esses dias mesmo,
[14:26 - 14:28] eu estava aqui na minha cidade,
[14:28 - 14:28] tem um grupo aqui
[14:28 - 14:29] de carro,
[14:30 - 14:30] e eu estava
[14:30 - 14:32] sendo de bobeira,
[14:32 - 14:32] que eu falava,
[14:32 - 14:33] quero ver
[14:33 - 14:34] quando que está meu carro.
[14:35 - 14:36] E eu entrei no grupo,
[14:36 - 14:36] entrei no grupo,
[14:36 - 14:37] pesquisei,
[14:37 - 14:37] perguntei,
[14:37 - 14:38] depois eu saí.
[14:39 - 14:39] Então, sim,
[14:39 - 14:40] mas quando você entra no grupo,
[14:40 - 14:42] você vê que uma galera responde,
[14:42 - 14:43] então o celular
[14:43 - 14:44] fica movimentado mesmo.
[14:45 - 14:46] Mas eu entrei ali,
[14:46 - 14:47] eu pesquisei e entrei lá.
[14:48 - 14:48] É diferente
[14:48 - 14:50] de alguém me colocar
[14:50 - 14:50] nisso daí
[14:50 - 14:52] e eu começar a receber.
[14:52 - 14:54] Tem uma ótica aqui,
[14:55 - 14:56] aqui na minha cidade,
[14:56 - 14:57] que ela tem um grupo.
[14:57 - 14:58] E nesse grupo,
[14:58 - 14:59] ela faz as promoções
[14:59 - 15:00] no grupo.
[15:01 - 15:03] E quando você vai
[15:03 - 15:03] na ótica,
[15:04 - 15:05] eu fui na ótica
[15:05 - 15:06] e conversei lá com eles,
[15:06 - 15:06] ela falou,
[15:07 - 15:08] você quer entrar no nosso grupo?
[15:08 - 15:10] Eu sempre posso promoção lá.
[15:10 - 15:11] Depois eu falei,
[15:11 - 15:12] ah, eu não gosto muito
[15:12 - 15:13] de grupo, não.
[15:13 - 15:14] A gente só faz isso.
[15:15 - 15:15] Eu falei,
[15:16 - 15:16] ah, beleza.
[15:16 - 15:16] Eu peguei e entendi.
[15:17 - 15:17] Eu estou no grupo lá,
[15:17 - 15:18] está silenciado.
[15:18 - 15:18] Mas assim,
[15:18 - 15:19] uma ou duas vezes por semana,
[15:20 - 15:20] ela fala,
[15:20 - 15:21] olha gente,
[15:21 - 15:22] vem fazer o exame de graça,
[15:22 - 15:22] olha,
[15:22 - 15:23] é uma armação nova
[15:23 - 15:24] que chegou aqui.
[15:24 - 15:25] É o tipo de grupo
[15:25 - 15:25] que assim,
[15:26 - 15:26] eu não olho sempre,
[15:27 - 15:27] mas de vez em quando
[15:27 - 15:28] eu dou uma espiadinha,
[15:28 - 15:29] mas não me incomoda.
[15:30 - 15:32] Está silenciado,
[15:32 - 15:32] então assim,
[15:32 - 15:33] ele recebe mensagem,
[15:33 - 15:34] mas eu até hoje
[15:34 - 15:35] não saí desse grupo.
[15:36 - 15:37] Ele não me incomodou
[15:37 - 15:38] ao ponto de sair.
[15:38 - 15:39] Talvez um dia que eu for lá
[15:39 - 15:40] e troque meu óculos,
[15:40 - 15:42] eu quero mesmo trocar meu óculos,
[15:42 - 15:43] mas assim,
[15:43 - 15:45] vai ficar ali por enquanto.
[15:45 - 15:45] Então assim,
[15:45 - 15:47] eles estão sabendo usar o canal.
[15:48 - 15:48] Não está invasivo,
[15:48 - 15:49] não está chato,
[15:50 - 15:51] não está toda hora
[15:51 - 15:53] pingando mensagem ali.
[15:53 - 15:55] As pessoas fazem perguntas legais,
[15:56 - 15:57] teve um dia que uma moça
[15:57 - 15:57] entrou lá e falou,
[15:58 - 15:58] olha,
[15:59 - 16:00] é véspera de feriado,
[16:00 - 16:01] eu fiz a minha compra,
[16:01 - 16:01] eu vou receber hoje
[16:01 - 16:03] ou só segunda-feira?
[16:03 - 16:04] A moça falou,
[16:04 - 16:04] olha,
[16:04 - 16:05] a gente já tem que chegar,
[16:06 - 16:07] a gente entrega para você
[16:07 - 16:08] por motoboy,
[16:08 - 16:09] se você quiser.
[16:09 - 16:10] Então assim,
[16:10 - 16:10] é uma informação
[16:10 - 16:11] que aconteceu ali
[16:11 - 16:12] que eu vi,
[16:12 - 16:12] que eu gostei.
[16:13 - 16:14] Não foi eu que perguntei,
[16:14 - 16:16] mas você percebe
[16:16 - 16:16] que o grupo é útil,
[16:17 - 16:17] né?
[16:17 - 16:18] É um grupo legal.
[16:18 - 16:18] Eu falei,
[16:18 - 16:19] nossa, legal, né?
[16:19 - 16:20] Se for um fim de semana
[16:20 - 16:22] estendido e chegar ao meu óculos,
[16:22 - 16:23] eles me entregam por moto,
[16:23 - 16:24] né?
[16:24 - 16:24] Motoboy.
[16:25 - 16:27] Então ali é um caso
[16:27 - 16:28] que eu entendi
[16:28 - 16:29] que é um caso legal,
[16:29 - 16:30] né?
[16:30 - 16:31] De uso da ferramenta,
[16:31 - 16:33] mas ficar muito atento,
[16:33 - 16:33] tá gente?
[16:33 - 16:33] Assim,
[16:33 - 16:35] pedir a permissão para a pessoa,
[16:35 - 16:37] quando você pedir o telefone,
[16:37 - 16:38] quiser colocar lá
[16:38 - 16:39] um checkboxzinho,
[16:39 - 16:40] olha,
[16:40 - 16:41] você permite que a gente
[16:41 - 16:42] recebe um WhatsApp?
[16:42 - 16:43] Você permite que a gente
[16:43 - 16:45] converse aí sobre
[16:45 - 16:46] com você,
[16:46 - 16:48] é legal também,
[16:48 - 16:49] é bom ter no Malti
[16:49 - 16:50] também isso daí,
[16:50 - 16:51] na hora de montar uma campanha
[16:51 - 16:52] para fazer o disparo,
[16:52 - 16:55] é bom ter um campinho lá,
[16:55 - 16:55] um campinho
[16:55 - 16:56] boleano
[16:56 - 16:58] ou uma tag
[16:58 - 16:58] ou alguma outra coisa
[16:58 - 16:59] para falar,
[16:59 - 16:59] olha,
[16:59 - 16:59] essa pessoa aqui,
[17:00 - 17:02] ela falou que ela aceita
[17:02 - 17:04] receber mensagens
[17:04 - 17:05] pelo WhatsApp, né?
[17:05 - 17:06] Então, assim,
[17:06 - 17:07] é importante, tá gente?
[17:07 - 17:07] Já que ela vai colher
[17:07 - 17:09] informação no contato,
[17:09 - 17:11] também colhe a permissão,
[17:11 - 17:11] né?
[17:12 - 17:12] A permissão,
[17:12 - 17:12] no caso,
[17:13 - 17:14] a pessoa dizer
[17:14 - 17:15] que ela aceita,
[17:15 - 17:16] principalmente
[17:16 - 17:18] no caso
[17:18 - 17:19] do telefone, né?
[17:19 - 17:19] Porque
[17:19 - 17:20] eu acho que assim,
[17:20 - 17:21] o SMS,
[17:21 - 17:22] ele é menos invasido,
[17:23 - 17:24] o WhatsApp,
[17:24 - 17:25] ele incomoda,
[17:25 - 17:25] agora,
[17:26 - 17:27] ficar ligando,
[17:27 - 17:28] aí é complicado, né?
[17:29 - 17:29] Então, assim,
[17:30 - 17:31] ficar atento, tá gente?
[17:31 - 17:32] Nesse sentido, assim,
[17:32 - 17:34] de colher informação,
[17:34 - 17:34] tá?
[17:35 - 17:37] É, eu tenho até uma observação
[17:37 - 17:39] em relação a esse sujeito
[17:39 - 17:42] que me mandou nove mensagens,
[17:42 - 17:44] uma atrás da outra,
[17:44 - 17:45] pelo WhatsApp ontem,
[17:46 - 17:47] e ele fez
[17:47 - 17:48] até uma coisa
[17:48 - 17:49] de automatização
[17:49 - 17:51] que deu errado, né?
[17:51 - 17:51] Por exemplo,
[17:52 - 17:53] o PEP é um apelido
[17:53 - 17:55] e a razão social lá,
[17:55 - 17:55] quer dizer,
[17:56 - 17:56] da minha empresa
[17:56 - 17:58] é PC Educacional,
[17:58 - 17:59] hoje,
[17:59 - 17:59] na verdade,
[17:59 - 18:00] era PEP Consultoria.
[18:01 - 18:02] O que o sujeito fez?
[18:02 - 18:03] Ele falou assim,
[18:04 - 18:05] Oi, tudo bem, PC?
[18:06 - 18:07] Ou seja,
[18:07 - 18:08] ele buscou
[18:08 - 18:09] o nome PC.
[18:10 - 18:10] Enriqueceu.
[18:11 - 18:13] Ele enriqueceu o contato
[18:13 - 18:14] pegando a razão social, né?
[18:15 - 18:16] Isso, exatamente.
[18:16 - 18:17] O que nem sempre fica legal.
[18:17 - 18:18] Eu recebo um montão
[18:18 - 18:19] de Olá Talk,
[18:20 - 18:21] porque a razão da partida
[18:21 - 18:22] é Talk Labs.
[18:23 - 18:23] Então,
[18:23 - 18:24] o que a gente recebe
[18:24 - 18:24] de e-mail Olá Talk,
[18:25 - 18:26] a gente até vira piadinha
[18:26 - 18:27] e põe no canal nosso aqui,
[18:27 - 18:27] sabe?
[18:27 - 18:28] Olá, o Talk,
[18:28 - 18:28] quem que é o Talk?
[18:31 - 18:32] Mas é, cara.
[18:33 - 18:33] Então, assim,
[18:34 - 18:34] isso que ele falou, pessoal,
[18:34 - 18:35] é verdade, né?
[18:35 - 18:36] Quando você for enriquecer
[18:36 - 18:37] o contato,
[18:37 - 18:38] tem uma noção
[18:38 - 18:39] do que está buscando, né?
[18:42 - 18:42] É ruim, né,
[18:43 - 18:43] o PEP?
[18:43 - 18:44] É PEP, né?
[18:44 - 18:44] É ruim, né,
[18:44 - 18:45] quando faz isso,
[18:45 - 18:47] que não fica legal, né?
[18:47 - 18:48] Rolar PC, né?
[18:49 - 18:49] Exatamente.
[18:50 - 18:50] E, assim,
[18:50 - 18:51] dá para ver
[18:51 - 18:52] que é um investimento
[18:52 - 18:53] bem alto.
[18:54 - 18:54] Para buscar isso?
[18:55 - 18:56] É um projeto aí
[18:56 - 18:57] de coaching,
[18:58 - 18:59] mentoria de São Paulo,
[18:59 - 19:00] um projeto bem grande,
[19:00 - 19:01] quer dizer,
[19:01 - 19:02] teoricamente bem profissional,
[19:03 - 19:05] mas só analisando assim
[19:05 - 19:07] nove mensagens,
[19:08 - 19:09] só o tempo
[19:09 - 19:10] que ele mandou
[19:10 - 19:10] de uma para a outra
[19:10 - 19:12] foi zero segundo.
[19:12 - 19:13] Um, dois, três,
[19:13 - 19:14] quatro, cinco, seis,
[19:14 - 19:14] e ali ele cometeu
[19:14 - 19:15] seis erros.
[19:16 - 19:16] É.
[19:17 - 19:19] Ele estava mandando
[19:19 - 19:20] WhatsApp pelo Maltic.
[19:21 - 19:22] Estava mandando
[19:22 - 19:23] WhatsApp seguido ali, né?
[19:24 - 19:27] Esse também
[19:27 - 19:28] é uma outra questão, né?
[19:28 - 19:30] Na comunicação ali, né?
[19:30 - 19:31] Outra coisa, pessoal,
[19:31 - 19:32] que eu acho legal
[19:32 - 19:33] a gente falar
[19:33 - 19:33] do formulário,
[19:35 - 19:36] além de buscar
[19:36 - 19:37] o que precisa,
[19:38 - 19:39] é você saber
[19:39 - 19:41] como,
[19:41 - 19:41] a gente vai ver
[19:41 - 19:42] como é que faz
[19:42 - 19:43] para criar, né?
[19:43 - 19:43] Um formulário,
[19:43 - 19:44] mas como que você
[19:44 - 19:46] solicita isso, né?
[19:47 - 19:47] Como que você
[19:47 - 19:48] escreve ali
[19:48 - 19:49] para a pessoa
[19:49 - 19:51] poder permitir, né?
[19:52 - 19:52] Então, assim, pessoal,
[19:53 - 19:54] quando você for usar
[19:54 - 19:55] um formulário do Maltic,
[19:55 - 19:56] você vai criar
[19:56 - 19:57] um formulário no Maltic,
[19:58 - 19:59] você vai adicionar
[19:59 - 20:00] os campos pelo Maltic,
[20:01 - 20:02] e tudo acontece
[20:02 - 20:03] pelo Maltic.
[20:03 - 20:04] Além disso,
[20:04 - 20:06] caso você não queira,
[20:06 - 20:06] fala, Luiz,
[20:06 - 20:07] não quero usar
[20:07 - 20:08] um form do Maltic.
[20:09 - 20:10] Eu comprei uma licença
[20:10 - 20:11] do Elementor Pro
[20:11 - 20:12] e eu quero montar
[20:12 - 20:13] no Elementor Pro.
[20:14 - 20:16] Não existe ligação,
[20:16 - 20:16] tá, gente?
[20:16 - 20:17] Nesse form que você
[20:17 - 20:18] faz no WordPress
[20:18 - 20:20] com o form do Maltic.
[20:20 - 20:21] Quando você usar
[20:21 - 20:23] um formulário externo,
[20:23 - 20:24] você vai ter que
[20:24 - 20:25] se comunicar com o Maltic
[20:25 - 20:26] através da API.
[20:26 - 20:27] Então, não tem nada a ver
[20:27 - 20:28] com o formulário aqui.
[20:28 - 20:29] O que eu vejo, às vezes,
[20:29 - 20:30] é o pessoal montar
[20:30 - 20:31] no Elementor
[20:31 - 20:31] no formulário
[20:31 - 20:32] e vir no Maltic
[20:32 - 20:33] e montar um igual,
[20:33 - 20:33] entendeu?
[20:34 - 20:35] Não precisa,
[20:35 - 20:37] não é assim que funciona, né?
[20:37 - 20:38] Ou você usa o Maltic
[20:38 - 20:40] ou você usa o externo.
[20:41 - 20:41] O externo
[20:41 - 20:43] vai ter os prós e contras,
[20:43 - 20:44] mas o Maltic
[20:44 - 20:45] vai ter prós e contras.
[20:46 - 20:47] O que eu posso adiantar
[20:47 - 20:48] para vocês hoje,
[20:48 - 20:48] assim,
[20:48 - 20:50] que é o maior contra
[20:50 - 20:51] do Maltic
[20:51 - 20:53] é em termos visuais, né?
[20:54 - 20:54] Ele não vem
[20:54 - 20:55] com uma carinha
[20:55 - 20:56] muito bonita.
[20:57 - 20:57] e aí tem um,
[20:58 - 20:59] o que eu posso usar
[20:59 - 21:00] como defesa também
[21:00 - 21:00] disso daí,
[21:01 - 21:02] é que geralmente
[21:02 - 21:03] o tema que você usa,
[21:03 - 21:04] o seu WordPress,
[21:05 - 21:06] ele que tem que formatar
[21:06 - 21:07] o formulário.
[21:08 - 21:09] Então, o Maltic,
[21:09 - 21:10] ele parte desse princípio.
[21:10 - 21:10] Eu vou te dar
[21:10 - 21:11] um formulário
[21:11 - 21:13] sem formatação
[21:13 - 21:14] e você precisa
[21:14 - 21:15] me formatar, né?
[21:16 - 21:16] O Maltic
[21:16 - 21:17] permite também, pessoal,
[21:17 - 21:19] que você crie temas
[21:19 - 21:20] para formulário.
[21:20 - 21:21] Então, imagina
[21:21 - 21:22] que você monta
[21:22 - 21:22] muito formulário
[21:22 - 21:23] no seu Maltic
[21:23 - 21:24] e você tem aí
[21:24 - 21:25] um desenvolvedor,
[21:25 - 21:26] você tem alguém
[21:26 - 21:26] que presta algum tipo
[21:26 - 21:27] de serviço para você
[21:27 - 21:28] e em uma horinha,
[21:28 - 21:29] duas horinhas,
[21:29 - 21:30] no máximo,
[21:30 - 21:31] ele consegue deixar
[21:31 - 21:32] o seu formulário bonito.
[21:33 - 21:34] Qual que é a vantagem disso?
[21:34 - 21:35] Sempre que você for usar
[21:35 - 21:36] um formulário,
[21:36 - 21:38] você escolhe aquele tema,
[21:38 - 21:39] então seus formulários
[21:39 - 21:40] ficam todos iguais, né?
[21:40 - 21:41] Em questão de aparência,
[21:41 - 21:42] o tamanho do campo,
[21:43 - 21:44] a cor do botão,
[21:44 - 21:45] a cor dos rótulos,
[21:45 - 21:46] o espaçamento.
[21:47 - 21:48] Então, o Maltic,
[21:49 - 21:50] ele por padrão
[21:50 - 21:51] não formata,
[21:52 - 21:53] você pode criar um tema
[21:53 - 21:55] para formatar
[21:55 - 21:56] e você também pode
[21:56 - 21:58] utilizar aí um CSS,
[21:59 - 22:01] algum outro script
[22:01 - 22:03] para você poder formatar
[22:03 - 22:03] o formulário.
[22:04 - 22:05] Beleza?
[22:05 - 22:05] Todo mundo aqui
[22:05 - 22:06] já teve um problema
[22:06 - 22:06] com a aparência
[22:06 - 22:07] do formulário do Maltic,
[22:07 - 22:08] tenho certeza, né?
[22:08 - 22:08] Então,
[22:09 - 22:10] é um tópico aí
[22:10 - 22:11] bem discutido, né?
[22:11 - 22:13] Mas é essa a ideia,
[22:13 - 22:13] tá, gente?
[22:13 - 22:15] Assim, é essa a ideia dele, né?
[22:15 - 22:16] A gente dá um formulário
[22:16 - 22:17] simples mesmo
[22:17 - 22:19] e você é o encarregado
[22:19 - 22:20] aí de dar uma cara
[22:20 - 22:20] para ele,
[22:20 - 22:21] dar uma aparência
[22:21 - 22:21] para ele.
[22:22 - 22:23] Depois,
[22:23 - 22:24] eu compartilho no Telegram
[22:24 - 22:25] com vocês
[22:25 - 22:25] e eu vou pôr aqui
[22:25 - 22:26] na aula também,
[22:26 - 22:28] no corpo ali da aula,
[22:28 - 22:29] eu vou pôr um link
[22:29 - 22:30] de um repositório
[22:30 - 22:30] que eu tenho no GitHub
[22:30 - 22:32] onde eu tenho
[22:32 - 22:33] alguns modelos
[22:33 - 22:34] de formulário
[22:34 - 22:35] você só copia
[22:35 - 22:36] e cola no seu WordPress
[22:36 - 22:38] e ele já formata
[22:38 - 22:38] para você.
[22:39 - 22:39] É bem simples,
[22:40 - 22:41] mas serve como base também
[22:41 - 22:42] para quem conhece
[22:42 - 22:42] um pouco aí
[22:42 - 22:43] de CSS
[22:43 - 22:44] ou assim,
[22:44 - 22:45] olhando assim
[22:45 - 22:45] dá para você poder
[22:45 - 22:47] modificar.
[22:47 - 22:48] que a gente não faz mal
[22:48 - 22:49] a essa sobre isso também.
[22:50 - 22:51] Mas entenda o seguinte,
[22:51 - 22:52] quando você usar
[22:52 - 22:53] um form do Maltic,
[22:53 - 22:54] você é o responsável
[22:54 - 22:55] por dar uma aparência
[22:55 - 22:56] para ele, tá?
[22:56 - 22:58] Ou usa um tema, né?
[22:58 - 22:59] O Maltic já vem
[22:59 - 23:00] com alguns temas,
[23:01 - 23:02] eu particularmente
[23:02 - 23:03] uso uns temas
[23:03 - 23:04] do Maltic mesmo,
[23:04 - 23:04] assim,
[23:05 - 23:06] para mim o formulário
[23:06 - 23:07] ali está ok,
[23:08 - 23:08] mas tem muita gente
[23:08 - 23:09] que gosta mesmo
[23:09 - 23:10] de ir ali
[23:10 - 23:11] e customizar,
[23:11 - 23:12] ir mais a fundo
[23:12 - 23:12] na questão
[23:12 - 23:13] do design, né?
[23:14 - 23:14] Tudo bem,
[23:14 - 23:16] é bom mesmo isso aí,
[23:16 - 23:17] é um caminho bom,
[23:17 - 23:18] mas entenda
[23:18 - 23:18] que você vai ter
[23:18 - 23:19] que fazer isso daí, tá?
[23:19 - 23:20] O Maltic
[23:20 - 23:20] não vai te ajudar
[23:20 - 23:21] em relação a isso, né?
[23:21 - 23:22] Ele não tem
[23:22 - 23:24] nenhum formatador,
[23:24 - 23:25] nenhum editor ali
[23:25 - 23:26] que permite
[23:26 - 23:27] que você mude
[23:27 - 23:28] a aparência
[23:28 - 23:29] do formulário,
[23:29 - 23:29] tá bom?
[23:31 - 23:32] Pessoal,
[23:32 - 23:33] para criar um formulário
[23:33 - 23:34] do Maltic
[23:34 - 23:34] é simples,
[23:35 - 23:35] eu vou vir aqui
[23:35 - 23:36] em formulários, né?
[23:36 - 23:37] E eu vou clicar em novo.
[23:39 - 23:40] Eu tenho dois tipos
[23:40 - 23:40] de formulário.
[23:41 - 23:42] Eu tenho um form
[23:42 - 23:43] de campanha
[23:43 - 23:45] e um form autônomo.
[23:45 - 23:46] Existe uma diferença
[23:46 - 23:47] muito grande
[23:47 - 23:48] nos dois, né?
[23:48 - 23:49] E é bom vocês
[23:49 - 23:50] conhecerem os dois.
[23:51 - 23:51] O formulário
[23:51 - 23:52] de campanha,
[23:53 - 23:55] ele só vai ser utilizado
[23:55 - 23:55] para estartar
[23:55 - 23:56] uma campanha.
[23:57 - 23:58] Esse formulário,
[23:58 - 23:59] o formulário em si
[23:59 - 24:01] não faz mais nada, né?
[24:01 - 24:02] Ele não vai ter
[24:02 - 24:03] nenhum tipo de ação,
[24:04 - 24:05] ele só vai ser
[24:05 - 24:05] uma fonte
[24:05 - 24:06] de contatos
[24:06 - 24:07] para a campanha.
[24:08 - 24:10] Qual é a vantagem
[24:10 - 24:10] disso?
[24:11 - 24:11] É uma maneira
[24:11 - 24:12] que você tem
[24:12 - 24:13] de injetar um contato
[24:13 - 24:14] na campanha
[24:14 - 24:14] diretamente.
[24:15 - 24:15] Então,
[24:15 - 24:16] eu preenchi meu nome
[24:16 - 24:16] e meu e-mail,
[24:17 - 24:18] apertei enviar,
[24:18 - 24:19] já estou na campanha.
[24:20 - 24:20] Então,
[24:20 - 24:21] você consegue ganhar
[24:21 - 24:22] um tempo grande
[24:22 - 24:24] usando esse modelo
[24:24 - 24:24] de campanha.
[24:25 - 24:27] Qual é a desvantagem
[24:27 - 24:27] dele?
[24:28 - 24:28] Geralmente,
[24:29 - 24:29] você vai querer
[24:29 - 24:31] colocar manualmente
[24:31 - 24:31] contatos
[24:31 - 24:32] nessa campanha.
[24:32 - 24:33] Ou em algum momento,
[24:33 - 24:34] você vai querer
[24:34 - 24:34] colocar outros leads
[24:34 - 24:35] na campanha.
[24:36 - 24:36] E nesse caso,
[24:36 - 24:37] você não está
[24:37 - 24:38] preenchendo o formulário,
[24:38 - 24:38] você está pegando
[24:38 - 24:39] um segmento,
[24:39 - 24:40] você está segmentando
[24:40 - 24:41] alguma coisa ali.
[24:41 - 24:42] Então,
[24:42 - 24:42] quando você usa
[24:42 - 24:43] um form de campanha,
[24:43 - 24:45] você é obrigatório
[24:45 - 24:46] a preencher esse form.
[24:46 - 24:47] Luiz,
[24:47 - 24:47] eu tenho aqui
[24:47 - 24:48] mil contatos
[24:48 - 24:49] que eu queria
[24:49 - 24:50] que esses mil contatos
[24:50 - 24:51] também passassem
[24:51 - 24:52] pela campanha.
[24:52 - 24:53] Não tenho o que fazer,
[24:53 - 24:53] gente.
[24:53 - 24:54] Não é assim
[24:54 - 24:54] que ele funciona.
[24:55 - 24:57] Teria que esses mil contatos
[24:57 - 24:58] preencher o formulário seu.
[24:59 - 24:59] Por quê?
[24:59 - 25:00] Porque você está usando
[25:00 - 25:01] um formulário
[25:01 - 25:02] como origem de campanha.
[25:04 - 25:04] Então,
[25:04 - 25:06] é um recurso
[25:06 - 25:06] que o Mount
[25:06 - 25:06] que dá,
[25:07 - 25:08] tem assim
[25:08 - 25:09] a sua aplicabilidade,
[25:09 - 25:11] ele é bem mais simples,
[25:11 - 25:12] então ele funciona
[25:12 - 25:13] para você poder
[25:13 - 25:14] ganhar esse tempo
[25:14 - 25:15] de preencher
[25:15 - 25:15] e já entrou,
[25:16 - 25:16] porém,
[25:16 - 25:17] te dá essa limitação.
[25:18 - 25:19] Vai ter que sempre
[25:19 - 25:20] preencher esse formulário
[25:20 - 25:21] para poder entrar.
[25:22 - 25:23] Tudo bem aqui,
[25:23 - 25:23] pessoal,
[25:23 - 25:24] em questão
[25:24 - 25:26] do form de campanha?
[25:27 - 25:28] Quando você usar ele,
[25:28 - 25:29] vai ter que preencher ele
[25:29 - 25:31] para poder entrar na campanha?
[25:32 - 25:33] E aí eu tenho
[25:33 - 25:34] o formulário autônomo,
[25:34 - 25:36] que é esse roxinho aqui.
[25:36 - 25:37] Esse formulário autônomo,
[25:37 - 25:39] ele é extremamente flexível,
[25:40 - 25:41] porém,
[25:41 - 25:42] esse formulário autônomo
[25:42 - 25:44] não starta uma campanha.
[25:44 - 25:45] O de campanha
[25:45 - 25:46] starta a campanha,
[25:46 - 25:46] o autônomo
[25:46 - 25:48] não starta a campanha.
[25:48 - 25:50] O que o autônomo faz?
[25:50 - 25:51] Geralmente,
[25:51 - 25:52] como que eu uso ele?
[25:52 - 25:53] Eu vou montar o formulário,
[25:54 - 25:55] assim que a pessoa preencher,
[25:55 - 25:56] eu vou dar uma tag
[25:56 - 25:57] para ela,
[25:57 - 25:58] por exemplo,
[25:58 - 26:01] preencher o form 50,
[26:01 - 26:02] por exemplo,
[26:02 - 26:04] o formulário de preencher
[26:04 - 26:05] o formulário de contato,
[26:05 - 26:06] qualquer nome de tag.
[26:07 - 26:08] Ele preencheu,
[26:08 - 26:09] ele vai receber essa tag.
[26:10 - 26:12] Aí eu vou criar um segmento
[26:12 - 26:14] que vai filtrar essa tag.
[26:14 - 26:15] Eu posso até colocar
[26:15 - 26:16] outros filtros
[26:16 - 26:17] para pegar outras pessoas
[26:17 - 26:17] na minha base.
[26:18 - 26:19] Esse segmento
[26:19 - 26:20] é o que vai startar
[26:20 - 26:21] uma campanha.
[26:21 - 26:22] Então eu vou ter
[26:22 - 26:23] a facilidade
[26:23 - 26:25] de colocar uma campanha,
[26:25 - 26:26] uma automação ali,
[26:26 - 26:27] todo mundo
[26:27 - 26:28] que preencheu
[26:28 - 26:28] o formulário
[26:28 - 26:30] através da tag
[26:30 - 26:31] e quem mais
[26:31 - 26:31] eu quiser
[26:31 - 26:33] através dos filtros
[26:33 - 26:34] do segmento.
[26:34 - 26:35] Entenderam, pessoal,
[26:35 - 26:36] a diferença de um e outro?
[26:37 - 26:38] O de campanha
[26:38 - 26:39] tem que preencher.
[26:40 - 26:41] O autônomo,
[26:41 - 26:42] ele vai aplicar
[26:42 - 26:43] uma tag ali
[26:43 - 26:44] e a pessoa vai entrar
[26:44 - 26:44] em uma campanha
[26:44 - 26:46] através de um segmento.
[26:46 - 26:47] Pegaram essa parte aqui?
[26:49 - 26:50] Eu acho que 100%
[26:50 - 26:51] dos meus formulários
[26:51 - 26:52] são autônomos,
[26:52 - 26:53] porque tem uma questão
[26:53 - 26:54] a mais aí.
[26:55 - 26:56] O form de campanha,
[26:57 - 26:58] toda a lógica
[26:58 - 26:59] do formulário,
[26:59 - 27:00] toda a lógica
[27:00 - 27:01] ali de dados
[27:01 - 27:02] fica na campanha.
[27:02 - 27:03] Ah, Luiz,
[27:03 - 27:03] eu vou dar ponto
[27:03 - 27:04] para o contato,
[27:04 - 27:05] porque ele preencheu.
[27:06 - 27:06] É na campanha.
[27:07 - 27:07] Luiz,
[27:07 - 27:08] eu vou mandar um e-mail
[27:08 - 27:09] de obrigado.
[27:09 - 27:10] É na campanha.
[27:10 - 27:11] Luiz,
[27:11 - 27:11] eu vou fazer...
[27:11 - 27:12] É tudo na campanha.
[27:13 - 27:13] Eu quero colocar ele
[27:13 - 27:14] no segmento,
[27:14 - 27:15] eu quero pôr uma tag,
[27:15 - 27:16] tudo na campanha.
[27:17 - 27:18] O formulário autônomo,
[27:19 - 27:19] o legal dele
[27:19 - 27:21] é que ele próprio
[27:21 - 27:22] faz algumas ações
[27:22 - 27:23] sem precisar
[27:23 - 27:24] de uma campanha.
[27:25 - 27:25] Então, eu vejo
[27:25 - 27:26] muita gente falar assim,
[27:26 - 27:26] Luiz,
[27:27 - 27:28] eu queria que assim
[27:28 - 27:28] que a pessoa
[27:28 - 27:30] preenchesse
[27:30 - 27:31] o meu formulário,
[27:31 - 27:32] ela já recebesse
[27:32 - 27:32] uma mensagem
[27:32 - 27:33] de obrigado.
[27:34 - 27:35] Pelo autônomo,
[27:35 - 27:36] fica mais fácil,
[27:36 - 27:36] porque o e-mail
[27:36 - 27:38] não passa por fila,
[27:38 - 27:39] você não precisa
[27:39 - 27:40] montar uma campanha
[27:40 - 27:41] e esperar rodar
[27:41 - 27:42] a cron de campanha,
[27:43 - 27:44] esperar rodar
[27:44 - 27:45] a cron de segmento,
[27:45 - 27:45] daí o cara
[27:45 - 27:46] poder receber lá
[27:46 - 27:47] o obrigado.
[27:47 - 27:48] O próprio formulário,
[27:48 - 27:49] assim que ele enviar,
[27:49 - 27:50] nesse processo
[27:50 - 27:51] de redirecionar
[27:51 - 27:52] a pessoa,
[27:52 - 27:53] o envio do e-mail
[27:53 - 27:54] é feito.
[27:54 - 27:54] Então,
[27:55 - 27:56] enquanto ele redireciona,
[27:57 - 27:59] a hora que redirecionou,
[27:59 - 28:00] significa que o e-mail
[28:00 - 28:00] já saiu.
[28:01 - 28:02] Então,
[28:02 - 28:03] esse formo autônomo,
[28:04 - 28:04] ele te dá
[28:04 - 28:05] muito mais
[28:05 - 28:06] flexibilidades
[28:06 - 28:08] e em muitos casos,
[28:08 - 28:09] você até economiza
[28:09 - 28:10] uma campanha aí,
[28:10 - 28:10] você não precisa nem
[28:10 - 28:11] montar uma campanha.
[28:12 - 28:12] Ah, Luiz,
[28:12 - 28:13] eu quero marcar
[28:13 - 28:14] uma tag no contato,
[28:15 - 28:15] eu quero mandar
[28:15 - 28:17] uma mensagem
[28:17 - 28:18] de obrigado
[28:18 - 28:18] para ele,
[28:19 - 28:19] eu quero dar
[28:19 - 28:20] cinco pontos
[28:20 - 28:21] para ele,
[28:21 - 28:22] porque ele preencheu
[28:22 - 28:23] esse formulário aqui,
[28:24 - 28:24] você faz tudo isso
[28:24 - 28:25] no próprio formulário,
[28:26 - 28:27] sem ter uma campanha
[28:27 - 28:28] para fazer isso.
[28:29 - 28:29] Pegaram aqui?
[28:30 - 28:31] Eu tenho uma dúvida aí,
[28:31 - 28:32] Luiz.
[28:32 - 28:32] Opa,
[28:32 - 28:32] manda aí.
[28:34 - 28:34] Bom,
[28:34 - 28:35] você está me falando aí
[28:35 - 28:36] que no formulário autônomo,
[28:36 - 28:38] assim que o cara preencher,
[28:38 - 28:39] no redirecionamento,
[28:39 - 28:42] o envio já é encaminhado,
[28:42 - 28:43] certo?
[28:43 - 28:45] E ele não vai pegar uma fila,
[28:45 - 28:46] então ele não entra na fila.
[28:46 - 28:46] Não.
[28:47 - 28:47] Tá.
[28:48 - 28:48] Mas no caso,
[28:49 - 28:51] quando eu tenho clientes,
[28:51 - 28:52] às vezes eu tenho campanha
[28:52 - 28:53] que a quantidade
[28:53 - 28:55] de cadastros
[28:55 - 28:56] é muito grande,
[28:56 - 28:57] muito rápido.
[28:57 - 28:57] Por exemplo,
[28:57 - 28:58] eu tive uma campanha
[28:58 - 28:59] de um processo
[28:59 - 29:00] no mês passado
[29:00 - 29:02] em que em uma hora
[29:02 - 29:03] eu tive mais ou menos
[29:03 - 29:05] uns 4 mil cadastros.
[29:05 - 29:06] Você está entendendo?
[29:06 - 29:07] Aí já é melhor.
[29:07 - 29:08] Mas eu posso ter problema?
[29:08 - 29:09] Pode.
[29:09 - 29:10] Aí pode.
[29:11 - 29:11] É porque assim,
[29:12 - 29:13] aquela questão
[29:13 - 29:14] do primeiro plano
[29:14 - 29:15] e o segundo plano.
[29:16 - 29:17] Tudo que acontece
[29:17 - 29:18] no primeiro plano,
[29:18 - 29:18] vamos dizer,
[29:19 - 29:19] no servidor web,
[29:20 - 29:21] ele vai ter sempre
[29:21 - 29:22] menos recursos
[29:22 - 29:23] e tende
[29:23 - 29:24] a ter mais chance
[29:24 - 29:25] de travar.
[29:25 - 29:25] Então,
[29:25 - 29:26] quando você usa
[29:26 - 29:27] um formulário autônomo
[29:27 - 29:28] e envia um formulário
[29:28 - 29:28] por ele,
[29:29 - 29:30] envia um e-mail
[29:30 - 29:30] por ele,
[29:31 - 29:31] ele está rodando
[29:31 - 29:32] no primeiro plano.
[29:33 - 29:33] Então,
[29:33 - 29:34] as coisas acontecem
[29:34 - 29:35] em tempo real,
[29:35 - 29:35] vamos dizer assim.
[29:36 - 29:37] Então,
[29:37 - 29:37] quando você tem
[29:37 - 29:38] um volume muito grande
[29:38 - 29:38] e você fala assim,
[29:39 - 29:39] ah, Luiz,
[29:39 - 29:40] eu vou ter que,
[29:40 - 29:41] apesar de ser
[29:41 - 29:42] uns 4 mil e uma hora,
[29:43 - 29:44] dá quantos por minuto,
[29:44 - 29:45] quantos concorrentes,
[29:45 - 29:45] por exemplo,
[29:45 - 29:45] assim,
[29:45 - 29:46] o problema maior,
[29:46 - 29:47] Ricardo,
[29:47 - 29:47] é a concorrência.
[29:48 - 29:48] Ah, Luiz,
[29:48 - 29:50] deu 10 pessoas
[29:50 - 29:51] assim no mesmo segundo,
[29:51 - 29:52] por exemplo.
[29:52 - 29:53] Aí pode ser problema
[29:53 - 29:54] que o seu mouse,
[29:54 - 29:55] o seu servidor web,
[29:56 - 29:57] ele não está projetado
[29:57 - 29:58] para aguentar
[29:58 - 29:59] um trabalho desse.
[30:00 - 30:01] Aí aconselho você,
[30:02 - 30:02] fala assim,
[30:02 - 30:03] mesmo o formulário
[30:03 - 30:03] tendo a opção
[30:03 - 30:04] de mandar e-mail,
[30:05 - 30:05] eu não vou mandar
[30:05 - 30:06] o e-mail por ele,
[30:06 - 30:07] eu vou mandar
[30:07 - 30:08] o e-mail pela campanha,
[30:08 - 30:09] porque ela roda
[30:09 - 30:11] lá pelo segundo plano
[30:11 - 30:12] do servidor web,
[30:12 - 30:13] no servidor ali,
[30:13 - 30:14] e lá tem todo
[30:14 - 30:15] o recurso possível
[30:15 - 30:15] para poder mandar
[30:15 - 30:16] esses e-mails aí,
[30:16 - 30:16] entendeu?
[30:17 - 30:17] Então,
[30:17 - 30:19] é legal por causa disso aí,
[30:19 - 30:20] se for uma coisa
[30:20 - 30:21] muito grande,
[30:21 - 30:21] ah, Luiz,
[30:21 - 30:22] eu vou ter muito,
[30:22 - 30:22] uma enxurrada
[30:22 - 30:25] de pessoas simultâneas,
[30:25 - 30:25] né?
[30:26 - 30:27] Tem gente,
[30:27 - 30:27] ou Ricardo,
[30:27 - 30:29] que não tem simultâneo,
[30:29 - 30:29] às vezes tem.
[30:31 - 30:31] Ah, Luiz,
[30:31 - 30:32] eu tive 4 mil cadastros,
[30:32 - 30:33] mas ao longo do dia,
[30:33 - 30:34] aí já é auto-história.
[30:35 - 30:35] Então, assim,
[30:35 - 30:36] não teve ninguém ali
[30:36 - 30:37] no mesmo segundo
[30:37 - 30:38] rodando,
[30:38 - 30:38] entendeu não?
[30:38 - 30:40] Mas, de qualquer forma,
[30:40 - 30:41] eu poderia estar
[30:41 - 30:42] utilizando o autônomo,
[30:42 - 30:43] e aí o que popula
[30:43 - 30:44] a campanha
[30:44 - 30:45] pode ser o segmento,
[30:45 - 30:45] não é verdade?
[30:45 - 30:46] Isso.
[30:47 - 30:48] Que aí fica mais tranquilo
[30:48 - 30:49] em vez de estar usando
[30:49 - 30:50] o formulário de campanha.
[30:50 - 30:50] Isso.
[30:51 - 30:52] Beleza.
[30:52 - 30:53] Então, assim,
[30:53 - 30:54] você continua usando o autônomo
[30:54 - 30:55] para ele poder fazer alguma coisa,
[30:55 - 30:57] marcar uma tag no contato,
[30:57 - 30:57] entendeu?
[30:58 - 30:58] E, assim,
[30:59 - 31:00] e outra, né, gente,
[31:00 - 31:00] assim,
[31:00 - 31:01] é questão também de conversar
[31:01 - 31:03] com quem fornece o malte,
[31:03 - 31:05] que a Sarah mesmo
[31:05 - 31:06] sempre está mexendo com isso aí, né?
[31:06 - 31:06] Fala assim,
[31:06 - 31:07] ah, eu quero mudar
[31:07 - 31:08] o tempo da minha Chrome,
[31:08 - 31:09] eu quero pôr minha Chrome
[31:09 - 31:09] de um minuto,
[31:09 - 31:10] dois, dois minutos.
[31:10 - 31:11] Tem malte que dá
[31:11 - 31:12] para colocar, né?
[31:13 - 31:15] Então, apesar de passar
[31:15 - 31:15] pela Chrome,
[31:16 - 31:16] passar pela fila,
[31:17 - 31:17] vai demorar
[31:17 - 31:18] dois, três minutos ali
[31:18 - 31:19] para a pessoa
[31:19 - 31:20] poder preencher.
[31:20 - 31:21] Às vezes,
[31:21 - 31:22] nem é tão crítico, né?
[31:22 - 31:22] Assim,
[31:22 - 31:24] demorar esse tempo aí, né?
[31:25 - 31:25] Mas é muito bom isso aí,
[31:25 - 31:26] Ricardo, assim,
[31:26 - 31:27] é...
[31:27 - 31:27] Beleza.
[31:27 - 31:29] Se for um volume grande,
[31:29 - 31:30] vamos evitar usar isso daqui,
[31:30 - 31:30] tá?
[31:30 - 31:31] O volume que eu falei,
[31:31 - 31:32] um volume muito grande
[31:32 - 31:34] concorrente, né?
[31:34 - 31:35] Beleza.
[31:35 - 31:36] No mesmo momento ali.
[31:37 - 31:38] Valeu, obrigado aí, cara.
[31:38 - 31:39] Alguém tem mais alguma pergunta aí
[31:39 - 31:40] em relação ao formulário?
[31:42 - 31:43] Pode continuar aqui.
[31:45 - 31:46] O Carlos perguntou
[31:46 - 31:47] se tem algum limite.
[31:49 - 31:51] Não tem, Carlos, assim,
[31:51 - 31:51] o limite é assim,
[31:52 - 31:54] nem por hora,
[31:54 - 31:56] é realmente coisas paralelas,
[31:57 - 31:58] porque você tem um limite
[31:58 - 31:58] de memória.
[31:58 - 31:59] Então, assim como o Malte
[31:59 - 32:00] que mandou um e-mail,
[32:01 - 32:02] ou a pessoa preencheu
[32:02 - 32:03] um formulário, por exemplo,
[32:03 - 32:04] e mandou um e-mail,
[32:05 - 32:06] ele vai consumir ali
[32:06 - 32:07] 30 MB de memória,
[32:07 - 32:07] por exemplo.
[32:09 - 32:10] Você tem 10 pessoas
[32:10 - 32:10] fazendo isso,
[32:11 - 32:12] naquele mesmo momento,
[32:12 - 32:13] então,
[32:13 - 32:14] são 300 MB de memória.
[32:15 - 32:15] Chega uma hora
[32:15 - 32:16] que atrapalha.
[32:17 - 32:17] mas, assim,
[32:17 - 32:18] ele manda
[32:18 - 32:19] e já limpa.
[32:19 - 32:20] Então, ele usou 30
[32:20 - 32:21] e pum, acabou.
[32:22 - 32:23] Foi só mesmo ali
[32:23 - 32:24] por um ou dois segundos ali
[32:24 - 32:25] que demorou
[32:25 - 32:26] para processar tudo aquilo
[32:26 - 32:27] e ele já liberou
[32:27 - 32:28] aquela memória de volta.
[32:29 - 32:30] A questão maior é assim,
[32:31 - 32:31] quando eu estou
[32:31 - 32:32] com muitas coisas
[32:32 - 32:34] acontecendo ao mesmo tempo,
[32:34 - 32:34] então,
[32:34 - 32:35] imagina que no intervalo
[32:35 - 32:36] de um segundo
[32:36 - 32:37] teve 10 envios.
[32:38 - 32:39] Aí, no próximo segundo,
[32:39 - 32:40] teve mais 10,
[32:40 - 32:41] uma campanha grande
[32:41 - 32:42] que você fez.
[32:42 - 32:43] Às vezes,
[32:43 - 32:44] não dá tempo
[32:44 - 32:44] do servidor
[32:44 - 32:45] liberar aquela memória
[32:45 - 32:47] para o outro poder usar.
[32:48 - 32:49] É ali que ele trava.
[32:49 - 32:49] Entendeu?
[32:49 - 32:51] É ali que as coisas
[32:51 - 32:53] ficam mais travadas, né?
[32:53 - 32:54] Porque o servidor web,
[32:54 - 32:55] ele vai ser sempre
[32:55 - 32:56] muito limitado.
[32:56 - 32:57] A natureza dele
[32:57 - 32:58] é essa mesmo, né?
[32:58 - 32:59] É ser limitado.
[33:00 - 33:00] Então,
[33:00 - 33:01] aí que é bom
[33:01 - 33:02] você usar a Chrome,
[33:02 - 33:02] porque a Chrome
[33:02 - 33:04] vai ser mais inteligente
[33:04 - 33:05] no uso de recursos.
[33:06 - 33:07] O próprio Linux
[33:07 - 33:08] vai trabalhar melhor
[33:08 - 33:09] ali para poder rodar
[33:09 - 33:10] aquilo ali para você, né?
[33:11 - 33:12] Coisa que não acontece
[33:12 - 33:13] no servidor web, entendeu?
[33:13 - 33:14] É só mesmo, assim,
[33:14 - 33:15] essa questão, assim,
[33:16 - 33:17] por segundo,
[33:17 - 33:17] vamos dizer assim,
[33:17 - 33:18] quantas pessoas
[33:18 - 33:19] por segundo
[33:19 - 33:20] eu estou recebendo?
[33:21 - 33:22] Até porque, assim,
[33:22 - 33:22] a hora que você tiver
[33:22 - 33:23] mais de uma pessoa
[33:23 - 33:24] por segundo,
[33:25 - 33:25] você está feito, né?
[33:26 - 33:27] Aí dá para escalar
[33:27 - 33:28] esse mouth tranquilamente.
[33:28 - 33:29] Mas, às vezes, assim,
[33:29 - 33:29] ah, Luiz,
[33:29 - 33:30] eu recebo, assim,
[33:31 - 33:32] um por minuto.
[33:32 - 33:33] Beleza,
[33:33 - 33:33] dá para continuar
[33:33 - 33:35] mandando por autônomo.
[33:35 - 33:36] Aí não vai
[33:36 - 33:38] atrapalhar nada, entendeu?
[33:38 - 33:39] Mas a hora que for
[33:39 - 33:40] paralelo, assim,
[33:40 - 33:41] aí já é complicado.
[33:42 - 33:43] Beleza, pessoal?
[33:44 - 33:45] Então, eu vou escolher
[33:45 - 33:46] aqui o meu formulário
[33:46 - 33:47] autônomo, né?
[33:47 - 33:49] O formulário autônomo
[33:49 - 33:50] e o formulário
[33:50 - 33:51] de campanha,
[33:51 - 33:52] em relação a...
[33:52 - 33:53] Eles são
[33:53 - 33:55] 98% iguais.
[33:56 - 33:57] O que é diferente
[33:57 - 33:57] é que no
[33:57 - 33:59] de autônomo, né?
[33:59 - 34:00] O formal autônomo,
[34:00 - 34:01] eu vou ter mais ações
[34:01 - 34:02] aqui, ó.
[34:02 - 34:03] No de campanha,
[34:03 - 34:03] você vai ter
[34:03 - 34:05] bem menos ações aqui.
[34:06 - 34:07] Mas, no geral,
[34:07 - 34:07] eles são todos iguais,
[34:08 - 34:08] tá, gente?
[34:08 - 34:09] Não tem uma diferença, assim,
[34:09 - 34:10] de um para o outro, não.
[34:11 - 34:11] Então,
[34:12 - 34:13] aqui no formulário, né?
[34:13 - 34:14] Eu tenho isso aqui, ó.
[34:15 - 34:16] Eu vou pôr um nome
[34:16 - 34:16] para o meu formulário.
[34:17 - 34:18] Esse nome é...
[34:18 - 34:19] Só você ver
[34:19 - 34:20] esse nome do formulário aqui.
[34:21 - 34:22] Eu recomendo
[34:22 - 34:23] que vocês usem...
[34:23 - 34:24] Assim,
[34:24 - 34:24] ó,
[34:24 - 34:24] eu vou dar um exemplo
[34:24 - 34:26] do meu da partícula aqui, ó.
[34:26 - 34:27] Então, ó.
[34:27 - 34:28] O Rodrigo fez
[34:28 - 34:29] pesquisa do plugin Kanban.
[34:31 - 34:32] Interesse na universidade de Maltic.
[34:33 - 34:34] Inscrição no Webinar Maltic.
[34:34 - 34:36] Webinar Maltic no TN WhatsApp.
[34:37 - 34:38] Interesse no curso do N2N.
[34:39 - 34:39] Eu gosto de colocar
[34:39 - 34:41] nomes assim, né?
[34:41 - 34:41] Então, assim,
[34:41 - 34:43] vamos dizer assim,
[34:43 - 34:44] quem está ali dentro?
[34:44 - 34:45] Pessoas interessadas
[34:45 - 34:46] no curso de Maltic.
[34:47 - 34:47] Então,
[34:47 - 34:49] essa é a nomenclatura.
[34:49 - 34:50] Tem gente que gosta de colocar
[34:50 - 34:53] NJ5XV9.
[34:53 - 34:54] Beleza, né?
[34:54 - 34:55] Mas tenta usar um nome
[34:55 - 34:57] mais claro, né?
[34:57 - 35:00] para saber o que está ali, né?
[35:00 - 35:02] E aqui na descrição também, né?
[35:02 - 35:02] Então, eu coloco, olha.
[35:03 - 35:05] São pessoas que participaram
[35:05 - 35:05] do Webinar
[35:05 - 35:07] do mês de julho.
[35:07 - 35:09] Total, total, total, total, né?
[35:09 - 35:10] É uma maneira que você
[35:10 - 35:12] tem de documentar, tá bom?
[35:13 - 35:15] Outra opção interessante
[35:15 - 35:15] que tem aqui, pessoal,
[35:16 - 35:17] no formulário do Maltic,
[35:17 - 35:19] são esses atributos aqui, né?
[35:19 - 35:20] Eu vou ter isso aqui no formulário
[35:21 - 35:22] e eu também vou ter isso aqui
[35:22 - 35:22] nos campos.
[35:23 - 35:24] No HTML,
[35:25 - 35:26] a gente tem uma série
[35:26 - 35:27] de atributos
[35:27 - 35:27] que eu posso colocar
[35:27 - 35:29] nos meus componentes, né?
[35:30 - 35:30] Para que um dev
[35:30 - 35:31] possa vir aqui
[35:31 - 35:32] e customizar.
[35:33 - 35:33] O que o Maltic faz?
[35:33 - 35:34] Você pode vir aqui
[35:34 - 35:35] e colocar,
[35:35 - 35:36] até dar um exemplo ali, né?
[35:36 - 35:37] Eu posso colocar
[35:37 - 35:38] o name,
[35:38 - 35:39] my form,
[35:39 - 35:39] class,
[35:40 - 35:41] alguma outra coisa, né?
[35:41 - 35:42] Você pode criar
[35:42 - 35:43] mais atributos
[35:43 - 35:45] para esse formulário, né?
[35:45 - 35:46] Isso aqui é legal
[35:46 - 35:47] porque quando eu vejo
[35:47 - 35:47] um cliente que tem
[35:47 - 35:48] uma equipe
[35:48 - 35:49] que trabalha
[35:49 - 35:49] com desenvolvimento,
[35:50 - 35:51] você percebe
[35:51 - 35:51] que eles usam isso daqui
[35:51 - 35:53] dá mais poder ainda
[35:53 - 35:55] de customização
[35:55 - 35:56] do formulário.
[35:56 - 35:58] Se você não tem um desenvolvedor
[35:58 - 35:59] ou não pretende usar
[35:59 - 36:01] um recurso muito avançado
[36:01 - 36:02] com o formulário do Maltic,
[36:02 - 36:03] não se incomode
[36:03 - 36:04] com esse campinho aqui, tá?
[36:04 - 36:05] É só para constar mesmo
[36:05 - 36:06] que ele tem isso daqui,
[36:07 - 36:07] né?
[36:07 - 36:08] para quem quer ir
[36:08 - 36:09] dar um passo além aí, né?
[36:10 - 36:11] Na construção do formulário.
[36:12 - 36:13] E aqui eu tenho
[36:13 - 36:15] essas três opções aqui, né?
[36:15 - 36:18] De o que vai acontecer
[36:18 - 36:19] depois que a pessoa
[36:19 - 36:20] preencheu esse formulário.
[36:20 - 36:21] Então, preencheu o nome
[36:21 - 36:22] do formulário,
[36:22 - 36:23] posto na descrição dele
[36:23 - 36:24] e o Maltic pergunta,
[36:24 - 36:25] Luiz, beleza,
[36:25 - 36:26] o Pepe, ele veio aqui
[36:26 - 36:28] e preencheu o seu formulário.
[36:28 - 36:29] Vai acontecer o quê?
[36:29 - 36:29] Qual é o feedback
[36:29 - 36:30] que ele vai ter?
[36:31 - 36:33] Permanecer no formulário,
[36:33 - 36:34] o Maltic vai limpar
[36:34 - 36:35] o formulário
[36:35 - 36:36] e ele fica ali.
[36:37 - 36:38] Vai mandar ele
[36:38 - 36:39] para uma outra página
[36:39 - 36:40] ou você vai exibir
[36:40 - 36:41] uma mensagem?
[36:42 - 36:43] Aqui no livro,
[36:43 - 36:44] no Nome Fácil Pensar,
[36:45 - 36:46] ele fala bastante
[36:46 - 36:47] sobre o feedback
[36:47 - 36:48] para o usuário.
[36:48 - 36:49] A pessoa entender
[36:49 - 36:50] que algo deu certo
[36:50 - 36:52] ou ela entender
[36:52 - 36:53] que algo deu errado
[36:53 - 36:54] e até mesmo
[36:54 - 36:55] ela entender
[36:55 - 36:57] que algo aconteceu, né?
[36:57 - 36:58] Independente
[36:58 - 36:58] se foi certo
[36:58 - 36:59] ou se foi errado.
[37:00 - 37:01] Então, geralmente, pessoal,
[37:01 - 37:01] quando você exibe
[37:01 - 37:02] uma mensagem,
[37:03 - 37:03] nesse caso aqui,
[37:03 - 37:04] exibir mensagem,
[37:05 - 37:06] por mais que você
[37:06 - 37:06] coloque aqui
[37:06 - 37:08] obrigado por preencher
[37:08 - 37:09] o formulário.
[37:10 - 37:12] Pelo fato de ser uma mensagem
[37:12 - 37:13] que vai aparecer ali em cima,
[37:14 - 37:14] dá a entender
[37:14 - 37:16] que algo deu errado,
[37:16 - 37:17] porque a gente tem
[37:17 - 37:18] um costume
[37:18 - 37:19] de usar a validação
[37:19 - 37:20] de formulários
[37:20 - 37:22] para dar essas mensagens.
[37:22 - 37:23] Então,
[37:23 - 37:23] se você colocar um campo
[37:23 - 37:24] como obrigatório,
[37:24 - 37:25] por exemplo,
[37:25 - 37:25] e apertar aqui
[37:25 - 37:27] o salvar do Maltic,
[37:27 - 37:28] aqui, por exemplo,
[37:29 - 37:30] ele não vai salvar,
[37:30 - 37:31] ele vai me dar uma mensagem.
[37:32 - 37:32] ele vai dizer assim,
[37:32 - 37:33] ó, Luiz,
[37:33 - 37:35] o nome aqui é obrigatório,
[37:35 - 37:36] a mensagem aqui
[37:36 - 37:37] é obrigatória.
[37:38 - 37:38] Então,
[37:38 - 37:40] acaba que o uso comum ali
[37:40 - 37:41] ficou o seguinte,
[37:41 - 37:42] deu mensagem,
[37:43 - 37:43] deu errado.
[37:44 - 37:45] Para o usuário final,
[37:45 - 37:46] é essa a regra que ele fala.
[37:46 - 37:47] Aqui nesse livro,
[37:47 - 37:48] ele fala muito isso daí.
[37:49 - 37:50] Então, pessoal,
[37:50 - 37:50] o que eu recomendo
[37:50 - 37:51] que vocês façam
[37:51 - 37:53] quando a pessoa preencher
[37:53 - 37:53] um formulário,
[37:54 - 37:55] é você encaminhar ela
[37:55 - 37:56] para uma outra página.
[37:56 - 37:57] Então,
[37:57 - 37:58] essa é a melhor maneira
[37:58 - 37:59] da pessoa perceber
[37:59 - 38:00] que deu certo.
[38:01 - 38:02] E nessa outra página,
[38:03 - 38:03] você põe lá,
[38:03 - 38:04] obrigado,
[38:05 - 38:07] aguarde um ou dois minutos
[38:07 - 38:07] para você poder receber
[38:07 - 38:08] aqui o seu e-book
[38:08 - 38:09] no e-mail.
[38:10 - 38:10] Então,
[38:10 - 38:11] assim,
[38:11 - 38:12] é uma questão
[38:12 - 38:13] de usabilidade.
[38:14 - 38:14] Luiz,
[38:15 - 38:15] funciona isso aqui?
[38:16 - 38:17] Funciona.
[38:17 - 38:17] Ok.
[38:18 - 38:18] Mas entendo que
[38:18 - 38:20] em termos de usabilidade,
[38:20 - 38:21] em termos da pessoa,
[38:21 - 38:22] uma pessoa leiga,
[38:23 - 38:23] ou uma pessoa
[38:23 - 38:24] que não tem muito
[38:24 - 38:25] tato com tecnologia,
[38:26 - 38:27] ele vai achar
[38:27 - 38:28] que foi alguma coisa
[38:28 - 38:29] que falhou,
[38:29 - 38:30] porque geralmente
[38:30 - 38:31] você usa mensagens
[38:31 - 38:33] para coisas que falham.
[38:34 - 38:34] Então,
[38:34 - 38:35] acaba que fica
[38:35 - 38:36] no senso comum ali.
[38:37 - 38:37] Entenderam essa parte
[38:37 - 38:38] aqui, pessoal?
[38:40 - 38:40] Luiz,
[38:40 - 38:41] e também para a TR
[38:41 - 38:42] poder marcar evento
[38:42 - 38:43] de Facebook ou Google,
[38:44 - 38:45] tem que ir para outra página,
[38:45 - 38:46] senão não consegue, né?
[38:46 - 38:47] Não consegue,
[38:47 - 38:48] justamente por questão
[38:48 - 38:49] de feedback, né?
[38:50 - 38:50] Tem empresa
[38:50 - 38:52] que eles vão obrigar
[38:52 - 38:53] você a já usar um padrão,
[38:54 - 38:55] porque eles lá sabem
[38:55 - 38:58] que esse é o melhor caminho,
[38:58 - 38:58] vamos dizer assim, né?
[38:59 - 39:00] Eu acho que a melhor opção
[39:00 - 39:02] é você sempre redirecionar.
[39:02 - 39:03] Encaminha a pessoa
[39:03 - 39:04] para algum lugar ali,
[39:04 - 39:05] né?
[39:05 - 39:06] E nesse lugar,
[39:06 - 39:06] explique,
[39:06 - 39:07] olha,
[39:07 - 39:07] deu certo,
[39:07 - 39:08] obrigado,
[39:09 - 39:09] muito, né?
[39:10 - 39:10] Enfim, né?
[39:10 - 39:11] Você consegue
[39:11 - 39:13] fazer essa,
[39:13 - 39:14] essa,
[39:15 - 39:16] dar esse feedback
[39:16 - 39:17] para a pessoa, né?
[39:17 - 39:17] Deixa eu colocar aqui
[39:17 - 39:18] uma coisinha
[39:18 - 39:19] para vocês verem aqui, ó.
[39:19 - 39:20] Então, vamos supor
[39:20 - 39:21] que eu tenho aqui
[39:21 - 39:22] uma página PowerTik.
[39:22 - 39:23] Deixa eu ver
[39:23 - 39:23] se essa página
[39:23 - 39:24] está existindo ainda.
[39:25 - 39:26] Então, eu tenho aqui
[39:26 - 39:27] uma paginazinha aqui.
[39:28 - 39:29] O que acontece, pessoal?
[39:29 - 39:30] Aqui nessa URL
[39:30 - 39:31] de redirecionamento,
[39:32 - 39:33] eu posso vir aqui, ó,
[39:33 - 39:34] e colocar uns parâmetros,
[39:34 - 39:34] certo?
[39:34 - 39:35] Então, imagina
[39:35 - 39:36] que eu vou passar
[39:36 - 39:37] um parâmetro de e-mail.
[39:37 - 39:38] E aqui,
[39:38 - 39:39] eu posso usar
[39:39 - 39:40] os tokens do Maltic.
[39:44 - 39:44] Ah, então,
[39:45 - 39:46] isso aqui é um truque legal
[39:46 - 39:47] que o Maltic te dá.
[39:47 - 39:48] Você encaminha a pessoa
[39:48 - 39:49] para algum outro lugar
[39:49 - 39:52] e você pode passar parâmetros
[39:52 - 39:53] que ela te forneceu aqui
[39:53 - 39:54] para esse outro lugar também.
[39:55 - 39:56] Entendeu essa parte aqui?
[39:56 - 39:57] Você poder,
[39:57 - 39:59] aqui na URL de redirecionamento,
[39:59 - 40:00] você poder passar
[40:00 - 40:01] os dados do contato.
[40:02 - 40:02] Então, imagina
[40:02 - 40:03] que ela vai vir
[40:03 - 40:03] para essa página aqui, né?
[40:04 - 40:04] Aqui a página,
[40:05 - 40:06] essa aqui é a página padrão
[40:06 - 40:06] que a gente tem
[40:06 - 40:07] para o Webinar, né?
[40:07 - 40:08] Então, eu fui lá, ó.
[40:08 - 40:09] Obrigado para a inscrição
[40:09 - 40:10] no Webinar.
[40:10 - 40:11] Você vai receber um link
[40:11 - 40:12] para o Webinar
[40:12 - 40:13] um pouco antes do evento.
[40:14 - 40:14] Só.
[40:14 - 40:15] em uma turminha ali
[40:15 - 40:16] dando um valeu,
[40:16 - 40:16] entendeu?
[40:16 - 40:17] Não, você faz parte
[40:17 - 40:19] aqui da nossa equipe.
[40:19 - 40:20] Isso aqui já é o suficiente
[40:20 - 40:22] como um feedback
[40:22 - 40:23] para que a pessoa
[40:23 - 40:25] preencha o formulário
[40:25 - 40:26] e receba esse feedback
[40:26 - 40:26] que, olha,
[40:27 - 40:27] você está falando para ela,
[40:27 - 40:28] você está sendo
[40:28 - 40:29] muito bem claro para ela, né?
[40:29 - 40:31] Deu certo, obrigado, entendeu?
[40:31 - 40:32] Aqui fala, né?
[40:32 - 40:33] Continua navegando no blog.
[40:33 - 40:34] Você vem aqui,
[40:34 - 40:34] eu mostro umas
[40:34 - 40:36] coisinhas aqui
[40:36 - 40:37] para a pessoa, tudo, né?
[40:38 - 40:38] Então, é só para vocês
[40:38 - 40:39] terem essa noção aqui
[40:39 - 40:42] da questão do feedback.
[40:43 - 40:44] Pegaram a questão
[40:44 - 40:45] da questão aqui do feedback?
[40:46 - 40:46] Luiz.
[40:47 - 40:47] Oi.
[40:48 - 40:49] E esses parâmetros aí
[40:49 - 40:50] que não ficou muito claro
[40:50 - 40:50] para mim,
[40:50 - 40:52] eles serviriam para que exatamente?
[40:52 - 40:53] Esses parâmetros aí
[40:53 - 40:53] depois do barra?
[40:54 - 40:55] Cada caso é um caso, Thiago.
[40:55 - 40:56] Por exemplo, assim,
[40:56 - 40:57] eu não uso para nada,
[40:57 - 40:58] eu não uso parâmetro nenhum.
[40:58 - 40:59] Mas vamos supor
[40:59 - 41:00] que você quer encaminhar
[41:00 - 41:02] a pessoa para um gateway
[41:02 - 41:03] de pagamento, por exemplo,
[41:03 - 41:04] para a pessoa poder preencher
[41:04 - 41:04] lá um boleto.
[41:05 - 41:07] E como ela já te deu
[41:07 - 41:08] o nome e o e-mail,
[41:09 - 41:10] esse gateway pode falar assim,
[41:10 - 41:11] olha, Thiago,
[41:11 - 41:12] se você passar como parâmetro
[41:12 - 41:13] na URL o e-mail,
[41:13 - 41:15] eu já consigo preencher
[41:15 - 41:16] um campo para você aqui.
[41:16 - 41:17] Então, ainda que você tem
[41:17 - 41:18] de um sistema
[41:18 - 41:19] conversar com o outro,
[41:19 - 41:19] entendeu?
[41:20 - 41:20] É só mesmo sim
[41:20 - 41:21] que mostrar que o Mount
[41:21 - 41:23] tem a flexibilidade disso,
[41:23 - 41:25] mas depende muito
[41:25 - 41:25] da aplicação.
[41:26 - 41:27] Tem um plugin
[41:27 - 41:28] para o WordPress, Thiago,
[41:28 - 41:29] que eu não lembro agora o nome,
[41:29 - 41:30] se alguém me lembrar aí,
[41:30 - 41:31] depois eu até ponho
[41:31 - 41:31] no grupo também lá.
[41:32 - 41:33] Acho que é o URL Parans.
[41:34 - 41:34] Acho que é isso mesmo.
[41:35 - 41:35] Quer ver?
[41:35 - 41:38] O WordPress URL Parans.
[41:38 - 41:38] Deixa eu ver aqui.
[41:39 - 41:39] Ele dá...
[41:39 - 41:40] É isso mesmo, ó.
[41:40 - 41:41] O URL, ó.
[41:41 - 41:42] Estou velho,
[41:42 - 41:43] mas nem tanto.
[41:44 - 41:46] Ele é um plugin, Thiago,
[41:46 - 41:46] aqui para você ver, ó.
[41:47 - 41:48] Ó.
[41:48 - 41:49] É um shortcode,
[41:49 - 41:50] na verdade, né?
[41:50 - 41:50] Deixa eu pegar um exemplo
[41:50 - 41:51] bom dele aqui,
[41:51 - 41:52] que está meio bagunçado o textinho.
[41:53 - 41:53] Eu acho horrível
[41:53 - 41:54] essa tela do WordPress aqui
[41:54 - 41:57] de explicação aqui, ó.
[41:58 - 41:59] Está vendo aqui, ó?
[41:59 - 42:00] É um short...
[42:00 - 42:01] Você instala ele, né?
[42:01 - 42:02] Ele é um shortcode.
[42:02 - 42:03] Está vendo aqui, ó?
[42:03 - 42:03] O URL Paran.
[42:04 - 42:05] Você põe o nome
[42:05 - 42:06] do parâmetro aqui, né?
[42:06 - 42:07] Vamos pôr o first name.
[42:07 - 42:09] Nenhum texto padrão,
[42:09 - 42:11] caso não...
[42:11 - 42:12] Esse parâmetro
[42:12 - 42:14] ele não esteja preenchido.
[42:15 - 42:16] Se eu tenho esse plugin
[42:16 - 42:16] no meu site,
[42:17 - 42:17] aqui, por exemplo,
[42:17 - 42:18] e eu venho aqui no mount,
[42:18 - 42:19] aqui, ó.
[42:19 - 42:20] E coloco aqui
[42:20 - 42:21] o first name, aqui, ó.
[42:24 - 42:25] Onde você colocar
[42:25 - 42:26] isso aqui no shortpress,
[42:26 - 42:27] ele vai pegar o nome
[42:27 - 42:28] que está na URL
[42:28 - 42:29] e põe na página.
[42:30 - 42:31] Então, ficaria um legal,
[42:32 - 42:32] por exemplo,
[42:32 - 42:34] para a página de obrigado aqui, ó.
[42:34 - 42:35] Você não me informou
[42:35 - 42:36] o seu nome, Thiago?
[42:37 - 42:38] Eu vim aqui e escrevi assim, ó.
[42:38 - 42:39] Obrigado.
[42:39 - 42:40] Aqui, ó.
[42:40 - 42:41] Eu colo esse códigozinho aqui, ó.
[42:43 - 42:45] Que vai pegar da URL, né?
[42:45 - 42:45] O seu nome.
[42:46 - 42:47] Obrigado, Thiago,
[42:47 - 42:48] pela inscrição no webinar.
[42:48 - 42:49] É a maneira que você tem
[42:49 - 42:51] de passar uma informação
[42:51 - 42:52] que está vindo do mount,
[42:52 - 42:53] que você passa pela URL
[42:53 - 42:55] para você poder ler ela
[42:55 - 42:56] lá no seu WordPress,
[42:56 - 42:57] por exemplo.
[42:58 - 42:58] Entendeu?
[43:00 - 43:00] Entendeu, pessoal,
[43:00 - 43:02] essa questão aqui do parâmetro?
[43:02 - 43:03] Entendi, entendi.
[43:04 - 43:04] Então, assim,
[43:04 - 43:05] é uma comunicação.
[43:06 - 43:06] Ah, Luiz,
[43:06 - 43:07] o Hotmart,
[43:07 - 43:08] eu acho que o Hotmart
[43:08 - 43:10] permite que você passe parâmetros
[43:10 - 43:11] também pela URL
[43:11 - 43:12] para ele,
[43:12 - 43:13] para ele já preencher lá
[43:13 - 43:14] o carrinho da pessoa.
[43:15 - 43:15] Então, se eu peguei aqui
[43:15 - 43:17] o nome ou e-mail dela,
[43:17 - 43:18] eu já posso encaminhar ela
[43:18 - 43:19] para um checkout
[43:19 - 43:20] já com o nome ou e-mail
[43:20 - 43:21] preenchido
[43:21 - 43:22] através desses parâmetros aí.
[43:22 - 43:22] Entendeu, não?
[43:23 - 43:23] É só você ver
[43:23 - 43:24] que sistema que tem
[43:24 - 43:26] que permite que faça isso, né?
[43:27 - 43:27] E aí você,
[43:28 - 43:28] o mouse que permite
[43:28 - 43:30] que você redireciona a pessoa
[43:30 - 43:31] e passe, né?
[43:31 - 43:32] Esse plugin aqui,
[43:32 - 43:33] ele é legal para caramba.
[43:33 - 43:34] Eu recomendo que vocês,
[43:34 - 43:36] que vocês testem ele aí.
[43:37 - 43:39] É bem legal mesmo
[43:39 - 43:40] usar o WordPress aí.
[43:40 - 43:41] Luiz,
[43:41 - 43:42] tem algum método
[43:42 - 43:43] que você conheça
[43:43 - 43:44] para fazer isso
[43:44 - 43:45] usando o Elementor?
[43:46 - 43:47] tem também.
[43:47 - 43:48] No próprio Elementor,
[43:49 - 43:50] deixa eu abrir aqui
[43:50 - 43:51] para vocês verem aqui.
[43:52 - 43:53] Esse plugin aí
[43:53 - 43:53] não dá para usar
[43:53 - 43:54] no próprio Elementor, Luiz?
[43:55 - 43:56] Dá sim.
[43:56 - 43:56] Deixa eu carregar aqui
[43:56 - 43:57] para você ver.
[43:58 - 43:59] No Elementor,
[43:59 - 44:00] não precisa nem do plugin.
[44:02 - 44:03] O próprio Elementor
[44:03 - 44:04] já faz essa leitura
[44:04 - 44:04] para a gente aqui
[44:04 - 44:07] da página.
[44:08 - 44:09] Deixa eu só carregar aqui
[44:09 - 44:09] para vocês verem.
[44:11 - 44:12] o Elementor tem um...
[44:12 - 44:13] É que no Elementor
[44:13 - 44:14] ele é bem escondidinho, né?
[44:15 - 44:16] Essa...
[44:16 - 44:16] Olha lá,
[44:16 - 44:17] o cara falou que ele usa
[44:17 - 44:18] o Forms,
[44:18 - 44:19] que já faz isso para mim,
[44:19 - 44:20] mas não sabia dessa forma.
[44:21 - 44:22] Tem plugin
[44:22 - 44:23] que já vem preenchido, né?
[44:23 - 44:24] Vamos pegar, por exemplo,
[44:24 - 44:25] aqui, ó.
[44:25 - 44:26] Deixa eu criar um novo.
[44:27 - 44:28] Como não tem nenhum webinar hoje,
[44:29 - 44:30] então eu posso bagunçar aqui
[44:30 - 44:31] o meu...
[44:31 - 44:32] A minha página, obrigado.
[44:32 - 44:33] Depois eu desbagunço ela.
[44:34 - 44:35] O Elementor, pessoal,
[44:35 - 44:35] ele tem a questão
[44:35 - 44:37] dos tokens dinâmicos, né?
[44:37 - 44:37] Então,
[44:38 - 44:38] aqui eu estou passando
[44:38 - 44:39] um parâmetro, né?
[44:39 - 44:41] Chamado e-mail, por exemplo.
[44:41 - 44:42] E aqui no Elementor,
[44:42 - 44:43] deixa eu pegar aqui, ó.
[44:43 - 44:45] Também tem essa tag dinâmica aqui, ó.
[44:47 - 44:48] Ele vem aqui, ó.
[44:48 - 44:49] Você vai ter a opção de...
[44:49 - 44:50] Cadê?
[44:50 - 44:51] Parâmetro de consulta.
[44:52 - 44:53] Está vendo aqui?
[44:54 - 44:55] Então,
[44:55 - 44:56] o que é o parâmetro de consulta?
[44:57 - 44:58] Cadê aqui, ó?
[44:58 - 44:59] Você vai vir aqui e vai colocar, ó.
[45:00 - 45:02] É do tipo get, né?
[45:02 - 45:04] O get, ele vem pela URL ali.
[45:04 - 45:06] Aí eu vou vir aqui e vou colocar
[45:06 - 45:07] o meu parâmetro, né?
[45:07 - 45:09] O first name, por exemplo,
[45:09 - 45:10] que eu estou usando lá.
[45:10 - 45:10] Opa!
[45:10 - 45:11] Estou errado aqui.
[45:15 - 45:16] First name.
[45:18 - 45:19] E aqui no avançado,
[45:19 - 45:19] ele fala assim, ó.
[45:19 - 45:21] Aqui você pode colocar uma coisa antes
[45:21 - 45:22] ou um textinho depois ainda.
[45:23 - 45:23] Né?
[45:23 - 45:24] Então...
[45:25 - 45:26] O que eu estou fazendo aqui, né?
[45:26 - 45:27] Eu vou preencher esse meu
[45:27 - 45:28] H1 aqui
[45:28 - 45:31] com o que tiver na URL
[45:31 - 45:33] no parâmetro first name.
[45:33 - 45:34] Não sei se vocês conheciam
[45:34 - 45:36] dessa forma aqui, né?
[45:37 - 45:37] Mas...
[45:37 - 45:39] Deixa eu atualizar para vocês verem aqui.
[45:45 - 45:46] como o first name.
[45:52 - 45:53] Eu uso o da pendine.
[45:54 - 45:56] Tem hora que ele dá um lag ali
[45:56 - 45:57] para poder atualizar as coisas.
[46:10 - 46:10] Olha lá.
[46:11 - 46:12] Está vendo aqui?
[46:12 - 46:13] Então, eu passei o Luiz aqui
[46:13 - 46:15] pela variável, né?
[46:15 - 46:17] Ó, first name igual Luiz, né?
[46:17 - 46:19] Ele preencheu para mim ali o Luiz, ó.
[46:19 - 46:20] Não sei se vocês conheciam
[46:20 - 46:22] desse modo aí.
[46:22 - 46:23] Mas dá para customizar a página,
[46:24 - 46:24] entendeu?
[46:25 - 46:26] É, isso foi interessante
[46:26 - 46:27] porque eu busco quando,
[46:28 - 46:30] digamos, já é cliente,
[46:30 - 46:31] já está na minha base,
[46:31 - 46:32] aí eu busco lá no banco de dados
[46:32 - 46:33] e apresento.
[46:33 - 46:35] Mas vindo assim pela URL,
[46:35 - 46:36] eu nunca consegui fazer.
[46:37 - 46:38] É lógico que nem tudo
[46:38 - 46:39] fica legal colocar ali, né?
[46:39 - 46:40] Por exemplo,
[46:40 - 46:42] talvez o CPF da pessoa.
[46:43 - 46:43] Passar o nome,
[46:43 - 46:44] passar o e-mail, assim.
[46:44 - 46:45] É legal para você
[46:45 - 46:46] comunicar um sistema com o outro.
[46:47 - 46:48] Aqui no Elementor,
[46:48 - 46:49] você pode vir aqui ainda
[46:49 - 46:51] no avançado
[46:51 - 46:51] e colocar assim, ó.
[46:53 - 46:53] Valeu.
[46:54 - 46:55] Eu entro depois,
[46:56 - 46:57] vou dar um espaço aqui
[46:57 - 46:59] e colocar uma exclamação.
[47:00 - 47:01] Qual que é o truque?
[47:06 - 47:07] Deixa eu salvar.
[47:07 - 47:08] Ali, ele é meio assim.
[47:08 - 47:09] Ele é desses, tá, gente?
[47:09 - 47:10] Ele vai salvar,
[47:11 - 47:12] mas ele vai apagar
[47:12 - 47:13] o meu first name ali
[47:13 - 47:14] e vai colocar de novo
[47:14 - 47:15] esse Elementor, viu?
[47:16 - 47:16] Ó.
[47:20 - 47:20] Então,
[47:21 - 47:22] estou sem parâmetro?
[47:24 - 47:24] O que ele faz?
[47:25 - 47:26] Ó, acho que não vai mostrar nada.
[47:26 - 47:26] Vamos ver.
[47:27 - 47:28] Não vem nada,
[47:28 - 47:28] tá vendo aqui, ó?
[47:29 - 47:29] A hora que eu colocar
[47:29 - 47:31] o meu first name aqui,
[47:34 - 47:36] eu passei Luiz, né?
[47:37 - 47:37] Olha lá.
[47:37 - 47:38] Valeu, Luiz.
[47:38 - 47:38] Deixa eu só arrumar aqui.
[47:39 - 47:39] Tem que pôr um espaço aqui.
[47:41 - 47:42] Então, você pode pôr um texto antes
[47:42 - 47:44] e um texto depois, ó.
[47:48 - 47:49] Vai de novo mudar meu URL,
[47:49 - 47:50] mas agora eu vou copiar.
[47:51 - 47:53] É que assim que atualiza a página,
[47:53 - 47:55] ele atualiza o preview, né?
[47:55 - 47:56] Aí você perde os parâmetros ali.
[48:00 - 48:00] Pegar, pessoal,
[48:00 - 48:01] a sua questão, então,
[48:01 - 48:02] do Redirect.
[48:04 - 48:04] Olha lá.
[48:04 - 48:05] Valeu, Luiz.
[48:05 - 48:06] Putz, o pessoal gosta,
[48:06 - 48:06] entendeu?
[48:06 - 48:07] Você vai falar,
[48:07 - 48:08] nossa, que legal, né?
[48:08 - 48:09] Customizei minha página.
[48:12 - 48:13] Isso é bem legal.
[48:14 - 48:15] A gente usa muito
[48:15 - 48:15] com o chat em jane.
[48:16 - 48:16] Inclusive,
[48:16 - 48:17] dá para colocar também
[48:17 - 48:19] a código HTML, né?
[48:20 - 48:20] Pode botar em negrito,
[48:21 - 48:22] pode botar cor no texto ali.
[48:22 - 48:23] Você fica muito à vontade
[48:23 - 48:24] para colocar ali no antes
[48:24 - 48:24] e depois ali.
[48:24 - 48:26] Para fazer ali, sim.
[48:27 - 48:29] Então, é uma maneira aí
[48:29 - 48:30] que tem de...
[48:30 - 48:31] Acho que o Jet Insider
[48:31 - 48:33] coloca alguma coisa aqui,
[48:33 - 48:35] que é para você poder...
[48:35 - 48:35] Quer ver?
[48:39 - 48:39] Aqui, ó.
[48:39 - 48:42] Eu uso esse Unlimited Elementor
[48:42 - 48:46] para o meu Elementor.
[48:46 - 48:46] Ele tem aqui, ó.
[48:46 - 48:47] Cadê?
[48:47 - 48:48] Deixa eu ver.
[48:49 - 48:50] Aqui, ó.
[48:51 - 48:52] Então, por exemplo,
[48:52 - 48:54] imagina que eu votei
[48:54 - 48:55] esse quadrinho aqui, ó.
[48:56 - 48:57] Lá no meu formulário,
[48:57 - 48:58] eu fiz uma pergunta lá.
[48:58 - 49:00] Você quer receber?
[49:00 - 49:01] Você quer fazer parte
[49:01 - 49:03] da comunidade da PowerTik?
[49:03 - 49:04] A pessoa respondeu sim.
[49:05 - 49:06] Então, eu poderia colocar, ó.
[49:06 - 49:07] Se tiver um parâmetro aí,
[49:08 - 49:09] comunidade.
[49:10 - 49:11] Repete o parâmetro.
[49:13 - 49:13] Comunidade.
[49:13 - 49:15] O valor for sim.
[49:16 - 49:17] Então, ele vai mostrar
[49:17 - 49:18] essa seção aqui, ó.
[49:18 - 49:19] Se não tiver,
[49:19 - 49:20] ele não vai mostrar.
[49:20 - 49:21] Então, dá para customizar
[49:21 - 49:23] até nesse sentido ainda
[49:23 - 49:25] de exibir ou ocultar
[49:25 - 49:27] informações aí da página, né?
[49:27 - 49:30] Então, esses plug-ins Elementor,
[49:30 - 49:30] eles vão...
[49:30 - 49:31] Não tem limite, né?
[49:31 - 49:32] Esses caras aí.
[49:33 - 49:34] Mas dá para você customizar
[49:34 - 49:35] ainda mais nesse truquezinho
[49:35 - 49:37] de passar parando, tá, gente?
[49:39 - 49:40] Show de bola.
[49:40 - 49:41] Outra coisa legal,
[49:41 - 49:42] que antigamente, por exemplo,
[49:42 - 49:43] a gente fazia...
[49:43 - 49:45] Costumava fazer várias páginas
[49:45 - 49:46] de...
[49:46 - 49:47] Várias landpages.
[49:47 - 49:49] Uma para o público que vinha orgânico,
[49:49 - 49:50] outra para o público que vem
[49:50 - 49:50] do Google,
[49:50 - 49:51] outra para o público que vem
[49:51 - 49:53] do Facebook, por exemplo.
[49:53 - 49:53] Sim.
[49:54 - 49:55] Hoje, a gente consegue esconder
[49:55 - 49:56] usando esse esquema
[49:56 - 49:57] que você falou aí.
[49:57 - 49:58] Dependendo de onde vende,
[49:58 - 49:59] qual que é a origem,
[50:00 - 50:01] a gente simplesmente mostra
[50:01 - 50:04] uma cópia diferente,
[50:04 - 50:05] um texto,
[50:05 - 50:05] um vídeo,
[50:06 - 50:07] algo a mais, né?
[50:07 - 50:07] Bem legal.
[50:08 - 50:08] Top.
[50:08 - 50:09] Então, é uma maneira
[50:09 - 50:09] que tem aí
[50:09 - 50:11] do formulário do Malt
[50:11 - 50:13] que passar uma informação
[50:13 - 50:14] lá para o seu WordPress
[50:14 - 50:15] e lá no seu WordPress
[50:15 - 50:17] você trabalha
[50:17 - 50:18] essa informação aí, né?
[50:18 - 50:19] Cada plugin,
[50:19 - 50:21] o Thiago,
[50:21 - 50:22] vai ter os seus benefícios.
[50:23 - 50:23] O JetEngine
[50:23 - 50:25] vai ter as partes desses,
[50:25 - 50:25] esse que eu uso,
[50:25 - 50:26] a Limited Elementor,
[50:27 - 50:27] ele vai ter também
[50:27 - 50:29] as opções dele.
[50:30 - 50:31] O próprio Elementor
[50:31 - 50:32] vai poder exibir.
[50:32 - 50:33] Tem um plugin
[50:33 - 50:34] que é fantástico
[50:34 - 50:34] para o WordPress,
[50:34 - 50:35] que fica legal,
[50:35 - 50:36] que isso aqui é o IfSoul,
[50:37 - 50:37] que é um plugin
[50:37 - 50:38] que você consegue fazer
[50:38 - 50:39] um If ali,
[50:39 - 50:39] uma condição
[50:39 - 50:40] para exibir ou não
[50:40 - 50:41] um conteúdo.
[50:42 - 50:43] Então, cada
[50:43 - 50:44] cada
[50:44 - 50:47] plugin aí
[50:47 - 50:48] vai ter o seu
[50:48 - 50:49] pró, né?
[50:49 - 50:50] O seu contra aí, né?
[50:50 - 50:50] Mas
[50:50 - 50:52] é uma maneira
[50:52 - 50:52] que o Malt
[50:52 - 50:54] tende a passar a bola
[50:54 - 50:54] para o WordPress
[50:54 - 50:55] e falar,
[50:55 - 50:55] o WordPress,
[50:55 - 50:55] ó,
[50:56 - 50:57] está aqui o obrigado,
[50:57 - 50:58] quem preencheu
[50:58 - 50:59] foi o Thiago
[50:59 - 50:59] e está aqui
[50:59 - 51:00] um outro campo
[51:00 - 51:00] que ele preencheu
[51:00 - 51:00] também.
[51:01 - 51:02] E aí você customiza
[51:02 - 51:03] ali a interação, né?
[51:05 - 51:06] Entendi.
[51:06 - 51:07] Quando a gente abordar
[51:07 - 51:08] o módulo de
[51:08 - 51:08] de elementos,
[51:09 - 51:09] a gente vai
[51:09 - 51:09] entrar mais
[51:09 - 51:10] sobre esses assuntos aí,
[51:10 - 51:11] Luiz?
[51:12 - 51:12] Dá para mostrar
[51:12 - 51:13] esses dos parâmetros,
[51:14 - 51:14] sim,
[51:14 - 51:15] para a gente poder fazer.
[51:15 - 51:16] É que lá a gente vai
[51:16 - 51:17] montar a landing page, né?
[51:18 - 51:19] Mas dá para fazer,
[51:19 - 51:20] porque às vezes
[51:20 - 51:21] você já manda
[51:21 - 51:21] a pessoa
[51:21 - 51:22] para a landing page
[51:22 - 51:23] já passando
[51:23 - 51:24] alguns parâmetros,
[51:24 - 51:24] né?
[51:24 - 51:27] que nem o Ricardo
[51:27 - 51:27] falou ali, né?
[51:27 - 51:29] Você montou lá
[51:29 - 51:30] um anúncio
[51:30 - 51:31] e a pessoa vem,
[51:31 - 51:32] o link que você põe
[51:32 - 51:32] no anúncio
[51:32 - 51:34] já informa para a página
[51:34 - 51:35] o que ela tem que mostrar
[51:35 - 51:36] e tem que esconder ali,
[51:37 - 51:37] entendeu?
[51:38 - 51:39] específico para aquele público
[51:39 - 51:40] daquele anúncio, né?
[51:40 - 51:41] Talvez uma pessoa
[51:41 - 51:42] vindo para o mesmo
[51:42 - 51:42] concesso direto
[51:42 - 51:43] para a mesma página
[51:43 - 51:44] apareça outras coisas
[51:44 - 51:45] para ela,
[51:45 - 51:46] como se fosse um teste
[51:46 - 51:46] AB,
[51:46 - 51:47] vamos dizer assim, né?
[51:50 - 51:50] Pessoal,
[51:50 - 51:50] pegou então
[51:50 - 51:51] essa questão
[51:51 - 51:52] do redirecionamento?
[51:53 - 51:53] Uma maneira
[51:53 - 51:53] que você tem
[51:53 - 51:56] de enviar dados
[51:56 - 51:57] aí para fora, né?
[51:58 - 51:58] Beleza?
[51:59 - 52:00] Beleza.
[52:01 - 52:01] E aqui tem
[52:01 - 52:03] essas configurações
[52:03 - 52:03] aqui, ó,
[52:03 - 52:03] que a gente dá para mim
[52:03 - 52:04] nessa aula,
[52:04 - 52:05] na próxima aula
[52:05 - 52:06] a gente explora
[52:06 - 52:06] a questão de campos
[52:06 - 52:07] e ações.
[52:09 - 52:09] Aqui, ó,
[52:10 - 52:10] aquele mesmo esquema
[52:10 - 52:11] da categoria.
[52:12 - 52:13] Recomendo que vocês
[52:13 - 52:15] categorizem os seus formulários,
[52:15 - 52:15] né?
[52:16 - 52:16] Fica muito mais fácil
[52:16 - 52:17] para a sua organização.
[52:18 - 52:18] Luiz, não tem
[52:18 - 52:19] nenhuma categoria.
[52:19 - 52:20] Beleza.
[52:20 - 52:21] Mas caso você tenha
[52:21 - 52:22] um Maltic
[52:22 - 52:24] que vai ter muito formulário,
[52:24 - 52:25] né?
[52:25 - 52:26] É legal você categorizar,
[52:27 - 52:27] né?
[52:27 - 52:28] Campanhas de 2022,
[52:29 - 52:30] campanhas de janeiro, né?
[52:31 - 52:31] Campanhas,
[52:32 - 52:33] formulário do Black Friday.
[52:33 - 52:34] É só mesmo
[52:34 - 52:35] para visualmente
[52:35 - 52:37] ficar mais organizado, tá?
[52:37 - 52:38] Mas não tem certo
[52:38 - 52:39] ou errado aqui,
[52:39 - 52:39] mas é bom
[52:39 - 52:40] você criar lá
[52:40 - 52:41] as categorias, né?
[52:42 - 52:44] E o que acontece, pessoal?
[52:45 - 52:46] Um formulário,
[52:46 - 52:47] ele tem que estar
[52:47 - 52:48] publicado como sim
[52:48 - 52:49] para que você
[52:49 - 52:51] possa visualizar ele, né?
[52:51 - 52:52] Então,
[52:52 - 52:53] caso você tenha um formulário,
[52:53 - 52:54] deixa eu pegar um formulário
[52:54 - 52:55] que eu tenho aqui.
[52:55 - 52:55] Deixa eu ver se tem
[52:55 - 52:56] algum formulário aqui.
[52:57 - 52:58] Não tem nenhum aqui.
[53:00 - 53:00] Não,
[53:00 - 53:01] um formulário
[53:01 - 53:02] que você fez.
[53:02 - 53:02] Ah, tem aqui, ó.
[53:03 - 53:04] Vamos pegar aqui
[53:04 - 53:05] o newsletter.
[53:06 - 53:07] Beleza.
[53:07 - 53:07] Então,
[53:08 - 53:08] eu vim aqui, ó,
[53:08 - 53:10] no meu caso aqui, né?
[53:10 - 53:11] Vou pegar esse formulário aqui, ó.
[53:11 - 53:12] Quando eu for colocar
[53:12 - 53:13] um formulário na página
[53:13 - 53:14] e eu usar
[53:14 - 53:16] esse automático aqui, ó,
[53:16 - 53:17] que vai inserir
[53:17 - 53:18] um script,
[53:18 - 53:19] se o formulário
[53:19 - 53:20] está publicado,
[53:20 - 53:21] o Maltic
[53:21 - 53:22] vai inserir
[53:22 - 53:22] o formulário.
[53:23 - 53:24] Se o form
[53:24 - 53:25] está despublicado,
[53:25 - 53:26] mesmo tendo
[53:26 - 53:26] esse código aqui,
[53:27 - 53:27] o Maltic
[53:27 - 53:28] não vai exibir
[53:28 - 53:28] o formulário.
[53:29 - 53:30] Então, é uma maneira
[53:30 - 53:31] que você tem,
[53:31 - 53:32] talvez, aí,
[53:32 - 53:33] de bloquear
[53:33 - 53:33] a mesma galera.
[53:34 - 53:34] Olha, gente,
[53:34 - 53:35] uma campanha
[53:35 - 53:35] que começa
[53:35 - 53:37] às 18 horas.
[53:37 - 53:38] Então, por mais
[53:38 - 53:38] que tenha lá
[53:38 - 53:39] o pressadinho
[53:39 - 53:40] que vai acessar
[53:40 - 53:41] a página
[53:41 - 53:42] às 17h50,
[53:43 - 53:44] ele não vai
[53:44 - 53:45] conseguir converter
[53:45 - 53:46] ainda, né?
[53:46 - 53:46] Ele não vai
[53:46 - 53:47] conseguir preencher
[53:47 - 53:47] ainda.
[53:47 - 53:48] É só mesmo
[53:48 - 53:49] depois das 18 horas.
[53:50 - 53:50] Então,
[53:50 - 53:52] como que você faz?
[53:52 - 53:52] Você vai vir aqui
[53:52 - 53:53] e vai publicar.
[53:54 - 53:54] E o que o Maltic
[53:54 - 53:55] deixa você fazer
[53:55 - 53:56] em termos
[53:56 - 53:56] de publicar
[53:56 - 53:57] e despublicar, né?
[53:58 - 53:58] É você poder
[53:58 - 53:59] pôr um horário.
[53:59 - 54:00] Então, se eu colocar
[54:00 - 54:01] aqui, por exemplo,
[54:01 - 54:02] das 15 horas
[54:02 - 54:02] de hoje
[54:02 - 54:04] até as 18 horas,
[54:04 - 54:04] olha lá.
[54:05 - 54:06] O que eu estou
[54:06 - 54:07] informando para o Maltic?
[54:07 - 54:07] Maltic,
[54:07 - 54:08] o meu formulário
[54:08 - 54:09] está publicado.
[54:09 - 54:09] Porém,
[54:10 - 54:10] quem entrar
[54:10 - 54:11] antes das 15
[54:11 - 54:12] não vai ver
[54:12 - 54:13] esse formulário
[54:13 - 54:14] e quem entrar
[54:14 - 54:15] depois das 18
[54:15 - 54:17] também não vai ver
[54:17 - 54:17] esse formulário.
[54:18 - 54:19] Pegaram, pessoal,
[54:19 - 54:19] essa questão
[54:19 - 54:20] de você publicar
[54:20 - 54:21] ou despublicar?
[54:21 - 54:21] Né?
[54:21 - 54:22] Assim,
[54:22 - 54:22] geralmente a gente
[54:22 - 54:23] quer o lead, né?
[54:24 - 54:24] Mas vamos supor
[54:24 - 54:25] um caso mesmo
[54:25 - 54:26] assim que você quer
[54:26 - 54:27] que a pessoa
[54:27 - 54:28] espere até tal momento
[54:28 - 54:30] para ela poder
[54:30 - 54:32] ir lá e preencher, né?
[54:33 - 54:33] É uma maneira
[54:33 - 54:34] que você tem
[54:34 - 54:35] de fazer isso daqui, tá?
[54:35 - 54:35] O Maltic
[54:35 - 54:36] permite que você
[54:36 - 54:37] exiba ou não
[54:37 - 54:37] um formulário.
[54:38 - 54:39] Caso você venha aqui,
[54:40 - 54:41] e eu já não recomendo,
[54:41 - 54:41] tá, gente?
[54:41 - 54:42] Que vocês façam
[54:42 - 54:42] isso daqui, ó.
[54:43 - 54:44] Use o cópia manual.
[54:44 - 54:45] Eu não gosto
[54:45 - 54:45] do cópia manual
[54:45 - 54:47] porque aí eu perco
[54:47 - 54:48] o controle do Maltic,
[54:49 - 54:49] né?
[54:49 - 54:50] No formulário.
[54:50 - 54:51] Então, você vai copiar
[54:51 - 54:52] esse código,
[54:52 - 54:52] esse código aqui.
[54:54 - 54:55] Você tá forçando
[54:55 - 54:56] o formulário
[54:56 - 54:57] a sempre ser exibido
[54:57 - 54:58] na página.
[54:58 - 54:59] Então,
[54:59 - 55:00] o formulário
[55:00 - 55:01] vai aparecer
[55:01 - 55:02] para a pessoa,
[55:03 - 55:03] a pessoa vai preencher,
[55:03 - 55:04] vai apertar
[55:04 - 55:05] o enviar,
[55:05 - 55:06] o form vai falar
[55:06 - 55:06] não,
[55:06 - 55:08] não pode enviar ainda.
[55:08 - 55:09] Então, é melhor
[55:09 - 55:09] ele nem aparecer
[55:09 - 55:10] do que a pessoa
[55:10 - 55:11] preencher
[55:11 - 55:12] e achar
[55:12 - 55:13] que deu coisa errada,
[55:13 - 55:13] entendeu?
[55:14 - 55:15] Outro problema
[55:15 - 55:16] também aqui,
[55:16 - 55:16] pessoal,
[55:16 - 55:17] do manual,
[55:18 - 55:19] é que caso você
[55:19 - 55:20] faça alguma alteração
[55:20 - 55:20] no formulário,
[55:21 - 55:21] você tem que vir
[55:21 - 55:22] de novo aqui,
[55:22 - 55:23] copiar de novo
[55:23 - 55:24] e colar no seu site.
[55:24 - 55:25] Então, toda vez
[55:25 - 55:26] que você modificar
[55:26 - 55:26] o formulário,
[55:27 - 55:27] caso você tenha
[55:27 - 55:28] usado o manual,
[55:29 - 55:30] você vai ter que copiar
[55:30 - 55:31] e colar no seu site.
[55:31 - 55:32] Quando você usa
[55:32 - 55:33] o automático,
[55:33 - 55:33] não,
[55:33 - 55:34] ele é dinâmico.
[55:34 - 55:34] Então,
[55:35 - 55:35] assim,
[55:35 - 55:37] eu apertei salvar agora,
[55:38 - 55:39] automaticamente,
[55:39 - 55:39] a próxima pessoa
[55:39 - 55:40] que abriu
[55:40 - 55:41] esse formulário
[55:41 - 55:42] aqui em algum
[55:42 - 55:43] landing page,
[55:43 - 55:44] tá lá a versão
[55:44 - 55:44] que eu acabei
[55:44 - 55:45] de salvar aqui.
[55:46 - 55:46] Então,
[55:46 - 55:48] ela é bem mais flexível.
[55:49 - 55:50] Alguma pergunta
[55:50 - 55:51] aqui em relação
[55:51 - 55:53] ao copiar,
[55:53 - 55:54] colar aqui
[55:54 - 55:54] e também
[55:54 - 55:55] ao caso publicado?
[55:56 - 55:57] Eu só queria saber
[55:57 - 55:58] nessa questão
[55:58 - 55:59] do horário
[55:59 - 56:00] da publicação aí,
[56:00 - 56:01] ele pega o horário
[56:01 - 56:01] do server
[56:01 - 56:02] ou o horário
[56:02 - 56:02] do navegador
[56:02 - 56:04] do usuário?
[56:04 - 56:05] Pega do server.
[56:06 - 56:06] Pega do server, né?
[56:06 - 56:07] Tem que estar
[56:07 - 56:08] alinhadinho.
[56:08 - 56:09] Legal.
[56:10 - 56:10] E aqui, pessoal,
[56:10 - 56:11] também é uma outra
[56:11 - 56:12] questão aqui,
[56:12 - 56:14] uma questão
[56:14 - 56:15] de segurança, né?
[56:15 - 56:16] Caso você use
[56:16 - 56:17] o modo manual,
[56:18 - 56:18] eu vou estar
[56:18 - 56:20] inserindo na página
[56:20 - 56:21] diretamente
[56:21 - 56:22] a tag form,
[56:24 - 56:28] que é o que os botes
[56:28 - 56:29] adoram, né?
[56:29 - 56:31] Os botes vivem
[56:31 - 56:31] atrás
[56:31 - 56:33] dessa tag form aqui.
[56:33 - 56:34] E além de
[56:34 - 56:35] eles preencherem
[56:35 - 56:37] o seu formulário, né?
[56:37 - 56:38] Preencherem os campos
[56:38 - 56:38] e ficarem
[56:38 - 56:39] fazendo envio
[56:39 - 56:40] bagunçando,
[56:40 - 56:41] eles vão pegar também
[56:41 - 56:42] pra onde que envia.
[56:42 - 56:43] Então,
[56:43 - 56:44] esse aqui é o URL
[56:44 - 56:44] onde o mount
[56:44 - 56:45] que recebe
[56:45 - 56:46] esse formulário aqui.
[56:47 - 56:48] Não é legal
[56:48 - 56:49] fazer assim, tá, gente?
[56:49 - 56:50] Por isso que o automático
[56:50 - 56:51] é interessante,
[56:51 - 56:52] porque o automático
[56:52 - 56:53] a página
[56:53 - 56:54] vai ser carregada
[56:54 - 56:56] e aí
[56:56 - 56:57] o formulário
[56:57 - 56:57] vai ser carregado.
[56:58 - 56:58] Então,
[56:58 - 56:59] ele não está
[56:59 - 57:00] diretamente
[57:00 - 57:01] no corpo da página.
[57:02 - 57:03] Ele vai ser
[57:03 - 57:04] inserido depois.
[57:05 - 57:05] O bot
[57:05 - 57:06] não vai entender
[57:06 - 57:06] isso aí,
[57:07 - 57:07] a não ser que seja
[57:07 - 57:08] um bot muito
[57:08 - 57:09] bem desenvolvido
[57:09 - 57:09] que renderize
[57:09 - 57:11] página e espere, né?
[57:11 - 57:11] Porque a maioria
[57:11 - 57:12] das vezes não é.
[57:12 - 57:13] Então,
[57:13 - 57:14] além de você
[57:14 - 57:16] ter um ganho
[57:16 - 57:17] aí de flexibilidade
[57:17 - 57:19] usando esse automático
[57:19 - 57:19] aqui, né?
[57:20 - 57:21] Também tem esse ganho
[57:21 - 57:22] de segurança, né?
[57:22 - 57:22] A hora que o bot
[57:22 - 57:23] analisar a página,
[57:23 - 57:24] ele não vai achar
[57:24 - 57:25] um formulário ali.
[57:25 - 57:26] Esse formulário
[57:26 - 57:27] só vai ser exibido
[57:27 - 57:27] quando a página
[57:27 - 57:28] for renderizada, né?
[57:28 - 57:30] O que o bot
[57:30 - 57:30] não faz.
[57:30 - 57:30] O bot
[57:30 - 57:31] analisa só o código.
[57:33 - 57:33] Pegaram?
[57:36 - 57:36] Sim.
[57:36 - 57:37] Ô, Luiz.
[57:37 - 57:37] Oi.
[57:38 - 57:40] E esse código
[57:40 - 57:41] aí do automático
[57:41 - 57:43] coloca no mesmo lugar
[57:43 - 57:45] lá no Elementor?
[57:45 - 57:45] Não,
[57:45 - 57:47] esse código aqui,
[57:47 - 57:47] você vai colocar
[57:47 - 57:48] onde você quer
[57:48 - 57:49] que o formulário
[57:49 - 57:49] apareça.
[57:50 - 57:51] No Elementor,
[57:51 - 57:52] você vai usar
[57:52 - 57:53] o componentezinho
[57:53 - 57:54] lá que chama
[57:54 - 57:55] HTML
[57:55 - 57:56] para colocar ele.
[57:56 - 57:56] Você vai copiar
[57:56 - 57:58] e colar dentro.
[57:58 - 57:59] Onde tiver
[57:59 - 58:00] esse componente aí,
[58:00 - 58:01] ali que vai aparecer
[58:01 - 58:02] o seu formulário.
[58:03 - 58:03] É,
[58:03 - 58:04] o mesmo lugar,
[58:04 - 58:04] então, né?
[58:04 - 58:05] Da cópia manual,
[58:05 - 58:06] a gente coloca o HTML.
[58:07 - 58:08] Deixa aí a mesma coisa.
[58:09 - 58:09] O mesmo processo.
[58:10 - 58:10] Então,
[58:11 - 58:11] a parte boa
[58:11 - 58:12] é que se você vier
[58:12 - 58:12] aqui no Malte
[58:12 - 58:13] que incluiu
[58:13 - 58:14] um campo a mais,
[58:14 - 58:14] beleza,
[58:15 - 58:15] é só isso.
[58:16 - 58:16] Na hora que for
[58:16 - 58:17] carregar novamente
[58:17 - 58:18] essa página,
[58:18 - 58:19] tá lá o campo novo
[58:19 - 58:19] que você colocou.
[58:20 - 58:21] No manual aqui,
[58:21 - 58:22] vai ter que vir aqui
[58:22 - 58:23] e copiar tudo
[58:23 - 58:24] e colar de novo lá.
[58:25 - 58:26] Então,
[58:26 - 58:27] é importante isso aqui,
[58:28 - 58:28] né?
[58:28 - 58:28] Porque,
[58:28 - 58:29] às vezes,
[58:29 - 58:30] você quer mesmo
[58:30 - 58:31] bloquear uma página
[58:31 - 58:32] específica,
[58:32 - 58:33] alguma página,
[58:33 - 58:33] né?
[58:33 - 58:33] Então,
[58:34 - 58:34] é legal você ter
[58:34 - 58:35] a flexibilidade
[58:35 - 58:36] de vir só aqui
[58:36 - 58:37] e marcar não
[58:37 - 58:38] e não receber mais,
[58:38 - 58:38] né?
[58:39 - 58:41] Um outro item,
[58:42 - 58:42] pessoal,
[58:42 - 58:42] é esse daqui,
[58:43 - 58:44] desativar a indexação
[58:44 - 58:45] de pesquisa.
[58:46 - 58:48] Como um formulário
[58:48 - 58:49] está numa landing page,
[58:49 - 58:51] muita gente permite
[58:51 - 58:52] que as landing pages
[58:52 - 58:53] sejam indexadas.
[58:54 - 58:55] E o formulário,
[58:55 - 58:56] ele é uma URL a mais
[58:56 - 58:57] que o Google
[58:57 - 58:58] vai acessar ali
[58:58 - 58:59] para poder fazer
[58:59 - 58:59] a indexação.
[58:59 - 59:00] O Bing,
[59:00 - 59:01] o Baidu,
[59:01 - 59:02] todos esses temas aí.
[59:03 - 59:04] Você pode vir aqui
[59:04 - 59:06] e o Maltico vai informar
[59:06 - 59:07] através de cabeçalhos,
[59:07 - 59:08] olha,
[59:08 - 59:10] eu não quero ser indexado.
[59:11 - 59:11] Então,
[59:11 - 59:11] eu,
[59:12 - 59:12] particularmente,
[59:12 - 59:13] por padrão,
[59:13 - 59:15] é o padrão do Maltico,
[59:15 - 59:15] sim,
[59:15 - 59:15] aqui,
[59:15 - 59:16] eu recomendo que vocês
[59:16 - 59:17] venham e marquem sim
[59:17 - 59:18] nos seus formulários.
[59:19 - 59:20] Desativam a indexação deles,
[59:20 - 59:21] né?
[59:21 - 59:22] Para evitar
[59:22 - 59:24] do seu formulário
[59:24 - 59:25] aparecer na pesquisa
[59:25 - 59:25] do Google.
[59:26 - 59:27] Eu quero que a landing page
[59:27 - 59:27] apareça,
[59:27 - 59:28] não o formulário,
[59:29 - 59:29] entendeu?
[59:30 - 59:30] Então,
[59:30 - 59:31] é uma questão a mais
[59:31 - 59:32] que o Maltico coloca aí,
[59:32 - 59:32] tá?
[59:33 - 59:34] Beleza aqui?
[59:35 - 59:35] Então,
[59:35 - 59:36] é sempre bom
[59:36 - 59:37] deixar marcado como sim
[59:37 - 59:38] aqui,
[59:38 - 59:40] para que não indexe mesmo.
[59:41 - 59:41] E temos aqui,
[59:42 - 59:42] ó,
[59:42 - 59:43] esse modo quiosque.
[59:43 - 59:44] Esse modo quiosque
[59:44 - 59:45] é interessante
[59:45 - 59:45] pelo seguinte,
[59:46 - 59:47] o Maltico,
[59:47 - 59:47] ele vai,
[59:48 - 59:49] o Maltico é assim,
[59:49 - 59:50] ele não controla lead,
[59:50 - 59:52] ele controla os dispositivos
[59:52 - 59:53] de um lead.
[59:53 - 59:54] Então,
[59:54 - 59:55] imagina um curso presencial.
[59:56 - 59:56] Está todo mundo aqui
[59:56 - 59:57] comigo na minha sala aqui.
[59:58 - 59:58] Não cabe,
[59:59 - 59:59] né?
[59:59 - 59:59] Mas imagina que está todo mundo
[59:59 - 01:00:00] aqui na minha sala.
[01:00:01 - 01:00:02] E eu falo assim,
[01:00:02 - 01:00:02] ó,
[01:00:02 - 01:00:02] pessoal,
[01:00:03 - 01:00:04] toma o celular aqui,
[01:00:04 - 01:00:04] preencha aí
[01:00:04 - 01:00:06] essa paginazinha
[01:00:06 - 01:00:07] que depois eu vou mandar
[01:00:07 - 01:00:09] uma mensagem
[01:00:09 - 01:00:09] para vocês ali.
[01:00:10 - 01:00:11] Então,
[01:00:11 - 01:00:11] o que acontece?
[01:00:11 - 01:00:12] Aí a Rose preencheu,
[01:00:13 - 01:00:14] o Maltico registrou,
[01:00:14 - 01:00:17] a Rose registrou o dispositivo
[01:00:17 - 01:00:18] e associou o dispositivo
[01:00:18 - 01:00:19] com a Rose.
[01:00:19 - 01:00:21] Aí a Rose pega o meu celular
[01:00:21 - 01:00:22] e dá para o Pepe.
[01:00:23 - 01:00:24] E o Pepe vai lá e preenche.
[01:00:24 - 01:00:25] O que o Maltico faz, gente?
[01:00:26 - 01:00:27] Quem sabe o que o Maltico faz?
[01:00:28 - 01:00:29] Nesse caso aí,
[01:00:29 - 01:00:30] no mesmo aparelho.
[01:00:32 - 01:00:34] Ele anula o anterior, né?
[01:00:35 - 01:00:36] Ele vai apagar a Rose
[01:00:36 - 01:00:37] e vai colocar o Pepe
[01:00:37 - 01:00:38] no lugar dela.
[01:00:39 - 01:00:39] E depois,
[01:00:40 - 01:00:42] a 14ª pessoa preencher
[01:00:42 - 01:00:43] só vai restar para mim
[01:00:43 - 01:00:45] a última pessoa, né?
[01:00:45 - 01:00:45] Ele vai...
[01:00:45 - 01:00:46] Porque ele está controlando
[01:00:46 - 01:00:47] o dispositivo.
[01:00:48 - 01:00:49] Quando você usa
[01:00:49 - 01:00:50] o modo quiosque
[01:00:50 - 01:00:51] aqui no Maltico,
[01:00:51 - 01:00:52] o que você está dizendo
[01:00:52 - 01:00:53] para ele?
[01:00:53 - 01:00:53] Fala,
[01:00:53 - 01:00:54] olha, Maltico,
[01:00:54 - 01:00:55] assim que você receber
[01:00:55 - 01:00:57] um novo preenchimento aqui,
[01:00:57 - 01:00:58] desse formulário,
[01:00:59 - 01:01:01] você ignora o dispositivo.
[01:01:02 - 01:01:02] Então,
[01:01:02 - 01:01:04] se a Rose preencher o formulário
[01:01:04 - 01:01:05] duas vezes,
[01:01:05 - 01:01:06] só vai ter uma Rose.
[01:01:07 - 01:01:09] Mas a hora que o custódio
[01:01:09 - 01:01:10] for lá e preencher o formulário,
[01:01:10 - 01:01:12] ele vai criar o custódio.
[01:01:13 - 01:01:14] Ele não vai sobrescrever a Rose.
[01:01:15 - 01:01:15] Entendeu?
[01:01:16 - 01:01:16] Então, assim,
[01:01:16 - 01:01:17] o mesmo lead
[01:01:17 - 01:01:18] vai ter só um,
[01:01:19 - 01:01:20] mas um outro lead,
[01:01:20 - 01:01:22] ele vai fazer leads
[01:01:22 - 01:01:23] separados aí.
[01:01:23 - 01:01:24] Então, assim,
[01:01:24 - 01:01:26] é difícil hoje em dia, né?
[01:01:26 - 01:01:27] Você ter um lugar
[01:01:27 - 01:01:29] onde você passa um celular, né?
[01:01:29 - 01:01:30] Mas a gente já fez
[01:01:30 - 01:01:30] muito curso na parte
[01:01:30 - 01:01:31] de quando tinha
[01:01:31 - 01:01:32] um curso presencial
[01:01:32 - 01:01:33] que a gente acabava, né?
[01:01:34 - 01:01:35] Pedia lá o nome,
[01:01:35 - 01:01:36] o e-mail e anotava.
[01:01:36 - 01:01:37] E se não fosse
[01:01:37 - 01:01:38] como o modo quiosque,
[01:01:39 - 01:01:40] você ia perder ali
[01:01:40 - 01:01:40] os contatos.
[01:01:41 - 01:01:42] Só ia sobrar um para você.
[01:01:42 - 01:01:42] No fim das contas,
[01:01:42 - 01:01:43] você ia ter um lead só,
[01:01:44 - 01:01:44] né?
[01:01:44 - 01:01:45] Para você poder conversar ali, né?
[01:01:46 - 01:01:47] Mas a importância aqui, tá, gente?
[01:01:48 - 01:01:50] Outro modo legal
[01:01:50 - 01:01:51] em evento, né?
[01:01:51 - 01:01:52] Que acaba tendo isso daí.
[01:01:52 - 01:01:53] Ou então,
[01:01:54 - 01:01:56] quem trabalha em rede corporativa,
[01:01:56 - 01:01:56] né?
[01:01:56 - 01:01:58] E dentro da rede corporativa
[01:01:58 - 01:02:00] vai ter proxy, né?
[01:02:00 - 01:02:02] Um proxy onde todo mundo
[01:02:02 - 01:02:03] navega sobre o mesmo IP.
[01:02:04 - 01:02:04] Então, ah, Luiz,
[01:02:05 - 01:02:06] eu tenho alguns clientes aqui
[01:02:06 - 01:02:07] que trabalham internamente, né?
[01:02:07 - 01:02:08] E eles têm que usar
[01:02:08 - 01:02:08] o modo quiosque,
[01:02:09 - 01:02:10] porque, teoricamente,
[01:02:10 - 01:02:11] ele é o mesmo dispositivo
[01:02:11 - 01:02:12] para todo mundo, né?
[01:02:12 - 01:02:13] O mesmo IP para todo mundo.
[01:02:14 - 01:02:14] Então, assim,
[01:02:14 - 01:02:15] é um caso muito difícil
[01:02:15 - 01:02:16] de usar, tá, gente?
[01:02:16 - 01:02:17] Mas entenda que o Malte
[01:02:17 - 01:02:18] que tem, né?
[01:02:18 - 01:02:19] Essa questão aí.
[01:02:19 - 01:02:20] É só quando você
[01:02:20 - 01:02:21] for preencher os dados
[01:02:21 - 01:02:22] no mesmo aparelho.
[01:02:22 - 01:02:23] Vai todo mundo
[01:02:23 - 01:02:24] usar o mesmo PC,
[01:02:24 - 01:02:25] o mesmo notebook,
[01:02:25 - 01:02:26] o mesmo celular.
[01:02:27 - 01:02:28] Só nesse caso,
[01:02:28 - 01:02:29] você vem aqui
[01:02:29 - 01:02:30] e marca o quiosque.
[01:02:31 - 01:02:33] Agora, se não for esse caso,
[01:02:34 - 01:02:36] você vai perder uma...
[01:02:36 - 01:02:37] O que você vai perder
[01:02:37 - 01:02:38] aí é o seguinte.
[01:02:38 - 01:02:39] A hora que a pessoa
[01:02:39 - 01:02:40] preencheu um formulário,
[01:02:40 - 01:02:41] uma landing page,
[01:02:41 - 01:02:42] sem ser no evento,
[01:02:42 - 01:02:43] assim, na casa dela mesmo lá,
[01:02:44 - 01:02:45] o Malte já começa
[01:02:45 - 01:02:46] a traquear a pessoa,
[01:02:46 - 01:02:47] já começa a monitorar a pessoa.
[01:02:48 - 01:02:49] Então, se você vier aqui
[01:02:49 - 01:02:50] e marca como sim,
[01:02:50 - 01:02:51] a hora que a pessoa
[01:02:51 - 01:02:52] preencheu o formulário
[01:02:52 - 01:02:53] e for lá para a página
[01:02:53 - 01:02:54] de obrigado,
[01:02:54 - 01:02:56] o Malte não identificou ela ainda.
[01:02:56 - 01:02:58] Ele não está sabendo
[01:02:58 - 01:02:59] o que é a Rose
[01:02:59 - 01:03:00] que está navegando ali,
[01:03:00 - 01:03:02] porque ele não monitorou
[01:03:02 - 01:03:03] o dispositivo dela.
[01:03:04 - 01:03:04] Então,
[01:03:05 - 01:03:06] caso você for usar
[01:03:06 - 01:03:06] num ambiente
[01:03:06 - 01:03:09] desses controlados,
[01:03:09 - 01:03:10] onde você vai ter
[01:03:10 - 01:03:10] todo mundo usando
[01:03:10 - 01:03:11] o mesmo aparelho,
[01:03:11 - 01:03:12] marca como quiosque.
[01:03:13 - 01:03:14] Mas como é um caso
[01:03:14 - 01:03:15] muito específico,
[01:03:15 - 01:03:16] geralmente você põe
[01:03:16 - 01:03:17] como não
[01:03:17 - 01:03:18] o quiosque,
[01:03:18 - 01:03:19] porque eu quero
[01:03:19 - 01:03:19] que todo mundo
[01:03:19 - 01:03:20] que preenche aquele formulário
[01:03:20 - 01:03:22] ali seja identificado
[01:03:22 - 01:03:23] e já comece a rastrear já.
[01:03:24 - 01:03:25] A camerazinha já liga,
[01:03:25 - 01:03:25] Rosa.
[01:03:25 - 01:03:26] O Big Brother
[01:03:26 - 01:03:27] já fica ali olhando
[01:03:27 - 01:03:27] já, assim, sabe?
[01:03:28 - 01:03:30] Você preencheu e...
[01:03:31 - 01:03:32] É nessa hora aí, pessoal,
[01:03:32 - 01:03:32] que o Malte
[01:03:32 - 01:03:33] que sabe
[01:03:33 - 01:03:34] que aquele anônimo
[01:03:34 - 01:03:36] é um...
[01:03:36 - 01:03:36] Vamos supor assim,
[01:03:36 - 01:03:37] a Rose entrou
[01:03:37 - 01:03:38] no meu site hoje,
[01:03:38 - 01:03:38] navegou hoje,
[01:03:39 - 01:03:39] navegou amanhã.
[01:03:40 - 01:03:41] Na sexta-feira,
[01:03:41 - 01:03:42] a Rose vai lá
[01:03:42 - 01:03:43] e converte, né?
[01:03:43 - 01:03:44] Ela preenche lá
[01:03:44 - 01:03:45] um fórmula de webinar.
[01:03:45 - 01:03:46] É nessa hora aqui
[01:03:46 - 01:03:47] que o Malte
[01:03:47 - 01:03:48] que vai associar
[01:03:48 - 01:03:49] essa navegação anterior
[01:03:49 - 01:03:50] com ela
[01:03:50 - 01:03:52] com esse envio
[01:03:52 - 01:03:53] de formulário, né?
[01:03:53 - 01:03:54] Então, assim,
[01:03:54 - 01:03:55] é importante
[01:03:55 - 01:03:56] marcar como não aqui, tá?
[01:03:57 - 01:03:57] Quando você for montar
[01:03:57 - 01:03:59] um fórmula normal, né?
[01:03:59 - 01:03:59] Mas entenda
[01:03:59 - 01:04:00] que o Malte
[01:04:00 - 01:04:01] tem a opção aqui, tá?
[01:04:01 - 01:04:02] Nem todo sistema
[01:04:02 - 01:04:03] tem isso, pessoal.
[01:04:03 - 01:04:03] Nem todo sistema
[01:04:03 - 01:04:04] dá pra você poder usar
[01:04:04 - 01:04:05] num evento, por exemplo.
[01:04:06 - 01:04:07] Deixar alguém lá
[01:04:07 - 01:04:08] colhendo informações, né?
[01:04:08 - 01:04:09] Aqui na minha cidade
[01:04:09 - 01:04:10] o modo quiosque
[01:04:10 - 01:04:11] é o papelzinho
[01:04:11 - 01:04:11] que você põe na urna.
[01:04:11 - 01:04:12] contei pra vocês, né?
[01:04:12 - 01:04:13] Você tá andando na cidade
[01:04:13 - 01:04:14] assim, então alguém
[01:04:14 - 01:04:14] com uma prancheta.
[01:04:15 - 01:04:16] O senhor tá interessado
[01:04:16 - 01:04:17] no curso de inglês?
[01:04:17 - 01:04:17] Tô.
[01:04:17 - 01:04:18] Ela preenche lá
[01:04:18 - 01:04:19] e põe na urna, entendeu?
[01:04:19 - 01:04:20] Esse é o modo quiosque
[01:04:20 - 01:04:22] aqui em Pindamanhangaba.
[01:04:23 - 01:04:24] Aqui também.
[01:04:25 - 01:04:25] Aí também?
[01:04:26 - 01:04:27] Você tá andando assim, né?
[01:04:30 - 01:04:31] Luiz, só uma dúvida
[01:04:31 - 01:04:32] um pouco anterior, Luiz.
[01:04:34 - 01:04:36] A forma manual
[01:04:36 - 01:04:37] do formulário
[01:04:37 - 01:04:38] não se aplica
[01:04:38 - 01:04:39] nesse caso, né?
[01:04:40 - 01:04:40] Eu usava
[01:04:40 - 01:04:41] o modo manual
[01:04:41 - 01:04:42] porque eu não sabia
[01:04:42 - 01:04:43] colocar lá
[01:04:43 - 01:04:45] no elemento.
[01:04:46 - 01:04:46] Mas pelo que você
[01:04:46 - 01:04:47] tá dizendo
[01:04:47 - 01:04:48] não se deve usar
[01:04:48 - 01:04:49] o manual, né?
[01:04:49 - 01:04:51] É bom não usar ele.
[01:04:52 - 01:04:54] Pra web moderna,
[01:04:54 - 01:04:54] assim,
[01:04:54 - 01:04:55] é bom não usar ele,
[01:04:55 - 01:04:55] entendeu?
[01:04:56 - 01:04:57] Até acho que o Malte
[01:04:57 - 01:04:58] tinha...
[01:04:58 - 01:04:58] É que assim,
[01:04:58 - 01:04:59] é que tem gente
[01:04:59 - 01:05:00] que quer usar mesmo
[01:05:00 - 01:05:01] pra poder customizar
[01:05:01 - 01:05:02] o formulário.
[01:05:02 - 01:05:03] Então o Malte
[01:05:03 - 01:05:03] dá essa opção,
[01:05:03 - 01:05:05] mas eu acho que
[01:05:05 - 01:05:05] o padrão, assim,
[01:05:06 - 01:05:06] tem que ser o manual.
[01:05:06 - 01:05:07] Ou o automático,
[01:05:07 - 01:05:08] desculpa.
[01:05:08 - 01:05:08] O automático
[01:05:08 - 01:05:09] tem que ser o padrão,
[01:05:09 - 01:05:09] entendeu?
[01:05:10 - 01:05:11] O manual é só mesmo
[01:05:11 - 01:05:12] pra quem quer
[01:05:12 - 01:05:13] customizar muito mais
[01:05:13 - 01:05:14] a fundo ali
[01:05:14 - 01:05:14] o formulário.
[01:05:16 - 01:05:16] Tá, entendi.
[01:05:19 - 01:05:20] Pessoal, e aqui, ó,
[01:05:20 - 01:05:21] uma outra opção
[01:05:21 - 01:05:22] que o Malte tem
[01:05:22 - 01:05:23] é o estilo
[01:05:23 - 01:05:24] de renderização, né?
[01:05:24 - 01:05:25] Então aqui, ó,
[01:05:25 - 01:05:26] eu posso
[01:05:26 - 01:05:27] escolher um tema,
[01:05:27 - 01:05:28] mas mesmo se eu não
[01:05:28 - 01:05:29] escolher um tema,
[01:05:29 - 01:05:31] o Malte vai jogar
[01:05:31 - 01:05:32] um CSS mínimo
[01:05:32 - 01:05:33] ali pra mim, né?
[01:05:34 - 01:05:34] Eu acho que esse
[01:05:34 - 01:05:35] formulário aqui tem.
[01:05:35 - 01:05:35] Deixa eu ver
[01:05:35 - 01:05:36] como é que é o preview dele.
[01:05:38 - 01:05:38] Newsletter.
[01:05:39 - 01:05:40] Ele vai ficar
[01:05:40 - 01:05:41] com essa carinha aqui, ó.
[01:05:42 - 01:05:42] Olha lá.
[01:05:43 - 01:05:43] Parece que acabou
[01:05:43 - 01:05:44] de acordar.
[01:05:44 - 01:05:44] Não parece
[01:05:44 - 01:05:45] o formulário assim, ó.
[01:05:47 - 01:05:48] Um letrão,
[01:05:48 - 01:05:49] um botão branco,
[01:05:49 - 01:05:50] não tem nada assim nele.
[01:05:50 - 01:05:51] Esse aqui é o padrãozão
[01:05:51 - 01:05:52] que o Malte faz.
[01:05:53 - 01:05:53] Então,
[01:05:53 - 01:05:54] mas eu posso vir aqui,
[01:05:54 - 01:05:54] por exemplo,
[01:05:55 - 01:05:55] editar ele
[01:05:55 - 01:05:59] e escolher um tema,
[01:05:59 - 01:05:59] vamos supor,
[01:05:59 - 01:06:00] o tema,
[01:06:00 - 01:06:01] deixa eu pegar aqui
[01:06:01 - 01:06:02] o Oxygen,
[01:06:03 - 01:06:04] que é um tema
[01:06:04 - 01:06:05] que já é padrão
[01:06:05 - 01:06:05] do Malte.
[01:06:07 - 01:06:07] Olha lá,
[01:06:07 - 01:06:08] ele já formatou um pouquinho,
[01:06:09 - 01:06:10] ficou um pouco mais cinzinha,
[01:06:10 - 01:06:12] o botão ficou mais espaçado.
[01:06:12 - 01:06:13] Então, sim,
[01:06:13 - 01:06:14] essa que é a questão do tema, né?
[01:06:14 - 01:06:14] Você vai ter que ter
[01:06:14 - 01:06:15] algum desenvolvedor
[01:06:15 - 01:06:17] pra montar pra você
[01:06:17 - 01:06:18] esse tema,
[01:06:18 - 01:06:19] mas o legal
[01:06:19 - 01:06:20] de você ter um tema próprio
[01:06:20 - 01:06:22] é que todos os formulários
[01:06:22 - 01:06:23] ficariam com a mesma aparência.
[01:06:23 - 01:06:23] Olha lá,
[01:06:23 - 01:06:24] esse caso aqui,
[01:06:24 - 01:06:24] por exemplo,
[01:06:24 - 01:06:25] ele já mudou até a cor
[01:06:25 - 01:06:27] do fundo do formulário aqui, né?
[01:06:28 - 01:06:28] Então,
[01:06:28 - 01:06:29] é essa questão aqui, né?
[01:06:29 - 01:06:30] O Malte que
[01:06:30 - 01:06:32] te dá alguns aqui,
[01:06:32 - 01:06:33] né?
[01:06:33 - 01:06:34] E eu particularmente
[01:06:34 - 01:06:34] não uso nenhum,
[01:06:35 - 01:06:36] mas tem quem goste, né?
[01:06:36 - 01:06:37] De colocar esses
[01:06:37 - 01:06:39] componentes aqui, né?
[01:06:39 - 01:06:39] Tem alguns
[01:06:39 - 01:06:40] que nem aparece
[01:06:40 - 01:06:40] o que fez, né?
[01:06:41 - 01:06:41] Parece que não tem
[01:06:41 - 01:06:42] nada aplicado nele.
[01:06:43 - 01:06:44] Eu achei isso,
[01:06:44 - 01:06:45] parece que você muda,
[01:06:46 - 01:06:47] fica feio, igual.
[01:06:48 - 01:06:49] É só um detalhezinho
[01:06:49 - 01:06:49] que muda, né?
[01:06:50 - 01:06:53] Ah, esse mudou,
[01:06:53 - 01:06:53] esse mudou.
[01:06:53 - 01:06:54] Olha lá,
[01:06:55 - 01:06:56] esse aqui que é o...
[01:06:56 - 01:06:56] Qual que eu peguei aqui,
[01:06:56 - 01:06:56] ó?
[01:06:57 - 01:06:58] Peguei o Neopólita,
[01:06:59 - 01:06:59] esse mudou.
[01:06:59 - 01:07:00] Aí, Rose,
[01:07:00 - 01:07:01] achamos um que mudou,
[01:07:01 - 01:07:02] tá vendo aqui, ó?
[01:07:03 - 01:07:04] Então,
[01:07:04 - 01:07:05] mas como que faz
[01:07:05 - 01:07:05] pra...
[01:07:05 - 01:07:06] Você falou
[01:07:06 - 01:07:07] pra ter o próprio
[01:07:07 - 01:07:08] no site?
[01:07:10 - 01:07:11] Tem que ter um
[01:07:11 - 01:07:12] plugin,
[01:07:12 - 01:07:13] alguma coisa?
[01:07:14 - 01:07:14] Ah,
[01:07:14 - 01:07:16] esse ficou verde também.
[01:07:16 - 01:07:17] Esse ficou verdinho, ó.
[01:07:18 - 01:07:19] Então,
[01:07:19 - 01:07:20] pra montar o seu,
[01:07:20 - 01:07:20] Rose,
[01:07:20 - 01:07:21] você tem que montar
[01:07:21 - 01:07:22] um tema pro Maltic.
[01:07:22 - 01:07:23] Você vem aqui
[01:07:23 - 01:07:24] nos temas.
[01:07:25 - 01:07:26] Aqui, ó.
[01:07:26 - 01:07:27] A maneira mais fácil
[01:07:27 - 01:07:27] de fazer, né?
[01:07:27 - 01:07:27] Então,
[01:07:27 - 01:07:28] imagina esse aqui
[01:07:28 - 01:07:28] que eu peguei,
[01:07:28 - 01:07:29] o Neopólita, né?
[01:07:30 - 01:07:30] Cadê ele aqui, ó?
[01:07:31 - 01:07:32] Eu venho aqui
[01:07:32 - 01:07:32] e ponho aqui, ó,
[01:07:32 - 01:07:33] download,
[01:07:33 - 01:07:33] tá vendo aqui?
[01:07:34 - 01:07:35] Eu vou baixar
[01:07:35 - 01:07:36] esse tema Neopólita.
[01:07:36 - 01:07:37] Ele é um arquivo zip aqui, ó.
[01:07:37 - 01:07:38] Eu vou...
[01:07:38 - 01:07:38] Deixa eu abrir ele.
[01:07:41 - 01:07:42] Deixa eu mostrar
[01:07:42 - 01:07:43] pra vocês aqui, ó.
[01:07:44 - 01:07:44] Olha lá,
[01:07:44 - 01:07:45] esse arquivo zip, ó,
[01:07:46 - 01:07:46] ele tem
[01:07:46 - 01:07:48] essas pastinhas aqui, né?
[01:07:48 - 01:07:49] Eu tenho a pastinha
[01:07:49 - 01:07:50] CSS aqui, ó.
[01:07:51 - 01:07:51] Eu tenho
[01:07:51 - 01:07:53] Neopólita.css.
[01:07:54 - 01:07:55] Tudo que eu fizer
[01:07:55 - 01:07:55] aqui dentro
[01:07:55 - 01:07:56] desse arquivo
[01:07:56 - 01:07:58] Neopólita.css,
[01:07:58 - 01:07:59] não tem nenhum editor aqui?
[01:07:59 - 01:08:00] Tem aqui, ó.
[01:08:01 - 01:08:02] Tudo que eu fizer
[01:08:02 - 01:08:03] aqui nesse arquivo CSS,
[01:08:04 - 01:08:05] é...
[01:08:05 - 01:08:06] Eu vou
[01:08:06 - 01:08:07] formatar as coisas.
[01:08:07 - 01:08:08] Então,
[01:08:08 - 01:08:09] formato imagens,
[01:08:09 - 01:08:10] formato links,
[01:08:10 - 01:08:10] olha lá,
[01:08:11 - 01:08:12] formato tabela,
[01:08:13 - 01:08:13] formato uma série
[01:08:13 - 01:08:14] de coisas aqui, ó.
[01:08:15 - 01:08:15] Então,
[01:08:16 - 01:08:17] é aqui que eu montaria
[01:08:17 - 01:08:18] o tema
[01:08:18 - 01:08:19] usando CSS.
[01:08:19 - 01:08:19] Por isso que,
[01:08:19 - 01:08:19] então,
[01:08:19 - 01:08:20] tem que ter um programador
[01:08:20 - 01:08:22] pra poder fazer isso
[01:08:22 - 01:08:22] pra você, entendeu?
[01:08:23 - 01:08:24] Aí você vem aqui
[01:08:24 - 01:08:25] nesse arquivinho aqui, ó,
[01:08:25 - 01:08:25] que é o arquivo
[01:08:25 - 01:08:26] config,
[01:08:27 - 01:08:28] e dá um outro nome
[01:08:28 - 01:08:28] pra ele.
[01:08:28 - 01:08:28] Então,
[01:08:28 - 01:08:29] seria, por exemplo,
[01:08:29 - 01:08:29] assim, ó,
[01:08:29 - 01:08:30] tema rose,
[01:08:30 - 01:08:31] por exemplo.
[01:08:32 - 01:08:33] A hora que subir lá
[01:08:33 - 01:08:33] o tema rose,
[01:08:34 - 01:08:36] vai aparecer no mouse
[01:08:36 - 01:08:36] lá na listinha
[01:08:36 - 01:08:37] de temas pra você
[01:08:37 - 01:08:38] o tema rose.
[01:08:39 - 01:08:40] Então,
[01:08:40 - 01:08:41] é um pouco mais complicado
[01:08:41 - 01:08:41] de montar,
[01:08:42 - 01:08:42] assim,
[01:08:42 - 01:08:43] um tema com mouse, né?
[01:08:43 - 01:08:44] Você tem que ter um programador
[01:08:44 - 01:08:45] pra poder montar.
[01:08:45 - 01:08:46] É um negócio
[01:08:46 - 01:08:47] que não é caro,
[01:08:48 - 01:08:48] um programador
[01:08:48 - 01:08:49] pra poder fazer isso
[01:08:49 - 01:08:50] não é caro também,
[01:08:50 - 01:08:51] em uma hora,
[01:08:51 - 01:08:51] no máximo,
[01:08:52 - 01:08:53] duas ele monta
[01:08:53 - 01:08:54] e você usa aí
[01:08:54 - 01:08:55] até não querer mais, né?
[01:08:55 - 01:08:56] Assim, ó,
[01:08:56 - 01:08:57] nesse caso.
[01:08:57 - 01:08:57] Não,
[01:08:57 - 01:08:59] mas não pega
[01:08:59 - 01:09:00] o tema
[01:09:00 - 01:09:00] do WordPress.
[01:09:02 - 01:09:02] Isso,
[01:09:02 - 01:09:03] aí, assim,
[01:09:03 - 01:09:04] o seu tema
[01:09:04 - 01:09:05] ele tem que ser,
[01:09:05 - 01:09:06] ele tem que forçar
[01:09:06 - 01:09:08] as tags, né?
[01:09:08 - 01:09:08] Então,
[01:09:09 - 01:09:09] aqui, por exemplo,
[01:09:09 - 01:09:10] isso aqui no fim das contas
[01:09:10 - 01:09:11] é um botão
[01:09:11 - 01:09:12] e um input.
[01:09:13 - 01:09:14] Os bons temas,
[01:09:14 - 01:09:16] eles vão formatar
[01:09:16 - 01:09:17] todos os botões
[01:09:17 - 01:09:18] e todos os inputs
[01:09:18 - 01:09:18] com a mesma carinha.
[01:09:19 - 01:09:20] Então,
[01:09:20 - 01:09:21] se você usa um tema legal,
[01:09:21 - 01:09:23] geralmente o dev
[01:09:23 - 01:09:24] lá que montou o tema,
[01:09:24 - 01:09:26] ele vai formatar
[01:09:26 - 01:09:27] também os inputs.
[01:09:28 - 01:09:28] Então,
[01:09:28 - 01:09:28] a hora que você colocar
[01:09:28 - 01:09:30] o formulário do Maltic ali,
[01:09:30 - 01:09:32] o próprio tema
[01:09:32 - 01:09:33] vai formatar ele
[01:09:33 - 01:09:34] com uma base, né?
[01:09:34 - 01:09:34] os inputs
[01:09:34 - 01:09:35] do mesmo jeito,
[01:09:35 - 01:09:36] os botões
[01:09:36 - 01:09:37] com a mesma cor
[01:09:37 - 01:09:37] do restante
[01:09:37 - 01:09:38] dos botões do site,
[01:09:39 - 01:09:39] entendeu?
[01:09:40 - 01:09:40] Então, assim,
[01:09:40 - 01:09:41] é que hoje também
[01:09:41 - 01:09:42] a gente vive
[01:09:42 - 01:09:42] uma época que o pessoal
[01:09:42 - 01:09:43] é,
[01:09:43 - 01:09:44] os caras que desenvolvem
[01:09:44 - 01:09:45] temas são preguiçosos
[01:09:45 - 01:09:46] também, né?
[01:09:46 - 01:09:46] Então,
[01:09:46 - 01:09:47] nem todos também
[01:09:47 - 01:09:48] vão montar
[01:09:48 - 01:09:48] para você isso aí.
[01:09:49 - 01:09:49] Mas é o ideal.
[01:09:50 - 01:09:51] Quem pega aqueles temas,
[01:09:51 - 01:09:52] compra lá no ThemeForest,
[01:09:53 - 01:09:53] os temas lá,
[01:09:54 - 01:09:55] geralmente eles formatam
[01:09:55 - 01:09:55] para você.
[01:09:55 - 01:09:55] Então,
[01:09:55 - 01:09:56] a hora que você colocar
[01:09:56 - 01:09:57] um formulário,
[01:09:57 - 01:09:58] o próprio site
[01:09:58 - 01:09:59] já te formata,
[01:09:59 - 01:09:59] entendeu?
[01:10:00 - 01:10:00] Automaticamente.
[01:10:01 - 01:10:02] Esse é o ideal, né?
[01:10:03 - 01:10:04] Mas você pode vir aqui
[01:10:04 - 01:10:05] e customizar ainda mais,
[01:10:05 - 01:10:05] né?
[01:10:06 - 01:10:06] E ir além,
[01:10:06 - 01:10:07] um pouquinho além aí
[01:10:07 - 01:10:07] e falar assim,
[01:10:07 - 01:10:08] ah, não,
[01:10:08 - 01:10:09] eu quero usar aqui um verde,
[01:10:09 - 01:10:10] mas esse não é o verde
[01:10:10 - 01:10:11] da minha empresa,
[01:10:11 - 01:10:12] eu vou usar um outro verde aqui.
[01:10:13 - 01:10:14] Eu quero que esse botão,
[01:10:14 - 01:10:15] ele fique 100%,
[01:10:15 - 01:10:16] que ele vai até o final,
[01:10:17 - 01:10:18] ele seja laranja,
[01:10:18 - 01:10:19] bem grande.
[01:10:19 - 01:10:21] então todos os formulários
[01:10:21 - 01:10:22] do Automatic
[01:10:22 - 01:10:23] vão ficar assim, né?
[01:10:23 - 01:10:24] Caso você monte um tema,
[01:10:24 - 01:10:24] entendeu?
[01:10:25 - 01:10:27] E aí fica mais prático, né?
[01:10:30 - 01:10:30] Entendi.
[01:10:30 - 01:10:31] Porque eu ouvi falar
[01:10:31 - 01:10:32] que tinha um plugin
[01:10:32 - 01:10:33] que fazia isso também,
[01:10:34 - 01:10:35] do Elementor
[01:10:35 - 01:10:37] com o Automatic,
[01:10:37 - 01:10:37] não sei.
[01:10:37 - 01:10:38] Tem um plugin,
[01:10:38 - 01:10:39] Rosi,
[01:10:39 - 01:10:39] que eu montei
[01:10:39 - 01:10:40] há uns anos atrás,
[01:10:40 - 01:10:40] que chama
[01:10:40 - 01:10:42] Automatic Form Designer.
[01:10:43 - 01:10:44] Só que esse plugin,
[01:10:44 - 01:10:45] eu tenho que dar um tapa nele,
[01:10:45 - 01:10:46] porque nessa Elementor nova,
[01:10:46 - 01:10:47] ele não está rodando.
[01:10:48 - 01:10:49] Mas eu tenho um plugin
[01:10:49 - 01:10:50] que eu montei
[01:10:50 - 01:10:52] que você visualmente edita ele,
[01:10:52 - 01:10:53] um formulário,
[01:10:53 - 01:10:54] pelo Elementor,
[01:10:54 - 01:10:54] entendeu?
[01:10:54 - 01:10:55] Para formatar botão,
[01:10:56 - 01:10:56] campo.
[01:10:57 - 01:10:58] Mas eu estou devendo mesmo
[01:10:58 - 01:11:00] de dar um carinho a mais
[01:11:00 - 01:11:00] para ele,
[01:11:00 - 01:11:01] uma atenção para ele,
[01:11:02 - 01:11:02] para poder mexer
[01:11:02 - 01:11:03] com isso daí, sabe?
[01:11:04 - 01:11:04] Mas assim,
[01:11:04 - 01:11:05] aí ajuda.
[01:11:06 - 01:11:06] Luiz,
[01:11:06 - 01:11:07] eu comprei esse plugin,
[01:11:08 - 01:11:08] eu tenho ele aqui,
[01:11:09 - 01:11:10] mas eu usava mais ele
[01:11:10 - 01:11:11] com o manual.
[01:11:11 - 01:11:12] Com o manual.
[01:11:12 - 01:11:13] Aí ele está travando realmente,
[01:11:13 - 01:11:14] nessa última versão
[01:11:14 - 01:11:15] ele trava total.
[01:11:16 - 01:11:16] Eu estou dando,
[01:11:16 - 01:11:17] porque o Elementor mudou
[01:11:17 - 01:11:19] o modo como roda plugin,
[01:11:19 - 01:11:20] mudou praticamente totalmente
[01:11:20 - 01:11:21] como é que é o roda plugin ali.
[01:11:22 - 01:11:22] Então,
[01:11:22 - 01:11:23] só a questão de eu ver
[01:11:23 - 01:11:24] como é que eu vou inserir ele,
[01:11:24 - 01:11:26] mas a versão nova dele,
[01:11:26 - 01:11:27] a última versão
[01:11:27 - 01:11:28] que eu mexi nele,
[01:11:28 - 01:11:28] o Pepe,
[01:11:28 - 01:11:30] ele já era por API.
[01:11:31 - 01:11:31] Então,
[01:11:31 - 01:11:33] eu já listava os seus formulários
[01:11:33 - 01:11:34] e injetava o formulário
[01:11:34 - 01:11:35] por API,
[01:11:35 - 01:11:35] entendeu?
[01:11:36 - 01:11:37] Injetava pelo automático daí.
[01:11:38 - 01:11:39] Eu não recebi
[01:11:39 - 01:11:41] essa atualização não.
[01:11:42 - 01:11:42] A minha é aquela
[01:11:42 - 01:11:44] bem mais antiga.
[01:11:44 - 01:11:45] É porque nele ali,
[01:11:46 - 01:11:47] é questão da gente montar ali.
[01:11:47 - 01:11:48] Eu vou montar uma paginazinha,
[01:11:49 - 01:11:50] eu só ponho no Universidade de Malti
[01:11:50 - 01:11:50] também ele,
[01:11:51 - 01:11:52] para quem for aluno baixar.
[01:11:52 - 01:11:53] Eu vou montar uma área
[01:11:53 - 01:11:54] de downloads no sistema
[01:11:54 - 01:11:56] para a gente poder colocar
[01:11:56 - 01:11:57] o workflow de N to N
[01:11:57 - 01:11:58] e também colocar
[01:11:58 - 01:11:58] outras coisas,
[01:11:59 - 01:11:59] outros plugins
[01:11:59 - 01:12:00] que eu posso colocar ali.
[01:12:01 - 01:12:02] Aí eu coloco ele também lá,
[01:12:02 - 01:12:03] mas eu vou dar
[01:12:03 - 01:12:04] uma arrumadinha nele
[01:12:04 - 01:12:05] para poder funcionar
[01:12:05 - 01:12:06] nessas versões
[01:12:06 - 01:12:07] mais novas do Elementor.
[01:12:09 - 01:12:11] Mas essa questão do visual
[01:12:11 - 01:12:13] é assim que o Malti faz.
[01:12:13 - 01:12:15] Se o seu tema não faz,
[01:12:15 - 01:12:16] você vai ter que fazer
[01:12:16 - 01:12:17] por algum modo aí,
[01:12:17 - 01:12:18] entendeu?
[01:12:19 - 01:12:20] Depois eu ponho para vocês
[01:12:20 - 01:12:21] lá no meu link
[01:12:21 - 01:12:22] do GitHub
[01:12:22 - 01:12:25] com esses formulários aí.
[01:12:26 - 01:12:27] Pessoal,
[01:12:27 - 01:12:28] alguém tem alguma pergunta
[01:12:28 - 01:12:29] aqui em relação a essa,
[01:12:29 - 01:12:29] até agora,
[01:12:29 - 01:12:30] em relação aos formulários?
[01:12:33 - 01:12:33] Tudo tranquilo?
[01:12:35 - 01:12:36] Então, a gente encerra
[01:12:36 - 01:12:37] essa aula aqui.
[01:12:37 - 01:12:37] Na próxima aula,
[01:12:37 - 01:12:39] aqui há 5, 10 minutinhos,
[01:12:39 - 01:12:39] a gente continua
[01:12:39 - 01:12:40] com o formulário aqui
[01:12:40 - 01:12:42] para mostrar os campos
[01:12:42 - 01:12:43] e as ações.
[01:12:43 - 01:12:44] Beleza?
[01:12:45 - 01:12:45] Beleza.
[01:12:46 - 01:12:47] Um abraço,
[01:12:47 - 01:12:48] vamos tomar um cafezinho,
[01:12:48 - 01:12:49] dar um pulo no banheiro
[01:12:49 - 01:12:49] e a gente já volta.
[01:12:52 - 01:12:52] Tchau, tchau.
[01:12:56 - 01:12:56] Tchau.

---

## 📄 Transcrição Integral Contínua

Então beleza pessoal, hoje a gente vai falar aqui sobre formulários, que é um recurso aí do Mautic, e que tem também bastante truquezinhos aí, que o pessoal às vezes no dia a dia acaba não conhecendo, acaba não usando, e é um dos carro-chefes também do Mautic.
Todos vocês já usaram formulários do Mautic? Ou alguém nunca montou um formulário do Mautic?
Todo mundo já usou, né?
Eu já tentei aprender a ver como é que funciona esse formulário aí, mas não aprendi direito não, vai, e aí a aula tem que ter aprendido, os trucos.
É, o formulário, ele é o maior modo de você ter um input no Mautic, né, então você vai sempre aí utilizar um formulário em uma landing page,
que é o que a gente chama hoje de modo tradicional, né, desde o começo aí da automação de marketing,
do inbound marketing,
o formulário, ele tá aí, né,
na vanguarda aí, pra poder ajudar a gente a acolher,
acolher o lead, né, capturar o lead.
Só que passou o tempo...
Onde ele vai conseguir,
onde ele vai conseguir, é,
ter os dados, né, do cliente,
pra poder entrar em contato com ele, né?
Isso, é onde vai entrar ali o cara no Mautic,
entendeu?
Então, assim, muita, é, existe uma teoria, pessoal, até nesse livro aqui mesmo, que eu, de novo, falando dele pra vocês,
recomendo muito que vocês comprem.
Eu vou colocar um link lá, eu não gosto de colocar link, porque o pessoal acha que eu tô fazendo link de afiliados, sabe?
Mas eu vou pôr o link diretão lá da Amazon,
que é onde foi, onde eu comprei,
chegou em um dia o livro pra mim.
Mas, assim, ali ele fala, né, que o formulário,
ele é uma barreira pro contato,
com uma pessoa normal.
Esquece que o cara é um contato, né,
aqui ele sempre fala, né,
a gente tem que tirar as camadas da pessoa,
entender que é um ser humano que tá ali.
E é um ser humano que tem, assim,
a própria história,
um grau de conhecimento específico,
enfim,
a gente acaba pensando muito em lead,
em contato,
você esquece do fator pessoa, né?
Ele acaba sendo só um número, né,
só mais um objeto ali dentro da sua automação,
e não uma pessoa, né?
Quando você começa a pensar na pessoa,
você percebe assim,
imagina uma pessoa de 40 anos,
que é tecnologicamente ativa.
Ela entende perfeitamente o que é um formulário,
porque ela entra num banco,
ela entra numa rede social,
ela preenche formulários, né,
ao longo do tempo.
Às vezes o cara se cadastra no sistema.
Então tem gente que tem uma afinidade com o formulário.
Essas pessoas, elas tendem, né,
a não hesitar em preencher um formulário.
Mas tem aquele grupo que já é assim,
não é tão, assim,
não tem uma afinidade tão grande com a tecnologia.
Muitas dessas pessoas, pessoal,
eles não têm.
O formulário pode ser uma enorme barreira pra eles.
Então quando a gente fala em campanha de colher leads,
é importante ter lá, né,
a persona,
você montar lá o avatar na persona
pra falar assim,
olha, esse cara aqui,
ele é fulano de tal,
ele tem tal,
total característica,
e é uma pessoa que,
né,
você montou um público ali,
é uma pessoa que vai,
vai ter uma afinidade com a tecnologia.
Só que às vezes, pessoal,
dependendo do público que vocês vão trabalhar,
o formulário vai ser extremamente simples.
Você não pode perguntar muitas coisas, né,
dependendo do que você pergunta,
também é bom não colher.
Eu trabalhei muito tempo
aqui com um cliente
que era um advogado criminal.
E ele falava,
Luiz, as pessoas não dão o telefone.
Mas por que não dá o telefone?
Porque elas acham que eu vou rastrear
o celular delas pela torre,
entendeu?
Então, assim,
é pra você ver como é que, assim,
eu montaria facilmente um formulário
com nome, e-mail e telefone
pra falar assim,
olha, eu vou te mandar um WhatsApp,
eu vou te mandar uma mensagem,
ele falou,
olha, não é assim que começa.
Ele até dá o WhatsApp,
mas geralmente ele dá o WhatsApp
quando ele tá com você
frente a frente.
Assim,
a primeira vez,
o primeiro contato,
ele tem que pedir
o mínimo de informação da pessoa,
né,
e trabalhar a pessoa
pra daí sim
ele se sentir confiante
e oferecer mais dados pra ele.
Eu fiz duas consultorias com ele,
né,
e eu aprendi muito ali isso daí.
Que dependendo do público,
o formulário,
ele é um problemão, né.
Tem campanha que dá errado
porque tem um formulário grande lá.
E tem muita gente
que não acredita nisso,
muita gente que não leva isso a sério, né.
Aqui na Power Tico, pessoal,
por muito tempo também
a gente colhe só nome e e-mail.
Alguns eventos
eu tô pegando o telefone,
alguns eu pego o cargo, né,
mas eu tô optando
por escolher muito
o que eu pego da pessoa
num formulário, né.
E assim,
eu não sei qual que é o público de vocês,
quem atende aí
mais de um cliente, né,
é sempre bom pensar nisso,
assim,
sair um pouquinho da caixa,
vamos dizer assim,
e pensar assim,
olha,
pra esse público aqui,
eu preciso saber o nome da pessoa,
né,
eu preciso saber o sobrenome,
tem gente que separa,
tem que pôr o nome,
o sobrenome,
você vai usar onde isso, né.
Por que, pessoal?
Imagina uma campanha
de um lead,
ninguém usa o sobrenome da pessoa.
Você vai poder pegar o primeiro nome,
às vezes,
pra customizar o e-mail.
Olá, Luiz,
tudo bem?
Aí sim,
mas o sobrenome não.
Então,
eu vou fazer o quê?
Eu vou pedir só o nome e o e-mail,
o primeiro nome.
Mas, Luiz,
eu tenho aqui um curso
e eu preciso do nome e sobrenome
pra poder gerar um certificado pra pessoa.
O cara vai comprar o seu curso.
Lá pelo gateway de pagamento,
você pega todos os dados dele,
porque daí sim.
Mas enquanto ele for um contato seu,
você não vai precisar,
você vai gerar o certificado se ele comprar.
Se ele não comprou,
ele não tem certificado.
Lá na hora de comprar,
a pessoa entende
que ela tem que oferecer o nome,
o telefone,
o CPF,
o hotmart,
que eu posso perguntar tudo pro cara.
RG, sei lá,
eu posso perguntar todos os dados dele.
Mas lá é um gateway de pagamento.
Lá a pessoa entende
que ela tá fazendo uma compra
e o uso comum mostra
que num processo de compra
você vai dar os seus dados mesmo.
Então, assim,
eu tenho que pensar, pessoal,
será que eu preciso dessa informação?
Porque vai,
na cabeça da pessoa,
vai frear ela.
Ela vai chegar,
ela vai preencher um,
às vezes ela olha
que o formulário é muito longo,
ela não preenche.
Já contei pra vocês aqui também
um caso,
aqui meu mesmo,
de uma pessoa que respondeu
o e-mail pra mim,
brava, né,
super xingando,
porque eu coloquei,
vai xingando assim,
tava,
o cara não foi legal,
mas eu entendi o ponto dele.
Eu perguntei lá, né,
o cargo,
o nome da empresa que trabalha
e tava desempregado.
Então, assim,
tudo isso faz a gente pensar,
né,
quando eu vou montar um formulário,
eu tenho que pensar,
nossa,
o Malte que me dá
uma infinidade de recursos,
beleza,
mas eu estou montando algo
que vai ter um contato direto
com uma pessoa,
com um ser humano ali,
né,
até onde eu,
aonde eu vou quebrar?
Eu usar muitos dados,
né,
usar muitos recursos do Malte,
e eu conseguir fazer com que a pessoa
preenche tudo aquilo pra mim.
Então,
eu sou partidário
de montar um formulário simples,
você perguntar só o que você precisa,
ainda mais numa campanha
onde você tá super lá no topo do funil,
porque,
imagina só,
pessoal,
eu vou fazer um webinar,
eu vou pegar o nome e o e-mail,
eu só preciso disso.
Aí,
na semana que vem,
eu faço um outro webinar.
eu posso muito bem pegar praquele cara
que eu já tenho
na minha base,
encaminhar ele pra uma landing page,
um formulário,
pra ele completar o cadastro dele,
mas assim,
já não é mais a primeira vez
que ele fala comigo.
Agora,
aquela campanha que eu faço
lá no anúncio,
que o cara vai descobrir eu
e vai vir pra cá,
essa daí eu faço pequenininha.
Então,
eu vou ao longo do tempo
colher informações,
né?
Ao longo aí de dois ou três webinars,
ou depois do webinar,
eu ofereço um e-book,
e no e-book pra esse cara
que eu já tenho o nome e o e-mail,
quando eu for oferecer o e-book,
eu ponho mais campos pra ele.
Quando eu fizer uma campanha no Facebook,
pro cara poder vir direto pra cá,
essa landing page aí,
eu só vou pegar o nome e o e-mail.
Então, eu aprendi a separar isso daí.
Assim,
é muito mais fácil
pra vocês poderem
convencer a pessoa
a preencher aquilo,
porque é um convencimento.
Ela vai entrar numa landing page,
ela vai ver ali
o que você tem a dizer.
Aqui nesse livro mostra
que as pessoas não leem,
as pessoas rastreiam,
as pessoas não leem a fundo.
Até brinco,
que eu coloquei na Universidade de Maltic,
em diversos pontos da landing page,
que o curso é começando dia 27.
Você tem noção da quantidade de pessoas
que lá no Maltic mostrou
que ele acessou a página cinco vezes
e ele perguntou pra mim
quando eu ia começar o curso.
Mesmo tendo em vários lugares lá
quando eu ia começar o curso.
Então, assim,
é assim que funciona.
É essa regra do jogo, entendeu?
Então,
quando for montar um formulário pessoal,
monta um negócio simples,
principalmente se for o primeiro contato.
você está montando um material
de entrada de lead.
Ali vai entrar o lead,
deixa ele entrar
do modo mais facinho possível.
Ah, Luiz,
mas eu preciso dos dados dele.
Aí é questão da estratégia,
é questão de você montar
outros materiais,
outras campanhas aí,
outros conteúdos
para que você possa cada vez mais
explorar esses dados do lead, né?
Obter lá a empresa que ele trabalha,
obter o número de funcionários da empresa,
se ele usa o Maltic,
no meu caso aqui, por exemplo, né?
Agora, logo de cara,
se não vai ter um formulário
para o cara poder preencher,
tende a dar errado, né?
Não é uma das melhores experiências, entendeu?
Alguém que tem algum caso
que quer compartilhar aí
de uso
de formulários aí,
que fez algum teste
e deu certo?
Acho que a maioria
que usa formulários
na Zandpase, né?
para poder conseguir lead.
Ô Luiz,
eu sempre pedi o e-mail,
o nome da pessoa
e já cheguei a pedir o WhatsApp também, né?
Telefone e o WhatsApp, já.
Mas nunca pedi nada mais do que isso, não.
É, o telefone,
geralmente,
o pessoal acaba não colocando ele
como obrigatório, né?
Porque tem gente que realmente...
Até porque, assim,
a permissão que ele te dá
ao informar o e-mail
é uma.
A permissão que ele dá
ao te dar o telefone
é totalmente diferente, né?
Eu comentei com vocês,
acho, na primeira aula
que eu me cadastrei aqui na...
Estavam andando na minha cidade aqui
e me cadastrei
num formulário de...
para o meu menino
poder fazer curso de inglês.
E estava legal até então, né?
Só que eu marquei
uma reunião com o pessoal
e acabou que
a aula do meu menino atrasou
e eu não pude ir
no dia que eu marquei
a aula com eles, né?
E eu avisei, né?
Que eu não podia ir.
Só que desde então
eu recebi
22 ligações
dos caras.
Em dois...
Em três dias.
22 ligações.
E aí eu retornei.
Falei,
ó, moço,
seguinte,
eu marquei com você
e eu não podia aviser
que eu não pude ir.
Falei que eu vou remarcar,
né?
Mas, assim,
eu falei,
ó,
tá me incomodando muito.
A moça começa a me ligar
às sete e meia da manhã
e chegou a me ligar
quase dez da noite.
E eu falei,
eu vou te mandar um print
aqui pelo WhatsApp
da quantidade de ligações
que vocês fizeram.
Então, assim,
a permissão que a gente dá,
pessoal,
quando a pessoa me fornece
o telefone,
ela é diferente.
Eu tenho que ser
muito mais cuidadoso,
porque é algo que incomoda
muito mais, né?
Acho que a maioria de vocês aqui
tem um celular
e tem o e-mail no celular
e acredito que a maioria
não tem notificação no e-mail, né?
Mas tem no WhatsApp,
tem no telefone.
O telefone toca,
ele faz barulho.
O WhatsApp toca,
faz barulho.
Mas, geralmente,
quando o e-mail recebe lá um e-mail,
ele não faz nada.
No meu aqui, por exemplo,
não faz barulho.
Notificações importantes,
o meu Gmail mostra, né?
que o Gmail classificou
como importante, ele mostra.
Mas, assim,
o e-mail,
ele é um canal
que você consegue ser
um pouco mais ativo com ele.
Então, se eles me mandassem
um e-mail por dia,
perguntando se cada dia
me respondesse lá um e-mail,
seria menos chato.
Agora, ficar ligando insistentemente,
assim, já é diferente, né?
É uma permissão que a gente não dá, né?
É um canal muito sensível
que está sendo muito explorado.
Aí é complicado, entendeu?
Então,
alguém tem algum comentário
sobre isso daí?
Sobre formulários?
É, na verdade,
eu até pensei em colocar
em formulário
e não funciona.
O que se faz hoje
é você colocar um call to action
e oferecer um grupo
no WhatsApp
ou especificamente no Telegram.
Ou seja,
e mesmo assim,
tem que controlar
a quantidade de mensagens.
Exatamente.
alguém pegou
meu celular
e me colocou,
fez uma interação
comigo hoje,
desse pessoal
de marketing digital,
que eu recebi
dez mensagens automáticas
uma em seguir a outra.
Isso foi ontem,
um cara famosinho aí.
Também está um abuso
do uso dessa ferramenta.
E assim,
ali a chance
de você ganhar um bloco
ou de você
se queimar
com a pessoa, né?
Então, sim,
que eu falo assim,
olha gente,
no formulário seu,
você vai usar o WhatsApp?
Você vai usar
algum tipo de mensagem?
Não.
Então,
nesse momento
não pede.
Mas quando for utilizar,
quando colocar lá
um campinho,
põe embaixo
os termos,
escreva,
que nem o Pé falou,
eu entro em grupo também.
Esses dias mesmo,
eu estava aqui na minha cidade,
tem um grupo aqui
de carro,
e eu estava
sendo de bobeira,
que eu falava,
quero ver
quando que está meu carro.
E eu entrei no grupo,
entrei no grupo,
pesquisei,
perguntei,
depois eu saí.
Então, sim,
mas quando você entra no grupo,
você vê que uma galera responde,
então o celular
fica movimentado mesmo.
Mas eu entrei ali,
eu pesquisei e entrei lá.
É diferente
de alguém me colocar
nisso daí
e eu começar a receber.
Tem uma ótica aqui,
aqui na minha cidade,
que ela tem um grupo.
E nesse grupo,
ela faz as promoções
no grupo.
E quando você vai
na ótica,
eu fui na ótica
e conversei lá com eles,
ela falou,
você quer entrar no nosso grupo?
Eu sempre posso promoção lá.
Depois eu falei,
ah, eu não gosto muito
de grupo, não.
A gente só faz isso.
Eu falei,
ah, beleza.
Eu peguei e entendi.
Eu estou no grupo lá,
está silenciado.
Mas assim,
uma ou duas vezes por semana,
ela fala,
olha gente,
vem fazer o exame de graça,
olha,
é uma armação nova
que chegou aqui.
É o tipo de grupo
que assim,
eu não olho sempre,
mas de vez em quando
eu dou uma espiadinha,
mas não me incomoda.
Está silenciado,
então assim,
ele recebe mensagem,
mas eu até hoje
não saí desse grupo.
Ele não me incomodou
ao ponto de sair.
Talvez um dia que eu for lá
e troque meu óculos,
eu quero mesmo trocar meu óculos,
mas assim,
vai ficar ali por enquanto.
Então assim,
eles estão sabendo usar o canal.
Não está invasivo,
não está chato,
não está toda hora
pingando mensagem ali.
As pessoas fazem perguntas legais,
teve um dia que uma moça
entrou lá e falou,
olha,
é véspera de feriado,
eu fiz a minha compra,
eu vou receber hoje
ou só segunda-feira?
A moça falou,
olha,
a gente já tem que chegar,
a gente entrega para você
por motoboy,
se você quiser.
Então assim,
é uma informação
que aconteceu ali
que eu vi,
que eu gostei.
Não foi eu que perguntei,
mas você percebe
que o grupo é útil,
né?
É um grupo legal.
Eu falei,
nossa, legal, né?
Se for um fim de semana
estendido e chegar ao meu óculos,
eles me entregam por moto,
né?
Motoboy.
Então ali é um caso
que eu entendi
que é um caso legal,
né?
De uso da ferramenta,
mas ficar muito atento,
tá gente?
Assim,
pedir a permissão para a pessoa,
quando você pedir o telefone,
quiser colocar lá
um checkboxzinho,
olha,
você permite que a gente
recebe um WhatsApp?
Você permite que a gente
converse aí sobre
com você,
é legal também,
é bom ter no Malti
também isso daí,
na hora de montar uma campanha
para fazer o disparo,
é bom ter um campinho lá,
um campinho
boleano
ou uma tag
ou alguma outra coisa
para falar,
olha,
essa pessoa aqui,
ela falou que ela aceita
receber mensagens
pelo WhatsApp, né?
Então, assim,
é importante, tá gente?
Já que ela vai colher
informação no contato,
também colhe a permissão,
né?
A permissão,
no caso,
a pessoa dizer
que ela aceita,
principalmente
no caso
do telefone, né?
Porque
eu acho que assim,
o SMS,
ele é menos invasido,
o WhatsApp,
ele incomoda,
agora,
ficar ligando,
aí é complicado, né?
Então, assim,
ficar atento, tá gente?
Nesse sentido, assim,
de colher informação,
tá?
É, eu tenho até uma observação
em relação a esse sujeito
que me mandou nove mensagens,
uma atrás da outra,
pelo WhatsApp ontem,
e ele fez
até uma coisa
de automatização
que deu errado, né?
Por exemplo,
o PEP é um apelido
e a razão social lá,
quer dizer,
da minha empresa
é PC Educacional,
hoje,
na verdade,
era PEP Consultoria.
O que o sujeito fez?
Ele falou assim,
Oi, tudo bem, PC?
Ou seja,
ele buscou
o nome PC.
Enriqueceu.
Ele enriqueceu o contato
pegando a razão social, né?
Isso, exatamente.
O que nem sempre fica legal.
Eu recebo um montão
de Olá Talk,
porque a razão da partida
é Talk Labs.
Então,
o que a gente recebe
de e-mail Olá Talk,
a gente até vira piadinha
e põe no canal nosso aqui,
sabe?
Olá, o Talk,
quem que é o Talk?
Mas é, cara.
Então, assim,
isso que ele falou, pessoal,
é verdade, né?
Quando você for enriquecer
o contato,
tem uma noção
do que está buscando, né?
É ruim, né,
o PEP?
É PEP, né?
É ruim, né,
quando faz isso,
que não fica legal, né?
Rolar PC, né?
Exatamente.
E, assim,
dá para ver
que é um investimento
bem alto.
Para buscar isso?
É um projeto aí
de coaching,
mentoria de São Paulo,
um projeto bem grande,
quer dizer,
teoricamente bem profissional,
mas só analisando assim
nove mensagens,
só o tempo
que ele mandou
de uma para a outra
foi zero segundo.
Um, dois, três,
quatro, cinco, seis,
e ali ele cometeu
seis erros.
É.
Ele estava mandando
WhatsApp pelo Maltic.
Estava mandando
WhatsApp seguido ali, né?
Esse também
é uma outra questão, né?
Na comunicação ali, né?
Outra coisa, pessoal,
que eu acho legal
a gente falar
do formulário,
além de buscar
o que precisa,
é você saber
como,
a gente vai ver
como é que faz
para criar, né?
Um formulário,
mas como que você
solicita isso, né?
Como que você
escreve ali
para a pessoa
poder permitir, né?
Então, assim, pessoal,
quando você for usar
um formulário do Maltic,
você vai criar
um formulário no Maltic,
você vai adicionar
os campos pelo Maltic,
e tudo acontece
pelo Maltic.
Além disso,
caso você não queira,
fala, Luiz,
não quero usar
um form do Maltic.
Eu comprei uma licença
do Elementor Pro
e eu quero montar
no Elementor Pro.
Não existe ligação,
tá, gente?
Nesse form que você
faz no WordPress
com o form do Maltic.
Quando você usar
um formulário externo,
você vai ter que
se comunicar com o Maltic
através da API.
Então, não tem nada a ver
com o formulário aqui.
O que eu vejo, às vezes,
é o pessoal montar
no Elementor
no formulário
e vir no Maltic
e montar um igual,
entendeu?
Não precisa,
não é assim que funciona, né?
Ou você usa o Maltic
ou você usa o externo.
O externo
vai ter os prós e contras,
mas o Maltic
vai ter prós e contras.
O que eu posso adiantar
para vocês hoje,
assim,
que é o maior contra
do Maltic
é em termos visuais, né?
Ele não vem
com uma carinha
muito bonita.
e aí tem um,
o que eu posso usar
como defesa também
disso daí,
é que geralmente
o tema que você usa,
o seu WordPress,
ele que tem que formatar
o formulário.
Então, o Maltic,
ele parte desse princípio.
Eu vou te dar
um formulário
sem formatação
e você precisa
me formatar, né?
O Maltic
permite também, pessoal,
que você crie temas
para formulário.
Então, imagina
que você monta
muito formulário
no seu Maltic
e você tem aí
um desenvolvedor,
você tem alguém
que presta algum tipo
de serviço para você
e em uma horinha,
duas horinhas,
no máximo,
ele consegue deixar
o seu formulário bonito.
Qual que é a vantagem disso?
Sempre que você for usar
um formulário,
você escolhe aquele tema,
então seus formulários
ficam todos iguais, né?
Em questão de aparência,
o tamanho do campo,
a cor do botão,
a cor dos rótulos,
o espaçamento.
Então, o Maltic,
ele por padrão
não formata,
você pode criar um tema
para formatar
e você também pode
utilizar aí um CSS,
algum outro script
para você poder formatar
o formulário.
Beleza?
Todo mundo aqui
já teve um problema
com a aparência
do formulário do Maltic,
tenho certeza, né?
Então,
é um tópico aí
bem discutido, né?
Mas é essa a ideia,
tá, gente?
Assim, é essa a ideia dele, né?
A gente dá um formulário
simples mesmo
e você é o encarregado
aí de dar uma cara
para ele,
dar uma aparência
para ele.
Depois,
eu compartilho no Telegram
com vocês
e eu vou pôr aqui
na aula também,
no corpo ali da aula,
eu vou pôr um link
de um repositório
que eu tenho no GitHub
onde eu tenho
alguns modelos
de formulário
você só copia
e cola no seu WordPress
e ele já formata
para você.
É bem simples,
mas serve como base também
para quem conhece
um pouco aí
de CSS
ou assim,
olhando assim
dá para você poder
modificar.
que a gente não faz mal
a essa sobre isso também.
Mas entenda o seguinte,
quando você usar
um form do Maltic,
você é o responsável
por dar uma aparência
para ele, tá?
Ou usa um tema, né?
O Maltic já vem
com alguns temas,
eu particularmente
uso uns temas
do Maltic mesmo,
assim,
para mim o formulário
ali está ok,
mas tem muita gente
que gosta mesmo
de ir ali
e customizar,
ir mais a fundo
na questão
do design, né?
Tudo bem,
é bom mesmo isso aí,
é um caminho bom,
mas entenda
que você vai ter
que fazer isso daí, tá?
O Maltic
não vai te ajudar
em relação a isso, né?
Ele não tem
nenhum formatador,
nenhum editor ali
que permite
que você mude
a aparência
do formulário,
tá bom?
Pessoal,
para criar um formulário
do Maltic
é simples,
eu vou vir aqui
em formulários, né?
E eu vou clicar em novo.
Eu tenho dois tipos
de formulário.
Eu tenho um form
de campanha
e um form autônomo.
Existe uma diferença
muito grande
nos dois, né?
E é bom vocês
conhecerem os dois.
O formulário
de campanha,
ele só vai ser utilizado
para estartar
uma campanha.
Esse formulário,
o formulário em si
não faz mais nada, né?
Ele não vai ter
nenhum tipo de ação,
ele só vai ser
uma fonte
de contatos
para a campanha.
Qual é a vantagem
disso?
É uma maneira
que você tem
de injetar um contato
na campanha
diretamente.
Então,
eu preenchi meu nome
e meu e-mail,
apertei enviar,
já estou na campanha.
Então,
você consegue ganhar
um tempo grande
usando esse modelo
de campanha.
Qual é a desvantagem
dele?
Geralmente,
você vai querer
colocar manualmente
contatos
nessa campanha.
Ou em algum momento,
você vai querer
colocar outros leads
na campanha.
E nesse caso,
você não está
preenchendo o formulário,
você está pegando
um segmento,
você está segmentando
alguma coisa ali.
Então,
quando você usa
um form de campanha,
você é obrigatório
a preencher esse form.
Luiz,
eu tenho aqui
mil contatos
que eu queria
que esses mil contatos
também passassem
pela campanha.
Não tenho o que fazer,
gente.
Não é assim
que ele funciona.
Teria que esses mil contatos
preencher o formulário seu.
Por quê?
Porque você está usando
um formulário
como origem de campanha.
Então,
é um recurso
que o Mount
que dá,
tem assim
a sua aplicabilidade,
ele é bem mais simples,
então ele funciona
para você poder
ganhar esse tempo
de preencher
e já entrou,
porém,
te dá essa limitação.
Vai ter que sempre
preencher esse formulário
para poder entrar.
Tudo bem aqui,
pessoal,
em questão
do form de campanha?
Quando você usar ele,
vai ter que preencher ele
para poder entrar na campanha?
E aí eu tenho
o formulário autônomo,
que é esse roxinho aqui.
Esse formulário autônomo,
ele é extremamente flexível,
porém,
esse formulário autônomo
não starta uma campanha.
O de campanha
starta a campanha,
o autônomo
não starta a campanha.
O que o autônomo faz?
Geralmente,
como que eu uso ele?
Eu vou montar o formulário,
assim que a pessoa preencher,
eu vou dar uma tag
para ela,
por exemplo,
preencher o form 50,
por exemplo,
o formulário de preencher
o formulário de contato,
qualquer nome de tag.
Ele preencheu,
ele vai receber essa tag.
Aí eu vou criar um segmento
que vai filtrar essa tag.
Eu posso até colocar
outros filtros
para pegar outras pessoas
na minha base.
Esse segmento
é o que vai startar
uma campanha.
Então eu vou ter
a facilidade
de colocar uma campanha,
uma automação ali,
todo mundo
que preencheu
o formulário
através da tag
e quem mais
eu quiser
através dos filtros
do segmento.
Entenderam, pessoal,
a diferença de um e outro?
O de campanha
tem que preencher.
O autônomo,
ele vai aplicar
uma tag ali
e a pessoa vai entrar
em uma campanha
através de um segmento.
Pegaram essa parte aqui?
Eu acho que 100%
dos meus formulários
são autônomos,
porque tem uma questão
a mais aí.
O form de campanha,
toda a lógica
do formulário,
toda a lógica
ali de dados
fica na campanha.
Ah, Luiz,
eu vou dar ponto
para o contato,
porque ele preencheu.
É na campanha.
Luiz,
eu vou mandar um e-mail
de obrigado.
É na campanha.
Luiz,
eu vou fazer...
É tudo na campanha.
Eu quero colocar ele
no segmento,
eu quero pôr uma tag,
tudo na campanha.
O formulário autônomo,
o legal dele
é que ele próprio
faz algumas ações
sem precisar
de uma campanha.
Então, eu vejo
muita gente falar assim,
Luiz,
eu queria que assim
que a pessoa
preenchesse
o meu formulário,
ela já recebesse
uma mensagem
de obrigado.
Pelo autônomo,
fica mais fácil,
porque o e-mail
não passa por fila,
você não precisa
montar uma campanha
e esperar rodar
a cron de campanha,
esperar rodar
a cron de segmento,
daí o cara
poder receber lá
o obrigado.
O próprio formulário,
assim que ele enviar,
nesse processo
de redirecionar
a pessoa,
o envio do e-mail
é feito.
Então,
enquanto ele redireciona,
a hora que redirecionou,
significa que o e-mail
já saiu.
Então,
esse formo autônomo,
ele te dá
muito mais
flexibilidades
e em muitos casos,
você até economiza
uma campanha aí,
você não precisa nem
montar uma campanha.
Ah, Luiz,
eu quero marcar
uma tag no contato,
eu quero mandar
uma mensagem
de obrigado
para ele,
eu quero dar
cinco pontos
para ele,
porque ele preencheu
esse formulário aqui,
você faz tudo isso
no próprio formulário,
sem ter uma campanha
para fazer isso.
Pegaram aqui?
Eu tenho uma dúvida aí,
Luiz.
Opa,
manda aí.
Bom,
você está me falando aí
que no formulário autônomo,
assim que o cara preencher,
no redirecionamento,
o envio já é encaminhado,
certo?
E ele não vai pegar uma fila,
então ele não entra na fila.
Não.
Tá.
Mas no caso,
quando eu tenho clientes,
às vezes eu tenho campanha
que a quantidade
de cadastros
é muito grande,
muito rápido.
Por exemplo,
eu tive uma campanha
de um processo
no mês passado
em que em uma hora
eu tive mais ou menos
uns 4 mil cadastros.
Você está entendendo?
Aí já é melhor.
Mas eu posso ter problema?
Pode.
Aí pode.
É porque assim,
aquela questão
do primeiro plano
e o segundo plano.
Tudo que acontece
no primeiro plano,
vamos dizer,
no servidor web,
ele vai ter sempre
menos recursos
e tende
a ter mais chance
de travar.
Então,
quando você usa
um formulário autônomo
e envia um formulário
por ele,
envia um e-mail
por ele,
ele está rodando
no primeiro plano.
Então,
as coisas acontecem
em tempo real,
vamos dizer assim.
Então,
quando você tem
um volume muito grande
e você fala assim,
ah, Luiz,
eu vou ter que,
apesar de ser
uns 4 mil e uma hora,
dá quantos por minuto,
quantos concorrentes,
por exemplo,
assim,
o problema maior,
Ricardo,
é a concorrência.
Ah, Luiz,
deu 10 pessoas
assim no mesmo segundo,
por exemplo.
Aí pode ser problema
que o seu mouse,
o seu servidor web,
ele não está projetado
para aguentar
um trabalho desse.
Aí aconselho você,
fala assim,
mesmo o formulário
tendo a opção
de mandar e-mail,
eu não vou mandar
o e-mail por ele,
eu vou mandar
o e-mail pela campanha,
porque ela roda
lá pelo segundo plano
do servidor web,
no servidor ali,
e lá tem todo
o recurso possível
para poder mandar
esses e-mails aí,
entendeu?
Então,
é legal por causa disso aí,
se for uma coisa
muito grande,
ah, Luiz,
eu vou ter muito,
uma enxurrada
de pessoas simultâneas,
né?
Tem gente,
ou Ricardo,
que não tem simultâneo,
às vezes tem.
Ah, Luiz,
eu tive 4 mil cadastros,
mas ao longo do dia,
aí já é auto-história.
Então, assim,
não teve ninguém ali
no mesmo segundo
rodando,
entendeu não?
Mas, de qualquer forma,
eu poderia estar
utilizando o autônomo,
e aí o que popula
a campanha
pode ser o segmento,
não é verdade?
Isso.
Que aí fica mais tranquilo
em vez de estar usando
o formulário de campanha.
Isso.
Beleza.
Então, assim,
você continua usando o autônomo
para ele poder fazer alguma coisa,
marcar uma tag no contato,
entendeu?
E, assim,
e outra, né, gente,
assim,
é questão também de conversar
com quem fornece o malte,
que a Sarah mesmo
sempre está mexendo com isso aí, né?
Fala assim,
ah, eu quero mudar
o tempo da minha Chrome,
eu quero pôr minha Chrome
de um minuto,
dois, dois minutos.
Tem malte que dá
para colocar, né?
Então, apesar de passar
pela Chrome,
passar pela fila,
vai demorar
dois, três minutos ali
para a pessoa
poder preencher.
Às vezes,
nem é tão crítico, né?
Assim,
demorar esse tempo aí, né?
Mas é muito bom isso aí,
Ricardo, assim,
é...
Beleza.
Se for um volume grande,
vamos evitar usar isso daqui,
tá?
O volume que eu falei,
um volume muito grande
concorrente, né?
Beleza.
No mesmo momento ali.
Valeu, obrigado aí, cara.
Alguém tem mais alguma pergunta aí
em relação ao formulário?
Pode continuar aqui.
O Carlos perguntou
se tem algum limite.
Não tem, Carlos, assim,
o limite é assim,
nem por hora,
é realmente coisas paralelas,
porque você tem um limite
de memória.
Então, assim como o Malte
que mandou um e-mail,
ou a pessoa preencheu
um formulário, por exemplo,
e mandou um e-mail,
ele vai consumir ali
30 MB de memória,
por exemplo.
Você tem 10 pessoas
fazendo isso,
naquele mesmo momento,
então,
são 300 MB de memória.
Chega uma hora
que atrapalha.
mas, assim,
ele manda
e já limpa.
Então, ele usou 30
e pum, acabou.
Foi só mesmo ali
por um ou dois segundos ali
que demorou
para processar tudo aquilo
e ele já liberou
aquela memória de volta.
A questão maior é assim,
quando eu estou
com muitas coisas
acontecendo ao mesmo tempo,
então,
imagina que no intervalo
de um segundo
teve 10 envios.
Aí, no próximo segundo,
teve mais 10,
uma campanha grande
que você fez.
Às vezes,
não dá tempo
do servidor
liberar aquela memória
para o outro poder usar.
É ali que ele trava.
Entendeu?
É ali que as coisas
ficam mais travadas, né?
Porque o servidor web,
ele vai ser sempre
muito limitado.
A natureza dele
é essa mesmo, né?
É ser limitado.
Então,
aí que é bom
você usar a Chrome,
porque a Chrome
vai ser mais inteligente
no uso de recursos.
O próprio Linux
vai trabalhar melhor
ali para poder rodar
aquilo ali para você, né?
Coisa que não acontece
no servidor web, entendeu?
É só mesmo, assim,
essa questão, assim,
por segundo,
vamos dizer assim,
quantas pessoas
por segundo
eu estou recebendo?
Até porque, assim,
a hora que você tiver
mais de uma pessoa
por segundo,
você está feito, né?
Aí dá para escalar
esse mouth tranquilamente.
Mas, às vezes, assim,
ah, Luiz,
eu recebo, assim,
um por minuto.
Beleza,
dá para continuar
mandando por autônomo.
Aí não vai
atrapalhar nada, entendeu?
Mas a hora que for
paralelo, assim,
aí já é complicado.
Beleza, pessoal?
Então, eu vou escolher
aqui o meu formulário
autônomo, né?
O formulário autônomo
e o formulário
de campanha,
em relação a...
Eles são
98% iguais.
O que é diferente
é que no
de autônomo, né?
O formal autônomo,
eu vou ter mais ações
aqui, ó.
No de campanha,
você vai ter
bem menos ações aqui.
Mas, no geral,
eles são todos iguais,
tá, gente?
Não tem uma diferença, assim,
de um para o outro, não.
Então,
aqui no formulário, né?
Eu tenho isso aqui, ó.
Eu vou pôr um nome
para o meu formulário.
Esse nome é...
Só você ver
esse nome do formulário aqui.
Eu recomendo
que vocês usem...
Assim,
ó,
eu vou dar um exemplo
do meu da partícula aqui, ó.
Então, ó.
O Rodrigo fez
pesquisa do plugin Kanban.
Interesse na universidade de Maltic.
Inscrição no Webinar Maltic.
Webinar Maltic no TN WhatsApp.
Interesse no curso do N2N.
Eu gosto de colocar
nomes assim, né?
Então, assim,
vamos dizer assim,
quem está ali dentro?
Pessoas interessadas
no curso de Maltic.
Então,
essa é a nomenclatura.
Tem gente que gosta de colocar
NJ5XV9.
Beleza, né?
Mas tenta usar um nome
mais claro, né?
para saber o que está ali, né?
E aqui na descrição também, né?
Então, eu coloco, olha.
São pessoas que participaram
do Webinar
do mês de julho.
Total, total, total, total, né?
É uma maneira que você
tem de documentar, tá bom?
Outra opção interessante
que tem aqui, pessoal,
no formulário do Maltic,
são esses atributos aqui, né?
Eu vou ter isso aqui no formulário
e eu também vou ter isso aqui
nos campos.
No HTML,
a gente tem uma série
de atributos
que eu posso colocar
nos meus componentes, né?
Para que um dev
possa vir aqui
e customizar.
O que o Maltic faz?
Você pode vir aqui
e colocar,
até dar um exemplo ali, né?
Eu posso colocar
o name,
my form,
class,
alguma outra coisa, né?
Você pode criar
mais atributos
para esse formulário, né?
Isso aqui é legal
porque quando eu vejo
um cliente que tem
uma equipe
que trabalha
com desenvolvimento,
você percebe
que eles usam isso daqui
dá mais poder ainda
de customização
do formulário.
Se você não tem um desenvolvedor
ou não pretende usar
um recurso muito avançado
com o formulário do Maltic,
não se incomode
com esse campinho aqui, tá?
É só para constar mesmo
que ele tem isso daqui,
né?
para quem quer ir
dar um passo além aí, né?
Na construção do formulário.
E aqui eu tenho
essas três opções aqui, né?
De o que vai acontecer
depois que a pessoa
preencheu esse formulário.
Então, preencheu o nome
do formulário,
posto na descrição dele
e o Maltic pergunta,
Luiz, beleza,
o Pepe, ele veio aqui
e preencheu o seu formulário.
Vai acontecer o quê?
Qual é o feedback
que ele vai ter?
Permanecer no formulário,
o Maltic vai limpar
o formulário
e ele fica ali.
Vai mandar ele
para uma outra página
ou você vai exibir
uma mensagem?
Aqui no livro,
no Nome Fácil Pensar,
ele fala bastante
sobre o feedback
para o usuário.
A pessoa entender
que algo deu certo
ou ela entender
que algo deu errado
e até mesmo
ela entender
que algo aconteceu, né?
Independente
se foi certo
ou se foi errado.
Então, geralmente, pessoal,
quando você exibe
uma mensagem,
nesse caso aqui,
exibir mensagem,
por mais que você
coloque aqui
obrigado por preencher
o formulário.
Pelo fato de ser uma mensagem
que vai aparecer ali em cima,
dá a entender
que algo deu errado,
porque a gente tem
um costume
de usar a validação
de formulários
para dar essas mensagens.
Então,
se você colocar um campo
como obrigatório,
por exemplo,
e apertar aqui
o salvar do Maltic,
aqui, por exemplo,
ele não vai salvar,
ele vai me dar uma mensagem.
ele vai dizer assim,
ó, Luiz,
o nome aqui é obrigatório,
a mensagem aqui
é obrigatória.
Então,
acaba que o uso comum ali
ficou o seguinte,
deu mensagem,
deu errado.
Para o usuário final,
é essa a regra que ele fala.
Aqui nesse livro,
ele fala muito isso daí.
Então, pessoal,
o que eu recomendo
que vocês façam
quando a pessoa preencher
um formulário,
é você encaminhar ela
para uma outra página.
Então,
essa é a melhor maneira
da pessoa perceber
que deu certo.
E nessa outra página,
você põe lá,
obrigado,
aguarde um ou dois minutos
para você poder receber
aqui o seu e-book
no e-mail.
Então,
assim,
é uma questão
de usabilidade.
Luiz,
funciona isso aqui?
Funciona.
Ok.
Mas entendo que
em termos de usabilidade,
em termos da pessoa,
uma pessoa leiga,
ou uma pessoa
que não tem muito
tato com tecnologia,
ele vai achar
que foi alguma coisa
que falhou,
porque geralmente
você usa mensagens
para coisas que falham.
Então,
acaba que fica
no senso comum ali.
Entenderam essa parte
aqui, pessoal?
Luiz,
e também para a TR
poder marcar evento
de Facebook ou Google,
tem que ir para outra página,
senão não consegue, né?
Não consegue,
justamente por questão
de feedback, né?
Tem empresa
que eles vão obrigar
você a já usar um padrão,
porque eles lá sabem
que esse é o melhor caminho,
vamos dizer assim, né?
Eu acho que a melhor opção
é você sempre redirecionar.
Encaminha a pessoa
para algum lugar ali,
né?
E nesse lugar,
explique,
olha,
deu certo,
obrigado,
muito, né?
Enfim, né?
Você consegue
fazer essa,
essa,
dar esse feedback
para a pessoa, né?
Deixa eu colocar aqui
uma coisinha
para vocês verem aqui, ó.
Então, vamos supor
que eu tenho aqui
uma página PowerTik.
Deixa eu ver
se essa página
está existindo ainda.
Então, eu tenho aqui
uma paginazinha aqui.
O que acontece, pessoal?
Aqui nessa URL
de redirecionamento,
eu posso vir aqui, ó,
e colocar uns parâmetros,
certo?
Então, imagina
que eu vou passar
um parâmetro de e-mail.
E aqui,
eu posso usar
os tokens do Maltic.
Ah, então,
isso aqui é um truque legal
que o Maltic te dá.
Você encaminha a pessoa
para algum outro lugar
e você pode passar parâmetros
que ela te forneceu aqui
para esse outro lugar também.
Entendeu essa parte aqui?
Você poder,
aqui na URL de redirecionamento,
você poder passar
os dados do contato.
Então, imagina
que ela vai vir
para essa página aqui, né?
Aqui a página,
essa aqui é a página padrão
que a gente tem
para o Webinar, né?
Então, eu fui lá, ó.
Obrigado para a inscrição
no Webinar.
Você vai receber um link
para o Webinar
um pouco antes do evento.
Só.
em uma turminha ali
dando um valeu,
entendeu?
Não, você faz parte
aqui da nossa equipe.
Isso aqui já é o suficiente
como um feedback
para que a pessoa
preencha o formulário
e receba esse feedback
que, olha,
você está falando para ela,
você está sendo
muito bem claro para ela, né?
Deu certo, obrigado, entendeu?
Aqui fala, né?
Continua navegando no blog.
Você vem aqui,
eu mostro umas
coisinhas aqui
para a pessoa, tudo, né?
Então, é só para vocês
terem essa noção aqui
da questão do feedback.
Pegaram a questão
da questão aqui do feedback?
Luiz.
Oi.
E esses parâmetros aí
que não ficou muito claro
para mim,
eles serviriam para que exatamente?
Esses parâmetros aí
depois do barra?
Cada caso é um caso, Thiago.
Por exemplo, assim,
eu não uso para nada,
eu não uso parâmetro nenhum.
Mas vamos supor
que você quer encaminhar
a pessoa para um gateway
de pagamento, por exemplo,
para a pessoa poder preencher
lá um boleto.
E como ela já te deu
o nome e o e-mail,
esse gateway pode falar assim,
olha, Thiago,
se você passar como parâmetro
na URL o e-mail,
eu já consigo preencher
um campo para você aqui.
Então, ainda que você tem
de um sistema
conversar com o outro,
entendeu?
É só mesmo sim
que mostrar que o Mount
tem a flexibilidade disso,
mas depende muito
da aplicação.
Tem um plugin
para o WordPress, Thiago,
que eu não lembro agora o nome,
se alguém me lembrar aí,
depois eu até ponho
no grupo também lá.
Acho que é o URL Parans.
Acho que é isso mesmo.
Quer ver?
O WordPress URL Parans.
Deixa eu ver aqui.
Ele dá...
É isso mesmo, ó.
O URL, ó.
Estou velho,
mas nem tanto.
Ele é um plugin, Thiago,
aqui para você ver, ó.
Ó.
É um shortcode,
na verdade, né?
Deixa eu pegar um exemplo
bom dele aqui,
que está meio bagunçado o textinho.
Eu acho horrível
essa tela do WordPress aqui
de explicação aqui, ó.
Está vendo aqui, ó?
É um short...
Você instala ele, né?
Ele é um shortcode.
Está vendo aqui, ó?
O URL Paran.
Você põe o nome
do parâmetro aqui, né?
Vamos pôr o first name.
Nenhum texto padrão,
caso não...
Esse parâmetro
ele não esteja preenchido.
Se eu tenho esse plugin
no meu site,
aqui, por exemplo,
e eu venho aqui no mount,
aqui, ó.
E coloco aqui
o first name, aqui, ó.
Onde você colocar
isso aqui no shortpress,
ele vai pegar o nome
que está na URL
e põe na página.
Então, ficaria um legal,
por exemplo,
para a página de obrigado aqui, ó.
Você não me informou
o seu nome, Thiago?
Eu vim aqui e escrevi assim, ó.
Obrigado.
Aqui, ó.
Eu colo esse códigozinho aqui, ó.
Que vai pegar da URL, né?
O seu nome.
Obrigado, Thiago,
pela inscrição no webinar.
É a maneira que você tem
de passar uma informação
que está vindo do mount,
que você passa pela URL
para você poder ler ela
lá no seu WordPress,
por exemplo.
Entendeu?
Entendeu, pessoal,
essa questão aqui do parâmetro?
Entendi, entendi.
Então, assim,
é uma comunicação.
Ah, Luiz,
o Hotmart,
eu acho que o Hotmart
permite que você passe parâmetros
também pela URL
para ele,
para ele já preencher lá
o carrinho da pessoa.
Então, se eu peguei aqui
o nome ou e-mail dela,
eu já posso encaminhar ela
para um checkout
já com o nome ou e-mail
preenchido
através desses parâmetros aí.
Entendeu, não?
É só você ver
que sistema que tem
que permite que faça isso, né?
E aí você,
o mouse que permite
que você redireciona a pessoa
e passe, né?
Esse plugin aqui,
ele é legal para caramba.
Eu recomendo que vocês,
que vocês testem ele aí.
É bem legal mesmo
usar o WordPress aí.
Luiz,
tem algum método
que você conheça
para fazer isso
usando o Elementor?
tem também.
No próprio Elementor,
deixa eu abrir aqui
para vocês verem aqui.
Esse plugin aí
não dá para usar
no próprio Elementor, Luiz?
Dá sim.
Deixa eu carregar aqui
para você ver.
No Elementor,
não precisa nem do plugin.
O próprio Elementor
já faz essa leitura
para a gente aqui
da página.
Deixa eu só carregar aqui
para vocês verem.
o Elementor tem um...
É que no Elementor
ele é bem escondidinho, né?
Essa...
Olha lá,
o cara falou que ele usa
o Forms,
que já faz isso para mim,
mas não sabia dessa forma.
Tem plugin
que já vem preenchido, né?
Vamos pegar, por exemplo,
aqui, ó.
Deixa eu criar um novo.
Como não tem nenhum webinar hoje,
então eu posso bagunçar aqui
o meu...
A minha página, obrigado.
Depois eu desbagunço ela.
O Elementor, pessoal,
ele tem a questão
dos tokens dinâmicos, né?
Então,
aqui eu estou passando
um parâmetro, né?
Chamado e-mail, por exemplo.
E aqui no Elementor,
deixa eu pegar aqui, ó.
Também tem essa tag dinâmica aqui, ó.
Ele vem aqui, ó.
Você vai ter a opção de...
Cadê?
Parâmetro de consulta.
Está vendo aqui?
Então,
o que é o parâmetro de consulta?
Cadê aqui, ó?
Você vai vir aqui e vai colocar, ó.
É do tipo get, né?
O get, ele vem pela URL ali.
Aí eu vou vir aqui e vou colocar
o meu parâmetro, né?
O first name, por exemplo,
que eu estou usando lá.
Opa!
Estou errado aqui.
First name.
E aqui no avançado,
ele fala assim, ó.
Aqui você pode colocar uma coisa antes
ou um textinho depois ainda.
Né?
Então...
O que eu estou fazendo aqui, né?
Eu vou preencher esse meu
H1 aqui
com o que tiver na URL
no parâmetro first name.
Não sei se vocês conheciam
dessa forma aqui, né?
Mas...
Deixa eu atualizar para vocês verem aqui.
como o first name.
Eu uso o da pendine.
Tem hora que ele dá um lag ali
para poder atualizar as coisas.
Olha lá.
Está vendo aqui?
Então, eu passei o Luiz aqui
pela variável, né?
Ó, first name igual Luiz, né?
Ele preencheu para mim ali o Luiz, ó.
Não sei se vocês conheciam
desse modo aí.
Mas dá para customizar a página,
entendeu?
É, isso foi interessante
porque eu busco quando,
digamos, já é cliente,
já está na minha base,
aí eu busco lá no banco de dados
e apresento.
Mas vindo assim pela URL,
eu nunca consegui fazer.
É lógico que nem tudo
fica legal colocar ali, né?
Por exemplo,
talvez o CPF da pessoa.
Passar o nome,
passar o e-mail, assim.
É legal para você
comunicar um sistema com o outro.
Aqui no Elementor,
você pode vir aqui ainda
no avançado
e colocar assim, ó.
Valeu.
Eu entro depois,
vou dar um espaço aqui
e colocar uma exclamação.
Qual que é o truque?
Deixa eu salvar.
Ali, ele é meio assim.
Ele é desses, tá, gente?
Ele vai salvar,
mas ele vai apagar
o meu first name ali
e vai colocar de novo
esse Elementor, viu?
Ó.
Então,
estou sem parâmetro?
O que ele faz?
Ó, acho que não vai mostrar nada.
Vamos ver.
Não vem nada,
tá vendo aqui, ó?
A hora que eu colocar
o meu first name aqui,
eu passei Luiz, né?
Olha lá.
Valeu, Luiz.
Deixa eu só arrumar aqui.
Tem que pôr um espaço aqui.
Então, você pode pôr um texto antes
e um texto depois, ó.
Vai de novo mudar meu URL,
mas agora eu vou copiar.
É que assim que atualiza a página,
ele atualiza o preview, né?
Aí você perde os parâmetros ali.
Pegar, pessoal,
a sua questão, então,
do Redirect.
Olha lá.
Valeu, Luiz.
Putz, o pessoal gosta,
entendeu?
Você vai falar,
nossa, que legal, né?
Customizei minha página.
Isso é bem legal.
A gente usa muito
com o chat em jane.
Inclusive,
dá para colocar também
a código HTML, né?
Pode botar em negrito,
pode botar cor no texto ali.
Você fica muito à vontade
para colocar ali no antes
e depois ali.
Para fazer ali, sim.
Então, é uma maneira aí
que tem de...
Acho que o Jet Insider
coloca alguma coisa aqui,
que é para você poder...
Quer ver?
Aqui, ó.
Eu uso esse Unlimited Elementor
para o meu Elementor.
Ele tem aqui, ó.
Cadê?
Deixa eu ver.
Aqui, ó.
Então, por exemplo,
imagina que eu votei
esse quadrinho aqui, ó.
Lá no meu formulário,
eu fiz uma pergunta lá.
Você quer receber?
Você quer fazer parte
da comunidade da PowerTik?
A pessoa respondeu sim.
Então, eu poderia colocar, ó.
Se tiver um parâmetro aí,
comunidade.
Repete o parâmetro.
Comunidade.
O valor for sim.
Então, ele vai mostrar
essa seção aqui, ó.
Se não tiver,
ele não vai mostrar.
Então, dá para customizar
até nesse sentido ainda
de exibir ou ocultar
informações aí da página, né?
Então, esses plug-ins Elementor,
eles vão...
Não tem limite, né?
Esses caras aí.
Mas dá para você customizar
ainda mais nesse truquezinho
de passar parando, tá, gente?
Show de bola.
Outra coisa legal,
que antigamente, por exemplo,
a gente fazia...
Costumava fazer várias páginas
de...
Várias landpages.
Uma para o público que vinha orgânico,
outra para o público que vem
do Google,
outra para o público que vem
do Facebook, por exemplo.
Sim.
Hoje, a gente consegue esconder
usando esse esquema
que você falou aí.
Dependendo de onde vende,
qual que é a origem,
a gente simplesmente mostra
uma cópia diferente,
um texto,
um vídeo,
algo a mais, né?
Bem legal.
Top.
Então, é uma maneira
que tem aí
do formulário do Malt
que passar uma informação
lá para o seu WordPress
e lá no seu WordPress
você trabalha
essa informação aí, né?
Cada plugin,
o Thiago,
vai ter os seus benefícios.
O JetEngine
vai ter as partes desses,
esse que eu uso,
a Limited Elementor,
ele vai ter também
as opções dele.
O próprio Elementor
vai poder exibir.
Tem um plugin
que é fantástico
para o WordPress,
que fica legal,
que isso aqui é o IfSoul,
que é um plugin
que você consegue fazer
um If ali,
uma condição
para exibir ou não
um conteúdo.
Então, cada
cada
plugin aí
vai ter o seu
pró, né?
O seu contra aí, né?
Mas
é uma maneira
que o Malt
tende a passar a bola
para o WordPress
e falar,
o WordPress,
ó,
está aqui o obrigado,
quem preencheu
foi o Thiago
e está aqui
um outro campo
que ele preencheu
também.
E aí você customiza
ali a interação, né?
Entendi.
Quando a gente abordar
o módulo de
de elementos,
a gente vai
entrar mais
sobre esses assuntos aí,
Luiz?
Dá para mostrar
esses dos parâmetros,
sim,
para a gente poder fazer.
É que lá a gente vai
montar a landing page, né?
Mas dá para fazer,
porque às vezes
você já manda
a pessoa
para a landing page
já passando
alguns parâmetros,
né?
que nem o Ricardo
falou ali, né?
Você montou lá
um anúncio
e a pessoa vem,
o link que você põe
no anúncio
já informa para a página
o que ela tem que mostrar
e tem que esconder ali,
entendeu?
específico para aquele público
daquele anúncio, né?
Talvez uma pessoa
vindo para o mesmo
concesso direto
para a mesma página
apareça outras coisas
para ela,
como se fosse um teste
AB,
vamos dizer assim, né?
Pessoal,
pegou então
essa questão
do redirecionamento?
Uma maneira
que você tem
de enviar dados
aí para fora, né?
Beleza?
Beleza.
E aqui tem
essas configurações
aqui, ó,
que a gente dá para mim
nessa aula,
na próxima aula
a gente explora
a questão de campos
e ações.
Aqui, ó,
aquele mesmo esquema
da categoria.
Recomendo que vocês
categorizem os seus formulários,
né?
Fica muito mais fácil
para a sua organização.
Luiz, não tem
nenhuma categoria.
Beleza.
Mas caso você tenha
um Maltic
que vai ter muito formulário,
né?
É legal você categorizar,
né?
Campanhas de 2022,
campanhas de janeiro, né?
Campanhas,
formulário do Black Friday.
É só mesmo
para visualmente
ficar mais organizado, tá?
Mas não tem certo
ou errado aqui,
mas é bom
você criar lá
as categorias, né?
E o que acontece, pessoal?
Um formulário,
ele tem que estar
publicado como sim
para que você
possa visualizar ele, né?
Então,
caso você tenha um formulário,
deixa eu pegar um formulário
que eu tenho aqui.
Deixa eu ver se tem
algum formulário aqui.
Não tem nenhum aqui.
Não,
um formulário
que você fez.
Ah, tem aqui, ó.
Vamos pegar aqui
o newsletter.
Beleza.
Então,
eu vim aqui, ó,
no meu caso aqui, né?
Vou pegar esse formulário aqui, ó.
Quando eu for colocar
um formulário na página
e eu usar
esse automático aqui, ó,
que vai inserir
um script,
se o formulário
está publicado,
o Maltic
vai inserir
o formulário.
Se o form
está despublicado,
mesmo tendo
esse código aqui,
o Maltic
não vai exibir
o formulário.
Então, é uma maneira
que você tem,
talvez, aí,
de bloquear
a mesma galera.
Olha, gente,
uma campanha
que começa
às 18 horas.
Então, por mais
que tenha lá
o pressadinho
que vai acessar
a página
às 17h50,
ele não vai
conseguir converter
ainda, né?
Ele não vai
conseguir preencher
ainda.
É só mesmo
depois das 18 horas.
Então,
como que você faz?
Você vai vir aqui
e vai publicar.
E o que o Maltic
deixa você fazer
em termos
de publicar
e despublicar, né?
É você poder
pôr um horário.
Então, se eu colocar
aqui, por exemplo,
das 15 horas
de hoje
até as 18 horas,
olha lá.
O que eu estou
informando para o Maltic?
Maltic,
o meu formulário
está publicado.
Porém,
quem entrar
antes das 15
não vai ver
esse formulário
e quem entrar
depois das 18
também não vai ver
esse formulário.
Pegaram, pessoal,
essa questão
de você publicar
ou despublicar?
Né?
Assim,
geralmente a gente
quer o lead, né?
Mas vamos supor
um caso mesmo
assim que você quer
que a pessoa
espere até tal momento
para ela poder
ir lá e preencher, né?
É uma maneira
que você tem
de fazer isso daqui, tá?
O Maltic
permite que você
exiba ou não
um formulário.
Caso você venha aqui,
e eu já não recomendo,
tá, gente?
Que vocês façam
isso daqui, ó.
Use o cópia manual.
Eu não gosto
do cópia manual
porque aí eu perco
o controle do Maltic,
né?
No formulário.
Então, você vai copiar
esse código,
esse código aqui.
Você tá forçando
o formulário
a sempre ser exibido
na página.
Então,
o formulário
vai aparecer
para a pessoa,
a pessoa vai preencher,
vai apertar
o enviar,
o form vai falar
não,
não pode enviar ainda.
Então, é melhor
ele nem aparecer
do que a pessoa
preencher
e achar
que deu coisa errada,
entendeu?
Outro problema
também aqui,
pessoal,
do manual,
é que caso você
faça alguma alteração
no formulário,
você tem que vir
de novo aqui,
copiar de novo
e colar no seu site.
Então, toda vez
que você modificar
o formulário,
caso você tenha
usado o manual,
você vai ter que copiar
e colar no seu site.
Quando você usa
o automático,
não,
ele é dinâmico.
Então,
assim,
eu apertei salvar agora,
automaticamente,
a próxima pessoa
que abriu
esse formulário
aqui em algum
landing page,
tá lá a versão
que eu acabei
de salvar aqui.
Então,
ela é bem mais flexível.
Alguma pergunta
aqui em relação
ao copiar,
colar aqui
e também
ao caso publicado?
Eu só queria saber
nessa questão
do horário
da publicação aí,
ele pega o horário
do server
ou o horário
do navegador
do usuário?
Pega do server.
Pega do server, né?
Tem que estar
alinhadinho.
Legal.
E aqui, pessoal,
também é uma outra
questão aqui,
uma questão
de segurança, né?
Caso você use
o modo manual,
eu vou estar
inserindo na página
diretamente
a tag form,
que é o que os botes
adoram, né?
Os botes vivem
atrás
dessa tag form aqui.
E além de
eles preencherem
o seu formulário, né?
Preencherem os campos
e ficarem
fazendo envio
bagunçando,
eles vão pegar também
pra onde que envia.
Então,
esse aqui é o URL
onde o mount
que recebe
esse formulário aqui.
Não é legal
fazer assim, tá, gente?
Por isso que o automático
é interessante,
porque o automático
a página
vai ser carregada
e aí
o formulário
vai ser carregado.
Então,
ele não está
diretamente
no corpo da página.
Ele vai ser
inserido depois.
O bot
não vai entender
isso aí,
a não ser que seja
um bot muito
bem desenvolvido
que renderize
página e espere, né?
Porque a maioria
das vezes não é.
Então,
além de você
ter um ganho
aí de flexibilidade
usando esse automático
aqui, né?
Também tem esse ganho
de segurança, né?
A hora que o bot
analisar a página,
ele não vai achar
um formulário ali.
Esse formulário
só vai ser exibido
quando a página
for renderizada, né?
O que o bot
não faz.
O bot
analisa só o código.
Pegaram?
Sim.
Ô, Luiz.
Oi.
E esse código
aí do automático
coloca no mesmo lugar
lá no Elementor?
Não,
esse código aqui,
você vai colocar
onde você quer
que o formulário
apareça.
No Elementor,
você vai usar
o componentezinho
lá que chama
HTML
para colocar ele.
Você vai copiar
e colar dentro.
Onde tiver
esse componente aí,
ali que vai aparecer
o seu formulário.
É,
o mesmo lugar,
então, né?
Da cópia manual,
a gente coloca o HTML.
Deixa aí a mesma coisa.
O mesmo processo.
Então,
a parte boa
é que se você vier
aqui no Malte
que incluiu
um campo a mais,
beleza,
é só isso.
Na hora que for
carregar novamente
essa página,
tá lá o campo novo
que você colocou.
No manual aqui,
vai ter que vir aqui
e copiar tudo
e colar de novo lá.
Então,
é importante isso aqui,
né?
Porque,
às vezes,
você quer mesmo
bloquear uma página
específica,
alguma página,
né?
Então,
é legal você ter
a flexibilidade
de vir só aqui
e marcar não
e não receber mais,
né?
Um outro item,
pessoal,
é esse daqui,
desativar a indexação
de pesquisa.
Como um formulário
está numa landing page,
muita gente permite
que as landing pages
sejam indexadas.
E o formulário,
ele é uma URL a mais
que o Google
vai acessar ali
para poder fazer
a indexação.
O Bing,
o Baidu,
todos esses temas aí.
Você pode vir aqui
e o Maltico vai informar
através de cabeçalhos,
olha,
eu não quero ser indexado.
Então,
eu,
particularmente,
por padrão,
é o padrão do Maltico,
sim,
aqui,
eu recomendo que vocês
venham e marquem sim
nos seus formulários.
Desativam a indexação deles,
né?
Para evitar
do seu formulário
aparecer na pesquisa
do Google.
Eu quero que a landing page
apareça,
não o formulário,
entendeu?
Então,
é uma questão a mais
que o Maltico coloca aí,
tá?
Beleza aqui?
Então,
é sempre bom
deixar marcado como sim
aqui,
para que não indexe mesmo.
E temos aqui,
ó,
esse modo quiosque.
Esse modo quiosque
é interessante
pelo seguinte,
o Maltico,
ele vai,
o Maltico é assim,
ele não controla lead,
ele controla os dispositivos
de um lead.
Então,
imagina um curso presencial.
Está todo mundo aqui
comigo na minha sala aqui.
Não cabe,
né?
Mas imagina que está todo mundo
aqui na minha sala.
E eu falo assim,
ó,
pessoal,
toma o celular aqui,
preencha aí
essa paginazinha
que depois eu vou mandar
uma mensagem
para vocês ali.
Então,
o que acontece?
Aí a Rose preencheu,
o Maltico registrou,
a Rose registrou o dispositivo
e associou o dispositivo
com a Rose.
Aí a Rose pega o meu celular
e dá para o Pepe.
E o Pepe vai lá e preenche.
O que o Maltico faz, gente?
Quem sabe o que o Maltico faz?
Nesse caso aí,
no mesmo aparelho.
Ele anula o anterior, né?
Ele vai apagar a Rose
e vai colocar o Pepe
no lugar dela.
E depois,
a 14ª pessoa preencher
só vai restar para mim
a última pessoa, né?
Ele vai...
Porque ele está controlando
o dispositivo.
Quando você usa
o modo quiosque
aqui no Maltico,
o que você está dizendo
para ele?
Fala,
olha, Maltico,
assim que você receber
um novo preenchimento aqui,
desse formulário,
você ignora o dispositivo.
Então,
se a Rose preencher o formulário
duas vezes,
só vai ter uma Rose.
Mas a hora que o custódio
for lá e preencher o formulário,
ele vai criar o custódio.
Ele não vai sobrescrever a Rose.
Entendeu?
Então, assim,
o mesmo lead
vai ter só um,
mas um outro lead,
ele vai fazer leads
separados aí.
Então, assim,
é difícil hoje em dia, né?
Você ter um lugar
onde você passa um celular, né?
Mas a gente já fez
muito curso na parte
de quando tinha
um curso presencial
que a gente acabava, né?
Pedia lá o nome,
o e-mail e anotava.
E se não fosse
como o modo quiosque,
você ia perder ali
os contatos.
Só ia sobrar um para você.
No fim das contas,
você ia ter um lead só,
né?
Para você poder conversar ali, né?
Mas a importância aqui, tá, gente?
Outro modo legal
em evento, né?
Que acaba tendo isso daí.
Ou então,
quem trabalha em rede corporativa,
né?
E dentro da rede corporativa
vai ter proxy, né?
Um proxy onde todo mundo
navega sobre o mesmo IP.
Então, ah, Luiz,
eu tenho alguns clientes aqui
que trabalham internamente, né?
E eles têm que usar
o modo quiosque,
porque, teoricamente,
ele é o mesmo dispositivo
para todo mundo, né?
O mesmo IP para todo mundo.
Então, assim,
é um caso muito difícil
de usar, tá, gente?
Mas entenda que o Malte
que tem, né?
Essa questão aí.
É só quando você
for preencher os dados
no mesmo aparelho.
Vai todo mundo
usar o mesmo PC,
o mesmo notebook,
o mesmo celular.
Só nesse caso,
você vem aqui
e marca o quiosque.
Agora, se não for esse caso,
você vai perder uma...
O que você vai perder
aí é o seguinte.
A hora que a pessoa
preencheu um formulário,
uma landing page,
sem ser no evento,
assim, na casa dela mesmo lá,
o Malte já começa
a traquear a pessoa,
já começa a monitorar a pessoa.
Então, se você vier aqui
e marca como sim,
a hora que a pessoa
preencheu o formulário
e for lá para a página
de obrigado,
o Malte não identificou ela ainda.
Ele não está sabendo
o que é a Rose
que está navegando ali,
porque ele não monitorou
o dispositivo dela.
Então,
caso você for usar
num ambiente
desses controlados,
onde você vai ter
todo mundo usando
o mesmo aparelho,
marca como quiosque.
Mas como é um caso
muito específico,
geralmente você põe
como não
o quiosque,
porque eu quero
que todo mundo
que preenche aquele formulário
ali seja identificado
e já comece a rastrear já.
A camerazinha já liga,
Rosa.
O Big Brother
já fica ali olhando
já, assim, sabe?
Você preencheu e...
É nessa hora aí, pessoal,
que o Malte
que sabe
que aquele anônimo
é um...
Vamos supor assim,
a Rose entrou
no meu site hoje,
navegou hoje,
navegou amanhã.
Na sexta-feira,
a Rose vai lá
e converte, né?
Ela preenche lá
um fórmula de webinar.
É nessa hora aqui
que o Malte
que vai associar
essa navegação anterior
com ela
com esse envio
de formulário, né?
Então, assim,
é importante
marcar como não aqui, tá?
Quando você for montar
um fórmula normal, né?
Mas entenda
que o Malte
tem a opção aqui, tá?
Nem todo sistema
tem isso, pessoal.
Nem todo sistema
dá pra você poder usar
num evento, por exemplo.
Deixar alguém lá
colhendo informações, né?
Aqui na minha cidade
o modo quiosque
é o papelzinho
que você põe na urna.
contei pra vocês, né?
Você tá andando na cidade
assim, então alguém
com uma prancheta.
O senhor tá interessado
no curso de inglês?
Tô.
Ela preenche lá
e põe na urna, entendeu?
Esse é o modo quiosque
aqui em Pindamanhangaba.
Aqui também.
Aí também?
Você tá andando assim, né?
Luiz, só uma dúvida
um pouco anterior, Luiz.
A forma manual
do formulário
não se aplica
nesse caso, né?
Eu usava
o modo manual
porque eu não sabia
colocar lá
no elemento.
Mas pelo que você
tá dizendo
não se deve usar
o manual, né?
É bom não usar ele.
Pra web moderna,
assim,
é bom não usar ele,
entendeu?
Até acho que o Malte
tinha...
É que assim,
é que tem gente
que quer usar mesmo
pra poder customizar
o formulário.
Então o Malte
dá essa opção,
mas eu acho que
o padrão, assim,
tem que ser o manual.
Ou o automático,
desculpa.
O automático
tem que ser o padrão,
entendeu?
O manual é só mesmo
pra quem quer
customizar muito mais
a fundo ali
o formulário.
Tá, entendi.
Pessoal, e aqui, ó,
uma outra opção
que o Malte tem
é o estilo
de renderização, né?
Então aqui, ó,
eu posso
escolher um tema,
mas mesmo se eu não
escolher um tema,
o Malte vai jogar
um CSS mínimo
ali pra mim, né?
Eu acho que esse
formulário aqui tem.
Deixa eu ver
como é que é o preview dele.
Newsletter.
Ele vai ficar
com essa carinha aqui, ó.
Olha lá.
Parece que acabou
de acordar.
Não parece
o formulário assim, ó.
Um letrão,
um botão branco,
não tem nada assim nele.
Esse aqui é o padrãozão
que o Malte faz.
Então,
mas eu posso vir aqui,
por exemplo,
editar ele
e escolher um tema,
vamos supor,
o tema,
deixa eu pegar aqui
o Oxygen,
que é um tema
que já é padrão
do Malte.
Olha lá,
ele já formatou um pouquinho,
ficou um pouco mais cinzinha,
o botão ficou mais espaçado.
Então, sim,
essa que é a questão do tema, né?
Você vai ter que ter
algum desenvolvedor
pra montar pra você
esse tema,
mas o legal
de você ter um tema próprio
é que todos os formulários
ficariam com a mesma aparência.
Olha lá,
esse caso aqui,
por exemplo,
ele já mudou até a cor
do fundo do formulário aqui, né?
Então,
é essa questão aqui, né?
O Malte que
te dá alguns aqui,
né?
E eu particularmente
não uso nenhum,
mas tem quem goste, né?
De colocar esses
componentes aqui, né?
Tem alguns
que nem aparece
o que fez, né?
Parece que não tem
nada aplicado nele.
Eu achei isso,
parece que você muda,
fica feio, igual.
É só um detalhezinho
que muda, né?
Ah, esse mudou,
esse mudou.
Olha lá,
esse aqui que é o...
Qual que eu peguei aqui,
ó?
Peguei o Neopólita,
esse mudou.
Aí, Rose,
achamos um que mudou,
tá vendo aqui, ó?
Então,
mas como que faz
pra...
Você falou
pra ter o próprio
no site?
Tem que ter um
plugin,
alguma coisa?
Ah,
esse ficou verde também.
Esse ficou verdinho, ó.
Então,
pra montar o seu,
Rose,
você tem que montar
um tema pro Maltic.
Você vem aqui
nos temas.
Aqui, ó.
A maneira mais fácil
de fazer, né?
Então,
imagina esse aqui
que eu peguei,
o Neopólita, né?
Cadê ele aqui, ó?
Eu venho aqui
e ponho aqui, ó,
download,
tá vendo aqui?
Eu vou baixar
esse tema Neopólita.
Ele é um arquivo zip aqui, ó.
Eu vou...
Deixa eu abrir ele.
Deixa eu mostrar
pra vocês aqui, ó.
Olha lá,
esse arquivo zip, ó,
ele tem
essas pastinhas aqui, né?
Eu tenho a pastinha
CSS aqui, ó.
Eu tenho
Neopólita.css.
Tudo que eu fizer
aqui dentro
desse arquivo
Neopólita.css,
não tem nenhum editor aqui?
Tem aqui, ó.
Tudo que eu fizer
aqui nesse arquivo CSS,
é...
Eu vou
formatar as coisas.
Então,
formato imagens,
formato links,
olha lá,
formato tabela,
formato uma série
de coisas aqui, ó.
Então,
é aqui que eu montaria
o tema
usando CSS.
Por isso que,
então,
tem que ter um programador
pra poder fazer isso
pra você, entendeu?
Aí você vem aqui
nesse arquivinho aqui, ó,
que é o arquivo
config,
e dá um outro nome
pra ele.
Então,
seria, por exemplo,
assim, ó,
tema rose,
por exemplo.
A hora que subir lá
o tema rose,
vai aparecer no mouse
lá na listinha
de temas pra você
o tema rose.
Então,
é um pouco mais complicado
de montar,
assim,
um tema com mouse, né?
Você tem que ter um programador
pra poder montar.
É um negócio
que não é caro,
um programador
pra poder fazer isso
não é caro também,
em uma hora,
no máximo,
duas ele monta
e você usa aí
até não querer mais, né?
Assim, ó,
nesse caso.
Não,
mas não pega
o tema
do WordPress.
Isso,
aí, assim,
o seu tema
ele tem que ser,
ele tem que forçar
as tags, né?
Então,
aqui, por exemplo,
isso aqui no fim das contas
é um botão
e um input.
Os bons temas,
eles vão formatar
todos os botões
e todos os inputs
com a mesma carinha.
Então,
se você usa um tema legal,
geralmente o dev
lá que montou o tema,
ele vai formatar
também os inputs.
Então,
a hora que você colocar
o formulário do Maltic ali,
o próprio tema
vai formatar ele
com uma base, né?
os inputs
do mesmo jeito,
os botões
com a mesma cor
do restante
dos botões do site,
entendeu?
Então, assim,
é que hoje também
a gente vive
uma época que o pessoal
é,
os caras que desenvolvem
temas são preguiçosos
também, né?
Então,
nem todos também
vão montar
para você isso aí.
Mas é o ideal.
Quem pega aqueles temas,
compra lá no ThemeForest,
os temas lá,
geralmente eles formatam
para você.
Então,
a hora que você colocar
um formulário,
o próprio site
já te formata,
entendeu?
Automaticamente.
Esse é o ideal, né?
Mas você pode vir aqui
e customizar ainda mais,
né?
E ir além,
um pouquinho além aí
e falar assim,
ah, não,
eu quero usar aqui um verde,
mas esse não é o verde
da minha empresa,
eu vou usar um outro verde aqui.
Eu quero que esse botão,
ele fique 100%,
que ele vai até o final,
ele seja laranja,
bem grande.
então todos os formulários
do Automatic
vão ficar assim, né?
Caso você monte um tema,
entendeu?
E aí fica mais prático, né?
Entendi.
Porque eu ouvi falar
que tinha um plugin
que fazia isso também,
do Elementor
com o Automatic,
não sei.
Tem um plugin,
Rosi,
que eu montei
há uns anos atrás,
que chama
Automatic Form Designer.
Só que esse plugin,
eu tenho que dar um tapa nele,
porque nessa Elementor nova,
ele não está rodando.
Mas eu tenho um plugin
que eu montei
que você visualmente edita ele,
um formulário,
pelo Elementor,
entendeu?
Para formatar botão,
campo.
Mas eu estou devendo mesmo
de dar um carinho a mais
para ele,
uma atenção para ele,
para poder mexer
com isso daí, sabe?
Mas assim,
aí ajuda.
Luiz,
eu comprei esse plugin,
eu tenho ele aqui,
mas eu usava mais ele
com o manual.
Com o manual.
Aí ele está travando realmente,
nessa última versão
ele trava total.
Eu estou dando,
porque o Elementor mudou
o modo como roda plugin,
mudou praticamente totalmente
como é que é o roda plugin ali.
Então,
só a questão de eu ver
como é que eu vou inserir ele,
mas a versão nova dele,
a última versão
que eu mexi nele,
o Pepe,
ele já era por API.
Então,
eu já listava os seus formulários
e injetava o formulário
por API,
entendeu?
Injetava pelo automático daí.
Eu não recebi
essa atualização não.
A minha é aquela
bem mais antiga.
É porque nele ali,
é questão da gente montar ali.
Eu vou montar uma paginazinha,
eu só ponho no Universidade de Malti
também ele,
para quem for aluno baixar.
Eu vou montar uma área
de downloads no sistema
para a gente poder colocar
o workflow de N to N
e também colocar
outras coisas,
outros plugins
que eu posso colocar ali.
Aí eu coloco ele também lá,
mas eu vou dar
uma arrumadinha nele
para poder funcionar
nessas versões
mais novas do Elementor.
Mas essa questão do visual
é assim que o Malti faz.
Se o seu tema não faz,
você vai ter que fazer
por algum modo aí,
entendeu?
Depois eu ponho para vocês
lá no meu link
do GitHub
com esses formulários aí.
Pessoal,
alguém tem alguma pergunta
aqui em relação a essa,
até agora,
em relação aos formulários?
Tudo tranquilo?
Então, a gente encerra
essa aula aqui.
Na próxima aula,
aqui há 5, 10 minutinhos,
a gente continua
com o formulário aqui
para mostrar os campos
e as ações.
Beleza?
Beleza.
Um abraço,
vamos tomar um cafezinho,
dar um pulo no banheiro
e a gente já volta.
Tchau, tchau.
Tchau.
