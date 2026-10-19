---
tipo: transcricao-aula
curso: Claude Code Architect
especialista: Bruno Bracaioli
modulo: "08. Módulo 4 - Arquitetura de Software, Stacks e Projetos que iremos construir"
tag: "#F45"
message_id: 47
duracao_minutos: 10.1
tamanho_mb: 184.4
atualizado: 2026-10-19
---

# #F45 03AS3F~1

- **Curso:** [[cursos/claude-code-architect-bracaioli/CURSO|Claude Code Architect (Bruno Bracaioli)]]
- **Módulo:** `08. Módulo 4 - Arquitetura de Software, Stacks e Projetos que iremos construir`
- **Duração:** `10.1 min` | **Tamanho do Arquivo Original:** `184.4 MB`
- **Cérebro de Referência:** [[cerebros_referencias/Bruno_Bracaioli/PERFIL_E_FRAMEWORKS|Dossiê Bruno Bracaioli]]
- **Voltar ao Índice:** [[cursos/claude-code-architect-bracaioli/00_INDICE_CLAUDE_CODE_ARCHITECT|Índice de Aulas]]

---

## ⏱️ Transcrição Detalhada com Carimbos de Tempo

[00:00 - 00:12] Fala pessoal, bem-vindos a mais uma aula aqui do nosso treinamento de Cloud Code e agora vamos falar sobre as formas que temos para que possamos iniciar os trabalhos de desenvolvimento realmente.
[00:12 - 00:26] Para isso, como eu havia comentado na aula passada, temos três formas, que são o Cloud Desktop, que você pode fazer o download aqui, temos dentro do VS Code, na verdade tem outras, mas essas três principais,
[00:26 - 00:52] e temos VS Code, uma ferramenta de desenvolvimento bem, acho que a gente chama de IDE, né, e ela é uma das mais usadas no mundo para você conseguir realizar ou desenvolver seus projetos e temos também via CLI, que é a forma ali mais hardcore, digamos assim, tá, você pode utilizar a que você tiver mais familiaridade ou se você quiser, enfim, dependendo do nível de dificuldade ali,
[00:52 - 01:19] ali talvez, né, que você queira se dedicar para você desenvolver seus projetos. Obviamente, cada uma delas tem características e limitações, o Cloud aqui, o Cloud Desktop, ele é muito fácil de você baixar e começar a trabalhar, mas ele tem limitações de como, por exemplo, você dificilmente, você não consegue acessar ali o arquivo visualmente e editar ele na unha caso queira, você tem que pedir para o Cloud, e aí às vezes é meio esquisito você pedir para o Cloud
[01:19 - 01:48] e você pode editar um arquivo cujo, cujo arquivo em si bloqueia o acesso dele a aquele arquivo, então não dá, você tem que ter, tem que ter outra forma de você editar, mas talvez para casos simples, você pode utilizar o Cloud e também, dependendo do cenário, tá, enfim, conectar a MCP é mais fácil, você pode fazer um híbrido, trabalhar com vários ao mesmo tempo, dependendo do que você precisa, então, é muito, é muito tranquilo de você,
[01:48 - 02:02] ser muito flexível a forma que você vai trabalhar. Para instalar o Cloud Desktop, muito simples, basta clicar aqui, depois disso você vai fazer só avançar, default, né, só avançar, avançar, avançar, já as opções pré-configuradas, e aí você vai clicar
[02:02 - 02:22] e vai abrir numa tela semelhante a essa, vai obviamente fazer a sua conexão, tá, com o Cloud, para colocar a sua conta existente, você tem que ter pelo menos ali um plano Pro, plano Max, para que a gente pode trabalhar com o plano gratuito, sim, mas é recomendado que você tenha pelo menos o Pro, para que você tenha ali, por exemplo, eu tenho o Max,
[02:22 - 02:35] que é o plano máximo, e o meu já está aí falando que vai acabar o meu, eu uso muito, muito, muito, de verdade, e vai renovar a madrugada de hoje para amanhã, às três da manhã.
[02:35 - 02:45] Então, compensa para o meu caso que sou um heavy user, né, eu trabalho realmente com isso, desenvolvo cinco projetos, sete projetos por semana, então para mim compensa bastante.
[02:46 - 03:03] Mas você pelo menos tem que ter ali um plano Pro, para você desenvolver um projeto, talvez, ter uma sequência de desenvolvimento, tá, e obviamente eu vou falar dicas para a gente reduzir custos do, para você economizar tokens, né, e os limites que a Antropik coloca, dependendo do seu plano.
[03:03 - 03:18] Então, vamos falar disso também durante o desenvolvimento, e depois de você, pô, começou aqui a desenvolver com o Cláudio no desktop, é muito simples de você fazer a configuração inicial, você aqui, por exemplo,
[03:18 - 03:38] Eu já vou aproveitar e falar, né, que eu tinha mostrado desse repositório que eu criei, para que você consiga, fala gitmone, para que você consiga, né, começar a desenvolver já no desktop, lá no desktop,
[03:39 - 03:43] basta que você clica aqui em code, faça o download dele, beleza?
[03:43 - 03:55] Depois você pode, deixa eu ver se eu consigo já fazer uma gambiarra aqui, você pode clicar e abrir pasta, copiar, ele não abre o arquivo zip, sem problema,
[03:55 - 04:08] você vai aqui na sua pasta de downloads, copia, joga para a pasta que você, ou pode fazer por aqui mesmo, você pode extrair tudo, escolhe a pasta que você quer desenvolver,
[04:08 - 04:26] pegar aqui, vou chamar aqui em C, vou criar Projects, e duas vezes, e selecionar pasta, ele vai direcionar para lá, e aí você pode já aqui trocar, opa,
[04:27 - 04:40] você pode aqui clicar, né, duas vezes devagar, você consegue colocar o nome que você quiser de projeto aqui, por exemplo, que seria o business dossier.
[04:43 - 04:49] Toda vez, na verdade, eu gosto de colocar nomes de projeto com underline, underline, beleza?
[04:49 - 05:03] Então, e aí, depois disso, basta que você clique aqui, abrir pasta, e vá onde você colocou o projeto, então Projects, aqui, pronto, selecionar,
[05:03 - 05:10] e a partir de então, tudo que você mandar aqui, vai funcionar dentro, lá, o cloud vai trabalhar dentro do seu projeto.
[05:11 - 05:18] Aqui é interessante, rapidamente, caso você não conheça a interface, mostrar aqui, que para você alterar, para modo de planejamento,
[05:18 - 05:25] modo automático, dependendo aqui do modelo que você estiver usando, tá, por exemplo, o, se não me engano, o modelo automático,
[05:25 - 05:33] o, se você for utilizar o Cloud Opus, o Cloud Sonnet, ele não permite o modo planejamento, e também não permite o modo automático, tá,
[05:33 - 05:40] ele é exclusivo do modelo Opus, que é o mais caro, tá, então é uma tropa que tem os, para os negócios dela, para ganhar mais dinheiro, né.
[05:41 - 05:49] Aqui você seleciona o modelo, então, pode selecionar aqui qual que você quer, mas depois eu falo porque que existe o Opus 4.7
[05:49 - 05:57] e o Opus 4.7, 1 milhão, obviamente, são tokens, mas se você tem uma configuração que a gente vai ver quando a gente abrir o VS Code,
[05:57 - 06:09] ou também o, lá, o CLI, mas que você consegue desligar a telemetria, tá, por exemplo, a telemetria é tudo que, dados de, metadados, na verdade,
[06:09 - 06:16] do que você está executando, como latência, delay, enfim, são enviados para Antropic, para eles analisarem a performance do Cloud, tá,
[06:16 - 06:22] então, nenhum dado sigiloso seu é enviado, mas são dados ali de telemetria, mas tem gente que desativa, pura bobagem, ao meu ver,
[06:23 - 06:31] e quando você desativa, automaticamente, ele desabilita o Opus 4.7, 1 milhão de tokens, então você fica só com esse aqui,
[06:31 - 06:34] uma curiosidade aí, caso você não saiba, não saiba.
[06:35 - 06:42] E aqui temos o esforço, né, quanto que ele vai pensar, então se for uma tarefa muito difícil, você coloca no max,
[06:42 - 06:48] se for uma tarefa ali, pô, já sabe o que fazer, é só seguir o planner, né, o spec drive,
[06:48 - 06:54] você pode colocar alto ou médio, depende do que o Cloud vai fazer ali, do nível da dificuldade,
[06:54 - 07:04] e se você tiver uma tarefa que é muito difícil, você pode colocar modo planejamento, misturar com, na verdade, só recapitulando,
[07:04 - 07:11] o modo planejamento não é que é nível de dificuldade, mas sim se, quando você vai desenvolver o spec, por exemplo,
[07:11 - 07:12] a gente vai ver isso depois.
[07:13 - 07:19] Então, quer desenvolver o spec ou plano, tomada de decisão, decidir o que fazer antes de sair fazendo,
[07:19 - 07:26] coloca o modo planejamento, e aqui você coloca no máximo para que os dois juntos,
[07:26 - 07:32] que é como se, esse aí é como se fosse o UltraThink, tá, caso você venha do CLI ou do VS Code,
[07:32 - 07:38] e com isso o Cloud, ele vai ter o máximo ali da capacidade dele ativada.
[07:38 - 07:44] E para curiosidade também, para que a gente possa fazer algumas configurações aqui dentro,
[07:44 - 07:47] para a gente ganhar tempo, você vem aqui no Cloud Code, ali, configurações,
[07:47 - 07:55] e você pode aqui permitir configurar algumas opções para que você tenha um fluxo de desenvolvimento mais rápido.
[07:56 - 07:59] Então, por exemplo, permitir modo de permissões automáticas,
[08:00 - 08:03] chamar atenção nas notificações, você pode habilitar ou desativar,
[08:03 - 08:08] manter a sessão de visualização, enfim, tem coisa aqui, tem que dar uma lida aqui,
[08:08 - 08:11] também não me importa de, tem coisa aqui que é firula.
[08:12 - 08:16] Mas tem algumas coisas bem legais, por exemplo, corrigir pull requests automaticamente,
[08:16 - 08:19] criar como rascunho quando ele cria pull requests.
[08:20 - 08:26] Pull requests é o famoso PR, tá, então é um PR, é um commit lá, um push,
[08:26 - 08:30] que vai lá para o repositório, só que ele não vai direto para a main, né,
[08:30 - 08:36] então, geralmente você, é para alguém analisa, ou você mesmo depois, enfim,
[08:36 - 08:43] e aí sim, você faz o merge, tá, que é para, ele integra ali com o repositório corretamente,
[08:44 - 08:45] para o original, né, o principal.
[08:47 - 08:52] Mas a gente não vai falar muito do GitHub nesse treinamento, tá, isso aí é com o tempo que você vai pegando.
[08:53 - 08:58] Então, beleza, tem algumas configurações aqui, dá uma lida, vê o que você quer configurar.
[08:58 - 09:04] Eu tenho aqui, ó, Google Cloud for Chrome, para você, pô, configurar as políticas,
[09:05 - 09:09] depois dá uma voltinha aqui, para que você possa configurar e deixar com a sua cara.
[09:10 - 09:16] O meu, provavelmente, ele está no escuro, mas você pode colocar ele com a interface branca,
[09:16 - 09:19] se você for doido ou doida, mal no meu ver, não é mais brincadeira,
[09:19 - 09:23] mas por preferência, geralmente o programador gosta de dark mode.
[09:24 - 09:29] E, beleza, então falamos aqui do nosso Cloud Desktop.
[09:29 - 09:34] Eu vou parar essa aula por aqui, para que seja organizado lá no título, né,
[09:34 - 09:40] para quem for utilizar o Desktop, ou melhor, quem for utilizar o VS Code,
[09:40 - 09:45] não precise ver essa aula novamente, e na verdade esse trecho nem vai, eu vou cortar.
[09:45 - 09:50] Então, essa aula foi aqui para o Cloud Desktop,
[09:52 - 09:55] e na aula seguinte nós vamos falar sobre as outras opções,
[09:56 - 09:59] provavelmente falar já do VS Code, beleza?
[10:00 - 10:01] Então é isso, espero que tenham gostado,
[10:01 - 10:03] fiquem com Deus e até a próxima aula.

