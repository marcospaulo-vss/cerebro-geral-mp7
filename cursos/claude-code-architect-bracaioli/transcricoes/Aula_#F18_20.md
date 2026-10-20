---
tipo: transcricao-aula
curso: Claude Code Architect
especialista: Bruno Bracaioli
modulo: "03. Imersão AgêncIA - Gravações"
tag: "#F18"
message_id: 20
duracao_minutos: 96.2
tamanho_mb: 979.17
atualizado: 2026-10-19
---

# #F18 10. 06 26 Imersão AgêncIA Parte 1 -008

- **Curso:** [[cursos/claude-code-architect-bracaioli/CURSO|Claude Code Architect (Bruno Bracaioli)]]
- **Módulo:** `03. Imersão AgêncIA - Gravações`
- **Duração:** `96.2 min` | **Tamanho do Arquivo Original:** `979.17 MB`
- **Cérebro de Referência:** [[cerebros_referencias/Bruno_Bracaioli/PERFIL_E_FRAMEWORKS|Dossiê Bruno Bracaioli]]
- **Voltar ao Índice:** [[cursos/claude-code-architect-bracaioli/00_INDICE_CLAUDE_CODE_ARCHITECT|Índice de Aulas]]

---

## ⏱️ Transcrição Detalhada com Carimbos de Tempo

