---
tipo: transcricao-aula
curso: Formação - Promova Web
especialista: Luiz Eduardo Oliveira Fonseca (Promovaweb)
modulo: "05. Automação de Marketing"
submodulo: "1.01 - Configurações do Mautic"
tag: "#F406"
message_id: 408
tamanho_mb: 313.88
atualizado: 2026-10-19
---

# #F406 02. Como o Mautic funciona

- **Curso:** [[cursos/formacao-promova-web/CURSO|Formação - Promova Web (Luiz Eduardo Fonseca)]]
- **Módulo:** `05. Automação de Marketing` | **Submódulo:** `1.01 - Configurações do Mautic`
- **Tamanho do Arquivo Original:** `313.88 MB`
- **Cérebro de Referência:** [[cerebros_referencias/Luiz_Eduardo_Promovaweb/PERFIL_E_FRAMEWORKS|Dossiê Promovaweb]]
- **Voltar ao Índice:** [[cursos/formacao-promova-web/00_INDICE_FORMACAO_PROMOVA_WEB|Índice de Aulas]]

---

## ⏱️ Transcrição Detalhada com Carimbos de Tempo

[00:00 - 00:09] Pessoal, nessa aula de hoje aqui, a gente vai falar sobre como o Mautic funciona.
[00:10 - 00:14] Todo mundo aqui eu acho que já usa o Mautic, já tem algum tipo de contato com o Mautic, né?
[00:15 - 00:25] Mas a Sarah que tá aqui me ajudando aí, a Sarah vê que vira e mexe aparece alguém que já usa o Mautic ou que não tem muito contato com o Mautic
[00:25 - 00:30] e não entende como é que ele funciona, não entende ali os pormenores do Mautic, vamos dizer assim, né?
[00:30 - 00:32] Como que é a estrutura dele.
[00:33 - 00:38] E é importante entender a estrutura dele pelo seguinte motivo, né?
[00:38 - 00:40] Assim de...
[00:40 - 00:49] Entendendo a estrutura dele, você vai saber aonde ele quebra, o que quebra, o que funciona, como que você vai escalar ele,
[00:50 - 00:54] como que você vai inserir dados nele, como que vai sair dados dele.
[00:55 - 01:04] Então é interessante conhecer essa arquitetura do Mautic, até pra facilitar aí a vida, né?
[01:04 - 01:09] De quem tá querendo se tornar aí um consultor também, ou de novo, né?
[01:09 - 01:17] Quem trabalha como agência, como freelance e precisa defender ali o Mautic, é importante entender como é que funciona essa estrutura.
[01:17 - 01:24] E muitas vezes, pessoal, assim, cansado de ver nesses seis anos aí, o Mautic...
[01:24 - 01:28] Ah, Luiz, o Mautic tá lento, o Mautic não funciona, o Mautic tá quebrado.
[01:29 - 01:35] Justamente por não entender a estrutura e não entender o modo como ele vai funcionar, né?
[01:35 - 01:38] É uma ferramenta fantástica, né?
[01:38 - 01:39] Muito boa mesmo, assim.
[01:39 - 01:46] Eu sou um entusiasta do Mautic, mas eu comecei a gostar mais dele depois que eu entendi, né?
[01:46 - 01:51] Como é que ele funciona, como que a gente pode configurar ele e pôr o bicho pra funcionar.
[01:51 - 01:59] Eu acho que todo mundo aqui tem um Mautic funcionando.
[02:00 - 02:04] E eu vou mostrar pra vocês, assim, o Mautic é dividido em duas partes, vamos dizer, né?
[02:04 - 02:09] O Mautic é um sistema muito complexo em termos de desenvolvimento, né?
[02:09 - 02:10] Ele é muito complexo mesmo.
[02:11 - 02:12] E ele é dividido em duas partes.
[02:12 - 02:14] Você tem o front-end e o back-end.
[02:15 - 02:24] O legal do Mautic é que o que é pesado, o que é demorado, o que é problemático, ele colocou no back-end pra poder funcionar.
[02:24 - 02:25] Que, no caso, eles são as crons.
[02:26 - 02:32] Todo o restante, e geralmente a gente vai trabalhar com um input de dados, fica no front-end.
[02:33 - 02:35] Então, quando vocês pensarem no Mautic, vocês têm que pensar o seguinte.
[02:36 - 02:38] É como se eu tivesse dois sistemas ali funcionando.
[02:39 - 02:43] Tem um sistema que vocês veem, que é a telinha que a gente tá acessando.
[02:43 - 02:44] Eu coloquei aqui o admin, né?
[02:44 - 02:46] Que é aquele painel que a gente abre.
[02:46 - 02:49] Os formulários que as pessoas acessam.
[02:49 - 02:50] As landing pages.
[02:50 - 02:51] Tem o tracking.
[02:51 - 02:53] Tá colhendo ali a abertura de e-mail.
[02:53 - 02:55] Páginas visitadas.
[02:55 - 02:55] Tem a API.
[02:56 - 02:59] Quem usa aí o N2N, que tá imputando dados ali dentro do Mautic.
[03:00 - 03:03] Quem usa as landing pages do próprio Mautic.
[03:03 - 03:08] Eu não sou muito fã, mas tem muita gente que usa a landing page do Mautic.
[03:08 - 03:09] E tem o Focus, né?
[03:09 - 03:10] Aqueles pop-ups também.
[03:10 - 03:12] Eu gosto bastante do Focus.
[03:12 - 03:19] Apesar de ter o Elementor aí, que monta uns pop-ups muito bonitos aí.
[03:19 - 03:21] Eu acho que o Focus, ele faz bem o seu.
[03:22 - 03:23] Isso aqui, pessoal.
[03:23 - 03:24] Essa parte do front-end.
[03:25 - 03:26] É o que a gente tá vendo.
[03:27 - 03:31] E é o, vamos dizer assim, o processo mais leve do Mautic.
[03:32 - 03:34] É onde, geralmente, a gente não tem problema.
[03:35 - 03:37] Então, às vezes, só porque o Mautic tá abrindo.
[03:37 - 03:40] Ah, Luiz, loguei no meu Mautic.
[03:40 - 03:44] Não quer dizer que esse back-end esteja funcionando.
[03:45 - 03:46] E o contrário também.
[03:46 - 03:46] E o contrário também.
[03:46 - 03:49] Às vezes, quebra o front-end, mas o back-end tá funcionando.
[03:50 - 03:53] Então, é importante entender que vocês têm que lidar com dois Maltics.
[03:54 - 03:55] São duas realidades.
[03:55 - 03:59] Às vezes, trava alguma coisa, você não consegue identificar no front-end.
[04:00 - 04:05] Tem que ir lá no servidor, olhar o log e ver que, putz, teve um segmento aqui que travou.
[04:05 - 04:06] Teve uma campanha que travou.
[04:07 - 04:11] Então, quando a gente lida com o Mautic, eu tenho que sempre lidar com esses dois sistemas.
[04:12 - 04:14] E ainda bem que o Mautic foi feito assim.
[04:14 - 04:19] Daqui a pouco, eu vou mostrar pra vocês os três modos que a gente pode fazer o deploy do Mautic.
[04:19 - 04:21] Que a gente pode pôr o Mautic pra rodar.
[04:22 - 04:26] E o interessante do Mautic é que, assim, ele não foi desenhado dessa maneira.
[04:26 - 04:35] Mas, como ele é bem feito nesse sentido, acabou que foi possível a gente poder utilizar o Mautic em diferentes maneiras.
[04:36 - 04:37] Então, sim, pessoal.
[04:37 - 04:39] O que tem que ficar de lição pra vocês aqui é o seguinte.
[04:39 - 04:42] Quando alguém fala assim, ó, Luiz, não tá funcionando.
[04:42 - 04:49] Não é porque você conseguiu olhar no seu front-end, logou, olhou o e-mail, que tá funcionando.
[04:49 - 04:54] Lembre-se que também existe esse outro Maltic, que é o que roda no back-end.
[04:55 - 04:58] Que você vai ter ali as crons, todas elas.
[04:58 - 05:01] Na próxima aula hoje, que a gente vai falar sobre as crons.
[05:01 - 05:03] E também as webhooks de saída, né?
[05:03 - 05:07] Aqueles webhooks que você envia informação pra algum outro sistema.
[05:08 - 05:09] Então, é importante notar isso.
[05:10 - 05:15] Às vezes, pessoal, na hora de você rodar um comando na mão, lá no terminal, no back-end,
[05:16 - 05:20] você esquece de permissão de arquivo, você esquece de alguma coisa, né?
[05:20 - 05:22] E aí você quebra o front-end.
[05:22 - 05:25] Então, o Maltic fica inacessível, vamos dizer assim.
[05:26 - 05:29] E é bom entender essa divisão, tá?
[05:30 - 05:33] Quem usa muito o WordPress, usa...
[05:33 - 05:36] O WordPress também tem Chrome, também tem um processo de back-end ali.
[05:36 - 05:38] Mas é muito diferente do Maltic, né?
[05:39 - 05:43] Então, a gente acaba falando assim, ó, Luiz, se eu tô entrando no WordPress, ele tá funcionando.
[05:43 - 05:44] E é verdade.
[05:44 - 05:46] Mas no Maltic não é assim, tá, gente?
[05:46 - 05:51] Você tá acessando ele, não necessariamente significa que ele esteja funcionando.
[05:51 - 05:56] Ele pode tá tudo parado, não disparando e-mail, ele pode não tá rodando campanha,
[05:56 - 05:59] ele pode não tá rodando segmento, mas você navega normalmente nele,
[06:00 - 06:01] dá uma impressão ali que tá tudo bem.
[06:03 - 06:03] Tá certo?
[06:03 - 06:07] A gente geralmente acha que o Maltic tá ruim quando não loga.
[06:08 - 06:08] Mas não, né?
[06:08 - 06:10] Eu tenho dois lugares pra olhar, né?
[06:10 - 06:12] O não logar é pior, né?
[06:12 - 06:15] Porque daí você perde mesmo ele, vamos dizer assim.
[06:16 - 06:18] Mas às vezes você consegue navegar no seu Maltic normalmente,
[06:18 - 06:24] mas ele não tá processando nada, ele não tá executando nenhuma ação aí.
[06:25 - 06:29] Alguém tem alguma pergunta, alguma dúvida, algum comentário sobre essa divisão do Maltic?
[06:29 - 06:31] Do front-end do Maltic e o back-end do Maltic?
[06:35 - 06:39] O Thiago perguntou, é possível que aconteça um conflito?
[06:40 - 06:47] É, assim, a maioria dos sistemas hoje, Thiago, eles são divididos mesmo, né?
[06:47 - 06:50] Assim, justamente pra que um item não pare outro, né?
[06:51 - 06:57] Então, no pior dos casos, assim, eu prefiro que o meu Maltic não envie um e-mail por algum problema
[06:57 - 07:00] do que eu não consiga acessar ele, né?
[07:00 - 07:06] Então, assim, na hora de você escolher uma coisa ruim, a gente escolhe a menos pior, né?
[07:07 - 07:11] Então, assim, menos pior, eu consegui acessar o Maltic, né?
[07:11 - 07:14] Então, eles são divididos mesmo, né?
[07:14 - 07:17] Agora, você tem que fazer dois diagnósticos, né?
[07:17 - 07:21] Quando você vai olhar o Maltic e vai ver se tá funcionando, são dois diagnósticos.
[07:21 - 07:29] Uma no front-end é abrir o painel dele, abrir as telinhas, editar um formulário, editar um e-mail,
[07:29 - 07:35] abrir um contato, editar um contato, pra verificar se no front-end tem algum problema.
[07:36 - 07:38] Às vezes, ali mesmo, já cruza o problema.
[07:39 - 07:41] Quando você faz upgrade, quando você faz migração,
[07:42 - 07:43] ou então, enfim, né?
[07:43 - 07:47] Ele montou um segmento lá e pôs alguma data inválida, ele quebra também.
[07:48 - 07:51] Quem trabalha com API, sincroniza informações através de API,
[07:52 - 07:55] sabe que data é um problema, né?
[07:55 - 07:57] O N2N, graças a Deus, resolve muito bem esse problema pra gente.
[07:58 - 08:02] Mas, às vezes, só o fato de você salvar uma data errada no Maltic é o suficiente
[08:02 - 08:04] pra você não editar um contato, nem abrir um contato.
[08:05 - 08:08] Então, assim, putz, é um problemão isso daí, né?
[08:08 - 08:09] Ele não trata muito isso.
[08:10 - 08:13] Infelizmente, ele não executa muito bem algumas coisas.
[08:13 - 08:16] Mas a gente consegue, sabendo que ele tem esse problema,
[08:16 - 08:17] a gente consegue tratar antes, né?
[08:18 - 08:19] Mas, assim, às vezes você não consegue identificar.
[08:20 - 08:21] Você vai abrir o contato, tá abrindo.
[08:21 - 08:23] Você vai mexendo no formulário, tá mexendo.
[08:24 - 08:27] Às vezes, você manda e-mail de teste pela interface e o e-mail sai.
[08:28 - 08:28] Entendeu?
[08:29 - 08:34] O problema, às vezes, tá nesse segundo ambiente,
[08:34 - 08:35] que é o back-end ali.
[08:35 - 08:37] Às vezes, é ali que a Chrome tá rodando.
[08:38 - 08:40] Ou algum comando, PHP, faltou memória.
[08:41 - 08:43] Tem uma série de problemas que pode dar ali.
[08:43 - 08:48] E que, às vezes, não reflete ali no front-end.
[08:53 - 08:54] Do WordPress pro Malte.
[08:55 - 08:59] Porque, assim, o WordPress, ele é um sistema...
[08:59 - 09:01] Assim, o WordPress, ele não usa nenhum framework.
[09:01 - 09:03] O WordPress, ele é extremamente testado.
[09:04 - 09:07] O WordPress, eles preferem lançar, não lançar o WordPress,
[09:07 - 09:09] do que lançar um WordPress bugado.
[09:09 - 09:11] O Malte já é outra história, né?
[09:11 - 09:12] Assim, já é um...
[09:12 - 09:13] São outros 500 ali.
[09:14 - 09:15] Então, assim...
[09:15 - 09:17] Diferencia em várias coisas, né?
[09:17 - 09:20] O WordPress, em teoria, é um sistema muito mais simples do que o Malte.
[09:20 - 09:24] Apesar de você ter um mundo de possibilidades com o WordPress também,
[09:24 - 09:26] tecnicamente, ele é mais simples.
[09:26 - 09:28] O modo como ele funciona, né?
[09:28 - 09:30] O Malte já é muito mais complexo,
[09:30 - 09:32] porque é um sistema complexo mesmo, né?
[09:32 - 09:34] Onde a automação trafega muito dados no Malte.
[09:34 - 09:37] Então, assim, ele é bem diferente no WordPress nesse sentido.
[09:38 - 09:39] Desde a configuração do servidor,
[09:40 - 09:43] até o modo como a gente faz a manutenção dele, né?
[09:43 - 09:44] Um servidor que roda o WordPress,
[09:45 - 09:46] geralmente não roda bem o Malte.
[09:47 - 09:49] Roda o Malte, mas não roda bem, né?
[09:50 - 09:53] Então, assim, eles são bem diferentes mesmo nesse sentido, né?
[09:53 - 09:54] O WordPress, o Malte.
[09:55 - 09:57] Apesar de os dois serem feitos em PHP,
[09:57 - 09:59] apesar dos dois usarem o MySQL,
[09:59 - 10:02] apesar de você poder ter um Apache, um Nginx,
[10:02 - 10:06] apesar de parecer ser muito igual,
[10:06 - 10:08] eles são totalmente diferentes, né?
[10:08 - 10:09] Nesse sentido, né?
[10:09 - 10:13] O que eu gostaria que tivesse no Malte
[10:13 - 10:15] em relação ao WordPress é mais ali o processo,
[10:15 - 10:17] a maneira como eles gerenciam mesmo, né?
[10:17 - 10:19] A ferramenta, o sinlease.
[10:20 - 10:23] Às vezes, no Malte, a gente tem que descobrir muita coisa ali,
[10:24 - 10:26] coisa que no mundo do WordPress realmente não acontece.
[10:26 - 10:27] Mas é o modo como ele funciona.
[10:28 - 10:30] É um sistema complexo demais, né?
[10:30 - 10:30] Demais, assim.
[10:31 - 10:33] Por ele ser bom, ele é complexo.
[10:33 - 10:34] Não tem como não ser, né?
[10:35 - 10:37] Mas, assim, os dois têm...
[10:37 - 10:41] Cada um tem as suas peculiaridades aí, né?
[10:42 - 10:43] Alguém tem mais alguma pergunta?
[10:44 - 10:45] Ah, o Thiago, aqui ainda,
[10:45 - 10:47] se o problema for no front-end, é mais fácil de analisar.
[10:47 - 10:48] Sim.
[10:48 - 10:50] No caso do back-end, eu tenho que olhar o log.
[10:50 - 10:52] Daqui a pouco eu vou mostrar para vocês aqui
[10:52 - 10:54] como é que eu olho o log na próxima aula
[10:54 - 10:55] quando a gente for ver o Chrome.
[10:55 - 10:59] Mas, assim, no front-end é mais fácil.
[10:59 - 11:02] Não logou ou alguma coisa não abriu,
[11:02 - 11:03] você fala, opa, tem coisa errada aqui.
[11:04 - 11:08] No back-end, você já percebe que você agendou o e-mail e não saiu,
[11:09 - 11:11] você criou um segmento e ele não foi preenchido,
[11:12 - 11:15] você configurou uma campanha e aquela campanha não rodou.
[11:15 - 11:18] Aí você fala, putz, isso aqui roda no back-end, né?
[11:18 - 11:19] Então, a gente vai lá e olha no log do back-end.
[11:20 - 11:23] Nesse sentido que é um pouco mais complicado
[11:23 - 11:25] da gente identificar o problema.
[11:25 - 11:28] Mas é interessante saber que tem essas duas divisões.
[11:29 - 11:30] Alguém mais tem alguma dúvida?
[11:32 - 11:36] O Thiago perguntou se é bom ter um Maltic e um Wordpress no mesmo servidor.
[11:37 - 11:39] Então, Thiago, é bom, essa pergunta é boa, porque assim,
[11:40 - 11:46] eu sei que muita gente aqui acaba pegando uma máquina e rodando vários Maltics e Wordpress nela.
[11:47 - 11:50] Se for com o Docker, não é um problema.
[11:51 - 11:54] Com o Docker não é um problema, porque o Docker vai isolar os ambientes,
[11:54 - 11:58] eles vão competir a CPU, eles vão competir para usar a memória,
[11:59 - 12:01] eles vão competir para usar os recursos do sistema operacional,
[12:02 - 12:05] mas você pode dar um pouquinho mais de CPU, um pouquinho mais de memória para a máquina
[12:05 - 12:07] e essa competição fica mais sadia.
[12:08 - 12:11] Agora, se não for via Docker, aí é complicado,
[12:12 - 12:14] porque não tem como ter duas configurações no mesmo servidor.
[12:15 - 12:17] Até tem, né, o Easy Engine faz isso,
[12:17 - 12:20] outros sistemas que não usam Docker fazem isso.
[12:20 - 12:23] Mas aí já começa a complicar muito, entendeu?
[12:23 - 12:26] Então, assim, é bom, até assim, como boa prática é,
[12:26 - 12:30] usa um sistema por máquina, até porque a máquina não é cara,
[12:30 - 12:32] a gente falou um pouco de preço ontem, né, assim,
[12:32 - 12:34] putz, eu vou pagar 10 dólares.
[12:34 - 12:36] Se você querer pagar 10 dólares, rodar dois sistemas,
[12:37 - 12:40] aí já está assim, eu estou super utilizando aquele recurso meu ali.
[12:41 - 12:45] Então, é bom sempre a gente separar isso daí.
[12:45 - 12:47] Falar assim, eu vou ter uma maquinazinha para o meu WordPress,
[12:47 - 12:48] uma maquinazinha para o meu Maltic.
[12:49 - 12:52] Pelo menos, se um travar, não interfere no outro, né?
[12:53 - 12:56] Quando você vai fazer um upgrade de uma máquina, às vezes demora,
[12:56 - 12:57] então você vai derrubar os dois sistemas,
[12:58 - 13:00] às vezes você vai fazer um upgrade só por causa do Maltic.
[13:01 - 13:03] Então, tem uma série de prós e contras.
[13:03 - 13:04] Tem mais contras do que pró, né?
[13:05 - 13:08] Você utilizar vários Maltics e uma máquina.
[13:08 - 13:12] Se for com o Docker, eu posso limitar o quanto que eles usam.
[13:12 - 13:16] Então, assim, é contornaval e não é tão problemático.
[13:17 - 13:21] Mas se não for com o Docker, eu não recomendo mesmo você utilizar isso daí.
[13:22 - 13:24] Porque o setup para os dois é totalmente diferente.
[13:24 - 13:25] Um dos dois vai ficar ruim.
[13:25 - 13:28] Se você pegar um WordPress e pôr no setup do Maltic,
[13:28 - 13:29] alguma coisa não vai ficar legal também,
[13:30 - 13:32] porque é muito diferente o que eles...
[13:32 - 13:33] A proposta dos dois, né?
[13:33 - 13:38] Então, assim, não é o ambiente ideal, não.
[13:39 - 13:42] Você ter dois sistemas desse tipo na mesma máquina.
[13:43 - 13:44] Não só o Maltic, tá, gente?
[13:44 - 13:44] Outros também.
[13:45 - 13:46] Agora, por exemplo, assim,
[13:47 - 13:50] ah, o N20, eu já coloco o Metabase junto,
[13:50 - 13:53] o MongoDB junto, já é outra história.
[13:53 - 13:56] Mas falando de Maltic, que é um sistema que processa informação
[13:56 - 13:58] 24 horas por dia,
[13:58 - 14:01] o load da máquina fica muito alto o tempo inteiro,
[14:01 - 14:03] é Chrome rodando o tempo inteiro,
[14:03 - 14:09] aí eu já não gosto, eu já não recomendo, entendeu?
[14:09 - 14:10] Então, assim, tentar...
[14:10 - 14:13] É lógico que, se tiver uma máquina boa, beleza, né?
[14:13 - 14:14] Mas tentar não abusar.
[14:15 - 14:17] O melhor cenário mesmo é você ter máquina separada.
[14:19 - 14:22] Pessoal, ainda que sobre como o Maltic funciona,
[14:23 - 14:25] é importante entender que o Maltic,
[14:26 - 14:31] ele tem basicamente três modos de você inserir informação nele.
[14:32 - 14:35] Ele tem uma API, né, que é através do N20, por exemplo,
[14:36 - 14:38] quem usa o Hotmart, tem lá o ListBoss,
[14:38 - 14:40] tudo trafega pela API do Maltic.
[14:41 - 14:43] Eu posso importar um contato, né?
[14:43 - 14:45] Todo mundo vai lá, gera um arquivinho CSV,
[14:46 - 14:47] e importa no Maltic.
[14:47 - 14:49] E eu tenho também o próprio lead,
[14:49 - 14:51] me dando os dados dele,
[14:51 - 14:52] que aí é o mundo ideal, né?
[14:53 - 14:55] Ele vai lá, preenche o meu formuláriozinho e pum,
[14:55 - 14:57] me dá o nome, o RG, D, o CPF,
[14:58 - 14:59] brincando, não me tá pegando isso daí, né?
[14:59 - 15:02] Mas ele mesmo preenche o formulário
[15:02 - 15:05] e ele mesmo se cadastra no meu sistema.
[15:05 - 15:06] Esse é o melhor cenário.
[15:07 - 15:10] Então é importante entender que o Maltic tem esses três pontos aqui.
[15:11 - 15:14] Luiz, eu posso acessar o banco de dados do Maltic
[15:14 - 15:16] diretamente para poder inserir contato?
[15:16 - 15:17] Pode também.
[15:18 - 15:19] A parte ruim disso, pessoal,
[15:19 - 15:21] é que daí você tá dando uma volta para um...
[15:21 - 15:24] Você tá pegando um atalho que é perigoso, né?
[15:25 - 15:27] Então, assim, quando a informação passa pelo Maltic,
[15:27 - 15:29] o Maltic trata a informação,
[15:29 - 15:30] ele processa a informação,
[15:31 - 15:31] ele gera log.
[15:32 - 15:35] Então, quando você insere um contato pela API,
[15:35 - 15:36] ou quando você importa,
[15:37 - 15:37] ele marca lá.
[15:37 - 15:38] Então, vamos supor, assim, a Rose.
[15:39 - 15:41] A Rose foi lá e importou 10 contatos no Maltic.
[15:42 - 15:45] Vai registrar lá o dia e a hora que a Rose fez isso.
[15:45 - 15:47] Se a Rose vai pelo banco direto,
[15:48 - 15:50] vai brotar lá 10 contatos
[15:50 - 15:51] e eu não sei quem que é.
[15:52 - 15:54] Ou então, no caso aqui da API.
[15:55 - 15:56] Um tempo atrás mesmo,
[15:56 - 15:58] eu passei por uma situação,
[15:58 - 15:59] até contei numa live,
[15:59 - 16:01] eu tava aqui, né?
[16:01 - 16:02] A todo custo, montando
[16:02 - 16:05] um banco de dados de número de telefone
[16:05 - 16:07] e...
[16:07 - 16:08] Número de telefone,
[16:08 - 16:10] quem já trabalhou sabe que é muito chato, né?
[16:10 - 16:11] Eu crio um campinho lá
[16:11 - 16:12] pra salvar o país que é
[16:12 - 16:14] e outro campo que o Maltic tem
[16:14 - 16:15] pra poder salvar o número.
[16:15 - 16:16] E aí eu...
[16:16 - 16:17] Pra poder validar depois, né?
[16:17 - 16:19] Então, a minha ideia era o quê?
[16:19 - 16:20] Era processar minha base de dados,
[16:20 - 16:21] pegar o número de telefone,
[16:21 - 16:23] eu validava lá no e-mail first
[16:23 - 16:24] e salvava bonitinho,
[16:24 - 16:26] do jeitinho que eu preciso usar ele.
[16:27 - 16:28] E funcionou perfeitamente.
[16:29 - 16:29] Consegui, assim,
[16:29 - 16:30] seiscentos e poucos
[16:30 - 16:31] num telefone lá.
[16:33 - 16:35] Aí eu comecei a...
[16:35 - 16:37] Aí, aquele lado...
[16:37 - 16:38] Aquele outro...
[16:38 - 16:40] O daqui é bonzinho,
[16:40 - 16:40] o daqui é ruim, né?
[16:41 - 16:42] Aí ele pegou o outro...
[16:42 - 16:43] O outro falou assim, ó...
[16:43 - 16:46] Luiz, pega do HubSpot também.
[16:47 - 16:48] Aí eu peguei e falei,
[16:48 - 16:49] nossa, é verdade, né?
[16:49 - 16:50] Vou pegar os dados
[16:50 - 16:51] do telefone do HubSpot.
[16:52 - 16:54] E comecei a salvar, né?
[16:55 - 16:56] Aconteceu o seguinte.
[16:57 - 16:58] Números de telefone...
[16:58 - 17:00] Assim, o telefone que eu tinha
[17:00 - 17:00] no meu banco
[17:00 - 17:02] era realmente o atual
[17:02 - 17:03] porque eu tinha feito live.
[17:04 - 17:04] Então, um monte de gente entrou
[17:04 - 17:06] e colocou lá o telefone dele.
[17:07 - 17:08] O que eu tinha no meu CRM
[17:08 - 17:09] já era muito antigo.
[17:09 - 17:10] Era assim, de dois anos atrás.
[17:11 - 17:13] E começou a sobrescrever.
[17:14 - 17:15] Então, ele não só vinha
[17:15 - 17:16] no número antigo,
[17:16 - 17:17] como vinha no formato errado.
[17:18 - 17:19] Um belo dia eu falei assim, ó...
[17:19 - 17:20] Vou usar, né?
[17:20 - 17:21] Pra poder anunciar aqui
[17:21 - 17:22] a Universidade de Maldica.
[17:22 - 17:24] Eu vou usar os telefones.
[17:24 - 17:25] Eu comecei a olhar e falei,
[17:25 - 17:27] nossa, mas tá diferente o formato, né?
[17:27 - 17:28] Não tava...
[17:28 - 17:30] A última vez que eu olhei
[17:30 - 17:30] não tava assim.
[17:31 - 17:33] Aí que eu fui lá no Maldica
[17:33 - 17:34] que tem aquela minha auditoria,
[17:34 - 17:35] a gente vai conhecer ela, né?
[17:35 - 17:36] Mais pra frente aí.
[17:36 - 17:38] Aí eu falei, putz, olha só, né?
[17:38 - 17:39] Em fevereiro,
[17:39 - 17:41] eu ajustei a minha base.
[17:42 - 17:43] Em maio,
[17:43 - 17:44] eu baguncei ela.
[17:45 - 17:46] Mas mostrou lá
[17:46 - 17:47] que foi eu,
[17:47 - 17:49] um usuário, né?
[17:49 - 17:50] Eu queria um usuário pra tudo, né?
[17:50 - 17:51] Então, teve um usuário
[17:51 - 17:53] que fez atualizar a manutenção.
[17:53 - 17:55] E o usuário N2N,
[17:55 - 17:56] que era o usuário
[17:56 - 17:57] que vinha do HubSpot,
[17:57 - 17:58] bagunçava a minha integração.
[17:59 - 17:59] Então, sim,
[18:00 - 18:00] a parte boa
[18:00 - 18:02] de passar pela API do Maldica,
[18:02 - 18:03] quando dá um problema,
[18:04 - 18:05] pelo menos você consegue
[18:05 - 18:05] arrumar o...
[18:05 - 18:06] achar o culpado.
[18:07 - 18:08] Então, você fala assim,
[18:08 - 18:08] putz, né?
[18:08 - 18:09] Beleza, né?
[18:09 - 18:10] Então, aí foi mais fácil
[18:10 - 18:11] pra eu poder ir falar assim,
[18:11 - 18:12] já sei onde há o problema.
[18:13 - 18:14] Tá vindo naquele marvado,
[18:14 - 18:14] aquele HubSpot.
[18:15 - 18:16] Então, assim,
[18:17 - 18:18] eu tratei melhor a informação.
[18:19 - 18:19] Se já tinha,
[18:19 - 18:20] não atualizava, né?
[18:21 - 18:21] Então, assim,
[18:22 - 18:23] é importante ter,
[18:24 - 18:25] você passar pelo caminho certo.
[18:26 - 18:27] Nem sempre, pessoal,
[18:27 - 18:27] os leads,
[18:27 - 18:29] eles vêm por formulários.
[18:30 - 18:30] No meu caso aqui,
[18:30 - 18:31] por exemplo,
[18:31 - 18:32] quem chama no chat
[18:32 - 18:33] vem pro meu Maldica,
[18:33 - 18:34] então vem pela API.
[18:35 - 18:36] De tempos em tempos,
[18:36 - 18:37] eu faço importação
[18:37 - 18:38] dos gateway de pagamento.
[18:39 - 18:39] Eu faço,
[18:40 - 18:41] vem como importação.
[18:42 - 18:42] Então, assim,
[18:43 - 18:45] é importante saber
[18:45 - 18:45] que o Maldica
[18:45 - 18:47] tem esses três sistemas de input
[18:47 - 18:49] e nos três sistemas de input
[18:49 - 18:50] existe a auditoria.
[18:52 - 18:53] Quem vai trabalhar
[18:53 - 18:54] com GDPR,
[18:54 - 18:55] de novo, né?
[18:55 - 18:56] Quem vai ter que lidar
[18:56 - 18:57] com o cliente
[18:57 - 18:58] que tá se importando com isso,
[18:58 - 18:59] é lei, né, gente?
[18:59 - 19:00] Assim, mas como é que
[19:00 - 19:01] você sabe como é que nós somos, né?
[19:02 - 19:04] É lei, mas, né,
[19:04 - 19:05] se ninguém viu,
[19:05 - 19:06] não aconteceu nada.
[19:06 - 19:06] Não é verdade mesmo?
[19:07 - 19:08] Então, assim,
[19:08 - 19:09] se o cara caiu na área
[19:09 - 19:09] e o juiz não viu,
[19:09 - 19:10] não foi pênalti.
[19:11 - 19:11] Então, assim,
[19:12 - 19:13] mas entenda que o Maldica
[19:13 - 19:14] cuida disso, né?
[19:14 - 19:15] Quem foi que alterou,
[19:15 - 19:16] quando foi que alterou,
[19:17 - 19:18] o Maldica salva
[19:18 - 19:19] o valor anterior
[19:19 - 19:21] e o valor novo, né?
[19:21 - 19:22] Que isso aí é perfeito
[19:22 - 19:23] pra auditoria.
[19:24 - 19:24] Então, assim,
[19:24 - 19:25] nesse input,
[19:25 - 19:26] nesses três canais
[19:26 - 19:26] de input do Maldica,
[19:26 - 19:27] importação,
[19:28 - 19:28] formulário e API,
[19:29 - 19:31] é sempre preferível
[19:31 - 19:32] passar por ali.
[19:32 - 19:32] tá?
[19:32 - 19:33] Pra poder importar.
[19:34 - 19:35] Evitar o máximo
[19:35 - 19:37] de injetar direto no banco,
[19:37 - 19:38] porque nesse meu caso,
[19:38 - 19:39] por exemplo,
[19:39 - 19:40] se eu fosse direto no banco,
[19:41 - 19:42] eu não ia saber
[19:42 - 19:43] de onde estava vindo.
[19:43 - 19:45] Eu ia ver que estava errado,
[19:45 - 19:46] mas eu não tinha esse controle.
[19:46 - 19:47] Como veio pela API,
[19:47 - 19:48] eu tenho um controle.
[19:49 - 19:50] Alguém tem alguma dúvida
[19:50 - 19:51] em relação a essa questão
[19:51 - 19:52] de input de dados do Maldica?
[19:53 - 19:55] Que tem três canais aí
[19:55 - 19:57] que você pode inserir, né?
[19:57 - 19:58] Quem usa Hotmart
[19:58 - 19:59] e vem pela API,
[20:00 - 20:00] quem conecta
[20:00 - 20:01] algum outro form
[20:01 - 20:02] no WordPress,
[20:02 - 20:04] geralmente vem pela API,
[20:04 - 20:05] ou você usa
[20:05 - 20:06] o próprio form do Maldica,
[20:06 - 20:07] ou você importa
[20:07 - 20:08] um arquivo.
[20:08 - 20:09] Tudo certo aí, né?
[20:10 - 20:11] Nessa parte aí.
[20:11 - 20:12] Alguém teve alguma pergunta?
[20:14 - 20:14] Aí, pessoal,
[20:14 - 20:15] depois do input,
[20:16 - 20:17] o Maldica faz também
[20:17 - 20:18] aqui o processamento
[20:18 - 20:19] desses dados.
[20:20 - 20:20] Então, assim,
[20:20 - 20:21] uma vez que o contato
[20:21 - 20:22] está ali,
[20:22 - 20:23] eu vou criar segmento,
[20:23 - 20:24] eu vou criar campanha,
[20:25 - 20:26] tem aqueles gatilhos
[20:26 - 20:27] de ponto, né?
[20:27 - 20:27] Assim que a pessoa
[20:27 - 20:28] chegou na pontuação X,
[20:29 - 20:30] executa tal coisa.
[20:30 - 20:31] Ou então,
[20:31 - 20:32] gatilhos de ações lá, né?
[20:32 - 20:33] Assim,
[20:34 - 20:36] se ela abrir um e-mail,
[20:36 - 20:37] executa uma coisa.
[20:38 - 20:39] Então, assim,
[20:40 - 20:41] é importante entender
[20:41 - 20:41] que o Maldica também
[20:41 - 20:43] tem esses três pontos
[20:43 - 20:43] para o processamento.
[20:44 - 20:45] Uma campanha,
[20:45 - 20:46] uma campanha
[20:46 - 20:48] para trabalhar os dados,
[20:48 - 20:48] um segmento
[20:48 - 20:49] para filtrar os dados.
[20:50 - 20:51] Esses gatilhos
[20:51 - 20:52] são gatilhos globais.
[20:52 - 20:52] A gente também vai ver
[20:52 - 20:53] esses gatilhos aqui no curso.
[20:54 - 20:55] Eles simplificam a campanha,
[20:56 - 20:56] e simplificam bem
[20:56 - 20:57] a nossa vida também.
[20:58 - 20:58] Então, o Maldica,
[20:58 - 20:59] ele é um sistema
[20:59 - 21:02] que ele faz esse processo completo.
[21:02 - 21:03] Você enfia o dado nele,
[21:03 - 21:04] ele processa,
[21:04 - 21:05] depois eu posso jogar
[21:05 - 21:06] esse dado em algum outro lugar.
[21:08 - 21:08] E o Maldica
[21:08 - 21:10] tem basicamente também
[21:10 - 21:11] três pontos
[21:11 - 21:12] de saída de dados, né?
[21:13 - 21:14] Isso aqui é legal, pessoal,
[21:14 - 21:15] porque a gente pensa assim,
[21:15 - 21:15] nossa, Luiz,
[21:15 - 21:16] eu só consigo vender Maldica
[21:16 - 21:17] para quem usa e-mail.
[21:18 - 21:19] Não necessariamente.
[21:20 - 21:21] Você pode vender o Maldica
[21:21 - 21:22] também para quem usa SMS
[21:22 - 21:23] ou algum outro canal
[21:23 - 21:24] desse tipo,
[21:24 - 21:25] canal de texto, né?
[21:25 - 21:27] E também para quem usa o Webhook.
[21:28 - 21:29] Um dos maiores clientes
[21:29 - 21:30] que a gente teve na PowerTik,
[21:30 - 21:32] ele nunca mandou um e-mail
[21:32 - 21:32] pelo Maldica.
[21:33 - 21:34] Ele só disparava o Webhook.
[21:35 - 21:36] Então, se o Maldica
[21:36 - 21:36] funcionava para ele,
[21:37 - 21:38] ele fazia normal
[21:38 - 21:38] a campanha dele,
[21:38 - 21:39] mas na hora de fazer
[21:39 - 21:40] lá o disparo do e-mail,
[21:41 - 21:41] não era e-mail, não.
[21:41 - 21:42] Ele era um ping
[21:42 - 21:43] numa URL.
[21:44 - 21:44] Naquela URL,
[21:44 - 21:45] ele tinha todo um sistema
[21:45 - 21:46] de comunicação lá.
[21:47 - 21:48] Ele só queria mesmo
[21:48 - 21:49] processar os dados,
[21:49 - 21:50] escolher as pessoas
[21:50 - 21:51] certas
[21:51 - 21:52] para poder executar
[21:52 - 21:52] aquela ação.
[21:53 - 21:53] Então, assim,
[21:54 - 21:56] quando vocês forem defender o Maldica,
[21:56 - 21:57] montar um contrato
[21:57 - 21:59] ou for visitar um cliente
[21:59 - 21:59] e pensar nisso,
[22:00 - 22:01] lembra-se disso, né?
[22:01 - 22:02] Eu tenho API,
[22:02 - 22:03] formulário,
[22:03 - 22:04] importação
[22:04 - 22:05] para inserir contatos,
[22:05 - 22:06] campanha,
[22:06 - 22:07] segmento e gatilho
[22:07 - 22:08] para processar os dados,
[22:09 - 22:09] e-mail,
[22:09 - 22:11] SMS e Webhook
[22:11 - 22:11] para poder sair.
[22:12 - 22:12] Luiz,
[22:12 - 22:14] meu cliente não usa e-mail.
[22:14 - 22:14] Beleza,
[22:14 - 22:15] a gente conversou ontem
[22:15 - 22:16] que o Maldica
[22:16 - 22:17] é um ótimo sistema de e-mail,
[22:18 - 22:19] inclusive é o foco dele,
[22:19 - 22:19] né?
[22:20 - 22:21] Você usar o e-mail.
[22:21 - 22:23] Mas o SMS e o Webhook
[22:23 - 22:25] funciona perfeitamente também,
[22:25 - 22:25] né?
[22:25 - 22:25] Então,
[22:25 - 22:27] não fiquem presos ao e-mail.
[22:28 - 22:29] Apesar de ser mais interessante,
[22:29 - 22:30] ele não é o único,
[22:31 - 22:31] né,
[22:31 - 22:32] no mundo do Maldica,
[22:32 - 22:32] né?
[22:32 - 22:34] Muita gente aí usa
[22:34 - 22:35] o Maldica
[22:35 - 22:36] para poder startar uma conversa.
[22:36 - 22:37] A gente falou ontem
[22:37 - 22:38] que o Maldica não é um bot,
[22:38 - 22:39] então ele não vai processar a conversa,
[22:40 - 22:41] ele não vai fazer isso,
[22:41 - 22:42] mas pelo menos ele começa,
[22:42 - 22:43] né?
[22:43 - 22:45] Ele é bom para mandar uma notificação
[22:45 - 22:47] e você registrar ali
[22:47 - 22:48] que ela foi enviada
[22:48 - 22:49] para o contato.
[22:49 - 22:50] É interessante nesse sentido,
[22:50 - 22:51] né?
[22:51 - 22:51] Então, assim,
[22:51 - 22:52] lembre-se que o Maldica
[22:52 - 22:53] tem esses três canais
[22:53 - 22:54] de saída, né?
[22:54 - 22:55] E o Webhook
[22:55 - 22:57] é o mais flexível de todos.
[22:59 - 23:00] Aqui a Rose perguntou
[23:00 - 23:01] o que é o Webhook.
[23:03 - 23:04] Como eu posso dizer isso?
[23:05 - 23:05] O Webhook é assim,
[23:07 - 23:08] imagina que eu posso
[23:08 - 23:09] mandar um e-mail para a Rose.
[23:09 - 23:10] Então, eu vou lá
[23:10 - 23:11] mando um e-mail para a Rose.
[23:12 - 23:13] Eu posso mandar um WhatsApp
[23:13 - 23:13] para a Rose.
[23:14 - 23:15] Então, eu mando...
[23:15 - 23:16] O Webhook é assim,
[23:16 - 23:17] é quando o Maldica
[23:17 - 23:19] ele manda uma informação
[23:19 - 23:20] para um outro sistema.
[23:21 - 23:22] Então, imagina que eu vou...
[23:23 - 23:24] É como se fosse uma API.
[23:24 - 23:25] Eu vou pegar uma informação
[23:25 - 23:26] do Maldica
[23:26 - 23:27] e eu vou encaminhar lá
[23:27 - 23:28] para o outro sistema,
[23:28 - 23:29] para o HubSpot.
[23:29 - 23:30] O HubSpot vai receber
[23:30 - 23:31] essa informação,
[23:31 - 23:32] vai processar
[23:32 - 23:33] e vai salvar
[23:33 - 23:34] no...
[23:34 - 23:36] lá no banco de dados dele.
[23:36 - 23:37] Então, o Webhook, Rose,
[23:37 - 23:40] ele é uma...
[23:40 - 23:40] A gente vai ver muito
[23:40 - 23:41] o Webhook
[23:41 - 23:42] no modo de N2N.
[23:43 - 23:44] É quando um sistema
[23:44 - 23:45] se comunica com o outro.
[23:45 - 23:45] Entendeu?
[23:46 - 23:47] Eu não estou me comunicando
[23:47 - 23:48] nem com você,
[23:48 - 23:49] eu estou me comunicando
[23:49 - 23:50] com algum outro sistema.
[23:50 - 23:51] Então, assim,
[23:51 - 23:52] eu posso mandar um e-mail
[23:52 - 23:53] para você,
[23:53 - 23:55] para você poder receber aí
[23:55 - 23:56] e eu posso encaminhar
[23:56 - 23:57] um Webhook
[23:57 - 23:58] para algum outro sistema
[23:58 - 23:59] para avisar
[23:59 - 24:00] que eu te mandei esse e-mail,
[24:00 - 24:00] por exemplo.
[24:01 - 24:01] Entendeu?
[24:02 - 24:02] Então, assim,
[24:02 - 24:03] é um sistema
[24:03 - 24:04] que você usa
[24:04 - 24:05] para que um sistema
[24:05 - 24:06] se comunique com o outro.
[24:06 - 24:07] assim, em tempo real.
[24:08 - 24:09] Aconteceu agora,
[24:09 - 24:10] o outro já recebe
[24:10 - 24:10] e já processa também.
[24:11 - 24:12] Então, assim,
[24:12 - 24:12] o Mount,
[24:12 - 24:12] como eu disse,
[24:12 - 24:13] o Mount pode ser usado
[24:13 - 24:14] desse modo, né?
[24:14 - 24:16] O N2N é um clássico
[24:16 - 24:16] disso daí.
[24:17 - 24:18] Você insere dados nele
[24:18 - 24:19] por Webhook
[24:19 - 24:19] e também depois
[24:19 - 24:21] faz esses Webhooks aí.
[24:21 - 24:22] Então,
[24:23 - 24:23] lembrando que o Mount
[24:23 - 24:25] também tem esses três módulos aí.
[24:25 - 24:25] Então, você
[24:25 - 24:26] imputa dado,
[24:26 - 24:27] processa dado
[24:27 - 24:29] e você sai
[24:29 - 24:30] com os dados do Mount.
[24:34 - 24:35] Então, Tiago,
[24:35 - 24:36] não tem assim,
[24:36 - 24:37] não tem um que seja
[24:37 - 24:38] melhor que o outro.
[24:39 - 24:40] Depende da aplicação,
[24:40 - 24:40] entendeu?
[24:41 - 24:42] Como eu falei para vocês,
[24:42 - 24:43] eu vou supor no meu caso
[24:43 - 24:43] que, por exemplo,
[24:44 - 24:44] eu mando um e-mail
[24:44 - 24:45] para um cliente.
[24:45 - 24:47] Mas pelos Webhooks aqui,
[24:47 - 24:48] eu consigo mandar
[24:48 - 24:49] para o N2N
[24:49 - 24:51] e fazer alguma coisa.
[24:51 - 24:51] Então,
[24:51 - 24:52] vou dar um exemplo
[24:52 - 24:52] simples assim,
[24:53 - 24:53] por exemplo.
[24:54 - 24:54] A Rose
[24:54 - 24:56] comprou o Maltic.
[24:56 - 24:56] Então,
[24:56 - 24:57] o meu sistema
[24:57 - 24:58] da PowerTIC lá,
[24:58 - 24:59] ele manda um Webhook
[24:59 - 24:59] para o N2N
[24:59 - 25:00] para falar,
[25:00 - 25:01] olha,
[25:01 - 25:01] a Rose
[25:01 - 25:02] comprou o Maltic.
[25:03 - 25:03] Esse meu N2N
[25:03 - 25:04] vai preparar o Maltic
[25:04 - 25:05] para ela.
[25:05 - 25:05] Então,
[25:05 - 25:06] assim,
[25:06 - 25:06] é um sistema
[25:06 - 25:07] falando com o outro.
[25:08 - 25:09] O meu app lá
[25:09 - 25:10] fala com o N2N.
[25:11 - 25:11] No Maltic,
[25:11 - 25:12] a mesma coisa.
[25:12 - 25:12] Então,
[25:13 - 25:13] por exemplo,
[25:13 - 25:14] se a Rose baixou
[25:14 - 25:14] um ativo,
[25:15 - 25:16] eu posso mandar
[25:16 - 25:17] um Webhook
[25:17 - 25:18] lá para o meu CRM
[25:18 - 25:20] para ele poder falar assim,
[25:20 - 25:20] olha,
[25:20 - 25:21] cria um negócio
[25:21 - 25:22] para a Rose,
[25:22 - 25:22] uma oportunidade
[25:22 - 25:23] de venda para a Rose
[25:23 - 25:24] só porque ela baixou
[25:24 - 25:25] aquele ativo ali,
[25:25 - 25:25] por exemplo.
[25:26 - 25:26] Ou ela preencheu
[25:26 - 25:27] um formulário.
[25:27 - 25:27] Então,
[25:28 - 25:28] é uma maneira
[25:28 - 25:28] que eu tenho
[25:28 - 25:29] de um sistema
[25:29 - 25:30] que eu comunico com o outro.
[25:30 - 25:31] não estou me comunicando
[25:31 - 25:31] com as pessoas.
[25:31 - 25:33] Eu estou conversando
[25:33 - 25:34] entre esses temas,
[25:34 - 25:34] entendeu?
[25:37 - 25:39] Não é triste oficial.
[25:39 - 25:40] É triste oficial
[25:40 - 25:41] já é um processamento
[25:41 - 25:42] de dados diferentes.
[25:45 - 25:46] Deixa eu avançar aqui,
[25:46 - 25:46] então.
[25:46 - 25:47] Então, pessoal,
[25:47 - 25:48] aqui a gente entendeu
[25:48 - 25:49] como é que o Maltic
[25:49 - 25:49] funciona, né?
[25:49 - 25:50] Então,
[25:50 - 25:50] isso aqui é um overview
[25:50 - 25:52] agora para o que vem agora,
[25:52 - 25:54] que são os três modos
[25:54 - 25:57] que eu posso rodar o Maltic.
[25:57 - 25:58] Com esses três modos,
[25:58 - 25:59] pessoal,
[25:59 - 26:00] ao longo do tempo,
[26:00 - 26:01] a gente viu que assim,
[26:01 - 26:03] o Maltic tem uns probleminhas dele?
[26:03 - 26:03] Tem.
[26:03 - 26:04] Todo o sistema tem.
[26:04 - 26:05] O Netoen tem,
[26:05 - 26:06] o Maltic tem,
[26:06 - 26:07] o WordPress tem,
[26:07 - 26:08] o Elementor tem,
[26:08 - 26:09] todos têm.
[26:09 - 26:09] Isso aí,
[26:09 - 26:11] não tem como escapar disso.
[26:11 - 26:11] A gente conversou ontem,
[26:12 - 26:13] essa que é a beleza do negócio.
[26:14 - 26:14] Ele tem problema
[26:14 - 26:15] e tem quem arrume.
[26:15 - 26:16] Então, beleza.
[26:16 - 26:17] O problema é o dia
[26:17 - 26:17] que tiver um problema
[26:17 - 26:18] e ninguém quiser arrumar ele.
[26:20 - 26:21] E assim,
[26:21 - 26:23] muitos problemas do Maltic,
[26:23 - 26:24] muitos mesmo,
[26:25 - 26:25] giram em torno
[26:25 - 26:27] do modo como ele foi instalado.
[26:28 - 26:29] Essa aí é a minha,
[26:29 - 26:29] assim,
[26:30 - 26:31] se eu for fazer um top 10,
[26:31 - 26:31] assim,
[26:32 - 26:33] está no meu top 10
[26:33 - 26:34] de consultorias.
[26:35 - 26:36] Como que eu vou resolver
[26:36 - 26:37] o problema do cara?
[26:37 - 26:38] Às vezes,
[26:38 - 26:39] não é problema no Maltic,
[26:39 - 26:41] é o modo como ele foi feito,
[26:41 - 26:42] como é que ele foi configurado.
[26:42 - 26:43] É igual casa,
[26:43 - 26:44] igual carro.
[26:44 - 26:45] Você pode,
[26:45 - 26:46] tem maneiras de você trocar
[26:46 - 26:47] a peça do carro.
[26:47 - 26:48] Tem maneira que fica boa,
[26:49 - 26:49] tem maneira que fica ruim.
[26:50 - 26:52] Tem todo um processo ali.
[26:52 - 26:52] Com o Maltic,
[26:53 - 26:53] com o software,
[26:53 - 26:54] é a mesma coisa, né?
[26:55 - 26:56] Então, sim,
[26:56 - 26:57] existem três modos
[26:57 - 26:58] de fazer o deploy do Maltic.
[26:59 - 27:00] Eu tenho um modo tradicional
[27:00 - 27:01] que eu vou,
[27:01 - 27:02] que eu acho que todo mundo
[27:02 - 27:02] que usa,
[27:02 - 27:03] que é um servidorzinho lá
[27:03 - 27:04] que roda tudo.
[27:05 - 27:05] Você vai no digital,
[27:05 - 27:06] oxa,
[27:06 - 27:07] pega uma máquina.
[27:07 - 27:08] Tem um otimizado
[27:08 - 27:10] que eu separo um pouquinho melhor
[27:10 - 27:11] e tem um escalável
[27:11 - 27:12] que eu consigo quebrar
[27:12 - 27:13] o Maltic em serviços.
[27:14 - 27:14] Então, sim,
[27:15 - 27:16] dependendo da aplicação
[27:16 - 27:17] do Maltic,
[27:17 - 27:18] e nem tem muito a ver
[27:18 - 27:19] com o tamanho.
[27:19 - 27:20] É lógico que o tamanho
[27:20 - 27:21] do Maltic,
[27:21 - 27:22] o tamanho que eu digo assim,
[27:22 - 27:23] o número de contatos,
[27:23 - 27:24] ele tem, assim,
[27:24 - 27:26] um peso ali na hora
[27:26 - 27:27] da gente poder
[27:27 - 27:28] decidir o melhor
[27:28 - 27:29] modo de rodar.
[27:30 - 27:32] Mas depende muito
[27:32 - 27:33] de como o Maltic
[27:33 - 27:33] será usado.
[27:34 - 27:34] Eu tenho Maltic
[27:34 - 27:35] aqui na PowerTip
[27:35 - 27:36] que tem pouco contato,
[27:36 - 27:37] 10 mil contatos.
[27:37 - 27:38] Mas o tráfego
[27:38 - 27:39] nesse site é enorme.
[27:41 - 27:41] Então, assim,
[27:41 - 27:42] não é nem questão
[27:42 - 27:42] de, ah,
[27:42 - 27:43] é um Maltic grande.
[27:43 - 27:44] Não é um Maltic grande,
[27:44 - 27:45] mas é um Maltic
[27:45 - 27:46] sobrecarregado,
[27:46 - 27:46] entendeu?
[27:47 - 27:47] assim,
[27:47 - 27:48] em questões
[27:48 - 27:49] de requisições.
[27:50 - 27:50] Então,
[27:50 - 27:51] é bom a gente entender
[27:51 - 27:53] que eu tenho
[27:53 - 27:54] esses inputs de dado,
[27:54 - 27:55] eu tenho o processamento
[27:55 - 27:56] e o output,
[27:56 - 27:57] porque eu vou poder
[27:57 - 27:58] escalar o meu servidor,
[27:58 - 27:59] eu vou poder rodar
[27:59 - 28:00] o Maltic
[28:00 - 28:01] de maneiras
[28:01 - 28:02] para atender
[28:02 - 28:03] essa demanda aí.
[28:04 - 28:05] Então,
[28:05 - 28:05] eu vou começar
[28:05 - 28:06] aqui pelo tradicional,
[28:06 - 28:07] que é o que todo mundo
[28:07 - 28:08] usa hoje aí.
[28:08 - 28:08] Todo mundo tem
[28:08 - 28:09] uma maquinazinha
[28:09 - 28:10] no Digital Rocha,
[28:10 - 28:11] o Linode,
[28:11 - 28:12] na Vultor,
[28:12 - 28:13] na Marhost,
[28:14 - 28:14] tudo que é lugar
[28:14 - 28:16] aí tem uma VPSzinha.
[28:16 - 28:17] Todo mundo aqui roda,
[28:17 - 28:17] pessoal,
[28:17 - 28:19] o Maltic em VPS,
[28:19 - 28:21] ninguém usa compartilhado
[28:21 - 28:21] aqui ou também usa.
[28:22 - 28:22] Em compartilhado
[28:22 - 28:23] eu nem coloquei aqui
[28:23 - 28:24] porque já não entra.
[28:26 - 28:27] Esse modo
[28:27 - 28:28] é um modo normal,
[28:28 - 28:29] eu chamo de tradicional.
[28:29 - 28:31] grande parte
[28:31 - 28:32] dos sistemas
[28:32 - 28:33] do WordPress,
[28:33 - 28:33] RodaSIM,
[28:33 - 28:34] o Maltic,
[28:34 - 28:35] o R2N,
[28:35 - 28:36] o MetaBase,
[28:36 - 28:36] o RodaSIM,
[28:37 - 28:37] enfim,
[28:37 - 28:38] não é errado,
[28:38 - 28:39] tá, gente?
[28:39 - 28:40] É um modo
[28:40 - 28:40] de funcionar.
[28:41 - 28:42] Esse modo
[28:42 - 28:43] que o Maltic funciona,
[28:43 - 28:44] esse modo
[28:44 - 28:44] de você usar
[28:44 - 28:45] uma VPS,
[28:46 - 28:47] a gente faz
[28:47 - 28:48] esse escalonamento
[28:48 - 28:49] vertical,
[28:49 - 28:50] sempre que eu preciso
[28:50 - 28:51] pôr mais coisas,
[28:51 - 28:52] mais gente,
[28:52 - 28:53] eu vou fazer
[28:53 - 28:54] um upgrade na máquina,
[28:55 - 28:56] ele tem um limite.
[28:56 - 28:57] O limite
[28:57 - 28:57] qual que é?
[28:58 - 28:59] O limite da máquina
[28:59 - 29:00] e o limite
[29:00 - 29:01] do software
[29:01 - 29:02] que a gente vai ver
[29:02 - 29:02] aqui.
[29:04 - 29:04] Então,
[29:04 - 29:04] o que acontece?
[29:05 - 29:05] Quando eu tenho
[29:05 - 29:07] uma máquina
[29:07 - 29:08] só rodando,
[29:08 - 29:08] que é o caso
[29:08 - 29:09] da maioria
[29:09 - 29:09] de vocês aqui,
[29:10 - 29:11] eu estou dividindo
[29:11 - 29:12] nessa máquina
[29:12 - 29:13] basicamente
[29:13 - 29:14] três sistemas,
[29:14 - 29:16] três operações.
[29:17 - 29:17] A Chrome,
[29:18 - 29:18] então,
[29:18 - 29:18] eu estou rodando
[29:18 - 29:19] o Chrome
[29:19 - 29:19] nessa máquina,
[29:20 - 29:21] eu estou recebendo
[29:21 - 29:21] requisições
[29:21 - 29:22] HTTP
[29:22 - 29:23] nessa máquina,
[29:24 - 29:25] o tracking do site,
[29:25 - 29:26] a abertura de e-mail,
[29:26 - 29:26] etc.
[29:26 - 29:27] e eu também
[29:27 - 29:28] estou rodando
[29:28 - 29:28] o banco de dados
[29:28 - 29:29] dela,
[29:29 - 29:30] o banco de dados
[29:30 - 29:30] que já é um negócio
[29:30 - 29:31] pesado já,
[29:32 - 29:33] eu estou rodando
[29:33 - 29:33] ali o MySQL
[29:33 - 29:34] nessa máquina.
[29:35 - 29:36] Então,
[29:36 - 29:36] eu tenho uma máquina
[29:36 - 29:38] e assim,
[29:39 - 29:39] como que eu vou
[29:39 - 29:41] escalar essa máquina,
[29:41 - 29:42] como é que eu vou
[29:42 - 29:42] aumentar o poder
[29:42 - 29:43] dela?
[29:43 - 29:44] Eu vou lá
[29:44 - 29:44] no meu painel
[29:44 - 29:45] do meu proprietor
[29:45 - 29:46] de serviço
[29:46 - 29:46] e falo assim,
[29:46 - 29:46] olha,
[29:46 - 29:47] estou com dois gigas,
[29:47 - 29:48] me dá quatro agora.
[29:49 - 29:50] Chega um dia
[29:50 - 29:50] que você fala,
[29:50 - 29:51] putz,
[29:51 - 29:51] estou com quatro,
[29:51 - 29:52] agora eu preciso
[29:52 - 29:52] de oito,
[29:53 - 29:54] aumenta a memória,
[29:54 - 29:54] aumenta a CPU,
[29:55 - 29:56] todo mundo que acha
[29:56 - 29:56] que já viu falar
[29:56 - 29:57] disso daí,
[29:57 - 29:57] certo?
[29:57 - 29:58] Todo mundo que já
[29:58 - 30:00] trombou nessa questão
[30:00 - 30:01] de que um dia
[30:01 - 30:02] vai ter que fazer
[30:02 - 30:02] um upgrade.
[30:03 - 30:04] O problema
[30:04 - 30:05] desse modo,
[30:05 - 30:05] pessoal,
[30:05 - 30:06] é que chega uma hora
[30:06 - 30:07] que nem fazendo
[30:07 - 30:08] upgrade resolve,
[30:09 - 30:10] porque o upgrade
[30:10 - 30:11] vai resolver
[30:11 - 30:12] o limite da máquina,
[30:13 - 30:14] mas o software
[30:14 - 30:15] também tem limite.
[30:16 - 30:16] O MySQL,
[30:17 - 30:17] por exemplo,
[30:18 - 30:19] ele tem um limite
[30:19 - 30:20] que ele consegue
[30:20 - 30:20] ler e gravar
[30:20 - 30:22] informações no seu disco.
[30:23 - 30:23] Então,
[30:23 - 30:24] independente
[30:24 - 30:24] de um upgrade
[30:24 - 30:25] ou não,
[30:25 - 30:27] por mais que ele tenha
[30:27 - 30:27] a máquina,
[30:27 - 30:28] tenha um disco
[30:28 - 30:28] bem grande,
[30:28 - 30:29] tenha dez CPUs
[30:29 - 30:30] na máquina,
[30:30 - 30:31] ele está no limite dele.
[30:32 - 30:32] Então,
[30:32 - 30:33] você pode pôr
[30:33 - 30:33] vinte CPUs
[30:33 - 30:34] que não vai resolver
[30:34 - 30:35] o problema.
[30:35 - 30:36] Ele chegou no limite dele,
[30:36 - 30:37] tem que fazer
[30:37 - 30:37] um outro tipo
[30:37 - 30:38] de MySQL,
[30:39 - 30:39] tem que fazer
[30:39 - 30:40] uma réplica de escrita,
[30:40 - 30:41] uma réplica de leitura,
[30:42 - 30:42] enfim,
[30:42 - 30:43] vai ter maneiras
[30:43 - 30:43] de rodar ele.
[30:44 - 30:45] A Chrome,
[30:45 - 30:45] a mesma coisa.
[30:46 - 30:46] Na próxima aula,
[30:46 - 30:47] a gente vai ver
[30:47 - 30:48] como é que eu rodo
[30:48 - 30:48] ali as Chrons.
[30:49 - 30:50] Tem Maltic
[30:50 - 30:51] que você pode
[30:51 - 30:51] falar assim,
[30:51 - 30:52] eu tenho uma máquina
[30:52 - 30:54] e eu rodo nessa máquina,
[30:54 - 30:55] eu mando e-mail
[30:55 - 30:55] por essa máquina,
[30:56 - 30:56] eu rodo o segmento
[30:56 - 30:57] nessa máquina,
[30:58 - 30:59] eu rodo campanha
[30:59 - 31:00] nessa máquina,
[31:00 - 31:01] eu recebo o tracking,
[31:01 - 31:02] eu faço o admin
[31:02 - 31:04] e eu uso o banco
[31:04 - 31:04] de dados nessa máquina.
[31:05 - 31:06] Chega uma hora
[31:06 - 31:07] que quando começa
[31:07 - 31:07] a rodar uma Chrome,
[31:08 - 31:08] fica tudo lento.
[31:09 - 31:11] E é aquele caso clássico,
[31:11 - 31:11] nossa,
[31:11 - 31:11] Luiz,
[31:11 - 31:12] tem hora
[31:12 - 31:12] que o meu Maltic
[31:12 - 31:13] fica muito lento.
[31:14 - 31:15] Essa hora aí
[31:15 - 31:16] é alguma Chrome
[31:16 - 31:17] que está rodando.
[31:18 - 31:18] Tem algum Chrome
[31:18 - 31:19] rodando ali,
[31:19 - 31:20] ela vai rodar ali
[31:20 - 31:21] por 5,
[31:21 - 31:21] 10,
[31:21 - 31:22] 15 minutos
[31:22 - 31:23] e ela vai parar.
[31:23 - 31:24] E aí você percebe
[31:24 - 31:25] que volta ao normal.
[31:26 - 31:26] E como a Chrome
[31:26 - 31:27] é cíclica,
[31:27 - 31:28] então ela vai fazer
[31:28 - 31:29] isso aí de 15 em 15 minutos,
[31:29 - 31:29] por exemplo,
[31:30 - 31:31] a percepção que dá
[31:31 - 31:32] é que o Maltic
[31:32 - 31:32] está muito lento,
[31:32 - 31:33] está ruim,
[31:33 - 31:34] mas não é,
[31:34 - 31:34] é que você
[31:34 - 31:36] sobrecarregou
[31:36 - 31:37] algum item da máquina.
[31:38 - 31:38] Então pessoal,
[31:38 - 31:39] esse modo tradicional
[31:39 - 31:39] aqui,
[31:40 - 31:41] ele é recomendado
[31:41 - 31:42] para quem tem
[31:42 - 31:43] uma base pequena,
[31:43 - 31:44] para quem está
[31:44 - 31:46] começando a usar o Maltic
[31:46 - 31:47] ou para quem realmente
[31:47 - 31:48] não vai fazer
[31:48 - 31:49] um uso muito avançado,
[31:49 - 31:50] não vai fazer
[31:50 - 31:51] um uso assim
[31:51 - 31:51] em larga escala
[31:51 - 31:52] da ferramenta.
[31:53 - 31:53] Quem fala assim,
[31:53 - 31:54] olha Luiz,
[31:54 - 31:54] eu tenho um Maltic
[31:54 - 31:55] aqui que tem
[31:55 - 31:56] 20 mil contatos,
[31:56 - 31:57] 50 mil contatos,
[31:58 - 31:59] esse aqui roda normal,
[31:59 - 32:00] roda tranquilo,
[32:00 - 32:00] você vai fazer um upgrade,
[32:01 - 32:02] vai pular 8 GB
[32:02 - 32:02] de memória da máquina,
[32:03 - 32:04] 4 GB do CPU nela
[32:04 - 32:05] e ela roda,
[32:05 - 32:05] entendeu?
[32:06 - 32:06] Só que assim,
[32:06 - 32:07] e quando chega
[32:07 - 32:07] 100 mil,
[32:07 - 32:08] 200 mil,
[32:08 - 32:09] 500 mil,
[32:09 - 32:09] 1 milhão,
[32:10 - 32:11] esse já não resolve.
[32:11 - 32:11] Então,
[32:12 - 32:13] o Maltic é o mesmo,
[32:13 - 32:14] tá gente?
[32:14 - 32:15] É só a maneira
[32:15 - 32:15] de instalar ele,
[32:16 - 32:17] de configurar ele.
[32:18 - 32:18] Então é importante
[32:18 - 32:19] saber disso,
[32:19 - 32:19] porque eu vejo
[32:19 - 32:20] muita gente achando
[32:20 - 32:21] que o Maltic
[32:21 - 32:22] tem um limite.
[32:22 - 32:23] Por quê?
[32:23 - 32:24] Porque roda o Maltic
[32:24 - 32:24] de uma maneira
[32:24 - 32:25] que é limitada.
[32:26 - 32:27] Então você roda o Maltic
[32:27 - 32:29] com pouca CPU,
[32:29 - 32:30] vários processos
[32:30 - 32:32] rodando em pouca CPU,
[32:33 - 32:33] vários processos
[32:33 - 32:35] usando a mesma memória
[32:35 - 32:37] e você dá uma percepção
[32:37 - 32:38] que é um negócio
[32:38 - 32:38] engasgado,
[32:38 - 32:39] é um negócio
[32:39 - 32:40] que não roda legal
[32:40 - 32:40] e não é.
[32:41 - 32:41] O Maltic,
[32:42 - 32:43] ele não foi desenhado
[32:43 - 32:45] para ser escalável
[32:45 - 32:46] no originalmente,
[32:47 - 32:48] mas como ele foi bem feito,
[32:48 - 32:49] é possível
[32:49 - 32:51] que você escale ele.
[32:52 - 32:52] Inclusive assim,
[32:53 - 32:53] para o Maltic,
[32:54 - 32:54] tanto é que
[32:54 - 32:56] eles nem mexem nisso
[32:56 - 32:58] porque ficou legalzinho mesmo,
[32:58 - 32:59] mas sabe aquela coisa
[32:59 - 33:00] que dá tudo certo?
[33:00 - 33:00] Deu tudo certo.
[33:01 - 33:01] Eles montaram o negócio
[33:01 - 33:02] numa ideia
[33:02 - 33:04] e acertaram outra ideia.
[33:05 - 33:06] Então assim,
[33:06 - 33:07] foi um belo tiro
[33:07 - 33:08] do Maltic
[33:08 - 33:08] nesse sentido.
[33:10 - 33:10] Então pessoal,
[33:11 - 33:11] esse modo
[33:11 - 33:12] que a gente usa
[33:12 - 33:13] de Maltic hoje
[33:13 - 33:14] atende bem,
[33:14 - 33:15] não é errado,
[33:16 - 33:17] porém tem limite.
[33:17 - 33:19] Quem pegar um cliente aí,
[33:19 - 33:20] quem for trabalhar
[33:20 - 33:20] com Maltic
[33:20 - 33:21] e falar assim,
[33:21 - 33:21] nossa Luiz,
[33:22 - 33:22] eu estou achando
[33:22 - 33:23] que esse Maltic é grande,
[33:23 - 33:24] um Maltic de e-commerce,
[33:25 - 33:27] um Maltic de uma agência,
[33:27 - 33:29] um site de muito acesso,
[33:29 - 33:31] nesse modo aqui,
[33:31 - 33:32] com certeza
[33:32 - 33:33] vai dar algum problema.
[33:34 - 33:34] Por quê?
[33:34 - 33:35] Porque está errado?
[33:35 - 33:35] Não,
[33:35 - 33:36] porque ele foi,
[33:36 - 33:37] esse modo aqui
[33:37 - 33:38] é para funcionar
[33:38 - 33:39] de outra forma,
[33:39 - 33:40] um Maltic um pouco
[33:40 - 33:41] mais sossegado,
[33:41 - 33:41] né?
[33:42 - 33:42] Então assim,
[33:42 - 33:45] é bom vocês entenderem isso,
[33:45 - 33:45] tá gente?
[33:45 - 33:46] Não é errado,
[33:46 - 33:48] porém tem um limite,
[33:48 - 33:48] tá?
[33:50 - 33:51] Além desse modelo,
[33:52 - 33:52] a gente tem hoje
[33:52 - 33:55] um modo otimizado,
[33:56 - 33:56] vamos dizer assim.
[33:58 - 34:00] muitos provedores hoje aí,
[34:00 - 34:01] o DigitalOcean,
[34:01 - 34:01] o Linode,
[34:02 - 34:03] a Vultor também eu acho que tem,
[34:04 - 34:05] eles têm assim,
[34:05 - 34:06] eles dividem um pouco
[34:06 - 34:09] o processamento.
[34:09 - 34:09] Como eles sabem
[34:09 - 34:10] que geralmente as pessoas
[34:10 - 34:12] vão rodar um banco de dados ali,
[34:12 - 34:14] eles criam um servicinho
[34:14 - 34:15] lá de banco de dados.
[34:15 - 34:16] O DigitalOcean tem um fantástico
[34:16 - 34:19] onde você cria uma VPS normal
[34:19 - 34:20] para o seu Maltic
[34:20 - 34:22] e você cria uma instância
[34:22 - 34:23] de um banco de dados,
[34:23 - 34:25] não é uma VPS,
[34:25 - 34:26] mas assim,
[34:26 - 34:27] é um banco de dados gerenciado.
[34:28 - 34:30] O legal de um banco de dados
[34:30 - 34:30] gerenciado
[34:30 - 34:32] é que você desafoga
[34:32 - 34:34] a sua VPS,
[34:34 - 34:35] então aquela VPS sua
[34:35 - 34:36] não está rodando
[34:36 - 34:37] o banco de dados ali,
[34:37 - 34:38] está rodando só
[34:38 - 34:39] as mesmas coisas do Maltic.
[34:40 - 34:41] E o banco de dados
[34:41 - 34:42] está numa estrutura
[34:42 - 34:43] que o próprio DigitalOcean
[34:43 - 34:44] gerencia.
[34:44 - 34:45] Então, também tira
[34:45 - 34:47] nossa responsabilidade
[34:47 - 34:48] de gerenciar aquilo.
[34:48 - 34:49] Ele faz o backup,
[34:50 - 34:51] ele tem lá
[34:51 - 34:51] os robozinhos
[34:51 - 34:53] que ajustam os índices,
[34:54 - 34:55] otimizam as tabelas
[34:55 - 34:55] para você.
[34:56 - 34:56] Então, assim,
[34:57 - 34:58] esse modo otimizado
[34:58 - 34:59] ele ainda não é
[34:59 - 34:59] o modo
[34:59 - 35:02] totalmente escalável,
[35:02 - 35:04] apesar de já existir
[35:04 - 35:05] uma escala aqui,
[35:05 - 35:06] mas assim,
[35:06 - 35:08] ele é um pouco mais caro também,
[35:08 - 35:09] porque teoricamente
[35:09 - 35:09] você vai ter que pagar
[35:09 - 35:10] duas máquinas ali,
[35:11 - 35:11] você vai pagar
[35:11 - 35:11] uma máquina
[35:11 - 35:12] para rodar o Maltic,
[35:12 - 35:13] uma máquina para rodar o banco
[35:13 - 35:16] e você pode até
[35:16 - 35:17] pagar mais uma máquina
[35:17 - 35:18] e falar assim,
[35:18 - 35:19] Luiz,
[35:19 - 35:20] eu vou melhorar mais ainda,
[35:20 - 35:21] eu vou pegar
[35:21 - 35:22] um banco gerenciado
[35:22 - 35:24] do DigitalOcean,
[35:24 - 35:26] um RDS da Amazon,
[35:26 - 35:27] um banco gerenciado
[35:27 - 35:28] do Linode,
[35:28 - 35:29] esses bancos gerenciados
[35:29 - 35:30] lá do Azure,
[35:30 - 35:31] esses caras aí.
[35:31 - 35:32] Eu também vou criar
[35:32 - 35:33] duas máquinas aqui,
[35:33 - 35:34] uma vai rodar
[35:34 - 35:35] só Chrome,
[35:36 - 35:36] então, assim,
[35:36 - 35:37] aquele peso dela
[35:37 - 35:38] vai ficar
[35:38 - 35:39] só naquela máquina ali
[35:39 - 35:40] e eu vou pegar
[35:40 - 35:41] uma outra máquina
[35:41 - 35:42] só para receber
[35:42 - 35:42] o tracking
[35:42 - 35:43] e para poder
[35:43 - 35:44] acessar o admin.
[35:45 - 35:46] Às vezes, pessoal,
[35:46 - 35:47] só de fazer
[35:47 - 35:48] essa divisão,
[35:48 - 35:49] você desafoga
[35:49 - 35:50] tanto
[35:50 - 35:51] o seu Maltic
[35:51 - 35:52] que ele dá
[35:52 - 35:52] a percepção
[35:52 - 35:53] até que está mais rápido.
[35:54 - 35:54] Na verdade,
[35:55 - 35:55] não é que ele está
[35:55 - 35:55] mais rápido,
[35:56 - 35:57] ele está menos estressado,
[35:57 - 35:58] ele continua
[35:58 - 35:59] com a mesma carga,
[35:59 - 36:00] mas você dividiu
[36:00 - 36:01] melhor as coisas.
[36:02 - 36:02] Então, assim,
[36:03 - 36:04] quando você faz
[36:04 - 36:06] esse modo otimizado,
[36:06 - 36:07] você ainda consegue
[36:07 - 36:08] reduzir custo,
[36:09 - 36:10] ele ainda não é
[36:10 - 36:11] o modo escalável,
[36:11 - 36:12] mas você ainda consegue
[36:12 - 36:13] reduzir custo,
[36:14 - 36:15] mas você percebe
[36:15 - 36:15] uma melhora
[36:15 - 36:17] enorme no Maltic.
[36:18 - 36:18] Esse aqui, pessoal,
[36:18 - 36:19] a gente já teve sucesso
[36:19 - 36:20] rodando,
[36:20 - 36:20] até marquei aqui
[36:20 - 36:22] no meu exemplo aqui,
[36:22 - 36:24] até uns 200 mil contatos.
[36:27 - 36:27] Lembrando,
[36:27 - 36:28] é um Maltic
[36:28 - 36:29] de 200 mil contatos,
[36:30 - 36:31] mas no modo econômico,
[36:32 - 36:32] vamos dizer assim.
[36:33 - 36:34] Então, assim,
[36:35 - 36:36] isso, o Tiago falou,
[36:36 - 36:36] é um Maltic
[36:36 - 36:37] de grandes volumes.
[36:38 - 36:39] Basicamente isso, Tiago.
[36:39 - 36:40] Só que assim,
[36:40 - 36:40] é um Maltic
[36:40 - 36:41] de grandes volumes,
[36:42 - 36:43] mas ainda está
[36:43 - 36:44] no modo econômico.
[36:45 - 36:46] Então, assim,
[36:46 - 36:47] eu ainda vou ter que
[36:47 - 36:49] economizar alguma coisa ali.
[36:49 - 36:50] Eu não vou poder extrapolar,
[36:50 - 36:52] porque eu ainda vou ter limite.
[36:52 - 36:53] Por quê?
[36:53 - 36:54] Porque a minha VPS
[36:54 - 36:54] ainda tem um limite.
[36:55 - 36:56] De novo, né?
[36:56 - 36:56] Chega uma hora
[36:56 - 36:57] que por mais que você
[36:57 - 36:58] faça o upgrade,
[36:59 - 36:59] chegou no limite
[36:59 - 37:00] até do software.
[37:01 - 37:01] Como que é esse limite
[37:01 - 37:02] de software,
[37:02 - 37:03] por exemplo, pessoal?
[37:03 - 37:04] Imagina aqui o HTTP.
[37:04 - 37:05] Eu coloquei aqui, né?
[37:05 - 37:06] O HTTP.
[37:07 - 37:08] Você tem um servidor web.
[37:09 - 37:09] Esse servidor web,
[37:10 - 37:11] ele aguenta
[37:11 - 37:12] X requisições
[37:12 - 37:13] por segundo,
[37:13 - 37:13] por exemplo,
[37:13 - 37:14] paralelas.
[37:15 - 37:15] Então, chega uma hora
[37:15 - 37:17] que por mais que ele tenha
[37:17 - 37:18] muita máquina,
[37:18 - 37:20] ele chegou no limite dele
[37:20 - 37:20] do que ele consegue
[37:20 - 37:22] processar ao mesmo tempo.
[37:22 - 37:23] E isso é independente
[37:23 - 37:24] da máquina.
[37:25 - 37:26] Então, por mais que você
[37:26 - 37:27] ponha 20 GB de memória,
[37:27 - 37:28] 10 CPU,
[37:29 - 37:29] você alcançou
[37:29 - 37:30] o limite do software.
[37:30 - 37:31] Então, ele não vai
[37:31 - 37:33] usar aquilo, né?
[37:33 - 37:34] Ele vai...
[37:34 - 37:34] Se você rodar
[37:34 - 37:35] um comandinho top,
[37:35 - 37:36] pegar top,
[37:37 - 37:37] você vai ver
[37:37 - 37:38] que está fazendo
[37:38 - 37:38] muito pouco uso
[37:38 - 37:39] da CPU.
[37:40 - 37:40] Por quê?
[37:40 - 37:41] Porque chegou no limite
[37:41 - 37:41] do software.
[37:41 - 37:42] Você tem uma máquina
[37:42 - 37:43] muito grande,
[37:43 - 37:44] mas o software
[37:44 - 37:45] não consegue usar aquilo.
[37:46 - 37:47] Nesse modo aqui,
[37:47 - 37:48] nesse modo otimizado.
[37:48 - 37:49] Eu não estou otim...
[37:49 - 37:50] Aqui eu estou dando
[37:50 - 37:51] máquina,
[37:51 - 37:52] mas eu não estou
[37:52 - 37:53] otimizando o software.
[37:54 - 37:54] Então, assim,
[37:54 - 37:55] é importante entender
[37:55 - 37:57] que eu posso rodar
[37:57 - 37:58] um mouse dessa maneira.
[37:58 - 37:59] Luiz, eu tenho um mouse
[37:59 - 38:00] que é grande aqui,
[38:00 - 38:01] de 200 mil contatos,
[38:01 - 38:01] ou então um mouse
[38:01 - 38:03] de 100 mil contatos,
[38:03 - 38:04] que vai ter um e-commerce,
[38:04 - 38:05] que vai ter muito tráfego.
[38:06 - 38:06] Entenda,
[38:06 - 38:07] entenda, né?
[38:07 - 38:08] Que é perfeitamente possível
[38:08 - 38:12] rodar o mouse
[38:12 - 38:13] dessa maneira aqui.
[38:13 - 38:13] Você vai,
[38:13 - 38:14] com certeza,
[38:14 - 38:15] ter um ganho
[38:15 - 38:16] de performance
[38:16 - 38:16] grande aí,
[38:17 - 38:18] de rodar desse modo.
[38:19 - 38:20] E esse modo aqui,
[38:20 - 38:20] você consegue ainda
[38:20 - 38:21] trafegar no caso
[38:21 - 38:22] de você ter um mouse
[38:22 - 38:23] que é ainda de baixo custo.
[38:24 - 38:25] Vai, é claro,
[38:25 - 38:26] ser mais caro
[38:26 - 38:26] do que o seu mouse
[38:26 - 38:27] tradicional,
[38:27 - 38:28] mas não vai ser
[38:28 - 38:29] o caso do mouse
[38:29 - 38:30] que escalonava,
[38:30 - 38:31] que é o próximo
[38:31 - 38:32] que a gente vai ver aqui.
[38:32 - 38:33] Pessoal,
[38:33 - 38:33] alguém tem alguma
[38:33 - 38:34] pergunta aqui?
[38:36 - 38:36] O Thiago perguntou
[38:36 - 38:37] do modo otimizado
[38:37 - 38:38] seria um mouse
[38:38 - 38:39] com grandes volumes.
[38:39 - 38:40] Isso mesmo, Thiago.
[38:40 - 38:41] Para um mouse
[38:41 - 38:42] mais básico,
[38:42 - 38:43] é o modo,
[38:43 - 38:46] é um modo tradicional
[38:46 - 38:46] mesmo,
[38:46 - 38:47] uma máquina só,
[38:48 - 38:49] não tem por que usar aqui.
[38:49 - 38:50] Você vai utilizar
[38:50 - 38:51] esse modo aqui
[38:51 - 38:52] quando você já chegou
[38:52 - 38:52] no limite
[38:52 - 38:53] do modo tradicional.
[38:53 - 38:54] Você já fez o upgrade,
[38:55 - 38:56] você está com uma máquina
[38:56 - 38:57] com 8 CPU
[38:57 - 38:59] e 16 GB de memória.
[38:59 - 38:59] Você fala,
[38:59 - 39:00] Luiz,
[39:00 - 39:01] eu já fiz o upgrade
[39:01 - 39:02] demais dessa máquina
[39:02 - 39:02] e o mouse
[39:02 - 39:03] continua lento.
[39:04 - 39:05] É um sinal grande
[39:05 - 39:06] que você chegou
[39:06 - 39:08] no limite dele.
[39:08 - 39:08] Aí, o que a gente faz?
[39:09 - 39:09] A gente faz esse modo aqui,
[39:10 - 39:11] então vamos dividir então.
[39:11 - 39:12] Vamos pôr o banco
[39:12 - 39:12] para cá,
[39:13 - 39:14] vamos pôr a cron aqui,
[39:14 - 39:15] vamos pôr o restante
[39:15 - 39:15] para lá.
[39:16 - 39:18] Vamos ver o que vai...
[39:18 - 39:18] Melhorou?
[39:19 - 39:19] Melhorou.
[39:19 - 39:20] Então,
[39:20 - 39:21] ou então não melhorou.
[39:22 - 39:22] Aí eu tenho que ir
[39:22 - 39:23] para o terceiro modo
[39:23 - 39:23] que é o modo
[39:23 - 39:25] que ele se auto-escala.
[39:26 - 39:26] Então, assim,
[39:26 - 39:27] o modo otimizado
[39:27 - 39:29] ele é uma segunda versão
[39:29 - 39:29] do tradicional.
[39:30 - 39:31] É assim,
[39:31 - 39:32] o tradicional resolve
[39:32 - 39:33] a maioria dos casos.
[39:33 - 39:34] A maioria dos casos
[39:34 - 39:34] de vocês
[39:34 - 39:35] roda perfeitamente
[39:35 - 39:36] no modo tradicional.
[39:37 - 39:38] Se Deus quiser
[39:38 - 39:38] e crescer,
[39:38 - 39:39] Luiz,
[39:39 - 39:39] estou tendo limite
[39:39 - 39:40] para caramba
[39:40 - 39:41] que nós está lotando.
[39:42 - 39:43] O próximo passo
[39:43 - 39:44] é ir para o otimizado.
[39:45 - 39:45] Chega uma hora
[39:45 - 39:46] que esse cara
[39:46 - 39:46] também não vai resolver.
[39:47 - 39:48] Por mais que você tenha
[39:48 - 39:49] três máquinas separadas,
[39:50 - 39:51] você está aliviando
[39:51 - 39:52] a máquina,
[39:52 - 39:53] mas você vai bater
[39:53 - 39:54] no teto do software.
[39:55 - 39:55] Aí a gente vai
[39:55 - 39:56] para o outro,
[39:56 - 39:57] o terceiro modo aqui.
[39:59 - 39:59] Então,
[40:03 - 40:04] o de cinco dólares
[40:04 - 40:05] não dá, Thiago,
[40:05 - 40:05] porque assim,
[40:05 - 40:06] o de cinco dólares,
[40:06 - 40:07] você vai ter um giga
[40:07 - 40:07] de memória.
[40:08 - 40:09] Então, um giga de memória,
[40:09 - 40:10] o celular hoje
[40:10 - 40:11] tem cinco, seis.
[40:12 - 40:13] Já não dá
[40:13 - 40:13] para rodar muito.
[40:14 - 40:14] Entendeu?
[40:14 - 40:15] Então, assim,
[40:15 - 40:16] é o de dez ali
[40:16 - 40:16] no mínimo.
[40:17 - 40:17] A gente recomenda
[40:17 - 40:18] no mínimo o de dez.
[40:19 - 40:19] O de dez
[40:19 - 40:20] roda legal.
[40:20 - 40:21] Até a hora que você
[40:21 - 40:22] vê que está muito lento,
[40:22 - 40:22] está muito,
[40:22 - 40:23] você vai fazendo
[40:23 - 40:23] nesses upgrades.
[40:24 - 40:26] Mas esse modelo
[40:26 - 40:26] a gente chama
[40:26 - 40:27] de modo tradicional.
[40:28 - 40:28] Então, pessoal,
[40:28 - 40:29] aqui, por exemplo,
[40:29 - 40:31] eu vou ter uma máquina,
[40:31 - 40:32] uma VPS no DigitalOcean,
[40:33 - 40:34] onde eu vou rodar
[40:34 - 40:34] as minhas crons.
[40:35 - 40:36] Ela só vai fazer isso,
[40:36 - 40:37] ela só vai rodar cron.
[40:37 - 40:38] Eu vou ter uma outra máquina
[40:38 - 40:40] que vai rodar
[40:40 - 40:42] o front-end
[40:42 - 40:42] do mal.
[40:43 - 40:44] Eu vou receber ali
[40:44 - 40:44] a API,
[40:45 - 40:45] eu vou receber
[40:45 - 40:46] os trackings.
[40:47 - 40:48] Então, é como
[40:48 - 40:48] se eu tivesse
[40:48 - 40:49] literalmente
[40:49 - 40:50] duas máquinas,
[40:50 - 40:51] cada uma
[40:51 - 40:52] com o seu peso.
[40:52 - 40:53] Ah, Luiz,
[40:53 - 40:54] o problema,
[40:54 - 40:55] o modo tradicional,
[40:55 - 40:56] o problema dele
[40:56 - 40:57] é que a sua cron
[40:57 - 40:59] pode atrapalhar
[40:59 - 41:00] esse front-end aqui.
[41:01 - 41:01] Como assim, né?
[41:01 - 41:02] Ela pode usar
[41:02 - 41:02] tanto recurso
[41:02 - 41:03] da máquina
[41:03 - 41:04] que ela deixa lento
[41:04 - 41:05] a sua API,
[41:05 - 41:06] deixa lento
[41:06 - 41:06] o seu front-end.
[41:07 - 41:08] Você vai logar no malte,
[41:08 - 41:09] demora para logar.
[41:09 - 41:10] Você manda abrir uma tela,
[41:10 - 41:11] demora para abrir.
[41:12 - 41:12] Por quê?
[41:12 - 41:13] Porque está sobrecarregado.
[41:14 - 41:15] Talvez a cron
[41:15 - 41:16] esteja sobrecarregando
[41:16 - 41:16] a sua máquina.
[41:17 - 41:17] Ou o próprio
[41:17 - 41:18] banco de dados
[41:18 - 41:19] esteja processando
[41:19 - 41:21] os dados internamente
[41:21 - 41:21] dele e também
[41:21 - 41:23] esteja sobrecarregando.
[41:24 - 41:24] Então,
[41:25 - 41:25] o fato de você
[41:25 - 41:26] separar as máquinas,
[41:26 - 41:27] você vai estar
[41:27 - 41:28] diminuindo essa carga aí.
[41:28 - 41:29] Cada um
[41:29 - 41:29] com o seu problema,
[41:29 - 41:30] vamos dizer assim.
[41:31 - 41:31] Ah, Luiz,
[41:31 - 41:32] o meu HTP
[41:32 - 41:33] é muito sobrecarregado.
[41:34 - 41:35] Com certeza,
[41:35 - 41:36] o fato do seu HTP
[41:36 - 41:37] sobrecarregado
[41:37 - 41:39] pode atrapalhar
[41:39 - 41:41] a cron
[41:41 - 41:42] ou pior,
[41:42 - 41:43] pode atrapalhar
[41:43 - 41:44] o próprio HTP.
[41:45 - 41:46] Porque como o HTP
[41:46 - 41:47] roda no front-end,
[41:47 - 41:48] o que acontece, pessoal?
[41:48 - 41:48] Isso aí é um caso
[41:48 - 41:50] clássico que eu tenho aqui.
[41:50 - 41:51] A máquina
[41:51 - 41:52] sobrecarregada
[41:52 - 41:54] e o pessoal fala assim,
[41:54 - 41:54] ó,
[41:54 - 41:55] qual que é o diagnóstico?
[41:55 - 41:56] Olha os novos consultores aí.
[41:57 - 41:57] Luiz,
[41:57 - 41:58] eu estava com uma boa
[41:58 - 41:59] taxa de abertura
[41:59 - 42:01] e diminuiu
[42:01 - 42:02] a minha taxa de abertura.
[42:02 - 42:03] A mesma lista,
[42:03 - 42:04] o mesmo provedor
[42:04 - 42:05] diminuiu.
[42:06 - 42:06] Eu falo assim,
[42:06 - 42:07] beleza,
[42:07 - 42:08] mas aumentou o quê?
[42:08 - 42:09] Ah, eu estou rodando
[42:09 - 42:10] mais campanha,
[42:10 - 42:11] eu estou rodando
[42:11 - 42:12] mais coisas no Maltic.
[42:13 - 42:13] Sabe o que acontece,
[42:14 - 42:14] pessoal?
[42:14 - 42:15] O Maltic
[42:15 - 42:15] não é capaz
[42:15 - 42:16] de processar
[42:16 - 42:17] a abertura do e-mail.
[42:18 - 42:18] Então,
[42:18 - 42:19] as pessoas estão abrindo,
[42:20 - 42:21] mas por a máquina
[42:21 - 42:22] sobrecarregada,
[42:22 - 42:23] ele faz a requisição
[42:23 - 42:24] para registrar a abertura
[42:24 - 42:25] e não registra.
[42:26 - 42:26] Então, assim,
[42:26 - 42:27] chega a dar
[42:27 - 42:28] esse tipo de problema.
[42:28 - 42:29] É muito comum
[42:29 - 42:30] dar esse tipo de problema.
[42:31 - 42:31] A gente fala assim,
[42:32 - 42:33] se eu fosse listar
[42:33 - 42:35] os top 10 problemas
[42:35 - 42:37] de esses cases
[42:37 - 42:38] de itens,
[42:38 - 42:39] um seria esse.
[42:39 - 42:40] Olha,
[42:40 - 42:41] o seu Maltic
[42:41 - 42:42] não está sendo capaz
[42:42 - 42:42] de registrar
[42:42 - 42:43] as coisas
[42:43 - 42:43] que estão acontecendo.
[42:44 - 42:44] Por quê?
[42:44 - 42:46] Porque o back-end,
[42:46 - 42:46] a Chrome,
[42:46 - 42:47] ela tende
[42:47 - 42:48] a consumir
[42:48 - 42:49] mais recursos
[42:49 - 42:49] que o front-end.
[42:50 - 42:51] Só que ela pode
[42:51 - 42:52] consumir tanto recurso
[42:52 - 42:53] que sobra espaço
[42:53 - 42:54] para o front-end.
[42:54 - 42:55] Aí, na hora
[42:55 - 42:55] que o front-end
[42:55 - 42:56] fala assim,
[42:56 - 42:57] tem uma requisiçãozinha
[42:57 - 42:58] nova na API
[42:58 - 42:59] que ele dá erro.
[43:00 - 43:01] Quem usa muito
[43:01 - 43:01] o N2N
[43:01 - 43:02] e vai manipulando
[43:02 - 43:03] mais a API,
[43:03 - 43:04] começa a perceber isso.
[43:04 - 43:04] Ele fala,
[43:04 - 43:05] nossa, Luiz,
[43:05 - 43:05] tem hora que eu vou
[43:05 - 43:06] salvar o contato
[43:06 - 43:07] e ele não salva.
[43:07 - 43:08] Eu falo assim,
[43:08 - 43:09] se você tenta ver
[43:09 - 43:10] o horário,
[43:10 - 43:11] olha na sua Chrome
[43:11 - 43:11] e vê se tem Chrome
[43:11 - 43:12] rodando naquela hora.
[43:13 - 43:14] Pode ser que uma simples
[43:14 - 43:15] Chrome de segmento
[43:15 - 43:16] sobrecarregou a sua máquina
[43:16 - 43:18] naquela hora
[43:18 - 43:19] que você foi salvar o contato
[43:19 - 43:20] e ele não salvou.
[43:20 - 43:21] Ele não tinha CPU,
[43:21 - 43:22] não tinha memória
[43:22 - 43:23] e ele simplesmente
[43:23 - 43:25] deixa para lá.
[43:25 - 43:26] Então, assim,
[43:26 - 43:27] acontece muito isso.
[43:28 - 43:30] acontece tanto
[43:30 - 43:31] na questão
[43:31 - 43:32] do limite de máquina,
[43:32 - 43:33] só que se for
[43:33 - 43:34] um volume muito grande,
[43:34 - 43:35] por mais que você
[43:35 - 43:36] tenha máquina,
[43:36 - 43:37] você ainda vai
[43:37 - 43:37] bater no limite
[43:37 - 43:38] do software.
[43:38 - 43:39] Então, assim,
[43:39 - 43:40] é bom quem for
[43:40 - 43:41] trabalhar com consultoria
[43:41 - 43:42] entender isso daí.
[43:42 - 43:43] Eu tenho que
[43:43 - 43:44] observar o cenário,
[43:45 - 43:45] ver o que o meu cliente
[43:45 - 43:46] está trazendo
[43:46 - 43:48] para entender
[43:48 - 43:49] qual dos três
[43:49 - 43:49] modos eu vou
[43:49 - 43:50] oferecer para ele.
[43:50 - 43:51] Porque senão, pessoal,
[43:51 - 43:52] vai tudo para o saco.
[43:52 - 43:53] Não vai funcionar,
[43:54 - 43:54] não vai funcionar mesmo.
[43:55 - 43:55] Então,
[43:58 - 44:07] o problema acontece,
[44:07 - 44:08] esse problema de abertura,
[44:08 - 44:09] por exemplo,
[44:09 - 44:09] acontece tanto
[44:09 - 44:10] o módulo grande
[44:10 - 44:10] quanto o módulo pequeno.
[44:11 - 44:12] Uma máquina de 5 dólares,
[44:12 - 44:12] com certeza
[44:12 - 44:13] vai acontecer isso daí.
[44:14 - 44:14] Às vezes,
[44:14 - 44:15] uma máquina de 10 dólares
[44:15 - 44:16] que o cara está falando
[44:16 - 44:16] assim,
[44:16 - 44:16] nossa, Luiz,
[44:16 - 44:18] eu estou com 20 mil contatos.
[44:18 - 44:18] Você fala assim,
[44:18 - 44:18] olha,
[44:19 - 44:20] o que eu falei para vocês,
[44:21 - 44:23] no comecinho da aula,
[44:23 - 44:23] olha,
[44:23 - 44:24] está funcionando,
[44:24 - 44:26] mas será que está funcionando mesmo?
[44:26 - 44:27] Eu tenho dois módulos
[44:27 - 44:28] para olhar ali,
[44:28 - 44:29] eu tenho o back-end
[44:29 - 44:29] e o front-end.
[44:30 - 44:31] Pode ser que um
[44:31 - 44:32] esteja consumindo.
[44:32 - 44:33] Vai no DigitalOcean,
[44:33 - 44:34] olha o gráfico da CPU,
[44:35 - 44:36] todo provedor que vocês usam
[44:36 - 44:37] tem lá um gráfico,
[44:37 - 44:37] não tem?
[44:37 - 44:37] De CPU?
[44:38 - 44:39] Se estiver ali na base
[44:39 - 44:40] do 90,
[44:40 - 44:41] acima de 90,
[44:41 - 44:42] vai dar problema,
[44:42 - 44:42] assim,
[44:42 - 44:43] é hora de fazer um upgrade.
[44:44 - 44:45] Se está abaixo daquilo,
[44:45 - 44:46] beleza.
[44:46 - 44:47] Então, assim,
[44:47 - 44:48] quando chega a 90,
[44:48 - 44:48] pessoal,
[44:48 - 44:49] você começa a perder
[44:49 - 44:50] a informação,
[44:50 - 44:50] literalmente.
[44:50 - 44:52] É um e-mail aberto
[44:52 - 44:53] que não foi registrado,
[44:53 - 44:54] é um contato
[44:54 - 44:55] vindo pela API
[44:55 - 44:56] que não vai ser salvo.
[44:56 - 44:57] Então,
[44:57 - 44:57] é muito importante
[44:57 - 44:58] ter essa noção,
[44:58 - 45:00] de sempre olhar lá
[45:00 - 45:01] no seu provedor
[45:01 - 45:01] como é que está
[45:01 - 45:03] o consumo de CPU ali,
[45:04 - 45:04] consumo de disco,
[45:04 - 45:05] porque o banco também
[45:05 - 45:07] pode sobrecarregar o disco
[45:07 - 45:11] e se estiver acima de 90,
[45:11 - 45:12] é a hora de fazer um upgrade,
[45:13 - 45:14] não tem muito o que fazer ali.
[45:15 - 45:16] O Carlos perguntou,
[45:16 - 45:17] só um exemplo.
[45:17 - 45:18] Eu tenho um site WordPress
[45:18 - 45:19] e a hospedagem dele
[45:19 - 45:20] um servidor,
[45:21 - 45:21] Lightspeed,
[45:22 - 45:22] certo?
[45:23 - 45:23] Se você quiser usar
[45:23 - 45:24] o Maltic,
[45:24 - 45:25] eu devo adquirir
[45:25 - 45:25] uma VPS
[45:25 - 45:26] para cada um.
[45:28 - 45:28] Isso,
[45:28 - 45:29] isso mesmo,
[45:29 - 45:29] Carlos,
[45:29 - 45:30] o Maltic também
[45:30 - 45:32] roda com Lightspeed,
[45:32 - 45:32] normal,
[45:32 - 45:33] a gente tem alguns
[45:33 - 45:33] provedores aqui
[45:33 - 45:35] que é um parceiro nosso
[45:35 - 45:36] que roda com Lightspeed também,
[45:37 - 45:38] mas é o ideal,
[45:38 - 45:40] porque se um dos três
[45:40 - 45:40] sobrecarregar,
[45:41 - 45:42] estão os três
[45:42 - 45:42] na mesma máquina,
[45:42 - 45:43] os três caem.
[45:44 - 45:44] Então,
[45:44 - 45:45] aquela questão,
[45:45 - 45:45] assim,
[45:46 - 45:50] eu sou um cara novo ainda,
[45:50 - 45:52] tenho 36 anos,
[45:52 - 45:53] mas a minha avó
[45:53 - 45:54] falar para mim assim,
[45:54 - 45:54] Luiz,
[45:54 - 45:56] nunca ponha todos os ovos
[45:56 - 45:57] no mesmo cesto.
[45:57 - 45:58] Alguém já ouviu isso daí?
[45:59 - 45:59] Então,
[45:59 - 46:00] eu queria dizer o quê?
[46:00 - 46:01] Porque se você perder um,
[46:01 - 46:02] você perde tudo.
[46:02 - 46:03] Se você travar um,
[46:03 - 46:04] cai tudo.
[46:04 - 46:05] Eu prefiro ter
[46:05 - 46:06] três maquinazinhas
[46:06 - 46:08] independentes
[46:08 - 46:08] que,
[46:08 - 46:08] ah, Luiz,
[46:09 - 46:10] travou meu N2N,
[46:10 - 46:11] ele sobrecarregou a máquina,
[46:11 - 46:12] menos mal.
[46:13 - 46:14] parou uma parte do processo,
[46:14 - 46:15] o resto está funcionando.
[46:16 - 46:16] Agora,
[46:16 - 46:17] quando você põe tudo
[46:17 - 46:17] numa máquina só,
[46:18 - 46:19] se um travar ali,
[46:19 - 46:20] por exemplo,
[46:20 - 46:21] o Malt com o WordPress,
[46:21 - 46:22] hoje em dia,
[46:22 - 46:24] os sites são sensíveis
[46:24 - 46:25] a tempo de carregamento.
[46:26 - 46:26] Você tem uma cron
[46:26 - 46:27] do Malt rodando ali,
[46:28 - 46:29] você tem uma coisa
[46:29 - 46:30] que não vai ser rápido.
[46:30 - 46:31] E aí acontece,
[46:31 - 46:32] às vezes assim,
[46:32 - 46:32] ah, Luiz,
[46:32 - 46:33] é cron do Malt
[46:33 - 46:34] que está processando informação
[46:34 - 46:35] e o meu WordPress
[46:35 - 46:36] fica lento,
[46:36 - 46:37] atrapalha lá
[46:37 - 46:38] o desempenho do seu site.
[46:38 - 46:39] Demora muito
[46:39 - 46:40] para carregar uma página.
[46:40 - 46:41] Então, sim,
[46:41 - 46:42] tem várias,
[46:43 - 46:44] são sistemas muito diferentes,
[46:44 - 46:44] né?
[46:44 - 46:45] Por isso que é bom
[46:45 - 46:46] cada um ter a sua máquina.
[46:49 - 46:49] É,
[46:49 - 46:49] o Tiago falou,
[46:49 - 46:50] nunca põe todos os ovos
[46:50 - 46:51] mesmo seios,
[46:51 - 46:51] né?
[46:51 - 46:52] Sabedoria de vida,
[46:52 - 46:52] Tiago,
[46:52 - 46:52] no Malt
[46:52 - 46:53] que é a mesma coisa,
[46:53 - 46:54] assim, né?
[46:54 - 46:55] E aí, pessoal,
[46:55 - 46:55] tem aqui,
[46:56 - 46:56] para finalizar nessa aula,
[46:57 - 46:58] tem o terceiro modo
[46:58 - 46:58] de rodar o Malt
[46:58 - 47:00] que é o modo escalável.
[47:01 - 47:02] Esse aqui é o modo
[47:02 - 47:04] como grande parte
[47:04 - 47:04] dos sistemas
[47:04 - 47:05] que vocês conhecem
[47:05 - 47:06] hoje funcionam,
[47:07 - 47:07] com o Malt
[47:07 - 47:08] que é possível
[47:08 - 47:09] rodar dessa maneira
[47:09 - 47:10] e ele é um sistema
[47:10 - 47:11] escalável,
[47:11 - 47:11] ou seja,
[47:12 - 47:12] ele vai crescer
[47:12 - 47:13] e diminuir
[47:13 - 47:15] com base na demanda.
[47:15 - 47:16] Qual que é o maior
[47:16 - 47:16] problema aí?
[47:17 - 47:18] Eu não sei quanto vai custar.
[47:19 - 47:20] Ele vai usar
[47:20 - 47:22] o que ele precisar usar.
[47:22 - 47:23] Entenderam
[47:23 - 47:23] como é que funciona?
[47:23 - 47:23] Não.
[47:24 - 47:24] Quando eu tenho
[47:24 - 47:25] uma VPS no DigitalOcean,
[47:25 - 47:26] eu pago fixo
[47:26 - 47:28] 10 dólares por mês,
[47:28 - 47:29] 20 dólares por mês.
[47:29 - 47:30] Se ela cair,
[47:30 - 47:30] beleza,
[47:30 - 47:31] mas vai me custar
[47:31 - 47:32] 20 dólares por mês.
[47:32 - 47:33] Nesse modo aqui,
[47:33 - 47:33] não.
[47:34 - 47:35] Nesse modo escalável.
[47:35 - 47:36] Então imagina que vocês pegaram
[47:36 - 47:37] um cliente aí,
[47:37 - 47:38] pegaram uma consultoria,
[47:39 - 47:40] apareceu algum...
[47:40 - 47:41] O cara fala assim,
[47:41 - 47:41] olha,
[47:41 - 47:42] eu tenho um dia da semana
[47:42 - 47:44] que vai ter um pico enorme
[47:44 - 47:44] de tráfego,
[47:44 - 47:45] que é o dia que eu faço
[47:45 - 47:46] uma live, por exemplo.
[47:46 - 47:47] Vou mandar um montão
[47:47 - 47:48] de e-mail,
[47:48 - 47:49] uma galera abrindo e-mail
[47:49 - 47:50] clicando em link,
[47:51 - 47:52] visitando meu site,
[47:52 - 47:53] mas o resto da semana
[47:53 - 47:54] é parado.
[47:55 - 47:56] Eu não movimento muito,
[47:56 - 47:57] eu só movimento
[47:57 - 47:57] um dia da semana.
[47:58 - 48:00] Esse modo escalável
[48:00 - 48:00] é o ideal
[48:00 - 48:01] para esse caso também.
[48:02 - 48:02] Por quê?
[48:02 - 48:03] Porque a cobrança
[48:03 - 48:04] de vocês
[48:04 - 48:05] vai ser em cima
[48:05 - 48:05] dos recursos
[48:05 - 48:06] que vocês usarem.
[48:07 - 48:08] Então imagina só,
[48:08 - 48:09] eu estou aqui,
[48:09 - 48:10] a Rose está lá
[48:10 - 48:10] que eu saio
[48:10 - 48:11] para o blog dela
[48:11 - 48:12] recebendo visita.
[48:13 - 48:14] O Mal está com 10%
[48:14 - 48:15] de uso de CPU.
[48:16 - 48:16] Aí a Rose
[48:16 - 48:17] eu vou lá
[48:17 - 48:18] e disparo o e-mail.
[48:18 - 48:19] Começou vingente.
[48:20 - 48:20] Aí a Rose
[48:20 - 48:21] programou um anúncio
[48:21 - 48:22] também.
[48:22 - 48:23] Então eu tenho gente
[48:23 - 48:24] vindo do e-mail,
[48:24 - 48:24] eu tenho gente
[48:24 - 48:25] vindo do anúncio.
[48:26 - 48:27] Vai aumentando
[48:27 - 48:27] o uso de CPU.
[48:28 - 48:29] Nesse modo aqui,
[48:29 - 48:30] a hora que bater
[48:30 - 48:31] lá em 80%,
[48:31 - 48:31] por exemplo,
[48:32 - 48:33] o que os sistemas fazem?
[48:33 - 48:34] No caso aqui,
[48:34 - 48:34] você pode usar
[48:34 - 48:35] o AWS,
[48:36 - 48:36] o Azure,
[48:36 - 48:37] esse tipo de vida,
[48:38 - 48:39] esse tipo de sistema.
[48:40 - 48:40] Ele vai criar
[48:40 - 48:41] uma outra máquina
[48:41 - 48:42] igual
[48:42 - 48:43] e vai começar
[48:43 - 48:44] a dividir o processamento.
[48:45 - 48:45] Então eu falo assim,
[48:45 - 48:45] ah é,
[48:46 - 48:46] está 80 aqui,
[48:47 - 48:47] eu vou criar
[48:47 - 48:48] automaticamente
[48:48 - 48:49] mais uma,
[48:49 - 48:49] vai cair,
[48:49 - 48:50] vai ficar
[48:50 - 48:51] as duas com 40.
[48:51 - 48:53] A hora que for aumentando,
[48:53 - 48:54] ele cria uma terceira.
[48:54 - 48:55] Então na hora
[48:55 - 48:55] que a Rose
[48:55 - 48:56] estiver lá
[48:56 - 48:57] pertinho
[48:57 - 48:57] da live dela,
[48:58 - 48:59] vai estar um montão
[48:59 - 49:00] de gente no site dela
[49:00 - 49:01] está com 5 máquinas
[49:01 - 49:02] rodando.
[49:03 - 49:04] E aí acabou
[49:04 - 49:04] a live dela,
[49:05 - 49:06] o sistema verifica,
[49:06 - 49:06] opa,
[49:07 - 49:07] essa máquina
[49:07 - 49:09] está com 20%
[49:09 - 49:09] de CPU,
[49:09 - 49:10] ele apaga ela.
[49:11 - 49:11] Essa outra
[49:11 - 49:12] com 20% também,
[49:12 - 49:13] no fim das contas
[49:13 - 49:14] fica uma máquina só.
[49:15 - 49:15] Então assim,
[49:15 - 49:16] como é que a Rose
[49:16 - 49:16] vai apagar isso?
[49:16 - 49:17] Ela vai apagar
[49:17 - 49:18] por hora
[49:18 - 49:18] ou minuto,
[49:19 - 49:19] dependendo
[49:19 - 49:19] de como é que
[49:19 - 49:20] o sistema cobra,
[49:20 - 49:22] esses minutos
[49:22 - 49:22] que ela usou
[49:22 - 49:23] a máquina grande.
[49:24 - 49:25] Então vai enviar
[49:25 - 49:26] uma fatura para ela
[49:26 - 49:28] básica,
[49:28 - 49:28] olha,
[49:28 - 49:29] você usou aqui
[49:29 - 49:30] ao longo do mês
[49:30 - 49:31] X
[49:31 - 49:33] e mais os picos.
[49:33 - 49:34] A vantagem,
[49:34 - 49:34] gente,
[49:34 - 49:35] é que o Maltic
[49:35 - 49:36] não cai daí,
[49:36 - 49:37] o seu WordPress,
[49:38 - 49:38] o seu site
[49:38 - 49:38] não cai.
[49:39 - 49:40] Então assim,
[49:41 - 49:41] ele precisou
[49:41 - 49:42] de muito processamento,
[49:43 - 49:43] ele vai dar
[49:43 - 49:44] e ele vai te cobrar
[49:44 - 49:45] depois,
[49:45 - 49:45] vai vir na sua fatura
[49:45 - 49:46] depois.
[49:46 - 49:46] Olha,
[49:46 - 49:46] Rose,
[49:47 - 49:48] ao longo do mês
[49:48 - 49:48] aqui,
[49:48 - 49:49] teve esses dias
[49:49 - 49:50] aqui que eu te dei
[49:50 - 49:52] 16 GB de memória
[49:52 - 49:53] e 5 CPU
[49:53 - 49:55] por duas horas.
[49:55 - 49:56] eu cobrei aqui
[49:56 - 49:57] o seu R$2,
[49:57 - 49:57] por exemplo.
[49:58 - 49:59] O resto do mês
[49:59 - 50:02] você usou menos,
[50:02 - 50:02] entendeu?
[50:03 - 50:04] Então se no caso
[50:04 - 50:04] aqui,
[50:04 - 50:05] nesse exemplo aqui,
[50:05 - 50:07] eu falei do Fargate,
[50:08 - 50:09] que é um serviço
[50:09 - 50:11] lá do Amazon.
[50:11 - 50:12] O Fargate,
[50:12 - 50:12] ele cobra
[50:12 - 50:13] por segundo
[50:13 - 50:14] de uso.
[50:15 - 50:15] Então assim,
[50:15 - 50:16] imagina que
[50:16 - 50:17] por alguns segundos
[50:17 - 50:18] ali,
[50:18 - 50:19] você precisou
[50:19 - 50:20] de mais CPU.
[50:20 - 50:21] Então assim,
[50:21 - 50:23] por que mais CPU
[50:23 - 50:23] e mais máquina?
[50:24 - 50:24] O legal aqui,
[50:25 - 50:25] pessoal,
[50:25 - 50:26] é porque assim,
[50:26 - 50:26] lembra que eu falei
[50:26 - 50:27] para vocês que eu tenho
[50:27 - 50:28] um limite da máquina?
[50:29 - 50:30] E eu também tenho
[50:30 - 50:31] um limite do software.
[50:31 - 50:31] O que ele faz?
[50:31 - 50:32] Ele cria outra máquina.
[50:32 - 50:33] Então agora eu tenho
[50:33 - 50:35] duas instâncias
[50:35 - 50:35] do software.
[50:36 - 50:37] Se esse cara aqui
[50:37 - 50:37] aguenta 25,
[50:38 - 50:39] a hora que eu tiver duas,
[50:39 - 50:40] eu aguento 50.
[50:40 - 50:41] A hora que eu tiver 4,
[50:41 - 50:42] eu aguento 100.
[50:43 - 50:43] Então se eu tiver
[50:43 - 50:44] 100 pessoas
[50:44 - 50:45] acessando agora,
[50:45 - 50:46] eu vou ter 4 instâncias
[50:46 - 50:48] para ser capaz
[50:48 - 50:49] de aguentar
[50:49 - 50:50] essa 100.
[50:50 - 50:51] A hora que eu tiver
[50:51 - 50:52] só 20 de novo,
[50:52 - 50:53] ele vem diminuindo
[50:53 - 50:54] e fica só com uma.
[50:55 - 50:55] Então assim,
[50:55 - 50:56] essa questão
[50:56 - 50:57] de você ser escalável
[50:57 - 50:58] é nesse sentido.
[50:58 - 50:59] O Maltic
[50:59 - 51:00] funciona perfeitamente
[51:00 - 51:00] desse modo.
[51:01 - 51:02] É muito bom
[51:02 - 51:02] usar o Maltic assim.
[51:03 - 51:04] Maltic grande
[51:04 - 51:05] geralmente é assim.
[51:06 - 51:07] Na hora que você não usa,
[51:07 - 51:08] você paga pouco
[51:08 - 51:10] e você vai pagar
[51:10 - 51:11] o que você usar.
[51:11 - 51:12] É uma cobrança
[51:12 - 51:13] mais justa,
[51:13 - 51:14] porém,
[51:14 - 51:15] é um coringa.
[51:15 - 51:16] se você usar
[51:16 - 51:17] o Maltic carregado
[51:17 - 51:18] o mês inteiro,
[51:18 - 51:19] vai vir caro.
[51:19 - 51:20] Mas você fala assim,
[51:20 - 51:20] nossa Luiz,
[51:20 - 51:21] eu tenho aqui um caso
[51:21 - 51:21] que é o seguinte,
[51:21 - 51:22] eu tenho assim,
[51:22 - 51:24] às 6 da tarde,
[51:24 - 51:25] eu preciso mesmo
[51:25 - 51:26] que eu tenha
[51:26 - 51:27] 3 máquinas rodando.
[51:28 - 51:28] O resto,
[51:28 - 51:29] a noite,
[51:29 - 51:29] a madrugada,
[51:30 - 51:30] o período da noite,
[51:30 - 51:31] o período da manhã,
[51:31 - 51:33] eu tenho muito pouco acesso.
[51:33 - 51:34] Esse aqui é o melhor formato,
[51:34 - 51:34] gente,
[51:35 - 51:35] para você poder fazer
[51:35 - 51:36] essa escalabilidade.
[51:36 - 51:38] Então ele vai automaticamente
[51:38 - 51:39] duplicando para você
[51:39 - 51:40] para atender
[51:40 - 51:40] cada demanda
[51:40 - 51:41] e automaticamente
[51:41 - 51:41] ele tira
[51:41 - 51:43] essas máquinas duplicadas
[51:43 - 51:44] para poder depois
[51:44 - 51:45] voltar a ser uma só.
[51:47 - 51:47] Então sim,
[51:47 - 51:48] nesse modo aqui,
[51:48 - 51:48] pessoal,
[51:48 - 51:50] é onde o Maltic funciona melhor.
[51:51 - 51:52] Lógico que o Maltic
[51:52 - 51:52] pequeno não precisa,
[51:53 - 51:54] ele nunca vai aumentar
[51:54 - 51:54] as instâncias,
[51:54 - 51:55] né?
[51:55 - 51:57] Mas caso vocês pegam o Maltic
[51:57 - 51:57] e falam assim,
[51:57 - 51:57] nossa Luiz,
[51:57 - 51:59] eu vou ter Chrome aqui para rodar,
[51:59 - 51:59] por exemplo,
[52:00 - 52:02] tem gente que manda
[52:02 - 52:02] broadcast
[52:02 - 52:04] uma vez por semana.
[52:05 - 52:06] Uma vez por semana
[52:06 - 52:06] você pode configurar
[52:06 - 52:08] para ele instanciar a máquina,
[52:08 - 52:08] ou seja,
[52:08 - 52:09] você vai criar a máquina,
[52:10 - 52:11] vai disparar o seu e-mail
[52:11 - 52:13] e vai apagar a máquina.
[52:13 - 52:13] Você vai pagar
[52:13 - 52:14] ao longo do mês
[52:14 - 52:16] só essas horas
[52:16 - 52:17] que ficou rodando a Chrome,
[52:17 - 52:17] assim,
[52:17 - 52:18] que disparou o e-mail
[52:18 - 52:19] e depois não cobra mais.
[52:19 - 52:20] Em vez de vir lá
[52:20 - 52:22] uma cobrança cheia mensal,
[52:23 - 52:24] vai vir só os minutos
[52:24 - 52:24] ou horas
[52:24 - 52:25] que executou
[52:25 - 52:26] aquela Chrome ali.
[52:27 - 52:28] Então, assim,
[52:29 - 52:30] você consegue fazer
[52:30 - 52:32] essa distinção,
[52:32 - 52:34] esse caso aqui, né?
[52:34 - 52:34] Então, assim,
[52:35 - 52:36] é muito bom
[52:36 - 52:37] você ter a opção
[52:37 - 52:38] o Maltic
[52:38 - 52:39] que ele foi desenhado,
[52:39 - 52:40] não foi originalmente
[52:40 - 52:41] desenhado para trabalhar assim,
[52:41 - 52:43] mas é perfeitamente possível
[52:43 - 52:44] trabalhar com o Maltic
[52:44 - 52:44] desse jeito.
[52:45 - 52:46] E assim,
[52:46 - 52:47] esse aqui é o melhor cenário
[52:47 - 52:49] para um Maltic grande,
[52:49 - 52:50] porque você pode pegar
[52:50 - 52:51] ontem o maior gargalo dele,
[52:52 - 52:52] ah Luiz,
[52:52 - 52:53] o meu maior gargalo
[52:53 - 52:54] é a Chrome,
[52:54 - 52:54] então, assim,
[52:54 - 52:55] a hora que eu vou disparar o e-mail,
[52:56 - 52:57] eu tenho um cliente aqui, pessoal,
[52:57 - 52:58] que é sensível a tempo.
[52:59 - 52:59] Então, assim,
[52:59 - 53:01] se o Maltic está lento,
[53:01 - 53:01] não tem problema.
[53:02 - 53:03] Mas quando ele vai disparar o e-mail,
[53:03 - 53:04] ele quer que o e-mail
[53:04 - 53:05] saia em 15 minutos.
[53:06 - 53:06] Então, assim,
[53:06 - 53:07] muita fintech, assim,
[53:07 - 53:09] subiu uma ação da bolsa,
[53:09 - 53:10] o cara vai fazer uma live
[53:10 - 53:10] daqui a meia hora.
[53:11 - 53:12] Ele quer que daqui a meia hora
[53:12 - 53:14] 200 mil pessoas
[53:14 - 53:15] recebam esse e-mail.
[53:15 - 53:16] Então, o que eu vou fazer?
[53:16 - 53:18] Eu vou escalar ali a Chrome.
[53:18 - 53:19] Eu vou criar várias instâncias
[53:19 - 53:20] de disparo de e-mail,
[53:21 - 53:22] vou fatiar a minha base
[53:22 - 53:23] e vai rodar tudinho
[53:23 - 53:24] ao mesmo tempo, né?
[53:25 - 53:25] Então, assim,
[53:25 - 53:27] é perfeitamente possível
[53:27 - 53:27] configurar o Maltic
[53:27 - 53:28] para trabalhar assim.
[53:29 - 53:30] E aí,
[53:30 - 53:31] eu falei, né?
[53:31 - 53:32] Isso aí é ponto do Maltic.
[53:33 - 53:33] Porque na hora que você
[53:33 - 53:34] vai defender lá o Maltic,
[53:34 - 53:35] onde você vai pôr lá
[53:35 - 53:37] na sua proposta,
[53:37 - 53:38] o cara chega e fala
[53:38 - 53:39] para você assim,
[53:39 - 53:39] eu falo,
[53:39 - 53:39] Luiz,
[53:39 - 53:40] eu tenho a base
[53:40 - 53:41] de 500 mil contatos.
[53:42 - 53:44] e eu preciso
[53:44 - 53:45] que esse e-mail
[53:45 - 53:46] saia em uma hora.
[53:47 - 53:48] É isso aqui.
[53:48 - 53:49] A única maneira
[53:49 - 53:50] que tem de fazer isso
[53:50 - 53:52] é desse modo aqui.
[53:52 - 53:53] Eu vou falar,
[53:53 - 53:53] beleza, Carol,
[53:53 - 53:55] vai ser o seguinte.
[53:56 - 53:56] Na hora que for
[53:56 - 53:57] mandar o e-mail lá,
[53:57 - 53:58] o sistema vai percebendo
[53:58 - 53:59] que o sistema
[53:59 - 53:59] está carregando,
[54:00 - 54:01] ele vai cobrar
[54:01 - 54:02] seu muito mais
[54:02 - 54:03] do que ele cobra normalmente.
[54:04 - 54:05] Mas vai funcionar, né?
[54:06 - 54:06] Então, sim,
[54:06 - 54:07] é importante, pessoal,
[54:07 - 54:08] vocês entenderem.
[54:08 - 54:09] Então, tem esses três modos, tá?
[54:09 - 54:10] Eu tenho um modo tradicional
[54:10 - 54:12] que todo mundo aí usa,
[54:12 - 54:14] que é roda normal, tá?
[54:14 - 54:15] E que vai atender vocês
[54:15 - 54:16] por um bom tempo.
[54:17 - 54:18] A hora que vocês verem
[54:18 - 54:19] que está ficando ruim,
[54:20 - 54:21] vamos para o modo otimizado
[54:21 - 54:22] que eu vou separar
[54:22 - 54:24] em máquinas diferentes, né?
[54:24 - 54:25] Vai chegar uma hora
[54:25 - 54:26] que vai chegar no limite
[54:26 - 54:28] e aí que nesse cara aqui
[54:28 - 54:29] não tem limite, né?
[54:29 - 54:30] Aí ele vai atender
[54:30 - 54:32] o quanto o bolso aguentar, né?
[54:32 - 54:33] Literalmente, né?
[54:33 - 54:35] Enquanto tiver ali grana
[54:35 - 54:36] para poder pôr 30 máquinas
[54:36 - 54:37] rodando o Maltic,
[54:38 - 54:39] ele vai aguentar, né?
[54:39 - 54:40] Então, assim,
[54:40 - 54:41] por isso que eu falo para vocês, né?
[54:41 - 54:42] O Maltic é um sistema
[54:42 - 54:42] que ele atende
[54:42 - 54:45] o pequeno e o grande, né?
[54:45 - 54:46] É perfeitamente possível atender
[54:46 - 54:49] com um custo abaixo ainda.
[54:49 - 54:49] Vai ver lá
[54:49 - 54:50] quanto que não é o Maltic
[54:50 - 54:52] para 500,
[54:52 - 54:54] um outro sistema
[54:54 - 54:54] para 500,
[54:54 - 54:55] alguns nem têm opção
[54:55 - 54:57] para 500 mil contatos,
[54:57 - 54:58] um milhão de contatos.
[54:59 - 55:00] O cara vai gastar,
[55:00 - 55:01] com certeza,
[55:01 - 55:01] só de Maltic
[55:01 - 55:02] com 5 pau,
[55:02 - 55:03] 6 pau por mês,
[55:03 - 55:03] mas assim,
[55:03 - 55:04] é um terço,
[55:04 - 55:05] um quarto do que ele gastaria
[55:05 - 55:07] em qualquer outro sistema
[55:07 - 55:07] e às vezes
[55:07 - 55:08] nem tem outro sistema, né?
[55:08 - 55:10] Ele vai ter que usar isso aqui mesmo
[55:10 - 55:10] e não tem o que fazer.
[55:11 - 55:11] Mas assim,
[55:12 - 55:14] é um sistema fantástico, né?
[55:14 - 55:15] Na próxima aula agora
[55:15 - 55:15] a gente vai ver isso daí,
[55:16 - 55:16] como é que eu faço
[55:16 - 55:17] para configurar isso aí
[55:17 - 55:18] nas crons, tudo, né?
[55:19 - 55:20] Eu vou passar pelas crons
[55:20 - 55:20] com você,
[55:21 - 55:21] vou mostrar os parâmetros
[55:21 - 55:22] delas, tudo.
[55:23 - 55:23] E assim,
[55:24 - 55:26] é uma ferramenta fantástica, né?
[55:26 - 55:27] Não sei se todos vocês
[55:27 - 55:28] já tinham imaginado
[55:28 - 55:30] esse modo de funcionamento
[55:30 - 55:30] do Maltic,
[55:31 - 55:32] mas é um conteúdo legal,
[55:33 - 55:33] assim,
[55:33 - 55:34] quando vocês forem
[55:34 - 55:35] fazer um orçamento
[55:35 - 55:37] e for visitar um cliente
[55:37 - 55:38] ou tiver uma bucha enorme
[55:38 - 55:38] da mão
[55:38 - 55:40] de um cara grande
[55:40 - 55:40] que trabalha
[55:40 - 55:41] com tráfego grande,
[55:42 - 55:43] assiste a aula de novo
[55:43 - 55:43] e fale assim,
[55:43 - 55:43] ah,
[55:43 - 55:45] o Maltic consegue, né?
[55:45 - 55:46] Aqui na partícula
[55:46 - 55:47] a gente faz a consultoria,
[55:47 - 55:47] porque é um assunto
[55:47 - 55:48] super técnico isso aqui,
[55:49 - 55:51] mas é importante vocês entenderem
[55:51 - 55:52] que o Maltic funciona
[55:52 - 55:53] para todo mundo, né?
[55:53 - 55:54] E não funciona
[55:54 - 55:55] do mesmo jeito, né?
[55:55 - 55:57] Cada um vai ter o seu
[55:57 - 55:58] o seu
[55:58 - 56:00] modo de operar aí.
[56:01 - 56:01] Pessoal,
[56:01 - 56:02] alguém tem alguma pergunta?
[56:10 - 56:11] Deixa eu ver aqui
[56:11 - 56:12] as perguntas do chat,
[56:12 - 56:13] deixa eu trazer para cá.
[56:17 - 56:19] O blog está na Hostinger,
[56:19 - 56:20] junto com
[56:20 - 56:23] é bom pôr em outro servidor.
[56:23 - 56:24] A Hostinger
[56:24 - 56:25] é muito boa, viu, Rose?
[56:25 - 56:26] Para hospedar o WordPress.
[56:27 - 56:28] Eu tenho vários clientes
[56:28 - 56:29] que hospedam lá na Hostinger
[56:29 - 56:31] e lá usa Lightspeed, né?
[56:31 - 56:32] Então, assim,
[56:32 - 56:33] eles são muito bons
[56:33 - 56:34] na questão do WordPress mesmo,
[56:34 - 56:34] assim,
[56:34 - 56:35] não tem nenhum
[56:35 - 56:37] cupom de filiado deles, tá?
[56:37 - 56:38] Mas é que, assim,
[56:38 - 56:38] a gente tem que elogiar
[56:38 - 56:39] serviços que é bom.
[56:39 - 56:40] Mas pro Maltic,
[56:41 - 56:42] até pode pôr na Hostinger mesmo,
[56:43 - 56:44] mas não põe a junto,
[56:44 - 56:44] assim,
[56:45 - 56:46] pede para que eles
[56:46 - 56:47] instalem a parte,
[56:47 - 56:47] entendeu?
[56:48 - 56:49] para justamente um
[56:49 - 56:50] não atrapalhar o outro, né?
[56:50 - 56:50] Hoje, o WordPress,
[56:50 - 56:51] ele precisa
[56:51 - 56:52] de ter máquina
[56:52 - 56:54] só para ele aí, né?
[56:55 - 56:56] Não, Luiz,
[56:56 - 56:57] eu perguntei assim,
[56:57 - 56:58] porque o meu blog
[56:58 - 56:58] está lá,
[56:58 - 57:00] mas o Maltic
[57:00 - 57:02] na DigitalOcean.
[57:02 - 57:02] Isso.
[57:03 - 57:03] Então,
[57:03 - 57:04] pode ficar desse jeito.
[57:04 - 57:05] Pode ficar assim,
[57:05 - 57:05] ótimo.
[57:05 - 57:06] tirar da Hostinger
[57:06 - 57:08] e pôr na DigitalOcean.
[57:08 - 57:08] Não,
[57:08 - 57:09] certinho,
[57:09 - 57:10] certinho assim.
[57:10 - 57:11] Até porque,
[57:11 - 57:12] Rosi,
[57:12 - 57:12] porque assim,
[57:12 - 57:13] a Hostinger,
[57:13 - 57:13] ela,
[57:14 - 57:15] nem todos os servidores
[57:15 - 57:16] dela estão no Brasil,
[57:17 - 57:17] mas assim,
[57:18 - 57:19] pro mundo do WordPress,
[57:19 - 57:21] o setup dele é muito bom,
[57:21 - 57:22] entendeu?
[57:22 - 57:23] Se você colocasse o Maltic ali,
[57:24 - 57:24] não ia ficar legal,
[57:25 - 57:25] mas assim,
[57:26 - 57:26] pro mundo do Maltic,
[57:27 - 57:28] ele ficar lá no DigitalOcean,
[57:28 - 57:29] tá bom pra ele,
[57:29 - 57:30] entendeu?
[57:30 - 57:31] Se você inverter,
[57:31 - 57:31] isso não ia ficar bom.
[57:32 - 57:32] Então,
[57:32 - 57:34] se você colocasse o Maltic na Hostinger
[57:34 - 57:35] e o blog no DigitalOcean,
[57:35 - 57:37] você ia perceber que ia ter latência,
[57:37 - 57:39] ia pular naquele GTMetrics,
[57:39 - 57:40] aí você ia ver que tá demorando
[57:40 - 57:41] pra carregar,
[57:41 - 57:42] mas não é o caso,
[57:42 - 57:43] tá certinho.
[57:43 - 57:44] O setup seu é o ideal,
[57:45 - 57:45] assim, sabe?
[57:46 - 57:47] O provedor,
[57:47 - 57:48] o WordPress,
[57:48 - 57:49] um provedor pra WordPress
[57:49 - 57:51] e o Maltic num lugar
[57:51 - 57:52] onde pra rodar o Maltic.
[57:52 - 57:53] Tá certinho.
[57:59 - 58:01] Tiago perguntou aqui
[58:01 - 58:02] da sequência.
[58:02 - 58:02] Então, pessoal,
[58:02 - 58:03] eu vou finalizar essa aula
[58:03 - 58:06] e vocês usam o próximo link
[58:06 - 58:06] pra gente poder começar
[58:06 - 58:07] a outra aula, tá?
[58:07 - 58:08] Pra podendo misturar
[58:08 - 58:08] aqui a gravação,
[58:09 - 58:09] tá bom?
[58:09 - 58:10] Aí tem dez minutinhos,
[58:10 - 58:11] eu já chamo vocês
[58:11 - 58:12] no grupo de novo ali.
[58:12 - 58:13] Cinco minutinhos
[58:13 - 58:13] eu já chamo vocês
[58:13 - 58:14] pra gente fazer
[58:14 - 58:16] uma nova aula no Zoom.
[58:16 - 58:17] Beleza?
[58:19 - 58:19] Beleza.
[58:20 - 58:21] Conto com vocês lá, pessoal.
[58:21 - 58:21] Um abraço.
[58:22 - 58:22] Um abraço.

