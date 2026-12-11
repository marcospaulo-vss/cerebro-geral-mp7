---
name: infobip-preco-medido
description: "Preço real da Infobip por mensagem (16/11/2026): Utilidade R$ 0,08, Marketing R$ 0,47, resposta na janela R$ 0,051, não entregue R$ 0; ler em /whatsapp/2/logs (campo price)"
metadata:
  node_type: memory
  type: project
  originSessionId: 3b89a4a6-f62b-4782-9001-3f9269b3690d
  modified: 2026-11-16T13:51:58.500Z
---

Desde 16/11/2026 o preço sai direto do log: `GET /whatsapp/2/logs` traz `price.pricePerMessage` por mensagem (guarda só ~48 h, igual ao `/messages-api/1/logs`).
Medido em 16/11 nos remetentes 7946 e 2976: template Utilidade entregue R$ 0,08; template Marketing entregue R$ 0,47; mensagem de sessão (resposta dentro da janela de 24 h, sem bulkId) R$ 0,051; não entregue R$ 0.

Antes (05/11) o custo era estimado pela queda de saldo: R$ 0,0816 por entregue. Saldo dividido entre 2976, 7946 e outros remetentes da conta.

**Why:** em 16/11 ele pediu para revisar os custos do Meteórico M1; os logs de 11 a 13/11 já tinham sumido e só deu para recalcular com o preço medido.
**How to apply:** custo real = entregues × preço da categoria (CONFIG da planilha do evento: HT33 em CONFIG!B15, PB em CONFIG!B32). Para medir entregues, ler o log em até 48 h depois do envio ou ter painel do número no n8n. Relacionado: [[pb-fatos-do-projeto]], [[metrificar-sempre-painel]].
