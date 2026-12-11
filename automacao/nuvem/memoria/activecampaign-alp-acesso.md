---
name: activecampaign-alp-acesso
description: "AC do Alessandro Lima Pires (conta alp): MCP activecampaign-alp (OAuth) e chave REST em ~/.config/activecampaign/api_key_alp; nunca usar o activecampaign do Marcio para o ALP"
metadata:
  node_type: memory
  type: reference
  originSessionId: 47977dec-1218-4e0e-a8d3-b0677b730057
  modified: 2026-11-12T19:45:17.687Z
---

- MCP `activecampaign-alp` (user scope) → https://alp.activehosted.com/api/agents/mcp/http, autentica por OAuth em `/mcp` logado na conta do ALP.
- REST: chave em `~/.config/activecampaign/api_key_alp`, URL em `~/.config/activecampaign/api_url_alp` (https://alp.api-us1.com). Header `Api-Token`.
- O MCP `activecampaign` (sem sufixo) é da conta do Prof. Marcio: nunca usar para o ALP. Ver [[activecampaign-acesso]] e [[alp-persona]].
- Testado em 12/11/2026: usuário admin "ALESSANDRO LIMA PIRES", 905 contatos.
