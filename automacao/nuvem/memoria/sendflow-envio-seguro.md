---
name: sendflow-envio-seguro
description: "Envio de grupo pelo SendFlow sempre \"seguro\" — teste num grupo, velocidade lenta com intervalo, marcar todos só se pedido, conta indicada"
metadata:
  node_type: memory
  type: feedback
  originSessionId: 0d1811c5-63ad-430c-b835-85319d059902
  modified: 2026-11-18T13:42:40.401Z
---

Todo envio de grupo pelo SendFlow (API `actions/send-messages`) sai em modo seguro:
1. Só pela conta que o Marcos Paulo indicar (`accountsFrom: "accounts"`), nunca todas as contas da campanha.
2. Teste antes num grupo só (`to.type: "groups"` com um GID), conferir, depois o resto.
3. `options.shippingSpeed: "slow"` ou `custom` com intervalo entre grupos (ex.: 40 a 90 s) e pacotes pequenos; nunca deixar a velocidade no padrão.
4. `mentionAllParticipants` só quando ele pedir.
5. Antes de mandar, listar as ações da campanha (`/actions?releaseId=`) para não duplicar o que ele já enviou à mão.

**Why:** em 27/10/2026 mandei o GA-RM1 para 120 grupos antigos sem velocidade definida, sem teste e marcando todos; ele perguntou "você enviou de forma segura?" e pediu "envie de forma segura".

**Ações em lote sem velocidade (troca de nome, foto, descrição), 10/11/2026:** ele pediu "de forma segura" depois que agendei a troca de nome em bloco. `update-group-subject-action` não tem velocidade: dividir em lotes de 7 a 8 grupos (`groupIds`), um único número por lote, alternando os números admins, um lote por minuto. O SendFlow mantém o #número de cada grupo sozinho.

**Repetido em 17/11/2026 (PB):** agendei a régua do dia com `accountsFrom: "release"` (7 contas na campanha); ele cobrou "é para mandar de forma segura". Cancelei antes de sair e refiz só pelo 0541 com custom 40–90 s, pacotes de 10, 2–4 min entre pacotes. O padrão seguro do PB é esse; perguntar o número se ele não disser.

**18/11/2026 (PB):** o 1223 e o 6933 aparecem como admin no SendFlow, mas não estão nos grupos: tudo que foi por eles deu "forbidden". Ele mandou usar o 0541, o 3994 e o 5975, e nunca o 2536. Existem duas contas 5975: no PB é a GzIx…, nos grupos antigos é a dv3a…. Depois de criar a ação, conferir com uma consulta se não voltou forbidden.

**How to apply:** em qualquer script de grupo (ex.: `grupo_v3.py`, `ga_rm1.py` no scratchpad), conferir os 5 itens antes do POST. **Limite da chave:** em 28/10/2026 a chave foi bloqueada por 24 h (`api-key-blocked`, retryAfterMs 86400000) depois de vários scripts meus repetindo chamadas a cada 403. Regra: no máximo ~1 chamada a cada 20–30 s, ler o corpo do 403 e parar na hora se vier `api-key-blocked`, nunca laço de retry. Plano B: MCP `sendflow` por OAuth (`mcp__sendflow__authenticate`). A API pede `User-Agent` (sem ele dá Cloudflare 1010) e limita chamadas seguidas (403: esperar ~20 s). Ver [[sendflow-acesso]] e [[atm-elaine-numero-envio]].

**29/10/2026:** bloqueio de 1 h às 15h49 (dois POSTs de teste em menos de 1 min + 4 GETs nos 15 min anteriores). A primeira chamada às 16h52, 3 min depois do prazo, voltou com bloqueio de **2 h** (`retryAfterMs` 7200000): o bloqueio parece dobrar a cada tentativa. Regra nova: depois de um `api-key-blocked`, só chamar de novo com folga de 30 min além do `retryAfterMs`, e no máximo uma chamada a cada 5 min no dia. Para acompanhar em tempo real, preferir o conector do claude.ai (pede a chave delegada no painel) ou o painel do SendFlow.

**Incidente de 09/11/2026 (PB):** pausei (`pause-actions`) ações agendadas para mais tarde e depois retomei (`resume-actions`). O SendFlow **disparou todas as retomadas na hora**, sem esperar o horário de cada uma: os grupos receberam de uma vez o 10 em 10 de 20h a 21h20, o "ainda dá tempo" e o "obrigado por hoje" (live encerrada) no meio da live. Tive de apagar 22 envios com `delete-action-messages`. Regra: **nunca usar resume em ação agendada para o futuro**. Para "pausar e depois continuar", cancelar (`cancel-actions`) e criar de novo com o `scheduledTo` certo. Antes de qualquer resume, conferir que o horário da ação já passou.
Depois de um disparo errado, apagar as mensagens não basta: cada ação em grupo cria subações por grupo (`payloadSharing`) que continuam entregando por vários minutos. Primeiro `cancel-actions` na ação-mãe e nas subações (`list-actions` com `scheduled: true`), depois `delete-action-messages`.
