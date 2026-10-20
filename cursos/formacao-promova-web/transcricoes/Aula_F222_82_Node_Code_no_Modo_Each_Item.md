---
tipo: transcricao-aula
curso: Formação - Promova Web
especialista: Luiz Eduardo Oliveira Fonseca (Promovaweb)
modulo: "03. Integração N8N"
submodulo: "7 Trabalhando com Node Code no N8N (Módulo Básico)"
tag: "#F222"
message_id: 224
tamanho_mb: 88.18
atualizado: 2026-10-19
---

# #F222 82. Node Code no Modo Each Item

- **Curso:** [[cursos/formacao-promova-web/CURSO|Formação - Promova Web (Luiz Eduardo Fonseca)]]
- **Módulo:** `03. Integração N8N` | **Submódulo:** `7 Trabalhando com Node Code no N8N (Módulo Básico)`
- **Tamanho do Arquivo Original:** `88.18 MB`
- **Cérebro de Referência:** [[cerebros_referencias/Luiz_Eduardo_Promovaweb/PERFIL_E_FRAMEWORKS|Dossiê Promovaweb]]
- **Voltar ao Índice:** [[cursos/formacao-promova-web/00_INDICE_FORMACAO_PROMOVA_WEB|Índice de Aulas]]

---

## ⏱️ Transcrição Detalhada com Carimbos de Tempo

