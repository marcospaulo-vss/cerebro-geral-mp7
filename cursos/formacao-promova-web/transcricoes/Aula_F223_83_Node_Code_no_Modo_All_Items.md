---
tipo: transcricao-aula
curso: Formação - Promova Web
especialista: Luiz Eduardo Oliveira Fonseca (Promovaweb)
modulo: "03. Integração N8N"
submodulo: "7 Trabalhando com Node Code no N8N (Módulo Básico)"
tag: "#F223"
message_id: 225
tamanho_mb: 65.82
atualizado: 2026-10-19
---

# #F223 83. Node Code no Modo All Items

- **Curso:** [[cursos/formacao-promova-web/CURSO|Formação - Promova Web (Luiz Eduardo Fonseca)]]
- **Módulo:** `03. Integração N8N` | **Submódulo:** `7 Trabalhando com Node Code no N8N (Módulo Básico)`
- **Tamanho do Arquivo Original:** `65.82 MB`
- **Cérebro de Referência:** [[cerebros_referencias/Luiz_Eduardo_Promovaweb/PERFIL_E_FRAMEWORKS|Dossiê Promovaweb]]
- **Voltar ao Índice:** [[cursos/formacao-promova-web/00_INDICE_FORMACAO_PROMOVA_WEB|Índice de Aulas]]

---

## ⏱️ Transcrição Detalhada com Carimbos de Tempo

