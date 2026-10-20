---
tipo: transcricao-aula
curso: Formação - Promova Web
especialista: Luiz Eduardo Oliveira Fonseca (Promovaweb)
modulo: "03. Integração N8N"
submodulo: ""
tag: "#F376"
message_id: 378
tamanho_mb: 86.3
atualizado: 2026-10-19
---

# #F376 11. Mapeamento de Nodes do N8N

- **Curso:** [[cursos/formacao-promova-web/CURSO|Formação - Promova Web (Luiz Eduardo Fonseca)]]
- **Módulo:** `03. Integração N8N`
- **Tamanho do Arquivo Original:** `86.3 MB`
- **Cérebro de Referência:** [[cerebros_referencias/Luiz_Eduardo_Promovaweb/PERFIL_E_FRAMEWORKS|Dossiê Promovaweb]]
- **Voltar ao Índice:** [[cursos/formacao-promova-web/00_INDICE_FORMACAO_PROMOVA_WEB|Índice de Aulas]]

---

## ⏱️ Transcrição Detalhada com Carimbos de Tempo

[00:00 - 00:21] Pessoal, nessa aula aqui, eu queria que vocês fizessem com bastante atenção, porque é um assunto importante, também gera bastante dúvida, então acho que é bom ter esse material aqui, para que de uma vez por todas, isso aqui fique explicado, que é a conexão com os nodes.
[00:21 - 00:39] Então eu vou rodar aqui, esse meu workflow super simples, então eu tenho aqui um node, Customer Data Story, esse node aqui pessoal, é um node do próprio N8N, para quem quer ensinar o N8N, então ele oferece para mim aqui algumas informações fictícias, só para ter aqui no componente, tá bom?
[00:39 - 00:48] Então é um node, ele não serve para nada, só serve para a gente poder explicar o uso do N8N mesmo, tá bom? Mas vai ser, é importante a gente ter isso daqui, tá?
[00:49 - 01:03] Então olha só pessoal, quando você conecta o N8N, ele é baseado em nodes, que são esses quadradinhos aqui, então você pode vir aqui nesse mais e adicionar um outro node aqui no seu workflow.
[01:03 - 01:29] Então olha que legal, esse cara aqui, eu rodei já meu workflow, ele ficou verdinho, então o que saiu desse cara, entrou nesse cara aqui, um item, então não saiu nada daqui na verdade, ele fala um item, porque ele inicia vazio, então esse item vazio entrou nesse node, pode ver aqui, um item, e esse node processou alguma coisa para mim,
[01:29 - 01:37] buscou informação em API, por exemplo, salvou o item do banco de dados, buscou o item do banco de dados, enfim, ele fez alguma coisa.
[01:37 - 01:54] E agora vai sair informação dele, que é através desse output aqui, então pode ver que o output desse cara virou um input desse cara, o output desse cara virou um input desse cara.
[01:54 - 02:04] Então se eu rodar de novo aqui no workflow, esse cara tem um item, que foi o que entrou aqui, ele processou e agora eu tenho cinco itens saindo dele e entrando aqui.
[02:04 - 02:07] Isso aqui é muito, muito importante vocês entenderem.
[02:07 - 02:10] Então pode ver que aqui em cima ele mostra cinco itens, está vendo?
[02:11 - 02:19] Ele mostra para mim aqui, através de esquema, através de tabela ou através de JSON, quais são esses itens.
[02:19 - 02:27] No caso aqui, pessoal, do input, no caso eu tenho cinco itens aqui no meu input.
[02:28 - 02:31] Se eu venho aqui no JSON, você pode ver que aqui pelo JSON eu posso ver todos.
[02:32 - 02:36] Pelo tabela eu posso ver todos, pelo esquema eu só vou ver um.
[02:37 - 02:42] Então, geralmente é o primeiro que vai ser mostrado aqui nesse esquema, tá bom?
[02:43 - 02:51] E aqui, pessoal, é o seguinte, eu quando conecto um node no outro, eu vou poder nesse meu edit fields aqui, por exemplo,
[02:52 - 02:57] eu vou poder utilizar os dados que estão nesse node aqui ou nesse node aqui.
[02:58 - 03:04] Por isso, pessoal, que é importantíssimo que você nomeie muito bem os seus nodes.
[03:05 - 03:14] Então, por exemplo, esse meu node inicial aqui, eu vou chamar ele, eu vou clicar aqui nele, eu vou chamar ele de início.
[03:16 - 03:21] Pessoal, eu não gosto de colocar acento no nome do node, eu não gosto de colocar espaço no nome do node,
[03:21 - 03:23] mas é gringo de programação, tá?
[03:23 - 03:30] E eu gosto de nomear os meus itens usando aqui o camel case, que é a primeira letra, ela é maiúscula, tá?
[03:30 - 03:32] Então, é uma opção também de você utilizar, né?
[03:33 - 03:41] Então, eu posso vir aqui, ó, o meu customer data store, eu vou chamar de clientes.
[03:44 - 03:52] E o meu edit fields aqui eu vou chamar de normalização.
[03:52 - 03:59] Então, o que eu estou fazendo aqui, pessoal?
[03:59 - 04:00] Estou rodando de novo ele aqui, né?
[04:01 - 04:05] Então, agora eu tenho o node início, o node clientes e o node normalização.
[04:05 - 04:07] Por que é importante vocês fazerem isso?
[04:07 - 04:13] Na hora que vocês forem referenciar os nodes para trás, vai ficar muito mais fácil você poder identificar.
[04:14 - 04:18] O NHN, pessoal, conforme você vai adicionando, vamos supor, eu coloquei ali o edit fields 1.
[04:18 - 04:20] Se você colocar outro, vai ser o edit fields 2.
[04:21 - 04:23] Você tem 10 edit fields no seu workflow.
[04:24 - 04:26] Qual que você sabe que é o edit field que você quer?
[04:26 - 04:30] Sendo que o nome deles é 1, 2, 3, 4, 5, 6, 7, 8, 9, 10.
[04:30 - 04:31] Fica difícil, pessoal.
[04:31 - 04:37] Então, um segundinho a mais que você pega no seu workflow para nomear bem o seu node,
[04:38 - 04:40] ajuda a sua produtividade e ajuda a eliminar erro.
[04:41 - 04:47] Pessoal, eu já peguei consultoria, que a consultoria acabou em 3 minutos porque o cara estava referenciando o node errado.
[04:48 - 04:52] Para mim está ótimo, ele pagou a consultoria para mim, azar dele, que estava sem atenção.
[04:52 - 04:56] Eu vou dizer para vocês, pessoal, cada um aí tem uma maneira de trabalhar.
[04:56 - 04:57] Eu gosto muito de música.
[04:57 - 04:59] Adoro música.
[04:59 - 05:02] Então, eu ponho aqui um fonão que eu tenho, que me isola totalmente.
[05:03 - 05:04] Eu já estou no lugar isolado.
[05:05 - 05:08] Eu ponho um fone que me isola do lugar isolado que eu estou.
[05:08 - 05:10] E eu ponho a musiquinha para ouvir.
[05:10 - 05:11] É algo que eu estou desligado.
[05:11 - 05:12] Eu estou desligado do mundo.
[05:13 - 05:15] Eu estou aqui, focado no meu workflow.
[05:16 - 05:16] Eu trabalho assim.
[05:16 - 05:19] Não sei como é que você que está me assistindo e trabalha.
[05:19 - 05:22] Mas eu vou dizer para vocês, pessoal, o NAHN não é difícil.
[05:23 - 05:24] O problema dele é a atenção.
[05:25 - 05:30] É você ter um fundamento de como que ele funciona e você ter a atenção na hora de utilizar ele.
[05:31 - 05:35] E isso daqui, pessoal, dá uma preguicinha de não fazer, mas faz.
[05:36 - 05:38] Porque eu vou vir agora aqui na minha normalização.
[05:39 - 05:42] A gente vai explicar mais esse processo mais para frente para vocês.
[05:42 - 05:43] Mas eu vou fazer só um exemplo aqui.
[05:44 - 05:46] Eu posso vir aqui e criar mais campos.
[05:46 - 05:48] Então, eu vou vir aqui e vou adicionar um campo aqui.
[05:48 - 05:50] Eu vou trazer o meu ID para cá.
[05:50 - 05:52] Então, eu vou arrastar o ID para o nome.
[05:52 - 05:53] O nome vai virar ID.
[05:54 - 05:56] Eu vou arrastar o ID para o valor.
[05:57 - 05:59] Ele vai colocar uma expressão aqui para mim.
[05:59 - 05:59] Está bom?
[06:00 - 06:02] Então, olha como é que o NAHN funciona, pessoal.
[06:02 - 06:03] Lembra do JSON?
[06:03 - 06:04] Lembra do JavaScript?
[06:05 - 06:05] Olha só.
[06:07 - 06:13] Aqui nesse componente set, eu estou referenciando imediatamente esse cara aqui.
[06:13 - 06:20] Então, esse nome JSON, ele se aplica para o node que é o input dele, que é o clientes.
[06:21 - 06:25] Então, o JSON do clientes é o início.
[06:26 - 06:33] Então, sempre o node que está atrás, você pode se referenciar diretamente a ele usando a palavrinha JSON.
[06:34 - 06:37] Então, é muito, muito importante que vocês entendam isso.
[06:38 - 06:43] Então, pode ver que quando eu arrastei o valor, ele criou esse verdinho aqui, pessoal, que é uma expressão.
[06:44 - 06:49] De novo, vamos lá, vamos colocar aqui um dos poderes do NAHN, usar JSON.
[06:50 - 06:57] O segundo poder do NAHN é permitir que eu use JavaScript diretamente ali.
[06:58 - 07:02] Isso aí traz mais e mais e mais flexibilidade ainda.
[07:02 - 07:08] Porque nesse caso aqui, eu estou colocando nesse campo ID o valor desse cara aqui.
[07:08 - 07:12] Se eu rodar esse meu workflow agora, ele vai retornar para mim só os IDs.
[07:12 - 07:12] Está vendo?
[07:13 - 07:17] Então, começou com 1, virou 5, continuou com 5.
[07:18 - 07:23] Então, agora eu estou colocando aqui, estou criando um campo no meu JSON chamado ID.
[07:24 - 07:25] Eu estou arrastando para o NAHN.
[07:26 - 07:29] Desse input meu clientes aqui, eu quero usar o ID.
[07:30 - 07:33] Então, eu estou passando para frente aqui o ID.
[07:33 - 07:33] Está bom?
[07:34 - 07:39] Então, o NAHN vai respeitar essa sequência que você criou.
[07:40 - 07:42] E por que é importante, pessoal, vocês nomearem?
[07:42 - 07:44] Porque eu vou criar mais um Node 7 aqui.
[07:45 - 07:49] Pessoal, é claro que vocês, no mundo real, vocês não vão fazer isso aqui.
[07:49 - 07:53] Isso aqui é só para fim didático, para exemplificar para vocês a complexidade da coisa.
[07:53 - 07:57] Nesse meu Edit Fields aqui, eu quero pegar o nome.
[07:57 - 08:02] Eu vou falar, putz, mas eu não tenho nome aqui no normalização.
[08:02 - 08:02] Eu só tenho um ID.
[08:03 - 08:05] Mas eu tenho nome no clientes.
[08:07 - 08:11] Então, pode ver, pessoal, que quando eu rodar aqui esse Node,
[08:11 - 08:15] o output do normalização não é só o ID.
[08:16 - 08:19] Então, ele vai ser o input do Edit Fields.
[08:19 - 08:20] Só tem o ID.
[08:21 - 08:23] Como que eu faço para colocar o nome aqui?
[08:24 - 08:26] Se você não nomeia bem os seus Nodes,
[08:26 - 08:27] você vai ficar sambando aqui.
[08:28 - 08:32] Putz, é o 7.1 ou é o 7.2?
[08:32 - 08:35] É o clientes 1, é o cliente 2 ou é o cliente 3?
[08:35 - 08:36] Não caiam nesta, pessoal.
[08:37 - 08:37] Então, olha que legal.
[08:37 - 08:41] Aqui nesse input, eu posso vir aqui e escolher clientes.
[08:42 - 08:45] Agora, eu posso vir aqui e criar mais um campinho, por exemplo,
[08:45 - 08:47] e arrastar o nome para cá.
[08:49 - 08:50] Opa.
[08:52 - 08:53] Eu vou arrastar o nome aqui, o name.
[08:56 - 08:58] E eu vou arrastar o valor para cá.
[08:59 - 09:05] Só que pode ver, pessoal, que já não é mais aquele JSON, né?
[09:06 - 09:07] Já não tem mais aqui aquele JSON.
[09:08 - 09:08] Está vendo?
[09:09 - 09:09] Por quê, pessoal?
[09:09 - 09:13] Porque o JSON, ele vale para o Node que está imediatamente atrás desse.
[09:13 - 09:16] Então, o JSON é esse Node aqui.
[09:17 - 09:21] Então, esse Node aqui só tem a palavrinha, só tem um campinho ID.
[09:21 - 09:24] Mas eu posso referenciar os Nodes pelo nome dele.
[09:25 - 09:29] Então, quanto mais para trás está o Node, é só eu vir aqui e escolher.
[09:30 - 09:33] Ele até mostra um Node Back, ou seja, um Node para trás,
[09:34 - 09:37] dois Nodes para trás, o início está três Nodes para trás.
[09:38 - 09:41] Então, com o nome, fica muito mais fácil.
[09:41 - 09:45] Eu não gosto de colocar espaço, eu não gosto de colocar acento aqui,
[09:45 - 09:50] porque é uma regrinha de programação, a gente não usa acento e espaço
[09:50 - 09:53] em nome de variável, nome de classe, nome de objeto na programação.
[09:54 - 09:56] Então, eu aplico essa mesma regra aqui, tá, gente?
[09:56 - 09:58] Mas olha como é que funciona, pessoal.
[09:58 - 10:05] Você vai poder vir aqui e escolher de onde você quer referenciar os dados desse Node aqui
[10:05 - 10:09] e o NHN, ele se vira e sabe se ele põe como JSON
[10:09 - 10:12] ou se ele põe como o nome completo.
[10:12 - 10:14] Então, isso aqui é muito legal, pessoal.
[10:14 - 10:17] Você não precisa aprender isso daqui, aprender essa sequência que está aqui.
[10:17 - 10:20] Só precisa entender que é o seguinte, o NHN resolve isso para você.
[10:21 - 10:22] E o que é legal, pessoal?
[10:22 - 10:28] Uma expressão JavaScript, ela permite, a gente vai ter um curso inteiro falando sobre isso,
[10:29 - 10:34] que você tenha, que você use aqui, os métodos do próprio JavaScript
[10:34 - 10:37] para poder trabalhar com os dados dela.
[10:37 - 10:41] Isso daqui vai enriquecer muito, muito, muito o seu workflow.
[10:41 - 10:47] Nesse curso que vai ter aqui de extensões e expressões, tenho certeza que vocês vão aprender muito,
[10:47 - 10:51] vocês vão ficar boca aberta com as possibilidades que o NHN traz para a gente
[10:51 - 10:57] de usar um pequeno código ali, uma linha de código, nem uma linha que é, um método de código
[10:57 - 11:01] para que vocês possam extrair informação, formatar informação e fazer tudo mais.
[11:02 - 11:09] Então, pessoal, seguinte, recapitulando aqui, nessa questão aqui das conexões e das expressões.
[11:09 - 11:12] Esse node, ele é input para esse.
[11:13 - 11:16] O output desse node é input para esse.
[11:16 - 11:19] Então, é sempre importante entender isso.
[11:19 - 11:21] O output desse é o início desse.
[11:22 - 11:24] O output desse é o início dele.
[11:24 - 11:27] Ele vai sempre trabalhar nessa sequência.
[11:28 - 11:34] E tem um outro ponto importante, pessoal, da gente falar, que o NHN, aqui eu estou usando qual motor nele?
[11:35 - 11:36] Sempre o motor 1.
[11:36 - 11:37] Já falamos sobre o motor 1.
[11:38 - 11:42] Então, se eu venho aqui, se eu venho aqui, copio e colo, vou vir aqui, vou copiar e vou colar.
[11:44 - 11:52] Vamos supor que o seu workflow tenha múltiplos braços aí, múltiplas branches.
[11:53 - 11:55] Então, Luiz, eu estou com preguiça aqui, cara.
[11:55 - 11:59] Eu vou, nessa linha de cima aqui, eu vou criar o contato no Maltic.
[11:59 - 12:02] Na linha de baixo, eu vou salvar no CRM.
[12:03 - 12:06] E na terceira linha aqui, eu vou mandar um boas-vindas pela Evolution API.
[12:08 - 12:11] Pessoal, é importante deixar algumas coisas bem claras para vocês aqui, tá?
[12:11 - 12:14] Até do meu papel aqui de mentor para vocês, né?
[12:14 - 12:16] Pode fazer assim, pessoal?
[12:16 - 12:17] Pode, tá?
[12:17 - 12:18] É errado, Luiz?
[12:19 - 12:20] Não é errado, tá bom, pessoal?
[12:20 - 12:22] Que fique bem claro isso.
[12:22 - 12:24] Luiz, quer dizer então que você recomenda?
[12:25 - 12:25] Jamais.
[12:26 - 12:28] Não recomendo que vocês usem assim.
[12:29 - 12:29] Por que, pessoal?
[12:29 - 12:31] Porque o NHN é assim, ó.
[12:31 - 12:39] Se der um erro nesse cara aqui, o NHN, por padrão, ele para todinha a execução do seu workflow.
[12:39 - 12:44] A gente vai ter que, no curso, um módulo falando só sobre tratamento de erro, tá?
[12:44 - 12:46] Mas o padrão dele é esse.
[12:47 - 12:49] Então, eu tenho esse, eu tenho seis nodes na tela.
[12:50 - 12:53] Então, o NHN vai rodar esse node aqui, ele vai rodar esse node aqui.
[12:54 - 12:59] Vamos supor que esse node aqui se comunica com uma API sul e acabou o crédito seu lá.
[13:00 - 13:07] Então, você tem na validação de e-mail, você comprou lá mil validações de e-mail no zero bounce e você já acabou de usar as mil.
[13:07 - 13:08] Essa aqui é a mil e um.
[13:09 - 13:12] Você vai passar aqui o zero bounce e vai falar, opa, sem crédito, irmão.
[13:13 - 13:14] Não tem o que fazer.
[13:14 - 13:15] Vai gerar um erro.
[13:16 - 13:17] Qual que é o problema, pessoal?
[13:17 - 13:20] Gerou um erro nesse, parou aqui o workflow.
[13:20 - 13:24] Ele não vai rodar esse de baixo, não vai rodar nenhum outro que você tem aqui.
[13:25 - 13:35] Então, é muito importante que eu sou partidário de não utilizar esse multi-branch aqui nos seus workflows.
[13:35 - 13:41] A não ser, claro, em situações que você vai falar assim, Luiz, beleza, eu entendi o seu ponto.
[13:42 - 13:44] Se parar aqui, para tudo.
[13:44 - 13:46] Um errinho aqui atrapalhou todo o restante.
[13:47 - 13:47] Beleza.
[13:48 - 13:56] Mas pode ser, pessoal, e tem, com certeza aí, eu também tenho aqui, diversos cenários que não correm esse risco.
[13:56 - 13:59] Então, Luiz, ele vai executar tudo isso aqui, cara, e não tem o que dar errado ali.
[13:59 - 14:01] Ele vai rodar de baixo, depois de baixo.
[14:01 - 14:03] Aí, pessoal, beleza.
[14:03 - 14:04] Beleza, entendeu?
[14:04 - 14:11] Mas, se tem a possibilidade de algum node falhar, e tem muito sistema que está suscetível a isso,
[14:12 - 14:13] eu já não gosto de utilizar assim.
[14:13 - 14:15] Eu acho que é um risco que não vale a pena correr.
[14:16 - 14:17] Monta dois workflows.
[14:17 - 14:20] Um workflow que faz uma coisa, um workflow que faz outra.
[14:20 - 14:22] Fica muito mais prático para vocês.
[14:22 - 14:27] A gente vai ter no curso aqui, essas aulas de extensão de expressão.
[14:27 - 14:33] Vamos ter o curso de tratamento de erro, e vamos ter o curso de modularização do NETN.
[14:33 - 14:35] Tudo isso aqui, pessoal, são tópicos mais avançados.
[14:35 - 14:38] Vocês vão ver isso aqui na parte avançada do curso, tá?
[14:38 - 14:44] Mas, agora, nesse momento de início, e para quem não quer fazer curso avançado,
[14:44 - 14:47] a regra é, evita utilizar isso daqui.
[14:47 - 14:53] Não é errado, só que gera um risco para você que eu acho que, no momento do aprendizado,
[14:53 - 14:56] no ambiente de produção, não vale a pena correr risco, tá, gente?
[14:56 - 14:57] Então, o que eu recomendo?
[14:57 - 15:00] Que o seu workflow faça uma operação.
[15:01 - 15:03] O seu workflow vai fazer uma tarefa, tá?
[15:03 - 15:05] Ah, Luiz, mas eu tenho que fazer cinco.
[15:05 - 15:07] Então, cria cinco workflows, tá?
[15:07 - 15:10] Cada um fazer a sua tarefa, tá, gente?
[15:10 - 15:11] É uma regrinha de programação.
[15:12 - 15:16] A gente, na programação, a gente fala que todo método, ele tem que executar uma única tarefa.
[15:17 - 15:17] Tá?
[15:17 - 15:22] É uma regrinha da programação que eu trago aqui para o universo no code, no NETN.
[15:22 - 15:27] Eu sigo em tudo que eu faço essa regrinha aqui, mas eu vou ser livre para poder não utilizar isso daí.
[15:27 - 15:32] E também, como eu falei para vocês, em algumas situações, pode ser que não corre nenhum risco.
[15:32 - 15:33] E aí, beleza.
[15:33 - 15:38] Taca o pau, pode fazer quantas perninhas você quiser ali, que ele vai funcionar normalmente, tá, gente?
[15:38 - 15:42] Então, fica atento aí a esses pequenos detalhes, tá bom?

