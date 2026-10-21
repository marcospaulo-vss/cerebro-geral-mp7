---
tipo: transcricao-aula
curso: Formação - Promova Web
especialista: Luiz Eduardo Oliveira Fonseca (Promovaweb)
modulo: "05. Automação de Marketing"
submodulo: "1.03 - Formulários e Ativos do Mautic"
tag: "#F423"
message_id: 425
tamanho_mb: 183.36
atualizado: 2026-10-19
---

# #F423 14. Trabalhando com Focus (Popup)

- **Curso:** [[cursos/formacao-promova-web/CURSO|Formação - Promova Web (Luiz Eduardo Fonseca)]]
- **Módulo:** `05. Automação de Marketing` | **Submódulo:** `1.03 - Formulários e Ativos do Mautic`
- **Tamanho do Arquivo Original:** `183.36 MB`
- **Cérebro de Referência:** [[cerebros_referencias/Luiz_Eduardo_Promovaweb/PERFIL_E_FRAMEWORKS|Dossiê Promovaweb]]
- **Voltar ao Índice:** [[cursos/formacao-promova-web/00_INDICE_FORMACAO_PROMOVA_WEB|Índice de Aulas]]

---

## ⏱️ Transcrição Detalhada com Carimbos de Tempo

[00:00 - 00:27] Pessoal, então, nessa aula aqui, a gente vai abordar um, aqui a gente fez aqui a parte de componente do Mautic, né, e temos aqui também, aqui além dos componentes, temos os canais aqui, né, hoje eu vou abordar um canal com vocês, alguns itens aqui do Mautic, pessoal, por exemplo, conteúdo dinâmico, landing page, eu vou deixar mais pra frente,
[00:27 - 00:52] porque daí são conteúdos cada vez menos utilizados mesmo, né, até por questão de, às vezes, não roda legal, né, então eu vou falar do que é mais importante primeiro, depois a gente passa por esses conteúdos aí, a gente faz um aulão e passa por eles, né, então ontem a gente falou sobre ativo, né, a gente falou sobre ações de formulários, sobre ativos, e hoje a gente vai entrar aqui em canais, né.
[00:54 - 01:11] Todo mundo aqui, acredito, né, que já tenha, tenha, assim, já teve a ideia de colocar um pop-up no site, né, acho que vocês todos aqui, a maioria tem aí um site, né, e já pensou em pôr um pop-up.
[01:12 - 01:20] Quem aqui hoje tem um pop-up no site? Algum de vocês tem um pop-up ativo no site? Algum tipo de pop-up?
[01:23 - 01:28] Custódio aí, o Tiago, o Ricardo, vocês têm algum tipo de pop-up no site hoje?
[01:30 - 01:34] Hoje eu não tenho não, Luiz, mas eu já usei o pop-up do Mautic já.
[01:34 - 01:41] Eu utilizo, mas eu utilizo do próprio Elementor, os pop-ups, eu não utilizo do Mautic, não.
[01:42 - 01:46] Do Elementor, né. E assim, pessoal, como que funciona, né?
[01:47 - 01:58] É, como o Ricardo falou, né, o Elementor, ele tem lá um gerador de pop-up que é muito bom, é um sistema realmente legal, né.
[02:00 - 02:08] Esse sistema do Elementor, ele veio depois do Mautic, né, então o Mautic tinha, o Mautic era a maneira mais fácil de fazer um pop-up.
[02:08 - 02:17] Até que chegou aí o Elementor e colocou, né, essa, colocou de vez aí, né, essa, esse padrão aí.
[02:17 - 02:20] Existem outros plugins para o WordPress também que fazem pop-up, né, tudo.
[02:21 - 02:29] Mas a questão, pessoal, do pop-up é a seguinte, aqui no Mautic, eu consigo fazer o Mautic e gerar o pop-up pra mim.
[02:30 - 02:31] É, o que é uma coisa interessante.
[02:32 - 02:39] Muita gente não gosta de colocar no plugin no WordPress, no Elementor, por exemplo, tem que ser o pro pra poder gerar pop-up, né.
[02:39 - 02:42] Caso você instale algum outro plugin, geralmente vai ter que pagar também.
[02:43 - 02:48] E o Mautic tem aqui o que ele chama de focus, né, que nada mais é do que um pop-up.
[02:49 - 03:10] Quando o Mautic foi criado lá em 2016, 2015, aí, 2016, né, quando surgiu mesmo assim, é, naquela época a web, ela era muito voltada a pop-ups, né, realmente era um saco, né, você ficar clicando, você tinha que fechar pelo menos uns quatro pop-ups aí pra poder ler um artigo num blog, né.
[03:11 - 03:14] Só que num tempo pra cá mudou, mudou muito as coisas, né.
[03:15 - 03:23] E o pop-up é uma estratégia que muita gente já considera como uma estratégia antiga, né.
[03:24 - 03:31] Ela é antiga no sentido de que ela incomoda a pessoa, né, ela faz um bloqueio.
[03:31 - 03:42] Então, a pessoa tá ali, quem aqui já não foi fechar uma tela e apareceu um pop-up, ou rolou a tela e apareceu um pop-up e atrapalhou você no que você tava fazendo, né.
[03:42 - 03:48] Então, o que acontece, pessoal, o Mautic tem o focus, mas a questão é, não é questão do Mautic, não é questão do Elementor.
[03:49 - 03:59] O fato de se utilizar um pop-up, hoje em dia, não é proibido, é claro, né, vai da estratégia aí, mas tem que ser uma coisa muito bem pensada, né.
[04:00 - 04:06] Então, quando você vai pensar assim, nossa, Luiz, eu vou pôr um pop-up no meu site, tem que ser uma coisa muito bem pensada.
[04:07 - 04:13] Eu digo isso pra vocês logo de cara, não é pra jogar água aqui no recurso do Mautic, não.
[04:14 - 04:21] Mas é que tem muita gente, pessoal, e assim, é muito comum querer usar o recurso só porque tem ali.
[04:22 - 04:24] Ah, o Mautic tem pop-up? Então eu vou pôr o pop-up.
[04:24 - 04:27] Eu vou falar, beleza, mas na sua estratégia tem pop-up?
[04:27 - 04:29] Não, mas o Mautic tem, eu vou pôr porque o Mautic tem.
[04:30 - 04:38] Vamos evitar isso aí, gente. Vamos evitar de, ah, só porque eu comprei o Elementor, ele faz tema, eu vou ter que montar o meu tema no Elementor.
[04:38 - 04:41] Não é assim. Depende, tudo depende, né.
[04:42 - 04:47] E nessa questão do pop-up, pessoal, eu bato muito nessa técnica, até o custódio de escrever ali que ele odeia pop-up.
[04:48 - 04:52] Não vou dizer pra vocês que eu odeio pop-up. Ele tem uma função ali.
[04:52 - 04:56] O pop-up, ele vai ser útil em algumas coisas.
[04:56 - 04:59] A questão é a gente saber quando usar, né.
[05:00 - 05:02] Então, por exemplo, vamos supor que o Thiago fala assim,
[05:02 - 05:10] Luiz, eu quero colocar um pop-up no meu blog, pra pessoa poder entrar na minha newsletter.
[05:12 - 05:19] É bom entender, pessoal, que assim, eu que trabalho muito com conteúdo, a PowerTik hoje, ela é baseada no marketing de conteúdo.
[05:20 - 05:25] Tudo que a gente tem hoje foi porque alguém nos encontrou aí no Google, por causa do nosso conteúdo.
[05:25 - 05:28] A gente não faz anúncio, a gente não faz nada desse tipo, né.
[05:29 - 05:37] Então, assim, eu aprendi com o tempo que a hora que sobe ali um pop-up, é um instinto da pessoa ir lá e fechar.
[05:37 - 05:39] Ela, às vezes, nem lê o que tá ali.
[05:40 - 05:45] É muito melhor convencer a pessoa a se inscrever na minha newsletter no corpo do artigo.
[05:45 - 05:52] Hoje, se vocês navegarem lá pro blog da PowerTik, vocês vão ver que o call to action de newsletter tá no corpo do blog.
[05:52 - 05:56] Ele não tá como um pop-up, ele aparece ao longo do artigo, né.
[05:56 - 06:04] Eu uso um plugin do WordPress que injeta pra mim lá um template do Elementor e coloca o formulário lá pra mim, um formulário do Maltic e tudo.
[06:06 - 06:13] Então, sim, essa estratégia de eu colocar o call to action dentro do corpo do e-mail, dentro do corpo do artigo,
[06:14 - 06:16] me rendeu mais leads do que o próprio pop-up.
[06:17 - 06:21] E aí, você percebe que você incomoda menos as pessoas.
[06:21 - 06:24] Por isso que eu falo assim, ó, tem hora que o pop-up é legal, né.
[06:25 - 06:32] Imagina que a pessoa, ela entrou no seu site, né, ali ela entrou no seu site e você quer oferecer um cupom pra ela.
[06:33 - 06:38] Oferecer um cupom pra ela, você tá dando pra ela algo de valor, né, um desconto.
[06:38 - 06:43] Aí eu acho ok você falar assim, ô Luiz, ô Luiz, tô aqui o desconto.
[06:44 - 06:45] Aí eu acho ok.
[06:45 - 06:51] Agora, a pessoa entrar no seu site e logo de cara ela tem um pop-up, ela não fez nada, já tem um pop-up pra ela,
[06:52 - 06:53] aí eu já acho que é demais, né.
[06:53 - 06:58] Isso aí, pessoal, pode ser bobeirinha, né, e até tem aqui, né, no livro, né, das interrupções.
[07:00 - 07:03] É interessante você deixar a pessoa seguir o fluxo das coisas.
[07:04 - 07:10] Então, se você trouxe a pessoa pra uma landing page e você colocou na landing page os seus call to actions,
[07:11 - 07:20] você escreveu uma listinha, deixa a pessoa, é, tenta fazer o mais simples possível e deixa a pessoa passar por aquele processo ali.
[07:20 - 07:24] E eu vejo muito, em landing page, o pessoal pop-up.
[07:25 - 07:27] Então, eu já tô num lugar voltado pra conversão.
[07:28 - 07:34] Você vai super, super encher ali o lugar de mais itens de conversão ainda.
[07:34 - 07:36] Atrapalha, porque a pessoa fica perdida.
[07:36 - 07:39] Ou eu vou no pop-up ou eu vou aqui nessa landing page, nesse formulário.
[07:40 - 07:46] Então, quando eu for usar um recurso, pessoal, não uso o recurso só porque o Maltic tem,
[07:46 - 07:50] não uso o recurso só porque o Elementor tem, uso o recurso como uma questão de estratégia
[07:50 - 07:53] e entenda onde vocês estão usando o recurso.
[07:54 - 07:57] Evitar colocar pop-up em landing page, né.
[07:57 - 07:58] Luiz, é proibido?
[07:58 - 08:01] Não, mas não faz sentido nenhum, né, você fazer isso daí.
[08:01 - 08:04] A não ser que você realmente queira dar lá um cupom pra pessoa
[08:04 - 08:07] na hora que ela moveu o mouse dela pra cima e queira sair.
[08:08 - 08:10] Mas, geralmente, o pop-up vai incomodar.
[08:11 - 08:16] Geralmente, você vai ganhar um clique no X do pop-up pra que ele suma da tela, né,
[08:16 - 08:19] e aí não tem mais como a pessoa converter, né.
[08:20 - 08:25] Eu coloquei lá no artigo, no corpo do artigo do blog, pelo seguinte.
[08:25 - 08:31] O cara pode ler, começar a ler o artigo, e se eu mostrasse um pop-up pra ele,
[08:32 - 08:33] ele ia apertar o X.
[08:34 - 08:37] E aí eu perdi qualquer chance desse cara converter no meu formulário.
[08:37 - 08:38] Por quê?
[08:38 - 08:41] Porque ele tirou o form da tela, não tem mais aonde ele converter.
[08:41 - 08:47] Então, o pop-up, ele aparece, a pessoa remove, não temos mais pop-up.
[08:48 - 08:52] E aí ele começa a ler o artigo, e talvez, ao longo do texto ali,
[08:52 - 08:56] de um artigo, de um e-book, de uma landing page que você faz sobre um produto,
[08:57 - 08:58] a pessoa realmente se interessa.
[09:00 - 09:01] E aí, cadê o formulário?
[09:01 - 09:04] Ela removeu ele, ela apertou o X pra que ele sumisse.
[09:05 - 09:09] Então, você perdeu ali, né, uma chance de conseguir...
[09:09 - 09:11] Lembra que tem que deixar o fluxo acontecer?
[09:12 - 09:14] Por isso eu coloquei no corpo do texto.
[09:15 - 09:17] Porque a pessoa pode voltar a página, subir um pouquinho a página,
[09:18 - 09:19] ela vê de novo, aí ela preenche.
[09:20 - 09:22] Então, tudo, pessoal, é questão de estratégia,
[09:23 - 09:26] é questão de vocês entenderem quando usar o recurso,
[09:26 - 09:28] o porquê de usar o recurso,
[09:28 - 09:30] será que eu devo usar o recurso, né?
[09:30 - 09:32] Será que o modo que eu estou usando
[09:32 - 09:35] está incomodando ou está sendo produtivo, né?
[09:36 - 09:38] E buscar a série da caixinha.
[09:38 - 09:42] O pop-up, pessoal, eu diria, sim, que seria a sua última opção, né?
[09:42 - 09:44] A bala de prato lá, sabe?
[09:44 - 09:46] Assim, você só vai usar ele mesmo
[09:46 - 09:48] numa situação que você fala,
[09:48 - 09:50] Luiz, olha, está difícil, cara, conseguir um lead.
[09:51 - 09:52] Eu tenho tráfego.
[09:53 - 09:54] Eu chamei aqui o nosso amigo aqui,
[09:54 - 09:56] esqueci de novo o nome dele,
[09:56 - 09:58] que trabalha com tráfego ali,
[09:59 - 10:02] e ele trouxe uma galera aqui para o meu site,
[10:03 - 10:05] o Ricardo montou a landing page,
[10:05 - 10:06] a landing page ficou boa,
[10:07 - 10:08] o custódio montou a automação,
[10:08 - 10:09] a automação ficou perfeita,
[10:09 - 10:11] mas o povo não entra, cara,
[10:11 - 10:14] assim, chega lá, mas não converte.
[10:14 - 10:16] Aí talvez seja uma questão
[10:16 - 10:18] de analisar a estratégia de novo, né?
[10:18 - 10:20] Mas talvez um pop-up ali ajude, né?
[10:21 - 10:22] Ainda mais quem tem blog,
[10:22 - 10:23] quem tem conteúdo,
[10:23 - 10:24] que você vê que a pessoa,
[10:24 - 10:25] numa mesma sessão ali,
[10:25 - 10:27] no mesmo acesso,
[10:27 - 10:28] ela consegue acessar dois,
[10:28 - 10:29] três artigos diferentes, né?
[10:29 - 10:31] Você faz a linkagem ali,
[10:31 - 10:32] você percebe que existe
[10:32 - 10:33] uma navegação contínua ali.
[10:34 - 10:35] Talvez, nesse caso,
[10:35 - 10:37] o pop-up resolva, né?
[10:37 - 10:38] Mas, pessoal,
[10:38 - 10:39] fica atento.
[10:39 - 10:40] Hoje em dia,
[10:40 - 10:41] 2022 que a gente está,
[10:42 - 10:42] né?
[10:42 - 10:44] Estou datando aqui a aula, né?
[10:44 - 10:45] 2022,
[10:46 - 10:47] o pop-up já é alguma coisa
[10:47 - 10:49] para ser pensada, né?
[10:49 - 10:50] Pensada mesmo.
[10:51 - 10:51] Geralmente,
[10:51 - 10:53] você vai utilizar ele
[10:53 - 10:55] nessa saída da página,
[10:55 - 10:55] então,
[10:55 - 10:56] para poder dar uma última,
[10:57 - 10:58] uma última carteirada ali,
[10:59 - 11:00] ou um último call to action,
[11:00 - 11:01] uma última copy
[11:01 - 11:03] antes da pessoa desistir,
[11:03 - 11:05] mas pensa bem, pessoal,
[11:05 - 11:05] para utilizar.
[11:06 - 11:07] Beleza?
[11:07 - 11:08] A gente vai ter um módulo aqui,
[11:08 - 11:09] um módulo no curso,
[11:09 - 11:11] que é o do Microsoft Clarity,
[11:12 - 11:12] né?
[11:12 - 11:13] Não sei se vocês conhecem
[11:13 - 11:14] o Microsoft Clarity.
[11:15 - 11:16] A gente vai ter ele aqui no curso,
[11:16 - 11:16] né?
[11:16 - 11:19] Ele grava como que as pessoas
[11:19 - 11:20] navegam no site.
[11:20 - 11:21] E eu sempre conto, né?
[11:21 - 11:23] Que eu sempre fui muito cético
[11:23 - 11:26] em relação a esses,
[11:26 - 11:27] esses,
[11:28 - 11:30] essas lendas, né?
[11:30 - 11:30] De, ah,
[11:30 - 11:31] pop-up é ruim,
[11:31 - 11:32] pop-up é ruim.
[11:32 - 11:33] Eu acho que tudo,
[11:33 - 11:35] tudo tem a sua função ali.
[11:36 - 11:37] E tinha lá, né?
[11:37 - 11:37] Da PowerTik,
[11:37 - 11:39] tinha lá o Focus,
[11:39 - 11:39] o Focus,
[11:39 - 11:40] o que a gente vai ver aqui,
[11:40 - 11:41] subia lá o Focus
[11:41 - 11:42] e você preenchia.
[11:42 - 11:42] O Focus,
[11:43 - 11:43] ele é feinho,
[11:43 - 11:44] como ele funciona.
[11:45 - 11:47] E coloquei o Clarity
[11:47 - 11:48] para poder testar, né?
[11:48 - 11:48] Eu coloquei
[11:48 - 11:50] para testar mesmo assim,
[11:50 - 11:51] de curioso, né?
[11:51 - 11:53] Eu usava o Hotjar,
[11:54 - 11:54] só que o Hotjar
[11:54 - 11:55] eu usava ele
[11:55 - 11:57] só numa página específica.
[11:57 - 11:58] Como o Clarity,
[11:58 - 11:59] ele é gratuito,
[11:59 - 12:00] ilimitado,
[12:00 - 12:01] eu coloquei ele
[12:01 - 12:01] no meu site todo.
[12:02 - 12:03] Um belo dia,
[12:03 - 12:03] eu estou lá,
[12:04 - 12:05] acessando meus videozinhos,
[12:05 - 12:06] gravação da galera, né?
[12:06 - 12:06] Para ver como é que a galera
[12:06 - 12:07] interage com o conteúdo.
[12:07 - 12:08] Eu percebi várias coisas.
[12:09 - 12:10] uma coisa que eu percebi
[12:10 - 12:11] no mapa de calor
[12:11 - 12:12] é que tinha um pontinho
[12:12 - 12:14] vermelho na tela
[12:14 - 12:16] e aquilo me encucou.
[12:16 - 12:16] Eu falei,
[12:16 - 12:16] caramba, cara,
[12:17 - 12:17] por que tem esse ponto
[12:17 - 12:18] vermelho de clique?
[12:18 - 12:19] Não tem nada,
[12:19 - 12:20] não tem botão ali,
[12:20 - 12:20] é texto.
[12:21 - 12:21] E assim,
[12:22 - 12:22] em praticamente
[12:22 - 12:23] todas as páginas
[12:23 - 12:24] apareciam
[12:24 - 12:25] aquele mapa de calor
[12:25 - 12:26] naquele item ali.
[12:27 - 12:28] A hora que eu acessei
[12:28 - 12:29] a página e vi,
[12:29 - 12:30] porque no Clarity,
[12:30 - 12:31] o que acontecia?
[12:31 - 12:32] Como ele roda por script,
[12:33 - 12:34] o Clarity não mostrava,
[12:34 - 12:35] era o meu focus.
[12:36 - 12:37] Então tinha um item
[12:37 - 12:37] muito grande
[12:37 - 12:38] de calor na página,
[12:39 - 12:39] assim,
[12:39 - 12:40] um dos mais acessados
[12:40 - 12:41] das páginas,
[12:42 - 12:42] um dos lugares
[12:42 - 12:43] que as pessoas
[12:43 - 12:44] mais clicavam
[12:44 - 12:45] era no X do pop-up.
[12:46 - 12:47] Então, assim,
[12:47 - 12:49] para mim foi um
[12:49 - 12:49] baque, né?
[12:49 - 12:50] Vamos dizer assim,
[12:50 - 12:50] eu falei,
[12:50 - 12:51] caramba, cara,
[12:51 - 12:53] um dos lugares
[12:53 - 12:53] mais quentes
[12:53 - 12:54] do meu site
[12:54 - 12:55] é para esconder
[12:55 - 12:57] o meu focus, né?
[12:57 - 12:58] É para esconder
[12:58 - 12:58] o meu pop-up.
[12:59 - 13:00] Por isso que eu falo
[13:00 - 13:01] para vocês,
[13:01 - 13:02] é proibido?
[13:02 - 13:02] Não.
[13:02 - 13:03] É ruim?
[13:03 - 13:03] Não.
[13:03 - 13:04] Mas é uma coisa
[13:04 - 13:05] que tem que ser pensada.
[13:05 - 13:07] Eu coloquei de boa,
[13:07 - 13:07] fui lá e coloquei
[13:07 - 13:09] o focus no blog, né?
[13:10 - 13:12] E ali eu consegui ver
[13:12 - 13:14] que não estava sendo efetivo,
[13:14 - 13:15] não estava sendo efetivo.
[13:16 - 13:16] Como eu disse para vocês,
[13:16 - 13:18] talvez no seu público aí
[13:18 - 13:19] seja legal.
[13:19 - 13:20] Quem tem loja
[13:20 - 13:22] já é diferente,
[13:22 - 13:22] porque loja
[13:22 - 13:23] ou pop-up
[13:23 - 13:23] ele vai chamar
[13:23 - 13:25] atenção mesmo, né?
[13:25 - 13:26] No e-commerce,
[13:26 - 13:27] aí já é interessante,
[13:27 - 13:28] porque a pessoa entrou,
[13:28 - 13:29] ela não tem até,
[13:29 - 13:30] nem tem muita coisa
[13:30 - 13:30] para ler,
[13:30 - 13:31] por exemplo, ali, né?
[13:31 - 13:32] Então, você vai ter
[13:32 - 13:33] que chamar a atenção
[13:33 - 13:33] dela através
[13:33 - 13:34] de um pop-up.
[13:34 - 13:35] Aí é legal.
[13:36 - 13:37] Num blog, né?
[13:37 - 13:37] Que eu falei para vocês,
[13:38 - 13:38] ah, Luiz,
[13:38 - 13:39] os meus textos
[13:39 - 13:40] são curtos,
[13:41 - 13:42] eu não tenho
[13:42 - 13:43] um artigão lá.
[13:43 - 13:44] Então, aí é legal.
[13:44 - 13:45] Talvez seja legal
[13:45 - 13:46] você pôr um pop-up mesmo, né?
[13:47 - 13:49] Mas, deixa algum outro
[13:49 - 13:50] call to action na tela,
[13:50 - 13:51] que se a pessoa fechar o pop-up,
[13:51 - 13:53] ela, a gente vai ver
[13:53 - 13:54] que o focus do mount
[13:54 - 13:56] que tem algumas opções
[13:56 - 13:57] de quando que ele vai
[13:57 - 13:58] ser exibido.
[13:59 - 14:01] Mas, se for usar o pop-up,
[14:01 - 14:01] pessoal,
[14:01 - 14:02] tenta usar ele em conjunto
[14:02 - 14:03] com algum outro
[14:03 - 14:04] call to action também.
[14:05 - 14:06] Deixe um formulário fixo
[14:06 - 14:07] na página,
[14:07 - 14:08] no final,
[14:08 - 14:09] ou na sidebar,
[14:10 - 14:11] ou ao longo do texto,
[14:11 - 14:13] e também mostra o nosso pop-up
[14:13 - 14:15] e segmenta, né?
[14:15 - 14:16] Tenta segmentar.
[14:16 - 14:17] Quando a gente for ter ali
[14:17 - 14:18] a aula de Tag Manager,
[14:19 - 14:20] a gente vai ver
[14:20 - 14:21] como é que injeta
[14:21 - 14:22] o focus por Tag Manager.
[14:22 - 14:23] Então, você pode pegar
[14:23 - 14:24] por padrão de URL,
[14:25 - 14:26] ah, quando for blog,
[14:26 - 14:27] eu vou mostrar esse focus.
[14:27 - 14:28] Quando for a home,
[14:29 - 14:30] eu vou mostrar outro focus.
[14:30 - 14:32] Se for na minha
[14:32 - 14:34] página de contato,
[14:34 - 14:35] eu vou mostrar um chat,
[14:36 - 14:36] né?
[14:36 - 14:37] Do HubSpot, por exemplo.
[14:37 - 14:38] Então, tem como a gente
[14:38 - 14:39] injetar scripts
[14:39 - 14:40] para o Tag Manager, né?
[14:41 - 14:42] cada página,
[14:42 - 14:43] cada grupo de páginas ali,
[14:43 - 14:44] você poder utilizar
[14:44 - 14:45] uma estratégia diferente.
[14:46 - 14:47] O focus do malte também é legal,
[14:48 - 14:49] porque ele não é só um formulário.
[14:50 - 14:51] Existem outros tipos de focos,
[14:52 - 14:53] o que também é legal, né?
[14:54 - 14:55] Mas, mas pensa, tá, gente?
[14:55 - 14:57] Assim, eu tive essa experiência,
[14:57 - 14:59] inclusive, um dos motivos
[14:59 - 14:59] de colocar no curso
[14:59 - 15:02] para vocês o Clarity
[15:02 - 15:04] é para que a gente possa ali
[15:04 - 15:08] acompanhar e ver, né?
[15:08 - 15:11] Como é que as pessoas usam
[15:11 - 15:12] o seu site, né?
[15:12 - 15:14] Como que os elementos
[15:14 - 15:15] que você colocou na tela,
[15:15 - 15:17] como que elas reagem a eles, né?
[15:17 - 15:18] E eu percebi que o focus,
[15:18 - 15:18] no meu caso,
[15:19 - 15:19] para o meu público,
[15:20 - 15:21] acho que por ser um público
[15:21 - 15:22] de marketing,
[15:23 - 15:24] ele sabe que aquilo ali
[15:24 - 15:24] é um pop-up,
[15:24 - 15:26] ele já vai lá e já fecha, né?
[15:26 - 15:27] Talvez o público de vocês,
[15:27 - 15:28] que não seja um público
[15:28 - 15:29] de marketing,
[15:29 - 15:30] tenha algum outro comportamento.
[15:31 - 15:32] É bom usar o Clarity
[15:32 - 15:33] para você ver lá, né?
[15:33 - 15:34] Para não cair,
[15:34 - 15:35] não estou caindo
[15:35 - 15:36] nos contos aí, né?
[15:36 - 15:38] de lendas, né?
[15:38 - 15:38] De mitos, né?
[15:38 - 15:39] Falar assim,
[15:39 - 15:39] ah, não, ó,
[15:39 - 15:40] isso aqui nunca é bom,
[15:40 - 15:41] isso aqui nunca é ruim.
[15:42 - 15:43] Vai na prática lá e vê
[15:43 - 15:44] como é que funciona, né?
[15:44 - 15:45] O Clarity é bom
[15:45 - 15:45] porque ele vai te mostrar
[15:45 - 15:46] isso daí.
[15:47 - 15:48] Mas ficar atento, tá, pessoal?
[15:48 - 15:50] Em relação aqui ao pop-up.
[15:50 - 15:51] Alguém tem alguma pergunta,
[15:51 - 15:52] algum comentário,
[15:53 - 15:54] algo a dizer sobre pop-ups?
[15:55 - 15:56] O custódio aí,
[15:56 - 15:57] que falou que odeia pop-up.
[15:57 - 15:58] E aí, custódio?
[15:58 - 15:59] Tem que pôr mais amor
[15:59 - 16:00] no coração, custódio.
[16:03 - 16:04] Pop-up também não é tão ruim assim, né?
[16:06 - 16:08] É ruimzinho só, vamos lá.
[16:09 - 16:09] Pessoal,
[16:10 - 16:11] aqui no Maltic,
[16:11 - 16:12] então quando eu carrego aqui
[16:12 - 16:13] o Focus, né?
[16:13 - 16:15] O Maltic tem esse recurso aqui.
[16:16 - 16:17] Ah, Luiz, eu vou colocar
[16:17 - 16:18] no meu blog aqui,
[16:18 - 16:19] eu vou deixar um formulário,
[16:20 - 16:21] mas eu vou chamar um pop-up também.
[16:22 - 16:22] Então, o que acontece?
[16:22 - 16:23] Eu vou vir aqui no botão novo
[16:23 - 16:26] e eu tenho aqui
[16:26 - 16:27] as mesmas opções
[16:27 - 16:28] que eu tenho no formulário,
[16:29 - 16:30] por exemplo, no ativo, né?
[16:30 - 16:31] Você vai sempre dar um nome
[16:31 - 16:32] para o seu pop-up.
[16:32 - 16:34] Então, por exemplo, né?
[16:35 - 16:38] Call to Action da Home,
[16:38 - 16:38] por exemplo.
[16:39 - 16:41] Então, esse pop-up aqui,
[16:41 - 16:43] esse Focus aqui,
[16:44 - 16:45] eu vou colocar na minha Home,
[16:45 - 16:46] por exemplo,
[16:46 - 16:47] através ali do Elementor,
[16:48 - 16:49] colocando o componente lá
[16:49 - 16:50] do Elementor,
[16:50 - 16:51] ou então através mesmo aí
[16:51 - 16:53] de um Tag Manager.
[16:54 - 16:54] Uma descrição,
[16:54 - 16:57] recomendo que vocês coloquem
[16:57 - 16:58] descrição, né?
[16:59 - 17:02] Aparece para todos os usuários
[17:02 - 17:04] na Home.
[17:07 - 17:10] Quem tem um site bilíngue, né?
[17:10 - 17:12] Também é legal trabalhar com isso daqui.
[17:12 - 17:13] Você pode criar um call to action
[17:13 - 17:14] em português,
[17:14 - 17:15] ou em inglês, tudo, né?
[17:15 - 17:16] E aqui, ó,
[17:16 - 17:19] no Maltic 4,
[17:20 - 17:22] eles consertaram esse problema aqui.
[17:22 - 17:23] No Maltic 3,
[17:23 - 17:24] no Maltic 2,
[17:25 - 17:28] ele dá uns bugsinho ainda, né?
[17:28 - 17:30] Aqui no 4, às vezes, dá também.
[17:30 - 17:31] O que o Maltic vai fazer?
[17:31 - 17:32] Ele vai carregar
[17:32 - 17:33] um frame aqui do meu site
[17:33 - 17:35] e vai colocar o Focus
[17:35 - 17:36] para eu ver como é que fica, né?
[17:37 - 17:39] Só que por ter um SSL aqui, ó,
[17:39 - 17:40] nem sempre dá, gente.
[17:41 - 17:42] Então, se no seu Maltic aí
[17:42 - 17:43] não carregar,
[17:43 - 17:45] entenda que isso aí acontece mesmo, né?
[17:46 - 17:48] É um bugzinho do Maltic aí.
[17:48 - 17:49] No Maltic 4,
[17:49 - 17:51] eu percebi que ficou um pouco mais estável, né?
[17:52 - 17:53] Pelo menos nos...
[17:53 - 17:56] nos Focus que eu abri aqui,
[17:56 - 17:57] eles estavam todos funcionando.
[17:58 - 17:59] Então, você pode vir aqui
[17:59 - 18:00] e pôr uma página específica
[18:00 - 18:01] só para poder ter um preview
[18:01 - 18:02] e ver como é que vai ficar
[18:02 - 18:04] o seu Focus ali na página.
[18:06 - 18:07] A gente conversou ontem,
[18:07 - 18:09] ontem, em relação aos ativos,
[18:09 - 18:09] né?
[18:10 - 18:11] Sobre aqui, categoria, né?
[18:11 - 18:13] Então, é sempre bom você vir
[18:13 - 18:14] e criar uma categoria,
[18:15 - 18:16] uma categoria Call to Actions,
[18:16 - 18:17] por exemplo,
[18:18 - 18:21] ou uma campanha de marketing, né?
[18:21 - 18:23] Você criar lá a campanha de inverno
[18:23 - 18:24] e aí você cria a categoria
[18:24 - 18:25] campanha de inverno
[18:25 - 18:26] e fala assim,
[18:26 - 18:27] ó, esse Focus aqui
[18:27 - 18:29] tem a T do inverno, né?
[18:29 - 18:30] Você usa lá,
[18:30 - 18:31] olha, nesse inverno
[18:31 - 18:32] vamos aquecer o IP,
[18:33 - 18:33] fazer umas coisas
[18:33 - 18:35] desse sentido assim, né?
[18:35 - 18:36] Então, você vai...
[18:36 - 18:38] É sempre bom categorizar, gente, né?
[18:39 - 18:40] Lembrando que do mesmo modo
[18:40 - 18:41] que a gente falou ontem,
[18:41 - 18:41] do ativo, né?
[18:42 - 18:44] Eu tenho uma tabela
[18:44 - 18:44] no banco de dados
[18:44 - 18:46] onde eu vou salvar os ativos
[18:46 - 18:46] e uma tabela
[18:46 - 18:47] onde eu vou salvar
[18:47 - 18:48] os...
[18:48 - 18:49] os...
[18:49 - 18:52] os downloads
[18:52 - 18:53] que as pessoas fazem, né?
[18:54 - 18:55] Mesma coisa com o Focus.
[18:55 - 18:56] Eu vou salvar o Focus
[18:56 - 18:57] numa tabela
[18:57 - 18:58] e eu vou ter depois
[18:58 - 18:59] o que eles chamam
[18:59 - 19:00] de Form Submissions, né?
[19:00 - 19:02] Que são as interações
[19:02 - 19:03] das pessoas
[19:03 - 19:04] através dos Focus
[19:04 - 19:05] e dos formulários, né?
[19:06 - 19:07] Então, lá no Metabase,
[19:07 - 19:08] quando eu for filtrar
[19:08 - 19:08] no Metabase,
[19:09 - 19:10] eu posso vir aqui
[19:10 - 19:10] e filtrar
[19:10 - 19:12] pelo Focus específico
[19:12 - 19:14] ou por uma categoria específica.
[19:14 - 19:15] Então, sempre que a gente
[19:15 - 19:16] vai montar uma coisa
[19:16 - 19:17] no Maltic,
[19:17 - 19:19] é sempre bom categorizar
[19:19 - 19:20] porque lá na frente,
[19:20 - 19:21] quando a gente for usar
[19:21 - 19:21] o Metabase,
[19:21 - 19:22] que é um sistema
[19:22 - 19:23] super completo
[19:23 - 19:24] para poder montar relatório,
[19:25 - 19:25] isso aqui faz
[19:25 - 19:27] toda a diferença, né?
[19:27 - 19:29] Então, é sempre bom
[19:29 - 19:29] categorizar, tá, gente?
[19:29 - 19:31] Não é obrigatório,
[19:31 - 19:32] mas é uma boa prática
[19:32 - 19:32] a seguir, né?
[19:33 - 19:34] Quem quer ir
[19:34 - 19:35] otimizar o trabalho,
[19:36 - 19:38] é uma técnica interessante
[19:38 - 19:39] você fazer isso daí, né?
[19:39 - 19:40] Categorize suas coisas.
[19:41 - 19:42] O Focus, pessoal,
[19:42 - 19:44] ele segue a mesma regra
[19:44 - 19:44] do formulário
[19:44 - 19:45] que a gente comentou ontem.
[19:46 - 19:47] Se está publicado,
[19:47 - 19:48] ele vai aparecer.
[19:49 - 19:49] Então, imagina que você
[19:49 - 19:50] vai lá e coloca
[19:50 - 19:51] o script do Focus
[19:51 - 19:51] no seu site.
[19:52 - 19:53] Se tiver não aqui,
[19:53 - 19:53] por exemplo,
[19:54 - 19:55] mesmo com o script
[19:55 - 19:55] no site,
[19:55 - 19:57] ele não vai aparecer
[19:57 - 19:57] para as pessoas.
[19:58 - 19:59] A hora que eu marcar
[19:59 - 19:59] assim aqui,
[19:59 - 20:01] aí sim ele vai ser
[20:01 - 20:02] exibido para as pessoas.
[20:03 - 20:04] E eu posso vir aqui
[20:04 - 20:04] e agendar.
[20:06 - 20:06] Então, imagino que eu falo
[20:06 - 20:07] para vocês assim,
[20:07 - 20:08] nossa, gente, olha,
[20:08 - 20:09] por exemplo, né?
[20:09 - 20:10] Vou fazer uma live
[20:10 - 20:11] às 4 horas da tarde
[20:11 - 20:14] e no dia da live,
[20:14 - 20:16] ao invés de eu pedir
[20:16 - 20:17] ali para as pessoas
[20:17 - 20:19] preencherem um formulário,
[20:19 - 20:20] por exemplo,
[20:20 - 20:21] eu já posso até
[20:21 - 20:22] dar o link direto
[20:22 - 20:22] para elas.
[20:22 - 20:24] Então, eu posso colocar
[20:24 - 20:25] um Focus no meu site
[20:25 - 20:26] só escrevendo,
[20:26 - 20:28] olha, hoje às 14 horas,
[20:28 - 20:29] às 16 horas,
[20:29 - 20:31] temos uma live aí,
[20:31 - 20:31] por exemplo.
[20:32 - 20:33] Então, eu posso agendar
[20:33 - 20:34] para que esse Focus
[20:34 - 20:36] apareça às 8 da manhã
[20:36 - 20:37] e desapareça
[20:37 - 20:39] às 18 horas,
[20:39 - 20:39] por exemplo.
[20:40 - 20:41] Quem entrar no site
[20:41 - 20:42] durante a live
[20:42 - 20:43] também vai ver o link,
[20:43 - 20:45] mas até às 18 horas
[20:45 - 20:45] eu já acabei ela.
[20:46 - 20:46] Então, às 18 horas
[20:46 - 20:47] eu quero que não apareça mais,
[20:47 - 20:48] porque eu vou ter que
[20:48 - 20:49] processar o vídeo,
[20:49 - 20:50] subir,
[20:50 - 20:51] então eu não quero
[20:51 - 20:52] que ninguém clique ali mesmo, né?
[20:52 - 20:53] Então,
[20:53 - 20:54] é um recurso legal, né?
[20:55 - 20:57] O que eu falei para vocês, né?
[20:57 - 20:58] O pop-up,
[20:58 - 20:59] que é um formulário,
[21:00 - 21:01] ele é um problema maior,
[21:01 - 21:02] mas vocês vão ver aqui
[21:02 - 21:03] que o Maltic
[21:03 - 21:04] te dá outras opções
[21:04 - 21:05] em forma de um pop-up,
[21:06 - 21:06] que aí elas são
[21:06 - 21:08] mais interessantes,
[21:08 - 21:09] são menos invasivas, né?
[21:09 - 21:10] Para o uso do usuário ali
[21:10 - 21:12] e são mais interessantes também.
[21:13 - 21:14] Mas é bom ter isso aqui, tá, gente?
[21:14 - 21:16] Isso aqui é um quebra-galho enorme
[21:16 - 21:17] para quem vai usar um pop-up,
[21:18 - 21:19] para quem quer fazer alguma coisa
[21:19 - 21:21] que tem um prazo de validade,
[21:21 - 21:22] é interessante isso daqui, tá?
[21:24 - 21:25] Alguma pergunta aqui, pessoal,
[21:25 - 21:27] em relação à categoria,
[21:27 - 21:28] ao publicado?
[21:29 - 21:29] Tudo certinho?
[21:31 - 21:33] Ontem a gente conversou
[21:33 - 21:34] sobre UTM também
[21:34 - 21:35] um pouco na aula, né?
[21:35 - 21:36] E aqui, ó,
[21:37 - 21:39] eu posso especificar as UTMs.
[21:40 - 21:42] Então, a pessoa acessou a minha página, né?
[21:43 - 21:43] A hora que ela,
[21:43 - 21:45] se ela converter através do foco,
[21:45 - 21:46] imagina que esse foco
[21:46 - 21:47] tem um link,
[21:47 - 21:47] ele não é um formulário,
[21:47 - 21:48] tem um link.
[21:49 - 21:50] A hora que a pessoa clicar nesse link,
[21:50 - 21:53] o Maltic vai aplicar as UTMs nele, né?
[21:53 - 21:54] Para encaminhar para o meu próprio site
[21:54 - 21:56] ou para encaminhar em algum lugar.
[21:57 - 21:58] Então, é uma maneira que você tem
[21:58 - 21:59] de marcar aí
[21:59 - 22:02] os itens do foco também.
[22:02 - 22:03] Até porque, às vezes,
[22:03 - 22:04] você pode pegar esse foco seu
[22:04 - 22:06] e colocar aí no site de um terceiro,
[22:06 - 22:06] por exemplo.
[22:07 - 22:08] Então, imagina que eu fiz uma parceria
[22:08 - 22:09] com o custódio aqui
[22:09 - 22:10] e fazia custódio.
[22:10 - 22:12] Olha, essa semana que eu vou lançar
[22:12 - 22:13] aqui a Universidade de Maltic,
[22:14 - 22:14] por exemplo,
[22:15 - 22:16] vamos fazer uma troca aí, ó.
[22:16 - 22:19] Você coloca no seu site
[22:19 - 22:20] aí esse bannerzinho meu aqui.
[22:20 - 22:23] O foco tem alguns bannerzinhos, né?
[22:23 - 22:24] E aí é legal,
[22:24 - 22:25] porque eu falei para vocês, né?
[22:25 - 22:27] Eu controlo aqui as UTMs
[22:27 - 22:28] que eu quero, né?
[22:28 - 22:29] Porque senão,
[22:29 - 22:30] depende do que o custódio
[22:30 - 22:32] salve certinho
[22:32 - 22:34] as URLs lá para mim, né?
[22:34 - 22:35] As UTMs para mim.
[22:35 - 22:36] Então, aqui vocês vão ter
[22:36 - 22:37] até um pouco mais
[22:37 - 22:41] de flexibilidade, né?
[22:41 - 22:42] Vamos dizer assim.
[22:42 - 22:43] Então, quem for usar o TM aqui
[22:43 - 22:44] é legal.
[22:44 - 22:45] Principalmente se você for
[22:45 - 22:46] utilizar o Fox
[22:46 - 22:48] em algum outro sistema
[22:48 - 22:49] que você tenha, né?
[22:50 - 22:51] Certinho aqui, pessoal?
[22:51 - 22:51] Também?
[22:51 - 22:52] Alguma dúvida aqui?
[22:52 - 22:52] Posso continuar?
[22:55 - 22:55] Então, beleza.
[22:56 - 22:58] Aí vamos abrir para o construtor, né?
[22:59 - 22:59] Vamos ver se você vai conseguir
[22:59 - 23:00] carregar o meu site.
[23:00 - 23:00] Carregou, ó.
[23:01 - 23:02] Então, beleza.
[23:02 - 23:04] Então, passou no teste aí
[23:04 - 23:05] o Maltic 4.4, né?
[23:06 - 23:07] Então, ele pede lá
[23:07 - 23:08] o endereço do site
[23:08 - 23:09] para que ele possa exibir aqui, né?
[23:10 - 23:11] Tem até um botãozinho aqui
[23:11 - 23:12] de mobile, aqui tudo, né?
[23:12 - 23:14] Mas...
[23:14 - 23:15] Então, aqui eu tenho a home
[23:15 - 23:15] do meu site.
[23:15 - 23:16] Ele só tira...
[23:16 - 23:17] Praticamente, ele vai tirar
[23:17 - 23:17] um print lá da home
[23:17 - 23:18] do meu site
[23:18 - 23:19] e vai exibir aqui para mim.
[23:20 - 23:21] É basicamente o que ele faz
[23:21 - 23:21] mesmo aqui.
[23:21 - 23:22] Com esse daqui, né?
[23:23 - 23:23] E aí, pessoal?
[23:23 - 23:24] O foco é o seguinte.
[23:25 - 23:25] O Maltic pergunta...
[23:26 - 23:28] Qual deve ser o objetivo?
[23:29 - 23:31] Qual que é o foco desse Focus?
[23:31 - 23:33] Qual que é o objetivo desse Focus?
[23:34 - 23:35] Coletar dados.
[23:35 - 23:37] Ou seja, eu vou exibir um formulário.
[23:38 - 23:40] Exibir uma notificação qualquer
[23:40 - 23:42] ou enfatizar um link.
[23:43 - 23:44] A gente conversou com vocês aqui
[23:44 - 23:45] sobre os pop-ups, né?
[23:46 - 23:49] No sentido de você coletar dados.
[23:50 - 23:51] Os outros dois aqui, ó.
[23:51 - 23:52] Eu já acho ok.
[23:52 - 23:55] Até ok é usar o Focus mesmo, né?
[23:55 - 23:57] Ah, Luiz, eu posso ouvir no Elementor, irmão?
[23:57 - 23:57] Tá?
[23:57 - 23:58] Pode também.
[23:58 - 23:58] Não tem problema não.
[23:59 - 24:00] Mas aqui é um recurso legal
[24:00 - 24:01] que o seu marketing vai ter.
[24:02 - 24:03] Tem essas questões aqui
[24:03 - 24:03] de você pôr para exibir
[24:03 - 24:05] num horário específico,
[24:05 - 24:06] tirar num horário específico,
[24:07 - 24:08] marcar as UTMs, né?
[24:09 - 24:10] Fica registrando ali
[24:10 - 24:11] no tempo do contato
[24:11 - 24:12] que interagiu com isso daqui.
[24:13 - 24:15] Então, você vai ter um pouco mais de...
[24:15 - 24:17] Apesar de não ser visualmente
[24:17 - 24:17] tão bonito,
[24:18 - 24:19] tem a sua praticidade, né?
[24:19 - 24:21] Você usar aqui a notificação
[24:21 - 24:22] e o link.
[24:23 - 24:24] Coletar dados,
[24:25 - 24:26] aí entra naquela questão
[24:26 - 24:27] que a gente conversou
[24:27 - 24:28] no começo aqui, né?
[24:28 - 24:30] De usar com muita cautela, tá, gente?
[24:30 - 24:31] Porque a web hoje
[24:31 - 24:33] ela está virando
[24:33 - 24:34] contra isso daqui, né?
[24:35 - 24:37] A gente está num outro momento aí
[24:37 - 24:38] da...
[24:38 - 24:39] Uma outra vibe, né?
[24:39 - 24:40] Da web.
[24:41 - 24:42] Aí, pessoal,
[24:42 - 24:43] o que ele pergunta aqui, ó?
[24:43 - 24:44] Você quer pôr uma animação?
[24:44 - 24:45] O que é animação?
[24:45 - 24:47] É só aquele efeito de subir.
[24:47 - 24:48] Porque se você marcar
[24:48 - 24:49] como não animação,
[24:49 - 24:52] ele simplesmente aparece na tela.
[24:52 - 24:53] Um pop-up,
[24:53 - 24:54] uma notificação.
[24:54 - 24:56] Então, fica mais bonitinho, né?
[24:56 - 24:57] Ele vai subir, assim,
[24:57 - 25:00] para exibir na tela, né?
[25:00 - 25:02] É só um frufru mesmo ali, né?
[25:03 - 25:04] Tem gente, é claro,
[25:04 - 25:06] que trabalha com um público
[25:06 - 25:07] que tem epilepsia,
[25:07 - 25:09] então ele não pode ter muita animação.
[25:10 - 25:10] Beleza, né?
[25:10 - 25:11] Então, o Maltico pergunta
[25:11 - 25:12] por questão, assim,
[25:12 - 25:14] de compatibilidade
[25:14 - 25:16] com alguns públicos mesmo, né?
[25:16 - 25:17] Mas, geralmente,
[25:17 - 25:18] eu vou deixar animado
[25:18 - 25:19] para ele poder aparecer
[25:19 - 25:20] bonitinho aqui, ó.
[25:21 - 25:22] Aí, o Maltico pergunta
[25:22 - 25:24] quando engajar?
[25:24 - 25:24] Ou seja,
[25:24 - 25:25] quando que ele vai aparecer?
[25:26 - 25:27] Olha só que legal
[25:27 - 25:27] que é esse daqui, ó.
[25:28 - 25:29] Assim que a pessoa
[25:29 - 25:30] chegar na página,
[25:31 - 25:31] esse aqui não é legal
[25:31 - 25:32] porque vai ser...
[25:32 - 25:33] Lembra do fluxo?
[25:34 - 25:35] O fluxo do usuário?
[25:35 - 25:37] Assim que a pessoa
[25:37 - 25:38] entrar na página,
[25:39 - 25:40] ela vai no instinto,
[25:40 - 25:42] ela taca a mão no mouse ainda.
[25:42 - 25:44] Ela vai clicar no X.
[25:44 - 25:44] Ela vai fechar
[25:44 - 25:45] o seu pop-up.
[25:46 - 25:46] Então, a chance
[25:46 - 25:48] de você não conseguir
[25:48 - 25:49] ali naquela hora,
[25:49 - 25:50] ela não leu nada ainda.
[25:50 - 25:52] Ela descobriu você
[25:52 - 25:53] agora no Google,
[25:53 - 25:54] entrou na sua home,
[25:54 - 25:55] você já jogou
[25:55 - 25:56] um pop-up na cara dela.
[25:56 - 25:57] A chance de dar certo
[25:57 - 25:59] é pequena.
[26:00 - 26:01] Deixa ela rolar a página.
[26:02 - 26:03] Deixa ela consumir
[26:03 - 26:03] o conteúdo.
[26:04 - 26:04] Ah, Luiz,
[26:04 - 26:05] é um vídeo.
[26:05 - 26:06] Deixa ela assistir
[26:06 - 26:06] um pouco do vídeo.
[26:07 - 26:08] É um artigo mesmo.
[26:08 - 26:08] Então, deixa ela ir
[26:08 - 26:09] pelo menos até o final
[26:09 - 26:10] da página, né?
[26:10 - 26:11] Antes de você converter
[26:11 - 26:12] para dar a chance
[26:12 - 26:14] da pessoa obter
[26:14 - 26:15] o que ela precisa
[26:15 - 26:17] antes de você
[26:17 - 26:17] interferir,
[26:18 - 26:18] interromper ela
[26:18 - 26:20] e exibir o seu pop-up, né?
[26:21 - 26:22] Então, aqui, por exemplo,
[26:22 - 26:24] a chegada,
[26:24 - 26:26] a pessoa carregou a página,
[26:26 - 26:28] e aí você põe aqui,
[26:28 - 26:29] eu vou esperar
[26:29 - 26:31] até 30 segundos
[26:31 - 26:32] para poder exibir.
[26:33 - 26:34] Então, a pessoa entrou,
[26:34 - 26:35] se eu marcar zero,
[26:35 - 26:36] marcar um aqui,
[26:36 - 26:36] por exemplo,
[26:36 - 26:38] o cara entrou na minha página
[26:38 - 26:39] e apareceu o foco para ele.
[26:41 - 26:42] Depois, vamos ver
[26:42 - 26:44] no Clarity, né?
[26:44 - 26:45] Vocês vão ter a opção
[26:45 - 26:47] de ter o Clarity de vocês aí.
[26:47 - 26:49] Vamos ver como é que fica, né?
[26:49 - 26:49] Mas, geralmente,
[26:49 - 26:50] não vai dar errado.
[26:51 - 26:51] Ah, Luiz,
[26:51 - 26:52] eu vou esperar 10 segundos.
[26:54 - 26:54] E aqui, pessoal,
[26:54 - 26:56] é uma outra coisa também
[26:56 - 26:57] que é importante vocês terem
[26:57 - 26:59] no Clarity também, né?
[26:59 - 26:59] Ele se conecta
[26:59 - 27:00] ao Google Analytics.
[27:01 - 27:02] Até vi no grupo ali hoje,
[27:03 - 27:04] entre ontem e hoje,
[27:05 - 27:06] o pessoal comentando, né?
[27:06 - 27:06] Sobre o Matomo,
[27:07 - 27:08] eu estou estudando muito o Matomo,
[27:09 - 27:09] o Google Analytics,
[27:09 - 27:10] existem outros aí, né?
[27:12 - 27:12] Que é o quê?
[27:12 - 27:13] É você saber
[27:13 - 27:14] quanto tempo as pessoas
[27:14 - 27:15] ficam na sua página, né?
[27:16 - 27:17] Então, se você escreve
[27:17 - 27:18] um textão
[27:18 - 27:19] e as pessoas ficam
[27:19 - 27:21] 8 segundos na página,
[27:21 - 27:22] elas não estão lendo
[27:22 - 27:24] o seu textão, né?
[27:24 - 27:24] Então, aqui,
[27:24 - 27:26] você vai colocar um...
[27:26 - 27:27] Olha aí a média, né?
[27:27 - 27:28] Luiz, em média,
[27:28 - 27:29] as pessoas ficam
[27:29 - 27:29] no meu site
[27:29 - 27:31] 20 segundos, né?
[27:32 - 27:34] Então, se você for 40 aqui,
[27:34 - 27:35] a maioria das pessoas
[27:35 - 27:36] não vão nem ver
[27:36 - 27:37] esse pop-up, né?
[27:37 - 27:38] Elas já saíram
[27:38 - 27:39] antes do pop-up aparecer.
[27:40 - 27:40] Então, é bom
[27:40 - 27:42] ter isso aqui em mente, né?
[27:43 - 27:44] Aí, ó,
[27:44 - 27:45] o Malti que pergunta também,
[27:46 - 27:47] com que frequência
[27:47 - 27:49] você quer interromper a pessoa?
[27:50 - 27:51] Você vai falar assim,
[27:51 - 27:51] ó,
[27:51 - 27:52] ó,
[27:52 - 27:53] em todas as páginas,
[27:53 - 27:53] ou seja,
[27:54 - 27:55] ela abriu a minha home,
[27:55 - 27:56] apareceu o Fox,
[27:56 - 27:57] ela fechou o Fox.
[27:58 - 28:00] Ela foi pra página de contato,
[28:00 - 28:01] vai aparecer o Fox pra ela.
[28:02 - 28:03] Ela foi pro blog,
[28:03 - 28:05] vai aparecer o Fox pra ela.
[28:05 - 28:05] Então, você vai
[28:05 - 28:07] interromper a pessoa
[28:07 - 28:08] em todas as páginas.
[28:09 - 28:09] Ou,
[28:09 - 28:11] uma vez por sessão, né?
[28:11 - 28:11] A gente conversou
[28:11 - 28:12] sobre sessão aqui, né?
[28:13 - 28:14] A sessão do Malti,
[28:14 - 28:15] que dura o dia aí.
[28:15 - 28:16] Então, por menos uma vez
[28:16 - 28:17] por dia aqui,
[28:18 - 28:18] ele vai,
[28:19 - 28:20] ele vai,
[28:21 - 28:23] se a sessão da pessoa
[28:23 - 28:24] durar um dia, né?
[28:24 - 28:24] Se a pessoa
[28:24 - 28:26] acessar dispositivos
[28:26 - 28:26] diferentes,
[28:27 - 28:28] ou mudou rede,
[28:28 - 28:29] ou mudou alguma coisa,
[28:30 - 28:31] aí é uma sessão nova, né?
[28:31 - 28:31] Então,
[28:31 - 28:33] talvez você pegue a pessoa
[28:33 - 28:34] até duas vezes por dia aí
[28:34 - 28:35] pra exibir o Fox pra ela.
[28:35 - 28:37] Mas vai exibir bem menos,
[28:37 - 28:38] vai interromper bem menos.
[28:38 - 28:39] Começa a ficar
[28:39 - 28:40] um pouco interessante, né?
[28:41 - 28:41] Até mesmo
[28:41 - 28:42] pra exibir um formulário, né?
[28:42 - 28:43] Vamos dizer assim.
[28:44 - 28:45] Ou a cada dois minutos,
[28:45 - 28:46] ou a cada quinze minutos,
[28:47 - 28:48] ou uma vez por hora, né?
[28:48 - 28:49] Então,
[28:49 - 28:51] eu abri agora aqui,
[28:51 - 28:51] naveguei,
[28:52 - 28:53] e continuei.
[28:54 - 28:55] Daqui a uma hora,
[28:55 - 28:56] se eu continuar navegando,
[28:56 - 28:57] se eu sair daqui a uma hora,
[28:57 - 28:58] se eu voltar nele
[28:58 - 28:59] mais tarde,
[28:59 - 29:00] aí ele aparece de novo, né?
[29:01 - 29:02] Depois dessa uma hora aí.
[29:02 - 29:03] Então,
[29:03 - 29:04] vocês têm aqui a opção
[29:04 - 29:05] de poder,
[29:05 - 29:06] se for usar, né?
[29:06 - 29:07] Eu recomendo que vocês
[29:07 - 29:08] coloquem uma vez por sessão,
[29:08 - 29:09] pelo menos,
[29:09 - 29:11] pra poder aparecer menos, né?
[29:12 - 29:12] Então,
[29:13 - 29:13] muito interessante.
[29:13 - 29:14] O que é isso daqui, ó?
[29:15 - 29:16] parar de engajar
[29:16 - 29:17] depois da conversão.
[29:17 - 29:18] Ou seja,
[29:18 - 29:19] a pessoa interagiu
[29:19 - 29:19] com o seu focus,
[29:20 - 29:21] então para de mostrar
[29:21 - 29:22] esse focus aqui pra ela.
[29:23 - 29:23] Ah, Luiz,
[29:24 - 29:26] é um focus de newsletter, né?
[29:27 - 29:29] E a pessoa preencheu a newsletter.
[29:29 - 29:31] Enquanto o seu cookie
[29:31 - 29:33] estiver ativo ali,
[29:33 - 29:35] e o Maltic conseguir
[29:35 - 29:36] identificar essa pessoa
[29:36 - 29:37] ao longo do tempo aí,
[29:37 - 29:38] o Maltic não mostra
[29:38 - 29:40] mais esse focus pra ela.
[29:40 - 29:41] Então,
[29:41 - 29:42] é um recurso legal, né?
[29:42 - 29:43] É claro que se a pessoa
[29:43 - 29:44] navegar de anônimo,
[29:45 - 29:45] ou, enfim,
[29:46 - 29:47] aí vai aparecer, né?
[29:47 - 29:48] O Maltic vai perder
[29:48 - 29:49] ali o traqueamento dela, né?
[29:50 - 29:51] E vai parar de mostrar.
[29:52 - 29:54] Mas aí vai passar a mostrar, né?
[29:54 - 29:55] Então é importante
[29:55 - 29:56] ter essa noção também, tá, gente?
[29:57 - 29:57] Pessoal,
[29:57 - 29:59] pegaram aqui essa parte do focus?
[29:59 - 30:00] Essas opções aqui?
[30:00 - 30:01] Tá ok pra vocês?
[30:01 - 30:01] Tá?
[30:03 - 30:05] Aqui, ó,
[30:05 - 30:06] eu também tenho
[30:06 - 30:07] mais outras opções, né?
[30:08 - 30:09] Depois de rolar um pouco
[30:09 - 30:11] a página, né?
[30:11 - 30:12] Depois de rolar a página
[30:12 - 30:13] até o meio,
[30:14 - 30:16] depois de rolar a página
[30:16 - 30:16] até o fim,
[30:17 - 30:18] então a pessoa tem que
[30:18 - 30:19] até o final da sua página
[30:19 - 30:21] pra daí engatar o focus
[30:21 - 30:22] pra ela, né?
[30:22 - 30:23] E o visitante
[30:23 - 30:25] tem a intenção de sair,
[30:25 - 30:26] que é aquele clássico
[30:26 - 30:27] movimentar aqui
[30:27 - 30:28] o mouse pra cima.
[30:28 - 30:29] Você movimenta aqui
[30:29 - 30:30] o navegador
[30:30 - 30:32] em forma pro JavaScript, né?
[30:32 - 30:32] Que a pessoa tá
[30:32 - 30:34] tá próximo,
[30:34 - 30:35] tá fora do Canva
[30:35 - 30:35] aqui já, né?
[30:35 - 30:36] Indo pro X lá,
[30:36 - 30:37] indo pra
[30:37 - 30:39] indo pra forca ali,
[30:39 - 30:41] aí ele aparece, né?
[30:41 - 30:41] Então você tem
[30:41 - 30:42] essas opções aqui, tá, gente?
[30:43 - 30:43] Quando a pessoa
[30:43 - 30:44] chegar na página,
[30:44 - 30:45] se ela rolar um pouco
[30:45 - 30:46] a página
[30:46 - 30:47] ou se ela quiser
[30:47 - 30:48] sair da página.
[30:49 - 30:50] Beleza aqui, pessoal?
[30:50 - 30:50] Essa questão aqui
[30:50 - 30:51] de
[30:51 - 30:53] alguma dúvida aí?
[30:54 - 30:55] Tiago?
[30:56 - 30:57] Rose?
[30:58 - 30:58] Tudo tranquilo?
[30:58 - 31:03] Luiz.
[31:03 - 31:03] Oi.
[31:04 - 31:05] A dificuldade de você
[31:05 - 31:07] escolher essa opção aí
[31:07 - 31:08] quando a pessoa
[31:08 - 31:10] vai sair da página
[31:10 - 31:10] é que às vezes
[31:10 - 31:11] a pessoa só move
[31:11 - 31:12] o mouse pra cima,
[31:12 - 31:13] mas ela não necessariamente
[31:13 - 31:14] vai sair da página, né?
[31:15 - 31:16] Exatamente.
[31:16 - 31:17] Caso você tenha
[31:17 - 31:18] o menu ali, né?
[31:18 - 31:19] Site, por exemplo,
[31:20 - 31:20] que...
[31:20 - 31:21] É que assim, ó...
[31:21 - 31:22] Talvez ele pegue
[31:22 - 31:24] bem próximo do Canva,
[31:24 - 31:24] essa área que a gente
[31:24 - 31:25] chama de Canva, né?
[31:25 - 31:27] bem próximo do
[31:27 - 31:28] Viewport aqui, né?
[31:29 - 31:29] Agora,
[31:30 - 31:30] no meu caso aqui,
[31:31 - 31:31] por exemplo,
[31:31 - 31:32] tem o menu aqui em cima,
[31:32 - 31:33] talvez ele vá no menu
[31:33 - 31:34] e apareça pra ele,
[31:34 - 31:34] entendeu?
[31:35 - 31:36] Que é...
[31:36 - 31:38] Alguns também...
[31:38 - 31:38] Tem plugin
[31:38 - 31:39] que é um pouco mais avançado
[31:39 - 31:40] que ele fala
[31:40 - 31:41] quando o mouse
[31:41 - 31:42] sai dessa área aqui, ó.
[31:43 - 31:43] Então aí,
[31:44 - 31:44] durante a navegação
[31:44 - 31:45] ele não pega ainda,
[31:45 - 31:46] entendeu?
[31:46 - 31:47] Eu não sei se o mouse
[31:47 - 31:47] quer assim,
[31:47 - 31:48] se ele espera o mouse
[31:48 - 31:49] que...
[31:49 - 31:51] Onde acabar o branco aqui,
[31:51 - 31:53] o mouse chegou,
[31:53 - 31:54] onde acabou o branco,
[31:55 - 31:55] ele aciona,
[31:56 - 31:56] entendeu?
[31:56 - 31:58] Tem script que é assim,
[31:58 - 31:58] não sei se o mouse
[31:58 - 31:59] que ele vai usar
[31:59 - 32:00] uma porcentagem
[32:00 - 32:01] pequenininha aqui do fim
[32:01 - 32:03] ou se ele vai esperar
[32:03 - 32:04] mesmo ele sair, né?
[32:06 - 32:07] Mas é legal usar, né?
[32:07 - 32:08] Essa questão aqui, né?
[32:08 - 32:09] Você pode pôr um tempo
[32:09 - 32:09] aqui também, né?
[32:09 - 32:10] Então,
[32:10 - 32:12] depois aí de
[32:12 - 32:13] 20 segundos,
[32:14 - 32:15] se a pessoa for sair,
[32:15 - 32:16] aí aparece pra ela,
[32:16 - 32:16] entendeu?
[32:16 - 32:16] Não,
[32:16 - 32:17] pra não ser uma coisa
[32:17 - 32:18] imediata, né?
[32:18 - 32:18] Entendeu?
[32:22 - 32:22] Você ia perguntar
[32:22 - 32:23] mais alguma coisa?
[32:23 - 32:24] E no caso
[32:24 - 32:26] do dispositivo móvel,
[32:26 - 32:26] como é que funciona
[32:26 - 32:27] isso, Luiz?
[32:29 - 32:29] É,
[32:29 - 32:31] o dispositivo móvel,
[32:31 - 32:32] a questão de sair,
[32:32 - 32:34] eu acho que ele não pega, né?
[32:34 - 32:35] A questão do sair ali,
[32:36 - 32:36] ele vai ser mais
[32:36 - 32:37] a questão mesmo
[32:37 - 32:38] de você usar
[32:38 - 32:39] o de rolagem ali, né?
[32:39 - 32:40] Porque eu não sei,
[32:40 - 32:41] a não ser que você,
[32:41 - 32:42] ele pegue assim,
[32:42 - 32:43] o que eu falei, né?
[32:43 - 32:44] Se ele não pegar
[32:44 - 32:44] que saiu aqui,
[32:44 - 32:46] ele pegar uma porcentagem
[32:46 - 32:46] de toque,
[32:46 - 32:47] por exemplo,
[32:47 - 32:48] o clique e o toque
[32:48 - 32:48] é a mesma coisa.
[32:49 - 32:50] Você tocou
[32:50 - 32:51] ou clicou
[32:51 - 32:53] ou moveu assim,
[32:53 - 32:54] você moveu o seu dedo
[32:54 - 32:56] pra 10%
[32:56 - 32:57] do fim da página,
[32:57 - 32:59] do topo da página,
[32:59 - 33:00] aí ele aparece,
[33:00 - 33:00] entendeu?
[33:01 - 33:03] Mas deve ser algo
[33:03 - 33:03] desse tipo, né?
[33:04 - 33:05] Acho que no móvel
[33:05 - 33:06] é melhor você usar
[33:06 - 33:07] a questão
[33:07 - 33:09] da interação aqui, né?
[33:09 - 33:10] Se a pessoa pegou
[33:10 - 33:11] e rolou, né?
[33:13 - 33:13] Sim, sim,
[33:13 - 33:14] faz sentido.
[33:14 - 33:16] Acho que pros dois, né?
[33:18 - 33:18] Por isso que o topo
[33:18 - 33:19] também é legal
[33:19 - 33:19] esse tempo
[33:19 - 33:20] pra dar um tempo
[33:20 - 33:21] pra pessoa.
[33:21 - 33:21] Sabe por quê, Thiago?
[33:21 - 33:23] A ideia é não ter
[33:23 - 33:23] o call to action
[33:23 - 33:24] só ali, né?
[33:25 - 33:26] É você ter que
[33:26 - 33:26] ir na página também.
[33:27 - 33:27] Então imagina aqui,
[33:27 - 33:28] tem um botão aqui,
[33:29 - 33:30] agende um horário,
[33:30 - 33:31] eu posso exibir um focus
[33:31 - 33:32] pra mostrar esse link
[33:32 - 33:33] também pra ela.
[33:33 - 33:34] Então ela vai rolar
[33:34 - 33:35] isso daqui pra baixo,
[33:35 - 33:35] ela vai,
[33:36 - 33:37] esse botão vai sumir
[33:37 - 33:37] a tela pra ela, né?
[33:37 - 33:38] Ela vai rolar
[33:38 - 33:39] e aí lá embaixo
[33:39 - 33:40] eu reforço.
[33:40 - 33:41] Quando chegou no fim,
[33:41 - 33:42] eu posso mostrar
[33:42 - 33:43] um pop-up ali,
[33:43 - 33:44] ô fulano,
[33:44 - 33:45] quer agendar um horário
[33:45 - 33:45] comigo?
[33:46 - 33:46] Entendeu não?
[33:47 - 33:48] Ou tão preciso de ajuda,
[33:48 - 33:49] agende um horário comigo.
[33:50 - 33:51] A questão é você
[33:51 - 33:52] nunca depender
[33:52 - 33:53] de um call to action
[33:53 - 33:54] só, entendeu não?
[33:57 - 33:57] Entendi, sim,
[33:57 - 33:58] faz sentido.
[33:58 - 33:58] Eu vi que no site
[33:58 - 33:59] de vocês lá,
[33:59 - 34:00] vocês usam
[34:00 - 34:01] essa estratégia aí, né?
[34:02 - 34:02] Sim.
[34:04 - 34:04] Se eu não me engano,
[34:04 - 34:05] o RD esteja também
[34:05 - 34:06] no blog deles,
[34:06 - 34:07] antigamente, né?
[34:07 - 34:08] Faz tempo que eu não
[34:08 - 34:08] acesse o blog deles,
[34:09 - 34:09] eles tinham isso também.
[34:10 - 34:10] Sim.
[34:11 - 34:12] É porque aí,
[34:12 - 34:12] Tiago, assim,
[34:13 - 34:13] essa questão, assim,
[34:14 - 34:16] é você colocar no mundo
[34:16 - 34:18] e medir, né?
[34:18 - 34:19] Até então,
[34:19 - 34:20] a gente media
[34:20 - 34:22] pela conversão.
[34:23 - 34:23] Então,
[34:23 - 34:24] eu coloquei
[34:24 - 34:25] o call to action
[34:25 - 34:25] de horário,
[34:25 - 34:25] por exemplo,
[34:25 - 34:26] assim,
[34:26 - 34:26] graças a Deus
[34:26 - 34:27] meu horário
[34:27 - 34:27] tá lá pra frente
[34:27 - 34:28] do agendamento.
[34:29 - 34:31] Mas como que eu sei
[34:31 - 34:31] que tá bom?
[34:31 - 34:32] Porque eu sempre
[34:32 - 34:33] tenho horário
[34:33 - 34:33] na minha agenda
[34:33 - 34:34] agendado.
[34:34 - 34:35] essa que é a minha métrica,
[34:35 - 34:36] vamos dizer assim, né?
[34:36 - 34:37] Lá no clarity,
[34:37 - 34:38] você percebe
[34:38 - 34:40] se a pessoa
[34:40 - 34:41] passou o mouse
[34:41 - 34:41] por aqui
[34:41 - 34:42] ou se ela rolou
[34:42 - 34:43] muito rápido.
[34:43 - 34:44] Lá você percebe
[34:44 - 34:45] isso daí.
[34:45 - 34:46] Ele grava
[34:46 - 34:47] a pessoa interagindo.
[34:47 - 34:47] Então,
[34:47 - 34:48] você pega
[34:48 - 34:48] o seu tema
[34:48 - 34:49] às pessoas ali
[34:49 - 34:50] e vê como é
[34:50 - 34:51] que ela interagiu
[34:51 - 34:51] com isso daí, né?
[34:51 - 34:52] Então,
[34:52 - 34:52] você percebe,
[34:53 - 34:53] cara,
[34:53 - 34:53] que assim,
[34:53 - 34:54] apareceu o pop-up
[34:54 - 34:55] e é na hora,
[34:55 - 34:55] cara,
[34:55 - 34:56] na hora a pessoa
[34:56 - 34:56] vai lá e fecha
[34:56 - 34:58] esses pop-ups
[34:58 - 34:59] de formulário.
[34:59 - 35:00] Os pop-ups
[35:00 - 35:01] de link
[35:01 - 35:01] já tendem a ser
[35:01 - 35:02] um pouco diferente.
[35:03 - 35:04] Muitos sites também
[35:04 - 35:04] usam como se fosse
[35:04 - 35:05] um banner, né?
[35:05 - 35:05] Vamos dizer assim.
[35:06 - 35:07] Mas ele não
[35:07 - 35:08] incomoda tanto
[35:08 - 35:09] e ele não tá pedindo
[35:09 - 35:09] nada, né?
[35:10 - 35:11] Então,
[35:11 - 35:12] é diferente, né?
[35:12 - 35:14] É bom ficar atento.
[35:14 - 35:14] É bom colocar,
[35:15 - 35:15] testar, né?
[35:15 - 35:16] Testa e mede,
[35:16 - 35:17] entendeu?
[35:18 - 35:19] Sempre testar e medir.
[35:21 - 35:21] Pessoal,
[35:21 - 35:22] beleza?
[35:22 - 35:23] Beleza que,
[35:23 - 35:23] então,
[35:23 - 35:24] essa parte aqui?
[35:24 - 35:24] Eu vou pular
[35:24 - 35:25] essa parte aqui
[35:25 - 35:25] por enquanto,
[35:26 - 35:27] já que eu tô usando
[35:27 - 35:28] colher dados, né?
[35:28 - 35:30] Eu vou passar aqui
[35:30 - 35:30] pra gente continuar
[35:30 - 35:31] como se fosse
[35:31 - 35:32] eu fazer um formulário.
[35:32 - 35:33] Depois eu volto
[35:33 - 35:34] e faço a parte
[35:34 - 35:34] do link.
[35:35 - 35:36] Ô, Luiz.
[35:36 - 35:36] Oi.
[35:37 - 35:38] Você só pode
[35:38 - 35:40] colocar uma opção aí.
[35:41 - 35:41] Aqui?
[35:42 - 35:42] Só uma?
[35:42 - 35:43] 20 segundos
[35:43 - 35:44] na hora que for sair.
[35:45 - 35:46] Não coloca, né?
[35:46 - 35:47] Só uma.
[35:47 - 35:48] Só uma.
[35:50 - 35:51] Tá certo.
[35:54 - 35:55] Aí aqui, pessoal,
[35:55 - 35:56] vou continuar aqui, ó.
[35:56 - 35:58] O Malte que pergunta
[35:58 - 35:58] pra você assim, ó.
[35:59 - 35:59] Beleza, Luiz.
[35:59 - 36:01] Você quer exibir um formulário.
[36:01 - 36:03] Deixa eu pegar o formulário
[36:03 - 36:04] só pra gente poder ver
[36:04 - 36:06] como é que fica as opções ali, ó.
[36:06 - 36:06] Deixa eu escolher aqui
[36:06 - 36:07] o formulário.
[36:07 - 36:08] A gente já volta,
[36:08 - 36:08] já explica melhor pra vocês
[36:08 - 36:09] essa parte aqui, tá bom?
[36:10 - 36:11] Newsletter.
[36:13 - 36:14] Aí o Malte que pergunta aqui, ó.
[36:15 - 36:16] Qual é o estilo
[36:16 - 36:18] que você quer usar
[36:18 - 36:19] nesse formulário?
[36:19 - 36:20] Uma barra.
[36:21 - 36:22] Então, ele vai
[36:22 - 36:23] mostrar o formulário
[36:23 - 36:24] pra baixo, né?
[36:25 - 36:27] Deixa eu pôr aqui o...
[36:28 - 36:34] Então, é uma barra.
[36:35 - 36:36] Você quer...
[36:36 - 36:37] Aqui, ó.
[36:37 - 36:38] Inferior, por exemplo.
[36:38 - 36:38] Olha lá.
[36:39 - 36:41] Já ficou quebradinho ali já.
[36:41 - 36:41] O meu tema
[36:41 - 36:42] tenta formatar, né?
[36:43 - 36:45] Essa barrinha, ela vai ficar embaixo
[36:45 - 36:46] ou vai ficar em cima?
[36:46 - 36:46] Olha lá.
[36:46 - 36:47] Na parte de cima aqui
[36:47 - 36:50] que vai atrapalhar o meu menu, né?
[36:50 - 36:51] O meu menu aqui de cima.
[36:51 - 36:52] Tá vendo aqui em cima
[36:52 - 36:53] que apareceu uma barrinha
[36:53 - 36:53] branquinha aqui em cima?
[36:55 - 36:56] Ela pode ser
[36:56 - 36:57] um modal
[36:57 - 36:58] que é o pior
[36:58 - 36:59] que é esse daqui, né?
[36:59 - 37:01] E você pode pôr ele
[37:01 - 37:02] onde você quiser, né?
[37:02 - 37:04] Então, eu escolhi um formulário
[37:04 - 37:04] que já vem aqui, ó.
[37:05 - 37:06] Então, ele fica...
[37:06 - 37:07] Fica desse jeito, né?
[37:08 - 37:09] A notificação
[37:09 - 37:11] que aparece aqui, ó.
[37:12 - 37:12] Olha lá.
[37:13 - 37:14] Que essa aqui...
[37:14 - 37:15] Essa que eu falei pra vocês
[37:15 - 37:16] que foi a campeã de clique
[37:16 - 37:17] no meu site, né?
[37:17 - 37:18] Esse xzinho aqui, ó.
[37:19 - 37:20] Então, essa aqui, né?
[37:20 - 37:20] Você pode colocar
[37:20 - 37:22] lá onde você quiser ali, né?
[37:22 - 37:24] Lembrando que talvez
[37:24 - 37:24] de vocês aí
[37:24 - 37:25] é questão de medir, tá, gente?
[37:25 - 37:27] Talvez tenha uma rejeição grande
[37:27 - 37:28] porque às vezes
[37:28 - 37:29] fica no...
[37:29 - 37:30] Atrapalha o conteúdo aqui
[37:30 - 37:31] e a pessoa clica.
[37:31 - 37:32] Às vezes a pessoa nem clica
[37:32 - 37:33] porque ela não quer se inscrever.
[37:33 - 37:34] É que tá no meio,
[37:34 - 37:36] tá atrapalhando a leitura dela, né?
[37:37 - 37:38] E tem a página cheia
[37:38 - 37:39] que eu acho que é o...
[37:39 - 37:42] O supra-sumo aí do...
[37:42 - 37:42] Aí o custódio.
[37:42 - 37:43] Aí esse aqui, custódio,
[37:43 - 37:45] se ele pudesse dar um tiro
[37:45 - 37:45] assim, ele dava, né?
[37:46 - 37:47] No pop-up, né?
[37:47 - 37:47] Que daí você...
[37:47 - 37:49] Você excluiu praticamente
[37:49 - 37:50] todo o site do cara
[37:50 - 37:50] e falou assim,
[37:50 - 37:53] olha, eu quero que você faça isso, né?
[37:53 - 37:56] Então, o modal já é ruim, né?
[37:56 - 37:58] Fazendo dessa maneira aqui.
[37:58 - 37:59] Imagina o tela cheia.
[38:01 - 38:02] Hoje em dia já não cola, tá, gente?
[38:03 - 38:04] Inclusive, pessoal,
[38:04 - 38:08] pra quem gosta aí de minerar aí
[38:08 - 38:10] o Search Console lá do Google,
[38:10 - 38:12] ele dá um alerta pra você
[38:12 - 38:14] quando ele vê que você tem isso daqui, ó.
[38:15 - 38:16] Um modal, né?
[38:16 - 38:17] O que é um modal, né?
[38:17 - 38:19] Você escurece o fundo da página
[38:19 - 38:21] e deixa um elemento
[38:21 - 38:22] com contraste muito grande.
[38:23 - 38:25] Ou uma notificação cheia.
[38:25 - 38:26] Ele alerta você lá.
[38:26 - 38:26] Ele vai falar assim,
[38:26 - 38:28] olha, eu...
[38:28 - 38:29] Até porque o Google vai renderizar
[38:29 - 38:30] a sua página
[38:30 - 38:31] pra poder indexar ela, né?
[38:31 - 38:33] É bom ficar atento isso daí, tá?
[38:33 - 38:33] Então, o pop-up
[38:33 - 38:34] pode atrapalhar um pouquinho
[38:34 - 38:35] também o seu SEO aí
[38:35 - 38:37] se você não utilizar ele bem, né?
[38:37 - 38:39] Por isso que é bom dar um atraso,
[38:39 - 38:41] não carregar ele logo de cara,
[38:42 - 38:43] espera a pessoa navegar por ele,
[38:43 - 38:44] aí você mostra, né?
[38:45 - 38:46] Esses que são mais invasivos,
[38:46 - 38:48] eles tendem a atrapalhar mesmo.
[38:50 - 38:51] Então, o maldito tem
[38:51 - 38:54] esses tipos de pop-up aqui, né?
[38:54 - 38:56] E aqui embaixo, ó,
[38:56 - 38:56] você pode vir aqui
[38:56 - 38:58] e escolher as cores, né?
[38:59 - 38:59] Então, vamos supor,
[38:59 - 39:00] vamos pegar aqui a cor primária.
[39:00 - 39:02] Vamos pegar um...
[39:02 - 39:03] Olha lá, uma cor primária.
[39:04 - 39:05] Ele vai mostrar aqui
[39:05 - 39:06] o contorno, né?
[39:06 - 39:07] Do pop-up.
[39:08 - 39:09] A cor do texto.
[39:09 - 39:10] Então, vamos pegar a cor do texto
[39:10 - 39:12] que eu vou deixar o texto preto.
[39:13 - 39:13] Olha lá.
[39:13 - 39:14] A cor do botão.
[39:15 - 39:15] Então, eu quero deixar
[39:15 - 39:18] o meu botão meio laranja.
[39:18 - 39:18] Olha lá.
[39:22 - 39:23] E a cor do texto do botão
[39:23 - 39:24] eu vou deixar no branco.
[39:24 - 39:26] Olha lá.
[39:28 - 39:28] Eu não estou com a minha
[39:28 - 39:30] escala cromática aqui,
[39:30 - 39:32] mas a gente vai usar ela depois
[39:32 - 39:33] na aula de design
[39:33 - 39:33] de landing page,
[39:33 - 39:34] design de e-mail.
[39:35 - 39:36] É uma roda, assim,
[39:36 - 39:37] que tem as cores
[39:37 - 39:39] e as combinações,
[39:39 - 39:40] as melhores combinações
[39:40 - 39:41] para as cores, né?
[39:41 - 39:42] Mas vamos supor
[39:42 - 39:43] que seja isso aqui, né?
[39:43 - 39:43] Eu acho que no caso
[39:43 - 39:44] lá é com laranja.
[39:45 - 39:46] Eu acho que ele vai pedir
[39:46 - 39:47] um azulado,
[39:47 - 39:48] um azulado meio esverdeado
[39:48 - 39:50] aí para combinar com laranja.
[39:52 - 39:53] Então, eu vim aqui
[39:53 - 39:54] e montei o meu pop-up.
[39:54 - 39:56] Que nem a Rose falou ontem, né, Rose?
[39:56 - 39:58] É o mais bonito do mundo?
[39:58 - 39:59] Não é.
[39:59 - 40:00] Mas funciona, né?
[40:01 - 40:01] E funciona
[40:01 - 40:03] de maneira simples,
[40:03 - 40:04] discreta aqui também, né?
[40:05 - 40:05] Mas eu coloco para vocês.
[40:06 - 40:07] Coloca aí no site de vocês
[40:07 - 40:08] e vê o que vai acontecer, né?
[40:09 - 40:10] Vê aí o que vai...
[40:10 - 40:12] o que vai dar, né?
[40:12 - 40:14] Essa opção aí.
[40:16 - 40:16] Aí, pessoal,
[40:16 - 40:17] eu posso vir aqui
[40:17 - 40:18] e colocar um título.
[40:19 - 40:19] Por exemplo,
[40:20 - 40:24] receba conteúdo VIP.
[40:25 - 40:26] Então, o Maldico vai mostrar
[40:26 - 40:28] um título ali lá em cima, ó.
[40:28 - 40:29] Receba conteúdo VIP.
[40:30 - 40:32] Ou participe da minha newsletter, né?
[40:33 - 40:34] Receba um e-book.
[40:34 - 40:36] Vamos supor que seja um pop-up.
[40:37 - 40:39] A Rosa vai oferecer o e-book dela, entendeu?
[40:39 - 40:41] Eu posso ainda vir aqui
[40:41 - 40:42] e escrever mais uma linha embaixo, né?
[40:43 - 40:45] Receba conteúdo VIP.
[40:46 - 40:47] Isso é...
[40:48 - 40:50] Oferecido na...
[40:50 - 40:51] Oferecido
[40:51 - 40:53] na newsletter.
[40:58 - 40:59] Aí o Maldico vai
[40:59 - 41:00] pôr uma linhazinha embaixo ali, ó.
[41:01 - 41:03] Você pode escolher a fonte, né?
[41:03 - 41:04] Algumas fontes.
[41:05 - 41:06] Você pode vir aqui e colocar, né?
[41:06 - 41:08] De acordo aí com o seu design.
[41:09 - 41:11] E caso você tenha realmente
[41:11 - 41:12] muita necessidade,
[41:13 - 41:14] aqui você pode escolher
[41:14 - 41:15] qual formulário
[41:15 - 41:17] que você quer exibir ali, né?
[41:17 - 41:18] Esse campo aqui, por exemplo, ó.
[41:18 - 41:20] Esse formulário tem três campos, ó.
[41:20 - 41:22] Esse aqui já tem um só, tá vendo?
[41:22 - 41:23] Só peço ali o e-mail mesmo.
[41:24 - 41:26] Geralmente, para newsletter, é assim, né?
[41:26 - 41:27] Você pode vir aqui
[41:27 - 41:28] e usar um CSS.
[41:29 - 41:30] O problema de você usar um CSS
[41:30 - 41:32] é que você vai ter que debulhar aqui
[41:32 - 41:34] e ver todas as classes CSS
[41:34 - 41:36] que o Maldico usa no Fox
[41:36 - 41:37] para que você possa vir aqui
[41:37 - 41:38] e customizar.
[41:39 - 41:39] Então, assim,
[41:39 - 41:41] é possível customizar o Fox
[41:41 - 41:43] desde que você manje de CSS.
[41:44 - 41:45] É um dos lugares
[41:45 - 41:47] que o Maldico deixou você vir aqui.
[41:47 - 41:48] Ixi, apertei um botão voltar.
[41:48 - 41:49] Se não queria aqui.
[41:50 - 41:51] Facilmente
[41:51 - 41:52] e usar o CSS.
[41:53 - 41:54] Beleza, pessoal?
[41:54 - 41:55] Essa questão do focus?
[41:56 - 41:57] Deixa eu cobrir de novo.
[42:00 - 42:01] Alguma dúvida aqui
[42:01 - 42:03] em relação a coletar dados?
[42:03 - 42:05] Não, não.
[42:05 - 42:08] Vou pegar aqui o newsletter
[42:08 - 42:10] e eu vou pôr
[42:10 - 42:15] notificação.
[42:17 - 42:18] Alguma dúvida aqui, pessoal?
[42:18 - 42:19] Posso continuar?
[42:20 - 42:21] Em relação a que é esse daqui?
[42:22 - 42:22] Aí, o que acontece, né?
[42:22 - 42:24] Esse aqui é o coletar dados.
[42:24 - 42:25] Então, eu vou usar um...
[42:25 - 42:26] Sempre vou usar um...
[42:26 - 42:27] Ah, aqui também, ó.
[42:27 - 42:28] Você pode vir aqui
[42:28 - 42:30] e usar um editor, né?
[42:30 - 42:31] Para que você possa
[42:31 - 42:33] vir aqui e...
[42:33 - 42:36] E customizar, né?
[42:36 - 42:37] O conteúdo aí
[42:37 - 42:38] do seu focus, né?
[42:38 - 42:39] Caso você não queira usar
[42:39 - 42:40] aquele padrãozinho
[42:40 - 42:40] do Maldico.
[42:41 - 42:42] Ele até fala aqui, né?
[42:42 - 42:43] Que você vai usar esse...
[42:43 - 42:45] Esse token aqui, ó.
[42:45 - 42:45] Foxform.
[42:47 - 42:48] Que é para ele
[42:48 - 42:49] poder exibir depois
[42:49 - 42:50] ali o formulário
[42:50 - 42:50] para você.
[42:51 - 42:52] Eu, particularmente,
[42:52 - 42:52] não uso muito
[42:52 - 42:53] isso daqui, não.
[42:53 - 42:55] Isso aqui dá muito pauzinho.
[42:55 - 42:57] E tem o HTML, né?
[42:57 - 42:58] Onde você pode vir aqui
[42:58 - 42:59] e pôr o HTML customizado.
[43:00 - 43:01] O problema...
[43:01 - 43:02] E pode pôr o CSS também, né?
[43:03 - 43:04] O problema desse daqui
[43:04 - 43:04] é que o Maldico
[43:04 - 43:05] vai pôr um frame
[43:05 - 43:06] no seu pop-up.
[43:06 - 43:07] Então, você já vai ter
[43:07 - 43:08] que montar o design dele
[43:08 - 43:10] considerando que vai ter
[43:10 - 43:11] esse frame aqui, né?
[43:12 - 43:12] Esse...
[43:12 - 43:13] O seu pop-up
[43:13 - 43:14] vai ser exibido
[43:14 - 43:15] desse X para baixo.
[43:16 - 43:17] Então, às vezes,
[43:17 - 43:19] tem que customizar ele
[43:19 - 43:20] considerando
[43:20 - 43:21] esse aspecto
[43:21 - 43:22] do design
[43:22 - 43:23] do focus aqui, né?
[43:23 - 43:24] Então, fica aí
[43:24 - 43:25] a critério de vocês.
[43:25 - 43:26] Esse daqui
[43:26 - 43:27] é o modo mais fácil.
[43:27 - 43:28] Vamos chamar aí
[43:28 - 43:29] do modo no code, né?
[43:29 - 43:30] Você vem aqui
[43:30 - 43:31] e consegue montar
[43:31 - 43:32] um pop-up
[43:32 - 43:34] sem escrever código, né?
[43:34 - 43:35] E tem um pop-up
[43:35 - 43:36] funcionando no seu site.
[43:36 - 43:39] Alguém tem alguma dúvida
[43:39 - 43:39] aqui, pessoal?
[43:39 - 43:41] Em relação a esse...
[43:41 - 43:43] Esse coletar dados
[43:43 - 43:44] do focus?
[43:45 - 43:46] Tudo tranquilo?
[43:48 - 43:49] Vamos para o próximo
[43:49 - 43:49] aqui, então.
[43:50 - 43:51] Exibir uma notificação.
[43:52 - 43:53] Aí já é diferente.
[43:54 - 43:55] Eu não vou
[43:55 - 43:56] escolher aqui
[43:56 - 43:57] um formulário.
[43:58 - 43:59] Eu só vou mesmo
[43:59 - 44:00] exibir uma notificação,
[44:00 - 44:01] literalmente.
[44:02 - 44:03] Tem os mesmos parâmetros
[44:03 - 44:03] aqui, né?
[44:03 - 44:04] Quanto tempo que você
[44:04 - 44:05] quer esperar
[44:05 - 44:05] para que a pessoa
[44:05 - 44:06] possa visualizar,
[44:06 - 44:07] tudo, né?
[44:08 - 44:08] Aonde que você
[44:08 - 44:09] quer exibir
[44:09 - 44:10] essa notificação, né?
[44:11 - 44:12] Que só não vai ter
[44:12 - 44:13] o formulário ali, né?
[44:13 - 44:13] Ela só vai mostrar
[44:13 - 44:14] mesmo aqui
[44:14 - 44:16] esse pop-up aqui.
[44:17 - 44:18] O que é legal aqui, né?
[44:18 - 44:19] Você vai poder
[44:19 - 44:19] vir aqui também
[44:19 - 44:21] e usar o editor, né?
[44:21 - 44:21] Para você poder
[44:21 - 44:22] vir aqui e colocar
[44:22 - 44:25] um texto mais elaborado
[44:25 - 44:26] e também um HTML.
[44:26 - 44:27] Caso você tenha
[44:27 - 44:28] um HTML customizado,
[44:29 - 44:30] aí já fica legal, né?
[44:30 - 44:31] Você usar aqui
[44:31 - 44:32] sem o formulário.
[44:32 - 44:32] Só para exibir
[44:32 - 44:33] um botão mesmo,
[44:33 - 44:34] exibir um...
[44:34 - 44:35] Aplica aqui
[44:35 - 44:35] um cupom.
[44:35 - 44:36] A pessoa só clica
[44:36 - 44:37] e já aplica
[44:37 - 44:38] o cupom para ela, né?
[44:38 - 44:40] Então, é...
[44:40 - 44:42] Já é uma evolução aí.
[44:43 - 44:44] Então, a notificação,
[44:44 - 44:44] pessoal,
[44:44 - 44:46] ela é a mesma coisa
[44:46 - 44:47] do formulário lá,
[44:47 - 44:49] porém, né?
[44:49 - 44:50] Ele não vai...
[44:50 - 44:52] Ele não vai...
[44:52 - 44:54] Te dar a opção aqui
[44:54 - 44:55] de escolher um formulário,
[44:55 - 44:55] tá bom?
[44:56 - 44:57] Mas você pode vir aqui...
[44:57 - 44:58] Geralmente,
[44:58 - 44:59] isso aqui você vai usar
[44:59 - 45:00] com a opção editor
[45:00 - 45:01] ou com a opção
[45:01 - 45:02] HTML mesmo, né?
[45:02 - 45:03] Você vir aqui
[45:03 - 45:04] e colar um HTML
[45:04 - 45:05] mais customizado.
[45:06 - 45:07] Alguma dúvida aqui, pessoal?
[45:07 - 45:08] Em relação aqui
[45:08 - 45:10] à notificação aqui?
[45:11 - 45:12] Exibir uma notificação?
[45:14 - 45:15] E por fim,
[45:16 - 45:16] a gente tem aqui
[45:16 - 45:18] o enfatizar um link, né?
[45:19 - 45:20] Deixa eu pegar aqui, ó.
[45:20 - 45:21] Eu vou exibir
[45:21 - 45:22] como barra.
[45:24 - 45:25] Inferior.
[45:25 - 45:29] O problema é que o meu tema
[45:29 - 45:31] ele vai bagunçar tudinho aqui
[45:31 - 45:34] esse pop-up aqui.
[45:35 - 45:35] Olha lá.
[45:37 - 45:37] Então,
[45:37 - 45:38] esse que eu falei pra vocês, né?
[45:38 - 45:39] Esse aqui eu acho
[45:39 - 45:42] que é o focus mais legal, né?
[45:42 - 45:42] De você poder utilizar
[45:42 - 45:43] no seu site aí.
[45:44 - 45:45] Que ele vai ter
[45:45 - 45:47] os mesmos parâmetros
[45:47 - 45:48] aqui do foco
[45:48 - 45:49] do formulário todo, né?
[45:50 - 45:50] Você vai poder
[45:50 - 45:52] deixar a pessoa
[45:52 - 45:53] ocultar ele ou não.
[45:54 - 45:54] Você vai
[45:54 - 45:55] deixar ele
[45:55 - 45:57] ele seguir a página, né?
[45:57 - 45:58] Então, a pessoa vai rolar
[45:58 - 45:59] a página, ele vai rolar
[45:59 - 46:01] a página junto, né?
[46:01 - 46:02] Que é o pegajoso aqui, né?
[46:03 - 46:05] O empurrar página
[46:05 - 46:05] pra baixo,
[46:05 - 46:07] ele vai ser exibido
[46:07 - 46:09] depois do corpo da página.
[46:09 - 46:10] Senão, ele vai comer
[46:10 - 46:12] um pedacinho da sua página ali.
[46:12 - 46:13] Um rodapé seu, por exemplo.
[46:13 - 46:14] Ele fica por cima
[46:14 - 46:15] de um rodapé.
[46:15 - 46:16] Então, se você marcar
[46:16 - 46:17] o empurrar
[46:17 - 46:18] a página pra baixo, né?
[46:18 - 46:19] Ele vai pegar
[46:19 - 46:21] todo o controle da sua página
[46:21 - 46:21] e vai ser exibido
[46:21 - 46:22] logo depois.
[46:22 - 46:23] Então, ele não vai ficar
[46:23 - 46:24] por cima de nada.
[46:24 - 46:26] aqui você pode vir aqui
[46:26 - 46:27] e ajustar um tamanho
[46:27 - 46:28] pra ele, né?
[46:28 - 46:29] Ele tem um tamanho médio
[46:29 - 46:31] e um tamanho grande.
[46:33 - 46:34] Você pode também
[46:34 - 46:35] aplicar aqui as cores, né?
[46:35 - 46:36] A cor do texto.
[46:37 - 46:38] Ele vai
[46:38 - 46:40] ter um botão ali, né?
[46:41 - 46:42] Vamos pôr o botão preto
[46:42 - 46:43] e a cor do botão branco.
[46:43 - 46:44] Olha lá.
[46:45 - 46:46] Deixa eu pegar
[46:46 - 46:47] uma cor mais chamativa aqui.
[46:47 - 46:47] Então, a Rosa
[46:47 - 46:49] quer fazer um call to action
[46:49 - 46:50] lá pro e-book dela, né?
[46:50 - 46:51] Então, ela vai poder
[46:51 - 46:53] fazer esse alerta aqui
[46:53 - 46:54] e espalhar aqui
[46:54 - 46:56] ao longo do...
[46:56 - 46:59] Baixa o e-book.
[47:00 - 47:01] E aqui ela vem
[47:01 - 47:02] e coloca, né?
[47:02 - 47:03] Htps.com.
[47:04 - 47:05] Google.com.
[47:06 - 47:08] Então, você vai
[47:08 - 47:09] mostrar aqui
[47:09 - 47:10] o seu e-book.
[47:11 - 47:12] Um link
[47:12 - 47:12] pro e-book
[47:12 - 47:13] ao longo do site, né?
[47:13 - 47:14] O mouse que tá colocando
[47:14 - 47:15] isso aqui no seu site.
[47:16 - 47:16] Se a pessoa
[47:16 - 47:17] clicar nesse botão,
[47:18 - 47:18] o mouse que vai
[47:18 - 47:19] parar de exibir
[47:19 - 47:20] esse banner pra ela, né?
[47:20 - 47:22] E se você marcar lá
[47:22 - 47:22] as UTMs,
[47:22 - 47:23] ele vai aplicar
[47:23 - 47:24] a UTM nesse link
[47:24 - 47:25] pra você aqui.
[47:26 - 47:26] Pessoal,
[47:27 - 47:27] alguma dúvida aqui
[47:27 - 47:29] em relação também
[47:29 - 47:30] a esse...
[47:30 - 47:31] a esse pop-up aqui?
[47:35 - 47:35] Sem dúvidas?
[47:39 - 47:40] Então, beleza.
[47:40 - 47:41] Eu vou marcar aqui,
[47:41 - 47:42] vou salvar esse cara aqui, ó.
[47:44 - 47:45] O focus,
[47:45 - 47:46] ele vai funcionar
[47:46 - 47:47] do mesmo modo
[47:47 - 47:47] que o formulário.
[47:48 - 47:48] Ele te dá
[47:48 - 47:49] um script aqui, né?
[47:50 - 47:50] Então, eu vou copiar
[47:50 - 47:51] esse script
[47:51 - 47:52] e colar ele
[47:52 - 47:54] em algum lugar
[47:54 - 47:54] no meu site.
[47:55 - 47:56] Um formulário,
[47:56 - 47:57] eu tenho que...
[47:57 - 47:58] Onde eu colar o script
[47:58 - 47:59] é ali que vai aparecer
[47:59 - 48:00] o formulário.
[48:01 - 48:01] O focus, não.
[48:02 - 48:02] Independente
[48:02 - 48:03] de onde eu colar ele,
[48:03 - 48:04] ele vai ser um pop-up.
[48:04 - 48:05] Ele vai aparecer
[48:05 - 48:05] ou no cantinho
[48:05 - 48:06] ou na barrinha de baixo.
[48:06 - 48:07] Então, não tem
[48:07 - 48:09] uma ordem específica
[48:09 - 48:10] pra você poder inserir.
[48:10 - 48:10] Você pode inserir
[48:10 - 48:11] em qualquer lugar
[48:11 - 48:11] do seu site
[48:11 - 48:12] esse script aqui.
[48:13 - 48:13] Então, Luiz,
[48:13 - 48:14] eu uso o Elementor.
[48:14 - 48:15] Você pode carregar lá
[48:15 - 48:17] aquele componente HTML
[48:17 - 48:17] do Elementor,
[48:17 - 48:18] arrasta ele
[48:18 - 48:18] e cola isso
[48:18 - 48:19] e cola lá dentro.
[48:20 - 48:20] O Maude
[48:20 - 48:21] vai mostrar pra você
[48:21 - 48:22] o focus naquela página.
[48:23 - 48:24] Tem o tag manager.
[48:24 - 48:24] Ah, Luiz,
[48:24 - 48:25] eu quero exibir
[48:25 - 48:26] em todas as páginas.
[48:26 - 48:26] É só você ir
[48:26 - 48:27] pelo tag manager mesmo
[48:27 - 48:29] e por lá
[48:29 - 48:30] a gente configura
[48:30 - 48:30] pra poder exibir
[48:30 - 48:31] em todas as páginas.
[48:32 - 48:32] Mas o focus
[48:32 - 48:33] vai ser sempre assim,
[48:33 - 48:34] tá, gente?
[48:34 - 48:34] Ele vai ser sempre
[48:34 - 48:35] por script.
[48:35 - 48:36] Ele não tem
[48:36 - 48:36] aquela opção
[48:36 - 48:37] manual, né?
[48:37 - 48:38] Que tem o formulário
[48:38 - 48:39] que a gente conversou
[48:39 - 48:40] que não é tão recomendado assim.
[48:41 - 48:41] É uma versão
[48:41 - 48:43] mais automática, né?
[48:43 - 48:43] Essa daqui.
[48:44 - 48:45] E aonde você colocar
[48:45 - 48:48] esse focus aqui
[48:48 - 48:50] vai aparecer na página.
[48:51 - 48:51] A página que não tiver
[48:51 - 48:52] esse script
[48:52 - 48:53] não vai aparecer o focus,
[48:53 - 48:53] tá bom?
[48:55 - 48:55] Pessoal,
[48:56 - 48:56] alguma dúvida aqui
[48:56 - 48:57] em relação ao focus?
[49:01 - 49:01] Desanimei vocês
[49:01 - 49:02] com o pop-up, gente?
[49:03 - 49:04] Minha função é essa, viu?
[49:04 - 49:05] Eu tenho que falar mesmo.
[49:07 - 49:07] Não vou falar assim.
[49:07 - 49:08] Gente,
[49:08 - 49:09] coloca aí que é legal, tá?
[49:09 - 49:09] Assim,
[49:09 - 49:10] eu mostro que tem, né?
[49:10 - 49:11] Vai ter a sua utilidade,
[49:12 - 49:13] mas é bom vocês
[49:13 - 49:14] ficarem bem atentos aí
[49:14 - 49:16] em como que está
[49:16 - 49:16] performando aí
[49:16 - 49:17] o seu pop-up, né?
[49:19 - 49:20] Alguma dúvida aqui?
[49:22 - 49:23] Se você colar ele
[49:23 - 49:24] no Elementor,
[49:24 - 49:26] ele não aparece
[49:26 - 49:27] onde você quer
[49:27 - 49:28] que ele apareça, não, né?
[49:28 - 49:29] Ele obedece
[49:29 - 49:31] a mão de cabelo, né?
[49:31 - 49:31] Obedece o mão.
[49:32 - 49:33] E você cola lá
[49:33 - 49:34] no HTML do Elementor.
[49:34 - 49:35] No HTML,
[49:35 - 49:37] igual o formulário
[49:37 - 49:38] automático também.
[49:38 - 49:39] Sempre usa
[49:39 - 49:39] o componente HTML
[49:39 - 49:40] do Elementor
[49:40 - 49:42] pra poder colar ele.
[49:43 - 49:44] Essa, pessoal,
[49:44 - 49:45] é a maneira mais simples, né?
[49:45 - 49:46] Assim da gente fazer
[49:46 - 49:49] essa inserção
[49:49 - 49:50] de um pop-up, né?
[49:50 - 49:51] É lógico,
[49:51 - 49:52] daí você vai falar assim,
[49:52 - 49:52] Luiz,
[49:52 - 49:53] mas no Elementor
[49:53 - 49:54] eu posso trabalhar
[49:54 - 49:54] o design.
[49:54 - 49:55] Beleza, né?
[49:55 - 49:56] O que eu falei, pessoal,
[49:56 - 49:57] o pop-up não é crime,
[49:58 - 49:59] mas pensa bem
[49:59 - 49:59] pra colocar,
[49:59 - 50:00] porque ele pode
[50:00 - 50:01] realmente atrapalhar, né?
[50:01 - 50:02] Depende muito
[50:02 - 50:03] da estratégia.
[50:03 - 50:04] E mede, né?
[50:04 - 50:05] O que que é medir?
[50:06 - 50:06] Ó, Luiz,
[50:06 - 50:07] eu fiz aqui um teste,
[50:07 - 50:08] eu coloquei um pop-up
[50:08 - 50:09] pra encher uma semana
[50:09 - 50:09] com o pop-up.
[50:10 - 50:10] Teve três pessoas,
[50:11 - 50:12] eu tive mil acessos
[50:12 - 50:13] na página,
[50:13 - 50:13] três pessoas
[50:13 - 50:14] preencheram o pop-up.
[50:14 - 50:15] Não compensou.
[50:16 - 50:17] Não valeu a pena, né?
[50:17 - 50:18] E ver, né?
[50:18 - 50:18] assim,
[50:20 - 50:20] ah, Luiz,
[50:20 - 50:21] eu peguei aquele
[50:21 - 50:21] call to action
[50:21 - 50:22] no pop-up,
[50:22 - 50:23] a Rose pegou
[50:23 - 50:23] aquele link
[50:23 - 50:25] que tava no botão
[50:25 - 50:26] e ela pôs o menu dela,
[50:26 - 50:27] pôs no rodapé dela,
[50:27 - 50:28] pôs na barra lateral
[50:28 - 50:29] com a capa do livro,
[50:30 - 50:31] ela pôs ao longo
[50:31 - 50:33] dos artigos dela.
[50:34 - 50:34] Ah, Luiz,
[50:34 - 50:35] depois que eu fiz isso aí,
[50:35 - 50:37] eu tive mil acessos
[50:37 - 50:38] e tive duzentas pessoas
[50:38 - 50:39] que...
[50:39 - 50:40] Então,
[50:40 - 50:41] o pop-up não resolveu, né?
[50:41 - 50:42] Deixa sem o pop-up mesmo.
[50:43 - 50:44] A questão é medir, tá, gente?
[50:44 - 50:46] Tem que sempre medir.
[50:46 - 50:47] Marketing é baseado em métrica.
[50:48 - 50:49] Colocou um recurso.
[50:49 - 50:50] Funcionou ou não funcionou?
[50:51 - 50:51] É isso, né?
[50:52 - 50:53] Funcionar no sentido assim,
[50:53 - 50:55] as pessoas caíram, né?
[50:55 - 50:56] As pessoas preencheram?
[50:56 - 50:57] Não.
[50:57 - 50:58] Então, tira, né?
[50:58 - 50:59] Vai estar atrapalhando você
[50:59 - 51:00] ele mesmo.
[51:00 - 51:02] Só ficar atento a isso, tá?
[51:03 - 51:04] Alguma dúvida, pessoal,
[51:04 - 51:05] aqui nessa aula?
[51:08 - 51:10] Posso ficar tranquilo?
[51:14 - 51:15] Então, beleza.
[51:15 - 51:15] Pessoal,
[51:16 - 51:17] pode falar, Tiago?
[51:19 - 51:19] Não, beleza.
[51:19 - 51:20] Pode continuar.
[51:21 - 51:21] Então, daí a gente
[51:21 - 51:22] encerra agora
[51:22 - 51:23] a aula das duas.
[51:23 - 51:24] Daqui a pouco
[51:24 - 51:25] a gente volta aqui
[51:25 - 51:25] na aula das três, então,
[51:26 - 51:26] tá bom?
[51:27 - 51:27] Vou publicar.
[51:27 - 51:28] Beleza, beleza, Luiz.
[51:29 - 51:30] Mas essa vai seguir
[51:30 - 51:30] nos horários.
[51:30 - 51:33] Acho que foi a primeira aula
[51:33 - 51:33] até hoje.
[51:33 - 51:34] É que o Fox
[51:34 - 51:35] é pouquinha coisa, né?
[51:35 - 51:35] Assim, tem
[51:35 - 51:37] pouquinha coisa no Fox,
[51:37 - 51:38] mas acho que foi a única
[51:38 - 51:39] que a gente conseguiu
[51:39 - 51:40] seguir o horário ali, hein?
[51:42 - 51:43] Essa aula extra
[51:43 - 51:44] de amanhã
[51:44 - 51:44] que você falou
[51:44 - 51:45] vai ser às oito da manhã
[51:45 - 51:46] até que horas, Luiz?
[51:47 - 51:47] Eu acho que
[51:47 - 51:48] mais ou menos uma hora,
[51:48 - 51:49] até umas nove horas
[51:49 - 51:49] a gente consegue
[51:49 - 51:50] finalizar ela.
[51:50 - 51:52] É só pegar lá os...
[51:52 - 51:53] A gente vai pegar os bounces
[51:53 - 51:54] do Amazon 6
[51:54 - 51:56] e jogar no E-N2N
[51:56 - 51:57] pra poder processar
[51:57 - 51:58] os dados ali.
[51:58 - 51:58] Tem alguns...
[51:58 - 51:59] Ah, beleza.
[51:59 - 52:01] Tem alguns truques lá de...
[52:01 - 52:02] É truque do E-N2N mesmo,
[52:02 - 52:02] assim.
[52:02 - 52:03] O workflow é simples.
[52:03 - 52:05] É mais como processar
[52:05 - 52:06] a informação mesmo, sabe?
[52:06 - 52:07] Acho que é o...
[52:07 - 52:07] Você vai mandar
[52:07 - 52:09] o link dessa aula
[52:09 - 52:10] e você vai mandar
[52:10 - 52:10] lá no grupo também?
[52:11 - 52:11] Vou mandar.
[52:12 - 52:13] Ah, beleza, então.
[52:13 - 52:14] Beleza.
[52:14 - 52:16] Esse é só pra quem
[52:16 - 52:17] é aluno do curso, tá?
[52:17 - 52:18] Esse não vai ser aberto, tá bom?
[52:19 - 52:20] Show de bola.
[52:21 - 52:22] Pessoal, beleza, então.
[52:22 - 52:23] Daqui a pouco
[52:23 - 52:25] entra no outro link lá, tá?
[52:25 - 52:27] Eu já pus no grupo, né?
[52:27 - 52:28] Mas eu comento pra vocês lá,
[52:28 - 52:28] tá bom?
[52:29 - 52:29] Beleza.
[52:31 - 52:31] Um abraço aí.
[52:32 - 52:32] Um abraço.