[00:00 - 00:17] Nessa aula que eu vou mostrar para vocês como que eu vou utilizar o Node Code para trabalhar no modo Function, no modo All Items, que é o nome que ele dá agora para isso daí.
[00:17 - 00:25] Então eu tenho aqui o mesmo conjuntinho de dados que eu utilizei na aula anterior, mas eu vou utilizar ela de uma maneira diferente com vocês agora aqui.
[00:27 - 00:42] Quando você configurar o Node Code, a gente utilizou o RONS for each item, então eu vou pegar cada item que estiver entrando, eu vou rodar o código e eu vou devolver esse cara para Output.
[00:42 - 00:53] Nesse modo aqui não, nesse modo aqui o que acontece? Ele vai pegar tudo que está entrando, vai colocar tudo dentro do contexto do Node Function, eu vou processar e devolver tudo de uma vez.
[00:54 - 01:01] É importante vocês entenderem, né? Comentei na aula passada também, que aqui o consumo de memória é maior, porque eu estou lidando com tudo de uma vez, né?
[01:02 - 01:08] Então no outro, entra o Luiz, entrou o Luiz ali, cabitezinho de memória, de processamento, né?
[01:08 - 01:16] Agora se eu tiver 50 mil itens, eu estou clonando 50 mil itens de uma vez para o Node, e eu vou rodar código para os 50 de uma vez.
[01:17 - 01:20] Então isso aí pode atrapalhar vocês.
[01:20 - 01:21] Comentei com vocês, né?
[01:22 - 01:24] Geralmente a gente usa no modo each item, né?
[01:24 - 01:27] A gente usava geralmente o function item, né?
[01:27 - 01:32] Esse modo aqui são situações muito específicas mesmo que vocês vão utilizar, tá?
[01:32 - 01:34] Mas é importante saber que ele tem, tá?
[01:34 - 01:38] E o cuidado sempre com o consumo de memória, sempre, né?
[01:38 - 01:42] O seu workflow está ali rodando várias coisas ao mesmo tempo, né?
[01:42 - 01:45] Se você estiver rodando em fila, você tem vários workflows rodando ao mesmo tempo, né?
[01:46 - 01:50] E tem que ter o cuidado de trabalhar com a memória.
[01:51 - 01:59] Aqui nesse code, no modo all itens, eu fiz o mesmo exemplo que eu fiz no each item.
[02:00 - 02:08] A diferença que vai ter aqui, ó, é que lá no each item, eu busquei, dentro do contexto aqui do Node Code,
[02:08 - 02:11] input item JSON, né?
[02:11 - 02:13] Para poder pegar os dados do input.
[02:14 - 02:14] Aqui não, ó.
[02:14 - 02:15] Aqui eu não tenho isso daí.
[02:16 - 02:17] Aqui eu vou ter um input all.
[02:18 - 02:25] Ou seja, eu tenho que buscar, nesse método all, todos os dados que estão entrando aqui de uma vez, tá?
[02:25 - 02:30] E uma vez que eu preenchi a minha variável itens, com todos esses dados aí,
[02:31 - 02:33] eu vou ter que fazer um loop por ele.
[02:33 - 02:35] Eu vou ter que fazer um...
[02:35 - 02:37] Vou ter que iterar esse meu array, né?
[02:38 - 02:42] Então lá no function item, vamos dizer assim, o function item faz isso para a gente.
[02:42 - 02:45] O Node Code utilizando no modo each item.
[02:45 - 02:46] Ele faz isso para a gente.
[02:46 - 02:47] Aqui não, que sou eu que tenho que fazer.
[02:48 - 02:52] A maior diferença desses dois modos é essa.
[02:53 - 02:55] No modo each item, ele interage para a gente.
[02:56 - 02:58] No modo all items, eu tenho que montar a interação.
[02:59 - 03:03] No modo each item, eu não tenho que me preocupar com a memória tanto assim,
[03:03 - 03:04] porque já está vindo um por um ali.
[03:05 - 03:08] Aqui eu tenho que me preocupar com a memória, que está entrando uma pancada de informação aqui.
[03:09 - 03:16] Dependendo da pancada, do tamanho da informação que está entrando aqui, pode gerar problema para vocês de desempenho e travamento.
[03:16 - 03:20] Então uma vez que eu tenho esse array aqui, é só eu fazer um for each nele, né?
[03:21 - 03:29] E aqui eu nomeei esse Node como for each para mostrar para vocês que tem três maneiras de vocês executarem esse loop aqui dentro.
[03:30 - 03:34] O JavaScript tem diversos tipos de loop que a gente pode fazer, né?
[03:34 - 03:37] Então eu vou focar aqui no for each, no for off e no for.
[03:38 - 03:39] Então olha só.
[03:40 - 03:45] Essa sintaxe aqui, ela é um pouco mais amigável de trabalhar.
[03:46 - 03:47] Então o que eu estou fazendo aqui, ó.
[03:47 - 03:50] Eu estou pegando dentro do itens, eu vou fazer um for each.
[03:51 - 03:56] Esse loop for, ele pega item por item do array, né?
[03:56 - 04:02] Então eu tenho todos os itens, todos esses quatro alunos aqui na variável itens.
[04:02 - 04:04] O que eu estou informando aqui para o NETWIN?
[04:04 - 04:05] Olha aí, NETWIN.
[04:05 - 04:07] Para cada um, né?
[04:07 - 04:13] Para for each, para cada um, eu vou rodar essa função aqui, ó.
[04:14 - 04:18] Essa função aqui, ela recebe um parâmetro item.
[04:19 - 04:21] Então o JavaScript vai montar o que para a gente?
[04:22 - 04:24] Vai pegar o itens, com quatro itens, né?
[04:24 - 04:29] Para cada um desses, ele vai colocar dentro da variável item,
[04:29 - 04:31] para que eu possa trabalhar aqui dentro, ó.
[04:32 - 04:36] Então eu vou me referenciar a cada aluno como item.
[04:36 - 04:39] Então, item.json.nome.
[04:39 - 04:42] Do mesmo modo que eu utilizo lá no function item, né?
[04:42 - 04:44] No modo each item.
[04:44 - 04:47] Então, para vocês, é uma questão de gosto, né?
[04:47 - 04:49] Além da questão de uso de memória, é uma questão de gosto.
[04:50 - 04:53] Aqui tem muito mais poder, né?
[04:53 - 04:54] Muito mais poder.
[04:55 - 04:59] Agora, no restante, o uso é exatamente igual, tá?
[05:00 - 05:02] Você vai ter que se preocupar em fazer o seu loop
[05:02 - 05:06] para passar por um por um dos alunos, né?
[05:06 - 05:10] Então eu fiz aqui o meu itens.it.item, coloquei a função, né?
[05:10 - 05:13] E aqui dentro eu posso trabalhar do mesmo modo que eu trabalhei, né?
[05:14 - 05:17] Item.json.nome.toLowerCase, né?
[05:18 - 05:21] Então, resolvi ele até com menos linhas do que o outro, né?
[05:21 - 05:25] Mas para vocês verem que basicamente é essa diferença aqui, tá?
[05:25 - 05:29] O JavaScript, ele permite ainda que você utilize o for off.
[05:30 - 05:35] Então, eu tenho aqui, ó, for item dentro de itens, né?
[05:35 - 05:36] Ele vai fazer esse loop para mim.
[05:37 - 05:39] A diferença aqui, pessoal, é a seguinte.
[05:40 - 05:42] Aqui no for each, né?
[05:42 - 05:45] Eu estou usando um closure aqui dentro, né?
[05:45 - 05:47] Eu estou pegando, estou rodando uma função aqui dentro.
[05:48 - 05:50] Então, eu estou pegando um item do array,
[05:50 - 05:53] eu estou separando esse item do array,
[05:53 - 05:55] eu estou rodando uma função para ele.
[05:56 - 05:59] Aqui não, aqui eu estou realmente trabalhando um for item por item.
[06:00 - 06:02] No modelo cursor, vamos dizer assim, né?
[06:03 - 06:08] O uso de memória aqui é maior do que o uso de memória aqui, tá?
[06:08 - 06:11] Porque aqui ele está pegando o item, rodando a função dentro do item.
[06:11 - 06:13] Aqui ele está literalmente separando mesmo o item do array.
[06:14 - 06:16] Ele está aqui dentro, ó.
[06:16 - 06:18] Quando chega, vai processar o código aqui dentro,
[06:19 - 06:22] só está mesmo ali dentro esse item aqui do array, né?
[06:22 - 06:25] Então, assim, o desempenho aqui é um pouco melhor, né?
[06:25 - 06:27] Para quem estiver trabalhando com volume grande de dados,
[06:27 - 06:29] é recomendado utilizar esse modo aqui, né?
[06:29 - 06:32] Que é o off, do que utilizar aquele for each, tá bom?
[06:33 - 06:35] Apesar daquele for each ser mais elegante,
[06:36 - 06:40] é mais fácil de entender o que está acontecendo ali, né?
[06:40 - 06:42] Olhando, lendo o código, né?
[06:42 - 06:45] Esse daqui, ele tem um desempenho melhor, tá bom?
[06:45 - 06:47] E no geral, no resto, ele é exatamente igual.
[06:47 - 06:51] Só muda mesmo a sintaxe aqui, ó, do loop, né?
[06:51 - 06:54] Então, aqui eu tenho for item of itens.
[06:55 - 06:57] Aqui eu vou ter o itens for each
[06:57 - 06:59] e a função que eu estou rodando para esse item.
[07:00 - 07:05] E um terceiro modo de fazer isso é usar o clássico for, né?
[07:05 - 07:11] Onde eu vou definir a quantidade de vezes que eu quero rodar esse item, né?
[07:11 - 07:12] Esse loop.
[07:13 - 07:16] E eu vou me referenciar aos itens aqui do meu input
[07:16 - 07:17] através do índice dele.
[07:18 - 07:20] Então, para quem entende o conceito de índice,
[07:20 - 07:22] fica até um pouco mais fácil entender, mas é o seguinte.
[07:23 - 07:25] Esse Luiz aqui, ó, ele tem um índice zero.
[07:25 - 07:26] Ele é o primeiro item da lista.
[07:27 - 07:29] Na programação, o primeiro é zero.
[07:29 - 07:30] A Grazi é o um,
[07:31 - 07:32] o Thiago é o dois,
[07:32 - 07:33] o loop é o três.
[07:33 - 07:34] Apesar de eu ter quatro,
[07:34 - 07:35] na linguagem normal,
[07:35 - 07:37] nós trabalhamos um, dois, três, quatro.
[07:38 - 07:40] Na programação, é sempre zero, um, dois e três, tá?
[07:41 - 07:42] Então, o que eu estou fazendo aqui, né?
[07:42 - 07:44] Eu estou passando pela...
[07:44 - 07:45] Eu estou criando um loop.
[07:46 - 07:48] Eu vou criar uma variável chamada i.
[07:49 - 07:54] Essa variável i, ela só existe dentro do contexto do loop, né?
[07:54 - 07:55] Então, dentro desse loop aqui, ó,
[07:56 - 07:57] esse i existe.
[07:57 - 07:59] Aqui antes do loop ele não existe.
[07:59 - 08:01] Aqui depois do loop ele não existe, né?
[08:01 - 08:02] Então, eu estou criando esse i.
[08:03 - 08:04] Eu vou falar assim, ó,
[08:04 - 08:08] roda para mim esse loop começando do zero
[08:08 - 08:15] até que o valor de i seja menor do que o tamanho do array.
[08:16 - 08:20] Então, complica um pouco mais pensar essa maneira da programação, né?
[08:20 - 08:22] Para quem já trabalha com programação, beleza.
[08:22 - 08:27] Mas eu entendo que é um modo mais complicado, né?
[08:27 - 08:29] A vantagem de trabalhar aqui, pessoal,
[08:29 - 08:32] é que eu vou ter um desempenho até melhor do que o outro.
[08:33 - 08:33] Por quê?
[08:33 - 08:35] Porque quando eu faço um for-ish,
[08:35 - 08:36] ou eu faço um for-off,
[08:37 - 08:40] eu ainda estou clonando informação.
[08:40 - 08:41] Vamos dizer assim, né?
[08:41 - 08:44] Eu estou ainda pegando um array
[08:44 - 08:46] e eu estou criando uma cópiazinha dele
[08:46 - 08:48] para poder fazer o loop.
[08:48 - 08:49] Então, em algum momento ali,
[08:49 - 08:52] eu vou ter um uso duplicado de memória, né?
[08:52 - 08:54] No for-off um pouco mais,
[08:54 - 08:55] no for-off um pouco menos,
[08:56 - 08:57] no for-ish um pouco mais, né?
[08:57 - 09:00] Mas eu ainda vou ter essa questão de duplicar a informação.
[09:01 - 09:03] Então, quem for trabalhar com otimização de sistemas,
[09:04 - 09:05] quem for trabalhar com volume grande de informação,
[09:06 - 09:07] tem que preocupar até com isso.
[09:08 - 09:09] O quanto eu estou clonando?
[09:09 - 09:13] Porque o seu servidor aí tem um giga de memória, né?
[09:13 - 09:15] Então, eu tenho que preocupar com isso daí, né?
[09:15 - 09:17] Ah, Luiz, o meu servidor ainda tem 16 giga de memória.
[09:18 - 09:19] Ainda é um limite.
[09:19 - 09:20] É um limite gigante?
[09:20 - 09:22] É, mas ainda tem um limite.
[09:22 - 09:24] Se você colocar muita informação para processar aqui,
[09:24 - 09:26] ele vai travar do mesmo jeito, né?
[09:26 - 09:28] Então, assim, é importante vocês entenderem
[09:28 - 09:31] que dentro, até o tipo de loop que vocês fazem
[09:31 - 09:34] pode dar um impacto aí no desempenho do seu workflow,
[09:35 - 09:37] no desempenho do servidor, né?
[09:38 - 09:42] Então, desse modo aqui, eu não estou duplicando informação nenhuma, né?
[09:42 - 09:44] Eu estou buscando dentro do itens,
[09:44 - 09:48] inclusive eu poderia modificar o item direto, né?
[09:48 - 09:50] Então, assim, eu não só tenho, não estou duplicando,
[09:51 - 09:54] como eu estou, para o computador é muito mais fácil fazer isso daí, né?
[09:55 - 09:58] Então, quem for trabalhar, pessoal, como programador,
[09:58 - 09:59] quem tem a ideia de um dia,
[09:59 - 10:02] ah, Luiz, eu quero fazer um curso de programação,
[10:02 - 10:06] isso aqui é um item que faz parte da carreira, né?
[10:07 - 10:08] Programadores que se importam com isso,
[10:08 - 10:10] eles ganham até um pouco mais,
[10:10 - 10:13] porque você consegue montar grandes sistemas
[10:13 - 10:15] utilizando menos recursos, né?
[10:16 - 10:18] Com certeza alguém aqui já ouviu falar assim,
[10:18 - 10:20] ah, o sistema lá é mal feito, entendeu?
[10:20 - 10:23] Ele não é mal feito porque ele está quebrado
[10:23 - 10:25] ou porque ele não está com a cara boa, não é isso.
[10:26 - 10:29] É que, às vezes, não se preocupou com isso daqui, né?
[10:29 - 10:31] E aí, no uso do dia a dia,
[10:31 - 10:34] ele realmente acaba usando mais recursos que ele precisava,
[10:34 - 10:35] ele acabou travando,
[10:36 - 10:38] ele não travou porque ele é mal feito, assim, né?
[10:39 - 10:40] Travou porque o programador ali
[10:40 - 10:42] ficou clonando a informação dentro de um loop
[10:42 - 10:44] e aí usou mais memória do que devia.
[10:45 - 10:48] Então, é importante vocês terem essa noção, tá, gente?
[10:48 - 10:50] Quem for trabalhar para terceiro, mais ainda.
[10:51 - 10:54] Quem for trabalhar para público enterprise, mais ainda.
[10:54 - 10:56] Porque lá você vai ter, às vezes, um supervisor,
[10:56 - 10:58] alguém que vai verificar isso daí, né?
[10:58 - 11:02] Então, eu trouxe para vocês isso daqui, né?
[11:02 - 11:03] Para que vocês entendam que,
[11:04 - 11:06] apesar do Anitone ser uma ferramentinha muito simples
[11:06 - 11:07] no uso dela,
[11:07 - 11:09] dá para complicar bastante ali, viu?
[11:11 - 11:13] E dá para otimizar também, né?
[11:13 - 11:16] Então, vai da habilidade de quem está manuseando ali a ferramenta, né?
[11:17 - 11:18] Então, olha só, o que eu fiz aqui?
[11:20 - 11:23] Eu não clonei a variável itens, né?
[11:23 - 11:24] Então, eu tenho um...
[11:24 - 11:25] Continuo tendo um array só.
[11:26 - 11:28] Eu só clonei a linha que eu vou trabalhar.
[11:28 - 11:31] Então, eu peguei um item, né?
[11:31 - 11:32] E coloquei dentro da variável item aqui, ó.
[11:33 - 11:33] Só fiz isso.
[11:34 - 11:36] Então, assim, eu estou clonando uma informação por vez.
[11:37 - 11:37] Lembrando, pessoal,
[11:38 - 11:38] quando eu estou num loop,
[11:39 - 11:40] na hora que acabar o loop,
[11:40 - 11:41] acabou a variável.
[11:42 - 11:43] Ele vai declarar de novo.
[11:43 - 11:46] Então, eu não só não estou clonando,
[11:46 - 11:49] como o item que eu estou montando um cachezinho aqui dele,
[11:49 - 11:51] ele se limpa automaticamente.
[11:52 - 11:56] Então, você tem muitas camadas de otimização aí, né?
[11:57 - 11:58] E no final, o que eu faço aqui?
[11:58 - 12:01] Eu vou lá e retorno aqui o...
[12:01 - 12:03] Esse valor de retorno aqui, né?
[12:03 - 12:05] O legal do retorno,
[12:05 - 12:08] no caso aqui desse node no modo all items,
[12:09 - 12:11] é que o Antoine, ele pega um array simples
[12:11 - 12:13] e o próprio Antoine converte esse array
[12:13 - 12:14] no padrão que ele precisa.
[12:15 - 12:17] Lá no modo each item, né?
[12:17 - 12:20] Eu tenho que devolver um input.itens, né?
[12:20 - 12:21] Input.item.
[12:21 - 12:22] Aqui não.
[12:22 - 12:23] Porque eu devolvo qualquer coisa,
[12:23 - 12:25] ele já processa a informação para mim,
[12:25 - 12:27] adapta para o formato que o Antoine trabalha
[12:27 - 12:29] e continua o seu workflow.
[12:29 - 12:32] Então, pensaram nisso também para a gente, né?
[12:32 - 12:33] Então, para vocês verem, pessoal,
[12:33 - 12:36] como é que tem dois modos de uso
[12:36 - 12:38] do node code, né?
[12:38 - 12:41] O modo each item e o modo all items, né?
[12:41 - 12:44] E dentro do modo all items aqui,
[12:45 - 12:46] tem essas três maneiras de vocês
[12:46 - 12:49] passarem pela informação.
[12:49 - 12:51] Quando que vocês vão utilizar isso daqui?
[12:52 - 12:55] Em casos mais específicos, né?
[12:55 - 12:57] Mas nesse modelo que eu falei para vocês, né?
[12:57 - 12:58] Quando você tem que buscar a informação
[12:58 - 12:58] de vários nodes,
[12:59 - 13:01] às vezes você vai fazer um cálculo de nota,
[13:02 - 13:03] lá no modo each item,
[13:04 - 13:06] eu tenho que ficar toda hora buscando
[13:06 - 13:07] todos os dados do node anterior.
[13:08 - 13:10] Isso aí dá um consumo de memória.
[13:10 - 13:11] Porque imagina o seguinte,
[13:11 - 13:13] vamos supor que tem quatro itens lá, né?
[13:14 - 13:15] Então, para cada um desses quatro,
[13:16 - 13:18] eu vou buscar a informação de todos os anteriores.
[13:18 - 13:19] Então, no final das contas,
[13:19 - 13:22] eu vou ter 16 itens na memória, né?
[13:22 - 13:24] Cada um ali com quatro, né?
[13:24 - 13:25] Aqui não.
[13:25 - 13:26] Aqui eu já estou com todos na memória.
[13:27 - 13:29] Eu vou referenciar ele mesmo, no caso, né?
[13:30 - 13:31] Então, tem essa questão, tá, pessoal?
[13:32 - 13:34] Estudem essa questão de loop,
[13:34 - 13:36] estudem essa questão de processamento de dados,
[13:36 - 13:37] porque esse cara aqui,
[13:37 - 13:38] esse Node Code,
[13:38 - 13:39] ele não está aqui à toa.
[13:40 - 13:43] Ele está aqui porque eu abro uma porta enorme para o Node 20,
[13:44 - 13:46] para quem quer avançar aí,
[13:46 - 13:48] incrementar o uso da ferramenta, né?
[13:48 - 13:50] E incrementa muito o uso da ferramenta,
[13:51 - 13:53] e para quem precisa trabalhar com workflows mais complexos.
[13:54 - 13:55] Todos vocês que estão aqui,
[13:55 - 13:58] vocês já perceberam que vocês começam
[13:58 - 14:00] arrastando dois componentes para a tela,
[14:00 - 14:02] daqui a pouco tem seis componentes na tela,
[14:02 - 14:04] daqui a pouco você tem um monte de suíte,
[14:04 - 14:05] um monte de informação ali,
[14:05 - 14:07] vocês estão querendo montar workflows
[14:07 - 14:10] que vocês nem sabiam que precisavam montar.
[14:10 - 14:11] Então, para vocês,
[14:11 - 14:13] todo mundo aqui já passou por isso daí, né?
[14:13 - 14:16] Então, é importante pensar na otimização
[14:16 - 14:18] e também pensar nesse cara aqui, ó,
[14:18 - 14:20] que aí a conversa fica séria, né?
[14:20 - 14:22] Quando chega nesse cara aqui,
[14:22 - 14:25] dá realmente para brincar bastante com a ferramenta, né?
[14:25 - 14:26] E brincar sério, né?
[14:26 - 14:29] Fazer tarefas bem mais avançadas aí, tá bom?

