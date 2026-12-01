---
name: planilha-leads-atm-marcio
description: "Planilha de inscrição de leads da ação ATM Marcio (out/2026), onde caem os leads de API e de e-mail; acompanhar e puxar números quando pedido"
metadata:
  node_type: memory
  type: reference
  originSessionId: 846125e2-7a98-43ba-8678-7deb073809e7
  modified: 2026-10-20T13:10:56.312Z
---

Planilha "[atm-marcio-2026-10] LEADS": https://docs.google.com/spreadsheets/d/1PpkO1ee9HHMq9A6UyrTRN6KZb6Iofxe1bbuxQYD8nLs/edit (aba Leads, gid 487136883).
Colunas: data_hora, nome, email, telefone, utm_source, utm_medium, utm_campaign, utm_content, utm_term, pagina_origem, recebido_em. API chega como infobip/api; e-mail como ActiveCampaign/email com o nome da campanha em utm_campaign. Página: atm.holdingtotal.com.br.

Ele pediu (20/10/2026) que eu fique de olho nela para controle e para puxar dados rápido quando pedir. Ler pelo conector Google Sheets (get_values). Nunca copiar nome, telefone ou e-mail para arquivos do repo: só contagens. Relaciona com [[fluxo-revisao-api-infobip]].
