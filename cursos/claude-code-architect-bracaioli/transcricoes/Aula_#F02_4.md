---
tipo: transcricao-aula
curso: Claude Code Architect
especialista: Bruno Bracaioli
modulo: "02. Gravações de Calls e Lives"
tag: "#F02"
message_id: 4
duracao_minutos: 67.3
tamanho_mb: 1816.4
atualizado: 2026-10-19
---

# #F02 01. CCA Live Abertura - 090526 -004

- **Curso:** [[cursos/claude-code-architect-bracaioli/CURSO|Claude Code Architect (Bruno Bracaioli)]]
- **Módulo:** `02. Gravações de Calls e Lives`
- **Duração:** `67.3 min` | **Tamanho do Arquivo Original:** `1816.4 MB`
- **Cérebro de Referência:** [[cerebros_referencias/Bruno_Bracaioli/PERFIL_E_FRAMEWORKS|Dossiê Bruno Bracaioli]]
- **Voltar ao Índice:** [[cursos/claude-code-architect-bracaioli/00_INDICE_CLAUDE_CODE_ARCHITECT|Índice de Aulas]]

---

## ⏱️ Transcrição Detalhada com Carimbos de Tempo

[00:00 - 00:02] Ah, deixa eu ver. Desculpa, desculpa.
[00:02 - 00:29] Imagina, imagina. Ocasionalmente, se esse OpenCloud, se esse seu agente, ele tem contato com o exterior, alguém faz um prompt injection, ou ele pega, ele usa, ele executa algum arquivo malicioso sem você saber que estava lá, ele consegue, a pessoa invade sua máquina muito simplesmente, inclusive tem várias aplicações hoje em dia de hackers que estão rodando procurando agentes justamente para ter essa infiltração, fazer essa, ele consegue fazer um, ele faz uma escala de permissões,
[00:29 - 00:33] ele faz uma série de coisas ali que podem prejudicar a sua máquina e pegar seus dados, tá?
[00:33 - 00:42] Eu vou, assim, não é um múlio não, mas eu já fiz uma brincadeira de teste geralmente, já fiz umas injeções de agentes de dados, outro aí, se eu quiser ter feito a maldade, eu já fiz.
[00:43 - 00:43] Exato.
[00:43 - 00:49] E quando eu tenho isso aí que, para perder uma conta de banco aí e uns processos meio pesados de jogo de vocês, é dois pulos, tá?
[00:50 - 00:50] Exato.
[00:50 - 00:51] Não é coisa simples, não.
[00:52 - 00:57] O cara pode usar tanto para pegar a sua chave de API, aconteceu com o moleque lá, eu ri pra caramba.
[00:58 - 01:05] O cara pega a sua chave de API, bota lá numa aplicação, num servidor rodando 24 horas por dia, você só vai saber do lugar.
[01:05 - 01:14] O cara, o moleque lá que eu vi, ele perdeu 70 mil dólares em, tipo, em dois dias, porque ele tinha, o cara conseguiu pegar a API key do agente dele, entendeu?
[01:14 - 01:17] E aí, a API key que você usa lá do agente.
[01:17 - 01:19] E ele botou em outro projeto e aí o cara não viu e ficou lá gastando.
[01:20 - 01:28] Acho que ele foi viajar, o negócio assim, ficou num lugar que não tinha meio que acesso à internet, ele não viu lá a notificação do servidor dele falando que estava gastando e tomou um prejuízo aí de 70 mil dólares.
[01:29 - 01:29] Enfim.
[01:29 - 01:31] E aí, quando você...
[01:31 - 01:31] Por que que eu falei disso?
[01:32 - 01:37] Porque uma das formas de você mitigar o risco é você criar uma máquina virtual, ou um container, ou os dois.
[01:37 - 01:47] Você cria uma máquina virtual e aí você cria um container dentro ali pra que o seu agente fique restrito àquele sistema e que, eventualmente, caso algo comprometa ele, seu risco seja mitigado no máximo.
[01:48 - 01:53] Inclusive, na aula de Open Cloud, eu criei um... chama Circuit Breaker.
[01:53 - 01:53] O que que acontece?
[01:54 - 02:03] Eu criei regras naquilo que se o agente tentar fazer algo onde o meu Circuit Breaker entenda que ele foi comprometido, ele desliga todo o... ele reinicia o Docker.
[02:04 - 02:06] E isso faz com que praticamente mate ele e reinicie ele, entendeu?
[02:07 - 02:13] Então, tipo, por exemplo, se ele tentar sair do local que eu dei porque ele foi... está tentando fazer uma escala de permissões, ele está tentando acessar outro lugar que ele não deveria,
[02:13 - 02:15] o Circuit Breaker apaga ele.
[02:16 - 02:19] Derruba o... dá um kill nele ali na hora, entendeu?
[02:19 - 02:21] Então, existem formas de você conseguir mitigar isso.
[02:21 - 02:23] E aí, quando você tem esses servidores...
[02:23 - 02:28] Uma das formas é você aluga, cria uma máquina virtual ou você aluga uma...
[02:28 - 02:31] Esqueci os termos TES, exatamente, a PTS lá, enfim, baratinha.
[02:31 - 02:35] Você aluga como se fosse um... reserva um trecho de um servidor de alguém na nuvem.
[02:36 - 02:42] E aí a galera está fazendo isso, está pegando esses Mac Mini, expondo na rede e alugando trechos pra rodar a gente, entendeu?
[02:42 - 02:45] Então, eu achei interessante essa lógica.
[02:45 - 02:47] E aí eu, talvez um dia, pretenda fazer isso.
[02:47 - 02:54] Cara, meu sonho é ter um... é ter, tipo, um escritório, assim, e eu entre e seja só servidor, assim, aquela sala gelada, sabe?
[02:54 - 02:55] Sala gelada.
[02:55 - 02:55] É a mesma.
[02:55 - 02:58] É corredor de servidor, assim, entendeu?
[02:58 - 03:00] E aí, tudo rodando IA.
[03:00 - 03:03] Então, mais é mais, tipo, de hobby, né?
[03:03 - 03:05] Não de ganhar dinheiro.
[03:06 - 03:06] Mas é isso.
[03:06 - 03:10] Então, lá no OpenCloud, no treinamento de OpenCloud, eu vou fazer toda essa...
[03:10 - 03:11] Além de você...
[03:11 - 03:15] Não é só subir um agente do OpenCloud lá, configurar o Agent, o Sol, uma série de coisas lá.
[03:15 - 03:21] A ideia é criar ele de forma segura dentro de um sistema onde, caso eu obtenha complementimento, ele se desligue e você fique safe.
[03:21 - 03:27] E aí você vai ser avisado, a gente vai integrar lá com o sistema de observabilidade pra garantir a segurança, entendeu?
[03:28 - 03:31] Então, é só pra adiantar um pouquinho lá do treinamento de OpenCloud.
[03:32 - 03:35] E aí, vai ser possível usar ele na agência, Bruno?
[03:35 - 03:39] Pra, por exemplo, ele criar a campanha ali e realmente clicar, fazer o...
[03:39 - 03:40] Cara, vamos lá.
[03:40 - 03:44] É pra gente criar a campanha do MetaEdge com IA, a gente tem alguns caminhos.
[03:44 - 03:46] Pelo caminho do MCP, não é possível.
[03:47 - 03:47] Hoje.
[03:47 - 03:48] Por quê?
[03:48 - 03:53] O MCP lá do Facebook, ele bloqueia a origem de IPs não autorizados.
[03:53 - 03:58] Então, o Facebook, ele criou uma lista de IPs que ele autoriza, origens, né, que ele autoriza.
[03:58 - 04:02] E uma delas é a Antropic e o GPT.
[04:02 - 04:11] Isso significa que, pra você conectar a sua IA ao MCP, você precisa, obrigatoriamente, usar a origem da Antropic.
[04:11 - 04:14] Pra isso, qual que é a gambiarra que a gente faz ali, né, pra gente conseguir driblar isso?
[04:15 - 04:19] Eu crio uma máquina virtual onde eu inicio uma sessão do cloud autorizada na minha própria conta
[04:19 - 04:25] e o agente da sessão vai criar a campanha como se fosse eu acessando aquela conta através do cloud code, entendeu?
[04:25 - 04:31] Então, o cloud code, ele vai ser executado através de scripts que vão ativar ele e ele vai executar de forma autônoma.
[04:31 - 04:32] Mas isso é uma gambiarra.
[04:33 - 04:38] Por isso que eu falo que o melhor programador do Brasil, o melhor programador do mundo é o brasileiro,
[04:38 - 04:39] porque a gente é caraca em gambiarra, entendeu?
[04:40 - 04:41] Não, a Antropic não pensou esse uso.
[04:41 - 04:48] A ideia do MCP que eles criaram lá com a integração com a meta é você ali, você na tela digitando e o cloud fazendo.
[04:48 - 04:51] Mas a gente dá um jeito de deixar isso mais automático e agêntico.
[04:51 - 04:53] Agora, a outra forma é, ah, quero usar o Open Cloud.
[04:54 - 04:57] O Open Cloud, na verdade, ele é um agente, o foco dele era atuar em canais de comunicação.
[04:57 - 05:01] Então, Gmail, atuar em Instagram, Instagram não, desculpa.
[05:01 - 05:05] Ah, Instagram também, mas principalmente WhatsApp, Telegram, Discord, né?
[05:05 - 05:07] Atuar em canais de comunicação.
[05:08 - 05:10] E um pouco semelhante ao que o Cloud Cowork faz.
[05:10 - 05:12] Não sei se alguém já experimentou.
[05:12 - 05:16] O Cloud Cowork você consegue também colocar esse nível de execuções.
[05:16 - 05:18] Então, ele acessa seu e-mail, te dá um resumo, barará, não sei o quê.
[05:18 - 05:19] Então, você consegue fazer isso.
[05:20 - 05:23] Só que tem como você lançar o seu agente para o mundo.
[05:23 - 05:28] Através do expor ele, fazer ele acessar site, etc.
[05:28 - 05:30] E aí, ele consegue preencher formulário, o Cloud Cowork também.
[05:31 - 05:35] Mas você consegue fazer ele executar ações, inclusive acessar o Facebook.
[05:35 - 05:40] Porém, o Facebook, ele tem regras muito... ele tem... cada vez mais ele investe dinheiro em bloquear esse tipo de uso.
[05:41 - 05:48] Então, o problema é, quando você vai desenvolver uma solução dessa, você tem que saber que você vai ter que ter você mesmo ou uma equipe que vai toda corrida de gato e rato.
[05:49 - 05:53] Então, eles vão travar o negócio e você vai ter que criar uma forma de driblar isso.
[05:53 - 05:54] E assim por diante.
[05:54 - 05:55] Tem empresas que fazem isso.
[05:55 - 05:58] Tem um site que chama Awesome API, e tem outros também.
[05:59 - 06:02] Que basicamente, eles criam só API contrabandeada, entendeu?
[06:02 - 06:04] E aí, os caras ganham dinheiro com isso.
[06:04 - 06:09] Tipo, o cara cria uma API não oficial e aí ele te cobra dinheiro para você conseguir utilizar.
[06:09 - 06:12] E aí, o trabalho dele é ficar toda vez atualizando.
[06:12 - 06:15] Porque o cara, ele trava lá, você tem que dar um jeito aqui e assim por diante.
[06:15 - 06:20] O caminho mais oficial para você utilizar isso é você se tornar um tech provider, igual eu sou.
[06:20 - 06:21] Entendeu?
[06:21 - 06:24] Então, eu posso gravar uma aula para isso, para vocês quiserem, como se tornar um tech provider.
[06:25 - 06:29] E aí, você cria um app oficial, você tem um processo burocrático, você tem que criar o app.
[06:29 - 06:34] E aí, você tem que criar a sua aplicação, enviar para eles, para eles aprovarem se realmente está no uso permitido, barará, não sei o quê.
[06:34 - 06:39] E aí, uma vez que eles aprovem, você pode criar qualquer tipo de campanha, barará, não sei o quê, utilizando a gente.
[06:39 - 06:42] E aí, eu tenho isso do Google, por exemplo, também.
[06:43 - 06:50] Então, aquele negócio que eu mandei lá ontem, hoje, de madrugada, no grupo, foi uma gravação que eu mostrei o sistema de ponta a ponta dos agentes criando campanha no Google.
[06:51 - 06:51] Entendeu?
[06:51 - 06:54] Então, mas isso é mais trabalhoso, tá?
[06:54 - 06:56] O MCP, ele é muito simples.
[06:56 - 07:03] Então, esse agente do MCP, ele mesmo, esse agente do MCP é muito simples, é plug and play.
[07:03 - 07:04] Você conecta e ele cria.
[07:05 - 07:05] Entendeu?
[07:05 - 07:05] Simples.
[07:05 - 07:06] Ele, por quê?
[07:06 - 07:08] O próprio tecnologia, desculpa se eu estou falando muito, tá, galera?
[07:08 - 07:18] Mas já para entrar nesse meio do MCP, se alguém não entendeu exatamente como é que funciona, o MCP é um Model Contest Protocol, que é um sistema que a Antropic criou para conectar o cloud ao mundo.
[07:18 - 07:19] Então, é um padrão.
[07:19 - 07:24] Marca um padrão de arquitetura que a Antropic criou para que permita o cloud se conectar com qualquer empresa que queira fornecer API.
[07:24 - 07:34] Quando você, eu, por exemplo, desenvolve essa aplicação dos agentes que vão criar campanha no Google, que criam campanha lá na meta e etc., eu sou responsável por manter a API sempre atualizada.
[07:34 - 07:37] Então, se não me engano, o Facebook está na API 25, versão 25.
[07:37 - 07:43] Quando lança a 26, às vezes eles descontinuam alguma coisa e aí pode travar a operação, muda alguma coisa, descontinua uma função, alguma coisa assim.
[07:44 - 07:46] E aí você tem que ir lá e atualizar.
[07:46 - 07:51] O MCP, ele veio para mudar o game porque quem fica responsável por fazer a atualização é a própria meta.
[07:51 - 07:57] Então, se a meta quer que fornecer um MCP para a Antropic, ela é obrigada sempre a atualizar o MCP.
[07:57 - 07:57] Mudou alguma coisa?
[07:58 - 07:58] Eles mesmos têm que atualizar.
[07:59 - 08:05] Então, você não fica, você tira a responsabilidade de atualização do seu sistema, fica só com o Facebook, entendeu?
[08:05 - 08:06] Ele mesmo que é responsável por atualizar aquela API.
[08:06 - 08:10] E aí, a questão é, você pede lá para o cloud, cria uma campanha.
[08:10 - 08:16] O próprio cloud já recebe as funções do MCP existentes e a primeira delas vai ser listagem de tools, né?
[08:16 - 08:20] List tools, list tools, e ele retorna a API, ele retorna as funções existentes.
[08:20 - 08:25] E cada uma das funções já vem com um textinho ensinando ele a como que utiliza e ele mesmo faz ali a utilização.
[08:25 - 08:28] Por isso que é tão top, tão mágico, entendeu?
[08:28 - 08:32] Então, só que existe esse bloqueador de que tem que ser a origem do cloud.
[08:32 - 08:33] Então, aí...
[08:33 - 08:34] Mas compensa, cara.
[08:35 - 08:38] Hoje em dia, utilizando o cloud code, por exemplo, cara, como que eu faço?
[08:38 - 08:40] Atualizou recentemente a API para 25.
[08:40 - 08:44] Eu falo assim, Cláudio, pesquise, documentação, Facebook, nanã, ele pesquisa.
[08:44 - 08:46] Puxou, ele usa um agente de pesquisa, traz o resultado.
[08:46 - 08:48] Verifique incompatibilidade com o sistema atual.
[08:48 - 08:50] Ele verifica, tá, tem essa aqui, tem essa aqui, beleza.
[08:51 - 08:55] Então, agora execute, troca, melhor, planeja a execução e ajuste de conforme a API.
[08:55 - 08:58] Ele planeja, eu verifico se está tudo ok, beleza, implemente, pronto.
[08:58 - 09:00] O que demoraria horas, eu faço em 15 minutos.
[09:01 - 09:01] Entendeu?
[09:01 - 09:03] Então, hoje é muito fácil também você manter esses temas
[09:03 - 09:06] utilizando o quadro cloud code ou até o códex.
[09:06 - 09:07] É a mesma coisa.
[09:07 - 09:09] E, inclusive, você...
[09:09 - 09:11] E aí, você já cria o sistema de ele documentar o que ele fez,
[09:11 - 09:12] fica salvo lá no sistema.
[09:13 - 09:13] E aí, você sabe, ó...
[09:13 - 09:15] No dia 9...
[09:15 - 09:16] O que?
[09:16 - 09:16] O que?
[09:19 - 09:19] Imagina, imagina.
[09:21 - 09:21] Você...
[09:21 - 09:23] E aí, ele já documenta e você sabe, ó...
[09:23 - 09:27] No dia 9 do 5, teve uma atualização da API e eu fiz...
[09:27 - 09:30] E eu acabei de fazer a atualização para funcionar 100%.
[09:30 - 09:47] Cara, eu fiquei sabendo que a picanha, ela é hipervalorizada no Brasil,
[09:47 - 09:48] principalmente São Paulo, né?
[09:48 - 09:50] Tipo, meio que para o Sul, lá...
[09:50 - 09:51] Os caras não ligam tanto, né?
[09:51 - 09:52] Uma coisa assim.
[09:53 - 09:55] O pessoal ali...
[09:55 - 09:56] Mas para bife ancho, né?
[09:56 - 09:57] É um...
[09:57 - 09:58] Sei lá, mais um...
[09:58 - 10:00] O pessoal do Sul manja de passar a carne boa ali.
[10:00 - 10:01] Qualquer coisa na mão deles ali, é um do Sul.
[10:02 - 10:03] Agora, aqui picanha barato.
[10:03 - 10:05] No Brasil, que, infelizmente, o outro está caro lá.
[10:06 - 10:08] Não, barato se você não converter.
[10:08 - 10:09] Se converter, está caro.
[10:09 - 10:10] Não, mas aí...
[10:10 - 10:11] Olha, eu não estou...
[10:11 - 10:13] Eu não estou lulista, não, tá?
[10:13 - 10:14] Não estou defendendo, pelo amor de Deus.
[10:14 - 10:15] Não, não...
[10:15 - 10:15] Porque aqui é caro.
[10:16 - 10:16] Porque aqui é caro.
[10:16 - 10:17] Aqui é caro.
[10:17 - 10:18] Mas aí, também, o Brasil está afogado.
[10:18 - 10:22] É que eu gosto da picanha do Andros.
[10:22 - 10:24] E o Andros, praticamente, é daqui, né?
[10:24 - 10:25] Então, é baratinho.
[10:25 - 10:25] É netor.
[10:26 - 10:29] Não, ainda bem que você atrapalhou, velho.
[10:30 - 10:31] Minha garganta começa a falhar.
[10:31 - 10:32] Eu tive que tomar água.
[10:32 - 10:33] Isso é louco.
[10:33 - 10:35] Eu não gosto de falar tanto assim, seguido.
[10:37 - 10:39] Eu tenho que conversar.
[10:39 - 10:41] Você está mais gostoso falando as coisas.
[10:41 - 10:42] Você está pesando falando.
[10:42 - 10:44] Você tem que falar pesando, mas agora está com mais pesando.
[10:44 - 10:46] Mas é porque você está aqui, pô.
[10:46 - 10:46] É porque você está aqui.
[10:47 - 10:48] Por isso que dá esse ímpeto.
[10:49 - 10:50] Ainda mais que você está sem camisa, pô.
[10:51 - 10:52] Você está sem camisa e dá esse ímpeto aí.
[10:52 - 10:53] É uma animada para a gente falar.
[10:54 - 10:54] Sim, sim.
[10:56 - 10:59] Vamos marcar, ué.
[11:00 - 11:02] Se tiver esse encontro aí da galera aí, se você está doido.
[11:02 - 11:05] Chegar cada um com o projetão que conseguiu tirar com o conhecimento que vai rolar aqui.
[11:05 - 11:06] Imagina.
[11:06 - 11:07] Eu acho que dá.
[11:08 - 11:08] Eu acho que dá.
[11:08 - 11:13] Você mora aonde, ô João?
[11:14 - 11:14] De fato, aí.
[11:15 - 11:17] Eu estou não para ainda, porque não é caralhar isso por enquanto.
[11:17 - 11:17] Porque eu estou...
[11:17 - 11:19] Uma vez ele falou assim, não, eu estou indo aí para o sul.
[11:19 - 11:22] O cara achou que era tipo do lado onde eu estava, tá ligado?
[11:23 - 11:24] Professor, o que aconteceu que ele veio?
[11:24 - 11:25] Eu fui para Florianópolis.
[11:25 - 11:27] Só que a minha meta era passar em São Paulo e passar um tempo lá.
[11:28 - 11:31] Só que, quando o senhor disse que eu não consegui nem entrar lá.
[11:31 - 11:32] Eu já fui direto para Brasília.
[11:32 - 11:35] Então, eu ia ficar um bate-volta meio doido.
[11:35 - 11:35] Eu falei, não, deixa eu ir lá.
[11:35 - 11:36] Próxima vez eu visito.
[11:36 - 11:38] Mas eu vou morar em Blumenau, lá em Santa Catarina.
[11:39 - 11:39] Aí fica mais próximo.
[11:40 - 11:41] Se ele tiver reunião, essas coisas, a gente deve bater em voo aí.
[11:41 - 11:42] Não, é.
[11:42 - 11:42] Rapidão.
[11:42 - 11:46] Aqui, o ruim é que entrar o ruim de São Paulo aqui, que é aeroporto...
[11:46 - 11:48] Não, tem aeroporto, tem Guarulhos e tem...
[11:48 - 11:49] Viracopos?
[11:49 - 11:49] É.
[11:50 - 11:51] Não é tão longe, não.
[11:51 - 11:52] Aqui tudo é longe, na real.
[11:53 - 11:55] Mas longe que eu diga é 40, uma hora.
[11:55 - 11:55] É tão bom, eu acho.
[11:56 - 12:00] Mas é normal, uma horinha, alguma coisa assim, a gente pode...
[12:00 - 12:00] Eu vou...
[12:00 - 12:03] Pô, em nome de Jesus aí, a gente...
[12:03 - 12:09] Todo mundo vai ter projetos aí que vão realmente avançar, vão começar e a gente vai fazer um hiper-evento aí nosso.
[12:10 - 12:11] Você tem visto para cá?
[12:12 - 12:13] Cara, nunca tentei, fala real.
[12:14 - 12:14] Sabia?
[12:14 - 12:15] Eu estou...
[12:15 - 12:21] Na verdade, eu estava pensando em tirar depois que eu tirar a minha cidadania portuguesa ou italiana.
[12:21 - 12:23] Porque aí eu acho que fica mais fácil, né?
[12:23 - 12:24] Fica...
[12:24 - 12:25] Do que tirar pelo BR.
[12:26 - 12:28] Não, você tirou os danos aí, você pode ir na UESTA, né?
[12:28 - 12:29] Você vai dar três anos aí, tu volta.
[12:30 - 12:31] É, então, eu...
[12:31 - 12:36] Tem que ficar aqui quem está para uma possível academia Bracolha aqui, Bracaiola.
[12:36 - 12:37] Cara, eu...
[12:37 - 12:38] Fisicamente, você fala?
[12:38 - 12:39] Não sei se...
[12:39 - 12:40] Eu nunca pensei nisso.
[12:40 - 12:44] Não, online, mas fisicamente, por exemplo, você vem presencialmente para dar aquele...
[12:44 - 12:46] Ah, é.
[12:46 - 12:47] Tudo é possível, mano.
[12:48 - 12:49] Tudo é possível.
[12:49 - 12:53] Cara, porque aqui a galera tem condição.
[12:53 - 13:00] O cara quer ir atrás, o cara vê que ele precisa daquilo ali, ele quer evoluir, mas o cara não consegue ter acesso.
[13:01 - 13:06] Aqui, esse nível de treinamento que a gente está tendo aqui, que a gente está falando e que a gente já conhece você, Bruno.
[13:06 - 13:07] Cara, isso aqui vira um boom.
[13:07 - 13:14] A gente tem aproximadamente aqui 25 milhões de brazucas, tudo voando, assim, voando no sentido de só trabalha ali, só trabalha ali.
[13:15 - 13:15] E...
[13:15 - 13:24] E eu faço, eu vou distribuir um boom no Instagram, dá sempre mil wheels diário, bate mil visualizações no wheels, os stories ali, beira 300, 280, todo dia.
[13:25 - 13:30] Falando de coisa boa, igual para não boba, os novos sites que eu tenho aqui, eu mando no Instagram, eu mando o Instagram aí depois.
[13:30 - 13:31] Eu ponto...
[13:31 - 13:32] Eu ponto...
[13:32 - 13:33] Arroba, eu ponto, mando a conferir.
[13:33 - 13:33] Manda no...
[13:33 - 13:34] Manda no grupo.
[13:34 - 13:37] Manda no grupo, depois.
[13:37 - 13:51] Vou mandar, trazendo um conhecimento do seu nível para cá, dá para criar uma escala do seu conhecimento para a galera, que é óbvio, preço em dólar, pode meter mais de 500 contínuos, a galera trabalha aqui, consegue pagar.
[13:52 - 13:53] Não estou justificando, pelo amor de Deus, gente.
[13:53 - 13:56] Quando eu falo assim, ah, está barato, é porque na minha concepção...
[13:56 - 14:01] É porque eu conheço outros conteúdos que são absurdamente caros e que não chegam na ponta do pé.
[14:01 - 14:02] Então, por isso que eu falo da questão de valor, entende?
[14:03 - 14:03] Não estou...
[14:03 - 14:05] Não estou pagando dinheiro de ninguém.
[14:05 - 14:06] Eu estou numa situação...
[14:06 - 14:07] É complicado aqui também.
[14:07 - 14:10] Minha empresa não está voando como deveria, pelo momento.
[14:10 - 14:12] Por isso, sempre...
[14:12 - 14:14] Estou menos pagando dinheiro, pelo amor de Deus.
[14:14 - 14:19] Mas dá, Bruno, para fazer uma parada aqui muito massa e, de verdade, a minha visão é de libertar a galera que está aqui mesmo.
[14:20 - 14:21] De fazer todo mundo ser vai para a DS, mano.
[14:22 - 14:24] Criar mesmo o seu anúncio.
[14:24 - 14:26] Criar a sua própria página louca, top, de outro mundo.
[14:27 - 14:29] Sair para ver um banheiro, sair dentro dela, cair dentro da casa do banheiro do cliente próprio.
[14:30 - 14:31] E fazer todo esse rolê.
[14:31 - 14:33] Eu sou publicitário.
[14:33 - 14:33] Nárcio.
[14:34 - 14:34] Eu vendo.
[14:34 - 14:35] Só dou abrir a boca.
[14:35 - 14:36] Sempre foi assim.
[14:36 - 14:38] Se um dia eu pregar, eu converto ou vou dar o tiro no inimigo.
[14:40 - 14:44] Então, trazendo essa lógica do seu ensinamento para cá, totalmente, desculpe a prepotência, a arrogância de...
[14:44 - 14:58] Do nada, é possível parceria, mas, cara, se traz isso para cá, eu consigo injetar aí e fazer a galera brazuca cair nesse conhecimento aqui e fazer com que o brasileiro seja reconhecido.
[14:58 - 15:01] Seja reconhecido como, pô, os caras não é só bom na mão de obra, não.
[15:01 - 15:03] Na tecnologia também, os caras estão vindo voando.
[15:03 - 15:04] Por exemplo, eu sou o único que tem essa porra aqui, velho.
[15:04 - 15:04] Eu sou o único que tem essa porra aqui, velho.
[15:04 - 15:08] Foi três anos, mais de 300 mil contas investidas para chegar nesse aqui.
[15:08 - 15:09] E graças a Deus cheguei.
[15:09 - 15:10] Quando chegou, mudou logo.
[15:11 - 15:12] Já fomos lá, compramos.
[15:12 - 15:14] E está com conta da guerra, está demorando em chegar.
[15:15 - 15:19] Então, estou muito na ponta tecnológica, torrando para a construção civil, que é o que bomba esse país aqui.
[15:19 - 15:27] E se a gente contar a galera latina, hispânica, que é tudo junto, a gente passa aí de fácil de 60 milhões de pessoas que não estão nem ligados para isso.
[15:27 - 15:34] Está assim, aquela pessoa assim, preparada para a hora que a gente ouvir, na hora que a gente abrir a boca, eu vou ouvir e vou cair para dentro.
[15:34 - 15:36] E eu vou usar a minha empresa para mostrar.
[15:36 - 15:39] Por isso que eu ainda nunca postei nada nesse ponto.
[15:39 - 15:44] Eu digo assim, ó, às vezes eu dou uma live, vou mostrar, vou fazendo e tal, mas nunca falo, ó, tem isso aqui para você cair para dentro.
[15:44 - 15:49] Mas eu quero mostrar que está dando certo na minha empresa e pum, ó, está vindo o cliente de verdade.
[15:49 - 15:53] Para de pagar para a agência que não converte, para a agência que não entende o mercado americano.
[15:53 - 16:00] O cara vem, promete e não entende como o americano funciona, como ele pensa, como ele age na compra, como ele responde ao anúncio.
[16:01 - 16:06] Então, é uma possível, quem sabe, se trouxer para cá, Bruno, a gente liberta a gente demais.
[16:06 - 16:10] E é de verdade esse bagulho de libertar a gente, queima, arde, a galera precisa.
[16:10 - 16:12] Tem muito pai morrendo sem ver o filho aqui, velho.
[16:12 - 16:13] Isso me dói pra cacete.
[16:13 - 16:16] E um negócio desse, dá para atentar a galera que quer voltar, que tem...
[16:16 - 16:19] Tem gente que tem sonho pequeno, eu sou zanudo mesmo, eu sou inglês pra caralho.
[16:19 - 16:23] Mas tem gente que quer, de boa, mano, eu quero minha casinha, meu carrinho, estou voltando.
[16:23 - 16:24] Vem, uma corolinha, meu sininho, de volta.
[16:25 - 16:32] Só que chega aqui os caras batem a galera da escravidão que tem de outros brasileiros, escravizando os outros, explorando os outros.
[16:32 - 16:33] O cara não consegue, mano, o cara não consegue.
[16:33 - 16:38] Eu tenho uma cidade aqui toda, que todos os grandes patrões, todos os grandes lá me odeiam, porque eu mato em tudo.
[16:38 - 16:39] Eu descubro as mentiras e coloco tudo na internet.
[16:40 - 16:42] E falo, para de trabalhar com esse cara, sempre comprei essa briga aqui.
[16:43 - 16:46] Se liberta, você tem que trabalhar pra você, que não é lugar de você ser o funcionário.
[16:46 - 16:50] Você já aprendeu a trabalhar, vai buscar seu cliente, vai buscar um contrário com o americano, vai numa loja brincando.
[16:50 - 16:57] Então, sempre mostrei essas possibilidades, mas aí, mergulhando cada vez mais, eu descubro que até as empresas americanas não sabem vender reforma.
[16:57 - 17:00] É muito fácil vender capsulado, qualquer medicamento, roupa.
[17:00 - 17:03] Mas quando você fala de uma reforma em si, que é o que mais gira nesse lugar.
[17:03 - 17:06] Gente, a reforma de um banheiro que eu faço em 3G é 25 mil dólares.
[17:06 - 17:07] Esse lugar que é um absurdo.
[17:07 - 17:12] Aí, só pra vocês entenderem, o americano vende lá pro outro americano por 25 mil dólares,
[17:13 - 17:16] passa pra um desses brasileiros, já fala inglês, tem muito tempo, por 7 mil.
[17:17 - 17:19] Olha o que o cara já deixou aqui, só porque não tenta aprender nada.
[17:20 - 17:25] Aí, esse cara brasileiro que pegou por 7, passa pra um cara, um brasileiro que precisava fazer por 1.200.
[17:25 - 17:31] O cara trabalhou a 1%, 10% do valor, ou menos, 5%.
[17:31 - 17:32] Ou seja, pouco dinheiro.
[17:32 - 17:37] O cara que executou a mão de obra e que todo o Belk ideia dele, um banheiro que foi vendido por 25 paus,
[17:37 - 17:39] chega na mão dele por 1.500.
[17:39 - 17:43] Eu quero falar, ó, vem aqui, vamos aprender prazer, criar anúncios, publicidade de verdade, real, convenção,
[17:43 - 17:46] página, experiência, imensão, interação, anúncio de verdade.
[17:47 - 17:48] Vamos sincronizar tudo isso aqui.
[17:48 - 17:52] Aquele banheiro que o cara vende lá por 25, você vai vender por 15, 10 abaixo que você ganha mercado.
[17:52 - 17:55] Se é, se é imigrante, já tá errado, só está aqui.
[17:55 - 18:01] Então, você tem 10 contas abaixo, você vai vender por 15, só que um banheiro do cara vale por 7 meses.
[18:01 - 18:04] Ô, Ronan, mas tu acha que o cara vai ter tempo de montar isso?
[18:04 - 18:05] Vai vender por outro?
[18:06 - 18:07] Não, o que eu acredito.
[18:07 - 18:19] Cara, e essa dor aí do Ronan, ele é uma dor, na verdade, de vários setores.
[18:19 - 18:21] Por exemplo, médico.
[18:21 - 18:23] O médico odeia atender convênio.
[18:23 - 18:24] Por que ele atende convênio?
[18:24 - 18:29] Porque ele não consegue atrair clientes sozinho pra ter a clínica dele se manter.
[18:30 - 18:35] Aqui mesmo, eu fiquei sabendo esses dias, tem um médico, porque ele é muito já um senhor.
[18:35 - 18:37] E ele sempre teve muitos clientes, só que ele sempre atendia velho.
[18:37 - 18:40] Eu até brinquei, falou que os clientes dele estão morrendo e o cara não renovou, entendeu?
[18:40 - 18:42] Porque ele só atendia público velho.
[18:42 - 18:47] E eu falei, pô, o cara não investe em marketing, ele tem muitos anos, mas a clientela começou a morrer,
[18:47 - 18:48] o cara começou a perder cliente.
[18:48 - 18:53] E aí, o lance é, esses médicos, eles acabam atendendo convênio porque eles precisam de volume de paciente
[18:53 - 18:54] pra ganhar ali a consulta, etc.
[18:55 - 19:00] E são segmentos que, tanto esse de construção civil, medicina, até acho que advogado também,
[19:01 - 19:05] eles acabam se submetendo a certas coisas porque ele não sabe desenvolver o próprio marketing pessoal.
[19:05 - 19:07] A própria publicidade, atrair cliente, ter um site.
[19:07 - 19:11] O cara cria lá um site no Xpage e deixa lá e soa, entendeu?
[19:11 - 19:16] Acha que milagrosamente, não bota nem pixel na página, e acha que milagrosamente vão começar a chamar ele.
[19:16 - 19:20] Então, eu acredito sim, Ana, que inclusive pode ser um, até você foi falando,
[19:21 - 19:23] sabe quando você vai vendo oportunidades assim?
[19:23 - 19:27] De, pô, a gente pode desenvolver essa agência aí e a...
[19:27 - 19:30] Hoje, deixa eu começar a me bagunçar aqui.
[19:30 - 19:33] A desenvolver essa agência e a gente focar exatamente nisso, pô.
[19:34 - 19:36] O cara só vem, dá um... Olha isso, olha isso.
[19:36 - 19:39] O cara só vem, ele só preenche quem é ele, o produto que ele vende e o preço.
[19:40 - 19:45] Aí o sistema todo vai criar a página com a identidade dele, foto dele, com tudo isso pronto,
[19:45 - 19:52] com esse pixel instalado, trackeado e vai já subir campanha, baseado na identidade dele e já linkado.
[19:52 - 19:55] E aí a pessoa paga, sei lá, uma assinatura, alguma coisa assim, para manter isso funcionando.
[19:55 - 19:56] De mil dólares por mês.
[19:56 - 19:57] Exato.
[19:57 - 19:57] De milão por mês.
[19:58 - 20:04] E aí a gente pode pensar, já vincula agente de atendimento para os canais, seja a Telegram, seja o WhatsApp, seja não sei o quê.
[20:04 - 20:12] O cara, ele meio que só foca, a ideia dele é, paguei, paguei, passei minhas informações e pronto, agora vai vir cliente na minha mão.
[20:12 - 20:13] Essa é a dor dele, ele quer que venha cliente na mão dele.
[20:14 - 20:15] Então, seria isso o sistema.
[20:15 - 20:17] Pô, eu acho, eu acho...
[20:17 - 20:24] A Renata começou a fazer a pergunta, Renata, que é o seguinte, se você tem 100 mil dólares de pagado para imposto para os Estados Unidos,
[20:25 - 20:29] se você pegar esses 100 mil dólares e se reformar a sua casa, você não paga mais nada para o governo.
[20:30 - 20:35] Então, você reforma o panheiro do panheiro, você reforma o panheiro do panheiro, o ano que vem vai reformar de novo.
[20:35 - 20:38] Porque ao invés dele pagar para o governo, vai melhorar a casa dele.
[20:39 - 20:43] Então, reforma que é a coisa mais absurda, assim, é de monte, é escaragata.
[20:44 - 20:45] E o brasileiro não consegue...
[20:45 - 20:52] O Ronaldo, eu tenho um amigo que eu fiz em um lugar e tenho um amigo que saiu do Brasil e foi pra ir.
[20:52 - 20:55] E os caras estão vendendo imóvel aí nos Estados Unidos, igual a água.
[20:55 - 20:56] Eu não sei como é que...
[20:56 - 20:58] Mas aqui é absurdo e hoje estamos em guerra.
[20:59 - 21:02] E não para, e não para, e não para.
[21:02 - 21:07] Quando isso aqui está sem os problemas mais graves, é uma absurda economia nesse lugar.
[21:07 - 21:12] Não, acho que não existe no mundo possibilidade de pobre ficar rico igual aqui, analfabeto ficar rico igual aqui.
[21:13 - 21:20] Tem muitos caras de interiores aqui, de cidades de mil, duas mil pessoas, que faz 3 mil dólares por dia, fazendo brinque.
[21:20 - 21:27] Então, aí aquele cara que é mais espertinho bobo, ou até mais preguiçoso bobo, que quer empreender e não sabe como fazer,
[21:27 - 21:28] porque o cara tem que estar focado na operação da reforma,
[21:28 - 21:31] ele não tem tempo para estudar tudo isso que a gente estuda aqui.
[21:32 - 21:35] E agora está ficando mais fácil, porque é muito mais difícil, é muito mais complicado.
[21:36 - 21:43] E, de repente, nessa, eu libero lá ele, eu disponibilizo a minha tecnologia de imersão, alguns banheiros,
[21:44 - 21:47] para interação para essa galera, para vender, para a gente criar um sistema forte.
[21:47 - 21:50] E aí eu estou com uma ideia, Bruno, assim que der já, essa ideia já está na minha cabeça,
[21:51 - 21:55] de alugar uma mansão, uma casa grande, não fala mansão não, nada de...
[21:55 - 22:00] Mas uma casa grande, pô, 10 pessoas que não sabem, 10 pião, 10 pião, que não sabe nada de tecnologia,
[22:00 - 22:03] mas ele é profissional, trazer esse cara há dois meses aqui dentro da casa,
[22:03 - 22:05] estudando isso aqui, você vai fazer a sua empresa ripar.
[22:05 - 22:08] E vamos mostrar, você chegou aqui, você fazia 5 mil dólares por mês,
[22:08 - 22:11] saiu fazendo 50 por semana, ou 50 por mês.
[22:11 - 22:14] Galera, vou me ausentar um minuto, só para rapidinho.
[22:15 - 22:18] Ok. Entendeu, Renato? Porque aí, aqui funciona muito.
[22:18 - 22:24] Se a gente consegue, é assim, tanto para Portugal, acho que é Portugal, onde não, e Canadá.
[22:25 - 22:28] O que você está falando faz totalmente sentido.
[22:29 - 22:32] Eu fiquei 6 meses em New Jersey, em 2024.
[22:33 - 22:36] Você falou alguns pontos que realmente fazem sentido.
[22:36 - 22:41] O brasileiro não apoia brasileiro, eles só matam os brasileiros.
[22:41 - 22:43] Mas, infelizmente, eu passei com uma experiência muito ruim.
[22:44 - 22:47] E, segundo, eu tenho amigos meus que trabalham aqui no Brasil
[22:47 - 22:50] e atendem uma galera aí só vendendo o tráfego pago
[22:50 - 22:53] e faturam por mês em real quase 100 mil reais.
[22:54 - 22:55] E não entregam resultado.
[22:55 - 22:56] E não entregam resultado.
[22:56 - 22:57] E não entregam resultado.
[22:57 - 22:57] Entendeu?
[22:57 - 23:02] E a bolha deles, a bolha deles aqui é fechada e eles não abrem.
[23:02 - 23:07] Então, lógico, se a gente traz esse ecossistema dentro do nosso business, a gente arrebenta.
[23:07 - 23:12] Isso foi uma das coisas que fez o Thiago Finch baixar a guarda para mim.
[23:12 - 23:15] Mas, infelizmente, esses caras entram para te regaçar, para te usar.
[23:15 - 23:17] Então, o negócio ficou meio paralisado.
[23:17 - 23:19] O cara ia tomar dinheiro.
[23:19 - 23:20] O cara ia tomar dinheiro.
[23:20 - 23:24] Ele ia fazer atletas juntos, ia fazer algumas paradas juntos.
[23:24 - 23:27] Tava aí para falar, mas aí depois é tipo 80, 20, entendeu?
[23:27 - 23:29] E não vai.
[23:29 - 23:37] A gente preparar uma imersão do Bruno aí, cara, eu pato e aposto com vocês.
[23:37 - 23:38] E você sabe o que eu estou te falando.
[23:38 - 23:42] A gente vende que nem água porque os caras pagam e pagam por mês.
[23:42 - 23:43] Porque tem dinheiro.
[23:43 - 23:51] E é o seguinte, esse sistema que o Bruno pré-desenhou, de início eu venderia 5 mil dólares para instalar isso para ele entrar.
[23:52 - 23:53] E mil dores a por mês.
[23:54 - 23:55] Cara, não dá conta de atender.
[23:55 - 23:57] Não dá conta de atender.
[23:57 - 23:58] Não dá conta de atender.
[23:58 - 24:00] Tem um cara, tem um cara de Massachusetts.
[24:00 - 24:05] Cara, ele está ganhando dinheiro com vários brasileiros aí e não entrega a metade.
[24:06 - 24:07] Ninguém entrega.
[24:07 - 24:09] O Kansas, eu conheço um monte de gasto, perde 10, 15 mil dólares.
[24:10 - 24:12] E como que esses caras funcionam?
[24:12 - 24:15] Eles conseguem fazer um anúncio, captam esses leads.
[24:15 - 24:20] Vamos supor que nós todos aqui contratamos essa empresa de tráfico quadro, que eles chamam mesmo de tráfico quadro.
[24:20 - 24:20] É.
[24:21 - 24:22] E aí o que é que eles pegam?
[24:22 - 24:24] Eles pegam esses mesmos leads e mandam para todos nós.
[24:24 - 24:25] Tipo assim, vocês que viram.
[24:25 - 24:27] Quem for lá, quem vem conseguir vender, quem vende?
[24:28 - 24:29] E aí ninguém consegue.
[24:30 - 24:32] Tem resultado com esses caras que estão fazendo aqui.
[24:32 - 24:35] Então assim, é um mar azul que ninguém consegue vender.
[24:35 - 24:36] É um mar azul, exato.
[24:36 - 24:38] E tem tempo, tem tempo.
[24:38 - 24:39] Eu foquei os últimos três anos para idealizar.
[24:39 - 24:41] Isso aqui já está pronto em alguns meses.
[24:41 - 24:43] Já está 100% rodando.
[24:43 - 24:46] Agora, essa questão de vender é o mais importante.
[24:46 - 24:47] Que nem os americanos, mas os grandes também.
[24:48 - 24:51] A gente está sempre indo em eventos das maiores empresas aqui.
[24:52 - 24:53] E é absurdo o que eles fazem.
[24:53 - 24:55] Porque aqui funciona muito boca a boca.
[24:55 - 24:56] O americano indica muito.
[24:56 - 24:57] Indica.
[24:57 - 25:01] E se eles voam e você entrega, cara, eles te indicam com prazer.
[25:01 - 25:06] Eu digo pra vocês assim, eu ganhei dinheiro quando eu estava aí, com indicação de americano
[25:06 - 25:07] e judeu e de brasileiro.
[25:07 - 25:09] Eu ainda tomei um golpe de 5 mil dólares.
[25:10 - 25:10] Bem-vindo.
[25:11 - 25:11] É.
[25:11 - 25:12] Bem-vindo mesmo.
[25:12 - 25:14] Aqui é doído.
[25:14 - 25:14] Aqui é doído.
[25:15 - 25:17] Eu sozinho, não estudo, vou na casa de ninguém, já tomei muita cepada aqui.
[25:18 - 25:24] Realmente é uma raça muito sofrida, mas que, na sua grande maioria, é como um cachorro
[25:24 - 25:25] ligado no canto do aparelho.
[25:25 - 25:27] Ele está com dor, com fome.
[25:27 - 25:29] Se você chegar perto dele, ele vai te morrer com defeito.
[25:29 - 25:31] Mas, não, são pessoas boas, sabe?
[25:31 - 25:33] Mas a defesa é caprichada.
[25:33 - 25:34] Não conversa comigo, não abro.
[25:34 - 25:35] Não vou te ajudar depois.
[25:36 - 25:41] Então, assim, na grande maioria, são pessoas boas, muito chocadas por esses mais antigos
[25:41 - 25:41] aqui.
[25:41 - 25:42] Tem muita pessoa aqui também.
[25:43 - 25:46] Então, mas falando de mercado em si, é absurdo.
[25:46 - 25:48] Porque todo mundo tem dinheiro para comprar um produto.
[25:48 - 25:50] Então, se o canal...
[25:50 - 25:52] E tem várias maneiras de escalar isso aí, cara.
[25:52 - 25:53] Tem vários pacotes.
[25:53 - 25:54] Isso é só aqui.
[25:54 - 25:57] Isso é só aqui, porque é altamente escalável.
[25:57 - 25:57] Eu tenho ideia.
[25:57 - 25:59] Meu filho com 11 anos, eu vou passar agora a minha...
[25:59 - 26:02] Eu criei uma skill de página, de site, que está muito chúmido.
[26:03 - 26:04] Os efeitos que eu consigo fazer, assim, ainda não.
[26:05 - 26:06] Eu vi umas três aqui na gringa.
[26:07 - 26:08] E vou para o meu filho oferecer.
[26:08 - 26:09] De 11 anos, eu falei, ó, vai tocando isso aqui.
[26:09 - 26:13] Porque o mundo que você vê, em 10 anos, já não vai existir mais.
[26:13 - 26:14] E você tem que estar fazendo a parte dele.
[26:15 - 26:19] E vendendo esses sites aí por mil dólares, dois mil...
[26:19 - 26:19] Você tem ideia?
[26:19 - 26:21] O meu site que eu estou construindo já revido desde três vezes.
[26:21 - 26:23] Porque eu estou ficando tão bom nisso.
[26:23 - 26:27] Enquanto eu faço um site dos sonhos, eu testo outra ferramenta e falo, ó, agora é assim.
[26:28 - 26:30] E é site de 30 mil dólares, galera.
[26:31 - 26:33] É site de 30 mil dólares.
[26:33 - 26:36] Se eu for botar para mim, eu vou me ligar na palavra dele.
[26:37 - 26:39] Eu, particularmente, é...
[26:39 - 26:47] Eu estou muito propensa a querer sair do Brasil e voltar a ficar nos Estados Unidos e trabalhar, atender a comunidade.
[26:48 - 26:49] Porque, cara, não dá.
[26:50 - 26:50] Não dá.
[26:50 - 26:54] A mulher ontem me fez uma proposta, que ela quer fazer um marketplace de IA.
[26:55 - 26:58] Aí ela, não, tem um cara que faz o site por 500 reais.
[26:59 - 27:00] Eu falei assim, então pode ficar com ele.
[27:01 - 27:01] Só se elegeu?
[27:02 - 27:03] Cara, não vai, não vai.
[27:03 - 27:06] Eu não vou trabalhar por 500 reais para você mesmo.
[27:07 - 27:12] Eu venho de pede aqui, quando eu pego para fazer, o custo mínimo é de 2,6 a 4 mil.
[27:12 - 27:14] Se você quer me pagar 500 reais, então fica.
[27:15 - 27:18] Ah, o agente me cobrou 50 reais cada agente.
[27:18 - 27:19] Eu pensei que eu posso ficar com ele.
[27:20 - 27:21] Posicionar um certo.
[27:21 - 27:22] É isso aí.
[27:22 - 27:25] Ela está certa e eu estou mais certa ainda.
[27:26 - 27:27] Não, sem dúvida.
[27:27 - 27:28] Não, ela está errada de chorar.
[27:28 - 27:30] Gente, quem me quer pagar preço, aprende e faz.
[27:30 - 27:32] Não, ela está certa em querer brigar pelo preço dela.
[27:32 - 27:33] Mas daqui a pouco ela vai ter dor de cabeça.
[27:34 - 27:36] Porque ela me mandou a documentação que o cara fez.
[27:36 - 27:39] Ah, eu falei assim, não sou eu que vou te avaliar.
[27:39 - 27:41] Primeiro, você não está pagando a minha consultoria.
[27:41 - 27:45] Segundo, não vou trabalhar para você, então segue adiante, cara, não descobre esse preço.
[27:46 - 27:46] Então pode seguir?
[27:49 - 27:52] Porque o mercado vai ficar cada vez mais fácil.
[27:52 - 27:54] Porque tem muita gente no Instagram falando besteira.
[27:55 - 27:56] O cara vê um vídeo e replica.
[27:57 - 27:58] Vem e replica, vem e replica.
[27:58 - 28:03] Aí pelo visto a gente tem dois dinossauros aqui, que é o Renato e o João, que são caras que já criaram coisas aí.
[28:03 - 28:03] Sabe o que está falando?
[28:04 - 28:07] E tem tudo para a gente fazer aqui, que é absurdamente gigante.
[28:07 - 28:08] É um mercado gigantesco, galera.
[28:08 - 28:09] Não tem nem...
[28:09 - 28:10] É um mercado gigantesco.
[28:11 - 28:12] Não tem nem o que dizer.
[28:14 - 28:18] E pensa no âmbito de transforma quando olha para a câmera e fala, você está sendo explorado?
[28:19 - 28:26] Você tem que ver uma coisa aqui dentro e dá para a gente libertar a galera e ganhar, fazer dinheiro, que é justo.
[28:27 - 28:30] Fiquei aqui no escuro, galera, porque a boneca foi...
[28:30 - 28:31] Está mudo, Bruno.
[28:31 - 28:37] Estou aqui no escuro porque eu uso uma Ring Light aqui, que ela pega fogo.
[28:37 - 28:40] Começou a sair um cheiro aqui de meio, sei lá, meio de...
[28:40 - 28:42] É, deixar um pouco desligada ali.
[28:42 - 28:43] Aí eu liguei a Ring Light Mini aqui.
[28:44 - 28:46] Mas é isso.
[28:46 - 28:47] Voltei aí, galera.
[28:48 - 28:50] E, cara, eu acho...
[28:50 - 28:52] Não sei o que vocês estavam falando exatamente, mas...
[28:52 - 28:54] Qual é a situação do que estava quando você saiu?
[28:54 - 29:04] Só do mercado, do tipo, onde dá para atender e das possibilidades e até dos vários tipos de pacotes de preço que poderia ser feito aqui e vendido aqui.
[29:04 - 29:06] Eu tenho certeza que é gigante.
[29:06 - 29:06] É gigante.
[29:07 - 29:09] Ah, e aí a Cris, nesse meio tempo, ela falou.
[29:09 - 29:10] Ela teve uma experiência de...
[29:10 - 29:11] Ficou seis meses aqui em Massachusetts.
[29:11 - 29:13] Não sei se é Massachusetts, mas...
[29:13 - 29:15] Ela conheceu um pouco de como funciona.
[29:15 - 29:17] New Jersey não foi no Urquim, não, né?
[29:17 - 29:22] Mas a Júcia é o cara que é brasileiro e não está entregando e vendendo balela.
[29:23 - 29:27] E aí ela viu um pouco, nesses seis meses que ela passou, do que eu falei aqui, é o mercado do tsunami.
[29:28 - 29:29] É gigante, é estondoso.
[29:29 - 29:30] É estondoso.
[29:32 - 29:40] Mas, estamos aqui para desenvolver essa parceria, esse negócio, para fazer acontecer aqui e, de repente, criar algo bem top aqui, bem fora da caixa.
[29:41 - 29:44] Bem nível, vamos lá, guardando a TV de proporções.
[29:45 - 29:52] Bem nível, Tiago Fisch, na questão de publicidade, mas na entrega de realmente um negócio que ele não entrega, não.
[29:52 - 29:54] Ele é muito bom mesmo, não pode pagar para a TV.
[29:54 - 29:58] Então, a gente vai criar realmente um negócio que pode solucionar o problema do cara, tá?
[29:58 - 29:59] Sim, verdade.
[29:59 - 30:06] Tanto ele pode pagar para a gente trazer para ele, ou ele pode pagar um valor mais para ele aprender e ter o próprio sistema.
[30:06 - 30:08] E aí, se desenvolve maneiras de ser vendível isso.
[30:09 - 30:11] Mas o fato é que, mais do que gigantesca, a galera precisa.
[30:11 - 30:12] É bonito estar aqui hoje.
[30:13 - 30:14] Toda semana você vê alguém...
[30:14 - 30:16] Meu pai morreu, a gente tinha dez anos que eu moria.
[30:17 - 30:19] Boa, e vira meio que propósito também, né?
[30:19 - 30:21] Não é só um negócio, vira um...
[30:21 - 30:22] É 100% propósito.
[30:23 - 30:23] Isso é bom.
[30:25 - 30:28] É justo ganhar dinheiro com isso, mas é 100% propósito.
[30:30 - 30:34] Qualquer empresário pode ter sucesso, mas um negócio só fica gigante se tiver propósito.
[30:35 - 30:39] Ele só tem um negócio que fala que você pode ser um empresário, etc., que ele fica rico,
[30:39 - 30:43] mas o seu negócio só tem posteridade, ele só vive além de você se ele tiver propósito.
[30:44 - 30:46] Então, eu acho que faz sentido.
[30:47 - 30:53] Só para contextualizar vocês, hoje ainda eu vou só dar uma última revisão no projeto de cliente aqui,
[30:54 - 30:56] que é aquele lá que eu estava, só para dar um último check-up, é um cliente bom.
[30:57 - 31:00] E aí, depois eu vou focar na agência de tráfego, tá?
[31:00 - 31:01] Eu vou...
[31:01 - 31:04] Não sei se vocês chegaram a ver, mas eu coloquei lá parte 1 da agência de tráfego.
[31:05 - 31:07] Deu uma hora e meia de aula, mas vai ter...
[31:07 - 31:11] Eu vou subir a parte 2, que é colocando ela no servidor na nuvem, entendeu?
[31:11 - 31:13] E aí eu vou ver se eu já finalizo isso hoje.
[31:14 - 31:16] E aí já deixo...
[31:16 - 31:18] Começo a desenhar essa solução aí que a gente comentou, né?
[31:18 - 31:22] De o cara só manda poucas informações e o sistema cria tudo para ele.
[31:23 - 31:24] Então...
[31:24 - 31:25] Não é tão difícil não, cara.
[31:25 - 31:26] Isso vai ser lindo.
[31:27 - 31:28] Isso aí dá para fazer.
[31:28 - 31:30] Pô, galera, só uma coisa.
[31:31 - 31:33] Antes de vocês estarem vendendo o IA e a topo direito,
[31:34 - 31:36] vocês têm que ficar atento na questão das regulamentações, tá?
[31:36 - 31:40] A regulamentação vai ter a ISO, o novo IA, que eles vão estar ampliando a LGPD,
[31:40 - 31:41] vai ser mais um braço.
[31:42 - 31:45] E dependendo do tamanho da empresa, isso daí é muito importante você estar ciente, tá?
[31:46 - 31:48] Sei que isso aqui não é uma coisa que eu deveria estar falando agora,
[31:48 - 31:51] que vocês estão começando, entre aspas, num meio básico,
[31:52 - 31:55] mas num topo avançado, você tem que ter visão de tudo isso, tá bom?
[31:55 - 31:57] É, mas o meu call...
[31:57 - 32:00] Não, é, porque tem gente falando aqui que vai me idear para a empresa,
[32:00 - 32:01] vai depender do nível técnico.
[32:01 - 32:02] Ah, não, é.
[32:02 - 32:05] Não, é assim, é assim, você...
[32:05 - 32:07] Pô, se você vai desenvolver o seu MVP, o seu produto,
[32:08 - 32:10] você não se preocupa com isso agora.
[32:10 - 32:14] Lê, faz, vende, começou a fazer barulho, vai vir gente perguntando,
[32:14 - 32:17] ah, LGPD, aonde os lados são armazenados, barará.
[32:17 - 32:18] Aí você se adapta.
[32:18 - 32:22] O caminho, geralmente, de uma empresa MVP é...
[32:22 - 32:23] Cara, geralmente, toda startup é...
[32:23 - 32:26] Mano, dane-se qualquer legislação, vamos fazer crescer.
[32:27 - 32:30] Depois que começou a ganhar atração, aí você, beleza, você dá uma analisada.
[32:30 - 32:31] Ah, entendeu?
[32:31 - 32:35] Nossa, estamos empenhados em regularizar, não sei o quê, barará.
[32:35 - 32:39] Enfim, o lance é a ganha, você faz o negócio funcionar, você tem que ter a solução primeiro.
[32:40 - 32:41] Depois você se adequa ao que tiver que adequar.
[32:42 - 32:44] Porém, se você é um...
[32:44 - 32:51] Por exemplo, o Alan, digamos que ele decida ser um consultor ou decida desenvolver soluções personalizadas para determinadas empresas.
[32:51 - 32:56] Aí é interessante ele saber, LGPD, dependendo do país, que ele tem as regras da questão,
[32:57 - 32:59] porque a empresa lá, elas são muito preocupadas com isso.
[32:59 - 33:00] Então, aí sim.
[33:01 - 33:03] Mas é aquele lance, depende da estratégia que você vai seguir.
[33:04 - 33:04] Entendeu?
[33:05 - 33:10] Então, lá na pós tem o módulo só de LGPD, mas, pô, é meio...
[33:10 - 33:12] Assim, se eu pudesse te resumir, LGPD é...
[33:12 - 33:14] Você pode pegar qualquer dado do cliente desde que você informe ele.
[33:15 - 33:17] Para qual dado você está pegando e para que você vai utilizar.
[33:17 - 33:18] É isso, LGPD.
[33:18 - 33:19] Entendeu?
[33:19 - 33:20] Basicamente...
[33:20 - 33:20] E...
[33:20 - 33:26] Deixa eu só finalizar uma coisa que às vezes meu cérebro é muito louco e ele pega pontos ou cria pontos.
[33:26 - 33:28] Talvez da experiência da vida, não sei.
[33:28 - 33:29] Mas só uma...
[33:29 - 33:32] A minha esposa, ela fica louca comigo.
[33:32 - 33:36] Porque estou muito tempo nesse jogo tentando, tentando não, criando algo grande, que é a questão do órgão.
[33:37 - 33:40] Então, já sentei pessoalmente com o Pablo Massal para fazer parcerias aqui.
[33:41 - 33:42] Ele entrou na política e mandou.
[33:42 - 33:45] Tiago Finch, foram várias reuniões de quatro, cinco horas.
[33:46 - 33:50] Sempre tentando, e estou eu aqui de novo tentando, e ela sempre me diz a mesma coisa.
[33:50 - 33:52] Você fala pra caralho.
[33:52 - 33:53] Você conta seus negócios tudo.
[33:54 - 33:56] Alguém ali vai ver e vai copiar.
[33:56 - 33:57] E eu sempre digo, que copia.
[33:58 - 33:59] O negócio é libertar a galera aqui.
[34:00 - 34:03] Não adianta nada eu ter visão, segurar pra mim, e vai merda.
[34:03 - 34:05] Eu que vou ganhar dinheiro.
[34:05 - 34:07] Galera, por favor, criem isso.
[34:07 - 34:08] Sobem aqui.
[34:08 - 34:10] Tem 30 milhão de pessoas esperando por nós aqui.
[34:11 - 34:11] Entende?
[34:11 - 34:13] Vamos meter marcha.
[34:13 - 34:15] Se eu não conseguir, se alguém conseguir, vamos agora meter marcha.
[34:16 - 34:16] Sim, que eu não vou desculpar.
[34:17 - 34:18] É o Renato.
[34:18 - 34:20] Lembra, não tem colhão pra copiar o que eu estou falando.
[34:20 - 34:21] Lembra, não tem colhão pra copiar.
[34:21 - 34:23] Não, tomara que tenha.
[34:23 - 34:30] Se trata de pessoas, se alguém conseguir chegar aqui e vender pra dez, esses dez, conseguir
[34:30 - 34:32] copiar, replicar.
[34:33 - 34:33] O que você vê?
[34:33 - 34:34] O que acontece muito aqui é isso.
[34:34 - 34:37] O mal do brasileiro, não foi mais bom no contexto.
[34:37 - 34:39] O cara descobre o negócio, ele fica quietinho, cara.
[34:39 - 34:40] É só meu e não vai.
[34:41 - 34:43] Enquanto do lado dele, eu já vi muito aqui, tá?
[34:43 - 34:44] O cara tem dez banheiros pra fazer.
[34:45 - 34:46] Aí chega o décimo primeiro.
[34:46 - 34:47] Ele não tem como fazer nem os dez.
[34:47 - 34:49] Ele não pode pegar aquele décimo primeiro.
[34:49 - 34:51] Aí o amigo dele não tem nenhum.
[34:51 - 34:53] E é tão bom profissional quanto ele não passa.
[34:53 - 34:55] E aí você fala, o que você não passou com o cara que está precisando?
[34:55 - 34:57] Cada um faz o seu.
[34:57 - 35:00] E isso dá vontade de pegar esses caras pela garganta, fazer igual o dos homens do Marreus.
[35:00 - 35:01] Parazinha do Marreus.
[35:01 - 35:04] Mas, Dona, sabe qual é a preocupação da tua esposa?
[35:05 - 35:07] Sabe qual é a preocupação da tua esposa, por todo o respeito?
[35:07 - 35:08] É tu cuidar da tua esposa.
[35:09 - 35:10] Eu sei que todo mundo...
[35:10 - 35:11] Tu quer ajudar, rapidamente.
[35:11 - 35:11] Tu quer ajudar geral.
[35:12 - 35:12] Eu não tenho dúvida.
[35:13 - 35:15] Só que, às vezes, tu tem que se ajudar a fazer a tua parada
[35:15 - 35:17] e, depois, você tá indo aos outros.
[35:17 - 35:18] Porque eu tô falando...
[35:18 - 35:19] Mas dá pra fazer paralelo.
[35:20 - 35:21] Ela tá certo.
[35:21 - 35:23] Entendo o pensamento dela, ela tá corretíssima.
[35:24 - 35:29] Mas o meu limpo de libertar a galera é maior do que a própria estratégia.
[35:29 - 35:30] Ela é comercial pra caralho.
[35:30 - 35:33] Ela faz parte de um bagulho chamado Big Dogs,
[35:33 - 35:35] que eu quero depois desenvolver um bagulho,
[35:35 - 35:39] que é o maior grupo de elite dos Estados Unidos de venda de alto padrão de casa aqui.
[35:39 - 35:40] E ela faz parte.
[35:40 - 35:42] Mano, eu falei pra ela, deixa eu desenvolver aqui uma coisa da NET,
[35:42 - 35:45] e depois nós vamos voltar pra isso aí pra desenvolver uma solução.
[35:45 - 35:47] Ela é um gênio, não cano.
[35:47 - 35:48] Ela é um mini Einstein.
[35:48 - 35:49] Ela é foda.
[35:49 - 35:51] Ela tá falando por...
[35:51 - 35:53] Ela tá falando por bem dela, né?
[35:53 - 35:54] Eu acho que ela não vai dar.
[35:54 - 35:55] Sim, eu entendo perfeitamente.
[35:55 - 35:58] Mas eu tenho isso há muito tempo de que não,
[35:58 - 35:59] deixa eu falar aqui.
[35:59 - 36:00] Deixa que alguém...
[36:00 - 36:01] Vai que alguém pegue.
[36:01 - 36:03] Porque eu tenho as minhas limitações,
[36:04 - 36:06] os meus problemas e o meu foco principal.
[36:06 - 36:08] Eu parei minha vida por três anos por conta desse óculos.
[36:08 - 36:08] Literalmente.
[36:09 - 36:11] Comprei briga com a cidade, porque eu falava que eu ia mudar esse mercado.
[36:12 - 36:13] Vai mudar que tá pronto.
[36:13 - 36:14] Se tu falou, tu vai.
[36:14 - 36:14] Tu vai.
[36:15 - 36:17] Então, por isso, eu lanço alguém.
[36:17 - 36:19] Se alguém vai lá e pega, vamos jogar aqui e vamos libertar.
[36:19 - 36:20] Quando você chegar lá...
[36:20 - 36:22] Eu tenho uma vontade, cara, de ganhar tanto dinheiro.
[36:23 - 36:25] Eu sou trabalhado, assim, na questão de...
[36:25 - 36:26] Eu sou aquele crente certinho e tal,
[36:26 - 36:28] que vai no túmulo, de que não bebe, não pode fumar.
[36:28 - 36:30] Eu tenho meus princípios, sou honesto,
[36:31 - 36:32] obedeço aos mandamentos de Deus, mas gosto.
[36:33 - 36:35] Tipo, dá o meu cigarrinho, meu café e minha cervejinha de vez em quando.
[36:35 - 36:36] Mas bem de vez em quando mesmo.
[36:36 - 36:37] Hoje é dia que eu vou tomar água.
[36:38 - 36:40] Mas eu quero fazer, cara.
[36:40 - 36:41] Eu tenho vontade de pegar uma grana,
[36:41 - 36:43] criar um sistema de ajudar aqueles caras
[36:43 - 36:45] que ficam pregando na praça pública,
[36:45 - 36:45] que os outros querem bater.
[36:46 - 36:46] Você entendeu?
[36:47 - 36:47] Pra motivar esses caras.
[36:48 - 36:49] Porque palavras ao vento, irmão.
[36:49 - 36:51] Muitos vão te bater, mas aquela palavra vai entrar em alguém.
[36:51 - 36:52] E é tipo esse negócio,
[36:52 - 36:53] esse modelo de negócio,
[36:53 - 36:55] pra entrar no ouvido de alguém maior, mais capaz,
[36:55 - 36:57] mais pronto, mais preparado que eu no momento.
[36:57 - 36:59] Só que eu sei da minha capacidade de venda.
[36:59 - 37:00] Disso aí eu sei que tem poucos.
[37:01 - 37:01] Entende?
[37:01 - 37:02] Mas aquele cara vai lá, lançou,
[37:03 - 37:03] se ele vendeu pra 10,
[37:03 - 37:04] na hora que eu estiver pronto,
[37:04 - 37:04] eu vou vender pra mil.
[37:05 - 37:06] A minha capacidade de venda.
[37:06 - 37:07] E conhecer o meu público aqui,
[37:07 - 37:09] as pessoas que estão aqui é gigantesca.
[37:09 - 37:11] Mas que só temos isso aos ventos,
[37:12 - 37:12] e que alguém pegue,
[37:12 - 37:14] copine, replique, vende,
[37:14 - 37:14] vamos apertar a galera.
[37:15 - 37:16] E pra Caiole, USA,
[37:16 - 37:17] irmão de Jesus.
[37:19 - 37:20] Amém, mano.
[37:20 - 37:20] Amém.
[37:20 - 37:22] Você me abriu uma porta
[37:22 - 37:23] que eu nunca tinha pensado.
[37:24 - 37:26] Uma janela aí que talvez seja interessante.
[37:27 - 37:28] Vocês estavam vendo a minha mulher
[37:28 - 37:29] usando o secador de cabelo,
[37:29 - 37:30] eu não vou falar.
[37:30 - 37:31] Enfim.
[37:31 - 37:32] E aí, mas,
[37:33 - 37:34] com certeza, pô,
[37:34 - 37:35] vai no nome de Jesus, mano.
[37:35 - 37:36] Se for da vontade do rei,
[37:36 - 37:36] eu vou embora.
[37:37 - 37:38] assim, eu creio que eu ia embora.
[37:39 - 37:40] E...
[37:40 - 37:40] Pode falar.
[37:40 - 37:42] Não, não.
[37:42 - 37:43] Desculpa, não é?
[37:43 - 37:44] Não, imagina.
[37:44 - 37:46] Eu estava ouvindo vocês falando,
[37:46 - 37:47] uma coisa que eu acho interessante,
[37:47 - 37:48] cara, a ideia,
[37:48 - 37:49] a pessoa pode tentar copiar,
[37:50 - 37:50] mas...
[37:50 - 37:56] A pessoa pode tentar copiar,
[37:56 - 37:58] mas a execução de como é feito
[37:58 - 37:59] é o que faz diferença.
[38:00 - 38:00] Entendeu?
[38:00 - 38:01] Teve um outro que, por exemplo,
[38:01 - 38:01] na época,
[38:01 - 38:03] o cara falou assim,
[38:03 - 38:04] ah, tal pessoa diz que teve
[38:04 - 38:05] a mesma ideia do Google
[38:05 - 38:07] antes do Google lançar.
[38:07 - 38:08] Mano, ideia.
[38:09 - 38:09] Um monte de gente tem.
[38:10 - 38:10] A questão é,
[38:10 - 38:11] a execução daquilo,
[38:11 - 38:12] como você faz
[38:12 - 38:13] é que é a diferença.
[38:13 - 38:13] Entendeu?
[38:14 - 38:14] Então...
[38:14 - 38:16] Exatamente.
[38:16 - 38:16] Então,
[38:17 - 38:18] é...
[38:18 - 38:19] E eu acredito nisso.
[38:19 - 38:19] Cara, pode copiar,
[38:19 - 38:20] eu anuncio um monte de coisa.
[38:20 - 38:21] Por exemplo,
[38:21 - 38:21] você acha que não tem ninguém
[38:21 - 38:23] tentando fazer agência de tráfego
[38:23 - 38:23] 100% fazer por dia?
[38:24 - 38:24] Tá ligado?
[38:24 - 38:25] Mas a questão,
[38:25 - 38:25] ah, mano,
[38:25 - 38:27] eu tenho certeza que eles não têm
[38:27 - 38:28] a minha capacidade de não desistir,
[38:28 - 38:28] velho.
[38:28 - 38:28] Eu tenho certeza.
[38:29 - 38:29] Porque,
[38:29 - 38:29] velho,
[38:30 - 38:33] eu já derrubei o projeto do Facebook
[38:33 - 38:34] e eu estou pensando em derrubar ele de novo
[38:34 - 38:34] e fazer o que eu pensei
[38:34 - 38:36] e outra forma talvez melhor de fazer.
[38:37 - 38:37] Entendeu?
[38:37 - 38:37] Então, tipo,
[38:37 - 38:38] eu tenho certeza que os caras
[38:38 - 38:40] travam na primeira, sabe?
[38:40 - 38:41] Ou na segunda, na terceira,
[38:44 - 38:45] eu aprendo formas melhores de fazer
[38:45 - 38:46] e de fazer funcionar.
[38:47 - 38:47] Então,
[38:47 - 38:49] não se preocupa com quem vai copiar a minha ideia.
[38:49 - 38:50] O cara pode tentar,
[38:50 - 38:51] mas ele não...
[38:51 - 38:52] Não tem o que é preciso.
[38:53 - 38:55] Eu também não tenho o pujão.
[38:55 - 38:56] Não tenho o pujão.
[38:57 - 38:57] Vou tentar,
[38:57 - 38:58] mas...
[38:58 - 39:00] Poder e potentar.
[39:02 - 39:02] Né?
[39:03 - 39:03] Mas, enfim.
[39:04 - 39:05] Por isso que eu acredito no poder
[39:05 - 39:06] dessa comunidade aqui, cara.
[39:06 - 39:07] Exato.
[39:07 - 39:08] Até hoje que eu só copiado,
[39:08 - 39:09] mas ela vai evoluir pra caramba.
[39:10 - 39:10] Exato.
[39:10 - 39:11] Os caras...
[39:11 - 39:13] Cara, tinha aluno lá do Bruno na época,
[39:14 - 39:15] o cara todo dia vinha falando
[39:15 - 39:17] que ia mudar o outro,
[39:17 - 39:18] ele tava igual o cérebro do Pink.
[39:19 - 39:20] Todo dia ele vinha com um negócio louco
[39:20 - 39:22] e três meses depois, cadê?
[39:22 - 39:23] Os caras desistem, mano.
[39:24 - 39:24] Exato.
[39:24 - 39:25] Não vê mais.
[39:25 - 39:26] E assim, não.
[39:26 - 39:27] E o Bruno sempre indo,
[39:27 - 39:28] sempre olhando de longe,
[39:28 - 39:29] sempre olhando de verdade,
[39:29 - 39:29] Bruno.
[39:29 - 39:30] Não é porque estou na sua presença.
[39:31 - 39:31] Eu sempre tive...
[39:31 - 39:32] Se tem um cara
[39:32 - 39:33] que pode me ajudar a fazer,
[39:34 - 39:35] eu conseguir criar
[39:35 - 39:36] na questão do Nexus Studio
[39:36 - 39:39] e da agência autônoma,
[39:39 - 39:40] eu já tenho tempo conversando,
[39:41 - 39:41] desde o Open Cloud,
[39:41 - 39:42] já tem galera falando que era possível,
[39:43 - 39:43] eu falo,
[39:43 - 39:43] é o Bruno.
[39:44 - 39:45] E aí, graças a Deus,
[39:45 - 39:47] eu estava pensando em ver a sua live
[39:47 - 39:47] lá do Zé da Startup
[39:47 - 39:48] e eu falei,
[39:48 - 39:48] porra, por que o Instagram
[39:48 - 39:49] parou de me dar gratuito,
[39:49 - 39:49] de entregar?
[39:50 - 39:50] Estava seguindo aqui de boa
[39:50 - 39:53] e voltamos e estamos aqui.
[39:53 - 39:54] Por que não desistimos, cara?
[39:55 - 39:56] Esse lance do meu óculos,
[39:56 - 39:57] hoje a internet,
[39:57 - 39:58] a IA,
[39:58 - 39:58] ela está ajudando muita gente
[39:58 - 39:59] a fazer imagem e tal,
[39:59 - 40:00] mas não se compara.
[40:00 - 40:01] Isso aqui é imersão,
[40:01 - 40:02] é o jogo VR de recorrer
[40:02 - 40:03] em 8K.
[40:03 - 40:04] Eu comprei esse aqui,
[40:04 - 40:05] na época,
[40:05 - 40:06] 8 mil dólares,
[40:06 - 40:07] o computador mais potente do mundo.
[40:08 - 40:09] Hoje já tem a versão 5090
[40:09 - 40:10] e vai chegar agora,
[40:10 - 40:10] no fim do ano,
[40:10 - 40:11] 690,
[40:11 - 40:11] eu vou esperar trocar
[40:11 - 40:12] para 690.
[40:12 - 40:14] Mas os únicos rádios capazes
[40:14 - 40:15] de rodar esse sistema
[40:15 - 40:15] era esse aqui,
[40:15 - 40:16] esse computador
[40:16 - 40:17] e o HTC Valve Pro 2.
[40:17 - 40:18] Até o ano passado
[40:18 - 40:19] eram os de ponto.
[40:20 - 40:21] Hoje já tem o Pimax Dream Air,
[40:21 - 40:22] que é muito mais potente,
[40:22 - 40:22] 8.4,
[40:22 - 40:23] ou seja,
[40:23 - 40:24] quando eu comecei,
[40:24 - 40:25] isso é louco,
[40:25 - 40:25] isso não existe,
[40:25 - 40:26] não vai dar certo.
[40:26 - 40:27] E foi numa madrugada,
[40:27 - 40:28] as coisas, mano,
[40:28 - 40:29] e se eu fizesse isso,
[40:29 - 40:30] um banheiro trocar
[40:30 - 40:31] de porcelanato
[40:31 - 40:32] e foquei, mano.
[40:32 - 40:33] Foi três anos assim,
[40:33 - 40:33] de paulada,
[40:33 - 40:34] ninguém acreditando,
[40:34 - 40:35] mas quando viu soltando,
[40:36 - 40:36] o pau quebrou.
[40:37 - 40:37] Entende?
[40:37 - 40:38] Então eu também...
[40:38 - 40:39] O Rona,
[40:39 - 40:40] o Rona facilitou, né?
[40:41 - 40:41] Então,
[40:41 - 40:42] o da hora é tipo assim,
[40:42 - 40:42] cara,
[40:42 - 40:43] eu sempre penso assim,
[40:43 - 40:44] facilitou para todo mundo,
[40:44 - 40:44] cara.
[40:45 - 40:45] Está bom demais,
[40:45 - 40:46] aquele cara ali vai conseguir
[40:46 - 40:47] vender um trabalho
[40:47 - 40:48] que ele não conseguia
[40:48 - 40:49] porque a tecnologia
[40:49 - 40:49] não manjava.
[40:50 - 40:50] Só que ainda o meu,
[40:50 - 40:51] que é imersão,
[40:51 - 40:51] VR,
[40:51 - 40:52] 8K,
[40:52 - 40:53] teleoled,
[40:53 - 40:54] o meu é para o cliente
[40:54 - 40:54] high-end mesmo,
[40:54 - 40:55] para aquele cara lá.
[40:55 - 40:56] Tanto é que eu vou participar
[40:56 - 40:57] do evento de navio agora,
[40:57 - 40:57] mês que vem,
[40:57 - 40:58] para a reforma de navio,
[40:58 - 40:59] de alto padrão,
[40:59 - 41:00] e axis, né?
[41:00 - 41:01] E é para aquele cara lá
[41:01 - 41:02] enjoado mesmo,
[41:02 - 41:02] cara,
[41:02 - 41:04] que eu vou pedir 50 mil
[41:04 - 41:04] no banheiro dele,
[41:04 - 41:06] ele vai dar 51,
[41:06 - 41:07] vai pedir 49.
[41:07 - 41:08] E não desisti,
[41:08 - 41:08] não,
[41:08 - 41:09] há três anos atrás,
[41:09 - 41:10] você não via nada,
[41:10 - 41:11] eu via um negocinho
[41:11 - 41:11] de meta quest
[41:11 - 41:12] que você colocava
[41:12 - 41:12] a cozinha,
[41:12 - 41:13] você no máximo andava,
[41:14 - 41:15] que já era da hora,
[41:15 - 41:16] eu nunca vou me mostrar isso.
[41:16 - 41:17] Nunca.
[41:17 - 41:17] O próprio,
[41:18 - 41:20] a própria meta, né?
[41:21 - 41:22] Eu acho que eles desistiram cedo,
[41:22 - 41:22] velho,
[41:22 - 41:24] do projeto deles,
[41:24 - 41:24] né?
[41:24 - 41:26] E o Marcos Zuckerberg,
[41:26 - 41:27] eu amo aquele chila da puta,
[41:27 - 41:28] só por isso.
[41:28 - 41:29] Eles investiram tanto,
[41:29 - 41:30] tanto e desistiram,
[41:30 - 41:32] que a tecnologia que eles desenvolveram,
[41:32 - 41:33] as outras empresas pegaram
[41:33 - 41:33] e estão aproveitando.
[41:33 - 41:34] Está saindo um óculos mais foda,
[41:35 - 41:35] tanto que ela vai voltar agora.
[41:36 - 41:36] A meta está voltando.
[41:36 - 41:37] Mas, mano,
[41:37 - 41:38] o que eu fiquei indignado aqui,
[41:38 - 41:39] a meta,
[41:39 - 41:39] ela começou com isso,
[41:39 - 41:40] igual falamos aqui,
[41:40 - 41:42] a ideia top.
[41:42 - 41:42] Pô,
[41:43 - 41:43] tem até aquele filme,
[41:43 - 41:44] o jogador número 1,
[41:45 - 41:45] né?
[41:45 - 41:46] The Player One lá.
[41:46 - 41:46] Pô,
[41:46 - 41:47] aquilo lá,
[41:47 - 41:48] eu acho que vai acabar sendo isso,
[41:48 - 41:48] entendeu?
[41:49 - 41:50] De você colocar um VR,
[41:50 - 41:51] colocar alguma coisa assim,
[41:51 - 41:52] e você entrar num universo,
[41:52 - 41:52] sabe?
[41:52 - 41:53] Num universo top ali,
[41:54 - 41:54] digital,
[41:54 - 41:55] eu acho que isso vai chegar
[41:55 - 41:55] em algum momento.
[41:56 - 41:56] Aí,
[41:56 - 41:57] quem poderia fazer isso,
[41:57 - 41:58] a meta tinha toda a capacidade,
[41:58 - 41:59] a ideia já tinha lá,
[41:59 - 41:59] tal,
[41:59 - 41:59] não sei o quê.
[42:00 - 42:01] Os caras criaram um negócio
[42:01 - 42:02] com o gráfico pior que o Rabotel,
[42:02 - 42:02] velho.
[42:03 - 42:03] Você entendeu?
[42:03 - 42:04] E aí,
[42:05 - 42:05] cara,
[42:05 - 42:06] eu fiquei indignado,
[42:06 - 42:06] eu falei,
[42:06 - 42:06] mano,
[42:06 - 42:06] não é possível.
[42:07 - 42:07] eu aqui,
[42:07 - 42:08] casa,
[42:08 - 42:10] criei lá um mundo 3D melhor que o deles,
[42:10 - 42:11] velho.
[42:11 - 42:11] Sabe?
[42:11 - 42:12] E tipo,
[42:12 - 42:13] e a galera entra,
[42:13 - 42:13] pode tal,
[42:13 - 42:14] não sei o quê.
[42:14 - 42:14] Cara,
[42:15 - 42:17] eu achei que eles desistiram cedo.
[42:17 - 42:17] Eu acho,
[42:17 - 42:17] obviamente,
[42:18 - 42:19] que foi uma decisão comercial,
[42:19 - 42:19] né?
[42:19 - 42:21] Eles estão pensando em investidor,
[42:21 - 42:21] né?
[42:21 - 42:22] A curto prazo,
[42:22 - 42:22] principalmente.
[42:24 - 42:25] Esse era o de ponto até o ano passado.
[42:25 - 42:26] Eu comecei a tomar pau
[42:26 - 42:30] pra fazer a conversão da imagem em si,
[42:30 - 42:31] do ambiente,
[42:31 - 42:32] chegar no opos de qualidade.
[42:32 - 42:32] E aí,
[42:33 - 42:33] em fóruns,
[42:33 - 42:35] eu conheci um malucozinho gênio,
[42:35 - 42:35] cara,
[42:35 - 42:36] puta,
[42:36 - 42:37] era gênio,
[42:37 - 42:37] gênio,
[42:37 - 42:37] gênio.
[42:38 - 42:39] E ele conversando,
[42:39 - 42:39] o cara,
[42:39 - 42:39] não,
[42:39 - 42:39] acho que dá,
[42:40 - 42:41] infelizmente eu não tenho isso.
[42:41 - 42:41] Era 30 mil no Brasil,
[42:42 - 42:42] comprei,
[42:42 - 42:43] mandei pra ele.
[42:43 - 42:43] Falei,
[42:43 - 42:43] mano,
[42:43 - 42:44] me ajuda a desenvolver aqui.
[42:45 - 42:46] Comprei e mandei pro cara.
[42:46 - 42:47] Me ajudou a desenvolver,
[42:47 - 42:47] aprendeu,
[42:47 - 42:47] sumiu com o opos,
[42:48 - 42:48] vai dar a puta.
[42:49 - 42:50] Mas eu,
[42:50 - 42:53] eu não tenho medo de errar.
[42:53 - 42:53] Aprendizado,
[42:53 - 42:53] velho.
[42:55 - 42:56] Brasileiro é filha da puta
[42:56 - 42:56] até aqui no Brasil.
[42:59 - 43:00] Cara,
[43:00 - 43:00] quem nunca,
[43:00 - 43:01] quem nunca já se ferrou
[43:01 - 43:02] com sociedade,
[43:02 - 43:02] velho?
[43:04 - 43:04] Pô,
[43:05 - 43:05] eu ainda me dei,
[43:05 - 43:06] cento e poucos mil reais
[43:06 - 43:07] quase,
[43:07 - 43:07] tá?
[43:07 - 43:09] De dor de cabeça.
[43:09 - 43:09] Enfim,
[43:10 - 43:10] é a vida de que serve,
[43:10 - 43:11] cada um
[43:11 - 43:13] já aprende.
[43:14 - 43:14] Ah,
[43:14 - 43:14] mas eu não quero chegar
[43:14 - 43:15] nos milhões,
[43:15 - 43:16] eu já por mim,
[43:16 - 43:16] eu nem...
[43:16 - 43:19] O meu não vai acontecer de novo,
[43:19 - 43:21] o meu não vai não,
[43:21 - 43:22] o meu eu já aprendi,
[43:22 - 43:22] o meu eu já aprendi,
[43:23 - 43:24] o meu não vai acontecer de novo não.
[43:24 - 43:24] Mano,
[43:24 - 43:25] uma coisa que eu sou bom
[43:25 - 43:27] é de não repetir o mesmo erro,
[43:27 - 43:27] velho.
[43:27 - 43:28] Eu errei,
[43:28 - 43:28] errei,
[43:28 - 43:29] errei rude,
[43:29 - 43:29] como diz aquele,
[43:30 - 43:30] errei rude.
[43:31 - 43:31] Não,
[43:31 - 43:31] é,
[43:32 - 43:32] sempre,
[43:32 - 43:33] sempre errar melhor,
[43:33 - 43:33] tem que errar melhor.
[43:34 - 43:35] Mas no erro que eu já,
[43:35 - 43:35] mas no erro,
[43:35 - 43:36] no erro que eu já cometi,
[43:36 - 43:37] eu não erro mais,
[43:37 - 43:37] mano.
[43:38 - 43:39] No erro que eu já cometi,
[43:39 - 43:39] eu não erro mais.
[43:40 - 43:41] e esse aí,
[43:41 - 43:41] velho,
[43:41 - 43:42] você é louco,
[43:42 - 43:43] foi um aprendizado difícil,
[43:44 - 43:45] a merda é a consequência,
[43:45 - 43:46] não é o ato em si,
[43:46 - 43:48] é a consequência que vem ao redor,
[43:48 - 43:48] né,
[43:48 - 43:48] do,
[43:49 - 43:49] da,
[43:49 - 43:50] do que aconteceu.
[43:51 - 43:51] Mas,
[43:52 - 43:53] eu não erro mais,
[43:53 - 43:53] nesse,
[43:53 - 43:54] nesse erro aí.
[43:54 - 43:55] Tem um pouco de filtro,
[43:55 - 43:55] né, professor?
[43:55 - 43:56] A gente imprita filtro por isso,
[43:56 - 43:58] filtro a pessoa que acha melhor
[43:58 - 43:59] no final das contas.
[43:59 - 44:01] Uma coisa que eu achei que era,
[44:01 - 44:02] uma coisa que,
[44:02 - 44:03] a prática,
[44:03 - 44:03] por exemplo,
[44:03 - 44:03] todo mundo sabe,
[44:03 - 44:04] ah, faz tudo com contrato,
[44:04 - 44:05] não sei o que,
[44:05 - 44:05] não sei o que lá.
[44:06 - 44:07] E aí,
[44:07 - 44:08] só que chega na hora do vamos ver,
[44:08 - 44:09] porra,
[44:10 - 44:10] irrita,
[44:11 - 44:11] é,
[44:14 - 44:14] mas pronto.
[44:15 - 44:15] É,
[44:16 - 44:16] o,
[44:16 - 44:16] uma,
[44:17 - 44:17] sempre um contrato,
[44:18 - 44:18] e aí,
[44:19 - 44:19] pô,
[44:19 - 44:19] chegou na minha vez,
[44:19 - 44:19] eu falei,
[44:19 - 44:20] não,
[44:20 - 44:20] eu vou confiar,
[44:21 - 44:21] não precisa de contrato não,
[44:22 - 44:23] não precisa de,
[44:23 - 44:23] não precisa não,
[44:23 - 44:24] vamos aí,
[44:24 - 44:24] eu confio,
[44:24 - 44:25] sabe?
[44:25 - 44:25] Aí,
[44:26 - 44:26] me ferrei,
[44:26 - 44:27] velho,
[44:27 - 44:27] me ferrei.
[44:27 - 44:28] Perdi um,
[44:28 - 44:28] não só o dinheiro,
[44:28 - 44:30] mas um ano de desenvolvimento.
[44:30 - 44:30] Hã?
[44:31 - 44:31] Quando,
[44:31 - 44:31] Bruno,
[44:32 - 44:32] Bruno,
[44:32 - 44:34] até pro contrato tu perdi dinheiro.
[44:34 - 44:34] Então,
[44:35 - 44:35] aí o,
[44:35 - 44:36] se a pessoa for ruim,
[44:37 - 44:38] você está fodido de qualquer jeito.
[44:38 - 44:38] Sim,
[44:38 - 44:38] mas tem,
[44:39 - 44:39] tem ressalvas,
[44:39 - 44:40] né,
[44:40 - 44:40] você pode fazer,
[44:40 - 44:40] e outra,
[44:40 - 44:41] a escolha da pessoa também,
[44:42 - 44:42] aprendi nisso,
[44:42 - 44:43] aprendi nisso.
[44:43 - 44:43] Sim, sim.
[44:43 - 44:44] Tem um,
[44:44 - 44:45] tem aquele Cariani lá,
[44:45 - 44:45] sabe?
[44:46 - 44:47] Ele é um,
[44:47 - 44:48] ele sempre foi,
[44:49 - 44:49] a galera conhece,
[44:49 - 44:50] a maioria conhece ele por causa de,
[44:50 - 44:51] né?
[44:51 - 44:51] Renato segue ele,
[44:51 - 44:51] pô,
[44:51 - 44:52] Renato faz os treinos do que,
[44:53 - 44:53] mano.
[44:53 - 44:54] O top,
[44:54 - 44:54] mano.
[44:54 - 44:55] Ou ele conhece ele pelo lado,
[44:56 - 44:58] a galera conhece ele pelo lado fitness,
[44:58 - 44:59] mas ele é um empresário pica,
[44:59 - 45:00] velho,
[45:00 - 45:00] ele,
[45:00 - 45:01] do lado,
[45:01 - 45:01] não sei,
[45:02 - 45:03] pode falar.
[45:03 - 45:04] Eu conheço o cara que faz o cop dele,
[45:04 - 45:05] eu conheço o cara que faz o cop dele,
[45:06 - 45:06] tem intimidade com o cara.
[45:07 - 45:07] Sim,
[45:07 - 45:08] ele é...
[45:08 - 45:10] Sim,
[45:11 - 45:11] pô,
[45:11 - 45:13] o cara comprou,
[45:13 - 45:15] ele comprou a empresa que ele trabalhou,
[45:15 - 45:15] sabe?
[45:15 - 45:16] Então,
[45:16 - 45:17] o cara tem visão.
[45:17 - 45:17] E aí,
[45:18 - 45:19] e uma coisa que ele falou,
[45:19 - 45:20] que eu absorvi,
[45:20 - 45:21] tá ligado?
[45:21 - 45:23] E casou certinho com o momento que eu estava passando,
[45:23 - 45:25] foi essa questão aí do programa que teve e tal,
[45:25 - 45:26] foi de,
[45:26 - 45:26] cara,
[45:26 - 45:27] a escolha do sócio,
[45:27 - 45:29] é tão relevante quanto um contrato bem feito.
[45:30 - 45:30] E aí,
[45:30 - 45:31] ele falou assim,
[45:31 - 45:32] o que ele falou assim,
[45:32 - 45:33] que eu gravei,
[45:33 - 45:33] é,
[45:33 - 45:33] cara,
[45:33 - 45:34] eu não fecho,
[45:34 - 45:36] eu não faço contrato com quem vai,
[45:36 - 45:37] assim,
[45:37 - 45:38] eu discordo um pouco nesse sentido,
[45:38 - 45:39] mas eu adaptei para o meu cenário.
[45:39 - 45:40] Ele falou assim,
[45:40 - 45:43] eu não faço negócio com quem vai precisar do dinheiro
[45:43 - 45:44] que o negócio vai gerar.
[45:45 - 45:45] No sentido assim,
[45:46 - 45:46] a gente,
[45:46 - 45:48] se eu só crio o negócio com quem vai,
[45:49 - 45:50] com quem pode deixar o negócio um,
[45:50 - 45:52] dois anos sem tirar dinheiro.
[45:52 - 45:52] Entendeu?
[45:53 - 45:54] No sentido assim...
[45:54 - 45:55] Bruno,
[45:55 - 45:55] Bruno,
[45:55 - 45:56] você é bem sincero,
[45:56 - 45:58] eu não acredito nessa falácia dele.
[45:58 - 45:58] Não,
[45:58 - 45:59] eu acho que faz sentido,
[45:59 - 45:59] não sei,
[45:59 - 46:00] no nível que ele está,
[46:00 - 46:03] porque eu já descobri um pouco quanto que ele recebe.
[46:04 - 46:04] Mano,
[46:04 - 46:06] só de patrocínio o cara tira meio milhão por mês,
[46:06 - 46:06] limpo,
[46:07 - 46:07] sabe?
[46:07 - 46:09] O cara não precisa mais de dinheiro para hoje em dia.
[46:10 - 46:10] E aí,
[46:10 - 46:11] eu acredito nisso,
[46:11 - 46:12] nesse ponto,
[46:12 - 46:13] porque não só ele,
[46:13 - 46:14] mas eu sei que tem outros investidores
[46:14 - 46:16] que quando vão criar negócio,
[46:16 - 46:18] os caras não tocam no dinheiro da empresa,
[46:18 - 46:19] o dinheiro tem que ser reinvestido sempre.
[46:20 - 46:20] Entendeu?
[46:20 - 46:21] Mas aí é aquilo,
[46:21 - 46:22] não é o cenário de startup,
[46:23 - 46:23] certo?
[46:23 - 46:24] Ele não quer abrir startup,
[46:24 - 46:27] ele quer abrir um local lá,
[46:27 - 46:27] rede de academia,
[46:28 - 46:28] não sei o quê,
[46:29 - 46:30] que precisa de capital de giro e tarará.
[46:30 - 46:32] O meu cenário não é esse,
[46:32 - 46:33] o meu cenário é...
[46:33 - 46:33] Eu gosto de startup,
[46:33 - 46:34] eu gosto...
[46:34 - 46:35] Nem o meu.
[46:35 - 46:35] É,
[46:35 - 46:36] entendeu?
[46:36 - 46:36] Então eu gosto disso,
[46:36 - 46:37] eu gosto de...
[46:37 - 46:38] Fazer e receber.
[46:38 - 46:39] Exatamente,
[46:39 - 46:42] talvez chegue um momento que a gente mude essa ideia,
[46:42 - 46:43] a gente fala assim,
[46:43 - 46:43] não,
[46:43 - 46:44] agora a gente realmente só quer criar negócio
[46:44 - 46:46] onde a gente vai...
[46:46 - 46:48] O dinheiro tem que ser sempre ali só para o negócio,
[46:48 - 46:48] para maturar,
[46:48 - 46:50] para fazer uma estratégia de saída daqui a um,
[46:50 - 46:50] dois anos.
[46:51 - 46:52] É um jeito,
[46:52 - 46:52] entendeu?
[46:53 - 46:54] O cara cria um negócio lá,
[46:54 - 46:55] ele faz um exit strategy lá
[46:55 - 46:57] e vende depois de dois,
[46:57 - 46:58] três anos que o negócio matrou.
[46:58 - 47:01] Então eu acho que são formas ali de pensar.
[47:01 - 47:02] Mas o que eu...
[47:02 - 47:03] Como eu falei,
[47:03 - 47:04] eu não concordo com ele.
[47:04 - 47:07] Eu gosto de startup no sentido de que,
[47:07 - 47:07] pô,
[47:07 - 47:09] o sócio tem que viver daquilo,
[47:09 - 47:10] porque se der merda,
[47:10 - 47:11] o dele está na reta.
[47:12 - 47:12] Certo?
[47:12 - 47:13] Então eu penso isso.
[47:14 - 47:15] Eu penso isso.
[47:15 - 47:18] E aí a questão de só que você conhecer bem quem é a pessoa.
[47:18 - 47:19] O cara chega no patamar,
[47:20 - 47:23] o cara chega no patamar,
[47:23 - 47:24] que é um cliente,
[47:24 - 47:27] eu já vi cara com 90 milhões de dólares se achar que está duro.
[47:27 - 47:27] Eu falei,
[47:27 - 47:28] meu irmão,
[47:28 - 47:29] se eu estou com 90 milhões de dólares,
[47:29 - 47:30] eu estou dando porrada na cara de todo mundo,
[47:31 - 47:31] falando que eu estou bilionário.
[47:32 - 47:36] Cara, eu tenho um...
[47:36 - 47:39] Eu tenho um cliente,
[47:39 - 47:40] eu tenho um cliente,
[47:40 - 47:40] que ele é nesse nível.
[47:40 - 47:41] Ele já é,
[47:42 - 47:42] já é,
[47:43 - 47:43] entendeu?
[47:43 - 47:45] O cara vive como se não fosse,
[47:45 - 47:46] eu fico indignado com isso.
[47:46 - 47:47] O cara,
[47:47 - 47:47] é tipo,
[47:47 - 47:48] ele parece que ele está...
[47:48 - 47:51] Eu acho que talvez não enquadre tanto em sabedoria.
[47:52 - 47:52] Eu acho que...
[47:52 - 47:55] Eu acho que assim,
[47:55 - 47:56] você tem que saber crescer,
[47:56 - 47:58] mas é igual o Hermundo ali,
[47:58 - 47:58] tá ligado?
[47:59 - 47:59] O Hermundo ali,
[48:00 - 48:01] eu conheço um pouquinho da história dele,
[48:01 - 48:02] o cara,
[48:02 - 48:03] ele quer crescer,
[48:03 - 48:03] mas ele fala,
[48:03 - 48:03] não,
[48:04 - 48:04] até aqui eu vou,
[48:04 - 48:05] daqui é minha família,
[48:05 - 48:06] eu quero ter meu tempo com a minha família,
[48:06 - 48:07] não sei o quê,
[48:07 - 48:08] sabe?
[48:08 - 48:08] Agora,
[48:08 - 48:09] essa pessoa que eu estou falando,
[48:09 - 48:10] às vezes,
[48:10 - 48:12] o cara parece que ele está...
[48:12 - 48:13] Está para quebrar,
[48:13 - 48:13] entendeu?
[48:14 - 48:15] E, enfim...
[48:15 - 48:16] Ah, não, não,
[48:16 - 48:16] é igual.
[48:16 - 48:17] Mas, cara,
[48:17 - 48:17] eu vou te falar,
[48:17 - 48:18] quanto mais você tem,
[48:19 - 48:20] na hora que você tem,
[48:20 - 48:20] todo mundo te ajuda,
[48:21 - 48:22] todo mundo estende a mão,
[48:22 - 48:22] todo mundo fala,
[48:23 - 48:25] como você realmente quebra,
[48:25 - 48:26] que eu já quebrei mais de uma vez.
[48:26 - 48:27] Poucas pessoas são as que te ajudam
[48:27 - 48:29] e que te ajudam
[48:29 - 48:30] com as que você nunca ajudou,
[48:30 - 48:30] nunca na vida.
[48:32 - 48:32] Cara,
[48:32 - 48:35] eu já quebrei,
[48:35 - 48:35] assim,
[48:35 - 48:36] duas vezes,
[48:36 - 48:36] assim,
[48:36 - 48:37] de nível do tipo,
[48:37 - 48:38] de, cara,
[48:38 - 48:39] só tenho dois mil reais no bolso,
[48:40 - 48:41] não tenho onde morar,
[48:42 - 48:43] dois mil reais no bolso,
[48:43 - 48:44] não tinha trabalho,
[48:44 - 48:45] eu não tinha trabalho,
[48:45 - 48:46] não sabia o que ia fazer
[48:46 - 48:46] no mês seguinte,
[48:47 - 48:47] e, mano,
[48:47 - 48:48] eu tive que me virar,
[48:48 - 48:48] tá ligado?
[48:48 - 48:49] E isso,
[48:49 - 48:50] e foi uma merda na época,
[48:50 - 48:51] e seria uma merda
[48:51 - 48:53] em qualquer época.
[48:54 - 48:54] Então,
[48:54 - 48:55] dois mil reais no bolso,
[48:55 - 48:55] não tinha trabalho,
[48:56 - 48:57] não tinha onde morar exatamente,
[48:57 - 48:58] fui expulso do lugar que eu estava,
[48:59 - 48:59] foi, mano,
[48:59 - 49:00] foi um cenário.
[49:01 - 49:01] E aí,
[49:02 - 49:03] só que graças a Deus,
[49:03 - 49:03] dali,
[49:03 - 49:03] Deus me guiou,
[49:03 - 49:04] nunca deixou faltar nada.
[49:05 - 49:05] Então,
[49:06 - 49:07] e o meu pai também,
[49:07 - 49:08] meu pai já é falecido,
[49:08 - 49:09] mas meu pai,
[49:09 - 49:11] ele já tomou uma bomba
[49:11 - 49:11] de dois sócios,
[49:11 - 49:12] cara,
[49:12 - 49:13] que ele tomou prejuízo
[49:13 - 49:13] de, na época,
[49:14 - 49:14] na época,
[49:14 - 49:14] uns 10 anos atrás,
[49:15 - 49:16] de um milhão de reais,
[49:16 - 49:16] na época.
[49:16 - 49:17] Mano,
[49:17 - 49:18] é muita grana.
[49:18 - 49:18] Hoje em dia,
[49:18 - 49:19] se fosse equivalente àquela época,
[49:20 - 49:20] eu sei lá quanto daria.
[49:21 - 49:21] E os caras,
[49:21 - 49:22] literalmente,
[49:22 - 49:23] cara,
[49:23 - 49:25] eu sei que ele terminou de pagar
[49:25 - 49:26] o prejuízo dele,
[49:26 - 49:28] acho que uns dois anos atrás.
[49:28 - 49:29] Entendeu?
[49:29 - 49:30] Ele terminou de pagar,
[49:30 - 49:30] fez acordos,
[49:30 - 49:31] caramba.
[49:31 - 49:31] Meu pai,
[49:31 - 49:32] ele foi,
[49:32 - 49:33] meu pai na época,
[49:33 - 49:34] ele chegou a ser a primeira empresa
[49:34 - 49:35] a fornecer lanche para o Rock in Rio.
[49:37 - 49:37] Tá ligado?
[49:37 - 49:37] Tá ligado?
[49:38 - 49:38] E foi essa empresa
[49:38 - 49:39] que ele tomou o calote lá,
[49:39 - 49:40] tomou a bomba.
[49:40 - 49:41] E aí,
[49:41 - 49:44] Você sabe mesmo?
[49:46 - 49:46] Sei,
[49:46 - 49:47] ele tá maluco aqui.
[49:47 - 49:47] No Rio,
[49:47 - 49:48] os caras são reis dessa merda.
[49:49 - 49:50] Eles tem que olhar
[49:50 - 49:51] porque eles venderam barro
[49:51 - 49:52] do Rock in Rio.
[49:52 - 49:53] Chegou a Brasil ou não?
[49:53 - 49:54] Cara, não, mano.
[49:54 - 49:56] Eles bebem muito até hoje.
[49:56 - 49:56] Gente,
[49:56 - 49:57] já que nós estamos falando
[49:57 - 49:58] de falência e isso,
[49:59 - 50:00] eu quero compartilhar algo
[50:00 - 50:00] com vocês
[50:00 - 50:02] que é assim,
[50:02 - 50:04] eu acabei de sair
[50:04 - 50:04] de uma falência
[50:04 - 50:05] total.
[50:06 - 50:06] Eu perdi tudo.
[50:06 - 50:07] Carro,
[50:07 - 50:07] casamento,
[50:08 - 50:08] família,
[50:09 - 50:09] tudo
[50:09 - 50:11] por conta de um ex-sócio
[50:11 - 50:13] que me roubou
[50:13 - 50:14] e eu vou dizer para vocês,
[50:15 - 50:16] foi a partir de novembro,
[50:17 - 50:18] dezembro do ano passado
[50:18 - 50:18] que a minha vida começou
[50:18 - 50:21] a dar novamente uma guinada.
[50:21 - 50:22] Então,
[50:22 - 50:25] eu falo,
[50:26 - 50:27] a inteligência artificial
[50:27 - 50:28] ela tem mudado a minha vida.
[50:29 - 50:29] Então,
[50:29 - 50:30] mais do que um propósito,
[50:31 - 50:32] é vontade de poder
[50:32 - 50:34] ajudar outras pessoas
[50:34 - 50:35] a vencerem também.
[50:35 - 50:37] Não é só para mim,
[50:37 - 50:38] mas é de saber que
[50:38 - 50:39] nós somos capazes
[50:39 - 50:40] de transformar a vida
[50:40 - 50:41] de outras pessoas.
[50:42 - 50:42] E, Alan,
[50:43 - 50:44] quando você começou a falar,
[50:45 - 50:45] eu quero te dizer
[50:45 - 50:46] que você tem um coração
[50:46 - 50:48] totalmente ensinável.
[50:49 - 50:51] E cada um de nós aqui,
[50:51 - 50:52] eu vou falar por cada um
[50:52 - 50:53] porque eu estou percebendo
[50:53 - 50:53] a essência
[50:53 - 50:54] de cada um aqui.
[50:55 - 50:56] A gente está disposto
[50:56 - 50:57] também a fazer você crescer.
[50:58 - 50:59] E você pode contar comigo,
[50:59 - 51:00] pode contar com o Renato,
[51:00 - 51:00] com o Ronan,
[51:01 - 51:01] com cada um de nós.
[51:02 - 51:02] E principalmente
[51:02 - 51:03] com o nosso mentor,
[51:03 - 51:04] que é o Bruno.
[51:04 - 51:04] Então,
[51:05 - 51:05] boi.
[51:06 - 51:07] essa história de faculdade,
[51:07 - 51:07] cara,
[51:07 - 51:08] eu já tirei isso
[51:08 - 51:09] da minha mentalidade
[51:09 - 51:10] já tem mais de sete anos
[51:10 - 51:11] da minha vida.
[51:12 - 51:12] E hoje,
[51:12 - 51:13] cada vez mais,
[51:13 - 51:13] eu tenho essa certeza
[51:13 - 51:15] que é estudar,
[51:15 - 51:16] avançar,
[51:16 - 51:16] estudar.
[51:16 - 51:17] E se você quer realmente
[51:17 - 51:18] ser empreendedor,
[51:18 - 51:19] não vai ser a faculdade
[51:19 - 51:20] que vai te transformar
[51:20 - 51:21] no empreendedor.
[51:21 - 51:22] O empreendedorismo
[51:22 - 51:22] está aqui fora,
[51:22 - 51:23] é no dia a dia.
[51:24 - 51:24] Entendeu?
[51:24 - 51:25] Então,
[51:25 - 51:26] compartilhando com vocês
[51:26 - 51:27] uma história
[51:27 - 51:28] que é muito dolorida
[51:28 - 51:28] da minha vida,
[51:29 - 51:31] porque mais do que perder dinheiro,
[51:31 - 51:32] o que mais me dói
[51:32 - 51:32] foi ter perdido
[51:32 - 51:33] o meu casamento,
[51:33 - 51:34] a minha família.
[51:34 - 51:37] E eu ter dividido
[51:37 - 51:38] um espaço
[51:38 - 51:39] com várias outras pessoas.
[51:39 - 51:39] E hoje,
[51:40 - 51:40] eu posso dizer para vocês assim,
[51:41 - 51:43] no dia 17 de janeiro de 2026,
[51:43 - 51:43] eu tive a oportunidade
[51:43 - 51:44] de ter de volta
[51:44 - 51:45] o meu espaço próprio.
[51:46 - 51:46] Hoje,
[51:46 - 51:47] eu moro aqui
[51:47 - 51:48] dentro de um apartamento
[51:48 - 51:50] onde não tem televisão,
[51:50 - 51:51] ainda,
[51:51 - 51:51] por enquanto,
[51:52 - 51:53] mas tudo está sendo construído
[51:53 - 51:55] aos poucos
[51:55 - 51:56] e Deus está restaurando
[51:56 - 51:56] a minha vida.
[51:57 - 51:57] Então, Bruno,
[51:58 - 51:58] mais uma vez,
[51:58 - 51:59] eu tenho que te agradecer
[51:59 - 52:00] porque você
[52:00 - 52:02] soube ser sem filha
[52:02 - 52:03] sem saber
[52:03 - 52:04] da minha verdadeira história,
[52:04 - 52:05] sem conhecer a minha história
[52:05 - 52:06] e você me deu a oportunidade
[52:06 - 52:07] de estar aqui dentro.
[52:07 - 52:07] Então,
[52:07 - 52:08] dê honra que a gente dá honra.
[52:08 - 52:09] Imagina,
[52:09 - 52:09] que é isso,
[52:09 - 52:09] Fih?
[52:10 - 52:10] Imagina.
[52:11 - 52:12] Nem gosto,
[52:12 - 52:13] enfim,
[52:13 - 52:14] não gosto de...
[52:14 - 52:15] Fico sem jeito
[52:15 - 52:15] com essas coisas,
[52:15 - 52:16] mas não...
[52:16 - 52:17] Se eu for falar
[52:17 - 52:18] do Bruno aqui,
[52:18 - 52:19] eu nem quero falar.
[52:19 - 52:20] Eu sei que eu tenho
[52:20 - 52:20] alguma coisa,
[52:20 - 52:20] com ele.
[52:21 - 52:22] O que a gente tem
[52:22 - 52:23] é segredo.
[52:24 - 52:25] Mas o que a gente
[52:25 - 52:26] tem com o Bruno
[52:26 - 52:27] e o que a gente
[52:27 - 52:27] está com o Bruno
[52:27 - 52:29] é uma conexão verdadeira.
[52:30 - 52:30] É,
[52:30 - 52:33] mas o Bruno é diferenciado,
[52:33 - 52:34] é uma pessoa diferenciada
[52:34 - 52:34] de Deus,
[52:35 - 52:36] porque ele já foi
[52:36 - 52:36] a resposta de orações,
[52:37 - 52:38] já foi a resposta de oração
[52:38 - 52:39] para o mundo é verde.
[52:39 - 52:40] Só que eu não gosto
[52:40 - 52:40] de falar
[52:40 - 52:41] o que a gente fala.
[52:41 - 52:43] eu vou repetir,
[52:43 - 52:43] cara,
[52:44 - 52:45] eu que trabalho
[52:45 - 52:46] com lançamento,
[52:46 - 52:47] trabalho...
[52:47 - 52:48] Eu nunca vi
[52:48 - 52:49] alguém como você,
[52:49 - 52:49] Bruno.
[52:49 - 52:50] Imagina que isso.
[52:50 - 52:51] Não preciso puxar teu saco,
[52:51 - 52:52] ninguém aqui...
[52:52 - 52:52] Ele parece que não
[52:52 - 52:53] puxar teu saco.
[52:54 - 52:55] Você é um cara
[52:55 - 52:56] verdadeiro.
[52:56 - 52:57] Você é um cara
[52:57 - 52:57] que realmente
[52:57 - 52:58] você pega na mão
[52:58 - 52:59] de cada um de nós.
[53:00 - 53:00] Então, assim,
[53:01 - 53:02] parabéns
[53:02 - 53:03] e eu só tente dizer,
[53:03 - 53:04] você vai muito longe.
[53:04 - 53:05] E se defender de mim,
[53:05 - 53:05] do Ronaldo,
[53:06 - 53:06] do Renato,
[53:06 - 53:06] de cada um aqui,
[53:07 - 53:08] você vai mais longe ainda.
[53:08 - 53:08] Amém,
[53:09 - 53:09] que isso.
[53:09 - 53:11] Fico até meio emocionado,
[53:11 - 53:11] mas nem...
[53:11 - 53:12] Não choro,
[53:12 - 53:12] a fim de ninguém
[53:12 - 53:13] vai chorar aqui nem feio.
[53:14 - 53:14] Estou de boa.
[53:15 - 53:15] Mas, enfim.
[53:15 - 53:16] Ó, agora aqui,
[53:16 - 53:17] tirando o João
[53:17 - 53:18] e o Renato,
[53:18 - 53:19] parece que são dois caras
[53:19 - 53:20] que estão bem evoluídos,
[53:20 - 53:21] Alan,
[53:22 - 53:22] o Cris,
[53:22 - 53:23] não sei quem mais está aí ainda,
[53:24 - 53:24] que é o Chaco...
[53:24 - 53:25] Renato,
[53:25 - 53:25] o Wesley.
[53:26 - 53:28] Vamos criar um...
[53:28 - 53:28] Não,
[53:28 - 53:30] vamos criar um desafio
[53:30 - 53:31] de 15 dias para nós aqui
[53:31 - 53:32] que somos mais capazes,
[53:32 - 53:33] um MVP de...
[53:33 - 53:34] Deixa eu entrar.
[53:35 - 53:35] Ah, tá.
[53:35 - 53:35] Deixa eu entrar.
[53:36 - 53:36] Vai chegar para nós.
[53:36 - 53:37] Em real.
[53:37 - 53:38] Eu entro.
[53:38 - 53:40] 15 dias para criar um MVPzinho,
[53:40 - 53:40] só para de boa,
[53:40 - 53:42] a gente vai fazer um desafio ajuda,
[53:42 - 53:43] desafio...
[53:43 - 53:44] Se não tiver um desafio,
[53:45 - 53:45] você chega em casa e deita.
[53:46 - 53:46] É.
[53:46 - 53:47] Assiste um filme.
[53:47 - 53:48] E aí,
[53:48 - 53:49] agora um pouquinho todo dia
[53:49 - 53:50] faz o bagulho lá.
[53:50 - 53:50] Entendeu?
[53:50 - 53:51] Então vamos fazer o seguinte,
[53:52 - 53:53] então vamos fazer o seguinte,
[53:53 - 53:54] eu vou entrar nesse desafio com vocês
[53:54 - 53:55] e aí a gente marca
[53:55 - 53:56] todo sábado,
[53:56 - 53:56] meio-dia,
[53:57 - 53:58] a gente ter uma conversa,
[53:58 - 53:59] a gente vai analisar
[53:59 - 54:01] o andamento de cada um.
[54:01 - 54:01] Pode ser?
[54:01 - 54:03] Da gente fazer live,
[54:04 - 54:05] da gente marca aqui,
[54:05 - 54:06] só mais que...
[54:06 - 54:06] Não tem na barriga,
[54:06 - 54:08] tá vendo a importância do desafio?
[54:09 - 54:09] Sim,
[54:09 - 54:11] porque é o lance do desafio,
[54:11 - 54:11] etc.,
[54:11 - 54:12] e se não tem cobrança,
[54:13 - 54:14] também às vezes não é.
[54:14 - 54:14] Então a gente tem que ter
[54:14 - 54:15] essa pressãozinha.
[54:15 - 54:16] A pressão é o que...
[54:16 - 54:18] que tem no exército,
[54:18 - 54:18] a gente falava
[54:18 - 54:20] é no fogo mais forte
[54:20 - 54:21] que se forja o aço bom.
[54:21 - 54:23] Então o lance é pressão.
[54:23 - 54:25] Se você não tem pressão de ninguém,
[54:25 - 54:26] vai ter agora.
[54:26 - 54:27] Certo?
[54:27 - 54:28] Inclusive você, Alan.
[54:28 - 54:30] Você tem que já...
[54:30 - 54:30] a sua missão de hoje
[54:30 - 54:31] é pensar numa ideia
[54:31 - 54:32] que você vai querer desenvolver
[54:32 - 54:34] e já começar a planejar
[54:34 - 54:36] como que você vai desenvolver ela.
[54:36 - 54:37] Fechou?
[54:37 - 54:38] Pode, inclusive,
[54:38 - 54:38] usar a IA
[54:38 - 54:39] para te ajudar a ter ideias
[54:39 - 54:42] de produto que você vai lançar.
[54:43 - 54:53] Não, acho que tem ainda o Plano Pro.
[54:54 - 54:55] Acho que tem.
[54:59 - 55:00] Deixa eu ver aqui.
[55:01 - 55:02] Eu acho que o Cloud AI
[55:02 - 55:03] ainda tem o Plano Pro.
[55:03 - 55:05] O Plano de 200
[55:05 - 55:05] começa a ir para o Max, né?
[55:09 - 55:10] Deixa eu ver.
[55:13 - 55:18] Tem, tem sim.
[55:19 - 55:19] É que o meu está em real aqui,
[55:20 - 55:21] mas está R$92, né?
[55:21 - 55:22] Mais ou menos convertendo aí.
[55:22 - 55:23] Não, beleza.
[55:23 - 55:24] Beleza.
[55:24 - 55:26] Ó, estou fazendo um bagulho aqui.
[55:27 - 55:28] O melhor que ganhar,
[55:29 - 55:30] tirando o Renato
[55:30 - 55:31] e o João Vitor,
[55:32 - 55:33] ganha aí um vale de 200.
[55:33 - 55:33] Discriminado.
[55:34 - 55:35] Ganha aí um vale de 200.
[55:36 - 55:40] Eu ganhei um vale de 200 de 20 dólares
[55:40 - 55:41] cada cada produção do projeto.
[55:41 - 55:42] Espirro.
[55:42 - 55:43] tem que ter essa porra,
[55:43 - 55:44] senão a gente vai morrer.
[55:44 - 55:45] Boa.
[55:45 - 55:46] A gente não vale toque aí, hein?
[55:46 - 55:47] 20 dólares de toque.
[55:48 - 55:48] Boa.
[55:48 - 55:49] E vamos,
[55:50 - 55:52] vamos que talvez a gente já entre com o Max depois.
[55:53 - 55:53] Fazer aí um,
[55:54 - 55:55] dar um mês de plano Max,
[55:55 - 55:57] que é o de 550,
[55:57 - 55:58] não, é 200 dólares, né?
[55:58 - 55:58] Para você.
[55:59 - 56:00] Eu estou fora,
[56:00 - 56:01] se eu estou fora,
[56:01 - 56:01] eu não aceito,
[56:02 - 56:03] mas eu não compartilhar.
[56:04 - 56:06] Eu dobro a porta para o Alapacri,
[56:06 - 56:06] para quem está no Brasil,
[56:06 - 56:07] que é duro,
[56:07 - 56:07] que é duro.
[56:07 - 56:08] O Brasil é duro, né?
[56:08 - 56:09] No final do,
[56:10 - 56:10] vai,
[56:10 - 56:11] nos 15 dias depois lá,
[56:11 - 56:12] a gente faz um mês aí
[56:12 - 56:13] de plano Max.
[56:14 - 56:15] E aí, Al?
[56:16 - 56:17] Dois mais dois é quanto agora?
[56:18 - 56:18] Sim.
[56:19 - 56:19] É isso,
[56:19 - 56:20] é esse um a mais aí
[56:20 - 56:21] que a gente precisa porra,
[56:21 - 56:22] assim como eu também,
[56:22 - 56:22] todo mundo.
[56:23 - 56:23] E vamos embora para cima.
[56:24 - 56:24] O cara,
[56:24 - 56:24] se sair dois,
[56:25 - 56:25] três,
[56:25 - 56:25] já tem dois,
[56:25 - 56:26] tem o Jô,
[56:26 - 56:27] tem o Renato,
[56:27 - 56:28] o Bruno precisa falar,
[56:28 - 56:29] tem que sair mais um de nós aqui,
[56:29 - 56:29] mais dois,
[56:29 - 56:30] mais três,
[56:30 - 56:30] mais quatro.
[56:30 - 56:33] imagina,
[56:33 - 56:33] imagina,
[56:33 - 56:34] imagina,
[56:34 - 56:34] que é isso.
[56:37 - 56:38] Amém.
[56:38 - 56:39] Mano,
[56:39 - 56:39] mas não esquece,
[56:39 - 56:40] toda a honra glória
[56:40 - 56:41] sempre é Jesus Cristo,
[56:41 - 56:41] velho.
[56:41 - 56:42] Ele é o único que pode,
[56:42 - 56:43] que realmente te ajuda,
[56:43 - 56:44] que realmente pode te ajudar.
[56:44 - 56:55] Algo gamificado, né?
[57:09 - 57:09] Boa.
[57:10 - 57:10] Pronto inicial
[57:10 - 57:12] para você jogar na IA hoje.
[57:12 - 57:13] Estou querendo desenvolver
[57:13 - 57:14] uma aplicação
[57:14 - 57:15] que seja focada
[57:15 - 57:16] para ajudar crianças
[57:16 - 57:17] ou, enfim,
[57:17 - 57:18] jovens a entenderem
[57:18 - 57:19] X tema
[57:19 - 57:21] e quero que seja algo gamificado
[57:21 - 57:22] e que envolva inteligência artificial.
[57:23 - 57:23] Entendeu?
[57:23 - 57:24] Mano, você vai explorar.
[57:24 - 57:25] Aí vai gerar algumas ideias
[57:25 - 57:25] para você,
[57:25 - 57:26] você vê qual que você acha,
[57:26 - 57:27] você com o seu histórico
[57:27 - 57:27] de professor,
[57:27 - 57:28] qual que mais ajudaria
[57:28 - 57:29] a galera.
[57:30 - 57:30] E aí,
[57:30 - 57:32] os melhores negócios
[57:32 - 57:33] saem de profissionais
[57:33 - 57:34] que entendem a área,
[57:34 - 57:34] certo?
[57:34 - 57:34] Então, por exemplo,
[57:35 - 57:36] Ronan é desse meio aí
[57:36 - 57:37] de reforma, né?
[57:38 - 57:39] É de construção,
[57:39 - 57:40] da construção,
[57:40 - 57:40] etc.
[57:40 - 57:41] O Renato é de cripto.
[57:42 - 57:43] O João,
[57:43 - 57:43] ele veio também
[57:43 - 57:44] do tráfego, né?
[57:44 - 57:45] Vem do tráfego
[57:45 - 57:45] e está indo
[57:45 - 57:46] nessa área de consultoria.
[57:47 - 57:47] A Cris,
[57:47 - 57:48] estou conhecendo
[57:48 - 57:49] mais agora,
[57:49 - 57:50] mas você também veio
[57:50 - 57:51] de qual setor
[57:51 - 57:51] que você veio?
[57:53 - 57:53] Entendi.
[57:53 - 57:54] Qual o setor
[57:54 - 57:55] que você veio
[57:55 - 57:55] antes de começar
[57:55 - 57:55] com o Iá?
[57:57 - 57:57] Design.
[57:57 - 57:58] Ah, design.
[57:59 - 58:00] O meu,
[58:00 - 58:01] eu tenho um background
[58:01 - 58:02] de data science
[58:02 - 58:02] e tal e tal,
[58:03 - 58:03] e também de gestão
[58:03 - 58:04] de tráfego depois.
[58:05 - 58:05] Então,
[58:05 - 58:06] as melhores soluções,
[58:06 - 58:06] elas são criadas
[58:06 - 58:07] por pessoas
[58:07 - 58:08] que sabem
[58:08 - 58:09] do problema,
[58:09 - 58:09] entendeu?
[58:10 - 58:11] Que estão ali,
[58:11 - 58:11] que estão no dia a dia.
[58:12 - 58:12] Então,
[58:12 - 58:13] pega a tua experiência
[58:13 - 58:13] com o professor
[58:13 - 58:14] e vê,
[58:14 - 58:14] pô,
[58:14 - 58:15] se tivesse algo que,
[58:15 - 58:16] se eu tivesse isso
[58:16 - 58:17] na minha época,
[58:17 - 58:18] isso ia me ajudar muito.
[58:18 - 58:18] Sabe?
[58:18 - 58:19] Começa por essa linha
[58:19 - 58:19] de raciocínio.
[58:20 - 58:21] E aí você começa
[58:21 - 58:21] a ter ideias
[58:21 - 58:22] e aí você pode,
[58:22 - 58:23] quem sabe,
[58:23 - 58:25] e a coeducação
[58:25 - 58:25] é uma das coisas
[58:25 - 58:26] que as empresas
[58:26 - 58:27] querem mais investir
[58:27 - 58:28] porque é muito bem visto.
[58:28 - 58:31] É muito notícia,
[58:31 - 58:32] sabe?
[58:32 - 58:33] É muito noticiável
[58:33 - 58:33] falar isso.
[58:34 - 58:34] Ah, brasileiro
[58:34 - 58:35] cria a solução
[58:35 - 58:36] que ajuda crianças
[58:36 - 58:37] a entender matemática,
[58:37 - 58:37] não sei o quê.
[58:38 - 58:38] Cara,
[58:38 - 58:38] isso é muito noticiável,
[58:39 - 58:40] você consegue fazer isso,
[58:40 - 58:40] entendeu?
[58:41 - 58:43] E aí é só colocar a mão,
[58:43 - 58:44] agora é muito bonitinho
[58:44 - 58:44] a fala,
[58:44 - 58:45] agora é colocar tudo em prática.
[58:46 - 58:46] Quando começar
[58:46 - 58:47] a ter as dores
[58:47 - 58:47] é que a gente vê
[58:47 - 58:49] a qualidade do guerreiro.
[58:49 - 58:50] É.
[58:52 - 58:53] E é isso, galera.
[58:53 - 58:53] É, eu vi que sua cabeça
[58:53 - 58:54] explodiu ela.
[58:54 - 58:54] É isso aí,
[58:54 - 58:55] é isso aí tudo.
[58:56 - 58:56] Rapaziada,
[58:56 - 58:57] eu vou ter que fazer
[58:57 - 58:57] uma picanha ali.
[58:57 - 58:58] Boa.
[58:59 - 59:00] Caraca,
[59:00 - 59:02] não pode.
[59:03 - 59:03] Não pode
[59:03 - 59:04] ter picanha hoje.
[59:04 - 59:05] É pecado
[59:05 - 59:05] fazer picanha
[59:05 - 59:07] com a gente longe de você.
[59:07 - 59:07] Não,
[59:07 - 59:08] eu vou te montar
[59:08 - 59:08] nessa discussão.
[59:11 - 59:13] Não é luxo não,
[59:13 - 59:13] pô.
[59:15 - 59:16] 31 conto,
[59:16 - 59:17] que é foda, mano.
[59:17 - 59:17] Cara,
[59:18 - 59:18] carne é carne.
[59:18 - 59:19] picanha é uma picanha
[59:19 - 59:20] mais barata.
[59:20 - 59:21] Eu nem tenho preço,
[59:21 - 59:22] eu só via picanha.
[59:22 - 59:23] Não tô falando.
[59:23 - 59:23] Não pode.
[59:23 - 59:24] Picanha é uma picanha
[59:24 - 59:25] como se fosse
[59:25 - 59:26] largado pra gente aqui.
[59:27 - 59:27] 20 minutos de trabalho.
[59:28 - 59:30] 20 minutos de trabalho aí.
[59:31 - 59:31] É complicado.
[59:31 - 59:32] não vem.
[59:33 - 59:34] O Alan Cris,
[59:35 - 59:36] o Wesley falou pouco aí.
[59:36 - 59:37] Olha eu tomando,
[59:37 - 59:38] perdoa, Bruno,
[59:38 - 59:39] pô no desafio aí.
[59:39 - 59:39] Imagina.
[59:40 - 59:40] Imagina.
[59:40 - 59:41] A minha motiva,
[59:41 - 59:42] ter um quadro ali
[59:42 - 59:42] pra não chegar
[59:42 - 59:44] e sentar o pau.
[59:44 - 59:45] A gente vai valer
[59:45 - 59:46] o plano Max.
[59:46 - 59:46] Exato.
[59:46 - 59:47] Ah,
[59:47 - 59:47] só uma coisa,
[59:47 - 59:48] só uma coisa,
[59:48 - 59:48] já pra adiantar,
[59:48 - 59:49] já pra adiantar.
[59:50 - 59:50] Ninguém,
[59:50 - 59:51] ninguém tá autorizado
[59:51 - 59:52] na semana que vem
[59:52 - 59:52] falar assim,
[59:52 - 59:53] não consegui por causa
[59:53 - 59:53] disso,
[59:54 - 59:54] disso,
[59:54 - 59:54] disso.
[59:54 - 59:54] Mano,
[59:54 - 59:55] não me interessa.
[59:55 - 59:56] Não me interessa.
[59:56 - 59:57] Não me interessa
[59:57 - 59:58] nenhum tipo de desculpa.
[59:58 - 59:58] Certo?
[59:59 - 59:59] Beleza?
[01:00:00 - 01:00:00] Não me interessa.
[01:00:01 - 01:00:02] Aqui é regimento militar.
[01:00:03 - 01:00:04] A missão foi dada,
[01:00:04 - 01:00:05] ela tem que ser cumprida.
[01:00:05 - 01:00:06] Não me importa.
[01:00:06 - 01:00:06] Mano,
[01:00:06 - 01:00:07] pode ter caído um raio
[01:00:07 - 01:00:08] e você só tá
[01:00:08 - 01:00:09] o cotoco ali.
[01:00:10 - 01:00:11] Não me interessa.
[01:00:11 - 01:00:11] Você tem que dar um jeito
[01:00:11 - 01:00:12] e vai cumprir
[01:00:12 - 01:00:13] o que precisa ser feito.
[01:00:16 - 01:00:16] Exatamente.
[01:00:17 - 01:00:18] É isso aí, cara.
[01:00:19 - 01:00:19] Mano,
[01:00:19 - 01:00:20] eu juro por Deus,
[01:00:20 - 01:00:21] eu não me venha
[01:00:21 - 01:00:22] com desculpa.
[01:00:22 - 01:00:22] Ninguém,
[01:00:22 - 01:00:23] por gentileza, tá?
[01:00:23 - 01:00:24] E aí, senhor?
[01:00:25 - 01:00:26] Por favor,
[01:00:26 - 01:00:27] por favor,
[01:00:27 - 01:00:28] não tenha esse papo.
[01:00:28 - 01:00:28] Ah,
[01:00:28 - 01:00:30] não tem desculpa, hein?
[01:00:30 - 01:00:31] Sim ou não?
[01:00:31 - 01:00:32] Que seu sim seja não,
[01:00:32 - 01:00:33] que seu não seja não.
[01:00:33 - 01:00:34] Que seu sim seja sim,
[01:00:34 - 01:00:34] seu não seja não.
[01:00:34 - 01:00:35] Oxi.
[01:00:36 - 01:00:36] Sim ou não?
[01:00:36 - 01:00:37] Assuma o desafio ou não?
[01:00:39 - 01:00:39] Com certeza.
[01:00:40 - 01:00:41] O doido já tá fazendo picante,
[01:00:41 - 01:00:42] já saiu já.
[01:00:42 - 01:00:42] É isso aí.
[01:00:42 - 01:00:43] Não, tô aqui, pô.
[01:00:43 - 01:00:43] Tô firme e forte.
[01:00:44 - 01:00:44] Não, eu tô dentro,
[01:00:44 - 01:00:45] você tá maluco?
[01:00:45 - 01:00:46] Exato, exato.
[01:00:46 - 01:00:47] E se meter o louco
[01:00:47 - 01:00:48] e não aparecer,
[01:00:48 - 01:00:49] também,
[01:00:49 - 01:00:50] a gente vai dar um jeito
[01:00:50 - 01:00:50] de ir atrás.
[01:00:51 - 01:00:52] Fechou?
[01:00:52 - 01:00:53] Vai criar uma IA
[01:00:53 - 01:00:54] que vai pegar o seu computador
[01:00:54 - 01:00:55] que eu tava no show.
[01:00:55 - 01:00:56] Tá, eu vou falar.
[01:00:56 - 01:00:57] Semana que vem,
[01:00:57 - 01:00:58] semana que vem,
[01:00:58 - 01:00:59] eu comprei um curso
[01:00:59 - 01:01:00] de Design System, né?
[01:01:00 - 01:01:01] Já tem um mês.
[01:01:02 - 01:01:03] E vai ser na semana que vem.
[01:01:03 - 01:01:05] Mas entre participar
[01:01:05 - 01:01:06] da minha comunidade
[01:01:06 - 01:01:07] e lá,
[01:01:07 - 01:01:07] pode ter certeza
[01:01:07 - 01:01:08] que eu vou estar aqui
[01:01:08 - 01:01:09] na próxima semana.
[01:01:09 - 01:01:11] Crie o seu próprio Design System.
[01:01:11 - 01:01:12] Não, é isso.
[01:01:13 - 01:01:14] E não precisa,
[01:01:14 - 01:01:15] e não precisa ficar
[01:01:15 - 01:01:15] três horas de novo.
[01:01:16 - 01:01:16] Pode ser meia hora
[01:01:16 - 01:01:17] só pra gente atualizar,
[01:01:17 - 01:01:18] ver o que cada um tá fazendo.
[01:01:18 - 01:01:19] Fechou, fechou.
[01:01:19 - 01:01:19] Maravilha.
[01:01:19 - 01:01:26] Não, mas aí não me...
[01:01:26 - 01:01:27] Cara, eu não me importo,
[01:01:27 - 01:01:29] eu não me importo com...
[01:01:29 - 01:01:31] Não me importo.
[01:01:32 - 01:01:33] Lembra, lembra...
[01:01:33 - 01:01:35] Lembra que eu te...
[01:01:35 - 01:01:44] Eu não me importo.
[01:01:44 - 01:01:45] Eu acho que ele tá criando, né?
[01:01:46 - 01:01:46] Eu sei, não sei.
[01:01:47 - 01:01:49] Eu já tô querendo...
[01:01:49 - 01:01:51] Esse não, não é, mano.
[01:01:51 - 01:01:52] É porque eu mantenho
[01:01:52 - 01:01:53] até parar de funcionar.
[01:01:53 - 01:01:54] E parar de funcionar eu troco.
[01:01:55 - 01:01:55] Mas...
[01:01:55 - 01:01:56] Pelo amor de Deus.
[01:01:56 - 01:01:57] É...
[01:01:57 - 01:01:59] O Lance, eu já tava querendo trocar
[01:01:59 - 01:02:00] não porque ele parou de funcionar,
[01:02:00 - 01:02:00] mas porque, mano,
[01:02:00 - 01:02:01] eu achei que era eu
[01:02:01 - 01:02:02] que não tava conseguindo configurar ele,
[01:02:02 - 01:02:03] mas não, ele é...
[01:02:03 - 01:02:04] Na JBL era pra ser mó bom
[01:02:04 - 01:02:05] e não é.
[01:02:05 - 01:02:06] Mas, enfim,
[01:02:06 - 01:02:07] aí eu vou pegar um outro lá.
[01:02:07 - 01:02:07] Meu irmão é youtuber,
[01:02:08 - 01:02:09] ele manja muito dessas paradas
[01:02:09 - 01:02:10] de som, microfone.
[01:02:10 - 01:02:11] Eu vou perguntar pra ele lá
[01:02:11 - 01:02:12] qual que ele...
[01:02:12 - 01:02:12] É...
[01:02:12 - 01:02:13] O que tu ia falar, velho?
[01:02:14 - 01:02:15] O que a gente tava falando?
[01:02:15 - 01:02:16] Concentagem de alunos lá.
[01:02:17 - 01:02:17] Ah, eu...
[01:02:17 - 01:02:18] Mano, igual um dia eu já te falei,
[01:02:19 - 01:02:20] eu já tinha falado pra você.
[01:02:20 - 01:02:21] Eu falei, cara, já me pagaram.
[01:02:22 - 01:02:22] Você entendeu?
[01:02:22 - 01:02:23] A minha parte eu faço.
[01:02:23 - 01:02:24] Eu não...
[01:02:24 - 01:02:25] Eu não...
[01:02:25 - 01:02:25] Eu não...
[01:02:25 - 01:02:26] A minha missão,
[01:02:26 - 01:02:27] eu não sou pai de ninguém, entendeu?
[01:02:29 - 01:02:30] Eu ofereço oportunidade,
[01:02:30 - 01:02:32] mas a responsabilidade de conseguir
[01:02:32 - 01:02:33] ir atrás é de cada um, certo?
[01:02:34 - 01:02:34] É...
[01:02:34 - 01:02:35] Eu tenho uma...
[01:02:35 - 01:02:36] Tem um outro empresário que eu vi
[01:02:36 - 01:02:37] que ele fala assim...
[01:02:37 - 01:02:38] Eu achei muito top.
[01:02:38 - 01:02:38] Ele falou assim,
[01:02:38 - 01:02:39] ah, como é que você lida
[01:02:39 - 01:02:40] com um funcionário desmotivado?
[01:02:40 - 01:02:41] Ele fala, demitido.
[01:02:41 - 01:02:43] Aqui não é lugar pra motivar ninguém,
[01:02:43 - 01:02:44] não é palestra motivacional.
[01:02:44 - 01:02:45] Aqui é lugar de oportunidade.
[01:02:45 - 01:02:45] Quem quer...
[01:02:45 - 01:02:47] E quem quer ir atrás
[01:02:47 - 01:02:47] e se destacar,
[01:02:47 - 01:02:48] vai conseguir.
[01:02:48 - 01:02:48] Agora,
[01:02:49 - 01:02:49] eu não sou pai de ninguém
[01:02:49 - 01:02:51] e não vou treinar ninguém
[01:02:51 - 01:02:51] no sentido de
[01:02:51 - 01:02:53] se a pessoa pegar na mão
[01:02:53 - 01:02:54] e fazer ali...
[01:02:54 - 01:02:54] Não, cara,
[01:02:54 - 01:02:55] eu te dou a porta.
[01:02:55 - 01:02:55] Agora,
[01:02:56 - 01:02:57] atravessar ela é você.
[01:02:57 - 01:02:57] Entendeu?
[01:02:58 - 01:02:58] Então...
[01:02:58 - 01:02:59] Sabendo disso, João,
[01:02:59 - 01:03:01] por isso que eu propus
[01:03:01 - 01:03:02] esse desafiozinho,
[01:03:02 - 01:03:03] porque a gente consegue perceber
[01:03:03 - 01:03:04] medos que todo mundo tem.
[01:03:05 - 01:03:05] Por exemplo,
[01:03:05 - 01:03:06] o Alan é um cara
[01:03:06 - 01:03:07] que a primeira vez que está entrando,
[01:03:07 - 01:03:08] então automaticamente
[01:03:08 - 01:03:09] o cérebro dele vai estar cheio de medo,
[01:03:09 - 01:03:10] bloqueio pra começar
[01:03:10 - 01:03:10] e...
[01:03:10 - 01:03:11] Assim que é bom.
[01:03:11 - 01:03:12] Assim que é bom.
[01:03:12 - 01:03:12] Então,
[01:03:13 - 01:03:14] faz esses desafiozinhos,
[01:03:14 - 01:03:14] cara.
[01:03:14 - 01:03:15] Estimula o cara a vir.
[01:03:15 - 01:03:16] Por um outro lado,
[01:03:16 - 01:03:17] pode dar um choque ao contrário também,
[01:03:17 - 01:03:18] mas eu tenho o telefone dele,
[01:03:18 - 01:03:19] ali por trás eu vou amaciando.
[01:03:20 - 01:03:20] Não estou dizendo
[01:03:20 - 01:03:21] que você vai desistir,
[01:03:21 - 01:03:23] falando só possibilidades de cérebro,
[01:03:23 - 01:03:24] convenção mesmo,
[01:03:24 - 01:03:24] é humano,
[01:03:24 - 01:03:25] é padrão pra todo mundo.
[01:03:25 - 01:03:25] Sim.
[01:03:26 - 01:03:26] Tudo que é novo,
[01:03:26 - 01:03:27] tudo que é novo,
[01:03:28 - 01:03:29] é...
[01:03:29 - 01:03:30] Uma coisa de sobrevivência,
[01:03:30 - 01:03:30] total,
[01:03:30 - 01:03:31] dejeitado,
[01:03:31 - 01:03:32] é uma coisa que eu vou fazer.
[01:03:32 - 01:03:32] Sim,
[01:03:33 - 01:03:33] mas, mano,
[01:03:33 - 01:03:35] mas se prepara,
[01:03:35 - 01:03:35] se prepara,
[01:03:35 - 01:03:36] que assim,
[01:03:36 - 01:03:37] quando a gente está pra mudar de vida,
[01:03:37 - 01:03:38] Satanás,
[01:03:38 - 01:03:38] o inimigo,
[01:03:38 - 01:03:40] ele manda uns bagulho
[01:03:40 - 01:03:41] de onde você menos espera
[01:03:41 - 01:03:43] e vai te pôr a prova
[01:03:43 - 01:03:44] no máximo
[01:03:44 - 01:03:45] que você possa imaginar.
[01:03:45 - 01:03:46] Até usando,
[01:03:46 - 01:03:46] às vezes,
[01:03:46 - 01:03:47] gente próxima de você.
[01:03:48 - 01:03:48] Entendeu?
[01:03:49 - 01:03:50] Principalmente,
[01:03:50 - 01:03:51] gente de cabelo louro.
[01:03:52 - 01:03:52] Olá,
[01:03:52 - 01:03:53] um exemplo aqui
[01:03:53 - 01:03:54] que aconteceu recentemente.
[01:03:54 - 01:03:55] Eu estou dando uma...
[01:03:55 - 01:03:56] Estou dando uma...
[01:03:56 - 01:03:56] Estou dando uma...
[01:03:56 - 01:03:58] A prefeitura aqui da cidade
[01:03:58 - 01:03:59] e aí eu estava conversando
[01:03:59 - 01:04:00] com esse vereador.
[01:04:01 - 01:04:02] Só que esse vereador
[01:04:02 - 01:04:03] tem uma questão.
[01:04:03 - 01:04:04] Ele é amigo
[01:04:04 - 01:04:05] de uma ex-namorada
[01:04:05 - 01:04:07] que tem relação ali,
[01:04:07 - 01:04:08] quase três anos ali,
[01:04:08 - 01:04:09] enfim.
[01:04:09 - 01:04:10] Terminando tudo tranquilo.
[01:04:11 - 01:04:12] Ela me não ganhei esse tipo.
[01:04:12 - 01:04:12] Ficou o quê?
[01:04:12 - 01:04:13] No final das contas,
[01:04:13 - 01:04:13] eu soube por voz
[01:04:13 - 01:04:14] de outra pessoa
[01:04:14 - 01:04:15] que estava falando mal de mim
[01:04:15 - 01:04:16] de essas situações
[01:04:16 - 01:04:18] que, no ponto certo,
[01:04:18 - 01:04:19] nunca foram verdades
[01:04:19 - 01:04:21] e aí ele ficou medeceu
[01:04:21 - 01:04:21] de continuar
[01:04:21 - 01:04:22] pela pluralidade a ela.
[01:04:22 - 01:04:24] A gente tem mais utilidade
[01:04:24 - 01:04:25] para mim que ele comigo.
[01:04:25 - 01:04:26] Mas estava tudo me dando certo.
[01:04:27 - 01:04:27] O que aconteceu?
[01:04:28 - 01:04:29] Eu, como não sou menino
[01:04:29 - 01:04:30] fraco das ideias
[01:04:30 - 01:04:31] e eu fico parado,
[01:04:31 - 01:04:32] eu fico diretamente
[01:04:32 - 01:04:33] no prefeito.
[01:04:33 - 01:04:34] Já marquei reunião
[01:04:34 - 01:04:36] para o próximo início de mês agora.
[01:04:36 - 01:04:37] Então, tipo assim,
[01:04:37 - 01:04:38] vai acontecer o caso.
[01:04:38 - 01:04:38] vai acontecer.
[01:04:39 - 01:04:40] As pessoas querem filmar
[01:04:40 - 01:04:40] de alguma forma.
[01:04:41 - 01:04:41] E ela sabe que no tempo
[01:04:41 - 01:04:42] que eu estava com ela,
[01:04:43 - 01:04:44] eu era do mundo do dropshipping,
[01:04:44 - 01:04:45] estava na coisa,
[01:04:45 - 01:04:45] a gente fala,
[01:04:45 - 01:04:47] eu tenho um faturamento
[01:04:47 - 01:04:48] depois de caindo,
[01:04:48 - 01:04:49] falir,
[01:04:49 - 01:04:50] e aí eu renovei,
[01:04:50 - 01:04:50] sabe,
[01:04:50 - 01:04:51] na vida da gente renovar,
[01:04:52 - 01:04:53] as pessoas não aceitam
[01:04:53 - 01:04:54] o João de antigamente
[01:04:54 - 01:04:55] ser melhor,
[01:04:55 - 01:04:55] o João de hoje
[01:04:55 - 01:04:56] ser melhor do que o dia antigamente.
[01:04:57 - 01:04:57] Então,
[01:04:57 - 01:04:58] elas ficam com aquele mesmo,
[01:04:58 - 01:04:58] ah, ele mudou
[01:04:58 - 01:04:59] e eu estou no mesmo lugar.
[01:04:59 - 01:05:00] É o mesmo pensamento.
[01:05:01 - 01:05:01] Então é isso,
[01:05:01 - 01:05:02] não tem isso.
[01:05:02 - 01:05:03] Conceito o céu,
[01:05:03 - 01:05:03] vai,
[01:05:03 - 01:05:04] vai em frente.
[01:05:05 - 01:05:06] É uma maneira
[01:05:06 - 01:05:06] que o diabo
[01:05:06 - 01:05:07] usa muito
[01:05:07 - 01:05:08] para atrapalhar a gente,
[01:05:08 - 01:05:09] tanto homem quanto mulher,
[01:05:09 - 01:05:09] mas não homem nada.
[01:05:10 - 01:05:10] E aí eu vou falar
[01:05:10 - 01:05:11] para mim,
[01:05:11 - 01:05:12] nós que não temos
[01:05:12 - 01:05:13] uma lata abençoada,
[01:05:14 - 01:05:15] se chegar um aviãozão
[01:05:15 - 01:05:16] do seu lado
[01:05:16 - 01:05:16] te dando mole,
[01:05:16 - 01:05:16] corre,
[01:05:17 - 01:05:17] irmão,
[01:05:17 - 01:05:18] porque ele usa
[01:05:18 - 01:05:19] meio suíos.
[01:05:20 - 01:05:21] E é igual o Bruno falou,
[01:05:22 - 01:05:22] na hora que você começa,
[01:05:22 - 01:05:23] você tomou
[01:05:23 - 01:05:24] decisão de transição,
[01:05:24 - 01:05:25] você já está saindo
[01:05:25 - 01:05:26] da armadilha dele
[01:05:26 - 01:05:27] porque ele te aprisionou.
[01:05:27 - 01:05:29] A gente vê muitas pessoas
[01:05:29 - 01:05:29] na igreja
[01:05:29 - 01:05:30] falando de igreja,
[01:05:30 - 01:05:31] mas as pessoas
[01:05:31 - 01:05:32] parecem que
[01:05:32 - 01:05:33] não acreditam no diabo
[01:05:33 - 01:05:34] e então,
[01:05:34 - 01:05:35] como você não acredita,
[01:05:35 - 01:05:36] você deixa de tentar
[01:05:36 - 01:05:37] perceber como ele age
[01:05:37 - 01:05:39] e ele está agindo
[01:05:39 - 01:05:39] o tempo todo.
[01:05:39 - 01:05:40] Ele é igual
[01:05:40 - 01:05:41] a viagem,
[01:05:41 - 01:05:41] 7 e 24,
[01:05:41 - 01:05:42] ele para
[01:05:42 - 01:05:43] e tem um monte
[01:05:43 - 01:05:43] de agente dele
[01:05:43 - 01:05:44] que está aqui
[01:05:44 - 01:05:44] anilando.
[01:05:45 - 01:05:45] Então,
[01:05:45 - 01:05:47] a sua existência
[01:05:47 - 01:05:47] como professor,
[01:05:48 - 01:05:49] ele já conseguiu bloquear.
[01:05:49 - 01:05:50] E eu falo ele
[01:05:50 - 01:05:51] porque tudo é espiritual,
[01:05:51 - 01:05:52] não existe nada
[01:05:52 - 01:05:53] na vida da gente
[01:05:53 - 01:05:54] que é luz ou treva,
[01:05:54 - 01:05:55] fora disso aliás.
[01:05:55 - 01:05:56] Sempre é luz ou treva,
[01:05:56 - 01:05:57] é o paralelo dos dois.
[01:05:57 - 01:05:57] Aquilo que você está
[01:05:57 - 01:05:58] inclinado mais
[01:05:58 - 01:05:59] é o que entra na sua vida.
[01:06:00 - 01:06:01] E está aqui
[01:06:01 - 01:06:02] na sua profissão,
[01:06:03 - 01:06:03] você já tomou
[01:06:03 - 01:06:03] decisão de sair,
[01:06:04 - 01:06:04] vem, cara,
[01:06:04 - 01:06:05] não deixa a gente levantar
[01:06:05 - 01:06:06] porque se você levantar,
[01:06:06 - 01:06:07] você levanta mais gente.
[01:06:07 - 01:06:07] Então,
[01:06:07 - 01:06:08] diz aí,
[01:06:08 - 01:06:08] eu entendo um pouquinho,
[01:06:08 - 01:06:09] se eu contar,
[01:06:09 - 01:06:09] eu nunca vou contar,
[01:06:09 - 01:06:11] se eu já passei espiritualmente
[01:06:11 - 01:06:11] e vi,
[01:06:11 - 01:06:12] já vi, já ouvi,
[01:06:12 - 01:06:14] é muito louco a maneira
[01:06:14 - 01:06:14] desse trabalho
[01:06:14 - 01:06:15] e é nesse ponto aqui.
[01:06:15 - 01:06:16] Por isso,
[01:06:16 - 01:06:17] esses desafiozinhos
[01:06:17 - 01:06:18] é para quebrar.
[01:06:19 - 01:06:19] Luta espiritual,
[01:06:20 - 01:06:20] física, mental,
[01:06:20 - 01:06:21] está tudo junto.
[01:06:21 - 01:06:21] Então,
[01:06:21 - 01:06:22] vamos fazer para cima
[01:06:22 - 01:06:23] e parece que
[01:06:23 - 01:06:24] é bombeiro,
[01:06:24 - 01:06:24] mas não é não.
[01:06:25 - 01:06:25] E eu estou falando
[01:06:25 - 01:06:27] disso que desmerecer
[01:06:27 - 01:06:27] não tem nada a ver com isso,
[01:06:27 - 01:06:28] é por conta da transição.
[01:06:28 - 01:06:29] Eu sei que eu dou bloqueio
[01:06:29 - 01:06:30] o que vai ter aí.
[01:06:30 - 01:06:31] É a transição.
[01:06:31 - 01:06:32] Só que aí você já tem o desafio
[01:06:32 - 01:06:33] de fazer a apresentação
[01:06:33 - 01:06:34] em cima da sua
[01:06:34 - 01:06:35] expertise na matemática
[01:06:35 - 01:06:36] e eu posso te dar
[01:06:36 - 01:06:36] uns bisous ali
[01:06:36 - 01:06:37] muito loucos
[01:06:37 - 01:06:38] porque a minha cabeça viaja.
[01:06:38 - 01:06:39] Isso é igualzinho
[01:06:39 - 01:06:39] que você tem fantástico
[01:06:39 - 01:06:40] muito de golpe.
[01:06:41 - 01:06:41] Beleza?
[01:06:42 - 01:06:43] É isso.
[01:06:43 - 01:06:44] Já tem material.
[01:06:44 - 01:06:44] A porta está aberta,
[01:06:44 - 01:06:45] agora é atravessar.
[01:06:46 - 01:06:48] A minha língua está com Deus, hein?
[01:06:48 - 01:06:48] Eu também,
[01:06:48 - 01:06:49] vamos já,
[01:06:49 - 01:06:49] não,
[01:06:49 - 01:06:50] mas vamos encerrar já também.
[01:06:51 - 01:06:52] Já é quatro horas,
[01:06:52 - 01:06:53] tem coisa para fazer
[01:06:53 - 01:06:54] e aí é isso.
[01:06:55 - 01:06:55] Então,
[01:06:55 - 01:06:55] o desafio está dado,
[01:06:55 - 01:06:56] semana que vem a gente
[01:06:56 - 01:06:57] volta para a ideia,
[01:06:57 - 01:06:58] meio dia
[01:06:58 - 01:06:59] e é isso, mano.
[01:06:59 - 01:07:00] Agradeço aí
[01:07:00 - 01:07:01] o tempo de cada um,
[01:07:01 - 01:07:02] alguém ter um último recado?
[01:07:02 - 01:07:02] Alguma coisa?
[01:07:04 - 01:07:05] Então,
[01:07:05 - 01:07:05] é isso, galera.
[01:07:06 - 01:07:07] Um abraço aí para todo mundo.
[01:07:07 - 01:07:07] Deus abençoe.
[01:07:08 - 01:07:08] Um abraço.
[01:07:09 - 01:07:10] Permaneça um grande abraço.
[01:07:11 - 01:07:12] Um abraço.
[01:07:12 - 01:07:12] Tchau, tchau.
[01:07:13 - 01:07:13] Um abraço.
[01:07:13 - 01:07:14] Tchau.

