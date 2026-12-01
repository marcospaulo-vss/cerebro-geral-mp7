---
name: activecampaign-fuso-brasilia
description: Agendar campanha no AC: sdate é no horário de Brasília, não de Chicago; conferir status 1 logo depois
metadata:
  type: feedback
---

A conta do ActiveCampaign interpreta o `sdate` do campaign_create no horário de Brasília. Em 16/11/2026 usei "16:00" achando que era Chicago (19h de Brasília) e a campanha UL-EMAIL-01 do PB entrou em envio às 17h28 para a lista 603 (19 mil). Parei com status 4 antes de sair qualquer e-mail.

**Why:** horário no passado dispara na hora, para a base inteira.

**How to apply:** passar o horário de Brasília; logo depois de criar, ler `/api/3/campaigns/<id>` e conferir status 1 (agendada) e o sdate em -06:00 = Brasília -3h. Status 2 = enviando: parar na hora com campaign_status 4. Teste agendado: lista 728 `[pb-2026-11] TESTE`. Ver [[canais-padrao-api-email]].
