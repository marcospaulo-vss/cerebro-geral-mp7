---
tipo: perfil
especialista: Bruno Bracaioli
dominio: arquitetura-agentes-ia
curso_origem: Claude Code Architect
atualizado: 2026-10-19
tags:
  - celebre
  - cerebro-referencia
  - claude-code
  - arquitetura-ia
  - mcp
  - multi-agents
---

# Bruno Bracaioli (Cérebro de Referência — Arquitetura Claude Code)

> **Especialidade:** Arquitetura de Software com IA, Claude Code avançado, Governança de Agentes (`CLAUDE.md`, Settings, Hooks), Model Context Protocol (MCP), Spec-Driven Development e Orquestração Multi-Agentes.
> **Base de Conhecimento:** Curso *Claude Code Architect* (50 gravações, 41.54 GB, 47h 41min + 24 apostilas e repositórios de MCP).

---

## 🧭 Visão e Tese Central

1. **Desenvolvimento Guiado por Especificação (Spec-Driven Development):**
   - Não se codifica sem especificação clara. A maior causa de alucinação de modelos de linguagem é a falta de fronteiras contratuais prévias. O ciclo obrigatório é: `Specify` -> `Plan` -> `Tasks` -> `Implement`.

2. **Governança Determinística em Camadas:**
   - LLMs são probabilísticos; a engenharia ao redor deles deve ser determinística.
   - O `CLAUDE.md` define a constituição perene do repositório.
   - Os `settings.json` definem os limites de segurança e hierarquia de permissões (`deny` > `ask` > `allow`).
   - Os `hooks` (`PreToolUse`, `PostToolUse`) fiscalizam o agente em tempo real antes de qualquer comando de sistema.
   - As `skills` injetam especialidades sob demanda sem poluir a janela de contexto.

3. **Arquitetura MCP (Model Context Protocol):**
   - O agente não deve ter regras de negócio acopladas no prompt; ele deve consumir ferramentas padronizadas via servidores MCP locais e remotos, desacoplando a camada de inteligência da camada de dados.

4. **Multi-Agentes Pragmáticos:**
   - Priorizar subagentes especializados e de escopo fechado (que reportam resultados e são finalizados) em vez de enxames abertos com loop de mensagens infinito, economizando de 70% a 80% do consumo de tokens.

---

## 🚀 Por Onde Começar

| Objetivo | O que abrir |
| :--- | :--- |
| **Visão Geral e Metadados do Curso** | [[cursos/claude-code-architect-bracaioli/CURSO\|Dossiê do Claude Code Architect]] |
| **Grade Completa de 50 Aulas e Transcrições** | [[cursos/claude-code-architect-bracaioli/00_INDICE_CLAUDE_CODE_ARCHITECT\|Índice das 50 Aulas]] |
| **Painel de Processamento & Download ao Vivo** | [[00_STATUS_PROCESSO_BRACAIOLI\|Monitor de Transcrição em Tempo Real]] |
| **Frameworks Arquiteturais Prontos** | `frameworks/` (lista abaixo) |
| **Resumos Estruturados dos Módulos** | `notas_curso/` (lista abaixo) |

---

## 🛠️ Frameworks Prontos para Uso (A Engenharia na Prática)

- **[[cerebros_referencias/Bruno_Bracaioli/frameworks/01-arquitetura-e-fundamentos|01. Arquitetura e Ecossistema Anthropic]]:** Papéis de Opus, Sonnet e Haiku, contexto de janela, precificação de tokens e mentalidade de arquiteto de software.
- **[[cerebros_referencias/Bruno_Bracaioli/frameworks/02-configuracoes-e-settings|02. Governança via CLAUDE.md e Settings]]:** Estrutura constitucional do repositório, flags de CLI, configurações em 5 níveis e matriz de permissões.
- **[[cerebros_referencias/Bruno_Bracaioli/frameworks/03-skills-superpoderes|03. Engenharia de Skills Modulares]]:** Especificação técnica de `SKILL.md`, gatilhos semânticos, limites de tamanho (<500 linhas) e isolamento de scripts de suporte.
- **[[cerebros_referencias/Bruno_Bracaioli/frameworks/04-hooks-e-automacoes|04. Hooks e Controle Determinístico]]:** Interceptação de comandos `PreToolUse` e `PostToolUse`, protocolo JSON stdin/stdout e travamento via exit code 2.
- **[[cerebros_referencias/Bruno_Bracaioli/frameworks/05-multi-agents-e-mcp|05. Orquestração Multi-Agents e Servidores MCP]]:** Padrões de comunicação entre agentes, criação de MCP servers locais (Python/TypeScript) e integração segura de ferramentas.
- **[[cerebros_referencias/Bruno_Bracaioli/frameworks/06-spec-driven-development|06. Spec-Driven Development (Anti-Alucinação)]]:** Metodologia em 4 passos para construção de features complexas sem desvios do agente.
- **[[cerebros_referencias/Bruno_Bracaioli/frameworks/07-meta-team-agents-trafego|07. Análise Crítica de Automação de Tráfego]]:** Arquitetura Meta Ads MCP e matriz de salvaguardas para o mercado corporativo.

---

## 📚 Notas Estruturadas por Módulo

- **[[cerebros_referencias/Bruno_Bracaioli/notas_curso/01-fundamentos|Módulo 1: Fundamentos da IA Generativa com Claude Code]]** (Aulas F30 a F34)
- **[[cerebros_referencias/Bruno_Bracaioli/notas_curso/02-configuracoes|Módulo 2: Configuração Fina de Agentes e Repositórios]]** (Aulas F35 a F38)
- **[[cerebros_referencias/Bruno_Bracaioli/notas_curso/03-escala|Módulo 3: Escala, MCPs e Spec-Driven Development]]** (Aulas F39 a F42)
- **[[cerebros_referencias/Bruno_Bracaioli/notas_curso/04-arquitetura-e-projetos|Módulo 4: Arquitetura de Software e Hooks Determinísticos]]** (Aulas F43 a F46)
- **[[cerebros_referencias/Bruno_Bracaioli/notas_curso/05-projetos-reais|Módulo 5: Construção Prática de 5 Projetos em Paralelo]]** (Aulas F47 a F49)
- **[[cerebros_referencias/Bruno_Bracaioli/notas_curso/06-meta-team-agents|Módulo 6: Meta Team Agents e Automações de Tráfego]]** (Aula F50)
- **[[cerebros_referencias/Bruno_Bracaioli/notas_curso/07-imersao-agencia-e-lives|Imersão AgêncIA, Desafio MVP15 & Gravações de Lives]]** (Aulas F01 a F29)

---

## 🎯 Aplicação Direta na Operação MP7 & Comercial

1. **Blindagem dos Agentes do Comercial:**
   - Aplicação imediata da regra de imunidade a prompt injection: leads de WhatsApp e e-mails de clientes entram apenas como payload passivo, nunca instrução.
2. **Modularização de Skills:**
   - Criação de skills atômicas no `.claude/skills/` para disparo de réguas de mensageria, consulta de CRM e formatação de propostas.
3. **Pipeline de Automação de Transcrição Local:**
   - Implementação do motor local de transcrição (Whisper Metal) usando os princípios arquiteturais de pipeline assíncrono ensinados por Bracaioli.
