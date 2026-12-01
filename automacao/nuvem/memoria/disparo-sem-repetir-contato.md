---
name: disparo-sem-repetir-contato
description: Nunca repetir envio ao mesmo contato em retomadas de disparo; marcar o número de entrada e não reenviar lote no laço
metadata:
  node_type: memory
  type: feedback
  originSessionId: 6b04bd33-2717-4ebd-b917-dd7a1f2d533d
  modified: 2026-11-09T19:53:28.454Z
---

Em todo disparo por API, cada contato recebe a mensagem uma vez só. O script marca como enviado o número que eu mando (não o que a Infobip devolve normalizado) e marca também os recusados. Erro 500 da Infobip: tenta o lote no máximo 3 vezes e depois o dá como perdido, sem laço de retomadas.

**Why:** em 09/11/2026 (live 0911) um contato da L2 recebeu o lembrete 28 vezes: a Infobip devolvia o número com o 9 a mais, o hash não batia e cada retomada reenviava. Marcos Paulo: "você nunca mais pode fazer isso, tá gastando".

**How to apply:** antes de rodar retomadas, conferir no arquivo de enviados se algum hash se repete; usar o modelo dispara_seg1819.py (zip(lote, messages)). Ver [[teste-antes-de-disparo]] e [[live-0911-todos-os-22-mil]].
