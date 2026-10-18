# #F134 01. aula - By @xEistibus ❤️‍🔥_2

- **ID da Mensagem:** `138`
- **Duração Estimada:** `27.3 minutos`
- **Arquivo Original:** `01. aula - By @xEistibus ❤️‍🔥_2.mp4`

---

## 📝 Transcrição com Marcadores de Tempo

[00:00 - 00:05] Turma, essa aqui vai ser uma aula prática, agora a gente vai botar a mão na amassa, criar
[00:05 - 00:10] um aplicativo para você, conseguindo entender uma vez por todas que é muito mais simples
[00:10 - 00:15] do que parece, muito mais parecido com criar sites do que com aquelas loucuras que você
[00:15 - 00:20] deve ter imaginado na tua cabeça de linhas de código, não sei o que mais. Então o que a gente
[00:20 - 00:24] vai criar hoje galera, é um validador de números de telefone, super simples mas já vai
[00:24 - 00:28] te permitir entender a lógica geral de como é criar um aplicativo, de como é criar
[00:28 - 00:35] uma solução rápida para ajudar no teu info produto. Então vamos lá, vamos criar o nosso
[00:35 - 00:44] validador de números de telefone. O primeiro passo, galera, vai ser criar uma conta gratuita
[00:44 - 00:53] não bubble, porque bubble é a plataforma mais simples que existe, mas completa, ela que
[00:53 - 00:58] geralmente eu recomendo para 99% dos casos, porque ela que entrega mais recursos com
[00:58 - 01:02] maior simplicidade possível e que vai dar conta de grande maior e dos projetos que
[01:02 - 01:07] vocês tentam. Então a gente vai acessar a bumba o ponto, ai eu você vai enget started,
[01:07 - 01:10] ele vai te jogar numa tela de cadastro onde você vai preencher um e-mail que
[01:10 - 01:15] precisa ser real, tá galera? Porque se não for real aqui você não consegue
[01:15 - 01:19] validar e não consegue criar o teu aplicativo. Então Renato meu Deus já crita,
[01:19 - 01:24] tem meio fake que eu nem lembro mais. Terrera, terrera, terrera, uma senha qualquer
[01:24 - 01:28] que eu nem vou precisar, meu Deus, como os caracteres foi, saem na época para nós cada
[01:28 - 01:32] estrangemos, e ele vai fazer uma pesquisa aqui que você pode preencher, qualquer coisa,
[01:32 - 01:37] só uma pesquisa né, então o que você tá vendo fazendo, bumbam, eu tô vendo criar alguma coisa,
[01:37 - 01:42] confortava se se sente com tecnologia não muito, as expostas aqui não mudam nada, tá,
[01:42 - 01:47] o que você tá fazendo, explorando, planejando, executando, executando, já sei o que eu quero criar,
[01:47 - 01:52] quem é que te indicou, um amigo ou colega né galera, tá aqui, amigo, te indicar, e ele já
[01:52 - 01:54] Acheque a sua caixa por um email de confirmação.
[01:54 - 01:58] Para dar continuidade, você precisa ir no email e clicar no link de validação.
[01:58 - 02:00] Então, recebi o email do bubble.
[02:00 - 02:02] Clique para confirmar o seu email.
[02:02 - 02:05] Ele vai te jogar no obrigado por confirmar.
[02:05 - 02:08] Pode clicar em Start Building ou comece a criar.
[02:08 - 02:13] Ele vai te jogar aqui, pessoal, num assistente de IA.
[02:13 - 02:17] Se você quiser obter informação sobre o potencial de escopo do seu projeto,
[02:17 - 02:22] Tudo o projeto, só clica em Start Build, que começa a criar.
[02:22 - 02:27] Aqui ele tenta vender um plano, não vai no Start with Basic Features, o que é o plano
[02:27 - 02:29] gratuito, tudo que a gente vai fazer no plano frio.
[02:29 - 02:32] Não precisa pagar mensalidade, absolutamente nada.
[02:32 - 02:41] Finalmente estamos aqui na nossa tela principal do Bubble, pode fechar isso aqui, e pronto,
[02:41 - 02:43] nós estamos na tela do Bubble.
[02:43 - 02:45] Então o que você tem aqui, galera?
[02:45 - 02:52] Você tem nessa parte principal o teu canvas onde você vai montar como se fosse o teu site,
[02:52 - 02:56] aqui você vai montar parte visual do teu aplicativo, aqui do lado esquerdo são os elementos,
[02:56 - 03:01] que você pode arrastar para a tela, e aqui é as direitas propriedades do elemento.
[03:01 - 03:05] Então olha só, posso pegar um texto aqui, cliquei e arrastei para a tela.
[03:05 - 03:12] Opa, agora eu quero um botão na tela, ó, para legal, agora eu quero um mapa na tela,
[03:12 - 03:20] Então é assim que a gente consegue ir criando a parte visual do nosso aplicativo, arrastando
[03:20 - 03:25] elementos para lá e o que você vai ver aqui, o que o usuário vai ver em tempo real.
[03:25 - 03:30] Se você clicar aqui em Preview, que é pré-visualizar, ele já vai abrir uma nova aba, a visão
[03:30 - 03:32] real que o usuário vai ter.
[03:32 - 03:37] Então o testinho que a gente colocou aqui, o botão que a gente colocou aqui, o mapa interativo,
[03:37 - 03:43] já que a gente colocou aqui inclusive, né? Isso você pegar essa URL aqui, esse link mandar para o Teo amigo,
[03:43 - 03:48] o Teo conhecido, ele já vai conseguir acessar e ver exatamente a mesma coisa que você está vendo, então pessoal,
[03:48 - 03:59] criada a nossa conta gratuita, você fez todo o fluxo de onboarding, criou o novo aplicativo, deixou tudo pronto para começar
[03:59 - 04:06] Vamos criar. O segundo passo é o seguinte, a gente vai criar a tela, ou seja, a parte visual,
[04:06 - 04:14] onde o usuário precisa encerir o número de telefone para validar. Então é isso, galera,
[04:14 - 04:20] o que a gente precisa ter nessa tela? A gente precisa ter um campo de texto, onde a pessoa vai
[04:20 - 04:26] encerir o número de WhatsApp ali, no campo de formulário aqui, não é? E a gente precisa ter um botão,
[04:26 - 04:30] onde vai ter escrito verificar, é isso que a gente precisa.
[04:30 - 04:34] Vamos criar isso na prática galera. Vamos deletar esses três elementos aqui.
[04:34 - 04:39] Essa é uma forma de inserir elementos na tela, que não é a melhor de todas,
[04:39 - 04:44] assim, por conta de responsabilidade. A gente cria aplicativo sem pegar
[04:44 - 04:48] galera, que fica um bom sinal na tela gigante, mas também ficou bom nos celular,
[04:48 - 04:51] assim. Então o que eu sugiro é sempre o seguinte.
[04:51 - 04:59] vai aqui clica na tela principal, vai em layout e troca esse layout aqui de fixa pra coluna, que aí vai ser
[04:59 - 05:05] exatamente com vocês estão acostumados no Elementor ou em criadores de sites, tudo que você arrastar agora,
[05:05 - 05:09] você vai ver que ele vai começar a listar, um em cima do outro, tá vendo?
[05:09 - 05:14] Não é uma coluna, ou seja, os itens vão sendo empilhados verticalmente, olha só que interessante.
[05:14 - 05:19] Então a primeira coisa que eu vou colocar aqui galera vai ser um grupo que é onde eu vou colocar o nosso
[05:19 - 05:24] cabeçalho só para estilizar o nosso aplicativo aqui tá vou procurar aqui embaixo o elemento grupo
[05:24 - 05:31] grupo a rosto para a tela aí esse grupo aqui ó ele vai ser na cor preta então vou pegar o estilo
[05:31 - 05:37] de fundo aqui embaixo o background style vou ter a pra flat collar que é uma cor lisa e vou
[05:37 - 05:43] trocar ele pra preto bom vou aqui em layout pra alterar as propriedades dele aí vou ter a
[05:43 - 05:52] Agora, a largura está se adaptando ao conteúdo, só desmarque essa cachimpla.
[05:52 - 05:59] Quanto de altura você quer que tenha aqui? Eu quero que tenha 150 pixels de altura.
[05:59 - 06:05] Vou renomear esse elemento para cabeçalho.
[06:05 - 06:09] Porque eu já sei que a gente está falando do cabeçalho e quando eu olhar aqui do lado, eu já
[06:09 - 06:13] vi o cão elemento com o nome cabeçalho, eu fico muito mais fácil de identificar.
[06:13 - 06:17] E aí dentro desse cabeçalho eu vou inserir uma imagem, que é o nosso logo tipo.
[06:17 - 06:20] Eu vou vir aqui em inserir uma imagem.
[06:20 - 06:25] Vou dar um upload, vou pegar uma imagem que eu já tenho do, venda a todo o Santo D,
[06:28 - 06:32] vei, o distor cida mais vei, clique em layout, aqui são os propriedades da imagem.
[06:32 - 06:43] clica aqui, manter fixa a proporção do elemento cliquei, já se adapto ali a proporção correta da imagem, pode ser um pouco menor essa imagem, pode ser uns 250 pixels aqui, o show,
[06:44 - 06:53] eu vou centralizar essa imagem, vem para cá para o centro, eu seleciono no cabeçalho e clico aqui para centralizar o conteúdo dentro desse cabeçalho.
[06:53 - 06:58] galera vocês estão percebendo como é parecido com os criadores de site isso aqui como
[06:58 - 07:03] porque os padrões de colocação de elementos e de responsabilidades são iguais né
[07:03 - 07:06] são mais ou menos as mesmas coisas que a gente já está bem acostumada a ver ali no
[07:06 - 07:10] elemento então vamos dar um preview pra ver como é que está ficando aqui e já temos
[07:10 - 07:15] um nosso cabeçalho bonitão em galera agora a gente começa a inserir os elementos então
[07:15 - 07:21] vou arrastar um texto aqui pra tela então coloco um testinho aqui clico no texto e
[07:21 - 07:26] aqui o que eu quero que apareça, eu quero que apareça assim, ó, Olá Fulano, em
[07:26 - 07:34] Cira abaixo o número de WhatsApp da pessoa que está te fazendo uma oferta
[07:34 - 07:41] para eu verificar se realmente é um vendedor no oço ou se é um bandido safado
[07:41 - 07:48] meliante golpista, vou colocar esse layout aqui no centro, para ele ficar sempre
[07:48 - 07:53] centralizando e vou colocar uma largura máxima de uns 400 pixels mais ou menos.
[07:53 - 07:59] E aí eu vou colocar, galera, uma margin de uns 30 pixels em cima.
[07:59 - 08:02] Você já conhece margens de pede, será a decreação de sites?
[08:02 - 08:04] Se você quer até o site, você conhece.
[08:04 - 08:08] A margin é uma distância que a gente abre em relação ao elemento de cima.
[08:08 - 08:11] Vou colocar aqui 30 pixels e vou dar um preview.
[08:11 - 08:16] Olá, Fulano, se ir abaixo, não me devia de outro sábio.
[08:16 - 08:20] Agora, vamos ser um campo de fórmula.
[08:20 - 08:22] Você arrasta os elementos.
[08:22 - 08:24] Você rola até a parte de input,
[08:24 - 08:26] os campos de fórmula,
[08:26 - 08:28] ou seja, a campos de entrada de dados.
[08:28 - 08:31] E você vai pegar o elemento input,
[08:31 - 08:33] vai arrastar para a tena.
[08:33 - 08:36] Você vai ver que ele vai parar embaixo no texto.
[08:36 - 08:38] Vai em layout e centralize.
[08:38 - 08:43] Coloque uma margem de 30 pixels para dar uma distância.
[08:43 - 08:48] E aí você vem aqui no PlayCroader, o que é PlayCroader? É o texto de espera, né?
[08:48 - 08:57] E coloca aqui um formato qualquer de telefone, só pra pessoa ver com clareza que ela precisa ditar um número de WhatsApp aqui.
[08:57 - 08:59] Vou dar um preview.
[08:59 - 09:04] Isso aí, aqui a pessoa já pode inserir o número que ela quer, ó.
[09:04 - 09:07] 48, 9, 9, 9, 9, 9, 9, 9, 9, 9.
[09:07 - 09:10] aqui ela vai ser o número, beleza? Tá ficando banho, galera?
[09:10 - 09:13] Aí embaixo aqui vai o nosso botão verificar.
[09:13 - 09:17] Então você rola até achar o botão, coloque embaixo,
[09:17 - 09:23] leite, centraliza, margem de 30, ele já tá pegando amanhã.
[09:23 - 09:29] E aí aqui nesse botão vou colocar o texto, verificar.
[09:30 - 09:32] Pronto, previu?
[09:33 - 09:36] Isso aí, ó, testinho, input, botão.
[09:36 - 09:42] o Renato não está verificando nada como assim galera em programação é assim
[09:42 - 09:48] as ferramentas fazem tudo o que você pede para elas fazerem mas elas não fazem nada do que você não pede
[09:48 - 09:52] então a gente compre de um botão fazer nada ele está só na tela né
[09:52 - 09:54] com isso pessoal a gente montou a parte visual
[09:54 - 10:00] então a gente acabou fazendo que é um cabeçalho bonitão com logo tipo do venda todo o tanto dia
[10:00 - 10:05] a gente fez um texto explicativo a gente colocou um campo de fórmula que era o input
[10:05 - 10:09] e um botão verificar, montamos a parte visual.
[10:09 - 10:11] Agora vamos para o terceiro passo, galera,
[10:11 - 10:13] que é preparar o banco de dados.
[10:13 - 10:16] Oh, fague o bicho, como é essa pegar?
[10:16 - 10:17] Que é a banco de dados, senado.
[10:17 - 10:19] Já fiz um bilhão de site na minha vida,
[10:19 - 10:21] nunca vi banco de dados, banco de dados, galera.
[10:21 - 10:26] O que diferencia a aplicações e aplicativos de sites.
[10:26 - 10:29] É quando o teu usuário consegue interagir com os dados.
[10:29 - 10:30] Então, olha só o que é interessante.
[10:30 - 10:35] Quando você vem aqui na aba Data ou Dados em inglês,
[10:35 - 10:39] é a terceira opção aqui embaixo, se você ver que ele vai abrir um banco de dados,
[10:39 - 10:45] se você já usa o planilhas, você vai mais ou menos entender já que o funcionamento de um banco de dados,
[10:45 - 10:53] então o que a gente quer é criar alguns números validados no banco de dados para a gente poder consultar?
[10:53 - 10:58] Eu vou criar uma nova taberna aqui, chamada números validados,
[10:58 - 11:03] pode dar literalmente o nome que você quiser galera pode ser junto com um underline
[11:03 - 11:08] com traço o letra maior não importa muito isso eu botei aqui números validados
[11:08 - 11:13] botão create para criar essa nova tabela no banco de dados
[11:13 - 11:18] aí essa tabela ela já nasce com alguns campos quem foi a pessoa que criou esse número
[11:18 - 11:23] cofé data que foi criada data que foi multiplicada e slugou negócio que não importa
[11:23 - 11:28] aqui não vamos usar, mas agora vou criar alguns campos, os campos galera como se fossem
[11:28 - 11:34] colunas de uma planilha, imagina que você tem uma tabela no Google, no Google Sheets,
[11:34 - 11:40] que é o chamado de números validados, uma planilha e aí você precisa de duas informações,
[11:40 - 11:45] o nome do vendedor e o telefone do vendedor, se concorda comigo, imagina essa tabela, imagina
[11:45 - 11:49] não, né galera, vamos logo fazer esse teste aqui, abrir uma planilha que eu tenho para
[11:49 - 11:58] você concorda comigo que se você fosse colocar isso numa planilha, você faria 2 colunas, nome do vendedor e número WhatsApp do vendedor.
[11:58 - 12:07] e o valor, aí você vai colocar o João, o Ladeira, o Victor, o Rui, e aí o número
[12:07 - 12:11] desse é o XXX, esse é o Y, certo?
[12:11 - 12:14] Assim que a gente faria numa planilha, que igual galera?
[12:14 - 12:19] Então para cada coluna é um campo de banco de dados que você vai criar.
[12:19 - 12:24] Você vai criar um novo campo aqui, que vai se chamar nome do vendedor.
[12:24 - 12:27] Qual é o tipo desse campo, o melhor?
[12:27 - 12:31] Qual é o tipo de dado que você espera receber nesse campo?
[12:31 - 12:37] Galera, o nome do vendedor é um texto, não é um número, não é uma data, não é um arquivo, não, imagina, não é um texto.
[12:37 - 12:41] Só clique em texte aqui e create, já era.
[12:41 - 12:45] Agora a gente vai criar um novo campo, que eu vou chamar de WhatsApp.
[12:45 - 12:48] Obvio, galera, que WhatsApp é um número, né?
[12:48 - 12:53] E se você respondeu sim, você reprovou também, que eu te preguei uma peça, né?
[12:53 - 12:57] Galera, em programação, seja louco, seja raikov.
[12:57 - 13:01] de um banco de dados, né? Número é só o que você pretende
[13:01 - 13:05] algum dia somar, multiplicar, fazer cá o clomatemático.
[13:05 - 13:08] E a galera telefone não é número, é um texto,
[13:08 - 13:12] CPF não é número, é um texto, porque?
[13:12 - 13:15] Porque você concorda galera, que isso aqui ó,
[13:15 - 13:18] vamos dizer que o teu CPF seja isso aqui ó.
[13:18 - 13:22] Se você pegar, ópa, percebeu que aconteceu galera?
[13:22 - 13:25] O Google já entendeu isso aqui como um número
[13:25 - 13:28] e apagou o zero do começo, você viu que eu comecei com zero?
[13:28 - 13:29] E apagou o zero?
[13:29 - 13:32] Como isso é pagou zero, mas isso é perfebixo!
[13:32 - 13:35] Isso aconteceu, fato engraçado, né?
[13:35 - 13:40] Erro CPF, primeiro dígito ao Silho Emergencial, galera.
[13:40 - 13:44] Algum programador não prefistou atenção nisso que eu estou te ensinando agora.
[13:44 - 13:48] E cometer um erro que virou notícia nacional no primeiro ano de pandemia.
[13:48 - 13:51] Sistema apagou zero do CPF no cadastro, a gente fica muito apadido.
[13:51 - 13:54] Todo mundo que tinha CPF começando com zero,
[13:54 - 14:01] Não estava conseguindo pegar o auxílio emergencial, porque o programador colocou o número de CPF como número.
[14:01 - 14:03] Não é número, galera, é texto, pelo Santo, ao amor de Deus.
[14:03 - 14:09] WhatsApp, no número é texto, até porque a gente vai usar parênteses, vai usar trássios, vai usar espaço.
[14:09 - 14:15] Então, enfim, desculpa, me distraí, eu me distrai com facilidade. WhatsApp é texto, create.
[14:15 - 14:20] E aí, se você for em update, aqui em cima, você já pode ver na prática os seus dados.
[14:20 - 14:26] Não tem nenhum número validado aqui, claro que não, a gente acabou de criar tabela, não tem nada ainda,
[14:26 - 14:33] a gente pode criar isso manualmente, aliás, criaremos isso manualmente, então a gente foi na preparação do banco de dados,
[14:33 - 14:42] criamos uma tabela chamada números validados, e criamos dois campos, o campo nome do vendedor, do tipo text,
[14:42 - 14:45] e o campo WhatsApp do tipo text.
[14:45 - 14:53] E aí, para o próximo passo, vamos inserir manualmente no banco de dados, os números validados.
[14:53 - 14:55] Obvio, né, galera?
[14:55 - 14:59] Que você pode fazer isso com inserção via sistema? Você pode fazer como você quiser, gente?
[14:59 - 15:03] Vai ser manualmente aqui só exemplificar, né? Então, eu vou vim aqui em New Entry,
[15:03 - 15:07] ou seja, novo registro, novo item no banco de dados. Qualquer nome do vendedor.
[15:07 - 15:10] o do Vitor, qual é o WhatsApp dele?
[15:10 - 15:17] DDD-19999, traço, vamos ao traço, né, formatação padrão de WhatsApp, 9191.
[15:18 - 15:19] Criu aí.
[15:21 - 15:28] Show. Vou criar mais um, o do Vitor, que é o meio a 19999992.
[15:30 - 15:37] E por fim, o do Rui, que é 9999993.
[15:37 - 15:42] Então, nós criamos três números validados do magnitude de ruído vítore do ladoer,
[15:42 - 15:47] cada um que se o número de telefone é aqui, e com isso, a gente já tem os números
[15:47 - 15:49] inseridos manualmente no nosso magnitude.
[15:49 - 15:56] E agora, para finalizar o nosso tutorial, a gente vai criar a ação de verificação.
[15:56 - 16:03] Então, primeiro passo aqui, galera, é o seguinte, vamos criar o texto que vai aparecer
[16:03 - 16:12] quando a pessoa é válida, quando o número é válido, quando o número é válido e outro quando o número é válido.
[16:15 - 16:16] Então, vamos ali.
[16:16 - 16:19] E aí, aqui embaixo do botão, eu vou colocar um novo texto,
[16:21 - 16:26] layout centralizado, vou dar uns 30 pixels de imagem, e vou escrever um testinho assim, ó.
[16:27 - 16:32] Opa, esse número é válido.
[16:33 - 16:40] e assim pode comprar que é show de bola lá. Vou até colocar galera uma corzinha
[16:40 - 16:47] verde aqui no texto, o tazul, quase preto aqui não. Vou colocar um verdinho assim,
[16:47 - 16:53] se não me revalho do show de bola. E aí eu vou pegar esse texto aqui, eu vou dar um
[16:53 - 16:57] para você controlar o ver para duplicar ele.
[16:57 - 16:59] E eu vou fazer diferente aqui.
[16:59 - 17:03] O Pai, se não, o número não é válido não.
[17:03 - 17:05] É golpista na seta.
[17:07 - 17:11] E, ao invés de verde, eu vou colocar vermelho aqui.
[17:11 - 17:13] Bom, cho.
[17:13 - 17:18] Então, se depreviu, a gente tem agora dois testinhos na tela, um verde e um vermelho.
[17:18 - 17:22] Então, quando for verificar, e for válido, eu quero que apareça esse cara.
[17:22 - 17:24] quando for inválido, eu quero que aparecesse.
[17:24 - 17:26] Então, vou pegar esse texto aqui.
[17:26 - 17:29] Primeiro, vou mudar o nome dele para texto válido,
[17:29 - 17:32] só para a gente lembrar lá na frente, que esse é o texto.
[17:32 - 17:34] De quando é válido, esse aqui,
[17:34 - 17:37] texto inválido.
[17:37 - 17:40] E aí, pessoal, vou fazer o seguinte aqui.
[17:40 - 17:42] Eu vou ocultar os dois.
[17:42 - 17:44] Então, se selecionei o texto, vou enleir out.
[17:44 - 17:49] E aí, ta vendo aqui, esse elemento está visível no carregamento da página.
[17:49 - 17:50] Desmarcar.
[17:50 - 17:58] Desmarque. Desmarcamos os dois. Agora os dois elementos vão nascer invisíveis.
[17:58 - 18:02] Olha só a cadeia, eles não estão mais aqui. É isso que a gente quer.
[18:02 - 18:06] A gente quer que eles só apareçam mediante a verificação.
[18:06 - 18:12] Então criamos o texto. Esconda os dois textos criados,
[18:12 - 18:17] elemento não visível no carregamento da página.
[18:17 - 18:24] E aí agora no botão você vai clicar em Edge Workflow, que é onde a gente vai criar uma ação lógica.
[18:24 - 18:32] Então vem aqui no botão, a aparência, Edge Workflow, tá vendo que o bâmbol já tá te dar uma dica aqui né, adiciona uma ação lógica
[18:32 - 18:36] porque todo botão é pra ser clicado né, e quando clica é pra acontecer alguma coisa.
[18:36 - 18:41] Então vamos em Edge Workflow galera, que é onde ocorrem as ações lógicas.
[18:41 - 18:48] Então, o que você vai ver aqui na parte de cima são os gatilhos, ou seja, aquilo que ocorreu o evento.
[18:48 - 18:56] E aqui embaixo são as ações que vão ser executadas mediante aquele evento, mediante aquele gatilho.
[18:56 - 18:58] Então, botão verificar foi clicado.
[18:58 - 19:00] O que eu quero que ocorra?
[19:00 - 19:02] Ah, eu quero fazer o cadastro de um usuário.
[19:02 - 19:08] Depois eu quero mandar um e-mail para esse usuário falando que a conta dele foi validada e quero processar um pagamento dele.
[19:08 - 19:16] e eu quero mandar ele para uma outra página de arte, eu quero, aqui galera, você define todas as ações que você quer que o corra.
[19:16 - 19:20] Vou apagar tudo isso aqui, porque isso foi só para exemplo, mas o que eu quero que o corra aqui?
[19:20 - 19:28] Mediante essa verificação, eu quero que ele mostra o texto de acordo com o retorno da verificação.
[19:28 - 19:37] Então para isso eu vou aqui no próprio gatilho, tá vendo onde tem ONLY when, isso é o que a gente chama de condicional, é uma condição.
[19:37 - 19:41] Então, pouco clico em verificar, cliquei.
[19:41 - 19:45] Deixa o verificar, deixa eu fazer uma condicional aqui, uma condição.
[19:45 - 19:46] Qual é a condição?
[19:46 - 19:53] Bumble, do a search for, ou seja, faça uma busca no banco de dados.
[19:53 - 19:55] Tá, Renato, vou fazer uma busca no banco de dados.
[19:55 - 19:56] Qual a tabela?
[19:56 - 19:59] Na tabela, números validados.
[19:59 - 20:01] Bumble, busca na tabela, números validados.
[20:01 - 20:03] Aí, você vai clicar aqui para fazer um filtro.
[20:03 - 20:11] Por números validados, cujo WhatsApp seja igual ao input,
[20:11 - 20:15] se lembra que a gente adicionou um input ao campo de formular.
[20:15 - 20:21] Então procure todos os números validados, cujo WhatsApp seja igual ao valor daquele input.
[20:21 - 20:23] Ele vai comparar.
[20:23 - 20:31] Então se ele encontrar no banco de dados, algum número validado cujo campo WhatsApp seja igual ao valor que os vários dito,
[20:31 - 20:39] ele vai retornar aqui, ok, e logo depois dessa busca você vê que está vermelho porque ele não validou aqui eu só fiz a busca né
[20:39 - 20:49] eu vou puxar aqui, se pega a quantidade de resultados que voltaram, ou seja quantos números validados possuem esse número de WhatsApp
[20:49 - 21:01] count é o que busca essa quantidade, se voltar zero, o que que é zero galera, fiz uma busca e não retornou nenhum dado
[21:01 - 21:03] Não voltou nada, entendeu?
[21:03 - 21:08] Ou seja, não encontrei nenhum número variedado com esse WhatsApp.
[21:09 - 21:11] E aí, aqui que eu vou fazer?
[21:11 - 21:14] Uma ação de elemento show.
[21:14 - 21:16] Ou seja, eu quero exibir um elemento.
[21:16 - 21:18] Qual elemento eu quero exibir?
[21:18 - 21:20] O texto inválido.
[21:21 - 21:22] Então, eu cliqui em verificar.
[21:22 - 21:26] Ele fez uma busca por números validados com aquilo WhatsApp voltou zero.
[21:26 - 21:29] Ele não encontrou nenhum número validado com aquilo WhatsApp.
[21:29 - 21:34] o texto inválido. Vamos ver isso na prática galera. Então se eu digitar,
[21:34 - 21:40] meia 9, 9, 9, 9, 9, 9, 9, 8 por exemplo, porque a gente sabe que não cada
[21:40 - 21:44] sonoma com idade e eu clicar em verificar, ou esse número não é válido, não é
[21:44 - 21:49] golpista na certa. Deu certo galera. E se eu botar um número válido?
[21:49 - 21:54] Não aconteceu absolutamente nada né, porque o babu faz tudo que a gente
[21:54 - 21:58] perde nada do que a gente não pede né galera? Agora a gente precisa pegar
[21:58 - 22:03] E, como é essa? Esse gatilho, eu vou copiar ele e vou colar.
[22:03 - 22:06] Eu quero fazer uma copia dele.
[22:06 - 22:10] De novo, você vai fazer uma verificação, só que agora eu vou mudar a condicional.
[22:10 - 22:13] Se voltar aqui, 1...
[22:13 - 22:17] Ou seja, eu fui lá, fiz uma busca por números validados e voltou 1.
[22:17 - 22:19] Ou seja, eu encontrei um número validado.
[22:19 - 22:23] Opa, aí eu não quero mais mostrar o texto em válido.
[22:23 - 22:25] Eu quero mostrar o texto válido.
[22:25 - 22:29] Então eu tenho dois gatilhos possíveis que podem ocorrer mediante o clique de um botão.
[22:30 - 22:31] Vamos atualizar a página?
[22:31 - 22:33] Clicem nessa barra em cima para ele atualizar?
[22:34 - 22:42] Então vamos pegar agora, 991, 991, que a gente sabe que é válido, verificar o PC número é válido, galera.
[22:42 - 22:44] Só que a gente tem um problema aqui.
[22:44 - 22:46] Se eu botar um número inválido,
[22:47 - 22:49] putz, mostrou esse.
[22:50 - 22:52] Mas não ocultou esse... Por que que não ocultou?
[22:52 - 22:54] Por que a gente não pediu para ele ocultar?
[22:54 - 22:56] Então galera basta a gente construir ação para isso.
[22:56 - 23:01] Se eu estou mostrando o texto em válido, eu quero ocultar elementos
[23:01 - 23:05] Raid, Raid ou Cultar em inglês, né?
[23:05 - 23:07] O texto valido.
[23:07 - 23:10] Então mostra-me em válido e oculta-me em válido.
[23:10 - 23:16] E aqui eu oposto, se eu estou mostrando o válido, eu quero ocultar o inválido.
[23:16 - 23:19] Previu, para ver como é que ficou.
[23:19 - 23:25] Agora é jogo galera, 9,9,9,9,9,9,8, número inválido, né?
[23:25 - 23:41] Verificar, pega o pista, esforça, opa, esse é válido, esforça, esse é válido, esforça, esse é inválido, esse é válido, isso aí galera, todo certo, é assim que se faz a criação de aplicativos em bubble.
[23:41 - 23:48] Então, nós fizemos aqui, galera, o Edworkflow, criamos uma condicional no gatilho para verificar no banco de dados,
[23:48 - 23:51] por meio do Duo Certi-Fore, né, que era a busca.
[23:52 - 23:59] Se existe algum número validado com o valor informado pelo usuário.
[24:00 - 24:06] Se existe, mostra o texto válido.
[24:06 - 24:10] Se não existe, mostra em baldo.
[24:10 - 24:12] E oculta o outro, foi isso que a gente fez na prática.
[24:12 - 24:17] E aí galera, óbvio que tem outras coisas que não faremos aqui,
[24:17 - 24:19] porque isso aqui é um tutorial breve, né?
[24:19 - 24:22] Por exemplo, seria legal mostrar o nome do vendedor.
[24:22 - 24:26] Assim, esse número ruim, esse número do ladoiro, esse número do vitor.
[24:26 - 24:30] Não faremos aqui, mas com o conhecimento que eu passei aqui, isso já consegue.
[24:30 - 24:33] Segundo, a gente precisa colocar uma máscara no input
[24:33 - 24:43] para obrigar o usuário a digitar um WhatsApp no padrão correto, que é esse aqui. Não,
[24:43 - 24:47] precisa ter 9 dias, precisa bater exatamente, né? Porque hoje essa pessoa que você
[24:47 - 24:53] vinha aqui e colocar um padrão completamente correto ela consegue, porque a gente não
[24:53 - 24:58] colocou uma máscara no input, mas espero que tenha um conseguido aprender como foi mais
[24:58 - 25:04] E o que parece criar aplicativos com local, tem que ter resumida forma mais simples possível
[25:04 - 25:06] para vocês em uma sola aula.
[25:06 - 25:11] E duas dúvidas que eu sei que vão surgir nesse momento, a primeira delas.
[25:11 - 25:19] E como saber se consigo criar meu aplicativo, você já la qual for a sua ideia, com local,
[25:19 - 25:22] de ouro se precisa ser high code, galera.
[25:22 - 25:27] E ser literalmente meu trabalho, dezenos de pessoas todos os dias me mandam mensagem aqui.
[25:27 - 25:31] Eu quero criar mais ou menos de isso aqui, consigo fazer esse 5 com que tecnologia
[25:31 - 25:35] Eu sou muito franco em dizer, cara isso aqui, por faz com o local de com a ferramenta tal
[25:35 - 25:37] Esse é a mais indicada
[25:37 - 25:41] Ah não, isso aí com o local de não vai, vai ter que ser programador na linguagem tal
[25:41 - 25:43] Então consigo fazer esse filtro muito bem assim
[25:43 - 25:46] Então cara, vocês estão aqui no Vendor todo o Santo dia
[25:46 - 25:50] Se tiver essa dúvida, me mandem no email no renato roba-se encodar.com.br
[25:50 - 25:53] Pode me mandar em direct, mas direct é mais difícil de responder, né?
[25:53 - 25:54] Nem mais fácil, tá?
[25:54 - 25:59] me mandem lá e me digam, Renato, pô, já tenho um curso tal, eu tô pensando em criar
[25:59 - 26:04] um aplicativo assim assado, cara, tipo me manda referência, esse possível. Então, mais
[26:04 - 26:08] ou menos do modelo desse aqui, com base nisso galera, eu consigo mostrar se é possível
[26:08 - 26:11] criar com noco, se não é, vai precisar de programação tradicional e qual vai ser a melhor
[26:11 - 26:16] ferramenta, com vai ser a melhor tecnologia, vou te dar um meu parecer sincero aí, sobre
[26:16 - 26:21] tecnologicamente como é que se tira essa tua ideia do papel, tá?
[26:21 - 26:29] E se vocês quiserem treinar alguém da equipe galera, eu vou deixar aqui o link do meu curso
[26:29 - 26:34] na descrição do vídeo, que é a comunidade sem codar, definitivamente não é o objetivo
[26:34 - 26:35] desse modo aqui, tá galera?
[26:35 - 26:40] O objetivo aqui foi realmente a pedir do pessoal do evento todo o santo dia e desmistificar
[26:40 - 26:45] se os tecnologias que a gente vê que é muito constante, as pessoas que ele não fazia as coisas
[26:45 - 26:51] e não conseguindo encontrar um meio para isso, o que trazer esse meio para vocês. Mas se
[26:51 - 26:54] quiser qualificar o equipe de vocês, ou vocês próprios quererem aprender, vai estar
[26:54 - 26:58] o link do meu curso ali. Então pode lá na boa, mas não vou nem ficar fazendo pitivênders
[26:58 - 27:04] aqui porque realmente foi o objetivo, objetivo é ajudar vocês porque cada novo infossasse
[27:04 - 27:09] que nasce aí, para mim vira case, para a gente vira projeto de referência. Então eu adoro
[27:09 - 27:14] ver esses negócios, se é bom linda. Grande abraços, espero que tenham conseguido aprender
[27:14 - 27:19] alguma coisa no nosso mini curso de Infostas e qualquer dúvida me chamem se já tem o meu
[27:19 - 27:20] enel aí até mais galera.

