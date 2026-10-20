---
tipo: transcricao-aula
curso: Formação - Promova Web
especialista: Luiz Eduardo Oliveira Fonseca (Promovaweb)
modulo: "03. Integração N8N"
submodulo: ""
tag: "#F374"
message_id: 376
tamanho_mb: 98.02
atualizado: 2026-10-19
---

# #F374 09. Sobre o Formato JSON

- **Curso:** [[cursos/formacao-promova-web/CURSO|Formação - Promova Web (Luiz Eduardo Fonseca)]]
- **Módulo:** `03. Integração N8N`
- **Tamanho do Arquivo Original:** `98.02 MB`
- **Cérebro de Referência:** [[cerebros_referencias/Luiz_Eduardo_Promovaweb/PERFIL_E_FRAMEWORKS|Dossiê Promovaweb]]
- **Voltar ao Índice:** [[cursos/formacao-promova-web/00_INDICE_FORMACAO_PROMOVA_WEB|Índice de Aulas]]

---

## ⏱️ Transcrição Detalhada com Carimbos de Tempo

[00:00 - 00:16] Pessoal, o N8N usa um tipo de dado chamado JSON, JavaScript Object Notation.
[00:17 - 00:25] Muito lá atrás, quem aqui tem a barba branca, vai lembrar do XML, era o que a gente utilizava.
[00:26 - 00:32] Imagina, pessoal, eu acho que o cara que criou o XML, ele deve estar em um lugar muito ruim agora.
[00:35 - 00:42] E se estiver vivo, que seja um cara também que esteja em um lugar muito ruim agora, pessoal, porque aquilo lá não era de Deus, gente.
[00:43 - 00:44] Aquilo lá era tudo, menos uma coisa de Deus.
[00:46 - 00:52] A gente mexia com SOAP, então você manipulava API com SOAP e geralmente returnava para você um XML.
[00:54 - 01:01] Muitos dos programadores que existem hoje, eles lembram dessa época com muito pouco...
[01:01 - 01:02] A gente não gosta dessa época.
[01:03 - 01:11] Até que um belo momento lá, o consórcio criou o W3C, quando a web ficou mais famosa, de ficar mesmo tudo na web.
[01:12 - 01:18] O W3C criou o JSON, que é onde eu manipulo um arquivinho de texto, como é o XML, que é um arquivo de texto também,
[01:18 - 01:20] mas não tinha toda aquela estrutura.
[01:21 - 01:24] Ele era um objeto de JavaScript, intercambiável.
[01:25 - 01:28] Ali, pessoal, mudou muita coisa.
[01:28 - 01:29] Muita coisa.
[01:29 - 01:37] A facilidade de integração, a produtividade das equipes, a quantidade de API que surgiu, não compensava.
[01:37 - 01:41] Pessoal, até então, API era um termo que praticamente não existia.
[01:41 - 01:43] Você tinha uma API ou outra.
[01:43 - 01:44] Não era que nem hoje, era tudo por API.
[01:45 - 01:45] Por quê?
[01:45 - 01:47] Porque era muito difícil de lidar.
[01:47 - 01:48] Hoje não.
[01:48 - 01:51] Hoje é extremamente fácil por causa desse cara aqui, do JSON.
[01:52 - 01:54] Então, o NATN, pessoal, ele trabalha com isso daqui.
[01:54 - 01:57] Se vocês forem rodar um node, qualquer node no seu NATN,
[01:58 - 02:03] Então, você pode vir aqui e apertar esse botãozinho aqui, teste workflow, para ele poder rodar.
[02:04 - 02:06] Vocês vão ver aqui que o NATN tem aqui, tabela.
[02:07 - 02:08] Você pode ver os dados em tabela.
[02:09 - 02:16] Tem um esquema, que é para mostrar para vocês o nome do campo, o dado do campo e o tipo do campo.
[02:16 - 02:17] E tem ele aqui, JSON.
[02:18 - 02:26] Então, isso daqui, pessoal, um dos grandes fatores de poder do NATN, o que o torna poderoso,
[02:26 - 02:31] é ele ter esse, eu poder manipular esse JSON diretamente.
[02:31 - 02:37] Se vocês forem para o Zapper, para o Make, no universo Open Source, existe o Active Pieces,
[02:38 - 02:39] que está muito popular também, tá?
[02:40 - 02:43] Em breve, vou começar a fazer um pouco mais de conteúdo sobre ele,
[02:43 - 02:50] mas vou fazer algumas colocações no futuro também do porquê da não adoção geral dele.
[02:51 - 02:53] Mas o que esses caras têm que eu enxergo de problema?
[02:54 - 02:57] É que eles põem uma camada em cima dos dados.
[02:58 - 02:59] O NATN não, ele é cru.
[03:00 - 03:01] Ele fala assim, ó, tá aqui o JSON.
[03:02 - 03:05] Isso daí, pessoal, você vai direto na fonte.
[03:06 - 03:08] Você não fica lá, você não fica clicando numa telinha,
[03:08 - 03:11] eu não vou clicar aqui e vou escolher o nome.
[03:11 - 03:15] Não, eu vou ter todinho os dados aqui, ó, do jeitinho que ele chegou.
[03:15 - 03:19] Eu vou poder vir aqui e trabalhar ele da melhor maneira.
[03:19 - 03:22] A gente vai ver no próximo módulo que vai ter uma normalização de dados,
[03:22 - 03:24] que é justamente fazer isso.
[03:24 - 03:28] Você pegar as informações e trabalhar muito bem trabalhado ela, tá?
[03:29 - 03:31] Isso daqui, pessoal, é muito poderoso,
[03:31 - 03:35] porque se você ignora isso, você usa muito bem o NATN.
[03:36 - 03:40] Se você é um cara mais criterioso, mais cuidadoso, mais perfeccionista,
[03:40 - 03:42] você usa ele muito melhor, tá?
[03:42 - 03:46] Então, o fato do NATN oferecer pra gente uma camada de acesso ao JSON
[03:46 - 03:50] e não uma camada em cima dele é maravilhoso, pessoal.
[03:50 - 03:53] Eu posso dizer pra vocês com toda certeza
[03:53 - 03:55] que muito do poder do NATN,
[03:55 - 03:58] muito do que muitas empresas optam pelo NATN
[03:58 - 04:03] é só por causa do fato de poder manipular o JSON diretamente.
[04:04 - 04:08] porque você vai receber informação de uma API nesse formato, né?
[04:09 - 04:11] Então, pra você poder processar a informação,
[04:12 - 04:16] pessoal, é muito, muito, muito mais fácil fazer nesse formato.
[04:16 - 04:20] Então, o NATN ter sacado e falar assim, ó,
[04:20 - 04:23] isso aqui é uma coisa que o usuário comum já viu?
[04:23 - 04:24] Não.
[04:24 - 04:26] Mas é algo que o usuário comum,
[04:26 - 04:28] se ele vê uma vez, ele entende.
[04:29 - 04:32] Então, e pro cara que já tá há mais tempo aqui,
[04:33 - 04:36] ele vai poder extrair cada vez mais coisas daqui.
[04:36 - 04:37] Então, isso aí, pessoal,
[04:37 - 04:40] foi uma sacada de mestre do NATN, tá, gente?
[04:40 - 04:43] Um JSON, pessoal, ele é uma...
[04:43 - 04:45] Aqui ele dá um exemplo de sintaxe, né?
[04:45 - 04:49] Então, ele vai ser representado por essas chaves aqui, né?
[04:49 - 04:52] Então, abriu chave, fechou chave,
[04:52 - 04:55] nome do campo, entre aspas,
[04:55 - 04:57] dois pontos, valor do campo,
[04:58 - 05:00] se for texto, entre aspas,
[05:00 - 05:02] se for número, não tem aspas,
[05:02 - 05:06] se for boleano, true ou false, não tem aspas, tá bom?
[05:07 - 05:10] Então, assim, ó, isso aqui é importantíssimo, pessoal, de fazer, tá bom?
[05:11 - 05:13] Aqui ele fala, aqui ele mostra mais algumas coisas, né?
[05:13 - 05:17] Mas qual que é a principal característica do JSON?
[05:18 - 05:19] É que eu posso ter, pessoal,
[05:20 - 05:23] no XML, a gente tinha estruturas.
[05:23 - 05:25] Então, eu tinha que montar, imagina um pedido.
[05:25 - 05:29] Um pedido, pessoal, ele vai ter uma série de informações, tá?
[05:29 - 05:31] Eu vou mostrar pra vocês já um JSON de exemplo aqui,
[05:31 - 05:33] eu vou deixar esse link pra vocês também,
[05:33 - 05:36] pra que vocês vejam um exemplo de um JSON de pedido.
[05:37 - 05:40] Mas o legal aqui, ó, é que eu posso ter um objeto
[05:40 - 05:41] dentro de um objeto.
[05:41 - 05:42] Então, eu tenho um JSON.
[05:43 - 05:45] Pode ver que o address aqui, ó,
[05:45 - 05:47] ele também é um JSON, vamos dizer assim,
[05:47 - 05:48] ele também é um objeto.
[05:49 - 05:49] Tá?
[05:50 - 05:52] Então, isso aqui, num único item,
[05:52 - 05:54] eu posso ter muita informação.
[05:55 - 05:56] Informação estruturada.
[05:57 - 05:58] Essa que é a sacada.
[05:58 - 06:03] O XML, o X dele é de extensible, né?
[06:04 - 06:04] Quer dizer o quê?
[06:04 - 06:07] Quer dizer que ele é estruturado e extensível.
[06:07 - 06:10] O JSON também é estruturado e extensível,
[06:10 - 06:12] mas muito, muito, muito, muito, muito mais simples.
[06:13 - 06:15] Então, a pessoa entende que nome,
[06:16 - 06:17] idade,
[06:18 - 06:19] tá trabalhando sim ou não,
[06:19 - 06:20] endereço.
[06:20 - 06:22] Então, o endereço é um objeto, ó.
[06:22 - 06:25] O endereço vai ter rua, cidade e código.
[06:26 - 06:26] Né?
[06:26 - 06:28] Esse rua, cidade e código
[06:28 - 06:30] é em relação ao endereço.
[06:31 - 06:31] Então, pessoal,
[06:31 - 06:33] com uma simples explicação,
[06:33 - 06:34] a pessoa já pega e fala,
[06:34 - 06:35] ah, entendi, entendi.
[06:35 - 06:36] Então, assim,
[06:36 - 06:38] é muito poderoso trabalhar isso daqui, pessoal.
[06:39 - 06:40] Além do mais,
[06:40 - 06:42] o JSON tem mais tipos de dados
[06:42 - 06:43] do que o XML.
[06:44 - 06:44] Né?
[06:44 - 06:45] Então, aqui, por exemplo,
[06:46 - 06:47] a gente vai ter texto,
[06:48 - 06:49] que é o que a gente chama de string,
[06:50 - 06:51] que no caso aqui, por exemplo,
[06:51 - 06:52] é o nome.
[06:52 - 06:53] Então, se está entre aspas,
[06:54 - 06:55] é um texto, tá bom?
[06:55 - 06:56] Eu vou ter número.
[06:56 - 06:58] Então, pode ver que o age aqui
[06:58 - 06:59] é um número e não tem aspas.
[06:59 - 07:01] E pode até ver que está com uma cor diferente aqui.
[07:01 - 07:04] Geralmente fica com cor diferente mesmo, tá, gente?
[07:04 - 07:06] Então, o age aqui, ó, o 30,
[07:06 - 07:08] ele é um número mesmo, tá?
[07:08 - 07:09] Para o NHN,
[07:10 - 07:11] se ele for texto,
[07:11 - 07:13] eu vou poder aplicar algumas coisas nele.
[07:13 - 07:14] Se ele for número,
[07:14 - 07:16] eu vou poder aplicar outras coisas nele.
[07:17 - 07:18] Se ele for boleano,
[07:18 - 07:20] eu vou poder aplicar outras coisas nele.
[07:20 - 07:21] A gente vai ver isso aí mais para frente
[07:21 - 07:24] no curso de extensões e expressões.
[07:25 - 07:26] Então, o tipo do dado
[07:26 - 07:29] ajuda você a trabalhar melhor com a informação, tá?
[07:30 - 07:31] E, de novo, né?
[07:31 - 07:32] Ele ter escolhido o JSON
[07:32 - 07:34] e eu poder manipular diretamente o JSON.
[07:35 - 07:36] Pessoal, ficou perfeito.
[07:36 - 07:38] Eu posso ter boleanos, né?
[07:38 - 07:39] Verdadeiro ou falso.
[07:40 - 07:41] Eu posso ter um array,
[07:41 - 07:42] que é uma lista, né?
[07:42 - 07:43] Então, aqui, por exemplo,
[07:43 - 07:44] o skills aqui, ó.
[07:45 - 07:47] O skills aqui é um array
[07:47 - 07:49] com JavaScript, Python, HTML e CSS.
[07:50 - 07:50] Então, assim,
[07:51 - 07:53] é uma lista de itens
[07:53 - 07:54] que eu posso ter dentro do meu objeto.
[07:55 - 07:56] Eu posso ter outros objetos,
[07:57 - 07:58] que é o caso do address aqui, por exemplo.
[07:59 - 08:01] E eu posso ter valores nulos, né?
[08:01 - 08:02] Então, o email está como nulo.
[08:03 - 08:04] Ou seja, esse campo existe,
[08:05 - 08:06] mas não tem valor.
[08:06 - 08:07] Tudo isso, pessoal,
[08:07 - 08:10] eu vou poder processar a informação
[08:10 - 08:12] dentro do NATN, tá?
[08:12 - 08:13] Eu vou poder fazer verificação,
[08:13 - 08:14] fazer um if,
[08:14 - 08:15] fazer um switch.
[08:15 - 08:16] Eu vou poder trabalhar melhor
[08:16 - 08:17] com os meus dados.
[08:18 - 08:20] Se o NATN fosse na vibe dos outros,
[08:20 - 08:21] na vibe do make,
[08:21 - 08:24] na vibe ali do Zapier,
[08:24 - 08:28] eu só ia ter o que eles implementassem.
[08:28 - 08:29] Ou seja,
[08:29 - 08:30] todo recurso que tivesse,
[08:31 - 08:32] eu ia depender do programador
[08:32 - 08:33] dos caras lá criar para mim.
[08:34 - 08:35] Como o NATN,
[08:35 - 08:35] ele falou assim,
[08:35 - 08:36] não,
[08:36 - 08:38] eu vou te dar o JSON, cara.
[08:39 - 08:40] Então, eu tenho tudo
[08:40 - 08:41] que nativamente
[08:41 - 08:44] o JavaScript já me fornece,
[08:44 - 08:46] que é o que o NATN oferece para mim,
[08:46 - 08:47] que ele é todo feito em Node.
[08:48 - 08:48] Então, pessoal,
[08:49 - 08:50] o NATN não precisou desenvolver
[08:50 - 08:51] muitas coisas.
[08:52 - 08:52] O próprio JavaScript
[08:52 - 08:54] já tem coisas para caramba
[08:54 - 08:54] para poder utilizar.
[08:55 - 08:56] E a gente vai ver depois
[08:56 - 08:57] no curso de extensões e expressões
[08:57 - 08:59] que nas extensões,
[08:59 - 09:00] o NATN foi lá
[09:00 - 09:01] e criou mais coisas indo por cima.
[09:02 - 09:03] Então, isso daqui, pessoal,
[09:03 - 09:04] o que para muita gente
[09:04 - 09:04] fala assim,
[09:04 - 09:06] Luiz, não é meio feio?
[09:06 - 09:07] Concordo, pessoal.
[09:07 - 09:08] Não vou dizer para vocês
[09:08 - 09:09] que é bonito, não.
[09:09 - 09:10] Mas assim,
[09:10 - 09:11] é meio feio,
[09:11 - 09:12] mas funciona.
[09:13 - 09:13] E isso daqui
[09:13 - 09:15] é poderosíssimo, tá, gente?
[09:15 - 09:16] Então,
[09:16 - 09:18] aprender um pouquinho de JSON,
[09:18 - 09:19] eu vou deixar para vocês
[09:19 - 09:20] esse link nessa página aqui.
[09:20 - 09:21] Traduz para o português,
[09:21 - 09:22] dá uma lida,
[09:22 - 09:23] uma página bem simples, tá?
[09:23 - 09:25] Mas o fato de vocês lidarem
[09:25 - 09:26] com o JSON,
[09:27 - 09:28] vocês podem ter certeza, pessoal,
[09:28 - 09:30] é um grande atrativo para o NATN,
[09:30 - 09:31] é um grande motivo
[09:31 - 09:33] de muita empresa escolher o NATN
[09:33 - 09:35] e para vocês vai ser maravilhoso
[09:35 - 09:36] porque dá muito mais poder
[09:36 - 09:38] de uso para vocês, tá?
[09:38 - 09:40] Aqui eu tenho um exemplo.
[09:40 - 09:41] Deixa eu abrir para vocês
[09:41 - 09:42] verem aqui esse exemplo.
[09:43 - 09:44] Eita, nós.
[09:45 - 09:46] Deixa eu pegar aqui um exemplo
[09:46 - 09:48] para vocês verem.
[09:50 - 09:51] Aqui, ó.
[09:52 - 09:53] Esse exemplo aqui, pessoal,
[09:54 - 09:55] ele é um pedido
[09:55 - 09:57] da loja Trey, tá?
[09:57 - 09:58] Então, quando você
[09:58 - 09:59] faz um pedido
[09:59 - 10:01] na loja Trey,
[10:01 - 10:02] ele vai mandar um webhook.
[10:02 - 10:03] Eu fui lá e peguei
[10:03 - 10:04] esse webhook aí
[10:04 - 10:06] para mostrar para vocês, tá?
[10:06 - 10:07] Então, assim,
[10:09 - 10:10] olha a quantidade
[10:10 - 10:11] de informação
[10:11 - 10:13] que ele pode me dar
[10:13 - 10:14] e só de olhar
[10:14 - 10:16] o nome das coisas
[10:16 - 10:17] eu já consigo entender.
[10:17 - 10:18] Então, por exemplo,
[10:18 - 10:19] é um pedido, certo?
[10:19 - 10:21] Então, observações.
[10:21 - 10:22] Observações.
[10:22 - 10:22] O pedido.
[10:23 - 10:23] Tá.
[10:23 - 10:24] Data.
[10:24 - 10:25] Tá aqui a data.
[10:26 - 10:26] Número.
[10:26 - 10:27] O número do pedido.
[10:27 - 10:28] Tá aqui o número do pedido.
[10:29 - 10:31] É muito mais fácil, pessoal,
[10:31 - 10:33] o humano ler esse arquivo
[10:33 - 10:34] aqui e entender ele
[10:34 - 10:36] do que um XML.
[10:36 - 10:38] Um XML é loucura de fazer.
[10:38 - 10:39] Eu nem tenho aqui um exemplo
[10:39 - 10:40] porque eu realmente
[10:40 - 10:41] tenho um trauma do XML.
[10:41 - 10:42] mas, assim,
[10:42 - 10:43] o fato aqui, por exemplo,
[10:43 - 10:44] eu tenho aqui,
[10:44 - 10:45] no meu pedido,
[10:46 - 10:47] eu não tenho um cliente
[10:47 - 10:48] que é o dono do pedido.
[10:49 - 10:50] Tá aqui o objeto cliente.
[10:50 - 10:52] Só que pode ver, pessoal,
[10:52 - 10:53] o que vocês têm que entender
[10:53 - 10:54] em relação aqui
[10:54 - 10:55] a isso daqui.
[10:55 - 10:56] A gente vai ver um pouco mais
[10:56 - 10:56] sobre a normalização
[10:56 - 10:57] mais para frente,
[10:57 - 10:58] mas só para vocês
[10:58 - 10:59] entenderem um pouco.
[11:00 - 11:00] O ID,
[11:02 - 11:04] ele é o ID do cliente.
[11:04 - 11:06] Por isso que ele está
[11:06 - 11:08] dentro do objeto cliente.
[11:08 - 11:09] Esse ID pertence
[11:09 - 11:10] a esse cara aqui.
[11:10 - 11:11] Se esse ID
[11:11 - 11:13] estivesse fora,
[11:13 - 11:15] ele pertenceria
[11:15 - 11:15] ao pedido.
[11:16 - 11:16] Então,
[11:16 - 11:17] isso aqui é interessante.
[11:17 - 11:19] Eu posso ter campos
[11:19 - 11:20] dentro de campos
[11:20 - 11:21] para poder organizar
[11:21 - 11:22] melhor a minha informação.
[11:23 - 11:23] Então,
[11:23 - 11:24] eu tenho um número
[11:24 - 11:25] aqui em cima.
[11:25 - 11:26] Número do quê?
[11:26 - 11:27] Número do pedido.
[11:27 - 11:28] A gente chama de raiz.
[11:29 - 11:29] Esse número
[11:29 - 11:30] corresponde
[11:30 - 11:31] ao pedido da Trey.
[11:32 - 11:33] Esse número aqui,
[11:33 - 11:35] ele responde
[11:35 - 11:36] ao cliente
[11:36 - 11:36] porque ele está
[11:36 - 11:38] dentro do objeto cliente.
[11:38 - 11:39] Ele não está na raiz
[11:39 - 11:40] aqui que é o pedido.
[11:40 - 11:40] Ele está dentro
[11:40 - 11:42] da propriedade cliente.
[11:42 - 11:42] Então,
[11:42 - 11:43] com o tempo,
[11:43 - 11:44] vocês vão se acostumando
[11:44 - 11:45] a trabalhar com isso daqui
[11:45 - 11:46] e vocês vão ver
[11:46 - 11:47] o poder
[11:47 - 11:48] que isso aqui traz
[11:48 - 11:48] para vocês.
[11:49 - 11:50] Aqui, por exemplo,
[11:50 - 11:51] eu tenho aqui
[11:51 - 11:52] os itens do pedido.
[11:53 - 11:53] Então,
[11:53 - 11:53] tem um item aqui.
[11:54 - 11:54] Itens.
[11:54 - 11:55] Item.
[11:55 - 11:56] Item é o quê?
[11:56 - 11:57] É um item
[11:57 - 11:58] dos itens do pedido.
[11:59 - 12:00] E dentro de item,
[12:00 - 12:01] eu vou ter código,
[12:01 - 12:01] descrição,
[12:01 - 12:02] distribuição,
[12:02 - 12:02] quantidade,
[12:03 - 12:03] valor.
[12:04 - 12:04] Então,
[12:04 - 12:06] está muito mais organizada
[12:06 - 12:06] que a informação
[12:06 - 12:07] para mim,
[12:07 - 12:07] pessoal.
[12:08 - 12:08] Isso daqui,
[12:08 - 12:09] pessoal,
[12:09 - 12:10] ele é um padrão.
[12:11 - 12:11] Significa o quê?
[12:12 - 12:13] Significa que através de...
[12:13 - 12:14] Sempre a Trey
[12:14 - 12:14] vai me mandar
[12:14 - 12:15] dessa maneira.
[12:15 - 12:16] Sempre.
[12:16 - 12:17] Cada loja aí
[12:17 - 12:19] vai ter a sua estrutura.
[12:20 - 12:21] Mas no caso aqui,
[12:21 - 12:21] geralmente,
[12:22 - 12:22] uma loja,
[12:22 - 12:23] ela vai te dar
[12:23 - 12:24] esse modelo aqui
[12:24 - 12:25] e você vai falar assim,
[12:25 - 12:25] beleza.
[12:25 - 12:26] Isso daqui
[12:26 - 12:27] vai ser o que eu vou
[12:27 - 12:28] utilizar
[12:28 - 12:29] para o resto
[12:29 - 12:30] da vida
[12:30 - 12:31] aqui em relação
[12:31 - 12:31] a Trey,
[12:32 - 12:32] tá, gente?
[12:32 - 12:33] E de novo,
[12:33 - 12:34] fica fácil
[12:34 - 12:35] para um ser humano
[12:35 - 12:36] vir aqui e olhar
[12:36 - 12:38] e vai ficar muito fácil
[12:38 - 12:39] para que vocês
[12:39 - 12:41] possam processar
[12:41 - 12:41] isso no NeneChene.
[12:42 - 12:42] Então,
[12:42 - 12:43] ele é um sistema
[12:43 - 12:44] todo baseado
[12:44 - 12:44] em JSON.
[12:45 - 12:45] É interessante
[12:45 - 12:46] que vocês aprendam
[12:46 - 12:47] um pouco de JSON.
[12:47 - 12:48] Luiz,
[12:48 - 12:49] se eu tiver dúvida,
[12:49 - 12:50] vai no Discord
[12:50 - 12:51] e pergunte
[12:51 - 12:52] no Discord
[12:52 - 12:53] que a gente ajuda você.
[12:53 - 12:55] Mas é muito intuitivo,
[12:55 - 12:56] é muito fácil.
[12:56 - 12:57] Além do mais,
[12:57 - 12:57] pessoal,
[12:57 - 12:58] é muito leve
[12:58 - 12:59] trabalhar com isso daqui.
[12:59 - 13:00] Para o JavaScript
[13:00 - 13:02] poder processar
[13:02 - 13:02] isso daqui
[13:02 - 13:03] é muito rápido.
[13:03 - 13:04] Um XML
[13:04 - 13:05] tem que ter
[13:05 - 13:05] um motor
[13:05 - 13:07] de renderização ali,
[13:07 - 13:07] tem que ter um motor
[13:07 - 13:08] que vai analisar
[13:08 - 13:09] a estrutura dele,
[13:09 - 13:09] vai fazer um parte,
[13:09 - 13:10] vai fazer um monte de coisas nele
[13:10 - 13:12] que vai automaticamente
[13:12 - 13:13] transformar ele
[13:13 - 13:13] em algo um pouco
[13:13 - 13:14] mais lento,
[13:15 - 13:15] além de ser um pouco
[13:15 - 13:16] mais pesado,
[13:16 - 13:17] vai usar mais memória,
[13:17 - 13:17] mais CPU.
[13:18 - 13:18] Então,
[13:19 - 13:19] muito,
[13:19 - 13:20] muito legal
[13:20 - 13:21] o NeneChene
[13:21 - 13:22] ter essa,
[13:22 - 13:25] tomar essa decisão
[13:25 - 13:25] de design,
[13:26 - 13:26] de falar assim,
[13:26 - 13:26] não,
[13:26 - 13:27] eu vou trabalhar
[13:27 - 13:27] com o JSON,
[13:28 - 13:28] eu vou oferecer
[13:28 - 13:29] o JSON
[13:29 - 13:30] para os meus usuários
[13:30 - 13:31] aqui,
[13:31 - 13:32] para que os meus usuários
[13:32 - 13:33] tenham mais poder
[13:33 - 13:34] para poder operar
[13:34 - 13:35] a ferramenta.
[13:35 - 13:36] Isso aqui é ponto
[13:36 - 13:37] muito positivo
[13:37 - 13:38] para eles.
[13:39 - 13:39] Pessoal,
[13:39 - 13:40] tranquilo.

