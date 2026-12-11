---
name: sendflow-nao-consultar-em-laco
description: "nunca consultar a SendAPI em laço (get-action de várias ações por minuto): bloqueia a chave por até 24 h e trava toda a operação de grupos"
metadata:
  node_type: memory
  type: feedback
  originSessionId: 3b89a4a6-f62b-4782-9001-3f9269b3690d
  modified: 2026-11-16T18:30:02.511Z
---

Em 16/11/2026 um script meu consultou 11 ações a cada 60 s; a SendAPI bloqueou a chave do Marcio (api-key-blocked, retryAfter ~24 h) logo depois de criar os envios da GA-1, e ficou impossível conferir o teste e os envios. Antes disso, no mesmo dia, outro bloqueio de algumas horas.

De novo às ~14h57 de 16/11: 23 diagnósticos de admin (8 s entre eles) + 9 leituras de /releases/{id}/groups em 5 min → bloqueio de 30 min; uma única chamada feita ainda bloqueado subiu para 1 h. Pode haver outra sessão usando a mesma chave.

**Why:** o limite é 1 consulta por ação a cada 60 s e 120 por hora por usuário; rate-limit repetido vira bloqueio da chave. Sem a chave não dá para enviar, conferir nem agendar nada nos grupos.
**How to apply:** depois de criar envios, conferir no máximo 1 ou 2 ações de amostra, com 5 min ou mais entre consultas; nunca rodar acompanhamento em laço; no máximo ~15 chamadas por hora somando tudo; bloqueado, não chamar nada até passar o retryAfter (cada chamada renova o bloqueio); lista de admins de /releases/{id}/groups é a configurada, não a real; preferir list-actions (1 chamada para várias) ou o sendhook. Ver [[sendflow-envio-seguro]] e [[sendflow-banimentos]].

**17/11:** pela chave REST, diagnóstico junto com outra rotina deu rate-limit (60 s) em ~17 chamadas; o conector MCP `sendflow` conta à parte e fez 16 diagnósticos seguidos sem limite. Pela REST, mandar `User-Agent` (sem ele o Cloudflare devolve 403 "error code: 1010", que não é rate-limit).

**25/11:** li `/releases/{id}/groups` de várias campanhas a cada 6 s pela REST e bloqueei a chave por 24 h (3ª vez). `/releases/{id}/groups` aguenta umas 2 leituras por minuto; 1 limite recebido = parar na hora, sem nova tentativa; ao montar fila nova, antes perguntar ou usar o que já está lido.
