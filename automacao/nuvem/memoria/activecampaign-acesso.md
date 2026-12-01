---
name: activecampaign-acesso
description: Como acessar o ActiveCampaign da conta drmarciosa79109 (API REST e MCP oficial)
metadata:
  node_type: memory
  type: reference
  originSessionId: 846125e2-7a98-43ba-8678-7deb073809e7
  modified: 2026-10-20T14:22:46.910Z
---

Conta ActiveCampaign drmarciosa79109 (usuário marcospaulo). Desde 20/10/2026:
- API REST: base em ~/.config/activecampaign/base_url, chave em ~/.config/activecampaign/api_key (fora do repo). Cabeçalho `Api-Token`. Testada: 176 listas, 1.763 campanhas, 289 automações.
- MCP oficial: servidor `activecampaign` no escopo de usuário (https://drmarciosa79109.activehosted.com/api/agents/mcp/http). Autentica por OAuth (a chave não serve). Conectado em 20/10/2026. ~360 ferramentas (prefixo mcp__activecampaign__): 70 principais (campanhas: edit/copy/generate_campaign, run_campaign_performance_report; automações: generate_automation, edit_automation, add_contact_to_automation) e ~290 `catalog_` (create-campaign, create-a-new-message, createBroadcast, send-a-campaign-test, send-a-whatsapp-template-message, list-whatsapp-templates).
- Fuso: a tela mostra Chicago (Brasília = Chicago + 2h), mas no `campaign_create` da API v1 o `sdate` é lido em horário de BRASÍLIA (conferido 20/10/2026: 16:00 enviado virou 14:00-05:00). Sempre ler a campanha de volta e conferir o sdate. Criar e agendar: v1 message_add + campaign_create (status 1); teste: v1 campaign_send action=test; preheader: v3 PUT messages/{id}. Status 7 = aguardando aprovação da AC, sai assim que aprovar.
Os leads de e-mail chegam em [[planilha-leads-atm-marcio]].
