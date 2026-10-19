---
tipo: transcricao-aula
curso: Claude Code Architect
especialista: Bruno Bracaioli
modulo: "05. Módulo 1 - Fundamentos"
tag: "#F31"
message_id: 33
duracao_minutos: 3.6
tamanho_mb: 42.6
atualizado: 2026-10-19
---

# #F31 02. O Que Você Vai Aprender

- **Curso:** [[cursos/claude-code-architect-bracaioli/CURSO|Claude Code Architect (Bruno Bracaioli)]]
- **Módulo:** `05. Módulo 1 - Fundamentos`
- **Duração:** `3.6 min` | **Tamanho do Arquivo Original:** `42.6 MB`
- **Cérebro de Referência:** [[cerebros_referencias/Bruno_Bracaioli/PERFIL_E_FRAMEWORKS|Dossiê Bruno Bracaioli]]
- **Voltar ao Índice:** [[cursos/claude-code-architect-bracaioli/00_INDICE_CLAUDE_CODE_ARCHITECT|Índice de Aulas]]

---

## ⏱️ Transcrição Detalhada com Carimbos de Tempo

[00:00 - 00:20] Fala pessoal, bem-vindos a mais uma aula aqui do nosso treinamento, meu nome é Bruno Bracaioli e sou arquiteto de software e vou acompanhar você, como você já sabe, durante essas aulas onde vamos falar sobre as tecnologias da Anthropic, Cloud Code, Cloud Chat, Cloud Design e também sobre, principalmente, obviamente, focado no Cloud Code.
[00:20 - 00:47] Então, esse projeto, esse curso, na verdade, esse treinamento, ele é dividido em três grandes módulos, na verdade, tem um quarto módulo, que é o bônus, onde eu ensino a desenvolver os agentes, os times de agentes de inteligência artificial que atuam lá no Facebook Ads, mas aqui, nessa apresentação, principalmente o conteúdo teórico, é focada em três grandes módulos que são o seguinte, parte 1, fundamentos,
[00:47 - 00:59] para você aí que, pô, não sabe nada, a gente vai começar do zero, vamos nivelar todo mundo no mesmo ponto, na mesma linha de conhecimento, e vamos falar sobre qual é o mindset que você tem que ter, tá?
[00:59 - 01:06] Eu não gosto dessa palavra, porque eu acho que é muito papo de coach, mas é a forma de pensar, qual é a cabeça que você tem que ter quando você for desenvolver seus projetos.
[01:07 - 01:20] Vamos falar também sobre o ecossistema da Antropic, como eu já falei, tem o Cloud Chat, Cloud Cowork, Cloud Code, Cloud for Excel, Cloud Chrome, tem uma série de outros projetos deles.
[01:21 - 01:31] Vamos desenvolver o que é o Cloud Code, vamos falar sobre isso, falar sobre os modelos, Opus, Sonnet, Haiku, quando você usa cada um, qual que é melhor para cada coisa, sempre usar o Opus?
[01:31 - 01:39] Não, ele é muito caro, ele é mais devagar, então, às vezes a gente quer mais velocidade, a gente quer mais de execução, quando a gente quer mais planejamento, aí sim usa o Opus.
[01:39 - 01:52] Quando quer para coisa bem rápida, como o mensagem do WhatsApp, usa o Haiku, você tem diversas, cada um deles serve para alguma coisa, existe, não é porque um é mais desenvolvido que o outro, como se fosse uma escada, né?
[01:53 - 01:57] Na verdade, cada um deles serve para determinadas coisas específicas.
[01:57 - 02:08] Vamos falar na parte 2, mais especificamente sobre o que é o Cloud MD, como que é o arquivo de settings, qual a diferença do settings.local.json, qual que é o sol do settings.json.
[02:08 - 02:13] Vamos falar o que é skill, o que é um hook, o que ele difere da skill.
[02:13 - 02:25] Vamos falar de commands também, que a gente coloca lá dentro do arquivo do Cloud Code, e diversas outras questões aí focadas na configuração do seu ambiente de desenvolvimento.
[02:25 - 02:34] Depois, no terceiro módulo, que seria a parte mais avançada, vamos falar sobre como desenvolver agentes em paralelo lá no seu desenvolvimento.
[02:34 - 02:45] Então, pô, você consegue ali criar sub-agentes que vão desenvolver cada uma coisa ao mesmo tempo, e você consegue ter um tempo de, uma velocidade de desenvolvimento muito maior.
[02:45 - 02:48] Vamos falar sobre MCP, Model Contest Protocol.
[02:49 - 02:55] Vamos, inclusive, na parte 4, nós vamos usar o MCP oficial da meta para o nosso projeto de agentes.
[02:55 - 03:06] Vamos falar sobre o famoso Spec Driving Development, que é aí que está um dos grandes segredos de você conseguir desenvolver projetos agênticos, né?
[03:06 - 03:11] Utilizando agentes de IA para desenvolver, é você ter um bom Spec Driving Development.
[03:12 - 03:13] A gente vai falar disso em detalhe depois.
[03:14 - 03:25] E Docs, que é aquela filosofia de sempre documento primeiro, depois você faz o código, e sempre tem um fluxo de manutenção dessa documentação.
[03:26 - 03:29] Não basta você criar o documento e depois esquecer ele lá e ele ficar desatualizado.
[03:30 - 03:35] Então é isso, espero que vocês tenham gostado dessa aula, né, de mostrar um pouquinho como que vai ser o treinamento.
[03:35 - 03:37] Fiquem com Deus e até a próxima.

