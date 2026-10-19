---
tipo: transcricao-aula
curso: Claude Code Architect
especialista: Bruno Bracaioli
modulo: "07. Módulo 3 - Escala"
tag: "#F39"
message_id: 41
duracao_minutos: 2.5
tamanho_mb: 30.35
atualizado: 2026-10-19
---

# #F39 01. Multi-Agents Times de IA Trabalhando em Paralelo

- **Curso:** [[cursos/claude-code-architect-bracaioli/CURSO|Claude Code Architect (Bruno Bracaioli)]]
- **Módulo:** `07. Módulo 3 - Escala`
- **Duração:** `2.5 min` | **Tamanho do Arquivo Original:** `30.35 MB`
- **Cérebro de Referência:** [[cerebros_referencias/Bruno_Bracaioli/PERFIL_E_FRAMEWORKS|Dossiê Bruno Bracaioli]]
- **Voltar ao Índice:** [[cursos/claude-code-architect-bracaioli/00_INDICE_CLAUDE_CODE_ARCHITECT|Índice de Aulas]]

---

## ⏱️ Transcrição Detalhada com Carimbos de Tempo

[00:00 - 00:15] Fala pessoal, bem-vindos a mais uma aula aqui do nosso treinamento e dessa vez vamos falar sobre o assunto que a galera pira demais, que são os times de agentes que trabalham em paralelo, em conjunto, de forma assíncrona, ou seja, cada um faz uma coisa ao mesmo tempo e são orquestrados pelo Cloud Code.
[00:15 - 00:30] Então, o próprio Cloud, ele é capaz de criar esses agentes de forma efêmera, ou seja, ele pode do nada ali materializar um agente que vai executar, vai criar o front-end e logo depois ele dá um kill no agente que não vai ser mais necessário.
[00:30 - 00:42] Porém, ele pode decidir manter esse agente criado, esses sub-agents, caso ele entenda que ele vai precisar dele mais vezes. Então, é uma forma mais otimizada de executar.
[00:42 - 00:53] E aí você pode falar, pô, mas qual que é a diferença de você criar sub-agents lá e você criar aqui o orquestrador, né, essa funcionalidade experimental que a Anthropic liberou para a gente.
[00:53 - 01:05] A diferença é que o agente vai ser executado ali de forma assíncrona, né, então o Cloud vai falar, bom, preciso fazer tal coisa, eu vou criar, ou eu vou gerar o agente X, ou eu vou usar o agente X, ou ele mesmo vai fazer.
[01:05 - 01:16] Já quando você habilita o Cloud Code Experimental Agents Teams, você consegue, o Cloud, ele vai, ele não tem agentes, ele pode simplesmente decidir criar.
[01:17 - 01:23] Então, isso é bem legal, bem top, ele pode criar três ao mesmo tempo, cinco ao mesmo tempo, que vão executar tarefas e ele vai comandando,
[01:23 - 01:31] falar assim, ah, esse cara conseguiu fazer tal coisa, esse aqui está fazendo outra coisa, enfim, ele vai coordenando a ação até tudo ser finalizado.
[01:31 - 01:44] Então, é uma configuração bem legal e para configurar ela, você precisa apenas ativar uma tag, uma credencial, uma configuração lá no settings.json.
[01:44 - 02:00] Então, você vai criar ali uma sessão Envy e vai colocar a seguinte, a seguinte chave, né, digamos assim, que será de Cloud Code Experimental Things Agents, se não me engano é isso, Agents Things.
[02:00 - 02:04] E dois pontos, número um, a gente vai ver isso na prática daqui a pouco.
[02:04 - 02:06] Então, só precisa saber que existem diferenças.
[02:07 - 02:13] Tem os sub-Agents normais, que são ativados dependendo da ação, você pode criar eles.
[02:14 - 02:26] E tem os Team Engents ou Engents Teams, Teams de agentes, que são, podem ser criados ali automaticamente pelo próprio Cloud Code ou você pode pedir para ele criar.
[02:27 - 02:29] Então, são essas duas diferenças.
[02:30 - 02:33] Então é isso, espero que tenham gostado, fiquem com Deus e até a próxima.

---

## 📄 Transcrição Integral Contínua

Fala pessoal, bem-vindos a mais uma aula aqui do nosso treinamento e dessa vez vamos falar sobre o assunto que a galera pira demais, que são os times de agentes que trabalham em paralelo, em conjunto, de forma assíncrona, ou seja, cada um faz uma coisa ao mesmo tempo e são orquestrados pelo Cloud Code.
Então, o próprio Cloud, ele é capaz de criar esses agentes de forma efêmera, ou seja, ele pode do nada ali materializar um agente que vai executar, vai criar o front-end e logo depois ele dá um kill no agente que não vai ser mais necessário.
Porém, ele pode decidir manter esse agente criado, esses sub-agents, caso ele entenda que ele vai precisar dele mais vezes. Então, é uma forma mais otimizada de executar.
E aí você pode falar, pô, mas qual que é a diferença de você criar sub-agents lá e você criar aqui o orquestrador, né, essa funcionalidade experimental que a Anthropic liberou para a gente.
A diferença é que o agente vai ser executado ali de forma assíncrona, né, então o Cloud vai falar, bom, preciso fazer tal coisa, eu vou criar, ou eu vou gerar o agente X, ou eu vou usar o agente X, ou ele mesmo vai fazer.
Já quando você habilita o Cloud Code Experimental Agents Teams, você consegue, o Cloud, ele vai, ele não tem agentes, ele pode simplesmente decidir criar.
Então, isso é bem legal, bem top, ele pode criar três ao mesmo tempo, cinco ao mesmo tempo, que vão executar tarefas e ele vai comandando,
falar assim, ah, esse cara conseguiu fazer tal coisa, esse aqui está fazendo outra coisa, enfim, ele vai coordenando a ação até tudo ser finalizado.
Então, é uma configuração bem legal e para configurar ela, você precisa apenas ativar uma tag, uma credencial, uma configuração lá no settings.json.
Então, você vai criar ali uma sessão Envy e vai colocar a seguinte, a seguinte chave, né, digamos assim, que será de Cloud Code Experimental Things Agents, se não me engano é isso, Agents Things.
E dois pontos, número um, a gente vai ver isso na prática daqui a pouco.
Então, só precisa saber que existem diferenças.
Tem os sub-Agents normais, que são ativados dependendo da ação, você pode criar eles.
E tem os Team Engents ou Engents Teams, Teams de agentes, que são, podem ser criados ali automaticamente pelo próprio Cloud Code ou você pode pedir para ele criar.
Então, são essas duas diferenças.
Então é isso, espero que tenham gostado, fiquem com Deus e até a próxima.
