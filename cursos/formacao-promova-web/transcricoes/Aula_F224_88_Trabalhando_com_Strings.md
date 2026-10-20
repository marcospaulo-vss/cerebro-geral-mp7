---
tipo: transcricao-aula
curso: Formação - Promova Web
especialista: Luiz Eduardo Oliveira Fonseca (Promovaweb)
modulo: "03. Integração N8N"
submodulo: "7 Trabalhando com Node Code no N8N (Módulo Básico)"
tag: "#F224"
message_id: 226
tamanho_mb: 61.75
atualizado: 2026-10-19
---

# #F224 88. Trabalhando com Strings

- **Curso:** [[cursos/formacao-promova-web/CURSO|Formação - Promova Web (Luiz Eduardo Fonseca)]]
- **Módulo:** `03. Integração N8N` | **Submódulo:** `7 Trabalhando com Node Code no N8N (Módulo Básico)`
- **Tamanho do Arquivo Original:** `61.75 MB`
- **Cérebro de Referência:** [[cerebros_referencias/Luiz_Eduardo_Promovaweb/PERFIL_E_FRAMEWORKS|Dossiê Promovaweb]]
- **Voltar ao Índice:** [[cursos/formacao-promova-web/00_INDICE_FORMACAO_PROMOVA_WEB|Índice de Aulas]]

---

## ⏱️ Transcrição Detalhada com Carimbos de Tempo

