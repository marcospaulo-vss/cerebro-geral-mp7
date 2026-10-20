---
tipo: transcricao-aula
curso: Formação - Promova Web
especialista: Luiz Eduardo Oliveira Fonseca (Promovaweb)
modulo: "03. Integração N8N"
submodulo: "4 Extensões de Expressões do N8N (Módulo Básico)"
tag: "#F169"
message_id: 171
tamanho_mb: 44.0
atualizado: 2026-10-19
---

# #F169 29. Entendendo a Expressão $json

- **Curso:** [[cursos/formacao-promova-web/CURSO|Formação - Promova Web (Luiz Eduardo Fonseca)]]
- **Módulo:** `03. Integração N8N` | **Submódulo:** `4 Extensões de Expressões do N8N (Módulo Básico)`
- **Tamanho do Arquivo Original:** `44.0 MB`
- **Cérebro de Referência:** [[cerebros_referencias/Luiz_Eduardo_Promovaweb/PERFIL_E_FRAMEWORKS|Dossiê Promovaweb]]
- **Voltar ao Índice:** [[cursos/formacao-promova-web/00_INDICE_FORMACAO_PROMOVA_WEB|Índice de Aulas]]

---

## ⏱️ Transcrição Detalhada com Carimbos de Tempo

[00:00 - 00:29] Pessoal, para poder fazer esse curso aqui, eu vou deixar para vocês esse payload aqui de exemplo, aquele pedido lá do Trey que a gente já fez nos outros cursos, eu vou deixar aqui o link para vocês poderem ter acesso a ele, aquele payload, mas basicamente está aqui, é um payload de exemplo do Trey que me manda aqui dados de um pedido,
[00:29 - 00:58] tá bom, eu vou usar ele porque ele é bem completo, eu tenho certeza que vai ajudar bastante a gente aqui no andamento aqui do nosso curso, tá bom, é que é o seguinte pessoal, o N8N, eu vou pôr um node set aqui ó, o que ele chama de expressão pessoal, expressão é isso daqui ó, então por exemplo, eu vou ter aqui, eu vou arrastar para cá, a gente já viu como é que funciona o node set, eu vou arrastar um campo para cá, e o N8N ele vai criar uma expressão para mim, então eu vou arrastar um número para cá,
[00:58 - 01:10] ele criou, ele criou, que é o que ele fica no verdinho aqui ó, você pode acessar a expressão, aqui ó, aqui embaixo dos campos, às vezes fica em cima, às vezes fica embaixo, tá bom, mas você vai ter o fixed,
[01:11 - 01:21] o fixed, eles são informações que você especifica para ele, mas que ele não vai entender que é um código, o expressão é quando você informa algo para ele,
[01:21 - 01:31] mas ele entende que é um código, vocês viram no if, e vocês viram no switch, em alguns nodes, que eu posso colocar, por exemplo, um if para verificar números,
[01:32 - 01:39] eu posso usar a expressão aqui, e colocar o número como expressão também, qual que é a diferença pessoal, quando o N8N buscar essa informação
[01:39 - 01:49] para ele processar, se tiver como fixed, ele simplesmente pega a informação e processa, quando está como expressão, ele vai fazer o que no javascript
[01:49 - 01:59] a gente chama de eval, evaluation, ele vai rodar esse código, ele vai rodar esse código e vai pegar o retorno desse código e continuar,
[01:59 - 02:08] esse retorno de código tem que ter um valor, então nesse caso aqui pessoal, você pode ver que eu tenho aqui esse objeto,
[02:08 - 02:18] essa expressão, que é o ícone monetário aqui, json, tá, se eu chamo só ele pessoal, ele vai referenciar para mim,
[02:18 - 02:27] você pode ver aqui no result for item 1, ele vai sempre referenciar todo o meu input, então eu não tenho um input aqui no meu node,
[02:27 - 02:34] o input do meu node não é o pedido do Tray, que está como o dado pinado no primeiro node lá de execução manual,
[02:34 - 02:41] então entrou aqui ó, esse json representa esse input, tá, então aqui como você pode ver aqui embaixo,
[02:41 - 02:48] ele é um objeto e aqui estão todos os campos, Luiz, a gente viu no curso de referência a node,
[02:48 - 02:53] que se eu quiser buscar a informação no node mais para trás, eu vou poder usar daqui a pouquinho,
[02:53 - 03:00] vou mostrar isso para vocês, tá, mas o json, ele está buscando o dado pessoal, desse node imediatamente
[03:00 - 03:06] atrás aqui ó, então se eu tivesse mais um node aqui, eu não conseguiria acessar esses dados pelo json,
[03:06 - 03:14] e eu estando nesse node, esse campo, esse valor json corresponde a especificamente esse node anterior aqui,
[03:14 - 03:21] então isso aqui pessoal, dá um poder enorme para o ntn, porque eu consigo vir aqui e manipular um pouquinho mais isso,
[03:21 - 03:27] no dia a dia de vocês, vocês vão simplesmente arrastar os dados para cá, e chega um ponto pessoal,
[03:27 - 03:31] que você nem enxerga mais aquilo ali, porque aquilo ali vira uma coisa natural para vocês,
[03:31 - 03:35] mas tem muito poder oculto nisso daí, tá bom?
[03:35 - 03:41] Então esse json aqui pessoal, é interessante entender nele, que ele representa o componente anterior,
[03:42 - 03:50] e pode ver que quando eu escrevo json e aperto o ponto, ele vai listar para mim ó, todos os campos que estão ali,
[03:50 - 03:54] então você pode vir aqui ó, e navegar por todos os campos, tá vendo?
[03:54 - 04:02] E olha que legal pessoal, o ntn, ele mostra para mim, aqui ó, você pode ver que na frente do campo,
[04:02 - 04:06] acho que se eu passar o mouse dá certo, aqui ó, object, que no caso é o json,
[04:07 - 04:11] observações, que é o nome do campo, dois pontos string,
[04:12 - 04:17] ele mostra para mim, qual que é o tipo de dado desse meu campo,
[04:17 - 04:20] então esse meu campo data, ele é um string, meu campo número é um string,
[04:20 - 04:24] o meu campo número da ordem de compa, é uma string,
[04:24 - 04:27] vai para vocês né, o trait é uma característica de mandar tudo como string para vocês,
[04:28 - 04:30] mas isso aqui pessoal, é um componente bem legal,
[04:31 - 04:33] até para vocês poderem conhecer um pouquinho mais,
[04:33 - 04:35] sobre o payload de vocês, tá?
[04:35 - 04:38] Então aqui por exemplo, eu vou pegar um exemplo aqui, o campo observações,
[04:39 - 04:41] eu vou nomear aqui como observações,
[04:42 - 04:45] então, esse json corresponde ao campo anterior,
[04:45 - 04:50] e você vai poder apertar aqui um ponto, ó, e escolher os campos,
[04:50 - 04:53] Luiz, tem alguma regra, tem alguma pegadinha aí?
[04:53 - 04:57] Tem pessoal, como vocês podem ver pessoal, a expressão, ó,
[04:57 - 05:00] eu tenho que vir aqui, marcar como expressão, tá?
[05:01 - 05:06] E pode ver que ela tem essas, essas, esses, essas chaves duplas,
[05:06 - 05:09] então eu tenho que vir aqui, ó, se eu não colocar as chaves duplas,
[05:09 - 05:12] ela não funciona, olha lá, ele não roda,
[05:12 - 05:17] ele só vai rodar se tiver aqui as chaves duplas, tá pessoal?
[05:17 - 05:19] Então, essa aqui é a maior pegadinha,
[05:19 - 05:23] eu já peguei muito caso, de suporte, de ajuda, de consultoria,
[05:23 - 05:25] que Luiz, meu NetChain parou de funcionar,
[05:26 - 05:27] aí você é caramba, né cara?
[05:27 - 05:31] Aí você vai ver que é, tirou ali, ó, esse colchetezinho aqui,
[05:31 - 05:34] teve uma época do NetChain, uma versão do NetChain,
[05:34 - 05:37] que ele arrastava os componentes e não colocava a expressão correta,
[05:37 - 05:41] ele é um bug, bug horrível nele, né, de não colocar a chave ali,
[05:41 - 05:44] então para quem estava mais no começo assim, não tinha essa malícia,
[05:44 - 05:47] não tinha essa noção, acabava que a chave aqui não estava funcionando.
[05:47 - 05:49] Na verdade, era só vir e colocar, né,
[05:49 - 05:51] mas eles corrigiram rapidamente também isso aí, beleza,
[05:52 - 05:55] mas quando você coloca como expressão aqui no campo
[05:55 - 05:58] e coloca essas aspas duplas, ela fica assim,
[05:59 - 06:02] Luiz, e como que eu sei que algo está certo e algo está errado?
[06:02 - 06:07] O verde, pessoal, significa que o NetChain rodou esse snippet,
[06:08 - 06:11] rodou essa expressão e ele rodou com sucesso.
[06:11 - 06:14] Pode ver, ó, que eu tenho o campo observação interna,
[06:14 - 06:17] mas eu não tenho o campo observação interna 2,
[06:18 - 06:19] então pode ver, ó, que ele fica vermelho, ó.
[06:20 - 06:22] Então, se você vê uma expressão vermelha,
[06:22 - 06:27] geralmente é porque o NetChain já rodou ela aqui para testes dele
[06:27 - 06:30] e viu que gerou algum erro, opa, esse campo aqui não existe.
[06:30 - 06:33] Quando ele roda e vê que dá certo, ele fica verde.
[06:34 - 06:39] Então, assim, é claro que eu gostaria que tivesse algum outro sinal visual aqui
[06:39 - 06:42] que informasse, algum Vzinho, alguma coisinha que informasse,
[06:42 - 06:43] olha, essa expressão está correta,
[06:44 - 06:48] mas eles usam essa característica de colocar o fundo verde ou o fundo vermelho, tá, pessoal?
[06:48 - 06:52] Então, fundo vermelho, ou você não rodou no Ode ainda,
[06:52 - 06:54] ou por qualquer outro motivo, por exemplo, aqui, ó,
[06:54 - 06:57] vou salvar aqui e vou rodar, eu vou atualizar.
[06:57 - 07:00] Então, às vezes, não está errado,
[07:00 - 07:02] mas significa que, pode significar que ele não rodou.
[07:03 - 07:05] Olha lá, então ele rodou, testou, deu certo,
[07:06 - 07:06] está vendo aqui, ó,
[07:07 - 07:11] mas se ficar vermelho é porque tem alguma coisa errada ali, tá bom?
[07:11 - 07:14] Eu queria que tivesse uma outra maneira de exemplificar isso,
[07:14 - 07:16] mas essa é a que eles usam.
[07:16 - 07:18] Então, o principal ponto aqui, pessoal,
[07:19 - 07:22] quer referenciar o dado anterior, ao Node anterior,
[07:22 - 07:24] o input desse Node aqui,
[07:24 - 07:26] você vai utilizar o JSON.
[07:26 - 07:29] Sempre que você arrastar, pessoal,
[07:29 - 07:32] esse cara aqui, ó, do input,
[07:33 - 07:34] sempre que você arrastar aqui,
[07:34 - 07:37] e se o Node que vocês estão arrastando
[07:37 - 07:38] é o Node anterior,
[07:38 - 07:39] ele vai vir como JSON.
[07:40 - 07:42] Se vocês buscaram Nodes mais para trás,
[07:43 - 07:44] não vai vir como JSON,
[07:44 - 07:45] vai vir o que eu vou mostrar para vocês agora,
[07:46 - 07:47] na próxima aula.

