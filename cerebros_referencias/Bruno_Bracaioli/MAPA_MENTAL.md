---
tipo: moc
cerebro: bruno-bracaioli
atualizado: 2026-10-20
---
# Mapa mental: Bruno Bracaioli
Voltar: [[cerebros_referencias/mapa-por-area]] · Perfil: [[cerebros_referencias/Bruno_Bracaioli/PERFIL_E_FRAMEWORKS]]

Em uma frase: o humano é o arquiteto que decide, escreve a spec e aprova; o Claude executa por etapas, dentro de uma configuração restritiva, com sessão limpa e trava em toda ação com efeito real.

```mermaid
mindmap
  root((Bruno Bracaioli))
    Arquiteto e modelo
      Humano decide e IA executa
      Spec em ondas antes do código
      Opus planeja e Sonnet executa
      Cada necessidade tem uma peça
    Configuração
      CLAUDE md enxuto
      Rules por área
      Skill nasce do que deu certo
      Regra que não pode falhar vira hook
    Escala
      Subagente quando o caminho não importa
      Revisor com contexto limpo
      MCP próprio só com lacuna
      Worktree só com isolamento
    Aplicação
      Agente prepara e humano aprova
      Mini spec antes de agente novo
      Agência de tráfego em pausa
      Rotina só de leitura
    Mensageria e operação
      Só API oficial da Meta
      Utilidade sem floreio
      CRM é a fonte única
      Prévia e confirmação humana
      Ação que gasta nasce pausada
    Operação de sessão
      Uma tarefa por sessão
      Notes antes do compact
      Sessão limpa para diagnóstico
      Medir com context
    Segurança
      Segredo fora da conversa
      Deny ask allow
      Menor privilégio
      Terceiro só após auditoria
```

## Ramos

### Arquiteto e modelo
- [[cerebros_referencias/Bruno_Bracaioli/frameworks/01-arquitetura-e-fundamentos|01 Arquitetura e fundamentos]]: papel de arquiteto, Code x API, regra de bolso das cinco peças, modelo e stack.
- [[cerebros_referencias/Bruno_Bracaioli/frameworks/06-spec-driven-development|06 Spec-Driven Development]]: Spec, Plan, Build, Verify, ondas, DAG, teste de aceite antes, sub-spec e ADR.
- [[cerebros_referencias/Bruno_Bracaioli/notas_curso/01-fundamentos|Nota 01 Fundamentos]]: F30 a F34, pense como arquiteto e modelos.
- [[cerebros_referencias/Bruno_Bracaioli/notas_curso/04-arquitetura-e-projetos|Nota 04 Arquitetura e projetos]]: F43 a F46, ADR, os 5 projetos, Desktop e hooks.
- [[cerebros_referencias/Bruno_Bracaioli/notas_curso/07-imersao-agencia-e-lives|Nota 07 Lives F01 a F05]]: live de abertura, aulão de fundamentos e projetos de curto prazo.

### Configuração
- [[cerebros_referencias/Bruno_Bracaioli/frameworks/02-configuracoes-e-settings|02 Configurações e settings]]: as quatro peças, hierarquia do CLAUDE.md, rules por área, "o que não fazer", settings e comandos.
- [[cerebros_referencias/Bruno_Bracaioli/frameworks/03-skills-superpoderes|03 Skills]]: descrição com quando usar e não usar, nomes inequívocos, fork x subagente, deu certo vira skill, teste em sessão nova.
- [[cerebros_referencias/Bruno_Bracaioli/frameworks/04-hooks-e-automacoes|04 Hooks]]: PreToolUse, PostToolUse, SessionStart e Stop, trava de negócio, Stop com loop guard.
- [[cerebros_referencias/Bruno_Bracaioli/notas_curso/02-configuracoes|Nota 02 Configurações]]: F35 a F38, aula por aula.

### Escala
- [[cerebros_referencias/Bruno_Bracaioli/frameworks/05-multi-agents-e-mcp|05 Multi-agents e MCP]]: subagentes por risco e modelo, revisor limpo, ondas em worktree, MCP próprio de ponta a ponta.
- [[cerebros_referencias/Bruno_Bracaioli/notas_curso/03-escala|Nota 03 Escala]]: F39 a F42, multi-agents, MCP, spec e docs.
- [[cerebros_referencias/Bruno_Bracaioli/notas_curso/05-projetos-reais|Nota 05 Projetos reais]]: F47 a F49, ambiente, comandos e projetos em paralelo.
- [[cerebros_referencias/Bruno_Bracaioli/notas_curso/08-imersao-aquecimento-mcp-e-ads|Nota 08 Imersão, aquecimento]]: F06 a F17, MCP do zero, Meta e Google Ads, multi-agents.

