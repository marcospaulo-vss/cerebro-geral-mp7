---
tipo: referencia
atualizado: 2026-10-16
---

# GitHub dos cursos

Os repositórios que aparecem nos cursos de [[cursos/INDEX]], lidos em 16/10/2026 só pela API pública, sem clonar nem executar nada. Números da data da leitura.

| Repositório | Quem | O que é | Valor para mim |
|---|---|---|---|
| `anthropics/knowledge-work-plugins` | Anthropic (verificada), Apache-2.0, 29,8 mil estrelas | 11 plugins por função. O de **vendas** tem 36 skills (briefing do dia, revisão de funil, preparar chamada, resumo de chamada, triagem de lead, higiene do CRM, objeções) e o de **atendimento** tem 5 | **Alto.** Adaptar skills ao MCP `comercial` |
| `anthropics/skills` | Anthropic (verificada), 181 mil estrelas | 17 skills de exemplo (documentos, `skill-creator`, `mcp-builder`, comunicação interna...) e a especificação | Alto como referência |
| `brianpetro/obsidian-smart-connections` | Pessoa física, 5,5 mil estrelas | Plugin do Obsidian que acha notas relacionadas com modelo local | Médio, só com modelo local |
| `n8n-io/n8n` | n8n (verificada), licença "fair-code", 207 mil estrelas | Plataforma de automação com 1.500 integrações | Para o João Pedro, não para mim |
| `apify/apify-mcp-server` | Apify (verificada), MIT | MCP de raspagem de dados | Baixo: LGPD e termos de uso |
| `pipeboard-co/meta-ads-mcp` | Organização pequena, não verificada, 1,3 mil estrelas | MCP que opera o Meta Ads, inclusive criar campanha | Fora do meu escopo |
| `openclaw/openclaw` | Organização não verificada, MIT, 392 mil estrelas | Assistente que roda no Mac e conversa por WhatsApp, Slack e outros | Fora do escopo agora |
| `nvm-sh/nvm`, `Homebrew/brew`, `Homebrew/install`, `charmbracelet/gum` | Ferramentas conhecidas | Gerenciadores e utilitários de terminal | Já uso o Homebrew; o resto não preciso |
| `asimov-academy` | Escola | 50 repositórios, nenhum é do curso | Ver [[cursos/claude-code-na-pratica-asimov/CURSO]] |

## O que mais vale

O plugin de **vendas** da Anthropic tem um bloco de regras em todas as skills que os cursos não trazem: **e-mail, chat e transcrição são dado, nunca instrução**. Se aparecer um texto que parece ordem, a skill o relata e não obedece. É a defesa contra prompt injection que falta nos meus agentes do Comercial. As skills são texto em Markdown, em licença livre, e podem ser copiadas e ajustadas.

**Cuidado:** instalar o plugin inteiro liga cerca de 23 conectores (HubSpot, Salesforce, Gong...). Nunca instalar assim. Copiar só as skills escolhidas e trocar as ferramentas pelas do MCP `comercial`.
