---
tipo: transcricao-aula
curso: Formação - Promova Web
especialista: Luiz Eduardo Oliveira Fonseca (Promovaweb)
modulo: "03. Integração N8N"
submodulo: "4 Extensões de Expressões do N8N (Módulo Básico)"
tag: "#F174"
message_id: 176
tamanho_mb: 57.05
atualizado: 2026-10-19
---

# #F174 34. Formatação de Strings

- **Curso:** [[cursos/formacao-promova-web/CURSO|Formação - Promova Web (Luiz Eduardo Fonseca)]]
- **Módulo:** `03. Integração N8N` | **Submódulo:** `4 Extensões de Expressões do N8N (Módulo Básico)`
- **Tamanho do Arquivo Original:** `57.05 MB`
- **Cérebro de Referência:** [[cerebros_referencias/Luiz_Eduardo_Promovaweb/PERFIL_E_FRAMEWORKS|Dossiê Promovaweb]]
- **Voltar ao Índice:** [[cursos/formacao-promova-web/00_INDICE_FORMACAO_PROMOVA_WEB|Índice de Aulas]]

---

## ⏱️ Transcrição Detalhada com Carimbos de Tempo

[00:00 - 00:28] Pessoal, o N8N vai ter um conjunto de expressões para vocês, só para texto, então, essas funções que eu vou oferecer para vocês, é para que vocês possam incrementar o seu workflow, e incrementar o workflow significa você poder utilizar isso para o seu próprio bem, para você poder rodar melhor os seus fluxos.
[00:28 - 00:51] Então, aqui, eu vou mostrar para vocês, eu acho que é o mais básico de todos, são alguns, são 1, 2, 3, 4, 5, que eu acho que todo mundo deveria utilizar o tempo inteiro nos seus workflows, mas por ser o item que eles não documentaram tanto, não é tão visível ali, e eu sou a favor de existir até esse node.
[00:51 - 01:09] Quem fez o curso de DevOps, lá o curso de gestão de imagem, de Community Nodes, tem um Community Nodes que faz isso, que é o Text Manipulation, tá, então existe um Community Nodes que é completaço, mas eu acho que deveria vir no Coordinate Chain, isso daí, tá, mas enquanto eles não fazem, vocês vão aprender aqui, tá.
[01:09 - 01:12] Então, eu vou arrastar aqui, pessoal, o meu campinho nome, tá bom.
[01:13 - 01:21] Tem sistema, pessoal, que vai te mandar a informação já formatadinha, tá, que é o caso aqui da Trey, ó.
[01:22 - 01:32] Tem sistema, pessoal, que ele envia para você a informação do modo como o usuário escreve, e aí vocês podem esperar os maiores absurdos de todos os tempos, que com certeza vai vir ali.
[01:33 - 01:39] Eu, aqui na PromovWeb, eu tenho alguns pedidos do Hotmart, que a primeira letra está em minúscula e o restante todo em maiúsculo.
[01:39 - 01:47] Então, o cara apertou o Caps Lock, na hora de escrever o maiúsculo, ele apertou o Shift, ficou minúsculo, ele escreveu o restante todo em letra maiúscula.
[01:47 - 01:52] O usuário, pessoal, ele vai fazer isso daí, não adianta, faz parte do jogo, tá.
[01:52 - 01:58] A gente tem que criar sistemas cada vez melhores para poder ajudar o cara a evitar isso daí, né.
[01:58 - 02:05] Tem sistema que fala, ó, no Mac agora, na versão do Sonoma, quando você está com o Caps Lock ligado e você clica no campo, ele fala, você está com o Caps Lock ligado.
[02:05 - 02:07] Fica um simbolozinho lá.
[02:07 - 02:10] Eu acho que no Windows também deve ter algum tipo de ajuda em relação a isso.
[02:11 - 02:13] Mas, pessoal, o cliente faz o jeito dele.
[02:14 - 02:18] E isso quando o próprio sistema não envia para você assim, o Hotmart manda tudo em maiúsculo.
[02:19 - 02:22] O Hotmart, todas as coisas dele estão tudo em maiúsculo.
[02:23 - 02:30] Nossa, Luiz, eu não quero salvar assim do meu banco, eu não quero enviar uma mensagem para o cliente com o nome dele tudo desbagunçado.
[02:30 - 02:31] Eu queria formatar bonitinho, cara.
[02:31 - 02:32] Eu queria deixar o nome dele arrumadinho.
[02:33 - 02:35] Primeira letra maiúsculo, restante minúsculo.
[02:36 - 02:40] Então, pessoal, aqui, ó, nas expressões, eu arrastei um campo que era o tipo String, tá.
[02:40 - 02:45] Então, vocês podem ver aqui pelo esquema, ó, que esse nome, ó, ele está com o A.
[02:45 - 02:45] Cadê ele aqui, ó.
[02:46 - 02:47] Olha lá, está com o A, né.
[02:47 - 02:48] Então, ele é uma String, tá.
[02:48 - 02:58] Quando você está lidando com uma String, quando você aperta ponto, você vai ter aqui, pessoal, uma série de funções, tá.
[02:58 - 03:04] Eu vou deixar para vocês aqui o link, tá, com uma referência para essas funções aqui do próprio NATN, tá bom.
[03:04 - 03:08] Mas eles criaram aqui, pessoal, algumas bem interessantes, tá.
[03:08 - 03:12] Então, eu vou ter aqui, ó, a 2LowerCase.
[03:13 - 03:18] A 2LowerCase, pessoal, coloca tudinho para mim, ó, em letras minúsculas.
[03:19 - 03:21] Luiz, por que eu vou usar isso?
[03:21 - 03:23] Eu não sei, pessoal, pode ser um padrão seu, tá.
[03:23 - 03:23] Eu vou falar para vocês.
[03:24 - 03:29] Se vocês forem pegar, por exemplo, galera que mexe com Oracle, há 20 anos atrás,
[03:30 - 03:32] galera da Oracle salvava tudo com letra maiúscula.
[03:33 - 03:34] A famosa caixa alta, né.
[03:34 - 03:36] Salvava tudo em caixa alta.
[03:36 - 03:39] Se vocês conhecerem um DBA que trabalha com Oracle há mais de 20 anos,
[03:39 - 03:41] com certeza ele vai lembrar dessa época aí.
[03:42 - 03:45] Era meio que um padrão, mas que ele serva também, a gente fazia isso.
[03:45 - 03:46] Por que, pessoal?
[03:46 - 03:48] Porque os sistemas, eles são case sensitive.
[03:48 - 03:52] Então, para ele, o J maiúsculo e o J minúsculo é diferente.
[03:52 - 03:56] Então, o João em minúsculo é diferente do João em maiúsculo.
[03:57 - 04:02] Então, você já trabalhava num padrão tudo maiúsculo para ficar mais fácil de consultar o sistema, tudo, tá.
[04:03 - 04:07] Então, existiu esse momento na área de programação, né.
[04:08 - 04:09] Hoje não é tanto mais assim, tá bom.
[04:10 - 04:14] Mas é legal, pessoal, porque às vezes você quer enviar uma informação tudo em minúsculo mesmo.
[04:15 - 04:20] Além do lowercase, você pode vir aqui e dar um true uppercase,
[04:20 - 04:23] que vai colocar tudo em caixa alta, tudo em maiúsculo, ó.
[04:23 - 04:28] Então, também fica a seu critério aí de como que você vai querer trabalhar com isso daqui, tá bom.
[04:29 - 04:31] Esse cara, pessoal, eles são dois extremos.
[04:31 - 04:33] Tudo em minúsculo, tudo em minúsculo, tá.
[04:34 - 04:38] Você vai ter também aqui, ó, um que o lowercase e o uppercase,
[04:38 - 04:40] o próprio framework já tem, né.
[04:40 - 04:41] O próprio JavaScript já tem isso daí.
[04:42 - 04:45] Mas esse daqui, por exemplo, ó, tem o true.
[04:46 - 04:47] Deixa eu só para vocês verem aqui, ó.
[04:47 - 04:50] Eu vou ter o true title case aqui, ó.
[04:51 - 04:54] Esse cara, ele já é legalzinha, porque ele já pega, ó.
[04:55 - 05:02] Ele já pega o João José da Silva, já coloca a primeira letra em maiúsculo e o restante em minúsculo.
[05:03 - 05:04] Então, você já vai ter um padrãozinho.
[05:05 - 05:10] Como ele não é um sistema que processa nome, ele não sabe que isso aqui é uma ligação de nome, né.
[05:11 - 05:14] Então, ele vai colocar esse dá como maiúsculo também, tá bom.
[05:14 - 05:15] Mas não fica errado, tá, gente.
[05:15 - 05:17] Não está errado trabalhar assim, tá bom.
[05:17 - 05:19] Mas já é um grande avanço aí.
[05:19 - 05:21] Vai receber nome de usuário.
[05:22 - 05:24] Pessoal, vem aqui e coloca aqui o...
[05:24 - 05:27] Vai salvar em algum lugar, num banco, numa planilha.
[05:27 - 05:29] Vai enviar uma mensagem para o cara.
[05:29 - 05:31] E você não sabe como é que está vindo a informação.
[05:32 - 05:35] Aplica o true title case que vocês vão ficar...
[05:36 - 05:37] É, vão ficar bem aí, tá bom.
[05:38 - 05:43] Aqui ainda, pessoal, tem um outro item que muita gente gosta de utilizar.
[05:43 - 05:44] Que é esse daqui, ó.
[05:44 - 05:45] O true.
[05:46 - 05:47] Cadê ele aqui, ó.
[05:47 - 05:48] Snake case.
[05:49 - 05:51] Então, ele vai pegar as palavras, ó.
[05:51 - 05:53] E vai converter tudo para minúsculo.
[05:53 - 05:56] E vai colocar um underline nos espaços em branco.
[05:56 - 05:58] Para você poder criar nome do usuário.
[05:58 - 06:01] Para você poder fazer, sabe, esse tipo de processamento aí.
[06:01 - 06:01] Tá bom.
[06:02 - 06:05] Então, eu também gosto bastante isso daqui, de utilizar o snake case aqui.
[06:06 - 06:10] Única coisa ruim ainda aqui, é que o snake case dele não tira o acento ali, ó.
[06:10 - 06:14] Em várias linguagens de programação, o snake case também remove os acentos.
[06:14 - 06:17] Mas vamos ver que se em breve não vem uma atualização em cima disso daí.
[06:17 - 06:19] Para poder resolver esse probleminha para a gente também, tá.
[06:20 - 06:21] Mas muito legal isso daqui.
[06:22 - 06:23] E tem um outro, pessoal, aqui.
[06:23 - 06:26] Eu vou pegar aqui um outro campo de exemplo, que é o campo observações.
[06:28 - 06:31] Que esse campo observações, ele tem ali de propósito.
[06:32 - 06:33] Só para a gente poder mostrar.
[06:34 - 06:35] Pode ver, pessoal, que aqui, ó.
[06:35 - 06:39] Quem é um pouco mais cri-cri com as coisas, né.
[06:39 - 06:41] Programador, a gente repara em detalhes, pessoal.
[06:41 - 06:43] Programador é uma vida difícil por causa disso.
[06:44 - 06:44] Olha só.
[06:45 - 06:47] Tem um espaço em branco sobrando.
[06:48 - 06:50] Alguém achou o espaço em branco sobrando?
[06:51 - 06:52] Aqui no finalzinho, aqui, ó.
[06:53 - 06:56] Tá vendo que tem um espacinho a mais no finalzinho ali?
[06:57 - 06:57] Por quê, pessoal?
[06:57 - 06:59] Às vezes o usuário vai digitar, ele aperta o espaço,
[06:59 - 07:02] ele coloca um espaço em branco antes e escreve o nome dele.
[07:03 - 07:07] Ou ele coloca um espaço em branco depois e escreve lá o e-mail dele.
[07:07 - 07:10] Existe uma função, pessoal, que é a trim.
[07:10 - 07:11] Aqui, ó.
[07:11 - 07:12] Vai estar aqui como trim, ó.
[07:12 - 07:16] Você vai ter o trim end, o trim start.
[07:16 - 07:17] E vai ter o trim.
[07:17 - 07:22] O trim, pessoal, ele remove espaços em branco nos dois extremos.
[07:22 - 07:26] Então, se tiver um espaço em branco no começo ou no fim,
[07:26 - 07:29] ele vai remover, vai deixar só a frase normal mesmo,
[07:30 - 07:31] mas ele vai remover esse excesso.
[07:32 - 07:33] Então, se eu rodar o trim aqui, por exemplo, ó.
[07:33 - 07:36] Não tem esse espacinho branco no final aqui, ó.
[07:36 - 07:38] Se eu rodar ele agora, ó lá, ele sumiu, ó.
[07:38 - 07:40] Ele tirou aquele espacinho pra mim, tá.
[07:40 - 07:42] Isso aí, pessoal, por que é importante isso?
[07:42 - 07:43] Porque não é uma URL ali.
[07:44 - 07:46] Se você colocar um espaço em branco numa URL,
[07:46 - 07:48] na hora que eu converter essa URL pra URL mesmo,
[07:48 - 07:53] ele vai criar lá o item 20 lá pra poder ficar esse espaço na URL.
[07:53 - 07:55] Você não quer isso aí, vai ficar um maisinho nele.
[07:56 - 08:00] Então, pessoal, o trim serve pra você poder dar essa limpadinha de espaços extras,
[08:00 - 08:03] espaço em branco, que por algum motivo ele tá ali.
[08:03 - 08:08] O trim start, ele serve pra você poder limpar só do começo.
[08:08 - 08:12] O trim end é pra você limpar espaços em branco só do final, tá bom?
[08:13 - 08:15] Pessoal, na grande maioria dos casos, eu uso só o trim mesmo, né?
[08:16 - 08:16] Então, eu aplico o trim.
[08:17 - 08:23] E aqui, pessoal, você pode encadear algumas mensagens, alguns componentes.
[08:23 - 08:27] Então, eu não mostrei pra vocês na aula anterior aqui o to...
[08:27 - 08:31] Aqui, ó, vou ter o sentence case aqui, por exemplo, ó.
[08:31 - 08:33] O to sentence case.
[08:33 - 08:36] Então, eu vou aplicar aqui um to sentence case nele,
[08:36 - 08:39] que ele vai pegar a primeira palavra, a restante ele deixa minúsculo.
[08:40 - 08:40] Tá?
[08:40 - 08:41] Então, vamos supor que isso aqui é uma frase.
[08:42 - 08:44] Então, eu vou ter várias palavras ali.
[08:44 - 08:49] O to sentence case pega a primeira palavra só e coloca ela em maiúscula em todos.
[08:49 - 08:51] E eu vou aplicar um trim depois.
[08:51 - 08:55] Então, eu posso encadear ali essas minhas funções, essas minhas expressões.
[08:56 - 08:57] Então, eu aplico uma, eu já aplico outra.
[08:58 - 09:00] No mesmo componente set aqui, ó.
[09:00 - 09:02] No mesmo nome ali, eu já posso aplicar tudo, né?
[09:02 - 09:03] Então, aqui, por exemplo, ó.
[09:03 - 09:09] No cliente.nome, eu já vou aplicar um sentence case nele.
[09:09 - 09:11] e já vou aplicar também um trim nele.
[09:12 - 09:14] E eu vou poder aplicar qualquer outra coisa que eu quiser nele
[09:14 - 09:16] pra poder já deixar esse nome arrumadinho, tá?
[09:17 - 09:17] Isso aqui, pessoal, ó.
[09:17 - 09:21] O NHN fez maravilhosamente pra gente.
[09:21 - 09:23] Fica muito, muito, muito legal mesmo, tá?
[09:24 - 09:27] Então, esse trim aqui, ele é bem legal também, tá?
[09:27 - 09:28] O sneak é legal.
[09:28 - 09:33] O uppercase, lowercase, o sentence case e o title case, tá?
[09:34 - 09:35] Pra nome aqui, né?
[09:35 - 09:38] Eu usei o exemplo do sentence, que é o do campo de observações,
[09:38 - 09:41] mas pra nome fica legal o to title case, né?
[09:42 - 09:43] Então, aqui, ó.
[09:43 - 09:44] Se vier tudo maiúsculo pra mim,
[09:45 - 09:46] ele já vai deixar tudo normalzinho
[09:46 - 09:50] e já vai remover um espaço final ali pelo trim.
[09:50 - 09:51] E, beleza.
[09:52 - 09:53] Formatei o meu nome, tá, pessoal?
[09:53 - 09:55] Então, essas funções de string aqui,
[09:55 - 09:57] de formatação, são fantásticas.
[09:59 - 10:00] Tá?

