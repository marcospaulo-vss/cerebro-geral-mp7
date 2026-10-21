---
tipo: transcricao-aula
curso: Formação - Promova Web
especialista: Luiz Eduardo Oliveira Fonseca (Promovaweb)
modulo: "05. Automação de Marketing"
submodulo: "1.02 - Gestão de Contatos no Mautic"
tag: "#F413"
message_id: 415
tamanho_mb: 224.67
atualizado: 2026-10-19
---

# #F413 08. Tudo sobre Campos personalizados

- **Curso:** [[cursos/formacao-promova-web/CURSO|Formação - Promova Web (Luiz Eduardo Fonseca)]]
- **Módulo:** `05. Automação de Marketing` | **Submódulo:** `1.02 - Gestão de Contatos no Mautic`
- **Tamanho do Arquivo Original:** `224.67 MB`
- **Cérebro de Referência:** [[cerebros_referencias/Luiz_Eduardo_Promovaweb/PERFIL_E_FRAMEWORKS|Dossiê Promovaweb]]
- **Voltar ao Índice:** [[cursos/formacao-promova-web/00_INDICE_FORMACAO_PROMOVA_WEB|Índice de Aulas]]

---

## ⏱️ Transcrição Detalhada com Carimbos de Tempo

[00:00 - 00:08] Então vocês fiquem à vontade para perguntar, para poder comentar, hoje a gente vai continuar falando aqui dos contatos.
[00:09 - 00:23] Ontem a gente passou na aula aqui, uma visão geral aqui dos contatos, dos campos personalizados, hoje eu vou dar mais um review para vocês aí sobre os tipos de dados, principalmente sobre alguns tipos de campo que tem aqui.
[00:24 - 00:36] A gente viu que é possível você criar um contato no Mautic e você poder não só utilizar os campos que o Mautic tem por padrão ali, mas você vir aqui e criar o seu próprio campo.
[00:37 - 00:46] Vai depender da aplicação, cada cliente seu vai ter um campo diferente, mas assim, vai acontecer de você ter que vir aqui e criar um campo.
[00:46 - 00:54] Ontem eu expliquei também na aula essas opções aqui, hoje eu vou passar um pouquinho a mais com vocês aqui sobre cada um desses campos aqui.
[00:54 - 00:58] Pessoal, se tiver dúvida, pode perguntar, porque isso aqui é importantíssimo, viu?
[00:58 - 01:01] Assim, é que nem eu falei para vocês, né?
[01:01 - 01:05] Muito Mautic dá certo, dá errado por causa do tipo de dado que você escolhe.
[01:05 - 01:08] Eu falei com vocês ontem do tipo data, né?
[01:08 - 01:12] O Mautic tem um tipo de campo que fica do tipo data, para armazenar data.
[01:13 - 01:19] É importante notar, pessoal, que geralmente você vai atualizar esse campo aqui pela API.
[01:19 - 01:26] Então você vai lá no N2N, vai usar o nodezinho lá do Mautic, vai informar um campo e vai especificar uma data ali.
[01:27 - 01:31] O que é importante é que nós brasileiros usamos a data num formato que é com barra, né?
[01:31 - 01:33] Então é dia, mês e ano separado por barra.
[01:34 - 01:38] O Mautic, ele obriga você a utilizar o formato americano.
[01:39 - 01:42] Então é ano, mês e dia separado por um traço.
[01:43 - 01:52] Então é muito importante que vocês, antes de salvar a informação no Mautic, façam essa modificação, essa conversão de data, né?
[01:52 - 01:53] Pelo N2N dá para fazer isso.
[01:54 - 01:59] Eu acho que no curso do N2N a gente mostrou como é que faz essa conversão também, né?
[01:59 - 02:01] E assim, é importante, sabe por quê?
[02:01 - 02:05] Porque o Mautic vai deixar você salvar a data no formato brasileiro.
[02:06 - 02:11] E na hora que o Mautic for salvar a informação, o banco de dados não vai aceitar.
[02:11 - 02:14] Ele vai colocar essa data como 000000.
[02:15 - 02:16] O que acontece?
[02:16 - 02:19] Você não consegue editar um contato.
[02:19 - 02:23] Se algum campo do tipo data estiver como 0000.
[02:24 - 02:27] Então é um problema que vai gerando problema, que vai gerando problema.
[02:28 - 02:31] Então assim, o Mautic deveria filtrar isso.
[02:32 - 02:36] Ele não faz esse trabalho de casa aí de fazer esse filtro, infelizmente, né?
[02:36 - 02:39] Mas a gente tem que conhecer esse problema dele.
[02:39 - 02:40] É um problema eterno.
[02:40 - 02:41] Desde o primeiro Mautic tem isso daí.
[02:42 - 02:45] E não vejo também uma correção tão logo, né?
[02:46 - 02:50] Mas sempre que for salvar um campo data, coloque no formato americano.
[02:51 - 02:54] Se colocar no nosso, vai desencadear um problema aí.
[02:54 - 02:59] Ele vai aceitar, mas futuramente você vai...
[03:00 - 03:02] Um problema assim, um contato...
[03:02 - 03:04] Ele não vai atualizar o contato.
[03:04 - 03:07] Ele não vai registrar lá uma informação no contato.
[03:07 - 03:07] Ele vai dar um erro.
[03:08 - 03:11] Você vai abrir o contato pela interface, ele não vai abrir também.
[03:12 - 03:13] Ele vai dar com aquele robôzinho.
[03:13 - 03:14] Uh, quebrei!
[03:15 - 03:17] Geralmente, quando acontece isso daí, você vai olhar lá.
[03:17 - 03:19] É campo data que o cara colocou num outro formato, entendeu?
[03:25 - 03:29] Então assim, é importante, tá, gente?
[03:29 - 03:33] A gente ter essa noção aí, tá?
[03:35 - 03:36] Desse tipo de data.
[03:36 - 03:38] Alguém tem alguma pergunta em relação aqui à data?
[03:42 - 03:43] Tá tudo certo?
[03:45 - 03:46] Ó, vou continuar, hein?
[03:48 - 03:51] Então, fica atento aí quando for salvar uma data no Maltic.
[03:51 - 03:53] Eu falei também do campo data e hora.
[03:54 - 03:55] Mesma coisa, né?
[03:55 - 03:57] Você vai ter que salvar a data e hora.
[03:57 - 04:00] A data no formato americano, a hora é um formato só que tem.
[04:01 - 04:02] Então assim, mesma coisa.
[04:02 - 04:06] Você vai ter que converter essa data do português, do nosso formato brasileiro,
[04:07 - 04:09] pro formato americano antes de vir aqui salvar.
[04:10 - 04:13] Senão, de novo, vai dar esse bug que eu falei pra vocês.
[04:13 - 04:18] Ele vai aceitar a informação errada mesmo, mas vai gerar um problema depois pra você, tá?
[04:18 - 04:19] Então aí, fica muito atento, tá, gente?
[04:19 - 04:21] Isso aqui quebra muito o Maltic, viu?
[04:21 - 04:23] É assim, que nem o Thiago perguntou, né?
[04:23 - 04:24] Como é que eu descubro, né?
[04:26 - 04:30] A melhor maneira de você descobrir que tem um contato que tá com um tipo de informação
[04:30 - 04:37] errada, geralmente é data, é quando você vai abrir o contato e o Maltic não abre o contato.
[04:37 - 04:41] Ou ele não faz nada, ou ele fica aquele Maltibot, né?
[04:41 - 04:43] Aquele robozinho roxinho na tela.
[04:43 - 04:46] Assim, a primeira coisa, a primeira atitude que eu tenho é
[04:46 - 04:51] vou revisar os campos do tipo data, né?
[04:52 - 04:53] Pra ver se estão assim mesmo, né?
[04:54 - 04:55] Então é muito importante, tá, gente?
[04:55 - 04:57] Você vai evitar muito problema, né?
[04:58 - 05:00] Acredito eu, com o próximo release aí,
[05:01 - 05:05] algum dia eles corrigem isso e dão um erro antes de entrar no Maltic, né?
[05:05 - 05:08] Eu prefiro que ele não deixe eu colocar contato com informação errada
[05:08 - 05:12] do que ele deixar eu colocar com informação errada e quebrar um monte de coisa depois, né?
[05:13 - 05:15] É questão de visão da ferramenta mesmo, assim, né?
[05:15 - 05:16] Hoje ele deixa entrar.
[05:17 - 05:19] Mas tem que ficar muito atento aí, tá, gente?
[05:19 - 05:20] Porque isso aqui é uma coisa muito importante.
[05:22 - 05:22] Alguém tem alguma dúvida?
[05:25 - 05:25] Pode perguntar aí.
[05:25 - 05:31] O outro campo que eu comentei ontem é esse cara aqui, né?
[05:31 - 05:32] Que é o campo número.
[05:32 - 05:33] Os outros campos, né?
[05:33 - 05:36] Eu comentei ontem que são campos muito específicos, né?
[05:36 - 05:39] E dificilmente a gente acaba usando eles, né?
[05:39 - 05:42] Campo do lock-up, campo de fuso horário, né?
[05:43 - 05:47] Tem ali, tem ali, mas não são campos aplicáveis no dia a dia aí, né?
[05:48 - 05:50] Esse campo número aqui é, né?
[05:50 - 05:52] Porque eu tenho dois tipos de número.
[05:54 - 05:56] Então, assim, eu posso ter um número inteiro.
[05:57 - 05:59] O número inteiro, ele tem precisão zero.
[06:00 - 06:01] Ou seja, ele não tem vírgula.
[06:01 - 06:02] Ele é um, é dois, é três.
[06:03 - 06:04] Não é um vírgula alguma coisa.
[06:05 - 06:09] Ah, Luiz, eu quero gravar um valor monetário.
[06:10 - 06:11] Eu quero gravar ali um dinheiro.
[06:12 - 06:15] Então, você pode colocar dois campos de precisão, né?
[06:15 - 06:16] Que a nossa moeda vai até, né?
[06:17 - 06:18] Dois campos de precisão.
[06:18 - 06:25] Então, e você ainda pode colocar para arredondar para baixo ou para cima, né?
[06:25 - 06:30] Quando tiver a precisão aqui, gente, o arredondamento vai ser praticamente perceptível.
[06:30 - 06:37] Mas imagina que, se você colocar aqui, por exemplo, arredondar para cima aqui, né?
[06:37 - 06:39] Para baixo, meio para baixo, meio para cima.
[06:40 - 06:44] Um vírgula sete, ele converte para dois.
[06:45 - 06:49] Um vírgula três, ele converte para um, né?
[06:50 - 06:52] Se for precisão zero aqui, ó.
[06:53 - 06:59] Agora, caso você coloque precisão, ele vai fazer esse arredondamento no último número, né?
[06:59 - 07:00] Então, imagina que...
[07:00 - 07:01] Sabe gasolina?
[07:01 - 07:05] Você vai no posto e fala assim, gasolina que custa seis e setecentos e noventa e nove, né?
[07:05 - 07:07] Assim, que é para não pôr oito.
[07:07 - 07:08] Né, Langston?
[07:09 - 07:13] Quando eu colocar que é seis e oitenta, eles colocam seis e setecentos e noventa e nove.
[07:14 - 07:14] Por quê?
[07:14 - 07:17] Porque na hora de arredondar ali, vai para oito, entendeu?
[07:18 - 07:20] Então, é uma questão de saber salvar, tá, gente?
[07:20 - 07:24] Se for salvar um número normal, um número inteiro, precisão zero...
[07:25 - 07:28] Ah, Luiz, é um número que tem uma fração aqui, um valor monetário.
[07:28 - 07:30] Você pode pôr aqui até oito, né?
[07:30 - 07:31] A precisão desse campo.
[07:31 - 07:33] Pode passar um campo bem preciso mesmo ali, tá?
[07:34 - 07:44] E entender que caso você for utilizar aquele número inteiro, você pode falar para o malte que sempre ir para cima ou sempre ir para baixo, ou metade para cima, metade para baixo.
[07:45 - 07:48] Fica aí o seu critério de como que você quer arredondar.
[07:48 - 07:51] Ah, Luiz, o valor que eu vou salvar aqui, ó, é 2.7.
[07:52 - 07:54] Então, vai para três.
[07:54 - 07:55] Ah, é 2.1.
[07:55 - 07:57] Então, ele fica para dois, né?
[07:57 - 07:58] Então, fica aí o seu critério.
[07:59 - 08:07] Pegar, pessoal, essa questão aqui do tipo de dado, dependendo do valor que você vai fazer, ele vai arredondar, né?
[08:07 - 08:09] E você pode ainda pôr uma precisão aqui.
[08:10 - 08:13] Campo monetário são sempre dois dígitos, né?
[08:14 - 08:17] Com exceção do posto de gasolina, que eu vou usar três dígitos.
[08:17 - 08:18] Vai enganar a gente.
[08:21 - 08:26] Pessoal, outro tipo de campo importantíssimo que tem no malte que é esse campo seleciona.
[08:27 - 08:28] A gente conversou ontem, né?
[08:28 - 08:29] A Rosa estava aqui na aula ontem.
[08:30 - 08:35] E vai montar um formulário aí e você quer dar opções para a pessoa poder preencher.
[08:35 - 08:37] A ideia é justamente essa, né?
[08:37 - 08:41] É você dar a possibilidade da pessoa poder ir ali e preencher.
[08:42 - 08:44] E você obter informações dela.
[08:44 - 08:45] Então, imagina lá o custódio.
[08:45 - 08:47] O custódio vai perguntar assim, ó.
[08:47 - 08:50] Qual é a sua experiência com automação de marketing?
[08:51 - 08:53] O cara pode escolher, né?
[08:53 - 08:54] Não tenho nenhuma.
[08:55 - 08:56] Eu já sou um ninja.
[08:56 - 08:57] Eu estou começando agora.
[08:58 - 09:00] Já trabalho na área há algum tempo.
[09:01 - 09:02] Ele vai ter que escolher uma, né?
[09:03 - 09:07] E o malte que permite que você padronize essas opções aí.
[09:08 - 09:13] Então, você pode vir aqui, por exemplo, no campo selecione e escolher alguns tipos de dados aqui, ó.
[09:14 - 09:19] O malte que vai mostrar uma legenda, ou seja, o que nós vamos visualizar.
[09:19 - 09:23] E o valor, que é o que ele vai realmente salvar no banco de dados.
[09:24 - 09:30] Então, por exemplo, no legenda, geralmente eu vou colocar espaço, acento, né?
[09:31 - 09:33] Então, por exemplo, só, já sei.
[09:33 - 09:37] Então, eu tenho aqui um acento no A e eu tenho um espaço.
[09:38 - 09:43] Agora, aqui no valor, eu posso colocar de preferência, tá, gente?
[09:44 - 09:46] Sem espaço, sem acento.
[09:46 - 09:48] Só mesmo letras e números.
[09:48 - 09:50] Sem acento, sem nenhum tipo de espaço.
[09:51 - 09:52] Evita colocar ponto.
[09:53 - 09:54] Pode pôr um tracinho, né?
[09:54 - 09:58] Você poderia vir aqui e colocar um já, traço sei também, que beleza.
[09:59 - 10:01] É igual o pseudônimo ali, né?
[10:02 - 10:02] Isso.
[10:04 - 10:05] Mesmo padrãozinho do pseudônimo aqui.
[10:06 - 10:07] Então, assim, por quê?
[10:07 - 10:11] É só por questão de você organizar bem a informação lá no seu banco de dados, né?
[10:12 - 10:14] Então, poderia colocar já a ceia aqui com acento?
[10:15 - 10:16] Pode, não tem problema.
[10:16 - 10:20] Mas, de preferência, vamos seguir aí uma boa prática
[10:20 - 10:23] de quando for salvar no banco de dados essas informações,
[10:23 - 10:25] você salva sem esse espaço aqui.
[10:25 - 10:28] Então, na interface do mount, que vai ficar assim,
[10:29 - 10:32] lá no formulário, para a pessoa poder ver, vai ficar assim,
[10:33 - 10:35] mas internamente, lá dentro do mount, vai ficar assim.
[10:36 - 10:37] Então, é uma boa prática.
[10:38 - 10:41] E aí, pessoal, tem duas coisas importantes aqui, né?
[10:41 - 10:42] Nesse tipo de campo aqui.
[10:44 - 10:47] Pela API, eu posso preencher esse campo também.
[10:47 - 10:50] Então, quem usa lá o N2N, o Zap, o Make,
[10:50 - 10:53] vai perfeitamente poder vir aqui e escolher lá a opção já sei
[10:53 - 10:55] para esse campo...
[10:55 - 10:58] É, conhecimento, por exemplo.
[10:59 - 11:01] O porém, o porém que temos aí,
[11:02 - 11:04] é que se você criar aqui cinco itens,
[11:04 - 11:06] vamos supor, já sei, não sei.
[11:08 - 11:09] Tem aquela velha história, né?
[11:09 - 11:10] Da programação, né?
[11:11 - 11:14] Quando eu fiz isso aqui, só eu e Deus sabíamos, né?
[11:14 - 11:15] Hoje, só Deus sabe.
[11:16 - 11:19] Então, assim, tem esses dois valores aqui, ó.
[11:19 - 11:23] Eu venho pela API e coloca um Jamais.
[11:24 - 11:26] Eu não tenho listado aqui o Jamais.
[11:27 - 11:28] Então, o Maltic não vai aceitar.
[11:28 - 11:29] Ele vai dar um erro.
[11:29 - 11:33] Vai falar, opa, você está informando um valor para esse campo
[11:33 - 11:36] que não está na lista de valores aceitos.
[11:36 - 11:40] Então, o Maltic não deixa você bagunçar o seu próprio banco de dados, né?
[11:40 - 11:43] Por mais que você tente fazer isso pela API.
[11:44 - 11:46] Então, é importante notar que isso aqui,
[11:47 - 11:53] ele não deixa você colocar ali, tá?
[11:53 - 11:57] Então, é bom a gente ficar atento com essa informação aqui.
[11:57 - 12:00] E isso aqui é ótimo para você poder organizar mesmo, né?
[12:00 - 12:02] Na hora que você for montar um segmento,
[12:02 - 12:04] ele já vai listar esses valores para você.
[12:05 - 12:07] Então, assim, tem muito benefício, tá, gente?
[12:07 - 12:08] De usar esse daqui.
[12:09 - 12:11] Você pode vir até aqui, ó, e escolher um valor padrão.
[12:12 - 12:13] Isso aqui no Maltic é fantástico, né?
[12:13 - 12:15] De ele deixar um valor padrão.
[12:15 - 12:17] Então, na hora que eu criar esse campo aqui,
[12:18 - 12:20] todo mundo vai ter o valor já sei, por exemplo, né?
[12:21 - 12:23] Então, ah, não, Luiz, eu quero que fique em branco.
[12:23 - 12:23] Então, beleza.
[12:23 - 12:25] Então, se a pessoa não responder, eu estou em branco.
[12:26 - 12:28] E aí, pessoal, eu tenho outro tipo de campo aqui, ó,
[12:28 - 12:31] que é o mesmo tipinho, que é o selecionar múltiplo.
[12:31 - 12:33] Mesma coisa, ó, vou pôr um valor aqui nele.
[12:34 - 12:35] Por exemplo, se eu não sei.
[12:38 - 12:40] Não sei.
[12:42 - 12:43] Só que qual a diferença dele?
[12:43 - 12:47] O selecionar, eu só posso escolher um valor por vez.
[12:47 - 12:50] Então, eu posso salvar só uma informação no contato.
[12:51 - 12:54] Nesse cara aqui, eu posso escolher mais de uma.
[12:54 - 12:54] Eu posso escolher vários.
[12:56 - 13:01] Então, dependendo do tipo de informação que você quer salvar no Maltic,
[13:01 - 13:03] esse campo aqui, ele é bem interessante.
[13:03 - 13:06] Esse tipo de dado aqui, eu sou fã dele, assim, ó.
[13:06 - 13:09] O Maltic implementou perfeitamente essa questão aí.
[13:10 - 13:13] Então, assim, imagina, por exemplo, que eu vou montar uma landing page
[13:13 - 13:14] para um webinar.
[13:14 - 13:18] E nesse webinar, eu vou falar sobre Maltic, Elementor, N2N,
[13:18 - 13:20] Metabase e sei lá o que mais.
[13:20 - 13:24] Então, eu posso montar um formulário, nome, e-mail, telefone,
[13:25 - 13:25] e posso colocar assim, ó.
[13:26 - 13:28] No que você tem mais interesse?
[13:28 - 13:29] E a pessoa pode escolher.
[13:30 - 13:32] Ah, eu tenho interesse em Maltic e N2N.
[13:32 - 13:34] Ela pode escolher os dois, né?
[13:34 - 13:36] Se fosse o campo só selecione,
[13:37 - 13:39] ela só ia poder escolher um deles, né?
[13:39 - 13:41] Nesse caso, ela pode escolher quantos ela quiser.
[13:41 - 13:43] Isso aqui é bom, porque na hora que eu for segmentar,
[13:44 - 13:47] eu posso segmentar múltiplas opções das pessoas.
[13:47 - 13:49] Eu quero todo mundo que escolher o Maltic e N2N, né?
[13:50 - 13:52] Então, assim, o Maltic implementou muito bem implementado
[13:52 - 13:53] essa questão aqui.
[13:55 - 13:58] Alguém tem alguma dúvida, algum comentário sobre esse campo aqui?
[14:00 - 14:04] Essas opções do campo selecionar, selecionar múltiplo?
[14:05 - 14:06] Esse campo aqui é importante, tá, gente?
[14:07 - 14:08] Até o momento, nenhuma dúvida.
[14:09 - 14:09] Show de bola.
[14:10 - 14:11] Estou ficando com medo, hein?
[14:12 - 14:12] Estou assustado.
[14:13 - 14:14] Vocês estão...
[14:14 - 14:20] É porque, por exemplo, o formulário normal, por exemplo, do...
[14:20 - 14:22] No Google, você tem essa opção, né?
[14:22 - 14:23] Essas outras coisas.
[14:23 - 14:24] Então, já é meio que um padrão.
[14:25 - 14:26] Só tomar cuidado, né?
[14:27 - 14:28] Experto, né?
[14:29 - 14:32] Outro tipo de dado que o Maltic tem aqui é o telefone, né?
[14:34 - 14:37] Internamente, o Maltic vai salvar o campo como texto.
[14:38 - 14:44] Só que quando você usar um campo do tipo telefone aqui no Maltic, ele vai aplicar uma validação
[14:44 - 14:47] no formulário de telefone mesmo.
[14:47 - 14:51] Então, se a pessoa digitar o número errado, ele não aceita, né?
[14:52 - 14:53] Só que o que acontece, pessoal, é...
[14:53 - 14:58] Tem muita gente que tem uma discussão grande em torno disso daí, né?
[14:58 - 15:00] Será que eu aceito...
[15:00 - 15:07] Eu deixo a pessoa digitar o telefone lá, o telefone dela, e o Maltic vai lhe dar, né?
[15:07 - 15:12] E ela é livre para escrever, e eu vou deixar ela escrever errado, e aí eu vou falar para
[15:12 - 15:18] ela que está errado, ou eu vou usar um campo texto normal e eu vou aplicar uma máscara, né?
[15:18 - 15:23] Então, conforme ela for digitando, não deixe ela pôr letra, não deixe ela pôr alguma
[15:23 - 15:24] informação que não possa.
[15:25 - 15:31] Eu prefiro salvar o telefone como texto normal e aplicar uma data, né?
[15:31 - 15:35] Aplicar uma máscara, desculpa, no campo, né?
[15:35 - 15:38] Então, assim, é uma questão...
[15:38 - 15:44] Se você pôr como telefone o Maltic vai validar, se você colocar como texto, você
[15:44 - 15:44] tem que validar.
[15:44 - 15:49] Então, você que decide aí é a melhor alternativa.
[15:49 - 15:52] Lembrando que a validação do Maltic vai ser essa.
[15:52 - 15:57] Ele vai deixar a pessoa pôr qualquer coisa nesse campo aí, e depois ele fala que está
[15:57 - 15:58] errado.
[15:59 - 16:06] Muita gente, por questões de usabilidade e tudo, até de acessibilidade também, prefere
[16:06 - 16:09] ajudar a pessoa a digitar, né?
[16:10 - 16:12] Então, assim, fica a seu critério, tá?
[16:12 - 16:15] Assim, lembrando que o Maltic faz, dá esse quebra galho pra gente aqui, né?
[16:15 - 16:18] Deve criar um campinho que ele já vai validar pra você.
[16:19 - 16:20] E aí fica a seu critério.
[16:20 - 16:21] Luiz, eu queria pôr máscara.
[16:21 - 16:22] Então, beleza, melhor.
[16:22 - 16:23] Eu sou fã de máscara.
[16:24 - 16:26] Ah, eu vou pôr meu CPF com máscara.
[16:26 - 16:28] Todo mundo que já digitou o CPF em algum lugar.
[16:28 - 16:31] Quando você digita, não sabe se você põe um ponto, se você não põe um ponto.
[16:31 - 16:32] Não é assim?
[16:32 - 16:33] Você fica meio perdido, né?
[16:33 - 16:37] Então, quando tem a máscara ali, conforme você vai digitando, ele já vai ajustando
[16:37 - 16:40] o valor na tela pra você, é muito mais prático, né?
[16:40 - 16:43] Então, é uma questão aí de...
[16:43 - 16:44] Acho que eu tô lendo muito aquele livro ali.
[16:45 - 16:47] Tô ficando meio neurótico essas coisas aí.
[16:48 - 16:50] Mas é uma questão pra se pensar, tá, gente?
[16:51 - 16:54] Aqui, ó, temos o campo texto, né?
[16:54 - 16:56] Então, esse campo texto, até comentei ontem, né?
[16:57 - 17:00] É um texto livre pra pessoa digitar.
[17:00 - 17:03] Aqui você vai pedir qualquer informação pra ela poder ir lá e digitar.
[17:03 - 17:08] Lembrando, pessoal, que tem um limite de 255 caracteres.
[17:09 - 17:11] Então, não pode ser um textão, né?
[17:12 - 17:14] O mouse que não vai aceitar, vai dar erro na hora de enviar esse formulário.
[17:15 - 17:18] Mas, Luiz, eu quero pôr um campo comentário.
[17:18 - 17:19] Não é texto.
[17:19 - 17:20] É esse cara aqui, ó.
[17:20 - 17:21] A área de texto.
[17:22 - 17:25] O área de texto, ele é um campo que não tem limite.
[17:25 - 17:28] Quer dizer, até tem, mas são gigas de limite dele.
[17:29 - 17:31] Então, ali o cara pode pôr um textão.
[17:31 - 17:32] Um campão tipo Facebook, sabe?
[17:33 - 17:34] Parágrafos e mais parágrafos.
[17:35 - 17:44] Então, assim, esse campo, a área de texto, permite que você armazene longos textos do Maltic.
[17:44 - 17:48] Esse campo aqui, pessoal, tem um truque muito bom que o pessoal faz com ele.
[17:49 - 17:50] O Maltic 4, né?
[17:50 - 17:53] Acho que o Maltic 3 colocou essa opção também aqui já.
[17:53 - 17:56] De você permitir HTML nesse campo.
[17:56 - 17:57] Então, o que acontece?
[17:57 - 18:07] Imagina que você quer deixar salvo no Maltic, salvo ali no contato, um snippetzinho, um textinho padrão, já formatado.
[18:08 - 18:11] Que você pode, por exemplo, incluir no e-mail.
[18:11 - 18:19] Então, eu criei um campo aqui, por exemplo, chamado, deixa eu pensar aqui, é CTA, Call to Action.
[18:20 - 18:25] E eu vim aqui, e quando eu for criar o contato, eu peguei lá o contato do custódio.
[18:26 - 18:30] Eu manualmente fui no custódio, editei o contato e colei lá o HTML.
[18:31 - 18:36] Então, toda vez que eu mandar um e-mail para o custódio, eu vou usar esse tokenzinho, né?
[18:36 - 18:38] Do custom field lá, do CTA no e-mail.
[18:39 - 18:44] E o Maltic, além de colocar ali o meu e-mail normal, vai colocar também sempre esse CTA aí.
[18:44 - 18:48] Vai injetar mais um HTML que é específico do custódio.
[18:50 - 18:51] Então, sim, é legal, tá, gente?
[18:51 - 18:57] Essa questão aqui de você poder utilizar o campo textuário, essa área de texto,
[18:57 - 19:04] para você poder salvar um HTML pronto ali dentro e você sempre utilizar esse HTML aí nas suas mensagens.
[19:05 - 19:08] Então, é um truque que se usa muito com esse campo aqui.
[19:10 - 19:14] Alguém tem alguma dúvida em relação ao campo textuário, testiário, ao campo texto?
[19:16 - 19:17] Fale agora, ou caso para sempre.
[19:19 - 19:20] Eu não ouvi isso até hoje.
[19:21 - 19:23] Posso continuar aqui?
[19:26 - 19:27] Pode continuar, Luiz.
[19:27 - 19:28] Não, então tá bom.
[19:30 - 19:35] Aí, pessoal, então sim, em relação aqui aos tipos de dados, estamos juntos, beleza.
[19:36 - 19:40] E aqui, mas eu tenho mais informações na hora de criar o campo aqui que eu tenho que ficar atento.
[19:41 - 19:45] Eu vim aqui, ó, eu posso criar um campo chamado Call to Action.
[19:46 - 19:49] E o Maltic tem esse cara aqui, ó, pseudônimo.
[19:50 - 19:51] O que é o pseudônimo?
[19:51 - 19:56] É o nome do campo que vai ficar salvo no banco de dados do Maltic.
[19:56 - 19:58] Lá, fisicamente, mesmo no banco de dados.
[19:59 - 20:05] Então, quando você apertar o botão salvar aqui, o Maltic, nada mais, nada menos, vai dar um alter table.
[20:05 - 20:10] Ele vai alterar a tabela de leads do Maltic, do banco de dados do Maltic, e vai criar esse campo lá.
[20:10 - 20:14] E o pseudônimo é o nome que vai dar pra esse campo.
[20:14 - 20:21] De novo, não pode ter espaço, não pode ter acento, não pode ter ponto, não pode ter traço.
[20:21 - 20:24] Só pode ter letras, números e underline.
[20:24 - 20:27] Evitar até número, né, pra esse campo aqui.
[20:27 - 20:34] Quando você deixa ele em branco, o Maltic vai pegar esse texto aqui, ó, ele vai criar automaticamente pra você o pseudônimo, né?
[20:34 - 20:41] Então, ele vai pegar esse Call to Action, ele vai pôr tudo em letra minúscula, ele vai pegar esse espaço aqui, ó, vai pôr um underline nele pra mim.
[20:41 - 20:45] Então, o Maltic já ajuda você, você não precisa necessariamente preencher aqui.
[20:45 - 20:49] Tem gente que gosta de vir aqui e preencher por questão de organização.
[20:49 - 20:55] Então, quer mostrar um texto no nome do campo, mas o nome interno lá quer dar um outro nome, né?
[20:56 - 20:57] Fica a seu critério.
[20:58 - 21:01] Mas é importante saber pra que que serve esse pseudônimo aqui.
[21:02 - 21:06] Outra opção interessante aqui, ó, é onde que eu vou posicionar esse campo.
[21:06 - 21:08] Deixa eu abrir um contato pra vocês verem aqui.
[21:09 - 21:11] O que que é esse campo aqui, o grupo?
[21:12 - 21:20] Quando você abre um contato, aqui em cima do, bem escondidinho aqui, né, ó, os caras podiam dar um, aqui, ó, detalhes, tá vendo aqui?
[21:21 - 21:24] Olha lá, ele vai falar assim, ó, no pessoal aqui não tem nada.
[21:25 - 21:34] No principal tem alguns campos, no social, olha lá, então assim, ó, quando você escolhe os campos aqui, ó, o Maltic exibe pra você.
[21:34 - 21:39] Então, eu posso vir aqui, pegar esse Call to Action e colocar ele nesse campo pessoal.
[21:40 - 21:42] Então, ele vai aparecer pra mim nessa primeira abinha aqui, ó.
[21:42 - 21:47] Então, assim que eu colocar aqui em detalhes, o Maltic vai mostrar pra mim esse campo que eu tô acabando de criar aqui.
[21:48 - 21:53] Então, esse grupo nada mais é do que o posicionamento nessas abas, nessas três abas aqui, ó.
[21:54 - 21:55] Social, principal, pessoal.
[21:57 - 22:00] Tem o profissional também que não aparece ali, né, mas ele cria pra você o profissional.
[22:01 - 22:02] É legal, tá, gente?
[22:02 - 22:04] Vou se organizar isso aí direitinho, tá bom?
[22:07 - 22:15] Ô Luiz, mas qual que é o objetivo de separar em social, profissional, sendo que é tudo informações do mesmo lead ali, por exemplo?
[22:16 - 22:18] É só por organização mesmo, sim.
[22:18 - 22:20] Então, vamos supor assim, ó, o que é o pessoal?
[22:20 - 22:21] O RG é pessoal?
[22:21 - 22:22] O CPF é pessoal?
[22:23 - 22:24] O data nascimento é pessoal?
[22:26 - 22:29] Principal, por exemplo, que, ó, o principal é o nome, o e-mail, né?
[22:30 - 22:32] Assim, não tem uma regra pra isso daqui, entendeu não?
[22:33 - 22:36] É só mesmo pra você poder vir aqui e separar, né?
[22:36 - 22:38] Vamos supor assim, ó, profissional aqui, por exemplo, ó.
[22:38 - 22:45] Profissional, você pode criar um campo perguntando qual o número de funcionários na empresa que você trabalha, né?
[22:45 - 22:46] Vamos supor, qual é o seu cargo, né?
[22:47 - 22:50] Você pode pôr suas informações num grupo ali chamado profissional.
[22:50 - 22:52] O Maltic não deixa eu criar grupos ainda, né?
[22:53 - 22:55] Seria legal eu vir aqui e poder criar meus grupos, né?
[22:56 - 22:59] Mas é só pra não ficar, assim, uma tripa só, entendeu não?
[23:00 - 23:02] Tudo numa listagem só.
[23:02 - 23:03] Entendi.
[23:04 - 23:12] Mas, por exemplo, essas informações, do jeito que ela tá dividida aí, pessoal, principal, social e dispositivo, por exemplo.
[23:12 - 23:17] Se precisar mandar essas informações pra o CRM, eu consigo mandar ela separada desse jeito?
[23:18 - 23:20] Não, quando for mandar, vai mandar tudo de uma vez.
[23:21 - 23:22] Ele manda tudo de uma vez.
[23:23 - 23:24] Entendi.
[23:25 - 23:29] É só mesmo a organização aqui do layout aqui, né?
[23:29 - 23:30] Da tela, entendeu?
[23:32 - 23:35] E em todo o campo, pessoal, eu posso pôr um valor padrão também.
[23:36 - 23:41] Então, em questão ao valor padrão, também gera muita discussão no seguinte.
[23:43 - 23:46] Quando você não especifica um valor padrão pra um campo,
[23:47 - 23:49] quando você criar o campo, tá todo mundo com esse campo vazio.
[23:51 - 23:56] Isso quer dizer, assim, pra quem tá usando o mouse, que assim, a lógica em torno disso significa, assim, ó.
[23:56 - 24:00] Essa pessoa aqui, ela realmente não preencheu esse campo.
[24:01 - 24:04] Então, imagina, pessoal, que eu criei um campo do tipo boleano aqui, né?
[24:04 - 24:06] A gente viu ontem, é um campo lógico, né?
[24:07 - 24:07] Operador lógico.
[24:08 - 24:08] Aqui, ó.
[24:09 - 24:11] Ele é um sim ou ele é um não, certo?
[24:11 - 24:16] Eu posso vir aqui, ó, nesse campo e colocar um valor padrão nele.
[24:16 - 24:17] Então, por exemplo, assim, ó.
[24:17 - 24:21] Um campo chamado possui maltec.
[24:22 - 24:27] Então, o custódio, ele possui maltec sim ou não?
[24:28 - 24:29] Ele vai salvar isso no campo.
[24:30 - 24:33] Porém, eu posso vir aqui, ó, e colocar o nulo.
[24:34 - 24:37] O nulo não é nem sim e nem não.
[24:38 - 24:40] Por que eu tenho essa opção aqui, pessoal?
[24:40 - 24:42] Porque o custódio não me informou isso ainda.
[24:43 - 24:46] Então, eu posso saber quem foi lá e falou que não tem.
[24:47 - 24:49] Eu posso vir aqui e saber quem falou que tem.
[24:49 - 24:53] E quem tiver vazio é que não respondeu ainda.
[24:53 - 24:55] Então, eu não posso dizer nem que sim, nem que não.
[24:56 - 24:58] Se vocês pegarem essa questão do valor nulo,
[24:58 - 25:02] geralmente você usa o valor nulo quando a pessoa não te informou nada mesmo.
[25:02 - 25:05] Então, você não pode nem assumir que sim, nem assumir que não.
[25:06 - 25:08] Entenderam essa questão aqui do valor nulo?
[25:09 - 25:11] Muita gente confunde, gente.
[25:11 - 25:13] Muita gente confunde o nulo como o não.
[25:14 - 25:16] Em alguns casos, você pode dizer,
[25:16 - 25:19] Ah, Luiz, se o cara não respondeu, eu vou dizer que não.
[25:20 - 25:21] Beleza, é um critério seu.
[25:22 - 25:24] Mas, geralmente, no banco de dados,
[25:24 - 25:26] quando está nulo, quando não tem informação,
[25:27 - 25:30] significa que eu não vou assumir nada.
[25:30 - 25:31] Nem que sim, nem que não.
[25:32 - 25:33] Entendeu essa questão, pessoal?
[25:33 - 25:34] Do nulo?
[25:35 - 25:36] Sim.
[25:37 - 25:39] Que é importante, para não confundir.
[25:39 - 25:41] Às vezes, na hora de você montar um segmento,
[25:41 - 25:43] você pode pegar gente ali que não deveria estar ali.
[25:44 - 25:45] Por uma questão lógica mesmo, né?
[25:45 - 25:47] Assim, vamos supor assim,
[25:47 - 25:49] Você é aluno? Sim ou não?
[25:49 - 25:50] E quem está vazio?
[25:51 - 25:52] Eu vou colocar no segmento ou não?
[25:52 - 25:54] Eu vou colocar no segmento, eu não sei.
[25:54 - 25:56] Eles não me responderam ainda.
[25:56 - 25:58] Agora, você pode pôr no segmento
[25:58 - 26:00] todo mundo que respondeu não
[26:00 - 26:01] e todo mundo que for vazio.
[26:02 - 26:02] Aí, beleza.
[26:02 - 26:03] É uma questão sua.
[26:03 - 26:04] Entendeu?
[26:04 - 26:06] Mas é importante saber que o Maltic
[26:06 - 26:07] sempre vai ter essa questão aí.
[26:07 - 26:08] O valor nulo,
[26:09 - 26:11] ou seja, não sei, não sei,
[26:11 - 26:12] não posso dizer nada,
[26:12 - 26:14] e tem o valor preenchido.
[26:14 - 26:16] Nesse caso do booleano aqui, por exemplo,
[26:16 - 26:17] o valor preenchido é sim ou não.
[26:18 - 26:21] Todos os campos do Maltic podem ficar nulos, né?
[26:21 - 26:24] Então, significa que você realmente não sabe.
[26:25 - 26:26] Ah, Luiz, eu quero fazer uma campanha
[26:26 - 26:29] e eu quero perguntar para a minha base inteira.
[26:29 - 26:30] Então, vamos supor assim,
[26:30 - 26:31] a Débora, olha a Débora,
[26:31 - 26:31] eu falo assim,
[26:31 - 26:33] a Débora, vamos montar uma campanha aqui,
[26:33 - 26:34] a Sara,
[26:34 - 26:36] e vamos pesquisar com a galera
[26:36 - 26:37] se eles já usam o Maltic.
[26:38 - 26:40] E como que eu vou saber isso daí?
[26:41 - 26:42] Eu vou pegar todo mundo
[26:42 - 26:44] que o campo está vazio, né?
[26:44 - 26:45] Quem respondeu que não,
[26:45 - 26:46] eu sei que não usa,
[26:46 - 26:47] quem respondeu que sim,
[26:47 - 26:48] eu vou saber que usa,
[26:49 - 26:49] e quem não respondeu,
[26:50 - 26:51] quem eu não tenho nenhuma resposta,
[26:51 - 26:52] eu quero saber
[26:52 - 26:54] se é sim ou se é não.
[26:56 - 26:56] Pegaram, então, pessoal,
[26:56 - 26:57] essa questão aqui?
[27:00 - 27:01] Alguma pergunta?
[27:04 - 27:05] Não, Luiz, beleza,
[27:05 - 27:06] aí por enquanto está tranquilo.
[27:07 - 27:08] Show de bola.
[27:08 - 27:09] É, por enquanto está tranquilo aqui também.
[27:11 - 27:11] Beleza.
[27:12 - 27:14] E aí, eu tenho também essa questão aqui, pessoal,
[27:14 - 27:14] que também, assim,
[27:15 - 27:17] são pequenos detalhes,
[27:18 - 27:18] mas no dia a dia,
[27:19 - 27:20] quem trabalha com o Maltic
[27:20 - 27:21] todo dia acaba se irritando,
[27:22 - 27:24] e acaba se irritando
[27:24 - 27:26] por não saber que tem como configurar,
[27:26 - 27:28] principalmente a questão do campo.
[27:29 - 27:30] Então, lá na primeira aula,
[27:31 - 27:32] a gente falou, né,
[27:32 - 27:33] que o Maltic eu posso importar
[27:33 - 27:34] um contato nele,
[27:35 - 27:37] a pessoa pode, né,
[27:37 - 27:39] e por importar, gente,
[27:39 - 27:40] eu posso subir um arquivo
[27:40 - 27:42] e eu posso vir eu mesmo aqui
[27:42 - 27:44] e criar um novo contato, né,
[27:44 - 27:45] eu venho aqui em contato,
[27:46 - 27:47] eu vou cadastrar,
[27:47 - 27:49] adicionar rapidamente,
[27:49 - 27:51] ela lhe dá uma tela para mim.
[27:51 - 27:53] Então, eu posso vir aqui, né,
[27:53 - 27:54] e pôr manualmente a pessoa.
[27:56 - 27:58] E eu posso vir por API,
[27:58 - 28:00] por importação manualmente, né,
[28:00 - 28:01] ou a própria pessoa pode pedir
[28:01 - 28:02] no formulário, né.
[28:03 - 28:05] Então, o que acontece, pessoal?
[28:06 - 28:06] Aqui, por exemplo,
[28:07 - 28:09] Luiz, o Maltic tem um campo lá
[28:09 - 28:10] que se chama fax.
[28:11 - 28:13] Eu não uso fax tem 20 anos,
[28:13 - 28:15] não quero usar o campo fax.
[28:16 - 28:17] E esse campo está me incomodando,
[28:17 - 28:18] porque na hora que eu for listar
[28:18 - 28:19] campos ali,
[28:19 - 28:21] ele vai ficar ocupando espaço
[28:21 - 28:21] que eu não quero.
[28:22 - 28:23] Você pode vir aqui, ó,
[28:23 - 28:25] e despublicar o campo.
[28:26 - 28:28] Despublicar um campo, pessoal,
[28:28 - 28:30] significa que o valor desse campo
[28:30 - 28:31] ainda está armazenado
[28:31 - 28:32] no banco do Maltic,
[28:32 - 28:33] você não apagou ele,
[28:34 - 28:35] você não perdeu a informação,
[28:36 - 28:37] você simplesmente não quer
[28:37 - 28:39] que ele apareça mais
[28:39 - 28:39] na interface
[28:39 - 28:40] para te atrapalhar.
[28:41 - 28:42] Ah, Luiz,
[28:42 - 28:42] o Maltic tem lá
[28:42 - 28:44] redes sociais, fax,
[28:44 - 28:46] eu não uso nada daquilo.
[28:47 - 28:48] Você pode perfeitamente
[28:48 - 28:49] vir aqui e despublicar, né.
[28:50 - 28:51] Então, você vai
[28:51 - 28:52] limpar a tela do Maltic,
[28:53 - 28:53] vamos dizer assim.
[28:54 - 28:56] Então, o que eu não recomendo
[28:56 - 28:57] é que você apague,
[28:58 - 28:58] porque daí,
[28:58 - 29:00] quando você apaga um campo,
[29:00 - 29:01] ele também apaga
[29:01 - 29:02] o campinho da tabela,
[29:02 - 29:04] aí você perde a informação.
[29:04 - 29:06] Sem falar que esses campos
[29:06 - 29:06] do Maltic
[29:06 - 29:07] são campos padrão aí,
[29:08 - 29:09] sem ser esses custom fields, né,
[29:09 - 29:11] o campo que já vem no Maltic,
[29:11 - 29:12] tipo o campo fax, por exemplo,
[29:13 - 29:14] o Maltic precisa
[29:14 - 29:15] que esse campo esteja lá,
[29:15 - 29:16] porque no código
[29:16 - 29:17] ele considera
[29:17 - 29:18] que esse campo existe.
[29:19 - 29:19] Então, eu,
[29:19 - 29:20] de preferência,
[29:20 - 29:21] não apago.
[29:21 - 29:22] O Maltic não faz
[29:22 - 29:22] nenhum bloqueio
[29:22 - 29:23] em relação a isso.
[29:23 - 29:24] Ele deixa você ir lá
[29:24 - 29:26] e destruir tudo, entendeu?
[29:26 - 29:28] O certo seria
[29:28 - 29:29] não ter a opção
[29:29 - 29:30] apagar para esses campos,
[29:30 - 29:31] mas está lá,
[29:31 - 29:32] a opção apagar.
[29:32 - 29:33] Então, pelo amor de Deus,
[29:33 - 29:35] não cliquem lá, tá, gente?
[29:35 - 29:36] Você pode realmente
[29:36 - 29:37] quebrar o seu Maltic aí.
[29:39 - 29:40] Não vá usar o campo?
[29:41 - 29:42] Vem aqui e despublica.
[29:43 - 29:44] Agora, os campos
[29:44 - 29:45] que você criou,
[29:45 - 29:46] esses você pode apagar,
[29:47 - 29:48] tendo em mente
[29:48 - 29:49] que ele vai remover
[29:49 - 29:50] a informação do Maltic, né?
[29:50 - 29:51] Você vai perder
[29:51 - 29:51] aquele campo ali.
[29:52 - 29:53] Eu aconselho vocês
[29:53 - 29:54] por um tempo
[29:54 - 29:55] antes de ir lá e apagar,
[29:56 - 29:57] vim aqui e despublicar.
[29:57 - 29:59] Vê mesmo se está tudo certo
[29:59 - 30:00] e depois você vai lá
[30:00 - 30:01] e remove.
[30:02 - 30:02] Pegaram a pessoa?
[30:02 - 30:03] Então, o que é importante
[30:03 - 30:05] não apagar campos
[30:05 - 30:05] do Maltic?
[30:06 - 30:07] Principalmente os campos
[30:07 - 30:08] que já vêm nele.
[30:10 - 30:11] Então, esse publicado aqui,
[30:11 - 30:12] ele vai te ajudar
[30:12 - 30:12] nisso daí.
[30:13 - 30:14] É o mínimo do setup, né?
[30:14 - 30:16] Dele já, tipo,
[30:16 - 30:17] isso aqui é obrigatório eu ter.
[30:17 - 30:19] Se você apagar,
[30:19 - 30:20] vai dar ae.
[30:21 - 30:21] Vai dar pau, é.
[30:21 - 30:24] Ele podia não deixar lá,
[30:24 - 30:25] entendeu?
[30:26 - 30:26] Aí, assim,
[30:26 - 30:27] uma outra opção
[30:27 - 30:28] que tem aqui, pessoal,
[30:28 - 30:29] e que gera muito problema
[30:29 - 30:31] é esse cara aqui, ó.
[30:32 - 30:32] Obrigatório.
[30:33 - 30:33] Então,
[30:34 - 30:35] um campo que é obrigatório,
[30:36 - 30:37] o Maltic vai validar
[30:37 - 30:38] esse campo toda vez.
[30:40 - 30:40] Uma coisa
[30:40 - 30:42] é eu ir num formulário
[30:42 - 30:43] e colocar lá
[30:43 - 30:44] que o nome
[30:44 - 30:45] é obrigatório
[30:45 - 30:46] naquele formulário.
[30:47 - 30:48] Naquele formulário,
[30:49 - 30:50] o nome é obrigatório.
[30:50 - 30:51] No restante todo
[30:51 - 30:51] do Maltic,
[30:51 - 30:52] não é.
[30:52 - 30:53] Então, beleza.
[30:54 - 30:54] Agora,
[30:54 - 30:55] se eu vier no campo
[30:55 - 30:56] e colocar que o campo
[30:56 - 30:57] é obrigatório,
[30:58 - 30:59] toda vez que eu for
[30:59 - 31:00] alterar um contato,
[31:00 - 31:01] criar um contato,
[31:01 - 31:02] eu vou ter que verificar
[31:02 - 31:03] se tem o nome.
[31:03 - 31:04] Senão, ele não salva,
[31:04 - 31:05] ele não valida.
[31:06 - 31:07] Então, eu vejo,
[31:07 - 31:07] às vezes,
[31:07 - 31:08] eu vejo muito assim,
[31:08 - 31:09] chega no chat,
[31:09 - 31:10] a Sara está aí,
[31:10 - 31:11] a Sara vai me ajudar
[31:11 - 31:12] com isso daí.
[31:12 - 31:13] Luiz,
[31:13 - 31:14] o contato não está editando.
[31:14 - 31:15] meus contatos
[31:15 - 31:16] não estão editando.
[31:17 - 31:17] Primeiro que eu falo
[31:17 - 31:18] para a senhora,
[31:18 - 31:18] fala,
[31:18 - 31:18] Sara,
[31:18 - 31:19] vá lá e olha
[31:19 - 31:19] se o campo
[31:19 - 31:20] está obrigatório.
[31:21 - 31:21] Porque,
[31:21 - 31:22] imagina o seguinte,
[31:22 - 31:22] pessoal,
[31:22 - 31:25] você importou contatos,
[31:25 - 31:25] certo?
[31:25 - 31:26] Eu vim aqui
[31:26 - 31:27] e importei mil contatos,
[31:27 - 31:28] sem nome.
[31:29 - 31:29] Aí,
[31:29 - 31:31] eu estou de bobeira
[31:31 - 31:31] lá em casa,
[31:31 - 31:32] domingão à tarde,
[31:32 - 31:33] sabe que domingão à tarde,
[31:33 - 31:34] está todo mundo dormindo?
[31:34 - 31:35] Você colocou os filhos
[31:35 - 31:35] para dormir,
[31:35 - 31:36] a mulher para dormir,
[31:36 - 31:37] está todo mundo dormindo.
[31:37 - 31:37] Você fala,
[31:37 - 31:38] nossa, que maravilha.
[31:39 - 31:39] O que eu vou fazer?
[31:40 - 31:41] Eu vou assistir um futebol?
[31:41 - 31:41] Não,
[31:42 - 31:42] eu vou mexer
[31:42 - 31:43] nos campos do Maltic.
[31:44 - 31:44] E aí,
[31:44 - 31:45] você vem aqui e fala,
[31:45 - 31:46] nossa,
[31:46 - 31:46] cara,
[31:46 - 31:47] eu quero o nome.
[31:47 - 31:48] Ah,
[31:48 - 31:48] não,
[31:48 - 31:49] eu vou pôr o nome
[31:49 - 31:49] para um obrigatório.
[31:50 - 31:51] E aí,
[31:51 - 31:52] nesse domingo,
[31:53 - 31:54] coloquei o campo
[31:54 - 31:55] nome obrigatório.
[31:57 - 31:57] amanhã,
[31:58 - 31:59] o meu N2N
[31:59 - 32:00] vai começar
[32:00 - 32:01] a dar um monte de erro.
[32:02 - 32:03] Porque ele vai falar assim,
[32:03 - 32:03] ó,
[32:03 - 32:03] Luiz,
[32:03 - 32:04] eu peguei aqui,
[32:04 - 32:05] eu tenho um telefone novo
[32:05 - 32:06] do José,
[32:06 - 32:07] eu tenho um telefone aqui
[32:07 - 32:09] novo no contato seu,
[32:09 - 32:11] e eu fui salvar lá
[32:11 - 32:12] o telefone
[32:12 - 32:13] e ele não salvou
[32:13 - 32:14] porque ele reclamou
[32:14 - 32:15] que eu não estou informando
[32:15 - 32:16] o nome do cara.
[32:16 - 32:17] E o nome do cara,
[32:17 - 32:19] eu não importei o nome,
[32:19 - 32:19] o N2N
[32:19 - 32:21] não está enviando o nome,
[32:21 - 32:22] então ele não deixa
[32:22 - 32:23] salvar o telefone.
[32:24 - 32:25] Entendeu o problema?
[32:25 - 32:27] Então, assim,
[32:27 - 32:28] campo obrigatório,
[32:28 - 32:28] gente,
[32:29 - 32:31] eu prefiro que vocês
[32:31 - 32:33] só utilizem
[32:33 - 32:33] campo obrigatório
[32:33 - 32:34] quando você tem, assim,
[32:35 - 32:36] certeza mesmo
[32:36 - 32:36] do que estão fazendo.
[32:38 - 32:38] Geralmente dá problema,
[32:39 - 32:39] né,
[32:39 - 32:40] geralmente dá problema,
[32:40 - 32:41] porque algum contato
[32:41 - 32:42] ou outro não vai ter.
[32:42 - 32:43] Eu tenho no meu mouth
[32:43 - 32:44] que vários contatos
[32:44 - 32:45] que não tem nome.
[32:45 - 32:46] Às vezes o pessoal
[32:46 - 32:48] vem aqui e põe um campo CPF
[32:48 - 32:49] e põe o CPF
[32:49 - 32:50] como obrigatório.
[32:50 - 32:50] Então, assim,
[32:51 - 32:51] a partir do momento
[32:51 - 32:52] que você faz isso daí,
[32:53 - 32:54] toda vez que você for
[32:54 - 32:56] apertar um botão salvar
[32:56 - 32:57] ou atualizar um contato,
[32:58 - 33:00] se o cara não tem o CPF lá,
[33:00 - 33:01] o Maltic não completa a operação.
[33:02 - 33:03] Às vezes não manda e-mail,
[33:04 - 33:05] às vezes trava a campanha,
[33:05 - 33:05] às vezes para tudo,
[33:05 - 33:06] pode ser.
[33:06 - 33:07] Então, assim,
[33:07 - 33:08] tenha uma convicção,
[33:09 - 33:09] tá,
[33:09 - 33:09] não, Luiz,
[33:09 - 33:10] esse cara,
[33:10 - 33:11] esse campo aqui,
[33:11 - 33:11] realmente,
[33:12 - 33:14] se não tiver esse campo,
[33:14 - 33:15] eu prefiro mesmo
[33:15 - 33:16] que o Maltic
[33:16 - 33:17] não faça nada com o cara,
[33:17 - 33:18] porque ele precisa
[33:18 - 33:19] ter esse campo aqui.
[33:20 - 33:20] Aí já é outra história.
[33:21 - 33:21] Entendeu ou não?
[33:21 - 33:22] agora,
[33:22 - 33:23] no geral,
[33:24 - 33:26] evitar de marcar
[33:26 - 33:27] um campo obrigatório,
[33:27 - 33:27] né?
[33:27 - 33:28] Marca como obrigatório
[33:28 - 33:29] nos seus formulários,
[33:29 - 33:30] tudo,
[33:30 - 33:31] mas internamente
[33:31 - 33:32] no Maltic,
[33:32 - 33:33] deixa esse campo livre,
[33:34 - 33:35] porque senão pode
[33:35 - 33:36] causar um problema
[33:36 - 33:37] que você não está enxergando
[33:37 - 33:37] ali o problema,
[33:38 - 33:38] mas o problema
[33:38 - 33:39] está acontecendo ali.
[33:40 - 33:40] Pegaram, pessoal,
[33:40 - 33:42] essa parte do obrigatório?
[33:42 - 33:43] Alguém tem alguma dúvida?
[33:43 - 33:43] Alguma pergunta?
[33:45 - 33:46] Algum comentário?
[33:48 - 33:49] Então,
[33:49 - 33:50] eu vou continuar aqui,
[33:50 - 33:50] hein?
[33:51 - 33:52] Aí eu tenho aqui,
[33:52 - 33:52] ó,
[33:52 - 33:53] essas duas opções,
[33:54 - 33:54] né?
[33:54 - 33:55] Visível em formulários
[33:55 - 33:57] e visível em formulários
[33:57 - 33:58] simples, né?
[33:58 - 33:59] Esse formulário simples
[33:59 - 34:00] aqui, ó,
[34:00 - 34:01] é esse cara aqui, ó,
[34:01 - 34:02] adicionar rapidamente.
[34:03 - 34:03] Então,
[34:03 - 34:03] imagina que
[34:03 - 34:05] você trabalha
[34:05 - 34:05] numa academia
[34:05 - 34:08] e a sua academia
[34:08 - 34:09] já é uma academia
[34:09 - 34:09] moderna.
[34:10 - 34:11] Quando você entra lá
[34:11 - 34:12] para se cadastrar,
[34:13 - 34:13] a menina pega
[34:13 - 34:14] e fala com você assim,
[34:14 - 34:15] ah, Luiz,
[34:15 - 34:15] qual que é?
[34:16 - 34:16] Miguel,
[34:17 - 34:17] qual que é o seu nome mesmo?
[34:18 - 34:19] Ela está aqui, ó,
[34:19 - 34:20] com formulário aberto, né?
[34:21 - 34:21] Ah,
[34:21 - 34:22] o meu nome é Luiz,
[34:22 - 34:23] Luiz Eduardo,
[34:23 - 34:24] Oliveira Fonseca,
[34:24 - 34:24] beleza.
[34:26 - 34:26] Deixa eu marcar
[34:26 - 34:27] o seu telefone aqui,
[34:27 - 34:28] daí ela vem aqui
[34:28 - 34:29] e printa o meu telefone.
[34:30 - 34:30] Qual que é?
[34:30 - 34:31] Você tem e-mail?
[34:31 - 34:31] Tem,
[34:31 - 34:32] ela vem aqui
[34:32 - 34:32] e informa o meu e-mail.
[34:33 - 34:34] Só que pode ver, pessoal,
[34:34 - 34:34] que o Mautico,
[34:34 - 34:35] ele vai mostrar
[34:35 - 34:36] alguns campos aqui, ó,
[34:36 - 34:37] que ela não quer,
[34:37 - 34:38] ela não quer que esse
[34:38 - 34:39] e-mail correto,
[34:39 - 34:41] que é campo customizado aqui,
[34:41 - 34:42] esse e-mail score,
[34:42 - 34:43] ela não quer que isso aqui,
[34:43 - 34:44] isso aqui atrapalha ela.
[34:45 - 34:46] E aqui, ó,
[34:46 - 34:47] o telefone não está,
[34:47 - 34:47] tá vendo?
[34:47 - 34:48] Ela precisa do telefone.
[34:49 - 34:50] Então,
[34:50 - 34:50] é esse cara aqui, ó,
[34:51 - 34:52] é só você vir aqui
[34:52 - 34:53] e habilitar esse
[34:53 - 34:55] visível e formulário simples.
[34:56 - 34:56] Então,
[34:56 - 34:57] eu posso criar esse campo
[34:57 - 34:58] possui Mautico,
[34:58 - 35:00] eu preciso marcar não aqui, ó.
[35:02 - 35:03] Oi?
[35:03 - 35:04] É, não,
[35:04 - 35:06] agora voltou a tela,
[35:06 - 35:06] que a tela demorou
[35:06 - 35:07] para aparecer aqui.
[35:08 - 35:09] Voltou aí?
[35:10 - 35:10] Voltou.
[35:11 - 35:11] Então,
[35:11 - 35:11] se eu marcar...
[35:11 - 35:12] Deu um pouquinho,
[35:12 - 35:12] deu uma like down.
[35:13 - 35:13] Ah, não,
[35:13 - 35:14] beleza.
[35:14 - 35:15] Se eu marcar não aqui, ó,
[35:16 - 35:17] ele não é visível
[35:17 - 35:18] em formulário simples,
[35:19 - 35:21] esse campo existe no Mautico,
[35:21 - 35:22] só que a hora que eu clicar
[35:22 - 35:23] nesse campo aqui, ó,
[35:23 - 35:24] nesse botãozinho
[35:24 - 35:25] de adicionar rapidamente,
[35:26 - 35:27] esse campo não vai aparecer aqui.
[35:29 - 35:29] Beleza?
[35:29 - 35:30] Então,
[35:30 - 35:31] é importante ter isso em mente,
[35:31 - 35:31] tá, gente?
[35:32 - 35:33] É só aqui que ele aparece.
[35:34 - 35:34] Agora,
[35:35 - 35:36] tem alguns casos
[35:36 - 35:37] que você fala assim,
[35:37 - 35:37] ó,
[35:37 - 35:38] Luiz,
[35:38 - 35:39] eu vou criar um campo aqui
[35:39 - 35:41] e esse campo
[35:41 - 35:43] eu só vou alimentar ele
[35:43 - 35:43] por API.
[35:44 - 35:46] E para evitar problema,
[35:46 - 35:47] para evitar de alguém
[35:47 - 35:48] por engano
[35:48 - 35:49] colocar esse campo
[35:49 - 35:50] no formulário,
[35:50 - 35:51] você pode vir aqui, ó,
[35:51 - 35:52] e marcar assim, ó,
[35:52 - 35:54] esse campo não é visível
[35:54 - 35:55] em formulários.
[35:56 - 35:56] Então,
[35:56 - 35:57] a hora que eu for criar
[35:57 - 35:58] um formulário no Mautico,
[35:58 - 35:59] eu vou adicionar
[35:59 - 35:59] um campo,
[35:59 - 36:00] esse campo aqui
[36:00 - 36:01] não vai aparecer
[36:01 - 36:03] na listagem lá.
[36:04 - 36:05] São mecanismos,
[36:05 - 36:05] pessoal,
[36:05 - 36:06] para você poder evitar
[36:06 - 36:07] problemas, né?
[36:08 - 36:08] Então,
[36:08 - 36:10] se é um campo de controle,
[36:10 - 36:10] é um campo que
[36:10 - 36:11] algum outro sistema
[36:11 - 36:12] vai alimentar
[36:12 - 36:14] ou manualmente
[36:14 - 36:15] você vai editar
[36:15 - 36:16] o contato
[36:16 - 36:16] e preencher,
[36:17 - 36:17] você vai falar,
[36:17 - 36:18] Luiz,
[36:18 - 36:19] eu não quero correr risco
[36:19 - 36:20] de algum consultor aqui,
[36:20 - 36:21] alguma pessoa
[36:21 - 36:21] que está trabalhando
[36:21 - 36:22] aqui no marketing,
[36:23 - 36:24] colocar esse campo
[36:24 - 36:24] no formulário.
[36:24 - 36:25] Então,
[36:25 - 36:26] você pode vir aqui
[36:26 - 36:27] e marcar, né?
[36:27 - 36:28] Não é visível
[36:28 - 36:28] nesse formulário,
[36:29 - 36:30] adição rápida
[36:30 - 36:31] e ele também
[36:31 - 36:32] não está disponível
[36:32 - 36:33] para um formulário.
[36:33 - 36:34] O campo existe,
[36:34 - 36:34] funciona,
[36:35 - 36:36] mas ele vai ser alimentado
[36:36 - 36:37] por outro caminho aí
[36:37 - 36:38] que não é o formulário.
[36:39 - 36:40] Pegaram, pessoal,
[36:40 - 36:41] essa questão também aqui?
[36:44 - 36:45] e também tem a opção
[36:45 - 36:47] de um campo
[36:47 - 36:48] se ele está disponível
[36:48 - 36:49] em segmento ou não.
[36:50 - 36:51] Então,
[36:51 - 36:52] você pode ter um campo
[36:52 - 36:52] no Maltic
[36:52 - 36:53] e falar assim,
[36:53 - 36:53] Luiz,
[36:53 - 36:54] esse campo aqui,
[36:54 - 36:55] eu não quero que ninguém
[36:55 - 36:57] segmente por esse campo aqui.
[36:57 - 36:59] Ele é um campo interno aqui,
[36:59 - 37:01] mas eu não vou usar
[37:01 - 37:01] para segmentação.
[37:02 - 37:03] Por que isso, pessoal?
[37:04 - 37:04] Porque chega uma hora
[37:04 - 37:05] que você está com 80 campos
[37:05 - 37:06] no Maltic
[37:06 - 37:08] que até você achar
[37:08 - 37:09] o campo que você quer lá
[37:09 - 37:10] demora muito.
[37:11 - 37:11] Então, assim,
[37:11 - 37:12] esses campos
[37:12 - 37:13] que você não vai utilizar
[37:13 - 37:13] em segmento,
[37:13 - 37:14] você não vai usar
[37:14 - 37:15] em formulário,
[37:15 - 37:16] só o fato
[37:16 - 37:17] de você pedir para o Maltic
[37:17 - 37:18] não exibir ele lá
[37:18 - 37:20] ajuda você a gerenciar
[37:20 - 37:21] melhor a ferramenta.
[37:22 - 37:22] Entendeu?
[37:23 - 37:24] A evitar erro,
[37:24 - 37:24] algum problema,
[37:24 - 37:25] entendeu?
[37:25 - 37:25] Então, assim,
[37:25 - 37:27] são boas práticas
[37:27 - 37:28] que ajudam vocês
[37:28 - 37:28] a trabalhar melhor
[37:28 - 37:29] com a ferramenta.
[37:30 - 37:31] Por que eu vou usar?
[37:31 - 37:31] Eu posso vir aqui,
[37:32 - 37:32] por exemplo,
[37:32 - 37:33] e ocultar o campo fax.
[37:34 - 37:35] Ou eu despublico ele,
[37:35 - 37:36] ou eu marco
[37:36 - 37:36] que não está disponível
[37:36 - 37:37] em segmento,
[37:37 - 37:38] não está disponível
[37:38 - 37:38] em formulário.
[37:39 - 37:41] Então, se o campo fax
[37:41 - 37:42] funciona no Maltic,
[37:43 - 37:43] porém,
[37:43 - 37:44] eu não vou ver ele
[37:44 - 37:45] mais em lugar nenhum.
[37:46 - 37:46] Entendeu?
[37:46 - 37:47] Por quê?
[37:47 - 37:47] Porque eu não vou usar.
[37:47 - 37:48] Por que ele vai ocupar
[37:48 - 37:50] espaço na minha listinha lá?
[37:50 - 37:50] Entendeu?
[37:51 - 37:51] Então, assim,
[37:51 - 37:52] é uma questão mais assim.
[37:52 - 37:53] Para quem usa no dia a dia,
[37:54 - 37:55] faz toda a diferença daqui.
[37:55 - 37:56] A gente percebe
[37:56 - 37:57] que o cara fica felizão
[37:57 - 37:58] quando você vai lá
[37:58 - 37:59] e tira aquele campinho
[37:59 - 37:59] que ele não usa.
[38:00 - 38:01] E só fica lá mesmo
[38:01 - 38:03] o que é de uso dele, né?
[38:03 - 38:05] É uma boa prática
[38:05 - 38:06] isso daí, tá, gente?
[38:06 - 38:06] Então, o Maltic
[38:06 - 38:07] permite que você faça isso daí.
[38:09 - 38:10] E aí, temos o
[38:10 - 38:13] publicamente atualizável.
[38:15 - 38:15] Se tem um campo
[38:15 - 38:17] que vocês podem marcar aqui,
[38:17 - 38:19] é o campo e-mail.
[38:19 - 38:19] Deixa eu ver o meu
[38:19 - 38:20] como é que tá aqui, ó.
[38:20 - 38:21] Esse Maltic
[38:21 - 38:22] meu de teste aqui, ó.
[38:22 - 38:23] Campo e-mail.
[38:23 - 38:24] Tá aqui, ó.
[38:24 - 38:24] Ele fica vermelhinho
[38:24 - 38:25] na listagem, ó.
[38:26 - 38:27] Tá aqui, ó.
[38:27 - 38:29] Publicamente atualizável.
[38:29 - 38:29] Tá vendo aqui?
[38:29 - 38:31] O que que é o legal
[38:31 - 38:33] desse campo aqui, ó.
[38:33 - 38:34] Publicamente atualizável.
[38:34 - 38:36] O tracking do Maltic,
[38:36 - 38:37] o pixel que você põe
[38:37 - 38:38] no site pra rastrear,
[38:39 - 38:40] quando você marca um campo,
[38:41 - 38:41] o campo e-mail,
[38:42 - 38:43] como publicamente atualizável,
[38:44 - 38:45] assim que...
[38:45 - 38:46] Imagina uma pessoa
[38:46 - 38:46] que eu não tenho
[38:46 - 38:47] era no Maltic.
[38:48 - 38:49] Então, eu tenho aqui
[38:49 - 38:49] o meu app
[38:49 - 38:51] powertic.com.
[38:51 - 38:52] Entrou alguém lá
[38:52 - 38:52] e se cadastrou.
[38:53 - 38:55] Lá no meu código,
[38:55 - 38:56] no meu Maltic,
[38:56 - 38:57] eu passo o e-mail
[38:57 - 38:59] da pessoa que tá logada
[38:59 - 39:00] pro tracking do Maltic.
[39:00 - 39:01] Então, eu forço ali
[39:01 - 39:02] o e-mail.
[39:02 - 39:03] Se esse cara
[39:03 - 39:05] não existe no meu Maltic
[39:05 - 39:06] e esse campo
[39:06 - 39:06] tá como sim,
[39:07 - 39:08] o Maltic vai criar
[39:08 - 39:09] o contato pra mim.
[39:10 - 39:12] Então, eu não inseri
[39:12 - 39:13] o cara pela API,
[39:13 - 39:14] não inseri o cara
[39:14 - 39:15] pelo formulário,
[39:15 - 39:16] não inseri o cara
[39:16 - 39:16] manualmente,
[39:16 - 39:17] nem por T.E.
[39:17 - 39:19] Ele entrou pelo tracking.
[39:20 - 39:21] E o melhor,
[39:21 - 39:22] não só o campo e-mail,
[39:22 - 39:23] tá aí?
[39:23 - 39:24] Imagina um contato
[39:24 - 39:25] que você já tem
[39:25 - 39:27] e lá no tracking, né?
[39:27 - 39:28] A gente vai ver isso aqui
[39:28 - 39:29] no módulo de tracking
[39:29 - 39:29] avançado.
[39:30 - 39:31] Você pode passar
[39:31 - 39:31] pro Maltic
[39:31 - 39:33] e outros campos,
[39:33 - 39:34] outros custom fields.
[39:34 - 39:35] Então, você pode...
[39:35 - 39:36] Na hora que você vai
[39:36 - 39:36] registrar lá
[39:36 - 39:37] o page hit, né?
[39:37 - 39:38] Que o cara visitou
[39:38 - 39:39] a página tal,
[39:40 - 39:40] você pode passar
[39:40 - 39:41] o e-mail dele,
[39:41 - 39:42] o nome dele.
[39:42 - 39:43] E todos os campos
[39:43 - 39:44] que forem publicamente
[39:44 - 39:45] atualizáveis,
[39:46 - 39:47] o Maltic vai atualizar
[39:47 - 39:48] o campo do contato.
[39:49 - 39:50] Então, é uma maneira
[39:50 - 39:51] a mais que ele tem
[39:51 - 39:52] pra você poder fazer
[39:52 - 39:54] esse tipo de operação, né?
[39:54 - 39:54] Você manter ali
[39:54 - 39:55] em dia o seu contato.
[39:56 - 39:57] Pegaram, pessoal,
[39:57 - 39:58] essa parte aqui?
[39:59 - 40:00] De você poder
[40:00 - 40:01] atualizar os dados
[40:01 - 40:02] de contato
[40:02 - 40:03] pelo tracking
[40:03 - 40:04] do Maltic?
[40:06 - 40:06] Muito usado
[40:06 - 40:07] assim em e-commerce,
[40:07 - 40:08] em área de membros, né?
[40:09 - 40:09] Então, o cara foi lá,
[40:09 - 40:10] mudou o nome dele.
[40:11 - 40:12] Próxima página
[40:12 - 40:12] que ele visitar,
[40:13 - 40:14] o Maltic vai enviar
[40:14 - 40:15] isso aí pelo tracking,
[40:15 - 40:16] não é pela API.
[40:18 - 40:19] Entenderam isso aqui?
[40:19 - 40:19] Posso continuar?
[40:23 - 40:23] Pode!
[40:24 - 40:25] Manda bala, Luiz!
[40:25 - 40:26] Manda bala!
[40:26 - 40:28] E temos aqui o grande vilão,
[40:28 - 40:30] que é o último campinho aqui,
[40:31 - 40:32] que é o identificador único.
[40:33 - 40:35] Assim como o campo obrigatório,
[40:35 - 40:36] ele é um grande causador
[40:36 - 40:38] de problemas do Maltic.
[40:38 - 40:39] Por padrão, pessoal,
[40:39 - 40:41] o Maltic vai deixar o e-mail
[40:41 - 40:43] como identificador único.
[40:43 - 40:44] Esse cara aqui
[40:44 - 40:45] que eu falei pra vocês ontem
[40:45 - 40:46] sobre chave.
[40:46 - 40:47] Lembra que a gente viu
[40:47 - 40:48] nas configurações do Maltic?
[40:48 - 40:49] Lá, quando foi importar o contato,
[40:49 - 40:50] ele vai usar o E
[40:50 - 40:51] ou vai usar o O.
[40:52 - 40:53] Então, imagina que eu peguei
[40:53 - 40:54] o campo telefone
[40:54 - 40:57] e coloquei o campo telefone
[40:57 - 40:58] como o identificador único.
[40:59 - 41:01] Na hora que eu for salvar o Luiz
[41:01 - 41:03] e eu informar o telefone do Luiz,
[41:04 - 41:05] o Maltic vai verificar
[41:05 - 41:06] primeiro se existe
[41:06 - 41:08] e opa, achou o Luiz aqui.
[41:09 - 41:10] Ao invés de criar um novo Luiz,
[41:10 - 41:12] ele já usa o Luiz que existe.
[41:13 - 41:15] O mesmo vale pro campo e-mail.
[41:16 - 41:17] Se eu for na configuração
[41:17 - 41:18] que a gente viu lá
[41:18 - 41:20] e marcar como E,
[41:20 - 41:21] na opção End,
[41:21 - 41:22] na Ue,
[41:22 - 41:25] eu vou ter que sempre especificar
[41:25 - 41:26] o e-mail e o telefone
[41:26 - 41:27] desse contato
[41:27 - 41:29] pra que o Maltic não duplique.
[41:30 - 41:31] Porque se eu passar,
[41:31 - 41:32] ele tem o contato
[41:32 - 41:35] com o e-mail e o telefone preenchido.
[41:35 - 41:36] A hora que eu especificar
[41:36 - 41:37] só o e-mail,
[41:38 - 41:40] só o e-mail é diferente
[41:40 - 41:41] de e-mail e telefone preenchido.
[41:42 - 41:43] Ele vai criar um outro contato.
[41:43 - 41:44] Na hora que eu especificar
[41:44 - 41:45] só o telefone,
[41:46 - 41:47] ele vai falar assim,
[41:47 - 41:48] só com o telefone eu não tenho.
[41:48 - 41:50] Ele vai criar um terceiro contato.
[41:50 - 41:51] Então, eu vou ter o Luiz
[41:51 - 41:51] com nome,
[41:52 - 41:53] com e-mail e telefone.
[41:54 - 41:54] Eu vou ter o Luiz
[41:54 - 41:55] só com telefone.
[41:55 - 41:56] E eu vou ter o Luiz
[41:56 - 41:57] só com e-mail.
[41:58 - 41:58] Então, eu vou ter
[41:58 - 41:59] três contatos Luiz
[41:59 - 42:00] na minha base.
[42:01 - 42:02] Isso aí dá uma dor de cabeça
[42:02 - 42:03] terrível, né, gente?
[42:04 - 42:05] Então, assim,
[42:05 - 42:06] de novo, né,
[42:06 - 42:08] é muito desaconselhável
[42:08 - 42:10] você criar um identificador único
[42:10 - 42:11] a não ser que seja
[42:11 - 42:13] uma regra de negócio,
[42:13 - 42:14] seja obrigatório mesmo.
[42:15 - 42:16] né, mas geralmente
[42:16 - 42:17] em ferramentas de marketing
[42:17 - 42:18] é o e-mail
[42:18 - 42:20] que é o identificador único
[42:20 - 42:21] do cara, né?
[42:21 - 42:23] Não existem duas pessoas
[42:23 - 42:24] com o mesmo adereço de e-mail,
[42:24 - 42:24] né?
[42:25 - 42:25] Então, assim,
[42:26 - 42:27] já é mais do que o suficiente
[42:27 - 42:28] o campo e-mail
[42:28 - 42:30] pra ele ser um identificador único, né?
[42:30 - 42:30] Então,
[42:31 - 42:31] mas não sei pra vocês,
[42:31 - 42:33] a não ser que vocês tenham certeza
[42:33 - 42:34] que vocês nunca vão importar
[42:34 - 42:35] um cara,
[42:35 - 42:37] nunca vão salvar pela API
[42:37 - 42:39] um cara que não vai ter o,
[42:39 - 42:39] assim,
[42:39 - 42:40] com um desses caras,
[42:40 - 42:41] esses campos vazios, né?
[42:43 - 42:44] Agora, Luiz,
[42:44 - 42:45] eu não tenho como garantir, Luiz,
[42:45 - 42:47] que em todo formulário
[42:47 - 42:48] o cara vai ter que pôr o nome,
[42:48 - 42:49] o e-mail e o telefone dele
[42:49 - 42:50] em todos,
[42:51 - 42:51] se ele colocar,
[42:52 - 42:52] se um formulário
[42:52 - 42:53] ele não colocar,
[42:53 - 42:54] duplicou o cara,
[42:54 - 42:55] entendeu?
[42:55 - 42:56] Então,
[42:56 - 42:57] é recomendado, pessoal,
[42:57 - 42:58] ficar muito atento
[42:58 - 42:59] com isso daqui, tá?
[42:59 - 43:00] O identificador único
[43:00 - 43:02] tenha plena certeza
[43:02 - 43:03] do que você está fazendo.
[43:05 - 43:05] Entendeu também
[43:05 - 43:06] essa parte aqui?
[43:09 - 43:10] Olha, olha, hein?
[43:11 - 43:12] Tudo certinho?
[43:13 - 43:15] Alguém quer fazer
[43:15 - 43:15] algum comentário
[43:15 - 43:17] antes da gente
[43:17 - 43:18] ir pra próxima aula
[43:18 - 43:19] daqui a pouquinho?
[43:20 - 43:21] Sem comentários.
[43:23 - 43:24] Essa rendeu,
[43:24 - 43:25] essa rendeu, hein, pessoal?
[43:25 - 43:26] Essa aula rendeu.
[43:27 - 43:28] Essa foi rápida, né?
[43:29 - 43:29] Porque a ideia
[43:29 - 43:30] é essa mesmo, né?
[43:30 - 43:30] Assim,
[43:31 - 43:32] é...
[43:32 - 43:33] Explicar pra vocês aqui
[43:33 - 43:34] essa questão
[43:34 - 43:36] dos contatos, né?
[43:36 - 43:37] Isso aqui é importante
[43:37 - 43:38] porque eu falei pra vocês.
[43:38 - 43:40] O tipo de dado, né?
[43:40 - 43:41] O tipo de informação
[43:41 - 43:43] é muito importante, né?
[43:43 - 43:46] E a questão do...
[43:46 - 43:48] Como organizar aqui, né?
[43:48 - 43:49] Qual grupo colocar,
[43:50 - 43:50] qual opção do ônibus
[43:50 - 43:51] utilizar.
[43:52 - 43:53] Essas opções de campos
[43:53 - 43:54] também são importantes
[43:54 - 43:55] porque atrapalham.
[43:55 - 43:57] A gente tem maldito
[43:57 - 43:58] que tem 100 campos.
[43:58 - 43:59] Quando você chega
[43:59 - 43:59] num maldito
[43:59 - 44:00] que tem muito campo,
[44:01 - 44:01] você fala assim,
[44:01 - 44:01] olha,
[44:01 - 44:02] eu vou começar a tirar
[44:02 - 44:03] esses campos
[44:03 - 44:04] que eu não uso
[44:04 - 44:05] pra não atrapalhar
[44:05 - 44:06] ali o dia a dia
[44:06 - 44:07] porque senão
[44:07 - 44:08] fica uma lista infinita.
[44:08 - 44:09] atrapalha mesmo
[44:09 - 44:10] você utilizar, né?
[44:10 - 44:11] E como geralmente
[44:11 - 44:12] as pessoas estão
[44:12 - 44:12] com press,
[44:12 - 44:13] quer fazer rápido,
[44:14 - 44:15] é sempre bom
[44:15 - 44:16] deixar mesmo ligado,
[44:16 - 44:16] habilitado
[44:16 - 44:18] só o que tá usando mesmo, né?
[44:18 - 44:19] Evitar de...
[44:19 - 44:21] desperdiçar ali
[44:21 - 44:21] recurso, né?
[44:22 - 44:23] Então é importante
[44:23 - 44:24] saber disso aqui, né, gente?
[44:24 - 44:24] Bom,
[44:25 - 44:26] tanto faz
[44:26 - 44:26] se for um malte
[44:26 - 44:26] pequeno,
[44:27 - 44:27] malte grande.
[44:28 - 44:29] Isso aqui é importante.
[44:29 - 44:30] O tipo de dado
[44:30 - 44:31] e você poder
[44:31 - 44:32] verificar
[44:32 - 44:33] se tá disponível
[44:33 - 44:34] o segmento,
[44:34 - 44:34] tá disponível
[44:34 - 44:36] o formulário, né?
[44:36 - 44:37] se é um identificador único,
[44:37 - 44:39] se eu posso atualizar
[44:39 - 44:39] esses dados
[44:39 - 44:40] pelo tracking
[44:40 - 44:41] do malte, né?
[44:42 - 44:42] Tudo isso aqui
[44:42 - 44:43] é importante, né?
[44:44 - 44:45] Às vezes, pessoal,
[44:45 - 44:46] se eu tenho muito cliente,
[44:46 - 44:47] o meu malte mesmo,
[44:48 - 44:50] uma das fontes
[44:50 - 44:51] que eu tenho
[44:51 - 44:52] de contato aí
[44:52 - 44:54] é o meu app, né?
[44:54 - 44:54] E assim,
[44:54 - 44:55] ali a pessoa logou
[44:55 - 44:57] o próprio tracking
[44:57 - 44:58] do malte
[44:58 - 44:58] e cria pra mim
[44:58 - 44:59] um contato, né?
[44:59 - 45:00] Eu não preciso
[45:00 - 45:00] nem chamar a API
[45:00 - 45:01] nem fazer nada.
[45:01 - 45:02] O próprio pixel ali
[45:02 - 45:03] pra registrar
[45:03 - 45:04] as páginas visitadas
[45:04 - 45:05] já manda o nome
[45:05 - 45:06] e o e-mail
[45:06 - 45:07] da pessoa.
[45:08 - 45:08] Então, assim,
[45:08 - 45:09] é uma maneira
[45:09 - 45:09] que você tem
[45:09 - 45:11] de economizar
[45:11 - 45:11] um acesso
[45:11 - 45:12] de API, né?
[45:13 - 45:13] E já que você
[45:13 - 45:14] tá usando o tracking
[45:14 - 45:16] já usa
[45:16 - 45:17] essa mesma requisição
[45:17 - 45:18] aí pra também
[45:18 - 45:19] alimentar o contato, né?
[45:19 - 45:20] É um truquezinho
[45:20 - 45:20] que tem ali.
[45:21 - 45:22] Nem todo mundo usa, né?
[45:22 - 45:23] Mas é legal usar
[45:23 - 45:23] isso daí.
[45:23 - 45:24] É uma...
[45:24 - 45:25] É bom vocês entenderem
[45:25 - 45:26] também que tem
[45:26 - 45:27] essa opção, né?
[45:27 - 45:28] Nem...
[45:28 - 45:30] E é aqui
[45:30 - 45:30] que você vai ter
[45:30 - 45:31] que habilitar ali, né?
[45:31 - 45:32] Publicamente atualizado.
[45:33 - 45:34] Beleza, pessoal?
[45:34 - 45:34] Oi, Luiz.
[45:34 - 45:36] A questão é, tipo,
[45:36 - 45:37] começar a entrada
[45:37 - 45:38] logo certo, né?
[45:38 - 45:39] E se começar
[45:39 - 45:40] errada,
[45:40 - 45:41] a entrada, pronto.
[45:41 - 45:42] Bagunça tudo.
[45:43 - 45:43] Bagunça tudo.
[45:44 - 45:45] Vou levar vocês.
[45:45 - 45:46] Contato duplicado,
[45:46 - 45:47] que é o caso aqui
[45:47 - 45:47] do...
[45:47 - 45:49] Você criar mais
[45:49 - 45:50] de um edificador único
[45:50 - 45:51] é uma dor de cabeça
[45:51 - 45:53] porque você vai
[45:53 - 45:53] começar a mandar
[45:53 - 45:54] e-mail pro Luiz
[45:54 - 45:55] duas vezes.
[45:56 - 45:57] Na hora de você
[45:57 - 45:57] apagar,
[45:58 - 45:58] você vai falar assim,
[45:58 - 46:00] nossa, mas...
[46:00 - 46:00] um contato
[46:00 - 46:01] tá com uma informação,
[46:01 - 46:02] o outro
[46:02 - 46:02] tá com outra informação.
[46:04 - 46:05] Você pode vir
[46:05 - 46:06] numa áudica aqui, né?
[46:06 - 46:06] Deixa eu mostrar pra vocês
[46:06 - 46:07] um tropezinho aqui, ó.
[46:10 - 46:11] Não lembro se tá aqui
[46:11 - 46:12] ou se tá no outro lá.
[46:12 - 46:13] Deixa eu ver aqui.
[46:15 - 46:15] Alterar.
[46:17 - 46:18] Trocar dono.
[46:18 - 46:19] Acho que é por dentro
[46:19 - 46:20] aqui do contato.
[46:21 - 46:21] Você pode
[46:21 - 46:22] mesclar, né?
[46:23 - 46:23] Aqui, ó.
[46:23 - 46:24] mesclar contato, ó.
[46:25 - 46:26] Então, eu posso vir aqui
[46:26 - 46:27] buscar lá
[46:27 - 46:28] qual que é o outro
[46:28 - 46:29] duplicado, né?
[46:29 - 46:30] Fazer uma pesquisinha aqui
[46:30 - 46:31] e achar lá
[46:31 - 46:31] o outro
[46:31 - 46:32] luisoec
[46:32 - 46:33] arroba gmail.com
[46:33 - 46:33] lá, por exemplo.
[46:34 - 46:35] E o Maltic vai
[46:35 - 46:37] vai apagar um
[46:37 - 46:38] e pegar a informação
[46:38 - 46:39] desse que ele apagou
[46:39 - 46:41] e colocar nesse outro aqui.
[46:41 - 46:41] Entendeu?
[46:42 - 46:43] Só que depois...
[46:43 - 46:45] Ó, ainda tem essa solução, né?
[46:45 - 46:47] O pior é quando galeta tudo.
[46:47 - 46:48] Agora, quando você tem
[46:48 - 46:50] 500 contatos duplicados,
[46:50 - 46:51] aí...
[46:51 - 46:52] Aí já é diferente, né?
[46:52 - 46:53] Aí já muda muito
[46:53 - 46:54] a história aí, entendeu?
[46:55 - 46:55] Você fala assim, olha,
[46:56 - 46:56] quem que vai apertar
[46:56 - 46:58] o botão 500 vezes ali?
[46:58 - 46:58] Entendeu?
[46:59 - 47:00] Então, assim,
[47:00 - 47:02] é um probleminha aí,
[47:02 - 47:03] tá, gente?
[47:03 - 47:04] Assim, de...
[47:04 - 47:05] Essa questão aqui
[47:05 - 47:07] de você...
[47:07 - 47:09] Deixar que aconteça
[47:09 - 47:10] de duplicar, né?
[47:11 - 47:12] Essa...
[47:12 - 47:13] E não é um bug do mal,
[47:13 - 47:13] tá, gente?
[47:13 - 47:15] É uma questão lógica, né?
[47:16 - 47:17] Dois campos,
[47:17 - 47:18] uma chave composta, né?
[47:18 - 47:19] Eu tenho dois campos chave.
[47:19 - 47:21] Eu preciso sempre informar
[47:21 - 47:22] os dois campos chave, né?
[47:22 - 47:23] Senão ele vai entender
[47:23 - 47:23] mesmo,
[47:24 - 47:24] tecnicamente,
[47:25 - 47:26] tá certo eu ter três contatos,
[47:26 - 47:26] entendeu?
[47:26 - 47:27] Um com telefone,
[47:27 - 47:28] um com e-mail
[47:28 - 47:29] e outro com telefone e e-mail.
[47:30 - 47:31] Eles realmente são diferentes,
[47:31 - 47:31] entendeu?
[47:32 - 47:33] Mas pra mim não,
[47:33 - 47:34] pra mim é o mesmo cara.
[47:34 - 47:34] E aí,
[47:34 - 47:35] o que que eu faço, né?
[47:35 - 47:36] Eu apago qual,
[47:36 - 47:36] entendeu?
[47:37 - 47:37] Então é...
[47:37 - 47:38] É bom, assim,
[47:39 - 47:39] desde o começo
[47:39 - 47:40] vocês entenderem
[47:40 - 47:41] aquela opção ali
[47:41 - 47:43] pra evitar um problema futuro,
[47:44 - 47:44] né?
[47:44 - 47:44] Assim,
[47:44 - 47:46] evitar que...
[47:46 - 47:47] Que o seu mal,
[47:47 - 47:48] que nem falou, né?
[47:48 - 47:49] O seu mal bagunce de vez, né?
[47:50 - 47:51] Porque senão bagunça mesmo.
[47:51 - 47:52] Aí depois se bagunçou,
[47:52 - 47:52] meu amigo.
[47:52 - 47:53] Ou você zera,
[47:54 - 47:55] ou você abraça o problema,
[47:55 - 47:55] entendeu?
[47:57 - 47:58] Pelo jeito não, Débora,
[47:58 - 47:58] viu?
[47:59 - 48:00] Porque, tipo,
[48:00 - 48:01] a pessoa tem que entrar no contato
[48:01 - 48:02] e colocar o outro contato
[48:02 - 48:03] pra poder mesclar.
[48:04 - 48:05] Ô, Débora...
[48:05 - 48:05] Isso no manual.
[48:06 - 48:08] Pra poder, é...
[48:08 - 48:09] Mesclar em massa,
[48:09 - 48:10] tem o Macron do Maltic.
[48:11 - 48:12] É o...
[48:12 - 48:12] O Dedup.
[48:13 - 48:14] Eu acho que tem um...
[48:14 - 48:15] PowerTik.
[48:15 - 48:15] Mário.
[48:16 - 48:17] Aí, tem mesmo, aí.
[48:17 - 48:18] Que legal.
[48:20 - 48:21] Deixa eu só ver aqui se eu tenho.
[48:21 - 48:22] Eu acho que tem um artigo.
[48:24 - 48:26] Mesclando contatos duplicados
[48:26 - 48:26] no Maltic.
[48:28 - 48:30] Só que o problema aqui,
[48:30 - 48:30] ô, Débora,
[48:30 - 48:30] é que assim,
[48:31 - 48:31] eu vou ter que vir aqui
[48:31 - 48:33] nos meus campos, né?
[48:33 - 48:34] E aí eu vou fazer o quê?
[48:34 - 48:36] Eu vou tirar lá o...
[48:36 - 48:38] O segundo campo problemático,
[48:38 - 48:40] que é o segundo campo...
[48:40 - 48:41] Eu deixo só o e-mail mesmo,
[48:41 - 48:42] por exemplo, né?
[48:43 - 48:44] Eu tiro todos os outros campos
[48:44 - 48:46] que sejam chave.
[48:46 - 48:48] Eu tiro a opção dele ser chave, né?
[48:48 - 48:49] Deixo o campo lá,
[48:49 - 48:50] mas eu só desmarco
[48:50 - 48:52] que ele é um campo chave, né?
[48:52 - 48:54] E eu rodo esse comando aqui, ó.
[48:54 - 48:55] No terminal, ó.
[48:55 - 48:56] Aqui, ó.
[48:56 - 48:57] Maltic.contacts.dedup.
[48:58 - 48:59] O que ele vai fazer?
[48:59 - 49:01] Ele vai buscar os seus contatos,
[49:02 - 49:05] vai localizar os repetidos, né?
[49:05 - 49:06] Isso aqui demora um pouco.
[49:06 - 49:06] Viu, gente?
[49:06 - 49:07] Ele vai rodar um por um lá.
[49:08 - 49:09] Ele vai mes...
[49:09 - 49:10] Vamos supor,
[49:10 - 49:12] ele achou uma Débora com o ID1
[49:12 - 49:14] e a Débora com o ID2.
[49:15 - 49:17] Ele vai pegar a Débora com o ID2,
[49:18 - 49:19] vai pegar todos os dados dela,
[49:19 - 49:21] vai salvar no ID1
[49:21 - 49:23] e vai apagar o ID2, entendeu?
[49:24 - 49:29] Mas o ideal é que isso não aconteça.
[49:29 - 49:31] É evitar isso daqui.
[49:31 - 49:32] Mas o mouse tem, sim, Débora,
[49:32 - 49:33] essa opção de você poder fazer em massa, tá?
[49:34 - 49:35] Esse comandinho aqui, ó.
[49:36 - 49:38] Nossa, é, tipo...
[49:38 - 49:40] E vai que não dê muito certo, né?
[49:40 - 49:41] Depois.
[49:44 - 49:45] É complicado isso aqui.
[49:46 - 49:47] Mas é bom, né?
[49:47 - 49:48] É bom saber que tem, né?
[49:48 - 49:49] Desde 2018, ó.
[49:50 - 49:51] Desde 2018,
[49:51 - 49:52] do Maltic 2.14
[49:52 - 49:53] que entrou isso daí.
[49:54 - 49:56] Eles já prevê-lo que isso ia acontecer.
[49:57 - 49:57] Ah,
[49:58 - 50:00] alguém fez isso aí lá, né?
[50:00 - 50:02] Alguém fez e precisou...
[50:02 - 50:04] Precisou corrigir, né?
[50:06 - 50:07] Mas assim, é...
[50:07 - 50:08] É bom, né?
[50:08 - 50:10] O legal do Penserce é isso, né?
[50:10 - 50:10] Assim,
[50:10 - 50:11] alguém teve um problema,
[50:12 - 50:14] o cara tem a possibilidade de vir aqui
[50:14 - 50:15] desenvolver uma solução
[50:15 - 50:16] e falar assim, ó, gente,
[50:16 - 50:17] a partir de hoje esse problema,
[50:18 - 50:19] ele continua sendo um problema,
[50:19 - 50:20] mas tem solução, né?
[50:21 - 50:22] Mas é o que eu falei pra vocês, né?
[50:23 - 50:25] Pra gente escalar o uso da ferramenta,
[50:26 - 50:28] quanto menos problemas a gente causar,
[50:28 - 50:29] é melhor,
[50:29 - 50:31] porque você perde menos tempo, né?
[50:31 - 50:33] Eu converso muito isso com o pessoal aqui
[50:33 - 50:34] das consultorias.
[50:34 - 50:34] Olha, gente,
[50:35 - 50:37] tem diversas maneiras de você fazer as coisas.
[50:37 - 50:39] Se você conseguir fazer as coisas
[50:39 - 50:41] pra fazer uma vez só,
[50:41 - 50:42] você ganha muito tempo.
[50:43 - 50:45] Agora, se você fizer um negócio muito rápido
[50:45 - 50:46] e toda semana você tem que ir ali
[50:46 - 50:47] mexer naquilo,
[50:48 - 50:50] você tá perdendo tempo toda semana, né?
[50:50 - 50:51] Então, assim,
[50:51 - 50:51] ah, Luiz,
[50:51 - 50:53] toda semana eu vou ter que rodar o The Dump lá.
[50:54 - 50:56] Vamos evitar de rodar ele
[50:56 - 50:58] que você vai evitar o problema,
[50:58 - 50:59] você tá economizando tempo aí, entendeu?
[51:00 - 51:01] É igual a filme, né?
[51:02 - 51:03] Grava cena de filme.
[51:03 - 51:05] Quanto menos tempo, melhor, né?
[51:05 - 51:06] Exatamente.
[51:07 - 51:08] Lá rápido fica, ponto,
[51:08 - 51:09] menos gasta.
[51:10 - 51:10] Então, assim,
[51:11 - 51:12] é uma maneira, né?
[51:12 - 51:12] Assim,
[51:12 - 51:14] cada um trabalha de um jeito, né?
[51:14 - 51:16] Mas eu sou fã de trabalhar uma vez só,
[51:17 - 51:17] entendeu?
[51:17 - 51:18] Não, vou fazer uma coisa,
[51:18 - 51:18] vou fazer uma vez só.
[51:19 - 51:19] Ah, Luiz,
[51:19 - 51:21] toda semana tem que ficar corrigindo.
[51:22 - 51:23] O processo tá errado, né?
[51:23 - 51:25] Então, vamos arrumar o processo, né?
[51:25 - 51:26] Se a férmida tem a opção,
[51:26 - 51:27] tem,
[51:27 - 51:29] mas vamos evitar de usar, né?
[51:29 - 51:29] Assim,
[51:29 - 51:31] é igual remédio, né?
[51:31 - 51:33] É melhor a gente evitar pegar o negócio
[51:33 - 51:34] do que tomar o remédio, né?
[51:35 - 51:36] Então, assim,
[51:36 - 51:37] mas tem, né?
[51:37 - 51:38] O malte tem muita correção
[51:38 - 51:39] pra muita coisa, né?
[51:40 - 51:41] Ele mesmo já tenta te ajudar
[51:41 - 51:42] o máximo possível.
[51:43 - 51:43] Mas alguma,
[51:44 - 51:44] vamos posicionar,
[51:44 - 51:45] aquele campinho data
[51:45 - 51:46] que eu falei pra vocês, né?
[51:46 - 51:48] Salvar lá o campo data.
[51:48 - 51:50] E isso aí não tem correção, né?
[51:51 - 51:52] Ah, Luiz,
[51:52 - 51:53] eu salvei um campo data
[51:53 - 51:55] no formato brasileiro,
[51:55 - 51:56] ficou 0000.
[51:57 - 51:58] A correção, pessoal,
[51:58 - 51:58] assim,
[51:58 - 51:59] você vai ter que se conectar
[51:59 - 52:00] no banco de dados,
[52:00 - 52:02] localizar esses registros
[52:02 - 52:03] e rodar um comando
[52:03 - 52:04] no banco de dados
[52:04 - 52:04] pra poder
[52:04 - 52:06] deixar esses registros
[52:06 - 52:06] como nulo.
[52:07 - 52:07] Então,
[52:07 - 52:09] já é bem mais técnico,
[52:09 - 52:10] já é bem mais complicado, né?
[52:11 - 52:11] Então, assim,
[52:11 - 52:13] o ideal mesmo é...
[52:13 - 52:14] Por isso que é bom, né?
[52:14 - 52:15] Assim,
[52:15 - 52:17] explicar esses pequenos detalhes, né?
[52:18 - 52:18] Porque, às vezes,
[52:18 - 52:19] é um pequeno detalhe
[52:19 - 52:21] que causa um problemão ali, né?
[52:22 - 52:23] Depois que já fez
[52:23 - 52:25] a borrada, né?
[52:26 - 52:27] Mas, assim,
[52:27 - 52:28] o bom é saber,
[52:28 - 52:28] Luiz,
[52:28 - 52:29] eu vou evitar o máximo possível
[52:29 - 52:31] porque isso aí, pessoal,
[52:31 - 52:31] é tempo.
[52:31 - 52:32] Imagina assim,
[52:32 - 52:33] você faz um negócio desse
[52:33 - 52:34] no final de semana,
[52:34 - 52:34] por exemplo,
[52:34 - 52:35] tem que esperar
[52:35 - 52:36] segunda-feira
[52:36 - 52:37] pra poder achar alguém
[52:37 - 52:38] pra arrumar
[52:38 - 52:40] ou no meio de um lançamento
[52:40 - 52:41] né?
[52:41 - 52:41] Então, assim,
[52:41 - 52:42] ficar bem atento, né?
[52:42 - 52:44] Assim, vai criando...
[52:44 - 52:45] Criando procedimento
[52:45 - 52:46] pras coisas, né?
[52:46 - 52:47] Criando regrinhas
[52:47 - 52:47] pras coisas
[52:47 - 52:49] e quanto mais você usar,
[52:50 - 52:52] mais você vai lembrar, né?
[52:52 - 52:52] Mais você vai conhecer
[52:52 - 52:53] a ferramenta
[52:53 - 52:55] e vai conhecer também
[52:55 - 52:55] os caminhos
[52:55 - 52:56] que levam você
[52:56 - 52:57] a não cair em cilada, né?
[52:57 - 52:58] Assim,
[52:58 - 53:00] que tem uns buraquinhos
[53:00 - 53:01] pra gente poder
[53:01 - 53:02] trupecar aí no Maltic, né?
[53:03 - 53:03] A gente tem que
[53:03 - 53:06] desviar deles, né?
[53:08 - 53:08] Beleza, pessoal?
[53:09 - 53:09] Então, eu vou encerrar
[53:09 - 53:10] essa aula aqui.
[53:11 - 53:11] Daqui a pouquinho,
[53:11 - 53:12] cinco minutinhos,
[53:12 - 53:13] a gente começa a próxima.
[53:13 - 53:14] A gente tem a aula das três,
[53:14 - 53:14] tá bom?
[53:14 - 53:14] Tá.
[53:15 - 53:16] Tá bom.
[53:16 - 53:16] Dá um tempo
[53:16 - 53:17] pra todo mundo
[53:17 - 53:17] dar um pulo no banheiro
[53:17 - 53:18] e a gente continua aqui.
[53:19 - 53:20] Beleza.
[53:20 - 53:20] Valeu, Luiz.
[53:20 - 53:21] Até daqui a pouco.
[53:21 - 53:22] Valeu.
[53:22 - 53:22] Até daqui a pouco.

