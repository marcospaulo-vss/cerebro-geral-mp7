---
name: teste-antes-de-disparo
description: "Todo disparo agendado (API, grupo) manda teste 5 min antes (desde 09/11) para o número de teste de final 1203, que também recebe junto com a base"
metadata:
  node_type: memory
  type: feedback
  originSessionId: 1e63416a-9e5b-4883-b2bc-0d8bf24eb1ec
  modified: 2026-10-21T22:15:28.990Z
---

Antes de todo disparo agendado (ex.: o "ao vivo" das 19h30), mandar a peça exata (template, arte e link) de 15 a 10 minutos antes para o número de teste de final 1203 (o número completo está nos scripts de envio do scratchpad, não neste arquivo), dos dois remetentes quando houver dois.

**Why:** o Marcos Paulo quer testar no celular antes de cada envio (pedido em 21/10/2026, dia da live do ATM).
**How to apply:** ao agendar, já programar o teste junto; avisar no chat quando o teste sair. Ver [[fluxo-revisao-api-infobip]].

**Atualização de 09/11/2026 (PB):** o Marcos Paulo pediu o teste **5 minutos antes** de cada disparo ("na verdade 5 minutos antes de cada disparo"), e que o 1203 também receba junto com a base no horário. Vale a partir de agora no lugar dos 15 a 10 min.

**18/11/2026:** "aceito" pela Infobip não quer dizer entregue. O "é hoje" do PB saiu para 9.226 contatos e todos foram recusados na entrega (EC_INVALID_TEMPLATE_ARGS: o template tinha um botão de resposta rápida "Sair" sem parâmetro). O teste também tinha falhado, mas eu só conferi o aceite. Regra: depois do teste, ler `/whatsapp/2/logs?bulkId=teste-…` e só liberar a base com DELIVERED ou SEEN. Template com variável e botão precisa de parâmetro para cada botão.
