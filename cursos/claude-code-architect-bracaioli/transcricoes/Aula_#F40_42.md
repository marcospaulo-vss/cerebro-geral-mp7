---
tipo: transcricao-aula
curso: Claude Code Architect
especialista: Bruno Bracaioli
modulo: "07. Módulo 3 - Escala"
tag: "#F40"
message_id: 42
duracao_minutos: 4.7
tamanho_mb: 59.72
atualizado: 2026-10-19
---

# #F40 02. MCP Model Context Protocol

- **Curso:** [[cursos/claude-code-architect-bracaioli/CURSO|Claude Code Architect (Bruno Bracaioli)]]
- **Módulo:** `07. Módulo 3 - Escala`
- **Duração:** `4.7 min` | **Tamanho do Arquivo Original:** `59.72 MB`
- **Cérebro de Referência:** [[cerebros_referencias/Bruno_Bracaioli/PERFIL_E_FRAMEWORKS|Dossiê Bruno Bracaioli]]
- **Voltar ao Índice:** [[cursos/claude-code-architect-bracaioli/00_INDICE_CLAUDE_CODE_ARCHITECT|Índice de Aulas]]

---

## ⏱️ Transcrição Detalhada com Carimbos de Tempo

[00:00 - 00:12] Fala galera, bem-vindos a mais um aula aqui do nosso treinamento e dessa vez vamos falar sobre o MCP, Model Context Protocol, que é a forma que Anthropic criou para que o Cloud se comunique com o mundo, olha só que bonito.
[00:12 - 00:38] E mais que isso, esse Model Context Protocol é um padrão de arquitetura que eles criaram, onde qualquer empresa pode simplesmente criar um conector para que possa o Cloud se comunicar com essa API para obter informação, skills e qualquer coisa referente que essa empresa queira fornecer para o Cloud.
[00:38 - 01:08] O MCP é uma funcionalidade bem legal que automatiza bastante coisa, então, por exemplo, um dos MCPs que a gente mais usa é o do próprio Supabase, que é um banco de dados, então você, por exemplo, que é uma empresa que tem o banco de dados, seria o Postgres ou enfim, mas é uma empresa só para resumir, é um banco de dados e você consegue, depois de configurar a MCP, o próprio Cloud consegue criar as tabelas, fazer consultas, ele faz tudo sem precisar de você realmente fazer ali manualmente,
[01:08 - 01:15] Isso, nossa, ganha um tempo gigantesco e é muito bom para a velocidade de desenvolvimento você ter configurado.
[01:15 - 01:29] Também o GitHub, você consegue também configurar o MCP, desde que você dê as permissões corretas lá no Settings, para que ele possa gerar os commits para você e também fazer verificações, abrir PRs, né?
[01:29 - 01:50] E PR é como se fosse uma mudança que alguém vai analisar, ou você mesmo depois, para que possa depois ser enviado para a versão main, a versão principal do seu código e também ele pode fazer o próprio push, ele pode enviar automaticamente para o seu repositório.
[01:50 - 02:02] O outro, já aproveitando, né? O MCP recente, que a Meta lançou dia 29 de abril, que você pode conectar simplesmente o Facebook Ads ao Cloud, de forma automática e oficial.
[02:03 - 02:15] Então, isso é realmente absurdamente top, de você conseguir, você pode através de um chat falar para o Cloud, ó, cria campanha X e tal, não sei o que, ele vai lá e cria, bem rápido e de forma otimizada.
[02:15 - 02:26] E um dos projetos que a gente vai criar no nosso curso é exatamente a agência de agentes IA que vão automatizar e criar de forma 100% automática campanhas lá do Facebook.
[02:27 - 02:34] Então, vamos utilizar o MCP e eu vou mostrar desde a configuração do MCP até como que isso roda na prática.
[02:35 - 02:40] Então, basicamente, o MCP é essa forma de comunicação com o mundo exterior que o Cloud tem.
[02:41 - 02:55] Temos dois tipos, título de curiosidade, dois tipos não, temos um MCP que é dividido em, dentro do MCP, temos dois tipos, aí sim, tem o MCP Client, que é o que fica no seu Cloud, lá na sessão,
[02:55 - 02:59] e temos o MCP Server, que é o que fica lá na empresa, o servidor da empresa.
[02:59 - 03:07] O Client, ele basicamente, a funcionalidade dele, a função dele é autenticar o seu pedido de comunicação lá com o MCP Server,
[03:07 - 03:24] e o MCP Server, a função dele é enviar, retornar as skills ou os dados de API ou qualquer outra coisa que a empresa determinou que aquela tool, aquela função do MCP retornaria.
[03:24 - 03:30] Então, o MCP Client é a sua ponte entre o Cloud Code e o server da outra empresa.
[03:31 - 03:35] E é isso, é muito bacana e adianta bastante o nosso trabalho.
[03:36 - 03:42] Mas é muito importante que você utilize apenas MCPs oficiais ou de fontes que você confia, né?
[03:42 - 03:48] De que você sabe o que que, da onde, quem que é aquela pessoa que criou o MCP, enfim, por questões de segurança.
[03:48 - 03:53] Porque, como eu falei, o Cloud, ele vai pedir uma informação e a empresa vai mandar.
[03:53 - 04:03] Então, a gente tem que saber quem que é essa pessoa que está mandando esses dados e pode até usar alguma técnica de prompt injection
[04:03 - 04:10] ou até comprometer a própria cadeia ali do próprio Cloud, dependendo do que a pessoa configurar.
[04:10 - 04:17] Pode configurar algum comando malicioso, pedir para o Cloud ali criar algum script que vai retornar dados sigilosos.
[04:17 - 04:26] Se eu tenho questões de segurança que envolvem aí o MCP, mas é uma funcionalidade que é muito importante para a gente utilizar.
[04:26 - 04:32] E foi praticamente uma outra revolução que a Antrópica criou quando ela criou esse protocolo.
[04:33 - 04:33] Então, é isso.
[04:34 - 04:37] Espero que vocês tenham gostado dessa aula.
[04:37 - 04:38] Estou à disposição.
[04:38 - 04:39] Fiquem com Deus e até a próxima.