---

## 📄 Transcrição Integral Contínua

Pessoal, o N8N usa um tipo de dado chamado JSON, JavaScript Object Notation.
Muito lá atrás, quem aqui tem a barba branca, vai lembrar do XML, era o que a gente utilizava.
Imagina, pessoal, eu acho que o cara que criou o XML, ele deve estar em um lugar muito ruim agora.
E se estiver vivo, que seja um cara também que esteja em um lugar muito ruim agora, pessoal, porque aquilo lá não era de Deus, gente.
Aquilo lá era tudo, menos uma coisa de Deus.
A gente mexia com SOAP, então você manipulava API com SOAP e geralmente returnava para você um XML.
Muitos dos programadores que existem hoje, eles lembram dessa época com muito pouco...
A gente não gosta dessa época.
Até que um belo momento lá, o consórcio criou o W3C, quando a web ficou mais famosa, de ficar mesmo tudo na web.
O W3C criou o JSON, que é onde eu manipulo um arquivinho de texto, como é o XML, que é um arquivo de texto também,
mas não tinha toda aquela estrutura.
Ele era um objeto de JavaScript, intercambiável.
Ali, pessoal, mudou muita coisa.
Muita coisa.
A facilidade de integração, a produtividade das equipes, a quantidade de API que surgiu, não compensava.
Pessoal, até então, API era um termo que praticamente não existia.
Você tinha uma API ou outra.
Não era que nem hoje, era tudo por API.
Por quê?
Porque era muito difícil de lidar.
Hoje não.
Hoje é extremamente fácil por causa desse cara aqui, do JSON.
Então, o NATN, pessoal, ele trabalha com isso daqui.
Se vocês forem rodar um node, qualquer node no seu NATN,
Então, você pode vir aqui e apertar esse botãozinho aqui, teste workflow, para ele poder rodar.
Vocês vão ver aqui que o NATN tem aqui, tabela.
Você pode ver os dados em tabela.
Tem um esquema, que é para mostrar para vocês o nome do campo, o dado do campo e o tipo do campo.
E tem ele aqui, JSON.
Então, isso daqui, pessoal, um dos grandes fatores de poder do NATN, o que o torna poderoso,
é ele ter esse, eu poder manipular esse JSON diretamente.
Se vocês forem para o Zapper, para o Make, no universo Open Source, existe o Active Pieces,
que está muito popular também, tá?
Em breve, vou começar a fazer um pouco mais de conteúdo sobre ele,
mas vou fazer algumas colocações no futuro também do porquê da não adoção geral dele.
Mas o que esses caras têm que eu enxergo de problema?
É que eles põem uma camada em cima dos dados.
O NATN não, ele é cru.
Ele fala assim, ó, tá aqui o JSON.
Isso daí, pessoal, você vai direto na fonte.
Você não fica lá, você não fica clicando numa telinha,
eu não vou clicar aqui e vou escolher o nome.
Não, eu vou ter todinho os dados aqui, ó, do jeitinho que ele chegou.
Eu vou poder vir aqui e trabalhar ele da melhor maneira.
A gente vai ver no próximo módulo que vai ter uma normalização de dados,
que é justamente fazer isso.
Você pegar as informações e trabalhar muito bem trabalhado ela, tá?
Isso daqui, pessoal, é muito poderoso,
porque se você ignora isso, você usa muito bem o NATN.
Se você é um cara mais criterioso, mais cuidadoso, mais perfeccionista,
você usa ele muito melhor, tá?
Então, o fato do NATN oferecer pra gente uma camada de acesso ao JSON
e não uma camada em cima dele é maravilhoso, pessoal.
Eu posso dizer pra vocês com toda certeza
que muito do poder do NATN,
muito do que muitas empresas optam pelo NATN
é só por causa do fato de poder manipular o JSON diretamente.
porque você vai receber informação de uma API nesse formato, né?
Então, pra você poder processar a informação,
pessoal, é muito, muito, muito mais fácil fazer nesse formato.
Então, o NATN ter sacado e falar assim, ó,
isso aqui é uma coisa que o usuário comum já viu?
Não.
Mas é algo que o usuário comum,
se ele vê uma vez, ele entende.
Então, e pro cara que já tá há mais tempo aqui,
ele vai poder extrair cada vez mais coisas daqui.
Então, isso aí, pessoal,
foi uma sacada de mestre do NATN, tá, gente?
Um JSON, pessoal, ele é uma...
Aqui ele dá um exemplo de sintaxe, né?
Então, ele vai ser representado por essas chaves aqui, né?
Então, abriu chave, fechou chave,
nome do campo, entre aspas,
dois pontos, valor do campo,
se for texto, entre aspas,
se for número, não tem aspas,
se for boleano, true ou false, não tem aspas, tá bom?
Então, assim, ó, isso aqui é importantíssimo, pessoal, de fazer, tá bom?
Aqui ele fala, aqui ele mostra mais algumas coisas, né?
Mas qual que é a principal característica do JSON?
É que eu posso ter, pessoal,
no XML, a gente tinha estruturas.
Então, eu tinha que montar, imagina um pedido.
Um pedido, pessoal, ele vai ter uma série de informações, tá?
Eu vou mostrar pra vocês já um JSON de exemplo aqui,
eu vou deixar esse link pra vocês também,
pra que vocês vejam um exemplo de um JSON de pedido.
Mas o legal aqui, ó, é que eu posso ter um objeto
dentro de um objeto.
Então, eu tenho um JSON.
Pode ver que o address aqui, ó,
ele também é um JSON, vamos dizer assim,
ele também é um objeto.
Tá?
Então, isso aqui, num único item,
eu posso ter muita informação.
Informação estruturada.
Essa que é a sacada.
O XML, o X dele é de extensible, né?
Quer dizer o quê?
Quer dizer que ele é estruturado e extensível.
O JSON também é estruturado e extensível,
mas muito, muito, muito, muito, muito mais simples.
Então, a pessoa entende que nome,
idade,
tá trabalhando sim ou não,
endereço.
Então, o endereço é um objeto, ó.
O endereço vai ter rua, cidade e código.
Né?
Esse rua, cidade e código
é em relação ao endereço.
Então, pessoal,
com uma simples explicação,
a pessoa já pega e fala,
ah, entendi, entendi.
Então, assim,
é muito poderoso trabalhar isso daqui, pessoal.
Além do mais,
o JSON tem mais tipos de dados
do que o XML.
Né?
Então, aqui, por exemplo,
a gente vai ter texto,
que é o que a gente chama de string,
que no caso aqui, por exemplo,
é o nome.
Então, se está entre aspas,
é um texto, tá bom?
Eu vou ter número.
Então, pode ver que o age aqui
é um número e não tem aspas.
E pode até ver que está com uma cor diferente aqui.
Geralmente fica com cor diferente mesmo, tá, gente?
Então, o age aqui, ó, o 30,
ele é um número mesmo, tá?
Para o NHN,
se ele for texto,
eu vou poder aplicar algumas coisas nele.
Se ele for número,
eu vou poder aplicar outras coisas nele.
Se ele for boleano,
eu vou poder aplicar outras coisas nele.
A gente vai ver isso aí mais para frente
no curso de extensões e expressões.
Então, o tipo do dado
ajuda você a trabalhar melhor com a informação, tá?
E, de novo, né?
Ele ter escolhido o JSON
e eu poder manipular diretamente o JSON.
Pessoal, ficou perfeito.
Eu posso ter boleanos, né?
Verdadeiro ou falso.
Eu posso ter um array,
que é uma lista, né?
Então, aqui, por exemplo,
o skills aqui, ó.
O skills aqui é um array
com JavaScript, Python, HTML e CSS.
Então, assim,
é uma lista de itens
que eu posso ter dentro do meu objeto.
Eu posso ter outros objetos,
que é o caso do address aqui, por exemplo.
E eu posso ter valores nulos, né?
Então, o email está como nulo.
Ou seja, esse campo existe,
mas não tem valor.
Tudo isso, pessoal,
eu vou poder processar a informação
dentro do NATN, tá?
Eu vou poder fazer verificação,
fazer um if,
fazer um switch.
Eu vou poder trabalhar melhor
com os meus dados.
Se o NATN fosse na vibe dos outros,
na vibe do make,
na vibe ali do Zapier,
eu só ia ter o que eles implementassem.
Ou seja,
todo recurso que tivesse,
eu ia depender do programador
dos caras lá criar para mim.
Como o NATN,
ele falou assim,
não,
eu vou te dar o JSON, cara.
Então, eu tenho tudo
que nativamente
o JavaScript já me fornece,
que é o que o NATN oferece para mim,
que ele é todo feito em Node.
Então, pessoal,
o NATN não precisou desenvolver
muitas coisas.
O próprio JavaScript
já tem coisas para caramba
para poder utilizar.
E a gente vai ver depois
no curso de extensões e expressões
que nas extensões,
o NATN foi lá
e criou mais coisas indo por cima.
Então, isso daqui, pessoal,
o que para muita gente
fala assim,
Luiz, não é meio feio?
Concordo, pessoal.
Não vou dizer para vocês
que é bonito, não.
Mas assim,
é meio feio,
mas funciona.
E isso daqui
é poderosíssimo, tá, gente?
Então,
aprender um pouquinho de JSON,
eu vou deixar para vocês
esse link nessa página aqui.
Traduz para o português,
dá uma lida,
uma página bem simples, tá?
Mas o fato de vocês lidarem
com o JSON,
vocês podem ter certeza, pessoal,
é um grande atrativo para o NATN,
é um grande motivo
de muita empresa escolher o NATN
e para vocês vai ser maravilhoso
porque dá muito mais poder
de uso para vocês, tá?
Aqui eu tenho um exemplo.
Deixa eu abrir para vocês
verem aqui esse exemplo.
Eita, nós.
Deixa eu pegar aqui um exemplo
para vocês verem.
Aqui, ó.
Esse exemplo aqui, pessoal,
ele é um pedido
da loja Trey, tá?
Então, quando você
faz um pedido
na loja Trey,
ele vai mandar um webhook.
Eu fui lá e peguei
esse webhook aí
para mostrar para vocês, tá?
Então, assim,
olha a quantidade
de informação
que ele pode me dar
e só de olhar
o nome das coisas
eu já consigo entender.
Então, por exemplo,
é um pedido, certo?
Então, observações.
Observações.
O pedido.
Tá.
Data.
Tá aqui a data.
Número.
O número do pedido.
Tá aqui o número do pedido.
É muito mais fácil, pessoal,
o humano ler esse arquivo
aqui e entender ele
do que um XML.
Um XML é loucura de fazer.
Eu nem tenho aqui um exemplo
porque eu realmente
tenho um trauma do XML.
mas, assim,
o fato aqui, por exemplo,
eu tenho aqui,
no meu pedido,
eu não tenho um cliente
que é o dono do pedido.
Tá aqui o objeto cliente.
Só que pode ver, pessoal,
o que vocês têm que entender
em relação aqui
a isso daqui.
A gente vai ver um pouco mais
sobre a normalização
mais para frente,
mas só para vocês
entenderem um pouco.
O ID,
ele é o ID do cliente.
Por isso que ele está
dentro do objeto cliente.
Esse ID pertence
a esse cara aqui.
Se esse ID
estivesse fora,
ele pertenceria
ao pedido.
Então,
isso aqui é interessante.
Eu posso ter campos
dentro de campos
para poder organizar
melhor a minha informação.
Então,
eu tenho um número
aqui em cima.
Número do quê?
Número do pedido.
A gente chama de raiz.
Esse número
corresponde
ao pedido da Trey.
Esse número aqui,
ele responde
ao cliente
porque ele está
dentro do objeto cliente.
Ele não está na raiz
aqui que é o pedido.
Ele está dentro
da propriedade cliente.
Então,
com o tempo,
vocês vão se acostumando
a trabalhar com isso daqui
e vocês vão ver
o poder
que isso aqui traz
para vocês.
Aqui, por exemplo,
eu tenho aqui
os itens do pedido.
Então,
tem um item aqui.
Itens.
Item.
Item é o quê?
É um item
dos itens do pedido.
E dentro de item,
eu vou ter código,
descrição,
distribuição,
quantidade,
valor.
Então,
está muito mais organizada
que a informação
para mim,
pessoal.
Isso daqui,
pessoal,
ele é um padrão.
Significa o quê?
Significa que através de...
Sempre a Trey
vai me mandar
dessa maneira.
Sempre.
Cada loja aí
vai ter a sua estrutura.
Mas no caso aqui,
geralmente,
uma loja,
ela vai te dar
esse modelo aqui
e você vai falar assim,
beleza.
Isso daqui
vai ser o que eu vou
utilizar
para o resto
da vida
aqui em relação
a Trey,
tá, gente?
E de novo,
fica fácil
para um ser humano
vir aqui e olhar
e vai ficar muito fácil
para que vocês
possam processar
isso no NeneChene.
Então,
ele é um sistema
todo baseado
em JSON.
É interessante
que vocês aprendam
um pouco de JSON.
Luiz,
se eu tiver dúvida,
vai no Discord
e pergunte
no Discord
que a gente ajuda você.
Mas é muito intuitivo,
é muito fácil.
Além do mais,
pessoal,
é muito leve
trabalhar com isso daqui.
Para o JavaScript
poder processar
isso daqui
é muito rápido.
Um XML
tem que ter
um motor
de renderização ali,
tem que ter um motor
que vai analisar
a estrutura dele,
vai fazer um parte,
vai fazer um monte de coisas nele
que vai automaticamente
transformar ele
em algo um pouco
mais lento,
além de ser um pouco
mais pesado,
vai usar mais memória,
mais CPU.
Então,
muito,
muito legal
o NeneChene
ter essa,
tomar essa decisão
de design,
de falar assim,
não,
eu vou trabalhar
com o JSON,
eu vou oferecer
o JSON
para os meus usuários
aqui,
para que os meus usuários
tenham mais poder
para poder operar
a ferramenta.
Isso aqui é ponto
muito positivo
para eles.
Pessoal,
tranquilo.