[00:00 - 00:19] Estou continuando. Nesse workflow aqui, e eu vou deixar esse workflow disponível para vocês na página da aula, eu vou mostrar como que vocês podem utilizar o Node Code no modo Function Item.
[00:19 - 00:37] E aqui é importante vocês entenderem o que eu estou dizendo em relação a Function Item. A gente já conversou em outras aulas, o modo como os Nodes funcionam, que ele vai processar tudo, depois que ele processou tudo, ele imputa tudo isso no próximo Node.
[00:37 - 00:47] Então eu tenho 50 mil itens aqui, ele vai processar os 50 mil itens e aí ele vai inserir esses 50 mil itens de uma vez no próximo Node. É assim que ele funciona.
[00:49 - 01:02] Como eu estou trabalhando com código e aí eu vou fazer muito mais operações do que normalmente eu faria dentro de um Node, e caso eu utilize também mais bibliotecas, mais processamento de dados,
[01:03 - 01:12] quando você usa ele no modo Function Item, ele vai rodar as operações para cada um dos registros que está entrando no Node.
[01:12 - 01:20] Então se eu tenho lá 50 mil itens entrando, ele vai rodar essas funções aqui para cada um desses itens.
[01:20 - 01:26] Aí eu consigo ter um desempenho muito melhor, eu estresso muito menos do meu servidor, né?
[01:26 - 01:29] É importante que vocês tenham isso em mente, né?
[01:29 - 01:36] Que vocês vão desafogar muito o servidor usando dessa maneira aqui e é o modo mais recomendado de uso, tá?
[01:37 - 01:42] Apesar de você poder utilizar o Node Function, daqui a pouco eu vou explicar para vocês o que ele faz, né?
[01:42 - 01:50] Esse modo Function Item, ele é o mais recomendado e é o que geralmente você vai utilizar mesmo no seu dia a dia.
[01:51 - 01:55] Nesse workflow aqui, a única coisa que eu fiz foi simular um dataset, né?
[01:55 - 02:01] Quando ele não tem ainda um Node que facilite essa simulação aí de dataset, né?
[02:01 - 02:06] Poderia até usar o Customer Data Store ali, mas eu optei por usar esse cara aqui.
[02:08 - 02:13] Então eu fiz mais dois nodes aqui para vocês entenderem como é que ele funciona.
[02:14 - 02:21] A primeira coisa que você tem que observar para usar ele no modo Function Item é que é o modo de execução dele.
[02:21 - 02:22] Então ele tem dois modos, né?
[02:23 - 02:25] Ele vai rodar uma vez para cada item.
[02:26 - 02:30] Então para cada item que está aqui, entrou o Luiz na nota 10.
[02:30 - 02:33] Ele vai processar esse código aqui e vai jogar o Luiz para cá.
[02:34 - 02:37] Vai vir a Grazi, vai processar esse código aqui e jogar para cá.
[02:37 - 02:42] Esse vai ser o modo de operação no modo Once for Each Item, tá bom?
[02:42 - 02:46] Então esse modo aqui é o modo Function Item dele, tá bom?
[02:47 - 02:51] Então por isso que ele é otimizado, ele não vai pegar tudo uma vez.
[02:51 - 02:55] Ele vai pegar um por um, roda e joga no Output, tá?
[02:55 - 02:57] Então é importante ter essa noção, tá gente?
[02:57 - 03:03] Que é assim que ele funciona, porque isso aí muda muito o modo como eu vou trabalhar a informação aqui dentro, inclusive.
[03:04 - 03:09] Por eu estar utilizando o modo Function Item, um item por vez,
[03:10 - 03:13] aqui dentro dessa área de código, né?
[03:14 - 03:17] Eu vou poder utilizar, nas minhas variáveis aqui no meu código,
[03:18 - 03:20] eu vou poder referenciar diretamente o item.
[03:22 - 03:24] Então como ele está usando dessa maneira de Each Item aqui,
[03:25 - 03:28] quando eu for utilizar, por exemplo, aqui ó, o Input,
[03:29 - 03:33] dentro do Input vai estar esse item aqui.
[03:34 - 03:39] Então, olha como é que mudou em relação ao que eu tinha com o Node Function Item.
[03:39 - 03:41] Quem lembra do Node Function Item?
[03:41 - 03:46] Lá quando você ia buscar, por exemplo, o nome, a variável nome dentro de um JSON,
[03:47 - 03:49] você usava item.nome.
[03:50 - 03:51] No Function Item era assim que funcionava.
[03:52 - 03:52] Agora não.
[03:53 - 03:54] Agora eu tenho que vir no Input,
[03:56 - 03:58] item.json.nome.
[03:58 - 04:06] Então ficou um pouquinho mais, ficou um pouco maior aqui a minha linha de código, tá?
[04:06 - 04:09] A explicação que eles deram foi a seguinte, né?
[04:09 - 04:11] De trabalhar assim, te dar poder de trabalho.
[04:11 - 04:13] E realmente, né?
[04:13 - 04:16] Assim, muito mais poderoso trabalhar assim,
[04:16 - 04:18] apesar de parecer uma linha grande, não é.
[04:18 - 04:21] Assim, tranquilo, é que no outro a linha é menor ainda, né?
[04:21 - 04:23] Mas eu tenho muito mais flexibilidade aqui, gente.
[04:23 - 04:27] E é importante observar que essa flexibilidade que eles nos dão
[04:27 - 04:31] permite que você trabalhe melhor, que você faça mais coisas aqui dentro, né?
[04:32 - 04:35] Então, vai assustar um pouco de início?
[04:35 - 04:36] Talvez sim.
[04:36 - 04:37] Para quem nunca viu, beleza.
[04:37 - 04:41] Mas para quem já utilizou e usa bastante o Function Item,
[04:41 - 04:43] vai sentir um pouco a diferença, tá?
[04:43 - 04:45] Então, por exemplo, para eu poder pegar o nome aqui,
[04:45 - 04:46] vai ter que ser Input.
[04:46 - 04:49] Tem que pôr esse cifrãozinho aqui.
[04:49 - 04:50] Item.json.nome.
[04:51 - 04:55] Se eu só escrever o cifrãozinho aqui, ó, ele já me dá...
[04:55 - 04:58] E aqui é legal ver esse autocompletar dele, né?
[04:58 - 05:00] Fantástico esse autocompletar dele.
[05:00 - 05:04] Ele me dá as opções que eu tenho dentro desse contexto aqui
[05:04 - 05:09] do Node Code rodando no modo ish item, né?
[05:09 - 05:10] O antigo Function Item.
[05:11 - 05:14] Então, eu posso referenciar outros Nodes, né?
[05:15 - 05:18] O Input, ele está o que está entrando no Node, né?
[05:18 - 05:20] Que são ali nome e nota.
[05:20 - 05:22] Ah, Luiz, mas eu quero buscar um Node anterior.
[05:23 - 05:25] Ele já me dá aqui pronto já, né?
[05:25 - 05:27] Então, facilitou demais isso daqui.
[05:28 - 05:31] A gente não tinha isso nem no Function, nem no Function Item.
[05:31 - 05:32] Desse modo aqui, né?
[05:32 - 05:37] Então, aqui, ponto para eles por colocarem esse cara aqui para a gente, né?
[05:38 - 05:42] Além disso, de eu poder ter essa referência,
[05:42 - 05:44] ele já mostra, inclusive, outras variáveis
[05:44 - 05:47] que sempre estiveram disponíveis aí no Node.ioN,
[05:48 - 05:49] mas a gente...
[05:49 - 05:51] Se você não fosse na documentação, no pesquisar,
[05:51 - 05:52] você nem sabia que elas existiriam, né?
[05:52 - 05:55] Por exemplo, o RUM Index, né?
[05:55 - 05:57] Então, eu não tenho quatro itens ali.
[05:58 - 06:01] A hora que eu pegar o primeiro, o RUM Index é o primeiro.
[06:02 - 06:04] Na hora que eu pegar o segundo, o RUM Index é o segundo.
[06:04 - 06:07] Para você saber a posição que você está dentro do loop.
[06:08 - 06:09] Então, isso também é legal, né?
[06:10 - 06:12] Quem vai criar, às vezes, uma sequência, um número sequencial,
[06:13 - 06:15] utiliza muito essa questão do RUM Index, né?
[06:15 - 06:17] Para poder criar esse número sequencial depois, né?
[06:17 - 06:21] Organizar mensagem, mandar primeiro essa, depois essa, depois essa, né?
[06:21 - 06:25] Então, sempre esteve ali, mas estava escondidinho, né?
[06:25 - 06:26] Então, esse Node Code,
[06:27 - 06:30] eles não só padronizaram a questão de processamento de dados,
[06:30 - 06:33] como também facilitou o acesso, né?
[06:33 - 06:35] A essas opções aí, né?
[06:35 - 06:39] O Today, por exemplo, que é uma data que vem para a gente para o dia de hoje, né?
[06:39 - 06:42] O nome, informações desse workflow que eu estou aqui agora.
[06:43 - 06:43] Enfim, né?
[06:44 - 06:47] Facilitou bastante a nossa vida, né?
[06:47 - 06:50] Para quem precisa utilizar nesse modo aqui de processamento de dados, né?
[06:50 - 06:54] De executar código, ficou bem legal esse autocompletar aí.
[06:56 - 06:57] Pessoal, até aqui, alguém tem alguma dúvida?
[06:59 - 07:03] Em relação a essa maneira de fazer a referência das informações no Node?
[07:05 - 07:05] Está tranquilo?
[07:08 - 07:09] Aí, o que acontece?
[07:09 - 07:13] Como maior a minha linha, né?
[07:13 - 07:18] Eu tenho que usar aí, pelo menos, quatro objetos para poder chegar no valor que eu quero,
[07:19 - 07:22] é comum, na programação, você querer simplificar as coisas.
[07:22 - 07:23] Isso não é errado, tá, gente?
[07:24 - 07:26] Você está ganhando produtividade com isso, né?
[07:27 - 07:35] Então, ao invés de ficar tudo a hora buscando input, item, json, nome, input, item, json, nota.
[07:36 - 07:39] Se você tiver 50 campos ali, você está lascado, né?
[07:39 - 07:41] Para poder ficar digitando tudo a hora isso daí.
[07:41 - 07:43] Então, o que ele aceita?
[07:43 - 07:45] O que eu recomendo para vocês também?
[07:45 - 07:48] Para melhorar aqui a sua experiência, né?
[07:48 - 07:54] A experiência do desenvolvedor aí, você pode pegar esse json aqui e colocar dentro de uma variável.
[07:55 - 08:00] No JavaScript, você vai criar variáveis usando aqui o let, né?
[08:01 - 08:02] Antigamente tinha o var, né?
[08:03 - 08:05] Hoje em dia, o recomendado é usar o let.
[08:05 - 08:09] Então, eu vou criar uma variável chamada aluno, contendo esse item aqui, ó.
[08:10 - 08:12] Esse json aqui do aluno, né?
[08:12 - 08:18] E a partir daí, eu sempre vou trabalhar agora com a minha informação usando o nome do aluno, a variável aluno.
[08:18 - 08:20] Muito mais prático para poder trabalhar.
[08:21 - 08:24] Então, para vocês verem aqui que eu dei um exemplo simples, né?
[08:24 - 08:26] Eu criei aqui agora aluno.nome, né?
[08:26 - 08:27] Que é o campo que eu tenho ali.
[08:27 - 08:28] Eu vou dar um lowercase, né?
[08:28 - 08:32] Eu vou colocar o nome todo em letra minúscula, por exemplo.
[08:32 - 08:34] Então, muito mais fácil.
[08:34 - 08:35] Eu teria que fazer o que aqui?
[08:36 - 08:38] Se eu fosse utilizar o modo normal dele.
[08:39 - 08:40] Olha como é que ia ficar um monstrinho, né?
[08:41 - 08:48] Ia ficar input.item.json.nome.
[08:51 - 09:04] Não faz sentido, né, gente?
[09:04 - 09:05] Trabalhar assim, entendeu?
[09:05 - 09:09] Você tem que pensar a questão da experiência.
[09:09 - 09:11] A experiência aqui assim não é boa.
[09:11 - 09:13] Não é legal trabalhar assim, tá?
[09:13 - 09:15] Muito mais provável que dê um erro.
[09:16 - 09:19] Muito mais provável que dê um problema de digitar algum item errado ali, né?
[09:19 - 09:22] Então, você trabalhar criando essa variável aqui e alocando.
[09:22 - 09:24] Logo no começo, né?
[09:24 - 09:29] Você vai alocar o valor que está aqui dentro da variável.
[09:29 - 09:31] É a melhor opção para vocês, tá?
[09:31 - 09:32] Uma dica para vocês de programador.
[09:33 - 09:34] Para vocês ganharem tempo.
[09:34 - 09:36] A cabeça ficar melhor também para trabalhar com a informação.
[09:36 - 09:38] E correr menos riscos.
[09:38 - 09:39] Menos riscos, né?
[09:39 - 09:41] Então, aqui eu estou pegando o nome do aluno.
[09:41 - 09:43] E estou formatando o nome do aluno.
[09:43 - 09:45] Só para vocês verem uma propriedade que já existe.
[09:45 - 09:47] Eu só estou trabalhando ela, tá?
[09:48 - 09:51] Mas, eu posso criar novas propriedades também, né?
[09:51 - 09:53] Então, eu peguei aqui o aluno.
[09:53 - 09:54] Passou, não está aqui.
[09:54 - 09:54] Está vendo?
[09:55 - 09:56] Então, eu estou criando uma propriedade.
[09:57 - 09:57] Passou.
[09:58 - 10:00] Para criar uma propriedade no JSON, super simples, né?
[10:00 - 10:02] É só você criar uma referência para ela.
[10:03 - 10:03] Não precisa declarar nada.
[10:04 - 10:05] Você simplesmente utiliza a propriedade, né?
[10:06 - 10:08] Então, eu criei um passou aqui e verifiquei.
[10:09 - 10:12] Se a nota for maior ou igual a 9, vai ser true.
[10:12 - 10:14] Se não, vai ser falso, né?
[10:14 - 10:18] Então, vocês podem confirmar aqui no output, né?
[10:18 - 10:21] Então, é fácil você modificar uma variável.
[10:21 - 10:26] E também é fácil você criar novas propriedades, tá bom, pessoal?
[10:26 - 10:27] Até aqui, tudo bem?
[10:28 - 10:31] De vocês pegarem a informação que já tem, modificar e criar novas informações.
[10:32 - 10:33] Tranquilo aqui, pessoal?
[10:33 - 10:41] E no fim das contas, eu preciso devolver isso aí aqui para o meu contexto.
[10:42 - 10:44] Então, eu vou ter o meu input, item JSON.
[10:44 - 10:47] Eu vou falar assim, coloca agora o aluno no lugar dele.
[10:47 - 10:52] Então, aqui eu fiz uma cópia do JSON dessa variável e coloquei dentro do aluno.
[10:53 - 10:58] E agora eu estou pegando esse aluno e devolvendo para onde o orientador precisa como referência.
[10:58 - 11:02] E aí eu retorno sempre o input item, tá?
[11:03 - 11:05] Diferente, muito diferente do que eu fazia no function.
[11:05 - 11:10] No function, eu só trabalharia diretamente com o item e retornava o item.
[11:10 - 11:11] No function item, no caso, né?
[11:11 - 11:12] Muito mais prático, né?
[11:13 - 11:14] Nesse caso, por simplicidade.
[11:15 - 11:16] Aqui eu tenho mais poder.
[11:16 - 11:18] Porém, tem que ficar atento, tá?
[11:18 - 11:20] Sempre tem que retornar o input item, né?
[11:21 - 11:27] E sempre lembrar que aqui dentro desse contexto, você vai utilizar o input, item JSON e as propriedades.
[11:27 - 11:28] Tá bom, pessoal?
[11:28 - 11:30] Alguém tem alguma dúvida aqui em relação a isso?
[11:32 - 11:34] Aqui no caso, eu só devolvi, né?
[11:34 - 11:37] Eu criei uma propriedade a mais e devolvi o mesmo item.
[11:37 - 11:42] Então, ele só formatou o nome para minúsculo e criou uma propriedade nova, passou.
[11:42 - 11:43] Uma propriedade boleana que passou.
[11:44 - 11:46] Então, o meu processamento de dados foi bem simples, né?
[11:47 - 11:51] Recebi as notas, processei e informei quem passou e quem não passou, tá?
[11:51 - 11:59] Então, esse aqui é o modo mais simples que tem de vocês operarem aí o node code, né?
[11:59 - 12:01] No modo ish item, tá bom?
[12:02 - 12:07] Além disso, eu posso utilizar esse node, aqui no caso, né?
[12:07 - 12:13] Para poder criar mais informações, mais processamento de dados, né?
[12:14 - 12:17] E além disso, eu posso...
[12:17 - 12:23] Como eu posso referenciar outros nodes, isso me dá mais possibilidades, né?
[12:23 - 12:27] Eu era um pouco mais limitado no function item, nesse sentido, né?
[12:27 - 12:28] Agora não.
[12:28 - 12:31] Agora eles abriram um pouco mais o leque de possibilidades para a gente, né?
[12:31 - 12:39] Então, por exemplo, aqui eu estou pegando todos os dados que estão aqui, eles estão dentro desse contexto.
[12:39 - 12:45] Então, eu criei o passou aqui, mas o passou, na verdade, a informação já estava aqui dentro, né?
[12:45 - 12:46] Eu só verifiquei a nota.
[12:47 - 12:49] Eu não fui buscar nada em nenhum outro lugar, né?
[12:49 - 12:51] Já busquei o que já estava aqui dentro.
[12:51 - 12:52] Às vezes, você não quer fazer isso.
[12:52 - 12:56] Às vezes, você quer, para poder montar aqui o seu modelinho novo,
[12:56 - 13:02] você precisa buscar informação em outros lugares para poder incrementar esse modelo aqui, né?
[13:02 - 13:04] Então, nesse exemplo aqui, eu fiz isso.
[13:04 - 13:07] Então, vocês podem utilizar como colinha depois, né?
[13:07 - 13:09] Para ficar mais fácil para vocês lidarem, né?
[13:10 - 13:11] Então, olha só.
[13:11 - 13:14] Eu incrementei aquele modelo anterior, né?
[13:14 - 13:17] Então, eu criei aqui um...
[13:17 - 13:18] Mesma coisa, né?
[13:18 - 13:20] Criei a variável aluno.
[13:20 - 13:23] E aqui eu fiz um estilo um pouco diferente,
[13:23 - 13:25] só para mostrar para vocês a abordagem diferente.
[13:26 - 13:30] Na programação, tem a turma, a turma da economia,
[13:30 - 13:32] fala assim, ó, declara a variável,
[13:33 - 13:35] e se você já tem um valor para ela,
[13:35 - 13:38] declara a variável já colocando o valor para ela.
[13:38 - 13:40] Então, em uma linha, eu resolvo o meu problema.
[13:41 - 13:43] Então, aqui, por exemplo, eu criei o aluno,
[13:43 - 13:47] e já criei o aluno, já preenchendo o aluno com informações do aluno.
[13:48 - 13:51] Tem a turma mais semântica, né?
[13:51 - 13:54] Vamos dizer assim, aquela turma mais tradicional da programação,
[13:54 - 13:55] que diz o seguinte,
[13:55 - 13:58] Defina as variáveis no começo, tá?
[13:58 - 13:59] Defina no começo.
[13:59 - 14:00] Define tudo vazio,
[14:01 - 14:04] e você vai preenchendo ela ao longo do algoritmo.
[14:05 - 14:07] Então, cada um aí com a sua mania, né?
[14:07 - 14:11] Assim, eu particularmente gosto dessa abordagem,
[14:11 - 14:13] de definir as variáveis, depois preencher.
[14:13 - 14:15] Eu sou da turma das antigas, né?
[14:15 - 14:19] Mas é comum você observar hoje essa abordagem aqui.
[14:20 - 14:23] Não tem certo, não tem errado, é só um padrão, tá gente?
[14:23 - 14:24] Só uma maneira de você trabalhar, tá?
[14:25 - 14:27] Aqui você resolve tudo numa linha só, tá?
[14:27 - 14:32] Aqui você precisa declarar o item, e depois você vai utilizar ele.
[14:32 - 14:33] A única diferença é essa.
[14:33 - 14:36] Não tem certo, não tem errado, não tem melhor, não tem pior.
[14:36 - 14:39] Você vai escolher o seu tipo de programação, tá?
[14:39 - 14:41] Então, aqui, por exemplo, né?
[14:41 - 14:44] Eu criei aqui o aluno, que é um objeto vazio,
[14:44 - 14:46] e aí eu vi no aluno e preenchi ele.
[14:47 - 14:49] Do mesmo modo que eu fiz no outro lá, né?
[14:49 - 14:51] Preenchi ele com JSON, tá?
[14:51 - 14:55] Só pra vocês entenderem que existem esses modelos de programação,
[14:55 - 14:58] e aí você escolhe o que faz mais sentido pra você, né?
[14:58 - 15:00] E eu fiz a mesma coisa que eu fiz lá, ó.
[15:00 - 15:01] Criei o nome, peguei o nome,
[15:02 - 15:03] apliquei uma funçãozinha no nome,
[15:04 - 15:05] peguei e criei uma nova propriedade,
[15:05 - 15:06] nada passou, né?
[15:07 - 15:09] Verifiquei lá se é maior ou igual a 9.
[15:10 - 15:14] E aqui entra uma coisa que era um pouco mais complicadinha
[15:14 - 15:17] de fazer nos outros nodes, né?
[15:18 - 15:22] Eu criei uma variável chamada total da turma,
[15:23 - 15:25] e eu criei uma outra variável chamada notas.
[15:25 - 15:25] Por quê?
[15:26 - 15:27] Porque no fim das contas aqui, ó,
[15:28 - 15:28] o que eu vou fazer?
[15:29 - 15:33] Eu vou buscar de um outro node, né?
[15:33 - 15:36] Do node aluno notas,
[15:36 - 15:38] que é esse node aqui, ó.
[15:38 - 15:40] Eu vou buscar todos os valores dele.
[15:40 - 15:42] Então, o oratoria ele oferece pra gente
[15:42 - 15:44] uma funçãozinha que é a itens.
[15:45 - 15:46] Então, dentro dessa variável notas,
[15:47 - 15:47] que é um array, né, ó,
[15:48 - 15:50] vai constar pra mim isso daqui, ó.
[15:50 - 15:52] Todos esses dados aqui,
[15:52 - 15:54] só que eu não tô buscando do input, certo?
[15:54 - 15:55] Tô buscando diretamente do node.
[15:56 - 15:58] Eu fiz de propósito que vocês possam ver
[15:58 - 16:00] como é que é possível fazer uma referência.
[16:01 - 16:04] Eu poderia optar aqui por usar um input all.
[16:05 - 16:07] Ele ia buscar todos os dados do input.
[16:07 - 16:09] Mas não, eu quero buscar mais pra trás.
[16:09 - 16:11] Só pra fim de data, pra vocês entenderem, tá?
[16:11 - 16:13] Então, o que eu vou fazer aqui, ó?
[16:13 - 16:15] Eu, pra poder preencher uma linha,
[16:16 - 16:17] né, uma linha aqui de um aluno,
[16:18 - 16:19] eu vou ter que voltar no node,
[16:20 - 16:21] eu vou contar aqui, ó.
[16:21 - 16:24] Eu vou somar todas as notas.
[16:24 - 16:25] Então, eu vou pegar o Luiz.
[16:26 - 16:27] O Luiz tirou 10.
[16:28 - 16:29] Na hora que eu pegar o Luiz,
[16:29 - 16:29] eu vou fazer o seguinte,
[16:30 - 16:30] eu vou voltar nesse node,
[16:30 - 16:32] eu vou somar tudo
[16:32 - 16:35] pra saber qual foi o total da turma, né?
[16:35 - 16:37] Pra depois, eu vim aqui
[16:37 - 16:38] e fazer um cálculo simples de média.
[16:40 - 16:41] Então, o Luiz tirou 10, né?
[16:42 - 16:44] Que é o que eu fiz aqui, né?
[16:44 - 16:46] De referenciar a nota, né?
[16:46 - 16:48] Eu vou no outro node,
[16:48 - 16:50] pego todos os valores
[16:50 - 16:51] desse outro node,
[16:52 - 16:54] jogo numa variável
[16:54 - 16:56] total da turma, né?
[16:56 - 16:57] Então, declarei aqui
[16:57 - 16:59] total da turma é igual a zero, né?
[16:59 - 17:01] Peguei todos os índices da turma,
[17:02 - 17:04] passei de um por um
[17:04 - 17:05] e somei.
[17:05 - 17:07] Então, a turma tá como zero.
[17:08 - 17:10] Então, peguei o primeiro item,
[17:10 - 17:11] agora ele é 10.
[17:11 - 17:12] Pega o segundo item,
[17:12 - 17:13] agora ele é 20.
[17:14 - 17:15] Pega o terceiro,
[17:15 - 17:16] agora ele é 39,5,
[17:16 - 17:17] 29,5
[17:17 - 17:18] e por aí vai.
[17:19 - 17:20] Usei aqui essa expressãozinha
[17:20 - 17:22] do mais igual, né?
[17:22 - 17:23] Que é pra poder pegar o valor
[17:23 - 17:25] que a variável já tem
[17:25 - 17:26] e somar um valor
[17:26 - 17:27] no que ela já tem, né?
[17:27 - 17:28] Então, se ela tem zero
[17:28 - 17:30] e eu faço isso aqui com 10,
[17:30 - 17:31] ela passa até 10.
[17:32 - 17:32] Se ela tem 10,
[17:32 - 17:34] eu faço essa anotação
[17:34 - 17:35] que ela passa até 20,
[17:35 - 17:35] entendeu?
[17:36 - 17:37] Então, somei aqui
[17:37 - 17:38] o total da turma
[17:38 - 17:40] buscando de um outro node.
[17:40 - 17:41] Olha que legal isso daqui.
[17:41 - 17:42] E aí eu vou calcular
[17:42 - 17:43] a média agora, né?
[17:43 - 17:44] Então, eu vou criar agora
[17:44 - 17:45] uma variável
[17:45 - 17:46] chamada média da turma.
[17:46 - 17:47] Eu vou pegar o total
[17:47 - 17:48] e eu vou dividir
[17:48 - 17:50] pelo número de itens
[17:50 - 17:50] que tem aqui.
[17:51 - 17:52] O NetWay, né, pessoal?
[17:52 - 17:53] Ele usa JavaScript.
[17:53 - 17:55] Então, todas as funções
[17:55 - 17:55] que eu utilizar aqui
[17:55 - 17:56] são as mesmas
[17:56 - 17:57] do JavaScript.
[17:58 - 17:59] Como esse notas aqui
[17:59 - 18:00] ele é um array,
[18:01 - 18:03] o array tem uma funçãozinha
[18:03 - 18:06] que vai me retornar
[18:06 - 18:07] o tamanho desse array.
[18:07 - 18:08] Quantos itens
[18:08 - 18:08] tem nesse array?
[18:09 - 18:10] Então, tem 4 itens
[18:10 - 18:11] nesse array.
[18:11 - 18:11] Então, eu vou dividir
[18:11 - 18:12] o total da turma
[18:12 - 18:13] por 4, né?
[18:13 - 18:14] E aí eu vou ter
[18:14 - 18:15] a minha média da turma.
[18:16 - 18:18] E agora eu vou atribuir aqui, ó.
[18:18 - 18:18] Então, eu vou criar
[18:18 - 18:19] no meu JSON
[18:19 - 18:20] uma variável
[18:20 - 18:21] chamada média da turma
[18:21 - 18:22] atribuindo
[18:22 - 18:24] o valor do cálculo, né?
[18:24 - 18:25] E eu vou fazer
[18:25 - 18:26] uma outra verificaçãozinha.
[18:26 - 18:26] Eu vou verificar
[18:26 - 18:27] se o aluno está
[18:27 - 18:30] acima da média da turma.
[18:30 - 18:31] Então, como a média da turma
[18:31 - 18:32] foi 9,5,
[18:32 - 18:33] o Luiz está,
[18:34 - 18:34] a Grazi está,
[18:34 - 18:35] o Lucas,
[18:35 - 18:35] o Thiago
[18:35 - 18:36] não estão.
[18:36 - 18:38] A média foi
[18:38 - 18:40] 9,525, né?
[18:40 - 18:41] Eles tiraram
[18:41 - 18:42] 9,5, né?
[18:42 - 18:44] Então, não está
[18:44 - 18:45] na média ali, né?
[18:45 - 18:46] Faltou 0,25,
[18:46 - 18:47] 0,025
[18:47 - 18:48] para poder entrar
[18:48 - 18:49] na média da turma.
[18:51 - 18:51] Então, eu consigo,
[18:52 - 18:52] e aqui no final
[18:52 - 18:53] eu passo, né?
[18:53 - 18:54] O meu aluno agora
[18:54 - 18:55] para o meu item de novo, né?
[18:55 - 18:56] Para o meu JSON aqui
[18:56 - 18:58] e retorno o input item.
[18:58 - 18:59] Então, entrou
[18:59 - 19:00] dois campos,
[19:00 - 19:01] saíram
[19:01 - 19:02] cinco campos, né?
[19:02 - 19:03] Processei
[19:03 - 19:04] não só informações
[19:04 - 19:06] dentro desse contexto aqui,
[19:06 - 19:07] como é possível
[19:07 - 19:08] agora,
[19:08 - 19:09] eu ir buscar isso aqui
[19:09 - 19:10] em outros nodes também
[19:10 - 19:12] para poder melhorar.
[19:12 - 19:13] Isso aqui, pessoal,
[19:13 - 19:13] é legal
[19:13 - 19:14] para fazer cálculo
[19:14 - 19:15] de pedido,
[19:15 - 19:16] somar itens
[19:16 - 19:17] que estão em outro node.
[19:17 - 19:17] Ah, Luiz,
[19:18 - 19:18] tem um item aqui,
[19:18 - 19:19] um node que tem
[19:19 - 19:20] vários pedidos
[19:20 - 19:21] de um usuário
[19:21 - 19:23] e eu quero somar
[19:23 - 19:24] todos e salvar
[19:24 - 19:25] no mald
[19:25 - 19:25] que o total
[19:25 - 19:26] até hoje
[19:26 - 19:27] que ele gastou comigo.
[19:27 - 19:28] Então, é dessa maneira.
[19:28 - 19:29] Você vai colocar
[19:29 - 19:29] no node
[19:29 - 19:31] os pedidos
[19:31 - 19:32] e você vai se referenciar
[19:32 - 19:33] nesse node
[19:33 - 19:34] utilizando
[19:34 - 19:35] essa variável
[19:35 - 19:36] item,
[19:36 - 19:36] esse método
[19:36 - 19:37] itens aqui, né?
[19:37 - 19:38] Então,
[19:38 - 19:39] ficou mais prático
[19:39 - 19:39] trabalhar, né?
[19:39 - 19:40] Achei legal
[19:40 - 19:41] essa abordagem
[19:41 - 19:41] do N2N,
[19:42 - 19:42] deles
[19:42 - 19:44] trabalhar dessa maneira, né?
[19:44 - 19:45] Para ajudar a gente
[19:45 - 19:46] nesse sentido, né?
[19:47 - 19:48] Então, assim,
[19:48 - 19:49] dá muito mais poder
[19:49 - 19:50] de processamento, né?
[19:50 - 19:51] Para quem vai montar
[19:51 - 19:52] um workflow aí
[19:52 - 19:52] de cálculo,
[19:53 - 19:54] um workflow que vai
[19:54 - 19:55] processar informação aí
[19:55 - 19:55] de pedido,
[19:55 - 19:56] de nota,
[19:56 - 19:57] de nota fiscal,
[19:57 - 19:58] enfim, né?
[19:58 - 19:58] Que tenha que
[19:58 - 20:00] ficar buscando informações
[20:00 - 20:01] em vários nodes
[20:01 - 20:02] para daí montar
[20:02 - 20:03] um modelo,
[20:04 - 20:04] agora montar
[20:04 - 20:05] um modelo
[20:05 - 20:06] no node code
[20:06 - 20:08] ficou ainda mais poderoso,
[20:08 - 20:08] né?
[20:08 - 20:09] Do que já era
[20:09 - 20:10] com o node
[20:10 - 20:10] function item
[20:10 - 20:12] e com o function.

