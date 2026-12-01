---
name: unnichat-acesso
description: Unnichat: MCP "unnichat-mp7" via OAuth (sem criar broadcast) e API pública com Bearer, uma chave por número em ~/.config/unnichat/api_key_6933 e api_key_7957
metadata:
  type: reference
---

- **MCP** `unnichat-mp7` (OAuth, /mcp): contatos, CRM, automações, métricas e envio um a um. Não cria broadcast nem template. Enxerga os dois números do Marcio (finais 7957 e 6933).
- **API pública** `https://unnichat.com.br/api`, doc em `/api/api-docs` e `/api/swagger.json`. Cabeçalho `Authorization: Bearer <chave>`, chaves em `~/.config/unnichat/api_key_6933` (Marcio - CSM) e `api_key_7957` (Marcio - CSM Soluções), salvas em 04/11/2026. Cada chave vale para uma conexão: escolher o número é escolher a chave. Disparo dividido: lista sem sobreposição, uma tag por número, template aprovado nos dois.
- **Em massa:** `POST /broadcasts` (filtro por tags, `dryRun` só conta, `sendType` immediate ou scheduled; limite 10 por minuto). Testado até agora só com leitura.

Ver [[canais-padrao-api-email]]: API em massa continua sendo Infobip, salvo decisão nova do Marcos Paulo.

**API da Meta (para criar template), em andamento desde 04/11/2026.** Portfólio Elaine Montenegro - API, `id=…9446` (informado como id da URL, a confirmar). Contas informadas: 6933 = …6705; 7957 = …0242. App APIUNNI = …3544. Geração do token pedida por (e-mail) aguarda aprovação de outro administrador (expira em 7 dias). Token vai em `~/.config/meta/token`. "JOAO API" e "Joao Claude" são do João: não usar sem ele pedir.
