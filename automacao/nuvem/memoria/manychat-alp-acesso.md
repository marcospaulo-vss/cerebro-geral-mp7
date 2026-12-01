---
name: manychat-alp-acesso
description: ManyChat do ALP — chave em ~/.config/manychat/api_key_alp (conta "Alessandro Lima", Pro); o MCP manychat-mp7 é a conta do Marcio
metadata:
  type: reference
---

Chave da API do ManyChat do ALP em `~/.config/manychat/api_key_alp` (600, fora do repo), testada em 13/11/2026: conta "Alessandro Lima" (Pro, fuso America/Sao_Paulo), 31 fluxos e 85 tags do ciclo de maio/2026 (F1 Captação Isca Digital, F2 Recuperação Fora do Grupo, F00 Formulário…). O MCP `manychat-mp7` é da conta do Prof. Marcio: para o ALP usar a REST `https://api.manychat.com/fb/...` com Bearer. Envio só com ordem, como em [[manychat-acesso]]. A API não cria fluxos; o fluxo e o template se montam no painel. Ver [[sendflow-alp-acesso]] e [[activecampaign-alp-acesso]].

**Achar contato de WhatsApp (13/11/2026):** a conta não tem permissão para gravar `phone`/`email` no createSubscriber (aviso "Permission denied to import phone, email"), só `whatsapp_phone`; `findBySystemField` só aceita phone/email e não acha esses contatos. Solução: gravar o telefone sem "+" no campo personalizado `phone` (id 14492645) com `setCustomField` e buscar com `findByCustomField`. createSubscriber de WhatsApp que já existe volta 400 "This WhatsApp ID already exists".
