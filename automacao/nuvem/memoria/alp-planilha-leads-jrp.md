---
name: alp-planilha-leads-jrp
description: "Planilha de leads da JRP dez/2026 do ALP (Google Sheets 1A54PN3_...): abas Dashboard, Geral, MQL; sem cruzamento com o grupo"
metadata:
  node_type: memory
  type: reference
  originSessionId: 7d82096f-5d3b-4381-aa68-90951c51b956
  modified: 2026-11-26T19:05:43.920Z
---

Planilha de leads da Jornada (ALP, 07 a 09/12/2026), enviada pelo MP em 26/11: https://docs.google.com/spreadsheets/d/1A54PN3_uyKF0oiu7ykxfoJEx04lFH90FeuQZCFvnXXo

- **Geral:** um lead por linha, sem cabeçalho na linha 1. Colunas A–N: data, nome, e-mail, telefone (55…), faixa de patrimônio, MQL sim/não, utm_source, campaign, adset, ad, content, página (alimapires.com.br/bl2/), data de envio ao AC, status AC ("ok").
- **MQL:** as mesmas colunas, filtradas a partir de R$ 1 milhão.
- **Dashboard:** atualiza sozinho com base na Geral (totais, leads por dia, faixa de patrimônio, origem, falhas no Active).
- Não tem coluna de grupo: o cruzamento com o SendFlow precisa ser criado.

Ler pela ponte (planilhas-mp7). Antes de gravar, pedir ok, porque a planilha é da operação. Ver [[alp-persona]] e [[sendflow-alp-acesso]].