### Aplicação
- [[cerebros_referencias/Bruno_Bracaioli/aplicacao-participa|Aplicação no cérebro e no Comercial]]: top 15 propostas por prioridade, nada aplicado.
- [[cerebros_referencias/Bruno_Bracaioli/modelo-bruno-x-cerebro-mp7|Modelo do Bruno x cérebro MP7]]: as cinco peças, comparação com o sistema atual e a estrutura proposta de skills, agentes, hooks e conexões.
- [[cerebros_referencias/Bruno_Bracaioli/frameworks/07-meta-team-agents-trafego|07 Meta Team Agents]]: agência de tráfego, MCPs de Meta e Google, campanha em PAUSE e gate financeiro.
- [[cerebros_referencias/Bruno_Bracaioli/notas_curso/06-meta-team-agents|Nota 06 Meta Team Agents]]: F50, pipeline, cron e sessão.
- [[cerebros_referencias/Bruno_Bracaioli/notas_curso/09-imersao-agencia-partes-1-a-3|Nota 09 Imersão, partes 1 a 3]]: F18 a F28, o MVP da agência do zero ao deploy.
- [[cerebros_referencias/Bruno_Bracaioli/notas_curso/10-desafio-mvp15|Nota 10 Desafio MVP15]]: F29, regras do desafio, Tech Provider e DevSecOps.
- [[cerebros_referencias/Bruno_Bracaioli/notas_curso/00-mapa-das-aulas|Nota 00 Mapa das aulas]]: as 50 gravações, tema e estado de cada uma.

### Mensageria e operação
- [[cerebros_referencias/Bruno_Bracaioli/frameworks/10-mensageria-meta-e-whatsapp|10 Mensageria Meta e WhatsApp]]: limite de Marketing, Utilidade x Marketing, reclassificação, só API oficial, etiqueta sem webhook, teste de carga.
- [[cerebros_referencias/Bruno_Bracaioli/frameworks/11-operacao-autonoma-e-gate-humano|11 Operação autônoma e gate humano]]: padrão Ultron, interface que só enfileira, prévia e confirmação, nasce pausado, ID e logs.
- [[mensageria/CONTEXT|Mensageria do Marcos]]: a frente real, com a regra de template da casa.

### Operação de sessão
- [[cerebros_referencias/Bruno_Bracaioli/frameworks/08-sessao-contexto-e-custo|08 Sessão, contexto e custo]]: notes.md antes do /compact, /rewind, /btw, /fork, sessão limpa, claude -p e Batch API.
- [[cerebros_referencias/Bruno_Bracaioli/notas_curso/05-projetos-reais|Nota 05 Projetos reais]]: F48, comandos e orçamento fixo de contexto.

### Segurança
- [[cerebros_referencias/Bruno_Bracaioli/frameworks/09-seguranca-e-limites|09 Segurança e limites]]: deny, ask e allow, menor privilégio, segurança de produção e conselhos a não adotar.
- [[cerebros_referencias/Bruno_Bracaioli/notas_curso/07-imersao-agencia-e-lives|Nota 07 Lives F01 a F05]]: agente autônomo isolado, token com escopo, API não oficial.