---

## 📄 Transcrição Integral Contínua

Pessoal, nessa aula de hoje aqui, a gente vai falar sobre como o Mautic funciona.
Todo mundo aqui eu acho que já usa o Mautic, já tem algum tipo de contato com o Mautic, né?
Mas a Sarah que tá aqui me ajudando aí, a Sarah vê que vira e mexe aparece alguém que já usa o Mautic ou que não tem muito contato com o Mautic
e não entende como é que ele funciona, não entende ali os pormenores do Mautic, vamos dizer assim, né?
Como que é a estrutura dele.
E é importante entender a estrutura dele pelo seguinte motivo, né?
Assim de...
Entendendo a estrutura dele, você vai saber aonde ele quebra, o que quebra, o que funciona, como que você vai escalar ele,
como que você vai inserir dados nele, como que vai sair dados dele.
Então é interessante conhecer essa arquitetura do Mautic, até pra facilitar aí a vida, né?
De quem tá querendo se tornar aí um consultor também, ou de novo, né?
Quem trabalha como agência, como freelance e precisa defender ali o Mautic, é importante entender como é que funciona essa estrutura.
E muitas vezes, pessoal, assim, cansado de ver nesses seis anos aí, o Mautic...
Ah, Luiz, o Mautic tá lento, o Mautic não funciona, o Mautic tá quebrado.
Justamente por não entender a estrutura e não entender o modo como ele vai funcionar, né?
É uma ferramenta fantástica, né?
Muito boa mesmo, assim.
Eu sou um entusiasta do Mautic, mas eu comecei a gostar mais dele depois que eu entendi, né?
Como é que ele funciona, como que a gente pode configurar ele e pôr o bicho pra funcionar.
Eu acho que todo mundo aqui tem um Mautic funcionando.
E eu vou mostrar pra vocês, assim, o Mautic é dividido em duas partes, vamos dizer, né?
O Mautic é um sistema muito complexo em termos de desenvolvimento, né?
Ele é muito complexo mesmo.
E ele é dividido em duas partes.
Você tem o front-end e o back-end.
O legal do Mautic é que o que é pesado, o que é demorado, o que é problemático, ele colocou no back-end pra poder funcionar.
Que, no caso, eles são as crons.
Todo o restante, e geralmente a gente vai trabalhar com um input de dados, fica no front-end.
Então, quando vocês pensarem no Mautic, vocês têm que pensar o seguinte.
É como se eu tivesse dois sistemas ali funcionando.
Tem um sistema que vocês veem, que é a telinha que a gente tá acessando.
Eu coloquei aqui o admin, né?
Que é aquele painel que a gente abre.
Os formulários que as pessoas acessam.
As landing pages.
Tem o tracking.
Tá colhendo ali a abertura de e-mail.
Páginas visitadas.
Tem a API.
Quem usa aí o N2N, que tá imputando dados ali dentro do Mautic.
Quem usa as landing pages do próprio Mautic.
Eu não sou muito fã, mas tem muita gente que usa a landing page do Mautic.
E tem o Focus, né?
Aqueles pop-ups também.
Eu gosto bastante do Focus.
Apesar de ter o Elementor aí, que monta uns pop-ups muito bonitos aí.
Eu acho que o Focus, ele faz bem o seu.
Isso aqui, pessoal.
Essa parte do front-end.
É o que a gente tá vendo.
E é o, vamos dizer assim, o processo mais leve do Mautic.
É onde, geralmente, a gente não tem problema.
Então, às vezes, só porque o Mautic tá abrindo.
Ah, Luiz, loguei no meu Mautic.
Não quer dizer que esse back-end esteja funcionando.
E o contrário também.
E o contrário também.
Às vezes, quebra o front-end, mas o back-end tá funcionando.
Então, é importante entender que vocês têm que lidar com dois Maltics.
São duas realidades.
Às vezes, trava alguma coisa, você não consegue identificar no front-end.
Tem que ir lá no servidor, olhar o log e ver que, putz, teve um segmento aqui que travou.
Teve uma campanha que travou.
Então, quando a gente lida com o Mautic, eu tenho que sempre lidar com esses dois sistemas.
E ainda bem que o Mautic foi feito assim.
Daqui a pouco, eu vou mostrar pra vocês os três modos que a gente pode fazer o deploy do Mautic.
Que a gente pode pôr o Mautic pra rodar.
E o interessante do Mautic é que, assim, ele não foi desenhado dessa maneira.
Mas, como ele é bem feito nesse sentido, acabou que foi possível a gente poder utilizar o Mautic em diferentes maneiras.
Então, sim, pessoal.
O que tem que ficar de lição pra vocês aqui é o seguinte.
Quando alguém fala assim, ó, Luiz, não tá funcionando.
Não é porque você conseguiu olhar no seu front-end, logou, olhou o e-mail, que tá funcionando.
Lembre-se que também existe esse outro Maltic, que é o que roda no back-end.
Que você vai ter ali as crons, todas elas.
Na próxima aula hoje, que a gente vai falar sobre as crons.
E também as webhooks de saída, né?
Aqueles webhooks que você envia informação pra algum outro sistema.
Então, é importante notar isso.
Às vezes, pessoal, na hora de você rodar um comando na mão, lá no terminal, no back-end,
você esquece de permissão de arquivo, você esquece de alguma coisa, né?
E aí você quebra o front-end.
Então, o Maltic fica inacessível, vamos dizer assim.
E é bom entender essa divisão, tá?
Quem usa muito o WordPress, usa...
O WordPress também tem Chrome, também tem um processo de back-end ali.
Mas é muito diferente do Maltic, né?
Então, a gente acaba falando assim, ó, Luiz, se eu tô entrando no WordPress, ele tá funcionando.
E é verdade.
Mas no Maltic não é assim, tá, gente?
Você tá acessando ele, não necessariamente significa que ele esteja funcionando.
Ele pode tá tudo parado, não disparando e-mail, ele pode não tá rodando campanha,
ele pode não tá rodando segmento, mas você navega normalmente nele,
dá uma impressão ali que tá tudo bem.
Tá certo?
A gente geralmente acha que o Maltic tá ruim quando não loga.
Mas não, né?
Eu tenho dois lugares pra olhar, né?
O não logar é pior, né?
Porque daí você perde mesmo ele, vamos dizer assim.
Mas às vezes você consegue navegar no seu Maltic normalmente,
mas ele não tá processando nada, ele não tá executando nenhuma ação aí.
Alguém tem alguma pergunta, alguma dúvida, algum comentário sobre essa divisão do Maltic?
Do front-end do Maltic e o back-end do Maltic?
O Thiago perguntou, é possível que aconteça um conflito?
É, assim, a maioria dos sistemas hoje, Thiago, eles são divididos mesmo, né?
Assim, justamente pra que um item não pare outro, né?
Então, no pior dos casos, assim, eu prefiro que o meu Maltic não envie um e-mail por algum problema
do que eu não consiga acessar ele, né?
Então, assim, na hora de você escolher uma coisa ruim, a gente escolhe a menos pior, né?
Então, assim, menos pior, eu consegui acessar o Maltic, né?
Então, eles são divididos mesmo, né?
Agora, você tem que fazer dois diagnósticos, né?
Quando você vai olhar o Maltic e vai ver se tá funcionando, são dois diagnósticos.
Uma no front-end é abrir o painel dele, abrir as telinhas, editar um formulário, editar um e-mail,
abrir um contato, editar um contato, pra verificar se no front-end tem algum problema.
Às vezes, ali mesmo, já cruza o problema.
Quando você faz upgrade, quando você faz migração,
ou então, enfim, né?
Ele montou um segmento lá e pôs alguma data inválida, ele quebra também.
Quem trabalha com API, sincroniza informações através de API,
sabe que data é um problema, né?
O N2N, graças a Deus, resolve muito bem esse problema pra gente.
Mas, às vezes, só o fato de você salvar uma data errada no Maltic é o suficiente
pra você não editar um contato, nem abrir um contato.
Então, assim, putz, é um problemão isso daí, né?
Ele não trata muito isso.
Infelizmente, ele não executa muito bem algumas coisas.
Mas a gente consegue, sabendo que ele tem esse problema,
a gente consegue tratar antes, né?
Mas, assim, às vezes você não consegue identificar.
Você vai abrir o contato, tá abrindo.
Você vai mexendo no formulário, tá mexendo.
Às vezes, você manda e-mail de teste pela interface e o e-mail sai.
Entendeu?
O problema, às vezes, tá nesse segundo ambiente,
que é o back-end ali.
Às vezes, é ali que a Chrome tá rodando.
Ou algum comando, PHP, faltou memória.
Tem uma série de problemas que pode dar ali.
E que, às vezes, não reflete ali no front-end.
Do WordPress pro Malte.
Porque, assim, o WordPress, ele é um sistema...
Assim, o WordPress, ele não usa nenhum framework.
O WordPress, ele é extremamente testado.
O WordPress, eles preferem lançar, não lançar o WordPress,
do que lançar um WordPress bugado.
O Malte já é outra história, né?
Assim, já é um...
São outros 500 ali.
Então, assim...
Diferencia em várias coisas, né?
O WordPress, em teoria, é um sistema muito mais simples do que o Malte.
Apesar de você ter um mundo de possibilidades com o WordPress também,
tecnicamente, ele é mais simples.
O modo como ele funciona, né?
O Malte já é muito mais complexo,
porque é um sistema complexo mesmo, né?
Onde a automação trafega muito dados no Malte.
Então, assim, ele é bem diferente no WordPress nesse sentido.
Desde a configuração do servidor,
até o modo como a gente faz a manutenção dele, né?
Um servidor que roda o WordPress,
geralmente não roda bem o Malte.
Roda o Malte, mas não roda bem, né?
Então, assim, eles são bem diferentes mesmo nesse sentido, né?
O WordPress, o Malte.
Apesar de os dois serem feitos em PHP,
apesar dos dois usarem o MySQL,
apesar de você poder ter um Apache, um Nginx,
apesar de parecer ser muito igual,
eles são totalmente diferentes, né?
Nesse sentido, né?
O que eu gostaria que tivesse no Malte
em relação ao WordPress é mais ali o processo,
a maneira como eles gerenciam mesmo, né?
A ferramenta, o sinlease.
Às vezes, no Malte, a gente tem que descobrir muita coisa ali,
coisa que no mundo do WordPress realmente não acontece.
Mas é o modo como ele funciona.
É um sistema complexo demais, né?
Demais, assim.
Por ele ser bom, ele é complexo.
Não tem como não ser, né?
Mas, assim, os dois têm...
Cada um tem as suas peculiaridades aí, né?
Alguém tem mais alguma pergunta?
Ah, o Thiago, aqui ainda,
se o problema for no front-end, é mais fácil de analisar.
Sim.
No caso do back-end, eu tenho que olhar o log.
Daqui a pouco eu vou mostrar para vocês aqui
como é que eu olho o log na próxima aula
quando a gente for ver o Chrome.
Mas, assim, no front-end é mais fácil.
Não logou ou alguma coisa não abriu,
você fala, opa, tem coisa errada aqui.
No back-end, você já percebe que você agendou o e-mail e não saiu,
você criou um segmento e ele não foi preenchido,
você configurou uma campanha e aquela campanha não rodou.
Aí você fala, putz, isso aqui roda no back-end, né?
Então, a gente vai lá e olha no log do back-end.
Nesse sentido que é um pouco mais complicado
da gente identificar o problema.
Mas é interessante saber que tem essas duas divisões.
Alguém mais tem alguma dúvida?
O Thiago perguntou se é bom ter um Maltic e um Wordpress no mesmo servidor.
Então, Thiago, é bom, essa pergunta é boa, porque assim,
eu sei que muita gente aqui acaba pegando uma máquina e rodando vários Maltics e Wordpress nela.
Se for com o Docker, não é um problema.
Com o Docker não é um problema, porque o Docker vai isolar os ambientes,
eles vão competir a CPU, eles vão competir para usar a memória,
eles vão competir para usar os recursos do sistema operacional,
mas você pode dar um pouquinho mais de CPU, um pouquinho mais de memória para a máquina
e essa competição fica mais sadia.
Agora, se não for via Docker, aí é complicado,
porque não tem como ter duas configurações no mesmo servidor.
Até tem, né, o Easy Engine faz isso,
outros sistemas que não usam Docker fazem isso.
Mas aí já começa a complicar muito, entendeu?
Então, assim, é bom, até assim, como boa prática é,
usa um sistema por máquina, até porque a máquina não é cara,
a gente falou um pouco de preço ontem, né, assim,
putz, eu vou pagar 10 dólares.
Se você querer pagar 10 dólares, rodar dois sistemas,
aí já está assim, eu estou super utilizando aquele recurso meu ali.
Então, é bom sempre a gente separar isso daí.
Falar assim, eu vou ter uma maquinazinha para o meu WordPress,
uma maquinazinha para o meu Maltic.
Pelo menos, se um travar, não interfere no outro, né?
Quando você vai fazer um upgrade de uma máquina, às vezes demora,
então você vai derrubar os dois sistemas,
às vezes você vai fazer um upgrade só por causa do Maltic.
Então, tem uma série de prós e contras.
Tem mais contras do que pró, né?
Você utilizar vários Maltics e uma máquina.
Se for com o Docker, eu posso limitar o quanto que eles usam.
Então, assim, é contornaval e não é tão problemático.
Mas se não for com o Docker, eu não recomendo mesmo você utilizar isso daí.
Porque o setup para os dois é totalmente diferente.
Um dos dois vai ficar ruim.
Se você pegar um WordPress e pôr no setup do Maltic,
alguma coisa não vai ficar legal também,
porque é muito diferente o que eles...
A proposta dos dois, né?
Então, assim, não é o ambiente ideal, não.
Você ter dois sistemas desse tipo na mesma máquina.
Não só o Maltic, tá, gente?
Outros também.
Agora, por exemplo, assim,
ah, o N20, eu já coloco o Metabase junto,
o MongoDB junto, já é outra história.
Mas falando de Maltic, que é um sistema que processa informação
24 horas por dia,
o load da máquina fica muito alto o tempo inteiro,
é Chrome rodando o tempo inteiro,
aí eu já não gosto, eu já não recomendo, entendeu?
Então, assim, tentar...
É lógico que, se tiver uma máquina boa, beleza, né?
Mas tentar não abusar.
O melhor cenário mesmo é você ter máquina separada.
Pessoal, ainda que sobre como o Maltic funciona,
é importante entender que o Maltic,
ele tem basicamente três modos de você inserir informação nele.
Ele tem uma API, né, que é através do N20, por exemplo,
quem usa o Hotmart, tem lá o ListBoss,
tudo trafega pela API do Maltic.
Eu posso importar um contato, né?
Todo mundo vai lá, gera um arquivinho CSV,
e importa no Maltic.
E eu tenho também o próprio lead,
me dando os dados dele,
que aí é o mundo ideal, né?
Ele vai lá, preenche o meu formuláriozinho e pum,
me dá o nome, o RG, D, o CPF,
brincando, não me tá pegando isso daí, né?
Mas ele mesmo preenche o formulário
e ele mesmo se cadastra no meu sistema.
Esse é o melhor cenário.
Então é importante entender que o Maltic tem esses três pontos aqui.
Luiz, eu posso acessar o banco de dados do Maltic
diretamente para poder inserir contato?
Pode também.
A parte ruim disso, pessoal,
é que daí você tá dando uma volta para um...
Você tá pegando um atalho que é perigoso, né?
Então, assim, quando a informação passa pelo Maltic,
o Maltic trata a informação,
ele processa a informação,
ele gera log.
Então, quando você insere um contato pela API,
ou quando você importa,
ele marca lá.
Então, vamos supor, assim, a Rose.
A Rose foi lá e importou 10 contatos no Maltic.
Vai registrar lá o dia e a hora que a Rose fez isso.
Se a Rose vai pelo banco direto,
vai brotar lá 10 contatos
e eu não sei quem que é.
Ou então, no caso aqui da API.
Um tempo atrás mesmo,
eu passei por uma situação,
até contei numa live,
eu tava aqui, né?
A todo custo, montando
um banco de dados de número de telefone
e...
Número de telefone,
quem já trabalhou sabe que é muito chato, né?
Eu crio um campinho lá
pra salvar o país que é
e outro campo que o Maltic tem
pra poder salvar o número.
E aí eu...
Pra poder validar depois, né?
Então, a minha ideia era o quê?
Era processar minha base de dados,
pegar o número de telefone,
eu validava lá no e-mail first
e salvava bonitinho,
do jeitinho que eu preciso usar ele.
E funcionou perfeitamente.
Consegui, assim,
seiscentos e poucos
num telefone lá.
Aí eu comecei a...
Aí, aquele lado...
Aquele outro...
O daqui é bonzinho,
o daqui é ruim, né?
Aí ele pegou o outro...
O outro falou assim, ó...
Luiz, pega do HubSpot também.
Aí eu peguei e falei,
nossa, é verdade, né?
Vou pegar os dados
do telefone do HubSpot.
E comecei a salvar, né?
Aconteceu o seguinte.
Números de telefone...
Assim, o telefone que eu tinha
no meu banco
era realmente o atual
porque eu tinha feito live.
Então, um monte de gente entrou
e colocou lá o telefone dele.
O que eu tinha no meu CRM
já era muito antigo.
Era assim, de dois anos atrás.
E começou a sobrescrever.
Então, ele não só vinha
no número antigo,
como vinha no formato errado.
Um belo dia eu falei assim, ó...
Vou usar, né?
Pra poder anunciar aqui
a Universidade de Maldica.
Eu vou usar os telefones.
Eu comecei a olhar e falei,
nossa, mas tá diferente o formato, né?
Não tava...
A última vez que eu olhei
não tava assim.
Aí que eu fui lá no Maldica
que tem aquela minha auditoria,
a gente vai conhecer ela, né?
Mais pra frente aí.
Aí eu falei, putz, olha só, né?
Em fevereiro,
eu ajustei a minha base.
Em maio,
eu baguncei ela.
Mas mostrou lá
que foi eu,
um usuário, né?
Eu queria um usuário pra tudo, né?
Então, teve um usuário
que fez atualizar a manutenção.
E o usuário N2N,
que era o usuário
que vinha do HubSpot,
bagunçava a minha integração.
Então, sim,
a parte boa
de passar pela API do Maldica,
quando dá um problema,
pelo menos você consegue
arrumar o...
achar o culpado.
Então, você fala assim,
putz, né?
Beleza, né?
Então, aí foi mais fácil
pra eu poder ir falar assim,
já sei onde há o problema.
Tá vindo naquele marvado,
aquele HubSpot.
Então, assim,
eu tratei melhor a informação.
Se já tinha,
não atualizava, né?
Então, assim,
é importante ter,
você passar pelo caminho certo.
Nem sempre, pessoal,
os leads,
eles vêm por formulários.
No meu caso aqui,
por exemplo,
quem chama no chat
vem pro meu Maldica,
então vem pela API.
De tempos em tempos,
eu faço importação
dos gateway de pagamento.
Eu faço,
vem como importação.
Então, assim,
é importante saber
que o Maldica
tem esses três sistemas de input
e nos três sistemas de input
existe a auditoria.
Quem vai trabalhar
com GDPR,
de novo, né?
Quem vai ter que lidar
com o cliente
que tá se importando com isso,
é lei, né, gente?
Assim, mas como é que
você sabe como é que nós somos, né?
É lei, mas, né,
se ninguém viu,
não aconteceu nada.
Não é verdade mesmo?
Então, assim,
se o cara caiu na área
e o juiz não viu,
não foi pênalti.
Então, assim,
mas entenda que o Maldica
cuida disso, né?
Quem foi que alterou,
quando foi que alterou,
o Maldica salva
o valor anterior
e o valor novo, né?
Que isso aí é perfeito
pra auditoria.
Então, assim,
nesse input,
nesses três canais
de input do Maldica,
importação,
formulário e API,
é sempre preferível
passar por ali.
tá?
Pra poder importar.
Evitar o máximo
de injetar direto no banco,
porque nesse meu caso,
por exemplo,
se eu fosse direto no banco,
eu não ia saber
de onde estava vindo.
Eu ia ver que estava errado,
mas eu não tinha esse controle.
Como veio pela API,
eu tenho um controle.
Alguém tem alguma dúvida
em relação a essa questão
de input de dados do Maldica?
Que tem três canais aí
que você pode inserir, né?
Quem usa Hotmart
e vem pela API,
quem conecta
algum outro form
no WordPress,
geralmente vem pela API,
ou você usa
o próprio form do Maldica,
ou você importa
um arquivo.
Tudo certo aí, né?
Nessa parte aí.
Alguém teve alguma pergunta?
Aí, pessoal,
depois do input,
o Maldica faz também
aqui o processamento
desses dados.
Então, assim,
uma vez que o contato
está ali,
eu vou criar segmento,
eu vou criar campanha,
tem aqueles gatilhos
de ponto, né?
Assim que a pessoa
chegou na pontuação X,
executa tal coisa.
Ou então,
gatilhos de ações lá, né?
Assim,
se ela abrir um e-mail,
executa uma coisa.
Então, assim,
é importante entender
que o Maldica também
tem esses três pontos
para o processamento.
Uma campanha,
uma campanha
para trabalhar os dados,
um segmento
para filtrar os dados.
Esses gatilhos
são gatilhos globais.
A gente também vai ver
esses gatilhos aqui no curso.
Eles simplificam a campanha,
e simplificam bem
a nossa vida também.
Então, o Maldica,
ele é um sistema
que ele faz esse processo completo.
Você enfia o dado nele,
ele processa,
depois eu posso jogar
esse dado em algum outro lugar.
E o Maldica
tem basicamente também
três pontos
de saída de dados, né?
Isso aqui é legal, pessoal,
porque a gente pensa assim,
nossa, Luiz,
eu só consigo vender Maldica
para quem usa e-mail.
Não necessariamente.
Você pode vender o Maldica
também para quem usa SMS
ou algum outro canal
desse tipo,
canal de texto, né?
E também para quem usa o Webhook.
Um dos maiores clientes
que a gente teve na PowerTik,
ele nunca mandou um e-mail
pelo Maldica.
Ele só disparava o Webhook.
Então, se o Maldica
funcionava para ele,
ele fazia normal
a campanha dele,
mas na hora de fazer
lá o disparo do e-mail,
não era e-mail, não.
Ele era um ping
numa URL.
Naquela URL,
ele tinha todo um sistema
de comunicação lá.
Ele só queria mesmo
processar os dados,
escolher as pessoas
certas
para poder executar
aquela ação.
Então, assim,
quando vocês forem defender o Maldica,
montar um contrato
ou for visitar um cliente
e pensar nisso,
lembra-se disso, né?
Eu tenho API,
formulário,
importação
para inserir contatos,
campanha,
segmento e gatilho
para processar os dados,
e-mail,
SMS e Webhook
para poder sair.
Luiz,
meu cliente não usa e-mail.
Beleza,
a gente conversou ontem
que o Maldica
é um ótimo sistema de e-mail,
inclusive é o foco dele,
né?
Você usar o e-mail.
Mas o SMS e o Webhook
funciona perfeitamente também,
né?
Então,
não fiquem presos ao e-mail.
Apesar de ser mais interessante,
ele não é o único,
né,
no mundo do Maldica,
né?
Muita gente aí usa
o Maldica
para poder startar uma conversa.
A gente falou ontem
que o Maldica não é um bot,
então ele não vai processar a conversa,
ele não vai fazer isso,
mas pelo menos ele começa,
né?
Ele é bom para mandar uma notificação
e você registrar ali
que ela foi enviada
para o contato.
É interessante nesse sentido,
né?
Então, assim,
lembre-se que o Maldica
tem esses três canais
de saída, né?
E o Webhook
é o mais flexível de todos.
Aqui a Rose perguntou
o que é o Webhook.
Como eu posso dizer isso?
O Webhook é assim,
imagina que eu posso
mandar um e-mail para a Rose.
Então, eu vou lá
mando um e-mail para a Rose.
Eu posso mandar um WhatsApp
para a Rose.
Então, eu mando...
O Webhook é assim,
é quando o Maldica
ele manda uma informação
para um outro sistema.
Então, imagina que eu vou...
É como se fosse uma API.
Eu vou pegar uma informação
do Maldica
e eu vou encaminhar lá
para o outro sistema,
para o HubSpot.
O HubSpot vai receber
essa informação,
vai processar
e vai salvar
no...
lá no banco de dados dele.
Então, o Webhook, Rose,
ele é uma...
A gente vai ver muito
o Webhook
no modo de N2N.
É quando um sistema
se comunica com o outro.
Entendeu?
Eu não estou me comunicando
nem com você,
eu estou me comunicando
com algum outro sistema.
Então, assim,
eu posso mandar um e-mail
para você,
para você poder receber aí
e eu posso encaminhar
um Webhook
para algum outro sistema
para avisar
que eu te mandei esse e-mail,
por exemplo.
Entendeu?
Então, assim,
é um sistema
que você usa
para que um sistema
se comunique com o outro.
assim, em tempo real.
Aconteceu agora,
o outro já recebe
e já processa também.
Então, assim,
o Mount,
como eu disse,
o Mount pode ser usado
desse modo, né?
O N2N é um clássico
disso daí.
Você insere dados nele
por Webhook
e também depois
faz esses Webhooks aí.
Então,
lembrando que o Mount
também tem esses três módulos aí.
Então, você
imputa dado,
processa dado
e você sai
com os dados do Mount.
Então, Tiago,
não tem assim,
não tem um que seja
melhor que o outro.
Depende da aplicação,
entendeu?
Como eu falei para vocês,
eu vou supor no meu caso
que, por exemplo,
eu mando um e-mail
para um cliente.
Mas pelos Webhooks aqui,
eu consigo mandar
para o N2N
e fazer alguma coisa.
Então,
vou dar um exemplo
simples assim,
por exemplo.
A Rose
comprou o Maltic.
Então,
o meu sistema
da PowerTIC lá,
ele manda um Webhook
para o N2N
para falar,
olha,
a Rose
comprou o Maltic.
Esse meu N2N
vai preparar o Maltic
para ela.
Então,
assim,
é um sistema
falando com o outro.
O meu app lá
fala com o N2N.
No Maltic,
a mesma coisa.
Então,
por exemplo,
se a Rose baixou
um ativo,
eu posso mandar
um Webhook
lá para o meu CRM
para ele poder falar assim,
olha,
cria um negócio
para a Rose,
uma oportunidade
de venda para a Rose
só porque ela baixou
aquele ativo ali,
por exemplo.
Ou ela preencheu
um formulário.
Então,
é uma maneira
que eu tenho
de um sistema
que eu comunico com o outro.
não estou me comunicando
com as pessoas.
Eu estou conversando
entre esses temas,
entendeu?
Não é triste oficial.
É triste oficial
já é um processamento
de dados diferentes.
Deixa eu avançar aqui,
então.
Então, pessoal,
aqui a gente entendeu
como é que o Maltic
funciona, né?
Então,
isso aqui é um overview
agora para o que vem agora,
que são os três modos
que eu posso rodar o Maltic.
Com esses três modos,
pessoal,
ao longo do tempo,
a gente viu que assim,
o Maltic tem uns probleminhas dele?
Tem.
Todo o sistema tem.
O Netoen tem,
o Maltic tem,
o WordPress tem,
o Elementor tem,
todos têm.
Isso aí,
não tem como escapar disso.
A gente conversou ontem,
essa que é a beleza do negócio.
Ele tem problema
e tem quem arrume.
Então, beleza.
O problema é o dia
que tiver um problema
e ninguém quiser arrumar ele.
E assim,
muitos problemas do Maltic,
muitos mesmo,
giram em torno
do modo como ele foi instalado.
Essa aí é a minha,
assim,
se eu for fazer um top 10,
assim,
está no meu top 10
de consultorias.
Como que eu vou resolver
o problema do cara?
Às vezes,
não é problema no Maltic,
é o modo como ele foi feito,
como é que ele foi configurado.
É igual casa,
igual carro.
Você pode,
tem maneiras de você trocar
a peça do carro.
Tem maneira que fica boa,
tem maneira que fica ruim.
Tem todo um processo ali.
Com o Maltic,
com o software,
é a mesma coisa, né?
Então, sim,
existem três modos
de fazer o deploy do Maltic.
Eu tenho um modo tradicional
que eu vou,
que eu acho que todo mundo
que usa,
que é um servidorzinho lá
que roda tudo.
Você vai no digital,
oxa,
pega uma máquina.
Tem um otimizado
que eu separo um pouquinho melhor
e tem um escalável
que eu consigo quebrar
o Maltic em serviços.
Então, sim,
dependendo da aplicação
do Maltic,
e nem tem muito a ver
com o tamanho.
É lógico que o tamanho
do Maltic,
o tamanho que eu digo assim,
o número de contatos,
ele tem, assim,
um peso ali na hora
da gente poder
decidir o melhor
modo de rodar.
Mas depende muito
de como o Maltic
será usado.
Eu tenho Maltic
aqui na PowerTip
que tem pouco contato,
10 mil contatos.
Mas o tráfego
nesse site é enorme.
Então, assim,
não é nem questão
de, ah,
é um Maltic grande.
Não é um Maltic grande,
mas é um Maltic
sobrecarregado,
entendeu?
assim,
em questões
de requisições.
Então,
é bom a gente entender
que eu tenho
esses inputs de dado,
eu tenho o processamento
e o output,
porque eu vou poder
escalar o meu servidor,
eu vou poder rodar
o Maltic
de maneiras
para atender
essa demanda aí.
Então,
eu vou começar
aqui pelo tradicional,
que é o que todo mundo
usa hoje aí.
Todo mundo tem
uma maquinazinha
no Digital Rocha,
o Linode,
na Vultor,
na Marhost,
tudo que é lugar
aí tem uma VPSzinha.
Todo mundo aqui roda,
pessoal,
o Maltic em VPS,
ninguém usa compartilhado
aqui ou também usa.
Em compartilhado
eu nem coloquei aqui
porque já não entra.
Esse modo
é um modo normal,
eu chamo de tradicional.
grande parte
dos sistemas
do WordPress,
RodaSIM,
o Maltic,
o R2N,
o MetaBase,
o RodaSIM,
enfim,
não é errado,
tá, gente?
É um modo
de funcionar.
Esse modo
que o Maltic funciona,
esse modo
de você usar
uma VPS,
a gente faz
esse escalonamento
vertical,
sempre que eu preciso
pôr mais coisas,
mais gente,
eu vou fazer
um upgrade na máquina,
ele tem um limite.
O limite
qual que é?
O limite da máquina
e o limite
do software
que a gente vai ver
aqui.
Então,
o que acontece?
Quando eu tenho
uma máquina
só rodando,
que é o caso
da maioria
de vocês aqui,
eu estou dividindo
nessa máquina
basicamente
três sistemas,
três operações.
A Chrome,
então,
eu estou rodando
o Chrome
nessa máquina,
eu estou recebendo
requisições
HTTP
nessa máquina,
o tracking do site,
a abertura de e-mail,
etc.
e eu também
estou rodando
o banco de dados
dela,
o banco de dados
que já é um negócio
pesado já,
eu estou rodando
ali o MySQL
nessa máquina.
Então,
eu tenho uma máquina
e assim,
como que eu vou
escalar essa máquina,
como é que eu vou
aumentar o poder
dela?
Eu vou lá
no meu painel
do meu proprietor
de serviço
e falo assim,
olha,
estou com dois gigas,
me dá quatro agora.
Chega um dia
que você fala,
putz,
estou com quatro,
agora eu preciso
de oito,
aumenta a memória,
aumenta a CPU,
todo mundo que acha
que já viu falar
disso daí,
certo?
Todo mundo que já
trombou nessa questão
de que um dia
vai ter que fazer
um upgrade.
O problema
desse modo,
pessoal,
é que chega uma hora
que nem fazendo
upgrade resolve,
porque o upgrade
vai resolver
o limite da máquina,
mas o software
também tem limite.
O MySQL,
por exemplo,
ele tem um limite
que ele consegue
ler e gravar
informações no seu disco.
Então,
independente
de um upgrade
ou não,
por mais que ele tenha
a máquina,
tenha um disco
bem grande,
tenha dez CPUs
na máquina,
ele está no limite dele.
Então,
você pode pôr
vinte CPUs
que não vai resolver
o problema.
Ele chegou no limite dele,
tem que fazer
um outro tipo
de MySQL,
tem que fazer
uma réplica de escrita,
uma réplica de leitura,
enfim,
vai ter maneiras
de rodar ele.
A Chrome,
a mesma coisa.
Na próxima aula,
a gente vai ver
como é que eu rodo
ali as Chrons.
Tem Maltic
que você pode
falar assim,
eu tenho uma máquina
e eu rodo nessa máquina,
eu mando e-mail
por essa máquina,
eu rodo o segmento
nessa máquina,
eu rodo campanha
nessa máquina,
eu recebo o tracking,
eu faço o admin
e eu uso o banco
de dados nessa máquina.
Chega uma hora
que quando começa
a rodar uma Chrome,
fica tudo lento.
E é aquele caso clássico,
nossa,
Luiz,
tem hora
que o meu Maltic
fica muito lento.
Essa hora aí
é alguma Chrome
que está rodando.
Tem algum Chrome
rodando ali,
ela vai rodar ali
por 5,
10,
15 minutos
e ela vai parar.
E aí você percebe
que volta ao normal.
E como a Chrome
é cíclica,
então ela vai fazer
isso aí de 15 em 15 minutos,
por exemplo,
a percepção que dá
é que o Maltic
está muito lento,
está ruim,
mas não é,
é que você
sobrecarregou
algum item da máquina.
Então pessoal,
esse modo tradicional
aqui,
ele é recomendado
para quem tem
uma base pequena,
para quem está
começando a usar o Maltic
ou para quem realmente
não vai fazer
um uso muito avançado,
não vai fazer
um uso assim
em larga escala
da ferramenta.
Quem fala assim,
olha Luiz,
eu tenho um Maltic
aqui que tem
20 mil contatos,
50 mil contatos,
esse aqui roda normal,
roda tranquilo,
você vai fazer um upgrade,
vai pular 8 GB
de memória da máquina,
4 GB do CPU nela
e ela roda,
entendeu?
Só que assim,
e quando chega
100 mil,
200 mil,
500 mil,
1 milhão,
esse já não resolve.
Então,
o Maltic é o mesmo,
tá gente?
É só a maneira
de instalar ele,
de configurar ele.
Então é importante
saber disso,
porque eu vejo
muita gente achando
que o Maltic
tem um limite.
Por quê?
Porque roda o Maltic
de uma maneira
que é limitada.
Então você roda o Maltic
com pouca CPU,
vários processos
rodando em pouca CPU,
vários processos
usando a mesma memória
e você dá uma percepção
que é um negócio
engasgado,
é um negócio
que não roda legal
e não é.
O Maltic,
ele não foi desenhado
para ser escalável
no originalmente,
mas como ele foi bem feito,
é possível
que você escale ele.
Inclusive assim,
para o Maltic,
tanto é que
eles nem mexem nisso
porque ficou legalzinho mesmo,
mas sabe aquela coisa
que dá tudo certo?
Deu tudo certo.
Eles montaram o negócio
numa ideia
e acertaram outra ideia.
Então assim,
foi um belo tiro
do Maltic
nesse sentido.
Então pessoal,
esse modo
que a gente usa
de Maltic hoje
atende bem,
não é errado,
porém tem limite.
Quem pegar um cliente aí,
quem for trabalhar
com Maltic
e falar assim,
nossa Luiz,
eu estou achando
que esse Maltic é grande,
um Maltic de e-commerce,
um Maltic de uma agência,
um site de muito acesso,
nesse modo aqui,
com certeza
vai dar algum problema.
Por quê?
Porque está errado?
Não,
porque ele foi,
esse modo aqui
é para funcionar
de outra forma,
um Maltic um pouco
mais sossegado,
né?
Então assim,
é bom vocês entenderem isso,
tá gente?
Não é errado,
porém tem um limite,
tá?
Além desse modelo,
a gente tem hoje
um modo otimizado,
vamos dizer assim.
muitos provedores hoje aí,
o DigitalOcean,
o Linode,
a Vultor também eu acho que tem,
eles têm assim,
eles dividem um pouco
o processamento.
Como eles sabem
que geralmente as pessoas
vão rodar um banco de dados ali,
eles criam um servicinho
lá de banco de dados.
O DigitalOcean tem um fantástico
onde você cria uma VPS normal
para o seu Maltic
e você cria uma instância
de um banco de dados,
não é uma VPS,
mas assim,
é um banco de dados gerenciado.
O legal de um banco de dados
gerenciado
é que você desafoga
a sua VPS,
então aquela VPS sua
não está rodando
o banco de dados ali,
está rodando só
as mesmas coisas do Maltic.
E o banco de dados
está numa estrutura
que o próprio DigitalOcean
gerencia.
Então, também tira
nossa responsabilidade
de gerenciar aquilo.
Ele faz o backup,
ele tem lá
os robozinhos
que ajustam os índices,
otimizam as tabelas
para você.
Então, assim,
esse modo otimizado
ele ainda não é
o modo
totalmente escalável,
apesar de já existir
uma escala aqui,
mas assim,
ele é um pouco mais caro também,
porque teoricamente
você vai ter que pagar
duas máquinas ali,
você vai pagar
uma máquina
para rodar o Maltic,
uma máquina para rodar o banco
e você pode até
pagar mais uma máquina
e falar assim,
Luiz,
eu vou melhorar mais ainda,
eu vou pegar
um banco gerenciado
do DigitalOcean,
um RDS da Amazon,
um banco gerenciado
do Linode,
esses bancos gerenciados
lá do Azure,
esses caras aí.
Eu também vou criar
duas máquinas aqui,
uma vai rodar
só Chrome,
então, assim,
aquele peso dela
vai ficar
só naquela máquina ali
e eu vou pegar
uma outra máquina
só para receber
o tracking
e para poder
acessar o admin.
Às vezes, pessoal,
só de fazer
essa divisão,
você desafoga
tanto
o seu Maltic
que ele dá
a percepção
até que está mais rápido.
Na verdade,
não é que ele está
mais rápido,
ele está menos estressado,
ele continua
com a mesma carga,
mas você dividiu
melhor as coisas.
Então, assim,
quando você faz
esse modo otimizado,
você ainda consegue
reduzir custo,
ele ainda não é
o modo escalável,
mas você ainda consegue
reduzir custo,
mas você percebe
uma melhora
enorme no Maltic.
Esse aqui, pessoal,
a gente já teve sucesso
rodando,
até marquei aqui
no meu exemplo aqui,
até uns 200 mil contatos.
Lembrando,
é um Maltic
de 200 mil contatos,
mas no modo econômico,
vamos dizer assim.
Então, assim,
isso, o Tiago falou,
é um Maltic
de grandes volumes.
Basicamente isso, Tiago.
Só que assim,
é um Maltic
de grandes volumes,
mas ainda está
no modo econômico.
Então, assim,
eu ainda vou ter que
economizar alguma coisa ali.
Eu não vou poder extrapolar,
porque eu ainda vou ter limite.
Por quê?
Porque a minha VPS
ainda tem um limite.
De novo, né?
Chega uma hora
que por mais que você
faça o upgrade,
chegou no limite
até do software.
Como que é esse limite
de software,
por exemplo, pessoal?
Imagina aqui o HTTP.
Eu coloquei aqui, né?
O HTTP.
Você tem um servidor web.
Esse servidor web,
ele aguenta
X requisições
por segundo,
por exemplo,
paralelas.
Então, chega uma hora
que por mais que ele tenha
muita máquina,
ele chegou no limite dele
do que ele consegue
processar ao mesmo tempo.
E isso é independente
da máquina.
Então, por mais que você
ponha 20 GB de memória,
10 CPU,
você alcançou
o limite do software.
Então, ele não vai
usar aquilo, né?
Ele vai...
Se você rodar
um comandinho top,
pegar top,
você vai ver
que está fazendo
muito pouco uso
da CPU.
Por quê?
Porque chegou no limite
do software.
Você tem uma máquina
muito grande,
mas o software
não consegue usar aquilo.
Nesse modo aqui,
nesse modo otimizado.
Eu não estou otim...
Aqui eu estou dando
máquina,
mas eu não estou
otimizando o software.
Então, assim,
é importante entender
que eu posso rodar
um mouse dessa maneira.
Luiz, eu tenho um mouse
que é grande aqui,
de 200 mil contatos,
ou então um mouse
de 100 mil contatos,
que vai ter um e-commerce,
que vai ter muito tráfego.
Entenda,
entenda, né?
Que é perfeitamente possível
rodar o mouse
dessa maneira aqui.
Você vai,
com certeza,
ter um ganho
de performance
grande aí,
de rodar desse modo.
E esse modo aqui,
você consegue ainda
trafegar no caso
de você ter um mouse
que é ainda de baixo custo.
Vai, é claro,
ser mais caro
do que o seu mouse
tradicional,
mas não vai ser
o caso do mouse
que escalonava,
que é o próximo
que a gente vai ver aqui.
Pessoal,
alguém tem alguma
pergunta aqui?
O Thiago perguntou
do modo otimizado
seria um mouse
com grandes volumes.
Isso mesmo, Thiago.
Para um mouse
mais básico,
é o modo,
é um modo tradicional
mesmo,
uma máquina só,
não tem por que usar aqui.
Você vai utilizar
esse modo aqui
quando você já chegou
no limite
do modo tradicional.
Você já fez o upgrade,
você está com uma máquina
com 8 CPU
e 16 GB de memória.
Você fala,
Luiz,
eu já fiz o upgrade
demais dessa máquina
e o mouse
continua lento.
É um sinal grande
que você chegou
no limite dele.
Aí, o que a gente faz?
A gente faz esse modo aqui,
então vamos dividir então.
Vamos pôr o banco
para cá,
vamos pôr a cron aqui,
vamos pôr o restante
para lá.
Vamos ver o que vai...
Melhorou?
Melhorou.
Então,
ou então não melhorou.
Aí eu tenho que ir
para o terceiro modo
que é o modo
que ele se auto-escala.
Então, assim,
o modo otimizado
ele é uma segunda versão
do tradicional.
É assim,
o tradicional resolve
a maioria dos casos.
A maioria dos casos
de vocês
roda perfeitamente
no modo tradicional.
Se Deus quiser
e crescer,
Luiz,
estou tendo limite
para caramba
que nós está lotando.
O próximo passo
é ir para o otimizado.
Chega uma hora
que esse cara
também não vai resolver.
Por mais que você tenha
três máquinas separadas,
você está aliviando
a máquina,
mas você vai bater
no teto do software.
Aí a gente vai
para o outro,
o terceiro modo aqui.
Então,
o de cinco dólares
não dá, Thiago,
porque assim,
o de cinco dólares,
você vai ter um giga
de memória.
Então, um giga de memória,
o celular hoje
tem cinco, seis.
Já não dá
para rodar muito.
Entendeu?
Então, assim,
é o de dez ali
no mínimo.
A gente recomenda
no mínimo o de dez.
O de dez
roda legal.
Até a hora que você
vê que está muito lento,
está muito,
você vai fazendo
nesses upgrades.
Mas esse modelo
a gente chama
de modo tradicional.
Então, pessoal,
aqui, por exemplo,
eu vou ter uma máquina,
uma VPS no DigitalOcean,
onde eu vou rodar
as minhas crons.
Ela só vai fazer isso,
ela só vai rodar cron.
Eu vou ter uma outra máquina
que vai rodar
o front-end
do mal.
Eu vou receber ali
a API,
eu vou receber
os trackings.
Então, é como
se eu tivesse
literalmente
duas máquinas,
cada uma
com o seu peso.
Ah, Luiz,
o problema,
o modo tradicional,
o problema dele
é que a sua cron
pode atrapalhar
esse front-end aqui.
Como assim, né?
Ela pode usar
tanto recurso
da máquina
que ela deixa lento
a sua API,
deixa lento
o seu front-end.
Você vai logar no malte,
demora para logar.
Você manda abrir uma tela,
demora para abrir.
Por quê?
Porque está sobrecarregado.
Talvez a cron
esteja sobrecarregando
a sua máquina.
Ou o próprio
banco de dados
esteja processando
os dados internamente
dele e também
esteja sobrecarregando.
Então,
o fato de você
separar as máquinas,
você vai estar
diminuindo essa carga aí.
Cada um
com o seu problema,
vamos dizer assim.
Ah, Luiz,
o meu HTP
é muito sobrecarregado.
Com certeza,
o fato do seu HTP
sobrecarregado
pode atrapalhar
a cron
ou pior,
pode atrapalhar
o próprio HTP.
Porque como o HTP
roda no front-end,
o que acontece, pessoal?
Isso aí é um caso
clássico que eu tenho aqui.
A máquina
sobrecarregada
e o pessoal fala assim,
ó,
qual que é o diagnóstico?
Olha os novos consultores aí.
Luiz,
eu estava com uma boa
taxa de abertura
e diminuiu
a minha taxa de abertura.
A mesma lista,
o mesmo provedor
diminuiu.
Eu falo assim,
beleza,
mas aumentou o quê?
Ah, eu estou rodando
mais campanha,
eu estou rodando
mais coisas no Maltic.
Sabe o que acontece,
pessoal?
O Maltic
não é capaz
de processar
a abertura do e-mail.
Então,
as pessoas estão abrindo,
mas por a máquina
sobrecarregada,
ele faz a requisição
para registrar a abertura
e não registra.
Então, assim,
chega a dar
esse tipo de problema.
É muito comum
dar esse tipo de problema.
A gente fala assim,
se eu fosse listar
os top 10 problemas
de esses cases
de itens,
um seria esse.
Olha,
o seu Maltic
não está sendo capaz
de registrar
as coisas
que estão acontecendo.
Por quê?
Porque o back-end,
a Chrome,
ela tende
a consumir
mais recursos
que o front-end.
Só que ela pode
consumir tanto recurso
que sobra espaço
para o front-end.
Aí, na hora
que o front-end
fala assim,
tem uma requisiçãozinha
nova na API
que ele dá erro.
Quem usa muito
o N2N
e vai manipulando
mais a API,
começa a perceber isso.
Ele fala,
nossa, Luiz,
tem hora que eu vou
salvar o contato
e ele não salva.
Eu falo assim,
se você tenta ver
o horário,
olha na sua Chrome
e vê se tem Chrome
rodando naquela hora.
Pode ser que uma simples
Chrome de segmento
sobrecarregou a sua máquina
naquela hora
que você foi salvar o contato
e ele não salvou.
Ele não tinha CPU,
não tinha memória
e ele simplesmente
deixa para lá.
Então, assim,
acontece muito isso.
acontece tanto
na questão
do limite de máquina,
só que se for
um volume muito grande,
por mais que você
tenha máquina,
você ainda vai
bater no limite
do software.
Então, assim,
é bom quem for
trabalhar com consultoria
entender isso daí.
Eu tenho que
observar o cenário,
ver o que o meu cliente
está trazendo
para entender
qual dos três
modos eu vou
oferecer para ele.
Porque senão, pessoal,
vai tudo para o saco.
Não vai funcionar,
não vai funcionar mesmo.
Então,
o problema acontece,
esse problema de abertura,
por exemplo,
acontece tanto
o módulo grande
quanto o módulo pequeno.
Uma máquina de 5 dólares,
com certeza
vai acontecer isso daí.
Às vezes,
uma máquina de 10 dólares
que o cara está falando
assim,
nossa, Luiz,
eu estou com 20 mil contatos.
Você fala assim,
olha,
o que eu falei para vocês,
no comecinho da aula,
olha,
está funcionando,
mas será que está funcionando mesmo?
Eu tenho dois módulos
para olhar ali,
eu tenho o back-end
e o front-end.
Pode ser que um
esteja consumindo.
Vai no DigitalOcean,
olha o gráfico da CPU,
todo provedor que vocês usam
tem lá um gráfico,
não tem?
De CPU?
Se estiver ali na base
do 90,
acima de 90,
vai dar problema,
assim,
é hora de fazer um upgrade.
Se está abaixo daquilo,
beleza.
Então, assim,
quando chega a 90,
pessoal,
você começa a perder
a informação,
literalmente.
É um e-mail aberto
que não foi registrado,
é um contato
vindo pela API
que não vai ser salvo.
Então,
é muito importante
ter essa noção,
de sempre olhar lá
no seu provedor
como é que está
o consumo de CPU ali,
consumo de disco,
porque o banco também
pode sobrecarregar o disco
e se estiver acima de 90,
é a hora de fazer um upgrade,
não tem muito o que fazer ali.
O Carlos perguntou,
só um exemplo.
Eu tenho um site WordPress
e a hospedagem dele
um servidor,
Lightspeed,
certo?
Se você quiser usar
o Maltic,
eu devo adquirir
uma VPS
para cada um.
Isso,
isso mesmo,
Carlos,
o Maltic também
roda com Lightspeed,
normal,
a gente tem alguns
provedores aqui
que é um parceiro nosso
que roda com Lightspeed também,
mas é o ideal,
porque se um dos três
sobrecarregar,
estão os três
na mesma máquina,
os três caem.
Então,
aquela questão,
assim,
eu sou um cara novo ainda,
tenho 36 anos,
mas a minha avó
falar para mim assim,
Luiz,
nunca ponha todos os ovos
no mesmo cesto.
Alguém já ouviu isso daí?
Então,
eu queria dizer o quê?
Porque se você perder um,
você perde tudo.
Se você travar um,
cai tudo.
Eu prefiro ter
três maquinazinhas
independentes
que,
ah, Luiz,
travou meu N2N,
ele sobrecarregou a máquina,
menos mal.
parou uma parte do processo,
o resto está funcionando.
Agora,
quando você põe tudo
numa máquina só,
se um travar ali,
por exemplo,
o Malt com o WordPress,
hoje em dia,
os sites são sensíveis
a tempo de carregamento.
Você tem uma cron
do Malt rodando ali,
você tem uma coisa
que não vai ser rápido.
E aí acontece,
às vezes assim,
ah, Luiz,
é cron do Malt
que está processando informação
e o meu WordPress
fica lento,
atrapalha lá
o desempenho do seu site.
Demora muito
para carregar uma página.
Então, sim,
tem várias,
são sistemas muito diferentes,
né?
Por isso que é bom
cada um ter a sua máquina.
É,
o Tiago falou,
nunca põe todos os ovos
mesmo seios,
né?
Sabedoria de vida,
Tiago,
no Malt
que é a mesma coisa,
assim, né?
E aí, pessoal,
tem aqui,
para finalizar nessa aula,
tem o terceiro modo
de rodar o Malt
que é o modo escalável.
Esse aqui é o modo
como grande parte
dos sistemas
que vocês conhecem
hoje funcionam,
com o Malt
que é possível
rodar dessa maneira
e ele é um sistema
escalável,
ou seja,
ele vai crescer
e diminuir
com base na demanda.
Qual que é o maior
problema aí?
Eu não sei quanto vai custar.
Ele vai usar
o que ele precisar usar.
Entenderam
como é que funciona?
Não.
Quando eu tenho
uma VPS no DigitalOcean,
eu pago fixo
10 dólares por mês,
20 dólares por mês.
Se ela cair,
beleza,
mas vai me custar
20 dólares por mês.
Nesse modo aqui,
não.
Nesse modo escalável.
Então imagina que vocês pegaram
um cliente aí,
pegaram uma consultoria,
apareceu algum...
O cara fala assim,
olha,
eu tenho um dia da semana
que vai ter um pico enorme
de tráfego,
que é o dia que eu faço
uma live, por exemplo.
Vou mandar um montão
de e-mail,
uma galera abrindo e-mail
clicando em link,
visitando meu site,
mas o resto da semana
é parado.
Eu não movimento muito,
eu só movimento
um dia da semana.
Esse modo escalável
é o ideal
para esse caso também.
Por quê?
Porque a cobrança
de vocês
vai ser em cima
dos recursos
que vocês usarem.
Então imagina só,
eu estou aqui,
a Rose está lá
que eu saio
para o blog dela
recebendo visita.
O Mal está com 10%
de uso de CPU.
Aí a Rose
eu vou lá
e disparo o e-mail.
Começou vingente.
Aí a Rose
programou um anúncio
também.
Então eu tenho gente
vindo do e-mail,
eu tenho gente
vindo do anúncio.
Vai aumentando
o uso de CPU.
Nesse modo aqui,
a hora que bater
lá em 80%,
por exemplo,
o que os sistemas fazem?
No caso aqui,
você pode usar
o AWS,
o Azure,
esse tipo de vida,
esse tipo de sistema.
Ele vai criar
uma outra máquina
igual
e vai começar
a dividir o processamento.
Então eu falo assim,
ah é,
está 80 aqui,
eu vou criar
automaticamente
mais uma,
vai cair,
vai ficar
as duas com 40.
A hora que for aumentando,
ele cria uma terceira.
Então na hora
que a Rose
estiver lá
pertinho
da live dela,
vai estar um montão
de gente no site dela
está com 5 máquinas
rodando.
E aí acabou
a live dela,
o sistema verifica,
opa,
essa máquina
está com 20%
de CPU,
ele apaga ela.
Essa outra
com 20% também,
no fim das contas
fica uma máquina só.
Então assim,
como é que a Rose
vai apagar isso?
Ela vai apagar
por hora
ou minuto,
dependendo
de como é que
o sistema cobra,
esses minutos
que ela usou
a máquina grande.
Então vai enviar
uma fatura para ela
básica,
olha,
você usou aqui
ao longo do mês
X
e mais os picos.
A vantagem,
gente,
é que o Maltic
não cai daí,
o seu WordPress,
o seu site
não cai.
Então assim,
ele precisou
de muito processamento,
ele vai dar
e ele vai te cobrar
depois,
vai vir na sua fatura
depois.
Olha,
Rose,
ao longo do mês
aqui,
teve esses dias
aqui que eu te dei
16 GB de memória
e 5 CPU
por duas horas.
eu cobrei aqui
o seu R$2,
por exemplo.
O resto do mês
você usou menos,
entendeu?
Então se no caso
aqui,
nesse exemplo aqui,
eu falei do Fargate,
que é um serviço
lá do Amazon.
O Fargate,
ele cobra
por segundo
de uso.
Então assim,
imagina que
por alguns segundos
ali,
você precisou
de mais CPU.
Então assim,
por que mais CPU
e mais máquina?
O legal aqui,
pessoal,
é porque assim,
lembra que eu falei
para vocês que eu tenho
um limite da máquina?
E eu também tenho
um limite do software.
O que ele faz?
Ele cria outra máquina.
Então agora eu tenho
duas instâncias
do software.
Se esse cara aqui
aguenta 25,
a hora que eu tiver duas,
eu aguento 50.
A hora que eu tiver 4,
eu aguento 100.
Então se eu tiver
100 pessoas
acessando agora,
eu vou ter 4 instâncias
para ser capaz
de aguentar
essa 100.
A hora que eu tiver
só 20 de novo,
ele vem diminuindo
e fica só com uma.
Então assim,
essa questão
de você ser escalável
é nesse sentido.
O Maltic
funciona perfeitamente
desse modo.
É muito bom
usar o Maltic assim.
Maltic grande
geralmente é assim.
Na hora que você não usa,
você paga pouco
e você vai pagar
o que você usar.
É uma cobrança
mais justa,
porém,
é um coringa.
se você usar
o Maltic carregado
o mês inteiro,
vai vir caro.
Mas você fala assim,
nossa Luiz,
eu tenho aqui um caso
que é o seguinte,
eu tenho assim,
às 6 da tarde,
eu preciso mesmo
que eu tenha
3 máquinas rodando.
O resto,
a noite,
a madrugada,
o período da noite,
o período da manhã,
eu tenho muito pouco acesso.
Esse aqui é o melhor formato,
gente,
para você poder fazer
essa escalabilidade.
Então ele vai automaticamente
duplicando para você
para atender
cada demanda
e automaticamente
ele tira
essas máquinas duplicadas
para poder depois
voltar a ser uma só.
Então sim,
nesse modo aqui,
pessoal,
é onde o Maltic funciona melhor.
Lógico que o Maltic
pequeno não precisa,
ele nunca vai aumentar
as instâncias,
né?
Mas caso vocês pegam o Maltic
e falam assim,
nossa Luiz,
eu vou ter Chrome aqui para rodar,
por exemplo,
tem gente que manda
broadcast
uma vez por semana.
Uma vez por semana
você pode configurar
para ele instanciar a máquina,
ou seja,
você vai criar a máquina,
vai disparar o seu e-mail
e vai apagar a máquina.
Você vai pagar
ao longo do mês
só essas horas
que ficou rodando a Chrome,
assim,
que disparou o e-mail
e depois não cobra mais.
Em vez de vir lá
uma cobrança cheia mensal,
vai vir só os minutos
ou horas
que executou
aquela Chrome ali.
Então, assim,
você consegue fazer
essa distinção,
esse caso aqui, né?
Então, assim,
é muito bom
você ter a opção
o Maltic
que ele foi desenhado,
não foi originalmente
desenhado para trabalhar assim,
mas é perfeitamente possível
trabalhar com o Maltic
desse jeito.
E assim,
esse aqui é o melhor cenário
para um Maltic grande,
porque você pode pegar
ontem o maior gargalo dele,
ah Luiz,
o meu maior gargalo
é a Chrome,
então, assim,
a hora que eu vou disparar o e-mail,
eu tenho um cliente aqui, pessoal,
que é sensível a tempo.
Então, assim,
se o Maltic está lento,
não tem problema.
Mas quando ele vai disparar o e-mail,
ele quer que o e-mail
saia em 15 minutos.
Então, assim,
muita fintech, assim,
subiu uma ação da bolsa,
o cara vai fazer uma live
daqui a meia hora.
Ele quer que daqui a meia hora
200 mil pessoas
recebam esse e-mail.
Então, o que eu vou fazer?
Eu vou escalar ali a Chrome.
Eu vou criar várias instâncias
de disparo de e-mail,
vou fatiar a minha base
e vai rodar tudinho
ao mesmo tempo, né?
Então, assim,
é perfeitamente possível
configurar o Maltic
para trabalhar assim.
E aí,
eu falei, né?
Isso aí é ponto do Maltic.
Porque na hora que você
vai defender lá o Maltic,
onde você vai pôr lá
na sua proposta,
o cara chega e fala
para você assim,
eu falo,
Luiz,
eu tenho a base
de 500 mil contatos.
e eu preciso
que esse e-mail
saia em uma hora.
É isso aqui.
A única maneira
que tem de fazer isso
é desse modo aqui.
Eu vou falar,
beleza, Carol,
vai ser o seguinte.
Na hora que for
mandar o e-mail lá,
o sistema vai percebendo
que o sistema
está carregando,
ele vai cobrar
seu muito mais
do que ele cobra normalmente.
Mas vai funcionar, né?
Então, sim,
é importante, pessoal,
vocês entenderem.
Então, tem esses três modos, tá?
Eu tenho um modo tradicional
que todo mundo aí usa,
que é roda normal, tá?
E que vai atender vocês
por um bom tempo.
A hora que vocês verem
que está ficando ruim,
vamos para o modo otimizado
que eu vou separar
em máquinas diferentes, né?
Vai chegar uma hora
que vai chegar no limite
e aí que nesse cara aqui
não tem limite, né?
Aí ele vai atender
o quanto o bolso aguentar, né?
Literalmente, né?
Enquanto tiver ali grana
para poder pôr 30 máquinas
rodando o Maltic,
ele vai aguentar, né?
Então, assim,
por isso que eu falo para vocês, né?
O Maltic é um sistema
que ele atende
o pequeno e o grande, né?
É perfeitamente possível atender
com um custo abaixo ainda.
Vai ver lá
quanto que não é o Maltic
para 500,
um outro sistema
para 500,
alguns nem têm opção
para 500 mil contatos,
um milhão de contatos.
O cara vai gastar,
com certeza,
só de Maltic
com 5 pau,
6 pau por mês,
mas assim,
é um terço,
um quarto do que ele gastaria
em qualquer outro sistema
e às vezes
nem tem outro sistema, né?
Ele vai ter que usar isso aqui mesmo
e não tem o que fazer.
Mas assim,
é um sistema fantástico, né?
Na próxima aula agora
a gente vai ver isso daí,
como é que eu faço
para configurar isso aí
nas crons, tudo, né?
Eu vou passar pelas crons
com você,
vou mostrar os parâmetros
delas, tudo.
E assim,
é uma ferramenta fantástica, né?
Não sei se todos vocês
já tinham imaginado
esse modo de funcionamento
do Maltic,
mas é um conteúdo legal,
assim,
quando vocês forem
fazer um orçamento
e for visitar um cliente
ou tiver uma bucha enorme
da mão
de um cara grande
que trabalha
com tráfego grande,
assiste a aula de novo
e fale assim,
ah,
o Maltic consegue, né?
Aqui na partícula
a gente faz a consultoria,
porque é um assunto
super técnico isso aqui,
mas é importante vocês entenderem
que o Maltic funciona
para todo mundo, né?
E não funciona
do mesmo jeito, né?
Cada um vai ter o seu
o seu
modo de operar aí.
Pessoal,
alguém tem alguma pergunta?
Deixa eu ver aqui
as perguntas do chat,
deixa eu trazer para cá.
O blog está na Hostinger,
junto com
é bom pôr em outro servidor.
A Hostinger
é muito boa, viu, Rose?
Para hospedar o WordPress.
Eu tenho vários clientes
que hospedam lá na Hostinger
e lá usa Lightspeed, né?
Então, assim,
eles são muito bons
na questão do WordPress mesmo,
assim,
não tem nenhum
cupom de filiado deles, tá?
Mas é que, assim,
a gente tem que elogiar
serviços que é bom.
Mas pro Maltic,
até pode pôr na Hostinger mesmo,
mas não põe a junto,
assim,
pede para que eles
instalem a parte,
entendeu?
para justamente um
não atrapalhar o outro, né?
Hoje, o WordPress,
ele precisa
de ter máquina
só para ele aí, né?
Não, Luiz,
eu perguntei assim,
porque o meu blog
está lá,
mas o Maltic
na DigitalOcean.
Isso.
Então,
pode ficar desse jeito.
Pode ficar assim,
ótimo.
tirar da Hostinger
e pôr na DigitalOcean.
Não,
certinho,
certinho assim.
Até porque,
Rosi,
porque assim,
a Hostinger,
ela,
nem todos os servidores
dela estão no Brasil,
mas assim,
pro mundo do WordPress,
o setup dele é muito bom,
entendeu?
Se você colocasse o Maltic ali,
não ia ficar legal,
mas assim,
pro mundo do Maltic,
ele ficar lá no DigitalOcean,
tá bom pra ele,
entendeu?
Se você inverter,
isso não ia ficar bom.
Então,
se você colocasse o Maltic na Hostinger
e o blog no DigitalOcean,
você ia perceber que ia ter latência,
ia pular naquele GTMetrics,
aí você ia ver que tá demorando
pra carregar,
mas não é o caso,
tá certinho.
O setup seu é o ideal,
assim, sabe?
O provedor,
o WordPress,
um provedor pra WordPress
e o Maltic num lugar
onde pra rodar o Maltic.
Tá certinho.
Tiago perguntou aqui
da sequência.
Então, pessoal,
eu vou finalizar essa aula
e vocês usam o próximo link
pra gente poder começar
a outra aula, tá?
Pra podendo misturar
aqui a gravação,
tá bom?
Aí tem dez minutinhos,
eu já chamo vocês
no grupo de novo ali.
Cinco minutinhos
eu já chamo vocês
pra gente fazer
uma nova aula no Zoom.
Beleza?
Beleza.
Conto com vocês lá, pessoal.
Um abraço.
Um abraço.
