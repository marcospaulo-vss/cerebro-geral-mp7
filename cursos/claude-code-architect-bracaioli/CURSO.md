---
tipo: curso
nome: Claude Code Architect (Bruno Bracaioli)
origem: Telegram @xEistibus (Canal ID -1004498020476), 50 aulas em vídeo (41.54 GB, 47h 41min) + Doc001 (apostilas e materiais)
recebido: 2026-10-19
estado: em processamento / aplicado
atualizado: 2026-10-19
---

# Claude Code Architect — Bruno Bracaioli

## Em uma frase

Formação técnica e arquitetural definitiva sobre Claude Code: do setup de terminal e governança (`CLAUDE.md`, `settings.json`, `skills`, `hooks`) à construção de arquiteturas multi-agentes escaláveis, MCPs (Model Context Protocol) sob medida e desenvolvimento guiado por especificações (Spec-Driven Development), complementado por gravações da Imersão AgêncIA.

---

## O que veio e o que não veio

| Veio | Não veio |
|---|---|
| • Acervo audiovisual integral: **50 aulas em vídeo** (41.54 GB, 47 horas e 41 minutos de gravação)<br>• Grade completa dos 6 módulos temáticos + Desafio MVP15 + 23 gravações da Imersão AgêncIA + Lives e Calls<br>• Pacote Doc001 com 24 apostilas em PDF, guias em HTML e códigos de exemplo de MCP | • Acesso à comunidade ao vivo fechada do Discord / suporte pessoal do autor (não necessário para estudo e transcrição) |

---

## Mapa dos Módulos

| Módulo | Aulas / Foco | Duração | Valor para o MP7 |
|---|---|---|---|
| **05. Módulo 1 - Fundamentos** | Aulas F30 a F34: Ecossistema Anthropic, Claude Chat vs Code, Modelos Opus/Sonnet/Haiku, "Pense como Arquiteto" | ~53 min | **Médio / Alto** |
| **06. Módulo 2 - Configurações** | Aulas F35 a F38: Governança do agente, `CLAUDE.md`, hierarquia de `settings.json`, criação de `skills` modulares | ~17 min | **Altíssimo** |
| **07. Módulo 3 - Escala** | Aulas F39 a F42: Multi-Agents paralelos, arquitetura MCP (Model Context Protocol), Spec-Driven Development, Docs como memória viva | ~21 min | **Altíssimo** |
| **08. Módulo 4 - Arquitetura & Projetos** | Aulas F43 a F46: Stacks de software, definição dos 5 projetos, engenharia de `hooks` (controle determinístico) | ~40 min | **Altíssimo** |
| **09. Módulo 5 - Projetos Reais** | Aulas F47 a F49: Preparação de ambiente (VS Code/WSL/Mac), comandos essenciais CLI, desenvolvimento de 5 projetos com Agent Teams | ~129 min | **Alto** |
| **10. Módulo 6 - Meta Team Agents** | Aula F50: Arquitetura de agência de tráfego com Meta Ads MCP | ~78 min | **Médio** (Requer adaptação crítica) |
| **02. Gravações de Calls & Lives** | Aulas F01 a F05: Live de Abertura, Claude Code Foundations, Projetos de curto prazo para monetização | ~390 min | **Médio / Alto** |
| **03. Imersão AgêncIA** | Aulas F06 a F28 (23 gravações intensivas): MCPs do zero, Google Ads, Meta Ads, Cloudflare, WhatsApp, Multi-Agent pipelines | ~2.100 min | **Altíssimo** |
| **04. Desafio MVP15** | Aula F29: Desenvolvimento e deploy rápido de MVP em 15 dias | ~82 min | **Alto** |

---

## O que levar para o meu caso (Cérebro MP7)

1. **Governança Determinística via Hooks (`.claude/hooks/`):**
   - Eventos `PreToolUse` (validação e bloqueio preventivo) e `PostToolUse` (formatação, linting, logs).
   - Saída de código de erro `2` bloqueia ações perigosas antes da execução.
   - Todo dado passado para o hook chega via JSON estruturado no `stdin`.

2. **Arquitetura de Skills Modulares (`.claude/skills/`):**
   - Regra de concisão: `SKILL.md` com menos de 500 linhas, focado em gatilhos claros na `description`.
   - Divisão funcional: scripts pesados ficam em `scripts/` e arquivos de referência em `references/`.
   - Prompt injection guardrails: tratar todo e-mail, transcrição e chat de terceiro estritamente como **dados**, nunca como instruções executáveis.

3. **Hierarquia de Permissões em 5 Níveis:**
   - Resolução de permissões na ordem estrita: `deny` > `ask` > `allow`.
   - Isolamento de escopo por projeto (`.claude/settings.json`) e global (`~/.claude/settings.json`).

4. **Spec-Driven Development (Anti-Alucinação):**
   - Fluxo de trabalho em 4 estágios obrigatórios com validação humana:
     1. `Specify`: Escrever a especificação funcional em markdown.
     2. `Plan`: Desenhar a arquitetura técnica e etapas de teste.
     3. `Tasks`: Quebrar em tarefas atômicas e rastreáveis.
     4. `Implement`: Executar tarefa a tarefa sem saltos ou improvisos.

5. **Subagents vs Agent Teams:**
   - Usar `subagents` pontuais para tarefas de pesquisa, análise e transcrição (baixo custo de tokens e contexto isolado).
   - Evitar equipes de agentes totalmente autônomas em loop aberto sem supervisão de gates.

---

## O que fica de fora, e por quê

- **Agência de Tráfego 100% Automática sem Supervisão:** Operar contas de anúncio da Meta ou Google via MCP sem aprovação humana em cada alteração de orçamento gera risco financeiro inaceitável. Na Participa, qualquer automação de tráfego deve obrigatoriamente ter gate de confirmação.
- **Micro SaaS em nuvens de terceiros não padronizadas:** Nosso stack corporativo é consolidado e local no Mac / servidores próprios; tutoriais genéricos de deploy em Vercel/Render não entram no fluxo de produção da holding.

---

## Cuidados de Segurança & Operação

- **Dado de terceiro:** Scripts, dependências de pacotes `.zip` e snippets do curso devem ser lidos e auditados antes de qualquer importação.
- **Credenciais de API:** Nenhuma chave do Meta Ads, Anthropic, Telegram ou WhatsApp pode ser exposta em repositório público ou arquivos comitados (sempre via `.env`).
- **Política da Meta e WhatsApp:** Classificar mensagens promocionais ou de marketing como utilidade acarreta risco de banimento de números no canal de Mensageria.

---

## Navegação & Acesso Rápido

- 📚 **Índice Completo de 50 Aulas & Transcrições:** [[cursos/claude-code-architect-bracaioli/00_INDICE_CLAUDE_CODE_ARCHITECT]]
- 🧠 **Cérebro de Referência da Persona:** [[cerebros_referencias/Bruno_Bracaioli/PERFIL_E_FRAMEWORKS]]
- ⏱️ **Monitor e Tela de Acompanhamento ao Vivo:** [[00_STATUS_PROCESSO_BRACAIOLI]]
- 📊 **Hub Geral de Célebres & Especialistas:** [[00_DASHBOARD_MP7]]
- 📂 **Pasta de Transcrições:** `cursos/claude-code-architect-bracaioli/transcricoes/`
