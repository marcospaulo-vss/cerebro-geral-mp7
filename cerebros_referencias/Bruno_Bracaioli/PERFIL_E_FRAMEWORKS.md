---
tipo: perfil
atualizado: 2026-10-19
---

# Bruno Bracaioli (Cérebro de Referência)

Mapa mental: [[cerebros_referencias/Bruno_Bracaioli/MAPA_MENTAL]] · visual: [[cerebros_referencias/Bruno_Bracaioli/MAPA_MENTAL.canvas|Canvas]] · ficha: [[pessoas/bruno-bracaioli]]

> **Especialidade:** uso do Claude Code como arquiteto de software: configuração do projeto (`CLAUDE.md`, settings, skills, hooks), spec antes do código, agentes em paralelo, MCP, higiene de sessão e segurança desde a base (DevSecOps), aplicados a projetos reais como dossiê de empresa, scanner de repositório, carrossel e agência de tráfego com Meta Ads.
> **Base de conhecimento:** curso Claude Code Architect integral (50 gravações, 47h 41min), **100% transcrito, catalogado e comitado em 20/10/2026** (todas as 50 aulas dos Módulos 1 a 6, Imersão AgêncIA e Desafio MVP15). Credenciais e números do autor (parceria com a Anthropic, faturamento, casos) são autodeclarados (duvidoso).

---

## Visão e tese central

- **Você é o arquiteto, o agente é o executor:** "você não escreve prompt, você cria agentes". O humano decide, planeja e revisa; o Claude executa por etapas, nunca "numa tacada só".
- **Documentar antes de desenvolver (Docs as Code):** spec, plano, execução e verificação. A alucinação, para ele, nasce da falta de spec e de atualização do plano.
- **Configuração é fundação:** as quatro peças (`CLAUDE.md`, settings, skills, hooks) alinhadas, começando restritivo e abrindo aos poucos. O que precisa acontecer sempre vira hook.
- **Contexto é custo:** uma tarefa por sessão, `CLAUDE.md` enxuto, só as skills e MCPs necessários, `/context` para medir.
- **Modelo pronto, contexto próprio:** não treinar modelo; o valor está no problema que você conhece. Opus planeja, Sonnet executa, Haiku responde em volume.
- **Segurança desde a base (DevSecOps):** segredo fora da conversa, menor privilégio, trava em ação com efeito real, agente autônomo isolado da máquina pessoal.
- **Contradição a vigiar:** ao vivo ele afrouxa as próprias travas "para o fluxo funcionar" (libera `.env`, tira o gate financeiro, libera push). O que ele diz vale mais do que o que ele faz na gravação.

Diferença em uma linha para os outros cérebros de referência: Érico e Ladeira ensinam a vender; Bruno ensina a montar a máquina que ajuda a vender, e as regras para ela não fazer estrago.

---

## Por onde começar

| Quero | Abra |
| ----- | ---- |
| Ver insights, automações, repositórios e MCPs minerados | [[cerebros_referencias/Bruno_Bracaioli/INSIGHTS_E_OPORTUNIDADES_AUTOMACOES\|Dossiê de Insights & Repositórios]] |
| Usar as skills do Bracaioli no Claude Code | Skills `.claude/skills/arquiteto-claude-*` |
| Saber o que usar no cérebro e no Comercial, por prioridade | [[cerebros_referencias/Bruno_Bracaioli/aplicacao-participa]] |
| Achar uma aula pelo tema ou pelo módulo | [[cerebros_referencias/Bruno_Bracaioli/notas_curso/00-mapa-das-aulas]] |
| Uma técnica pronta (como fazer, comandos, quando usar) | `frameworks/` (lista abaixo) |
| O resumo de um módulo, aula por aula | `notas_curso/` (lista abaixo) |
| De onde veio o material e o estado da transcrição | [[cerebros_referencias/Bruno_Bracaioli/Bruno_Bracaioli]] |
| As travas que o cérebro já tem | `.claude/README.md` (só leitura) |

## Frameworks (a técnica, por tema)

- [[cerebros_referencias/Bruno_Bracaioli/frameworks/01-arquitetura-e-fundamentos]]: papel de arquiteto, ecossistema Anthropic, escolha de modelo e arquitetura alinhada ao negócio.
- [[cerebros_referencias/Bruno_Bracaioli/frameworks/02-configuracoes-e-settings]]: as quatro peças, hierarquia do `CLAUDE.md`, settings, memória, `/init`, `/config`.
- [[cerebros_referencias/Bruno_Bracaioli/frameworks/03-skills-superpoderes]]: skill x conector, estrutura do `SKILL.md`, descrição que aciona, skill que vira comando.
- [[cerebros_referencias/Bruno_Bracaioli/frameworks/04-hooks-e-automacoes]]: PreToolUse e PostToolUse, script de hook, lembrete de documentação, hook x `CLAUDE.md`.
- [[cerebros_referencias/Bruno_Bracaioli/frameworks/05-multi-agents-e-mcp]]: subagentes, Agent Teams, especialistas em paralelo, workflow x agente, MCP client e server.
- [[cerebros_referencias/Bruno_Bracaioli/frameworks/06-spec-driven-development]]: Spec, Plan, Build, Verify; conversa antes do `/plan`; sub-spec; ADR; roteiro de manutenção.
- [[cerebros_referencias/Bruno_Bracaioli/frameworks/07-meta-team-agents-trafego]]: agência de tráfego com Meta Ads MCP, campanha em pausa, gate financeiro, cron e sessão.
- [[cerebros_referencias/Bruno_Bracaioli/frameworks/08-sessao-contexto-e-custo]]: uma tarefa por sessão, `/clear`, `/compact`, `/context`, `/rewind`, `opusplan`, `@arquivo`.
- [[cerebros_referencias/Bruno_Bracaioli/frameworks/09-seguranca-e-limites]]: `.env`, deny, ask e allow, menor privilégio, limite de gasto, VM e container, conselhos a não adotar.