---

## 📄 Transcrição Integral Contínua

Fala pessoal, bem-vindos a mais uma aula aqui do nosso treinamento de Cloud Code e agora vamos falar sobre as formas que temos para que possamos iniciar os trabalhos de desenvolvimento realmente.
Para isso, como eu havia comentado na aula passada, temos três formas, que são o Cloud Desktop, que você pode fazer o download aqui, temos dentro do VS Code, na verdade tem outras, mas essas três principais,
e temos VS Code, uma ferramenta de desenvolvimento bem, acho que a gente chama de IDE, né, e ela é uma das mais usadas no mundo para você conseguir realizar ou desenvolver seus projetos e temos também via CLI, que é a forma ali mais hardcore, digamos assim, tá, você pode utilizar a que você tiver mais familiaridade ou se você quiser, enfim, dependendo do nível de dificuldade ali,
ali talvez, né, que você queira se dedicar para você desenvolver seus projetos. Obviamente, cada uma delas tem características e limitações, o Cloud aqui, o Cloud Desktop, ele é muito fácil de você baixar e começar a trabalhar, mas ele tem limitações de como, por exemplo, você dificilmente, você não consegue acessar ali o arquivo visualmente e editar ele na unha caso queira, você tem que pedir para o Cloud, e aí às vezes é meio esquisito você pedir para o Cloud
e você pode editar um arquivo cujo, cujo arquivo em si bloqueia o acesso dele a aquele arquivo, então não dá, você tem que ter, tem que ter outra forma de você editar, mas talvez para casos simples, você pode utilizar o Cloud e também, dependendo do cenário, tá, enfim, conectar a MCP é mais fácil, você pode fazer um híbrido, trabalhar com vários ao mesmo tempo, dependendo do que você precisa, então, é muito, é muito tranquilo de você,
ser muito flexível a forma que você vai trabalhar. Para instalar o Cloud Desktop, muito simples, basta clicar aqui, depois disso você vai fazer só avançar, default, né, só avançar, avançar, avançar, já as opções pré-configuradas, e aí você vai clicar
e vai abrir numa tela semelhante a essa, vai obviamente fazer a sua conexão, tá, com o Cloud, para colocar a sua conta existente, você tem que ter pelo menos ali um plano Pro, plano Max, para que a gente pode trabalhar com o plano gratuito, sim, mas é recomendado que você tenha pelo menos o Pro, para que você tenha ali, por exemplo, eu tenho o Max,
que é o plano máximo, e o meu já está aí falando que vai acabar o meu, eu uso muito, muito, muito, de verdade, e vai renovar a madrugada de hoje para amanhã, às três da manhã.
Então, compensa para o meu caso que sou um heavy user, né, eu trabalho realmente com isso, desenvolvo cinco projetos, sete projetos por semana, então para mim compensa bastante.
Mas você pelo menos tem que ter ali um plano Pro, para você desenvolver um projeto, talvez, ter uma sequência de desenvolvimento, tá, e obviamente eu vou falar dicas para a gente reduzir custos do, para você economizar tokens, né, e os limites que a Antropik coloca, dependendo do seu plano.
Então, vamos falar disso também durante o desenvolvimento, e depois de você, pô, começou aqui a desenvolver com o Cláudio no desktop, é muito simples de você fazer a configuração inicial, você aqui, por exemplo,
Eu já vou aproveitar e falar, né, que eu tinha mostrado desse repositório que eu criei, para que você consiga, fala gitmone, para que você consiga, né, começar a desenvolver já no desktop, lá no desktop,
basta que você clica aqui em code, faça o download dele, beleza?
Depois você pode, deixa eu ver se eu consigo já fazer uma gambiarra aqui, você pode clicar e abrir pasta, copiar, ele não abre o arquivo zip, sem problema,
você vai aqui na sua pasta de downloads, copia, joga para a pasta que você, ou pode fazer por aqui mesmo, você pode extrair tudo, escolhe a pasta que você quer desenvolver,
pegar aqui, vou chamar aqui em C, vou criar Projects, e duas vezes, e selecionar pasta, ele vai direcionar para lá, e aí você pode já aqui trocar, opa,
você pode aqui clicar, né, duas vezes devagar, você consegue colocar o nome que você quiser de projeto aqui, por exemplo, que seria o business dossier.
Toda vez, na verdade, eu gosto de colocar nomes de projeto com underline, underline, beleza?
Então, e aí, depois disso, basta que você clique aqui, abrir pasta, e vá onde você colocou o projeto, então Projects, aqui, pronto, selecionar,
e a partir de então, tudo que você mandar aqui, vai funcionar dentro, lá, o cloud vai trabalhar dentro do seu projeto.
Aqui é interessante, rapidamente, caso você não conheça a interface, mostrar aqui, que para você alterar, para modo de planejamento,
modo automático, dependendo aqui do modelo que você estiver usando, tá, por exemplo, o, se não me engano, o modelo automático,
o, se você for utilizar o Cloud Opus, o Cloud Sonnet, ele não permite o modo planejamento, e também não permite o modo automático, tá,
ele é exclusivo do modelo Opus, que é o mais caro, tá, então é uma tropa que tem os, para os negócios dela, para ganhar mais dinheiro, né.
Aqui você seleciona o modelo, então, pode selecionar aqui qual que você quer, mas depois eu falo porque que existe o Opus 4.7
e o Opus 4.7, 1 milhão, obviamente, são tokens, mas se você tem uma configuração que a gente vai ver quando a gente abrir o VS Code,
ou também o, lá, o CLI, mas que você consegue desligar a telemetria, tá, por exemplo, a telemetria é tudo que, dados de, metadados, na verdade,
do que você está executando, como latência, delay, enfim, são enviados para Antropic, para eles analisarem a performance do Cloud, tá,
então, nenhum dado sigiloso seu é enviado, mas são dados ali de telemetria, mas tem gente que desativa, pura bobagem, ao meu ver,
e quando você desativa, automaticamente, ele desabilita o Opus 4.7, 1 milhão de tokens, então você fica só com esse aqui,
uma curiosidade aí, caso você não saiba, não saiba.
E aqui temos o esforço, né, quanto que ele vai pensar, então se for uma tarefa muito difícil, você coloca no max,
se for uma tarefa ali, pô, já sabe o que fazer, é só seguir o planner, né, o spec drive,
você pode colocar alto ou médio, depende do que o Cloud vai fazer ali, do nível da dificuldade,
e se você tiver uma tarefa que é muito difícil, você pode colocar modo planejamento, misturar com, na verdade, só recapitulando,
o modo planejamento não é que é nível de dificuldade, mas sim se, quando você vai desenvolver o spec, por exemplo,
a gente vai ver isso depois.
Então, quer desenvolver o spec ou plano, tomada de decisão, decidir o que fazer antes de sair fazendo,
coloca o modo planejamento, e aqui você coloca no máximo para que os dois juntos,
que é como se, esse aí é como se fosse o UltraThink, tá, caso você venha do CLI ou do VS Code,
e com isso o Cloud, ele vai ter o máximo ali da capacidade dele ativada.
E para curiosidade também, para que a gente possa fazer algumas configurações aqui dentro,
para a gente ganhar tempo, você vem aqui no Cloud Code, ali, configurações,
e você pode aqui permitir configurar algumas opções para que você tenha um fluxo de desenvolvimento mais rápido.
Então, por exemplo, permitir modo de permissões automáticas,
chamar atenção nas notificações, você pode habilitar ou desativar,
manter a sessão de visualização, enfim, tem coisa aqui, tem que dar uma lida aqui,
também não me importa de, tem coisa aqui que é firula.
Mas tem algumas coisas bem legais, por exemplo, corrigir pull requests automaticamente,
criar como rascunho quando ele cria pull requests.
Pull requests é o famoso PR, tá, então é um PR, é um commit lá, um push,
que vai lá para o repositório, só que ele não vai direto para a main, né,
então, geralmente você, é para alguém analisa, ou você mesmo depois, enfim,
e aí sim, você faz o merge, tá, que é para, ele integra ali com o repositório corretamente,
para o original, né, o principal.
Mas a gente não vai falar muito do GitHub nesse treinamento, tá, isso aí é com o tempo que você vai pegando.
Então, beleza, tem algumas configurações aqui, dá uma lida, vê o que você quer configurar.
Eu tenho aqui, ó, Google Cloud for Chrome, para você, pô, configurar as políticas,
depois dá uma voltinha aqui, para que você possa configurar e deixar com a sua cara.
O meu, provavelmente, ele está no escuro, mas você pode colocar ele com a interface branca,
se você for doido ou doida, mal no meu ver, não é mais brincadeira,
mas por preferência, geralmente o programador gosta de dark mode.
E, beleza, então falamos aqui do nosso Cloud Desktop.
Eu vou parar essa aula por aqui, para que seja organizado lá no título, né,
para quem for utilizar o Desktop, ou melhor, quem for utilizar o VS Code,
não precise ver essa aula novamente, e na verdade esse trecho nem vai, eu vou cortar.
Então, essa aula foi aqui para o Cloud Desktop,
e na aula seguinte nós vamos falar sobre as outras opções,
provavelmente falar já do VS Code, beleza?
Então é isso, espero que tenham gostado,
fiquem com Deus e até a próxima aula.
