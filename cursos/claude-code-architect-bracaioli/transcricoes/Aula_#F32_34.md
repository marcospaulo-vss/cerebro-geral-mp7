---
tipo: transcricao-aula
curso: Claude Code Architect
especialista: Bruno Bracaioli
modulo: "05. Módulo 1 - Fundamentos"
tag: "#F32"
message_id: 34
duracao_minutos: 12.4
tamanho_mb: 155.49
atualizado: 2026-10-19
---

# #F32 03. Pense Como Arquiteto

- **Curso:** [[cursos/claude-code-architect-bracaioli/CURSO|Claude Code Architect (Bruno Bracaioli)]]
- **Módulo:** `05. Módulo 1 - Fundamentos`
- **Duração:** `12.4 min` | **Tamanho do Arquivo Original:** `155.49 MB`
- **Cérebro de Referência:** [[cerebros_referencias/Bruno_Bracaioli/PERFIL_E_FRAMEWORKS|Dossiê Bruno Bracaioli]]
- **Voltar ao Índice:** [[cursos/claude-code-architect-bracaioli/00_INDICE_CLAUDE_CODE_ARCHITECT|Índice de Aulas]]

---

## ⏱️ Transcrição Detalhada com Carimbos de Tempo

[00:00 - 00:20] Fala pessoal, bem-vindo a mais uma aula aqui do nosso treinamento e nessa aula nós vamos falar sobre, ainda sobre os fundamentos, mas vamos falar sobre o mindset, embora eu não goste dessa palavra, você precisa entender qual que é o seu papel nisso tudo, então o mundo tá evoluindo, temos IAs, agentes que fazem várias pessoas sozinhas, e onde é o seu papel nisso?
[00:20 - 00:48] Para que você vai atuar ali, onde você vai ser fundamental e onde você tem que terceirizar para os agentes? Bom, basicamente os agentes IAs vão fazer a parte difícil, a parte de codar, a parte de gerar ali, pesquisar documentação APIs, obviamente você às vezes vai ter que fazer isso para se você quiser ganhar tempo em alguns casos, mas a ideia é que você, como um arquiteto de software, seja o decisor e os agentes sejam os seus funcionários.
[00:48 - 01:04] Imagina uma grande empresa, você tem um CEO, e o CEO não é o cara que vai às vezes ligar para o cliente dele lá na ponta, mas ele é o cara que tem que saber que é necessário ligar para o cliente, e tem que saber muitas das vezes quem é o cliente, dependendo se for um cliente muito grande.
[01:04 - 01:24] Então, é só um exemplo bem esdruxo, mas a ideia é, você terceiriza para os agentes executarem tarefas, mas o ser pensante é você, então você nunca vai ser descartado, mas você terceiriza aquilo que você, que é repetitivo, aquilo que, e muitas das vezes aquilo que os agentes podem fazer, podem fazer melhor do que você, né?
[01:24 - 01:41] Afinal, as IAs, os agentes, eles possuem um conhecimento gigantesco, mas assim como o Google, que tem toda a base de informação, ele não faz nada sozinho, você precisa ser ali o ator que vai iniciar a ação para que o agente execute aquilo que você fez.
[01:41 - 01:50] Então, inicialmente, o que a gente precisa mudar a nossa cabeça? Você não está mais desenvolvendo o prompt, você está criando agentes. Qual que é a diferença?
[01:50 - 01:58] O agente, ele é como se fosse, ele é uma persona que você está desenvolvendo que vai executar determinadas ações de acordo com a sua configuração.
[01:59 - 02:10] Então, você vai dizer para ele, eu quero que você faça X, você vai fazer assim, você vai fazer, você vai usar isso, você que vai definir aquele agente,
[02:10 - 02:19] e a qualidade do resultado vai depender diretamente da qualidade que você executar essas configurações iniciais no seu agente e nos seus agentes.
[02:20 - 02:23] Inclusive, você pode criar um agente para criar agentes, tá? Eu faço isso direto.
[02:24 - 02:26] Então, essa é a sua mentalidade.
[02:26 - 02:32] E se você é um desenvolvedor, você não é mais o cara que vai arrumar uma função, que vai refatorar um código,
[02:33 - 02:39] você não é o cara que é o executor ou operacional, você é o ser pensante, você é o sênior aqui na parada.
[02:39 - 02:46] Então, a ideia é essa, você tem que mudar a sua cabeça de como um médio executor para um ser que é decisor, tá?
[02:46 - 02:47] Então, essa é a sua função.
[02:49 - 02:52] Bruno, não sei nada de arquitetura de software, usa IA para te ajudar.
[02:52 - 02:58] Então, além do que eu vou te falar aqui, vou te falar os padrões e vou até te passar exatamente o que eu uso,
[02:59 - 03:07] você pode usar IA para te falar, Cláudio, chama ele lá, Cláudio, me passe quais são os principais padrões de arquitetura
[03:07 - 03:14] para um projeto, eu falaria MVP, mas se você não soubesse linguajar, para um projeto que está nascendo agora
[03:14 - 03:21] e eu quero ter X clientes em X tempo, vou vender a X valor, enfim.
[03:21 - 03:27] Você usa o próprio IA para te ajudar a raciocinar, e o Cláudio é muito bom por isso, principalmente o Alcos.
[03:27 - 03:28] Então, vamos lá.
[03:29 - 03:36] Você tem dois papéis, né, se você é um desenvolvedor, você sabe, você tem o desenvolvedor, a galera se junta lá,
[03:36 - 03:42] o arquiteto, eu no caso, ou o engenheiro de software, sei lá, ou o senior, dependendo da estrutura da empresa,
[03:43 - 03:48] passa um projeto, o projeto você vai lá, você tem as tasks, né, que você vai executar, os sprints,
[03:48 - 03:54] que é o período que você vai demorar para fazer aquilo, e você vai executar, basicamente, escrever código.
[03:54 - 03:58] Não existe mais isso, existe, obviamente que existe, mas o que eu quero dizer é,
[03:59 - 04:03] se você quiser se atualizar, você não pode mais ficar nesse cenário arcaico.
[04:03 - 04:10] Agora, você é a pessoa que vai decidir o que precisa ser feito, obviamente, ajuda se você souber como deve ser feito,
[04:10 - 04:15] mas você vai utilizar a própria IA, o próprio agente, para fazer para você.
[04:15 - 04:21] Então, a mentalidade é, você é um gerente, você é um gestor, você é aquele que vai comandar os agentes,
[04:21 - 04:26] e principalmente na padrinha inicial, depois você até carceriza o próprio gerenciamento dos agentes.
[04:27 - 04:32] Mas, então, tínhamos o anterior, que é o processo antigo, que escreve cada liante código,
[04:32 - 04:38] pensa em síntax da API, itera no editor, itera para o sepcali, né, ajustando,
[04:38 - 04:43] documenta depois e talvez, por que documenta depois e talvez?
[04:43 - 04:45] Primeiro gera, depois você vê, primeiro você vê funcionando,
[04:46 - 04:50] depois a pessoa documentava daquele jeito, às vezes nem documentava.
[04:50 - 04:54] Um exemplo disso é você tentar usar a documentação do Facebook, vai lá, desculpe,
[04:54 - 04:59] tenta peneirar lá o que você vai precisar ou qualquer documentação, é muito mal feito.
[04:59 - 05:05] E um dos princípios de arquitetura que eu considero mais importante e que, ironicamente,
[05:06 - 05:09] ele é um dos mais importantes no desenvolvimento agêntico,
[05:09 - 05:13] é o que essa galera da antiguidade, do período jurássico,
[05:13 - 05:19] se considera, que é o Docs as Code, né, que eu documento como software.
[05:19 - 05:25] Então, de você entender que a documentação, e aí eu quero que você acostume com o termo
[05:25 - 05:31] spec driving, que é ali, como se fosse o plan principal, original,
[05:32 - 05:37] que vai dar, que vai ser um mapa de execução das ações do seu agente IA.
[05:37 - 05:40] Então, quero que você goste de ver esse termo, spec driving,
[05:40 - 05:43] ele é muito importante para o desenvolvimento agêntico,
[05:43 - 05:46] em qualquer desenvolvimento, mas principalmente no agêntico.
[05:46 - 05:48] Então, você tinha esse cenário,
[05:48 - 05:54] e agora, aquele que vai sobreviver, o arquiteto, até o desenvolvedor,
[05:54 - 05:58] o empresário que vai sobreviver nesse novo cenário,
[05:59 - 06:04] você precisa ser o cara que documenta, que pensa, escreve o plan,
[06:05 - 06:09] usando a IA para te ajudar, e aí, depois disso, por steps,
[06:09 - 06:13] não por um grande, não um grande pedido,
[06:13 - 06:15] num grande pedido, num grande prompt,
[06:15 - 06:17] mas dividir em steps, eu vou explicar o porquê,
[06:18 - 06:20] que a IA vai executar isso para você,
[06:21 - 06:24] e você sempre supervisionando e gerenciando aquele processo.
[06:25 - 06:31] Um dos principais erros que a galera comete ao desenvolver qualquer projeto.
[06:32 - 06:35] Ele vai lá, ele pode até criar um plano de ação,
[06:36 - 06:40] e fala, Cláudio, ou o GPT, ou o Gemini, ou qualquer IA,
[06:40 - 06:41] vai lá e desenvolve.
[06:42 - 06:43] Opa, desculpa aí, não sei se fez barulho,
[06:43 - 06:44] mas vai lá e desbloque.
[06:45 - 06:48] Aí, no caso, ela vai ver o que precisa ser feito,
[06:48 - 06:50] e ela vai desenvolvendo uma tacada só.
[06:50 - 06:51] Quais são os problemas disso?
[06:51 - 06:54] Tem um negócio chamado janela de tokens.
[06:55 - 06:57] Então, principalmente o Cláudio Opus,
[06:57 - 06:58] ele tem uma janela gigantesca,
[06:58 - 07:00] se não me engano, é um milhão de tokens.
[07:00 - 07:03] Mas, se você estiver usando um modelo menor,
[07:03 - 07:05] às vezes ele vai ter ali 64 mil tokens,
[07:05 - 07:07] 100 mil tokens, 200 mil tokens,
[07:08 - 07:10] depende do modelo que você está utilizando.
[07:10 - 07:11] E qual é o problema disso?
[07:11 - 07:13] Ele, o sistema, ele é inteligente.
[07:13 - 07:16] Então, ou ele vai truncar a resposta,
[07:16 - 07:17] e vai ficar incompleto,
[07:17 - 07:18] e às vezes você nem vai saber,
[07:18 - 07:19] e vai dar erro.
[07:19 - 07:21] Truncar é cortar a resposta,
[07:21 - 07:24] porque acabaram as janelas de tokens.
[07:24 - 07:26] Ou, pior cenário,
[07:26 - 07:28] ele vai começar bem, vai desenvolver.
[07:29 - 07:31] Conforme vai chegando no meio,
[07:31 - 07:33] ou no lato final da janela de tokens,
[07:34 - 07:36] ele vai começar a resumir muito,
[07:36 - 07:37] encapsular tudo,
[07:37 - 07:38] vai falar,
[07:38 - 07:39] isso aqui fica para depois,
[07:39 - 07:41] e só que 5 sem te avisar e sem você saber.
[07:41 - 07:44] Para que aquela resposta dele
[07:44 - 07:45] caiba na janela.
[07:45 - 07:46] Então, exatamente,
[07:47 - 07:48] geralmente é isso que acontece.
[07:48 - 07:49] Então, o cara cria o código,
[07:49 - 07:50] começa uma qualidade boa,
[07:50 - 07:52] depois começa a ficar ruim,
[07:52 - 07:53] qualidade péssima,
[07:54 - 07:56] porque a janela daquela execução
[07:56 - 07:57] está acabando,
[07:57 - 07:58] e aí começa a resumir muito.
[07:59 - 08:01] Um outro problema que acontece é,
[08:01 - 08:02] na mesma sessão,
[08:02 - 08:04] o que é uma sessão de lá,
[08:05 - 08:06] de uma janela,
[08:06 - 08:06] uma sessão,
[08:07 - 08:07] quando você está no Cloud Code.
[08:08 - 08:11] A sessão é uma conversa que você inicia,
[08:11 - 08:12] é um chat que você abre.
[08:12 - 08:13] Então, você está lá,
[08:13 - 08:14] executou o plan,
[08:15 - 08:16] já está bem feito,
[08:16 - 08:17] salvou,
[08:17 - 08:18] e agora você vai lá
[08:18 - 08:19] e diz para ele,
[08:19 - 08:21] você já gastou muitos tokens nessa janela,
[08:22 - 08:22] e aí você vai lá,
[08:22 - 08:23] agora executa.
[08:23 - 08:24] Ela vai executar bem,
[08:24 - 08:27] porque ela que construiu os tokens,
[08:27 - 08:28] ela que construiu,
[08:28 - 08:28] perdão,
[08:28 - 08:30] ela que construiu aquele plano,
[08:30 - 08:32] mas tem aquele problema dos tokens que eu falei,
[08:33 - 08:34] e o segundo é,
[08:34 - 08:35] se ela,
[08:35 - 08:37] digamos que lá na hora do planejamento,
[08:37 - 08:38] ela pensou muito,
[08:38 - 08:40] ela avaliou várias possibilidades,
[08:40 - 08:41] ela pesquisou tecnologias,
[08:43 - 08:47] isso poluiu muito o contexto daquela sessão.
[08:48 - 08:49] Então, quando ela for executar,
[08:50 - 08:52] pode ser que esse contexto que ela acumulou,
[08:52 - 08:53] que está poluído,
[08:54 - 08:55] com pontos de informação, etc.,
[08:56 - 08:58] pode interferir na execução.
[08:59 - 09:02] Então, ao invés de ela executar exatamente o plan que ela criou,
[09:02 - 09:03] ela vai, às vezes,
[09:03 - 09:05] começar a executar alguma informação lá,
[09:06 - 09:07] que ela pesquisou,
[09:07 - 09:09] que ela decidiu não utilizar,
[09:09 - 09:13] mas que por estar no contexto daquela execução,
[09:13 - 09:14] ela pode executar,
[09:15 - 09:15] porque a IA,
[09:16 - 09:16] ela trabalha com ele,
[09:16 - 09:18] ela não pensa como um ser humano,
[09:18 - 09:20] são cálculos matemáticos,
[09:20 - 09:20] então,
[09:20 - 09:22] pode acontecer de,
[09:22 - 09:24] daquilo que ela decidiu antes não fazer,
[09:25 - 09:25] que ela execute.
[09:26 - 09:27] Então, isso se aplica,
[09:27 - 09:30] por isso que a IA acaba esquecendo alguma coisa,
[09:30 - 09:30] esquecendo,
[09:31 - 09:34] ou ela acaba errando alguma coisa que você já tinha dito,
[09:34 - 09:35] numa conversa muito grande,
[09:36 - 09:37] numa sessão muito grande,
[09:37 - 09:39] justamente porque está poluído,
[09:39 - 09:42] para isso você tem alguns comandos
[09:42 - 09:44] que você pode executar no Cloud,
[09:44 - 09:46] no Cloud Code,
[09:47 - 09:48] que vão te ajudar.
[09:49 - 09:51] Você pode simplesmente abrir uma nova sessão,
[09:51 - 09:52] uma nova janela,
[09:52 - 09:56] ou você pode simplesmente usar o comando clear,
[09:57 - 09:58] ele vai barra clear,
[09:58 - 10:00] ele vai limpar o contexto,
[10:00 - 10:01] na prática a gente vai ver isso,
[10:01 - 10:02] ele vai limpar o contexto,
[10:03 - 10:04] do zero,
[10:04 - 10:07] ou você pode usar o comando barra compact,
[10:07 - 10:10] que ele vai resumir aquele contexto,
[10:10 - 10:12] e manter só o que realmente importa,
[10:12 - 10:13] e iniciar,
[10:13 - 10:15] meio que resumido,
[10:16 - 10:17] mas de uma forma mais otimizada.
[10:19 - 10:20] Depende do cenário que você está,
[10:20 - 10:21] se você tiver uma tarefa,
[10:22 - 10:23] que é aquela tarefa,
[10:23 - 10:26] digamos que a sua tarefa é criar uma página de login,
[10:27 - 10:28] você está nessa tarefa,
[10:29 - 10:30] e aí você,
[10:31 - 10:32] essa tarefa acaba ficando longa,
[10:32 - 10:35] e você está nessa mesma tarefa ainda,
[10:35 - 10:37] você pode usar o compact,
[10:37 - 10:38] para resumir o contexto e continuar,
[10:39 - 10:40] beleza, show de bola.
[10:40 - 10:42] Mas nunca você usa o compact,
[10:43 - 10:44] para uma tarefa,
[10:44 - 10:46] onde você finalizou,
[10:47 - 10:49] e vai migrar para uma outra tarefa.
[10:49 - 10:50] Então, nesse exemplo,
[10:51 - 10:52] você fez a página de login,
[10:52 - 10:54] e agora você quer fazer o banco de dados.
[10:55 - 10:57] você não deve continuar na mesma janela,
[10:57 - 10:58] na mesma sessão,
[10:58 - 11:00] você tem que encerrar aquela sessão,
[11:01 - 11:01] começar uma nova,
[11:02 - 11:05] porque isso vai sempre manter o Claudio focado,
[11:06 - 11:07] na sua,
[11:07 - 11:10] na execução exata que você quer que ele faça.
[11:11 - 11:13] Vai aumentar muito mais a qualidade das respostas,
[11:14 - 11:15] você vai economizar muito tempo,
[11:16 - 11:16] depois,
[11:16 - 11:17] debulgando,
[11:17 - 11:19] que é você tentar testar,
[11:19 - 11:19] às vezes dá erro,
[11:19 - 11:21] e você quer avaliar e testar,
[11:21 - 11:22] para ver onde está o erro,
[11:22 - 11:23] você vai perder muito tempo nisso,
[11:24 - 11:26] se você não fizer dessa forma que eu estou falando,
[11:26 - 11:29] e você vai ganhar muito tempo na velocidade do projeto,
[11:30 - 11:30] ele vai ficar pronto,
[11:30 - 11:31] mais rápido e melhor.
[11:32 - 11:32] Então,
[11:32 - 11:34] isso é fundamental para que você,
[11:34 - 11:37] eu estou já adiantando dicas de desenvolvimento aqui,
[11:37 - 11:40] que você coloca no meu dia a dia,
[11:40 - 11:41] eu já testei e validei,
[11:41 - 11:43] que realmente assim é o melhor caminho.
[11:43 - 11:44] Então,
[11:44 - 11:45] você é o gerente de projeto,
[11:46 - 11:46] define contexto,
[11:46 - 11:47] restrições,
[11:47 - 11:48] eleve spec,
[11:48 - 11:49] delega a tarefa,
[11:49 - 11:49] revisa,
[11:50 - 11:50] valida e mescla.
[11:51 - 11:51] mescla aqui,
[11:51 - 11:52] é como se fosse um merge,
[11:53 - 11:53] que é,
[11:54 - 11:56] você junta isso com aquilo,
[11:56 - 11:56] tá?
[11:57 - 11:57] E,
[11:57 - 11:57] seu cap,
[11:57 - 11:58] aqui,
[11:58 - 11:59] essa frase,
[11:59 - 12:03] essa apresentação foi totalmente gerada com o Cloud Design,
[12:03 - 12:03] tá?
[12:03 - 12:04] Então,
[12:04 - 12:04] ele falou,
[12:04 - 12:06] seu trabalho é capturar a intenção em arquivos,
[12:07 - 12:08] que o agente possa ler,
[12:08 - 12:10] não digitar mais rápido,
[12:10 - 12:10] então,
[12:10 - 12:11] você não quer competir com IA,
[12:11 - 12:12] você quer usar IA para fazer,
[12:13 - 12:16] usar IA para alcançar seu objetivo.
[12:19 - 12:20] Então,
[12:20 - 12:20] é isso,
[12:20 - 12:22] eu espero que tenham gostado dessa aula,
[12:23 - 12:24] fique com Deus e até a próxima.

