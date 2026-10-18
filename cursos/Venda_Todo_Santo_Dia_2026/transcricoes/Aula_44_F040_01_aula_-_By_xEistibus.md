# #F040 01. aula - By @xEistibus ❤️‍🔥

- **ID da Mensagem:** `44`
- **Duração Estimada:** `27.4 minutos`
- **Arquivo Original:** `01. aula - By @xEistibus ❤️‍🔥.mp4`

---

## 📝 Transcrição com Marcadores de Tempo

[00:00 - 00:02] TURMA!
[00:02 - 00:06] Essa aqui vai ser uma aula prática.
[00:06 - 00:11] Agora a gente vai botar a mão na amassa, criar um aplicativo para você.
[00:11 - 00:15] Conseguimos entender de uma vez por todas que é muito mais simples do que parece,
[00:15 - 00:22] muito mais parecido com criar sites do que com aquelas loucuras que você deve ter imaginado na tua cabeça de limas de código
[00:22 - 00:23] e não sei o que é mais.
[00:23 - 00:27] Então o que a gente vai criar hoje galera é um validador de números de telefone.
[00:27 - 00:31] simples mas já vai te permitir entender a lógica geral de como é criar um aplicativo, de como é
[00:31 - 00:38] criar uma solução rápida para ajudar no teu info produto, então vamos lá vamos criar o nosso
[00:38 - 00:48] validador de números de telefone, o primeiro passo galera vai ser criar uma conta gratuita não
[00:48 - 00:56] um bubble, porque bubble é a plataforma mais simples que existe mais completa, ela que geralmente
[00:56 - 01:02] eu recomendo para 99% dos casos, porque ela que entrega mais recursos como a simplicidade
[01:02 - 01:06] possível e que vai dar conta de grande maioria dos projetos que você estenta.
[01:06 - 01:12] Então a gente vai acessar a bubble.io, você vai em Get Started, ele vai te jogar numa tela
[01:12 - 01:16] de cadastro onde você vai preencher um e-mail que precisa ser real, tá galera?
[01:16 - 01:21] Porque se não for real, você não consegue validar e não consegue criar o teu aplicativo.
[01:21 - 01:25] Então Renato, meu Deus, eu já crito, tem meio fake que eu nem lembro mais.
[01:25 - 01:29] Terrera, terrera, terrera, terrera, uma senha, qualquer que eu nem vou precisar.
[01:29 - 01:30] Meu Deus, quantos caracteres foi?
[01:30 - 01:32] Sai na época para nos cadastrarmos.
[01:32 - 01:36] Ele vai fazer uma pesquisa aqui que você pode preencher qualquer coisa, só uma pesquisa, né?
[01:36 - 01:40] Então, o que você tá vendo fazendo, bumbam, eu tô vendo criar alguma coisa.
[01:40 - 01:44] Comfortava o suficiente com tecnologia, não muito.
[01:44 - 01:46] As expostas aqui não mudam nada, tá?
[01:46 - 01:50] que está fazendo explorando, planejando e executando, executando, já sei o que eu quero criar.
[01:50 - 01:52] Quem é que te indicou um amigo ou colega, né galera?
[01:52 - 01:55] Fuh, tá aqui, amigo e te indica.
[01:55 - 01:58] E ele já te pediu, ó, cheque a sua caixa por meio de confirmação.
[01:58 - 02:02] Aqui para dar continuidade, você precisa ir lá no email e clicar no link de validação.
[02:02 - 02:06] Então recebi o email do Bubble, clique aqui para confirmar o seu indireste email.
[02:06 - 02:09] Ele vai te jogar num obrigado por confirmar.
[02:09 - 02:12] Pode clicar em Start, Building, ou comece a criar.
[02:12 - 02:19] Ele vai te jogar aqui, pessoal, um assistente de IA. Se você quiser obter informações
[02:19 - 02:23] sobre um potencial de escopo do seu projeto, cara, não precisa de nada disso, só clique em
[02:23 - 02:29] start build, que começa a criar. Aquele tenta de vender um plano, não vai no start with basic
[02:29 - 02:33] features, que é o que o plano gratuito e tudo que a gente vai fazer aqui é um plano frio.
[02:33 - 02:37] Não precisa pagar, não precisa pagar mensalidade, absolutamente nada. E aí finalmente estamos
[02:37 - 02:43] aqui na nossa tela principal do bubble, pode fechar isso aqui, pode fechar isso aqui, pode
[02:43 - 02:47] dar um aqui, aqui e pronto, finalmente nós estamos na tela do bubble. Então, o que você tem aqui,
[02:47 - 02:55] galera? Você tem nessa parte principal o teu canvas, onde você vai montar como se fosse o teu site,
[02:55 - 03:00] não? Aqui você vai montar parte visual do teu aplicativo, aqui do lado esquerdo são os elementos,
[03:00 - 03:05] que você pode arrastar para a tela, e aqui é as direitas propriedades do elemento. Então, olha só,
[03:05 - 03:09] pegar um texto aqui, cliquei e arrastei para a tela.
[03:09 - 03:12] Opa, agora eu quero um botão na tela.
[03:12 - 03:15] Opa, legal, agora eu quero um mapa na tela.
[03:15 - 03:17] Opa, legal.
[03:17 - 03:22] Então é assim, galera, é assim que a gente consegue ir criando a parte visual do nosso
[03:22 - 03:27] aplicativo, arrastando elementos para lá e o que você vai ver aqui, ó, já é o que
[03:27 - 03:29] teu usuário vai ver em tempo real.
[03:29 - 03:34] Se você clicar aqui em Preview, que é previsualizar, ele já vai abrir numa nova amba, a visão
[03:34 - 03:39] o real que o teu usuário vai ter, então o testinho que a gente colocou aqui, o botão que a gente colocou aqui, o mapa,
[03:39 - 03:45] interativo, já que a gente colocou aqui inclusive, né? Isso você pegar essa URL aqui, esse link, mandar pro Teo,
[03:45 - 03:51] amigo, o teu conhecido, aí ele já vai conseguir acessar e ver exatamente a mesma coisa que você está vendo, então pessoal,
[03:51 - 04:03] criada a nossa conta gratuita, você fez todo o fluxo de onboarding, criou novo aplicativo, deixou tudo pronto para começarmos a criar.
[04:03 - 04:10] O segundo passo aqui é o seguinte, a gente vai criar a tela, ou seja, a parte visual,
[04:10 - 04:17] onde o usuário precisa encerir o número de telefone para validar.
[04:17 - 04:20] Então é isso, galera, o que a gente precisa ter nessa tela?
[04:20 - 04:25] A gente precisa ter um campo de texto, onde a pessoa vai encerir o número de WhatsApp,
[04:25 - 04:28] ali, no campo de formulário aqui, não é?
[04:28 - 04:32] E a gente precisa ter um botão, onde vai estar escrito verificar.
[04:32 - 04:35] Então vamos criar isso na prática galera.
[04:35 - 04:38] Vamos deletar esses três elementos aqui.
[04:38 - 04:44] Essa é uma forma de inserir elementos na tela que não é a melhor de todas, por conta
[04:44 - 04:46] de responsabilidade.
[04:46 - 04:53] A gente cria aplicativo sem pegar a tela que fica bom, mas também fica bom no celular.
[04:53 - 04:55] Então o que eu sugiro é sempre o seguinte.
[04:55 - 05:02] Vai aqui, clica na tela principal, vai em layout e troca esse layout de fixa para coluna.
[05:02 - 05:07] que vai ser exatamente com vocês estão acostumados em um elemento ou em criadores de sites.
[05:07 - 05:11] Tudo que você arrastar agora, você vai ver que ele vai começar a listar
[05:11 - 05:12] um em cima do outro, está vendo?
[05:12 - 05:15] É numa coluna, ou seja, os itens vão sendo empilhados,
[05:15 - 05:18] verticalmente, olha só que interessante.
[05:18 - 05:21] Então a primeira coisa que eu vou colocar aqui, galera, vai ser um grupo
[05:21 - 05:26] que é onde eu vou colocar o nosso cabeçalho, só para estilizar o nosso aplicativo aqui, tá?
[05:26 - 05:30] Vou procurar que embaixo o elemento grupo, o grupo, a rast para a tela,
[05:30 - 05:37] Aí esse grupo aqui, ele vai ser na cor preta, então vou pegar o estilo de fundo, aqui embaixo é o Background Style,
[05:37 - 05:42] vou alterar para a flat collar, que é uma cor lisa, e vou trocar ele para preto.
[05:43 - 05:51] Vou aqui em Layout, para alterar as propriedades dele, e vou alterar a largura, aqui está assim, a largura está se adaptando ao conteúdo,
[05:51 - 05:55] por isso que está os treitinhos, só desmarque essa cachimpla, ficou largos.
[05:55 - 05:58] Tá, enquanto de altura, você quer que tenha aqui?
[05:58 - 06:01] Ah, eu quero que tenha 150 pixels de altura.
[06:01 - 06:03] Ficou alto, show.
[06:03 - 06:09] Vou renomiar esse elemento aqui para cabeçalho, galera.
[06:09 - 06:11] Porque eu já sei que a gente está falando do cabeçalho.
[06:11 - 06:14] E quando eu olhar aqui do lado, eu já vi o documento com o nome cabeçalho.
[06:14 - 06:16] Fico muito mais fácil de identificar.
[06:16 - 06:19] E aí, dentro desse cabeçalho, eu vou inserir uma imagem.
[06:19 - 06:21] Que é o nosso logo tipo.
[06:21 - 06:23] Vou vir aqui, inserir uma imagem.
[06:23 - 06:28] Vou dar um upload, vou pegar uma imagem que eu já tenho do Vendor todo o Santo D.
[06:31 - 06:35] Vem, o distorcida mais vem, cliquem layout, aqui são os propriedades da imagem.
[06:35 - 06:38] Clique aqui, manter, fixa a proporção do elemento.
[06:38 - 06:41] Cliquei, pã, já se adapta ali a proporção correta da imagem.
[06:41 - 06:47] Pode ser um pouquinho menor essa imagem, pode ser uns 250 pixels aqui, o show.
[06:47 - 06:51] Vou centralizar essa imagem, vem para cá para o centro.
[06:51 - 06:56] Eu selecione no cabeçalho e clico aqui para centralizar o conteúdo dentro desse cabeçalho.
[06:56 - 07:02] Galera, vocês estão percebendo como é parecido com os criadores de site, isso aqui, como...
[07:02 - 07:06] Porque os padrões de colocação de elementos e de responsabilidades são iguais, né?
[07:06 - 07:10] São mais ou menos as mesmas coisas que a gente já está bem acostumada a ver no elemento.
[07:10 - 07:12] Então, vamos dar um preview para ver o que está ficando aqui.
[07:12 - 07:16] E já temos no nosso cabeçalho, é bonitão, hein, galera.
[07:16 - 07:18] Agora, a gente começa a inserir os elementos.
[07:18 - 07:27] Então vou arrastar um texto aqui para a tela, coloco um texto aqui, clico no texto e é dito aqui o que eu quero que apareça, eu quero que apareça assim, ó.
[07:27 - 07:48] Olá, Fulano, encera abaixo o número de WhatsApp da pessoa que está te fazendo uma oferta, para eu verificar se realmente é um vendedor no oso ou se é um bandido safado, meliante, golpista.
[07:48 - 07:58] Vou colocar esse layout aqui no centro, para ele ficar sempre centralizado, e vou colocar uma largura máxima de 400 pixels mais ou menos.
[07:58 - 08:08] E eu vou colocar, galera, uma margin de uns 30 pixels em cima. Você já conhece margins de pede, será a decriação de sites? Você quer até o site, você conhece.
[08:08 - 08:15] Mas em uma distância que a gente abre em relação ao elemento de cima, coloquei 30 pixels e vou dar um preview.
[08:17 - 08:20] Olá, Fulano, será baixo no meu idiota, sabe? Isso aí.
[08:20 - 08:24] Isso que a gente quer. Agora, galera, a gente vai inserir aqui, um campo de fórmula.
[08:24 - 08:29] Então você arrasta aqui os elementos. Você rola até a parte de input, input formes,
[08:29 - 08:32] fórmulas de fórmula, ou seja, cumpos de entrada de dados.
[08:33 - 08:37] E aí, você vai pegar o elemento input, vai arrastar para a tena.
[08:37 - 08:42] Você vai ver que ele vai parar embaixo no texto, vai em layout e centralize ele,
[08:42 - 08:46] coloca uma margem de 30 pixels para dar uma distância.
[08:46 - 08:52] E você vem no PlayCeRouter, o texto de espera,
[08:52 - 09:01] coloca aqui um formato de telefone, só para pessoa ver com clareza que precisa deitar um número de WhatsApp.
[09:01 - 09:03] Vamos dar um preview.
[09:03 - 09:10] e isso aí a pessoa já pode inserir o número que ela quer, 48, 9, 9, 9, 9, 9, 9, 9,
[09:10 - 09:14] aquela vai inserir o número, beleza, tá ficando banho, galera?
[09:14 - 09:18] aí embaixo aqui vai o nosso botão verificar, então você rola até achar o
[09:18 - 09:26] baton, coloque embaixo, leite, centraliza, margem de 30, ele já tá pegando a manhã
[09:26 - 09:35] e aí aqui nesse botão eu vou colocar o texto verificar pronto preview
[09:36 - 09:43] isso aí ó testinho em put botão o Renato não está verificando nada como assim
[09:43 - 09:48] galera em programação é assim ó as ferramentas fazem tudo que você pede para
[09:48 - 09:53] elas fazerem mas elas não fazem nada do que você não pede então a gente não pediu
[09:53 - 09:55] o botão faz nada, ele está só na tela, né?
[09:55 - 09:58] Com isso, pessoal, a gente montou a parte visual.
[09:58 - 10:01] Então, a gente acabou fazendo, que é um cabeçalho bonitão,
[10:01 - 10:03] com um logo tipo do Vendor todo o Santo D.
[10:03 - 10:06] A gente fez um texto explicativo,
[10:06 - 10:09] a gente colocou um campo de formulário, que era o input,
[10:09 - 10:12] e um botão verificar. Montamos a parte visual.
[10:12 - 10:15] Agora, vamos para o terceiro passo, galera,
[10:15 - 10:17] que é preparar o banco de dados.
[10:17 - 10:20] Opa! Fá aqui, o bicho começa a pegar,
[10:20 - 10:25] O que é a bancho de dados? Já fiz um bilhão de site na minha vida, nunca vi bancho de dados, bancho de dados, galera.
[10:25 - 10:29] O que diferencia em aplicações e aplicativos de sites.
[10:30 - 10:32] É quando o teu usuário consegue interagir com os dados.
[10:33 - 10:34] Então, olha só que interessante.
[10:34 - 10:40] Quando você vem aqui na aba Data ou Dados em inglês, é a terceira opção aqui embaixo.
[10:40 - 10:43] Se eu ver que ele vai abrir um bancho de dados.
[10:43 - 10:49] Se você já useu o planilha, você vai mais ou menos entender já que o funcionamento de um bancho de dados.
[10:49 - 10:56] Então, o que a gente quer? A gente quer criar alguns números validados no banco de dados para a gente poder consultar.
[10:56 - 11:01] Eu vou criar uma nova tabela aqui, chamada Números Validados.
[11:01 - 11:09] Pode dar literalmente o nome que você quiser, galera. Pode ser junto com o underline, com o traço, o letra maior. Não importa muito isso.
[11:09 - 11:12] Eu botei aqui Números Validados.
[11:12 - 11:16] Bota um Create para criar essa nova tabela no banco de dados.
[11:16 - 11:22] A esta tabela já nasce com alguns campos. Quem foi a pessoa que criou esse número?
[11:22 - 11:25] Qual foi a data que foi criada? A data que foi modificada?
[11:25 - 11:27] E slega o negócio que não importa, aqui não vamos lá.
[11:27 - 11:29] Mas agora vou criar alguns campos.
[11:29 - 11:34] Os campos, galera, como se fossem colunas de uma planilha, tá?
[11:34 - 11:38] Imagina que você tem uma tabela no Google, no Google Cheats, no Excel,
[11:38 - 11:41] chamada a número de validados, uma planilha.
[11:41 - 11:44] E aí você precisa de duas informações.
[11:44 - 11:47] o nome do vendedor e o telefone do vendedor, se concorda comigo?
[11:47 - 11:52] imagina essa tabela, imagina não né galera? vamos logo fazer esse teste aqui
[11:52 - 11:54] abrir uma planilha que eu tenho para teste tudo
[11:54 - 11:57] você concorda comigo que se você fosse colocar isso numa planilha
[11:57 - 12:00] você faria 2 colunas, nome do vendedor
[12:00 - 12:02] e número WhatsApp do vendedor
[12:02 - 12:05] aí aqui você vai colocar
[12:05 - 12:09] que é o João, que é o Ladeira, que é o Victor, que é o Rui
[12:09 - 12:14] E aqui o número desse é o xxx, esse é o yxx,
[12:14 - 12:17] certo? Assim que a gente faria numa planilha, que igual galera?
[12:17 - 12:22] Então, pra cada coluna é um campo de banco de dados que você vai criar.
[12:22 - 12:27] Você vai criar um novo campo aqui, que vai se chamar nome do vendedor.
[12:27 - 12:29] Qual é o tipo desse campo?
[12:29 - 12:34] O melhor. Qual é o tipo de dado que você espera recebendo esse campo?
[12:34 - 12:36] Galera, nome do vendedor é um texto, né?
[12:36 - 12:43] é um número não, uma data não, um arquivo não, imagina não, texto, só clique em texta aqui e create, já era
[12:44 - 12:51] agora a gente vai criar um novo campo que eu vou chamar de WhatsApp, óbvio galera, que WhatsApp é um número né
[12:52 - 12:57] e se você respondeu sim você reprovou também que eu te preguei uma peça né
[12:57 - 13:02] galera em programação, seja logo ou seja High Code, em portem bancos de dados né
[13:02 - 13:07] número é só o que você pretende algum dia somar multiplicar, fazer cá o
[13:07 - 13:14] clomatemático. Galera, telefone não é número, é um texto, CPF não é número, é um
[13:14 - 13:20] texto, por quê? Porque você concorda galera, que isso aqui ó vamos dizer que o
[13:20 - 13:26] teu CPF seja isso aqui ó, se você pegar, ópa, percebeu que aconteceu galera? O Google já
[13:26 - 13:31] entendeu isso aqui como um número e apagou o zero do começo, você viu que eu comecei
[13:31 - 13:33] e ele apagou o zero.
[13:33 - 13:36] Como isso é pagou zero, mas o IPF bicho.
[13:36 - 13:38] Isso aconteceu, fato engraçado, né?
[13:38 - 13:43] Erro CPF, primeiro dígito, auxílio emergencial, galera.
[13:43 - 13:47] Algum programador não prefeitou atenção nisso que eu estou te ensinando agora.
[13:47 - 13:51] E cometer um erro que virou notícia nacional no primeiro ano de pandemia.
[13:51 - 13:55] Sistema apaga o zero do CPF no cadastro e a gente fica contato a pedido.
[13:55 - 14:00] Todo mundo que tinha CPF começando com zero, não estava conseguindo pegar o auxílio emergencial.
[14:00 - 14:04] porque o programador colocou o número de CPF como número.
[14:04 - 14:07] Não é número, galera, é texto pelo Santo Amor de Deus.
[14:07 - 14:11] WhatsApp, no número é texto, até porque a gente vai usar parênteses,
[14:11 - 14:14] vai usar trássolos, vai usar espaço, então, enfim, desculpa, me distraiu,
[14:14 - 14:18] me distraiu com facilidade. WhatsApp é texto, create.
[14:18 - 14:24] E aí se você for em update, aqui em cima, você já pode ver na prática os teus dados.
[14:24 - 14:27] Não tem nenhum número validado aqui, né? Claro que não,
[14:27 - 14:30] A gente acabou de criar tabela, não tem nada ainda, não é?
[14:30 - 14:32] A gente pode criar isso manualmente.
[14:32 - 14:34] Aliás, criaremos isso manualmente.
[14:34 - 14:37] Então, a gente foi na preparação do banco de dados.
[14:37 - 14:41] Criamos uma tabela chamada Números Validados
[14:41 - 14:46] e criamos dois campos, o campo Nome do Vendedor, do tipo Text
[14:46 - 14:50] e o campo WhatsApp do tipo Text.
[14:50 - 14:56] E aí, para o próximo passo, vamos inserir manualmente no banco de dados,
[14:56 - 15:01] os números validados. Obvio, né galera? Que você pode fazer isso com inserção via
[15:01 - 15:04] a sistema? Você pode fazer como você quiser, gente? Vai ser imenualmente aqui só
[15:04 - 15:09] exemplificar, né? Então, eu vou vir aqui em New Entry, ou seja, o novo registro,
[15:09 - 15:13] novo item no banco de dados? Qual que é o nome do vendedor? Ladeira! Qual que é o WhatsApp
[15:13 - 15:20] dele? DDD-1, 9, 9, 9, 9, 9, traço, vamos ao trato, né? Formatação padrão de WhatsApp,
[15:20 - 15:23] 9,9,9, eu criei.
[15:25 - 15:26] Show. Vou criar mais um.
[15:27 - 15:32] O do Vitor, que é o meio a 1,9,9,9,9,9,2.
[15:34 - 15:40] E por fim, o do Rui, que é 9,9,9,9,9,3.
[15:42 - 15:44] Então, nós criamos três números validados
[15:44 - 15:46] do magnitude de Rui do Vitor e do Ladeira,
[15:46 - 15:48] cada um que se o número de telefone aqui.
[15:48 - 15:53] E com isso a gente já tem os números inseridos manualmente no nosso banco de dados.
[15:53 - 16:00] E agora para finalizar o nosso tutorial, galera, a gente vai criar a ação de verificação.
[16:00 - 16:01] Então, primeiro passo aqui, galera.
[16:01 - 16:09] É o seguinte, vamos criar o texto que vai aparecer quando a pessoa é válida,
[16:09 - 16:16] quando o número é válido, na realidade, quando o número é válido e outro quando o número é válido.
[16:18 - 16:26] Então vamos ali. E aí aqui embaixo do botão eu vou colocar um novo texto, layout centralizado,
[16:26 - 16:34] vou dar uns 30 pixels de imagem e vou escrever um testinho assim ó. Opa, esse número é
[16:34 - 16:44] válido, sim, pode comprar que é show de bola lá. Vou até colocar galera uma corzinha
[16:44 - 16:51] e eu vou colocar um verde aqui no texto, o que está azul, quase preto aqui, não vou colocar um verde,
[16:51 - 16:58] se não me revalho, deixa eu de bola, e aí eu vou pegar esse texto aqui, eu vou dar um Ctrl C,
[16:58 - 17:07] Ctrl V para duplicar ele, e eu vou fazer diferente aqui, o PAS, se não, o melhor não é válido, não,
[17:07 - 17:10] É gopista na seta.
[17:12 - 17:15] E, ao invés de verde, eu vou colocar vermelho aqui.
[17:17 - 17:22] Então, se deprevi, a gente tem agora dois testinhos na tela, um verde e um vermelho.
[17:22 - 17:26] Então, quando for verificar, for válido, eu quero que aparece esse cara.
[17:26 - 17:29] E, quando for em válido, eu quero que aparece esse cara.
[17:29 - 17:31] Então, vou pegar esse texto aqui.
[17:31 - 17:34] Primeiro, eu vou mudar o nome dele para texto válido,
[17:34 - 17:41] para lembrarmos que este é o texto de quando é válido, este é o texto inválido.
[17:41 - 17:46] E aí, pessoal, vou fazer o seguinte, eu vou ocultar os dois.
[17:46 - 17:49] Então, se selecionei o texto, vou enleir out.
[17:49 - 17:53] E até ver aqui, esse elemento está visível no carregamento da página.
[17:53 - 17:57] Desmarca.
[17:57 - 17:59] Desmarcamos os dois.
[17:59 - 18:05] e os dois elementos vão nascer invisíveis. Olha só cadê eles não estão mais aqui.
[18:05 - 18:10] É isso que a gente quer. A gente quer que eles só apareçam mediante a verificação.
[18:10 - 18:16] Então criamos o texto. Esconda os dois textos criados,
[18:16 - 18:21] elemento não visível no carregamento da página.
[18:21 - 18:26] E aí agora, no botão, você vai clicar em Edge Workflow,
[18:26 - 18:31] que é onde a gente vai criar uma ação lógica. Então vem aqui no botão, a aparência,
[18:31 - 18:36] Edge Workflow, tá vendo que o bubble já está tido numa dica aqui, não, adiciona uma ação lógica,
[18:36 - 18:40] porque todo botão é pra ser clicado, né, e quando clica é pra acontecer alguma coisa.
[18:40 - 18:47] Então vamos em Edge Workflow galera, que é onde ocorrem as ações lógicas, então que você vai ver aqui na parte de cima,
[18:47 - 18:52] são os gatilhos, ou seja aquilo que ocorreu o evento.
[18:52 - 18:57] e aqui embaixo são as ações que vão ser executadas,
[18:57 - 19:00] mediante aquele evento, mediante aquele gatilho.
[19:00 - 19:02] Então, botão verificar foi clicado.
[19:02 - 19:04] Tá, o que eu quero que ocorra?
[19:04 - 19:06] Ai, eu quero fazer o cadastro de um usuário,
[19:06 - 19:08] depois eu quero mandar um e-mail pra esse usuário,
[19:08 - 19:10] falando que a conta dele foi validada,
[19:10 - 19:12] aí quero processar um pagamento dele,
[19:12 - 19:15] aí eu quero mandar ele pra uma outra página atalda, check out,
[19:15 - 19:20] eu quero aqui, galera, você define todas as ações que você quer que ocorra.
[19:20 - 19:24] o apagato do seu aqui, porque isso foi só para exemplo, mas o que eu quero que ocorra aqui?
[19:24 - 19:32] Mediante essa verificação, eu quero que ele mostra o texto de acordo com o retorno da verificação.
[19:32 - 19:35] Então, para isso, eu vou aqui no próprio gatilho,
[19:35 - 19:41] está vendo onde tem ONLY, ON, isso é o que a gente chama de condicional, é uma condição.
[19:41 - 19:44] Então, por que ele ficou em verificar?
[19:44 - 19:49] Deixa eu verificar, deixa eu fazer uma condicional aqui, uma condição. Qual é a condição?
[19:49 - 19:56] Bumble, do a search for, ou seja, faça uma busca no banco de dados,
[19:56 - 19:59] tá, Renato, vou fazer uma busca no banco de dados. Qual a tabela?
[19:59 - 20:01] Na tabela, números validados.
[20:01 - 20:05] Bumble, busca na tabela números validados,
[20:05 - 20:07] aí, você vai clicar aqui para fazer um filtro.
[20:07 - 20:10] Por números validados, cujo WhatsApp,
[20:10 - 20:14] seja igual ao input,
[20:14 - 20:18] se lembra que a gente adicionou um input ao campo de formulario, né?
[20:18 - 20:25] Então procure todos os números validados, cujo WhatsApp seja igual ao valor daquele input.
[20:25 - 20:35] Ele vai comparar. Então se ele encontrar no banco de dados, algum número validado, cujo campo WhatsApp seja igual ao valor que os vários dito,
[20:35 - 20:37] ele vai retornar aqui.
[20:37 - 20:42] E logo depois dessa busca, você vê que está vermelho porque ele não validou, aqui eu só fiz a busca.
[20:42 - 20:47] que é a busca, né? Aí eu vou puxar aqui, ó. Se pega a quantidade de resultados que
[20:47 - 20:54] voltaram, ou seja, quantos números validados possuem esse número de WhatsApp? Cante, é o que busca essa
[20:54 - 21:05] quantidade. Se voltar, zero, que que é zero galera? Fiz uma busca e não retornou nenhum dado,
[21:05 - 21:12] Não voltou nada, entendeu? Ou seja, não encontrei nenhum número validado com esse WhatsApp.
[21:12 - 21:17] E aí, aqui que eu vou fazer uma ação de elemento show?
[21:17 - 21:21] Ou seja, eu quero exibir um elemento. Qual elemento eu quero exibir?
[21:21 - 21:26] O texto inválido. Então, eu cliqui em verificar.
[21:26 - 21:30] Ele fez uma busca por números validados com aquilo WhatsApp voltou zero.
[21:30 - 21:33] Ele não encontrou nenhum número validado com aquilo WhatsApp.
[21:33 - 21:36] ele vai mostrar o texto em válido, vamos ver isso na prática galera
[21:36 - 21:43] então se eu digitar, meia 9, 9, 9, 9, 9, 9, 9, 8 por exemplo
[21:43 - 21:45] porque a gente sabe que não cada sono no banco de idade
[21:45 - 21:49] e eu clicar em verificar, ou esse número não é válido, não é golpista na certa
[21:49 - 21:50] deu certo galera
[21:50 - 21:52] e se eu botar um número válido
[21:52 - 21:56] ou não aconteceu absolutamente nada, né por que?
[21:56 - 22:00] que o babu faz tudo que a gente perde nada do que a gente não pede né galera
[22:00 - 22:03] Agora, precisamos pegar esse gatilho aqui.
[22:03 - 22:06] Eu vou copiar ele e vou colar.
[22:06 - 22:09] Eu quero fazer uma copia dele.
[22:09 - 22:13] De novo, você vai fazer uma verificação, só que agora eu vou mudar a condicional.
[22:13 - 22:20] Se voltar aqui, um, ou seja, eu fui lá, fiz uma busca por números validados e voltou um.
[22:20 - 22:23] Ou seja, eu encontrei um número validado.
[22:23 - 22:26] Opa, eu não quero mais mostrar o texto em válido.
[22:26 - 22:28] Eu quero mostrar o texto válido.
[22:28 - 22:33] Então eu tenho 2 gatilhos possíveis que podem ocorrer mediante o clique de um botão.
[22:33 - 22:37] Vamos atualizar a página, cliquei nessa barrencima pra ele atualizar.
[22:37 - 22:45] Então, vamos pegar agora. 9, 9, 9, 9, 9, 9, 1, que a gente sabe que é válido, verificar o PC número é válido, galera.
[22:45 - 22:50] Só que a gente tem um problema aqui. Se eu botar um número em válido,
[22:50 - 22:55] Puts, mostrou esse, mas não ocultou esse. Por que que não ocultou?
[22:55 - 23:05] que não ocultou? Que gente não pediu para ler ocultar? Então galera basta a gente construir ação para isso. Se eu estou mostrando o texto em válido, eu quero ocultar elementos
[23:05 - 23:20] Raid, Raid ou ocultar em inglês, né? O texto, válido. Então mostra um inválido e oculta um inválido. E aqui eu oposto, se eu estou mostrando o válido, eu quero ocultar o inválido.
[23:20 - 23:28] Previu para ver como é que ficou? Agora é jogo galera, 9,9,9,9,9,9,8, número inválido né?
[23:28 - 23:40] Verificar, pega o pista, esforresse, opa esse é válido, esforresse, esse é válido, esforresse, esse é inválido, esse é válido, isso aí galera,
[23:40 - 23:44] é assim que se faz a criação de aplicativos em bubble.
[23:44 - 23:49] Então nós fizemos aqui galera o Edworkflow, criamos uma condicional no gatilho
[23:49 - 23:55] para verificar no banco de dados, por meio do 2.0.4, né, que era a busca.
[23:55 - 24:03] Se existe algum número validado com o valor informado pelo usuário.
[24:03 - 24:09] Se existe, mostra o texto válido.
[24:09 - 24:13] Se não existe, mostra em válido.
[24:13 - 24:16] E oculta o outro, foi isso que a gente fez na prática.
[24:16 - 24:22] E aí galera, óbvio que tem outras coisas que não faremos aqui, porque isso aqui é um tutorial breve, né?
[24:22 - 24:26] Por exemplo, se ele é legal mostrar o nome do vendedor, assim esse número do rui,
[24:26 - 24:29] mas esse número do ladoira, esse número do Victor.
[24:29 - 24:32] Não faremos aqui, mas com o conhecimento que eu passei aqui,
[24:32 - 24:33] esse já consegue.
[24:33 - 24:37] Segundo, a gente precisa colocar uma máscara no input
[24:37 - 24:44] para obrigar o usuário a digitar um WhatsApp no padrão correto,
[24:44 - 24:46] que é esse aqui.
[24:46 - 24:49] Não, precisa ter 9 dias, precisa bater exatamente, né?
[24:49 - 24:52] Porque hoje, essa pessoa quiser vir aqui e colocar um padrão
[24:52 - 24:56] completamente correto, ela consegue, porque a gente não colocou
[24:56 - 25:03] uma máscara no input. Mas espera que tenha conseguido aprender como foi mais fácil do que parece
[25:03 - 25:07] criar aplicativos com local audio, né? Tem que ter resumida forma mais simples possível
[25:07 - 25:13] aqui para vocês em uma sola aula. E duas dúvidas que eu sei construir nesse momento, a primeira
[25:13 - 25:21] delas. Enanto, como saber se consigo criar meu aplicativo, você já lacoufora sua ideia,
[25:21 - 25:28] local, de ouro se precisa ser high code, galera, galera, esse é literalmente meu trabalho,
[25:28 - 25:31] né, dezenas de pessoas todos os dias me mandam mensagem aqui, cara, quero criar mais
[25:31 - 25:35] homenas de choque, consigo fazer esse sim com que tecnologia e eu sou muito franco em dizer
[25:35 - 25:40] cara, isso aqui, por faz com o local de com a ferramenta tal vai ser mais indicada,
[25:40 - 25:44] ah não, isso aí com o local de não vai, vai ter que ser programador na linguagem tal, então
[25:44 - 25:48] consigo fazer esse filtro muito bem assim, então cara, vocês estão aqui no Venda todo
[25:48 - 25:52] de uma situação de dia, se tiverem essa dúvida, me mandem no email, no renato, rouba
[25:52 - 25:56] sem codar ponto com ponto BR, podem mandar em direct, mas direct é mais difícil
[25:56 - 26:00] do responder, né, nem é mais fácil, tá, me mandem lá e me digam, o renato, pô, já
[26:00 - 26:05] tenho um curso tal, eu tô pensando em criar uma aplicativa assim assado, cara, tipo, me manda
[26:05 - 26:09] em referência, esse possível, então mais ou menos no modelo desse aqui, com base nisso, galera,
[26:09 - 26:14] eu consigo mostrar se é possível criar com noco, se não é, vai precisar de programação
[26:14 - 26:18] que vai ser a melhor ferramenta, que vai ser a melhor tecnologia, eu vou te dar um meu parecer
[26:18 - 26:25] sincero aí sobre tecnologicamente como é que se tira essa tua ideia do papel, tá? E se
[26:25 - 26:33] vocês quiserem treinar alguém da equipe galera, eu vou deixar aqui o link do meu curso na descrição
[26:33 - 26:38] do vídeo, que é a comunidade sem codar, definitivamente não é o objetivo desse modo aqui, tá galera?
[26:38 - 26:43] O objetivo aqui foi realmente a pedido do pessoal do vento todo o dia aí desmistificar,
[26:43 - 26:46] que a gente vê que é muito constante,
[26:46 - 26:51] as pessoas que ele não fazia as coisas e não conseguindo encontrar o meio pra isso,
[26:51 - 26:56] o que trazer esse meio pra vocês, mas se quiser qualificar alguém de equipe de vocês,
[26:56 - 26:59] vocês props quererem aprender, vai estar o link do meu curso ali, então pode lá na boa,
[26:59 - 27:03] mas não vou nem ficar fazendo pítivendos aqui porque realmente foi o objetivo,
[27:03 - 27:08] o objetivo é ajudar vocês porque cada novo infossasse que nasce aí,
[27:08 - 27:11] para mim vira case, para a gente vira projeto de referência,
[27:11 - 27:16] experiência, então eu adoro ver esses negócios rebolindo aí. Grande abraço, espero que
[27:16 - 27:21] tenham conseguido aprender alguma coisa no nosso mini curso de InfoSense e qualquer dúvida
[27:21 - 27:24] me chamem se já tem o meu e-mail aí. Até mais galera.