---

## 📄 Transcrição Integral Contínua

Estou continuando. Nesse workflow aqui, e eu vou deixar esse workflow disponível para vocês na página da aula, eu vou mostrar como que vocês podem utilizar o Node Code no modo Function Item.
E aqui é importante vocês entenderem o que eu estou dizendo em relação a Function Item. A gente já conversou em outras aulas, o modo como os Nodes funcionam, que ele vai processar tudo, depois que ele processou tudo, ele imputa tudo isso no próximo Node.
Então eu tenho 50 mil itens aqui, ele vai processar os 50 mil itens e aí ele vai inserir esses 50 mil itens de uma vez no próximo Node. É assim que ele funciona.
Como eu estou trabalhando com código e aí eu vou fazer muito mais operações do que normalmente eu faria dentro de um Node, e caso eu utilize também mais bibliotecas, mais processamento de dados,
quando você usa ele no modo Function Item, ele vai rodar as operações para cada um dos registros que está entrando no Node.
Então se eu tenho lá 50 mil itens entrando, ele vai rodar essas funções aqui para cada um desses itens.
Aí eu consigo ter um desempenho muito melhor, eu estresso muito menos do meu servidor, né?
É importante que vocês tenham isso em mente, né?
Que vocês vão desafogar muito o servidor usando dessa maneira aqui e é o modo mais recomendado de uso, tá?
Apesar de você poder utilizar o Node Function, daqui a pouco eu vou explicar para vocês o que ele faz, né?
Esse modo Function Item, ele é o mais recomendado e é o que geralmente você vai utilizar mesmo no seu dia a dia.
Nesse workflow aqui, a única coisa que eu fiz foi simular um dataset, né?
Quando ele não tem ainda um Node que facilite essa simulação aí de dataset, né?
Poderia até usar o Customer Data Store ali, mas eu optei por usar esse cara aqui.
Então eu fiz mais dois nodes aqui para vocês entenderem como é que ele funciona.
A primeira coisa que você tem que observar para usar ele no modo Function Item é que é o modo de execução dele.
Então ele tem dois modos, né?
Ele vai rodar uma vez para cada item.
Então para cada item que está aqui, entrou o Luiz na nota 10.
Ele vai processar esse código aqui e vai jogar o Luiz para cá.
Vai vir a Grazi, vai processar esse código aqui e jogar para cá.
Esse vai ser o modo de operação no modo Once for Each Item, tá bom?
Então esse modo aqui é o modo Function Item dele, tá bom?
Então por isso que ele é otimizado, ele não vai pegar tudo uma vez.
Ele vai pegar um por um, roda e joga no Output, tá?
Então é importante ter essa noção, tá gente?
Que é assim que ele funciona, porque isso aí muda muito o modo como eu vou trabalhar a informação aqui dentro, inclusive.
Por eu estar utilizando o modo Function Item, um item por vez,
aqui dentro dessa área de código, né?
Eu vou poder utilizar, nas minhas variáveis aqui no meu código,
eu vou poder referenciar diretamente o item.
Então como ele está usando dessa maneira de Each Item aqui,
quando eu for utilizar, por exemplo, aqui ó, o Input,
dentro do Input vai estar esse item aqui.
Então, olha como é que mudou em relação ao que eu tinha com o Node Function Item.
Quem lembra do Node Function Item?
Lá quando você ia buscar, por exemplo, o nome, a variável nome dentro de um JSON,
você usava item.nome.
No Function Item era assim que funcionava.
Agora não.
Agora eu tenho que vir no Input,
item.json.nome.
Então ficou um pouquinho mais, ficou um pouco maior aqui a minha linha de código, tá?
A explicação que eles deram foi a seguinte, né?
De trabalhar assim, te dar poder de trabalho.
E realmente, né?
Assim, muito mais poderoso trabalhar assim,
apesar de parecer uma linha grande, não é.
Assim, tranquilo, é que no outro a linha é menor ainda, né?
Mas eu tenho muito mais flexibilidade aqui, gente.
E é importante observar que essa flexibilidade que eles nos dão
permite que você trabalhe melhor, que você faça mais coisas aqui dentro, né?
Então, vai assustar um pouco de início?
Talvez sim.
Para quem nunca viu, beleza.
Mas para quem já utilizou e usa bastante o Function Item,
vai sentir um pouco a diferença, tá?
Então, por exemplo, para eu poder pegar o nome aqui,
vai ter que ser Input.
Tem que pôr esse cifrãozinho aqui.
Item.json.nome.
Se eu só escrever o cifrãozinho aqui, ó, ele já me dá...
E aqui é legal ver esse autocompletar dele, né?
Fantástico esse autocompletar dele.
Ele me dá as opções que eu tenho dentro desse contexto aqui
do Node Code rodando no modo ish item, né?
O antigo Function Item.
Então, eu posso referenciar outros Nodes, né?
O Input, ele está o que está entrando no Node, né?
Que são ali nome e nota.
Ah, Luiz, mas eu quero buscar um Node anterior.
Ele já me dá aqui pronto já, né?
Então, facilitou demais isso daqui.
A gente não tinha isso nem no Function, nem no Function Item.
Desse modo aqui, né?
Então, aqui, ponto para eles por colocarem esse cara aqui para a gente, né?
Além disso, de eu poder ter essa referência,
ele já mostra, inclusive, outras variáveis
que sempre estiveram disponíveis aí no Node.ioN,
mas a gente...
Se você não fosse na documentação, no pesquisar,
você nem sabia que elas existiriam, né?
Por exemplo, o RUM Index, né?
Então, eu não tenho quatro itens ali.
A hora que eu pegar o primeiro, o RUM Index é o primeiro.
Na hora que eu pegar o segundo, o RUM Index é o segundo.
Para você saber a posição que você está dentro do loop.
Então, isso também é legal, né?
Quem vai criar, às vezes, uma sequência, um número sequencial,
utiliza muito essa questão do RUM Index, né?
Para poder criar esse número sequencial depois, né?
Organizar mensagem, mandar primeiro essa, depois essa, depois essa, né?
Então, sempre esteve ali, mas estava escondidinho, né?
Então, esse Node Code,
eles não só padronizaram a questão de processamento de dados,
como também facilitou o acesso, né?
A essas opções aí, né?
O Today, por exemplo, que é uma data que vem para a gente para o dia de hoje, né?
O nome, informações desse workflow que eu estou aqui agora.
Enfim, né?
Facilitou bastante a nossa vida, né?
Para quem precisa utilizar nesse modo aqui de processamento de dados, né?
De executar código, ficou bem legal esse autocompletar aí.
Pessoal, até aqui, alguém tem alguma dúvida?
Em relação a essa maneira de fazer a referência das informações no Node?
Está tranquilo?
Aí, o que acontece?
Como maior a minha linha, né?
Eu tenho que usar aí, pelo menos, quatro objetos para poder chegar no valor que eu quero,
é comum, na programação, você querer simplificar as coisas.
Isso não é errado, tá, gente?
Você está ganhando produtividade com isso, né?
Então, ao invés de ficar tudo a hora buscando input, item, json, nome, input, item, json, nota.
Se você tiver 50 campos ali, você está lascado, né?
Para poder ficar digitando tudo a hora isso daí.
Então, o que ele aceita?
O que eu recomendo para vocês também?
Para melhorar aqui a sua experiência, né?
A experiência do desenvolvedor aí, você pode pegar esse json aqui e colocar dentro de uma variável.
No JavaScript, você vai criar variáveis usando aqui o let, né?
Antigamente tinha o var, né?
Hoje em dia, o recomendado é usar o let.
Então, eu vou criar uma variável chamada aluno, contendo esse item aqui, ó.
Esse json aqui do aluno, né?
E a partir daí, eu sempre vou trabalhar agora com a minha informação usando o nome do aluno, a variável aluno.
Muito mais prático para poder trabalhar.
Então, para vocês verem aqui que eu dei um exemplo simples, né?
Eu criei aqui agora aluno.nome, né?
Que é o campo que eu tenho ali.
Eu vou dar um lowercase, né?
Eu vou colocar o nome todo em letra minúscula, por exemplo.
Então, muito mais fácil.
Eu teria que fazer o que aqui?
Se eu fosse utilizar o modo normal dele.
Olha como é que ia ficar um monstrinho, né?
Ia ficar input.item.json.nome.
Não faz sentido, né, gente?
Trabalhar assim, entendeu?
Você tem que pensar a questão da experiência.
A experiência aqui assim não é boa.
Não é legal trabalhar assim, tá?
Muito mais provável que dê um erro.
Muito mais provável que dê um problema de digitar algum item errado ali, né?
Então, você trabalhar criando essa variável aqui e alocando.
Logo no começo, né?
Você vai alocar o valor que está aqui dentro da variável.
É a melhor opção para vocês, tá?
Uma dica para vocês de programador.
Para vocês ganharem tempo.
A cabeça ficar melhor também para trabalhar com a informação.
E correr menos riscos.
Menos riscos, né?
Então, aqui eu estou pegando o nome do aluno.
E estou formatando o nome do aluno.
Só para vocês verem uma propriedade que já existe.
Eu só estou trabalhando ela, tá?
Mas, eu posso criar novas propriedades também, né?
Então, eu peguei aqui o aluno.
Passou, não está aqui.
Está vendo?
Então, eu estou criando uma propriedade.
Passou.
Para criar uma propriedade no JSON, super simples, né?
É só você criar uma referência para ela.
Não precisa declarar nada.
Você simplesmente utiliza a propriedade, né?
Então, eu criei um passou aqui e verifiquei.
Se a nota for maior ou igual a 9, vai ser true.
Se não, vai ser falso, né?
Então, vocês podem confirmar aqui no output, né?
Então, é fácil você modificar uma variável.
E também é fácil você criar novas propriedades, tá bom, pessoal?
Até aqui, tudo bem?
De vocês pegarem a informação que já tem, modificar e criar novas informações.
Tranquilo aqui, pessoal?
E no fim das contas, eu preciso devolver isso aí aqui para o meu contexto.
Então, eu vou ter o meu input, item JSON.
Eu vou falar assim, coloca agora o aluno no lugar dele.
Então, aqui eu fiz uma cópia do JSON dessa variável e coloquei dentro do aluno.
E agora eu estou pegando esse aluno e devolvendo para onde o orientador precisa como referência.
E aí eu retorno sempre o input item, tá?
Diferente, muito diferente do que eu fazia no function.
No function, eu só trabalharia diretamente com o item e retornava o item.
No function item, no caso, né?
Muito mais prático, né?
Nesse caso, por simplicidade.
Aqui eu tenho mais poder.
Porém, tem que ficar atento, tá?
Sempre tem que retornar o input item, né?
E sempre lembrar que aqui dentro desse contexto, você vai utilizar o input, item JSON e as propriedades.
Tá bom, pessoal?
Alguém tem alguma dúvida aqui em relação a isso?
Aqui no caso, eu só devolvi, né?
Eu criei uma propriedade a mais e devolvi o mesmo item.
Então, ele só formatou o nome para minúsculo e criou uma propriedade nova, passou.
Uma propriedade boleana que passou.
Então, o meu processamento de dados foi bem simples, né?
Recebi as notas, processei e informei quem passou e quem não passou, tá?
Então, esse aqui é o modo mais simples que tem de vocês operarem aí o node code, né?
No modo ish item, tá bom?
Além disso, eu posso utilizar esse node, aqui no caso, né?
Para poder criar mais informações, mais processamento de dados, né?
E além disso, eu posso...
Como eu posso referenciar outros nodes, isso me dá mais possibilidades, né?
Eu era um pouco mais limitado no function item, nesse sentido, né?
Agora não.
Agora eles abriram um pouco mais o leque de possibilidades para a gente, né?
Então, por exemplo, aqui eu estou pegando todos os dados que estão aqui, eles estão dentro desse contexto.
Então, eu criei o passou aqui, mas o passou, na verdade, a informação já estava aqui dentro, né?
Eu só verifiquei a nota.
Eu não fui buscar nada em nenhum outro lugar, né?
Já busquei o que já estava aqui dentro.
Às vezes, você não quer fazer isso.
Às vezes, você quer, para poder montar aqui o seu modelinho novo,
você precisa buscar informação em outros lugares para poder incrementar esse modelo aqui, né?
Então, nesse exemplo aqui, eu fiz isso.
Então, vocês podem utilizar como colinha depois, né?
Para ficar mais fácil para vocês lidarem, né?
Então, olha só.
Eu incrementei aquele modelo anterior, né?
Então, eu criei aqui um...
Mesma coisa, né?
Criei a variável aluno.
E aqui eu fiz um estilo um pouco diferente,
só para mostrar para vocês a abordagem diferente.
Na programação, tem a turma, a turma da economia,
fala assim, ó, declara a variável,
e se você já tem um valor para ela,
declara a variável já colocando o valor para ela.
Então, em uma linha, eu resolvo o meu problema.
Então, aqui, por exemplo, eu criei o aluno,
e já criei o aluno, já preenchendo o aluno com informações do aluno.
Tem a turma mais semântica, né?
Vamos dizer assim, aquela turma mais tradicional da programação,
que diz o seguinte,
Defina as variáveis no começo, tá?
Defina no começo.
Define tudo vazio,
e você vai preenchendo ela ao longo do algoritmo.
Então, cada um aí com a sua mania, né?
Assim, eu particularmente gosto dessa abordagem,
de definir as variáveis, depois preencher.
Eu sou da turma das antigas, né?
Mas é comum você observar hoje essa abordagem aqui.
Não tem certo, não tem errado, é só um padrão, tá gente?
Só uma maneira de você trabalhar, tá?
Aqui você resolve tudo numa linha só, tá?
Aqui você precisa declarar o item, e depois você vai utilizar ele.
A única diferença é essa.
Não tem certo, não tem errado, não tem melhor, não tem pior.
Você vai escolher o seu tipo de programação, tá?
Então, aqui, por exemplo, né?
Eu criei aqui o aluno, que é um objeto vazio,
e aí eu vi no aluno e preenchi ele.
Do mesmo modo que eu fiz no outro lá, né?
Preenchi ele com JSON, tá?
Só pra vocês entenderem que existem esses modelos de programação,
e aí você escolhe o que faz mais sentido pra você, né?
E eu fiz a mesma coisa que eu fiz lá, ó.
Criei o nome, peguei o nome,
apliquei uma funçãozinha no nome,
peguei e criei uma nova propriedade,
nada passou, né?
Verifiquei lá se é maior ou igual a 9.
E aqui entra uma coisa que era um pouco mais complicadinha
de fazer nos outros nodes, né?
Eu criei uma variável chamada total da turma,
e eu criei uma outra variável chamada notas.
Por quê?
Porque no fim das contas aqui, ó,
o que eu vou fazer?
Eu vou buscar de um outro node, né?
Do node aluno notas,
que é esse node aqui, ó.
Eu vou buscar todos os valores dele.
Então, o oratoria ele oferece pra gente
uma funçãozinha que é a itens.
Então, dentro dessa variável notas,
que é um array, né, ó,
vai constar pra mim isso daqui, ó.
Todos esses dados aqui,
só que eu não tô buscando do input, certo?
Tô buscando diretamente do node.
Eu fiz de propósito que vocês possam ver
como é que é possível fazer uma referência.
Eu poderia optar aqui por usar um input all.
Ele ia buscar todos os dados do input.
Mas não, eu quero buscar mais pra trás.
Só pra fim de data, pra vocês entenderem, tá?
Então, o que eu vou fazer aqui, ó?
Eu, pra poder preencher uma linha,
né, uma linha aqui de um aluno,
eu vou ter que voltar no node,
eu vou contar aqui, ó.
Eu vou somar todas as notas.
Então, eu vou pegar o Luiz.
O Luiz tirou 10.
Na hora que eu pegar o Luiz,
eu vou fazer o seguinte,
eu vou voltar nesse node,
eu vou somar tudo
pra saber qual foi o total da turma, né?
Pra depois, eu vim aqui
e fazer um cálculo simples de média.
Então, o Luiz tirou 10, né?
Que é o que eu fiz aqui, né?
De referenciar a nota, né?
Eu vou no outro node,
pego todos os valores
desse outro node,
jogo numa variável
total da turma, né?
Então, declarei aqui
total da turma é igual a zero, né?
Peguei todos os índices da turma,
passei de um por um
e somei.
Então, a turma tá como zero.
Então, peguei o primeiro item,
agora ele é 10.
Pega o segundo item,
agora ele é 20.
Pega o terceiro,
agora ele é 39,5,
29,5
e por aí vai.
Usei aqui essa expressãozinha
do mais igual, né?
Que é pra poder pegar o valor
que a variável já tem
e somar um valor
no que ela já tem, né?
Então, se ela tem zero
e eu faço isso aqui com 10,
ela passa até 10.
Se ela tem 10,
eu faço essa anotação
que ela passa até 20,
entendeu?
Então, somei aqui
o total da turma
buscando de um outro node.
Olha que legal isso daqui.
E aí eu vou calcular
a média agora, né?
Então, eu vou criar agora
uma variável
chamada média da turma.
Eu vou pegar o total
e eu vou dividir
pelo número de itens
que tem aqui.
O NetWay, né, pessoal?
Ele usa JavaScript.
Então, todas as funções
que eu utilizar aqui
são as mesmas
do JavaScript.
Como esse notas aqui
ele é um array,
o array tem uma funçãozinha
que vai me retornar
o tamanho desse array.
Quantos itens
tem nesse array?
Então, tem 4 itens
nesse array.
Então, eu vou dividir
o total da turma
por 4, né?
E aí eu vou ter
a minha média da turma.
E agora eu vou atribuir aqui, ó.
Então, eu vou criar
no meu JSON
uma variável
chamada média da turma
atribuindo
o valor do cálculo, né?
E eu vou fazer
uma outra verificaçãozinha.
Eu vou verificar
se o aluno está
acima da média da turma.
Então, como a média da turma
foi 9,5,
o Luiz está,
a Grazi está,
o Lucas,
o Thiago
não estão.
A média foi
9,525, né?
Eles tiraram
9,5, né?
Então, não está
na média ali, né?
Faltou 0,25,
0,025
para poder entrar
na média da turma.
Então, eu consigo,
e aqui no final
eu passo, né?
O meu aluno agora
para o meu item de novo, né?
Para o meu JSON aqui
e retorno o input item.
Então, entrou
dois campos,
saíram
cinco campos, né?
Processei
não só informações
dentro desse contexto aqui,
como é possível
agora,
eu ir buscar isso aqui
em outros nodes também
para poder melhorar.
Isso aqui, pessoal,
é legal
para fazer cálculo
de pedido,
somar itens
que estão em outro node.
Ah, Luiz,
tem um item aqui,
um node que tem
vários pedidos
de um usuário
e eu quero somar
todos e salvar
no mald
que o total
até hoje
que ele gastou comigo.
Então, é dessa maneira.
Você vai colocar
no node
os pedidos
e você vai se referenciar
nesse node
utilizando
essa variável
item,
esse método
itens aqui, né?
Então,
ficou mais prático
trabalhar, né?
Achei legal
essa abordagem
do N2N,
deles
trabalhar dessa maneira, né?
Para ajudar a gente
nesse sentido, né?
Então, assim,
dá muito mais poder
de processamento, né?
Para quem vai montar
um workflow aí
de cálculo,
um workflow que vai
processar informação aí
de pedido,
de nota,
de nota fiscal,
enfim, né?
Que tenha que
ficar buscando informações
em vários nodes
para daí montar
um modelo,
agora montar
um modelo
no node code
ficou ainda mais poderoso,
né?
Do que já era
com o node
function item
e com o function.
