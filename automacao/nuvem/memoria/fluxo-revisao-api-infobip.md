---
name: fluxo-revisao-api-infobip
description: "Antes de subir template de API na Infobip, mandar no chat o link direto da imagem e as copies do dia para o Marcos Paulo aprovar"
metadata:
  node_type: memory
  type: feedback
  originSessionId: 846125e2-7a98-43ba-8678-7deb073809e7
  modified: 2026-10-20T14:31:37.971Z
---

Toda comunicação de API do dia passa por revisão no chat antes de subir na Infobip: mando o link direto de cada imagem (raw, abre na própria imagem) e as copies que precisam ser lançadas naquele dia. Só depois do "aprovado" eu crio os templates na Infobip (número 5211, Prof. Marcio, prefixo hm21_ na ação da live 21/10).

**Why:** pedido dele em 20/10/2026; quer revisar comigo antes de qualquer coisa ir para a Meta.
**How to apply:** no começo do dia, liste só as peças daquele dia (não as de amanhã), com links raw do gist e os textos u1/u2/u3. Não submeter nada sem o ok. Depois de cada disparo, rodar a skill `registro-disparo-api` (planilha de controle do evento, inclusive custo). A Infobip cobra **por envio**: custo = enviados × R$ 0,08 (Utility) ou R$ 0,49 (Marketing), conferido pelo saldo antes e depois. A planilha muda por evento. Leads que chegam desses envios: [[planilha-leads-atm-marcio]].
