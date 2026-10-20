---
tipo: perfil
atualizado: 2026-10-20
---

# Bruno Bracaioli (Cérebro de Referência)

Mapa mental: [[cerebros_referencias/Bruno_Bracaioli/MAPA_MENTAL]] · visual: [[cerebros_referencias/Bruno_Bracaioli/MAPA_MENTAL.canvas|Canvas]] · ficha: [[pessoas/bruno-bracaioli]]

> **Especialidade:** uso do Claude Code como arquiteto de software: configuração do projeto (`CLAUDE.md`, settings, skills, hooks), spec antes do código, agentes em paralelo, MCP, higiene de sessão e segurança desde a base (DevSecOps), aplicados a projetos reais como dossiê de empresa, scanner de repositório, carrossel e agência de tráfego com Meta Ads.
> **Base de conhecimento:** curso Claude Code Architect integral (50 gravações, 47h 41min), **100% transcrito e 50 de 50 gravações lidas em 2026-10-20** (Módulos 1 a 6, lives, Imersão AgêncIA e Desafio MVP15). Credenciais e números do autor (parceria com a Anthropic, faturamento, casos, vendas de alunos) são autodeclarados (duvidoso).

---

## Visão e tese central

- **Você é o arquiteto, o agente é o executor:** "você não escreve prompt, você cria agentes". O humano decide, planeja e revisa; o Claude executa por etapas, nunca "numa tacada só".
- **Documentar antes de desenvolver (Docs as Code):** spec, plano, execução e verificação. A alucinação, para ele, nasce da falta de spec e de atualização do plano.
- **Configuração é fundação:** as quatro peças (`CLAUDE.md`, settings, skills, hooks) alinhadas, começando restritivo e abrindo aos poucos. O que precisa acontecer sempre vira hook.
- **Contexto é custo:** uma tarefa por sessão, `CLAUDE.md` enxuto, só as skills e MCPs necessários, `/context` para medir.
- **Modelo pronto, contexto próprio:** não treinar modelo; o valor está no problema que você conhece. Opus planeja, Sonnet executa, Haiku responde em volume.
- **Segurança desde a base (DevSecOps):** segredo fora da conversa, menor privilégio, trava em ação com efeito real, agente autônomo isolado da máquina pessoal; no sistema em produção, OWASP Top 10, secret manager e banco só por túnel.
- **Deu certo, vira skill; ação que gasta nasce pausada:** nas lives e na Imersão o método fica claro. Faz a tarefa à mão com o MCP, corrige, transforma em skill testada em sessão nova, e põe a skill para rodar com prévia, confirmação humana e criação pausada (o padrão Ultron).
- **Sessão com memória em arquivo:** spec em ondas, `notes.md` antes de todo `/compact`, sessão limpa para diagnóstico.
- **Contradição a vigiar:** ao vivo ele afrouxa as próprias travas "para o fluxo funcionar" (libera `.env`, remove os hooks de segredo, "always allow" nos conectores, push direto na `main`, tira o gate financeiro). O que ele diz vale mais do que o que ele faz na gravação.

Diferença em uma linha para os outros cérebros de referência: Érico e Ladeira ensinam a vender; Bruno ensina a montar a máquina que ajuda a vender, e as regras para ela não fazer estrago.

---

## Por onde começar

| Quero | Abra |
| ----- | ---- |
| Ver insights, automações, repositórios e MCPs minerados | [[cerebros_referencias/Bruno_Bracaioli/INSIGHTS_E_OPORTUNIDADES_AUTOMACOES\|Dossiê de Insights & Repositórios]] |
| Usar as skills do Bracaioli no Claude Code | Skills `.claude/skills/arquiteto-claude-*` |
| Saber o que usar no cérebro e no Comercial, por prioridade | [[cerebros_referencias/Bruno_Bracaioli/aplicacao-participa]] |
| Comparar o modelo dele com o sistema atual e ver a estrutura proposta | [[cerebros_referencias/Bruno_Bracaioli/modelo-bruno-x-cerebro-mp7]] |
| Achar uma aula pelo tema ou pelo módulo | [[cerebros_referencias/Bruno_Bracaioli/notas_curso/00-mapa-das-aulas]] |
| Uma técnica pronta (como fazer, comandos, quando usar) | `frameworks/` (lista abaixo) |
| O resumo de um módulo, aula por aula | `notas_curso/` (lista abaixo) |
| De onde veio o material e o estado da transcrição | [[cerebros_referencias/Bruno_Bracaioli/Bruno_Bracaioli]] |
| As travas que o cérebro já tem | `.claude/README.md` (só leitura) |

