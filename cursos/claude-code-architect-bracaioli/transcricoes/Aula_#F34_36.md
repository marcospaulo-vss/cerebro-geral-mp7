---
tipo: transcricao-aula
curso: Claude Code Architect
especialista: Bruno Bracaioli
modulo: "05. Módulo 1 - Fundamentos"
tag: "#F34"
message_id: 36
duracao_minutos: 5.6
tamanho_mb: 59.56
atualizado: 2026-10-19
---

# #F34 05. Modelos Claude Opus, Sonnet e Haiku — Quando Usar Cada Um

- **Curso:** [[cursos/claude-code-architect-bracaioli/CURSO|Claude Code Architect (Bruno Bracaioli)]]
- **Módulo:** `05. Módulo 1 - Fundamentos`
- **Duração:** `5.6 min` | **Tamanho do Arquivo Original:** `59.56 MB`
- **Cérebro de Referência:** [[cerebros_referencias/Bruno_Bracaioli/PERFIL_E_FRAMEWORKS|Dossiê Bruno Bracaioli]]
- **Voltar ao Índice:** [[cursos/claude-code-architect-bracaioli/00_INDICE_CLAUDE_CODE_ARCHITECT|Índice de Aulas]]

---

## ⏱️ Transcrição Detalhada com Carimbos de Tempo

