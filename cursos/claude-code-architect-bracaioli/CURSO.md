---
tipo: curso
nome: Claude Code Architect (Bruno Bracaioli)
origem: Claude_Code_Architect_Bruno_Bracaioli-001.zip.001, em ~/Downloads
recebido: 2026-10-17
estado: lido (parcial)
atualizado: 2026-10-17
---

# Claude Code Architect (Bruno Bracaioli)

## Em uma frase

Curso para quem quer construir com o Claude Code de forma profissional: configuração (CLAUDE.md, settings, skills, hooks), escala (agentes, MCP, spec-driven, docs) e projetos, com um bloco final de agência de tráfego automática.

## O que veio e o que não veio

| Veio | Não veio |
|---|---|
| 24 apostilas em PDF, textos de 14 aulas em HTML e resumos automáticos de lives e da Imersão AgêncIA | Os vídeos |
| Guia de instalação e um projeto de MCP em zip (não aberto) | O texto da apostila "Aulão Foundations" (PDF só de imagem) |

## Mapa

| Módulo | Conteúdo | Valor para mim |
|---|---|---|
| 1 Fundamentos | Ecossistema Anthropic, modelos Opus, Sonnet e Haiku, "pense como arquiteto" | Médio |
| 2 Configurações | CLAUDE.md, settings.json, skills, hooks | **Alto** |
| 3 Escala | Multi-agents, MCP, Spec-Driven Development, docs como memória | **Alto** |
| 4 e 5 | Arquitetura, stacks, comandos, 5 projetos em paralelo | Médio |
| 6 Meta Team Agents | Agência de tráfego com Meta Ads MCP | Baixo, e duvidoso |
| Lives e Imersão | Micro SaaS, prospecção, WhatsApp, Cloudflare Pages, MCP personalizado | Médio |

## O que levar para o meu caso

- **Skills:** `SKILL.md` com `name` e `description` (a descrição, com gatilhos, decide quando a skill entra); menos de 500 linhas; pelo menos 2 exemplos de entrada e saída; arquivos de apoio para o resto; a skill `skill-creator` da Anthropic. CLAUDE.md é o que vale sempre, skill é sob demanda, hook é o que tem que acontecer sempre.
- **Hooks:** eventos `PreToolUse` (pode bloquear) e `PostToolUse`; saída 2 bloqueia; entrada em JSON no stdin. Já aplicado em `.claude/hooks/`.
- **Permissões:** ordem `deny`, depois `ask`, depois `allow`; settings em 5 níveis (usuário, projeto, local, flag, política). Já aplicado em `.claude/settings.json`.
- **Spec-Driven Development:** 4 fases com aprovação humana entre elas (Specify, Plan, Tasks, Implement). Usar para construir agente novo.
- **Docs como memória viva:** pasta `docs/` com decisões, processos e glossário curtos.
- **Subagent contra Agent Teams:** o primeiro é barato e só reporta; o segundo é experimental e custa 3 a 4 vezes mais token.
- **Comercial (live de 27/06):** responder a dúvida de eficácia com demonstração imediata; cobrar implementação mais mensalidade; módulos pequenos e separáveis; pedir 5 indicações a cada cliente satisfeito; vender resultado e não hora; calcular o custo de API antes de abrir um produto (o palestrante contou um prejuízo de R$ 8 mil).
- **Mensageria (live):** API não oficial de WhatsApp traz risco real de banimento; mensagem de utilidade é mais barata que a de marketing, mas só como resposta a uma ação do usuário e sem texto promocional.

## O que fica de fora, e por quê

- A agência de tráfego "100% automática" com Meta Ads MCP: promessa do vendedor, sem fonte, e opera conta de anúncio sem aprovação humana.
- Hospedagem em Cloudflare ou Vercel e a trilha de Micro SaaS: fora do escopo atual.

## Cuidados

- Duvidoso, do palestrante: "o Meta Ads MCP só funciona pelo Claude Desktop por regra de CORS" e "a Meta permite só 2 mensagens de marketing por número ao dia". Não verifiquei.
- Classificar mensagem promocional como utilidade viola a política da Meta e pode gerar bloqueio.
- Uma live cita nomes de participantes; não copiei nenhum para estas notas.
- Nunca executar o `guia-mcp.zip` nem os arquivos do Drive sem ler antes.

## Lacunas

- Li com atenção as apostilas de skills e hooks. As de agents, settings e spec-driven li o começo e os títulos. As de MCP, CLAUDE.md, modelos, comandos e setup só pela contagem de palavras.
- Lives e Imersão: só o resumo automático.

## Onde estão os arquivos

- Zip original: `~/Downloads/Claude_Code_Architect_Bruno_Bracaioli-001.zip.001`
- Material extraído: `material/` (só no Mac, fora do git)
- Notas: não há; o conteúdo útil está nesta ficha.