[00:00 - 00:14] Pessoal, continuando aqui então, nessa aula eu vou mostrar como que vocês podem trabalhar fazendo uma manipulação de strings, tá?
[00:14 - 00:27] Nessa aula aqui, que vocês estão na plataforma, vai ter bastante referência ali a métodos do JavaScript para que vocês possam trabalhar com strings, né?
[00:28 - 00:34] Strings na programação são textos, né? Informações ali que você está lidando com caracteres, né?
[00:35 - 00:40] E no dia a dia do N9N, você vai precisar trabalhar manipulando string, né?
[00:40 - 00:45] Toda programação, toda programação onde basicamente faz é trabalhar manipulando string, né?
[00:46 - 00:56] Convertendo para maiúsculo, para minúsculo, juntando informação, apagando informação, verificando algum item ali na informação, né?
[00:56 - 01:02] Limpando, né? Então, nessa questão do processamento de dados, é importante pensar nisso, né?
[01:02 - 01:06] Pensar nessa questão de trabalhar com o texto, tá bom?
[01:06 - 01:13] Então, eu vou mostrar para vocês aqui os componentes mais comuns aí de processamento de strings, tá bom?
[01:13 - 01:16] Quem tiver alguma dúvida, pode perguntar, tá?
[01:16 - 01:19] Mas na aula, eu vou deixar uma referência grande aqui do JavaScript.
[01:19 - 01:26] E quem tiver alguma dúvida, está assistindo e tem alguma dúvida, pode chamar no Telegram ali que eu vou lá e coloco também, tá?
[01:26 - 01:29] Então, ali a ideia é ter uma referência contínua aí, tá?
[01:29 - 01:33] Para a gente poder trabalhar aí com as strings, tá bom?
[01:34 - 01:40] Então, só para recapitular aqui, eu estou trabalhando no modo code com ish item, né?
[01:40 - 01:44] Então, eu vou ter sempre referenciar nessa linha inteira aqui, né?
[01:44 - 01:48] Para poder criar novos campos, buscar informações dos campos, né?
[01:48 - 01:50] Então, o que eu vou fazer aqui?
[01:50 - 01:51] Eu já vou simplificar logo de cara, né?
[01:52 - 02:00] Então, eu vou pegar aqui o meu JSON, eu vou criar uma variável chamada customer,
[02:00 - 02:03] e eu vou colocar dentro do customer o JSON, né?
[02:04 - 02:05] O JSON ali do item.
[02:05 - 02:09] E eu vou, antes de retornar o valor, né?
[02:09 - 02:16] Eu vou pegar aqui o input, item, JSON, igual a customer.
[02:17 - 02:20] Então, sempre tem que fazer esse hackzinho aqui, né?
[02:20 - 02:24] Então, eu estou simplificando o tamanho da minha linha de código aqui, né?
[02:24 - 02:26] Jogando do JSON para o customer.
[02:26 - 02:30] Lá no finalzinho, antes de retornar aqui o valor da função, eu vou pegar o customer
[02:30 - 02:34] e devolver para ele onde ele precisa que a informação fique, tá bom?
[02:34 - 02:40] Então, rodando isso daqui, ele vai processar e devolver a informação.
[02:41 - 02:42] O que eu vou fazer, né?
[02:42 - 02:45] Eu tenho aqui, por exemplo, ó, o customer.
[02:45 - 02:46] Customer name.
[02:47 - 02:50] É muito comum vir de formulário, né?
[02:50 - 02:54] Informações, todo mundo com letra maiúscula, todo mundo com letra minúscula, né?
[02:55 - 03:01] E eu tenho que dizer para vocês que o JavaScript, apesar de ser uma linguagem fantástica,
[03:02 - 03:04] ele é um pouco simples, né?
[03:04 - 03:05] E é legal vocês entenderem o seguinte, né?
[03:05 - 03:09] O Winotene é feito de JavaScript, diversos sistemas eles são feitos de JavaScript, né?
[03:09 - 03:14] E mesmo assim, é uma linguagem simples, para você ver aonde que dá para chegar aí na programação, né?
[03:14 - 03:16] Você não precisa de tanto recurso assim.
[03:16 - 03:21] Vai muito da habilidade do programador, habilidade de quem está trabalhando ali com a ferramenta, né?
[03:22 - 03:26] O JavaScript, ele não tem nativamente nele o capitular, né?
[03:26 - 03:35] Que é basicamente pegar o meu nome, Luiz, pegar a primeira letra, o L, deixar o L lá e o U, I, Z, letra minúscula.
[03:36 - 03:38] Toda linguagem de programação tem isso daí, né?
[03:38 - 03:39] Um capitaliza, capitaliza.
[03:40 - 03:41] O JavaScript não tem, né?
[03:41 - 03:42] Ele não tem essa opção.
[03:42 - 03:45] Então, o que eu recomendo que vocês façam, né?
[03:46 - 03:52] Aqui no NodeFunction, é transformar tudo em letra minúscula, tá bom?
[03:53 - 03:57] Tem algumas bibliotecas, isso é um assunto para um outro curso, depois que a gente vai estender o Winotene, né?
[03:57 - 04:00] Eu vou inserir itens do Winotene que não fazem parte dele.
[04:01 - 04:04] E lá a gente vai inserir funções, mais funções no NodeCode.
[04:05 - 04:08] E aí sim eu vou poder utilizar esses itens que ele não tem.
[04:08 - 04:11] Nem o Winotene tem, nem o JavaScript não tem, né?
[04:11 - 04:15] São frameworks a mais que você pode inserir na ferramenta, né?
[04:15 - 04:23] Mas o que eu recomendo que vocês façam, porque no fim das contas, o nome em letra minúscula, ele é menos pior, né?
[04:23 - 04:24] Se existe esse termo, né?
[04:24 - 04:26] Do que um nome em letra maiúscula.
[04:26 - 04:31] Na comunicação, letra maiúscula significa estou gritando, né?
[04:31 - 04:33] Letra minúscula nem tanto, tá?
[04:33 - 04:36] Então, no pior dos casos aí, né?
[04:37 - 04:38] Vamos colocar tudo em letra minúscula, né?
[04:39 - 04:48] Então, caso você queira colocar o nome em letra minúscula, é só pegar o Customer, Name, e você vai usar o ToLowerString.
[04:49 - 04:52] O ToLower, no ToLowerCase, desculpa.
[04:53 - 04:58] O ToLower, aqui no JavaScript, ToLowerCase.
[04:58 - 05:01] Ele vai pegar e deixar tudo em letra minúscula.
[05:02 - 05:08] Você vai ter o ToUpperCase, que vai deixar tudo em letra maiúscula, tá?
[05:08 - 05:11] Aqui na aula tem toda a referência, né?
[05:11 - 05:14] Para que vocês possam utilizar aí essa...
[05:14 - 05:14] Aqui, ó.
[05:14 - 05:16] Então, ficou tudo em letra minúscula.
[05:16 - 05:19] Se você usar o UpperCase, que às vezes você fala assim,
[05:19 - 05:23] Ah, Luiz, no meu caso aqui, eu quero que fique mesmo tudo em letra maiúscula, né?
[05:23 - 05:26] Então, está vindo tudo arrumadinho, eu quero bagunçar a informação, né?
[05:26 - 05:31] Então, dependendo do modo que você for utilizar aí, é bem simples de fazer.
[05:32 - 05:42] É importante você entender que no JavaScript, você vai ter que atribuir sempre as modificações que você faz em uma string.
[05:43 - 05:49] Então, eu vou ter que pegar o CustomerName igual CustomerName em letra maiúscula, tá?
[05:49 - 05:51] Sempre tem que fazer essa...
[05:51 - 05:56] Você vai jogar na variável talvez o valor que ela já tem, porém transformado, tá bom?
[05:56 - 06:01] Então, é importante ter essa noção que é a maneira como o JavaScript funciona.
[06:02 - 06:03] Nem toda a linguagem de programação é assim.
[06:04 - 06:06] Tem linguagem que não precisa fazer isso, tá?
[06:06 - 06:12] Mas você vai sempre trabalhar assim, o nome do campo e o método encadeado ali, né?
[06:12 - 06:13] No nome da função.
[06:14 - 06:18] Outro item legal de trabalhar aqui no JavaScript é o Trim.
[06:19 - 06:27] Esse Trim, esse método Trim, ele tem uma função importante na padronização da informação, né?
[06:27 - 06:32] Ele resolve, ele remove espaços em branco antes ou depois do nome.
[06:32 - 06:37] Quando você importa arquivo CSV, quem trabalha com marketing, com mal, sabe disso, né?
[06:37 - 06:42] Vem bagunçado num nível que você não imagina como é que conseguiram bagunçar daquele jeito.
[06:42 - 06:49] E tem sistema que na hora de gerar um CSV, na hora de gerar um arquivo, ele acaba colocando uns espacinhos a mais.
[06:49 - 06:50] E fica ruim.
[06:50 - 06:52] Fica ruim mesmo você armazenar isso aí no banco de dados, né?
[06:53 - 06:55] Espaço em branco no banco de dados ocupa espaço, né?
[06:56 - 06:59] E também na tela ali não fica um negócio muito amigável, né?
[06:59 - 07:10] Então, além de trabalhar ali o uppercase, o lowercase, aplica um Trim também pra poder remover tudo que tá sobrando de espaço em branco antes ou depois do texto, né?
[07:10 - 07:14] É uma maneira de você só limpar a sua string ali, né?
[07:14 - 07:16] E não afeta ela, né?
[07:16 - 07:21] Não tá perdendo nenhuma informação, mas você tá garantindo que ela tá pelo menos padronizada, né?
[07:21 - 07:25] Você vai salvar no banco de dados aí essa string padronizada.
[07:26 - 07:28] Pessoal, até aqui, alguém tem alguma dúvida?
[07:29 - 07:31] Tá tranquilo?
[07:33 - 07:40] Um outro ponto interessante aqui, ainda falando de string, é que você pode juntar texto, né?
[07:40 - 07:43] Então, ah, Luiz, eu tenho aqui uma parte de um texto que eu quero juntar com outro texto.
[07:44 - 07:50] A gente vai ver mais pra frente na aula do MongoDB, às vezes tem que montar uma ID, tem que montar uma chave, né?
[07:51 - 07:54] E a gente acaba montando a chave, juntando informações, né?
[07:55 - 07:58] Então, assim, não é um fim do mundo, tá, gente?
[07:58 - 07:59] Não é difícil fazer, né?
[08:00 - 08:02] Você vai utilizar o sinal de mais.
[08:02 - 08:04] Só que ele lembra o seguinte.
[08:04 - 08:08] String mais string retorna string.
[08:09 - 08:11] Número mais número vira um cálculo.
[08:12 - 08:14] Então, é sempre bom ter essa noção, tá?
[08:15 - 08:18] String mais número vai gerar uma string.
[08:19 - 08:20] Número, número gera cálculo.
[08:20 - 08:22] String, qualquer coisa, gera string, tá?
[08:23 - 08:28] Esse processo de juntar strings, né, na programação, é chamado de concatenar.
[08:28 - 08:30] É mais comum do que vocês imaginam.
[08:31 - 08:36] Por exemplo, ó, você quer, você tem um nome e sobrenome da pessoa em campos separados.
[08:37 - 08:38] Você quer juntar os dois num lugar só.
[08:39 - 08:43] Então, aqui no caso, ó, eu tenho o jgetsby ali, né, por exemplo, que é o nome, né?
[08:43 - 08:51] Eu posso vir aqui agora, ó, fazer um mais e colocar um sobrenome nele ali, por exemplo, né, ó.
[08:54 - 08:55] Oliveira.
[08:56 - 08:58] Tudo a ver, né, com o nome do cara, né, ó.
[08:58 - 09:04] Então, como eu tenho duas strings, eu estou somando strings, ó, no final das contas gera um oliveira ali no final, ó.
[09:04 - 09:08] Então, é muito fácil concatenar, né, essa questão de string.
[09:09 - 09:13] Então, vai juntar o nome, o campo nome, mais o campo sobrenome, né?
[09:14 - 09:18] Às vezes você vai ter dois campos, né, e você soma com um espaço em branco,
[09:19 - 09:21] depois você soma com outra informação.
[09:22 - 09:24] Vai a seu critério, tem gente que faz isso, ó, lá.
[09:24 - 09:29] Um campo mais um espaço vazio, mais um outro valor, né?
[09:29 - 09:33] Então, ele dá o espacinho natural que a gente acaba utilizando ali no nosso idioma, né?
[09:34 - 09:38] Então, super simples de trabalhar com um string no JavaScript, né?
[09:39 - 09:48] Um outro método que eu vou dizer pra vocês que eu gosto, né, e aí vai de vocês aí, é usar o método replace.
[09:49 - 09:52] O método replace, ele é interessante porque, assim, ó, por exemplo, ó.
[09:52 - 09:55] Eu quero trocar, então, eu quero trocar o getsBy ali, né, ó.
[09:56 - 09:59] Então, eu vou pegar o name.replace.
[10:00 - 10:04] Esse método replace, ele vai ter dois argumentos.
[10:04 - 10:08] Ou seja, eu vou ter que pôr dois valores entre os parênteses ali, né?
[10:08 - 10:11] O primeiro valor é o que eu vou procurar.
[10:12 - 10:15] O segundo valor é com o que eu vou substituir, tá?
[10:15 - 10:20] Então, por exemplo, ó, eu vou trocar aqui o sobrenome dele pelo meu.
[10:23 - 10:25] O nome dele aqui, deixa eu copiar aqui.
[10:26 - 10:26] GetsBy.
[10:29 - 10:32] Então, ele vai procurar a palavra getsBy ali, né?
[10:33 - 10:37] E vai trocar pela, pelo, olha lá, Oliveira.
[10:38 - 10:40] Então, é comum usar isso daqui no processamento de dados, né?
[10:40 - 10:42] Você vai trocando informações.
[10:42 - 10:48] Às vezes, você tem um código de um produto e você quer, no lugar do código do produto, colocar o nome do produto.
[10:48 - 10:49] Né?
[10:49 - 10:54] E você vai ter um campo que vai ter uma informação, você quer concatenar a informação nela.
[10:54 - 10:55] Você vai lá, uso mais.
[10:56 - 11:00] São pequenos trechinhos de código que fazem parte do processamento de informação.
[11:01 - 11:05] Lembrando sempre que o objetivo aqui é entrar alguma coisa e sair outra, né?
[11:05 - 11:11] Então, entrou a informação, às vezes, despadronizada e ela vai sair dentro de um padrão, né?
[11:11 - 11:13] É um padrão estabelecido aí, né?
[11:14 - 11:15] Então, é comum, tá, gente?
[11:15 - 11:17] Fazer esse tipo de processamento, né?
[11:17 - 11:18] São métodos bem simples.
[11:18 - 11:23] Aqui na aula vai ter uma série de referências para vocês que vocês podem fazer aí, né?
[11:23 - 11:24] O JavaScript tem, né?
[11:24 - 11:28] Assim, ele não ter lá o capitalizar, por exemplo, mas ele tem outros, né?
[11:28 - 11:31] Que são interessantes aí para vocês poderem trabalhar, né?
[11:31 - 11:36] O último, que compensa também aqui a gente fazer a referência, é o split.
[11:37 - 11:45] Então, o split, ele vai quebrar essa string e vai transformar a string num array.
[11:46 - 11:55] Então, geralmente, o pessoal usa o split para poder fazer aí um nome, sobrenome, né?
[11:55 - 11:57] O pessoal acaba usando nesse sentido, né?
[11:57 - 12:00] Então, por exemplo, o nome dessa pessoa aqui, né?
[12:00 - 12:08] Name.split, e aí você passa para esse parâmetro split o que vai quebrar a string.
[12:09 - 12:11] Então, eu vou usar o espaço, por exemplo, ó.
[12:11 - 12:16] Então, eu posso vir aqui, ó, e quebrar o...
[12:16 - 12:18] Olha lá, o name vira um array, jgetsby.
[12:19 - 12:26] Se tivesse um terceiro nome ali, ele ia ficar j, um item, getsby, oliveira, né?
[12:26 - 12:30] Cada um num item, num...
[12:30 - 12:33] Num item do array, né?
[12:34 - 12:37] E como que eu montaria esse restante aqui, né?
[12:37 - 12:42] E aí, para vocês verem como é que é interessante para pensar nisso daí, né?
[12:43 - 12:47] Desse modo de funcionar o JavaScript, né?
[12:47 - 12:49] Vamos supor que aqui vai ser o oliveira mesmo, né?
[12:50 - 12:51] Então, vamos vir aqui, ó.
[12:51 - 13:00] Customer.firstName igual, né?
[13:00 - 13:01] Aí vai ser o quê, ó?
[13:02 - 13:05] CustomerName zero.
[13:06 - 13:07] Por que zero?
[13:08 - 13:11] Porque ele é o primeiro item do meu array aqui, ó.
[13:11 - 13:13] O CustomerName zero.
[13:14 - 13:17] Então, deixa eu pegar o primeiro item daquele array, olha lá.
[13:18 - 13:21] O firstName vai ser j, tá vendo aqui?
[13:21 - 13:26] O restante, o lastName, vamos dizer assim, ó.
[13:27 - 13:29] Então, vem aqui, põe o lastName, né?
[13:29 - 13:30] Eu vou usar o quê?
[13:30 - 13:35] Eu vou pegar o CustomerName ali, eu vou fazer um join nele.
[13:36 - 13:44] No JavaScript, eu posso pegar um array e juntar os itens do array e gerar uma string, né?
[13:44 - 13:46] Usando esse método join, né?
[13:46 - 13:47] Então, por exemplo, ó.
[13:47 - 13:54] Eu vou pegar cada item do meu array e eu vou juntar eles, separando eles, né?
[13:55 - 13:58] Juntando, aqui no caso não é vírgula não, que é só espaço mesmo, ó.
[13:58 - 14:01] Juntando esses itens por espaços em branco.
[14:02 - 14:03] Então, por exemplo, ó.
[14:03 - 14:06] O CustomerName zero, né?
[14:06 - 14:09] Ficaria, olha lá, depois eu tenho que remover aqui o item.
[14:10 - 14:16] Ele ficaria j, o lastName ficaria depois do j pra frente.
[14:16 - 14:21] Então, eu removeria o j dali do nome pra poder montar o sobrenome.
[14:21 - 14:24] Então, é mais comum do que vocês imaginam.
[14:24 - 14:28] Um outro ponto legal de utilizar o split aqui, pessoal, é esse daqui, ó.
[14:28 - 14:29] Você pega o campo e-mail.
[14:30 - 14:35] Luiz, eu queria separar o campo e-mail do domínio.
[14:35 - 14:37] A gente trabalha com marketing, né?
[14:37 - 14:41] A pessoa quer salvar no Maltic lá, não só o e-mail, mas salvar o domínio do contato.
[14:42 - 14:49] Pra poder segmentar depois, todo mundo quer e-mail, todo mundo quer hotmail, né?
[14:50 - 14:51] Então, assim, ó, dá pra fazer aqui, ó, lá.
[14:51 - 14:55] Então, o campo domínio seria o quê?
[14:55 - 14:57] Customer, domínio.
[15:02 - 15:07] É o CustomerName ali, vamos dizer assim, né?
[15:09 - 15:13] Só que como eu quero a outra parte, eu vou usar o 1.
[15:14 - 15:16] O 0 é no mundo do e-mail, né?
[15:16 - 15:17] É o local, né?
[15:17 - 15:18] É o nome que tá antes do arroba.
[15:19 - 15:20] Eu quero o nome que tá depois do arroba.
[15:21 - 15:24] Então, ele seria o valor do 1 ali, né?
[15:24 - 15:28] Que é o primeiro item, o segundo item do meu array, né?
[15:29 - 15:32] Então, assim, fica prático de trabalhar, né?
[15:32 - 15:35] Eu vou deixar pra vocês, tem uma série de outras informações que dá pra você buscar aqui.
[15:36 - 15:40] Como é que você faz o nome, sobrenome, removendo o nome, né?
[15:40 - 15:40] Tem outros itens.
[15:41 - 15:44] Até o capitular, eu vou deixar um código pra vocês, um código um pouco maior,
[15:44 - 15:46] que ele trabalha também a questão do capitular, né?
[15:46 - 15:48] Que ele não tem nativamente aqui no JavaScript.
[15:49 - 15:51] Mas vocês entenderam, pessoal, como é que trabalha com o string?

