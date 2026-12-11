---
name: switchy-acesso
description: "Chave da API do Switchy (links curtos/deeplinks) em ~/.config/switchy/api_key; leitura via GraphQL, criação via REST"
metadata:
  node_type: memory
  type: reference
  originSessionId: 502e7525-db09-4495-a51a-40fe0229daca
  modified: 2026-10-28T18:14:23.557Z
---

Switchy = encurtador/deeplink da casa (o.holdingtotal.com.br, o.patrimoniobrasil.com.br, o.dominiodometodo.com.br e mais 12 domínios).

- Chave: `~/.config/switchy/api_key` (chmod 600), header `Api-Authorization`. Testada em 2026-10-28.
- Leitura: POST `https://graphql.switchy.io/v1/graphql` (links com cliques, domains, folders, pixels, UTMTemplates). Sem mutations no GraphQL.
- Criação: POST `https://api.switchy.io/v1/links/create` com corpo `{"link":{...}}`.
- Editar destino: `PUT https://api.switchy.io/v1/links/{uniq}` com `{"link":{"url":...}}` (o `uniq` numérico vem do GraphQL `links{uniq id}`); por domínio/slug dá 404. Testado em 17/11/2026: troca o destino sem mudar o link curto.
- Criar ou editar link é ação externa: confirmar com o Marcos antes. Ligado a [[metrificar-sempre-painel]].
