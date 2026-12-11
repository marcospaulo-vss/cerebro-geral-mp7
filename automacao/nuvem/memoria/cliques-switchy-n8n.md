---
name: cliques-switchy-n8n
description: "Cliques de todo link do Switchy entram na planilha sozinhos — n8n \"[mensageria] CLIQUES · Switchy\" + IMPORTDATA por linha; link próprio por peça"
metadata:
  node_type: memory
  type: project
  originSessionId: 2db4aed5-ad39-46ea-bbd9-2e6a5b354efe
  modified: 2026-10-29T18:16:04.564Z
---

Desde 29/10/2026 os cliques da mensageria são automáticos (pedido do Marcos Paulo: "vamos deixar de forma sempre automática").

- n8n `z9luchChPn9p82QM` "[mensageria] CLIQUES · Switchy": a cada 5 min lê todos os links do Switchy criados desde 01/09/2026 e guarda o histórico (só quando muda) no static data. Credencial Header Auth "Switchy" (`Api-Authorization`).
- Webhook `https://n8n.grupoparticipa.app.br/webhook/switchy-cliques-1e2ad2e9633a?l=<slug>&de=<dd/mm/aaaa hh:mm>[&ate=…|&h=1][&d=<domínio>]` devolve só o número (cliques na janela). Sem `l`: CSV dos links do domínio (padrão o.guardioesdolegado.com.br).
- Planilha: a célula tira o slug do HYPERLINK da coluna LINK (`REGEXEXTRACT(FORMULATEXT(E))`) e a data/hora de B e H (usar TEXT, porque são valores). API: P CLIQUES (até o próximo envio que usa o mesmo link) e Q % CLIQUE = P/L. GRUPO: Q CLIQUES e R CLIQUES 1ª HORA. Gerador das fórmulas: `projetos/grupo-participa/elaine/atm-27-2026-10/pecas/fonte/disparo/formulas_cliques.py <planilha.py>`.

**How to apply:** toda peça nova de grupo ou e-mail ganha link próprio no Switchy (`<tipo>-<ddmm>-<código>`, UTM com o código) e a linha nova recebe as mesmas fórmulas. Na API o botão é fixo no template; o link é compartilhado e a janela vai até o próximo envio. Links `sndflw.com` não passam pelo Switchy. Ver [[switchy-acesso]] e [[metrificar-sempre-painel]].

05/11/2026: a credencial antiga "Header Auth account 2" dava `field links not found` (sem acesso). Os dois fluxos de cliques passaram para `bx2CVtR8WT2xeclF` "Switchy API (Api-Authorization)", restrita aos domínios do Switchy.
