---
name: doc-padrao-previa-arte-copy
description: Todo doc de peça (API, grupo, e-mail) sai no padrão título + ficha + prévia + arte + copy; nunca texto puro
metadata:
  type: feedback
---

Todo Google Doc de peça de mensageria sai no padrão: **título, ficha** (dia, hora, canal/conta, link rastreado, arte, pedido de engajamento, status), **prévia de como o lead recebe** (balão do WhatsApp, mensagem no grupo ou e-mail aberto), **arte do envio** (imagem + link do Drive) e **copy**. Um doc por linha da planilha, link na coluna COPY.

**Why:** em 10/11/2026 uma sessão paralela trocou os docs do CPL 2 por texto puro e o Marcos Paulo reclamou: "não está padrão como te peço, com prévia, arte e copy... organize da forma que sempre organizamos".
**How to apply:** usar `pecas/fonte/docs-cpl2-padrao.py` (pb-2026-11) como molde (gera-previa.js + corta-previa.swift + doc_html). Emoji de 4 bytes vai como imagem Twemoji, porque a conversão do Drive estraga. Versões antigas para APAGAR. Ligado a [[regua-no-drive-para-revisao]] e [[copy-link-sempre-drive]].

**Mudou em 25/11/2026 (seminário da Elaine):** sem ficha, sem tema e sem cuidados. Fica: título, link, **prévia visual** (e-mail em HTML, balão do WhatsApp da API, mensagem no grupo, SMS, ligação), arte, copy, gancho do roteiro e modelo de setembro. Molde: `sem-07-2026-12/pecas/fonte/previas.py` + edição no mesmo documento por insertInlineImage ([[google-docs-editar-no-mesmo-arquivo]]).