[00:00 - 00:29] Model Context Protocol, Multi-Agents, Bruno Bracaioli, Anthropic, Model Context Protocol, Multi-Agents.js.
[00:30 - 00:40] O pessoal está entrando aí.
[00:42 - 00:49] Galera, enquanto isso, uma bugada aqui, acho que voltou, né?
[01:00 - 01:09] Galera, enfim, parece que algumas pessoas aí tentaram fazer alguma coisa e foram expulsas pela IA, tá?
[01:09 - 01:13] Então, só para ficar sabendo aí que não fui eu não.
[01:14 - 01:16] Ok, enfim, vamos lá, galera.
[01:16 - 01:25] Como enquanto a galera está entrando, vamos trocar uma ideia, queria entender sobre a respeito de vocês, começar a compartilhar a tela aqui.
[01:27 - 01:47] Queria saber o que vocês fazem, são programadores, são gestores de tráfego, são empresários, quero saber um pouco sobre vocês para eu também poder balizar o nível de didática e também nível técnico que eu vou empregar nessa...
[01:47 - 01:56] Eu vou começar do básico, obviamente, mas é interessante eu saber mais sobre vocês aí para eu criar um negócio bem personalizado.
[01:57 - 02:01] Então, podem aí respondendo, tá?
[02:01 - 02:02] Quiser colocar no chat.
[02:06 - 02:07] Bruno?
[02:07 - 02:08] Oi, pode falar.
[02:08 - 02:09] Me permite?
[02:09 - 02:10] Claro.
[02:11 - 02:16] Bruno, eu estou com visita em casa, entrei aqui rápido para eu me falar um pouco aqui e sair.
[02:16 - 02:18] Me dê 31 minuto, por favor.
[02:19 - 02:19] Manda bala.
[02:20 - 02:26] Bruno, eu sou consultor hoje de prefeituras, trabalho com prefeituras.
[02:27 - 02:31] Eu estou com situação bem complicada, cinco meses sem receber de seis prefeituras.
[02:31 - 02:38] Eu tenho mais dois meses aí para conseguir manter minha folha.
[02:38 - 02:50] Já tenho uns quatro meses que eu venho tentando, três meses que eu venho tentando criar, criei um produto digital sozinho, lá pelo cloud, joguei, já gastei mais de mil reais já e esse produto não vai.
[02:51 - 02:54] Todo dia dá erro, configuração, erro, configuração, erro.
[02:54 - 02:57] Todo dia, mestre, todo dia, espera sete dias, configura de novo.
[02:58 - 02:59] Eu te encontrei.
[03:00 - 03:01] Acho que agora é a solução.
[03:01 - 03:04] E veio, vi se eu roubou lá outra funcionando, beleza.
[03:05 - 03:08] E assim, as configurações, se você é o CMCP do Meta, bem legal.
[03:09 - 03:13] E assim, a minha dúvida para mim, vou já conversar e se me responde, hoje eu vou sair daqui a pouco.
[03:15 - 03:17] Eu preciso de uma estrutura, sabe?
[03:17 - 03:24] Eu já trabalhei com marketing digital lá no passado, em 2019, a gente tinha loja física e a gente pagava blogueira.
[03:24 - 03:27] Eu fiz um curso para marketing digital na época, demitir os blogueiros e funcionou.
[03:27 - 03:31] Até eu ganhei mais um cliente de uma loja do lado e comecei a fazer tráfego pago para ele.
[03:32 - 03:32] Funcionava.
[03:33 - 03:38] E assim, eu quero migrar, esquecer prefeitura e migrar para o digital.
[03:39 - 03:40] Eu criei no cloud, eu criei.
[03:40 - 03:44] Eu trabalho 12 horas no cloud por dia, tem dia, quando eu não viajo.
[03:45 - 03:48] Eu aprendi, automatizei 90% dos meus processos.
[03:48 - 03:51] Coisa que demorava duas semanas, hoje demora três minutos para fazer, sabe?
[03:52 - 03:52] Relatório.
[03:52 - 03:53] Sistema de sei tudo, enfim.
[03:54 - 03:58] E eu quero viver de tráfego, quero viver de internet, eu quero viver...
[03:58 - 04:02] Eu vejo moleque de 16 anos, 18 anos vivendo disso, sabe?
[04:02 - 04:04] E eu tenho muito produto, muita coisa.
[04:04 - 04:09] Talvez o que eu não souber, o cloud vai me ajudar a validar ou encontrar um produto que seja vendado.
[04:10 - 04:11] E esse curso, eu acho que é para mim.
[04:12 - 04:13] Estou no caminho certo?
[04:14 - 04:15] Tá, lógico, cara.
[04:16 - 04:18] Tem duas questões aí, tá?
[04:18 - 04:22] A primeira delas, você falou, ah, eu criei um projeto e teve muito problema e tal.
[04:22 - 04:24] Cara, pelo que eu entendi, você não é desenvolvedor, certo?
[04:25 - 04:29] Você vem de prefeitura, enfim, tem lá o seu trabalho.
[04:30 - 04:35] É muito comum, porque eu sou desenvolvedor já há 10 anos, sou arquiteto de software.
[04:36 - 04:38] Tenho a minha própria software house e tenho outros projetos.
[04:38 - 04:40] Eu tenho 12 projetos que rodam em produção.
[04:40 - 04:48] E uma coisa que é muito comum é que, pô, hoje em dia, facilitou muito a galera criar soluções,
[04:49 - 04:54] criar produtos, mas falta a questão de a técnica, saber, sabe?
[04:55 - 04:58] Saber como que você faz para que não basta você pedir algo.
[04:58 - 05:04] Existem termos, que eu vou explicar hoje, que também, enfim, depois eu entro mais em detalhe,
[05:04 - 05:10] mas são termos como o spec driving, que você consegue fazer a IA, seguir um plano sem se confundir
[05:10 - 05:17] e manter toda a lógica e criar um produto do começo ao fim, sem se perder.
[05:17 - 05:25] Tem também você definir a arquitetura de software, o seu stack, quais produtos, quais tecnologias você vai usar
[05:25 - 05:32] em desenvolvimento, em produção, como que você faz ali para você conseguir escalar o seu negócio,
[05:32 - 05:39] ter diversos acessos simultâneos, o que é uma arquitetura serverless ou uma arquitetura monolítica,
[05:39 - 05:40] microservices.
[05:40 - 05:47] Tem várias coisas que a gente pode trabalhar quando a gente vai desenvolver uma solução para ser vendida,
[05:47 - 05:51] que é necessário conteúdo, é necessário você saber ali desenvolver.
[05:51 - 05:56] Não basta utilizar a ferramenta Cloud Code, que é maravilhoso, é perfeito, é surreal.
[05:56 - 06:04] Minha produtividade aumentou mil por cento por causa do Cloud Code, minha equipe diminuiu mais ainda,
[06:05 - 06:12] justamente porque utilizando o Cloud Code, aliado a uma boa metodologia e conteúdo de arquitetura de software
[06:12 - 06:15] e essas coisas, você consegue sim criar qualquer solução.
[06:16 - 06:18] E o outro ponto que você falou é sobre a venda.
[06:19 - 06:24] Então, não basta você também ter um produto bom, você precisa saber vender ele.
[06:24 - 06:32] Então, hoje, a gente vai trabalhar esses dois pontos, que é a questão de você saber desenvolver,
[06:32 - 06:39] e eu vou mostrar aqui, a gente vai montar um MVP, que significa uma mínima versão viável para você comercializar,
[06:40 - 06:42] muito comum em startups, que vão desenvolver.
[06:43 - 06:49] E a ideia é, depois disso, você ter uma solução, que é inclusive o próprio produto,
[06:49 - 06:53] que venderia isso para você, utilizando a inteligência artificial.
[06:53 - 06:57] Então, sim, de forma bem resumida, não sei se eu acabei sendo muito técnico,
[06:57 - 07:03] mas de forma bem resumida e didática, você consegue sim desenvolver suas soluções
[07:03 - 07:04] e também colocar isso para vender.
[07:05 - 07:13] Então, o meu papel aqui é criar essa ponte, entre você capacitar para vocês desenvolverem
[07:13 - 07:18] e capacitar vocês também para vender isso para o mercado,
[07:18 - 07:20] porque são duas coisas difíceis, certo?
[07:20 - 07:21] São dois desafios.
[07:22 - 07:28] E o produto, por exemplo, é um produto digital que eu lancei,
[07:28 - 07:31] mas assim, eu tenho outras coisas para lançar, eu tenho mais produto digital,
[07:31 - 07:36] eu tenho essa loja que eu tenho, depois eu quero voltar ela, comprar estoque,
[07:36 - 07:37] colocar ela para rodar.
[07:38 - 07:40] E isso, eu vou fazer tudo.
[07:40 - 07:44] Hoje, eu não sei usar o código no terminal, porque é código.
[07:45 - 07:48] Eu uso aqui na aba onde ficou o callwork, né?
[07:48 - 07:49] Que eu trabalho lá.
[07:50 - 07:56] Aqui eu vou conseguir, no seu curso, no terminal ou no callwork?
[07:56 - 08:03] E a última pergunta, o Ultron, a gente, você vai ensinar a gente a fazer um igual
[08:03 - 08:05] ou você vai disponibilizar para a gente nesse curso aqui?
[08:06 - 08:09] Eu vou ensinar a fazer um igual, tá?
[08:10 - 08:13] Mas, lá no final, eu vou falar sobre um treinamento,
[08:13 - 08:15] que inclusive tem alunos meus aqui, tem o Ronan,
[08:16 - 08:19] tem várias pessoas aí que eu vi que entraram,
[08:20 - 08:23] e lá sim, eu dou esse projeto pronto, exatamente o que eu uso.
[08:24 - 08:24] Tá?
[08:25 - 08:29] Porque ele tem, pô, ele é, enfim, ele é mais completo e tal,
[08:29 - 08:33] mas eu peguei, depois eu vou falar sobre, ah, o Gustavo, pô, o Gustavo,
[08:34 - 08:35] é que, cara, quando a gente está aqui na adrenalina,
[08:36 - 08:37] foge em nome de tudo, ainda mais o Alan.
[08:38 - 08:40] Manda aí, galera, quem que é do treinamento que está aí,
[08:40 - 08:41] manda um salve.
[08:42 - 08:44] E você vai abrir treinamento quando, Bruno?
[08:45 - 08:46] Coincidentemente, abre hoje.
[08:47 - 08:50] Sério, eu até fiz a finalização de espera.
[08:51 - 08:55] Não, mas beleza, então assim, cara, eu quero migrar, sabe?
[08:55 - 08:57] Porque eu preciso, eu estou com um filho de quatro anos,
[08:57 - 08:58] eu estou perdendo a vida dele.
[08:59 - 09:02] E só o problema, cara, eu não aguento mais isso.
[09:03 - 09:06] Eu preciso viver digital.
[09:06 - 09:09] Eu moro em Goiânia, e aqui tem um monte de agência de marca digital,
[09:09 - 09:11] e ninguém, não funciona as agências daqui.
[09:12 - 09:14] Então, é um lixo que está aberto aqui, entendeu?
[09:14 - 09:18] Não só daí, do Brasil inteiro, e do planeta, na verdade, do mundo todo.
[09:18 - 09:22] O Ronan, para quem não sabe, eu vou depois dar a palavra para ele,
[09:22 - 09:24] ele mora nos Estados Unidos, lá em Boca Raton,
[09:24 - 09:27] e uma dor muito grande lá é também agência de tráfego.
[09:27 - 09:30] A galera cobra muito caro e não entrega nada.
[09:31 - 09:35] É, e assim, eu consigo, eu vou, depois desse curso seu,
[09:35 - 09:39] eu posso, eu consigo com tranquilidade até atender outros clientes.
[09:40 - 09:43] Não só eu, mas eu pegar clientes, criar minha agência.
[09:43 - 09:45] Consegue, consegue sim.
[09:45 - 09:47] Eu, inclusive, eu era gestor de tráfego,
[09:47 - 09:49] eu já tive muitos clientes também na época,
[09:50 - 09:54] e aí foi, eu brinco, né, eu falava brincando
[09:54 - 09:56] que o gestor de tráfego, ele, por um tempo,
[09:56 - 09:58] ele tinha virado o novo corretor de imóveis, tá ligado?
[09:59 - 10:05] Que todo mundo, meu pai, inclusive, passou uma dificuldade e virava corretor, sabe?
[10:06 - 10:10] Enfim, aí meu pai conseguiu ganhar de bastante dinheiro com corretor na época,
[10:10 - 10:13] mas o gestor de tráfego virou isso, durante um período.
[10:14 - 10:17] A galera migrou, inclusive eu, eu era de outra coisa, fui para a gestão.
[10:17 - 10:24] Então, sim, você consegue utilizar a sua, utilizar a agência, os conteúdos,
[10:24 - 10:26] e tudo que eu vou ensinar depois e em diante,
[10:27 - 10:29] porque é sempre uma constante evolução.
[10:29 - 10:31] Eu falo para a galera, eu desenvolvo várias,
[10:31 - 10:33] eu já mostrei, galera, desenvolvi isso, desenvolvi isso, desenvolvi isso,
[10:34 - 10:36] mas é um negócio, você sempre vai melhorando e sempre aprimorando.
[10:36 - 10:41] Então, uma coisa que já dá a gente colocar o pé no chão aqui,
[10:41 - 10:47] não existe nada que você vai criar e você não vai ter que cuidar, certo?
[10:47 - 10:48] Claro, claro.
[10:48 - 10:51] Você tem que ter pelo menos ali, você tem que ter pelo menos ali
[10:51 - 10:57] a você olhar, acompanhar e fazer melhorias, as coisas evoluem todos os dias.
[10:57 - 10:59] E respondendo exatamente a sua pergunta que você falou,
[11:00 - 11:01] só uma coisa que me confundiu um pouco,
[11:01 - 11:03] porque na Antrópica a gente tem alguns produtos,
[11:03 - 11:07] tem o Cloud AI, que é o chat, tem o Cloud Cowork,
[11:07 - 11:11] que é um agente que ele atua, ele faz coisas para você,
[11:11 - 11:14] no sentido de, ah, lê meus e-mails e tal,
[11:14 - 11:18] e tem, que é um assistente, e tem o Cloud Code,
[11:18 - 11:22] que é a ferramenta focada em desenvolvimento de código, tá?
[11:22 - 11:25] E aí você falou Cloud Cowork, você realmente usa o Cloud Cowork?
[11:26 - 11:31] Não, eu uso para projetos, mas eu comecei a usar o Code para criar meus sistemas,
[11:31 - 11:36] mas no mesmo navegador, porque fica no terminal,
[11:36 - 11:39] mas não é aquela tela preta lá, que você digita comando.
[11:40 - 11:40] Certo.
[11:40 - 11:44] Não é aquela do Cowork, que fica a aba do chat, é do Cowork,
[11:44 - 11:45] é isso, isso, é isso aí.
[11:46 - 11:47] Isso, eu uso esse Code.
[11:48 - 11:49] Isso, eu uso esse.
[11:50 - 11:51] Certo, é, beleza.
[11:52 - 11:53] Dá para mexer?
[11:54 - 12:00] Dá, dá, só que eu vou falar isso na imersão, mais adiante,
[12:00 - 12:05] que existem limitações consideráveis quando você utiliza essa interface,
[12:05 - 12:06] que é o dashboard, que é o desktop.
[12:06 - 12:09] E onde eu estou estudando, 900 reais aí, não vendeu nada.
[12:09 - 12:10] Todo dia tem erro.
[12:11 - 12:15] É, existe uma dificuldade bem grande aqui de relacionar da limitação, tá?
[12:16 - 12:18] Eu vou falar os três níveis de utilidade hoje,
[12:19 - 12:23] mas o nível 1 é você utilizar ele aqui, normal, certo?
[12:23 - 12:25] Que é o nível do chat.
[12:25 - 12:28] Depois, o segundo nível é você baixar o desktop.
[12:29 - 12:34] O terceiro nível, que pode ser considerado igual o 4, né?
[12:35 - 12:38] O nível 4, é você utilizar dentro do VS Code,
[12:39 - 12:42] que é o que a maioria, inclusive, meus alunos preferem.
[12:42 - 12:45] Abri aqui, abriu um projeto, carregou um projeto.
[12:45 - 12:49] Esse aqui, que eu utilizo ele junto com o terminal,
[12:50 - 12:54] e aqui tem também o terminal puro, digamos assim.
[12:54 - 12:57] Esse aqui, WSL, tá?
[12:57 - 13:00] Que eu uso de vez em quando, porém, por questão de,
[13:00 - 13:02] por ser algo visualmente mais fácil,
[13:02 - 13:05] eu utilizo também o VS Code, principalmente.
[13:05 - 13:09] E aí, os alunos preferem o VS Code
[13:09 - 13:12] por questão de todo mundo consegue baixar, tal.
[13:12 - 13:14] Enfim, menos quem usa, também quem usa a Apple,
[13:15 - 13:17] mas tem gente que usa a ARP lá do Apple, do iOS.
[13:18 - 13:20] Isso, e a ARP é bom também.
[13:21 - 13:22] Não, tá bom.
[13:22 - 13:23] Obrigado, Bruno, obrigado mesmo pela atenção.
[13:24 - 13:26] E vou tentar fazer a inscrição do outro também,
[13:27 - 13:28] acho que complementa, hein?
[13:29 - 13:31] Cara, o que eu vou mostrar hoje é a pontinha do iceberg.
[13:33 - 13:34] Você tem uma noção, é.
[13:35 - 13:38] Vocês vão conseguir criar um produto e agência com voz, tudo,
[13:39 - 13:40] mas é só a ponta do iceberg.
[13:42 - 13:42] Tá.
[13:42 - 13:43] Não, beleza, obrigado.
[13:43 - 13:44] Obrigado, pode tocar aí.
[13:45 - 13:46] Beleza.
[13:47 - 13:49] Então, galera, já vamos começar.
[13:50 - 13:51] Acho que dá para mais alguns minutinhos aí
[13:51 - 13:56] de, enfim, a gente trocar uma ideia, conhecer.
[13:56 - 13:58] Então, eu vi a galera mandando mensagem aqui,
[13:58 - 13:58] cara, o chat.
[13:59 - 14:00] Mandando mensagem aqui.
[14:02 - 14:04] Eu vi que tem programador.
[14:05 - 14:09] Gerente de growth, diretor de marketing, gestor de tráfego,
[14:10 - 14:14] infoprodutor, automatizar gestão de tráfego, Google Ads.
[14:14 - 14:17] Tem gente iniciante que quer aprender, tráfego com IA.
[14:19 - 14:20] Beleza.
[14:20 - 14:21] Pô, tem bastante, bem variado.
[14:22 - 14:23] Mariano, Subido Pro.
[14:24 - 14:25] Tem gente de todo tipo aqui.
[14:26 - 14:29] A galera do Cloud Code Architect.
[14:31 - 14:33] Então, alguém quer fazer algum comentário
[14:33 - 14:35] antes da gente tocar o barco aqui?
[14:37 - 14:37] Oi, Bruno.
[14:38 - 14:39] Pode falar.
[14:40 - 14:41] Luiz falando aqui, tudo bem?
[14:41 - 14:42] Tudo bem, prazer.
[14:43 - 14:45] Cara, eu vi você no Instagram
[14:45 - 14:47] e ontem mesmo já vi
[14:47 - 14:48] e decidi adquirir, né?
[14:49 - 14:50] Tanta imersão.
[14:50 - 14:52] Já comprei também o arquiteto aí.
[14:53 - 14:55] Chamou atenção a tua capacidade técnica, né, cara?
[14:55 - 14:58] Tem um monte de influência aí
[14:58 - 15:01] ensinando Cloud Code como se fosse qualquer coisa
[15:01 - 15:05] e eu sou da área de sistema de informação, tecnologia
[15:05 - 15:10] e como todo mundo, né, tá estudando aí o Cloud
[15:10 - 15:14] e eu vejo, assim, uma falha muito grande das pessoas, né,
[15:14 - 15:15] ensinando ali por...
[15:15 - 15:16] Já fiz vários cursos na internet,
[15:17 - 15:19] mas principalmente em relação à segurança,
[15:19 - 15:20] à cybersegurança, né, cara?
[15:21 - 15:25] A injeção ali de código de captura de cybercriminosos.
[15:26 - 15:27] A gente viu semana que a Fortinet lá,
[15:28 - 15:30] Firewall, a maior empresa do mundo, foi invadida.
[15:31 - 15:33] E eu queria saber...
[15:33 - 15:36] Dentro, eu não assisti ainda o teu curso aqui,
[15:36 - 15:37] eu tô com ele aqui, né, comprei ontem,
[15:38 - 15:38] do arquiteto,
[15:38 - 15:41] mas se você foca algum módulo ali
[15:41 - 15:42] em relação à segurança, né,
[15:42 - 15:43] que é muito importante.
[15:44 - 15:50] E se eu vou conseguir estruturar essa parte da segurança
[15:50 - 15:54] em relação a também a segurança de, por exemplo,
[15:54 - 15:56] eu criei um MCP,
[15:56 - 16:00] conectou na minha conta do Facebook, cara,
[16:00 - 16:01] eu tava detonando ali.
[16:01 - 16:03] Peguei o Cloud Terminal
[16:03 - 16:04] e criei dashboard,
[16:05 - 16:07] anúncios ali,
[16:07 - 16:08] o negócio criava 60 anúncios ali
[16:08 - 16:09] em poucos minutos
[16:09 - 16:11] e realmente é monstruoso, né?
[16:12 - 16:13] Só que a minha conta do Instagram,
[16:13 - 16:15] do Facebook, perdão,
[16:15 - 16:17] que eu usei o MCP pra conectar,
[16:17 - 16:19] ela foi bloqueada por excesso de automação.
[16:19 - 16:21] E eu tinha até pedido pro Facebook
[16:21 - 16:22] aquela parte...
[16:22 - 16:23] Eu não sei te falar tecnicamente,
[16:24 - 16:24] você deve saber.
[16:25 - 16:28] Aquela parte que você fala pro Facebook, né,
[16:29 - 16:31] que, olha, eu sou um desenvolvedor
[16:31 - 16:35] e aumenta aquela parte do limit rate,
[16:36 - 16:36] que fala, né,
[16:36 - 16:38] que ele de 60 foi pra 9 mil,
[16:38 - 16:40] um negócio assim que eu não sei te falar o que é.
[16:40 - 16:41] Ou seja, eu aumentei a capacidade,
[16:41 - 16:42] mesmo assim,
[16:42 - 16:44] acabou bloqueando a automação, né?
[16:44 - 16:45] Aí eu fiquei com o pé atrás,
[16:45 - 16:46] porque é uma conta importante, né, cara,
[16:47 - 16:49] que a gente tem da empresa há oito anos.
[16:49 - 16:50] Eu falei, cara, tem que tomar cuidado,
[16:50 - 16:52] porque vai que poderia ter levado um bloco,
[16:52 - 16:53] blocado a minha conta
[16:53 - 16:55] por ter feito alguma cagada, né?
[16:56 - 16:57] E aí me chamou a atenção justamente
[16:57 - 16:59] essa certificação que você tem,
[16:59 - 17:00] essa prova,
[17:00 - 17:02] e justamente essa parte do tráfego, né,
[17:02 - 17:03] que se fala muito ali também,
[17:03 - 17:04] do tráfego,
[17:04 - 17:06] de conexão com o MCP,
[17:06 - 17:07] com a meta.
[17:07 - 17:09] E eu queria saber disso, cara,
[17:09 - 17:10] essa segurança ali do meta,
[17:11 - 17:12] porque eu quero continuar trabalhando
[17:12 - 17:14] com o cloud,
[17:14 - 17:14] com o meta,
[17:14 - 17:15] e fazer, desenvolver coisa,
[17:16 - 17:17] mas com uma segurança mínima
[17:17 - 17:18] pra não perder a minha conta,
[17:18 - 17:18] entende?
[17:18 - 17:19] Que é muito importante.
[17:19 - 17:21] Se puder me esclarecer alguma coisa.
[17:22 - 17:23] Você lembra o MCP que você usou?
[17:24 - 17:25] Cara,
[17:25 - 17:27] eu usei aquele da meta ali,
[17:27 - 17:29] mesmo desenvolvi ali no próprio cloud, né,
[17:29 - 17:30] conectando,
[17:30 - 17:31] e deu tudo certinho,
[17:31 - 17:32] tava conectando certinho,
[17:33 - 17:34] mandando pra meta ali.
[17:34 - 17:35] O MCP,
[17:35 - 17:37] o oficial da meta,
[17:37 - 17:37] você usou?
[17:37 - 17:38] Sim, sim,
[17:38 - 17:39] na conta oficial da meta mesmo.
[17:40 - 17:40] Tá.
[17:41 - 17:43] E aí eu usei pra usar,
[17:43 - 17:44] criou um dashboard, né,
[17:45 - 17:45] ele criou aqui,
[17:45 - 17:46] localhost,
[17:47 - 17:48] um dashboard que eu ia acompanhando,
[17:48 - 17:49] tal,
[17:49 - 17:50] aí é,
[17:51 - 17:52] tempo de retenção dos vídeos,
[17:52 - 17:53] um negócio fantástico,
[17:53 - 17:54] mas aí ele acabou bloqueando.
[17:55 - 17:56] E aí eu fiquei a meio,
[17:56 - 17:57] agora assim na dúvida, né,
[17:57 - 17:58] se eu conecto de novo,
[17:59 - 18:00] e bloqueio de novo,
[18:00 - 18:01] cara,
[18:01 - 18:02] porque eu não consigo entender
[18:02 - 18:02] por que que, né,
[18:02 - 18:03] bloqueou.
[18:04 - 18:06] E aí eu tentei assim,
[18:06 - 18:06] cara,
[18:06 - 18:07] eu conectei o Metricol,
[18:08 - 18:09] que é aquele conector
[18:09 - 18:10] que tem no próprio cloud, né,
[18:10 - 18:12] só que ele acessa
[18:12 - 18:13] a minha conta do meta,
[18:13 - 18:14] mas só pra fazer relatório,
[18:14 - 18:14] sabe?
[18:14 - 18:15] Uma coisa é subir campanha,
[18:15 - 18:16] falar assim,
[18:16 - 18:16] cara,
[18:16 - 18:18] esse MCP que eu criei,
[18:18 - 18:20] ele subia vídeo,
[18:20 - 18:21] subia tudo, cara,
[18:21 - 18:22] fazia tudo, né,
[18:22 - 18:22] via qual que o vídeo
[18:22 - 18:23] que tá performando,
[18:23 - 18:24] pausava a campanha,
[18:24 - 18:25] subia público.
[18:25 - 18:26] Agora,
[18:26 - 18:27] esse Metricol,
[18:27 - 18:28] que é mais seguro, né,
[18:28 - 18:29] que é um conector ali
[18:29 - 18:30] do cloud,
[18:30 - 18:31] e também tem um Windsor,
[18:32 - 18:32] cara,
[18:32 - 18:33] ele só puxa relatório,
[18:33 - 18:35] esses dois conectores,
[18:35 - 18:36] aí eu não consigo subir
[18:36 - 18:37] campanha.
[18:37 - 18:37] Então,
[18:37 - 18:38] meu objetivo aqui hoje
[18:38 - 18:38] é justamente
[18:38 - 18:40] ver, né,
[18:40 - 18:41] do profissional como você,
[18:41 - 18:42] como que seria a forma certa
[18:42 - 18:43] de estar fazendo isso, né,
[18:43 - 18:45] e não fazer de uma forma
[18:45 - 18:46] amadora,
[18:46 - 18:48] porque só de consultar ali
[18:48 - 18:50] os dados
[18:50 - 18:52] ali do meta,
[18:52 - 18:53] tá tranquilo,
[18:53 - 18:55] mas eu queria realmente
[18:55 - 18:55] subir,
[18:56 - 18:57] fazer uma conexão aí
[18:57 - 18:58] pra ser seguro, né.
[18:59 - 18:59] Ah,
[18:59 - 19:00] não foi por aí
[19:00 - 19:00] que eu conectei
[19:00 - 19:01] o meu MCP, tá?
[19:02 - 19:02] Na época,
[19:02 - 19:03] eu conectei,
[19:04 - 19:05] era realmente um código aqui
[19:05 - 19:06] que eu rodava
[19:06 - 19:07] só no cloud code, né,
[19:08 - 19:09] conectar a MCP,
[19:09 - 19:10] e aí ele conectava
[19:10 - 19:11] com o Facebook,
[19:12 - 19:12] talvez,
[19:13 - 19:14] já olhando agora
[19:14 - 19:15] que você compartilhou a tela aí,
[19:15 - 19:15] né,
[19:15 - 19:16] tô vendo que você conectou ali
[19:16 - 19:18] pelos connectors, né,
[19:18 - 19:18] e é justamente isso,
[19:19 - 19:19] de repente é por aí
[19:19 - 19:20] que eu tenho que conectar,
[19:20 - 19:21] e foi aí meu erro,
[19:21 - 19:21] entendeu?
[19:22 - 19:23] Uma coisa que me chamou
[19:23 - 19:24] atenção é,
[19:24 - 19:25] você falou que não conectou
[19:25 - 19:26] por esse canal aqui,
[19:27 - 19:27] certo?
[19:27 - 19:28] Você conectou via
[19:28 - 19:31] o padrão dentro do cloud code.
[19:31 - 19:31] Isso.
[19:32 - 19:33] Pode ser, tá,
[19:34 - 19:34] se eu não me engano,
[19:35 - 19:37] o conector oficial da meta,
[19:37 - 19:38] ele não consegue conectar
[19:38 - 19:40] como um MCP normal,
[19:41 - 19:42] igual o Elso,
[19:42 - 19:42] Pabase,
[19:42 - 19:43] igual outros, tá?
[19:44 - 19:46] Pode ser que você não tenha
[19:46 - 19:48] usado o MCP oficial realmente,
[19:49 - 19:51] mas algum MCP
[19:51 - 19:52] da comunidade,
[19:52 - 19:53] de alguém,
[19:53 - 19:54] que criou,
[19:54 - 19:55] botou o nome lá,
[19:55 - 19:56] Facebook MCP,
[19:56 - 19:56] e aí,
[19:57 - 19:57] por isso,
[19:57 - 19:58] pode ter dado
[19:58 - 19:59] um pouco de problema.
[20:00 - 20:00] Não,
[20:00 - 20:01] foi o meu programador
[20:01 - 20:02] que criou,
[20:02 - 20:02] assim,
[20:02 - 20:04] ele criou no VS Code,
[20:04 - 20:05] que nem você mostrou.
[20:05 - 20:06] Tá,
[20:06 - 20:06] então,
[20:06 - 20:08] não é o MCP oficial.
[20:08 - 20:09] Não,
[20:09 - 20:09] ele que criou.
[20:10 - 20:10] Exato.
[20:10 - 20:10] Pode ser isso, né?
[20:11 - 20:11] Como ser,
[20:12 - 20:13] esses quatro MCPs aqui,
[20:13 - 20:13] eu criei,
[20:13 - 20:14] eu que criei.
[20:14 - 20:15] Certo.
[20:15 - 20:15] E aí,
[20:15 - 20:15] só que,
[20:16 - 20:17] eu sou tech provider,
[20:17 - 20:18] igual alguém comentou
[20:18 - 20:18] nos comentários lá,
[20:18 - 20:19] tem que ser tech provider,
[20:19 - 20:20] exatamente.
[20:20 - 20:22] Quando você trabalha
[20:22 - 20:24] com qualquer API da meta,
[20:24 - 20:24] você,
[20:24 - 20:25] obrigatoriamente,
[20:25 - 20:27] precisa ser um meta
[20:27 - 20:27] tech provider
[20:27 - 20:28] e você recebe
[20:28 - 20:29] credencial,
[20:30 - 20:31] aí eles analisam
[20:31 - 20:31] tudo,
[20:31 - 20:32] tem todo o processo
[20:32 - 20:33] burocrático.
[20:35 - 20:35] Porém,
[20:35 - 20:37] existem APIs paralelas
[20:37 - 20:38] hoje no mercado.
[20:39 - 20:39] Então,
[20:39 - 20:40] a galera descobre
[20:40 - 20:40] formas,
[20:41 - 20:42] tem sites
[20:42 - 20:43] que é só de API
[20:43 - 20:44] clandestina
[20:44 - 20:47] e nesse aí
[20:47 - 20:47] você consegue
[20:47 - 20:48] o API de WhatsApp,
[20:49 - 20:49] por exemplo,
[20:49 - 20:49] que é Evolution,
[20:50 - 20:50] que é API para o WhatsApp,
[20:50 - 20:51] tem outras coisas também
[20:51 - 20:52] dentro da API da Evolution.
[20:53 - 20:53] Então,
[20:54 - 20:55] isso é um risco,
[20:56 - 20:56] realmente bloqueia.
[20:58 - 20:59] Eu,
[20:59 - 20:59] como eu disse,
[20:59 - 21:00] eu sou metatech provider,
[21:01 - 21:01] tenho um brother ali,
[21:01 - 21:02] o Aleph Amaral
[21:02 - 21:04] falou que também é,
[21:04 - 21:05] e é exatamente para isso,
[21:05 - 21:06] para você desenvolver
[21:06 - 21:07] soluções personalizadas,
[21:07 - 21:08] utilizando API oficial,
[21:08 - 21:09] sem risco de banimento,
[21:09 - 21:10] sem risco de bloqueio,
[21:11 - 21:11] sem isso que de nada.
[21:12 - 21:12] Certo?
[21:12 - 21:13] Então,
[21:14 - 21:15] o seu programador,
[21:15 - 21:16] não falando que ele fez
[21:16 - 21:17] algo errado,
[21:17 - 21:18] isso é muito comum,
[21:18 - 21:20] mas existe uma questão
[21:20 - 21:23] documental da meta,
[21:24 - 21:25] uma questão de compliance deles,
[21:26 - 21:27] que exige que,
[21:27 - 21:27] talvez ele,
[21:28 - 21:28] enfim,
[21:28 - 21:28] não saiba,
[21:29 - 21:29] é muito comum
[21:29 - 21:30] o programador
[21:30 - 21:30] ser underground,
[21:31 - 21:33] mas de você
[21:33 - 21:34] não poder utilizar
[21:34 - 21:36] APIs de terceiros
[21:36 - 21:37] que não sejam
[21:37 - 21:38] metatech provider.
[21:39 - 21:39] Então,
[21:40 - 21:40] muito provavelmente
[21:40 - 21:41] foi esse o motivo
[21:41 - 21:42] do seu bloqueio.
[21:42 - 21:43] Entendeu?
[21:44 - 21:45] É muito provavelmente.
[21:45 - 21:46] E você falou também,
[21:46 - 21:47] inclusive,
[21:47 - 21:47] você falou de,
[21:48 - 21:49] aumentou o tire
[21:49 - 21:50] para, sei lá,
[21:50 - 21:51] quantas mil requisições,
[21:52 - 21:53] parece bastante
[21:53 - 21:54] que é o caso
[21:54 - 21:56] de uma API de terceiro,
[21:56 - 21:57] como, por exemplo,
[21:58 - 21:59] acho que é Magic API,
[21:59 - 22:00] tem o Rapid API,
[22:01 - 22:02] tem várias sites
[22:02 - 22:03] que são focados nisso.
[22:03 - 22:03] É,
[22:03 - 22:04] ele usou uma tecnologia dele,
[22:04 - 22:05] não sei se conhece,
[22:05 - 22:06] Axel,
[22:07 - 22:07] que ele desenvolveu
[22:07 - 22:09] em A, X e O,
[22:09 - 22:10] e também
[22:10 - 22:12] tem um outro
[22:12 - 22:12] que ele desenvolveu,
[22:13 - 22:13] está usando esse
[22:13 - 22:14] Evolution API,
[22:14 - 22:15] que é um QR Code,
[22:15 - 22:16] para conectar.
[22:16 - 22:16] É,
[22:17 - 22:17] isso não,
[22:17 - 22:19] isso não é API oficial.
[22:19 - 22:19] Tá,
[22:20 - 22:20] entendi.
[22:20 - 22:21] É,
[22:21 - 22:21] eu estou aqui justamente
[22:21 - 22:22] para aprender
[22:22 - 22:24] a forma certa,
[22:25 - 22:25] né,
[22:25 - 22:27] API oficial,
[22:27 - 22:27] para justamente,
[22:28 - 22:28] que nem você aí.
[22:29 - 22:29] Eu estou vendo que já,
[22:29 - 22:30] já de bater o olho,
[22:30 - 22:32] já vi que você usou
[22:32 - 22:33] no Connector,
[22:33 - 22:33] né,
[22:33 - 22:35] e aí tem que criar
[22:35 - 22:35] o endereço ali
[22:35 - 22:36] e conectar, né,
[22:36 - 22:37] personalizado,
[22:37 - 22:38] e é tipo,
[22:38 - 22:38] eu não sei fazer isso,
[22:39 - 22:39] eu queria aprender
[22:39 - 22:40] de forma correta,
[22:40 - 22:40] entendeu?
[22:40 - 22:41] sim,
[22:41 - 22:41] isso,
[22:42 - 22:42] hoje a gente vai
[22:42 - 22:43] utilizar o MCP
[22:43 - 22:44] oficial da meta,
[22:45 - 22:47] e aí,
[22:48 - 22:49] a gente vai usar
[22:49 - 22:49] o MCP oficial,
[22:50 - 22:50] esse aqui,
[22:51 - 22:52] eles estão exclusivos
[22:52 - 22:52] para os meus alunos
[22:52 - 22:53] por enquanto,
[22:53 - 22:55] lá do Cloud Code
[22:55 - 22:55] arquitet,
[22:56 - 22:56] tá,
[22:56 - 22:57] é,
[22:57 - 22:57] o,
[22:58 - 22:58] mas a gente vai
[22:58 - 23:00] usar hoje um que
[23:00 - 23:01] qualquer pessoa pode usar,
[23:01 - 23:02] que é,
[23:02 - 23:03] deixa eu só,
[23:03 - 23:04] vou puxar ele aqui,
[23:04 - 23:06] que é o,
[23:07 - 23:09] é um MCP,
[23:10 - 23:10] e aí eu vou,
[23:10 - 23:11] eu vou passar para vocês
[23:11 - 23:12] daqui a pouco tudo,
[23:13 - 23:14] mas fica tranquilo,
[23:14 - 23:14] grande,
[23:14 - 23:15] hoje a gente vai,
[23:15 - 23:16] de fato,
[23:16 - 23:16] a gente está aqui
[23:16 - 23:18] para aprender,
[23:18 - 23:18] tá,
[23:18 - 23:19] é só porque,
[23:20 - 23:20] eu,
[23:20 - 23:21] você tinha comentado
[23:21 - 23:22] o oficial,
[23:22 - 23:22] e eu falei,
[23:22 - 23:22] pô,
[23:22 - 23:24] o oficial não gera bloqueio,
[23:24 - 23:25] é difícil,
[23:25 - 23:26] muito raro acontecer,
[23:27 - 23:28] não,
[23:28 - 23:28] beleza,
[23:29 - 23:29] beleza,
[23:29 - 23:30] e esses MCP aí,
[23:30 - 23:32] como aluno do arquiteto lá,
[23:32 - 23:32] eu consigo então,
[23:33 - 23:33] consegue,
[23:34 - 23:34] beleza,
[23:34 - 23:35] show de bola,
[23:35 - 23:35] obrigado,
[23:35 - 23:36] imagina,
[23:36 - 23:37] estamos juntos,
[23:38 - 23:38] então,
[23:38 - 23:39] aqui por exemplo,
[23:39 - 23:40] aqui é a documentação
[23:40 - 23:41] da meta,
[23:42 - 23:43] meta connectors MCP,
[23:44 - 23:44] links,
[23:44 - 23:45] tudo isso aqui,
[23:45 - 23:46] é tudo para utilizar,
[23:46 - 23:47] e esse é o endereço
[23:47 - 23:48] do MCP,
[23:48 - 23:48] mas vamos,
[23:49 - 23:50] já já a gente chega
[23:50 - 23:51] nesse ponto aqui,
[23:52 - 23:52] galera,
[23:52 - 23:53] só para a gente
[23:53 - 23:54] começar um pouco aqui,
[23:54 - 23:55] daqui a pouco eu abro,
[23:55 - 23:56] se alguém mais quiser falar,
[23:57 - 23:58] mas só para a gente
[23:58 - 24:00] avançar,
[24:01 - 24:03] eu coloquei lá no,
[24:04 - 24:05] tanto quem comprou pela Hotmart,
[24:06 - 24:07] quanto quem comprou pela Rubla,
[24:08 - 24:10] eu coloquei na descrição da aula,
[24:10 - 24:13] dois arquivos que vai ser muito útil para a gente,
[24:13 - 24:13] tá,
[24:14 - 24:15] então,
[24:16 - 24:16] sim,
[24:16 - 24:18] dá para gerir vários clientes,
[24:18 - 24:18] pelo menos terminal,
[24:18 - 24:19] tranquilamente,
[24:20 - 24:21] aqui,
[24:21 - 24:22] eu vou abrir aqui,
[24:22 - 24:23] só para mostrar para vocês,
[24:27 - 24:28] pegar aqui,
[24:29 - 24:30] para você,
[24:30 - 24:31] para já adiantando,
[24:32 - 24:34] para a gente ganhar um pouco de tempo,
[24:36 - 24:38] basta você acessar lá,
[24:38 - 24:39] a sua área de membros,
[24:39 - 24:41] onde você adquiriu,
[24:41 - 24:42] seja a Rubla ou Hotmart,
[24:43 - 24:45] você vai acessar o primeiro módulo,
[24:46 - 24:50] e nesse primeiro módulo,
[24:50 - 24:53] você vai encontrar um arquivo zip,
[24:56 - 25:09] você vai achar o arquivo zip,
[25:09 - 25:11] zipado e a documentação,
[25:13 - 25:14] para a gente conseguir,
[25:14 - 25:14] para você,
[25:15 - 25:16] esses documentos que eu vou passar,
[25:16 - 25:19] a gente vai utilizar para o cloud criar para a gente,
[25:21 - 25:23] só pegar aqui para mostrar,
[25:26 - 25:40] vou mostrar aqui,
[25:41 - 25:44] você vai encontrar em material complementar,
[25:44 - 25:45] esse arquivo aqui,
[25:45 - 25:46] files,
[25:46 - 25:47] files imersão,
[25:48 - 25:49] e guia de instalação,
[25:50 - 25:51] você pode baixar os dois,
[25:53 - 25:53] ok,
[25:53 - 25:53] enquanto isso,
[25:54 - 25:54] se vocês quiserem,
[25:54 - 25:55] estão vendo a minha tela aí,
[25:55 - 25:56] tudo certo,
[25:56 - 26:00] está na Rubla,
[26:00 - 26:01] pegar aqui,
[26:03 - 26:04] podem baixar,
[26:04 - 26:05] esses dois,
[26:05 - 26:06] esses dois arquivos,
[26:07 - 26:09] que eles serão muito úteis para a gente,
[26:10 - 26:10] para a gente ficar,
[26:10 - 26:11] para todo mundo ficar no mesmo,
[26:12 - 26:13] no mesmo passo,
[26:14 - 26:15] pode mostrar de novo,
[26:16 - 26:16] por favor,
[26:17 - 26:18] onde baixa na Hotmart,
[26:18 - 26:19] eu realmente não estou encontrando,
[26:21 - 26:22] vou mostrar só um segundinho aqui,
[26:25 - 26:43] na Rubla,
[26:43 - 26:51] você vai acessar aqui o primeiro módulo,
[26:52 - 26:52] depois aqui,
[26:53 - 26:54] link da imersão ao vivo,
[26:54 - 26:58] e você vai achar esse arquivo aqui,
[26:58 - 27:00] files imersão,
[27:01 - 27:04] vou aproveitar,
[27:05 - 27:06] subir um outro aqui,
[27:07 - 27:08] já pego da Hotmart,
[27:11 - 27:26] está no mesmo caminho,
[27:26 - 27:26] está no mesmo caminho,
[27:26 - 27:26] já achei aqui,
[27:27 - 27:27] obrigado,
[27:27 - 27:29] você achou também da Hotmart?
[27:31 - 27:31] sim,
[27:31 - 27:32] é a mesma coisa,
[27:32 - 27:33] acessor de hoje,
[27:34 - 27:34] está lá,
[27:34 - 27:35] exato,
[27:35 - 27:37] então você acha dentro aí,
[27:37 - 27:38] e aí você pode baixar,
[27:39 - 27:40] e,
[27:40 - 27:42] já vou mostrar aqui como utiliza,
[27:42 - 27:43] vou pegar o exemplo aqui,
[27:43 - 27:44] do arquivo zipado,
[27:48 - 27:50] copiar ele aqui,
[27:52 - 27:58] só tirar uma dúvida aí galera,
[27:58 - 28:00] todo mundo tem VS Code instalado?
[28:03 - 28:05] eu ia até perguntar sobre isso,
[28:05 - 28:07] se eu posso usar o cursor no lugar do VS Code.
[28:09 - 28:10] Cara,
[28:10 - 28:10] pode,
[28:10 - 28:11] não tem nenhum problema,
[28:12 - 28:14] é muito semelhante,
[28:14 - 28:16] só que no exemplo aqui,
[28:16 - 28:17] eu vou usar o VS Code.
[28:19 - 28:20] tu vai ensinar a baixar,
[28:21 - 28:21] instalar o VS Code,
[28:22 - 28:22] que eu não tenho ele aqui.
[28:23 - 28:23] Vou,
[28:23 - 28:24] vou sim.
[28:24 - 28:24] Tá,
[28:24 - 28:25] beleza,
[28:25 - 28:25] então,
[28:25 - 28:25] obrigado.
[28:25 - 28:25] Ó,
[28:25 - 28:26] mandei o link aí,
[28:26 - 28:26] ó,
[28:27 - 28:29] lá nos comentários,
[28:29 - 28:29] no chat,
[28:30 - 28:30] dentro da,
[28:31 - 28:32] da nossa imersão.
[28:35 - 28:35] Tá,
[28:36 - 28:37] só aproveitar e responder,
[28:37 - 28:39] VS Code e o Windows PowerShell,
[28:39 - 28:40] qual a diferença?
[28:40 - 28:40] Cara,
[28:40 - 28:41] o Windows PowerShell,
[28:42 - 28:43] ele é um terminal,
[28:43 - 28:44] certo?
[28:44 - 28:45] Assim como o WSL,
[28:45 - 28:46] assim como o Linux,
[28:46 - 28:49] você consegue usar comandos diretos ali.
[28:49 - 28:50] O WSL,
[28:51 - 28:52] só de curiosidade,
[28:52 - 28:53] ele significa
[28:53 - 28:55] Windows Subsystem for Linux.
[28:56 - 28:56] Então,
[28:56 - 28:57] é uma adaptação
[28:57 - 28:59] do sistema Linux,
[28:59 - 29:00] linha de comando,
[29:00 - 29:01] CLI,
[29:02 - 29:02] para,
[29:02 - 29:04] do Windows para Linux,
[29:04 - 29:04] ok?
[29:05 - 29:06] O VS Code,
[29:06 - 29:07] ele nada mais é,
[29:07 - 29:08] originariamente,
[29:08 - 29:10] do que um gerenciador de arquivos,
[29:10 - 29:12] um editor de arquivos.
[29:12 - 29:13] E dentro do VS Code,
[29:13 - 29:15] a gente consegue acessar o terminal,
[29:15 - 29:16] tanto do PowerShell,
[29:16 - 29:18] quanto do WSL,
[29:18 - 29:18] que como eu falei,
[29:18 - 29:19] é o Windows,
[29:20 - 29:23] é o Windows Subsystem for Linux.
[29:23 - 29:24] Então,
[29:25 - 29:27] qualquer um que vocês forem utilizar,
[29:28 - 29:31] você vai conseguir o mesmo resultado,
[29:31 - 29:32] certo?
[29:33 - 29:35] O que vai diferenciar,
[29:35 - 29:35] às vezes,
[29:35 - 29:36] é um pouco mais de dificuldade,
[29:37 - 29:37] o VS Code,
[29:37 - 29:39] ele vai ser um pouco mais didático,
[29:40 - 29:41] depende muito da sua,
[29:41 - 29:42] da sua,
[29:44 - 29:44] como é que fala?
[29:44 - 29:45] Familiaridade.
[29:46 - 29:46] Então,
[29:46 - 29:48] só para a gente ficar no mesmo,
[29:48 - 29:48] né,
[29:49 - 29:50] quem quiser fazer pelo cursor,
[29:50 - 29:53] quem é programador e já sabe o que eu estou falando aí,
[29:54 - 29:55] pode ficar sossegado,
[29:56 - 29:56] não precisa,
[29:57 - 29:57] né,
[29:57 - 29:59] eu estou falando agora um pouco para a galera mais liga.
[30:00 - 30:00] Então,
[30:00 - 30:01] aqui você vai,
[30:02 - 30:05] acho que qual a diferença entre usar direto no terminal e usar com extensão no Cloud Code.
[30:06 - 30:07] A extensão no Cloud Code,
[30:08 - 30:08] dentro do lado,
[30:09 - 30:10] ela vira meio que um chame,
[30:10 - 30:10] cara,
[30:10 - 30:11] é muito semelhante,
[30:11 - 30:12] vai mudar quase nada,
[30:12 - 30:12] tá?
[30:13 - 30:14] pode ficar tranquilo,
[30:14 - 30:16] ele meio que também funciona como se fosse terminal.
[30:17 - 30:17] Então,
[30:17 - 30:18] só para mostrar,
[30:19 - 30:21] você vai fazer a instalação aqui,
[30:21 - 30:21] certo?
[30:21 - 30:23] Por esse link que eu mandei para você,
[30:23 - 30:26] de acordo com o seu sistema operacional,
[30:27 - 30:27] e aqui,
[30:28 - 30:28] no meu caso,
[30:28 - 30:29] será o Windows,
[30:29 - 30:29] tá?
[30:29 - 30:31] Eu não vou clicar porque já está instalado,
[30:32 - 30:33] mas quando você baixar,
[30:33 - 30:35] vai aparecer o instalador,
[30:36 - 30:37] depois que ele baixar,
[30:37 - 30:38] você vai clicar em executar,
[30:38 - 30:39] e aí,
[30:39 - 30:40] você vai conseguir,
[30:41 - 30:42] é só,
[30:42 - 30:42] NEST,
[30:43 - 30:43] NEST,
[30:43 - 30:43] NEST,
[30:43 - 30:44] avançando,
[30:44 - 30:45] ele vai conseguir.
[30:48 - 30:50] Só uma questão importante para mim,
[30:50 - 30:52] olhei no Rubla e não tem a imersão lá,
[30:52 - 30:54] vai disponibilizar para nosso CSA?
[30:54 - 30:54] Sim,
[30:55 - 30:56] o galera que está,
[30:57 - 30:58] galera que é do Cloud Code Architect,
[30:59 - 31:02] vocês receberam um e-mail com o novo acesso da Rubla,
[31:02 - 31:04] da Hotmart.
[31:04 - 31:07] Eu migrei minha área de membros para a Hotmart, tá?
[31:07 - 31:08] Só para vocês saberem.
[31:08 - 31:09] Está mais completo lá,
[31:10 - 31:10] inclusive,
[31:10 - 31:12] já vou incluir o módulo do,
[31:13 - 31:15] o novo módulo de Codex Architect.
[31:16 - 31:17] Então,
[31:19 - 31:21] enfim,
[31:22 - 31:22] aí,
[31:22 - 31:23] ok,
[31:23 - 31:23] você,
[31:23 - 31:23] cara,
[31:23 - 31:26] você pode utilizar o antigravity e tudo,
[31:26 - 31:28] só que o antigravity nada mais é do,
[31:29 - 31:29] né,
[31:30 - 31:33] seria o equivalente a você usar o Cloud Code,
[31:33 - 31:33] vai,
[31:34 - 31:35] depende muito aí.
[31:35 - 31:35] Cara,
[31:35 - 31:36] faz o,
[31:36 - 31:37] você pode utilizar,
[31:37 - 31:38] os comandos são os mesmos,
[31:38 - 31:40] por trás de tudo isso que eu estou falando,
[31:40 - 31:41] vai rodar o Linux,
[31:41 - 31:42] certo?
[31:42 - 31:44] Que é a linguagem universal de desenvolvimento.
[31:45 - 31:45] Então,
[31:46 - 31:47] tudo isso aí a gente consegue utilizar.
[31:48 - 31:48] Ó,
[31:49 - 31:49] então,
[31:49 - 31:51] só para a gente continuar,
[31:51 - 31:52] quando você baixar,
[31:52 - 31:53] vai aparecer para você
[31:53 - 31:55] uma tela igual a essa.
[31:57 - 31:57] Beleza?
[31:58 - 31:59] Vai haver uma tela semelhante a essa aqui.
[31:59 - 32:01] e aí,
[32:01 - 32:04] para que você consiga rodar alguma coisa,
[32:04 - 32:05] você precisa abrir um projeto,
[32:06 - 32:06] tá?
[32:07 - 32:09] Você pode criar um projeto,
[32:10 - 32:11] que se você quiser,
[32:11 - 32:13] ou você pode usar o projeto que você já tem,
[32:14 - 32:15] no que você está desenvolvendo.
[32:15 - 32:16] Você vai clicar Open Folder,
[32:17 - 32:20] e você vai escolher o projeto que você quer utilizar.
[32:20 - 32:21] No meu caso aqui,
[32:21 - 32:22] eu vou criar um novo,
[32:23 - 32:25] vou chamar de imersão,
[32:25 - 32:27] underline,
[32:28 - 32:31] imersão agência,
[32:32 - 32:34] 20.06.
[32:35 - 32:35] Ok?
[32:35 - 32:37] Vou selecionar esse aqui.
[32:37 - 32:39] Ele abriu o projeto.
[32:40 - 32:41] Ele abriu o projeto aqui.
[32:42 - 32:42] Está vazio,
[32:42 - 32:43] não tem nenhum arquivo ainda.
[32:44 - 32:46] E agora,
[32:46 - 32:47] aproveitando,
[32:47 - 32:48] você vai
[32:48 - 32:50] lá no seu arquivo
[32:50 - 32:51] que você baixou,
[32:51 - 32:52] igual eu mostrei,
[32:52 - 32:53] lá onde encontra,
[32:54 - 32:55] lá no...
[32:55 - 32:56] Vou pegar aqui também.
[32:57 - 32:58] É que o meu está na área de trabalho
[32:58 - 33:00] que eu já tinha usado.
[33:01 - 33:02] Vou pegar ele aqui.
[33:05 - 33:07] Você vai pegar esse arquivo aqui,
[33:07 - 33:08] Files, imersão,
[33:08 - 33:10] igual você já tem.
[33:10 - 33:11] Eu vou
[33:11 - 33:13] copiar ele,
[33:14 - 33:15] colocar ele dentro
[33:15 - 33:17] lá do projeto
[33:17 - 33:17] que eu abri.
[33:19 - 33:20] Aqui,
[33:20 - 33:22] deixa eu ver onde eu coloquei.
[33:28 - 33:29] Aqui,
[33:29 - 33:30] imersão agência.
[33:31 - 33:31] Coloquei ele aqui
[33:31 - 33:32] e eu vou agora
[33:32 - 33:35] descompactar ele.
[33:36 - 33:36] Você provavelmente
[33:36 - 33:37] aí vai ter
[33:37 - 33:37] o Inrar
[33:37 - 33:39] ou algum outro,
[33:39 - 33:40] né?
[33:40 - 33:41] O que você já utiliza.
[33:42 - 33:42] Você vai clicar
[33:42 - 33:43] em extrair tudo
[33:43 - 33:45] e vai...
[33:45 - 33:47] Você pode colocar...
[33:47 - 33:49] Já estou dentro aqui,
[33:49 - 33:49] Files, imersão.
[33:49 - 33:50] Ele vai criar um diretório
[33:50 - 33:51] Files, imersão.
[33:51 - 33:52] Eu vou
[33:52 - 33:53] só trocar ele
[33:53 - 33:54] para a raiz.
[33:54 - 33:55] Ao invés de ser
[33:55 - 33:57] nesse que eu coloquei,
[33:58 - 33:59] voltar aqui,
[34:00 - 34:01] eu vou colocar
[34:01 - 34:01] na raiz
[34:01 - 34:02] do projeto.
[34:04 - 34:04] Ok?
[34:04 - 34:05] E extrair.
[34:06 - 34:07] Ele abriu aqui.
[34:07 - 34:08] se eu voltar lá
[34:08 - 34:08] no meu projeto
[34:08 - 34:09] do VS Code,
[34:09 - 34:10] os arquivos estão aqui,
[34:10 - 34:11] tá certo?
[34:12 - 34:13] Eu vou
[34:13 - 34:14] deletar o arquivo
[34:14 - 34:16] original zipado,
[34:16 - 34:16] não vamos mais
[34:16 - 34:17] usar ele.
[34:18 - 34:18] E aí,
[34:19 - 34:19] esse processo
[34:19 - 34:20] que a gente fez aqui,
[34:21 - 34:21] isso é só
[34:21 - 34:22] o preâmbulo, tá?
[34:23 - 34:24] Pode ficar tranquilo,
[34:24 - 34:24] a gente vai fazer tudo
[34:24 - 34:25] passo a passo depois.
[34:25 - 34:26] Porém,
[34:26 - 34:27] eu criei dois arquivos
[34:27 - 34:28] aqui que vão facilitar
[34:28 - 34:29] a nossa vida.
[34:30 - 34:30] Aqui,
[34:31 - 34:31] você vai...
[34:32 - 34:33] você pode usar
[34:33 - 34:34] o comando
[34:34 - 34:35] ctrl
[34:35 - 34:37] aspa única
[34:37 - 34:38] que ele vai abrir
[34:38 - 34:39] o terminal
[34:39 - 34:40] do VS Code.
[34:40 - 34:41] Ok?
[34:41 - 34:42] Lá no seu teclado,
[34:43 - 34:43] ctrl
[34:43 - 34:44] aspa única
[34:44 - 34:45] ou dupla,
[34:45 - 34:46] que é aquele
[34:46 - 34:47] sinal aqui.
[34:48 - 34:49] Você vai apertar
[34:49 - 34:49] uma vez,
[34:49 - 34:50] ele vai abrir
[34:50 - 34:52] o seu...
[34:52 - 34:53] aqui o seu...
[34:53 - 34:54] o seu terminal
[34:54 - 34:54] dentro
[34:54 - 34:56] do VS Code.
[34:57 - 34:57] Depois,
[34:58 - 34:58] se você tiver
[34:58 - 35:00] no Linux,
[35:00 - 35:01] você vai usar
[35:01 - 35:02] esse arquivo
[35:02 - 35:02] aqui.
[35:03 - 35:03] Se você tiver
[35:03 - 35:04] no Windows,
[35:04 - 35:05] no PowerShell,
[35:06 - 35:06] você vai utilizar
[35:06 - 35:08] esse arquivo
[35:08 - 35:08] aqui de cima,
[35:08 - 35:10] que tem esse símbolo
[35:10 - 35:11] aqui
[35:11 - 35:13] do PS1.
[35:14 - 35:15] Eu vou
[35:15 - 35:16] copiar
[35:16 - 35:17] aqui,
[35:17 - 35:17] cop,
[35:17 - 35:18] relative,
[35:18 - 35:19] path,
[35:20 - 35:20] eu vou
[35:20 - 35:21] colar ele aqui
[35:21 - 35:23] e, na verdade,
[35:23 - 35:24] aqui na frente
[35:24 - 35:25] eu vou colocar
[35:25 - 35:25] ponto,
[35:26 - 35:26] barra,
[35:27 - 35:27] tá?
[35:28 - 35:29] Quando você
[35:29 - 35:30] executar ele,
[35:30 - 35:31] ele vai
[35:31 - 35:32] abrir
[35:32 - 35:33] todos os sites
[35:33 - 35:33] que a gente
[35:33 - 35:34] vai precisar
[35:34 - 35:35] depois criar
[35:35 - 35:35] conta.
[35:36 - 35:36] Tá?
[35:36 - 35:36] Deixa eu ver
[35:36 - 35:37] se eu estou
[35:37 - 35:37] no PowerShell,
[35:37 - 35:38] ele abriu,
[35:38 - 35:38] só que ele abriu
[35:38 - 35:39] aqui, ó.
[35:40 - 35:41] Tá vendo?
[35:41 - 35:42] Eu vou fazer
[35:42 - 35:42] de novo
[35:42 - 35:43] para vocês
[35:43 - 35:43] verem
[35:43 - 35:43] ele abrindo.
[35:50 - 35:50] isso aqui
[35:50 - 35:51] para a gente
[35:51 - 35:52] esses sites
[35:52 - 35:53] aqui
[35:53 - 35:53] é onde
[35:53 - 35:54] você vai
[35:54 - 35:54] precisar
[35:54 - 35:54] criar
[35:54 - 35:55] conta.
[35:57 - 35:58] Vou
[35:58 - 35:59] dividir a tela
[35:59 - 35:59] para vocês
[35:59 - 36:00] poderem ver.
[36:06 - 36:06] Ó,
[36:06 - 36:07] você vai
[36:07 - 36:07] digitar
[36:07 - 36:08] igual eu mostrei,
[36:08 - 36:08] só apagar
[36:08 - 36:09] e fechar
[36:09 - 36:09] isso aqui,
[36:10 - 36:11] e aí
[36:11 - 36:11] quando você
[36:11 - 36:12] der Enter,
[36:13 - 36:13] ele vai
[36:13 - 36:13] abrir
[36:13 - 36:15] todos os links
[36:15 - 36:16] que a gente
[36:16 - 36:16] vai usar.
[36:18 - 36:19] Ok?
[36:19 - 36:20] Depois,
[36:20 - 36:21] você vai
[36:21 - 36:21] poder
[36:21 - 36:22] criar
[36:22 - 36:22] conta
[36:22 - 36:23] em cada um
[36:23 - 36:24] deles,
[36:24 - 36:25] e eu vou
[36:25 - 36:25] explicar o que
[36:25 - 36:26] cada um é.
[36:26 - 36:27] Mas deixa aí,
[36:27 - 36:28] por enquanto.
[36:30 - 36:31] Beleza?
[36:31 - 36:31] Deu para entender?
[36:31 - 36:32] Alguém ficou
[36:32 - 36:33] com alguma dúvida?
[36:40 - 36:40] Entendi
[36:40 - 36:41] sem dar.
[36:43 - 36:43] Oi?
[36:46 - 36:46] Entendi
[36:46 - 36:47] tudo
[36:47 - 36:47] sem dar.
[36:47 - 36:48] Entendi,
[36:48 - 36:48] entendi.
[36:49 - 36:50] Fala,
[36:50 - 36:50] Renatão,
[36:50 - 36:51] como é que você
[36:51 - 36:51] está,
[36:51 - 36:51] velho?
[36:52 - 36:53] Tu vai
[36:53 - 36:54] repetir o processo
[36:54 - 36:55] da pasta
[36:55 - 36:56] que tu adicionou
[36:56 - 36:57] no início?
[36:58 - 36:58] Você fala
[36:58 - 36:59] do arquivo
[36:59 - 37:00] zip?
[37:01 - 37:01] Isso,
[37:01 - 37:02] para colocar
[37:02 - 37:03] eu tenho
[37:03 - 37:04] uma pergunta,
[37:04 - 37:05] desculpa.
[37:05 - 37:06] Você faz
[37:06 - 37:07] que você
[37:07 - 37:09] postou
[37:09 - 37:10] o
[37:10 - 37:13] documento
[37:13 - 37:13] com
[37:13 - 37:14] os links,
[37:14 - 37:15] você faz
[37:15 - 37:15] dentro
[37:15 - 37:16] de
[37:16 - 37:18] VS Code?
[37:19 - 37:19] Como faz?
[37:20 - 37:20] Que não
[37:20 - 37:21] entendi.
[37:22 - 37:22] Você não
[37:22 - 37:23] entendeu
[37:23 - 37:24] os documentos
[37:24 - 37:24] ou como
[37:24 - 37:25] baixar o
[37:25 - 37:25] VS Code?
[37:26 - 37:26] Não,
[37:26 - 37:26] não,
[37:26 - 37:26] não,
[37:26 - 37:27] não.
[37:27 - 37:28] VS Code
[37:28 - 37:29] eu tenho,
[37:29 - 37:29] sim?
[37:30 - 37:31] Estou
[37:31 - 37:31] procurando
[37:31 - 37:32] agora
[37:32 - 37:33] os
[37:33 - 37:33] files,
[37:34 - 37:34] você
[37:34 - 37:36] posou
[37:36 - 37:37] dentro
[37:37 - 37:38] da
[37:38 - 37:38] carpeta
[37:38 - 37:39] de
[37:39 - 37:41] VS Code
[37:41 - 37:42] ou de
[37:42 - 37:42] Cloud
[37:42 - 37:43] Code?
[37:43 - 37:44] Eu não
[37:44 - 37:45] entendi.
[37:46 - 37:46] Tá,
[37:47 - 37:47] eu coloquei
[37:47 - 37:48] dentro do
[37:48 - 37:49] VS Code,
[37:49 - 37:49] dentro do
[37:49 - 37:50] diretório,
[37:50 - 37:50] da pasta.
[37:51 - 37:51] Pode ser?
[37:53 - 37:54] sim,
[37:54 - 37:54] sim,
[37:54 - 37:54] sim,
[37:54 - 37:54] sim,
[37:54 - 37:54] sim,
[37:54 - 37:56] entendi,
[37:56 - 37:56] entendi agora.
[37:58 - 37:59] Dentro da pasta
[37:59 - 38:00] e a pasta
[38:00 - 38:01] tem os links.
[38:02 - 38:03] Tá sem áudio,
[38:03 - 38:03] Bruno,
[38:03 - 38:04] você tá sem áudio.
[38:09 - 38:09] Voltou?
[38:10 - 38:11] Ah, sim, sim,
[38:11 - 38:12] voltou, voltou.
[38:13 - 38:13] Obrigada.
[38:13 - 38:15] Então, vou só refazer
[38:15 - 38:16] para ficar claro
[38:16 - 38:17] caso alguém tenha
[38:17 - 38:19] perdido aqui.
[38:20 - 38:20] Eu vou,
[38:20 - 38:21] deixa eu abrir o chat
[38:21 - 38:22] aqui para ver se eu consigo
[38:22 - 38:23] mandar os arquivos
[38:23 - 38:24] diretamente
[38:24 - 38:25] para vocês.
[38:27 - 38:28] Ele não permite
[38:28 - 38:29] aqui anexar.
[38:31 - 38:32] Eu vou,
[38:32 - 38:33] eu vou fazer o seguinte,
[38:33 - 38:34] eu vou colocar ele no link
[38:34 - 38:35] do Drive
[38:35 - 38:36] e aí fica mais fácil
[38:36 - 38:36] para vocês.
[38:37 - 38:38] Aí basta você
[38:38 - 38:39] baixar direto
[38:39 - 38:40] do link.
[38:42 - 38:42] Caso alguém
[38:42 - 38:43] tenha ficado
[38:43 - 38:44] com alguma dificuldade
[38:44 - 38:44] nessa parte.
[38:45 - 38:45] Vou pegar aqui
[38:45 - 38:46] só o meu Drive.
[38:48 - 38:48] Fazer o upload
[38:48 - 38:50] dos arquivos.
[38:54 - 38:55] Uma pergunta,
[38:55 - 38:56] Bruno.
[38:57 - 38:57] Pode falar.
[38:58 - 38:59] Não vai destruir
[38:59 - 39:00] nada dos projetos
[39:00 - 39:01] que já existem
[39:01 - 39:02] instalados dentro
[39:02 - 39:03] do VS Code
[39:03 - 39:03] e do Cloud
[39:03 - 39:04] que já estou usando, né?
[39:06 - 39:06] Não.
[39:06 - 39:07] Basta que você,
[39:08 - 39:09] para você garantir
[39:09 - 39:11] basta você...
[39:11 - 39:12] Pode falar?
[39:12 - 39:13] Ou dizer que ele
[39:13 - 39:15] não estrague nada, né?
[39:15 - 39:16] Coisas assim.
[39:17 - 39:17] Não, não.
[39:18 - 39:18] Assim,
[39:19 - 39:19] a única forma
[39:19 - 39:20] de você prejudicar
[39:20 - 39:21] é você,
[39:21 - 39:22] se você abrir
[39:22 - 39:23] o seu próprio projeto,
[39:24 - 39:24] ele,
[39:25 - 39:25] mesmo assim,
[39:25 - 39:26] ele não tem nada
[39:26 - 39:27] que apaga nada.
[39:28 - 39:29] Ele não pode
[39:29 - 39:29] ficar tranquilo.
[39:30 - 39:31] Se você quiser
[39:31 - 39:32] ter certeza
[39:32 - 39:33] que não vai ter problema,
[39:33 - 39:34] você cria um novo,
[39:34 - 39:35] uma nova pasta,
[39:35 - 39:36] um novo diretório.
[39:39 - 39:48] estou fazendo
[39:48 - 39:49] upload da pasta aqui
[39:49 - 39:50] e vou mandar para vocês.
[39:50 - 40:20] ele puxou os arquivos.
[40:20 - 40:48] vou mandar aí no chat.
[40:48 - 41:13] Eu tenho que mandar os arquivos
[41:13 - 41:14] dentro da pasta
[41:14 - 41:16] depois que a gente descompacta
[41:16 - 41:17] ou dentro da pasta
[41:17 - 41:19] lá na pasta
[41:19 - 41:19] que a gente criou
[41:19 - 41:20] no VS Code?
[41:21 - 41:21] Isso,
[41:21 - 41:21] você coloca dentro
[41:21 - 41:22] do seu projeto.
[41:23 - 41:24] Mas fora da pasta?
[41:25 - 41:26] Pode ser dentro,
[41:26 - 41:27] não tem problema.
[41:27 - 41:27] Tá,
[41:28 - 41:40] mandei o link aí.
[41:40 - 41:45] Quando vocês baixam,
[41:45 - 41:45] todo mundo colocar
[41:45 - 41:46] na mesma pasta,
[41:48 - 41:50] só para ver,
[41:50 - 41:51] vou fazer aqui,
[41:51 - 41:52] mandei o link,
[41:52 - 41:53] clica no link,
[41:53 - 41:54] ele vai abrir isso aqui,
[41:55 - 41:56] certo?
[41:56 - 42:00] Você vai marcar os três arquivos,
[42:01 - 42:02] vai clicar aqui nesse botão,
[42:03 - 42:03] baixar.
[42:03 - 42:13] preparando aqui.
[42:13 - 42:14] Está preparando aqui.
[42:15 - 42:15] Bom que está rápido.
[42:23 - 42:24] Ele baixou,
[42:25 - 42:26] ele baixou um arquivo zipado,
[42:27 - 42:28] significa que ele está compactado.
[42:29 - 42:30] Ele baixou aqui.
[42:31 - 42:32] Aí,
[42:32 - 42:33] eu posso,
[42:33 - 42:34] aqui está o diretório
[42:34 - 42:36] que eu tinha criado.
[42:36 - 42:37] Diretório,
[42:37 - 42:37] só para ser,
[42:37 - 42:38] diretório é igual
[42:38 - 42:39] pasta de arquivos.
[42:40 - 42:41] Eu posso,
[42:41 - 42:42] simplesmente,
[42:43 - 42:44] copiar
[42:44 - 42:45] esse arquivo.
[42:46 - 42:47] Tem outras formas de fazer,
[42:47 - 42:47] mas só para vocês entenderem.
[42:48 - 42:48] Colei,
[42:49 - 42:50] dentro do diretório
[42:50 - 42:50] da pasta
[42:50 - 42:51] que eu tinha acabado de criar.
[42:52 - 42:52] Aqui eu vou,
[42:52 - 42:53] botão direito,
[42:54 - 42:55] extrair tudo.
[42:57 - 42:57] E,
[42:57 - 42:59] eu posso colar diretamente,
[42:59 - 43:00] deixar nesse arquivo
[43:00 - 43:00] que ele colocou,
[43:01 - 43:01] só que,
[43:01 - 43:03] a única coisa que eu fiz de diferente
[43:03 - 43:03] foi,
[43:04 - 43:06] eu quis colocar uma pasta antes,
[43:06 - 43:07] quis colocar aqui,
[43:07 - 43:07] ó.
[43:08 - 43:08] E aí,
[43:08 - 43:09] selecionar.
[43:11 - 43:11] E aí,
[43:11 - 43:12] extrair.
[43:12 - 43:13] Vou substituir,
[43:13 - 43:16] porque os arquivos,
[43:18 - 43:19] eu vou substituir,
[43:19 - 43:20] porque já tinha,
[43:20 - 43:21] já estava na minha pasta.
[43:22 - 43:22] Isso aí,
[43:22 - 43:22] pronto.
[43:23 - 43:24] Depois,
[43:24 - 43:25] basta apagar o arquivo,
[43:26 - 43:27] o arquivo zipado,
[43:27 - 43:28] diretório é a pasta zipada.
[43:29 - 43:31] Quando você voltar lá no VS Code,
[43:32 - 43:34] se você tiver dentro do arquivo,
[43:34 - 43:35] do projeto que você criou,
[43:36 - 43:36] né,
[43:36 - 43:37] que eu mostrei ali criando,
[43:38 - 43:39] você vai ver os três arquivos
[43:39 - 43:40] aparecendo assim.
[43:42 - 43:44] E quando você ver esses arquivos,
[43:44 - 43:45] você vai,
[43:47 - 43:48] você vai aqui
[43:48 - 43:50] usar o comando
[43:50 - 43:51] ctrl,
[43:51 - 43:52] aspas duplas,
[43:53 - 43:54] uma vez,
[43:54 - 43:54] ele abre
[43:54 - 43:56] PowerShell.
[43:56 - 43:57] Se você tiver
[43:57 - 43:59] no Linux
[43:59 - 44:00] ou WSL,
[44:01 - 44:02] vai aparecer assim
[44:02 - 44:03] para você,
[44:03 - 44:04] diferente,
[44:04 - 44:04] um pouco.
[44:05 - 44:06] E aí,
[44:06 - 44:06] os dois,
[44:07 - 44:08] das duas formas,
[44:08 - 44:08] funciona.
[44:09 - 44:10] Das duas formas,
[44:10 - 44:11] você pode,
[44:11 - 44:12] para você não precisar escrever,
[44:13 - 44:14] você pega aqui
[44:14 - 44:14] copy
[44:14 - 44:16] relative path,
[44:16 - 44:18] cola.
[44:20 - 44:21] Aqui foi,
[44:21 - 44:22] na verdade,
[44:22 - 44:23] eu peguei isso aqui,
[44:23 - 44:23] esse aqui é o sh.
[44:24 - 44:24] O sh,
[44:24 - 44:25] ponto sh,
[44:25 - 44:26] é para Linux.
[44:26 - 44:26] Então,
[44:27 - 44:27] eu vou vir aqui,
[44:29 - 44:30] ponto barra,
[44:31 - 44:32] e se você utilizar
[44:32 - 44:33] PowerShell
[44:33 - 44:34] ou Windows,
[44:34 - 44:35] você vai copiar
[44:35 - 44:37] esse aqui,
[44:37 - 44:38] que tem o símbolo azul,
[44:39 - 44:39] ps1.
[44:40 - 44:40] e aí,
[44:40 - 44:41] você vai colar,
[44:43 - 44:45] ponto barra,
[44:45 - 44:46] qualquer um dos dois
[44:46 - 44:48] que você apertar,
[44:49 - 44:50] ele vai abrir
[44:50 - 44:51] as cinco,
[44:52 - 44:53] as cinco janelas.
[44:54 - 44:54] Ó,
[44:54 - 44:55] vou apertar aqui.
[45:01 - 45:02] Ele abriu,
[45:02 - 45:03] automaticamente,
[45:03 - 45:04] todas as cinco janelas.
[45:07 - 45:08] isso aqui,
[45:08 - 45:09] eu vou falar depois
[45:09 - 45:10] o que cada uma é.
[45:11 - 45:13] Vou fechar aqui só.
[45:14 - 45:16] Vou dar aí só cinco minutos
[45:16 - 45:18] para vocês fazerem isso.
[45:18 - 45:19] Eu vou no banheiro rapidinho.
[45:21 - 45:22] E aí,
[45:22 - 45:23] vocês vão fazendo isso
[45:23 - 45:24] para a gente voltar
[45:24 - 45:26] e continuar
[45:26 - 45:28] primeiramente falando
[45:28 - 45:29] sobre os conteúdos
[45:29 - 45:31] teóricos aqui.
[45:32 - 45:33] A gente vai falar
[45:33 - 45:34] sobre ponto cloud,
[45:34 - 45:35] skills,
[45:35 - 45:35] agents,
[45:36 - 45:37] primeiramente
[45:37 - 45:38] conteúdo teórico.
[45:38 - 45:39] Mas deixa lá
[45:39 - 45:39] enquanto isso.
[45:40 - 45:41] Tá?
[45:41 - 45:42] Já volto,
[45:42 - 45:42] rapidão.
[45:44 - 45:45] Quem tiver dúvida aí,
[45:45 - 45:46] pode mandar nos comentários também.
[45:46 - 45:57] Oi.
[46:04 - 46:05] Oi.
[46:05 - 46:05] Oi.
[46:05 - 46:05] Oi.
[46:13 - 46:15] Oi.
[46:15 - 46:15] Oi.
[46:16 - 46:17] Oi.
[46:46 - 46:47] Oi.
[47:16 - 47:17] Oi.
[47:46 - 48:12] ...
[48:12 - 48:15] Voltei. Todo mundo conseguiu? Podemos seguir?
[48:16 - 48:28] Eu vou colocar na abertura do SH, por favor. Copy relativo PATH, depois faz o quê?
[48:30 - 48:34] Já vou voltar ali. Deixa eu só organizar minhas telas aqui.
[48:46 - 48:50] Deixa eu só organizar minhas telas.
[48:50 - 48:54] Deixa eu só organizar minhas telas.
[48:54 - 48:56] Deixa eu usar minhas telas.
[48:56 - 48:59] Deixa eu usar minhas telas.
[48:59 - 49:00] Deixa eu usar minhas telas.
[49:00 - 49:02] Deixa eu usar minhas telas.
[49:02 - 49:05] Deixa eu usar minhas telas.
[49:05 - 49:06] Deixa eu usar minhas telas.
[49:06 - 49:08] Deixa eu usar minhas telas.
[49:08 - 49:11] Olha.
[49:11 - 49:20] Na última parte...
[49:20 - 49:24] O que eu falei do Relativo PATH é só para você pegar o nome do arquivo.
[49:24 - 49:37] Aqui é o lado do WSL ou Linux.
[49:37 - 49:39] E aqui é o lado do PowerShell.
[49:39 - 49:45] O arquivo que você utiliza no PowerShell é o que é o final .ps1.
[49:45 - 49:55] E aí, aqui, Copy Relativo PATH, que ele pega só o nome, tá?
[49:55 - 49:57] E aí você cola.
[49:57 - 50:02] Depois você volta lá no começo, ponto barra, e aí você pode dar Enter.
[50:02 - 50:05] Ele vai abrir os links lá que eu mostrei.
[50:05 - 50:10] E a mesma coisa para o Linux.
[50:10 - 50:14] Só que o final do Linux é .sh, ponto barra.
[50:14 - 50:17] E aí, com isso, ele vai abrir todos os sites.
[50:17 - 50:25] Isso vai servir para você, depois, criar suas contas.
[50:25 - 50:32] Aqui, para você ser a conta do servidor, criar a conta do banco de dados, tudo isso.
[50:32 - 50:34] Bruno, para que serve tudo isso?
[50:34 - 50:37] Para você criar uma solução profissional que você pode utilizar tanto para você quanto
[50:37 - 50:40] para você vender para outras pessoas, certo?
[50:40 - 50:42] Para os dados, cache.
[50:42 - 50:44] Eu estou no VSCode no Mac.
[50:44 - 50:49] Eu fiz aqui o procedimento, abri e fiz o ponto barra nesse .sh, é esse?
[50:49 - 50:55] .sh, você está no Mac e você provavelmente é Linux.
[50:55 - 50:58] Então, você é esse aí.
[50:58 - 50:59] Funcionou para você?
[50:59 - 51:00] Ainda não.
[51:00 - 51:03] Você tem que colocar o ponto barra na frente do nome.
[51:03 - 51:04] Perfeito.
[51:04 - 51:08] Mas ele deu aqui um Mission Demide.
[51:08 - 51:10] Exatamente, para mim deu a mesma coisa.
[51:10 - 51:18] Eu copiei para o diretório, criei uma pasta, executei consulto, permissão de root e deu permissão negada.
[51:18 - 51:19] Ah, você colocou.
[51:19 - 51:20] Ah, tá.
[51:20 - 51:22] Pediram a senha para vocês, não foi?
[51:22 - 51:30] É, mas eu informei minha senha, entrei consulto e mesmo assim deu permissão negada para instalar o OpenStacks URS.
[51:30 - 51:31] Tá.
[51:31 - 51:34] Você é o seguinte, você está dentro do VSCode?
[51:34 - 51:36] Estou dentro do VSCode.
[51:36 - 51:40] Você tem que fazer o seguinte, você fecha o seu VSCode.
[51:40 - 51:42] Beleza?
[51:42 - 51:43] Beleza?
[51:43 - 51:45] Beleza, vou seguir.
[51:45 - 51:48] Aí você vai no ícone do VSCode.
[51:48 - 51:50] Aqui, cadê?
[51:50 - 51:52] O meu está aqui, ó.
[51:52 - 51:54] Do seu navegador, aí do seu...
[51:54 - 51:56] Da sua tela, tá?
[51:56 - 51:57] A área de trabalho.
[51:57 - 51:59] Você vai clicar com o botão direito.
[51:59 - 52:11] E aí você vai executar como administrador.
[52:11 - 52:19] O Guilherme mandou um comando no chat que também, pra quem tem informação negada, roda.
[52:19 - 52:25] Ó, e aí você vai clicar em Trust, Folder and Continue.
[52:25 - 52:26] Mesma coisa aqui.
[52:26 - 52:27] Ok.
[52:27 - 52:31] Agora você está com permissão de administrador dentro do VSCode.
[52:31 - 52:35] Quando ele pedir a senha e você colocar a sua senha, ele vai aprovar.
[52:37 - 52:40] É, no caso do Mac, eu não tenho essa opção aí.
[52:40 - 52:47] Só que quando eu abri o arquivo, o projeto, ele me perguntou se era Trust.
[52:47 - 52:51] Eu marquei que sim, mas parece que não funcionou.
[52:51 - 52:52] Tá.
[52:52 - 52:56] Eu vou compilar os links e mandar pra vocês aí direto.
[52:56 - 52:59] Bruno, dá pra mandar no chat?
[52:59 - 53:00] Vou mandar.
[53:00 - 53:02] É exatamente isso que eu ia fazer.
[53:02 - 53:05] Ponto aqui, barra.
[53:05 - 53:06] Você pode fazer o seguinte, ó.
[53:06 - 53:08] Ponto barra, ele já completa.
[53:08 - 53:10] Aqui ele puxou o PS1, tá certo.
[53:10 - 53:11] Ops.
[53:11 - 53:12] Deixa eu ver se ele vai rodar aqui.
[53:12 - 53:13] Rodou.
[53:13 - 53:14] Então...
[53:14 - 53:16] Aqui...
[53:16 - 53:17] Ok.
[53:17 - 53:19] Vou mandar aí pra vocês.
[53:19 - 53:20] Aqui o VSCode, né?
[53:20 - 53:21] Que vocês já têm.
[53:32 - 53:34] Deixa eu ver esse cara daqui.
[53:34 - 53:36] Fica mais limpo.
[53:36 - 53:37] Tô mandando aí no...
[53:37 - 53:51] Tô mandando aí no...
[53:51 - 54:06] Bruno, o Clevers acabou de mandar ali no chat o link de todos eles.
[54:06 - 54:07] Boa.
[54:07 - 54:08] Boa.
[54:08 - 54:11] É isso, o Pabase, o Obstache, o Flyo, o Cloud Code.
[54:11 - 54:15] Tem a Versa, o GitHub, o Eleven Labs, o Zend, o...
[54:15 - 54:16] E a plataforma do OpenAI.
[54:16 - 54:17] É isso, né?
[54:17 - 54:18] Isso, correto.
[54:18 - 54:19] Exatamente.
[54:19 - 54:20] Ele mandou todos, ó.
[54:20 - 54:21] Boa.
[54:21 - 54:22] Perfeito.
[54:22 - 54:25] Aí vocês podem deixar isso aqui stand-by por enquanto.
[54:25 - 54:29] E pra que a gente possa seguir.
[54:29 - 54:31] Então vamos lá, galera.
[54:31 - 54:33] Continuando aqui.
[54:33 - 54:38] Como é que faz pra abrir todas as pastas de uma vez na internet que eu não consegui?
[54:38 - 54:40] Só uma por uma.
[54:40 - 54:43] Então, é porque você tem que executar o arquivo.
[54:43 - 54:44] Você tá usando o Mac?
[54:44 - 54:46] Não, no Windows.
[54:46 - 54:49] Eu executei o arquivo, abriu a lista com todas as...
[54:49 - 54:51] As LANPs, né?
[54:51 - 54:55] Os links, mas eu não consigo abrir direto pro navegador.
[54:55 - 54:58] Mas você conseguiu executar o arquivo?
[54:58 - 55:00] Sim, executei.
[55:00 - 55:03] No VS Code apareceu todos os links lá.
[55:05 - 55:06] Esquisito.
[55:06 - 55:09] Você tá usando PowerShell ou WSL?
[55:10 - 55:11] PowerShell.
[55:12 - 55:15] Você tem WSL instalado ou você não sabe?
[55:15 - 55:17] Eu acredito que não.
[55:17 - 55:19] Não sei também se tem instalado.
[55:20 - 55:21] Tá, Lef.
[55:21 - 55:23] Pede diretamente pro Cloud executar.
[55:23 - 55:26] Executa esse arquivo na pasta tal e ele abre tudo pra você.
[55:26 - 55:30] Pá, se você quiser abrir pra ele...
[55:30 - 55:32] Eu posso abrir uma por uma também aqui, não tem problema.
[55:32 - 55:33] Tá.
[55:33 - 55:35] Pensei que era só um comando pra ser mais fácil, tá bom?
[55:35 - 55:36] É, isso aí, exatamente.
[55:36 - 55:40] Ele é só um comando pra abrir, pra depois você conseguir...
[55:40 - 55:41] Cria conta, fecha.
[55:41 - 55:42] Cria conta e tal.
[55:43 - 55:49] Então, aí aqui, esse guia, ele também já tá disponível pra vocês aí.
[55:49 - 55:53] Eu vou atualizar o arquivo...
[55:53 - 55:56] Na verdade, todos já conseguiram baixar lá.
[55:56 - 56:03] Também eu tinha colocado dentro do negócio lá que eu mandei pra vocês, lá dentro da Hotmart da Ruba.
[56:03 - 56:06] Tem também o arquivo de... o PDF, tá?
[56:06 - 56:08] Que é esse arquivo aqui.
[56:09 - 56:10] Ok?
[56:10 - 56:14] Aqui você tem todos os comandos que a gente vai utilizar também.
[56:15 - 56:17] Todos os comandos centralizados aqui.
[56:17 - 56:18] Ok?
[56:18 - 56:20] Vai ser Ctrl+C, Ctrl+V.
[56:20 - 56:23] Mas muitos deles, o próprio Cloud vai executar pra gente.
[56:23 - 56:27] A gente, no máximo, só vai precisar baixar o WSL.
[56:27 - 56:29] Caso quem não tenha, no Windows...
[56:29 - 56:32] Na verdade, ele já tá pré-instalado pra vocês, se você tem o Windows.
[56:32 - 56:34] Só que aí você tem só que ativar.
[56:34 - 56:36] Você vai criar uma senha lá de administrador.
[56:37 - 56:39] E aí, aqui...
[56:39 - 56:41] Aqui depois, deixa eu ver...
[56:41 - 56:42] Que não vai precisar.
[56:42 - 56:43] Mas vamos lá.
[56:43 - 56:45] Vamos primeiramente falar da parte teórica.
[56:45 - 56:48] Pra depois a gente ir pra essa parte prática.
[56:48 - 56:49] Então, vamos lá.
[56:49 - 56:52] Vou começar a tocar o barco aqui.
[56:55 - 56:57] Deixa eu só puxar aqui.
[57:01 - 57:02] Ok.
[57:02 - 57:04] Renatão, você vai aprovando aí, caso alguém peça pra entrar.
[57:04 - 57:05] Demorou?
[57:06 - 57:07] Se você tiver ainda aí na...
[57:14 - 57:16] Acho que não sei se o Renatão tá.
[57:16 - 57:17] Ah, ele tá sim.
[57:17 - 57:18] Renatão, você tá mutado.
[57:18 - 57:19] Não sei se você respondeu.
[57:19 - 57:22] Mas aí, se alguém pedir pra entrar, você libera por gentileza.
[57:25 - 57:26] Então, vamos lá.
[57:26 - 57:27] Imersão.
[57:27 - 57:28] Nosso foco aqui é:
[57:28 - 57:33] construa uma agência de tráfego pago que trabalha sozinha 24 horas, 7 dias na semana.
[57:33 - 57:34] Tá?
[57:34 - 57:36] A gente vai conseguir fazer isso aqui.
[57:36 - 57:41] São times de agentes que hoje, pra gente focar no que a gente quer fazer,
[57:41 - 57:45] nós vamos construir um time de criação de campanha,
[57:45 - 57:50] um time de monitoramento de performance das métricas e um time de edição.
[57:51 - 57:55] Esses times podem rodar pra diversos clientes.
[57:55 - 57:57] E a gente vai ver como fazer isso.
[57:57 - 57:58] Então, vamos lá.
[57:58 - 58:02] Só que a gente tem que entender isso aqui, pra você conseguir, de fato, concluir.
[58:03 - 58:06] Aqui, você pode...
[58:08 - 58:10] Tá, vou começar aqui e depois a gente vai pra lá.
[58:11 - 58:14] Aqui, vou começar falando sobre Cloud Code.
[58:15 - 58:18] Que a gente, na verdade, né, enfim, eu já falei disso aqui, tá?
[58:18 - 58:23] Depois, quem quiser saber, eu sou arquiteto de software há 10 anos, mais ou menos aí,
[58:23 - 58:25] dentre, né, que eu já fui desenvolvedor, programador.
[58:26 - 58:28] Eu sou Cloud Certificate Architect.
[58:28 - 58:32] Eu sou o único do Brasil que fala de Cloud Code que tem esse certificado,
[58:32 - 58:34] que é da própria Antropic.
[58:34 - 58:36] É o único certificado oficial da Antropic.
[58:36 - 58:39] Além disso, a minha empresa, ela é Tropic Partner.
[58:40 - 58:45] Ou seja, no nome correto, é Antropic Partner Network.
[58:45 - 58:49] Que são empresas no mundo todo que fazem parte do ecossistema da Antropic.
[58:50 - 58:53] MetaTech Provider, tem um brother aí que também é.
[58:53 - 58:56] Faz parte também do programa Google for Startups.
[58:56 - 59:01] E também faço pós-graduação na PUC, finalizando mês 10 agora.
[59:01 - 59:04] Sobre arquitetura de software.
[59:04 - 59:08] Arquitetura de software, cyber security e também data science.
[59:09 - 59:12] E tenho 12 produtos meus em produção.
[59:12 - 59:14] O que significa em produção?
[59:14 - 59:17] São produtos que são disponíveis pro mercado.
[59:17 - 59:20] Que as pessoas podem acessar, comprar assinatura.
[59:20 - 59:25] Enfim, que são de fato produtos que são vendidos e comercializados.
[59:25 - 59:29] E por isso que eu tenho a autoridade pra falar desse assunto.
[59:29 - 59:30] De desenvolvimento.
[59:30 - 59:35] Que eu não sou nem só um dev técnico que só sabe da função específica.
[59:35 - 59:41] Mas também sou um empresário que desenvolve minhas próprias soluções.
[59:42 - 59:45] Então, tem esse lado mais de business, né?
[59:45 - 59:46] Então, ok.
[59:46 - 59:47] Seguindo.
[59:47 - 59:49] O que a gente vai construir hoje?
[59:49 - 59:51] Uma agência de tráfego 100% automática.
[59:51 - 59:58] Os agentes fazem o trabalho e você opera o painel aqui no sentido de, se você quiser deixar eles no automático, você pode.
[59:58 - 01:00:08] Mas, se você quiser também comandar, gerenciar, saber ali, monitorar o que eles estão fazendo, você vai poder também pelo painel.
[01:00:08 - 01:00:10] Então, eles criam, monitoram e otimizam.
[01:00:10 - 01:00:12] É o ciclo da gestão de tráfego.
[01:00:12 - 01:00:17] Pra você ter campanhas que vão vender, que vão gerar resultado pra você.
[01:00:17 - 01:00:23] Aí, não sei se o Renato respondeu.
[01:00:23 - 01:00:26] Deixa eu puxar aqui, só pra ver se alguém pediram pra entrar.
[01:00:34 - 01:00:35] Tá, vou deixar aqui aberto.
[01:00:35 - 01:00:37] Se pedir, eu libero.
[01:00:38 - 01:00:39] Então, ok.
[01:00:39 - 01:00:40] Seguindo.
[01:00:40 - 01:00:45] São quatro etapas que nós vamos falar hoje.
[01:00:45 - 01:00:46] Primeiramente, cloud code.
[01:00:46 - 01:00:48] Depois, vamos falar sobre stack.
[01:00:48 - 01:00:50] Pra quem não sabe, stack é tipo um...
[01:00:50 - 01:00:57] É como se fosse o plano de tecnologias que a gente vai utilizar.
[01:00:57 - 01:01:03] Tanto de... pode ser linguagem de programação, pode ser as tecnologias para desenvolvimento local, tá?
[01:01:03 - 01:01:11] Então, o famoso local host e também as tecnologias e soluções que a gente vai utilizar pra colocar o nosso produto no mercado.
[01:01:12 - 01:01:18] Depois, vamos falar da agência 24 horas e um passo a mais quem quiser depois no final.
[01:01:18 - 01:01:20] Então, cloud code.
[01:01:20 - 01:01:23] Ele é um agente no sentido de... no sentido técnico.
[01:01:23 - 01:01:26] Essa palavra agente, hoje em dia, ela é muito discutida.
[01:01:26 - 01:01:27] O sentido real dela.
[01:01:27 - 01:01:30] Mas a gente pode considerar agente é uma entidade.
[01:01:30 - 01:01:32] E aqui a gente, né?
[01:01:32 - 01:01:34] Chamando a inteligência artificial.
[01:01:34 - 01:01:37] Que atua na realização de alguma tarefa.
[01:01:37 - 01:01:39] De alguma ação.
[01:01:39 - 01:01:41] Então, é um agente.
[01:01:41 - 01:01:45] É diferente de uma IA de...
[01:01:45 - 01:01:47] Uma IA de chat.
[01:01:47 - 01:01:48] Que você conversa com ela.
[01:01:48 - 01:01:49] Ele não é um agente.
[01:01:49 - 01:01:50] Uma IA de...
[01:01:50 - 01:01:53] Quando você tá falando com ela lá no chat, ela não é um agente.
[01:01:53 - 01:01:57] O agente, ele se torna um agente quando ele executa alguma ação.
[01:01:57 - 01:01:59] Seja externa ou na sua própria máquina.
[01:02:00 - 01:02:02] Então, continuando.
[01:02:02 - 01:02:05] Quem tiver qualquer dúvida, é só levantar a mão aí também, tá?
[01:02:06 - 01:02:07] Cloud code.
[01:02:07 - 01:02:08] Ele não é autocomplete.
[01:02:08 - 01:02:09] Ele é um agente.
[01:02:09 - 01:02:11] O agente escreve a intenção.
[01:02:11 - 01:02:12] Ele lê projeto.
[01:02:12 - 01:02:13] Escreve e roda.
[01:02:13 - 01:02:15] Ele realiza ações.
[01:02:15 - 01:02:17] Aqui, você tem que entender.
[01:02:17 - 01:02:19] Se você é programador, tá?
[01:02:19 - 01:02:22] Muito programador tem alguns mais antigos.
[01:02:22 - 01:02:28] Tem uma certa resistência no sentido do desenvolvimento agente.
[01:02:28 - 01:02:30] Então, quando você...
[01:02:30 - 01:02:36] Quando você começa a usar o desenvolvimento agente, que é usar as IAs para codar.
[01:02:36 - 01:02:38] Para você codar é gerar código.
[01:02:38 - 01:02:41] Você sai do papel de Dev Junior.
[01:02:41 - 01:02:44] Que é o cara lá que cria código, testa e tal.
[01:02:44 - 01:02:46] E você passa a ter a visão de arquiteto de software.
[01:02:46 - 01:02:50] Que é o cara que planeja o que precisa ser feito e que tem que entender de soluções.
[01:02:50 - 01:02:52] Para que aquilo se torne realidade.
[01:02:52 - 01:02:58] Que saia daquela tela de código e passe a se tornar um produto comercializado.
[01:02:58 - 01:02:59] Tá?
[01:02:59 - 01:03:03] Ou também o engenheiro, que vai ter uma visão um pouco mais técnica ainda.
[01:03:03 - 01:03:05] Não tanto de negócio, né?
[01:03:05 - 01:03:13] E para a gente entender falando aqui do Cloud, da Anthropic.
[01:03:13 - 01:03:15] Ela tem três principais modelos.
[01:03:15 - 01:03:17] Recentemente, vocês ficaram sabendo do Fable.
[01:03:17 - 01:03:19] Que é a versão com guard rail.
[01:03:19 - 01:03:21] Que é com travas de segurança.
[01:03:21 - 01:03:23] Do Mythos.
[01:03:23 - 01:03:25] Que é um novo sistema.
[01:03:25 - 01:03:28] Uma nova família, melhor dizendo, de modelos.
[01:03:28 - 01:03:30] O Mythos, ele é...
[01:03:30 - 01:03:31] Ele foi a Anthropic.
[01:03:31 - 01:03:34] Embora a Anthropic não tenha revelado como que ele foi criado.
[01:03:34 - 01:03:41] Mas ele tem uma especialização muito focada em...
[01:03:41 - 01:03:44] Muito superior em soluções de problemas lógicos.
[01:03:44 - 01:03:46] E também em cibersegurança.
[01:03:46 - 01:03:52] Tanto que o governo americano, ele barrou, né?
[01:03:52 - 01:03:55] Vocês ficaram sabendo que ele barrou o modelo Fable.
[01:03:55 - 01:03:57] Que é, como eu falei, é igual ao modelo Mythos.
[01:03:57 - 01:03:59] Só que com medida de segurança.
[01:03:59 - 01:04:02] Porque a galera da Amazon e de outras empresas.
[01:04:02 - 01:04:07] Testaram e conseguiram burlar os guardrails do Fable.
[01:04:07 - 01:04:10] Então, a Anthropic falou, tá seguro, pode usar.
[01:04:10 - 01:04:12] E aí, os caras foram lá, testaram e falaram.
[01:04:12 - 01:04:13] Ó, a gente conseguiu fazer.
[01:04:13 - 01:04:16] Ele criou uma receita de bomba química.
[01:04:16 - 01:04:17] Isso, de fato, aconteceu.
[01:04:17 - 01:04:18] Por isso que eles...
[01:04:18 - 01:04:21] O governo americano foi lá e mandou voltar.
[01:04:21 - 01:04:22] E aí, a gente tá aguardando aí.
[01:04:22 - 01:04:24] Ver se consegue liberar novamente.
[01:04:24 - 01:04:28] Mas, aqui a gente tem uma definição clara.
[01:04:28 - 01:04:31] O Opus é o modelo mais complexo atual.
[01:04:31 - 01:04:33] Sem ser o Fable e o Mythos.
[01:04:33 - 01:04:34] Da Anthropic.
[01:04:34 - 01:04:38] Ele é muito bom para atividades complexas que demandam raciocínio.
[01:04:38 - 01:04:41] Por exemplo, você precisa refatorar.
[01:04:41 - 01:04:46] Refatorar é você reconstruir de outra forma um projeto grande.
[01:04:46 - 01:04:50] Você usa o Opus porque ele vai planejar tudo aquilo.
[01:04:50 - 01:04:53] E ele vai usar toda a capacidade dele complexa de raciocínio
[01:04:53 - 01:04:55] para encontrar o melhor caminho.
[01:04:55 - 01:04:56] É o exemplo.
[01:04:56 - 01:05:03] O Sonnet, ele é um equilíbrio meio termo entre rapidez e a complexidade de raciocínio.
[01:05:03 - 01:05:05] Bruno, o Opus é o melhor.
[01:05:05 - 01:05:06] Ele é mais caro também.
[01:05:06 - 01:05:08] Eu tenho que usar sempre ele?
[01:05:08 - 01:05:09] Não necessariamente.
[01:05:09 - 01:05:11] Porque, como eu falei, ele é pesado.
[01:05:11 - 01:05:12] Ele é mais devagar.
[01:05:12 - 01:05:17] Então, aqui ele abre mão um pouco da velocidade para ter mais poder de processamento.
[01:05:17 - 01:05:19] Para ser mais inteligente.
[01:05:19 - 01:05:20] Raciocinar mais.
[01:05:20 - 01:05:21] Porém, ele é mais lerdo.
[01:05:21 - 01:05:22] Você vai usar...
[01:05:22 - 01:05:27] Não faz sentido você usar o Opus para como uma IA que vai responder o WhatsApp, por exemplo.
[01:05:27 - 01:05:28] Não faz nenhum sentido.
[01:05:28 - 01:05:30] Você vai jogar dinheiro fora e vai ter delay desnecessário.
[01:05:30 - 01:05:33] Delay é uma demora no tempo de resposta.
[01:05:33 - 01:05:37] O Sonnet, ele é um bom equilíbrio.
[01:05:37 - 01:05:38] Ele pode...
[01:05:38 - 01:05:39] É muito utilizado.
[01:05:39 - 01:05:40] Eu hoje...
[01:05:40 - 01:05:42] Poucas vezes eu uso o Raico.
[01:05:42 - 01:05:44] Daqui a pouco a gente vai falar dele.
[01:05:44 - 01:05:46] O Sonnet, ele é mais...
[01:05:46 - 01:05:47] Ele é...
[01:05:47 - 01:05:48] Como eu falei, ele é um equilíbrio.
[01:05:48 - 01:05:50] E ele é muito bom para gerar código.
[01:05:50 - 01:05:55] Então, a gente vai falar depois sobre uma forma de você configurar lá nas configurações
[01:05:55 - 01:06:03] do Cloud Code, para você ter o Opus planejando e o Sonnet realizando para você.
[01:06:03 - 01:06:08] Então, ele vai ser inteligente e você vai economizar muito token e dinheiro com isso.
[01:06:08 - 01:06:14] O Raico, ele é muito rápido, porém, ele não é bom para raciocinar.
[01:06:14 - 01:06:16] Ele não pode decidir nada.
[01:06:16 - 01:06:18] Ele só pode realizar.
[01:06:18 - 01:06:20] Eu uso o Raico para soluções de WhatsApp.
[01:06:20 - 01:06:25] Então, eu não sei quantos de vocês falaram com o Ultron lá no chat.
[01:06:25 - 01:06:27] O Ultron, ele usa Raico.
[01:06:27 - 01:06:28] Tá?
[01:06:28 - 01:06:31] Depois eu abro aqui uns produtos meus para vocês verem.
[01:06:31 - 01:06:38] Então, o Ultron, ele usa o modelo Raico, que é para poder falar e responder mensagens, etc.
[01:06:38 - 01:06:40] Até aqui, alguma dúvida?
[01:06:44 - 01:06:46] Seguindo então.
[01:06:46 - 01:06:52] Agora, falando mais da parte técnica, da anatomia do Cloud Code.
[01:06:52 - 01:06:58] Tanto o Cloud Code, quanto o Codex, quanto o antigravity, todos eles, enfim.
[01:06:58 - 01:07:02] Eles têm a Open Cloud também.
[01:07:02 - 01:07:04] Eles têm isso aqui muito parecido.
[01:07:04 - 01:07:05] Só vai mudar o nome.
[01:07:05 - 01:07:06] Ok?
[01:07:06 - 01:07:10] Na verdade, o Codex tem algumas variações também, mas é muito semelhante.
[01:07:10 - 01:07:23] Então, aqui, você tem o .cloud, que é o diretório, é a pasta, onde esses arquivos e diretórios são armazenados dentro do seu projeto ou dentro da sua máquina.
[01:07:23 - 01:07:25] A gente vai falar da diferença deles daqui a pouco.
[01:07:25 - 01:07:29] O Cloud MD, aqui ele chama de memória, mas é mais que isso.
[01:07:29 - 01:07:39] O Cloud MD, ele é onde você coloca todas as informações que vai servir para todas as sessões que você abrir do Cloud.
[01:07:39 - 01:07:44] Uma sessão é, quando você abre uma conversa com o Cloud, aquilo é uma sessão.
[01:07:44 - 01:07:53] Então, toda vez que você abre uma nova sessão, uma nova conversa, o Cloud MD é carregado inteiro nessa sessão.
[01:07:53 - 01:08:06] Então, aqui, tem que ser apenas conteúdos que sejam reutilizáveis em todas as conversas e também de forma enxuta, para você economizar também.
[01:08:06 - 01:08:08] E também manter a consistência.
[01:08:08 - 01:08:10] Então, aqui, o que que a gente bota no Cloud MD?
[01:08:10 - 01:08:15] A gente vai colocar padrões de arquitetura, as tecnologias que a gente vai utilizar.
[01:08:15 - 01:08:20] Você vai colocar onde cada arquivo fica, se você já tiver isso pronto.
[01:08:20 - 01:08:22] E, Bruno, isso aqui é difícil de criar.
[01:08:22 - 01:08:25] Se você criar na unha, dependendo do projeto, é.
[01:08:25 - 01:08:34] Só que tem um comando que a gente vai ver na parte prática, que é o barra init, que ele cria o Cloud MD para você, baseado no seu projeto.
[01:08:34 - 01:08:46] O settings.json é onde você vai definir algumas configurações e permissões, até onde o Cloud pode ir, o que que ele pode acessar, o que que ele pode fazer, qual modelo padrão ele vai utilizar.
[01:08:46 - 01:08:50] Tem diversas, se ele vai ter memória habilitada ou não.
[01:08:50 - 01:08:53] Tudo isso a gente configura aqui nos settings e também os hooks junto.
[01:08:53 - 01:08:59] As skills, nada mais são do que habilidades, superpoderes que a gente vai pôr para ele.
[01:08:59 - 01:09:03] Então, aqui a gente, por exemplo, a gente consegue...
[01:09:03 - 01:09:05] Só liberar aqui.
[01:09:05 - 01:09:07] A gente consegue...
[01:09:09 - 01:09:17] A gente consegue aqui, sei lá, por exemplo, eu vou mostrar para vocês a skill de criação de imagem.
[01:09:17 - 01:09:29] Nessa skill, eu ensino como que o Cloud vai utilizar um outro modelo, que é o Image 2, lá da OpenAI, para criar uma imagem.
[01:09:29 - 01:09:31] Então, eu vou ensinar ele.
[01:09:31 - 01:09:41] A diferença da skill para o Cloud MD, uma das diferenças principais, é que o Cloud é carregado sempre, a skill é sob demanda.
[01:09:41 - 01:09:46] Ou seja, o Cloud é que vai decidir se ele vai carregar a skill ou não.
[01:09:46 - 01:09:48] Na verdade, parte da skill é carregada sempre.
[01:09:48 - 01:09:50] A gente vai ver depois em detalhe.
[01:09:50 - 01:10:00] Os hooks são arquivos de scripts, de código, que são executados independentemente do Cloud querer ou não.
[01:10:00 - 01:10:02] E aqui tem alguns tipos.
[01:10:02 - 01:10:05] Tem start session, que é o início da sessão.
[01:10:05 - 01:10:08] Pre-to-use, post-to-use e stop.
[01:10:08 - 01:10:09] Mas a gente vai ver depois.
[01:10:09 - 01:10:11] Os agents são...
[01:10:11 - 01:10:14] Ou melhor, o termo correto é sub-agent.
[01:10:14 - 01:10:23] O sub-agent, ele é uma entidade que executa uma tarefa dentro da sessão do Cloud principal.
[01:10:23 - 01:10:31] E essa tarefa, ela deve ter começo e fim e, por natureza, ela tem um contexto separado.
[01:10:31 - 01:10:40] Isso aqui serve para você manter o contexto principal limpo, manter ele organizado e também manter a eficiência.
[01:10:40 - 01:10:42] Depois eu vou falar exemplos que vai ficar mais claro.
[01:10:42 - 01:10:51] E o mcp.json, você coloca as conexões externas, como Supabase, Versa, outras que você quiser colocar.
[01:10:54 - 01:10:56] Então, vamos seguindo aqui.
[01:10:56 - 01:10:59] Deixa eu habilitar o chat aqui.
[01:10:59 - 01:11:03] Ou habilita o chat, ou...
[01:11:03 - 01:11:04] Deixa eu ver.
[01:11:04 - 01:11:07] Se alguém mandou alguma coisa.
[01:11:07 - 01:11:11] Esse PDF que você está apresentando, tem onde a gente baixar ele em algum lugar?
[01:11:11 - 01:11:15] Esse aqui é da apresentação, ainda não.
[01:11:15 - 01:11:18] Mas tem esse aqui, que são os comandos, tá?
[01:11:18 - 01:11:20] Aliás, deixa eu ver aqui, peraí.
[01:11:22 - 01:11:23] Eu já mando para vocês também.
[01:11:23 - 01:11:25] Eu acho que eu tinha pedido para ele gerar.
[01:11:34 - 01:11:35] É esse mesmo.
[01:11:35 - 01:11:36] É esse mesmo.
[01:11:36 - 01:11:37] É o mesmo.
[01:11:37 - 01:11:40] Mas no final eu dou para você essa apresentação também.
[01:11:43 - 01:11:44] Então, ok.
[01:11:44 - 01:11:45] Seguindo.
[01:11:46 - 01:11:49] Então, eu já falei um pouco sobre cada um.
[01:11:49 - 01:11:51] Agora, vamos entrar em detalhe.
[01:11:53 - 01:11:56] O Cloud MD, ele tem alguns tipos.
[01:11:56 - 01:12:01] Os principais são na nível de organização.
[01:12:02 - 01:12:03] Então, eu vou abrir aqui o terminal.
[01:12:04 - 01:12:07] Não se assustem se você não é programador com o terminal, tá?
[01:12:09 - 01:12:11] Usei o comando de PowerShell.
[01:12:12 - 01:12:14] Aqui, ele está no arquivo C.
[01:12:15 - 01:12:20] O arquivo C é o equivalente ao arquivo normal do PowerShell, que é o C, que é o principal, que já vem na máquina.
[01:12:21 - 01:12:24] Eu vou, primeiramente, usar o comando CD.
[01:12:28 - 01:12:33] Vou usar aqui o comando CD e o sinal do Tio, para a gente ir lá para a raiz do nó da nossa máquina.
[01:12:34 - 01:12:40] Dentro aqui desse diretório, desse aqui, é onde você vai encontrar a origem do sistema.
[01:12:41 - 01:12:51] Se eu usar o comando aqui, ls-la, ele vai listar todos os diretórios e arquivos do meu, aqui do meu sistema.
[01:12:52 - 01:12:54] E você pode encontrar aqui, ó, o ponto cloud.
[01:12:57 - 01:12:58] Vou só habilitar aqui.
[01:12:59 - 01:13:03] O ponto cloud, que é o que eu tinha a falar, um dos, né?
[01:13:03 - 01:13:04] Que é a nível da sua máquina.
[01:13:04 - 01:13:13] Então, aqui, se você fizer o mesmo caminho que eu fiz, você vai chegar na mesma, algo muito semelhante a isso.
[01:13:14 - 01:13:16] Vai ter todos os arquivos da sua máquina.
[01:13:16 - 01:13:19] Se você já usou o cloud code alguma vez, ele vai ter criado esse arquivo para você.
[01:13:20 - 01:13:21] Esse diretório, na verdade.
[01:13:22 - 01:13:24] Então, só para...
[01:13:25 - 01:13:26] Aqui, só para exemplificar.
[01:13:27 - 01:13:30] Esse aqui que vocês estão vendo, que é a origem da minha máquina, é esse aqui.
[01:13:31 - 01:13:32] Global.
[01:13:33 - 01:13:35] Ele serve para você...
[01:13:35 - 01:13:40] E tudo que você colocar dentro daquele cloud MD, vai servir para todos os projetos.
[01:13:40 - 01:13:42] O que é um projeto?
[01:13:42 - 01:13:44] É o que você abriu no VS Code.
[01:13:44 - 01:13:46] Se abriu no VS Code, é um projeto.
[01:13:46 - 01:13:47] Ele está...
[01:13:48 - 01:13:49] Tudo que você...
[01:13:49 - 01:13:50] Ele está...
[01:13:50 - 01:13:52] Tudo que está aqui, engloba o que está aqui.
[01:13:53 - 01:13:56] A gente vai entender mais daqui a pouco, de forma mais visual.
[01:13:57 - 01:14:02] Então, você tem o ponto cloud, que é o que a gente está falando.
[01:14:02 - 01:14:06] Aqui, no nível global, que é dentro da sua máquina.
[01:14:06 - 01:14:08] E a nível de projeto.
[01:14:09 - 01:14:11] Deixa eu abrir dois terminais aqui.
[01:14:13 - 01:14:15] E aí, vai ficar mais prático.
[01:14:17 - 01:14:18] Esse aqui é o nível...
[01:14:18 - 01:14:20] Esse aí, show, entrar dentro do cloud.
[01:14:21 - 01:14:22] CD.cloud.
[01:14:23 - 01:14:26] Aí, aqui, deixa eu catar o...
[01:14:28 - 01:14:29] LS...
[01:14:33 - 01:14:34] LS...
[01:14:34 - 01:14:35] Só menos A mesmo.
[01:14:36 - 01:14:39] E aqui, vou usar o WSL.
[01:14:46 - 01:14:47] CD...
[01:14:47 - 01:14:48] CD Projects.
[01:14:50 - 01:14:51] Não precisa...
[01:14:51 - 01:14:53] Isso aqui não precisa me acompanhar, não.
[01:14:53 - 01:14:55] Só estou abrindo aqui para mostrar para vocês.
[01:14:57 - 01:14:59] LS menos A.
[01:15:01 - 01:15:02] CD...
[01:15:03 - 01:15:04] Teste alguma coisa.
[01:15:05 - 01:15:05] E...
[01:15:06 - 01:15:07] LS...
[01:15:07 - 01:15:08] menos...
[01:15:08 - 01:15:09] Ops.
[01:15:11 - 01:15:12] Então, aqui, ó.
[01:15:13 - 01:15:13] Isso aqui.
[01:15:13 - 01:15:15] Estou na raiz do meu projeto.
[01:15:16 - 01:15:19] E aqui, eu estou na raiz da minha máquina, desculpa.
[01:15:20 - 01:15:21] Estou na raiz da minha máquina.
[01:15:21 - 01:15:24] E aqui é um outro dentro do meu projeto.
[01:15:24 - 01:15:25] São dois clouds.
[01:15:26 - 01:15:29] Qual deles é usado quando a gente inicia uma sessão?
[01:15:29 - 01:15:30] Os dois são usados.
[01:15:31 - 01:15:32] Só que existe uma diferença.
[01:15:33 - 01:15:37] Aqui, eu vou colocar todas as informações que podem ser usadas em todos os projetos.
[01:15:38 - 01:15:43] Então, digamos que eu sou o Bruno e eu gosto de usar só Python, que é uma linguagem de programação.
[01:15:44 - 01:15:49] Eu vou colocar aqui que todos os projetos que eu for utilizar tem que ser em Python, não importa o que seja.
[01:15:50 - 01:15:53] E aqui, eu posso colocar...
[01:15:54 - 01:15:58] Aqui, eu também posso colocar se eu quero que a arquitetura seja X, Y, Z.
[01:15:58 - 01:16:04] E aqui, eu vou colocar informações que sejam apenas desse projeto que eu estou desenvolvendo.
[01:16:05 - 01:16:06] E aí, tem um negócio interessante.
[01:16:07 - 01:16:16] Se as informações que eu colocar aqui a nível do usuário forem diferentes da que eu colocar aqui a nível do projeto,
[01:16:17 - 01:16:22] a informação que está no projeto prevalece sobre a nível de usuário.
[01:16:23 - 01:16:27] Quanto mais perto do projeto, mais prioridade essa informação vai ter.
[01:16:28 - 01:16:32] Ou seja, aqui eu digo que eu só quero usar Python, que é a linguagem de programação.
[01:16:33 - 01:16:40] E aqui, eu digo que eu quero usar full JavaScript, que é 100% JavaScript, que é uma outra linguagem de programação.
[01:16:41 - 01:16:47] O Cloud, ele vai usar essa informação aqui quando ele identificar que existem informações conflitantes.
[01:16:47 - 01:16:49] Ele vai usar que está no nível de projeto.
[01:16:49 - 01:16:54] Então, se aqui está dizendo que é Python e aqui está dizendo JavaScript, o Cloud vai dizer que é JavaScript.
[01:16:55 - 01:16:56] Porque aqui está mais próximo.
[01:16:57 - 01:16:58] Então, existem esses dois.
[01:16:59 - 01:17:00] Porém, ambos são carregados.
[01:17:01 - 01:17:05] A mesma coisa para skill, mesma coisa para hook, mesma coisa para agents.
[01:17:06 - 01:17:11] Se você criar aqui, eu já estou dentro do Cloud, colocar um ls para mostrar o que está dentro.
[01:17:12 - 01:17:15] Aqui temos backups, .cloud, agents, aqui.
[01:17:16 - 01:17:19] Então, tudo isso aqui, skills, aqui as skills.
[01:17:20 - 01:17:22] Então, tudo isso aqui é carregado.
[01:17:22 - 01:17:29] E aqui, se eu colocar, se eu acessar o .cloud, ls-a.
[01:17:30 - 01:17:33] Aqui tem ls-a, cadê?
[01:17:33 - 01:17:36] Aqui acho que nem tem o Cloud, que eu não criei o Cloud, não tem problema.
[01:17:37 - 01:17:39] Ah não, o Cloud é fora, esquece.
[01:17:40 - 01:17:42] Então, aqui está os agentes, hooks e skills.
[01:17:43 - 01:17:47] Todos eles não estão duplicados, embora eles existam em dois.
[01:17:48 - 01:17:49] Aqui é a mesma lógica.
[01:17:50 - 01:17:53] Os agentes que estão aqui são usados para todos os projetos.
[01:17:54 - 01:17:57] Os agentes que estão aqui são usados apenas para esse projeto.
[01:17:58 - 01:18:00] Então, esse é um ponto importante para a gente entender.
[01:18:03 - 01:18:04] Que a gente pode avançar.
[01:18:06 - 01:18:07] Skills é a mesma lógica.
[01:18:07 - 01:18:09] Só que, como eu falei, a skill é um superpoder.
[01:18:10 - 01:18:15] Então, aqui eu vou definir alguma habilidade especial ou padrão que eu quero que o Cloud saiba.
[01:18:16 - 01:18:19] Então, por exemplo, a gente vai usar skill quando a gente quiser,
[01:18:20 - 01:18:23] lá hoje, quando a gente quiser que o Cloud saiba como criar uma campanha.
[01:18:24 - 01:18:27] A gente vai fazer um processo e depois a gente vai falar,
[01:18:28 - 01:18:31] Cláudio, isso que a gente fez, padroniza e cria uma skill.
[01:18:32 - 01:18:35] Para que quando a gente for criar novamente, aquilo já exista padronizado.
[01:18:36 - 01:18:38] É o primeiro passo para a gente automatizar o sistema.
[01:18:39 - 01:18:40] Ok?
[01:18:41 - 01:18:44] E ela é reutilizável e carregada sob demanda.
[01:18:45 - 01:18:46] E uma curiosidade.
[01:18:47 - 01:18:51] Como eu tinha dito, a skill, ela é carregada sempre.
[01:18:52 - 01:18:53] Só que a skill, ela tem uma estrutura.
[01:18:54 - 01:18:55] E os agentes também.
[01:18:56 - 01:18:57] Isso aqui, ó...
[01:18:58 - 01:19:02] Lá, quando você for criar, vai ter name e description.
[01:19:05 - 01:19:08] Isso aqui é a skill dentro do Cloud.
[01:19:11 - 01:19:14] Skills barra nome da skill.
[01:19:18 - 01:19:22] Barra skill.md
[01:19:23 - 01:19:24] Que é markdown.
[01:19:25 - 01:19:26] Tá?
[01:19:26 - 01:19:27] Então, o nome da sua skill.
[01:19:27 - 01:19:31] E aqui, o arquivo em si da skill é esse padrão aqui, sempre.
[01:19:32 - 01:19:32] Tá?
[01:19:32 - 01:19:33] Todas as skills têm isso.
[01:19:34 - 01:19:37] O que vai mudar é o nome aqui que você coloca da skill.
[01:19:37 - 01:19:38] A gente vai ver isso depois.
[01:19:39 - 01:19:41] E aqui você vai falar, ah...
[01:19:42 - 01:19:43] Sei lá.
[01:19:43 - 01:19:46] Faça x quando y.
[01:19:47 - 01:19:52] Faça z quando u.
[01:19:52 - 01:19:53] Sei lá.
[01:19:54 - 01:19:54] Então...
[01:19:55 - 01:19:59] Só que isso aqui, que a gente chama de front matter.
[01:20:00 - 01:20:02] Isso aqui, ele é carregado sempre.
[01:20:03 - 01:20:03] Então...
[01:20:04 - 01:20:05] Sabe aquilo lá que a galera fala assim?
[01:20:05 - 01:20:06] Ah...
[01:20:06 - 01:20:07] Eu consegui...
[01:20:08 - 01:20:09] Eu peguei, sei lá...
[01:20:09 - 01:20:10] Achei um repositório lá no GitHub.
[01:20:11 - 01:20:12] Ou alguém me mandou um link.
[01:20:13 - 01:20:14] Que tem 700 skills.
[01:20:15 - 01:20:17] E nossa, agora eu vou ser performático.
[01:20:17 - 01:20:18] Agora eu vou conseguir fazer tudo.
[01:20:19 - 01:20:20] Agora eu vou virar profissional.
[01:20:21 - 01:20:23] Isso aí é um tiro no pé gigantesco.
[01:20:24 - 01:20:28] Quanto mais skills que você coloca, ainda mais se você colocar a nível da sua máquina.
[01:20:29 - 01:20:31] E mesmo a nível de projeto, quando você carregar ela.
[01:20:32 - 01:20:38] Quanto mais skill, mais custo você vai ter de API, de tokens.
[01:20:39 - 01:20:40] Porque isso aqui vai carregar...
[01:20:40 - 01:20:42] Todas as skills têm isso aqui, obrigatoriamente.
[01:20:43 - 01:20:46] Isso aqui, que tá dentro do front matter, ele é carregado todas as seções.
[01:20:47 - 01:20:50] Se você tiver 700, isso aqui vai ser carregado...
[01:20:51 - 01:20:54] Todas as 700 descrições e names serão carregadas.
[01:20:55 - 01:20:57] Então, aqui vai ter um textão.
[01:20:58 - 01:20:59] Que é a descrição, barará, barará.
[01:21:00 - 01:21:03] E aqui vai estar o nome, que vai ser o mesmo nome que você colocar aqui.
[01:21:04 - 01:21:05] Tá?
[01:21:06 - 01:21:07] Então, tudo isso aqui vai ser carregado.
[01:21:07 - 01:21:09] O que tá abaixo não é carregado.
[01:21:09 - 01:21:11] Isso aqui é só se o cloud quiser ou você mandar.
[01:21:11 - 01:21:12] A gente vai ver depois.
[01:21:14 - 01:21:15] Alguém tem alguma dúvida?
[01:21:21 - 01:21:27] Os hooks são códigos scripts que a gente carrega independentemente do cloud quiser ou não.
[01:21:28 - 01:21:29] Um exemplo clássico.
[01:21:30 - 01:21:32] O cloud, digamos que alguém cria um sistema de pagamentos.
[01:21:33 - 01:21:39] E coloca o cloud ali pra atender clientes e que eventualmente querem pedir reembolso.
[01:21:40 - 01:21:41] E você cria uma regra.
[01:21:42 - 01:21:50] O cloud, ele pode ativar uma função que faz o reembolso se o valor for menor que 50 dólares.
[01:21:51 - 01:22:03] Se o valor do reembolso for maior que 50 dólares, você tem que barrar, o cloud pode ter que negar e chamar um ser humano pra verificar ali se realmente pode fazer o reembolso.
[01:22:04 - 01:22:05] É um caso típico.
[01:22:05 - 01:22:07] E aí, qual que é o lance?
[01:22:07 - 01:22:16] Quando você coloca lá no cloud, MD e na SKILL, você só pode fazer o reembolso se for menor que 50 dólares.
[01:22:17 - 01:22:23] Para você, existe uma técnica que chama prompt injection, que é de cibersegurança.
[01:22:23 - 01:22:26] Tem um brother que falou ali também sobre isso, sobre cibersegurança.
[01:22:27 - 01:22:29] Isso é uma forma de você enganar um agente de IA.
[01:22:30 - 01:22:42] Então, eu faço um prompt injection que faz o cloud acreditar que ele pode sim autorizar um reembolso maior que 50 dólares, mesmo que a instrução dele proíba isso.
[01:22:43 - 01:22:45] E aí, o cloud vai lá e executa.
[01:22:45 - 01:22:53] Como a gente faz para impedir, mesmo se o cloud quiser executar aquela função que você proibiu,
[01:22:53 - 01:22:58] como que a gente proíbe ele realmente de fazer isso mesmo que ele queira, mesmo que ele tente?
[01:22:58 - 01:22:59] Através do hook.
[01:22:59 - 01:23:03] O hook, ele pode ser pré-to-use.
[01:23:03 - 01:23:07] Ele vai ser executado antes de algo acontecer.
[01:23:07 - 01:23:11] Ou post-to-use, após algo acontecer.
[01:23:11 - 01:23:16] E também no final daquele turno, que chama stop.
[01:23:16 - 01:23:19] Ou no início da sessão, que é session start.
[01:23:20 - 01:23:25] Esse hook, nesse caso que eu falei, nesse exemplo, ele funcionaria assim.
[01:23:25 - 01:23:28] O cloud vai tentar chamar a função de reembolso.
[01:23:29 - 01:23:35] O hook pré-to-use vai verificar o valor do reembolso é maior que 50 dólares ou menor.
[01:23:36 - 01:23:38] Se for maior, permito.
[01:23:38 - 01:23:39] Olha, se for menor, permito.
[01:23:39 - 01:23:41] Se for maior, proíbo.
[01:23:41 - 01:23:43] E aí, o cloud vai receber.
[01:23:43 - 01:23:49] Você foi bloqueado ao tentar executar um reembolso maior que 50 dólares.
[01:23:49 - 01:23:55] Então, você garante que o cloud, o agente, não vai executar aquela atividade perigosa.
[01:23:55 - 01:24:01] Mesma coisa serve para acesso a documentos que você não quer que a pessoa acesse, que o cloud acesse.
[01:24:01 - 01:24:03] E diversas outras aplicações.
[01:24:04 - 01:24:11] Então, o hook, ele é algo que você executa, que você determina que ele aconteça, independentemente da vontade do cloud.
[01:24:12 - 01:24:21] A skill, ela é ativada se o cloud quiser ativar ou você pedir ou você usar um comando lá que a gente vai ver depois.
[01:24:23 - 01:24:33] Os agentes ou sub-agents, que é o termo correto, eles são, como eu já disse, são a IAs que vão trabalhar junto com o cloud principal.
[01:24:34 - 01:24:40] E esses sub-agents, eles são ativados ou por você mesmo ou pelo próprio cloud.
[01:24:41 - 01:24:46] E eles executam tarefas que têm começo e fim e cujo contexto não importa.
[01:24:47 - 01:24:49] Vamos lá, um exemplo.
[01:24:49 - 01:24:56] Você tem, você cria um, você cria lá um time de agentes para postar carrossel no Instagram.
[01:24:57 - 01:25:02] E a primeira ação que ativa esses agentes é o cloud.
[01:25:02 - 01:25:07] Pesquisar na internet sobre tópicos que estão em alta, notícias, tudo.
[01:25:08 - 01:25:15] E aí, você pede para ele escolher a que mais tem potencial de viralizar ou a que mais recente, enfim.
[01:25:15 - 01:25:21] O cloud, ele vai ativar, então ele vai ver, bom, primeiro passo eu preciso pesquisar na internet.
[01:25:22 - 01:25:23] Ele vai lá e começa a pesquisar.
[01:25:24 - 01:25:25] Aí ele entra em 10 sites.
[01:25:26 - 01:25:30] Esses 10 sites de conteúdo são acumulados na memória do cloud.
[01:25:31 - 01:25:32] Desses 10, ele vai escolher um.
[01:25:33 - 01:25:38] E esses 9 que ficou, que ele não usou, vai permanecer no contexto
[01:25:39 - 01:25:46] e, eventualmente, quando chegar a etapa de escrever a notícia ou gerar o seu post carrossel,
[01:25:47 - 01:25:53] pode ser que, devido ao contexto acumulado, ele se confunda e ele misture notícias.
[01:25:54 - 01:25:57] Então, ele escolheu uma, só que ele ainda tem as 9 carregadas.
[01:25:57 - 01:26:01] E lá no final, ele acaba utilizando uma outra e aí fica um negócio bagunçado.
[01:26:01 - 01:26:05] ele usa uma notícia, parte de uma notícia A e a outra notícia.
[01:26:05 - 01:26:07] Isso confunde ele.
[01:26:07 - 01:26:11] Para você evitar isso, você cria um sub-agent de pesquisa
[01:26:11 - 01:26:17] e aí o cloud, ele vai ativar esse sub-agent, o cloud da sessão, ele ativa o sub-agent.
[01:26:17 - 01:26:23] Esse sub-agent vai acessar os 10 sites e vai retornar para o cloud principal somente a notícia escolhida.
[01:26:23 - 01:26:31] O cloud principal não vai ter acesso aos 9 sites que o agente navegou e não escolheu.
[01:26:31 - 01:26:39] Isso garante uma economia de contexto, de token e também garante que o cloud principal não se confunda
[01:26:39 - 01:26:41] e seja mais inteligente e efetivo.
[01:26:41 - 01:26:43] Esse é um exemplo clássico.
[01:26:45 - 01:26:51] Outra vantagem é o paralelismo de execução.
[01:26:51 - 01:26:55] Então, o cloud principal, se ele fosse fazer tudo sozinho,
[01:26:55 - 01:26:59] ele ia executar uma após a outra, uma após a outra, uma após a outra.
[01:26:59 - 01:27:02] Poderia demorar 3 horas para executar uma tarefa.
[01:27:02 - 01:27:06] Se ele coloca, ele dispara sub-agent simultaneamente,
[01:27:06 - 01:27:12] ele ganha, o tempo, ao invés de demorar 3 horas, vai demorar 30 minutos.
[01:27:12 - 01:27:18] Então, o raico dá conta de executar tarefas de sub-agents
[01:27:18 - 01:27:21] ou é melhor o sonet com effort baixa?
[01:27:21 - 01:27:22] Cara, boa pergunta.
[01:27:22 - 01:27:25] Na verdade, os dois dependem da complexidade.
[01:27:25 - 01:27:29] Eu, atualmente, se não me engano, por padrão,
[01:27:29 - 01:27:34] os sub-agents são criados, quando você cria, usando o raico, tá?
[01:27:34 - 01:27:35] Por padrão.
[01:27:35 - 01:27:37] Mas aí depende.
[01:27:37 - 01:27:38] Tem que testar.
[01:27:38 - 01:27:40] Você testa e avalia a qualidade.
[01:27:40 - 01:27:43] Se for ruim, você sobe para o sonet, tá?
[01:27:43 - 01:27:44] Você avalia e testa.
[01:27:44 - 01:27:46] É normal fazer esse tipo de teste.
[01:27:49 - 01:27:51] Vou tomar uma água aqui.
[01:27:57 - 01:27:58] MCP.
[01:27:58 - 01:28:03] aqui que a gente começa a tornar a parada interessante.
[01:28:03 - 01:28:08] O MCP, ele basicamente, ele é um plugin universal.
[01:28:08 - 01:28:11] É uma porta USB universal das IAs.
[01:28:11 - 01:28:16] Então, significa que eu desenvolvo uma solução e eu coloco lá na nuvem.
[01:28:16 - 01:28:27] Eu posso fazer essa solução se conectar ao GPT da OpenAI, ao Cloud da Anthropic, ao Gemini do Google.
[01:28:27 - 01:28:33] Você pode conectar essa solução a essas IAs, utilizando o mesmo padrão.
[01:28:33 - 01:28:38] MCP significa Model Context Protocol.
[01:28:38 - 01:28:39] Tá?
[01:28:40 - 01:28:41] Modelo de Context...
[01:28:41 - 01:28:44] Protocolo de Contexto para Modelo.
[01:28:44 - 01:28:45] Vai, seria a tradução.
[01:28:45 - 01:28:46] Mais ou menos.
[01:28:47 - 01:28:50] Então, isso faz com que o...
[01:28:50 - 01:28:56] E principalmente ele serve para que as IAs consigam buscar informações recentes,
[01:28:56 - 01:29:00] ou então executar ações que estejam...
[01:29:00 - 01:29:03] Que executar ações na vida real.
[01:29:03 - 01:29:05] Você pode usar o Cloud para ligar a sua luz.
[01:29:05 - 01:29:08] Você pode usar o Cloud para postar no Instagram.
[01:29:08 - 01:29:11] O Cloud para criar campanhas, que é o que a gente vai fazer hoje.
[01:29:12 - 01:29:18] Você pode conectar diversas funções utilizando o MCP, Model Context Protocol.
[01:29:19 - 01:29:23] Ele foi criado, originariamente, pela Anthropic e todas as IAs adotaram.
[01:29:24 - 01:29:27] Qual é o principal benefício do MCP?
[01:29:27 - 01:29:33] Quem é programador sabe que era possível antes a gente conseguir utilizar
[01:29:33 - 01:29:36] um negócio que chama Function Calling.
[01:29:36 - 01:29:42] Você criava uma Function Calling lá no Cloud API, ou enfim.
[01:29:42 - 01:29:48] E você configurava o seu sistema para corresponder à API que você quer utilizar.
[01:29:49 - 01:29:53] Então, a API do meta-ads, o Google Ads, por exemplo.
[01:29:53 - 01:29:58] Você cria lá um sistema que vai se comunicar com a API diretamente e o seu sistema traduz
[01:29:58 - 01:30:00] para a IA que ativa Function Calling.
[01:30:00 - 01:30:04] Ou ele ativa Function Calling que ativa o seu sistema que busca lá na API e retorna.
[01:30:05 - 01:30:06] Qual era a dificuldade disso?
[01:30:06 - 01:30:11] Você, desenvolvedor, tinha que manter o seu sistema sempre atualizado em relação à API.
[01:30:12 - 01:30:19] Se a API, igual ao Facebook, igual ao Facebook, sem ter uma noção, a API do Facebook de anúncio, se eu não me engano, está na versão 25.
[01:30:19 - 01:30:25] E da versão 25 para a versão 24, algumas coisas foram descontinuadas.
[01:30:25 - 01:30:36] Se o seu sistema estivesse usando a versão 24 com aquela função que foi descontinuada e ele trocou para 25, o seu sistema ia quebrar.
[01:30:36 - 01:30:39] Ele ia parar de funcionar aquilo, porque não existe mais API.
[01:30:39 - 01:30:47] Hoje, com o MCP, quem é responsável por manter essa atualização não é mais você, é a empresa que fez o MCP.
[01:30:47 - 01:30:51] Que no caso, o MCP da meta, oficial deles, do GitHub, Spapase.
[01:30:51 - 01:31:00] Então, se eles atualizam a API deles, eles mesmos atualizam o MCP e você não precisa ter esse trabalho.
[01:31:02 - 01:31:05] Então, deixa eu ver...
[01:31:06 - 01:31:10] A especialidade está na skill, não no sub-agent.
[01:31:10 - 01:31:15] O agent de back é melhor usar o opus nos meus testes aqui.
[01:31:15 - 01:31:17] Depende, depende de tudo que vai fazer, grande.
[01:31:17 - 01:31:21] Depende, se for uma atividade complexa, é melhor usar o opus.
[01:31:22 - 01:31:26] Sub-agent é o cara que vai fazer skill, habilidade que esse cara vai dominar, exatamente.
[01:31:26 - 01:31:29] Inclusive, você pode colocar skills dentro do sub-agent.
[01:31:29 - 01:31:31] A gente vai ver depois também.
[01:31:33 - 01:31:34] Alguma dúvida por enquanto?
[01:31:37 - 01:31:42] Então, aqui nós falamos sobre os seis pilares do Cloud Code.
[01:31:42 - 01:31:44] Tem mais coisa, mas aqui é para a gente começar.
[01:31:44 - 01:31:51] Cloud MD, skills, hooks, sub-agents, MCP e o .cloud versionado e junto.
[01:31:51 - 01:31:54] Versionado significa que existem versões.
[01:31:55 - 01:31:57] Você, obviamente, né?
[01:31:58 - 01:32:03] Você conecta um repositório do GitHub e aí você envia esses arquivos para lá.
[01:32:04 - 01:32:07] Quando você faz esse envio, que é o push, commit, push,
[01:32:08 - 01:32:10] ele ganha um hash, um código.
[01:32:10 - 01:32:11] Aquilo é uma versão.
[01:32:11 - 01:32:16] Se você, eventualmente, quiser restaurar essa versão, você pode.
[01:32:17 - 01:32:21] E também, você pode compartilhar com outras pessoas da sua equipe.
[01:32:21 - 01:32:23] Isso é o que a gente chama de versionamento.
[01:32:27 - 01:32:32] Aqui, agora, falando sobre a stack, que é o padrão de tecnologia.
[01:32:32 - 01:32:38] É o leque de itens ou tecnologias ou sistemas que a gente vai utilizar.
[01:32:39 - 01:32:43] São quatro que sustentam o MVP que a gente vai usar hoje.
[01:32:43 - 01:32:45] MVP, mínima versão viável.
[01:32:45 - 01:32:46] Alguma coisa assim.
[01:32:46 - 01:32:48] De produto, né?
[01:32:48 - 01:32:50] Mínima versão viável de produto.
[01:32:51 - 01:32:54] Então, a stack certa é a decisão do antes.
[01:32:54 - 01:32:56] É a decisão de antes do primeiro commit.
[01:32:56 - 01:32:59] Commit é enviar pro versionamento.
[01:32:59 - 01:33:02] Pra lá pro repositório na nuvem, no GitHub.
[01:33:03 - 01:33:05] E uma curiosidade aqui.
[01:33:05 - 01:33:07] Eu, como eu falei, eu sou arquiteto de software.
[01:33:07 - 01:33:08] E eu sou...
[01:33:08 - 01:33:09] Eu tenho uma...
[01:33:09 - 01:33:11] A metodologia que eu uso em todos os meus projetos
[01:33:11 - 01:33:13] é Spec Drive Development.
[01:33:13 - 01:33:16] ADR também, que é você criar a...
[01:33:17 - 01:33:20] Justificar o porquê de cada escolha de tecnologia.
[01:33:20 - 01:33:25] E também a questão do Spec Drive Development.
[01:33:25 - 01:33:27] E Doc as Code.
[01:33:27 - 01:33:30] Ou seja, documento que vira código.
[01:33:30 - 01:33:32] Então, primeiro você cria o documento.
[01:33:32 - 01:33:34] Depois você cria o código.
[01:33:34 - 01:33:37] Isso eu já utilizava antes da era das IAs.
[01:33:37 - 01:33:41] Hoje, com as IAs, isso se tornou a chave
[01:33:41 - 01:33:43] pra você construir grandes coisas.
[01:33:43 - 01:33:46] Basicamente, a IA, ela é um...
[01:33:46 - 01:33:48] Ela vai depender...
[01:33:48 - 01:33:51] A qualidade da entrega que a IA vai te dar
[01:33:51 - 01:33:53] depende da forma que você pede.
[01:33:53 - 01:33:54] Certo?
[01:33:54 - 01:33:56] Então, por isso que...
[01:33:56 - 01:33:58] 10 pessoas utilizam a IA
[01:33:58 - 01:34:01] e 10 pessoas vão ter resultados muito diferentes.
[01:34:01 - 01:34:02] Beleza?
[01:34:02 - 01:34:03] É sempre assim.
[01:34:03 - 01:34:07] Quando você aprende a fazer um ADR bom, um Spec Drive bom,
[01:34:07 - 01:34:11] a sua IA é muito superior quando ela vai desenvolver pra você.
[01:34:11 - 01:34:15] E é isso que a gente aprende no Cloud Code Architect, além de outras coisas.
[01:34:15 - 01:34:18] Mas, aqui a gente vai ver isso também na prática.
[01:34:19 - 01:34:23] Hoje, nós vamos utilizar quatro principais tecnologias.
[01:34:23 - 01:34:24] E a gente vai ver...
[01:34:24 - 01:34:27] Você já deve ter ouvido falar sobre elas em algum momento.
[01:34:29 - 01:34:34] E, aqui, a gente vai usar essas pra gente conseguir fazer o nosso sistema rodar hoje.
[01:34:34 - 01:34:38] Então, quatro peças, quatro funções.
[01:34:38 - 01:34:40] Supabase, banco de dados.
[01:34:40 - 01:34:44] Ele vai guardar nossas informações de persistência.
[01:34:44 - 01:34:47] Ou seja, dados de usuário, dados de campanha.
[01:34:47 - 01:34:51] Dados que a gente quer que sejam armazenados e persistidos.
[01:34:51 - 01:34:53] Eles continuem persistidos.
[01:34:53 - 01:34:55] Que a gente vai utilizar depois.
[01:34:56 - 01:34:59] E temos também o Upstash, que é o cache.
[01:34:59 - 01:35:01] Que é a memória de curto prazo.
[01:35:01 - 01:35:02] Tá?
[01:35:02 - 01:35:06] Então, igual a sua máquina, você tem o HD e a memória RAM.
[01:35:06 - 01:35:09] O HD é a memória que você armazena a longo prazo.
[01:35:09 - 01:35:11] A memória RAM é aquilo que é efêmero.
[01:35:11 - 01:35:13] Aquilo que, depois de um tempo, some.
[01:35:13 - 01:35:15] Desligou o computador, ele some.
[01:35:15 - 01:35:16] Certo?
[01:35:16 - 01:35:18] O Upstash é isso.
[01:35:18 - 01:35:24] Por que a gente usa tanto o Supabase, que é o banco de dados, junto com o Upstash?
[01:35:24 - 01:35:25] Por que a gente usa os dois?
[01:35:25 - 01:35:28] Porque os dois têm finalidades específicas.
[01:35:28 - 01:35:31] Inclusive, se você utilizar só banco de dados,
[01:35:31 - 01:35:35] você vai queimar dinheiro e você vai precisar duplicar o seu banco de dados
[01:35:35 - 01:35:36] para ter...
[01:35:36 - 01:35:41] Porque cada banco de dados tem um número de conexões que ele aguenta com o seu servidor.
[01:35:41 - 01:35:42] A gente vai ver depois.
[01:35:42 - 01:35:47] Então, o Upstash, o cache, basicamente, ele funciona assim.
[01:35:47 - 01:35:56] A pessoa vai lá e ela acessa o banco de dados e ela puxa o e-mail dela de usuário.
[01:35:56 - 01:35:58] As informações de usuário.
[01:35:58 - 01:36:02] E aí, ela troca de página e depois ela volta.

