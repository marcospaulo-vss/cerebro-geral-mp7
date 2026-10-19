---
tipo: transcricao-aula
curso: Claude Code Architect
especialista: Bruno Bracaioli
modulo: "06. Módulo 2 - Configurações"
tag: "#F37"
message_id: 39
duracao_minutos: 2.9
tamanho_mb: 32.33
atualizado: 2026-10-19
---

# #F37 03. Settings O Painel de Controle do Claude Code

- **Curso:** [[cursos/claude-code-architect-bracaioli/CURSO|Claude Code Architect (Bruno Bracaioli)]]
- **Módulo:** `06. Módulo 2 - Configurações`
- **Duração:** `2.9 min` | **Tamanho do Arquivo Original:** `32.33 MB`
- **Cérebro de Referência:** [[cerebros_referencias/Bruno_Bracaioli/PERFIL_E_FRAMEWORKS|Dossiê Bruno Bracaioli]]
- **Voltar ao Índice:** [[cursos/claude-code-architect-bracaioli/00_INDICE_CLAUDE_CODE_ARCHITECT|Índice de Aulas]]

---

## ⏱️ Transcrição Detalhada com Carimbos de Tempo

[00:00 - 00:27] Fala pessoal, bem-vindos a mais uma aula aqui do nosso treinamento e dessa vez vamos falar sobre os settings, o arquivo settings.json e o settings.local.json, que são dois arquivos que dão as instruções para o Cláudio sobre como que ele pode, o que ele pode ou não fazer, tá? Então você coloca aqui, bloqueia determinadas ações, como por exemplo, editar o env, ele não pode editar,
[00:27 - 00:55] ele não pode apagar nenhum projeto e ele não pode puxar, né, enviar os arquivos para o seu repositório no GitHub, então aqui é um exemplo. E temos aqui, ele pode ler qualquer coisa, ele pode editar arquivos dentro do CRC e ele pode editar, usar comandos npm run, que são comandos que podem, por exemplo, de ativar o servidor de desenvolvimento e diversos outros,
[00:55 - 01:08] status para ele saber consultar ali o repositório também pode ser utilizado. Você pode usar ele para especificar qual modelo você quer utilizar, então o Cloud Sonnet 4.5, já está até desatualizado, temos o 4.6 já.
[01:08 - 01:22] E nesse caso, você, aqui nós podemos utilizar o comando opus plan, que vai fazer com que ele utilize o opus, que é o mais inteligente para fazer o planejamento, o barra plan, e utilize o Sonnet,
[01:22 - 01:30] que é esse aqui, para executar código, para criar código. Então ele é mais rápido, mais barato e como ele vai seguir o plano do opus plan, ele vai ser inteligente e eficiente.
[01:30 - 01:42] E temos também a dimensão aqui do Envy, onde nós podemos adicionar certas configurações, como por exemplo, Disable Telemetry, que eu não recomendo você fazer isso,
[01:42 - 01:49] porque quando você desabilita isso, você perde o tamanho da janela do modelo opus.
[01:49 - 01:53] Se você ativa, você ganha um milhão de contextos, tá? Então, é uma troca.
[01:53 - 02:02] E o que ele envia para o PNAE, esse Telemetry, é só apenas dar metadados de performance, de, como é que fala?
[02:03 - 02:07] Delay, né? Quanto tempo ali que ele demora para responder, essas coisas.
[02:07 - 02:12] Não é nada referente ao seu projeto, tá? Tudo seguro e protegido pela política de privacidade.
[02:12 - 02:18] Então, no SetsMD, você vai colocar permissões, acesso a ferramentas, por exemplo, hooks.
[02:19 - 02:26] Eu posso colocar aqui hooks e onde que esses hooks estão, atalhos e limite de custo por contexto, tá?
[02:26 - 02:34] Mas a ideia é, e vocês vão ver lá no... se vocês adquiriram, e também quando chegar a parte lá do Facebook,
[02:34 - 02:41] eu mostro como configurar o Cloud Bootstrap Pro, você deve ter visto que ele é bem...
[02:41 - 02:46] Ele começa bem restritivo, e aí, durante a aula, eu vou lá e vou desabilitando algumas coisas que eu quero que o Cloud tenha acesso.
[02:46 - 02:49] Então, é isso. Espero que tenha gostado deste conteúdo.
[02:50 - 02:52] Qualquer dúvida, estou à disposição. Fique com Deus e até a próxima.

---

## 📄 Transcrição Integral Contínua

Fala pessoal, bem-vindos a mais uma aula aqui do nosso treinamento e dessa vez vamos falar sobre os settings, o arquivo settings.json e o settings.local.json, que são dois arquivos que dão as instruções para o Cláudio sobre como que ele pode, o que ele pode ou não fazer, tá? Então você coloca aqui, bloqueia determinadas ações, como por exemplo, editar o env, ele não pode editar,
ele não pode apagar nenhum projeto e ele não pode puxar, né, enviar os arquivos para o seu repositório no GitHub, então aqui é um exemplo. E temos aqui, ele pode ler qualquer coisa, ele pode editar arquivos dentro do CRC e ele pode editar, usar comandos npm run, que são comandos que podem, por exemplo, de ativar o servidor de desenvolvimento e diversos outros,
status para ele saber consultar ali o repositório também pode ser utilizado. Você pode usar ele para especificar qual modelo você quer utilizar, então o Cloud Sonnet 4.5, já está até desatualizado, temos o 4.6 já.
E nesse caso, você, aqui nós podemos utilizar o comando opus plan, que vai fazer com que ele utilize o opus, que é o mais inteligente para fazer o planejamento, o barra plan, e utilize o Sonnet,
que é esse aqui, para executar código, para criar código. Então ele é mais rápido, mais barato e como ele vai seguir o plano do opus plan, ele vai ser inteligente e eficiente.
E temos também a dimensão aqui do Envy, onde nós podemos adicionar certas configurações, como por exemplo, Disable Telemetry, que eu não recomendo você fazer isso,
porque quando você desabilita isso, você perde o tamanho da janela do modelo opus.
Se você ativa, você ganha um milhão de contextos, tá? Então, é uma troca.
E o que ele envia para o PNAE, esse Telemetry, é só apenas dar metadados de performance, de, como é que fala?
Delay, né? Quanto tempo ali que ele demora para responder, essas coisas.
Não é nada referente ao seu projeto, tá? Tudo seguro e protegido pela política de privacidade.
Então, no SetsMD, você vai colocar permissões, acesso a ferramentas, por exemplo, hooks.
Eu posso colocar aqui hooks e onde que esses hooks estão, atalhos e limite de custo por contexto, tá?
Mas a ideia é, e vocês vão ver lá no... se vocês adquiriram, e também quando chegar a parte lá do Facebook,
eu mostro como configurar o Cloud Bootstrap Pro, você deve ter visto que ele é bem...
Ele começa bem restritivo, e aí, durante a aula, eu vou lá e vou desabilitando algumas coisas que eu quero que o Cloud tenha acesso.
Então, é isso. Espero que tenha gostado deste conteúdo.
Qualquer dúvida, estou à disposição. Fique com Deus e até a próxima.
