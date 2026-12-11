---
name: planilha-grupo-ordem
description: Aba GRUPO da planilha de mensageria - sem linhas CANCELADO, e em cada CPL/etapa primeiro os grupos atuais (VIP e GERAL) por horário e depois os grupos antigos embaixo
metadata:
  type: feedback
---

Na aba GRUPO (e no mesmo espírito nas outras abas de canal), cada seção de etapa (CPL 1, CPL 2, CPL 3...) fica assim:
1. Primeiro as peças dos **grupos atuais** (VIP e GERAL), em ordem de horário.
2. Embaixo, as peças dos **grupos antigos**, também por horário.
3. **Sem linhas CANCELADO**: peça cancelada que não saiu é removida da planilha (não fica marcada).
4. Peça que já saiu fica ENVIADO, nunca AGENDADO depois do horário.

**Why:** em 11/11/2026 ele mandou print da aba GRUPO: "essa planilha não está boa... remova todos os cancelados... dentro dos CPLs, primeiro os grupos atuais, os grupos antigos lá embaixo".

**How to apply:** ao criar linha nova, inserir na posição certa da seção (atuais antes dos antigos, por horário); ao cancelar uma peça, remover a linha (cópia da aba antes de mexer em lote). Reordenar com moveDimension do conector Sheets, que mantém fórmulas e formatação. Ver [[planilha-mensageria-padrao]] e [[pb-grupos-antigos-espelham]].