---

## 📄 Transcrição Integral Contínua

Ah, deixa eu ver. Desculpa, desculpa.
Imagina, imagina. Ocasionalmente, se esse OpenCloud, se esse seu agente, ele tem contato com o exterior, alguém faz um prompt injection, ou ele pega, ele usa, ele executa algum arquivo malicioso sem você saber que estava lá, ele consegue, a pessoa invade sua máquina muito simplesmente, inclusive tem várias aplicações hoje em dia de hackers que estão rodando procurando agentes justamente para ter essa infiltração, fazer essa, ele consegue fazer um, ele faz uma escala de permissões,
ele faz uma série de coisas ali que podem prejudicar a sua máquina e pegar seus dados, tá?
Eu vou, assim, não é um múlio não, mas eu já fiz uma brincadeira de teste geralmente, já fiz umas injeções de agentes de dados, outro aí, se eu quiser ter feito a maldade, eu já fiz.
Exato.
E quando eu tenho isso aí que, para perder uma conta de banco aí e uns processos meio pesados de jogo de vocês, é dois pulos, tá?
Exato.
Não é coisa simples, não.
O cara pode usar tanto para pegar a sua chave de API, aconteceu com o moleque lá, eu ri pra caramba.
O cara pega a sua chave de API, bota lá numa aplicação, num servidor rodando 24 horas por dia, você só vai saber do lugar.
O cara, o moleque lá que eu vi, ele perdeu 70 mil dólares em, tipo, em dois dias, porque ele tinha, o cara conseguiu pegar a API key do agente dele, entendeu?
E aí, a API key que você usa lá do agente.
E ele botou em outro projeto e aí o cara não viu e ficou lá gastando.
Acho que ele foi viajar, o negócio assim, ficou num lugar que não tinha meio que acesso à internet, ele não viu lá a notificação do servidor dele falando que estava gastando e tomou um prejuízo aí de 70 mil dólares.
Enfim.
E aí, quando você...
Por que que eu falei disso?
Porque uma das formas de você mitigar o risco é você criar uma máquina virtual, ou um container, ou os dois.
Você cria uma máquina virtual e aí você cria um container dentro ali pra que o seu agente fique restrito àquele sistema e que, eventualmente, caso algo comprometa ele, seu risco seja mitigado no máximo.
Inclusive, na aula de Open Cloud, eu criei um... chama Circuit Breaker.
O que que acontece?
Eu criei regras naquilo que se o agente tentar fazer algo onde o meu Circuit Breaker entenda que ele foi comprometido, ele desliga todo o... ele reinicia o Docker.
E isso faz com que praticamente mate ele e reinicie ele, entendeu?
Então, tipo, por exemplo, se ele tentar sair do local que eu dei porque ele foi... está tentando fazer uma escala de permissões, ele está tentando acessar outro lugar que ele não deveria,
o Circuit Breaker apaga ele.
Derruba o... dá um kill nele ali na hora, entendeu?
Então, existem formas de você conseguir mitigar isso.
E aí, quando você tem esses servidores...
Uma das formas é você aluga, cria uma máquina virtual ou você aluga uma...
Esqueci os termos TES, exatamente, a PTS lá, enfim, baratinha.
Você aluga como se fosse um... reserva um trecho de um servidor de alguém na nuvem.
E aí a galera está fazendo isso, está pegando esses Mac Mini, expondo na rede e alugando trechos pra rodar a gente, entendeu?
Então, eu achei interessante essa lógica.
E aí eu, talvez um dia, pretenda fazer isso.
Cara, meu sonho é ter um... é ter, tipo, um escritório, assim, e eu entre e seja só servidor, assim, aquela sala gelada, sabe?
Sala gelada.
É a mesma.
É corredor de servidor, assim, entendeu?
E aí, tudo rodando IA.
Então, mais é mais, tipo, de hobby, né?
Não de ganhar dinheiro.
Mas é isso.
Então, lá no OpenCloud, no treinamento de OpenCloud, eu vou fazer toda essa...
Além de você...
Não é só subir um agente do OpenCloud lá, configurar o Agent, o Sol, uma série de coisas lá.
A ideia é criar ele de forma segura dentro de um sistema onde, caso eu obtenha complementimento, ele se desligue e você fique safe.
E aí você vai ser avisado, a gente vai integrar lá com o sistema de observabilidade pra garantir a segurança, entendeu?
Então, é só pra adiantar um pouquinho lá do treinamento de OpenCloud.
E aí, vai ser possível usar ele na agência, Bruno?
Pra, por exemplo, ele criar a campanha ali e realmente clicar, fazer o...
Cara, vamos lá.
É pra gente criar a campanha do MetaEdge com IA, a gente tem alguns caminhos.
Pelo caminho do MCP, não é possível.
Hoje.
Por quê?
O MCP lá do Facebook, ele bloqueia a origem de IPs não autorizados.
Então, o Facebook, ele criou uma lista de IPs que ele autoriza, origens, né, que ele autoriza.
E uma delas é a Antropic e o GPT.
Isso significa que, pra você conectar a sua IA ao MCP, você precisa, obrigatoriamente, usar a origem da Antropic.
Pra isso, qual que é a gambiarra que a gente faz ali, né, pra gente conseguir driblar isso?
Eu crio uma máquina virtual onde eu inicio uma sessão do cloud autorizada na minha própria conta
e o agente da sessão vai criar a campanha como se fosse eu acessando aquela conta através do cloud code, entendeu?
Então, o cloud code, ele vai ser executado através de scripts que vão ativar ele e ele vai executar de forma autônoma.
Mas isso é uma gambiarra.
Por isso que eu falo que o melhor programador do Brasil, o melhor programador do mundo é o brasileiro,
porque a gente é caraca em gambiarra, entendeu?
Não, a Antropic não pensou esse uso.
A ideia do MCP que eles criaram lá com a integração com a meta é você ali, você na tela digitando e o cloud fazendo.
Mas a gente dá um jeito de deixar isso mais automático e agêntico.
Agora, a outra forma é, ah, quero usar o Open Cloud.
O Open Cloud, na verdade, ele é um agente, o foco dele era atuar em canais de comunicação.
Então, Gmail, atuar em Instagram, Instagram não, desculpa.
Ah, Instagram também, mas principalmente WhatsApp, Telegram, Discord, né?
Atuar em canais de comunicação.
E um pouco semelhante ao que o Cloud Cowork faz.
Não sei se alguém já experimentou.
O Cloud Cowork você consegue também colocar esse nível de execuções.
Então, ele acessa seu e-mail, te dá um resumo, barará, não sei o quê.
Então, você consegue fazer isso.
Só que tem como você lançar o seu agente para o mundo.
Através do expor ele, fazer ele acessar site, etc.
E aí, ele consegue preencher formulário, o Cloud Cowork também.
Mas você consegue fazer ele executar ações, inclusive acessar o Facebook.
Porém, o Facebook, ele tem regras muito... ele tem... cada vez mais ele investe dinheiro em bloquear esse tipo de uso.
Então, o problema é, quando você vai desenvolver uma solução dessa, você tem que saber que você vai ter que ter você mesmo ou uma equipe que vai toda corrida de gato e rato.
Então, eles vão travar o negócio e você vai ter que criar uma forma de driblar isso.
E assim por diante.
Tem empresas que fazem isso.
Tem um site que chama Awesome API, e tem outros também.
Que basicamente, eles criam só API contrabandeada, entendeu?
E aí, os caras ganham dinheiro com isso.
Tipo, o cara cria uma API não oficial e aí ele te cobra dinheiro para você conseguir utilizar.
E aí, o trabalho dele é ficar toda vez atualizando.
Porque o cara, ele trava lá, você tem que dar um jeito aqui e assim por diante.
O caminho mais oficial para você utilizar isso é você se tornar um tech provider, igual eu sou.
Entendeu?
Então, eu posso gravar uma aula para isso, para vocês quiserem, como se tornar um tech provider.
E aí, você cria um app oficial, você tem um processo burocrático, você tem que criar o app.
E aí, você tem que criar a sua aplicação, enviar para eles, para eles aprovarem se realmente está no uso permitido, barará, não sei o quê.
E aí, uma vez que eles aprovem, você pode criar qualquer tipo de campanha, barará, não sei o quê, utilizando a gente.
E aí, eu tenho isso do Google, por exemplo, também.
Então, aquele negócio que eu mandei lá ontem, hoje, de madrugada, no grupo, foi uma gravação que eu mostrei o sistema de ponta a ponta dos agentes criando campanha no Google.
Entendeu?
Então, mas isso é mais trabalhoso, tá?
O MCP, ele é muito simples.
Então, esse agente do MCP, ele mesmo, esse agente do MCP é muito simples, é plug and play.
Você conecta e ele cria.
Entendeu?
Simples.
Ele, por quê?
O próprio tecnologia, desculpa se eu estou falando muito, tá, galera?
Mas já para entrar nesse meio do MCP, se alguém não entendeu exatamente como é que funciona, o MCP é um Model Contest Protocol, que é um sistema que a Antropic criou para conectar o cloud ao mundo.
Então, é um padrão.
Marca um padrão de arquitetura que a Antropic criou para que permita o cloud se conectar com qualquer empresa que queira fornecer API.
Quando você, eu, por exemplo, desenvolve essa aplicação dos agentes que vão criar campanha no Google, que criam campanha lá na meta e etc., eu sou responsável por manter a API sempre atualizada.
Então, se não me engano, o Facebook está na API 25, versão 25.
Quando lança a 26, às vezes eles descontinuam alguma coisa e aí pode travar a operação, muda alguma coisa, descontinua uma função, alguma coisa assim.
E aí você tem que ir lá e atualizar.
O MCP, ele veio para mudar o game porque quem fica responsável por fazer a atualização é a própria meta.
Então, se a meta quer que fornecer um MCP para a Antropic, ela é obrigada sempre a atualizar o MCP.
Mudou alguma coisa?
Eles mesmos têm que atualizar.
Então, você não fica, você tira a responsabilidade de atualização do seu sistema, fica só com o Facebook, entendeu?
Ele mesmo que é responsável por atualizar aquela API.
E aí, a questão é, você pede lá para o cloud, cria uma campanha.
O próprio cloud já recebe as funções do MCP existentes e a primeira delas vai ser listagem de tools, né?
List tools, list tools, e ele retorna a API, ele retorna as funções existentes.
E cada uma das funções já vem com um textinho ensinando ele a como que utiliza e ele mesmo faz ali a utilização.
Por isso que é tão top, tão mágico, entendeu?
Então, só que existe esse bloqueador de que tem que ser a origem do cloud.
Então, aí...
Mas compensa, cara.
Hoje em dia, utilizando o cloud code, por exemplo, cara, como que eu faço?
Atualizou recentemente a API para 25.
Eu falo assim, Cláudio, pesquise, documentação, Facebook, nanã, ele pesquisa.
Puxou, ele usa um agente de pesquisa, traz o resultado.
Verifique incompatibilidade com o sistema atual.
Ele verifica, tá, tem essa aqui, tem essa aqui, beleza.
Então, agora execute, troca, melhor, planeja a execução e ajuste de conforme a API.
Ele planeja, eu verifico se está tudo ok, beleza, implemente, pronto.
O que demoraria horas, eu faço em 15 minutos.
Entendeu?
Então, hoje é muito fácil também você manter esses temas
utilizando o quadro cloud code ou até o códex.
É a mesma coisa.
E, inclusive, você...
E aí, você já cria o sistema de ele documentar o que ele fez,
fica salvo lá no sistema.
E aí, você sabe, ó...
No dia 9...
O que?
O que?
Imagina, imagina.
Você...
E aí, ele já documenta e você sabe, ó...
No dia 9 do 5, teve uma atualização da API e eu fiz...
E eu acabei de fazer a atualização para funcionar 100%.
Cara, eu fiquei sabendo que a picanha, ela é hipervalorizada no Brasil,
principalmente São Paulo, né?
Tipo, meio que para o Sul, lá...
Os caras não ligam tanto, né?
Uma coisa assim.
O pessoal ali...
Mas para bife ancho, né?
É um...
Sei lá, mais um...
O pessoal do Sul manja de passar a carne boa ali.
Qualquer coisa na mão deles ali, é um do Sul.
Agora, aqui picanha barato.
No Brasil, que, infelizmente, o outro está caro lá.
Não, barato se você não converter.
Se converter, está caro.
Não, mas aí...
Olha, eu não estou...
Eu não estou lulista, não, tá?
Não estou defendendo, pelo amor de Deus.
Não, não...
Porque aqui é caro.
Porque aqui é caro.
Aqui é caro.
Mas aí, também, o Brasil está afogado.
É que eu gosto da picanha do Andros.
E o Andros, praticamente, é daqui, né?
Então, é baratinho.
É netor.
Não, ainda bem que você atrapalhou, velho.
Minha garganta começa a falhar.
Eu tive que tomar água.
Isso é louco.
Eu não gosto de falar tanto assim, seguido.
Eu tenho que conversar.
Você está mais gostoso falando as coisas.
Você está pesando falando.
Você tem que falar pesando, mas agora está com mais pesando.
Mas é porque você está aqui, pô.
É porque você está aqui.
Por isso que dá esse ímpeto.
Ainda mais que você está sem camisa, pô.
Você está sem camisa e dá esse ímpeto aí.
É uma animada para a gente falar.
Sim, sim.
Vamos marcar, ué.
Se tiver esse encontro aí da galera aí, se você está doido.
Chegar cada um com o projetão que conseguiu tirar com o conhecimento que vai rolar aqui.
Imagina.
Eu acho que dá.
Eu acho que dá.
Você mora aonde, ô João?
De fato, aí.
Eu estou não para ainda, porque não é caralhar isso por enquanto.
Porque eu estou...
Uma vez ele falou assim, não, eu estou indo aí para o sul.
O cara achou que era tipo do lado onde eu estava, tá ligado?
Professor, o que aconteceu que ele veio?
Eu fui para Florianópolis.
Só que a minha meta era passar em São Paulo e passar um tempo lá.
Só que, quando o senhor disse que eu não consegui nem entrar lá.
Eu já fui direto para Brasília.
Então, eu ia ficar um bate-volta meio doido.
Eu falei, não, deixa eu ir lá.
Próxima vez eu visito.
Mas eu vou morar em Blumenau, lá em Santa Catarina.
Aí fica mais próximo.
Se ele tiver reunião, essas coisas, a gente deve bater em voo aí.
Não, é.
Rapidão.
Aqui, o ruim é que entrar o ruim de São Paulo aqui, que é aeroporto...
Não, tem aeroporto, tem Guarulhos e tem...
Viracopos?
É.
Não é tão longe, não.
Aqui tudo é longe, na real.
Mas longe que eu diga é 40, uma hora.
É tão bom, eu acho.
Mas é normal, uma horinha, alguma coisa assim, a gente pode...
Eu vou...
Pô, em nome de Jesus aí, a gente...
Todo mundo vai ter projetos aí que vão realmente avançar, vão começar e a gente vai fazer um hiper-evento aí nosso.
Você tem visto para cá?
Cara, nunca tentei, fala real.
Sabia?
Eu estou...
Na verdade, eu estava pensando em tirar depois que eu tirar a minha cidadania portuguesa ou italiana.
Porque aí eu acho que fica mais fácil, né?
Fica...
Do que tirar pelo BR.
Não, você tirou os danos aí, você pode ir na UESTA, né?
Você vai dar três anos aí, tu volta.
É, então, eu...
Tem que ficar aqui quem está para uma possível academia Bracolha aqui, Bracaiola.
Cara, eu...
Fisicamente, você fala?
Não sei se...
Eu nunca pensei nisso.
Não, online, mas fisicamente, por exemplo, você vem presencialmente para dar aquele...
Ah, é.
Tudo é possível, mano.
Tudo é possível.
Cara, porque aqui a galera tem condição.
O cara quer ir atrás, o cara vê que ele precisa daquilo ali, ele quer evoluir, mas o cara não consegue ter acesso.
Aqui, esse nível de treinamento que a gente está tendo aqui, que a gente está falando e que a gente já conhece você, Bruno.
Cara, isso aqui vira um boom.
A gente tem aproximadamente aqui 25 milhões de brazucas, tudo voando, assim, voando no sentido de só trabalha ali, só trabalha ali.
E...
E eu faço, eu vou distribuir um boom no Instagram, dá sempre mil wheels diário, bate mil visualizações no wheels, os stories ali, beira 300, 280, todo dia.
Falando de coisa boa, igual para não boba, os novos sites que eu tenho aqui, eu mando no Instagram, eu mando o Instagram aí depois.
Eu ponto...
Eu ponto...
Arroba, eu ponto, mando a conferir.
Manda no...
Manda no grupo.
Manda no grupo, depois.
Vou mandar, trazendo um conhecimento do seu nível para cá, dá para criar uma escala do seu conhecimento para a galera, que é óbvio, preço em dólar, pode meter mais de 500 contínuos, a galera trabalha aqui, consegue pagar.
Não estou justificando, pelo amor de Deus, gente.
Quando eu falo assim, ah, está barato, é porque na minha concepção...
É porque eu conheço outros conteúdos que são absurdamente caros e que não chegam na ponta do pé.
Então, por isso que eu falo da questão de valor, entende?
Não estou...
Não estou pagando dinheiro de ninguém.
Eu estou numa situação...
É complicado aqui também.
Minha empresa não está voando como deveria, pelo momento.
Por isso, sempre...
Estou menos pagando dinheiro, pelo amor de Deus.
Mas dá, Bruno, para fazer uma parada aqui muito massa e, de verdade, a minha visão é de libertar a galera que está aqui mesmo.
De fazer todo mundo ser vai para a DS, mano.
Criar mesmo o seu anúncio.
Criar a sua própria página louca, top, de outro mundo.
Sair para ver um banheiro, sair dentro dela, cair dentro da casa do banheiro do cliente próprio.
E fazer todo esse rolê.
Eu sou publicitário.
Nárcio.
Eu vendo.
Só dou abrir a boca.
Sempre foi assim.
Se um dia eu pregar, eu converto ou vou dar o tiro no inimigo.
Então, trazendo essa lógica do seu ensinamento para cá, totalmente, desculpe a prepotência, a arrogância de...
Do nada, é possível parceria, mas, cara, se traz isso para cá, eu consigo injetar aí e fazer a galera brazuca cair nesse conhecimento aqui e fazer com que o brasileiro seja reconhecido.
Seja reconhecido como, pô, os caras não é só bom na mão de obra, não.
Na tecnologia também, os caras estão vindo voando.
Por exemplo, eu sou o único que tem essa porra aqui, velho.
Eu sou o único que tem essa porra aqui, velho.
Foi três anos, mais de 300 mil contas investidas para chegar nesse aqui.
E graças a Deus cheguei.
Quando chegou, mudou logo.
Já fomos lá, compramos.
E está com conta da guerra, está demorando em chegar.
Então, estou muito na ponta tecnológica, torrando para a construção civil, que é o que bomba esse país aqui.
E se a gente contar a galera latina, hispânica, que é tudo junto, a gente passa aí de fácil de 60 milhões de pessoas que não estão nem ligados para isso.
Está assim, aquela pessoa assim, preparada para a hora que a gente ouvir, na hora que a gente abrir a boca, eu vou ouvir e vou cair para dentro.
E eu vou usar a minha empresa para mostrar.
Por isso que eu ainda nunca postei nada nesse ponto.
Eu digo assim, ó, às vezes eu dou uma live, vou mostrar, vou fazendo e tal, mas nunca falo, ó, tem isso aqui para você cair para dentro.
Mas eu quero mostrar que está dando certo na minha empresa e pum, ó, está vindo o cliente de verdade.
Para de pagar para a agência que não converte, para a agência que não entende o mercado americano.
O cara vem, promete e não entende como o americano funciona, como ele pensa, como ele age na compra, como ele responde ao anúncio.
Então, é uma possível, quem sabe, se trouxer para cá, Bruno, a gente liberta a gente demais.
E é de verdade esse bagulho de libertar a gente, queima, arde, a galera precisa.
Tem muito pai morrendo sem ver o filho aqui, velho.
Isso me dói pra cacete.
E um negócio desse, dá para atentar a galera que quer voltar, que tem...
Tem gente que tem sonho pequeno, eu sou zanudo mesmo, eu sou inglês pra caralho.
Mas tem gente que quer, de boa, mano, eu quero minha casinha, meu carrinho, estou voltando.
Vem, uma corolinha, meu sininho, de volta.
Só que chega aqui os caras batem a galera da escravidão que tem de outros brasileiros, escravizando os outros, explorando os outros.
O cara não consegue, mano, o cara não consegue.
Eu tenho uma cidade aqui toda, que todos os grandes patrões, todos os grandes lá me odeiam, porque eu mato em tudo.
Eu descubro as mentiras e coloco tudo na internet.
E falo, para de trabalhar com esse cara, sempre comprei essa briga aqui.
Se liberta, você tem que trabalhar pra você, que não é lugar de você ser o funcionário.
Você já aprendeu a trabalhar, vai buscar seu cliente, vai buscar um contrário com o americano, vai numa loja brincando.
Então, sempre mostrei essas possibilidades, mas aí, mergulhando cada vez mais, eu descubro que até as empresas americanas não sabem vender reforma.
É muito fácil vender capsulado, qualquer medicamento, roupa.
Mas quando você fala de uma reforma em si, que é o que mais gira nesse lugar.
Gente, a reforma de um banheiro que eu faço em 3G é 25 mil dólares.
Esse lugar que é um absurdo.
Aí, só pra vocês entenderem, o americano vende lá pro outro americano por 25 mil dólares,
passa pra um desses brasileiros, já fala inglês, tem muito tempo, por 7 mil.
Olha o que o cara já deixou aqui, só porque não tenta aprender nada.
Aí, esse cara brasileiro que pegou por 7, passa pra um cara, um brasileiro que precisava fazer por 1.200.
O cara trabalhou a 1%, 10% do valor, ou menos, 5%.
Ou seja, pouco dinheiro.
O cara que executou a mão de obra e que todo o Belk ideia dele, um banheiro que foi vendido por 25 paus,
chega na mão dele por 1.500.
Eu quero falar, ó, vem aqui, vamos aprender prazer, criar anúncios, publicidade de verdade, real, convenção,
página, experiência, imensão, interação, anúncio de verdade.
Vamos sincronizar tudo isso aqui.
Aquele banheiro que o cara vende lá por 25, você vai vender por 15, 10 abaixo que você ganha mercado.
Se é, se é imigrante, já tá errado, só está aqui.
Então, você tem 10 contas abaixo, você vai vender por 15, só que um banheiro do cara vale por 7 meses.
Ô, Ronan, mas tu acha que o cara vai ter tempo de montar isso?
Vai vender por outro?
Não, o que eu acredito.
Cara, e essa dor aí do Ronan, ele é uma dor, na verdade, de vários setores.
Por exemplo, médico.
O médico odeia atender convênio.
Por que ele atende convênio?
Porque ele não consegue atrair clientes sozinho pra ter a clínica dele se manter.
Aqui mesmo, eu fiquei sabendo esses dias, tem um médico, porque ele é muito já um senhor.
E ele sempre teve muitos clientes, só que ele sempre atendia velho.
Eu até brinquei, falou que os clientes dele estão morrendo e o cara não renovou, entendeu?
Porque ele só atendia público velho.
E eu falei, pô, o cara não investe em marketing, ele tem muitos anos, mas a clientela começou a morrer,
o cara começou a perder cliente.
E aí, o lance é, esses médicos, eles acabam atendendo convênio porque eles precisam de volume de paciente
pra ganhar ali a consulta, etc.
E são segmentos que, tanto esse de construção civil, medicina, até acho que advogado também,
eles acabam se submetendo a certas coisas porque ele não sabe desenvolver o próprio marketing pessoal.
A própria publicidade, atrair cliente, ter um site.
O cara cria lá um site no Xpage e deixa lá e soa, entendeu?
Acha que milagrosamente, não bota nem pixel na página, e acha que milagrosamente vão começar a chamar ele.
Então, eu acredito sim, Ana, que inclusive pode ser um, até você foi falando,
sabe quando você vai vendo oportunidades assim?
De, pô, a gente pode desenvolver essa agência aí e a...
Hoje, deixa eu começar a me bagunçar aqui.
A desenvolver essa agência e a gente focar exatamente nisso, pô.
O cara só vem, dá um... Olha isso, olha isso.
O cara só vem, ele só preenche quem é ele, o produto que ele vende e o preço.
Aí o sistema todo vai criar a página com a identidade dele, foto dele, com tudo isso pronto,
com esse pixel instalado, trackeado e vai já subir campanha, baseado na identidade dele e já linkado.
E aí a pessoa paga, sei lá, uma assinatura, alguma coisa assim, para manter isso funcionando.
De mil dólares por mês.
Exato.
De milão por mês.
E aí a gente pode pensar, já vincula agente de atendimento para os canais, seja a Telegram, seja o WhatsApp, seja não sei o quê.
O cara, ele meio que só foca, a ideia dele é, paguei, paguei, passei minhas informações e pronto, agora vai vir cliente na minha mão.
Essa é a dor dele, ele quer que venha cliente na mão dele.
Então, seria isso o sistema.
Pô, eu acho, eu acho...
A Renata começou a fazer a pergunta, Renata, que é o seguinte, se você tem 100 mil dólares de pagado para imposto para os Estados Unidos,
se você pegar esses 100 mil dólares e se reformar a sua casa, você não paga mais nada para o governo.
Então, você reforma o panheiro do panheiro, você reforma o panheiro do panheiro, o ano que vem vai reformar de novo.
Porque ao invés dele pagar para o governo, vai melhorar a casa dele.
Então, reforma que é a coisa mais absurda, assim, é de monte, é escaragata.
E o brasileiro não consegue...
O Ronaldo, eu tenho um amigo que eu fiz em um lugar e tenho um amigo que saiu do Brasil e foi pra ir.
E os caras estão vendendo imóvel aí nos Estados Unidos, igual a água.
Eu não sei como é que...
Mas aqui é absurdo e hoje estamos em guerra.
E não para, e não para, e não para.
Quando isso aqui está sem os problemas mais graves, é uma absurda economia nesse lugar.
Não, acho que não existe no mundo possibilidade de pobre ficar rico igual aqui, analfabeto ficar rico igual aqui.
Tem muitos caras de interiores aqui, de cidades de mil, duas mil pessoas, que faz 3 mil dólares por dia, fazendo brinque.
Então, aí aquele cara que é mais espertinho bobo, ou até mais preguiçoso bobo, que quer empreender e não sabe como fazer,
porque o cara tem que estar focado na operação da reforma,
ele não tem tempo para estudar tudo isso que a gente estuda aqui.
E agora está ficando mais fácil, porque é muito mais difícil, é muito mais complicado.
E, de repente, nessa, eu libero lá ele, eu disponibilizo a minha tecnologia de imersão, alguns banheiros,
para interação para essa galera, para vender, para a gente criar um sistema forte.
E aí eu estou com uma ideia, Bruno, assim que der já, essa ideia já está na minha cabeça,
de alugar uma mansão, uma casa grande, não fala mansão não, nada de...
Mas uma casa grande, pô, 10 pessoas que não sabem, 10 pião, 10 pião, que não sabe nada de tecnologia,
mas ele é profissional, trazer esse cara há dois meses aqui dentro da casa,
estudando isso aqui, você vai fazer a sua empresa ripar.
E vamos mostrar, você chegou aqui, você fazia 5 mil dólares por mês,
saiu fazendo 50 por semana, ou 50 por mês.
Galera, vou me ausentar um minuto, só para rapidinho.
Ok. Entendeu, Renato? Porque aí, aqui funciona muito.
Se a gente consegue, é assim, tanto para Portugal, acho que é Portugal, onde não, e Canadá.
O que você está falando faz totalmente sentido.
Eu fiquei 6 meses em New Jersey, em 2024.
Você falou alguns pontos que realmente fazem sentido.
O brasileiro não apoia brasileiro, eles só matam os brasileiros.
Mas, infelizmente, eu passei com uma experiência muito ruim.
E, segundo, eu tenho amigos meus que trabalham aqui no Brasil
e atendem uma galera aí só vendendo o tráfego pago
e faturam por mês em real quase 100 mil reais.
E não entregam resultado.
E não entregam resultado.
E não entregam resultado.
Entendeu?
E a bolha deles, a bolha deles aqui é fechada e eles não abrem.
Então, lógico, se a gente traz esse ecossistema dentro do nosso business, a gente arrebenta.
Isso foi uma das coisas que fez o Thiago Finch baixar a guarda para mim.
Mas, infelizmente, esses caras entram para te regaçar, para te usar.
Então, o negócio ficou meio paralisado.
O cara ia tomar dinheiro.
O cara ia tomar dinheiro.
Ele ia fazer atletas juntos, ia fazer algumas paradas juntos.
Tava aí para falar, mas aí depois é tipo 80, 20, entendeu?
E não vai.
A gente preparar uma imersão do Bruno aí, cara, eu pato e aposto com vocês.
E você sabe o que eu estou te falando.
A gente vende que nem água porque os caras pagam e pagam por mês.
Porque tem dinheiro.
E é o seguinte, esse sistema que o Bruno pré-desenhou, de início eu venderia 5 mil dólares para instalar isso para ele entrar.
E mil dores a por mês.
Cara, não dá conta de atender.
Não dá conta de atender.
Não dá conta de atender.
Tem um cara, tem um cara de Massachusetts.
Cara, ele está ganhando dinheiro com vários brasileiros aí e não entrega a metade.
Ninguém entrega.
O Kansas, eu conheço um monte de gasto, perde 10, 15 mil dólares.
E como que esses caras funcionam?
Eles conseguem fazer um anúncio, captam esses leads.
Vamos supor que nós todos aqui contratamos essa empresa de tráfico quadro, que eles chamam mesmo de tráfico quadro.
É.
E aí o que é que eles pegam?
Eles pegam esses mesmos leads e mandam para todos nós.
Tipo assim, vocês que viram.
Quem for lá, quem vem conseguir vender, quem vende?
E aí ninguém consegue.
Tem resultado com esses caras que estão fazendo aqui.
Então assim, é um mar azul que ninguém consegue vender.
É um mar azul, exato.
E tem tempo, tem tempo.
Eu foquei os últimos três anos para idealizar.
Isso aqui já está pronto em alguns meses.
Já está 100% rodando.
Agora, essa questão de vender é o mais importante.
Que nem os americanos, mas os grandes também.
A gente está sempre indo em eventos das maiores empresas aqui.
E é absurdo o que eles fazem.
Porque aqui funciona muito boca a boca.
O americano indica muito.
Indica.
E se eles voam e você entrega, cara, eles te indicam com prazer.
Eu digo pra vocês assim, eu ganhei dinheiro quando eu estava aí, com indicação de americano
e judeu e de brasileiro.
Eu ainda tomei um golpe de 5 mil dólares.
Bem-vindo.
É.
Bem-vindo mesmo.
Aqui é doído.
Aqui é doído.
Eu sozinho, não estudo, vou na casa de ninguém, já tomei muita cepada aqui.
Realmente é uma raça muito sofrida, mas que, na sua grande maioria, é como um cachorro
ligado no canto do aparelho.
Ele está com dor, com fome.
Se você chegar perto dele, ele vai te morrer com defeito.
Mas, não, são pessoas boas, sabe?
Mas a defesa é caprichada.
Não conversa comigo, não abro.
Não vou te ajudar depois.
Então, assim, na grande maioria, são pessoas boas, muito chocadas por esses mais antigos
aqui.
Tem muita pessoa aqui também.
Então, mas falando de mercado em si, é absurdo.
Porque todo mundo tem dinheiro para comprar um produto.
Então, se o canal...
E tem várias maneiras de escalar isso aí, cara.
Tem vários pacotes.
Isso é só aqui.
Isso é só aqui, porque é altamente escalável.
Eu tenho ideia.
Meu filho com 11 anos, eu vou passar agora a minha...
Eu criei uma skill de página, de site, que está muito chúmido.
Os efeitos que eu consigo fazer, assim, ainda não.
Eu vi umas três aqui na gringa.
E vou para o meu filho oferecer.
De 11 anos, eu falei, ó, vai tocando isso aqui.
Porque o mundo que você vê, em 10 anos, já não vai existir mais.
E você tem que estar fazendo a parte dele.
E vendendo esses sites aí por mil dólares, dois mil...
Você tem ideia?
O meu site que eu estou construindo já revido desde três vezes.
Porque eu estou ficando tão bom nisso.
Enquanto eu faço um site dos sonhos, eu testo outra ferramenta e falo, ó, agora é assim.
E é site de 30 mil dólares, galera.
É site de 30 mil dólares.
Se eu for botar para mim, eu vou me ligar na palavra dele.
Eu, particularmente, é...
Eu estou muito propensa a querer sair do Brasil e voltar a ficar nos Estados Unidos e trabalhar, atender a comunidade.
Porque, cara, não dá.
Não dá.
A mulher ontem me fez uma proposta, que ela quer fazer um marketplace de IA.
Aí ela, não, tem um cara que faz o site por 500 reais.
Eu falei assim, então pode ficar com ele.
Só se elegeu?
Cara, não vai, não vai.
Eu não vou trabalhar por 500 reais para você mesmo.
Eu venho de pede aqui, quando eu pego para fazer, o custo mínimo é de 2,6 a 4 mil.
Se você quer me pagar 500 reais, então fica.
Ah, o agente me cobrou 50 reais cada agente.
Eu pensei que eu posso ficar com ele.
Posicionar um certo.
É isso aí.
Ela está certa e eu estou mais certa ainda.
Não, sem dúvida.
Não, ela está errada de chorar.
Gente, quem me quer pagar preço, aprende e faz.
Não, ela está certa em querer brigar pelo preço dela.
Mas daqui a pouco ela vai ter dor de cabeça.
Porque ela me mandou a documentação que o cara fez.
Ah, eu falei assim, não sou eu que vou te avaliar.
Primeiro, você não está pagando a minha consultoria.
Segundo, não vou trabalhar para você, então segue adiante, cara, não descobre esse preço.
Então pode seguir?
Porque o mercado vai ficar cada vez mais fácil.
Porque tem muita gente no Instagram falando besteira.
O cara vê um vídeo e replica.
Vem e replica, vem e replica.
Aí pelo visto a gente tem dois dinossauros aqui, que é o Renato e o João, que são caras que já criaram coisas aí.
Sabe o que está falando?
E tem tudo para a gente fazer aqui, que é absurdamente gigante.
É um mercado gigantesco, galera.
Não tem nem...
É um mercado gigantesco.
Não tem nem o que dizer.
E pensa no âmbito de transforma quando olha para a câmera e fala, você está sendo explorado?
Você tem que ver uma coisa aqui dentro e dá para a gente libertar a galera e ganhar, fazer dinheiro, que é justo.
Fiquei aqui no escuro, galera, porque a boneca foi...
Está mudo, Bruno.
Estou aqui no escuro porque eu uso uma Ring Light aqui, que ela pega fogo.
Começou a sair um cheiro aqui de meio, sei lá, meio de...
É, deixar um pouco desligada ali.
Aí eu liguei a Ring Light Mini aqui.
Mas é isso.
Voltei aí, galera.
E, cara, eu acho...
Não sei o que vocês estavam falando exatamente, mas...
Qual é a situação do que estava quando você saiu?
Só do mercado, do tipo, onde dá para atender e das possibilidades e até dos vários tipos de pacotes de preço que poderia ser feito aqui e vendido aqui.
Eu tenho certeza que é gigante.
É gigante.
Ah, e aí a Cris, nesse meio tempo, ela falou.
Ela teve uma experiência de...
Ficou seis meses aqui em Massachusetts.
Não sei se é Massachusetts, mas...
Ela conheceu um pouco de como funciona.
New Jersey não foi no Urquim, não, né?
Mas a Júcia é o cara que é brasileiro e não está entregando e vendendo balela.
E aí ela viu um pouco, nesses seis meses que ela passou, do que eu falei aqui, é o mercado do tsunami.
É gigante, é estondoso.
É estondoso.
Mas, estamos aqui para desenvolver essa parceria, esse negócio, para fazer acontecer aqui e, de repente, criar algo bem top aqui, bem fora da caixa.
Bem nível, vamos lá, guardando a TV de proporções.
Bem nível, Tiago Fisch, na questão de publicidade, mas na entrega de realmente um negócio que ele não entrega, não.
Ele é muito bom mesmo, não pode pagar para a TV.
Então, a gente vai criar realmente um negócio que pode solucionar o problema do cara, tá?
Sim, verdade.
Tanto ele pode pagar para a gente trazer para ele, ou ele pode pagar um valor mais para ele aprender e ter o próprio sistema.
E aí, se desenvolve maneiras de ser vendível isso.
Mas o fato é que, mais do que gigantesca, a galera precisa.
É bonito estar aqui hoje.
Toda semana você vê alguém...
Meu pai morreu, a gente tinha dez anos que eu moria.
Boa, e vira meio que propósito também, né?
Não é só um negócio, vira um...
É 100% propósito.
Isso é bom.
É justo ganhar dinheiro com isso, mas é 100% propósito.
Qualquer empresário pode ter sucesso, mas um negócio só fica gigante se tiver propósito.
Ele só tem um negócio que fala que você pode ser um empresário, etc., que ele fica rico,
mas o seu negócio só tem posteridade, ele só vive além de você se ele tiver propósito.
Então, eu acho que faz sentido.
Só para contextualizar vocês, hoje ainda eu vou só dar uma última revisão no projeto de cliente aqui,
que é aquele lá que eu estava, só para dar um último check-up, é um cliente bom.
E aí, depois eu vou focar na agência de tráfego, tá?
Eu vou...
Não sei se vocês chegaram a ver, mas eu coloquei lá parte 1 da agência de tráfego.
Deu uma hora e meia de aula, mas vai ter...
Eu vou subir a parte 2, que é colocando ela no servidor na nuvem, entendeu?
E aí eu vou ver se eu já finalizo isso hoje.
E aí já deixo...
Começo a desenhar essa solução aí que a gente comentou, né?
De o cara só manda poucas informações e o sistema cria tudo para ele.
Então...
Não é tão difícil não, cara.
Isso vai ser lindo.
Isso aí dá para fazer.
Pô, galera, só uma coisa.
Antes de vocês estarem vendendo o IA e a topo direito,
vocês têm que ficar atento na questão das regulamentações, tá?
A regulamentação vai ter a ISO, o novo IA, que eles vão estar ampliando a LGPD,
vai ser mais um braço.
E dependendo do tamanho da empresa, isso daí é muito importante você estar ciente, tá?
Sei que isso aqui não é uma coisa que eu deveria estar falando agora,
que vocês estão começando, entre aspas, num meio básico,
mas num topo avançado, você tem que ter visão de tudo isso, tá bom?
É, mas o meu call...
Não, é, porque tem gente falando aqui que vai me idear para a empresa,
vai depender do nível técnico.
Ah, não, é.
Não, é assim, é assim, você...
Pô, se você vai desenvolver o seu MVP, o seu produto,
você não se preocupa com isso agora.
Lê, faz, vende, começou a fazer barulho, vai vir gente perguntando,
ah, LGPD, aonde os lados são armazenados, barará.
Aí você se adapta.
O caminho, geralmente, de uma empresa MVP é...
Cara, geralmente, toda startup é...
Mano, dane-se qualquer legislação, vamos fazer crescer.
Depois que começou a ganhar atração, aí você, beleza, você dá uma analisada.
Ah, entendeu?
Nossa, estamos empenhados em regularizar, não sei o quê, barará.
Enfim, o lance é a ganha, você faz o negócio funcionar, você tem que ter a solução primeiro.
Depois você se adequa ao que tiver que adequar.
Porém, se você é um...
Por exemplo, o Alan, digamos que ele decida ser um consultor ou decida desenvolver soluções personalizadas para determinadas empresas.
Aí é interessante ele saber, LGPD, dependendo do país, que ele tem as regras da questão,
porque a empresa lá, elas são muito preocupadas com isso.
Então, aí sim.
Mas é aquele lance, depende da estratégia que você vai seguir.
Entendeu?
Então, lá na pós tem o módulo só de LGPD, mas, pô, é meio...
Assim, se eu pudesse te resumir, LGPD é...
Você pode pegar qualquer dado do cliente desde que você informe ele.
Para qual dado você está pegando e para que você vai utilizar.
É isso, LGPD.
Entendeu?
Basicamente...
E...
Deixa eu só finalizar uma coisa que às vezes meu cérebro é muito louco e ele pega pontos ou cria pontos.
Talvez da experiência da vida, não sei.
Mas só uma...
A minha esposa, ela fica louca comigo.
Porque estou muito tempo nesse jogo tentando, tentando não, criando algo grande, que é a questão do órgão.
Então, já sentei pessoalmente com o Pablo Massal para fazer parcerias aqui.
Ele entrou na política e mandou.
Tiago Finch, foram várias reuniões de quatro, cinco horas.
Sempre tentando, e estou eu aqui de novo tentando, e ela sempre me diz a mesma coisa.
Você fala pra caralho.
Você conta seus negócios tudo.
Alguém ali vai ver e vai copiar.
E eu sempre digo, que copia.
O negócio é libertar a galera aqui.
Não adianta nada eu ter visão, segurar pra mim, e vai merda.
Eu que vou ganhar dinheiro.
Galera, por favor, criem isso.
Sobem aqui.
Tem 30 milhão de pessoas esperando por nós aqui.
Entende?
Vamos meter marcha.
Se eu não conseguir, se alguém conseguir, vamos agora meter marcha.
Sim, que eu não vou desculpar.
É o Renato.
Lembra, não tem colhão pra copiar o que eu estou falando.
Lembra, não tem colhão pra copiar.
Não, tomara que tenha.
Se trata de pessoas, se alguém conseguir chegar aqui e vender pra dez, esses dez, conseguir
copiar, replicar.
O que você vê?
O que acontece muito aqui é isso.
O mal do brasileiro, não foi mais bom no contexto.
O cara descobre o negócio, ele fica quietinho, cara.
É só meu e não vai.
Enquanto do lado dele, eu já vi muito aqui, tá?
O cara tem dez banheiros pra fazer.
Aí chega o décimo primeiro.
Ele não tem como fazer nem os dez.
Ele não pode pegar aquele décimo primeiro.
Aí o amigo dele não tem nenhum.
E é tão bom profissional quanto ele não passa.
E aí você fala, o que você não passou com o cara que está precisando?
Cada um faz o seu.
E isso dá vontade de pegar esses caras pela garganta, fazer igual o dos homens do Marreus.
Parazinha do Marreus.
Mas, Dona, sabe qual é a preocupação da tua esposa?
Sabe qual é a preocupação da tua esposa, por todo o respeito?
É tu cuidar da tua esposa.
Eu sei que todo mundo...
Tu quer ajudar, rapidamente.
Tu quer ajudar geral.
Eu não tenho dúvida.
Só que, às vezes, tu tem que se ajudar a fazer a tua parada
e, depois, você tá indo aos outros.
Porque eu tô falando...
Mas dá pra fazer paralelo.
Ela tá certo.
Entendo o pensamento dela, ela tá corretíssima.
Mas o meu limpo de libertar a galera é maior do que a própria estratégia.
Ela é comercial pra caralho.
Ela faz parte de um bagulho chamado Big Dogs,
que eu quero depois desenvolver um bagulho,
que é o maior grupo de elite dos Estados Unidos de venda de alto padrão de casa aqui.
E ela faz parte.
Mano, eu falei pra ela, deixa eu desenvolver aqui uma coisa da NET,
e depois nós vamos voltar pra isso aí pra desenvolver uma solução.
Ela é um gênio, não cano.
Ela é um mini Einstein.
Ela é foda.
Ela tá falando por...
Ela tá falando por bem dela, né?
Eu acho que ela não vai dar.
Sim, eu entendo perfeitamente.
Mas eu tenho isso há muito tempo de que não,
deixa eu falar aqui.
Deixa que alguém...
Vai que alguém pegue.
Porque eu tenho as minhas limitações,
os meus problemas e o meu foco principal.
Eu parei minha vida por três anos por conta desse óculos.
Literalmente.
Comprei briga com a cidade, porque eu falava que eu ia mudar esse mercado.
Vai mudar que tá pronto.
Se tu falou, tu vai.
Tu vai.
Então, por isso, eu lanço alguém.
Se alguém vai lá e pega, vamos jogar aqui e vamos libertar.
Quando você chegar lá...
Eu tenho uma vontade, cara, de ganhar tanto dinheiro.
Eu sou trabalhado, assim, na questão de...
Eu sou aquele crente certinho e tal,
que vai no túmulo, de que não bebe, não pode fumar.
Eu tenho meus princípios, sou honesto,
obedeço aos mandamentos de Deus, mas gosto.
Tipo, dá o meu cigarrinho, meu café e minha cervejinha de vez em quando.
Mas bem de vez em quando mesmo.
Hoje é dia que eu vou tomar água.
Mas eu quero fazer, cara.
Eu tenho vontade de pegar uma grana,
criar um sistema de ajudar aqueles caras
que ficam pregando na praça pública,
que os outros querem bater.
Você entendeu?
Pra motivar esses caras.
Porque palavras ao vento, irmão.
Muitos vão te bater, mas aquela palavra vai entrar em alguém.
E é tipo esse negócio,
esse modelo de negócio,
pra entrar no ouvido de alguém maior, mais capaz,
mais pronto, mais preparado que eu no momento.
Só que eu sei da minha capacidade de venda.
Disso aí eu sei que tem poucos.
Entende?
Mas aquele cara vai lá, lançou,
se ele vendeu pra 10,
na hora que eu estiver pronto,
eu vou vender pra mil.
A minha capacidade de venda.
E conhecer o meu público aqui,
as pessoas que estão aqui é gigantesca.
Mas que só temos isso aos ventos,
e que alguém pegue,
copine, replique, vende,
vamos apertar a galera.
E pra Caiole, USA,
irmão de Jesus.
Amém, mano.
Amém.
Você me abriu uma porta
que eu nunca tinha pensado.
Uma janela aí que talvez seja interessante.
Vocês estavam vendo a minha mulher
usando o secador de cabelo,
eu não vou falar.
Enfim.
E aí, mas,
com certeza, pô,
vai no nome de Jesus, mano.
Se for da vontade do rei,
eu vou embora.
assim, eu creio que eu ia embora.
E...
Pode falar.
Não, não.
Desculpa, não é?
Não, imagina.
Eu estava ouvindo vocês falando,
uma coisa que eu acho interessante,
cara, a ideia,
a pessoa pode tentar copiar,
mas...
A pessoa pode tentar copiar,
mas a execução de como é feito
é o que faz diferença.
Entendeu?
Teve um outro que, por exemplo,
na época,
o cara falou assim,
ah, tal pessoa diz que teve
a mesma ideia do Google
antes do Google lançar.
Mano, ideia.
Um monte de gente tem.
A questão é,
a execução daquilo,
como você faz
é que é a diferença.
Entendeu?
Então...
Exatamente.
Então,
é...
E eu acredito nisso.
Cara, pode copiar,
eu anuncio um monte de coisa.
Por exemplo,
você acha que não tem ninguém
tentando fazer agência de tráfego
100% fazer por dia?
Tá ligado?
Mas a questão,
ah, mano,
eu tenho certeza que eles não têm
a minha capacidade de não desistir,
velho.
Eu tenho certeza.
Porque,
velho,
eu já derrubei o projeto do Facebook
e eu estou pensando em derrubar ele de novo
e fazer o que eu pensei
e outra forma talvez melhor de fazer.
Entendeu?
Então, tipo,
eu tenho certeza que os caras
travam na primeira, sabe?
Ou na segunda, na terceira,
eu aprendo formas melhores de fazer
e de fazer funcionar.
Então,
não se preocupa com quem vai copiar a minha ideia.
O cara pode tentar,
mas ele não...
Não tem o que é preciso.
Eu também não tenho o pujão.
Não tenho o pujão.
Vou tentar,
mas...
Poder e potentar.
Né?
Mas, enfim.
Por isso que eu acredito no poder
dessa comunidade aqui, cara.
Exato.
Até hoje que eu só copiado,
mas ela vai evoluir pra caramba.
Exato.
Os caras...
Cara, tinha aluno lá do Bruno na época,
o cara todo dia vinha falando
que ia mudar o outro,
ele tava igual o cérebro do Pink.
Todo dia ele vinha com um negócio louco
e três meses depois, cadê?
Os caras desistem, mano.
Exato.
Não vê mais.
E assim, não.
E o Bruno sempre indo,
sempre olhando de longe,
sempre olhando de verdade,
Bruno.
Não é porque estou na sua presença.
Eu sempre tive...
Se tem um cara
que pode me ajudar a fazer,
eu conseguir criar
na questão do Nexus Studio
e da agência autônoma,
eu já tenho tempo conversando,
desde o Open Cloud,
já tem galera falando que era possível,
eu falo,
é o Bruno.
E aí, graças a Deus,
eu estava pensando em ver a sua live
lá do Zé da Startup
e eu falei,
porra, por que o Instagram
parou de me dar gratuito,
de entregar?
Estava seguindo aqui de boa
e voltamos e estamos aqui.
Por que não desistimos, cara?
Esse lance do meu óculos,
hoje a internet,
a IA,
ela está ajudando muita gente
a fazer imagem e tal,
mas não se compara.
Isso aqui é imersão,
é o jogo VR de recorrer
em 8K.
Eu comprei esse aqui,
na época,
8 mil dólares,
o computador mais potente do mundo.
Hoje já tem a versão 5090
e vai chegar agora,
no fim do ano,
690,
eu vou esperar trocar
para 690.
Mas os únicos rádios capazes
de rodar esse sistema
era esse aqui,
esse computador
e o HTC Valve Pro 2.
Até o ano passado
eram os de ponto.
Hoje já tem o Pimax Dream Air,
que é muito mais potente,
8.4,
ou seja,
quando eu comecei,
isso é louco,
isso não existe,
não vai dar certo.
E foi numa madrugada,
as coisas, mano,
e se eu fizesse isso,
um banheiro trocar
de porcelanato
e foquei, mano.
Foi três anos assim,
de paulada,
ninguém acreditando,
mas quando viu soltando,
o pau quebrou.
Entende?
Então eu também...
O Rona,
o Rona facilitou, né?
Então,
o da hora é tipo assim,
cara,
eu sempre penso assim,
facilitou para todo mundo,
cara.
Está bom demais,
aquele cara ali vai conseguir
vender um trabalho
que ele não conseguia
porque a tecnologia
não manjava.
Só que ainda o meu,
que é imersão,
VR,
8K,
teleoled,
o meu é para o cliente
high-end mesmo,
para aquele cara lá.
Tanto é que eu vou participar
do evento de navio agora,
mês que vem,
para a reforma de navio,
de alto padrão,
e axis, né?
E é para aquele cara lá
enjoado mesmo,
cara,
que eu vou pedir 50 mil
no banheiro dele,
ele vai dar 51,
vai pedir 49.
E não desisti,
não,
há três anos atrás,
você não via nada,
eu via um negocinho
de meta quest
que você colocava
a cozinha,
você no máximo andava,
que já era da hora,
eu nunca vou me mostrar isso.
Nunca.
O próprio,
a própria meta, né?
Eu acho que eles desistiram cedo,
velho,
do projeto deles,
né?
E o Marcos Zuckerberg,
eu amo aquele chila da puta,
só por isso.
Eles investiram tanto,
tanto e desistiram,
que a tecnologia que eles desenvolveram,
as outras empresas pegaram
e estão aproveitando.
Está saindo um óculos mais foda,
tanto que ela vai voltar agora.
A meta está voltando.
Mas, mano,
o que eu fiquei indignado aqui,
a meta,
ela começou com isso,
igual falamos aqui,
a ideia top.
Pô,
tem até aquele filme,
o jogador número 1,
né?
The Player One lá.
Pô,
aquilo lá,
eu acho que vai acabar sendo isso,
entendeu?
De você colocar um VR,
colocar alguma coisa assim,
e você entrar num universo,
sabe?
Num universo top ali,
digital,
eu acho que isso vai chegar
em algum momento.
Aí,
quem poderia fazer isso,
a meta tinha toda a capacidade,
a ideia já tinha lá,
tal,
não sei o quê.
Os caras criaram um negócio
com o gráfico pior que o Rabotel,
velho.
Você entendeu?
E aí,
cara,
eu fiquei indignado,
eu falei,
mano,
não é possível.
eu aqui,
casa,
criei lá um mundo 3D melhor que o deles,
velho.
Sabe?
E tipo,
e a galera entra,
pode tal,
não sei o quê.
Cara,
eu achei que eles desistiram cedo.
Eu acho,
obviamente,
que foi uma decisão comercial,
né?
Eles estão pensando em investidor,
né?
A curto prazo,
principalmente.
Esse era o de ponto até o ano passado.
Eu comecei a tomar pau
pra fazer a conversão da imagem em si,
do ambiente,
chegar no opos de qualidade.
E aí,
em fóruns,
eu conheci um malucozinho gênio,
cara,
puta,
era gênio,
gênio,
gênio.
E ele conversando,
o cara,
não,
acho que dá,
infelizmente eu não tenho isso.
Era 30 mil no Brasil,
comprei,
mandei pra ele.
Falei,
mano,
me ajuda a desenvolver aqui.
Comprei e mandei pro cara.
Me ajudou a desenvolver,
aprendeu,
sumiu com o opos,
vai dar a puta.
Mas eu,
eu não tenho medo de errar.
Aprendizado,
velho.
Brasileiro é filha da puta
até aqui no Brasil.
Cara,
quem nunca,
quem nunca já se ferrou
com sociedade,
velho?
Pô,
eu ainda me dei,
cento e poucos mil reais
quase,
tá?
De dor de cabeça.
Enfim,
é a vida de que serve,
cada um
já aprende.
Ah,
mas eu não quero chegar
nos milhões,
eu já por mim,
eu nem...
O meu não vai acontecer de novo,
o meu não vai não,
o meu eu já aprendi,
o meu eu já aprendi,
o meu não vai acontecer de novo não.
Mano,
uma coisa que eu sou bom
é de não repetir o mesmo erro,
velho.
Eu errei,
errei,
errei rude,
como diz aquele,
errei rude.
Não,
é,
sempre,
sempre errar melhor,
tem que errar melhor.
Mas no erro que eu já,
mas no erro,
no erro que eu já cometi,
eu não erro mais,
mano.
No erro que eu já cometi,
eu não erro mais.
e esse aí,
velho,
você é louco,
foi um aprendizado difícil,
a merda é a consequência,
não é o ato em si,
é a consequência que vem ao redor,
né,
do,
da,
do que aconteceu.
Mas,
eu não erro mais,
nesse,
nesse erro aí.
Tem um pouco de filtro,
né, professor?
A gente imprita filtro por isso,
filtro a pessoa que acha melhor
no final das contas.
Uma coisa que eu achei que era,
uma coisa que,
a prática,
por exemplo,
todo mundo sabe,
ah, faz tudo com contrato,
não sei o que,
não sei o que lá.
E aí,
só que chega na hora do vamos ver,
porra,
irrita,
é,
mas pronto.
É,
o,
uma,
sempre um contrato,
e aí,
pô,
chegou na minha vez,
eu falei,
não,
eu vou confiar,
não precisa de contrato não,
não precisa de,
não precisa não,
vamos aí,
eu confio,
sabe?
Aí,
me ferrei,
velho,
me ferrei.
Perdi um,
não só o dinheiro,
mas um ano de desenvolvimento.
Hã?
Quando,
Bruno,
Bruno,
até pro contrato tu perdi dinheiro.
Então,
aí o,
se a pessoa for ruim,
você está fodido de qualquer jeito.
Sim,
mas tem,
tem ressalvas,
né,
você pode fazer,
e outra,
a escolha da pessoa também,
aprendi nisso,
aprendi nisso.
Sim, sim.
Tem um,
tem aquele Cariani lá,
sabe?
Ele é um,
ele sempre foi,
a galera conhece,
a maioria conhece ele por causa de,
né?
Renato segue ele,
pô,
Renato faz os treinos do que,
mano.
O top,
mano.
Ou ele conhece ele pelo lado,
a galera conhece ele pelo lado fitness,
mas ele é um empresário pica,
velho,
ele,
do lado,
não sei,
pode falar.
Eu conheço o cara que faz o cop dele,
eu conheço o cara que faz o cop dele,
tem intimidade com o cara.
Sim,
ele é...
Sim,
pô,
o cara comprou,
ele comprou a empresa que ele trabalhou,
sabe?
Então,
o cara tem visão.
E aí,
e uma coisa que ele falou,
que eu absorvi,
tá ligado?
E casou certinho com o momento que eu estava passando,
foi essa questão aí do programa que teve e tal,
foi de,
cara,
a escolha do sócio,
é tão relevante quanto um contrato bem feito.
E aí,
ele falou assim,
o que ele falou assim,
que eu gravei,
é,
cara,
eu não fecho,
eu não faço contrato com quem vai,
assim,
eu discordo um pouco nesse sentido,
mas eu adaptei para o meu cenário.
Ele falou assim,
eu não faço negócio com quem vai precisar do dinheiro
que o negócio vai gerar.
No sentido assim,
a gente,
se eu só crio o negócio com quem vai,
com quem pode deixar o negócio um,
dois anos sem tirar dinheiro.
Entendeu?
No sentido assim...
Bruno,
Bruno,
você é bem sincero,
eu não acredito nessa falácia dele.
Não,
eu acho que faz sentido,
não sei,
no nível que ele está,
porque eu já descobri um pouco quanto que ele recebe.
Mano,
só de patrocínio o cara tira meio milhão por mês,
limpo,
sabe?
O cara não precisa mais de dinheiro para hoje em dia.
E aí,
eu acredito nisso,
nesse ponto,
porque não só ele,
mas eu sei que tem outros investidores
que quando vão criar negócio,
os caras não tocam no dinheiro da empresa,
o dinheiro tem que ser reinvestido sempre.
Entendeu?
Mas aí é aquilo,
não é o cenário de startup,
certo?
Ele não quer abrir startup,
ele quer abrir um local lá,
rede de academia,
não sei o quê,
que precisa de capital de giro e tarará.
O meu cenário não é esse,
o meu cenário é...
Eu gosto de startup,
eu gosto...
Nem o meu.
É,
entendeu?
Então eu gosto disso,
eu gosto de...
Fazer e receber.
Exatamente,
talvez chegue um momento que a gente mude essa ideia,
a gente fala assim,
não,
agora a gente realmente só quer criar negócio
onde a gente vai...
O dinheiro tem que ser sempre ali só para o negócio,
para maturar,
para fazer uma estratégia de saída daqui a um,
dois anos.
É um jeito,
entendeu?
O cara cria um negócio lá,
ele faz um exit strategy lá
e vende depois de dois,
três anos que o negócio matrou.
Então eu acho que são formas ali de pensar.
Mas o que eu...
Como eu falei,
eu não concordo com ele.
Eu gosto de startup no sentido de que,
pô,
o sócio tem que viver daquilo,
porque se der merda,
o dele está na reta.
Certo?
Então eu penso isso.
Eu penso isso.
E aí a questão de só que você conhecer bem quem é a pessoa.
O cara chega no patamar,
o cara chega no patamar,
que é um cliente,
eu já vi cara com 90 milhões de dólares se achar que está duro.
Eu falei,
meu irmão,
se eu estou com 90 milhões de dólares,
eu estou dando porrada na cara de todo mundo,
falando que eu estou bilionário.
Cara, eu tenho um...
Eu tenho um cliente,
eu tenho um cliente,
que ele é nesse nível.
Ele já é,
já é,
entendeu?
O cara vive como se não fosse,
eu fico indignado com isso.
O cara,
é tipo,
ele parece que ele está...
Eu acho que talvez não enquadre tanto em sabedoria.
Eu acho que...
Eu acho que assim,
você tem que saber crescer,
mas é igual o Hermundo ali,
tá ligado?
O Hermundo ali,
eu conheço um pouquinho da história dele,
o cara,
ele quer crescer,
mas ele fala,
não,
até aqui eu vou,
daqui é minha família,
eu quero ter meu tempo com a minha família,
não sei o quê,
sabe?
Agora,
essa pessoa que eu estou falando,
às vezes,
o cara parece que ele está...
Está para quebrar,
entendeu?
E, enfim...
Ah, não, não,
é igual.
Mas, cara,
eu vou te falar,
quanto mais você tem,
na hora que você tem,
todo mundo te ajuda,
todo mundo estende a mão,
todo mundo fala,
como você realmente quebra,
que eu já quebrei mais de uma vez.
Poucas pessoas são as que te ajudam
e que te ajudam
com as que você nunca ajudou,
nunca na vida.
Cara,
eu já quebrei,
assim,
duas vezes,
assim,
de nível do tipo,
de, cara,
só tenho dois mil reais no bolso,
não tenho onde morar,
dois mil reais no bolso,
não tinha trabalho,
eu não tinha trabalho,
não sabia o que ia fazer
no mês seguinte,
e, mano,
eu tive que me virar,
tá ligado?
E isso,
e foi uma merda na época,
e seria uma merda
em qualquer época.
Então,
dois mil reais no bolso,
não tinha trabalho,
não tinha onde morar exatamente,
fui expulso do lugar que eu estava,
foi, mano,
foi um cenário.
E aí,
só que graças a Deus,
dali,
Deus me guiou,
nunca deixou faltar nada.
Então,
e o meu pai também,
meu pai já é falecido,
mas meu pai,
ele já tomou uma bomba
de dois sócios,
cara,
que ele tomou prejuízo
de, na época,
na época,
uns 10 anos atrás,
de um milhão de reais,
na época.
Mano,
é muita grana.
Hoje em dia,
se fosse equivalente àquela época,
eu sei lá quanto daria.
E os caras,
literalmente,
cara,
eu sei que ele terminou de pagar
o prejuízo dele,
acho que uns dois anos atrás.
Entendeu?
Ele terminou de pagar,
fez acordos,
caramba.
Meu pai,
ele foi,
meu pai na época,
ele chegou a ser a primeira empresa
a fornecer lanche para o Rock in Rio.
Tá ligado?
Tá ligado?
E foi essa empresa
que ele tomou o calote lá,
tomou a bomba.
E aí,
Você sabe mesmo?
Sei,
ele tá maluco aqui.
No Rio,
os caras são reis dessa merda.
Eles tem que olhar
porque eles venderam barro
do Rock in Rio.
Chegou a Brasil ou não?
Cara, não, mano.
Eles bebem muito até hoje.
Gente,
já que nós estamos falando
de falência e isso,
eu quero compartilhar algo
com vocês
que é assim,
eu acabei de sair
de uma falência
total.
Eu perdi tudo.
Carro,
casamento,
família,
tudo
por conta de um ex-sócio
que me roubou
e eu vou dizer para vocês,
foi a partir de novembro,
dezembro do ano passado
que a minha vida começou
a dar novamente uma guinada.
Então,
eu falo,
a inteligência artificial
ela tem mudado a minha vida.
Então,
mais do que um propósito,
é vontade de poder
ajudar outras pessoas
a vencerem também.
Não é só para mim,
mas é de saber que
nós somos capazes
de transformar a vida
de outras pessoas.
E, Alan,
quando você começou a falar,
eu quero te dizer
que você tem um coração
totalmente ensinável.
E cada um de nós aqui,
eu vou falar por cada um
porque eu estou percebendo
a essência
de cada um aqui.
A gente está disposto
também a fazer você crescer.
E você pode contar comigo,
pode contar com o Renato,
com o Ronan,
com cada um de nós.
E principalmente
com o nosso mentor,
que é o Bruno.
Então,
boi.
essa história de faculdade,
cara,
eu já tirei isso
da minha mentalidade
já tem mais de sete anos
da minha vida.
E hoje,
cada vez mais,
eu tenho essa certeza
que é estudar,
avançar,
estudar.
E se você quer realmente
ser empreendedor,
não vai ser a faculdade
que vai te transformar
no empreendedor.
O empreendedorismo
está aqui fora,
é no dia a dia.
Entendeu?
Então,
compartilhando com vocês
uma história
que é muito dolorida
da minha vida,
porque mais do que perder dinheiro,
o que mais me dói
foi ter perdido
o meu casamento,
a minha família.
E eu ter dividido
um espaço
com várias outras pessoas.
E hoje,
eu posso dizer para vocês assim,
no dia 17 de janeiro de 2026,
eu tive a oportunidade
de ter de volta
o meu espaço próprio.
Hoje,
eu moro aqui
dentro de um apartamento
onde não tem televisão,
ainda,
por enquanto,
mas tudo está sendo construído
aos poucos
e Deus está restaurando
a minha vida.
Então, Bruno,
mais uma vez,
eu tenho que te agradecer
porque você
soube ser sem filha
sem saber
da minha verdadeira história,
sem conhecer a minha história
e você me deu a oportunidade
de estar aqui dentro.
Então,
dê honra que a gente dá honra.
Imagina,
que é isso,
Fih?
Imagina.
Nem gosto,
enfim,
não gosto de...
Fico sem jeito
com essas coisas,
mas não...
Se eu for falar
do Bruno aqui,
eu nem quero falar.
Eu sei que eu tenho
alguma coisa,
com ele.
O que a gente tem
é segredo.
Mas o que a gente
tem com o Bruno
e o que a gente
está com o Bruno
é uma conexão verdadeira.
É,
mas o Bruno é diferenciado,
é uma pessoa diferenciada
de Deus,
porque ele já foi
a resposta de orações,
já foi a resposta de oração
para o mundo é verde.
Só que eu não gosto
de falar
o que a gente fala.
eu vou repetir,
cara,
eu que trabalho
com lançamento,
trabalho...
Eu nunca vi
alguém como você,
Bruno.
Imagina que isso.
Não preciso puxar teu saco,
ninguém aqui...
Ele parece que não
puxar teu saco.
Você é um cara
verdadeiro.
Você é um cara
que realmente
você pega na mão
de cada um de nós.
Então, assim,
parabéns
e eu só tente dizer,
você vai muito longe.
E se defender de mim,
do Ronaldo,
do Renato,
de cada um aqui,
você vai mais longe ainda.
Amém,
que isso.
Fico até meio emocionado,
mas nem...
Não choro,
a fim de ninguém
vai chorar aqui nem feio.
Estou de boa.
Mas, enfim.
Ó, agora aqui,
tirando o João
e o Renato,
parece que são dois caras
que estão bem evoluídos,
Alan,
o Cris,
não sei quem mais está aí ainda,
que é o Chaco...
Renato,
o Wesley.
Vamos criar um...
Não,
vamos criar um desafio
de 15 dias para nós aqui
que somos mais capazes,
um MVP de...
Deixa eu entrar.
Ah, tá.
Deixa eu entrar.
Vai chegar para nós.
Em real.
Eu entro.
15 dias para criar um MVPzinho,
só para de boa,
a gente vai fazer um desafio ajuda,
desafio...
Se não tiver um desafio,
você chega em casa e deita.
É.
Assiste um filme.
E aí,
agora um pouquinho todo dia
faz o bagulho lá.
Entendeu?
Então vamos fazer o seguinte,
então vamos fazer o seguinte,
eu vou entrar nesse desafio com vocês
e aí a gente marca
todo sábado,
meio-dia,
a gente ter uma conversa,
a gente vai analisar
o andamento de cada um.
Pode ser?
Da gente fazer live,
da gente marca aqui,
só mais que...
Não tem na barriga,
tá vendo a importância do desafio?
Sim,
porque é o lance do desafio,
etc.,
e se não tem cobrança,
também às vezes não é.
Então a gente tem que ter
essa pressãozinha.
A pressão é o que...
que tem no exército,
a gente falava
é no fogo mais forte
que se forja o aço bom.
Então o lance é pressão.
Se você não tem pressão de ninguém,
vai ter agora.
Certo?
Inclusive você, Alan.
Você tem que já...
a sua missão de hoje
é pensar numa ideia
que você vai querer desenvolver
e já começar a planejar
como que você vai desenvolver ela.
Fechou?
Pode, inclusive,
usar a IA
para te ajudar a ter ideias
de produto que você vai lançar.
Não, acho que tem ainda o Plano Pro.
Acho que tem.
Deixa eu ver aqui.
Eu acho que o Cloud AI
ainda tem o Plano Pro.
O Plano de 200
começa a ir para o Max, né?
Deixa eu ver.
Tem, tem sim.
É que o meu está em real aqui,
mas está R$92, né?
Mais ou menos convertendo aí.
Não, beleza.
Beleza.
Ó, estou fazendo um bagulho aqui.
O melhor que ganhar,
tirando o Renato
e o João Vitor,
ganha aí um vale de 200.
Discriminado.
Ganha aí um vale de 200.
Eu ganhei um vale de 200 de 20 dólares
cada cada produção do projeto.
Espirro.
tem que ter essa porra,
senão a gente vai morrer.
Boa.
A gente não vale toque aí, hein?
20 dólares de toque.
Boa.
E vamos,
vamos que talvez a gente já entre com o Max depois.
Fazer aí um,
dar um mês de plano Max,
que é o de 550,
não, é 200 dólares, né?
Para você.
Eu estou fora,
se eu estou fora,
eu não aceito,
mas eu não compartilhar.
Eu dobro a porta para o Alapacri,
para quem está no Brasil,
que é duro,
que é duro.
O Brasil é duro, né?
No final do,
vai,
nos 15 dias depois lá,
a gente faz um mês aí
de plano Max.
E aí, Al?
Dois mais dois é quanto agora?
Sim.
É isso,
é esse um a mais aí
que a gente precisa porra,
assim como eu também,
todo mundo.
E vamos embora para cima.
O cara,
se sair dois,
três,
já tem dois,
tem o Jô,
tem o Renato,
o Bruno precisa falar,
tem que sair mais um de nós aqui,
mais dois,
mais três,
mais quatro.
imagina,
imagina,
imagina,
que é isso.
Amém.
Mano,
mas não esquece,
toda a honra glória
sempre é Jesus Cristo,
velho.
Ele é o único que pode,
que realmente te ajuda,
que realmente pode te ajudar.
Algo gamificado, né?
Boa.
Pronto inicial
para você jogar na IA hoje.
Estou querendo desenvolver
uma aplicação
que seja focada
para ajudar crianças
ou, enfim,
jovens a entenderem
X tema
e quero que seja algo gamificado
e que envolva inteligência artificial.
Entendeu?
Mano, você vai explorar.
Aí vai gerar algumas ideias
para você,
você vê qual que você acha,
você com o seu histórico
de professor,
qual que mais ajudaria
a galera.
E aí,
os melhores negócios
saem de profissionais
que entendem a área,
certo?
Então, por exemplo,
Ronan é desse meio aí
de reforma, né?
É de construção,
da construção,
etc.
O Renato é de cripto.
O João,
ele veio também
do tráfego, né?
Vem do tráfego
e está indo
nessa área de consultoria.
A Cris,
estou conhecendo
mais agora,
mas você também veio
de qual setor
que você veio?
Entendi.
Qual o setor
que você veio
antes de começar
com o Iá?
Design.
Ah, design.
O meu,
eu tenho um background
de data science
e tal e tal,
e também de gestão
de tráfego depois.
Então,
as melhores soluções,
elas são criadas
por pessoas
que sabem
do problema,
entendeu?
Que estão ali,
que estão no dia a dia.
Então,
pega a tua experiência
com o professor
e vê,
pô,
se tivesse algo que,
se eu tivesse isso
na minha época,
isso ia me ajudar muito.
Sabe?
Começa por essa linha
de raciocínio.
E aí você começa
a ter ideias
e aí você pode,
quem sabe,
e a coeducação
é uma das coisas
que as empresas
querem mais investir
porque é muito bem visto.
É muito notícia,
sabe?
É muito noticiável
falar isso.
Ah, brasileiro
cria a solução
que ajuda crianças
a entender matemática,
não sei o quê.
Cara,
isso é muito noticiável,
você consegue fazer isso,
entendeu?
E aí é só colocar a mão,
agora é muito bonitinho
a fala,
agora é colocar tudo em prática.
Quando começar
a ter as dores
é que a gente vê
a qualidade do guerreiro.
É.
E é isso, galera.
É, eu vi que sua cabeça
explodiu ela.
É isso aí,
é isso aí tudo.
Rapaziada,
eu vou ter que fazer
uma picanha ali.
Boa.
Caraca,
não pode.
Não pode
ter picanha hoje.
É pecado
fazer picanha
com a gente longe de você.
Não,
eu vou te montar
nessa discussão.
Não é luxo não,
pô.
31 conto,
que é foda, mano.
Cara,
carne é carne.
picanha é uma picanha
mais barata.
Eu nem tenho preço,
eu só via picanha.
Não tô falando.
Não pode.
Picanha é uma picanha
como se fosse
largado pra gente aqui.
20 minutos de trabalho.
20 minutos de trabalho aí.
É complicado.
não vem.
O Alan Cris,
o Wesley falou pouco aí.
Olha eu tomando,
perdoa, Bruno,
pô no desafio aí.
Imagina.
Imagina.
A minha motiva,
ter um quadro ali
pra não chegar
e sentar o pau.
A gente vai valer
o plano Max.
Exato.
Ah,
só uma coisa,
só uma coisa,
já pra adiantar,
já pra adiantar.
Ninguém,
ninguém tá autorizado
na semana que vem
falar assim,
não consegui por causa
disso,
disso,
disso.
Mano,
não me interessa.
Não me interessa.
Não me interessa
nenhum tipo de desculpa.
Certo?
Beleza?
Não me interessa.
Aqui é regimento militar.
A missão foi dada,
ela tem que ser cumprida.
Não me importa.
Mano,
pode ter caído um raio
e você só tá
o cotoco ali.
Não me interessa.
Você tem que dar um jeito
e vai cumprir
o que precisa ser feito.
Exatamente.
É isso aí, cara.
Mano,
eu juro por Deus,
eu não me venha
com desculpa.
Ninguém,
por gentileza, tá?
E aí, senhor?
Por favor,
por favor,
não tenha esse papo.
Ah,
não tem desculpa, hein?
Sim ou não?
Que seu sim seja não,
que seu não seja não.
Que seu sim seja sim,
seu não seja não.
Oxi.
Sim ou não?
Assuma o desafio ou não?
Com certeza.
O doido já tá fazendo picante,
já saiu já.
É isso aí.
Não, tô aqui, pô.
Tô firme e forte.
Não, eu tô dentro,
você tá maluco?
Exato, exato.
E se meter o louco
e não aparecer,
também,
a gente vai dar um jeito
de ir atrás.
Fechou?
Vai criar uma IA
que vai pegar o seu computador
que eu tava no show.
Tá, eu vou falar.
Semana que vem,
semana que vem,
eu comprei um curso
de Design System, né?
Já tem um mês.
E vai ser na semana que vem.
Mas entre participar
da minha comunidade
e lá,
pode ter certeza
que eu vou estar aqui
na próxima semana.
Crie o seu próprio Design System.
Não, é isso.
E não precisa,
e não precisa ficar
três horas de novo.
Pode ser meia hora
só pra gente atualizar,
ver o que cada um tá fazendo.
Fechou, fechou.
Maravilha.
Não, mas aí não me...
Cara, eu não me importo,
eu não me importo com...
Não me importo.
Lembra, lembra...
Lembra que eu te...
Eu não me importo.
Eu acho que ele tá criando, né?
Eu sei, não sei.
Eu já tô querendo...
Esse não, não é, mano.
É porque eu mantenho
até parar de funcionar.
E parar de funcionar eu troco.
Mas...
Pelo amor de Deus.
É...
O Lance, eu já tava querendo trocar
não porque ele parou de funcionar,
mas porque, mano,
eu achei que era eu
que não tava conseguindo configurar ele,
mas não, ele é...
Na JBL era pra ser mó bom
e não é.
Mas, enfim,
aí eu vou pegar um outro lá.
Meu irmão é youtuber,
ele manja muito dessas paradas
de som, microfone.
Eu vou perguntar pra ele lá
qual que ele...
É...
O que tu ia falar, velho?
O que a gente tava falando?
Concentagem de alunos lá.
Ah, eu...
Mano, igual um dia eu já te falei,
eu já tinha falado pra você.
Eu falei, cara, já me pagaram.
Você entendeu?
A minha parte eu faço.
Eu não...
Eu não...
Eu não...
A minha missão,
eu não sou pai de ninguém, entendeu?
Eu ofereço oportunidade,
mas a responsabilidade de conseguir
ir atrás é de cada um, certo?
É...
Eu tenho uma...
Tem um outro empresário que eu vi
que ele fala assim...
Eu achei muito top.
Ele falou assim,
ah, como é que você lida
com um funcionário desmotivado?
Ele fala, demitido.
Aqui não é lugar pra motivar ninguém,
não é palestra motivacional.
Aqui é lugar de oportunidade.
Quem quer...
E quem quer ir atrás
e se destacar,
vai conseguir.
Agora,
eu não sou pai de ninguém
e não vou treinar ninguém
no sentido de
se a pessoa pegar na mão
e fazer ali...
Não, cara,
eu te dou a porta.
Agora,
atravessar ela é você.
Entendeu?
Então...
Sabendo disso, João,
por isso que eu propus
esse desafiozinho,
porque a gente consegue perceber
medos que todo mundo tem.
Por exemplo,
o Alan é um cara
que a primeira vez que está entrando,
então automaticamente
o cérebro dele vai estar cheio de medo,
bloqueio pra começar
e...
Assim que é bom.
Assim que é bom.
Então,
faz esses desafiozinhos,
cara.
Estimula o cara a vir.
Por um outro lado,
pode dar um choque ao contrário também,
mas eu tenho o telefone dele,
ali por trás eu vou amaciando.
Não estou dizendo
que você vai desistir,
falando só possibilidades de cérebro,
convenção mesmo,
é humano,
é padrão pra todo mundo.
Sim.
Tudo que é novo,
tudo que é novo,
é...
Uma coisa de sobrevivência,
total,
dejeitado,
é uma coisa que eu vou fazer.
Sim,
mas, mano,
mas se prepara,
se prepara,
que assim,
quando a gente está pra mudar de vida,
Satanás,
o inimigo,
ele manda uns bagulho
de onde você menos espera
e vai te pôr a prova
no máximo
que você possa imaginar.
Até usando,
às vezes,
gente próxima de você.
Entendeu?
Principalmente,
gente de cabelo louro.
Olá,
um exemplo aqui
que aconteceu recentemente.
Eu estou dando uma...
Estou dando uma...
Estou dando uma...
A prefeitura aqui da cidade
e aí eu estava conversando
com esse vereador.
Só que esse vereador
tem uma questão.
Ele é amigo
de uma ex-namorada
que tem relação ali,
quase três anos ali,
enfim.
Terminando tudo tranquilo.
Ela me não ganhei esse tipo.
Ficou o quê?
No final das contas,
eu soube por voz
de outra pessoa
que estava falando mal de mim
de essas situações
que, no ponto certo,
nunca foram verdades
e aí ele ficou medeceu
de continuar
pela pluralidade a ela.
A gente tem mais utilidade
para mim que ele comigo.
Mas estava tudo me dando certo.
O que aconteceu?
Eu, como não sou menino
fraco das ideias
e eu fico parado,
eu fico diretamente
no prefeito.
Já marquei reunião
para o próximo início de mês agora.
Então, tipo assim,
vai acontecer o caso.
vai acontecer.
As pessoas querem filmar
de alguma forma.
E ela sabe que no tempo
que eu estava com ela,
eu era do mundo do dropshipping,
estava na coisa,
a gente fala,
eu tenho um faturamento
depois de caindo,
falir,
e aí eu renovei,
sabe,
na vida da gente renovar,
as pessoas não aceitam
o João de antigamente
ser melhor,
o João de hoje
ser melhor do que o dia antigamente.
Então,
elas ficam com aquele mesmo,
ah, ele mudou
e eu estou no mesmo lugar.
É o mesmo pensamento.
Então é isso,
não tem isso.
Conceito o céu,
vai,
vai em frente.
É uma maneira
que o diabo
usa muito
para atrapalhar a gente,
tanto homem quanto mulher,
mas não homem nada.
E aí eu vou falar
para mim,
nós que não temos
uma lata abençoada,
se chegar um aviãozão
do seu lado
te dando mole,
corre,
irmão,
porque ele usa
meio suíos.
E é igual o Bruno falou,
na hora que você começa,
você tomou
decisão de transição,
você já está saindo
da armadilha dele
porque ele te aprisionou.
A gente vê muitas pessoas
na igreja
falando de igreja,
mas as pessoas
parecem que
não acreditam no diabo
e então,
como você não acredita,
você deixa de tentar
perceber como ele age
e ele está agindo
o tempo todo.
Ele é igual
a viagem,
7 e 24,
ele para
e tem um monte
de agente dele
que está aqui
anilando.
Então,
a sua existência
como professor,
ele já conseguiu bloquear.
E eu falo ele
porque tudo é espiritual,
não existe nada
na vida da gente
que é luz ou treva,
fora disso aliás.
Sempre é luz ou treva,
é o paralelo dos dois.
Aquilo que você está
inclinado mais
é o que entra na sua vida.
E está aqui
na sua profissão,
você já tomou
decisão de sair,
vem, cara,
não deixa a gente levantar
porque se você levantar,
você levanta mais gente.
Então,
diz aí,
eu entendo um pouquinho,
se eu contar,
eu nunca vou contar,
se eu já passei espiritualmente
e vi,
já vi, já ouvi,
é muito louco a maneira
desse trabalho
e é nesse ponto aqui.
Por isso,
esses desafiozinhos
é para quebrar.
Luta espiritual,
física, mental,
está tudo junto.
Então,
vamos fazer para cima
e parece que
é bombeiro,
mas não é não.
E eu estou falando
disso que desmerecer
não tem nada a ver com isso,
é por conta da transição.
Eu sei que eu dou bloqueio
o que vai ter aí.
É a transição.
Só que aí você já tem o desafio
de fazer a apresentação
em cima da sua
expertise na matemática
e eu posso te dar
uns bisous ali
muito loucos
porque a minha cabeça viaja.
Isso é igualzinho
que você tem fantástico
muito de golpe.
Beleza?
É isso.
Já tem material.
A porta está aberta,
agora é atravessar.
A minha língua está com Deus, hein?
Eu também,
vamos já,
não,
mas vamos encerrar já também.
Já é quatro horas,
tem coisa para fazer
e aí é isso.
Então,
o desafio está dado,
semana que vem a gente
volta para a ideia,
meio dia
e é isso, mano.
Agradeço aí
o tempo de cada um,
alguém ter um último recado?
Alguma coisa?
Então,
é isso, galera.
Um abraço aí para todo mundo.
Deus abençoe.
Um abraço.
Permaneça um grande abraço.
Um abraço.
Tchau, tchau.
Um abraço.
Tchau.
