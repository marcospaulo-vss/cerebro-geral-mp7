---
name: google-docs-editar-no-mesmo-arquivo
description: conector Google Docs ligado em 25/11/2026; editar sempre o mesmo documento, nunca criar outro; criar muitos docs por referência de arquivo no Drive
metadata:
  type: feedback
---

O conector Google Docs (read_doc, update_doc) foi ligado em 25/11/2026. Mudança de copy é sempre no mesmo documento, com o mesmo link.

**Why:** ele quer documentos prontos para modelar e ajustar junto, sem arquivo duplicado.
**How to apply:** ler antes de editar e conferir depois. Para criar vários: HTML local e Drive `create_file` com `base64Content` = `sha256:<hash>:<caminho>`. IDs sempre copiados do resultado, nunca digitados. Se o conector não aparecer na sessão, `claude -p` abre uma nova que já tem. Os arquivos nascem na conta da Isabela. Ver [[sem-07-elaine-dezembro]] e [[copy-link-sempre-drive]].