---

## 📄 Transcrição Integral Contínua

Fala pessoal, bem-vindos a mais uma aula aqui do nosso treinamento, meu nome é Bruno Bracaioli e sou arquiteto de software e vou acompanhar você, como você já sabe, durante essas aulas onde vamos falar sobre as tecnologias da Anthropic, Cloud Code, Cloud Chat, Cloud Design e também sobre, principalmente, obviamente, focado no Cloud Code.
Então, esse projeto, esse curso, na verdade, esse treinamento, ele é dividido em três grandes módulos, na verdade, tem um quarto módulo, que é o bônus, onde eu ensino a desenvolver os agentes, os times de agentes de inteligência artificial que atuam lá no Facebook Ads, mas aqui, nessa apresentação, principalmente o conteúdo teórico, é focada em três grandes módulos que são o seguinte, parte 1, fundamentos,
para você aí que, pô, não sabe nada, a gente vai começar do zero, vamos nivelar todo mundo no mesmo ponto, na mesma linha de conhecimento, e vamos falar sobre qual é o mindset que você tem que ter, tá?
Eu não gosto dessa palavra, porque eu acho que é muito papo de coach, mas é a forma de pensar, qual é a cabeça que você tem que ter quando você for desenvolver seus projetos.
Vamos falar também sobre o ecossistema da Antropic, como eu já falei, tem o Cloud Chat, Cloud Cowork, Cloud Code, Cloud for Excel, Cloud Chrome, tem uma série de outros projetos deles.
Vamos desenvolver o que é o Cloud Code, vamos falar sobre isso, falar sobre os modelos, Opus, Sonnet, Haiku, quando você usa cada um, qual que é melhor para cada coisa, sempre usar o Opus?
Não, ele é muito caro, ele é mais devagar, então, às vezes a gente quer mais velocidade, a gente quer mais de execução, quando a gente quer mais planejamento, aí sim usa o Opus.
Quando quer para coisa bem rápida, como o mensagem do WhatsApp, usa o Haiku, você tem diversas, cada um deles serve para alguma coisa, existe, não é porque um é mais desenvolvido que o outro, como se fosse uma escada, né?
Na verdade, cada um deles serve para determinadas coisas específicas.
Vamos falar na parte 2, mais especificamente sobre o que é o Cloud MD, como que é o arquivo de settings, qual a diferença do settings.local.json, qual que é o sol do settings.json.
Vamos falar o que é skill, o que é um hook, o que ele difere da skill.
Vamos falar de commands também, que a gente coloca lá dentro do arquivo do Cloud Code, e diversas outras questões aí focadas na configuração do seu ambiente de desenvolvimento.
Depois, no terceiro módulo, que seria a parte mais avançada, vamos falar sobre como desenvolver agentes em paralelo lá no seu desenvolvimento.
Então, pô, você consegue ali criar sub-agentes que vão desenvolver cada uma coisa ao mesmo tempo, e você consegue ter um tempo de, uma velocidade de desenvolvimento muito maior.
Vamos falar sobre MCP, Model Contest Protocol.
Vamos, inclusive, na parte 4, nós vamos usar o MCP oficial da meta para o nosso projeto de agentes.
Vamos falar sobre o famoso Spec Driving Development, que é aí que está um dos grandes segredos de você conseguir desenvolver projetos agênticos, né?
Utilizando agentes de IA para desenvolver, é você ter um bom Spec Driving Development.
A gente vai falar disso em detalhe depois.
E Docs, que é aquela filosofia de sempre documento primeiro, depois você faz o código, e sempre tem um fluxo de manutenção dessa documentação.
Não basta você criar o documento e depois esquecer ele lá e ele ficar desatualizado.
Então é isso, espero que vocês tenham gostado dessa aula, né, de mostrar um pouquinho como que vai ser o treinamento.
Fiquem com Deus e até a próxima.