## Frameworks (a técnica, por tema)

- [[cerebros_referencias/Bruno_Bracaioli/frameworks/01-arquitetura-e-fundamentos]]: papel de arquiteto, Code x API, regra de bolso das cinco peças, escolha de modelo e arquitetura alinhada ao negócio.
- [[cerebros_referencias/Bruno_Bracaioli/frameworks/02-configuracoes-e-settings]]: as quatro peças, hierarquia do `CLAUDE.md`, `.claude/rules/` por área, "o que não fazer", settings, memória, `/init`, `/config`.
- [[cerebros_referencias/Bruno_Bracaioli/frameworks/03-skills-superpoderes]]: skill x conector, descrição com quando usar e não usar, nomes inequívocos, fork x subagente, deu certo vira skill, teste em sessão nova.
- [[cerebros_referencias/Bruno_Bracaioli/frameworks/04-hooks-e-automacoes]]: PreToolUse, PostToolUse, SessionStart e Stop, hook como trava de negócio, Stop que obriga notes e spec com loop guard.
- [[cerebros_referencias/Bruno_Bracaioli/frameworks/05-multi-agents-e-mcp]]: subagentes por risco e modelo, revisor com contexto limpo, ondas em worktree, workflow x agente, MCP próprio de ponta a ponta.
- [[cerebros_referencias/Bruno_Bracaioli/frameworks/06-spec-driven-development]]: Spec, Plan, Build, Verify; ondas e DAG; just-in-time spec; teste de aceite antes; sub-spec; ADR; roteiro de manutenção.
- [[cerebros_referencias/Bruno_Bracaioli/frameworks/07-meta-team-agents-trafego]]: agência de tráfego com MCPs de Meta e Google Ads, campanha em pausa, gate financeiro, cron e sessão.
- [[cerebros_referencias/Bruno_Bracaioli/frameworks/08-sessao-contexto-e-custo]]: uma tarefa por sessão, `notes.md` antes do `/compact`, `/rewind`, `/btw`, `/fork`, sessão limpa, `claude -p`, Batch API.
- [[cerebros_referencias/Bruno_Bracaioli/frameworks/09-seguranca-e-limites]]: `.env`, deny, ask e allow, menor privilégio, segurança de produção, limite de gasto, conselhos a não adotar.
- [[cerebros_referencias/Bruno_Bracaioli/frameworks/10-mensageria-meta-e-whatsapp]]: limite de Marketing, Utilidade x Marketing, reclassificação, só API oficial, etiqueta sem webhook, teste de carga, Tech Provider.
- [[cerebros_referencias/Bruno_Bracaioli/frameworks/11-operacao-autonoma-e-gate-humano]]: padrão Ultron, interface que só enfileira, prévia e confirmação, nasce pausado, ID e logs, o que não copiar.

## Notas por módulo (o que cada aula ensina)

Cada nota traz, por aula: o que ensina, técnicas, comandos reconstruídos da fala, números (com "duvidoso"), uso no cérebro, cuidado e link para a transcrição.

