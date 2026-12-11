---
name: status-envio-na-hora
description: "REGRA PRINCIPAL, todos os projetos: toda ação de envio (agendar, testar, enviar, cancelar, não saiu) atualiza a planilha de mensageria na hora, antes de responder"
metadata:
  node_type: memory
  type: feedback
  originSessionId: 8ae6de9c-7c6e-401d-8f04-f02e55c60763
  modified: 2026-11-18T14:45:22.685Z
---

Toda ação de mensageria, em qualquer projeto e canal, atualiza a planilha de mensageria do evento **no mesmo momento**: AGENDADO (dia/hora), TESTE OK, ENVIADO (horário real, aceitos), CANCELADO ou NÃO ENVIADO com o motivo. Também o notas.md. Na resposta, dizer aba e linha atualizadas.

**Why:** 18/11/2026, ele: "o meu maior gargalo é saber se a mensagem saiu ou não e eu só consigo identificar se você atualizar na planilha assim que uma ação é feita". No mesmo dia a M2-API-2 de 17/11 ficou como AGENDADO na planilha depois de enviada, e a M2-API-3 (não saiu, Marketing) ficou PROGRAMADO.

**How to apply:** depois de cada envio/agendamento/cancelamento, gravar a linha antes de qualquer outra coisa; quando algo não sai, gravar NÃO ENVIADO. Regra também no CLAUDE.md do perfil (todos os projetos) e gatilho `hooks/status-envio-planilha.js` do perfil (PostToolUse em Bash e MCPs de envio; fonte em automacao/hooks/ do cérebro). Vale até existir painel em tempo real. Ver [[planilha-sempre-atualizada]] e [[gatilho-envio-automatico]].