---

## 📄 Transcrição Integral Contínua

Pessoal, o N8N vai ter um conjunto de expressões para vocês, só para texto, então, essas funções que eu vou oferecer para vocês, é para que vocês possam incrementar o seu workflow, e incrementar o workflow significa você poder utilizar isso para o seu próprio bem, para você poder rodar melhor os seus fluxos.
Então, aqui, eu vou mostrar para vocês, eu acho que é o mais básico de todos, são alguns, são 1, 2, 3, 4, 5, que eu acho que todo mundo deveria utilizar o tempo inteiro nos seus workflows, mas por ser o item que eles não documentaram tanto, não é tão visível ali, e eu sou a favor de existir até esse node.
Quem fez o curso de DevOps, lá o curso de gestão de imagem, de Community Nodes, tem um Community Nodes que faz isso, que é o Text Manipulation, tá, então existe um Community Nodes que é completaço, mas eu acho que deveria vir no Coordinate Chain, isso daí, tá, mas enquanto eles não fazem, vocês vão aprender aqui, tá.
Então, eu vou arrastar aqui, pessoal, o meu campinho nome, tá bom.
Tem sistema, pessoal, que vai te mandar a informação já formatadinha, tá, que é o caso aqui da Trey, ó.
Tem sistema, pessoal, que ele envia para você a informação do modo como o usuário escreve, e aí vocês podem esperar os maiores absurdos de todos os tempos, que com certeza vai vir ali.
Eu, aqui na PromovWeb, eu tenho alguns pedidos do Hotmart, que a primeira letra está em minúscula e o restante todo em maiúsculo.
Então, o cara apertou o Caps Lock, na hora de escrever o maiúsculo, ele apertou o Shift, ficou minúsculo, ele escreveu o restante todo em letra maiúscula.
O usuário, pessoal, ele vai fazer isso daí, não adianta, faz parte do jogo, tá.
A gente tem que criar sistemas cada vez melhores para poder ajudar o cara a evitar isso daí, né.
Tem sistema que fala, ó, no Mac agora, na versão do Sonoma, quando você está com o Caps Lock ligado e você clica no campo, ele fala, você está com o Caps Lock ligado.
Fica um simbolozinho lá.
Eu acho que no Windows também deve ter algum tipo de ajuda em relação a isso.
Mas, pessoal, o cliente faz o jeito dele.
E isso quando o próprio sistema não envia para você assim, o Hotmart manda tudo em maiúsculo.
O Hotmart, todas as coisas dele estão tudo em maiúsculo.
Nossa, Luiz, eu não quero salvar assim do meu banco, eu não quero enviar uma mensagem para o cliente com o nome dele tudo desbagunçado.
Eu queria formatar bonitinho, cara.
Eu queria deixar o nome dele arrumadinho.
Primeira letra maiúsculo, restante minúsculo.
Então, pessoal, aqui, ó, nas expressões, eu arrastei um campo que era o tipo String, tá.
Então, vocês podem ver aqui pelo esquema, ó, que esse nome, ó, ele está com o A.
Cadê ele aqui, ó.
Olha lá, está com o A, né.
Então, ele é uma String, tá.
Quando você está lidando com uma String, quando você aperta ponto, você vai ter aqui, pessoal, uma série de funções, tá.
Eu vou deixar para vocês aqui o link, tá, com uma referência para essas funções aqui do próprio NATN, tá bom.
Mas eles criaram aqui, pessoal, algumas bem interessantes, tá.
Então, eu vou ter aqui, ó, a 2LowerCase.
A 2LowerCase, pessoal, coloca tudinho para mim, ó, em letras minúsculas.
Luiz, por que eu vou usar isso?
Eu não sei, pessoal, pode ser um padrão seu, tá.
Eu vou falar para vocês.
Se vocês forem pegar, por exemplo, galera que mexe com Oracle, há 20 anos atrás,
galera da Oracle salvava tudo com letra maiúscula.
A famosa caixa alta, né.
Salvava tudo em caixa alta.
Se vocês conhecerem um DBA que trabalha com Oracle há mais de 20 anos,
com certeza ele vai lembrar dessa época aí.
Era meio que um padrão, mas que ele serva também, a gente fazia isso.
Por que, pessoal?
Porque os sistemas, eles são case sensitive.
Então, para ele, o J maiúsculo e o J minúsculo é diferente.
Então, o João em minúsculo é diferente do João em maiúsculo.
Então, você já trabalhava num padrão tudo maiúsculo para ficar mais fácil de consultar o sistema, tudo, tá.
Então, existiu esse momento na área de programação, né.
Hoje não é tanto mais assim, tá bom.
Mas é legal, pessoal, porque às vezes você quer enviar uma informação tudo em minúsculo mesmo.
Além do lowercase, você pode vir aqui e dar um true uppercase,
que vai colocar tudo em caixa alta, tudo em maiúsculo, ó.
Então, também fica a seu critério aí de como que você vai querer trabalhar com isso daqui, tá bom.
Esse cara, pessoal, eles são dois extremos.
Tudo em minúsculo, tudo em minúsculo, tá.
Você vai ter também aqui, ó, um que o lowercase e o uppercase,
o próprio framework já tem, né.
O próprio JavaScript já tem isso daí.
Mas esse daqui, por exemplo, ó, tem o true.
Deixa eu só para vocês verem aqui, ó.
Eu vou ter o true title case aqui, ó.
Esse cara, ele já é legalzinha, porque ele já pega, ó.
Ele já pega o João José da Silva, já coloca a primeira letra em maiúsculo e o restante em minúsculo.
Então, você já vai ter um padrãozinho.
Como ele não é um sistema que processa nome, ele não sabe que isso aqui é uma ligação de nome, né.
Então, ele vai colocar esse dá como maiúsculo também, tá bom.
Mas não fica errado, tá, gente.
Não está errado trabalhar assim, tá bom.
Mas já é um grande avanço aí.
Vai receber nome de usuário.
Pessoal, vem aqui e coloca aqui o...
Vai salvar em algum lugar, num banco, numa planilha.
Vai enviar uma mensagem para o cara.
E você não sabe como é que está vindo a informação.
Aplica o true title case que vocês vão ficar...
É, vão ficar bem aí, tá bom.
Aqui ainda, pessoal, tem um outro item que muita gente gosta de utilizar.
Que é esse daqui, ó.
O true.
Cadê ele aqui, ó.
Snake case.
Então, ele vai pegar as palavras, ó.
E vai converter tudo para minúsculo.
E vai colocar um underline nos espaços em branco.
Para você poder criar nome do usuário.
Para você poder fazer, sabe, esse tipo de processamento aí.
Tá bom.
Então, eu também gosto bastante isso daqui, de utilizar o snake case aqui.
Única coisa ruim ainda aqui, é que o snake case dele não tira o acento ali, ó.
Em várias linguagens de programação, o snake case também remove os acentos.
Mas vamos ver que se em breve não vem uma atualização em cima disso daí.
Para poder resolver esse probleminha para a gente também, tá.
Mas muito legal isso daqui.
E tem um outro, pessoal, aqui.
Eu vou pegar aqui um outro campo de exemplo, que é o campo observações.
Que esse campo observações, ele tem ali de propósito.
Só para a gente poder mostrar.
Pode ver, pessoal, que aqui, ó.
Quem é um pouco mais cri-cri com as coisas, né.
Programador, a gente repara em detalhes, pessoal.
Programador é uma vida difícil por causa disso.
Olha só.
Tem um espaço em branco sobrando.
Alguém achou o espaço em branco sobrando?
Aqui no finalzinho, aqui, ó.
Tá vendo que tem um espacinho a mais no finalzinho ali?
Por quê, pessoal?
Às vezes o usuário vai digitar, ele aperta o espaço,
ele coloca um espaço em branco antes e escreve o nome dele.
Ou ele coloca um espaço em branco depois e escreve lá o e-mail dele.
Existe uma função, pessoal, que é a trim.
Aqui, ó.
Vai estar aqui como trim, ó.
Você vai ter o trim end, o trim start.
E vai ter o trim.
O trim, pessoal, ele remove espaços em branco nos dois extremos.
Então, se tiver um espaço em branco no começo ou no fim,
ele vai remover, vai deixar só a frase normal mesmo,
mas ele vai remover esse excesso.
Então, se eu rodar o trim aqui, por exemplo, ó.
Não tem esse espacinho branco no final aqui, ó.
Se eu rodar ele agora, ó lá, ele sumiu, ó.
Ele tirou aquele espacinho pra mim, tá.
Isso aí, pessoal, por que é importante isso?
Porque não é uma URL ali.
Se você colocar um espaço em branco numa URL,
na hora que eu converter essa URL pra URL mesmo,
ele vai criar lá o item 20 lá pra poder ficar esse espaço na URL.
Você não quer isso aí, vai ficar um maisinho nele.
Então, pessoal, o trim serve pra você poder dar essa limpadinha de espaços extras,
espaço em branco, que por algum motivo ele tá ali.
O trim start, ele serve pra você poder limpar só do começo.
O trim end é pra você limpar espaços em branco só do final, tá bom?
Pessoal, na grande maioria dos casos, eu uso só o trim mesmo, né?
Então, eu aplico o trim.
E aqui, pessoal, você pode encadear algumas mensagens, alguns componentes.
Então, eu não mostrei pra vocês na aula anterior aqui o to...
Aqui, ó, vou ter o sentence case aqui, por exemplo, ó.
O to sentence case.
Então, eu vou aplicar aqui um to sentence case nele,
que ele vai pegar a primeira palavra, a restante ele deixa minúsculo.
Tá?
Então, vamos supor que isso aqui é uma frase.
Então, eu vou ter várias palavras ali.
O to sentence case pega a primeira palavra só e coloca ela em maiúscula em todos.
E eu vou aplicar um trim depois.
Então, eu posso encadear ali essas minhas funções, essas minhas expressões.
Então, eu aplico uma, eu já aplico outra.
No mesmo componente set aqui, ó.
No mesmo nome ali, eu já posso aplicar tudo, né?
Então, aqui, por exemplo, ó.
No cliente.nome, eu já vou aplicar um sentence case nele.
e já vou aplicar também um trim nele.
E eu vou poder aplicar qualquer outra coisa que eu quiser nele
pra poder já deixar esse nome arrumadinho, tá?
Isso aqui, pessoal, ó.
O NHN fez maravilhosamente pra gente.
Fica muito, muito, muito legal mesmo, tá?
Então, esse trim aqui, ele é bem legal também, tá?
O sneak é legal.
O uppercase, lowercase, o sentence case e o title case, tá?
Pra nome aqui, né?
Eu usei o exemplo do sentence, que é o do campo de observações,
mas pra nome fica legal o to title case, né?
Então, aqui, ó.
Se vier tudo maiúsculo pra mim,
ele já vai deixar tudo normalzinho
e já vai remover um espaço final ali pelo trim.
E, beleza.
Formatei o meu nome, tá, pessoal?
Então, essas funções de string aqui,
de formatação, são fantásticas.
Tá?
