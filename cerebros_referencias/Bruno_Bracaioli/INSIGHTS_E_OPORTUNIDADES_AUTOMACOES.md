---
tipo: dossie-insights
especialista: Bruno Bracaioli
curso: Claude Code Architect
data: 2026-10-20
origem: 50 aulas em vídeo transcritas + pacote oficial Doc001
---

# 🚀 Insights, Possibilidades de Automação & Ecossistema de Ferramentas — Bruno Bracaioli

> **Origem dos Dados:** Varredura e extração profunda das **50 aulas em vídeo** (47.7h) do curso *Claude Code Architect* somadas ao acervo técnico de apostilas, scripts e guias do pacote oficial `Doc001`.

---

## 1. 🧠 Mapeamento de Insights & Filosofia Arquitetural

### 1.1. O Princípio Anti-"Claude Burro" (Governança de Contexto)
- **O Mito do Repositório de 700 Skills:** Bruno Bracaioli alerta enfaticamente contra o erro comum de desenvolvedores que clonam pacotes massivos de centenas de skills para dentro do projeto. Quando centenas de skills são carregadas no startup, ocorrem três problemas graves:
  1. **Consumo descontrolado de tokens** em todas as requisições, encarecendo a operação.
  2. **Esgotamento da janela de atenção** do modelo.
  3. **Ambiguidade decisória:** o Claude fica indeciso e confuso sobre qual ferramenta usar, gerando respostas medíocres ou ignorando comandos.
- **A Solução via Progressive Disclosure (Carregamento em 3 Níveis):**
  - **Nível 1 (Metadata):** Apenas `name` e `description` (~100 tokens) carregados no startup.
  - **Nível 2 (SKILL.md):** Carregado exclusivamente quando a intenção do usuário casa com a descrição (<500 linhas).
  - **Nível 3 (Scripts/Referências):** Documentos auxiliares (`REFERENCE.md`, scripts `.py`/`.sh`) carregados ou executados apenas sob demanda.

### 1.2. Advisory vs Determinístico (A Fronteira dos Hooks)
- Instruções em `CLAUDE.md` e `SKILL.md` são **consultivas (*advisory*)**: o LLM tenta segui-las, mas pode esquecê-las ou ignorá-las quando o contexto cresce.
- Para regras inegociáveis (segurança, linters, testes e guardrails financeiros), a única solução válida são **Hooks determinísticos**:
  - O evento `PreToolUse` com saída de código `exit 2` bloqueia a ferramenta antes de executar (`rm -rf`, `sudo`, `DROP TABLE`, edição de `.env`/`migrations`).
  - O evento `PostToolUse` roda tarefas automáticas de formatação (Prettier, Ruff) e telemetria estruturada (`agent_events`).

### 1.3. Spec-Driven Development (SDD) — Matando a Alucinação
- O Claude Code nunca deve começar a programar a partir de um prompt vago.
- O fluxo de engenharia deve seguir **4 etapas obrigatórias**:
  1. `Specify`: Escrever a especificação em markdown com contratos e modelos de dados.
  2. `Plan`: Dividir a construção em **Ondas sequenciais** (da Onda 0 de fundações até a Onda 11 de hardening).
  3. `Tasks`: Checklist atômico e rastreável.
  4. `Implement`: Executar onda a onda com commits atômicos (Conventional Commits).

### 1.4. Arquitetura de 3 Planos Desacoplada (Agência de IA 24/7)
Para colocar agentes operando em produção sem supervisão humana contínua:
1. **Plano de Apresentação (Dashboard Next.js 15 na Vercel):** Onde o operador supervisiona e fala com a IA (**Nexus**). Não executa tarefas pesadas; apenas enfileira jobs em `agent_jobs`.
2. **Plano de Execução (Runner Headless no Fly.io / Mac Local):** Máquina com `supercronic` (cron) que roda `poll-agent-jobs.sh` e executa skills via `claude -p`. **Não adotar:** o material escrito da imersão (SPEC-000, não as gravações) roda o runner sem permissões; no cérebro, nada roda sozinho com MCP que escreve ou envia (ver [[cerebros_referencias/Bruno_Bracaioli/frameworks/11-operacao-autonoma-e-gate-humano|11 Operação autônoma]]).
3. **Plano de Persistência (Supabase Postgres 16 com RLS):** Única fonte da verdade. **Sem webhooks públicos abertos**; a comunicação entre planos ocorre estritamente por polling e transações atômicas com `FOR UPDATE SKIP LOCKED`.

---

## 2. 🛠️ O que Conseguimos Construir (Oportunidades de Automação)

