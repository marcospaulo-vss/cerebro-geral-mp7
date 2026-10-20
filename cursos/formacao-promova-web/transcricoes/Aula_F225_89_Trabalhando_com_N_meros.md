---
tipo: transcricao-aula
curso: Formação - Promova Web
especialista: Luiz Eduardo Oliveira Fonseca (Promovaweb)
modulo: "03. Integração N8N"
submodulo: "7 Trabalhando com Node Code no N8N (Módulo Básico)"
tag: "#F225"
message_id: 227
tamanho_mb: 61.89
atualizado: 2026-10-19
---

# #F225 89. Trabalhando com Números

- **Curso:** [[cursos/formacao-promova-web/CURSO|Formação - Promova Web (Luiz Eduardo Fonseca)]]
- **Módulo:** `03. Integração N8N` | **Submódulo:** `7 Trabalhando com Node Code no N8N (Módulo Básico)`
- **Tamanho do Arquivo Original:** `61.89 MB`
- **Cérebro de Referência:** [[cerebros_referencias/Luiz_Eduardo_Promovaweb/PERFIL_E_FRAMEWORKS|Dossiê Promovaweb]]
- **Voltar ao Índice:** [[cursos/formacao-promova-web/00_INDICE_FORMACAO_PROMOVA_WEB|Índice de Aulas]]

---

## ⏱️ Transcrição Detalhada com Carimbos de Tempo