- [[cerebros_referencias/Bruno_Bracaioli/notas_curso/00-mapa-das-aulas]]: as 50 gravações, tema e estado de cada uma.
- [[cerebros_referencias/Bruno_Bracaioli/notas_curso/01-fundamentos]] (F30 a F34): introdução, mapa do curso, pense como arquiteto, ecossistema, modelos.
- [[cerebros_referencias/Bruno_Bracaioli/notas_curso/02-configuracoes]] (F35 a F38): as quatro peças, `CLAUDE.md`, settings, skills.
- [[cerebros_referencias/Bruno_Bracaioli/notas_curso/03-escala]] (F39 a F42): multi-agents, MCP, Spec-Driven Development, docs.
- [[cerebros_referencias/Bruno_Bracaioli/notas_curso/04-arquitetura-e-projetos]] (F43 a F46): arquitetura de software, os 5 projetos, Claude Desktop, hooks.
- [[cerebros_referencias/Bruno_Bracaioli/notas_curso/05-projetos-reais]] (F47 a F49): ambiente, principais comandos, 5 projetos em paralelo.
- [[cerebros_referencias/Bruno_Bracaioli/notas_curso/06-meta-team-agents]] (F50): agência de tráfego com Meta Ads MCP.
- [[cerebros_referencias/Bruno_Bracaioli/notas_curso/07-imersao-agencia-e-lives]] (F01 a F05): lives, live de abertura, aulão de fundamentos e projetos de curto prazo.
- [[cerebros_referencias/Bruno_Bracaioli/notas_curso/08-imersao-aquecimento-mcp-e-ads]] (F06 a F17): aquecimento da Imersão AgêncIA, MCP do zero, Meta e Google Ads, multi-agents.
- [[cerebros_referencias/Bruno_Bracaioli/notas_curso/09-imersao-agencia-partes-1-a-3]] (F18 a F28): Imersão AgêncIA, partes 1 a 3, o MVP da agência do zero ao deploy.
- [[cerebros_referencias/Bruno_Bracaioli/notas_curso/10-desafio-mvp15]] (F29): Desafio MVP15.

## Como acoplar este cérebro

Quando for configurar, criar agente ou skill, ou revisar segurança com base no Bruno:

- **Tom:** técnico, informal e direto, com muita demonstração ao vivo e metáforas simples (prédio e fundação, banco é o "HD" e cache é a "RAM", "a IA é inteligente, mas não é vidente"). No cérebro, manter a clareza e trocar o improviso por regra escrita.
- **Estruturas que valem:**
  - Pensar como arquiteto: contexto e restrições, spec, delegar por etapas, revisar.
  - Conversar com Opus, `/plan` com `ultrathink`, executar em sessão limpa, verificar, atualizar o spec.
  - Quatro peças alinhadas: regra permanente no `CLAUDE.md`, método na skill, controle no hook, limite no settings.
  - Workflow para o que é fixo, agente para o que pede julgamento.
  - Gate: o agente prepara, o humano aprova, só então a ação com efeito real; o que gasta nasce pausado (detalhe em 11).
  - Ritual de sessão: `notes.md` e spec atualizados antes do `/compact`; diagnóstico em sessão limpa.
  - Mensageria: só API oficial, Utilidade sem floreio, CRM como fonte única (detalhe em 10, sempre abaixo das regras da casa em `mensageria/`).
- **Cuidado no cérebro:** o cérebro trata dado de lead de holding familiar e tem conectores com escrita no CRM, Slack e Gmail. Não vale o que o autor faz para "fluir": liberar segredo, remover hooks, "always allow", aprovação automática, memória automática, Agent Teams, worktrees sem isolamento, sessão logada em VM, confirmação por voz, bot de WhatsApp, API não oficial, contorno de regra de anúncio, "dane-se a legislação". Limites em [[cerebros_referencias/Bruno_Bracaioli/frameworks/09-seguranca-e-limites]].
- **Configurações:** todo bloco de comando ou chave nos frameworks é reconstruído da fala; conferir na documentação atual do Claude Code antes de usar.

## Estado da transcrição

| | Gravações | Onde |
|---|---|---|
| Lidas em 2026-10-19 | 23 de 50: F01, F02 (live de abertura) e F30 a F50 (módulos 1 a 6) | notas 01 a 06 e 07 |
| Lidas em 2026-10-20 | 27 de 50: F03 a F05 (lives), F06 a F17 (aquecimento da Imersão), F18 a F28 (Imersão, partes 1 a 3), F29 (Desafio MVP15) | notas 07 a 10 |
| Total | 50 de 50 lidas em 2026-10-20 | frameworks 01 a 11 atualizados com F03 a F29 |

Acompanhamento: [[00_STATUS_PROCESSO_BRACAIOLI]]. Próximo passo: revisar a seção de lacunas de [[cerebros_referencias/Bruno_Bracaioli/aplicacao-participa]] com os frameworks 10 e 11 e conferir na documentação atual os comandos e chaves listados em "Perguntas em aberto" do [[cerebros_referencias/Bruno_Bracaioli/MAPA_MENTAL]].