---

## 📄 Transcrição Integral Contínua

Pessoal, nessa aula aqui, eu queria que vocês fizessem com bastante atenção, porque é um assunto importante, também gera bastante dúvida, então acho que é bom ter esse material aqui, para que de uma vez por todas, isso aqui fique explicado, que é a conexão com os nodes.
Então eu vou rodar aqui, esse meu workflow super simples, então eu tenho aqui um node, Customer Data Story, esse node aqui pessoal, é um node do próprio N8N, para quem quer ensinar o N8N, então ele oferece para mim aqui algumas informações fictícias, só para ter aqui no componente, tá bom?
Então é um node, ele não serve para nada, só serve para a gente poder explicar o uso do N8N mesmo, tá bom? Mas vai ser, é importante a gente ter isso daqui, tá?
Então olha só pessoal, quando você conecta o N8N, ele é baseado em nodes, que são esses quadradinhos aqui, então você pode vir aqui nesse mais e adicionar um outro node aqui no seu workflow.
Então olha que legal, esse cara aqui, eu rodei já meu workflow, ele ficou verdinho, então o que saiu desse cara, entrou nesse cara aqui, um item, então não saiu nada daqui na verdade, ele fala um item, porque ele inicia vazio, então esse item vazio entrou nesse node, pode ver aqui, um item, e esse node processou alguma coisa para mim,
buscou informação em API, por exemplo, salvou o item do banco de dados, buscou o item do banco de dados, enfim, ele fez alguma coisa.
E agora vai sair informação dele, que é através desse output aqui, então pode ver que o output desse cara virou um input desse cara, o output desse cara virou um input desse cara.
Então se eu rodar de novo aqui no workflow, esse cara tem um item, que foi o que entrou aqui, ele processou e agora eu tenho cinco itens saindo dele e entrando aqui.
Isso aqui é muito, muito importante vocês entenderem.
Então pode ver que aqui em cima ele mostra cinco itens, está vendo?
Ele mostra para mim aqui, através de esquema, através de tabela ou através de JSON, quais são esses itens.
No caso aqui, pessoal, do input, no caso eu tenho cinco itens aqui no meu input.
Se eu venho aqui no JSON, você pode ver que aqui pelo JSON eu posso ver todos.
Pelo tabela eu posso ver todos, pelo esquema eu só vou ver um.
Então, geralmente é o primeiro que vai ser mostrado aqui nesse esquema, tá bom?
E aqui, pessoal, é o seguinte, eu quando conecto um node no outro, eu vou poder nesse meu edit fields aqui, por exemplo,
eu vou poder utilizar os dados que estão nesse node aqui ou nesse node aqui.
Por isso, pessoal, que é importantíssimo que você nomeie muito bem os seus nodes.
Então, por exemplo, esse meu node inicial aqui, eu vou chamar ele, eu vou clicar aqui nele, eu vou chamar ele de início.
Pessoal, eu não gosto de colocar acento no nome do node, eu não gosto de colocar espaço no nome do node,
mas é gringo de programação, tá?
E eu gosto de nomear os meus itens usando aqui o camel case, que é a primeira letra, ela é maiúscula, tá?
Então, é uma opção também de você utilizar, né?
Então, eu posso vir aqui, ó, o meu customer data store, eu vou chamar de clientes.
E o meu edit fields aqui eu vou chamar de normalização.
Então, o que eu estou fazendo aqui, pessoal?
Estou rodando de novo ele aqui, né?
Então, agora eu tenho o node início, o node clientes e o node normalização.
Por que é importante vocês fazerem isso?
Na hora que vocês forem referenciar os nodes para trás, vai ficar muito mais fácil você poder identificar.
O NHN, pessoal, conforme você vai adicionando, vamos supor, eu coloquei ali o edit fields 1.
Se você colocar outro, vai ser o edit fields 2.
Você tem 10 edit fields no seu workflow.
Qual que você sabe que é o edit field que você quer?
Sendo que o nome deles é 1, 2, 3, 4, 5, 6, 7, 8, 9, 10.
Fica difícil, pessoal.
Então, um segundinho a mais que você pega no seu workflow para nomear bem o seu node,
ajuda a sua produtividade e ajuda a eliminar erro.
Pessoal, eu já peguei consultoria, que a consultoria acabou em 3 minutos porque o cara estava referenciando o node errado.
Para mim está ótimo, ele pagou a consultoria para mim, azar dele, que estava sem atenção.
Eu vou dizer para vocês, pessoal, cada um aí tem uma maneira de trabalhar.
Eu gosto muito de música.
Adoro música.
Então, eu ponho aqui um fonão que eu tenho, que me isola totalmente.
Eu já estou no lugar isolado.
Eu ponho um fone que me isola do lugar isolado que eu estou.
E eu ponho a musiquinha para ouvir.
É algo que eu estou desligado.
Eu estou desligado do mundo.
Eu estou aqui, focado no meu workflow.
Eu trabalho assim.
Não sei como é que você que está me assistindo e trabalha.
Mas eu vou dizer para vocês, pessoal, o NAHN não é difícil.
O problema dele é a atenção.
É você ter um fundamento de como que ele funciona e você ter a atenção na hora de utilizar ele.
E isso daqui, pessoal, dá uma preguicinha de não fazer, mas faz.
Porque eu vou vir agora aqui na minha normalização.
A gente vai explicar mais esse processo mais para frente para vocês.
Mas eu vou fazer só um exemplo aqui.
Eu posso vir aqui e criar mais campos.
Então, eu vou vir aqui e vou adicionar um campo aqui.
Eu vou trazer o meu ID para cá.
Então, eu vou arrastar o ID para o nome.
O nome vai virar ID.
Eu vou arrastar o ID para o valor.
Ele vai colocar uma expressão aqui para mim.
Está bom?
Então, olha como é que o NAHN funciona, pessoal.
Lembra do JSON?
Lembra do JavaScript?
Olha só.
Aqui nesse componente set, eu estou referenciando imediatamente esse cara aqui.
Então, esse nome JSON, ele se aplica para o node que é o input dele, que é o clientes.
Então, o JSON do clientes é o início.
Então, sempre o node que está atrás, você pode se referenciar diretamente a ele usando a palavrinha JSON.
Então, é muito, muito importante que vocês entendam isso.
Então, pode ver que quando eu arrastei o valor, ele criou esse verdinho aqui, pessoal, que é uma expressão.
De novo, vamos lá, vamos colocar aqui um dos poderes do NAHN, usar JSON.
O segundo poder do NAHN é permitir que eu use JavaScript diretamente ali.
Isso aí traz mais e mais e mais flexibilidade ainda.
Porque nesse caso aqui, eu estou colocando nesse campo ID o valor desse cara aqui.
Se eu rodar esse meu workflow agora, ele vai retornar para mim só os IDs.
Está vendo?
Então, começou com 1, virou 5, continuou com 5.
Então, agora eu estou colocando aqui, estou criando um campo no meu JSON chamado ID.
Eu estou arrastando para o NAHN.
Desse input meu clientes aqui, eu quero usar o ID.
Então, eu estou passando para frente aqui o ID.
Está bom?
Então, o NAHN vai respeitar essa sequência que você criou.
E por que é importante, pessoal, vocês nomearem?
Porque eu vou criar mais um Node 7 aqui.
Pessoal, é claro que vocês, no mundo real, vocês não vão fazer isso aqui.
Isso aqui é só para fim didático, para exemplificar para vocês a complexidade da coisa.
Nesse meu Edit Fields aqui, eu quero pegar o nome.
Eu vou falar, putz, mas eu não tenho nome aqui no normalização.
Eu só tenho um ID.
Mas eu tenho nome no clientes.
Então, pode ver, pessoal, que quando eu rodar aqui esse Node,
o output do normalização não é só o ID.
Então, ele vai ser o input do Edit Fields.
Só tem o ID.
Como que eu faço para colocar o nome aqui?
Se você não nomeia bem os seus Nodes,
você vai ficar sambando aqui.
Putz, é o 7.1 ou é o 7.2?
É o clientes 1, é o cliente 2 ou é o cliente 3?
Não caiam nesta, pessoal.
Então, olha que legal.
Aqui nesse input, eu posso vir aqui e escolher clientes.
Agora, eu posso vir aqui e criar mais um campinho, por exemplo,
e arrastar o nome para cá.
Opa.
Eu vou arrastar o nome aqui, o name.
E eu vou arrastar o valor para cá.
Só que pode ver, pessoal, que já não é mais aquele JSON, né?
Já não tem mais aqui aquele JSON.
Está vendo?
Por quê, pessoal?
Porque o JSON, ele vale para o Node que está imediatamente atrás desse.
Então, o JSON é esse Node aqui.
Então, esse Node aqui só tem a palavrinha, só tem um campinho ID.
Mas eu posso referenciar os Nodes pelo nome dele.
Então, quanto mais para trás está o Node, é só eu vir aqui e escolher.
Ele até mostra um Node Back, ou seja, um Node para trás,
dois Nodes para trás, o início está três Nodes para trás.
Então, com o nome, fica muito mais fácil.
Eu não gosto de colocar espaço, eu não gosto de colocar acento aqui,
porque é uma regrinha de programação, a gente não usa acento e espaço
em nome de variável, nome de classe, nome de objeto na programação.
Então, eu aplico essa mesma regra aqui, tá, gente?
Mas olha como é que funciona, pessoal.
Você vai poder vir aqui e escolher de onde você quer referenciar os dados desse Node aqui
e o NHN, ele se vira e sabe se ele põe como JSON
ou se ele põe como o nome completo.
Então, isso aqui é muito legal, pessoal.
Você não precisa aprender isso daqui, aprender essa sequência que está aqui.
Só precisa entender que é o seguinte, o NHN resolve isso para você.
E o que é legal, pessoal?
Uma expressão JavaScript, ela permite, a gente vai ter um curso inteiro falando sobre isso,
que você tenha, que você use aqui, os métodos do próprio JavaScript
para poder trabalhar com os dados dela.
Isso daqui vai enriquecer muito, muito, muito o seu workflow.
Nesse curso que vai ter aqui de extensões e expressões, tenho certeza que vocês vão aprender muito,
vocês vão ficar boca aberta com as possibilidades que o NHN traz para a gente
de usar um pequeno código ali, uma linha de código, nem uma linha que é, um método de código
para que vocês possam extrair informação, formatar informação e fazer tudo mais.
Então, pessoal, seguinte, recapitulando aqui, nessa questão aqui das conexões e das expressões.
Esse node, ele é input para esse.
O output desse node é input para esse.
Então, é sempre importante entender isso.
O output desse é o início desse.
O output desse é o início dele.
Ele vai sempre trabalhar nessa sequência.
E tem um outro ponto importante, pessoal, da gente falar, que o NHN, aqui eu estou usando qual motor nele?
Sempre o motor 1.
Já falamos sobre o motor 1.
Então, se eu venho aqui, se eu venho aqui, copio e colo, vou vir aqui, vou copiar e vou colar.
Vamos supor que o seu workflow tenha múltiplos braços aí, múltiplas branches.
Então, Luiz, eu estou com preguiça aqui, cara.
Eu vou, nessa linha de cima aqui, eu vou criar o contato no Maltic.
Na linha de baixo, eu vou salvar no CRM.
E na terceira linha aqui, eu vou mandar um boas-vindas pela Evolution API.
Pessoal, é importante deixar algumas coisas bem claras para vocês aqui, tá?
Até do meu papel aqui de mentor para vocês, né?
Pode fazer assim, pessoal?
Pode, tá?
É errado, Luiz?
Não é errado, tá bom, pessoal?
Que fique bem claro isso.
Luiz, quer dizer então que você recomenda?
Jamais.
Não recomendo que vocês usem assim.
Por que, pessoal?
Porque o NHN é assim, ó.
Se der um erro nesse cara aqui, o NHN, por padrão, ele para todinha a execução do seu workflow.
A gente vai ter que, no curso, um módulo falando só sobre tratamento de erro, tá?
Mas o padrão dele é esse.
Então, eu tenho esse, eu tenho seis nodes na tela.
Então, o NHN vai rodar esse node aqui, ele vai rodar esse node aqui.
Vamos supor que esse node aqui se comunica com uma API sul e acabou o crédito seu lá.
Então, você tem na validação de e-mail, você comprou lá mil validações de e-mail no zero bounce e você já acabou de usar as mil.
Essa aqui é a mil e um.
Você vai passar aqui o zero bounce e vai falar, opa, sem crédito, irmão.
Não tem o que fazer.
Vai gerar um erro.
Qual que é o problema, pessoal?
Gerou um erro nesse, parou aqui o workflow.
Ele não vai rodar esse de baixo, não vai rodar nenhum outro que você tem aqui.
Então, é muito importante que eu sou partidário de não utilizar esse multi-branch aqui nos seus workflows.
A não ser, claro, em situações que você vai falar assim, Luiz, beleza, eu entendi o seu ponto.
Se parar aqui, para tudo.
Um errinho aqui atrapalhou todo o restante.
Beleza.
Mas pode ser, pessoal, e tem, com certeza aí, eu também tenho aqui, diversos cenários que não correm esse risco.
Então, Luiz, ele vai executar tudo isso aqui, cara, e não tem o que dar errado ali.
Ele vai rodar de baixo, depois de baixo.
Aí, pessoal, beleza.
Beleza, entendeu?
Mas, se tem a possibilidade de algum node falhar, e tem muito sistema que está suscetível a isso,
eu já não gosto de utilizar assim.
Eu acho que é um risco que não vale a pena correr.
Monta dois workflows.
Um workflow que faz uma coisa, um workflow que faz outra.
Fica muito mais prático para vocês.
A gente vai ter no curso aqui, essas aulas de extensão de expressão.
Vamos ter o curso de tratamento de erro, e vamos ter o curso de modularização do NETN.
Tudo isso aqui, pessoal, são tópicos mais avançados.
Vocês vão ver isso aqui na parte avançada do curso, tá?
Mas, agora, nesse momento de início, e para quem não quer fazer curso avançado,
a regra é, evita utilizar isso daqui.
Não é errado, só que gera um risco para você que eu acho que, no momento do aprendizado,
no ambiente de produção, não vale a pena correr risco, tá, gente?
Então, o que eu recomendo?
Que o seu workflow faça uma operação.
O seu workflow vai fazer uma tarefa, tá?
Ah, Luiz, mas eu tenho que fazer cinco.
Então, cria cinco workflows, tá?
Cada um fazer a sua tarefa, tá, gente?
É uma regrinha de programação.
A gente, na programação, a gente fala que todo método, ele tem que executar uma única tarefa.
Tá?
É uma regrinha da programação que eu trago aqui para o universo no code, no NETN.
Eu sigo em tudo que eu faço essa regrinha aqui, mas eu vou ser livre para poder não utilizar isso daí.
E também, como eu falei para vocês, em algumas situações, pode ser que não corre nenhum risco.
E aí, beleza.
Taca o pau, pode fazer quantas perninhas você quiser ali, que ele vai funcionar normalmente, tá, gente?
Então, fica atento aí a esses pequenos detalhes, tá bom?