[00:00 - 00:20] Fala pessoal, bem-vindos a mais uma aula aqui do nosso treinamento de Cloud Code. E dessa vez vamos falar sobre as famílias de modelos. Cada uma delas foi criada para um objetivo, tá? Não é uma escada, não significa que o Raico é pior que o Sonnet é pior que o Opus. Cada um deles tem uma utilidade, tá? O porquê dele existir.
[00:20 - 00:36] Então, por isso que você, só curiosidade, por isso que você tem o Cloud Opus sempre 4.6, 4.7, o Sonnet é a mesma coisa, e você nunca tem a, agora não existe mais o Raico, se ele fosse pior. Então, eles têm motivos para existir. E quais são esses motivos?
[00:36 - 00:59] Então, quando falamos de família de modelos, nós temos três principais características que temos que prestar atenção. Temos a velocidade, com o tempo que ele demora para executar uma ação, temos o nível de raciocínio que ele vai demandar para fazer aquilo, então o nível de complexidade daquela tarefa, e temos também o preço.
[00:59 - 01:07] Então, são três artísticas que a gente tem que sempre se preocupar e que a gente tem que levar em consideração quando formos escolher o modelo para a nossa aplicação.
[01:08 - 01:23] Opus, ele é o modelo mais capaz, inteligente, o gênio, só que ele é mais lerdo, então ele demora para, porque ele demora mais tempo pensando, ele é mais pesado, ele tem mais, ele foi treinado com mais parâmetros, enfim, ele foi, teve mais processos ali de fine tuning,
[01:23 - 01:41] que é o processo de refino daquele modelo, então ele é muito bom para planejamento e a spec drive, né, e também fazer tarefas que são, que demandam de muitas sub-steps, então primeiro isso, aquilo, depois aquilo, para que ele consiga, e ele consegue manter a qualidade em todas elas.
[01:41 - 01:50] O Sonnet, ele é como se fosse, ele está ali no meio da balança, então ele também é um modelo que foi treinado com muitos parâmetros, ele é um pouco mais rápido, um pouco mais barato,
[01:51 - 02:04] e só que ele não é tão mais flexível, ele não tem tanta capacidade de realizar ações complexas, para isso você, você utiliza o Opus, só que ele é bom em executar, então tarefas de código, ele é muito bom, tá,
[02:04 - 02:15] por isso que quando a gente vai desenvolver um projeto, nós utilizamos o Opus, Opus Plan, que é uma categoria que ele mescla os dois, o Opus junto com o Sonnet,
[02:15 - 02:20] então Opus para pensar e o Sonnet para executar, isso a nível de código.
[02:20 - 02:32] E o Raikou, que é o mais rápido, o mais ninja deles, só que ele não pensa muito, ele só executa, tá, e ele é bom para atividades onde a velocidade é muito importante,
[02:32 - 02:43] então você já deve ter talvez imaginado para chat, para utilizar ele como agente de WhatsApp, Instagram, para responder direct, baseado ali em instruções diretas,
[02:43 - 02:52] ele é bom para executar tarefas simples, tá, então como eu falei, agentes de WhatsApp, Instagram, ele é muito bom para isso.
[02:52 - 02:59] E como eu disse, cada um deles vai ser melhor numa situação, não existe o melhor modelo, existe o melhor modelo para aquela situação,
[02:59 - 03:01] aquela execução que você precisa realizar.
[03:02 - 03:11] Então aqui eu já adiantei, né, mas temos os Ops para spec, arquitetura, analisar bugs, então teve algum problema, ele vai analisar,
[03:12 - 03:17] refatorar código, mas aqui eu trocaria para refatorar, na verdade planejar a refatoração,
[03:17 - 03:22] ah, eu acho que dá para o melhor utilizar ele também, que ele tem tomada de decisão.
[03:22 - 03:28] E relacionado a cibersegurança, então ele é muito bom para isso também, inclusive você já deve ter ouvido falar que vai lançar o Mythos,
[03:28 - 03:32] não sei quando você está assistindo, se já lançou, que é tudo muito rápido, mas temos o Cloud Mythos,
[03:32 - 03:35] que vai ser ali focado principalmente em Cyber Security.
[03:36 - 03:43] Temos então o Sonet, muito bom para executar código, então ele codar, ele escrever,
[03:44 - 03:50] o revisar e refatorar arquivos, escrever testes, migrar API, default, começa por aqui,
[03:50 - 03:53] porque ele é equilíbrio entre velocidade, preço e raciocínio, tá?
[03:53 - 03:58] E o Raico Subagents, como pesquisas na internet, ele é bom para executar isso,
[03:58 - 04:00] então você cria um super agente lá para fazer uma pesquisa na internet rapidinho,
[04:01 - 04:05] ele busca a informação, lembrando, pesquisa na internet é principalmente utilizado
[04:05 - 04:10] para buscar informações que estão fora da janela de contexto do Cloud,
[04:10 - 04:12] então buscar informação, o que aconteceu ontem?
[04:12 - 04:14] Ele vai lá e busca rápido para você.
[04:15 - 04:22] UCs, que são a execução de ações pré-programadas, que são ativadas por um determinado acontecimento,
[04:22 - 04:24] um evento, tá? A gente vai falar disso depois.
[04:25 - 04:27] Geração em lote, sei lá o que ele quis dizer com isso aqui,
[04:28 - 04:33] mas o que basicamente é você, sei lá, não faço ideia do que ele quis dizer com isso aqui.
[04:34 - 04:37] E o quando o custo importa.
[04:37 - 04:41] Então, você quer, como eu disse, você quer, imagina, vai criar um AI de atendimento
[04:41 - 04:45] que vai falar com 100, 1000, 100 ou 1000 clientes num dia,
[04:46 - 04:50] pô, você usar o Ops, além de ficar com um delay maior, perder tempo e custo,
[04:50 - 04:54] pô, você vai precisar, você consegue atender com volume, é mais leve,
[04:54 - 04:57] também tem a questão de uso computacional menor.
[04:58 - 05:02] Então, regra prática, começa com o Sonet, se for o caso, tá?
[05:02 - 05:09] Eu recomendo usar o Ops para planejar e o Sonet para você ali executar.
[05:10 - 05:12] Dependendo da ação, usa só o Ops.
[05:12 - 05:16] E suba para o Ops quando travar, desporrar e quando estiver repetindo a mesma tarefa.
[05:16 - 05:19] Isso aqui é mais ou menos, tá?
[05:19 - 05:22] Nas aulas práticas vai ficar mais claro o que eu quero dizer.
[05:22 - 05:24] Então é isso, espero que tenham gostado dessa aula.
[05:25 - 05:29] Fiquei com Deus e na próxima vamos falar sobre os arquivos que ensinam a gente.
[05:29 - 05:34] CloudMD, Sessions, Skills, Hooks, vamos entender a diferença de cada um deles para cada um certo.
[05:35 - 05:36] Espero que tenham gostado, um abraço, clique com Deus.

---

## 📄 Transcrição Integral Contínua