| Vetor de Automação | O que Conseguimos Fazer na Prática | Tecnologias Envolvidas |
| :--- | :--- | :--- |
| **Agência de Tráfego Autônoma** | Criar campanhas Meta Ads com 3 ângulos de copy, orçamentos limitados via `daily_budget_cap_cents`, campanhas sempre nascendo `PAUSED` para revisão | Claude Code CLI, `mcp-meta-ads`, Supabase, Upstash Redis |
| **Geração de Landing Pages** | Gerar LPs de alta conversão a partir de brief JSON, renderizando 17 seções modulares a partir do Supabase e deploy estático no Cloudflare Pages | `@template/lp-render`, Next.js static export, Wrangler CLI |
| **Tracking Server-Side sem PII** | Coleta de eventos de clique e conversão via Cloudflare Worker `/e`, mascarando PII e fazendo fan-out para Meta CAPI, GA4 e Google Ads | Cloudflare Workers, Cloudflare D1, Meta CAPI |
| **Assistente de Voz Operacional** | Operar o sistema por voz: falar "analisar campanhas do cliente X" e ouvir o diagnóstico via TTS de voz realista | Whisper STT, ElevenLabs TTS, Picovoice Porcupine |
| **Auditoria & Circuit Breakers** | Monitorar agentes em tempo real com parada de emergência caso haja desvio de comportamento | Hooks determinísticos, `agent_events`, Supabase RLS |
| **Multi-Agent Pipelines** | Orquestrar subagentes especializados (`copywriter`, `scrape-extractor`, `image-prompt-generator`) sem vazamento de contexto | Subagents Claude Code, task queues, manifestos JSON |

---

## 3. 📦 Inventário de Repositórios, Ferramentas e Plugins

### 3.1. Pacotes Oficiais & Repositórios MCP
- **CLI Oficial:** `@anthropic-ai/claude-code` (`npm install -g @anthropic-ai/claude-code`)
- **SDK MCP Oficial:** `@modelcontextprotocol/sdk` (versão estável `^1.29.0` para stdio local; pinada em `1.26.0` para `mcp-handler`)
- **MCP Inspector (Debug Visual):** `@modelcontextprotocol/inspector` (`npx @modelcontextprotocol/inspector`)
- **MCP Handler (Serverless Next.js):** `mcp-handler` (para expor ferramentas via HTTP Streamable `/api/mcp`)
- **Plugin Marketplace Oficial:** `anthropics/skills` (`/plugin marketplace add anthropics/skills` e `/skill-creator`)
- **MCP Filesystem:** `@modelcontextprotocol/server-filesystem`
- **MCP GitHub:** `@modelcontextprotocol/server-github` (gestão de repositórios, PRs e issues)
- **MCP Brave Search:** `@modelcontextprotocol/server-brave-search` (pesquisa web rápida)
- **MCP Meta Ads:** conector oficial **da Meta** para a Marketing API, ligado pela central de ajuda do Facebook Business (F09, F18, F21)

> Cuidado com este inventário: pacotes e servidores de comunidade só entram depois de conferir autoria, manutenção e permissões, sem `npx @latest` (ver `.claude/README.md`). Itens como Nexus, supercronic, `daily_budget_cap_cents` e "Onda 11" vêm do SPEC-000 do material escrito, não das falas.

### 3.2. Infraestrutura Recomendada da Stack Bracaioli
- **Banco & Persistência:** [Supabase](https://supabase.com/) (Postgres 16, RLS deny-by-default, Storage buckets `creatives`, `ad-ingest`, `nexus-review`)
- **Cache & Rate Limiting:** [Upstash Redis & QStash](https://console.upstash.com/) (locks atômicos de idempotência)
- **Deploy de LPs & Edge:** [Cloudflare Pages & Workers](https://cloudflare.com/) (deploy via Wrangler, tracking server-side)
- **Runner Headless:** [Fly.io](https://fly.io/) (Machines com supercronic executando `claude -p`)
- **Visão & Screenshots:** [Playwright](https://playwright.dev/) (captura de tela de LPs com SSRF-guard)
- **Voz & Áudio:** [ElevenLabs](https://elevenlabs.io/) (TTS da voz Nexus) + [Picovoice](https://picovoice.ai/) (Wake word local) + [OpenAI Whisper](https://platform.openai.com/) (STT)
- **E-mail Transacional:** [Resend](https://resend.com/) (alertas do modo autônomo)

---

## 4. ⚡ Skills Implementadas no Projeto

Para incorporar essa capacidade diretamente ao ecossistema do segundo cérebro, implementamos 3 skills em `.claude/skills/`:

1. **`arquiteto-claude-spec`:** Conduz o planejamento de projetos complexos no método Spec-Driven Development, estruturando especificações em ondas, contratos de dados e prompts canônicos.
2. **`arquiteto-claude-hooks`:** Configura guardrails determinísticos em `.claude/settings.json` e scripts shell/python para bloqueio de comandos perigosos, auto-formatação e telemetria.
3. **`arquiteto-claude-mcp`:** Guia a criação e deploy de servidores MCP locais (`stdio` em TypeScript) e de produção (Streamable HTTP na Vercel).