---

## 📄 Transcrição Integral Contínua

Nessa aula que eu vou mostrar para vocês como que eu vou utilizar o Node Code para trabalhar no modo Function, no modo All Items, que é o nome que ele dá agora para isso daí.
Então eu tenho aqui o mesmo conjuntinho de dados que eu utilizei na aula anterior, mas eu vou utilizar ela de uma maneira diferente com vocês agora aqui.
Quando você configurar o Node Code, a gente utilizou o RONS for each item, então eu vou pegar cada item que estiver entrando, eu vou rodar o código e eu vou devolver esse cara para Output.
Nesse modo aqui não, nesse modo aqui o que acontece? Ele vai pegar tudo que está entrando, vai colocar tudo dentro do contexto do Node Function, eu vou processar e devolver tudo de uma vez.
É importante vocês entenderem, né? Comentei na aula passada também, que aqui o consumo de memória é maior, porque eu estou lidando com tudo de uma vez, né?
Então no outro, entra o Luiz, entrou o Luiz ali, cabitezinho de memória, de processamento, né?
Agora se eu tiver 50 mil itens, eu estou clonando 50 mil itens de uma vez para o Node, e eu vou rodar código para os 50 de uma vez.
Então isso aí pode atrapalhar vocês.
Comentei com vocês, né?
Geralmente a gente usa no modo each item, né?
A gente usava geralmente o function item, né?
Esse modo aqui são situações muito específicas mesmo que vocês vão utilizar, tá?
Mas é importante saber que ele tem, tá?
E o cuidado sempre com o consumo de memória, sempre, né?
O seu workflow está ali rodando várias coisas ao mesmo tempo, né?
Se você estiver rodando em fila, você tem vários workflows rodando ao mesmo tempo, né?
E tem que ter o cuidado de trabalhar com a memória.
Aqui nesse code, no modo all itens, eu fiz o mesmo exemplo que eu fiz no each item.
A diferença que vai ter aqui, ó, é que lá no each item, eu busquei, dentro do contexto aqui do Node Code,
input item JSON, né?
Para poder pegar os dados do input.
Aqui não, ó.
Aqui eu não tenho isso daí.
Aqui eu vou ter um input all.
Ou seja, eu tenho que buscar, nesse método all, todos os dados que estão entrando aqui de uma vez, tá?
E uma vez que eu preenchi a minha variável itens, com todos esses dados aí,
eu vou ter que fazer um loop por ele.
Eu vou ter que fazer um...
Vou ter que iterar esse meu array, né?
Então lá no function item, vamos dizer assim, o function item faz isso para a gente.
O Node Code utilizando no modo each item.
Ele faz isso para a gente.
Aqui não, que sou eu que tenho que fazer.
A maior diferença desses dois modos é essa.
No modo each item, ele interage para a gente.
No modo all items, eu tenho que montar a interação.
No modo each item, eu não tenho que me preocupar com a memória tanto assim,
porque já está vindo um por um ali.
Aqui eu tenho que me preocupar com a memória, que está entrando uma pancada de informação aqui.
Dependendo da pancada, do tamanho da informação que está entrando aqui, pode gerar problema para vocês de desempenho e travamento.
Então uma vez que eu tenho esse array aqui, é só eu fazer um for each nele, né?
E aqui eu nomeei esse Node como for each para mostrar para vocês que tem três maneiras de vocês executarem esse loop aqui dentro.
O JavaScript tem diversos tipos de loop que a gente pode fazer, né?
Então eu vou focar aqui no for each, no for off e no for.
Então olha só.
Essa sintaxe aqui, ela é um pouco mais amigável de trabalhar.
Então o que eu estou fazendo aqui, ó.
Eu estou pegando dentro do itens, eu vou fazer um for each.
Esse loop for, ele pega item por item do array, né?
Então eu tenho todos os itens, todos esses quatro alunos aqui na variável itens.
O que eu estou informando aqui para o NETWIN?
Olha aí, NETWIN.
Para cada um, né?
Para for each, para cada um, eu vou rodar essa função aqui, ó.
Essa função aqui, ela recebe um parâmetro item.
Então o JavaScript vai montar o que para a gente?
Vai pegar o itens, com quatro itens, né?
Para cada um desses, ele vai colocar dentro da variável item,
para que eu possa trabalhar aqui dentro, ó.
Então eu vou me referenciar a cada aluno como item.
Então, item.json.nome.
Do mesmo modo que eu utilizo lá no function item, né?
No modo each item.
Então, para vocês, é uma questão de gosto, né?
Além da questão de uso de memória, é uma questão de gosto.
Aqui tem muito mais poder, né?
Muito mais poder.
Agora, no restante, o uso é exatamente igual, tá?
Você vai ter que se preocupar em fazer o seu loop
para passar por um por um dos alunos, né?
Então eu fiz aqui o meu itens.it.item, coloquei a função, né?
E aqui dentro eu posso trabalhar do mesmo modo que eu trabalhei, né?
Item.json.nome.toLowerCase, né?
Então, resolvi ele até com menos linhas do que o outro, né?
Mas para vocês verem que basicamente é essa diferença aqui, tá?
O JavaScript, ele permite ainda que você utilize o for off.
Então, eu tenho aqui, ó, for item dentro de itens, né?
Ele vai fazer esse loop para mim.
A diferença aqui, pessoal, é a seguinte.
Aqui no for each, né?
Eu estou usando um closure aqui dentro, né?
Eu estou pegando, estou rodando uma função aqui dentro.
Então, eu estou pegando um item do array,
eu estou separando esse item do array,
eu estou rodando uma função para ele.
Aqui não, aqui eu estou realmente trabalhando um for item por item.
No modelo cursor, vamos dizer assim, né?
O uso de memória aqui é maior do que o uso de memória aqui, tá?
Porque aqui ele está pegando o item, rodando a função dentro do item.
Aqui ele está literalmente separando mesmo o item do array.
Ele está aqui dentro, ó.
Quando chega, vai processar o código aqui dentro,
só está mesmo ali dentro esse item aqui do array, né?
Então, assim, o desempenho aqui é um pouco melhor, né?
Para quem estiver trabalhando com volume grande de dados,
é recomendado utilizar esse modo aqui, né?
Que é o off, do que utilizar aquele for each, tá bom?
Apesar daquele for each ser mais elegante,
é mais fácil de entender o que está acontecendo ali, né?
Olhando, lendo o código, né?
Esse daqui, ele tem um desempenho melhor, tá bom?
E no geral, no resto, ele é exatamente igual.
Só muda mesmo a sintaxe aqui, ó, do loop, né?
Então, aqui eu tenho for item of itens.
Aqui eu vou ter o itens for each
e a função que eu estou rodando para esse item.
E um terceiro modo de fazer isso é usar o clássico for, né?
Onde eu vou definir a quantidade de vezes que eu quero rodar esse item, né?
Esse loop.
E eu vou me referenciar aos itens aqui do meu input
através do índice dele.
Então, para quem entende o conceito de índice,
fica até um pouco mais fácil entender, mas é o seguinte.
Esse Luiz aqui, ó, ele tem um índice zero.
Ele é o primeiro item da lista.
Na programação, o primeiro é zero.
A Grazi é o um,
o Thiago é o dois,
o loop é o três.
Apesar de eu ter quatro,
na linguagem normal,
nós trabalhamos um, dois, três, quatro.
Na programação, é sempre zero, um, dois e três, tá?
Então, o que eu estou fazendo aqui, né?
Eu estou passando pela...
Eu estou criando um loop.
Eu vou criar uma variável chamada i.
Essa variável i, ela só existe dentro do contexto do loop, né?
Então, dentro desse loop aqui, ó,
esse i existe.
Aqui antes do loop ele não existe.
Aqui depois do loop ele não existe, né?
Então, eu estou criando esse i.
Eu vou falar assim, ó,
roda para mim esse loop começando do zero
até que o valor de i seja menor do que o tamanho do array.
Então, complica um pouco mais pensar essa maneira da programação, né?
Para quem já trabalha com programação, beleza.
Mas eu entendo que é um modo mais complicado, né?
A vantagem de trabalhar aqui, pessoal,
é que eu vou ter um desempenho até melhor do que o outro.
Por quê?
Porque quando eu faço um for-ish,
ou eu faço um for-off,
eu ainda estou clonando informação.
Vamos dizer assim, né?
Eu estou ainda pegando um array
e eu estou criando uma cópiazinha dele
para poder fazer o loop.
Então, em algum momento ali,
eu vou ter um uso duplicado de memória, né?
No for-off um pouco mais,
no for-off um pouco menos,
no for-ish um pouco mais, né?
Mas eu ainda vou ter essa questão de duplicar a informação.
Então, quem for trabalhar com otimização de sistemas,
quem for trabalhar com volume grande de informação,
tem que preocupar até com isso.
O quanto eu estou clonando?
Porque o seu servidor aí tem um giga de memória, né?
Então, eu tenho que preocupar com isso daí, né?
Ah, Luiz, o meu servidor ainda tem 16 giga de memória.
Ainda é um limite.
É um limite gigante?
É, mas ainda tem um limite.
Se você colocar muita informação para processar aqui,
ele vai travar do mesmo jeito, né?
Então, assim, é importante vocês entenderem
que dentro, até o tipo de loop que vocês fazem
pode dar um impacto aí no desempenho do seu workflow,
no desempenho do servidor, né?
Então, desse modo aqui, eu não estou duplicando informação nenhuma, né?
Eu estou buscando dentro do itens,
inclusive eu poderia modificar o item direto, né?
Então, assim, eu não só tenho, não estou duplicando,
como eu estou, para o computador é muito mais fácil fazer isso daí, né?
Então, quem for trabalhar, pessoal, como programador,
quem tem a ideia de um dia,
ah, Luiz, eu quero fazer um curso de programação,
isso aqui é um item que faz parte da carreira, né?
Programadores que se importam com isso,
eles ganham até um pouco mais,
porque você consegue montar grandes sistemas
utilizando menos recursos, né?
Com certeza alguém aqui já ouviu falar assim,
ah, o sistema lá é mal feito, entendeu?
Ele não é mal feito porque ele está quebrado
ou porque ele não está com a cara boa, não é isso.
É que, às vezes, não se preocupou com isso daqui, né?
E aí, no uso do dia a dia,
ele realmente acaba usando mais recursos que ele precisava,
ele acabou travando,
ele não travou porque ele é mal feito, assim, né?
Travou porque o programador ali
ficou clonando a informação dentro de um loop
e aí usou mais memória do que devia.
Então, é importante vocês terem essa noção, tá, gente?
Quem for trabalhar para terceiro, mais ainda.
Quem for trabalhar para público enterprise, mais ainda.
Porque lá você vai ter, às vezes, um supervisor,
alguém que vai verificar isso daí, né?
Então, eu trouxe para vocês isso daqui, né?
Para que vocês entendam que,
apesar do Anitone ser uma ferramentinha muito simples
no uso dela,
dá para complicar bastante ali, viu?
E dá para otimizar também, né?
Então, vai da habilidade de quem está manuseando ali a ferramenta, né?
Então, olha só, o que eu fiz aqui?
Eu não clonei a variável itens, né?
Então, eu tenho um...
Continuo tendo um array só.
Eu só clonei a linha que eu vou trabalhar.
Então, eu peguei um item, né?
E coloquei dentro da variável item aqui, ó.
Só fiz isso.
Então, assim, eu estou clonando uma informação por vez.
Lembrando, pessoal,
quando eu estou num loop,
na hora que acabar o loop,
acabou a variável.
Ele vai declarar de novo.
Então, eu não só não estou clonando,
como o item que eu estou montando um cachezinho aqui dele,
ele se limpa automaticamente.
Então, você tem muitas camadas de otimização aí, né?
E no final, o que eu faço aqui?
Eu vou lá e retorno aqui o...
Esse valor de retorno aqui, né?
O legal do retorno,
no caso aqui desse node no modo all items,
é que o Antoine, ele pega um array simples
e o próprio Antoine converte esse array
no padrão que ele precisa.
Lá no modo each item, né?
Eu tenho que devolver um input.itens, né?
Input.item.
Aqui não.
Porque eu devolvo qualquer coisa,
ele já processa a informação para mim,
adapta para o formato que o Antoine trabalha
e continua o seu workflow.
Então, pensaram nisso também para a gente, né?
Então, para vocês verem, pessoal,
como é que tem dois modos de uso
do node code, né?
O modo each item e o modo all items, né?
E dentro do modo all items aqui,
tem essas três maneiras de vocês
passarem pela informação.
Quando que vocês vão utilizar isso daqui?
Em casos mais específicos, né?
Mas nesse modelo que eu falei para vocês, né?
Quando você tem que buscar a informação
de vários nodes,
às vezes você vai fazer um cálculo de nota,
lá no modo each item,
eu tenho que ficar toda hora buscando
todos os dados do node anterior.
Isso aí dá um consumo de memória.
Porque imagina o seguinte,
vamos supor que tem quatro itens lá, né?
Então, para cada um desses quatro,
eu vou buscar a informação de todos os anteriores.
Então, no final das contas,
eu vou ter 16 itens na memória, né?
Cada um ali com quatro, né?
Aqui não.
Aqui eu já estou com todos na memória.
Eu vou referenciar ele mesmo, no caso, né?
Então, tem essa questão, tá, pessoal?
Estudem essa questão de loop,
estudem essa questão de processamento de dados,
porque esse cara aqui,
esse Node Code,
ele não está aqui à toa.
Ele está aqui porque eu abro uma porta enorme para o Node 20,
para quem quer avançar aí,
incrementar o uso da ferramenta, né?
E incrementa muito o uso da ferramenta,
e para quem precisa trabalhar com workflows mais complexos.
Todos vocês que estão aqui,
vocês já perceberam que vocês começam
arrastando dois componentes para a tela,
daqui a pouco tem seis componentes na tela,
daqui a pouco você tem um monte de suíte,
um monte de informação ali,
vocês estão querendo montar workflows
que vocês nem sabiam que precisavam montar.
Então, para vocês,
todo mundo aqui já passou por isso daí, né?
Então, é importante pensar na otimização
e também pensar nesse cara aqui, ó,
que aí a conversa fica séria, né?
Quando chega nesse cara aqui,
dá realmente para brincar bastante com a ferramenta, né?
E brincar sério, né?
Fazer tarefas bem mais avançadas aí, tá bom?