[00:00 - 00:27] Nesse workflow eu vou exemplificar para vocês o uso de números no JavaScript. Então aqui, o que eu fiz? Eu criei um set com um número e uma string. Então a gente pode ver que eu tenho o valor aqui como número e como string. Lembrando que a string no N9N vai ficar sempre azul ali para a gente.
[00:27 - 00:51] O que acontece? É importante vocês trabalharem a questão do tipo de dado. E geralmente vocês vão ter problema com o tipo de dado, com o número. O JavaScript tem aí uma biblioteca, a gente vai ver depois uma biblioteca de cálculo, mas quando for salvar um banco de dados, a gente vai usar o Mongo depois, é importantíssimo fazer isso aqui no Mongo.
[00:51 - 01:05] Eu poder salvar número como número. Eu salvar letra como letra, data como data. É importante eu ter essa noção. Eu não posso trabalhar tudo como string, trabalhar tudo como texto.
[01:06 - 01:18] Então vocês que estão aí fazendo cálculo, fazendo algum tipo de processamento de dados com números, é importantíssimo garantir que aquela variável ali, ela é um número mesmo.
[01:19 - 01:23] Eu canso de falar para vocês aqui que o Hotmart ele manda para a gente lá no Webhook tudo como string.
[01:24 - 01:31] Então quem já trabalhou com o Hotmart já teve que fazer essa conversão aí de texto para número, né?
[01:32 - 01:39] Mas é sempre bom, mesmo sabendo que o valor que está entrando ali, está entrando como número, é sempre bom você fazer esse cache aqui, né?
[01:39 - 01:40] Você fazer essa conversão.
[01:40 - 01:42] É uma boa prática, né?
[01:42 - 01:45] Na programação, a gente trabalha muito a questão da segurança.
[01:46 - 01:54] Não segurança no sentido de ser seguro, mas a segurança de garantir que as coisas estão dentro de um padrãozinho ali que eu estou trabalhando.
[01:54 - 01:56] Então eu estou seguro que aquele número é um número.
[01:57 - 01:59] Estou seguro que aquela string é uma string, né?
[02:00 - 02:05] Então, aqui no Node Code, por exemplo, o mesmo processo, né?
[02:05 - 02:08] Tanto faz se é um ish, se é um all itens, né?
[02:08 - 02:17] Quando você for incluir numa variável, garantir que o valor da variável é um número, você vai usar aqui o construtor number.
[02:18 - 02:24] Esse number aqui, ele é um item nativo do JavaScript, né?
[02:24 - 02:30] Que qualquer item que tiver aqui dentro, ó, ele vai converter para uma representação numérica e vai devolver.
[02:30 - 02:35] Aqui é importante vocês notarem que no mundo do JavaScript, eu não tenho inteiros.
[02:36 - 02:37] Tudo aqui é um float.
[02:38 - 02:40] Tudo aqui é um valor quebrado, né?
[02:41 - 02:48] Apesar dele poder representar o número na tela como inteiro, internamente ele é um float.
[02:48 - 02:49] Ele é um número quebrado, né?
[02:49 - 02:51] Ele é 1.0, não é 1, entendeu?
[02:52 - 02:59] Então é importante essa noção, pessoal, porque na multilidade de programação, você tem lá o int, big int, longs.
[02:59 - 03:01] Tem vários tipos de informações que são inteiros, né?
[03:02 - 03:06] E aí você tem decimal, float, para poder representar números fracionários, né?
[03:06 - 03:08] Aqui não, aqui é tudo fração, tá?
[03:08 - 03:12] Então ele simplificou e beleza, a gente tem que assumir isso daí, tá bom?
[03:13 - 03:22] Então sempre que você for trabalhar com essa, uma variável numérica, sempre utiliza esse number aqui.
[03:22 - 03:30] Ele vai ajudar você aí a lidar com esse caso aqui, né?
[03:30 - 03:36] E caso o valor que esteja aqui não seja um número, o number não vai gerar um erro.
[03:37 - 03:39] Ele vai retornar para você um num, not a number.
[03:40 - 03:45] Então o valor da variável valor a, por exemplo, aqui ela não seria nem zero, nem um, nada.
[03:45 - 03:50] Seria n-a-n, é uma expressão do javascript para, ó, tentei converter para número, não consegui,
[03:50 - 03:52] estou te informando que ele é um num, né?
[03:52 - 03:53] Um not a number.
[03:53 - 03:55] Mas não gera exceção.
[03:55 - 03:57] Isso que é a vantagem dele, não gera um erro.
[03:57 - 03:59] O meu workflow não para por causa disso, entendeu?
[03:59 - 04:01] E depois a sua função é o quê?
[04:01 - 04:02] É tratar isso aí, tá gente?
[04:03 - 04:04] Trabalhar essa questão, né?
[04:05 - 04:08] Então assim, uma vez que você converteu as variáveis para número,
[04:09 - 04:11] aí, e você tem a certeza, agora tem a garantia,
[04:12 - 04:14] que o que está aqui é número, o que está aqui também é número,
[04:14 - 04:18] você pode fazer uma conta, normal, uma conta comum de número, né?
[04:18 - 04:20] Então eu vou somar o A com o B, por exemplo, né?
[04:21 - 04:23] Então fiquem atentos, tá pessoal?
[04:23 - 04:26] Isso aqui pode parecer uma coisa banal, mas pega muita gente.
[04:27 - 04:30] cansado de ver na consultoria, assim, o cara marca o horário lá,
[04:30 - 04:33] porque, ah Luiz, a conta não está dando certo.
[04:33 - 04:34] Por que não está dando certo a conta?
[04:34 - 04:38] Porque às vezes, em algum, na mesma linha aqui do JSON,
[04:39 - 04:41] tem um item que está como número, tem um item que está como string.
[04:42 - 04:45] O sistema dele lá, que foi gerar o JSON para ele,
[04:46 - 04:47] foi para vocês, pessoal, a internet é uma guerra, né?
[04:47 - 04:49] A informação veio bagunçada mesmo, né?
[04:50 - 04:54] Às vezes o sistema que gerou para ele, por, se fosse um número inteiro,
[04:54 - 04:58] ele colocava como número, se fosse fração, ele põe como string.
[04:58 - 04:59] É comum ver isso daí.
[04:59 - 05:02] Então, às vezes, na hora de você fazer o loop, ele fazia a conta,
[05:03 - 05:05] a conta não dá errado, né?
[05:06 - 05:09] Se tivesse o trabalho de converter para número antes de fazer a conta,
[05:10 - 05:11] beleza, você resolve o problema.
[05:11 - 05:14] Então, um probleminha pequeno, você resolve assim, né?
[05:14 - 05:15] Converte tudo.
[05:15 - 05:16] Vai fazer um cálculo?
[05:16 - 05:17] Converte para número.
[05:18 - 05:19] Vai mandar para uma API?
[05:20 - 05:21] Converte para número.
[05:21 - 05:23] Vai salvar no banco de dados?
[05:23 - 05:26] Mais importante ainda, converte para número, tá?
[05:26 - 05:28] Então, é importante que vocês tenham essa noção, tá, gente?
[05:28 - 05:34] De que é importante tratar o tipo da informação, tá?
[05:34 - 05:36] Um outro ponto importante aqui,
[05:37 - 05:40] é que o JavaScript, ele...
[05:40 - 05:41] O motor dele, né?
[05:41 - 05:42] Onde roda o JavaScript,
[05:43 - 05:47] ele pode ser sensível às configurações que você define.
[05:47 - 05:49] Então, olha só.
[05:49 - 05:53] Aqui no Brasil, a gente usa um padrão de nomenclatura que é o seguinte.
[05:54 - 05:55] Para milhares, né?
[05:55 - 05:58] Eu coloco ponto, para fração eu ponho vírgula.
[05:59 - 06:00] Para fora, ao contrário.
[06:00 - 06:04] Por aí, é vírgula para definir milhares, ponto para definir fração.
[06:05 - 06:07] Isso aí, pessoal, são dois números diferentes.
[06:07 - 06:08] Totalmente diferente.
[06:09 - 06:13] Salvar no banco de dados dá um erro muito grande aí.
[06:13 - 06:17] Então, vocês têm que ficar muito atento, muito atento, né?
[06:17 - 06:19] Quando vocês forem trabalhar com isso daí.
[06:19 - 06:24] E assim, trazer do formato padrão, né?
[06:24 - 06:25] Do formato americano para o brasileiro,
[06:26 - 06:27] é só você fazer o seguinte, ó.
[06:27 - 06:29] Você pega um valor, então aqui, ó.
[06:29 - 06:30] O valor A aqui, né?
[06:30 - 06:33] Que é o 11.6 aqui, ó.
[06:33 - 06:37] No padrão ISO, é 3.6 aqui, ó.
[06:37 - 06:41] Mas eu quero vir aqui e jogar ele para 11,6.
[06:42 - 06:46] Ou seja, vamos por 11 reais e 60 centavos, por exemplo, né?
[06:46 - 06:47] A gente trabalha essa anotação, né?
[06:47 - 06:50] 11,6, não 11.6, né?
[06:50 - 06:53] Então, você pode utilizar uma função para qualquer número,
[06:53 - 06:55] qualquer variável que seja numérica.
[06:56 - 06:58] Você pode utilizar o toLocaleString aqui, ó.
[06:59 - 07:04] E passa o código do locale, nosso caso aqui é pt-br, né?
[07:05 - 07:10] O JavaScript, internamente, sabe como é que são as informações no Brasil.
[07:11 - 07:12] Ele sabe que o número é nesse formato aqui,
[07:13 - 07:15] ele sabe como é que é o formato de data nosso.
[07:15 - 07:18] Internamente, as linguagens de programação têm essa informação, né?
[07:18 - 07:21] Então, para você ver como é que é uma linguagem poderosa, né?
[07:21 - 07:22] Nesse sentido, né?
[07:22 - 07:27] Eu pego um número que está no padrão e eu simplesmente adapto ele para o Brasil dessa maneira.
[07:28 - 07:29] Luiz, na Rússia é diferente.
[07:30 - 07:32] Colocaria aqui o Rú, né?
[07:33 - 07:35] Ah, eu vou pegar do Brasil para outro lugar.
[07:35 - 07:37] É só você colocar o S, por exemplo, aqui.
[07:38 - 07:43] Então, para você ver como é que é simples fazer essa conversão de localização da informação, tá?
[07:44 - 07:48] Geralmente, eu não vou salvar assim no banco de dados, tá, gente?
[07:48 - 07:48] Não vou.
[07:49 - 07:50] Eu vou salvar assim, tá?
[07:51 - 07:52] Sempre o formato ISO, né?
[07:53 - 07:54] Separando por ponto, tá bom?
[07:55 - 07:56] Mas é importante...
[07:56 - 08:00] Geralmente, você usa isso daqui para poder exibir na tela, né?
[08:00 - 08:03] E o interessante de falar para vocês aqui em relação a esse código
[08:03 - 08:07] é que como a gente vai abordar nos cursos também, né?
[08:07 - 08:13] A questão do NoCode, lá no AppSmith, no Tooljet, você vai usar essa mesma regra aqui
[08:13 - 08:15] para poder formatar a informação na tela.
[08:16 - 08:19] Então, no seu banco de dados ou na sua API, está no formato.
[08:20 - 08:24] Na hora de exibir para o usuário final, você pode exibir ele de acordo com a qualidade dele, né?
[08:24 - 08:27] Fica mais bonitinho até de você fazer isso daí, né?
[08:28 - 08:32] Um outro ponto interessante aqui é que o JavaScript consegue ir um pouco além, né?
[08:32 - 08:33] Nesse sentido.
[08:33 - 08:37] E é interessante ver que o N2N dá suporte para isso também.
[08:37 - 08:42] Funções internas do próprio JavaScript que estão disponíveis aqui no NodeCode, né?
[08:42 - 08:44] Por exemplo, ó...
[08:44 - 08:51] Esse INTL aqui é uma biblioteca do JavaScript para trabalhar a internacionalização das aplicações.
[08:52 - 08:54] Então, eu estou pegando uma informação, aqui no caso, né?
[08:54 - 08:55] 11.6.
[08:57 - 09:01] A Sara está navegando no site da PowerTik e a Sara está no Brasil.
[09:02 - 09:04] Então, eu consigo ir lá e ver a preferência da sala.
[09:04 - 09:10] A Sara está no Brasil, ela configurou o meu sistema para mostrar informações para ela no padrão brasileiro.
[09:10 - 09:12] No padrão português do Brasil, né?
[09:13 - 09:17] Então, na hora que eu for exibir para a Sara um valor monetário, né?
[09:17 - 09:19] Eu vou usar esse format number aqui, ó.
[09:20 - 09:21] Format number.
[09:21 - 09:21] Então, eu vou usar INTL.
[09:22 - 09:22] Format number.
[09:23 - 09:24] Para português do Brasil.
[09:25 - 09:28] O estilo monetário, né?
[09:28 - 09:33] Ocurrência aqui é o BRL, que é o nosso R cifrão, né?
[09:33 - 09:37] Então, olha como é que fica simples, né?
[09:37 - 09:40] De você poder fazer essa jogadinha aqui.
[09:41 - 09:43] Lembrando sempre, eu nunca vou salvar isso aqui no banco de dados.
[09:44 - 09:47] Isso aqui eu estou pegando a minha informação, processando e exibindo para o usuário.
[09:48 - 09:52] Ah, Luiz, eu quero mandar no e-mail aqui para a pessoa o valor do curso, né?
[09:52 - 09:55] Então, eu salvaria o valor do curso lá como um número normal.
[09:56 - 10:00] Mas na hora de montar o e-mail, na hora de processar a informação, deixar bonitinha para a pessoa poder ler,
[10:01 - 10:02] eu vou fazer isso daqui, ó.
[10:02 - 10:08] Para ela poder ler aquele valor que está no banco de dados, como R cifrão espaço 1160.
[10:09 - 10:14] Faz mais sentido para a pessoa ver isso daqui como valor do curso, do que isso aqui como valor do curso.
[10:15 - 10:15] Entendeu?
[10:15 - 10:17] Então, para vocês entenderem essa questão do processamento.
[10:18 - 10:21] Eu processo informação nem sempre para salvar.
[10:21 - 10:23] Eu processo para exibir.
[10:23 - 10:26] Lá no AppSmith, no Tooljet, vai ser comum fazer isso daqui.
[10:27 - 10:30] A gente vai usar bastante formatação de informação, né?
[10:30 - 10:35] Porque ela está sempre salva de um jeito no banco, e eu vou sempre querer exibir ela de outro modo, né?
[10:36 - 10:38] Mas para vocês verem como é que dentro do N20 também tem isso daqui.
[10:39 - 10:42] Para quem manda mensagem para o WhatsApp, constrói a mensagem aqui dentro,
[10:43 - 10:45] é legal ter esse carinho aqui de tratar a informação.
[10:46 - 10:50] Ah, Luiz, a pessoa no meu bot aqui do WhatsApp, eu vou mandar lá o valor do pedido.
[10:51 - 10:53] Manda sim, manda formatadinho assim o valor do pedido para a pessoa.
[10:54 - 11:00] De acordo com o nosso idioma, a pessoa vai entender o que você está fazendo, né?
[11:00 - 11:03] Eu já recebi de bot aqui, isso daqui é desse jeito aqui, né?
[11:03 - 11:04] Eu sei, né?
[11:04 - 11:05] Mas tem gente que não sabe, entendeu?
[11:06 - 11:07] Estranha ver esse valor aqui, né?
[11:08 - 11:10] O seu pedido ficou em 15.2.
[11:11 - 11:12] Você fala, caramba, o que que...
[11:12 - 11:14] Será que é o número do pedido, né?
[11:14 - 11:19] Então, assim, é melhor você exibir R, cifrão, 15,20.
[11:19 - 11:22] A pessoa entende que são 15 reais e 20 centavos, né?
[11:23 - 11:26] Então, são pequenos detalhes, pessoal, que fazem a diferença, tá?
[11:26 - 11:28] Processar a informação nem sempre é para salvar no banco.
[11:29 - 11:31] Às vezes é só para exibir mesmo, tá?
[11:31 - 11:36] Quem trabalha com o Maltic, aqui sabe que a gente está sempre tendo problema para exibir uma informação no Maltic, né?
[11:36 - 11:38] O Maltic não dá essa facilidade para a gente.
[11:39 - 11:44] De eu poder ir lá e formatar a data no nosso formato, valores no nosso formato, né?
[11:44 - 11:46] Aqui não, aqui eu tenho essa flexibilidade, tá?
[11:46 - 11:48] Então, eu vou deixar para vocês...
[11:48 - 11:59] E nessa aula também vai ter ali algumas referências para vocês em relação a números para que vocês possam aplicar no workflow de vocês e melhorar a comunicação, às vezes, né?
[11:59 - 12:03] E também padronizar melhor a informação, tá bom?
[12:04 - 12:06] Alguém tem algum comentário, pessoal?
[12:06 - 12:06] Alguma dúvida?
[12:08 - 12:09] Até aqui?
[12:10 - 12:10] Tá tranquilo?
[12:12 - 12:15] Estou continuando aqui em relação aos números ainda.
[12:16 - 12:18] Mostrei para vocês a conversão, tudo, né?
[12:18 - 12:22] Mas, às vezes, eu quero realmente trabalhar com os números.
[12:22 - 12:30] Por exemplo, é comum você fazer um cálculo e retornar lá nove pontos, mais uns seis dígitos.
[12:31 - 12:34] E a gente não usa esse padrão aqui, com exceção de posto de gasolina.
[12:34 - 12:36] Que mostra três dígitos, né?
[12:36 - 12:38] No nosso padrão, geralmente, eu trabalho com dois dígitos, né?
[12:39 - 12:44] Então, por exemplo, se eu criar uma variável aqui, eu vou fazer direto para vocês verem aqui, tá?
[12:45 - 12:52] Item ponto valor igual nove pontos seis sete oito nove, aqui, ó.
[12:53 - 12:59] Às vezes, você faz um cálculo, faz uma conta, vem desse jeito para você o valor, né?
[12:59 - 13:04] O JavaScript trabalha com um ponto flutuante grande ali, né?
[13:04 - 13:07] Na questão dos valores, né?
[13:07 - 13:11] Mas, não, eu quero exibir só o nove ponto meia sete, né?
[13:11 - 13:12] E aí, de novo, né?
[13:13 - 13:17] Geralmente, você quer fazer isso para exibir informação para o usuário, né?
[13:17 - 13:21] Então, não posso exibir assim para o usuário, né?
[13:21 - 13:26] Imagina o Tiago ali, o Felipe vai mandar um valor do pedido para o cliente, ó.
[13:26 - 13:29] Seu pedido ficou nove ponto seis sete oito nove.
[13:29 - 13:33] Caramba, cara, eu pedi um salgadinho e ficou tudo isso aí.
[13:34 - 13:35] Não é assim que a gente exibe, né?
[13:35 - 13:38] O JavaScript deixa você fazer o quê?
[13:38 - 13:40] Eu posso utilizar aqui no meu número, né?
[13:40 - 13:44] Então, item ponto valor, to, né?
[13:44 - 13:48] Quando você pode formatar esse valor, pensa aqui, ó.
[13:48 - 13:49] To precision.
[13:51 - 13:56] Esse precision, ele deixa você informar para o JavaScript
[13:56 - 14:01] qual que é a quantidade de casos decimais de precisão
[14:01 - 14:03] você quer para aquele número, né?
[14:04 - 14:08] Lembrando que ele vai fazer um pequeno arredondamento ali para você, né?
[14:08 - 14:09] Então, vamos supor assim, ó.
[14:09 - 14:11] Se eu colocar três agora aqui, por exemplo, ó.
[14:13 - 14:16] Ele vai mostrar para mim o número de uma outra precisão.
[14:16 - 14:18] Esse número gigantão que eu fiz ali, ó.
[14:18 - 14:18] Olha lá.
[14:19 - 14:20] Nove ponto meia oito, tá vendo?
[14:21 - 14:25] Então, aquele meia sete virou meia oito agora, né?
[14:25 - 14:27] Então, pessoal, é importante ter essa noção
[14:27 - 14:32] que você pode trabalhar a informação dessa maneira aqui, tá?
[14:32 - 14:33] Tá?