---

## 📄 Transcrição Integral Contínua

Pessoal, continuando aqui então, nessa aula eu vou mostrar como que vocês podem trabalhar fazendo uma manipulação de strings, tá?
Nessa aula aqui, que vocês estão na plataforma, vai ter bastante referência ali a métodos do JavaScript para que vocês possam trabalhar com strings, né?
Strings na programação são textos, né? Informações ali que você está lidando com caracteres, né?
E no dia a dia do N9N, você vai precisar trabalhar manipulando string, né?
Toda programação, toda programação onde basicamente faz é trabalhar manipulando string, né?
Convertendo para maiúsculo, para minúsculo, juntando informação, apagando informação, verificando algum item ali na informação, né?
Limpando, né? Então, nessa questão do processamento de dados, é importante pensar nisso, né?
Pensar nessa questão de trabalhar com o texto, tá bom?
Então, eu vou mostrar para vocês aqui os componentes mais comuns aí de processamento de strings, tá bom?
Quem tiver alguma dúvida, pode perguntar, tá?
Mas na aula, eu vou deixar uma referência grande aqui do JavaScript.
E quem tiver alguma dúvida, está assistindo e tem alguma dúvida, pode chamar no Telegram ali que eu vou lá e coloco também, tá?
Então, ali a ideia é ter uma referência contínua aí, tá?
Para a gente poder trabalhar aí com as strings, tá bom?
Então, só para recapitular aqui, eu estou trabalhando no modo code com ish item, né?
Então, eu vou ter sempre referenciar nessa linha inteira aqui, né?
Para poder criar novos campos, buscar informações dos campos, né?
Então, o que eu vou fazer aqui?
Eu já vou simplificar logo de cara, né?
Então, eu vou pegar aqui o meu JSON, eu vou criar uma variável chamada customer,
e eu vou colocar dentro do customer o JSON, né?
O JSON ali do item.
E eu vou, antes de retornar o valor, né?
Eu vou pegar aqui o input, item, JSON, igual a customer.
Então, sempre tem que fazer esse hackzinho aqui, né?
Então, eu estou simplificando o tamanho da minha linha de código aqui, né?
Jogando do JSON para o customer.
Lá no finalzinho, antes de retornar aqui o valor da função, eu vou pegar o customer
e devolver para ele onde ele precisa que a informação fique, tá bom?
Então, rodando isso daqui, ele vai processar e devolver a informação.
O que eu vou fazer, né?
Eu tenho aqui, por exemplo, ó, o customer.
Customer name.
É muito comum vir de formulário, né?
Informações, todo mundo com letra maiúscula, todo mundo com letra minúscula, né?
E eu tenho que dizer para vocês que o JavaScript, apesar de ser uma linguagem fantástica,
ele é um pouco simples, né?
E é legal vocês entenderem o seguinte, né?
O Winotene é feito de JavaScript, diversos sistemas eles são feitos de JavaScript, né?
E mesmo assim, é uma linguagem simples, para você ver aonde que dá para chegar aí na programação, né?
Você não precisa de tanto recurso assim.
Vai muito da habilidade do programador, habilidade de quem está trabalhando ali com a ferramenta, né?
O JavaScript, ele não tem nativamente nele o capitular, né?
Que é basicamente pegar o meu nome, Luiz, pegar a primeira letra, o L, deixar o L lá e o U, I, Z, letra minúscula.
Toda linguagem de programação tem isso daí, né?
Um capitaliza, capitaliza.
O JavaScript não tem, né?
Ele não tem essa opção.
Então, o que eu recomendo que vocês façam, né?
Aqui no NodeFunction, é transformar tudo em letra minúscula, tá bom?
Tem algumas bibliotecas, isso é um assunto para um outro curso, depois que a gente vai estender o Winotene, né?
Eu vou inserir itens do Winotene que não fazem parte dele.
E lá a gente vai inserir funções, mais funções no NodeCode.
E aí sim eu vou poder utilizar esses itens que ele não tem.
Nem o Winotene tem, nem o JavaScript não tem, né?
São frameworks a mais que você pode inserir na ferramenta, né?
Mas o que eu recomendo que vocês façam, porque no fim das contas, o nome em letra minúscula, ele é menos pior, né?
Se existe esse termo, né?
Do que um nome em letra maiúscula.
Na comunicação, letra maiúscula significa estou gritando, né?
Letra minúscula nem tanto, tá?
Então, no pior dos casos aí, né?
Vamos colocar tudo em letra minúscula, né?
Então, caso você queira colocar o nome em letra minúscula, é só pegar o Customer, Name, e você vai usar o ToLowerString.
O ToLower, no ToLowerCase, desculpa.
O ToLower, aqui no JavaScript, ToLowerCase.
Ele vai pegar e deixar tudo em letra minúscula.
Você vai ter o ToUpperCase, que vai deixar tudo em letra maiúscula, tá?
Aqui na aula tem toda a referência, né?
Para que vocês possam utilizar aí essa...
Aqui, ó.
Então, ficou tudo em letra minúscula.
Se você usar o UpperCase, que às vezes você fala assim,
Ah, Luiz, no meu caso aqui, eu quero que fique mesmo tudo em letra maiúscula, né?
Então, está vindo tudo arrumadinho, eu quero bagunçar a informação, né?
Então, dependendo do modo que você for utilizar aí, é bem simples de fazer.
É importante você entender que no JavaScript, você vai ter que atribuir sempre as modificações que você faz em uma string.
Então, eu vou ter que pegar o CustomerName igual CustomerName em letra maiúscula, tá?
Sempre tem que fazer essa...
Você vai jogar na variável talvez o valor que ela já tem, porém transformado, tá bom?
Então, é importante ter essa noção que é a maneira como o JavaScript funciona.
Nem toda a linguagem de programação é assim.
Tem linguagem que não precisa fazer isso, tá?
Mas você vai sempre trabalhar assim, o nome do campo e o método encadeado ali, né?
No nome da função.
Outro item legal de trabalhar aqui no JavaScript é o Trim.
Esse Trim, esse método Trim, ele tem uma função importante na padronização da informação, né?
Ele resolve, ele remove espaços em branco antes ou depois do nome.
Quando você importa arquivo CSV, quem trabalha com marketing, com mal, sabe disso, né?
Vem bagunçado num nível que você não imagina como é que conseguiram bagunçar daquele jeito.
E tem sistema que na hora de gerar um CSV, na hora de gerar um arquivo, ele acaba colocando uns espacinhos a mais.
E fica ruim.
Fica ruim mesmo você armazenar isso aí no banco de dados, né?
Espaço em branco no banco de dados ocupa espaço, né?
E também na tela ali não fica um negócio muito amigável, né?
Então, além de trabalhar ali o uppercase, o lowercase, aplica um Trim também pra poder remover tudo que tá sobrando de espaço em branco antes ou depois do texto, né?
É uma maneira de você só limpar a sua string ali, né?
E não afeta ela, né?
Não tá perdendo nenhuma informação, mas você tá garantindo que ela tá pelo menos padronizada, né?
Você vai salvar no banco de dados aí essa string padronizada.
Pessoal, até aqui, alguém tem alguma dúvida?
Tá tranquilo?
Um outro ponto interessante aqui, ainda falando de string, é que você pode juntar texto, né?
Então, ah, Luiz, eu tenho aqui uma parte de um texto que eu quero juntar com outro texto.
A gente vai ver mais pra frente na aula do MongoDB, às vezes tem que montar uma ID, tem que montar uma chave, né?
E a gente acaba montando a chave, juntando informações, né?
Então, assim, não é um fim do mundo, tá, gente?
Não é difícil fazer, né?
Você vai utilizar o sinal de mais.
Só que ele lembra o seguinte.
String mais string retorna string.
Número mais número vira um cálculo.
Então, é sempre bom ter essa noção, tá?
String mais número vai gerar uma string.
Número, número gera cálculo.
String, qualquer coisa, gera string, tá?
Esse processo de juntar strings, né, na programação, é chamado de concatenar.
É mais comum do que vocês imaginam.
Por exemplo, ó, você quer, você tem um nome e sobrenome da pessoa em campos separados.
Você quer juntar os dois num lugar só.
Então, aqui no caso, ó, eu tenho o jgetsby ali, né, por exemplo, que é o nome, né?
Eu posso vir aqui agora, ó, fazer um mais e colocar um sobrenome nele ali, por exemplo, né, ó.
Oliveira.
Tudo a ver, né, com o nome do cara, né, ó.
Então, como eu tenho duas strings, eu estou somando strings, ó, no final das contas gera um oliveira ali no final, ó.
Então, é muito fácil concatenar, né, essa questão de string.
Então, vai juntar o nome, o campo nome, mais o campo sobrenome, né?
Às vezes você vai ter dois campos, né, e você soma com um espaço em branco,
depois você soma com outra informação.
Vai a seu critério, tem gente que faz isso, ó, lá.
Um campo mais um espaço vazio, mais um outro valor, né?
Então, ele dá o espacinho natural que a gente acaba utilizando ali no nosso idioma, né?
Então, super simples de trabalhar com um string no JavaScript, né?
Um outro método que eu vou dizer pra vocês que eu gosto, né, e aí vai de vocês aí, é usar o método replace.
O método replace, ele é interessante porque, assim, ó, por exemplo, ó.
Eu quero trocar, então, eu quero trocar o getsBy ali, né, ó.
Então, eu vou pegar o name.replace.
Esse método replace, ele vai ter dois argumentos.
Ou seja, eu vou ter que pôr dois valores entre os parênteses ali, né?
O primeiro valor é o que eu vou procurar.
O segundo valor é com o que eu vou substituir, tá?
Então, por exemplo, ó, eu vou trocar aqui o sobrenome dele pelo meu.
O nome dele aqui, deixa eu copiar aqui.
GetsBy.
Então, ele vai procurar a palavra getsBy ali, né?
E vai trocar pela, pelo, olha lá, Oliveira.
Então, é comum usar isso daqui no processamento de dados, né?
Você vai trocando informações.
Às vezes, você tem um código de um produto e você quer, no lugar do código do produto, colocar o nome do produto.
Né?
E você vai ter um campo que vai ter uma informação, você quer concatenar a informação nela.
Você vai lá, uso mais.
São pequenos trechinhos de código que fazem parte do processamento de informação.
Lembrando sempre que o objetivo aqui é entrar alguma coisa e sair outra, né?
Então, entrou a informação, às vezes, despadronizada e ela vai sair dentro de um padrão, né?
É um padrão estabelecido aí, né?
Então, é comum, tá, gente?
Fazer esse tipo de processamento, né?
São métodos bem simples.
Aqui na aula vai ter uma série de referências para vocês que vocês podem fazer aí, né?
O JavaScript tem, né?
Assim, ele não ter lá o capitalizar, por exemplo, mas ele tem outros, né?
Que são interessantes aí para vocês poderem trabalhar, né?
O último, que compensa também aqui a gente fazer a referência, é o split.
Então, o split, ele vai quebrar essa string e vai transformar a string num array.
Então, geralmente, o pessoal usa o split para poder fazer aí um nome, sobrenome, né?
O pessoal acaba usando nesse sentido, né?
Então, por exemplo, o nome dessa pessoa aqui, né?
Name.split, e aí você passa para esse parâmetro split o que vai quebrar a string.
Então, eu vou usar o espaço, por exemplo, ó.
Então, eu posso vir aqui, ó, e quebrar o...
Olha lá, o name vira um array, jgetsby.
Se tivesse um terceiro nome ali, ele ia ficar j, um item, getsby, oliveira, né?
Cada um num item, num...
Num item do array, né?
E como que eu montaria esse restante aqui, né?
E aí, para vocês verem como é que é interessante para pensar nisso daí, né?
Desse modo de funcionar o JavaScript, né?
Vamos supor que aqui vai ser o oliveira mesmo, né?
Então, vamos vir aqui, ó.
Customer.firstName igual, né?
Aí vai ser o quê, ó?
CustomerName zero.
Por que zero?
Porque ele é o primeiro item do meu array aqui, ó.
O CustomerName zero.
Então, deixa eu pegar o primeiro item daquele array, olha lá.
O firstName vai ser j, tá vendo aqui?
O restante, o lastName, vamos dizer assim, ó.
Então, vem aqui, põe o lastName, né?
Eu vou usar o quê?
Eu vou pegar o CustomerName ali, eu vou fazer um join nele.
No JavaScript, eu posso pegar um array e juntar os itens do array e gerar uma string, né?
Usando esse método join, né?
Então, por exemplo, ó.
Eu vou pegar cada item do meu array e eu vou juntar eles, separando eles, né?
Juntando, aqui no caso não é vírgula não, que é só espaço mesmo, ó.
Juntando esses itens por espaços em branco.
Então, por exemplo, ó.
O CustomerName zero, né?
Ficaria, olha lá, depois eu tenho que remover aqui o item.
Ele ficaria j, o lastName ficaria depois do j pra frente.
Então, eu removeria o j dali do nome pra poder montar o sobrenome.
Então, é mais comum do que vocês imaginam.
Um outro ponto legal de utilizar o split aqui, pessoal, é esse daqui, ó.
Você pega o campo e-mail.
Luiz, eu queria separar o campo e-mail do domínio.
A gente trabalha com marketing, né?
A pessoa quer salvar no Maltic lá, não só o e-mail, mas salvar o domínio do contato.
Pra poder segmentar depois, todo mundo quer e-mail, todo mundo quer hotmail, né?
Então, assim, ó, dá pra fazer aqui, ó, lá.
Então, o campo domínio seria o quê?
Customer, domínio.
É o CustomerName ali, vamos dizer assim, né?
Só que como eu quero a outra parte, eu vou usar o 1.
O 0 é no mundo do e-mail, né?
É o local, né?
É o nome que tá antes do arroba.
Eu quero o nome que tá depois do arroba.
Então, ele seria o valor do 1 ali, né?
Que é o primeiro item, o segundo item do meu array, né?
Então, assim, fica prático de trabalhar, né?
Eu vou deixar pra vocês, tem uma série de outras informações que dá pra você buscar aqui.
Como é que você faz o nome, sobrenome, removendo o nome, né?
Tem outros itens.
Até o capitular, eu vou deixar um código pra vocês, um código um pouco maior,
que ele trabalha também a questão do capitular, né?
Que ele não tem nativamente aqui no JavaScript.
Mas vocês entenderam, pessoal, como é que trabalha com o string?
