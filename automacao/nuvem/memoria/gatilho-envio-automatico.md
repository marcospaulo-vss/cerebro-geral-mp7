---
name: gatilho-envio-automatico
description: Marcos Paulo quer gatilho em todo envio (API, grupo, e-mail, SMS, ligação) que confere e sobe planilha, Drive e GitHub, exige link rastreado e avisa no WhatsApp só se houver problema
metadata:
  type: feedback
---

Todo envio, em qualquer canal (API, grupo, e-mail, SMS, ligação), deve ativar um gatilho que sobe a peça para a planilha, o Drive e o GitHub, conferindo antes se já está lá; confere o link rastreado e o que mais a peça precisa, e avisa o Marcos Paulo no WhatsApp só se houver problema (mudança de 06/11/2026, [[avisos-whatsapp-so-urgente]]).

**Why:** pedido dele em 05/11/2026: "quero sempre um gatilho... se já tiver conferir antes... sempre ter link traqueado... e sempre eu ser avisado no WhatsApp".

**How to apply:** enquanto o gatilho não estiver construído, fazer isso à mão em cada envio. Ver [[planilha-sempre-atualizada]], [[cliques-switchy-n8n]] e [[metrificar-sempre-painel]].

**09/11/2026:** existe o hook `.claude/hooks/envio-planilha.js` (PostToolUse em Bash e nos MCPs de SendFlow, ActiveCampaign e Unnichat). Depois de todo envio ou agendamento (`envia-*.py --envio`, `agenda-*.py`, chamada direta à Infobip, `send-*` do SendFlow, envio de campanha do AC, envio do Unnichat), ele manda atualizar na hora a planilha do evento, a aba NOTAS e o notas.md. Pedido do Marcos Paulo: "coloque um hook para sempre atualizar na planilha".
