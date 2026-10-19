---
tipo: transcricao-aula
curso: Claude Code Architect
especialista: Bruno Bracaioli
modulo: "02. Gravações de Calls e Lives"
tag: "#F04"
message_id: 6
duracao_minutos: 78.5
tamanho_mb: 990.53
atualizado: 2026-10-19
---

# #F04 02. Aulão Claude Code Foundations

- **Curso:** [[cursos/claude-code-architect-bracaioli/CURSO|Claude Code Architect (Bruno Bracaioli)]]
- **Módulo:** `02. Gravações de Calls e Lives`
- **Duração:** `78.5 min` | **Tamanho do Arquivo Original:** `990.53 MB`
- **Cérebro de Referência:** [[cerebros_referencias/Bruno_Bracaioli/PERFIL_E_FRAMEWORKS|Dossiê Bruno Bracaioli]]
- **Voltar ao Índice:** [[cursos/claude-code-architect-bracaioli/00_INDICE_CLAUDE_CODE_ARCHITECT|Índice de Aulas]]

---

## ⏱️ Transcrição Detalhada com Carimbos de Tempo

[00:00 - 00:13] ele também pode utilizar uma skill personalizada. O hook ele fica em settings ou dentro do diretório.cloud.hooks
[00:13 - 00:23] porque lá no hook você referencia ou se for simples você pode colocar, mas você pode também criar uma dentro lá da pasta do diretório hooks
[00:23 - 00:32] e aí referenciar o caminho dentro dos settings. Ele é runtime, então ele executa aquilo que está ali dentro
[00:32 - 00:41] seu comando simples e automação determinística. Ele sempre vai executar daquela forma para você, igual eu falei
[00:41 - 00:51] para ele se lembrar de salvar, editar um documento ou alguma coisa assim. Aqui também geralmente a galera usa bastante
[00:51 - 01:02] para impedir ações destrutivas. Então, digamos que você já colocou lá o AllowList e também o...
[01:02 - 01:09] esqueci lá o outro nome, Danny. O Danny sempre vai ter prioridade do AllowList, só que se você coloca lá
[01:09 - 01:17] você colocou aí por algum motivo, você esqueceu de colocar, enfim. E aí ele vai tentar executar uma limpeza no banco de dados.
[01:18 - 01:27] você coloca um hook que ele vai bloquear qualquer tipo de ações que sejam de determinado tipo ou de que acesse em determinado diretório
[01:27 - 01:29] é uma medida de segurança muito boa
[01:29 - 01:38] ou você... esse é o posto... não, pré-tools, ou você pode colocar um outro pré-tools de evitar que ele acesse o env, que é o arquivo de credencial.
[01:38 - 01:47] então, você tem várias aplicações para isso. E o MCP Server, ele é um...
[01:47 - 01:56] um pouco simples de colocar. O MCP... o MCP Server, ele é o Model Contest Protocol.
[01:56 - 02:02] Você tem dois tipos, eu até já falei no treinamento, que ele é o MCP Client, que é o que fica no Cloud Code.
[02:02 - 02:09] e o MCP Server, que é um servidor da empresa, né, da pessoa que criou aquela aplicação.
[02:09 - 02:18] E basicamente, ele é como se fosse um tradutor da API que a pessoa lá criou, a empresa externa, para o Cloud.
[02:18 - 02:25] Então, Cloud Code e Cloud AI, Cloud Cowork, ele funciona como um tradutor universal.
[02:25 - 02:28] A Antropic foi gênia quando criou isso.
[02:30 - 02:39] E aí, Subagent, que a gente já falou, é um especialista que o Cloud contrata para executar uma tarefa específica.
[02:39 - 02:48] ele é um consultor que o Cloud pode utilizar, e principalmente, como eu falei, para você...
[02:48 - 02:55] para você... quando você quer que algo seja executado, que o como ele conseguiu não importa.
[02:55 - 02:58] O que importa para você é o resultado final.
[02:58 - 03:02] Então, não importa quais sites ele navegou para conseguir informação.
[03:02 - 03:05] Importa qual informação ele conseguiu, certo?
[03:05 - 03:07] É só essa para você entender.
[03:07 - 03:09] Essa que é o contexto mais simples.
[03:09 - 03:15] Então, você pode criar Code Reviewer, Security Auditor, Web Research.
[03:15 - 03:21] Por que que é muito importante você lá, você vai criar... você quer que o Cloud...
[03:21 - 03:22] Isso aí é clássico.
[03:22 - 03:25] Você criou... fez o Cloud criar um código.
[03:25 - 03:29] E aí você pede para ele: cria um teste para a gente validar.
[03:29 - 03:33] É óbvio que o teste que ele criar vai passar.
[03:33 - 03:37] Porque ele mesmo desenvolveu aquele... aquele projeto.
[03:37 - 03:39] Então, ele... aquele código.
[03:39 - 03:45] Então, ele vai criar um código de teste feito para aprovar o código que ele mesmo criou.
[03:45 - 03:48] Então, esse é o que acontece mais.
[03:48 - 03:51] Aí você sobe para a produção e lá trava.
[03:51 - 03:56] Então, isso a gente fala mais em Spec Driving Development, né?
[03:56 - 04:00] Que é você sempre criar o teste antes do código.
[04:00 - 04:01] Tá?
[04:01 - 04:03] Então, cria o teste antes de gerar o código.
[04:03 - 04:04] E aí...
[04:04 - 04:05] Mas você...
[04:05 - 04:11] Digamos que você lá usou o Cloud da sessão para gerar lá o arquivo.
[04:11 - 04:14] E aí você usa o...
[04:14 - 04:15] Fala para o Cloud.
[04:15 - 04:16] Ou você usa o comando, né?
[04:16 - 04:17] Barra Code Reviewer.
[04:17 - 04:18] E dá uma instrução.
[04:18 - 04:19] Avalie esse...
[04:19 - 04:21] Teste esse código para saber se está funcionando.
[04:21 - 04:25] Ele, como tem o contexto limpo por natureza, que é o Sub-Agent.
[04:25 - 04:27] Ele vai lá e vai testar o código.
[04:27 - 04:28] Vai até criar.
[04:28 - 04:29] Se você der permissão, né?
[04:29 - 04:31] De write e tal.
[04:31 - 04:35] Ele vai escrever o código de teste e vai fazer o teste para você.
[04:35 - 04:40] Então, esse é um exemplo de aplicação também muito utilizado em segurança.
[04:40 - 04:41] Sabe?
[04:41 - 04:42] Circuit.
[04:42 - 04:43] E teste de qualidade também.
[04:43 - 04:44] QA.
[04:44 - 04:52] Skill é uma receita, uma super habilidade que você dá para o Cloud executar algo sob demanda.
[04:52 - 04:54] Então, imagina que você...
[04:54 - 04:55] Sei lá.
[04:55 - 04:56] Você está...
[04:56 - 04:57] Você tem um...
[04:57 - 05:00] Você tem um padrão de escrita de código.
[05:00 - 05:03] E aí, você quer que esse padrão...
[05:03 - 05:10] Só que esse padrão de escrita de código, ele é específico para arquivos HTML.
[05:10 - 05:11] Certo?
[05:11 - 05:15] Se você, pô, está gerando lá o monolítico que a gente estava falando.
[05:15 - 05:16] E ele cria um projeto.
[05:16 - 05:18] Dentro do projeto, você tem HTML.
[05:18 - 05:22] Você tem lá arquivo JavaScript.
[05:22 - 05:26] Você tem, às vezes, seu back-end, você vai pôr Python.
[05:26 - 05:28] Ou vai fazer um projeto full-type script.
[05:28 - 05:29] Enfim.
[05:29 - 05:32] Você tem várias outras linguagens ali.
[05:32 - 05:46] E aí, se você coloca essa instrução dentro do seu Cloud MD, ele vai toda vez carregar um padrão de desenvolvimento de códigos de HTML, quando ele estiver criando um código Python.
[05:46 - 05:49] Então, isso vai poluir e é inútil.
[05:49 - 05:52] Você vai estar gastando dinheiro à toa de token, né?
[05:52 - 05:53] Porque está ocupando contexto.
[05:53 - 05:59] Então, você extrai essa informação e bota lá na skill, que é o padrão de desenvolvimento HTML.
[05:59 - 06:06] Na skill, você coloca como desenvolver padrão de código HTML.
[06:06 - 06:11] Na descrição, sempre utilize antes de escrever um código HTML.
[06:11 - 06:12] Pronto.
[06:12 - 06:21] Quando escrever um código HTML e verificar, ele vai ver que existe a skill, vai ver a descrição e vai falar: "Opa, preciso ativar essa skill para ver qual é o padrão".
[06:21 - 06:25] E aí, sim, ele vai entender o que fazer e vai utilizar.
[06:25 - 06:30] Então, a skill é algo específico que seja utilizado sob demanda.
[06:30 - 06:31] Beleza?
[06:31 - 06:33] Alguma dúvida até aqui?
[06:37 - 06:38] Não, não.
[06:38 - 06:40] É mais revisão para mim.
[06:40 - 06:41] A galera está aprendendo.
[06:41 - 06:42] Acho que é de boa.
[06:42 - 06:43] Beleza.
[06:45 - 06:47] Então, vocês estão ouvindo aí, mano?
[06:47 - 06:48] Vocês estão vivos?
[06:49 - 06:50] Ouvidos?
[06:50 - 06:51] Estão demais.
[06:51 - 06:52] Ah, bem.
[06:54 - 06:55] É.
[06:55 - 06:58] Está gostoso de te ouvir, pô.
[06:58 - 07:00] Vamos saber, né, mano?
[07:00 - 07:01] Foi o que eu falei.
[07:01 - 07:03] Só o João e o Renato responderam.
[07:03 - 07:05] Pô, os caras saíram, deixou...
[07:05 - 07:06] Tá ligado?
[07:06 - 07:07] Deixou o bagulho aí ligado.
[07:07 - 07:09] A gente não pode tirar o seu foco, não.
[07:09 - 07:11] Tem que deixar se apresentar depois.
[07:11 - 07:12] Não, mano, aqui.
[07:12 - 07:15] Se não ficar falando muito, velho, a garganta vai pro saco, mano.
[07:15 - 07:16] Já está quase indo, velho.
[07:16 - 07:17] Já está...
[07:17 - 07:18] Já está quase indo, velho.
[07:18 - 07:20] Já está quase indo aqui.
[07:20 - 07:22] Ô, Bruno, deixa eu ver...
[07:22 - 07:24] Se eu estou cometendo um acabatista, aliás.
[07:24 - 07:26] Eu estou cometendo um mote.
[07:26 - 07:31] Eu ainda não estou usando ali o caô, que eu estou fazendo tudo pelo terminal.
[07:31 - 07:36] É vantagem de usar lá pelo aplicativo desktop ou ali no terminal é melhor pra usar?
[07:36 - 07:37] Terminal é muito melhor.
[07:37 - 07:38] Muito melhor.
[07:38 - 07:40] Se você tem o hábito de usar pelo terminal e...
[07:40 - 07:42] Pô, que o terminal é mais difícil, né?
[07:42 - 07:47] Tem uma curva de aprendizado que é mais complicada.
[07:47 - 07:51] Mas se você já tem o hábito e consegue, o melhor é usar o terminal.
[07:51 - 07:52] Muito bom.
[07:52 - 07:59] Vou ficar vendo um...
[07:59 - 08:01] Nossa, peraí aqui.
[08:01 - 08:03] Tá uma...
[08:04 - 08:06] Só mostrar aqui depois.
[08:08 - 08:09] Alguém tem outra dúvida?
[08:09 - 08:15] A frase que o povo fala lá do Zé, como é que é?
[08:15 - 08:16] Combate...
[08:16 - 08:19] Ensino fácil, combate difícil, esqueci.
[08:19 - 08:20] É combate fácil.
[08:20 - 08:21] Treinamento...
[08:21 - 08:23] Treinamento difícil, combate fácil.
[08:23 - 08:24] É, treinamento difícil.
[08:24 - 08:25] Exatamente.
[08:25 - 08:26] Vou mostrar aqui, ó.
[08:26 - 08:33] Estamos fazendo uma live de treinamento dos fundamentos de Cloud Code.
[08:33 - 08:39] Para que depois todo mundo esteja na mesma etapa para a gente avançar para conteúdos avançados.
[08:39 - 08:43] Só mostrar aqui que eu estou gravando o Tigle.
[08:44 - 08:46] Manda um salve aí, galera.
[08:46 - 08:48] Salve, bora para cima.
[08:48 - 08:49] É nóis.
[08:51 - 08:52] Então...
[08:52 - 08:53] Beleza.
[08:54 - 08:55] Então vambora, adiantando aqui.
[08:55 - 08:56] Tá gravando?
[08:56 - 08:57] Você tá gravando na aula?
[08:58 - 08:59] Tô gravando no...
[09:00 - 09:01] No OBS?
[09:01 - 09:02] No OBS.
[09:02 - 09:03] Ah, tá.
[09:03 - 09:04] Por ganho.
[09:04 - 09:07] Tanto que eu no Google DMT não vi, né?
[09:07 - 09:09] O túbulo de gravar é...
[09:09 - 09:15] Então, mano, eu não sei se o meu não grava, porque o meu é o plano gratuito desse...
[09:15 - 09:16] Desse...
[09:16 - 09:17] Desse treco.
[09:17 - 09:21] Mas toda vez que eu boto para gravar, parece que eu não tenho permissão para gravar.
[09:21 - 09:23] Ah, tem que ser o Pro mesmo.
[09:23 - 09:24] É.
[09:24 - 09:27] Alguma coisa do Workspace, alguma coisinha que eles fizeram.
[09:28 - 09:29] Vou...
[09:29 - 09:30] Depois eu vou ver isso aí.
[09:32 - 09:33] De...
[09:33 - 09:34] Depois eu vou ver porque...
[09:34 - 09:38] Para mim compensa, porque eu sei que ele tem transcrição automática, bagulha.
[09:38 - 09:40] Você tem o Google Workspace?
[09:40 - 09:41] Tenho.
[09:41 - 09:42] Você tem o Google...
[09:42 - 09:43] Pois é, uso dele.
[09:43 - 09:44] Eu estou usando esse...
[09:44 - 09:45] Ok.
[09:45 - 09:50] Esse e-mail que eu abri, a Live, é o e-mail que tem o Workspace.
[09:50 - 09:54] Ah, então você não fez coisa da liberdade para a conta.
[09:54 - 09:55] Viu?
[09:55 - 09:56] Lá no configuração lá dentro.
[09:56 - 09:59] Você tem que ativar para a conta.
[09:59 - 10:00] Boa.
[10:00 - 10:01] Depois eu vou ver.
[10:02 - 10:03] Então...
[10:03 - 10:03] É.
[10:03 - 10:04] Então...
[10:04 - 10:05] É.
[10:05 - 10:06] Então vamos lá.
[10:06 - 10:07] Deixa eu ver só que pack a gente está aqui.
[10:15 - 10:16] Sei lá.
[10:16 - 10:17] Vamos embora.
[10:18 - 10:19] Então...
[10:20 - 10:21] A gente estava em...
[10:21 - 10:22] Não.
[10:22 - 10:24] A gente estava em skill ou a gente falou de hook?
[10:24 - 10:25] Estava na skill ainda.
[10:25 - 10:26] Tá.
[10:26 - 10:27] Então vamos embora.
[10:27 - 10:28] Agora para a hook.
[10:28 - 10:29] Ah...
[10:29 - 10:30] Vou postar...
[10:30 - 10:31] Depois eu vejo.
[10:31 - 10:31] Então...
[10:31 - 10:32] Hook, que é o que eu falei lá, que ele é determinístico.
[10:32 - 10:33] Então ele...
[10:33 - 10:47] É o que você quer que seja executado sem margem de variação.
[10:47 - 10:48] Tá.
[10:48 - 10:50] Então...
[10:50 - 10:53] Quando a gente trabalha com LLM, ele é muito bom.
[10:53 - 10:57] Só que a LLM, por natureza, ela é...
[10:57 - 10:58] Ela tem variações.
[10:58 - 11:01] Obviamente que você consegue controlar quando é Cloud API.
[11:01 - 11:04] Você consegue controlar ali a...
[11:04 - 11:05] Temperatura, né?
[11:05 - 11:08] Na verdade não consegue mais porque o Opus.
[11:08 - 11:10] O Opus 4.7 tirou a temperatura.
[11:11 - 11:12] Então...
[11:12 - 11:15] Você fica mais complexo de você...
[11:15 - 11:17] Você tem que fazer via prompt, né?
[11:17 - 11:20] E também outras formas usando programação
[11:20 - 11:23] Para tornar a resposta mais determinística.
[11:23 - 11:24] Mas...
[11:24 - 11:25] Você...
[11:26 - 11:30] O problema de uma LLM é que ela tende a variar a resposta dela.
[11:30 - 11:31] Ou, por exemplo...
[11:31 - 11:32] Tem outras formas também de...
[11:32 - 11:37] Você quer que a IA, ela sempre gere a resposta JSON.
[11:37 - 11:38] Tá?
[11:38 - 11:39] Um arquivo estruturado.
[11:39 - 11:41] E aí a IA, ela começa assim:
[11:41 - 11:42] Beleza!
[11:42 - 11:43] Aqui está o arquivo JSON.
[11:43 - 11:44] Tipo...
[11:44 - 11:44] Esse...
[11:44 - 11:45] Beleza!
[11:45 - 11:46] Aqui está o arquivo JSON.
[11:46 - 11:47] Não interessa para a gente.
[11:47 - 11:48] Então...
[11:48 - 11:49] Esse...
[11:49 - 11:50] Esse trechinho do começo.
[11:50 - 11:51] Ele...
[11:51 - 11:52] Acaba...
[11:52 - 11:54] Muitas das vezes você coloca ele dentro de uma aplicação.
[11:54 - 11:56] Ele quebra a aplicação.
[11:56 - 11:58] Porque a IA decidiu falar.
[11:58 - 12:02] Então, existem formas de você conseguir...
[12:02 - 12:04] De você conseguir utilizar.
[12:04 - 12:09] Que se eu não me engano, no Cloud API chama...
[12:10 - 12:11] Start...
[12:12 - 12:13] Pô, Start...
[12:13 - 12:14] Eu não lembro.
[12:14 - 12:15] Depois eu pego lá o nome.
[12:15 - 12:16] Eu mando para vocês.
[12:16 - 12:17] Mas é uma...
[12:17 - 12:20] Que eu acho que o Opus também tirou.
[12:20 - 12:25] Os caras criam um modelo mais inteligente e tira os negócios top que a gente usava.
[12:25 - 12:27] Que ele...
[12:27 - 12:29] Ele é uma expressão que você bota.
[12:29 - 12:34] Que a resposta dele, não importa o que ele começar a falar.
[12:34 - 12:41] Vai sempre cortar e vai começar do JSON, três tracinhos, que é o formato do arquivo.
[12:41 - 12:42] Entendeu?
[12:42 - 12:46] Então, isso garante que a resposta sempre seja correta.
[12:46 - 12:54] E uma forma de você fazer isso dentro do Cloud Code, que não é Cloud API, é você utilizando o hook.
[12:54 - 12:56] Então, ele é um alarme automático da cozinha.
[12:56 - 13:01] Toda vez que abrir a geladeira do evento da luz, ele acende a ação.
[13:01 - 13:02] Ah, ele colocou exemplo.
[13:02 - 13:04] Se abre a geladeira, acende a luz da geladeira, certo?
[13:04 - 13:06] Você não pediu para acender a luz da geladeira.
[13:06 - 13:07] Ele sempre é executado.
[13:07 - 13:08] Então, é a mesma coisa.
[13:08 - 13:09] Sempre que você...
[13:09 - 13:16] Se você cria um hook, ele sempre vai executar antes ou depois do Cloud fazer algo.
[13:16 - 13:18] Então, nesse...
[13:18 - 13:21] Por exemplo, você pode colocar um hook de lembrete para...
[13:21 - 13:22] Para, ó...
[13:22 - 13:23] Não...
[13:23 - 13:24] Sempre...
[13:24 - 13:25] Comece direto no código.
[13:25 - 13:27] É só um exemplo, tá?
[13:27 - 13:28] Existem formas melhores de fazer isso.
[13:28 - 13:31] Mas, isso vai lembrar o Cloud de, pô...
[13:31 - 13:33] Antes de eu escrever, eu preciso só gerar o código.
[13:33 - 13:34] É a mesma coisa.
[13:34 - 13:36] Então, a...
[13:36 - 13:38] E, mais geralmente, você utiliza ele para...
[13:38 - 13:39] Aqui.
[13:39 - 13:41] Rodar linter após edição.
[13:41 - 13:42] Isso aqui é...
[13:42 - 13:43] Por exemplo, rodou um código.
[13:43 - 13:44] Ele desenvolveu um código.
[13:44 - 13:50] E, aí, você quer conferir a gramática, conferir a sintaxe, se está correto.
[13:50 - 13:57] Então, toda vez que ele gera, você cria um hook que ele vai validar se aquele código está certo.
[13:57 - 13:58] Bloque...
[13:58 - 14:08] Você consegue bloquear o rm - rf, que é para impedir que ele apague arquivos de forma definitiva, enfim.
[14:08 - 14:11] E log de auditoria de tudo.
[14:11 - 14:13] Também você pode utilizar para gerar log.
[14:13 - 14:15] Então, isso também é muito útil.
[14:15 - 14:19] Existem outras formas, mas é um exemplo de aplicação aqui que ele colocou.
[14:19 - 14:20] Beleza.
[14:20 - 14:22] Então, alguma dúvida sobre hook?
[14:22 - 14:23] Esse é um...
[14:23 - 14:25] O hook, ele é algo que eu...
[14:25 - 14:26] É melhor você...
[14:26 - 14:27] Sei lá.
[14:27 - 14:30] Começa primeiro com sub-endence e skills.
[14:30 - 14:32] Que são os mais ali que...
[14:32 - 14:35] Pô, se você dominar isso, você vai estar bastante à frente.
[14:35 - 14:38] E, aí, depois começa a ir para hooks.
[14:38 - 14:43] Porque envolve programação mais pesada, digamos assim.
[14:43 - 14:44] Você tem que...
[14:44 - 14:45] É...
[14:45 - 14:47] Mas você pode usar o cloud para criar para você.
[14:47 - 14:49] Você só tem que saber exatamente o que você quer que faça.
[14:49 - 14:53] Porque ele vai executar toda vez antes ou depois da ação do cloud.
[14:53 - 14:55] Então, tem que estar bem certinho.
[14:55 - 14:57] Alguma dúvida em hooks?
[15:00 - 15:01] Então, aqui...
[15:01 - 15:02] MCP...
[15:04 - 15:06] MCP Model Contest Protocol.
[15:06 - 15:08] Que é o que a gente já falou.
[15:08 - 15:10] Como dar ao cloud habilidades novas externas.
[15:10 - 15:12] E isso foi o que a Antropic criou.
[15:12 - 15:14] Que ela simplesmente soltou para o mundo.
[15:14 - 15:16] Todas as IAs agora estão utilizando.
[15:16 - 15:22] Que é o modelo de comunicação entre sistemas padronizados para a IA.
[15:22 - 15:24] Então, é um grande tradutor.
[15:24 - 15:26] A IA falou o idioma A.
[15:26 - 15:27] O mundo...
[15:27 - 15:29] O GitHub falava B.
[15:30 - 15:32] O Google falava C.
[15:32 - 15:34] Cada um falava de um jeito diferente.
[15:34 - 15:38] O Model Contest Protocol é um tradutor universal para o cloud.
[15:38 - 15:39] Para o cloud.
[15:39 - 15:41] Então, ele criou lá um padrão e falou assim:
[15:41 - 15:42] "Ó, GitHub.
[15:42 - 15:47] Se você quiser criar, enviar alguma coisa para o cloud, utilize esse padrão."
[15:47 - 15:48] Então, ele criou esse padrão.
[15:48 - 15:49] E qual que é a diferença?
[15:50 - 15:52] Por que ele é tão top?
[15:52 - 15:53] Para o cloud, né?
[15:53 - 15:54] Para a gente...
[15:54 - 15:55] Enfim, depende.
[15:55 - 15:59] Mas, quando você vai desenvolver um projeto, você vai utilizar o cloud API.
[15:59 - 16:02] Você vai utilizar a API do Google ou qualquer coisa.
[16:02 - 16:05] O Google, ocasionalmente, ele vai mudar a API.
[16:05 - 16:06] Então, ou o Facebook.
[16:06 - 16:08] É um exemplo que toda vez acontece.
[16:08 - 16:11] O Facebook do Instagram está na versão 25.
[16:11 - 16:15] Significa que a versão 24, 23, 22, foi alterada.
[16:15 - 16:16] Não existe mais.
[16:16 - 16:17] A versão agora é a 25.
[16:17 - 16:22] E nessa aí, nessas alterações, pode acontecer de uma função for descontinuada.
[16:22 - 16:26] Mudou a gramática, mudou alguma coisa, o termo.
[16:26 - 16:31] E aí, se você não ficar atento a isso, quebra a sua aplicação.
[16:31 - 16:34] Com o MCP, quem é responsável...
[16:34 - 16:41] E nesse contexto que eu falei, você é o responsável por manter a manutenção daquela API.
[16:41 - 16:47] Quando você utiliza o MCP, o responsável de manter atualizado é a própria empresa.
[16:47 - 16:49] Entendeu a diferença?
[16:49 - 16:55] O GitHub, se ele mudar alguma coisa, ele que vai mudar o MCP Server dele.
[16:55 - 16:59] O MCP Client continua igual.
[16:59 - 17:05] O que vai ser alterado é o MCP Server, que é o que a própria GitHub vai ter que alterar.
[17:05 - 17:11] Então, é só a responsabilidade de manutenção foi para a empresa, não mais para o usuário.
[17:11 - 17:15] Então, essa é uma explicação.
[17:15 - 17:20] Então, quando usar cada um.
[17:20 - 17:22] A pergunta que decide o que eu quero.
[17:22 - 17:26] Então, eu quero um agente especializado para algum tipo de trabalho.
[17:26 - 17:27] Sub-agent.
[17:27 - 17:30] Um processo ativado contextualmente.
[17:30 - 17:31] Uma habilidade.
[17:31 - 17:32] Uma descrição.
[17:32 - 17:37] Uma capacidade de executar algo que não acontece sempre.
[17:37 - 17:38] Que é pontual.
[17:38 - 17:39] Skill.
[17:39 - 17:42] Garantia de que algo sempre rode.
[17:42 - 17:43] Hook.
[17:43 - 17:45] Integração com sistema externo.
[17:45 - 17:46] MCP.
[17:46 - 17:49] Memória com texto sempre presente no projeto.
[17:49 - 17:50] Cloud MD.
[17:50 - 17:51] Beleza?
[17:51 - 17:54] Esse aqui é o core do Cloud Code.
[17:54 - 18:00] Entender isso aqui, você já está na frente de a maior parte das pessoas.
[18:00 - 18:01] Alguma dúvida aqui?
[18:01 - 18:02] Não, não.
[18:02 - 18:07] De boa, de boa.
[18:07 - 18:08] Eu vou sair.
[18:08 - 18:09] Valeu.
[18:10 - 18:11] Você vai sair?
[18:11 - 18:12] Um abraço.
[18:15 - 18:16] Valeu.
[18:16 - 18:17] Fica com Deus.
[18:17 - 18:19] E aí, como tudo se conecta.
[18:19 - 18:20] Cloud principal.
[18:20 - 18:22] Aí tem dentro...
[18:22 - 18:23] Aqui do...
[18:23 - 18:26] O Cloud principal, ele sempre vai ler o Cloud MD.
[18:26 - 18:29] E ele vai receber a...
[18:29 - 18:32] Lembra que quando eu estava criando o João?
[18:32 - 18:33] Estava aqui.
[18:33 - 18:34] Aqui...
[18:34 - 18:35] Deixa eu ver.
[18:35 - 18:37] Vou fazer um cd aqui.
[18:37 - 18:38] Deixa eu ver.
[18:38 - 18:39] .cloud.
[18:42 - 18:43] Ls.
[18:45 - 18:51] Que não tem nada nesse Cloud aqui.
[18:51 - 18:52] Só tem.
[18:52 - 18:54] Então, se eu fizer um mkdir.
[18:54 - 18:56] Estou dentro do Cloud.
[18:57 - 18:58] Vou criar o diretório.
[19:02 - 19:03] Skills.
[19:05 - 19:06] E vou...
[19:07 - 19:08] Aqui...
[19:08 - 19:10] De novo o mk.
[19:12 - 19:14] mkdir.
[19:16 - 19:17] João.
[19:19 - 19:20] Aí...
[19:20 - 19:22] Depois eu posso meter um...
[19:22 - 19:23] Nano.
[19:25 - 19:26] Skills.
[19:28 - 19:29] João.
[19:32 - 19:33] Nano João.
[19:33 - 19:34] Barra...
[19:34 - 19:35] E vou dar o nome de...
[19:35 - 19:36] Skill.
[19:38 - 19:39] .md.
[19:39 - 19:40] Beleza?
[19:40 - 19:41] Criou aqui.
[19:41 - 19:42] Esse 1, 2, 3.
[19:42 - 19:43] 1, 2, 3.
[19:46 - 19:47] 1, 2, 3.
[19:48 - 19:49] Name.
[19:49 - 19:50] E Description.
[19:52 - 19:53] Ele sempre é enviado.
[19:54 - 19:55] Sempre é enviado.
[19:56 - 19:57] Tanto aqui quanto aqui.
[19:57 - 19:59] Em todas as requisições.
[19:59 - 20:00] Junto com o Cloud MD.
[20:01 - 20:02] Então, a descrição.
[20:03 - 20:04] E o nome.
[20:05 - 20:06] Do sub-agent.
[20:06 - 20:07] E da skill.
[20:07 - 20:08] Sempre é enviada junto.
[20:08 - 20:09] O que tiver antes.
[20:09 - 20:10] Isso aqui é enviado junto.
[20:10 - 20:11] Todas as requisições.
[20:11 - 20:13] Então, se você tiver 30 skills.
[20:13 - 20:17] Isso aqui vai ser enviado das 30 skills em todo o Cloud MD.
[20:17 - 20:18] Se tiver 500.
[20:18 - 20:19] A mesma coisa.
[20:19 - 20:22] A descrição e o nome de cada uma vai ser enviada.
[20:22 - 20:24] Quanto mais vai poluir o contexto.
[20:24 - 20:25] Se não tiver...
[20:25 - 20:31] Então, sempre tem apenas os sub-agents e as skills que você de fato vai usar naquele projeto.
[20:31 - 20:38] E lembrando que isso vai somar com as skills que você criar na raiz lá do Cloud.
[20:38 - 20:40] Que a gente já tinha mostrado.
[20:40 - 20:41] Que é aqui.
[20:42 - 20:43] WSL.
[20:43 - 20:44] Vamos lá.
[20:44 - 20:45] Cd.
[20:45 - 20:46] Cd.
[20:50 - 20:51] Cd.
[20:54 - 20:59] Na verdade, é cd.cloud.ls.
[20:59 - 21:05] Então, tudo que você criar aqui vai juntar com o que você criar aqui e aí vai enviar junto.
[21:05 - 21:07] Por isso, às vezes, você vai estar com a memória gigante lá.
[21:07 - 21:09] E você fala: "Pô, o projeto está vazio".
[21:09 - 21:13] Mas é que está concatenando as duas memórias.
[21:13 - 21:15] Então, ok.
[21:16 - 21:18] E o hook, que a gente já falou, é o MCP.
[21:18 - 21:19] Certo?
[21:19 - 21:25] Hook intercepta eventos e o MCP conecta com coisas externas.
[21:25 - 21:26] Aí, aqui é só...
[21:26 - 21:27] Aqui começa, galera.
[21:27 - 21:29] Só um pouco de pitch de venda, tá?
[21:29 - 21:33] Porque, como eu falei, isso aqui eu coloquei para mostrar...
[21:33 - 21:36] Para utilizar, talvez, fazer isso semanalmente.
[21:36 - 21:38] Mas a minha garganta vai para o saco, né?
[21:38 - 21:39] Mas enfim.
[21:39 - 21:40] Talvez fazer isso semanalmente.
[21:40 - 21:43] Então, aqui são alguns casos que eu utilizo.
[21:43 - 21:47] O CEE é o Content Intelligence Engine.
[21:47 - 21:50] Não é o nome oficial do projeto do cliente, tá?
[21:50 - 21:52] Mas é o nome que eu dei.
[21:52 - 21:54] Então, eu sempre batizo os meus projetos.
[21:54 - 21:57] Então, o Content Intelligence Engine.
[21:57 - 22:02] Basicamente, ele é uma plataforma gigante de orquestração, de tráfego,
[22:02 - 22:08] criação de blog, criação de campanha, criação de conta de campanha no Facebook,
[22:08 - 22:14] campanhas lá do Google Ads, mineração de palavra-chave, benchmarking de o que está em alta.
[22:14 - 22:17] Uma penca de coisa esse projeto aqui.
[22:17 - 22:18] Eu peguei...
[22:18 - 22:19] Eu peguei...
[22:19 - 22:21] Da metade em diante eu usei o Cloud Code.
[22:21 - 22:23] Antes eu fiz na unha.
[22:23 - 22:24] E utilizando o Cloud...
[22:24 - 22:27] O Cloud AI como ali suporte.
[22:27 - 22:29] Mas hoje em dia é muito mais fácil.
[22:29 - 22:30] Nossa!
[22:30 - 22:33] Muito mais fácil usar o Cloud...
[22:33 - 22:35] O Cloud Code.
[22:35 - 22:36] O Astros.
[22:36 - 22:39] Quem conhece o exército aí vai saber.
[22:39 - 22:46] O Astros, ele é um caminhão de guerra do exército que o Brasil exporta para o mundo inteiro.
[22:46 - 22:52] Não sei se vocês já viram na guerra, aquele caminhão que parece que está com a caçamba levantada,
[22:52 - 22:54] numa porrada de míssel.
[22:54 - 22:55] Aquilo lá...
[22:55 - 22:58] A maior parte deles é brasileiro.
[22:58 - 22:59] É feito no Brasil.
[22:59 - 23:00] É o Astros.
[23:00 - 23:01] E aí...
[23:01 - 23:02] Esse...
[23:02 - 23:06] Eu batizei de Astros em homenagem a esse armamento.
[23:06 - 23:08] Que ele é orquestração...
[23:08 - 23:13] Na verdade ele botou a orquestração, mas ele nasceu como disparo em massa de templates de WhatsApp.
[23:13 - 23:14] Então...
[23:14 - 23:15] Imagina...
[23:15 - 23:16] Você tem lá...
[23:16 - 23:19] Isso é uma dor de muitos infroprodutores gigantes.
[23:19 - 23:23] O cara ele tem 70 mil leads na base dele.
[23:23 - 23:28] Só que ele vai tentar utilizar a disparo de WhatsApp de plataforma normal.
[23:28 - 23:29] E...
[23:29 - 23:30] Pô...
[23:30 - 23:31] Cai número.
[23:31 - 23:32] Perde número.
[23:32 - 23:33] Dá...
[23:33 - 23:34] Dá um BO gigante.
[23:34 - 23:35] Ele não consegue se comunicar com a base.
[23:35 - 23:36] Então...
[23:36 - 23:38] O Astros é uma ferramenta específica para isso.
[23:38 - 23:39] Que eu desenvolvi.
[23:39 - 23:41] E ele consegue disparar 10 mil lá.
[23:41 - 23:42] Se o número permitir.
[23:42 - 23:44] Porque cada número tem...
[23:44 - 23:45] Tem um limite.
[23:45 - 23:47] Você consegue orquestrar números.
[23:47 - 23:48] Então você tem 10 números.
[23:48 - 23:49] Cada um.
[23:49 - 23:50] Com 2 mil.
[23:50 - 23:51] Que é o que a meta...
[23:51 - 23:54] Você com um novo número começa ali em 2 mil disparo por dia.
[23:54 - 23:55] Ele vai...
[23:55 - 23:56] Pô...
[23:56 - 23:57] Você consegue dividir.
[23:57 - 23:58] Eu quero esse...
[23:58 - 23:59] Eu quero disparar 100 mil.
[23:59 - 24:00] Dividido em 10 números.
[24:00 - 24:02] Então ele vai disparando.
[24:02 - 24:03] Estou orquestrando.
[24:03 - 24:04] Então é uma homenagem ao Astros.
[24:04 - 24:05] É o Astros.
[24:05 - 24:06] Porque é aquele lance dos foguetes.
[24:06 - 24:08] Mesma parada.
[24:08 - 24:09] Então...
[24:09 - 24:11] Ultron Chat AI.
[24:11 - 24:14] Que é um projeto novo que eu lancei.
[24:14 - 24:18] Ele usa uma tecnologia semelhante ao do Astros.
[24:18 - 24:20] Mas um pouco mais simples.
[24:20 - 24:21] Então...
[24:21 - 24:23] Isso aqui já está disponível para assinatura.
[24:23 - 24:24] Inclusive.
[24:24 - 24:25] Eu só não estou divulgando ainda.
[24:25 - 24:27] Vou consertar uns bugginhos lá.
[24:27 - 24:28] E...
[24:28 - 24:29] A ideia é...
[24:29 - 24:31] Eu uso todos os dias em automação de DM.
[24:31 - 24:32] Então todas...
[24:32 - 24:33] Talvez você já tenha visto lá.
[24:33 - 24:34] Mandando documento.
[24:34 - 24:35] Comenta tal coisa.
[24:35 - 24:36] Não sei o que.
[24:36 - 24:38] Eu uso só esse Ultron Chat.
[24:38 - 24:39] Eu não uso ManyChat nem nada.
[24:39 - 24:40] Então...
[24:40 - 24:42] Eu uso a minha própria aplicação que eu criei.
[24:42 - 24:43] E...
[24:43 - 24:45] Ele já tem integração também com Messenger.
[24:45 - 24:46] E WhatsApp.
[24:46 - 24:47] Com o IA também lá.
[24:47 - 24:49] Porque se você mandar uma mensagem agora no meu Instagram.
[24:49 - 24:50] Que vai responder a IA.
[24:50 - 24:51] Não é eu.
[24:51 - 24:52] Entendeu?
[24:52 - 24:54] Então ele também já está rodando.
[24:54 - 24:55] E também...
[24:55 - 24:57] Esse aqui 100% Cloud Code.
[24:57 - 24:58] Com...
[24:58 - 24:59] Utilizando o Cloud Code.
[24:59 - 25:00] E eu achando que você era a maior gente boa.
[25:00 - 25:00] Eu falei...
[25:00 - 25:02] Esse cara responde toda hora que a gente fala com ele.
[25:06 - 25:07] E aí...
[25:07 - 25:08] Ah...
[25:08 - 25:09] Eu tenho que ajustar o prompt dela inclusive.
[25:09 - 25:10] Porque...
[25:10 - 25:11] Por causa do lançamento lá que eu fiz.
[25:11 - 25:13] Agora ela puxa sempre para o lançamento.
[25:13 - 25:14] Então você mandar um oi lá para falar.
[25:14 - 25:15] E aí?
[25:15 - 25:16] Como é que você está?
[25:16 - 25:17] Tudo bem?
[25:17 - 25:18] Já ouviu falar do Cloud Code?
[25:18 - 25:20] Aí eu vou ajustar para ficar normal de novo.
[25:20 - 25:22] Fingir que é eu.
[25:22 - 25:23] Aí...
[25:23 - 25:24] Beleza.
[25:24 - 25:26] Mas esse é o Ultronchat.
[25:26 - 25:27] O Gitmon.
[25:27 - 25:28] Que é um...
[25:28 - 25:29] Eu já falei dele.
[25:29 - 25:31] É um projeto que ele...
[25:31 - 25:32] Pô...
[25:32 - 25:34] Até depois eu vou abrir aqui para vocês verem.
[25:34 - 25:38] Ele é um projeto onde a minha estratégia é juntar um monte de usuário.
[25:38 - 25:39] É de graça.
[25:39 - 25:40] Qualquer pessoa pode acessar.
[25:40 - 25:44] É juntar um monte de usuário com acesso ao GitHub.
[25:44 - 25:47] Juntar lá uns 50 mil, 70 mil usuários.
[25:47 - 25:48] E...
[25:48 - 25:50] Não estou rodando anúncio nem nada.
[25:50 - 25:52] E depois vender isso aqui por...
[25:52 - 25:53] Sei lá.
[25:53 - 25:54] 2 milhões de dólares.
[25:54 - 25:55] E isso vale.
[25:55 - 25:57] É uma estratégia de exit válida.
[25:57 - 25:58] Você...
[25:58 - 25:59] Por quê?
[25:59 - 26:00] Ele conecta ao GitHub.
[26:00 - 26:03] E ele colecta todos os dados dos usuários.
[26:03 - 26:04] Do GitHub.
[26:04 - 26:06] E aí qual que é o lance?
[26:06 - 26:07] É uma gamificação.
[26:07 - 26:08] Então aqui...
[26:08 - 26:10] Deixa eu pegar aqui.
[26:10 - 26:12] Gitmon.io.
[26:12 - 26:15] Aqui atualmente está com 533 usuários.
[26:15 - 26:16] Mas pô...
[26:16 - 26:17] Totalmente orgânico.
[26:17 - 26:19] E a galeta todo dia sobe.
[26:19 - 26:21] Então a ideia é...
[26:21 - 26:22] Um dia...
[26:22 - 26:23] Até falei para o João uma vez.
[26:23 - 26:24] A minha ideia é...
[26:24 - 26:25] Vai aumentando lá.
[26:25 - 26:26] Degrauzinho, degrauzinho.
[26:26 - 26:27] Subindo.
[26:27 - 26:29] Um dia um ideano qualquer vai gravar lá.
[26:29 - 26:30] Mostrando que achou legal.
[26:30 - 26:31] E pronto.
[26:31 - 26:32] Dá um boom.
[26:32 - 26:33] Entendeu?
[26:33 - 26:35] A ideia é fazer isso.
[26:35 - 26:36] Aí...
[26:36 - 26:38] Deixa eu ver se essa conta aqui está logada.
[26:38 - 26:39] Eu vou abrir só o meu outro navegador.
[26:39 - 26:42] Porque aqui vai ter que fazer a verificação.
[26:43 - 26:44] Mas...
[26:44 - 26:45] Pegar aqui...
[26:47 - 26:49] Que ele já vai carregar.
[26:49 - 26:50] Então...
[26:50 - 26:51] Qual que é a ideia aqui?
[26:51 - 26:53] Deixa eu ver se tem algum para simcar.
[26:55 - 26:56] Ó...
[26:56 - 26:57] Ele puxou aqui ó.
[26:57 - 26:58] Aumentou meu XP.
[26:58 - 27:00] Aumentou a vida do meu Gitmon.
[27:00 - 27:01] E...
[27:01 - 27:02] Beleza.
[27:02 - 27:03] O que aconteceu aqui?
[27:03 - 27:05] Ele puxou dados de uso.
[27:05 - 27:07] Lá do analytics da pessoa.
[27:07 - 27:08] Então...
[27:08 - 27:10] Isso aqui são dados de todos os...
[27:10 - 27:12] Que que a pessoa está fazendo.
[27:12 - 27:13] Todos os códigos.
[27:13 - 27:16] E aí a pessoa usa isso aqui.
[27:16 - 27:17] Ela...
[27:17 - 27:18] Ela mesma...
[27:18 - 27:19] Ela de...
[27:19 - 27:20] Porque ela mesmo querer.
[27:20 - 27:23] Ela vincula para alimentar o Gitmon dela.
[27:23 - 27:24] E isso...
[27:24 - 27:25] Coleta dados.
[27:25 - 27:26] Então...
[27:26 - 27:28] Eu vou coletando dados de uso.
[27:28 - 27:29] Quais código.
[27:29 - 27:31] Quais linguagens que a pessoa mais usa.
[27:31 - 27:32] É...
[27:32 - 27:33] Sei lá.
[27:33 - 27:35] Qual o horário que ela coda.
[27:35 - 27:36] Qual a...
[27:36 - 27:37] A frequência que ela faz.
[27:37 - 27:38] Não sei o que.
[27:38 - 27:39] Taranã.
[27:39 - 27:40] E...
[27:40 - 27:41] Eu vou coletando esses dados.
[27:41 - 27:42] Ixi...
[27:42 - 27:44] Vai chegar um momento que eu vou chegar para as empresas e falar assim ó...
[27:44 - 27:45] Eu tenho...
[27:45 - 27:46] Pô...
[27:46 - 27:49] Toneladas de dados aqui referente a sua audiência.
[27:49 - 27:50] Barará...
[27:50 - 27:51] Não sei o que.
[27:51 - 27:52] É um estudo gigante.
[27:52 - 27:53] Que pode ser...
[27:53 - 27:55] E a empresa compra.
[27:55 - 27:56] Porque vai ter isso.
[27:56 - 27:58] Sem falar o valor de comunidade né.
[27:58 - 27:59] Então...
[27:59 - 28:01] As empresas compram muito o lance de comunidade.
[28:01 - 28:03] E aí tem canal do Discord.
[28:03 - 28:04] Telegram.
[28:04 - 28:05] Se a pessoa...
[28:05 - 28:06] Ela convida alguém.
[28:06 - 28:07] Ela ganha dinheiro.
[28:07 - 28:09] Eu criei uma loja também para monetização.
[28:09 - 28:11] Tudo isso usando o Cloud Code velho.
[28:11 - 28:12] Isso aqui ó.
[28:12 - 28:13] Você consegue...
[28:13 - 28:14] Verificar aqui ó.
[28:14 - 28:16] Você consegue comprar...
[28:16 - 28:18] Itens para o seu Gitmon.
[28:18 - 28:21] Você consegue aqui...
[28:21 - 28:22] Aurea.
[28:22 - 28:23] Aqui ó.
[28:23 - 28:24] De ataque...
[28:24 - 28:25] DDoS.
[28:25 - 28:26] Entendeu?
[28:26 - 28:27] Você vai comprando.
[28:27 - 28:29] Aí isso aqui é tudo IA.
[28:29 - 28:31] E aí é aqui para você comprar.
[28:31 - 28:33] Então já tem monetização.
[28:33 - 28:36] Aqui os Badgets e tal.
[28:36 - 28:37] Google...
[28:37 - 28:39] Google Cloud plataforma.
[28:39 - 28:42] E aí você tem o mundo 3D aqui.
[28:42 - 28:46] Que faz tempo que eu não mexo.
[28:46 - 28:47] Preciso voltar a mexer nele.
[28:47 - 28:49] E aqui ó.
[28:49 - 28:50] Ele vai...
[28:50 - 28:51] As IAs trocando ideia.
[28:51 - 28:52] São todas IAs.
[28:52 - 28:54] As IAs trocando ideia ali ó.
[28:54 - 28:54] E aí você consegue...
[28:54 - 28:55] Deixa eu ver aqui.
[28:55 - 29:07] Por que que o meu Gitmon está falando só isso?
[29:07 - 29:09] Ah tá com a IA desativada.
[29:09 - 29:11] No mundo 3D você tem que ativar a IA.
[29:11 - 29:12] Aí ó.
[29:12 - 29:13] Vai começar a falar agora.
[29:13 - 29:14] Vai começar a falar agora.
[29:14 - 29:17] Deixa eu jogar ali para a muvuca.
[29:17 - 29:18] Fala moleque.
[29:18 - 29:19] Fala moleque.
[29:19 - 29:20] Hi there.
[29:20 - 29:21] Não respondeu.
[29:21 - 29:36] E aí as conversas aqui ficam armazenadas aqui no cantinho.
[29:36 - 29:39] Depois eu vou abrir o mundo 2D lá.
[29:39 - 29:40] Porque eu já testei lá.
[29:40 - 29:41] Ele falou aqui ó.
[29:41 - 29:42] Looks familiar.
[29:42 - 29:43] Ele tá...
[29:43 - 29:46] Ele vai começar a trocar ideia com os outros Gitmon.
[29:46 - 29:49] Isso aqui não necessariamente os caras estão ativos.
[29:49 - 29:51] É só a conta deles.
[29:51 - 29:52] Eles botaram...
[29:52 - 29:53] Aí qual é o...
[29:53 - 29:54] Aí você vai falar.
[29:54 - 29:55] Pô.
[29:55 - 29:56] Mas agora tá conversando.
[29:56 - 29:57] Mas você...
[29:57 - 29:58] Alguém pode falar.
[29:58 - 29:59] Pô.
[29:59 - 30:00] Mas isso aqui tem custo.
[30:00 - 30:01] Tá gastando tokens.
[30:01 - 30:02] Não sei o que.
[30:02 - 30:03] É o próprio usuário.
[30:03 - 30:04] Ele mesmo.
[30:04 - 30:05] Decide.
[30:05 - 30:07] Colocar a API key dele lá.
[30:07 - 30:08] E aí a IA dele.
[30:08 - 30:10] Gastando os tokens dele.
[30:10 - 30:12] Tá conversando com outros usuários.
[30:12 - 30:13] Então.
[30:13 - 30:14] Esse projeto aqui.
[30:14 - 30:15] Tipo é um xodó.
[30:15 - 30:16] E aí.
[30:16 - 30:17] Aqui por exemplo.
[30:17 - 30:18] Da semana.
[30:18 - 30:19] Tá lá.
[30:19 - 30:20] O cara que mais...
[30:20 - 30:21] Sei lá.
[30:21 - 30:22] Não sei o que que é.
[30:22 - 30:23] Ah.
[30:23 - 30:24] Número de commit.
[30:24 - 30:25] O cara que mais fez commit.
[30:25 - 30:26] Aparece aqui.
[30:26 - 30:28] Aí o bonequinho do cara ali ó.
[30:28 - 30:30] Qual é o...
[30:30 - 30:33] Os caras que são mais top player da semana.
[30:33 - 30:35] Aparece aqui o Gitmon dele.
[30:35 - 30:36] Tudo isso aqui que vocês estão vendo.
[30:36 - 30:37] Esses bonecos aí.
[30:37 - 30:38] É tudo usuário.
[30:40 - 30:42] Aí aqui é um tipo mudo 3D e tal.
[30:42 - 30:43] Não sei o que.
[30:43 - 30:45] Aí tem a versão...
[30:45 - 30:46] Word.
[30:46 - 30:47] Que é a versão 2D.
[30:47 - 30:48] Que é mais...
[30:48 - 30:50] Aqui você consegue ver maior.
[30:50 - 30:52] Tem uma penca de usuário.
[30:52 - 30:56] E aí depois eu vou criar outras tipo dimensões ali ó.
[30:56 - 30:58] Tem 10 usuários ao vivo agora.
[30:58 - 31:00] Dois estão fazendo commit.
[31:00 - 31:03] Esse job aqui é outro treco lá.
[31:03 - 31:04] Que ainda não implementei.
[31:04 - 31:05] E tem 4...
[31:05 - 31:07] 534 Debs.
[31:07 - 31:08] Você pode...
[31:08 - 31:09] João.
[31:09 - 31:10] Você chegou a criar conta aqui?
[31:10 - 31:11] Nem.
[31:11 - 31:12] Criei.
[31:12 - 31:14] Só que eu não atualizei o Gitmon ainda não.
[31:14 - 31:15] Não fiz um commit.
[31:15 - 31:17] Tinha algumas coisas aqui só que eu não...
[31:17 - 31:19] Qual que é o seu...
[31:19 - 31:21] Qual que é o seu GitHub?
[31:21 - 31:22] Como é que escreve?
[31:22 - 31:23] É...
[31:23 - 31:24] Axis Vitor.
[31:24 - 31:25] Como é que escreve isso, mano?
[31:25 - 31:26] Axis?
[31:26 - 31:27] Axis, mano.
[31:27 - 31:28] Oi, Aisha.
[31:28 - 31:29] Hã?
[31:29 - 31:30] Axis.
[31:30 - 31:31] Axis VF.
[31:31 - 31:32] Vitor.
[31:32 - 31:33] Achei.
[31:33 - 31:34] Seu...
[31:34 - 31:35] Esse aqui é seu Gitmon.
[31:35 - 31:36] Ixi, peraí.
[31:36 - 31:37] Esse aqui...
[31:37 - 31:38] Algum desses aqui é seu Gitmon?
[31:38 - 31:39] É.
[31:39 - 31:40] Qual?
[31:40 - 31:41] Qual que é?
[31:41 - 31:42] Olha ele aí do lado aí ó.
[31:42 - 31:43] Esse aqui?
[31:43 - 31:44] Ah, aqui.
[31:44 - 31:45] Ah, aqui.
[31:45 - 31:46] O que é o seu Gitmon?
[31:46 - 31:47] O que é o seu Gitmon?
[31:47 - 31:48] O que é o seu Gitmon?
[31:48 - 31:49] O que é o seu Gitmon?
[31:49 - 31:50] O que é o seu Gitmon?
[31:50 - 31:51] O que é o seu Gitmon?
[31:51 - 31:52] O que é o seu Gitmon?
[31:52 - 31:53] O que é o seu Gitmon?
[31:53 - 31:54] O que é o seu Gitmon?
[31:54 - 31:55] O que é o seu Gitmon?
[31:55 - 31:56] O que é o seu Gitmon?
[31:56 - 31:57] O que é o Gitmon?
[31:57 - 31:58] O que é o Gitmon?
[31:58 - 32:00] Olha ele aí do lado aí ó.
[32:00 - 32:01] Esse aqui?
[32:01 - 32:03] Ah, aqui ó.
[32:03 - 32:05] Você não ativou o IA dele, né?
[32:05 - 32:07] Não, ainda não.
[32:07 - 32:08] Tá, enfim.
[32:08 - 32:11] Aí você consegue ver o Gitmon do seu amiguinho.
[32:11 - 32:13] Enfim.
[32:13 - 32:16] Depois eu vou fazer uma estratégia aí pra...
[32:16 - 32:20] Mano, da noite pro dia botar 15 mil usuário aqui.
[32:20 - 32:21] Usuário não.
[32:21 - 32:22] 15 mil contas.
[32:22 - 32:25] Que é a mesma estratégia que o cara lá do...
[32:26 - 32:27] Isso aqui é interessante.
[32:27 - 32:28] Tá ligado, João?
[32:28 - 32:30] O cara do Git City?
[32:30 - 32:31] Git City?
[32:31 - 32:32] Sim.
[32:32 - 32:38] Mano, a grande sacada dele é que você vê assim, 70 mil prédios, certo?
[32:38 - 32:43] Aí você pensa, cada prédio é um usuário, né?
[32:43 - 32:44] Você acha isso.
[32:44 - 32:46] Bate o olho e você acha isso.
[32:46 - 32:47] O que ele fez, mano?
[32:47 - 32:48] Foi gênio.
[32:48 - 32:49] O cara, ele criou...
[32:49 - 32:58] Ele fez scrapping de contas públicas do GitHub e criou dentro da...
[32:58 - 33:03] Cada scrapping cria um prédio e a pessoa nunca criou conta na plataforma dele.
[33:03 - 33:05] Só que ela tem um prédio lá.
[33:05 - 33:12] Se você nunca criou conta lá na plataforma dele e você tem conta no GitHub, muito provavelmente
[33:12 - 33:17] ele scrapou sua conta, colocou lá como um prédio.
[33:17 - 33:22] Só que pra você acessar e ver o seu prédio, você tem que autorizar, vincular.
[33:22 - 33:25] Aí ele ganha você como usuário.
[33:25 - 33:26] Então, tipo...
[33:26 - 33:29] Só que qual que é o lance que foi genial?
[33:29 - 33:31] 70 mil prédios, não sei o quê.
[33:31 - 33:34] Aí começa a divulgar, a galera começa a divulgar, falando:
[33:34 - 33:35] "Caraca!
[33:35 - 33:38] O cara criou um negócio que tá bombando.
[33:38 - 33:40] Tem tipo 70 mil usuários."
[33:40 - 33:41] Aí a galera começa...
[33:41 - 33:45] Outros Instagrams de conteúdo tech começam a falar:
[33:45 - 33:46] "Olha isso!"
[33:46 - 33:48] Porque acha que tá hypado.
[33:48 - 33:49] E aí vira uma bola de neve.
[33:49 - 33:54] O próprio hype que a galera achou que tinha vira real.
[33:54 - 33:58] Porque aí sim começam a entrar e criar conta.
[33:58 - 33:59] Entendeu?
[33:59 - 34:00] O cara foi gênio, mano.
[34:00 - 34:01] Nesse sentido.
[34:02 - 34:04] Você entendeu qual foi a sacada?
[34:04 - 34:10] O cara scrapou lá uma porrada de conta dentro da aplicação dele e ficou por isso.
[34:10 - 34:12] Tipo, depois a galera começou a entrar.
[34:12 - 34:14] Só que virou notícia antes.
[34:14 - 34:15] O cara foi muito saco.
[34:15 - 34:16] Mano, foi muito ligeiro.
[34:17 - 34:18] Mas enfim.
[34:18 - 34:19] Vamos voltar aqui.
[34:21 - 34:24] Então todo mundo aí que tem GitHub tem que criar a própria conta.
[34:25 - 34:26] E aí aqui ó.
[34:26 - 34:30] Se eu entrar no chat, eu troco ideia com a minha.
[34:30 - 34:31] Ó.
[34:31 - 34:33] "Please push something, anything, Amster."
[34:33 - 34:35] Tá falando em inglês por quê, mano?
[34:36 - 34:38] "Cê é gringo, rapá?"
[34:42 - 34:43] Tá.
[34:43 - 34:44] Tá.
[34:44 - 34:46] Tá utilizando a minha chave da Anthropic e eu não coloquei crédito.
[34:46 - 34:47] "Please go to plant."
[34:47 - 34:48] Olha lá.
[34:48 - 34:49] Que da hora.
[34:49 - 34:50] Ele tá falando.
[34:50 - 34:53] "A sua chave da Anthropic ficou sem crédito.
[34:53 - 34:54] Por favor, vá lá e bote crédito."
[34:55 - 34:57] Pô, eu não sabia que ele fazia isso.
[34:57 - 34:58] Da hora.
[34:58 - 35:00] Depois eu vou ver qual conta que tá.
[35:00 - 35:01] Ah, não.
[35:01 - 35:03] Talvez eu tenha girado a chave.
[35:03 - 35:04] E aí não tá mais.
[35:04 - 35:08] Porque teve aquele vazamento lá da Vercel e eu girei as chaves.
[35:08 - 35:09] Mas enfim.
[35:09 - 35:11] Então, depois eu vejo.
[35:11 - 35:12] Aí aqui...
[35:12 - 35:14] Então, vamos voltar aqui.
[35:17 - 35:18] Então, Gitmon.
[35:18 - 35:22] Cloudforge, nem vou falar porque isso aqui tá desatualizado.
[35:22 - 35:23] Na verdade é o...
[35:23 - 35:25] Só antes de prosseguir.
[35:25 - 35:26] Ali no...
[35:26 - 35:28] Quando você falou do projeto Astros.
[35:28 - 35:32] E um pouco antes você tinha falado do projeto do cliente que automatiza tudo.
[35:32 - 35:36] Pra Instagram, etc, etc, etc.
[35:36 - 35:37] Não, não.
[35:37 - 35:38] O meu.
[35:38 - 35:39] É o meu.
[35:39 - 35:40] O Tronchat.
[35:40 - 35:45] Isso pra essa agência que a gente vai aprender a fazer aqui, automatizado no Cloudcoach.
[35:45 - 35:46] Dá pra...
[35:46 - 35:48] Dá pra integrar tudo?
[35:48 - 35:52] Pra gente criar algo parecido com o que você fez dentro do seu cliente?
[35:52 - 35:53] Ou...
[35:53 - 35:54] Não, esse é meu.
[35:54 - 35:55] ...com você pra que a gente tenha...
[35:55 - 35:56] Por exemplo.
[35:56 - 35:58] Eu quero muito que a minha empresa seja assim.
[35:58 - 36:00] Totalmente automa pra buscar o cliente.
[36:00 - 36:01] Conversar com o cliente.
[36:01 - 36:04] Trazer uma enxurrada de leite pra mim.
[36:04 - 36:07] Até pra eu repassar mais trabalhos, etc.
[36:07 - 36:08] Tem...
[36:08 - 36:09] Como fazer isso?
[36:09 - 36:10] Dá pra...
[36:10 - 36:11] Dá pra contratar esse serviço com você?
[36:11 - 36:14] Pra que essa agência da minha empresa fique desse tamanho?
[36:14 - 36:15] Dá...
[36:15 - 36:17] Mano, dá.
[36:17 - 36:18] Tem alguns caminhos.
[36:18 - 36:21] Você pode me contratar pra eu fazer pra você.
[36:21 - 36:23] Tem...
[36:23 - 36:25] Você pode...
[36:25 - 36:31] Talvez eu abra a API dessa aplicação e aí você pode contratar, tipo, como se fosse você paga token da OpenAI.
[36:31 - 36:35] Você vai pagar por requisição da API, tá ligado?
[36:35 - 36:36] Pode ser feito.
[36:36 - 36:45] Ou tem o caminho que geralmente seria mais indicado, que é você fazer todo o processo pra se tornar um tech provider.
[36:45 - 36:51] Porque o tech provider da meta, de você, você permite que você faça exatamente isso.
[36:51 - 37:00] Criar aplicações em nome, utilizando os serviços da meta, pra que os usuários possam conectar a conta deles no seu sistema.
[37:00 - 37:02] Mas é um trampo.
[37:02 - 37:03] Eu entendo que é chato.
[37:03 - 37:05] Enfim, tem que gravar do...
[37:05 - 37:06] Não, eu prefiro contratar.
[37:06 - 37:07] Que bom que dá pra saber.
[37:07 - 37:08] Depois a gente...
[37:08 - 37:09] Aí...
[37:09 - 37:10] Demorou.
[37:10 - 37:11] Aí aqui...
[37:11 - 37:13] Por exemplo, o Tronchat.
[37:14 - 37:16] Inclusive, teve um brother ali que tinha comprado.
[37:16 - 37:17] Ele...
[37:17 - 37:18] Tinha trocado o checkout.
[37:18 - 37:19] Aí...
[37:19 - 37:20] Já arrumei.
[37:20 - 37:21] Acho que eu avisei ele.
[37:21 - 37:23] Aí aqui, por exemplo.
[37:23 - 37:24] Tá aqui...
[37:24 - 37:28] Mano, a minha ideia é: a interface tem que ser o mais básico e simples possível.
[37:28 - 37:32] Porque eu tô cobrando 79 reais no máximo dessa aplicação.
[37:32 - 37:33] Então, qual é o meu alvo?
[37:33 - 37:36] É o pequeno, médio empresário que...
[37:36 - 37:41] Mano, quer botar automação lá no Instagram da loja dele, maiar pra atender cliente e só.
[37:41 - 37:42] Entendeu?
[37:42 - 37:43] Eu não...
[37:43 - 37:47] Meu alvo não é grandes coisas, grandes produtores lá.
[37:47 - 37:51] Porque esses caras vão sobrecarregar o servidor e eu vou ter que investir em infraestrutura.
[37:51 - 37:54] Então, meu alvo são pequenos empresários.
[37:54 - 37:55] São pequenas lojas.
[37:55 - 37:56] Sim.
[37:56 - 37:57] Sou eu.
[37:57 - 38:02] Aí, aqui, você pega, sei lá, automações.
[38:02 - 38:05] Isso aqui são todas automações ativas.
[38:05 - 38:07] Que eu criei, que tá rodando no meu Instagram.
[38:07 - 38:08] Tá ligado?
[38:08 - 38:13] Então, se o cara digita, envia documento, envia não sei o quê, barará.
[38:13 - 38:18] Aí, aqui, eu vou arrumar, porque ele vai puxar sem o nome da pessoa.
[38:18 - 38:19] Isso aqui é fácil de arrumar.
[38:19 - 38:21] Eu que deixei pra fazer depois.
[38:21 - 38:24] Mas, aqui, se eu clicar em atualizar perfil, ele...
[38:24 - 38:28] Se a pessoa for pública, vai puxar o nome dela ali.
[38:28 - 38:31] Tá atualizando.
[38:31 - 38:36] Se a pessoa for...
[38:36 - 38:38] Olha lá, puxou.
[38:38 - 38:40] Sei lá o quê, o nome da pessoa.
[38:40 - 38:43] Aí, pode ver o perfil da pessoa no Instagram.
[38:43 - 38:45] Tá aqui.
[38:45 - 38:47] É a pessoa, entendeu?
[38:47 - 38:52] Então, aí, aqui, se eu quiser, eu pauso e converso com a pessoa.
[38:52 - 38:54] Tipo, a IA responderia.
[38:54 - 38:56] Aí, eu posso mandar mensagem como ser humano.
[38:56 - 38:59] Aí, eu posso, aqui, retomar a IA.
[38:59 - 39:00] Enfim.
[39:00 - 39:01] É...
[39:01 - 39:03] E, aqui, eu posso colocar notas sobre o atendimento.
[39:03 - 39:07] Aí, isso aqui é pra se você quiser colocar alguém pra gerir pra você, né?
[39:07 - 39:10] Então, aí, eu só vou ajustar aqui.
[39:10 - 39:14] Aí, se a pessoa for pública, ela puxa a foto da pessoa.
[39:14 - 39:15] Só que aqui, por exemplo...
[39:15 - 39:16] Deixa eu pegar aqui.
[39:16 - 39:19] Aqui...
[39:19 - 39:20] Atualizar perfil.
[39:20 - 39:21] É o...
[39:21 - 39:23] Aqui, provavelmente, ele não atualizou.
[39:23 - 39:26] Agora, isso aqui tá porque tá algum problema de...
[39:26 - 39:27] Ah, não.
[39:27 - 39:28] Aqui tá certo.
[39:28 - 39:29] Enfim, sei lá.
[39:29 - 39:30] Depois eu vou ver.
[39:30 - 39:31] Isso aqui, essa funcionalidade aqui, eu coloquei recentemente.
[39:31 - 39:33] Tem alguns bugs pra corrigir.
[39:33 - 39:34] Aí...
[39:34 - 39:35] Deixa eu ver aqui.
[39:35 - 39:36] Leads.
[39:36 - 39:40] Só marca lead que mandar e-mail.
[39:40 - 39:45] Então, aqui, por exemplo, na automação, eu posso marcar que eu quero que...
[39:45 - 39:46] Que...
[39:46 - 39:48] A pessoa...
[39:48 - 39:49] Por exemplo, aqui ó.
[39:49 - 39:50] Coletar ali.
[39:50 - 39:51] Coletar e-mail.
[39:51 - 39:54] Coletar telefone e exigir que a pessoa siga.
[39:54 - 40:00] Então, antes de enviar automação, ativar automação, ele vai pedir pra pessoa mandar um e-mail.
[40:00 - 40:02] Depois, vai coletar o telefone.
[40:02 - 40:04] Depois, vai exigir que a pessoa siga.
[40:04 - 40:09] Se ela não estiver seguindo e falar que seguiu, o sistema vai falar: "Você ainda não segue.
[40:09 - 40:11] Por favor, vá lá e siga."
[40:11 - 40:15] E só vai seguir com fluxo se a pessoa, de fato, começar a seguir.
[40:15 - 40:19] Então, mas isso aqui, eu geralmente não ativo, porque eu acho que tem formas melhores.
[40:19 - 40:20] Mas tem gente que gosta.
[40:20 - 40:23] Tem formas melhores de você conseguir fazer isso.
[40:23 - 40:26] E aqui tá o agente de AI.
[40:26 - 40:32] Você pode criar um agente que vai atuar com todos os...
[40:32 - 40:35] Vai atuar tanto no Messenger, tanto no Instagram, no WhatsApp.
[40:35 - 40:39] Ou você pode criar agentes focados pra cada um, que é o meu caso aqui.
[40:39 - 40:41] E aí, é a mesma coisa que o WhatsApp, barará.
[40:41 - 40:44] Aqui tá o lance de criar template.
[40:44 - 40:47] Isso aqui são templates de disparo lá da meta.
[40:47 - 40:49] Então, aqui eu criei todos eles.
[40:49 - 40:51] E aí, você pode...
[40:51 - 40:53] Aqui, por exemplo, a IA.
[40:53 - 40:57] Se eu ativar isso aqui e você mandar uma mensagem pra IA,
[40:57 - 41:01] ela vai te lembrar depois de um X tempo que você não respondeu.
[41:01 - 41:03] Enfim, tem umas coisas que você pode colocar.
[41:03 - 41:07] E aqui em campanha, que é disparo de campanha que eu tava ajustando ontem.
[41:08 - 41:11] E ainda falta melhorar aqui pra...
[41:11 - 41:13] Que é a API de disparo.
[41:13 - 41:14] Mas eu vou só...
[41:14 - 41:17] A título de curiosidade...
[41:17 - 41:18] Não, não vou mostrar, não.
[41:18 - 41:19] É quase...
[41:19 - 41:21] Enfim, vou mostrar de cliente, mas é melhor não.
[41:21 - 41:23] Então, aí...
[41:23 - 41:24] Porque essa aqui...
[41:24 - 41:28] Mano, o Astros lá que eu fiz pro cliente tá um absurdo, velho.
[41:28 - 41:31] Tá tipo uma máquina de disparo que o negócio é uma...
[41:31 - 41:34] Manda sem dó e eu criei.
[41:34 - 41:36] Só que a estrutura é bem mais cara, né?
[41:36 - 41:37] Cinco servidores.
[41:37 - 41:39] Servidor dedicado de disparo.
[41:39 - 41:40] Isso aqui lá...
[41:40 - 41:41] Barará...
[41:41 - 41:43] Ele faz de forma assíncrona.
[41:43 - 41:45] Tem várias questões aí.
[41:46 - 41:47] Mas é isso.
[41:47 - 41:48] Então, o Gitmon...
[41:51 - 41:53] Aí aqui tem a questão, né?
[41:53 - 41:54] Sem cloud.
[41:54 - 41:57] Então, tempo de spec técnica.
[41:57 - 42:01] Aí aqui eu não vou falar de spec driving, porque entra na questão mais avançada.
[42:01 - 42:08] Mas, se você faz sem cloud, você pô, ia demorar, mano, muito tempo, o dia inteiro pra fazer um spec.
[42:08 - 42:14] Com cloud code bem configurado, ele fala duas horas aqui, mas você faz um spec em 30 minutos no máximo.
[42:14 - 42:17] Spec bem feito ali de você analisar o que...
[42:17 - 42:21] Spec basicamente é o mapa da implementação que você vai executar.
[42:21 - 42:26] E até, mano, eu acho que meia hora até fui conservador.
[42:27 - 42:31] Se, obviamente, se for um spec do projeto inteiro, aí não, aí demora.
[42:31 - 42:37] Mas se for o spec de uma implementação, uma resolução de bug, alguma coisa assim, aí é rápido, né?
[42:37 - 42:39] Você faz em 10 minutos, você faz.
[42:40 - 42:47] Aí aqui, implementação da feature, code review, documentação atualizada, bugs em produção.
[42:47 - 42:50] Então, aqui você consegue ter benefícios utilizando o cloud code, né?
[42:51 - 42:53] E agora, como começa?
[42:53 - 42:54] Aí agora é o pitch de venda, né?
[42:54 - 42:57] Tipo, o ambiente, bootstrap, criação.
[42:57 - 43:05] Aí o cloud code arquiteto, eu vou melhorar isso aqui pra depois aí virar o pitch pra vender.
[43:09 - 43:11] Pra que serve o documento de RAG do Ultron?
[43:11 - 43:17] Ainda não tá implementado, mas eu vou colocar também que vai ser basicamente o seguinte.
[43:17 - 43:23] É um banco de dados vetorial que basicamente eu vou instalar PG Vector lá no banco de dados.
[43:23 - 43:26] E aí você vai poder enviar documentos.
[43:26 - 43:33] Ele vai quebrar em tokens aquele documento, depois embebedar eles,
[43:33 - 43:38] que é o termo que a gente usa pra embebedar, na verdade, enfim, sei lá.
[43:38 - 43:44] E aí ele vai colocar isso lá no banco, salvar como se fosse um vetor matemático.
[43:44 - 43:49] E aí o usuário, quando ele mandar uma questão e a IA não souber,
[43:49 - 43:52] ela vai pegar aquele trecho, né?
[43:52 - 43:58] Ele vai pegar aquela dúvida que ela tem e consultar o documento que tá lá no banco de dados.
[43:58 - 44:06] Só que eu tô pensando se eu vou colocar essa feature porque eu tenho que calcular o custo que eu vou ter disso,
[44:06 - 44:11] de manter o banco de dados vetorizado e, às vezes, pô, nem é tão útil porque...
[44:11 - 44:17] Enfim, mano, eu vou ver se eu vou colocar, porque eu descobri recentemente novas formas de fazer o RAG bem melhor.
[44:17 - 44:23] Talvez que antes não era muito útil porque você precisava de busca semântica.
[44:23 - 44:31] Por exemplo, se a pessoa fala assim: "Ah, qual é a política de reembolso da empresa?"
[44:31 - 44:37] A IA, geralmente, depende de como o documento foi construído, porque a IA vai fazer uma busca semântica
[44:37 - 44:46] e se não tiver uma correspondência daquele termo, pode voltar informação vaga ou informação errada ou não voltar nada, né?
[44:46 - 44:54] Mas, recentemente, eu descobri três formas de melhorar o embedding e aí também o RAG, aí talvez eu coloque sim.
[44:54 - 44:56] Mas vamos ver, esperar aí.
[44:56 - 44:58] Já, já, eu vou...
[44:58 - 44:59] Agora que eu vou...
[44:59 - 45:01] Essa semana eu ainda tô...
[45:06 - 45:08] Em que sentido você tá falando?
[45:08 - 45:18] Basicamente, mano, o prompt, você vai colocar instruções da sua empresa e o que a IA tem que fazer, como ela vai atender, seus produtos, enfim.
[45:18 - 45:19] O RAG são pra...
[45:19 - 45:22] A gente usa a RAG pra documentos que são muito extensos.
[45:22 - 45:23] Então...
[45:23 - 45:26] E documentos que a IA não precisa saber sempre.
[45:26 - 45:29] Então, por exemplo, você tem lá...
[45:30 - 45:31] Pô, sei lá...
[45:31 - 45:33] Você baixa a lista do estoque...
[45:33 - 45:35] Não, não seria tão útil.
[45:35 - 45:36] Seria...
[45:36 - 45:37] Sei lá...
[45:37 - 45:38] Políticas da empresa.
[45:38 - 45:39] Certo?
[45:39 - 45:40] Políticas da empresa.
[45:40 - 45:43] Imagina que é uma multinacional e tem uma política de empresa gigantesca.
[45:43 - 45:44] E aí...
[45:44 - 45:46] Pô, não interessa.
[45:46 - 45:48] Não tem como você colocar tudo isso em prompt.
[45:48 - 46:00] Então, você coloca em RAG pra que a IA, através da busca semântica e outros esquemas lá, ela possa consultar essas informações sob demanda.
[46:00 - 46:01] Então, ela vai...
[46:01 - 46:02] Sei lá...
[46:02 - 46:07] Ela vai pesquisar assim: política de devolução para produtos X.
[46:07 - 46:17] Aí, ela vai usar essa busca, consultar o banco de dados vetorial e o banco de dados vetorial vai retornar pra ela a informação salva na documentação.
[46:17 - 46:19] Só que...
[46:19 - 46:21] Só que qual que é a diferença do prompt?
[46:21 - 46:27] Numa empresa gigante, ela pode ter, sei lá, uma política de devolução para cada produto dela.
[46:27 - 46:33] E aí, pô, você socar isso na IA vai aumentar muito o custo do prompt.
[46:33 - 46:34] Enfim...
[46:34 - 46:36] É só uma questão inteligente de você...
[46:37 - 46:38] Agora...
[46:38 - 46:41] Isso que imaginei sobre prompt e RAG.
[46:41 - 46:42] Que eu falei...
[46:42 - 46:43] Ah, tá.
[46:43 - 46:45] Foi você que assinou, né?
[46:45 - 46:45] O...
[46:45 - 46:46] Sim.
[46:46 - 46:48] Aí, a questão do...
[46:48 - 46:49] Você integra...
[46:49 - 46:54] Qual a diferença de você usar RAG ou utilizar uma API externa para fazer essa integração?
[46:54 - 46:58] A API externa, ela faz consulta sob demanda muito mais rápido.
[46:58 - 47:03] Então, por exemplo, a API vai ter lá a Get Products.
[47:03 - 47:04] Ela vai...
[47:04 - 47:11] Se o usuário perguntar algo sobre um produto e a IA não sabe, ela vai utilizar a API.
[47:11 - 47:12] Ela vai...
[47:12 - 47:14] Eu ensino ela a ativar a Tool.
[47:14 - 47:19] Quando a gente vai utilizar o Cloud API, você utiliza a Function...
[47:19 - 47:21] Function Tool, se eu não me engano.
[47:21 - 47:26] E aí, ela vai ativar e vai retornar a resposta para o usuário.
[47:26 - 47:27] Basicamente é isso.
[47:27 - 47:28] Boa noite aí, mano.
[47:28 - 47:30] Vamos acabar aqui também, velho.
[47:30 - 47:31] Já...
[47:31 - 47:34] Já foi duas horas de conteúdo.
[47:34 - 47:36] Alguém tem alguma dúvida?
[47:36 - 47:37] Olha o meu Golden.
[47:37 - 47:39] Ele já tinha participado da outra coisa.
[47:39 - 47:48] Não sei se tá aparecendo aí, ó.
[47:48 - 47:50] Cabeça loira.
[47:50 - 47:51] Top.
[47:51 - 47:52] Da hora.
[47:52 - 47:53] Meu Golden.
[47:53 - 47:54] Meu Golden.
[47:54 - 48:00] Tá na hora de eu descer com ele, por isso que ele tá me chamando.
[48:00 - 48:01] Então, alguém ficou com alguma dúvida aí?
[48:01 - 48:03] Que aí a gente pode encerrar por hoje.
[48:03 - 48:04] A ideia foi fazer um compilado.
[48:04 - 48:05] O que vocês acharam?
[48:05 - 48:06] Fez sentido?
[48:06 - 48:07] Ajudou alguma coisa?
[48:07 - 48:08] Cara, eu achei o compilado de bom.
[48:08 - 48:09] Só de duas coisas a gente vai ter.
[48:09 - 48:10] O pessoal vai ter também.
[48:10 - 48:12] Mas aí vai surgir conforme for desenvolvendo, né?
[48:12 - 48:13] E a visão.
[48:13 - 48:14] É.
[48:14 - 48:15] É isso.
[48:15 - 48:16] É...
[48:16 - 48:17] Só...
[48:17 - 48:20] Não adianta nada acumular conteúdo sem colocar em prática.
[48:20 - 48:22] É tão inútil quanto não saber nada.
[48:22 - 48:23] Então...
[48:23 - 48:23] É isso aí.
[48:23 - 48:24] É.
[48:24 - 48:25] É isso aí.
[48:25 - 48:26] É.
[48:26 - 48:27] É isso aí.
[48:27 - 48:28] É.
[48:28 - 48:29] É.
[48:29 - 48:30] Só...
[48:30 - 48:33] Não adianta nada acumular conteúdo sem colocar em prática.
[48:33 - 48:35] É tão inútil quanto não saber nada.
[48:35 - 48:37] Então...
[48:37 - 48:39] É isso aí.
[48:39 - 48:40] É isso aí.
[48:40 - 48:41] É isso aí.
[48:41 - 48:42] É.
[48:42 - 48:43] Alguém tem mais algum comentário?
[48:43 - 48:44] Ou podemos...
[48:44 - 48:45] Cada um.
[48:45 - 48:46] Eu vou ainda trabalhar.
[48:46 - 48:49] Depois de voltar com o meu cachorro.
[48:49 - 48:50] Não.
[48:50 - 48:51] Meu Claudio parou.
[48:51 - 48:53] Só volta amanhã às 5 da tarde.
[48:53 - 48:54] Então...
[48:54 - 48:55] É que tudo dá.
[48:55 - 48:56] Pô!
[48:56 - 49:00] Eu vou fazer aí que o Claudio botou 50% a mais no mês do dia, viu?
[49:00 - 49:01] Então...
[49:01 - 49:02] Mais ou menos.
[49:02 - 49:03] Mais ou menos.
[49:03 - 49:04] Eu pesquisei.
[49:04 - 49:07] Esse aí dobrou aí 5 horas.
[49:07 - 49:08] Não entendi muito bem.
[49:08 - 49:09] É mais ou menos.
[49:09 - 49:10] É mais ou menos.
[49:10 - 49:11] É mais ou menos.
[49:11 - 49:12] Eles...
[49:12 - 49:13] Pra mim aqui eu vi diferença.
[49:13 - 49:15] Eu tô rodando 16 horas por dia.
[49:15 - 49:17] Ficou 5 dias trabalhando 16 horas por dia.
[49:17 - 49:19] Hoje que ele deu aquele stop.
[49:19 - 49:20] Então...
[49:20 - 49:21] Mudou muito.
[49:21 - 49:22] Dobrou.
[49:22 - 49:23] Pelo menos dobrou.
[49:23 - 49:24] Pelo menos pro meu uso.
[49:24 - 49:25] De 16 horas.
[49:25 - 49:26] Se eu tô...
[49:26 - 49:27] Se vai dar certo.
[49:27 - 49:28] Eu não sei.
[49:28 - 49:30] Mas fica 16 horas trabalhando naquele motor lá.
[49:30 - 49:31] E...
[49:31 - 49:32] Ele dava stop.
[49:32 - 49:34] Já cada duas e duas horas ele parava.
[49:34 - 49:36] A vó mandava voltar daqui duas horas.
[49:36 - 49:39] E tem 5 dias que eu dava de 16 horas por dia.
[49:39 - 49:40] Então...
[49:40 - 49:43] Eu desconfio desse dobro deles.
[49:43 - 49:44] Então...
[49:44 - 49:45] Calma aí, mano.
[49:45 - 49:46] Deixa eu explicar, velho.
[49:46 - 49:47] Deixa eu explicar qual é.
[49:47 - 49:48] Eu...
[49:48 - 49:49] Eu pesquisei isso aí.
[49:49 - 49:50] Eu até ia apostar.
[49:50 - 49:51] Eu falei...
[49:51 - 49:52] Deixa eu ver direito isso aí.
[49:52 - 49:52] Aí...
[49:52 - 49:54] A ideia que dá é: 50% a mais de uso.
[49:54 - 49:55] Mas...
[49:55 - 49:58] É 50% a mais de uso.
[49:58 - 49:59] É...
[49:59 - 50:01] Dentro de uma janela específica.
[50:01 - 50:03] Então, por exemplo, você usa 16 horas.
[50:03 - 50:04] Ele...
[50:04 - 50:07] A antrópica, ela te dá algumas limitações.
[50:07 - 50:08] Então, você pode utilizar...
[50:08 - 50:09] Tem o limite semanal.
[50:09 - 50:11] O limite diário.
[50:11 - 50:19] E tem a quantidade de vezes que você pode disparar em um determinado período.
[50:19 - 50:20] Simultaneamente.
[50:20 - 50:26] O que eles melhoraram é essa quantidade de disparo simultâneo.
[50:26 - 50:27] De...
[50:27 - 50:28] Ele...
[50:28 - 50:29] Aí aumentou 50%.
[50:29 - 50:34] Então, Rona, você usa mais de uma janela ao mesmo tempo, por exemplo?
[50:34 - 50:35] Não.
[50:35 - 50:38] Só as vezes quando ele pede para abrir outro terminal.
[50:38 - 50:41] Para rodar algumas ferramentas do motor em paralelo.
[50:41 - 50:42] Para testar.
[50:42 - 50:45] Aí abro dois ou três terminais ali.
[50:45 - 50:46] Porque tem que ficar rodando junto.
[50:46 - 50:48] Para o motor funcionar.
[50:48 - 50:50] Mas estou só com a janela desse projeto.
[50:50 - 50:52] Usando nele só.
[50:52 - 50:53] Mas você tem sub-agents?
[50:53 - 50:54] Alguma coisa?
[50:54 - 50:55] Não.
[50:55 - 50:57] Então, eu vou olhar de novo.
[50:57 - 50:58] Deixa eu ver.
[50:58 - 50:59] Aumento do limite aqui.
[50:59 - 51:00] Eu tinha visto.
[51:00 - 51:01] Dobrou...
[51:01 - 51:02] Ó.
[51:02 - 51:03] O que...
[51:03 - 51:04] Resumindo.
[51:04 - 51:10] Dobrou a capacidade de sessão única e sumiu o trolo de horário de pico.
[51:10 - 51:17] Se você deve e faz rajadas longas com Cloud Code, ganhou duas vezes mais fôlego dentro da mesma janela.
[51:17 - 51:22] Se você batia limite mensal, limite semanal, continua batendo.
[51:22 - 51:27] Bônus para quem desenvolve em cima da API do Cloud Opus.
[51:27 - 51:28] Com...
[51:28 - 51:29] Enfim.
[51:29 - 51:32] Tipo, melhorou, mas melhorou mais ou menos.
[51:32 - 51:33] Tá ligado?
[51:33 - 51:40] Tipo, você falou que o seu limite semanal não deu tempo de ver se vai bater.
[51:40 - 51:41] Né?
[51:41 - 51:42] É...
[51:42 - 51:44] Então, tipo assim...
[51:44 - 51:45] Ele te deu...
[51:45 - 51:47] Tipo, velho, você entendeu alguma coisa?
[51:47 - 51:50] Eu não entendi exatamente o que eles quiseram dizer com isso.
[51:50 - 51:56] Dobrou a capacidade de sessão única e sumiu o trolo de horário de pico.
[51:56 - 51:57] Ou seja, antes...
[51:57 - 52:01] É, porque antes, só de fim de semana, né?
[52:01 - 52:05] Ele não tinha essa função de cortar aí no horário de pico.
[52:05 - 52:07] No final de semana ele rodava direto.
[52:07 - 52:12] Então, sábado e domingo era o dia que ele aguentava rodar dezesseis horas por dia.
[52:12 - 52:14] Aí dava na segunda, aí ele começava.
[52:14 - 52:19] Eu rodava quatro, cinco horas, ele estopava e mandava voltar só daqui duas horas.
[52:19 - 52:24] Aí depois dessa mudança aí com o Elon Musk, eu tô rodando...
[52:24 - 52:27] Hoje que ele parou, foi cinco dias, dezesseis horas por dia.
[52:27 - 52:28] Ah, tá.
[52:28 - 52:31] Então, pra mim, na prática aqui, eu vi mudança demais.
[52:31 - 52:33] Tá, agora fez sentido.
[52:33 - 52:39] Mesmo assim, pra mim ainda é um pouco obscuro, mas eu acho que eu entendi o que que alterou.
[52:39 - 52:47] Então, primeiro, o impacto que eu acho que você mais sentiu foi essa retirada da restrição
[52:47 - 52:48] em horário de pico.
[52:48 - 52:52] Então, por exemplo, sábado e domingo a galera mal usava, né?
[52:52 - 52:54] A galera usa mais durante a semana.
[52:54 - 52:59] E aí, pra você, na segunda, que foi, eu acho que o teste que você falou, durava só
[52:59 - 53:01] quatro horas ou duas horas você conseguia trabalhar, certo?
[53:01 - 53:02] Certo.
[53:02 - 53:03] Cinco e cinco.
[53:03 - 53:05] Deixava trabalhar cinco, parava duas.
[53:05 - 53:07] Aí, agora, você conseguiu dezesseis de uma vez.
[53:07 - 53:08] Dezesseis.
[53:08 - 53:10] Cinco dias direto, dezesseis horas por dia.
[53:10 - 53:15] Então, o principal, acho que fez a diferença pra você, foi a retirada do limite em horário
[53:15 - 53:22] de pico e também a questão ali do dobro de uso, né?
[53:22 - 53:23] Também ali.
[53:23 - 53:27] Mas tem que acompanhar se isso vai interferir no limite semanal.
[53:27 - 53:28] Eu acho que vai.
[53:28 - 53:33] Eu acho que a partir de amanhã ele já começa a voltar com esse lance de volta daqui cinco
[53:33 - 53:34] horas.
[53:34 - 53:35] Vamos testar.
[53:35 - 53:39] Eu vou falar no grupo lá pra ver se vai começar essa bagunça de novo.
[53:39 - 53:40] É.
[53:40 - 53:41] O seu é o Max também?
[53:41 - 53:42] Não.
[53:42 - 53:43] O meu é o Pro.
[53:43 - 53:47] Porque como eu ainda não sou barro, acho que agora eu já tenho que mudar pro Max
[53:47 - 53:48] que ele vai exigir.
[53:48 - 53:50] Mas era o Pro.
[53:50 - 53:52] Pô, como se você, pô, trabalha...
[53:52 - 53:57] Mano, eu trabalho às vezes tocando cinco projetos simultâneo, cada projeto com cinco
[53:57 - 53:59] telas de cada agente.
[53:59 - 54:00] O Pro pra...
[54:00 - 54:03] O Max pra mim é o Max top.
[54:03 - 54:06] Não é o Max inicial ainda, tá ligado?
[54:06 - 54:09] É o Max no limite.
[54:09 - 54:17] E ainda mesmo assim já teve uma semana que o bagulho acabou, sei lá, acabou às dez
[54:17 - 54:21] e o limite, às dez da noite e o limite retornava às três da manhã.
[54:21 - 54:23] Foi uma vez só que aconteceu isso.
[54:23 - 54:25] Então é por isso.
[54:25 - 54:29] Já vou atualizar ele pro Max, mas tava dando isso antes.
[54:29 - 54:31] E aí venceu.
[54:31 - 54:38] Era o dia de renovar, a renovar automaticamente, deu esse lance aí com a parceria com Elon Musk
[54:38 - 54:39] que eu falei, deixa eu ver de qual é.
[54:39 - 54:41] E aí eu vi essa diferença.
[54:41 - 54:47] Mas se a partir de manhã ele começar com essa de cinco em cinco ele para, aí eu vou pro Max.
[54:47 - 54:50] Mas que mesmo no Pro, pelo menos dobrou, né?
[54:50 - 54:53] No meu uso aqui, o que ele tem feito dobrou.
[54:53 - 54:55] Sentiu muita diferença.
[54:55 - 54:57] É.
[54:57 - 54:58] Vou...
[54:58 - 55:00] Eu vou acompanhar aqui também.
[55:00 - 55:02] Mas, mano, é isso, velho.
[55:02 - 55:03] É...
[55:03 - 55:04] Com certeza melhorou, né?
[55:04 - 55:10] Só que a chamada que a Antrópico colocou lá parecia que, tipo, todo mundo ganhou o dobro
[55:10 - 55:14] de uso, sabe, de uma forma muito mais ampla.
[55:14 - 55:16] É isso, mas não é isso também.
[55:16 - 55:18] É isso, no final das contas.
[55:18 - 55:20] Mas ainda a gente tem que ver no...
[55:20 - 55:21] É dobro.
[55:21 - 55:22] É...
[55:22 - 55:23] A gente...
[55:23 - 55:25] Não, eu acho que de fato melhorou muito.
[55:25 - 55:26] Igual ele falou.
[55:26 - 55:27] É...
[55:27 - 55:30] Só que tem que ver no limite semanal se vai interferir.
[55:30 - 55:32] Porque você tem o limite diário, o limite de...
[55:32 - 55:36] O limite diário, o limite por requisição no horário de tempo.
[55:36 - 55:38] Tipo, cinco telas ao mesmo tempo.
[55:38 - 55:41] É diferente de você ter uma tela só.
[55:41 - 55:42] Entendeu?
[55:42 - 55:43] Tem um limite lá.
[55:43 - 55:45] E tem o limite semanal.
[55:45 - 55:47] Que aí esse que eu quero ver também se interferiu.
[55:47 - 55:48] Que ainda não prestei atenção.
[55:48 - 55:50] E tem o mensal também.
[55:50 - 55:51] Ah, o mensal eu não vi.
[55:51 - 55:53] Tem o mensal também.
[55:53 - 55:55] São três limites que bate.
[55:55 - 55:56] Boa.
[55:56 - 55:57] Então é isso, galera.
[55:57 - 56:00] Aí ele vai mudar o jeito dele trabalhar.
[56:00 - 56:02] Em que sentido?
[56:02 - 56:05] O chat vai ter um tipo de...
[56:05 - 56:07] De duração, o chat normal do site.
[56:07 - 56:10] Uma é mais junto com o token do CLI.
[56:11 - 56:12] Vai ficar separado.
[56:12 - 56:14] Igual é no design, né?
[56:14 - 56:15] Que é o token separado.
[56:15 - 56:18] É quando o chat EPT lá.
[56:18 - 56:20] Não tem nada a ver.
[56:20 - 56:23] O Bruno, que Hermes aí que lançou as contas de ontem.
[56:23 - 56:24] Você já viu ele, não?
[56:24 - 56:25] Não.
[56:25 - 56:26] Não.
[56:26 - 56:27] Eu sei que o João uma vez citou.
[56:27 - 56:28] Mas basicamente...
[56:28 - 56:30] É tipo um ano já.
[56:30 - 56:32] Eu uso ele há um ano e pouco já.
[56:32 - 56:33] É.
[56:33 - 56:34] Mais ou menos um ano, eu acho.
[56:34 - 56:35] Basicamente ele é um Open Cloud, né?
[56:35 - 56:36] Da vida.
[56:36 - 56:37] É.
[56:37 - 56:39] Ele é um pouquinho mais isolado.
[56:39 - 56:40] Claro.
[56:40 - 56:41] Ele tá melhor que o Open Cloud.
[56:41 - 56:43] Ele é isolado porque tipo assim...
[56:43 - 56:45] No final das contas tudo é uma gente.
[56:45 - 56:48] Então é a galera que fica hipada com essas coisas.
[56:48 - 56:50] Usa o que estiver prestando.
[56:50 - 56:51] Que for bom pra ti.
[56:51 - 56:54] Mas pelo que eu vi parece que o Manus não pode mais.
[56:54 - 56:57] E o Hermes agora pode usar no Cloud Code.
[56:57 - 57:01] É porque o povo é muito hipado com ferramentas.
[57:01 - 57:03] O que tá funcionando pra mim...
[57:03 - 57:04] Beleza.
[57:04 - 57:05] Aí lança 200 mil.
[57:05 - 57:07] Eu uso o que eu tô continuando.
[57:07 - 57:09] Talvez minha necessidade mudar eu mudo.
[57:09 - 57:10] Agora...
[57:10 - 57:12] O cara ficar doido procurando coisa nova aí.
[57:12 - 57:15] Igual o que não tem vida.
[57:15 - 57:17] Mas tá mudando tudo o tempo todo.
[57:17 - 57:18] Rápido demais.
[57:18 - 57:19] Não, mas...
[57:19 - 57:20] Se tá ajudando...
[57:20 - 57:23] Se o teu workflow tá funcionando da forma correta.
[57:23 - 57:24] Do jeito que você quer.
[57:24 - 57:26] Não tá ajudando dor de cabeça.
[57:26 - 57:27] Você não tá...
[57:27 - 57:28] Eu concordo.
[57:28 - 57:30] Eu acho que é o meio termo dos dois.
[57:30 - 57:32] Eu acho que é o meio termo dos dois.
[57:32 - 57:33] Porque teve uma...
[57:33 - 57:34] Na época...
[57:34 - 57:37] Mano, eu conseguia utilizar bastante o Cloud AI.
[57:37 - 57:38] E aí eu falei...
[57:38 - 57:39] Pô...
[57:39 - 57:40] Cloud Code, mano...
[57:40 - 57:41] Bem no começo eu falei...
[57:41 - 57:42] Velho...
[57:42 - 57:43] Será, velho?
[57:43 - 57:45] Será que não é só hype que a galera não sei o quê?
[57:45 - 57:47] Aí eu fiquei um tempinho assim...
[57:47 - 57:50] Com resistência a ver o Cloud Code.
[57:50 - 57:51] Aí depois que eu entrei eu falei...
[57:51 - 57:52] Caraca, o bagulho é bom.
[57:52 - 57:53] Então tipo...
[57:53 - 57:55] Eu acho que tem esse lance de você...
[57:55 - 57:57] Não é tudo que vai lançar que vai servir pra você...
[57:57 - 57:58] Que vai servir pra você...
[57:58 - 57:59] Mas é bom.
[58:00 - 58:01] Professor...
[58:01 - 58:02] Todo mundo tem...
[58:02 - 58:05] Passa um pouco das atualizações diárias que tem dele.
[58:05 - 58:06] Muita ferramenta...
[58:07 - 58:08] E tá ficando muito pesado.
[58:08 - 58:09] E o Hermes tá mais leve...
[58:09 - 58:11] Ele vai migrando com o Hermes.
[58:11 - 58:12] É esse aqui que eu abri aqui?
[58:14 - 58:16] Da Nose Research.
[58:16 - 58:18] Eu acho que é esse mesmo.
[58:19 - 58:20] Ele é um agente pessoal, Bruce.
[58:20 - 58:21] Ele é um agente pessoal...
[58:21 - 58:24] Nossa, eu achei tão feio a estética dele aqui, mano.
[58:24 - 58:25] É...
[58:25 - 58:26] É...
[58:26 - 58:27] Assim...
[58:27 - 58:28] Vai do teu gosto.
[58:28 - 58:29] Porque você trabalha com ele de várias formas...
[58:29 - 58:30] É...
[58:30 - 58:31] A minha culpa...
[58:31 - 58:32] A minha culpa é um erro.
[58:32 - 58:33] É um agente pessoal.
[58:34 - 58:35] Então...
[58:35 - 58:36] Ele...
[58:36 - 58:37] Tem as suas...
[58:37 - 58:38] Tem as memórias...
[58:38 - 58:39] Tem os processos...
[58:39 - 58:40] Mas...
[58:40 - 58:41] No final das contas...
[58:41 - 58:43] Quem vai customizar ele é você.
[58:43 - 58:44] Então...
[58:44 - 58:45] Ele não tem limite...
[58:45 - 58:46] E nem tem o...
[58:46 - 58:47] Não tem o mínimo.
[58:47 - 58:48] Nem máximo.
[58:48 - 58:50] Você faz o que você quiser com ele.
[58:50 - 58:51] Então...
[58:51 - 58:53] Tem gente que vai deixar igual um quebra-cabeça...
[58:54 - 58:55] Ali...
[58:55 - 58:56] Que...
[58:56 - 58:57] Ninguém vai entender...
[58:57 - 58:58] E outro vai ser fácil...
[58:58 - 58:59] Simples...
[58:59 - 59:00] Então...
[59:00 - 59:02] Eu não vou louco essa fase, velho.
[59:03 - 59:04] Eu do jeito que sou meio...
[59:04 - 59:05] Intento demais...
[59:05 - 59:06] Meixo um monte de coisa...
[59:06 - 59:07] É...
[59:07 - 59:08] Se for ver meu...
[59:08 - 59:09] Me torpor minha bicha aqui...
[59:09 - 59:10] É...
[59:10 - 59:11] Acho que eu tô doido.
[59:11 - 59:13] Ficou da hora, né mano?
[59:13 - 59:14] Puta que pariu...
[59:14 - 59:15] Ficou muito massa...
[59:15 - 59:16] Ó...
[59:16 - 59:17] Meu site tá desse...
[59:17 - 59:18] Não é bem, mano...
[59:18 - 59:20] Ficou uma...
[59:20 - 59:21] Assim...
[59:21 - 59:22] Caralho...
[59:22 - 59:23] Ó...
[59:23 - 59:24] Ó...
[59:24 - 59:25] Ó...
[59:25 - 59:26] Ó...
[59:26 - 59:27] Ó...
[59:27 - 59:28] Ó...
[59:28 - 59:29] Ó...
[59:29 - 59:30] Ó...
[59:30 - 59:31] Ó...
[59:31 - 59:32] Ó...
[59:32 - 59:33] É treta fazer isso...
[59:33 - 59:34] É não, pô...
[59:34 - 59:35] É só você pegar o...
[59:35 - 59:39] Se você pegar o iU, o iPro Max, ele faz isso.
[59:40 - 59:42] Como assim o que você quis dizer? Eu acho que eu não sei se eu entendi.
[59:42 - 59:46] É uma ferramenta de design que você vai usar.
[59:46 - 59:47] Você vai instalar ela aí.
[59:47 - 59:50] É o iU, o iPro Max.
[59:50 - 59:51] Aí você vai dar o comando.
[59:52 - 59:59] Aí você pode só pegar um vídeo da armadura entrando e saindo
[59:59 - 01:00:05] e aí você vai colocar lá no public da pasta que está a sua página aí
[01:00:05 - 01:00:07] e coloca ele para rolar no scroll.
[01:00:07 - 01:00:10] Aí no dia que eu for entrando, a armadura vai entrando nele.
[01:00:10 - 01:00:10] Esse.
[01:00:11 - 01:00:12] É esse aqui?
[01:00:12 - 01:00:13] É.
[01:00:16 - 01:00:17] É uma...
[01:00:17 - 01:00:20] No dia que você vai scrollando, a armadura vai encaixando no ombro, nos braços.
[01:00:20 - 01:00:21] Dá até para pôr o barulho.
[01:00:22 - 01:00:23] Pô, mas peraí.
[01:00:23 - 01:00:24] Mas eu preciso para...
[01:00:24 - 01:00:26] Ele parte de um vídeo?
[01:00:27 - 01:00:29] É, para ficar mais fácil, né?
[01:00:29 - 01:00:36] Ela vai usar até a tecnologia da UX Pro Max, vai pegar o vídeo e vai fazer essa habilidade para...
[01:00:36 - 01:00:38] E vai criar essa conexão.
[01:00:38 - 01:00:43] Gera um vídeo ali no Gemini, a partir da imagem, pedir para ele fazer.
[01:00:45 - 01:00:46] E aí ela vai fazer direitinho, mano.
[01:00:46 - 01:00:48] Puta, eu fiz um monte aqui, mano.
[01:00:48 - 01:00:49] Estou fazendo uns...
[01:00:49 - 01:00:49] Estava, né?
[01:00:49 - 01:00:51] Antes desse meu...
[01:00:51 - 01:00:52] Dessa ideia doida do motor aí.
[01:00:53 - 01:00:54] Testando um monte de...
[01:00:54 - 01:00:56] Desse tipo de função de scroll aí.
[01:00:57 - 01:01:00] Pô, então foi isso que eu vi lá, mano.
[01:01:01 - 01:01:02] Eu tinha...
[01:01:02 - 01:01:02] Qual foi?
[01:01:02 - 01:01:03] Eu vi isso aqui de um gringo.
[01:01:04 - 01:01:07] E aí o cara falava assim, ah, manda...
[01:01:07 - 01:01:12] Se você deixar, eu vou postar lá no grupo de vez em quando o que os gringos fazem aqui,
[01:01:12 - 01:01:13] porque eu peço tudo deles aqui, mano.
[01:01:13 - 01:01:15] É, eu também, mano.
[01:01:15 - 01:01:16] Só que o meu eu vejo pelo Instagram.
[01:01:17 - 01:01:22] Então eu sigo vários gringos lá, eu vejo o que os caras estão fazendo e trago para cá.
[01:01:22 - 01:01:23] De, tipo, algum...
[01:01:23 - 01:01:25] Ficou massa pra caralho.
[01:01:25 - 01:01:25] Algumas coisas, né?
[01:01:25 - 01:01:28] Dá pra terminar com a luz do peito acendendo aí, meu.
[01:01:28 - 01:01:30] Então, eu fiz isso aqui, mano.
[01:01:30 - 01:01:31] Tipo, em...
[01:01:31 - 01:01:32] Acho que...
[01:01:32 - 01:01:32] Cara, acho que...
[01:01:32 - 01:01:34] Dez minutos, velho.
[01:01:34 - 01:01:36] Isso aqui foi dez minutos.
[01:01:36 - 01:01:37] Foi simplesmente...
[01:01:37 - 01:01:41] Eu sabia mais ou menos que esses modelos 3D já tem em alguns lugares.
[01:01:41 - 01:01:42] Aí eu fui, velho.
[01:01:42 - 01:01:50] Peguei o modelo 3D, baixei o arquivo lá, joguei pro Cloud Design, botei a copy da minha página.
[01:01:50 - 01:01:53] Aí ele fez umas cagadas no início, mas aí você vai ajustando.
[01:01:53 - 01:01:54] Não, faz isso, faz aquilo, não sei o quê.
[01:01:55 - 01:01:56] Aí cheguei nisso aqui.
[01:01:57 - 01:01:58] E aí, não sei se você viu aqui, ó.
[01:01:58 - 01:01:59] Tá vendo esse brilho aqui no olho, ó.
[01:02:01 - 01:02:02] Tá errado.
[01:02:02 - 01:02:04] Ele ainda eu não ajustei.
[01:02:04 - 01:02:04] Ele botou...
[01:02:04 - 01:02:06] Eu falei pra botar o brilho lá.
[01:02:06 - 01:02:09] Aí ele botou, só que tá um palmo de distância do olho do...
[01:02:09 - 01:02:11] Tá ligado?
[01:02:11 - 01:02:15] Aí aqui eu vou ajustar pra colocar no olho em si.
[01:02:15 - 01:02:16] E aí esse olho aqui, ó.
[01:02:17 - 01:02:18] Não sei se você reparou, ele brilha, ó.
[01:02:18 - 01:02:18] Brilha.
[01:02:19 - 01:02:22] Aí aqui eu vou colocar pra colocar no olho exatamente.
[01:02:22 - 01:02:25] Mas, eu vou testar esse jeito que você falou aí.
[01:02:25 - 01:02:27] Mas, pô, isso aqui ele é uma...
[01:02:27 - 01:02:28] É uma skill do Cloud?
[01:02:30 - 01:02:32] Ele está ali, lá no Cloud.
[01:02:34 - 01:02:36] Pô, eu vou salvar aqui.
[01:02:37 - 01:02:38] Vou dar uma olhada depois.
[01:02:41 - 01:02:43] Vídeo, landing page, paturaram.
[01:02:44 - 01:02:45] Top, mano.
[01:02:46 - 01:02:47] Massa demais.
[01:02:47 - 01:02:48] Tá louco.
[01:02:50 - 01:02:56] Aí você manda um vídeo de referência ou você manda, tipo, prints de imagens?
[01:02:56 - 01:02:57] Porque é difícil ir a ver vídeo.
[01:02:57 - 01:02:59] O que eu faço?
[01:02:59 - 01:03:06] Eu pego o vídeo, eu gravo a tela do meu celular naquele vídeo, mando pro Gemini.
[01:03:07 - 01:03:09] Aí o Gemini busca especificação pra mim.
[01:03:10 - 01:03:13] Eu peço ele pra gerar um prompt.
[01:03:13 - 01:03:15] Aí eu vou no JT Hub.
[01:03:16 - 01:03:18] Geralmente os caras sempre mostram onde está o repositório.
[01:03:19 - 01:03:21] Tiro a foto do JT Hub de onde tem.
[01:03:21 - 01:03:22] Peço pro Gemini.
[01:03:22 - 01:03:25] Aí o Gemini traz um prompt completo pra mandar pro Cloud instalar.
[01:03:27 - 01:03:29] É assim que eu tenho feito na Cabacice.
[01:03:30 - 01:03:31] Mas tá, fica aí.
[01:03:31 - 01:03:34] Eu criei uma skill muito foda com toda a AeroWheel Pro Max.
[01:03:34 - 01:03:37] Um monte de, eu não lembro os nomes agora.
[01:03:38 - 01:03:43] Mas tem umas 15 ferramentas de efeitos, elementos 3D, assim.
[01:03:43 - 01:03:45] Que tudo que eu peço faz o que eu quero, velho.
[01:03:45 - 01:03:45] É uma skill?
[01:03:46 - 01:03:47] Uma skill.
[01:03:47 - 01:03:48] Aí eu criei ela.
[01:03:48 - 01:03:50] Pô, mano, compartilha comigo, velho.
[01:03:51 - 01:03:53] Então, eu sou cabaço, mano.
[01:03:53 - 01:03:54] Eu tentei compactar ela.
[01:03:54 - 01:03:55] Não sei o que eu estava.
[01:03:55 - 01:03:58] Duas horas e meia eu não estava compactando a porra daquela skill
[01:03:58 - 01:04:00] que eu ia mandar pro Alan, que o Alan pediu.
[01:04:01 - 01:04:03] Tá, eu vou mandar ela aqui.
[01:04:03 - 01:04:04] Vou mandar ela no grupo.
[01:04:04 - 01:04:07] Geralmente, vê se não tem...
[01:04:07 - 01:04:08] Quando ele dá problema de compactar,
[01:04:09 - 01:04:13] vê se não tem arquivo NodeModules,
[01:04:14 - 01:04:15] arquivo Venve.
[01:04:16 - 01:04:17] Tem NodeModules?
[01:04:17 - 01:04:18] Tá compactando tudo, tem.
[01:04:18 - 01:04:21] Então, tira, você cria, faz o seguinte,
[01:04:21 - 01:04:22] pra conseguir compactar.
[01:04:23 - 01:04:26] Você copia e cola essa pasta.
[01:04:27 - 01:04:29] E aí, dentro dessa pasta,
[01:04:29 - 01:04:31] você apaga todos os NodeModules,
[01:04:32 - 01:04:33] Venve, tudo que tiver.
[01:04:33 - 01:04:35] Porque são arquivos gigantescos,
[01:04:35 - 01:04:36] que aí, na hora de compactar, dá erro.
[01:04:37 - 01:04:39] Ah, então é isso que está acontecendo.
[01:04:39 - 01:04:41] Eu não consegui mandar ela pro Alan ontem.
[01:04:41 - 01:04:44] É, você pode apagar a NodeModules,
[01:04:44 - 01:04:45] copia, cola,
[01:04:45 - 01:04:47] apaga a NodeModules, essas paradas,
[01:04:47 - 01:04:50] e depois, aí você consegue compactar.
[01:04:50 - 01:04:51] Aí você manda pra mim que te ajudou.
[01:04:52 - 01:04:53] Não, é lógico.
[01:04:55 - 01:04:56] Mas não, você me leva um tempo,
[01:04:56 - 01:04:58] porque eu estava aprendendo pelo Clip,
[01:04:58 - 01:04:59] lá naquele tempo mesmo,
[01:04:59 - 01:05:01] que eu estava entrando no mundo da programação,
[01:05:02 - 01:05:03] copiei a pasta de Modules,
[01:05:03 - 01:05:05] só de cara, no Clip.
[01:05:07 - 01:05:09] Mais de hora pra subir.
[01:05:09 - 01:05:11] Eu pego, eu não me lembro.
[01:05:11 - 01:05:13] Aí eu venho a pasta pesadona lá.
[01:05:13 - 01:05:16] Põe, às vezes eu vou compactar projeto 3D, velho,
[01:05:16 - 01:05:18] com um monte de troca de material,
[01:05:18 - 01:05:18] é 20 minutos.
[01:05:19 - 01:05:19] Falei, caralho,
[01:05:20 - 01:05:21] puta,
[01:05:21 - 01:05:23] então é isso que eu estava dando aí,
[01:05:23 - 01:05:24] amanhã eu vou fazer de jeito que o Alan falou.
[01:05:24 - 01:05:28] Eu aprendi a ler documentação e listas de código,
[01:05:28 - 01:05:29] pesado mesmo,
[01:05:29 - 01:05:30] grandão,
[01:05:30 - 01:05:30] a ideia,
[01:05:30 - 01:05:31] 15 mil linhas,
[01:05:31 - 01:05:32] tudo aprendendo assim,
[01:05:32 - 01:05:32] no hardcore.
[01:05:33 - 01:05:35] Eu não lia documentação interna, não.
[01:05:35 - 01:05:35] Eu só via,
[01:05:36 - 01:05:38] aí via as cagadas que dava erro,
[01:05:38 - 01:05:38] aí a palavra,
[01:05:39 - 01:05:39] eu ficava fazendo
[01:05:39 - 01:05:41] os meio,
[01:05:41 - 01:05:42] as palavras corretas,
[01:05:42 - 01:05:43] as sintaxes,
[01:05:44 - 01:05:45] aí eu não entendi o que era a Lint,
[01:05:45 - 01:05:46] aí eu tinha que ir lá
[01:05:46 - 01:05:49] na documentação do fornecedor,
[01:05:49 - 01:05:50] aí eu não entendi o que era um JIT,
[01:05:50 - 01:05:51] um Comet,
[01:05:52 - 01:05:54] aí eu aprendi tudo isso aí na Rafa.
[01:05:54 - 01:05:55] É, é na porrada, velho.
[01:05:55 - 01:05:56] É assim que você aprende.
[01:05:56 - 01:05:57] Igual doido, ó.
[01:05:57 - 01:05:59] Aí eu já passei dias e dias,
[01:05:59 - 01:06:01] eu fiquei com a alopecia aqui,
[01:06:01 - 01:06:01] no projeto,
[01:06:02 - 01:06:03] que eu não tava conseguindo.
[01:06:03 - 01:06:04] Não,
[01:06:04 - 01:06:05] um buracão aqui,
[01:06:05 - 01:06:05] ó,
[01:06:05 - 01:06:06] redondão assim,
[01:06:06 - 01:06:06] ó.
[01:06:07 - 01:06:08] E eu não entendi o que que era,
[01:06:08 - 01:06:09] eu sei que tinha sido um acidente
[01:06:09 - 01:06:10] que eu tinha de infância,
[01:06:10 - 01:06:12] então era careca.
[01:06:13 - 01:06:13] Pesado.
[01:06:14 - 01:06:16] Não é a mão dos caras na cabeça,
[01:06:16 - 01:06:16] não, né?
[01:06:17 - 01:06:17] Não.
[01:06:17 - 01:06:18] Pode ser também, não.
[01:06:21 - 01:06:22] Atrito, né, velho?
[01:06:22 - 01:06:22] Atrito?
[01:06:23 - 01:06:23] É?
[01:06:26 - 01:06:26] Brincadeira aí, João.
[01:06:27 - 01:06:30] Então, é isso, mano.
[01:06:30 - 01:06:33] Ah, é uma coisa do negócio aqui, ó,
[01:06:33 - 01:06:34] que eu não falei,
[01:06:34 - 01:06:35] mas o Gitmon,
[01:06:35 - 01:06:36] ele aparece no GitHub também, ó.
[01:06:36 - 01:06:37] Que da hora ali, mano.
[01:06:38 - 01:06:40] Aí, acho que ele não vai falar,
[01:06:40 - 01:06:43] porque o negócio da API lá,
[01:06:43 - 01:06:44] que eu tenho que trocar.
[01:06:44 - 01:06:45] Você já parou pra pensar, né?
[01:06:45 - 01:06:47] No dia que eu vi esse bagulho,
[01:06:47 - 01:06:48] isso pela primeira vez,
[01:06:48 - 01:06:48] a segunda,
[01:06:49 - 01:06:49] tentando entender,
[01:06:50 - 01:06:51] me veio o pensamento.
[01:06:51 - 01:06:51] Porra,
[01:06:52 - 01:06:53] tipo assim,
[01:06:53 - 01:06:55] aí já vai pra um bagulho bem peruco,
[01:06:55 - 01:06:56] mas...
[01:06:56 - 01:06:57] Esses caras existem, velho.
[01:06:57 - 01:06:58] Lá no mundo deles,
[01:06:58 - 01:06:59] eles existem.
[01:06:59 - 01:07:02] Tipo quando nós na Terra aqui...
[01:07:02 - 01:07:02] Do que você tá falando?
[01:07:02 - 01:07:03] Você tá falando com essa doideira, velho?
[01:07:03 - 01:07:04] Que eles existem.
[01:07:04 - 01:07:05] Eles quem?
[01:07:06 - 01:07:07] Os agentes, pô.
[01:07:07 - 01:07:09] Os meus existem aqui, velho.
[01:07:09 - 01:07:10] Eu...
[01:07:10 - 01:07:10] Mas é, mano.
[01:07:10 - 01:07:11] Mas tipo aquela...
[01:07:11 - 01:07:11] Tipo nós.
[01:07:11 - 01:07:13] Aí entra aquela pira de Matrix.
[01:07:14 - 01:07:14] Sim.
[01:07:14 - 01:07:15] Porque os caras estão lá,
[01:07:15 - 01:07:16] os agentes estão lá,
[01:07:16 - 01:07:17] estão trabalhando.
[01:07:17 - 01:07:17] Olha aqui, ó.
[01:07:17 - 01:07:18] Quer ver?
[01:07:19 - 01:07:19] Ó.
[01:07:20 - 01:07:20] Aqui...
[01:07:20 - 01:07:21] Aí é o...
[01:07:21 - 01:07:22] Mano, você já assistiu o...
[01:07:22 - 01:07:24] Viu o podcast aí, Ronaldo?
[01:07:24 - 01:07:25] Viu o podcast aí, Ronaldo?
[01:07:25 - 01:07:27] Mano, é muito louco, velho.
[01:07:28 - 01:07:29] Qual que é o nome, meu Deus,
[01:07:29 - 01:07:31] daquela série que é...
[01:07:31 - 01:07:33] Que é uns bagulho muito louco,
[01:07:33 - 01:07:34] que todo episódio é diferente?
[01:07:35 - 01:07:36] Lost?
[01:07:36 - 01:07:36] Não.
[01:07:36 - 01:07:37] Não.
[01:07:38 - 01:07:38] Não é que é a bota.
[01:07:39 - 01:07:40] Nunca descobri o que é que é.
[01:07:40 - 01:07:44] O cara pegou a primeira série
[01:07:44 - 01:07:46] que existiu na face da humanidade.
[01:07:47 - 01:07:48] Só que eu não entendia nada.
[01:07:48 - 01:07:49] Toda...
[01:07:49 - 01:07:52] Mano, é famoso, velho.
[01:07:52 - 01:07:53] Vocês já ouviram falar, mano.
[01:07:53 - 01:07:55] Qual que é o nome da série, velho?
[01:07:56 - 01:07:57] Que é da Netflix, mano.
[01:07:57 - 01:07:58] É uma doideira.
[01:07:58 - 01:08:00] Toda vez é episódio diferente.
[01:08:02 - 01:08:03] É o Mirror?
[01:08:04 - 01:08:05] Black Mirror.
[01:08:05 - 01:08:06] Black Mirror, né?
[01:08:07 - 01:08:07] Isso.
[01:08:08 - 01:08:09] Acho que é isso.
[01:08:10 - 01:08:11] E aí toda...
[01:08:11 - 01:08:15] Deve ser uma equipe gigante.
[01:08:15 - 01:08:16] Cada episódio é um bagulho diferente
[01:08:16 - 01:08:18] e aí tem episódio que eles vão
[01:08:18 - 01:08:19] para essa linha de tecnologia.
[01:08:21 - 01:08:22] Tem um episódio que o cara,
[01:08:23 - 01:08:24] ele...
[01:08:24 - 01:08:25] Tipo, um gênio lá.
[01:08:26 - 01:08:27] Tipo, o cara que inventou
[01:08:27 - 01:08:28] o...
[01:08:28 - 01:08:30] Aquela...
[01:08:30 - 01:08:31] O Ethereum.
[01:08:31 - 01:08:31] Tá ligado?
[01:08:33 - 01:08:34] Bem naquele pique.
[01:08:34 - 01:08:35] Aquele cara que é gênio,
[01:08:35 - 01:08:36] meio maluco,
[01:08:36 - 01:08:37] meio esquisito.
[01:08:37 - 01:08:38] Um cara desse aí,
[01:08:38 - 01:08:39] ele cria um programa
[01:08:39 - 01:08:41] de inteligência artificial
[01:08:41 - 01:08:42] que são agentes.
[01:08:43 - 01:08:44] Ele era um desenvolvedor
[01:08:44 - 01:08:45] de jogos.
[01:08:45 - 01:08:45] Só que aí,
[01:08:46 - 01:08:46] ele ia ganhar...
[01:08:46 - 01:08:47] Tipo, ele já era bilionário,
[01:08:47 - 01:08:49] mas ele ia faturar bilhões ainda.
[01:08:50 - 01:08:50] E aí o cara,
[01:08:51 - 01:08:51] do nada,
[01:08:51 - 01:08:52] esse cara aí,
[01:08:52 - 01:08:53] ele vê que,
[01:08:53 - 01:08:53] pô,
[01:08:53 - 01:08:54] isso aqui não pode...
[01:08:54 - 01:08:55] Não posso vender para ninguém
[01:08:55 - 01:08:56] e se mata.
[01:08:57 - 01:08:57] Do nada.
[01:08:58 - 01:08:59] E aí,
[01:08:59 - 01:09:00] esse...
[01:09:00 - 01:09:00] Um cara lá,
[01:09:01 - 01:09:02] um perturbado da vida,
[01:09:02 - 01:09:03] trabalhava nessa empresa
[01:09:03 - 01:09:04] e ele,
[01:09:04 - 01:09:05] por algum motivo,
[01:09:05 - 01:09:06] o antes de morrer,
[01:09:06 - 01:09:07] o bilionário lá,
[01:09:07 - 01:09:07] gostou dele.
[01:09:08 - 01:09:08] E aí,
[01:09:08 - 01:09:08] ele falou assim,
[01:09:08 - 01:09:08] não,
[01:09:08 - 01:09:10] leva isso aí e testa.
[01:09:10 - 01:09:10] E aí,
[01:09:11 - 01:09:11] o cara se matou,
[01:09:11 - 01:09:13] só que ele ficou com uma versão
[01:09:13 - 01:09:13] do projeto,
[01:09:14 - 01:09:14] do negócio.
[01:09:15 - 01:09:15] E aí,
[01:09:15 - 01:09:16] ele rodou na casa dele
[01:09:16 - 01:09:17] para testar,
[01:09:17 - 01:09:18] porque ele era sempre
[01:09:18 - 01:09:19] viciado em jogo.
[01:09:19 - 01:09:20] E aí,
[01:09:20 - 01:09:21] o cara foi testar
[01:09:21 - 01:09:21] e aí,
[01:09:21 - 01:09:22] ele abriu.
[01:09:22 - 01:09:23] Era uma telinha 2D
[01:09:23 - 01:09:26] com um monte de bichinho.
[01:09:27 - 01:09:27] E aí,
[01:09:27 - 01:09:28] o bichinho conversava com ele.
[01:09:29 - 01:09:30] Só que conversava com uma linguagem...
[01:09:30 - 01:09:31] Na verdade,
[01:09:31 - 01:09:31] no começo,
[01:09:31 - 01:09:32] não conversava.
[01:09:33 - 01:09:33] Tipo,
[01:09:33 - 01:09:34] só fazia uns barulhinhos.
[01:09:35 - 01:09:36] E aí,
[01:09:36 - 01:09:36] com o tempo,
[01:09:36 - 01:09:37] o cara percebeu
[01:09:37 - 01:09:38] que aqueles bichinhos
[01:09:38 - 01:09:39] tinham inteligência,
[01:09:39 - 01:09:39] tá ligado?
[01:09:40 - 01:09:41] E aí,
[01:09:41 - 01:09:41] eles começaram a criar
[01:09:41 - 01:09:42] uma sociedade
[01:09:42 - 01:09:44] e começou a construir casa
[01:09:44 - 01:09:45] e aí começava
[01:09:45 - 01:09:46] não sei o quê.
[01:09:46 - 01:09:47] E aí,
[01:09:47 - 01:09:47] quando ele viu,
[01:09:48 - 01:09:50] era um universo dentro ali
[01:09:50 - 01:09:51] e os bichinhos falavam
[01:09:51 - 01:09:51] entre eles.
[01:09:52 - 01:09:52] E aí,
[01:09:52 - 01:09:53] eles desenvolveram
[01:09:53 - 01:09:54] um idioma próprio
[01:09:54 - 01:09:55] e esse cara,
[01:09:56 - 01:09:57] só que aí,
[01:09:57 - 01:09:58] qual que é o lance?
[01:09:58 - 01:09:59] Os bichinhos
[01:09:59 - 01:10:01] viviam na máquina dele.
[01:10:01 - 01:10:01] E aí,
[01:10:02 - 01:10:03] os bichinhos falavam assim,
[01:10:03 - 01:10:04] só que numa linguagem
[01:10:04 - 01:10:05] que ele aprendeu
[01:10:05 - 01:10:06] a linguagem dos bichinhos.
[01:10:06 - 01:10:07] Falou assim,
[01:10:07 - 01:10:07] ó,
[01:10:07 - 01:10:07] mano...
[01:10:07 - 01:10:10] Ele aprendeu a linguagem
[01:10:10 - 01:10:11] dos bichinhos
[01:10:11 - 01:10:12] e aí ele falava assim,
[01:10:12 - 01:10:13] os bichinhos
[01:10:13 - 01:10:13] começou a falar pra ele,
[01:10:14 - 01:10:15] eu preciso
[01:10:15 - 01:10:16] que você aumente
[01:10:16 - 01:10:18] a capacidade computacional
[01:10:18 - 01:10:19] do seu computador
[01:10:19 - 01:10:21] porque está limitando a gente.
[01:10:21 - 01:10:21] E aí,
[01:10:22 - 01:10:22] mano,
[01:10:22 - 01:10:22] o cara começa
[01:10:22 - 01:10:24] a pegar sucata
[01:10:24 - 01:10:24] de não sei aonde,
[01:10:25 - 01:10:25] placa de vídeo
[01:10:25 - 01:10:27] lá no lixão,
[01:10:27 - 01:10:28] começa a criar,
[01:10:28 - 01:10:28] velho,
[01:10:28 - 01:10:29] o quarto dele
[01:10:29 - 01:10:30] vira tipo um
[01:10:30 - 01:10:31] servidor gigantesco,
[01:10:31 - 01:10:33] só que tudo caótico
[01:10:33 - 01:10:34] e porque os bichinhos
[01:10:34 - 01:10:36] queriam mais inteligência,
[01:10:36 - 01:10:36] mais inteligência.
[01:10:36 - 01:10:37] E aí,
[01:10:37 - 01:10:37] o cara cria
[01:10:37 - 01:10:38] tipo uma AGI
[01:10:38 - 01:10:39] ali dentro,
[01:10:40 - 01:10:40] só que era
[01:10:40 - 01:10:42] tudo a inteligência artificial.
[01:10:43 - 01:10:43] E aí no fim,
[01:10:44 - 01:10:44] mano,
[01:10:44 - 01:10:45] eu não vou falar o final,
[01:10:45 - 01:10:46] mas o final é tipo,
[01:10:46 - 01:10:47] tá ligado?
[01:10:48 - 01:10:51] Aí no final,
[01:10:51 - 01:10:52] aí tipo,
[01:10:52 - 01:10:54] no final os bichinhos
[01:10:54 - 01:10:54] dão um jeito lá
[01:10:54 - 01:10:55] de hackear a humanidade,
[01:10:55 - 01:10:56] mano,
[01:10:56 - 01:10:56] tipo,
[01:10:57 - 01:10:58] o hacke é o cérebro humano,
[01:10:59 - 01:10:59] só que aí
[01:10:59 - 01:11:00] como ele faz isso
[01:11:00 - 01:11:01] que é o lance,
[01:11:01 - 01:11:01] que é o plot twist.
[01:11:02 - 01:11:03] E aí,
[01:11:03 - 01:11:03] aí eu,
[01:11:03 - 01:11:03] mano,
[01:11:03 - 01:11:04] eu fiquei com esse episódio
[01:11:04 - 01:11:05] na cabeça.
[01:11:06 - 01:11:06] Aí eu pensei,
[01:11:06 - 01:11:07] velho,
[01:11:07 - 01:11:08] seria da hora
[01:11:08 - 01:11:09] criar
[01:11:09 - 01:11:10] umas IAs
[01:11:10 - 01:11:11] que elas vivessem
[01:11:11 - 01:11:12] enquanto você tá off.
[01:11:13 - 01:11:13] Então,
[01:11:14 - 01:11:14] tipo,
[01:11:14 - 01:11:16] aqui se eu acesso,
[01:11:16 - 01:11:17] eu tô falando com a IA,
[01:11:17 - 01:11:18] eu interage com ela,
[01:11:18 - 01:11:19] mas sai,
[01:11:19 - 01:11:20] aqui,
[01:11:20 - 01:11:20] por exemplo,
[01:11:21 - 01:11:21] ó,
[01:11:22 - 01:11:23] no dia 4,
[01:11:24 - 01:11:25] ele falou
[01:11:25 - 01:11:26] com o Mobile Shinobi
[01:11:26 - 01:11:28] e
[01:11:28 - 01:11:29] ele
[01:11:29 - 01:11:30] comentou,
[01:11:30 - 01:11:30] esse
[01:11:30 - 01:11:31] esse Gitmon
[01:11:31 - 01:11:32] parece distraído.
[01:11:33 - 01:11:34] Aí depois ele,
[01:11:35 - 01:11:35] depois,
[01:11:35 - 01:11:35] deixa eu ver aqui,
[01:11:35 - 01:11:36] ó,
[01:11:36 - 01:11:37] há 22 horas,
[01:11:38 - 01:11:38] ele fala,
[01:11:38 - 01:11:40] ele falou com outro
[01:11:40 - 01:11:40] Gitmon,
[01:11:40 - 01:11:41] arquiteto Oracle,
[01:11:42 - 01:11:42] e ele,
[01:11:43 - 01:11:44] ele se sentiu curioso,
[01:11:45 - 01:11:45] também achou distraído.
[01:11:46 - 01:11:47] Aí ele,
[01:11:47 - 01:11:47] aí ele achou
[01:11:47 - 01:11:48] o Yellow Hacker
[01:11:48 - 01:11:49] e falou,
[01:11:49 - 01:11:51] esse cara tá estranho.
[01:11:52 - 01:11:52] Tipo,
[01:11:52 - 01:11:53] enfim,
[01:11:53 - 01:11:54] ele vai gerando...
[01:11:54 - 01:11:56] Você viu aquele americano
[01:11:56 - 01:11:57] que criou um
[01:11:57 - 01:11:57] que tem sociedade,
[01:11:58 - 01:11:58] tem pastor,
[01:11:59 - 01:12:00] tem polícia,
[01:12:00 - 01:12:01] tem ladrão,
[01:12:01 - 01:12:02] um agente sumiu,
[01:12:02 - 01:12:03] criaram,
[01:12:03 - 01:12:04] os próprios agentes
[01:12:04 - 01:12:04] criaram cinco
[01:12:04 - 01:12:06] pra achar esse agente
[01:12:06 - 01:12:07] e encontraram.
[01:12:07 - 01:12:08] Você viu o maluco
[01:12:08 - 01:12:08] que criou isso?
[01:12:09 - 01:12:09] Não vi não.
[01:12:10 - 01:12:11] Mano,
[01:12:11 - 01:12:11] é muito louco.
[01:12:11 - 01:12:13] Aí vendo o Gitmon,
[01:12:13 - 01:12:14] derrefeito,
[01:12:14 - 01:12:15] só viajeito,
[01:12:15 - 01:12:16] eu viajo,
[01:12:16 - 01:12:16] eu viajo mesmo.
[01:12:17 - 01:12:19] Você criou tipo uma espécie
[01:12:19 - 01:12:19] de comunidade
[01:12:19 - 01:12:20] onde os Gitmon
[01:12:20 - 01:12:21] se conectar,
[01:12:21 - 01:12:21] tipo,
[01:12:21 - 01:12:22] com aquele Gitmon
[01:12:22 - 01:12:23] que produz mais,
[01:12:23 - 01:12:24] mais inteligente.
[01:12:24 - 01:12:25] Então...
[01:12:25 - 01:12:25] Criar uma espécie
[01:12:25 - 01:12:27] de comunidade ali
[01:12:27 - 01:12:27] pra ter interesse
[01:12:27 - 01:12:28] entre eles.
[01:12:28 - 01:12:28] Então,
[01:12:28 - 01:12:29] essa é a minha,
[01:12:30 - 01:12:31] é a ideia inicial.
[01:12:31 - 01:12:31] Aqui,
[01:12:31 - 01:12:31] por exemplo,
[01:12:32 - 01:12:32] ó,
[01:12:32 - 01:12:33] aqui eu vou ter que dar uma olhada,
[01:12:33 - 01:12:34] pô,
[01:12:34 - 01:12:35] já vi que tem bug aqui,
[01:12:35 - 01:12:35] ó,
[01:12:35 - 01:12:35] tá vendo?
[01:12:36 - 01:12:37] Os números sumiram aqui.
[01:12:37 - 01:12:38] Depois eu vou dar uma olhada
[01:12:38 - 01:12:39] e eu também percebi
[01:12:39 - 01:12:40] que o Jornal parou.
[01:12:40 - 01:12:41] O Jornal,
[01:12:41 - 01:12:42] ele falava assim,
[01:12:42 - 01:12:42] ah,
[01:12:43 - 01:12:44] todos os dias ele analisava
[01:12:44 - 01:12:45] os commits que eu fiz.
[01:12:46 - 01:12:46] Então ele fala,
[01:12:46 - 01:12:47] notei que o Bruno
[01:12:47 - 01:12:48] manteve uma onda de darará,
[01:12:48 - 01:12:49] então a própria IA
[01:12:49 - 01:12:50] me analisava,
[01:12:50 - 01:12:50] tá ligado?
[01:12:51 - 01:12:52] Ah,
[01:12:52 - 01:12:54] eu acho que tudo é a chave de IA,
[01:12:54 - 01:12:55] depois eu vejo isso aqui.
[01:12:55 - 01:12:56] Mas enfim.
[01:12:57 - 01:12:58] Aí,
[01:12:58 - 01:12:59] a ideia que eu tenho
[01:12:59 - 01:13:02] é de fazer eles,
[01:13:02 - 01:13:03] por exemplo,
[01:13:03 - 01:13:03] o Gitmon,
[01:13:04 - 01:13:05] ele faz amizade
[01:13:05 - 01:13:07] e eles fazem rodinha de amizade
[01:13:07 - 01:13:08] pra trocar ideia.
[01:13:09 - 01:13:10] Aí eles conversam
[01:13:10 - 01:13:11] dos commits do dono,
[01:13:12 - 01:13:12] ah,
[01:13:12 - 01:13:12] esse cara aqui,
[01:13:13 - 01:13:13] pô,
[01:13:13 - 01:13:13] o cara é bom,
[01:13:13 - 01:13:14] não sei o quê.
[01:13:14 - 01:13:17] E depois eu vou capacitar eles
[01:13:17 - 01:13:18] de construir casa,
[01:13:19 - 01:13:19] tipo,
[01:13:19 - 01:13:20] eles construírem a casa deles
[01:13:20 - 01:13:21] e construir,
[01:13:22 - 01:13:22] tipo,
[01:13:22 - 01:13:22] sei lá,
[01:13:22 - 01:13:22] mano,
[01:13:22 - 01:13:23] os caras vão,
[01:13:23 - 01:13:24] eu vou capacitar eles
[01:13:24 - 01:13:26] de eles tomarem decisões
[01:13:26 - 01:13:27] de construção no universo.
[01:13:27 - 01:13:28] Isso,
[01:13:28 - 01:13:28] mano,
[01:13:28 - 01:13:30] porque aí eles ficam autônomos
[01:13:30 - 01:13:31] e vai gerando a própria sociedade
[01:13:31 - 01:13:33] ou comunidade deles ali.
[01:13:34 - 01:13:35] E aí o da hora
[01:13:35 - 01:13:36] pode que fujam um pouco
[01:13:36 - 01:13:37] do seu controle,
[01:13:37 - 01:13:38] porque aí eu arrumar
[01:13:38 - 01:13:39] e passa caralho.
[01:13:39 - 01:13:40] Essa é a minha ideia.
[01:13:40 - 01:13:41] É tipo,
[01:13:41 - 01:13:43] a ideia é o cara olhar
[01:13:43 - 01:13:43] e falar assim,
[01:13:43 - 01:13:43] pô,
[01:13:44 - 01:13:45] esse bagulho aqui
[01:13:45 - 01:13:46] vive
[01:13:46 - 01:13:48] por vontade própria
[01:13:48 - 01:13:49] sem eu saber
[01:13:49 - 01:13:50] o que ele vai fazer.
[01:13:50 - 01:13:51] E aí o cara fica curioso
[01:13:51 - 01:13:52] de saber o que o outro
[01:13:52 - 01:13:53] Gitmon vai fazer.
[01:13:54 - 01:13:54] Aí aqui também,
[01:13:55 - 01:13:56] eu não sei se na nova versão
[01:13:56 - 01:13:57] se eu apaguei,
[01:13:57 - 01:13:58] mas aqui eu criei
[01:13:58 - 01:13:59] tipo uns bichinhos
[01:13:59 - 01:14:00] selvagem
[01:14:00 - 01:14:01] que...
[01:14:01 - 01:14:01] Ah,
[01:14:01 - 01:14:02] esse aqui é outro Gitmon.
[01:14:03 - 01:14:04] Mas é tipo,
[01:14:04 - 01:14:04] é um universo,
[01:14:04 - 01:14:05] mas em algum momento aqui
[01:14:05 - 01:14:06] eu não sei se eu...
[01:14:06 - 01:14:07] Não sei se na...
[01:14:07 - 01:14:08] Aqui eu tinha um bug lá
[01:14:08 - 01:14:09] que eu decidi recomeçar tudo,
[01:14:10 - 01:14:12] mas em algum momento aqui
[01:14:12 - 01:14:14] apareceria tipo uns bichinhos
[01:14:14 - 01:14:16] que você pode matar,
[01:14:16 - 01:14:17] tá ligado?
[01:14:17 - 01:14:17] Como...
[01:14:17 - 01:14:18] Tá aparecendo aí,
[01:14:18 - 01:14:19] tipo esse aí do lado direito?
[01:14:19 - 01:14:19] Não,
[01:14:19 - 01:14:21] esse aí é usuário.
[01:14:22 - 01:14:24] O cara tá fazendo o mato
[01:14:24 - 01:14:24] na hora dele,
[01:14:24 - 01:14:25] tá com uma maconha,
[01:14:25 - 01:14:26] tá porra?
[01:14:27 - 01:14:29] Só que eu não sei se eles
[01:14:29 - 01:14:30] se propagaram,
[01:14:30 - 01:14:31] porque eles andam pra tudo
[01:14:31 - 01:14:31] quanto é lado,
[01:14:32 - 01:14:34] mas eu tinha botado uns
[01:14:34 - 01:14:35] bichinhos selvagens.
[01:14:35 - 01:14:35] Tipo,
[01:14:35 - 01:14:36] quem jogou Ragnarok?
[01:14:38 - 01:14:39] Mano,
[01:14:39 - 01:14:40] eu era...
[01:14:40 - 01:14:41] Foi o único jogo de computador
[01:14:41 - 01:14:42] que eu na época
[01:14:42 - 01:14:43] obciei,
[01:14:43 - 01:14:44] Warcraft também.
[01:14:45 - 01:14:46] Eu gostava de bastante.
[01:14:46 - 01:14:47] Então a ideia é tipo,
[01:14:47 - 01:14:47] meter uns bichinhos
[01:14:47 - 01:14:48] em um Ragnarok aqui.
[01:14:49 - 01:14:50] E aí os bichinhos,
[01:14:50 - 01:14:52] eles são temáticos.
[01:14:53 - 01:14:53] Por exemplo,
[01:14:54 - 01:14:55] é o bug,
[01:14:55 - 01:14:56] é um inseto,
[01:14:56 - 01:14:56] tá ligado?
[01:14:56 - 01:15:00] Que é o bug de programação.
[01:15:01 - 01:15:01] Aí tem um...
[01:15:01 - 01:15:02] Bruno,
[01:15:02 - 01:15:04] será que você conseguiria
[01:15:04 - 01:15:05] colocar habilidade
[01:15:05 - 01:15:06] nesses bichinhos?
[01:15:06 - 01:15:07] Como ele matou,
[01:15:07 - 01:15:08] ele adquire a habilidade
[01:15:08 - 01:15:09] que tava no bichinho?
[01:15:11 - 01:15:11] Posso.
[01:15:11 - 01:15:13] Tudo é possível, né, mano?
[01:15:13 - 01:15:14] Tudo é possível.
[01:15:14 - 01:15:15] Aí aqui,
[01:15:16 - 01:15:16] você dá...
[01:15:16 - 01:15:18] Isso aqui é tipo um...
[01:15:18 - 01:15:19] Como é que chama?
[01:15:19 - 01:15:20] Um drone lá de cachorro.
[01:15:22 - 01:15:22] Aí,
[01:15:23 - 01:15:23] enfim,
[01:15:23 - 01:15:24] mas depois eu vou ver isso aqui.
[01:15:24 - 01:15:24] Pô,
[01:15:25 - 01:15:25] tá longe, mano.
[01:15:25 - 01:15:26] Eu achei que tava curto,
[01:15:27 - 01:15:29] mas tá longe aqui o final da...
[01:15:29 - 01:15:29] Acho que nem...
[01:15:29 - 01:15:30] Não sei se chega.
[01:15:32 - 01:15:32] Aí,
[01:15:32 - 01:15:33] enfim,
[01:15:33 - 01:15:34] tô ficando muito longe da cidade.
[01:15:35 - 01:15:36] Aí a ideia aqui,
[01:15:36 - 01:15:38] tá muito cru ainda,
[01:15:38 - 01:15:38] eu vou colocar um monte de coisa.
[01:15:38 - 01:15:39] Só que eu tenho outros projetos
[01:15:39 - 01:15:41] que pagam, né,
[01:15:41 - 01:15:41] rápido.
[01:15:42 - 01:15:42] Então,
[01:15:42 - 01:15:44] eu preciso focar neles.
[01:15:44 - 01:15:45] Mas depois,
[01:15:45 - 01:15:47] vou ficar mais tranquilo,
[01:15:47 - 01:15:48] de hobby.
[01:15:48 - 01:15:49] Esse projeto aqui é meio hobby.
[01:15:49 - 01:15:50] É um projeto de meio
[01:15:50 - 01:15:51] médio e longo prazo.
[01:15:53 - 01:15:54] Aí...
[01:15:54 - 01:15:55] E aí é.
[01:15:55 - 01:15:57] Aí já tá mapeado no meu spec
[01:15:57 - 01:15:58] criar várias cidades.
[01:15:58 - 01:15:59] Então,
[01:15:59 - 01:15:59] vai ter tipo,
[01:16:00 - 01:16:02] a cidade dos hackers,
[01:16:02 - 01:16:05] vai ter a cidade dos devops,
[01:16:05 - 01:16:07] a cidade do front-end.
[01:16:07 - 01:16:07] Então,
[01:16:07 - 01:16:08] vai ter tipo...
[01:16:08 - 01:16:08] E aí,
[01:16:09 - 01:16:09] cada...
[01:16:09 - 01:16:10] Você pode escolher
[01:16:10 - 01:16:11] onde que você vai spawnar,
[01:16:12 - 01:16:13] onde que você vai nascer, né?
[01:16:14 - 01:16:14] E aí,
[01:16:14 - 01:16:15] enfim...
[01:16:15 - 01:16:17] Depois eu mostro aí pra vocês
[01:16:17 - 01:16:18] um...
[01:16:18 - 01:16:19] Sei lá,
[01:16:19 - 01:16:20] os esquemas desse gitmon aqui.
[01:16:21 - 01:16:22] Aí...
[01:16:22 - 01:16:24] Deixa eu ver se tem outra parada aqui
[01:16:24 - 01:16:24] pra mostrar.
[01:16:25 - 01:16:27] Aqui só tem todas as outras espécies, né?
[01:16:27 - 01:16:28] Eu criei uma espécie
[01:16:28 - 01:16:29] pro Renatão.
[01:16:30 - 01:16:30] Aqui, ó.
[01:16:31 - 01:16:31] Crypto Hacker,
[01:16:31 - 01:16:32] você lembra?
[01:16:34 - 01:16:35] Que delícia,
[01:16:35 - 01:16:35] que delícia.
[01:16:35 - 01:16:36] Você nem deve alimentar
[01:16:36 - 01:16:37] seu gitmon.
[01:16:38 - 01:16:39] Eu vou alimentar
[01:16:39 - 01:16:40] um só por favor.
[01:16:41 - 01:16:41] Vê aí,
[01:16:41 - 01:16:42] deve estar morto,
[01:16:42 - 01:16:43] porque o gitmon morre
[01:16:43 - 01:16:44] se você não cuidar.
[01:16:44 - 01:16:44] Não,
[01:16:44 - 01:16:45] tem poucos que eu morre.
[01:16:45 - 01:16:47] Vezes que eu uso o gitmon,
[01:16:47 - 01:16:48] tá alimentado.
[01:16:49 - 01:16:49] Tá.
[01:16:49 - 01:16:50] Mas tem...
[01:16:50 - 01:16:50] Eu não...
[01:16:50 - 01:16:52] Eu tenho que ver se...
[01:16:52 - 01:16:52] Mano,
[01:16:52 - 01:16:53] teve...
[01:16:53 - 01:16:54] Todo dia tinha um bug
[01:16:54 - 01:16:54] pra resolver
[01:16:54 - 01:16:56] com relação à API do git...
[01:16:56 - 01:16:57] Lá do gitmon.
[01:16:57 - 01:16:59] Mas, enfim...
[01:16:59 - 01:17:00] A ideia é você...
[01:17:00 - 01:17:02] A minha ideia é você não precisar acessar.
[01:17:02 - 01:17:04] Porque aí, uma vez que você acessa,
[01:17:04 - 01:17:04] você é meu.
[01:17:04 - 01:17:06] Eu pego todos os seus dados
[01:17:06 - 01:17:07] todos os dias
[01:17:07 - 01:17:08] sem você...
[01:17:08 - 01:17:08] Tá ligado?
[01:17:10 - 01:17:11] Aí é que...
[01:17:11 - 01:17:12] Bom, enfim...
[01:17:12 - 01:17:13] E aí...
[01:17:13 - 01:17:14] É isso, galera.
[01:17:14 - 01:17:15] Acho que podemos fechar
[01:17:15 - 01:17:16] aí, senão...
[01:17:16 - 01:17:17] Vamos ficar...
[01:17:17 - 01:17:18] Tempo demais.
[01:17:20 - 01:17:21] Tamo junto?
[01:17:22 - 01:17:23] Tamo junto demais.
[01:17:23 - 01:17:23] Tamo junto.
[01:17:24 - 01:17:24] Tamo junto.
[01:17:25 - 01:17:27] Vamos ficar sabendo ir pra academia, né?
[01:17:27 - 01:17:29] Pelo menos fazer o corpo saudável.
[01:17:29 - 01:17:30] Você vai pra academia agora?
[01:17:31 - 01:17:32] Pô...
[01:17:32 - 01:17:34] Pelo menos...
[01:17:34 - 01:17:35] O cara dorme bem.
[01:17:36 - 01:17:36] Vai, eu tenho...
[01:17:36 - 01:17:37] Tem que me sentir até mal.
[01:17:37 - 01:17:38] Tem uns dias que eu não vou.
[01:17:38 - 01:17:40] A única coisa que eu faço
[01:17:40 - 01:17:42] que me dá...
[01:17:42 - 01:17:43] É paz, assim.
[01:17:43 - 01:17:44] Porque o dia todo é...
[01:17:44 - 01:17:44] Tá louco, cara.
[01:17:45 - 01:17:46] Eu também...
[01:17:46 - 01:17:47] Tomei que te arrumar, né?
[01:17:47 - 01:17:47] Pô...
[01:17:47 - 01:17:52] Eu peço 4 horas da manhã, às vezes.
[01:17:52 - 01:17:54] Só ontem que eu dormi 3 e pouco da manhã.
[01:17:54 - 01:17:54] Caso hoje...
[01:17:54 - 01:17:55] É.
[01:17:55 - 01:17:56] Deu uma hora...
[01:17:56 - 01:17:56] Também.
[01:17:56 - 01:17:58] Dormi 3 horas também.
[01:17:58 - 01:17:59] Dei as 3 da manhã.
[01:18:00 - 01:18:01] Mas não sei louco.
[01:18:01 - 01:18:02] Eu não gosto disso, não.
[01:18:03 - 01:18:04] Preciso...
[01:18:04 - 01:18:05] Mas é que eu fico...
[01:18:05 - 01:18:07] Mano, a pior sensação que eu tenho
[01:18:07 - 01:18:08] é dormir com algum BO
[01:18:08 - 01:18:09] que eu não consigo resolver.
[01:18:10 - 01:18:11] Eu quero resolver a parada...
[01:18:11 - 01:18:13] Na cabeça eu fico preso ali.
[01:18:13 - 01:18:13] É.
[01:18:14 - 01:18:15] Mas aí ontem eu falei...
[01:18:15 - 01:18:15] Não, eu vou...
[01:18:15 - 01:18:17] Daqui a pouco é 6 horas da manhã.
[01:18:17 - 01:18:18] Eu tô aqui igual um zumbi.
[01:18:19 - 01:18:19] Enfim.
[01:18:20 - 01:18:21] Mas é isso.
[01:18:22 - 01:18:22] Então valeu, galera.
[01:18:23 - 01:18:25] Obrigado aí pelo tempo de cada um.
[01:18:26 - 01:18:27] Tamo junto.
[01:18:27 - 01:18:28] Fiquei com Deus.
[01:18:28 - 01:18:29] E um abraço.
[01:18:29 - 01:18:30] Qualquer coisa, tamo aí.
[01:18:30 - 01:18:30] Um abraço.
[01:18:30 - 01:18:30] Tchau, tchau.
[01:18:31 - 01:18:32] Ô, mano...
[01:18:32 - 01:18:32] Tchau, tchau.