---

## 📄 Transcrição Integral Contínua

Pessoal, então, nessa aula aqui, a gente vai abordar um, aqui a gente fez aqui a parte de componente do Mautic, né, e temos aqui também, aqui além dos componentes, temos os canais aqui, né, hoje eu vou abordar um canal com vocês, alguns itens aqui do Mautic, pessoal, por exemplo, conteúdo dinâmico, landing page, eu vou deixar mais pra frente,
porque daí são conteúdos cada vez menos utilizados mesmo, né, até por questão de, às vezes, não roda legal, né, então eu vou falar do que é mais importante primeiro, depois a gente passa por esses conteúdos aí, a gente faz um aulão e passa por eles, né, então ontem a gente falou sobre ativo, né, a gente falou sobre ações de formulários, sobre ativos, e hoje a gente vai entrar aqui em canais, né.
Todo mundo aqui, acredito, né, que já tenha, tenha, assim, já teve a ideia de colocar um pop-up no site, né, acho que vocês todos aqui, a maioria tem aí um site, né, e já pensou em pôr um pop-up.
Quem aqui hoje tem um pop-up no site? Algum de vocês tem um pop-up ativo no site? Algum tipo de pop-up?
Custódio aí, o Tiago, o Ricardo, vocês têm algum tipo de pop-up no site hoje?
Hoje eu não tenho não, Luiz, mas eu já usei o pop-up do Mautic já.
Eu utilizo, mas eu utilizo do próprio Elementor, os pop-ups, eu não utilizo do Mautic, não.
Do Elementor, né. E assim, pessoal, como que funciona, né?
É, como o Ricardo falou, né, o Elementor, ele tem lá um gerador de pop-up que é muito bom, é um sistema realmente legal, né.
Esse sistema do Elementor, ele veio depois do Mautic, né, então o Mautic tinha, o Mautic era a maneira mais fácil de fazer um pop-up.
Até que chegou aí o Elementor e colocou, né, essa, colocou de vez aí, né, essa, esse padrão aí.
Existem outros plugins para o WordPress também que fazem pop-up, né, tudo.
Mas a questão, pessoal, do pop-up é a seguinte, aqui no Mautic, eu consigo fazer o Mautic e gerar o pop-up pra mim.
É, o que é uma coisa interessante.
Muita gente não gosta de colocar no plugin no WordPress, no Elementor, por exemplo, tem que ser o pro pra poder gerar pop-up, né.
Caso você instale algum outro plugin, geralmente vai ter que pagar também.
E o Mautic tem aqui o que ele chama de focus, né, que nada mais é do que um pop-up.
Quando o Mautic foi criado lá em 2016, 2015, aí, 2016, né, quando surgiu mesmo assim, é, naquela época a web, ela era muito voltada a pop-ups, né, realmente era um saco, né, você ficar clicando, você tinha que fechar pelo menos uns quatro pop-ups aí pra poder ler um artigo num blog, né.
Só que num tempo pra cá mudou, mudou muito as coisas, né.
E o pop-up é uma estratégia que muita gente já considera como uma estratégia antiga, né.
Ela é antiga no sentido de que ela incomoda a pessoa, né, ela faz um bloqueio.
Então, a pessoa tá ali, quem aqui já não foi fechar uma tela e apareceu um pop-up, ou rolou a tela e apareceu um pop-up e atrapalhou você no que você tava fazendo, né.
Então, o que acontece, pessoal, o Mautic tem o focus, mas a questão é, não é questão do Mautic, não é questão do Elementor.
O fato de se utilizar um pop-up, hoje em dia, não é proibido, é claro, né, vai da estratégia aí, mas tem que ser uma coisa muito bem pensada, né.
Então, quando você vai pensar assim, nossa, Luiz, eu vou pôr um pop-up no meu site, tem que ser uma coisa muito bem pensada.
Eu digo isso pra vocês logo de cara, não é pra jogar água aqui no recurso do Mautic, não.
Mas é que tem muita gente, pessoal, e assim, é muito comum querer usar o recurso só porque tem ali.
Ah, o Mautic tem pop-up? Então eu vou pôr o pop-up.
Eu vou falar, beleza, mas na sua estratégia tem pop-up?
Não, mas o Mautic tem, eu vou pôr porque o Mautic tem.
Vamos evitar isso aí, gente. Vamos evitar de, ah, só porque eu comprei o Elementor, ele faz tema, eu vou ter que montar o meu tema no Elementor.
Não é assim. Depende, tudo depende, né.
E nessa questão do pop-up, pessoal, eu bato muito nessa técnica, até o custódio de escrever ali que ele odeia pop-up.
Não vou dizer pra vocês que eu odeio pop-up. Ele tem uma função ali.
O pop-up, ele vai ser útil em algumas coisas.
A questão é a gente saber quando usar, né.
Então, por exemplo, vamos supor que o Thiago fala assim,
Luiz, eu quero colocar um pop-up no meu blog, pra pessoa poder entrar na minha newsletter.
É bom entender, pessoal, que assim, eu que trabalho muito com conteúdo, a PowerTik hoje, ela é baseada no marketing de conteúdo.
Tudo que a gente tem hoje foi porque alguém nos encontrou aí no Google, por causa do nosso conteúdo.
A gente não faz anúncio, a gente não faz nada desse tipo, né.
Então, assim, eu aprendi com o tempo que a hora que sobe ali um pop-up, é um instinto da pessoa ir lá e fechar.
Ela, às vezes, nem lê o que tá ali.
É muito melhor convencer a pessoa a se inscrever na minha newsletter no corpo do artigo.
Hoje, se vocês navegarem lá pro blog da PowerTik, vocês vão ver que o call to action de newsletter tá no corpo do blog.
Ele não tá como um pop-up, ele aparece ao longo do artigo, né.
Eu uso um plugin do WordPress que injeta pra mim lá um template do Elementor e coloca o formulário lá pra mim, um formulário do Maltic e tudo.
Então, sim, essa estratégia de eu colocar o call to action dentro do corpo do e-mail, dentro do corpo do artigo,
me rendeu mais leads do que o próprio pop-up.
E aí, você percebe que você incomoda menos as pessoas.
Por isso que eu falo assim, ó, tem hora que o pop-up é legal, né.
Imagina que a pessoa, ela entrou no seu site, né, ali ela entrou no seu site e você quer oferecer um cupom pra ela.
Oferecer um cupom pra ela, você tá dando pra ela algo de valor, né, um desconto.
Aí eu acho ok você falar assim, ô Luiz, ô Luiz, tô aqui o desconto.
Aí eu acho ok.
Agora, a pessoa entrar no seu site e logo de cara ela tem um pop-up, ela não fez nada, já tem um pop-up pra ela,
aí eu já acho que é demais, né.
Isso aí, pessoal, pode ser bobeirinha, né, e até tem aqui, né, no livro, né, das interrupções.
É interessante você deixar a pessoa seguir o fluxo das coisas.
Então, se você trouxe a pessoa pra uma landing page e você colocou na landing page os seus call to actions,
você escreveu uma listinha, deixa a pessoa, é, tenta fazer o mais simples possível e deixa a pessoa passar por aquele processo ali.
E eu vejo muito, em landing page, o pessoal pop-up.
Então, eu já tô num lugar voltado pra conversão.
Você vai super, super encher ali o lugar de mais itens de conversão ainda.
Atrapalha, porque a pessoa fica perdida.
Ou eu vou no pop-up ou eu vou aqui nessa landing page, nesse formulário.
Então, quando eu for usar um recurso, pessoal, não uso o recurso só porque o Maltic tem,
não uso o recurso só porque o Elementor tem, uso o recurso como uma questão de estratégia
e entenda onde vocês estão usando o recurso.
Evitar colocar pop-up em landing page, né.
Luiz, é proibido?
Não, mas não faz sentido nenhum, né, você fazer isso daí.
A não ser que você realmente queira dar lá um cupom pra pessoa
na hora que ela moveu o mouse dela pra cima e queira sair.
Mas, geralmente, o pop-up vai incomodar.
Geralmente, você vai ganhar um clique no X do pop-up pra que ele suma da tela, né,
e aí não tem mais como a pessoa converter, né.
Eu coloquei lá no artigo, no corpo do artigo do blog, pelo seguinte.
O cara pode ler, começar a ler o artigo, e se eu mostrasse um pop-up pra ele,
ele ia apertar o X.
E aí eu perdi qualquer chance desse cara converter no meu formulário.
Por quê?
Porque ele tirou o form da tela, não tem mais aonde ele converter.
Então, o pop-up, ele aparece, a pessoa remove, não temos mais pop-up.
E aí ele começa a ler o artigo, e talvez, ao longo do texto ali,
de um artigo, de um e-book, de uma landing page que você faz sobre um produto,
a pessoa realmente se interessa.
E aí, cadê o formulário?
Ela removeu ele, ela apertou o X pra que ele sumisse.
Então, você perdeu ali, né, uma chance de conseguir...
Lembra que tem que deixar o fluxo acontecer?
Por isso eu coloquei no corpo do texto.
Porque a pessoa pode voltar a página, subir um pouquinho a página,
ela vê de novo, aí ela preenche.
Então, tudo, pessoal, é questão de estratégia,
é questão de vocês entenderem quando usar o recurso,
o porquê de usar o recurso,
será que eu devo usar o recurso, né?
Será que o modo que eu estou usando
está incomodando ou está sendo produtivo, né?
E buscar a série da caixinha.
O pop-up, pessoal, eu diria, sim, que seria a sua última opção, né?
A bala de prato lá, sabe?
Assim, você só vai usar ele mesmo
numa situação que você fala,
Luiz, olha, está difícil, cara, conseguir um lead.
Eu tenho tráfego.
Eu chamei aqui o nosso amigo aqui,
esqueci de novo o nome dele,
que trabalha com tráfego ali,
e ele trouxe uma galera aqui para o meu site,
o Ricardo montou a landing page,
a landing page ficou boa,
o custódio montou a automação,
a automação ficou perfeita,
mas o povo não entra, cara,
assim, chega lá, mas não converte.
Aí talvez seja uma questão
de analisar a estratégia de novo, né?
Mas talvez um pop-up ali ajude, né?
Ainda mais quem tem blog,
quem tem conteúdo,
que você vê que a pessoa,
numa mesma sessão ali,
no mesmo acesso,
ela consegue acessar dois,
três artigos diferentes, né?
Você faz a linkagem ali,
você percebe que existe
uma navegação contínua ali.
Talvez, nesse caso,
o pop-up resolva, né?
Mas, pessoal,
fica atento.
Hoje em dia,
2022 que a gente está,
né?
Estou datando aqui a aula, né?
2022,
o pop-up já é alguma coisa
para ser pensada, né?
Pensada mesmo.
Geralmente,
você vai utilizar ele
nessa saída da página,
então,
para poder dar uma última,
uma última carteirada ali,
ou um último call to action,
uma última copy
antes da pessoa desistir,
mas pensa bem, pessoal,
para utilizar.
Beleza?
A gente vai ter um módulo aqui,
um módulo no curso,
que é o do Microsoft Clarity,
né?
Não sei se vocês conhecem
o Microsoft Clarity.
A gente vai ter ele aqui no curso,
né?
Ele grava como que as pessoas
navegam no site.
E eu sempre conto, né?
Que eu sempre fui muito cético
em relação a esses,
esses,
essas lendas, né?
De, ah,
pop-up é ruim,
pop-up é ruim.
Eu acho que tudo,
tudo tem a sua função ali.
E tinha lá, né?
Da PowerTik,
tinha lá o Focus,
o Focus,
o que a gente vai ver aqui,
subia lá o Focus
e você preenchia.
O Focus,
ele é feinho,
como ele funciona.
E coloquei o Clarity
para poder testar, né?
Eu coloquei
para testar mesmo assim,
de curioso, né?
Eu usava o Hotjar,
só que o Hotjar
eu usava ele
só numa página específica.
Como o Clarity,
ele é gratuito,
ilimitado,
eu coloquei ele
no meu site todo.
Um belo dia,
eu estou lá,
acessando meus videozinhos,
gravação da galera, né?
Para ver como é que a galera
interage com o conteúdo.
Eu percebi várias coisas.
uma coisa que eu percebi
no mapa de calor
é que tinha um pontinho
vermelho na tela
e aquilo me encucou.
Eu falei,
caramba, cara,
por que tem esse ponto
vermelho de clique?
Não tem nada,
não tem botão ali,
é texto.
E assim,
em praticamente
todas as páginas
apareciam
aquele mapa de calor
naquele item ali.
A hora que eu acessei
a página e vi,
porque no Clarity,
o que acontecia?
Como ele roda por script,
o Clarity não mostrava,
era o meu focus.
Então tinha um item
muito grande
de calor na página,
assim,
um dos mais acessados
das páginas,
um dos lugares
que as pessoas
mais clicavam
era no X do pop-up.
Então, assim,
para mim foi um
baque, né?
Vamos dizer assim,
eu falei,
caramba, cara,
um dos lugares
mais quentes
do meu site
é para esconder
o meu focus, né?
É para esconder
o meu pop-up.
Por isso que eu falo
para vocês,
é proibido?
Não.
É ruim?
Não.
Mas é uma coisa
que tem que ser pensada.
Eu coloquei de boa,
fui lá e coloquei
o focus no blog, né?
E ali eu consegui ver
que não estava sendo efetivo,
não estava sendo efetivo.
Como eu disse para vocês,
talvez no seu público aí
seja legal.
Quem tem loja
já é diferente,
porque loja
ou pop-up
ele vai chamar
atenção mesmo, né?
No e-commerce,
aí já é interessante,
porque a pessoa entrou,
ela não tem até,
nem tem muita coisa
para ler,
por exemplo, ali, né?
Então, você vai ter
que chamar a atenção
dela através
de um pop-up.
Aí é legal.
Num blog, né?
Que eu falei para vocês,
ah, Luiz,
os meus textos
são curtos,
eu não tenho
um artigão lá.
Então, aí é legal.
Talvez seja legal
você pôr um pop-up mesmo, né?
Mas, deixa algum outro
call to action na tela,
que se a pessoa fechar o pop-up,
ela, a gente vai ver
que o focus do mount
que tem algumas opções
de quando que ele vai
ser exibido.
Mas, se for usar o pop-up,
pessoal,
tenta usar ele em conjunto
com algum outro
call to action também.
Deixe um formulário fixo
na página,
no final,
ou na sidebar,
ou ao longo do texto,
e também mostra o nosso pop-up
e segmenta, né?
Tenta segmentar.
Quando a gente for ter ali
a aula de Tag Manager,
a gente vai ver
como é que injeta
o focus por Tag Manager.
Então, você pode pegar
por padrão de URL,
ah, quando for blog,
eu vou mostrar esse focus.
Quando for a home,
eu vou mostrar outro focus.
Se for na minha
página de contato,
eu vou mostrar um chat,
né?
Do HubSpot, por exemplo.
Então, tem como a gente
injetar scripts
para o Tag Manager, né?
cada página,
cada grupo de páginas ali,
você poder utilizar
uma estratégia diferente.
O focus do malte também é legal,
porque ele não é só um formulário.
Existem outros tipos de focos,
o que também é legal, né?
Mas, mas pensa, tá, gente?
Assim, eu tive essa experiência,
inclusive, um dos motivos
de colocar no curso
para vocês o Clarity
é para que a gente possa ali
acompanhar e ver, né?
Como é que as pessoas usam
o seu site, né?
Como que os elementos
que você colocou na tela,
como que elas reagem a eles, né?
E eu percebi que o focus,
no meu caso,
para o meu público,
acho que por ser um público
de marketing,
ele sabe que aquilo ali
é um pop-up,
ele já vai lá e já fecha, né?
Talvez o público de vocês,
que não seja um público
de marketing,
tenha algum outro comportamento.
É bom usar o Clarity
para você ver lá, né?
Para não cair,
não estou caindo
nos contos aí, né?
de lendas, né?
De mitos, né?
Falar assim,
ah, não, ó,
isso aqui nunca é bom,
isso aqui nunca é ruim.
Vai na prática lá e vê
como é que funciona, né?
O Clarity é bom
porque ele vai te mostrar
isso daí.
Mas ficar atento, tá, pessoal?
Em relação aqui ao pop-up.
Alguém tem alguma pergunta,
algum comentário,
algo a dizer sobre pop-ups?
O custódio aí,
que falou que odeia pop-up.
E aí, custódio?
Tem que pôr mais amor
no coração, custódio.
Pop-up também não é tão ruim assim, né?
É ruimzinho só, vamos lá.
Pessoal,
aqui no Maltic,
então quando eu carrego aqui
o Focus, né?
O Maltic tem esse recurso aqui.
Ah, Luiz, eu vou colocar
no meu blog aqui,
eu vou deixar um formulário,
mas eu vou chamar um pop-up também.
Então, o que acontece?
Eu vou vir aqui no botão novo
e eu tenho aqui
as mesmas opções
que eu tenho no formulário,
por exemplo, no ativo, né?
Você vai sempre dar um nome
para o seu pop-up.
Então, por exemplo, né?
Call to Action da Home,
por exemplo.
Então, esse pop-up aqui,
esse Focus aqui,
eu vou colocar na minha Home,
por exemplo,
através ali do Elementor,
colocando o componente lá
do Elementor,
ou então através mesmo aí
de um Tag Manager.
Uma descrição,
recomendo que vocês coloquem
descrição, né?
Aparece para todos os usuários
na Home.
Quem tem um site bilíngue, né?
Também é legal trabalhar com isso daqui.
Você pode criar um call to action
em português,
ou em inglês, tudo, né?
E aqui, ó,
no Maltic 4,
eles consertaram esse problema aqui.
No Maltic 3,
no Maltic 2,
ele dá uns bugsinho ainda, né?
Aqui no 4, às vezes, dá também.
O que o Maltic vai fazer?
Ele vai carregar
um frame aqui do meu site
e vai colocar o Focus
para eu ver como é que fica, né?
Só que por ter um SSL aqui, ó,
nem sempre dá, gente.
Então, se no seu Maltic aí
não carregar,
entenda que isso aí acontece mesmo, né?
É um bugzinho do Maltic aí.
No Maltic 4,
eu percebi que ficou um pouco mais estável, né?
Pelo menos nos...
nos Focus que eu abri aqui,
eles estavam todos funcionando.
Então, você pode vir aqui
e pôr uma página específica
só para poder ter um preview
e ver como é que vai ficar
o seu Focus ali na página.
A gente conversou ontem,
ontem, em relação aos ativos,
né?
Sobre aqui, categoria, né?
Então, é sempre bom você vir
e criar uma categoria,
uma categoria Call to Actions,
por exemplo,
ou uma campanha de marketing, né?
Você criar lá a campanha de inverno
e aí você cria a categoria
campanha de inverno
e fala assim,
ó, esse Focus aqui
tem a T do inverno, né?
Você usa lá,
olha, nesse inverno
vamos aquecer o IP,
fazer umas coisas
desse sentido assim, né?
Então, você vai...
É sempre bom categorizar, gente, né?
Lembrando que do mesmo modo
que a gente falou ontem,
do ativo, né?
Eu tenho uma tabela
no banco de dados
onde eu vou salvar os ativos
e uma tabela
onde eu vou salvar
os...
os...
os downloads
que as pessoas fazem, né?
Mesma coisa com o Focus.
Eu vou salvar o Focus
numa tabela
e eu vou ter depois
o que eles chamam
de Form Submissions, né?
Que são as interações
das pessoas
através dos Focus
e dos formulários, né?
Então, lá no Metabase,
quando eu for filtrar
no Metabase,
eu posso vir aqui
e filtrar
pelo Focus específico
ou por uma categoria específica.
Então, sempre que a gente
vai montar uma coisa
no Maltic,
é sempre bom categorizar
porque lá na frente,
quando a gente for usar
o Metabase,
que é um sistema
super completo
para poder montar relatório,
isso aqui faz
toda a diferença, né?
Então, é sempre bom
categorizar, tá, gente?
Não é obrigatório,
mas é uma boa prática
a seguir, né?
Quem quer ir
otimizar o trabalho,
é uma técnica interessante
você fazer isso daí, né?
Categorize suas coisas.
O Focus, pessoal,
ele segue a mesma regra
do formulário
que a gente comentou ontem.
Se está publicado,
ele vai aparecer.
Então, imagina que você
vai lá e coloca
o script do Focus
no seu site.
Se tiver não aqui,
por exemplo,
mesmo com o script
no site,
ele não vai aparecer
para as pessoas.
A hora que eu marcar
assim aqui,
aí sim ele vai ser
exibido para as pessoas.
E eu posso vir aqui
e agendar.
Então, imagino que eu falo
para vocês assim,
nossa, gente, olha,
por exemplo, né?
Vou fazer uma live
às 4 horas da tarde
e no dia da live,
ao invés de eu pedir
ali para as pessoas
preencherem um formulário,
por exemplo,
eu já posso até
dar o link direto
para elas.
Então, eu posso colocar
um Focus no meu site
só escrevendo,
olha, hoje às 14 horas,
às 16 horas,
temos uma live aí,
por exemplo.
Então, eu posso agendar
para que esse Focus
apareça às 8 da manhã
e desapareça
às 18 horas,
por exemplo.
Quem entrar no site
durante a live
também vai ver o link,
mas até às 18 horas
eu já acabei ela.
Então, às 18 horas
eu quero que não apareça mais,
porque eu vou ter que
processar o vídeo,
subir,
então eu não quero
que ninguém clique ali mesmo, né?
Então,
é um recurso legal, né?
O que eu falei para vocês, né?
O pop-up,
que é um formulário,
ele é um problema maior,
mas vocês vão ver aqui
que o Maltic
te dá outras opções
em forma de um pop-up,
que aí elas são
mais interessantes,
são menos invasivas, né?
Para o uso do usuário ali
e são mais interessantes também.
Mas é bom ter isso aqui, tá, gente?
Isso aqui é um quebra-galho enorme
para quem vai usar um pop-up,
para quem quer fazer alguma coisa
que tem um prazo de validade,
é interessante isso daqui, tá?
Alguma pergunta aqui, pessoal,
em relação à categoria,
ao publicado?
Tudo certinho?
Ontem a gente conversou
sobre UTM também
um pouco na aula, né?
E aqui, ó,
eu posso especificar as UTMs.
Então, a pessoa acessou a minha página, né?
A hora que ela,
se ela converter através do foco,
imagina que esse foco
tem um link,
ele não é um formulário,
tem um link.
A hora que a pessoa clicar nesse link,
o Maltic vai aplicar as UTMs nele, né?
Para encaminhar para o meu próprio site
ou para encaminhar em algum lugar.
Então, é uma maneira que você tem
de marcar aí
os itens do foco também.
Até porque, às vezes,
você pode pegar esse foco seu
e colocar aí no site de um terceiro,
por exemplo.
Então, imagina que eu fiz uma parceria
com o custódio aqui
e fazia custódio.
Olha, essa semana que eu vou lançar
aqui a Universidade de Maltic,
por exemplo,
vamos fazer uma troca aí, ó.
Você coloca no seu site
aí esse bannerzinho meu aqui.
O foco tem alguns bannerzinhos, né?
E aí é legal,
porque eu falei para vocês, né?
Eu controlo aqui as UTMs
que eu quero, né?
Porque senão,
depende do que o custódio
salve certinho
as URLs lá para mim, né?
As UTMs para mim.
Então, aqui vocês vão ter
até um pouco mais
de flexibilidade, né?
Vamos dizer assim.
Então, quem for usar o TM aqui
é legal.
Principalmente se você for
utilizar o Fox
em algum outro sistema
que você tenha, né?
Certinho aqui, pessoal?
Também?
Alguma dúvida aqui?
Posso continuar?
Então, beleza.
Aí vamos abrir para o construtor, né?
Vamos ver se você vai conseguir
carregar o meu site.
Carregou, ó.
Então, beleza.
Então, passou no teste aí
o Maltic 4.4, né?
Então, ele pede lá
o endereço do site
para que ele possa exibir aqui, né?
Tem até um botãozinho aqui
de mobile, aqui tudo, né?
Mas...
Então, aqui eu tenho a home
do meu site.
Ele só tira...
Praticamente, ele vai tirar
um print lá da home
do meu site
e vai exibir aqui para mim.
É basicamente o que ele faz
mesmo aqui.
Com esse daqui, né?
E aí, pessoal?
O foco é o seguinte.
O Maltic pergunta...
Qual deve ser o objetivo?
Qual que é o foco desse Focus?
Qual que é o objetivo desse Focus?
Coletar dados.
Ou seja, eu vou exibir um formulário.
Exibir uma notificação qualquer
ou enfatizar um link.
A gente conversou com vocês aqui
sobre os pop-ups, né?
No sentido de você coletar dados.
Os outros dois aqui, ó.
Eu já acho ok.
Até ok é usar o Focus mesmo, né?
Ah, Luiz, eu posso ouvir no Elementor, irmão?
Tá?
Pode também.
Não tem problema não.
Mas aqui é um recurso legal
que o seu marketing vai ter.
Tem essas questões aqui
de você pôr para exibir
num horário específico,
tirar num horário específico,
marcar as UTMs, né?
Fica registrando ali
no tempo do contato
que interagiu com isso daqui.
Então, você vai ter um pouco mais de...
Apesar de não ser visualmente
tão bonito,
tem a sua praticidade, né?
Você usar aqui a notificação
e o link.
Coletar dados,
aí entra naquela questão
que a gente conversou
no começo aqui, né?
De usar com muita cautela, tá, gente?
Porque a web hoje
ela está virando
contra isso daqui, né?
A gente está num outro momento aí
da...
Uma outra vibe, né?
Da web.
Aí, pessoal,
o que ele pergunta aqui, ó?
Você quer pôr uma animação?
O que é animação?
É só aquele efeito de subir.
Porque se você marcar
como não animação,
ele simplesmente aparece na tela.
Um pop-up,
uma notificação.
Então, fica mais bonitinho, né?
Ele vai subir, assim,
para exibir na tela, né?
É só um frufru mesmo ali, né?
Tem gente, é claro,
que trabalha com um público
que tem epilepsia,
então ele não pode ter muita animação.
Beleza, né?
Então, o Maltico pergunta
por questão, assim,
de compatibilidade
com alguns públicos mesmo, né?
Mas, geralmente,
eu vou deixar animado
para ele poder aparecer
bonitinho aqui, ó.
Aí, o Maltico pergunta
quando engajar?
Ou seja,
quando que ele vai aparecer?
Olha só que legal
que é esse daqui, ó.
Assim que a pessoa
chegar na página,
esse aqui não é legal
porque vai ser...
Lembra do fluxo?
O fluxo do usuário?
Assim que a pessoa
entrar na página,
ela vai no instinto,
ela taca a mão no mouse ainda.
Ela vai clicar no X.
Ela vai fechar
o seu pop-up.
Então, a chance
de você não conseguir
ali naquela hora,
ela não leu nada ainda.
Ela descobriu você
agora no Google,
entrou na sua home,
você já jogou
um pop-up na cara dela.
A chance de dar certo
é pequena.
Deixa ela rolar a página.
Deixa ela consumir
o conteúdo.
Ah, Luiz,
é um vídeo.
Deixa ela assistir
um pouco do vídeo.
É um artigo mesmo.
Então, deixa ela ir
pelo menos até o final
da página, né?
Antes de você converter
para dar a chance
da pessoa obter
o que ela precisa
antes de você
interferir,
interromper ela
e exibir o seu pop-up, né?
Então, aqui, por exemplo,
a chegada,
a pessoa carregou a página,
e aí você põe aqui,
eu vou esperar
até 30 segundos
para poder exibir.
Então, a pessoa entrou,
se eu marcar zero,
marcar um aqui,
por exemplo,
o cara entrou na minha página
e apareceu o foco para ele.
Depois, vamos ver
no Clarity, né?
Vocês vão ter a opção
de ter o Clarity de vocês aí.
Vamos ver como é que fica, né?
Mas, geralmente,
não vai dar errado.
Ah, Luiz,
eu vou esperar 10 segundos.
E aqui, pessoal,
é uma outra coisa também
que é importante vocês terem
no Clarity também, né?
Ele se conecta
ao Google Analytics.
Até vi no grupo ali hoje,
entre ontem e hoje,
o pessoal comentando, né?
Sobre o Matomo,
eu estou estudando muito o Matomo,
o Google Analytics,
existem outros aí, né?
Que é o quê?
É você saber
quanto tempo as pessoas
ficam na sua página, né?
Então, se você escreve
um textão
e as pessoas ficam
8 segundos na página,
elas não estão lendo
o seu textão, né?
Então, aqui,
você vai colocar um...
Olha aí a média, né?
Luiz, em média,
as pessoas ficam
no meu site
20 segundos, né?
Então, se você for 40 aqui,
a maioria das pessoas
não vão nem ver
esse pop-up, né?
Elas já saíram
antes do pop-up aparecer.
Então, é bom
ter isso aqui em mente, né?
Aí, ó,
o Malti que pergunta também,
com que frequência
você quer interromper a pessoa?
Você vai falar assim,
ó,
ó,
em todas as páginas,
ou seja,
ela abriu a minha home,
apareceu o Fox,
ela fechou o Fox.
Ela foi pra página de contato,
vai aparecer o Fox pra ela.
Ela foi pro blog,
vai aparecer o Fox pra ela.
Então, você vai
interromper a pessoa
em todas as páginas.
Ou,
uma vez por sessão, né?
A gente conversou
sobre sessão aqui, né?
A sessão do Malti,
que dura o dia aí.
Então, por menos uma vez
por dia aqui,
ele vai,
ele vai,
se a sessão da pessoa
durar um dia, né?
Se a pessoa
acessar dispositivos
diferentes,
ou mudou rede,
ou mudou alguma coisa,
aí é uma sessão nova, né?
Então,
talvez você pegue a pessoa
até duas vezes por dia aí
pra exibir o Fox pra ela.
Mas vai exibir bem menos,
vai interromper bem menos.
Começa a ficar
um pouco interessante, né?
Até mesmo
pra exibir um formulário, né?
Vamos dizer assim.
Ou a cada dois minutos,
ou a cada quinze minutos,
ou uma vez por hora, né?
Então,
eu abri agora aqui,
naveguei,
e continuei.
Daqui a uma hora,
se eu continuar navegando,
se eu sair daqui a uma hora,
se eu voltar nele
mais tarde,
aí ele aparece de novo, né?
Depois dessa uma hora aí.
Então,
vocês têm aqui a opção
de poder,
se for usar, né?
Eu recomendo que vocês
coloquem uma vez por sessão,
pelo menos,
pra poder aparecer menos, né?
Então,
muito interessante.
O que é isso daqui, ó?
parar de engajar
depois da conversão.
Ou seja,
a pessoa interagiu
com o seu focus,
então para de mostrar
esse focus aqui pra ela.
Ah, Luiz,
é um focus de newsletter, né?
E a pessoa preencheu a newsletter.
Enquanto o seu cookie
estiver ativo ali,
e o Maltic conseguir
identificar essa pessoa
ao longo do tempo aí,
o Maltic não mostra
mais esse focus pra ela.
Então,
é um recurso legal, né?
É claro que se a pessoa
navegar de anônimo,
ou, enfim,
aí vai aparecer, né?
O Maltic vai perder
ali o traqueamento dela, né?
E vai parar de mostrar.
Mas aí vai passar a mostrar, né?
Então é importante
ter essa noção também, tá, gente?
Pessoal,
pegaram aqui essa parte do focus?
Essas opções aqui?
Tá ok pra vocês?
Tá?
Aqui, ó,
eu também tenho
mais outras opções, né?
Depois de rolar um pouco
a página, né?
Depois de rolar a página
até o meio,
depois de rolar a página
até o fim,
então a pessoa tem que
até o final da sua página
pra daí engatar o focus
pra ela, né?
E o visitante
tem a intenção de sair,
que é aquele clássico
movimentar aqui
o mouse pra cima.
Você movimenta aqui
o navegador
em forma pro JavaScript, né?
Que a pessoa tá
tá próximo,
tá fora do Canva
aqui já, né?
Indo pro X lá,
indo pra
indo pra forca ali,
aí ele aparece, né?
Então você tem
essas opções aqui, tá, gente?
Quando a pessoa
chegar na página,
se ela rolar um pouco
a página
ou se ela quiser
sair da página.
Beleza aqui, pessoal?
Essa questão aqui
de
alguma dúvida aí?
Tiago?
Rose?
Tudo tranquilo?
Luiz.
Oi.
A dificuldade de você
escolher essa opção aí
quando a pessoa
vai sair da página
é que às vezes
a pessoa só move
o mouse pra cima,
mas ela não necessariamente
vai sair da página, né?
Exatamente.
Caso você tenha
o menu ali, né?
Site, por exemplo,
que...
É que assim, ó...
Talvez ele pegue
bem próximo do Canva,
essa área que a gente
chama de Canva, né?
bem próximo do
Viewport aqui, né?
Agora,
no meu caso aqui,
por exemplo,
tem o menu aqui em cima,
talvez ele vá no menu
e apareça pra ele,
entendeu?
Que é...
Alguns também...
Tem plugin
que é um pouco mais avançado
que ele fala
quando o mouse
sai dessa área aqui, ó.
Então aí,
durante a navegação
ele não pega ainda,
entendeu?
Eu não sei se o mouse
quer assim,
se ele espera o mouse
que...
Onde acabar o branco aqui,
o mouse chegou,
onde acabou o branco,
ele aciona,
entendeu?
Tem script que é assim,
não sei se o mouse
que ele vai usar
uma porcentagem
pequenininha aqui do fim
ou se ele vai esperar
mesmo ele sair, né?
Mas é legal usar, né?
Essa questão aqui, né?
Você pode pôr um tempo
aqui também, né?
Então,
depois aí de
20 segundos,
se a pessoa for sair,
aí aparece pra ela,
entendeu?
Não,
pra não ser uma coisa
imediata, né?
Entendeu?
Você ia perguntar
mais alguma coisa?
E no caso
do dispositivo móvel,
como é que funciona
isso, Luiz?
É,
o dispositivo móvel,
a questão de sair,
eu acho que ele não pega, né?
A questão do sair ali,
ele vai ser mais
a questão mesmo
de você usar
o de rolagem ali, né?
Porque eu não sei,
a não ser que você,
ele pegue assim,
o que eu falei, né?
Se ele não pegar
que saiu aqui,
ele pegar uma porcentagem
de toque,
por exemplo,
o clique e o toque
é a mesma coisa.
Você tocou
ou clicou
ou moveu assim,
você moveu o seu dedo
pra 10%
do fim da página,
do topo da página,
aí ele aparece,
entendeu?
Mas deve ser algo
desse tipo, né?
Acho que no móvel
é melhor você usar
a questão
da interação aqui, né?
Se a pessoa pegou
e rolou, né?
Sim, sim,
faz sentido.
Acho que pros dois, né?
Por isso que o topo
também é legal
esse tempo
pra dar um tempo
pra pessoa.
Sabe por quê, Thiago?
A ideia é não ter
o call to action
só ali, né?
É você ter que
ir na página também.
Então imagina aqui,
tem um botão aqui,
agende um horário,
eu posso exibir um focus
pra mostrar esse link
também pra ela.
Então ela vai rolar
isso daqui pra baixo,
ela vai,
esse botão vai sumir
a tela pra ela, né?
Ela vai rolar
e aí lá embaixo
eu reforço.
Quando chegou no fim,
eu posso mostrar
um pop-up ali,
ô fulano,
quer agendar um horário
comigo?
Entendeu não?
Ou tão preciso de ajuda,
agende um horário comigo.
A questão é você
nunca depender
de um call to action
só, entendeu não?
Entendi, sim,
faz sentido.
Eu vi que no site
de vocês lá,
vocês usam
essa estratégia aí, né?
Sim.
Se eu não me engano,
o RD esteja também
no blog deles,
antigamente, né?
Faz tempo que eu não
acesse o blog deles,
eles tinham isso também.
Sim.
É porque aí,
Tiago, assim,
essa questão, assim,
é você colocar no mundo
e medir, né?
Até então,
a gente media
pela conversão.
Então,
eu coloquei
o call to action
de horário,
por exemplo,
assim,
graças a Deus
meu horário
tá lá pra frente
do agendamento.
Mas como que eu sei
que tá bom?
Porque eu sempre
tenho horário
na minha agenda
agendado.
essa que é a minha métrica,
vamos dizer assim, né?
Lá no clarity,
você percebe
se a pessoa
passou o mouse
por aqui
ou se ela rolou
muito rápido.
Lá você percebe
isso daí.
Ele grava
a pessoa interagindo.
Então,
você pega
o seu tema
às pessoas ali
e vê como é
que ela interagiu
com isso daí, né?
Então,
você percebe,
cara,
que assim,
apareceu o pop-up
e é na hora,
cara,
na hora a pessoa
vai lá e fecha
esses pop-ups
de formulário.
Os pop-ups
de link
já tendem a ser
um pouco diferente.
Muitos sites também
usam como se fosse
um banner, né?
Vamos dizer assim.
Mas ele não
incomoda tanto
e ele não tá pedindo
nada, né?
Então,
é diferente, né?
É bom ficar atento.
É bom colocar,
testar, né?
Testa e mede,
entendeu?
Sempre testar e medir.
Pessoal,
beleza?
Beleza que,
então,
essa parte aqui?
Eu vou pular
essa parte aqui
por enquanto,
já que eu tô usando
colher dados, né?
Eu vou passar aqui
pra gente continuar
como se fosse
eu fazer um formulário.
Depois eu volto
e faço a parte
do link.
Ô, Luiz.
Oi.
Você só pode
colocar uma opção aí.
Aqui?
Só uma?
20 segundos
na hora que for sair.
Não coloca, né?
Só uma.
Só uma.
Tá certo.
Aí aqui, pessoal,
vou continuar aqui, ó.
O Malte que pergunta
pra você assim, ó.
Beleza, Luiz.
Você quer exibir um formulário.
Deixa eu pegar o formulário
só pra gente poder ver
como é que fica as opções ali, ó.
Deixa eu escolher aqui
o formulário.
A gente já volta,
já explica melhor pra vocês
essa parte aqui, tá bom?
Newsletter.
Aí o Malte que pergunta aqui, ó.
Qual é o estilo
que você quer usar
nesse formulário?
Uma barra.
Então, ele vai
mostrar o formulário
pra baixo, né?
Deixa eu pôr aqui o...
Então, é uma barra.
Você quer...
Aqui, ó.
Inferior, por exemplo.
Olha lá.
Já ficou quebradinho ali já.
O meu tema
tenta formatar, né?
Essa barrinha, ela vai ficar embaixo
ou vai ficar em cima?
Olha lá.
Na parte de cima aqui
que vai atrapalhar o meu menu, né?
O meu menu aqui de cima.
Tá vendo aqui em cima
que apareceu uma barrinha
branquinha aqui em cima?
Ela pode ser
um modal
que é o pior
que é esse daqui, né?
E você pode pôr ele
onde você quiser, né?
Então, eu escolhi um formulário
que já vem aqui, ó.
Então, ele fica...
Fica desse jeito, né?
A notificação
que aparece aqui, ó.
Olha lá.
Que essa aqui...
Essa que eu falei pra vocês
que foi a campeã de clique
no meu site, né?
Esse xzinho aqui, ó.
Então, essa aqui, né?
Você pode colocar
lá onde você quiser ali, né?
Lembrando que talvez
de vocês aí
é questão de medir, tá, gente?
Talvez tenha uma rejeição grande
porque às vezes
fica no...
Atrapalha o conteúdo aqui
e a pessoa clica.
Às vezes a pessoa nem clica
porque ela não quer se inscrever.
É que tá no meio,
tá atrapalhando a leitura dela, né?
E tem a página cheia
que eu acho que é o...
O supra-sumo aí do...
Aí o custódio.
Aí esse aqui, custódio,
se ele pudesse dar um tiro
assim, ele dava, né?
No pop-up, né?
Que daí você...
Você excluiu praticamente
todo o site do cara
e falou assim,
olha, eu quero que você faça isso, né?
Então, o modal já é ruim, né?
Fazendo dessa maneira aqui.
Imagina o tela cheia.
Hoje em dia já não cola, tá, gente?
Inclusive, pessoal,
pra quem gosta aí de minerar aí
o Search Console lá do Google,
ele dá um alerta pra você
quando ele vê que você tem isso daqui, ó.
Um modal, né?
O que é um modal, né?
Você escurece o fundo da página
e deixa um elemento
com contraste muito grande.
Ou uma notificação cheia.
Ele alerta você lá.
Ele vai falar assim,
olha, eu...
Até porque o Google vai renderizar
a sua página
pra poder indexar ela, né?
É bom ficar atento isso daí, tá?
Então, o pop-up
pode atrapalhar um pouquinho
também o seu SEO aí
se você não utilizar ele bem, né?
Por isso que é bom dar um atraso,
não carregar ele logo de cara,
espera a pessoa navegar por ele,
aí você mostra, né?
Esses que são mais invasivos,
eles tendem a atrapalhar mesmo.
Então, o maldito tem
esses tipos de pop-up aqui, né?
E aqui embaixo, ó,
você pode vir aqui
e escolher as cores, né?
Então, vamos supor,
vamos pegar aqui a cor primária.
Vamos pegar um...
Olha lá, uma cor primária.
Ele vai mostrar aqui
o contorno, né?
Do pop-up.
A cor do texto.
Então, vamos pegar a cor do texto
que eu vou deixar o texto preto.
Olha lá.
A cor do botão.
Então, eu quero deixar
o meu botão meio laranja.
Olha lá.
E a cor do texto do botão
eu vou deixar no branco.
Olha lá.
Eu não estou com a minha
escala cromática aqui,
mas a gente vai usar ela depois
na aula de design
de landing page,
design de e-mail.
É uma roda, assim,
que tem as cores
e as combinações,
as melhores combinações
para as cores, né?
Mas vamos supor
que seja isso aqui, né?
Eu acho que no caso
lá é com laranja.
Eu acho que ele vai pedir
um azulado,
um azulado meio esverdeado
aí para combinar com laranja.
Então, eu vim aqui
e montei o meu pop-up.
Que nem a Rose falou ontem, né, Rose?
É o mais bonito do mundo?
Não é.
Mas funciona, né?
E funciona
de maneira simples,
discreta aqui também, né?
Mas eu coloco para vocês.
Coloca aí no site de vocês
e vê o que vai acontecer, né?
Vê aí o que vai...
o que vai dar, né?
Essa opção aí.
Aí, pessoal,
eu posso vir aqui
e colocar um título.
Por exemplo,
receba conteúdo VIP.
Então, o Maldico vai mostrar
um título ali lá em cima, ó.
Receba conteúdo VIP.
Ou participe da minha newsletter, né?
Receba um e-book.
Vamos supor que seja um pop-up.
A Rosa vai oferecer o e-book dela, entendeu?
Eu posso ainda vir aqui
e escrever mais uma linha embaixo, né?
Receba conteúdo VIP.
Isso é...
Oferecido na...
Oferecido
na newsletter.
Aí o Maldico vai
pôr uma linhazinha embaixo ali, ó.
Você pode escolher a fonte, né?
Algumas fontes.
Você pode vir aqui e colocar, né?
De acordo aí com o seu design.
E caso você tenha realmente
muita necessidade,
aqui você pode escolher
qual formulário
que você quer exibir ali, né?
Esse campo aqui, por exemplo, ó.
Esse formulário tem três campos, ó.
Esse aqui já tem um só, tá vendo?
Só peço ali o e-mail mesmo.
Geralmente, para newsletter, é assim, né?
Você pode vir aqui
e usar um CSS.
O problema de você usar um CSS
é que você vai ter que debulhar aqui
e ver todas as classes CSS
que o Maldico usa no Fox
para que você possa vir aqui
e customizar.
Então, assim,
é possível customizar o Fox
desde que você manje de CSS.
É um dos lugares
que o Maldico deixou você vir aqui.
Ixi, apertei um botão voltar.
Se não queria aqui.
Facilmente
e usar o CSS.
Beleza, pessoal?
Essa questão do focus?
Deixa eu cobrir de novo.
Alguma dúvida aqui
em relação a coletar dados?
Não, não.
Vou pegar aqui o newsletter
e eu vou pôr
notificação.
Alguma dúvida aqui, pessoal?
Posso continuar?
Em relação a que é esse daqui?
Aí, o que acontece, né?
Esse aqui é o coletar dados.
Então, eu vou usar um...
Sempre vou usar um...
Ah, aqui também, ó.
Você pode vir aqui
e usar um editor, né?
Para que você possa
vir aqui e...
E customizar, né?
O conteúdo aí
do seu focus, né?
Caso você não queira usar
aquele padrãozinho
do Maldico.
Ele até fala aqui, né?
Que você vai usar esse...
Esse token aqui, ó.
Foxform.
Que é para ele
poder exibir depois
ali o formulário
para você.
Eu, particularmente,
não uso muito
isso daqui, não.
Isso aqui dá muito pauzinho.
E tem o HTML, né?
Onde você pode vir aqui
e pôr o HTML customizado.
O problema...
E pode pôr o CSS também, né?
O problema desse daqui
é que o Maldico
vai pôr um frame
no seu pop-up.
Então, você já vai ter
que montar o design dele
considerando que vai ter
esse frame aqui, né?
Esse...
O seu pop-up
vai ser exibido
desse X para baixo.
Então, às vezes,
tem que customizar ele
considerando
esse aspecto
do design
do focus aqui, né?
Então, fica aí
a critério de vocês.
Esse daqui
é o modo mais fácil.
Vamos chamar aí
do modo no code, né?
Você vem aqui
e consegue montar
um pop-up
sem escrever código, né?
E tem um pop-up
funcionando no seu site.
Alguém tem alguma dúvida
aqui, pessoal?
Em relação a esse...
Esse coletar dados
do focus?
Tudo tranquilo?
Vamos para o próximo
aqui, então.
Exibir uma notificação.
Aí já é diferente.
Eu não vou
escolher aqui
um formulário.
Eu só vou mesmo
exibir uma notificação,
literalmente.
Tem os mesmos parâmetros
aqui, né?
Quanto tempo que você
quer esperar
para que a pessoa
possa visualizar,
tudo, né?
Aonde que você
quer exibir
essa notificação, né?
Que só não vai ter
o formulário ali, né?
Ela só vai mostrar
mesmo aqui
esse pop-up aqui.
O que é legal aqui, né?
Você vai poder
vir aqui também
e usar o editor, né?
Para você poder
vir aqui e colocar
um texto mais elaborado
e também um HTML.
Caso você tenha
um HTML customizado,
aí já fica legal, né?
Você usar aqui
sem o formulário.
Só para exibir
um botão mesmo,
exibir um...
Aplica aqui
um cupom.
A pessoa só clica
e já aplica
o cupom para ela, né?
Então, é...
Já é uma evolução aí.
Então, a notificação,
pessoal,
ela é a mesma coisa
do formulário lá,
porém, né?
Ele não vai...
Ele não vai...
Te dar a opção aqui
de escolher um formulário,
tá bom?
Mas você pode vir aqui...
Geralmente,
isso aqui você vai usar
com a opção editor
ou com a opção
HTML mesmo, né?
Você vir aqui
e colar um HTML
mais customizado.
Alguma dúvida aqui, pessoal?
Em relação aqui
à notificação aqui?
Exibir uma notificação?
E por fim,
a gente tem aqui
o enfatizar um link, né?
Deixa eu pegar aqui, ó.
Eu vou exibir
como barra.
Inferior.
O problema é que o meu tema
ele vai bagunçar tudinho aqui
esse pop-up aqui.
Olha lá.
Então,
esse que eu falei pra vocês, né?
Esse aqui eu acho
que é o focus mais legal, né?
De você poder utilizar
no seu site aí.
Que ele vai ter
os mesmos parâmetros
aqui do foco
do formulário todo, né?
Você vai poder
deixar a pessoa
ocultar ele ou não.
Você vai
deixar ele
ele seguir a página, né?
Então, a pessoa vai rolar
a página, ele vai rolar
a página junto, né?
Que é o pegajoso aqui, né?
O empurrar página
pra baixo,
ele vai ser exibido
depois do corpo da página.
Senão, ele vai comer
um pedacinho da sua página ali.
Um rodapé seu, por exemplo.
Ele fica por cima
de um rodapé.
Então, se você marcar
o empurrar
a página pra baixo, né?
Ele vai pegar
todo o controle da sua página
e vai ser exibido
logo depois.
Então, ele não vai ficar
por cima de nada.
aqui você pode vir aqui
e ajustar um tamanho
pra ele, né?
Ele tem um tamanho médio
e um tamanho grande.
Você pode também
aplicar aqui as cores, né?
A cor do texto.
Ele vai
ter um botão ali, né?
Vamos pôr o botão preto
e a cor do botão branco.
Olha lá.
Deixa eu pegar
uma cor mais chamativa aqui.
Então, a Rosa
quer fazer um call to action
lá pro e-book dela, né?
Então, ela vai poder
fazer esse alerta aqui
e espalhar aqui
ao longo do...
Baixa o e-book.
E aqui ela vem
e coloca, né?
Htps.com.
Google.com.
Então, você vai
mostrar aqui
o seu e-book.
Um link
pro e-book
ao longo do site, né?
O mouse que tá colocando
isso aqui no seu site.
Se a pessoa
clicar nesse botão,
o mouse que vai
parar de exibir
esse banner pra ela, né?
E se você marcar lá
as UTMs,
ele vai aplicar
a UTM nesse link
pra você aqui.
Pessoal,
alguma dúvida aqui
em relação também
a esse...
a esse pop-up aqui?
Sem dúvidas?
Então, beleza.
Eu vou marcar aqui,
vou salvar esse cara aqui, ó.
O focus,
ele vai funcionar
do mesmo modo
que o formulário.
Ele te dá
um script aqui, né?
Então, eu vou copiar
esse script
e colar ele
em algum lugar
no meu site.
Um formulário,
eu tenho que...
Onde eu colar o script
é ali que vai aparecer
o formulário.
O focus, não.
Independente
de onde eu colar ele,
ele vai ser um pop-up.
Ele vai aparecer
ou no cantinho
ou na barrinha de baixo.
Então, não tem
uma ordem específica
pra você poder inserir.
Você pode inserir
em qualquer lugar
do seu site
esse script aqui.
Então, Luiz,
eu uso o Elementor.
Você pode carregar lá
aquele componente HTML
do Elementor,
arrasta ele
e cola isso
e cola lá dentro.
O Maude
vai mostrar pra você
o focus naquela página.
Tem o tag manager.
Ah, Luiz,
eu quero exibir
em todas as páginas.
É só você ir
pelo tag manager mesmo
e por lá
a gente configura
pra poder exibir
em todas as páginas.
Mas o focus
vai ser sempre assim,
tá, gente?
Ele vai ser sempre
por script.
Ele não tem
aquela opção
manual, né?
Que tem o formulário
que a gente conversou
que não é tão recomendado assim.
É uma versão
mais automática, né?
Essa daqui.
E aonde você colocar
esse focus aqui
vai aparecer na página.
A página que não tiver
esse script
não vai aparecer o focus,
tá bom?
Pessoal,
alguma dúvida aqui
em relação ao focus?
Desanimei vocês
com o pop-up, gente?
Minha função é essa, viu?
Eu tenho que falar mesmo.
Não vou falar assim.
Gente,
coloca aí que é legal, tá?
Assim,
eu mostro que tem, né?
Vai ter a sua utilidade,
mas é bom vocês
ficarem bem atentos aí
em como que está
performando aí
o seu pop-up, né?
Alguma dúvida aqui?
Se você colar ele
no Elementor,
ele não aparece
onde você quer
que ele apareça, não, né?
Ele obedece
a mão de cabelo, né?
Obedece o mão.
E você cola lá
no HTML do Elementor.
No HTML,
igual o formulário
automático também.
Sempre usa
o componente HTML
do Elementor
pra poder colar ele.
Essa, pessoal,
é a maneira mais simples, né?
Assim da gente fazer
essa inserção
de um pop-up, né?
É lógico,
daí você vai falar assim,
Luiz,
mas no Elementor
eu posso trabalhar
o design.
Beleza, né?
O que eu falei, pessoal,
o pop-up não é crime,
mas pensa bem
pra colocar,
porque ele pode
realmente atrapalhar, né?
Depende muito
da estratégia.
E mede, né?
O que que é medir?
Ó, Luiz,
eu fiz aqui um teste,
eu coloquei um pop-up
pra encher uma semana
com o pop-up.
Teve três pessoas,
eu tive mil acessos
na página,
três pessoas
preencheram o pop-up.
Não compensou.
Não valeu a pena, né?
E ver, né?
assim,
ah, Luiz,
eu peguei aquele
call to action
no pop-up,
a Rose pegou
aquele link
que tava no botão
e ela pôs o menu dela,
pôs no rodapé dela,
pôs na barra lateral
com a capa do livro,
ela pôs ao longo
dos artigos dela.
Ah, Luiz,
depois que eu fiz isso aí,
eu tive mil acessos
e tive duzentas pessoas
que...
Então,
o pop-up não resolveu, né?
Deixa sem o pop-up mesmo.
A questão é medir, tá, gente?
Tem que sempre medir.
Marketing é baseado em métrica.
Colocou um recurso.
Funcionou ou não funcionou?
É isso, né?
Funcionar no sentido assim,
as pessoas caíram, né?
As pessoas preencheram?
Não.
Então, tira, né?
Vai estar atrapalhando você
ele mesmo.
Só ficar atento a isso, tá?
Alguma dúvida, pessoal,
aqui nessa aula?
Posso ficar tranquilo?
Então, beleza.
Pessoal,
pode falar, Tiago?
Não, beleza.
Pode continuar.
Então, daí a gente
encerra agora
a aula das duas.
Daqui a pouco
a gente volta aqui
na aula das três, então,
tá bom?
Vou publicar.
Beleza, beleza, Luiz.
Mas essa vai seguir
nos horários.
Acho que foi a primeira aula
até hoje.
É que o Fox
é pouquinha coisa, né?
Assim, tem
pouquinha coisa no Fox,
mas acho que foi a única
que a gente conseguiu
seguir o horário ali, hein?
Essa aula extra
de amanhã
que você falou
vai ser às oito da manhã
até que horas, Luiz?
Eu acho que
mais ou menos uma hora,
até umas nove horas
a gente consegue
finalizar ela.
É só pegar lá os...
A gente vai pegar os bounces
do Amazon 6
e jogar no E-N2N
pra poder processar
os dados ali.
Tem alguns...
Ah, beleza.
Tem alguns truques lá de...
É truque do E-N2N mesmo,
assim.
O workflow é simples.
É mais como processar
a informação mesmo, sabe?
Acho que é o...
Você vai mandar
o link dessa aula
e você vai mandar
lá no grupo também?
Vou mandar.
Ah, beleza, então.
Beleza.
Esse é só pra quem
é aluno do curso, tá?
Esse não vai ser aberto, tá bom?
Show de bola.
Pessoal, beleza, então.
Daqui a pouco
entra no outro link lá, tá?
Eu já pus no grupo, né?
Mas eu comento pra vocês lá,
tá bom?
Beleza.
Um abraço aí.
Um abraço.