---

## 📄 Texto Corrido Completo

TURMA! Essa aqui vai ser uma aula prática. Agora a gente vai botar a mão na amassa, criar um aplicativo para você. Conseguimos entender de uma vez por todas que é muito mais simples do que parece, muito mais parecido com criar sites do que com aquelas loucuras que você deve ter imaginado na tua cabeça de limas de código e não sei o que é mais. Então o que a gente vai criar hoje galera é um validador de números de telefone. simples mas já vai te permitir entender a lógica geral de como é criar um aplicativo, de como é criar uma solução rápida para ajudar no teu info produto, então vamos lá vamos criar o nosso validador de números de telefone, o primeiro passo galera vai ser criar uma conta gratuita não um bubble, porque bubble é a plataforma mais simples que existe mais completa, ela que geralmente eu recomendo para 99% dos casos, porque ela que entrega mais recursos como a simplicidade possível e que vai dar conta de grande maioria dos projetos que você estenta. Então a gente vai acessar a bubble.io, você vai em Get Started, ele vai te jogar numa tela de cadastro onde você vai preencher um e-mail que precisa ser real, tá galera? Porque se não for real, você não consegue validar e não consegue criar o teu aplicativo. Então Renato, meu Deus, eu já crito, tem meio fake que eu nem lembro mais. Terrera, terrera, terrera, terrera, uma senha, qualquer que eu nem vou precisar. Meu Deus, quantos caracteres foi? Sai na época para nos cadastrarmos. Ele vai fazer uma pesquisa aqui que você pode preencher qualquer coisa, só uma pesquisa, né? Então, o que você tá vendo fazendo, bumbam, eu tô vendo criar alguma coisa. Comfortava o suficiente com tecnologia, não muito. As expostas aqui não mudam nada, tá? que está fazendo explorando, planejando e executando, executando, já sei o que eu quero criar. Quem é que te indicou um amigo ou colega, né galera? Fuh, tá aqui, amigo e te indica. E ele já te pediu, ó, cheque a sua caixa por meio de confirmação. Aqui para dar continuidade, você precisa ir lá no email e clicar no link de validação. Então recebi o email do Bubble, clique aqui para confirmar o seu indireste email. Ele vai te jogar num obrigado por confirmar. Pode clicar em Start, Building, ou comece a criar. Ele vai te jogar aqui, pessoal, um assistente de IA. Se você quiser obter informações sobre um potencial de escopo do seu projeto, cara, não precisa de nada disso, só clique em start build, que começa a criar. Aquele tenta de vender um plano, não vai no start with basic features, que é o que o plano gratuito e tudo que a gente vai fazer aqui é um plano frio. Não precisa pagar, não precisa pagar mensalidade, absolutamente nada. E aí finalmente estamos aqui na nossa tela principal do bubble, pode fechar isso aqui, pode fechar isso aqui, pode dar um aqui, aqui e pronto, finalmente nós estamos na tela do bubble. Então, o que você tem aqui, galera? Você tem nessa parte principal o teu canvas, onde você vai montar como se fosse o teu site, não? Aqui você vai montar parte visual do teu aplicativo, aqui do lado esquerdo são os elementos, que você pode arrastar para a tela, e aqui é as direitas propriedades do elemento. Então, olha só, pegar um texto aqui, cliquei e arrastei para a tela. Opa, agora eu quero um botão na tela. Opa, legal, agora eu quero um mapa na tela. Opa, legal. Então é assim, galera, é assim que a gente consegue ir criando a parte visual do nosso aplicativo, arrastando elementos para lá e o que você vai ver aqui, ó, já é o que teu usuário vai ver em tempo real. Se você clicar aqui em Preview, que é previsualizar, ele já vai abrir numa nova amba, a visão o real que o teu usuário vai ter, então o testinho que a gente colocou aqui, o botão que a gente colocou aqui, o mapa, interativo, já que a gente colocou aqui inclusive, né? Isso você pegar essa URL aqui, esse link, mandar pro Teo, amigo, o teu conhecido, aí ele já vai conseguir acessar e ver exatamente a mesma coisa que você está vendo, então pessoal, criada a nossa conta gratuita, você fez todo o fluxo de onboarding, criou novo aplicativo, deixou tudo pronto para começarmos a criar. O segundo passo aqui é o seguinte, a gente vai criar a tela, ou seja, a parte visual, onde o usuário precisa encerir o número de telefone para validar. Então é isso, galera, o que a gente precisa ter nessa tela? A gente precisa ter um campo de texto, onde a pessoa vai encerir o número de WhatsApp, ali, no campo de formulário aqui, não é? E a gente precisa ter um botão, onde vai estar escrito verificar. Então vamos criar isso na prática galera. Vamos deletar esses três elementos aqui. Essa é uma forma de inserir elementos na tela que não é a melhor de todas, por conta de responsabilidade. A gente cria aplicativo sem pegar a tela que fica bom, mas também fica bom no celular. Então o que eu sugiro é sempre o seguinte. Vai aqui, clica na tela principal, vai em layout e troca esse layout de fixa para coluna. que vai ser exatamente com vocês estão acostumados em um elemento ou em criadores de sites. Tudo que você arrastar agora, você vai ver que ele vai começar a listar um em cima do outro, está vendo? É numa coluna, ou seja, os itens vão sendo empilhados, verticalmente, olha só que interessante. Então a primeira coisa que eu vou colocar aqui, galera, vai ser um grupo que é onde eu vou colocar o nosso cabeçalho, só para estilizar o nosso aplicativo aqui, tá? Vou procurar que embaixo o elemento grupo, o grupo, a rast para a tela, Aí esse grupo aqui, ele vai ser na cor preta, então vou pegar o estilo de fundo, aqui embaixo é o Background Style, vou alterar para a flat collar, que é uma cor lisa, e vou trocar ele para preto. Vou aqui em Layout, para alterar as propriedades dele, e vou alterar a largura, aqui está assim, a largura está se adaptando ao conteúdo, por isso que está os treitinhos, só desmarque essa cachimpla, ficou largos. Tá, enquanto de altura, você quer que tenha aqui? Ah, eu quero que tenha 150 pixels de altura. Ficou alto, show. Vou renomiar esse elemento aqui para cabeçalho, galera. Porque eu já sei que a gente está falando do cabeçalho. E quando eu olhar aqui do lado, eu já vi o documento com o nome cabeçalho. Fico muito mais fácil de identificar. E aí, dentro desse cabeçalho, eu vou inserir uma imagem. Que é o nosso logo tipo. Vou vir aqui, inserir uma imagem. Vou dar um upload, vou pegar uma imagem que eu já tenho do Vendor todo o Santo D. Vem, o distorcida mais vem, cliquem layout, aqui são os propriedades da imagem. Clique aqui, manter, fixa a proporção do elemento. Cliquei, pã, já se adapta ali a proporção correta da imagem. Pode ser um pouquinho menor essa imagem, pode ser uns 250 pixels aqui, o show. Vou centralizar essa imagem, vem para cá para o centro. Eu selecione no cabeçalho e clico aqui para centralizar o conteúdo dentro desse cabeçalho. Galera, vocês estão percebendo como é parecido com os criadores de site, isso aqui, como... Porque os padrões de colocação de elementos e de responsabilidades são iguais, né? São mais ou menos as mesmas coisas que a gente já está bem acostumada a ver no elemento. Então, vamos dar um preview para ver o que está ficando aqui. E já temos no nosso cabeçalho, é bonitão, hein, galera. Agora, a gente começa a inserir os elementos. Então vou arrastar um texto aqui para a tela, coloco um texto aqui, clico no texto e é dito aqui o que eu quero que apareça, eu quero que apareça assim, ó. Olá, Fulano, encera abaixo o número de WhatsApp da pessoa que está te fazendo uma oferta, para eu verificar se realmente é um vendedor no oso ou se é um bandido safado, meliante, golpista. Vou colocar esse layout aqui no centro, para ele ficar sempre centralizado, e vou colocar uma largura máxima de 400 pixels mais ou menos. E eu vou colocar, galera, uma margin de uns 30 pixels em cima. Você já conhece margins de pede, será a decriação de sites? Você quer até o site, você conhece. Mas em uma distância que a gente abre em relação ao elemento de cima, coloquei 30 pixels e vou dar um preview. Olá, Fulano, será baixo no meu idiota, sabe? Isso aí. Isso que a gente quer. Agora, galera, a gente vai inserir aqui, um campo de fórmula. Então você arrasta aqui os elementos. Você rola até a parte de input, input formes, fórmulas de fórmula, ou seja, cumpos de entrada de dados. E aí, você vai pegar o elemento input, vai arrastar para a tena. Você vai ver que ele vai parar embaixo no texto, vai em layout e centralize ele, coloca uma margem de 30 pixels para dar uma distância. E você vem no PlayCeRouter, o texto de espera, coloca aqui um formato de telefone, só para pessoa ver com clareza que precisa deitar um número de WhatsApp. Vamos dar um preview. e isso aí a pessoa já pode inserir o número que ela quer, 48, 9, 9, 9, 9, 9, 9, 9, aquela vai inserir o número, beleza, tá ficando banho, galera? aí embaixo aqui vai o nosso botão verificar, então você rola até achar o baton, coloque embaixo, leite, centraliza, margem de 30, ele já tá pegando a manhã e aí aqui nesse botão eu vou colocar o texto verificar pronto preview isso aí ó testinho em put botão o Renato não está verificando nada como assim galera em programação é assim ó as ferramentas fazem tudo que você pede para elas fazerem mas elas não fazem nada do que você não pede então a gente não pediu o botão faz nada, ele está só na tela, né? Com isso, pessoal, a gente montou a parte visual. Então, a gente acabou fazendo, que é um cabeçalho bonitão, com um logo tipo do Vendor todo o Santo D. A gente fez um texto explicativo, a gente colocou um campo de formulário, que era o input, e um botão verificar. Montamos a parte visual. Agora, vamos para o terceiro passo, galera, que é preparar o banco de dados. Opa! Fá aqui, o bicho começa a pegar, O que é a bancho de dados? Já fiz um bilhão de site na minha vida, nunca vi bancho de dados, bancho de dados, galera. O que diferencia em aplicações e aplicativos de sites. É quando o teu usuário consegue interagir com os dados. Então, olha só que interessante. Quando você vem aqui na aba Data ou Dados em inglês, é a terceira opção aqui embaixo. Se eu ver que ele vai abrir um bancho de dados. Se você já useu o planilha, você vai mais ou menos entender já que o funcionamento de um bancho de dados. Então, o que a gente quer? A gente quer criar alguns números validados no banco de dados para a gente poder consultar. Eu vou criar uma nova tabela aqui, chamada Números Validados. Pode dar literalmente o nome que você quiser, galera. Pode ser junto com o underline, com o traço, o letra maior. Não importa muito isso. Eu botei aqui Números Validados. Bota um Create para criar essa nova tabela no banco de dados. A esta tabela já nasce com alguns campos. Quem foi a pessoa que criou esse número? Qual foi a data que foi criada? A data que foi modificada? E slega o negócio que não importa, aqui não vamos lá. Mas agora vou criar alguns campos. Os campos, galera, como se fossem colunas de uma planilha, tá? Imagina que você tem uma tabela no Google, no Google Cheats, no Excel, chamada a número de validados, uma planilha. E aí você precisa de duas informações. o nome do vendedor e o telefone do vendedor, se concorda comigo? imagina essa tabela, imagina não né galera? vamos logo fazer esse teste aqui abrir uma planilha que eu tenho para teste tudo você concorda comigo que se você fosse colocar isso numa planilha você faria 2 colunas, nome do vendedor e número WhatsApp do vendedor aí aqui você vai colocar que é o João, que é o Ladeira, que é o Victor, que é o Rui E aqui o número desse é o xxx, esse é o yxx, certo? Assim que a gente faria numa planilha, que igual galera? Então, pra cada coluna é um campo de banco de dados que você vai criar. Você vai criar um novo campo aqui, que vai se chamar nome do vendedor. Qual é o tipo desse campo? O melhor. Qual é o tipo de dado que você espera recebendo esse campo? Galera, nome do vendedor é um texto, né? é um número não, uma data não, um arquivo não, imagina não, texto, só clique em texta aqui e create, já era agora a gente vai criar um novo campo que eu vou chamar de WhatsApp, óbvio galera, que WhatsApp é um número né e se você respondeu sim você reprovou também que eu te preguei uma peça né galera em programação, seja logo ou seja High Code, em portem bancos de dados né número é só o que você pretende algum dia somar multiplicar, fazer cá o clomatemático. Galera, telefone não é número, é um texto, CPF não é número, é um texto, por quê? Porque você concorda galera, que isso aqui ó vamos dizer que o teu CPF seja isso aqui ó, se você pegar, ópa, percebeu que aconteceu galera? O Google já entendeu isso aqui como um número e apagou o zero do começo, você viu que eu comecei e ele apagou o zero. Como isso é pagou zero, mas o IPF bicho. Isso aconteceu, fato engraçado, né? Erro CPF, primeiro dígito, auxílio emergencial, galera. Algum programador não prefeitou atenção nisso que eu estou te ensinando agora. E cometer um erro que virou notícia nacional no primeiro ano de pandemia. Sistema apaga o zero do CPF no cadastro e a gente fica contato a pedido. Todo mundo que tinha CPF começando com zero, não estava conseguindo pegar o auxílio emergencial. porque o programador colocou o número de CPF como número. Não é número, galera, é texto pelo Santo Amor de Deus. WhatsApp, no número é texto, até porque a gente vai usar parênteses, vai usar trássolos, vai usar espaço, então, enfim, desculpa, me distraiu, me distraiu com facilidade. WhatsApp é texto, create. E aí se você for em update, aqui em cima, você já pode ver na prática os teus dados. Não tem nenhum número validado aqui, né? Claro que não, A gente acabou de criar tabela, não tem nada ainda, não é? A gente pode criar isso manualmente. Aliás, criaremos isso manualmente. Então, a gente foi na preparação do banco de dados. Criamos uma tabela chamada Números Validados e criamos dois campos, o campo Nome do Vendedor, do tipo Text e o campo WhatsApp do tipo Text. E aí, para o próximo passo, vamos inserir manualmente no banco de dados, os números validados. Obvio, né galera? Que você pode fazer isso com inserção via a sistema? Você pode fazer como você quiser, gente? Vai ser imenualmente aqui só exemplificar, né? Então, eu vou vir aqui em New Entry, ou seja, o novo registro, novo item no banco de dados? Qual que é o nome do vendedor? Ladeira! Qual que é o WhatsApp dele? DDD-1, 9, 9, 9, 9, 9, traço, vamos ao trato, né? Formatação padrão de WhatsApp, 9,9,9, eu criei. Show. Vou criar mais um. O do Vitor, que é o meio a 1,9,9,9,9,9,2. E por fim, o do Rui, que é 9,9,9,9,9,3. Então, nós criamos três números validados do magnitude de Rui do Vitor e do Ladeira, cada um que se o número de telefone aqui. E com isso a gente já tem os números inseridos manualmente no nosso banco de dados. E agora para finalizar o nosso tutorial, galera, a gente vai criar a ação de verificação. Então, primeiro passo aqui, galera. É o seguinte, vamos criar o texto que vai aparecer quando a pessoa é válida, quando o número é válido, na realidade, quando o número é válido e outro quando o número é válido. Então vamos ali. E aí aqui embaixo do botão eu vou colocar um novo texto, layout centralizado, vou dar uns 30 pixels de imagem e vou escrever um testinho assim ó. Opa, esse número é válido, sim, pode comprar que é show de bola lá. Vou até colocar galera uma corzinha e eu vou colocar um verde aqui no texto, o que está azul, quase preto aqui, não vou colocar um verde, se não me revalho, deixa eu de bola, e aí eu vou pegar esse texto aqui, eu vou dar um Ctrl C, Ctrl V para duplicar ele, e eu vou fazer diferente aqui, o PAS, se não, o melhor não é válido, não, É gopista na seta. E, ao invés de verde, eu vou colocar vermelho aqui. Então, se deprevi, a gente tem agora dois testinhos na tela, um verde e um vermelho. Então, quando for verificar, for válido, eu quero que aparece esse cara. E, quando for em válido, eu quero que aparece esse cara. Então, vou pegar esse texto aqui. Primeiro, eu vou mudar o nome dele para texto válido, para lembrarmos que este é o texto de quando é válido, este é o texto inválido. E aí, pessoal, vou fazer o seguinte, eu vou ocultar os dois. Então, se selecionei o texto, vou enleir out. E até ver aqui, esse elemento está visível no carregamento da página. Desmarca. Desmarcamos os dois. e os dois elementos vão nascer invisíveis. Olha só cadê eles não estão mais aqui. É isso que a gente quer. A gente quer que eles só apareçam mediante a verificação. Então criamos o texto. Esconda os dois textos criados, elemento não visível no carregamento da página. E aí agora, no botão, você vai clicar em Edge Workflow, que é onde a gente vai criar uma ação lógica. Então vem aqui no botão, a aparência, Edge Workflow, tá vendo que o bubble já está tido numa dica aqui, não, adiciona uma ação lógica, porque todo botão é pra ser clicado, né, e quando clica é pra acontecer alguma coisa. Então vamos em Edge Workflow galera, que é onde ocorrem as ações lógicas, então que você vai ver aqui na parte de cima, são os gatilhos, ou seja aquilo que ocorreu o evento. e aqui embaixo são as ações que vão ser executadas, mediante aquele evento, mediante aquele gatilho. Então, botão verificar foi clicado. Tá, o que eu quero que ocorra? Ai, eu quero fazer o cadastro de um usuário, depois eu quero mandar um e-mail pra esse usuário, falando que a conta dele foi validada, aí quero processar um pagamento dele, aí eu quero mandar ele pra uma outra página atalda, check out, eu quero aqui, galera, você define todas as ações que você quer que ocorra. o apagato do seu aqui, porque isso foi só para exemplo, mas o que eu quero que ocorra aqui? Mediante essa verificação, eu quero que ele mostra o texto de acordo com o retorno da verificação. Então, para isso, eu vou aqui no próprio gatilho, está vendo onde tem ONLY, ON, isso é o que a gente chama de condicional, é uma condição. Então, por que ele ficou em verificar? Deixa eu verificar, deixa eu fazer uma condicional aqui, uma condição. Qual é a condição? Bumble, do a search for, ou seja, faça uma busca no banco de dados, tá, Renato, vou fazer uma busca no banco de dados. Qual a tabela? Na tabela, números validados. Bumble, busca na tabela números validados, aí, você vai clicar aqui para fazer um filtro. Por números validados, cujo WhatsApp, seja igual ao input, se lembra que a gente adicionou um input ao campo de formulario, né? Então procure todos os números validados, cujo WhatsApp seja igual ao valor daquele input. Ele vai comparar. Então se ele encontrar no banco de dados, algum número validado, cujo campo WhatsApp seja igual ao valor que os vários dito, ele vai retornar aqui. E logo depois dessa busca, você vê que está vermelho porque ele não validou, aqui eu só fiz a busca. que é a busca, né? Aí eu vou puxar aqui, ó. Se pega a quantidade de resultados que voltaram, ou seja, quantos números validados possuem esse número de WhatsApp? Cante, é o que busca essa quantidade. Se voltar, zero, que que é zero galera? Fiz uma busca e não retornou nenhum dado, Não voltou nada, entendeu? Ou seja, não encontrei nenhum número validado com esse WhatsApp. E aí, aqui que eu vou fazer uma ação de elemento show? Ou seja, eu quero exibir um elemento. Qual elemento eu quero exibir? O texto inválido. Então, eu cliqui em verificar. Ele fez uma busca por números validados com aquilo WhatsApp voltou zero. Ele não encontrou nenhum número validado com aquilo WhatsApp. ele vai mostrar o texto em válido, vamos ver isso na prática galera então se eu digitar, meia 9, 9, 9, 9, 9, 9, 9, 8 por exemplo porque a gente sabe que não cada sono no banco de idade e eu clicar em verificar, ou esse número não é válido, não é golpista na certa deu certo galera e se eu botar um número válido ou não aconteceu absolutamente nada, né por que? que o babu faz tudo que a gente perde nada do que a gente não pede né galera Agora, precisamos pegar esse gatilho aqui. Eu vou copiar ele e vou colar. Eu quero fazer uma copia dele. De novo, você vai fazer uma verificação, só que agora eu vou mudar a condicional. Se voltar aqui, um, ou seja, eu fui lá, fiz uma busca por números validados e voltou um. Ou seja, eu encontrei um número validado. Opa, eu não quero mais mostrar o texto em válido. Eu quero mostrar o texto válido. Então eu tenho 2 gatilhos possíveis que podem ocorrer mediante o clique de um botão. Vamos atualizar a página, cliquei nessa barrencima pra ele atualizar. Então, vamos pegar agora. 9, 9, 9, 9, 9, 9, 1, que a gente sabe que é válido, verificar o PC número é válido, galera. Só que a gente tem um problema aqui. Se eu botar um número em válido, Puts, mostrou esse, mas não ocultou esse. Por que que não ocultou? que não ocultou? Que gente não pediu para ler ocultar? Então galera basta a gente construir ação para isso. Se eu estou mostrando o texto em válido, eu quero ocultar elementos Raid, Raid ou ocultar em inglês, né? O texto, válido. Então mostra um inválido e oculta um inválido. E aqui eu oposto, se eu estou mostrando o válido, eu quero ocultar o inválido. Previu para ver como é que ficou? Agora é jogo galera, 9,9,9,9,9,9,8, número inválido né? Verificar, pega o pista, esforresse, opa esse é válido, esforresse, esse é válido, esforresse, esse é inválido, esse é válido, isso aí galera, é assim que se faz a criação de aplicativos em bubble. Então nós fizemos aqui galera o Edworkflow, criamos uma condicional no gatilho para verificar no banco de dados, por meio do 2.0.4, né, que era a busca. Se existe algum número validado com o valor informado pelo usuário. Se existe, mostra o texto válido. Se não existe, mostra em válido. E oculta o outro, foi isso que a gente fez na prática. E aí galera, óbvio que tem outras coisas que não faremos aqui, porque isso aqui é um tutorial breve, né? Por exemplo, se ele é legal mostrar o nome do vendedor, assim esse número do rui, mas esse número do ladoira, esse número do Victor. Não faremos aqui, mas com o conhecimento que eu passei aqui, esse já consegue. Segundo, a gente precisa colocar uma máscara no input para obrigar o usuário a digitar um WhatsApp no padrão correto, que é esse aqui. Não, precisa ter 9 dias, precisa bater exatamente, né? Porque hoje, essa pessoa quiser vir aqui e colocar um padrão completamente correto, ela consegue, porque a gente não colocou uma máscara no input. Mas espera que tenha conseguido aprender como foi mais fácil do que parece criar aplicativos com local audio, né? Tem que ter resumida forma mais simples possível aqui para vocês em uma sola aula. E duas dúvidas que eu sei construir nesse momento, a primeira delas. Enanto, como saber se consigo criar meu aplicativo, você já lacoufora sua ideia, local, de ouro se precisa ser high code, galera, galera, esse é literalmente meu trabalho, né, dezenas de pessoas todos os dias me mandam mensagem aqui, cara, quero criar mais homenas de choque, consigo fazer esse sim com que tecnologia e eu sou muito franco em dizer cara, isso aqui, por faz com o local de com a ferramenta tal vai ser mais indicada, ah não, isso aí com o local de não vai, vai ter que ser programador na linguagem tal, então consigo fazer esse filtro muito bem assim, então cara, vocês estão aqui no Venda todo de uma situação de dia, se tiverem essa dúvida, me mandem no email, no renato, rouba sem codar ponto com ponto BR, podem mandar em direct, mas direct é mais difícil do responder, né, nem é mais fácil, tá, me mandem lá e me digam, o renato, pô, já tenho um curso tal, eu tô pensando em criar uma aplicativa assim assado, cara, tipo, me manda em referência, esse possível, então mais ou menos no modelo desse aqui, com base nisso, galera, eu consigo mostrar se é possível criar com noco, se não é, vai precisar de programação que vai ser a melhor ferramenta, que vai ser a melhor tecnologia, eu vou te dar um meu parecer sincero aí sobre tecnologicamente como é que se tira essa tua ideia do papel, tá? E se vocês quiserem treinar alguém da equipe galera, eu vou deixar aqui o link do meu curso na descrição do vídeo, que é a comunidade sem codar, definitivamente não é o objetivo desse modo aqui, tá galera? O objetivo aqui foi realmente a pedido do pessoal do vento todo o dia aí desmistificar, que a gente vê que é muito constante, as pessoas que ele não fazia as coisas e não conseguindo encontrar o meio pra isso, o que trazer esse meio pra vocês, mas se quiser qualificar alguém de equipe de vocês, vocês props quererem aprender, vai estar o link do meu curso ali, então pode lá na boa, mas não vou nem ficar fazendo pítivendos aqui porque realmente foi o objetivo, o objetivo é ajudar vocês porque cada novo infossasse que nasce aí, para mim vira case, para a gente vira projeto de referência, experiência, então eu adoro ver esses negócios rebolindo aí. Grande abraço, espero que tenham conseguido aprender alguma coisa no nosso mini curso de InfoSense e qualquer dúvida me chamem se já tem o meu e-mail aí. Até mais galera.
