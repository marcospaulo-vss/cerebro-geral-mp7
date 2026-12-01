---
name: copies-na-pasta-copy
description: "Toda copy de projeto (onboarding, reativação, API, e-mail, grupo) vai para copy/<canal>/ junto com as imagens, e é mantida lá a cada alteração"
metadata:
  type: feedback
---

Pedido do Marcos Paulo em 22/10/2026 (ATM 2 da Dra. Elaine): "pegue as copies de onboarding, email e API, junte com as imagens e coloque no repositório... Sempre coloque lá. Se tiver alguma alteração, você altera."

Estrutura no projeto:
- `copy/onboarding/` → `README.md` (jornada e nomes), `api.md`, `email.md`, `grupo.md`, `html/` (HTML dos e-mails) e `imagens/` (artes e prints).
- `copy/api/reativacao.md` + `copy/api/imagens/` (cada peça com a sua arte embutida, template, horário e link).
- `copy/email/reativacao.md` + `copy/email/imagens/` (prints do HTML).
- `planos/` fica só com estratégia, horário e custo, e aponta para `copy/` (o texto mora num lugar só).

**Why:** ele quer abrir uma pasta e ver tudo o que cada canal manda, com a imagem junto, sem garimpar plano ou conversa.
**How to apply:** toda copy nova ou alterada entra em `copy/<canal>/` na hora, com a imagem em `imagens/`; os geradores (`pecas/fonte/`) só produzem. Ver [[controle-mensageria-por-lista]] e [[copy-primeira-pessoa]].