---

## 📄 Transcrição Integral Contínua

Fala pessoal, bem-vindo a mais uma aula aqui do nosso treinamento e nessa aula nós vamos falar sobre, ainda sobre os fundamentos, mas vamos falar sobre o mindset, embora eu não goste dessa palavra, você precisa entender qual que é o seu papel nisso tudo, então o mundo tá evoluindo, temos IAs, agentes que fazem várias pessoas sozinhas, e onde é o seu papel nisso?
Para que você vai atuar ali, onde você vai ser fundamental e onde você tem que terceirizar para os agentes? Bom, basicamente os agentes IAs vão fazer a parte difícil, a parte de codar, a parte de gerar ali, pesquisar documentação APIs, obviamente você às vezes vai ter que fazer isso para se você quiser ganhar tempo em alguns casos, mas a ideia é que você, como um arquiteto de software, seja o decisor e os agentes sejam os seus funcionários.
Imagina uma grande empresa, você tem um CEO, e o CEO não é o cara que vai às vezes ligar para o cliente dele lá na ponta, mas ele é o cara que tem que saber que é necessário ligar para o cliente, e tem que saber muitas das vezes quem é o cliente, dependendo se for um cliente muito grande.
Então, é só um exemplo bem esdruxo, mas a ideia é, você terceiriza para os agentes executarem tarefas, mas o ser pensante é você, então você nunca vai ser descartado, mas você terceiriza aquilo que você, que é repetitivo, aquilo que, e muitas das vezes aquilo que os agentes podem fazer, podem fazer melhor do que você, né?
Afinal, as IAs, os agentes, eles possuem um conhecimento gigantesco, mas assim como o Google, que tem toda a base de informação, ele não faz nada sozinho, você precisa ser ali o ator que vai iniciar a ação para que o agente execute aquilo que você fez.
Então, inicialmente, o que a gente precisa mudar a nossa cabeça? Você não está mais desenvolvendo o prompt, você está criando agentes. Qual que é a diferença?
O agente, ele é como se fosse, ele é uma persona que você está desenvolvendo que vai executar determinadas ações de acordo com a sua configuração.
Então, você vai dizer para ele, eu quero que você faça X, você vai fazer assim, você vai fazer, você vai usar isso, você que vai definir aquele agente,
e a qualidade do resultado vai depender diretamente da qualidade que você executar essas configurações iniciais no seu agente e nos seus agentes.
Inclusive, você pode criar um agente para criar agentes, tá? Eu faço isso direto.
Então, essa é a sua mentalidade.
E se você é um desenvolvedor, você não é mais o cara que vai arrumar uma função, que vai refatorar um código,
você não é o cara que é o executor ou operacional, você é o ser pensante, você é o sênior aqui na parada.
Então, a ideia é essa, você tem que mudar a sua cabeça de como um médio executor para um ser que é decisor, tá?
Então, essa é a sua função.
Bruno, não sei nada de arquitetura de software, usa IA para te ajudar.
Então, além do que eu vou te falar aqui, vou te falar os padrões e vou até te passar exatamente o que eu uso,
você pode usar IA para te falar, Cláudio, chama ele lá, Cláudio, me passe quais são os principais padrões de arquitetura
para um projeto, eu falaria MVP, mas se você não soubesse linguajar, para um projeto que está nascendo agora
e eu quero ter X clientes em X tempo, vou vender a X valor, enfim.
Você usa o próprio IA para te ajudar a raciocinar, e o Cláudio é muito bom por isso, principalmente o Alcos.
Então, vamos lá.
Você tem dois papéis, né, se você é um desenvolvedor, você sabe, você tem o desenvolvedor, a galera se junta lá,
o arquiteto, eu no caso, ou o engenheiro de software, sei lá, ou o senior, dependendo da estrutura da empresa,
passa um projeto, o projeto você vai lá, você tem as tasks, né, que você vai executar, os sprints,
que é o período que você vai demorar para fazer aquilo, e você vai executar, basicamente, escrever código.
Não existe mais isso, existe, obviamente que existe, mas o que eu quero dizer é,
se você quiser se atualizar, você não pode mais ficar nesse cenário arcaico.
Agora, você é a pessoa que vai decidir o que precisa ser feito, obviamente, ajuda se você souber como deve ser feito,
mas você vai utilizar a própria IA, o próprio agente, para fazer para você.
Então, a mentalidade é, você é um gerente, você é um gestor, você é aquele que vai comandar os agentes,
e principalmente na padrinha inicial, depois você até carceriza o próprio gerenciamento dos agentes.
Mas, então, tínhamos o anterior, que é o processo antigo, que escreve cada liante código,
pensa em síntax da API, itera no editor, itera para o sepcali, né, ajustando,
documenta depois e talvez, por que documenta depois e talvez?
Primeiro gera, depois você vê, primeiro você vê funcionando,
depois a pessoa documentava daquele jeito, às vezes nem documentava.
Um exemplo disso é você tentar usar a documentação do Facebook, vai lá, desculpe,
tenta peneirar lá o que você vai precisar ou qualquer documentação, é muito mal feito.
E um dos princípios de arquitetura que eu considero mais importante e que, ironicamente,
ele é um dos mais importantes no desenvolvimento agêntico,
é o que essa galera da antiguidade, do período jurássico,
se considera, que é o Docs as Code, né, que eu documento como software.
Então, de você entender que a documentação, e aí eu quero que você acostume com o termo
spec driving, que é ali, como se fosse o plan principal, original,
que vai dar, que vai ser um mapa de execução das ações do seu agente IA.
Então, quero que você goste de ver esse termo, spec driving,
ele é muito importante para o desenvolvimento agêntico,
em qualquer desenvolvimento, mas principalmente no agêntico.
Então, você tinha esse cenário,
e agora, aquele que vai sobreviver, o arquiteto, até o desenvolvedor,
o empresário que vai sobreviver nesse novo cenário,
você precisa ser o cara que documenta, que pensa, escreve o plan,
usando a IA para te ajudar, e aí, depois disso, por steps,
não por um grande, não um grande pedido,
num grande pedido, num grande prompt,
mas dividir em steps, eu vou explicar o porquê,
que a IA vai executar isso para você,
e você sempre supervisionando e gerenciando aquele processo.
Um dos principais erros que a galera comete ao desenvolver qualquer projeto.
Ele vai lá, ele pode até criar um plano de ação,
e fala, Cláudio, ou o GPT, ou o Gemini, ou qualquer IA,
vai lá e desenvolve.
Opa, desculpa aí, não sei se fez barulho,
mas vai lá e desbloque.
Aí, no caso, ela vai ver o que precisa ser feito,
e ela vai desenvolvendo uma tacada só.
Quais são os problemas disso?
Tem um negócio chamado janela de tokens.
Então, principalmente o Cláudio Opus,
ele tem uma janela gigantesca,
se não me engano, é um milhão de tokens.
Mas, se você estiver usando um modelo menor,
às vezes ele vai ter ali 64 mil tokens,
100 mil tokens, 200 mil tokens,
depende do modelo que você está utilizando.
E qual é o problema disso?
Ele, o sistema, ele é inteligente.
Então, ou ele vai truncar a resposta,
e vai ficar incompleto,
e às vezes você nem vai saber,
e vai dar erro.
Truncar é cortar a resposta,
porque acabaram as janelas de tokens.
Ou, pior cenário,
ele vai começar bem, vai desenvolver.
Conforme vai chegando no meio,
ou no lato final da janela de tokens,
ele vai começar a resumir muito,
encapsular tudo,
vai falar,
isso aqui fica para depois,
e só que 5 sem te avisar e sem você saber.
Para que aquela resposta dele
caiba na janela.
Então, exatamente,
geralmente é isso que acontece.
Então, o cara cria o código,
começa uma qualidade boa,
depois começa a ficar ruim,
qualidade péssima,
porque a janela daquela execução
está acabando,
e aí começa a resumir muito.
Um outro problema que acontece é,
na mesma sessão,
o que é uma sessão de lá,
de uma janela,
uma sessão,
quando você está no Cloud Code.
A sessão é uma conversa que você inicia,
é um chat que você abre.
Então, você está lá,
executou o plan,
já está bem feito,
salvou,
e agora você vai lá
e diz para ele,
você já gastou muitos tokens nessa janela,
e aí você vai lá,
agora executa.
Ela vai executar bem,
porque ela que construiu os tokens,
ela que construiu,
perdão,
ela que construiu aquele plano,
mas tem aquele problema dos tokens que eu falei,
e o segundo é,
se ela,
digamos que lá na hora do planejamento,
ela pensou muito,
ela avaliou várias possibilidades,
ela pesquisou tecnologias,
isso poluiu muito o contexto daquela sessão.
Então, quando ela for executar,
pode ser que esse contexto que ela acumulou,
que está poluído,
com pontos de informação, etc.,
pode interferir na execução.
Então, ao invés de ela executar exatamente o plan que ela criou,
ela vai, às vezes,
começar a executar alguma informação lá,
que ela pesquisou,
que ela decidiu não utilizar,
mas que por estar no contexto daquela execução,
ela pode executar,
porque a IA,
ela trabalha com ele,
ela não pensa como um ser humano,
são cálculos matemáticos,
então,
pode acontecer de,
daquilo que ela decidiu antes não fazer,
que ela execute.
Então, isso se aplica,
por isso que a IA acaba esquecendo alguma coisa,
esquecendo,
ou ela acaba errando alguma coisa que você já tinha dito,
numa conversa muito grande,
numa sessão muito grande,
justamente porque está poluído,
para isso você tem alguns comandos
que você pode executar no Cloud,
no Cloud Code,
que vão te ajudar.
Você pode simplesmente abrir uma nova sessão,
uma nova janela,
ou você pode simplesmente usar o comando clear,
ele vai barra clear,
ele vai limpar o contexto,
na prática a gente vai ver isso,
ele vai limpar o contexto,
do zero,
ou você pode usar o comando barra compact,
que ele vai resumir aquele contexto,
e manter só o que realmente importa,
e iniciar,
meio que resumido,
mas de uma forma mais otimizada.
Depende do cenário que você está,
se você tiver uma tarefa,
que é aquela tarefa,
digamos que a sua tarefa é criar uma página de login,
você está nessa tarefa,
e aí você,
essa tarefa acaba ficando longa,
e você está nessa mesma tarefa ainda,
você pode usar o compact,
para resumir o contexto e continuar,
beleza, show de bola.
Mas nunca você usa o compact,
para uma tarefa,
onde você finalizou,
e vai migrar para uma outra tarefa.
Então, nesse exemplo,
você fez a página de login,
e agora você quer fazer o banco de dados.
você não deve continuar na mesma janela,
na mesma sessão,
você tem que encerrar aquela sessão,
começar uma nova,
porque isso vai sempre manter o Claudio focado,
na sua,
na execução exata que você quer que ele faça.
Vai aumentar muito mais a qualidade das respostas,
você vai economizar muito tempo,
depois,
debulgando,
que é você tentar testar,
às vezes dá erro,
e você quer avaliar e testar,
para ver onde está o erro,
você vai perder muito tempo nisso,
se você não fizer dessa forma que eu estou falando,
e você vai ganhar muito tempo na velocidade do projeto,
ele vai ficar pronto,
mais rápido e melhor.
Então,
isso é fundamental para que você,
eu estou já adiantando dicas de desenvolvimento aqui,
que você coloca no meu dia a dia,
eu já testei e validei,
que realmente assim é o melhor caminho.
Então,
você é o gerente de projeto,
define contexto,
restrições,
eleve spec,
delega a tarefa,
revisa,
valida e mescla.
mescla aqui,
é como se fosse um merge,
que é,
você junta isso com aquilo,
tá?
E,
seu cap,
aqui,
essa frase,
essa apresentação foi totalmente gerada com o Cloud Design,
tá?
Então,
ele falou,
seu trabalho é capturar a intenção em arquivos,
que o agente possa ler,
não digitar mais rápido,
então,
você não quer competir com IA,
você quer usar IA para fazer,
usar IA para alcançar seu objetivo.
Então,
é isso,
eu espero que tenham gostado dessa aula,
fique com Deus e até a próxima.
