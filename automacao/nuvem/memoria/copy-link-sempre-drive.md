---
name: copy-link-sempre-drive
description: Coluna COPY e links de arte da planilha sempre apontam para o Drive, nunca para GitHub, gist ou caminho do repositório
metadata:
  type: feedback
---

Na planilha de mensageria, a coluna COPY leva sempre ao Google Doc da peça e o link "abrir arte" ao arquivo no Drive. Nunca GitHub, gist ou caminho como `copy/api/x.md`. O repositório é só a cópia de trabalho.

**Why:** em 04/11/2026 o Marcos Paulo não conseguiu abrir as copies da Live 4, que eu tinha ligado ao GitHub: "Eu não quero no GitHub, eu quero no Drive", "senão vai dar problema". A equipe não tem acesso ao repositório.

**How to apply:** ao lançar peça nova, criar primeiro o doc (ficha, prévia, arte, copy) na pasta da fase e do canal, com `pecas/fonte/sobe-copies-api-drive.py` como modelo, e só então gravar a linha. O gist continua só como hospedagem técnica: `mediaUrl` do envio, `<img src>` e `=IMAGE()`. Ver [[regua-no-drive-para-revisao]], [[copy-ler-doc-antes-de-enviar]] e [[drive-mensageria-atm-elaine]].