---

## 📄 Transcrição Integral Contínua

Nesse workflow eu vou exemplificar para vocês o uso de números no JavaScript. Então aqui, o que eu fiz? Eu criei um set com um número e uma string. Então a gente pode ver que eu tenho o valor aqui como número e como string. Lembrando que a string no N9N vai ficar sempre azul ali para a gente.
O que acontece? É importante vocês trabalharem a questão do tipo de dado. E geralmente vocês vão ter problema com o tipo de dado, com o número. O JavaScript tem aí uma biblioteca, a gente vai ver depois uma biblioteca de cálculo, mas quando for salvar um banco de dados, a gente vai usar o Mongo depois, é importantíssimo fazer isso aqui no Mongo.
Eu poder salvar número como número. Eu salvar letra como letra, data como data. É importante eu ter essa noção. Eu não posso trabalhar tudo como string, trabalhar tudo como texto.
Então vocês que estão aí fazendo cálculo, fazendo algum tipo de processamento de dados com números, é importantíssimo garantir que aquela variável ali, ela é um número mesmo.
Eu canso de falar para vocês aqui que o Hotmart ele manda para a gente lá no Webhook tudo como string.
Então quem já trabalhou com o Hotmart já teve que fazer essa conversão aí de texto para número, né?
Mas é sempre bom, mesmo sabendo que o valor que está entrando ali, está entrando como número, é sempre bom você fazer esse cache aqui, né?
Você fazer essa conversão.
É uma boa prática, né?
Na programação, a gente trabalha muito a questão da segurança.
Não segurança no sentido de ser seguro, mas a segurança de garantir que as coisas estão dentro de um padrãozinho ali que eu estou trabalhando.
Então eu estou seguro que aquele número é um número.
Estou seguro que aquela string é uma string, né?
Então, aqui no Node Code, por exemplo, o mesmo processo, né?
Tanto faz se é um ish, se é um all itens, né?
Quando você for incluir numa variável, garantir que o valor da variável é um número, você vai usar aqui o construtor number.
Esse number aqui, ele é um item nativo do JavaScript, né?
Que qualquer item que tiver aqui dentro, ó, ele vai converter para uma representação numérica e vai devolver.
Aqui é importante vocês notarem que no mundo do JavaScript, eu não tenho inteiros.
Tudo aqui é um float.
Tudo aqui é um valor quebrado, né?
Apesar dele poder representar o número na tela como inteiro, internamente ele é um float.
Ele é um número quebrado, né?
Ele é 1.0, não é 1, entendeu?
Então é importante essa noção, pessoal, porque na multilidade de programação, você tem lá o int, big int, longs.
Tem vários tipos de informações que são inteiros, né?
E aí você tem decimal, float, para poder representar números fracionários, né?
Aqui não, aqui é tudo fração, tá?
Então ele simplificou e beleza, a gente tem que assumir isso daí, tá bom?
Então sempre que você for trabalhar com essa, uma variável numérica, sempre utiliza esse number aqui.
Ele vai ajudar você aí a lidar com esse caso aqui, né?
E caso o valor que esteja aqui não seja um número, o number não vai gerar um erro.
Ele vai retornar para você um num, not a number.
Então o valor da variável valor a, por exemplo, aqui ela não seria nem zero, nem um, nada.
Seria n-a-n, é uma expressão do javascript para, ó, tentei converter para número, não consegui,
estou te informando que ele é um num, né?
Um not a number.
Mas não gera exceção.
Isso que é a vantagem dele, não gera um erro.
O meu workflow não para por causa disso, entendeu?
E depois a sua função é o quê?
É tratar isso aí, tá gente?
Trabalhar essa questão, né?
Então assim, uma vez que você converteu as variáveis para número,
aí, e você tem a certeza, agora tem a garantia,
que o que está aqui é número, o que está aqui também é número,
você pode fazer uma conta, normal, uma conta comum de número, né?
Então eu vou somar o A com o B, por exemplo, né?
Então fiquem atentos, tá pessoal?
Isso aqui pode parecer uma coisa banal, mas pega muita gente.
cansado de ver na consultoria, assim, o cara marca o horário lá,
porque, ah Luiz, a conta não está dando certo.
Por que não está dando certo a conta?
Porque às vezes, em algum, na mesma linha aqui do JSON,
tem um item que está como número, tem um item que está como string.
O sistema dele lá, que foi gerar o JSON para ele,
foi para vocês, pessoal, a internet é uma guerra, né?
A informação veio bagunçada mesmo, né?
Às vezes o sistema que gerou para ele, por, se fosse um número inteiro,
ele colocava como número, se fosse fração, ele põe como string.
É comum ver isso daí.
Então, às vezes, na hora de você fazer o loop, ele fazia a conta,
a conta não dá errado, né?
Se tivesse o trabalho de converter para número antes de fazer a conta,
beleza, você resolve o problema.
Então, um probleminha pequeno, você resolve assim, né?
Converte tudo.
Vai fazer um cálculo?
Converte para número.
Vai mandar para uma API?
Converte para número.
Vai salvar no banco de dados?
Mais importante ainda, converte para número, tá?
Então, é importante que vocês tenham essa noção, tá, gente?
De que é importante tratar o tipo da informação, tá?
Um outro ponto importante aqui,
é que o JavaScript, ele...
O motor dele, né?
Onde roda o JavaScript,
ele pode ser sensível às configurações que você define.
Então, olha só.
Aqui no Brasil, a gente usa um padrão de nomenclatura que é o seguinte.
Para milhares, né?
Eu coloco ponto, para fração eu ponho vírgula.
Para fora, ao contrário.
Por aí, é vírgula para definir milhares, ponto para definir fração.
Isso aí, pessoal, são dois números diferentes.
Totalmente diferente.
Salvar no banco de dados dá um erro muito grande aí.
Então, vocês têm que ficar muito atento, muito atento, né?
Quando vocês forem trabalhar com isso daí.
E assim, trazer do formato padrão, né?
Do formato americano para o brasileiro,
é só você fazer o seguinte, ó.
Você pega um valor, então aqui, ó.
O valor A aqui, né?
Que é o 11.6 aqui, ó.
No padrão ISO, é 3.6 aqui, ó.
Mas eu quero vir aqui e jogar ele para 11,6.
Ou seja, vamos por 11 reais e 60 centavos, por exemplo, né?
A gente trabalha essa anotação, né?
11,6, não 11.6, né?
Então, você pode utilizar uma função para qualquer número,
qualquer variável que seja numérica.
Você pode utilizar o toLocaleString aqui, ó.
E passa o código do locale, nosso caso aqui é pt-br, né?
O JavaScript, internamente, sabe como é que são as informações no Brasil.
Ele sabe que o número é nesse formato aqui,
ele sabe como é que é o formato de data nosso.
Internamente, as linguagens de programação têm essa informação, né?
Então, para você ver como é que é uma linguagem poderosa, né?
Nesse sentido, né?
Eu pego um número que está no padrão e eu simplesmente adapto ele para o Brasil dessa maneira.
Luiz, na Rússia é diferente.
Colocaria aqui o Rú, né?
Ah, eu vou pegar do Brasil para outro lugar.
É só você colocar o S, por exemplo, aqui.
Então, para você ver como é que é simples fazer essa conversão de localização da informação, tá?
Geralmente, eu não vou salvar assim no banco de dados, tá, gente?
Não vou.
Eu vou salvar assim, tá?
Sempre o formato ISO, né?
Separando por ponto, tá bom?
Mas é importante...
Geralmente, você usa isso daqui para poder exibir na tela, né?
E o interessante de falar para vocês aqui em relação a esse código
é que como a gente vai abordar nos cursos também, né?
A questão do NoCode, lá no AppSmith, no Tooljet, você vai usar essa mesma regra aqui
para poder formatar a informação na tela.
Então, no seu banco de dados ou na sua API, está no formato.
Na hora de exibir para o usuário final, você pode exibir ele de acordo com a qualidade dele, né?
Fica mais bonitinho até de você fazer isso daí, né?
Um outro ponto interessante aqui é que o JavaScript consegue ir um pouco além, né?
Nesse sentido.
E é interessante ver que o N2N dá suporte para isso também.
Funções internas do próprio JavaScript que estão disponíveis aqui no NodeCode, né?
Por exemplo, ó...
Esse INTL aqui é uma biblioteca do JavaScript para trabalhar a internacionalização das aplicações.
Então, eu estou pegando uma informação, aqui no caso, né?
11.6.
A Sara está navegando no site da PowerTik e a Sara está no Brasil.
Então, eu consigo ir lá e ver a preferência da sala.
A Sara está no Brasil, ela configurou o meu sistema para mostrar informações para ela no padrão brasileiro.
No padrão português do Brasil, né?
Então, na hora que eu for exibir para a Sara um valor monetário, né?
Eu vou usar esse format number aqui, ó.
Format number.
Então, eu vou usar INTL.
Format number.
Para português do Brasil.
O estilo monetário, né?
Ocurrência aqui é o BRL, que é o nosso R cifrão, né?
Então, olha como é que fica simples, né?
De você poder fazer essa jogadinha aqui.
Lembrando sempre, eu nunca vou salvar isso aqui no banco de dados.
Isso aqui eu estou pegando a minha informação, processando e exibindo para o usuário.
Ah, Luiz, eu quero mandar no e-mail aqui para a pessoa o valor do curso, né?
Então, eu salvaria o valor do curso lá como um número normal.
Mas na hora de montar o e-mail, na hora de processar a informação, deixar bonitinha para a pessoa poder ler,
eu vou fazer isso daqui, ó.
Para ela poder ler aquele valor que está no banco de dados, como R cifrão espaço 1160.
Faz mais sentido para a pessoa ver isso daqui como valor do curso, do que isso aqui como valor do curso.
Entendeu?
Então, para vocês entenderem essa questão do processamento.
Eu processo informação nem sempre para salvar.
Eu processo para exibir.
Lá no AppSmith, no Tooljet, vai ser comum fazer isso daqui.
A gente vai usar bastante formatação de informação, né?
Porque ela está sempre salva de um jeito no banco, e eu vou sempre querer exibir ela de outro modo, né?
Mas para vocês verem como é que dentro do N20 também tem isso daqui.
Para quem manda mensagem para o WhatsApp, constrói a mensagem aqui dentro,
é legal ter esse carinho aqui de tratar a informação.
Ah, Luiz, a pessoa no meu bot aqui do WhatsApp, eu vou mandar lá o valor do pedido.
Manda sim, manda formatadinho assim o valor do pedido para a pessoa.
De acordo com o nosso idioma, a pessoa vai entender o que você está fazendo, né?
Eu já recebi de bot aqui, isso daqui é desse jeito aqui, né?
Eu sei, né?
Mas tem gente que não sabe, entendeu?
Estranha ver esse valor aqui, né?
O seu pedido ficou em 15.2.
Você fala, caramba, o que que...
Será que é o número do pedido, né?
Então, assim, é melhor você exibir R, cifrão, 15,20.
A pessoa entende que são 15 reais e 20 centavos, né?
Então, são pequenos detalhes, pessoal, que fazem a diferença, tá?
Processar a informação nem sempre é para salvar no banco.
Às vezes é só para exibir mesmo, tá?
Quem trabalha com o Maltic, aqui sabe que a gente está sempre tendo problema para exibir uma informação no Maltic, né?
O Maltic não dá essa facilidade para a gente.
De eu poder ir lá e formatar a data no nosso formato, valores no nosso formato, né?
Aqui não, aqui eu tenho essa flexibilidade, tá?
Então, eu vou deixar para vocês...
E nessa aula também vai ter ali algumas referências para vocês em relação a números para que vocês possam aplicar no workflow de vocês e melhorar a comunicação, às vezes, né?
E também padronizar melhor a informação, tá bom?
Alguém tem algum comentário, pessoal?
Alguma dúvida?
Até aqui?
Tá tranquilo?
Estou continuando aqui em relação aos números ainda.
Mostrei para vocês a conversão, tudo, né?
Mas, às vezes, eu quero realmente trabalhar com os números.
Por exemplo, é comum você fazer um cálculo e retornar lá nove pontos, mais uns seis dígitos.
E a gente não usa esse padrão aqui, com exceção de posto de gasolina.
Que mostra três dígitos, né?
No nosso padrão, geralmente, eu trabalho com dois dígitos, né?
Então, por exemplo, se eu criar uma variável aqui, eu vou fazer direto para vocês verem aqui, tá?
Item ponto valor igual nove pontos seis sete oito nove, aqui, ó.
Às vezes, você faz um cálculo, faz uma conta, vem desse jeito para você o valor, né?
O JavaScript trabalha com um ponto flutuante grande ali, né?
Na questão dos valores, né?
Mas, não, eu quero exibir só o nove ponto meia sete, né?
E aí, de novo, né?
Geralmente, você quer fazer isso para exibir informação para o usuário, né?
Então, não posso exibir assim para o usuário, né?
Imagina o Tiago ali, o Felipe vai mandar um valor do pedido para o cliente, ó.
Seu pedido ficou nove ponto seis sete oito nove.
Caramba, cara, eu pedi um salgadinho e ficou tudo isso aí.
Não é assim que a gente exibe, né?
O JavaScript deixa você fazer o quê?
Eu posso utilizar aqui no meu número, né?
Então, item ponto valor, to, né?
Quando você pode formatar esse valor, pensa aqui, ó.
To precision.
Esse precision, ele deixa você informar para o JavaScript
qual que é a quantidade de casos decimais de precisão
você quer para aquele número, né?
Lembrando que ele vai fazer um pequeno arredondamento ali para você, né?
Então, vamos supor assim, ó.
Se eu colocar três agora aqui, por exemplo, ó.
Ele vai mostrar para mim o número de uma outra precisão.
Esse número gigantão que eu fiz ali, ó.
Olha lá.
Nove ponto meia oito, tá vendo?
Então, aquele meia sete virou meia oito agora, né?
Então, pessoal, é importante ter essa noção
que você pode trabalhar a informação dessa maneira aqui, tá?
Tá?
