---
name: metrificar-sempre-painel
description: "Toda mensageria tem painel de métricas automático (n8n → aba PAINEL da planilha via IMPORTDATA), sem gastar token"
metadata:
  node_type: memory
  type: feedback
  originSessionId: d3817feb-e33f-4ecb-8e6a-f9086aec62c2
  modified: 2026-10-22T15:43:29.943Z
---

O Marcos Paulo quer tudo sempre metrificado, numa aba PAINEL da planilha de mensageria do evento, atualizada sozinha (~1h) sem gastar token.

**Why:** pedido em 22/10/2026 no ATM 2 da Dra. Elaine ("sempre metrifique... veja uma forma que não gaste token").
**How to apply:** padrão montado no ATM 2: fluxo n8n agendado lê o log da Infobip do número e grava por disparo (bulkId) numa Data Table; um webhook GET devolve CSV e a aba PAINEL usa `=IMPORTDATA(url)`. Todo disparo sai com `bulkId` = nome do disparo. Custo de referência dele: R$ 0,05 por toque, e o template tem que ser Utilidade. Ver [[teste-antes-de-disparo]] e [[canais-padrao-api-email]].