---

## 📄 Texto Corrido Completo

Turma, essa aqui vai ser uma aula prática, agora a gente vai botar a mão na amassa, criar um aplicativo para você, conseguindo entender uma vez por todas que é muito mais simples do que parece, muito mais parecido com criar sites do que com aquelas loucuras que você deve ter imaginado na tua cabeça de linhas de código, não sei o que mais. Então o que a gente vai criar hoje galera, é um validador de números de telefone, super simples mas já vai te permitir entender a lógica geral de como é criar um aplicativo, de como é criar uma solução rápida para ajudar no teu info produto. Então vamos lá, vamos criar o nosso validador de números de telefone. O primeiro passo, galera, vai ser criar uma conta gratuita não bubble, porque bubble é a plataforma mais simples que existe, mas completa, ela que geralmente eu recomendo para 99% dos casos, porque ela que entrega mais recursos com maior simplicidade possível e que vai dar conta de grande maior e dos projetos que vocês tentam. Então a gente vai acessar a bumba o ponto, ai eu você vai enget started, ele vai te jogar numa tela de cadastro onde você vai preencher um e-mail que precisa ser real, tá galera? Porque se não for real aqui você não consegue validar e não consegue criar o teu aplicativo. Então Renato meu Deus já crita, tem meio fake que eu nem lembro mais. Terrera, terrera, terrera, uma senha qualquer que eu nem vou precisar, meu Deus, como os caracteres foi, saem na época para nós cada estrangemos, e ele vai fazer uma pesquisa aqui que você pode preencher, qualquer coisa, só uma pesquisa né, então o que você tá vendo fazendo, bumbam, eu tô vendo criar alguma coisa, confortava se se sente com tecnologia não muito, as expostas aqui não mudam nada, tá, o que você tá fazendo, explorando, planejando, executando, executando, já sei o que eu quero criar, quem é que te indicou, um amigo ou colega né galera, tá aqui, amigo, te indicar, e ele já Acheque a sua caixa por um email de confirmação. Para dar continuidade, você precisa ir no email e clicar no link de validação. Então, recebi o email do bubble. Clique para confirmar o seu email. Ele vai te jogar no obrigado por confirmar. Pode clicar em Start Building ou comece a criar. Ele vai te jogar aqui, pessoal, num assistente de IA. Se você quiser obter informação sobre o potencial de escopo do seu projeto, Tudo o projeto, só clica em Start Build, que começa a criar. Aqui ele tenta vender um plano, não vai no Start with Basic Features, o que é o plano gratuito, tudo que a gente vai fazer no plano frio. Não precisa pagar mensalidade, absolutamente nada. Finalmente estamos aqui na nossa tela principal do Bubble, pode fechar isso aqui, e pronto, nós estamos na tela do Bubble. Então o que você tem aqui, galera? Você tem nessa parte principal o teu canvas onde você vai montar como se fosse o teu site, aqui você vai montar parte visual do teu aplicativo, aqui do lado esquerdo são os elementos, que você pode arrastar para a tela, e aqui é as direitas propriedades do elemento. Então olha só, posso pegar um texto aqui, cliquei e arrastei para a tela. Opa, agora eu quero um botão na tela, ó, para legal, agora eu quero um mapa na tela, Então é assim que a gente consegue ir criando a parte visual do nosso aplicativo, arrastando elementos para lá e o que você vai ver aqui, o que o usuário vai ver em tempo real. Se você clicar aqui em Preview, que é pré-visualizar, ele já vai abrir uma nova aba, a visão real que o usuário vai ter. Então o testinho que a gente colocou aqui, o botão que a gente colocou aqui, o mapa interativo, já que a gente colocou aqui inclusive, né? Isso você pegar essa URL aqui, esse link mandar para o Teo amigo, o Teo conhecido, ele já vai conseguir acessar e ver exatamente a mesma coisa que você está vendo, então pessoal, criada a nossa conta gratuita, você fez todo o fluxo de onboarding, criou o novo aplicativo, deixou tudo pronto para começar Vamos criar. O segundo passo é o seguinte, a gente vai criar a tela, ou seja, a parte visual, onde o usuário precisa encerir o número de telefone para validar. Então é isso, galera, o que a gente precisa ter nessa tela? A gente precisa ter um campo de texto, onde a pessoa vai encerir o número de WhatsApp ali, no campo de formulário aqui, não é? E a gente precisa ter um botão, onde vai ter escrito verificar, é isso que a gente precisa. Vamos criar isso na prática galera. Vamos deletar esses três elementos aqui. Essa é uma forma de inserir elementos na tela, que não é a melhor de todas, assim, por conta de responsabilidade. A gente cria aplicativo sem pegar galera, que fica um bom sinal na tela gigante, mas também ficou bom nos celular, assim. Então o que eu sugiro é sempre o seguinte. vai aqui clica na tela principal, vai em layout e troca esse layout aqui de fixa pra coluna, que aí vai ser exatamente com vocês estão acostumados no Elementor ou em criadores de sites, tudo que você arrastar agora, você vai ver que ele vai começar a listar, um em cima do outro, tá vendo? Não é uma coluna, ou seja, os itens vão sendo empilhados verticalmente, olha só que interessante. Então a primeira coisa que eu vou colocar aqui galera vai ser um grupo que é onde eu vou colocar o nosso cabeçalho só para estilizar o nosso aplicativo aqui tá vou procurar aqui embaixo o elemento grupo grupo a rosto para a tela aí esse grupo aqui ó ele vai ser na cor preta então vou pegar o estilo de fundo aqui embaixo o background style vou ter a pra flat collar que é uma cor lisa e vou trocar ele pra preto bom vou aqui em layout pra alterar as propriedades dele aí vou ter a Agora, a largura está se adaptando ao conteúdo, só desmarque essa cachimpla. Quanto de altura você quer que tenha aqui? Eu quero que tenha 150 pixels de altura. Vou renomear esse elemento para cabeçalho. Porque eu já sei que a gente está falando do cabeçalho e quando eu olhar aqui do lado, eu já vi o cão elemento com o nome cabeçalho, eu fico muito mais fácil de identificar. E aí dentro desse cabeçalho eu vou inserir uma imagem, que é o nosso logo tipo. Eu vou vir aqui em inserir uma imagem. Vou dar um upload, vou pegar uma imagem que eu já tenho do, venda a todo o Santo D, vei, o distor cida mais vei, clique em layout, aqui são os propriedades da imagem. clica aqui, manter fixa a proporção do elemento cliquei, já se adapto ali a proporção correta da imagem, pode ser um pouco menor essa imagem, pode ser uns 250 pixels aqui, o show, eu vou centralizar essa imagem, vem para cá para o centro, eu seleciono no cabeçalho e clico aqui para centralizar o conteúdo dentro desse cabeçalho. galera vocês estão percebendo como é parecido com os criadores de site isso aqui como porque os padrões de colocação de elementos e de responsabilidades são iguais né são mais ou menos as mesmas coisas que a gente já está bem acostumada a ver ali no elemento então vamos dar um preview pra ver como é que está ficando aqui e já temos um nosso cabeçalho bonitão em galera agora a gente começa a inserir os elementos então vou arrastar um texto aqui pra tela então coloco um testinho aqui clico no texto e aqui o que eu quero que apareça, eu quero que apareça assim, ó, Olá Fulano, em Cira abaixo o número de WhatsApp da pessoa que está te fazendo uma oferta para eu verificar se realmente é um vendedor no oço ou se é um bandido safado meliante golpista, vou colocar esse layout aqui no centro, para ele ficar sempre centralizando e vou colocar uma largura máxima de uns 400 pixels mais ou menos. E aí eu vou colocar, galera, uma margin de uns 30 pixels em cima. Você já conhece margens de pede, será a decreação de sites? Se você quer até o site, você conhece. A margin é uma distância que a gente abre em relação ao elemento de cima. Vou colocar aqui 30 pixels e vou dar um preview. Olá, Fulano, se ir abaixo, não me devia de outro sábio. Agora, vamos ser um campo de fórmula. Você arrasta os elementos. Você rola até a parte de input, os campos de fórmula, ou seja, a campos de entrada de dados. E você vai pegar o elemento input, vai arrastar para a tena. Você vai ver que ele vai parar embaixo no texto. Vai em layout e centralize. Coloque uma margem de 30 pixels para dar uma distância. E aí você vem aqui no PlayCroader, o que é PlayCroader? É o texto de espera, né? E coloca aqui um formato qualquer de telefone, só pra pessoa ver com clareza que ela precisa ditar um número de WhatsApp aqui. Vou dar um preview. Isso aí, aqui a pessoa já pode inserir o número que ela quer, ó. 48, 9, 9, 9, 9, 9, 9, 9, 9, 9. aqui ela vai ser o número, beleza? Tá ficando banho, galera? Aí embaixo aqui vai o nosso botão verificar. Então você rola até achar o botão, coloque embaixo, leite, centraliza, margem de 30, ele já tá pegando amanhã. E aí aqui nesse botão vou colocar o texto, verificar. Pronto, previu? Isso aí, ó, testinho, input, botão. o Renato não está verificando nada como assim galera em programação é assim as ferramentas fazem tudo o que você pede para elas fazerem mas elas não fazem nada do que você não pede então a gente compre de um botão fazer nada ele está só na tela né com isso pessoal a gente montou a parte visual então a gente acabou fazendo que é um cabeçalho bonitão com logo tipo do venda todo o tanto dia a gente fez um texto explicativo a gente colocou um campo de fórmula que era o input e um botão verificar, montamos a parte visual. Agora vamos para o terceiro passo, galera, que é preparar o banco de dados. Oh, fague o bicho, como é essa pegar? Que é a banco de dados, senado. Já fiz um bilhão de site na minha vida, nunca vi banco de dados, banco de dados, galera. O que diferencia a aplicações e aplicativos de sites. É quando o teu usuário consegue interagir com os dados. Então, olha só o que é interessante. Quando você vem aqui na aba Data ou Dados em inglês, é a terceira opção aqui embaixo, se você ver que ele vai abrir um banco de dados, se você já usa o planilhas, você vai mais ou menos entender já que o funcionamento de um banco de dados, então o que a gente quer é criar alguns números validados no banco de dados para a gente poder consultar? Eu vou criar uma nova taberna aqui, chamada números validados, pode dar literalmente o nome que você quiser galera pode ser junto com um underline com traço o letra maior não importa muito isso eu botei aqui números validados botão create para criar essa nova tabela no banco de dados aí essa tabela ela já nasce com alguns campos quem foi a pessoa que criou esse número cofé data que foi criada data que foi multiplicada e slugou negócio que não importa aqui não vamos usar, mas agora vou criar alguns campos, os campos galera como se fossem colunas de uma planilha, imagina que você tem uma tabela no Google, no Google Sheets, que é o chamado de números validados, uma planilha e aí você precisa de duas informações, o nome do vendedor e o telefone do vendedor, se concorda comigo, imagina essa tabela, imagina não, né galera, vamos logo fazer esse teste aqui, abrir uma planilha que eu tenho para você concorda comigo que se você fosse colocar isso numa planilha, você faria 2 colunas, nome do vendedor e número WhatsApp do vendedor. e o valor, aí você vai colocar o João, o Ladeira, o Victor, o Rui, e aí o número desse é o XXX, esse é o Y, certo? Assim que a gente faria numa planilha, que igual galera? Então para cada coluna é um campo de banco de dados que você vai criar. Você vai criar um novo campo aqui, que vai se chamar nome do vendedor. Qual é o tipo desse campo, o melhor? Qual é o tipo de dado que você espera receber nesse campo? Galera, o nome do vendedor é um texto, não é um número, não é uma data, não é um arquivo, não, imagina, não é um texto. Só clique em texte aqui e create, já era. Agora a gente vai criar um novo campo, que eu vou chamar de WhatsApp. Obvio, galera, que WhatsApp é um número, né? E se você respondeu sim, você reprovou também, que eu te preguei uma peça, né? Galera, em programação, seja louco, seja raikov. de um banco de dados, né? Número é só o que você pretende algum dia somar, multiplicar, fazer cá o clomatemático. E a galera telefone não é número, é um texto, CPF não é número, é um texto, porque? Porque você concorda galera, que isso aqui ó, vamos dizer que o teu CPF seja isso aqui ó. Se você pegar, ópa, percebeu que aconteceu galera? O Google já entendeu isso aqui como um número e apagou o zero do começo, você viu que eu comecei com zero? E apagou o zero? Como isso é pagou zero, mas isso é perfebixo! Isso aconteceu, fato engraçado, né? Erro CPF, primeiro dígito ao Silho Emergencial, galera. Algum programador não prefistou atenção nisso que eu estou te ensinando agora. E cometer um erro que virou notícia nacional no primeiro ano de pandemia. Sistema apagou zero do CPF no cadastro, a gente fica muito apadido. Todo mundo que tinha CPF começando com zero, Não estava conseguindo pegar o auxílio emergencial, porque o programador colocou o número de CPF como número. Não é número, galera, é texto, pelo Santo, ao amor de Deus. WhatsApp, no número é texto, até porque a gente vai usar parênteses, vai usar trássios, vai usar espaço. Então, enfim, desculpa, me distraí, eu me distrai com facilidade. WhatsApp é texto, create. E aí, se você for em update, aqui em cima, você já pode ver na prática os seus dados. Não tem nenhum número validado aqui, claro que não, a gente acabou de criar tabela, não tem nada ainda, a gente pode criar isso manualmente, aliás, criaremos isso manualmente, então a gente foi na preparação do banco de dados, criamos uma tabela chamada números validados, e criamos dois campos, o campo nome do vendedor, do tipo text, e o campo WhatsApp do tipo text. E aí, para o próximo passo, vamos inserir manualmente no banco de dados, os números validados. Obvio, né, galera? Que você pode fazer isso com inserção via sistema? Você pode fazer como você quiser, gente? Vai ser manualmente aqui só exemplificar, né? Então, eu vou vim aqui em New Entry, ou seja, novo registro, novo item no banco de dados. Qualquer nome do vendedor. o do Vitor, qual é o WhatsApp dele? DDD-19999, traço, vamos ao traço, né, formatação padrão de WhatsApp, 9191. Criu aí. Show. Vou criar mais um, o do Vitor, que é o meio a 19999992. E por fim, o do Rui, que é 9999993. Então, nós criamos três números validados do magnitude de ruído vítore do ladoer, cada um que se o número de telefone é aqui, e com isso, a gente já tem os números inseridos manualmente no nosso magnitude. E agora, para finalizar o nosso tutorial, a gente vai criar a ação de verificação. Então, primeiro passo aqui, galera, é o seguinte, vamos criar o texto que vai aparecer quando a pessoa é válida, quando o número é válido, quando o número é válido e outro quando o número é válido. Então, vamos ali. E aí, aqui embaixo do botão, eu vou colocar um novo texto, layout centralizado, vou dar uns 30 pixels de imagem, e vou escrever um testinho assim, ó. Opa, esse número é válido. e assim pode comprar que é show de bola lá. Vou até colocar galera uma corzinha verde aqui no texto, o tazul, quase preto aqui não. Vou colocar um verdinho assim, se não me revalho do show de bola. E aí eu vou pegar esse texto aqui, eu vou dar um para você controlar o ver para duplicar ele. E eu vou fazer diferente aqui. O Pai, se não, o número não é válido não. É golpista na seta. E, ao invés de verde, eu vou colocar vermelho aqui. Bom, cho. Então, se depreviu, a gente tem agora dois testinhos na tela, um verde e um vermelho. Então, quando for verificar, e for válido, eu quero que apareça esse cara. quando for inválido, eu quero que aparecesse. Então, vou pegar esse texto aqui. Primeiro, vou mudar o nome dele para texto válido, só para a gente lembrar lá na frente, que esse é o texto. De quando é válido, esse aqui, texto inválido. E aí, pessoal, vou fazer o seguinte aqui. Eu vou ocultar os dois. Então, se selecionei o texto, vou enleir out. E aí, ta vendo aqui, esse elemento está visível no carregamento da página. Desmarcar. Desmarque. Desmarcamos os dois. Agora os dois elementos vão nascer invisíveis. Olha só a cadeia, eles não estão mais aqui. É isso que a gente quer. A gente quer que eles só apareçam mediante a verificação. Então criamos o texto. Esconda os dois textos criados, elemento não visível no carregamento da página. E aí agora no botão você vai clicar em Edge Workflow, que é onde a gente vai criar uma ação lógica. Então vem aqui no botão, a aparência, Edge Workflow, tá vendo que o bâmbol já tá te dar uma dica aqui né, adiciona uma ação lógica porque todo botão é pra ser clicado né, e quando clica é pra acontecer alguma coisa. Então vamos em Edge Workflow galera, que é onde ocorrem as ações lógicas. Então, o que você vai ver aqui na parte de cima são os gatilhos, ou seja, aquilo que ocorreu o evento. E aqui embaixo são as ações que vão ser executadas mediante aquele evento, mediante aquele gatilho. Então, botão verificar foi clicado. O que eu quero que ocorra? Ah, eu quero fazer o cadastro de um usuário. Depois eu quero mandar um e-mail para esse usuário falando que a conta dele foi validada e quero processar um pagamento dele. e eu quero mandar ele para uma outra página de arte, eu quero, aqui galera, você define todas as ações que você quer que o corra. Vou apagar tudo isso aqui, porque isso foi só para exemplo, mas o que eu quero que o corra aqui? Mediante essa verificação, eu quero que ele mostra o texto de acordo com o retorno da verificação. Então para isso eu vou aqui no próprio gatilho, tá vendo onde tem ONLY when, isso é o que a gente chama de condicional, é uma condição. Então, pouco clico em verificar, cliquei. Deixa o verificar, deixa eu fazer uma condicional aqui, uma condição. Qual é a condição? Bumble, do a search for, ou seja, faça uma busca no banco de dados. Tá, Renato, vou fazer uma busca no banco de dados. Qual a tabela? Na tabela, números validados. Bumble, busca na tabela, números validados. Aí, você vai clicar aqui para fazer um filtro. Por números validados, cujo WhatsApp seja igual ao input, se lembra que a gente adicionou um input ao campo de formular. Então procure todos os números validados, cujo WhatsApp seja igual ao valor daquele input. Ele vai comparar. Então se ele encontrar no banco de dados, algum número validado cujo campo WhatsApp seja igual ao valor que os vários dito, ele vai retornar aqui, ok, e logo depois dessa busca você vê que está vermelho porque ele não validou aqui eu só fiz a busca né eu vou puxar aqui, se pega a quantidade de resultados que voltaram, ou seja quantos números validados possuem esse número de WhatsApp count é o que busca essa quantidade, se voltar zero, o que que é zero galera, fiz uma busca e não retornou nenhum dado Não voltou nada, entendeu? Ou seja, não encontrei nenhum número variedado com esse WhatsApp. E aí, aqui que eu vou fazer? Uma ação de elemento show. Ou seja, eu quero exibir um elemento. Qual elemento eu quero exibir? O texto inválido. Então, eu cliqui em verificar. Ele fez uma busca por números validados com aquilo WhatsApp voltou zero. Ele não encontrou nenhum número validado com aquilo WhatsApp. o texto inválido. Vamos ver isso na prática galera. Então se eu digitar, meia 9, 9, 9, 9, 9, 9, 9, 8 por exemplo, porque a gente sabe que não cada sonoma com idade e eu clicar em verificar, ou esse número não é válido, não é golpista na certa. Deu certo galera. E se eu botar um número válido? Não aconteceu absolutamente nada né, porque o babu faz tudo que a gente perde nada do que a gente não pede né galera? Agora a gente precisa pegar E, como é essa? Esse gatilho, eu vou copiar ele e vou colar. Eu quero fazer uma copia dele. De novo, você vai fazer uma verificação, só que agora eu vou mudar a condicional. Se voltar aqui, 1... Ou seja, eu fui lá, fiz uma busca por números validados e voltou 1. Ou seja, eu encontrei um número validado. Opa, aí eu não quero mais mostrar o texto em válido. Eu quero mostrar o texto válido. Então eu tenho dois gatilhos possíveis que podem ocorrer mediante o clique de um botão. Vamos atualizar a página? Clicem nessa barra em cima para ele atualizar? Então vamos pegar agora, 991, 991, que a gente sabe que é válido, verificar o PC número é válido, galera. Só que a gente tem um problema aqui. Se eu botar um número inválido, putz, mostrou esse. Mas não ocultou esse... Por que que não ocultou? Por que a gente não pediu para ele ocultar? Então galera basta a gente construir ação para isso. Se eu estou mostrando o texto em válido, eu quero ocultar elementos Raid, Raid ou Cultar em inglês, né? O texto valido. Então mostra-me em válido e oculta-me em válido. E aqui eu oposto, se eu estou mostrando o válido, eu quero ocultar o inválido. Previu, para ver como é que ficou. Agora é jogo galera, 9,9,9,9,9,9,8, número inválido, né? Verificar, pega o pista, esforça, opa, esse é válido, esforça, esse é válido, esforça, esse é inválido, esse é válido, isso aí galera, todo certo, é assim que se faz a criação de aplicativos em bubble. Então, nós fizemos aqui, galera, o Edworkflow, criamos uma condicional no gatilho para verificar no banco de dados, por meio do Duo Certi-Fore, né, que era a busca. Se existe algum número validado com o valor informado pelo usuário. Se existe, mostra o texto válido. Se não existe, mostra em baldo. E oculta o outro, foi isso que a gente fez na prática. E aí galera, óbvio que tem outras coisas que não faremos aqui, porque isso aqui é um tutorial breve, né? Por exemplo, seria legal mostrar o nome do vendedor. Assim, esse número ruim, esse número do ladoiro, esse número do vitor. Não faremos aqui, mas com o conhecimento que eu passei aqui, isso já consegue. Segundo, a gente precisa colocar uma máscara no input para obrigar o usuário a digitar um WhatsApp no padrão correto, que é esse aqui. Não, precisa ter 9 dias, precisa bater exatamente, né? Porque hoje essa pessoa que você vinha aqui e colocar um padrão completamente correto ela consegue, porque a gente não colocou uma máscara no input, mas espero que tenha um conseguido aprender como foi mais E o que parece criar aplicativos com local, tem que ter resumida forma mais simples possível para vocês em uma sola aula. E duas dúvidas que eu sei que vão surgir nesse momento, a primeira delas. E como saber se consigo criar meu aplicativo, você já la qual for a sua ideia, com local, de ouro se precisa ser high code, galera. E ser literalmente meu trabalho, dezenos de pessoas todos os dias me mandam mensagem aqui. Eu quero criar mais ou menos de isso aqui, consigo fazer esse 5 com que tecnologia Eu sou muito franco em dizer, cara isso aqui, por faz com o local de com a ferramenta tal Esse é a mais indicada Ah não, isso aí com o local de não vai, vai ter que ser programador na linguagem tal Então consigo fazer esse filtro muito bem assim Então cara, vocês estão aqui no Vendor todo o Santo dia Se tiver essa dúvida, me mandem no email no renato roba-se encodar.com.br Pode me mandar em direct, mas direct é mais difícil de responder, né? Nem mais fácil, tá? me mandem lá e me digam, Renato, pô, já tenho um curso tal, eu tô pensando em criar um aplicativo assim assado, cara, tipo me manda referência, esse possível. Então, mais ou menos do modelo desse aqui, com base nisso galera, eu consigo mostrar se é possível criar com noco, se não é, vai precisar de programação tradicional e qual vai ser a melhor ferramenta, com vai ser a melhor tecnologia, vou te dar um meu parecer sincero aí, sobre tecnologicamente como é que se tira essa tua ideia do papel, tá? E se vocês quiserem treinar alguém da equipe galera, eu vou deixar aqui o link do meu curso na descrição do vídeo, que é a comunidade sem codar, definitivamente não é o objetivo desse modo aqui, tá galera? O objetivo aqui foi realmente a pedir do pessoal do evento todo o santo dia e desmistificar se os tecnologias que a gente vê que é muito constante, as pessoas que ele não fazia as coisas e não conseguindo encontrar um meio para isso, o que trazer esse meio para vocês. Mas se quiser qualificar o equipe de vocês, ou vocês próprios quererem aprender, vai estar o link do meu curso ali. Então pode lá na boa, mas não vou nem ficar fazendo pitivênders aqui porque realmente foi o objetivo, objetivo é ajudar vocês porque cada novo infossasse que nasce aí, para mim vira case, para a gente vira projeto de referência. Então eu adoro ver esses negócios, se é bom linda. Grande abraços, espero que tenham conseguido aprender alguma coisa no nosso mini curso de Infostas e qualquer dúvida me chamem se já tem o meu enel aí até mais galera.
