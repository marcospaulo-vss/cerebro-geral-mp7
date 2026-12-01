---
name: grupo-acompanhar-sendflow
description: "Grupos do SendFlow o Marcos Paulo envia; eu não envio, só confiro no SendFlow o que saiu e atualizo a planilha"
metadata:
  node_type: memory
  type: feedback
  originSessionId: 57485846-74fb-4420-9678-d54f2f273c07
  modified: 2026-10-29T18:02:55.868Z
---

Nos grupos (SendFlow), quem envia é o Marcos Paulo. Eu não envio nem reagendo nada de grupo sem ele pedir. Meu papel é revisar no SendFlow o que de fato saiu (ações `sendMessages`, nome, foto, descrição; sucesso, cancelado, horário) e atualizar a aba GRUPO da planilha do evento: horário real, status (ENVIADA / CANCELADA) e observação com a fonte. Se aparecer uma ação travada ou agendada que ele já fez à mão, não deixo duplicar: aviso e paro.

**Why:** em 29/10/2026, quando a chave da API do SendFlow foi liberada: "Se ele enviar, você para... Não envia não. Só atualiza na planilha porque eu já enviei. Sempre revista, acompanha o que foi enviado e atualiza na planilha." Na primeira conferência, GA12 e GA13 de 28/10 estavam como ENVIADA na planilha, mas tinham sido cancelados no SendFlow.

**How to apply:** ao fim de cada bloco de envios do dia, ler `GET /actions?releaseId=<campanha>&rootOnly=true&includeMessages=true` (no máximo 1 chamada por minuto, ver [[sendflow-envio-seguro]]) e corrigir a planilha. Ver [[planilha-sempre-atualizada]].

**09/11/2026 (PB):** ele pediu para eu enviar e agendar os grupos do PB. Mensagens só pela conta Elaine 2 (final 3994), troca de nome só pela Elaine 1 (final 1203). Mensagens com intervalo seguro e o "ao vivo" rápido. Texto sempre do doc da coluna COPY. Isso vale quando ele pedir; sem pedido, continua a regra de só acompanhar.

**30/11/2026: substituída.** Agora eu envio os grupos do plano sem pedir ok, ver [[sendflow-envio-sem-aprovacao]].