---

## 📄 Transcrição Integral Contínua

Fala galera, bem-vindos a mais um aula aqui do nosso treinamento e dessa vez vamos falar sobre o MCP, Model Context Protocol, que é a forma que Anthropic criou para que o Cloud se comunique com o mundo, olha só que bonito.
E mais que isso, esse Model Context Protocol é um padrão de arquitetura que eles criaram, onde qualquer empresa pode simplesmente criar um conector para que possa o Cloud se comunicar com essa API para obter informação, skills e qualquer coisa referente que essa empresa queira fornecer para o Cloud.
O MCP é uma funcionalidade bem legal que automatiza bastante coisa, então, por exemplo, um dos MCPs que a gente mais usa é o do próprio Supabase, que é um banco de dados, então você, por exemplo, que é uma empresa que tem o banco de dados, seria o Postgres ou enfim, mas é uma empresa só para resumir, é um banco de dados e você consegue, depois de configurar a MCP, o próprio Cloud consegue criar as tabelas, fazer consultas, ele faz tudo sem precisar de você realmente fazer ali manualmente,
Isso, nossa, ganha um tempo gigantesco e é muito bom para a velocidade de desenvolvimento você ter configurado.
Também o GitHub, você consegue também configurar o MCP, desde que você dê as permissões corretas lá no Settings, para que ele possa gerar os commits para você e também fazer verificações, abrir PRs, né?
E PR é como se fosse uma mudança que alguém vai analisar, ou você mesmo depois, para que possa depois ser enviado para a versão main, a versão principal do seu código e também ele pode fazer o próprio push, ele pode enviar automaticamente para o seu repositório.
O outro, já aproveitando, né? O MCP recente, que a Meta lançou dia 29 de abril, que você pode conectar simplesmente o Facebook Ads ao Cloud, de forma automática e oficial.
Então, isso é realmente absurdamente top, de você conseguir, você pode através de um chat falar para o Cloud, ó, cria campanha X e tal, não sei o que, ele vai lá e cria, bem rápido e de forma otimizada.
E um dos projetos que a gente vai criar no nosso curso é exatamente a agência de agentes IA que vão automatizar e criar de forma 100% automática campanhas lá do Facebook.
Então, vamos utilizar o MCP e eu vou mostrar desde a configuração do MCP até como que isso roda na prática.
Então, basicamente, o MCP é essa forma de comunicação com o mundo exterior que o Cloud tem.
Temos dois tipos, título de curiosidade, dois tipos não, temos um MCP que é dividido em, dentro do MCP, temos dois tipos, aí sim, tem o MCP Client, que é o que fica no seu Cloud, lá na sessão,
e temos o MCP Server, que é o que fica lá na empresa, o servidor da empresa.
O Client, ele basicamente, a funcionalidade dele, a função dele é autenticar o seu pedido de comunicação lá com o MCP Server,
e o MCP Server, a função dele é enviar, retornar as skills ou os dados de API ou qualquer outra coisa que a empresa determinou que aquela tool, aquela função do MCP retornaria.
Então, o MCP Client é a sua ponte entre o Cloud Code e o server da outra empresa.
E é isso, é muito bacana e adianta bastante o nosso trabalho.
Mas é muito importante que você utilize apenas MCPs oficiais ou de fontes que você confia, né?
De que você sabe o que que, da onde, quem que é aquela pessoa que criou o MCP, enfim, por questões de segurança.
Porque, como eu falei, o Cloud, ele vai pedir uma informação e a empresa vai mandar.
Então, a gente tem que saber quem que é essa pessoa que está mandando esses dados e pode até usar alguma técnica de prompt injection
ou até comprometer a própria cadeia ali do próprio Cloud, dependendo do que a pessoa configurar.
Pode configurar algum comando malicioso, pedir para o Cloud ali criar algum script que vai retornar dados sigilosos.
Se eu tenho questões de segurança que envolvem aí o MCP, mas é uma funcionalidade que é muito importante para a gente utilizar.
E foi praticamente uma outra revolução que a Antrópica criou quando ela criou esse protocolo.
Então, é isso.
Espero que vocês tenham gostado dessa aula.
Estou à disposição.
Fiquem com Deus e até a próxima.
