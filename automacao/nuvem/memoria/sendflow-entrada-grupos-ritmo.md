---
name: sendflow-entrada-grupos-ritmo
description: "Entrar números em muitos grupos do SendFlow — limite do WhatsApp (~10-15 campanhas/número/dia), como ler o resultado e pausar"
metadata:
  node_type: memory
  type: project
  originSessionId: cb2a4fdb-2b70-4cf9-ae13-81b341412aba
  modified: 2026-11-27T13:46:29.309Z
---

Observado em 25 e 26/11/2026 ao entrar 1832, 1223, 6247, 6536 e 6933 em ~70 campanhas:

- Cada número aguenta cerca de 10 a 15 campanhas por dia com `join-groups-action`; depois o WhatsApp devolve `rate-overlimit` (429). Primeiro 429: pausar o número 1 h. Segundo 429 no mesmo dia: parar o número até o dia seguinte.
- Máximo 2 campanhas por número ao mesmo tempo (3–4 já deu 429 e queda de conexão).
- A ação raiz `joinGroup` com "sucesso" só cria a filha `payloadSharing`, que faz as entradas aos poucos (o SendFlow espaça 1 a 20 min). Acompanhar com `list-actions accountId processed=false`; o resultado real está na filha (`get-action`). "Essa conta já está no grupo" = já era membro; "gone" (410) = link inválido no último grupo.
- Não cancelar no meio: o SendFlow repassa o resto a outra conta da campanha.
- Antes de pôr entradas num número, ver se ele tem envios agendados/rodando (outra sessão usa o 1223 para envios do PB); entrada pendente atrasa envio.

- 27/11 08h08: 6933 (Business, recém-conectado) banido na manhã seguinte a ~20 campanhas e 2 avisos 429 em 26/11, sem nada rodando na hora. O ritmo de 26/11 (até 2º 429) é demais para número novo: depois do 1º 429 do dia, parar o número até o dia seguinte.

**Why:** pedido "rápido" virou 429 em todos os números e o 6536 caiu em 25/11; parar tudo cedo demais também irritou ("PQ NAO AGORA?").
**How to apply:** fila por número, 2 por vez, pausa de 1 h no primeiro 429, para no segundo; explicar isso ao usuário logo no início. Ver [[sendflow-nao-consultar-em-laco]] e [[sendflow-banimentos]].