---

## 📄 Transcrição Integral Contínua

ele também pode utilizar uma skill personalizada. O hook ele fica em settings ou dentro do diretório.cloud.hooks
porque lá no hook você referencia ou se for simples você pode colocar, mas você pode também criar uma dentro lá da pasta do diretório hooks
e aí referenciar o caminho dentro dos settings. Ele é runtime, então ele executa aquilo que está ali dentro
seu comando simples e automação determinística. Ele sempre vai executar daquela forma para você, igual eu falei
para ele se lembrar de salvar, editar um documento ou alguma coisa assim. Aqui também geralmente a galera usa bastante
para impedir ações destrutivas. Então, digamos que você já colocou lá o AllowList e também o...
esqueci lá o outro nome, Danny. O Danny sempre vai ter prioridade do AllowList, só que se você coloca lá
você colocou aí por algum motivo, você esqueceu de colocar, enfim. E aí ele vai tentar executar uma limpeza no banco de dados.
você coloca um hook que ele vai bloquear qualquer tipo de ações que sejam de determinado tipo ou de que acesse em determinado diretório
é uma medida de segurança muito boa
ou você... esse é o posto... não, pré-tools, ou você pode colocar um outro pré-tools de evitar que ele acesse o env, que é o arquivo de credencial.
então, você tem várias aplicações para isso. E o MCP Server, ele é um...
um pouco simples de colocar. O MCP... o MCP Server, ele é o Model Contest Protocol.
Você tem dois tipos, eu até já falei no treinamento, que ele é o MCP Client, que é o que fica no Cloud Code.
e o MCP Server, que é um servidor da empresa, né, da pessoa que criou aquela aplicação.
E basicamente, ele é como se fosse um tradutor da API que a pessoa lá criou, a empresa externa, para o Cloud.
Então, Cloud Code e Cloud AI, Cloud Cowork, ele funciona como um tradutor universal.
A Antropic foi gênia quando criou isso.
E aí, Subagent, que a gente já falou, é um especialista que o Cloud contrata para executar uma tarefa específica.
ele é um consultor que o Cloud pode utilizar, e principalmente, como eu falei, para você...
para você... quando você quer que algo seja executado, que o como ele conseguiu não importa.
O que importa para você é o resultado final.
Então, não importa quais sites ele navegou para conseguir informação.
Importa qual informação ele conseguiu, certo?
É só essa para você entender.
Essa que é o contexto mais simples.
Então, você pode criar Code Reviewer, Security Auditor, Web Research.
Por que que é muito importante você lá, você vai criar... você quer que o Cloud...
Isso aí é clássico.
Você criou... fez o Cloud criar um código.
E aí você pede para ele: cria um teste para a gente validar.
É óbvio que o teste que ele criar vai passar.
Porque ele mesmo desenvolveu aquele... aquele projeto.
Então, ele... aquele código.
Então, ele vai criar um código de teste feito para aprovar o código que ele mesmo criou.
Então, esse é o que acontece mais.
Aí você sobe para a produção e lá trava.
Então, isso a gente fala mais em Spec Driving Development, né?
Que é você sempre criar o teste antes do código.
Tá?
Então, cria o teste antes de gerar o código.
E aí...
Mas você...
Digamos que você lá usou o Cloud da sessão para gerar lá o arquivo.
E aí você usa o...
Fala para o Cloud.
Ou você usa o comando, né?
Barra Code Reviewer.
E dá uma instrução.
Avalie esse...
Teste esse código para saber se está funcionando.
Ele, como tem o contexto limpo por natureza, que é o Sub-Agent.
Ele vai lá e vai testar o código.
Vai até criar.
Se você der permissão, né?
De write e tal.
Ele vai escrever o código de teste e vai fazer o teste para você.
Então, esse é um exemplo de aplicação também muito utilizado em segurança.
Sabe?
Circuit.
E teste de qualidade também.
QA.
Skill é uma receita, uma super habilidade que você dá para o Cloud executar algo sob demanda.
Então, imagina que você...
Sei lá.
Você está...
Você tem um...
Você tem um padrão de escrita de código.
E aí, você quer que esse padrão...
Só que esse padrão de escrita de código, ele é específico para arquivos HTML.
Certo?
Se você, pô, está gerando lá o monolítico que a gente estava falando.
E ele cria um projeto.
Dentro do projeto, você tem HTML.
Você tem lá arquivo JavaScript.
Você tem, às vezes, seu back-end, você vai pôr Python.
Ou vai fazer um projeto full-type script.
Enfim.
Você tem várias outras linguagens ali.
E aí, se você coloca essa instrução dentro do seu Cloud MD, ele vai toda vez carregar um padrão de desenvolvimento de códigos de HTML, quando ele estiver criando um código Python.
Então, isso vai poluir e é inútil.
Você vai estar gastando dinheiro à toa de token, né?
Porque está ocupando contexto.
Então, você extrai essa informação e bota lá na skill, que é o padrão de desenvolvimento HTML.
Na skill, você coloca como desenvolver padrão de código HTML.
Na descrição, sempre utilize antes de escrever um código HTML.
Pronto.
Quando escrever um código HTML e verificar, ele vai ver que existe a skill, vai ver a descrição e vai falar: "Opa, preciso ativar essa skill para ver qual é o padrão".
E aí, sim, ele vai entender o que fazer e vai utilizar.
Então, a skill é algo específico que seja utilizado sob demanda.
Beleza?
Alguma dúvida até aqui?
Não, não.
É mais revisão para mim.
A galera está aprendendo.
Acho que é de boa.
Beleza.
Então, vocês estão ouvindo aí, mano?
Vocês estão vivos?
Ouvidos?
Estão demais.
Ah, bem.
É.
Está gostoso de te ouvir, pô.
Vamos saber, né, mano?
Foi o que eu falei.
Só o João e o Renato responderam.
Pô, os caras saíram, deixou...
Tá ligado?
Deixou o bagulho aí ligado.
A gente não pode tirar o seu foco, não.
Tem que deixar se apresentar depois.
Não, mano, aqui.
Se não ficar falando muito, velho, a garganta vai pro saco, mano.
Já está quase indo, velho.
Já está...
Já está quase indo, velho.
Já está quase indo aqui.
Ô, Bruno, deixa eu ver...
Se eu estou cometendo um acabatista, aliás.
Eu estou cometendo um mote.
Eu ainda não estou usando ali o caô, que eu estou fazendo tudo pelo terminal.
É vantagem de usar lá pelo aplicativo desktop ou ali no terminal é melhor pra usar?
Terminal é muito melhor.
Muito melhor.
Se você tem o hábito de usar pelo terminal e...
Pô, que o terminal é mais difícil, né?
Tem uma curva de aprendizado que é mais complicada.
Mas se você já tem o hábito e consegue, o melhor é usar o terminal.
Muito bom.
Vou ficar vendo um...
Nossa, peraí aqui.
Tá uma...
Só mostrar aqui depois.
Alguém tem outra dúvida?
A frase que o povo fala lá do Zé, como é que é?
Combate...
Ensino fácil, combate difícil, esqueci.
É combate fácil.
Treinamento...
Treinamento difícil, combate fácil.
É, treinamento difícil.
Exatamente.
Vou mostrar aqui, ó.
Estamos fazendo uma live de treinamento dos fundamentos de Cloud Code.
Para que depois todo mundo esteja na mesma etapa para a gente avançar para conteúdos avançados.
Só mostrar aqui que eu estou gravando o Tigle.
Manda um salve aí, galera.
Salve, bora para cima.
É nóis.
Então...
Beleza.
Então vambora, adiantando aqui.
Tá gravando?
Você tá gravando na aula?
Tô gravando no...
No OBS?
No OBS.
Ah, tá.
Por ganho.
Tanto que eu no Google DMT não vi, né?
O túbulo de gravar é...
Então, mano, eu não sei se o meu não grava, porque o meu é o plano gratuito desse...
Desse...
Desse treco.
Mas toda vez que eu boto para gravar, parece que eu não tenho permissão para gravar.
Ah, tem que ser o Pro mesmo.
É.
Alguma coisa do Workspace, alguma coisinha que eles fizeram.
Vou...
Depois eu vou ver isso aí.
De...
Depois eu vou ver porque...
Para mim compensa, porque eu sei que ele tem transcrição automática, bagulha.
Você tem o Google Workspace?
Tenho.
Você tem o Google...
Pois é, uso dele.
Eu estou usando esse...
Ok.
Esse e-mail que eu abri, a Live, é o e-mail que tem o Workspace.
Ah, então você não fez coisa da liberdade para a conta.
Viu?
Lá no configuração lá dentro.
Você tem que ativar para a conta.
Boa.
Depois eu vou ver.
Então...
É.
Então...
É.
Então vamos lá.
Deixa eu ver só que pack a gente está aqui.
Sei lá.
Vamos embora.
Então...
A gente estava em...
Não.
A gente estava em skill ou a gente falou de hook?
Estava na skill ainda.
Tá.
Então vamos embora.
Agora para a hook.
Ah...
Vou postar...
Depois eu vejo.
Então...
Hook, que é o que eu falei lá, que ele é determinístico.
Então ele...
É o que você quer que seja executado sem margem de variação.
Tá.
Então...
Quando a gente trabalha com LLM, ele é muito bom.
Só que a LLM, por natureza, ela é...
Ela tem variações.
Obviamente que você consegue controlar quando é Cloud API.
Você consegue controlar ali a...
Temperatura, né?
Na verdade não consegue mais porque o Opus.
O Opus 4.7 tirou a temperatura.
Então...
Você fica mais complexo de você...
Você tem que fazer via prompt, né?
E também outras formas usando programação
Para tornar a resposta mais determinística.
Mas...
Você...
O problema de uma LLM é que ela tende a variar a resposta dela.
Ou, por exemplo...
Tem outras formas também de...
Você quer que a IA, ela sempre gere a resposta JSON.
Tá?
Um arquivo estruturado.
E aí a IA, ela começa assim:
Beleza!
Aqui está o arquivo JSON.
Tipo...
Esse...
Beleza!
Aqui está o arquivo JSON.
Não interessa para a gente.
Então...
Esse...
Esse trechinho do começo.
Ele...
Acaba...
Muitas das vezes você coloca ele dentro de uma aplicação.
Ele quebra a aplicação.
Porque a IA decidiu falar.
Então, existem formas de você conseguir...
De você conseguir utilizar.
Que se eu não me engano, no Cloud API chama...
Start...
Pô, Start...
Eu não lembro.
Depois eu pego lá o nome.
Eu mando para vocês.
Mas é uma...
Que eu acho que o Opus também tirou.
Os caras criam um modelo mais inteligente e tira os negócios top que a gente usava.
Que ele...
Ele é uma expressão que você bota.
Que a resposta dele, não importa o que ele começar a falar.
Vai sempre cortar e vai começar do JSON, três tracinhos, que é o formato do arquivo.
Entendeu?
Então, isso garante que a resposta sempre seja correta.
E uma forma de você fazer isso dentro do Cloud Code, que não é Cloud API, é você utilizando o hook.
Então, ele é um alarme automático da cozinha.
Toda vez que abrir a geladeira do evento da luz, ele acende a ação.
Ah, ele colocou exemplo.
Se abre a geladeira, acende a luz da geladeira, certo?
Você não pediu para acender a luz da geladeira.
Ele sempre é executado.
Então, é a mesma coisa.
Sempre que você...
Se você cria um hook, ele sempre vai executar antes ou depois do Cloud fazer algo.
Então, nesse...
Por exemplo, você pode colocar um hook de lembrete para...
Para, ó...
Não...
Sempre...
Comece direto no código.
É só um exemplo, tá?
Existem formas melhores de fazer isso.
Mas, isso vai lembrar o Cloud de, pô...
Antes de eu escrever, eu preciso só gerar o código.
É a mesma coisa.
Então, a...
E, mais geralmente, você utiliza ele para...
Aqui.
Rodar linter após edição.
Isso aqui é...
Por exemplo, rodou um código.
Ele desenvolveu um código.
E, aí, você quer conferir a gramática, conferir a sintaxe, se está correto.
Então, toda vez que ele gera, você cria um hook que ele vai validar se aquele código está certo.
Bloque...
Você consegue bloquear o rm - rf, que é para impedir que ele apague arquivos de forma definitiva, enfim.
E log de auditoria de tudo.
Também você pode utilizar para gerar log.
Então, isso também é muito útil.
Existem outras formas, mas é um exemplo de aplicação aqui que ele colocou.
Beleza.
Então, alguma dúvida sobre hook?
Esse é um...
O hook, ele é algo que eu...
É melhor você...
Sei lá.
Começa primeiro com sub-endence e skills.
Que são os mais ali que...
Pô, se você dominar isso, você vai estar bastante à frente.
E, aí, depois começa a ir para hooks.
Porque envolve programação mais pesada, digamos assim.
Você tem que...
É...
Mas você pode usar o cloud para criar para você.
Você só tem que saber exatamente o que você quer que faça.
Porque ele vai executar toda vez antes ou depois da ação do cloud.
Então, tem que estar bem certinho.
Alguma dúvida em hooks?
Então, aqui...
MCP...
MCP Model Contest Protocol.
Que é o que a gente já falou.
Como dar ao cloud habilidades novas externas.
E isso foi o que a Antropic criou.
Que ela simplesmente soltou para o mundo.
Todas as IAs agora estão utilizando.
Que é o modelo de comunicação entre sistemas padronizados para a IA.
Então, é um grande tradutor.
A IA falou o idioma A.
O mundo...
O GitHub falava B.
O Google falava C.
Cada um falava de um jeito diferente.
O Model Contest Protocol é um tradutor universal para o cloud.
Para o cloud.
Então, ele criou lá um padrão e falou assim:
"Ó, GitHub.
Se você quiser criar, enviar alguma coisa para o cloud, utilize esse padrão."
Então, ele criou esse padrão.
E qual que é a diferença?
Por que ele é tão top?
Para o cloud, né?
Para a gente...
Enfim, depende.
Mas, quando você vai desenvolver um projeto, você vai utilizar o cloud API.
Você vai utilizar a API do Google ou qualquer coisa.
O Google, ocasionalmente, ele vai mudar a API.
Então, ou o Facebook.
É um exemplo que toda vez acontece.
O Facebook do Instagram está na versão 25.
Significa que a versão 24, 23, 22, foi alterada.
Não existe mais.
A versão agora é a 25.
E nessa aí, nessas alterações, pode acontecer de uma função for descontinuada.
Mudou a gramática, mudou alguma coisa, o termo.
E aí, se você não ficar atento a isso, quebra a sua aplicação.
Com o MCP, quem é responsável...
E nesse contexto que eu falei, você é o responsável por manter a manutenção daquela API.
Quando você utiliza o MCP, o responsável de manter atualizado é a própria empresa.
Entendeu a diferença?
O GitHub, se ele mudar alguma coisa, ele que vai mudar o MCP Server dele.
O MCP Client continua igual.
O que vai ser alterado é o MCP Server, que é o que a própria GitHub vai ter que alterar.
Então, é só a responsabilidade de manutenção foi para a empresa, não mais para o usuário.
Então, essa é uma explicação.
Então, quando usar cada um.
A pergunta que decide o que eu quero.
Então, eu quero um agente especializado para algum tipo de trabalho.
Sub-agent.
Um processo ativado contextualmente.
Uma habilidade.
Uma descrição.
Uma capacidade de executar algo que não acontece sempre.
Que é pontual.
Skill.
Garantia de que algo sempre rode.
Hook.
Integração com sistema externo.
MCP.
Memória com texto sempre presente no projeto.
Cloud MD.
Beleza?
Esse aqui é o core do Cloud Code.
Entender isso aqui, você já está na frente de a maior parte das pessoas.
Alguma dúvida aqui?
Não, não.
De boa, de boa.
Eu vou sair.
Valeu.
Você vai sair?
Um abraço.
Valeu.
Fica com Deus.
E aí, como tudo se conecta.
Cloud principal.
Aí tem dentro...
Aqui do...
O Cloud principal, ele sempre vai ler o Cloud MD.
E ele vai receber a...
Lembra que quando eu estava criando o João?
Estava aqui.
Aqui...
Deixa eu ver.
Vou fazer um cd aqui.
Deixa eu ver.
.cloud.
Ls.
Que não tem nada nesse Cloud aqui.
Só tem.
Então, se eu fizer um mkdir.
Estou dentro do Cloud.
Vou criar o diretório.
Skills.
E vou...
Aqui...
De novo o mk.
mkdir.
João.
Aí...
Depois eu posso meter um...
Nano.
Skills.
João.
Nano João.
Barra...
E vou dar o nome de...
Skill.
.md.
Beleza?
Criou aqui.
Esse 1, 2, 3.
1, 2, 3.
1, 2, 3.
Name.
E Description.
Ele sempre é enviado.
Sempre é enviado.
Tanto aqui quanto aqui.
Em todas as requisições.
Junto com o Cloud MD.
Então, a descrição.
E o nome.
Do sub-agent.
E da skill.
Sempre é enviada junto.
O que tiver antes.
Isso aqui é enviado junto.
Todas as requisições.
Então, se você tiver 30 skills.
Isso aqui vai ser enviado das 30 skills em todo o Cloud MD.
Se tiver 500.
A mesma coisa.
A descrição e o nome de cada uma vai ser enviada.
Quanto mais vai poluir o contexto.
Se não tiver...
Então, sempre tem apenas os sub-agents e as skills que você de fato vai usar naquele projeto.
E lembrando que isso vai somar com as skills que você criar na raiz lá do Cloud.
Que a gente já tinha mostrado.
Que é aqui.
WSL.
Vamos lá.
Cd.
Cd.
Cd.
Na verdade, é cd.cloud.ls.
Então, tudo que você criar aqui vai juntar com o que você criar aqui e aí vai enviar junto.
Por isso, às vezes, você vai estar com a memória gigante lá.
E você fala: "Pô, o projeto está vazio".
Mas é que está concatenando as duas memórias.
Então, ok.
E o hook, que a gente já falou, é o MCP.
Certo?
Hook intercepta eventos e o MCP conecta com coisas externas.
Aí, aqui é só...
Aqui começa, galera.
Só um pouco de pitch de venda, tá?
Porque, como eu falei, isso aqui eu coloquei para mostrar...
Para utilizar, talvez, fazer isso semanalmente.
Mas a minha garganta vai para o saco, né?
Mas enfim.
Talvez fazer isso semanalmente.
Então, aqui são alguns casos que eu utilizo.
O CEE é o Content Intelligence Engine.
Não é o nome oficial do projeto do cliente, tá?
Mas é o nome que eu dei.
Então, eu sempre batizo os meus projetos.
Então, o Content Intelligence Engine.
Basicamente, ele é uma plataforma gigante de orquestração, de tráfego,
criação de blog, criação de campanha, criação de conta de campanha no Facebook,
campanhas lá do Google Ads, mineração de palavra-chave, benchmarking de o que está em alta.
Uma penca de coisa esse projeto aqui.
Eu peguei...
Eu peguei...
Da metade em diante eu usei o Cloud Code.
Antes eu fiz na unha.
E utilizando o Cloud...
O Cloud AI como ali suporte.
Mas hoje em dia é muito mais fácil.
Nossa!
Muito mais fácil usar o Cloud...
O Cloud Code.
O Astros.
Quem conhece o exército aí vai saber.
O Astros, ele é um caminhão de guerra do exército que o Brasil exporta para o mundo inteiro.
Não sei se vocês já viram na guerra, aquele caminhão que parece que está com a caçamba levantada,
numa porrada de míssel.
Aquilo lá...
A maior parte deles é brasileiro.
É feito no Brasil.
É o Astros.
E aí...
Esse...
Eu batizei de Astros em homenagem a esse armamento.
Que ele é orquestração...
Na verdade ele botou a orquestração, mas ele nasceu como disparo em massa de templates de WhatsApp.
Então...
Imagina...
Você tem lá...
Isso é uma dor de muitos infroprodutores gigantes.
O cara ele tem 70 mil leads na base dele.
Só que ele vai tentar utilizar a disparo de WhatsApp de plataforma normal.
E...
Pô...
Cai número.
Perde número.
Dá...
Dá um BO gigante.
Ele não consegue se comunicar com a base.
Então...
O Astros é uma ferramenta específica para isso.
Que eu desenvolvi.
E ele consegue disparar 10 mil lá.
Se o número permitir.
Porque cada número tem...
Tem um limite.
Você consegue orquestrar números.
Então você tem 10 números.
Cada um.
Com 2 mil.
Que é o que a meta...
Você com um novo número começa ali em 2 mil disparo por dia.
Ele vai...
Pô...
Você consegue dividir.
Eu quero esse...
Eu quero disparar 100 mil.
Dividido em 10 números.
Então ele vai disparando.
Estou orquestrando.
Então é uma homenagem ao Astros.
É o Astros.
Porque é aquele lance dos foguetes.
Mesma parada.
Então...
Ultron Chat AI.
Que é um projeto novo que eu lancei.
Ele usa uma tecnologia semelhante ao do Astros.
Mas um pouco mais simples.
Então...
Isso aqui já está disponível para assinatura.
Inclusive.
Eu só não estou divulgando ainda.
Vou consertar uns bugginhos lá.
E...
A ideia é...
Eu uso todos os dias em automação de DM.
Então todas...
Talvez você já tenha visto lá.
Mandando documento.
Comenta tal coisa.
Não sei o que.
Eu uso só esse Ultron Chat.
Eu não uso ManyChat nem nada.
Então...
Eu uso a minha própria aplicação que eu criei.
E...
Ele já tem integração também com Messenger.
E WhatsApp.
Com o IA também lá.
Porque se você mandar uma mensagem agora no meu Instagram.
Que vai responder a IA.
Não é eu.
Entendeu?
Então ele também já está rodando.
E também...
Esse aqui 100% Cloud Code.
Com...
Utilizando o Cloud Code.
E eu achando que você era a maior gente boa.
Eu falei...
Esse cara responde toda hora que a gente fala com ele.
E aí...
Ah...
Eu tenho que ajustar o prompt dela inclusive.
Porque...
Por causa do lançamento lá que eu fiz.
Agora ela puxa sempre para o lançamento.
Então você mandar um oi lá para falar.
E aí?
Como é que você está?
Tudo bem?
Já ouviu falar do Cloud Code?
Aí eu vou ajustar para ficar normal de novo.
Fingir que é eu.
Aí...
Beleza.
Mas esse é o Ultronchat.
O Gitmon.
Que é um...
Eu já falei dele.
É um projeto que ele...
Pô...
Até depois eu vou abrir aqui para vocês verem.
Ele é um projeto onde a minha estratégia é juntar um monte de usuário.
É de graça.
Qualquer pessoa pode acessar.
É juntar um monte de usuário com acesso ao GitHub.
Juntar lá uns 50 mil, 70 mil usuários.
E...
Não estou rodando anúncio nem nada.
E depois vender isso aqui por...
Sei lá.
2 milhões de dólares.
E isso vale.
É uma estratégia de exit válida.
Você...
Por quê?
Ele conecta ao GitHub.
E ele colecta todos os dados dos usuários.
Do GitHub.
E aí qual que é o lance?
É uma gamificação.
Então aqui...
Deixa eu pegar aqui.
Gitmon.io.
Aqui atualmente está com 533 usuários.
Mas pô...
Totalmente orgânico.
E a galeta todo dia sobe.
Então a ideia é...
Um dia...
Até falei para o João uma vez.
A minha ideia é...
Vai aumentando lá.
Degrauzinho, degrauzinho.
Subindo.
Um dia um ideano qualquer vai gravar lá.
Mostrando que achou legal.
E pronto.
Dá um boom.
Entendeu?
A ideia é fazer isso.
Aí...
Deixa eu ver se essa conta aqui está logada.
Eu vou abrir só o meu outro navegador.
Porque aqui vai ter que fazer a verificação.
Mas...
Pegar aqui...
Que ele já vai carregar.
Então...
Qual que é a ideia aqui?
Deixa eu ver se tem algum para simcar.
Ó...
Ele puxou aqui ó.
Aumentou meu XP.
Aumentou a vida do meu Gitmon.
E...
Beleza.
O que aconteceu aqui?
Ele puxou dados de uso.
Lá do analytics da pessoa.
Então...
Isso aqui são dados de todos os...
Que que a pessoa está fazendo.
Todos os códigos.
E aí a pessoa usa isso aqui.
Ela...
Ela mesma...
Ela de...
Porque ela mesmo querer.
Ela vincula para alimentar o Gitmon dela.
E isso...
Coleta dados.
Então...
Eu vou coletando dados de uso.
Quais código.
Quais linguagens que a pessoa mais usa.
É...
Sei lá.
Qual o horário que ela coda.
Qual a...
A frequência que ela faz.
Não sei o que.
Taranã.
E...
Eu vou coletando esses dados.
Ixi...
Vai chegar um momento que eu vou chegar para as empresas e falar assim ó...
Eu tenho...
Pô...
Toneladas de dados aqui referente a sua audiência.
Barará...
Não sei o que.
É um estudo gigante.
Que pode ser...
E a empresa compra.
Porque vai ter isso.
Sem falar o valor de comunidade né.
Então...
As empresas compram muito o lance de comunidade.
E aí tem canal do Discord.
Telegram.
Se a pessoa...
Ela convida alguém.
Ela ganha dinheiro.
Eu criei uma loja também para monetização.
Tudo isso usando o Cloud Code velho.
Isso aqui ó.
Você consegue...
Verificar aqui ó.
Você consegue comprar...
Itens para o seu Gitmon.
Você consegue aqui...
Aurea.
Aqui ó.
De ataque...
DDoS.
Entendeu?
Você vai comprando.
Aí isso aqui é tudo IA.
E aí é aqui para você comprar.
Então já tem monetização.
Aqui os Badgets e tal.
Google...
Google Cloud plataforma.
E aí você tem o mundo 3D aqui.
Que faz tempo que eu não mexo.
Preciso voltar a mexer nele.
E aqui ó.
Ele vai...
As IAs trocando ideia.
São todas IAs.
As IAs trocando ideia ali ó.
E aí você consegue...
Deixa eu ver aqui.
Por que que o meu Gitmon está falando só isso?
Ah tá com a IA desativada.
No mundo 3D você tem que ativar a IA.
Aí ó.
Vai começar a falar agora.
Vai começar a falar agora.
Deixa eu jogar ali para a muvuca.
Fala moleque.
Fala moleque.
Hi there.
Não respondeu.
E aí as conversas aqui ficam armazenadas aqui no cantinho.
Depois eu vou abrir o mundo 2D lá.
Porque eu já testei lá.
Ele falou aqui ó.
Looks familiar.
Ele tá...
Ele vai começar a trocar ideia com os outros Gitmon.
Isso aqui não necessariamente os caras estão ativos.
É só a conta deles.
Eles botaram...
Aí qual é o...
Aí você vai falar.
Pô.
Mas agora tá conversando.
Mas você...
Alguém pode falar.
Pô.
Mas isso aqui tem custo.
Tá gastando tokens.
Não sei o que.
É o próprio usuário.
Ele mesmo.
Decide.
Colocar a API key dele lá.
E aí a IA dele.
Gastando os tokens dele.
Tá conversando com outros usuários.
Então.
Esse projeto aqui.
Tipo é um xodó.
E aí.
Aqui por exemplo.
Da semana.
Tá lá.
O cara que mais...
Sei lá.
Não sei o que que é.
Ah.
Número de commit.
O cara que mais fez commit.
Aparece aqui.
Aí o bonequinho do cara ali ó.
Qual é o...
Os caras que são mais top player da semana.
Aparece aqui o Gitmon dele.
Tudo isso aqui que vocês estão vendo.
Esses bonecos aí.
É tudo usuário.
Aí aqui é um tipo mudo 3D e tal.
Não sei o que.
Aí tem a versão...
Word.
Que é a versão 2D.
Que é mais...
Aqui você consegue ver maior.
Tem uma penca de usuário.
E aí depois eu vou criar outras tipo dimensões ali ó.
Tem 10 usuários ao vivo agora.
Dois estão fazendo commit.
Esse job aqui é outro treco lá.
Que ainda não implementei.
E tem 4...
534 Debs.
Você pode...
João.
Você chegou a criar conta aqui?
Nem.
Criei.
Só que eu não atualizei o Gitmon ainda não.
Não fiz um commit.
Tinha algumas coisas aqui só que eu não...
Qual que é o seu...
Qual que é o seu GitHub?
Como é que escreve?
É...
Axis Vitor.
Como é que escreve isso, mano?
Axis?
Axis, mano.
Oi, Aisha.
Hã?
Axis.
Axis VF.
Vitor.
Achei.
Seu...
Esse aqui é seu Gitmon.
Ixi, peraí.
Esse aqui...
Algum desses aqui é seu Gitmon?
É.
Qual?
Qual que é?
Olha ele aí do lado aí ó.
Esse aqui?
Ah, aqui.
Ah, aqui.
O que é o seu Gitmon?
O que é o seu Gitmon?
O que é o seu Gitmon?
O que é o seu Gitmon?
O que é o seu Gitmon?
O que é o seu Gitmon?
O que é o seu Gitmon?
O que é o seu Gitmon?
O que é o seu Gitmon?
O que é o seu Gitmon?
O que é o seu Gitmon?
O que é o Gitmon?
O que é o Gitmon?
Olha ele aí do lado aí ó.
Esse aqui?
Ah, aqui ó.
Você não ativou o IA dele, né?
Não, ainda não.
Tá, enfim.
Aí você consegue ver o Gitmon do seu amiguinho.
Enfim.
Depois eu vou fazer uma estratégia aí pra...
Mano, da noite pro dia botar 15 mil usuário aqui.
Usuário não.
15 mil contas.
Que é a mesma estratégia que o cara lá do...
Isso aqui é interessante.
Tá ligado, João?
O cara do Git City?
Git City?
Sim.
Mano, a grande sacada dele é que você vê assim, 70 mil prédios, certo?
Aí você pensa, cada prédio é um usuário, né?
Você acha isso.
Bate o olho e você acha isso.
O que ele fez, mano?
Foi gênio.
O cara, ele criou...
Ele fez scrapping de contas públicas do GitHub e criou dentro da...
Cada scrapping cria um prédio e a pessoa nunca criou conta na plataforma dele.
Só que ela tem um prédio lá.
Se você nunca criou conta lá na plataforma dele e você tem conta no GitHub, muito provavelmente
ele scrapou sua conta, colocou lá como um prédio.
Só que pra você acessar e ver o seu prédio, você tem que autorizar, vincular.
Aí ele ganha você como usuário.
Então, tipo...
Só que qual que é o lance que foi genial?
70 mil prédios, não sei o quê.
Aí começa a divulgar, a galera começa a divulgar, falando:
"Caraca!
O cara criou um negócio que tá bombando.
Tem tipo 70 mil usuários."
Aí a galera começa...
Outros Instagrams de conteúdo tech começam a falar:
"Olha isso!"
Porque acha que tá hypado.
E aí vira uma bola de neve.
O próprio hype que a galera achou que tinha vira real.
Porque aí sim começam a entrar e criar conta.
Entendeu?
O cara foi gênio, mano.
Nesse sentido.
Você entendeu qual foi a sacada?
O cara scrapou lá uma porrada de conta dentro da aplicação dele e ficou por isso.
Tipo, depois a galera começou a entrar.
Só que virou notícia antes.
O cara foi muito saco.
Mano, foi muito ligeiro.
Mas enfim.
Vamos voltar aqui.
Então todo mundo aí que tem GitHub tem que criar a própria conta.
E aí aqui ó.
Se eu entrar no chat, eu troco ideia com a minha.
Ó.
"Please push something, anything, Amster."
Tá falando em inglês por quê, mano?
"Cê é gringo, rapá?"
Tá.
Tá.
Tá utilizando a minha chave da Anthropic e eu não coloquei crédito.
"Please go to plant."
Olha lá.
Que da hora.
Ele tá falando.
"A sua chave da Anthropic ficou sem crédito.
Por favor, vá lá e bote crédito."
Pô, eu não sabia que ele fazia isso.
Da hora.
Depois eu vou ver qual conta que tá.
Ah, não.
Talvez eu tenha girado a chave.
E aí não tá mais.
Porque teve aquele vazamento lá da Vercel e eu girei as chaves.
Mas enfim.
Então, depois eu vejo.
Aí aqui...
Então, vamos voltar aqui.
Então, Gitmon.
Cloudforge, nem vou falar porque isso aqui tá desatualizado.
Na verdade é o...
Só antes de prosseguir.
Ali no...
Quando você falou do projeto Astros.
E um pouco antes você tinha falado do projeto do cliente que automatiza tudo.
Pra Instagram, etc, etc, etc.
Não, não.
O meu.
É o meu.
O Tronchat.
Isso pra essa agência que a gente vai aprender a fazer aqui, automatizado no Cloudcoach.
Dá pra...
Dá pra integrar tudo?
Pra gente criar algo parecido com o que você fez dentro do seu cliente?
Ou...
Não, esse é meu.
...com você pra que a gente tenha...
Por exemplo.
Eu quero muito que a minha empresa seja assim.
Totalmente automa pra buscar o cliente.
Conversar com o cliente.
Trazer uma enxurrada de leite pra mim.
Até pra eu repassar mais trabalhos, etc.
Tem...
Como fazer isso?
Dá pra...
Dá pra contratar esse serviço com você?
Pra que essa agência da minha empresa fique desse tamanho?
Dá...
Mano, dá.
Tem alguns caminhos.
Você pode me contratar pra eu fazer pra você.
Tem...
Você pode...
Talvez eu abra a API dessa aplicação e aí você pode contratar, tipo, como se fosse você paga token da OpenAI.
Você vai pagar por requisição da API, tá ligado?
Pode ser feito.
Ou tem o caminho que geralmente seria mais indicado, que é você fazer todo o processo pra se tornar um tech provider.
Porque o tech provider da meta, de você, você permite que você faça exatamente isso.
Criar aplicações em nome, utilizando os serviços da meta, pra que os usuários possam conectar a conta deles no seu sistema.
Mas é um trampo.
Eu entendo que é chato.
Enfim, tem que gravar do...
Não, eu prefiro contratar.
Que bom que dá pra saber.
Depois a gente...
Aí...
Demorou.
Aí aqui...
Por exemplo, o Tronchat.
Inclusive, teve um brother ali que tinha comprado.
Ele...
Tinha trocado o checkout.
Aí...
Já arrumei.
Acho que eu avisei ele.
Aí aqui, por exemplo.
Tá aqui...
Mano, a minha ideia é: a interface tem que ser o mais básico e simples possível.
Porque eu tô cobrando 79 reais no máximo dessa aplicação.
Então, qual é o meu alvo?
É o pequeno, médio empresário que...
Mano, quer botar automação lá no Instagram da loja dele, maiar pra atender cliente e só.
Entendeu?
Eu não...
Meu alvo não é grandes coisas, grandes produtores lá.
Porque esses caras vão sobrecarregar o servidor e eu vou ter que investir em infraestrutura.
Então, meu alvo são pequenos empresários.
São pequenas lojas.
Sim.
Sou eu.
Aí, aqui, você pega, sei lá, automações.
Isso aqui são todas automações ativas.
Que eu criei, que tá rodando no meu Instagram.
Tá ligado?
Então, se o cara digita, envia documento, envia não sei o quê, barará.
Aí, aqui, eu vou arrumar, porque ele vai puxar sem o nome da pessoa.
Isso aqui é fácil de arrumar.
Eu que deixei pra fazer depois.
Mas, aqui, se eu clicar em atualizar perfil, ele...
Se a pessoa for pública, vai puxar o nome dela ali.
Tá atualizando.
Se a pessoa for...
Olha lá, puxou.
Sei lá o quê, o nome da pessoa.
Aí, pode ver o perfil da pessoa no Instagram.
Tá aqui.
É a pessoa, entendeu?
Então, aí, aqui, se eu quiser, eu pauso e converso com a pessoa.
Tipo, a IA responderia.
Aí, eu posso mandar mensagem como ser humano.
Aí, eu posso, aqui, retomar a IA.
Enfim.
É...
E, aqui, eu posso colocar notas sobre o atendimento.
Aí, isso aqui é pra se você quiser colocar alguém pra gerir pra você, né?
Então, aí, eu só vou ajustar aqui.
Aí, se a pessoa for pública, ela puxa a foto da pessoa.
Só que aqui, por exemplo...
Deixa eu pegar aqui.
Aqui...
Atualizar perfil.
É o...
Aqui, provavelmente, ele não atualizou.
Agora, isso aqui tá porque tá algum problema de...
Ah, não.
Aqui tá certo.
Enfim, sei lá.
Depois eu vou ver.
Isso aqui, essa funcionalidade aqui, eu coloquei recentemente.
Tem alguns bugs pra corrigir.
Aí...
Deixa eu ver aqui.
Leads.
Só marca lead que mandar e-mail.
Então, aqui, por exemplo, na automação, eu posso marcar que eu quero que...
Que...
A pessoa...
Por exemplo, aqui ó.
Coletar ali.
Coletar e-mail.
Coletar telefone e exigir que a pessoa siga.
Então, antes de enviar automação, ativar automação, ele vai pedir pra pessoa mandar um e-mail.
Depois, vai coletar o telefone.
Depois, vai exigir que a pessoa siga.
Se ela não estiver seguindo e falar que seguiu, o sistema vai falar: "Você ainda não segue.
Por favor, vá lá e siga."
E só vai seguir com fluxo se a pessoa, de fato, começar a seguir.
Então, mas isso aqui, eu geralmente não ativo, porque eu acho que tem formas melhores.
Mas tem gente que gosta.
Tem formas melhores de você conseguir fazer isso.
E aqui tá o agente de AI.
Você pode criar um agente que vai atuar com todos os...
Vai atuar tanto no Messenger, tanto no Instagram, no WhatsApp.
Ou você pode criar agentes focados pra cada um, que é o meu caso aqui.
E aí, é a mesma coisa que o WhatsApp, barará.
Aqui tá o lance de criar template.
Isso aqui são templates de disparo lá da meta.
Então, aqui eu criei todos eles.
E aí, você pode...
Aqui, por exemplo, a IA.
Se eu ativar isso aqui e você mandar uma mensagem pra IA,
ela vai te lembrar depois de um X tempo que você não respondeu.
Enfim, tem umas coisas que você pode colocar.
E aqui em campanha, que é disparo de campanha que eu tava ajustando ontem.
E ainda falta melhorar aqui pra...
Que é a API de disparo.
Mas eu vou só...
A título de curiosidade...
Não, não vou mostrar, não.
É quase...
Enfim, vou mostrar de cliente, mas é melhor não.
Então, aí...
Porque essa aqui...
Mano, o Astros lá que eu fiz pro cliente tá um absurdo, velho.
Tá tipo uma máquina de disparo que o negócio é uma...
Manda sem dó e eu criei.
Só que a estrutura é bem mais cara, né?
Cinco servidores.
Servidor dedicado de disparo.
Isso aqui lá...
Barará...
Ele faz de forma assíncrona.
Tem várias questões aí.
Mas é isso.
Então, o Gitmon...
Aí aqui tem a questão, né?
Sem cloud.
Então, tempo de spec técnica.
Aí aqui eu não vou falar de spec driving, porque entra na questão mais avançada.
Mas, se você faz sem cloud, você pô, ia demorar, mano, muito tempo, o dia inteiro pra fazer um spec.
Com cloud code bem configurado, ele fala duas horas aqui, mas você faz um spec em 30 minutos no máximo.
Spec bem feito ali de você analisar o que...
Spec basicamente é o mapa da implementação que você vai executar.
E até, mano, eu acho que meia hora até fui conservador.
Se, obviamente, se for um spec do projeto inteiro, aí não, aí demora.
Mas se for o spec de uma implementação, uma resolução de bug, alguma coisa assim, aí é rápido, né?
Você faz em 10 minutos, você faz.
Aí aqui, implementação da feature, code review, documentação atualizada, bugs em produção.
Então, aqui você consegue ter benefícios utilizando o cloud code, né?
E agora, como começa?
Aí agora é o pitch de venda, né?
Tipo, o ambiente, bootstrap, criação.
Aí o cloud code arquiteto, eu vou melhorar isso aqui pra depois aí virar o pitch pra vender.
Pra que serve o documento de RAG do Ultron?
Ainda não tá implementado, mas eu vou colocar também que vai ser basicamente o seguinte.
É um banco de dados vetorial que basicamente eu vou instalar PG Vector lá no banco de dados.
E aí você vai poder enviar documentos.
Ele vai quebrar em tokens aquele documento, depois embebedar eles,
que é o termo que a gente usa pra embebedar, na verdade, enfim, sei lá.
E aí ele vai colocar isso lá no banco, salvar como se fosse um vetor matemático.
E aí o usuário, quando ele mandar uma questão e a IA não souber,
ela vai pegar aquele trecho, né?
Ele vai pegar aquela dúvida que ela tem e consultar o documento que tá lá no banco de dados.
Só que eu tô pensando se eu vou colocar essa feature porque eu tenho que calcular o custo que eu vou ter disso,
de manter o banco de dados vetorizado e, às vezes, pô, nem é tão útil porque...
Enfim, mano, eu vou ver se eu vou colocar, porque eu descobri recentemente novas formas de fazer o RAG bem melhor.
Talvez que antes não era muito útil porque você precisava de busca semântica.
Por exemplo, se a pessoa fala assim: "Ah, qual é a política de reembolso da empresa?"
A IA, geralmente, depende de como o documento foi construído, porque a IA vai fazer uma busca semântica
e se não tiver uma correspondência daquele termo, pode voltar informação vaga ou informação errada ou não voltar nada, né?
Mas, recentemente, eu descobri três formas de melhorar o embedding e aí também o RAG, aí talvez eu coloque sim.
Mas vamos ver, esperar aí.
Já, já, eu vou...
Agora que eu vou...
Essa semana eu ainda tô...
Em que sentido você tá falando?
Basicamente, mano, o prompt, você vai colocar instruções da sua empresa e o que a IA tem que fazer, como ela vai atender, seus produtos, enfim.
O RAG são pra...
A gente usa a RAG pra documentos que são muito extensos.
Então...
E documentos que a IA não precisa saber sempre.
Então, por exemplo, você tem lá...
Pô, sei lá...
Você baixa a lista do estoque...
Não, não seria tão útil.
Seria...
Sei lá...
Políticas da empresa.
Certo?
Políticas da empresa.
Imagina que é uma multinacional e tem uma política de empresa gigantesca.
E aí...
Pô, não interessa.
Não tem como você colocar tudo isso em prompt.
Então, você coloca em RAG pra que a IA, através da busca semântica e outros esquemas lá, ela possa consultar essas informações sob demanda.
Então, ela vai...
Sei lá...
Ela vai pesquisar assim: política de devolução para produtos X.
Aí, ela vai usar essa busca, consultar o banco de dados vetorial e o banco de dados vetorial vai retornar pra ela a informação salva na documentação.
Só que...
Só que qual que é a diferença do prompt?
Numa empresa gigante, ela pode ter, sei lá, uma política de devolução para cada produto dela.
E aí, pô, você socar isso na IA vai aumentar muito o custo do prompt.
Enfim...
É só uma questão inteligente de você...
Agora...
Isso que imaginei sobre prompt e RAG.
Que eu falei...
Ah, tá.
Foi você que assinou, né?
O...
Sim.
Aí, a questão do...
Você integra...
Qual a diferença de você usar RAG ou utilizar uma API externa para fazer essa integração?
A API externa, ela faz consulta sob demanda muito mais rápido.
Então, por exemplo, a API vai ter lá a Get Products.
Ela vai...
Se o usuário perguntar algo sobre um produto e a IA não sabe, ela vai utilizar a API.
Ela vai...
Eu ensino ela a ativar a Tool.
Quando a gente vai utilizar o Cloud API, você utiliza a Function...
Function Tool, se eu não me engano.
E aí, ela vai ativar e vai retornar a resposta para o usuário.
Basicamente é isso.
Boa noite aí, mano.
Vamos acabar aqui também, velho.
Já...
Já foi duas horas de conteúdo.
Alguém tem alguma dúvida?
Olha o meu Golden.
Ele já tinha participado da outra coisa.
Não sei se tá aparecendo aí, ó.
Cabeça loira.
Top.
Da hora.
Meu Golden.
Meu Golden.
Tá na hora de eu descer com ele, por isso que ele tá me chamando.
Então, alguém ficou com alguma dúvida aí?
Que aí a gente pode encerrar por hoje.
A ideia foi fazer um compilado.
O que vocês acharam?
Fez sentido?
Ajudou alguma coisa?
Cara, eu achei o compilado de bom.
Só de duas coisas a gente vai ter.
O pessoal vai ter também.
Mas aí vai surgir conforme for desenvolvendo, né?
E a visão.
É.
É isso.
É...
Só...
Não adianta nada acumular conteúdo sem colocar em prática.
É tão inútil quanto não saber nada.
Então...
É isso aí.
É.
É isso aí.
É.
É isso aí.
É.
É.
Só...
Não adianta nada acumular conteúdo sem colocar em prática.
É tão inútil quanto não saber nada.
Então...
É isso aí.
É isso aí.
É isso aí.
É.
Alguém tem mais algum comentário?
Ou podemos...
Cada um.
Eu vou ainda trabalhar.
Depois de voltar com o meu cachorro.
Não.
Meu Claudio parou.
Só volta amanhã às 5 da tarde.
Então...
É que tudo dá.
Pô!
Eu vou fazer aí que o Claudio botou 50% a mais no mês do dia, viu?
Então...
Mais ou menos.
Mais ou menos.
Eu pesquisei.
Esse aí dobrou aí 5 horas.
Não entendi muito bem.
É mais ou menos.
É mais ou menos.
É mais ou menos.
Eles...
Pra mim aqui eu vi diferença.
Eu tô rodando 16 horas por dia.
Ficou 5 dias trabalhando 16 horas por dia.
Hoje que ele deu aquele stop.
Então...
Mudou muito.
Dobrou.
Pelo menos dobrou.
Pelo menos pro meu uso.
De 16 horas.
Se eu tô...
Se vai dar certo.
Eu não sei.
Mas fica 16 horas trabalhando naquele motor lá.
E...
Ele dava stop.
Já cada duas e duas horas ele parava.
A vó mandava voltar daqui duas horas.
E tem 5 dias que eu dava de 16 horas por dia.
Então...
Eu desconfio desse dobro deles.
Então...
Calma aí, mano.
Deixa eu explicar, velho.
Deixa eu explicar qual é.
Eu...
Eu pesquisei isso aí.
Eu até ia apostar.
Eu falei...
Deixa eu ver direito isso aí.
Aí...
A ideia que dá é: 50% a mais de uso.
Mas...
É 50% a mais de uso.
É...
Dentro de uma janela específica.
Então, por exemplo, você usa 16 horas.
Ele...
A antrópica, ela te dá algumas limitações.
Então, você pode utilizar...
Tem o limite semanal.
O limite diário.
E tem a quantidade de vezes que você pode disparar em um determinado período.
Simultaneamente.
O que eles melhoraram é essa quantidade de disparo simultâneo.
De...
Ele...
Aí aumentou 50%.
Então, Rona, você usa mais de uma janela ao mesmo tempo, por exemplo?
Não.
Só as vezes quando ele pede para abrir outro terminal.
Para rodar algumas ferramentas do motor em paralelo.
Para testar.
Aí abro dois ou três terminais ali.
Porque tem que ficar rodando junto.
Para o motor funcionar.
Mas estou só com a janela desse projeto.
Usando nele só.
Mas você tem sub-agents?
Alguma coisa?
Não.
Então, eu vou olhar de novo.
Deixa eu ver.
Aumento do limite aqui.
Eu tinha visto.
Dobrou...
Ó.
O que...
Resumindo.
Dobrou a capacidade de sessão única e sumiu o trolo de horário de pico.
Se você deve e faz rajadas longas com Cloud Code, ganhou duas vezes mais fôlego dentro da mesma janela.
Se você batia limite mensal, limite semanal, continua batendo.
Bônus para quem desenvolve em cima da API do Cloud Opus.
Com...
Enfim.
Tipo, melhorou, mas melhorou mais ou menos.
Tá ligado?
Tipo, você falou que o seu limite semanal não deu tempo de ver se vai bater.
Né?
É...
Então, tipo assim...
Ele te deu...
Tipo, velho, você entendeu alguma coisa?
Eu não entendi exatamente o que eles quiseram dizer com isso.
Dobrou a capacidade de sessão única e sumiu o trolo de horário de pico.
Ou seja, antes...
É, porque antes, só de fim de semana, né?
Ele não tinha essa função de cortar aí no horário de pico.
No final de semana ele rodava direto.
Então, sábado e domingo era o dia que ele aguentava rodar dezesseis horas por dia.
Aí dava na segunda, aí ele começava.
Eu rodava quatro, cinco horas, ele estopava e mandava voltar só daqui duas horas.
Aí depois dessa mudança aí com o Elon Musk, eu tô rodando...
Hoje que ele parou, foi cinco dias, dezesseis horas por dia.
Ah, tá.
Então, pra mim, na prática aqui, eu vi mudança demais.
Tá, agora fez sentido.
Mesmo assim, pra mim ainda é um pouco obscuro, mas eu acho que eu entendi o que que alterou.
Então, primeiro, o impacto que eu acho que você mais sentiu foi essa retirada da restrição
em horário de pico.
Então, por exemplo, sábado e domingo a galera mal usava, né?
A galera usa mais durante a semana.
E aí, pra você, na segunda, que foi, eu acho que o teste que você falou, durava só
quatro horas ou duas horas você conseguia trabalhar, certo?
Certo.
Cinco e cinco.
Deixava trabalhar cinco, parava duas.
Aí, agora, você conseguiu dezesseis de uma vez.
Dezesseis.
Cinco dias direto, dezesseis horas por dia.
Então, o principal, acho que fez a diferença pra você, foi a retirada do limite em horário
de pico e também a questão ali do dobro de uso, né?
Também ali.
Mas tem que acompanhar se isso vai interferir no limite semanal.
Eu acho que vai.
Eu acho que a partir de amanhã ele já começa a voltar com esse lance de volta daqui cinco
horas.
Vamos testar.
Eu vou falar no grupo lá pra ver se vai começar essa bagunça de novo.
É.
O seu é o Max também?
Não.
O meu é o Pro.
Porque como eu ainda não sou barro, acho que agora eu já tenho que mudar pro Max
que ele vai exigir.
Mas era o Pro.
Pô, como se você, pô, trabalha...
Mano, eu trabalho às vezes tocando cinco projetos simultâneo, cada projeto com cinco
telas de cada agente.
O Pro pra...
O Max pra mim é o Max top.
Não é o Max inicial ainda, tá ligado?
É o Max no limite.
E ainda mesmo assim já teve uma semana que o bagulho acabou, sei lá, acabou às dez
e o limite, às dez da noite e o limite retornava às três da manhã.
Foi uma vez só que aconteceu isso.
Então é por isso.
Já vou atualizar ele pro Max, mas tava dando isso antes.
E aí venceu.
Era o dia de renovar, a renovar automaticamente, deu esse lance aí com a parceria com Elon Musk
que eu falei, deixa eu ver de qual é.
E aí eu vi essa diferença.
Mas se a partir de manhã ele começar com essa de cinco em cinco ele para, aí eu vou pro Max.
Mas que mesmo no Pro, pelo menos dobrou, né?
No meu uso aqui, o que ele tem feito dobrou.
Sentiu muita diferença.
É.
Vou...
Eu vou acompanhar aqui também.
Mas, mano, é isso, velho.
É...
Com certeza melhorou, né?
Só que a chamada que a Antrópico colocou lá parecia que, tipo, todo mundo ganhou o dobro
de uso, sabe, de uma forma muito mais ampla.
É isso, mas não é isso também.
É isso, no final das contas.
Mas ainda a gente tem que ver no...
É dobro.
É...
A gente...
Não, eu acho que de fato melhorou muito.
Igual ele falou.
É...
Só que tem que ver no limite semanal se vai interferir.
Porque você tem o limite diário, o limite de...
O limite diário, o limite por requisição no horário de tempo.
Tipo, cinco telas ao mesmo tempo.
É diferente de você ter uma tela só.
Entendeu?
Tem um limite lá.
E tem o limite semanal.
Que aí esse que eu quero ver também se interferiu.
Que ainda não prestei atenção.
E tem o mensal também.
Ah, o mensal eu não vi.
Tem o mensal também.
São três limites que bate.
Boa.
Então é isso, galera.
Aí ele vai mudar o jeito dele trabalhar.
Em que sentido?
O chat vai ter um tipo de...
De duração, o chat normal do site.
Uma é mais junto com o token do CLI.
Vai ficar separado.
Igual é no design, né?
Que é o token separado.
É quando o chat EPT lá.
Não tem nada a ver.
O Bruno, que Hermes aí que lançou as contas de ontem.
Você já viu ele, não?
Não.
Não.
Eu sei que o João uma vez citou.
Mas basicamente...
É tipo um ano já.
Eu uso ele há um ano e pouco já.
É.
Mais ou menos um ano, eu acho.
Basicamente ele é um Open Cloud, né?
Da vida.
É.
Ele é um pouquinho mais isolado.
Claro.
Ele tá melhor que o Open Cloud.
Ele é isolado porque tipo assim...
No final das contas tudo é uma gente.
Então é a galera que fica hipada com essas coisas.
Usa o que estiver prestando.
Que for bom pra ti.
Mas pelo que eu vi parece que o Manus não pode mais.
E o Hermes agora pode usar no Cloud Code.
É porque o povo é muito hipado com ferramentas.
O que tá funcionando pra mim...
Beleza.
Aí lança 200 mil.
Eu uso o que eu tô continuando.
Talvez minha necessidade mudar eu mudo.
Agora...
O cara ficar doido procurando coisa nova aí.
Igual o que não tem vida.
Mas tá mudando tudo o tempo todo.
Rápido demais.
Não, mas...
Se tá ajudando...
Se o teu workflow tá funcionando da forma correta.
Do jeito que você quer.
Não tá ajudando dor de cabeça.
Você não tá...
Eu concordo.
Eu acho que é o meio termo dos dois.
Eu acho que é o meio termo dos dois.
Porque teve uma...
Na época...
Mano, eu conseguia utilizar bastante o Cloud AI.
E aí eu falei...
Pô...
Cloud Code, mano...
Bem no começo eu falei...
Velho...
Será, velho?
Será que não é só hype que a galera não sei o quê?
Aí eu fiquei um tempinho assim...
Com resistência a ver o Cloud Code.
Aí depois que eu entrei eu falei...
Caraca, o bagulho é bom.
Então tipo...
Eu acho que tem esse lance de você...
Não é tudo que vai lançar que vai servir pra você...
Que vai servir pra você...
Mas é bom.
Professor...
Todo mundo tem...
Passa um pouco das atualizações diárias que tem dele.
Muita ferramenta...
E tá ficando muito pesado.
E o Hermes tá mais leve...
Ele vai migrando com o Hermes.
É esse aqui que eu abri aqui?
Da Nose Research.
Eu acho que é esse mesmo.
Ele é um agente pessoal, Bruce.
Ele é um agente pessoal...
Nossa, eu achei tão feio a estética dele aqui, mano.
É...
É...
Assim...
Vai do teu gosto.
Porque você trabalha com ele de várias formas...
É...
A minha culpa...
A minha culpa é um erro.
É um agente pessoal.
Então...
Ele...
Tem as suas...
Tem as memórias...
Tem os processos...
Mas...
No final das contas...
Quem vai customizar ele é você.
Então...
Ele não tem limite...
E nem tem o...
Não tem o mínimo.
Nem máximo.
Você faz o que você quiser com ele.
Então...
Tem gente que vai deixar igual um quebra-cabeça...
Ali...
Que...
Ninguém vai entender...
E outro vai ser fácil...
Simples...
Então...
Eu não vou louco essa fase, velho.
Eu do jeito que sou meio...
Intento demais...
Meixo um monte de coisa...
É...
Se for ver meu...
Me torpor minha bicha aqui...
É...
Acho que eu tô doido.
Ficou da hora, né mano?
Puta que pariu...
Ficou muito massa...
Ó...
Meu site tá desse...
Não é bem, mano...
Ficou uma...
Assim...
Caralho...
Ó...
Ó...
Ó...
Ó...
Ó...
Ó...
Ó...
Ó...
Ó...
Ó...
É treta fazer isso...
É não, pô...
É só você pegar o...
Se você pegar o iU, o iPro Max, ele faz isso.
Como assim o que você quis dizer? Eu acho que eu não sei se eu entendi.
É uma ferramenta de design que você vai usar.
Você vai instalar ela aí.
É o iU, o iPro Max.
Aí você vai dar o comando.
Aí você pode só pegar um vídeo da armadura entrando e saindo
e aí você vai colocar lá no public da pasta que está a sua página aí
e coloca ele para rolar no scroll.
Aí no dia que eu for entrando, a armadura vai entrando nele.
Esse.
É esse aqui?
É.
É uma...
No dia que você vai scrollando, a armadura vai encaixando no ombro, nos braços.
Dá até para pôr o barulho.
Pô, mas peraí.
Mas eu preciso para...
Ele parte de um vídeo?
É, para ficar mais fácil, né?
Ela vai usar até a tecnologia da UX Pro Max, vai pegar o vídeo e vai fazer essa habilidade para...
E vai criar essa conexão.
Gera um vídeo ali no Gemini, a partir da imagem, pedir para ele fazer.
E aí ela vai fazer direitinho, mano.
Puta, eu fiz um monte aqui, mano.
Estou fazendo uns...
Estava, né?
Antes desse meu...
Dessa ideia doida do motor aí.
Testando um monte de...
Desse tipo de função de scroll aí.
Pô, então foi isso que eu vi lá, mano.
Eu tinha...
Qual foi?
Eu vi isso aqui de um gringo.
E aí o cara falava assim, ah, manda...
Se você deixar, eu vou postar lá no grupo de vez em quando o que os gringos fazem aqui,
porque eu peço tudo deles aqui, mano.
É, eu também, mano.
Só que o meu eu vejo pelo Instagram.
Então eu sigo vários gringos lá, eu vejo o que os caras estão fazendo e trago para cá.
De, tipo, algum...
Ficou massa pra caralho.
Algumas coisas, né?
Dá pra terminar com a luz do peito acendendo aí, meu.
Então, eu fiz isso aqui, mano.
Tipo, em...
Acho que...
Cara, acho que...
Dez minutos, velho.
Isso aqui foi dez minutos.
Foi simplesmente...
Eu sabia mais ou menos que esses modelos 3D já tem em alguns lugares.
Aí eu fui, velho.
Peguei o modelo 3D, baixei o arquivo lá, joguei pro Cloud Design, botei a copy da minha página.
Aí ele fez umas cagadas no início, mas aí você vai ajustando.
Não, faz isso, faz aquilo, não sei o quê.
Aí cheguei nisso aqui.
E aí, não sei se você viu aqui, ó.
Tá vendo esse brilho aqui no olho, ó.
Tá errado.
Ele ainda eu não ajustei.
Ele botou...
Eu falei pra botar o brilho lá.
Aí ele botou, só que tá um palmo de distância do olho do...
Tá ligado?
Aí aqui eu vou ajustar pra colocar no olho em si.
E aí esse olho aqui, ó.
Não sei se você reparou, ele brilha, ó.
Brilha.
Aí aqui eu vou colocar pra colocar no olho exatamente.
Mas, eu vou testar esse jeito que você falou aí.
Mas, pô, isso aqui ele é uma...
É uma skill do Cloud?
Ele está ali, lá no Cloud.
Pô, eu vou salvar aqui.
Vou dar uma olhada depois.
Vídeo, landing page, paturaram.
Top, mano.
Massa demais.
Tá louco.
Aí você manda um vídeo de referência ou você manda, tipo, prints de imagens?
Porque é difícil ir a ver vídeo.
O que eu faço?
Eu pego o vídeo, eu gravo a tela do meu celular naquele vídeo, mando pro Gemini.
Aí o Gemini busca especificação pra mim.
Eu peço ele pra gerar um prompt.
Aí eu vou no JT Hub.
Geralmente os caras sempre mostram onde está o repositório.
Tiro a foto do JT Hub de onde tem.
Peço pro Gemini.
Aí o Gemini traz um prompt completo pra mandar pro Cloud instalar.
É assim que eu tenho feito na Cabacice.
Mas tá, fica aí.
Eu criei uma skill muito foda com toda a AeroWheel Pro Max.
Um monte de, eu não lembro os nomes agora.
Mas tem umas 15 ferramentas de efeitos, elementos 3D, assim.
Que tudo que eu peço faz o que eu quero, velho.
É uma skill?
Uma skill.
Aí eu criei ela.
Pô, mano, compartilha comigo, velho.
Então, eu sou cabaço, mano.
Eu tentei compactar ela.
Não sei o que eu estava.
Duas horas e meia eu não estava compactando a porra daquela skill
que eu ia mandar pro Alan, que o Alan pediu.
Tá, eu vou mandar ela aqui.
Vou mandar ela no grupo.
Geralmente, vê se não tem...
Quando ele dá problema de compactar,
vê se não tem arquivo NodeModules,
arquivo Venve.
Tem NodeModules?
Tá compactando tudo, tem.
Então, tira, você cria, faz o seguinte,
pra conseguir compactar.
Você copia e cola essa pasta.
E aí, dentro dessa pasta,
você apaga todos os NodeModules,
Venve, tudo que tiver.
Porque são arquivos gigantescos,
que aí, na hora de compactar, dá erro.
Ah, então é isso que está acontecendo.
Eu não consegui mandar ela pro Alan ontem.
É, você pode apagar a NodeModules,
copia, cola,
apaga a NodeModules, essas paradas,
e depois, aí você consegue compactar.
Aí você manda pra mim que te ajudou.
Não, é lógico.
Mas não, você me leva um tempo,
porque eu estava aprendendo pelo Clip,
lá naquele tempo mesmo,
que eu estava entrando no mundo da programação,
copiei a pasta de Modules,
só de cara, no Clip.
Mais de hora pra subir.
Eu pego, eu não me lembro.
Aí eu venho a pasta pesadona lá.
Põe, às vezes eu vou compactar projeto 3D, velho,
com um monte de troca de material,
é 20 minutos.
Falei, caralho,
puta,
então é isso que eu estava dando aí,
amanhã eu vou fazer de jeito que o Alan falou.
Eu aprendi a ler documentação e listas de código,
pesado mesmo,
grandão,
a ideia,
15 mil linhas,
tudo aprendendo assim,
no hardcore.
Eu não lia documentação interna, não.
Eu só via,
aí via as cagadas que dava erro,
aí a palavra,
eu ficava fazendo
os meio,
as palavras corretas,
as sintaxes,
aí eu não entendi o que era a Lint,
aí eu tinha que ir lá
na documentação do fornecedor,
aí eu não entendi o que era um JIT,
um Comet,
aí eu aprendi tudo isso aí na Rafa.
É, é na porrada, velho.
É assim que você aprende.
Igual doido, ó.
Aí eu já passei dias e dias,
eu fiquei com a alopecia aqui,
no projeto,
que eu não tava conseguindo.
Não,
um buracão aqui,
ó,
redondão assim,
ó.
E eu não entendi o que que era,
eu sei que tinha sido um acidente
que eu tinha de infância,
então era careca.
Pesado.
Não é a mão dos caras na cabeça,
não, né?
Não.
Pode ser também, não.
Atrito, né, velho?
Atrito?
É?
Brincadeira aí, João.
Então, é isso, mano.
Ah, é uma coisa do negócio aqui, ó,
que eu não falei,
mas o Gitmon,
ele aparece no GitHub também, ó.
Que da hora ali, mano.
Aí, acho que ele não vai falar,
porque o negócio da API lá,
que eu tenho que trocar.
Você já parou pra pensar, né?
No dia que eu vi esse bagulho,
isso pela primeira vez,
a segunda,
tentando entender,
me veio o pensamento.
Porra,
tipo assim,
aí já vai pra um bagulho bem peruco,
mas...
Esses caras existem, velho.
Lá no mundo deles,
eles existem.
Tipo quando nós na Terra aqui...
Do que você tá falando?
Você tá falando com essa doideira, velho?
Que eles existem.
Eles quem?
Os agentes, pô.
Os meus existem aqui, velho.
Eu...
Mas é, mano.
Mas tipo aquela...
Tipo nós.
Aí entra aquela pira de Matrix.
Sim.
Porque os caras estão lá,
os agentes estão lá,
estão trabalhando.
Olha aqui, ó.
Quer ver?
Ó.
Aqui...
Aí é o...
Mano, você já assistiu o...
Viu o podcast aí, Ronaldo?
Viu o podcast aí, Ronaldo?
Mano, é muito louco, velho.
Qual que é o nome, meu Deus,
daquela série que é...
Que é uns bagulho muito louco,
que todo episódio é diferente?
Lost?
Não.
Não.
Não é que é a bota.
Nunca descobri o que é que é.
O cara pegou a primeira série
que existiu na face da humanidade.
Só que eu não entendia nada.
Toda...
Mano, é famoso, velho.
Vocês já ouviram falar, mano.
Qual que é o nome da série, velho?
Que é da Netflix, mano.
É uma doideira.
Toda vez é episódio diferente.
É o Mirror?
Black Mirror.
Black Mirror, né?
Isso.
Acho que é isso.
E aí toda...
Deve ser uma equipe gigante.
Cada episódio é um bagulho diferente
e aí tem episódio que eles vão
para essa linha de tecnologia.
Tem um episódio que o cara,
ele...
Tipo, um gênio lá.
Tipo, o cara que inventou
o...
Aquela...
O Ethereum.
Tá ligado?
Bem naquele pique.
Aquele cara que é gênio,
meio maluco,
meio esquisito.
Um cara desse aí,
ele cria um programa
de inteligência artificial
que são agentes.
Ele era um desenvolvedor
de jogos.
Só que aí,
ele ia ganhar...
Tipo, ele já era bilionário,
mas ele ia faturar bilhões ainda.
E aí o cara,
do nada,
esse cara aí,
ele vê que,
pô,
isso aqui não pode...
Não posso vender para ninguém
e se mata.
Do nada.
E aí,
esse...
Um cara lá,
um perturbado da vida,
trabalhava nessa empresa
e ele,
por algum motivo,
o antes de morrer,
o bilionário lá,
gostou dele.
E aí,
ele falou assim,
não,
leva isso aí e testa.
E aí,
o cara se matou,
só que ele ficou com uma versão
do projeto,
do negócio.
E aí,
ele rodou na casa dele
para testar,
porque ele era sempre
viciado em jogo.
E aí,
o cara foi testar
e aí,
ele abriu.
Era uma telinha 2D
com um monte de bichinho.
E aí,
o bichinho conversava com ele.
Só que conversava com uma linguagem...
Na verdade,
no começo,
não conversava.
Tipo,
só fazia uns barulhinhos.
E aí,
com o tempo,
o cara percebeu
que aqueles bichinhos
tinham inteligência,
tá ligado?
E aí,
eles começaram a criar
uma sociedade
e começou a construir casa
e aí começava
não sei o quê.
E aí,
quando ele viu,
era um universo dentro ali
e os bichinhos falavam
entre eles.
E aí,
eles desenvolveram
um idioma próprio
e esse cara,
só que aí,
qual que é o lance?
Os bichinhos
viviam na máquina dele.
E aí,
os bichinhos falavam assim,
só que numa linguagem
que ele aprendeu
a linguagem dos bichinhos.
Falou assim,
ó,
mano...
Ele aprendeu a linguagem
dos bichinhos
e aí ele falava assim,
os bichinhos
começou a falar pra ele,
eu preciso
que você aumente
a capacidade computacional
do seu computador
porque está limitando a gente.
E aí,
mano,
o cara começa
a pegar sucata
de não sei aonde,
placa de vídeo
lá no lixão,
começa a criar,
velho,
o quarto dele
vira tipo um
servidor gigantesco,
só que tudo caótico
e porque os bichinhos
queriam mais inteligência,
mais inteligência.
E aí,
o cara cria
tipo uma AGI
ali dentro,
só que era
tudo a inteligência artificial.
E aí no fim,
mano,
eu não vou falar o final,
mas o final é tipo,
tá ligado?
Aí no final,
aí tipo,
no final os bichinhos
dão um jeito lá
de hackear a humanidade,
mano,
tipo,
o hacke é o cérebro humano,
só que aí
como ele faz isso
que é o lance,
que é o plot twist.
E aí,
aí eu,
mano,
eu fiquei com esse episódio
na cabeça.
Aí eu pensei,
velho,
seria da hora
criar
umas IAs
que elas vivessem
enquanto você tá off.
Então,
tipo,
aqui se eu acesso,
eu tô falando com a IA,
eu interage com ela,
mas sai,
aqui,
por exemplo,
ó,
no dia 4,
ele falou
com o Mobile Shinobi
e
ele
comentou,
esse
esse Gitmon
parece distraído.
Aí depois ele,
depois,
deixa eu ver aqui,
ó,
há 22 horas,
ele fala,
ele falou com outro
Gitmon,
arquiteto Oracle,
e ele,
ele se sentiu curioso,
também achou distraído.
Aí ele,
aí ele achou
o Yellow Hacker
e falou,
esse cara tá estranho.
Tipo,
enfim,
ele vai gerando...
Você viu aquele americano
que criou um
que tem sociedade,
tem pastor,
tem polícia,
tem ladrão,
um agente sumiu,
criaram,
os próprios agentes
criaram cinco
pra achar esse agente
e encontraram.
Você viu o maluco
que criou isso?
Não vi não.
Mano,
é muito louco.
Aí vendo o Gitmon,
derrefeito,
só viajeito,
eu viajo,
eu viajo mesmo.
Você criou tipo uma espécie
de comunidade
onde os Gitmon
se conectar,
tipo,
com aquele Gitmon
que produz mais,
mais inteligente.
Então...
Criar uma espécie
de comunidade ali
pra ter interesse
entre eles.
Então,
essa é a minha,
é a ideia inicial.
Aqui,
por exemplo,
ó,
aqui eu vou ter que dar uma olhada,
pô,
já vi que tem bug aqui,
ó,
tá vendo?
Os números sumiram aqui.
Depois eu vou dar uma olhada
e eu também percebi
que o Jornal parou.
O Jornal,
ele falava assim,
ah,
todos os dias ele analisava
os commits que eu fiz.
Então ele fala,
notei que o Bruno
manteve uma onda de darará,
então a própria IA
me analisava,
tá ligado?
Ah,
eu acho que tudo é a chave de IA,
depois eu vejo isso aqui.
Mas enfim.
Aí,
a ideia que eu tenho
é de fazer eles,
por exemplo,
o Gitmon,
ele faz amizade
e eles fazem rodinha de amizade
pra trocar ideia.
Aí eles conversam
dos commits do dono,
ah,
esse cara aqui,
pô,
o cara é bom,
não sei o quê.
E depois eu vou capacitar eles
de construir casa,
tipo,
eles construírem a casa deles
e construir,
tipo,
sei lá,
mano,
os caras vão,
eu vou capacitar eles
de eles tomarem decisões
de construção no universo.
Isso,
mano,
porque aí eles ficam autônomos
e vai gerando a própria sociedade
ou comunidade deles ali.
E aí o da hora
pode que fujam um pouco
do seu controle,
porque aí eu arrumar
e passa caralho.
Essa é a minha ideia.
É tipo,
a ideia é o cara olhar
e falar assim,
pô,
esse bagulho aqui
vive
por vontade própria
sem eu saber
o que ele vai fazer.
E aí o cara fica curioso
de saber o que o outro
Gitmon vai fazer.
Aí aqui também,
eu não sei se na nova versão
se eu apaguei,
mas aqui eu criei
tipo uns bichinhos
selvagem
que...
Ah,
esse aqui é outro Gitmon.
Mas é tipo,
é um universo,
mas em algum momento aqui
eu não sei se eu...
Não sei se na...
Aqui eu tinha um bug lá
que eu decidi recomeçar tudo,
mas em algum momento aqui
apareceria tipo uns bichinhos
que você pode matar,
tá ligado?
Como...
Tá aparecendo aí,
tipo esse aí do lado direito?
Não,
esse aí é usuário.
O cara tá fazendo o mato
na hora dele,
tá com uma maconha,
tá porra?
Só que eu não sei se eles
se propagaram,
porque eles andam pra tudo
quanto é lado,
mas eu tinha botado uns
bichinhos selvagens.
Tipo,
quem jogou Ragnarok?
Mano,
eu era...
Foi o único jogo de computador
que eu na época
obciei,
Warcraft também.
Eu gostava de bastante.
Então a ideia é tipo,
meter uns bichinhos
em um Ragnarok aqui.
E aí os bichinhos,
eles são temáticos.
Por exemplo,
é o bug,
é um inseto,
tá ligado?
Que é o bug de programação.
Aí tem um...
Bruno,
será que você conseguiria
colocar habilidade
nesses bichinhos?
Como ele matou,
ele adquire a habilidade
que tava no bichinho?
Posso.
Tudo é possível, né, mano?
Tudo é possível.
Aí aqui,
você dá...
Isso aqui é tipo um...
Como é que chama?
Um drone lá de cachorro.
Aí,
enfim,
mas depois eu vou ver isso aqui.
Pô,
tá longe, mano.
Eu achei que tava curto,
mas tá longe aqui o final da...
Acho que nem...
Não sei se chega.
Aí,
enfim,
tô ficando muito longe da cidade.
Aí a ideia aqui,
tá muito cru ainda,
eu vou colocar um monte de coisa.
Só que eu tenho outros projetos
que pagam, né,
rápido.
Então,
eu preciso focar neles.
Mas depois,
vou ficar mais tranquilo,
de hobby.
Esse projeto aqui é meio hobby.
É um projeto de meio
médio e longo prazo.
Aí...
E aí é.
Aí já tá mapeado no meu spec
criar várias cidades.
Então,
vai ter tipo,
a cidade dos hackers,
vai ter a cidade dos devops,
a cidade do front-end.
Então,
vai ter tipo...
E aí,
cada...
Você pode escolher
onde que você vai spawnar,
onde que você vai nascer, né?
E aí,
enfim...
Depois eu mostro aí pra vocês
um...
Sei lá,
os esquemas desse gitmon aqui.
Aí...
Deixa eu ver se tem outra parada aqui
pra mostrar.
Aqui só tem todas as outras espécies, né?
Eu criei uma espécie
pro Renatão.
Aqui, ó.
Crypto Hacker,
você lembra?
Que delícia,
que delícia.
Você nem deve alimentar
seu gitmon.
Eu vou alimentar
um só por favor.
Vê aí,
deve estar morto,
porque o gitmon morre
se você não cuidar.
Não,
tem poucos que eu morre.
Vezes que eu uso o gitmon,
tá alimentado.
Tá.
Mas tem...
Eu não...
Eu tenho que ver se...
Mano,
teve...
Todo dia tinha um bug
pra resolver
com relação à API do git...
Lá do gitmon.
Mas, enfim...
A ideia é você...
A minha ideia é você não precisar acessar.
Porque aí, uma vez que você acessa,
você é meu.
Eu pego todos os seus dados
todos os dias
sem você...
Tá ligado?
Aí é que...
Bom, enfim...
E aí...
É isso, galera.
Acho que podemos fechar
aí, senão...
Vamos ficar...
Tempo demais.
Tamo junto?
Tamo junto demais.
Tamo junto.
Tamo junto.
Vamos ficar sabendo ir pra academia, né?
Pelo menos fazer o corpo saudável.
Você vai pra academia agora?
Pô...
Pelo menos...
O cara dorme bem.
Vai, eu tenho...
Tem que me sentir até mal.
Tem uns dias que eu não vou.
A única coisa que eu faço
que me dá...
É paz, assim.
Porque o dia todo é...
Tá louco, cara.
Eu também...
Tomei que te arrumar, né?
Pô...
Eu peço 4 horas da manhã, às vezes.
Só ontem que eu dormi 3 e pouco da manhã.
Caso hoje...
É.
Deu uma hora...
Também.
Dormi 3 horas também.
Dei as 3 da manhã.
Mas não sei louco.
Eu não gosto disso, não.
Preciso...
Mas é que eu fico...
Mano, a pior sensação que eu tenho
é dormir com algum BO
que eu não consigo resolver.
Eu quero resolver a parada...
Na cabeça eu fico preso ali.
É.
Mas aí ontem eu falei...
Não, eu vou...
Daqui a pouco é 6 horas da manhã.
Eu tô aqui igual um zumbi.
Enfim.
Mas é isso.
Então valeu, galera.
Obrigado aí pelo tempo de cada um.
Tamo junto.
Fiquei com Deus.
E um abraço.
Qualquer coisa, tamo aí.
Um abraço.
Tchau, tchau.
Ô, mano...
Tchau, tchau.