---

## 📄 Transcrição Integral Contínua

Pessoal, para poder fazer esse curso aqui, eu vou deixar para vocês esse payload aqui de exemplo, aquele pedido lá do Trey que a gente já fez nos outros cursos, eu vou deixar aqui o link para vocês poderem ter acesso a ele, aquele payload, mas basicamente está aqui, é um payload de exemplo do Trey que me manda aqui dados de um pedido,
tá bom, eu vou usar ele porque ele é bem completo, eu tenho certeza que vai ajudar bastante a gente aqui no andamento aqui do nosso curso, tá bom, é que é o seguinte pessoal, o N8N, eu vou pôr um node set aqui ó, o que ele chama de expressão pessoal, expressão é isso daqui ó, então por exemplo, eu vou ter aqui, eu vou arrastar para cá, a gente já viu como é que funciona o node set, eu vou arrastar um campo para cá, e o N8N ele vai criar uma expressão para mim, então eu vou arrastar um número para cá,
ele criou, ele criou, que é o que ele fica no verdinho aqui ó, você pode acessar a expressão, aqui ó, aqui embaixo dos campos, às vezes fica em cima, às vezes fica embaixo, tá bom, mas você vai ter o fixed,
o fixed, eles são informações que você especifica para ele, mas que ele não vai entender que é um código, o expressão é quando você informa algo para ele,
mas ele entende que é um código, vocês viram no if, e vocês viram no switch, em alguns nodes, que eu posso colocar, por exemplo, um if para verificar números,
eu posso usar a expressão aqui, e colocar o número como expressão também, qual que é a diferença pessoal, quando o N8N buscar essa informação
para ele processar, se tiver como fixed, ele simplesmente pega a informação e processa, quando está como expressão, ele vai fazer o que no javascript
a gente chama de eval, evaluation, ele vai rodar esse código, ele vai rodar esse código e vai pegar o retorno desse código e continuar,
esse retorno de código tem que ter um valor, então nesse caso aqui pessoal, você pode ver que eu tenho aqui esse objeto,
essa expressão, que é o ícone monetário aqui, json, tá, se eu chamo só ele pessoal, ele vai referenciar para mim,
você pode ver aqui no result for item 1, ele vai sempre referenciar todo o meu input, então eu não tenho um input aqui no meu node,
o input do meu node não é o pedido do Tray, que está como o dado pinado no primeiro node lá de execução manual,
então entrou aqui ó, esse json representa esse input, tá, então aqui como você pode ver aqui embaixo,
ele é um objeto e aqui estão todos os campos, Luiz, a gente viu no curso de referência a node,
que se eu quiser buscar a informação no node mais para trás, eu vou poder usar daqui a pouquinho,
vou mostrar isso para vocês, tá, mas o json, ele está buscando o dado pessoal, desse node imediatamente
atrás aqui ó, então se eu tivesse mais um node aqui, eu não conseguiria acessar esses dados pelo json,
e eu estando nesse node, esse campo, esse valor json corresponde a especificamente esse node anterior aqui,
então isso aqui pessoal, dá um poder enorme para o ntn, porque eu consigo vir aqui e manipular um pouquinho mais isso,
no dia a dia de vocês, vocês vão simplesmente arrastar os dados para cá, e chega um ponto pessoal,
que você nem enxerga mais aquilo ali, porque aquilo ali vira uma coisa natural para vocês,
mas tem muito poder oculto nisso daí, tá bom?
Então esse json aqui pessoal, é interessante entender nele, que ele representa o componente anterior,
e pode ver que quando eu escrevo json e aperto o ponto, ele vai listar para mim ó, todos os campos que estão ali,
então você pode vir aqui ó, e navegar por todos os campos, tá vendo?
E olha que legal pessoal, o ntn, ele mostra para mim, aqui ó, você pode ver que na frente do campo,
acho que se eu passar o mouse dá certo, aqui ó, object, que no caso é o json,
observações, que é o nome do campo, dois pontos string,
ele mostra para mim, qual que é o tipo de dado desse meu campo,
então esse meu campo data, ele é um string, meu campo número é um string,
o meu campo número da ordem de compa, é uma string,
vai para vocês né, o trait é uma característica de mandar tudo como string para vocês,
mas isso aqui pessoal, é um componente bem legal,
até para vocês poderem conhecer um pouquinho mais,
sobre o payload de vocês, tá?
Então aqui por exemplo, eu vou pegar um exemplo aqui, o campo observações,
eu vou nomear aqui como observações,
então, esse json corresponde ao campo anterior,
e você vai poder apertar aqui um ponto, ó, e escolher os campos,
Luiz, tem alguma regra, tem alguma pegadinha aí?
Tem pessoal, como vocês podem ver pessoal, a expressão, ó,
eu tenho que vir aqui, marcar como expressão, tá?
E pode ver que ela tem essas, essas, esses, essas chaves duplas,
então eu tenho que vir aqui, ó, se eu não colocar as chaves duplas,
ela não funciona, olha lá, ele não roda,
ele só vai rodar se tiver aqui as chaves duplas, tá pessoal?
Então, essa aqui é a maior pegadinha,
eu já peguei muito caso, de suporte, de ajuda, de consultoria,
que Luiz, meu NetChain parou de funcionar,
aí você é caramba, né cara?
Aí você vai ver que é, tirou ali, ó, esse colchetezinho aqui,
teve uma época do NetChain, uma versão do NetChain,
que ele arrastava os componentes e não colocava a expressão correta,
ele é um bug, bug horrível nele, né, de não colocar a chave ali,
então para quem estava mais no começo assim, não tinha essa malícia,
não tinha essa noção, acabava que a chave aqui não estava funcionando.
Na verdade, era só vir e colocar, né,
mas eles corrigiram rapidamente também isso aí, beleza,
mas quando você coloca como expressão aqui no campo
e coloca essas aspas duplas, ela fica assim,
Luiz, e como que eu sei que algo está certo e algo está errado?
O verde, pessoal, significa que o NetChain rodou esse snippet,
rodou essa expressão e ele rodou com sucesso.
Pode ver, ó, que eu tenho o campo observação interna,
mas eu não tenho o campo observação interna 2,
então pode ver, ó, que ele fica vermelho, ó.
Então, se você vê uma expressão vermelha,
geralmente é porque o NetChain já rodou ela aqui para testes dele
e viu que gerou algum erro, opa, esse campo aqui não existe.
Quando ele roda e vê que dá certo, ele fica verde.
Então, assim, é claro que eu gostaria que tivesse algum outro sinal visual aqui
que informasse, algum Vzinho, alguma coisinha que informasse,
olha, essa expressão está correta,
mas eles usam essa característica de colocar o fundo verde ou o fundo vermelho, tá, pessoal?
Então, fundo vermelho, ou você não rodou no Ode ainda,
ou por qualquer outro motivo, por exemplo, aqui, ó,
vou salvar aqui e vou rodar, eu vou atualizar.
Então, às vezes, não está errado,
mas significa que, pode significar que ele não rodou.
Olha lá, então ele rodou, testou, deu certo,
está vendo aqui, ó,
mas se ficar vermelho é porque tem alguma coisa errada ali, tá bom?
Eu queria que tivesse uma outra maneira de exemplificar isso,
mas essa é a que eles usam.
Então, o principal ponto aqui, pessoal,
quer referenciar o dado anterior, ao Node anterior,
o input desse Node aqui,
você vai utilizar o JSON.
Sempre que você arrastar, pessoal,
esse cara aqui, ó, do input,
sempre que você arrastar aqui,
e se o Node que vocês estão arrastando
é o Node anterior,
ele vai vir como JSON.
Se vocês buscaram Nodes mais para trás,
não vai vir como JSON,
vai vir o que eu vou mostrar para vocês agora,
na próxima aula.
