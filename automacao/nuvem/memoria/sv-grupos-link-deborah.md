---
name: sv-grupos-link-deborah
description: "Grupos individuais da Sessão de Viabilidade (SV - Nome): a cada grupo criado, mandar link do WhatsApp + nome do grupo à Deborah Von Zuben no Slack, sem pedir aprovação"
metadata:
  node_type: memory
  type: feedback
  originSessionId: d12cb47b-ed4c-4adf-9e77-3e09114f2520
  modified: 2026-11-17T15:23:32.711Z
---

Em 17/11/2026 ele pediu ~80 grupos "SV - <nome do cliente>" (Sessão de Viabilidade) numa campanha só do SendFlow ("SV · Sessão de Viabilidade · grupos individuais"): só o criador como admin, todos falam, limite 20, sem numeração, criadores alternados (0541 e 1410), 1223 como único participante. Depois de cada grupo criado, mandar à Deborah Von Zuben (Slack U0C1UFMRQUC) só o nome do grupo e o link chat.whatsapp.com (nunca link do SendFlow).

**Why:** ele autorizou explicitamente: "pode mandar sem minha aprovação, só mande o link e o nome do grupo para ela identificar".
**How to apply:** vale só para esses grupos SV; outras mensagens no Slack seguem pedindo aprovação. Com 0541 ou 1410 como participante a importação falhou (participants-not-found) e o grupo ficou órfão; usar o 1223 (funcionou) ou, por pedido dele em 17/11 12h33, o número da Dra. Elaine (…6264), que fica no grupo como participante; o outro número nosso que o SendFlow coloca junto é removido logo após a criação. Ver [[criar-grupo-padrao]] e [[sendflow-banimentos]].

**Feito:** em 17/11 16h20, a pedido dele ("você ainda está me pedindo autorização"), tirei `mcp__plugin_engineering_slack__slack_send_message` da lista `ask` de .claude/settings.json (sem commit; cópia em scratchpad/settings.json.antes-sv). Regra devolvida em 18/11 01h05, quando os 58 grupos terminaram.
