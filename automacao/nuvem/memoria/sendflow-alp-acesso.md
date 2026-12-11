---
name: sendflow-alp-acesso
description: SendFlow do ALP — chave própria em ~/.config/sendflow/api_key_alp (diferente da do Marcio/PB); REST testada em 12/11/2026
metadata:
  node_type: memory
  type: reference
  originSessionId: 7d82096f-5d3b-4381-aa68-90951c51b956
  modified: 2026-11-12T19:53:06.205Z
---

Chave da API do SendFlow do ALP (Alessandro Lima Pires) em `~/.config/sendflow/api_key_alp` (600, fora do repo). É outra conta: a `api_key` da mesma pasta é a do Marcio/PB, nunca usar uma no lugar da outra. Testada em 12/11/2026: `/sendapi/rate-limit/status` deu 200, sem bloqueio. O MCP `sendflow` atual está autenticado na conta do Marcio, não na do ALP; para o ALP usar a REST com essa chave. Contas em 13/11: DISPARO 2 (8317, Business), DISPARO 3 (2229), Disparo 1 (4141), todas conectadas; campanha do evento de dezembro `[JRP] Dezembro`. Mesmos limites e regras de [[sendflow-acesso]] e [[sendflow-envio-seguro]]. Ver [[activecampaign-alp-acesso]] e [[alp-persona]].
