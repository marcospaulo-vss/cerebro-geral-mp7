---
tipo: moc
cerebro: bruno-bracaioli
atualizado: 2026-10-19
---
# Mapa mental: Bruno Bracaioli
Voltar: [[cerebros_referencias/mapa-por-area]] · Perfil: [[cerebros_referencias/Bruno_Bracaioli/PERFIL_E_FRAMEWORKS]]

Em uma frase: o humano é o arquiteto que decide, escreve a spec e aprova; o Claude executa por etapas, dentro de uma configuração restritiva, com sessão limpa e trava em toda ação com efeito real.

```mermaid
mindmap
  root((Bruno Bracaioli))
    Arquiteto e modelo
      Humano decide e IA executa
      Spec antes do código
      Opus planeja e Sonnet executa
      Stack para o momento do negócio
    Configuração
      Quatro peças alinhadas
      CLAUDE md enxuto
      Skill guarda o método
      Hook garante o que é sempre
    Escala
      Subagentes com tools restritas
      Workflow mais agente
      MCP oficial ou CLI
      Paralelo só quando independente
    Aplicação
      Agente prepara e humano aprova
      Mini spec antes de agente novo
      Rotina e dossiê só de leitura
      Agência de tráfego em pausa
    Operação de sessão
      Uma tarefa por sessão
      Clear entre tarefas
      Compact só na mesma tarefa
      Medir com context
    Segurança
      Segredo fora da conversa
      Deny ask allow
      Menor privilégio
      Terceiro só após auditoria
```

## Ramos

### Arquiteto e modelo
- [[cerebros_referencias/Bruno_Bracaioli/frameworks/01-arquitetura-e-fundamentos|01 Arquitetura e fundamentos]]: papel de arquiteto, ecossistema, escolha de modelo e de stack.
- [[cerebros_referencias/Bruno_Bracaioli/frameworks/06-spec-driven-development|06 Spec-Driven Development]]: Spec, Plan, Build, Verify, sub-spec e ADR.
- [[cerebros_referencias/Bruno_Bracaioli/notas_curso/01-fundamentos|Nota 01 Fundamentos]]: F30 a F34, pense como arquiteto e modelos.
- [[cerebros_referencias/Bruno_Bracaioli/notas_curso/04-arquitetura-e-projetos|Nota 04 Arquitetura e projetos]]: F43 a F46, ADR, os 5 projetos, Desktop e hooks.

### Configuração
- [[cerebros_referencias/Bruno_Bracaioli/frameworks/02-configuracoes-e-settings|02 Configurações e settings]]: as quatro peças, hierarquia do CLAUDE.md, settings e comandos.
- [[cerebros_referencias/Bruno_Bracaioli/frameworks/03-skills-superpoderes|03 Skills]]: skill x conector, descrição que aciona, saída versionada.
- [[cerebros_referencias/Bruno_Bracaioli/frameworks/04-hooks-e-automacoes|04 Hooks]]: PreToolUse, PostToolUse, Stop e hook x CLAUDE.md.
- [[cerebros_referencias/Bruno_Bracaioli/notas_curso/02-configuracoes|Nota 02 Configurações]]: F35 a F38, aula por aula.

### Escala
- [[cerebros_referencias/Bruno_Bracaioli/frameworks/05-multi-agents-e-mcp|05 Multi-agents e MCP]]: subagentes, Agent Teams, workflow x agente, MCP client e server.
- [[cerebros_referencias/Bruno_Bracaioli/notas_curso/03-escala|Nota 03 Escala]]: F39 a F42, multi-agents, MCP, spec e docs.
- [[cerebros_referencias/Bruno_Bracaioli/notas_curso/05-projetos-reais|Nota 05 Projetos reais]]: F47 a F49, ambiente, comandos e projetos em paralelo.

### Aplicação
- [[cerebros_referencias/Bruno_Bracaioli/aplicacao-participa|Aplicação no cérebro e no Comercial]]: top 15 propostas por prioridade, nada aplicado.
- [[cerebros_referencias/Bruno_Bracaioli/frameworks/07-meta-team-agents-trafego|07 Meta Team Agents]]: agência de tráfego, campanha em PAUSE e gate financeiro.
- [[cerebros_referencias/Bruno_Bracaioli/notas_curso/06-meta-team-agents|Nota 06 Meta Team Agents]]: F50, pipeline, cron e sessão.
- [[cerebros_referencias/Bruno_Bracaioli/notas_curso/00-mapa-das-aulas|Nota 00 Mapa das aulas]]: as 50 gravações, tema e estado de cada uma.

