---
name: pitch-so-com-ordem
description: "Pitch/oferta (preço, checkout) só sai com ordem explícita dele para aquele grupo; grupo de nome ambíguo, perguntar antes de enviar"
metadata:
  node_type: memory
  type: feedback
  originSessionId: 02fec86b-8dfe-46c1-90a7-137ba0864211
  modified: 2026-11-19T21:12:22.829Z
---

Mensagem de pitch ou oferta (preço, link de checkout, Sessão de Viabilidade) só é enviada quando ele pede, com o grupo dito por ele. Se o grupo que ele cita não existe com esse nome no SendFlow (ex.: "grupo de contingência de carrinho aberto"), perguntar qual é antes de mandar, nunca deduzir.

**Why:** em 11/11/2026, 20h21, mandei o pitch da Sessão nos 125 grupos antigos do Marcio achando que eram o "grupo de contingência"; ele respondeu "só mande se eu pedir" e "apague o que você mandou". Cancelei antes de sair (nada chegou aos grupos).

**19/11/2026 (HT33, Implementação):** ele reforçou como regra: "link de checkout você só envia se eu mandar". Os links ficam registrados (planilha de links trackeados 1EJW0dvSBECjK8iar8QtRNoLYcr26Ol-DrsC_HaA8vpA, aba do evento; um por canal: API, e-mail, grupo) e anotados na planilha de mensageria, mas nenhuma peça com checkout é agendada ou enviada sem a ordem dele naquele momento.

**How to apply:** antes de qualquer envio de oferta, confirmar campanha e grupos pelo nome com ele; preço não confirmado também segura o envio. Ver [[sendflow-envio-seguro]] e [[teste-antes-de-disparo]].