---

## 📄 Transcrição Integral Contínua

Model Context Protocol, Multi-Agents, Bruno Bracaioli, Anthropic, Model Context Protocol, Multi-Agents.js.
O pessoal está entrando aí.
Galera, enquanto isso, uma bugada aqui, acho que voltou, né?
Galera, enfim, parece que algumas pessoas aí tentaram fazer alguma coisa e foram expulsas pela IA, tá?
Então, só para ficar sabendo aí que não fui eu não.
Ok, enfim, vamos lá, galera.
Como enquanto a galera está entrando, vamos trocar uma ideia, queria entender sobre a respeito de vocês, começar a compartilhar a tela aqui.
Queria saber o que vocês fazem, são programadores, são gestores de tráfego, são empresários, quero saber um pouco sobre vocês para eu também poder balizar o nível de didática e também nível técnico que eu vou empregar nessa...
Eu vou começar do básico, obviamente, mas é interessante eu saber mais sobre vocês aí para eu criar um negócio bem personalizado.
Então, podem aí respondendo, tá?
Quiser colocar no chat.
Bruno?
Oi, pode falar.
Me permite?
Claro.
Bruno, eu estou com visita em casa, entrei aqui rápido para eu me falar um pouco aqui e sair.
Me dê 31 minuto, por favor.
Manda bala.
Bruno, eu sou consultor hoje de prefeituras, trabalho com prefeituras.
Eu estou com situação bem complicada, cinco meses sem receber de seis prefeituras.
Eu tenho mais dois meses aí para conseguir manter minha folha.
Já tenho uns quatro meses que eu venho tentando, três meses que eu venho tentando criar, criei um produto digital sozinho, lá pelo cloud, joguei, já gastei mais de mil reais já e esse produto não vai.
Todo dia dá erro, configuração, erro, configuração, erro.
Todo dia, mestre, todo dia, espera sete dias, configura de novo.
Eu te encontrei.
Acho que agora é a solução.
E veio, vi se eu roubou lá outra funcionando, beleza.
E assim, as configurações, se você é o CMCP do Meta, bem legal.
E assim, a minha dúvida para mim, vou já conversar e se me responde, hoje eu vou sair daqui a pouco.
Eu preciso de uma estrutura, sabe?
Eu já trabalhei com marketing digital lá no passado, em 2019, a gente tinha loja física e a gente pagava blogueira.
Eu fiz um curso para marketing digital na época, demitir os blogueiros e funcionou.
Até eu ganhei mais um cliente de uma loja do lado e comecei a fazer tráfego pago para ele.
Funcionava.
E assim, eu quero migrar, esquecer prefeitura e migrar para o digital.
Eu criei no cloud, eu criei.
Eu trabalho 12 horas no cloud por dia, tem dia, quando eu não viajo.
Eu aprendi, automatizei 90% dos meus processos.
Coisa que demorava duas semanas, hoje demora três minutos para fazer, sabe?
Relatório.
Sistema de sei tudo, enfim.
E eu quero viver de tráfego, quero viver de internet, eu quero viver...
Eu vejo moleque de 16 anos, 18 anos vivendo disso, sabe?
E eu tenho muito produto, muita coisa.
Talvez o que eu não souber, o cloud vai me ajudar a validar ou encontrar um produto que seja vendado.
E esse curso, eu acho que é para mim.
Estou no caminho certo?
Tá, lógico, cara.
Tem duas questões aí, tá?
A primeira delas, você falou, ah, eu criei um projeto e teve muito problema e tal.
Cara, pelo que eu entendi, você não é desenvolvedor, certo?
Você vem de prefeitura, enfim, tem lá o seu trabalho.
É muito comum, porque eu sou desenvolvedor já há 10 anos, sou arquiteto de software.
Tenho a minha própria software house e tenho outros projetos.
Eu tenho 12 projetos que rodam em produção.
E uma coisa que é muito comum é que, pô, hoje em dia, facilitou muito a galera criar soluções,
criar produtos, mas falta a questão de a técnica, saber, sabe?
Saber como que você faz para que não basta você pedir algo.
Existem termos, que eu vou explicar hoje, que também, enfim, depois eu entro mais em detalhe,
mas são termos como o spec driving, que você consegue fazer a IA, seguir um plano sem se confundir
e manter toda a lógica e criar um produto do começo ao fim, sem se perder.
Tem também você definir a arquitetura de software, o seu stack, quais produtos, quais tecnologias você vai usar
em desenvolvimento, em produção, como que você faz ali para você conseguir escalar o seu negócio,
ter diversos acessos simultâneos, o que é uma arquitetura serverless ou uma arquitetura monolítica,
microservices.
Tem várias coisas que a gente pode trabalhar quando a gente vai desenvolver uma solução para ser vendida,
que é necessário conteúdo, é necessário você saber ali desenvolver.
Não basta utilizar a ferramenta Cloud Code, que é maravilhoso, é perfeito, é surreal.
Minha produtividade aumentou mil por cento por causa do Cloud Code, minha equipe diminuiu mais ainda,
justamente porque utilizando o Cloud Code, aliado a uma boa metodologia e conteúdo de arquitetura de software
e essas coisas, você consegue sim criar qualquer solução.
E o outro ponto que você falou é sobre a venda.
Então, não basta você também ter um produto bom, você precisa saber vender ele.
Então, hoje, a gente vai trabalhar esses dois pontos, que é a questão de você saber desenvolver,
e eu vou mostrar aqui, a gente vai montar um MVP, que significa uma mínima versão viável para você comercializar,
muito comum em startups, que vão desenvolver.
E a ideia é, depois disso, você ter uma solução, que é inclusive o próprio produto,
que venderia isso para você, utilizando a inteligência artificial.
Então, sim, de forma bem resumida, não sei se eu acabei sendo muito técnico,
mas de forma bem resumida e didática, você consegue sim desenvolver suas soluções
e também colocar isso para vender.
Então, o meu papel aqui é criar essa ponte, entre você capacitar para vocês desenvolverem
e capacitar vocês também para vender isso para o mercado,
porque são duas coisas difíceis, certo?
São dois desafios.
E o produto, por exemplo, é um produto digital que eu lancei,
mas assim, eu tenho outras coisas para lançar, eu tenho mais produto digital,
eu tenho essa loja que eu tenho, depois eu quero voltar ela, comprar estoque,
colocar ela para rodar.
E isso, eu vou fazer tudo.
Hoje, eu não sei usar o código no terminal, porque é código.
Eu uso aqui na aba onde ficou o callwork, né?
Que eu trabalho lá.
Aqui eu vou conseguir, no seu curso, no terminal ou no callwork?
E a última pergunta, o Ultron, a gente, você vai ensinar a gente a fazer um igual
ou você vai disponibilizar para a gente nesse curso aqui?
Eu vou ensinar a fazer um igual, tá?
Mas, lá no final, eu vou falar sobre um treinamento,
que inclusive tem alunos meus aqui, tem o Ronan,
tem várias pessoas aí que eu vi que entraram,
e lá sim, eu dou esse projeto pronto, exatamente o que eu uso.
Tá?
Porque ele tem, pô, ele é, enfim, ele é mais completo e tal,
mas eu peguei, depois eu vou falar sobre, ah, o Gustavo, pô, o Gustavo,
é que, cara, quando a gente está aqui na adrenalina,
foge em nome de tudo, ainda mais o Alan.
Manda aí, galera, quem que é do treinamento que está aí,
manda um salve.
E você vai abrir treinamento quando, Bruno?
Coincidentemente, abre hoje.
Sério, eu até fiz a finalização de espera.
Não, mas beleza, então assim, cara, eu quero migrar, sabe?
Porque eu preciso, eu estou com um filho de quatro anos,
eu estou perdendo a vida dele.
E só o problema, cara, eu não aguento mais isso.
Eu preciso viver digital.
Eu moro em Goiânia, e aqui tem um monte de agência de marca digital,
e ninguém, não funciona as agências daqui.
Então, é um lixo que está aberto aqui, entendeu?
Não só daí, do Brasil inteiro, e do planeta, na verdade, do mundo todo.
O Ronan, para quem não sabe, eu vou depois dar a palavra para ele,
ele mora nos Estados Unidos, lá em Boca Raton,
e uma dor muito grande lá é também agência de tráfego.
A galera cobra muito caro e não entrega nada.
É, e assim, eu consigo, eu vou, depois desse curso seu,
eu posso, eu consigo com tranquilidade até atender outros clientes.
Não só eu, mas eu pegar clientes, criar minha agência.
Consegue, consegue sim.
Eu, inclusive, eu era gestor de tráfego,
eu já tive muitos clientes também na época,
e aí foi, eu brinco, né, eu falava brincando
que o gestor de tráfego, ele, por um tempo,
ele tinha virado o novo corretor de imóveis, tá ligado?
Que todo mundo, meu pai, inclusive, passou uma dificuldade e virava corretor, sabe?
Enfim, aí meu pai conseguiu ganhar de bastante dinheiro com corretor na época,
mas o gestor de tráfego virou isso, durante um período.
A galera migrou, inclusive eu, eu era de outra coisa, fui para a gestão.
Então, sim, você consegue utilizar a sua, utilizar a agência, os conteúdos,
e tudo que eu vou ensinar depois e em diante,
porque é sempre uma constante evolução.
Eu falo para a galera, eu desenvolvo várias,
eu já mostrei, galera, desenvolvi isso, desenvolvi isso, desenvolvi isso,
mas é um negócio, você sempre vai melhorando e sempre aprimorando.
Então, uma coisa que já dá a gente colocar o pé no chão aqui,
não existe nada que você vai criar e você não vai ter que cuidar, certo?
Claro, claro.
Você tem que ter pelo menos ali, você tem que ter pelo menos ali
a você olhar, acompanhar e fazer melhorias, as coisas evoluem todos os dias.
E respondendo exatamente a sua pergunta que você falou,
só uma coisa que me confundiu um pouco,
porque na Antrópica a gente tem alguns produtos,
tem o Cloud AI, que é o chat, tem o Cloud Cowork,
que é um agente que ele atua, ele faz coisas para você,
no sentido de, ah, lê meus e-mails e tal,
e tem, que é um assistente, e tem o Cloud Code,
que é a ferramenta focada em desenvolvimento de código, tá?
E aí você falou Cloud Cowork, você realmente usa o Cloud Cowork?
Não, eu uso para projetos, mas eu comecei a usar o Code para criar meus sistemas,
mas no mesmo navegador, porque fica no terminal,
mas não é aquela tela preta lá, que você digita comando.
Certo.
Não é aquela do Cowork, que fica a aba do chat, é do Cowork,
é isso, isso, é isso aí.
Isso, eu uso esse Code.
Isso, eu uso esse.
Certo, é, beleza.
Dá para mexer?
Dá, dá, só que eu vou falar isso na imersão, mais adiante,
que existem limitações consideráveis quando você utiliza essa interface,
que é o dashboard, que é o desktop.
E onde eu estou estudando, 900 reais aí, não vendeu nada.
Todo dia tem erro.
É, existe uma dificuldade bem grande aqui de relacionar da limitação, tá?
Eu vou falar os três níveis de utilidade hoje,
mas o nível 1 é você utilizar ele aqui, normal, certo?
Que é o nível do chat.
Depois, o segundo nível é você baixar o desktop.
O terceiro nível, que pode ser considerado igual o 4, né?
O nível 4, é você utilizar dentro do VS Code,
que é o que a maioria, inclusive, meus alunos preferem.
Abri aqui, abriu um projeto, carregou um projeto.
Esse aqui, que eu utilizo ele junto com o terminal,
e aqui tem também o terminal puro, digamos assim.
Esse aqui, WSL, tá?
Que eu uso de vez em quando, porém, por questão de,
por ser algo visualmente mais fácil,
eu utilizo também o VS Code, principalmente.
E aí, os alunos preferem o VS Code
por questão de todo mundo consegue baixar, tal.
Enfim, menos quem usa, também quem usa a Apple,
mas tem gente que usa a ARP lá do Apple, do iOS.
Isso, e a ARP é bom também.
Não, tá bom.
Obrigado, Bruno, obrigado mesmo pela atenção.
E vou tentar fazer a inscrição do outro também,
acho que complementa, hein?
Cara, o que eu vou mostrar hoje é a pontinha do iceberg.
Você tem uma noção, é.
Vocês vão conseguir criar um produto e agência com voz, tudo,
mas é só a ponta do iceberg.
Tá.
Não, beleza, obrigado.
Obrigado, pode tocar aí.
Beleza.
Então, galera, já vamos começar.
Acho que dá para mais alguns minutinhos aí
de, enfim, a gente trocar uma ideia, conhecer.
Então, eu vi a galera mandando mensagem aqui,
cara, o chat.
Mandando mensagem aqui.
Eu vi que tem programador.
Gerente de growth, diretor de marketing, gestor de tráfego,
infoprodutor, automatizar gestão de tráfego, Google Ads.
Tem gente iniciante que quer aprender, tráfego com IA.
Beleza.
Pô, tem bastante, bem variado.
Mariano, Subido Pro.
Tem gente de todo tipo aqui.
A galera do Cloud Code Architect.
Então, alguém quer fazer algum comentário
antes da gente tocar o barco aqui?
Oi, Bruno.
Pode falar.
Luiz falando aqui, tudo bem?
Tudo bem, prazer.
Cara, eu vi você no Instagram
e ontem mesmo já vi
e decidi adquirir, né?
Tanta imersão.
Já comprei também o arquiteto aí.
Chamou atenção a tua capacidade técnica, né, cara?
Tem um monte de influência aí
ensinando Cloud Code como se fosse qualquer coisa
e eu sou da área de sistema de informação, tecnologia
e como todo mundo, né, tá estudando aí o Cloud
e eu vejo, assim, uma falha muito grande das pessoas, né,
ensinando ali por...
Já fiz vários cursos na internet,
mas principalmente em relação à segurança,
à cybersegurança, né, cara?
A injeção ali de código de captura de cybercriminosos.
A gente viu semana que a Fortinet lá,
Firewall, a maior empresa do mundo, foi invadida.
E eu queria saber...
Dentro, eu não assisti ainda o teu curso aqui,
eu tô com ele aqui, né, comprei ontem,
do arquiteto,
mas se você foca algum módulo ali
em relação à segurança, né,
que é muito importante.
E se eu vou conseguir estruturar essa parte da segurança
em relação a também a segurança de, por exemplo,
eu criei um MCP,
conectou na minha conta do Facebook, cara,
eu tava detonando ali.
Peguei o Cloud Terminal
e criei dashboard,
anúncios ali,
o negócio criava 60 anúncios ali
em poucos minutos
e realmente é monstruoso, né?
Só que a minha conta do Instagram,
do Facebook, perdão,
que eu usei o MCP pra conectar,
ela foi bloqueada por excesso de automação.
E eu tinha até pedido pro Facebook
aquela parte...
Eu não sei te falar tecnicamente,
você deve saber.
Aquela parte que você fala pro Facebook, né,
que, olha, eu sou um desenvolvedor
e aumenta aquela parte do limit rate,
que fala, né,
que ele de 60 foi pra 9 mil,
um negócio assim que eu não sei te falar o que é.
Ou seja, eu aumentei a capacidade,
mesmo assim,
acabou bloqueando a automação, né?
Aí eu fiquei com o pé atrás,
porque é uma conta importante, né, cara,
que a gente tem da empresa há oito anos.
Eu falei, cara, tem que tomar cuidado,
porque vai que poderia ter levado um bloco,
blocado a minha conta
por ter feito alguma cagada, né?
E aí me chamou a atenção justamente
essa certificação que você tem,
essa prova,
e justamente essa parte do tráfego, né,
que se fala muito ali também,
do tráfego,
de conexão com o MCP,
com a meta.
E eu queria saber disso, cara,
essa segurança ali do meta,
porque eu quero continuar trabalhando
com o cloud,
com o meta,
e fazer, desenvolver coisa,
mas com uma segurança mínima
pra não perder a minha conta,
entende?
Que é muito importante.
Se puder me esclarecer alguma coisa.
Você lembra o MCP que você usou?
Cara,
eu usei aquele da meta ali,
mesmo desenvolvi ali no próprio cloud, né,
conectando,
e deu tudo certinho,
tava conectando certinho,
mandando pra meta ali.
O MCP,
o oficial da meta,
você usou?
Sim, sim,
na conta oficial da meta mesmo.
Tá.
E aí eu usei pra usar,
criou um dashboard, né,
ele criou aqui,
localhost,
um dashboard que eu ia acompanhando,
tal,
aí é,
tempo de retenção dos vídeos,
um negócio fantástico,
mas aí ele acabou bloqueando.
E aí eu fiquei a meio,
agora assim na dúvida, né,
se eu conecto de novo,
e bloqueio de novo,
cara,
porque eu não consigo entender
por que que, né,
bloqueou.
E aí eu tentei assim,
cara,
eu conectei o Metricol,
que é aquele conector
que tem no próprio cloud, né,
só que ele acessa
a minha conta do meta,
mas só pra fazer relatório,
sabe?
Uma coisa é subir campanha,
falar assim,
cara,
esse MCP que eu criei,
ele subia vídeo,
subia tudo, cara,
fazia tudo, né,
via qual que o vídeo
que tá performando,
pausava a campanha,
subia público.
Agora,
esse Metricol,
que é mais seguro, né,
que é um conector ali
do cloud,
e também tem um Windsor,
cara,
ele só puxa relatório,
esses dois conectores,
aí eu não consigo subir
campanha.
Então,
meu objetivo aqui hoje
é justamente
ver, né,
do profissional como você,
como que seria a forma certa
de estar fazendo isso, né,
e não fazer de uma forma
amadora,
porque só de consultar ali
os dados
ali do meta,
tá tranquilo,
mas eu queria realmente
subir,
fazer uma conexão aí
pra ser seguro, né.
Ah,
não foi por aí
que eu conectei
o meu MCP, tá?
Na época,
eu conectei,
era realmente um código aqui
que eu rodava
só no cloud code, né,
conectar a MCP,
e aí ele conectava
com o Facebook,
talvez,
já olhando agora
que você compartilhou a tela aí,
né,
tô vendo que você conectou ali
pelos connectors, né,
e é justamente isso,
de repente é por aí
que eu tenho que conectar,
e foi aí meu erro,
entendeu?
Uma coisa que me chamou
atenção é,
você falou que não conectou
por esse canal aqui,
certo?
Você conectou via
o padrão dentro do cloud code.
Isso.
Pode ser, tá,
se eu não me engano,
o conector oficial da meta,
ele não consegue conectar
como um MCP normal,
igual o Elso,
Pabase,
igual outros, tá?
Pode ser que você não tenha
usado o MCP oficial realmente,
mas algum MCP
da comunidade,
de alguém,
que criou,
botou o nome lá,
Facebook MCP,
e aí,
por isso,
pode ter dado
um pouco de problema.
Não,
foi o meu programador
que criou,
assim,
ele criou no VS Code,
que nem você mostrou.
Tá,
então,
não é o MCP oficial.
Não,
ele que criou.
Exato.
Pode ser isso, né?
Como ser,
esses quatro MCPs aqui,
eu criei,
eu que criei.
Certo.
E aí,
só que,
eu sou tech provider,
igual alguém comentou
nos comentários lá,
tem que ser tech provider,
exatamente.
Quando você trabalha
com qualquer API da meta,
você,
obrigatoriamente,
precisa ser um meta
tech provider
e você recebe
credencial,
aí eles analisam
tudo,
tem todo o processo
burocrático.
Porém,
existem APIs paralelas
hoje no mercado.
Então,
a galera descobre
formas,
tem sites
que é só de API
clandestina
e nesse aí
você consegue
o API de WhatsApp,
por exemplo,
que é Evolution,
que é API para o WhatsApp,
tem outras coisas também
dentro da API da Evolution.
Então,
isso é um risco,
realmente bloqueia.
Eu,
como eu disse,
eu sou metatech provider,
tenho um brother ali,
o Aleph Amaral
falou que também é,
e é exatamente para isso,
para você desenvolver
soluções personalizadas,
utilizando API oficial,
sem risco de banimento,
sem risco de bloqueio,
sem isso que de nada.
Certo?
Então,
o seu programador,
não falando que ele fez
algo errado,
isso é muito comum,
mas existe uma questão
documental da meta,
uma questão de compliance deles,
que exige que,
talvez ele,
enfim,
não saiba,
é muito comum
o programador
ser underground,
mas de você
não poder utilizar
APIs de terceiros
que não sejam
metatech provider.
Então,
muito provavelmente
foi esse o motivo
do seu bloqueio.
Entendeu?
É muito provavelmente.
E você falou também,
inclusive,
você falou de,
aumentou o tire
para, sei lá,
quantas mil requisições,
parece bastante
que é o caso
de uma API de terceiro,
como, por exemplo,
acho que é Magic API,
tem o Rapid API,
tem várias sites
que são focados nisso.
É,
ele usou uma tecnologia dele,
não sei se conhece,
Axel,
que ele desenvolveu
em A, X e O,
e também
tem um outro
que ele desenvolveu,
está usando esse
Evolution API,
que é um QR Code,
para conectar.
É,
isso não,
isso não é API oficial.
Tá,
entendi.
É,
eu estou aqui justamente
para aprender
a forma certa,
né,
API oficial,
para justamente,
que nem você aí.
Eu estou vendo que já,
já de bater o olho,
já vi que você usou
no Connector,
né,
e aí tem que criar
o endereço ali
e conectar, né,
personalizado,
e é tipo,
eu não sei fazer isso,
eu queria aprender
de forma correta,
entendeu?
sim,
isso,
hoje a gente vai
utilizar o MCP
oficial da meta,
e aí,
a gente vai usar
o MCP oficial,
esse aqui,
eles estão exclusivos
para os meus alunos
por enquanto,
lá do Cloud Code
arquitet,
tá,
é,
o,
mas a gente vai
usar hoje um que
qualquer pessoa pode usar,
que é,
deixa eu só,
vou puxar ele aqui,
que é o,
é um MCP,
e aí eu vou,
eu vou passar para vocês
daqui a pouco tudo,
mas fica tranquilo,
grande,
hoje a gente vai,
de fato,
a gente está aqui
para aprender,
tá,
é só porque,
eu,
você tinha comentado
o oficial,
e eu falei,
pô,
o oficial não gera bloqueio,
é difícil,
muito raro acontecer,
não,
beleza,
beleza,
e esses MCP aí,
como aluno do arquiteto lá,
eu consigo então,
consegue,
beleza,
show de bola,
obrigado,
imagina,
estamos juntos,
então,
aqui por exemplo,
aqui é a documentação
da meta,
meta connectors MCP,
links,
tudo isso aqui,
é tudo para utilizar,
e esse é o endereço
do MCP,
mas vamos,
já já a gente chega
nesse ponto aqui,
galera,
só para a gente
começar um pouco aqui,
daqui a pouco eu abro,
se alguém mais quiser falar,
mas só para a gente
avançar,
eu coloquei lá no,
tanto quem comprou pela Hotmart,
quanto quem comprou pela Rubla,
eu coloquei na descrição da aula,
dois arquivos que vai ser muito útil para a gente,
tá,
então,
sim,
dá para gerir vários clientes,
pelo menos terminal,
tranquilamente,
aqui,
eu vou abrir aqui,
só para mostrar para vocês,
pegar aqui,
para você,
para já adiantando,
para a gente ganhar um pouco de tempo,
basta você acessar lá,
a sua área de membros,
onde você adquiriu,
seja a Rubla ou Hotmart,
você vai acessar o primeiro módulo,
e nesse primeiro módulo,
você vai encontrar um arquivo zip,
você vai achar o arquivo zip,
zipado e a documentação,
para a gente conseguir,
para você,
esses documentos que eu vou passar,
a gente vai utilizar para o cloud criar para a gente,
só pegar aqui para mostrar,
vou mostrar aqui,
você vai encontrar em material complementar,
esse arquivo aqui,
files,
files imersão,
e guia de instalação,
você pode baixar os dois,
ok,
enquanto isso,
se vocês quiserem,
estão vendo a minha tela aí,
tudo certo,
está na Rubla,
pegar aqui,
podem baixar,
esses dois,
esses dois arquivos,
que eles serão muito úteis para a gente,
para a gente ficar,
para todo mundo ficar no mesmo,
no mesmo passo,
pode mostrar de novo,
por favor,
onde baixa na Hotmart,
eu realmente não estou encontrando,
vou mostrar só um segundinho aqui,
na Rubla,
você vai acessar aqui o primeiro módulo,
depois aqui,
link da imersão ao vivo,
e você vai achar esse arquivo aqui,
files imersão,
vou aproveitar,
subir um outro aqui,
já pego da Hotmart,
está no mesmo caminho,
está no mesmo caminho,
já achei aqui,
obrigado,
você achou também da Hotmart?
sim,
é a mesma coisa,
acessor de hoje,
está lá,
exato,
então você acha dentro aí,
e aí você pode baixar,
e,
já vou mostrar aqui como utiliza,
vou pegar o exemplo aqui,
do arquivo zipado,
copiar ele aqui,
só tirar uma dúvida aí galera,
todo mundo tem VS Code instalado?
eu ia até perguntar sobre isso,
se eu posso usar o cursor no lugar do VS Code.
Cara,
pode,
não tem nenhum problema,
é muito semelhante,
só que no exemplo aqui,
eu vou usar o VS Code.
tu vai ensinar a baixar,
instalar o VS Code,
que eu não tenho ele aqui.
Vou,
vou sim.
Tá,
beleza,
então,
obrigado.
Ó,
mandei o link aí,
ó,
lá nos comentários,
no chat,
dentro da,
da nossa imersão.
Tá,
só aproveitar e responder,
VS Code e o Windows PowerShell,
qual a diferença?
Cara,
o Windows PowerShell,
ele é um terminal,
certo?
Assim como o WSL,
assim como o Linux,
você consegue usar comandos diretos ali.
O WSL,
só de curiosidade,
ele significa
Windows Subsystem for Linux.
Então,
é uma adaptação
do sistema Linux,
linha de comando,
CLI,
para,
do Windows para Linux,
ok?
O VS Code,
ele nada mais é,
originariamente,
do que um gerenciador de arquivos,
um editor de arquivos.
E dentro do VS Code,
a gente consegue acessar o terminal,
tanto do PowerShell,
quanto do WSL,
que como eu falei,
é o Windows,
é o Windows Subsystem for Linux.
Então,
qualquer um que vocês forem utilizar,
você vai conseguir o mesmo resultado,
certo?
O que vai diferenciar,
às vezes,
é um pouco mais de dificuldade,
o VS Code,
ele vai ser um pouco mais didático,
depende muito da sua,
da sua,
como é que fala?
Familiaridade.
Então,
só para a gente ficar no mesmo,
né,
quem quiser fazer pelo cursor,
quem é programador e já sabe o que eu estou falando aí,
pode ficar sossegado,
não precisa,
né,
eu estou falando agora um pouco para a galera mais liga.
Então,
aqui você vai,
acho que qual a diferença entre usar direto no terminal e usar com extensão no Cloud Code.
A extensão no Cloud Code,
dentro do lado,
ela vira meio que um chame,
cara,
é muito semelhante,
vai mudar quase nada,
tá?
pode ficar tranquilo,
ele meio que também funciona como se fosse terminal.
Então,
só para mostrar,
você vai fazer a instalação aqui,
certo?
Por esse link que eu mandei para você,
de acordo com o seu sistema operacional,
e aqui,
no meu caso,
será o Windows,
tá?
Eu não vou clicar porque já está instalado,
mas quando você baixar,
vai aparecer o instalador,
depois que ele baixar,
você vai clicar em executar,
e aí,
você vai conseguir,
é só,
NEST,
NEST,
NEST,
avançando,
ele vai conseguir.
Só uma questão importante para mim,
olhei no Rubla e não tem a imersão lá,
vai disponibilizar para nosso CSA?
Sim,
o galera que está,
galera que é do Cloud Code Architect,
vocês receberam um e-mail com o novo acesso da Rubla,
da Hotmart.
Eu migrei minha área de membros para a Hotmart, tá?
Só para vocês saberem.
Está mais completo lá,
inclusive,
já vou incluir o módulo do,
o novo módulo de Codex Architect.
Então,
enfim,
aí,
ok,
você,
cara,
você pode utilizar o antigravity e tudo,
só que o antigravity nada mais é do,
né,
seria o equivalente a você usar o Cloud Code,
vai,
depende muito aí.
Cara,
faz o,
você pode utilizar,
os comandos são os mesmos,
por trás de tudo isso que eu estou falando,
vai rodar o Linux,
certo?
Que é a linguagem universal de desenvolvimento.
Então,
tudo isso aí a gente consegue utilizar.
Ó,
então,
só para a gente continuar,
quando você baixar,
vai aparecer para você
uma tela igual a essa.
Beleza?
Vai haver uma tela semelhante a essa aqui.
e aí,
para que você consiga rodar alguma coisa,
você precisa abrir um projeto,
tá?
Você pode criar um projeto,
que se você quiser,
ou você pode usar o projeto que você já tem,
no que você está desenvolvendo.
Você vai clicar Open Folder,
e você vai escolher o projeto que você quer utilizar.
No meu caso aqui,
eu vou criar um novo,
vou chamar de imersão,
underline,
imersão agência,
20.06.
Ok?
Vou selecionar esse aqui.
Ele abriu o projeto.
Ele abriu o projeto aqui.
Está vazio,
não tem nenhum arquivo ainda.
E agora,
aproveitando,
você vai
lá no seu arquivo
que você baixou,
igual eu mostrei,
lá onde encontra,
lá no...
Vou pegar aqui também.
É que o meu está na área de trabalho
que eu já tinha usado.
Vou pegar ele aqui.
Você vai pegar esse arquivo aqui,
Files, imersão,
igual você já tem.
Eu vou
copiar ele,
colocar ele dentro
lá do projeto
que eu abri.
Aqui,
deixa eu ver onde eu coloquei.
Aqui,
imersão agência.
Coloquei ele aqui
e eu vou agora
descompactar ele.
Você provavelmente
aí vai ter
o Inrar
ou algum outro,
né?
O que você já utiliza.
Você vai clicar
em extrair tudo
e vai...
Você pode colocar...
Já estou dentro aqui,
Files, imersão.
Ele vai criar um diretório
Files, imersão.
Eu vou
só trocar ele
para a raiz.
Ao invés de ser
nesse que eu coloquei,
voltar aqui,
eu vou colocar
na raiz
do projeto.
Ok?
E extrair.
Ele abriu aqui.
se eu voltar lá
no meu projeto
do VS Code,
os arquivos estão aqui,
tá certo?
Eu vou
deletar o arquivo
original zipado,
não vamos mais
usar ele.
E aí,
esse processo
que a gente fez aqui,
isso é só
o preâmbulo, tá?
Pode ficar tranquilo,
a gente vai fazer tudo
passo a passo depois.
Porém,
eu criei dois arquivos
aqui que vão facilitar
a nossa vida.
Aqui,
você vai...
você pode usar
o comando
ctrl
aspa única
que ele vai abrir
o terminal
do VS Code.
Ok?
Lá no seu teclado,
ctrl
aspa única
ou dupla,
que é aquele
sinal aqui.
Você vai apertar
uma vez,
ele vai abrir
o seu...
aqui o seu...
o seu terminal
dentro
do VS Code.
Depois,
se você tiver
no Linux,
você vai usar
esse arquivo
aqui.
Se você tiver
no Windows,
no PowerShell,
você vai utilizar
esse arquivo
aqui de cima,
que tem esse símbolo
aqui
do PS1.
Eu vou
copiar
aqui,
cop,
relative,
path,
eu vou
colar ele aqui
e, na verdade,
aqui na frente
eu vou colocar
ponto,
barra,
tá?
Quando você
executar ele,
ele vai
abrir
todos os sites
que a gente
vai precisar
depois criar
conta.
Tá?
Deixa eu ver
se eu estou
no PowerShell,
ele abriu,
só que ele abriu
aqui, ó.
Tá vendo?
Eu vou fazer
de novo
para vocês
verem
ele abrindo.
isso aqui
para a gente
esses sites
aqui
é onde
você vai
precisar
criar
conta.
Vou
dividir a tela
para vocês
poderem ver.
Ó,
você vai
digitar
igual eu mostrei,
só apagar
e fechar
isso aqui,
e aí
quando você
der Enter,
ele vai
abrir
todos os links
que a gente
vai usar.
Ok?
Depois,
você vai
poder
criar
conta
em cada um
deles,
e eu vou
explicar o que
cada um é.
Mas deixa aí,
por enquanto.
Beleza?
Deu para entender?
Alguém ficou
com alguma dúvida?
Entendi
sem dar.
Oi?
Entendi
tudo
sem dar.
Entendi,
entendi.
Fala,
Renatão,
como é que você
está,
velho?
Tu vai
repetir o processo
da pasta
que tu adicionou
no início?
Você fala
do arquivo
zip?
Isso,
para colocar
eu tenho
uma pergunta,
desculpa.
Você faz
que você
postou
o
documento
com
os links,
você faz
dentro
de
VS Code?
Como faz?
Que não
entendi.
Você não
entendeu
os documentos
ou como
baixar o
VS Code?
Não,
não,
não,
não.
VS Code
eu tenho,
sim?
Estou
procurando
agora
os
files,
você
posou
dentro
da
carpeta
de
VS Code
ou de
Cloud
Code?
Eu não
entendi.
Tá,
eu coloquei
dentro do
VS Code,
dentro do
diretório,
da pasta.
Pode ser?
sim,
sim,
sim,
sim,
sim,
entendi,
entendi agora.
Dentro da pasta
e a pasta
tem os links.
Tá sem áudio,
Bruno,
você tá sem áudio.
Voltou?
Ah, sim, sim,
voltou, voltou.
Obrigada.
Então, vou só refazer
para ficar claro
caso alguém tenha
perdido aqui.
Eu vou,
deixa eu abrir o chat
aqui para ver se eu consigo
mandar os arquivos
diretamente
para vocês.
Ele não permite
aqui anexar.
Eu vou,
eu vou fazer o seguinte,
eu vou colocar ele no link
do Drive
e aí fica mais fácil
para vocês.
Aí basta você
baixar direto
do link.
Caso alguém
tenha ficado
com alguma dificuldade
nessa parte.
Vou pegar aqui
só o meu Drive.
Fazer o upload
dos arquivos.
Uma pergunta,
Bruno.
Pode falar.
Não vai destruir
nada dos projetos
que já existem
instalados dentro
do VS Code
e do Cloud
que já estou usando, né?
Não.
Basta que você,
para você garantir
basta você...
Pode falar?
Ou dizer que ele
não estrague nada, né?
Coisas assim.
Não, não.
Assim,
a única forma
de você prejudicar
é você,
se você abrir
o seu próprio projeto,
ele,
mesmo assim,
ele não tem nada
que apaga nada.
Ele não pode
ficar tranquilo.
Se você quiser
ter certeza
que não vai ter problema,
você cria um novo,
uma nova pasta,
um novo diretório.
estou fazendo
upload da pasta aqui
e vou mandar para vocês.
ele puxou os arquivos.
vou mandar aí no chat.
Eu tenho que mandar os arquivos
dentro da pasta
depois que a gente descompacta
ou dentro da pasta
lá na pasta
que a gente criou
no VS Code?
Isso,
você coloca dentro
do seu projeto.
Mas fora da pasta?
Pode ser dentro,
não tem problema.
Tá,
mandei o link aí.
Quando vocês baixam,
todo mundo colocar
na mesma pasta,
só para ver,
vou fazer aqui,
mandei o link,
clica no link,
ele vai abrir isso aqui,
certo?
Você vai marcar os três arquivos,
vai clicar aqui nesse botão,
baixar.
preparando aqui.
Está preparando aqui.
Bom que está rápido.
Ele baixou,
ele baixou um arquivo zipado,
significa que ele está compactado.
Ele baixou aqui.
Aí,
eu posso,
aqui está o diretório
que eu tinha criado.
Diretório,
só para ser,
diretório é igual
pasta de arquivos.
Eu posso,
simplesmente,
copiar
esse arquivo.
Tem outras formas de fazer,
mas só para vocês entenderem.
Colei,
dentro do diretório
da pasta
que eu tinha acabado de criar.
Aqui eu vou,
botão direito,
extrair tudo.
E,
eu posso colar diretamente,
deixar nesse arquivo
que ele colocou,
só que,
a única coisa que eu fiz de diferente
foi,
eu quis colocar uma pasta antes,
quis colocar aqui,
ó.
E aí,
selecionar.
E aí,
extrair.
Vou substituir,
porque os arquivos,
eu vou substituir,
porque já tinha,
já estava na minha pasta.
Isso aí,
pronto.
Depois,
basta apagar o arquivo,
o arquivo zipado,
diretório é a pasta zipada.
Quando você voltar lá no VS Code,
se você tiver dentro do arquivo,
do projeto que você criou,
né,
que eu mostrei ali criando,
você vai ver os três arquivos
aparecendo assim.
E quando você ver esses arquivos,
você vai,
você vai aqui
usar o comando
ctrl,
aspas duplas,
uma vez,
ele abre
PowerShell.
Se você tiver
no Linux
ou WSL,
vai aparecer assim
para você,
diferente,
um pouco.
E aí,
os dois,
das duas formas,
funciona.
Das duas formas,
você pode,
para você não precisar escrever,
você pega aqui
copy
relative path,
cola.
Aqui foi,
na verdade,
eu peguei isso aqui,
esse aqui é o sh.
O sh,
ponto sh,
é para Linux.
Então,
eu vou vir aqui,
ponto barra,
e se você utilizar
PowerShell
ou Windows,
você vai copiar
esse aqui,
que tem o símbolo azul,
ps1.
e aí,
você vai colar,
ponto barra,
qualquer um dos dois
que você apertar,
ele vai abrir
as cinco,
as cinco janelas.
Ó,
vou apertar aqui.
Ele abriu,
automaticamente,
todas as cinco janelas.
isso aqui,
eu vou falar depois
o que cada uma é.
Vou fechar aqui só.
Vou dar aí só cinco minutos
para vocês fazerem isso.
Eu vou no banheiro rapidinho.
E aí,
vocês vão fazendo isso
para a gente voltar
e continuar
primeiramente falando
sobre os conteúdos
teóricos aqui.
A gente vai falar
sobre ponto cloud,
skills,
agents,
primeiramente
conteúdo teórico.
Mas deixa lá
enquanto isso.
Tá?
Já volto,
rapidão.
Quem tiver dúvida aí,
pode mandar nos comentários também.
Oi.
Oi.
Oi.
Oi.
Oi.
Oi.
Oi.
Oi.
Oi.
...
Voltei. Todo mundo conseguiu? Podemos seguir?
Eu vou colocar na abertura do SH, por favor. Copy relativo PATH, depois faz o quê?
Já vou voltar ali. Deixa eu só organizar minhas telas aqui.
Deixa eu só organizar minhas telas.
Deixa eu só organizar minhas telas.
Deixa eu usar minhas telas.
Deixa eu usar minhas telas.
Deixa eu usar minhas telas.
Deixa eu usar minhas telas.
Deixa eu usar minhas telas.
Deixa eu usar minhas telas.
Deixa eu usar minhas telas.
Olha.
Na última parte...
O que eu falei do Relativo PATH é só para você pegar o nome do arquivo.
Aqui é o lado do WSL ou Linux.
E aqui é o lado do PowerShell.
O arquivo que você utiliza no PowerShell é o que é o final .ps1.
E aí, aqui, Copy Relativo PATH, que ele pega só o nome, tá?
E aí você cola.
Depois você volta lá no começo, ponto barra, e aí você pode dar Enter.
Ele vai abrir os links lá que eu mostrei.
E a mesma coisa para o Linux.
Só que o final do Linux é .sh, ponto barra.
E aí, com isso, ele vai abrir todos os sites.
Isso vai servir para você, depois, criar suas contas.
Aqui, para você ser a conta do servidor, criar a conta do banco de dados, tudo isso.
Bruno, para que serve tudo isso?
Para você criar uma solução profissional que você pode utilizar tanto para você quanto
para você vender para outras pessoas, certo?
Para os dados, cache.
Eu estou no VSCode no Mac.
Eu fiz aqui o procedimento, abri e fiz o ponto barra nesse .sh, é esse?
.sh, você está no Mac e você provavelmente é Linux.
Então, você é esse aí.
Funcionou para você?
Ainda não.
Você tem que colocar o ponto barra na frente do nome.
Perfeito.
Mas ele deu aqui um Mission Demide.
Exatamente, para mim deu a mesma coisa.
Eu copiei para o diretório, criei uma pasta, executei consulto, permissão de root e deu permissão negada.
Ah, você colocou.
Ah, tá.
Pediram a senha para vocês, não foi?
É, mas eu informei minha senha, entrei consulto e mesmo assim deu permissão negada para instalar o OpenStacks URS.
Tá.
Você é o seguinte, você está dentro do VSCode?
Estou dentro do VSCode.
Você tem que fazer o seguinte, você fecha o seu VSCode.
Beleza?
Beleza?
Beleza, vou seguir.
Aí você vai no ícone do VSCode.
Aqui, cadê?
O meu está aqui, ó.
Do seu navegador, aí do seu...
Da sua tela, tá?
A área de trabalho.
Você vai clicar com o botão direito.
E aí você vai executar como administrador.
O Guilherme mandou um comando no chat que também, pra quem tem informação negada, roda.
Ó, e aí você vai clicar em Trust, Folder and Continue.
Mesma coisa aqui.
Ok.
Agora você está com permissão de administrador dentro do VSCode.
Quando ele pedir a senha e você colocar a sua senha, ele vai aprovar.
É, no caso do Mac, eu não tenho essa opção aí.
Só que quando eu abri o arquivo, o projeto, ele me perguntou se era Trust.
Eu marquei que sim, mas parece que não funcionou.
Tá.
Eu vou compilar os links e mandar pra vocês aí direto.
Bruno, dá pra mandar no chat?
Vou mandar.
É exatamente isso que eu ia fazer.
Ponto aqui, barra.
Você pode fazer o seguinte, ó.
Ponto barra, ele já completa.
Aqui ele puxou o PS1, tá certo.
Ops.
Deixa eu ver se ele vai rodar aqui.
Rodou.
Então...
Aqui...
Ok.
Vou mandar aí pra vocês.
Aqui o VSCode, né?
Que vocês já têm.
Deixa eu ver esse cara daqui.
Fica mais limpo.
Tô mandando aí no...
Tô mandando aí no...
Bruno, o Clevers acabou de mandar ali no chat o link de todos eles.
Boa.
Boa.
É isso, o Pabase, o Obstache, o Flyo, o Cloud Code.
Tem a Versa, o GitHub, o Eleven Labs, o Zend, o...
E a plataforma do OpenAI.
É isso, né?
Isso, correto.
Exatamente.
Ele mandou todos, ó.
Boa.
Perfeito.
Aí vocês podem deixar isso aqui stand-by por enquanto.
E pra que a gente possa seguir.
Então vamos lá, galera.
Continuando aqui.
Como é que faz pra abrir todas as pastas de uma vez na internet que eu não consegui?
Só uma por uma.
Então, é porque você tem que executar o arquivo.
Você tá usando o Mac?
Não, no Windows.
Eu executei o arquivo, abriu a lista com todas as...
As LANPs, né?
Os links, mas eu não consigo abrir direto pro navegador.
Mas você conseguiu executar o arquivo?
Sim, executei.
No VS Code apareceu todos os links lá.
Esquisito.
Você tá usando PowerShell ou WSL?
PowerShell.
Você tem WSL instalado ou você não sabe?
Eu acredito que não.
Não sei também se tem instalado.
Tá, Lef.
Pede diretamente pro Cloud executar.
Executa esse arquivo na pasta tal e ele abre tudo pra você.
Pá, se você quiser abrir pra ele...
Eu posso abrir uma por uma também aqui, não tem problema.
Tá.
Pensei que era só um comando pra ser mais fácil, tá bom?
É, isso aí, exatamente.
Ele é só um comando pra abrir, pra depois você conseguir...
Cria conta, fecha.
Cria conta e tal.
Então, aí aqui, esse guia, ele também já tá disponível pra vocês aí.
Eu vou atualizar o arquivo...
Na verdade, todos já conseguiram baixar lá.
Também eu tinha colocado dentro do negócio lá que eu mandei pra vocês, lá dentro da Hotmart da Ruba.
Tem também o arquivo de... o PDF, tá?
Que é esse arquivo aqui.
Ok?
Aqui você tem todos os comandos que a gente vai utilizar também.
Todos os comandos centralizados aqui.
Ok?
Vai ser Ctrl+C, Ctrl+V.
Mas muitos deles, o próprio Cloud vai executar pra gente.
A gente, no máximo, só vai precisar baixar o WSL.
Caso quem não tenha, no Windows...
Na verdade, ele já tá pré-instalado pra vocês, se você tem o Windows.
Só que aí você tem só que ativar.
Você vai criar uma senha lá de administrador.
E aí, aqui...
Aqui depois, deixa eu ver...
Que não vai precisar.
Mas vamos lá.
Vamos primeiramente falar da parte teórica.
Pra depois a gente ir pra essa parte prática.
Então, vamos lá.
Vou começar a tocar o barco aqui.
Deixa eu só puxar aqui.
Ok.
Renatão, você vai aprovando aí, caso alguém peça pra entrar.
Demorou?
Se você tiver ainda aí na...
Acho que não sei se o Renatão tá.
Ah, ele tá sim.
Renatão, você tá mutado.
Não sei se você respondeu.
Mas aí, se alguém pedir pra entrar, você libera por gentileza.
Então, vamos lá.
Imersão.
Nosso foco aqui é:
construa uma agência de tráfego pago que trabalha sozinha 24 horas, 7 dias na semana.
Tá?
A gente vai conseguir fazer isso aqui.
São times de agentes que hoje, pra gente focar no que a gente quer fazer,
nós vamos construir um time de criação de campanha,
um time de monitoramento de performance das métricas e um time de edição.
Esses times podem rodar pra diversos clientes.
E a gente vai ver como fazer isso.
Então, vamos lá.
Só que a gente tem que entender isso aqui, pra você conseguir, de fato, concluir.
Aqui, você pode...
Tá, vou começar aqui e depois a gente vai pra lá.
Aqui, vou começar falando sobre Cloud Code.
Que a gente, na verdade, né, enfim, eu já falei disso aqui, tá?
Depois, quem quiser saber, eu sou arquiteto de software há 10 anos, mais ou menos aí,
dentre, né, que eu já fui desenvolvedor, programador.
Eu sou Cloud Certificate Architect.
Eu sou o único do Brasil que fala de Cloud Code que tem esse certificado,
que é da própria Antropic.
É o único certificado oficial da Antropic.
Além disso, a minha empresa, ela é Tropic Partner.
Ou seja, no nome correto, é Antropic Partner Network.
Que são empresas no mundo todo que fazem parte do ecossistema da Antropic.
MetaTech Provider, tem um brother aí que também é.
Faz parte também do programa Google for Startups.
E também faço pós-graduação na PUC, finalizando mês 10 agora.
Sobre arquitetura de software.
Arquitetura de software, cyber security e também data science.
E tenho 12 produtos meus em produção.
O que significa em produção?
São produtos que são disponíveis pro mercado.
Que as pessoas podem acessar, comprar assinatura.
Enfim, que são de fato produtos que são vendidos e comercializados.
E por isso que eu tenho a autoridade pra falar desse assunto.
De desenvolvimento.
Que eu não sou nem só um dev técnico que só sabe da função específica.
Mas também sou um empresário que desenvolve minhas próprias soluções.
Então, tem esse lado mais de business, né?
Então, ok.
Seguindo.
O que a gente vai construir hoje?
Uma agência de tráfego 100% automática.
Os agentes fazem o trabalho e você opera o painel aqui no sentido de, se você quiser deixar eles no automático, você pode.
Mas, se você quiser também comandar, gerenciar, saber ali, monitorar o que eles estão fazendo, você vai poder também pelo painel.
Então, eles criam, monitoram e otimizam.
É o ciclo da gestão de tráfego.
Pra você ter campanhas que vão vender, que vão gerar resultado pra você.
Aí, não sei se o Renato respondeu.
Deixa eu puxar aqui, só pra ver se alguém pediram pra entrar.
Tá, vou deixar aqui aberto.
Se pedir, eu libero.
Então, ok.
Seguindo.
São quatro etapas que nós vamos falar hoje.
Primeiramente, cloud code.
Depois, vamos falar sobre stack.
Pra quem não sabe, stack é tipo um...
É como se fosse o plano de tecnologias que a gente vai utilizar.
Tanto de... pode ser linguagem de programação, pode ser as tecnologias para desenvolvimento local, tá?
Então, o famoso local host e também as tecnologias e soluções que a gente vai utilizar pra colocar o nosso produto no mercado.
Depois, vamos falar da agência 24 horas e um passo a mais quem quiser depois no final.
Então, cloud code.
Ele é um agente no sentido de... no sentido técnico.
Essa palavra agente, hoje em dia, ela é muito discutida.
O sentido real dela.
Mas a gente pode considerar agente é uma entidade.
E aqui a gente, né?
Chamando a inteligência artificial.
Que atua na realização de alguma tarefa.
De alguma ação.
Então, é um agente.
É diferente de uma IA de...
Uma IA de chat.
Que você conversa com ela.
Ele não é um agente.
Uma IA de...
Quando você tá falando com ela lá no chat, ela não é um agente.
O agente, ele se torna um agente quando ele executa alguma ação.
Seja externa ou na sua própria máquina.
Então, continuando.
Quem tiver qualquer dúvida, é só levantar a mão aí também, tá?
Cloud code.
Ele não é autocomplete.
Ele é um agente.
O agente escreve a intenção.
Ele lê projeto.
Escreve e roda.
Ele realiza ações.
Aqui, você tem que entender.
Se você é programador, tá?
Muito programador tem alguns mais antigos.
Tem uma certa resistência no sentido do desenvolvimento agente.
Então, quando você...
Quando você começa a usar o desenvolvimento agente, que é usar as IAs para codar.
Para você codar é gerar código.
Você sai do papel de Dev Junior.
Que é o cara lá que cria código, testa e tal.
E você passa a ter a visão de arquiteto de software.
Que é o cara que planeja o que precisa ser feito e que tem que entender de soluções.
Para que aquilo se torne realidade.
Que saia daquela tela de código e passe a se tornar um produto comercializado.
Tá?
Ou também o engenheiro, que vai ter uma visão um pouco mais técnica ainda.
Não tanto de negócio, né?
E para a gente entender falando aqui do Cloud, da Anthropic.
Ela tem três principais modelos.
Recentemente, vocês ficaram sabendo do Fable.
Que é a versão com guard rail.
Que é com travas de segurança.
Do Mythos.
Que é um novo sistema.
Uma nova família, melhor dizendo, de modelos.
O Mythos, ele é...
Ele foi a Anthropic.
Embora a Anthropic não tenha revelado como que ele foi criado.
Mas ele tem uma especialização muito focada em...
Muito superior em soluções de problemas lógicos.
E também em cibersegurança.
Tanto que o governo americano, ele barrou, né?
Vocês ficaram sabendo que ele barrou o modelo Fable.
Que é, como eu falei, é igual ao modelo Mythos.
Só que com medida de segurança.
Porque a galera da Amazon e de outras empresas.
Testaram e conseguiram burlar os guardrails do Fable.
Então, a Anthropic falou, tá seguro, pode usar.
E aí, os caras foram lá, testaram e falaram.
Ó, a gente conseguiu fazer.
Ele criou uma receita de bomba química.
Isso, de fato, aconteceu.
Por isso que eles...
O governo americano foi lá e mandou voltar.
E aí, a gente tá aguardando aí.
Ver se consegue liberar novamente.
Mas, aqui a gente tem uma definição clara.
O Opus é o modelo mais complexo atual.
Sem ser o Fable e o Mythos.
Da Anthropic.
Ele é muito bom para atividades complexas que demandam raciocínio.
Por exemplo, você precisa refatorar.
Refatorar é você reconstruir de outra forma um projeto grande.
Você usa o Opus porque ele vai planejar tudo aquilo.
E ele vai usar toda a capacidade dele complexa de raciocínio
para encontrar o melhor caminho.
É o exemplo.
O Sonnet, ele é um equilíbrio meio termo entre rapidez e a complexidade de raciocínio.
Bruno, o Opus é o melhor.
Ele é mais caro também.
Eu tenho que usar sempre ele?
Não necessariamente.
Porque, como eu falei, ele é pesado.
Ele é mais devagar.
Então, aqui ele abre mão um pouco da velocidade para ter mais poder de processamento.
Para ser mais inteligente.
Raciocinar mais.
Porém, ele é mais lerdo.
Você vai usar...
Não faz sentido você usar o Opus para como uma IA que vai responder o WhatsApp, por exemplo.
Não faz nenhum sentido.
Você vai jogar dinheiro fora e vai ter delay desnecessário.
Delay é uma demora no tempo de resposta.
O Sonnet, ele é um bom equilíbrio.
Ele pode...
É muito utilizado.
Eu hoje...
Poucas vezes eu uso o Raico.
Daqui a pouco a gente vai falar dele.
O Sonnet, ele é mais...
Ele é...
Como eu falei, ele é um equilíbrio.
E ele é muito bom para gerar código.
Então, a gente vai falar depois sobre uma forma de você configurar lá nas configurações
do Cloud Code, para você ter o Opus planejando e o Sonnet realizando para você.
Então, ele vai ser inteligente e você vai economizar muito token e dinheiro com isso.
O Raico, ele é muito rápido, porém, ele não é bom para raciocinar.
Ele não pode decidir nada.
Ele só pode realizar.
Eu uso o Raico para soluções de WhatsApp.
Então, eu não sei quantos de vocês falaram com o Ultron lá no chat.
O Ultron, ele usa Raico.
Tá?
Depois eu abro aqui uns produtos meus para vocês verem.
Então, o Ultron, ele usa o modelo Raico, que é para poder falar e responder mensagens, etc.
Até aqui, alguma dúvida?
Seguindo então.
Agora, falando mais da parte técnica, da anatomia do Cloud Code.
Tanto o Cloud Code, quanto o Codex, quanto o antigravity, todos eles, enfim.
Eles têm a Open Cloud também.
Eles têm isso aqui muito parecido.
Só vai mudar o nome.
Ok?
Na verdade, o Codex tem algumas variações também, mas é muito semelhante.
Então, aqui, você tem o .cloud, que é o diretório, é a pasta, onde esses arquivos e diretórios são armazenados dentro do seu projeto ou dentro da sua máquina.
A gente vai falar da diferença deles daqui a pouco.
O Cloud MD, aqui ele chama de memória, mas é mais que isso.
O Cloud MD, ele é onde você coloca todas as informações que vai servir para todas as sessões que você abrir do Cloud.
Uma sessão é, quando você abre uma conversa com o Cloud, aquilo é uma sessão.
Então, toda vez que você abre uma nova sessão, uma nova conversa, o Cloud MD é carregado inteiro nessa sessão.
Então, aqui, tem que ser apenas conteúdos que sejam reutilizáveis em todas as conversas e também de forma enxuta, para você economizar também.
E também manter a consistência.
Então, aqui, o que que a gente bota no Cloud MD?
A gente vai colocar padrões de arquitetura, as tecnologias que a gente vai utilizar.
Você vai colocar onde cada arquivo fica, se você já tiver isso pronto.
E, Bruno, isso aqui é difícil de criar.
Se você criar na unha, dependendo do projeto, é.
Só que tem um comando que a gente vai ver na parte prática, que é o barra init, que ele cria o Cloud MD para você, baseado no seu projeto.
O settings.json é onde você vai definir algumas configurações e permissões, até onde o Cloud pode ir, o que que ele pode acessar, o que que ele pode fazer, qual modelo padrão ele vai utilizar.
Tem diversas, se ele vai ter memória habilitada ou não.
Tudo isso a gente configura aqui nos settings e também os hooks junto.
As skills, nada mais são do que habilidades, superpoderes que a gente vai pôr para ele.
Então, aqui a gente, por exemplo, a gente consegue...
Só liberar aqui.
A gente consegue...
A gente consegue aqui, sei lá, por exemplo, eu vou mostrar para vocês a skill de criação de imagem.
Nessa skill, eu ensino como que o Cloud vai utilizar um outro modelo, que é o Image 2, lá da OpenAI, para criar uma imagem.
Então, eu vou ensinar ele.
A diferença da skill para o Cloud MD, uma das diferenças principais, é que o Cloud é carregado sempre, a skill é sob demanda.
Ou seja, o Cloud é que vai decidir se ele vai carregar a skill ou não.
Na verdade, parte da skill é carregada sempre.
A gente vai ver depois em detalhe.
Os hooks são arquivos de scripts, de código, que são executados independentemente do Cloud querer ou não.
E aqui tem alguns tipos.
Tem start session, que é o início da sessão.
Pre-to-use, post-to-use e stop.
Mas a gente vai ver depois.
Os agents são...
Ou melhor, o termo correto é sub-agent.
O sub-agent, ele é uma entidade que executa uma tarefa dentro da sessão do Cloud principal.
E essa tarefa, ela deve ter começo e fim e, por natureza, ela tem um contexto separado.
Isso aqui serve para você manter o contexto principal limpo, manter ele organizado e também manter a eficiência.
Depois eu vou falar exemplos que vai ficar mais claro.
E o mcp.json, você coloca as conexões externas, como Supabase, Versa, outras que você quiser colocar.
Então, vamos seguindo aqui.
Deixa eu habilitar o chat aqui.
Ou habilita o chat, ou...
Deixa eu ver.
Se alguém mandou alguma coisa.
Esse PDF que você está apresentando, tem onde a gente baixar ele em algum lugar?
Esse aqui é da apresentação, ainda não.
Mas tem esse aqui, que são os comandos, tá?
Aliás, deixa eu ver aqui, peraí.
Eu já mando para vocês também.
Eu acho que eu tinha pedido para ele gerar.
É esse mesmo.
É esse mesmo.
É o mesmo.
Mas no final eu dou para você essa apresentação também.
Então, ok.
Seguindo.
Então, eu já falei um pouco sobre cada um.
Agora, vamos entrar em detalhe.
O Cloud MD, ele tem alguns tipos.
Os principais são na nível de organização.
Então, eu vou abrir aqui o terminal.
Não se assustem se você não é programador com o terminal, tá?
Usei o comando de PowerShell.
Aqui, ele está no arquivo C.
O arquivo C é o equivalente ao arquivo normal do PowerShell, que é o C, que é o principal, que já vem na máquina.
Eu vou, primeiramente, usar o comando CD.
Vou usar aqui o comando CD e o sinal do Tio, para a gente ir lá para a raiz do nó da nossa máquina.
Dentro aqui desse diretório, desse aqui, é onde você vai encontrar a origem do sistema.
Se eu usar o comando aqui, ls-la, ele vai listar todos os diretórios e arquivos do meu, aqui do meu sistema.
E você pode encontrar aqui, ó, o ponto cloud.
Vou só habilitar aqui.
O ponto cloud, que é o que eu tinha a falar, um dos, né?
Que é a nível da sua máquina.
Então, aqui, se você fizer o mesmo caminho que eu fiz, você vai chegar na mesma, algo muito semelhante a isso.
Vai ter todos os arquivos da sua máquina.
Se você já usou o cloud code alguma vez, ele vai ter criado esse arquivo para você.
Esse diretório, na verdade.
Então, só para...
Aqui, só para exemplificar.
Esse aqui que vocês estão vendo, que é a origem da minha máquina, é esse aqui.
Global.
Ele serve para você...
E tudo que você colocar dentro daquele cloud MD, vai servir para todos os projetos.
O que é um projeto?
É o que você abriu no VS Code.
Se abriu no VS Code, é um projeto.
Ele está...
Tudo que você...
Ele está...
Tudo que está aqui, engloba o que está aqui.
A gente vai entender mais daqui a pouco, de forma mais visual.
Então, você tem o ponto cloud, que é o que a gente está falando.
Aqui, no nível global, que é dentro da sua máquina.
E a nível de projeto.
Deixa eu abrir dois terminais aqui.
E aí, vai ficar mais prático.
Esse aqui é o nível...
Esse aí, show, entrar dentro do cloud.
CD.cloud.
Aí, aqui, deixa eu catar o...
LS...
LS...
Só menos A mesmo.
E aqui, vou usar o WSL.
CD...
CD Projects.
Não precisa...
Isso aqui não precisa me acompanhar, não.
Só estou abrindo aqui para mostrar para vocês.
LS menos A.
CD...
Teste alguma coisa.
E...
LS...
menos...
Ops.
Então, aqui, ó.
Isso aqui.
Estou na raiz do meu projeto.
E aqui, eu estou na raiz da minha máquina, desculpa.
Estou na raiz da minha máquina.
E aqui é um outro dentro do meu projeto.
São dois clouds.
Qual deles é usado quando a gente inicia uma sessão?
Os dois são usados.
Só que existe uma diferença.
Aqui, eu vou colocar todas as informações que podem ser usadas em todos os projetos.
Então, digamos que eu sou o Bruno e eu gosto de usar só Python, que é uma linguagem de programação.
Eu vou colocar aqui que todos os projetos que eu for utilizar tem que ser em Python, não importa o que seja.
E aqui, eu posso colocar...
Aqui, eu também posso colocar se eu quero que a arquitetura seja X, Y, Z.
E aqui, eu vou colocar informações que sejam apenas desse projeto que eu estou desenvolvendo.
E aí, tem um negócio interessante.
Se as informações que eu colocar aqui a nível do usuário forem diferentes da que eu colocar aqui a nível do projeto,
a informação que está no projeto prevalece sobre a nível de usuário.
Quanto mais perto do projeto, mais prioridade essa informação vai ter.
Ou seja, aqui eu digo que eu só quero usar Python, que é a linguagem de programação.
E aqui, eu digo que eu quero usar full JavaScript, que é 100% JavaScript, que é uma outra linguagem de programação.
O Cloud, ele vai usar essa informação aqui quando ele identificar que existem informações conflitantes.
Ele vai usar que está no nível de projeto.
Então, se aqui está dizendo que é Python e aqui está dizendo JavaScript, o Cloud vai dizer que é JavaScript.
Porque aqui está mais próximo.
Então, existem esses dois.
Porém, ambos são carregados.
A mesma coisa para skill, mesma coisa para hook, mesma coisa para agents.
Se você criar aqui, eu já estou dentro do Cloud, colocar um ls para mostrar o que está dentro.
Aqui temos backups, .cloud, agents, aqui.
Então, tudo isso aqui, skills, aqui as skills.
Então, tudo isso aqui é carregado.
E aqui, se eu colocar, se eu acessar o .cloud, ls-a.
Aqui tem ls-a, cadê?
Aqui acho que nem tem o Cloud, que eu não criei o Cloud, não tem problema.
Ah não, o Cloud é fora, esquece.
Então, aqui está os agentes, hooks e skills.
Todos eles não estão duplicados, embora eles existam em dois.
Aqui é a mesma lógica.
Os agentes que estão aqui são usados para todos os projetos.
Os agentes que estão aqui são usados apenas para esse projeto.
Então, esse é um ponto importante para a gente entender.
Que a gente pode avançar.
Skills é a mesma lógica.
Só que, como eu falei, a skill é um superpoder.
Então, aqui eu vou definir alguma habilidade especial ou padrão que eu quero que o Cloud saiba.
Então, por exemplo, a gente vai usar skill quando a gente quiser,
lá hoje, quando a gente quiser que o Cloud saiba como criar uma campanha.
A gente vai fazer um processo e depois a gente vai falar,
Cláudio, isso que a gente fez, padroniza e cria uma skill.
Para que quando a gente for criar novamente, aquilo já exista padronizado.
É o primeiro passo para a gente automatizar o sistema.
Ok?
E ela é reutilizável e carregada sob demanda.
E uma curiosidade.
Como eu tinha dito, a skill, ela é carregada sempre.
Só que a skill, ela tem uma estrutura.
E os agentes também.
Isso aqui, ó...
Lá, quando você for criar, vai ter name e description.
Isso aqui é a skill dentro do Cloud.
Skills barra nome da skill.
Barra skill.md
Que é markdown.
Tá?
Então, o nome da sua skill.
E aqui, o arquivo em si da skill é esse padrão aqui, sempre.
Tá?
Todas as skills têm isso.
O que vai mudar é o nome aqui que você coloca da skill.
A gente vai ver isso depois.
E aqui você vai falar, ah...
Sei lá.
Faça x quando y.
Faça z quando u.
Sei lá.
Então...
Só que isso aqui, que a gente chama de front matter.
Isso aqui, ele é carregado sempre.
Então...
Sabe aquilo lá que a galera fala assim?
Ah...
Eu consegui...
Eu peguei, sei lá...
Achei um repositório lá no GitHub.
Ou alguém me mandou um link.
Que tem 700 skills.
E nossa, agora eu vou ser performático.
Agora eu vou conseguir fazer tudo.
Agora eu vou virar profissional.
Isso aí é um tiro no pé gigantesco.
Quanto mais skills que você coloca, ainda mais se você colocar a nível da sua máquina.
E mesmo a nível de projeto, quando você carregar ela.
Quanto mais skill, mais custo você vai ter de API, de tokens.
Porque isso aqui vai carregar...
Todas as skills têm isso aqui, obrigatoriamente.
Isso aqui, que tá dentro do front matter, ele é carregado todas as seções.
Se você tiver 700, isso aqui vai ser carregado...
Todas as 700 descrições e names serão carregadas.
Então, aqui vai ter um textão.
Que é a descrição, barará, barará.
E aqui vai estar o nome, que vai ser o mesmo nome que você colocar aqui.
Tá?
Então, tudo isso aqui vai ser carregado.
O que tá abaixo não é carregado.
Isso aqui é só se o cloud quiser ou você mandar.
A gente vai ver depois.
Alguém tem alguma dúvida?
Os hooks são códigos scripts que a gente carrega independentemente do cloud quiser ou não.
Um exemplo clássico.
O cloud, digamos que alguém cria um sistema de pagamentos.
E coloca o cloud ali pra atender clientes e que eventualmente querem pedir reembolso.
E você cria uma regra.
O cloud, ele pode ativar uma função que faz o reembolso se o valor for menor que 50 dólares.
Se o valor do reembolso for maior que 50 dólares, você tem que barrar, o cloud pode ter que negar e chamar um ser humano pra verificar ali se realmente pode fazer o reembolso.
É um caso típico.
E aí, qual que é o lance?
Quando você coloca lá no cloud, MD e na SKILL, você só pode fazer o reembolso se for menor que 50 dólares.
Para você, existe uma técnica que chama prompt injection, que é de cibersegurança.
Tem um brother que falou ali também sobre isso, sobre cibersegurança.
Isso é uma forma de você enganar um agente de IA.
Então, eu faço um prompt injection que faz o cloud acreditar que ele pode sim autorizar um reembolso maior que 50 dólares, mesmo que a instrução dele proíba isso.
E aí, o cloud vai lá e executa.
Como a gente faz para impedir, mesmo se o cloud quiser executar aquela função que você proibiu,
como que a gente proíbe ele realmente de fazer isso mesmo que ele queira, mesmo que ele tente?
Através do hook.
O hook, ele pode ser pré-to-use.
Ele vai ser executado antes de algo acontecer.
Ou post-to-use, após algo acontecer.
E também no final daquele turno, que chama stop.
Ou no início da sessão, que é session start.
Esse hook, nesse caso que eu falei, nesse exemplo, ele funcionaria assim.
O cloud vai tentar chamar a função de reembolso.
O hook pré-to-use vai verificar o valor do reembolso é maior que 50 dólares ou menor.
Se for maior, permito.
Olha, se for menor, permito.
Se for maior, proíbo.
E aí, o cloud vai receber.
Você foi bloqueado ao tentar executar um reembolso maior que 50 dólares.
Então, você garante que o cloud, o agente, não vai executar aquela atividade perigosa.
Mesma coisa serve para acesso a documentos que você não quer que a pessoa acesse, que o cloud acesse.
E diversas outras aplicações.
Então, o hook, ele é algo que você executa, que você determina que ele aconteça, independentemente da vontade do cloud.
A skill, ela é ativada se o cloud quiser ativar ou você pedir ou você usar um comando lá que a gente vai ver depois.
Os agentes ou sub-agents, que é o termo correto, eles são, como eu já disse, são a IAs que vão trabalhar junto com o cloud principal.
E esses sub-agents, eles são ativados ou por você mesmo ou pelo próprio cloud.
E eles executam tarefas que têm começo e fim e cujo contexto não importa.
Vamos lá, um exemplo.
Você tem, você cria um, você cria lá um time de agentes para postar carrossel no Instagram.
E a primeira ação que ativa esses agentes é o cloud.
Pesquisar na internet sobre tópicos que estão em alta, notícias, tudo.
E aí, você pede para ele escolher a que mais tem potencial de viralizar ou a que mais recente, enfim.
O cloud, ele vai ativar, então ele vai ver, bom, primeiro passo eu preciso pesquisar na internet.
Ele vai lá e começa a pesquisar.
Aí ele entra em 10 sites.
Esses 10 sites de conteúdo são acumulados na memória do cloud.
Desses 10, ele vai escolher um.
E esses 9 que ficou, que ele não usou, vai permanecer no contexto
e, eventualmente, quando chegar a etapa de escrever a notícia ou gerar o seu post carrossel,
pode ser que, devido ao contexto acumulado, ele se confunda e ele misture notícias.
Então, ele escolheu uma, só que ele ainda tem as 9 carregadas.
E lá no final, ele acaba utilizando uma outra e aí fica um negócio bagunçado.
ele usa uma notícia, parte de uma notícia A e a outra notícia.
Isso confunde ele.
Para você evitar isso, você cria um sub-agent de pesquisa
e aí o cloud, ele vai ativar esse sub-agent, o cloud da sessão, ele ativa o sub-agent.
Esse sub-agent vai acessar os 10 sites e vai retornar para o cloud principal somente a notícia escolhida.
O cloud principal não vai ter acesso aos 9 sites que o agente navegou e não escolheu.
Isso garante uma economia de contexto, de token e também garante que o cloud principal não se confunda
e seja mais inteligente e efetivo.
Esse é um exemplo clássico.
Outra vantagem é o paralelismo de execução.
Então, o cloud principal, se ele fosse fazer tudo sozinho,
ele ia executar uma após a outra, uma após a outra, uma após a outra.
Poderia demorar 3 horas para executar uma tarefa.
Se ele coloca, ele dispara sub-agent simultaneamente,
ele ganha, o tempo, ao invés de demorar 3 horas, vai demorar 30 minutos.
Então, o raico dá conta de executar tarefas de sub-agents
ou é melhor o sonet com effort baixa?
Cara, boa pergunta.
Na verdade, os dois dependem da complexidade.
Eu, atualmente, se não me engano, por padrão,
os sub-agents são criados, quando você cria, usando o raico, tá?
Por padrão.
Mas aí depende.
Tem que testar.
Você testa e avalia a qualidade.
Se for ruim, você sobe para o sonet, tá?
Você avalia e testa.
É normal fazer esse tipo de teste.
Vou tomar uma água aqui.
MCP.
aqui que a gente começa a tornar a parada interessante.
O MCP, ele basicamente, ele é um plugin universal.
É uma porta USB universal das IAs.
Então, significa que eu desenvolvo uma solução e eu coloco lá na nuvem.
Eu posso fazer essa solução se conectar ao GPT da OpenAI, ao Cloud da Anthropic, ao Gemini do Google.
Você pode conectar essa solução a essas IAs, utilizando o mesmo padrão.
MCP significa Model Context Protocol.
Tá?
Modelo de Context...
Protocolo de Contexto para Modelo.
Vai, seria a tradução.
Mais ou menos.
Então, isso faz com que o...
E principalmente ele serve para que as IAs consigam buscar informações recentes,
ou então executar ações que estejam...
Que executar ações na vida real.
Você pode usar o Cloud para ligar a sua luz.
Você pode usar o Cloud para postar no Instagram.
O Cloud para criar campanhas, que é o que a gente vai fazer hoje.
Você pode conectar diversas funções utilizando o MCP, Model Context Protocol.
Ele foi criado, originariamente, pela Anthropic e todas as IAs adotaram.
Qual é o principal benefício do MCP?
Quem é programador sabe que era possível antes a gente conseguir utilizar
um negócio que chama Function Calling.
Você criava uma Function Calling lá no Cloud API, ou enfim.
E você configurava o seu sistema para corresponder à API que você quer utilizar.
Então, a API do meta-ads, o Google Ads, por exemplo.
Você cria lá um sistema que vai se comunicar com a API diretamente e o seu sistema traduz
para a IA que ativa Function Calling.
Ou ele ativa Function Calling que ativa o seu sistema que busca lá na API e retorna.
Qual era a dificuldade disso?
Você, desenvolvedor, tinha que manter o seu sistema sempre atualizado em relação à API.
Se a API, igual ao Facebook, igual ao Facebook, sem ter uma noção, a API do Facebook de anúncio, se eu não me engano, está na versão 25.
E da versão 25 para a versão 24, algumas coisas foram descontinuadas.
Se o seu sistema estivesse usando a versão 24 com aquela função que foi descontinuada e ele trocou para 25, o seu sistema ia quebrar.
Ele ia parar de funcionar aquilo, porque não existe mais API.
Hoje, com o MCP, quem é responsável por manter essa atualização não é mais você, é a empresa que fez o MCP.
Que no caso, o MCP da meta, oficial deles, do GitHub, Spapase.
Então, se eles atualizam a API deles, eles mesmos atualizam o MCP e você não precisa ter esse trabalho.
Então, deixa eu ver...
A especialidade está na skill, não no sub-agent.
O agent de back é melhor usar o opus nos meus testes aqui.
Depende, depende de tudo que vai fazer, grande.
Depende, se for uma atividade complexa, é melhor usar o opus.
Sub-agent é o cara que vai fazer skill, habilidade que esse cara vai dominar, exatamente.
Inclusive, você pode colocar skills dentro do sub-agent.
A gente vai ver depois também.
Alguma dúvida por enquanto?
Então, aqui nós falamos sobre os seis pilares do Cloud Code.
Tem mais coisa, mas aqui é para a gente começar.
Cloud MD, skills, hooks, sub-agents, MCP e o .cloud versionado e junto.
Versionado significa que existem versões.
Você, obviamente, né?
Você conecta um repositório do GitHub e aí você envia esses arquivos para lá.
Quando você faz esse envio, que é o push, commit, push,
ele ganha um hash, um código.
Aquilo é uma versão.
Se você, eventualmente, quiser restaurar essa versão, você pode.
E também, você pode compartilhar com outras pessoas da sua equipe.
Isso é o que a gente chama de versionamento.
Aqui, agora, falando sobre a stack, que é o padrão de tecnologia.
É o leque de itens ou tecnologias ou sistemas que a gente vai utilizar.
São quatro que sustentam o MVP que a gente vai usar hoje.
MVP, mínima versão viável.
Alguma coisa assim.
De produto, né?
Mínima versão viável de produto.
Então, a stack certa é a decisão do antes.
É a decisão de antes do primeiro commit.
Commit é enviar pro versionamento.
Pra lá pro repositório na nuvem, no GitHub.
E uma curiosidade aqui.
Eu, como eu falei, eu sou arquiteto de software.
E eu sou...
Eu tenho uma...
A metodologia que eu uso em todos os meus projetos
é Spec Drive Development.
ADR também, que é você criar a...
Justificar o porquê de cada escolha de tecnologia.
E também a questão do Spec Drive Development.
E Doc as Code.
Ou seja, documento que vira código.
Então, primeiro você cria o documento.
Depois você cria o código.
Isso eu já utilizava antes da era das IAs.
Hoje, com as IAs, isso se tornou a chave
pra você construir grandes coisas.
Basicamente, a IA, ela é um...
Ela vai depender...
A qualidade da entrega que a IA vai te dar
depende da forma que você pede.
Certo?
Então, por isso que...
10 pessoas utilizam a IA
e 10 pessoas vão ter resultados muito diferentes.
Beleza?
É sempre assim.
Quando você aprende a fazer um ADR bom, um Spec Drive bom,
a sua IA é muito superior quando ela vai desenvolver pra você.
E é isso que a gente aprende no Cloud Code Architect, além de outras coisas.
Mas, aqui a gente vai ver isso também na prática.
Hoje, nós vamos utilizar quatro principais tecnologias.
E a gente vai ver...
Você já deve ter ouvido falar sobre elas em algum momento.
E, aqui, a gente vai usar essas pra gente conseguir fazer o nosso sistema rodar hoje.
Então, quatro peças, quatro funções.
Supabase, banco de dados.
Ele vai guardar nossas informações de persistência.
Ou seja, dados de usuário, dados de campanha.
Dados que a gente quer que sejam armazenados e persistidos.
Eles continuem persistidos.
Que a gente vai utilizar depois.
E temos também o Upstash, que é o cache.
Que é a memória de curto prazo.
Tá?
Então, igual a sua máquina, você tem o HD e a memória RAM.
O HD é a memória que você armazena a longo prazo.
A memória RAM é aquilo que é efêmero.
Aquilo que, depois de um tempo, some.
Desligou o computador, ele some.
Certo?
O Upstash é isso.
Por que a gente usa tanto o Supabase, que é o banco de dados, junto com o Upstash?
Por que a gente usa os dois?
Porque os dois têm finalidades específicas.
Inclusive, se você utilizar só banco de dados,
você vai queimar dinheiro e você vai precisar duplicar o seu banco de dados
para ter...
Porque cada banco de dados tem um número de conexões que ele aguenta com o seu servidor.
A gente vai ver depois.
Então, o Upstash, o cache, basicamente, ele funciona assim.
A pessoa vai lá e ela acessa o banco de dados e ela puxa o e-mail dela de usuário.
As informações de usuário.
E aí, ela troca de página e depois ela volta.