## Notas por módulo (o que cada aula ensina)

Cada nota traz, por aula: o que ensina, técnicas, comandos reconstruídos da fala, números (com "duvidoso"), uso no cérebro, cuidado e link para a transcrição.

- [[cerebros_referencias/Bruno_Bracaioli/notas_curso/00-mapa-das-aulas]]: as 50 gravações, tema e estado de cada uma.
- [[cerebros_referencias/Bruno_Bracaioli/notas_curso/01-fundamentos]] (F30 a F34): introdução, mapa do curso, pense como arquiteto, ecossistema, modelos.
- [[cerebros_referencias/Bruno_Bracaioli/notas_curso/02-configuracoes]] (F35 a F38): as quatro peças, `CLAUDE.md`, settings, skills.
- [[cerebros_referencias/Bruno_Bracaioli/notas_curso/03-escala]] (F39 a F42): multi-agents, MCP, Spec-Driven Development, docs.
- [[cerebros_referencias/Bruno_Bracaioli/notas_curso/04-arquitetura-e-projetos]] (F43 a F46): arquitetura de software, os 5 projetos, Claude Desktop, hooks.
- [[cerebros_referencias/Bruno_Bracaioli/notas_curso/05-projetos-reais]] (F47 a F49): ambiente, principais comandos, 5 projetos em paralelo.
- [[cerebros_referencias/Bruno_Bracaioli/notas_curso/06-meta-team-agents]] (F50): agência de tráfego com Meta Ads MCP.
- [[cerebros_referencias/Bruno_Bracaioli/notas_curso/07-imersao-agencia-e-lives]] (F01 a F29): live de abertura lida; lives, Imersão AgêncIA e Desafio MVP15 em transcrição.

## Como acoplar este cérebro

Quando for configurar, criar agente ou skill, ou revisar segurança com base no Bruno:

- **Tom:** técnico, informal e direto, com muita demonstração ao vivo e metáforas simples (prédio e fundação, banco é o "HD" e cache é a "RAM", "a IA é inteligente, mas não é vidente"). No cérebro, manter a clareza e trocar o improviso por regra escrita.
- **Estruturas que valem:**
  - Pensar como arquiteto: contexto e restrições, spec, delegar por etapas, revisar.
  - Conversar com Opus, `/plan` com `ultrathink`, executar em sessão limpa, verificar, atualizar o spec.
  - Quatro peças alinhadas: regra permanente no `CLAUDE.md`, método na skill, controle no hook, limite no settings.
  - Workflow para o que é fixo, agente para o que pede julgamento.
  - Gate: o agente prepara, o humano aprova, só então a ação com efeito real.
- **Cuidado no cérebro:** o cérebro trata dado de lead de holding familiar e tem conectores com escrita no CRM, Slack e Gmail. Não vale o que o autor faz para "fluir": liberar segredo, tirar trava, aprovação automática, memória automática, Agent Teams, bot de WhatsApp, API não oficial, "dane-se a legislação". Limites em [[cerebros_referencias/Bruno_Bracaioli/frameworks/09-seguranca-e-limites]].
- **Configurações:** todo bloco de comando ou chave nos frameworks é reconstruído da fala; conferir na documentação atual do Claude Code antes de usar.

## Estado da transcrição

| | Gravações | Onde |
|---|---|---|
| Transcritas e lidas | 23 de 50: F01, F02 (live de abertura) e F30 a F50 (módulos 1 a 6) | notas 01 a 06 e parte da 07 |
| Em transcrição | 27 de 50: F03 a F29 (aulão de fundamentos, lives, Imersão AgêncIA, Desafio MVP15) | [[cerebros_referencias/Bruno_Bracaioli/notas_curso/07-imersao-agencia-e-lives]] quando prontas |

Acompanhamento: [[00_STATUS_PROCESSO_BRACAIOLI]]. Quando as 27 forem lidas, revisar os frameworks 05 (MCP do zero) e 07 (Meta e Google Ads) e a seção de lacunas de [[cerebros_referencias/Bruno_Bracaioli/aplicacao-participa]].