---

## 📄 Transcrição Integral Contínua

Então vocês fiquem à vontade para perguntar, para poder comentar, hoje a gente vai continuar falando aqui dos contatos.
Ontem a gente passou na aula aqui, uma visão geral aqui dos contatos, dos campos personalizados, hoje eu vou dar mais um review para vocês aí sobre os tipos de dados, principalmente sobre alguns tipos de campo que tem aqui.
A gente viu que é possível você criar um contato no Mautic e você poder não só utilizar os campos que o Mautic tem por padrão ali, mas você vir aqui e criar o seu próprio campo.
Vai depender da aplicação, cada cliente seu vai ter um campo diferente, mas assim, vai acontecer de você ter que vir aqui e criar um campo.
Ontem eu expliquei também na aula essas opções aqui, hoje eu vou passar um pouquinho a mais com vocês aqui sobre cada um desses campos aqui.
Pessoal, se tiver dúvida, pode perguntar, porque isso aqui é importantíssimo, viu?
Assim, é que nem eu falei para vocês, né?
Muito Mautic dá certo, dá errado por causa do tipo de dado que você escolhe.
Eu falei com vocês ontem do tipo data, né?
O Mautic tem um tipo de campo que fica do tipo data, para armazenar data.
É importante notar, pessoal, que geralmente você vai atualizar esse campo aqui pela API.
Então você vai lá no N2N, vai usar o nodezinho lá do Mautic, vai informar um campo e vai especificar uma data ali.
O que é importante é que nós brasileiros usamos a data num formato que é com barra, né?
Então é dia, mês e ano separado por barra.
O Mautic, ele obriga você a utilizar o formato americano.
Então é ano, mês e dia separado por um traço.
Então é muito importante que vocês, antes de salvar a informação no Mautic, façam essa modificação, essa conversão de data, né?
Pelo N2N dá para fazer isso.
Eu acho que no curso do N2N a gente mostrou como é que faz essa conversão também, né?
E assim, é importante, sabe por quê?
Porque o Mautic vai deixar você salvar a data no formato brasileiro.
E na hora que o Mautic for salvar a informação, o banco de dados não vai aceitar.
Ele vai colocar essa data como 000000.
O que acontece?
Você não consegue editar um contato.
Se algum campo do tipo data estiver como 0000.
Então é um problema que vai gerando problema, que vai gerando problema.
Então assim, o Mautic deveria filtrar isso.
Ele não faz esse trabalho de casa aí de fazer esse filtro, infelizmente, né?
Mas a gente tem que conhecer esse problema dele.
É um problema eterno.
Desde o primeiro Mautic tem isso daí.
E não vejo também uma correção tão logo, né?
Mas sempre que for salvar um campo data, coloque no formato americano.
Se colocar no nosso, vai desencadear um problema aí.
Ele vai aceitar, mas futuramente você vai...
Um problema assim, um contato...
Ele não vai atualizar o contato.
Ele não vai registrar lá uma informação no contato.
Ele vai dar um erro.
Você vai abrir o contato pela interface, ele não vai abrir também.
Ele vai dar com aquele robôzinho.
Uh, quebrei!
Geralmente, quando acontece isso daí, você vai olhar lá.
É campo data que o cara colocou num outro formato, entendeu?
Então assim, é importante, tá, gente?
A gente ter essa noção aí, tá?
Desse tipo de data.
Alguém tem alguma pergunta em relação aqui à data?
Tá tudo certo?
Ó, vou continuar, hein?
Então, fica atento aí quando for salvar uma data no Maltic.
Eu falei também do campo data e hora.
Mesma coisa, né?
Você vai ter que salvar a data e hora.
A data no formato americano, a hora é um formato só que tem.
Então assim, mesma coisa.
Você vai ter que converter essa data do português, do nosso formato brasileiro,
pro formato americano antes de vir aqui salvar.
Senão, de novo, vai dar esse bug que eu falei pra vocês.
Ele vai aceitar a informação errada mesmo, mas vai gerar um problema depois pra você, tá?
Então aí, fica muito atento, tá, gente?
Isso aqui quebra muito o Maltic, viu?
É assim, que nem o Thiago perguntou, né?
Como é que eu descubro, né?
A melhor maneira de você descobrir que tem um contato que tá com um tipo de informação
errada, geralmente é data, é quando você vai abrir o contato e o Maltic não abre o contato.
Ou ele não faz nada, ou ele fica aquele Maltibot, né?
Aquele robozinho roxinho na tela.
Assim, a primeira coisa, a primeira atitude que eu tenho é
vou revisar os campos do tipo data, né?
Pra ver se estão assim mesmo, né?
Então é muito importante, tá, gente?
Você vai evitar muito problema, né?
Acredito eu, com o próximo release aí,
algum dia eles corrigem isso e dão um erro antes de entrar no Maltic, né?
Eu prefiro que ele não deixe eu colocar contato com informação errada
do que ele deixar eu colocar com informação errada e quebrar um monte de coisa depois, né?
É questão de visão da ferramenta mesmo, assim, né?
Hoje ele deixa entrar.
Mas tem que ficar muito atento aí, tá, gente?
Porque isso aqui é uma coisa muito importante.
Alguém tem alguma dúvida?
Pode perguntar aí.
O outro campo que eu comentei ontem é esse cara aqui, né?
Que é o campo número.
Os outros campos, né?
Eu comentei ontem que são campos muito específicos, né?
E dificilmente a gente acaba usando eles, né?
Campo do lock-up, campo de fuso horário, né?
Tem ali, tem ali, mas não são campos aplicáveis no dia a dia aí, né?
Esse campo número aqui é, né?
Porque eu tenho dois tipos de número.
Então, assim, eu posso ter um número inteiro.
O número inteiro, ele tem precisão zero.
Ou seja, ele não tem vírgula.
Ele é um, é dois, é três.
Não é um vírgula alguma coisa.
Ah, Luiz, eu quero gravar um valor monetário.
Eu quero gravar ali um dinheiro.
Então, você pode colocar dois campos de precisão, né?
Que a nossa moeda vai até, né?
Dois campos de precisão.
Então, e você ainda pode colocar para arredondar para baixo ou para cima, né?
Quando tiver a precisão aqui, gente, o arredondamento vai ser praticamente perceptível.
Mas imagina que, se você colocar aqui, por exemplo, arredondar para cima aqui, né?
Para baixo, meio para baixo, meio para cima.
Um vírgula sete, ele converte para dois.
Um vírgula três, ele converte para um, né?
Se for precisão zero aqui, ó.
Agora, caso você coloque precisão, ele vai fazer esse arredondamento no último número, né?
Então, imagina que...
Sabe gasolina?
Você vai no posto e fala assim, gasolina que custa seis e setecentos e noventa e nove, né?
Assim, que é para não pôr oito.
Né, Langston?
Quando eu colocar que é seis e oitenta, eles colocam seis e setecentos e noventa e nove.
Por quê?
Porque na hora de arredondar ali, vai para oito, entendeu?
Então, é uma questão de saber salvar, tá, gente?
Se for salvar um número normal, um número inteiro, precisão zero...
Ah, Luiz, é um número que tem uma fração aqui, um valor monetário.
Você pode pôr aqui até oito, né?
A precisão desse campo.
Pode passar um campo bem preciso mesmo ali, tá?
E entender que caso você for utilizar aquele número inteiro, você pode falar para o malte que sempre ir para cima ou sempre ir para baixo, ou metade para cima, metade para baixo.
Fica aí o seu critério de como que você quer arredondar.
Ah, Luiz, o valor que eu vou salvar aqui, ó, é 2.7.
Então, vai para três.
Ah, é 2.1.
Então, ele fica para dois, né?
Então, fica aí o seu critério.
Pegar, pessoal, essa questão aqui do tipo de dado, dependendo do valor que você vai fazer, ele vai arredondar, né?
E você pode ainda pôr uma precisão aqui.
Campo monetário são sempre dois dígitos, né?
Com exceção do posto de gasolina, que eu vou usar três dígitos.
Vai enganar a gente.
Pessoal, outro tipo de campo importantíssimo que tem no malte que é esse campo seleciona.
A gente conversou ontem, né?
A Rosa estava aqui na aula ontem.
E vai montar um formulário aí e você quer dar opções para a pessoa poder preencher.
A ideia é justamente essa, né?
É você dar a possibilidade da pessoa poder ir ali e preencher.
E você obter informações dela.
Então, imagina lá o custódio.
O custódio vai perguntar assim, ó.
Qual é a sua experiência com automação de marketing?
O cara pode escolher, né?
Não tenho nenhuma.
Eu já sou um ninja.
Eu estou começando agora.
Já trabalho na área há algum tempo.
Ele vai ter que escolher uma, né?
E o malte que permite que você padronize essas opções aí.
Então, você pode vir aqui, por exemplo, no campo selecione e escolher alguns tipos de dados aqui, ó.
O malte que vai mostrar uma legenda, ou seja, o que nós vamos visualizar.
E o valor, que é o que ele vai realmente salvar no banco de dados.
Então, por exemplo, no legenda, geralmente eu vou colocar espaço, acento, né?
Então, por exemplo, só, já sei.
Então, eu tenho aqui um acento no A e eu tenho um espaço.
Agora, aqui no valor, eu posso colocar de preferência, tá, gente?
Sem espaço, sem acento.
Só mesmo letras e números.
Sem acento, sem nenhum tipo de espaço.
Evita colocar ponto.
Pode pôr um tracinho, né?
Você poderia vir aqui e colocar um já, traço sei também, que beleza.
É igual o pseudônimo ali, né?
Isso.
Mesmo padrãozinho do pseudônimo aqui.
Então, assim, por quê?
É só por questão de você organizar bem a informação lá no seu banco de dados, né?
Então, poderia colocar já a ceia aqui com acento?
Pode, não tem problema.
Mas, de preferência, vamos seguir aí uma boa prática
de quando for salvar no banco de dados essas informações,
você salva sem esse espaço aqui.
Então, na interface do mount, que vai ficar assim,
lá no formulário, para a pessoa poder ver, vai ficar assim,
mas internamente, lá dentro do mount, vai ficar assim.
Então, é uma boa prática.
E aí, pessoal, tem duas coisas importantes aqui, né?
Nesse tipo de campo aqui.
Pela API, eu posso preencher esse campo também.
Então, quem usa lá o N2N, o Zap, o Make,
vai perfeitamente poder vir aqui e escolher lá a opção já sei
para esse campo...
É, conhecimento, por exemplo.
O porém, o porém que temos aí,
é que se você criar aqui cinco itens,
vamos supor, já sei, não sei.
Tem aquela velha história, né?
Da programação, né?
Quando eu fiz isso aqui, só eu e Deus sabíamos, né?
Hoje, só Deus sabe.
Então, assim, tem esses dois valores aqui, ó.
Eu venho pela API e coloca um Jamais.
Eu não tenho listado aqui o Jamais.
Então, o Maltic não vai aceitar.
Ele vai dar um erro.
Vai falar, opa, você está informando um valor para esse campo
que não está na lista de valores aceitos.
Então, o Maltic não deixa você bagunçar o seu próprio banco de dados, né?
Por mais que você tente fazer isso pela API.
Então, é importante notar que isso aqui,
ele não deixa você colocar ali, tá?
Então, é bom a gente ficar atento com essa informação aqui.
E isso aqui é ótimo para você poder organizar mesmo, né?
Na hora que você for montar um segmento,
ele já vai listar esses valores para você.
Então, assim, tem muito benefício, tá, gente?
De usar esse daqui.
Você pode vir até aqui, ó, e escolher um valor padrão.
Isso aqui no Maltic é fantástico, né?
De ele deixar um valor padrão.
Então, na hora que eu criar esse campo aqui,
todo mundo vai ter o valor já sei, por exemplo, né?
Então, ah, não, Luiz, eu quero que fique em branco.
Então, beleza.
Então, se a pessoa não responder, eu estou em branco.
E aí, pessoal, eu tenho outro tipo de campo aqui, ó,
que é o mesmo tipinho, que é o selecionar múltiplo.
Mesma coisa, ó, vou pôr um valor aqui nele.
Por exemplo, se eu não sei.
Não sei.
Só que qual a diferença dele?
O selecionar, eu só posso escolher um valor por vez.
Então, eu posso salvar só uma informação no contato.
Nesse cara aqui, eu posso escolher mais de uma.
Eu posso escolher vários.
Então, dependendo do tipo de informação que você quer salvar no Maltic,
esse campo aqui, ele é bem interessante.
Esse tipo de dado aqui, eu sou fã dele, assim, ó.
O Maltic implementou perfeitamente essa questão aí.
Então, assim, imagina, por exemplo, que eu vou montar uma landing page
para um webinar.
E nesse webinar, eu vou falar sobre Maltic, Elementor, N2N,
Metabase e sei lá o que mais.
Então, eu posso montar um formulário, nome, e-mail, telefone,
e posso colocar assim, ó.
No que você tem mais interesse?
E a pessoa pode escolher.
Ah, eu tenho interesse em Maltic e N2N.
Ela pode escolher os dois, né?
Se fosse o campo só selecione,
ela só ia poder escolher um deles, né?
Nesse caso, ela pode escolher quantos ela quiser.
Isso aqui é bom, porque na hora que eu for segmentar,
eu posso segmentar múltiplas opções das pessoas.
Eu quero todo mundo que escolher o Maltic e N2N, né?
Então, assim, o Maltic implementou muito bem implementado
essa questão aqui.
Alguém tem alguma dúvida, algum comentário sobre esse campo aqui?
Essas opções do campo selecionar, selecionar múltiplo?
Esse campo aqui é importante, tá, gente?
Até o momento, nenhuma dúvida.
Show de bola.
Estou ficando com medo, hein?
Estou assustado.
Vocês estão...
É porque, por exemplo, o formulário normal, por exemplo, do...
No Google, você tem essa opção, né?
Essas outras coisas.
Então, já é meio que um padrão.
Só tomar cuidado, né?
Experto, né?
Outro tipo de dado que o Maltic tem aqui é o telefone, né?
Internamente, o Maltic vai salvar o campo como texto.
Só que quando você usar um campo do tipo telefone aqui no Maltic, ele vai aplicar uma validação
no formulário de telefone mesmo.
Então, se a pessoa digitar o número errado, ele não aceita, né?
Só que o que acontece, pessoal, é...
Tem muita gente que tem uma discussão grande em torno disso daí, né?
Será que eu aceito...
Eu deixo a pessoa digitar o telefone lá, o telefone dela, e o Maltic vai lhe dar, né?
E ela é livre para escrever, e eu vou deixar ela escrever errado, e aí eu vou falar para
ela que está errado, ou eu vou usar um campo texto normal e eu vou aplicar uma máscara, né?
Então, conforme ela for digitando, não deixe ela pôr letra, não deixe ela pôr alguma
informação que não possa.
Eu prefiro salvar o telefone como texto normal e aplicar uma data, né?
Aplicar uma máscara, desculpa, no campo, né?
Então, assim, é uma questão...
Se você pôr como telefone o Maltic vai validar, se você colocar como texto, você
tem que validar.
Então, você que decide aí é a melhor alternativa.
Lembrando que a validação do Maltic vai ser essa.
Ele vai deixar a pessoa pôr qualquer coisa nesse campo aí, e depois ele fala que está
errado.
Muita gente, por questões de usabilidade e tudo, até de acessibilidade também, prefere
ajudar a pessoa a digitar, né?
Então, assim, fica a seu critério, tá?
Assim, lembrando que o Maltic faz, dá esse quebra galho pra gente aqui, né?
Deve criar um campinho que ele já vai validar pra você.
E aí fica a seu critério.
Luiz, eu queria pôr máscara.
Então, beleza, melhor.
Eu sou fã de máscara.
Ah, eu vou pôr meu CPF com máscara.
Todo mundo que já digitou o CPF em algum lugar.
Quando você digita, não sabe se você põe um ponto, se você não põe um ponto.
Não é assim?
Você fica meio perdido, né?
Então, quando tem a máscara ali, conforme você vai digitando, ele já vai ajustando
o valor na tela pra você, é muito mais prático, né?
Então, é uma questão aí de...
Acho que eu tô lendo muito aquele livro ali.
Tô ficando meio neurótico essas coisas aí.
Mas é uma questão pra se pensar, tá, gente?
Aqui, ó, temos o campo texto, né?
Então, esse campo texto, até comentei ontem, né?
É um texto livre pra pessoa digitar.
Aqui você vai pedir qualquer informação pra ela poder ir lá e digitar.
Lembrando, pessoal, que tem um limite de 255 caracteres.
Então, não pode ser um textão, né?
O mouse que não vai aceitar, vai dar erro na hora de enviar esse formulário.
Mas, Luiz, eu quero pôr um campo comentário.
Não é texto.
É esse cara aqui, ó.
A área de texto.
O área de texto, ele é um campo que não tem limite.
Quer dizer, até tem, mas são gigas de limite dele.
Então, ali o cara pode pôr um textão.
Um campão tipo Facebook, sabe?
Parágrafos e mais parágrafos.
Então, assim, esse campo, a área de texto, permite que você armazene longos textos do Maltic.
Esse campo aqui, pessoal, tem um truque muito bom que o pessoal faz com ele.
O Maltic 4, né?
Acho que o Maltic 3 colocou essa opção também aqui já.
De você permitir HTML nesse campo.
Então, o que acontece?
Imagina que você quer deixar salvo no Maltic, salvo ali no contato, um snippetzinho, um textinho padrão, já formatado.
Que você pode, por exemplo, incluir no e-mail.
Então, eu criei um campo aqui, por exemplo, chamado, deixa eu pensar aqui, é CTA, Call to Action.
E eu vim aqui, e quando eu for criar o contato, eu peguei lá o contato do custódio.
Eu manualmente fui no custódio, editei o contato e colei lá o HTML.
Então, toda vez que eu mandar um e-mail para o custódio, eu vou usar esse tokenzinho, né?
Do custom field lá, do CTA no e-mail.
E o Maltic, além de colocar ali o meu e-mail normal, vai colocar também sempre esse CTA aí.
Vai injetar mais um HTML que é específico do custódio.
Então, sim, é legal, tá, gente?
Essa questão aqui de você poder utilizar o campo textuário, essa área de texto,
para você poder salvar um HTML pronto ali dentro e você sempre utilizar esse HTML aí nas suas mensagens.
Então, é um truque que se usa muito com esse campo aqui.
Alguém tem alguma dúvida em relação ao campo textuário, testiário, ao campo texto?
Fale agora, ou caso para sempre.
Eu não ouvi isso até hoje.
Posso continuar aqui?
Pode continuar, Luiz.
Não, então tá bom.
Aí, pessoal, então sim, em relação aqui aos tipos de dados, estamos juntos, beleza.
E aqui, mas eu tenho mais informações na hora de criar o campo aqui que eu tenho que ficar atento.
Eu vim aqui, ó, eu posso criar um campo chamado Call to Action.
E o Maltic tem esse cara aqui, ó, pseudônimo.
O que é o pseudônimo?
É o nome do campo que vai ficar salvo no banco de dados do Maltic.
Lá, fisicamente, mesmo no banco de dados.
Então, quando você apertar o botão salvar aqui, o Maltic, nada mais, nada menos, vai dar um alter table.
Ele vai alterar a tabela de leads do Maltic, do banco de dados do Maltic, e vai criar esse campo lá.
E o pseudônimo é o nome que vai dar pra esse campo.
De novo, não pode ter espaço, não pode ter acento, não pode ter ponto, não pode ter traço.
Só pode ter letras, números e underline.
Evitar até número, né, pra esse campo aqui.
Quando você deixa ele em branco, o Maltic vai pegar esse texto aqui, ó, ele vai criar automaticamente pra você o pseudônimo, né?
Então, ele vai pegar esse Call to Action, ele vai pôr tudo em letra minúscula, ele vai pegar esse espaço aqui, ó, vai pôr um underline nele pra mim.
Então, o Maltic já ajuda você, você não precisa necessariamente preencher aqui.
Tem gente que gosta de vir aqui e preencher por questão de organização.
Então, quer mostrar um texto no nome do campo, mas o nome interno lá quer dar um outro nome, né?
Fica a seu critério.
Mas é importante saber pra que que serve esse pseudônimo aqui.
Outra opção interessante aqui, ó, é onde que eu vou posicionar esse campo.
Deixa eu abrir um contato pra vocês verem aqui.
O que que é esse campo aqui, o grupo?
Quando você abre um contato, aqui em cima do, bem escondidinho aqui, né, ó, os caras podiam dar um, aqui, ó, detalhes, tá vendo aqui?
Olha lá, ele vai falar assim, ó, no pessoal aqui não tem nada.
No principal tem alguns campos, no social, olha lá, então assim, ó, quando você escolhe os campos aqui, ó, o Maltic exibe pra você.
Então, eu posso vir aqui, pegar esse Call to Action e colocar ele nesse campo pessoal.
Então, ele vai aparecer pra mim nessa primeira abinha aqui, ó.
Então, assim que eu colocar aqui em detalhes, o Maltic vai mostrar pra mim esse campo que eu tô acabando de criar aqui.
Então, esse grupo nada mais é do que o posicionamento nessas abas, nessas três abas aqui, ó.
Social, principal, pessoal.
Tem o profissional também que não aparece ali, né, mas ele cria pra você o profissional.
É legal, tá, gente?
Vou se organizar isso aí direitinho, tá bom?
Ô Luiz, mas qual que é o objetivo de separar em social, profissional, sendo que é tudo informações do mesmo lead ali, por exemplo?
É só por organização mesmo, sim.
Então, vamos supor assim, ó, o que é o pessoal?
O RG é pessoal?
O CPF é pessoal?
O data nascimento é pessoal?
Principal, por exemplo, que, ó, o principal é o nome, o e-mail, né?
Assim, não tem uma regra pra isso daqui, entendeu não?
É só mesmo pra você poder vir aqui e separar, né?
Vamos supor assim, ó, profissional aqui, por exemplo, ó.
Profissional, você pode criar um campo perguntando qual o número de funcionários na empresa que você trabalha, né?
Vamos supor, qual é o seu cargo, né?
Você pode pôr suas informações num grupo ali chamado profissional.
O Maltic não deixa eu criar grupos ainda, né?
Seria legal eu vir aqui e poder criar meus grupos, né?
Mas é só pra não ficar, assim, uma tripa só, entendeu não?
Tudo numa listagem só.
Entendi.
Mas, por exemplo, essas informações, do jeito que ela tá dividida aí, pessoal, principal, social e dispositivo, por exemplo.
Se precisar mandar essas informações pra o CRM, eu consigo mandar ela separada desse jeito?
Não, quando for mandar, vai mandar tudo de uma vez.
Ele manda tudo de uma vez.
Entendi.
É só mesmo a organização aqui do layout aqui, né?
Da tela, entendeu?
E em todo o campo, pessoal, eu posso pôr um valor padrão também.
Então, em questão ao valor padrão, também gera muita discussão no seguinte.
Quando você não especifica um valor padrão pra um campo,
quando você criar o campo, tá todo mundo com esse campo vazio.
Isso quer dizer, assim, pra quem tá usando o mouse, que assim, a lógica em torno disso significa, assim, ó.
Essa pessoa aqui, ela realmente não preencheu esse campo.
Então, imagina, pessoal, que eu criei um campo do tipo boleano aqui, né?
A gente viu ontem, é um campo lógico, né?
Operador lógico.
Aqui, ó.
Ele é um sim ou ele é um não, certo?
Eu posso vir aqui, ó, nesse campo e colocar um valor padrão nele.
Então, por exemplo, assim, ó.
Um campo chamado possui maltec.
Então, o custódio, ele possui maltec sim ou não?
Ele vai salvar isso no campo.
Porém, eu posso vir aqui, ó, e colocar o nulo.
O nulo não é nem sim e nem não.
Por que eu tenho essa opção aqui, pessoal?
Porque o custódio não me informou isso ainda.
Então, eu posso saber quem foi lá e falou que não tem.
Eu posso vir aqui e saber quem falou que tem.
E quem tiver vazio é que não respondeu ainda.
Então, eu não posso dizer nem que sim, nem que não.
Se vocês pegarem essa questão do valor nulo,
geralmente você usa o valor nulo quando a pessoa não te informou nada mesmo.
Então, você não pode nem assumir que sim, nem assumir que não.
Entenderam essa questão aqui do valor nulo?
Muita gente confunde, gente.
Muita gente confunde o nulo como o não.
Em alguns casos, você pode dizer,
Ah, Luiz, se o cara não respondeu, eu vou dizer que não.
Beleza, é um critério seu.
Mas, geralmente, no banco de dados,
quando está nulo, quando não tem informação,
significa que eu não vou assumir nada.
Nem que sim, nem que não.
Entendeu essa questão, pessoal?
Do nulo?
Sim.
Que é importante, para não confundir.
Às vezes, na hora de você montar um segmento,
você pode pegar gente ali que não deveria estar ali.
Por uma questão lógica mesmo, né?
Assim, vamos supor assim,
Você é aluno? Sim ou não?
E quem está vazio?
Eu vou colocar no segmento ou não?
Eu vou colocar no segmento, eu não sei.
Eles não me responderam ainda.
Agora, você pode pôr no segmento
todo mundo que respondeu não
e todo mundo que for vazio.
Aí, beleza.
É uma questão sua.
Entendeu?
Mas é importante saber que o Maltic
sempre vai ter essa questão aí.
O valor nulo,
ou seja, não sei, não sei,
não posso dizer nada,
e tem o valor preenchido.
Nesse caso do booleano aqui, por exemplo,
o valor preenchido é sim ou não.
Todos os campos do Maltic podem ficar nulos, né?
Então, significa que você realmente não sabe.
Ah, Luiz, eu quero fazer uma campanha
e eu quero perguntar para a minha base inteira.
Então, vamos supor assim,
a Débora, olha a Débora,
eu falo assim,
a Débora, vamos montar uma campanha aqui,
a Sara,
e vamos pesquisar com a galera
se eles já usam o Maltic.
E como que eu vou saber isso daí?
Eu vou pegar todo mundo
que o campo está vazio, né?
Quem respondeu que não,
eu sei que não usa,
quem respondeu que sim,
eu vou saber que usa,
e quem não respondeu,
quem eu não tenho nenhuma resposta,
eu quero saber
se é sim ou se é não.
Pegaram, então, pessoal,
essa questão aqui?
Alguma pergunta?
Não, Luiz, beleza,
aí por enquanto está tranquilo.
Show de bola.
É, por enquanto está tranquilo aqui também.
Beleza.
E aí, eu tenho também essa questão aqui, pessoal,
que também, assim,
são pequenos detalhes,
mas no dia a dia,
quem trabalha com o Maltic
todo dia acaba se irritando,
e acaba se irritando
por não saber que tem como configurar,
principalmente a questão do campo.
Então, lá na primeira aula,
a gente falou, né,
que o Maltic eu posso importar
um contato nele,
a pessoa pode, né,
e por importar, gente,
eu posso subir um arquivo
e eu posso vir eu mesmo aqui
e criar um novo contato, né,
eu venho aqui em contato,
eu vou cadastrar,
adicionar rapidamente,
ela lhe dá uma tela para mim.
Então, eu posso vir aqui, né,
e pôr manualmente a pessoa.
E eu posso vir por API,
por importação manualmente, né,
ou a própria pessoa pode pedir
no formulário, né.
Então, o que acontece, pessoal?
Aqui, por exemplo,
Luiz, o Maltic tem um campo lá
que se chama fax.
Eu não uso fax tem 20 anos,
não quero usar o campo fax.
E esse campo está me incomodando,
porque na hora que eu for listar
campos ali,
ele vai ficar ocupando espaço
que eu não quero.
Você pode vir aqui, ó,
e despublicar o campo.
Despublicar um campo, pessoal,
significa que o valor desse campo
ainda está armazenado
no banco do Maltic,
você não apagou ele,
você não perdeu a informação,
você simplesmente não quer
que ele apareça mais
na interface
para te atrapalhar.
Ah, Luiz,
o Maltic tem lá
redes sociais, fax,
eu não uso nada daquilo.
Você pode perfeitamente
vir aqui e despublicar, né.
Então, você vai
limpar a tela do Maltic,
vamos dizer assim.
Então, o que eu não recomendo
é que você apague,
porque daí,
quando você apaga um campo,
ele também apaga
o campinho da tabela,
aí você perde a informação.
Sem falar que esses campos
do Maltic
são campos padrão aí,
sem ser esses custom fields, né,
o campo que já vem no Maltic,
tipo o campo fax, por exemplo,
o Maltic precisa
que esse campo esteja lá,
porque no código
ele considera
que esse campo existe.
Então, eu,
de preferência,
não apago.
O Maltic não faz
nenhum bloqueio
em relação a isso.
Ele deixa você ir lá
e destruir tudo, entendeu?
O certo seria
não ter a opção
apagar para esses campos,
mas está lá,
a opção apagar.
Então, pelo amor de Deus,
não cliquem lá, tá, gente?
Você pode realmente
quebrar o seu Maltic aí.
Não vá usar o campo?
Vem aqui e despublica.
Agora, os campos
que você criou,
esses você pode apagar,
tendo em mente
que ele vai remover
a informação do Maltic, né?
Você vai perder
aquele campo ali.
Eu aconselho vocês
por um tempo
antes de ir lá e apagar,
vim aqui e despublicar.
Vê mesmo se está tudo certo
e depois você vai lá
e remove.
Pegaram a pessoa?
Então, o que é importante
não apagar campos
do Maltic?
Principalmente os campos
que já vêm nele.
Então, esse publicado aqui,
ele vai te ajudar
nisso daí.
É o mínimo do setup, né?
Dele já, tipo,
isso aqui é obrigatório eu ter.
Se você apagar,
vai dar ae.
Vai dar pau, é.
Ele podia não deixar lá,
entendeu?
Aí, assim,
uma outra opção
que tem aqui, pessoal,
e que gera muito problema
é esse cara aqui, ó.
Obrigatório.
Então,
um campo que é obrigatório,
o Maltic vai validar
esse campo toda vez.
Uma coisa
é eu ir num formulário
e colocar lá
que o nome
é obrigatório
naquele formulário.
Naquele formulário,
o nome é obrigatório.
No restante todo
do Maltic,
não é.
Então, beleza.
Agora,
se eu vier no campo
e colocar que o campo
é obrigatório,
toda vez que eu for
alterar um contato,
criar um contato,
eu vou ter que verificar
se tem o nome.
Senão, ele não salva,
ele não valida.
Então, eu vejo,
às vezes,
eu vejo muito assim,
chega no chat,
a Sara está aí,
a Sara vai me ajudar
com isso daí.
Luiz,
o contato não está editando.
meus contatos
não estão editando.
Primeiro que eu falo
para a senhora,
fala,
Sara,
vá lá e olha
se o campo
está obrigatório.
Porque,
imagina o seguinte,
pessoal,
você importou contatos,
certo?
Eu vim aqui
e importei mil contatos,
sem nome.
Aí,
eu estou de bobeira
lá em casa,
domingão à tarde,
sabe que domingão à tarde,
está todo mundo dormindo?
Você colocou os filhos
para dormir,
a mulher para dormir,
está todo mundo dormindo.
Você fala,
nossa, que maravilha.
O que eu vou fazer?
Eu vou assistir um futebol?
Não,
eu vou mexer
nos campos do Maltic.
E aí,
você vem aqui e fala,
nossa,
cara,
eu quero o nome.
Ah,
não,
eu vou pôr o nome
para um obrigatório.
E aí,
nesse domingo,
coloquei o campo
nome obrigatório.
amanhã,
o meu N2N
vai começar
a dar um monte de erro.
Porque ele vai falar assim,
ó,
Luiz,
eu peguei aqui,
eu tenho um telefone novo
do José,
eu tenho um telefone aqui
novo no contato seu,
e eu fui salvar lá
o telefone
e ele não salvou
porque ele reclamou
que eu não estou informando
o nome do cara.
E o nome do cara,
eu não importei o nome,
o N2N
não está enviando o nome,
então ele não deixa
salvar o telefone.
Entendeu o problema?
Então, assim,
campo obrigatório,
gente,
eu prefiro que vocês
só utilizem
campo obrigatório
quando você tem, assim,
certeza mesmo
do que estão fazendo.
Geralmente dá problema,
né,
geralmente dá problema,
porque algum contato
ou outro não vai ter.
Eu tenho no meu mouth
que vários contatos
que não tem nome.
Às vezes o pessoal
vem aqui e põe um campo CPF
e põe o CPF
como obrigatório.
Então, assim,
a partir do momento
que você faz isso daí,
toda vez que você for
apertar um botão salvar
ou atualizar um contato,
se o cara não tem o CPF lá,
o Maltic não completa a operação.
Às vezes não manda e-mail,
às vezes trava a campanha,
às vezes para tudo,
pode ser.
Então, assim,
tenha uma convicção,
tá,
não, Luiz,
esse cara,
esse campo aqui,
realmente,
se não tiver esse campo,
eu prefiro mesmo
que o Maltic
não faça nada com o cara,
porque ele precisa
ter esse campo aqui.
Aí já é outra história.
Entendeu ou não?
agora,
no geral,
evitar de marcar
um campo obrigatório,
né?
Marca como obrigatório
nos seus formulários,
tudo,
mas internamente
no Maltic,
deixa esse campo livre,
porque senão pode
causar um problema
que você não está enxergando
ali o problema,
mas o problema
está acontecendo ali.
Pegaram, pessoal,
essa parte do obrigatório?
Alguém tem alguma dúvida?
Alguma pergunta?
Algum comentário?
Então,
eu vou continuar aqui,
hein?
Aí eu tenho aqui,
ó,
essas duas opções,
né?
Visível em formulários
e visível em formulários
simples, né?
Esse formulário simples
aqui, ó,
é esse cara aqui, ó,
adicionar rapidamente.
Então,
imagina que
você trabalha
numa academia
e a sua academia
já é uma academia
moderna.
Quando você entra lá
para se cadastrar,
a menina pega
e fala com você assim,
ah, Luiz,
qual que é?
Miguel,
qual que é o seu nome mesmo?
Ela está aqui, ó,
com formulário aberto, né?
Ah,
o meu nome é Luiz,
Luiz Eduardo,
Oliveira Fonseca,
beleza.
Deixa eu marcar
o seu telefone aqui,
daí ela vem aqui
e printa o meu telefone.
Qual que é?
Você tem e-mail?
Tem,
ela vem aqui
e informa o meu e-mail.
Só que pode ver, pessoal,
que o Mautico,
ele vai mostrar
alguns campos aqui, ó,
que ela não quer,
ela não quer que esse
e-mail correto,
que é campo customizado aqui,
esse e-mail score,
ela não quer que isso aqui,
isso aqui atrapalha ela.
E aqui, ó,
o telefone não está,
tá vendo?
Ela precisa do telefone.
Então,
é esse cara aqui, ó,
é só você vir aqui
e habilitar esse
visível e formulário simples.
Então,
eu posso criar esse campo
possui Mautico,
eu preciso marcar não aqui, ó.
Oi?
É, não,
agora voltou a tela,
que a tela demorou
para aparecer aqui.
Voltou aí?
Voltou.
Então,
se eu marcar...
Deu um pouquinho,
deu uma like down.
Ah, não,
beleza.
Se eu marcar não aqui, ó,
ele não é visível
em formulário simples,
esse campo existe no Mautico,
só que a hora que eu clicar
nesse campo aqui, ó,
nesse botãozinho
de adicionar rapidamente,
esse campo não vai aparecer aqui.
Beleza?
Então,
é importante ter isso em mente,
tá, gente?
É só aqui que ele aparece.
Agora,
tem alguns casos
que você fala assim,
ó,
Luiz,
eu vou criar um campo aqui
e esse campo
eu só vou alimentar ele
por API.
E para evitar problema,
para evitar de alguém
por engano
colocar esse campo
no formulário,
você pode vir aqui, ó,
e marcar assim, ó,
esse campo não é visível
em formulários.
Então,
a hora que eu for criar
um formulário no Mautico,
eu vou adicionar
um campo,
esse campo aqui
não vai aparecer
na listagem lá.
São mecanismos,
pessoal,
para você poder evitar
problemas, né?
Então,
se é um campo de controle,
é um campo que
algum outro sistema
vai alimentar
ou manualmente
você vai editar
o contato
e preencher,
você vai falar,
Luiz,
eu não quero correr risco
de algum consultor aqui,
alguma pessoa
que está trabalhando
aqui no marketing,
colocar esse campo
no formulário.
Então,
você pode vir aqui
e marcar, né?
Não é visível
nesse formulário,
adição rápida
e ele também
não está disponível
para um formulário.
O campo existe,
funciona,
mas ele vai ser alimentado
por outro caminho aí
que não é o formulário.
Pegaram, pessoal,
essa questão também aqui?
e também tem a opção
de um campo
se ele está disponível
em segmento ou não.
Então,
você pode ter um campo
no Maltic
e falar assim,
Luiz,
esse campo aqui,
eu não quero que ninguém
segmente por esse campo aqui.
Ele é um campo interno aqui,
mas eu não vou usar
para segmentação.
Por que isso, pessoal?
Porque chega uma hora
que você está com 80 campos
no Maltic
que até você achar
o campo que você quer lá
demora muito.
Então, assim,
esses campos
que você não vai utilizar
em segmento,
você não vai usar
em formulário,
só o fato
de você pedir para o Maltic
não exibir ele lá
ajuda você a gerenciar
melhor a ferramenta.
Entendeu?
A evitar erro,
algum problema,
entendeu?
Então, assim,
são boas práticas
que ajudam vocês
a trabalhar melhor
com a ferramenta.
Por que eu vou usar?
Eu posso vir aqui,
por exemplo,
e ocultar o campo fax.
Ou eu despublico ele,
ou eu marco
que não está disponível
em segmento,
não está disponível
em formulário.
Então, se o campo fax
funciona no Maltic,
porém,
eu não vou ver ele
mais em lugar nenhum.
Entendeu?
Por quê?
Porque eu não vou usar.
Por que ele vai ocupar
espaço na minha listinha lá?
Entendeu?
Então, assim,
é uma questão mais assim.
Para quem usa no dia a dia,
faz toda a diferença daqui.
A gente percebe
que o cara fica felizão
quando você vai lá
e tira aquele campinho
que ele não usa.
E só fica lá mesmo
o que é de uso dele, né?
É uma boa prática
isso daí, tá, gente?
Então, o Maltic
permite que você faça isso daí.
E aí, temos o
publicamente atualizável.
Se tem um campo
que vocês podem marcar aqui,
é o campo e-mail.
Deixa eu ver o meu
como é que tá aqui, ó.
Esse Maltic
meu de teste aqui, ó.
Campo e-mail.
Tá aqui, ó.
Ele fica vermelhinho
na listagem, ó.
Tá aqui, ó.
Publicamente atualizável.
Tá vendo aqui?
O que que é o legal
desse campo aqui, ó.
Publicamente atualizável.
O tracking do Maltic,
o pixel que você põe
no site pra rastrear,
quando você marca um campo,
o campo e-mail,
como publicamente atualizável,
assim que...
Imagina uma pessoa
que eu não tenho
era no Maltic.
Então, eu tenho aqui
o meu app
powertic.com.
Entrou alguém lá
e se cadastrou.
Lá no meu código,
no meu Maltic,
eu passo o e-mail
da pessoa que tá logada
pro tracking do Maltic.
Então, eu forço ali
o e-mail.
Se esse cara
não existe no meu Maltic
e esse campo
tá como sim,
o Maltic vai criar
o contato pra mim.
Então, eu não inseri
o cara pela API,
não inseri o cara
pelo formulário,
não inseri o cara
manualmente,
nem por T.E.
Ele entrou pelo tracking.
E o melhor,
não só o campo e-mail,
tá aí?
Imagina um contato
que você já tem
e lá no tracking, né?
A gente vai ver isso aqui
no módulo de tracking
avançado.
Você pode passar
pro Maltic
e outros campos,
outros custom fields.
Então, você pode...
Na hora que você vai
registrar lá
o page hit, né?
Que o cara visitou
a página tal,
você pode passar
o e-mail dele,
o nome dele.
E todos os campos
que forem publicamente
atualizáveis,
o Maltic vai atualizar
o campo do contato.
Então, é uma maneira
a mais que ele tem
pra você poder fazer
esse tipo de operação, né?
Você manter ali
em dia o seu contato.
Pegaram, pessoal,
essa parte aqui?
De você poder
atualizar os dados
de contato
pelo tracking
do Maltic?
Muito usado
assim em e-commerce,
em área de membros, né?
Então, o cara foi lá,
mudou o nome dele.
Próxima página
que ele visitar,
o Maltic vai enviar
isso aí pelo tracking,
não é pela API.
Entenderam isso aqui?
Posso continuar?
Pode!
Manda bala, Luiz!
Manda bala!
E temos aqui o grande vilão,
que é o último campinho aqui,
que é o identificador único.
Assim como o campo obrigatório,
ele é um grande causador
de problemas do Maltic.
Por padrão, pessoal,
o Maltic vai deixar o e-mail
como identificador único.
Esse cara aqui
que eu falei pra vocês ontem
sobre chave.
Lembra que a gente viu
nas configurações do Maltic?
Lá, quando foi importar o contato,
ele vai usar o E
ou vai usar o O.
Então, imagina que eu peguei
o campo telefone
e coloquei o campo telefone
como o identificador único.
Na hora que eu for salvar o Luiz
e eu informar o telefone do Luiz,
o Maltic vai verificar
primeiro se existe
e opa, achou o Luiz aqui.
Ao invés de criar um novo Luiz,
ele já usa o Luiz que existe.
O mesmo vale pro campo e-mail.
Se eu for na configuração
que a gente viu lá
e marcar como E,
na opção End,
na Ue,
eu vou ter que sempre especificar
o e-mail e o telefone
desse contato
pra que o Maltic não duplique.
Porque se eu passar,
ele tem o contato
com o e-mail e o telefone preenchido.
A hora que eu especificar
só o e-mail,
só o e-mail é diferente
de e-mail e telefone preenchido.
Ele vai criar um outro contato.
Na hora que eu especificar
só o telefone,
ele vai falar assim,
só com o telefone eu não tenho.
Ele vai criar um terceiro contato.
Então, eu vou ter o Luiz
com nome,
com e-mail e telefone.
Eu vou ter o Luiz
só com telefone.
E eu vou ter o Luiz
só com e-mail.
Então, eu vou ter
três contatos Luiz
na minha base.
Isso aí dá uma dor de cabeça
terrível, né, gente?
Então, assim,
de novo, né,
é muito desaconselhável
você criar um identificador único
a não ser que seja
uma regra de negócio,
seja obrigatório mesmo.
né, mas geralmente
em ferramentas de marketing
é o e-mail
que é o identificador único
do cara, né?
Não existem duas pessoas
com o mesmo adereço de e-mail,
né?
Então, assim,
já é mais do que o suficiente
o campo e-mail
pra ele ser um identificador único, né?
Então,
mas não sei pra vocês,
a não ser que vocês tenham certeza
que vocês nunca vão importar
um cara,
nunca vão salvar pela API
um cara que não vai ter o,
assim,
com um desses caras,
esses campos vazios, né?
Agora, Luiz,
eu não tenho como garantir, Luiz,
que em todo formulário
o cara vai ter que pôr o nome,
o e-mail e o telefone dele
em todos,
se ele colocar,
se um formulário
ele não colocar,
duplicou o cara,
entendeu?
Então,
é recomendado, pessoal,
ficar muito atento
com isso daqui, tá?
O identificador único
tenha plena certeza
do que você está fazendo.
Entendeu também
essa parte aqui?
Olha, olha, hein?
Tudo certinho?
Alguém quer fazer
algum comentário
antes da gente
ir pra próxima aula
daqui a pouquinho?
Sem comentários.
Essa rendeu,
essa rendeu, hein, pessoal?
Essa aula rendeu.
Essa foi rápida, né?
Porque a ideia
é essa mesmo, né?
Assim,
é...
Explicar pra vocês aqui
essa questão
dos contatos, né?
Isso aqui é importante
porque eu falei pra vocês.
O tipo de dado, né?
O tipo de informação
é muito importante, né?
E a questão do...
Como organizar aqui, né?
Qual grupo colocar,
qual opção do ônibus
utilizar.
Essas opções de campos
também são importantes
porque atrapalham.
A gente tem maldito
que tem 100 campos.
Quando você chega
num maldito
que tem muito campo,
você fala assim,
olha,
eu vou começar a tirar
esses campos
que eu não uso
pra não atrapalhar
ali o dia a dia
porque senão
fica uma lista infinita.
atrapalha mesmo
você utilizar, né?
E como geralmente
as pessoas estão
com press,
quer fazer rápido,
é sempre bom
deixar mesmo ligado,
habilitado
só o que tá usando mesmo, né?
Evitar de...
desperdiçar ali
recurso, né?
Então é importante
saber disso aqui, né, gente?
Bom,
tanto faz
se for um malte
pequeno,
malte grande.
Isso aqui é importante.
O tipo de dado
e você poder
verificar
se tá disponível
o segmento,
tá disponível
o formulário, né?
se é um identificador único,
se eu posso atualizar
esses dados
pelo tracking
do malte, né?
Tudo isso aqui
é importante, né?
Às vezes, pessoal,
se eu tenho muito cliente,
o meu malte mesmo,
uma das fontes
que eu tenho
de contato aí
é o meu app, né?
E assim,
ali a pessoa logou
o próprio tracking
do malte
e cria pra mim
um contato, né?
Eu não preciso
nem chamar a API
nem fazer nada.
O próprio pixel ali
pra registrar
as páginas visitadas
já manda o nome
e o e-mail
da pessoa.
Então, assim,
é uma maneira
que você tem
de economizar
um acesso
de API, né?
E já que você
tá usando o tracking
já usa
essa mesma requisição
aí pra também
alimentar o contato, né?
É um truquezinho
que tem ali.
Nem todo mundo usa, né?
Mas é legal usar
isso daí.
É uma...
É bom vocês entenderem
também que tem
essa opção, né?
Nem...
E é aqui
que você vai ter
que habilitar ali, né?
Publicamente atualizado.
Beleza, pessoal?
Oi, Luiz.
A questão é, tipo,
começar a entrada
logo certo, né?
E se começar
errada,
a entrada, pronto.
Bagunça tudo.
Bagunça tudo.
Vou levar vocês.
Contato duplicado,
que é o caso aqui
do...
Você criar mais
de um edificador único
é uma dor de cabeça
porque você vai
começar a mandar
e-mail pro Luiz
duas vezes.
Na hora de você
apagar,
você vai falar assim,
nossa, mas...
um contato
tá com uma informação,
o outro
tá com outra informação.
Você pode vir
numa áudica aqui, né?
Deixa eu mostrar pra vocês
um tropezinho aqui, ó.
Não lembro se tá aqui
ou se tá no outro lá.
Deixa eu ver aqui.
Alterar.
Trocar dono.
Acho que é por dentro
aqui do contato.
Você pode
mesclar, né?
Aqui, ó.
mesclar contato, ó.
Então, eu posso vir aqui
buscar lá
qual que é o outro
duplicado, né?
Fazer uma pesquisinha aqui
e achar lá
o outro
luisoec
arroba gmail.com
lá, por exemplo.
E o Maltic vai
vai apagar um
e pegar a informação
desse que ele apagou
e colocar nesse outro aqui.
Entendeu?
Só que depois...
Ó, ainda tem essa solução, né?
O pior é quando galeta tudo.
Agora, quando você tem
500 contatos duplicados,
aí...
Aí já é diferente, né?
Aí já muda muito
a história aí, entendeu?
Você fala assim, olha,
quem que vai apertar
o botão 500 vezes ali?
Entendeu?
Então, assim,
é um probleminha aí,
tá, gente?
Assim, de...
Essa questão aqui
de você...
Deixar que aconteça
de duplicar, né?
Essa...
E não é um bug do mal,
tá, gente?
É uma questão lógica, né?
Dois campos,
uma chave composta, né?
Eu tenho dois campos chave.
Eu preciso sempre informar
os dois campos chave, né?
Senão ele vai entender
mesmo,
tecnicamente,
tá certo eu ter três contatos,
entendeu?
Um com telefone,
um com e-mail
e outro com telefone e e-mail.
Eles realmente são diferentes,
entendeu?
Mas pra mim não,
pra mim é o mesmo cara.
E aí,
o que que eu faço, né?
Eu apago qual,
entendeu?
Então é...
É bom, assim,
desde o começo
vocês entenderem
aquela opção ali
pra evitar um problema futuro,
né?
Assim,
evitar que...
Que o seu mal,
que nem falou, né?
O seu mal bagunce de vez, né?
Porque senão bagunça mesmo.
Aí depois se bagunçou,
meu amigo.
Ou você zera,
ou você abraça o problema,
entendeu?
Pelo jeito não, Débora,
viu?
Porque, tipo,
a pessoa tem que entrar no contato
e colocar o outro contato
pra poder mesclar.
Ô, Débora...
Isso no manual.
Pra poder, é...
Mesclar em massa,
tem o Macron do Maltic.
É o...
O Dedup.
Eu acho que tem um...
PowerTik.
Mário.
Aí, tem mesmo, aí.
Que legal.
Deixa eu só ver aqui se eu tenho.
Eu acho que tem um artigo.
Mesclando contatos duplicados
no Maltic.
Só que o problema aqui,
ô, Débora,
é que assim,
eu vou ter que vir aqui
nos meus campos, né?
E aí eu vou fazer o quê?
Eu vou tirar lá o...
O segundo campo problemático,
que é o segundo campo...
Eu deixo só o e-mail mesmo,
por exemplo, né?
Eu tiro todos os outros campos
que sejam chave.
Eu tiro a opção dele ser chave, né?
Deixo o campo lá,
mas eu só desmarco
que ele é um campo chave, né?
E eu rodo esse comando aqui, ó.
No terminal, ó.
Aqui, ó.
Maltic.contacts.dedup.
O que ele vai fazer?
Ele vai buscar os seus contatos,
vai localizar os repetidos, né?
Isso aqui demora um pouco.
Viu, gente?
Ele vai rodar um por um lá.
Ele vai mes...
Vamos supor,
ele achou uma Débora com o ID1
e a Débora com o ID2.
Ele vai pegar a Débora com o ID2,
vai pegar todos os dados dela,
vai salvar no ID1
e vai apagar o ID2, entendeu?
Mas o ideal é que isso não aconteça.
É evitar isso daqui.
Mas o mouse tem, sim, Débora,
essa opção de você poder fazer em massa, tá?
Esse comandinho aqui, ó.
Nossa, é, tipo...
E vai que não dê muito certo, né?
Depois.
É complicado isso aqui.
Mas é bom, né?
É bom saber que tem, né?
Desde 2018, ó.
Desde 2018,
do Maltic 2.14
que entrou isso daí.
Eles já prevê-lo que isso ia acontecer.
Ah,
alguém fez isso aí lá, né?
Alguém fez e precisou...
Precisou corrigir, né?
Mas assim, é...
É bom, né?
O legal do Penserce é isso, né?
Assim,
alguém teve um problema,
o cara tem a possibilidade de vir aqui
desenvolver uma solução
e falar assim, ó, gente,
a partir de hoje esse problema,
ele continua sendo um problema,
mas tem solução, né?
Mas é o que eu falei pra vocês, né?
Pra gente escalar o uso da ferramenta,
quanto menos problemas a gente causar,
é melhor,
porque você perde menos tempo, né?
Eu converso muito isso com o pessoal aqui
das consultorias.
Olha, gente,
tem diversas maneiras de você fazer as coisas.
Se você conseguir fazer as coisas
pra fazer uma vez só,
você ganha muito tempo.
Agora, se você fizer um negócio muito rápido
e toda semana você tem que ir ali
mexer naquilo,
você tá perdendo tempo toda semana, né?
Então, assim,
ah, Luiz,
toda semana eu vou ter que rodar o The Dump lá.
Vamos evitar de rodar ele
que você vai evitar o problema,
você tá economizando tempo aí, entendeu?
É igual a filme, né?
Grava cena de filme.
Quanto menos tempo, melhor, né?
Exatamente.
Lá rápido fica, ponto,
menos gasta.
Então, assim,
é uma maneira, né?
Assim,
cada um trabalha de um jeito, né?
Mas eu sou fã de trabalhar uma vez só,
entendeu?
Não, vou fazer uma coisa,
vou fazer uma vez só.
Ah, Luiz,
toda semana tem que ficar corrigindo.
O processo tá errado, né?
Então, vamos arrumar o processo, né?
Se a férmida tem a opção,
tem,
mas vamos evitar de usar, né?
Assim,
é igual remédio, né?
É melhor a gente evitar pegar o negócio
do que tomar o remédio, né?
Então, assim,
mas tem, né?
O malte tem muita correção
pra muita coisa, né?
Ele mesmo já tenta te ajudar
o máximo possível.
Mas alguma,
vamos posicionar,
aquele campinho data
que eu falei pra vocês, né?
Salvar lá o campo data.
E isso aí não tem correção, né?
Ah, Luiz,
eu salvei um campo data
no formato brasileiro,
ficou 0000.
A correção, pessoal,
assim,
você vai ter que se conectar
no banco de dados,
localizar esses registros
e rodar um comando
no banco de dados
pra poder
deixar esses registros
como nulo.
Então,
já é bem mais técnico,
já é bem mais complicado, né?
Então, assim,
o ideal mesmo é...
Por isso que é bom, né?
Assim,
explicar esses pequenos detalhes, né?
Porque, às vezes,
é um pequeno detalhe
que causa um problemão ali, né?
Depois que já fez
a borrada, né?
Mas, assim,
o bom é saber,
Luiz,
eu vou evitar o máximo possível
porque isso aí, pessoal,
é tempo.
Imagina assim,
você faz um negócio desse
no final de semana,
por exemplo,
tem que esperar
segunda-feira
pra poder achar alguém
pra arrumar
ou no meio de um lançamento
né?
Então, assim,
ficar bem atento, né?
Assim, vai criando...
Criando procedimento
pras coisas, né?
Criando regrinhas
pras coisas
e quanto mais você usar,
mais você vai lembrar, né?
Mais você vai conhecer
a ferramenta
e vai conhecer também
os caminhos
que levam você
a não cair em cilada, né?
Assim,
que tem uns buraquinhos
pra gente poder
trupecar aí no Maltic, né?
A gente tem que
desviar deles, né?
Beleza, pessoal?
Então, eu vou encerrar
essa aula aqui.
Daqui a pouquinho,
cinco minutinhos,
a gente começa a próxima.
A gente tem a aula das três,
tá bom?
Tá.
Tá bom.
Dá um tempo
pra todo mundo
dar um pulo no banheiro
e a gente continua aqui.
Beleza.
Valeu, Luiz.
Até daqui a pouco.
Valeu.
Até daqui a pouco.
