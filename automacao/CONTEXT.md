---
tipo: contexto
dominio: automacao
dono: Marcos Paulo
status: ativo
atualizado: 2026-10-23
---

# Automação e IA

Voltar: [[Home]]

O foco atual do Marcos Paulo: montar e manter agentes, skills, hooks, conexões (MCP) e automações. A mensageria é a primeira área atendida por elas ([[mensageria/CONTEXT]]). O Comercial saiu em 2026-10-20 e está em [[arquivo/comercial/README|arquivo/comercial]].

## Como trabalhar aqui

| Situação | Leia |
|---|---|
| Decidir onde uma regra ou um passo mora (CLAUDE.md, skill, agente, hook, MCP) | [[cerebros_referencias/Bruno_Bracaioli/modelo-bruno-x-cerebro-mp7\|Modelo do Bruno x cérebro MP7]], seção 1 |
| Saber qual cérebro usar e o que já foi aplicado | [[automacao/aplicacao-cerebros]] |
| Criar ou mudar skill | [[cerebros_referencias/Bruno_Bracaioli/frameworks/03-skills-superpoderes\|Bruno 03 Skills]] |
| Criar ou mudar hook ou trava | [[cerebros_referencias/Bruno_Bracaioli/frameworks/04-hooks-e-automacoes\|Bruno 04 Hooks]] e `.claude/README.md` |
| Agente ou conexão MCP | [[cerebros_referencias/Bruno_Bracaioli/frameworks/05-multi-agents-e-mcp\|Bruno 05 Multi-agents e MCP]] |
| Projeto novo de automação | [[cerebros_referencias/Bruno_Bracaioli/frameworks/06-spec-driven-development\|Bruno 06 Spec]] |
| Algo que gasta, envia ou roda sozinho | [[cerebros_referencias/Bruno_Bracaioli/frameworks/11-operacao-autonoma-e-gate-humano\|Bruno 11 Gate humano]] |
| Sessão longa, compactar, retomar | [[cerebros_referencias/Bruno_Bracaioli/frameworks/08-sessao-contexto-e-custo\|Bruno 08 Sessão]] |
| Servidor, n8n, Docker, VPS | [[cerebros_referencias/Luiz_Eduardo_Promovaweb/MAPA_MENTAL#Decisões\|Promovaweb: Decisões]] |
| Classificar, rotear ou decidir em volume (respostas de disparo, lead score, roteador de skill) sem pagar LLM | [[cerebros_referencias/Jev_TypeSafe/aplicacao-mp7\|Jev: aplicação no MP7]] |
| **Não carregue** | `arquivo/`, `empresa/` inteiro, transcrições brutas de curso |

## Regras

1. Antes de agente ou skill nova: mini-spec (o que faz, o que não faz, ferramentas, quem aprova) e uma decisão registrada no [[automacao/diario]].
2. Tudo que envia, grava em sistema de fora ou gasta: prévia, confirmação do Marcos e só então execução. Nada roda sozinho com conexão que escreve.
3. Ferramenta mínima: agente que só lê não ganha escrita nem terminal.
4. Skill nova: testar numa sessão nova antes de dar por pronta; instalar também em `~/.claude/skills/` como atalho para a pasta do repositório.
5. Skill, hook, MCP ou template de terceiro: ler tudo antes, sem rodar nada.

## Inventário

| Peça | Onde | O que há |
|---|---|---|
| Skills de mensageria | `~/.claude/skills/` | `whatsapp-template-utility`, `arte-mensageria`, `email-activecampaign`; no repositório, `registro-disparo-api` e `criar-grupo-sendflow` (padrão fixo de campanha e grupo no SendFlow, 11/11) |
| Skills de estratégia | `.claude/skills/` | `estrategia-ladeira`, `estrategia-erico`, `conselho-de-especialistas` |
| Skills de processamento e cursos | `.claude/skills/` | `transcritor-e-monitor-de-cursos` (Telegram, YouTube, local com dashboard no terminal em tempo real) |
| Skills de construção | `.claude/skills/` | `arquiteto-claude-spec`, `-hooks`, `-mcp` (revisar: ver Pendências) |
| Skill do cérebro | `.claude/skills/` | `registrar-pessoa` |
| Sistema de mensageria | `automacao/sistema-mensageria/` | Painel ao vivo no n8n (Seminário 07/12 e próximos): arquitetura, telas, dados, operação, projeto novo, versões; código em `projetos/.../sem-07-2026-12/painel/` |
| Ditado por voz | `automacao/ditado-whisper/` | Hammerspoon + Parakeet/Whisper + modelo local: segure ⌥, fale, solte e o texto é organizado (listas, vícios) e colado, tudo no Mac |
| Agentes | `.claude/agents/` | nenhum ativo (os do Comercial foram arquivados) |
| Travas | `.claude/settings.json`, `.claude/hooks/` | ver `.claude/README.md` |
| Conexões | conectores do Claude | Slack, Gmail, Agenda, Drive e Planilhas, ClickUp, ActiveCampaign. O CRM do Comercial (`comercial`, `clint`) não é mais usado: desconectar em `/mcp` |

## Pendências

A estrutura proposta, por prioridade, está em [[cerebros_referencias/Bruno_Bracaioli/modelo-bruno-x-cerebro-mp7|Modelo do Bruno x cérebro MP7]], seção 5. Resumo:

1. `revisor-de-disparo`: agente só de leitura que revisa copy, template e régua antes do disparo, com contexto limpo.
2. "Não use para..." nas descrições das skills que competem.
3. Skill `fechar-sessao`: grava decisões, status e próximo passo antes de compactar.
4. Juntar as três `arquiteto-*` numa skill só, que aponta para os frameworks do Bruno.
5. Hook de continuidade no fim da resposta, para `automacao/` e `mensageria/`.
6. Proteger a chave do ActiveCampaign (`~/.config/activecampaign`) no `guard.js` e no `settings.json`.
7. `ask` para `git push` no `settings.json` (o Marcos cola).
- MCP do YouTube (comentários): [youtube-mcp.md](youtube-mcp.md)
