---
tipo: transcricao-aula
curso: Formação - Promova Web
especialista: Luiz Eduardo Oliveira Fonseca (Promovaweb)
modulo: "05. Automação de Marketing"
submodulo: "1.03 - Formulários e Ativos do Mautic"
tag: "#F420"
message_id: 422
tamanho_mb: 396.11
atualizado: 2026-10-19
---

# #F420 11. Segmentação de Contatos (Parte 02)

- **Curso:** [[cursos/formacao-promova-web/CURSO|Formação - Promova Web (Luiz Eduardo Fonseca)]]
- **Módulo:** `05. Automação de Marketing` | **Submódulo:** `1.03 - Formulários e Ativos do Mautic`
- **Tamanho do Arquivo Original:** `396.11 MB`
- **Cérebro de Referência:** [[cerebros_referencias/Luiz_Eduardo_Promovaweb/PERFIL_E_FRAMEWORKS|Dossiê Promovaweb]]
- **Voltar ao Índice:** [[cursos/formacao-promova-web/00_INDICE_FORMACAO_PROMOVA_WEB|Índice de Aulas]]

---

## ⏱️ Transcrição Detalhada com Carimbos de Tempo

[00:00 - 00:09] Então, continuando com a aula de segmento aqui, de novo, né, reforçando, quem quiser perguntar, fica à vontade para perguntar, tá bom, gente?
[00:11 - 00:25] Vamos continuar aqui com os nossos campos. A gente viu, então, o campo texto, que ele tem uma série de possibilidades ali, né, eu vou pegar aqui um campo numérico, para a gente poder ver, eu vou pegar o campo de pontos.
[00:28 - 00:57] O campo de pontos, pessoal, é interessante que é o seguinte, ele é um número, né, então pode ver que os operadores aqui são diferentes, então eu não tenho mais aquela questão do, do, tem aqui, né, expressão regular, tudo mais, eu tenho mais opções aqui, né, com o campo numérico, então eu posso pegar, por exemplo, todo mundo que tenha igual, né, a 10 pontos, então eu vi que, Luiz, tem um 11, entro? Não, só vai entrar quem tem 10.
[00:57 - 01:05] Ou, diferente de 10, quem tem 11, quem tem 9, quem tem 10, não entra. Mas a parte aqui, ele é parecidíssimo com o campo texto.
[01:06 - 01:11] Só que o campo numérico, ele vai ter a opção maior que, maior igual, menor que, menor igual.
[01:12 - 01:18] Então, o maior que 10, o número maior que 10 é o 11, por exemplo, o 10 não.
[01:19 - 01:28] Então, é bom, é bom a gente diferenciar isso aqui, porque eu pego bastante e falo, Luiz, não entrou uma galera aqui no segmento, só não entrou porque você não usou o operador adequado, né.
[01:28 - 01:32] Quando eu ponho maior que, o próprio número não entra.
[01:33 - 01:37] Então, se eu pôr maior que 10, o 10 não entra, só maior que ele.
[01:38 - 01:41] Para o 10 poder entrar, eu tenho que pôr maior ou igual.
[01:42 - 01:47] Então, um contato com 10 pontos, aí sim entra, que ele é igual ou maior, né.
[01:47 - 01:57] Então, é bom ficar atento, gente, porque às vezes você quer realmente só o maior ou só o menor, não o próprio número em si, né.
[01:57 - 02:05] Mas caso o número também leve em consideração, tem que ser o maior ou igual, ou menor ou igual, tá bom?
[02:06 - 02:08] Menor ou igual a 10, o 10 entra, né.
[02:09 - 02:10] 10, 9.
[02:11 - 02:15] Agora, se eu for só menor que 10, aí é 9, 8, 10, não entra.
[02:16 - 02:18] Pegaram essa parte aqui, então, do numérico?
[02:19 - 02:24] Ô, Luiz, eu não sei se a gente já viu, eu não lembro de ter visto isso, ou se a gente vai ver ainda,
[02:24 - 02:28] essa questão da pontuação, a gente vai chegar a abordar essa questão de como pontuação.
[02:28 - 02:29] Vai ter aula de sempre.
[02:30 - 02:30] Sim.
[02:31 - 02:36] Isso é mais pra frente, mas vai ter, assim, um controle legal sobre pontuação.
[02:37 - 02:41] Justamente pra poder fazer, assim, pra poder fazer a segmentação, entendeu?
[02:42 - 02:43] Sim, sim.
[02:44 - 02:47] A mesma coisa, pessoal, pro vazio, né.
[02:47 - 02:51] Um campo numérico, eu comprei pra vocês, né, a gente tem que sempre levar em consideração o vazio.
[02:52 - 02:56] Pra número, o zero não é vazio, o zero é zero, tá preenchido, preenchido como zero.
[02:57 - 03:01] Então, você pode criar um campo numérico e nunca ter preenchido o valor dele.
[03:01 - 03:03] Então, ele vai entrar nesse vazio aqui.
[03:04 - 03:09] A partir do momento que você colocar um número nele, qual o número seja, ele deixa de estar vazio.
[03:10 - 03:12] Que é esse cara aqui, né, ó, não está vazio.
[03:13 - 03:18] Então, uma pessoa, no caso da pontuação, né, não tem ponto vazio.
[03:19 - 03:20] Começa com zero.
[03:20 - 03:25] Mas caso você crie um custom fields, por exemplo, número de assinaturas.
[03:26 - 03:30] Então, vai ter quem tem algum número, vai ter quem não tem algum número específico,
[03:30 - 03:34] e vai ter quem ainda você não preencheu, né, que é esse cara vazio aqui.
[03:34 - 03:37] Então, é sempre bom bater nessa técnica, ó, gente, o vazio no malte que existe.
[03:38 - 03:40] Ele não está preenchido mesmo.
[03:40 - 03:42] Não é, no caso do número, que é diferente de zero, tá.
[03:44 - 03:50] O como e o não é, no caso aqui de número, também funciona.
[03:50 - 03:53] Então, você pode pegar todo mundo que tem aqui o...
[03:54 - 03:56] Fica estranho, né, fica uma consulta meio estranha.
[03:57 - 04:00] Mas você pode aplicar as mesmas regras lá de número, né.
[04:00 - 04:05] Mas geralmente número você vai acabar usando maior, menor do que usar o como aqui, né.
[04:05 - 04:06] O como você vai geralmente usar mais ele em texto.
[04:07 - 04:09] Expressão regular, a mesma coisa, né.
[04:10 - 04:11] Também tem essa questão aqui.
[04:11 - 04:15] O começa com e termina com, né.
[04:15 - 04:21] Então, eu quero todos os números que terminam com 30, por exemplo, aqui ó, o número 30.
[04:22 - 04:25] Também é bem pouco usado, né.
[04:25 - 04:31] Para número, você vai acabar usando muito mais o igual, o diferente, o maior, o menor, né.
[04:31 - 04:33] Então, ele vai acabar usando muito mais isso daqui.
[04:34 - 04:38] E também, de novo, né, abre infinitas possibilidades, né, de você vir aqui e casar.
[04:39 - 04:42] Então, que nem o Tiago falou assim, ah, Luiz, vai ter lá o lead score?
[04:42 - 04:43] Vamos ter o lead score.
[04:44 - 04:48] Então, eu quero pegar, Tiago, por exemplo, todo mundo que tenha 10.
[04:49 - 04:50] Vou pegar o ponto de novo.
[04:51 - 04:53] Entre 10 e 20.
[04:54 - 04:54] Aqui, ó.
[04:58 - 04:58] Aqui, ó.
[04:59 - 04:59] Menor ou igual.
[05:02 - 05:03] Opa, 20.
[05:04 - 05:06] Então, tem que ter mais de 10.
[05:07 - 05:09] Então, maior ou igual, né.
[05:09 - 05:10] Então, eu inclui o 10.
[05:10 - 05:12] E tem que ter menos ou igual a 20.
[05:12 - 05:13] Então, eu fiz um...
[05:13 - 05:15] Aqui, eu usei o E, né, ó.
[05:17 - 05:17] Tá vendo aqui, ó.
[05:18 - 05:20] Então, ele tem que estar nesse range aqui.
[05:21 - 05:22] Então, vai verificar.
[05:22 - 05:23] O número 15, por exemplo.
[05:23 - 05:24] Ele é maior que 10?
[05:25 - 05:25] Sim, positivo.
[05:26 - 05:28] Ele é menor que 20?
[05:28 - 05:28] Sim, positivo.
[05:29 - 05:31] Então, ele entra com o E aqui.
[05:32 - 05:33] Certo, pessoal?
[05:33 - 05:34] Pegaram essa questão aqui?
[05:34 - 05:39] E você pode usar o mesmo campo, verificar intervalos de valores nele?
[05:40 - 05:42] Então, você quer pegar lá o Ricardo, por exemplo.
[05:42 - 05:44] Ele quer pegar lá quem já assistiu...
[05:44 - 05:48] Alunos que ele tem que já assistiram mais de 10 cursos, por exemplo.
[05:49 - 05:50] Ele consegue fazer isso daí.
[05:50 - 05:52] Ah, Luiz, eu quero saber quem assistiu de 10 a 15.
[05:53 - 05:55] Então, um malte que permite que você faça isso.
[05:56 - 05:59] Isso aqui, pessoal, é extremamente poderoso para segmentação.
[06:01 - 06:02] Ainda mais para quem quer fazer upsell.
[06:03 - 06:06] Ou para quem quer fazer algum tipo de verificação
[06:06 - 06:08] baseada em números, né?
[06:08 - 06:11] Então, você vai saber lá que tem um contato seu
[06:11 - 06:13] que já comprou 10 produtos.
[06:14 - 06:16] Então, você quer pegar quem comprou de 10 a 15 produtos.
[06:17 - 06:19] Quem comprou do mesmo estado.
[06:20 - 06:23] Enfim, você consegue juntar uma série de campos,
[06:23 - 06:27] de tipos de campos diferentes e juntar aqui nesse filtro, né?
[06:28 - 06:30] Então, esse de numérica aqui, ele é poderosíssimo.
[06:30 - 06:33] Recomendo que vocês pensem muito bem também nisso daqui.
[06:34 - 06:36] Quem já usa algum tipo de lead score, por exemplo,
[06:37 - 06:38] dá para segmentar já.
[06:38 - 06:42] Quem tem de 0 a 50, 50 a 100 e mais de 100 pontos, por exemplo.
[06:43 - 06:44] É uma boa...
[06:46 - 06:52] É um bom começo para poder trabalhar com segmentação aí de números.
[06:52 - 06:54] Alguém tem alguma pergunta, pessoal?
[06:54 - 06:57] Em relação aqui aos segmentos com números?
[07:00 - 07:02] Por exemplo, pegar aqui o ou, né?
[07:03 - 07:05] Então, aqui em vez de usar o maior, eu vou usar o ou.
[07:06 - 07:07] Claro que a Rose ali, né?
[07:08 - 07:08] Olha só, Rose.
[07:09 - 07:13] Se tiver 10 ou tiver 20, entra.
[07:13 - 07:14] Quem tem 11 não entra.
[07:14 - 07:16] Quem tem 19 não entra.
[07:16 - 07:17] Quem tem 22 não entra.
[07:17 - 07:19] Tem que ter 10 ou 20.
[07:20 - 07:21] Aí entra.
[07:22 - 07:28] Então, assim, é questão de montar mesmo aqui a lógica, tá?
[07:30 - 07:31] Beleza, pessoal?
[07:31 - 07:32] Essa questão aqui do segmento numérico?
[07:34 - 07:35] Deixa eu continuar aqui.
[07:36 - 07:38] Vocês já usaram alguma vez um segmento desse daí?
[07:38 - 07:39] De fazer assim com o número?
[07:42 - 07:49] Eu utilizo para rastrear o aquecimento do lead dentro do projeto como um todo.
[07:49 - 07:57] Não só para a abertura dos e-mails, mas também com visualização do pixel lá nos ambientes que eu mando ele.
[07:57 - 07:59] Agora, uma pergunta.
[08:00 - 08:12] Quando eu consigo, quando eu trabalho removendo, tirando pontuação dessa galera, de acordo com as ações lá, ou falta dela, eu consigo movimentar ele aí dentro também?
[08:15 - 08:16] Consegue?
[08:16 - 08:19] Assim, vamos supor, você imagina que eu cheguei a 20 pontos.
[08:19 - 08:21] Então, eu entrei no segmento.
[08:22 - 08:28] Aí você configurou uma ótica lá para tirar um ponto meu porque eu não li um e-mail específico.
[08:28 - 08:29] Eu voltei para 19 pontos.
[08:29 - 08:31] Aí eu saio desse segmento aqui.
[08:31 - 08:32] Ele vai tirar, então?
[08:33 - 08:33] Vai tirar.
[08:33 - 08:36] Então, não precisa passar por uma campanha para poder fazer essa verificação.
[08:36 - 08:39] Não, o próprio segmento já faz tudo.
[08:39 - 08:40] Ah, beleza.
[08:43 - 08:46] Então, assim, é boa a pergunta, né?
[08:46 - 08:48] Ele é dinâmico, entendeu, o Casimeiro?
[08:49 - 08:54] Imagina que você chegou a 20 e o seu segmento filtra, todo mundo tem 20 pontos.
[08:54 - 08:55] Se eu pôr na tela para vocês verem aqui.
[08:56 - 08:58] É que o meu está em inglês, o meu está em português.
[09:01 - 09:03] Ó, o Luiz, eu estava com 18.
[09:04 - 09:05] Eu não fazia a parte desse segmento aqui.
[09:05 - 09:07] E a Chrome roda de X em X tempos.
[09:08 - 09:11] Aí eu cheguei e consegui ter 20 pontos.
[09:12 - 09:14] Então, entrei nesse segmento.
[09:14 - 09:18] Consequentemente, eu entrei nas suas campanhas, entrei em algum broadcast.
[09:19 - 09:25] Aí, nessa campanha que eu entrei aí, você mandou um e-mail para mim, demorou um dia, eu não abri.
[09:25 - 09:27] Você foi lá e debitou um ponto meu.
[09:27 - 09:28] Voltei para 19.
[09:28 - 09:31] Eu saio desse segmento aqui, porque eu tenho que ter 20.
[09:32 - 09:34] E eu também saio das campanhas também.
[09:35 - 09:35] Entendeu?
[09:35 - 09:37] Então, ele vai ficar eternamente nessa.
[09:37 - 09:40] Se eu abrir amanhã o e-mail, eu volto ter 20, eu volto a campanha de novo.
[09:41 - 09:43] Então, não precisa tratar isso lá na campanha.
[09:43 - 09:48] Colocando só aqui no segmento, ele lá na campanha, automaticamente ele vai ser exporrogado da campanha?
[09:49 - 09:49] Isso.
[09:50 - 09:51] Ah, legal.
[09:51 - 09:52] Sai do segmento, sai da campanha.
[09:53 - 09:55] Então, você filtra a galera no próprio segmento.
[09:55 - 10:00] O problema de filtrar a galera na campanha, que também não é errado, também funciona.
[10:01 - 10:07] É que assim, você vai colocar a pessoa no lugar e daí vê que ela não tinha que estar ali.
[10:08 - 10:12] O ideal seria você filtrar no segmento para ela nem entrar naquele lugar.
[10:12 - 10:12] Entendeu não?
[10:13 - 10:15] É igual, imagina uma fila.
[10:15 - 10:19] Você vem todo mundo assim e fala assim, ó gente, beleza, todo mundo entrou aqui, todo mundo sentou.
[10:19 - 10:21] Eu só quero quem tem a carteirinha 5.
[10:22 - 10:24] Vai todo mundo, um para o outro, sim, vai todo mundo embora.
[10:24 - 10:25] Entendeu não?
[10:25 - 10:28] É ideal você já perguntar, gente, quem tem a carteirinha 5 entra.
[10:29 - 10:30] Aí já, entendeu não?
[10:30 - 10:38] Então, sim, é uma questão, ajuda o desempenho do seu Maltic, né, porque vai processar menos, né, e também fica mais organizada a campanha também.
[10:39 - 10:40] Legal, beleza. Valeu.
[10:41 - 10:54] Aí, pessoal, ainda nessa questão aqui de números, né, da parte numérica, eu mostrei para vocês a relação a campos, né, mas o Maltic também tem aqui, ó, na parte de comportamento do contato aqui, né, comportamento e ações.
[10:55 - 11:01] Isso aqui não são campos, mas são informações que o Maltic calcula e te oferece.
[11:02 - 11:07] Então, eu não tenho esse campo, esse valor salvo no banco de dados do Maltic, não é um campo do contato.
[11:07 - 11:10] Mas ele permite você trabalhar e ele calcula ali em tempo real.
[11:11 - 11:16] Então, por exemplo, ó, vamos pegar aqui um de numérico, né, depois a gente vai ver outras opções ali.
[11:17 - 11:20] Aqui, ó, contagem de URL visitada.
[11:21 - 11:29] Aí, o Ricardo fala assim, ó, Luiz, eu quero pegar todo mundo que tenha 10 pontos.
[11:30 - 11:30] Olha lá.
[11:32 - 11:40] Todo mundo que a minha pontuação é 10 e que visitou pelo menos 5 páginas do meu site.
[11:41 - 11:52] Então, eu vou ter pessoas que têm 10 pontos e têm uma page view só e eu vou ter pessoas que têm os mesmos 10 pontos e 5 ou mais page views.
[11:53 - 11:56] Pode ser que na campanha dele, ele trate esses caras de maneira diferente.
[11:57 - 12:00] Então, no caso aqui, 5 é muito pouco, né.
[12:00 - 12:01] Pega o meu blog.
[12:01 - 12:02] Meu blog tem mais de 100 artigos lá.
[12:03 - 12:04] 100 burduados artigos lá.
[12:05 - 12:15] Então, eu venho aqui, ó, eu coloco assim, ó, pra mim, o cara tem que ter 10 pontos e tem que ter pelo menos navegado em umas 20 páginas do meu blog.
[12:16 - 12:19] Pra eu considerar ele como um lead quente, por exemplo.
[12:20 - 12:21] Melhor, né.
[12:21 - 12:23] Eu posso vir aqui, ó, e colocar mais uma contagem.
[12:23 - 12:25] Ó, tem várias contagens aqui, ó.
[12:26 - 12:27] Contagens de e-mails lidos.
[12:28 - 12:33] E, eu vou pôr E porque eu tô bem restrito aqui nas minhas campanhas, né, ó.
[12:33 - 12:39] E, ele tem que ter aqui, ó, lido pelo menos 5 e-mails.
[12:40 - 12:43] Então, refinei, olha lá, Tiago, ó, refinei mais ainda.
[12:44 - 12:48] Então, eu tô afundilando minha campanha aqui, né, ó.
[12:48 - 12:59] Então, tem que ter 10 pontos, tem que ter navegado em pelo menos 20, 20 ou mais, e tem que ter aberto 20 ou mais, 5 ou mais e-mails.
[12:59 - 13:04] Né, então, aquele cara que acabou de entrar, ele, teoricamente, não vai entrar aqui.
[13:05 - 13:13] Ah, Luiz, eu tenho um rapaz aqui, ó, que tem 20 page views, ele tem 10 pontos, mas ele só abriu um e-mail.
[13:14 - 13:17] Ele não entra, porque eu tô usando o E aqui, né, então todos têm que bater.
[13:17 - 13:18] Entendeu?
[13:18 - 13:21] Então, você vai criando ali o seu grupinho de contatos.
[13:22 - 13:24] Nesse caso aqui, um grupinho de leads quentes, por exemplo.
[13:25 - 13:28] E como é que contabiliza esses e-mails lidos, Luiz?
[13:30 - 13:37] É, quando o Maltic manda um e-mail, ele salva lá no banco de dados dele que ele, o dia, a hora que ele te mandou um e-mail.
[13:38 - 13:44] E quando a pessoa lê o e-mail, ele também marca nesse banco de dados, nessa tabela, que aquele e-mail foi lido.
[13:44 - 13:51] Então, em tempo real, ele olha para o seu banco e fala assim, ó, vamos contar quantos e-mails que o Tiago tem que foram lidos.
[13:51 - 13:57] Ah, agora, 5 e 28, 3 e 28, foram 4 e-mails lidos.
[13:57 - 13:59] Em tempo real, ele verifica para você isso daí.
[14:00 - 14:11] Se você mandar um e-mail à noite, e eu abrir esse e-mail à noite, assim, a sua cronca que rodava à noite, vai ver que eu tenho 5 e-mails lidos agora.
[14:11 - 14:11] Entendeu?
[14:12 - 14:13] É em tempo real isso aí.
[14:14 - 14:15] Ele conta na hora ali mesmo.
[14:16 - 14:20] Então, mas se eu não me engano, você tinha comentado na aula anterior que esse recurso aí não é tão confiável.
[14:20 - 14:23] Não sei se eu entendi errado na aula.
[14:24 - 14:30] Você tinha comentado alguma coisa a respeito de botes, parece que dá a impressão, dá para o Maltic,
[14:30 - 14:31] entender que a pessoa lê o e-mail.
[14:32 - 14:32] Alguma coisa assim.
[14:33 - 14:37] Não é que não é confiável, é que assim, hoje modernizou muita coisa, né?
[14:37 - 14:45] Então, por exemplo, quem usa iPhone, o aplicativo de e-mail nativo do iPhone, ele processa o conteúdo de um e-mail.
[14:46 - 14:47] Ele aplica link.
[14:47 - 14:50] Para fazer isso, ele vai carregar esse e-mail.
[14:50 - 14:53] E quando ele carregar esse e-mail, vai registrar a abertura.
[14:53 - 14:54] Mas não foi eu que abri.
[14:54 - 14:56] Foi o meu aplicativo que abriu para mim.
[14:57 - 14:57] Entendeu?
[14:57 - 14:59] Então, o Gmail, a mesma coisa.
[14:59 - 15:01] O Gmail, ele vai fazer um proxy.
[15:02 - 15:03] Qual que é a ideia do Google, né?
[15:03 - 15:10] Se eu mandar um e-mail e apagar as imagens, o Google tem uma cópia da imagem para me oferecer.
[15:10 - 15:13] Porque é um dos benefícios do Google, né?
[15:14 - 15:15] É arquivar as coisas, né?
[15:16 - 15:21] Só que acontece, na hora que ele copia essa imagem para arquivar, para mim, registra que o e-mail foi aberto.
[15:21 - 15:22] Mas não necessariamente.
[15:22 - 15:25] Foi o Google que abriu o e-mail para poder arquivar aquela imagem.
[15:25 - 15:27] Não foi eu, o usuário, que vi a imagem.
[15:28 - 15:31] Então, assim, a web está mudando muito.
[15:32 - 15:34] Essa parte de e-mail, de abertura, é importante, né?
[15:34 - 15:36] Claro, vai ser sempre importante.
[15:36 - 15:40] Mas, assim, hoje a interação é mais importante.
[15:41 - 15:42] Então, a interação, o que é?
[15:42 - 15:45] O cara clicar mesmo no e-mail lá e ir para algum lugar.
[15:45 - 15:48] Porque a maioria dos e-mails tem um call to action, né?
[15:49 - 15:52] Se tem um call to action ali, aquele ali é o coração do e-mail, né?
[15:52 - 15:57] Se o cara leu ou não leu, aquele livro que eu estou lendo ali do Não Me Faça Pensar ali,
[15:57 - 15:58] ele fala muito isso.
[15:58 - 15:59] As pessoas, elas não leem.
[15:59 - 16:01] Elas não percebem as coisas.
[16:01 - 16:04] Elas simplesmente vão na opção que elas acham que é a certa.
[16:05 - 16:09] Então, assim, hoje, considera-se muito melhor você usar como métrica
[16:09 - 16:13] o número de pessoas que clicaram no seu call to action ali.
[16:13 - 16:16] As que só viram, não é tão assim.
[16:16 - 16:19] Porque ali vai ter muito falso positivo, vamos dizer assim, né?
[16:20 - 16:24] Ô, Luiz, tem algum recurso do Maltic que permite a pessoa...
[16:24 - 16:26] Que a gente saber se a pessoa...
[16:26 - 16:31] Quantos por cento da página, da nossa página, a pessoa rolou até o final da página, não?
[16:32 - 16:33] Que eu sei que no...
[16:33 - 16:34] No Maltic, não.
[16:35 - 16:37] No Analytics tem algo nesse sentido, né?
[16:38 - 16:39] No Maltic, não tem.
[16:39 - 16:40] Mas lá no...
[16:40 - 16:45] Quando a gente vai fazer o módulo do tracking avançado, um dos itens é esse.
[16:46 - 16:48] É eu poder usar o tag manager.
[16:48 - 16:51] Então, a pessoa navegou na página, rolou a página.
[16:51 - 16:55] Eu vou registrar isso no Maltic como page hit, entendeu?
[16:55 - 16:59] Assim, o Maltic não tem, mas tem como a gente montar isso nele, entendeu?
[17:00 - 17:01] Ah, show de bola, então.
[17:01 - 17:01] Beleza.
[17:02 - 17:03] Aí, pessoal.
[17:03 - 17:03] Oi.
[17:03 - 17:04] Uma perguntinha, cara.
[17:06 - 17:09] Antigamente, o Facebook utilizava o Pixel comum, né?
[17:09 - 17:11] E hoje em dia, ele já tem lá a API.
[17:11 - 17:13] A gente já consegue fazer o rastreamento da API.
[17:14 - 17:15] O Maltic não tem ainda, ou existe...
[17:15 - 17:18] Você sabe se existe, é uma previsão de existir a...
[17:18 - 17:22] De a gente colocar a API no...
[17:22 - 17:23] Para poder fazer esse rastreio, não?
[17:24 - 17:25] Não, é só...
[17:25 - 17:26] É só pelo Pixel mesmo.
[17:27 - 17:32] O que você pode fazer por API no Maltic, pela API dele, em relação a isso aí,
[17:32 - 17:33] é registrar o UTM.
[17:35 - 17:40] Que também o pessoal usa muito a UTM como checkpoint, vamos dizer assim, né?
[17:41 - 17:45] Então, passou por aqui, passou por aqui, passou por aqui, aí registra o UTM.
[17:46 - 17:48] Aí você faz pela API, entendeu?
[17:48 - 17:52] Mas o tracking dele é todo feito por Pixel mesmo.
[17:53 - 17:53] Tá, beleza, então.
[17:54 - 17:54] Valeu.
[17:55 - 17:58] Pessoal, pegou aqui, então, essa questão aqui da contagem?
[17:58 - 17:58] Aqui, ó.
[17:58 - 18:00] Vamos ver o que mais tem de contagem.
[18:01 - 18:01] Contagem.
[18:04 - 18:06] Contagem de URL visitada, contagem de e-mails lidos.
[18:07 - 18:07] Quer ver, ó.
[18:08 - 18:09] Deixa eu ver aqui.
[18:10 - 18:11] Sessões de página.
[18:12 - 18:13] Mesma coisa, né?
[18:15 - 18:16] Maior ou igual.
[18:16 - 18:20] Então, o que o Maltic entende como uma sessão?
[18:21 - 18:28] Para quem não conhece o conceito de sessão, é assim, você abriu uma página, a home
[18:28 - 18:29] da PowerTik.
[18:30 - 18:34] A hora que o Maltic vai lá e cria o cookie para registrar você, ele também cria um cookie
[18:34 - 18:36] que é o Session ID.
[18:37 - 18:41] Esse cookie, ele expira ao longo de um dia.
[18:42 - 18:46] Então, enquanto eu navegar hoje nesse site, eu estou na mesma sessão.
[18:48 - 18:49] Esse cookie vai expirar.
[18:49 - 18:54] Então, amanhã eu não abri mais a PowerTik e o Chrome automaticamente remove esse cookie.
[18:54 - 18:58] Então, aí, daqui a três dias eu volto da home da PowerTik.
[18:59 - 19:01] O Maltic vai criar uma nova sessão.
[19:01 - 19:05] Ou seja, olha, essa aqui é uma nova rodada aí de navegação do Luiz.
[19:05 - 19:06] E por aí vai.
[19:07 - 19:11] Boa parte dos sistemas hoje tem o conceito de sessão, né?
[19:11 - 19:16] Então, eu posso no mesmo dia navegar no site pelo celular, é uma sessão.
[19:16 - 19:20] E eu posso no mesmo dia navegar pelo computador, é uma outra sessão.
[19:20 - 19:23] Então, o Maltic salva isso no banco de dados.
[19:24 - 19:30] Então, às vezes, eu não quero saber, assim, eu não quero saber quantas páginas a pessoa
[19:30 - 19:30] visitou.
[19:31 - 19:34] Eu só quero saber quantas sessões que ela teve.
[19:34 - 19:38] Ou seja, quantas rodadas de navegação ela teve no meu site.
[19:39 - 19:42] Também é um ótimo parâmetro para você poder medir a interação.
[19:42 - 19:47] Porque eu posso ter, assim, hoje em dia a gente tem aquele conceito de maratonar, né?
[19:47 - 19:49] Que é quando você pega um dia e assiste tudo.
[19:50 - 19:54] Esse cara que pega um dia e vê tudo, ele atrapalha muito sua métrica.
[19:55 - 19:58] Porque eu não posso dizer que ele é um cara engajado, né?
[19:58 - 20:02] Porque ele vai acumulando coisas e um dia ele dá vazão para aquilo.
[20:03 - 20:06] Então, eu prefiro a pessoa que todo dia assiste a aula, né?
[20:07 - 20:09] Do que aquele que pega um sabadão e assiste todos.
[20:09 - 20:12] Porque esse cara que todo dia assiste a aula e está muito mais engajado.
[20:12 - 20:14] Se eu publicar um link hoje para ele, ele vai ver.
[20:15 - 20:17] Se eu publicar um link amanhã, ele vai ver.
[20:18 - 20:21] Agora, quando o cara do sábado vê o link, o link já expirou.
[20:21 - 20:22] Nem existe mais aquilo, entendeu?
[20:23 - 20:28] Então, tem muita gente que fala assim, ah, Luiz, eu não quero nem considerar muito quantas páginas ele abriu.
[20:28 - 20:32] Eu quero saber quantas vezes ele veio para o meu site, que é a sessão.
[20:33 - 20:37] Ah, então, ao longo do mês aí, por exemplo, vamos supor só o Tiago.
[20:37 - 20:40] Vamos supor que o Tiago assistiu 10 vezes uma aula específica.
[20:41 - 20:47] Só que assim, esse número de 10 vezes uma aula específica, ele fez isso ao longo de um mês.
[20:48 - 20:51] Ou seja, o Tiago veio 10 vezes para o meu site em dias diferentes.
[20:52 - 20:53] Para mim, é uma ótima métrica.
[20:54 - 20:57] Porque em algum desses dias aí, eu posso ter posto um banner que ele viu.
[20:57 - 21:00] Eu posso ter posto um call to action novo que ele viu.
[21:00 - 21:02] Anunciado um evento que ele viu.
[21:02 - 21:05] Então, pessoal, não fiquem tão...
[21:05 - 21:09] Essa questão da página visitada, ela é legal.
[21:09 - 21:12] Mas o Malte que vai além, ele também fala assim, ah, beleza, né?
[21:12 - 21:15] Eu quero saber quantas sessões que a pessoa fez.
[21:16 - 21:18] Quantos dias ela voltou para o seu site.
[21:18 - 21:22] Então, isso aqui também é muito legal para poder medir engajamento, né?
[21:22 - 21:25] É um número também, então você pode usar maior, igual, menor.
[21:26 - 21:28] Nossa, isso aqui é maravilhoso para poder medir isso daí, né?
[21:28 - 21:33] Imagina o Ricardo que tem LMS, tem o e-learning.
[21:34 - 21:34] Beleza, né, Ricardo?
[21:34 - 21:36] O cara assistiu 10 aulas.
[21:36 - 21:38] Para você é um número, assistiu 10 aulas.
[21:39 - 21:45] Mas o cara que acessou a sua plataforma 10 vezes é diferente do que aquele que assistiu
[21:45 - 21:46] 10 aulas, né?
[21:46 - 21:52] Esse que acessou 10 vezes, ele ficou muito mais exposto ali à sua plataforma, aos seus
[21:52 - 21:56] banners, às suas ações de marketing, do que aquele que talvez em um dia só assistiu
[21:56 - 21:58] as 10 aulas, né?
[21:58 - 22:03] Então, esse que um dia só assistiu as 10, ele ficou muito menos exposto às suas ações
[22:03 - 22:03] de marketing, né?
[22:03 - 22:08] Então, é muito bom medir a diferença entre sessão e URL visitada.
[22:09 - 22:13] E com certeza, a gente tem uma preocupação muito grande na educação à distância, que
[22:13 - 22:16] é segurar o aluno, né?
[22:16 - 22:16] Atenção, né?
[22:16 - 22:17] A evasão.
[22:17 - 22:21] A evasão é o grande problema dos nossos clientes, né?
[22:21 - 22:27] Que a maioria é governo, que eles liberam lá o conteúdo, né?
[22:27 - 22:31] E eles precisam que os colaboradores ou as pessoas ou a população em si assista aquilo
[22:31 - 22:37] ali, mas precisa de ter matrícula, mas precisa ter certificação, precisa ter conclusão
[22:37 - 22:38] de curso, né?
[22:38 - 22:39] Continuidade.
[22:39 - 22:46] Isso, e a gente consegue hoje ter esse controle e disparar via e-mail, via SMS ou via WhatsApp
[22:46 - 22:51] um conteúdo motivacional humanizando a plataforma.
[22:51 - 22:52] É muito interessante, sim.
[22:52 - 22:54] É porque, o que eu falei pra vocês, né?
[22:54 - 22:55] Vamos supor, no caso do Ricardo, né?
[22:55 - 22:58] O cara entrou e assistiu o curso num dia, por exemplo, assim, ó.
[22:58 - 23:01] Às vezes, até pra emitir o certificado é difícil, né, Ricardo?
[23:01 - 23:03] Porque não dá pra calcular tudo ali, né?
[23:03 - 23:09] Assim, você fala, ah, o Luiz, ele participou de, ao longo de um mês, ele veio aqui sete
[23:09 - 23:09] vezes.
[23:10 - 23:12] Eu gosto, eu gosto mais, entendeu, não?
[23:13 - 23:15] Desse cara que...
[23:15 - 23:16] Então, sim.
[23:16 - 23:19] Nós temos lá um controle, a gente acaba tendo que fazer gotejamento de conteúdo, né?
[23:20 - 23:20] Gotejamento.
[23:21 - 23:22] Não libera conteúdo de uma vez só.
[23:23 - 23:28] Ele vem, aí a gente vai liberando de acordo com os dias ou com o tempo de utilização.
[23:28 - 23:31] Isso aqui é muito bom pra você poder medir isso daí.
[23:31 - 23:34] Porque imagina só, assim, ó, numa campanha, por exemplo, pessoal, vocês estão montando
[23:34 - 23:35] uma campanha.
[23:35 - 23:38] E você fala, assim, ah, Luiz, eu quero medir o engajamento.
[23:38 - 23:40] É uma palavra muito forte, medir o engajamento.
[23:41 - 23:44] É que nem, é o mesmo esquema do abriu e clicou, né?
[23:44 - 23:50] A pessoa abrir o e-mail, ela é uma intenção dela, né?
[23:50 - 23:53] Mas assim, o bot pode também abrir o e-mail.
[23:53 - 24:00] Agora, ela clicar naquele link e ir até o seu site e registrar lá que o Ricardo acessou,
[24:00 - 24:04] é uma outra interação, assim, é um nível muito mais profundo de interação.
[24:05 - 24:08] Aqui naquele livro que eu tô lendo ali, pessoal, a gente vai ter um conteúdo extra só
[24:08 - 24:09] sobre ele.
[24:11 - 24:15] Recomendo muito que vocês vejam.
[24:15 - 24:17] Não me faça pensar, do Steve Crank.
[24:17 - 24:18] Ele fala, né?
[24:18 - 24:23] Às vezes você consegue medir o sucesso do sistema, não porque a pessoa leu, porque a
[24:23 - 24:29] pessoa interagiu, mas assim, porque ela seguiu um caminho que era pra ela seguir.
[24:31 - 24:35] Então, quando eu mando o e-mail de um webinar, eu quero que as pessoas preencham o formulário
[24:35 - 24:35] dele.
[24:36 - 24:39] Então, assim, pra mim não interessa se ela abriu o e-mail, não abriu.
[24:40 - 24:43] Às vezes ela abriu, mandou o e-mail pra outra pessoa, outra pessoa preencheu, dando um exemplo
[24:43 - 24:44] assim, né?
[24:45 - 24:50] Mas ela clicar naquilo ali já é um caminho muito grande.
[24:50 - 24:51] Porque assim, ela clicou.
[24:52 - 24:54] Então, eu posso mandar um e-mail falando assim,
[24:54 - 24:56] Ricardo, acessa aqui o meu webinar.
[24:56 - 24:58] Ele só leu.
[24:59 - 25:01] Eu posso amanhã mandar um outro e-mail pra ele.
[25:01 - 25:06] Ricardo, olha só, ontem eu conversei sobre um webinar, não sei o que lá, já afunilei.
[25:07 - 25:12] Só que assim, o cara que clicou, o Tiago foi e clicou, mas ele não se inscreveu.
[25:13 - 25:15] Então, eu vou usar um outro argumento pro Tiago.
[25:16 - 25:18] É mais apelativo.
[25:18 - 25:25] Talvez, se eu for apelativo com o Ricardo, que só viu, talvez pegue mal pro Ricardo.
[25:25 - 25:29] Mas pro Tiago, que eu sei que foi até lá, ele me deu uma outra indicação, né?
[25:30 - 25:35] A gente vai ter uma aula também mais pra frente, quando for na parte do CRM, sobre a jornada.
[25:36 - 25:42] O cara que abriu, o cara que leu, o cara que preencheu, eles estão em etapas diferentes da jornada.
[25:42 - 25:45] Ele tá te dando indicações cada vez maiores, né?
[25:46 - 25:48] Ler o e-mail é muito pouco, né?
[25:48 - 25:51] Agora, clicou e foi até a página, já é alguma coisa.
[25:51 - 25:52] Que não, o que o Tiago falou.
[25:53 - 25:55] Rolou a página, já é outra coisa.
[25:56 - 26:00] No Tag Manager, a gente vai ver que assim, eu vou ter uma landing page, né?
[26:00 - 26:02] Uma landing page vai ter um call to action nela.
[26:03 - 26:07] Eu consigo informar pro Maltic que o Tiago acessou a landing page.
[26:08 - 26:09] O Maltic faz por padrão isso.
[26:10 - 26:15] Eu consigo informar pro Maltic que o Tiago rolou a página, já é mais alguma coisa.
[26:15 - 26:16] Porque tem gente que só abre e sai.
[26:17 - 26:23] Mas eu posso também usar o Tag Manager pra mostrar, assim, pra informar que o Tiago viu o call to action.
[26:24 - 26:25] O que é totalmente diferente.
[26:25 - 26:31] Então, se o cara que chegou e viu o call to action, esse cara aí, eu até posso mandar um e-mail imediato pra ele.
[26:31 - 26:33] Eu posso ser mais agressivo com ele.
[26:34 - 26:35] Ô Tiago, tudo bom?
[26:35 - 26:40] Olha, eu vi que você se interessou pelo nosso material.
[26:40 - 26:42] Você não quer se inscrever hoje ainda?
[26:42 - 26:44] Porque assim, ele foi até um lugar ali.
[26:45 - 26:50] Talvez aquele cara que só abriu, se eu fizer isso pra ele, porque ele não me deu nenhuma dedicação.
[26:50 - 26:51] Ele só abriu.
[26:52 - 26:54] Se eu mandar isso pra ele, pega mal.
[26:55 - 27:04] Então, é muito bom, pessoal, eu ter esses contadores aqui, esses esquemas aqui, porque me ajuda muito na questão de você poder medir o engajamento.
[27:04 - 27:08] Então, não só as páginas visitadas, como também a sessão.
[27:09 - 27:11] No caso do e-mail, não só a abertura, como o clique.
[27:12 - 27:14] Então, é importante isso aí, tá, gente?
[27:15 - 27:17] Essa sessão é só número de sessões.
[27:17 - 27:19] Ela não captura o tempo de sessão, não, né?
[27:19 - 27:20] O tempo, não.
[27:21 - 27:22] O Maltic registra, viu?
[27:22 - 27:23] O tempo de sessão.
[27:23 - 27:29] Mas ele ainda não tem uma opção aqui da gente poder filtrar.
[27:29 - 27:32] Mas ele registra o tempo na página também.
[27:33 - 27:34] Dá pra buscar pelo N8N, não?
[27:36 - 27:38] Dá pra fazer um SQL no banco.
[27:39 - 27:42] Pelo N8N, eu vou ir direto no banco e buscar isso aí.
[27:42 - 27:44] Até no curso, eu vou mostrar isso aí.
[27:44 - 27:50] Como que eu pego informações do banco do Maltic e devolvo pro Maltic através de segmento, por exemplo.
[27:50 - 27:51] Mas sem os fios que estão aqui.
[27:51 - 27:54] Eu vou montar um SQL lá no N8N.
[27:55 - 27:58] Vou fazer um SQL maluco lá e vai me retornar X contatos.
[27:58 - 28:00] Eu vou vir pela API e vou pôr no segmento.
[28:01 - 28:04] Então, assim, eu falei, o Maltic é uma maravilha.
[28:04 - 28:08] Porque, assim, hoje ele não tem tanta opção na interface.
[28:08 - 28:13] Eles mexem em muita coisa, acaba esquecendo um pouquinho isso daqui.
[28:13 - 28:18] Mas tem muita coisa no banco do Maltic, é muita informação que você pode casar.
[28:21 - 28:21] Desculpa.
[28:22 - 28:23] Não, pode falar.
[28:24 - 28:31] É porque quando a gente começa a trabalhar com as estratégias mais fortes, mais pensadas, mais planejadas mesmo.
[28:31 - 28:36] Por exemplo, a minha redatora faz o conteúdo pra eu poder disponibilizar pro meu cliente.
[28:36 - 28:40] E ela sabe, olha, esse conteúdo aqui, ele dá mais ou menos três minutos de leitura.
[28:40 - 28:41] Cinco minutos de leitura.
[28:42 - 28:55] Então, eu tendo essa métrica e conseguindo buscar isso no Maltic ou em qualquer outro canto, de quanto tempo o cara ficou em determinado URL, eu sei o quão que essa pessoa tá interessada naquela situação, naquele tema, né?
[28:55 - 28:59] É, e assim, a contagem de sessões, né?
[28:59 - 29:04] Então, você vai ter um lead que ele até converte, mas ele navegou pouco.
[29:04 - 29:05] Tem gente que é assim.
[29:05 - 29:10] E você vai ter aquele cara que navega, navega, navega e você vai perceber que demora muito mais pra ele converter.
[29:11 - 29:17] Então, é bom você ter uma métrica da sua base, como que tá, qual que é a porcentagem maior aí.
[29:18 - 29:20] Qual que é o nível de consciência deles, né?
[29:20 - 29:25] Os que navegam pouco e convertem rápido ou os que demoram mais pra converter, entendeu?
[29:25 - 29:33] Porque, assim, eu vou tá colhendo a informação da sessão e aí eu conto lá, ó, eu tenho esses leads aqui que converteram.
[29:33 - 29:35] Vamos fazer uma estatística de conversão?
[29:36 - 29:37] Quantos por cento teve uma?
[29:37 - 29:38] Quantos por cento teve duas?
[29:38 - 29:39] Quantos por cento teve dez?
[29:39 - 29:40] Quantos por cento teve vinte?
[29:41 - 29:41] Entendeu?
[29:41 - 29:43] Aí você vai conseguir enxergar.
[29:43 - 29:45] Nossa, a minha base, ela demora muito pra converter.
[29:46 - 29:49] Então, não adianta eu lançar um curso relâmpago que eles não vão comprar.
[29:49 - 29:54] Mas, assim, é legal porque o Maltic tá acumulando informação pra mim, ele tá salvando lá pra mim.
[29:54 - 30:00] Eu não tenho como acessar isso pela interface aqui, mas eu tenho como ir no banco lá e buscar isso, né?
[30:00 - 30:02] Que vai ser a parte do MetaBase do curso, né?
[30:02 - 30:04] Onde a gente vai mostrar como é que você pode explorar melhor.
[30:05 - 30:08] Mas aqui já tem bastante coisa, né?
[30:08 - 30:12] Mas, assim, entenda que o banco do Maltic tem uma infinidade ainda, né?
[30:13 - 30:14] De opções aqui.
[30:15 - 30:16] Maravilha, cara. Valeu.
[30:16 - 30:21] Pessoal, pegar aqui, então, essa questão do número, de campos numéricos, segmentos com número,
[30:21 - 30:27] de eu poder usar não só campos do Maltic, mas também essas duas opções aqui, né?
[30:28 - 30:29] As três opções, né?
[30:29 - 30:36] O URL visitado, seção de página e contagem de e-mails, que o Maltic calcula em tempo real pra mim e aplica o filtro.
[30:37 - 30:37] Beleza?
[30:40 - 30:42] Vamos pro próximo.
[30:43 - 30:44] O nosso próprio amigo aqui, ó.
[30:45 - 30:45] Que é...
[30:45 - 30:47] Vou pegar o outro que é o...
[30:47 - 30:48] Esses daqui, né?
[30:49 - 30:50] Então, o que acontece, pessoal?
[30:51 - 30:55] O Maltic, em relação à data, também é muito poderoso.
[30:55 - 30:56] Muito poderoso, assim.
[30:56 - 30:59] É uma coisa que a gente tem que tirar o chapéu pra ele.
[30:59 - 31:02] A gente tem que criticar, a gente tem que elogiar, a gente tem que elogiar, né?
[31:02 - 31:05] Mas, assim, em relação à data, é muito legal.
[31:05 - 31:06] Porque, que nem a gente tá conversando aqui, né?
[31:06 - 31:07] Em relação ao engajamento.
[31:08 - 31:09] A data tem tudo a ver.
[31:10 - 31:13] Então, por exemplo, lá o custódio teve 50 sessões.
[31:14 - 31:15] Ele teve 100 page hits.
[31:16 - 31:17] Só que faz um ano isso.
[31:18 - 31:19] Aí já é outra história.
[31:19 - 31:21] Como é que eu vou vender um curso pro custódio?
[31:22 - 31:23] Faz um ano que ele conversa.
[31:23 - 31:26] Lá atrás, ele teve ativo na base.
[31:26 - 31:27] Hoje, ele não tá mais.
[31:28 - 31:31] Então, quando eu vou pensar em segmentação, pessoal.
[31:31 - 31:33] Eu vou pensar em montar um grupo.
[31:33 - 31:38] A data, o campus do tipo data, eles são importantes, né?
[31:38 - 31:42] Não só os campos que eu posso criar no Maltic, mas esses daqui.
[31:43 - 31:45] Esses sete campos aqui, ó.
[31:45 - 31:45] Aqui o Maltic.
[31:45 - 31:46] Sete campos não, né?
[31:46 - 31:48] Sete opções que ele oferece.
[31:49 - 31:50] Automaticamente pra mim.
[31:51 - 31:52] Então, olha só.
[31:53 - 31:54] Uma opção que eu tenho aqui, ó.
[31:54 - 31:56] É o data adicionada.
[31:57 - 32:02] O adicionado é assim que o Maltic faz o primeiro registro desse contato aí.
[32:02 - 32:03] Então, sim.
[32:03 - 32:04] Ele ainda é um anônimo.
[32:04 - 32:07] Ele acessou a primeira vez o meu site.
[32:08 - 32:10] É o que o Maltic chama de adicionado.
[32:10 - 32:13] Então, foi o primeiro ponto de contato que ele teve com o meu conteúdo.
[32:14 - 32:19] Em algum momento, esse cara vai preencher um formulário pra baixar um e-book.
[32:19 - 32:24] A Débora montou um conteúdo legal lá e quer disponibilizar pra ele através de um formulário, né?
[32:24 - 32:25] A gente chama de portão, né?
[32:25 - 32:30] Ele tem que passar pelo portão ali pra poder consumir um conteúdo.
[32:31 - 32:33] E aí, vai ser o data identificado.
[32:33 - 32:38] Ou seja, a primeira vez que ele preencheu esse formulário pra mim e informou os dados dele.
[32:39 - 32:40] É a primeira, tá, gente?
[32:40 - 32:42] Luiz, o cara preencheu dez vezes o formulário.
[32:43 - 32:45] O identificado vai ser sempre a primeira.
[32:45 - 32:51] O Maltic não modifica esse dado aqui nos próximos envios e formulários.
[32:51 - 32:52] É sempre o primeiro.
[32:52 - 32:55] Então, eu vou saber o dia que ele entrou como anônimo.
[32:55 - 32:59] O Maltic começou a rastrear esse cara pra mim ainda como anônimo, né?
[33:00 - 33:02] Através do tracking, através do cookie.
[33:02 - 33:05] Esse cara, como eu falei pra vocês, né?
[33:05 - 33:08] Eu não gosto do termo, mas ele mordeu lá a isca.
[33:08 - 33:10] Então, ele caiu no artigo da Débora.
[33:10 - 33:12] Falou, nossa, legal pra caramba esse artigo da Débora aqui.
[33:13 - 33:15] E aí, ela pôs lá um formuláriozinho pra falar pra ele.
[33:15 - 33:17] Olha, quer receber mais por e-mail?
[33:18 - 33:21] Ou então, acesse aqui um conteúdo exclusivo, né?
[33:21 - 33:23] Eu vou preencher nesse formulário aqui.
[33:23 - 33:25] Você vai receber um e-book, por exemplo.
[33:25 - 33:26] É o identificado.
[33:26 - 33:29] Então, eu vou falar, opa, agora eu sei quem que é esse cara.
[33:29 - 33:30] Esse cara aqui é o Luiz.
[33:31 - 33:31] Certo, pessoal?
[33:31 - 33:34] Então, eu tenho esses dois campos que são nativos do Maltic.
[33:35 - 33:38] Além disso, eu tenho o modificado.
[33:38 - 33:42] Que foi a última vez que esse cara me informou alguma coisa.
[33:43 - 33:44] Que também é importante, né?
[33:45 - 33:47] Então, imagina que eu tenha o custódio.
[33:47 - 33:50] Vamos supor assim, eu vou contar um caso meu pra vocês, né?
[33:50 - 33:54] Ao longo do último ano, eu mudei duas vezes o telefone.
[33:54 - 33:56] Porque eu uso dois chips no meu celular.
[33:57 - 33:58] Eu tenho dois chips no celular.
[33:59 - 34:01] E aí, eu acabo usando mais um chip do que o outro.
[34:02 - 34:04] E aí, como eu não tinha plano no outro, né?
[34:04 - 34:07] Eu usava só pra ligação local aqui.
[34:07 - 34:09] Eu não paguei e perdi o chip.
[34:09 - 34:10] Você fez duas vezes comigo.
[34:11 - 34:13] Então, se nesse um ano,
[34:14 - 34:15] Quem foi mandar um SMS pra mim,
[34:16 - 34:17] Não conseguiu mandar mais.
[34:18 - 34:19] Ele ficou pra trás aí, entendeu?
[34:20 - 34:22] Teve uma outra vez também que eu quebrei o chipzinho
[34:22 - 34:23] E eu não quis fazer a portabilidade do número.
[34:23 - 34:24] Eu troquei o número também.
[34:24 - 34:27] Então, foram três vezes que eu troquei de número do telefone.
[34:27 - 34:29] Eu sou um péssimo lead
[34:29 - 34:32] Pra quem vai mandar o WhatsApp ou o SMS.
[34:33 - 34:35] Mas assim, eu consigo pesquisar
[34:35 - 34:38] Quem faz algum tempo que não me informa nada.
[34:39 - 34:41] Então, vamos supor que eu quero montar uma campanha
[34:41 - 34:45] De aquecimento aí, de reaquecimento da base.
[34:46 - 34:49] E eu vou montar um material legal, né?
[34:49 - 34:51] Vou montar um e-book interessante.
[34:51 - 34:52] Lembra sempre, pessoal.
[34:52 - 34:53] É uma troca, né?
[34:53 - 34:56] Você dá seus dados em troca de algo de valor.
[34:57 - 34:59] Então, vamos dizer assim.
[34:59 - 35:01] Um artigão no blog é uma coisa de valor.
[35:01 - 35:03] Eu posso pôr esse artigão no blog
[35:03 - 35:06] A Débora bateu lá um artigo com 10 mil palavras, por exemplo.
[35:07 - 35:08] Eu posso falar assim.
[35:08 - 35:10] Isso aqui não vai ficar público, por exemplo.
[35:10 - 35:13] Isso aqui vai ser só pra quem preencher esse meu formulário aqui.
[35:14 - 35:15] Então, oculto do Google.
[35:15 - 35:19] Eu deixo a página com uma URL diferente pra ninguém adivinhar ela.
[35:19 - 35:21] Então, só vai acessar por aquele formulário ali.
[35:21 - 35:22] O caminho é mais fácil, né?
[35:23 - 35:25] Então, assim, eu consigo saber.
[35:25 - 35:26] Olha, eu vou montar um e-mail aqui.
[35:26 - 35:27] Vou encanear pra minha base.
[35:27 - 35:29] Eu vou pedir o nome, o telefone.
[35:30 - 35:32] Já vem autocompletado, né?
[35:32 - 35:34] Porque o Maltik permite você fazer esse formulário autocompletado.
[35:34 - 35:35] Já vem tudo preenchido.
[35:36 - 35:37] O cara vai bater o olho e vai falar.
[35:37 - 35:38] Opa, meu telefone mudou.
[35:39 - 35:41] Ele vai lá e arruma o telefone pra mim.
[35:41 - 35:43] O Maltik salva aqui, ó.
[35:43 - 35:44] Data modificada.
[35:45 - 35:47] Então, eu consigo saber qual foi...
[35:47 - 35:49] Quando o Maltik identificou pela primeira vez.
[35:50 - 35:53] Qual foi a data onde a pessoa se identificou.
[35:54 - 35:56] E qual foi a última vez que ele atualizou os próprios dados.
[35:57 - 36:00] Isso aí é fantástico pra quem quer manter...
[36:00 - 36:02] Que é o caso aqui do Ricardo, né?
[36:03 - 36:05] Quer manter uma base de alunos, por exemplo, que mudou os dados.
[36:06 - 36:08] Você consegue fazer uma campanha recorrente.
[36:08 - 36:10] Então, a cada seis meses...
[36:10 - 36:13] Fez seis meses que o Luiz modificou os dados dele.
[36:14 - 36:15] Eu vou mandar um e-mail...
[36:15 - 36:16] Eu vou fazer uma campanha com o Luiz.
[36:16 - 36:17] Fala, Luiz, olha só.
[36:17 - 36:20] Pra manter a nossa comunicação sempre ativa e sem ruído, sem erro.
[36:20 - 36:24] Eu preciso que você revise os seus dados aqui com a PowerTik.
[36:25 - 36:30] Clica aqui caso você tenha mudado de endereço, mudado de telefone.
[36:30 - 36:32] Ou você queira atualizar alguma outra informação.
[36:32 - 36:33] Entendeu?
[36:33 - 36:35] E assim, se o cara falasse...
[36:35 - 36:36] Ah, não mudou nada, ele ignora.
[36:36 - 36:39] Beleza, mas eu tô dando a opção pra ele se atualizar.
[36:40 - 36:42] Então, é uma questão interessante do Maltik isso aqui.
[36:43 - 36:44] Certo, pessoal?
[36:44 - 36:45] Pegaram essa parte aqui?
[36:47 - 36:48] E tem isso aqui, né?
[36:48 - 36:50] Que esse aqui é o bichão mesmo, né?
[36:50 - 36:52] Esse aqui é o data da última atividade.
[36:53 - 36:56] Foi a última vez que o Maltik viu esse cara.
[36:57 - 37:00] Seja num e-mail, num formulário, no tracking.
[37:01 - 37:03] Assim, é a última vez que essa pessoa passou por aqui.
[37:04 - 37:07] Então, também é um campo muito legal, né?
[37:08 - 37:12] Então, eu sei quando que o Maltik registrou ele a primeira vez.
[37:12 - 37:14] Eu sei quando o cara converteu.
[37:15 - 37:18] Eu sei qual foi a última vez que ele me informou alguma coisa.
[37:18 - 37:21] Eu também sei qual foi a última vez que ele entrou em...
[37:21 - 37:24] Algum conteúdo meu entrou em contato com ele.
[37:24 - 37:28] Seja por um page hit, por um e-mail aberto, um formulário preenchido, um ativo que ele baixou.
[37:29 - 37:35] Então, esses quatro aqui, pessoal, são campos do Maltik e são fantásticos, né?
[37:35 - 37:39] Isso aqui ajuda muito mesmo o nosso dia a dia, né?
[37:39 - 37:41] E funciona muito bem isso aqui no mundo do Maltik.
[37:41 - 37:43] Funciona muito bem mesmo, né?
[37:43 - 37:49] Acho que quem já usa Maltik aqui tem contato com algum desses quatro campos aqui, porque ajuda mesmo, né?
[37:51 - 37:56] Alguma pergunta, pessoal, em relação a esses quatro campos aqui, antes da gente passar para os próximos três campos?
[37:57 - 38:02] O data adicionada é quando ele preenche o formulário.
[38:03 - 38:06] Não, o identificada é quando ele preenche o formulário.
[38:06 - 38:11] O adicionado aqui é quando ele está lá, mas...
[38:11 - 38:13] Você não sabe que é ele ainda.
[38:14 - 38:14] Ah, tá.
[38:15 - 38:15] Entendeu?
[38:15 - 38:20] Isso, é quando ele está navegando ainda sem a gente saber quem que é, entendeu?
[38:20 - 38:21] Entendi.
[38:23 - 38:24] O anônimo, no caso aí, né, Luiz?
[38:24 - 38:25] O anônimo, isso.
[38:25 - 38:28] O anônimo, ele vai ter o adicionado preenchido, entendeu?
[38:29 - 38:30] Ele não vai ter o identificado ainda.
[38:33 - 38:34] Beleza, pessoal?
[38:34 - 38:34] Isso aqui?
[38:35 - 38:39] E aí, ó, eu tenho mais três campos que são campos calculados, né?
[38:39 - 38:42] Naquele mesmo esquema lá dos campos numéricos de pontuação, né?
[38:43 - 38:46] Então, assim, é...
[38:46 - 38:47] Como é que eu vou dizer para vocês, assim?
[38:48 - 38:50] Isso aqui é em tempo real, né?
[38:50 - 38:51] Então, por exemplo, ó.
[38:51 - 38:53] Data de envio do e-mail.
[38:53 - 38:57] Eu posso vir aqui e escolher esse campo e falar assim, ó, Maldi,
[38:57 - 39:03] eu quero que se você segmente contatos que receberam o e-mail entre o dia 1º de abril e 30º de abril.
[39:04 - 39:09] Ou então, eu quero saber quem são as pessoas que receberam o e-mail na última Black Friday.
[39:09 - 39:10] Por exemplo.
[39:10 - 39:11] Acontece muito isso, gente.
[39:11 - 39:17] O cara faz um cupom na Black Friday e em dezembro ele ainda quer utilizar aquele cupom.
[39:17 - 39:18] Ele está valendo ainda, né?
[39:18 - 39:25] Então, ele quer saber quem que recebeu e-mails no período para pegar só aquela faixa de leads ali.
[39:26 - 39:29] Quem não recebeu o e-mail naquela faixa de período, ele faz outra campanha.
[39:30 - 39:32] Mas, às vezes, você quer saber quem recebeu aquilo.
[39:32 - 39:40] Por exemplo, ó, eu montei um segmento de quem recebeu o e-mail da aula passada, da semana passada, e não abriu.
[39:41 - 39:42] Mandei outro e-mail hoje, entendeu?
[39:43 - 39:44] Então, assim, eu consegui ir num grupo.
[39:45 - 39:45] Por quê?
[39:45 - 39:49] Porque vocês que estão aqui, vocês que estão aqui, vocês entraram no grupo, né?
[39:49 - 39:51] Então, eu quero saber quem que eu mandei e que não entrou no grupo.
[39:52 - 39:56] Então, é uma maneira que você tem de buscar por data isso daí.
[39:56 - 39:59] Porque, às vezes, você fala, ah, Luiz, eu poderia pegar o e-mail?
[39:59 - 40:01] Poderia, mas, assim, por data é melhor.
[40:01 - 40:04] Porque, às vezes, eu mando tanto e-mail que é mais fácil filtrar um range de data, né?
[40:05 - 40:09] Então, assim, isso aqui é legal pra caramba também você poder utilizar, né?
[40:09 - 40:11] Quando foi que você mandou o e-mail para um contato?
[40:12 - 40:16] E aí, ó, eu também tenho aqui, ó, a questão de leitura de e-mail.
[40:17 - 40:22] Por exemplo, qual foi a última vez que a Rose leu um e-mail que eu mandei?
[40:23 - 40:28] Então, eu posso falar assim, ó, Luiz, eu sei que eu mandei e-mail para a Rose nesse ano, certo?
[40:28 - 40:30] Então, eu sei que eu mandei e-mail para a Rose esse ano.
[40:31 - 40:32] Mas eu posso fazer o contrário.
[40:32 - 40:36] Eu posso fazer assim, beleza, eu mandei e-mail para a Rose esse ano,
[40:36 - 40:38] mas eu quero saber se a Rose leu algum e-mail meu esse ano.
[40:39 - 40:43] Então, é uma outra configuração, né?
[40:44 - 40:48] Um caso que eu já usei do campo enviado e lido é o seguinte,
[40:48 - 40:54] eu quero todo mundo, né, que não lê o e-mail meu ano passado.
[40:55 - 40:59] Porém, isso eu não mandei e-mail para o cara, entendeu?
[40:59 - 41:01] Então, assim, ó, às vezes você quer usar essa questão,
[41:01 - 41:04] beleza, assim, ó, eu quero saber quando que eu leu,
[41:04 - 41:07] quando que a pessoa leu o e-mail e quando que o e-mail foi mandado, né?
[41:07 - 41:09] Então, dá para segmentar isso daí.
[41:10 - 41:13] E além dos dois e-mail, né, quando você mandou o e-mail,
[41:13 - 41:17] quando a pessoa leu o e-mail, também tem quando ela visitou a página, né?
[41:18 - 41:23] Então, assim, ah, Luiz, eu quero saber todo mundo que visitou meu site na semana passada.
[41:24 - 41:26] Ah, Luiz, uma semana antes você entra? Não.
[41:26 - 41:28] Quem visitou hoje entra? Não.
[41:28 - 41:30] Eu quero saber só quem visitou semana passada.
[41:31 - 41:34] Então, com esses três campos aqui, que são campos calculados, né,
[41:34 - 41:40] você consegue saber essas informações aí de interação do contato, né,
[41:40 - 41:43] que também abre muita possibilidade.
[41:43 - 41:47] Pega o caso, por exemplo, do Ricardo, né, que tem o LMS, tem o e-learning dele.
[41:47 - 41:52] Ele vai e fala assim, ah, Luiz, eu quero saber quem faz 15 dias que não entra na minha base.
[41:53 - 41:56] É por aqui, ó, data da visa do URL, né, 15 dias.
[41:57 - 42:01] Então, assim, é uma questão interessante de você abordar, né,
[42:01 - 42:04] você poder ver quando o contato executou alguma coisa
[42:04 - 42:07] e você poder filtrar esses contatos e fazer alguma outra coisa com eles.
[42:08 - 42:10] Então, imagina que uma campanha de Black Friday,
[42:10 - 42:12] você fala assim, ah, Luiz, é janeiro.
[42:13 - 42:17] Eu quero pegar todo mundo que recebeu as minhas comunicações ano passado
[42:17 - 42:20] e que leram as minhas comunicações da Black Friday
[42:20 - 42:24] e que, sei lá, que visitou a página da Black Friday,
[42:25 - 42:26] mas que não comprou nada.
[42:27 - 42:30] Então, eu consigo segmentar essa turma aí em janeiro
[42:30 - 42:33] fazer uma campanha específica para eles, né,
[42:33 - 42:35] uma campanha específica para esse pessoal
[42:35 - 42:37] que recebeu a comunicação e engajou.
[42:38 - 42:40] Aquele que não engajou, eu não vou...
[42:40 - 42:42] Até, pessoal, para quem quer trabalhar com gamificação,
[42:43 - 42:44] quer fazer alguma coisa desse tipo, né,
[42:44 - 42:46] então, às vezes, a pessoa não compra no mês
[42:46 - 42:48] porque o cartão lá...
[42:48 - 42:50] É muito comum fazer isso no Black Friday, né,
[42:50 - 42:51] ela não compra no Black Friday
[42:51 - 42:54] porque o cartão dela já morreu já em outras compras,
[42:55 - 42:59] mas talvez em dezembro você vai ter a questão do final de ano, né,
[42:59 - 43:01] mas em janeiro, às vezes, você vende, né,
[43:01 - 43:02] em janeiro, fevereiro,
[43:02 - 43:05] você consegue fazer uma venda que é do Black Friday, né,
[43:05 - 43:07] porque o cartão do cara já deu uma aliviada.
[43:08 - 43:09] Então, assim, já é...
[43:09 - 43:11] Tem gente que usa essa estratégia, né,
[43:11 - 43:12] faz o Black Friday,
[43:12 - 43:15] mas vai reaproveitando aquilo ali por muito tempo ainda.
[43:16 - 43:17] E não só o Black Friday, né,
[43:17 - 43:19] qualquer ação de marketing que você fizer,
[43:19 - 43:21] dá para você poder reciclar ela, né,
[43:21 - 43:22] de alguma maneira.
[43:24 - 43:24] Beleza, pessoal?
[43:24 - 43:25] Essa questão aqui, então?
[43:26 - 43:28] Vou mostrar alguns truques para vocês aqui
[43:28 - 43:30] na parte de segmentação.
[43:31 - 43:32] Então, olha só,
[43:32 - 43:33] um campo data,
[43:34 - 43:36] eu tenho duas maneiras de trabalhar com ele.
[43:37 - 43:40] Datas fixas e datas relativas.
[43:41 - 43:43] Tem até um artigão no nosso blog também
[43:43 - 43:45] que fala sobre datas relativas no Maltic.
[43:46 - 43:47] Data fixa é o seguinte, ó,
[43:47 - 43:48] eu quero, por exemplo,
[43:48 - 43:49] data da última atividade.
[43:50 - 43:51] Eu quero vir aqui, ó,
[43:51 - 43:52] e pegar todo mundo
[43:52 - 43:54] que navegou no meu site
[43:54 - 43:57] no dia 1º do sete, aqui, ó.
[43:58 - 43:59] Especificamente nesse dia.
[43:59 - 44:01] Quem navegou dia 2
[44:01 - 44:02] não vai segmentar,
[44:02 - 44:03] quem navegou no dia 30
[44:03 - 44:04] não vai segmentar.
[44:05 - 44:05] Eu quero saber
[44:05 - 44:08] quem navegou no dia 1º do sete.
[44:08 - 44:08] Beleza?
[44:09 - 44:09] Essa parte aqui.
[44:11 - 44:12] Usando o igual.
[44:13 - 44:14] Ou o diferente.
[44:14 - 44:16] Ou seja, eu quero quem navegou
[44:16 - 44:17] em qualquer dia.
[44:17 - 44:19] Mas se o cara abriu o meu site
[44:19 - 44:20] na sexta-feira passada,
[44:21 - 44:22] eu não quero saber dele.
[44:24 - 44:26] Então, é um outro tipo de segmento.
[44:26 - 44:27] Então, eu quero pegar todo mundo
[44:27 - 44:29] com exceção daqueles que fizeram aquilo.
[44:29 - 44:30] Então, imagina o seguinte,
[44:30 - 44:31] eu coloquei um banner
[44:31 - 44:34] no site da PowerTik ali,
[44:34 - 44:35] no nosso sistema, né,
[44:35 - 44:37] com as aulas ali, né,
[44:37 - 44:38] os links das aulas.
[44:39 - 44:40] E eu quero pegar todo mundo
[44:40 - 44:41] que não navegou no meu site
[44:41 - 44:42] no dia que eu coloquei o banner.
[44:43 - 44:44] Então, é um segmento
[44:44 - 44:45] que você pode fazer.
[44:46 - 44:47] Porém, essa data aqui, ó,
[44:48 - 44:49] ela está fixa.
[44:49 - 44:50] Então, eu vim aqui, ó,
[44:50 - 44:52] eu escolhi no calendário.
[44:52 - 44:53] Então, isso aqui
[44:53 - 44:54] é o que a gente chama
[44:54 - 44:55] de datas fixas, né?
[44:55 - 44:57] Você pode fazer aqui, ó,
[44:57 - 44:58] maior que...
[44:58 - 45:00] Ah, eu quero pegar todo mundo
[45:00 - 45:02] que navegou no meu site
[45:02 - 45:04] maior do que...
[45:04 - 45:04] Aqui, ó,
[45:04 - 45:05] vou pegar meia-noite aqui, ó.
[45:06 - 45:08] Ou seja, nesse mês, ó.
[45:08 - 45:09] Todo mundo que navegou
[45:09 - 45:09] no meu site,
[45:09 - 45:11] que teve uma atividade comigo
[45:11 - 45:12] nesse mês.
[45:13 - 45:14] Então, é perfeitamente
[45:14 - 45:14] vim aqui, ó, julho,
[45:14 - 45:15] ó, 4 de julho.
[45:16 - 45:18] Então, todo mundo que navegou
[45:18 - 45:20] do dia 1º para cá.
[45:21 - 45:22] Todo mundo que navegou
[45:22 - 45:25] do dia 1º para trás.
[45:25 - 45:27] Então, quem navegou em julho,
[45:27 - 45:27] eu não quero.
[45:28 - 45:29] Eu só quero quem navegou
[45:29 - 45:31] até o mês passado.
[45:31 - 45:32] Então, eu vou usar o menor.
[45:33 - 45:35] A data continua sendo fixa, tá, gente?
[45:35 - 45:37] Então, vai continuar sendo julho aqui.
[45:38 - 45:41] A opção do maior, maior, igual, né?
[45:41 - 45:44] Então, o maior, igual vai incluir o dia 1.
[45:44 - 45:47] Menor, maior, vai excluir o dia 1.
[45:47 - 45:48] Vai ser a partir do dia 2, né?
[45:49 - 45:50] Menor, igual, mesma coisa, tá?
[45:52 - 45:52] Vazio.
[45:53 - 45:55] Muito importante também vazio.
[45:56 - 45:58] No Malti, pessoal,
[45:58 - 46:00] alguma coisa o cara tem.
[46:01 - 46:02] Se ele preencheu um formulário,
[46:02 - 46:03] vai ter atividade.
[46:03 - 46:05] Se ele abriu o e-mail,
[46:05 - 46:06] ele vai ter atividade.
[46:06 - 46:07] Se ele navegou no seu site,
[46:07 - 46:08] ele vai ter atividade.
[46:09 - 46:10] O que acontece?
[46:11 - 46:12] No mundo do Malti,
[46:12 - 46:13] como o Malti é um sistema
[46:13 - 46:15] muito rastreável,
[46:16 - 46:18] uma pessoa que a última atividade dela
[46:18 - 46:19] está vazia,
[46:20 - 46:22] possivelmente é um bounce,
[46:22 - 46:24] é um contato que não vai existir,
[46:24 - 46:26] ou é um spantrap, né?
[46:26 - 46:28] Quando for lá a aula de entregabilidade,
[46:28 - 46:29] ele vai conhecer um pouco melhor o spantrap.
[46:30 - 46:32] O spantrap é uma armadilhazinha
[46:32 - 46:33] que os provedores espalham por aí
[46:33 - 46:35] para quem gosta de passar robozinho
[46:35 - 46:37] e pegar e montar a lista
[46:37 - 46:38] e fala assim,
[46:38 - 46:40] ah, o Luiz está mandando e-mail
[46:40 - 46:42] para esse josei.gmail.com aqui,
[46:43 - 46:43] só que o Luiz não sabe
[46:43 - 46:45] que esse josei.gmail é uma armadilha
[46:45 - 46:47] que eu, Gmail, criei
[46:47 - 46:48] para pegar os caras
[46:48 - 46:50] que ficam pegando listinho por aí.
[46:51 - 46:53] Então, os provedores fazem isso
[46:53 - 46:55] para poder conhecer um pouco melhor
[46:55 - 46:59] a sua, ele chama de higienização da base, né?
[46:59 - 47:00] Então, pessoal,
[47:00 - 47:02] o contato que está na sua base
[47:02 - 47:03] há um tempinho já,
[47:03 - 47:04] uma semana, duas semanas,
[47:05 - 47:07] e que não tem data de atividade,
[47:08 - 47:09] possivelmente é um spantrap.
[47:10 - 47:11] Ainda mais se você manda muito e-mail,
[47:12 - 47:14] se você faz bastante web, né?
[47:14 - 47:15] Ou um e-book.
[47:15 - 47:17] Ah, Luiz, eu filtrei aqui, ó,
[47:17 - 47:21] deu X contatos com a vazia, né?
[47:21 - 47:22] A última atividade.
[47:22 - 47:24] Esses caras aí, possivelmente,
[47:24 - 47:26] são um problema, né?
[47:26 - 47:28] Então, é interessante pegar isso daqui,
[47:28 - 47:30] porque é impossível você ter um contato
[47:30 - 47:30] na sua base,
[47:31 - 47:33] a não ser que você não faça nada, né?
[47:33 - 47:34] Mas se você manda e-mail,
[47:34 - 47:35] se você tem o tracking,
[47:36 - 47:38] se você tem o formulário,
[47:38 - 47:39] é impossível ter um cara ali
[47:39 - 47:40] que não fez nada,
[47:40 - 47:41] ele não abriu nada,
[47:41 - 47:42] ele não enviou nada
[47:42 - 47:44] e ele não leu nada, assim, sabe?
[47:44 - 47:46] Ele não visitou nada, assim.
[47:46 - 47:48] Esse cara aí, possivelmente,
[47:48 - 47:49] é um spantrap.
[47:49 - 47:50] Na aula de entregabilidade,
[47:50 - 47:52] a gente vai filtrar esses caras aqui no Mautic.
[47:52 - 47:54] Tem alguns truques ali
[47:54 - 47:54] para a gente poder saber.
[47:55 - 47:56] Mas é importante saber que
[47:56 - 47:57] campo data,
[47:58 - 47:59] você pode fazer o vazio.
[48:00 - 48:02] E também é o que não está vazio, né?
[48:02 - 48:03] Então, a mesma coisa, né?
[48:03 - 48:04] Luiz, eu tenho aqui, ó,
[48:04 - 48:06] o nível 1 de engajamento.
[48:07 - 48:09] O nível 1 de engajamento
[48:09 - 48:10] é o cara que tem,
[48:11 - 48:13] pelo menos uma atividade registrada.
[48:13 - 48:14] O Mautic registrou lá
[48:14 - 48:16] que no dia 14 de fevereiro
[48:16 - 48:18] ele fez alguma coisa,
[48:18 - 48:18] entendeu?
[48:19 - 48:20] Então, já é um ponto
[48:20 - 48:21] para esse cara aí, né?
[48:21 - 48:22] Já é alguma coisa, entendeu?
[48:23 - 48:23] Agora, aquele cara
[48:23 - 48:24] que não tem nada,
[48:24 - 48:25] que está vazio mesmo,
[48:25 - 48:26] assim,
[48:26 - 48:27] ele faz um mês
[48:27 - 48:27] que está com você
[48:27 - 48:29] e está vazio
[48:29 - 48:30] a atividade dele,
[48:30 - 48:31] esse aí você já pode
[48:31 - 48:32] pôr para os canteis já.
[48:34 - 48:35] Mas isso aí é assunto
[48:35 - 48:35] de uma aula mais para frente.
[48:37 - 48:38] Pegaram aqui, pessoal,
[48:38 - 48:39] essa questão do igual,
[48:39 - 48:40] diferente, maior
[48:40 - 48:42] para campo do tipo data.
[48:46 - 48:47] Posso continuar aqui?
[48:50 - 48:51] Aí vem
[48:51 - 48:54] a questão aqui do
[48:54 - 48:55] data relativa.
[48:56 - 48:56] Então, até agora,
[48:56 - 48:58] eu vim aqui nesse campinho aqui,
[48:58 - 49:00] eu cliquei e escolhi um dia, certo?
[49:00 - 49:01] Peguei um dia fixo ali.
[49:02 - 49:03] Só que o Mautic é legal,
[49:04 - 49:05] o Mautic é amigo nosso.
[49:05 - 49:07] Ele permite que eu venha aqui
[49:07 - 49:08] e escreva,
[49:08 - 49:09] por exemplo,
[49:10 - 49:13] escreva em inglês,
[49:13 - 49:14] tem que ser em inglês,
[49:15 - 49:17] esse cara aqui,
[49:17 - 49:18] menos set day,
[49:18 - 49:19] por exemplo.
[49:20 - 49:21] É day mesmo, tá?
[49:21 - 49:22] Não é no plural.
[49:23 - 49:23] Isso aí é o quê?
[49:24 - 49:25] Lá no PHP,
[49:25 - 49:26] o PHP,
[49:26 - 49:27] ele interpreta datas
[49:27 - 49:28] no formato de data
[49:28 - 49:31] e também interpreta datas
[49:31 - 49:32] escritas em inglês.
[49:33 - 49:34] Isso aqui
[49:34 - 49:34] foi uma sacada
[49:34 - 49:36] genial dos caras do Mautic
[49:36 - 49:36] de colocar.
[49:37 - 49:38] porque imagina
[49:38 - 49:39] que eu quero pegar
[49:39 - 49:40] contatos aqui,
[49:40 - 49:40] por exemplo,
[49:40 - 49:42] que a última atividade dele
[49:42 - 49:45] foi maior
[49:45 - 49:45] ou igual
[49:45 - 49:47] a menos set day.
[49:48 - 49:48] Então,
[49:48 - 49:49] o que o Mautic faz?
[49:49 - 49:50] O que é esse segmento?
[49:50 - 49:50] Como é que vocês têm
[49:50 - 49:51] que mentalizar isso daqui?
[49:52 - 49:53] Ele pega o dia de hoje,
[49:54 - 49:54] quatro,
[49:56 - 49:56] deixa eu pegar aqui,
[49:56 - 49:57] quatro,
[49:58 - 49:59] aí ele vem
[49:59 - 49:59] um,
[49:59 - 50:00] um,
[50:00 - 50:00] dois,
[50:01 - 50:01] três,
[50:01 - 50:01] quatro,
[50:01 - 50:02] cinco,
[50:02 - 50:02] seis,
[50:02 - 50:02] sete,
[50:02 - 50:03] dia 27.
[50:04 - 50:06] Ele puxa o dia de hoje
[50:06 - 50:07] menos sete dias
[50:07 - 50:08] e faz todo mundo
[50:08 - 50:09] que navegou no site
[50:09 - 50:10] da PowerTik
[50:10 - 50:12] do dia 27 até hoje.
[50:13 - 50:14] O problema é que amanhã
[50:14 - 50:17] ele vai passar a considerar
[50:17 - 50:17] quando?
[50:18 - 50:18] Dia 28.
[50:19 - 50:20] Depois de amanhã,
[50:20 - 50:21] ele passa a considerar
[50:21 - 50:22] dia 29.
[50:22 - 50:24] isso aí automaticamente
[50:24 - 50:25] sem eu ter que vir aqui
[50:25 - 50:26] e todo dia
[50:26 - 50:27] ter que alterar
[50:27 - 50:28] esse segmento aí
[50:28 - 50:29] e mudar a data.
[50:30 - 50:30] Então,
[50:30 - 50:31] conforme os dias
[50:31 - 50:32] vão mudando,
[50:33 - 50:33] o parâmetro aqui
[50:33 - 50:34] também muda junto
[50:34 - 50:35] com os dias.
[50:35 - 50:36] Então,
[50:36 - 50:37] é menos sete
[50:37 - 50:38] automático.
[50:38 - 50:39] Amanhã vai ser menos sete
[50:39 - 50:40] e vai ser um outro dia.
[50:41 - 50:41] Pegaram, pessoal,
[50:41 - 50:42] essa questão aqui
[50:42 - 50:42] de você poder,
[50:43 - 50:44] ao invés de você fixar
[50:44 - 50:44] uma data,
[50:45 - 50:46] ele calcular ali
[50:46 - 50:48] hoje menos sete
[50:48 - 50:48] e usar essa data
[50:48 - 50:49] como parâmetro?
[50:51 - 50:51] Legal,
[50:51 - 50:52] legal.
[50:52 - 50:53] Então,
[50:53 - 50:53] assim,
[50:53 - 50:54] fica dinâmico,
[50:54 - 50:54] né?
[50:54 - 50:54] Fica dinâmico.
[50:55 - 50:55] Ah, Luiz,
[50:55 - 50:56] tem que ser sete?
[50:56 - 50:56] Não,
[50:56 - 50:57] pode ser menos 90.
[50:57 - 50:58] Então,
[50:58 - 50:59] os últimos três meses aí,
[51:00 - 51:00] ó,
[51:00 - 51:01] ele vai pegar hoje
[51:01 - 51:02] e vai tirar três meses
[51:02 - 51:03] da data,
[51:03 - 51:04] vai ver que dia
[51:04 - 51:05] que vai cair lá
[51:05 - 51:06] e vai falar assim,
[51:06 - 51:06] ó,
[51:06 - 51:09] do dia 25 de abril,
[51:09 - 51:10] sei lá,
[51:10 - 51:11] pra cá,
[51:11 - 51:12] eu quero saber
[51:12 - 51:12] quem que interagiu
[51:12 - 51:13] com a Partic,
[51:13 - 51:13] né?
[51:14 - 51:14] Então,
[51:14 - 51:15] você consegue montar
[51:15 - 51:17] um segmento
[51:17 - 51:17] de contatos
[51:17 - 51:18] mais recentes.
[51:19 - 51:20] Agora,
[51:20 - 51:21] o menor ou igual
[51:21 - 51:23] te dá uma outra visão,
[51:23 - 51:23] né?
[51:24 - 51:25] Ele vai pegar os caras
[51:25 - 51:26] que já faz um bom tempo,
[51:26 - 51:27] três meses,
[51:27 - 51:28] que não interagem
[51:28 - 51:29] com você,
[51:30 - 51:30] né?
[51:30 - 51:30] Ou o que a gente chama
[51:30 - 51:31] de lead frio,
[51:31 - 51:31] né?
[51:31 - 51:32] Aquele cara que tá esfriando.
[51:33 - 51:33] Então,
[51:33 - 51:35] aquele cara que nesse mês
[51:35 - 51:35] tá falando com você,
[51:36 - 51:37] eu vou chamar ele de quente.
[51:37 - 51:39] De zero a 30 dias,
[51:39 - 51:39] aqui ó,
[51:39 - 51:40] menos 30 dias.
[51:41 - 51:41] Então,
[51:42 - 51:42] esse cara aqui é quente,
[51:43 - 51:43] ou seja,
[51:43 - 51:45] ele faz pouco tempo aí,
[51:45 - 51:45] vai,
[51:45 - 51:48] que ele tá interagindo comigo.
[51:48 - 51:48] Esse cara,
[51:48 - 51:49] por exemplo,
[51:49 - 51:49] ele sabe,
[51:50 - 51:51] ele já sabe
[51:51 - 51:51] que existe
[51:51 - 51:52] a Universidade de Maltic,
[51:53 - 51:54] nesse período aí.
[51:55 - 51:56] Um cara que,
[51:56 - 51:56] ó,
[51:56 - 51:57] menos 60,
[51:59 - 52:01] tem dois meses
[52:01 - 52:02] que esse cara
[52:02 - 52:03] não interage comigo.
[52:04 - 52:05] Esse aí já nem sabe
[52:05 - 52:06] da Universidade de Maltic.
[52:07 - 52:07] Então,
[52:07 - 52:08] se eu fosse mandar um e-mail
[52:08 - 52:09] pra esse grupo de pessoas hoje,
[52:10 - 52:11] com certeza eu ia anunciar,
[52:11 - 52:12] eu ia anunciar pra eles
[52:12 - 52:14] a Universidade de Maltic.
[52:14 - 52:15] Agora,
[52:15 - 52:16] o cara menos 90,
[52:17 - 52:18] ele não sabe nem
[52:18 - 52:20] que saiu o Maltic 3.3,
[52:21 - 52:21] 3.3.
[52:21 - 52:22] É,
[52:22 - 52:23] ele já não pega
[52:23 - 52:25] nem o Custom Objects ainda.
[52:26 - 52:26] Então, assim,
[52:27 - 52:27] isso aqui é legal pra caramba,
[52:27 - 52:28] gente,
[52:28 - 52:29] porque você consegue observar,
[52:29 - 52:30] a sua base
[52:30 - 52:32] em grupos diferentes, né?
[52:33 - 52:33] Então,
[52:33 - 52:33] esse cara aqui,
[52:33 - 52:34] por exemplo,
[52:34 - 52:34] ele tá no momento
[52:34 - 52:37] da minha jornada ali,
[52:37 - 52:38] muito específico.
[52:39 - 52:39] Então,
[52:39 - 52:40] pra esse cara aqui,
[52:40 - 52:41] eu consigo mandar um e-mail
[52:41 - 52:42] pra ele falando
[52:42 - 52:43] de Custom Objects
[52:43 - 52:46] e de Universidade de Maltic
[52:46 - 52:47] na mesma copy,
[52:47 - 52:47] por exemplo.
[52:48 - 52:49] Vai ter um impacto
[52:49 - 52:50] maior nele.
[52:50 - 52:50] Agora,
[52:51 - 52:51] vamos supor,
[52:51 - 52:52] o cara que entrou
[52:52 - 52:53] semana passada,
[52:53 - 52:54] talvez já comprou
[52:54 - 52:55] até o curso.
[52:55 - 52:56] Eu vou mandar um e-mail
[52:56 - 52:57] pra ele falando do curso.
[52:58 - 52:59] já não cabe,
[52:59 - 53:00] entendeu?
[53:00 - 53:01] Então, assim,
[53:01 - 53:02] é legal isso aqui, né?
[53:02 - 53:03] Você poder olhar
[53:03 - 53:04] pra trás na sua base
[53:04 - 53:05] e com base
[53:05 - 53:07] nessas datas relativas aí,
[53:07 - 53:09] as pessoas vão entrando
[53:09 - 53:10] e vão saindo, né?
[53:10 - 53:11] Então,
[53:11 - 53:12] se o cara que entrou
[53:12 - 53:12] nesse segmento aqui,
[53:13 - 53:14] faz três meses
[53:14 - 53:16] que ele não tem
[53:16 - 53:16] nenhuma atividade,
[53:17 - 53:17] eu vou lá
[53:17 - 53:19] e monto um segmento
[53:19 - 53:19] e mando um e-mail
[53:19 - 53:20] pra ele.
[53:20 - 53:21] Ele lê esse e-mail.
[53:21 - 53:22] O que acontece com ele?
[53:22 - 53:24] Ele vai sair
[53:24 - 53:25] desse segmento aqui,
[53:26 - 53:27] o menor ou igual
[53:27 - 53:27] pra um caso, né?
[53:28 - 53:29] Ele vai sair
[53:29 - 53:30] porque agora
[53:30 - 53:32] a data de interação dele
[53:32 - 53:33] passou pro dia de hoje.
[53:34 - 53:36] E eu tô pedindo aqui,
[53:36 - 53:36] gente,
[53:36 - 53:38] que faz mais de três meses
[53:38 - 53:38] que ele interage.
[53:39 - 53:39] Então,
[53:39 - 53:40] eu mandei um e-mail
[53:40 - 53:40] pra ele hoje,
[53:40 - 53:41] ele abriu,
[53:41 - 53:42] ele vai sair desse segmento
[53:42 - 53:42] meu aqui.
[53:43 - 53:44] Ele deixa de ser
[53:44 - 53:45] um lead frio
[53:45 - 53:46] e pode passar
[53:46 - 53:46] a ser um lead
[53:46 - 53:47] de quem de novo.
[53:47 - 53:48] Pelo menos
[53:48 - 53:48] um lead recente,
[53:49 - 53:50] alguém que tá
[53:50 - 53:51] inteirado
[53:51 - 53:52] nos últimos assuntos
[53:52 - 53:53] que a gente tá falando, né?
[53:54 - 53:54] Então,
[53:54 - 53:55] isso aqui é legal, gente.
[53:55 - 53:56] Isso aqui é a mão na roda.
[53:56 - 53:58] É uma informação
[53:58 - 53:59] muito valiosa.
[54:00 - 54:00] Luiz.
[54:01 - 54:01] Oi?
[54:02 - 54:03] O segmento hoje
[54:03 - 54:04] é em português mesmo
[54:04 - 54:05] ou você pode dar em inglês também?
[54:06 - 54:07] Aqui você pode pôr
[54:07 - 54:07] today.
[54:08 - 54:09] Today, né?
[54:09 - 54:10] Ah, já,
[54:10 - 54:10] é verdade.
[54:11 - 54:11] Today.
[54:11 - 54:13] Ah, ele pega hoje.
[54:13 - 54:13] Yesterday,
[54:13 - 54:14] tomorrow,
[54:14 - 54:14] entendeu?
[54:15 - 54:16] E também eu posso
[54:16 - 54:17] pôr aqui, pessoal,
[54:17 - 54:19] data pra frente, né?
[54:19 - 54:20] Então, aqui, ó,
[54:20 - 54:21] maior ou igual a.
[54:21 - 54:22] Um pouquinho, ó,
[54:22 - 54:24] mais 10 day.
[54:25 - 54:26] Então, imagina
[54:26 - 54:27] que você tem um campo ali,
[54:27 - 54:28] a Rose, por exemplo,
[54:29 - 54:31] ela criou um formulário
[54:31 - 54:31] onde a pessoa
[54:31 - 54:33] vai especificar uma data
[54:33 - 54:34] que é o melhor dia
[54:34 - 54:35] pra,
[54:36 - 54:36] vamos supor assim,
[54:36 - 54:38] que dia que você quer
[54:38 - 54:38] que seja
[54:38 - 54:39] a próxima live?
[54:40 - 54:41] Vai ter a turma
[54:41 - 54:42] que marca domingo, né, Rose?
[54:42 - 54:43] Ah, eu quero ir domingo
[54:43 - 54:44] à tarde, né?
[54:44 - 54:47] E vai ter,
[54:47 - 54:47] mas assim,
[54:48 - 54:48] vai ser sortido.
[54:49 - 54:49] Um marca a segunda,
[54:49 - 54:50] um marca a terça,
[54:50 - 54:51] um marca a quarta.
[54:52 - 54:53] Aí a Rose fala assim,
[54:53 - 54:53] ó, beleza,
[54:53 - 54:54] o que eu vou fazer?
[54:55 - 54:56] Como teve bastante gente
[54:56 - 54:58] e teve um volume grande
[54:58 - 54:58] de pessoas que
[54:58 - 55:00] escolheram os dias,
[55:00 - 55:01] eu vou fazer uma live por dia.
[55:02 - 55:02] Então,
[55:02 - 55:03] ela pode pegar
[55:03 - 55:05] quem marcou
[55:05 - 55:06] semana que vem,
[55:06 - 55:07] na segunda,
[55:07 - 55:08] quem marcou na terça,
[55:08 - 55:09] quem marcou na quarta,
[55:10 - 55:10] entendeu?
[55:10 - 55:11] então ela consegue
[55:11 - 55:12] cada dia que o dia,
[55:13 - 55:13] vamos supor,
[55:13 - 55:13] hoje,
[55:14 - 55:14] ela manda pra quem
[55:14 - 55:16] marcou dez dias pra frente.
[55:17 - 55:17] Amanhã,
[55:18 - 55:18] ela marca pra quem
[55:18 - 55:19] marcou dez dias pra frente
[55:19 - 55:20] baseado na manhã.
[55:21 - 55:21] Então,
[55:21 - 55:22] hoje é dia quatro,
[55:23 - 55:23] hoje ela manda
[55:23 - 55:24] pra quem tá quatorze.
[55:25 - 55:26] Amanhã é cinco,
[55:26 - 55:26] ela manda pra quem
[55:26 - 55:27] marcou quinze.
[55:27 - 55:28] Depois da manhã é seis,
[55:29 - 55:29] ela marca pra quem
[55:29 - 55:30] marcou dezesseis.
[55:31 - 55:31] Então, assim,
[55:32 - 55:33] dá pra criar até
[55:33 - 55:34] esse tipo de mecanismo,
[55:34 - 55:35] esse robozinho,
[55:35 - 55:36] vamos dizer assim,
[55:36 - 55:38] pra você poder conversar
[55:38 - 55:38] com pessoas também
[55:38 - 55:39] que estão,
[55:39 - 55:40] que agendaram alguma coisa
[55:40 - 55:41] pro futuro, né?
[55:42 - 55:42] Geralmente,
[55:42 - 55:43] você usa do passado,
[55:43 - 55:44] você usa o que a pessoa
[55:44 - 55:45] abriu,
[55:45 - 55:46] o que ela fez, né?
[55:46 - 55:48] Mas tem a opção também,
[55:48 - 55:48] pessoal,
[55:48 - 55:49] de você poder salvar
[55:49 - 55:50] uma data ali
[55:50 - 55:51] pro futuro.
[55:52 - 55:53] Um caso muito legal
[55:53 - 55:54] que eu já vi disso daqui,
[55:55 - 55:57] de cliente nosso aqui,
[55:57 - 55:58] é um consultor
[55:58 - 56:00] que ele marca a data
[56:00 - 56:02] da próxima interação
[56:02 - 56:03] com o cliente dele.
[56:03 - 56:03] Então,
[56:03 - 56:04] eu fiz uma reunião
[56:04 - 56:05] com vocês aqui hoje
[56:05 - 56:06] e eu falo assim,
[56:06 - 56:06] ó,
[56:06 - 56:06] beleza,
[56:06 - 56:07] ele vem aqui no contato
[56:07 - 56:08] e fala, ó,
[56:08 - 56:10] vou falar com o Luiz Novo
[56:10 - 56:11] dia 27,
[56:11 - 56:12] por exemplo.
[56:13 - 56:13] Automaticamente,
[56:13 - 56:14] entra numa campanha ali
[56:14 - 56:15] e ele já dispara
[56:15 - 56:16] o e-mail pro cara.
[56:17 - 56:18] Ele mesmo não dispara,
[56:18 - 56:18] né?
[56:19 - 56:20] O robozinho do Maltic
[56:20 - 56:21] vai disparar.
[56:21 - 56:21] Entendeu?
[56:22 - 56:22] Então, assim,
[56:22 - 56:23] é um segmento,
[56:24 - 56:25] é uma coisa muito legal
[56:25 - 56:26] pra quem trabalha
[56:26 - 56:26] com uma base de dados
[56:26 - 56:27] e você quer estar sempre
[56:27 - 56:28] se comunicando
[56:28 - 56:29] com a base de dados.
[56:30 - 56:30] Então,
[56:31 - 56:32] essas datas relativas aqui,
[56:32 - 56:32] ó,
[56:32 - 56:33] é um recurso
[56:33 - 56:34] muito poderoso do Maltic,
[56:34 - 56:35] nem todos os sistemas
[56:35 - 56:36] tem.
[56:36 - 56:37] Alguns tem,
[56:37 - 56:38] mas é fixo,
[56:39 - 56:39] então você não pode,
[56:39 - 56:40] não é flexível
[56:40 - 56:41] você vir aqui
[56:41 - 56:42] digitar o valor
[56:42 - 56:43] que nem é o do Maltic,
[56:43 - 56:43] né?
[56:44 - 56:44] Então, sim,
[56:44 - 56:45] você tem uma ferramenta
[56:45 - 56:46] fantástica na mão aí
[56:46 - 56:48] pra poder trabalhar
[56:48 - 56:48] com datas.
[56:49 - 56:50] Então, se você quiser pegar hoje,
[56:50 - 56:51] por exemplo,
[56:51 - 56:51] é today,
[56:51 - 56:52] olha lá.
[56:52 - 56:53] Então,
[56:53 - 56:54] ele vai pegar todo mundo
[56:54 - 56:55] aqui, ó,
[56:56 - 56:58] igual a hoje.
[56:59 - 56:59] Então,
[56:59 - 57:00] todo mundo que interagiu
[57:00 - 57:01] hoje
[57:01 - 57:02] com a Power Tic,
[57:02 - 57:03] ele vai poder registrar
[57:03 - 57:04] aqui.
[57:04 - 57:04] É,
[57:05 - 57:05] yesterday.
[57:07 - 57:07] Aí,
[57:07 - 57:08] tem que pesquisar
[57:08 - 57:09] o dicionário de inglês lá
[57:09 - 57:10] pra poder pegar
[57:10 - 57:11] todo mundo que interagiu
[57:11 - 57:11] ontem, né?
[57:12 - 57:12] Então, sim,
[57:13 - 57:15] é muito legal,
[57:15 - 57:15] viu, gente?
[57:15 - 57:16] Eu aconselho vocês
[57:16 - 57:19] a explorarem mais
[57:19 - 57:20] a questão de data, né?
[57:20 - 57:21] Então,
[57:21 - 57:21] eu tive o texto,
[57:22 - 57:22] o número e data
[57:22 - 57:25] aqui em segmento,
[57:25 - 57:26] porque é uma mão na roda.
[57:27 - 57:28] Alguém tem alguma pergunta
[57:28 - 57:29] em relação aqui
[57:29 - 57:30] ao campo data?
[57:31 - 57:31] Ô, Luiz,
[57:31 - 57:32] então,
[57:32 - 57:32] assim,
[57:33 - 57:34] é maior
[57:34 - 57:35] ou é menor
[57:35 - 57:36] aquela,
[57:36 - 57:37] a primeira coisa
[57:37 - 57:38] que você falou lá?
[57:39 - 57:40] Pra colocar,
[57:41 - 57:41] tipo,
[57:41 - 57:42] o menos sete day,
[57:43 - 57:43] né?
[57:44 - 57:45] Interagiu
[57:45 - 57:46] sete dias antes.
[57:47 - 57:47] Você coloca
[57:47 - 57:48] maior ou menor lá?
[57:48 - 57:49] É,
[57:49 - 57:49] o maior,
[57:50 - 57:51] ele vai puxar,
[57:51 - 57:52] ele vai tirar
[57:52 - 57:53] sete dias de hoje,
[57:53 - 57:53] então,
[57:53 - 57:54] vai cair dia 27,
[57:54 - 57:55] mais ou menos,
[57:55 - 57:55] que a gente viu, né?
[57:56 - 57:56] Então,
[57:56 - 57:57] é maior do que
[57:57 - 57:58] dia 27.
[57:58 - 57:58] Então,
[57:58 - 57:59] 28,
[57:59 - 57:59] 29,
[58:00 - 58:00] 30,
[58:00 - 58:01] primeiro,
[58:01 - 58:01] dia 2,
[58:02 - 58:03] todos são maiores
[58:03 - 58:04] do que o dia 27.
[58:04 - 58:04] Então,
[58:04 - 58:05] quem interagiu
[58:05 - 58:07] na última semana,
[58:07 - 58:07] vamos dizer assim,
[58:08 - 58:08] entendeu?
[58:09 - 58:10] De hoje até o,
[58:10 - 58:11] até o sétimo dia anterior.
[58:12 - 58:12] Agora,
[58:12 - 58:13] caso você põe menor aqui,
[58:14 - 58:14] ó,
[58:14 - 58:15] você tem que pôr outro caminho.
[58:16 - 58:16] Assim, ó,
[58:16 - 58:18] quem faz mais de sete dias
[58:18 - 58:19] que não interage?
[58:20 - 58:20] Então,
[58:20 - 58:21] é quem tem oito dias,
[58:21 - 58:22] nove dias,
[58:22 - 58:23] dez dias,
[58:23 - 58:23] entendeu?
[58:24 - 58:25] Entendi.
[58:25 - 58:26] Então,
[58:26 - 58:26] o maior vai pegar
[58:26 - 58:28] os mais recentes,
[58:28 - 58:29] o menor vai pegar
[58:29 - 58:29] os mais antigos,
[58:29 - 58:30] entendeu?
[58:31 - 58:31] Entendi.
[58:32 - 58:32] Obrigada.
[58:34 - 58:34] Então,
[58:34 - 58:35] assim,
[58:35 - 58:35] nada?
[58:35 - 58:36] assim,
[58:36 - 58:37] é essa a ideia,
[58:37 - 58:37] né?
[58:37 - 58:38] Que você consegue buscar
[58:38 - 58:39] isso, pessoal,
[58:39 - 58:40] por e-mail.
[58:40 - 58:41] A gente viu lá, né?
[58:41 - 58:42] A data que abriu o e-mail,
[58:43 - 58:44] data que visitou a página,
[58:45 - 58:46] data da última atividade,
[58:46 - 58:48] algum outro campo data
[58:48 - 58:49] que você tem aí.
[58:50 - 58:50] Vamos supor,
[58:50 - 58:50] assim,
[58:50 - 58:50] ah, Luiz,
[58:50 - 58:52] eu tenho aqui
[58:52 - 58:53] data do nascimento.
[58:53 - 58:54] Você pode digitar aqui,
[58:54 - 58:54] ó,
[58:54 - 58:56] aniversário.
[58:57 - 58:58] Ele vai pegar,
[58:58 - 58:59] acho que é com N só.
[59:01 - 59:02] É com dois N mesmo, né?
[59:04 - 59:05] aniversário em inglês.
[59:05 - 59:06] O que que ele faz
[59:06 - 59:08] com esse parâmetro aqui?
[59:08 - 59:09] Ele vai pegar
[59:09 - 59:11] o dia e o mês
[59:11 - 59:12] e vai ignorar o ano.
[59:13 - 59:13] Então,
[59:14 - 59:15] eu tenho aqui um campinho
[59:15 - 59:17] chamado data de nascimento,
[59:17 - 59:18] que tá na data.
[59:18 - 59:18] Então,
[59:18 - 59:19] ele vai falar assim,
[59:19 - 59:19] opa,
[59:19 - 59:20] hoje é aniversário da Rosa,
[59:20 - 59:21] por exemplo.
[59:21 - 59:21] Por quê?
[59:21 - 59:22] O dia tá igual
[59:22 - 59:23] e o mês tá igual,
[59:23 - 59:24] independente do ano.
[59:25 - 59:25] Então,
[59:25 - 59:26] é um campo dinâmico também.
[59:27 - 59:28] Só que esse campo aniversário
[59:28 - 59:28] aqui,
[59:28 - 59:29] não necessariamente,
[59:29 - 59:29] gente,
[59:29 - 59:30] ele é um campo
[59:30 - 59:32] pra data de nascimento.
[59:33 - 59:34] Uma outra automação
[59:34 - 59:35] muito legal que eu vi
[59:35 - 59:36] é quando,
[59:37 - 59:37] vamos supor assim,
[59:38 - 59:38] o dia que o cara
[59:38 - 59:39] virou seu cliente,
[59:39 - 59:39] por exemplo.
[59:40 - 59:40] Então,
[59:40 - 59:41] anualmente,
[59:42 - 59:43] você pode mandar um e-mail,
[59:43 - 59:43] ó, Luiz,
[59:44 - 59:44] para,
[59:44 - 59:46] hoje tá fazendo mais um ano aí
[59:46 - 59:47] que a gente tá junto
[59:47 - 59:48] na sua jornada,
[59:48 - 59:48] com o Malte,
[59:48 - 59:49] que não sei o quê.
[59:49 - 59:50] Também é legal, né?
[59:50 - 59:51] Vamos supor assim,
[59:51 - 59:53] a data da última,
[59:53 - 59:54] vamos supor assim,
[59:54 - 59:54] a Rosa fala,
[59:54 - 59:55] só Luiz,
[59:55 - 59:56] eu vou controlar aqui,
[59:56 - 59:56] por exemplo,
[59:57 - 01:00:00] os meses que a pessoa
[01:00:00 - 01:00:03] fez alguma consulta comigo,
[01:00:03 - 01:00:04] então você pode utilizar assim,
[01:00:04 - 01:00:04] ah,
[01:00:04 - 01:00:05] o Luiz,
[01:00:05 - 01:00:06] ele baixou o e-book tal dia.
[01:00:07 - 01:00:07] Então,
[01:00:07 - 01:00:08] todo mês,
[01:00:08 - 01:00:09] naquele mesmo dia do mês,
[01:00:10 - 01:00:11] se você for alterando,
[01:00:11 - 01:00:11] né,
[01:00:11 - 01:00:12] ele vai poder entrar aqui
[01:00:12 - 01:00:14] nesse modo aniversário,
[01:00:14 - 01:00:14] entendeu?
[01:00:15 - 01:00:15] Então,
[01:00:15 - 01:00:15] assim,
[01:00:16 - 01:00:17] é uma questão legal também
[01:00:17 - 01:00:18] de você poder utilizar,
[01:00:18 - 01:00:18] né,
[01:00:18 - 01:00:20] nesse parâmetro aniversário,
[01:00:20 - 01:00:21] você considera o mês
[01:00:21 - 01:00:22] e o ano, né?
[01:00:23 - 01:00:24] Tem gente que gosta
[01:00:24 - 01:00:25] até de salvar em campos
[01:00:25 - 01:00:26] separados,
[01:00:26 - 01:00:26] né,
[01:00:26 - 01:00:27] em vez de criar um campo data,
[01:00:28 - 01:00:29] salva como número,
[01:00:29 - 01:00:30] o dia,
[01:00:30 - 01:00:30] o mês,
[01:00:30 - 01:00:31] o ano e campo separado.
[01:00:32 - 01:00:33] Dá mais trabalho, né,
[01:00:33 - 01:00:34] mas fica esse critério,
[01:00:34 - 01:00:37] mas caso você tenha um campo data
[01:00:37 - 01:00:38] de aniversário,
[01:00:38 - 01:00:39] você usa esse parâmetro,
[01:00:39 - 01:00:41] que você pode mandar um parabéns
[01:00:41 - 01:00:43] automático aí para as pessoas.
[01:00:46 - 01:00:46] Beleza?
[01:00:51 - 01:00:52] Pessoal,
[01:00:52 - 01:00:53] depois desse campo,
[01:00:53 - 01:00:54] que a gente viu o campo data aí,
[01:00:54 - 01:00:54] né,
[01:00:55 - 01:00:56] tem essas opções todas,
[01:00:57 - 01:00:58] tem um outro tipo de campo,
[01:00:59 - 01:01:01] que é o campo boleano,
[01:01:01 - 01:01:02] que eu não estou com ele aqui,
[01:01:02 - 01:01:03] eu vou criar um,
[01:01:03 - 01:01:04] daí depois eu faço uma aula
[01:01:04 - 01:01:05] para vocês,
[01:01:05 - 01:01:06] que eu fui criar ali,
[01:01:06 - 01:01:07] até com um bugzinho no Maltic,
[01:01:07 - 01:01:08] eu acho que é um bugzinho
[01:01:08 - 01:01:08] no Maltic,
[01:01:09 - 01:01:10] ele não está deixando
[01:01:10 - 01:01:11] eu criar lá o,
[01:01:11 - 01:01:13] o campo do tipo data,
[01:01:14 - 01:01:15] do tipo boleano,
[01:01:15 - 01:01:16] depois eu vejo,
[01:01:16 - 01:01:17] eu passo para vocês isso daqui,
[01:01:17 - 01:01:18] mas deixa eu mostrar para vocês
[01:01:18 - 01:01:18] um outro aqui,
[01:01:18 - 01:01:19] ó,
[01:01:19 - 01:01:21] eu tenho o campo de lista,
[01:01:21 - 01:01:22] é o,
[01:01:23 - 01:01:24] deixa eu pegar aqui um campo de lista
[01:01:24 - 01:01:25] para vocês verem,
[01:01:27 - 01:01:28] acho que é o,
[01:01:32 - 01:01:32] é,
[01:01:32 - 01:01:34] e com o Maltic,
[01:01:34 - 01:01:35] alguns,
[01:01:35 - 01:01:36] alguns tipos de campo,
[01:01:36 - 01:01:37] se eu criar um campo lá
[01:01:37 - 01:01:38] do tipo selecione,
[01:01:39 - 01:01:39] é,
[01:01:39 - 01:01:40] o selecione múltiplo,
[01:01:41 - 01:01:41] né,
[01:01:41 - 01:01:42] o selecione,
[01:01:42 - 01:01:44] e alguns outros campos internos
[01:01:44 - 01:01:44] do Maltic,
[01:01:45 - 01:01:45] eles,
[01:01:45 - 01:01:46] ele deixa eu poder,
[01:01:47 - 01:01:47] é,
[01:01:47 - 01:01:48] escolher as opções
[01:01:48 - 01:01:49] usando uma lista,
[01:01:50 - 01:01:50] então,
[01:01:50 - 01:01:51] por exemplo,
[01:01:51 - 01:01:52] eu tenho lá o tracking
[01:01:52 - 01:01:53] instalado no meu site,
[01:01:54 - 01:01:55] e eu quero falar assim,
[01:01:55 - 01:01:55] ah Luiz,
[01:01:55 - 01:01:57] eu quero usar o tracking
[01:01:57 - 01:01:59] para monitorar quem tem Android,
[01:02:00 - 01:02:00] e eu quero falar assim,
[01:02:00 - 01:02:01] olha,
[01:02:01 - 01:02:02] eu tenho um aplicativo
[01:02:02 - 01:02:02] no,
[01:02:02 - 01:02:03] no Google Play,
[01:02:03 - 01:02:04] por exemplo,
[01:02:04 - 01:02:04] tem gente,
[01:02:05 - 01:02:06] como o mundo do iPhone
[01:02:06 - 01:02:07] é um pouco mais restrito,
[01:02:07 - 01:02:08] às vezes você consegue até lançar
[01:02:08 - 01:02:09] antes o seu aplicativo
[01:02:09 - 01:02:10] para Android,
[01:02:10 - 01:02:12] e demora muito mais
[01:02:12 - 01:02:13] para lançar um aplicativo
[01:02:13 - 01:02:13] para iPhone,
[01:02:14 - 01:02:15] tem gente que nem lança,
[01:02:15 - 01:02:16] o aplicativo para iPhone,
[01:02:16 - 01:02:16] não acaba fazendo
[01:02:16 - 01:02:18] um web app mesmo,
[01:02:18 - 01:02:18] algum outro tipo
[01:02:18 - 01:02:19] de aplicativo
[01:02:19 - 01:02:20] para evitar a loja,
[01:02:20 - 01:02:20] né,
[01:02:21 - 01:02:22] então você pode vir aqui
[01:02:22 - 01:02:22] e falar,
[01:02:22 - 01:02:23] ah Luiz,
[01:02:23 - 01:02:23] eu tenho o tracking
[01:02:23 - 01:02:24] no meu site,
[01:02:24 - 01:02:25] todo mundo que navegou
[01:02:25 - 01:02:26] no Android,
[01:02:26 - 01:02:27] eu quero mandar uma mensagem,
[01:02:28 - 01:02:29] quem veio aqui
[01:02:29 - 01:02:31] e navegou no Apple,
[01:02:32 - 01:02:33] acho que está com uma Apple aqui,
[01:02:35 - 01:02:38] eu quero mandar uma outra mensagem,
[01:02:39 - 01:02:40] quem navegou no Google TV,
[01:02:41 - 01:02:42] quem navegou no,
[01:02:43 - 01:02:43] então sim,
[01:02:44 - 01:02:44] você consegue vir aqui,
[01:02:45 - 01:02:45] aqui no Mac,
[01:02:45 - 01:02:46] por exemplo,
[01:02:46 - 01:02:48] então você consegue vir aqui
[01:02:48 - 01:02:51] e saber,
[01:02:51 - 01:02:52] quem é o iOS,
[01:02:52 - 01:02:54] não está com um iOS,
[01:02:54 - 01:02:56] então todo mundo que tem um Mac
[01:02:56 - 01:02:56] ou um iOS,
[01:02:57 - 01:02:58] vai entrar nesse segmento aqui
[01:02:58 - 01:03:00] e você vai mandar um link
[01:03:00 - 01:03:00] para ele,
[01:03:00 - 01:03:00] olha,
[01:03:01 - 01:03:02] você pode acessar
[01:03:02 - 01:03:03] o nosso site,
[01:03:03 - 01:03:05] instalando o nosso web app,
[01:03:05 - 01:03:07] o nosso aplicativo
[01:03:07 - 01:03:10] na Apple Store,
[01:03:10 - 01:03:12] então esse tipo de campo aqui,
[01:03:12 - 01:03:14] que o mouse dá uma listinha,
[01:03:15 - 01:03:16] então é interessante você ver também,
[01:03:16 - 01:03:17] caso você crie um campo
[01:03:17 - 01:03:19] do tipo selecione
[01:03:19 - 01:03:20] ou um campo do tipo
[01:03:20 - 01:03:21] múltipla seleção
[01:03:21 - 01:03:22] que a gente viu na aula passada,
[01:03:23 - 01:03:25] ele também vai ficar assim,
[01:03:25 - 01:03:26] o que é legal disso aqui,
[01:03:26 - 01:03:26] gente,
[01:03:27 - 01:03:28] facilita o nosso input,
[01:03:29 - 01:03:30] lembra que eu falei para vocês
[01:03:30 - 01:03:31] que quando eu uso
[01:03:31 - 01:03:32] um campo texto,
[01:03:32 - 01:03:33] o texto tem que estar igual,
[01:03:33 - 01:03:35] então imagina que eu vou salvar um,
[01:03:35 - 01:03:36] eu criei um campo lá
[01:03:36 - 01:03:39] chamado tipo de telefone,
[01:03:39 - 01:03:41] e nesse campo eu vou salvar
[01:03:41 - 01:03:42] Android e iPhone,
[01:03:42 - 01:03:45] se eu uso um campo texto,
[01:03:46 - 01:03:48] eu vou montar um formular
[01:03:48 - 01:03:49] que a pessoa vai escolher,
[01:03:49 - 01:03:50] mas quando eu for pesquisar,
[01:03:50 - 01:03:51] eu vou ter que escrever o Android,
[01:03:51 - 01:03:53] se eu usei o A maiúsculo no Android,
[01:03:54 - 01:03:56] vai ter que ficar igualzinho
[01:03:56 - 01:03:57] o valor que está salvo,
[01:03:57 - 01:03:58] chega uma hora,
[01:03:58 - 01:03:58] pessoal,
[01:03:58 - 01:04:00] que fica ruim de lidar com isso daí,
[01:04:00 - 01:04:00] você fala,
[01:04:00 - 01:04:00] nossa Liza,
[01:04:00 - 01:04:01] não lembro como é que eu escrevi,
[01:04:02 - 01:04:02] e quando você pede
[01:04:02 - 01:04:04] para a pessoa poder escolher
[01:04:04 - 01:04:05] algum nome de produto,
[01:04:05 - 01:04:06] ela escreve sigla,
[01:04:07 - 01:04:08] ela escreve tudo errado,
[01:04:08 - 01:04:09] tem gente que não dá espaço,
[01:04:09 - 01:04:10] eu escrevo errado para caramba,
[01:04:10 - 01:04:11] porque o programador,
[01:04:12 - 01:04:12] a gente costuma escrever
[01:04:12 - 01:04:13] sem fazer as mesmas palavras,
[01:04:13 - 01:04:14] na hora que eu vou escrever,
[01:04:14 - 01:04:15] mesmo assim eu me enrolo todo,
[01:04:16 - 01:04:17] cabeça num trabalho legal,
[01:04:17 - 01:04:17] né,
[01:04:18 - 01:04:18] então assim,
[01:04:19 - 01:04:21] esse tipo de campo selecione,
[01:04:21 - 01:04:22] e o selecionar múltiplo,
[01:04:23 - 01:04:25] ele não só padroniza o seu banco de dados,
[01:04:25 - 01:04:26] mas também padroniza aqui
[01:04:26 - 01:04:27] na hora de criar o segmento,
[01:04:28 - 01:04:28] então ele vai ficar
[01:04:28 - 01:04:29] uma listinha muito legal
[01:04:29 - 01:04:30] para vocês poderem escolher aqui,
[01:04:30 - 01:04:32] então fica muito mais fácil
[01:04:32 - 01:04:34] de trabalhar esse campo,
[01:04:34 - 01:04:34] esses campos aí,
[01:04:35 - 01:04:36] e esses campos pessoal,
[01:04:36 - 01:04:37] eles usam,
[01:04:37 - 01:04:38] eles usam outros operadores,
[01:04:38 - 01:04:39] né,
[01:04:39 - 01:04:40] então eu tenho vazio,
[01:04:41 - 01:04:42] nesse caso aqui específico,
[01:04:42 - 01:04:42] por exemplo,
[01:04:42 - 01:04:43] mas você aplica
[01:04:43 - 01:04:44] qualquer campo
[01:04:44 - 01:04:45] desse tipo aqui,
[01:04:45 - 01:04:45] tá,
[01:04:46 - 01:04:46] ou seja,
[01:04:46 - 01:04:47] a pessoa não escolheu
[01:04:47 - 01:04:48] nenhuma opção,
[01:04:48 - 01:04:49] então está vazio,
[01:04:50 - 01:04:51] o incluindo,
[01:04:51 - 01:04:52] eu quero todo mundo
[01:04:52 - 01:04:52] que tenha,
[01:04:52 - 01:04:54] e aqui a Rose,
[01:04:54 - 01:04:54] por exemplo,
[01:04:54 - 01:04:55] aqui Rose,
[01:04:55 - 01:04:56] é um ou,
[01:04:57 - 01:04:58] por padrão é um ou,
[01:04:58 - 01:05:00] então que tenha ou um Mac,
[01:05:00 - 01:05:01] ou um iOS,
[01:05:02 - 01:05:03] ou um BlackBerry,
[01:05:03 - 01:05:04] olha quem tem um BlackBerry,
[01:05:04 - 01:05:06] saudade ainda do BlackBerry,
[01:05:06 - 01:05:08] ou quem tem um BOS,
[01:05:08 - 01:05:08] por exemplo aqui,
[01:05:08 - 01:05:09] é um ou,
[01:05:09 - 01:05:11] qualquer um desses quatro aqui,
[01:05:11 - 01:05:12] entra no segmento,
[01:05:12 - 01:05:13] eu estou incluindo,
[01:05:14 - 01:05:16] mas eu posso excluir também,
[01:05:16 - 01:05:16] pessoal,
[01:05:16 - 01:05:18] excluir não é apagar os caras,
[01:05:18 - 01:05:18] tá,
[01:05:19 - 01:05:20] eu só quero colocar nesse,
[01:05:20 - 01:05:22] nesse segmento aqui,
[01:05:23 - 01:05:24] qualquer pessoa
[01:05:24 - 01:05:25] que não tenha um Android,
[01:05:26 - 01:05:26] ah Luiz,
[01:05:26 - 01:05:27] eu tenho aqui um telefone
[01:05:27 - 01:05:28] com Windows,
[01:05:29 - 01:05:30] eu tenho um telefone,
[01:05:30 - 01:05:31] um Ubuntu,
[01:05:31 - 01:05:32] por exemplo,
[01:05:33 - 01:05:33] né,
[01:05:33 - 01:05:34] não vai entrar,
[01:05:34 - 01:05:35] quer dizer,
[01:05:35 - 01:05:35] vai entrar,
[01:05:36 - 01:05:36] não vai entrar
[01:05:36 - 01:05:37] só quem tem Android,
[01:05:38 - 01:05:38] ah,
[01:05:38 - 01:05:39] eu tenho um Samsung,
[01:05:39 - 01:05:39] eu tenho um Xiaomi,
[01:05:40 - 01:05:41] não vai entrar aqui,
[01:05:41 - 01:05:42] porque eu estou excluindo,
[01:05:43 - 01:05:43] então é legal,
[01:05:44 - 01:05:44] é importante,
[01:05:44 - 01:05:44] tá gente,
[01:05:44 - 01:05:45] vocês entenderem isso aqui,
[01:05:45 - 01:05:46] tá,
[01:05:46 - 01:05:47] quando você usar incluindo,
[01:05:47 - 01:05:48] ele vai pegar as opções aqui,
[01:05:48 - 01:05:49] viu,
[01:05:49 - 01:05:50] tem que ficar bem atento,
[01:05:50 - 01:05:51] essa opção aqui,
[01:05:52 - 01:05:52] esse tipo de campo,
[01:05:52 - 01:05:53] né,
[01:05:53 - 01:05:54] então eu posso verificar,
[01:05:54 - 01:05:54] está vazio,
[01:05:55 - 01:05:55] ou seja,
[01:05:56 - 01:05:57] não tem nada,
[01:05:57 - 01:05:59] se não está vazio,
[01:05:59 - 01:05:59] ou seja,
[01:05:59 - 01:06:00] tem alguma coisa,
[01:06:01 - 01:06:02] ou eu posso ir direto
[01:06:02 - 01:06:03] no item direto,
[01:06:03 - 01:06:03] né,
[01:06:03 - 01:06:05] incluindo ou excluindo,
[01:06:06 - 01:06:07] aí fica a critério
[01:06:07 - 01:06:08] da lógica do segmento de vocês,
[01:06:09 - 01:06:10] esse tipo de campo aqui
[01:06:10 - 01:06:11] é muito legal,
[01:06:11 - 01:06:12] até esse campo do tipo selecione,
[01:06:12 - 01:06:13] eu particularmente
[01:06:13 - 01:06:14] acho uma mão na roda
[01:06:14 - 01:06:14] isso daqui,
[01:06:15 - 01:06:16] padronizo os seus dados,
[01:06:16 - 01:06:16] a gente vai ver isso aqui
[01:06:16 - 01:06:18] depois na aula de modelagem
[01:06:18 - 01:06:18] de dados,
[01:06:19 - 01:06:19] né,
[01:06:19 - 01:06:20] e fica mais fácil,
[01:06:20 - 01:06:21] para armazenar informação,
[01:06:22 - 01:06:22] fica mais fácil,
[01:06:22 - 01:06:24] para montar o formulário,
[01:06:24 - 01:06:24] e fica mais fácil,
[01:06:24 - 01:06:25] para depois vir aqui
[01:06:25 - 01:06:27] e segmentar.
[01:06:29 - 01:06:30] Alguma pergunta aqui?
[01:06:31 - 01:06:33] A Débora falou que,
[01:06:34 - 01:06:34] incluindo,
[01:06:34 - 01:06:35] voltou a funcionar como
[01:06:35 - 01:06:35] ou,
[01:06:36 - 01:06:36] sim,
[01:06:37 - 01:06:37] é ou,
[01:06:37 - 01:06:38] o padrão dele é ou.
[01:06:44 - 01:06:44] sim.
[01:06:49 - 01:06:50] Valeu,
[01:06:50 - 01:06:50] Débora,
[01:06:50 - 01:06:52] a palavra bug,
[01:06:52 - 01:06:53] ela vai andar um pouco
[01:06:53 - 01:06:54] junto com o Maltic aí,
[01:06:54 - 01:06:54] viu?
[01:06:56 - 01:06:57] O custódio está um tempo,
[01:06:57 - 01:06:58] e não é custódio,
[01:06:58 - 01:06:58] não é custódio,
[01:06:59 - 01:06:59] custódio.
[01:07:00 - 01:07:01] Mas assim,
[01:07:01 - 01:07:02] a Débora falou também
[01:07:02 - 01:07:03] que está com um bug no tracking.
[01:07:05 - 01:07:05] Depois a gente vê,
[01:07:05 - 01:07:05] Débora,
[01:07:05 - 01:07:06] o que pode ser?
[01:07:07 - 01:07:08] Bug Maltic é sinônimo.
[01:07:09 - 01:07:09] É,
[01:07:09 - 01:07:11] é o keyword mais procurado
[01:07:11 - 01:07:11] do Maltic,
[01:07:11 - 01:07:12] é o bug Maltic.
[01:07:13 - 01:07:15] Bug Maltic e Cache,
[01:07:16 - 01:07:16] Maltic e Cache.
[01:07:17 - 01:07:18] Esse aí é o,
[01:07:18 - 01:07:19] é o top.
[01:07:32 - 01:07:32] Beleza,
[01:07:33 - 01:07:33] pessoal,
[01:07:33 - 01:07:34] alguém tem alguma pergunta
[01:07:34 - 01:07:35] aqui desses segmentos aqui?
[01:07:37 - 01:07:38] Aqui,
[01:07:38 - 01:07:38] tem,
[01:07:39 - 01:07:39] é,
[01:07:40 - 01:07:40] outros dois tipos
[01:07:40 - 01:07:41] de segmento,
[01:07:42 - 01:07:43] que também é importante,
[01:07:43 - 01:07:44] a gente falar,
[01:07:44 - 01:07:46] que é a questão das tags,
[01:07:46 - 01:07:46] né?
[01:07:47 - 01:07:48] A gente vai falar mais para frente
[01:07:48 - 01:07:49] sobre tags, né?
[01:07:49 - 01:07:50] Deixa eu ver como é que está aqui.
[01:07:56 - 01:07:57] Não sei se eu escrevi errado,
[01:07:57 - 01:07:58] eu escrevi tudo errado.
[01:08:00 - 01:08:01] Deixa eu ver se eu tenho tag aqui,
[01:08:01 - 01:08:01] ó.
[01:08:03 - 01:08:03] Tem.
[01:08:04 - 01:08:04] Então,
[01:08:04 - 01:08:06] a tag é o mesmo esquema, né?
[01:08:06 - 01:08:07] Eu posso verificar
[01:08:07 - 01:08:09] se o contato tem uma tag
[01:08:09 - 01:08:12] ou se tem alguma dessas duas tags aqui,
[01:08:12 - 01:08:14] se ele não tem nenhuma tag
[01:08:14 - 01:08:16] ou se ele tem pelo menos uma tag
[01:08:16 - 01:08:18] o incluindo e o excluindo.
[01:08:19 - 01:08:19] Então,
[01:08:19 - 01:08:20] nesse caso aqui,
[01:08:20 - 01:08:20] ó,
[01:08:20 - 01:08:20] é o mesmo,
[01:08:21 - 01:08:21] a mesma,
[01:08:21 - 01:08:23] a mesma regra que se aplica
[01:08:23 - 01:08:25] àquele selecionar múltiplo,
[01:08:26 - 01:08:26] né?
[01:08:26 - 01:08:27] Conforme você for criando
[01:08:27 - 01:08:27] suas tags,
[01:08:28 - 01:08:29] elas vão sendo listadas aqui,
[01:08:29 - 01:08:29] ó.
[01:08:29 - 01:08:30] Então,
[01:08:30 - 01:08:30] nesse caso aqui,
[01:08:30 - 01:08:31] eu quero todo mundo
[01:08:31 - 01:08:32] que tenha tag in-to-n,
[01:08:32 - 01:08:34] ou que tenha tag importado,
[01:08:34 - 01:08:35] ou que tenha tag newsletter.
[01:08:36 - 01:08:36] Se tiver qualquer uma
[01:08:36 - 01:08:37] dessas três aqui,
[01:08:38 - 01:08:39] ele vai entrar nesse segmento aqui.
[01:08:40 - 01:08:40] Ou então,
[01:08:40 - 01:08:40] não.
[01:08:41 - 01:08:42] Eu quero todo mundo, ó,
[01:08:42 - 01:08:43] que não tem tag nenhuma.
[01:08:44 - 01:08:44] Ah, Luizão,
[01:08:44 - 01:08:45] li de novo,
[01:08:45 - 01:08:46] e não tem tag,
[01:08:46 - 01:08:47] eu não fiz nenhuma marcação nele,
[01:08:48 - 01:08:48] né?
[01:08:49 - 01:08:49] Geralmente, pessoal,
[01:08:49 - 01:08:52] você usa esse tipo de
[01:08:52 - 01:08:54] de etiqueta aqui,
[01:08:54 - 01:08:55] pra você poder conhecer,
[01:08:55 - 01:08:55] assim,
[01:08:55 - 01:08:57] o grau de interação do cara.
[01:08:58 - 01:08:58] Então,
[01:08:58 - 01:08:59] no meu caso,
[01:08:59 - 01:08:59] que é por exemplo,
[01:08:59 - 01:09:01] se o cara acessar o meu app,
[01:09:01 - 01:09:01] ele ganha tag.
[01:09:02 - 01:09:03] Se ele preencher o webinar,
[01:09:03 - 01:09:04] ele ganha tag.
[01:09:04 - 01:09:05] Se assistir aula,
[01:09:05 - 01:09:05] ele ganha tag.
[01:09:06 - 01:09:07] Se ele assistir algum vídeo
[01:09:07 - 01:09:09] na minha parte de vídeos abertos,
[01:09:09 - 01:09:09] ele ganha tag.
[01:09:10 - 01:09:10] Então,
[01:09:10 - 01:09:11] o cara que não tem tag,
[01:09:11 - 01:09:13] ele não interagiu muito mesmo,
[01:09:13 - 01:09:13] né?
[01:09:13 - 01:09:15] Ele pode até ter vários page views
[01:09:15 - 01:09:17] em outras páginas do meu site,
[01:09:17 - 01:09:17] né?
[01:09:17 - 01:09:20] Ele pode ter 20 page views
[01:09:20 - 01:09:21] na página de contato,
[01:09:21 - 01:09:21] por exemplo.
[01:09:22 - 01:09:22] Então, assim,
[01:09:23 - 01:09:24] não me diz nada, né?
[01:09:25 - 01:09:26] Mas o cara que não tem tag,
[01:09:27 - 01:09:29] eu quero montar um e-mail,
[01:09:29 - 01:09:30] talvez você manda aqueles
[01:09:30 - 01:09:31] no formato de newsletter,
[01:09:32 - 01:09:33] que você dá várias opções
[01:09:33 - 01:09:33] pro cara,
[01:09:33 - 01:09:35] pra ver se ele clica em algum
[01:09:35 - 01:09:37] e marca ele alguma coisa, né?
[01:09:38 - 01:09:39] E tem também aqueles
[01:09:39 - 01:09:40] que você quer falar,
[01:09:40 - 01:09:40] ó,
[01:09:40 - 01:09:42] eu quero pessoas que tem tag,
[01:09:42 - 01:09:42] qualquer tag.
[01:09:43 - 01:09:44] eu não tô...
[01:09:44 - 01:09:45] Quando o seu uso não tá vazio,
[01:09:45 - 01:09:46] você não tá especificando
[01:09:46 - 01:09:47] qual tag que é.
[01:09:47 - 01:09:48] Então,
[01:09:48 - 01:09:49] quem não tem nenhuma tag,
[01:09:49 - 01:09:51] quem tem pelo menos uma tag,
[01:09:51 - 01:09:53] ou aqui você vai poder incluir
[01:09:53 - 01:09:54] quem tem tag,
[01:09:54 - 01:09:55] quem não tem tags específicas,
[01:09:55 - 01:09:55] né?
[01:09:57 - 01:09:57] Pegaram, pessoal,
[01:09:57 - 01:09:58] essa parte aqui das tags?
[01:09:59 - 01:10:01] Ela é bem simplesinha de usar,
[01:10:01 - 01:10:01] né?
[01:10:01 - 01:10:02] O mesmo modelo do...
[01:10:02 - 01:10:04] do múltiplo.
[01:10:06 - 01:10:07] Ô, Luiz,
[01:10:07 - 01:10:09] e os campos que não tem aqui,
[01:10:09 - 01:10:11] a gente vai lá em campos e faz?
[01:10:11 - 01:10:11] E cria.
[01:10:12 - 01:10:14] Todo campo criar lá vai aparecer aqui.
[01:10:15 - 01:10:15] Ah, tá.
[01:10:15 - 01:10:16] Porque eu tava procurando aqui,
[01:10:16 - 01:10:17] mas não tem no meu.
[01:10:18 - 01:10:19] É porque você criou lá.
[01:10:19 - 01:10:20] Isso.
[01:10:20 - 01:10:22] Eu posso criar alguns campos aqui.
[01:10:23 - 01:10:24] Aí o padrão vai ter nome,
[01:10:24 - 01:10:26] e-mail, telefone,
[01:10:26 - 01:10:26] todo o molde que tem,
[01:10:26 - 01:10:28] mas você vai lá e customiza
[01:10:28 - 01:10:29] do seu módulo.
[01:10:30 - 01:10:31] Ah, sim.
[01:10:31 - 01:10:32] E aí queria te perguntar uma coisa.
[01:10:33 - 01:10:35] Você falou aquele dia de...
[01:10:35 - 01:10:36] Que eu poderia perguntar, né?
[01:10:37 - 01:10:39] Quantidade de ansiedade lá, né?
[01:10:40 - 01:10:42] Mas você tem algum exemplo
[01:10:42 - 01:10:44] de quando você faz isso?
[01:10:44 - 01:10:44] Por exemplo,
[01:10:45 - 01:10:46] é uma página?
[01:10:46 - 01:10:48] Como que você faz assim?
[01:10:49 - 01:10:49] É assim, ó.
[01:10:49 - 01:10:51] É sempre uma troca.
[01:10:51 - 01:10:52] Então imagina, Rosa,
[01:10:52 - 01:10:53] que eu vou se posicionar.
[01:10:53 - 01:10:54] As pessoas que seguem você,
[01:10:55 - 01:10:56] elas vão seguir você
[01:10:56 - 01:10:58] porque elas entenderam
[01:10:58 - 01:11:00] que você tem a ver com ansiedade.
[01:11:00 - 01:11:01] Entendeu?
[01:11:01 - 01:11:02] Geralmente é assim.
[01:11:02 - 01:11:04] Ou porque você fez um anúncio,
[01:11:04 - 01:11:05] também vai trazer pessoas
[01:11:05 - 01:11:05] que não conhecem,
[01:11:05 - 01:11:07] você ainda vão conhecer agora, né?
[01:11:07 - 01:11:08] Mas o anúncio,
[01:11:08 - 01:11:09] você está relacionando elas
[01:11:09 - 01:11:10] com ansiedade.
[01:11:10 - 01:11:11] A palavrinha é ansiedade.
[01:11:12 - 01:11:14] Aí você vai usar estratégias
[01:11:14 - 01:11:15] para conseguir
[01:11:15 - 01:11:17] essas informações aí.
[01:11:17 - 01:11:18] Então é mais comum
[01:11:18 - 01:11:19] que tenha um e-book.
[01:11:20 - 01:11:21] Então, por exemplo,
[01:11:21 - 01:11:22] vamos supor assim, Rosa,
[01:11:22 - 01:11:23] você monta um e-book
[01:11:23 - 01:11:25] de duas páginas
[01:11:25 - 01:11:27] que é um diagnóstico
[01:11:27 - 01:11:29] de ansiedade.
[01:11:30 - 01:11:31] Então, por exemplo,
[01:11:31 - 01:11:33] você é uma pessoa
[01:11:33 - 01:11:34] que fica...
[01:11:34 - 01:11:34] Por exemplo,
[01:11:35 - 01:11:35] eu fico mexendo
[01:11:35 - 01:11:36] minha perna toda hora aqui.
[01:11:36 - 01:11:37] Desde criança,
[01:11:37 - 01:11:38] eu fico mexendo minha perna.
[01:11:38 - 01:11:39] Eu durmo mexendo a perna.
[01:11:39 - 01:11:40] A minha mulher fala assim,
[01:11:40 - 01:11:41] Luiz, você está dormindo,
[01:11:41 - 01:11:42] você está balançando a perna.
[01:11:43 - 01:11:43] Então você pode perguntar,
[01:11:43 - 01:11:44] você fica balançando
[01:11:44 - 01:11:45] a sua perna o dia todo?
[01:11:45 - 01:11:46] Fico, por exemplo.
[01:11:47 - 01:11:49] Você não consegue se concentrar?
[01:11:49 - 01:11:50] Por exemplo,
[01:11:50 - 01:11:51] não consigo me concentrar.
[01:11:52 - 01:11:54] Você não termina a atividade
[01:11:54 - 01:11:55] quando você começa?
[01:11:56 - 01:11:56] Então, assim,
[01:11:56 - 01:11:58] você monta uma listinha
[01:11:58 - 01:11:59] que vai ser útil
[01:11:59 - 01:12:00] para o cara poder
[01:12:00 - 01:12:01] se diagnosticar
[01:12:01 - 01:12:02] de alguma maneira, né?
[01:12:03 - 01:12:04] Mas o objetivo ali
[01:12:04 - 01:12:05] é ele fornecer
[01:12:05 - 01:12:06] os dados dele
[01:12:06 - 01:12:07] para ter acesso
[01:12:07 - 01:12:08] a essa listinha.
[01:12:09 - 01:12:09] Esse que é o truque.
[01:12:10 - 01:12:12] É ali que você colhe.
[01:12:12 - 01:12:12] Entendeu?
[01:12:13 - 01:12:14] Tem que ser algo
[01:12:14 - 01:12:15] de valor para ele.
[01:12:15 - 01:12:15] Algo que vai ajudar.
[01:12:15 - 01:12:16] Hoje em dia, né?
[01:12:17 - 01:12:18] Antigamente, Rô,
[01:12:18 - 01:12:18] você fazia coisa
[01:12:18 - 01:12:19] muito descartável.
[01:12:19 - 01:12:20] Você podia montar lá
[01:12:20 - 01:12:21] qualquer coisa
[01:12:21 - 01:12:22] que o cara preenchia.
[01:12:22 - 01:12:23] Hoje está mais difícil
[01:12:23 - 01:12:25] você conseguir
[01:12:25 - 01:12:26] a tal da conversão, né?
[01:12:27 - 01:12:28] Então tem que ser
[01:12:28 - 01:12:29] um material bom.
[01:12:29 - 01:12:30] Talvez um vídeo,
[01:12:30 - 01:12:31] você gravar um vídeo
[01:12:31 - 01:12:33] explicando 10 dicas
[01:12:33 - 01:12:35] para a pessoa
[01:12:35 - 01:12:35] poder lidar
[01:12:35 - 01:12:36] com a ansiedade de manhã,
[01:12:37 - 01:12:37] por exemplo.
[01:12:37 - 01:12:38] Só que só vai assistir
[01:12:38 - 01:12:39] esse vídeo aí
[01:12:39 - 01:12:40] quem preencher
[01:12:40 - 01:12:41] um formulário
[01:12:41 - 01:12:42] se eu informar lá
[01:12:42 - 01:12:43] o grau de ansiedade.
[01:12:44 - 01:12:44] Entendeu?
[01:12:44 - 01:12:45] Se ele não preencher
[01:12:45 - 01:12:46] aquilo, ele não acessa.
[01:12:46 - 01:12:46] Entendeu?
[01:12:47 - 01:12:50] É, eu tenho um e-book
[01:12:50 - 01:12:51] que eu fiz, né?
[01:12:51 - 01:12:54] Com três dicas de ouro
[01:12:54 - 01:12:55] para você dar início
[01:12:55 - 01:12:56] ao controle.
[01:12:57 - 01:12:58] Isso aí é uma coisa, né?
[01:12:58 - 01:12:59] Mas eu queria saber assim,
[01:12:59 - 01:13:00] porque você falou assim,
[01:13:00 - 01:13:00] ah, você pode fazer
[01:13:00 - 01:13:01] uma pesquisa com eles,
[01:13:02 - 01:13:02] não sei o quê, né?
[01:13:02 - 01:13:04] Mas como entra essa pesquisa
[01:13:04 - 01:13:05] nessa...
[01:13:05 - 01:13:06] Ele vai ganhar o e-book
[01:13:06 - 01:13:07] preenchendo os dados.
[01:13:08 - 01:13:08] Mas como eu entro
[01:13:08 - 01:13:09] com essa pesquisa
[01:13:09 - 01:13:10] nisso aí?
[01:13:11 - 01:13:12] Tipo, antes de ganhar o e-book,
[01:13:12 - 01:13:13] depois que ganha o e-book,
[01:13:13 - 01:13:15] como que você coloca isso?
[01:13:16 - 01:13:17] É, assim...
[01:13:17 - 01:13:18] Quantidade de ansiedade,
[01:13:18 - 01:13:19] por exemplo.
[01:13:19 - 01:13:22] É, você pode utilizar isso
[01:13:22 - 01:13:24] no formulário do e-book,
[01:13:25 - 01:13:26] porque ali vai ser
[01:13:26 - 01:13:27] a porta de entrada
[01:13:27 - 01:13:28] do seu lead, por exemplo.
[01:13:28 - 01:13:29] Então, ali você vai...
[01:13:29 - 01:13:30] Como é um e-book,
[01:13:31 - 01:13:32] você monta um formulário
[01:13:32 - 01:13:33] para ele passar o nome,
[01:13:33 - 01:13:34] e-mail, telefone,
[01:13:34 - 01:13:35] grau de ansiedade,
[01:13:36 - 01:13:37] porque é um material bom,
[01:13:37 - 01:13:37] grande,
[01:13:37 - 01:13:38] então ele vai te dar
[01:13:38 - 01:13:39] mais informações.
[01:13:39 - 01:13:39] Entendeu?
[01:13:40 - 01:13:41] Ah, então eu pergunto ali
[01:13:41 - 01:13:42] o grau de ansiedade.
[01:13:42 - 01:13:42] Pergunta ali.
[01:13:43 - 01:13:43] Por quê?
[01:13:43 - 01:13:44] Porque, assim,
[01:13:44 - 01:13:45] você usou o e-book
[01:13:45 - 01:13:47] para ter o grau de ansiedade
[01:13:47 - 01:13:47] dele.
[01:13:48 - 01:13:49] Agora que você tem...
[01:13:49 - 01:13:50] Você pode montar
[01:13:50 - 01:13:52] um outro e-mail específico
[01:13:52 - 01:13:53] para aquele grau de ansiedade.
[01:13:54 - 01:13:54] Entendi.
[01:13:55 - 01:13:55] Entendeu, né?
[01:13:55 - 01:13:56] Ah, Luiz, vamos supor assim.
[01:13:57 - 01:13:58] Eu tenho aqui
[01:13:58 - 01:14:00] algumas psicólogas
[01:14:00 - 01:14:01] que são parceiras,
[01:14:01 - 01:14:01] por exemplo,
[01:14:02 - 01:14:04] ou então você tem link
[01:14:04 - 01:14:06] de afiliado de algum curso,
[01:14:06 - 01:14:06] por exemplo,
[01:14:07 - 01:14:07] você pode mandar
[01:14:07 - 01:14:08] o link do curso
[01:14:08 - 01:14:09] de acordo com o que
[01:14:09 - 01:14:11] ele te respondeu.
[01:14:11 - 01:14:12] Então, assim,
[01:14:12 - 01:14:12] você vai usar
[01:14:12 - 01:14:14] esse material seu
[01:14:14 - 01:14:15] para obter informação.
[01:14:16 - 01:14:16] Aí você vem aqui,
[01:14:16 - 01:14:17] segmento,
[01:14:17 - 01:14:18] esses caras, não?
[01:14:18 - 01:14:18] Assim,
[01:14:18 - 01:14:19] é aquela história,
[01:14:19 - 01:14:19] Rose.
[01:14:19 - 01:14:20] Esse primeiro,
[01:14:20 - 01:14:21] vamos dizer,
[01:14:21 - 01:14:22] você perdeu.
[01:14:22 - 01:14:23] Você deu para ele
[01:14:23 - 01:14:23] um conteúdo
[01:14:23 - 01:14:25] para ele te dar
[01:14:25 - 01:14:26] os dados dele.
[01:14:26 - 01:14:27] A partir dos próximos,
[01:14:28 - 01:14:29] com base nos dados dele,
[01:14:30 - 01:14:30] você oferece
[01:14:30 - 01:14:32] os materiais, não?
[01:14:32 - 01:14:32] Vamos supor,
[01:14:32 - 01:14:34] você poderia perguntar,
[01:14:34 - 01:14:34] Rose,
[01:14:34 - 01:14:38] qual o melhor formato
[01:14:38 - 01:14:39] ele prefere
[01:14:39 - 01:14:40] de conteúdo?
[01:14:40 - 01:14:41] Texto,
[01:14:41 - 01:14:41] vídeo
[01:14:41 - 01:14:43] ou áudio,
[01:14:43 - 01:14:43] por exemplo?
[01:14:44 - 01:14:46] também é uma pergunta
[01:14:46 - 01:14:47] legal de você fazer.
[01:14:47 - 01:14:48] Aí você viu lá
[01:14:48 - 01:14:49] que teve 50 pessoas
[01:14:49 - 01:14:50] que falou que é vídeo
[01:14:50 - 01:14:51] e teve duas
[01:14:51 - 01:14:52] que falou que é texto,
[01:14:53 - 01:14:53] você já sabe
[01:14:53 - 01:14:54] que é melhor montar vídeo.
[01:14:56 - 01:14:56] Então, assim,
[01:14:56 - 01:14:57] nem sempre
[01:14:57 - 01:14:58] eu vou segmentar
[01:14:58 - 01:14:59] uns dados,
[01:14:59 - 01:14:59] mas eu vou utilizar
[01:14:59 - 01:15:00] para alguma coisa,
[01:15:00 - 01:15:00] entendeu?
[01:15:01 - 01:15:02] Montar um relatório
[01:15:02 - 01:15:04] ou ter essa
[01:15:04 - 01:15:05] noção aí, né?
[01:15:07 - 01:15:07] Entendi.
[01:15:08 - 01:15:10] E o formulário?
[01:15:10 - 01:15:10] Porque eu achei
[01:15:10 - 01:15:11] o formulário, assim,
[01:15:11 - 01:15:14] muito amarrado, assim,
[01:15:14 - 01:15:16] vai ter como,
[01:15:16 - 01:15:17] você vai explicar
[01:15:17 - 01:15:18] como a gente pode
[01:15:18 - 01:15:21] fazer esse formulário
[01:15:21 - 01:15:21] melhor?
[01:15:23 - 01:15:25] É, o fórmulo do Maltic,
[01:15:25 - 01:15:25] ele é simples mesmo,
[01:15:26 - 01:15:26] assim,
[01:15:26 - 01:15:27] ele é um formulário
[01:15:27 - 01:15:28] bem simples, né?
[01:15:29 - 01:15:30] Uma outra maneira
[01:15:30 - 01:15:30] que tem, Rose,
[01:15:30 - 01:15:32] é você usar o Elementor,
[01:15:32 - 01:15:32] por exemplo,
[01:15:33 - 01:15:35] e os dados passarem
[01:15:35 - 01:15:35] por uma integração
[01:15:35 - 01:15:36] e vir para o Maltic.
[01:15:37 - 01:15:38] Você vai ter um formulário
[01:15:38 - 01:15:39] maior que te dá
[01:15:39 - 01:15:40] muito mais trabalho,
[01:15:40 - 01:15:41] um formulário melhor,
[01:15:41 - 01:15:41] vamos dizer assim.
[01:15:42 - 01:15:43] O do Maltic,
[01:15:43 - 01:15:45] ele resolve 100%
[01:15:45 - 01:15:45] do seu problema,
[01:15:45 - 01:15:46] mas ele é feinho,
[01:15:46 - 01:15:47] vamos usar a palavra
[01:15:47 - 01:15:48] feinho, né?
[01:15:48 - 01:15:50] Ele é meio...
[01:15:50 - 01:15:50] Mas, assim,
[01:15:50 - 01:15:52] eu vou dar algumas dicas
[01:15:52 - 01:15:52] de como que você
[01:15:52 - 01:15:53] vai poder formatar ele.
[01:15:54 - 01:15:54] Até tem um...
[01:15:54 - 01:15:56] Eu montei um snippet,
[01:15:56 - 01:15:57] um trecho de código,
[01:15:58 - 01:15:59] onde a gente preenche
[01:15:59 - 01:16:00] algumas informações
[01:16:00 - 01:16:00] específicas,
[01:16:00 - 01:16:02] copia e cola no site,
[01:16:02 - 01:16:02] ele já formata,
[01:16:02 - 01:16:03] entendeu?
[01:16:04 - 01:16:05] Mas vai dar uma carinha
[01:16:05 - 01:16:06] melhor para ele,
[01:16:06 - 01:16:07] dar uma carinha
[01:16:07 - 01:16:08] bem melhor para ele,
[01:16:08 - 01:16:08] entendeu?
[01:16:08 - 01:16:09] Do formulário, né?
[01:16:11 - 01:16:12] Outra questão também
[01:16:12 - 01:16:13] em relação a isso daí, né?
[01:16:14 - 01:16:15] Geralmente,
[01:16:15 - 01:16:16] você vai usar um tema
[01:16:16 - 01:16:17] no WordPress,
[01:16:17 - 01:16:17] por exemplo,
[01:16:17 - 01:16:18] para quem usa o WordPress,
[01:16:19 - 01:16:19] e esse tema
[01:16:19 - 01:16:21] já formata formulários.
[01:16:22 - 01:16:22] A gente até fala, né?
[01:16:23 - 01:16:24] Sempre que você
[01:16:24 - 01:16:25] for comprar um tema
[01:16:25 - 01:16:26] ou for usar um tema,
[01:16:27 - 01:16:28] pergunte em algum fórum,
[01:16:29 - 01:16:30] pesquise um pouquinho,
[01:16:30 - 01:16:31] vê se ele tem essa opção,
[01:16:31 - 01:16:33] ele também formata formulários.
[01:16:33 - 01:16:34] Porque a parte boa
[01:16:34 - 01:16:36] é que o formulário
[01:16:36 - 01:16:36] fica com a cara
[01:16:36 - 01:16:37] do restante do site.
[01:16:38 - 01:16:39] Ele vai acompanhar
[01:16:39 - 01:16:40] o restante do site,
[01:16:40 - 01:16:40] entendeu?
[01:16:40 - 01:16:41] Não precisa você,
[01:16:41 - 01:16:42] você não precisa se preocupar
[01:16:42 - 01:16:44] em formatar o formulário
[01:16:44 - 01:16:45] e não precisa se preocupar
[01:16:45 - 01:16:46] também, assim,
[01:16:46 - 01:16:48] quer dizer, né?
[01:16:48 - 01:16:49] Não se preocupar, né?
[01:16:49 - 01:16:50] Mas ele está de acordo
[01:16:50 - 01:16:51] com o restante
[01:16:51 - 01:16:52] do visual em torno ali,
[01:16:52 - 01:16:52] entendeu?
[01:16:54 - 01:16:54] Entendi.
[01:16:56 - 01:16:56] Certo.
[01:16:57 - 01:16:58] Então, porque às vezes
[01:16:58 - 01:16:59] a gente fala assim, né,
[01:16:59 - 01:17:00] que para converter
[01:17:00 - 01:17:01] as pessoas não gostam
[01:17:01 - 01:17:03] de ficar dando muito, né?
[01:17:03 - 01:17:04] Quanto menos coisa
[01:17:04 - 01:17:06] você pedir, melhor, né?
[01:17:06 - 01:17:07] Sim.
[01:17:07 - 01:17:08] Mas aí...
[01:17:08 - 01:17:10] Outra opção, Rosa,
[01:17:10 - 01:17:10] que assim,
[01:17:10 - 01:17:11] a gente vai ter também
[01:17:11 - 01:17:12] na parte de track avançado,
[01:17:13 - 01:17:15] é você não perguntar
[01:17:15 - 01:17:16] em formulário,
[01:17:17 - 01:17:18] mas você utilizar e-mail
[01:17:18 - 01:17:19] para fazer isso daí.
[01:17:19 - 01:17:20] Então, imagina o seguinte,
[01:17:21 - 01:17:24] eu te pedi só o seu e-mail.
[01:17:25 - 01:17:25] Então, você me...
[01:17:25 - 01:17:27] No seu e-book lá,
[01:17:27 - 01:17:28] por exemplo,
[01:17:28 - 01:17:29] o formulário dele
[01:17:29 - 01:17:30] só pede o e-mail da pessoa.
[01:17:31 - 01:17:32] Aí a pessoa manda.
[01:17:33 - 01:17:35] Aí você pega e fala assim,
[01:17:35 - 01:17:36] ó, você me dá o e-book,
[01:17:37 - 01:17:37] beleza, né?
[01:17:38 - 01:17:39] Dois dias depois,
[01:17:39 - 01:17:40] você manda um outro e-mail
[01:17:40 - 01:17:41] para mim.
[01:17:42 - 01:17:43] Nesse e-mail,
[01:17:44 - 01:17:45] você vai ter três links
[01:17:45 - 01:17:46] nesse e-mail.
[01:17:47 - 01:17:48] E você vai...
[01:17:48 - 01:17:50] E de acordo com o que eu clicar ali
[01:17:50 - 01:17:51] para poder acessar
[01:17:51 - 01:17:51] um outro material,
[01:17:52 - 01:17:53] eu estou te respondendo.
[01:17:54 - 01:17:54] Entendeu?
[01:17:55 - 01:17:56] Então, imagina que
[01:17:56 - 01:17:57] se eu clicar no link,
[01:17:58 - 01:17:59] ah, significa que eu sou
[01:17:59 - 01:18:01] um cara menos ansioso.
[01:18:01 - 01:18:03] Mas você usou outra maneira
[01:18:03 - 01:18:04] de me convencer.
[01:18:05 - 01:18:05] Entendeu?
[01:18:05 - 01:18:06] Entendeu ou não?
[01:18:06 - 01:18:07] Por exemplo, assim, ó.
[01:18:07 - 01:18:09] Olha, eu tenho um artigo
[01:18:09 - 01:18:10] aqui no meu site
[01:18:10 - 01:18:12] que ajuda você a identificar
[01:18:12 - 01:18:14] se você está começando
[01:18:14 - 01:18:15] a ter ansiedade.
[01:18:15 - 01:18:16] Se eu cliquei lá,
[01:18:16 - 01:18:17] você pode marcar.
[01:18:17 - 01:18:18] assim, no Malte,
[01:18:18 - 01:18:20] você pode criar uma campanha
[01:18:20 - 01:18:20] para poder marcar
[01:18:20 - 01:18:21] que o Luiz está
[01:18:21 - 01:18:22] no início da sociedade.
[01:18:23 - 01:18:23] Entendeu ou não?
[01:18:24 - 01:18:25] No corpo desse e-mail,
[01:18:25 - 01:18:26] você pode pôr assim,
[01:18:27 - 01:18:28] se você acha
[01:18:28 - 01:18:29] que você já está
[01:18:29 - 01:18:31] num grau mais avançado,
[01:18:31 - 01:18:33] eu também posso te ajudar.
[01:18:33 - 01:18:34] E é um link isso daí.
[01:18:34 - 01:18:35] Então, se o cara clicar ali,
[01:18:35 - 01:18:36] você já marca
[01:18:36 - 01:18:36] que ele está
[01:18:36 - 01:18:37] num grau mais avançado.
[01:18:37 - 01:18:38] Então, são maneiras
[01:18:38 - 01:18:39] de você conseguir
[01:18:39 - 01:18:40] a mesma coisa.
[01:18:40 - 01:18:40] Entendeu ou não?
[01:18:41 - 01:18:42] ou no formulário
[01:18:42 - 01:18:43] que realmente
[01:18:43 - 01:18:45] tem gente que não gosta mesmo,
[01:18:46 - 01:18:47] dependendo do público, né?
[01:18:47 - 01:18:49] Mas também tem esses truques aí, sabe?
[01:18:49 - 01:18:50] De acordo com o que você manda,
[01:18:51 - 01:18:52] você está também analisando o cara,
[01:18:52 - 01:18:53] entendeu?
[01:18:53 - 01:18:53] Se você clicar aqui,
[01:18:54 - 01:18:54] se você clicar ali,
[01:18:54 - 01:18:54] entendeu?
[01:18:55 - 01:18:57] É, isso é legal.
[01:18:58 - 01:18:59] É um truque, né?
[01:18:59 - 01:19:00] É um outro truque, né?
[01:19:00 - 01:19:01] Ao longo dos e-mails,
[01:19:01 - 01:19:03] você colocar essas armadilhas aí,
[01:19:03 - 01:19:04] esses checkpoints aí, né?
[01:19:04 - 01:19:05] Então, se o Luiz clicou ali,
[01:19:06 - 01:19:06] opa,
[01:19:06 - 01:19:07] clicou nesse link aqui,
[01:19:07 - 01:19:07] ó,
[01:19:08 - 01:19:09] marca ele como tal coisa,
[01:19:09 - 01:19:09] entendeu?
[01:19:10 - 01:19:11] Na campanha lá,
[01:19:11 - 01:19:12] você pode criar uma campanha
[01:19:12 - 01:19:12] para fazer isso daí, entendeu?
[01:19:13 - 01:19:14] Então, todo mundo
[01:19:14 - 01:19:15] que baixou o ativo
[01:19:15 - 01:19:17] que vai para um artigo
[01:19:17 - 01:19:18] sobre início de ansiedade,
[01:19:19 - 01:19:20] você pode criar um segmento
[01:19:20 - 01:19:22] que quem baixou esse ativo,
[01:19:22 - 01:19:25] uma campanha que só vai...
[01:19:25 - 01:19:26] Voltou?
[01:19:29 - 01:19:29] Oi?
[01:19:30 - 01:19:31] Voltou?
[01:19:31 - 01:19:31] Travou, pessoal?
[01:19:32 - 01:19:34] Para mim, travou.
[01:19:34 - 01:19:35] Para mim, está ok aqui.
[01:19:35 - 01:19:36] Está bom, hein?
[01:19:36 - 01:19:37] Então, diga assim,
[01:19:37 - 01:19:40] você poderia criar um segmento
[01:19:40 - 01:19:41] que vai baixar esse ativo.
[01:19:42 - 01:19:43] A gente pode até depois
[01:19:43 - 01:19:44] montar um desse, né?
[01:19:44 - 01:19:46] Na aula.
[01:19:46 - 01:19:47] De poder fazer isso daí, sabe?
[01:19:47 - 01:19:48] Porque é uma outra maneira
[01:19:48 - 01:19:49] que tem de você poder
[01:19:49 - 01:19:50] analisar o contato
[01:19:50 - 01:19:52] sem pedir informação para ele,
[01:19:52 - 01:19:52] entendeu?
[01:19:53 - 01:19:53] Você vai pegar
[01:19:53 - 01:19:55] o que ele navega ali.
[01:19:55 - 01:19:56] No meu caso, Rose,
[01:19:56 - 01:19:56] por exemplo,
[01:19:57 - 01:19:58] eu tenho um segmento ali
[01:19:58 - 01:19:59] que eu tenho três artigos
[01:19:59 - 01:20:00] no meu site que é
[01:20:00 - 01:20:02] como atualizar o Maltic,
[01:20:02 - 01:20:03] como limpar o cache do Maltic
[01:20:03 - 01:20:04] e como arrumar
[01:20:04 - 01:20:05] as crons do Maltic.
[01:20:06 - 01:20:06] Geralmente,
[01:20:07 - 01:20:07] quem acessa
[01:20:07 - 01:20:08] um desses três artigos
[01:20:08 - 01:20:10] ou quem acessar os três,
[01:20:10 - 01:20:11] eu considero
[01:20:11 - 01:20:12] que é um cara em apuros,
[01:20:12 - 01:20:14] é um possível cliente.
[01:20:15 - 01:20:15] Entendeu não?
[01:20:15 - 01:20:15] Exato.
[01:20:16 - 01:20:16] Porque ele foi
[01:20:16 - 01:20:18] um artigo de arrumar.
[01:20:18 - 01:20:19] Se ele quer arrumar,
[01:20:19 - 01:20:20] é porque está com problema.
[01:20:20 - 01:20:21] Entendeu não?
[01:20:21 - 01:20:22] Agora, vamos supor assim,
[01:20:22 - 01:20:23] eu tenho alguns artigos
[01:20:23 - 01:20:24] que são totalmente, assim,
[01:20:24 - 01:20:26] teóricos, vamos dizer assim.
[01:20:26 - 01:20:27] Então,
[01:20:27 - 01:20:28] dicas para montar
[01:20:28 - 01:20:29] newsletter,
[01:20:30 - 01:20:31] dicas, não sei o quê.
[01:20:31 - 01:20:32] Esses que são dicas,
[01:20:33 - 01:20:33] o cara que procura
[01:20:33 - 01:20:34] uma dica,
[01:20:35 - 01:20:36] ele está com alguma dúvida
[01:20:36 - 01:20:37] ou então ele está
[01:20:37 - 01:20:37] sem algum tipo
[01:20:37 - 01:20:38] de inspiração.
[01:20:39 - 01:20:40] Já é um outro público
[01:20:40 - 01:20:40] para mim.
[01:20:41 - 01:20:41] Então,
[01:20:41 - 01:20:42] eu não estou nem
[01:20:42 - 01:20:43] perguntando para ele
[01:20:43 - 01:20:44] num formulário,
[01:20:44 - 01:20:45] eu estou analisando ele
[01:20:45 - 01:20:47] pelo que ele está fazendo ali
[01:20:47 - 01:20:48] para poder colocar ele
[01:20:48 - 01:20:49] num grupinho específico,
[01:20:49 - 01:20:50] entendeu?
[01:20:51 - 01:20:52] Entendi.
[01:20:52 - 01:20:53] É legal.
[01:20:55 - 01:20:56] Pessoal,
[01:20:56 - 01:20:56] alguém tem mais alguma
[01:20:56 - 01:20:57] pergunta aqui
[01:20:57 - 01:20:59] na questão dos segmentos?
[01:21:00 - 01:21:01] Posso continuar aqui?
[01:21:02 - 01:21:03] Tem um último aqui,
[01:21:03 - 01:21:05] que é um caso
[01:21:05 - 01:21:06] que eu quero falar para vocês,
[01:21:06 - 01:21:07] que é esse daqui.
[01:21:09 - 01:21:10] Membro desse segmento.
[01:21:12 - 01:21:13] No Maltic 4,
[01:21:13 - 01:21:14] no 3 também acho
[01:21:14 - 01:21:15] que você pode verificar
[01:21:15 - 01:21:16] se a pessoa faz parte
[01:21:16 - 01:21:17] de uma campanha.
[01:21:17 - 01:21:18] Então,
[01:21:18 - 01:21:19] eu posso segmentar
[01:21:19 - 01:21:19] todo mundo
[01:21:19 - 01:21:20] que está numa campanha
[01:21:20 - 01:21:22] ou que não está na campanha,
[01:21:22 - 01:21:23] nesse caso aqui.
[01:21:23 - 01:21:24] Mas esse segmento aqui
[01:21:24 - 01:21:25] é ok.
[01:21:25 - 01:21:26] Mas esse segmento aqui,
[01:21:26 - 01:21:27] que é o membro,
[01:21:27 - 01:21:28] essa opção,
[01:21:28 - 01:21:29] que é o membro
[01:21:29 - 01:21:30] de um segmento,
[01:21:31 - 01:21:31] aqui,
[01:21:31 - 01:21:32] o que eu estou fazendo
[01:21:32 - 01:21:33] aqui no Maltic?
[01:21:33 - 01:21:35] Eu estou verificando
[01:21:35 - 01:21:36] se o Luiz
[01:21:36 - 01:21:37] faz parte
[01:21:37 - 01:21:39] de um outro segmento.
[01:21:40 - 01:21:41] Esse cara aqui,
[01:21:41 - 01:21:43] num Maltic pequeno,
[01:21:43 - 01:21:44] um Maltic tem pouco contato,
[01:21:45 - 01:21:46] pouco segmento,
[01:21:46 - 01:21:47] não tem problema.
[01:21:47 - 01:21:49] Mas em Maltics maiores,
[01:21:49 - 01:21:51] em Maltic que tem muito contato,
[01:21:51 - 01:21:53] muito segmento,
[01:21:53 - 01:21:54] esse cara aqui
[01:21:54 - 01:21:55] é o responsável
[01:21:55 - 01:21:56] por grandes travamentos.
[01:21:57 - 01:21:57] Então,
[01:21:57 - 01:21:58] eu conselho vocês
[01:21:58 - 01:22:00] a tentar usar
[01:22:00 - 01:22:01] o menos possível
[01:22:01 - 01:22:02] esse cara aqui.
[01:22:03 - 01:22:04] Ele não é ruim,
[01:22:04 - 01:22:05] não é bugado.
[01:22:06 - 01:22:06] É que a maneira
[01:22:06 - 01:22:07] como ele funciona
[01:22:07 - 01:22:09] num Maltic grande
[01:22:09 - 01:22:10] pode gerar problema.
[01:22:11 - 01:22:12] Ainda mais
[01:22:12 - 01:22:13] se você não tiver
[01:22:13 - 01:22:13] recurso.
[01:22:14 - 01:22:14] Ah, Luiz,
[01:22:14 - 01:22:15] eu rodo
[01:22:15 - 01:22:15] o meu Maltic
[01:22:15 - 01:22:17] lá no RDS,
[01:22:17 - 01:22:17] que é um baita
[01:22:17 - 01:22:18] de um banco.
[01:22:18 - 01:22:19] Beleza.
[01:22:19 - 01:22:21] Mas na grande
[01:22:21 - 01:22:22] maioria dos Maltics
[01:22:22 - 01:22:23] que não estão
[01:22:23 - 01:22:24] rodando no RDS,
[01:22:24 - 01:22:25] que é um baita
[01:22:25 - 01:22:25] de um banco de dados,
[01:22:26 - 01:22:27] esse cara aqui
[01:22:27 - 01:22:28] vai dar problema.
[01:22:28 - 01:22:28] Então,
[01:22:29 - 01:22:29] eu falo assim,
[01:22:29 - 01:22:30] olha gente,
[01:22:30 - 01:22:30] se tem uma coisa
[01:22:30 - 01:22:31] que você tem
[01:22:31 - 01:22:32] que fugir
[01:22:32 - 01:22:33] no Maltic
[01:22:33 - 01:22:34] é usar
[01:22:34 - 01:22:34] essa opção
[01:22:34 - 01:22:35] de segmento aí.
[01:22:36 - 01:22:36] porque ela vai,
[01:22:37 - 01:22:38] porque o que acontece,
[01:22:38 - 01:22:38] pessoal?
[01:22:38 - 01:22:39] Antes de rodar
[01:22:39 - 01:22:40] esse segmento,
[01:22:40 - 01:22:41] o Maltic
[01:22:41 - 01:22:41] vai rodar o outro.
[01:22:43 - 01:22:43] Então,
[01:22:43 - 01:22:44] imagina que você
[01:22:44 - 01:22:44] vem aqui
[01:22:44 - 01:22:45] e coloca aqui,
[01:22:45 - 01:22:46] dois segmentos aqui.
[01:22:47 - 01:22:48] O Maltic
[01:22:48 - 01:22:48] vai,
[01:22:48 - 01:22:49] para rodar
[01:22:49 - 01:22:50] esse segmento aqui,
[01:22:50 - 01:22:51] ele vai primeiro
[01:22:51 - 01:22:52] rodar o conversões,
[01:22:53 - 01:22:53] ele vai rodar
[01:22:53 - 01:22:54] o e-book
[01:22:54 - 01:22:54] integrações
[01:22:54 - 01:22:55] da N2N
[01:22:55 - 01:22:56] para daí
[01:22:56 - 01:22:57] rodar esse segmento aqui.
[01:22:57 - 01:22:58] O problema é
[01:22:58 - 01:23:00] quanto tempo demora
[01:23:00 - 01:23:00] para tudo isso daí?
[01:23:01 - 01:23:02] Ou será que tem
[01:23:02 - 01:23:03] memória o suficiente
[01:23:03 - 01:23:05] para rodar tudo isso?
[01:23:05 - 01:23:07] Eles individualmente,
[01:23:07 - 01:23:07] beleza,
[01:23:08 - 01:23:09] mas nesse caso aqui
[01:23:09 - 01:23:09] eu estou rodando
[01:23:09 - 01:23:10] três segmentos.
[01:23:11 - 01:23:11] Eu estou rodando
[01:23:11 - 01:23:12] outros dois
[01:23:12 - 01:23:13] mais esse.
[01:23:14 - 01:23:14] Então,
[01:23:14 - 01:23:16] a chance de extrapolar
[01:23:16 - 01:23:17] ali os recursos
[01:23:17 - 01:23:17] da sua máquina
[01:23:17 - 01:23:19] é muito grande.
[01:23:20 - 01:23:20] Então,
[01:23:20 - 01:23:21] não é proibido,
[01:23:21 - 01:23:22] tá gente?
[01:23:22 - 01:23:23] Mas eu não uso
[01:23:23 - 01:23:24] nenhum segmento assim.
[01:23:24 - 01:23:25] Se você fala,
[01:23:25 - 01:23:26] Luiz,
[01:23:26 - 01:23:27] você diz o quê?
[01:23:29 - 01:23:29] Foge,
[01:23:29 - 01:23:30] pula,
[01:23:31 - 01:23:31] entendeu?
[01:23:33 - 01:23:34] Evita usar o máximo,
[01:23:34 - 01:23:35] tá gente?
[01:23:35 - 01:23:36] Esses segmentos
[01:23:36 - 01:23:39] dentro de outro segmento
[01:23:39 - 01:23:39] que a gente chama,
[01:23:40 - 01:23:40] porque isso aí
[01:23:40 - 01:23:42] tende a ter um problema
[01:23:42 - 01:23:43] de desempenho no Maltic,
[01:23:43 - 01:23:44] até travamento mesmo
[01:23:44 - 01:23:45] do Maltic.
[01:23:46 - 01:23:46] Agora, Luiz,
[01:23:46 - 01:23:47] meu banco é pequenininho,
[01:23:48 - 01:23:49] beleza,
[01:23:49 - 01:23:51] mas até no pequenininho,
[01:23:51 - 01:23:52] se puder evitar,
[01:23:53 - 01:23:53] melhor,
[01:23:53 - 01:23:54] para poder
[01:23:54 - 01:23:55] não ter problema.
[01:23:55 - 01:23:56] Tá bom, gente?
[01:23:56 - 01:23:57] Essa questão aqui?
[01:23:59 - 01:24:00] Alguém tem alguma
[01:24:00 - 01:24:00] pergunta em relação
[01:24:00 - 01:24:01] a isso daí?
[01:24:05 - 01:24:06] Então,
[01:24:06 - 01:24:07] antes de finalizar aqui,
[01:24:07 - 01:24:07] deixa eu só mostrar
[01:24:07 - 01:24:09] para vocês mais um aqui,
[01:24:09 - 01:24:10] cadê?
[01:24:14 - 01:24:15] Que são os...
[01:24:15 - 01:24:17] Aqui,
[01:24:17 - 01:24:18] eu vou ter
[01:24:18 - 01:24:20] é o bounce,
[01:24:21 - 01:24:22] é o e-mail aqui,
[01:24:22 - 01:24:23] e-mail,
[01:24:23 - 01:24:26] e-mail rejeitado,
[01:24:26 - 01:24:27] e-mail
[01:24:27 - 01:24:29] removido,
[01:24:29 - 01:24:31] eu vou ter o...
[01:24:31 - 01:24:35] eu vou ter o...
[01:24:35 - 01:24:35] aqui, ó,
[01:24:35 - 01:24:37] então eu tenho...
[01:24:37 - 01:24:38] Pessoal,
[01:24:38 - 01:24:39] quem...
[01:24:39 - 01:24:40] você,
[01:24:40 - 01:24:41] ao longo do corpo
[01:24:41 - 01:24:42] do seu e-mail lá,
[01:24:43 - 01:24:44] você vai colocar lá
[01:24:44 - 01:24:44] um campinho
[01:24:44 - 01:24:45] para a pessoa
[01:24:45 - 01:24:47] poder se desinscrever,
[01:24:47 - 01:24:47] certo?
[01:24:47 - 01:24:49] Ela pode cancelar
[01:24:49 - 01:24:50] a inscrição dela
[01:24:50 - 01:24:51] na sua lista de e-mail.
[01:24:51 - 01:24:52] Por lei,
[01:24:52 - 01:24:53] você é obrigado
[01:24:53 - 01:24:54] a colocar isso daí.
[01:24:54 - 01:24:55] E não é só
[01:24:55 - 01:24:56] questão da lei, né,
[01:24:56 - 01:24:57] porque apesar
[01:24:57 - 01:24:58] da gente ser brasileiro,
[01:24:58 - 01:24:58] né,
[01:24:58 - 01:24:59] a gente ri muito
[01:24:59 - 01:24:59] na cara da lei,
[01:25:00 - 01:25:02] é uma questão técnica
[01:25:02 - 01:25:03] que os provedores
[01:25:03 - 01:25:04] também estão olhando.
[01:25:05 - 01:25:05] Então,
[01:25:05 - 01:25:06] nesse caso aqui,
[01:25:06 - 01:25:06] né,
[01:25:07 - 01:25:08] é...
[01:25:08 - 01:25:09] é importante
[01:25:09 - 01:25:11] ficar atento
[01:25:11 - 01:25:11] e colocar sempre.
[01:25:12 - 01:25:12] Quando a gente
[01:25:12 - 01:25:13] chegar na parte de e-mail,
[01:25:14 - 01:25:14] eu vou mostrar
[01:25:14 - 01:25:15] como é que eu ponho
[01:25:15 - 01:25:15] direitinho lá,
[01:25:16 - 01:25:16] mas o que acontece?
[01:25:17 - 01:25:17] O mount que deixa
[01:25:17 - 01:25:18] é eu poder filtrar
[01:25:18 - 01:25:19] esses contatos aí.
[01:25:20 - 01:25:20] Então,
[01:25:20 - 01:25:21] eu posso,
[01:25:22 - 01:25:22] por exemplo,
[01:25:22 - 01:25:22] aqui, ó,
[01:25:22 - 01:25:24] é o inscrição
[01:25:24 - 01:25:25] cancelada manualmente.
[01:25:26 - 01:25:26] Então,
[01:25:27 - 01:25:28] se tiver como não,
[01:25:28 - 01:25:28] né,
[01:25:29 - 01:25:30] a inscrição não
[01:25:30 - 01:25:31] foi cancelada,
[01:25:31 - 01:25:31] ou seja,
[01:25:32 - 01:25:33] ele é um cara ativo
[01:25:33 - 01:25:34] na minha base.
[01:25:34 - 01:25:36] Se aqui for sim,
[01:25:36 - 01:25:37] a pessoa pediu
[01:25:37 - 01:25:38] pra sair da base.
[01:25:39 - 01:25:40] O que acontece,
[01:25:40 - 01:25:40] pessoal?
[01:25:40 - 01:25:41] É...
[01:25:41 - 01:25:42] Caso o contato
[01:25:42 - 01:25:43] esteja marcado
[01:25:43 - 01:25:44] como bounce
[01:25:44 - 01:25:45] ou como subscribe,
[01:25:45 - 01:25:45] né,
[01:25:45 - 01:25:45] que é o nome
[01:25:45 - 01:25:46] que a gente dá
[01:25:46 - 01:25:46] pra isso daqui,
[01:25:47 - 01:25:48] mesmo que ele
[01:25:48 - 01:25:49] entrar nesse segmento,
[01:25:49 - 01:25:49] mesmo que ele
[01:25:49 - 01:25:50] entrar numa campanha,
[01:25:50 - 01:25:51] mesmo que ele
[01:25:51 - 01:25:52] vá com um podcast,
[01:25:53 - 01:25:53] o mount que não
[01:25:53 - 01:25:54] manda o e-mail
[01:25:54 - 01:25:54] pra ele.
[01:25:55 - 01:25:56] O problema
[01:25:56 - 01:25:57] é que assim,
[01:25:57 - 01:25:58] e se for um volume
[01:25:58 - 01:25:59] grande, gente?
[01:25:59 - 01:26:00] Você vai ter que
[01:26:00 - 01:26:01] processar tudo isso daí
[01:26:01 - 01:26:02] pra chegar na hora
[01:26:02 - 01:26:03] lá ele não enviar?
[01:26:04 - 01:26:05] O legal
[01:26:05 - 01:26:06] é você já nem
[01:26:06 - 01:26:07] processar esses caras
[01:26:07 - 01:26:08] aqui, né?
[01:26:08 - 01:26:09] A gente conversou já
[01:26:09 - 01:26:10] sobre não apagar
[01:26:10 - 01:26:11] eles da base,
[01:26:11 - 01:26:12] deixa lá marcando
[01:26:12 - 01:26:13] que ele é um bounce,
[01:26:13 - 01:26:14] né,
[01:26:14 - 01:26:14] pra nunca mais
[01:26:14 - 01:26:15] mandar um e-mail
[01:26:15 - 01:26:15] pra ele.
[01:26:16 - 01:26:16] Mas assim,
[01:26:16 - 01:26:17] ah, Luiz,
[01:26:17 - 01:26:18] eu vou montar um segmento
[01:26:18 - 01:26:19] pra mandar uma newsletter.
[01:26:20 - 01:26:21] Qual que é a dica
[01:26:21 - 01:26:22] que você dá?
[01:26:22 - 01:26:22] É a pessoa,
[01:26:22 - 01:26:22] olha,
[01:26:22 - 01:26:23] já coloca
[01:26:23 - 01:26:25] pra entrar nesse segmento
[01:26:25 - 01:26:26] todo mundo que é ativo.
[01:26:27 - 01:26:28] Então o Maltic tem
[01:26:28 - 01:26:31] inscrição cancelada manualmente
[01:26:31 - 01:26:32] são as pessoas
[01:26:32 - 01:26:34] que solicitaram
[01:26:34 - 01:26:35] o cancelamento.
[01:26:36 - 01:26:38] E-mail rejeitado
[01:26:38 - 01:26:39] são pessoas
[01:26:39 - 01:26:40] que o seu SMTP
[01:26:40 - 01:26:41] informou pro Maltic
[01:26:41 - 01:26:43] que é um bounce.
[01:26:44 - 01:26:44] Não,
[01:26:44 - 01:26:45] então tudo aqui é não.
[01:26:46 - 01:26:48] Então é um bounce,
[01:26:48 - 01:26:49] é um e-mail rejeitado?
[01:26:50 - 01:26:50] Não.
[01:26:51 - 01:26:53] É um e-mail removido?
[01:26:53 - 01:26:53] Ou seja,
[01:26:54 - 01:26:55] eu manualmente
[01:26:55 - 01:26:56] fui lá e removi
[01:26:56 - 01:26:56] esse cara?
[01:26:57 - 01:26:57] Não.
[01:26:58 - 01:26:59] Esse cara
[01:26:59 - 01:27:01] cancelou a inscrição?
[01:27:01 - 01:27:02] Não.
[01:27:02 - 01:27:03] Então ele vai entrar
[01:27:03 - 01:27:05] na minha lista.
[01:27:05 - 01:27:06] É um cara
[01:27:06 - 01:27:07] que ele pode receber e-mail.
[01:27:08 - 01:27:11] Se o e-mail é rejeitado
[01:27:11 - 01:27:12] ou se ele
[01:27:12 - 01:27:13] foi removido manualmente
[01:27:13 - 01:27:14] ou se ele
[01:27:14 - 01:27:14] cancelou a inscrição,
[01:27:15 - 01:27:16] qualquer um desses três
[01:27:16 - 01:27:16] aqui, pessoal,
[01:27:17 - 01:27:18] o Maltic não vai mandar
[01:27:18 - 01:27:19] o e-mail pra ele.
[01:27:19 - 01:27:20] Então não tem por que
[01:27:20 - 01:27:21] eu perder tempo
[01:27:21 - 01:27:22] processamento
[01:27:22 - 01:27:23] com o cara
[01:27:23 - 01:27:24] que não vai receber e-mail.
[01:27:25 - 01:27:26] Então eu recomendo
[01:27:26 - 01:27:27] que vocês montem
[01:27:27 - 01:27:28] uma listinha lá,
[01:27:28 - 01:27:29] newsletter, por exemplo,
[01:27:30 - 01:27:31] um segmento newsletter
[01:27:31 - 01:27:32] e sempre coloque
[01:27:32 - 01:27:33] esses três aqui,
[01:27:33 - 01:27:35] usando o E ali.
[01:27:36 - 01:27:37] Então assim,
[01:27:37 - 01:27:38] não está cancelado,
[01:27:38 - 01:27:39] não é bounce
[01:27:39 - 01:27:41] e não pediu pra sair,
[01:27:41 - 01:27:42] então eu posso
[01:27:42 - 01:27:43] mandar e-mail
[01:27:43 - 01:27:43] pra esse cara aqui.
[01:27:44 - 01:27:45] Então assim,
[01:27:45 - 01:27:46] é uma questão pessoal
[01:27:46 - 01:27:47] do Maltic
[01:27:47 - 01:27:48] que te dá a informação
[01:27:48 - 01:27:50] e você conseguir
[01:27:50 - 01:27:51] economizar aí
[01:27:51 - 01:27:52] um pouquinho de memória,
[01:27:52 - 01:27:53] um pouquinho de CPU
[01:27:53 - 01:27:55] e até melhora a estatística.
[01:27:56 - 01:27:56] Porque se você parar
[01:27:56 - 01:27:57] pra pensar
[01:27:57 - 01:27:58] que se 10%
[01:27:58 - 01:27:59] da sua base
[01:27:59 - 01:28:00] é bounce
[01:28:00 - 01:28:02] e você tentar
[01:28:02 - 01:28:02] mandar um e-mail
[01:28:02 - 01:28:03] pra esses caras aí,
[01:28:04 - 01:28:05] a sua estatística
[01:28:05 - 01:28:05] vai estar errada
[01:28:05 - 01:28:06] em 10%,
[01:28:06 - 01:28:07] que entrou gente
[01:28:07 - 01:28:07] ali que não era pra entrar.
[01:28:08 - 01:28:09] Você já sabia
[01:28:09 - 01:28:10] que não ia nem abrir
[01:28:10 - 01:28:11] nem receber o e-mail,
[01:28:11 - 01:28:11] então você colocou ali,
[01:28:12 - 01:28:13] atrapalhou a conta.
[01:28:13 - 01:28:15] Então é sempre
[01:28:15 - 01:28:16] uma boa estratégia
[01:28:16 - 01:28:17] você
[01:28:17 - 01:28:19] não remover
[01:28:19 - 01:28:20] do Maltic,
[01:28:20 - 01:28:21] mas você remover
[01:28:21 - 01:28:22] das suas segmentações
[01:28:22 - 01:28:24] esses caras aí
[01:28:24 - 01:28:25] que não podem
[01:28:25 - 01:28:25] receber e-mail.
[01:28:27 - 01:28:27] Beleza, pessoal?
[01:28:27 - 01:28:28] Essa questão aqui
[01:28:28 - 01:28:29] desses três parâmetros,
[01:28:30 - 01:28:32] o e-mail rejeitado
[01:28:32 - 01:28:32] que é o bounce
[01:28:32 - 01:28:33] desse MTP,
[01:28:33 - 01:28:35] o e-mail removido
[01:28:35 - 01:28:35] que é quando você
[01:28:35 - 01:28:36] manualmente
[01:28:36 - 01:28:37] vai lá e marca
[01:28:37 - 01:28:38] que não quer mais
[01:28:38 - 01:28:39] falar com esse cara aí
[01:28:39 - 01:28:40] e o inscrição
[01:28:40 - 01:28:41] cancelada
[01:28:41 - 01:28:42] que é quando
[01:28:42 - 01:28:42] a pessoa
[01:28:42 - 01:28:43] pede pra sair.
[01:28:45 - 01:28:46] E por que
[01:28:46 - 01:28:46] que não remove
[01:28:46 - 01:28:47] de uma vez, Luiz?
[01:28:50 - 01:28:51] Você diz apagar ela?
[01:28:52 - 01:28:53] É, tipo,
[01:28:53 - 01:28:53] é um bounce,
[01:28:54 - 01:28:54] a pessoa
[01:28:54 - 01:28:55] quis sair.
[01:28:56 - 01:28:56] É porque depois
[01:28:56 - 01:28:57] ela pode voltar
[01:28:57 - 01:28:59] e aí eu vou ter
[01:28:59 - 01:28:59] problema de novo
[01:28:59 - 01:29:00] pra poder...
[01:29:00 - 01:29:01] porque, vamos supor assim,
[01:29:01 - 01:29:02] o bounce
[01:29:02 - 01:29:04] me custa
[01:29:04 - 01:29:05] eu mandar um e-mail
[01:29:05 - 01:29:06] pra ela
[01:29:06 - 01:29:07] e saber que ela não existe.
[01:29:08 - 01:29:09] Então, eu já
[01:29:09 - 01:29:10] perdi alguma coisa ali,
[01:29:10 - 01:29:12] alguma reputação,
[01:29:12 - 01:29:13] vamos dizer assim.
[01:29:13 - 01:29:15] Agora, se eu apagar ela
[01:29:15 - 01:29:16] e depois da manhã
[01:29:16 - 01:29:17] o meu E-N2N,
[01:29:17 - 01:29:18] o meu HubSpot
[01:29:18 - 01:29:19] de algum lugar
[01:29:19 - 01:29:19] injetar de novo
[01:29:19 - 01:29:20] aquele contato
[01:29:20 - 01:29:21] pneumático ali,
[01:29:21 - 01:29:22] eu vou de novo
[01:29:22 - 01:29:23] perder reputação
[01:29:23 - 01:29:23] pra poder verificar
[01:29:23 - 01:29:24] que ela não existe.
[01:29:25 - 01:29:27] Então, eu já
[01:29:27 - 01:29:27] prefiro saber
[01:29:27 - 01:29:28] sempre
[01:29:28 - 01:29:29] que aquele contato
[01:29:29 - 01:29:30] não existe
[01:29:30 - 01:29:31] do que eu ficar
[01:29:31 - 01:29:32] de tempos em tempos
[01:29:32 - 01:29:34] testando ali
[01:29:34 - 01:29:35] e perdendo ponto,
[01:29:35 - 01:29:35] vamos dizer assim, sabe?
[01:29:37 - 01:29:37] O mesmo
[01:29:37 - 01:29:39] pro cancelado, né?
[01:29:39 - 01:29:40] Quando a pessoa
[01:29:40 - 01:29:40] pede pra sair.
[01:29:41 - 01:29:42] Esse é pior,
[01:29:42 - 01:29:42] porque
[01:29:42 - 01:29:43] esse aí
[01:29:43 - 01:29:44] eu corro o risco
[01:29:44 - 01:29:45] de no próximo e-mail
[01:29:45 - 01:29:46] ela marcar lá
[01:29:46 - 01:29:47] que eu sou spam.
[01:29:48 - 01:29:49] E geralmente
[01:29:49 - 01:29:50] quando a pessoa
[01:29:50 - 01:29:51] pede pra sair
[01:29:51 - 01:29:51] de um e-mail
[01:29:51 - 01:29:54] e ela continua recebendo,
[01:29:54 - 01:29:55] é a pior coisa
[01:29:55 - 01:29:56] que você pode fazer.
[01:29:57 - 01:29:58] Porque aquele botãozinho
[01:29:58 - 01:29:59] spam ali
[01:29:59 - 01:29:59] é muito pior
[01:29:59 - 01:30:00] do que o montão
[01:30:00 - 01:30:01] de bounce,
[01:30:01 - 01:30:01] entendeu?
[01:30:02 - 01:30:02] O bounce
[01:30:02 - 01:30:03] não tem problema,
[01:30:03 - 01:30:04] o problema
[01:30:04 - 01:30:04] é a recorrência
[01:30:04 - 01:30:05] do bounce.
[01:30:05 - 01:30:06] Agora,
[01:30:06 - 01:30:06] o spam
[01:30:06 - 01:30:08] não pode acontecer.
[01:30:08 - 01:30:09] Na Amazon,
[01:30:09 - 01:30:10] por exemplo,
[01:30:10 - 01:30:11] Rosi,
[01:30:11 - 01:30:12] eles dão pra você
[01:30:12 - 01:30:14] em torno de 8%
[01:30:14 - 01:30:15] de taxa de bounce
[01:30:15 - 01:30:16] e 1%
[01:30:16 - 01:30:17] de taxa de spam.
[01:30:18 - 01:30:18] Então, sim,
[01:30:19 - 01:30:19] você pode ter
[01:30:19 - 01:30:20] 8% de bounce,
[01:30:21 - 01:30:21] mas tiver
[01:30:21 - 01:30:23] 1% de spam,
[01:30:23 - 01:30:24] corta sua conta.
[01:30:24 - 01:30:26] então é bom
[01:30:26 - 01:30:28] respeitar, né?
[01:30:29 - 01:30:29] Oi?
[01:30:29 - 01:30:30] Pode ser
[01:30:30 - 01:30:32] uma digitação
[01:30:32 - 01:30:33] errada da pessoa,
[01:30:33 - 01:30:33] né?
[01:30:33 - 01:30:33] No caso.
[01:30:33 - 01:30:35] O hard bounce
[01:30:35 - 01:30:36] é quando tem
[01:30:36 - 01:30:37] algo errado mesmo.
[01:30:38 - 01:30:39] Ela digitou
[01:30:39 - 01:30:39] errado
[01:30:39 - 01:30:41] ou uma pessoa
[01:30:41 - 01:30:42] trabalhava
[01:30:42 - 01:30:42] numa empresa
[01:30:42 - 01:30:43] e ela não está
[01:30:43 - 01:30:44] mais na empresa
[01:30:44 - 01:30:45] e eu mandei o e-mail
[01:30:45 - 01:30:46] e apagaram lá
[01:30:46 - 01:30:47] o e-mail dela já.
[01:30:47 - 01:30:48] Tudo isso é o hard bounce.
[01:30:49 - 01:30:49] Você falou, né?
[01:30:49 - 01:30:50] Isso acontece,
[01:30:50 - 01:30:50] entendeu não?
[01:30:51 - 01:30:52] E tem o soft bounce
[01:30:52 - 01:30:53] que acontece mais ainda
[01:30:53 - 01:30:55] que é caixa de e-mail cheio
[01:30:55 - 01:30:56] ou então
[01:30:56 - 01:30:57] ela está mudando o site
[01:30:57 - 01:30:57] e alguém lá
[01:30:57 - 01:30:58] copiou os DNS
[01:30:58 - 01:31:00] e não copiou certo
[01:31:00 - 01:31:01] e desconfigurou
[01:31:01 - 01:31:02] o e-mail dela.
[01:31:02 - 01:31:02] Então, assim,
[01:31:02 - 01:31:04] é aquele cara
[01:31:04 - 01:31:04] que talvez
[01:31:04 - 01:31:06] ele recebia e-mail
[01:31:06 - 01:31:07] e nessa semana
[01:31:07 - 01:31:08] ele não recebeu,
[01:31:08 - 01:31:09] entendeu não?
[01:31:10 - 01:31:10] Então, assim,
[01:31:10 - 01:31:11] é um soft bounce
[01:31:11 - 01:31:12] que a gente diz.
[01:31:12 - 01:31:13] Esse, Rosi, assim,
[01:31:13 - 01:31:14] o limite dele é grande
[01:31:14 - 01:31:15] porque acontece.
[01:31:16 - 01:31:16] O problema
[01:31:16 - 01:31:17] é que, assim,
[01:31:17 - 01:31:18] o que os sistemas
[01:31:18 - 01:31:19] analisam?
[01:31:20 - 01:31:21] Eles informam você
[01:31:21 - 01:31:21] do problema.
[01:31:22 - 01:31:23] Então, imagina lá
[01:31:23 - 01:31:24] o robozinho da Amazon,
[01:31:24 - 01:31:25] o sisteminha da Amazon.
[01:31:26 - 01:31:27] Ele falou assim,
[01:31:27 - 01:31:27] ó,
[01:31:27 - 01:31:28] mandar e-mail para a Rose.
[01:31:28 - 01:31:29] Voltou
[01:31:29 - 01:31:30] e me informa que voltou.
[01:31:30 - 01:31:31] Amanhã,
[01:31:31 - 01:31:32] eu mando e-mail para a Rose.
[01:31:32 - 01:31:33] Ele me informa que voltou.
[01:31:34 - 01:31:34] Depois da manhã,
[01:31:34 - 01:31:35] eu mando e-mail para a Rose.
[01:31:35 - 01:31:36] Ele informa que voltou.
[01:31:36 - 01:31:37] Chega o maior que precisa,
[01:31:37 - 01:31:37] Luiz,
[01:31:38 - 01:31:38] você não está cuidando
[01:31:38 - 01:31:40] do seu e-mail?
[01:31:40 - 01:31:41] Essa é a avaliação
[01:31:41 - 01:31:42] problemática
[01:31:42 - 01:31:43] que ele pode fazer.
[01:31:43 - 01:31:44] Entendeu não?
[01:31:44 - 01:31:45] Eu sei que o Amazon
[01:31:45 - 01:31:46] verifica isso,
[01:31:46 - 01:31:46] o Send Grid
[01:31:46 - 01:31:47] verifica isso
[01:31:47 - 01:31:48] e o SparkPost
[01:31:48 - 01:31:49] verifica isso.
[01:31:50 - 01:31:53] A recorrência
[01:31:53 - 01:31:54] de um mesmo bounce.
[01:31:55 - 01:31:55] Isso aí
[01:31:55 - 01:31:56] atrapalha você
[01:31:56 - 01:31:56] com eles.
[01:31:57 - 01:31:58] Eles podem falar assim,
[01:31:58 - 01:31:58] eu não quero um cara
[01:31:58 - 01:32:00] assim como cliente meu.
[01:32:00 - 01:32:01] O Amazon
[01:32:01 - 01:32:02] pode ter esse luxo
[01:32:02 - 01:32:03] de falar isso
[01:32:03 - 01:32:03] para a gente.
[01:32:04 - 01:32:06] mas agora assim,
[01:32:06 - 01:32:07] a taxa de spam
[01:32:07 - 01:32:08] ela é no mundo
[01:32:08 - 01:32:09] do e-mail
[01:32:09 - 01:32:09] é quase um crime.
[01:32:10 - 01:32:10] Entendeu não?
[01:32:10 - 01:32:11] É o tipo de coisa
[01:32:11 - 01:32:12] que tem que evitar
[01:32:12 - 01:32:13] o máximo mesmo,
[01:32:13 - 01:32:13] né?
[01:32:14 - 01:32:15] Essa taxa de spam aí
[01:32:15 - 01:32:16] que pode ser um problemão.
[01:32:17 - 01:32:17] Então,
[01:32:17 - 01:32:18] por isso que é bom.
[01:32:18 - 01:32:19] Eu particularmente
[01:32:19 - 01:32:19] gosto de colocar
[01:32:19 - 01:32:21] esses segmentos
[01:32:21 - 01:32:22] que são base
[01:32:22 - 01:32:23] de campanha
[01:32:23 - 01:32:24] que vai mandar e-mail,
[01:32:24 - 01:32:25] base de podcast,
[01:32:25 - 01:32:26] eu sempre verifico
[01:32:26 - 01:32:26] esses três aqui.
[01:32:27 - 01:32:27] Eu não quero
[01:32:27 - 01:32:28] nenhum desses três
[01:32:28 - 01:32:28] na minha base,
[01:32:29 - 01:32:30] nesse meu segmento,
[01:32:30 - 01:32:30] vamos dizer assim.
[01:32:30 - 01:32:31] eles estão
[01:32:31 - 01:32:32] no meu malte
[01:32:32 - 01:32:34] porque eu quero
[01:32:34 - 01:32:35] ter esse controle
[01:32:35 - 01:32:35] sempre,
[01:32:36 - 01:32:36] né?
[01:32:36 - 01:32:37] E assim,
[01:32:37 - 01:32:38] aqueles caras
[01:32:38 - 01:32:38] que você sabe
[01:32:38 - 01:32:39] que não pode mandar
[01:32:39 - 01:32:40] para ele,
[01:32:40 - 01:32:40] entendeu não?
[01:32:40 - 01:32:42] Se eu apagar a Rosé,
[01:32:42 - 01:32:42] amanhã ele volta
[01:32:42 - 01:32:43] e eu mando e-mail
[01:32:43 - 01:32:44] de novo para ele.
[01:32:44 - 01:32:46] Aí vem a bucha
[01:32:46 - 01:32:46] maior ainda,
[01:32:46 - 01:32:47] entendeu não?
[01:32:47 - 01:32:50] Então é sempre bom
[01:32:50 - 01:32:52] ter esses contatos aí,
[01:32:52 - 01:32:53] uma boa prática, né?
[01:32:54 - 01:32:56] Mas muita sacanagem, né?
[01:32:56 - 01:32:57] O cara vir de novo
[01:32:57 - 01:32:58] na sua lista
[01:32:58 - 01:32:59] e fazer a mesma coisa.
[01:33:00 - 01:33:00] Ah, mas tem.
[01:33:01 - 01:33:02] E tem, né?
[01:33:02 - 01:33:05] Eu tenho alguns aqui
[01:33:05 - 01:33:07] que ele entra,
[01:33:07 - 01:33:08] baixa alguma coisa,
[01:33:08 - 01:33:09] participa do webinar,
[01:33:10 - 01:33:11] acabou o webinar
[01:33:11 - 01:33:12] de cancelar a inscrição.
[01:33:13 - 01:33:14] Aí no próximo webinar,
[01:33:14 - 01:33:16] ele vê por rede social,
[01:33:16 - 01:33:17] ele vê para algum outro lugar,
[01:33:17 - 01:33:18] volta de novo,
[01:33:18 - 01:33:19] aí depois ele cancela de novo.
[01:33:20 - 01:33:21] Ele só quer aquilo ali
[01:33:21 - 01:33:22] e ele fica sempre
[01:33:22 - 01:33:22] entrando e saindo.
[01:33:24 - 01:33:26] É do gosto da pessoa, né?
[01:33:26 - 01:33:29] Tem gente que tem muito tempo
[01:33:29 - 01:33:29] até para fazer isso.
[01:33:30 - 01:33:32] de ficar entrando
[01:33:32 - 01:33:33] e saindo da lista, né?
[01:33:36 - 01:33:36] Pessoal,
[01:33:37 - 01:33:38] alguém tem alguma pergunta aqui
[01:33:38 - 01:33:39] dessa questão aqui do segmento?
[01:33:44 - 01:33:45] Olha, olha, olha, olha, hein?
[01:33:47 - 01:33:48] Está tranquilo,
[01:33:48 - 01:33:49] para mim está tranquilo.
[01:33:50 - 01:33:51] Tranquilo, Luiz.
[01:33:52 - 01:33:53] Então, beleza.
[01:33:54 - 01:33:54] Então, assim, pessoal,
[01:33:55 - 01:33:56] essa parte do segmento
[01:33:56 - 01:33:57] é isso daqui, né?
[01:33:57 - 01:33:57] A gente fez a primeira aula
[01:33:57 - 01:33:59] explicando uma visão geral,
[01:33:59 - 01:34:00] eu expliquei a parte de texto,
[01:34:00 - 01:34:01] que tem bastante coisa, né?
[01:34:02 - 01:34:02] E também expliquei
[01:34:02 - 01:34:03] esses outros aqui.
[01:34:04 - 01:34:06] Eu recomendo que vocês
[01:34:06 - 01:34:08] verifiquem aqui, né?
[01:34:08 - 01:34:10] O que mais o Maltic oferece, né?
[01:34:10 - 01:34:13] De opção, né?
[01:34:13 - 01:34:15] Por exemplo, aqui, né?
[01:34:16 - 01:34:18] O Maltic 4 tem aqui
[01:34:18 - 01:34:19] o e-mail domain,
[01:34:21 - 01:34:22] que é uma maneira que ele encontrou
[01:34:22 - 01:34:24] de facilitar a pesquisa de e-mail,
[01:34:24 - 01:34:25] que a gente viu que dá para fazer
[01:34:25 - 01:34:26] com o like, né?
[01:34:26 - 01:34:28] Com o como e com o contém.
[01:34:29 - 01:34:30] Então, assim, acaba que esse cara aqui
[01:34:30 - 01:34:32] está disponível no 4,
[01:34:32 - 01:34:33] mas tem outras maneiras de fazer ele.
[01:34:34 - 01:34:36] Outra coisa que eu gosto muito aqui,
[01:34:36 - 01:34:37] é em relação ao UTM,
[01:34:38 - 01:34:39] que no Maltic 4 também
[01:34:39 - 01:34:40] ficou bem mais estável.
[01:34:41 - 01:34:43] O Maltic 3 está bem estável,
[01:34:43 - 01:34:44] porém, o Maltic 3,
[01:34:44 - 01:34:46] ele só vai registrar o UTM
[01:34:46 - 01:34:48] quando você envia um formulário.
[01:34:48 - 01:34:50] No Maltic 4,
[01:34:50 - 01:34:51] ele vai registrar o UTM
[01:34:51 - 01:34:53] até quando a pessoa visitar uma página.
[01:34:54 - 01:34:55] Então, você pode vir aqui
[01:34:55 - 01:34:56] e filtrar todo mundo
[01:34:56 - 01:34:58] que tem o UTM campanha lá,
[01:34:58 - 01:34:59] um conteúdo específico.
[01:35:00 - 01:35:01] O pessoal aí que mexe com o tráfego
[01:35:01 - 01:35:04] vai gostar disso daí.
[01:35:04 - 01:35:07] Então, tem diversas opções aqui,
[01:35:07 - 01:35:08] além de campos,
[01:35:08 - 01:35:10] além dos campos do Maltic,
[01:35:10 - 01:35:13] que é legal vocês verificarem aqui
[01:35:13 - 01:35:14] nessa parte de dispositivo,
[01:35:15 - 01:35:17] para quem tem aplicativo, por exemplo,
[01:35:17 - 01:35:18] tipo de dispositivo,
[01:35:18 - 01:35:20] marca, modelo, sistema operacional,
[01:35:21 - 01:35:22] tudo isso aqui são informações
[01:35:22 - 01:35:23] que o Maltic salva para você.
[01:35:23 - 01:35:24] Você não precisa fazer nada
[01:35:24 - 01:35:26] para poder utilizar ele.
[01:35:27 - 01:35:31] e tem as questões também aqui
[01:35:31 - 01:35:33] de você poder verificar aqui
[01:35:33 - 01:35:35] alguns outros itens.
[01:35:35 - 01:35:37] Se a pessoa clicou no e-mail
[01:35:37 - 01:35:38] numa data específica,
[01:35:39 - 01:35:40] se ela clicou em algum link
[01:35:40 - 01:35:43] de uma mensagem de texto, por exemplo,
[01:35:43 - 01:35:46] quantas vezes ela visitou uma URL,
[01:35:46 - 01:35:47] a data que ela leu um e-mail.
[01:35:49 - 01:35:50] Então, assim, você tem algumas opções
[01:35:50 - 01:35:52] também aqui que você pode utilizar.
[01:35:53 - 01:35:54] Na parte de tracking avançado,
[01:35:55 - 01:35:56] a gente vai utilizar muito mais
[01:35:56 - 01:35:58] essa opção aqui de segmentação
[01:35:58 - 01:35:59] de itens específicos, né?
[01:35:59 - 01:36:00] A gente vai casar ali
[01:36:00 - 01:36:02] algumas segmentações ali.
[01:36:02 - 01:36:04] Mas eu recomendo que vocês
[01:36:04 - 01:36:08] façam aí uma varredura
[01:36:08 - 01:36:09] aqui nessa lista
[01:36:09 - 01:36:12] e explorem, né?
[01:36:12 - 01:36:13] Quem já tem o Maltic rodando,
[01:36:13 - 01:36:14] já tem dados ali,
[01:36:15 - 01:36:16] vocês vão ver que você vai conseguir
[01:36:16 - 01:36:18] conhecer muito melhor
[01:36:18 - 01:36:19] o seu contato
[01:36:19 - 01:36:21] utilizando datas, números, né?
[01:36:21 - 01:36:23] Contagens e sessões ali,
[01:36:23 - 01:36:25] qual página que o fulano abriu.
[01:36:25 - 01:36:27] Você vai conseguir ter uma visão melhor
[01:36:27 - 01:36:30] do comportamento da sua base, né?
[01:36:30 - 01:36:31] Isso aí pode ser a base
[01:36:31 - 01:36:33] de campanhas, né?
[01:36:35 - 01:36:36] Alguma pergunta aí, pessoal?
[01:36:39 - 01:36:43] Eu vou subir as aulas hoje ainda, tá bom?
[01:36:43 - 01:36:44] Eu vou minutá-las,
[01:36:44 - 01:36:45] porque hoje deu certinho
[01:36:45 - 01:36:46] que é a minha minutagem.
[01:36:47 - 01:36:47] Aí fica mais fácil
[01:36:47 - 01:36:49] para que vocês possam navegar lá
[01:36:49 - 01:36:50] no conteúdo lá
[01:36:50 - 01:36:54] para poder ver as aulas, beleza?
[01:36:54 - 01:36:55] Pessoal, quem tiver dúvida,
[01:36:56 - 01:36:58] pergunta no Telegram ali, né?
[01:36:58 - 01:36:59] Eu estou vendo que você tem
[01:36:59 - 01:37:01] muitas dúvidas de N2N,
[01:37:01 - 01:37:03] até vou conversar com o pessoal
[01:37:03 - 01:37:04] para a gente poder montar uma live
[01:37:04 - 01:37:05] ao longo dessa semana
[01:37:05 - 01:37:06] ou no final de semana,
[01:37:06 - 01:37:07] para a gente poder conversar
[01:37:07 - 01:37:08] sobre o N2N,
[01:37:08 - 01:37:09] para não esperar chegar até lá, né?
[01:37:09 - 01:37:11] Porque ele é mais para o meio do curso,
[01:37:11 - 01:37:12] para poder tirar umas dúvidas
[01:37:12 - 01:37:12] agora também.
[01:37:13 - 01:37:15] E tem o curso, né?
[01:37:15 - 01:37:15] O curso do ano passado
[01:37:15 - 01:37:16] está disponível, né?
[01:37:17 - 01:37:18] Então lá no site,
[01:37:18 - 01:37:19] você vai lá em todos os cursos,
[01:37:19 - 01:37:21] você vai ver o curso de N2N.
[01:37:21 - 01:37:23] Tem 22 horas de material
[01:37:23 - 01:37:24] de curso de N2N lá
[01:37:24 - 01:37:25] que dá para tirar
[01:37:25 - 01:37:27] a maior parte das dúvidas aí, tá bom?
[01:37:27 - 01:37:28] Para quem quiser,
[01:37:29 - 01:37:31] voltar lá e assistir.
[01:37:31 - 01:37:32] Aquele curso não está velho,
[01:37:32 - 01:37:33] ele funciona perfeitamente.
[01:37:34 - 01:37:36] O N2N só mudou umas telinhas,
[01:37:36 - 01:37:38] mas no geral não mudou nada
[01:37:38 - 01:37:39] do funcionamento dele, né?
[01:37:40 - 01:37:41] Então dá para usar,
[01:37:41 - 01:37:43] está bem atualizado aquele conteúdo lá,
[01:37:44 - 01:37:45] para que vocês possam utilizar aí
[01:37:45 - 01:37:48] para funcionar no N2N.
[01:37:49 - 01:37:49] Massa.
[01:37:50 - 01:37:51] Deixa eu te fazer uma pergunta, Luiz.
[01:37:52 - 01:37:52] Manda aí.
[01:37:53 - 01:37:56] Eu vi que o instalador do N8N lá,
[01:37:56 - 01:37:59] ele cria lá em containers, né?
[01:38:00 - 01:38:02] Os serviços rodam separado,
[01:38:02 - 01:38:04] a interface do Word,
[01:38:04 - 01:38:04] da fila.
[01:38:05 - 01:38:05] Isso.
[01:38:06 - 01:38:07] O Mal...
[01:38:07 - 01:38:08] Tem como fazer isso com o Maltic, não?
[01:38:09 - 01:38:10] Tem sim.
[01:38:10 - 01:38:12] O padrão do Maltic,
[01:38:12 - 01:38:14] ele vai rodar num container só.
[01:38:15 - 01:38:16] Então, aqui na Power Tico,
[01:38:16 - 01:38:17] por exemplo,
[01:38:17 - 01:38:18] o Maltic menor roda assim.
[01:38:19 - 01:38:21] Dependendo do tamanho do Maltic,
[01:38:21 - 01:38:22] que é a hora que ele precisa mesmo,
[01:38:23 - 01:38:24] tem duas coisas que faz você
[01:38:24 - 01:38:26] querer utilizar o Maltic assim.
[01:38:26 - 01:38:27] Ou é tempo.
[01:38:27 - 01:38:28] Ah, Luiz,
[01:38:28 - 01:38:30] eu tenho 200 mil contatos,
[01:38:30 - 01:38:31] eu quero mandar 200 mil e-mails
[01:38:31 - 01:38:32] em 20 minutos.
[01:38:33 - 01:38:34] É a hora que eu vou lá
[01:38:34 - 01:38:36] e eu vou dividir em containers
[01:38:36 - 01:38:37] o disparo de e-mail seu.
[01:38:38 - 01:38:39] Ou você fala,
[01:38:39 - 01:38:39] ah, Luiz,
[01:38:39 - 01:38:40] eu quero que meus segmentos
[01:38:40 - 01:38:41] rodem mais rápido,
[01:38:41 - 01:38:42] que minhas campanhas
[01:38:42 - 01:38:43] rodem mais rápido
[01:38:43 - 01:38:45] e eu tenho 300 mil contatos.
[01:38:45 - 01:38:46] É outra hora também
[01:38:46 - 01:38:48] que eu vou criar outros containers
[01:38:48 - 01:38:50] para processar as coisas em paralelo.
[01:38:50 - 01:38:50] Entendeu?
[01:38:51 - 01:38:53] Fora esses dois cenários,
[01:38:53 - 01:38:55] não tem muito motivo, não.
[01:38:55 - 01:38:57] O Maltic vai usar bem
[01:38:57 - 01:38:58] os recursos da máquina, entendeu?
[01:38:59 - 01:38:59] Mas assim,
[01:38:59 - 01:39:00] é só quando você chega
[01:39:00 - 01:39:01] num volume muito grande.
[01:39:02 - 01:39:02] Por exemplo,
[01:39:02 - 01:39:04] eu tenho um cliente
[01:39:04 - 01:39:06] que tem milhões de requisições por mês.
[01:39:07 - 01:39:09] Aí é legal você ter um montante,
[01:39:09 - 01:39:11] monta fora da minha estrutura,
[01:39:11 - 01:39:12] a gente monta na Amazon geralmente,
[01:39:12 - 01:39:13] no Azure, né?
[01:39:13 - 01:39:15] Você cria lá uma série de máquinas,
[01:39:15 - 01:39:16] série de containers
[01:39:16 - 01:39:18] para processar toda a informação aí.
[01:39:18 - 01:39:20] Então, tem casos,
[01:39:20 - 01:39:22] tem aplicações específicas, né?
[01:39:23 - 01:39:24] O uso desse modelo.
[01:39:24 - 01:39:26] Depois você tiver umas referências,
[01:39:26 - 01:39:27] uns links de referência
[01:39:27 - 01:39:28] para a gente dar uma olhadinha,
[01:39:28 - 01:39:29] você manda para o Maltic aí.
[01:39:29 - 01:39:30] Não, beleza.
[01:39:31 - 01:39:32] Manda, a gente manda.
[01:39:32 - 01:39:33] Porque assim,
[01:39:33 - 01:39:35] tem muita aplicação, né?
[01:39:36 - 01:39:37] O maior caso que tem
[01:39:37 - 01:39:39] é quando você tem um tracking
[01:39:39 - 01:39:40] muito ativo,
[01:39:40 - 01:39:42] um muito registro de tracking.
[01:39:42 - 01:39:43] Então,
[01:39:43 - 01:39:44] eu tenho que escalar lá
[01:39:44 - 01:39:45] o tracking
[01:39:45 - 01:39:46] para poder ele processar.
[01:39:46 - 01:39:47] Porque o problema
[01:39:47 - 01:39:48] que acontece é o seguinte,
[01:39:48 - 01:39:48] chega uma hora
[01:39:48 - 01:39:49] que ele não aguenta
[01:39:49 - 01:39:50] processar a informação.
[01:39:51 - 01:39:51] Então,
[01:39:51 - 01:39:52] você perde muito a requisição.
[01:39:53 - 01:39:55] e aí cai no problema, né?
[01:39:55 - 01:39:56] E se for uma abertura de e-mail?
[01:39:56 - 01:39:57] Você vai perder muito
[01:39:57 - 01:39:58] registro de abertura de e-mail.
[01:39:58 - 01:39:59] O cara abriu o e-mail,
[01:39:59 - 01:40:00] mas não registrou que abriu.
[01:40:01 - 01:40:02] Porque o servidor
[01:40:02 - 01:40:03] não estava conseguindo lidar
[01:40:03 - 01:40:04] com o processamento.
[01:40:05 - 01:40:06] E o outro caso
[01:40:06 - 01:40:07] que eu te falei, né?
[01:40:07 - 01:40:08] O tempo.
[01:40:08 - 01:40:08] Ah, Luiz,
[01:40:08 - 01:40:09] eu preciso mandar rápido.
[01:40:09 - 01:40:10] Eu preciso
[01:40:10 - 01:40:11] que o Maltic
[01:40:11 - 01:40:11] rode
[01:40:11 - 01:40:12] como uma bala.
[01:40:13 - 01:40:14] tem um custo
[01:40:14 - 01:40:15] que você vai ter que pagar
[01:40:15 - 01:40:15] a máquina,
[01:40:15 - 01:40:16] pagar banco.
[01:40:16 - 01:40:17] Tem toda uma maneira
[01:40:17 - 01:40:17] de rodar ali.
[01:40:18 - 01:40:19] Mas o Maltic
[01:40:19 - 01:40:20] é totalmente modular
[01:40:20 - 01:40:21] nesse sentido, né?
[01:40:21 - 01:40:21] Assim, ele não...
[01:40:21 - 01:40:22] Ah, legal.
[01:40:22 - 01:40:23] Na primeira aula,
[01:40:23 - 01:40:24] na primeira aula,
[01:40:24 - 01:40:25] eu não sei se foi na primeira,
[01:40:25 - 01:40:25] na segunda,
[01:40:25 - 01:40:26] eu expliquei isso daí.
[01:40:26 - 01:40:27] Esses três modos
[01:40:27 - 01:40:29] de você poder rodar o Maltic.
[01:40:29 - 01:40:30] Ele tem três modos
[01:40:30 - 01:40:31] de você rodar o Maltic.
[01:40:31 - 01:40:31] Legal.
[01:40:31 - 01:40:32] Vou dar uma olhadinha lá.
[01:40:32 - 01:40:33] Tem...
[01:40:33 - 01:40:34] O que está corrido aqui.
[01:40:36 - 01:40:37] Mas dá para rodar assim, né?
[01:40:37 - 01:40:38] Ele também roda...
[01:40:38 - 01:40:39] O N2N já foi feito
[01:40:39 - 01:40:40] dessa maneira, né?
[01:40:40 - 01:40:41] Ele já foi feito...
[01:40:41 - 01:40:42] Inclusive, assim,
[01:40:42 - 01:40:43] você usar ele
[01:40:43 - 01:40:44] não sendo desse jeito
[01:40:44 - 01:40:46] é complicado
[01:40:46 - 01:40:47] porque ele trava muito mesmo.
[01:40:47 - 01:40:49] Ele trava demais, assim,
[01:40:49 - 01:40:50] porque ele...
[01:40:50 - 01:40:51] O meu trava toda hora aqui
[01:40:51 - 01:40:52] e o Zock fica rodando lá.
[01:40:53 - 01:40:53] Eu já transfiri
[01:40:53 - 01:40:54] quase 300 mil
[01:40:54 - 01:40:55] usuários de um
[01:40:55 - 01:40:56] de um sistema para o outro aqui.
[01:40:57 - 01:40:58] Mas você roda ele...
[01:40:58 - 01:41:00] Você roda ele distribuído.
[01:41:01 - 01:41:01] É distribuído.
[01:41:02 - 01:41:03] O webhook
[01:41:03 - 01:41:04] separado do Worker
[01:41:04 - 01:41:05] e separado da interface.
[01:41:05 - 01:41:06] Eu utilizei o seu instalador.
[01:41:06 - 01:41:07] Isso,
[01:41:07 - 01:41:08] que ali ele já vai...
[01:41:08 - 01:41:09] Que é justamente
[01:41:09 - 01:41:10] para poder aguentar o tranco.
[01:41:10 - 01:41:11] Se um travar,
[01:41:11 - 01:41:12] não atrapalha o outro, né?
[01:41:12 - 01:41:13] Aquele esquema,
[01:41:14 - 01:41:14] travar não tem problema.
[01:41:15 - 01:41:16] O problema é ele travar tudo, né?
[01:41:17 - 01:41:17] Parar tudo.
[01:41:18 - 01:41:18] Para tudo.
[01:41:19 - 01:41:19] Então, assim,
[01:41:20 - 01:41:20] é...
[01:41:20 - 01:41:21] E outra, né?
[01:41:21 - 01:41:22] O N2N,
[01:41:22 - 01:41:23] assim como o Malt,
[01:41:23 - 01:41:25] você escala ele na horizontal, né?
[01:41:25 - 01:41:25] Então,
[01:41:26 - 01:41:26] não necessariamente
[01:41:26 - 01:41:27] você precisa pôr máquina.
[01:41:28 - 01:41:29] Você pode pôr instâncias dele
[01:41:29 - 01:41:30] na mesma máquina
[01:41:30 - 01:41:31] para ele processar melhor.
[01:41:31 - 01:41:31] Entendeu?
[01:41:32 - 01:41:32] Agora,
[01:41:33 - 01:41:33] o N2N
[01:41:33 - 01:41:34] num container,
[01:41:35 - 01:41:36] a gente chama de monolítico, né?
[01:41:37 - 01:41:37] Monólito, né?
[01:41:37 - 01:41:39] Ele é pior do que o Malt.
[01:41:39 - 01:41:39] O Malt no container
[01:41:39 - 01:41:40] é errado normal.
[01:41:41 - 01:41:41] Mas o N2N
[01:41:41 - 01:41:42] num container
[01:41:42 - 01:41:43] é complicado.
[01:41:44 - 01:41:44] Massa.
[01:41:45 - 01:41:45] Não,
[01:41:45 - 01:41:45] beleza, cara.
[01:41:46 - 01:41:47] Valeu pelas orientações aí.
[01:41:48 - 01:41:48] Pessoal,
[01:41:48 - 01:41:49] obrigado aí, viu?
[01:41:49 - 01:41:50] Quem tiver dúvida,
[01:41:50 - 01:41:50] então,
[01:41:50 - 01:41:51] é só usar o grupo
[01:41:51 - 01:41:52] do Telegram, lá,
[01:41:53 - 01:41:54] para poder postar lá
[01:41:54 - 01:41:54] as dúvidas.
[01:41:55 - 01:41:56] Valeu.
[01:41:56 - 01:41:56] Valeu, obrigado.
[01:41:56 - 01:41:57] Olha aí.

---

## 📄 Transcrição Integral Contínua

Então, continuando com a aula de segmento aqui, de novo, né, reforçando, quem quiser perguntar, fica à vontade para perguntar, tá bom, gente?
Vamos continuar aqui com os nossos campos. A gente viu, então, o campo texto, que ele tem uma série de possibilidades ali, né, eu vou pegar aqui um campo numérico, para a gente poder ver, eu vou pegar o campo de pontos.
O campo de pontos, pessoal, é interessante que é o seguinte, ele é um número, né, então pode ver que os operadores aqui são diferentes, então eu não tenho mais aquela questão do, do, tem aqui, né, expressão regular, tudo mais, eu tenho mais opções aqui, né, com o campo numérico, então eu posso pegar, por exemplo, todo mundo que tenha igual, né, a 10 pontos, então eu vi que, Luiz, tem um 11, entro? Não, só vai entrar quem tem 10.
Ou, diferente de 10, quem tem 11, quem tem 9, quem tem 10, não entra. Mas a parte aqui, ele é parecidíssimo com o campo texto.
Só que o campo numérico, ele vai ter a opção maior que, maior igual, menor que, menor igual.
Então, o maior que 10, o número maior que 10 é o 11, por exemplo, o 10 não.
Então, é bom, é bom a gente diferenciar isso aqui, porque eu pego bastante e falo, Luiz, não entrou uma galera aqui no segmento, só não entrou porque você não usou o operador adequado, né.
Quando eu ponho maior que, o próprio número não entra.
Então, se eu pôr maior que 10, o 10 não entra, só maior que ele.
Para o 10 poder entrar, eu tenho que pôr maior ou igual.
Então, um contato com 10 pontos, aí sim entra, que ele é igual ou maior, né.
Então, é bom ficar atento, gente, porque às vezes você quer realmente só o maior ou só o menor, não o próprio número em si, né.
Mas caso o número também leve em consideração, tem que ser o maior ou igual, ou menor ou igual, tá bom?
Menor ou igual a 10, o 10 entra, né.
10, 9.
Agora, se eu for só menor que 10, aí é 9, 8, 10, não entra.
Pegaram essa parte aqui, então, do numérico?
Ô, Luiz, eu não sei se a gente já viu, eu não lembro de ter visto isso, ou se a gente vai ver ainda,
essa questão da pontuação, a gente vai chegar a abordar essa questão de como pontuação.
Vai ter aula de sempre.
Sim.
Isso é mais pra frente, mas vai ter, assim, um controle legal sobre pontuação.
Justamente pra poder fazer, assim, pra poder fazer a segmentação, entendeu?
Sim, sim.
A mesma coisa, pessoal, pro vazio, né.
Um campo numérico, eu comprei pra vocês, né, a gente tem que sempre levar em consideração o vazio.
Pra número, o zero não é vazio, o zero é zero, tá preenchido, preenchido como zero.
Então, você pode criar um campo numérico e nunca ter preenchido o valor dele.
Então, ele vai entrar nesse vazio aqui.
A partir do momento que você colocar um número nele, qual o número seja, ele deixa de estar vazio.
Que é esse cara aqui, né, ó, não está vazio.
Então, uma pessoa, no caso da pontuação, né, não tem ponto vazio.
Começa com zero.
Mas caso você crie um custom fields, por exemplo, número de assinaturas.
Então, vai ter quem tem algum número, vai ter quem não tem algum número específico,
e vai ter quem ainda você não preencheu, né, que é esse cara vazio aqui.
Então, é sempre bom bater nessa técnica, ó, gente, o vazio no malte que existe.
Ele não está preenchido mesmo.
Não é, no caso do número, que é diferente de zero, tá.
O como e o não é, no caso aqui de número, também funciona.
Então, você pode pegar todo mundo que tem aqui o...
Fica estranho, né, fica uma consulta meio estranha.
Mas você pode aplicar as mesmas regras lá de número, né.
Mas geralmente número você vai acabar usando maior, menor do que usar o como aqui, né.
O como você vai geralmente usar mais ele em texto.
Expressão regular, a mesma coisa, né.
Também tem essa questão aqui.
O começa com e termina com, né.
Então, eu quero todos os números que terminam com 30, por exemplo, aqui ó, o número 30.
Também é bem pouco usado, né.
Para número, você vai acabar usando muito mais o igual, o diferente, o maior, o menor, né.
Então, ele vai acabar usando muito mais isso daqui.
E também, de novo, né, abre infinitas possibilidades, né, de você vir aqui e casar.
Então, que nem o Tiago falou assim, ah, Luiz, vai ter lá o lead score?
Vamos ter o lead score.
Então, eu quero pegar, Tiago, por exemplo, todo mundo que tenha 10.
Vou pegar o ponto de novo.
Entre 10 e 20.
Aqui, ó.
Aqui, ó.
Menor ou igual.
Opa, 20.
Então, tem que ter mais de 10.
Então, maior ou igual, né.
Então, eu inclui o 10.
E tem que ter menos ou igual a 20.
Então, eu fiz um...
Aqui, eu usei o E, né, ó.
Tá vendo aqui, ó.
Então, ele tem que estar nesse range aqui.
Então, vai verificar.
O número 15, por exemplo.
Ele é maior que 10?
Sim, positivo.
Ele é menor que 20?
Sim, positivo.
Então, ele entra com o E aqui.
Certo, pessoal?
Pegaram essa questão aqui?
E você pode usar o mesmo campo, verificar intervalos de valores nele?
Então, você quer pegar lá o Ricardo, por exemplo.
Ele quer pegar lá quem já assistiu...
Alunos que ele tem que já assistiram mais de 10 cursos, por exemplo.
Ele consegue fazer isso daí.
Ah, Luiz, eu quero saber quem assistiu de 10 a 15.
Então, um malte que permite que você faça isso.
Isso aqui, pessoal, é extremamente poderoso para segmentação.
Ainda mais para quem quer fazer upsell.
Ou para quem quer fazer algum tipo de verificação
baseada em números, né?
Então, você vai saber lá que tem um contato seu
que já comprou 10 produtos.
Então, você quer pegar quem comprou de 10 a 15 produtos.
Quem comprou do mesmo estado.
Enfim, você consegue juntar uma série de campos,
de tipos de campos diferentes e juntar aqui nesse filtro, né?
Então, esse de numérica aqui, ele é poderosíssimo.
Recomendo que vocês pensem muito bem também nisso daqui.
Quem já usa algum tipo de lead score, por exemplo,
dá para segmentar já.
Quem tem de 0 a 50, 50 a 100 e mais de 100 pontos, por exemplo.
É uma boa...
É um bom começo para poder trabalhar com segmentação aí de números.
Alguém tem alguma pergunta, pessoal?
Em relação aqui aos segmentos com números?
Por exemplo, pegar aqui o ou, né?
Então, aqui em vez de usar o maior, eu vou usar o ou.
Claro que a Rose ali, né?
Olha só, Rose.
Se tiver 10 ou tiver 20, entra.
Quem tem 11 não entra.
Quem tem 19 não entra.
Quem tem 22 não entra.
Tem que ter 10 ou 20.
Aí entra.
Então, assim, é questão de montar mesmo aqui a lógica, tá?
Beleza, pessoal?
Essa questão aqui do segmento numérico?
Deixa eu continuar aqui.
Vocês já usaram alguma vez um segmento desse daí?
De fazer assim com o número?
Eu utilizo para rastrear o aquecimento do lead dentro do projeto como um todo.
Não só para a abertura dos e-mails, mas também com visualização do pixel lá nos ambientes que eu mando ele.
Agora, uma pergunta.
Quando eu consigo, quando eu trabalho removendo, tirando pontuação dessa galera, de acordo com as ações lá, ou falta dela, eu consigo movimentar ele aí dentro também?
Consegue?
Assim, vamos supor, você imagina que eu cheguei a 20 pontos.
Então, eu entrei no segmento.
Aí você configurou uma ótica lá para tirar um ponto meu porque eu não li um e-mail específico.
Eu voltei para 19 pontos.
Aí eu saio desse segmento aqui.
Ele vai tirar, então?
Vai tirar.
Então, não precisa passar por uma campanha para poder fazer essa verificação.
Não, o próprio segmento já faz tudo.
Ah, beleza.
Então, assim, é boa a pergunta, né?
Ele é dinâmico, entendeu, o Casimeiro?
Imagina que você chegou a 20 e o seu segmento filtra, todo mundo tem 20 pontos.
Se eu pôr na tela para vocês verem aqui.
É que o meu está em inglês, o meu está em português.
Ó, o Luiz, eu estava com 18.
Eu não fazia a parte desse segmento aqui.
E a Chrome roda de X em X tempos.
Aí eu cheguei e consegui ter 20 pontos.
Então, entrei nesse segmento.
Consequentemente, eu entrei nas suas campanhas, entrei em algum broadcast.
Aí, nessa campanha que eu entrei aí, você mandou um e-mail para mim, demorou um dia, eu não abri.
Você foi lá e debitou um ponto meu.
Voltei para 19.
Eu saio desse segmento aqui, porque eu tenho que ter 20.
E eu também saio das campanhas também.
Entendeu?
Então, ele vai ficar eternamente nessa.
Se eu abrir amanhã o e-mail, eu volto ter 20, eu volto a campanha de novo.
Então, não precisa tratar isso lá na campanha.
Colocando só aqui no segmento, ele lá na campanha, automaticamente ele vai ser exporrogado da campanha?
Isso.
Ah, legal.
Sai do segmento, sai da campanha.
Então, você filtra a galera no próprio segmento.
O problema de filtrar a galera na campanha, que também não é errado, também funciona.
É que assim, você vai colocar a pessoa no lugar e daí vê que ela não tinha que estar ali.
O ideal seria você filtrar no segmento para ela nem entrar naquele lugar.
Entendeu não?
É igual, imagina uma fila.
Você vem todo mundo assim e fala assim, ó gente, beleza, todo mundo entrou aqui, todo mundo sentou.
Eu só quero quem tem a carteirinha 5.
Vai todo mundo, um para o outro, sim, vai todo mundo embora.
Entendeu não?
É ideal você já perguntar, gente, quem tem a carteirinha 5 entra.
Aí já, entendeu não?
Então, sim, é uma questão, ajuda o desempenho do seu Maltic, né, porque vai processar menos, né, e também fica mais organizada a campanha também.
Legal, beleza. Valeu.
Aí, pessoal, ainda nessa questão aqui de números, né, da parte numérica, eu mostrei para vocês a relação a campos, né, mas o Maltic também tem aqui, ó, na parte de comportamento do contato aqui, né, comportamento e ações.
Isso aqui não são campos, mas são informações que o Maltic calcula e te oferece.
Então, eu não tenho esse campo, esse valor salvo no banco de dados do Maltic, não é um campo do contato.
Mas ele permite você trabalhar e ele calcula ali em tempo real.
Então, por exemplo, ó, vamos pegar aqui um de numérico, né, depois a gente vai ver outras opções ali.
Aqui, ó, contagem de URL visitada.
Aí, o Ricardo fala assim, ó, Luiz, eu quero pegar todo mundo que tenha 10 pontos.
Olha lá.
Todo mundo que a minha pontuação é 10 e que visitou pelo menos 5 páginas do meu site.
Então, eu vou ter pessoas que têm 10 pontos e têm uma page view só e eu vou ter pessoas que têm os mesmos 10 pontos e 5 ou mais page views.
Pode ser que na campanha dele, ele trate esses caras de maneira diferente.
Então, no caso aqui, 5 é muito pouco, né.
Pega o meu blog.
Meu blog tem mais de 100 artigos lá.
100 burduados artigos lá.
Então, eu venho aqui, ó, eu coloco assim, ó, pra mim, o cara tem que ter 10 pontos e tem que ter pelo menos navegado em umas 20 páginas do meu blog.
Pra eu considerar ele como um lead quente, por exemplo.
Melhor, né.
Eu posso vir aqui, ó, e colocar mais uma contagem.
Ó, tem várias contagens aqui, ó.
Contagens de e-mails lidos.
E, eu vou pôr E porque eu tô bem restrito aqui nas minhas campanhas, né, ó.
E, ele tem que ter aqui, ó, lido pelo menos 5 e-mails.
Então, refinei, olha lá, Tiago, ó, refinei mais ainda.
Então, eu tô afundilando minha campanha aqui, né, ó.
Então, tem que ter 10 pontos, tem que ter navegado em pelo menos 20, 20 ou mais, e tem que ter aberto 20 ou mais, 5 ou mais e-mails.
Né, então, aquele cara que acabou de entrar, ele, teoricamente, não vai entrar aqui.
Ah, Luiz, eu tenho um rapaz aqui, ó, que tem 20 page views, ele tem 10 pontos, mas ele só abriu um e-mail.
Ele não entra, porque eu tô usando o E aqui, né, então todos têm que bater.
Entendeu?
Então, você vai criando ali o seu grupinho de contatos.
Nesse caso aqui, um grupinho de leads quentes, por exemplo.
E como é que contabiliza esses e-mails lidos, Luiz?
É, quando o Maltic manda um e-mail, ele salva lá no banco de dados dele que ele, o dia, a hora que ele te mandou um e-mail.
E quando a pessoa lê o e-mail, ele também marca nesse banco de dados, nessa tabela, que aquele e-mail foi lido.
Então, em tempo real, ele olha para o seu banco e fala assim, ó, vamos contar quantos e-mails que o Tiago tem que foram lidos.
Ah, agora, 5 e 28, 3 e 28, foram 4 e-mails lidos.
Em tempo real, ele verifica para você isso daí.
Se você mandar um e-mail à noite, e eu abrir esse e-mail à noite, assim, a sua cronca que rodava à noite, vai ver que eu tenho 5 e-mails lidos agora.
Entendeu?
É em tempo real isso aí.
Ele conta na hora ali mesmo.
Então, mas se eu não me engano, você tinha comentado na aula anterior que esse recurso aí não é tão confiável.
Não sei se eu entendi errado na aula.
Você tinha comentado alguma coisa a respeito de botes, parece que dá a impressão, dá para o Maltic,
entender que a pessoa lê o e-mail.
Alguma coisa assim.
Não é que não é confiável, é que assim, hoje modernizou muita coisa, né?
Então, por exemplo, quem usa iPhone, o aplicativo de e-mail nativo do iPhone, ele processa o conteúdo de um e-mail.
Ele aplica link.
Para fazer isso, ele vai carregar esse e-mail.
E quando ele carregar esse e-mail, vai registrar a abertura.
Mas não foi eu que abri.
Foi o meu aplicativo que abriu para mim.
Entendeu?
Então, o Gmail, a mesma coisa.
O Gmail, ele vai fazer um proxy.
Qual que é a ideia do Google, né?
Se eu mandar um e-mail e apagar as imagens, o Google tem uma cópia da imagem para me oferecer.
Porque é um dos benefícios do Google, né?
É arquivar as coisas, né?
Só que acontece, na hora que ele copia essa imagem para arquivar, para mim, registra que o e-mail foi aberto.
Mas não necessariamente.
Foi o Google que abriu o e-mail para poder arquivar aquela imagem.
Não foi eu, o usuário, que vi a imagem.
Então, assim, a web está mudando muito.
Essa parte de e-mail, de abertura, é importante, né?
Claro, vai ser sempre importante.
Mas, assim, hoje a interação é mais importante.
Então, a interação, o que é?
O cara clicar mesmo no e-mail lá e ir para algum lugar.
Porque a maioria dos e-mails tem um call to action, né?
Se tem um call to action ali, aquele ali é o coração do e-mail, né?
Se o cara leu ou não leu, aquele livro que eu estou lendo ali do Não Me Faça Pensar ali,
ele fala muito isso.
As pessoas, elas não leem.
Elas não percebem as coisas.
Elas simplesmente vão na opção que elas acham que é a certa.
Então, assim, hoje, considera-se muito melhor você usar como métrica
o número de pessoas que clicaram no seu call to action ali.
As que só viram, não é tão assim.
Porque ali vai ter muito falso positivo, vamos dizer assim, né?
Ô, Luiz, tem algum recurso do Maltic que permite a pessoa...
Que a gente saber se a pessoa...
Quantos por cento da página, da nossa página, a pessoa rolou até o final da página, não?
Que eu sei que no...
No Maltic, não.
No Analytics tem algo nesse sentido, né?
No Maltic, não tem.
Mas lá no...
Quando a gente vai fazer o módulo do tracking avançado, um dos itens é esse.
É eu poder usar o tag manager.
Então, a pessoa navegou na página, rolou a página.
Eu vou registrar isso no Maltic como page hit, entendeu?
Assim, o Maltic não tem, mas tem como a gente montar isso nele, entendeu?
Ah, show de bola, então.
Beleza.
Aí, pessoal.
Oi.
Uma perguntinha, cara.
Antigamente, o Facebook utilizava o Pixel comum, né?
E hoje em dia, ele já tem lá a API.
A gente já consegue fazer o rastreamento da API.
O Maltic não tem ainda, ou existe...
Você sabe se existe, é uma previsão de existir a...
De a gente colocar a API no...
Para poder fazer esse rastreio, não?
Não, é só...
É só pelo Pixel mesmo.
O que você pode fazer por API no Maltic, pela API dele, em relação a isso aí,
é registrar o UTM.
Que também o pessoal usa muito a UTM como checkpoint, vamos dizer assim, né?
Então, passou por aqui, passou por aqui, passou por aqui, aí registra o UTM.
Aí você faz pela API, entendeu?
Mas o tracking dele é todo feito por Pixel mesmo.
Tá, beleza, então.
Valeu.
Pessoal, pegou aqui, então, essa questão aqui da contagem?
Aqui, ó.
Vamos ver o que mais tem de contagem.
Contagem.
Contagem de URL visitada, contagem de e-mails lidos.
Quer ver, ó.
Deixa eu ver aqui.
Sessões de página.
Mesma coisa, né?
Maior ou igual.
Então, o que o Maltic entende como uma sessão?
Para quem não conhece o conceito de sessão, é assim, você abriu uma página, a home
da PowerTik.
A hora que o Maltic vai lá e cria o cookie para registrar você, ele também cria um cookie
que é o Session ID.
Esse cookie, ele expira ao longo de um dia.
Então, enquanto eu navegar hoje nesse site, eu estou na mesma sessão.
Esse cookie vai expirar.
Então, amanhã eu não abri mais a PowerTik e o Chrome automaticamente remove esse cookie.
Então, aí, daqui a três dias eu volto da home da PowerTik.
O Maltic vai criar uma nova sessão.
Ou seja, olha, essa aqui é uma nova rodada aí de navegação do Luiz.
E por aí vai.
Boa parte dos sistemas hoje tem o conceito de sessão, né?
Então, eu posso no mesmo dia navegar no site pelo celular, é uma sessão.
E eu posso no mesmo dia navegar pelo computador, é uma outra sessão.
Então, o Maltic salva isso no banco de dados.
Então, às vezes, eu não quero saber, assim, eu não quero saber quantas páginas a pessoa
visitou.
Eu só quero saber quantas sessões que ela teve.
Ou seja, quantas rodadas de navegação ela teve no meu site.
Também é um ótimo parâmetro para você poder medir a interação.
Porque eu posso ter, assim, hoje em dia a gente tem aquele conceito de maratonar, né?
Que é quando você pega um dia e assiste tudo.
Esse cara que pega um dia e vê tudo, ele atrapalha muito sua métrica.
Porque eu não posso dizer que ele é um cara engajado, né?
Porque ele vai acumulando coisas e um dia ele dá vazão para aquilo.
Então, eu prefiro a pessoa que todo dia assiste a aula, né?
Do que aquele que pega um sabadão e assiste todos.
Porque esse cara que todo dia assiste a aula e está muito mais engajado.
Se eu publicar um link hoje para ele, ele vai ver.
Se eu publicar um link amanhã, ele vai ver.
Agora, quando o cara do sábado vê o link, o link já expirou.
Nem existe mais aquilo, entendeu?
Então, tem muita gente que fala assim, ah, Luiz, eu não quero nem considerar muito quantas páginas ele abriu.
Eu quero saber quantas vezes ele veio para o meu site, que é a sessão.
Ah, então, ao longo do mês aí, por exemplo, vamos supor só o Tiago.
Vamos supor que o Tiago assistiu 10 vezes uma aula específica.
Só que assim, esse número de 10 vezes uma aula específica, ele fez isso ao longo de um mês.
Ou seja, o Tiago veio 10 vezes para o meu site em dias diferentes.
Para mim, é uma ótima métrica.
Porque em algum desses dias aí, eu posso ter posto um banner que ele viu.
Eu posso ter posto um call to action novo que ele viu.
Anunciado um evento que ele viu.
Então, pessoal, não fiquem tão...
Essa questão da página visitada, ela é legal.
Mas o Malte que vai além, ele também fala assim, ah, beleza, né?
Eu quero saber quantas sessões que a pessoa fez.
Quantos dias ela voltou para o seu site.
Então, isso aqui também é muito legal para poder medir engajamento, né?
É um número também, então você pode usar maior, igual, menor.
Nossa, isso aqui é maravilhoso para poder medir isso daí, né?
Imagina o Ricardo que tem LMS, tem o e-learning.
Beleza, né, Ricardo?
O cara assistiu 10 aulas.
Para você é um número, assistiu 10 aulas.
Mas o cara que acessou a sua plataforma 10 vezes é diferente do que aquele que assistiu
10 aulas, né?
Esse que acessou 10 vezes, ele ficou muito mais exposto ali à sua plataforma, aos seus
banners, às suas ações de marketing, do que aquele que talvez em um dia só assistiu
as 10 aulas, né?
Então, esse que um dia só assistiu as 10, ele ficou muito menos exposto às suas ações
de marketing, né?
Então, é muito bom medir a diferença entre sessão e URL visitada.
E com certeza, a gente tem uma preocupação muito grande na educação à distância, que
é segurar o aluno, né?
Atenção, né?
A evasão.
A evasão é o grande problema dos nossos clientes, né?
Que a maioria é governo, que eles liberam lá o conteúdo, né?
E eles precisam que os colaboradores ou as pessoas ou a população em si assista aquilo
ali, mas precisa de ter matrícula, mas precisa ter certificação, precisa ter conclusão
de curso, né?
Continuidade.
Isso, e a gente consegue hoje ter esse controle e disparar via e-mail, via SMS ou via WhatsApp
um conteúdo motivacional humanizando a plataforma.
É muito interessante, sim.
É porque, o que eu falei pra vocês, né?
Vamos supor, no caso do Ricardo, né?
O cara entrou e assistiu o curso num dia, por exemplo, assim, ó.
Às vezes, até pra emitir o certificado é difícil, né, Ricardo?
Porque não dá pra calcular tudo ali, né?
Assim, você fala, ah, o Luiz, ele participou de, ao longo de um mês, ele veio aqui sete
vezes.
Eu gosto, eu gosto mais, entendeu, não?
Desse cara que...
Então, sim.
Nós temos lá um controle, a gente acaba tendo que fazer gotejamento de conteúdo, né?
Gotejamento.
Não libera conteúdo de uma vez só.
Ele vem, aí a gente vai liberando de acordo com os dias ou com o tempo de utilização.
Isso aqui é muito bom pra você poder medir isso daí.
Porque imagina só, assim, ó, numa campanha, por exemplo, pessoal, vocês estão montando
uma campanha.
E você fala, assim, ah, Luiz, eu quero medir o engajamento.
É uma palavra muito forte, medir o engajamento.
É que nem, é o mesmo esquema do abriu e clicou, né?
A pessoa abrir o e-mail, ela é uma intenção dela, né?
Mas assim, o bot pode também abrir o e-mail.
Agora, ela clicar naquele link e ir até o seu site e registrar lá que o Ricardo acessou,
é uma outra interação, assim, é um nível muito mais profundo de interação.
Aqui naquele livro que eu tô lendo ali, pessoal, a gente vai ter um conteúdo extra só
sobre ele.
Recomendo muito que vocês vejam.
Não me faça pensar, do Steve Crank.
Ele fala, né?
Às vezes você consegue medir o sucesso do sistema, não porque a pessoa leu, porque a
pessoa interagiu, mas assim, porque ela seguiu um caminho que era pra ela seguir.
Então, quando eu mando o e-mail de um webinar, eu quero que as pessoas preencham o formulário
dele.
Então, assim, pra mim não interessa se ela abriu o e-mail, não abriu.
Às vezes ela abriu, mandou o e-mail pra outra pessoa, outra pessoa preencheu, dando um exemplo
assim, né?
Mas ela clicar naquilo ali já é um caminho muito grande.
Porque assim, ela clicou.
Então, eu posso mandar um e-mail falando assim,
Ricardo, acessa aqui o meu webinar.
Ele só leu.
Eu posso amanhã mandar um outro e-mail pra ele.
Ricardo, olha só, ontem eu conversei sobre um webinar, não sei o que lá, já afunilei.
Só que assim, o cara que clicou, o Tiago foi e clicou, mas ele não se inscreveu.
Então, eu vou usar um outro argumento pro Tiago.
É mais apelativo.
Talvez, se eu for apelativo com o Ricardo, que só viu, talvez pegue mal pro Ricardo.
Mas pro Tiago, que eu sei que foi até lá, ele me deu uma outra indicação, né?
A gente vai ter uma aula também mais pra frente, quando for na parte do CRM, sobre a jornada.
O cara que abriu, o cara que leu, o cara que preencheu, eles estão em etapas diferentes da jornada.
Ele tá te dando indicações cada vez maiores, né?
Ler o e-mail é muito pouco, né?
Agora, clicou e foi até a página, já é alguma coisa.
Que não, o que o Tiago falou.
Rolou a página, já é outra coisa.
No Tag Manager, a gente vai ver que assim, eu vou ter uma landing page, né?
Uma landing page vai ter um call to action nela.
Eu consigo informar pro Maltic que o Tiago acessou a landing page.
O Maltic faz por padrão isso.
Eu consigo informar pro Maltic que o Tiago rolou a página, já é mais alguma coisa.
Porque tem gente que só abre e sai.
Mas eu posso também usar o Tag Manager pra mostrar, assim, pra informar que o Tiago viu o call to action.
O que é totalmente diferente.
Então, se o cara que chegou e viu o call to action, esse cara aí, eu até posso mandar um e-mail imediato pra ele.
Eu posso ser mais agressivo com ele.
Ô Tiago, tudo bom?
Olha, eu vi que você se interessou pelo nosso material.
Você não quer se inscrever hoje ainda?
Porque assim, ele foi até um lugar ali.
Talvez aquele cara que só abriu, se eu fizer isso pra ele, porque ele não me deu nenhuma dedicação.
Ele só abriu.
Se eu mandar isso pra ele, pega mal.
Então, é muito bom, pessoal, eu ter esses contadores aqui, esses esquemas aqui, porque me ajuda muito na questão de você poder medir o engajamento.
Então, não só as páginas visitadas, como também a sessão.
No caso do e-mail, não só a abertura, como o clique.
Então, é importante isso aí, tá, gente?
Essa sessão é só número de sessões.
Ela não captura o tempo de sessão, não, né?
O tempo, não.
O Maltic registra, viu?
O tempo de sessão.
Mas ele ainda não tem uma opção aqui da gente poder filtrar.
Mas ele registra o tempo na página também.
Dá pra buscar pelo N8N, não?
Dá pra fazer um SQL no banco.
Pelo N8N, eu vou ir direto no banco e buscar isso aí.
Até no curso, eu vou mostrar isso aí.
Como que eu pego informações do banco do Maltic e devolvo pro Maltic através de segmento, por exemplo.
Mas sem os fios que estão aqui.
Eu vou montar um SQL lá no N8N.
Vou fazer um SQL maluco lá e vai me retornar X contatos.
Eu vou vir pela API e vou pôr no segmento.
Então, assim, eu falei, o Maltic é uma maravilha.
Porque, assim, hoje ele não tem tanta opção na interface.
Eles mexem em muita coisa, acaba esquecendo um pouquinho isso daqui.
Mas tem muita coisa no banco do Maltic, é muita informação que você pode casar.
Desculpa.
Não, pode falar.
É porque quando a gente começa a trabalhar com as estratégias mais fortes, mais pensadas, mais planejadas mesmo.
Por exemplo, a minha redatora faz o conteúdo pra eu poder disponibilizar pro meu cliente.
E ela sabe, olha, esse conteúdo aqui, ele dá mais ou menos três minutos de leitura.
Cinco minutos de leitura.
Então, eu tendo essa métrica e conseguindo buscar isso no Maltic ou em qualquer outro canto, de quanto tempo o cara ficou em determinado URL, eu sei o quão que essa pessoa tá interessada naquela situação, naquele tema, né?
É, e assim, a contagem de sessões, né?
Então, você vai ter um lead que ele até converte, mas ele navegou pouco.
Tem gente que é assim.
E você vai ter aquele cara que navega, navega, navega e você vai perceber que demora muito mais pra ele converter.
Então, é bom você ter uma métrica da sua base, como que tá, qual que é a porcentagem maior aí.
Qual que é o nível de consciência deles, né?
Os que navegam pouco e convertem rápido ou os que demoram mais pra converter, entendeu?
Porque, assim, eu vou tá colhendo a informação da sessão e aí eu conto lá, ó, eu tenho esses leads aqui que converteram.
Vamos fazer uma estatística de conversão?
Quantos por cento teve uma?
Quantos por cento teve duas?
Quantos por cento teve dez?
Quantos por cento teve vinte?
Entendeu?
Aí você vai conseguir enxergar.
Nossa, a minha base, ela demora muito pra converter.
Então, não adianta eu lançar um curso relâmpago que eles não vão comprar.
Mas, assim, é legal porque o Maltic tá acumulando informação pra mim, ele tá salvando lá pra mim.
Eu não tenho como acessar isso pela interface aqui, mas eu tenho como ir no banco lá e buscar isso, né?
Que vai ser a parte do MetaBase do curso, né?
Onde a gente vai mostrar como é que você pode explorar melhor.
Mas aqui já tem bastante coisa, né?
Mas, assim, entenda que o banco do Maltic tem uma infinidade ainda, né?
De opções aqui.
Maravilha, cara. Valeu.
Pessoal, pegar aqui, então, essa questão do número, de campos numéricos, segmentos com número,
de eu poder usar não só campos do Maltic, mas também essas duas opções aqui, né?
As três opções, né?
O URL visitado, seção de página e contagem de e-mails, que o Maltic calcula em tempo real pra mim e aplica o filtro.
Beleza?
Vamos pro próximo.
O nosso próprio amigo aqui, ó.
Que é...
Vou pegar o outro que é o...
Esses daqui, né?
Então, o que acontece, pessoal?
O Maltic, em relação à data, também é muito poderoso.
Muito poderoso, assim.
É uma coisa que a gente tem que tirar o chapéu pra ele.
A gente tem que criticar, a gente tem que elogiar, a gente tem que elogiar, né?
Mas, assim, em relação à data, é muito legal.
Porque, que nem a gente tá conversando aqui, né?
Em relação ao engajamento.
A data tem tudo a ver.
Então, por exemplo, lá o custódio teve 50 sessões.
Ele teve 100 page hits.
Só que faz um ano isso.
Aí já é outra história.
Como é que eu vou vender um curso pro custódio?
Faz um ano que ele conversa.
Lá atrás, ele teve ativo na base.
Hoje, ele não tá mais.
Então, quando eu vou pensar em segmentação, pessoal.
Eu vou pensar em montar um grupo.
A data, o campus do tipo data, eles são importantes, né?
Não só os campos que eu posso criar no Maltic, mas esses daqui.
Esses sete campos aqui, ó.
Aqui o Maltic.
Sete campos não, né?
Sete opções que ele oferece.
Automaticamente pra mim.
Então, olha só.
Uma opção que eu tenho aqui, ó.
É o data adicionada.
O adicionado é assim que o Maltic faz o primeiro registro desse contato aí.
Então, sim.
Ele ainda é um anônimo.
Ele acessou a primeira vez o meu site.
É o que o Maltic chama de adicionado.
Então, foi o primeiro ponto de contato que ele teve com o meu conteúdo.
Em algum momento, esse cara vai preencher um formulário pra baixar um e-book.
A Débora montou um conteúdo legal lá e quer disponibilizar pra ele através de um formulário, né?
A gente chama de portão, né?
Ele tem que passar pelo portão ali pra poder consumir um conteúdo.
E aí, vai ser o data identificado.
Ou seja, a primeira vez que ele preencheu esse formulário pra mim e informou os dados dele.
É a primeira, tá, gente?
Luiz, o cara preencheu dez vezes o formulário.
O identificado vai ser sempre a primeira.
O Maltic não modifica esse dado aqui nos próximos envios e formulários.
É sempre o primeiro.
Então, eu vou saber o dia que ele entrou como anônimo.
O Maltic começou a rastrear esse cara pra mim ainda como anônimo, né?
Através do tracking, através do cookie.
Esse cara, como eu falei pra vocês, né?
Eu não gosto do termo, mas ele mordeu lá a isca.
Então, ele caiu no artigo da Débora.
Falou, nossa, legal pra caramba esse artigo da Débora aqui.
E aí, ela pôs lá um formuláriozinho pra falar pra ele.
Olha, quer receber mais por e-mail?
Ou então, acesse aqui um conteúdo exclusivo, né?
Eu vou preencher nesse formulário aqui.
Você vai receber um e-book, por exemplo.
É o identificado.
Então, eu vou falar, opa, agora eu sei quem que é esse cara.
Esse cara aqui é o Luiz.
Certo, pessoal?
Então, eu tenho esses dois campos que são nativos do Maltic.
Além disso, eu tenho o modificado.
Que foi a última vez que esse cara me informou alguma coisa.
Que também é importante, né?
Então, imagina que eu tenha o custódio.
Vamos supor assim, eu vou contar um caso meu pra vocês, né?
Ao longo do último ano, eu mudei duas vezes o telefone.
Porque eu uso dois chips no meu celular.
Eu tenho dois chips no celular.
E aí, eu acabo usando mais um chip do que o outro.
E aí, como eu não tinha plano no outro, né?
Eu usava só pra ligação local aqui.
Eu não paguei e perdi o chip.
Você fez duas vezes comigo.
Então, se nesse um ano,
Quem foi mandar um SMS pra mim,
Não conseguiu mandar mais.
Ele ficou pra trás aí, entendeu?
Teve uma outra vez também que eu quebrei o chipzinho
E eu não quis fazer a portabilidade do número.
Eu troquei o número também.
Então, foram três vezes que eu troquei de número do telefone.
Eu sou um péssimo lead
Pra quem vai mandar o WhatsApp ou o SMS.
Mas assim, eu consigo pesquisar
Quem faz algum tempo que não me informa nada.
Então, vamos supor que eu quero montar uma campanha
De aquecimento aí, de reaquecimento da base.
E eu vou montar um material legal, né?
Vou montar um e-book interessante.
Lembra sempre, pessoal.
É uma troca, né?
Você dá seus dados em troca de algo de valor.
Então, vamos dizer assim.
Um artigão no blog é uma coisa de valor.
Eu posso pôr esse artigão no blog
A Débora bateu lá um artigo com 10 mil palavras, por exemplo.
Eu posso falar assim.
Isso aqui não vai ficar público, por exemplo.
Isso aqui vai ser só pra quem preencher esse meu formulário aqui.
Então, oculto do Google.
Eu deixo a página com uma URL diferente pra ninguém adivinhar ela.
Então, só vai acessar por aquele formulário ali.
O caminho é mais fácil, né?
Então, assim, eu consigo saber.
Olha, eu vou montar um e-mail aqui.
Vou encanear pra minha base.
Eu vou pedir o nome, o telefone.
Já vem autocompletado, né?
Porque o Maltik permite você fazer esse formulário autocompletado.
Já vem tudo preenchido.
O cara vai bater o olho e vai falar.
Opa, meu telefone mudou.
Ele vai lá e arruma o telefone pra mim.
O Maltik salva aqui, ó.
Data modificada.
Então, eu consigo saber qual foi...
Quando o Maltik identificou pela primeira vez.
Qual foi a data onde a pessoa se identificou.
E qual foi a última vez que ele atualizou os próprios dados.
Isso aí é fantástico pra quem quer manter...
Que é o caso aqui do Ricardo, né?
Quer manter uma base de alunos, por exemplo, que mudou os dados.
Você consegue fazer uma campanha recorrente.
Então, a cada seis meses...
Fez seis meses que o Luiz modificou os dados dele.
Eu vou mandar um e-mail...
Eu vou fazer uma campanha com o Luiz.
Fala, Luiz, olha só.
Pra manter a nossa comunicação sempre ativa e sem ruído, sem erro.
Eu preciso que você revise os seus dados aqui com a PowerTik.
Clica aqui caso você tenha mudado de endereço, mudado de telefone.
Ou você queira atualizar alguma outra informação.
Entendeu?
E assim, se o cara falasse...
Ah, não mudou nada, ele ignora.
Beleza, mas eu tô dando a opção pra ele se atualizar.
Então, é uma questão interessante do Maltik isso aqui.
Certo, pessoal?
Pegaram essa parte aqui?
E tem isso aqui, né?
Que esse aqui é o bichão mesmo, né?
Esse aqui é o data da última atividade.
Foi a última vez que o Maltik viu esse cara.
Seja num e-mail, num formulário, no tracking.
Assim, é a última vez que essa pessoa passou por aqui.
Então, também é um campo muito legal, né?
Então, eu sei quando que o Maltik registrou ele a primeira vez.
Eu sei quando o cara converteu.
Eu sei qual foi a última vez que ele me informou alguma coisa.
Eu também sei qual foi a última vez que ele entrou em...
Algum conteúdo meu entrou em contato com ele.
Seja por um page hit, por um e-mail aberto, um formulário preenchido, um ativo que ele baixou.
Então, esses quatro aqui, pessoal, são campos do Maltik e são fantásticos, né?
Isso aqui ajuda muito mesmo o nosso dia a dia, né?
E funciona muito bem isso aqui no mundo do Maltik.
Funciona muito bem mesmo, né?
Acho que quem já usa Maltik aqui tem contato com algum desses quatro campos aqui, porque ajuda mesmo, né?
Alguma pergunta, pessoal, em relação a esses quatro campos aqui, antes da gente passar para os próximos três campos?
O data adicionada é quando ele preenche o formulário.
Não, o identificada é quando ele preenche o formulário.
O adicionado aqui é quando ele está lá, mas...
Você não sabe que é ele ainda.
Ah, tá.
Entendeu?
Isso, é quando ele está navegando ainda sem a gente saber quem que é, entendeu?
Entendi.
O anônimo, no caso aí, né, Luiz?
O anônimo, isso.
O anônimo, ele vai ter o adicionado preenchido, entendeu?
Ele não vai ter o identificado ainda.
Beleza, pessoal?
Isso aqui?
E aí, ó, eu tenho mais três campos que são campos calculados, né?
Naquele mesmo esquema lá dos campos numéricos de pontuação, né?
Então, assim, é...
Como é que eu vou dizer para vocês, assim?
Isso aqui é em tempo real, né?
Então, por exemplo, ó.
Data de envio do e-mail.
Eu posso vir aqui e escolher esse campo e falar assim, ó, Maldi,
eu quero que se você segmente contatos que receberam o e-mail entre o dia 1º de abril e 30º de abril.
Ou então, eu quero saber quem são as pessoas que receberam o e-mail na última Black Friday.
Por exemplo.
Acontece muito isso, gente.
O cara faz um cupom na Black Friday e em dezembro ele ainda quer utilizar aquele cupom.
Ele está valendo ainda, né?
Então, ele quer saber quem que recebeu e-mails no período para pegar só aquela faixa de leads ali.
Quem não recebeu o e-mail naquela faixa de período, ele faz outra campanha.
Mas, às vezes, você quer saber quem recebeu aquilo.
Por exemplo, ó, eu montei um segmento de quem recebeu o e-mail da aula passada, da semana passada, e não abriu.
Mandei outro e-mail hoje, entendeu?
Então, assim, eu consegui ir num grupo.
Por quê?
Porque vocês que estão aqui, vocês que estão aqui, vocês entraram no grupo, né?
Então, eu quero saber quem que eu mandei e que não entrou no grupo.
Então, é uma maneira que você tem de buscar por data isso daí.
Porque, às vezes, você fala, ah, Luiz, eu poderia pegar o e-mail?
Poderia, mas, assim, por data é melhor.
Porque, às vezes, eu mando tanto e-mail que é mais fácil filtrar um range de data, né?
Então, assim, isso aqui é legal pra caramba também você poder utilizar, né?
Quando foi que você mandou o e-mail para um contato?
E aí, ó, eu também tenho aqui, ó, a questão de leitura de e-mail.
Por exemplo, qual foi a última vez que a Rose leu um e-mail que eu mandei?
Então, eu posso falar assim, ó, Luiz, eu sei que eu mandei e-mail para a Rose nesse ano, certo?
Então, eu sei que eu mandei e-mail para a Rose esse ano.
Mas eu posso fazer o contrário.
Eu posso fazer assim, beleza, eu mandei e-mail para a Rose esse ano,
mas eu quero saber se a Rose leu algum e-mail meu esse ano.
Então, é uma outra configuração, né?
Um caso que eu já usei do campo enviado e lido é o seguinte,
eu quero todo mundo, né, que não lê o e-mail meu ano passado.
Porém, isso eu não mandei e-mail para o cara, entendeu?
Então, assim, ó, às vezes você quer usar essa questão,
beleza, assim, ó, eu quero saber quando que eu leu,
quando que a pessoa leu o e-mail e quando que o e-mail foi mandado, né?
Então, dá para segmentar isso daí.
E além dos dois e-mail, né, quando você mandou o e-mail,
quando a pessoa leu o e-mail, também tem quando ela visitou a página, né?
Então, assim, ah, Luiz, eu quero saber todo mundo que visitou meu site na semana passada.
Ah, Luiz, uma semana antes você entra? Não.
Quem visitou hoje entra? Não.
Eu quero saber só quem visitou semana passada.
Então, com esses três campos aqui, que são campos calculados, né,
você consegue saber essas informações aí de interação do contato, né,
que também abre muita possibilidade.
Pega o caso, por exemplo, do Ricardo, né, que tem o LMS, tem o e-learning dele.
Ele vai e fala assim, ah, Luiz, eu quero saber quem faz 15 dias que não entra na minha base.
É por aqui, ó, data da visa do URL, né, 15 dias.
Então, assim, é uma questão interessante de você abordar, né,
você poder ver quando o contato executou alguma coisa
e você poder filtrar esses contatos e fazer alguma outra coisa com eles.
Então, imagina que uma campanha de Black Friday,
você fala assim, ah, Luiz, é janeiro.
Eu quero pegar todo mundo que recebeu as minhas comunicações ano passado
e que leram as minhas comunicações da Black Friday
e que, sei lá, que visitou a página da Black Friday,
mas que não comprou nada.
Então, eu consigo segmentar essa turma aí em janeiro
fazer uma campanha específica para eles, né,
uma campanha específica para esse pessoal
que recebeu a comunicação e engajou.
Aquele que não engajou, eu não vou...
Até, pessoal, para quem quer trabalhar com gamificação,
quer fazer alguma coisa desse tipo, né,
então, às vezes, a pessoa não compra no mês
porque o cartão lá...
É muito comum fazer isso no Black Friday, né,
ela não compra no Black Friday
porque o cartão dela já morreu já em outras compras,
mas talvez em dezembro você vai ter a questão do final de ano, né,
mas em janeiro, às vezes, você vende, né,
em janeiro, fevereiro,
você consegue fazer uma venda que é do Black Friday, né,
porque o cartão do cara já deu uma aliviada.
Então, assim, já é...
Tem gente que usa essa estratégia, né,
faz o Black Friday,
mas vai reaproveitando aquilo ali por muito tempo ainda.
E não só o Black Friday, né,
qualquer ação de marketing que você fizer,
dá para você poder reciclar ela, né,
de alguma maneira.
Beleza, pessoal?
Essa questão aqui, então?
Vou mostrar alguns truques para vocês aqui
na parte de segmentação.
Então, olha só,
um campo data,
eu tenho duas maneiras de trabalhar com ele.
Datas fixas e datas relativas.
Tem até um artigão no nosso blog também
que fala sobre datas relativas no Maltic.
Data fixa é o seguinte, ó,
eu quero, por exemplo,
data da última atividade.
Eu quero vir aqui, ó,
e pegar todo mundo
que navegou no meu site
no dia 1º do sete, aqui, ó.
Especificamente nesse dia.
Quem navegou dia 2
não vai segmentar,
quem navegou no dia 30
não vai segmentar.
Eu quero saber
quem navegou no dia 1º do sete.
Beleza?
Essa parte aqui.
Usando o igual.
Ou o diferente.
Ou seja, eu quero quem navegou
em qualquer dia.
Mas se o cara abriu o meu site
na sexta-feira passada,
eu não quero saber dele.
Então, é um outro tipo de segmento.
Então, eu quero pegar todo mundo
com exceção daqueles que fizeram aquilo.
Então, imagina o seguinte,
eu coloquei um banner
no site da PowerTik ali,
no nosso sistema, né,
com as aulas ali, né,
os links das aulas.
E eu quero pegar todo mundo
que não navegou no meu site
no dia que eu coloquei o banner.
Então, é um segmento
que você pode fazer.
Porém, essa data aqui, ó,
ela está fixa.
Então, eu vim aqui, ó,
eu escolhi no calendário.
Então, isso aqui
é o que a gente chama
de datas fixas, né?
Você pode fazer aqui, ó,
maior que...
Ah, eu quero pegar todo mundo
que navegou no meu site
maior do que...
Aqui, ó,
vou pegar meia-noite aqui, ó.
Ou seja, nesse mês, ó.
Todo mundo que navegou
no meu site,
que teve uma atividade comigo
nesse mês.
Então, é perfeitamente
vim aqui, ó, julho,
ó, 4 de julho.
Então, todo mundo que navegou
do dia 1º para cá.
Todo mundo que navegou
do dia 1º para trás.
Então, quem navegou em julho,
eu não quero.
Eu só quero quem navegou
até o mês passado.
Então, eu vou usar o menor.
A data continua sendo fixa, tá, gente?
Então, vai continuar sendo julho aqui.
A opção do maior, maior, igual, né?
Então, o maior, igual vai incluir o dia 1.
Menor, maior, vai excluir o dia 1.
Vai ser a partir do dia 2, né?
Menor, igual, mesma coisa, tá?
Vazio.
Muito importante também vazio.
No Malti, pessoal,
alguma coisa o cara tem.
Se ele preencheu um formulário,
vai ter atividade.
Se ele abriu o e-mail,
ele vai ter atividade.
Se ele navegou no seu site,
ele vai ter atividade.
O que acontece?
No mundo do Malti,
como o Malti é um sistema
muito rastreável,
uma pessoa que a última atividade dela
está vazia,
possivelmente é um bounce,
é um contato que não vai existir,
ou é um spantrap, né?
Quando for lá a aula de entregabilidade,
ele vai conhecer um pouco melhor o spantrap.
O spantrap é uma armadilhazinha
que os provedores espalham por aí
para quem gosta de passar robozinho
e pegar e montar a lista
e fala assim,
ah, o Luiz está mandando e-mail
para esse josei.gmail.com aqui,
só que o Luiz não sabe
que esse josei.gmail é uma armadilha
que eu, Gmail, criei
para pegar os caras
que ficam pegando listinho por aí.
Então, os provedores fazem isso
para poder conhecer um pouco melhor
a sua, ele chama de higienização da base, né?
Então, pessoal,
o contato que está na sua base
há um tempinho já,
uma semana, duas semanas,
e que não tem data de atividade,
possivelmente é um spantrap.
Ainda mais se você manda muito e-mail,
se você faz bastante web, né?
Ou um e-book.
Ah, Luiz, eu filtrei aqui, ó,
deu X contatos com a vazia, né?
A última atividade.
Esses caras aí, possivelmente,
são um problema, né?
Então, é interessante pegar isso daqui,
porque é impossível você ter um contato
na sua base,
a não ser que você não faça nada, né?
Mas se você manda e-mail,
se você tem o tracking,
se você tem o formulário,
é impossível ter um cara ali
que não fez nada,
ele não abriu nada,
ele não enviou nada
e ele não leu nada, assim, sabe?
Ele não visitou nada, assim.
Esse cara aí, possivelmente,
é um spantrap.
Na aula de entregabilidade,
a gente vai filtrar esses caras aqui no Mautic.
Tem alguns truques ali
para a gente poder saber.
Mas é importante saber que
campo data,
você pode fazer o vazio.
E também é o que não está vazio, né?
Então, a mesma coisa, né?
Luiz, eu tenho aqui, ó,
o nível 1 de engajamento.
O nível 1 de engajamento
é o cara que tem,
pelo menos uma atividade registrada.
O Mautic registrou lá
que no dia 14 de fevereiro
ele fez alguma coisa,
entendeu?
Então, já é um ponto
para esse cara aí, né?
Já é alguma coisa, entendeu?
Agora, aquele cara
que não tem nada,
que está vazio mesmo,
assim,
ele faz um mês
que está com você
e está vazio
a atividade dele,
esse aí você já pode
pôr para os canteis já.
Mas isso aí é assunto
de uma aula mais para frente.
Pegaram aqui, pessoal,
essa questão do igual,
diferente, maior
para campo do tipo data.
Posso continuar aqui?
Aí vem
a questão aqui do
data relativa.
Então, até agora,
eu vim aqui nesse campinho aqui,
eu cliquei e escolhi um dia, certo?
Peguei um dia fixo ali.
Só que o Mautic é legal,
o Mautic é amigo nosso.
Ele permite que eu venha aqui
e escreva,
por exemplo,
escreva em inglês,
tem que ser em inglês,
esse cara aqui,
menos set day,
por exemplo.
É day mesmo, tá?
Não é no plural.
Isso aí é o quê?
Lá no PHP,
o PHP,
ele interpreta datas
no formato de data
e também interpreta datas
escritas em inglês.
Isso aqui
foi uma sacada
genial dos caras do Mautic
de colocar.
porque imagina
que eu quero pegar
contatos aqui,
por exemplo,
que a última atividade dele
foi maior
ou igual
a menos set day.
Então,
o que o Mautic faz?
O que é esse segmento?
Como é que vocês têm
que mentalizar isso daqui?
Ele pega o dia de hoje,
quatro,
deixa eu pegar aqui,
quatro,
aí ele vem
um,
um,
dois,
três,
quatro,
cinco,
seis,
sete,
dia 27.
Ele puxa o dia de hoje
menos sete dias
e faz todo mundo
que navegou no site
da PowerTik
do dia 27 até hoje.
O problema é que amanhã
ele vai passar a considerar
quando?
Dia 28.
Depois de amanhã,
ele passa a considerar
dia 29.
isso aí automaticamente
sem eu ter que vir aqui
e todo dia
ter que alterar
esse segmento aí
e mudar a data.
Então,
conforme os dias
vão mudando,
o parâmetro aqui
também muda junto
com os dias.
Então,
é menos sete
automático.
Amanhã vai ser menos sete
e vai ser um outro dia.
Pegaram, pessoal,
essa questão aqui
de você poder,
ao invés de você fixar
uma data,
ele calcular ali
hoje menos sete
e usar essa data
como parâmetro?
Legal,
legal.
Então,
assim,
fica dinâmico,
né?
Fica dinâmico.
Ah, Luiz,
tem que ser sete?
Não,
pode ser menos 90.
Então,
os últimos três meses aí,
ó,
ele vai pegar hoje
e vai tirar três meses
da data,
vai ver que dia
que vai cair lá
e vai falar assim,
ó,
do dia 25 de abril,
sei lá,
pra cá,
eu quero saber
quem que interagiu
com a Partic,
né?
Então,
você consegue montar
um segmento
de contatos
mais recentes.
Agora,
o menor ou igual
te dá uma outra visão,
né?
Ele vai pegar os caras
que já faz um bom tempo,
três meses,
que não interagem
com você,
né?
Ou o que a gente chama
de lead frio,
né?
Aquele cara que tá esfriando.
Então,
aquele cara que nesse mês
tá falando com você,
eu vou chamar ele de quente.
De zero a 30 dias,
aqui ó,
menos 30 dias.
Então,
esse cara aqui é quente,
ou seja,
ele faz pouco tempo aí,
vai,
que ele tá interagindo comigo.
Esse cara,
por exemplo,
ele sabe,
ele já sabe
que existe
a Universidade de Maltic,
nesse período aí.
Um cara que,
ó,
menos 60,
tem dois meses
que esse cara
não interage comigo.
Esse aí já nem sabe
da Universidade de Maltic.
Então,
se eu fosse mandar um e-mail
pra esse grupo de pessoas hoje,
com certeza eu ia anunciar,
eu ia anunciar pra eles
a Universidade de Maltic.
Agora,
o cara menos 90,
ele não sabe nem
que saiu o Maltic 3.3,
3.3.
É,
ele já não pega
nem o Custom Objects ainda.
Então, assim,
isso aqui é legal pra caramba,
gente,
porque você consegue observar,
a sua base
em grupos diferentes, né?
Então,
esse cara aqui,
por exemplo,
ele tá no momento
da minha jornada ali,
muito específico.
Então,
pra esse cara aqui,
eu consigo mandar um e-mail
pra ele falando
de Custom Objects
e de Universidade de Maltic
na mesma copy,
por exemplo.
Vai ter um impacto
maior nele.
Agora,
vamos supor,
o cara que entrou
semana passada,
talvez já comprou
até o curso.
Eu vou mandar um e-mail
pra ele falando do curso.
já não cabe,
entendeu?
Então, assim,
é legal isso aqui, né?
Você poder olhar
pra trás na sua base
e com base
nessas datas relativas aí,
as pessoas vão entrando
e vão saindo, né?
Então,
se o cara que entrou
nesse segmento aqui,
faz três meses
que ele não tem
nenhuma atividade,
eu vou lá
e monto um segmento
e mando um e-mail
pra ele.
Ele lê esse e-mail.
O que acontece com ele?
Ele vai sair
desse segmento aqui,
o menor ou igual
pra um caso, né?
Ele vai sair
porque agora
a data de interação dele
passou pro dia de hoje.
E eu tô pedindo aqui,
gente,
que faz mais de três meses
que ele interage.
Então,
eu mandei um e-mail
pra ele hoje,
ele abriu,
ele vai sair desse segmento
meu aqui.
Ele deixa de ser
um lead frio
e pode passar
a ser um lead
de quem de novo.
Pelo menos
um lead recente,
alguém que tá
inteirado
nos últimos assuntos
que a gente tá falando, né?
Então,
isso aqui é legal, gente.
Isso aqui é a mão na roda.
É uma informação
muito valiosa.
Luiz.
Oi?
O segmento hoje
é em português mesmo
ou você pode dar em inglês também?
Aqui você pode pôr
today.
Today, né?
Ah, já,
é verdade.
Today.
Ah, ele pega hoje.
Yesterday,
tomorrow,
entendeu?
E também eu posso
pôr aqui, pessoal,
data pra frente, né?
Então, aqui, ó,
maior ou igual a.
Um pouquinho, ó,
mais 10 day.
Então, imagina
que você tem um campo ali,
a Rose, por exemplo,
ela criou um formulário
onde a pessoa
vai especificar uma data
que é o melhor dia
pra,
vamos supor assim,
que dia que você quer
que seja
a próxima live?
Vai ter a turma
que marca domingo, né, Rose?
Ah, eu quero ir domingo
à tarde, né?
E vai ter,
mas assim,
vai ser sortido.
Um marca a segunda,
um marca a terça,
um marca a quarta.
Aí a Rose fala assim,
ó, beleza,
o que eu vou fazer?
Como teve bastante gente
e teve um volume grande
de pessoas que
escolheram os dias,
eu vou fazer uma live por dia.
Então,
ela pode pegar
quem marcou
semana que vem,
na segunda,
quem marcou na terça,
quem marcou na quarta,
entendeu?
então ela consegue
cada dia que o dia,
vamos supor,
hoje,
ela manda pra quem
marcou dez dias pra frente.
Amanhã,
ela marca pra quem
marcou dez dias pra frente
baseado na manhã.
Então,
hoje é dia quatro,
hoje ela manda
pra quem tá quatorze.
Amanhã é cinco,
ela manda pra quem
marcou quinze.
Depois da manhã é seis,
ela marca pra quem
marcou dezesseis.
Então, assim,
dá pra criar até
esse tipo de mecanismo,
esse robozinho,
vamos dizer assim,
pra você poder conversar
com pessoas também
que estão,
que agendaram alguma coisa
pro futuro, né?
Geralmente,
você usa do passado,
você usa o que a pessoa
abriu,
o que ela fez, né?
Mas tem a opção também,
pessoal,
de você poder salvar
uma data ali
pro futuro.
Um caso muito legal
que eu já vi disso daqui,
de cliente nosso aqui,
é um consultor
que ele marca a data
da próxima interação
com o cliente dele.
Então,
eu fiz uma reunião
com vocês aqui hoje
e eu falo assim,
ó,
beleza,
ele vem aqui no contato
e fala, ó,
vou falar com o Luiz Novo
dia 27,
por exemplo.
Automaticamente,
entra numa campanha ali
e ele já dispara
o e-mail pro cara.
Ele mesmo não dispara,
né?
O robozinho do Maltic
vai disparar.
Entendeu?
Então, assim,
é um segmento,
é uma coisa muito legal
pra quem trabalha
com uma base de dados
e você quer estar sempre
se comunicando
com a base de dados.
Então,
essas datas relativas aqui,
ó,
é um recurso
muito poderoso do Maltic,
nem todos os sistemas
tem.
Alguns tem,
mas é fixo,
então você não pode,
não é flexível
você vir aqui
digitar o valor
que nem é o do Maltic,
né?
Então, sim,
você tem uma ferramenta
fantástica na mão aí
pra poder trabalhar
com datas.
Então, se você quiser pegar hoje,
por exemplo,
é today,
olha lá.
Então,
ele vai pegar todo mundo
aqui, ó,
igual a hoje.
Então,
todo mundo que interagiu
hoje
com a Power Tic,
ele vai poder registrar
aqui.
É,
yesterday.
Aí,
tem que pesquisar
o dicionário de inglês lá
pra poder pegar
todo mundo que interagiu
ontem, né?
Então, sim,
é muito legal,
viu, gente?
Eu aconselho vocês
a explorarem mais
a questão de data, né?
Então,
eu tive o texto,
o número e data
aqui em segmento,
porque é uma mão na roda.
Alguém tem alguma pergunta
em relação aqui
ao campo data?
Ô, Luiz,
então,
assim,
é maior
ou é menor
aquela,
a primeira coisa
que você falou lá?
Pra colocar,
tipo,
o menos sete day,
né?
Interagiu
sete dias antes.
Você coloca
maior ou menor lá?
É,
o maior,
ele vai puxar,
ele vai tirar
sete dias de hoje,
então,
vai cair dia 27,
mais ou menos,
que a gente viu, né?
Então,
é maior do que
dia 27.
Então,
28,
29,
30,
primeiro,
dia 2,
todos são maiores
do que o dia 27.
Então,
quem interagiu
na última semana,
vamos dizer assim,
entendeu?
De hoje até o,
até o sétimo dia anterior.
Agora,
caso você põe menor aqui,
ó,
você tem que pôr outro caminho.
Assim, ó,
quem faz mais de sete dias
que não interage?
Então,
é quem tem oito dias,
nove dias,
dez dias,
entendeu?
Entendi.
Então,
o maior vai pegar
os mais recentes,
o menor vai pegar
os mais antigos,
entendeu?
Entendi.
Obrigada.
Então,
assim,
nada?
assim,
é essa a ideia,
né?
Que você consegue buscar
isso, pessoal,
por e-mail.
A gente viu lá, né?
A data que abriu o e-mail,
data que visitou a página,
data da última atividade,
algum outro campo data
que você tem aí.
Vamos supor,
assim,
ah, Luiz,
eu tenho aqui
data do nascimento.
Você pode digitar aqui,
ó,
aniversário.
Ele vai pegar,
acho que é com N só.
É com dois N mesmo, né?
aniversário em inglês.
O que que ele faz
com esse parâmetro aqui?
Ele vai pegar
o dia e o mês
e vai ignorar o ano.
Então,
eu tenho aqui um campinho
chamado data de nascimento,
que tá na data.
Então,
ele vai falar assim,
opa,
hoje é aniversário da Rosa,
por exemplo.
Por quê?
O dia tá igual
e o mês tá igual,
independente do ano.
Então,
é um campo dinâmico também.
Só que esse campo aniversário
aqui,
não necessariamente,
gente,
ele é um campo
pra data de nascimento.
Uma outra automação
muito legal que eu vi
é quando,
vamos supor assim,
o dia que o cara
virou seu cliente,
por exemplo.
Então,
anualmente,
você pode mandar um e-mail,
ó, Luiz,
para,
hoje tá fazendo mais um ano aí
que a gente tá junto
na sua jornada,
com o Malte,
que não sei o quê.
Também é legal, né?
Vamos supor assim,
a data da última,
vamos supor assim,
a Rosa fala,
só Luiz,
eu vou controlar aqui,
por exemplo,
os meses que a pessoa
fez alguma consulta comigo,
então você pode utilizar assim,
ah,
o Luiz,
ele baixou o e-book tal dia.
Então,
todo mês,
naquele mesmo dia do mês,
se você for alterando,
né,
ele vai poder entrar aqui
nesse modo aniversário,
entendeu?
Então,
assim,
é uma questão legal também
de você poder utilizar,
né,
nesse parâmetro aniversário,
você considera o mês
e o ano, né?
Tem gente que gosta
até de salvar em campos
separados,
né,
em vez de criar um campo data,
salva como número,
o dia,
o mês,
o ano e campo separado.
Dá mais trabalho, né,
mas fica esse critério,
mas caso você tenha um campo data
de aniversário,
você usa esse parâmetro,
que você pode mandar um parabéns
automático aí para as pessoas.
Beleza?
Pessoal,
depois desse campo,
que a gente viu o campo data aí,
né,
tem essas opções todas,
tem um outro tipo de campo,
que é o campo boleano,
que eu não estou com ele aqui,
eu vou criar um,
daí depois eu faço uma aula
para vocês,
que eu fui criar ali,
até com um bugzinho no Maltic,
eu acho que é um bugzinho
no Maltic,
ele não está deixando
eu criar lá o,
o campo do tipo data,
do tipo boleano,
depois eu vejo,
eu passo para vocês isso daqui,
mas deixa eu mostrar para vocês
um outro aqui,
ó,
eu tenho o campo de lista,
é o,
deixa eu pegar aqui um campo de lista
para vocês verem,
acho que é o,
é,
e com o Maltic,
alguns,
alguns tipos de campo,
se eu criar um campo lá
do tipo selecione,
é,
o selecione múltiplo,
né,
o selecione,
e alguns outros campos internos
do Maltic,
eles,
ele deixa eu poder,
é,
escolher as opções
usando uma lista,
então,
por exemplo,
eu tenho lá o tracking
instalado no meu site,
e eu quero falar assim,
ah Luiz,
eu quero usar o tracking
para monitorar quem tem Android,
e eu quero falar assim,
olha,
eu tenho um aplicativo
no,
no Google Play,
por exemplo,
tem gente,
como o mundo do iPhone
é um pouco mais restrito,
às vezes você consegue até lançar
antes o seu aplicativo
para Android,
e demora muito mais
para lançar um aplicativo
para iPhone,
tem gente que nem lança,
o aplicativo para iPhone,
não acaba fazendo
um web app mesmo,
algum outro tipo
de aplicativo
para evitar a loja,
né,
então você pode vir aqui
e falar,
ah Luiz,
eu tenho o tracking
no meu site,
todo mundo que navegou
no Android,
eu quero mandar uma mensagem,
quem veio aqui
e navegou no Apple,
acho que está com uma Apple aqui,
eu quero mandar uma outra mensagem,
quem navegou no Google TV,
quem navegou no,
então sim,
você consegue vir aqui,
aqui no Mac,
por exemplo,
então você consegue vir aqui
e saber,
quem é o iOS,
não está com um iOS,
então todo mundo que tem um Mac
ou um iOS,
vai entrar nesse segmento aqui
e você vai mandar um link
para ele,
olha,
você pode acessar
o nosso site,
instalando o nosso web app,
o nosso aplicativo
na Apple Store,
então esse tipo de campo aqui,
que o mouse dá uma listinha,
então é interessante você ver também,
caso você crie um campo
do tipo selecione
ou um campo do tipo
múltipla seleção
que a gente viu na aula passada,
ele também vai ficar assim,
o que é legal disso aqui,
gente,
facilita o nosso input,
lembra que eu falei para vocês
que quando eu uso
um campo texto,
o texto tem que estar igual,
então imagina que eu vou salvar um,
eu criei um campo lá
chamado tipo de telefone,
e nesse campo eu vou salvar
Android e iPhone,
se eu uso um campo texto,
eu vou montar um formular
que a pessoa vai escolher,
mas quando eu for pesquisar,
eu vou ter que escrever o Android,
se eu usei o A maiúsculo no Android,
vai ter que ficar igualzinho
o valor que está salvo,
chega uma hora,
pessoal,
que fica ruim de lidar com isso daí,
você fala,
nossa Liza,
não lembro como é que eu escrevi,
e quando você pede
para a pessoa poder escolher
algum nome de produto,
ela escreve sigla,
ela escreve tudo errado,
tem gente que não dá espaço,
eu escrevo errado para caramba,
porque o programador,
a gente costuma escrever
sem fazer as mesmas palavras,
na hora que eu vou escrever,
mesmo assim eu me enrolo todo,
cabeça num trabalho legal,
né,
então assim,
esse tipo de campo selecione,
e o selecionar múltiplo,
ele não só padroniza o seu banco de dados,
mas também padroniza aqui
na hora de criar o segmento,
então ele vai ficar
uma listinha muito legal
para vocês poderem escolher aqui,
então fica muito mais fácil
de trabalhar esse campo,
esses campos aí,
e esses campos pessoal,
eles usam,
eles usam outros operadores,
né,
então eu tenho vazio,
nesse caso aqui específico,
por exemplo,
mas você aplica
qualquer campo
desse tipo aqui,
tá,
ou seja,
a pessoa não escolheu
nenhuma opção,
então está vazio,
o incluindo,
eu quero todo mundo
que tenha,
e aqui a Rose,
por exemplo,
aqui Rose,
é um ou,
por padrão é um ou,
então que tenha ou um Mac,
ou um iOS,
ou um BlackBerry,
olha quem tem um BlackBerry,
saudade ainda do BlackBerry,
ou quem tem um BOS,
por exemplo aqui,
é um ou,
qualquer um desses quatro aqui,
entra no segmento,
eu estou incluindo,
mas eu posso excluir também,
pessoal,
excluir não é apagar os caras,
tá,
eu só quero colocar nesse,
nesse segmento aqui,
qualquer pessoa
que não tenha um Android,
ah Luiz,
eu tenho aqui um telefone
com Windows,
eu tenho um telefone,
um Ubuntu,
por exemplo,
né,
não vai entrar,
quer dizer,
vai entrar,
não vai entrar
só quem tem Android,
ah,
eu tenho um Samsung,
eu tenho um Xiaomi,
não vai entrar aqui,
porque eu estou excluindo,
então é legal,
é importante,
tá gente,
vocês entenderem isso aqui,
tá,
quando você usar incluindo,
ele vai pegar as opções aqui,
viu,
tem que ficar bem atento,
essa opção aqui,
esse tipo de campo,
né,
então eu posso verificar,
está vazio,
ou seja,
não tem nada,
se não está vazio,
ou seja,
tem alguma coisa,
ou eu posso ir direto
no item direto,
né,
incluindo ou excluindo,
aí fica a critério
da lógica do segmento de vocês,
esse tipo de campo aqui
é muito legal,
até esse campo do tipo selecione,
eu particularmente
acho uma mão na roda
isso daqui,
padronizo os seus dados,
a gente vai ver isso aqui
depois na aula de modelagem
de dados,
né,
e fica mais fácil,
para armazenar informação,
fica mais fácil,
para montar o formulário,
e fica mais fácil,
para depois vir aqui
e segmentar.
Alguma pergunta aqui?
A Débora falou que,
incluindo,
voltou a funcionar como
ou,
sim,
é ou,
o padrão dele é ou.
sim.
Valeu,
Débora,
a palavra bug,
ela vai andar um pouco
junto com o Maltic aí,
viu?
O custódio está um tempo,
e não é custódio,
não é custódio,
custódio.
Mas assim,
a Débora falou também
que está com um bug no tracking.
Depois a gente vê,
Débora,
o que pode ser?
Bug Maltic é sinônimo.
É,
é o keyword mais procurado
do Maltic,
é o bug Maltic.
Bug Maltic e Cache,
Maltic e Cache.
Esse aí é o,
é o top.
Beleza,
pessoal,
alguém tem alguma pergunta
aqui desses segmentos aqui?
Aqui,
tem,
é,
outros dois tipos
de segmento,
que também é importante,
a gente falar,
que é a questão das tags,
né?
A gente vai falar mais para frente
sobre tags, né?
Deixa eu ver como é que está aqui.
Não sei se eu escrevi errado,
eu escrevi tudo errado.
Deixa eu ver se eu tenho tag aqui,
ó.
Tem.
Então,
a tag é o mesmo esquema, né?
Eu posso verificar
se o contato tem uma tag
ou se tem alguma dessas duas tags aqui,
se ele não tem nenhuma tag
ou se ele tem pelo menos uma tag
o incluindo e o excluindo.
Então,
nesse caso aqui,
ó,
é o mesmo,
a mesma,
a mesma regra que se aplica
àquele selecionar múltiplo,
né?
Conforme você for criando
suas tags,
elas vão sendo listadas aqui,
ó.
Então,
nesse caso aqui,
eu quero todo mundo
que tenha tag in-to-n,
ou que tenha tag importado,
ou que tenha tag newsletter.
Se tiver qualquer uma
dessas três aqui,
ele vai entrar nesse segmento aqui.
Ou então,
não.
Eu quero todo mundo, ó,
que não tem tag nenhuma.
Ah, Luizão,
li de novo,
e não tem tag,
eu não fiz nenhuma marcação nele,
né?
Geralmente, pessoal,
você usa esse tipo de
de etiqueta aqui,
pra você poder conhecer,
assim,
o grau de interação do cara.
Então,
no meu caso,
que é por exemplo,
se o cara acessar o meu app,
ele ganha tag.
Se ele preencher o webinar,
ele ganha tag.
Se assistir aula,
ele ganha tag.
Se ele assistir algum vídeo
na minha parte de vídeos abertos,
ele ganha tag.
Então,
o cara que não tem tag,
ele não interagiu muito mesmo,
né?
Ele pode até ter vários page views
em outras páginas do meu site,
né?
Ele pode ter 20 page views
na página de contato,
por exemplo.
Então, assim,
não me diz nada, né?
Mas o cara que não tem tag,
eu quero montar um e-mail,
talvez você manda aqueles
no formato de newsletter,
que você dá várias opções
pro cara,
pra ver se ele clica em algum
e marca ele alguma coisa, né?
E tem também aqueles
que você quer falar,
ó,
eu quero pessoas que tem tag,
qualquer tag.
eu não tô...
Quando o seu uso não tá vazio,
você não tá especificando
qual tag que é.
Então,
quem não tem nenhuma tag,
quem tem pelo menos uma tag,
ou aqui você vai poder incluir
quem tem tag,
quem não tem tags específicas,
né?
Pegaram, pessoal,
essa parte aqui das tags?
Ela é bem simplesinha de usar,
né?
O mesmo modelo do...
do múltiplo.
Ô, Luiz,
e os campos que não tem aqui,
a gente vai lá em campos e faz?
E cria.
Todo campo criar lá vai aparecer aqui.
Ah, tá.
Porque eu tava procurando aqui,
mas não tem no meu.
É porque você criou lá.
Isso.
Eu posso criar alguns campos aqui.
Aí o padrão vai ter nome,
e-mail, telefone,
todo o molde que tem,
mas você vai lá e customiza
do seu módulo.
Ah, sim.
E aí queria te perguntar uma coisa.
Você falou aquele dia de...
Que eu poderia perguntar, né?
Quantidade de ansiedade lá, né?
Mas você tem algum exemplo
de quando você faz isso?
Por exemplo,
é uma página?
Como que você faz assim?
É assim, ó.
É sempre uma troca.
Então imagina, Rosa,
que eu vou se posicionar.
As pessoas que seguem você,
elas vão seguir você
porque elas entenderam
que você tem a ver com ansiedade.
Entendeu?
Geralmente é assim.
Ou porque você fez um anúncio,
também vai trazer pessoas
que não conhecem,
você ainda vão conhecer agora, né?
Mas o anúncio,
você está relacionando elas
com ansiedade.
A palavrinha é ansiedade.
Aí você vai usar estratégias
para conseguir
essas informações aí.
Então é mais comum
que tenha um e-book.
Então, por exemplo,
vamos supor assim, Rosa,
você monta um e-book
de duas páginas
que é um diagnóstico
de ansiedade.
Então, por exemplo,
você é uma pessoa
que fica...
Por exemplo,
eu fico mexendo
minha perna toda hora aqui.
Desde criança,
eu fico mexendo minha perna.
Eu durmo mexendo a perna.
A minha mulher fala assim,
Luiz, você está dormindo,
você está balançando a perna.
Então você pode perguntar,
você fica balançando
a sua perna o dia todo?
Fico, por exemplo.
Você não consegue se concentrar?
Por exemplo,
não consigo me concentrar.
Você não termina a atividade
quando você começa?
Então, assim,
você monta uma listinha
que vai ser útil
para o cara poder
se diagnosticar
de alguma maneira, né?
Mas o objetivo ali
é ele fornecer
os dados dele
para ter acesso
a essa listinha.
Esse que é o truque.
É ali que você colhe.
Entendeu?
Tem que ser algo
de valor para ele.
Algo que vai ajudar.
Hoje em dia, né?
Antigamente, Rô,
você fazia coisa
muito descartável.
Você podia montar lá
qualquer coisa
que o cara preenchia.
Hoje está mais difícil
você conseguir
a tal da conversão, né?
Então tem que ser
um material bom.
Talvez um vídeo,
você gravar um vídeo
explicando 10 dicas
para a pessoa
poder lidar
com a ansiedade de manhã,
por exemplo.
Só que só vai assistir
esse vídeo aí
quem preencher
um formulário
se eu informar lá
o grau de ansiedade.
Entendeu?
Se ele não preencher
aquilo, ele não acessa.
Entendeu?
É, eu tenho um e-book
que eu fiz, né?
Com três dicas de ouro
para você dar início
ao controle.
Isso aí é uma coisa, né?
Mas eu queria saber assim,
porque você falou assim,
ah, você pode fazer
uma pesquisa com eles,
não sei o quê, né?
Mas como entra essa pesquisa
nessa...
Ele vai ganhar o e-book
preenchendo os dados.
Mas como eu entro
com essa pesquisa
nisso aí?
Tipo, antes de ganhar o e-book,
depois que ganha o e-book,
como que você coloca isso?
É, assim...
Quantidade de ansiedade,
por exemplo.
É, você pode utilizar isso
no formulário do e-book,
porque ali vai ser
a porta de entrada
do seu lead, por exemplo.
Então, ali você vai...
Como é um e-book,
você monta um formulário
para ele passar o nome,
e-mail, telefone,
grau de ansiedade,
porque é um material bom,
grande,
então ele vai te dar
mais informações.
Entendeu?
Ah, então eu pergunto ali
o grau de ansiedade.
Pergunta ali.
Por quê?
Porque, assim,
você usou o e-book
para ter o grau de ansiedade
dele.
Agora que você tem...
Você pode montar
um outro e-mail específico
para aquele grau de ansiedade.
Entendi.
Entendeu, né?
Ah, Luiz, vamos supor assim.
Eu tenho aqui
algumas psicólogas
que são parceiras,
por exemplo,
ou então você tem link
de afiliado de algum curso,
por exemplo,
você pode mandar
o link do curso
de acordo com o que
ele te respondeu.
Então, assim,
você vai usar
esse material seu
para obter informação.
Aí você vem aqui,
segmento,
esses caras, não?
Assim,
é aquela história,
Rose.
Esse primeiro,
vamos dizer,
você perdeu.
Você deu para ele
um conteúdo
para ele te dar
os dados dele.
A partir dos próximos,
com base nos dados dele,
você oferece
os materiais, não?
Vamos supor,
você poderia perguntar,
Rose,
qual o melhor formato
ele prefere
de conteúdo?
Texto,
vídeo
ou áudio,
por exemplo?
também é uma pergunta
legal de você fazer.
Aí você viu lá
que teve 50 pessoas
que falou que é vídeo
e teve duas
que falou que é texto,
você já sabe
que é melhor montar vídeo.
Então, assim,
nem sempre
eu vou segmentar
uns dados,
mas eu vou utilizar
para alguma coisa,
entendeu?
Montar um relatório
ou ter essa
noção aí, né?
Entendi.
E o formulário?
Porque eu achei
o formulário, assim,
muito amarrado, assim,
vai ter como,
você vai explicar
como a gente pode
fazer esse formulário
melhor?
É, o fórmulo do Maltic,
ele é simples mesmo,
assim,
ele é um formulário
bem simples, né?
Uma outra maneira
que tem, Rose,
é você usar o Elementor,
por exemplo,
e os dados passarem
por uma integração
e vir para o Maltic.
Você vai ter um formulário
maior que te dá
muito mais trabalho,
um formulário melhor,
vamos dizer assim.
O do Maltic,
ele resolve 100%
do seu problema,
mas ele é feinho,
vamos usar a palavra
feinho, né?
Ele é meio...
Mas, assim,
eu vou dar algumas dicas
de como que você
vai poder formatar ele.
Até tem um...
Eu montei um snippet,
um trecho de código,
onde a gente preenche
algumas informações
específicas,
copia e cola no site,
ele já formata,
entendeu?
Mas vai dar uma carinha
melhor para ele,
dar uma carinha
bem melhor para ele,
entendeu?
Do formulário, né?
Outra questão também
em relação a isso daí, né?
Geralmente,
você vai usar um tema
no WordPress,
por exemplo,
para quem usa o WordPress,
e esse tema
já formata formulários.
A gente até fala, né?
Sempre que você
for comprar um tema
ou for usar um tema,
pergunte em algum fórum,
pesquise um pouquinho,
vê se ele tem essa opção,
ele também formata formulários.
Porque a parte boa
é que o formulário
fica com a cara
do restante do site.
Ele vai acompanhar
o restante do site,
entendeu?
Não precisa você,
você não precisa se preocupar
em formatar o formulário
e não precisa se preocupar
também, assim,
quer dizer, né?
Não se preocupar, né?
Mas ele está de acordo
com o restante
do visual em torno ali,
entendeu?
Entendi.
Certo.
Então, porque às vezes
a gente fala assim, né,
que para converter
as pessoas não gostam
de ficar dando muito, né?
Quanto menos coisa
você pedir, melhor, né?
Sim.
Mas aí...
Outra opção, Rosa,
que assim,
a gente vai ter também
na parte de track avançado,
é você não perguntar
em formulário,
mas você utilizar e-mail
para fazer isso daí.
Então, imagina o seguinte,
eu te pedi só o seu e-mail.
Então, você me...
No seu e-book lá,
por exemplo,
o formulário dele
só pede o e-mail da pessoa.
Aí a pessoa manda.
Aí você pega e fala assim,
ó, você me dá o e-book,
beleza, né?
Dois dias depois,
você manda um outro e-mail
para mim.
Nesse e-mail,
você vai ter três links
nesse e-mail.
E você vai...
E de acordo com o que eu clicar ali
para poder acessar
um outro material,
eu estou te respondendo.
Entendeu?
Então, imagina que
se eu clicar no link,
ah, significa que eu sou
um cara menos ansioso.
Mas você usou outra maneira
de me convencer.
Entendeu?
Entendeu ou não?
Por exemplo, assim, ó.
Olha, eu tenho um artigo
aqui no meu site
que ajuda você a identificar
se você está começando
a ter ansiedade.
Se eu cliquei lá,
você pode marcar.
assim, no Malte,
você pode criar uma campanha
para poder marcar
que o Luiz está
no início da sociedade.
Entendeu ou não?
No corpo desse e-mail,
você pode pôr assim,
se você acha
que você já está
num grau mais avançado,
eu também posso te ajudar.
E é um link isso daí.
Então, se o cara clicar ali,
você já marca
que ele está
num grau mais avançado.
Então, são maneiras
de você conseguir
a mesma coisa.
Entendeu ou não?
ou no formulário
que realmente
tem gente que não gosta mesmo,
dependendo do público, né?
Mas também tem esses truques aí, sabe?
De acordo com o que você manda,
você está também analisando o cara,
entendeu?
Se você clicar aqui,
se você clicar ali,
entendeu?
É, isso é legal.
É um truque, né?
É um outro truque, né?
Ao longo dos e-mails,
você colocar essas armadilhas aí,
esses checkpoints aí, né?
Então, se o Luiz clicou ali,
opa,
clicou nesse link aqui,
ó,
marca ele como tal coisa,
entendeu?
Na campanha lá,
você pode criar uma campanha
para fazer isso daí, entendeu?
Então, todo mundo
que baixou o ativo
que vai para um artigo
sobre início de ansiedade,
você pode criar um segmento
que quem baixou esse ativo,
uma campanha que só vai...
Voltou?
Oi?
Voltou?
Travou, pessoal?
Para mim, travou.
Para mim, está ok aqui.
Está bom, hein?
Então, diga assim,
você poderia criar um segmento
que vai baixar esse ativo.
A gente pode até depois
montar um desse, né?
Na aula.
De poder fazer isso daí, sabe?
Porque é uma outra maneira
que tem de você poder
analisar o contato
sem pedir informação para ele,
entendeu?
Você vai pegar
o que ele navega ali.
No meu caso, Rose,
por exemplo,
eu tenho um segmento ali
que eu tenho três artigos
no meu site que é
como atualizar o Maltic,
como limpar o cache do Maltic
e como arrumar
as crons do Maltic.
Geralmente,
quem acessa
um desses três artigos
ou quem acessar os três,
eu considero
que é um cara em apuros,
é um possível cliente.
Entendeu não?
Exato.
Porque ele foi
um artigo de arrumar.
Se ele quer arrumar,
é porque está com problema.
Entendeu não?
Agora, vamos supor assim,
eu tenho alguns artigos
que são totalmente, assim,
teóricos, vamos dizer assim.
Então,
dicas para montar
newsletter,
dicas, não sei o quê.
Esses que são dicas,
o cara que procura
uma dica,
ele está com alguma dúvida
ou então ele está
sem algum tipo
de inspiração.
Já é um outro público
para mim.
Então,
eu não estou nem
perguntando para ele
num formulário,
eu estou analisando ele
pelo que ele está fazendo ali
para poder colocar ele
num grupinho específico,
entendeu?
Entendi.
É legal.
Pessoal,
alguém tem mais alguma
pergunta aqui
na questão dos segmentos?
Posso continuar aqui?
Tem um último aqui,
que é um caso
que eu quero falar para vocês,
que é esse daqui.
Membro desse segmento.
No Maltic 4,
no 3 também acho
que você pode verificar
se a pessoa faz parte
de uma campanha.
Então,
eu posso segmentar
todo mundo
que está numa campanha
ou que não está na campanha,
nesse caso aqui.
Mas esse segmento aqui
é ok.
Mas esse segmento aqui,
que é o membro,
essa opção,
que é o membro
de um segmento,
aqui,
o que eu estou fazendo
aqui no Maltic?
Eu estou verificando
se o Luiz
faz parte
de um outro segmento.
Esse cara aqui,
num Maltic pequeno,
um Maltic tem pouco contato,
pouco segmento,
não tem problema.
Mas em Maltics maiores,
em Maltic que tem muito contato,
muito segmento,
esse cara aqui
é o responsável
por grandes travamentos.
Então,
eu conselho vocês
a tentar usar
o menos possível
esse cara aqui.
Ele não é ruim,
não é bugado.
É que a maneira
como ele funciona
num Maltic grande
pode gerar problema.
Ainda mais
se você não tiver
recurso.
Ah, Luiz,
eu rodo
o meu Maltic
lá no RDS,
que é um baita
de um banco.
Beleza.
Mas na grande
maioria dos Maltics
que não estão
rodando no RDS,
que é um baita
de um banco de dados,
esse cara aqui
vai dar problema.
Então,
eu falo assim,
olha gente,
se tem uma coisa
que você tem
que fugir
no Maltic
é usar
essa opção
de segmento aí.
porque ela vai,
porque o que acontece,
pessoal?
Antes de rodar
esse segmento,
o Maltic
vai rodar o outro.
Então,
imagina que você
vem aqui
e coloca aqui,
dois segmentos aqui.
O Maltic
vai,
para rodar
esse segmento aqui,
ele vai primeiro
rodar o conversões,
ele vai rodar
o e-book
integrações
da N2N
para daí
rodar esse segmento aqui.
O problema é
quanto tempo demora
para tudo isso daí?
Ou será que tem
memória o suficiente
para rodar tudo isso?
Eles individualmente,
beleza,
mas nesse caso aqui
eu estou rodando
três segmentos.
Eu estou rodando
outros dois
mais esse.
Então,
a chance de extrapolar
ali os recursos
da sua máquina
é muito grande.
Então,
não é proibido,
tá gente?
Mas eu não uso
nenhum segmento assim.
Se você fala,
Luiz,
você diz o quê?
Foge,
pula,
entendeu?
Evita usar o máximo,
tá gente?
Esses segmentos
dentro de outro segmento
que a gente chama,
porque isso aí
tende a ter um problema
de desempenho no Maltic,
até travamento mesmo
do Maltic.
Agora, Luiz,
meu banco é pequenininho,
beleza,
mas até no pequenininho,
se puder evitar,
melhor,
para poder
não ter problema.
Tá bom, gente?
Essa questão aqui?
Alguém tem alguma
pergunta em relação
a isso daí?
Então,
antes de finalizar aqui,
deixa eu só mostrar
para vocês mais um aqui,
cadê?
Que são os...
Aqui,
eu vou ter
é o bounce,
é o e-mail aqui,
e-mail,
e-mail rejeitado,
e-mail
removido,
eu vou ter o...
eu vou ter o...
aqui, ó,
então eu tenho...
Pessoal,
quem...
você,
ao longo do corpo
do seu e-mail lá,
você vai colocar lá
um campinho
para a pessoa
poder se desinscrever,
certo?
Ela pode cancelar
a inscrição dela
na sua lista de e-mail.
Por lei,
você é obrigado
a colocar isso daí.
E não é só
questão da lei, né,
porque apesar
da gente ser brasileiro,
né,
a gente ri muito
na cara da lei,
é uma questão técnica
que os provedores
também estão olhando.
Então,
nesse caso aqui,
né,
é...
é importante
ficar atento
e colocar sempre.
Quando a gente
chegar na parte de e-mail,
eu vou mostrar
como é que eu ponho
direitinho lá,
mas o que acontece?
O mount que deixa
é eu poder filtrar
esses contatos aí.
Então,
eu posso,
por exemplo,
aqui, ó,
é o inscrição
cancelada manualmente.
Então,
se tiver como não,
né,
a inscrição não
foi cancelada,
ou seja,
ele é um cara ativo
na minha base.
Se aqui for sim,
a pessoa pediu
pra sair da base.
O que acontece,
pessoal?
É...
Caso o contato
esteja marcado
como bounce
ou como subscribe,
né,
que é o nome
que a gente dá
pra isso daqui,
mesmo que ele
entrar nesse segmento,
mesmo que ele
entrar numa campanha,
mesmo que ele
vá com um podcast,
o mount que não
manda o e-mail
pra ele.
O problema
é que assim,
e se for um volume
grande, gente?
Você vai ter que
processar tudo isso daí
pra chegar na hora
lá ele não enviar?
O legal
é você já nem
processar esses caras
aqui, né?
A gente conversou já
sobre não apagar
eles da base,
deixa lá marcando
que ele é um bounce,
né,
pra nunca mais
mandar um e-mail
pra ele.
Mas assim,
ah, Luiz,
eu vou montar um segmento
pra mandar uma newsletter.
Qual que é a dica
que você dá?
É a pessoa,
olha,
já coloca
pra entrar nesse segmento
todo mundo que é ativo.
Então o Maltic tem
inscrição cancelada manualmente
são as pessoas
que solicitaram
o cancelamento.
E-mail rejeitado
são pessoas
que o seu SMTP
informou pro Maltic
que é um bounce.
Não,
então tudo aqui é não.
Então é um bounce,
é um e-mail rejeitado?
Não.
É um e-mail removido?
Ou seja,
eu manualmente
fui lá e removi
esse cara?
Não.
Esse cara
cancelou a inscrição?
Não.
Então ele vai entrar
na minha lista.
É um cara
que ele pode receber e-mail.
Se o e-mail é rejeitado
ou se ele
foi removido manualmente
ou se ele
cancelou a inscrição,
qualquer um desses três
aqui, pessoal,
o Maltic não vai mandar
o e-mail pra ele.
Então não tem por que
eu perder tempo
processamento
com o cara
que não vai receber e-mail.
Então eu recomendo
que vocês montem
uma listinha lá,
newsletter, por exemplo,
um segmento newsletter
e sempre coloque
esses três aqui,
usando o E ali.
Então assim,
não está cancelado,
não é bounce
e não pediu pra sair,
então eu posso
mandar e-mail
pra esse cara aqui.
Então assim,
é uma questão pessoal
do Maltic
que te dá a informação
e você conseguir
economizar aí
um pouquinho de memória,
um pouquinho de CPU
e até melhora a estatística.
Porque se você parar
pra pensar
que se 10%
da sua base
é bounce
e você tentar
mandar um e-mail
pra esses caras aí,
a sua estatística
vai estar errada
em 10%,
que entrou gente
ali que não era pra entrar.
Você já sabia
que não ia nem abrir
nem receber o e-mail,
então você colocou ali,
atrapalhou a conta.
Então é sempre
uma boa estratégia
você
não remover
do Maltic,
mas você remover
das suas segmentações
esses caras aí
que não podem
receber e-mail.
Beleza, pessoal?
Essa questão aqui
desses três parâmetros,
o e-mail rejeitado
que é o bounce
desse MTP,
o e-mail removido
que é quando você
manualmente
vai lá e marca
que não quer mais
falar com esse cara aí
e o inscrição
cancelada
que é quando
a pessoa
pede pra sair.
E por que
que não remove
de uma vez, Luiz?
Você diz apagar ela?
É, tipo,
é um bounce,
a pessoa
quis sair.
É porque depois
ela pode voltar
e aí eu vou ter
problema de novo
pra poder...
porque, vamos supor assim,
o bounce
me custa
eu mandar um e-mail
pra ela
e saber que ela não existe.
Então, eu já
perdi alguma coisa ali,
alguma reputação,
vamos dizer assim.
Agora, se eu apagar ela
e depois da manhã
o meu E-N2N,
o meu HubSpot
de algum lugar
injetar de novo
aquele contato
pneumático ali,
eu vou de novo
perder reputação
pra poder verificar
que ela não existe.
Então, eu já
prefiro saber
sempre
que aquele contato
não existe
do que eu ficar
de tempos em tempos
testando ali
e perdendo ponto,
vamos dizer assim, sabe?
O mesmo
pro cancelado, né?
Quando a pessoa
pede pra sair.
Esse é pior,
porque
esse aí
eu corro o risco
de no próximo e-mail
ela marcar lá
que eu sou spam.
E geralmente
quando a pessoa
pede pra sair
de um e-mail
e ela continua recebendo,
é a pior coisa
que você pode fazer.
Porque aquele botãozinho
spam ali
é muito pior
do que o montão
de bounce,
entendeu?
O bounce
não tem problema,
o problema
é a recorrência
do bounce.
Agora,
o spam
não pode acontecer.
Na Amazon,
por exemplo,
Rosi,
eles dão pra você
em torno de 8%
de taxa de bounce
e 1%
de taxa de spam.
Então, sim,
você pode ter
8% de bounce,
mas tiver
1% de spam,
corta sua conta.
então é bom
respeitar, né?
Oi?
Pode ser
uma digitação
errada da pessoa,
né?
No caso.
O hard bounce
é quando tem
algo errado mesmo.
Ela digitou
errado
ou uma pessoa
trabalhava
numa empresa
e ela não está
mais na empresa
e eu mandei o e-mail
e apagaram lá
o e-mail dela já.
Tudo isso é o hard bounce.
Você falou, né?
Isso acontece,
entendeu não?
E tem o soft bounce
que acontece mais ainda
que é caixa de e-mail cheio
ou então
ela está mudando o site
e alguém lá
copiou os DNS
e não copiou certo
e desconfigurou
o e-mail dela.
Então, assim,
é aquele cara
que talvez
ele recebia e-mail
e nessa semana
ele não recebeu,
entendeu não?
Então, assim,
é um soft bounce
que a gente diz.
Esse, Rosi, assim,
o limite dele é grande
porque acontece.
O problema
é que, assim,
o que os sistemas
analisam?
Eles informam você
do problema.
Então, imagina lá
o robozinho da Amazon,
o sisteminha da Amazon.
Ele falou assim,
ó,
mandar e-mail para a Rose.
Voltou
e me informa que voltou.
Amanhã,
eu mando e-mail para a Rose.
Ele me informa que voltou.
Depois da manhã,
eu mando e-mail para a Rose.
Ele informa que voltou.
Chega o maior que precisa,
Luiz,
você não está cuidando
do seu e-mail?
Essa é a avaliação
problemática
que ele pode fazer.
Entendeu não?
Eu sei que o Amazon
verifica isso,
o Send Grid
verifica isso
e o SparkPost
verifica isso.
A recorrência
de um mesmo bounce.
Isso aí
atrapalha você
com eles.
Eles podem falar assim,
eu não quero um cara
assim como cliente meu.
O Amazon
pode ter esse luxo
de falar isso
para a gente.
mas agora assim,
a taxa de spam
ela é no mundo
do e-mail
é quase um crime.
Entendeu não?
É o tipo de coisa
que tem que evitar
o máximo mesmo,
né?
Essa taxa de spam aí
que pode ser um problemão.
Então,
por isso que é bom.
Eu particularmente
gosto de colocar
esses segmentos
que são base
de campanha
que vai mandar e-mail,
base de podcast,
eu sempre verifico
esses três aqui.
Eu não quero
nenhum desses três
na minha base,
nesse meu segmento,
vamos dizer assim.
eles estão
no meu malte
porque eu quero
ter esse controle
sempre,
né?
E assim,
aqueles caras
que você sabe
que não pode mandar
para ele,
entendeu não?
Se eu apagar a Rosé,
amanhã ele volta
e eu mando e-mail
de novo para ele.
Aí vem a bucha
maior ainda,
entendeu não?
Então é sempre bom
ter esses contatos aí,
uma boa prática, né?
Mas muita sacanagem, né?
O cara vir de novo
na sua lista
e fazer a mesma coisa.
Ah, mas tem.
E tem, né?
Eu tenho alguns aqui
que ele entra,
baixa alguma coisa,
participa do webinar,
acabou o webinar
de cancelar a inscrição.
Aí no próximo webinar,
ele vê por rede social,
ele vê para algum outro lugar,
volta de novo,
aí depois ele cancela de novo.
Ele só quer aquilo ali
e ele fica sempre
entrando e saindo.
É do gosto da pessoa, né?
Tem gente que tem muito tempo
até para fazer isso.
de ficar entrando
e saindo da lista, né?
Pessoal,
alguém tem alguma pergunta aqui
dessa questão aqui do segmento?
Olha, olha, olha, olha, hein?
Está tranquilo,
para mim está tranquilo.
Tranquilo, Luiz.
Então, beleza.
Então, assim, pessoal,
essa parte do segmento
é isso daqui, né?
A gente fez a primeira aula
explicando uma visão geral,
eu expliquei a parte de texto,
que tem bastante coisa, né?
E também expliquei
esses outros aqui.
Eu recomendo que vocês
verifiquem aqui, né?
O que mais o Maltic oferece, né?
De opção, né?
Por exemplo, aqui, né?
O Maltic 4 tem aqui
o e-mail domain,
que é uma maneira que ele encontrou
de facilitar a pesquisa de e-mail,
que a gente viu que dá para fazer
com o like, né?
Com o como e com o contém.
Então, assim, acaba que esse cara aqui
está disponível no 4,
mas tem outras maneiras de fazer ele.
Outra coisa que eu gosto muito aqui,
é em relação ao UTM,
que no Maltic 4 também
ficou bem mais estável.
O Maltic 3 está bem estável,
porém, o Maltic 3,
ele só vai registrar o UTM
quando você envia um formulário.
No Maltic 4,
ele vai registrar o UTM
até quando a pessoa visitar uma página.
Então, você pode vir aqui
e filtrar todo mundo
que tem o UTM campanha lá,
um conteúdo específico.
O pessoal aí que mexe com o tráfego
vai gostar disso daí.
Então, tem diversas opções aqui,
além de campos,
além dos campos do Maltic,
que é legal vocês verificarem aqui
nessa parte de dispositivo,
para quem tem aplicativo, por exemplo,
tipo de dispositivo,
marca, modelo, sistema operacional,
tudo isso aqui são informações
que o Maltic salva para você.
Você não precisa fazer nada
para poder utilizar ele.
e tem as questões também aqui
de você poder verificar aqui
alguns outros itens.
Se a pessoa clicou no e-mail
numa data específica,
se ela clicou em algum link
de uma mensagem de texto, por exemplo,
quantas vezes ela visitou uma URL,
a data que ela leu um e-mail.
Então, assim, você tem algumas opções
também aqui que você pode utilizar.
Na parte de tracking avançado,
a gente vai utilizar muito mais
essa opção aqui de segmentação
de itens específicos, né?
A gente vai casar ali
algumas segmentações ali.
Mas eu recomendo que vocês
façam aí uma varredura
aqui nessa lista
e explorem, né?
Quem já tem o Maltic rodando,
já tem dados ali,
vocês vão ver que você vai conseguir
conhecer muito melhor
o seu contato
utilizando datas, números, né?
Contagens e sessões ali,
qual página que o fulano abriu.
Você vai conseguir ter uma visão melhor
do comportamento da sua base, né?
Isso aí pode ser a base
de campanhas, né?
Alguma pergunta aí, pessoal?
Eu vou subir as aulas hoje ainda, tá bom?
Eu vou minutá-las,
porque hoje deu certinho
que é a minha minutagem.
Aí fica mais fácil
para que vocês possam navegar lá
no conteúdo lá
para poder ver as aulas, beleza?
Pessoal, quem tiver dúvida,
pergunta no Telegram ali, né?
Eu estou vendo que você tem
muitas dúvidas de N2N,
até vou conversar com o pessoal
para a gente poder montar uma live
ao longo dessa semana
ou no final de semana,
para a gente poder conversar
sobre o N2N,
para não esperar chegar até lá, né?
Porque ele é mais para o meio do curso,
para poder tirar umas dúvidas
agora também.
E tem o curso, né?
O curso do ano passado
está disponível, né?
Então lá no site,
você vai lá em todos os cursos,
você vai ver o curso de N2N.
Tem 22 horas de material
de curso de N2N lá
que dá para tirar
a maior parte das dúvidas aí, tá bom?
Para quem quiser,
voltar lá e assistir.
Aquele curso não está velho,
ele funciona perfeitamente.
O N2N só mudou umas telinhas,
mas no geral não mudou nada
do funcionamento dele, né?
Então dá para usar,
está bem atualizado aquele conteúdo lá,
para que vocês possam utilizar aí
para funcionar no N2N.
Massa.
Deixa eu te fazer uma pergunta, Luiz.
Manda aí.
Eu vi que o instalador do N8N lá,
ele cria lá em containers, né?
Os serviços rodam separado,
a interface do Word,
da fila.
Isso.
O Mal...
Tem como fazer isso com o Maltic, não?
Tem sim.
O padrão do Maltic,
ele vai rodar num container só.
Então, aqui na Power Tico,
por exemplo,
o Maltic menor roda assim.
Dependendo do tamanho do Maltic,
que é a hora que ele precisa mesmo,
tem duas coisas que faz você
querer utilizar o Maltic assim.
Ou é tempo.
Ah, Luiz,
eu tenho 200 mil contatos,
eu quero mandar 200 mil e-mails
em 20 minutos.
É a hora que eu vou lá
e eu vou dividir em containers
o disparo de e-mail seu.
Ou você fala,
ah, Luiz,
eu quero que meus segmentos
rodem mais rápido,
que minhas campanhas
rodem mais rápido
e eu tenho 300 mil contatos.
É outra hora também
que eu vou criar outros containers
para processar as coisas em paralelo.
Entendeu?
Fora esses dois cenários,
não tem muito motivo, não.
O Maltic vai usar bem
os recursos da máquina, entendeu?
Mas assim,
é só quando você chega
num volume muito grande.
Por exemplo,
eu tenho um cliente
que tem milhões de requisições por mês.
Aí é legal você ter um montante,
monta fora da minha estrutura,
a gente monta na Amazon geralmente,
no Azure, né?
Você cria lá uma série de máquinas,
série de containers
para processar toda a informação aí.
Então, tem casos,
tem aplicações específicas, né?
O uso desse modelo.
Depois você tiver umas referências,
uns links de referência
para a gente dar uma olhadinha,
você manda para o Maltic aí.
Não, beleza.
Manda, a gente manda.
Porque assim,
tem muita aplicação, né?
O maior caso que tem
é quando você tem um tracking
muito ativo,
um muito registro de tracking.
Então,
eu tenho que escalar lá
o tracking
para poder ele processar.
Porque o problema
que acontece é o seguinte,
chega uma hora
que ele não aguenta
processar a informação.
Então,
você perde muito a requisição.
e aí cai no problema, né?
E se for uma abertura de e-mail?
Você vai perder muito
registro de abertura de e-mail.
O cara abriu o e-mail,
mas não registrou que abriu.
Porque o servidor
não estava conseguindo lidar
com o processamento.
E o outro caso
que eu te falei, né?
O tempo.
Ah, Luiz,
eu preciso mandar rápido.
Eu preciso
que o Maltic
rode
como uma bala.
tem um custo
que você vai ter que pagar
a máquina,
pagar banco.
Tem toda uma maneira
de rodar ali.
Mas o Maltic
é totalmente modular
nesse sentido, né?
Assim, ele não...
Ah, legal.
Na primeira aula,
na primeira aula,
eu não sei se foi na primeira,
na segunda,
eu expliquei isso daí.
Esses três modos
de você poder rodar o Maltic.
Ele tem três modos
de você rodar o Maltic.
Legal.
Vou dar uma olhadinha lá.
Tem...
O que está corrido aqui.
Mas dá para rodar assim, né?
Ele também roda...
O N2N já foi feito
dessa maneira, né?
Ele já foi feito...
Inclusive, assim,
você usar ele
não sendo desse jeito
é complicado
porque ele trava muito mesmo.
Ele trava demais, assim,
porque ele...
O meu trava toda hora aqui
e o Zock fica rodando lá.
Eu já transfiri
quase 300 mil
usuários de um
de um sistema para o outro aqui.
Mas você roda ele...
Você roda ele distribuído.
É distribuído.
O webhook
separado do Worker
e separado da interface.
Eu utilizei o seu instalador.
Isso,
que ali ele já vai...
Que é justamente
para poder aguentar o tranco.
Se um travar,
não atrapalha o outro, né?
Aquele esquema,
travar não tem problema.
O problema é ele travar tudo, né?
Parar tudo.
Para tudo.
Então, assim,
é...
E outra, né?
O N2N,
assim como o Malt,
você escala ele na horizontal, né?
Então,
não necessariamente
você precisa pôr máquina.
Você pode pôr instâncias dele
na mesma máquina
para ele processar melhor.
Entendeu?
Agora,
o N2N
num container,
a gente chama de monolítico, né?
Monólito, né?
Ele é pior do que o Malt.
O Malt no container
é errado normal.
Mas o N2N
num container
é complicado.
Massa.
Não,
beleza, cara.
Valeu pelas orientações aí.
Pessoal,
obrigado aí, viu?
Quem tiver dúvida,
então,
é só usar o grupo
do Telegram, lá,
para poder postar lá
as dúvidas.
Valeu.
Valeu, obrigado.
Olha aí.