### Operação de sessão
- [[cerebros_referencias/Bruno_Bracaioli/frameworks/08-sessao-contexto-e-custo|08 Sessão, contexto e custo]]: /clear, /compact, /context, /rewind, handoff e opusplan.
- [[cerebros_referencias/Bruno_Bracaioli/notas_curso/05-projetos-reais|Nota 05 Projetos reais]]: F48, comandos e orçamento fixo de contexto.

### Segurança
- [[cerebros_referencias/Bruno_Bracaioli/frameworks/09-seguranca-e-limites|09 Segurança e limites]]: deny, ask e allow, menor privilégio e conselhos a não adotar.
- [[cerebros_referencias/Bruno_Bracaioli/notas_curso/07-imersao-agencia-e-lives|Nota 07 Imersão e lives]]: F01 e F02 lidas, agente autônomo isolado; F03 a F29 pendentes.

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

## Modos
- Plan mode com ultrathink: conversar antes, depois gerar a spec step by step em sessão própria · [[cerebros_referencias/Bruno_Bracaioli/frameworks/06-spec-driven-development#Quando usar|06 Spec]]
- opusplan: Opus no plano e Sonnet na execução, padrão para quem cria e ajusta agentes · [[cerebros_referencias/Bruno_Bracaioli/frameworks/08-sessao-contexto-e-custo#Quando usar|08 Sessão]]
- Subagente: tarefa com entrada clara e resultado resumido, como os comercial-* só de leitura · [[cerebros_referencias/Bruno_Bracaioli/frameworks/05-multi-agents-e-mcp#Quando usar|05 Multi-agents]]
- Agent Teams: experimental, agentes efêmeros em paralelo; não ligar no cérebro por enquanto · [[cerebros_referencias/Bruno_Bracaioli/frameworks/05-multi-agents-e-mcp#Erros comuns|05 Erros comuns]]

## Ligações com outros cérebros
- Leandro Ladeira: ele ensina a vender 1 a 1, Bruno ensina a montar a máquina; roteiro SPIN e qualificação de SDR viram skill ou agente que só prepara · [[cerebros_referencias/Leandro_Ladeira/frameworks/06-vendas-1a1-spin-e-sdr|Ladeira 06 SPIN e SDR]] x [[cerebros_referencias/Bruno_Bracaioli/frameworks/03-skills-superpoderes|Bruno 03 Skills]]
- Érico Rocha: as réguas de carrinho e WhatsApp viram workflow com gate humano e teto por lead · [[cerebros_referencias/Erico_Rocha/frameworks/08-carrinho-whatsapp-e-reguas|Érico 08 Carrinho e réguas]] x [[cerebros_referencias/Bruno_Bracaioli/frameworks/05-multi-agents-e-mcp|Bruno 05 Multi-agents]]
- Especialistas Obsidian: IA no vault pede as mesmas travas de segredo e de terceiro · [[cerebros_referencias/Especialistas_Obsidian/frameworks/06-backup-plugins-e-ia|Obsidian 06 Backup, plugins e IA]] x [[cerebros_referencias/Bruno_Bracaioli/frameworks/09-seguranca-e-limites|Bruno 09 Segurança]]
- InfluLab: prompts mestre e agentes de produção ganham spec, exemplos nomeados e skill versionada · [[cerebros_referencias/InfluLab_Influencers_IA/frameworks/03-prompts-mestre-e-agentes-gpt|InfluLab 03 Prompts e agentes]] x [[cerebros_referencias/Bruno_Bracaioli/frameworks/06-spec-driven-development|Bruno 06 Spec]]

## Perguntas em aberto
- Só 23 de 50 gravações foram lidas (F01, F02, F30 a F50); F03 a F29 seguem em transcrição e podem mudar os ramos Escala e Aplicação, principalmente MCP do zero e Google Ads.
- Comandos, chaves e eventos vêm da fala do autor: quais conferem na documentação atual do Claude Code?
- Que modelo cada agente comercial-* deve declarar, já que hoje todos herdam o da sessão?
- O hook Stop de lembrete de aprendizado vale o custo de contexto ou vira ruído?
- Quanto os conectores da conta pesam no /context e quais dá para desligar por projeto?
- As travas do settings valem também nos terminais dos agentes, que abrem em outro perfil?