Fala pessoal, bem-vindos a mais uma aula aqui do nosso treinamento de Cloud Code. E dessa vez vamos falar sobre as famílias de modelos. Cada uma delas foi criada para um objetivo, tá? Não é uma escada, não significa que o Raico é pior que o Sonnet é pior que o Opus. Cada um deles tem uma utilidade, tá? O porquê dele existir.
Então, por isso que você, só curiosidade, por isso que você tem o Cloud Opus sempre 4.6, 4.7, o Sonnet é a mesma coisa, e você nunca tem a, agora não existe mais o Raico, se ele fosse pior. Então, eles têm motivos para existir. E quais são esses motivos?
Então, quando falamos de família de modelos, nós temos três principais características que temos que prestar atenção. Temos a velocidade, com o tempo que ele demora para executar uma ação, temos o nível de raciocínio que ele vai demandar para fazer aquilo, então o nível de complexidade daquela tarefa, e temos também o preço.
Então, são três artísticas que a gente tem que sempre se preocupar e que a gente tem que levar em consideração quando formos escolher o modelo para a nossa aplicação.
Opus, ele é o modelo mais capaz, inteligente, o gênio, só que ele é mais lerdo, então ele demora para, porque ele demora mais tempo pensando, ele é mais pesado, ele tem mais, ele foi treinado com mais parâmetros, enfim, ele foi, teve mais processos ali de fine tuning,
que é o processo de refino daquele modelo, então ele é muito bom para planejamento e a spec drive, né, e também fazer tarefas que são, que demandam de muitas sub-steps, então primeiro isso, aquilo, depois aquilo, para que ele consiga, e ele consegue manter a qualidade em todas elas.
O Sonnet, ele é como se fosse, ele está ali no meio da balança, então ele também é um modelo que foi treinado com muitos parâmetros, ele é um pouco mais rápido, um pouco mais barato,
e só que ele não é tão mais flexível, ele não tem tanta capacidade de realizar ações complexas, para isso você, você utiliza o Opus, só que ele é bom em executar, então tarefas de código, ele é muito bom, tá,
por isso que quando a gente vai desenvolver um projeto, nós utilizamos o Opus, Opus Plan, que é uma categoria que ele mescla os dois, o Opus junto com o Sonnet,
então Opus para pensar e o Sonnet para executar, isso a nível de código.
E o Raikou, que é o mais rápido, o mais ninja deles, só que ele não pensa muito, ele só executa, tá, e ele é bom para atividades onde a velocidade é muito importante,
então você já deve ter talvez imaginado para chat, para utilizar ele como agente de WhatsApp, Instagram, para responder direct, baseado ali em instruções diretas,
ele é bom para executar tarefas simples, tá, então como eu falei, agentes de WhatsApp, Instagram, ele é muito bom para isso.
E como eu disse, cada um deles vai ser melhor numa situação, não existe o melhor modelo, existe o melhor modelo para aquela situação,
aquela execução que você precisa realizar.
Então aqui eu já adiantei, né, mas temos os Ops para spec, arquitetura, analisar bugs, então teve algum problema, ele vai analisar,
refatorar código, mas aqui eu trocaria para refatorar, na verdade planejar a refatoração,
ah, eu acho que dá para o melhor utilizar ele também, que ele tem tomada de decisão.
E relacionado a cibersegurança, então ele é muito bom para isso também, inclusive você já deve ter ouvido falar que vai lançar o Mythos,
não sei quando você está assistindo, se já lançou, que é tudo muito rápido, mas temos o Cloud Mythos,
que vai ser ali focado principalmente em Cyber Security.
Temos então o Sonet, muito bom para executar código, então ele codar, ele escrever,
o revisar e refatorar arquivos, escrever testes, migrar API, default, começa por aqui,
porque ele é equilíbrio entre velocidade, preço e raciocínio, tá?
E o Raico Subagents, como pesquisas na internet, ele é bom para executar isso,
então você cria um super agente lá para fazer uma pesquisa na internet rapidinho,
ele busca a informação, lembrando, pesquisa na internet é principalmente utilizado
para buscar informações que estão fora da janela de contexto do Cloud,
então buscar informação, o que aconteceu ontem?
Ele vai lá e busca rápido para você.
UCs, que são a execução de ações pré-programadas, que são ativadas por um determinado acontecimento,
um evento, tá? A gente vai falar disso depois.
Geração em lote, sei lá o que ele quis dizer com isso aqui,
mas o que basicamente é você, sei lá, não faço ideia do que ele quis dizer com isso aqui.
E o quando o custo importa.
Então, você quer, como eu disse, você quer, imagina, vai criar um AI de atendimento
que vai falar com 100, 1000, 100 ou 1000 clientes num dia,
pô, você usar o Ops, além de ficar com um delay maior, perder tempo e custo,
pô, você vai precisar, você consegue atender com volume, é mais leve,
também tem a questão de uso computacional menor.
Então, regra prática, começa com o Sonet, se for o caso, tá?
Eu recomendo usar o Ops para planejar e o Sonet para você ali executar.
Dependendo da ação, usa só o Ops.
E suba para o Ops quando travar, desporrar e quando estiver repetindo a mesma tarefa.
Isso aqui é mais ou menos, tá?
Nas aulas práticas vai ficar mais claro o que eu quero dizer.
Então é isso, espero que tenham gostado dessa aula.
Fiquei com Deus e na próxima vamos falar sobre os arquivos que ensinam a gente.
CloudMD, Sessions, Skills, Hooks, vamos entender a diferença de cada um deles para cada um certo.
Espero que tenham gostado, um abraço, clique com Deus.