## Decisões
- **Se** for escolher modelo para um agente comercial-* ou uma sessão **então** comece com Sonnet, planeje com Opus e use Haiku só em consulta em volume sem raciocínio delicado · fonte: [[cerebros_referencias/Bruno_Bracaioli/frameworks/01-arquitetura-e-fundamentos#Escolha de modelo|Escolha de modelo]]
- **Se** uma regra nova precisa morar em algum lugar **então** orientação permanente vai no CLAUDE.md, método repetido vira skill, acesso a sistema é MCP e o que tem de acontecer sempre vira hook · fonte: [[cerebros_referencias/Bruno_Bracaioli/frameworks/03-skills-superpoderes#Passo a passo para criar uma skill|Criar uma skill]]
- **Se** o hook precisa bloquear antes da ação **então** use PreToolUse; para conferir depois de uma ferramenta, PostToolUse com matcher estreito; para lembrar uma vez no fim, Stop · fonte: [[cerebros_referencias/Bruno_Bracaioli/frameworks/04-hooks-e-automacoes#Passo a passo para criar um hook|Criar um hook]]
- **Se** a dúvida é entre skill e conector MCP **então** pergunte se é como fazer, que é skill, ou como acessar um sistema, que é MCP, e antes do MCP veja se existe CLI oficial · fonte: [[cerebros_referencias/Bruno_Bracaioli/frameworks/03-skills-superpoderes#O que é|Skill x conector]]
- **Se** a tarefa do Comercial tem entrada fixa, como atividades do dia ou resumo de funil **então** é workflow; só o passo que pede julgamento, como objeção, vira agente · fonte: [[cerebros_referencias/Bruno_Bracaioli/frameworks/05-multi-agents-e-mcp#Quando usar|Workflow x agente]]
- **Se** terminou um lead ou uma tarefa e vai começar outra **então** /clear ou sessão nova; /compact só quando a mesma tarefa ficou longa · fonte: [[cerebros_referencias/Bruno_Bracaioli/frameworks/08-sessao-contexto-e-custo#Quando usar|Higiene de sessão]]
- **Se** vai configurar permissões de um projeto ou agente **então** comece restritivo, com deny para segredo, ask para escrita externa e allow uma a uma, abrindo depois pela regra mais estreita · fonte: [[cerebros_referencias/Bruno_Bracaioli/frameworks/02-configuracoes-e-settings#Passo a passo para configurar um projeto|Configurar um projeto]]
- **Se** confia só no deny de leitura do .env **então** feche a brecha do Bash lendo segredo com hook, como o guard.js · fonte: [[cerebros_referencias/Bruno_Bracaioli/frameworks/04-hooks-e-automacoes#Erros comuns|Erros com hooks]]
- **Se** a ação tem efeito real, como enviar WhatsApp, mover etapa no CRM ou gastar **então** o agente prepara, o Marcos aprova e só então a sessão principal executa · fonte: [[cerebros_referencias/Bruno_Bracaioli/frameworks/07-meta-team-agents-trafego#Quando usar|Gate de efeito real]]
- **Se** não sabe que arquitetura usar **então** pergunte ao Claude que padrões servem ao momento do negócio e decida você · fonte: [[cerebros_referencias/Bruno_Bracaioli/frameworks/01-arquitetura-e-fundamentos#Passo a passo: pensar como arquiteto|Pensar como arquiteto]]
- **Se** vai criar ou alterar um agente comercial-* ou uma skill **então** escreva antes um mini-spec e registre a decisão · fonte: [[cerebros_referencias/Bruno_Bracaioli/frameworks/06-spec-driven-development#Quando usar|Quando usar spec]]
- **Se** vai instalar skill, hook, MCP ou template de terceiro **então** leia tudo antes e procure rede, leitura de segredo e execução, sem rodar nada · fonte: [[cerebros_referencias/Bruno_Bracaioli/frameworks/09-seguranca-e-limites#Quando usar|Quando revisar segurança]]
- **Se** a sessão passa de uns 200 mil tokens ou vai rodar /compact **então** antes grave no notes.md o que foi feito, as decisões e o próximo passo, confira a spec e retome lendo o notes.md · fonte: [[cerebros_referencias/Bruno_Bracaioli/frameworks/08-sessao-contexto-e-custo#Passo a passo: higiene de sessão|Notes antes do compact]]
- **Se** uma regra de negócio não pode falhar nem ser furada por prompt injection, como teto de valor ou envio em lote **então** ela vira hook PreToolUse, não linha no CLAUDE.md ou na skill · fonte: [[cerebros_referencias/Bruno_Bracaioli/frameworks/04-hooks-e-automacoes#O que é|Hook como trava de negócio]]
- **Se** pensa em criar um MCP próprio **então** só quando o oficial não traz o dado ou a ação, começando pelas tools de leitura, com descrição de manual, Inspector e teste de descoberta · fonte: [[cerebros_referencias/Bruno_Bracaioli/frameworks/05-multi-agents-e-mcp#O que é: MCP|MCP próprio]]
- **Se** a ação gasta dinheiro ou fala com lead **então** ela nasce pausada ou em rascunho, com prévia que mostra valor e destinatário, e só executa depois da confirmação escrita do Marcos · fonte: [[cerebros_referencias/Bruno_Bracaioli/frameworks/11-operacao-autonoma-e-gate-humano#Passo a passo: desenhar uma ação com gate humano|Gate humano]]
- **Se** vai disparar template de Marketing **então** no máximo 2 por pessoa por dia segundo o Bruno, menos se a régua permitir, e falha por frequência se reenvia no dia seguinte · fonte: [[cerebros_referencias/Bruno_Bracaioli/frameworks/10-mensageria-meta-e-whatsapp#Passo a passo: checagem antes de um disparo|Checagem antes do disparo]]
- **Se** criou ou alterou uma skill **então** teste numa sessão nova, nunca na que a escreveu, com frases que o Marcos realmente diz · fonte: [[cerebros_referencias/Bruno_Bracaioli/frameworks/03-skills-superpoderes#Passo a passo para criar uma skill|Criar uma skill]]
- **Se** um texto vai para fora, como copy de disparo ou template **então** quem escreveu não aprova; um revisor com contexto limpo olha antes do Marcos · fonte: [[cerebros_referencias/Bruno_Bracaioli/frameworks/05-multi-agents-e-mcp#O que é: agentes|Revisor com contexto limpo]]

## Modos
- Plan mode com ultrathink: conversar antes, depois gerar a spec em ondas em sessão própria · [[cerebros_referencias/Bruno_Bracaioli/frameworks/06-spec-driven-development#Quando usar|06 Spec]]
- opusplan: Opus no plano e Sonnet na execução, padrão para quem cria e ajusta agentes · [[cerebros_referencias/Bruno_Bracaioli/frameworks/08-sessao-contexto-e-custo#Quando usar|08 Sessão]]
- Subagente: tarefa com entrada clara e resultado resumido, como os comercial-* só de leitura · [[cerebros_referencias/Bruno_Bracaioli/frameworks/05-multi-agents-e-mcp#Quando usar|05 Multi-agents]]
- Agent Teams e worktrees em paralelo: experimental e frágil, falhou na Imersão; não ligar no cérebro por enquanto · [[cerebros_referencias/Bruno_Bracaioli/frameworks/05-multi-agents-e-mcp#Erros comuns|05 Erros comuns]]
- Runner headless com claude -p e skill: só leitura e relatório, nunca envio · [[cerebros_referencias/Bruno_Bracaioli/frameworks/11-operacao-autonoma-e-gate-humano#Quando usar|11 Operação autônoma]]

## Ligações com outros cérebros
- Leandro Ladeira: ele ensina a vender 1 a 1, Bruno ensina a montar a máquina; roteiro SPIN e qualificação de SDR viram skill ou agente que só prepara · [[cerebros_referencias/Leandro_Ladeira/frameworks/06-vendas-1a1-spin-e-sdr|Ladeira 06 SPIN e SDR]] x [[cerebros_referencias/Bruno_Bracaioli/frameworks/03-skills-superpoderes|Bruno 03 Skills]]
- Érico Rocha: as réguas de carrinho e WhatsApp viram workflow com gate humano e teto por lead, dentro das regras de template da Meta · [[cerebros_referencias/Erico_Rocha/frameworks/08-carrinho-whatsapp-e-reguas|Érico 08 Carrinho e réguas]] x [[cerebros_referencias/Bruno_Bracaioli/frameworks/10-mensageria-meta-e-whatsapp|Bruno 10 Mensageria]]
- Especialistas Obsidian: IA no vault pede as mesmas travas de segredo e de terceiro · [[cerebros_referencias/Especialistas_Obsidian/frameworks/06-backup-plugins-e-ia|Obsidian 06 Backup, plugins e IA]] x [[cerebros_referencias/Bruno_Bracaioli/frameworks/09-seguranca-e-limites|Bruno 09 Segurança]]
- InfluLab: prompts mestre e agentes de produção ganham spec, exemplos nomeados e skill versionada · [[cerebros_referencias/InfluLab_Influencers_IA/frameworks/03-prompts-mestre-e-agentes-gpt|InfluLab 03 Prompts e agentes]] x [[cerebros_referencias/Bruno_Bracaioli/frameworks/06-spec-driven-development|Bruno 06 Spec]]

## Perguntas em aberto
- As 50 gravações estão lidas (2026-10-20). O que falta é conferir: comandos, chaves e eventos que vêm da fala dele (`rules`, `context: fork`, `disable-model-invocation`, `autoDreamEnabled`, `/goal`, `/remote-control`, campo do Stop ativo) batem com a documentação atual do Claude Code?
- O `claude -p` sai mesmo do plano e é cobrado como API, como ele afirma em F12 e F20?
- O limite de 2 Marketing por pessoa por dia e o "MCP da Meta não cobre WhatsApp" são fala dele; a Meta não publica número fixo. O que a Infobip mostra na prática nas réguas do Marcos?
- Vale um hook PreToolUse com teto de envio no `comercial_enviar_whatsapp`, ou a instrução do MCP já basta?
- `.claude/rules/` por área compensa no cérebro, ou o `CLAUDE.md` da raiz continua pequeno o bastante?
- Que modelo cada agente comercial-* deve declarar, já que hoje todos herdam o da sessão?
- Quanto as descrições de skills (projeto e usuário, com nomes repetidos) e os conectores pesam no /context, e o que dá para desligar por projeto?
- As travas do settings valem também nos terminais dos agentes, que abrem em outro perfil?
